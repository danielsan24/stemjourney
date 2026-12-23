#!/usr/bin/env python3
"""Render canonical content into a paper format.

Content (format-free) + template (format) -> dist/<format>/...

  render.py booklet content/MS-1/story.md --format pdf-a4 [--out dist/pdf-a4/MS-1.pdf]
  render.py map content/map/journey_map.svg --format pdf-a3 [--out dist/pdf-a3/journey_map.pdf]
  render.py png <file.svg> --out file.png [--width-px 1600]

Formats: booklet pdf-a4 | pdf-letter | odt-a4 | odt-letter
         map     pdf-a3 | pdf-tabloid | odt-a3
PDF goes through headless Chrome (HTML + template CSS); ODT through odfpy with PNG figures.
Illustrations may <use href="../../../design/style/assets.svg#id"/>: symbols are inlined.
Booklet pages: a line '+++ page <classes>' in story.md starts a new printed page (<section class="page ...">);
the comic booklet (design/BOOKLET_TEMPLATE.md) uses one marker per page; how many: tools/booklet_format.py.
"""
import argparse
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

import markdown
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def find_chrome():
    """CHROME_BIN, else Google Chrome on macOS, else a Chrome/Chromium on PATH (Linux)."""
    env = os.environ.get("CHROME_BIN")
    if env:
        return env
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if os.path.exists(mac):
        return mac
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(name)
        if p:
            return p
    return mac  # not found: the first call fails with a clear message


CHROME = find_chrome()
ASSETS = os.path.join(ROOT, "design", "style", "assets.svg")

PAGE = {  # mm (w, h)
    "pdf-a4": (210, 297), "odt-a4": (210, 297),
    "pdf-letter": (215.9, 279.4), "odt-letter": (215.9, 279.4),
    "pdf-a3": (420, 297), "odt-a3": (420, 297),           # landscape map
    "pdf-tabloid": (431.8, 279.4),                         # 11x17 in landscape
}
TEMPLATE = {
    "pdf-a4": "booklet-a4.css", "pdf-letter": "booklet-letter.css",
    "odt-a4": "booklet-a4.css", "odt-letter": "booklet-letter.css",
    "pdf-a3": "map-a3.css", "pdf-tabloid": "map-tabloid.css", "odt-a3": "map-a3.css",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def split_front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


# ---------- SVG inlining ----------
_symbol_cache = None


def symbols():
    global _symbol_cache
    if _symbol_cache is None:
        _symbol_cache = {}
        if os.path.exists(ASSETS):
            txt = open(ASSETS, encoding="utf-8").read()
            for m in re.finditer(r'(<symbol\b[^>]*\bid="([^"]+)"[^>]*>.*?</symbol>)', txt, re.S):
                _symbol_cache[m.group(2)] = m.group(1)
            # shared gradients/patterns/styles in <defs> outside symbols
            d = re.search(r"<defs>(.*?)</defs>", txt, re.S)
            if d:
                _symbol_cache["__defs__"] = re.sub(r"<symbol\b.*?</symbol>", "", d.group(1), flags=re.S)
    return _symbol_cache


def inline_svg(path, used):
    """Return SVG markup with external asset references rewritten to local #ids."""
    txt = open(path, encoding="utf-8").read()
    txt = re.sub(r"<\?xml[^>]*\?>", "", txt)

    def rew(m):
        ref = m.group(2)
        sid = ref.split("#", 1)[1]
        used.add(sid)
        return f'{m.group(1)}="#{sid}"'
    txt = re.sub(r'((?:xlink:)?href)="([^"#]*assets\.svg#[^"]+)"', rew, txt)
    # symbols can reference other symbols
    return txt


def defs_block(used):
    syms = symbols()
    seen, queue = set(), list(used)
    parts = []
    while queue:
        s = queue.pop()
        if s in seen or s not in syms:
            continue
        seen.add(s)
        body = syms[s]
        for m in re.finditer(r'href="#([^"]+)"', body):
            queue.append(m.group(1))
        parts.append(body)
    extra = syms.get("__defs__", "")
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            'width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
            + extra + "".join(parts) + "</defs></svg>")


# ---------- Chrome ----------
def chrome_pdf(html_path, pdf_path):
    os.makedirs(os.path.dirname(os.path.abspath(pdf_path)), exist_ok=True)
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000",
           f"--print-to-pdf={os.path.abspath(pdf_path)}", "file://" + os.path.abspath(html_path)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(pdf_path):
        sys.exit("chrome failed: " + r.stderr[-800:])


def chrome_png(html_path, png_path, w, h):
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
           "--virtual-time-budget=3000", f"--screenshot={os.path.abspath(png_path)}",
           "file://" + os.path.abspath(html_path)]
    subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not os.path.exists(png_path):
        sys.exit("chrome png failed")


def svg_size(svg_txt):
    m = re.search(r'viewBox="\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)"', svg_txt)
    if m:
        return float(m.group(3)), float(m.group(4))
    return 800.0, 600.0


def svg_to_png(svg_path, png_path, width_px=1600):
    used = set()
    s = inline_svg(svg_path, used)
    vw, vh = svg_size(s)
    hpx = int(round(width_px * vh / vw))
    s = re.sub(r"<svg\b", f'<svg width="{width_px}" height="{hpx}"', s, count=1)
    page = (f"<!doctype html><html><head><meta charset='utf-8'><style>html,body{{margin:0;padding:0;background:#fff}}"
            f"svg{{display:block}}</style></head><body>{defs_block(used)}{s}</body></html>")
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "p.html")
        open(hp, "w", encoding="utf-8").write(page)
        chrome_png(hp, png_path, width_px, hpx)
    return png_path


# ---------- booklet ----------
BOX_RE = re.compile(r"^:::[ \t]*([\w-]+)(?:[ \t]+([^\n]*))?\n(.*?)^:::[ \t]*$", re.S | re.M)


def md_to_html(body, base_dir, used):
    # fenced boxes  ::: grown-up Title  ...  :::
    def box(m):
        cls, title, inner = m.group(1), (m.group(2) or "").strip(), m.group(3)
        t = f'<div class="box-title">{html.escape(title)}</div>' if title else ""
        return f'\n<div class="box {cls}" markdown="1">\n{t}\n\n{inner}\n</div>\n'
    body = BOX_RE.sub(box, body)

    # figure syntax: ![caption](illustrations/x.svg){.class}
    def fig(m):
        alt, src, cls = m.group(1), m.group(2), (m.group(3) or "").strip(". {}")
        p = os.path.normpath(os.path.join(base_dir, src))
        if src.endswith(".svg") and os.path.exists(p):
            svg = inline_svg(p, used)
            return (f'\n<figure class="fig {cls}">{svg}'
                    + (f"<figcaption>{html.escape(alt)}</figcaption>" if alt else "") + "</figure>\n")
        return m.group(0)
    body = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)(\{[^}]*\})?", fig, body)
    return markdown.markdown(body, extensions=["tables", "attr_list", "md_in_html", "sane_lists"])


PAGE_RE = re.compile(r"^\+\+\+[ \t]*page\b([^\n]*)$", re.M)


def booklet_html(story_path, fmt):
    text = open(story_path, encoding="utf-8").read()
    fm, body = split_front_matter(text)
    used = set()
    chunks = PAGE_RE.split(body)
    if len(chunks) > 1:
        # comic booklet (design/BOOKLET_TEMPLATE.md): every '+++ page <classes>' line starts a new printed page
        secs = []
        if chunks[0].strip():
            secs.append(f'<section class="page">{md_to_html(chunks[0], os.path.dirname(story_path), used)}</section>')
        for cls, chunk in zip(chunks[1::2], chunks[2::2]):
            cls = html.escape(cls.strip())
            secs.append(f'<section class="page {cls}">{md_to_html(chunk, os.path.dirname(story_path), used)}</section>')
        content = "\n".join(secs)
    else:
        content = md_to_html(body, os.path.dirname(story_path), used)
    css =open(os.path.join(ROOT, "templates", TEMPLATE[fmt]), encoding="utf-8").read()
    base_css = open(os.path.join(ROOT, "templates", "booklet-base.css"), encoding="utf-8").read()
    if fm.get("format") == "card":       # the activity card of an Optional episode (design/CARD_TEMPLATE.md)
        css += "\n" + open(os.path.join(ROOT, "templates", "booklet-card.css"), encoding="utf-8").read()
    title = html.escape(str(fm.get("title", "")))
    return (f"<!doctype html><html lang='{fm.get('lang', 'en')}'><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{base_css}\n{css}</style></head><body class='booklet'>{defs_block(used)}"
            f"<main>{content}</main></body></html>"), fm


def render_booklet(story_path, fmt, out):
    if fmt.startswith("pdf"):
        page, _ = booklet_html(story_path, fmt)
        with tempfile.TemporaryDirectory() as td:
            hp = os.path.join(td, "b.html")
            open(hp, "w", encoding="utf-8").write(page)
            chrome_pdf(hp, out)
    else:
        render_odt_booklet(story_path, fmt, out)
    return out


def render_odt_booklet(story_path, fmt, out):
    from odf.opendocument import OpenDocumentText
    from odf.style import Style, TextProperties, ParagraphProperties, PageLayout, PageLayoutProperties, MasterPage, GraphicProperties
    from odf.text import H, P, List, ListItem
    from odf.draw import Frame, Image as DImage

    w, h = PAGE[fmt]
    text = open(story_path, encoding="utf-8").read()
    fm, body = split_front_matter(text)
    doc = OpenDocumentText()
    pl = PageLayout(name="pl")
    pl.addElement(PageLayoutProperties(pagewidth=f"{w}mm", pageheight=f"{h}mm", margintop="14mm",
                                       marginbottom="14mm", marginleft="14mm", marginright="14mm",
                                       printorientation="portrait"))
    doc.automaticstyles.addElement(pl)
    doc.masterstyles.addElement(MasterPage(name="Standard", pagelayoutname=pl))
    hs = {}
    for lvl, size in ((1, "20pt"), (2, "15pt"), (3, "13pt")):
        s = Style(name=f"H{lvl}", family="paragraph")
        s.addElement(TextProperties(fontsize=size, fontweight="bold", fontfamily="Helvetica"))
        s.addElement(ParagraphProperties(margintop="4mm", marginbottom="2mm"))
        doc.styles.addElement(s)
        hs[lvl] = s
    ps = Style(name="Body", family="paragraph")
    ps.addElement(TextProperties(fontsize="12pt", fontfamily="Helvetica"))
    ps.addElement(ParagraphProperties(marginbottom="2mm"))
    doc.styles.addElement(ps)
    bx = Style(name="Box", family="paragraph")
    bx.addElement(TextProperties(fontsize="11pt", fontfamily="Helvetica"))
    bx.addElement(ParagraphProperties(border="0.5mm solid #333333", padding="2mm", marginbottom="2mm"))
    doc.styles.addElement(bx)
    fr = Style(name="fr", family="graphic")
    fr.addElement(GraphicProperties(anchortype="paragraph"))
    doc.automaticstyles.addElement(fr)

    base = os.path.dirname(story_path)
    in_box = False
    tmpd = tempfile.mkdtemp()
    n = 0
    for line in body.splitlines():
        s = line.rstrip()
        if s.startswith(":::"):
            in_box = not in_box if s.strip() == ":::" else True
            title = s[3:].strip().split(" ", 1)
            if len(title) > 1:
                doc.text.addElement(P(stylename=hs[3], text=title[1]))
            continue
        if not s.strip() or s.startswith("+++"):
            continue
        mimg = re.match(r"!\[([^\]]*)\]\(([^)]+\.svg)\)", s.strip())
        if mimg:
            p = os.path.normpath(os.path.join(base, mimg.group(2)))
            if os.path.exists(p):
                n += 1
                png = os.path.join(tmpd, f"f{n}.png")
                svg_to_png(p, png, 1200)
                from PIL import Image as PI
                iw, ih = PI.open(png).size
                fw = min(w - 30, 170)
                fh = fw * ih / iw
                href = doc.addPicture(png)
                para = P(stylename=ps)
                f = Frame(stylename=fr, width=f"{fw}mm", height=f"{fh:.1f}mm", anchortype="paragraph")
                f.addElement(DImage(href=href))
                para.addElement(f)
                doc.text.addElement(para)
                if mimg.group(1):
                    doc.text.addElement(P(stylename=ps, text=mimg.group(1)))
            continue
        clean = re.sub(r"[*_`]", "", s)
        clean = re.sub(r"\{[^}]*\}$", "", clean).strip()
        m = re.match(r"^(#{1,3})\s+(.*)", clean)
        if m:
            doc.text.addElement(H(outlinelevel=len(m.group(1)), stylename=hs[len(m.group(1))], text=m.group(2)))
        elif clean.startswith("<"):
            continue
        else:
            doc.text.addElement(P(stylename=bx if in_box else ps, text=clean))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    doc.save(out)
    shutil.rmtree(tmpd, ignore_errors=True)


# ---------- map ----------
def render_map(svg_path, fmt, out):
    w, h = PAGE[fmt]
    if fmt.startswith("pdf"):
        used = set()
        s = inline_svg(svg_path, used)
        s = re.sub(r"<svg\b", '<svg class="map"', s, count=1)
        css = open(os.path.join(ROOT, "templates", TEMPLATE[fmt]), encoding="utf-8").read()
        tm = re.search(r"<title>(.*?)</title>", s, re.S)  # PDF document title = the SVG's own <title>
        page = (f"<!doctype html><html><head><meta charset='utf-8'><title>{tm.group(1) if tm else 'Journey map'}</title>"
                f"<style>{css}</style></head>"
                f"<body>{defs_block(used)}<div class='sheet'>{s}</div></body></html>")
        with tempfile.TemporaryDirectory() as td:
            hp = os.path.join(td, "m.html")
            open(hp, "w", encoding="utf-8").write(page)
            chrome_pdf(hp, out)
    else:
        from odf.opendocument import OpenDocumentText
        from odf.style import Style, PageLayout, PageLayoutProperties, MasterPage, GraphicProperties
        from odf.text import P
        from odf.draw import Frame, Image as DImage
        doc = OpenDocumentText()
        pl = PageLayout(name="pl")
        pl.addElement(PageLayoutProperties(pagewidth=f"{w}mm", pageheight=f"{h}mm", margintop="10mm",
                                           marginbottom="10mm", marginleft="10mm", marginright="10mm",
                                           printorientation="landscape"))
        doc.automaticstyles.addElement(pl)
        doc.masterstyles.addElement(MasterPage(name="Standard", pagelayoutname=pl))
        fr = Style(name="fr", family="graphic")
        fr.addElement(GraphicProperties(anchortype="paragraph"))
        doc.automaticstyles.addElement(fr)
        with tempfile.TemporaryDirectory() as td:
            png = os.path.join(td, "map.png")
            svg_to_png(svg_path, png, 3300)
            href = doc.addPicture(png)
            para = P()
            f = Frame(stylename=fr, width=f"{w - 22}mm", height=f"{h - 22}mm", anchortype="paragraph")
            f.addElement(DImage(href=href))
            para.addElement(f)
            doc.text.addElement(para)
            os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
            doc.save(out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["booklet", "map", "png"])
    ap.add_argument("src")
    ap.add_argument("--format", default="")
    ap.add_argument("--out", default="")
    ap.add_argument("--width-px", type=int, default=1600)
    a = ap.parse_args()
    if a.kind == "png":
        svg_to_png(a.src, a.out, a.width_px)
        print(a.out)
        return
    fmt = a.format or ("pdf-a4" if a.kind == "booklet" else "pdf-a3")
    ext = "odt" if fmt.startswith("odt") else "pdf"
    if not a.out:
        if a.kind == "booklet":
            # Changed by hand in the id rename (2026-11-26): the folder name is the id (tools/ids.py), "+" included.
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import ids as IDS
            stem = os.path.basename(os.path.dirname(os.path.abspath(a.src)))
            stem = stem if IDS.is_id(stem) else "sample"
            a.out = os.path.join(ROOT, "dist", fmt, f"{stem}.{ext}")
        else:
            a.out = os.path.join(ROOT, "dist", fmt, f"journey_map.{ext}")
    if a.kind == "booklet":
        render_booklet(a.src, fmt, a.out)
    else:
        render_map(a.src, fmt, a.out)
    print(a.out, sha256(a.out))


if __name__ == "__main__":
    main()
