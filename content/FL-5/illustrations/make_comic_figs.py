#!/usr/bin/env python3
"""FL-5 CAD renders used inside the story and on the cover (design/COMIC_HOWTO.md §1.2). The device in the comic is the
child's real model: the CAD meshes posed by fl_5.py (figlib.py), with the household things (bowl, water, jug) and the
story's two seed trays and plank made as simple meshes at their story heights (script Held line, cad/oracle.json):
the low tray's edge is 50 mm above the table top, as high as the cup's rim; the high tray stands on a 28 mm plank and its
edge is 78 mm above the table top, as high as the top of flag H. In the 'level' renders the camera is at table height
(elevation 0), so a level line in the world is a level line in the picture.

Each render is written as cad-<name>.svg (transparent background) with cad-points.json: named points in the SVG's own
mm (spout, flag H top, cup rim, crank centre, knob, tray edges, bowl rim, table line), for make_comic.py.

Run: .venv/bin/python content/FL-5/illustrations/make_comic_figs.py [name ...]
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import X, FEAT  # noqa: E402

ONLY = set(sys.argv[1:])
PTS = os.path.join(HERE, "cad-points.json")
POINTS = json.load(open(PTS)) if os.path.exists(PTS) else {}
SPIN = 0.0
SOIL, TRAY = "#6b4a2e", "#8a5a34"
PLANK = "#c49a62"
LOW = (-165.0, -80.0, -20.0, 50.0)      # low tray x0, x1, y0, y1 (on the table)
HIGH = (228.0, 313.0, -20.0, 50.0)      # high tray, on the plank
TABLE = -3.0                            # table top (the bowl's floor is 3 mm thick)
LOW_EDGE = X.FILL_Z + G.ORACLE["heights"]["cup_rim_mm"]      # 50.3 above the bowl's bottom: the cup's rim
HIGH_EDGE = X.FILL_Z + G.ORACLE["heights"]["flag_H_mm"]      # 78.3: the top of flag H


def trays():
    out = []
    x0, x1, y0, y1 = LOW
    out.append((*G.box_mesh(x0, x1, y0, y1, TABLE, LOW_EDGE - 4), TRAY, "solid"))
    out.append((*G.box_mesh(x0 + 3, x1 - 3, y0 + 3, y1 - 3, LOW_EDGE - 4, LOW_EDGE - 1.5), SOIL, "solid"))
    for xx in (x0, x1 - 3):
        out.append((*G.box_mesh(xx, xx + 3, y0, y1, LOW_EDGE - 4, LOW_EDGE), TRAY, "solid"))
    for yy in (y0, y1 - 3):
        out.append((*G.box_mesh(x0, x1, yy, yy + 3, LOW_EDGE - 4, LOW_EDGE), TRAY, "solid"))
    x0, x1, y0, y1 = HIGH
    plank_top = HIGH_EDGE - (LOW_EDGE - TABLE)
    out.append((*G.box_mesh(x0 - 12, x1 + 12, y0 - 8, y1 + 8, TABLE, plank_top), PLANK, "solid"))
    out.append((*G.box_mesh(x0, x1, y0, y1, plank_top, HIGH_EDGE - 4), TRAY, "solid"))
    out.append((*G.box_mesh(x0 + 3, x1 - 3, y0 + 3, y1 - 3, HIGH_EDGE - 4, HIGH_EDGE - 1.5), SOIL, "solid"))
    for xx in (x0, x1 - 3):
        out.append((*G.box_mesh(xx, xx + 3, y0, y1, HIGH_EDGE - 4, HIGH_EDGE), TRAY, "solid"))
    for yy in (y0, y1 - 3):
        out.append((*G.box_mesh(x0, x1, yy, yy + 3, HIGH_EDGE - 4, HIGH_EDGE), TRAY, "solid"))
    return out


def bowl(water=True):
    x0, x1, y0, y1 = G.BOWL
    t, hw = 3.0, 85.0
    out = [(*G.box_mesh(x0 - t, x1 + t, y0 - t, y1 + t, -t, 0.0), "#dfe8ef", "solid"),
           (*G.box_mesh(x0 - t, x1 + t, y1, y1 + t, -t, hw), "#cfe0ee", "clear"),
           (*G.box_mesh(x0 - t, x0, y0 - t, y1 + t, -t, hw), "#cfe0ee", "clear"),
           (*G.box_mesh(x1, x1 + t, y0 - t, y1 + t, -t, hw), "#cfe0ee", "clear"),
           (*G.box_mesh(x0 - t, x1 + t, y0 - t, y0, -t, hw), "#cfe0ee", "clear")]    # the near wall: clear plastic
    if water:
        out.append((*G.box_mesh(x0, x1, y0, y1, 0.0, X.FILL_Z - 0.3), G.WATER, "water"))
    return out


LYING_T = G.Tmat(G.roty(90) @ G.rotx(0), (-175.0, -95.0, TABLE + X.RO))     # the screw lying on the table, in front of the low tray


def lying():
    Vs, Fs = G.mesh("screw")
    Vc, Fc = G.mesh("crank")
    return [(G.tf(Vs, LYING_T), Fs, G.COL["screw"], "solid"), (G.tf(Vc, LYING_T @ X._crank_local()), Fc, G.COL["crank"], "solid")]


def render(name, items, R, w, h, fit, pts, title):
    if ONLY and name not in ONLY:
        return
    sh = G.Shot(items, R, w, h, fit=fit, margin=0.5, dpmm=10)
    G.save(f"cad-{name}.svg", w, h, sh.image(), title)
    POINTS[name] = {"w": w, "h": h, **{k: [round(v, 2) for v in sh.p(np.asarray(p, float))] for k, p in pts.items()}}
    print("wrote", f"cad-{name}.svg")


def common_pts(tilt=None):
    p = {"flag_top": FEAT[("stand", "flag_H_top_edge")], "cup_rim": (X.X_RIM, X.CUP_Y0, LOW_EDGE),
         "cup_rim_mid": (X.X_RIM, 0.0, LOW_EDGE), "bowl_rim_front_l": (G.BOWL[0], G.BOWL[2], 85.0),
         "bowl_rim_front_r": (G.BOWL[1], G.BOWL[2], 85.0), "table_l": (LOW[0] - 30, LOW[2], TABLE),
         "table_r": (HIGH[1] + 30, HIGH[2], TABLE), "low_edge_r": (LOW[1], LOW[2], LOW_EDGE), "low_edge_l": (LOW[0], LOW[2], LOW_EDGE),
         "high_edge_l": (HIGH[0], HIGH[2], HIGH_EDGE), "high_edge_r": (HIGH[1], HIGH[2], HIGH_EDGE),
         "window": FEAT[("stand", "window_centre")], "top_seat": FEAT[("stand", "top_seat_front")],
         "jug_top": (G.JUG_XY[0], G.JUG_XY[1], G.JUG_H + X.BASE_T), "fill_line": FEAT[("stand", "fill_line")]}
    if tilt:
        p["spout"] = G.spout(tilt)
        p["crank_c"] = G.crank_point(tilt, SPIN, (0, 0, 0))
        p["knob"] = G.crank_point(tilt, SPIN, (25, 0, 14))
        p["screw_top"] = G.screw_point(tilt, SPIN, (0, 0, X.L_SCREW))
        p["screw_mid"] = G.screw_point(tilt, SPIN, (0, -X.RO, 70))
    return p


R_SCENE = G.cam("custom", az=-16, el=16)
R_LEVEL = G.cam("custom", az=-14, el=0)
FIT_ALL = [(LOW[0] - 5, -100, TABLE), (HIGH[1] + 12, -100, TABLE), (LOW[0], 60, TABLE), (HIGH[1] + 12, 60, 80), (60, 100, 172)]
FIT_DEV = [(-70, -60, TABLE), (215, -60, TABLE), (60, 100, 175)]

if __name__ == "__main__":
    # the table before any test: bowl, water, jug, stand (no screw in a seat), two trays and the plank
    render("table", bowl() + G.jug_meshes() + G.device(25, screw=False, crank=False, cup=True) + trays(), R_SCENE, 120, 46,
           FIT_ALL, common_pts(), "The courtyard table: the washing-up bowl with water, the stand with the full jug on its rails, the low seed tray and the high tray on its plank.")
    render("table-lying", bowl() + G.jug_meshes() + G.device(25, screw=False, crank=False, cup=True) + trays() + lying(), R_SCENE, 120, 46,
           FIT_ALL, {**common_pts(), "lying_crank": G.tf(np.array([[0, 0, X.CRANK_AX0]]), LYING_T)[0]},
           "The table: the screw with its crank lies on the table, out of its seats; the stand in the bowl with the full jug; the two trays.")
    render("level-table", bowl() + G.jug_meshes() + G.device(25, screw=False, crank=False, cup=True) + trays() + lying(), R_LEVEL, 150, 40,
           FIT_ALL, common_pts(), "Seen at table height: the cup's rim is as high as the low tray's edge, the top of flag H as high as the high tray's edge.")
    # the screw held (crank on), not in any seat
    Vs, Fs = G.mesh("screw")
    Vc, Fc = G.mesh("crank")
    TH = G.Tmat(G.roty(70), (0, 0, 0))
    render("screw-held", [(G.tf(Vs, TH), Fs, G.COL["screw"], "solid"), (G.tf(Vc, TH @ X._crank_local()), Fc, G.COL["crank"], "solid")],
           R_SCENE, 34, 18, None, {"mid": G.tf(np.array([[0, -X.RO, 60]]), TH)[0], "low": G.tf(np.array([[0, -X.RO, 25]]), TH)[0],
                                   "crank_c": G.tf(np.array([[0, 0, X.CRANK_AX0]]), TH)[0]},
           "The printed screw with its crank, held out of the water.")
    # after the reveal: the device at 25 and 45 in the bowl (no trays: close-ups at the stand)
    for t in (25, 45):
        render(f"dev{t}", bowl() + G.jug_meshes() + G.device(t, SPIN), R_SCENE, 80, 50, FIT_DEV, common_pts(t),
               f"The stand in the bowl with the screw at {t} and the cup slid in; the full jug on the rails.")
        render(f"level{t}", bowl() + G.jug_meshes() + G.device(t, SPIN) + trays(), R_LEVEL, 150, 40, FIT_ALL, common_pts(t),
               f"Seen at table height, the screw at {t}: the spout's height beside the two trays' edges.")
    # looking into the screw's top end (panel 15): the spiral's turns inside the tube
    T = G.T_screw(25, 90.0)
    u = T[:3, 2]
    Rend = G.cam("custom", az=-90.0, el=25.0)
    render("screw-end", [(G.tf(Vs, T), Fs, G.COL["screw"], "solid"), (G.tf(Vc, T @ X._crank_local()), Fc, G.COL["crank"], "solid")], Rend, 30, 30,
           [G.screw_point(25, SPIN, (x, y, X.L_SCREW)) for x, y in ((-20, -20), (20, 20), (-20, 20), (20, -20))],
           {"c": G.screw_point(25, SPIN, (0, 0, X.L_SCREW)), "low": G.screw_point(25, SPIN, (X.RI - 3, 0, X.L_SCREW - 20))},
           "Looking into the still screw's open top end: the turns of the spiral inside the tube.")
    json.dump(POINTS, open(PTS, "w"), indent=1)
