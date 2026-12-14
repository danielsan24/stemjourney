#!/usr/bin/env python3
"""PL-2: CAD renders of the sun clock used INSIDE the story (comic pages and cover). Parts are the CAD solids
(experiments/PL-2/cad/pl_2.py) through cadfig.py. No render shows a shadow or a dot: the shadows and dots of the story
are drawn flat by make_comic.py, so the answer is never baked into a render.

Run: .venv/bin/python content/PL-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
CVIEW = (16, -14)


def render(name, title, sheet=True, w=60.0):
    P = C.Proj(C.items(), CVIEW)
    pts = [(0, 0, C.info()["H"] + 4)]
    if sheet:
        pts += [(x, y, 0) for x in (-110, 110) for y in (M.Y0, M.Y0 + 150)]
    else:
        pts += [(x, y, 0) for x in (-28, 28) for y in (-28, 28)]
    xs, ys = zip(*[P.p(q) for q in pts])
    reg = (min(xs) - 2, min(ys) - 2, max(xs) + 2, max(ys) + 2)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = ""
    if sheet:
        x0, y0, x1, y1 = -110, M.Y0, 110, M.Y0 + 150
        o += M.ground(Fr, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col=C.INK, w=0.3, fill="#ffffff", close=True)
        o += M.foot_line(Fr)
    o += M.draw(Fr, ["stand"])
    if sheet:
        o += M.foot_tapes(Fr)
    o += M.draw(Fr, ["skewer", "cap"])
    open(F(name), "w").write(C.svg(w, h, o, title=title))
    return Fr


def printed(name, title, w=60.0):
    items = [C.Item("stand", dx=-60), C.Item("cap", mesh="cap_print", dx=-15), C.Item("strip", mesh="strip_flat", dx=10, dy=-15)]
    P = C.Proj(items, (40, -15))
    reg = C.auto_region(P, pad=0.03)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    open(F(name), "w").write(C.svg(w, h, Fr.paint(None, 0.3), title=title))


def main():
    render("cad-sunclock.svg", "The sun clock (CAD render): the round stand taped on a sheet of paper, the stick standing in it, "
           "the round cap on top. No shadow, no dot.")
    render("cad-sunclock-bare.svg", "The sun clock (CAD render) without paper: the round stand, the stick and the round cap.", sheet=False)
    printed("cad-printed.svg", "The three printed parts lying on the printer bed: the stand, the cap and the scale strip.")
    print("comic renders written")


if __name__ == "__main__":
    main()
