#!/usr/bin/env python3
"""DY+4 The Windmill Lifter: a wheel that holds four card blades in three ways, with its own string drum, and a stand for the table edge (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry, no outside number.
A wooden skewer (bought, 3 to 4 mm, the range of experiments/AC-3/cad/ac_3.py SKEWER_D) lies still in the stand; the wheel turns on it.
Wheel frame = print frame: z up, z = 0 the front face on the bed (it looks at the child), the drum and the end ring stand up.
Stand frame = assembly frame: x out from the table towards the child, x = 0 the table edge, y across, z up from the table top.
Run: make cad EP=DY+4
"""
import importlib.util
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from build123d import (Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, Vector, extrude, fillet)  # noqa: E402
from cadlib import export_part  # noqa: E402

CMIN = (Align.CENTER, Align.CENTER, Align.MIN)
TOL = 0.15                       # machine-to-machine variation

# ---- bought / home items
SKEWER_D = (3.0, 3.5, 4.0)       # wooden skewer: thinnest, nominal, thickest (as in AC-3)
SKEWER_L = 120.0                 # cut by the grown-up, both ends blunt
SKEWER_L_TOL = 2.0               # a grown-up's ruler and scissors
CARD_T = (0.25, 0.40, 0.60)      # postcard to cereal box
BLADE_W, BLADE_FREE = 56.0, 110.0
STEM_W, STEM_L = 14.0, 12.0      # the tongue left when 21 x 12 mm is cut from two corners
STRING_FLAG, STRING_PASS = 400.0, 600.0   # drum to tape flag, drum to passenger
PASS_W, PASS_H = 60.0, 80.0

# ---- wheel
HUB_R = 28.0
PLATE_T = 1.4                    # front plate, also the floor of the flat slots
WALL = 1.2                       # slot walls (no load path: a card blade pushes with a few hundredths of a newton)
SLOT_W = STEM_W + 0.6            # width of a slot: free, card
SLOT_T = 1.4                     # height of a slot: entry gap for any card up to 0.6 mm
RIDGE = 0.7                      # ridge in the middle of one wall ...
CORNER = 0.6                     # ... and corner wedges at both ends of the other: the card is bent a little and held
RIDGE_W, CORNER_W = 3.0, 2.0
GRIP_GAP = SLOT_T - RIDGE - CORNER   # 0.1: what a flat card has left; thicker card bends and grips; thinner: tape on the tongue
ENTRY = 1.5                      # the last 1.5 mm at the rim has no ridge and no wedge: easy entry
SLOT_R0 = HUB_R - STEM_L         # inner end of the slots
RING_T = 1.6                     # ring wall behind the slots
TUBE_R = 4.0                     # drum and neck: the string winds on this
BORE_D = 4.4                     # hub hole over a 3 to 4 mm skewer: rotating +0.40 on the thickest
CAP_T = 2.6                      # closed front: the skewer's end can never come through
BORE_CH = 0.6                    # entry chamfer of the bore
FL_R = 8.5                       # the three rings (drum front, drum back, end ring)
FL_T = 1.2
RIB_T = 1.6
SPACER = 25.5                    # from the slots' top to the drum: keeps the string clear of the blades' back edges
DRUM_L = 16.0
FORK_T = 3.0                     # stand: fork wall
FORK_PLAY = 3.0                  # each side of the fork wall inside the wheel's groove: takes the skewer's length error

STEEP = 1.03                     # sloping undersides are a little steeper than 45 degrees
ROLL = 45.6                      # slanted slots; with SKEW both the long and the short undersides are 44.4 degrees from upright
SKEW = math.tan(math.radians(1.2))

Z_FLAT = PLATE_T + SLOT_T / 2
_half = (SLOT_W + SLOT_T) / 2 * math.sin(math.radians(45))
Z_SLANT = PLATE_T + SLOT_T + WALL + _half
Z_EDGE = PLATE_T + WALL / 2 + SLOT_W / 2
Z_RING = Z_SLANT + _half + WALL          # top of the ring and the slot boxes
CONE_H = STEEP * (FL_R - TUBE_R)                  # 45-degree underside of each ring
Z_DRUM0 = Z_RING + SPACER                # drum starts (top of the front ring)
Z_DRUM1 = Z_DRUM0 + DRUM_L               # drum ends (start of the back ring's cone)
Z_GROOVE0 = Z_DRUM1 + CONE_H + FL_T      # fork groove
Z_GROOVE1 = Z_GROOVE0 + 2 * FORK_PLAY + FORK_T
Z_TOP = Z_GROOVE1 + CONE_H + FL_T

# ---- stand
FOOT_W, FOOT_T = 60.0, 2.4
AXIS_Z = 19.0                    # middle of the nominal skewer at the fork
FORK_X = -FORK_T / 2             # fork wall's middle; its front face is the foot's front edge
FORK_GAP = 11.0                  # slot for the 8 mm neck: 1.5 clear each side, rotating
FORK_DROP = 3.0                  # clear under the neck at the nominal skewer
FORK_W, FORK_UP = 27.0, 5.5      # wall 8 mm each side of the slot; 5.5 mm above the axis
SKEWER_X0 = FORK_X + (Z_GROOVE0 + Z_GROOVE1) / 2 - CAP_T   # skewer's front end when the wheel sits in the middle of its play
TAIL_X = SKEWER_X0 - SKEWER_L    # inside face of the rear wall
V_X1 = FORK_X - (Z_TOP - (Z_GROOVE0 + Z_GROOVE1) / 2) - FORK_PLAY - 1.0   # front face of the V post
V_T, V_W = 5.0, 15.0
V_UP = 3.6                       # V walls above the skewer's middle
BOX_L, BOX_W = 9.0, 12.0        # tail pocket, outside
POCKET_W = 5.6                   # +1.6 on the thickest skewer; the roof is a 45-degree peak that centres it
POCKET_DROP = 3.2                # open space under the skewer in the pocket: the tail goes in with the wheel held up
BACK_T = 2.4
LIFT_IN_DEG = 18.0              # the wheel is held up this much while the tail goes into the pocket
TILT = 2.0                       # degrees nose up at the nominal skewer
FOOT_X1 = TAIL_X - BACK_T - 22.0   # room behind the pocket for the first strip of tape
CORNER_R = 5.0


def axis_z(x, d=SKEWER_D[1]):
    """height of the skewer's middle at x for a skewer of diameter d: it lies on the back edge of the V, and its tail is pushed
    up against the mouth of the pocket's peak roof (both grooves are level, the skewer is not)."""
    s2 = math.sqrt(2) / 2
    dd = (d - SKEWER_D[1]) * s2
    nom = lambda xx: AXIS_Z + (xx - FORK_X) * math.tan(math.radians(TILT))
    xv, xt = V_X1 - V_T, TAIL_X - BACK_T + BOX_L
    zv, zt = nom(xv) + dd, nom(xt) - dd
    return zv + (x - xv) * (zv - zt) / (xv - xt)


def tilt(d):
    return math.degrees(math.atan((axis_z(0, d) - axis_z(-50, d)) / 50))


# ---------------------------------------------------------------- wheel
def outline(pts, k):
    return Polygon(*[(u + k * t, t) for u, t in pts], align=None)


def slot_outline(grip=True, k=0.0, lying=False):
    """cross-section of a slot: across the card (u) and through it (t)"""
    w, t = SLOT_W / 2, SLOT_T / 2
    if not grip:
        return outline([(-w, -t), (w, -t), (w, t), (-w, t)], k)
    r, c, rr, cc = RIDGE_W / 2, CORNER_W, RIDGE * STEEP, CORNER * (1 / STEEP if lying else STEEP)
    return outline([(-w, -t), (-r - rr, -t), (-r, -t + RIDGE), (r, -t + RIDGE), (r + rr, -t), (w, -t),
                    (w, t - CORNER), (w - c, t - CORNER), (w - c - cc, t), (-w + c + cc, t), (-w + c, t - CORNER), (-w, t - CORNER)], k)


# (name, turn round the wheel, height, roll of the blade about its own long axis)
SLOTS = [(nm, a0 + 90.0 * k, z, roll) for nm, a0, z, roll in (("flat", 45.0, Z_FLAT, 0.0), ("slanted", 45.0, Z_SLANT, ROLL), ("edge", 0.0, Z_EDGE, 90.0)) for k in range(4)]


def place(turn, z, roll):
    """local x out along the blade, local y across the card, local z through it"""
    return Rot(0, 0, turn) * Pos(0, 0, z) * Rot(roll, 0, 0)


def slot_cut(turn, z, roll):
    k = SKEW if roll == ROLL else 0.0
    face = Plane.YZ * slot_outline(True, k, roll == 0.0)
    body = Pos(SLOT_R0, 0, 0) * extrude(face, STEM_L - ENTRY + 0.01)
    mouth = Pos(HUB_R - ENTRY, 0, 0) * extrude(Plane.YZ * slot_outline(False, k), ENTRY + 3)
    return place(turn, z, roll) * (body + mouth)


def slot_box(turn, z, roll):
    w, t = SLOT_W / 2 + WALL, SLOT_T / 2 + WALL
    face = Plane.YZ * outline([(-w, -t), (w, -t), (w, t), (-w, t)], SKEW if roll == ROLL else 0.0)
    return place(turn, z, roll) * Pos(SLOT_R0 - WALL, 0, 0) * extrude(face, HUB_R - SLOT_R0 + WALL + 0.5)


def ring_flange(z_top):
    """a ring with a 45-degree underside; its flat top is at z_top"""
    return (Pos(0, 0, z_top - FL_T - CONE_H) * Cone(TUBE_R, FL_R, CONE_H, align=CMIN)) + Pos(0, 0, z_top - FL_T) * Cylinder(FL_R, FL_T, align=CMIN)


def wheel():
    p = Cylinder(HUB_R, PLATE_T, align=CMIN)
    for s in SLOTS:
        p += slot_box(*s[1:])
    p += Cylinder(SLOT_R0, Z_RING, align=CMIN)
    p -= Pos(0, 0, PLATE_T) * Cylinder(SLOT_R0 - RING_T, Z_RING, align=CMIN)
    inner = Cylinder(SLOT_R0 - 0.3, Z_RING, align=CMIN)
    for a in (0, 90):
        p += (Rot(0, 0, a) * Box(2 * SLOT_R0, RIB_T, Z_RING, align=CMIN)) & inner
    p &= Cylinder(HUB_R, Z_RING, align=CMIN)
    p += Cylinder(TUBE_R, Z_TOP, align=CMIN)
    for z in (Z_DRUM0, Z_GROOVE0, Z_TOP):
        p += ring_flange(z)
    for s in SLOTS:
        p -= slot_cut(*s[1:])
    p -= Pos(0, 0, CAP_T) * Cylinder(BORE_D / 2, Z_TOP, align=CMIN)
    p -= Pos(0, 0, Z_TOP - BORE_CH) * Cone(BORE_D / 2, BORE_D / 2 + BORE_CH + 0.01, BORE_CH + 0.01, align=CMIN)
    return p


# ---------------------------------------------------------------- stand
def prism_x(pts, x0, x1):
    """outline in (y, z), from x0 to x1"""
    return Pos(x0, 0, 0) * extrude(Plane.YZ * Polygon(*pts, align=None), x1 - x0)


def stand():
    fx = -FOOT_X1
    foot = Pos(-fx / 2, 0, 0) * Box(fx, FOOT_W, FOOT_T, align=CMIN)
    foot = fillet(foot.edges().filter_by(Axis.Z), CORNER_R)
    p = foot
    # fork wall with a slot open at the top
    zt = AXIS_Z + FORK_UP
    wall = prism_x([(-FORK_W / 2 - 6, 0), (FORK_W / 2 + 6, 0), (FORK_W / 2, zt - 4), (FORK_W / 2 - 3, zt), (-FORK_W / 2 + 3, zt), (-FORK_W / 2, zt - 4)], -FORK_T, 0)
    z0 = AXIS_Z - TUBE_R - FORK_DROP
    slot = Pos(0, 0, z0 + FORK_GAP / 2) * Rot(0, 90, 0) * Cylinder(FORK_GAP / 2, 3 * FORK_T) + Pos(0, 0, z0 + FORK_GAP / 2) * Box(3 * FORK_T, FORK_GAP, 60, align=CMIN)
    lead = prism_x([(-FORK_GAP / 2 - 2, zt + .01), (FORK_GAP / 2 + 2, zt + .01), (FORK_GAP / 2, zt - 2), (-FORK_GAP / 2, zt - 2)], -2 * FORK_T, FORK_T)
    p += wall - slot - lead
    for s in (-1, 1):            # small ribs behind the wall, outside the end ring
        y = s * (FL_R + 4.0)
        rib = Plane.XZ * Polygon((-FORK_T + 0.5, 0.5), (-FORK_T + 0.5, 14), (-FORK_T - 10, 0.5), align=None)
        p += Pos(0, y, 0) * extrude(rib, 1.0, both=True)
    # V post
    za = lambda x, off: AXIS_Z + (x - FORK_X) * math.tan(math.radians(TILT)) + off
    apex = za(V_X1 - V_T, -SKEWER_D[1] / 2 * math.sqrt(2))
    top = apex + SKEWER_D[1] / 2 * math.sqrt(2) + V_UP
    h = top - apex
    p += prism_x([(-V_W / 2 - 3, 0), (V_W / 2 + 3, 0), (V_W / 2, 8), (V_W / 2, top), (h, top), (0, apex), (-h, top), (-V_W / 2, top), (-V_W / 2, 8)], V_X1 - V_T, V_X1)
    # tail pocket: closed at the back, peak roof
    peak = za(TAIL_X - BACK_T + BOX_L, SKEWER_D[1] / 2 * math.sqrt(2))
    x0, x1 = TAIL_X - BACK_T, TAIL_X - BACK_T + BOX_L
    p += prism_x([(-BOX_W / 2 - 3, 0), (BOX_W / 2 + 3, 0), (BOX_W / 2, 8), (BOX_W / 2, peak + 0.4), (BOX_W / 2 - 3, peak + 3), (-BOX_W / 2 + 3, peak + 3), (-BOX_W / 2, peak + 0.4), (-BOX_W / 2, 8)], x0, x1)
    w = POCKET_W / 2
    low = za(TAIL_X, -SKEWER_D[1] / 2 - POCKET_DROP)
    p -= prism_x([(-w, low), (w, low), (w, peak - w * STEEP), (0, peak), (-w, peak - w * STEEP)], TAIL_X, x1 + 1)
    return p


PARTS = {"wheel": wheel, "stand": stand}
QTY = {"wheel": 1, "stand": 1}


# ---------------------------------------------------------------- pose, checks
def skewer(d, dl=0.0):
    a = tilt(d)
    L = SKEWER_L + dl
    return Pos(TAIL_X, 0, axis_z(TAIL_X, d)) * Rot(0, 90 - a, 0) * Cylinder(d / 2, L, align=CMIN)


def wheel_pose(d, dl=0.0, turn=0.0):
    """wheel hanging on the skewer, its closed front against the skewer's end"""
    a = tilt(d)
    L = SKEWER_L + dl
    drop = BORE_D / 2 - d / 2 - 0.02
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    ex, ez = TAIL_X + (L + CAP_T + 0.05) * c, axis_z(TAIL_X, d) + (L + CAP_T + 0.05) * s
    return Pos(ex, 0, ez - drop) * Rot(0, -90 - a, 0) * Rot(0, 0, turn)


def blade(kind, turn, t=CARD_T[1]):
    """one card blade, flat, in the wheel's frame"""
    z, roll = {"flat": (Z_FLAT, 0.0), "slanted": (Z_SLANT, ROLL), "edge": (Z_EDGE, 90.0)}[kind]
    b = Pos(SLOT_R0 + STEM_L + BLADE_FREE / 2, 0, 0) * Box(BLADE_FREE, BLADE_W, t) + Pos(SLOT_R0 + STEM_L / 2 + 0.2, 0, 0) * Box(STEM_L, STEM_W, t)
    return place(turn, z, roll) * b


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    try:
        return sum(s.volume for s in r.solids()) if hasattr(r, "solids") else 0.0
    except Exception:
        return sum(s.volume for x in r for s in x.solids())


def assembly_checks(W, S):
    res = {}
    assert len(W.solids()) == 1 and len(S.solids()) == 1, (len(W.solids()), len(S.solids()))
    inside = lambda p, x, y, z: any(s.is_inside(Vector(x, y, z)) for s in p.solids())
    # 1 fits at nominal and +-0.15
    fits = {"wheel_on_skewer": [BORE_D - d for d in SKEWER_D], "card_entry": [SLOT_T - t for t in CARD_T], "tongue_width": [SLOT_W - STEM_W],
            "neck_in_fork_each_side": [(FORK_GAP - 2 * TUBE_R) / 2], "skewer_in_pocket": [POCKET_W - d for d in SKEWER_D]}
    for k, v in fits.items():
        assert min(v) - TOL > 0, (k, v)
    res["fits_mm"] = {k: [round(x, 2) for x in v] for k, v in fits.items()}
    # card grip: a strip of card held at both edges and bent by the ridge
    span = SLOT_W - CORNER_W * 2 + 0.8
    grip = {}
    for t in CARD_T:
        for e in (-TOL, 0, TOL):
            bend = max(0.0, t - (GRIP_GAP + e))
            f = 48 * 2500 * ((STEM_L - ENTRY) * t ** 3 / 12) * bend / span ** 3          # N, card 2.5 GPa (assumed)
            grip[f"card {t:.2f}, print {e:+.2f}"] = round(0.3 * 2 * f, 2)
    res["pull_to_take_a_blade_out_N"] = grip
    # 2 holes open on the solids
    assert not inside(W, 0, 0, CAP_T + 1) and not inside(W, 0, 0, Z_TOP - 1) and inside(W, 0, 0, CAP_T / 2)
    # 3 pose: wheel, blades, skewer, stand
    pose = {}
    for d in SKEWER_D:
        for dl in (-SKEWER_L_TOL, 0, SKEWER_L_TOL):
            sk, wp = skewer(d, dl), wheel_pose(d, dl)
            w = wp * W
            if dl == 0:
                assert vol(sk, S) < 1.0, ("skewer in stand", d, vol(sk, S))
                assert vol(sk, w) < 1.0, ("skewer in wheel", d, vol(sk, w))
            assert vol(w, S) < 0.5, ("wheel touches stand", d, dl, vol(w, S))
            try:
                gap = w.distance_to(S)
            except Exception:
                gap = None
            pose[f"skewer {d:g} mm, {dl:+g} mm long"] = {"nose_up_deg": round(tilt(d), 2), "wheel_to_stand_mm": round(gap, 2) if gap is not None else None}
            assert gap is None or gap > 0.5, (d, dl, gap)
    res["pose"] = pose
    # putting the wheel in: tail in the pocket, wheel held up, then lowered. The neck clears the fork's top and nothing collides on the way.
    lift_in = {}
    for d in SKEWER_D:
        xh = TAIL_X - BACK_T + BOX_L                          # it swings about the front of the pocket's roof, 0.5 mm below it
        hinge = Pos(xh, 0, axis_z(xh, d) + d / 2)
        for up in (4, 8, 13, LIFT_IN_DEG):
            turn = Pos(1.0, 0, -0.5) * hinge * Rot(0, -up, 0) * hinge.inverse()
            sk, w = turn * skewer(d), turn * (wheel_pose(d) * W)
            assert vol(sk, S) < 1.0 and vol(w, S) < 1.0, ("way in", d, up, vol(sk, S), vol(w, S))
        neck_low = (turn * (wheel_pose(d) * Pos(TUBE_R, 0, (Z_GROOVE0 + Z_GROOVE1) / 2))).position.Z
        neck_low = min(neck_low, (turn * (wheel_pose(d) * Pos(-TUBE_R, 0, (Z_GROOVE0 + Z_GROOVE1) / 2))).position.Z)
        lift_in[f"skewer {d:g} mm"] = round(neck_low - (AXIS_Z + FORK_UP), 1)
        assert neck_low > AXIS_Z + FORK_UP, (d, neck_low)
    res["neck_above_fork_when_held_up_mm"] = lift_in
    # blades: fit the slots, clear stand, table edge and string
    wp = wheel_pose(SKEWER_D[1])
    back = {}
    for kind in ("flat", "slanted", "edge"):
        a0 = 0.0 if kind == "edge" else 45.0
        b = blade(kind, a0)
        cut = vol(Pos(0, 0, 0) * b, W)
        res.setdefault("card_bent_by_slot_mm3", {})[kind] = round(cut, 1)
        assert cut < 12, (kind, cut)                                  # only the ridge and the wedges bend the card
        zmax = b.bounding_box().max.Z
        back[kind] = round(Z_DRUM0 - zmax, 1)
        assert zmax + 2.0 < Z_DRUM0, (kind, "blade would brush the string", zmax)
        edge_gap = (wp * (Rot(0, 0, -a0 + 90) * b)).bounding_box().min.X
        res.setdefault("blade_in_front_of_table_edge_mm", {})[kind] = round(edge_gap, 1)
        assert edge_gap > 15, (kind, edge_gap)
    res["blade_back_edge_to_string_mm"] = back
    # tongue really open to the inner end of every slot
    for nm, turn, z, roll in SLOTS:
        for r in (SLOT_R0 + 0.5, HUB_R - 1):
            v = (place(turn, z, roll) * Pos(r, STEM_W / 2 - 3.6, 0)).position
            assert not inside(W, v.X, v.Y, v.Z), (nm, turn, r)
    # 4 the wheel cannot leave: end ring behind the fork, skewer's front end inside the closed wheel
    assert 2 * FL_R > FORK_GAP + 4, "end ring wider than the fork slot"
    res["end_ring_overlap_each_side_mm"] = (2 * FL_R - FORK_GAP) / 2
    pulled = Pos(FORK_PLAY + 3.5, 0, 0) * (wheel_pose(SKEWER_D[1]) * W)      # the cone wedges in the slot
    assert vol(pulled, S) > 1.0, "pulling the wheel forward is stopped by the fork"
    # 5 the lift
    R = HUB_R + BLADE_FREE
    round_mm = 2 * math.pi * (TUBE_R + 0.4)
    res["lift"] = {"wheel_radius_mm": R, "wheel_across_mm": 2 * R, "string_per_turn_mm": round(round_mm, 1), "turns_to_flag": round(STRING_FLAG / round_mm, 1),
                   "passenger_top_below_axle_at_flag_mm": STRING_PASS - STRING_FLAG, "table_min_mm": 700,
                   "passenger_above_floor_at_start_mm": round(700 + AXIS_Z - STRING_PASS - PASS_H - TUBE_R, 1)}
    assert STRING_PASS - STRING_FLAG > R + 30 and res["lift"]["passenger_above_floor_at_start_mm"] > 20
    # 8 tipping without tape
    rho = 1.24e-3
    try:
        cm = json.load(open(os.path.join(HERE, "check_mesh.json"), encoding="utf-8"))
        g = {p["part"]: p["grams_each"] for p in cm["parts"]}
    except Exception:
        g = {"wheel": W.volume * rho, "stand": S.volume * rho * 0.8}
    m_w = g["wheel"] + 4 * 0.33 * BLADE_W * BLADE_FREE / 1000 + 3.0
    x_w = (wp * Pos(0, 0, 14)).position.X
    x_s = -S.center().X
    m_tip, m_hold = m_w * x_w * G9, g["stand"] * x_s * G9
    res["tipping"] = {"wheel_side_Nmm": round(m_tip, 1), "stand_side_Nmm": round(m_hold, 1), "stands_without_tape": m_hold > m_tip,
                      "tape_pull_needed_N": round(max(0, m_tip - m_hold) / 60, 2), "push_down_on_a_blade_tip_that_1N_of_tape_holds_N": round(60 / x_w, 2)}
    v_front = (m_w * G9) * (x_w - (V_X1 - V_T)) / ((V_X1 - V_T) - (TAIL_X - BACK_T + BOX_L))
    res["tail_pushes_up_N"] = round(v_front, 2)
    for p, nm in ((W, "wheel"), (S, "stand")):
        b = p.bounding_box().size
        assert max(b.X, b.Y, b.Z) >= 30, nm
    return res


G9 = 9.81e-3                     # N per gram


def load_model():
    spec = importlib.util.spec_from_file_location("dy_plus_4_model", os.path.join(HERE, "..", "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rnd(v):
    return [round(v.X, 2), round(v.Y, 2), round(v.Z, 2)]


def features():
    F = []
    names = {"flat": "flat slot (blade faces the wind)", "slanted": "slanted slot, just behind a flat slot", "edge": "edge slot (thin edge to the wind)"}
    for nm, turn, z, roll in SLOTS:
        F.append({"part": "wheel", "feature": f"{nm}_slot_{turn:g}", "xyz": rnd((place(turn, z, roll) * Pos(HUB_R, 0, 0)).position), "face": names[nm] + ", mouth at the rim",
                  "blade_tip_xyz": rnd((place(turn, z, roll) * Pos(HUB_R + BLADE_FREE, 0, 0)).position), "turn_deg": turn, "roll_deg": roll})
    F += [{"part": "wheel", "feature": "front_middle", "xyz": [0, 0, 0], "face": "closed front, looks at the child"},
          {"part": "wheel", "feature": "drum", "xyz": [0, -TUBE_R, round((Z_DRUM0 + Z_DRUM1) / 2, 2)], "face": "string is taped and winds here, between two rings"},
          {"part": "wheel", "feature": "fork_groove", "xyz": [0, 0, round((Z_GROOVE0 + Z_GROOVE1) / 2, 2)], "face": "neck between the back ring and the end ring; sits in the fork"},
          {"part": "wheel", "feature": "end_ring", "xyz": [0, 0, round(Z_TOP, 2)], "face": "end ring, behind the fork"},
          {"part": "wheel", "feature": "skewer_hole", "xyz": [0, 0, round(Z_TOP, 2)], "face": "hole for the skewer, closed at the front"},
          {"part": "stand", "feature": "front_edge", "xyz": [0, 0, 0], "face": "foot's front edge, on the table edge"},
          {"part": "stand", "feature": "fork", "xyz": [FORK_X, 0, round(AXIS_Z + FORK_UP, 2)], "face": "slot open at the top; the wheel's neck drops in"},
          {"part": "stand", "feature": "v_groove", "xyz": [round(V_X1 - V_T / 2, 2), 0, round(axis_z(V_X1) - 2.5, 2)], "face": "V: the skewer lies here"},
          {"part": "stand", "feature": "tail_pocket", "xyz": [round(TAIL_X - BACK_T + BOX_L, 2), 0, round(axis_z(TAIL_X), 2)], "face": "pocket for the skewer's tail"},
          {"part": "stand", "feature": "tape_over_skewer", "xyz": [round((V_X1 - V_T + TAIL_X - BACK_T + BOX_L) / 2, 2), 0, round(axis_z(-35) + 1.75, 2)], "face": "second strip of tape, when the wheel is in: over the skewer, across the foot, onto the table"},
          {"part": "stand", "feature": "tape_back", "xyz": [round(FOOT_X1 + 11, 2), 0, FOOT_T], "face": "first strip, before the wheel: across the back of the foot, onto the table"}]
    wp = wheel_pose(SKEWER_D[1])
    F += [{"part": "assembly", "feature": "wheel_pose", "xyz": rnd(wp.position), "rot_xyz_deg": rnd(wp.orientation), "face": "wheel's print frame put into the stand's frame, nominal skewer"},
          {"part": "assembly", "feature": "skewer_tail", "xyz": [round(TAIL_X, 2), 0, round(axis_z(TAIL_X), 2)], "face": "skewer's back end"},
          {"part": "assembly", "feature": "skewer_front", "xyz": [round(SKEWER_X0, 2), 0, round(axis_z(SKEWER_X0), 2)], "face": "skewer's front end, hidden inside the closed wheel"},
          {"part": "assembly", "feature": "string_leaves_drum", "xyz": [round((wp * Pos(0, 0, (Z_DRUM0 + Z_DRUM1) / 2)).position.X, 2), TUBE_R, round(AXIS_Z, 2)], "face": f"string hangs down in front of the table edge; flag {STRING_FLAG:g} mm down, passenger {STRING_PASS:g} mm down"},
          {"part": "assembly", "feature": "how each part goes", "stand": "on the table, foot's front edge on the table edge, fork towards the child; taped down",
           "wheel": "slid onto the skewer up to the closed end; skewer's tail into the pocket with the wheel held up a little, then the neck down into the fork", "blades": "tongues pushed into four slots of the same kind"}]
    return F


def main():
    shapes = {k: f() for k, f in PARTS.items()}
    for k, s in shapes.items():
        export_part(s, os.path.join(HERE, "out"), k)
        b = s.bounding_box().size
        print(f"{k}: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {s.volume / 1000:.2f} cm3")
    chk = assembly_checks(shapes["wheel"], shapes["stand"])
    M = load_model()
    cad = {"r_in_m": HUB_R / 1000, "r_out_m": (HUB_R + BLADE_FREE) / 1000, "chord_m": BLADE_W / 1000, "drum_mm": TUBE_R, "bore_mm": BORE_D / 2, "n_blades": 4}
    for k, v in cad.items():
        assert abs(M.INPUTS[k]["value"] - v) < 1e-9, ("model.py differs from the CAD", k, v)
    assert abs(M.LIFT_M - STRING_FLAG / 1000) < 1e-9
    orc = M.oracle()
    orc.update({"flag_cm": STRING_FLAG / 10, "passenger_cm": STRING_PASS / 10, "skewer_mm": SKEWER_L, "blade_mm": [BLADE_W, BLADE_FREE + STEM_L],
                "corner_cut_mm": [(BLADE_W - STEM_W) / 2, STEM_L], "turns_to_flag": chk["lift"]["turns_to_flag"], "string_per_turn_mm": chk["lift"]["string_per_turn_mm"],
                "wheel_across_mm": chk["lift"]["wheel_across_mm"], "viewing_position": "the flag is watched from the fan line, 50 cm in front of the wheel; the grown-up beside the table sees it reach the drum"})
    box = lambda x: [round(v, 1) for v in (x.bounding_box().size.X, x.bounding_box().size.Y, x.bounding_box().size.Z)]
    parts = [
        {"id": "wheel", "name": "wheel", "qty": 1, "bbox_mm": box(shapes["wheel"]), "min_wall_mm": WALL, "role": "holds four card blades flat, slanted or edge-on; its drum winds the string; turns on the skewer",
         "load_path": True, "small": False, "marks": [], "print_face": "closed round front on the bed, drum up"},
        {"id": "stand", "name": "stand", "qty": 1, "bbox_mm": box(shapes["stand"]), "min_wall_mm": 2.0, "role": "holds the skewer still at the table edge; its fork keeps the wheel on",
         "load_path": True, "small": False, "marks": [], "print_face": "foot on the bed, fork up"}]
    rows = {"wheel": ["wheel: 12 card slots (4 flat, 4 slanted, 4 edge-on), 8 mm drum, 4.4 mm blind hole", "1", "closed round front on the bed, drum up"],
            "stand": ["stand: foot, fork, V groove and tail pocket for a 3 to 4 mm skewer", "1", "foot on the bed, fork up"]}
    for n, d in (("oracle", orc), ("features", features()), ("parts", {"parts": parts}), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    print(json.dumps(chk, indent=0))


if __name__ == "__main__":
    main()
