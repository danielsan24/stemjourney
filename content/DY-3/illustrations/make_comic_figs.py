#!/usr/bin/env python3
"""DY-3: CAD renders of the racer and its parts used INSIDE the story (comic pages and cover). Every part is the CAD solid
(experiments/DY-3/cad/dy_3.py) posed by dy_3.posed("M") through cadfig.py. Tyres are rubber bands (bought), drawn as a
dark ring in the groove of each back wheel, only in the renders used after the reveal page (cad-racer-side-tyres.svg).

Run: .venv/bin/python content/DY-3/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
I = C.info()
ZC, WR = I["zc"], I["wheel_r"]


def render(name, items, view, k, title, extra=None):
    P = C.Proj(items, view)
    reg = C.auto_region(P, pad=0.03)
    w, h = (reg[2] - reg[0]) * k, (reg[3] - reg[1]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = Fr.draw(lw=0.35 if k > 0.4 else 0.3)
    if extra:
        body += extra(Fr, items)
    open(F(name), "w").write(C.svg(w, h, body, title=title))


def tyres(Fr, items):
    o = ""
    for it in items:
        if it.name in ("wheel_rear_R", "wheel_rear_L"):
            s = -1 if it.name.endswith("R") else 1
            y = s * (I["wheel_y0"] + 3.0)
            pts = [Fr.w(it.pt((-I["axle_x"] + (WR - 1) * math.cos(a), y, ZC + (WR - 1) * math.sin(a)))) for a in np.linspace(0, 2 * math.pi, 49)]
            o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} Z" fill="none" stroke="{C.INK}" stroke-width="{max(0.6, Fr.s * 2.4):.2f}"/>'
    return o


def band(Fr, items):
    pg = C.feat("chassis", "front_peg")
    a = Fr.w((pg[0] - 4.0, 0, pg[2] - 5.5))
    b = Fr.w((-I["axle_x"], 0, ZC + I["hook_x"]))
    return f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.BANDC}" stroke-width="{max(0.5, Fr.s * 2.0):.2f}" stroke-linecap="round"/>'


def main():
    k = 0.5
    side = (6, -4)
    iso = (22, -30)
    render("cad-racer-side.svg", C.racer(), side, k, "The racer from the side, bare back wheels (CAD render).", extra=band)
    render("cad-racer-side-tyres.svg", C.racer(), side, k, "The racer from the side, a rubber-band tyre on each back wheel (CAD render).",
           extra=lambda Fr, it: band(Fr, it) + tyres(Fr, it))
    render("cad-racer-iso.svg", C.racer(), iso, k, "The racer seen from the front corner, bare back wheels (CAD render).", extra=band)
    render("cad-chassis.svg", [C.Item("chassis", mesh="chassis_flat", colour=C.SKY)], (30, -25), k, "The chassis (CAD render).")
    render("cad-wheel.svg", [C.Item("wheel", mesh="wheel_flat", colour=C.SUN)], (55, 0), k, "A wheel (CAD render).")
    render("cad-collar.svg", [C.Item("collar", mesh="collar_flat", colour=C.CORAL)], (55, 20), k, "The hook collar (CAD render).")
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
