#!/usr/bin/env python3
"""AC-3 The Dancing Pendulums: parametric parts (build123d), stage 2A, run 5 (s2a-r5-AC-3, 2026-12-04).

Original design, redesign from concept (spec section 11): no outside geometry, no outside numbers. Run:
    .venv/bin/python experiments/AC-3/cad/ac_3.py

ONE ZERO (spec section 13, model.py): z = 0 is the BEAM LINE, the underside of the beam halves, where every string comes
out of its hole. Every length is measured DOWN from it to the middle of a bob (the centre of the bob's middle hole).
The gauge's top edge is held flat against the same underside, so its lines share the zero.
Assembly coordinates (mm): x along the row of bobs (bob 1, the longest, on the child's LEFT at -x); y front to back,
the child sits at -y (in front), the stand posts are at the back (+y); z up, z = 0 the beam line, the table at
z = -BEAM_H. Every part is built in its own print frame and placed into the assembly by place_*().

Parts (names and counts as in contract.json): stand x2, beam half x2 (one file, the second turned round), bob x6,
heavy bob x1 (two M8 washers sealed inside by a print pause), gauge x1. No fit variants (spec section 6).

HOW A BOB STAYS ON: the string loop sits at the top of a bent slot in the disc (the seat, 13 mm above the middle hole).
The bob hangs from it, so its weight presses the seat down on the string; to come off, the string must first go 2 mm
DOWN the slot (the bob lifted 2 mm against its weight) before it can leave sideways at the rim (assembly_checks: hook_lip).
"""
import importlib.util
import math
import os
import sys

from build123d import (Box, Cone, Cylinder, Location, Plane, Polygon, Pos, Rot, chamfer, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

OUT = os.path.join(HERE, "out")


def load_model():
    spec = importlib.util.spec_from_file_location("ac3_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = load_model()

# ---------------------------------------------------------------- the experiment (model.py; never a fit, never retyped)
LENGTHS = MODEL.LENGTHS          # beam line -> middle of bob 1..6, mm (the gauge lines)
BEAM_H = MODEL.BEAM_H            # beam line above the table, mm, with the nominal skewer
D_EYE = MODEL.D_EYE              # string loop (hook seat) -> middle of the bob, mm
PITCH = MODEL.PITCH              # pendulum spacing along the row, mm
BOB_R, BOB_T = MODEL.R_BOB, MODEL.T_BOB
BOB_X = [PITCH * (i - 3.5) for i in range(1, 7)]   # bob 1 .. bob 6 along x
V_HALF = 14.0                    # each pendulum's two string holes are 2 x 14 = 28 mm apart along the row

# ---------------------------------------------------------------- bought objects (ranges the fits must hold)
SKEWER_D = (3.0, 3.5, 4.0)       # wooden skewer: thinnest allowed (the gauge's check hole), nominal, thickest
STRING_D = (0.5, 1.0, 1.5)       # thin string: thinnest, nominal, thickest allowed
WASHER_OD = 16.0                 # M8 flat washer (ISO 7089 / DIN 125 size): outside diameter
WASHER_ID = 8.4                  # its hole
WASHER_T = (1.4, 1.6, 1.8)       # its thickness: thinnest, nominal, thickest (one washer)
WASHER_N = 2

# ---------------------------------------------------------------- skewer holes (fit with a bought object; free fit)
SKEWER_HOLE_D = 4.3              # free fit on the 4.0 skewer (+0.15 bought-object rule, +0.15 free); loose: one turn of tape
SKEWER_Y = 25.0                  # front skewer at y = -25, back skewer at y = +25 (50 mm apart)
TEARDROP_FLAT = 0.45             # beam rails: the horizontal hole's top is a 45-degree teardrop cut flat 0.45 mm above the circle
RAIL_HOLE_Z = 4.5                # skewer hole axis above the beam line (in the beam half's rails)
STAND_HOLE_CH = 0.4              # first-layer chamfer on the stand's skewer holes (bed face)

# ---------------------------------------------------------------- beam half (one part, printed twice; the second is turned round)
STAND_IN = 106.0                 # inner face of each stand, |x|
BEAM_END_CLR = 0.25              # free: each beam half is 0.25 mm short of its stand (no squeeze at +0.15)
BEAM_L = STAND_IN - BEAM_END_CLR # 105.75: half A from x = -105.75 to 0, half B from 0 to +105.75
TUBE_WALL = 1.6                  # skewer tube wall round the 4.3 hole (shrink pass: short tube segments, not full rails)
TUBE_WALL_MARK = 2.2             # middle segments: thicker outer wall where the dots are cut (1.6 left behind a dot)
TUBE_R = SKEWER_HOLE_D / 2 + TUBE_WALL   # 3.95: tube outline half-width; square below the axis, 45-degree roof above
TUBE_SEG = 6.0                   # tube segment length at each beam end (along x)
TUBE_SEG_MID = 12.0              # tube segment under each pendulum's middle (carries the dots)
RAIL_Y1 = SKEWER_Y + SKEWER_HOLE_D / 2 + TUBE_WALL_MARK   # 29.35: front and back faces of the middle (dotted) tube segments
WEB_T = 2.0                      # web between the rails: its underside is the beam line (z = 0)
WEB_SOLID = 6.0                  # web strip |y| <= 6 (strings, cleats, the gauge's top edge)
RIB_W = 3.0                      # ribs from the web strip to each tube segment
STRING_HOLE_D = 2.0              # free fit for string up to 1.5 mm (+0.5)
CLEAT_Y = 0.0                    # cleats in line with the string holes (on the row's middle line)
CLEAT_IN = 7.0                   # each cleat 7 mm in from its hole towards the pendulum's middle (the string runs along the top to it)
CLEAT_D = 6.0                    # cleat neck: the string wraps here (two wraps ~ 38 mm of string)
CLEAT_NECK_H = 4.5               # neck height above the web (two wraps of 1.5 mm string and a strip of tape)
CLEAT_CAP_D = 8.5                # cap that keeps the wraps on
CLEAT_CAP_UNDER = 1.25           # cap underside: 1.5 out over 1.5 up = 45 degrees
CLEAT_CAP_TOP = 0.8
EDGE_TOL = 0.01                  # edge-selection tolerance (not a fit)
EDGE_CH = 0.4                    # first-layer chamfer (bed-face edges of every bore and of the outer outline)

# ---------------------------------------------------------------- marks (geometry, cut)
MARK_DEPTH = 0.6
DOT_D = 3.0                      # dots on the beam halves' front faces: 1-3 on half A, 4-6 on half B
DOT_PITCH = 4.0
DOT_Z = 2.25                     # dot centres on the tubes' upright front / back faces (z 0 .. 4.5)
NUM_H = 4.0                      # gauge numbers 1-6
LINE_W = 0.8                     # gauge lines

# ---------------------------------------------------------------- stand (one part, printed twice; the second is the mirror)
STAND_T = 4.5                    # plate thickness (x)
FOOT_Y = 70.0                    # foot bar from y = -70 to +70 on the table
FOOT_H = 4.0
FLANGE_W = 12.0                  # outward tabs at both ends of the foot (a footprint across x and the place for the tape)
FLANGE_T = 2.0
FLANGE_TAB = 16.0                # length of each tab along the foot
POST_Y0, POST_Y1 = 26.0, 33.0    # post at the back, behind the back skewer: the front and the ruler's path stay open
HEAD_FRONT = -29.0               # head bar from y = -29 to the post's back face
HEAD_HALF_H = 4.0                # head bar: 4 mm above and below the skewer hole axis (1.85 mm wall)
GUSSET = 10.0

# ---------------------------------------------------------------- bob (one part, printed six times) and heavy bob
MID_HOLE_D = 4.0                 # middle hole: the length mark (sighting hole, not a fit)
HOOK_W = 2.5                     # slot width: free fit for string up to 1.5 mm (+1.0)
HOOK_DIP = (5.5, -2.05)          # slot: from the seat 5.5 mm sideways and 2.05 mm DOWN to the dip (the lip) ...
HOOK_EXIT = (5.5, 1.4)           # ... then up and out to the rim
COM_ITER = 4                     # the middle hole is put on the disc's centre of mass (solid density), so L is to the mass centre
HB_T = 7.0                       # heavy bob: 1.6 floor + 3.8 pocket + 1.6 roof
HB_FLOOR = 1.6
POCKET_CLR = 0.8                 # pocket on the washer's outside: free (0.4 a side)
PEG_CLR = 0.4                    # peg in the washer's hole: free (0.2 a side), centres the washers
POCKET_SPARE = 0.2               # pocket height over two of the thickest washers
POCKET_D = WASHER_OD + POCKET_CLR
PEG_D = WASHER_ID - PEG_CLR
POCKET_H = WASHER_N * WASHER_T[2] + POCKET_SPARE
VENT_OVERLAP = 0.2               # the slit runs 0.1 mm into the pocket and the middle hole (a clean cut)
VENT_W = 1.0                     # slit from the pocket into the middle hole (one connected solid; nothing passes 1 mm)
RING_R = 12.9                    # ring mark on both faces of the heavy bob (middle radius)
RING_W = 1.2
LAYER = 0.2                      # layer height of the stock profiles (print pause height)

# ---------------------------------------------------------------- gauge
GAUGE_L, GAUGE_W, GAUGE_T = 134.0, 16.0, 2.0
GAUGE_SLOT = (4.0, 9.0)          # window across x (from the gauge's left edge): the bob's middle hole shows through it
GAUGE_SLOT_TOP = LENGTHS[-1] - 8.0
GAUGE_SLOT_BOT = LENGTHS[0] + 6.0
GAUGE_NUM_X = 12.5
CHECK_HOLE_D = 3.0               # skewer check: a skewer that slides through is too thin (go / no-go)
CHECK_HOLE_POS = (12.5, -30.0)
ARROW_H = 5.0                    # "this edge up" triangle under the top edge

# ---------------------------------------------------------------- outside sources: none (redesign from concept)

R_H = SKEWER_HOLE_D / 2


def skewer_drop_rail(d):
    """skewer axis above the rail hole axis when the beam hangs on it (the skewer sits in the teardrop's 45-degree roof)"""
    return math.sqrt(2) * (R_H - d / 2)


def skewer_drop_stand(d):
    """skewer axis below the stand hole axis (the skewer rests on the round hole's bottom)"""
    return R_H - d / 2


STAND_HOLE_Z = RAIL_HOLE_Z + skewer_drop_rail(SKEWER_D[1]) + skewer_drop_stand(SKEWER_D[1])   # assembly z
STAND_HOLE_H = BEAM_H + STAND_HOLE_Z                                                         # above the table


def beam_line_above_table(d):
    return STAND_HOLE_H - skewer_drop_stand(d) - skewer_drop_rail(d) - RAIL_HOLE_Z


def _face(pts):
    return Polygon(*pts, align=None)


def _shapely_face(geom):
    from shapely.geometry.polygon import orient
    polys = list(geom.geoms) if hasattr(geom, "geoms") else [geom]
    out = None
    for p in polys:
        p = orient(p, 1.0)
        f = _face(list(p.exterior.coords)[:-1])
        for h in p.interiors:
            f = f - _face(list(h.coords)[:-1])
        out = f if out is None else out + f
    return out


def _bed_chamfer(part, pred, size=EDGE_CH):
    e = [ed for ed in part.edges() if pred(ed)]
    if not e:
        return part
    return chamfer(e, size)


# ================================================================ stand
def stand_profile():
    """(Y = assembly y, X... ) local sketch: local X = assembly y, local Y = height above the table"""
    from shapely.geometry import Polygon as SP
    from shapely.ops import unary_union
    hz = STAND_HOLE_H
    top = hz + HEAD_HALF_H
    g = [SP([(-FOOT_Y, 0), (FOOT_Y, 0), (FOOT_Y, FOOT_H), (-FOOT_Y, FOOT_H)]),
         SP([(POST_Y0, 0), (POST_Y1, 0), (POST_Y1, top), (POST_Y0, top)]),
         SP([(HEAD_FRONT, hz - HEAD_HALF_H), (POST_Y1, hz - HEAD_HALF_H), (POST_Y1, top), (HEAD_FRONT, top)]),
         SP([(POST_Y0, FOOT_H), (POST_Y0 - GUSSET, FOOT_H), (POST_Y0, FOOT_H + GUSSET)]),
         SP([(POST_Y1, FOOT_H), (POST_Y1 + GUSSET, FOOT_H), (POST_Y1, FOOT_H + GUSSET)]),
         SP([(POST_Y0, hz - HEAD_HALF_H), (POST_Y0 - GUSSET / 2, hz - HEAD_HALF_H), (POST_Y0, hz - HEAD_HALF_H - GUSSET / 2)])]
    return unary_union(g)


def stand():
    """print frame: plate on the bed (local z 0..STAND_T, its bed face is the stand's INNER face), flange up.
    local x = assembly y, local y = height above the table."""
    s = extrude(_shapely_face(stand_profile()), STAND_T)
    for e in (-1, 1):
        s += Pos(e * (FOOT_Y - FLANGE_TAB / 2), FLANGE_T / 2, STAND_T + FLANGE_W / 2) * Box(FLANGE_TAB, FLANGE_T, FLANGE_W)
    for yy in (-SKEWER_Y, SKEWER_Y):
        s -= Pos(yy, STAND_HOLE_H, STAND_T / 2) * Cylinder(R_H, STAND_T + 2)
    s = _bed_chamfer(s, lambda ed: abs(ed.center().Z) < 1e-3 and
                     any(abs(math.hypot(ed.center().X - yy, ed.center().Y - STAND_HOLE_H)) < R_H + EDGE_TOL for yy in (-SKEWER_Y, SKEWER_Y)),
                     STAND_HOLE_CH)
    return s


def place_stand(s, side):
    """side +1: the right stand (x 106..112, flange outward to x 124); -1: the left stand (its mirror)."""
    pl = Plane(origin=(STAND_IN, 0, -BEAM_H), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    r = Location(pl) * s
    return r if side > 0 else r.mirror(Plane.YZ)


# ================================================================ beam half
def holes_x():
    """string holes of every pendulum: {bob: (x of hole A, x of hole B)}"""
    return {i + 1: (x - V_HALF, x + V_HALF) for i, x in enumerate(BOB_X)}


def cleats():
    """(bob, hole, x, y): hole A's cleat behind the row, hole B's in front"""
    out = []
    for b, (xa, xb) in holes_x().items():
        out += [(b, "A", xa + CLEAT_IN, CLEAT_Y), (b, "B", xb - CLEAT_IN, CLEAT_Y)]
    return out


def teardrop_face(r, flat):
    apex = r * math.sqrt(2)
    zf = r + flat
    w = apex - zf                       # half-width of the flat
    pts = []
    n = 24
    for k in range(n + 1):              # the circle from 45 deg (upper right) clockwise round the bottom to 135 deg
        a = math.radians(45 - k * 270 / n)
        pts.append((r * math.cos(a), r * math.sin(a)))
    pts = pts + [(-w, zf), (w, zf)]
    return pts


def tube_face(wall=TUBE_WALL):
    """outline of a skewer tube segment across the row (y, z): flat on the bed below the axis, a 45-degree roof above"""
    r, zc = SKEWER_HOLE_D / 2 + wall, RAIL_HOLE_Z
    top = zc + SKEWER_HOLE_D / 2 + TEARDROP_FLAT + TUBE_WALL
    w = r - (top - zc)                  # half-width of the flat top (negative -> pointed)
    w = max(w, TUBE_WALL / 2)
    return [(-r, 0), (r, 0), (r, zc), (w, top), (-w, top), (-r, zc)]


def tube_segments():
    """(x start, x end) of the tube segments of half A"""
    x0, x1 = -BEAM_L, 0.0
    segs = [(x0, x0 + TUBE_SEG), (x1 - TUBE_SEG, x1)]
    segs += [(x - TUBE_SEG_MID / 2, x + TUBE_SEG_MID / 2) for x in BOB_X if x0 < x < x1]
    return sorted(segs)


def beam_half():
    """half A in assembly coordinates: x from -BEAM_L to 0, underside (beam line) z = 0 on the bed."""
    x0, x1 = -BEAM_L, 0.0
    L = x1 - x0
    xc = (x0 + x1) / 2
    b = Pos(xc, 0, WEB_T / 2) * Box(L, 2 * WEB_SOLID, WEB_T)
    for a, c in tube_segments():
        tf = _face(tube_face(TUBE_WALL_MARK if c - a > TUBE_SEG + 0.1 else TUBE_WALL))
        for s in (1, -1):
            b += Pos((a + c) / 2, s * SKEWER_Y, 0) * extrude(Plane.YZ * tf, (c - a) / 2, both=True)
            rib_y0, rib_y1 = WEB_SOLID - 0.5, SKEWER_Y - TUBE_R + 0.5
            b += Pos((a + c) / 2, s * (rib_y0 + rib_y1) / 2, WEB_T / 2) * Box(min(RIB_W, c - a), rib_y1 - rib_y0, WEB_T)
    # skewer holes along x (teardrop, apex up)
    td = _face(teardrop_face(R_H, TEARDROP_FLAT))
    for s in (1, -1):
        b -= Pos(xc, s * SKEWER_Y, RAIL_HOLE_Z) * extrude(Plane.YZ * td, L / 2 + 2, both=True)
    # string holes (vertical) and first-layer chamfers on every bed-face edge (outline, holes)
    hx = [x for pair in holes_x().values() for x in pair if x0 < x < x1]
    for x in hx:
        b -= Pos(x, 0, WEB_T / 2) * Cylinder(STRING_HOLE_D / 2, WEB_T + 2)
    b = _bed_chamfer(b, lambda ed: abs(ed.center().Z) < 1e-3)
    # cleats
    for _, _, x, y in cleats():
        if x0 < x < x1:
            n = Pos(x, y, WEB_T + CLEAT_NECK_H / 2) * Cylinder(CLEAT_D / 2, CLEAT_NECK_H)
            u = Pos(x, y, WEB_T + CLEAT_NECK_H + CLEAT_CAP_UNDER / 2) * Cone(CLEAT_D / 2, CLEAT_CAP_D / 2, CLEAT_CAP_UNDER)
            t = Pos(x, y, WEB_T + CLEAT_NECK_H + CLEAT_CAP_UNDER + CLEAT_CAP_TOP / 2) * Cylinder(CLEAT_CAP_D / 2, CLEAT_CAP_TOP)
            b += n + u + t
    # dots on the middle tube segments: front face 1, 2, 3 at bobs 1-3; back face 6, 5, 4 (they face the child on half B, turned round)
    for i, x in enumerate(BOB_X):
        if not (x0 < x < x1):
            continue
        for face, n in ((-1, i + 1), (1, 6 - i)):
            for k in range(n):
                dx = (k - (n - 1) / 2) * DOT_PITCH
                yy = face * (RAIL_Y1 - MARK_DEPTH / 2)
                b -= Pos(x + dx, yy, DOT_Z) * Rot(90, 0, 0) * Cylinder(DOT_D / 2, MARK_DEPTH + 0.02)
    return b


def place_beam(b, which):
    """which 'A': as built (x -105.75..0, dots 1-3 to the child); 'B': turned round about z (x 0..105.75, dots 4-6)."""
    return b if which == "A" else Rot(0, 0, 180) * b


# ================================================================ bob and heavy bob
def hook_path(hole):
    """string-centre path of the hook slot in disc coordinates: seat -> dip -> exit beyond the rim.
    hole = (hx, hy) the middle hole; the seat's top is D_EYE + nominal string radius above it."""
    hx, hy = hole
    seat = (hx, hy + D_EYE + STRING_D[1] / 2 - HOOK_W / 2)      # slot centre at the seat (top of the slot)
    dip = (seat[0] + HOOK_DIP[0], seat[1] + HOOK_DIP[1])
    ux, uy = HOOK_EXIT
    n = math.hypot(ux, uy)
    ext = BOB_R + 4.0
    # walk from the dip along the exit direction until well past the rim
    t = 0.0
    while math.hypot(dip[0] + ux / n * t, dip[1] + uy / n * t) < ext:
        t += 0.1
    out = (dip[0] + ux / n * t, dip[1] + uy / n * t)
    return seat, dip, out


def rim_exit(hole):
    """where the slot's centre line crosses the rim"""
    _, dip, _ = hook_path(hole)
    ux, uy = HOOK_EXIT
    n = math.hypot(ux, uy)
    t = 0.0
    while math.hypot(dip[0] + ux / n * t, dip[1] + uy / n * t) < BOB_R:
        t += 0.01
    return (dip[0] + ux / n * t, dip[1] + uy / n * t)


def _disc(hole, thick, heavy):
    from shapely.geometry import LineString
    hx, hy = hole
    d = Pos(0, 0, thick / 2) * Cylinder(BOB_R, thick)
    seat, dip, out = hook_path(hole)
    slot = LineString([seat, dip, out]).buffer(HOOK_W / 2, quad_segs=8)
    d -= Pos(0, 0, -1) * extrude(_shapely_face(slot), thick + 2)
    d -= Pos(hx, hy, thick / 2) * Cylinder(MID_HOLE_D / 2, thick + 2)
    d = _bed_chamfer(d, lambda ed: abs(ed.center().Z) < 1e-3)
    if heavy:
        ring = (Pos(hx, hy, HB_FLOOR + POCKET_H / 2) * Cylinder(POCKET_D / 2, POCKET_H)) - \
               (Pos(hx, hy, HB_FLOOR + POCKET_H / 2) * Cylinder(PEG_D / 2, POCKET_H + 1))
        d -= ring
        d -= Pos(hx + PEG_D / 4 + MID_HOLE_D / 4, hy, HB_FLOOR + POCKET_H / 2) * Box(PEG_D / 2 - MID_HOLE_D / 2 + VENT_OVERLAP, VENT_W, POCKET_H)
        for z in (0.0, thick):
            r = (Pos(hx, hy, z) * Cylinder(RING_R + RING_W / 2, 2 * MARK_DEPTH)) - (Pos(hx, hy, z) * Cylinder(RING_R - RING_W / 2, 2 * MARK_DEPTH + 1))
            if z == 0.0:
                continue      # bed face: no ring (a flat ceiling at 0.6 mm is an avoidable bridge); top face only
            d -= r
    return d


def _com(part):
    from build123d import CenterOf
    c = part.center(CenterOf.MASS)
    return (c.X, c.Y)


def bob_hole(heavy=False):
    """middle hole on the centre of mass of the printed shape (solid density), so the gauge sets the length to it"""
    h = (0.0, 0.0)
    for _ in range(COM_ITER):
        p = _disc(h, HB_T if heavy else BOB_T, heavy)
        h = _com(p)
    return h


def bob():
    return _disc(BOB_HOLE, BOB_T, False)


def heavy_bob():
    return _disc(HB_HOLE, HB_T, True)


def place_bob(part, i, hole, thick, swing_mm=0.0, length=None):
    """bob i hung on its string: its middle hole at (x_i, 0, -L_i), its faces to the child (+-y), swung back
    (towards +y, away from the child) by swing_mm measured horizontally at the middle hole."""
    L = LENGTHS[i - 1] if length is None else length
    a = math.degrees(math.asin(max(-0.99, min(0.99, swing_mm / L))))
    hx, hy = hole
    return Rot(a, 0, 0) * Pos(BOB_X[i - 1], 0, -L) * Rot(90, 0, 0) * Pos(-hx, -hy, -thick / 2) * part


# ================================================================ gauge
def gauge():
    """print frame: x across (0..20), y along with the top edge at y = 0 and the lines at y = -L, back face on the bed,
    marks on the top face (z = GAUGE_T)."""
    g = Pos(GAUGE_W / 2, -GAUGE_L / 2, GAUGE_T / 2) * Box(GAUGE_W, GAUGE_L, GAUGE_T)
    sx0, sx1 = GAUGE_SLOT
    g -= Pos((sx0 + sx1) / 2, -(GAUGE_SLOT_TOP + GAUGE_SLOT_BOT) / 2, GAUGE_T / 2) * Box(sx1 - sx0, GAUGE_SLOT_BOT - GAUGE_SLOT_TOP, GAUGE_T + 2)
    g -= Pos(CHECK_HOLE_POS[0], CHECK_HOLE_POS[1], GAUGE_T / 2) * Cylinder(CHECK_HOLE_D / 2, GAUGE_T + 2)
    g = _bed_chamfer(g, lambda ed: abs(ed.center().Z) < 1e-3 and ed.center().Y < -0.5)   # not on the top (reference) edge
    zt = GAUGE_T
    line_end = GAUGE_NUM_X - NUM_H * 0.6 / 2 - 1.5
    for k, L in enumerate(LENGTHS):
        g -= Pos(line_end / 2, -L, zt) * Box(line_end, LINE_W, 2 * MARK_DEPTH)
        sk = stroke_text(str(k + 1), height=NUM_H)
        g -= Pos(GAUGE_NUM_X, -L, zt - MARK_DEPTH) * extrude(sk, MARK_DEPTH + 0.01)
    a = ARROW_H
    tri = _face([(-a * 0.6, -a / 2), (a * 0.6, -a / 2), (0, a / 2)])
    g -= Pos(GAUGE_NUM_X, -8.0, zt - MARK_DEPTH) * extrude(tri, MARK_DEPTH + 0.01)
    return g


def place_gauge(g, i, gap=0.5):
    """the gauge in front of bob i: top edge flat under the beam (z = 0), window over the middle hole, back face gap mm
    in front of the bob's front face, marks facing the child."""
    sx = (GAUGE_SLOT[0] + GAUGE_SLOT[1]) / 2
    return Pos(BOB_X[i - 1] - sx, -BOB_T / 2 - gap, 0) * Rot(90, 0, 0) * g


# ================================================================ print orientation and build
def _centre(shape):
    bb = shape.bounding_box()
    return Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, -bb.min.Z) * shape


def to_print(name, shape):
    return _centre(shape)       # every part is built in its print frame (bed face at z = 0)


PRINT_FACE = {
    "stand": "lying flat on its plain big face (the stand's inner face), flange and post outline up",
    "beam_half": "underside (the beam line) on the bed, cleats up",
    "bob": "lying flat on one face",
    "heavy_bob": "lying flat on its face without the ring; print pause before the layer at 5.6 mm, two M8 washers dropped on the peg",
    "gauge": "lying flat on its plain back face, lines and numbers up",
}

BOB_HOLE = bob_hole(False)
HB_HOLE = bob_hole(True)


def build():
    return {"stand": stand(), "beam_half": beam_half(), "bob": bob(), "heavy_bob": heavy_bob(), "gauge": gauge()}


def assembly_checks():
    sys.path.insert(0, HERE)
    import ac_3_checks
    return ac_3_checks.assembly_checks(build())


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    import ac_3_checks
    parts = build()
    res = ac_3_checks.assembly_checks(parts)
    for n, s in parts.items():
        export_part(to_print(n, s), OUT, n)
    ac_3_checks.write_outputs(parts, res)
    print("assembly_checks: all passed")
