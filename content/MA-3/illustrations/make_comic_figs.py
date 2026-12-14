#!/usr/bin/env python3
"""MA-3: CAD renders of the lentil board used INSIDE the story (comic pages and cover). Parts are the CAD solids
(experiments/MA-3/cad/ma_3.py) through cadfig.py and make_figs.py (one projection, make_figs.VIEW). Lentils are drawn on
the render: before the reveal only together in the hopper at the top (cad-board.svg); the two after-reveal renders
(cad-board-book.svg, cad-board-hill.svg) are used on pages 11, 12 and 14 only.

Run: .venv/bin/python content/MA-3/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
I = C.info()
BOOK = [6, 17, 22, 19, 11, 4, 1, 0]          # oracle book_nominal_counts_low_side_first, rounded to 80, low side = bin 1


def hopper(Fr, n=80, a=0.0):
    rng = np.random.default_rng(80)
    o = ""
    tan = math.tan(math.radians(35))
    placed = 0
    y = I["Y_GATE"] + 1.6
    while placed < n:
        half = 4.0 + (y - I["Y_GATE"]) / tan
        half = min(half, I["ARM_X"] - 6.0)
        k = int(2 * half / 2.7)
        for i in range(k):
            if placed >= n:
                break
            x = -half + 1.6 + i * 2.7 + rng.uniform(-0.4, 0.4)
            p = C.bw((x, y + rng.uniform(-0.3, 0.3), 8.5))
            if a:
                p = M.tilted(p, a)
            px, py = Fr.w(p)
            r = 1.6 * Fr.s
            o += f'<ellipse cx="{px:.2f}" cy="{py:.2f}" rx="{r:.2f}" ry="{r * 0.8:.2f}" fill="{M.LENTC}" stroke="#7a4417" stroke-width="0.12"/>'
            placed += 1
        y += 2.0
    return o


def render(name, title, w=60.0, lentils=None, guard=True, feet=True, pointer=True, tilt=0.0, book=False, view=M.VIEW, star=None, paths=False):
    P = M.proj(view, guard=guard, feet=feet, pointer=pointer, tilt=tilt) if (guard, feet, pointer) != (True, True, True) or tilt else M.proj(view)
    reg = C.auto_region(P, pad=0.02)
    if book:
        reg = (reg[0], reg[1] - 2, reg[2] + 14, reg[3])
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = ""
    if book:
        o += M.book(Fr, M.PIVOT_X - 30, M.PIVOT_X + 6, 20.0, dx=-6.0)
    names = ["board"]
    o += Fr.paint(names + (["foot_l", "foot_r"] if feet else []), 0.25) if not guard else Fr.paint(["board"] + (["foot_l", "foot_r"] if feet else []), 0.25)
    if lentils == "hopper":
        o += hopper(Fr)
    elif lentils == "hill":
        o += M.lentils_in_bins(Fr, M.LEVEL, r=1.5)
    elif lentils == "book":
        o += M.lentils_in_bins(Fr, BOOK, a=tilt, r=1.5)
    if guard:
        o += Fr.paint(["guard"] + (["pointer"] if pointer else []), 0.25)
    if star:
        x = float(C.FEAT[("board", f"bin_{star}")]["xyz"][0])
        cx, cy = Fr.w(C.bw((x, I["Y_DIV_TOP"] + 6.0, 12.0)))
        r = 3.2 * Fr.s * 2.2
        pts = [(cx + (r if k % 2 == 0 else r * 0.45) * math.sin(math.pi * k / 5), cy - (r if k % 2 == 0 else r * 0.45) * math.cos(math.pi * k / 5)) for k in range(10)]
        o += '<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
    if paths:
        for seq, col in (((1, -1, 1, 1, -1, -1, 1), C.SKY), ((-1,) * 7, C.CORAL)):
            pts = [(0.0, I["Y_GATE"])]
            x = 0.0
            for j, sg in zip(range(1, I["ROWS"] + 1), seq):
                yy = I["Y_ROW"][j]
                pts.append((x, yy + 3.5))
                x += sg * I["P"] / 2
                pts.append((x, yy - 3.5))
            pts.append((x, I["BOT_H"] + 3.0))
            q = [Fr.w(C.bw((a, b, 9.0))) for a, b in pts]
            dash = ' stroke-dasharray="1.6 1.0"' if col == C.CORAL else ""  # fix-r9-MA-3-r1 (R r1 #10): bin-1 path dashed, middle path solid
            o += '<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in q) + f'" fill="none" stroke="{col}" stroke-width="0.7" stroke-linejoin="round"{dash}/>'
    open(F(name), "w").write(C.svg(w, h, o, title=title))


def main():
    render("cad-board.svg", "The lentil board (CAD render) standing in its two feet, guard on, the pointer hanging from its peg; "
           "every lentil together in the hopper at the top; the bins empty.", lentils="hopper")
    render("cad-board-bare.svg", "The new printed board (CAD render) on its own: rows of pins, bins 1 to 8, the hopper and the peg; "
           "no lentils.", guard=False, feet=False, pointer=False)
    a = M.tilt_deg(20.0)
    render("cad-board-book.svg", "The lentil board (CAD render) with a book under its right foot, leaning left; most lentils in "
           "bins 1, 2 and 3; the pointer hangs straight down, off the middle mark.", lentils="book", tilt=a, book=True)
    render("cad-board-hill.svg", "The lentil board (CAD render), level, the pointer on the middle mark; the lentils make a hill: tall "
           "in bins 4 and 5, almost none in bins 1 and 8.", lentils="hill")
    for k in (2, 6, 4):
        render(f"cad-board-hill-{k}.svg", f"The level lentil board (CAD render) after a run: the same hill, tall in bins 4 and 5; a star "
               f"marks bin {k}, where the first lentil landed.", lentils="hill", star=k)
    render("cad-board-paths.svg", "The new board (CAD render, no guard): one lentil's zigzag path (blue) from the gate to a middle "
           "bin, left and right at the pins, and one path (red) to bin 1 (dashed) that bounces left at every pin.", guard=False, feet=False,
           pointer=False, paths=True)
    print("comic renders written")


if __name__ == "__main__":
    main()
