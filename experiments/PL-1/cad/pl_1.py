#!/usr/bin/env python3
"""PL-1 Draw the Shake: base, arch, bob, lid. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-347: Science World BC "Make
your own seismograph", California Academy of Sciences "Measuring earthquakes", read for understanding only): no
geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/PL-1/cad/pl_1.py

Use frame (assembly): z up from the table (base underside at z = 0); x = the shake direction (grip to grip, the child
holds the grips at -x and +x); y = the strip direction (the grown-up pulls the strip towards +y); -y = the child's
side of the arch (the face with the hang lines).
- base: open ladder 168 x 76. A 62 mm deck in the middle carries the 50 mm paper strip (deck top = paper, z = 2.4; two lightening windows beside the pen line); two
  paper guides at each strip end (walls with a 51-degree lip over each strip edge, 1.0 mm slot); two rails; two blind
  sockets for the arch feet; an end grip at each end with a cut double arrow (shake this way).
- arch: printed flat, 140 wide, 168 tall, 4 thick, 120 mm inside, legs 10 wide with lightening slots. Two string holes through the top beam, 57 mm apart
  (one above each ear of the bob); a hang line with a pointer cut on the front face of each leg.
- bob: cup 45 mm across, 32 tall; a central tube (bore 15.5 for a marker 13-15 mm; thinner markers 8-13 mm get a few
  turns of tape) that rises 20 mm above the rim as a slit collar closed by a rubber band; two ears with vertical string
  holes; a snap bead round the rim; a top line cut inside the wall (coins stay under it).
- lid: push-on cap 48.7 mm across with a snap bead (it clicks), a centre hole for the collar and a nail tab.
Judgement call: the bob hangs on two parallel strings (one from each ear, up through a hole in the arch beam, the
string running along the back of the beam between the holes) instead of one string in a notch. A felt-tip stands
up to 145 mm tall through the bob; one string to a single notch would meet the marker. Two parallel strings leave the
middle free, keep the pen upright while it swings, and the swing time is set by the string length from the ear to the
beam hole (120 mm), as in the model. The stage-1 notches 1-4 are dropped (contract updated).
Judgement call: the stage-1 "fill line" becomes a top line (coins stand on edge round the tube and stay under it);
the dose is "about 50 g" (count or scale), because coins too big to lie flat in the 11 mm ring stand on edge.
"""
import json
import math
import os
import random
import sys

from build123d import (Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rot, Vector, chamfer, extrude, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "PL-1"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------------------------------------------------------- household items (not printed)
STRIP_W = 50.0            # paper strip width (contract strip_w)
PAPER_T = (0.08, 0.12)    # printer paper, thin to thick, mm (household assumption; not measured)
MARKER_D = (8.0, 15.0)    # felt-tip body, mm across (contract); 8-13 mm get tape round them
MARKER_L = (110.0, 145.0) # felt-tip length without cap, mm (household assumption; not measured)
STRING_D = (1.0, 2.5)     # string, mm across (household assumption)
COIN_D = (15.0, 27.0)     # coins, mm across (household; 2-euro 25.75, US quarter 24.3; assumed range)
COIN_T = 2.2              # one coin, mm thick (typical; assumed)
GAP_CM = 2                # tape marks on the table, cm apart (contract gap)
STRING_CM = 50            # string, cm (contract string; stage 1 had 40, two parallel strings need about 43)
KNOT_MM = 60.0            # string used by one knot through an ear, with a tail (assumed)
COINS_G = 50              # coins in the bob, g (contract coins)
# ---------------------------------------------------------------- general
BED_CH = 0.4              # first-layer chamfer on bed edges and on bores that reach the bed
MARK_D = 0.6              # cut depth of every mark
# ---------------------------------------------------------------- base
BASE_L, BASE_W = 168.0, 76.0
DECK_T = 2.4              # deck thickness = paper height above the table
DECK_X = 31.0             # deck half-length in x (strip 50 mm + guides)
RAIL_W, RAIL_H = 6.0, 4.0
BAR_W = 6.0               # cross bar under each socket (x)
STRIP_CLEAR = 0.5         # free fit, strip edge to guide wall, each side (strip 50 -> channel 51)
GUIDE_SLOT_H = 1.0        # free fit: slot under the lip at the wall, for paper 0.08-0.12 (adjustable: a strip that sticks is cut 1 mm narrower)
GUIDE_T, GUIDE_L, GUIDE_H = 4.0, 9.0, 5.0   # wall thickness (x), length (y), height above the deck
LIP = 2.5                 # lip reach over the strip edge
LIP_RISE = 1.25           # underside rises 1.25 mm per mm of reach (51 degrees from the bed: no support)
FLANK = 1.6               # bead, ridge and groove flanks: axial half-width per mm of radial depth (32 degrees off vertical)
GUIDE_Y = BASE_W / 2 - GUIDE_L / 2           # guide centre, y (at both strip ends)
GRIP_W, GRIP_H = 8.0, 10.0
DECK_WIN = (44.0, 22.0, 6.0)   # deck lightening windows: x, y, y-start from the pen line (pen line and guides stay solid)
ARROW_L, ARROW_W = 6.5, 6.0                   # double arrow on each grip top (shake direction)
# ---- arch sockets (location fit +0.15..+0.25; adjustable: one turn of tape round a loose foot)
LEG_W, ARCH_T = 10.0, 4.0  # arch leg section (x, y)
SOCK_CLEAR = 0.2
SOCK_X, SOCK_Y = LEG_W + SOCK_CLEAR, ARCH_T + SOCK_CLEAR
SOCK_FLOOR = 2.0          # socket floor above the table
BOSS_H = 14.0             # socket 12 mm deep
BOSS_WALL = 1.6           # load-bearing socket walls
ARCH_IN = 120.0           # inside width of the arch
LEG_XC = ARCH_IN / 2 + LEG_W / 2             # 66
FOOT_CH = 0.6             # lead-in chamfer on the foot end
# ---------------------------------------------------------------- bob (cup frame: cup bottom at z = 0)
CUP_OD, CUP_H = 45.0, 32.0
CUP_WALL, CUP_FLOOR = 1.6, 1.6
CUP_R = CUP_OD / 2
BORE_D = 15.5             # bought object: marker up to 15.0 -> +0.5 (free; the rubber band closes the collar)
TUBE_WALL = 1.6
TUBE_OD = BORE_D + 2 * TUBE_WALL               # 18.7
COLLAR_UP = 20.0          # collar above the cup rim
COLLAR_TOP = CUP_H + COLLAR_UP                 # 52
SLIT_W, SLIT_N = 1.2, 4
LID_T = 2.0
SLIT_L = COLLAR_TOP - (CUP_H + LID_T) - 0.5    # slits start just above the lid
RIDGE = 0.6               # band stop ridge at the collar top (45-degree flanks)
RIDGE_Z = COLLAR_TOP - 2.0
EAR_X = 28.5              # ear hole centre from the bob axis
EAR_IN, EAR_OUT, EAR_W = CUP_R - 1.5, 32.0, 6.0
EAR_TOP = 21.5            # string leaves the ear here (cup frame); under the lid skirt (cup z >= 24)
EAR_HOLE = 3.0            # free for string 1.0-2.5 (+0.5)
EAR_THK = 7.0             # ear block height above the 45-degree gusset
TOP_LINE_Z = 29.0         # top line inside the wall: coins stay under it (coin on edge 27 mm + floor 1.6 = 28.6)
TOP_LINE_D = 0.6
CUP_BEAD = 0.25           # snap bead on the cup (radial, 45-degree flanks)
CUP_BEAD_Z = CUP_H - 3.6
# ---------------------------------------------------------------- lid (snap: interference fit, hoop strain along layers)
LID_CLEAR = 0.25          # skirt inside radius over the cup (location)
LID_WALL = 1.6
SKIRT_H = 8.0
LID_BEAD = 0.25
LID_BEAD_Z = 4.6          # lid bead centre below the cup rim when seated
LID_HOLE_D = TUBE_OD + 0.8   # free fit round the collar (+0.4 a side)
LID_R_OUT = CUP_R + LID_CLEAR + LID_WALL
TAB_L, TAB_W = 5.0, 10.0  # nail tab past the skirt
# ---------------------------------------------------------------- heights (use frame)
L_STRING = 120.0          # ear top to the top of the beam hole (the model's L; one swing 0.70 s)
STICK_OUT = 20.75         # marker below the cup bottom at the nominal hang (marker slides: any 5-40)
Z_PAPER = DECK_T
Z_CUP0 = Z_PAPER + STICK_OUT                   # cup bottom, nominal hang
Z_EAR_TOP = Z_CUP0 + EAR_TOP                   # 45.25
Z_PIVOT = Z_EAR_TOP + L_STRING                 # top of the beam holes, 165.25
BEAM_HOLE_D = 3.5         # free for string 1.0-2.5
Z_BEAM_HOLE = Z_PIVOT - BEAM_HOLE_D / 2
BEAM_H = 14.0
Z_BEAM_TOP = Z_BEAM_HOLE + BEAM_H / 2
Z_BEAM_BOT = Z_BEAM_TOP - BEAM_H
ARCH_H = Z_BEAM_TOP - SOCK_FLOOR
GUSSET = 14.0
Z_HANG = Z_CUP0 + CUP_H + LID_T                 # hang line: level with the lid top at the nominal hang
HANG_LINE_W = 1.0
HANG_PTR = 4.0
LEG_WIN_W = 5.0           # lightening slot in each leg (walls 2.5 each side, load-bearing >= 1.6)
LEG_WIN_KEEP = 12.0       # solid leg kept round the foot top, the hang line and the gusset
SWING_X = 18.0            # largest bob travel either side the booklet expects (fast start 36 mm peak to peak)


def _try_chamfer(p, edges, d):
    try:
        return chamfer(edges, d)
    except Exception:
        return p


def _ring(r_in, z, depth, outward=True):
    """triangular ring (45-degree flanks) of radial depth `depth` on radius r_in at height z, revolved about Z"""
    if outward:
        pts = [(r_in - 0.05, z - FLANK * depth), (r_in + depth, z), (r_in - 0.05, z + FLANK * depth)]
    else:
        pts = [(r_in + 0.05, z - FLANK * depth), (r_in - depth, z), (r_in + 0.05, z + FLANK * depth)]
    return revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)


def _bed_cone(d):
    """first-layer chamfer cutter for a bore of diameter d that reaches the bed (z = 0)"""
    return Pos(0, 0, BED_CH / 2 - 0.01) * Cone(d / 2 + BED_CH + 0.01, d / 2 - 0.01, BED_CH + 0.02, align=(Align.CENTER, Align.CENTER, Align.CENTER))


def _arrow2(length, width):
    """double arrow along x, centred"""
    h, s = width / 2, 0.7
    hl = min(2.6, length / 3)
    pts = [(-length / 2, 0), (-length / 2 + hl, h), (-length / 2 + hl, s), (length / 2 - hl, s), (length / 2 - hl, h),
           (length / 2, 0), (length / 2 - hl, -h), (length / 2 - hl, -s), (-length / 2 + hl, -s), (-length / 2 + hl, -h)]
    return Polygon(*pts, align=None)


# ================================================================= parts
def base():
    b = Pos(0, 0, DECK_T / 2) * Box(2 * DECK_X, BASE_W, DECK_T)
    for s in (-1, 1):
        for t in (-1, 1):   # rails
            b = b + Pos(s * (DECK_X + BASE_L / 2) / 2 - s * 1, t * (BASE_W / 2 - RAIL_W / 2), RAIL_H / 2) * Box(BASE_L / 2 - DECK_X + 2, RAIL_W, RAIL_H)
        bx = SOCK_X + 2 * BOSS_WALL
        b = b + Pos(s * LEG_XC, 0, RAIL_H / 2) * Box(BAR_W, BASE_W, RAIL_H)              # cross bar under the socket
        b = b + Pos(s * LEG_XC, 0, BOSS_H / 2) * Box(bx, SOCK_Y + 2 * BOSS_WALL, BOSS_H)  # socket boss
        b = b + Pos(s * (BASE_L / 2 - GRIP_W / 2), 0, GRIP_H / 2) * Box(GRIP_W, BASE_W, GRIP_H)   # end grip
        for t in (-1, 1):   # paper guides: wall + 45-degree lip
            xw = STRIP_W / 2 + STRIP_CLEAR
            b = b + Pos(s * (xw + GUIDE_T / 2), t * GUIDE_Y, DECK_T + GUIDE_H / 2) * Box(GUIDE_T, GUIDE_L, GUIDE_H)
            z0, z1 = DECK_T + GUIDE_SLOT_H, DECK_T + GUIDE_H
            prof = [(s * xw, z0), (s * (xw - LIP), z0 + LIP * LIP_RISE), (s * (xw - LIP), z1), (s * (xw + 0.1), z1), (s * (xw + 0.1), z0)]
            if s < 0:
                prof = prof[::-1]
            lip = Pos(0, t * GUIDE_Y, 0) * extrude(Plane.XZ * Polygon(*prof, align=None), GUIDE_L / 2, both=True)
            b = b + lip
    for t in (-1, 1):   # deck windows (shrink pass), clear of the pen line and of the guides
        b = b - Pos(0, t * (DECK_WIN[2] + DECK_WIN[1] / 2), DECK_T / 2) * Box(DECK_WIN[0], DECK_WIN[1], DECK_T + 2)
    b = _try_chamfer(b, b.edges().group_by(Axis.Z)[0], BED_CH)
    for s in (-1, 1):
        b = b - Pos(s * LEG_XC, 0, SOCK_FLOOR + BOSS_H / 2) * Box(SOCK_X, SOCK_Y, BOSS_H)
        b = b - Pos(s * (BASE_L / 2 - GRIP_W / 2), 0, GRIP_H) * extrude(Rot(0, 0, 0) * _arrow2(ARROW_L, ARROW_W), MARK_D, both=True)
    return b


def arch_print():
    """print frame: X = use x, Y = use z - SOCK_FLOOR (feet at Y = 0), Z = thickness (top face = front face, -y in use)."""
    a = None
    for s in (-1, 1):
        leg = Pos(s * LEG_XC, ARCH_H / 2, ARCH_T / 2) * Box(LEG_W, ARCH_H, ARCH_T)
        a = leg if a is None else a + leg
        gus = Polygon((s * ARCH_IN / 2, ARCH_H - BEAM_H), (s * (ARCH_IN / 2 - GUSSET), ARCH_H - BEAM_H),
                      (s * ARCH_IN / 2, ARCH_H - BEAM_H - GUSSET), align=None)
        a = a + Pos(0, 0, ARCH_T / 2) * extrude(gus, ARCH_T / 2, both=True)
    a = a + Pos(0, ARCH_H - BEAM_H / 2, ARCH_T / 2) * Box(ARCH_IN + 2 * LEG_W, BEAM_H, ARCH_T)
    yh = Z_HANG - SOCK_FLOOR
    for s in (-1, 1):   # leg slots (shrink pass): solid round the socket top, the hang line and the gusset
        for y0, y1 in ((BOSS_H - SOCK_FLOOR + LEG_WIN_KEEP / 2, yh - LEG_WIN_KEEP), (yh + LEG_WIN_KEEP, ARCH_H - BEAM_H - GUSSET - LEG_WIN_KEEP / 2)):
            a = a - Pos(s * LEG_XC, (y0 + y1) / 2, ARCH_T / 2) * Box(LEG_WIN_W, y1 - y0, ARCH_T + 2)
    a = _try_chamfer(a, a.edges().group_by(Axis.Z)[0], BED_CH)
    a = _try_chamfer(a, [e for e in a.edges().group_by(Axis.Y)[0] if e.center().Z > BED_CH], FOOT_CH)   # foot lead-in
    for s in (-1, 1):
        hole = Pos(s * EAR_X, Z_BEAM_HOLE - SOCK_FLOOR, ARCH_T / 2) * Cylinder(BEAM_HOLE_D / 2, ARCH_T + 2)
        a = a - hole
        a = a - Pos(s * EAR_X, Z_BEAM_HOLE - SOCK_FLOOR, 0) * _bed_cone(BEAM_HOLE_D)
        yh = Z_HANG - SOCK_FLOOR   # hang line across the leg front face + a pointer towards the bob
        a = a - Pos(s * LEG_XC, yh, ARCH_T) * Box(LEG_W + 0.02, HANG_LINE_W, 2 * MARK_D)
        ptr = Polygon((s * (ARCH_IN / 2 + 0.6), yh), (s * (ARCH_IN / 2 + 0.6 + HANG_PTR), yh + HANG_PTR / 2),
                      (s * (ARCH_IN / 2 + 0.6 + HANG_PTR), yh - HANG_PTR / 2), align=None)
        a = a - Pos(0, 0, ARCH_T) * extrude(ptr, MARK_D, both=True)
    return a


def arch_use():
    return Pos(0, ARCH_T / 2, SOCK_FLOOR) * Rot(90, 0, 0) * arch_print()


def bob():
    c = Pos(0, 0, CUP_H / 2) * Cylinder(CUP_R, CUP_H)
    c = c - Pos(0, 0, CUP_FLOOR + CUP_H / 2) * Cylinder(CUP_R - CUP_WALL, CUP_H)
    c = c + Pos(0, 0, COLLAR_TOP / 2) * Cylinder(TUBE_OD / 2, COLLAR_TOP)
    c = c + _ring(CUP_R, CUP_BEAD_Z, CUP_BEAD)
    c = c + _ring(TUBE_OD / 2, RIDGE_Z, RIDGE)
    for s in (-1, 1):   # ears with a 45-degree gusset under them
        z1 = EAR_TOP
        z0 = z1 - EAR_THK
        zg = z0 - (EAR_OUT - EAR_IN) * 1.05
        prof = [(s * EAR_IN, zg), (s * EAR_OUT, z0), (s * EAR_OUT, z1), (s * EAR_IN, z1)]
        if s < 0:
            prof = prof[::-1]
        c = c + extrude(Plane.XZ * Polygon(*prof, align=None), EAR_W / 2, both=True)
    c = _try_chamfer(c, [e for e in c.edges().group_by(Axis.Z)[0] if e.center().X ** 2 + e.center().Y ** 2 < 1 or abs(e.center().Y) > EAR_W / 2], BED_CH)
    c = c - Pos(0, 0, COLLAR_TOP / 2) * Cylinder(BORE_D / 2, COLLAR_TOP + 2)
    c = c - _bed_cone(BORE_D)
    for k in range(SLIT_N):
        ang = 45 + k * 360 / SLIT_N
        c = c - Pos(0, 0, COLLAR_TOP - SLIT_L / 2 + 0.5) * Rot(0, 0, ang) * Pos(TUBE_OD / 2, 0, 0) * Box(TUBE_OD, SLIT_W, SLIT_L + 1)
    for s in (-1, 1):
        c = c - Pos(s * EAR_X, 0, EAR_TOP / 2) * Cylinder(EAR_HOLE / 2, EAR_TOP + 2)
    c = c - _ring(CUP_R - CUP_WALL, TOP_LINE_Z, TOP_LINE_D)   # top line groove inside the wall (outward cut)
    return c


def lid_print():
    """print frame: lid top on the bed (z = 0), skirt up; z = depth below the top face."""
    r_in = CUP_R + LID_CLEAR
    l = Pos(0, 0, (LID_T + SKIRT_H) / 2) * Cylinder(LID_R_OUT, LID_T + SKIRT_H)
    l = l + Pos(0, LID_R_OUT + TAB_L / 2 - 1, LID_T / 2) * Box(TAB_W, TAB_L + 2, LID_T)
    l = l - Pos(0, 0, LID_T + SKIRT_H / 2 + 0.5) * Cylinder(r_in, SKIRT_H + 1)
    l = l + _ring(r_in, LID_T + LID_BEAD_Z, LID_BEAD, outward=False)
    l = _try_chamfer(l, [e for e in l.edges().group_by(Axis.Z)[0]], BED_CH)
    l = l - Pos(0, 0, LID_T / 2) * Cylinder(LID_HOLE_D / 2, LID_T + 2)
    l = l - _bed_cone(LID_HOLE_D)
    return l


def bob_use(dx=0.0):
    rise = L_STRING - math.sqrt(L_STRING ** 2 - dx ** 2)
    return Pos(dx, 0, Z_CUP0 + rise) * bob()


def lid_use(dx=0.0):
    rise = L_STRING - math.sqrt(L_STRING ** 2 - dx ** 2)
    return Pos(dx, 0, Z_CUP0 + rise + CUP_H + LID_T) * Rot(180, 0, 0) * lid_print()


def marker_use(dx=0.0, d=MARKER_D[1], length=MARKER_L[1]):
    rise = L_STRING - math.sqrt(L_STRING ** 2 - dx ** 2)
    return Pos(dx, 0, Z_PAPER + rise + 0.2 + length / 2) * Cylinder(d / 2, length)


# ================================================================= checks
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def assembly_checks(bs, ar, bb, ld):
    R = {}
    b = bs.bounding_box()
    R["base_mm"] = [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
    ab = ar.bounding_box()
    R["arch_print_mm"] = [round(ab.size.X, 2), round(ab.size.Y, 2), round(ab.size.Z, 2)]
    # 1. fits, nominal and +-0.15
    fits = {"socket_x": (SOCK_X, LEG_W), "socket_y": (SOCK_Y, ARCH_T),
            "lid_hole_on_collar": (LID_HOLE_D, TUBE_OD),
            "bore_on_marker_15": (BORE_D, MARKER_D[1]),
            "ear_hole_on_string": (EAR_HOLE, STRING_D[1]), "beam_hole_on_string": (BEAM_HOLE_D, STRING_D[1]),
            "strip_channel": (STRIP_W + 2 * STRIP_CLEAR, STRIP_W), "guide_slot_on_paper": (GUIDE_SLOT_H, PAPER_T[1])}
    R["fits"] = {}
    for k, (o, m) in fits.items():
        cl = [round(o - m + d, 2) for d in (-0.15, 0.0, 0.15)]
        R["fits"][k] = {"opening": round(o, 2), "mating": m, "clearance_at_-0.15/0/+0.15": cl}
        assert o - m >= 0.15 - 1e-9, k
    inter = CUP_BEAD + LID_BEAD - LID_CLEAR
    R["fits"]["lid_snap_interference_radial"] = [round(inter + d, 2) for d in (-0.15, 0.0, 0.15)]
    assert inter - 0.15 >= 0.05, "lid must still click at -0.15"
    # 2. holes on the exported solids
    for s in (-1, 1):
        assert not bs.is_inside(Vector(s * LEG_XC, 0, SOCK_FLOOR + 3)) and bs.is_inside(Vector(s * LEG_XC, 0, SOCK_FLOOR / 2)), "socket open, floor solid"
        assert not ar.is_inside(Vector(s * EAR_X, Z_BEAM_HOLE - SOCK_FLOOR, ARCH_T / 2)), "beam hole through"
        assert ar.is_inside(Vector(s * EAR_X, Z_BEAM_HOLE - SOCK_FLOOR + BEAM_HOLE_D / 2 + 1.0, ARCH_T / 2)), "beam over the hole (string retained)"
        assert not bb.is_inside(Vector(s * EAR_X, 0, EAR_TOP - 2)), "ear hole through"
        assert bb.is_inside(Vector(s * (EAR_X + EAR_HOLE / 2 + 0.8), 0, EAR_TOP - 2)), "ear wall round the hole (string retained)"
        assert not bs.is_inside(Vector(s * (STRIP_W / 2 + STRIP_CLEAR - 0.3), GUIDE_Y, DECK_T + GUIDE_SLOT_H / 2)), "guide slot open"
        assert bs.is_inside(Vector(s * (STRIP_W / 2 + STRIP_CLEAR - 0.3), GUIDE_Y, DECK_T + GUIDE_SLOT_H + 1.0)), "guide lip over the strip edge"
    assert not bb.is_inside(Vector(0, 0, 10)) and not bb.is_inside(Vector(0, 0, COLLAR_TOP - 1)), "marker bore through"
    assert bb.is_inside(Vector(0, CUP_R - CUP_WALL - 1.0 + 0.5, 0.8)), "floor solid"
    assert not bb.is_inside(Vector(CUP_R - CUP_WALL + TOP_LINE_D / 2, 0, TOP_LINE_Z)), "top line cut"
    assert not ld.is_inside(Vector(0, 0, LID_T / 2)), "lid hole"
    assert bs.is_inside(Vector(0, 0, DECK_T / 2)) and not bs.is_inside(Vector(0, 0, DECK_T + 0.5)), "deck under the pen, free above"
    # 3. posed assembly: at rest, swung +-SWING_X; marker largest
    A = arch_use()
    inter_v = {"base&arch": (bs & A).volume}
    for dx in (-SWING_X, 0.0, SWING_X):
        bu, lu, mk = bob_use(dx), lid_use(dx), marker_use(dx)
        inter_v[f"bob{dx:+.0f}&arch"] = (bu & A).volume
        inter_v[f"bob{dx:+.0f}&base"] = (bu & bs).volume
        inter_v[f"lid{dx:+.0f}&arch"] = (lu & A).volume
        inter_v[f"lid{dx:+.0f}&bob"] = (lu & bu).volume
        inter_v[f"marker{dx:+.0f}&arch"] = (mk & A).volume
        inter_v[f"marker{dx:+.0f}&base"] = (mk & bs).volume
        for s in (-1, 1):   # the strings: ear top straight up to the beam hole
            z0 = Z_EAR_TOP + (L_STRING - math.sqrt(L_STRING ** 2 - dx ** 2))
            ln = math.hypot(dx, Z_PIVOT - z0)
            st = Pos(s * EAR_X + dx / 2, 0, (z0 + Z_PIVOT) / 2) * Rot(0, -math.degrees(math.atan2(dx, Z_PIVOT - z0)), 0) * Cylinder(STRING_D[1] / 2, ln - 4)
            inter_v[f"string{s:+d}{dx:+.0f}&lid"] = (st & lu).volume
            inter_v[f"string{s:+d}{dx:+.0f}&marker"] = (st & mk).volume
    bad = {k: round(v, 3) for k, v in inter_v.items() if v > 1.0}
    assert not bad, bad
    R["posed_max_overlap_mm3"] = round(max(inter_v.values()), 4)
    R["marker_top_to_beam_mm"] = round(Z_BEAM_BOT - (Z_PAPER + MARKER_L[1] + (L_STRING - math.sqrt(L_STRING ** 2 - SWING_X ** 2))), 2)
    assert R["marker_top_to_beam_mm"] >= 2.0
    R["bob_to_leg_at_swing_mm"] = round(ARCH_IN / 2 - SWING_X - EAR_OUT, 2)
    assert R["bob_to_leg_at_swing_mm"] >= 5
    R["bob_bottom_above_guides_mm"] = round(Z_CUP0 - (DECK_T + GUIDE_H), 2)
    # 4. snaps and springs
    r_sk = CUP_R + LID_CLEAR + LID_WALL / 2
    e_lid = (inter + 0.15) / r_sk                       # hoop strain, along layers, worst tolerance
    finger_y = (BORE_D - 13.0) / 2 + 0.15             # collar closes on a 13 mm marker
    e_col = strain(TUBE_WALL, finger_y, SLIT_L)       # fingers stand upright in print: across layers
    R["strain_lid_hoop_pct"] = round(100 * e_lid, 2); R["strain_collar_pct"] = round(100 * e_col, 2)
    assert e_lid <= 0.03 and e_col <= 0.015
    R["undo"] = ("lid: peel the tape, a thumbnail under the tab, lever up (the bead rides over); arch: pull straight up "
                 "out of the sockets; collar: take the rubber band off, the marker slides out; strings: untie")
    # 5. what the booklet claims
    R["string_L_mm"] = L_STRING
    R["string_needed_cm"] = round((2 * L_STRING + 2 * EAR_X + 2 * ARCH_T + 2 * KNOT_MM) / 10, 1)   # ear to hole twice, along the back, two knots
    assert R["string_needed_cm"] <= STRING_CM
    R["stick_out_mm"] = STICK_OUT
    R["stick_out_range_mm"] = [5.0, round(COLLAR_TOP + STICK_OUT - 30.0, 1)]
    R["hang_line_z_mm"] = round(Z_HANG, 2)
    ann = math.pi * ((CUP_R - CUP_WALL) ** 2 - (TUBE_OD / 2) ** 2) * (TOP_LINE_Z - CUP_FLOOR)
    R["coin_space_cm3"] = round(ann / 1000, 1)
    # coins on edge round the tube: two-coin stack each side, plane distance and chord
    for D in COIN_D:
        d = TUBE_OD / 2 + 2 * COIN_T
        rr = math.hypot(d, D / 2)
        assert rr <= CUP_R - CUP_WALL, D
        assert D + CUP_FLOOR <= TOP_LINE_Z, D
    R["coins_fit"] = f"coins {COIN_D[0]}-{COIN_D[1]} mm stand on edge round the tube (two deep a side), under the top line"
    assert R["coin_space_cm3"] * 0.5 * 8.0 >= COINS_G, "about 50 g fits at half packing"
    R["arch_print_height_mm"] = round(ARCH_H, 2)
    # 6. household items
    R["marker_range"] = (f"15.0 mm: bore 15.5, the band closes the collar; 13-15 mm: collar strain <= {R['strain_collar_pct']} %; "
                         f"8-13 mm: a few turns of tape round the marker first; length {MARKER_L[0]}-{MARKER_L[1]} mm clears the beam")
    for L_m in MARKER_L:
        assert Z_PAPER + L_m > Z_CUP0 + COLLAR_TOP, "marker reaches through the collar"
    # 7. mass
    R["solid_g"] = {k: round(v.volume / 1000 * 1.24, 1) for k, v in {"base": bs, "arch": ar, "bob": bb, "bob_lid": ld}.items()}
    # 8. raised loads: sideways push (y, across the narrow base) that tips the whole shake-drawer
    m_print = 0.5 * sum(R["solid_g"].values())   # printed parts at about half their solid mass (model)
    m = (m_print + COINS_G + 10) / 1000          # + coins + a marker (10 g, assumed)
    arm = BASE_W / 2
    z_bob = Z_CUP0 + 14.0
    R["tip_push_N"] = {"at_bob_centre": round(m * 9.81 * arm / z_bob, 2), "at_beam_top": round(m * 9.81 * arm / Z_BEAM_TOP, 2),
                       "pivot_arm_mm": arm, "note": "model estimate, not bench-tested; the base is moved on the table, never lifted"}
    R["retention"] = ("bob: two strings through closed holes in the ears and in the beam (it cannot fall off a hook); "
                      "lid: snap bead + one turn of tape; arch: feet 12 mm deep in blind sockets; marker: slit collar + rubber band")
    return R


def oracle(R):
    import model as M   # experiments/PL-1/model.py, with the CAD string length
    p0 = {k: v["value"] for k, v in M.INPUTS.items()}
    p0.update({k: v["value"] for k, v in M.ASSUMPTIONS.items()})
    p0["L"] = L_STRING / 1000.0
    p0["strip"] = STRIP_W
    rng = random.Random(20261212)
    fs, ss, sw = [], [], []
    for _ in range(1500):
        p = dict(p0)
        for k, a in M.ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        fs.append(M.fast(p)); ss.append(M.slow(p)); sw.append(10 / M.swing_time(p))
    fs.sort(); ss.sort(); sw.sort()
    q = lambda a, f: a[int(f * (len(a) - 1))]
    fast, slow = M.fast(p0), M.slow(p0)
    return {
        "gap": GAP_CM, "strip_w": STRIP_W, "coins": COINS_G, "string": STRING_CM,
        "fast_rate": p0["f_fast"],
        "fast_lo": int(5 * math.floor(q(fs, .05) / 5)), "fast_hi": int(5 * math.ceil(q(fs, .95) / 5)),
        "slow_hi": int(math.ceil(q(ss, .95))),
        "swings10": round(10 / M.swing_time(p0)),
        "evidence": {"fast_mm_nominal": round(fast, 1), "slow_mm_nominal": round(slow, 1),
                     "fast_mm_p05_p95": [round(q(fs, .05), 1), round(q(fs, .95), 1)],
                     "slow_mm_p05_p95": [round(q(ss, .05), 1), round(q(ss, .95), 1)],
                     "own_swing_s": round(M.swing_time(p0), 2), "own_swings_per_s": round(1 / M.swing_time(p0), 2),
                     "swings10_p05_p95": [round(q(sw, .05), 1), round(q(sw, .95), 1)],
                     "fast_start_mm_nominal": round(M.run_pp(p0, p0["f_fast"], p0["gap"] / 2 * p0["reach_fast"], cycles=6.0), 1)},
        "string_L_mm": L_STRING, "string_L_from": "top of the ear hole to the top of the beam hole (two parallel strings)",
        "profile_fast": ["rest", "base shakes", "bob nearly still", "zigzag across the strip"],
        "profile_slow": ["rest", "base moves one way", "bob goes along", "almost straight line"],
        "note": "model estimate, not bench-tested (experiments/PL-1/model.py run with the CAD string length)",
    }


def features():
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "use frame: z up from the table, x = shake direction (grip to grip), y = strip direction (pulled towards +y), -y = child's side (hang lines)"}]
    for s, n in ((-1, "left"), (1, "right")):
        F.append({"part": "base", "feature": f"grip_{n}", "xyz": [s * (BASE_L / 2 - GRIP_W / 2), 0, GRIP_H], "face": "top, cut double arrow (shake this way)"})
        F.append({"part": "base", "feature": f"socket_{n}", "xyz": [s * LEG_XC, 0, BOSS_H], "face": "top of the socket boss"})
        for t, m in ((-1, "near"), (1, "far")):
            F.append({"part": "base", "feature": f"paper_guide_{n}_{m}", "xyz": [s * (STRIP_W / 2 + STRIP_CLEAR), t * GUIDE_Y, DECK_T + GUIDE_SLOT_H], "face": "lip over the strip edge"})
        F.append({"part": "arch", "feature": f"string_hole_{n}", "xyz": [s * EAR_X, 0, Z_BEAM_HOLE], "face": "through the top beam (front to back)"})
        F.append({"part": "arch", "feature": f"hang_line_{n}", "xyz": [s * LEG_XC, -ARCH_T / 2, Z_HANG], "face": "front face of the leg, line + pointer towards the bob"})
        F.append({"part": "arch", "feature": f"foot_{n}", "xyz": [s * LEG_XC, 0, SOCK_FLOOR], "face": "foot end in the socket"})
        F.append({"part": "bob", "feature": f"ear_hole_{n}", "xyz": [s * EAR_X, 0, Z_EAR_TOP], "face": "top of the ear, string goes up from here"})
    F.append({"part": "base", "feature": "deck_pen_point", "xyz": [0, 0, DECK_T], "face": "deck top under the pen (strip lies here)"})
    F.append({"part": "bob", "feature": "collar", "xyz": [0, 0, Z_CUP0 + COLLAR_TOP], "face": "slit collar top; rubber band below the ridge"})
    F.append({"part": "bob", "feature": "top_line", "xyz": [CUP_R - CUP_WALL, 0, Z_CUP0 + TOP_LINE_Z], "face": "inside the cup wall; coins stay under it"})
    F.append({"part": "bob", "feature": "marker_tip", "xyz": [0, 0, Z_PAPER], "face": "marker tip on the paper"})
    F.append({"part": "bob_lid", "feature": "tab", "xyz": [0, -(LID_R_OUT + TAB_L / 2), Z_HANG], "face": "nail tab; tape goes round the joint"})
    F.append({"part": "bob_lid", "feature": "lid_top", "xyz": [0, 0, Z_HANG], "face": "lid top = hang line height at the nominal hang"})
    F.append({"part": "arch", "feature": "beam_top", "xyz": [0, 0, Z_BEAM_TOP], "face": "top of the beam"})
    return F


SETTINGS = {"layer_mm": 0.2, "wall_loops": 2, "top_shell_layers": 5, "bottom_shell_layers": 3,
            "sparse_infill_pct": 15, "brim": False, "supports": False, "filament": "PLA, a light colour"}


def parts_json(shapes, R):
    def bb(s):
        b = s.bounding_box(); return [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
    return [
        {"id": "base", "name": "base", "qty": 1, "bbox_mm": bb(shapes["base"]), "min_wall_mm": BOSS_WALL,
         "role": "frame: deck for the 50 mm strip, two paper guides at each strip end, two arch sockets, two end grips", "load_path": True, "small": False,
         "marks": ["double arrow 8 x 6 mm cut 0.6 mm in the top of each grip (shake this way)"],
         "print_face": "underside on the bed; no supports", "settings": SETTINGS},
        {"id": "arch", "name": "arch", "qty": 1, "bbox_mm": bb(shapes["arch"]), "min_wall_mm": 4.0,
         "role": "frame: carries the bob on two strings through two beam holes 57 mm apart", "load_path": True, "small": False,
         "marks": ["hang line 1 mm wide across the front face of each leg, with a 4 mm pointer towards the bob, cut 0.6 mm"],
         "print_face": "back face on the bed (printed flat), hang lines up; no supports", "settings": SETTINGS},
        {"id": "bob", "name": "bob", "qty": 1, "bbox_mm": bb(shapes["bob"]), "min_wall_mm": CUP_WALL,
         "role": "moving: holds about 50 g of coins round the marker; slit collar for the marker; two ears for the strings", "load_path": True, "small": False,
         "marks": ["top line: groove 0.6 mm round the inside of the wall, 29 mm up (coins stay under it)"],
         "print_face": "cup bottom on the bed, collar up; no supports (ear gussets 45 degrees)", "settings": SETTINGS},
        {"id": "bob_lid", "name": "lid", "qty": 1, "bbox_mm": bb(shapes["bob_lid"]), "min_wall_mm": LID_WALL,
         "role": "cover: push-on cap that clicks over the bob's bead; taped shut by the adult", "load_path": False, "small": False,
         "marks": [], "print_face": "top on the bed, skirt up; no supports", "settings": SETTINGS},
    ]


if __name__ == "__main__":
    bs, ar, bb, ld = base(), arch_print(), bob(), lid_print()
    R = assembly_checks(bs, ar, bb, ld)
    for k, v in R.items():
        print(f"  {k}: {v}")
    json.dump({"checks": R}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    shapes = {"base": bs, "arch": ar, "bob": bb, "bob_lid": ld}
    if "--no-export" not in sys.argv:
        for k, s in shapes.items():
            export_part(s, os.path.join(HERE, "out"), k)
    O = oracle(R)
    print("  oracle:", O)
    json.dump(O, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(shapes, R), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump({"base": ["base: deck, 4 paper guides, 2 arch sockets, 2 grips with arrows", "1", "underside on the bed"],
               "arch": ["arch: 120 mm inside, 2 string holes, hang lines", "1", "flat, hang lines up"],
               "bob": ["bob: coin cup, slit collar, 2 ears, top line", "1", "bottom on the bed, collar up"],
               "bob_lid": ["lid: push-on, clicks; collar hole, nail tab", "1", "top on the bed, skirt up"],
               },
              open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
