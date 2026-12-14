#!/usr/bin/env python3
"""Two-sheet version of the journey map, for printers that cannot print A3 or Tabloid (closing-gaps Task 4, 2026-11-26).

  map_split.py <map.pdf> --paper a4|letter --out <file_2xA4.pdf> [--locale it-IT] [--fs-pt 9.3]

The one-page map PDF (A3 landscape, or the en-US Tabloid render of the A3 SVG) is split at its middle onto two portrait
sheets, with a 10 mm overlap on paper: sheet 1 carries the left half and a shaded "tape here" strip at its right
edge; sheet 2 carries the right half, starting with the same strip, and a dashed "cut here" line at its left edge.
Cut sheet 2 on the line, lay it on sheet 1's strip so the pictures match, tape. Everything printed is at least
6.4 mm from every sheet edge. The scale is the largest that fits; the smallest map type at that scale is reported
(and written into the companion note <out>.md) together with a plain warning when it is under 9 pt.
Words on the marks come from locales/<lang>/map.yaml (split.*) for a locale (en-US: the English through its table).
"""
import argparse, os, sys
import pymupdf
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MM = 72 / 25.4
PAPER = {"a4": (210.0, 297.0), "letter": (215.9, 279.4)}
EDGE, OVERLAP, LABEL_H, LABEL_PT = 6.4, 10.0, 6.0, 9.5
MAP_W, MAP_H = 420.0, 297.0          # the SVG's own size (A3), whatever sheet it was rendered on
ENGLISH = {"split.cut": "cut here", "split.tape": "tape here: lay the other sheet on this strip",
           "split.sheet1": "sheet 1 of 2: left half", "split.sheet2": "sheet 2 of 2: right half"}


def strings(locale):
    if not locale:
        return dict(ENGLISH)
    reg = yaml.safe_load(open(os.path.join(ROOT, "locales", "locales.yaml"), encoding="utf-8"))["locales"][locale]
    d = yaml.safe_load(open(os.path.join(ROOT, "locales", reg["lang"], "map.yaml"), encoding="utf-8")) or {}
    units = {u["id"]: u for u in d.get("units", [])}
    out = {}
    words = None
    if reg.get("edition") == "variant":
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import l10n
        words = l10n.word_table((yaml.safe_load(open(os.path.join(ROOT, "locales", reg["lang"], "shared.yaml"), encoding="utf-8")) or {}).get("words"))
    for k, src in ENGLISH.items():
        u = units.get(k)
        if u and u.get("src") == src and u.get("tgt"):
            out[k] = u["tgt"]
        elif words:
            out[k] = words(src)
        else:
            sys.exit(f"map_split: {k} is not translated in locales/{reg['lang']}/map.yaml")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("--paper", choices=PAPER, required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--locale", default=""); ap.add_argument("--fs-pt", type=float, default=9.3)
    a = ap.parse_args()
    S = strings(a.locale)
    src = pymupdf.open(a.pdf); pg = src[0]
    # the map's own area on the source page (the Tabloid render centres the A3 SVG at 0.9407)
    pw, ph = pg.rect.width / MM, pg.rect.height / MM
    k = min(pw / MAP_W, ph / MAP_H)
    ox, oy = (pw - MAP_W * k) / 2, (ph - MAP_H * k) / 2
    PW, PH = PAPER[a.paper]
    aw, ah = PW - 2 * EDGE, PH - 2 * EDGE - LABEL_H - 2.0   # 2 mm below for the cut line's end and the strip's border
    s = min((aw - OVERLAP) / (MAP_W / 2), ah / MAP_H)          # paper mm per map mm
    half = MAP_W / 2; ov = OVERLAP / s                           # overlap in map mm
    smallest = a.fs_pt * s
    out = pymupdf.open()
    font = pymupdf.Font("helv"); bold = pymupdf.Font("hebo")
    for n, (x0, x1) in enumerate(((0.0, half + ov / 2), (half - ov / 2, MAP_W)), 1):
        page = out.new_page(width=PW * MM, height=PH * MM)
        w = (x1 - x0) * s
        left = EDGE + (aw - w) / 2
        top = EDGE + LABEL_H + (ah - MAP_H * s) / 2
        clip = pymupdf.Rect((ox + x0 * k) * MM, oy * MM, (ox + x1 * k) * MM, (oy + MAP_H * k) * MM)
        page.show_pdf_page(pymupdf.Rect(left * MM, top * MM, (left + w) * MM, (top + MAP_H * s) * MM), src, 0, clip=clip)
        tw = pymupdf.TextWriter(page.rect)
        lab = S["split.sheet1"] if n == 1 else S["split.sheet2"]
        tw.append(((left) * MM, (EDGE + 4.2) * MM), lab, font=bold, fontsize=LABEL_PT)
        if n == 1:   # the strip sheet 2 is laid on
            sx = left + (half - ov / 2 - x0) * s
            r = pymupdf.Rect(sx * MM, top * MM, (left + w) * MM, (top + MAP_H * s) * MM)
            page.draw_rect(r, color=(0.45, 0.45, 0.45), fill=(0.85, 0.85, 0.85), fill_opacity=0.35, width=0.6, dashes="[3 2] 0")
            t = S["split.tape"]
            tw2 = pymupdf.TextWriter(page.rect)
            tw2.append(((left + w) * MM - font.text_length(t, LABEL_PT), (EDGE + 4.2) * MM), t, font=font, fontsize=LABEL_PT)
            tw2.write_text(page, color=(0.2, 0.2, 0.2))
        else:        # the cut line at the left edge of the map on sheet 2
            page.draw_line(pymupdf.Point(left * MM, (top - 1.5) * MM), pymupdf.Point(left * MM, (top + MAP_H * s + 1.5) * MM),
                           color=(0, 0, 0), width=0.8, dashes="[4 2] 0")
            t = "✂ " + S["split.cut"]
            tw3 = pymupdf.TextWriter(page.rect)
            tw3.append((left * MM, (top - 1.2) * MM), S["split.cut"], font=font, fontsize=LABEL_PT)
            tw3.write_text(page, color=(0, 0, 0))
            tw = pymupdf.TextWriter(page.rect)
            tw.append(((left + w) * MM - bold.text_length(lab, LABEL_PT), (EDGE + 4.2) * MM), lab, font=bold, fontsize=LABEL_PT)
        tw.write_text(page, color=(0.12, 0.14, 0.16))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    out.save(a.out, garbage=3, deflate=True)
    # check, on the printed ink: every mark and the map at least 6.4 mm from every edge (300 dpi render)
    import numpy as np
    worst = 1e9
    for p in pymupdf.open(a.out):
        pm = p.get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
        g = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, -1)
        ys, xs = np.where(g < 245)
        px = 25.4 / 300
        worst = min(worst, xs.min() * px, ys.min() * px, (pm.width - 1 - xs.max()) * px, (pm.height - 1 - ys.max()) * px)
    sheet = "A4" if a.paper == "a4" else "Letter"
    warn = smallest < 9.0
    note = (f"# {os.path.basename(a.out)}\n\nThe journey map on two {sheet} sheets (portrait), split at its middle with a 10 mm overlap.\n\n"
            f"- Scale: {s / k * 100:.1f} % of the {'Tabloid' if abs(k - 1) > 0.01 else 'A3'} print ({s * 100:.1f} % of the A3 layout).\n"
            f"- Smallest type: **{smallest:.1f} pt**." + (" **This is under the 9 pt the map brief asks for.** Print the A3 (or Tabloid) map if you can; on two sheets the smallest labels (station rows, side-quest dots, the key) are smaller than the brief allows.\n" if warn else "\n")
            + f"- Everything printed is {worst:.1f} mm or more from the sheet edges (at least 6.4 mm required).\n"
            f"- How to join: cut sheet 2 along the dashed line at its left edge, lay it on the shaded strip of sheet 1 so the pictures match, tape it from the back.\n"
            f"- Made by `tools/map_split.py` from `{os.path.relpath(a.pdf, ROOT)}`.\n")
    open(os.path.splitext(a.out)[0] + ".md", "w", encoding="utf-8").write(note)
    print(f"{a.out}: 2 pages, scale {s * 100:.1f} % of A3 layout, smallest type {smallest:.2f} pt{' (UNDER 9 pt)' if warn else ''}, "
          f"min distance to the edges {worst:.1f} mm")
    if worst < EDGE - 0.05:
        sys.exit("map_split: something is closer than 6.4 mm to a sheet edge")


if __name__ == "__main__":
    main()
