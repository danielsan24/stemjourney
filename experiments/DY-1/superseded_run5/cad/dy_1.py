#!/usr/bin/env python3
"""DY-1 Straw Rocket Range: three bottle tops (10, 45, 75 degrees), three printed straws and a former (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-211: NASA JPL "Make a Straw
Rocket" and Scholastic "Drinking-straw rockets" were read for understanding only): no geometry, text or images copied.
Run:  .venv/bin/python experiments/DY-1/cad/dy_1.py

Outside source (LESSONS 18): the bottle mouth's nominal bore (PCO 1881 neck, 21.74 mm) and thread diameter (27.4 mm)
are imported from FL-1's bottle-neck standard (experiments/FL-1/cad/fl_1.py), which took them from
  # source: BOSL2, bottlecaps.scad (pco1881_neck), Revar Desmera and BOSL2 contributors, BSD 2-Clause,
  #         https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad
No second standard is invented here; nothing else is taken from outside.

Judgement call (written in spec.md too): the tops PUSH into the mouth on a taper, they do not screw onto FL-1's PCO 1881
thread. The best bottles for a squeeze are thin 500 ml water bottles, and many of them have lighter, shorter neck
finishes than the fizzy-drink PCO 1881 (FL-1 shows that even the older PCO 1810 binds on that thread); a taper takes
any mouth from MOUTH_MIN to MOUTH_MAX, the PCO 1881 bore (21.74) in the middle of it, and a tape wrap is its adjustment.

The parts (all in print orientation in the files; the tops are also modelled in their use orientation, see below):
- top 10 / top 45 / top 75: a cone (tip down) that wedges into the bottle's mouth, a round head (HEAD_D x HEAD_H) with a
  press-fit socket for its straw at 10, 45 or 75 degrees above the ground when the bottle stands upright. An air
  channel runs up the cone's axis into the socket's bottom. The socket opens on a flat facet square to the straw; the
  facet is also the stop for the rocket's back end. Cut into the head's top face: the number (10, 45, 75) and an arrow
  that points the way the straw points; cut into the cone's tip: the size letter (M; L on the L tops).
  Printed as used: cone tip on the bed, head up (the cone narrows 9 degrees downward, the head's underside is a
  40-degree chamfer, the shallow sockets are teardrops pointing up).
- straw (x3): tube STRAW_OD x STRAW_ID x STRAW_L, printed standing, rounded tip up.
- former: rod FORMER_D (straw + ROCKET_CLEAR) with a knob, printed standing on the knob.

Coordinates of a top ("head frame"): origin on the cone's axis at the cone's top (the head's underside), z up, +x the
way the straw points. The lane frame (features.json, oracle.json): origin = the launch line on the ground, straight in
front of the bottle; +x down the lane; z up; the bottle's front touches the line, so its axis is at x = -BOTTLE_R.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, Vector, extrude, mirror, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "FL-1", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
import fl_1  # noqa: E402  (the project's bottle-neck standard; import only, never a second copy)

# ---------------- bought object: the bottle's mouth (we do not print it) ----------------
NECK_LIP_ID = fl_1.NECK_LIP_ID   # 21.74 mm, PCO 1881 bore (source: BOSL2 bottlecaps.scad via FL-1, see the docstring)
NECK_T = fl_1.NECK_T             # 27.4 mm, PCO 1881 thread outside diameter (head must clear the neck finish)
MOUTH_MIN, MOUTH_MAX = 18.0, 23.5   # band of 500 ml bottle mouths the taper must take: ASSUMED, not measured, no cited
#                                     source (the PCO 1881 bore 21.74 is inside it); Needs a human: one water bottle
BOTTLE_R = 32.0                  # half the width of a 500 ml bottle (model.py bottle_r_m): the front touches the launch line
BOTTLE_H = (170.0, 200.0, 230.0)  # ground to mouth lip, min / nominal / max (model.py bottle_h_m): assumed, not measured
BOTTLE_G = 12.0                  # an empty 500 ml water bottle, grams: ASSUMED (9-15 g typical), not weighed
BOTTLE_FOOT_R = 25.0             # radius of the circle the bottle stands on (petaloid feet): ASSUMED, not measured

# ---------------- fits (diametral clearances; GUIDANCE 5.3 classes) ----------------
STRAW_OD = 7.0                   # printed straw outside (the rocket and the socket meet it)
SOCKET_CLEAR = 0.05              # press fit (class -0.05...+0.10): straw in its socket, printed to printed
L_DELTA = 0.15                   # L tops: socket + 0.15 (contract variant l_tops); adjustable feature
SOCKET_D = {"M": STRAW_OD + SOCKET_CLEAR, "L": STRAW_OD + SOCKET_CLEAR + L_DELTA}   # 7.05 / 7.20
TAPE_T = 0.05                    # one layer of clear tape (household; adjustable feature for a loose straw or cone)
ROCKET_CLEAR = 1.0               # free fit (paper on printed): former = straw + 1.0, so the rolled rocket slides on
FORMER_D = STRAW_OD + ROCKET_CLEAR   # 8.0
ROCKET_MIN_CLEAR = 0.5           # smallest clearance accepted for the rocket on the straw (asserted at the worst printer)
PAPER_T = 0.10                   # bought object: printer paper, about 0.1 mm per layer
ROCKET_LAYERS = 2                # 60 mm strip round an 8 mm former: about 2.3 turns (rocket outside about 8.4)
MACHINE_VAR = 0.15               # +-0.15 printer variation used in the checks
CONE_TOP_D = 24.0                # taper (wedge fit in the bought mouth): diameter at the head's underside
CONE_TIP_D = 17.5                # taper: diameter at the tip (enters the mouth first)
CONE_L = 20.0                    # taper length; half-angle about 9.2 degrees (self-locking with friction 0.3)
WEDGE_MARGIN = 1.5               # the wedge line must stay this far inside the cone for the smallest and largest mouth
HEAD_LIP_GAP = 1.0               # the head's underside must stay at least this far above the bottle's lip

# ---------------- straw, socket, air path ----------------
STRAW_ID = 4.0                   # air bore of the straw (wall 1.5 mm)
STRAW_L = 90.0                   # 15 in the socket + 75 out (model.py tube_free_m)
SOCKET_DEPTH = 15.0              # socket depth along the straw, facet to the stop (straw end)
AIR_D = 5.0                      # air channel up the cone's axis, cone tip to the socket's bottom
DRILL_DEG = 40.0                 # the channel's top ends in a cone at 40 deg from vertical (no flat ceiling)
DRILL_FLAT = 1.0                 # ... truncated at 1 mm across (a 1 mm bridge; no pole in the mesh)
TEAR_DEG = 50.0                  # teardrop sockets (tops 10 and 45): tangent points 50 deg from the top, flanks 40 deg
TEAR_MAX_ANGLE = 50.0            # sockets at or below this angle get the teardrop (the 75 socket is near vertical)
TIP_R = 1.0                      # rounded outer edge of the straw's tip (the paper slides over it)

# ---------------- head ----------------
HEAD_D = 32.0
HEAD_H = 18.0
UNDER_DEG = 40.0                 # head underside: chamfer from the cone's top out to HEAD_D, 40 deg from vertical
TOP_CH = 1.0                     # 45-degree chamfer on the head's top outer edge (upward-facing)
ANGLES = (10, 45, 75)            # degrees above the ground, bottle upright (the variable; model.py)
SOCKET_E = {10: (15.0, 10.0), 45: (12.0, 14.5), 75: (6.0, 16.5)}   # socket entry centre on the facet (x, z), head frame

# ---------------- marks (cut, >= 0.6 deep, >= 3 tall) ----------------
BED_CH = 0.4                     # first-layer chamfer: bed-face edge of every bore and of every edge that enters a bore
MARK_D = 0.6
NUM_H = 6.0                      # the number on the head's top face (reads upright for the launcher behind the bottle)
NUM_C = (-8.5, 4.5)              # its centre (head frame, x, y)
ARROW = {"x0": -13.0, "x_head": -5.0, "x_tip": -1.0, "y": -5.0, "shaft_w": 1.6, "head_w": 5.0}
VAR_H = 3.5                      # size letter (M / L) cut into the cone's tip face (reads from below)
VAR_C = (0.0, -5.6)

# ---------------- former ----------------
FORMER_L = 130.0                 # overall
KNOB_D = 20.0
KNOB_H = 10.0
STRIP = (100.0, 60.0)            # paper strip (household, cut by the grown-up): long side along the former
NOSE_FOLD = 15.0                 # the nose folded over twice (about 7.5 mm each): rocket about 85 mm long

EPS = 0.01                       # boolean overlap only; no effect on any size
EXT = 1.0                        # cutters run this far past the face they open; no effect on any size


def _u(a):
    t = math.radians(a)
    return Vector(math.cos(t), 0, math.sin(t))


def _n_up(a):
    """unit vector square to the straw, in the x-z plane, pointing up (teardrop apex direction)."""
    t = math.radians(a)
    return Vector(-math.sin(t), 0, math.cos(t))


def socket_E(a):
    x, z = SOCKET_E[a]
    return Vector(x, 0, z)


def socket_P(a):
    """the socket's bottom (the straw's end, its stop) on the straw axis."""
    return socket_E(a) - _u(a) * SOCKET_DEPTH


def straw_tip(a):
    return socket_P(a) + _u(a) * STRAW_L


def h_ch():
    return (HEAD_D - CONE_TOP_D) / 2 / math.tan(math.radians(UNDER_DEG))


def _revolve(pts):
    return revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)


def body():
    """cone + head as one solid of revolution, with the bed chamfer on the cone tip's outer edge."""
    k = (CONE_TOP_D - CONE_TIP_D) / 2 / CONE_L
    r_tip = CONE_TIP_D / 2
    pts = [(0, -CONE_L), (r_tip - BED_CH, -CONE_L), (r_tip + k * BED_CH, -CONE_L + BED_CH), (CONE_TOP_D / 2, 0),
           (HEAD_D / 2, h_ch()), (HEAD_D / 2, HEAD_H - TOP_CH), (HEAD_D / 2 - TOP_CH, HEAD_H), (0, HEAD_H)]
    return _revolve(pts)


def socket_cutter(a, var="M"):
    u, n = _u(a), _n_up(a)
    r = SOCKET_D[var] / 2
    P, E = socket_P(a), socket_E(a)
    pl = Plane(origin=P, x_dir=n, z_dir=u)
    c = pl * Cylinder(r, SOCKET_DEPTH + EXT + 10, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if a <= TEAR_MAX_ANGLE:
        t = math.radians(TEAR_DEG)
        apex = r / math.cos(t)
        tri = Polygon((0, 0), (r * math.cos(t), -r * math.sin(t)), (apex, 0), (r * math.cos(t), r * math.sin(t)), align=None)  # CCW: extrudes along +u
        c = c + extrude(pl * tri, SOCKET_DEPTH + EXT + 10)
    # countersink (first-layer style 45-degree lead-in) at the facet, square to the straw
    pc = Plane(origin=E + u * EXT, x_dir=n, z_dir=-u)
    c = c + pc * Cone(r + BED_CH + EXT, r - EPS, BED_CH + EXT + EPS, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return c


def facet_cutter(a):
    """everything beyond the plane through E square to the straw: makes the flat facet the socket opens on."""
    return Plane(origin=socket_E(a), x_dir=_n_up(a), z_dir=_u(a)) * Box(120, 120, 120, align=(Align.CENTER, Align.CENTER, Align.MIN))


def air_cutter(a):
    r = AIR_D / 2
    z_top = socket_P(a).Z + 1.0
    ch = Pos(0, 0, -CONE_L - EXT) * Cylinder(r, z_top + CONE_L + EXT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    rt = DRILL_FLAT / 2
    drill = Pos(0, 0, z_top - EPS) * Cone(r, rt, (r - rt) / math.tan(math.radians(DRILL_DEG)), align=(Align.CENTER, Align.CENTER, Align.MIN))
    bed = Pos(0, 0, -CONE_L - EXT) * Cone(r + BED_CH + EXT, r - EPS, BED_CH + EXT + EPS, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return ch + drill + bed


def _sketch_cut(sk, z0, depth):
    return Pos(0, 0, z0 - depth) * extrude(sk, depth + EXT)


def arrow_sketch():
    A = ARROW
    pts = [(A["x0"], A["y"] - A["shaft_w"] / 2), (A["x_head"], A["y"] - A["shaft_w"] / 2), (A["x_head"], A["y"] - A["head_w"] / 2),
           (A["x_tip"], A["y"]), (A["x_head"], A["y"] + A["head_w"] / 2), (A["x_head"], A["y"] + A["shaft_w"] / 2),
           (A["x0"], A["y"] + A["shaft_w"] / 2)]
    return Polygon(*pts, align=None)


def number_sketch(a):
    return Pos(NUM_C[0], NUM_C[1]) * Rot(0, 0, -90) * stroke_text(str(a), height=NUM_H)


def letter_sketch(var):
    # read from below (the tip face is the bed face): mirror across the y-z plane
    return mirror(Pos(VAR_C[0], VAR_C[1]) * stroke_text(var, height=VAR_H), Plane.YZ)


def top(a, var="M"):
    b = body() - facet_cutter(a)
    b = b - socket_cutter(a, var) - air_cutter(a)
    b = b - _sketch_cut(number_sketch(a), HEAD_H, MARK_D) - _sketch_cut(arrow_sketch(), HEAD_H, MARK_D)
    b = b - Pos(0, 0, -CONE_L - EXT) * extrude(letter_sketch(var), MARK_D + EXT)
    return b


def top_print(a, var="M"):
    """the file: cone tip on the bed (z = 0)."""
    return Pos(0, 0, CONE_L) * top(a, var)


def straw():
    ro, ri = STRAW_OD / 2, STRAW_ID / 2
    pts = [(ri + BED_CH, 0), (ro - BED_CH, 0), (ro, BED_CH), (ro, STRAW_L - TIP_R)]
    for i in range(1, 9):
        t = math.radians(90 * i / 8)
        pts.append((ro - TIP_R + TIP_R * math.cos(t), STRAW_L - TIP_R + TIP_R * math.sin(t)))
    pts += [(ri + 0.3, STRAW_L), (ri, STRAW_L - 0.3), (ri, BED_CH)]
    return _revolve(pts)


def former():
    rk, rr = KNOB_D / 2, FORMER_D / 2
    pts = [(0, 0), (rk - BED_CH, 0), (rk, BED_CH), (rk, KNOB_H - 1.0), (rk - 1.0, KNOB_H), (rr, KNOB_H), (rr, FORMER_L - rr)]
    for i in range(1, 8):      # rounded tip, ending in a small flat (no pole on the axis: clean mesh)
        t = math.radians(70 * i / 7)
        pts.append((rr * math.cos(t), FORMER_L - rr + rr * math.sin(t)))
    pts.append((0, pts[-1][1]))
    return _revolve(pts)


# ------------------------------------------------------------------ geometry facts used by the checks
def taper_k():
    return (CONE_TOP_D - CONE_TIP_D) / 2 / CONE_L


def taper_half_angle():
    return math.degrees(math.atan(taper_k()))


def wedge_z(mouth):
    """head-frame z of the bottle's lip when the cone wedges in a mouth of this bore."""
    return -(CONE_TOP_D - mouth) / 2 / taper_k()


def rocket_len(open_nose=False):
    return STRIP[0] if open_nose else STRIP[0] - NOSE_FOLD


def rocket_od():
    return FORMER_D + 2 * ROCKET_LAYERS * PAPER_T


def rocket_solid(a, open_nose=False):
    """the rolled paper rocket on its straw, back end on the facet (posed check only; not printed)."""
    pl = Plane(origin=socket_E(a), x_dir=_n_up(a), z_dir=_u(a))
    L = rocket_len(open_nose)
    return pl * (Cylinder(rocket_od() / 2, L, align=(Align.CENTER, Align.CENTER, Align.MIN))
                 - Cylinder(FORMER_D / 2, L, align=(Align.CENTER, Align.CENTER, Align.MIN)))


def straw_posed(a):
    pl = Plane(origin=socket_P(a), x_dir=_n_up(a), z_dir=_u(a))
    return pl * straw()


def neck_solid(mouth):
    """the bottle's neck finish as a plain tube (bought object, for the posed check): lip at the wedge line."""
    zl = wedge_z(mouth)
    return Pos(0, 0, zl - 17.0) * (Cylinder(NECK_T / 2, 17.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
                                   - Cylinder(mouth / 2, 17.0, align=(Align.CENTER, Align.CENTER, Align.MIN)))


def inside(solid, p):
    return solid.is_inside(Vector(*p)) if not isinstance(p, Vector) else solid.is_inside(p)


# ------------------------------------------------------------------ physics estimates (model estimates, not bench-tested)
MU_PLA_PET = 0.30      # friction PLA on PET: ASSUMED, not measured
PUSH_IN_N = 20.0       # a child's push-and-twist on the top: ASSUMED, not measured
SQUEEZE_KPA = (5.0, 15.0)   # pressure under a hard two-hand squeeze (model.py energy note): assumed, not measured
STRAW_G_EST = 2.9      # per straw, grams (check_mesh estimate, refreshed from check_mesh.json when present)
TOP_G_EST = 9.0


def taper_hold_n(push=PUSH_IN_N, mu=MU_PLA_PET):
    al = math.radians(taper_half_angle())
    N = push / (math.sin(al) + mu * math.cos(al))
    return N * (mu * math.cos(al) - math.sin(al))


def pop_out_n(kpa, mouth=NECK_LIP_ID):
    return kpa * 1e3 * math.pi / 4 * (mouth / 1000) ** 2


def _grams():
    p = os.path.join(HERE, "check_mesh.json")
    g = {"top": TOP_G_EST, "straw": STRAW_G_EST}
    if os.path.exists(p):
        d = {os.path.basename(r["file"])[:-4]: r for r in json.load(open(p))["parts"]}
        if "top_45" in d:
            g["top"] = max(d[f"top_{a}"]["est_grams"] for a in ANGLES)
        if "straw" in d:
            g["straw"] = d["straw"]["est_grams"]
    return g


def tip_push_n(a, h_mouth=BOTTLE_H[2]):
    """sideways push (N) at the top (mouth height) that tips the empty bottle with top and straw, worst direction
    (toward the side the straw leans to). Bottle mass at 0.4 of its height; top at the lip; straw at its middle."""
    g = _grams()
    mid = (socket_P(a) + straw_tip(a)) * 0.5
    m = [(BOTTLE_G, 0.0, 0.4 * h_mouth), (g["top"], 0.0, h_mouth + 5.0),
         (g["straw"], mid.X, h_mouth - wedge_z(NECK_LIP_ID) + mid.Z)]
    M = sum(w for w, _, _ in m)
    xc = sum(w * x for w, x, _ in m) / M
    arm = BOTTLE_FOOT_R - abs(xc)
    return 9.81 * M / 1000 * arm / h_mouth, xc, M


# ------------------------------------------------------------------ fits and checks
def fits():
    rows = {}
    for v in ("M", "L"):
        s = SOCKET_D[v]
        rows[f"straw_in_socket_{v}"] = {"nominal": round(s - STRAW_OD, 3),
                                        "socket_-0.15": round(s - MACHINE_VAR - STRAW_OD, 3),
                                        "socket_+0.15": round(s + MACHINE_VAR - STRAW_OD, 3),
                                        "socket_-0.15_straw_+0.15": round(s - MACHINE_VAR - STRAW_OD - MACHINE_VAR, 3)}
    rows["rocket_on_straw"] = {"nominal": round(FORMER_D - STRAW_OD, 3),
                               "worst (former -0.15, straw +0.15)": round(FORMER_D - STRAW_OD - 2 * MACHINE_VAR, 3)}
    rows["cone_in_mouth"] = {f"mouth {m}": {"lip_z": round(wedge_z(m), 2), "head_gap": round(-wedge_z(m), 2),
                                            "tip_margin": round(CONE_L + wedge_z(m), 2)} for m in (MOUTH_MIN, NECK_LIP_ID, MOUTH_MAX)}
    rows["cone_in_mouth"]["half_angle_deg"] = round(taper_half_angle(), 2)
    return rows


def assembly_checks(export=True):
    res = {}
    # 1. mating pairs at nominal and +-0.15
    assert abs((SOCKET_D["M"] - STRAW_OD) - SOCKET_CLEAR) < 1e-9 and -0.05 <= SOCKET_CLEAR <= 0.10, "press class"
    assert abs(SOCKET_D["L"] - SOCKET_D["M"] - L_DELTA) < 1e-9
    assert SOCKET_D["L"] - MACHINE_VAR - STRAW_OD >= SOCKET_CLEAR - 1e-9, "L tops must take a straw that is tight in M at -0.15"
    worst_rocket = FORMER_D - STRAW_OD - 2 * MACHINE_VAR
    assert worst_rocket >= ROCKET_MIN_CLEAR, worst_rocket
    for m in (MOUTH_MIN, NECK_LIP_ID, MOUTH_MAX):
        z = wedge_z(m)
        assert CONE_L + z >= WEDGE_MARGIN, f"mouth {m}: wedge too near the tip"
        assert -z >= HEAD_LIP_GAP, f"mouth {m}: head would sit on the lip"
    assert CONE_TIP_D < MOUTH_MIN and CONE_TOP_D > MOUTH_MAX
    assert HEAD_D > NECK_T, "head covers the neck finish"
    al = taper_half_angle()
    assert math.tan(math.radians(al)) < MU_PLA_PET, "taper not self-locking at the assumed friction"
    res["fits"] = fits()
    # 2. holes and interfaces on the exported solids
    tops = {(a, v): top(a, v) for a in ANGLES for v in ("M", "L")}
    for (a, v), t in tops.items():
        u, P, E = _u(a), socket_P(a), socket_E(a)
        for s in (0.5, SOCKET_DEPTH / 2, SOCKET_DEPTH - 0.5):
            assert not t.is_inside(P + u * s), f"top {a}{v}: socket axis blocked at {s}"
        # socket wall: solid just outside the bore, in the middle of the socket, all round
        n, y = _n_up(a), Vector(0, 1, 0)
        r = SOCKET_D[v] / 2
        ring = []
        for k in range(12):
            ph = 2 * math.pi * k / 12
            d = n * math.cos(ph) + y * math.sin(ph)
            ring.append(t.is_inside(P + u * (SOCKET_DEPTH / 2) + d * (r + 0.6)))
        assert sum(ring) >= 10, f"top {a}{v}: socket wall missing ({sum(ring)}/12)"
        # air path: cone tip -> channel -> socket bottom
        for z in (-CONE_L + 0.2, -CONE_L / 2, 0.0, min(P.Z, 1.0)):
            assert not t.is_inside(Vector(0, 0, z)), f"top {a}: air channel blocked at z={z}"
        assert not t.is_inside(P - u * 0.5), f"top {a}: no air under the straw's end"
        # the straw's stop: part of its end annulus rests on solid
        stop = [t.is_inside(P - u * 0.2 + (n * math.cos(2 * math.pi * k / 16) + y * math.sin(2 * math.pi * k / 16)) * 2.9)
                for k in range(16)]
        assert sum(stop) >= 5, f"top {a}: straw stop too small ({sum(stop)}/16)"
        # the rocket stop: facet solid round the socket between the countersink and the rocket's outside
        fac = [t.is_inside(E - u * 0.2 + (n * math.cos(2 * math.pi * k / 16) + y * math.sin(2 * math.pi * k / 16)) * (rocket_od() / 2 - 0.1))
               for k in range(16)]
        assert sum(fac) >= 12, f"top {a}: facet does not stop the rocket ({sum(fac)}/16)"
        # cone wall at the wedge line for the PCO 1881 bore
        zw = wedge_z(NECK_LIP_ID)
        assert t.is_inside(Vector(NECK_LIP_ID / 2 - 0.6, 0, zw)) and not t.is_inside(Vector(NECK_LIP_ID / 2 + 0.3, 0, zw))
        res.setdefault("holes", {})[f"top_{a}_{v}"] = {"socket_open": True, "socket_wall_points": f"{sum(ring)}/12",
                                                       "air_path": True, "straw_stop_points": f"{sum(stop)}/16",
                                                       "rocket_stop_points": f"{sum(fac)}/16"}
    s = straw()
    for z in (0.2, STRAW_L / 2, STRAW_L - 0.2):
        assert not s.is_inside(Vector(0, 0, z)), "straw bore blocked"
    assert s.is_inside(Vector((STRAW_OD + STRAW_ID) / 4, 0, STRAW_L / 2))
    f = former()
    assert f.is_inside(Vector(0, 0, FORMER_L - 1)) and f.is_inside(Vector(0, 0, 1))
    assert FORMER_L - KNOB_H >= STRIP[0], "the strip must fit along the rod"
    # 3. posed: straw in top, rocket on straw (closed and open nose), neck under the cone
    posed = {}
    for a in ANGLES:
        t = tops[(a, "M")]
        sp = straw_posed(a)
        v1 = (t & sp).volume
        assert v1 < 1.0, (a, v1)
        for on in (False, True):
            rk = rocket_solid(a, on)
            v2, v3 = (t & rk).volume, (sp & rk).volume
            assert v2 < 1.0 and v3 < 1.0, (a, on, v2, v3)
        for m in (MOUTH_MIN, NECK_LIP_ID, MOUTH_MAX):
            nk = neck_solid(m)
            v4 = (t & nk).volume
            assert v4 < 1.0, (a, m, v4)
        # the straw's end touches its stop: the straw ends at P, the socket's bottom
        posed[f"top_{a}"] = {"straw_x_top": round(v1, 3), "rocket_x_top": round(v2, 3), "rocket_x_straw": round(v3, 3),
                             "rocket_nose_past_straw_tip_mm": round(rocket_len() - (STRAW_L - SOCKET_DEPTH), 1),
                             "open_nose_past_tip_mm": round(rocket_len(True) - (STRAW_L - SOCKET_DEPTH), 1)}
    assert rocket_len() > STRAW_L - SOCKET_DEPTH, "the closed nose must sit past the straw's tip"
    res["posed"] = posed
    # 4. no snap fits. Press fits undone by fingers: straw pulls out of its socket; top twists and pulls out.
    res["snap_fits"] = "none; straw: pull it out by hand; top: twist and pull while the other hand holds the neck"
    # 6. household items: smallest and largest mouth (above), bottle heights (oracle), strip on the rod
    res["household"] = {"mouth_mm": [MOUTH_MIN, NECK_LIP_ID, MOUTH_MAX], "strip_on_rod_mm": [STRIP[0], FORMER_L - KNOB_H]}
    # 8. raised loads and loose parts
    tp = {a: tip_push_n(a) for a in ANGLES}
    res["tipping"] = {f"top_{a}": {"push_N_at_mouth": round(v[0], 3), "com_offset_mm": round(v[1], 1), "mass_g": round(v[2], 1)}
                      for a, v in tp.items()}
    hold = taper_hold_n()
    res["retention"] = {"top_in_mouth_hold_N": round(hold, 1),
                        "pop_out_N": [round(pop_out_n(k), 1) for k in SQUEEZE_KPA],
                        "half_angle_deg": round(al, 2), "self_locking": True}
    assert hold > 0
    # face: the rocket's path stays in front of the bottle (vx > 0 all the way) for any backward lean below this
    res["face"] = {f"top_{a}": {"lean_back_before_straw_vertical_deg": 90 - a,
                                "straw_tip_ahead_of_axis_mm": round(straw_tip(a).X, 1)} for a in ANGLES}
    return res


# ------------------------------------------------------------------ lane frame, oracle, features
def lane(p_head, h_mouth=BOTTLE_H[1], mouth=NECK_LIP_ID):
    """head-frame point -> lane frame (mm): launch line at x = 0, ground at z = 0."""
    return Vector(p_head.X - BOTTLE_R, p_head.Y, p_head.Z + h_mouth - wedge_z(mouth))


def _model():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import expect
    return expect, expect.load_model("DY-1")


def _p_as_built(mod, p, a):
    """model parameters with the CAD's straw-tip position: the model puts the straw's base on the bottle's axis at
    head_m above the mouth and its tip tube_free_m further on; here the base is the socket entry E."""
    E = socket_E(a)
    q = dict(p)
    q["angle_deg"] = float(a)
    q["tube_free_m"] = (STRAW_L - SOCKET_DEPTH) / 1000
    q["head_m"] = (E.Z - wedge_z(NECK_LIP_ID)) / 1000
    q["bottle_r_m"] = (BOTTLE_R - E.X) / 1000
    return q


def oracle():
    expect, mod = _model()
    p0 = expect.nominal_params(mod)
    ranges = {k: v["range"] for k, v in mod.ASSUMPTIONS.items()}
    seed, n = 20261126, 2000
    keys = list(mod.RESULTS)
    built, planned = {}, {}
    for a in ANGLES:
        k = f"d{a}"
        i = keys.index(k)
        fn = lambda p: mod.flight(p)[1]
        rb = expect.run_noisy(lambda p, a=a: mod.flight(_p_as_built(mod, p, a))[1], p0, ranges, n, seed + i)
        rp = expect.run_noisy(lambda p, a=a: mod.flight(dict(p, angle_deg=float(a)))[1], p0, ranges, n, seed + i)
        fb = mod.flight(_p_as_built(mod, p0, a))
        built[a] = {"nominal": fb[1], "p05": rb["p05"], "p95": rb["p95"], "t": fb[4], "apex": fb[2],
                    "vx0": math.sqrt(2 * p0["energy_j"] / (p0["mass_g"] / 1000)) * math.cos(math.radians(a))}
        planned[a] = {"nominal": mod.flight(dict(p0, angle_deg=float(a)))[1], "p05": rp["p05"], "p95": rp["p95"]}
    # open nose, top 45: worst corner of energy x mass at 6 % of the push (model.py OPEN_NOSE_FRAC)
    lo, hi = [], []
    for e in mod.ASSUMPTIONS["energy_j"]["range"]:
        for m in mod.ASSUMPTIONS["mass_g"]["range"]:
            q = _p_as_built(mod, dict(p0, energy_j=e, mass_g=m), 45)
            lo.append(mod.flight(q, energy=mod.OPEN_NOSE_FRAC[0] * e)[1])
            hi.append(mod.flight(q, energy=mod.OPEN_NOSE_FRAC[1] * e)[1])
    # the lane: farthest landing at the most powerful corner (model.py extra(): 0.050 J x 1.3, 1.0 g, cd 0.8, long slide)
    pf = dict(p0, energy_j=0.050 * 1.3, mass_g=1.0, cd=0.8, slide_keep=0.35, mu_floor=0.3, bottle_h_m=0.23)
    far = max(mod.flight(_p_as_built(mod, pf, a))[1] for a in (10, 45))
    far30 = mod.flight(dict(_p_as_built(mod, pf, 45), angle_deg=30.0))[1]
    far = max(far, far30)
    apex75_hi = mod.flight(dict(_p_as_built(mod, pf, 75), angle_deg=81.0))[2]
    hmin = {a: mod.flight(_p_as_built(mod, dict(p0, bottle_h_m=0.17), a))[1] for a in ANGLES}
    hmax = {a: mod.flight(_p_as_built(mod, dict(p0, bottle_h_m=0.23), a))[1] for a in ANGLES}
    r2 = lambda x: round(x, 2)
    o = {
        "zero": 0,
        "d45_lo": r2(built[45]["p05"]),
        "d45_hi": r2(built[45]["p95"]),
        "d_other_lo": r2(min(built[10]["p05"], built[75]["p05"])),
        "d_other_hi": r2(max(built[10]["p95"], built[75]["p95"])),
        "ratio_45_75": r2(built[45]["nominal"] / built[75]["nominal"]),
        "open_nose_max": r2(max(hi)),
        "lane_len": 12,
        "strip": STRIP[0],
        "named_zero": "the launch line: a strip of tape across the ground; the bottle's front touches it; every distance "
                      "is from the launch line to the rocket's nose where it stops (the marker's front edge); 9-12 heels on the line",
        "story_numbers_from_launch_line_m": {
            "d10_nominal": r2(built[10]["nominal"]), "d45_nominal": r2(built[45]["nominal"]), "d75_nominal": r2(built[75]["nominal"]),
            "d10_p05_p95": [r2(built[10]["p05"]), r2(built[10]["p95"])],
            "d45_p05_p95": [r2(built[45]["p05"]), r2(built[45]["p95"])],
            "d75_p05_p95": [r2(built[75]["p05"]), r2(built[75]["p95"])],
            "story_circles_drawn": {"near": 1.5, "middle": 2.5, "far": 4.5},
            "open_nose_top45": [r2(min(lo)), r2(max(hi))],
            "farthest_any_home": r2(far), "lane_len": 12, "lane_width": 3,
            "bottle_height_0.17_m": {f"top_{a}": r2(v) for a, v in hmin.items()},
            "bottle_height_0.23_m": {f"top_{a}": r2(v) for a, v in hmax.items()},
            "order_nominal": [f"top_{a}" for a in sorted(ANGLES, key=lambda a: -built[a]["nominal"])],
        },
        "flight": {f"top_{a}": {"time_s": r2(built[a]["t"]), "apex_m": r2(built[a]["apex"]),
                                "forward_launch_speed_m_s": round(built[a]["vx0"], 1)} for a in ANGLES},
        "apex_top75_most_powerful_corner_leaning_6deg_m": r2(apex75_hi),
        "planned_model_for_comparison": {f"top_{a}": {"nominal": r2(v["nominal"]), "p05": r2(v["p05"]), "p95": r2(v["p95"])}
                                         for a, v in planned.items()},
        "cad": {
            "straw_out_mm": STRAW_L - SOCKET_DEPTH, "socket_depth_mm": SOCKET_DEPTH,
            "socket_d_mm": SOCKET_D, "straw_od_id_mm": [STRAW_OD, STRAW_ID], "former_d_mm": FORMER_D,
            "rocket_len_closed_open_mm": [rocket_len(), rocket_len(True)], "rocket_od_mm": round(rocket_od(), 2),
            "head_d_h_mm": [HEAD_D, HEAD_H], "cone_mm": [CONE_TIP_D, CONE_TOP_D, CONE_L],
            "taper_half_angle_deg": round(taper_half_angle(), 2),
            "lip_below_head_mm_pco1881": round(-wedge_z(NECK_LIP_ID), 2),
            "straw_tip_lane_mm_bottle_0.20": {f"top_{a}": [round(c, 1) for c in lane(straw_tip(a)).__iter__()] for a in ANGLES},
            "model_inputs_as_built": {f"top_{a}": {k: round(v, 4) for k, v in _p_as_built(mod, p0, a).items()
                                                   if k in ("tube_free_m", "head_m", "bottle_r_m")} for a in ANGLES},
        },
        "profile_launch": ["bottle on the launch line, arrow down the lane", "rocket slid on until it stops on the facet",
                           "'Lane clear?' 'Clear!'", "one quick two-hand squeeze", "hands off", "walk to the nose, marker"],
        "variants": [
            {"id": "l_tops", "what": "socket 7.20 instead of 7.05 (+0.15); letter L on the cone's tip",
             "files": ["top_10_L", "top_45_L", "top_75_L"], "help_row": "straw_fit",
             "route": "test fit right after printing, or help row 'Straw loose, or won't go into its top': tight -> stop, never force; a grown-up prints the L tops"},
            {"id": "tape_straw", "what": "one layer of tape round the straw's end (+0.10 on the diameter)",
             "files": [], "help_row": "straw_fit", "route": "help row 'Straw loose': a grown-up wraps one layer of tape round its end"},
            {"id": "tape_cone", "what": "one layer of tape round the cone (+0.10 on the diameter; moves the wedge line about 0.15 mm up)",
             "files": [], "help_row": "hiss", "route": "help row 'Air hisses at the top, or the top slips out': push in with a twist; still loose: a grown-up wraps one layer of tape round the cone"},
            {"id": "new_rocket_looser", "what": "a new rocket rolled a little looser on the same former (no printed variant)",
             "files": [], "help_row": "tight_roll", "route": "help row 'Rocket won't slide onto the straw'"},
        ],
        "science_truth_table": {
            "why_push": {"top_10": True, "top_45": True, "top_75": True, "open_nose": False,
                         "note": "with the nose closed the rocket's back end on the facet and the closed nose make the air push it; open, the air leaves through the front"},
            "why_10": {"top_10": f"flight {built[10]['t']:.2f} s, shortest of the three"},
            "why_75": {"top_75": f"flight {built[75]['t']:.2f} s (longest); forward launch speed {built[75]['vx0']:.1f} m/s against {built[10]['vx0']:.1f} (top 10)"},
            "why_45": {"top_45": f"farthest of the three: {built[45]['nominal']:.2f} m against {built[10]['nominal']:.2f} / {built[75]['nominal']:.2f} m"},
            "why_68": {"top_45": True},
            "same_squeeze": {"top_10": True, "top_45": True, "top_75": True, "open_nose": True},
        },
        "_note": "model estimate: experiments/DY-1/model.py with the CAD's straw-tip positions (socket entry E, 75 mm out, the "
                 "PCO 1881 bore setting the wedge line); same seed and spread as tools/expect.py. Distances from the launch line. "
                 "Not bench-tested.",
    }
    return o


def features():
    F = []
    zl = wedge_z(NECK_LIP_ID)
    for a in ANGLES:
        nm = f"top_{a}"
        u, P, E, T = _u(a), socket_P(a), socket_E(a), straw_tip(a)
        r3 = lambda v: [round(c, 2) for c in (v.__iter__() if isinstance(v, Vector) else v)]
        F += [
            {"part": nm, "feature": "cone_tip", "xyz": [0, 0, -CONE_L], "face": "bottom (bed face); goes into the bottle's mouth first", "d_mm": CONE_TIP_D},
            {"part": nm, "feature": "cone_top", "xyz": [0, 0, 0], "face": "where the cone meets the head", "d_mm": CONE_TOP_D},
            {"part": nm, "feature": "wedge_line_pco1881", "xyz": [0, 0, round(zl, 2)], "face": "the cone touches the bottle's lip here (21.74 mm bore); lip 18-23.5 mm: z from %.1f to %.1f" % (wedge_z(MOUTH_MIN), wedge_z(MOUTH_MAX))},
            {"part": nm, "feature": "air_hole", "xyz": [0, 0, -CONE_L], "face": "cone tip, centre", "d_mm": AIR_D},
            {"part": nm, "feature": "variant_letter", "xyz": [VAR_C[0], VAR_C[1], -CONE_L], "face": "cone tip face (reads from below)", "text": "M (L on the L tops)", "height_mm": VAR_H},
            {"part": nm, "feature": "head_top", "xyz": [0, 0, HEAD_H], "face": "top, flat", "d_mm": HEAD_D},
            {"part": nm, "feature": "number", "xyz": [NUM_C[0], NUM_C[1], HEAD_H], "face": "head top; reads upright from behind the bottle (letters' up = +x, the lane)", "text": str(a), "height_mm": NUM_H},
            {"part": nm, "feature": "arrow_tail", "xyz": [ARROW["x0"], ARROW["y"], HEAD_H], "face": "head top"},
            {"part": nm, "feature": "arrow_tip", "xyz": [ARROW["x_tip"], ARROW["y"], HEAD_H], "face": "head top; points +x, the way the straw points (down the lane)"},
            {"part": nm, "feature": "facet", "xyz": r3(E), "face": "flat, square to the straw; the rocket's back end stops on it", "normal": r3(u)},
            {"part": nm, "feature": "socket_entry", "xyz": r3(E), "face": "facet", "d_mm": SOCKET_D["M"], "d_mm_L": SOCKET_D["L"]},
            {"part": nm, "feature": "socket_bottom_straw_stop", "xyz": r3(P), "face": "inside"},
            {"part": nm, "feature": "straw_tip_posed", "xyz": r3(T), "face": "straw pushed in to the stop"},
            {"part": nm, "feature": "straw_direction", "xyz": r3(u), "face": f"unit vector, {a} deg above the ground, toward +x (down the lane)"},
        ]
    F += [
        {"part": "straw", "feature": "socket_end", "xyz": [0, 0, 0], "face": "bed face; pushed into the top until it stops", "d_mm": STRAW_OD},
        {"part": "straw", "feature": "tip", "xyz": [0, 0, STRAW_L], "face": "top in print, rounded; the rocket slides on here", "d_mm": STRAW_OD},
        {"part": "straw", "feature": "in_socket_mark_length", "xyz": [0, 0, SOCKET_DEPTH], "face": "15 mm from the socket end go into the top (no cut mark)"},
        {"part": "straw", "feature": "bore", "xyz": [0, 0, STRAW_L / 2], "face": "through", "d_mm": STRAW_ID},
        {"part": "former", "feature": "knob", "xyz": [0, 0, KNOB_H / 2], "face": "hold here; bed face at z = 0", "d_mm": KNOB_D},
        {"part": "former", "feature": "rod", "xyz": [0, 0, (KNOB_H + FORMER_L) / 2], "face": "the paper is rolled round it", "d_mm": FORMER_D},
        {"part": "former", "feature": "rod_tip", "xyz": [0, 0, FORMER_L], "face": "rounded"},
        {"part": "former", "feature": "strip_zone", "xyz": [0, 0, FORMER_L - STRIP[0] / 2], "face": f"the {STRIP[0]:.0f} x {STRIP[1]:.0f} mm strip, long side along the rod, from the rod's tip down", "len_mm": STRIP[0]},
    ]
    # lane frame: placements the script and the figures need (one named zero: the launch line)
    for a in ANGLES:
        T, E = lane(straw_tip(a)), lane(socket_E(a))
        F.append({"part": "assembly", "feature": f"top_{a}_on_bottle", "xyz": [round(c, 1) for c in T.__iter__()],
                  "face": f"lane frame, straw tip (bottle 200 mm to the lip, PCO 1881 mouth); the top goes on with its arrow pointing "
                          f"down the lane (+x), away from the launcher; the straw points {a} deg above the ground, toward +x",
                  "socket_entry": [round(c, 1) for c in E.__iter__()], "straw_direction": [round(c, 3) for c in _u(a).__iter__()]})
    F += [
        {"part": "assembly", "feature": "launch_line", "xyz": [0, 0, 0], "face": "THE ZERO: tape across the ground (along y); +x is down the lane; "
                                                                               "every distance is measured from here to the rocket's nose", "len_m": 3.0},
        {"part": "assembly", "feature": "bottle_front", "xyz": [0, 0, 100], "face": "the bottle's front touches the launch line"},
        {"part": "assembly", "feature": "bottle_axis", "xyz": [-BOTTLE_R, 0, 0], "face": "bottle stands upright behind the line"},
        {"part": "assembly", "feature": "mouth_lip", "xyz": [-BOTTLE_R, 0, BOTTLE_H[1]], "face": f"bottle lip, 170-230 mm up; the head's underside is {-wedge_z(NECK_LIP_ID):.1f} mm above it"},
        {"part": "assembly", "feature": "launcher_face_zone", "xyz": [-BOTTLE_R - HEAD_D / 2 - 250, 0, BOTTLE_H[1] + 100],
         "face": f"WHERE THE FACE STAYS: behind the top (x < {-BOTTLE_R - HEAD_D / 2:.0f} mm, the back of the head) and never above it; "
                 "the launcher kneels behind the bottle, both hands on the bottle, and never looks down a straw. Every straw points "
                 "+x (forward and up), so the rocket's whole path stays at x > 0, in front of the launch line, for any backward lean "
                 "below 80 / 45 / 15 deg (tops 10 / 45 / 75); a top that pops out rises along the bottle's axis (straight up), so the face is never above it",
         "x_max_mm": round(-BOTTLE_R - HEAD_D / 2, 1)},
        {"part": "assembly", "feature": "lane", "xyz": [6000, 0, 0], "face": "empty lane 12 m long, 3 m wide, nobody in it; along +x from the launch line", "len_m": 12, "width_m": 3},
        {"part": "assembly", "feature": "marker_at_nose", "xyz": [4530, 0, 0], "face": "a marker's front edge at the rocket's nose (example: top 45 nominal 4.5 m)"},
        {"part": "assembly", "feature": "hold_bottle_neck_when_loading", "xyz": [-BOTTLE_R, 0, BOTTLE_H[1] - 15],
         "face": "one hand holds the bottle's neck (not squeezing) while the other slides the rocket on: the empty bottle with a top tips over with a push of about 0.03 N"},
    ]
    return F


PARTS = {f"top_{a}": (lambda a=a: top_print(a, "M")) for a in ANGLES}
PARTS.update({"straw": straw, "former": former})
PARTS.update({f"top_{a}_L": (lambda a=a: top_print(a, "L")) for a in ANGLES})

if __name__ == "__main__":
    chk = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    out = os.path.join(HERE, "out")
    if "--no-export" not in sys.argv:
        for nm, fn in PARTS.items():
            p = fn()
            export_part(p, out, nm)
            bb = p.bounding_box()
            print(f"{nm}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} (zmin {bb.min.Z:.2f})  vol {p.volume / 1000:.2f} cm3")
    o = oracle()
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    print("oracle:", {k: v for k, v in o.items() if not isinstance(v, (dict, list))})
