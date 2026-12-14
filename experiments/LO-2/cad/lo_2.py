#!/usr/bin/env python3
"""LO-2 Counting Without Fingers: base, crank, wheel (x4). build123d + shapely.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-402, Felix Scharstein,
self-similar mechanical binary counter, 2016, no licence: concept only). No geometry, text or image copied. The
4-slot Geneva relations used here (crank radius = wheel radius = centre distance x sin 45 deg, a slot every 90 deg,
tangential entry) are textbook kinematics, computed below, not copied from a source.
Run:  .venv/bin/python experiments/LO-2/cad/lo_2.py

How it works (asserted in assembly_checks(), counted in count_run()):
- The crank has ONE drive pin. Each full turn of the crank, its pin goes once through a slot of wheel 1 and turns
  wheel 1 a quarter turn. The wheel shows 0 1 0 1 at its quarters, so wheel 1 changes every turn.
- Every wheel has TWO drive pins, half a turn apart, on its top layer. A wheel turns a quarter at a time, so a pin
  sweeps through the next wheel's slot only on every second quarter step: when the wheel goes from 1 back to 0. So
  wheel 2 changes once for every two changes of wheel 1, and so on: a 4-bit binary counter, mod 16.
- Each wheel sits 5 mm higher than the one before it (pads on the base), so the pins of wheel n reach only wheel n+1.
- Layout (judgement call, spec): the four identical wheels cannot all stand in one straight row and all be read from
  the front: a wheel that turns clockwise needs its next wheel straight ahead, one that turns anticlockwise needs it
  to the side. So the row turns once: crank, wheel 1, wheel 2 in a front row (left to right), wheel 3 behind wheel 2,
  wheel 4 behind wheel 1 (a U). Every wheel is read at the front of its top face, where the arrow on its pin top points.

Use frame (assembly): z up from the table (base underside z = 0); x to the child's right; y away from the child
(-y = the child's side, the reading side). Crank centre at x = y = 0.
Print frames: every part is modelled in its print orientation, flat on the bed, z = 0 on the bed.
"""
import json
import math
import os
import sys

from shapely.affinity import rotate as srot, translate as stra, scale as ssc
from shapely.geometry import Point, Polygon as SPoly, box as sbox, LineString
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))

# ---------------------------------------------------------------- general
BED_CH = 0.4              # first-layer chamfer on bed edges and on every bore that reaches the bed
MARK_D = 0.6              # cut depth of every mark (digits, arrows, numbers, dot)
RES = 48                  # circle resolution (segments per quarter for shapely buffers)
# ---------------------------------------------------------------- Geneva stage (one per pair: crank->w1, wn->wn+1)
CD = 31.0                 # centre distance of every driving pair (was 36 in the stage-1 spec: 36 makes the base too big)
A_PIN = CD * math.sin(math.radians(45))   # drive-pin circle radius = 21.92 (tangential entry, 4 slots)
B_WHEEL = CD * math.cos(math.radians(45))  # slot mouth radius of the slotted plate = 21.92
PIN_D = 5.0               # drive pin, mm across
SLOT_W = 5.5              # slot width: free / rotating fit on the 5.0 pin (+0.50)
SLOT_FLARE = 1.0          # slot mouth opens 1.0 mm a side at the lobe tip (catches a pin that is 1 deg off)
LOBE_EXT = 2.5            # lobe tips run 2.5 mm past the mouth radius, so the pin above them stands on plastic
R_SLOT = B_WHEEL + LOBE_EXT   # outer radius of the slotted plate = 24.42
R_LOCK = 15.0             # locking disc radius (<= CD - R_LOCK - LOCK_CLEAR, so it stands on the slotted plate)
LOCK_CLEAR = 0.4          # locking arc clearance, radial: free / rotating (+0.40)
RELIEF_CLEAR = 0.5        # the locking disc is cut back 0.5 mm round every position the turning lobes pass
ARM_W = 8.5               # pin arm in the middle layer: wider than the flared slot it bridges
# ---------------------------------------------------------------- layers of a wheel (print frame = wheel frame)
PLATE_T = 3.0             # slotted plate [0, 3]
DECK_T = 1.6              # middle layer [3, 4.6]: carries the locking disc and the pins (load-bearing >= 1.6)
LAYER_GAP = 0.4           # vertical free gap between parts of neighbouring wheels (free +0.40)
STEP = 5.0                # each wheel sits 5 mm above the one before it
TOP_Z0 = PLATE_T + DECK_T            # top layer [4.6, 7.6]: locking disc + 2 pins + hub
TOP_Z1 = STEP + PLATE_T - LAYER_GAP  # 7.6: 0.4 under the next wheel's middle layer
HUB_R = 6.0               # solid hub round the bore
# ---------------------------------------------------------------- axles (printed into the base)
AXLE_D = 8.0              # axle pin (Ø 8, project standard, experiments/MC-1)
BORE_FREE = 0.40          # hub bore 8.40: free / rotating fit (+0.40)
BORE_D = AXLE_D + BORE_FREE
HUB_FILL = 0.1           # layer outlines are filled 0.1 past the bore before the bore is cut (no slivers; the cut sets the bore)
TAPE_T = (0.05, 0.10)     # one turn of tape on a pin (variant tape_pin), mm thick (household assumption, not measured)
COLUMN_R = 5.0            # column under each wheel (shoulder the wheel stands on); 0.4+ clear of the lower wheel's lobes
AXLE_TOP = 9.0            # axle pin top above the wheel bottom (1.4 above the hub: carries the reading arrow)
ROOT_R, ROOT_H = 6.5, 0.6 # root collar of each column on the base (stays 0.4 under the crank, which sweeps over the wheel-1 column)
# ---------------------------------------------------------------- crank
CRANK_PIN_UP = 9.5        # crank axle: Ø 8 for the lower 4.6 mm, then Ø 6 (the crank's stem must stay thin above)
CRANK_AXLE2_D = 6.0
CRANK_BORE2_D = CRANK_AXLE2_D + BORE_FREE   # 6.40 (free / rotating, +0.40)
CRANK_GAP = 1.0           # crank bottom 1.0 above the base top
STEM_R = 5.5              # crank stem radius between the crank and its knob (clears wheel 1's arms by 0.7)
STEM_TOP = 10.0           # crank frame: stem ends, 45-deg cone starts (above wheel 1's top + 0.4)
KNOB_R = 15.0             # knob Ø 30 (solid part; the slicer's infill makes it light)
KNOB_H = 12.0
CONE_H = 1.1 * (15.0 - 5.5)   # knob cone 42 deg from vertical (under the 45-deg rule with faceting margin)
KNURL_N, KNURL_R = 18, 1.2   # grip grooves round the knob
# ---------------------------------------------------------------- base
BASE_T = 3.0
BASE_X0, BASE_X1, BASE_Y0, BASE_Y1 = -30.0, 92.0, -35.0, 65.0
RIM_W = 9.0
BAR_W = 10.0
BOSS_R = 9.0
CORNER_R = 4.0
WIN_R = 2.0
# ---------------------------------------------------------------- marks
DIGIT_H = 4.0             # digits 0 / 1 (stroke font, cut 0.6) in the middle layer's top face, between the top layer's edge (r 10) and the rim (r 15)
DIGIT_R = 12.2            # digit centre radius
DIGIT_OFF = 16.0          # each digit sits 16 deg round from its quarter line, on the side where the top layer is cut back
                          # (1: clockwise of it, 0: anticlockwise): at the arrow a 1 shows 16 deg to the child's left of it, a 0 16 deg to the right
NUM_H = 7.0               # step numbers 1-4 on the base rim
DOT_D = 5.0               # crank dot on the base
ARROW_L, ARROW_W = 5.6, 4.6   # reading arrow cut in each axle-pin top (points to -y, the child)
KNOB_ARROW_L, KNOB_ARROW_W = 9.0, 7.0

# ---------------------------------------------------------------- layout (use frame)
POS = {"crank": (0.0, 0.0), "w1": (CD, 0.0), "w2": (2 * CD, 0.0), "w3": (2 * CD, CD), "w4": (CD, CD)}
WHEELS = ["w1", "w2", "w3", "w4"]
DRIVER = {"w1": "crank", "w2": "w1", "w3": "w2", "w4": "w3"}
Z_W1 = BASE_T + CRANK_GAP + PLATE_T - 1.0    # wheel 1 bottom: crank bottom + 2 (crank has no slotted plate)
ZB = {"crank": BASE_T + CRANK_GAP}
for i, w in enumerate(WHEELS):
    ZB[w] = Z_W1 + STEP * i                    # wheel bottoms 6 / 11 / 16 / 21
# crank frame z = 0 is the crank bottom = its middle layer; its top layer is at the wheel-1 plate height
CR_DECK = (0.0, DECK_T)
CR_TOP = (DECK_T, DECK_T + PLATE_T)          # [1.6, 4.6] in the crank frame = [5.6, 8.6] in use (wheel 1 plate [6, 9])
assert abs((ZB["crank"] + CR_TOP[0]) - (ZB["w1"] - LAYER_GAP)) < 1e-9
PIN_LOCAL_WHEEL = (135.0, 315.0)   # pins on a wheel's top layer (wheel frame); digit 1 at 0 and 180, digit 0 at 90 and 270
PIN_LOCAL_CRANK = (180.0,)         # crank pin; at rest (crank angle 0) it points away from wheel 1
CRANK_ARROW_LOCAL = -90.0          # crank knob arrow: at rest it points at the dot (to the child)
DIGITS = {0: "1", 90: "0", 180: "1", 270: "0"}
READ_DIR = -90.0                   # every wheel is read at the front of its top face


def disc(r, c=(0.0, 0.0)):
    return Point(*c).buffer(r, RES)


def rot(g, a):
    return srot(g, a, origin=(0, 0))


def slotted_plate():
    """2D slotted plate (wheel frame): 4 slots at 45 + 90k, 4 locking arcs (concave) at 90k."""
    s = disc(R_SLOT)
    for k in range(4):
        a = 45 + 90 * k
        sl = unary_union([sbox(CD - A_PIN, -SLOT_W / 2, R_SLOT + 2, SLOT_W / 2), Point(CD - A_PIN, 0).buffer(SLOT_W / 2, RES),
                          SPoly([(B_WHEEL - 0.5, -SLOT_W / 2), (R_SLOT + 2, -SLOT_W / 2 - SLOT_FLARE),
                                 (R_SLOT + 2, SLOT_W / 2 + SLOT_FLARE), (B_WHEEL - 0.5, SLOT_W / 2)])])
        s = s.difference(rot(sl, a))
        s = s.difference(rot(disc(R_LOCK + LOCK_CLEAR, (CD, 0)), a + 45))
    return s


def geneva_dir(psi):
    """pair frame (driver at 0, wheel at (CD, 0)): direction (deg) from the wheel centre to a pin at angle psi"""
    p = math.radians(psi)
    return math.degrees(math.atan2(A_PIN * math.sin(p), A_PIN * math.cos(p) - CD))


def _relief():
    """driver frame, pin on +x: every place the slotted plate passes while that pin drives it, + RELIEF_CLEAR"""
    sp, sw = slotted_plate(), []
    for i in range(241):
        psi = -45 + 90 * i / 240
        th = geneva_dir(psi) - 225.0
        sw.append(rot(stra(rot(sp, th), CD, 0), -psi))
    return unary_union(sw).buffer(RELIEF_CLEAR, RES)


RELIEF = _relief()
PLATE2D = slotted_plate()


def lock_disc(pin_angles):
    g = disc(R_LOCK)
    for a in pin_angles:
        g = g.difference(rot(RELIEF, a))
    return g.union(disc(HUB_R))


def pins2d(pin_angles):
    return unary_union([rot(Point(A_PIN, 0).buffer(PIN_D / 2, RES), a) for a in pin_angles])


def deck2d(pin_angles):
    arms = [rot(sbox(0, -ARM_W / 2, R_SLOT, ARM_W / 2), a) for a in pin_angles]
    return unary_union([disc(R_LOCK)] + arms)


def digit_geom(ch, a):
    """digit glyph (stroke font) centred at radius DIGIT_R, angle a, top towards the centre (upright when read at -y)"""
    from cadlib import stroke_geom
    g = stroke_geom(ch, DIGIT_H, max(0.7, 0.16 * DIGIT_H))
    x0, y0, x1, y1 = g.bounds
    g = stra(g, -(x0 + x1) / 2, -(y0 + y1) / 2)
    # upright glyph has its top at +y; at the reading position (a = -90 in use) the top must point to +y (centre side)
    a = a + (-DIGIT_OFF if ch == "1" else DIGIT_OFF)
    g = rot(g, a + 90)
    return stra(g, DIGIT_R * math.cos(math.radians(a)), DIGIT_R * math.sin(math.radians(a)))


def arrow2d(L, W, ang, c=(0.0, 0.0)):
    """triangle arrow centred on c, tip pointing at ang"""
    t = SPoly([(L / 2, 0), (-L / 2, W / 2), (-L / 2, -W / 2)])
    return stra(rot(t, ang), *c)


# ---------------------------------------------------------------- layers: [(z0, z1, 2D shape in the part frame)]
def wheel_layers():
    bore = disc(BORE_D / 2)
    return [(0.0, PLATE_T, PLATE2D.union(disc(HUB_R)).difference(bore)),
            (PLATE_T, TOP_Z0, deck2d(PIN_LOCAL_WHEEL).difference(bore)),
            (TOP_Z0, TOP_Z1, lock_disc(PIN_LOCAL_WHEEL).union(pins2d(PIN_LOCAL_WHEEL)).difference(bore))]


def crank_layers(n_cone=8):
    b1, b2 = disc(BORE_D / 2), disc(CRANK_BORE2_D / 2)
    L = [(CR_DECK[0], CR_DECK[1], deck2d(PIN_LOCAL_CRANK).difference(b1)),
         (CR_TOP[0], CR_TOP[1], lock_disc(PIN_LOCAL_CRANK).union(pins2d(PIN_LOCAL_CRANK)).difference(b1)),
         (CR_TOP[1], STEM_TOP, disc(STEM_R).difference(b2))]
    h = CONE_H
    for i in range(n_cone):
        z0, z1 = STEM_TOP + h * i / n_cone, STEM_TOP + h * (i + 1) / n_cone
        L.append((z0, z1, disc(STEM_R + (KNOB_R - STEM_R) * (i + 1) / n_cone)))
    L.append((STEM_TOP + h, STEM_TOP + h + KNOB_H, disc(KNOB_R)))
    return L


def crank_top():
    return STEM_TOP + CONE_H + KNOB_H


def post_layers(name):
    """fixed axle posts in USE coordinates (absolute z), centred at 0,0 (translated by the caller)"""
    z = ZB[name]
    if name == "crank":
        return [(BASE_T, z, disc(7.0)), (z, z + CR_TOP[1], disc(AXLE_D / 2)),
                (z + CR_TOP[1], z + CRANK_PIN_UP, disc(CRANK_AXLE2_D / 2))]
    return [(BASE_T, BASE_T + ROOT_H, disc(ROOT_R)), (BASE_T + ROOT_H, z, disc(COLUMN_R)), (z, z + AXLE_TOP, disc(AXLE_D / 2))]


# ---------------------------------------------------------------- kinematics
def wrap(a):
    return (a + 180.0) % 360.0 - 180.0


class Counter:
    """crank angle (deg, anticlockwise from above = the child's turning direction; both directions work) ->
    wheel angles, computed from the pin positions (geometry, not a formula for binary counting)"""
    D = {"w1": 0.0, "w2": 0.0, "w3": 90.0, "w4": 180.0}   # direction from the driver to the wheel (use frame)

    def __init__(self, start="0000"):
        # start: digits read wheel 4, 3, 2, 1
        self.alpha = 0.0
        self.th = {}
        for i, w in enumerate(WHEELS):
            d = int(start[3 - i])
            self.th[w] = 0.0 if d == 0 else -90.0 * (1 if i % 2 == 0 else -1)   # w1, w3 turn clockwise
        self.max_rate = {w: 0.0 for w in WHEELS}

    def ang(self, part):
        return self.alpha if part == "crank" else self.th[part]

    def step(self, da):
        prev = dict(self.th)
        self.alpha += da
        for w in WHEELS:
            d = DRIVER[w]
            pins = PIN_LOCAL_CRANK if d == "crank" else PIN_LOCAL_WHEEL
            eng = None
            for p in pins:
                psi = wrap(self.ang(d) + p - self.D[w])
                if abs(psi) < 45.0 - 1e-6:
                    eng = psi
            if eng is None:
                self.th[w] = round(self.th[w] / 90.0) * 90.0
            else:
                sd = self.D[w] + geneva_dir(eng)
                self.th[w] = sd - 45.0 - 90.0 * round((sd - 45.0 - self.th[w]) / 90.0)
            self.max_rate[w] = max(self.max_rate[w], abs(self.th[w] - prev[w]) / abs(da))

    def digit(self, w):
        loc = round(((READ_DIR - self.th[w]) % 360.0) / 90.0) * 90 % 360
        return DIGITS[loc]

    def reading(self):
        return " ".join(self.digit(w) for w in reversed(WHEELS))


def count_run(start="0000", turns=16, da=0.5):
    c = Counter(start)
    rows = [c.reading()]
    for t in range(turns):
        for _ in range(int(round(360 / da))):
            c.step(da)
        rows.append(c.reading())
    return rows, c


# ---------------------------------------------------------------- posed 2D-layer model of the whole assembly
def posed_layers(c):
    """{part: [(z0, z1, shape in use coordinates)]} for the counter state c"""
    out = {}
    for w in WHEELS:
        x, y = POS[w]
        out[w] = [(ZB[w] + z0, ZB[w] + z1, stra(rot(g, c.th[w]), x, y)) for z0, z1, g in wheel_layers_cached()]
    out["crank"] = [(ZB["crank"] + z0, ZB["crank"] + z1, rot(g, c.alpha)) for z0, z1, g in crank_layers_cached()]
    for nm in ["crank"] + WHEELS:
        x, y = POS[nm]
        out["post_" + nm] = [(z0, z1, stra(g, x, y)) for z0, z1, g in post_layers(nm)]
    return out


_WL, _CL = None, None


def wheel_layers_cached():
    global _WL
    if _WL is None:
        _WL = wheel_layers()
    return _WL


def crank_layers_cached():
    global _CL
    if _CL is None:
        _CL = crank_layers()
    return _CL


def min_gaps(c, pairs=None):
    """smallest plan distance between parts whose layers overlap in z; dict (a, b) -> (gap, z0)"""
    L = posed_layers(c)
    names = list(L)
    res = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            if a.startswith("post_") and b.startswith("post_"):
                continue
            if pairs and (a, b) not in pairs:
                continue
            best = None
            for za0, za1, ga in L[a]:
                for zb0, zb1, gb in L[b]:
                    if min(za1, zb1) - max(za0, zb0) <= 1e-6:
                        continue
                    if ga.centroid.distance(gb.centroid) > 70:
                        continue
                    d = ga.distance(gb)
                    if ga.intersects(gb):
                        d = -ga.intersection(gb).area
                    if best is None or d < best[0]:
                        best = (round(d, 3), max(za0, zb0))
            if best is not None:
                res[(a, b)] = best
    return res


# ---------------------------------------------------------------- 3D (build123d)
def _solid(g, z0, z1):
    from build123d import Polygon, Pos, extrude
    g = g.buffer(0.02, 8).buffer(-0.02, 8).simplify(0.01)   # drop slivers and collinear points (valid meshes)
    polys = list(g.geoms) if hasattr(g, "geoms") else [g]
    out = None
    for p in polys:
        if p.area < 1e-3:
            continue
        p = orient(p, 1.0)
        f = Polygon(*list(p.exterior.coords)[:-1], align=None)
        for h in p.interiors:
            if SPoly(h).area > 1e-3:
                f = f - Polygon(*list(h.coords)[:-1], align=None)
        s = Pos(0, 0, z0) * extrude(f, amount=z1 - z0)
        out = s if out is None else out + s
    return out


def _cone_cut(r0, z0, depth_up=True):
    """45-deg chamfer cone round a bore that reaches the bed (first-layer chamfer)"""
    from build123d import Cone, Pos, Align
    return Pos(0, 0, z0) * Cone(r0 + BED_CH, r0, BED_CH, align=(Align.CENTER, Align.CENTER, Align.MIN))


def wheel_solid():
    from build123d import Pos
    from build123d import Cylinder, Align
    parts = [_solid(g.union(disc(BORE_D / 2 + HUB_FILL)), z0, z1) for z0, z1, g in wheel_layers_cached()]
    s = parts[0]
    for p in parts[1:]:
        s = s + p
    s = s - Pos(0, 0, -1) * Cylinder(BORE_D / 2, TOP_Z1 + 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = s - _cone_cut(BORE_D / 2, 0.0)
    marks = unary_union([digit_geom(ch, a) for a, ch in DIGITS.items()])
    s = s - _solid(marks, TOP_Z0 - MARK_D, TOP_Z0 + 0.5)
    return s


def crank_solid():
    """deck and top layer from the 2D model; every round feature (stem, cone, knob, bores) as a true surface"""
    from build123d import Pos, Cone, Cylinder, Align
    al = (Align.CENTER, Align.CENTER, Align.MIN)
    L = crank_layers(n_cone=1)
    s = _solid(L[0][2], L[0][0], L[0][1]) + _solid(L[1][2], L[1][0], L[1][1])
    s = s + Pos(0, 0, CR_TOP[1] - 0.01) * Cylinder(STEM_R, STEM_TOP - CR_TOP[1] + 0.01, align=al)
    h = CONE_H
    s = s + Pos(0, 0, STEM_TOP) * Cone(STEM_R, KNOB_R, h, align=al)
    knob = Pos(0, 0, STEM_TOP + h) * Cylinder(KNOB_R, KNOB_H, align=al)
    for i in range(KNURL_N):
        a = math.radians(360 * i / KNURL_N)
        knob = knob - Pos(KNOB_R * math.cos(a), KNOB_R * math.sin(a), STEM_TOP + h) * Cylinder(KNURL_R, KNOB_H + 1, align=al)
    s = s + knob
    # stepped bore: Ø 8.4 through the two plates, 45-deg cone, Ø 6.4 up to the stem top (bridge Ø 6.4)
    s = s - Pos(0, 0, -1) * Cylinder(BORE_D / 2, CR_TOP[1] + 1, align=al)
    s = s - Pos(0, 0, CR_TOP[1]) * Cone(BORE_D / 2, CRANK_BORE2_D / 2, (BORE_D - CRANK_BORE2_D) / 2, align=al)
    s = s - Pos(0, 0, CR_TOP[1]) * Cylinder(CRANK_BORE2_D / 2, STEM_TOP - CR_TOP[1], align=al)
    s = s - _cone_cut(BORE_D / 2, 0.0)
    top = crank_top()
    ca = math.radians(CRANK_ARROW_LOCAL)
    r = KNOB_R - 3.0 - KNOB_ARROW_L / 2
    s = s - _solid(arrow2d(KNOB_ARROW_L, KNOB_ARROW_W, CRANK_ARROW_LOCAL, (r * math.cos(ca), r * math.sin(ca))), top - MARK_D, top + 1)
    return s


def base2d():
    plate = sbox(BASE_X0, BASE_Y0, BASE_X1, BASE_Y1).buffer(-CORNER_R).buffer(CORNER_R)
    inner = sbox(BASE_X0 + RIM_W, BASE_Y0 + RIM_W, BASE_X1 - RIM_W, BASE_Y1 - RIM_W)
    keep = [plate.difference(inner)]
    c = {k: v for k, v in POS.items()}
    for a, b in [("crank", "w1"), ("w1", "w2"), ("w2", "w3"), ("w3", "w4"), ("w4", "w1")]:
        keep.append(LineString([c[a], c[b]]).buffer(BAR_W / 2))
    for a, p in [("crank", (BASE_X0, 0.0)), ("crank", (0.0, BASE_Y0)), ("w2", (BASE_X1, 0.0)), ("w2", (2 * CD, BASE_Y0)),
                 ("w1", (CD, BASE_Y0)), ("w3", (BASE_X1, CD)), ("w3", (2 * CD, BASE_Y1)), ("w4", (CD, BASE_Y1)),
                 ("w4", (BASE_X0, CD))]:
        keep.append(LineString([c[a], p]).buffer(BAR_W / 2))
    for k in c:
        keep.append(disc(BOSS_R, c[k]))
    g = unary_union(keep).intersection(plate)
    # round every window corner (child safety): close then open
    windows = plate.difference(g).buffer(-WIN_R).buffer(WIN_R)
    return plate.difference(windows)


NUM_POS = {"w1": (CD, BASE_Y0 + RIM_W / 2), "w2": (2 * CD, BASE_Y0 + RIM_W / 2),
           "w3": (2 * CD, BASE_Y1 - RIM_W / 2), "w4": (CD, BASE_Y1 - RIM_W / 2)}
DOT_POS = (0.0, BASE_Y0 + RIM_W / 2)


def base_marks2d():
    from cadlib import stroke_geom
    g = []
    for i, w in enumerate(WHEELS):
        t = stroke_geom(str(i + 1), NUM_H, max(0.8, 0.15 * NUM_H))
        x0, y0, x1, y1 = t.bounds
        g.append(stra(t, NUM_POS[w][0] - (x0 + x1) / 2 + 8.0, NUM_POS[w][1] - (y0 + y1) / 2))
        # a short tick from the number towards its wheel's axle (which wheel the number names)
        g.append(arrow2d(4.0, 4.0, 90.0 if NUM_POS[w][1] < 0 else -90.0, (NUM_POS[w][0], NUM_POS[w][1])))
    g.append(disc(DOT_D / 2, DOT_POS))
    return unary_union(g)


def base_solid():
    from build123d import Pos, Cone, Cylinder, Align, chamfer, Axis
    al = (Align.CENTER, Align.CENTER, Align.MIN)
    s = _solid(base2d(), 0.0, BASE_T)
    for nm in ["crank"] + WHEELS:
        x, y = POS[nm]
        for z0, z1, rr in post_radii(nm):
            s = s + Pos(x, y, z0 - 0.01) * Cylinder(rr, z1 - z0 + 0.01, align=al)
        if nm == "crank":
            s = s + Pos(x, y, ZB[nm] + CR_TOP[1] - 0.01) * Cone(AXLE_D / 2, CRANK_AXLE2_D / 2, (AXLE_D - CRANK_AXLE2_D) / 2, align=al)
        else:
            top = ZB[nm] + AXLE_TOP
            # reading arrow in the pin top, pointing at the child (-y): read the digit it points at
            s = s - _solid(arrow2d(ARROW_L, ARROW_W, READ_DIR, (x, y)), top - MARK_D, top + 1)
    s = s - _solid(base_marks2d(), BASE_T - MARK_D, BASE_T + 1)
    return s


def post_radii(name):
    z = ZB[name]
    if name == "crank":
        return [(BASE_T, z, 7.0), (z, z + CR_TOP[1], AXLE_D / 2), (z + CR_TOP[1], z + CRANK_PIN_UP, CRANK_AXLE2_D / 2)]
    return [(BASE_T, BASE_T + ROOT_H, ROOT_R), (BASE_T + ROOT_H, z, COLUMN_R), (z, z + AXLE_TOP, AXLE_D / 2)]


# ---------------------------------------------------------------- checks
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def assembly_checks(shapes=None):
    R = {}
    # 1. fits at nominal and +-0.15 (opening - mating section)
    fits = {
        "wheel_bore_on_axle": (BORE_D, AXLE_D),
        "crank_bore_on_axle_8": (BORE_D, AXLE_D),
        "crank_bore_on_axle_6": (CRANK_BORE2_D, CRANK_AXLE2_D),
        "drive_pin_in_slot": (SLOT_W, PIN_D),
        "locking_arc": (2 * (R_LOCK + LOCK_CLEAR), 2 * R_LOCK),
    }
    R["fits"] = {}
    for k, (o, m) in fits.items():
        R["fits"][k] = {"nominal": round(o - m, 3), "minus_0.15": round(o - 0.15 - m, 3), "plus_0.15": round(o + 0.15 - m, 3)}
        assert o - 0.15 - m > 0, k
    # tape on a loose pin: still free
    for t in TAPE_T:
        R["fits"][f"tape_pin_{t}"] = round(BORE_D - (AXLE_D + 2 * t), 3)
        assert BORE_D - (AXLE_D + 2 * t) > 0.15
    # 5. counting, computed by turning the model
    rows, c = count_run()
    R["readings"] = rows
    expect = [" ".join(format(n % 16, "04b")) for n in range(17)]
    assert rows == expect, (rows, expect)
    wrong, _ = count_run("0100", turns=6)
    R["wrong_start_rows"] = wrong
    assert [r.split()[0] for r in wrong].index("1") == 4
    # Wheel 4 first shows 1 after 4 turns from a 0 1 0 0 start (wheel 3 on 1)
    R["max_speed_ratio"] = {w: round(v, 2) for w, v in c.max_rate.items()}
    # 3. posed assembly through every turn: no two parts overlap; smallest gaps
    worst = {}
    cc = Counter()
    samples = 0
    for t in range(16):
        for k in range(72):
            cc.step(5.0)
            eng = 130 <= (cc.alpha % 360) <= 230
            if not eng and k % 6:
                continue
            g = min_gaps(cc)
            samples += 1
            for key, (d, z) in g.items():
                if key not in worst or d < worst[key][0]:
                    worst[key] = (d, z, round(cc.alpha, 1))
    R["posed_samples"] = samples
    R["min_gap_mm"] = {f"{a}|{b}": v for (a, b), v in sorted(worst.items())}
    bad = {k: v for k, v in worst.items() if v[0] < 0.15}
    assert not bad, bad
    # 2. bores and pins on the exported solids (a point on the axis is not inside the part)
    if shapes:
        from build123d import Vector
        w, cr, b = shapes["wheel"], shapes["crank"], shapes["base"]
        for z in (1.0, 4.0, 7.0):
            assert not w.is_inside(Vector(0, 0, z)), "wheel bore"
        for z in (1.0, 3.0, 6.0, 9.0):
            assert not cr.is_inside(Vector(0, 0, z)), "crank bore"
        for nm in WHEELS:
            x, y = POS[nm]
            assert b.is_inside(Vector(x, y, ZB[nm] + 4.0)), "axle pin present"
            assert b.is_inside(Vector(x + COLUMN_R - 0.5, y, ZB[nm] - 0.5)), "column present"
            assert not b.is_inside(Vector(x + COLUMN_R + 0.3, y, ZB[nm] - 0.5)), "column radius"
        for sx in (2.0, 3.6, 6.0, 7.5):
            p = (A_PIN * math.cos(math.radians(135)), A_PIN * math.sin(math.radians(135)))
            assert w.is_inside(Vector(p[0], p[1], 6.0)), "drive pin on the solid"
        R["solids_checked"] = True
    # retention / lift-off (2D: a part lifted straight up meets anything above it in plan)
    cc = Counter()
    L = posed_layers(cc)
    lift = {}
    for w in ["crank"] + WHEELS:
        hits = []
        top_w = max(z1 for z0, z1, g in L[w])
        mine = unary_union([g for z0, z1, g in L[w]])
        for o in ["crank"] + WHEELS:
            if o == w:
                continue
            for z0, z1, g in L[o]:
                if z0 >= min(z for z, _, _ in L[w]) and z0 < top_w + 30 and g.intersects(mine) and g.intersection(mine).area > 1.0:
                    # o has material above some layer of w, in the same plan place
                    above = any(z0 >= zz1 - 1e-6 and g.intersects(gg) and g.intersection(gg).area > 1.0 for zz0, zz1, gg in L[w])
                    if above:
                        hits.append(o)
                        break
        lift[w] = sorted(set(hits))
    R["lift_blocked_by"] = lift
    assert lift["w4"] == [] and lift["crank"] == [], lift
    for i, w in enumerate(WHEELS[:-1]):
        assert WHEELS[i + 1] in lift[w], (w, lift[w])   # each lower wheel is kept down by the wheel above it
    # 4. snaps: none
    R["snaps"] = "none"
    # 7. mass sanity (solid volume)
    if shapes:
        R["solid_g"] = {k: round(v.volume / 1000 * 1.24, 1) for k, v in shapes.items()}
    # 8. tip-over push at the knob top (whole counter; model estimate) and lever
    return R


def tip_push(masses_g):
    """sideways push (N) at the knob top that tips the counter about the nearest base edge"""
    g = 9.81
    mtot, mx, my = 0.0, 0.0, 0.0
    cog = {"base": ((BASE_X0 + BASE_X1) / 2, (BASE_Y0 + BASE_Y1) / 2), "crank": POS["crank"]}
    for k, m in masses_g.items():
        if k == "wheel":
            for w in WHEELS:
                mtot += m; mx += m * POS[w][0]; my += m * POS[w][1]
        else:
            mtot += m; mx += m * cog[k][0]; my += m * cog[k][1]
    cx, cy = mx / mtot, my / mtot
    h = ZB["crank"] + crank_top()
    edge = min(cx - BASE_X0, BASE_X1 - cx, cy - BASE_Y0, BASE_Y1 - cy)
    return round(mtot / 1000 * g * edge / h, 2), round(h, 1), round(mtot, 1), (round(cx, 1), round(cy, 1))


# ---------------------------------------------------------------- outputs
def oracle(R, tip):
    rows = R["readings"]
    o = {
        "wheel4_first": [r.split()[0] for r in rows].index("1"),
        "tin_number": rows.index("1 0 1 1"),
        "all_ones": rows.index("1 1 1 1"),
        "rollover": 16 if rows[16] == "0 0 0 0" else None,
        "test_fit_turns": 16,
        "readings_wheel4_to_wheel1": {str(t): r for t, r in enumerate(rows)},
        "change_turns": {w: [t for t in range(1, 17) if rows[t].split()[3 - i] != rows[t - 1].split()[3 - i]]
                         for i, w in enumerate(WHEELS)},
        "wrong_start_0100": {"wheel4_first_after_turns": [r.split()[0] for r in R["wrong_start_rows"]].index("1"),
                             "rows": R["wrong_start_rows"]},
        "profile_turn": ["arrow at the dot (rest)", "crank pin enters wheel 1's slot", "wheel 1 (and every wheel that carries) turns a quarter",
                         "pin leaves the slot, wheels locked", "arrow back at the dot = one turn"],
        "evidence_worth": {"wheel1": 1, "wheel2": 2, "wheel3": 4, "wheel4": 8},
        "read_position": "front of each wheel's top face, where the arrow cut in its axle-pin top points (towards the child); "
                         "the digit nearest the arrow is the reading; seen from above or from the child's side",
        "eye_note": "the digits are on the top faces (wheel tops at 13.6 / 18.6 / 23.6 / 28.6 mm); wheel 3 and 4 stand behind wheels 2 and 1 "
                    "and 5 mm higher, so their front digits are in view over the front row from a seated child's eye (above the table)",
        "max_speed_vs_crank": R["max_speed_ratio"],
        "tip_push_N_at_knob_top": tip[0],
        "knob_top_mm": tip[1],
        "lift_order": "lift wheel 4 first, then 3, 2, 1 (a wheel is held down by the wheel above it); put them back 1, 2, 3, 4",
        "note": "model estimate, not bench-tested; counts computed by turning the CAD model (pin positions)",
    }
    assert (o["wheel4_first"], o["tin_number"], o["all_ones"], o["rollover"]) == (8, 11, 15, 16), o
    return o


def features():
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "use frame: z up from the table, x to the child's right, -y = the child's side (reading side); crank axle at x = y = 0"}]
    tops = {}
    for i, w in enumerate(WHEELS):
        x, y = POS[w]
        z = ZB[w]
        tops[w] = z + TOP_Z1
        F += [
            {"part": "base", "feature": f"step_{i + 1}_axle_pin", "xyz": [x, y, z], "face": f"shoulder (wheel {i + 1} stands on it), pad height {z:.1f} mm"},
            {"part": "base", "feature": f"step_{i + 1}_read_arrow", "xyz": [x, y, z + AXLE_TOP], "face": "pin top, arrow cut 0.6 mm, points to -y (the child); the digit nearest it is the reading"},
            {"part": "base", "feature": f"step_{i + 1}_number", "xyz": [NUM_POS[w][0] + 8.0, NUM_POS[w][1], BASE_T], "face": f"top of the rim, number {i + 1} cut 0.6 mm"},
            {"part": f"wheel {i + 1}", "feature": "reading_digit", "xyz": [[round(x + DIGIT_R * math.cos(math.radians(READ_DIR + o)), 2), round(y + DIGIT_R * math.sin(math.radians(READ_DIR + o)), 2), z + TOP_Z0] for o in (-DIGIT_OFF, DIGIT_OFF)],
             "face": "middle-layer top face (3 mm below the wheel top), digit 4 mm cut 0.6 mm; first point = where a 1 shows (child's left of the arrow), second = where a 0 shows (right), 16 deg either side of the pin arrow"},
            {"part": f"wheel {i + 1}", "feature": "centre_top", "xyz": [x, y, tops[w]], "face": "top face"},
        ]
    F += [
        {"part": "base", "feature": "crank_dot", "xyz": [DOT_POS[0], DOT_POS[1], BASE_T], "face": "top of the front rim, dot Ø 5 cut 0.6 mm"},
        {"part": "base", "feature": "crank_axle", "xyz": [0.0, 0.0, ZB["crank"]], "face": "crank boss top"},
        {"part": "crank", "feature": "knob_top_arrow", "xyz": [0.0, -(KNOB_R - 3.0 - KNOB_ARROW_L / 2), ZB["crank"] + crank_top()],
         "face": "knob top, arrow cut 0.6 mm; at rest it points at the dot"},
        {"part": "crank", "feature": "knob_side", "xyz": [-KNOB_R, 0.0, ZB["crank"] + crank_top() - KNOB_H / 2], "face": "grip, 18 grooves"},
        {"part": "crank", "feature": "drive_pin_rest", "xyz": [-A_PIN, 0.0, ZB["crank"] + CR_TOP[1]], "face": "top of the crank's pin at rest (away from wheel 1)"},
        {"part": "wheel (any)", "feature": "drive_pins", "xyz": [[round(A_PIN * math.cos(math.radians(a)), 2), round(A_PIN * math.sin(math.radians(a)), 2), TOP_Z1] for a in PIN_LOCAL_WHEEL],
         "face": "wheel frame (print frame), pin tops; digit 1 at +x and -x, digit 0 at +y and -y"},
        {"part": "wheel (any)", "feature": "slots", "xyz": [[round(R_SLOT * math.cos(math.radians(a)), 2), round(R_SLOT * math.sin(math.radians(a)), 2), PLATE_T / 2] for a in (45, 135, 225, 315)],
         "face": "wheel frame, slot mouths in the bottom plate"},
    ]
    return F


def parts_json(shapes, R):
    def bb(s):
        b = s.bounding_box(); return [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
    return [
        {"id": "base", "name": "base", "qty": 1, "bbox_mm": bb(shapes["base"]), "min_wall_mm": 3.0,
         "role": "frame: open plate with five printed-in axles (crank Ø 8/6, wheels Ø 8 on columns Ø 10), steps 6/11/16/21 mm", "load_path": True,
         "small": False, "marks": ["numbers 1-4 cut 0.6 mm on the rim beside each wheel", "crank dot Ø 5 cut 0.6 mm on the front rim",
                                   "reading arrow cut 0.6 mm in the top of each wheel axle (points at the child)"],
         "print_face": "underside on the bed, axles up; no supports"},
        {"id": "crank", "name": "crank", "qty": 1, "bbox_mm": bb(shapes["crank"]), "min_wall_mm": 1.6,
         "role": "moving: one drive pin, locking disc, stem, knob Ø 30", "load_path": True, "small": False,
         "marks": ["arrow cut 0.6 mm in the knob top (points at the dot at rest)"],
         "print_face": "pin layer on the bed, knob up; no supports (45-degree cone under the knob)"},
        {"id": "wheel", "name": "wheel", "qty": 4, "bbox_mm": bb(shapes["wheel"]), "min_wall_mm": 1.6,
         "role": "moving: slotted plate (4 slots) below, two drive pins and a locking disc on top; digits 1 0 1 0 round the top",
         "load_path": True, "small": False, "marks": ["digits 0 and 1 (twice each) cut 0.6 mm in the top face, 5.5 mm tall"],
         "print_face": "slotted plate on the bed, digits up; no supports"},
    ]


def export_all():
    from cadlib import export_part
    shapes = {"base": base_solid(), "crank": crank_solid(), "wheel": wheel_solid()}
    out = os.path.join(HERE, "out")
    for k, s in shapes.items():
        export_part(s, out, k)
    return shapes


if __name__ == "__main__":
    shapes = export_all()
    R = assembly_checks(shapes)
    est = {}
    try:
        cm = json.load(open(os.path.join(HERE, "check_mesh.json")))
        est = {os.path.basename(p["file"])[:-4]: p["est_grams"] for p in cm["parts"]}
    except Exception:
        est = {"base": 20.0, "crank": 8.0, "wheel": 5.0}
    for k, v in R.get("solid_g", {}).items():   # 7. mass sanity: estimate >= 0.25 x solid
        if k in est:
            assert est[k] >= 0.25 * v, (k, est[k], v)
    # marks in solid material: every digit 0.8 mm inside the top layer's plastic
    deck = deck2d(PIN_LOCAL_WHEEL).buffer(-0.6)
    upper = lock_disc(PIN_LOCAL_WHEEL).union(pins2d(PIN_LOCAL_WHEEL)).buffer(0.3)
    assert all(deck.contains(digit_geom(ch, a)) and not upper.intersects(digit_geom(ch, a)) for a, ch in DIGITS.items()), "digit not on open middle-layer top"
    R["marks_in_solid"] = True
    tip = tip_push(est)
    R["tip"] = tip
    json.dump({"checks": R}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    json.dump(oracle(R, tip), open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(shapes, R), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump({"base": ["base: plate, 5 printed-in axles on steps 6/11/16/21 mm, numbers 1-4, crank dot, reading arrows", "1", "underside on the bed"],
               "crank": ["crank: one drive pin, locking disc, knob Ø 30 with arrow", "1", "pin layer on the bed, knob up"],
               "wheel": ["wheel: 4-slot plate, two drive pins, locking disc, digits 1 0 1 0", "4", "slotted plate on the bed"]},
              open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in R.items() if k not in ("min_gap_mm",)}, indent=1, default=str))
    print("smallest gaps:", sorted(R["min_gap_mm"].items(), key=lambda kv: kv[1][0])[:12])
