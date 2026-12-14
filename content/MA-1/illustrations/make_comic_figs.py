#!/usr/bin/env python3
"""MA-1, 12-page comic booklet: CAD renders used inside the comic panels, the cover, the parts tray (BOM page) and
the colouring page. Everything is drawn from the real CAD parts (experiments/MA-1/cad/ma_1.py) with
tools/figure.py, reusing the placements of make_figs.py (its definitions are executed, its figures are not redrawn).

Run after make_figs.py:  .venv/bin/python content/MA-1/illustrations/make_comic_figs.py
Writes: cad-ride-tri.svg, cad-ride-round.svg, cad-ride-book.svg, cad-tri-end.svg, cad-round-end.svg, cad-gate-top.svg,
bom.svg (this folder)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "make_figs.py"), encoding="utf-8").read()
g = {"__file__": os.path.join(HERE, "make_figs.py"), "__name__": "make_figs_defs"}
head = SRC[:SRC.index("_ti, _tl = tray()")]                      # CAD, placements and helpers (no figures written)
exec(compile(head, "make_figs.py(defs)", "exec"), g)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import nest_svg  # noqa: E402

Item, render_svg, P, X, M = g["Item"], g["render_svg"], g["P"], g["X"], g["M"]
tri, rnd, book, table, PITCH, Box, Align = g["tri"], g["rnd"], g["book"], g["table"], g["PITCH"], g["Box"], g["Align"]
out = lambda n: os.path.join(HERE, n)
INK = "#1f2328"

# 1. the ride: the cardboard strip on three triangle rollers (and on three round ones), iso view
ride_t = [tri(-PITCH, 0), tri(0, 37), tri(PITCH, 74), book(0)]
render_svg(ride_t, "front", out("cad-ride-tri.svg"), width_mm=120, margin=2)
render_svg([rnd(-PITCH), rnd(0), rnd(PITCH), book(0)], "front", out("cad-ride-round.svg"), width_mm=120, margin=2)
# Ines's heavy book of bus notes (story only: a 22 x 15 x 3 cm box) riding on the three triangle rollers
BUS_BOOK = Box(220, 150, 26, align=(Align.CENTER, Align.MIN, Align.MIN))
bk = Item(BUS_BOOK, M(lambda x, y, z: (x, y - 59, X.WIDTH + z)), "sky")
render_svg([tri(-PITCH, 10), tri(0, 47), tri(PITCH, 84), bk], "front", out("cad-ride-book.svg"), width_mm=120, margin=2)

# fx4-11 (judge D r11, p9 panel 13): Ride 2 with a ground line under the triangle rollers, the brown cardboard on
# top and a child's flat hand (Pia's light peach skin) pushing it by the back edge
exec(compile(SRC[SRC.index("def arm_shape():"):SRC.index("# ---------------- 3. book on top")], "make_figs.py(arm)", "exec"), g)
_arm = g["arm"](-80, X.WIDTH + 5)
_arm.colour = "#f3d2b3"
_card = Item(Box(300, 80, 9, align=(Align.CENTER, Align.MIN, Align.MIN)), M(lambda x, y, z: (x, y - 24, X.WIDTH + z)), g["CARDBOARD"])   # drawn 9 mm thick so it reads at comic scale
_arm = g["arm"](-80, X.WIDTH + 9)
_arm.colour = "#f3d2b3"
render_svg([g["table"](-200, 160), tri(-PITCH, 0), tri(0, 37), tri(PITCH, 74), _card, _arm], "front",
           out("cad-ride-push.svg"), width_mm=120, margin=2)

# 2. loose parts seen end-on / from above (bench close-up in the story)
render_svg([Item(P["roller_tri"], None, "sun")], "top", out("cad-tri-end.svg"), width_mm=40, margin=1.5)
render_svg([Item(P["roller_round"], None, "coral")], "top", out("cad-round-end.svg"), width_mm=40, margin=1.5)
render_svg([Item(P["gate"], None, "sky")], "top", out("cad-gate-top.svg"), width_mm=80, margin=1.5)


# 3. parts tray for the BOM page: every printed part drawn alone from its CAD shape, x N and its booklet name.
# Drawn 1 unit = 1 mm at print size (182 mm wide); names 4.0 mm = 11.3 pt.
def bom():
    entries = [("gate", "sky", 1, "width gate"), ("roller_tri", "sun", 3, "triangle roller"),
               ("roller_round", "coral", 3, "round roller"), ("insert_S", "plum", 1, "insert S"),
               ("insert_M", "plum", 1, "insert M"), ("insert_L", "plum", 1, "insert L")]
    W, cols, gap, ch = 182.0, 6, 2.5, 30.0
    cw = (W - (cols - 1) * gap) / cols
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {ch}" width="{W}mm" height="{ch}mm">']
    for i, (key, col, n, name) in enumerate(entries):
        x = i * (cw + gap)
        o.append(f'<rect x="{x:.2f}" y="0" width="{cw:.2f}" height="{ch}" rx="3" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>')
        tmp = out(f"_bom_{key}.svg")
        render_svg([Item(P[key], None, col)], "iso", tmp, width_mm=40, margin=1.0)
        bw, bh = cw - 6, ch - 13.5
        s, w, h = nest_svg(tmp, 0, 0, h=bh)
        if w > bw:
            s, w, h = nest_svg(tmp, 0, 0, w=bw)
        os.remove(tmp)
        o.append(f'<g transform="translate({x + (cw - w) / 2:.2f},{2 + (bh - h) / 2:.2f})">{s}</g>')
        F = 'font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="3.9" text-anchor="middle"'
        o.append(f'<text x="{x + cw / 2:.2f}" y="{ch - 7.4:.2f}" {F} font-weight="800" fill="{INK}">×{n}</text>'
                 f'<text x="{x + cw / 2:.2f}" y="{ch - 2.6:.2f}" {F} font-weight="600" fill="{INK}">{name}</text>')
    o.append("</svg>")
    open(out("bom.svg"), "w").write("".join(o))


bom()
print("comic CAD figures written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
