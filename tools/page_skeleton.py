#!/usr/bin/env python3
"""Measure how much of each booklet page is used, before anything is drawn (STAGE1 decision 6a; LESSONS 47, 51, 59).
The same tool for every episode. Write the real text, put grey boxes where the pictures will be, run this.

  P=.venv/bin/python
  $P tools/page_skeleton.py FILE.md --out scratch/<ID>/<worker-id>/skel [--numbers 2,3,7,8,9,10] [--pages 2,3] [--json]

FILE.md    written like story.md: one '+++ page <classes>' line before each page, the same boxes (::: grown-up ...),
           grids, tables and <style> hooks the finished page will have. Adult pages of a 14-page booklet:
           '+++ page bom adult' (page 2) and '+++ page bom adult adult2' (page 3). A real story.md works too.
--out      a folder in your own scratch folder; the two test PDFs of each page are kept there
--numbers  the booklet page numbers of the pages in FILE.md, in order (default: 1, 2, 3 ...)
--pages    measure only these page numbers

A grey box:  [[box 182x24]]          a picture that will print 182 mm wide and 24 mm high
             [[box 56x40 step 3]]    the rest is a note; on its own line, also inside a <div markdown="1"> grid cell
             [[box 182x25 | comic]]  '| comic' gives the figure the class the real picture will have (its margins)
A box keeps exactly this size (no CSS shrinks it) and has the same margins as a picture. A drawn picture can stay in
the file as ![](illustrations/x.svg){.comic}. A picture that is not on disk stops the run: it would count as 0 mm.

Each page is laid out by tools/render.py with the booklet CSS at its real type sizes and line heights, with the style
hooks of every page of the file: once on A4 (does it stay on one page?) and once on a 900 mm tall sheet (how far down
does the ink go?). The height is read from the printed pixels, from the top margin (14 mm) to the last row that is
not background. Full-page backgrounds and the page number are not counted.

  FITS           one A4 page AND at most 267 mm used (read to one pixel, 0.13 mm). This is the stop: NO means no contract and no stage 2.
  10 % target    at most 240.3 mm used. A miss is reported in mm; it is not a stop (HUMAN_DIRECTIVES 24, Q-037).
Also a stop: text under 11 pt, a line-height under 1.35 in a style of the file, anything wider than the page text.
The Grown-up check is never laid out tighter than line height 1.35. Exit 0: every measured page passes; 1: not.
Never make type smaller, tighten lines, or cut or shorten a safety line to pass."""
import argparse, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_pdf, render  # noqa: E402

USABLE, TARGET, TOP, BOTTOM, SIDE, TALL = 267.0, 240.3, 14.0, 16.0, 14.0, 900.0   # mm; margins of templates/booklet-a4.css
MM = 72 / 25.4
DPI = 200
STEP = 25.4 / DPI      # the last pixel row is rounded up, so a page that ends exactly at 267.0 mm reads up to 0.13 mm more
BOX = re.compile(r"\[\[box\s+([\d.]+)\s*x\s*([\d.]+)([^\]|]*)(?:\|\s*([\w -]+?))?\s*\]\]")
TIGHT = re.compile(r"line-height\s*:\s*(1\.[0-2]\d*|1\.3[0-4]\d*|1(?![.\d%])|0\.\d+|(?:\d{1,2}|1[0-2]\d|13[0-4])(?:\.\d+)?%)")
FLOOR = "<style>.page.bom .box.grown-up,.box.grown-up.compact{line-height:1.35}</style>"


def prepare(src, src_dir, out):
    """FILE.md with grey boxes drawn and picture paths rewritten, saved in out; returns (path, number of pages)"""
    text = open(src, encoding="utf-8").read()
    head = re.match(r"^---\n.*?\n---\n", text, flags=re.S)
    chunks = render.PAGE_RE.split(text[head.end():] if head else text)
    if len(chunks) < 3:
        sys.exit("no '+++ page <classes>' line in " + src)
    if chunks[0].strip():
        sys.exit("text before the first '+++ page' line would print as a page of its own: move it")

    def box(m):
        w, h, cls = float(m.group(1)), float(m.group(2)), (m.group(4) or "").strip()
        return (f'\n<figure class="fig {cls}"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" style="width:{w:g}mm;'
                f'height:{h:g}mm;max-width:none;max-height:none"><rect width="{w:g}" height="{h:g}" fill="#d0d0d0"/></svg></figure>\n')

    def pic(m):
        p = os.path.normpath(os.path.join(src_dir, m.group(2)))
        if not (p.endswith(".svg") and os.path.exists(p)):
            sys.exit(f"picture not found: {m.group(2)} (it would count as 0 mm). Use [[box WxH]] until it is drawn.")
        return f"![{m.group(1)}]({os.path.relpath(p, out)})"
    text = BOX.sub(box, text)
    if "[[box" in text:
        sys.exit("a box is not written as [[box WIDTHxHEIGHT note | class]]: " + text[text.index("[[box"):][:60])
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", pic, text)
    path = os.path.join(out, "skeleton.md")
    open(path, "w", encoding="utf-8").write(text)
    return path, len(chunks) // 2


def page_html(html, k, extra=""):
    """the whole document with only its k-th page shown, so the style hooks of the other pages still apply"""
    only = (f"<style>section.page:not(:nth-of-type({k})){{display:none!important}}"
            f"section.page:nth-of-type({k}){{break-before:auto!important}}{extra}</style>")
    return html.replace("</head>", FLOOR + only + "</head>", 1)


def ink(page):
    """(bottom, left, right) of everything printed between the top and bottom margins, in mm from the sheet's corner.
    Full-page backgrounds are not ink: at least 90 % of the text width, and either 95 % of this sheet's text height
    or one A4 page high (258 to 269 mm) with nothing else in their last 10 mm. A frame that hugs its text has text in
    its last 10 mm, so it is always counted."""
    import numpy as np
    hmm, wmm = page.rect.height / MM, page.rect.width / MM
    pm = page.get_pixmap(dpi=DPI, alpha=False)
    a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, :pm.width * 3].reshape(pm.height, pm.width, 3).astype(int)
    px = DPI / 25.4
    blank = [(255, 255, 255)]
    edges = []
    draws = page.get_drawings()
    wide = lambda r: r.width / MM >= 0.90 * (wmm - 2 * SIDE)
    foot = (hmm - BOTTOM) * MM
    ends = [b[3] for b in page.get_text("blocks") if b[1] < foot] + [d["rect"].y1 for d in draws if d["rect"].height / MM < 258]
    for d in draws:
        r = d["rect"]
        sheet = r.height / MM >= 0.95 * (hmm - TOP - BOTTOM)
        one_a4 = 258 <= r.height / MM <= 269 and not any(r.y1 - 10 * MM < y <= r.y1 + 1 for y in ends)
        if wide(r) and (sheet or one_a4):
            if d.get("fill"):
                blank.append(tuple(round(c * 255) for c in d["fill"]))
            if d.get("color"):
                edges.append((r, (d.get("width") or 1) / 2 + 0.5))
    dark = np.ones(a.shape[:2], bool)
    for c in blank:
        dark &= np.abs(a - np.array(c)).max(axis=2) > 6
    dark[:int(round(TOP * px))] = False
    dark[int(round((hmm - BOTTOM) * px)):] = False                # the bottom margin: the page number
    k = DPI / 72
    for r, half in edges:                                        # the outline of a full-page background
        for y in (r.y0, r.y1):
            dark[max(0, int((y - half) * k)):int((y + half) * k) + 2] = False
        for x in (r.x0, r.x1):
            dark[:, max(0, int((x - half) * k)):int((x + half) * k) + 2] = False
    rows, cols = np.flatnonzero(dark.any(axis=1)), np.flatnonzero(dark.any(axis=0))
    if not len(rows):
        return TOP, SIDE, SIDE
    return float((rows[-1] + 1) / px), float(cols[0] / px), float((cols[-1] + 1) / px)


def measure(html, k, name, out):
    import pymupdf
    f = {}
    for kind, extra in (("a4", ""), ("tall", f"@page{{size:210mm {TALL:g}mm!important}}")):
        hp, f[kind] = os.path.join(out, f"p{name}-{kind}.html"), os.path.join(out, f"p{name}-{kind}.pdf")
        if os.path.exists(f[kind]):
            os.remove(f[kind])                                   # never measure an older run
        open(hp, "w", encoding="utf-8").write(page_html(html, k, extra))
        render.chrome_pdf(hp, f[kind])
        os.remove(hp)
    a4, tall = pymupdf.open(f["a4"]), pymupdf.open(f["tall"])
    if abs(tall[0].rect.height / MM - TALL) > 1:
        sys.exit("the tall sheet was not used: the page height cannot be measured (does FILE.md set @page?)")
    bottom, left, right = ink(tall[0])
    used = bottom - TOP if len(tall) == 1 else max(bottom - TOP, TALL - TOP - BOTTOM)
    small = check_pdf.small_text(f["a4"], 11.0)
    r = {"page": name, "used_mm": round(used, 1), "free_mm": round(USABLE - used, 1), "free_pct": round(100 * (USABLE - used) / USABLE, 1),
         "a4_pages": len(a4), "fits": len(a4) == 1 and len(tall) == 1 and used <= USABLE + STEP,
         "short_mm": round(max(0.0, used - USABLE - STEP), 1), "target_met": used <= TARGET,
         "target_miss_mm": round(max(0.0, used - TARGET), 1), "problems": []}
    if small:
        r["problems"].append(f"{len(small)} texts under 11 pt (first: {small[0][1]} pt, {small[0][2]!r})")
    if right > 210 - SIDE + 0.6 or left < SIDE - 0.6:
        r["problems"].append(f"ink from {left:.1f} to {right:.1f} mm across: wider than the text area ({SIDE:g} to {210 - SIDE:g} mm)")
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--numbers")
    ap.add_argument("--pages")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    out = os.path.realpath(a.out)
    if not out.startswith(os.path.realpath(os.path.join(ROOT, "scratch")) + os.sep):
        ap.error("--out must be a folder in scratch/")
    os.makedirs(out, exist_ok=True)
    path, n = prepare(a.file, os.path.dirname(os.path.abspath(a.file)), out)
    nums = [int(x) for x in a.numbers.split(",")] if a.numbers else list(range(1, n + 1))
    if len(nums) != n or len(set(nums)) != n:
        ap.error(f"--numbers gives {len(nums)} page numbers (each once) but the file has {n} pages")
    want = [int(x) for x in a.pages.split(",")] if a.pages else nums
    if set(want) - set(nums):
        ap.error(f"--pages: not in the file: {sorted(set(want) - set(nums))}")
    html, _ = render.booklet_html(path, "pdf-a4")
    tight = sorted(set(TIGHT.findall(open(path, encoding="utf-8").read())))
    rows = [measure(html, nums.index(p) + 1, p, out) for p in want]
    bad = bool(tight) or any(not r["fits"] or r["problems"] for r in rows)
    if a.json:
        print(json.dumps({"pages": rows, "tight_line_heights": tight, "ok": not bad}, indent=1))
    else:
        print("| page | used mm of 267 | free mm | free % | A4 pages | fits (the stop) | 10 % target (240.3 mm) |\n|---|---|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['page']} | {r['used_mm']} | {r['free_mm']} | {r['free_pct']} | {r['a4_pages']} | "
                  + ("yes" if r["fits"] else f"NO, {r['short_mm']} mm short") + " | "
                  + ("met" if r["target_met"] else f"missed by {r['target_miss_mm']} mm") + " |")
        for r in rows:
            for p in r["problems"]:
                print(f"STOP page {r['page']}: {p}")
        if tight:
            print("STOP line-height under 1.35 in the file: " + ", ".join(tight))
        print("SKELETON " + ("NOT OK" if bad else "OK") + (" (a missed 10 % target is reported, it is not a stop)" if any(not r["target_met"] for r in rows) else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
