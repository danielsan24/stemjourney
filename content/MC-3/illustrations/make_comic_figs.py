#!/usr/bin/env python3
"""MC-3, 12-page comic booklet: CAD renders used inside the comic panels, the cover, the parts tray (BOM page) and
the colouring page. Everything is drawn from the real CAD parts (experiments/MC-3/cad/mc_3.py, the MC-1 pin)
with tools/figure.py, reusing the placements of make_figs.py (its definitions are executed, its figures are not redrawn).

Run after make_figs.py:  .venv/bin/python content/MC-3/illustrations/make_comic_figs.py
Writes: cad-pulleys.svg, cad-b.svg, cad-c.svg, cad-c-story.svg, bom.svg (this folder)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
g = {"__file__": os.path.join(HERE, "make_figs.py"), "__name__": "make_figs_defs"}   # the __main__ block is skipped
exec(compile(open(os.path.join(HERE, "make_figs.py"), encoding="utf-8").read(), "make_figs.py(defs)", "exec"), g)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import nest_svg  # noqa: E402

Item, render_svg, P, pulley = g["Item"], g["render_svg"], g["P"], g["pulley"]
out = lambda n: os.path.join(HERE, n)
INK = "#1f2328"

# 1. the two pulleys (block + wheel + pin), lying side by side on the bench: hook end up and hook end down
render_svg(pulley((0, 0, 0)) + pulley((70, 0, 0), moving=True), "front", out("cad-pulleys.svg"), width_mm=60, margin=1.5)

# 2. set-up B (one wheel at the top) and set-up C (a wheel that moves), as the child builds them on the door handle
for name, fn in (("cad-b.svg", g["setup_fixed"]), ("cad-c.svg", g["setup_moving"])):
    items, arrows = fn()
    render_svg(items, "front", out(name), width_mm=60, margin=1.5)
    g["drop_specks"](out(name))


# 2b. set-up C for the story panels: the same threading, the gauge further out to the right so a character's hands
# can hold its end without covering the string (setup_moving() in make_figs.py, gauge moved only)
def setup_c_story(gx=48.0, gz=-215.0):
    np, polyline, arc, RS = g["np"], g["polyline"], g["arc"], g["RS"]
    o, m = (0.0, 0.0, 0.0), (-14.0, 0.0, -140.0)
    items = pulley(o) + g["anchor"]((0, 0, g["HOOK_CUP"])) + pulley(m, moving=True)
    sh, tie = g["string_hook_at"]((-4.0, 0.0, g["RING_C"] - g["X"].RING_R_IN), down=True, plane="xz")
    gi, labs, sEnd, grip = g["gauge_items"]((0, 0, gz), up=True, slider_dx=0.6 * g["B_STRETCH"])
    gshift = np.array([RS + gx - sEnd[0], 0, 0])
    g["shifted"](gi, gshift)
    sEnd = sEnd + gshift
    under, over = arc(m, RS, 0, -180), arc(o, RS, 180, 0)
    items += [sh] + polyline([tie, under[0]]) + polyline(under) + polyline([under[-1], over[0]]) + polyline(over) \
        + polyline([over[-1], tuple(sEnd)]) + gi
    bi, neck = g["hung_bottle"]((m[0] - 2.0, 0.0, m[2] - g["HOOK_CUP"]))
    return items + bi


render_svg(setup_c_story(), "front", out("cad-c-story.svg"), width_mm=60, margin=1.5)
g["drop_specks"](out("cad-c-story.svg"))
# fx5-10 (judge D r10, p. 9 panel 2): the same set-up while Pia pulls: the gauge further down and out, at a child's
# chest height, so both her hands hold its end (strings and threading unchanged; only the gauge strand is longer)
render_svg(setup_c_story(gx=85.0, gz=-420.0), "front", out("cad-c-pull.svg"), width_mm=60, margin=1.5)
g["drop_specks"](out("cad-c-pull.svg"))


# 3. parts tray for the BOM page: every printed part drawn alone from its CAD shape, x N and its booklet name.
# Drawn 1 unit = 1 mm at print size (182 mm wide); names 3.9 mm = 11 pt.
def bom():
    entries = [("wheel", "sun", 2, "wheel"), ("block", "sky", 2, "block"), ("pin", "plum", 3, "pin M"),
               ("bh", "coral", 1, "bottle hook"), ("sh", "plum", 1, "string hook"), ("gb", "leaf", 1, "gauge tube"),
               ("gs", "coral", 1, "gauge slider")]
    W, cols, gap, ch = 182.0, 7, 2.0, 22.0     # fx5-11: 30 -> 25 mm; d12-5: 25 -> 22 mm (who's who strip; labels unchanged, 11 pt)
    cw = (W - (cols - 1) * gap) / cols
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {ch}" width="{W}mm" height="{ch}mm">']
    for i, (key, col, n, name) in enumerate(entries):
        x = i * (cw + gap)
        o.append(f'<rect x="{x:.2f}" y="0" width="{cw:.2f}" height="{ch}" rx="3" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>')
        tmp = out(f"_bom_{key}.svg")
        # fx5-9 (judge Q r9): the gauge tube prints roof-down; turn it roof-up so the icon shows the pointer slot and wing
        fr = g["T"](g["np"].diag([1.0, -1.0, -1.0]), (0, 0, 0)) if key == "gb" else None
        render_svg([Item(P[key], fr, col)], "iso", tmp, width_mm=40, margin=1.0)
        bw, bh = cw - 4, ch - 13.5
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
