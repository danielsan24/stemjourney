#!/usr/bin/env python3
"""Generate the QR codes, gift cards and redirect pages of the family site.

Input : site-src/qr_addresses.yaml (the single list).
Output: site/qr/<code>.svg|png|pdf, site/qr/card-<code>.pdf, site/qr/index.json, site/q/<code>.html
Deterministic: the same input gives the same bytes (no dates, no random values).

    python tools/qr/make_qr.py [--root DIR]
"""
import argparse
import io
import json
import sys
from pathlib import Path

import segno
import yaml
from PIL import Image
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

QUIET = 4            # modules of quiet zone, drawn inside every file
PNG_MIN_PX = 720     # 240 CSS px at 3x pixel density
MM = 72 / 25.4
CODE_PDF_MODULE_MM = 1.0
CARD_W_MM, CARD_H_MM = 105.0, 148.0   # A6 portrait


def load_config(root: Path) -> dict:
    cfg = yaml.safe_load((root / "site-src" / "qr_addresses.yaml").read_text(encoding="utf-8"))
    base = cfg["base_url"]
    if not base.startswith("https://") or not base.endswith("/"):
        raise SystemExit("base_url must start with https:// and end with /")
    cfg["items"] = []
    for code, c in cfg["codes"].items():
        t = cfg["texts"][code]
        cfg["items"].append({
            "code": code, "address": base + c["redirect"], "redirect": c["redirect"],
            "target": c["target"], "lang": c["lang"], "link": t["link"], "card": t["card"],
        })
    return cfg


def make_matrix(address: str, level: str, version=None):
    """Smallest version that holds the address at this level (or the given version); quiet zone included.
    Returns (matrix, version)."""
    q = segno.make(address, error=level, version=version, micro=False, boost_error=False)
    rows = [[bool(v) for v in r] for r in q.matrix]
    n = len(rows)
    size = n + 2 * QUIET
    m = [[False] * size for _ in range(size)]
    for y in range(n):
        for x in range(n):
            m[y + QUIET][x + QUIET] = rows[y][x]
    return m, q.version


def runs(m):
    """Horizontal runs of dark modules: (x, y, length)."""
    out = []
    for y, row in enumerate(m):
        x = 0
        while x < len(row):
            if row[x]:
                s = x
                while x < len(row) and row[x]:
                    x += 1
                out.append((s, y, x - s))
            else:
                x += 1
    return out


def svg_bytes(m, address):
    n = len(m)
    d = "".join(f"M{x} {y}h{w}v1h-{w}z" for x, y, w in runs(m))
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n * 10}" height="{n * 10}" '
         f'shape-rendering="crispEdges" role="img" aria-label="QR code: {address}">'
         f'<title>QR code: {address}</title>'
         f'<rect width="{n}" height="{n}" fill="#ffffff"/><path fill="#000000" d="{d}"/></svg>\n')
    return s.encode("ascii")


def png_scale(n):
    s = -(-PNG_MIN_PX // n)
    return s + (-s) % 3        # multiple of 3: whole CSS pixels per module at 1x, 2x (if even) and 3x


def png_bytes(m):
    n = len(m)
    s = png_scale(n)
    img = Image.new("1", (n * s, n * s), 1)
    px = img.load()
    for y, x, _ in ((y, x, 0) for y in range(n) for x in range(n) if m[y][x]):
        for dy in range(s):
            for dx in range(s):
                px[x * s + dx, y * s + dy] = 0
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue(), s


def new_pdf(buf, w_pt, h_pt, title):
    c = canvas.Canvas(buf, pagesize=(w_pt, h_pt), invariant=1)
    c.setTitle(title)
    c.setAuthor("")
    c.setCreator("tools/qr/make_qr.py")
    return c


def draw_code(c, m, x0, y0, module):
    """Draw the code (quiet zone included, white) with lower-left corner (x0, y0); one compound path."""
    n = len(m)
    c.setFillColorRGB(1, 1, 1)
    c.rect(x0, y0, n * module, n * module, stroke=0, fill=1)
    p = c.beginPath()
    for x, y, w in runs(m):
        p.rect(x0 + x * module, y0 + (n - 1 - y) * module, w * module, module)
    c.setFillColorRGB(0, 0, 0)
    c.drawPath(p, stroke=0, fill=1)


def pdf_code_bytes(m, address):
    n = len(m)
    side = n * CODE_PDF_MODULE_MM * MM
    buf = io.BytesIO()
    c = new_pdf(buf, side, side, "QR code " + address)
    draw_code(c, m, 0, 0, CODE_PDF_MODULE_MM * MM)
    c.showPage()
    c.save()
    return buf.getvalue()


def pdf_card_bytes(m, item):
    n = len(m)
    W, H = CARD_W_MM * MM, CARD_H_MM * MM
    buf = io.BytesIO()
    c = new_pdf(buf, W, H, "StemJourney card " + item["code"])
    margin = 8 * MM
    code_side = 85 * MM                          # code with its quiet zone
    module = code_side / n
    font, fsize = "Helvetica", 12.5
    lines = simpleSplit(item["card"], font, fsize, W - 2 * margin - 4 * MM)
    lead = fsize * 1.3
    top = H - 14 * MM
    c.setFillColorRGB(0, 0, 0)
    c.setFont(font, fsize)
    y = top - fsize
    for ln in lines:
        c.drawCentredString(W / 2, y, ln)
        y -= lead
    code_top = y + lead - fsize * 0.3 - 5 * MM
    draw_code(c, m, (W - code_side) / 2, code_top - code_side, module)
    text = item["address"].split("://", 1)[1]
    asize = min(14.0, (W - 2 * margin) / stringWidth(text, font, 1))
    c.setFont(font, asize)
    c.drawCentredString(W / 2, code_top - code_side - 6 * MM - asize * 0.8, text)
    c.showPage()
    c.save()
    return buf.getvalue()


def redirect_html(item):
    t = item["target"]
    s = (f'<!doctype html>\n<html lang="{item["lang"]}"><meta charset="utf-8">\n'
         f'<title>StemJourney</title>\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
         f'<meta name="robots" content="noindex">\n<meta http-equiv="refresh" content="0; url=../{t}">\n'
         f'<link rel="canonical" href="../{t}">\n<p><a href="../{t}">{item["link"]}</a></p>\n')
    return s.encode("utf-8")


def generate(root: Path):
    """Return {relative path: bytes} for every output file."""
    cfg = load_config(root)
    level = cfg["qr"]["level"]
    out, index = {}, []
    for it in cfg["items"]:
        m, ver = make_matrix(it["address"], level)
        c = it["code"]
        png, s = png_bytes(m)
        out[f"site/qr/{c}.svg"] = svg_bytes(m, it["address"])
        out[f"site/qr/{c}.png"] = png
        out[f"site/qr/{c}.pdf"] = pdf_code_bytes(m, it["address"])
        out[f"site/qr/card-{c}.pdf"] = pdf_card_bytes(m, it)
        out[f"site/{it['redirect']}.html"] = redirect_html(it)
        index.append({"code": c, "address": it["address"], "target": "../" + it["target"], "lang": it["lang"],
                      "version": ver, "level": level, "modules_with_quiet_zone": len(m),
                      "png_px": len(m) * s, "png_px_per_module": s, "png_css_px_at_3x": len(m) * s // 3})
    out["site/qr/index.json"] = (json.dumps(index, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    a = ap.parse_args()
    root = Path(a.root)
    files = generate(root)
    for rel, data in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    print(f"wrote {len(files)} files")


if __name__ == "__main__":
    sys.exit(main())
