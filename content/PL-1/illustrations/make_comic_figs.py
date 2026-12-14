#!/usr/bin/env python3
"""PL-1: CAD renders of the shake-drawer used INSIDE the story (comic pages and cover). Parts are the CAD solids
(experiments/PL-1/cad/pl_1.py) through cadfig.py and make_figs.py (one projection, make_figs.VIEW). Every render shows a
blank strip and the bob hanging at rest: the strip lines of the story (the roof strip, strips A and B) are drawn flat by
make_comic.py, never on the render.

Run: .venv/bin/python content/PL-1/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)


def render(name, title, marker=True, strip=(-60, 60), w=80.0, view=M.VIEW):
    P = M.proj(marker, True, view)
    reg = C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = M.draw(Fr, ["base", "arch"])
    if strip:
        o += M.strip3d(Fr, *strip)
    o += M.strings(Fr) + M.draw(Fr, ["bob", "lid"] + (["marker"] if marker else []))
    if marker:
        o += M.band(Fr)
    open(F(name), "w").write(C.svg(w, h, o, title=title))


def main():
    render("cad-drawer.svg", "The shake-drawer (CAD render): the base, the arch, the bob hanging on two strings from the beam, the "
           "marker in the bob, its tip on a blank paper strip.")
    render("cad-drawer-bare.svg", "The shake-drawer (CAD render) without marker and without strip: the base, the arch and the bob "
           "hanging on two strings from the beam.", marker=False, strip=None)
    print("comic renders written")


if __name__ == "__main__":
    main()
