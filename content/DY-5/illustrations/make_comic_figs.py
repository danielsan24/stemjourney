#!/usr/bin/env python3
"""DY-5: CAD renders of the glider and the caps used INSIDE the story (comic pages and cover). Every part is the CAD
solid (experiments/DY-5/cad/dy_5.py) placed by cadfig.pose() (flight frame, nose to the left). The three caps are always
rendered from the same view at the same scale (one shared region), so they differ only by their dots. No render shows
motion or which cap glides.

Run: .venv/bin/python content/DY-5/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as MF  # noqa: E402

F = lambda n: os.path.join(HERE, n)
ALL = MF.ALL


def render(name, items, view, k, title, region=None, extra=None):
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.03)
    w, h = (reg[2] - reg[0]) * k, (reg[3] - reg[1]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = Fr.draw(lw=0.35 if k > 0.4 else 0.3)
    if extra:
        body += extra(Fr)
    open(F(name), "w").write(C.svg(w, h, body, title=title))
    return Fr


def main():
    k = 0.4
    glider = lambda cap=None, **kw: [C.Item(n, **kw) for n in ALL] + ([C.Item(f"cap_{cap}", **kw)] if cap else [])
    render("cad-glider-side.svg", glider(), (8, -14), k, "The printed glider from the side, no cap (CAD render).")
    render("cad-glider-cap2.svg", glider(2), (8, -14), k, "The printed glider with a cap on its nose, from the side (CAD render).")
    render("cad-glider-cap3tape.svg", glider(3), (8, -14), k, "The printed glider with cap 3 wrapped in tape (CAD render).",
           extra=lambda Fr: MF.tape_bands(Fr))
    render("cad-glider-iso.svg", glider(3), (24, -30), k, "The printed glider seen from the front left (CAD render).")
    P = C.Proj([C.Item("cap_3")], MF.CAPV)
    reg = C.auto_region(P, pad=0.04)
    for n in (1, 2, 3):
        render(f"cad-cap-{n}.svg", [C.Item(f"cap_{n}")], MF.CAPV, 0.6, f"Cap {n}, {n} dot(s) on top (CAD render).", region=reg,
               extra=lambda Fr, n=n: MF.dots(Fr, C.Item(f"cap_{n}"), n, 0.8))
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
