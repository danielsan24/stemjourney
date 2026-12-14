#!/usr/bin/env python3
"""DY-4: CAD renders of the two spinners used INSIDE the story (comic pages and cover). Every part is the CAD solid
(experiments/DY-4/cad/dy_4.py), posed by dy_4.spinner_use (belly on the table, deck up). Spinner 1 and spinner 2 are
always rendered from the same view at the same scale (one shared region), so they look alike except where the bumps sit.
No render shows motion.

Run: .venv/bin/python content/DY-4/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)


def render(name, items, view, k, title, region=None):
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.02)
    w, h = (reg[2] - reg[0]) * k, (reg[3] - reg[1]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    open(F(name), "w").write(C.svg(w, h, Fr.draw(lw=0.35 if k > 0.4 else 0.3), title=title))
    return Fr


def common_region(views):
    regs = [C.auto_region(C.Proj(items, view), pad=0.02) for items, view in views]
    return (min(r[0] for r in regs), min(r[1] for r in regs), max(r[2] for r in regs), max(r[3] for r in regs))


def main():
    k = 0.5
    for tag, view, what in (("bench", (24, -20), "on the bench, seen a little from above"),
                            ("top", (90, 0), "seen from straight above, the number up")):
        sv = [([C.Item(f"spinner_{w}")], view) for w in (1, 2)]
        reg = common_region(sv)
        for w, (items, v) in zip((1, 2), sv):
            render(f"cad-{w}-{tag}.svg", items, v, k, f"Spinner {w} {what} (CAD render).", region=reg)
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
