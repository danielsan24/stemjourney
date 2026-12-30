#!/usr/bin/env python3
"""AC+2 Two Sizes of Whistle: parametric parts (build123d) for the activity card. Run:  .venv/bin/python experiments/AC+2/cad/ac_plus_2.py

Original design, redesign from concept: no outside geometry, no outside number.

What it is: a whistle is one flat bar, printed lying on its side. Breath enters through a drinking straw pushed into the tapered
STRAW HOLE, passes the LIMITER (a small square hole that keeps the whistle from being blown too hard), spreads in a small room, leaves
through the flat SLOT, crosses the WINDOW and meets the EDGE. The air in the closed TUBE behind the window swings: that is the note.
Slot, window and edge are outlines in the plane of the bed, so the printer draws them at its most exact and nothing needs supports.
The small whistle has every inside length at SMALL times the big one. Only the straw hole is the same.

Part frame (mm), as printed: x along the whistle, x = 0 at the slot's end (straw end at -x, closed end at +x); y from the back (0) to
the front, where the window is; z up from the bed.
In use the window looks up: place() turns the printed part so that +y points up.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Box, Cylinder, Line, Plane, Polygon, Pos, Rot, ThreePointArc, chamfer, extrude, fillet, loft, make_face

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402
import check_mesh as CM  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- bought object: the straw
STRAW_OD = (5.0, 6.0, 8.0)      # thinnest, usual and thickest straw the card allows, outside
STRAW_L = 200.0                 # for the pictures
TOL = 0.15                      # printer-to-printer variation of an opening

# ---------------------------------------------------------------- straw hole: the same on both whistles
SOCK_L = 28.0                   # depth
SOCK_D0 = 9.4                   # at the mouth: free for the thickest straw (+1.4)
SOCK_D1 = 4.5                   # at the bottom: narrower than the thinnest straw (-0.5), so every straw wedges on the way (press fit by taper)
SOCK_WALL = 1.6                 # least wall round the mouth
SOCK_Z = 6.4                    # height of its axis above the bed
SOCK_ROOF = 1.2                 # least wall over the peak of its roof

# ---------------------------------------------------------------- inside lengths of the big whistle; the small one has SMALL times each
SMALL = 0.75
SLOT_H = 10.0                   # inside height (z) of slot, window, room and tube
SLOT_GAP = 1.1                  # gap of the slot
SLOT_L = 10.0                   # length of the slot
WINDOW = 4.4                    # slot's end to the edge
TUBE_D = 12.0                   # depth of the tube (y)
TUBE_L = 100.0                  # slot's end to the closed end
LIMITER = 2.6                   # side of the square hole
ROOM_L = 8.0                    # small room between limiter and slot
EDGE_T = 0.64                   # flat on the edge; 0.48 on the small one: one printed line, not a knife
EDGE_DEG = 20.0                 # slope of the ramp behind the edge
LEAD = 1.0                      # chamfer where the slot begins
# walls, scaled too
WALL = 2.2
FRONT = 2.6                     # front wall (y) of the tube
# outside
OUT_Z = SLOT_H + 2 * WALL       # height as printed, both whistles
R_CORNER = 2.0                  # closed end
R_MOUTH = 0.6                   # straw end: small, so that the rim of the straw hole keeps its wall
EDGE_CH = 0.4                   # first-layer chamfer, and the same on the top rim
MARK_H, MARK_DEPTH = 5.5, 0.6

CUT = 0.01                      # cutters overlap by this much, so that no skin is left between two rooms

SMALL_PARTS_MM = 30.0


class Dim:
    """every length of one whistle"""

    def __init__(self, s):
        self.s = s
        self.H, self.h, self.Lw, self.W, self.D, self.L = (v * s for v in (SLOT_H, SLOT_GAP, SLOT_L, WINDOW, TUBE_D, TUBE_L))
        self.lim, self.room, self.edge, self.lead = (v * s for v in (LIMITER, ROOM_L, EDGE_T, LEAD))
        self.wall, self.front = WALL * s, FRONT * s
        self.y0, self.y1 = self.wall, self.wall + self.D        # tube, back and front
        self.yj = self.y1 + self.edge / 2                       # middle of the slot = middle of the edge
        self.Y = self.y1 + self.front                           # outside depth
        self.Z = OUT_Z                                          # outside height, the same for both
        self.z0 = (self.Z - self.H) / 2
        self.xr = -self.Lw - self.room                          # room starts
        self.xs = self.xr - self.wall                           # bottom of the straw hole
        self.X0, self.X1 = self.xs - SOCK_L, self.L + self.wall
        self.ys, self.zs = self.Y / 2, SOCK_Z               # axis of the straw hole
        self.ramp = (self.front - self.edge) / math.tan(math.radians(EDGE_DEG))


def _box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def _hole_face(d, x, y, z):
    """circle with a 45-degree peaked roof (teardrop): prints without supports; a round straw touches it all round but for the peak"""
    r = d / 2
    a = r * math.sqrt(0.5)
    pl = Plane(origin=(x, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return pl * make_face([ThreePointArc((-a, a), (0, -r), (a, a)), Line((a, a), (0, 2 * a)), Line((0, 2 * a), (-a, a))])


def peak_gap(od):
    """mm2 of air left in the peak above a stiff round straw"""
    r = od / 2
    return r * r * (1 - math.pi / 4)


def straw_hole(d):
    over = 1.0                                                  # runs past the end face
    grow = (SOCK_D0 - SOCK_D1) / SOCK_L * over
    return loft([_hole_face(SOCK_D0 + grow, d.X0 - over, d.ys, d.zs), _hole_face(SOCK_D1, d.xs, d.ys, d.zs)], ruled=True)


def whistle(s=1.0):
    d = Dim(s)
    b = _box(d.X0, d.X1, 0, d.Y, 0, d.Z)
    up = b.edges().filter_by(Axis.Z).sort_by(Axis.X)
    b = fillet(up[2:], R_CORNER)
    b = fillet(b.edges().filter_by(Axis.Z).sort_by(Axis.X)[:2], R_MOUTH)
    b = chamfer(b.edges().group_by(Axis.Z)[0] + b.edges().group_by(Axis.Z)[-1], EDGE_CH)
    zi = (d.z0, d.z0 + d.H)
    b -= straw_hole(d)
    b -= _box(d.xs - CUT, d.xr + CUT, d.ys - d.lim / 2, d.ys + d.lim / 2, d.zs - d.lim / 2, d.zs + d.lim / 2)     # limiter
    b -= _box(d.xr, -d.Lw, d.y0, d.yj + d.h / 2, *zi)                                                              # room
    b -= _box(-d.Lw - CUT, CUT, d.yj - d.h / 2, d.yj + d.h / 2, *zi)                                             # slot
    lead = Polygon((-d.Lw - CUT, d.yj - d.h / 2 + CUT), (-d.Lw - CUT, d.yj - d.h / 2 - d.lead), (-d.Lw + d.lead, d.yj - d.h / 2 + CUT), align=None)
    b -= Pos(0, 0, zi[0]) * extrude(lead, d.H, dir=(0, 0, 1))
    b -= _box(0, d.L, d.y0, d.y1, *zi)                                                                             # tube
    b -= _box(0, d.W, d.y1 - CUT, d.Y + 1, *zi)                                                                   # window
    k = (d.front - d.edge + 1) / math.tan(math.radians(EDGE_DEG))
    ramp = Polygon((d.W - CUT, d.y1 + d.edge), (d.W + k, d.Y + 1), (d.W - CUT, d.Y + 1), align=None)
    b -= Pos(0, 0, zi[0]) * extrude(ramp, d.H, dir=(0, 0, 1))
    t = stroke_text(f"{round(100 * s)}", height=MARK_H)
    b -= Pos(d.xs - SOCK_L / 2, d.Y / 2, d.Z) * extrude(t, MARK_DEPTH, both=True)
    return b


PARTS = {"whistle_big": lambda: whistle(1.0), "whistle_small": lambda: whistle(SMALL)}
QTY = {"whistle_big": 1, "whistle_small": 1}
SCALE = {"whistle_big": 1.0, "whistle_small": SMALL}


# ================================================================ in use
def place(p, s):
    """printed frame -> in use: lying on its back (y = 0 on the table), window up. x stays, the front (+y) becomes +z"""
    d = Dim(s)
    return Rot(90, 0, 0) * Pos(0, 0, -d.Z / 2) * p


def straw_depth(od, err=0.0):
    """how deep a straw goes until it wedges; err: the hole is that much wider"""
    return min(SOCK_L, max(0.0, (SOCK_D0 + err - od) / (SOCK_D0 - SOCK_D1) * SOCK_L))


def straw(od=STRAW_OD[1], s=1.0, length=STRAW_L):
    """a straw in place, in the printed frame; it runs to -x"""
    d = Dim(s)
    end = d.X0 + straw_depth(od)
    c = Cylinder(od / 2, length) - Cylinder(od / 2 - 0.25, length + 1)
    return Pos(end - length / 2, d.ys, d.zs) * Rot(0, 90, 0) * c


# ================================================================ checks
def model():
    s = importlib.util.spec_from_file_location("ac2_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def inside(p, x, y, z):
    return any(q.is_inside((x, y, z)) for q in p.solids())


def run_of_air(p, a, b, n=400):
    """length of the air on the line a-b, measured on the solid"""
    L = math.dist(a, b)
    return L * sum(not inside(p, *(a[i] + (b[i] - a[i]) * (k + 0.5) / n for i in range(3))) for k in range(n)) / n


def assembly_checks(P):
    out = {}
    M = model()
    want = {"H": SLOT_H, "h": SLOT_GAP, "W": WINDOW, "D": TUBE_D, "L": TUBE_L, "Lw": SLOT_L, "lim": LIMITER, "scale": SMALL}
    for k, v in want.items():
        assert abs(M.INPUTS[k]["value"] - v) < 1e-9, f"model.py {k}"
    # 1 the straw hole takes every allowed straw, over the tolerance
    tab = {}
    for od in STRAW_OD:
        tab[f"{od:g} mm straw"] = [round(straw_depth(od, e), 1) for e in (-TOL, 0, TOL)]
        for e in (-TOL, 0, TOL):
            assert 6.0 <= straw_depth(od, e) < SOCK_L, "wedges before the bottom and at least 6 mm deep"
    out["1 how deep a straw goes, mm, hole at -0.15 / nominal / +0.15"] = tab
    half = math.degrees(math.atan((SOCK_D0 - SOCK_D1) / 2 / SOCK_L))
    out["1 taper, degrees to each side (holds by friction above tan = %.2f)" % math.tan(math.radians(half))] = round(half, 1)
    assert math.tan(math.radians(half)) < 0.15
    out["1 gap left in the peak over a stiff straw mm2 (model.py leak_mm2)"] = {f"{od:g} mm straw": round(peak_gap(od), 1) for od in STRAW_OD}
    assert max(peak_gap(od) for od in STRAW_OD) < M.ASSUMPTIONS["leak_mm2"]["range"][1]
    # 2 the air path on the solids
    for n, p in P.items():
        s = SCALE[n]
        d = Dim(s)
        zc = d.Z / 2
        m = {}
        m["slot gap"] = run_of_air(p, (-d.Lw / 2, d.yj - 1.2 * s, zc), (-d.Lw / 2, d.yj + 1.2 * s, zc))
        m["window"] = run_of_air(p, (-1, d.yj, zc), (d.W + 2 * s, d.yj, zc)) - 1
        m["tube length"] = run_of_air(p, (0.005, d.y0 + d.D / 2, zc), (d.X1, d.y0 + d.D / 2, zc), 2000)
        m["tube depth"] = run_of_air(p, (d.L / 2, 0, zc), (d.L / 2, d.Y, zc))
        m["inside height"] = run_of_air(p, (d.L / 2, d.y0 + 1, 0), (d.L / 2, d.y0 + 1, d.Z))
        m["limiter"] = run_of_air(p, (d.xs + d.wall / 2, 0, d.zs), (d.xs + d.wall / 2, d.Y, d.zs))
        assert d.z0 < d.zs - d.lim / 2 and d.zs + d.lim / 2 < d.z0 + d.H, "limiter opens into the room"
        for k, v in (("slot gap", d.h), ("window", d.W), ("tube length", d.L), ("tube depth", d.D), ("inside height", d.H), ("limiter", d.lim)):
            assert abs(m[k] - v) < 0.06, (n, k, m[k], v)
        out[f"2 {n}: measured on the solid, mm"] = {k: round(v, 2) for k, v in m.items()}
        assert inside(p, d.W + 0.2, d.yj, zc) and not inside(p, d.W + 0.2, d.y1 + d.edge + 0.15, zc), "edge"
        assert not inside(p, d.W / 2, d.Y - 0.2, zc) and inside(p, d.W / 2, d.Y - 0.2, d.z0 / 2) and inside(p, d.W / 2, d.Y - 0.2, d.Z - d.z0 / 2), "window open to the front, a cheek on each side"
        assert not inside(p, d.X0 + 0.5, d.ys, d.zs) and not inside(p, d.xs - 0.5, d.ys, d.zs), "straw hole open"
        # the limiter's jet meets the block, not the slot
        assert d.ys + d.lim / 2 < d.yj - d.h / 2 - d.lead - 0.5, "limiter not in line with the slot"
        # the edge stays inside the jet when slot and edge are each printed 0.15 mm off
        assert d.edge / 2 + 2 * TOL < d.h / 2 + 2 * TOL and 2 * TOL < 0.5 * d.h, "edge in the jet"
    d1, d2 = Dim(1.0), Dim(SMALL)
    for k in ("H", "h", "Lw", "W", "D", "L", "lim", "room", "edge"):
        assert abs(getattr(d2, k) / getattr(d1, k) - SMALL) < 1e-9
    out["2 small / big, every inside length"] = SMALL
    # 3 posed: straw in the hole, the window free
    for n, s in SCALE.items():
        d = Dim(s)
        st = straw(6.0, s)
        x = P[n] & st
        v = sum(q.volume for q in x.solids()) if x is not None and hasattr(x, "solids") else 0.0
        out[f"3 {n}: straw squeezed by the taper mm3"] = round(v, 2)
        assert v < 6.0
        assert st.bounding_box().max.X < d.xs, "straw end clear of the limiter"
    out["3 lips to window, 200 mm straw 6 mm wide, big / small mm"] = [round(STRAW_L + SOCK_L - straw_depth(6.0) + Dim(s).wall + Dim(s).room + Dim(s).Lw) for s in (1.0, SMALL)]
    out["4 snap fits"] = "none: the straw pulls out"
    # 5 the numbers of the card
    out["5 model"] = M.oracle()
    # 6 least walls
    w = {n: {"front wall over the slot": round(Dim(s).Y - Dim(s).yj - Dim(s).h / 2, 2), "back": round(Dim(s).wall, 2), "sides": round(Dim(s).z0, 2),
             "round the straw hole": round(min(Dim(s).Y / 2, SOCK_Z) - SOCK_D0 / 2, 2), "over the straw hole's peak": round(OUT_Z - SOCK_Z - SOCK_D0 / math.sqrt(2), 2), "edge (flat)": round(Dim(s).edge, 2)} for n, s in SCALE.items()}
    out["6 walls mm"] = w
    for v in w.values():
        assert min(x for k, x in v.items() if not k.startswith("edge")) >= 1.2 and v["back"] >= 1.6 and v["sides"] >= 1.6 and v["round the straw hole"] >= SOCK_WALL - 0.01 and v["over the straw hole's peak"] >= SOCK_ROOF
    out["6 longest bridge mm: roof of the tube, big / small"] = [TUBE_D, TUBE_D * SMALL]
    for n, p in P.items():
        assert max(p.bounding_box().size) >= SMALL_PARTS_MM
    out["size of every part mm"] = {n: [round(v, 1) for v in tuple(p.bounding_box().size)] for n, p in P.items()}
    return out


def mass_checks():
    g = {}
    for nm in QTY:
        m = CM.load(os.path.join(OUT, f"{nm}.stl"))
        g[nm] = float(CM.estimate(m, 1.24, 0.2)[0])
        assert g[nm] >= 0.25 * abs(m.volume) / 1000 * 1.24, nm
    assert sum(g[n] * q for n, q in QTY.items()) <= 0.9 * 72
    return {"7 grams each (volume model)": g}


# ================================================================ outputs
PRINT = {"whistle_big": ("big whistle (marked 100)", "1", "flat on its side, number up"),
         "whistle_small": ("small whistle (marked 75)", "1", "flat on its side, number up")}
NAMES = {"whistle_big": "big whistle", "whistle_small": "small whistle"}


def features():
    F = []
    add = lambda part, feature, xyz, face: F.append({"part": part, "feature": feature, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for n, s in SCALE.items():
        d = Dim(s)
        zc = d.Z / 2
        add(n, "straw hole", (d.X0, d.ys, d.zs), "left end")
        add(n, f"number {round(100 * s)}", (d.xs - SOCK_L / 2, d.Y / 2, d.Z), "top as printed (a side in use)")
        add(n, "limiter", (d.xs + d.wall / 2, d.ys, d.zs), "inside")
        add(n, "slot's end", (0, d.yj, zc), "in the window")
        add(n, "window", (d.W / 2, d.Y, zc), "front (up in use)")
        add(n, "edge", (d.W, d.yj, zc), "in the window")
        add(n, "closed end", (d.X1, d.Y / 2, zc), "right end")
        add(n, "hold here: middle of the closed half", (d.L * 0.72, 0, zc), "back and sides, behind the window")
        add(n, "tube, middle of the air inside", (d.L / 2, d.y0 + d.D / 2, zc), "inside; cut the part at z = %.2f to show it" % zc)
        add(n, "6 mm straw: its end in the hole", (d.X0 + straw_depth(6.0), d.ys, d.zs), "inside")
        add(n, "6 mm straw, 200 mm long: the lips' end", (d.X0 + straw_depth(6.0) - STRAW_L, d.ys, d.zs), "straw()")
    return F


def main():
    P = {n: f() for n, f in PARTS.items()}
    for n, p in P.items():
        assert len(p.solids()) == 1, n
        export_part(p, OUT, n)
    chk = assembly_checks(P)
    chk |= mass_checks()
    dump = lambda o, f: json.dump(o, open(os.path.join(HERE, f), "w"), indent=1, ensure_ascii=False)
    dump(chk, "assembly_checks.json")
    dump({k: list(v) for k, v in PRINT.items()}, "notes_rows.json")
    dump([{"id": n, "name": NAMES[n], "qty": QTY[n], "bbox_mm": [round(v, 2) for v in tuple(P[n].bounding_box().size)],
           "min_wall_mm": round(min(Dim(SCALE[n]).Y - Dim(SCALE[n]).yj - Dim(SCALE[n]).h / 2, OUT_Z - SOCK_Z - SOCK_D0 / math.sqrt(2)), 2), "role": "sound", "load_path": False, "small": False,
           "marks": [f"{round(100 * SCALE[n])}, 0.6 mm deep, over the straw hole"], "print_face": PRINT[n][2]} for n in P], "parts.json")
    dump(features(), "features.json")
    dump(model().oracle(), "oracle.json")
    print(json.dumps(chk, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
