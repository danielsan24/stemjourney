#!/usr/bin/env python3
"""BI-2: CAD renders used INSIDE the story (comic pages, cover and page-14 activity), through cadfig.py and the posing
functions of experiments/BI-2/cad/bi_2.py. Before page 11 the comic uses only cad-frame-empty.svg (the empty window
frame), cad-frame-day1.svg (four beans on the bean line, no root) and cad-frame-back.svg (seen from behind: the back
plate only). The renders with roots (cad-frame-roots.svg, cad-frame-turned.svg, cad-frame-d2.svg, cad-frame-d6.svg) are
used on pages 11, 12 and 14 only.

Run: .venv/bin/python content/BI-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
YB = M.YB

# roots in viewer coordinates (mm on the window), from each bean's scar (make_figs.DAY1: usual, upside down, on its side, usual)
R_DAY5 = [[(-30, YB - 3), (-30, YB - 14), (-29, YB - 27)],
          [(-10, YB + 3), (-8, YB + 9), (-4, YB + 8), (-3, YB + 1), (-3, YB - 12), (-4, YB - 24)],
          [(7, YB), (3, YB - 2), (1.5, YB - 8), (1.5, YB - 20)],
          [(30, YB - 3), (30.5, YB - 16), (30, YB - 31)]]
R_TURNED = [[(-30, YB - 3), (-30, YB - 30), (-31, YB - 36), (-35, YB - 39)],
            [(-10, YB + 3), (-8, YB + 9), (-4, YB + 8), (-3, YB + 1), (-3, YB - 26), (-4, YB - 32), (-8, YB - 35)],
            [(7, YB), (3, YB - 2), (1.5, YB - 8), (1.5, YB - 24), (0.5, YB - 29), (-3, YB - 32)],
            [(30, YB - 3), (30.5, YB - 32), (29.5, YB - 38), (26, YB - 41)]]
R_DAY2 = [[(-10, YB + 3), (-9.5, YB + 6)]]
R_DAY6 = [[(-30, YB - 3), (-30, YB - 30), (-29, YB - 50)],
          [(-10, YB + 3), (-8, YB + 9), (-4, YB + 8), (-3, YB + 1), (-3, YB - 25), (-4, YB - 48)],
          [(7, YB), (3, YB - 2), (1.5, YB - 8), (1.5, YB - 30), (2, YB - 46)],
          [(30, YB - 3), (30.5, YB - 30), (30, YB - 52)]]
S_DAY6 = [[(-29, YB - 3), (-23, YB - 6), (-20, YB), (-20.5, YB + 9), (-21, YB + 15)]]      # from the scar side, then up


def standing(name, title, clips=(), roots=None, shoots=None, hide=None, turned=False, view=M.VIEW, w=60.0, back=True):
    f, its = M.standing(clips=clips, turned=turned, back=back)
    P = C.Proj(its, view)
    reg = C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    front = view[1] > -90 and view[1] < 90 if isinstance(view, tuple) else True
    ex = (lambda n: M.window_content(Fr, f, roots=roots, shoots=shoots, hide=hide) if n == "frame" else "") if front else None
    body = Fr.draw(lw=0.3, extra=ex)
    open(F(name), "w").write(C.svg(w, h, body, title=title))


def main():
    Fr = C.frame([C.frame_v()], "top", (0, 0, 60.0, 54.0), pad=0.01)
    open(F("cad-frame-empty.svg"), "w").write(C.svg(60.0, 54.0, Fr.draw(lw=0.35), title="The window frame (CAD render): an empty square window with a millimetre grid, an up arrow and the bean line."))
    standing("cad-frame-day1.svg", "The window frame standing in the stand (CAD render) with the pouch: four soaked beans on the bean line, no root.")
    standing("cad-frame-back.svg", "The window frame standing in the stand, seen from behind (CAD render): only the back plate shows.",
             view=(22, 204))
    standing("cad-frame-roots.svg", "The window frame in the stand (CAD render), day 5: every root has grown down; the upside-down bean's "
             "root came out pointing up, curved round and grew down. Day-marker clips 3, 4 and 5 on the flange, each lower.",
             clips=[(3, YB - 12), (4, YB - 21.5), (5, YB - 31)], roots=R_DAY5)
    standing("cad-frame-turned.svg", "The window frame turned a quarter turn in the stand (CAD render), next day: the old part of each "
             "root lies sideways; only the tip has bent down.", roots=R_TURNED, turned=True)
    standing("cad-frame-before.svg", "The window frame upright in the stand (CAD render) before the turn: every root has grown down.",
             roots=[q[:-2] + [(q[-3][0], q[-3][1] - 6)] for q in R_TURNED])
    standing("cad-frame-d2.svg", "Day 2 (CAD render): one tiny root on one bean; clip 2 on the flange.", clips=[(2, YB - 1)], roots=R_DAY2)
    standing("cad-frame-d6.svg", "Day 6 (CAD render): long roots going down, a small shoot going up with one leaf; clip 6 on the flange.",
             clips=[(6, YB - 50)], roots=R_DAY6, shoots=S_DAY6)
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
