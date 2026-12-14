#!/usr/bin/env python3
"""LO-1: CAD renders of the secret wheel used INSIDE the story (comic pages and cover). Parts are the CAD solids
(experiments/LO-1/cad/lo_1.py, posed by lo_1.posed) through cadfig.py, the projections of make_figs.py. Every render
shows the wheel at the start (the two dots together, A next to A): no word can be read off it. Turned wheels in the comic
(panels 7, 13, 14) are drawn small, letters not legible, and the scraps carry the words.

Run: .venv/bin/python content/LO-1/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)


def render(name, title, view, w=80.0, clicks=0, mask=False):
    P = M.proj(view=view, clicks=clicks)
    reg = C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = Fr.paint(None, 0.3)
    if mask:
        o += M.qband(Fr)
    open(F(name), "w").write(C.svg(w, h, o, title=title))


def main():
    render("cad-wheel.svg", "The secret wheel (CAD render) at the start, seen from the side a little above: the outer disc with "
           "A to Z, the inner disc on it with its own A to Z, the pin's round knob in the middle, the two raised dots together.",
           M.SLANT)
    render("cad-wheel-top.svg", "The secret wheel (CAD render) from above at the start: the two raised dots together, A next to A; "
           "the finger hole with the star on one side and the ring on the other.", M.TOP)
    print("comic renders written")


if __name__ == "__main__":
    main()
