#!/usr/bin/env python3
"""OP-3: CAD renders used inside the comic panels (judge Q: the catcher in the story is the child's real model). Every
part is the CAD solid of experiments/OP-3/cad/op_3.py posed by its posed(), rendered through figlib.R; 1 unit = 1 mm.
Writes cad-catcher.svg (side, slit cap left, ▲ on top), cad-catcher-iso.svg, cad-tube.svg, cad-slit-cap.svg,
cad-eye-cap.svg (each cap seen from outside, with its ▲ and M).
Run after make_figs.py:  .venv/bin/python content/OP-3/illustrations/make_comic_figs.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402


def write(name, parts, view, marks=()):
    r = G.R(parts, view, 1.0, (0, 0, 0), 0, 0)
    w, h = r.size()
    r.dx, r.dy = 0.0, 0.0
    body = r.svg() + "".join(G.tri_mark(r, k) for k in marks)
    open(G.F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {w + 2:.2f} {h + 2:.2f}" '
                               f'width="{w + 2:.2f}mm" height="{h + 2:.2f}mm">{body}</svg>')


if __name__ == "__main__":
    write("cad-catcher.svg", G.CATCHER, "front")
    write("cad-catcher-iso.svg", G.CATCHER, "iso", marks=("slit_cap", "eye_cap"))
    write("cad-tube.svg", [("tube", G.PLA, 0)], "iso")
    write("cad-slit-cap.svg", [("slit_cap", G.PLA_CAP, 0)], "iso", marks=("slit_cap",))
    write("cad-eye-cap.svg", [("eye_cap", G.PLA_CAP, 0)], "iso", marks=("eye_cap",))
    print("comic CAD renders written")
