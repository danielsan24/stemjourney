#!/usr/bin/env python3
"""BI-3: CAD renders used INSIDE the story (cover, comic panels, map mark), through scene3d.py: the bridge posed by the CAD
frame note (leg up on the yeast pot's film lid, leg down on the water pot, bars turned 27 degrees, all the same way), the
yeast pot touching its water pot, every film lid with its hole, taped collar and open tube. No letters, no bubbles in the
renders: make_comic.py draws the tags (letter + drawing) and any bubbles at the points written to rig_points.json.
Before page 11 the comic uses only rig-ab.svg (two pairs, flat lids, no bubbles) and rig-kit.svg (a tube with its film lid
in a bridge's leg). rig-ab-swollen.svg (pot B's film lid a little swollen) is used on page 11 only.

Run: .venv/bin/python content/BI-3/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scene3d as S  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)
H = S.POT_H
DX = S.PITCH + 12.0
BOWL_C = (200, 214, 226)


def bowl(cx, cy, w=280.0, d=200.0, h=55.0):
    """the plastic washing-up bowl: floor and four walls (open top)"""
    V, Fc = [], []
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - d / 2, cy + d / 2
    def quad(a, b, c, d_):
        n = len(V)
        V.extend([a, b, c, d_])
        Fc.extend([(n, n + 1, n + 2), (n, n + 2, n + 3)])
    quad((x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0))
    o = 8.0
    quad((x0, y0, 0), (x1, y0, 0), (x1 + o, y0 - o, h), (x0 - o, y0 - o, h))
    quad((x1, y0, 0), (x1, y1, 0), (x1 + o, y1 + o, h), (x1 + o, y0 - o, h))
    quad((x1, y1, 0), (x0, y1, 0), (x0 - o, y1 + o, h), (x1 + o, y1 + o, h))
    quad((x0, y1, 0), (x0, y0, 0), (x0 - o, y0 - o, h), (x0 - o, y1 + o, h))
    return S.Obj(np.array(V, float), np.array(Fc), BOWL_C, oid="bowl", shade_back=0.8)


def swell(objs, c, dz=9.0):
    """pot B's film lid a little swollen (after the reveal only): the flat sheet bulges up in the middle"""
    for o in objs:
        if o.oid in ("film", "collar"):
            d = np.hypot(o.V[:, 0] - c[0], o.V[:, 1] - c[1])
            top = o.V[:, 2] > H
            bump = dz * np.clip(1 - (d / S.POT_R1) ** 2, 0, 1)
            o.V[:, 2] = o.V[:, 2] + np.where(top, bump, 0)


def rig(name, title, swollen=False, w=70.0, view=(26, -30), with_bowl=True):
    objs = []
    for i in range(2):
        o, _ = M.pair(off=(i * DX, 0))
        if swollen and i == 1:
            swell(o, (DX, 0))
        objs += o
    if with_bowl:
        objs.append(bowl(DX / 2, -S.PITCH / 2, w=DX + 2 * S.POT_R1 + 40, d=2 * S.PITCH + 40, h=40))
    sc = S.Scene(objs, view)
    x0, y0, x1, y1 = sc.bounds()
    h = w * (y1 - y0) / (x1 - x0)
    sc.fit(w, h, pad=0.4)
    pts = {"w": w, "h": h}
    for i, L in enumerate("AB"):
        off = np.array([i * DX, 0.0])
        wc, yc = M.WC + off, M.YC + off
        pts[f"end_{L}"] = sc.p((wc[0], wc[1], M.END_W))
        pts[f"water_{L}"] = sc.p((wc[0], wc[1], M.LINE_W))
        pts[f"tag_w_{L}"] = sc.p((wc[0] - S.POT_R1 * 0.45, wc[1] - S.POT_R1 * 0.85, H * 0.42))
        pts[f"tag_y_{L}"] = sc.p((yc[0] - S.POT_R1 * 0.9, yc[1] - S.POT_R1 * 0.3, H * 0.66))
        pts[f"lid_{L}"] = sc.p((yc[0], yc[1], H + 1))
    body = sc.image(ppm=10.0)
    open(F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
                             f'<title>{title}</title>{body}</svg>')
    return pts


def kit():
    """a tube with its film lid at one end, its free end in a bridge's leg (as Pia holds it in panel 7)"""
    pose = (S.rz(-60), np.array([0, 0, 0.0]))
    L0 = np.array([-60.0, -6.0, -40.0])
    c0, c1, c2 = L0 + (0, 0, 14), np.array([-12.0, -1.0, -46.0]), np.array([0.0, 0.0, -10.0])
    bez = [tuple((1 - u) ** 2 * c0 + 2 * u * (1 - u) * c1 + u * u * c2) for u in np.linspace(0, 1, 24)]
    pts = [tuple(L0 + (0, 0, -14))] + bez + [S.bpt(pose, (0, 0, z)) for z in np.linspace(-4, S.Z_TIP + S.INFO["TUBE_PEEK"], 14)]
    sq = np.array([(-16, -16, 0), (16, -16, 0), (16, 16, 0), (-16, 16, 0), (0, 0, 0.6)])
    film = S.Obj(S.place(sq, S.rz(18), L0), np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]), S.FILMC, alpha=0.6, oid="film")
    cV, cF = S.surf_rev([(S.TUBE_R, 14), (S.COLLAR_R, 14), (S.COLLAR_R, 0.5)], n=32)
    collar = S.Obj(S.place(cV, np.eye(3), L0), cF, S.TAPEC, oid="collar")
    sc = S.Scene([S.bridge_obj(*pose), S.tube_mesh(pts), film, collar], (22, -20))
    x0, y0, x1, y1 = sc.bounds()
    w = 40.0
    h = w * (y1 - y0) / (x1 - x0)
    sc.fit(w, h, pad=0.3)
    open(F("rig-kit.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
                                      f'<title>A tube (CAD render): its film lid at one end, its free end in a bridge\'s leg.</title>{sc.image(ppm=10.0)}</svg>')
    return {"w": w, "h": h}


def main():
    P = {"rig-ab.svg": rig("rig-ab.svg", "Two pairs of pots in the washing-up bowl (CAD render): each yeast pot touches its water pot; "
                           "flat film lids, open tubes over bridges into the water pots."),
         "rig-ab-swollen.svg": rig("rig-ab-swollen.svg", "The same two pairs (CAD render); pot B's film lid is a little swollen.", swollen=True),
         "rig-kit.svg": kit()}
    json.dump(P, open(F("rig_points.json"), "w"), indent=1)
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
