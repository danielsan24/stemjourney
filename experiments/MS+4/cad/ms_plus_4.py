#!/usr/bin/env python3
"""MS+4 The Clicking Measuring Wheel: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry. The pin follows the pattern of the MC-1 pin
(experiments/MC-1/cad/mc_1.py, pin()): D-flat, split tail, click bulge; its sizes are this card's own.
Run:  .venv/bin/python experiments/MS+4/cad/ms_plus_4.py

Three parts, all printed flat, no supports:
  wheel  a closed disc (no spokes, no holes for a finger) with a 500 mm edge, an arrow, numbers 1 to 9 and a ring ramp with one step.
  fork   two arms, a leaf spring with a nub, and a spigot round which the grown-up rolls the card handle. One piece.
  pin    the axle; its split tail clicks in behind the arm.

Wheel frame (print): z up, flat face on the bed, axle on z. Angles count anticlockwise, seen from above. The arrow is at -90 degrees.
Fork frame (print): X along the axle, Y from the axle to the handle, Z up; the axle is at Y = 0, Z = Z_AX. X = 0 is the wheel's flat face.
World (use) frame, for figures (seen from the walker's right): x forward, y away from the reader, z up, 0 = floor; the axle is at x = 0.
wheel_in_use(turn), fork_in_use(lean, rolled), pin_in_use(lean) give the posed parts.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Circle, Cone, Cylinder, Location, Plane, Polygon, Pos, Rectangle, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import model as MODEL  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15       # +/-0.15 mm machine variation every fit is checked at

# ---------------- wheel (mm) ----------------
EDGE = 500.0             # edge length: one turn, one click
R = EDGE / (2 * math.pi)
TREAD_W, TREAD_T = 7.0, 2.0   # width along the axle, thickness
DISC_T = 1.2             # closed disc, 6 solid layers
HUB_R, HUB_H = 11.0, 14.0
RIB_W, RIB_Z, RIBS = 2.4, 4.0, 5
CAM_IN, CAM_OUT = 19.5, 27.5  # ring under the nub
CAM_BASE = 2.4           # low end of the ramp above the bed
LAYER = 0.2
STEPS = 21               # ramp: 21 layers of 0.2 mm = 4.2 mm
LIFT = STEPS * LAYER
BEVEL = 0.4              # first-layer chamfer
MARK_H = 0.8             # raised marks: easy to colour with a marker
NUM_H = 7.0
ARROW_AT = -90.0         # wheel frame
LEAN0 = 80.0             # click and arrow agree at this steep lean; flatter: the click comes a little before the arrow points down
LEAN = 55.0              # lean in the pictures and in use, about; 42 to 70 is normal

# ---------------- pin and bores ----------------
PIN_D = 8.0
WHEEL_FREE = 0.45        # free / rotating fit: wheel bore 8.45
ARM_FREE = 0.40          # free sliding fit: fork bores 8.40, so one pin size works at +/-0.15
BORE_WHEEL, BORE_ARM = PIN_D + WHEEL_FREE, PIN_D + ARM_FREE
PIN_FLAT = 2.6           # D-flat below the axis; the bulge is clipped to the same height
PIN_HEAD_D, PIN_HEAD_T = 14.0, 3.0
PIN_PLAY = 0.5           # free play of the pin along the axle
BULGE = 0.7              # bulge stands proud of the pin on each side
BULGE_BACK, BULGE_FLAT, BULGE_LEAD = 0.8, 1.0, 2.2
SPLIT_W, SPLIT_L = 1.6, 19.0  # split tail: closes under two fingers
PIN_TIP = 0.6

# ---------------- fork (mm) ----------------
H = 14.0                 # height on the bed
Z_AX = H / 2
ARM_T = 4.0
ARM_END = -9.0           # arms reach this far below the axle
CROWN_Y0, CROWN_T = 84.0, 10.0
PLAY_AX = 1.0            # wheel's play along the axle
FLAT_GAP = 3.5           # arm to the wheel's flat side; the pad at the axle fills it
PAD_Y = 8.0              # pads at the axle
LEAF_T = 1.9
LEAF_OVER_RIM = 3.5      # leaf to rim, unbent
PRE = 1.0                # bend at the low end of the ramp
LEAF_ROOM = 6.8          # leaf to arm, unbent
NUB_Y0, NUB_Y1 = 20.5, 25.5
NUB_R = (NUB_Y0 + NUB_Y1) / 2
NUB_RELIEF = 20.0        # deg: only the front edge of the nub touches the ramp
NUB_LAND = 0.8
SPIG_W, SPIG_L, SPIG_C, SPIG_CZ = 20.0, 45.0, 4.0, 4.4   # corner cut: across, upwards (under 45 degrees)
ROOF = 43.0              # deg from upright: roof of the bores
GUSSET = 3.0

X_LEAF = -(TREAD_W + LEAF_OVER_RIM)      # wheel side of the unbent leaf
X_NUB = -(CAM_BASE - PRE)                # tip of the unbent nub
X_ARM_L = X_LEAF - LEAF_T - LEAF_ROOM    # inner face of the leaf arm (the walker's right)
X_PAD_L = -(HUB_H + PLAY_AX)
X_ARM_R = FLAT_GAP
X0, X1 = X_ARM_L - ARM_T, X_ARM_R + ARM_T
SPAN = X1 - X0
X_MID = (X0 + X1) / 2
LEAF_L = CROWN_Y0 - NUB_R
PIN_LEN = PIN_HEAD_T + SPAN + PIN_PLAY + BULGE_BACK + BULGE_FLAT + BULGE_LEAD + PIN_TIP

# ---------------- the rest of the set-up (home-kit things, not printed) ----------------
CARD_L, CARD_OVER = 297.0, 100.0    # A4 card, rolled; the next sheet goes 10 cm over the last
CARD_WALL = 1.0                     # about 3 to 4 layers of card


def poly(*pts):
    """polygon with its face up, whatever the order of the points (extrude follows the face)"""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
    return Polygon(*(pts if a > 0 else pts[::-1]), align=None)


def pol(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def sector(r0, r1, a0, a1, n=72):
    k = max(2, int(abs(a1 - a0) / 360 * n * 2))
    a = [a0 + (a1 - a0) * i / k for i in range(k + 1)]
    return poly(*([pol(r1, x) for x in a] + [pol(r0, x) for x in reversed(a)]))


HANDLE_DIR = 180.0 - LEAN0          # direction of a handle at LEAN0 in the wheel frame when the arrow is down
FRONT_DIR = HANDLE_DIR - 90.0       # direction in which the fork's upper print face looks
RAMP_A0, RAMP_A1 = HANDLE_DIR + 32.0, HANDLE_DIR + 270.0


def ramp_layer(k):
    """layer k = 1..STEPS of the ramp: from its start angle on to the step, a straight face parallel to the nub's front edge"""
    a = RAMP_A0 + (RAMP_A1 - RAMP_A0) * (k - 1) / (STEPS - 1)
    s = sector(CAM_IN, CAM_OUT, a, HANDLE_DIR + 322)
    last = (Circle(CAM_OUT) - Circle(CAM_IN)) & (Rot(0, 0, FRONT_DIR) * Pos(H - Z_AX, 0) * Rectangle(60, 60, align=(Align.MIN, Align.MIN)))
    return s + last


def ramp_height(nub_angle):
    """height of the ramp over its low end, under the nub's front edge; nub_angle = wheel-frame angle of the handle direction"""
    # the front edge lies H - Z_AX in front of the axle plane
    a = (nub_angle - math.degrees(math.asin((H - Z_AX) / math.hypot(NUB_R, H - Z_AX))) - HANDLE_DIR) % 360
    st = 360 - math.degrees(math.asin((H - Z_AX) / math.hypot(NUB_R, H - Z_AX)))
    if a > st + 1e-6:
        return 0.0
    k = 1 + (a + HANDLE_DIR - RAMP_A0) / (RAMP_A1 - RAMP_A0) * (STEPS - 1)
    return LAYER * max(0, min(STEPS, math.floor(k + 1e-9)))


def wheel():
    p = extrude(Circle(R), amount=DISC_T)
    p += extrude(Circle(R) - Circle(R - TREAD_T), amount=TREAD_W)
    e = [x for x in p.edges() if x.geom_type.name == "CIRCLE" and abs(x.radius - R) < 0.01]
    p = chamfer(e, BEVEL)
    p += extrude(Circle(CAM_OUT + 1.0), amount=CAM_BASE)
    for k in range(1, STEPS + 1):
        p += Pos(0, 0, CAM_BASE + LAYER * (k - 1) - 0.01) * extrude(ramp_layer(k), amount=LAYER + 0.01)
    p += Cylinder(HUB_R, HUB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for i in range(RIBS):
        a = ARROW_AT + 18 + 72 * i
        p += Rot(0, 0, a) * Pos(CAM_OUT + 0.5, 0, 0) * Box(R - TREAD_T / 2 - CAM_OUT - 0.5, RIB_W, RIB_Z, align=(Align.MIN, Align.CENTER, Align.MIN))
    m = DISC_T - 0.01
    # raised marks: big start arrow, numbers 1 to 9 with their lines, an arrow for the way it turns
    p += Pos(0, 0, m) * extrude(poly(pol(R - TREAD_T + 0.3, ARROW_AT), pol(math.hypot(58, 8), ARROW_AT - math.degrees(math.atan(8 / 58))),
                                        pol(math.hypot(58, 8), ARROW_AT + math.degrees(math.atan(8 / 58)))), amount=MARK_H)
    p += Pos(0, 0, m) * extrude(Rot(0, 0, ARROW_AT) * Pos(50, 0) * Rectangle(17, 5), amount=MARK_H)
    for i in range(1, 10):
        a = ARROW_AT + 36 * i
        p += Pos(0, 0, m) * extrude(Rot(0, 0, a) * Pos(R - TREAD_T - 3, 0) * Rectangle(7, 1.6), amount=MARK_H)
        p += Rot(0, 0, a) * Pos(R - TREAD_T - 12, 0, m) * Rot(0, 0, 90) * extrude(stroke_text(str(i), height=NUM_H, stroke=1.2), amount=MARK_H)
    a0, a1, rr = 62.0, 18.0, 48.0           # clockwise: the way it turns, seen from this side
    p += Pos(0, 0, m) * extrude(sector(rr - 1.5, rr + 1.5, a1, a0), amount=MARK_H)
    tip = pol(rr, a1 - 9)
    p += Pos(0, 0, m) * extrude(poly(pol(rr - 5.5, a1 + 1), pol(rr + 5.5, a1 + 1), tip), amount=MARK_H)
    p -= Cylinder(BORE_WHEEL / 2, 3 * HUB_H)
    for z, s in ((0, 1), (HUB_H, -1)):
        p -= Pos(0, 0, z) * Rot(0 if s > 0 else 180, 0, 0) * Cone(BORE_WHEEL / 2 + BEVEL, BORE_WHEEL / 2, BEVEL, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


def _bore(x0, x1):
    """bore along X for flat printing: round, with a cut-off roof point (2 to 3 mm bridge)"""
    r = BORE_ARM / 2
    a = math.radians(ROOF)
    c, h, z = r * math.cos(a), r * math.sin(a), r + 0.3
    w = c - (z - h) * math.tan(a)
    roof = poly((-c, h), (c, h), (w, z), (-w, z))
    # Plane.YZ: sketch x -> Y, sketch y -> Z, normal +X
    return Pos(x0, 0, Z_AX) * extrude(Plane.YZ * (Circle(r) + roof), amount=x1 - x0)


def fork(bend=0.0):
    """bend: how far the nub is pushed towards the arm (0 = as printed)"""
    box = lambda xa, xb, ya, yb: Pos((xa + xb) / 2, (ya + yb) / 2) * Rectangle(xb - xa, yb - ya)
    yc = CROWN_Y0 + CROWN_T
    sk = box(X0, X_ARM_L, ARM_END, yc) + box(X_ARM_R, X1, ARM_END, yc) + box(X0, X1, CROWN_Y0, yc)
    sk = fillet([v for v in sk.vertices() if v.X < X0 + 0.01 or v.X > X1 - 0.01], 2.0)
    sk += box(X_ARM_L - 1, X_PAD_L, ARM_END, PAD_Y) + box(0, X_ARM_R + 1, ARM_END, PAD_Y)
    sk += poly((X_ARM_R, CROWN_Y0 + 0.1), (X_ARM_R - GUSSET, CROWN_Y0 + 0.1), (X_ARM_R, CROWN_Y0 - GUSSET))
    sk += poly((X_ARM_L, CROWN_Y0 + 0.1), (X_ARM_L + GUSSET, CROWN_Y0 + 0.1), (X_ARM_L, CROWN_Y0 - GUSSET))
    p = extrude(sk, amount=H)
    # leaf (straight between root and end in every state; the true bow differs by less than 0.4 mm)
    d = lambda y: -bend * (CROWN_Y0 - y) / LEAF_L
    rise = X_NUB - X_LEAF                       # nub, from the leaf to its tip; 45 degree flanks, so the rim lifts it
    y_end = NUB_Y0 - (rise - 2.0)
    leaf = poly((X_LEAF, CROWN_Y0 + 1), (X_LEAF - LEAF_T, CROWN_Y0 + 1), (X_LEAF - LEAF_T + d(y_end), y_end), (X_LEAF + d(y_end), y_end))
    foot = poly((X_LEAF - LEAF_T, CROWN_Y0 + 0.1), (X_LEAF - LEAF_T - 1.5, CROWN_Y0 + 0.1), (X_LEAF - LEAF_T, CROWN_Y0 - 1.5))
    foot += poly((X_LEAF, CROWN_Y0 + 0.1), (X_LEAF + 1.5, CROWN_Y0 + 0.1), (X_LEAF, CROWN_Y0 - 1.5))
    b = -bend
    nub = poly((X_LEAF - 0.5 + b, y_end), (X_LEAF + 2.0 + b, y_end), (X_NUB + b, NUB_Y0), (X_NUB + b, NUB_Y1),
                  (X_LEAF + b, NUB_Y1 + rise), (X_LEAF - 0.5 + b, NUB_Y1 + rise))
    n = extrude(nub, amount=H)
    t = math.tan(math.radians(NUB_RELIEF))      # relief: only the upper edge (front in use) reaches the ramp
    zl = H - NUB_LAND
    cut = poly((X_NUB + b, zl), (X_NUB + b + 5, zl), (X_NUB + b + 5, -1), (X_NUB + b - (zl + 1) * t, -1))
    n -= Pos(0, 60, 0) * extrude(Plane.XZ * cut, amount=120)
    p += extrude(leaf + foot, amount=H) + n
    # spigot for the card tube
    u, v = SPIG_W / 2, H / 2
    sp = poly((-u, -v + SPIG_CZ), (-u + SPIG_C, -v), (u - SPIG_C, -v), (u, -v + SPIG_CZ), (u, v - SPIG_CZ), (u - SPIG_C, v), (-u + SPIG_C, v), (-u, v - SPIG_CZ))
    p += Pos(X_MID, yc + SPIG_L, Z_AX) * extrude(Plane.XZ * sp, amount=SPIG_L + 1)
    e = [x for x in p.edges() if abs(x.center().Y - (yc + SPIG_L)) < 0.01 and x.center().Z > Z_AX - 0.01]
    p = chamfer(e, 1.0)
    p -= _bore(X0 - 1, X_PAD_L + 1) + _bore(-1, X1 + 1)
    return p


def pin():
    """lies along x: head at x = 0; prints on its flat"""
    r = PIN_D / 2
    al = (Align.CENTER, Align.CENTER, Align.MIN)
    ax = lambda x: Pos(x, 0, 0) * Rot(0, 90, 0)
    bx = PIN_HEAD_T + SPAN + PIN_PLAY
    p = ax(0) * Cylinder(PIN_HEAD_D / 2, PIN_HEAD_T, align=al) + ax(0) * Cylinder(r, PIN_LEN - PIN_TIP, align=al)
    p += ax(PIN_LEN - PIN_TIP) * Cone(r, r - PIN_TIP, PIN_TIP, align=al)
    rb = r + BULGE
    b = ax(bx) * Cone(r, rb, BULGE_BACK, align=al) + ax(bx + BULGE_BACK) * Cylinder(rb, BULGE_FLAT, align=al)
    b += ax(bx + BULGE_BACK + BULGE_FLAT) * Cone(rb, r, BULGE_LEAD, align=al)
    p += b - Pos(0, 0, PIN_FLAT) * Box(300, 50, 20, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p -= Pos(PIN_LEN / 2, 0, -PIN_FLAT) * Box(PIN_LEN + 20, 40, 20, align=(Align.CENTER, Align.CENTER, Align.MAX))
    p -= Pos(PIN_LEN - SPLIT_L, 0, 0) * Box(SPLIT_L + 5, SPLIT_W, 40, align=(Align.MIN, Align.CENTER, Align.CENTER))
    return Pos(0, 0, PIN_FLAT) * p


# ================================================================ poses
def _loc(o, x, z):
    return Plane(origin=o, x_dir=x, z_dir=z).location


def wheel_in_fork(rolled=0.0, p=None):
    """fork frame; rolled = turn since the step passed the nub (degrees, rolling forward)"""
    # wheel z -> -X; wheel direction HANDLE_DIR -> +Y
    a = math.radians(HANDLE_DIR)
    x_dir = (0, math.cos(a), math.sin(a))     # wheel x axis: cos on HANDLE_DIR (+Y), and sin on FRONT_DIR (+Z)
    return _loc((0, 0, Z_AX), x_dir, (-1, 0, 0)) * Rot(0, 0, -rolled) * (p or wheel())


def pin_in_fork(p=None):
    """head on the leaf arm (the walker's right)"""
    return Pos(X0 - PIN_HEAD_T, 0, Z_AX) * Rot(90, 0, 0) * Pos(0, 0, -PIN_FLAT) * (p or pin())


def _world(lean):
    t = math.radians(lean)
    o = [0 - Z_AX * math.sin(t), 0, R - Z_AX * math.cos(t)]    # the axle (0, 0, Z_AX) goes to (0, -, R)
    return _loc((o[0], -X_MID, o[2]), (0, 1, 0), (math.sin(t), 0, math.cos(t)))


def bend_at(rolled=0.0, lean=LEAN):
    """bend of the leaf when the wheel has rolled this far (degrees) since the arrow pointed down"""
    return PRE + ramp_height(HANDLE_DIR + LEAN0 - lean + rolled)


def fork_in_use(lean=LEAN, rolled=0.0, p=None):
    return _world(lean) * (p or fork(bend_at(rolled, lean)))


def pin_in_use(lean=LEAN, p=None):
    return _world(lean) * pin_in_fork(p)


def wheel_in_use(rolled=0.0, p=None):
    """world frame, axle at x = 0"""
    return _loc((0, -X_MID, R), (1, 0, 0), (0, -1, 0)) * Rot(0, 0, -rolled) * (p or wheel())


def handle_len(sheets):
    return sheets * CARD_L - (sheets - 1) * CARD_OVER


def handle_tube(sheets=2):
    """the rolled card, fork frame, drawn as a plain tube"""
    y0 = CROWN_Y0 + CROWN_T
    c = Pos(X_MID, y0, Z_AX) * Rot(-90, 0, 0)
    ro = math.hypot(SPIG_W / 2, H / 2 - SPIG_C) + CARD_WALL + 0.3
    n = handle_len(sheets)
    return c * (Cylinder(ro, n, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(ro - CARD_WALL, n, align=(Align.CENTER, Align.CENTER, Align.MIN)))


def handle_in_use(lean=LEAN, sheets=2):
    return _world(lean) * handle_tube(sheets)


def hand_height(lean, sheets):
    return R + (CROWN_Y0 + CROWN_T + handle_len(sheets)) * math.sin(math.radians(lean))


def nominal():
    return EX.nominal_params(MODEL)


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P):
    out, nom = {}, nominal()
    W, F, N = P["wheel"], P["fork"], P["pin"]
    for k, p in P.items():
        assert len(p.solids()) == 1, f"{k}: one solid, not {len(p.solids())}"
    # 0 the model uses these sizes
    for k, v in (("R", R), ("leaf_t", LEAF_T), ("leaf_b", H), ("leaf_l", LEAF_L), ("lift", LIFT), ("pre", PRE), ("r_cam", NUB_R), ("lean0", LEAN0)):
        assert abs(nom[k] - v) < 1e-6, f"model.py {k} = {nom[k]}, CAD {v}"
    # 1 fits, nominal and at the machine variation
    for b in (BORE_WHEEL, BORE_ARM):
        assert b - PIN_D - MACHINE_VAR >= 0.2, "pin slides freely in the worst print"
    out["pin_play_worst_mm"] = [round(BORE_ARM - PIN_D - MACHINE_VAR, 2), round(BORE_WHEEL - PIN_D + MACHINE_VAR, 2)]
    hold = [PIN_D / 2 + BULGE - BORE_ARM / 2 + s * MACHINE_VAR / 2 for s in (-1, 0, 1)]     # overlap of the bulge behind the arm, each side
    assert hold[0] >= 0.35, "bulge holds in the loosest print"
    tine, arm = PIN_D / 2 - SPLIT_W / 2, SPLIT_L - (BULGE_BACK + BULGE_FLAT + BULGE_LEAD + PIN_TIP)
    eps = [100 * 1.5 * tine * h / arm ** 2 for h in hold]
    out["pin_bulge_overlap_mm"], out["pin_tail_strain_pct"] = [round(h, 3) for h in hold], [round(e, 2) for e in eps]
    assert eps[2] <= 3.0 and 2 * hold[2] <= SPLIT_W, "tail closes far enough and does not break"
    # 2 on the solids
    assert abs(W.bounding_box().size.X - 2 * R) < 0.05 and abs(math.pi * W.bounding_box().size.X - EDGE) < 0.2, "edge length 500 mm"
    assert not W.is_inside((0, 0, HUB_H / 2)) and W.is_inside((BORE_WHEEL / 2 + 1, 0, HUB_H / 2)), "wheel bore"
    for x in (X0 + 1, X_PAD_L - 1, 1, X1 - 1):
        assert not F.is_inside((x, 0, Z_AX)) and F.is_inside((x, 0, Z_AX - BORE_ARM / 2 - 1)) and F.is_inside((x, 0, H - 0.5)), "fork bore"
    out["arm_wall_over_the_bore_mm"] = round(H - Z_AX - BORE_ARM / 2 - 0.3, 2)
    # 3 posed: all through the turn, with the leaf where the ramp puts it
    pn = pin_in_fork(N)
    assert vol(pn, F) < 1, "pin clear of the fork"
    worst, heights = 0, []
    for rolled in (0.5, 20, 60, 120, 180, 240, 300, 340, 356):
        hgt = ramp_height(HANDLE_DIR + rolled)
        heights.append(round(hgt, 1))
        w = wheel_in_fork(rolled, W)
        worst = max(worst, vol(w, fork(PRE + hgt + 0.05)))
        assert vol(w, pn) < 1, "pin clear of the wheel"
    out["ramp_height_at_0.5_20_60_120_180_240_300_340_356_deg"] = heights
    out["worst_overlap_wheel_fork_mm3"] = round(worst, 2)
    assert worst < 1, f"wheel and fork overlap {worst}"
    assert heights == sorted(heights) and heights[0] == 0 and abs(heights[-1] - LIFT) < 1e-6, "the ramp only rises, then one step"
    # the nub really rests on the ramp: 0.4 mm less bend must collide, at the low and at the high end
    for rolled in (20, 340):
        assert vol(wheel_in_fork(rolled, W), fork(PRE + ramp_height(HANDLE_DIR + rolled) - 0.4)) > 0.2, "nub touches the ramp"
    # the step passes the nub at rolled = 0
    before, after = vol(wheel_in_fork(-1.0, W), fork(PRE + 0.05)), vol(wheel_in_fork(0.5, W), fork(PRE + 0.05))
    assert before > 1 > after, "the drop is at rolled = 0"
    out["clicks_per_turn"] = 1
    # no false click after the start: with the arrow down (10 degrees off either way) the step has passed at every normal lean
    for lean in (42, 55, 70):
        assert LEAN0 - lean - 10 >= 0, "step has passed the nub at the start"
    assert vol(wheel_in_use(0, W), fork_in_use(LEAN)) < 1 and vol(wheel_in_use(120, W), fork_in_use(LEAN, 120)) < 1, "world poses agree"
    out["click_before_arrow_down_mm_at_lean_42_55_70"] = [round(EDGE * (LEAN0 - a) / 360) for a in (42, 55, 70)]
    # 4 clearances
    # the wheel tips on the pin and the pin tips in the fork: both add up, as printed and in the loosest print
    tilt = WHEEL_FREE / HUB_H                                   # the wheel on the pin alone
    both = WHEEL_FREE / HUB_H + ARM_FREE / SPAN
    loose = (WHEEL_FREE + MACHINE_VAR) / HUB_H + (ARM_FREE + MACHINE_VAR) / SPAN
    out["rim_wobble_mm"] = round(tilt * R, 1)
    out["rim_wobble_with_pin_tilt_nominal_loosest_mm"] = [round(both * R, 1), round(loose * R, 1)]
    out["rim_gap_to_plain_arm_mm"] = FLAT_GAP
    assert FLAT_GAP > tilt * R and LEAF_OVER_RIM > tilt * R, "rim clears arm and leaf"
    # tipped fully to one side the rim can touch the plain arm or the leaf: a light rub, stated in print_notes.md and in the card's help row
    out["rim_can_rub_lightly_when_tipped"] = [both * R > FLAT_GAP, loose * R > FLAT_GAP]
    assert LEAF_ROOM - PRE - LIFT > loose * NUB_R, "tipped or not, the leaf keeps its way up the ramp"
    out["leaf_to_arm_left_at_the_top_mm"] = round(LEAF_ROOM - PRE - LIFT, 1)
    assert LEAF_ROOM - PRE - LIFT > tilt * NUB_R + 0.5
    assert LEAF_ROOM >= TREAD_W + X_NUB + 0.8, "the rim can lift the nub when the wheel goes in"
    out["gap_rim_to_crown_mm"] = round(CROWN_Y0 - R, 1)
    # 5 leaf
    k_ = MODEL.stiffness(nom)
    out["leaf_force_low_high_N"] = [round(k_ * PRE, 2), round(MODEL.leaf_force(dict(nom, lost=0)), 2)]
    top = max(PRE + LIFT, TREAD_W + X_NUB)
    out["leaf_strain_pct_rolling_and_putting_in"] = [round(150 * LEAF_T * (PRE + LIFT) / LEAF_L ** 2, 2), round(150 * LEAF_T * top / LEAF_L ** 2, 2)]
    assert 1.5 * LEAF_T * top / LEAF_L ** 2 < 0.007, "leaf bends thousands of times"
    # pushed backwards the step stops against the nub: the leaf takes it across its 14 mm
    z_mod = LEAF_T * H ** 2 / 6
    f_break = 50.0 * z_mod / LEAF_L
    hands = f_break * NUB_R / R / 0.6          # load on the floor at which a floor with grip 0.6 can give that push
    out["backwards_push_down_that_could_break_the_leaf_N"] = round(hands)
    assert hands > 12, "pushed backwards it skids before the leaf breaks"
    # 6 fork and handle under a 10 N sideways push at the wheel or the hand end
    out["stress_10N_sideways_MPa"] = {"arm": round(10 * 84 / 2 / (H * ARM_T ** 2 / 6), 1), "spigot": round(5 * handle_len(3) / (H * SPIG_W ** 2 / 6 * 0.75), 1)}
    assert max(out["stress_10N_sideways_MPa"].values()) < 25
    out["handle_mm_2_3_sheets"] = [handle_len(2), handle_len(3)]
    out["hand_height_cm_2_3_sheets_at_45_55_65_deg"] = [[round(hand_height(a, s) / 10) for a in (45, 55, 65)] for s in (2, 3)]
    # 7 sizes and walls
    for k, p in P.items():
        s = sorted((p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
        assert s[2] >= 30 and s[2] <= 170, k
    assert min(ARM_T, LEAF_T, TREAD_T, RIB_W, out["arm_wall_over_the_bore_mm"]) >= 1.6 and DISC_T >= 1.2
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    t = DISC_T + MARK_H
    add("wheel", "start arrow, tip", (*pol(R - TREAD_T, ARROW_AT), t), "number side")
    add("wheel", "start arrow, middle", (*pol(58, ARROW_AT), t), "number side")
    for i in range(1, 10):
        add("wheel", f"number {i}", (*pol(R - TREAD_T - 12, ARROW_AT + 36 * i), t), "number side")
        add("wheel", f"line {i} at the edge", (*pol(R - TREAD_T, ARROW_AT + 36 * i), t), "number side")
    add("wheel", "turning arrow (the way it rolls)", (*pol(48, 40), t), "number side")
    add("wheel", "step of the ramp (top)", (*pol(math.hypot(NUB_R, 7), HANDLE_DIR - math.degrees(math.atan(7 / NUB_R))), CAM_BASE + LIFT), "number side")
    add("wheel", "low end of the ramp", (*pol(NUB_R, HANDLE_DIR + 10), CAM_BASE), "number side")
    add("wheel", "hole for the pin", (0, 0, HUB_H), "number side")
    add("wheel", "edge (where it rolls)", (*pol(R, ARROW_AT), TREAD_W / 2), "outer edge")
    add("fork", "hole in the leaf arm", (X0, 0, Z_AX), "outside of the leaf arm")
    add("fork", "hole in the plain arm", (X1, 0, Z_AX), "outside of the plain arm")
    add("fork", "nub of the leaf (tip)", (X_NUB, NUB_R, H), "towards the wheel")
    add("fork", "leaf, middle", (X_LEAF - LEAF_T, (CROWN_Y0 + NUB_R) / 2, H), "upper print face = front in use")
    add("fork", "spigot, end", (X_MID, CROWN_Y0 + CROWN_T + SPIG_L, Z_AX), "end")
    add("fork", "shoulder where the card tube stops", (X_MID, CROWN_Y0 + CROWN_T, H), "spigot side")
    add("pin", "head", (0, 0, PIN_FLAT), "outer face")
    add("pin", "split tail, end", (PIN_LEN, 0, PIN_FLAT), "end")
    add("pin", "bulge", (PIN_HEAD_T + SPAN + PIN_PLAY + BULGE_BACK, PIN_D / 2 + BULGE, PIN_FLAT), "side")
    A = "assembly"
    add(A, "axle (rolled = 0)", (0, 0, R), "world")
    add(A, "start line on the floor, under the arrow", (0, 0, 0), "world")
    for n in (1, 2):
        add(A, f"floor under the wheel after {n} click(s)", (EDGE * n, 0, 0), "world")
    for i in (1, 2, 3):
        add(A, f"end of wheel strip {i} on the floor", (2 * R * i, 0, 0), "world")
    for s in (2, 3):
        y = CROWN_Y0 + CROWN_T + handle_len(s)
        c, sn = math.cos(math.radians(LEAN)), math.sin(math.radians(LEAN))
        add(A, f"hand end of the handle, {s} sheets, lean 55 deg", (-y * c, 0, R + y * sn), "world")
    add(A, "eye of the walker's helper: 1 m to the right, looking at the wheel's number side", (0, -1000, 600), "world")
    return F


def oracle(res):
    out = MODEL.homes(nominal(), 20261126)
    q = lambda k, f: sorted(o[k] for o in out)[int(f * (len(out) - 1))]
    pct = lambda f: round(100 * sum(map(f, out)) / len(out), 1)
    return {"one_click_cm": round(EDGE / 10, 1), "wheel_height_cm": round(2 * R / 10, 1), "strip_mm": round(2 * R), "clicks_per_metre": round(1000 / EDGE, 2),
            "edge_div_height": round(EDGE / (2 * R), 2), "mark_step_cm": round(EDGE / 100, 1), "click_before_arrow_down_cm": round(EDGE * (LEAN0 - LEAN) / 3600, 1), "session_clicks": ["1 turn: start line to second tape", "2 clicks: about 1 metre"],
            "strips_in_one_click": {"whole": int(EDGE // (2 * R)), "rest_mm": round(EDGE - 3 * 2 * R)},
            "homes": {"rolls without skidding, %": pct(lambda o: o["rolls"]), "slap heard, %": pct(lambda o: o["hears"]),
                      "one turn, cm (5th, middle, 95th)": [round(q("d", f) / 10, 1) for f in (.05, .5, .95)],
                      "3 whole strips and a bit, %": pct(lambda o: 3 <= o["h"] < 4), "two runs within 1 click, %": pct(lambda o: abs(o["runs"][0] - o["runs"][1]) <= 1),
                      "two runs the same, %": pct(lambda o: o["runs"][0] == o["runs"][1])},
            "profile_one_turn": ["leaf rises slowly", "leaf drops: click", "a little later the arrow points at the floor"],
            "_note": "sizes from the CAD; homes from experiments/MS+4/model.py: model estimates, not bench-tested"}


MARKS = {"wheel": ["start arrow, raised 0.8 mm", "numbers 1 to 9 with lines, raised 0.8 mm, 7 mm tall: tenths of a turn, 5 cm each", "curved arrow: the way it rolls"],
         "fork": ["no numbers or letters"], "pin": ["no numbers or letters"]}
ROWS = {"wheel": ["wheel (closed disc, ring ramp with one step, arrow and numbers)", "1", "flat, numbers up"],
        "fork": ["fork (two arms, leaf spring, spigot for the card handle)", "1", "flat"],
        "pin": ["pin (axle with a split tail)", "1", "on its flat"]}
WALLS = {"wheel": DISC_T, "fork": LEAF_T, "pin": 3.2}
ROLE = {"wheel": "moving", "fork": "frame", "pin": "pin"}
FACE = {"wheel": "the smooth side", "fork": "the side that looks back in use", "pin": "the flat along its length"}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in P.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": k, "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": ROLE[k], "load_path": True, "small": False, "marks": MARKS[k], "print_face": FACE[k]})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


if __name__ == "__main__":
    parts = {"wheel": wheel(), "fork": fork(), "pin": pin()}
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    checks = assembly_checks(parts)
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
