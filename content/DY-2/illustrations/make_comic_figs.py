#!/usr/bin/env python3
"""DY-2: CAD renders of the tops, the spindle and the starter used INSIDE the story (comic pages and cover). Every part is
the CAD solid (experiments/DY-2/cad/dy_2.py), posed by cadfig.py (dy_2.posed: the tip at z = 0, the top's underside 8 mm
above it; dy_2.starter_posed). Top A and top B are always rendered from the same view at the same scale, so when both
are drawn standing they look alike in every way except where each is thick.

Run: .venv/bin/python content/DY-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
VIEW = (16, -25)
I = C.info()


def render(name, items, view, k, title, region=None):
    """k: mm in the render per mm of the part (the same k for top A and top B, so they are drawn the same size)"""
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.02)
    w, h = (reg[2] - reg[0]) * k, (reg[3] - reg[1]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    open(F(name), "w").write(C.svg(w, h, Fr.draw(lw=0.35 if k > 0.4 else 0.3), title=title))
    return Fr


def common_region(views):
    """one region that holds top A and top B (so both renders share their size and position)"""
    regs = []
    for items, view in views:
        regs.append(C.auto_region(C.Proj(items, view), pad=0.02))
    return (min(r[0] for r in regs), min(r[1] for r in regs), max(r[2] for r in regs), max(r[3] for r in regs))


def main():
    k = 0.5
    # standing on their tips, spindles in: the cover, panels 13 and 16 (the same view and box for both tops)
    sv = [(C.top_on_spindle(w), VIEW) for w in "AB"]
    reg = common_region(sv)
    for w, (items, view) in zip("AB", sv):
        render(f"cad-{w.lower()}-spin.svg", items, view, k, f"Top {w} standing on its spindle's tip (CAD render).", region=reg)
    # the tops alone, letter side up, seen a little from above: panels 5, 6, 10, 11, 18 (same view and box for both)
    fv = [([C.Item(f"top_{w.lower()}", mesh=f"top_{w.lower()}_flat")], (20, 0)) for w in "AB"]
    reg = common_region(fv)
    for w, (items, view) in zip("AB", fv):
        render(f"cad-{w.lower()}-side.svg", items, view, k, f"Top {w} alone, seen from the side and a little from above (CAD render).", region=reg)
    # top A fallen over in the lid (panel 16, after the reveal): the whole top on its spindle turned 62 degrees about the tip
    it = [C.Item(i.name, mesh=i.mesh, rot=[("y", 62)], layer=i.layer) for i in C.top_on_spindle("A")]
    render("cad-a-fallen.svg", it, VIEW, k, "Top A lying on its side after it stopped (CAD render).")
    # the starter alone, flat, and a spindle alone (panels 9 and 15)
    render("cad-starter.svg", [C.Item("starter", mesh="starter_flat")], (40, -15), k, "The starter (CAD render).")
    render("cad-spindle.svg", [C.Item("spindle", mesh="spindle", rot=[("y", 75)])], (30, 0), k, "A spindle (CAD render).")
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
