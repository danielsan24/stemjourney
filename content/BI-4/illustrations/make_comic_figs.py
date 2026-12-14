#!/usr/bin/env python3
"""BI-4: CAD renders used INSIDE the story (cover, comic panels, the page-14 maze), drawn by cadfig.py from the CAD
solids (heart_cup(), ear_cup()). cad-heart.svg / cad-ear.svg: one cup, hollow side up; cad-heart-back.svg: the heart
cup seen from its back (held on a chest, the tube leaving it); cad-ear-side.svg: the ear cup on its side, hollow side
to the left (resting on the outside of an ear); cad-listener.svg: both cups lying on a table, joined by the coiled tube.
None of them shows a sound mark, a beat mark or a count.

Run: .venv/bin/python content/BI-4/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
OD = C.ORACLE["tube_out_hi"]


def one(name, it, view, w, title, ring=None):
    P = C.Proj([it], view)
    reg = C.auto_region(P, pad=0.02)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = Fr.draw(lw=0.35)
    if ring:
        body += C.ring(Fr, it, *ring)
    open(F(name), "w").write(C.svg(w, h, body, title=title))


def listener():
    h = M.cup_side("heart_cup", "-x", at=(-40, 0, 25))
    e = M.cup_side("ear_cup", "+x", at=(40, 10, 20))
    P = C.Proj([h, e], (24, -18))
    reg = C.auto_region(P, pad=0.05)
    reg = (reg[0], reg[1] - 10, reg[2], reg[3])
    w = 60.0
    hh = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, hh))
    hb = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    eb = Fr.w(e.pt(C.feat("ear_cup", "socket_mouth")))
    od = OD * Fr.s
    mx = (hb[0] + eb[0]) / 2
    low = max(hb[1], eb[1]) + 6.0
    # the tube leaves each cup's back and lies in one loose loop on the table between them
    pts = [hb, (hb[0] + 4, hb[1] + 2), (mx - 6, low), (mx + 2, low + 1.5), (mx + 5, low - 3), (mx, low - 5.5),
           (mx - 3, low - 2), (mx + 6, low + 1), (eb[0] - 4, eb[1] + 2), eb]
    body = C.tube_path(pts, od) + Fr.draw(lw=0.35)
    open(F("cad-listener.svg"), "w").write(C.svg(w, hh, body, title="The listener (CAD render): the heart cup and the ear cup "
                                                 "lying on their sides, joined by the tube, which lies in a loose loop between them."))


def main():
    one("cad-heart.svg", M.cup_up("heart_cup"), (40, -28), 30.0, "The heart cup (CAD render): bigger, with a ring groove, hollow side up.",
        ring=(21.2, 23.8))
    one("cad-ear.svg", M.cup_up("ear_cup"), (40, -28), 24.0, "The ear cup (CAD render): smaller, plain side, hollow side up.",
        ring=(16.2, 23.8))
    one("cad-heart-back.svg", M.cup_back("heart_cup"), (70, -20), 30.0, "The heart cup seen from its flat back (CAD render).")
    one("cad-ear-side.svg", M.cup_side("ear_cup", "-x"), (6, 0), 20.0, "The ear cup on its side, hollow side to the left (CAD render).")
    listener()
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
