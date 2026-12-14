#!/usr/bin/env python3
"""MC-2, 12-page comic booklet: CAD renders used inside the comic panels, the cover, the parts tray (BOM page) and
the colouring page. Everything is drawn from the real CAD parts (experiments/MC-2/cad/mc_2.py) with
tools/figure.py, reusing the placements of make_figs.py (its definitions are executed, its figures are not redrawn).

Run after make_figs.py:  .venv/bin/python content/MC-2/illustrations/make_comic_figs.py
Writes: cad-dev-round.svg, cad-dev-snail.svg, cad-dev-egg-bird.svg, cad-cams.svg, bom.svg (this folder)."""
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "make_figs.py"), encoding="utf-8").read()
g = {"__file__": os.path.join(HERE, "make_figs.py"), "__name__": "make_figs_defs"}
head = SRC[:SRC.index("# ---- step 1:")]                       # placements, helpers, icons (no figures written)
exec(compile(head, "make_figs.py(defs)", "exec"), g)
ret = SRC[SRC.index("# ---- story return"):SRC.index("# ---------------- try it: cutaway")]
exec(compile(ret, "make_figs.py(return_machine)", "exec"), g)   # writes fig_tmp/return_machine.svg (machine + Pia's bird)

Item, render_svg, P, X, machine, tmp, INK = g["Item"], g["render_svg"], g["P"], g["X"], g["machine"], g["tmp"], g["INK"]
icon, place, PALETTE = g["icon"], g["place"], g["PALETTE"]
out = lambda n: os.path.join(HERE, n)

# 1. the machine with each cam, iso view, plain paper dancer in the follower (story panels, cover, colouring page)
it, _ = machine("round", 0)
render_svg(it, "iso", out("cad-dev-round.svg"), width_mm=120, margin=3)
it, _ = machine("snail", 200)
render_svg(it, "iso", out("cad-dev-snail.svg"), width_mm=120, margin=3)
# fx3-0 (prereview: panels 13 and 15 showed the same follower state): panel 15 ('up... up... FLOP') shows the snail
# cam just before its drop, follower at its highest; panel 13 (the backwards jam) the lowest state, at the step
reading = g["reading"]
_phi_hi = max(range(0, 360, 2), key=lambda a: reading("snail", a))
print("snail phi 200 reading", round(reading("snail", 200), 1), "| highest at phi", _phi_hi, round(reading("snail", _phi_hi), 1))
it, _ = machine("snail", _phi_hi)
render_svg(it, "iso", out("cad-dev-snail-high.svg"), width_mm=120, margin=3)
# panel 13 (backwards jam): turning backwards the follower runs down the ramp to the foot of the step and stops there,
# so the jam is drawn at the lowest reading, just after the drop
_phi_lo = min(range(0, 360, 2), key=lambda a: reading("snail", a))
print("snail lowest at phi", _phi_lo, round(reading("snail", _phi_lo), 1))
it, _ = machine("snail", _phi_lo)
render_svg(it, "iso", out("cad-dev-snail-low.svg"), width_mm=120, margin=3)
shutil.copy(tmp("return_machine.svg"), out("cad-dev-egg-bird.svg"))
t = open(out("cad-dev-egg-bird.svg")).read()
open(out("cad-dev-egg-bird.svg"), "w").write(re.sub(r"<!--EGG[^>]*-->", "", t))

# 2. the three cams lying on the bench (top view), side by side
for key, col in (("round", "sun"), ("egg", "sun"), ("snail", "sun")):
    render_svg([Item(P[key], None, col)], "top", tmp(f"cam-top-{key}.svg"), width_mm=50, margin=1.5)


# 3. parts tray for the BOM page: every printed part drawn alone from its CAD shape, x N and its booklet name.
# Drawn 1 unit = 1 mm at print size (182 mm wide); names 4.0 mm = 11.3 pt.
def bom():
    entries = [("base", 1, "base"), ("plate", 2, "side plate"), ("bridge", 1, "bridge"), ("bush", 2, "bushing M"),
               ("shaft", 1, "shaft M"), ("disc", 1, "crank disc"), ("follower", 1, "follower M"),
               ("cam-round", 1, "round cam"), ("cam-egg", 1, "egg cam"), ("cam-snail", 1, "snail cam")]
    W, cw, ch, gap = 182.0, 34.4, 19.0, 2.0   # fx3-0: 28 -> 25; fx3-10: 22.5 (page 2 fit: pause/resume, workspace lines); fx3-13: 19 (r13 safety lines)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {2 * ch + gap}" width="{W}mm" height="{2 * ch + gap}mm">']
    for i, (key, n, name) in enumerate(entries):
        r, c = divmod(i, 5)
        x, y = c * (cw + gap), r * (ch + gap)
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw}" height="{ch}" rx="3" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>')
        path = tmp(f"cam-top-{key[4:]}.svg") if key.startswith("cam-") else icon(key)
        s, _, _ = place(path, x + 3, y + 1.2, cw - 6, ch - 8.6)
        o.append(s)
        o.append(f'<text x="{x + cw / 2:.2f}" y="{y + ch - 2.8:.2f}" text-anchor="middle" font-family="Avenir Next, Helvetica, '
                 f'Arial, sans-serif" font-size="4.0" fill="{INK}"><tspan font-weight="800">×{n}</tspan> '
                 f'<tspan font-weight="600">{name}</tspan></text>')
    o.append("</svg>")
    open(out("bom.svg"), "w").write("".join(o))


bom()
shutil.copy(tmp("cam-top-snail.svg"), out("cad-cam-snail-top.svg"))
shutil.copy(tmp("cam-top-egg.svg"), out("cad-cam-egg-top.svg"))
shutil.copy(tmp("cam-top-round.svg"), out("cad-cam-round-top.svg"))
# fx3-10 (judge Q r9, judges D r10): the snail cam alone, seen from the crank side (same view and turn as the Guess
# first picture), for the close-ups in panels 13 and 15, where curved crank arrows are drawn round it
render_svg([Item(P["snail"], g["cam_w"](180), "sun")], "side", out("cad-cam-snail-side.svg"), width_mm=50, margin=1.5)
# fx3-16 (judge D r16): the round cam alone in the Guess first view (cam_w(0), side), for Teo's enlarged card (page 5)
render_svg([Item(P["round"], g["cam_w"](0), "sun")], "side", out("cad-cam-round-side.svg"), width_mm=50, margin=1.5)
print("comic CAD figures written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
