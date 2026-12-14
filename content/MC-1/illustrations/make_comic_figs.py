#!/usr/bin/env python3
"""MC-1, 12-page comic booklet: CAD renders used inside the comic panels, the cover, the parts tray (BOM page) and
the colouring page. Everything is drawn from the real CAD parts (experiments/MC-1/cad/mc_1.py) with
tools/figure.py, reusing the placements and helpers of make_figs.py (its definitions are executed, its figures are not
redrawn).

Run after make_figs.py:  .venv/bin/python content/MC-1/illustrations/make_comic_figs.py
Writes: cad-dev-pair.svg, cad-dev-train.svg, cad-g15-top.svg, choice-knob45.svg, choice-knob30.svg, bom.svg (this folder)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "make_figs.py"), encoding="utf-8").read()
g = {"__file__": os.path.join(HERE, "make_figs.py"), "__name__": "make_figs_defs"}
head = SRC[:SRC.index('render(tray(), "iso", "parts.svg"')]      # placements, helpers, icons (no figures written)
exec(compile(head, "make_figs.py(defs)", "exec"), g)

Item, render_svg, X, P, R = g["Item"], g["render_svg"], g["X"], g["P"], g["R"]
gear_i, pin_i, flag_i, crank_i, BOARD = g["gear_i"], g["pin_i"], g["flag_i"], g["crank_i"], g["BOARD"]
strip_deb, take_probes, gear_arrow, arrow_probes = g["strip_deb"], g["take_probes"], g["gear_arrow"], g["arrow_probes"]
icon, nest, INK, at, pin_on, flag_tape = g["icon"], g["nest"], g["INK"], g["at"], g["pin_on"], g["flag_tape"]
out = lambda n: os.path.join(HERE, n)

# 1. the built pair (knob in the big gear; no flag since HUMAN_DIRECTIVES 12) and the three-gear train, iso view: story panels,
#    cover, colouring page
pair = BOARD + [gear_i("A"), gear_i("D"), pin_i("A"), pin_i("D"), crank_i("A", 30)]
strip_deb(render_svg(pair, "iso", out("cad-dev-pair.svg"), width_mm=120, margin=2))
train = BOARD + [gear_i("A"), gear_i("B"), gear_i("C"), pin_i("A"), pin_i("B"), pin_i("C"), crank_i("A", 30)]
strip_deb(render_svg(train, "iso", out("cad-dev-train.svg"), width_mm=120, margin=2))

# 2. the small gear from above with the white direction arrow (the story's close-up of "the small arrow")
pth = render_svg([Item(P["g15"], at((0, 0), R["D"], 0), "coral", bias=200),
                  Item(P["pin_head"], pin_on((0, 0), 0), "plum", bias=300)],
                 "top", out("cad-g15-top.svg"), width_mm=60, margin=2,
                 labels=[(*xyz, "@@" + k) for k, xyz in arrow_probes("a", (0, 0), R["D"], 15, zface=X.GEAR_T).items()])
pos = take_probes(pth)
t = open(pth).read()
open(pth, "w").write(t[:t.rindex("</svg>")] + gear_arrow(pos["a_t"], pos["a_h"]) + "</svg>")


# 2b. judge C r10 (fx2-10): the 6-8 'Try this too: your choice!' pick-a-picture thumbnails: the same three-gear train
#     from above, knob in the big 45 gear or in the middle 30 gear, the knob ringed in coral
import math  # noqa: E402
for tag, key, rr in (("45", "A", 30), ("30", "B", 20)):
    h_ = X.HOLES[key][0]; c_, s_ = math.cos(math.radians(R[key])), math.sin(math.radians(R[key]))
    kxyz = (h_[0] + rr * s_, h_[1] - rr * c_, g["GZ"] + X.GEAR_T + X.CRANK_BODY_L)
    pth = render_svg(BOARD + [gear_i("A"), gear_i("B"), gear_i("C"), pin_i("A"), pin_i("B"), pin_i("C"), crank_i(key, rr)],
                     "top", out(f"choice-knob{tag}.svg"), width_mm=60, margin=2, labels=[(*kxyz, "@@knob")])
    pos = take_probes(pth); strip_deb(pth)
    t = open(pth).read(); vb = [float(v) for v in t.split('viewBox="')[1].split('"')[0].split()]
    rk = vb[2] * 0.075
    open(pth, "w").write(t[:t.rindex("</svg>")] + f'<circle cx="{pos["knob"][0]:.2f}" cy="{pos["knob"][1]:.2f}" r="{rk:.2f}" '
                         f'fill="none" stroke="#ffffff" stroke-width="{rk * 0.5:.2f}"/><circle cx="{pos["knob"][0]:.2f}" '
                         f'cy="{pos["knob"][1]:.2f}" r="{rk:.2f}" fill="none" stroke="#d4553a" stroke-width="{rk * 0.28:.2f}"/></svg>')


# 3. parts tray for the BOM page: every printed part drawn alone from its CAD shape, x N and its booklet name.
#    Drawn 1 unit = 1 mm at print size (182 mm wide); names 4.0 mm = 11.3 pt.
def bom():
    entries = [("board", 1, "board"), ("g45", 1, "gear 45"), ("g30", 1, "gear 30"), ("g15", 1, "gear 15"),
               ("pin", 3, "pin M"), ("knob", 1, "crank knob")]
    W, gap = 182.0, 2.4
    cw, ch = (W - 5 * gap) / 6, 27.0
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {ch}" width="{W}mm" height="{ch}mm">']
    for i, (key, n, name) in enumerate(entries):
        x = i * (cw + gap)
        o.append(f'<rect x="{x:.2f}" y="0" width="{cw:.2f}" height="{ch}" rx="3" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>')
        o.append(nest(icon(key), x + 2.5, 1.6, cw - 5, ch - 10.0))
        o.append(f'<text x="{x + cw / 2:.2f}" y="{ch - 3.6:.2f}" text-anchor="middle" font-family="Avenir Next, Helvetica, '
                 f'Arial, sans-serif" font-size="4.0" fill="{INK}"><tspan font-weight="800">×{n}</tspan> '
                 f'<tspan font-weight="600">{name}</tspan></text>')
    o.append("</svg>")
    open(out("bom.svg"), "w").write("".join(o))


bom()
print("comic CAD figures written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
