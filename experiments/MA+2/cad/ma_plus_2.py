#!/usr/bin/env python3
"""MA+2 The Two-Arm Drawing Machine: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Two cranks and two linked arms are a generic mechanism; no outside geometry
and no outside number was used. Board, gears and axle pins are those of MC-1, imported from experiments/MC-1/cad/mc_1.py, unchanged.
Run:  .venv/bin/python experiments/MA+2/cad/ma_plus_2.py

Four new parts, one of each, printed as they stand here, no supports:
  stand      pen stand: stands on the paper on its own foot; a V for the marker, a groove for the rubber band, a key for the long arm
  long_arm   flat bar: hole for the handle, holes 1 and 2 for the short arm's peg, oblong hole for the key of the stand
  short_arm  flat bar with two pegs, printed pegs up, used pegs down: long foot with a thin peg (small gear), thick peg (hole 1 or 2)
  handle     printed lying: thin peg (big gear), collar that carries the long arm, grip
Fit variant, printed only if the handle lifts out of the big gear by itself: handle_L, its thin peg one step (0.15 mm) thicker.

The sizes that set the drawing live in ../model.py. World (use) frame, for figures: MC-1's board frame (x right, y away from the reader,
middle of the board 0), z up, table and paper z = 0. machine(P, hole, turns) gives the posed parts after `turns` of the big gear.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Circle, Cone, Cylinder, Polygon, Pos, Rectangle, RectangleRounded, Rot, SlotOverall, Vector, chamfer,
                       extrude, fillet)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "MC-1", "cad"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import mc_1 as G  # noqa: E402
import model as M  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
BOT = (Align.CENTER, Align.CENTER, Align.MIN)
MACHINE_VAR = 0.15                 # +/-0.15 mm machine variation every fit is checked at
EF = 0.4                           # 45 degree bevel on bed edges and openings: a first-layer lip never narrows a fit

# ---------------- heights in use (mm above the paper) ----------------
WHEEL_TOP = G.FOOT_H + G.BOARD_T + G.GEAR_T        # 28
PIN_TOP = WHEEL_TOP + G.GEAR_WASHER + G.PIN_HEAD_T # 31.6: highest point of an axle pin
COLLAR_H = 5.0
ARM_Z = WHEEL_TOP + COLLAR_H                       # 33: underside of the long arm
ARM_T = 4.0
ARMS_GAP = 0.2                                     # short arm above the long arm
SHORT_Z = ARM_Z + ARM_T + ARMS_GAP                 # 37.2: underside of the short arm
# ---------------- pegs and holes ----------------
PEG_D = G.CRANK_PEG                                # 6.0 in MC-1's 6.3 crank hole: MC-1's slip fit
PEG_L = G.CRANK_PEG_L                              # 4.0: ends 2 mm above the board
PEG_FILLET = G.CRANK_PEG_FILLET
PEG_D_L = G.CRANK_PEG_TIGHT                        # 6.15: handle_L, MC-1's tighter slip fit
SEAT = G.crank_seat()                              # the peg's root fillet rides on the edge of the crank hole
JOINT_D = 8.0                                      # thick peg of the short arm
JOINT_L = SHORT_Z - ARM_Z + 0.8                    # through the long arm and 0.8 mm out; stays above the axle pins
GRIP_D = 8.0
BORE = GRIP_D + M.BORE_FREE                        # 8.45: free turning fit on the grip and on the thick peg
# ---------------- arms ----------------
ARM_W, ARM_TAIL = 16.0, 9.0
KEY_W, KEY_X, KEY_UP = 6.0, -21.0, 6.0             # key of the stand: width, middle (from the pen), height above the arm
ARM_END = -11.6                                    # end of the long arm, from the pen
SHORT_W, FOOT_D = 14.0, 13.0
MARK_H, MARK_DEEP, MARK_OFF = 6.0, 0.8, 9.6
# ---------------- handle ----------------
FLAT = G.PIN_FLAT                                  # 2.6: lies on this flat when printed
COLLAR_D, GRIP_L = 14.0, 30.0                      # grip from the collar up
RELIEF_T, RELIEF_W = 1.2, 1.1                      # ring sunk in the collar's face round the thin peg: holds the root fillet, so the
                                                   # collar still sits flat on the gear and the long arm stays at 33 mm; its outer
                                                   # wall opens at 45 degrees, so it prints without support
# ---------------- pen stand ----------------
APEX_X = -M.MARKER_NOM / math.sqrt(2)              # bottom of the 90 degree V; the nominal marker's middle is at x = 0
V_DEEP = 6.0
COL_BACK = 4.8                                     # column behind the bottom of the V
COL_Y, COL_H = 9.0, 62.0
BASE_H, RAIL_W = 5.0, 5.0                          # foot: two rails beside the tip ...
RAIL_CUT, RAIL_CUT_H = 1.0, 1.25                   # ... bevelled (39 degrees from upright), so that little of them touches the ink
BAND_Z, BAND_H, BAND_DEEP = 46.0, 9.0, 1.2         # groove for the rubber band, sloped at its ends
MARKER_D = (8.0, 14.0)


def ground(p, amount=EF):
    return chamfer(p.faces().sort_by(Axis.Z)[0].edges(), amount)


def hole(x, d=BORE):
    c = Cylinder(d / 2, ARM_T, align=BOT)
    return Pos(x, 0, 0) * (c + extrude(Circle(d / 2 + EF), amount=EF, taper=45))


def long_arm():
    x0, x1 = -ARM_TAIL, M.PEN + ARM_END
    p = extrude(Pos((x0 + x1) / 2, 0) * RectangleRounded(x1 - x0, ARM_W, 5.0), amount=ARM_T)
    p = chamfer(ground(p).faces().sort_by(Axis.Z)[-1].edges(), EF)
    for x in (0.0, M.HOLE["1"], M.HOLE["2"]):
        p -= hole(x)
    k = Pos(M.PEN + KEY_X, 0)
    p -= extrude(k * SlotOverall(M.KEY_L + M.KEY_FREE, KEY_W + M.KEY_FREE), amount=ARM_T)
    p -= extrude(k * SlotOverall(M.KEY_L + M.KEY_FREE + 2 * EF, KEY_W + M.KEY_FREE + 2 * EF), amount=EF, taper=45)
    for n, s in (("1", -1), ("2", 1)):
        p -= Pos(M.HOLE[n] + s * MARK_OFF, 0, ARM_T - MARK_DEEP) * extrude(stroke_text(n, height=MARK_H), amount=MARK_DEEP + 1)
    return p


def short_arm():
    """print pose: plain top face on the bed, pegs up; thin peg at x = 0, thick peg at x = SHORT"""
    x0, x1 = -FOOT_D / 2 - 0.5, M.SHORT + SHORT_W / 2
    p = extrude(Pos((x0 + x1) / 2, 0) * RectangleRounded(x1 - x0, SHORT_W, 5.0), amount=ARM_T)
    p = chamfer(ground(p).faces().sort_by(Axis.Z)[-1].edges(), EF)
    foot_h = SHORT_Z - WHEEL_TOP - SEAT
    foot = Pos(0, 0, ARM_T) * Cylinder(FOOT_D / 2, foot_h, align=BOT)
    foot += Pos(0, 0, ARM_T + foot_h) * Cylinder(PEG_D / 2, PEG_L, align=BOT)
    root = [e for e in foot.edges() if abs(e.center().Z - ARM_T - foot_h) < 1e-6 and abs(e.length - math.pi * PEG_D) < 1e-3]
    foot = fillet(root, PEG_FILLET)
    foot = chamfer(foot.edges().sort_by(Axis.Z)[-1:], EF)
    j = Pos(M.SHORT, 0, ARM_T) * Cylinder(JOINT_D / 2, JOINT_L, align=BOT)
    j = chamfer(j.edges().sort_by(Axis.Z)[-1:], 0.6)
    return p + foot + j


def handle(peg_d=PEG_D):
    """print pose: lying on its flat along x; thin peg at x < 0, collar from x = 0 to COLLAR_H. peg_d = PEG_D, or PEG_D_L for handle_L"""
    y = lambda x, r, h: Pos(x, 0, 0) * Rot(0, 90, 0) * Cylinder(r, h, align=BOT)
    bed = lambda q: q - Pos(0, 0, -FLAT - 10) * Box(200, 40, 20)
    # collar: its two bed edges are bevelled, so a first-layer lip never stands between it and the gear or the long arm
    collar = bed(y(0, COLLAR_D / 2, COLLAR_H))
    low = [e for e in collar.edges() if abs(e.center().Z + FLAT) < 1e-6 and min(abs(e.center().X), abs(e.center().X - COLLAR_H)) < 1e-6]
    assert len(low) == 2, "bed edges of the collar's two faces"
    collar = chamfer(low, EF) - Rot(0, 90, 0) * Cone(peg_d / 2 + RELIEF_W + RELIEF_T, peg_d / 2 + RELIEF_W, RELIEF_T, align=BOT)
    # thin peg with its root fillet, down in the ring
    root = y(-PEG_L, peg_d / 2, PEG_L + RELIEF_T) + y(RELIEF_T, peg_d / 2 + RELIEF_W, 1)
    edge = [e for e in root.edges() if abs(e.center().X - RELIEF_T) < 1e-6 and abs(e.length - math.pi * peg_d) < 1e-3]
    assert len(edge) == 1, "peg root edge"
    peg = fillet(edge, PEG_FILLET)
    peg = chamfer(peg.edges().sort_by(Axis.X)[:1], EF)
    grip = fillet(y(RELIEF_T, GRIP_D / 2, COLLAR_H + GRIP_L - RELIEF_T).edges().sort_by(Axis.X)[-1:], 1.5)
    p = collar + bed(peg) + bed(grip)
    if peg_d == PEG_D_L:                               # size letter on the flat side of the grip, mirrored on the bed, reads from outside
        p -= Pos(COLLAR_H + GRIP_L / 2, 0, -FLAT + G.SIZE_MARK_D) * Rot(180, 0, 0) * extrude(stroke_text("L", height=G.SIZE_MARK_H), amount=G.SIZE_MARK_D + 0.01)
    return Pos(0, 0, FLAT) * p


def stand():
    """as printed and as used; the marker's middle is at x = y = 0, the board lies towards -x"""
    back, front, w = APEX_X - COL_BACK, APEX_X + V_DEEP, M.FOOT_Y
    slab = Pos((-M.FOOT_IN + back) / 2, 0) * Rectangle(M.FOOT_IN + back, 2 * w)
    foot = extrude(slab, amount=BASE_H)
    for s in (-1, 1):
        foot += extrude(Pos((M.FOOT_OUT - M.FOOT_IN) / 2, s * (w - RAIL_W / 2)) * Rectangle(M.FOOT_OUT + M.FOOT_IN, RAIL_W), amount=BASE_H)
    foot = fillet(foot.edges().filter_by(Axis.Z), 1.5)
    bed = foot.faces().sort_by(Axis.Z)[0]
    foot = chamfer(bed.edges(), RAIL_CUT, RAIL_CUT_H, reference=bed)
    shelf = Pos((-M.FOOT_IN + 1.5 + back) / 2, 0, 1) * Box(M.FOOT_IN - 1.5 + back, 2 * COL_Y, ARM_Z - 1, align=BOT)
    v = Polygon((back, -COL_Y), (front, -COL_Y), (front, -V_DEEP), (APEX_X, 0), (front, V_DEEP), (front, COL_Y), (back, COL_Y), align=None)
    col = extrude(v, amount=COL_H)
    col = chamfer(col.edges().filter_by(Axis.Z).group_by(Axis.X)[0], 1.5)
    col = ground(col)
    big = Pos((back + front) / 2, 0, BAND_Z) * Box(60, 60, BAND_H, align=BOT)
    i = BAND_DEEP
    core = Polygon((back + i, -COL_Y + i), (front + 9, -COL_Y + i), (front + 9, COL_Y - i), (back + i, COL_Y - i), align=None)
    keep = extrude(core, amount=BAND_H)
    groove = big - Pos(0, 0, BAND_Z) * keep
    # 45 degree slope at the top end of the groove: nothing hangs over
    for k in range(6):
        t = BAND_DEEP * (k + 1) / 6
        o = Polygon((back + i - t, -COL_Y + i - t), (front + 9, -COL_Y + i - t), (front + 9, COL_Y - i + t), (back + i - t, COL_Y - i + t), align=None)
        groove -= Pos(0, 0, BAND_Z + BAND_H - BAND_DEEP + BAND_DEEP * k / 6) * extrude(o, amount=BAND_DEEP)
    col -= groove
    key = extrude(Pos(KEY_X, 0) * SlotOverall(M.KEY_L, KEY_W), amount=ARM_Z + ARM_T + KEY_UP)
    key = chamfer(key.edges().group_by(Axis.Z)[-1], 1.0)
    return foot + shelf + col + key


# ================================================================ use poses
def cos_sin(a):
    return math.cos(math.radians(a)), math.sin(math.radians(a))


def core_parts():
    """MC-1's own parts, in their local frames"""
    return {"board": G.board(), "gear45": G.gear(45, crank_r=30), "gear30": G.gear(30, crank_r=20), "pin": G.pin("M")}


def machine(P, C, k="1", turns=0.0, teeth=0, arms=True):
    """{name: posed part} after `turns` of the big gear; P = new parts, C = core_parts()"""
    p = EX.nominal_params(M)
    pen, q1, q2, j = M.place(p, k, turns, teeth)
    a = 90.0 + 360.0 * turns
    b = M.MESH_SMALL + M.TOOTH * teeth - 360.0 * turns * 1.5
    z = G.FOOT_H + G.BOARD_T
    pin = lambda o: Pos(o[0], o[1], PIN_TOP) * Rot(0, 90, 0) * Pos(0, 0, -G.PIN_FLAT) * C["pin"]
    out = {"board": C["board"], "gear45": Pos(*M.AX, z) * Rot(0, 0, a) * C["gear45"], "gear30": Pos(*M.BX, z) * Rot(0, 0, b) * C["gear30"],
           "pin_big": pin(M.AX), "pin_small": pin(M.BX)}
    t1 = math.degrees(math.atan2(pen[1] - q1[1], pen[0] - q1[0]))
    t2 = math.degrees(math.atan2(j[1] - q2[1], j[0] - q2[0]))
    out["handle"] = Pos(q1[0], q1[1], WHEEL_TOP) * Rot(0, -90, 0) * Pos(0, 0, -FLAT) * P["handle"]
    if arms:
        out["stand"] = Pos(pen[0], pen[1], 0) * Rot(0, 0, t1) * P["stand"]
        out["long_arm"] = Pos(q1[0], q1[1], ARM_Z) * Rot(0, 0, t1) * P["long_arm"]
        out["short_arm"] = Pos(q2[0], q2[1], SHORT_Z + ARM_T) * Rot(0, 0, t2) * Rot(180, 0, 0) * P["short_arm"]
    return out


def vol(a, b):
    ba, bb = a.bounding_box(), b.bounding_box()
    if any(getattr(ba.min, c) > getattr(bb.max, c) or getattr(bb.min, c) > getattr(ba.max, c) for c in "XYZ"):
        return 0.0
    r = a & b
    if r is None:
        return 0.0
    return sum(q.volume for q in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P, C):
    out = {}
    S, L, H, A2 = P["stand"], P["long_arm"], P["handle"], P["short_arm"]
    # 0 the parts of MC-1 are what the model assumes
    assert max(abs(M.AX[0] - G.A[0]), abs(M.AX[1] - G.A[1]), abs(M.BX[0] - G.B[0]), abs(M.BX[1] - G.B[1])) < 1e-6
    assert abs(G.CD(45, 30) - 75) < 1e-9 and G.CRANK_HOLE == 6.3 and G.BOARD_W == M.BOARD_W and G.BOARD_D == M.BOARD_D
    assert abs(G.RA(45) - M.TIP_BIG) < 1e-6 and abs(G.RA(30) - M.TIP_SMALL) < 1e-6
    off = (G.phase(45, 30, G.A, G.B, 90.0) - M.MESH_SMALL) / M.TOOTH
    assert abs(off - round(off)) < 1e-6, "with the big arrow at 90 degrees a small gear at 86 degrees is in mesh"
    out["arrows at the start (big, small) deg"] = [90.0, M.MESH_SMALL]
    # 1 fits at nominal and at +/- the machine variation
    fits = {"thin pegs in MC-1's crank holes": (G.CRANK_HOLE, PEG_D, 0.10), "thin peg of handle_L": (G.CRANK_HOLE, PEG_D_L, -1e-9), "long arm on the handle": (BORE, GRIP_D, 0.25),
            "thick peg in hole 1 or 2": (BORE, JOINT_D, 0.25), "long arm on the key of the pen stand": (KEY_W + M.KEY_FREE, KEY_W, 0.2)}
    for n, (o, part, least) in fits.items():
        assert o - part - MACHINE_VAR >= least, n
        out[f"play, {n} (tight, nominal, loose) mm"] = [round(o - part + v, 2) for v in (-MACHINE_VAR, 0, MACHINE_VAR)]
    # 2 on the solids
    assert all(len(q.solids()) == 1 for q in P.values()), {k: len(q.solids()) for k, q in P.items()}
    for x in (0.0, M.HOLE["1"], M.HOLE["2"], M.PEN + KEY_X):
        assert not L.is_inside(Vector(x, 0, ARM_T / 2)), "arm hole open"
    assert L.is_inside(Vector((M.HOLE["1"] + M.HOLE["2"]) / 2, 0, 2)) and M.HOLE["2"] - M.HOLE["1"] - BORE >= 1.6
    out["long arm: wall beside a hole, beside the key hole's end mm"] = [round((ARM_W - BORE) / 2, 2), round(ARM_END - KEY_X - (M.KEY_L + M.KEY_FREE) / 2, 2)]
    assert min(out["long arm: wall beside a hole, beside the key hole's end mm"]) >= 1.6
    for z in (6, 30, 50, COL_H - 0.5):
        assert not S.is_inside(Vector(0, 0, z)), "place for the marker is open"
        assert S.is_inside(Vector(APEX_X - 1.6, 0, z)), "wall behind the V"
    for q in P.values():
        s = q.bounding_box().size
        assert 30 <= max(s.X, s.Y, s.Z) <= 170
    # 2b the handle's thin peg: size, root fillet down in its ring, collar flat on the gear; both sizes
    for q, d in ((H, PEG_D), (P["handle_L"], PEG_D_L)):
        at = lambda x, r: q.is_inside(Vector(x, r, FLAT))
        assert at(-2, d / 2 - 0.05) and not at(-2, d / 2 + 0.05), "thin peg diameter"
        assert not at(0.1, d / 2 + 0.15) and at(RELIEF_T - 0.05, d / 2 + 0.4) and at(RELIEF_T + 0.1, d / 2 + RELIEF_W), "root fillet in its ring"
        assert at(0.05, d / 2 + RELIEF_W + RELIEF_T + 0.1) and at(0.05, COLLAR_D / 2 - 0.2), "the collar's face is flat round the ring"
        assert not q.is_inside(Vector(0.1, 5.5, 0.1)) and not q.is_inside(Vector(COLLAR_H - 0.1, 5.5, 0.1)), "bevelled bed edges"
    assert abs(PEG_D_L - PEG_D - 0.15) < 1e-9
    out["handle: collar's ring that sits on the gear, width mm"] = round(COLLAR_D / 2 - PEG_D / 2 - RELIEF_W - RELIEF_T, 2)
    # 3 markers of 8 to 14 mm: held on both faces of the V, clear of the foot
    for d in MARKER_D:
        c = APEX_X + d / math.sqrt(2)
        touch = d / 2 / math.sqrt(2)
        assert touch < V_DEEP - 0.3, "touches the flat faces of the V, not its edges"
        assert M.FOOT_Y - RAIL_W - d / 2 > 5 and M.FOOT_OUT > c, "stands inside its foot"
        cyl = Pos(c, 0, 0.5) * Cylinder(d / 2, 140, align=BOT)
        assert vol(cyl, S) < 1.0, vol(cyl, S)
        out[f"marker {d:.0f} mm: its middle, from the nominal place mm"] = round(c, 1)
    # 4 posed through both turns, both holes, small gear one tooth either side
    worst, least = 0.0, 99.0
    core = ("board", "gear45", "gear30", "pin_big", "pin_small")
    for k in M.HOLE:
        for i in range(0, 48):
            b = machine(P, C, k, i / 24)
            for n in ("stand", "long_arm", "short_arm", "handle"):
                assert b[n].bounding_box().min.Z > -0.01
                for m in core + ("stand", "long_arm", "short_arm", "handle"):
                    if m == n or (m not in core and m < n):
                        continue
                    v = vol(b[n], b[m])
                    if v > worst:
                        worst = v
                        out["largest overlap: where"] = [k, round(i / 24, 2), n, m]
        p = EX.nominal_params(M)
        for t in (-1, 0, 1):
            g, (lo, hi) = M.stand_gap(p, k, t), M.joint_angles(p, k, t)
            assert g > 3 and lo > 24 and hi < 150, (k, t, g, lo, hi)
            if t == 0:
                out[f"hole {k}: angle between the arms (least, most) deg"] = [round(lo), round(hi)]
                out[f"hole {k}: pen stand to board or gear, least mm"] = round(g, 1)
        pts = M.path(p, k)
        g1 = min(_seg(q2, q1, pen) for pen, q1, q2, j in pts) - ARM_W / 2 - FOOT_D / 2
        g2 = min(_seg(q1, q2, j) for pen, q1, q2, j in pts) - SHORT_W / 2 - GRIP_D / 2
        out[f"hole {k}: gap long arm to the short arm's foot, short arm to the handle, least mm"] = [round(g1, 1), round(g2, 1)]
        assert g1 > 3 and g2 > 10, "room for a finger at the handle"
        xs, ys = [q[0][0] for q in pts], [q[0][1] for q in pts]
        out[f"hole {k}: drawing x from-to, y from-to mm"] = [round(v) for v in (min(xs), max(xs), min(ys), max(ys))]
        for sheet_w, sheet_h in ((297, 210), (279.4, 215.9)):
            mid, near = M.AX[0], G.BOARD_D / 2 - 4                    # middle on the big gear's start mark, long edge against the feet
            assert min(xs) > mid - sheet_w / 2 + 10 and max(xs) < mid + sheet_w / 2 - 10 and min(ys) > near + 8 and max(ys) < near + sheet_h - 10
        # the foot of the stand on the table and the sheet: clear of the tape at the sheet's corners and on the board
        import shapely.geometry as sg
        from shapely import affinity
        foot, low, corner = sg.box(-M.FOOT_IN, -M.FOOT_Y, M.FOOT_OUT, M.FOOT_Y), 99.0, 99.0
        for pen, q1, q2, j in pts:
            f = affinity.translate(affinity.rotate(foot, math.degrees(math.atan2(pen[1] - q1[1], pen[0] - q1[0])), origin=(0, 0)), *pen)
            low = min(low, f.bounds[1])
            for w in (297, 279.4):
                corner = min(corner, *(f.distance(sg.Point(M.AX[0] + sx * w / 2, G.BOARD_D / 2 - 4)) for sx in (-1, 1)))
        out[f"hole {k}: foot of the stand, nearest to the reader y, and to a near corner of the sheet mm"] = [round(low, 1), round(corner, 1)]
        assert low > 25 and corner > 10, (k, low, corner)      # tape across the corners of the sheet and on the board is never touched
    out["largest overlap of two parts mm3"] = round(worst, 3)
    assert worst < 1.0, (worst, out["largest overlap: where"])
    assert ARM_Z - PIN_TOP > 1.0 and SHORT_Z - JOINT_L - PIN_TOP > 0.3, "arms and thick peg pass over the axle pins"
    out["above the axle pins: long arm, thick peg mm"] = [round(ARM_Z - PIN_TOP, 1), round(SHORT_Z - JOINT_L - PIN_TOP, 1)]
    assert WHEEL_TOP - PEG_L > G.FOOT_H + G.BOARD_T + 1, "thin pegs never reach the board"
    # 5 the claims: teeth, turns, distances
    assert math.lcm(45, 30) == 90 and 90 // 45 == 2 and 90 // 30 == 3 and math.lcm(45, 36) == 180
    # 6 loads
    peg = lambda f, lever: round(f * lever / (math.pi * PEG_D ** 3 / 32), 1)
    out["thin peg of the short arm, 20 N sideways at the arm MPa"] = peg(20, SHORT_Z - WHEEL_TOP + ARM_T / 2)
    out["thin peg of the handle, 20 N at the top of the grip MPa"] = peg(20, COLLAR_H + GRIP_L)
    assert out["thin peg of the short arm, 20 N sideways at the arm MPa"] < 12
    assert out["thin peg of the handle, 20 N at the top of the grip MPa"] < 40, "printed lying: along the layers"
    # 7 the pen stand: friction at its foot cannot tip it (worst rub 0.5); sideways push at the top that tips it
    g = lambda q: q.volume / 1000 * 1.24
    w = [(0.55 * g(S), S.center().X), (8.0, 0.0), (0.5 * 0.9 * g(L) + 0.25 * g(A2), KEY_X)]       # stand, a light marker, its share of the arms
    cx = sum(a * b for a, b in w) / sum(a for a, _ in w)
    side, back = M.FOOT_Y - RAIL_CUT, M.FOOT_IN - RAIL_CUT + cx
    out["pen stand: rub 0.45 x arm height against foot (sideways, towards the board) mm"] = [round(0.45 * (ARM_Z + ARM_T / 2), 1), round(side, 1), round(back, 1)]
    assert min(side, back) > 0.45 * (ARM_Z + ARM_T / 2)
    out["solid grams"] = {k: round(g(q), 1) for k, q in P.items()}
    out["sideways push at the top of a 14 cm marker that tips the free pen stand N"] = round(9.81e-3 * (0.5 * g(S) + 10) * side / 140, 3)
    return out


def _seg(c, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((c[0] - a[0]) * dx + (c[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(c[0] - a[0] - t * dx, c[1] - a[1] - t * dy)


def features(P):
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    add("long_arm", "hole for the handle", (0, 0, ARM_T), "top")
    for n, s in (("1", -1), ("2", 1)):
        add("long_arm", f"hole {n}", (M.HOLE[n], 0, ARM_T), "top")
        add("long_arm", f"mark {n}", (M.HOLE[n] + s * MARK_OFF, 0, ARM_T), "top")
    add("long_arm", "oblong hole for the pen stand", (M.PEN + KEY_X, 0, ARM_T), "top")
    foot_h = SHORT_Z - WHEEL_TOP - SEAT
    add("short_arm", "long foot (small gear), print pose", (FOOT_D / 2, 0, ARM_T + foot_h / 2), "side")
    add("short_arm", "thin peg, print pose", (0, 0, ARM_T + foot_h + PEG_L), "top")
    add("short_arm", "thick peg, print pose", (M.SHORT, 0, ARM_T + JOINT_L), "top")
    add("handle", "thin peg, print pose", (-PEG_L, 0, FLAT), "end")
    add("handle", "ring round the thin peg, print pose", (RELIEF_T, 0, FLAT + PEG_D / 2 + RELIEF_W / 2), "end")
    add("handle", "collar, print pose", (COLLAR_H / 2, 0, FLAT + COLLAR_D / 2), "side")
    add("handle", "grip, print pose", (COLLAR_H + GRIP_L * 0.6, 0, FLAT + GRIP_D / 2), "side")
    add("stand", "key for the long arm", (KEY_X, 0, ARM_Z + ARM_T + KEY_UP), "top")
    add("stand", "shelf the long arm rests on", (KEY_X, COL_Y - 1.5, ARM_Z), "top")
    add("stand", "groove for the rubber band", (APEX_X - COL_BACK + BAND_DEEP, 0, BAND_Z + BAND_H / 2), "back")
    add("stand", "V for the marker", (APEX_X, 0, COL_H), "top")
    add("stand", "marker tip on the paper", (0, 0, 0), "paper")
    for s, n in ((1, "left"), (-1, "right")):
        add("stand", f"foot rail, {n}", (M.FOOT_OUT - 4, s * (M.FOOT_Y - RAIL_W / 2), BASE_H), "top")
    z = G.FOOT_H + G.BOARD_T
    p = EX.nominal_params(M)
    add("assembly", "start mark of the big gear (tip)", (*G.mark_tri("A")[0], z), "board top")
    for k in M.HOLE:
        for t in (0, 1, 2):
            pen, q1, q2, j = M.place(p, k, t)
            add("assembly", f"hole {k}, after {t} turns: pen", (*pen, 0), "paper")
            add("assembly", f"hole {k}, after {t} turns: handle", (*q1, ARM_Z), "axis")
            add("assembly", f"hole {k}, after {t} turns: small gear's crank hole", (*q2, WHEEL_TOP), "axis")
            add("assembly", f"hole {k}, after {t} turns: joint of the arms", (*j, SHORT_Z + ARM_T), "axis")
    near = G.BOARD_D / 2 - 4
    add("assembly", "paper: middle of its near long edge", (M.AX[0], near, 0), "paper")
    add("assembly", "eye: above the handle's side of the board, 40 cm over the table, looking at the pen", (M.AX[0], -150, 400), "world")
    return F


def oracle():
    p = EX.nominal_params(M)
    o = M.homes(p, 20261126, 1000)
    q = lambda k: [round(sorted(x[k] for x in o)[int(f * (len(o) - 1))]) for f in (.05, .5, .95)]
    s1, s2 = M.size(p, "1"), M.size(p, "2")
    cm = lambda v: round(v / 10)
    return {"turns_big": math.lcm(45, 30) // 45, "turns_small": math.lcm(45, 30) // 30, "teeth_met": math.lcm(45, 30), "turns_36": math.lcm(45, 36) // 45,
            "teeth_met_36": math.lcm(45, 36),
            "away_1_cm": cm(M.away(p, "1", 1)), "away_2_cm": cm(M.away(p, "2", 1)), "width_1_cm": cm(s1[0]), "height_1_cm": cm(s1[1]),
            "width_2_cm": cm(s2[0]), "height_2_cm": cm(s2[1]), "miss_mm (5th, middle, 95th)": {"hole 1": q("two1"), "hole 2": q("two2")},
            "after_one_turn_mm (5th, middle, 95th)": {"hole 1": q("one1"), "hole 2": q("one2")},
            "small_gear_after_1_big_turn": 1.5,
            "homes_percent": {k: round(100 * sum(1 for x in o if x[k]) / len(o), 1) for k in ("seen", "seen1", "marks")},
            "path_1_mm": [[round(v, 1) for v in r[0]] for r in M.path(p, "1", n=120)], "path_2_mm": [[round(v, 1) for v in r[0]] for r in M.path(p, "2", n=120)],
            "sequence": ["turn 0: pen on its dot, both arrows point away from you", "turn 1: big arrow on its mark, small arrow points back to you, pen far from its dot",
                         "turn 2: both arrows as at the start, pen on its dot"],
            "eye_position": "sitting at the board, looking down at the pen tip through the open front of the foot (named point in features.json)",
            "_note": "model estimates (experiments/MA+2/model.py), not bench-tested. path_*: the drawn line in the assembly frame, 121 points over two turns"}


NAMES = {"stand": "pen stand", "long_arm": "long arm", "short_arm": "short arm", "handle": "handle", "handle_L": "handle L"}
MARKS = {"stand": ["no letters or numbers"], "long_arm": ["1 and 2 beside the two holes for the short arm"], "short_arm": ["no letters or numbers"], "handle": ["no letters or numbers"], "handle_L": ["L on the flat side of the grip"]}
FACE = {"stand": "its foot, as it stands in use", "long_arm": "its plain side, numbers up", "short_arm": "its plain side, pegs up", "handle": "lying on its flat side", "handle_L": "lying on its flat side"}
WALLS = {"stand": round(COL_BACK - BAND_DEEP, 2), "long_arm": round((ARM_W - BORE) / 2, 2), "short_arm": ARM_T, "handle": PEG_D - 0.4, "handle_L": PEG_D - 0.4}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, q in P.items():
        s = q.bounding_box().size
        pj.append({"id": k, "name": NAMES[k], "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": "moving", "load_path": True, "small": False, "marks": MARKS[k], "print_face": FACE[k]})
        if k == "handle_L":
            pj[-1].update(qty=0, role="optional reprint, only if the handle lifts out of the big gear by itself", variant=True)
    dump(pj, "parts.json"); dump(features(P), "features.json"); dump(oracle(), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"stand": ["pen stand (foot, key for the long arm, V for the marker)", "1", "standing on its foot"],
          "long_arm": ["long arm (holes 1 and 2)", "1", "flat, numbers up"],
          "short_arm": ["short arm (two pegs)", "1", "flat, pegs up"],
          "handle": ["handle (turns the big gear, carries the long arm)", "1", "lying on its flat side"],
          "handle_L": ["handle L (thin peg 6.15 mm; only if the handle lifts out by itself)", "0 (variant)", "lying on its flat side"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"stand": stand(), "long_arm": long_arm(), "short_arm": short_arm(), "handle": handle(), "handle_L": handle(PEG_D_L)}
    checks = assembly_checks(parts, core_parts())
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
