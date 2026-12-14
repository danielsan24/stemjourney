#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Original work, Apache-2.0 (The StemJourney contributors). Nothing adapted from outside sources.
"""MS-1, 12-page comic booklet: CAD renders used inside the comic panels, the cover, the parts tray (BOM page) and
the colouring page. Everything is drawn from the real CAD parts (experiments/MS-1/cad/ms_1.py) with
tools/figure.py, reusing the placements of make_figs.py (its definitions are executed, its step figures are not redrawn).

Run after make_figs.py:  .venv/bin/python content/MS-1/illustrations/make_comic_figs.py
Writes: cad-dev-balance.svg, cad-bal-oops.svg, cad-bal-result.svg, cad-bal-level.svg, cad-foil.svg, cad-saltcap.svg,
cad-block.svg, cad-beam.svg, cad-parts-loose.svg, bom.svg (this folder)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "make_figs.py"), encoding="utf-8").read()
g = {"__file__": os.path.join(HERE, "make_figs.py"), "__name__": "make_figs_defs"}
head = SRC[:SRC.index("# 1. stand: push the foot")]          # placements, helpers, icons, household objects
exec(compile(head, "make_figs.py(defs)", "exec"), g)

Item, render_svg, P, X, INK = g["Item"], g["render_svg"], g["P"], g["X"], g["INK"]
balance, in_pan, foil, saltcap, block_w = g["balance"], g["in_pan"], g["foil"], g["saltcap"], g["block_w"]
FOIL, SALTCAP, FOIL_DZ, icon, place = g["FOIL"], g["SALTCAP"], g["FOIL_DZ"], g["icon"], g["place"]
out = lambda n: os.path.join(HERE, n)
NX = X.NOTCH_X[0]

# 1. the finished balance, iso view, empty (cover, story, colouring page)
its, _, _ = balance(0.0)
render_svg(its, "iso", out("cad-dev-balance.svg"), width_mm=120, margin=3)

# 2. Teo's first try: only the foil ball, left side down (no zero check, the other pan empty)
its, pl, pr = balance(12.0)
its += [foil(in_pan(FOIL, -NX, 12.0, dz=FOIL_DZ), inside=pl)]
render_svg(its, "front-high", out("cad-bal-oops.svg"), width_mm=90, margin=2)

# 3. the fair test: foil ball up, salt cap down
its, pl, pr = balance(-9.0)
its += [foil(in_pan(FOIL, -NX, -9.0, dz=FOIL_DZ), inside=pl)] + saltcap(in_pan(SALTCAP, NX, -9.0), inside=pr)
render_svg(its, "front-high", out("cad-bal-result.svg"), width_mm=90, margin=2)

# 4. level: 5 blocks against the salt cap
its, pl, pr = balance(0.0)
its += [Item(P["block"], block_w(-NX, k, 0.0), "leaf", inside=pl) for k in range(5)]
its += saltcap(in_pan(SALTCAP, NX, 0.0), inside=pr)
render_svg(its, "front-high", out("cad-bal-level.svg"), width_mm=90, margin=2)

# 5. loose props held by the characters
render_svg([foil()], "front-high", out("cad-foil.svg"), width_mm=30, margin=0.8)
render_svg(saltcap(), "front-high", out("cad-saltcap.svg"), width_mm=30, margin=0.8)
render_svg([Item(P["block"], None, "leaf")], "front-high", out("cad-block.svg"), width_mm=30, margin=0.8)


# 5b. fx1-10 (judge D r10): before the build the parts are LOOSE. The beam alone (with its pointer and glued lid), held
# up by Pia in panel 6, and the other printed parts lying on the mat (stand, foot, 2 pans, 2 riders, pin, 8 blocks).
render_svg([Item(P["beam"], g["beam_w"](0.0), "sun"), g["coin_item"](0.0)], "front", out("cad-beam.svg"), width_mm=60, margin=0.8)


def _loose():
    import numpy as _np
    M = g["M"]
    its = []

    def put(key, col, fn, dx, dy):
        sh = P[key]
        bb = sh.bounding_box()
        its.append(Item(sh, M(lambda a, b, c: tuple(_np.array(fn(a - bb.center().X, b - bb.center().Y, c - bb.min.Z if fn is flat else c)) + _np.array((dx, dy, 0.0)))), col))
    flat = lambda a, b, c: (a, b, c)
    put("col", "sky", flat, -95, 110)
    put("foot", "sky", flat, 70, 120)
    put("pan", "coral", flat, 90, -50)
    put("pan", "coral", flat, 155, -50)
    put("rider", "plum", flat, -140, -10)
    put("rider", "plum", flat, -115, -10)
    put("pin", "plum", flat, -60, -10)
    for k in range(8):
        r, c = divmod(k, 4)
        put("block", "leaf", flat, -120 + c * 42 + r * 18, -60 - r * 40)
    return its


render_svg(_loose(), "iso", out("cad-parts-loose.svg"), width_mm=120, margin=2)


# 6. parts tray for the BOM page: every printed part drawn alone from its CAD shape, xN and its booklet name.
# Drawn 1 unit = 1 mm at print size (182 mm wide); names 4.0 mm = 11.3 pt.
def bom():
    # fx1-10: one row of 8 tiles (count above the name), so the p2 Grown-up check fits with line-height >= 1.35 (judge R)
    entries = [("stand", 1, "stand"), ("foot", 1, "foot"), ("beam", 1, "beam"), ("pan", 2, "pan"),
               ("rider", 2, "rider"), ("pin", 1, "pin M"), ("block", 8, "block"), ("lid", 1, "lid")]
    W, gap, ch = 182.0, 1.6, 22.0   # d12-1: 28 -> 22 mm (count and name on one line) to make room for the who's who strip
    cw = (W - 7 * gap) / 8
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {ch}" width="{W}mm" height="{ch}mm">']
    for i, (key, n, name) in enumerate(entries):
        x, y = i * (cw + gap), 0.0
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{ch}" rx="3" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>')
        s, _, _ = place(icon(key), x + 2, y + 1.5, cw - 4, ch - 8.0)
        o.append(s)
        o.append(f'<text x="{x + cw / 2:.2f}" y="{y + ch - 2.4:.2f}" text-anchor="middle" font-family="Avenir Next, Helvetica, '
                 f'Arial, sans-serif" font-size="4.0" fill="{INK}"><tspan font-weight="800">×{n}</tspan> '
                 f'<tspan font-weight="600">{name}</tspan></text>')
    o.append("</svg>")
    open(out("bom.svg"), "w").write("".join(o))

bom()
print("comic CAD figures written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
