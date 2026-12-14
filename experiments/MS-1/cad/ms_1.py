#!/usr/bin/env python3
"""MS-1 The Guess-then-Weigh Balance: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry.
All parts are modelled in their print orientation (flat on the bed, +Z up).
Run:  .venv/bin/python experiments/MS-1/cad/ms_1.py

Assembly (world frame used in comments): the beam swings in the X-Z plane in front of the stand
column; pans hang from V-notches on the beam's top edge; the pivot pin passes through the beam
(free fit) into the column boss (location fit). Pivot and notch bottoms are collinear, so the
balance's sensitivity does not change with load; the pointer puts the centre of mass below the
pivot, so the empty beam self-levels.
"""
import math
import os
import sys

from build123d import (Align, chamfer, Box, Cylinder, Location, Plane, Polygon, Pos, Rot, extrude, Circle,
                       Rectangle, RectangleRounded, Sketch, fillet, Axis)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
PIN_D = {"S": 5.45, "M": 5.60, "L": 5.75}   # pin variants 0.15 mm apart (= the +/-0.15 mm machine variation)
PIN_NOM = 5.60
FREE = 0.45          # free/rotating fit (+0.35..+0.50)  -> beam bore
LOC = 0.20           # location fit (+0.15..+0.25)       -> stand boss bore
PIN_LEN = 40.0       # >= 30 mm: not a small part (rule 21)
PIN_FLAT = 1.8       # D-flat depth below the axis (prints flat, overhang <= 45 deg)
PIN_SPLIT = 0.8      # width of the slot that splits the pin tail into two spring tines
PIN_HEAD_D, PIN_HEAD_T = 12.0, 3.0   # pin head (geometry): 12 mm across, 3 mm thick
BEAM_AXIAL_GAP = 0.6  # fx1-17 (judge A r17): free class, axial play of the beam on the pin between the head and the boss face
DETENT_CLEAR = 0.2    # fx1-17 (judge A r17): the detent bulge starts this far behind the plate's back face (clicks on at +/-0.15)
MACHINE_VAR = 0.15    # +/-0.15 mm machine variation every fit is checked at
FREE_MIN = 0.35       # lower bound of the free/rotating class (+0.35..+0.50)
PRESS_MIN = -0.10     # tightest accepted press (lid in counterbore)
WIN_SIDE_MIN = 0.5    # minimum side clearance of the bail window over the beam (per side)

BEAM_L, BEAM_H, BEAM_T = 160.0, 20.0, 5.0
PIVOT_Z = 4.0        # pivot above the beam centre line
NOTCH_X = (70.0, 56.0)   # outer (equal arms) and inner (Try This Too: 2 blocks far out need 4-5 near the middle)
TT_FAR = 2               # Try This Too: blocks in the far (outer-notch) pan; checked in assembly_checks()
POINTER_L = 75.0
BEAM_WIN_X0, BEAM_WIN_X1, BEAM_CHORD, BEAM_WIN_R = 10.0, 48.0, 3.0, 1.5   # arm windows (mr1: was 14..48 with 3.5/6.5 mm chords)
NOTCH_WIN_X0, NOTCH_WIN_X1, NOTCH_WEB = 52.0, 77.0, 4.0   # window under the notches: 4 mm of solid under each notch bottom, 3 mm chord below, 3 mm end
COIN_POCKET_D = 26.6  # takes any coin 22-26 mm across (e.g. 1 or 2 euro, 20 cent, a quarter); sealed under the glued lid
COIN_DEPTH = 6.0      # two coins stacked (each 22-26 mm across, >= 5.6 g, <= 2.9 mm thick, e.g. two GBP 1 = 5.6 mm)
COIN_RIM = 1.7       # wall outside the lid counterbore (fx1-9: was 1.6 on LID_D only, so the rim measured 1.575 < 1.6)
COIN_FLOOR = 1.6     # pocket floor (load-bearing)
LID_D, LID_T = 30.4, 1.2   # printed lid >= 30 mm (30.4 so the mesh measures over 30): the coin is sealed under it (captive, rule 21)
LID_FIT = 0.05       # press fit (-0.05..+0.10); the adult also glues it with white glue
LID_CHAMFER = 0.4    # fx1-16 (judge A r16): 45 deg chamfer on the lid's bed-side edge: absorbs elephant's foot, leads it in
LID_S_DELTA = 0.15   # fx1-16 (judge A r16): lid_S is 0.15 mm smaller across (30.25), so it still seats at -0.15 mm
COIN_HUB_T = COIN_FLOOR + COIN_DEPTH + LID_T
COIN_Y = -48.0        # coin centre, 52 mm below the pivot (clear of the scale marks behind the tip)

PAN_R, PAN_H, PAN_WALL, PAN_FLOOR = 26.0, 12.0, 1.6, 1.6   # mass redesign (mr1, 2026-10-27): PAN_H 18 -> 12, rim 10.4 above the floor
PAN_HOLES, PAN_HOLE_D, PAN_HOLE_RC = 6, 13.0, 15.5   # lightening holes in the floor (round, so no corners); a 30 mm cap or block cannot drop in
PAN_HOLE_WEB = 2 * math.pi * PAN_HOLE_RC / PAN_HOLES - PAN_HOLE_D   # web between holes (checked >= 1.6)
BAIL_T, BAIL_W, BAIL_TOP = 3.0, 3.6, 118.0   # bail thickness (x), strip width, height of top block
WIN_W, WIN_TOP_GAP = 11.0, 4.0                # window width (beam is 6 thick), ceiling 4 mm below top

STAND_H, COL_W, BASE_W, BASE_H, PLATE_T = 150.0, 30.0, 100.0, 12.0, 3.0   # mr1: plates 4 -> 3 mm (boss 1 mm taller, so the pin is unchanged)
COL_RAIL, COL_WIN_R, COL_WIN1_GAP, BASE_RAIL = 4.0, 1.5, 6.0, 3.0   # column side rails beside the lightening windows (mr1: was 5.5), window corner radius
PIVOT_FROM_TOP = 10.0
BOSS_D, BOSS_T = 16.0, 7.0    # mr1: 6 -> 7 so PLATE_T + BOSS_T stays 10 mm (pin, detent and beam position unchanged)
FOOT_L, FOOT_H = 100.0, 32.0   # mr1: foot 40 -> 32 tall (each cross-halving slot 16 deep)
FOOT_RAIL, FOOT_WIN_R = 4.0, 1.5   # frame left round the foot's lightening windows (mr1: was 5), corner radius
SLOT_CLEAR = 0.20      # location class; a strip of tape on the foot is the shim if it rocks
SLOT_CHAMFER = 0.6     # lead-in chamfer at each slot mouth: absorbs elephant's foot / a tight print
SLOT = PLATE_T + SLOT_CLEAR
MARK_W = 1.6           # width of the three through-slot scale marks behind the pointer
MARK_SIDE = 9.0        # side marks +/- this far from the centre mark (> the friction dead band at the tip)

RIDER_L, RIDER_WALL, RIDER_OPEN = 30.0, 1.6, 4.0
RIDER_WIN_W, RIDER_WIN_H, RIDER_WIN_R = 13.0, 21.0, 1.0   # lightening window in each broad face: pointed 45 deg top and bottom (no bridge), filleted
RIDER_CLEAR = 0.20     # per side (+0.40 total): free-sliding class; a tape shim inside the rider adds grip
SOCKET_CLEAR = 0.10    # per side on the stud socket (+0.20 diametral): location class, blocks stack without force
SOCKET_DEPTH_EXTRA = 0.2
DETENT_L = 4.0         # length of the detent bulge along the pin (geometry)
DETENT_INTERF = 0.30   # radial bulge on the pin tail that clicks through the 5.80 boss bore (snap detent)
KNIFE_ANGLE = 60.0     # included angle of the knife ridge: sharper than the 90 deg notch, so the pan rocks on its apex
KNIFE = (BAIL_T / 2) / math.tan(math.radians(KNIFE_ANGLE / 2))   # ridge depth from the 3 mm bail
BAIL_WIN_CLEAR = 0.45  # free class: window height over the 20 mm beam end, so the pan slides on
BLOCK, BLOCK_T, STUD_D, STUD_H = 31.0, 2.4, 10.0, 1.6   # mass redesign (mr1): round snail-shell disc, 31 mm across (was a 30 x 30 x 2.6 square)
N_BLOCKS = 8


def beam():
    half = BEAM_L / 2
    pts = [(-half, -BEAM_H / 2), (-4, -BEAM_H / 2), (-1.2, -BEAM_H / 2 - POINTER_L), (1.2, -BEAM_H / 2 - POINTER_L),
           (4, -BEAM_H / 2), (half, -BEAM_H / 2), (half, BEAM_H / 2)]
    # V-notches (90 deg) on the top edge, bottoms at PIVOT_Z
    top = []
    for x in sorted([-NOTCH_X[0], -NOTCH_X[1], NOTCH_X[1], NOTCH_X[0]], reverse=True):
        d = BEAM_H / 2 - PIVOT_Z
        top += [(x + d, BEAM_H / 2), (x, PIVOT_Z), (x - d, BEAM_H / 2)]
    pts += top + [(-half, BEAM_H / 2)]
    sk = Polygon(*pts, align=None)
    for s_ in (-1, 1):   # lightening windows (BEAM_CHORD chords top and bottom, rounded corners), clear of pivot and notches
        sk -= Pos(s_ * (BEAM_WIN_X0 + BEAM_WIN_X1) / 2, 0) * RectangleRounded(BEAM_WIN_X1 - BEAM_WIN_X0, BEAM_H - 2 * BEAM_CHORD,
                                                                           radius=BEAM_WIN_R)
        # small window under each pair of notches (mr1), its top >= NOTCH_WEB below the notch bottoms
        top = PIVOT_Z - NOTCH_WEB
        sk -= Pos(s_ * (NOTCH_WIN_X0 + NOTCH_WIN_X1) / 2, (top + (-BEAM_H / 2 + BEAM_CHORD)) / 2) * RectangleRounded(
            NOTCH_WIN_X1 - NOTCH_WIN_X0, top - (-BEAM_H / 2 + BEAM_CHORD), radius=BEAM_WIN_R)
    # coin pocket on the pointer: two household coins, sealed by the adult under a glued lid (captive, rule 21), lower the
    # centre of mass so the empty beam returns to zero despite pin friction (judge K, round 2)
    part = extrude(sk, amount=BEAM_T)
    # coin housing: thicker than the beam (printed flat, top up); coin pocket, then a counterbore for the lid
    hub_r = (LID_D + LID_FIT) / 2 + COIN_RIM   # rim measured from the counterbore, not the lid (judge A r9)
    part += Pos(0, COIN_Y, 0) * Cylinder(radius=hub_r, height=COIN_HUB_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    part -= Pos(0, COIN_Y, COIN_FLOOR) * Cylinder(radius=COIN_POCKET_D / 2, height=COIN_HUB_T,
                                                align=(Align.CENTER, Align.CENTER, Align.MIN))
    part -= Pos(0, COIN_Y, COIN_HUB_T - LID_T) * Cylinder(radius=(LID_D + LID_FIT) / 2, height=LID_T,
                                                        align=(Align.CENTER, Align.CENTER, Align.MIN))
    part -= Pos(0, PIVOT_Z, 0) * Cylinder(radius=(PIN_NOM + FREE) / 2, height=BEAM_T,
                                           align=(Align.CENTER, Align.CENTER, Align.MIN))
    return part


def lid(size="M"):
    """Lid that seals the coin in its pocket: 30 mm, so not a small part; pressed in and glued by the adult.
    size "S" (lid_S) is LID_S_DELTA smaller across, for a printer that prints the lid too tight (-0.15 mm)."""
    d = LID_D - (LID_S_DELTA if size == "S" else 0.0)
    l = Cylinder(radius=d / 2, height=LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    l = chamfer(l.edges().group_by(Axis.Z)[0], LID_CHAMFER)   # bed-side (z = 0) edge
    return l


def pin(size):
    r = PIN_D[size] / 2
    shaft = Rot(0, 90, 0) * Cylinder(radius=r, height=PIN_LEN, align=(Align.CENTER, Align.CENTER, Align.MIN))
    head = Rot(0, 90, 0) * Cylinder(radius=PIN_HEAD_D / 2, height=PIN_HEAD_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # detent bulge just behind the stand plate: head + beam + BEAM_AXIAL_GAP + boss + plate + DETENT_CLEAR
    detent_x = PIN_HEAD_T + BEAM_T + BEAM_AXIAL_GAP + BOSS_T + PLATE_T + DETENT_CLEAR
    bulge = Pos(detent_x, 0, 0) * Rot(0, 90, 0) * Cylinder(radius=r + DETENT_INTERF, height=DETENT_L,
                                                       align=(Align.CENTER, Align.CENTER, Align.MIN))
    # the split lets the tail flex only sideways (Y), so the bulge must not stand proud above/below (Z)
    bulge -= Pos(0, 0, r) * Box(200, 50, 20, align=(Align.MIN, Align.CENTER, Align.MIN))
    bulge -= Pos(0, 0, -r) * Box(200, 50, 20, align=(Align.MIN, Align.CENTER, Align.MAX))
    p = shaft + head + bulge
    # D-flat so it lies on the bed
    p -= Pos(PIN_LEN / 2, 0, -PIN_FLAT - 10) * Box(PIN_LEN + 20, 20, 20)
    # split tail (flexes in Y)
    split_x = detent_x   # split starts exactly at the bulge (no sliver)
    p -= Pos(split_x + (PIN_LEN - split_x) / 2, 0, 0) * Box(PIN_LEN - split_x + 1, PIN_SPLIT, 20)
    # size letter debossed in the head's outer face, so a reprinted S or L can be told from M (judge K)
    letter = extrude(Plane.YZ * stroke_text(size, height=5.4), amount=0.4)   # original stroke font (no system font)
    p -= Pos(0, 0, 0.8) * letter
    p = Pos(0, 0, PIN_FLAT) * p  # sit on z = 0
    return p


def pan():
    cup = Cylinder(radius=PAN_R, height=PAN_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cup -= Pos(0, 0, PAN_FLOOR) * Cylinder(radius=PAN_R - PAN_WALL, height=PAN_H,
                                           align=(Align.CENTER, Align.CENTER, Align.MIN))
    # bail in the Y-Z plane: top block with a window the beam passes through, two legs to the rim
    H = BAIL_TOP
    win_h = BEAM_H + BAIL_WIN_CLEAR + KNIFE  # the beam END (full 20 mm) must pass under the knife edge
    blk_w, blk_h = 19.0, win_h + WIN_TOP_GAP + 4.0
    top = Rectangle(blk_w, blk_h, align=(Align.CENTER, Align.MAX))
    # window with a knife-edge ceiling (60 deg ridge: flanks 30 deg from vertical, printable) that sits in the notch bottom,
    # so the pan's pivot line is collinear with the beam pivot (stability does not change with load)
    yt, yb = -WIN_TOP_GAP, -WIN_TOP_GAP - win_h
    top -= Polygon((-WIN_W / 2, yt), (-WIN_W / 2, yb), (WIN_W / 2, yb), (WIN_W / 2, yt), align=None)
    sk = Pos(0, H) * top
    for s in (-1, 1):
        x0, y0 = s * (PAN_R - 0.4), PAN_H - 2
        x1, y1 = s * (blk_w / 2 - BAIL_W / 2), H - blk_h + 2
        ang = math.atan2(y1 - y0, x1 - x0)
        nx, ny = -math.sin(ang) * BAIL_W / 2, math.cos(ang) * BAIL_W / 2
        sk += Polygon((x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny), align=None)
        # vertical post under the leg end, outside the wall, down to the bed (no overhang island)
        sk += Pos(s * (PAN_R + 0.2), 0) * Rectangle(4.4, y0 + 2.5, align=(Align.CENTER, Align.MIN))
    bail = extrude(Plane.YZ * sk, amount=BAIL_T / 2, both=True)
    # knife ridge under the window ceiling: a KNIFE_ANGLE (60 deg) V in the X-Z plane, ridge line along Y (across
    # the beam), so it drops into the beam's V-notch and the pan pivots on the pivot line
    zc = H - WIN_TOP_GAP
    ridge = extrude(Plane.XZ * Polygon((-BAIL_T / 2, zc), (BAIL_T / 2, zc), (0, zc - KNIFE), align=None),
                    amount=WIN_W / 2 + 0.5, both=True)
    bail += ridge
    p = cup + bail
    for i in range(PAN_HOLES):   # floor lightening holes, between the bail posts' plane
        a = 2 * math.pi * (i + 0.5) / PAN_HOLES
        p -= Pos(PAN_HOLE_RC * math.cos(a), PAN_HOLE_RC * math.sin(a), -1) * Cylinder(
            radius=PAN_HOLE_D / 2, height=PAN_FLOOR + 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


def stand_column():
    half = BASE_W / 2
    g = 7.0   # small gussets, clear of the inner-notch pan (inner edge at 56 - 32.5 = 23.5 mm)
    pts = [(-half, 0), (half, 0), (half, BASE_H), (COL_W / 2 + g, BASE_H), (COL_W / 2, BASE_H + g),
           (COL_W / 2, STAND_H - COL_W / 2), (-COL_W / 2, STAND_H - COL_W / 2), (-COL_W / 2, BASE_H + g),
           (-COL_W / 2 - g, BASE_H), (-half, BASE_H)]
    sk = Polygon(*pts, align=None) + Pos(0, STAND_H - COL_W / 2) * Circle(COL_W / 2)
    sk -= Pos(0, 0) * Rectangle(SLOT, FOOT_H / 2, align=(Align.CENTER, Align.MIN))   # cross-halving slot from below
    c = SLOT_CHAMFER
    sk -= Polygon((-SLOT / 2 - c, 0), (SLOT / 2 + c, 0), (SLOT / 2, c), (-SLOT / 2, c), align=None)
    # lightening windows (6 mm side rails), kept clear of the scale marks behind the pointer tip
    tip_z = STAND_H - PIVOT_FROM_TOP - PIVOT_Z - BEAM_H / 2 - POINTER_L
    ww = COL_W - 2 * COL_RAIL
    y1 = FOOT_H / 2 + COL_WIN1_GAP   # lower window starts COL_WIN1_GAP above the top of the cross-halving slot
    h1, h2 = tip_z - 4 - y1, STAND_H - PIVOT_FROM_TOP - 14 - (tip_z + 26)
    sk -= Pos(0, y1 + h1 / 2) * RectangleRounded(ww, h1, radius=COL_WIN_R)
    for s_ in (-1, 1):   # base wing windows (mr1), BASE_RAIL rails, clear of the gussets
        x0, x1 = COL_W / 2 + 7.0 + BASE_RAIL, BASE_W / 2 - BASE_RAIL
        sk -= Pos(s_ * (x0 + x1) / 2, BASE_H / 2) * RectangleRounded(x1 - x0, BASE_H - 2 * BASE_RAIL, radius=COL_WIN_R)
    sk -= Pos(0, tip_z + 26 + h2 / 2) * RectangleRounded(ww, h2, radius=COL_WIN_R)
    plate = extrude(sk, amount=PLATE_T)
    pz = STAND_H - PIVOT_FROM_TOP
    plate += Pos(0, pz, PLATE_T) * Cylinder(radius=BOSS_D / 2, height=BOSS_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    plate -= Pos(0, pz, 0) * Cylinder(radius=(PIN_NOM + LOC) / 2, height=PLATE_T + BOSS_T,
                                      align=(Align.CENTER, Align.CENTER, Align.MIN))
    # scale marks behind the pointer tip (pointer tip ~ pz - 4 - 10 - 60 below... see assembly note)
    tip = pz - (BEAM_H / 2 - PIVOT_Z) - BEAM_H / 2 - POINTER_L + BEAM_H / 2   # pointer tip height
    tip = pz - PIVOT_Z - BEAM_H / 2 - POINTER_L
    for x, ln in ((0, 18), (-MARK_SIDE, 9), (MARK_SIDE, 9)):   # scale marks cut through the plate: visible from both sides
        plate -= Pos(x, tip + 2, 0) * Box(MARK_W, ln, PLATE_T, align=(Align.CENTER, Align.MIN, Align.MIN))
    return plate


def stand_foot():
    half = FOOT_L / 2
    pts = [(-half, 0), (half, 0), (half - 12, FOOT_H), (-half + 12, FOOT_H)]
    sk = Polygon(*pts, align=None)
    sk -= Pos(0, FOOT_H) * Rectangle(SLOT, FOOT_H / 2, align=(Align.CENTER, Align.MAX))
    c = SLOT_CHAMFER
    sk -= Polygon((-SLOT / 2 - c, FOOT_H), (SLOT / 2 + c, FOOT_H), (SLOT / 2, FOOT_H - c), (-SLOT / 2, FOOT_H - c), align=None)
    for s_ in (-1, 1):   # lightening windows either side of the slot
        # mr1: one four-sided window per side (was a triangle), FOOT_RAIL frame all round, the slanted end post
        # FOOT_RAIL * 1.5 wide measured along X
        xo = lambda y: half - 12 * y / FOOT_H - FOOT_RAIL * 1.5
        win = Polygon((s_ * 6.5, FOOT_RAIL), (s_ * xo(FOOT_RAIL), FOOT_RAIL), (s_ * xo(FOOT_H - FOOT_RAIL), FOOT_H - FOOT_RAIL),
                      (s_ * 6.5, FOOT_H - FOOT_RAIL), align=None)
        sk -= fillet(win.vertices(), FOOT_WIN_R)
    return extrude(sk, amount=PLATE_T)


def rider():
    iw, ih = BEAM_T + 2 * RIDER_CLEAR, BEAM_H + 2 * RIDER_CLEAR
    ow, oh = iw + 2 * RIDER_WALL, ih + 2 * RIDER_WALL
    sk = Rectangle(ow, oh) - Rectangle(iw, ih) - Pos(0, -oh / 2 + RIDER_WALL / 2) * Rectangle(RIDER_OPEN, RIDER_WALL + 0.2)
    r = extrude(sk, amount=RIDER_L)
    # lightening window through both broad faces (the faces at x = +/-ow/2), in the Y-Z plane; printed standing
    # (Z up), so its top is a 45 deg point, not a bridge
    w, h = RIDER_WIN_W / 2, RIDER_WIN_H / 2
    win = Polygon((0, -h), (w, -h + w), (w, h - w), (0, h), (-w, h - w), (-w, -h + w), align=None)
    win = fillet(win.vertices(), RIDER_WIN_R)
    r -= Pos(0, 0, RIDER_L / 2) * extrude(Plane.YZ * win, amount=ow, both=True)
    return r


def block():
    b = Cylinder(radius=BLOCK / 2, height=BLOCK_T, align=(Align.CENTER, Align.CENTER, Align.MIN))   # round snail shell
    b += Pos(0, 0, BLOCK_T) * Cylinder(radius=STUD_D / 2, height=STUD_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b -= Cylinder(radius=STUD_D / 2 + SOCKET_CLEAR, height=STUD_H + SOCKET_DEPTH_EXTRA, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # tactile snail spiral: debossed dots on the top face, outside the stud
    for i in range(16):
        t = 0.9 + i * 0.42
        r = 6.4 + 1.25 * t
        plate_r = min(r, 13.0)
        x, y = plate_r * math.cos(t * 1.15), plate_r * math.sin(t * 1.15)
        b -= Pos(x, y, BLOCK_T - 0.6) * Cylinder(radius=0.7, height=0.6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return b


def assembly_checks():
    """Numeric checks that the parts assemble (judge A / Q lessons)."""
    tip_z = STAND_H - PIVOT_FROM_TOP - PIVOT_Z - BEAM_H / 2 - POINTER_L
    win_h = BEAM_H + BAIL_WIN_CLEAR + KNIFE
    assert win_h - KNIFE - BEAM_H >= FREE_MIN, "free height under the knife ridge over the 20 mm beam end (free class)"
    assert (win_h - KNIFE - MACHINE_VAR) - BEAM_H > 0.0, "pan still slides on with a -0.15 mm window"
    assert WIN_W > BEAM_T + 2 * WIN_SIDE_MIN, "window wider than the beam"
    assert tip_z - 4 > FOOT_H / 2 + COL_WIN1_GAP and tip_z + 26 > tip_z + 2 + 18, "scale marks (tip+2 .. tip+20) sit on solid plate"
    # mass redesign (mr1, 2026-10-27): every lightening cut leaves >= 1.6 mm structural walls
    MINW = 1.6
    assert PLATE_T + BOSS_T == 10.0, "pin, detent and beam position unchanged by the thinner plates"
    assert COL_RAIL >= MINW and BASE_RAIL >= MINW and FOOT_RAIL >= MINW, "stand rails >= 1.6"
    assert COL_WIN1_GAP >= MINW, "solid above the cross-halving slot"
    assert BEAM_CHORD >= MINW and NOTCH_WEB >= MINW, "beam chords and the web under the notch bottoms >= 1.6"
    assert BEAM_WIN_X0 - (PIN_NOM + FREE) / 2 >= 3.0, "solid round the pivot bore"
    assert COIN_RIM >= MINW and COIN_FLOOR >= MINW, "coin housing: rim outside the lid counterbore and pocket floor >= 1.6"
    # lesson 17: assert the coin housing and pivot bore on the exported solid itself, not only on parameters
    bm0 = beam()
    hub_r = (LID_D + LID_FIT) / 2 + COIN_RIM
    assert not bm0.is_inside((0.0, PIVOT_Z, BEAM_T / 2)), "pivot bore is cut through the beam"
    assert not bm0.is_inside((0.0, COIN_Y, COIN_FLOOR + COIN_DEPTH / 2)), "coin pocket is empty"
    assert not bm0.is_inside(((LID_D + LID_FIT) / 2 - 0.05, COIN_Y, COIN_HUB_T - LID_T / 2)), "lid counterbore reaches its full diameter"
    assert bm0.is_inside(((LID_D + LID_FIT) / 2 + 0.1, COIN_Y, COIN_HUB_T - LID_T / 2)), "solid rim just outside the counterbore"
    assert bm0.is_inside((hub_r - 0.1, COIN_Y, COIN_HUB_T - LID_T / 2)), "rim solid to the hub's outer edge (>= 1.6 mm)"
    assert bm0.is_inside((0.0, COIN_Y, COIN_FLOOR / 2)), "pocket floor is solid"
    # fx1-16 (judge A r16): lid fit with the chamfer and the lid_S variant, at the +/-0.15 mm machine variation
    bore = LID_D + LID_FIT
    for nm_, d_ in (("lid", LID_D), ("lid_S", LID_D - LID_S_DELTA)):
        assert d_ >= 30.0, f"{nm_} stays >= 30 mm across"
        assert bore - d_ - MACHINE_VAR >= PRESS_MIN, f"{nm_} seats (press) at -0.15 mm"
    assert bore - (LID_D - LID_S_DELTA) - MACHINE_VAR >= 0.0, "lid_S still drops in at -0.15 mm (glue holds it)"
    assert LID_CHAMFER < LID_T / 2, "chamfer leaves a straight land on the lid edge"
    lb = lid().bounding_box()
    assert abs(lb.size.X - LID_D) < 0.01 and abs(lb.size.Z - LID_T) < 0.01, "lid size unchanged by the chamfer"
    d = BEAM_H / 2 - PIVOT_Z   # notch V half-width at the top edge
    flank = abs((BEAM_WIN_X1 + (BEAM_H / 2 - BEAM_CHORD)) - (NOTCH_X[1] - d + BEAM_H / 2)) / math.sqrt(2)
    assert flank >= MINW, "arm window corner clear of the inner notch flank"
    assert NOTCH_WIN_X0 - BEAM_WIN_X1 >= 3.0 and BEAM_L / 2 - NOTCH_WIN_X1 >= 3.0, "posts between and beyond the beam windows"
    assert PAN_HOLE_WEB >= MINW, "pan floor web between holes >= 1.6"
    assert (PAN_R - PAN_WALL) - (PAN_HOLE_RC + PAN_HOLE_D / 2) >= MINW, "pan floor ring outside the holes >= 1.6"
    assert PAN_HOLE_RC - PAN_HOLE_D / 2 >= 8.0, "solid floor centre (>= 16 mm) under the load"
    assert PAN_HOLE_D < 30.0 / 2, "a 30 mm cap or block cannot drop through a floor hole"
    assert PAN_H - PAN_FLOOR >= 10.0, "pan rim >= 10 mm above the floor holds a bottle cap"
    rw = BEAM_H + 2 * RIDER_CLEAR + 2 * RIDER_WALL
    assert (rw - RIDER_WIN_W) / 2 >= 3.0 and (RIDER_L - RIDER_WIN_H) / 2 >= 3.0, "rider frame round its windows"
    assert RIDER_WIN_W / 2 < (BEAM_H + 2 * RIDER_CLEAR) / 2 - MINW, "rider window inside the beam face (rider still bears on the beam)"
    assert BLOCK >= 30.0 and BLOCK_T - (STUD_H + SOCKET_DEPTH_EXTRA) >= 0.5, "block >= 30 mm across; roof over the socket ring"
    assert NOTCH_X[1] - PAN_R > COL_W / 2 + 2, "inner-notch pan clears the column"
    pan_bottom = (STAND_H - PIVOT_FROM_TOP) - (BAIL_TOP - WIN_TOP_GAP - KNIFE)
    assert pan_bottom > BASE_H + 5, "pans hang clear of the base"
    # pin detent: proud only at the sides (Y), never above/below (Z), so the split tail can pass the 5.80 bore
    bx = PIN_HEAD_T + BEAM_T + BEAM_AXIAL_GAP + BOSS_T + PLATE_T + DETENT_CLEAR
    # fx1-17 (judge A r17): the pin's axial fits, at the +/-0.15 mm machine variation
    assert BEAM_AXIAL_GAP - MACHINE_VAR >= FREE_MIN, "beam still swings free on the pin with a beam printed 0.15 mm thick"
    assert DETENT_CLEAR - MACHINE_VAR >= 0.0, "detent still clicks behind a plate printed 0.15 mm thick"
    assert bx + DETENT_L <= PIN_LEN, "detent bulge lies on the pin"
    sl = (pin("M") & Pos(bx + 1, 0, 0) * Box(2, 40, 40, align=(Align.MIN, Align.CENTER, Align.CENTER))).bounding_box()
    assert sl.size.Z <= PIN_D["M"] / 2 + PIN_FLAT + 0.01, "detent bulge must not stand proud in Z"
    assert sl.size.Y >= PIN_D["M"] + 2 * DETENT_INTERF - 0.01, "detent bulge stands proud at the sides (Y)"
    # knife ridge runs across the beam (along Y): check on the pan model
    pr = pan()
    zc = BAIL_TOP - WIN_TOP_GAP
    probe_y = pr.is_inside((0.0, WIN_W / 2 - 1.0, zc - KNIFE * 0.5)) if hasattr(pr, "is_inside") else True
    probe_x = pr.is_inside((BAIL_T / 2 - 0.2, 0.0, zc - KNIFE * 0.9)) if hasattr(pr, "is_inside") else False
    assert probe_y and not probe_x, "ridge must run along Y (across the beam) with its V in X-Z"
    # restoring moment (g*mm per radian): coin + beam centre of mass below the pivot (pans hang collinear)
    coin_g, beam_g, beam_d = 2 * 5.6, 8.5, 9.0   # two of the LIGHTEST accepted coins (5.6 g each, e.g. US quarter 5.67 g); beam estimate
    k = coin_g * (PIVOT_Z - COIN_Y) + beam_g * beam_d
    one_block = 1.9 * NOTCH_X[0]               # torque of one 1.9 g block on the outer notch
    friction = 0.3 * 60 * PIN_NOM / 2          # mu 0.3, ~60 g on the pin, pin radius
    tip_r = PIVOT_Z - (-BEAM_H / 2 - POINTER_L)
    assert (friction / k) * tip_r < MARK_SIDE, "dead band at the tip must stay inside the side marks"
    assert (one_block / k) * tip_r > MARK_SIDE, "one block must move the tip past a side mark"
    # mr1: also with the stiffest beam: two heavy coins (2 x 8.5 g, a 2-euro coin) and the beam's own
    # moment from its volume centroid (corrected model grams; ~255 g*mm)
    bm = beam()
    beam_mom = 12.4 * (PIVOT_Z - bm.center().Y)
    k_max = 2 * 8.5 * (PIVOT_Z - COIN_Y) + beam_mom
    assert (one_block / k_max) * tip_r > MARK_SIDE, "one block passes a side mark even with two heavy coins"
    # zeroing range: a rider slides between the stand boss (r = BOSS_D/2, behind the beam) and the outer pan's
    # bail (NOTCH_X[0] - BAIL_T/2); it is RIDER_L long. Mass from the volume model (rider.stl, ~2.7 g).
    rider_g = 2.5   # mr1: windowed rider, corrected volume model
    rider_travel = (NOTCH_X[0] - BAIL_T / 2 - RIDER_L) - BOSS_D / 2
    rider_range = rider_g * rider_travel
    pan_mismatch = 0.5 * NOTCH_X[0]            # two prints of the same pan differ by up to ~0.5 g
    assert rider_range > pan_mismatch, "one rider can cancel a 0.5 g pan mismatch on its own"
    # Try This Too: TT_FAR blocks in a pan on an outer notch; the other pan moved to an inner notch.
    # Moving a pan inwards also takes pan_g*(70-56) of turning off that side, so count the pans too.
    pan_g, blk_g = 9.5, 1.9                    # volume-model pan (corrected model, mr1 redesign) and a light block
    far = TT_FAR * blk_g * NOTCH_X[0] + pan_g * NOTCH_X[0]
    near_empty = pan_g * NOTCH_X[1]
    need = math.ceil((far - near_empty + friction) / (blk_g * NOTCH_X[1]))
    assert need > TT_FAR, "Try This Too: nearer the middle needs MORE blocks"
    assert TT_FAR + need <= N_BLOCKS, "Try This Too must be doable with the printed blocks"
    # fx1-9: the booklet lets the child choose 1 or 2 blocks far out (a real choice, BOOKLET_TEMPLATE p11): both doable
    need_by_far, level_by_far = {}, {}   # fx1-18: kept for cad/oracle.json (the p8 'what to expect' counts)
    for far_n in (1, TT_FAR):
        need_n = math.ceil((far_n * blk_g * NOTCH_X[0] + pan_g * NOTCH_X[0] - near_empty + friction) / (blk_g * NOTCH_X[1]))
        assert need_n > far_n and far_n + need_n <= N_BLOCKS, f"Try This Too with {far_n} block(s) far out"
        need_by_far[far_n] = need_n
        level_by_far[far_n] = round((far_n * blk_g * NOTCH_X[0] + pan_g * NOTCH_X[0] - near_empty) / (blk_g * NOTCH_X[1]), 2)
    # the rider on the inner-notch arm must be slid towards the middle first (booklet says so)
    assert BOSS_D / 2 + RIDER_L < NOTCH_X[1] - BAIL_T / 2, "a rider slid inwards clears the inner notch"
    return {"pointer_tip_z": tip_z, "pan_bottom_z": pan_bottom, "restoring_gmm_per_rad": round(k),
            "deg_per_block": round(math.degrees(math.atan(one_block / k)), 1),
            "sticky_zone_deg": round(math.degrees(friction / k), 1),
            "rider_travel_mm": round(rider_travel, 1), "rider_range_gmm_each": round(rider_range),
            "try_too_blocks_needed": need, "try_too_blocks_total": TT_FAR + need,
            "try_too_far1_tip": need_by_far[1], "try_too_far2_tip": need_by_far[TT_FAR],
            "try_too_far1_level": level_by_far[1], "try_too_far2_level": level_by_far[TT_FAR],
            "dead_band_at_tip_mm": round(math.radians(math.degrees(friction / k)) * (PIVOT_Z - (-BEAM_H / 2 - POINTER_L)), 1),
            "one_block_at_tip_mm": round(math.tan(math.atan(one_block / k)) * (PIVOT_Z - (-BEAM_H / 2 - POINTER_L)), 1)}


if __name__ == "__main__":
    checks = assembly_checks()
    print("assembly checks:", checks)
    # fx1-18: oracle.json = every number the adult is told to expect that the model can compute (precheck 'oracle')
    import json
    oracle = {k: checks[k] for k in ("try_too_far1_tip", "try_too_far2_tip", "try_too_far1_level", "try_too_far2_level")}
    oracle["_note"] = ("Try this too counts from assembly_checks(): '_tip' = blocks in the inside-notch pan that tip it "
                       "(pans' own weight and pin friction included), '_level' = the frictionless level point")
    with open(os.path.join(HERE, "oracle.json"), "w") as fh:
        json.dump(oracle, fh, indent=1)
    out = os.path.join(HERE, "out")
    parts = {"beam": beam(), "pan": pan(), "stand_column": stand_column(), "stand_foot": stand_foot(),
             "rider": rider(), "block": block(), "lid": lid(), "lid_S": lid("S")}
    for s in PIN_D:
        parts[f"pin_{s}"] = pin(s)
    for nm, p in parts.items():
        export_part(p, out, nm)
        bb = p.bounding_box()
        print(f"{nm:14s} {bb.size.X:6.1f} x {bb.size.Y:6.1f} x {bb.size.Z:6.1f}  vol {p.volume/1000:6.2f} cm3")
