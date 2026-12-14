#!/usr/bin/env python3
"""LO-2: CAD renders of the counter used INSIDE the story (comic pages and cover). Parts are the CAD solids of
experiments/LO-2/cad/lo_2.py through cadfig.py, posed with lo_2.Counter (cadfig.counter), the projections of make_figs.py.

Answer discipline: the renders used before page 11 (cad-counter.svg, cad-wheel.svg) show the rest state 0 0 0 0 (turn 0)
or one loose wheel. The renders of a reading (cad-w4-one.svg, cad-1011.svg) are used only on pages 11 and 12, after the
reveal.

Run: .venv/bin/python content/LO-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)


def render(name, title, P, w=80.0, region=None, extra=None, circle=False):
    reg = region or C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = Fr.paint(None, 0.3)
    if extra:
        o += extra(Fr)
    if region:      # a crop: clip to the region (a circle for a close-up)
        cid = name[:-4].replace("-", "") + "clip"
        shape = (f'<circle cx="{w / 2:.2f}" cy="{h / 2:.2f}" r="{min(w, h) / 2:.2f}"/>' if circle else
                 f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}"/>')
        o = f'<defs><clipPath id="{cid}">{shape}</clipPath></defs><g clip-path="url(#{cid})">{o}</g>'
        if circle:
            o += f'<circle cx="{w / 2:.2f}" cy="{h / 2:.2f}" r="{min(w, h) / 2 - 0.3:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.6"/>'
    open(F(name), "w").write(C.svg(w, h, o, title=title))


def main():
    render("cad-counter.svg", "The printed counter (CAD render) seen from the front a little above, at the start: the base, the "
           "crank with its round knob at the left, wheels 1 and 2 in front, wheels 3 and 4 higher behind them; every wheel at 0.",
           M.proj(view=M.SLANT))
    render("cad-wheel.svg", "One wheel of the counter (CAD render), loose: a round plate with four slots, two pins on top, 1 0 1 0 "
           "cut round it.", C.Proj([C.Item("wheel")], (40, 0)))
    render("cad-wheel-top.svg", "One loose wheel of the counter (CAD render) from above: four slots, two pins, the cut marks 1, 0, "
           "1, 0 round its middle.", C.Proj([C.Item("wheel")], (90, 0)))
    st, _ = C.counter("0100", 4)
    P = M.proj(view=M.TOP, state=st)
    x, y, z = C.FEAT[("wheel 4", "centre_top")]["xyz"]
    cx, cy = P.p((x, y - 6.0, z))
    render("cad-w4-one.svg", "Close-up from above of wheel 4 after a wrong start: the arrow on its pin and the 1 next to it "
           "(after the reveal).", P, w=40.0, region=(cx - 16, cy - 16, cx + 16, cy + 16),
           extra=lambda Fr: M.ring(*Fr.w(M.read_pt("w4", "1")), 3.0, w=0.8), circle=True)
    st, _ = C.counter("0000", 11)
    render("cad-1011.svg", "The counter from above at turn 11: wheel 4 shows 1, wheel 3 shows 0, wheel 2 shows 1, wheel 1 "
           "shows 1 (after the reveal).", M.proj(view=M.TOP, state=st))
    print("comic renders written")


if __name__ == "__main__":
    main()
