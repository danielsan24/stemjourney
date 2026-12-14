#!/usr/bin/env python3
"""MS-2 The Dripping Clock: parametric parts (build123d), stage 2A, run 5 (s2a-r5-MS-2, 2026-12-03).

Original design, redesign from concept (no outside geometry, no outside numbers). Run:
    .venv/bin/python experiments/MS-2/cad/ms_2.py

ONE ZERO (spec section 6, model.py): z = 0 is the middle of both holes, where the water leaves the tank wall.
Assembly (tank) coordinates: the tank's axis is x = y = 0; the holes face -x (the open end of the foot, past the frame);
the big bottle lies on the foot at +x with its axis along y; the child reads the scale from -y (so +x is the reader's right).
Every part is built in these coordinates and turned into its print orientation only for export (PRINT_POSE).

Parts (names and counts as in contract.json): tank (with foot and ribs) x1, scale x1, float x1, pointer x1, stopper x2
(fixer fx-r5-MS-2-1, judge K r1: the open bores cannot be sealed by a fingertip, so each hole has its own stopper; the
timed hole's stopper is pulled out at 'go'; STOPPER_QTY).

WATER-TIGHT AS PRINTED (the tank holds water): every wall that holds water is 2.0 mm (TANK_WALL), which is all perimeters
with 5 wall loops (0.42 + 4 x 0.45 mm lines, about 2.2 mm; the FL-2 tube rule that judge A accepted), and the floor is 2.0 mm,
which is solid with 5 top and 5 bottom shell layers at 0.20 mm. The print settings are in print_notes.md; a leak test by a
human is still needed. Nothing here is sliced, printed or bench-tested.
"""
import json
import math
import os
import sys

from build123d import (Axis, Box, Cone, Cylinder, Plane, Polyline, Pos, Rot, extrude, make_face, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- fixed by the model (model.py; accepted, never change here)
TANK_ID = 38.0           # inside width of the straight tank (model tank_d)
HOLE_D = {1: 1.5, 2: 2.5}   # hole 1 and hole 2 (factor A); the hole IS the experiment: printed at nominal, checked by the flow test
Z_FOOT, Z_FLARE, Z_FILL, Z_RIM = -6.0, 151.0, 157.0, 160.0   # underside of the foot, start of the pouring lip, Fill line, rim
POINTER_UP = 112.0       # the pointer's top is this far above the water (model.py; scale line for level h at h + POINTER_UP)
LEVELS = {"60": 60.0, "80": 80.0, "130": 130.0, "150": 150.0, "fill": Z_FILL}   # printed lines, heights above the holes
STRETCH = {"T": (150.0, 130.0), "L": (80.0, 60.0)}

# ---------------------------------------------------------------- tank (water-tight walls)
TANK_WALL = 2.0          # load-bearing, water-holding: all perimeters with 5 wall loops (rule >= 1.6; water-tight rule of FL-2)
TANK_FLOOR = 2.0         # 10 layers: solid with 5 bottom + 5 top shell layers
TANK_R = TANK_ID / 2
LIP_TOP = Z_FILL         # the 45 degree lip widens from Z_FLARE to the Fill line (inside radius 19 -> 25), as model.py's width()
COLLAR_R = TANK_R + (LIP_TOP - Z_FLARE)          # 25.0: inside radius of the straight collar from the Fill line to the rim
LIP_OUT_DEG = 43.0       # outside of the lip, from vertical: steeper than 45 so no overhang island
LIP_OUT_LOW = 1.0        # the outside cone meets the collar this far BELOW the Fill line (judge A r1: was 0.6 above, lip wall 1.0 mm)
ORIFICE_L = TANK_WALL    # length of each hole through the wall: the water-tight wall (l/d 1.33 and 0.80; model cd_ratio 0.95-1.20 covers a longer hole)
HOLE_ANG = {1: 210.0, 2: 150.0}   # degrees about z from +x: both face the open end (-x), 60 degrees apart; hole 1 on the reader's side
# stopper bore: a tapered bore just outside each hole; the jet crosses it, the stopper's taper seals the hole.
# The bore's axis leans outwards by the taper's half-angle, so its inner side is vertical: the wall between the water and the
# bore stays ORIFICE_L (2.0 mm, water-tight) at every height, and a round stopper can still be turned in it.
TAPER_DEG = 7.0          # half-angle of bore and stopper (self-locking with PLA, friction angle about 15 deg; still pulls out by hand)
BORE_D0 = 5.5            # bore width (across its axis) at axial station s = 0; the taper is the adjustable feature (no S/M/L)
BOSS_TOP = 8.0           # top of each hole's boss
BOSS_WALL = 2.0          # load-bearing wall round the bore at its top (rule >= 1.6)
WIN_W, WIN_H = 4.5, 4.5  # free window for the jet in the boss's outer wall: hole 2's jet (2.5) + 1.0 mm each side
DOT_D, DOT_DEPTH, DOT_PITCH = 3.0, 0.6, 4.6      # 1 or 2 dots on the boss's outer face (marks >= 3 mm, >= 0.6 deep)
DOT_Z = 5.2
# inside ribs: hold the float up in an empty tank, so the pointer stays in the scale's slot
IRIB_TOP = 46.0          # top of the three inside ribs (below L's lowest float position, see assembly_checks)
IRIB_IN_R = 12.0         # ribs reach in to r = 12.0 (the float, r = 16, rests on at least two of them wherever it sits)
IRIB_W = 2.0
IRIB_ANG = (0.0, 120.0, 240.0)
# notches in the collar for the scale's legs (location fit, y) and the tines that hang outside the collar (x)
NOTCH_FLOOR = 158.0      # 1.0 mm above the Fill line: water above the Fill line spills here, not over the rim
LEG_T = 3.0              # scale leg thickness (y)
LEG_CLR = 0.25           # per side: notch 3.5 for a 3.0 leg; tines 0.25 outside the collar (free: 0.50 total)
# ---------------------------------------------------------------- foot (open frame on the sink floor) and the two bottle ribs
FOOT_X0, FOOT_X1, FOOT_HALF_Y = -21.2, 120.8, 68.0   # frame extent (model.py: 142 x 136; the tank's middle 21.2 from the tank end)
BAR_W, BAR_H = 5.0, 3.0  # frame bars (load-bearing, >= 1.6)
RIB_GAP = 50.0           # bottle ribs, centre to centre
BOTTLE_X = 78.6          # middle of the big bottle, half-way between the ribs (model.py x_bottle: a 2 L bottle 2.6 mm clear of the tank)
RIB_T, RIB_H, RIB_L = 3.0, 14.0, 60.0   # each rib 3 thick, top 8 mm above the zero, 60 long across the foot
RIB_MARK_W, RIB_MARK_D = 3.0, 1.0       # middle mark: a notch in the top of each rib
BOTTLE_R = (40.0, 55.0)  # allowed big bottles: about 80 to 110 mm wide (spec section 8)
# ---------------------------------------------------------------- scale (stands on the collar, slot for the pointer)
PTR_W, PTR_T = 6.0, 2.2  # pointer section
SLOT_CLR = 0.5           # pointer in the scale's slot, per side (free: 1.0 total; the wet pointer must never stick)
SLOT_W, SLOT_T = PTR_W + 2 * SLOT_CLR, PTR_T + 2 * SLOT_CLR
MAST_Y0 = SLOT_T / 2     # the mast's front face is flush with the back of the slot: the pointer runs 0.5 mm in front of the lines
MAST_T = 2.4
BACK_Y = MAST_Y0 + MAST_T          # the scale's back face: on the bed when printed
BRIDGE_Z = 164.0         # underside of the bridge over the tank (the float's top stays below it, see assembly_checks)
BRIDGE_H = 3.4
SLOT_WALL = 2.0          # walls round the pointer slot
LEG_X0 = COLLAR_R        # the leg spans the collar wall from its inside face ...
TINE_W = 2.0
LEG_X1 = COLLAR_R + TANK_WALL + LEG_CLR + TINE_W   # ... to the outside of the tine (29.2)
TINE_LEN = 3.5           # the tine hangs below the notch floor, outside the collar
MAST_X0, MAST_X1 = -14.5, 10.0     # numbers on the reader's left, T / L marks on the right
MAST_TOP = Z_FILL + POINTER_UP + 6.0
LINE_W, CUT = 1.0, 0.6   # scale lines 1.0 mm wide, every mark cut 0.6 mm deep
NUM_H = 4.0              # number height (>= 3 mm)
NUM_GAP = 1.6            # solid land between a line and its number
SOLID_BAND = 4.5         # solid mast round every line and number; windows elsewhere
WIN_RAIL = 2.5
# ---------------------------------------------------------------- float and pointer
FLOAT_D, FLOAT_H = 32.0, 14.0     # 3.0 mm gap to the wall all round (free)
FLOAT_POCKET_CLR = 0.25  # pointer in the float's pocket, per side (free: it only rests there; 0.50 total)
FLOAT_POCKET_DEPTH = 7.0
FLOAT_SHELL_SIDE, FLOAT_SHELL_TB, FLOAT_INFILL = 2.2, 1.0, 0.15   # 5 wall loops, 5 top / bottom layers, stock infill (print notes)
# ---------------------------------------------------------------- stopper
STOPPER_QTY = 2          # one stopper per hole (judge K r1): both holes closed while filling, the timed one pulled at 'go'
STOP_TAB_L, STOP_TAB_W, STOP_TAB_T = 32.0, 8.0, 3.0   # flat grip tab (on the bed when printed); 32 mm: not a small part
STOP_GAP = 3.0           # neck: the stopper rises this far (along its axis) above the boss top before its tab (taper seats first)
NECK_STEP_DEG = 40.0     # the neck's step, from the axis (print overhang <= 45)
STOP_NECK_IN = 0.6       # the neck above the boss is this much thinner (radius) than the taper: clear of the tank's outer wall
STOP_Z_TIP = -3.7        # height of the stopper tip's inner edge at nominal seat (covers the hole at both tolerance ends, checked)
EPS = 0.01               # numerical overlap of cutting tools (not a fit)
OVERCUT = 1.0            # cutting tools reach this far past a face (not a fit)
CHAMFER = 0.4            # first-layer chamfer on bed-face edges of bores and on edges that enter a bore
TOL = 0.15               # project print tolerance (+-) on any printed size
WATER = 1.0e-3           # g per mm3
PLA = 1.24e-3            # g per mm3

TAN = math.tan(math.radians(TAPER_DEG))


SA, CA = math.sin(math.radians(TAPER_DEG)), math.cos(math.radians(TAPER_DEG))
BORE_R0 = BORE_D0 / 2
U_IN = TANK_R + ORIFICE_L + EPS                   # the bore's vertical inner side (the wall to the water is ORIFICE_L)
BORE_U = U_IN + BORE_R0 * CA                      # where the bore's axis crosses z = 0 (distance from the tank's axis)


def bore_r(s):
    """radius of bore and stopper taper (across the axis) at axial station s (s = 0 where the axis crosses z = 0)"""
    return BORE_R0 + TAN * s


def z_inner(s):
    """height of the bore's vertical inner side at station s"""
    return BORE_R0 * SA + s / CA


def s_at_inner(z):
    return (z - BORE_R0 * SA) * CA


def outer_side(s):
    """(u, z) of the bore's outer side at station s"""
    return BORE_U + bore_r(s) * CA + s * SA, -bore_r(s) * SA + s * CA


S_BOSS_OUT = (BOSS_TOP + BORE_R0 * SA) / (CA - TAN * SA)    # station where the outer side reaches the boss top
BOSS_U1 = outer_side(S_BOSS_OUT)[0] + BOSS_WALL             # outer face of the boss
BOSS_HALF_V = bore_r(S_BOSS_OUT) + BOSS_WALL
S_TIP = s_at_inner(STOP_Z_TIP)
S_BT = s_at_inner(BOSS_TOP)                                  # the taper ends where its inner side reaches the boss top
S_TOP = S_BT + STOP_GAP
STOP_Z_TOP = S_TOP * CA                                      # height of the tab's underside on the axis (nominal seat)


def rev(pts):
    return revolve(make_face(Polyline(*[(r, 0, z) for r, z in pts], close=True)), Axis.Z)


def radial(ang, u, v=0.0):
    a = math.radians(ang)
    return (u * math.cos(a) - v * math.sin(a), u * math.sin(a) + v * math.cos(a))


# ================================================================ tank with foot
def tank_inside():
    """the water space: straight 38 mm to Z_FLARE, 45 degree lip to the Fill line, straight collar to above the rim"""
    return rev([(0, Z_FOOT + TANK_FLOOR), (TANK_R, Z_FOOT + TANK_FLOOR), (TANK_R, Z_FLARE), (COLLAR_R, LIP_TOP),
                (COLLAR_R, Z_RIM + 5), (0, Z_RIM + 5)])


def tank_outside():
    ro = TANK_R + TANK_WALL
    rc = COLLAR_R + TANK_WALL
    # outside of the lip: made a little steeper than 45 degrees (no overhang island)
    z_lip_bot, z_lip_top = lip_outside_z()
    return rev([(0, Z_FOOT), (ro, Z_FOOT), (ro, z_lip_bot), (rc, z_lip_top), (rc, Z_RIM), (0, Z_RIM)])


def lip_outside_z():
    """(z where the lip's outside cone leaves the straight wall, z where it meets the collar). Fixer fx-r5-MS-2-1 (judge A r1):
    the outside cone (LIP_OUT_DEG from vertical, steeper than the inside's 45) converges on the inside cone going up, so its
    TOP end is where the lip is thinnest. It meets the collar LIP_OUT_LOW below the Fill line, so the wall measured normal to
    the inside cone is >= TANK_WALL from Z_FLARE to LIP_TOP (asserted on the profile in ms_2_checks: lip_wall_min)."""
    ro, rc = TANK_R + TANK_WALL, COLLAR_R + TANK_WALL
    k = 1 / math.tan(math.radians(LIP_OUT_DEG))   # dz per dr
    z_lip_top = LIP_TOP - LIP_OUT_LOW
    return z_lip_top - (rc - ro) * k, z_lip_top


def lip_wall_min(n=400):
    """thinnest wall of the lip region: least distance from the outside profile (straight wall, cone, collar; z from
    Z_FLARE - 4 to LIP_TOP + 2) to the inside profile (straight wall to Z_FLARE, 45 degree cone to LIP_TOP, collar)"""
    zb, zt = lip_outside_z()
    ro, rc = TANK_R + TANK_WALL, COLLAR_R + TANK_WALL
    outer = [(ro, Z_FLARE - 4), (ro, zb), (rc, zt), (rc, LIP_TOP + 2)]
    inner = [(TANK_R, Z_FLARE - 6), (TANK_R, Z_FLARE), (COLLAR_R, LIP_TOP), (COLLAR_R, LIP_TOP + 4)]

    def seg_d(p, a, b):
        ax, az = a; bx, bz = b; px, pz = p
        vx, vz = bx - ax, bz - az
        t = max(0.0, min(1.0, ((px - ax) * vx + (pz - az) * vz) / (vx * vx + vz * vz)))
        return math.hypot(px - ax - t * vx, pz - az - t * vz)
    best = 1e9
    for (a, b) in zip(outer, outer[1:]):
        for i in range(n + 1):
            p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
            best = min(best, min(seg_d(p, c, d) for c, d in zip(inner, inner[1:])))
    return best


def boss(n):
    ang = HOLE_ANG[n]
    h = BOSS_TOP - Z_FOOT
    u0 = TANK_R + 0.5                              # starts inside the wall (the water space is cut again afterwards)
    b = Pos(*radial(ang, (u0 + BOSS_U1) / 2), (Z_FOOT + BOSS_TOP) / 2) * Rot(0, 0, ang) * Box(BOSS_U1 - u0, 2 * BOSS_HALF_V, h)
    return b


def bore_pose(n):
    ang = HOLE_ANG[n]
    return Pos(*radial(ang, BORE_U), 0) * Rot(0, 0, ang) * Rot(0, TAPER_DEG, 0)


def boss_cuts(n):
    ang = HOLE_ANG[n]
    s_lo, s_hi = (Z_FOOT - OVERCUT) / CA, (BOSS_TOP + OVERCUT) / CA + OVERCUT
    bore = bore_pose(n) * Pos(0, 0, (s_lo + s_hi) / 2) * Cone(bore_r(s_lo), bore_r(s_hi), s_hi - s_lo)
    # first-layer chamfer at the bed face of the bore (round the axis point on the bed)
    s_b = Z_FOOT / CA
    rb = bore_r(s_b) / CA
    bore += Pos(*radial(ang, BORE_U + Z_FOOT * TAN), Z_FOOT + CHAMFER / 2) * Cone(rb + CHAMFER, rb, CHAMFER + EPS)
    # the hole (orifice): from the water space through ORIFICE_L of wall into the bore
    hole = Pos(*radial(ang, (TANK_R - OVERCUT + BORE_U) / 2), 0) * Rot(0, 0, ang) * Rot(0, 90, 0) * Cylinder(HOLE_D[n] / 2, BORE_U - TANK_R + OVERCUT)
    # free window for the jet through the boss's outer wall (rectangular: its 4.5 mm roof is a short bridge)
    win_u0 = BORE_U
    win = Pos(*radial(ang, (win_u0 + BOSS_U1 + OVERCUT) / 2), 0) * Rot(0, 0, ang) * Box(BOSS_U1 + OVERCUT - win_u0, WIN_W, WIN_H)
    dots = None
    for i in range(n):
        v = (i - (n - 1) / 2) * DOT_PITCH
        d = Pos(*radial(ang, BOSS_U1, v), DOT_Z) * Rot(0, 0, ang) * Rot(0, 90, 0) * Cylinder(DOT_D / 2, 2 * DOT_DEPTH)
        dots = d if dots is None else dots + d
    return bore + hole + win + dots


def inside_ribs():
    r = None
    for a in IRIB_ANG:
        u0, u1 = IRIB_IN_R, TANK_R + 0.5
        h = IRIB_TOP - (Z_FOOT + TANK_FLOOR) + 0.5
        b = Pos(*radial(a, (u0 + u1) / 2), Z_FOOT + TANK_FLOOR - 0.5 + h / 2) * Rot(0, 0, a) * Box(u1 - u0, IRIB_W, h)
        r = b if r is None else r + b
    return r


def notches():
    """two notches in the collar for the scale's legs, at +x and -x, centred on the leg's mid-plane"""
    yc = BACK_Y - LEG_T / 2
    w = LEG_T + 2 * LEG_CLR
    h = Z_RIM - NOTCH_FLOOR + OVERCUT
    n = None
    for s in (1, -1):
        b = Pos(s * (COLLAR_R + TANK_WALL / 2), yc, NOTCH_FLOOR + h / 2) * Box(TANK_WALL + 2 * OVERCUT, w, h)
        n = b if n is None else n + b
    return n


def foot():
    zc = Z_FOOT + BAR_H / 2
    L = FOOT_X1 - FOOT_X0
    xm = (FOOT_X0 + FOOT_X1) / 2
    f = Pos(xm, FOOT_HALF_Y - BAR_W / 2, zc) * Box(L, BAR_W, BAR_H)
    f += Pos(xm, -FOOT_HALF_Y + BAR_W / 2, zc) * Box(L, BAR_W, BAR_H)
    f += Pos(FOOT_X0 + BAR_W / 2, 0, zc) * Box(BAR_W, 2 * FOOT_HALF_Y, BAR_H)
    f += Pos(FOOT_X1 - BAR_W / 2, 0, zc) * Box(BAR_W, 2 * FOOT_HALF_Y, BAR_H)
    # spine from the tank to the first rib's cross bar: ties the tank to the bottle ribs
    xs0, xs1 = TANK_R, rib_x()[0]
    f += Pos((xs0 + xs1) / 2, 0, zc) * Box(xs1 - xs0, BAR_W, BAR_H)
    for xr in rib_x():
        f += Pos(xr, 0, zc) * Box(BAR_W, 2 * FOOT_HALF_Y, BAR_H)              # cross bar under the rib, full width
        rib = Pos(xr, 0, Z_FOOT + RIB_H / 2) * Box(RIB_T, RIB_L, RIB_H)
        rib -= Pos(xr, 0, Z_FOOT + RIB_H - RIB_MARK_D / 2 + EPS) * Box(RIB_T + OVERCUT, RIB_MARK_W, RIB_MARK_D + 2 * EPS)
        f += rib
    return f


def rib_x():
    return (BOTTLE_X - RIB_GAP / 2, BOTTLE_X + RIB_GAP / 2)


def tank():
    t = tank_outside()
    for n in HOLE_D:
        t += boss(n)
    t += foot()
    t -= tank_inside()
    t += inside_ribs()
    for n in HOLE_D:
        t -= boss_cuts(n)
    t -= notches()
    return t


# ================================================================ scale
def line_z(h):
    return h + POINTER_UP


def scale():
    yc_leg = BACK_Y - LEG_T / 2
    # bridge (in the mast plane) and the slot block over the tank's axis
    s = Pos(0, yc_leg, BRIDGE_Z + BRIDGE_H / 2) * Box(2 * LEG_X1, LEG_T, BRIDGE_H)
    sb_x = SLOT_W / 2 + SLOT_WALL
    y_front = -SLOT_T / 2 - SLOT_WALL
    s += Pos(0, (y_front + BACK_Y) / 2, BRIDGE_Z + BRIDGE_H / 2) * Box(2 * sb_x, BACK_Y - y_front, BRIDGE_H)
    # legs: from the bridge down to the notch floor, and a tine outside the collar
    for sg in (1, -1):
        xl = sg * (LEG_X0 + LEG_X1) / 2
        s += Pos(xl, yc_leg, (NOTCH_FLOOR + BRIDGE_Z) / 2 + 0.25) * Box(LEG_X1 - LEG_X0, LEG_T, BRIDGE_Z - NOTCH_FLOOR + 0.5)
        xt = sg * (LEG_X1 - TINE_W / 2)
        s += Pos(xt, yc_leg, NOTCH_FLOOR - TINE_LEN / 2 + 0.25) * Box(TINE_W, LEG_T, TINE_LEN + 0.5)
    # mast
    z0 = BRIDGE_Z
    s += Pos((MAST_X0 + MAST_X1) / 2, MAST_Y0 + MAST_T / 2, (z0 + MAST_TOP) / 2) * Box(MAST_X1 - MAST_X0, MAST_T, MAST_TOP - z0)
    # windows where there is no line, number or stretch mark
    bands = sorted([(line_z(h) - SOLID_BAND, line_z(h) + SOLID_BAND) for h in LEVELS.values()])
    solid = [(BRIDGE_Z, BRIDGE_Z + BRIDGE_H + 2.0)] + bands + [(line_z(130) - SOLID_BAND, line_z(150) + SOLID_BAND),
                                                                 (line_z(60) - SOLID_BAND, line_z(80) + SOLID_BAND), (MAST_TOP - 3, MAST_TOP)]
    solid.sort()
    merged = []
    for a, b in solid:
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    for (a0, a1), (b0, b1) in zip(merged, merged[1:]):
        if b0 - a1 >= 8.0:
            s -= Pos((MAST_X0 + MAST_X1) / 2, MAST_Y0 + MAST_T / 2, (a1 + b0) / 2) * Box(MAST_X1 - MAST_X0 - 2 * WIN_RAIL, MAST_T + 1, b0 - a1)
    # the slot through the bridge (free fit)
    s -= Pos(0, 0, BRIDGE_Z + BRIDGE_H / 2) * Box(SLOT_W, SLOT_T, BRIDGE_H + 2 * OVERCUT)
    s -= scale_marks()
    return s


def _face(sk, x, z):
    """place a sketch (built in XY) on the mast's front face at (x, z), cutting 0.6 mm into it"""
    pl = Plane(origin=(x, MAST_Y0, z), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return extrude(pl * sk, amount=CUT, both=True)


def scale_marks():
    from build123d import Rectangle, Polygon, Align
    w = MAST_X1 - MAST_X0
    m = None
    def add(t):
        nonlocal m
        m = t if m is None else m + t
    for k, h in LEVELS.items():
        z = line_z(h)
        add(_face(Rectangle(w + 2, LINE_W), (MAST_X0 + MAST_X1) / 2, z))
        if k == "fill":
            # the Fill line: a triangle pointing at it (no words on printed parts; design/L10N.md)
            tri = Polygon((0, 0), (-5.0, 2.6), (-5.0, -2.6), align=None)
            add(_face(tri, -PTR_W / 2 - 1.2, z + LINE_W / 2 + 3.2))
        else:
            add(_face(stroke_text(k, height=NUM_H, align=(Align.MAX, Align.CENTER)), -PTR_W / 2 - 1.5, z + LINE_W / 2 + NUM_H / 2 + NUM_GAP))
    for k, (h0, h1) in STRETCH.items():
        z0, z1 = line_z(h1), line_z(h0)
        xb = PTR_W / 2 + 1.2
        add(_face(Rectangle(LINE_W, z1 - z0), xb + LINE_W / 2, (z0 + z1) / 2))      # bracket bar beside the stretch
        add(_face(stroke_text(k, height=NUM_H, align=(Align.MIN, Align.CENTER)), xb + LINE_W + 1.0, (z0 + z1) / 2))
    return m


# ================================================================ float and pointer
def float_part():
    f = Cylinder(FLOAT_D / 2, FLOAT_H, align=None)   # z from 0 to FLOAT_H in float coordinates (bottom on the bed)
    f -= Cone(FLOAT_D / 2 + CHAMFER, FLOAT_D / 2, CHAMFER, align=None) - Cylinder(FLOAT_D / 2 - EPS, CHAMFER, align=None)
    pw, pt = PTR_W + 2 * FLOAT_POCKET_CLR, PTR_T + 2 * FLOAT_POCKET_CLR
    f -= Pos(0, 0, FLOAT_H - FLOAT_POCKET_DEPTH / 2 + OVERCUT / 2) * Box(pw, pt, FLOAT_POCKET_DEPTH + OVERCUT)
    return f


def float_mass(f=None):
    """printed grams with the print-notes settings (5 loops, 5 top / bottom layers, stock 15 % infill): solid shell + sparse core"""
    f = f or float_part()
    from build123d import Align
    core = Pos(0, 0, FLOAT_SHELL_TB) * Cylinder(FLOAT_D / 2 - FLOAT_SHELL_SIDE, FLOAT_H - 2 * FLOAT_SHELL_TB,
                                                align=(Align.CENTER, Align.CENTER, Align.MIN))
    pocket_wall = Pos(0, 0, FLOAT_H - FLOAT_POCKET_DEPTH - FLOAT_SHELL_TB) * Box(
        PTR_W + 2 * FLOAT_POCKET_CLR + 2 * FLOAT_SHELL_SIDE, PTR_T + 2 * FLOAT_POCKET_CLR + 2 * FLOAT_SHELL_SIDE, FLOAT_H,
        align=(Align.CENTER, Align.CENTER, Align.MIN))
    core = core - pocket_wall
    vs, vc = f.volume, core.volume
    return PLA * (vs - vc * (1 - FLOAT_INFILL))


def pointer_part(length):
    """pointer in assembly orientation, bottom end at z = 0; chamfered bottom edges (they enter the float's pocket)"""
    p = Pos(0, 0, length / 2) * Box(PTR_W, PTR_T, length)
    for sx in (1, -1):
        p -= Pos(sx * PTR_W / 2, 0, 0) * Rot(0, 45, 0) * Box(CHAMFER * 1.414, PTR_T + 1, CHAMFER * 1.414)
    return p


def pointer_mass(length):
    return PLA * pointer_part(length).volume       # 2.2 mm strip: all perimeters, solid


def draft_and_length():
    """the float's draft depends on the pointer's mass and the pointer's length on the draft: two passes"""
    fm = float_mass()
    slot_bottom = FLOAT_H - FLOAT_POCKET_DEPTH
    L = POINTER_UP + 8.0 - slot_bottom
    for _ in range(4):
        d = (fm + pointer_mass(L)) / WATER / (math.pi * (FLOAT_D / 2) ** 2)
        L = POINTER_UP + d - slot_bottom
    return d, L, fm, pointer_mass(L)


# ================================================================ stopper
def stopper():
    """in its own frame: the axis is z, s = 0 where the bore's axis crosses z = 0; tapered pin from S_TIP to S_BT (the bore's
    own taper: it seals all along), a thinner neck to S_TOP, then the grip tab, which points outwards (+x)"""
    pin = Pos(0, 0, (S_TIP + S_BT) / 2) * Cone(bore_r(S_TIP), bore_r(S_BT), S_BT - S_TIP)
    pin -= Pos(0, 0, S_TIP + CHAMFER / 2 - EPS / 10) * (Cylinder(bore_r(S_TIP) + OVERCUT, CHAMFER) -
                                                    Cone(bore_r(S_TIP) - CHAMFER, bore_r(S_TIP), CHAMFER))
    pin += stopper_neck()
    r_neck = bore_r(S_BT) - STOP_NECK_IN
    tab = Pos(STOP_TAB_L / 2 - r_neck, 0, S_TOP + STOP_TAB_T / 2) * Box(STOP_TAB_L, STOP_TAB_W, STOP_TAB_T)
    return pin + tab


def stopper_neck():
    """thinner neck above the taper; the step is a cone (40 degrees from the axis), so it prints without an overhang"""
    r0, r1 = bore_r(S_BT), bore_r(S_BT) - STOP_NECK_IN
    step = STOP_NECK_IN / math.tan(math.radians(NECK_STEP_DEG))
    neck = Pos(0, 0, S_BT + step / 2) * Cone(r0, r1, step + EPS)
    return neck + Pos(0, 0, (S_BT + step + S_TOP) / 2) * Cylinder(r1, S_TOP - S_BT - step + EPS)


def stopper_upper():
    """the neck and tab only (to check that the tab never lands on the boss before the taper seats)"""
    r_neck = bore_r(S_BT) - STOP_NECK_IN
    step = STOP_NECK_IN / math.tan(math.radians(NECK_STEP_DEG))
    up = Pos(0, 0, (S_BT + step + S_TOP) / 2) * Cylinder(r_neck, S_TOP - S_BT - step + EPS)
    return up + Pos(STOP_TAB_L / 2 - r_neck, 0, S_TOP + STOP_TAB_T / 2) * Box(STOP_TAB_L, STOP_TAB_W, STOP_TAB_T)


def stopper_in(n, ds=0.0):
    """the stopper seated in hole n's bore, moved ds along the axis (a printed size off by its tolerance)"""
    return bore_pose(n) * Pos(0, 0, ds) * stopper()


# ================================================================ print poses (assembly -> print)
def to_print(name, shape):
    if name == "tank":
        return shape
    if name == "scale":     # back face on the bed, lines up
        return Pos(0, 0, BACK_Y) * Rot(-90, 0, 0) * shape
    if name == "pointer":   # lying on its wide face
        return Pos(0, 0, PTR_T / 2) * Rot(90, 0, 0) * shape
    if name == "float":
        return shape
    if name == "stopper":   # tab on the bed, pin up
        return Pos(0, 0, S_TOP + STOP_TAB_T) * Rot(180, 0, 0) * shape
    raise KeyError(name)


PRINT_FACE = {"tank": "underside of the tank, the bosses and the foot on the bed (upright)",
              "scale": "back face of the mast, bridge and legs on the bed; lines and numbers up",
              "float": "flat bottom on the bed, pocket up",
              "pointer": "lying on its 6 mm wide face",
              "stopper": "grip tab flat on the bed, tapered pin pointing up"}


def build():
    d, L, fm, pm = draft_and_length()
    parts = {"tank": tank(), "scale": scale(), "float": float_part(), "pointer": pointer_part(L), "stopper": stopper()}
    return parts, {"draft": d, "pointer_len": L, "float_g": fm, "pointer_g": pm}


def assembly_checks():
    """every assert of the stage 2A brief section 2 (in ms_2_checks.py), on the parts this module exports"""
    import ms_2_checks
    parts, info = build()
    return ms_2_checks.assembly_checks(parts, info)


if __name__ == "__main__":
    import ms_2_checks
    parts, info = build()
    res = ms_2_checks.assembly_checks(parts, info)
    for n, s in parts.items():
        export_part(to_print(n, s), OUT, n)
    ms_2_checks.write_outputs(parts, info, res)
    print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in info.items()}))
    print("assembly_checks: all passed")
