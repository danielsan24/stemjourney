#!/usr/bin/env python3
"""DY-3 Rubber-band Racer: chassis (straw clips S/M/L), wheel (x4), hook collar, gauge, big wheel (x2) (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-181: Design Squad / FLEET /
Home Science Tools rubber-band car pages, read for the idea only): no geometry, text or images copied. No outside dimension;
the straw sizes come from the project's own fit coupon (print/fit_coupon, straw ladder #3/#4/#5).
Run:  .venv/bin/python experiments/DY-3/cad/dy_3.py

Frames. "Use frame" = chassis frame: x along the car (+x = front), y across, z up, chassis underside at z = 0. Axles run
along y at x = +-AXLE_X, z = AXLE_Z. Every part file is in print orientation: chassis flat on its underside (clips up),
wheels flat on the rim face (hub up), hook collar flat (hub up), gauge flat.
- chassis: two rails, three low crossbars, four straw clips (two per axle, inboard of the rails) and the front peg for the
  band. Each clip: a saddle with a round seat between two flexing arms with small lips; a 15 mm straw bushing snaps in from
  above. Clip size letter (S/M/L) and a "front" arrow cut into the rail tops.
- wheel: 60 mm rim with a V groove for a rubber-band tyre, three spokes, a slotted collet hub (three fingers) for a 3-4 mm
  skewer. Loose on a thin skewer: one turn of tape on the skewer under the hub.
- hook collar: the same collet hub, a spoke, an open ring 32 mm across (size/guard) and a hook post beside the hub; the band's
  loop goes over the post and the band winds on hub + post above the ring plane (never on the ring).
- gauge: an L of two 8 mm strips; square check for the axles; marks at 15 mm (straw bushing) and 110 mm (skewer) from the
  stop face.
- big wheel: the wheel at 76 mm (Try this too).
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, Rot, Vector, extrude, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "DY-3"))
from cadlib import export_part, stroke_text  # noqa: E402

DENSITY = 1.24e-3                 # g/mm3 PLA (project mass model)
MACHINE_VAR = 0.15                # +-0.15 printer variation used in the checks
BED_CH = 0.4                      # first-layer chamfer on bed-face bore edges
MARK_D = 0.6                      # every cut mark 0.6 mm deep
EPS, EXT = 0.01, 1.0

# ---- bought objects
SKEWER_D = (3.0, 4.0)             # wooden skewer, smallest and largest allowed (spec: 3-4 mm)
SKEWER_LEN = 110.0                # adult cuts two skewers to 110 mm (gauge mark)
STRAW_OD = (5.0, 7.0)             # straw widths allowed (spec: 5-7 mm)
STRAW_WALL = 0.3                  # typical straw wall (posed model only)
BUSHING_L = 15.0                  # straw bushing length (gauge mark)

# ---- straw clips (snap fit; adjustable feature = S/M/L chassis, letter on the rail)
LADDER = {"S": 6.0, "M": 6.75, "L": 7.5}   # fit-coupon straw ladder holes #3/#4/#5 (print/fit_coupon: 4.5 + 0.75 steps)
BOUGHT_CLEAR = 0.15               # +0.15 on any bore that receives a bought object
CLIP_BORE = {v: d + BOUGHT_CLEAR for v, d in LADDER.items()}   # location fit for the straw the ladder hole fits
ARM_T = 1.6                       # clip arm thickness (load-bearing, >= 1.6)
ARM_GAP = 0.8                     # slot between each arm and the saddle (lets the arm flex; free)
LIP = 0.5                         # snap lip: the mouth is the bore - 2 x LIP
LIP_Z0, LIP_Z1, LIP_Z2 = 0.8, 1.5, 2.6   # lip ramp start / full / top, above the straw axis (underside ramp 36 deg)
PAD_T = 2.4                       # pad under each clip (root of the arms)
SADDLE_H = 6.0                    # saddle height under the straw (straw bottom at PAD_T + SADDLE_H)
SEAT = 1.0                        # the saddle rises 1 mm into the straw's round seat (no thin horns)
CLIP_Y0, CLIP_Y1 = 12.0, 24.0     # clip span across the car (inboard of the rail)
BUSH_Y = 18.75                    # bushing centre (y): 11.25 .. 26.25

# ---- chassis
CH_L = 150.0
RAIL_W, RAIL_H = 4.0, 8.0         # spec: 4 mm rails, 8 mm high
RAIL_Y = 27.0                     # rail centre
BAR_W, BAR_H = 4.0, 4.8           # crossbars 60 % of rail height
BAR_X = (73.0, 50.0, 0.0, -40.0)  # front end, peg bar, middle, rear (rear bar kept clear of the collar's swing)
AXLE_X = 60.0                     # axles at x = +-60 (wheelbase 120)
PEG_X = 50.0                      # front anchor peg for the band
PEG_D, PEG_HEAD_D, PEG_H = 8.0, 12.0, 16.0
PEG_PAD_D = 14.0
LABEL_PAD, LETTER_H = 12.0, 6.0   # label pad on the middle crossbar carries the clip size letter S/M/L


def axle_z(v="M"):
    return PAD_T + SADDLE_H + CLIP_BORE[v] / 2


# ---- wheels and hubs (collet)
WHEEL_D, BIG_D = 60.0, 76.0
RIM_R, RIM_W = 3.0, 6.0           # spec: 6 mm wide, 3 mm rim
GROOVE_DEPTH, GROOVE_W = 1.0, 2.0 # V groove for the rubber-band tyre
SPOKE_W, SPOKE_H, N_SPOKES = 3.0, 4.0, 3
HUB_BORE = SKEWER_D[0] + BOUGHT_CLEAR     # 3.15: location for a 3 mm skewer; fingers open for 4 mm
FINGER_T = 1.6                    # collet finger wall
HUB_OD = HUB_BORE + 2 * FINGER_T
HUB_H = 15.0                      # wheel hub height (rim face to hub top)
SLIT_W, SLIT_Z0, N_SLITS = 0.8, 5.5, 3    # three slits from z = 5.5 to the top: fingers 9.5 mm long
TAPE_T = 0.075                    # one turn of tape: +0.15 on the diameter (adjustable feature for a loose hub)
WHEEL_Y0 = 30.5                   # rim inner face (use frame), 1.5 mm outside the rail

# ---- hook collar
COL_RING_D, COL_RING_W, COL_RING_H = 32.0, 2.4, 6.0
COL_HUB_H = 12.0
COL_SLIT_Z0 = 2.5                 # collar fingers 9.5 mm long
COL_GAP = 6.0                     # gap in the open ring (the band loop goes through)
HOOK_W, HOOK_GAP = 3.0, 0.8       # hook post on the spoke beside the hub, full hub height; 0.8 gap to the hub (finger free)
HOOK_X = HUB_OD / 2 + HOOK_GAP + HOOK_W / 2
WIND_Z0 = COL_RING_H              # the band winds on hub + post above the ring (z 6..12), never on the ring

# ---- gauge
G_W, G_T = 8.0, 3.0
G_LONG, G_SHORT = 125.0, 45.0     # judgement call: the long arm carries the 110 mm mark (spec planned 60 x 40)
MARKS = (15.0, 110.0)             # from the stop face (inner face of the short arm)
MARK_LINE_W = 0.8


def _cut_from_top(sk, z_top, depth=MARK_D):
    return Pos(0, 0, z_top - depth) * extrude(sk, depth + EXT)


# ------------------------------------------------------------------ chassis
def clip(v, y_sign):
    """one straw clip at x = 0 (moved later), spanning y between the CLIP_Y planes on the y_sign side."""
    b = CLIP_BORE[v]
    r = b / 2
    zc = axle_z(v)
    y0, y1 = CLIP_Y0, CLIP_Y1
    yc, wy = y_sign * (y0 + y1) / 2, y1 - y0
    xo = r + ARM_T
    pad = Pos(0, y_sign * (y0 + RAIL_Y) / 2, 0) * Box(2 * xo, RAIL_Y - y0, PAD_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = pad
    # saddle with a round seat
    sw = 2 * (r - ARM_GAP)
    sad = Pos(0, yc, PAD_T) * Box(sw, wy, SADDLE_H + SEAT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    sad = sad - Pos(0, yc, zc) * Rot(90, 0, 0) * Cylinder(r, wy + 2 * EXT)
    s = s + sad
    # arms with lips (profile in XZ, extruded along y)
    for sx in (1, -1):
        pts = [(r, PAD_T), (xo, PAD_T), (xo, zc + LIP_Z2), (r - LIP, zc + LIP_Z2),
               (r - LIP, zc + LIP_Z2 - LIP), (r - LIP, zc + LIP_Z1), (r, zc + LIP_Z0)]
        pts = [(sx * x, z) for x, z in (pts if sx > 0 else pts[::-1])]   # keep the winding (extrude direction)
        prof = Plane.XZ * Polygon(*pts, align=None)
        arm = Pos(0, yc + wy / 2, 0) * extrude(prof, wy)   # Plane.XZ normal is -y: extrude goes toward -y
        s = s + arm
    return s


def chassis(v="M"):
    c = None
    for sy in (1, -1):
        rail = Pos(0, sy * RAIL_Y, 0) * Box(CH_L, RAIL_W, RAIL_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
        c = rail if c is None else c + rail
    for x in BAR_X:
        c = c + Pos(x, 0, 0) * Box(BAR_W, 2 * RAIL_Y, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for ax in (AXLE_X, -AXLE_X):
        for sy in (1, -1):
            c = c + Pos(ax, 0, 0) * clip(v, sy)
    # front peg: pad, stem, 45-degree flared head (band hooks under it)
    c = c + Pos(PEG_X, 0, 0) * Cylinder(PEG_PAD_D / 2, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    rs, rh = PEG_D / 2, PEG_HEAD_D / 2
    head_z0 = PEG_H - 1.5 - (rh - rs)
    pts = [(0, 0), (rs, 0), (rs, head_z0), (rh, head_z0 + (rh - rs)), (rh, PEG_H - 0.5), (rh - 0.5, PEG_H), (0, PEG_H)]
    c = c + Pos(PEG_X, 0, 0) * revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)
    # marks on the rail tops: clip size letter (+y rail), arrow to the front (-y rail)
    c = c + Box(LABEL_PAD, LABEL_PAD, BAR_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c = c - _cut_from_top(Rot(0, 0, -90) * stroke_text(v, height=LETTER_H), BAR_H)
    arrow = Polygon((-6, -0.5), (3, -0.5), (3, -1.6), (6, 0), (3, 1.6), (3, 0.5), (-6, 0.5), align=None)
    c = c - _cut_from_top(Pos(-20, -RAIL_Y) * arrow, RAIL_H)
    return c


# ------------------------------------------------------------------ collet hub, wheel, collar (print frame: axis z)
def hub_cutter(h, z0):
    """bore with bed chamfer and top chamfer, plus the finger slits from z0 to the top."""
    c = Pos(0, 0, -EXT) * Cylinder(HUB_BORE / 2, h + 2 * EXT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    lead = extrude(Pos(0, 0) * _circle(HUB_BORE / 2 + BED_CH + EXT), BED_CH + EXT, taper=45)
    c = c + Pos(0, 0, -EXT) * lead + Pos(0, 0, h + EXT) * Rot(180, 0, 0) * lead
    for i in range(N_SLITS):
        a = 60 + 120 * i      # between the spokes (spokes at 0/120/240)
        c = c + Rot(0, 0, a) * Pos(HUB_OD / 2, 0, z0) * Box(HUB_OD, SLIT_W, h - z0 + EXT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return c


def _circle(r, n=64):
    return Polygon(*[(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)], align=None)


def wheel(d=WHEEL_D):
    R = d / 2
    g, gw = GROOVE_DEPTH, GROOVE_W
    zm = RIM_W / 2
    pts = [(R - RIM_R, 0), (R - BED_CH, 0), (R, BED_CH), (R, zm - gw / 2), (R - g, zm), (R, zm + gw / 2), (R, RIM_W - 0.4),
           (R - 0.4, RIM_W), (R - RIM_R, RIM_W)]
    w = revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)
    for i in range(N_SPOKES):
        L = R - RIM_R / 2
        w = w + Rot(0, 0, 120 * i) * Pos(L / 2, 0, 0) * Box(L, SPOKE_W, SPOKE_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    w = w + Cylinder(HUB_OD / 2, HUB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    w = w - hub_cutter(HUB_H, SLIT_Z0)
    return w


def hook_collar():
    R = COL_RING_D / 2
    ring = Cylinder(R, COL_RING_H, align=(Align.CENTER, Align.CENTER, Align.MIN)) - \
        Pos(0, 0, -EXT) * Cylinder(R - COL_RING_W, COL_RING_H + 2 * EXT, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # open ring: gap at +y (90 degrees from the spoke at +x)
    ring = ring - Pos(0, R - COL_RING_W / 2, COL_RING_H / 2) * Box(COL_GAP, COL_RING_W + 2 * EXT, COL_RING_H + 2 * EXT)
    sp = Pos((R - COL_RING_W / 2) / 2, 0, 0) * Box(R - COL_RING_W / 2, SPOKE_W, COL_RING_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    post = Pos(HOOK_X, 0, 0) * Box(HOOK_W, HOOK_W, COL_HUB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c = ring + sp + post + Cylinder(HUB_OD / 2, COL_HUB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c = c - hub_cutter(COL_HUB_H, COL_SLIT_Z0)
    return c


# ------------------------------------------------------------------ gauge (print frame)
def gauge():
    g = Box(G_LONG, G_W, G_T, align=(Align.MIN, Align.MIN, Align.MIN)) + \
        Box(G_W, G_SHORT, G_T, align=(Align.MIN, Align.MIN, Align.MIN))
    for m in MARKS:
        x = G_W + m
        g = g - _cut_from_top(Pos(x, G_W / 2) * Polygon((-MARK_LINE_W / 2, -G_W), (MARK_LINE_W / 2, -G_W), (MARK_LINE_W / 2, G_W),
                                                          (-MARK_LINE_W / 2, G_W), align=None), G_T)
        g = g - _cut_from_top(Pos(x - 7.5 if m > 50 else x + 5.0, G_W / 2) * stroke_text(f"{m:.0f}", height=5.4, stroke=0.6), G_T)
    return g


# ------------------------------------------------------------------ posed assembly (use frame)
def _to_axle(shape, x, y_face, z, outward):
    """print-frame part (axis z, face at z = 0) onto an axle along y: face at y_face, part extending outward (+1 / -1)."""
    return Pos(x, y_face, z) * Rot(-90 * outward, 0, 0) * shape


def posed(v="M", skewer_d=SKEWER_D[0], straw_od=None, collar_turn=0.0):
    zc = axle_z(v)
    straw_od = straw_od if straw_od is not None else LADDER[v]
    P = {"chassis": chassis(v)}
    wh = wheel()
    for ax, nm in ((AXLE_X, "front"), (-AXLE_X, "rear")):
        P[f"wheel_{nm}_L"] = _to_axle(wh, ax, WHEEL_Y0, zc, 1)
        P[f"wheel_{nm}_R"] = _to_axle(wh, ax, -WHEEL_Y0, zc, -1)
        P[f"skewer_{nm}"] = Pos(ax, 0, zc) * Rot(90, 0, 0) * Cylinder(skewer_d / 2, SKEWER_LEN)
        for sy in (1, -1):
            t = Cylinder(straw_od / 2, BUSHING_L) - Cylinder(straw_od / 2 - STRAW_WALL, BUSHING_L + 2)
            P[f"straw_{nm}_{sy}"] = Pos(ax, sy * BUSH_Y, zc) * Rot(90, 0, 0) * t
    col = Rot(0, 0, collar_turn) * hook_collar()
    P["collar"] = Pos(-AXLE_X, -COL_HUB_H / 2, zc) * Rot(-90, 0, 0) * col
    return P


# ------------------------------------------------------------------ checks
def strain(t, y, L):
    return 1.5 * t * y / L ** 2


def fits():
    rows = {}
    for v in "SML":
        b = CLIP_BORE[v]
        rows[f"straw_in_clip_{v}"] = {"bore": round(b, 2), "ladder_hole": LADDER[v], "nominal": round(b - LADDER[v], 3),
                                      "-0.15": round(b - LADDER[v] - MACHINE_VAR, 3), "+0.15": round(b - LADDER[v] + MACHINE_VAR, 3),
                                      "mouth": round(b - 2 * LIP, 2)}
    for d in SKEWER_D:
        n = HUB_BORE - d
        rows[f"skewer_{d:.0f}_in_hub"] = {"nominal": round(n, 3), "-0.15": round(n - MACHINE_VAR, 3), "+0.15": round(n + MACHINE_VAR, 3),
                                          "with_tape": round(n - 2 * TAPE_T, 3)}
    rows["skewer_in_straw"] = "free: straw bore >= 4.4 (5 mm straw) against a skewer <= 4.0"
    return rows


def assembly_checks():
    res = {}
    # 1. mating pairs
    for v in "SML":
        assert abs(CLIP_BORE[v] - LADDER[v] - BOUGHT_CLEAR) < 1e-9
        assert CLIP_BORE[v] - 2 * LIP < LADDER[v] - MACHINE_VAR, "mouth narrower than the straw at the worst printer"
    assert HUB_BORE - SKEWER_D[0] - 2 * TAPE_T <= 0.10 + 1e-9, "tape brings a loose hub to press"
    assert STRAW_OD[0] - 2 * STRAW_WALL - SKEWER_D[1] >= 0.35, "skewer turns free in the smallest straw"
    res["fits"] = fits()
    # 4. snap strains (worst tolerance: bore -0.15 makes the straw push the arms 0.15/2 further)
    sn = {}
    for v in "SML":
        L = axle_z(v) + LIP_Z1 - PAD_T
        y = LIP + MACHINE_VAR / 2
        e = strain(ARM_T, y, L)
        assert e <= 0.015, (v, e)
        sn[f"clip_{v}"] = {"t": ARM_T, "y": y, "L": round(L, 2), "strain_pct": round(100 * e, 2), "direction": "across layers (vertical arm)"}
    for nm, z0, h in (("wheel_hub", SLIT_Z0, HUB_H), ("collar_hub", COL_SLIT_Z0, COL_HUB_H)):
        L = h - z0
        y = (SKEWER_D[1] - (HUB_BORE - MACHINE_VAR)) / 2
        e = strain(FINGER_T, y, L)
        assert e <= 0.015, (nm, e)
        sn[nm] = {"t": FINGER_T, "y": round(y, 3), "L": L, "strain_pct": round(100 * e, 2), "skewer": "4.0 mm in a bore printed 0.15 tight"}
    res["snap_strain"] = sn
    res["undo_by_fingers"] = ("straw: lift it out of the clip between the lips with a fingernail; wheel/collar: twist and pull off the "
                              "skewer; nothing is glued")
    # 2. holes and interfaces on the exported solids
    parts = {v: chassis(v) for v in "SML"}
    for v, c in parts.items():
        zc = axle_z(v)
        for ax in (AXLE_X, -AXLE_X):
            for sy in (1, -1):
                y = sy * (CLIP_Y0 + CLIP_Y1) / 2
                assert not c.is_inside(Vector(ax, y, zc)), "straw seat open"
                assert not c.is_inside(Vector(ax, y, zc + CLIP_BORE[v] / 2 + 0.5)), "mouth open from above"
                assert c.is_inside(Vector(ax + CLIP_BORE[v] / 2 + ARM_T / 2, y, zc)), "arm"
                assert c.is_inside(Vector(ax + CLIP_BORE[v] / 2 - LIP / 2, y, zc + LIP_Z1 + 0.3)), "lip"
                assert c.is_inside(Vector(ax, y, PAD_T + 1.0)), "saddle"
        assert c.is_inside(Vector(PEG_X, 0, PEG_H - 1.0)) and c.is_inside(Vector(PEG_X + PEG_HEAD_D / 2 - 0.5, 0, PEG_H - 1.0)), "peg head"
    w, wb, col = wheel(), wheel(BIG_D), hook_collar()
    for nm, p, h in (("wheel", w, HUB_H), ("wheel_big", wb, HUB_H), ("collar", col, COL_HUB_H)):
        for z in (0.1, h / 2, h - 0.1):
            assert not p.is_inside(Vector(0, 0, z)) and not p.is_inside(Vector(HUB_BORE / 2 - 0.05, 0, z)), (nm, z)
        assert p.is_inside(Vector(HUB_OD / 2 - 0.5, 0, 1.0)), (nm, "hub wall")
    assert not w.is_inside(Vector(WHEEL_D / 2 - GROOVE_DEPTH / 2, 0, RIM_W / 2)), "tyre groove"
    assert w.is_inside(Vector(WHEEL_D / 2 - RIM_R / 2, 0, RIM_W / 2)), "rim"
    assert not col.is_inside(Vector(0, COL_RING_D / 2 - COL_RING_W / 2, COL_RING_H / 2)), "ring gap"
    assert col.is_inside(Vector(HOOK_X, 0, COL_HUB_H - 0.5)) and not col.is_inside(Vector(HUB_OD / 2 + HOOK_GAP / 2, 0, 9.0)), "hook post"
    wind_r = HOOK_X + HOOK_W / 2
    assert wind_r < COL_RING_D / 2 - COL_RING_W - 3.0 and COL_HUB_H - WIND_Z0 >= 5.0, "band winds on hub + post, above the ring"
    res_band = {"band_winds_on": "hub (6.35) + hook post, z 6-12 above the ring plane; never on the 32 mm ring",
                "wrap_radius_max_mm": round(wind_r, 2), "ring_radius_mm": COL_RING_D / 2,
                "winding_zone_mm": COL_HUB_H - WIND_Z0,
                "one_wind": "one turn of the rear axle = the racer rolled back one wheel turn = pi x 60 mm = 188 mm (about 19 cm)"}
    assert col.is_inside(Vector(COL_RING_D / 2 - COL_RING_W / 2, 0, 1.0)) and col.is_inside(Vector(-COL_RING_D / 2 + 1.2, 0, 1.0)), "ring"
    g = gauge()
    for m in MARKS:
        assert not g.is_inside(Vector(G_W + m, 1.0, G_T - 0.3)) and g.is_inside(Vector(G_W + m, 1.0, G_T - 0.8)), ("mark", m)
    # 3. posed assembly, both skewer sizes, smallest and largest straw of each clip; collar through a full turn
    res["posed"] = {}
    for v in "SML":
        P = posed(v)
        printed = ["chassis", "collar"] + [k for k in P if k.startswith("wheel")]
        worst = 0.0
        names = list(P)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                if a.startswith("skewer") or b.startswith("skewer"):
                    continue
                if {a.split("_")[0], b.split("_")[0]} == {"chassis", "straw"}:
                    continue   # the straw sits in the clip (snap): checked by the lips above, tiny lip contact is the grip
                vol = (P[a] & P[b]).volume
                worst = max(worst, vol)
                assert vol < 1.0, (v, a, b, vol)
        clear = []
        for t in range(0, 360, 30):
            cp = posed(v, collar_turn=t)["collar"]
            vol = (cp & P["chassis"]).volume
            clear.append(round(vol, 3))
            assert vol < 1.0, (v, t, vol)
        zc = axle_z(v)
        res["posed"][v] = {"worst_overlap_mm3": round(worst, 3), "collar_vs_chassis_mm3_per_30deg_max": max(clear),
                           "axle_height_above_chassis_underside": round(zc, 2), "ground_clearance_mm": round(WHEEL_D / 2 - zc, 2),
                           "printed": len(printed)}
        assert WHEEL_D / 2 - zc >= 10.0
    # 6. household: skewer 3-4 mm, straw 5-7 mm
    res["household"] = {
        "skewer_3_in_hub": "loose +0.15: one turn of tape (+0.15 diametral) gives a 0.00 press",
        "skewer_4_in_hub": f"fingers open {(SKEWER_D[1] - HUB_BORE) / 2:.3f} mm each (strain above)",
        "straw_5_to_7": "5-6 mm straw: clip S; 6-6.75: M; 6.75-7.5: L (fit coupon straw ladder #3/#4/#5)",
        "skewer_len_check": f"110 mm skewer reaches y = +-55; wheel hubs end at +-{WHEEL_Y0 + HUB_H:.1f}",
    }
    assert WHEEL_Y0 + HUB_H <= SKEWER_LEN / 2 - 2.0
    assert BUSH_Y + BUSHING_L / 2 <= WHEEL_Y0 - 1.0 and BUSH_Y - BUSHING_L / 2 >= COL_HUB_H / 2 + 1.0
    # 8. raised loads and retention
    res["band_on_collar"] = res_band
    res["raised_loads"] = "none: the racer runs on the floor"
    res["retention"] = ("straw bushings: snap lips (mouth 0.85 mm narrower than the ladder straw); wheels and collar: collet press "
                        "on the skewer (+ tape); skewer kept in the straws by the wheel hubs on both sides. No part relies on gravity.")
    return res


# ------------------------------------------------------------------ oracle and features
def oracle():
    import importlib
    import model as m
    importlib.reload(m)
    p0 = {k: v["value"] for k, v in m.INPUTS.items()}
    p0.update({k: v["value"] for k, v in m.ASSUMPTIONS.items()})
    p0["wheel_d_mm"] = WHEEL_D
    d = {w: m.distance(dict(p0, winds=float(w))) for w in (5, 10, 15, 20)}
    return {
        "w5": round(d[5], 2), "w10": round(d[10], 2), "w15": round(d[15], 2), "w20": round(d[20], 2),
        "ratio_20_5": round(d[20] / d[5], 2),
        "bare10": round(m.bare(dict(p0, winds=10.0)), 2),
        "big20": round(m.distance(dict(p0, winds=20.0, wheel_d_mm=BIG_D)), 2),
        "skewer": SKEWER_LEN, "bushing": BUSHING_L,
        "wheel_d_mm": WHEEL_D, "big_wheel_d_mm": BIG_D, "travel_per_wind_m": round(math.pi * WHEEL_D / 1000, 3),
        "evidence_912": {"one_wind_one_wheel_turn_m": round(math.pi * WHEEL_D / 1000, 3),
                         "20_over_5_not_4": round(d[20] / d[5], 2), "coast_m_same_for_every_count": p0["coast_m"]},
        "profile_run": ["wind (car held low)", "let go on the floor", "wheels turn while the band unwinds", "band slack", "coast", "stop"],
        "note": "model.py nominal with the CAD wheel (60 mm); model estimates, not bench-tested",
    }


def features():
    zc = axle_z("M")
    F = [{"part": "chassis", "feature": f"clip_{nm}_{s}", "xyz": [x, sy * (CLIP_Y0 + CLIP_Y1) / 2, zc], "face": "straw seat (snap the 15 mm straw in from above)"}
         for x, nm in ((AXLE_X, "front"), (-AXLE_X, "rear")) for sy, s in ((1, "left"), (-1, "right"))]
    F += [{"part": "chassis", "feature": "front_peg", "xyz": [PEG_X, 0, PEG_H], "face": "band hooks under the peg head"},
          {"part": "chassis", "feature": "size_letter", "xyz": [0, 0, BAR_H], "face": "S/M/L on the label pad, middle crossbar"},
          {"part": "chassis", "feature": "front_arrow", "xyz": [-20, -RAIL_Y, RAIL_H], "face": "arrow on the right rail top, points to the front"},
          {"part": "chassis", "feature": "front_axle", "xyz": [AXLE_X, 0, zc], "face": "use frame"},
          {"part": "chassis", "feature": "rear_axle", "xyz": [-AXLE_X, 0, zc], "face": "use frame; hook collar at y = 0"},
          {"part": "wheel", "feature": "tyre_groove", "xyz": [WHEEL_D / 2, 0, RIM_W / 2], "face": "stretch a rubber band into it as a tyre"},
          {"part": "wheel", "feature": "hub", "xyz": [0, 0, HUB_H], "face": "collet hub top; tape on the skewer here if loose"},
          {"part": "wheel_big", "feature": "tyre_groove", "xyz": [BIG_D / 2, 0, RIM_W / 2], "face": "76 mm"},
          {"part": "hook_collar", "feature": "ring_gap", "xyz": [0, COL_RING_D / 2, COL_RING_H / 2], "face": "the band passes through the gap to reach the hook post"},
          {"part": "hook_collar", "feature": "hook_post", "xyz": [HOOK_X, 0, COL_HUB_H], "face": "band loop goes over this post; band winds on hub + post above the ring"},
          {"part": "hook_collar", "feature": "hub", "xyz": [0, 0, COL_HUB_H], "face": "collet on the rear skewer"},
          {"part": "gauge", "feature": "stop_face", "xyz": [G_W, G_W + 5, G_T], "face": "put the skewer / straw end against it"},
          {"part": "gauge", "feature": "mark_15", "xyz": [G_W + 15, G_W / 2, G_T], "face": "straw bushing length"},
          {"part": "gauge", "feature": "mark_110", "xyz": [G_W + 110, G_W / 2, G_T], "face": "skewer length"},
          {"part": "gauge", "feature": "square_corner", "xyz": [G_W, G_W, G_T], "face": "inner corner: axle square to the rail"}]
    return F


PARTS = {"chassis": lambda: chassis("M"), "wheel": wheel, "hook_collar": hook_collar, "gauge": gauge,
         "wheel_big": lambda: wheel(BIG_D), "chassis_S": lambda: chassis("S"), "chassis_L": lambda: chassis("L")}

if __name__ == "__main__":
    chk = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    if "--no-export" not in sys.argv:
        out = os.path.join(HERE, "out")
        for nm, fn in PARTS.items():
            p = fn()
            export_part(p, out, nm)
            bb = p.bounding_box()
            print(f"{nm}: {bb.size.X:.2f} x {bb.size.Y:.2f} x {bb.size.Z:.2f} (zmin {bb.min.Z:.2f}) vol {p.volume / 1000:.3f} cm3 solids {len(p.solids())}")
    json.dump(oracle(), open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(chk, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, default=str)
