#!/usr/bin/env python3
"""OP-1: CAD renders used inside the comic panels and the cover-side pictures (judge Q: the camera in the story is the
child's real model). Every part is the CAD solid of experiments/OP-1/cad/op_1.py, posed by its own posed(), rendered
through figlib.R (tools/figure.py). 1 unit = 1 world mm; make_comic.py scales them with p.img(h=...).

Writes: cad-cam-1.svg (the camera, lid 1 on, lying, lid at the left), cad-cam-2.svg (lid 2 on), 
(lid 1 on, seen from the other side: lid at the RIGHT, for a child who aims to the right), cad-tube.svg (the tube
alone, standing), cad-tube-lie.svg (the tube lying), cad-viewer.svg (the viewer standing, rim up).
Run after make_figs.py:  .venv/bin/python content/OP-1/illustrations/make_comic_figs.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402

X = G.X
CAM = [("tube", G.PLA, 0), ("viewer", G.PLA, 0)]


def write(name, parts, view, pose, lid=None, dz=0.0):
    r = G.R(parts, view, 1.0, (0, 0, 0), 0, 0, pose=pose)
    w, h = r.hi[0] - r.lo[0], r.hi[1] - r.lo[1]
    r.dx -= r.dx
    r.dy -= r.dy
    # anchor (0,0,0) moved: recompute dx, dy so the render box starts at (0, 0)
    r.dx, r.dy = 0.0, 0.0
    body = r.svg() + (G.numeral(r, lid, dz) if lid else "")
    open(G.F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {w + 2:.2f} {h + 2:.2f}" '
                               f'width="{w + 2:.2f}mm" height="{h + 2:.2f}mm">{body}</svg>')


if __name__ == "__main__":
    write("cad-cam-1.svg", CAM + [("lid1", G.PLA_LID, 0)], "iso-left", "lie", lid=1)
    write("cad-cam-2.svg", CAM + [("lid2", G.PLA_LID, 0)], "iso-left", "lie", lid=2)
    write("cad-tube.svg", [("tube", G.PLA, 0)], "iso", "stand")
    write("cad-tube-lie.svg", [("tube", G.PLA, 0)], "iso-left", "lie")
    write("cad-viewer.svg", [("viewer", G.PLA, 0)], "iso", "stand")
    print("comic CAD renders written")
