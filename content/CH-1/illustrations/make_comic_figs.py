#!/usr/bin/env python3
"""CH-1: CAD renders of the drop plate used INSIDE the story (comic pages and cover). The plate is the CAD solid
(experiments/CH-1/cad/ch_1.py) through cadfig.py, wells from features.json (make_figs.liquid). Before page 11 the comic
uses only cad-plate.svg (every well empty); the coloured renders are used on pages 11-12 only.

Run: .venv/bin/python content/CH-1/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
DEFS = ('<defs><pattern id="hatch" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<rect width="1.6" height="1.6" fill="{M.HATCH}"/></pattern></defs>')


def render(name, wells, title, w=60.0):
    P = C.Proj(C.plate(), M.VIEW)
    reg = C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = Fr.draw(lw=0.3)
    for well, frac, mode, col in wells:
        body += M.liquid(Fr, well, frac, mode, col)
    open(F(name), "w").write(C.svg(w, h, DEFS + body, title=title))


def main():
    render("cad-plate.svg", [], "The drop plate, every well empty (CAD render).")
    rowA = [("A1", 0.22, "colour", M.PINK), ("A2", 0.22, "colour", M.PURPLE), ("A3", 0.22, "colour", M.BLUE)]
    render("cad-plate-faint.svg", [("A4", 0.47, "faint", None)], "The drop plate: well A4 half full and almost clear (CAD render).")
    render("cad-plate-fair.svg", [("A4", 0.47, "faint", None), ("A2", 0.22, "colour", M.PURPLE)],   # judge Q r2: A2, as in steps 11/13
           "The drop plate: well A4 almost clear, a new well A2 with 5 + 5 drops a clear purple (CAD render).")
    render("cad-plate-rowA.svg", rowA + [("A4", 0.47, "faint", None)],
           "The drop plate: row A pink, purple, blue; A4 almost clear (CAD render).")
    render("cad-plate-B.svg", rowA + [("A4", 0.47, "faint", None), ("B1", 0.22, "colour", M.PURPLE),
                                      ("B2", 0.22, "colour", M.PINK), ("B3", 0.22, "colour", M.PINK)],
           "The drop plate: row A pink, purple, blue; B1 purple, B2 and B3 pink (CAD render).")
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
