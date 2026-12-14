#!/usr/bin/env python3
"""DY-1: CAD renders of the launcher and the former used INSIDE the story (comic pages, cover, page 2 tiles, page 14).
Every printed part is the CAD solid (experiments/DY-1/cad/dy_1.py) in its own lane frame (cadfig.py); the bought straw
and the paper rocket sit on the CAD's hole axes. Also writes anchors.json: where the straw's short end (the mouth),
the foot's hold point and the foot's front edge land in each render (render mm), so make_comic.py puts the lying
child's lips and hand on them.

Run: .venv/bin/python content/DY-1/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
SIDE = (10, 0)          # from the side (the reader at -y): down the lane = to the right
BACK = (28, -118)       # from behind and a little to the side: the three holes and their numbers
I = C.info()
ANCH = {}


def short_end(hole):
    i = (5, 45, 80).index(hole)
    a = math.radians(I["angles"][i])
    bx, bz = I["back_x"] - 4 * math.cos(a), I["back_z"] - 4 * math.sin(a)
    d = math.radians(-100 + 90)        # the short arm: back and 10 deg down
    return (bx - 40 * math.cos(math.radians(10)), I["ys"][i], bz - 40 * math.sin(math.radians(10)))


def render(name, items, view, k, title, region=None, hole=None):
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.02)
    w, h = (reg[2] - reg[0]) * k, (reg[3] - reg[1]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    open(F(name), "w").write(C.svg(w, h, Fr.draw(lw=0.35 if k > 0.4 else 0.3), title=title))
    a = {"w": w, "h": h, "front": Fr.w((0, 0, 0)), "hold": Fr.w((-65, 0, 3)), "ground": Fr.w((0, 0, 0))[1]}
    if hole:
        a["mouth"] = Fr.w(short_end(hole))
        i = (5, 45, 80).index(hole)
        a["tip"] = Fr.w((I["back_x"] + 130 * math.cos(math.radians(I["angles"][i])), I["ys"][i], I["back_z"] + 130 * math.sin(math.radians(I["angles"][i]))))
    ANCH[name] = a
    return Fr


def main():
    k = 0.5
    render("cad-launcher-back.svg", [C.Item("launcher")], BACK, k, "The launcher seen from behind: three holes, the numbers 5, 45 and 80 in the foot behind them (CAD render).")
    render("cad-former.svg", [C.Item("former")], (12, 0), k, "The former: a knob and a rod (CAD render).")
    render("cad-launch-45.svg", C.launcher_with(45), SIDE, k, "The launcher from the side, a bendy straw in one hole (CAD render).", hole=45)
    render("cad-launch-45-rocket.svg", C.launcher_with(45, rocket=True), SIDE, k, "The launcher from the side, a straw in hole 45 and a paper rocket on it (CAD render).", hole=45)
    render("cad-launch-5-rocket.svg", C.launcher_with(5, rocket=True), SIDE, k, "The launcher from the side, a straw in hole 5 and a paper rocket on it (CAD render).", hole=5)
    render("cad-launch-80-rocket.svg", C.launcher_with(80, rocket=True), SIDE, k, "The launcher from the side, a straw in hole 80 and a paper rocket on it (CAD render).", hole=80)
    render("cad-launch-none.svg", C.launcher_with(None), SIDE, k, "The launcher from the side, its three holes empty (CAD render).")
    json.dump(ANCH, open(F("anchors.json"), "w"), indent=1)
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
