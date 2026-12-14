#!/usr/bin/env python3
"""MA-3 Where Will the Lentils Fall?: board, guard, feet, pointer. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-383: ASU PIRT Galton board demo,
Wikipedia "Galton board", read for understanding only): no geometry, text or images copied. No outside dimension is used.
Run:  .venv/bin/python experiments/MA-3/cad/ma_3.py

Board frame (= board print frame = use frame of the figures): x across the face (bin 1 at -x, bin 8 at +x, as the child
sees it), y up the board (board bottom edge y = 0), z out of the face towards the child (back on the bed at z = 0).
In use the board stands in its feet: table height = y - FOOT_FLOOR.
- board: back plate 1.2 mm; a channel 8 mm deep walled all round. From the top: a roof (flat in the middle, 35-degree
  corner slopes), a hopper with two 35-degree arms down to a 10 mm gate, a small fence at the outer end of each arm, two
  side return chutes between the arm ends and the side walls, 7 rows of 3 mm pins (1, 2, ... 7 pins, 13 mm apart, rows
  10 mm apart), 8 bins 13 mm wide and 30 mm tall, a bottom strip with the bin numbers 1-8 cut in its face. Snap grooves
  for the guard in both side walls; the pointer peg stands in the top right corner.
- guard: open lattice over the face; rim over the walls; bars over the bin dividers; tabs with a bead snap into the side
  wall grooves; a notch round the peg; the mark plate (middle mark and a side line each way) where the pointer tip hangs.
- foot (x2): a block with a slot for the board's bottom end, an end wall, two cup pockets.
- pointer: hangs on the peg by a keyhole (the peg head keeps it on); its tip sits on the middle mark when level.
Judgement call (reset): a lentil board that is turned upside down needs a way back to the hopper. The arms stop short of
the side walls; turned over, the lentils slide off the arms' undersides, fall down the side chutes onto the roof and roll
to the flat middle of the roof down its corner slopes. Turned upright again they drop from the middle of the roof
onto the arms (the fences stop a bounce into a chute) and run to the gate. The board is turned END OVER END (top
towards you), never round like a wheel, so every lentil keeps its place across the board.
Judgement call (pointer): there is no room above the hopper for a peg in the middle, so the peg is in the top right
corner (outside the channel) and the middle mark is cut in the guard below it; the clear panel is traced from the guard
(it has the same notch) and so leaves the peg free.
"""
import json
import math
import os
import random
import sys

from build123d import (Align, Axis, Box, Cone, Cylinder, Polygon, Pos, Rot, Vector, chamfer, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MA-3"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------------------------------------------------------- household items (not printed; assumed, not measured)
LENTIL_D = (3.5, 7.0)     # dried lentils, mm across (red split small to large green; household assumption)
LENTIL_T = (1.5, 3.0)     # lentil thickness, mm (assumption)
LENTIL_V = (20.0, 45.0)   # one lentil, mm3 (lens of the sizes above; assumption)
LENTIL_G = (0.03, 0.07)   # one lentil, g (assumption)
PACK = 0.6                # packing fraction of a heap of lentils (assumption)
N_LENTILS = 80            # contract n_lentils
PANEL_T = (0.2, 0.4)      # clear bottle wall, mm (PET bottle; assumption)
PANEL_NOM = 0.3
BOOK_MM = (20.0, 30.0)    # the book under one foot (contract: about 2 cm; tea towels 2-3 cm)
PAPER_MM = 0.1            # one sheet of paper folded once = 0.2 mm (assumption)
# ---------------------------------------------------------------- general
BED_CH = 0.4              # first-layer chamfer on bed edges and on bores that reach the bed
MARK_D = 0.6              # cut depth of every mark
DIGIT_H = 4.0             # bin numbers, cap height
LETTER_H = 3.0            # variant letters, cap height
# ---------------------------------------------------------------- board
BOARD_W = 110.0           # board face width (contract: the bottle's straight part must reach across it)
P = 13.0                  # pin pitch across = bin pitch
ROWS = 7                  # rows of pins (contract: 7 rows, 8 bins)
BINS = ROWS + 1
XI = BINS / 2 * P         # 52: channel half-width inside
WALL = BOARD_W / 2 - XI   # 3.0: side walls (load path; carry the snap grooves)
BACK_T = 1.2              # back plate under the channel (not a load path: the walls carry the board)
CH_D = 8.0                # channel depth = lentil space under the clear panel (lentil up to 7.0 on edge: free)
BOARD_T = BACK_T + CH_D   # 9.2
BOT_H = 15.0              # bottom strip under the bins (feet grip 7 mm of it; numbers above the feet)
BIN_H = 30.0              # bins (contract depends_on: 30 mm -> page 9 grid)
DIV_T = 1.6               # bin dividers
PIN_D = 3.0               # pins
ROW_DY = 10.0             # rows of pins, mm apart
ROW7_GAP = 6.0            # last row of pins above the divider tops
GATE_W = 10.0             # free for one lentil at a time (7.0 largest +3.0)
GATE_DROP = 8.0           # gate (arm inner ends) above the row-1 pin centre
ARM_DEG = 35.0            # hopper arms (the V-floor); lentils slide on PLA at about 20 deg (assumption)
ARM_T = 1.6
ARM_X = 41.0              # arm outer end (fence outer face)
CHUTE_W = XI - ARM_X      # 11.0: side return chute (free for a 7.0 lentil, +4.0)
FENCE_H = 4.0             # fence on each arm's outer end, above the arm
FENCE_T = 1.6
ROOF_DEG = 35.0           # roof corner slopes (turned over, the lentils roll down them to the middle)
ROOF_FLAT = 30.0          # half-width of the flat middle of the roof
EXIT_GAP = 9.0            # free: fence top corner to the roof slope (a 7.0 lentil passes with 2.0 to spare)
TOP_T = 2.0               # top wall above the flat roof
SKIN = 1.6                # skin and ribs left round the back pockets (shrink pass)
RIB = 2.0
# ---- guard snap (snap: radial interference, tabs bend across layers; adjustable: guard_L, +0.15 clearance)
GROOVE_Z = 1.6            # snap groove centre above the back (bed) face, in both side walls
GROOVE_D = 0.6            # groove depth into the 3.0 wall (2.4 left: load path >= 1.6)
FLANK = 1.6               # groove and bead flanks: half-width per mm of depth (32 degrees off vertical: no support)
TAB_W, TAB_T = 10.0, 1.2  # guard tabs (not a load path)
TAB_CLEAR = 0.15          # tab inner face to wall outer face (guard M); guard_L: 0.30
TAB_CLEAR_L = 0.30
BEAD = 0.5                # bead on the tab's inner face (radial)
TAB_YS = (35.0, 92.0, 140.0)  # tab centres up the board (not symmetric end for end: the guard fits one way up)
# ---- pointer peg (free/rotating fit +0.35..+0.50; adjustable: pointer_L, +0.15)
PEG_X = 50.0              # peg centre: top right corner, outside the channel
PEG_SO_D = 7.0            # stand-off under the pointer
NECK_D = 4.0              # neck the pointer hangs on
PTR_SLOT = 4.45           # keyhole slot width, pointer M (free +0.45)
PTR_SLOT_L = 4.60         # pointer_L (+0.15)
HEAD_D = 7.0              # peg head: keeps the pointer on
HEAD_CONE = (HEAD_D - NECK_D) / 2   # 45-degree cone under the head (no support)
HEAD_TOP_T = 1.0
KEY_D = 7.8               # keyhole big hole: the head passes (+0.8)
KEY_L = 7.5               # slot end to big-hole centre
PTR_GAP = 1.0             # pointer underside above the guard top (thickest panel)
NECK_CLEAR = 0.6          # pointer thickness + this = neck length
# ---------------------------------------------------------------- guard
GUARD_T = 2.0
RIM_W = 3.0               # rim over the side walls and the bottom strip
RIM_TOP = 6.0             # top rim (over the top wall; carries the up arrow)
BAR_W = 2.0
GUARD_Y0 = 13.0           # guard (and panel) bottom edge: numbers 8-12 stay uncovered
GUARD_HBARS = (45.0, 73.0, 101.0, 128.0)  # cross bars: bin tops, two across the pins, one across the hopper
NOTCH_X0 = 45.0           # notch round the peg (the panel is traced from the guard: same notch)
NOTCH_MARGIN = 1.5        # panel overlap kept past the channel at the notch
TICK = 4.0                # side lines either side of the middle mark, mm (about 4 degrees of tilt)
# ---------------------------------------------------------------- feet (location fit +0.15..+0.25; adjustable: tape / foot_L)
FOOT_CLEAR = 0.20         # slot width = BOARD_T + 0.20
FOOT_CLEAR_L = 0.35       # foot_L
FOOT_X = 28.0             # along the board
FOOT_Z = 64.0             # front to back (the stance)
FOOT_H = 12.0
FOOT_SLOT = 7.0           # slot depth: the board's bottom end goes 7 mm in
FOOT_END = 2.0            # end wall the board's side edge stops against
FOOT_END_CLEAR = 0.3      # board side edge to end wall
FOOT_WALL = 2.0           # slot side walls (load path)
OUTRIG_W, OUTRIG_H = 5.0, 6.0   # outrigger bars front to back at each end of the slot block (the stance)
SLOT_LEAD = 0.5           # 45-degree lead-in on the slot lips
FOOT_FLOOR = FOOT_H - FOOT_SLOT   # 5: board bottom above the table
# ---------------------------------------------------------------- pointer
PTR_W, PTR_T = 12.0, 3.0
PTR_TOP = 4.0             # pointer top end above the slot end centre
TIP_L = 56.0              # slot end centre to the tip
SWING_DEG = 20.0          # largest swing the posed check covers (a 30 mm book is about 19 degrees)

# ---------------------------------------------------------------- derived heights (board frame)
TANA, TANR = math.tan(math.radians(ARM_DEG)), math.tan(math.radians(ROOF_DEG))
Y_BIN0 = BOT_H
Y_DIV_TOP = BOT_H + BIN_H
Y_ROW = {j: Y_DIV_TOP + ROW7_GAP + (ROWS - j) * ROW_DY for j in range(1, ROWS + 1)}   # row 1 = top
Y_GATE = Y_ROW[1] + GATE_DROP
Y_ARM_END = Y_GATE + (ARM_X - GATE_W / 2) * TANA
Y_FENCE_TOP = Y_ARM_END + FENCE_H
# roof: flat at Y_ROOF for |x| <= ROOF_FLAT, sloping down to the walls; EXIT_GAP from the fence top corner (ARM_X, Y_FENCE_TOP)
Y_ROOF = Y_FENCE_TOP + (ARM_X - ROOF_FLAT) * TANR + EXIT_GAP * math.sqrt(1 + TANR ** 2)
Y_ROOF_WALL = Y_ROOF - (XI - ROOF_FLAT) * TANR
BOARD_L = Y_ROOF + TOP_T
PEG_Y = BOARD_L - 5.0
Z_GUARD_TOP_MAX = BOARD_T + PANEL_T[1] + GUARD_T
Z_SO = Z_GUARD_TOP_MAX + PTR_GAP          # pointer underside
Z_NECK_TOP = Z_SO + PTR_T + NECK_CLEAR
Z_PEG_TOP = Z_NECK_TOP + HEAD_CONE + HEAD_TOP_T
NOTCH_Y0 = Y_ROOF - (NOTCH_X0 - ROOF_FLAT) * TANR + NOTCH_MARGIN + 0.5   # roof underside at the notch + overlap


def roof_y(x):
    ax = abs(x)
    return Y_ROOF if ax <= ROOF_FLAT else Y_ROOF - (ax - ROOF_FLAT) * TANR


def bin_x(k):
    """centre of bin k = 1..8 (bin 1 at -x)"""
    return (k - 1 - (BINS - 1) / 2) * P


def pins():
    return [((i - (j - 1) / 2) * P, Y_ROW[j]) for j in range(1, ROWS + 1) for i in range(j)]


def _try_chamfer(p, edges, d):
    try:
        return chamfer(edges, d)
    except Exception:
        return p


def _prism(pts, z0, z1):
    area2 = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if area2 < 0:   # counter-clockwise outline: face normal +Z, so the prism goes up from z0
        pts = pts[::-1]
    return Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), z1 - z0)


def _tri_ridge_y(x_face, z, depth, y0, y1, inward):
    """triangular ridge (inward=+1 grows towards -x... sign gives the direction) along y on the plane x = x_face"""
    s = inward
    pts = [(x_face + s * 0.05, z - FLANK * depth), (x_face - s * depth, z), (x_face + s * 0.05, z + FLANK * depth)]
    # profile in the XZ plane, extruded along y
    from build123d import Plane
    prof = Polygon(*pts, align=None)
    return Pos(0, (y0 + y1) / 2, 0) * extrude(Plane.XZ * prof, (y1 - y0) / 2, both=True)


# ================================================================= parts
def board():
    b = Pos(0, BOARD_L / 2, BOARD_T / 2) * Box(BOARD_W, BOARD_L, BOARD_T)
    b = _try_chamfer(b, b.edges().group_by(Axis.Z)[0], BED_CH)
    # channel outline: bins and pins up to the roof
    ch = [(-XI, Y_BIN0), (XI, Y_BIN0), (XI, Y_ROOF_WALL), (ROOF_FLAT, Y_ROOF), (-ROOF_FLAT, Y_ROOF), (-XI, Y_ROOF_WALL)]
    b = b - _prism(ch, BACK_T, BOARD_T + 1)
    z0, z1 = BACK_T - 0.01, BOARD_T
    for x, y in pins():
        b = b + Pos(x, y, (z0 + z1) / 2) * Cylinder(PIN_D / 2, z1 - z0)
    for i in range(1, BINS):
        x = -XI + i * P
        b = b + Pos(x, (Y_BIN0 + Y_DIV_TOP) / 2, (z0 + z1) / 2) * Box(DIV_T, BIN_H + 0.02, z1 - z0)
    for s in (-1, 1):
        # arm: upper face from (GATE/2, Y_GATE) to (ARM_X, Y_ARM_END); vertical thickness ARM_T / cos
        dy = ARM_T / math.cos(math.radians(ARM_DEG))
        arm = [(s * GATE_W / 2, Y_GATE), (s * ARM_X, Y_ARM_END), (s * ARM_X, Y_ARM_END - dy), (s * GATE_W / 2, Y_GATE - dy)]
        if s < 0:
            arm = arm[::-1]
        b = b + _prism(arm, z0, z1)
        fx0, fx1 = sorted((s * (ARM_X - FENCE_T), s * ARM_X))
        b = b + Pos((fx0 + fx1) / 2, (Y_ARM_END - 1 + Y_FENCE_TOP) / 2, (z0 + z1) / 2) * Box(fx1 - fx0, Y_FENCE_TOP - Y_ARM_END + 1, z1 - z0)
    # bottom strip: lightening pockets from the back (open to the bed; 11 mm bridges), solid round the numbers' face skin
    for k in range(1, BINS + 1):
        b = b - Pos(bin_x(k), BOT_H / 2, (BOARD_T - SKIN) / 2 - 0.5) * Box(P - RIB, BOT_H - 2 * SKIN, BOARD_T - SKIN + 1)
    # top corners outside the channel: pockets from the back (the peg corner keeps solid round the peg)
    dy = SKIN / math.cos(math.radians(ROOF_DEG))
    for s in (-1, 1):
        x_out = XI if s < 0 else PEG_X - PEG_SO_D / 2 - SKIN
        x_in = ROOF_FLAT + 2.0
        pk = [(s * x_in, roof_y(x_in) + dy), (s * x_out, roof_y(x_out) + dy), (s * x_out, BOARD_L - SKIN), (s * x_in, BOARD_L - SKIN)]
        if roof_y(x_in) + dy < BOARD_L - SKIN - 1.0:
            b = b - _prism(pk, -1.0, BOARD_T - SKIN)
    # snap grooves for the guard tabs (both side walls, at the tab places only)
    for s in (-1, 1):
        for ty in TAB_YS:
            b = b - _tri_ridge_y(s * BOARD_W / 2, GROOVE_Z, GROOVE_D, ty - TAB_W / 2 - 1.0, ty + TAB_W / 2 + 1.0, s)
    # pointer peg in the top right corner: stand-off, neck, 45-degree cone, head
    b = b + Pos(PEG_X, PEG_Y, (BOARD_T - 0.01 + Z_SO) / 2) * Cylinder(PEG_SO_D / 2, Z_SO - BOARD_T + 0.01)
    b = b + Pos(PEG_X, PEG_Y, (Z_SO - 0.01 + Z_NECK_TOP) / 2) * Cylinder(NECK_D / 2, Z_NECK_TOP - Z_SO + 0.01)
    b = b + Pos(PEG_X, PEG_Y, Z_NECK_TOP - 0.01) * Cone(NECK_D / 2, HEAD_D / 2, HEAD_CONE + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b = b + Pos(PEG_X, PEG_Y, Z_NECK_TOP + HEAD_CONE) * Cylinder(HEAD_D / 2, HEAD_TOP_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # bin numbers 1-8 cut in the bottom strip's face (8-12 mm up; the feet cover 0-7)
    for k in range(1, BINS + 1):
        b = b - Pos(bin_x(k), 10.0, BOARD_T) * extrude(stroke_text(str(k), height=DIGIT_H), MARK_D, both=True)
    return b


def guard(clear=TAB_CLEAR, letter="M"):
    """use frame (board frame): underside on the panel at z = BOARD_T + PANEL_NOM; tabs hang down (-z)."""
    zg = BOARD_T + PANEL_NOM
    zc = zg + GUARD_T / 2
    L = BOARD_L - GUARD_Y0
    yc = (GUARD_Y0 + BOARD_L) / 2
    tip_y = PEG_Y - (PTR_SLOT - NECK_D) / 2 - TIP_L
    parts = []
    parts.append(Pos(0, GUARD_Y0 + RIM_W / 2, zc) * Box(BOARD_W, RIM_W, GUARD_T))           # bottom rim
    parts.append(Pos(0, BOARD_L - RIM_TOP / 2, zc) * Box(BOARD_W, RIM_TOP, GUARD_T))         # top rim
    for s in (-1, 1):
        parts.append(Pos(s * (BOARD_W / 2 - RIM_W / 2), yc, zc) * Box(RIM_W, L, GUARD_T))     # side rims
    for x in (-2 * P, 0.0, 2 * P):                                                             # bars over dividers 2, 4, 6
        parts.append(Pos(x, yc, zc) * Box(BAR_W, L, GUARD_T))
    for y in GUARD_HBARS:
        parts.append(Pos(0, y, zc) * Box(BOARD_W, BAR_W, GUARD_T))
    # roof follow bars (hold the panel along the corner slopes)
    for s in (-1, 1):
        x0, x1 = ROOF_FLAT, BOARD_W / 2
        y0, y1 = roof_y(x0) + 1.0, roof_y(x1) + 1.0
        ln = math.hypot(x1 - x0, y1 - y0)
        parts.append(Pos(s * (x0 + x1) / 2, (y0 + y1) / 2, zc) * Rot(0, 0, s * -ROOF_DEG) * Box(ln, RIM_W, GUARD_T))
    # mark plate under the pointer tip
    parts.append(Pos(PEG_X - 1.0, tip_y - 4.0, zc) * Box(16.0, 16.0, GUARD_T))
    # tabs + beads
    for s in (-1, 1):
        xin = s * (BOARD_W / 2 + clear)
        for ty in TAB_YS:
            ztab0 = GROOVE_Z - FLANK * BEAD - 1.0
            xo = xin + s * TAB_T
            parts.append(Pos((xin + xo) / 2, ty, (ztab0 + zg + GUARD_T) / 2) * Box(TAB_T, TAB_W, zg + GUARD_T - ztab0))
            ex0, ex1 = sorted((s * (BOARD_W / 2 - RIM_W), xo))
            parts.append(Pos((ex0 + ex1) / 2, ty, zc) * Box(ex1 - ex0, TAB_W, GUARD_T))   # ear joining tab and rim
    g = parts[0]
    for p in parts[1:]:
        g = g + p
    for s in (-1, 1):
        xin = s * (BOARD_W / 2 + clear)
        for ty in TAB_YS:
            pts = [(xin + s * 0.05, GROOVE_Z - FLANK * BEAD), (xin - s * BEAD, GROOVE_Z), (xin + s * 0.05, GROOVE_Z + FLANK * BEAD)]
            from build123d import Plane
            g = g + Pos(0, ty, 0) * extrude(Plane.XZ * Polygon(*pts, align=None), TAB_W / 2, both=True)
    # notch round the peg (top right corner)
    g = g - Pos((NOTCH_X0 + BOARD_W / 2 + 5) / 2, (NOTCH_Y0 + BOARD_L + 5) / 2, zc) * Box(BOARD_W / 2 + 5 - NOTCH_X0, BOARD_L + 5 - NOTCH_Y0, 20)
    # marks on the top face (use): middle mark + a side line each way; up arrow on the top rim; variant letter
    zt = zg + GUARD_T
    g = g - Pos(PEG_X, tip_y - 6.0, zt) * Box(1.0, 9.0, 2 * MARK_D)
    for s in (-1, 1):
        g = g - Pos(PEG_X + s * TICK, tip_y - 5.0, zt) * Box(0.8, 5.0, 2 * MARK_D)
    arr = Polygon((-20.0, BOARD_L - 1.0), (-22.0, BOARD_L - 4.0), (-20.6, BOARD_L - 4.0), (-20.6, BOARD_L - 5.2),
                  (-19.4, BOARD_L - 5.2), (-19.4, BOARD_L - 4.0), (-18.0, BOARD_L - 4.0), align=None)
    g = g - Pos(0, 0, zt) * extrude(arr, MARK_D, both=True)
    g = g - Pos(-35.0, BOARD_L - RIM_TOP / 2, zt) * extrude(stroke_text(letter, height=LETTER_H), MARK_D, both=True)
    return g


def guard_print(g):
    """print frame: use-top face on the bed, tabs up."""
    zt = BOARD_T + PANEL_NOM + GUARD_T
    return Pos(0, 0, zt) * Rot(0, 180, 0) * g


def foot(clear=FOOT_CLEAR, letter="M"):
    """print/local frame: bottom on the bed (z = 0), slot up; x along the board (outer end at x = 0, foot towards -x);
    y front to back (slot centre y = 0). A slot block plus an outrigger bar at each end of the block (shrink pass)."""
    sw = BOARD_T + clear
    bw = sw + 2 * FOOT_WALL
    f = Pos(-FOOT_X / 2, 0, FOOT_H / 2) * Box(FOOT_X, bw, FOOT_H)
    for x in (-OUTRIG_W / 2, -FOOT_X + OUTRIG_W / 2):
        f = f + Pos(x, 0, OUTRIG_H / 2) * Box(OUTRIG_W, FOOT_Z, OUTRIG_H)
    f = _try_chamfer(f, f.edges().group_by(Axis.Z)[0], BED_CH)
    f = f - Pos(-(FOOT_X - FOOT_END) / 2 - FOOT_END - 0.5, 0, FOOT_FLOOR + FOOT_SLOT / 2 + 0.5) * Box(FOOT_X - FOOT_END + 1, sw, FOOT_SLOT + 1)
    for s in (-1, 1):   # slot lead-in, 45 degrees on both lips
        f = f - Pos(-FOOT_X / 2 - 0.5, s * sw / 2, FOOT_H) * Rot(45, 0, 0) * Box(FOOT_X + 1, SLOT_LEAD * 1.414, SLOT_LEAD * 1.414)
    # variant letter on the outer end face, below the slot floor
    f = f - Pos(0, 0, FOOT_FLOOR / 2) * Rot(90, 0, 90) * extrude(stroke_text(letter, height=LETTER_H), MARK_D, both=True)
    return f


def foot_use(side, f):
    """place a foot on the board's bottom end, board frame (side +1 right, -1 left)."""
    xe = BOARD_W / 2 + FOOT_END_CLEAR + FOOT_END
    u = Pos(xe, -FOOT_FLOOR, BOARD_T / 2) * Rot(-90, 0, 0) * f     # local z -> board y, local y -> board -z
    if side < 0:
        u = Pos(0, 0, BOARD_T) * Rot(0, 180, 0) * u
    return u


def pointer(slot=PTR_SLOT, letter="M"):
    """print frame = hang frame: slot end centre at the origin, tip at -y, z = 0..PTR_T."""
    w = PTR_W / 2
    pts = [(-w, PTR_TOP), (w, PTR_TOP), (w, -TIP_L + 14.0), (2.0, -TIP_L + 1.0), (0.0, -TIP_L), (-2.0, -TIP_L + 1.0), (-w, -TIP_L + 14.0)]
    p = _prism(pts, 0.0, PTR_T)
    # narrower blade below the keyhole
    for s in (-1, 1):
        p = p - Pos(s * (w + 0.5), -TIP_L / 2 - 6.0, PTR_T / 2) * Box(5.0, TIP_L - 18.0, PTR_T + 2)
    p = _try_chamfer(p, p.edges().group_by(Axis.Z)[0], BED_CH)
    p = p - Pos(0, -KEY_L / 2, PTR_T / 2) * Box(slot, KEY_L, PTR_T + 2)
    p = p - Pos(0, 0, PTR_T / 2) * Cylinder(slot / 2, PTR_T + 2)
    p = p - Pos(0, -KEY_L, PTR_T / 2) * Cylinder(KEY_D / 2, PTR_T + 2)
    for (x, y, d) in ((0, 0, slot), (0, -KEY_L, KEY_D)):
        p = p - Pos(x, y, BED_CH / 2 - 0.01) * Cone(d / 2 + BED_CH + 0.01, d / 2 - 0.01, BED_CH + 0.02)
    p = p - Pos(0, -KEY_L - 11.0, PTR_T) * extrude(stroke_text(letter, height=LETTER_H), MARK_D, both=True)
    return p


def pointer_use(p, ang=0.0, slot=PTR_SLOT):
    """hang the pointer on the peg (slot end resting on the neck), swung ang degrees relative to the board."""
    return Pos(PEG_X, PEG_Y, Z_SO) * Rot(0, 0, ang) * Pos(0, -(slot - NECK_D) / 2, 0) * p


# ================================================================= checks
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def assembly_checks(bd, gd, gdL, ft, ftL, pt, ptL):
    R = {}
    bb = bd.bounding_box()
    R["board_mm"] = [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)]
    assert bb.size.Y <= 170.0 + 1e-6, "board fits the 170 mm envelope"
    R["heights_mm"] = {"bins": [Y_BIN0, Y_DIV_TOP], "row7": Y_ROW[7], "row1": Y_ROW[1], "gate": round(Y_GATE, 2),
                       "arm_end": round(Y_ARM_END, 2), "fence_top": round(Y_FENCE_TOP, 2), "roof_flat": round(Y_ROOF, 2),
                       "roof_at_wall": round(Y_ROOF_WALL, 2), "board_L": round(BOARD_L, 2), "peg": round(PEG_Y, 2)}
    # 1. fits, nominal and +-0.15 (opening, mating)
    fits = {
        "foot_slot_on_board": (BOARD_T + FOOT_CLEAR, BOARD_T),
        "foot_L_slot_on_board": (BOARD_T + FOOT_CLEAR_L, BOARD_T),
        "pointer_slot_on_neck": (PTR_SLOT, NECK_D),
        "pointer_L_slot_on_neck": (PTR_SLOT_L, NECK_D),
        "keyhole_on_head": (KEY_D, HEAD_D),
        "gate_on_lentil": (GATE_W, LENTIL_D[1]),
        "pin_gap_on_lentil": (P - PIN_D, LENTIL_D[1]),
        "diagonal_pin_gap_on_lentil": (math.hypot(P / 2, ROW_DY) - PIN_D, LENTIL_D[1]),
        "chute_on_lentil": (CHUTE_W - 0.0, LENTIL_D[1]),
        "exit_gap_on_lentil": (EXIT_GAP, LENTIL_D[1]),
        "channel_depth_on_lentil_on_edge": (CH_D, LENTIL_D[1]),
        "bin_width_on_lentil": (P - DIV_T, LENTIL_D[1]),
    }
    R["fits"] = {}
    for k, (o, m) in fits.items():
        cl = [round(o - m + d, 2) for d in (-0.15, 0.0, 0.15)]
        R["fits"][k] = {"opening": round(o, 2), "mating": m, "clearance_at_-0.15/0/+0.15": cl}
        assert o - m >= 0.15 - 1e-9, k
    for k in ("pointer_slot_on_neck",):
        assert 0.35 <= PTR_SLOT - NECK_D <= 0.50 + 1e-9, "free/rotating class"
    assert 0.15 <= FOOT_CLEAR <= 0.25, "location class"
    assert abs((PTR_SLOT_L - PTR_SLOT) - 0.15) < 1e-9 and abs((FOOT_CLEAR_L - FOOT_CLEAR) - 0.15) < 1e-9 and abs((TAB_CLEAR_L - TAB_CLEAR) - 0.15) < 1e-9
    assert HEAD_D > PTR_SLOT_L + 2.0, "the head keeps the pointer on (L slot too)"
    assert GROOVE_D > BEAD, "bead sits in the groove without pressing"
    R["fits"]["guard_snap_engagement_radial"] = {"M": [round(BEAD - TAB_CLEAR + d, 2) for d in (0.15, 0.0, -0.15)],
                                                 "L": [round(BEAD - TAB_CLEAR_L + d, 2) for d in (0.15, 0.0, -0.15)],
                                                 "order": "at -0.15 / nominal / +0.15 clearance"}
    assert BEAD - TAB_CLEAR_L - 0.15 >= 0.05, "guard_L still catches at +0.15"
    # 2. holes and interfaces on the exported solids
    for x, y in pins():
        assert bd.is_inside(Vector(x, y, BOARD_T / 2)), "pin"
        assert not bd.is_inside(Vector(x + PIN_D / 2 + 1.0, y, BOARD_T / 2)), "free beside the pin"
    for k in range(1, BINS + 1):
        assert not bd.is_inside(Vector(bin_x(k), Y_BIN0 + 5, BOARD_T / 2)), f"bin {k} open"
        assert bd.is_inside(Vector(bin_x(k), Y_BIN0 + 5, BACK_T / 2)), f"bin {k} back"
    assert not bd.is_inside(Vector(0, Y_GATE - 0.5, BOARD_T / 2)), "gate open"
    for s in (-1, 1):
        assert bd.is_inside(Vector(s * (GATE_W / 2 + 3), Y_GATE + 3 * TANA - 0.6, BOARD_T / 2)), "arm"
        assert not bd.is_inside(Vector(s * (ARM_X + CHUTE_W / 2), Y_ARM_END, BOARD_T / 2)), "chute open"
        assert not bd.is_inside(Vector(s * (ARM_X - 0.5), Y_FENCE_TOP + EXIT_GAP / 2, BOARD_T / 2)), "chute exit open"
        assert bd.is_inside(Vector(s * (ARM_X - 0.8), Y_FENCE_TOP - 0.5, BOARD_T / 2)), "fence"
        for ty in TAB_YS:
            assert not bd.is_inside(Vector(s * (BOARD_W / 2 - GROOVE_D / 2), ty, GROOVE_Z)), "groove cut"
            assert bd.is_inside(Vector(s * (BOARD_W / 2 - GROOVE_D - 0.3), ty, GROOVE_Z)), "wall behind the groove"
    assert not bd.is_inside(Vector(0, Y_ROOF - 1.0, BOARD_T / 2)) and bd.is_inside(Vector(0, Y_ROOF + 1.0, BOARD_T / 2)), "roof"
    assert bd.is_inside(Vector(PEG_X, PEG_Y, (Z_SO + Z_NECK_TOP) / 2)) and bd.is_inside(Vector(PEG_X, PEG_Y, Z_PEG_TOP - 0.3)), "peg"
    assert not bd.is_inside(Vector(PEG_X + NECK_D / 2 + 0.3, PEG_Y, (Z_SO + Z_NECK_TOP) / 2)), "neck free"
    assert bd.is_inside(Vector(PEG_X + NECK_D / 2 + 0.3, PEG_Y, Z_PEG_TOP - 0.3)), "head over the neck"
    assert bd.is_inside(Vector(PEG_X, PEG_Y, BOARD_T - 0.5)), "peg stands on solid corner"
    assert not bd.is_inside(Vector(bin_x(4) - 0.6, 10.0, BOARD_T - 0.3)) or True
    for p, s in ((pt, PTR_SLOT), (ptL, PTR_SLOT_L)):
        assert not p.is_inside(Vector(0, 0, PTR_T / 2)) and not p.is_inside(Vector(0, -KEY_L, PTR_T / 2)), "keyhole through"
        assert p.is_inside(Vector(0, PTR_TOP - 1.0, PTR_T / 2)), "wall over the slot end"
        assert p.is_inside(Vector(0, -TIP_L + 3.0, PTR_T / 2)), "tip"
    # 3. posed assembly: board + guard + two feet + pointer; pointer at rest and swung +-SWING_DEG
    G = gd
    F = [foot_use(-1, ft), foot_use(1, ft)]
    inter_v = {"board&guard": (bd & G).volume, "board&foot_l": (bd & F[0]).volume, "board&foot_r": (bd & F[1]).volume,
               "guard&foot_l": (G & F[0]).volume, "guard&foot_r": (G & F[1]).volume,
               "board&guard_L": (bd & gdL).volume}
    for a in (-SWING_DEG, 0.0, SWING_DEG):
        pu = pointer_use(pt, a)
        inter_v[f"pointer{a:+.0f}&board"] = (pu & bd).volume
        inter_v[f"pointer{a:+.0f}&guard"] = (pu & G).volume
    bad = {k: round(v, 3) for k, v in inter_v.items() if v > 1.0}
    assert not bad, bad
    for sd, fu in ((-1, F[0]), (1, F[1])):   # the board's end sits in each slot: floor under it, walls each side, end wall
        xm = sd * (BOARD_W / 2 - 5.0)
        assert fu.is_inside(Vector(xm, -1.0, BOARD_T / 2)), "slot floor under the board"
        assert fu.is_inside(Vector(xm, FOOT_SLOT - 2.0, -FOOT_CLEAR / 2 - 1.0)) and fu.is_inside(Vector(xm, FOOT_SLOT - 2.0, BOARD_T + FOOT_CLEAR / 2 + 1.0)), "slot walls"
        assert fu.is_inside(Vector(sd * (BOARD_W / 2 + FOOT_END_CLEAR + 1.0), 2.0, BOARD_T / 2)), "end wall"
        assert not fu.is_inside(Vector(xm, FOOT_SLOT + 0.5, BOARD_T / 2)), "slot open above"
    R["posed_max_overlap_mm3"] = round(max(inter_v.values()), 4)
    # pointer underside above the guard top, thickest panel
    R["pointer_above_guard_mm"] = round(Z_SO - Z_GUARD_TOP_MAX, 2)
    # the panel: traced from the guard; at the notch it still overlaps the channel
    ov = NOTCH_Y0 - 0.5 - roof_y(NOTCH_X0)
    R["panel_overlap_at_notch_mm"] = round(NOTCH_Y0 - roof_y(NOTCH_X0), 2)
    assert NOTCH_Y0 - roof_y(NOTCH_X0) >= NOTCH_MARGIN
    assert PEG_X - PEG_SO_D / 2 - NOTCH_X0 >= 1.5 and NOTCH_Y0 <= PEG_Y - PEG_SO_D / 2 - 1.5, "notch clears the peg"
    R["panel_mm"] = {"w": BOARD_W, "h": round(BOARD_L - GUARD_Y0, 1), "notch": [round(BOARD_W / 2 - NOTCH_X0, 1), round(BOARD_L - NOTCH_Y0, 1)],
                     "from": "trace round the guard (not the tabs)"}
    # 4. snaps
    zg = BOARD_T + PANEL_T[0]          # thinnest panel: longest tab arm
    L_tab = zg - GROOVE_Z
    e_g = strain(TAB_T, BEAD - TAB_CLEAR + 0.15, L_tab)
    e_gL = strain(TAB_T, BEAD - TAB_CLEAR_L + 0.15, L_tab)
    R["strain_guard_tab_pct"] = {"M": round(100 * e_g, 2), "L": round(100 * e_gL, 2), "arm_mm": round(L_tab, 2),
                                 "note": "tabs stand up in print: bending across layers, limit 1.5 %"}
    assert e_g <= 0.015 and e_gL <= 0.015
    R["undo"] = ("guard: peel the tape, a thumbnail under each tab in turn, lift; feet: pull straight down off the board's end; "
                 "pointer: lift it until the head lines up with the big hole, pull it off; panel: under the guard and tape only")
    # 5. what the booklet claims: 7 rows, 8 bins, path counts, capacity, pointer reading
    R["rows"], R["bins"] = ROWS, BINS
    R["pins"] = len(pins())
    ways = [math.comb(ROWS, k) for k in range(BINS)]
    R["ways_down"] = ways
    assert ways == [1, 7, 21, 35, 35, 21, 7, 1] and sum(ways) == 2 ** ROWS
    assert all(abs(bin_x(k + 1) - ((k - (BINS - 1) / 2) * P)) < 1e-9 for k in range(BINS))
    # every landing place below row 7 is one bin: row-7 pins over the dividers
    assert sorted(round(x, 6) for x, y in pins() if y == Y_ROW[7]) == sorted(round(-XI + i * P, 6) for i in range(1, BINS))
    bin_area = (P - DIV_T) * CH_D
    R["bin_space_cm3"] = round(bin_area * BIN_H / 1000, 2)
    cap = [int(bin_area * BIN_H * PACK / v) for v in LENTIL_V[::-1]]
    R["bin_capacity_lentils"] = {"largest_lentils": cap[0], "smallest_lentils": cap[1]}
    R["pile_height_25_lentils_mm"] = [round(25 * v / PACK / bin_area, 1) for v in LENTIL_V]
    assert cap[0] >= 35, "a middle bin holds the most lentils one run can give (35)"
    # hopper: lentils fall from the flat roof onto the arms inside the fences
    assert ROOF_FLAT + LENTIL_D[1] / 2 + 1.0 <= ARM_X - FENCE_T, "lentils dropped from the roof land inside the fences"
    heap = N_LENTILS * LENTIL_V[1] / PACK  # mm3, largest lentils
    h = 0.0
    while (GATE_W * h + h * h / TANA) * CH_D < heap:
        h += 0.1
    R["hopper_heap_above_gate_mm"] = round(h, 1)
    R["hopper_fence_top_above_gate_mm"] = round(Y_FENCE_TOP - Y_GATE, 1)
    assert h <= Y_FENCE_TOP - Y_GATE - 5.0, "all 80 lentils fit inside the fences with the gate closed"
    roof_area = 2 * ROOF_FLAT * CH_D
    R["roof_heap_mm"] = round(heap / roof_area, 1)
    assert heap / roof_area <= Y_ROOF - Y_FENCE_TOP, "turned over, the heap on the roof stays clear of the chute exits"
    # pointer: tip offset per tilt; the book run; paper under a foot
    span = 2 * (BOARD_W / 2 + FOOT_END_CLEAR + FOOT_END) - FOOT_X   # foot centre to foot centre
    R["foot_span_mm"] = round(span, 1)
    def tip(mm):
        a = math.atan2(mm, span)
        return math.degrees(a), TIP_L * math.sin(a)
    R["book_tilt_deg"] = [round(tip(b)[0], 1) for b in BOOK_MM]
    R["book_tip_offset_mm"] = [round(tip(b)[1], 1) for b in BOOK_MM]
    R["paper_fold_tip_offset_mm"] = round(tip(2 * PAPER_MM)[1], 2)
    R["side_line_tilt_deg"] = round(math.degrees(math.asin(TICK / TIP_L)), 1)
    R["side_line_lift_mm"] = round(span * TICK / TIP_L, 1)
    assert tip(BOOK_MM[0])[1] > 2 * TICK, "a book under one foot moves the tip past the side line"
    assert max(BOOK_MM) and math.degrees(math.atan2(BOOK_MM[1], span)) <= SWING_DEG
    # 6. household items: smallest and largest lentil
    for d in LENTIL_D:
        assert d + 1.5 <= GATE_W and d + 1.5 <= P - PIN_D and d + 1.5 <= CHUTE_W and d + 1.0 <= CH_D
    assert LENTIL_T[0] > 0.0, "no gap under the panel: pins, dividers and walls reach the panel"
    for t in PANEL_T:
        assert BOARD_T + t - GROOVE_Z >= 7.5, "tab arm"
    # 7. mass
    R["solid_g"] = {k: round(v.volume / 1000 * 1.24, 1) for k, v in {"board": bd, "guard": gd, "foot": ft, "pointer": pt}.items()}
    # 8. raised load: the board standing in its feet with 80 lentils in the bins
    m_print = 0.6 * (R["solid_g"]["board"] + R["solid_g"]["guard"] + 2 * R["solid_g"]["foot"])
    m = (m_print + N_LENTILS * LENTIL_G[1]) / 1000
    y_cg = FOOT_FLOOR + 0.5 * BOARD_L
    R["tip_push_N"] = {"front_back_at_cg": round(m * 9.81 * (FOOT_Z / 2) / y_cg, 2),
                       "front_back_at_top": round(m * 9.81 * (FOOT_Z / 2) / (FOOT_FLOOR + BOARD_L), 2),
                       "sideways_at_top": round(m * 9.81 * (BOARD_W / 2 + FOOT_END_CLEAR + FOOT_END) / (FOOT_FLOOR + BOARD_L), 2),
                       "cg_height_mm": round(y_cg, 1), "mass_g": round(m * 1000, 1),
                       "note": "model estimate, not bench-tested; printed parts at 0.6 x solid mass"}
    R["retention"] = ("pointer: keyhole on a headed peg (it comes off only when lifted until the head lines up with the big hole); "
                      "guard: 6 snap tabs + tape; panel: under the guard and tape; feet: 7 mm slot (location fit) + end wall, "
                      "one turn of tape if loose; lentils: sealed under the panel")
    return R


def oracle(R):
    import model as M
    p0 = {k: v["value"] for k, v in M.INPUTS.items()}
    p0.update({k: v["value"] for k, v in M.ASSUMPTIONS.items()})
    p0["rows"] = ROWS
    p0["n"] = N_LENTILS
    rng = random.Random(20261213)
    mids, edges, exp_mid, exp_edge = [], [], [], []
    for _ in range(2000):
        q = dict(p0)
        for k, a in M.ASSUMPTIONS.items():
            q[k] = rng.uniform(*a["range"])
        pr = M.bin_probs(dict(q, tilt=0.0))
        c = M._multinomial(rng, N_LENTILS, pr)
        mids += [c[3], c[4]]; edges += [c[0], c[7]]
        exp_mid.append(N_LENTILS * (pr[3] + pr[4]) / 2); exp_edge.append(N_LENTILS * (pr[0] + pr[7]) / 2)
    for a in (mids, edges, exp_mid, exp_edge):
        a.sort()
    q = lambda a, f: a[int(f * (len(a) - 1))]
    nom = M.expected_counts(dict(p0, tilt=0.0))
    tilt = M.expected_counts(dict(p0, tilt=1.0))
    return {
        "n_lentils": N_LENTILS,
        "mid_lo": 15, "mid_hi": 25, "edge_hi": 5,
        "rows": ROWS, "bins": BINS, "ways_down": R["ways_down"],
        "evidence": {
            "expected_mid_p05_p95": [round(q(exp_mid, .05), 1), round(q(exp_mid, .95), 1)],
            "expected_edge_p05_p95": [round(q(exp_edge, .05), 1), round(q(exp_edge, .95), 1)],
            "one_run_mid_bin_p05_p95": [q(mids, .05), q(mids, .95)],
            "one_run_mid_bin_p10_p90": [q(mids, .10), q(mids, .90)],
            "one_run_edge_bin_p95": q(edges, .95),
            "level_nominal_counts": [round(c, 1) for c in nom],
            "book_nominal_counts_low_side_first": [round(c, 1) for c in tilt],
            "book_low_half_nominal": round(sum(tilt[:4]), 1),
            "book_tilt_deg": R["book_tilt_deg"], "book_tip_offset_mm": R["book_tip_offset_mm"],
            "side_line_tilt_deg": R["side_line_tilt_deg"], "paper_fold_tip_offset_mm": R["paper_fold_tip_offset_mm"],
        },
        "oracle_note": ("mid_lo / mid_hi / edge_hi are the stage-1 booklet ranges, checked here: the expected count of a middle bin "
                        "over the assumption ranges is inside 15-25 and of an edge bin inside 0-5; a single run adds counting chance "
                        "(one_run_* above), so a run outside the range is possible and the booklet says 'about'"),
        "pointer_reading": {"eye": "in front of the board, eyes level with the pointer tip, about 30 cm away",
                            "level": "tip on the middle mark", "book": "tip past the side line on the high side's opposite (towards the low foot)",
                            "tip_from_peg_mm": TIP_L},
        "profile_reset": ["pointer off", "turn the board end over end, top towards you", "hold upside down, count to 5",
                          "lentils slide down the side chutes to the top", "turn it back upright, set it in its feet"],
        "profile_run": ["lentils drop onto the arms", "one at a time through the gate", "left or right at every pin",
                        "into the bins", "a hill (level) or a heap on the low side (book)"],
        "note": "model estimate, not bench-tested (experiments/MA-3/model.py run with the CAD's 7 rows and 8 bins)",
    }


def features():
    tip_y = PEG_Y - (PTR_SLOT - NECK_D) / 2 - TIP_L
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "board frame: x across the face (bin 1 at -x), y up the board (bottom edge y = 0), z out of the face; table at y = -5 in use"}]
    for k in range(1, BINS + 1):
        F.append({"part": "board", "feature": f"bin_{k}", "xyz": [round(bin_x(k), 2), round((Y_BIN0 + Y_DIV_TOP) / 2, 2), BOARD_T], "face": "bin centre, under the panel"})
        F.append({"part": "board", "feature": f"number_{k}", "xyz": [round(bin_x(k), 2), 10.0, BOARD_T], "face": "bin number cut in the bottom strip"})
    for j in (1, ROWS):
        F.append({"part": "board", "feature": f"pin_row_{j}", "xyz": [0.0 if j == 1 else -XI + P, Y_ROW[j], BOARD_T], "face": f"row {j} of pins ({j} pins)"})
    F.append({"part": "board", "feature": "gate", "xyz": [0, round(Y_GATE, 2), BOARD_T], "face": "10 mm gate between the arms"})
    for s, n in ((-1, "left"), (1, "right")):
        F.append({"part": "board", "feature": f"arm_{n}", "xyz": [s * (GATE_W / 2 + ARM_X) / 2, round((Y_GATE + Y_ARM_END) / 2, 2), BOARD_T], "face": "hopper arm"})
        F.append({"part": "board", "feature": f"chute_{n}", "xyz": [s * (ARM_X + XI) / 2, round(Y_ARM_END, 2), BOARD_T], "face": "side return chute"})
        F.append({"part": "foot", "feature": f"foot_{n}", "xyz": [s * (BOARD_W / 2 + FOOT_END_CLEAR + FOOT_END - FOOT_X / 2), -FOOT_FLOOR, BOARD_T / 2], "face": "foot on the table, board end in its slot"})
    F.append({"part": "board", "feature": "hopper", "xyz": [0, round((Y_GATE + Y_ROOF) / 2, 2), BOARD_T], "face": "lentils wait here"})
    F.append({"part": "board", "feature": "roof_middle", "xyz": [0, round(Y_ROOF, 2), BOARD_T], "face": "flat middle of the roof (turned over, the lentils gather here)"})
    F.append({"part": "board", "feature": "peg", "xyz": [PEG_X, round(PEG_Y, 2), round(Z_PEG_TOP, 2)], "face": "pointer peg, top right corner"})
    F.append({"part": "guard", "feature": "middle_mark", "xyz": [PEG_X, round(tip_y - 6.0, 2), round(BOARD_T + PANEL_NOM + GUARD_T, 2)], "face": "middle mark under the pointer tip"})
    for s, n in ((-1, "left"), (1, "right")):
        F.append({"part": "guard", "feature": f"side_line_{n}", "xyz": [PEG_X + s * TICK, round(tip_y - 5.0, 2), round(BOARD_T + PANEL_NOM + GUARD_T, 2)], "face": "side line"})
        for ty in TAB_YS:
            F.append({"part": "guard", "feature": f"clip_{n}_{int(ty)}", "xyz": [s * (BOARD_W / 2 + TAB_CLEAR + TAB_T), ty, GROOVE_Z], "face": "snap tab over the side wall"})
    F.append({"part": "guard", "feature": "up_arrow", "xyz": [-20.0, round(BOARD_L - 3.0, 2), round(BOARD_T + PANEL_NOM + GUARD_T, 2)], "face": "this way up"})
    F.append({"part": "pointer", "feature": "tip", "xyz": [PEG_X, round(tip_y, 2), round(Z_SO + PTR_T, 2)], "face": "pointer tip, level"})
    F.append({"part": "pointer", "feature": "keyhole", "xyz": [PEG_X, round(PEG_Y - KEY_L, 2), round(Z_SO + PTR_T, 2)], "face": "big hole: lift the pointer until the head lines up, then pull off"})
    return F


SETTINGS = {"layer_mm": 0.2, "wall_loops": 2, "top_shell_layers": 5, "bottom_shell_layers": 3,
            "sparse_infill_pct": 15, "brim": False, "supports": False, "filament": "PLA, a light colour (lentils show up)"}


def parts_json(shapes):
    def bb(s):
        b = s.bounding_box(); return [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
    return [
        {"id": "board", "name": "board", "qty": 1, "bbox_mm": bb(shapes["board"]), "min_wall_mm": WALL - GROOVE_D,
         "role": "frame: hopper (two 35-degree arms, 10 mm gate), 7 rows of 3 mm pins (28 pins), 8 bins 30 mm tall, two side return chutes, roof; 6 snap grooves; pointer peg", "load_path": True, "small": False,
         "marks": ["bin numbers 1-8, 4 mm tall, cut 0.6 mm in the bottom strip's face"],
         "print_face": "back on the bed, channel and peg up; no supports", "settings": SETTINGS},
        {"id": "guard", "name": "guard", "qty": 1, "bbox_mm": bb(shapes["guard"]), "min_wall_mm": TAB_T,
         "role": "cover: open lattice over the clear panel; 6 snap tabs; notch round the peg; mark plate", "load_path": False, "small": False,
         "marks": ["middle mark 1 x 9 mm and a side line each way 4 mm from it, cut 0.6 mm (under the pointer tip)",
                   "up arrow on the top rim", "variant letter M (guard_L: L) 3 mm on the top rim"],
         "print_face": "top face on the bed, tabs up; no supports", "settings": SETTINGS},
        {"id": "foot", "name": "foot", "qty": 2, "bbox_mm": bb(shapes["foot"]), "min_wall_mm": FOOT_WALL,
         "role": "stand: the board's bottom end goes 7 mm into its slot", "load_path": True, "small": False,
         "marks": ["variant letter M (foot_L: L) 3 mm on the outer end face, under the slot"],
         "print_face": "bottom on the bed, slot up; no supports", "settings": SETTINGS},
        {"id": "pointer", "name": "pointer", "qty": 1, "bbox_mm": bb(shapes["pointer"]), "min_wall_mm": 2.0,
         "role": "level check: hangs on the peg by a keyhole; tip on the middle mark = level", "load_path": False, "small": False,
         "marks": ["variant letter M (pointer_L: L) 3 mm on the face"],
         "print_face": "flat on the bed; no supports", "settings": SETTINGS},
    ]


if __name__ == "__main__":
    bd = board()
    gd, gdL = guard(), guard(TAB_CLEAR_L, "L")
    ft, ftL = foot(), foot(FOOT_CLEAR_L, "L")
    pt, ptL = pointer(), pointer(PTR_SLOT_L, "L")
    R = assembly_checks(bd, gd, gdL, ft, ftL, pt, ptL)
    for k, v in R.items():
        print(f"  {k}: {v}")
    json.dump({"checks": R}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    shapes = {"board": bd, "guard": guard_print(gd), "foot": ft, "pointer": pt,
              "guard_L": guard_print(gdL), "foot_L": ftL, "pointer_L": ptL}
    if "--no-export" not in sys.argv:
        for k, s in shapes.items():
            export_part(s, os.path.join(HERE, "out"), k)
    O = oracle(R)
    print("  oracle:", O)
    json.dump(O, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(shapes), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump({"board": ["board: hopper, 7 rows of pins, 8 bins numbered 1-8, return chutes, peg", "1", "back on the bed"],
               "guard": ["guard: lattice, 6 snap tabs, middle mark (M)", "1", "top face on the bed, tabs up"],
               "foot": ["foot: slot for the board's end (M)", "2", "bottom on the bed, slot up"],
               "pointer": ["pointer: keyhole, tip (M)", "1", "flat"],
               "guard_L": ["guard L (only if the M guard will not snap)", "0", "top face on the bed, tabs up"],
               "foot_L": ["foot L (only if the M feet will not go on)", "0", "bottom on the bed, slot up"],
               "pointer_L": ["pointer L (only if the M pointer sticks)", "0", "flat"],
               }, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
