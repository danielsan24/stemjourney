#!/usr/bin/env python3
"""CH-2: CAD renders of the frame used INSIDE the story (comic pages and cover). Parts are the CAD solids
(experiments/CH-2/cad/ch_2.py) through cadfig.py and make_figs.py (one projection, VIEW). Before page 11 the comic uses
only cad-frame.svg (no strip) and cad-frame-practice.svg (the practice dot under the water, a grey cloud, no colour); the
band renders are used on pages 11-12 only. Every band colour also carries its pattern (colour-blind readers).

Run: .venv/bin/python content/CH-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
I = M.I
# bands per strip: (mm above the start line, colour); the note matches pen B
# the same colour sits at the same height on every strip (one dye, one paper: why_912)
BANDS = {"A": [(34, "blue"), (62, "yellow")], "B": [(20, "green"), (46, "pink"), (72, "purple")],
         "brown": [(46, "pink"), (62, "yellow")], "note": [(20, "green"), (46, "pink"), (72, "purple")],
         "star": [(20, "green"), (34, "blue")]}   # the child's own pen (step 15), for example green
WET = 80.0


def bands3d(Fr, place, key):
    x = I["PLACES"][place - 1]
    y = I["CLIP_Y0"] + I["LEG_T"]
    o = ""
    a, b = Fr.w((x - 9.6, y, I["Z_FILL"])), Fr.w((x + 9.6, y, I["Z_START"] + WET))
    o += f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{a[1] + (b[1] - a[1]) * 0 + (Fr.w((x + 9.6, y, I["Z_FILL"]))[1] - a[1]):.2f} L{b[0]:.2f},{b[1]:.2f} L{a[0]:.2f},{Fr.w((x - 9.6, y, I["Z_START"] + WET))[1]:.2f} Z" fill="{M.WETC}" fill-opacity="0.7"/>'
    for mm, col in BANDS[key]:
        p = [Fr.w((x + dx, y, I["Z_START"] + mm + dz)) for dx, dz in ((-7, -3), (7, -3), (7, 3), (-7, 3))]
        o += M.poly(p, C.INK, 0.15, fill=M.BANDFILL[col], close=True)
    return o


def render(name, title, strips=(), water=False, bands=False, practice=False, w=80.0, marks=False):
    only = ["trough", "upright_l", "upright_r", "bar"] + ["clip:%d" % p for p in strips]
    P = M.proj()
    reg = C.auto_region(P, pad=0.02, only=only)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    o = M.draw(Fr, ["trough", "upright_l", "upright_r"])
    if water:
        o += M.water(Fr, "back")
    keys = {1: "star", 2: "A", 3: "B", 4: "brown", 5: "note"}
    for p in strips:
        if practice:
            o += M.strip3d(Fr, p, under=True, cloud=True)
        else:
            o += M.strip3d(Fr, p, dot=not bands, note=(p == 5 and not bands), start=(p != 5))
            if bands:
                o += bands3d(Fr, p, keys[p])
    if water:
        o += M.water(Fr, "front")
    o += M.draw(Fr, ["bar"] + ["clip:%d" % p for p in strips])
    if marks:       # A, B, Br, ? in the dry top of each strip (text size for a render placed at about 0.65)
        for p in strips:
            cx, cy = Fr.w((I["PLACES"][p - 1], I["CLIP_Y0"] + I["LEG_T"], I["Z_START"] + 87.5))
            o += M.smark(cx, cy, M.STRIP_MARK[p], size=7.35)
    open(F(name), "w").write(C.svg(w, h, M.patterns() + o, title=title))


def main():
    render("cad-frame.svg", "The frame: trough, two uprights and the top bar, no strip, no water (CAD render).")
    render("cad-frame-practice.svg", "The frame with water and one strip at place 1, its dot at the very end under the water and a grey "
           "cloud in the water (CAD render).", strips=(1,), water=True, practice=True)
    render("cad-frame-bands.svg", "The frame with water and five marked strips: the star strip (the child's own pen) green and blue bands, A blue and yellow bands, B green, pink and purple, Br "
           "pink and yellow, the note, marked ?, green, pink and purple (CAD render).", strips=(1, 2, 3, 4, 5), water=True, bands=True, marks=True)
    render("cad-frame-strips.svg", "The frame with water and three white strips, A, B and the note with its short thick line; no band, no colour (CAD render, "
           "for the cover).", strips=(2, 3, 5), water=True)
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
