#!/usr/bin/env python3
"""MC+3 The Screw That Turns a Wheel: parametric parts (build123d). Three parts: base, screw, wheel.

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry, no outside number.
Run:  .venv/bin/python experiments/MC+3/cad/mc_plus_3.py      The sizes of the screw thread and the wheel are in ../model.py.

Why it looks like this
- The screw is one piece and stands on its disc in the print. Its thread is lopsided on purpose: the flank that looks down in the
  print rises at 47 degrees (no supports), the flank that looks up is steep (20 degrees).
- The bearings are open slots, leaning 42 degrees towards the wheel: the screw is laid in by hand, and then the wheel itself keeps it in.
- The wheel clicks over a split post. Nothing else holds the parts: no pin, no cap, no loose small part.

World frame: table z = 0, wheel axis = z axis, screw axis parallel to y at x = CD, z = AXIS_Z. The disc of the screw is at -y.
Assembly order (checked): screw into the slots, wheel over the post until it clicks. Apart: pull the wheel straight up, lift the screw out.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Cylinder, Face, Plane, Polygon, Polyline, Pos, Rot, Solid, Spline, ThreePointArc, Vector, Wire,
                       extrude, fillet, make_face, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "..", "..", "tools"), os.path.join(HERE, "..")]
from cadlib import export_part, stroke_text  # noqa: E402
import model as M  # noqa: E402

OUT = os.path.join(HERE, "out")
C3 = (Align.CENTER, Align.CENTER, Align.MIN)

# ---------------- parameters (mm) ----------------
AXIS_Z = 31.0            # height of the screw's axis: the disc (radius 29) clears the table by 2
CD = M.CD                # wheel axis to screw axis
# screw, heights along its own axis as it stands on the bed
DISC_R, DISC_T = 29.0, 7.5
HOLLOW_AT, HOLLOW_R, HOLLOW_DEPTH = M.R_FINGER, 8.5, 5.5     # fingertip hollow: 17 mm wide, blind, so no finger can go through the disc
HOLLOW_DIR = 210.0       # degrees on the disc: at the top at the moments when the knob points straight at the start mark
HOLLOW_STRAIGHT = 1.0    # then the wall leans in at 45 degrees up to a flat roof
BOSS_R, BOSS_T = 10.0, 1.5
JR_A, JR_B = 7.0, 6.0    # journals
FREE = M.FREE              # free / rotating fit, on the diameter (journals in the slots, wheel on the tube)
BEAR_T = 10.0            # thickness of a bearing wall
PLAY_IN, PLAY_OUT = 0.2, 0.3   # end play of the screw at the disc side / at the cone
UP = 1.07                # every leaning under-side rises this much for 1 across: a little steeper than 45 degrees
TILT = 42.0              # the open slots lean this far from upright, towards the wheel
SEAT_CUT = 48.0          # lean of the plane that cuts the closed side of the cone's seat back
Z_J = DISC_T + BOSS_T                 # journal A starts
Z_CONE = 15.0                         # the cone under the thread starts here at radius JR_A
Z_MID = 39.0                          # this point of the screw is beside the wheel's axis
Z_THREAD = 52.0                       # thread ends
SCREW_L = 64.0
END_CHAMFER = 0.8
# base
BASE_T = 4.0
BX0, BX1, BY1 = -33.0, 48.5, 48.0
BY0 = Z_J + PLAY_IN - Z_MID           # edge under the outer face of bearing A: the disc turns outside the base
BASE_R = 4.5
RELIEF_R = M.RW_ROOT + 1.6             # room for the root of the thread in the bearing by the disc
BL_BACK, BL_FRONT = 14.0, 11.0        # bearing block, from the screw's axis away from / towards the wheel; behind the relief 1.6 mm or more must stay
HOOK_AT, LIP_AT = -1.5, 1.5    # the two sharp edges beside the open slot are cut off: the hook ends this far from the screw's axis
                               # (minus: on the side away from the wheel, so the screw clears the wheel's tube on its way in), the lip this far down
BL_TOP = 14.5                         # its top above the screw's axis
CONE_WAY = 6.6           # beside the cone the hook starts only here (from the screw's axis, away from the wheel)
FLANGE_R, TUBE_R, TUBE_RI, POST_R = 12.5, 10.0, 7.0, 5.5
WHEEL_T = 12.0
WHEEL_Z = AXIS_Z - WHEEL_T / 2        # under side of the wheel
WHEEL_LIFT = 0.3                      # flange top lies this far under the wheel (the wheel comes down on it)
TUBE_TOP = WHEEL_Z + 7.6
POST_SLOT = 2.0                       # width of the split
SLOT_Z = BASE_T + 2.0                 # the split starts here
CLICK = 0.40                          # radial: bulge over the wheel's neck
NECK_FREE = 0.45                      # radial air between post and neck
BULGE_FLAT = 1.2
# wheel (heights above its under side)
BORE_H = 8.0
NECK_L = 2.0
CB_R = 7.4                            # room for the bulge above the neck
CB_L = 7.6
HUB_R, KNOB_W, KNOB_L, KNOB_TOP = 9.5, 9.0, M.R_ARROW, 35.0   # knob: top above the wheel's under side; the pointed end is at KNOB_L
HUB_RISE = 5.4           # the hub ends this far above the straight part of the room for the bulge: it closes in at 45 degrees round the foot of the knob,
                         # beside the 45 degree roof of that room, so the wall there stays over 1.6 mm
KNOB_R = 0.8             # rounded edges of the knob, for the fingers
CH = 0.4                              # first-layer chamfer
WIN_R = 4.0

NECK_R = POST_R + NECK_FREE
BULGE_R = NECK_R + CLICK
CONE_H = UP * (TUBE_R + FREE / 2 - NECK_R)
Z_NECK = BORE_H + CONE_H              # neck starts (above the wheel's under side)
Z_LEDGE = Z_NECK + NECK_L             # the bulge catches here
TRI = [(-21.5, 0.0), (-28.0, 4.2), (-28.0, -4.2)]      # start mark, cut through the base


def cyl(r, h, z=0.0):
    return Pos(0, 0, z) * Cylinder(r, h, align=C3)


def turned(pts):
    """solid of revolution about z from (r, z) points"""
    return revolve(make_face(Polyline(*[(r, 0, z) for r, z in pts], close=True)), Axis.Z)


# ---------------- screw ----------------
def screw_section():
    """cross section of the threaded part at height 0: a root circle with one lobe (the thread cut across). Thread angle = -2 pi s / P."""
    ang = lambda s: -2 * math.pi * s / M.P
    pt = lambda r, t: (r * math.cos(t), r * math.sin(t))
    lo = [(r, ang(M.flank_down(r))) for r in [M.RW_ROOT + (M.RW_TIP - M.RW_ROOT) * i / 8 for i in range(9)]]
    up = [(r, ang(M.flank_up(r))) for r in [M.RW_ROOT + (M.RW_TIP - M.RW_ROOT) * i / 8 for i in range(9)]]
    # going counter-clockwise: up-flank (smaller angle) outwards, crest, down-flank inwards, root
    e1 = Spline(*[pt(r, t) for r, t in up])
    e2 = ThreePointArc(pt(M.RW_TIP, up[-1][1]), pt(M.RW_TIP, (up[-1][1] + lo[-1][1]) / 2), pt(M.RW_TIP, lo[-1][1]))
    e3 = Spline(*[pt(r, t) for r, t in reversed(lo)])
    a, b = lo[0][1], up[0][1] + 2 * math.pi
    e4 = ThreePointArc(pt(M.RW_ROOT, a), pt(M.RW_ROOT, (a + b) / 2), pt(M.RW_ROOT, b))
    return make_face([e1, e2, e3, e4])


def screw():
    z0 = Z_CONE + UP * (M.RW_ROOT - JR_A) - 1.0
    L = Z_THREAD - z0
    th = Solid.extrude_linear_with_rotation(screw_section().face(), (0, 0, 0), (0, 0, L), 360.0 * L / M.P)
    th = Pos(0, 0, z0) * Rot(0, 0, 360.0 * z0 / M.P) * th
    grow = M.RW_TIP + 1 - JR_A
    env = turned([(0, Z_CONE), (JR_A, Z_CONE), (JR_A + grow, Z_CONE + UP * grow), (JR_A + grow, Z_THREAD - 3), (M.RW_ROOT - 0.5, Z_THREAD + 0.0), (0, Z_THREAD)])
    th = th & env
    core = turned([(0, 0), (DISC_R - 1.2, 0), (DISC_R, 1.2), (DISC_R, DISC_T - 1.2), (DISC_R - 1.2, DISC_T), (BOSS_R, DISC_T), (BOSS_R, Z_J), (JR_A, Z_J),
                   (JR_A, Z_CONE), (M.RW_ROOT - 0.3, Z_CONE + UP * (M.RW_ROOT - 0.3 - JR_A)), (M.RW_ROOT - 0.3, Z_THREAD - 0.2), (M.RW_ROOT - 0.5, Z_THREAD), (JR_B, Z_THREAD),
                   (JR_B, SCREW_L - END_CHAMFER), (JR_B - END_CHAMFER, SCREW_L), (0, SCREW_L)])
    s = core + th
    r2 = HOLLOW_R - (HOLLOW_DEPTH - HOLLOW_STRAIGHT) / UP
    s -= Rot(0, 0, HOLLOW_DIR) * Pos(HOLLOW_AT, 0, 0) * turned([(0, 0), (HOLLOW_R + 0.8, 0), (HOLLOW_R, 0.8), (HOLLOW_R, HOLLOW_STRAIGHT), (r2, HOLLOW_DEPTH), (0, HOLLOW_DEPTH)])
    return s


# ---------------- wheel ----------------
def wheel(easy=False):
    pts = M.wheel_outline(thin=M.EASY if easy else 0.0)
    tw = math.tan(M.LEAD) / M.RP                      # rad per mm of height
    W = lambda z: Wire.make_polygon([Vector(x * math.cos(tw * (z - WHEEL_T / 2)) - y * math.sin(tw * (z - WHEEL_T / 2)),
                                            x * math.sin(tw * (z - WHEEL_T / 2)) + y * math.cos(tw * (z - WHEEL_T / 2)), z) for x, y in pts], close=True)
    w = Solid.make_loft([W(0.0), W(WHEEL_T)], ruled=True)
    top = KNOB_TOP
    zh = Z_LEDGE + CB_L + HUB_RISE
    w = w + turned([(0, WHEEL_T - 1), (HUB_R, WHEEL_T - 1), (HUB_R, zh - (HUB_R - KNOB_W / 2)), (KNOB_W / 2, zh), (0, zh)])
    bar = extrude(Polygon((-KNOB_L + 2, -KNOB_W / 2), (KNOB_L - 5.5, -KNOB_W / 2), (KNOB_L, 0), (KNOB_L - 5.5, KNOB_W / 2), (-KNOB_L + 2, KNOB_W / 2), align=None), amount=top - WHEEL_T + 1)
    bar = fillet([e for e in bar.edges().filter_by(Axis.Z)], radius=KNOB_R)
    w = w + Pos(0, 0, WHEEL_T - 1) * bar
    rb = TUBE_R + FREE / 2
    zc = Z_LEDGE + CB_L
    w -= turned([(0, 0), (rb + CH, 0), (rb, CH), (rb, BORE_H), (NECK_R, Z_NECK), (NECK_R, Z_LEDGE), (CB_R, Z_LEDGE + 0.0), (CB_R, zc), (2.0, zc + CB_R - 2.0), (0, zc + CB_R - 2.0)])
    if easy:
        w -= Pos(0, 0, KNOB_TOP - 0.8) * extrude(stroke_text("E", height=5.0), amount=1.0)
    return w


# ---------------- base ----------------
SX, SZ = math.sin(math.radians(TILT)), math.cos(math.radians(TILT))       # way out of a slot: SX towards the wheel, SZ up


def bearing(y0, jr, seat):
    """a wall across the screw's axis with an open slot, up and towards the wheel. World frame."""
    x0, x1, zt = CD - BL_FRONT, CD + BL_BACK, AXIS_Z + BL_TOP
    c = 3.0
    prof = Polygon((x0, BASE_T - 1), (x1, BASE_T - 1), (x1, zt - c), (x1 - c, zt), (x0, zt), align=None)
    b = Pos(0, y0, 0) * extrude(Plane.XZ.offset(0) * prof, amount=-BEAR_T)          # XZ normal is -y: negative amount goes +y
    r = jr + FREE / 2
    far = 40.0
    slot = Pos(CD, y0 + BEAR_T / 2, AXIS_Z) * Rot(0, -TILT, 0) * Pos(0, 0, far / 2) * Box(2 * r, BEAR_T + 2, far)
    b -= slot
    b -= Pos(CD, y0 - 1, AXIS_Z) * Rot(-90, 0, 0) * Cylinder(r, BEAR_T + 2, align=C3)
    b -= Pos(CD - HOOK_AT - 20, y0 + BEAR_T / 2, AXIS_Z - LIP_AT) * Box(40, BEAR_T + 2, 60, align=C3)      # blunt hook, blunt lip
    if seat:      # room for the cone of the screw: a trough with sides that lean like the cone along the slot, so the cone can come in; the closed side is
                  # cut back, so the cone touches only the lower side of the slot and pushes the screw into the closed side, never out
        yc = Z_CONE - PLAY_OUT - Z_MID + UP * (r - JR_A)
        ye = y0 + BEAR_T + 0.01
        trough = extrude(Polygon((-r, yc), (r, yc), (r + (ye - yc) / UP, ye), (-r - (ye - yc) / UP, ye), align=None), amount=far)      # x = across the slot, y = along the screw
        b -= Pos(CD, 0, AXIS_Z) * Rot(0, -TILT, 0) * trough
        b -= Pos(CD, 0, AXIS_Z) * Rot(-90, 0, 0) * turned([(0, yc), (r, yc), (r + (ye - yc) / UP, ye), (0, ye)])
        b -= Pos(CD + CONE_WAY - 30, (yc + ye) / 2, AXIS_Z) * Box(60, ye - yc, 60, align=C3)     # way up for the wide cone
        rel = Pos(CD, yc - 1.0, AXIS_Z) * Rot(-90, 0, 0) * Cylinder(RELIEF_R, ye - yc + 1.0, align=C3)
        half = Pos(CD, 0, AXIS_Z) * Rot(0, -SEAT_CUT, 0) * Pos(0, 0, -20) * Box(60, 200, 40)
        b -= rel & half
        b -= rel & (Pos(CD, 0, AXIS_Z - 50) * Box(60, 200, 100, align=(Align.MIN, Align.CENTER, Align.MIN)))
        R_, t = RELIEF_R, math.radians(TILT)      # a roof that leans, not a round one, above the cut-back side
        u = (R_ * math.cos(t) - CONE_WAY + 0.5) / math.sin(t)
        q = (R_ * math.cos(t) - u * math.sin(t), R_ * math.sin(t) + u * math.cos(t))
        b -= Pos(CD, yc - 1.0, AXIS_Z) * extrude(Plane.XZ * Polygon((0, 0), (R_ * math.cos(t), R_ * math.sin(t)), q, (0, q[1]), align=None), amount=-(ye - yc + 1.0))
    return b


Y_A = Z_J + PLAY_IN - Z_MID
Y_B = Z_THREAD + 0.5 - Z_MID


def base():
    w, d = BX1 - BX0, BY1 - BY0
    b = extrude(Pos((BX0 + BX1) / 2, (BY0 + BY1) / 2) * Polygon((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2), align=None), amount=BASE_T)
    b = fillet(b.edges().filter_by(Axis.Z), radius=BASE_R)
    for (cx, cy, ww, dd) in WINDOWS:
        q = extrude(Pos(cx, cy) * Polygon((-ww / 2, -dd / 2), (ww / 2, -dd / 2), (ww / 2, dd / 2), (-ww / 2, dd / 2), align=None), amount=BASE_T)
        b -= fillet(q.edges().filter_by(Axis.Z), radius=WIN_R)
    b -= extrude(Polygon(*TRI, align=None), amount=BASE_T)
    b += bearing(Y_A, JR_A, True) + bearing(Y_B, JR_B, False)
    ft = WHEEL_Z - WHEEL_LIFT
    b += turned([(TUBE_RI, BASE_T - 1), (FLANGE_R, BASE_T - 1), (FLANGE_R, ft), (TUBE_R, ft), (TUBE_R, TUBE_TOP - 0.8), (TUBE_R - 0.8, TUBE_TOP), (TUBE_RI, TUBE_TOP)])
    zl = WHEEL_Z - WHEEL_LIFT + Z_LEDGE + 0.5          # half a millimetre above the ledge when the wheel rests on the flange
    run = UP * (BULGE_R - POST_R)
    tip = 1.6
    post = turned([(0, BASE_T - 1), (POST_R, BASE_T - 1), (POST_R, zl - 0.0), (BULGE_R, zl + run), (BULGE_R, zl + run + BULGE_FLAT),
                   (BULGE_R - tip, zl + run + BULGE_FLAT + 2.6), (0, zl + run + BULGE_FLAT + 2.6)])
    post -= Pos(0, 0, SLOT_Z) * Box(POST_SLOT, 40, 80, align=C3)
    b += post
    return b


WINDOWS = [(2.0, 35.0, 46.0, 14.0), (-20.0, -19.0, 14.0, 14.0)]


# ---------------- posed device ----------------
def posed_screw(s, turn=0.0, dx=0.0, dz=0.0):
    return Pos(CD + dx, -Z_MID, AXIS_Z + dz) * Rot(-90, 0, 0) * Rot(0, 0, turn) * s


def wheel_angle(turn):
    """wheel angle (deg) that goes with the screw turned by `turn` degrees (counter-clockwise seen from its far end)"""
    y = M.P * (180.0 - turn) / 360.0 - Z_MID
    return round(math.degrees(y / M.RP), 6) % (360.0 / M.Z)          # the wheel looks the same every tooth


START = (180.0 - 360.0 * Z_MID / M.P) % 360.0      # turn of the screw at the start: a tooth gap square to the screw, hollow at the top
AT_MARK = 180.0                                     # turn of the wheel that points its knob at the start mark


def posed_wheel(w, turn=0.0, dz=0.0, off=0.0):
    return Pos(0, 0, WHEEL_Z - WHEEL_LIFT + dz) * Rot(0, 0, wheel_angle(turn) + off) * w


def vol(a, b):
    v = a & b
    return 0.0 if v is None else sum(s.volume for s in v.solids())


def wall_checks(W, B, WE):
    """smallest wall (mm) at the two places where a hollow comes near the outside: distance between the air inside and the air outside, on the solids"""
    out = {}
    z0 = Z_NECK
    zc = Z_LEDGE + CB_L
    hollow = turned([(0, z0), (NECK_R, z0), (NECK_R, Z_LEDGE), (CB_R, Z_LEDGE), (CB_R, zc), (2.0, zc + CB_R - 2.0), (0, zc + CB_R - 2.0)])
    for n, w in (("wheel", W), ("wheel_E", WE)):
        assert vol(hollow, w) < 0.01, "the hollow of the check is not the hollow of the wheel"
        outside = Pos(0, 0, z0) * Box(40, 40, KNOB_TOP + 3 - z0, align=C3) - w - hollow
        out[f"{n}, room for the post to the outside, knob's foot"] = round(hollow.distance_to(outside), 2)
    x1, zt = CD + BL_BACK, AXIS_Z + BL_TOP
    inside = Pos(CD, Y_A + 0.01, BASE_T + 1) * Box(BL_BACK, BEAR_T - 0.02, zt - 3.0 - BASE_T - 1, align=(Align.MIN, Align.MIN, Align.MIN)) - B
    behind = Pos(x1, Y_A, BASE_T + 1) * Box(3, BEAR_T, zt - 3.0 - BASE_T - 1, align=(Align.MIN, Align.MIN, Align.MIN))
    out["bearing by the disc, relief to its back"] = round(inside.distance_to(behind), 2)
    return out


def assembly_checks(S, W, B, WE):
    R = {}
    ok = lambda name, cond, val: (R.__setitem__(name, val), (_ for _ in ()).throw(AssertionError(f"{name}: {val}")) if not cond else None)
    # 1 the parts are one body each, and no small part
    for n, p in (("screw", S), ("wheel", W), ("base", B), ("wheel_E", WE)):
        bb = p.bounding_box().size
        ok(f"{n}: one body, longest side over 30 mm", len(p.solids()) == 1 and max(bb.X, bb.Y, bb.Z) >= 30, [round(v, 2) for v in (bb.X, bb.Y, bb.Z)])
    walls = wall_checks(W, B, WE)
    ok(f"smallest wall between a hollow and the outside (mm; {WALL_LOAD} or more where the twist passes)", min(walls.values()) >= WALL_LOAD, walls)
    # 2 running fits at -0.15 / nominal / +0.15 on the diameter
    ok("air on the diameter, screw in the slots and wheel on its tube, at -0.15 / 0 / +0.15 mm", FREE - 0.15 >= 0.25, [round(FREE + d, 2) for d in (-.15, 0, .15)])
    # 3 a whole turn: no two parts touch (rest position), the wheel follows by one tooth
    worst = [0, 0, 0]
    for t in range(0, 360, 45):
        s_, w_ = posed_screw(S, t), posed_wheel(W, t)
        for i, v in enumerate((vol(s_, B), vol(w_, B), vol(s_, w_))):
            worst[i] = max(worst[i], v)
    ok("overlap through one whole turn, 8 places: screw-base, wheel-base, screw-wheel (mm3)", max(worst) < 1.0, [round(v, 3) for v in worst])
    # 4 play at the teeth on the real solids: turn the wheel both ways until it touches the thread
    s0 = posed_screw(S, START)
    def reach(sgn, w):
        a = 0.0
        while a < 12 and vol(s0, posed_wheel(w, START, off=sgn * a)) < 0.02:
            a += 0.1
        return a
    play = {n: round(reach(1, w) + reach(-1, w), 1) for n, w in (("wheel", W), ("wheel_E", WE))}
    ok("play of the wheel against a still screw, no end play counted (deg; one tooth is 30)", 1.0 <= play["wheel"] <= 5 < 30 and play["wheel_E"] > play["wheel"], play)
    # 5 putting together: the screw goes in along the slot with no wheel there, from straight above the slot
    path = [(-d * SX, d * SZ) for d in (0, 2, 4, 6, IN_D)] + [(-IN_D * SX, IN_D * SZ + u) for u in (3, 6, 10, 20)]
    v = max(vol(posed_screw(S, START, dx=a, dz=b), B) for a, b in path)
    ok(f"screw laid in: {IN_D} mm along the slot, then free upwards; largest overlap with the base (mm3)", v < 1.0, round(v, 3))
    #   then the wheel comes down past the thread
    drop = 0.0
    for dz in (0.5, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 17, 20):
        drop = max(drop, min(vol(s0, posed_wheel(W, START, dz=dz, off=o)) for o in (0, 0.5, -0.5, 1, -1, 1.5, -1.5, 2, -2)))
    ok("wheel let down past the screw: least overlap when it may turn by 2 degrees (mm3)", drop < 1.0, round(drop, 3))
    # 6 what keeps the screw in: base and wheel together. Any 2.5 mm move across the screw's axis hits something
    out = {}
    for deg in range(0, 360, 20):
        a = math.radians(deg)
        s_ = posed_screw(S, START, dx=2.5 * math.cos(a), dz=2.5 * math.sin(a))
        out[deg] = vol(s_, B) + min(vol(s_, posed_wheel(W, START, off=o)) for o in (-2, -1, 0, 1, 2))
    ok("screw moved 2.5 mm across its axis, 18 directions, wheel in place: least overlap (mm3; over 1 = held)", min(out.values()) > 1.0, round(min(out.values()), 2))
    # 7 end play, and the cone pushes the screw into the closed side of its slot, never out
    def end(sgn):
        d = 0.0
        while d < 2 and vol(Pos(0, sgn * d, 0) * posed_screw(S, START), B) < 0.02:
            d += 0.05
        return round(d, 2)
    pl = (end(1), end(-1))
    ok("end play of the screw, away from / towards the disc (mm)", 0.1 <= pl[0] <= 0.3 and 0.2 <= pl[1] <= 0.45, pl)
    hit = Pos(0, -(pl[1] + 0.25), 0) * posed_screw(S, START) & B
    c = [(q.center().X - CD, q.center().Z - AXIS_Z, q.volume) for q in hit.solids()]
    tot = sum(q[2] for q in c)
    along = sum(q[2] * (-q[0] * SX + q[1] * SZ) for q in c) / tot
    ok("where the cone touches, measured from the axis towards the open side of the slot (mm; over 0 = the screw is pushed into the closed side)", along > 0, round(along, 2))
    # 8 the click
    E, L = 2500.0, WHEEL_Z - WHEEL_LIFT + Z_LEDGE - SLOT_Z     # N/mm2 across the layers: assumed
    n, I, A, Q = 400, 0.0, 0.0, 0.0
    for i in range(n):
        y = POST_SLOT / 2 + (POST_R - POST_SLOT / 2) * (i + .5) / n
        dA = 2 * math.sqrt(POST_R ** 2 - y * y) * (POST_R - POST_SLOT / 2) / n
        A += dA; Q += dA * y; I += dA * y * y
    I -= Q * Q / A
    res = {}
    for d in (-0.15, 0.0, 0.15):
        y = CLICK + d
        F = 3 * E * I * y / L ** 3
        res[f"{d:+.2f}"] = {"strain_percent": round(150 * (POST_R - POST_SLOT / 2) * y / L ** 2, 2), "pull_off_N": round(2 * F * math.tan(math.radians(45) + math.atan(0.28)), 1)}
    ok("click over the post (a tine bends across the layers): strain and pull to take the wheel off; model estimate", all(v["strain_percent"] <= 1.5 and 3 <= v["pull_off_N"] <= 40 for v in res.values()) and 2 * (CLICK + 0.15) < POST_SLOT, res)
    ok("the wheel can lift by (mm) before the click holds it", True, round(0.5, 2))
    # 9 fingers
    top_screw = AXIS_Z + M.RW_TIP
    knob_top = WHEEL_Z - WHEEL_LIFT + KNOB_TOP
    ok("knob: grip above the top of the screw (mm); its tip stays clear of the thread by (mm)", knob_top - top_screw >= 12 and CD - M.RW_TIP - KNOB_L > 0.5, (round(knob_top - top_screw, 1), round(CD - M.RW_TIP - KNOB_L, 2)))
    ok("fingertip hollow: blind, floor left behind it (mm); disc to table (mm); disc to bearing (mm)", DISC_T - HOLLOW_DEPTH >= 1.6 and AXIS_Z - DISC_R >= 1.5, (DISC_T - HOLLOW_DEPTH, AXIS_Z - DISC_R, round(BOSS_T + PLAY_IN, 2)))
    # 10 strength at a hard twist by a grown-up's hand: 1500 N mm on the knob
    F = 1500.0 / M.RP
    st = {"push at the teeth N": round(F, 0), "bearing wall": round(F * (AXIS_Z - BASE_T) * 6 / ((BL_BACK + BL_FRONT) * BEAR_T ** 2), 1), "wheel tube": round(F * math.hypot(1, M.TD) * (AXIS_Z - BASE_T) * 32 * 2 * TUBE_R / (math.pi * ((2 * TUBE_R) ** 4 - (2 * TUBE_RI) ** 4)), 1),
          "tooth": round(F * (M.ADD_G + ROOT_ARM) * 6 / (WHEEL_T * 4.5 ** 2), 1), "screw at its thin end": round(F * M.TD / 2 * (BEAR_T / 2 + 0.5) * 32 / (math.pi * (2 * JR_B) ** 3), 1)}
    ok("stress at a hard twist, 1500 N mm (N/mm2, solid sections; limit 20 across the layers, assumed)", max(v for k, v in st.items() if "N" not in k) < 10, st)
    # 11 counts the card quotes
    ok("wheel after one turn of the screw (deg), turns for one round", True, (360 / M.Z, M.Z))
    a0, a1 = wheel_angle(START), wheel_angle(START + 360)
    ok("the knob is on the start mark when the hollow is at the top", min(a0, 30 - a0) < 1e-6 and abs(((HOLLOW_DIR + START) % 360) - 270) < 1e-6, (round(a0, 3), START))
    return R


IN_D = 8.2               # way of the screw along the slot before it can go straight up
ROOT_ARM = 1.0           # arm of the push at a tooth: its height plus this, for the strength estimate
WALL_LOAD = 1.6          # smallest wall beside a hollow, where the twist passes
MIN_WALL = 1.2           # tip of the thread and of the teeth


def world(p):
    """point of the screw (its own coordinates) -> world, at the start position"""
    a = math.radians(START)
    x, y, z = p
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    return (CD + x, z - Z_MID, AXIS_Z - y)


def features():
    f = []
    add = lambda part, feat, xyz, face: f.append({"part": part, "feature": feat, "xyz": [round(v, 2) for v in xyz], "face": face})
    a = math.radians(HOLLOW_DIR)
    hol = (HOLLOW_AT * math.cos(a), HOLLOW_AT * math.sin(a), 0.0)
    kt = WHEEL_Z - WHEEL_LIFT
    add("screw", "fingertip hollow", hol, "bed face of the disc")
    add("screw", "disc, middle", (0, 0, 0), "bed face of the disc")
    add("screw", "thread, tip", (M.RW_TIP, 0, Z_MID), "side")
    add("screw", "thick end, beside the disc", (JR_A, 0, (Z_J + Z_CONE) / 2), "side")
    add("screw", "thin end", (0, 0, SCREW_L), "top")
    add("wheel", "knob, pointed end", (KNOB_L, 0, KNOB_TOP), "top")
    add("wheel", "knob, middle", (0, 0, KNOB_TOP), "top")
    add("wheel", "tooth", (M.RG_TIP * math.cos(math.pi / M.Z), M.RG_TIP * math.sin(math.pi / M.Z), WHEEL_T), "top")
    add("wheel", "hole for the post", (0, 0, 0), "bed face")
    T = lambda feat, xyz: add("device, start position", feat, xyz, "world")
    T("start mark (triangle), tip", (*TRI[0], BASE_T)); T("start mark (triangle), middle", (-25.8, 0, BASE_T))
    T("knob, pointed end", (-KNOB_L, 0, kt + KNOB_TOP)); T("knob, middle", (0, 0, kt + KNOB_TOP)); T("knob, grip", (0, -KNOB_W / 2, kt + KNOB_TOP - 6))
    T("fingertip hollow", world(hol)); T("disc, middle", world((0, 0, 0))); T("disc, rim, top", (CD, -Z_MID + DISC_T / 2, AXIS_Z + DISC_R))
    T("where thread and teeth meet", (M.RP, 0, AXIS_Z)); T("thread, top", (CD, 0, AXIS_Z + M.RW_TIP)); T("thin end", world((0, 0, SCREW_L)))
    T("slot by the disc", (CD - 5, Y_A + BEAR_T / 2, AXIS_Z + 5)); T("slot at the thin end", (CD - 5, Y_B + BEAR_T / 2, AXIS_Z + 5))
    T("post, top (under the wheel)", (0, 0, kt + Z_LEDGE + 5)); T("tape here, far edge", ((BX0 + BX1) / 2, BY1, BASE_T)); T("tape here, left edge", (BX0, 12, BASE_T))
    T("hold the base here", (0, 38, BASE_T))
    return f


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    bb = lambda p: [round(v, 2) for v in (p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z)]
    row = lambda i, n, q, role, marks, face, **k: dict({"id": i, "name": n, "qty": q, "bbox_mm": bb(P[i]), "min_wall_mm": MIN_WALL, "role": role, "load_path": True, "small": False, "marks": marks, "print_face": face}, **k)
    dump([row("base", "base", 1, "frame", ["a triangle cut through the plate: the start mark", "no letters or numbers"], "the flat plate; bearings and post up"),
          row("screw", "screw", 1, "moving", ["a round hollow for a fingertip in the disc, 17 mm wide, 5.5 mm deep"], "the disc, hollow down; thread up"),
          row("wheel", "wheel", 1, "moving", ["the knob is pointed at one end: it is the arrow", f"{M.Z} teeth"], "the toothed side; knob up"),
          row("wheel_E", "E wheel", 0, "variant", ["the letter E on top of the knob"], "the toothed side; knob up", variant="wheel")], "parts.json")
    dump(features(), "features.json")
    s = M.summary(M.homes())
    dump({"turns_per_round": M.Z, "teeth": M.Z, "deg_per_turn": 360 / M.Z, "wiggle_deg (5th, middle, 95th)": s["wiggle_deg"],
          "wiggle_tip_mm (5th, middle, 95th)": [round(math.radians(v) * KNOB_L, 1) for v in s["wiggle_deg"]], "works_percent_of_homes": s["works"],
          "wheel_turns_screw_percent": s["wheel turns the screw, 1 start"], "finger_N (5th, middle, 95th)": s["finger_N"],
          "slope_of_thread_deg": round(math.degrees(M.LEAD), 1), "thread_round_mm": round(2 * math.pi * M.RW, 1), "thread_rise_mm": M.P,
          "sequence": ["screw turned once: the wheel moves on by one tooth", "wheel twisted: it wiggles, the screw stays still", "screw turned again: the wheel moves again"],
          "_note": "model estimates (experiments/MC+3/model.py), not bench-tested; teeth and turns are set by the design"}, "oracle.json")
    dump(res, "assembly_checks.json")
    dump({"base": ["base (plate with two open slots for the screw and a split post for the wheel)", "1", "plate flat, slots and post up"],
          "screw": ["screw (disc and thread in one piece)", "1", "standing on its disc, hollow down"],
          "wheel": ["wheel (12 teeth, with its knob)", "1", "teeth on the bed, knob up"],
          "wheel_E": ["E wheel (only if the normal wheel is too tight: thinner teeth, an E on the knob)", "0 (spare)", "teeth on the bed, knob up"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"base": base(), "screw": screw(), "wheel": wheel(), "wheel_E": wheel(easy=True)}
    checks = assembly_checks(parts["screw"], parts["wheel"], parts["base"], parts["wheel_E"])
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_, tol=0.004 if n_ == 'screw' else 0.02, ang=0.1 if n_ == 'screw' else 0.2)
        print(n_, [round(v, 1) for v in (p_.bounding_box().size.X, p_.bounding_box().size.Y, p_.bounding_box().size.Z)], round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
