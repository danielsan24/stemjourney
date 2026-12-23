#!/usr/bin/env python3
"""MC+2 Turn It, Slide It: parametric parts (build123d): bar, board, handle.

Reuses MC-1 unchanged: gear15, gear30, pin_M, crank. Every interface (module, tooth form, pin, bores, board thickness,
feet, arrow, knob hole) is imported from experiments/MC-1/cad/mc_1.py, never typed again.
Original design, Apache-2.0 (The StemJourney contributors). The bar's teeth are the straight-sided basic rack that meshes
with MC-1's own involute gears; no outside geometry, no outside number.
Run:  .venv/bin/python experiments/MC+2/cad/mc_plus_2.py

Frame ("use frame"): x along the bar, y = 0 on the bar's pitch line, gears at +y, reader at -y, z = 0 on the table.
s = slide of the bar from its 0 stop; the bar moves towards -x. Its centre is at x = TRAVEL / 2 - s.
Assembly order: bar, two guide pins through its slot; gear on the third pin FIRST, then into hole 15 or 30; handle; knob.
"""
import json
import math
import os
import sys

from build123d import (Align, Axis, Box, Circle, Cylinder, Kind, Plane, Polygon, Pos, Rectangle, Rot, SlotOverall, Vector,
                       chamfer, extrude, fillet, offset)
from shapely.affinity import rotate as sh_rotate, translate as sh_translate
from shapely.geometry import Polygon as ShPoly
from shapely.geometry.polygon import orient as sh_orient

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "tools"), os.path.join(ROOT, "experiments", "MC-1", "cad")]
import check_mesh as CM  # noqa: E402
import mc_1 as g  # noqa: E402
from cadlib import export_part, involute_gear_points, stroke_text  # noqa: E402

# ---------------- taken from MC-1 (never edit here) ----------------
Z_SMALL, Z_BIG = 15, 30
BIG_KNOB_R = 20.0                       # radius of gear30's knob hole: the crank_r mc_1.py exports it with; checked on the solid
PITCH = math.pi * g.MODULE              # 6.283 tooth spacing
R_SMALL, R_BIG = g.MODULE * Z_SMALL / 2, g.MODULE * Z_BIG / 2   # pitch radii = distance of each gear hole from the pitch line
BORE_FREE = g.PIN_NOM + g.GEAR_FREE     # 8.45: free / rotating class on an M pin (the bar's slot width)
HOLE_LOC = g.PIN_NOM + g.BOARD_LOC      # 8.20: location class (the board's four holes)
TOL = 0.15                              # printer-to-printer variation every fit must survive

# ---------------- bar (mm) ----------------
N_PITCH = 26                            # bar length in tooth pitches: 163.4
BAR_T = 5.2                             # < gear face 6.0, so the handle passes 0.8 above the bar
TRAVEL = 120.0                          # end-stop travel: one turn of the small gear (94.2) fits, one of the big one (188.5) does not
GUIDE_X = 12.5                          # guide pins at x = +-12.5
GUIDE_Y = -11.0                         # slot and guide pins: this far from the pitch line
SLOT_W = BORE_FREE                      # free class (+0.45) on the guide pins; adjust with MC-1's S / M / L pins
SLOT_L = TRAVEL + 2 * GUIDE_X + g.PIN_NOM   # 153.0: its two ends are the end stops
BAR_BACK = 9.0                          # solid behind the slot; carries the scale
ADD = g.MODULE - g.TIP_RELIEF           # 1.6 tooth height above the pitch line (same tip relief as the gears)
DED = 1.25 * g.MODULE                   # 2.5 below it
RACK_THIN = g.BACKLASH / 2              # each bar tooth thinned like each MC-1 gear tooth
PA = math.radians(20)                   # pressure angle of cadlib.involute_gear_points
END_PLAIN = 4.0                         # no tooth centre nearer than this to a bar end
R_BAR_END = 1.5                         # rounded corners
BED_CH = 0.4                            # first-layer chamfer on bed-face edges
SCALE_STEP, NUMBER_STEP = 5.0, 30.0     # short mark every 5 mm; numbered mark every snail-length
MARK_D = 0.8                            # depth of every mark on the bar (>= 0.6)
TICK_L, TICK_W = 3.0, 0.8               # short marks
TICK_NL, TICK_NW = 3.0, 1.4             # numbered marks: same length, wider
FRONT_D = 0.6                           # every mark also runs down the bar's edge, this deep: it reaches the pointer's level
NUM_H = 3.6                             # height of the numbers 0-4
NUM_GAP = 1.2                           # number starts this far from its mark
BAR_L = N_PITCH * PITCH
Y_BACK = GUIDE_Y - SLOT_W / 2 - BAR_BACK    # the bar's scale edge

# ---------------- board (mm) ----------------
BOARD_W, BOARD_D = 130.0, 114.0
BOARD_Y0 = -37.0                        # front edge
BOARD_YC = BOARD_Y0 + BOARD_D / 2
BOARD_R = 6.0
FEET_H = g.FOOT_H + g.GEAR_T - BAR_T     # 18.8: a guide pin sinks 0.8 deeper than a gear pin (the bar is thinner than a gear)
FOOT_IN, FOOT_R, FOOT_BORE_R = 10.0, 6.0, 3.6   # MC-1 style hollow feet
HOLE15, HOLE30 = (0.0, R_SMALL), (0.0, R_BIG)
GUIDES = ((-GUIDE_X, GUIDE_Y), (GUIDE_X, GUIDE_Y))
START15, START30 = 150.0, 90.0          # direction of each start triangle: a gear tooth then points straight at the bar
TRI15_R0 = 23.5                         # starts outside the handle's sweep
TRI30_R0 = g.RA(Z_BIG) + g.MARK_GAP     # starts outside the big gear, like MC-1
LABEL_H = 5.0
LABEL15, LABEL30 = (-30.5, 20.5), (-10.0, R_BIG + TRI30_R0 + g.MARK_LEN / 2 + 0.5)     # centres of the numbers 15 and 30
POINTER_GAP = 1.5                       # bar edge to pointer tip
POINTER_X = 0.0
GUIDE_FLAT = g.PIN_FLAT + g.BOARD_LOC / 2   # 2.70: the guide holes are D-shaped, their flat side towards the reader (-y).
# Why: an MC-1 pin has a flat side. With both flats towards the gear, the slot's play would grow from 0.225 to 1.6 mm on the side
# the gear pushes the bar to, and the teeth would lose contact. The D holes keep the round side of the pins there.
TRI_L, TRI_W = 7.0, 5.0                 # triangles longer than wide, so that the tip is clear at any angle
RIB_X = (-37.0, -GUIDE_X, GUIDE_X, 37.0)
RIB_Y = (GUIDE_Y, 15.0, 41.0)

# ---------------- handle (mm) ----------------
HANDLE_T = 5.0
HEAD_CLEAR = 0.45                       # free class: hole over the 12 mm pin head
HEAD_HOLE = g.PIN_HEAD_D + HEAD_CLEAR
KEY_SIDE = 0.20                         # key smaller than the gear's arrow by this on every side (+0.40: free class)
KEY_L = 5.0                             # key depth in the 6 mm gear: 1 mm short of the board
HEAD_CLEAR_LOOSE, KEY_SIDE_LOOSE = 0.60, 0.25   # handle_loose: the ready-made looser handle, printed only if the handle binds
KEY_IN = 0.1                            # key starts this far outside the pin-head hole
KEY_CH = 0.3                            # lead-in on the key's tip
KNOB_R = 15.0                           # knob hole from the gear's axis
HANDLE_HUB_R, HANDLE_KNOB_R = 8.5, 5.65     # outline round the pin head and round the knob hole
HANDLE_TIP_R, HANDLE_TIP_X = 2.0, 17.55     # rounded point, end of the point
ARROW_R0, ARROW_R1, ARROW_W = 9.0, 14.5, 5.5    # triangle cut into the top, pointing at the point
ARROW_D = 0.8
KNOB_FORCE_N = 10.0                     # assumed hard sideways pull of a child's hand on the knob (assumed, not measured)
PLA_LAYER_MPA = 20.0                    # conservative across-layer strength assumed for the key (assumed, not measured)

TOP = FEET_H + g.BOARD_T              # board's upper face above the table
MIN3 = (Align.CENTER, Align.CENTER, Align.MIN)
SMALL_PARTS_MM = 30.0


# ================================================================ geometry
def tooth_centres():
    """tooth centres in the bar's own x (bar centre = 0): a GAP faces the gear axis when the bar is at 0"""
    c0 = PITCH / 2 - TRAVEL / 2
    ks = range(-2 * N_PITCH, 2 * N_PITCH)
    return [c0 + k * PITCH for k in ks if abs(c0 + k * PITCH) <= BAR_L / 2 - END_PLAIN]


def bar_outline():
    """bar outline (x, y), anticlockwise, without the slot"""
    h, tn = (PITCH / 2 - RACK_THIN) / 2, math.tan(PA)
    pts = [(-BAR_L / 2, Y_BACK), (BAR_L / 2, Y_BACK), (BAR_L / 2, -DED)]
    for c in reversed(tooth_centres()):
        pts += [(c + h + DED * tn, -DED), (c + h - ADD * tn, ADD), (c - h + ADD * tn, ADD), (c - h - DED * tn, -DED)]
    return pts + [(-BAR_L / 2, -DED)]


def mark_x(mm):
    """x, on the bar, of the scale mark `mm` (the pointer stands at it when the bar has slid mm)"""
    return POINTER_X - TRAVEL / 2 + mm


def bar():
    b = extrude(Polygon(*bar_outline(), align=None), amount=BAR_T)
    ends = [e for e in b.edges().filter_by(Axis.Z) if abs(abs(e.center().X) - BAR_L / 2) < 1e-6]
    b = fillet(ends, radius=R_BAR_END)
    b -= Pos(0, GUIDE_Y, 0) * extrude(SlotOverall(SLOT_L, SLOT_W), amount=BAR_T, both=True)
    b = chamfer(b.faces().sort_by(Axis.Z)[0].edges(), length=BED_CH)
    for i in range(int(TRAVEL / SCALE_STEP) + 1):
        mm = i * SCALE_STEP
        numbered = mm % NUMBER_STEP == 0
        ln, w = (TICK_NL, TICK_NW) if numbered else (TICK_L, TICK_W)
        x = mark_x(mm)
        b -= Pos(x, Y_BACK, BAR_T) * Box(w, 2 * ln, 2 * MARK_D)
        b -= Pos(x, Y_BACK, BAR_T / 2) * Box(w, 2 * FRONT_D, 2 * BAR_T)
        if numbered:
            b -= Pos(*number_pos(mm), BAR_T - MARK_D) * extrude(stroke_text(str(int(mm / NUMBER_STEP)), height=NUM_H), amount=2 * MARK_D)
    return b


def number_pos(mm):
    return mark_x(mm), Y_BACK + TICK_NL + NUM_GAP + NUM_H / 2


def tri(centre, angle, r0, length=TRI_L, base=TRI_W):
    """triangle whose tip points at `centre` from distance r0, in direction `angle`"""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    p = lambda r, w: (centre[0] + ux * r - uy * w, centre[1] + uy * r + ux * w)
    return [p(r0, 0), p(r0 + length, base / 2), p(r0 + length, -base / 2)]


def triangles():
    return {"start 15": tri(HOLE15, START15, TRI15_R0), "start 30": tri(HOLE30, START30, TRI30_R0),
            "pointer": tri((POINTER_X, Y_BACK - POINTER_GAP), -90.0, 0.0)}


def holes():
    return {"guide left": GUIDES[0], "guide right": GUIDES[1], "hole 15": HOLE15, "hole 30": HOLE30}


def labels():
    return {"15": LABEL15, "30": LABEL30}


def feet():
    return [(sx * (BOARD_W / 2 - FOOT_IN), BOARD_YC + sy * (BOARD_D / 2 - FOOT_IN)) for sx in (-1, 1) for sy in (-1, 1)]


def label_size(t):
    bb = stroke_text(t, height=LABEL_H).bounding_box()
    return bb.size.X, bb.size.Y


def board_windows():
    """lightening windows (2D faces): MC-1's rules (frame, boss, rib and margin widths) on this board's hole layout"""
    xi, y0, y1 = BOARD_W / 2 - g.BOARD_RIM, BOARD_Y0 + g.BOARD_RIM, BOARD_Y0 + BOARD_D - g.BOARD_RIM
    sk = Pos(0, (y0 + y1) / 2) * Rectangle(2 * xi, y1 - y0)
    for x in RIB_X:
        sk -= Pos(x, (y0 + y1) / 2) * Rectangle(g.BOARD_RIB, y1 - y0)
    for y in RIB_Y:
        sk -= Pos(0, y) * Rectangle(2 * xi, g.BOARD_RIB)
    for h in holes().values():
        sk -= Pos(*h) * Circle(HOLE_LOC / 2 + g.BOARD_BOSS)
    # hole 30's ring is joined to the ribs either side
    sk -= Pos(*HOLE30) * Rectangle(2 * GUIDE_X, g.BOARD_RIB)
    for t in triangles().values():
        sk -= offset(Polygon(*t, align=None), amount=g.BOARD_KEEP, kind=Kind.ARC)
    for t, c in labels().items():
        w, h = label_size(t)
        sk -= Pos(*c) * Rectangle(w + 2 * g.BOARD_KEEP, h + 2 * g.BOARD_KEEP)
    for f in feet():
        sk -= Pos(*f) * Circle(FOOT_R + g.BOARD_FOOT_KEEP)
    out = []
    for f in sk.faces():
        try:   # round window corners, then material corners (same as MC-1)
            r = offset(offset(f, amount=-g.WIN_R, kind=Kind.ARC), amount=g.WIN_R, kind=Kind.ARC)
            r = offset(offset(r, amount=g.WIN_R, kind=Kind.ARC), amount=-g.WIN_R, kind=Kind.ARC)
        except Exception:
            continue
        out += [q for q in r.faces() if q.area >= g.BOARD_WIN_MIN]
    return out


def board():
    """use frame: feet on z = 0, upper face at TOP"""
    b = Pos(0, BOARD_YC) * Rectangle(BOARD_W, BOARD_D)
    b = fillet(extrude(b, amount=g.BOARD_T).edges().filter_by(Axis.Z), radius=BOARD_R)
    for f in board_windows():
        b -= extrude(f, amount=g.BOARD_T, both=True)
    for h in holes().values():
        cut = Cylinder(radius=HOLE_LOC / 2, height=g.BOARD_T, align=MIN3)
        if h in GUIDES:
            cut -= Pos(0, -GUIDE_FLAT, 0) * Box(HOLE_LOC, HOLE_LOC, g.BOARD_T, align=(Align.CENTER, Align.MAX, Align.MIN))
        b -= Pos(*h, 0) * cut
    at_hole = lambda e: any(math.hypot(e.position_at(t).X - h[0], e.position_at(t).Y - h[1]) < HOLE_LOC / 2 + 1e-3
                            for h in holes().values() for t in (0.5,))
    rims = [e for e in b.edges() if abs(e.center().Z - g.BOARD_T) < 1e-6 and abs(e.position_at(0).Z - g.BOARD_T) < 1e-6 and at_hole(e)]
    assert len(rims) == 2 + 2 * len(GUIDES), f"rims of the holes: {len(rims)}"
    b = chamfer(rims, length=BED_CH)
    for t in triangles().values():
        b -= extrude(Polygon(*t, align=None), amount=g.BOARD_T, both=True)
    for t, c in labels().items():
        b -= Pos(*c, g.BOARD_T - g.LABEL_DEPTH) * extrude(stroke_text(t, height=LABEL_H), amount=2 * g.LABEL_DEPTH)
    for f in feet():
        b += Pos(*f, -FEET_H) * (Cylinder(radius=FOOT_R, height=FEET_H, align=MIN3)
                                   - Cylinder(radius=FOOT_BORE_R, height=FEET_H, align=MIN3))
    return Pos(0, 0, FEET_H) * b


def arrow_points():
    """the arrow MC-1 cuts through gear15 (same construction as mc_1.gear; checked on the gear solid)"""
    r0, r1, hw, sw = g.arrow_dims(Z_SMALL)
    m = r0 + (r1 - r0) * 0.55
    return [(r0, -sw), (m, -sw), (m, -hw), (r1, 0), (m, hw), (m, sw), (r0, sw)]


def key_points(side=KEY_SIDE, head_hole=HEAD_HOLE):
    k = ShPoly(arrow_points()).buffer(-side, join_style=2)
    r_in = head_hole / 2 + KEY_IN
    k = k.intersection(ShPoly([(r_in, -50), (50, -50), (50, 50), (r_in, 50)]))
    return list(sh_orient(k, 1.0).exterior.coords)[:-1]     # anticlockwise: its face points up, so a negative extrude goes down


def _hull2(xa, ra, xb, rb):
    """two circles on the x axis and their common tangents (xb > xa)"""
    c = (ra - rb) / (xb - xa)
    s = math.sqrt(1 - c * c)
    q = Polygon((xa + ra * c, ra * s), (xa + ra * c, -ra * s), (xb + rb * c, -rb * s), (xb + rb * c, rb * s), align=None)
    return Pos(xa, 0) * Circle(ra) + Pos(xb, 0) * Circle(rb) + q


def handle(head_clear=HEAD_CLEAR, key_side=KEY_SIDE):
    """use frame: underside on z = 0 (it lies on the gear), key pointing down, gear axis at the origin, point along +x"""
    sk = _hull2(-KNOB_R, HANDLE_KNOB_R, 0.0, HANDLE_HUB_R) + _hull2(0.0, HANDLE_HUB_R, HANDLE_TIP_X - HANDLE_TIP_R, HANDLE_TIP_R)
    h = extrude(sk, amount=HANDLE_T)
    head_hole = g.PIN_HEAD_D + head_clear
    h -= Cylinder(radius=head_hole / 2, height=HANDLE_T, align=MIN3)
    h -= Pos(-KNOB_R, 0, 0) * Cylinder(radius=g.CRANK_HOLE / 2, height=HANDLE_T, align=MIN3)
    h = chamfer(h.faces().sort_by(Axis.Z)[-1].edges(), length=BED_CH)      # the top is the bed face
    h -= Pos(0, 0, HANDLE_T - ARROW_D) * extrude(
        Polygon((ARROW_R0, -ARROW_W / 2), (ARROW_R1, 0), (ARROW_R0, ARROW_W / 2), align=None), amount=2 * ARROW_D)
    k = extrude(Polygon(*key_points(key_side, head_hole), align=None), amount=-KEY_L)
    k = chamfer(k.faces().sort_by(Axis.Z)[0].edges(), length=KEY_CH)
    return h + k


# ================================================================ MC-1 parts and poses (use frame)
def gear(z):
    return g.gear(z, crank_r=BIG_KNOB_R if z == Z_BIG else None)


def on_board(z_in, hole, rot, part):
    return Pos(hole[0], hole[1], TOP + z_in) * Rot(0, 0, rot) * part


def pin_at(hole, under_head, size="M", flat=-90.0):
    """a pin, head up, with the underside of its head `under_head` above the board; `flat`: direction its flat side faces"""
    upright = Rot(0, 90, 0) * Pos(0, 0, -g.PIN_FLAT) * g.pin(size)      # pin axis x -> -z, head on top
    return Pos(hole[0], hole[1], TOP + under_head + g.PIN_HEAD_T) * Rot(0, 0, flat - 180) * upright


def bar_at(s, b):
    return Pos(TRAVEL / 2 - s, 0, TOP) * b


def turn(z, s):
    """degrees the gear has turned (clockwise seen from above, hence minus) when the bar has slid s"""
    return -math.degrees(s / (g.MODULE * z / 2))


def knob_on(rot, hole, r, face_z, k, local_angle):
    """MC-1 knob, peg down, standing on a face `face_z` above the board"""
    a = math.radians(rot + local_angle)
    return Pos(hole[0] + r * math.cos(a), hole[1] + r * math.sin(a), TOP + face_z + g.CRANK_BODY_L + g.crank_seat()) * Rot(180, 0, 0) * k


def vol(a, b):
    v = a & b
    if v is None:
        return 0.0
    return sum(s.volume for s in v.solids()) if hasattr(v, "solids") else getattr(v, "volume", 0.0)


# ================================================================ the child's procedure, run on the outlines
def drive(z, hole, turns, back_off=0.0, thin=0.0):
    """Turn a gear step by step and let its teeth push the bar (2D outlines of the printed shapes; no formula for the slide).
    back_off: bar pushed away from the gear by the play of the slot; thin: each printed surface this far inside the drawn one. Returns (slide, turns done, stopped at the end)."""
    gp = ShPoly(involute_gear_points(z, g.MODULE, backlash=g.BACKLASH, tip_relief=g.TIP_RELIEF)).buffer(-thin)
    bp = ShPoly(bar_outline()).buffer(-thin)
    start = START15 if z == Z_SMALL else START30
    hit = lambda gg, s: gg.intersection(sh_translate(bp, TRAVEL / 2 - s, -back_off)).area > 1e-4
    step = Z_SMALL / z              # degrees: about 0.26 mm of slide a step, less than the free gap between the teeth
    s, n = 0.0, int(round(turns * 360 / step))
    for i in range(1, n + 1):
        gg = sh_translate(sh_rotate(gp, start - i * step, origin=(0, 0)), *hole)
        if hit(gg, s):
            lo, hi = s, s + 1.4 * math.radians(step) * g.MODULE * z / 2
            assert not hit(gg, hi), "the push of one small turn step frees the teeth"
            for _ in range(16):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if hit(gg, m) else (lo, m)
            if hi >= TRAVEL:
                return TRAVEL, (i - 1) * step / 360, True
            s = hi
    return s, turns, False


# ================================================================ checks
FITS = [   # name, opening, section, class limits (diametral), parameters, adjustable feature
    ("guide pin's flat side in its D-shaped hole (one side)", 2 * GUIDE_FLAT, 2 * g.PIN_FLAT, (0.15, 0.25)),
    ("bar's slot on a guide pin", SLOT_W, g.PIN_NOM, (0.35, 0.50)),
    ("pin in a board hole", HOLE_LOC, g.PIN_NOM, (0.15, 0.25)),
    ("gear on its pin (MC-1)", g.PIN_NOM + g.GEAR_FREE, g.PIN_NOM, (0.35, 0.50)),
    ("handle's hole over the pin head", HEAD_HOLE, g.PIN_HEAD_D, (0.35, 0.50)),
    ("handle's key in the small gear's arrow", 2 * g.arrow_dims(Z_SMALL)[3], 2 * (g.arrow_dims(Z_SMALL)[3] - KEY_SIDE), (0.35, 0.50)),
    ("knob in the handle (MC-1 slip fit)", g.CRANK_HOLE, g.CRANK_PEG, (0.25, 0.35)),
]


def assembly_checks(P):
    out = {}
    b, bd, h = P["bar"], P["board"], P["handle"]
    g15, g30, knob = gear(Z_SMALL), gear(Z_BIG), g.crank()
    solid = lambda part, x, y, z: part.is_inside(Vector(x, y, z))
    dist = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])

    # 1 fits, nominal and at +-0.15 mm
    f = {}
    for name, opening, section, (lo, hi) in FITS:
        c = opening - section
        assert lo - 1e-9 <= c <= hi + 1e-9, f"{name}: +{c:.2f} outside its class"
        assert c - TOL >= 0.05 - 1e-9, f"{name} binds at -0.15"
        f[name] = [round(c, 2), round(c - TOL, 2), round(c + TOL, 2)]
    for sz in ("S", "M", "L"):
        assert SLOT_W - g.PIN_D[sz] >= 0.30 - 1e-9, "every pin size runs in the slot"
    # teeth 0.15 fatter on both parts: the bar backs off this far; the slot's play must allow it
    need = max(0.0, 2 * TOL - g.BACKLASH) / (2 * math.tan(PA))
    assert need < (SLOT_W - TOL - g.PIN_NOM) / 2, "a fat print binds in the mesh"
    f["mesh, both 0.15 fat: bar backs off mm"] = round(need, 3)
    out["1 fits: nominal, -0.15, +0.15"] = f

    # 2 holes, slot and marks on the solids
    for nm, p in P.items():
        assert len(p.solids()) == 1 and p.is_valid, f"{nm} is one valid body"
    mid = FEET_H + g.BOARD_T / 2
    for nm, (x, y) in holes().items():
        assert not solid(bd, x, y, mid), f"{nm} open"
        for a in range(0, 360, 30):
            c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
            if (x, y) in GUIDES and s_ * HOLE_LOC / 2 < -GUIDE_FLAT:
                assert solid(bd, x + (HOLE_LOC / 2 - .03) * c, y + (HOLE_LOC / 2 - .03) * s_, mid), "D-shaped guide hole"
                continue
            assert not solid(bd, x + (HOLE_LOC / 2 - .03) * c, y + (HOLE_LOC / 2 - .03) * s_, mid), f"{nm} full size"
            if not (nm in ("hole 15", "hole 30") and abs(abs(s_) - 1) < 1e-6):
                assert solid(bd, x + (HOLE_LOC / 2 + 3.0) * c, y + (HOLE_LOC / 2 + 3.0) * s_, mid), f"{nm} solid ring"
    between = dist(HOLE15, HOLE30) - HOLE_LOC
    assert between >= 3.0 and solid(bd, 0, (R_SMALL + R_BIG) / 2, mid)
    for x in (-(SLOT_L / 2 - .1), 0, SLOT_L / 2 - .1):
        assert not solid(b, x, GUIDE_Y, BAR_T / 2), "slot open to its ends"
    for x in (-(SLOT_L / 2 + 1), SLOT_L / 2 + 1):
        assert solid(b, x, GUIDE_Y, BAR_T / 2), "slot ends closed"
    assert not solid(h, 0, 0, HANDLE_T / 2) and not solid(h, -KNOB_R, 0, HANDLE_T / 2), "handle's holes open"
    for nm, t in triangles().items():
        cx, cy = sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3
        assert not solid(bd, cx, cy, mid), f"{nm} cut through"
        assert all(abs(p[0]) <= BOARD_W / 2 - 3 and BOARD_Y0 + 3 <= p[1] <= BOARD_Y0 + BOARD_D - 3 for p in t), f"{nm} on the board"
    for i in range(int(TRAVEL / SCALE_STEP) + 1):
        x = mark_x(i * SCALE_STEP)
        assert not solid(b, x, Y_BACK + TICK_L - .2, BAR_T - MARK_D / 2) and solid(b, x, Y_BACK + TICK_L - .2, BAR_T - MARK_D - .3), "mark cut in the top"
        assert not solid(b, x, Y_BACK + FRONT_D / 2, BAR_T / 2), "mark runs down the edge"
    num_top = max(number_pos(0)[1] + NUM_H / 2, Y_BACK + TICK_NL)
    land = (GUIDE_Y - SLOT_W / 2) - num_top
    assert land >= 0.8 and NUM_H >= 3.0 and TICK_L >= 3.0 and MARK_D >= 0.6, "scale readable and clear of the slot"
    walls = {"bar, slot to tooth roots": -DED - (GUIDE_Y + SLOT_W / 2), "bar, slot end walls": (BAR_L - SLOT_L) / 2,
             "bar tooth tip": (PITCH / 2 - RACK_THIN) - 2 * ADD * math.tan(PA), "board between holes 15 and 30": between,
             "handle round the pin head": HANDLE_HUB_R - HEAD_HOLE / 2, "handle round the knob": HANDLE_KNOB_R - g.CRANK_HOLE / 2,
             "handle's key, shaft": 2 * (g.arrow_dims(Z_SMALL)[3] - KEY_SIDE)}
    assert min(walls.values()) >= 1.6, walls
    wins, bore = board_windows(), HOLE_LOC / 2
    boss = min(w.distance_to(Vector(*c, 0)) - bore for w in wins for c in holes().values())
    rib = min(w.distance_to(v) for i, w in enumerate(wins) for v in wins[i + 1:])
    span = max(max(w.bounding_box().size.X, w.bounding_box().size.Y) for w in wins)
    marks = min(w.distance_to(Polygon(*t, align=None)) for w in wins for t in triangles().values())
    assert boss >= 3.0 and rib >= 1.6 and span <= 40 and marks >= 2.0
    walls.update({"board rings": boss, "board ribs": rib})
    out["2 solids: least walls mm"] = {k: round(v, 2) for k, v in walls.items()}
    out["2 board windows (count, longest span mm, margin to marks mm)"] = [len(wins), round(span, 1), round(marks, 2)]

    # 3 posed assembly
    gp = [pin_at(c, BAR_T) for c in GUIDES]
    frame = 0.0
    for q in gp + [pin_at(HOLE15, g.GEAR_T), pin_at(HOLE30, g.GEAR_T)]:
        frame = max(frame, vol(q, bd))
    turned = min(vol(pin_at(GUIDES[0], BAR_T, flat=a), bd) for a in (90, 0, 180))
    assert turned > 1.0, "a guide pin goes in only with its flat side to the reader"
    assert GUIDE_FLAT - g.PIN_FLAT - TOL / 2 > 0, "flat side clears at -0.15"
    pose_s = [0, 0.7, 1.6, 2.5, 3.1, 4.0, 5.2, 20, 47.1, 60, 94.25, TRAVEL]
    worst, gap = frame, {}
    for z, hole, start, G in ((Z_SMALL, HOLE15, START15, g15), (Z_BIG, HOLE30, START30, g30)):
        gap[z] = 9.0
        for s in pose_s:
            B, GG = bar_at(s, b), on_board(0, hole, start + turn(z, s), G)
            v = [vol(B, GG), vol(B, gp[0]), vol(B, gp[1]), vol(GG, pin_at(hole, g.GEAR_T)), vol(GG, gp[0]), vol(GG, gp[1])]
            worst, gap[z] = max([worst] + v), min(gap[z], GG.distance_to(B))
            assert max(v) < 1.0, f"{z}T at slide {s}: overlap {v}"
        assert gap[z] > 0.05, f"{z}T rubs the bar"
    assert frame < 1.0, "pins clear the board"
    out["3 worst overlap in 24 poses mm3"] = round(worst, 3)
    out["3 least tooth gap small / big mm"] = [round(gap[Z_SMALL], 3), round(gap[Z_BIG], 3)]
    # handle and knob, every 15 degrees of a full turn, in hole 15 and (planned mistake) hole 30; guide pins at rest and lifted to the click
    lifted = [pin_at(c, g.GEAR_T + g.GEAR_WASHER) for c in GUIDES]
    least = {"handle to guide pins": 99.0, "handle to bar": 99.0, "knob to guide pins": 99.0}
    for hole, start in ((HOLE15, START15), (HOLE30, START30)):
        gear_pin = pin_at(hole, g.GEAR_T)
        for i in range(24):
            rot = start - 15 * i
            H, K = on_board(g.GEAR_T, hole, rot, h), knob_on(rot, hole, KNOB_R, g.GEAR_T + HANDLE_T, knob, 180)
            s = min(TRAVEL, math.radians(15 * i) * R_SMALL) if hole is HOLE15 else 0.0
            B, GG = bar_at(s, b), on_board(0, hole, rot, g15)
            for q in (GG, gear_pin, bd, B, K):
                assert vol(H, q) < 0.05, f"handle clear at {rot}"
            for q in (GG, gear_pin, B):
                assert vol(K, q) < 0.05, f"knob clear at {rot}"
            least["handle to bar"] = min(least["handle to bar"], H.distance_to(B))
            for q in gp + lifted:
                least["handle to guide pins"] = min(least["handle to guide pins"], H.distance_to(q))
                least["knob to guide pins"] = min(least["knob to guide pins"], K.distance_to(q))
    assert min(least.values()) >= 0.5, least
    out["3 handle and knob, full turn, least gaps mm"] = {k: round(v, 2) for k, v in least.items()}
    sweep = max(math.hypot(*v) for v in [(p.X, p.Y) for e in h.edges() for p in (e.position_at(t / 20) for t in range(21))])
    assert sweep + 1.0 < TRI15_R0 and sweep + 1.0 < dist(GUIDES[0], HOLE15) - g.PIN_HEAD_D / 2, "handle inside its circle"
    out["3 handle sweep radius mm"] = round(sweep, 2)
    bk_r = BIG_KNOB_R + g.crank().bounding_box().size.X / 2     # sweep of the knob in the big gear
    assert not solid(g30, 0, -BIG_KNOB_R, g.GEAR_T / 2), "gear30's knob hole is where this file thinks"
    assert dist(GUIDES[0], HOLE30) - g.PIN_HEAD_D / 2 - bk_r > 2.0, "big gear's knob clears the guide pins"
    # labels and triangles stay visible beside the parts that turn next to them
    for t, c in labels().items():
        w, hh = label_size(t)
        hole, r = (HOLE15, sweep) if t == "15" else (HOLE30, g.RA(Z_BIG))
        near = math.hypot(max(0, abs(c[0] - hole[0]) - w / 2), max(0, abs(c[1] - hole[1]) - hh / 2))
        assert near > r + 1.5 and c[1] - hh / 2 > ADD + 2, f"label {t} visible"

    # 4 snap (MC-1's own, reused) and the key
    tine = (g.PIN_D["M"] + 2 * g.DETENT_INTERF - HOLE_LOC) / 2
    assert g.BOARD_T == 4.0 and 0 < tine < g.PIN_SPLIT / 2, "MC-1 pin clicks under this board"
    tail = g.PIN_LEN - g.PIN_HEAD_T - g.BOARD_T - BAR_T
    assert tail < FEET_H - 0.5, "guide pin tail clears the table"
    y_tine, l_tine = tine, g.PIN_LEN - (g.PIN_HEAD_T + g.GEAR_T + g.GEAR_WASHER + g.BOARD_T + 0.2)
    eps = 1.5 * (g.PIN_D["L"] / 2 - g.PIN_SPLIT / 2) * (y_tine + TOL) / l_tine ** 2
    assert eps <= 0.03, "tine strain along the layers"
    out["4 pin click: tine closes mm, strain % (limit 3), tail above the table mm"] = [round(tine, 2), round(100 * eps, 2), round(FEET_H - tail, 1)]
    kp = ShPoly(key_points())
    assert abs(h.bounding_box().min.Z + KEY_L) < 1e-6 and solid(h, kp.centroid.x, 0, -KEY_L / 2), "key hangs under the handle"
    assert KEY_L <= g.GEAR_T - 0.5 and g.CRANK_PEG_L <= HANDLE_T - 0.5, "key clears the board, knob peg clears the gear"
    seated = on_board(g.GEAR_T, HOLE15, 0, h)
    assert vol(seated, on_board(0, HOLE15, 0, g15)) < 0.01, "key drops into the arrow"
    slop = next(a / 10 for a in range(1, 100) if vol(on_board(g.GEAR_T, HOLE15, a / 10, h), on_board(0, HOLE15, 0, g15)) > 0.005)
    assert slop < 4.0, "the key drives the gear"
    for a in (90, 180, 270):
        assert vol(on_board(g.GEAR_T, HOLE15, a, h), on_board(0, HOLE15, 0, g15)) > 5, "the handle fits one way only"
    arm = kp.centroid.x
    fkey = KNOB_FORCE_N * KNOB_R / arm
    mrr = kp.bounds
    zmod = (mrr[2] - mrr[0]) * (kp.area / (mrr[2] - mrr[0])) ** 2 / 6
    sig = fkey * KEY_L / 2 / zmod
    assert sig < PLA_LAYER_MPA, f"key bending {sig:.1f} MPa"
    out["4 handle key: play to first touch deg, stress MPa at 10 N on the knob (assumed limit 20)"] = [slop, round(sig, 1)]

    # the looser handle: goes on more easily, still drives, still strong enough
    kl = ShPoly(key_points(KEY_SIDE_LOOSE, g.PIN_HEAD_D + HEAD_CLEAR_LOOSE))
    assert kl.within(kp.buffer(1e-6)) and HEAD_CLEAR_LOOSE > HEAD_CLEAR
    kr = kl.bounds
    sig_l = fkey * KEY_L / 2 / ((kr[2] - kr[0]) * (kl.area / (kr[2] - kr[0])) ** 2 / 6)
    assert sig_l < PLA_LAYER_MPA, f"looser handle: key bending {sig_l:.1f} MPa"
    walls_l = [HANDLE_HUB_R - (g.PIN_HEAD_D + HEAD_CLEAR_LOOSE) / 2, 2 * (g.arrow_dims(Z_SMALL)[3] - KEY_SIDE_LOOSE)]
    assert min(walls_l) >= 1.6
    out["4 looser handle: walls round the head and of the key mm, stress MPa at 10 N"] = [round(walls_l[0], 2), round(walls_l[1], 2), round(sig_l, 1)]

    # 5 the mechanism does what the booklet says
    play = (SLOT_W - g.PIN_NOM) / 2
    m = {}
    for bo in (0.0, play):
        m[bo] = {"slide_small_1": drive(Z_SMALL, HOLE15, 1.0, bo), "slide_big_half": drive(Z_BIG, HOLE30, 0.5, bo),
                 "slide_big_1": drive(Z_BIG, HOLE30, 1.0, bo), "slide_wrong_hole": drive(Z_SMALL, HOLE30, 1.0, bo)}
    r = m[play]
    assert r["slide_wrong_hole"][0] == 0.0, "small gear in hole 30: the bar stays still"
    assert r["slide_big_1"][2] and not r["slide_small_1"][2] and not r["slide_big_half"][2]
    assert 60 < r["slide_small_1"][0] < 120 and abs(r["slide_small_1"][0] - r["slide_big_half"][0]) < 0.3
    # end stops on the solids: the slot's ends meet the pins at 0 and at TRAVEL, not before
    stop = {s: max(vol(bar_at(s, b), q) for q in gp) for s in (-0.5, 0.0, TRAVEL, TRAVEL + 0.5)}
    assert stop[0.0] < 0.01 and stop[TRAVEL] < 0.01 and stop[-0.5] > 1 and stop[TRAVEL + .5] > 1, stop
    # planned mistake on the solids: a full turn of the small gear in hole 30 never touches the bar at any slide
    wrong = min(on_board(0, HOLE30, a, g15).distance_to(bar_at(s, b)) for a in range(0, 24, 4) for s in (0, 1.6, 3.1, 4.7))
    assert wrong > 5.0
    big_in_15 = vol(on_board(0, HOLE15, START30, g30), bar_at(0, b))
    assert big_in_15 > 50, "the big gear cannot sit in hole 15"
    for z in (Z_SMALL, Z_BIG):   # the bar is in reach of a tooth all the time, even with every play against it
        chord = g.PIN_NOM ** 2 / 4 - g.PIN_FLAT ** 2       # a hole sinks a little deeper onto the flat side of the gear pin
        sink = lambda d: math.sqrt(d * d / 4 - chord) - g.PIN_FLAT
        rp, away = g.MODULE * z / 2, play + g.BOARD_LOC / 2 + sink(g.PIN_NOM + g.GEAR_FREE) + sink(HOLE_LOC)
        sn, rb = math.sin(PA), g.MODULE * z / 2 * math.cos(PA)
        eps_c = ((ADD - away) / sn + math.sqrt(g.RA(z) ** 2 - rb ** 2) - rp * sn) / (PITCH * math.cos(PA))
        assert eps_c > 1.0, f"{z}T loses the bar: contact ratio {eps_c:.2f}"
        out[f"5 contact ratio {z}T with every play against it"] = round(eps_c, 2)
    # every opening 0.15 mm large (TOL): each surface 0.075 inside the drawn one, every play against the mesh, per pin size
    out["5 mesh, every opening 0.15 large, small gear: bar and gear apart mm, contact ratio, slide of one turn mm"] = loose = {}
    for size in ("M", "L"):
        d, th = g.PIN_D[size], TOL / 2
        chord = d * d / 4 - g.PIN_FLAT ** 2
        sink = lambda bore: math.sqrt(bore * bore / 4 - chord) - g.PIN_FLAT
        # slot on the guide pin, guide pin in its hole, gear on its pin, gear pin in its hole
        away = (SLOT_W + TOL - d) / 2 + (HOLE_LOC + TOL - d) / 2 + sink(g.PIN_NOM + g.GEAR_FREE + TOL) + sink(HOLE_LOC + TOL)
        sn, rb = math.sin(PA), R_SMALL * math.cos(PA)
        eps_c = ((ADD - th - away) / sn + math.sqrt((g.RA(Z_SMALL) - th) ** 2 - rb ** 2) - R_SMALL * sn) / (PITCH * math.cos(PA))
        sl = drive(Z_SMALL, HOLE15, 1.0, away, th)[0]
        assert 91 <= sl <= 97, f"loose print, {size} pins: slide {sl:.1f}"
        loose[size] = [round(away, 2), round(eps_c, 2), round(sl, 1)]
    assert loose["L"][1] > loose["M"][1]
    for k in range(5):   # the pointer stands at mark k after k x 30 mm
        assert abs(mark_x(k * NUMBER_STEP) + TRAVEL / 2 - k * NUMBER_STEP - POINTER_X) < 1e-9
    out["5 slides mm"] = {k: round(v[0], 2) for k, v in r.items()}
    out["5 big gear stops after turns"] = round(r["slide_big_1"][1], 3)
    out["5 small gear in hole 30: gap to the bar mm; big gear in hole 15: overlap mm3"] = [round(wrong, 2), round(big_in_15)]

    # 6 household items: none. 7 is run on the meshes after the export (mass_checks).
    # 8 loads
    assert abs(TRAVEL / 2) < BOARD_W / 2, "the bar's middle stays over the board at both ends"
    out["8 bar's middle inside the board edge mm"] = BOARD_W / 2 - TRAVEL / 2
    for nm, p in P.items():
        assert max(p.bounding_box().size) >= SMALL_PARTS_MM, f"{nm} is a small part"
    return out, r


def mass_checks():
    """7 mass sanity on the exported meshes; 8 the sideways push that tips the board (model estimates)"""
    res, grams = {}, {}
    for nm in ("bar", "board", "handle"):
        m = CM.load(os.path.join(OUT, f"{nm}.stl"))
        e = float(CM.estimate(m, 1.24, 0.2)[0])
        assert e >= 0.25 * abs(m.volume) / 1000 * 1.24, nm
        grams[nm] = e
    tot = sum(grams.values())
    assert tot <= 0.9 * 72, "light tier with 10 % headroom"
    old = {os.path.basename(p["file"])[:-4]: p["est_grams"] for p in
           json.load(open(os.path.join(ROOT, "experiments", "MC-1", "cad", "check_mesh.json")))["parts"]}
    built = tot + old["gear15"] + 3 * old["pin_M"] + old["crank"]
    height = TOP + g.GEAR_T + HANDLE_T + g.CRANK_BODY_L / 2           # hand on the middle of the grip
    edge = BOARD_D / 2 - FOOT_IN + FOOT_R
    edge_x = BOARD_W / 2 - FOOT_IN + FOOT_R - grams["bar"] * TRAVEL / 2 / built      # bar at an end pulls the weight sideways
    push = built / 1000 * 9.81 * min(edge, edge_x) / height
    res["7 grams"] = grams | {"total": round(tot, 1), "standing on the table with MC-1's parts": round(built, 1)}
    res["8 sideways push at the knob that tips the unheld board N"] = [round(push, 2), f"at {height:.0f} mm above the table"]
    return res


# ================================================================ outputs
PRINT = {
    "bar": ("bar (26 tooth spacings, slot, numbers 0 to 4 and a mark every 5 mm)", "1", "flat, numbers up"),
    "board": ("board (two D-shaped guide holes, holes 15 and 30, start triangles, pointer, hollow feet)", "1",
              "face down, feet up (numbers print on the first layer)"),
    "handle": ("handle (key for the small gear's arrow, hole for the knob)", "1", "top face down, key up"),
    "handle_loose": ("looser handle (only if the handle binds in the test fit)", "0", "top face down, key up"),
}
MARKS = {
    "bar": ["numbers 0 1 2 3 4 every 30 mm, 3.6 mm tall, 0.8 mm deep, on the top face", "a mark every 5 mm, 3.0 mm long, 0.8 mm wide (1.4 at a number), 0.8 mm deep; "
            "each runs down the bar's scale edge"],
    "board": ["triangle cut through at hole 15 (150 deg) with the number 15", "triangle cut through at hole 30 (90 deg) with the number 30",
              "pointer: triangle cut through, its tip at the bar's scale edge", "numbers 5 mm tall, 1.0 mm deep", "the two guide holes are D-shaped: flat side towards the pointer"],
    "handle": ["triangle 5.5 mm long, 0.8 mm deep, in the top, pointing at the handle's point"],
}
MIN_WALL = {"bar": 1.85, "board": 4.0, "handle": 1.83, "handle_loose": 1.73}


def features():
    r = lambda *p: [round(float(v), 2) for v in p]
    F = []
    add = lambda part, feature, xyz, face: F.append({"part": part, "feature": feature, "xyz": r(*xyz), "face": face})
    for nm, c in holes().items():
        add("board", nm, (*c, TOP), "upper face")
    for nm, c in zip(("left", "right"), GUIDES):
        add("board", f"guide {nm}: middle of the hole's flat side (the pin's flat side goes here)", (c[0], c[1] - GUIDE_FLAT, TOP), "upper face")
    for nm, t in triangles().items():
        add("board", f"{nm}: tip", (*t[0], TOP), "upper face")
        add("board", f"{nm}: middle of the base", ((t[1][0] + t[2][0]) / 2, (t[1][1] + t[2][1]) / 2, TOP), "upper face")
    for t, c in labels().items():
        add("board", f"number {t} (centre)", (*c, TOP), "upper face")
    for i, c in enumerate(feet()):
        add("board", f"foot {i + 1}", (*c, 0), "table")
    for k in range(5):
        x, y = number_pos(k * NUMBER_STEP)
        add("bar", f"number {k} (centre)", (x, y, BAR_T), "top")
        add("bar", f"mark {k} at the scale edge ({k * 30} mm)", (x, Y_BACK, BAR_T), "top")
    add("bar", "first short mark (5 mm)", (mark_x(5), Y_BACK, BAR_T), "top")
    for nm, x in (("left (0 stop)", -SLOT_L / 2), ("right (end stop)", SLOT_L / 2)):
        add("bar", f"slot end, {nm}", (x, GUIDE_Y, BAR_T), "top")
    for nm, c in (("first", tooth_centres()[0]), ("last", tooth_centres()[-1])):
        add("bar", f"{nm} tooth tip", (c, ADD, BAR_T / 2), "toothed edge")
    add("handle", "point", (HANDLE_TIP_X, 0, HANDLE_T / 2), "end")
    add("handle", "triangle on the top: tip", (ARROW_R1, 0, HANDLE_T), "top")
    add("handle", "hole for the knob", (-KNOB_R, 0, HANDLE_T), "top")
    add("handle", "hole over the pin head", (0, 0, HANDLE_T), "top")
    add("handle", "key (goes into the gear's arrow)", (ShPoly(key_points()).centroid.x, 0, -KEY_L), "underside")
    add("gear15", "arrow (cut through)", (sum(g.arrow_dims(Z_SMALL)[:2]) / 2, 0, g.GEAR_T), "top")
    add("gear30", "arrow (cut through)", (sum(g.arrow_dims(Z_BIG)[:2]) / 2, 0, g.GEAR_T), "top")
    add("gear30", "hole for the knob", (0, -BIG_KNOB_R, g.GEAR_T), "top")
    add("assembly", "bar at 0: position of the bar's own origin", (TRAVEL / 2, 0, TOP), "add to bar points; minus the slide in x")
    add("assembly", "small gear: axis in hole 15, gear turned +150 deg at the start", (*HOLE15, TOP), "add to gear15 points")
    add("assembly", "big gear: axis in hole 30, gear turned +90 deg at the start", (*HOLE30, TOP), "add to gear30 points")
    add("assembly", "handle on the small gear, same turn as the gear", (*HOLE15, TOP + g.GEAR_T), "add to handle points")
    add("assembly", "turning direction: clockwise seen from above; the bar slides to -x (left for the reader at the scale)", (0, 0, TOP), "above")
    add("assembly", "eye: straight above the pointer when reading the bar", (POINTER_X, Y_BACK - POINTER_GAP, TOP + 300), "above")
    return F


def oracle(r):
    S = {k: round(v[0], 1) for k, v in r.items()}
    return {**{k: S[k] for k in ("slide_small_1", "slide_big_half")}, "slide_stop": round(SLOT_L - 2 * GUIDE_X - g.PIN_NOM, 1),
            "_note": "computed by turning the gears' printed outlines against the bar's in steps of 1 or 0.5 degree, bar pushed back by the slot's play, from the 0 stop; "
                     "slide_stop from the slot and pins, checked on the solids. Model estimates, not bench-tested. experiments/MC+2/model.py allows 0.4 mm lost motion (93.85).",
            "slide_big_1": S["slide_big_1"], "turns_big_stop": round(r["slide_big_1"][1], 2), "slide_wrong_hole": S["slide_wrong_hole"],
            "slide_big_1_if_it_fitted": round(Z_BIG * PITCH, 1), "tooth_spacing_mm": round(PITCH, 2),
            "teeth_past": {"small gear, 1 turn": 15, "big gear, half a turn": 15, "big gear, 1 turn asked": 30},
            "eye_position": "straight above the pointer, looking down (named point 'eye' in features.json); 10 degrees off to one side moves the reading about "
                            f"{(BAR_T) * math.tan(math.radians(10)):.1f} mm at the top of the bar, nothing at the foot of the mark on the bar's edge",
            "profile_small_hole_15": ["at 0", "slides left, a little past mark 3", "back to 0 when turned back"],
            "profile_small_hole_30": ["at 0", "stays at 0"],
            "profile_big_hole_30": ["at 0", "after half a turn a little past mark 3", "stops at mark 4 after 0.64 turn"],
            "swept_width_mm": round(BAR_L + TRAVEL, 1)}


def write_outputs(P, res, r):
    K = json.load(open(os.path.join(HERE, "..", "contract.json"), encoding="utf-8"))
    mine = {k: v.bounding_box().size for k, v in P.items()}
    old = {"gear15": gear(Z_SMALL), "gear30": gear(Z_BIG), "pin_M": g.pin("M"), "crank": g.crank()}
    old_wall = {"gear15": 1.6, "gear30": 2.5, "pin_M": 3.6, "crank": 6.0}
    pj = []
    for p in K["parts"]:
        i = p["id"]
        sz = mine[i] if i in P else old[i].bounding_box().size
        e = {"id": i, "name": p["name"], "qty": p["qty"], "bbox_mm": [round(sz.X, 2), round(sz.Y, 2), round(sz.Z, 2)],
             "min_wall_mm": MIN_WALL.get(i, old_wall.get(i)), "role": p["role"], "load_path": True, "small": False,
             "marks": MARKS.get(i, ["see experiments/MC-1/cad/print_notes.md"]),
             "print_face": PRINT[i][2] if i in PRINT else f"MC-1 file experiments/MC-1/cad/out/{i}, unchanged; not printed here"}
        if i not in P:
            e["reused_from"] = "MC-1"
        pj.append(e)
    sz = handle(HEAD_CLEAR_LOOSE, KEY_SIDE_LOOSE).bounding_box().size
    pj.append({"id": "handle_loose", "name": "looser handle", "qty": 0, "bbox_mm": [round(sz.X, 2), round(sz.Y, 2), round(sz.Z, 2)],
               "min_wall_mm": MIN_WALL["handle_loose"], "role": "moving", "load_path": True, "small": False, "marks": MARKS["handle"],
               "print_face": PRINT["handle_loose"][2], "variant": True, "for": "handle tight over the pin head or in the gear's arrow"})
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=str)
    dump(pj, "parts.json")
    dump(features(), "features.json")
    dump(oracle(r), "oracle.json")
    dump({k: list(v) for k, v in PRINT.items()}, "notes_rows.json")
    dump(res, "assembly_checks.json")


def build():
    return {"bar": bar(), "board": board(), "handle": handle()}


def print_pose(nm, p):
    if nm == "board":
        return Pos(0, BOARD_YC, TOP) * Rot(180, 0, 0) * p
    return Pos(0, 0, HANDLE_T) * Rot(180, 0, 0) * p if nm.startswith("handle") else p


if __name__ == "__main__":
    parts = build()
    checks, slides = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(print_pose(n_, p_), OUT, n_)
    export_part(print_pose("handle_loose", handle(HEAD_CLEAR_LOOSE, KEY_SIDE_LOOSE)), OUT, "handle_loose")
    checks.update(mass_checks())
    write_outputs(parts, checks, slides)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
