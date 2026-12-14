#!/usr/bin/env python3
"""LO-1 The Secret Wheel: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-392): no outside
geometry. The 8.0 mm pin / 8.20 location hole and the S/M/L pin ladder are the MC-1 standard (import mc_1).
Run:  .venv/bin/python experiments/LO-1/cad/lo_1.py

Frame (posed assembly): z up from the table, the outer disc lies on the table, letter A at +y (90 deg).
Letters run clockwise seen from above: letter i sits at angle 90 - i * STEP.
Star way = the inner disc turns COUNTER-clockwise seen from above (+STEP per click). Then the inner letter next to
outer P is S (key 3): "star way moves letters read on the inner ring forward" (contract depends_on).

Assembly: inner disc (letters up) over the boss of the outer disc, start dots together; push the pin (knob up)
through the boss until it clicks under the disc. The knob skirt bottoms on the boss top, never on the inner disc,
so pushing harder cannot clamp the wheel. Pull the knob straight up to undo it (finger pull).
"""
import json
import math
import os
import sys

from build123d import Align, Cone, Cylinder, Plane, Polygon, Pos, Rot, Sketch, extrude, mirror

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MC-1", "cad"))
import cadlib  # noqa: E402
from cadlib import export_part, stroke_text  # noqa: E402
import mc_1  # noqa: E402  (frozen pin standard)

# ---------------- glyphs missing from cadlib's stroke font (same skeleton method; to upstream) ----------------
_base_glyphs = cadlib._glyphs


def _lo1_glyphs():
    A = cadlib._arc
    g = _base_glyphs()
    g.update({
        "D": (0.6, [[(0, 0), (0, 1), (.4, 1)] + A(.4, .5, .6, .5, 90, -90) + [(0, 0)]]),
        "H": (0.6, [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .52), (1, .52)]]),
        "J": (0.55, [[(1, 1), (1, .32)] + A(.5, .32, .5, .32, 0, -180)]),
        "O": (0.65, [A(.5, .5, .5, .5, 0, 360)]),
        "Q": (0.65, [A(.5, .5, .5, .5, 0, 360), [(.6, .3), (1, 0)]]),
        "U": (0.6, [[(0, 1), (0, .38)] + A(.5, .38, .5, .38, 180, 360) + [(1, 1)]]),
        "V": (0.65, [[(0, 1), (.5, 0), (1, 1)]]),
        "X": (0.6, [[(0, 0), (1, 1)], [(0, 1), (1, 0)]]),
        "Z": (0.6, [[(0, 1), (1, 1), (0, 0), (1, 0)]]),
    })
    return g


cadlib._glyphs = _lo1_glyphs

# ---------------- parameters (mm) ----------------
N_LETTERS = 26
STEP = 360.0 / N_LETTERS          # one click = one letter
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# outer disc
OUTER_D, BASE_T = 120.0, 3.0
OUT_LET_R, OUT_LET_H = 52.0, 7.0  # outer letters: centre radius, cap height (7 mm tall, spec)
RAISE = 1.0                       # raised letters, dots, star, ring (>= 0.6, marks rule)
LETTER_STROKE = 1.3               # stroke of raised and cut letters: >= 1.2 wall rule (non-load-bearing)
OUT_DOT_R, DOT_D = 57.5, 3.0      # outer start dot, outside the letter A
# central boss = the detent hub (26 notches) and the bearing of the inner disc
BOSS_D = 28.0
NOTCH_R = 1.0                     # notch radius, centre on the boss surface; one notch per letter
# inner disc
INNER_D, INNER_T = 92.0, 3.0
IN_LET_R, IN_LET_H = 39.0, 6.0
IN_DOT_R = 44.2                   # inner start dot, outside the inner letter A, in line with the outer dot
AXIAL_PLAY = 0.4                  # free: inner disc top to knob skirt (the knob bears on the boss, not the disc)
BOSS_H = INNER_T + AXIAL_PLAY     # boss above the base top
DISC_FREE = 0.45                  # free / rotating: inner bore 28.45 on boss 28.0
DISC_FREE_S = 0.60                # variant S ("easy"): one 0.15 step looser
# spring arms (2, opposite) cut in the inner disc round its bore; a bump on each clicks into the notches
ARM_W = 1.6                       # radial arm width (load-bearing wall rule >= 1.6)
SLOT_W = 1.2                      # slot that frees the arm (>= 1 nozzle line + margin)
ARM_ANG = 60.0                    # arm span (deg): root to free end
BUMP_FROM_END = 8.0               # bump centre this many deg from the free end
BUMP_R = 0.7                      # bump radius
BUMP_P = {"M": 0.75, "S": 0.60, "L": 0.90}   # bump protrusion into the bore (detent depth); S = softer click, 0.15 less; L = firmer click, 0.15 more (same bore as M)
BUMP_LETTERS = (6, 19)            # bumps sit on letter positions 6 and 19 (180 deg apart: both click together)
# finger hole and direction marks
FINGER_D, FINGER_R, FINGER_ANG = 14.0, 26.0, 270.0
MARK_R, MARK_SIZE, MARK_OFF = 26.0, 9.0, 34.0     # star (star way side) and ring, 9 mm across
VAR_MARK_H, VAR_MARK_DEPTH = 4.5, 0.6             # variant letter cut in the inner disc top (and knob top)
# pin (MC-1 standard section: 8.0 pin, 8.20 location hole, S / M / L 0.15 apart)
PIN_D = mc_1.PIN_D                # {"S": 7.85, "M": 8.0, "L": 8.15}
PIN_LOC = mc_1.BOARD_LOC          # location: hole = 8.0 + 0.20 = 8.20
HOLE_D = mc_1.PIN_NOM + PIN_LOC
HOLE_L = BOSS_H                   # the pin hole runs through the boss only (the recess is under it)
REC_TOP_R = 5.4                   # recess under the boss: 45 deg cone, radius 5.4 at its ceiling (z = BASE_T)
DETENT_INTERF = 0.25              # radial snap interference over the 8.20 hole radius (lower than MC-1: upright tines)
PIN_SPLIT = 2.0                   # split width; each tine can close 1.0 before the halves touch
KNOB_D, KNOB_T, CUP_D, CUP_DEPTH = 36.0, 3.0, 12.0, 7.0   # knob plate 3, skirt 7 (the tines start at the cup floor)
SNAP_GAP = 0.1                    # free: hole exit to the retention cone (axial play of the pin)
RET_L, FLAT_L, LEAD_L, TIP_R_OFF = 0.5, 0.5, 1.0, 0.5   # retention cone, flat, lead-in cone, tip radius = r - 0.5
SPLIT_SINK = 0.5                  # the split starts 0.5 mm into the knob plate (tine root below the cup floor)
PIN_FLATX = 2.6                   # bulge kept only at the flexing sides (|x| <= 2.6 cut away)
CHAMFER = 0.4                     # first-layer / entry chamfer
INTER = 0.15                      # inter-machine variation (coupon step)
CLEAR_MIN = 0.05                  # minimum running clearance at the worst tolerance


def letter_angle(i):
    return 90.0 - i * STEP


def poly_solid(geom, h, z0=0.0):
    """shapely (Multi)Polygon -> build123d solid, extruded h from z0"""
    from shapely.geometry.polygon import orient
    polys = list(geom.geoms) if hasattr(geom, "geoms") else [geom]
    sk = None
    for p in polys:
        p = orient(p, 1.0)
        f = Polygon(*list(p.exterior.coords)[:-1], align=None)
        for hole in p.interiors:
            f = f - Polygon(*list(hole.coords)[:-1], align=None)
        sk = f if sk is None else sk + f
    return Pos(0, 0, z0) * extrude(Sketch() + sk, amount=h)


def ring_of_letters(r, h, z0, start=0):
    s = None
    for i, c in enumerate(ALPHA):
        g = extrude(stroke_text(c, height=h, stroke=LETTER_STROKE), amount=RAISE)
        g = Pos(0, 0, z0) * Rot(0, 0, letter_angle(i)) * Pos(r, 0, 0) * Rot(0, 0, -90) * g
        s = g if s is None else s + g
    return s


def dot(r, ang, z0):
    a = math.radians(ang)
    return Pos(r * math.cos(a), r * math.sin(a), z0) * Cylinder(DOT_D / 2, RAISE, align=(Align.CENTER, Align.CENTER, Align.MIN))


# ---------------- 2D outlines (shapely) ----------------
def boss_outline():
    from shapely.geometry import Point
    g = Point(0, 0).buffer(BOSS_D / 2, quad_segs=64)
    for i in range(N_LETTERS):
        a = math.radians(letter_angle(i))
        g = g.difference(Point(BOSS_D / 2 * math.cos(a), BOSS_D / 2 * math.sin(a)).buffer(NOTCH_R, quad_segs=16))
    return g


def _sector(r0, r1, a0, a1, n=48):
    from shapely.geometry import Polygon as SP
    pts = [(r1 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), r1 * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
    pts += [(r0 * math.cos(math.radians(a1 - (a1 - a0) * k / n)), r0 * math.sin(math.radians(a1 - (a1 - a0) * k / n))) for k in range(n + 1)]
    return SP(pts)


def arm_layout(var="M"):
    """per arm: (bump angle, free-end angle, root angle). Free end on the clockwise side of the bump."""
    out = []
    for li in BUMP_LETTERS:
        ab = letter_angle(li)
        out.append((ab, ab - BUMP_FROM_END, ab - BUMP_FROM_END + ARM_ANG))
    return out


def bore_r(var="M"):
    return (BOSS_D + (DISC_FREE_S if var == "S" else DISC_FREE)) / 2


def inner_outline(var="M"):
    from shapely.geometry import Point, LineString
    rb = bore_r(var)
    g = Point(0, 0).buffer(INNER_D / 2, quad_segs=128).difference(Point(0, 0).buffer(rb, quad_segs=96))
    for ab, a_free, a_root in arm_layout(var):
        g = g.difference(_sector(rb + ARM_W, rb + ARM_W + SLOT_W, a_free, a_root))
        # radial cut at the free end, from the bore to the slot: frees the arm tip
        a = math.radians(a_free + math.degrees(SLOT_W / 2 / (rb + 1)))
        ln = LineString([((rb - 0.5) * math.cos(a), (rb - 0.5) * math.sin(a)),
                         ((rb + ARM_W + SLOT_W) * math.cos(a), (rb + ARM_W + SLOT_W) * math.sin(a))])
        g = g.difference(ln.buffer(SLOT_W / 2, cap_style=2))
        # bump
        rc = rb - BUMP_P[var] + BUMP_R
        g = g.union(Point(rc * math.cos(math.radians(ab)), rc * math.sin(math.radians(ab))).buffer(BUMP_R, quad_segs=16))
    fa = math.radians(FINGER_ANG)
    g = g.difference(Point(FINGER_R * math.cos(fa), FINGER_R * math.sin(fa)).buffer(FINGER_D / 2, quad_segs=48))
    return g


def star_geom(ang):
    from shapely.geometry import Polygon as SP
    from shapely import affinity
    R, r = MARK_SIZE / 2, MARK_SIZE / 2 * 0.42
    pts = [((R if k % 2 == 0 else r) * math.cos(math.radians(90 + 36 * k)), (R if k % 2 == 0 else r) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]
    a = math.radians(ang)
    return affinity.translate(SP(pts), MARK_R * math.cos(a), MARK_R * math.sin(a))


def ring_geom(ang):
    from shapely.geometry import Point
    a = math.radians(ang)
    c = Point(MARK_R * math.cos(a), MARK_R * math.sin(a))
    return c.buffer(MARK_SIZE / 2, quad_segs=32).difference(c.buffer(MARK_SIZE / 2 - 1.6, quad_segs=32))


STAR_ANG = FINGER_ANG + MARK_OFF   # counter-clockwise side of the finger hole = star way
RING_ANG = FINGER_ANG - MARK_OFF


# ---------------- parts (print orientation) ----------------
def outer_disc():
    from shapely.geometry import Point
    base = poly_solid(Point(0, 0).buffer(OUTER_D / 2, quad_segs=180), BASE_T)
    boss = poly_solid(boss_outline(), BOSS_H, BASE_T)
    p = base + boss
    p += ring_of_letters(OUT_LET_R, OUT_LET_H, BASE_T)
    p += dot(OUT_DOT_R, 90.0, BASE_T)
    top = BASE_T + BOSS_H
    # pin hole (location 8.20) through the whole boss; recess under it (45 deg cone) for the snap
    p -= Cylinder(HOLE_D / 2, 40, align=(Align.CENTER, Align.CENTER, Align.CENTER))
    p -= Cone(REC_TOP_R + BASE_T, REC_TOP_R, BASE_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # entry chamfer at the top of the hole
    p -= Pos(0, 0, top - CHAMFER) * Cone(HOLE_D / 2, HOLE_D / 2 + CHAMFER + 0.01, CHAMFER + 0.01, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # first-layer chamfer on the rim (bed face)
    p -= Cylinder(OUTER_D / 2 + 5, CHAMFER, align=(Align.CENTER, Align.CENTER, Align.MIN)) - \
        Cone(OUTER_D / 2 - CHAMFER, OUTER_D / 2, CHAMFER, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return p


def inner_disc(var="M"):
    disc = poly_solid(inner_outline(var), INNER_T)
    # first-layer chamfer on the bore (the edge that goes over the boss first)
    rb = bore_r(var)
    # 45 deg cone crossing the bore at z = CHAMFER; it runs on 0.2 mm inside the bore (no tangent edge, which left the mesh open)
    disc -= Cone(rb + CHAMFER, rb - 0.2, CHAMFER + 0.2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    fa = math.radians(FINGER_ANG)
    disc -= Pos(FINGER_R * math.cos(fa), FINGER_R * math.sin(fa), 0) * Cone(FINGER_D / 2 + CHAMFER, FINGER_D / 2, CHAMFER,
                                                                            align=(Align.CENTER, Align.CENTER, Align.MIN))
    disc += ring_of_letters(IN_LET_R, IN_LET_H, INNER_T)
    disc += dot(IN_DOT_R, 90.0, INNER_T)
    disc += poly_solid(star_geom(STAR_ANG), RAISE, INNER_T)
    disc += poly_solid(ring_geom(RING_ANG), RAISE, INNER_T)
    # variant letter cut into the top, between the hub and the letters at 90 deg
    t = extrude(stroke_text(var, height=VAR_MARK_H, stroke=LETTER_STROKE), amount=VAR_MARK_DEPTH + 0.01)
    disc -= Pos(0, 26.0, INNER_T - VAR_MARK_DEPTH) * t
    return disc


def pin(size="M"):
    """printed knob-top down. z = 0 is the knob top (on the bed)."""
    r = PIN_D[size] / 2
    rb = mc_1.PIN_NOM / 2 + PIN_LOC / 2 + DETENT_INTERF      # bulge radius: hole radius + interference (all sizes)
    rb += (PIN_D[size] - mc_1.PIN_NOM) / 2                   # the S / L pins move the bulge with the shaft
    knob_h = KNOB_T + CUP_DEPTH
    knob = Cylinder(KNOB_D / 2, knob_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    knob -= Pos(0, 0, KNOB_T) * Cylinder(CUP_D / 2, CUP_DEPTH + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    knob -= Cylinder(KNOB_D / 2 + 5, CHAMFER, align=(Align.CENTER, Align.CENTER, Align.MIN)) - \
        Cone(KNOB_D / 2 - CHAMFER, KNOB_D / 2, CHAMFER, align=(Align.CENTER, Align.CENTER, Align.MIN))
    z_exit = knob_h + HOLE_L                                 # where the shaft leaves the hole (posed: the recess ceiling)
    z_ret = z_exit + SNAP_GAP
    shaft = Pos(0, 0, KNOB_T) * Cylinder(r, z_ret - KNOB_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    bulge = Pos(0, 0, z_ret) * Cone(r, rb, RET_L, align=(Align.CENTER, Align.CENTER, Align.MIN))
    bulge += Pos(0, 0, z_ret + RET_L) * Cylinder(rb, FLAT_L, align=(Align.CENTER, Align.CENTER, Align.MIN))
    bulge += Pos(0, 0, z_ret + RET_L + FLAT_L) * Cone(rb, r - TIP_R_OFF, LEAD_L, align=(Align.CENTER, Align.CENTER, Align.MIN))
    from build123d import Box
    # keep the bulge only where the tines flex (+-y); r stays everywhere
    clip = Box(2 * PIN_FLATX, 40, 40, align=(Align.CENTER, Align.CENTER, Align.MIN))
    core = Cylinder(r, 40, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p = knob + shaft + (bulge & core) + (bulge - clip)
    # split from 0.5 mm below the cup floor (no coplanar faces) to the tip, only through the shaft
    p -= Pos(0, 0, KNOB_T - SPLIT_SINK) * Box(2 * r + 2, PIN_SPLIT, 40, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # size letter cut in the knob top (the bed face), mirrored so it reads right with the knob up
    t = extrude(stroke_text(size, height=6.0, stroke=LETTER_STROKE), amount=VAR_MARK_DEPTH + 0.01)
    t = mirror(t, Plane.XZ)
    p -= Pos(0, 9.0, -0.01) * t
    return p, dict(z_exit=z_exit, z_ret=z_ret, rb=rb, r=r, knob_h=knob_h, tip=z_ret + RET_L + FLAT_L + LEAD_L)


# ---------------- posing ----------------
def posed(rot_clicks=0, var="M", size="M"):
    pn, d = pin(size)
    top = BASE_T + BOSS_H
    return {"outer": outer_disc(),
            "inner": Pos(0, 0, BASE_T) * Rot(0, 0, rot_clicks * STEP) * inner_disc(var),
            "pin": Pos(0, 0, top + d["knob_h"]) * Rot(180, 0, 0) * pn}, d


# ---------------- the cipher, read off the model ----------------
def letter_at(outer_letter, clicks):
    """inner letter next to an outer letter after `clicks` star way (negative = ring way), from the disc angles."""
    i = ALPHA.index(outer_letter)
    th = letter_angle(i)
    for j in range(N_LETTERS):
        if abs(((letter_angle(j) + clicks * STEP) - th + 180) % 360 - 180) < 1e-6:
            return ALPHA[j]
    raise AssertionError


def read_word(text, clicks):
    return "".join(letter_at(c, clicks) if c in ALPHA else c for c in text)


def count_clicks():
    """turn the inner disc a full turn in 0.1 deg steps; a click = both bumps drop into notches"""
    from shapely.geometry import Point
    boss = boss_outline()
    rb = bore_r("M")
    n, prev = 0, True
    for k in range(1, 3601):
        ang = k * 0.1
        inside = True
        for ab, _, _ in arm_layout():
            rc = rb - BUMP_P["M"] + BUMP_R
            a = math.radians(ab + ang)
            bump = Point(rc * math.cos(a), rc * math.sin(a)).buffer(BUMP_R, quad_segs=16)
            if bump.intersection(boss).area > 1e-6:
                inside = False
        if inside and not prev:
            n += 1
        prev = inside
    return n


def assembly_checks():
    from shapely.geometry import Point
    res = {}
    rb = bore_r("M")
    # 1. mating pairs at nominal and +-0.15 (diametral)
    fits = {
        "inner bore on boss (free)": (2 * rb, BOSS_D),
        "inner S bore on boss (free)": (2 * bore_r("S"), BOSS_D),
        "pin M in hole (location)": (HOLE_D, PIN_D["M"]),
        "pin S in hole": (HOLE_D, PIN_D["S"]),
    }
    for k, (hole, shaft) in fits.items():
        for dv in (0, -INTER, INTER):
            c = hole + dv - shaft
            assert c >= 0.0 - 1e-9 or k.startswith("pin L"), (k, dv, c)
        res[k] = round(hole - shaft, 2)
    # pin L in an under-size hole is a press: allowed, it is the variant for a LOOSE hole
    res["pin L in hole"] = round(HOLE_D - PIN_D["L"], 2)
    # bump inside a notch with clearance (nominal and with the bore 0.15 smaller)
    for var in ("M", "S", "L"):
        for dv in (0.0, -INTER / 2):
            rbb = bore_r(var) + dv
            rc = rbb - BUMP_P[var] + BUMP_R
            a = math.radians(letter_angle(BUMP_LETTERS[0]))
            bump = Point(rc * math.cos(a), rc * math.sin(a)).buffer(BUMP_R, quad_segs=32)
            fat = boss_outline().buffer(INTER / 2)          # boss printed 0.15 fat
            assert bump.intersection(fat).area < 1e-3, (var, dv)
            assert BOSS_D / 2 - (rc - BUMP_R) >= 0.3 - 1e-6, "bump must reach >= 0.3 into the notch"
    # 2. holes open on the exported solids
    o = outer_disc()
    top = BASE_T + BOSS_H
    for z in (0.5, BASE_T + 0.5, top - 0.5):
        assert not o.is_inside((0, 0, z)), z
    assert o.is_inside((BOSS_D / 2 - 1.5, 0, top - 0.5))
    ii = inner_disc("M")
    assert not ii.is_inside((0, 0, 1.5)) and not ii.is_inside((FINGER_R * math.cos(math.radians(FINGER_ANG)), FINGER_R * math.sin(math.radians(FINGER_ANG)), 1.5))
    for ab, a_free, a_root in arm_layout():
        am = math.radians((a_free + a_root) / 2)
        rs = rb + ARM_W + SLOT_W / 2
        assert not ii.is_inside((rs * math.cos(am), rs * math.sin(am), 1.5)), "slot closed"
        ra = rb + ARM_W / 2
        assert ii.is_inside((ra * math.cos(am), ra * math.sin(am), 1.5)), "arm missing"
    res["holes_open"] = True
    # 3. posed assembly, several states: no intersections
    worst = 0.0
    for clicks in (0, 3, -3, 6, 13):
        P, d = posed(clicks)
        for a, b in (("outer", "inner"), ("outer", "pin"), ("inner", "pin")):
            v = (P[a] & P[b]).volume
            worst = max(worst, v)
            assert v < 1.0, (clicks, a, b, v)
    res["posed_max_overlap_mm3"] = round(worst, 3)
    # pin geometry in the pose: tip above the table, bulge below the hole exit, knob over the bore (retention)
    pn, d = pin("M")
    zpose = lambda zp: top + d["knob_h"] - zp
    assert zpose(d["tip"]) >= 0.5, zpose(d["tip"])
    assert abs(zpose(d["z_exit"]) - BASE_T) < 1e-6
    assert zpose(d["z_ret"]) < BASE_T
    rec_r_at = lambda z: REC_TOP_R + (BASE_T - z)
    assert d["rb"] + 0.3 <= rec_r_at(zpose(d["z_ret"])), "bulge touches the recess"
    assert KNOB_D / 2 >= rb + ARM_W + SLOT_W + 0.9, "knob must cover solid hub beyond the arm slots: disc not retained"
    assert d["rb"] > HOLE_D / 2 + 0.1, "no snap retention"
    res["pin_tip_above_table_mm"] = round(zpose(d["tip"]), 2)
    res["inner_retained_by_knob_overlap_mm"] = round(KNOB_D / 2 - rb, 2)
    # 4. strains (eps = 1.5 t y / L^2)
    t_tine = mc_1.PIN_NOM / 2 - PIN_SPLIT / 2
    L_tine = HOLE_L + CUP_DEPTH + SNAP_GAP + RET_L
    y_worst = max((HOLE_D / 2 + DETENT_INTERF + (PIN_D[s] - mc_1.PIN_NOM) / 2) - (HOLE_D - INTER) / 2 for s in PIN_D)
    eps_pin = 1.5 * t_tine * y_worst / L_tine ** 2
    assert eps_pin <= 0.015, eps_pin    # upright pin: tines bend across layers
    assert y_worst < PIN_SPLIT / 2
    L_arm = math.radians(ARM_ANG - BUMP_FROM_END) * (rb + ARM_W / 2)
    y_arm = BUMP_P["M"] + INTER / 2      # bump rides over the land; boss 0.15 fat
    eps_arm = 1.5 * ARM_W * y_arm / L_arm ** 2
    assert eps_arm <= 0.015, eps_arm     # in-plane bending: along layers (3 %), held to 1.5 % anyway
    eps_arm_L = 1.5 * ARM_W * (BUMP_P["L"] + INTER / 2) / L_arm ** 2
    assert eps_arm_L <= 0.015, eps_arm_L  # variant L (firmer click) re-asserted
    res["strain_spring_arm_L_pct"] = round(eps_arm_L * 100, 2)
    res["inner L bore on boss (free)"] = round(2 * bore_r("L") - BOSS_D, 2)
    res["strain_pin_tine_pct"] = round(eps_pin * 100, 2)
    res["strain_spring_arm_pct"] = round(eps_arm * 100, 2)
    # 5. the mechanism: clicks per turn, the cipher direction, every coded word in the booklet
    n = count_clicks()
    assert n == 26, n
    res["clicks"] = n
    assert letter_at("P", 3) == "S", "star way must move P to S"
    assert read_word("PIA", 3) == "SLD"
    assert read_word("SLD", -3) == "PIA" and read_word("SLD", 3) == "VOG"
    assert read_word("WHD DW IRXU", -3) == "TEA AT FOUR"
    assert read_word("GWNSL F UJSHNQ", -5) == "BRING A PENCIL"
    for k in (4, 6):
        assert read_word("GWNSL F UJSHNQ", -k) != "BRING A PENCIL"
    # star mark on the counter-clockwise side of the finger hole: pushing towards the star turns the disc +STEP
    assert (STAR_ANG - FINGER_ANG) % 360 < 180
    res["cipher"] = "star way = counter-clockwise from above; P->S with 3 clicks"
    # 7. mass sanity is in cad_check (check_mesh); 8. no raised load; the loose part (pin) has a snap
    return res


A1MINI_FITS = []   # native fit: every part <= 120 mm


if __name__ == "__main__":
    res = assembly_checks() if not os.environ.get("LO1_SKIP_CHECKS") else json.load(open(os.path.join(HERE, "checks.json")))
    print("assembly checks:", json.dumps(res))
    out = os.path.join(HERE, "out")
    only = os.environ.get("LO1_ONLY")
    parts = {} if only else {"outer_disc": outer_disc(), "inner_disc": inner_disc("M"), "inner_disc_S": inner_disc("S"), "inner_disc_L": inner_disc("L")}
    for s in PIN_D:
        parts["pin" if s == "M" else f"pin_{s}"] = pin(s)[0]
    for nm, p in parts.items():
        p = p.clean()          # the 3MF mesher rejects the uncleaned letter unions
        import trimesh
        for tol, ang in ((0.01, 0.2), (0.02, 0.3), (0.005, 0.1), (0.03, 0.4), (0.008, 0.15), (0.015, 0.25), (0.04, 0.5)):
            try:               # "3mf mesh is invalid" / open STL at some deflections on the letter unions
                export_part(p, out, nm, tol=tol, ang=ang)
            except RuntimeError as e:
                print(nm, tol, ang, e)
                continue
            if trimesh.load(os.path.join(out, nm + ".stl"), force="mesh").is_watertight:
                break
            print(nm, tol, ang, "STL not watertight")
        else:
            raise RuntimeError(f"{nm}: no valid 3MF mesh")
        bb = p.bounding_box()
        print(f"{nm:14s} {bb.size.X:6.1f} x {bb.size.Y:6.1f} x {bb.size.Z:6.1f}  vol {p.volume/1000:.1f} cm3")
    json.dump(res, open(os.path.join(HERE, "checks.json"), "w"), indent=1)


# ---------------- machine-readable outputs (parts.json, oracle.json, features.json, notes_rows.json) ----------------
def write_outputs():
    cm = json.load(open(os.path.join(HERE, "check_mesh.json")))
    P = {os.path.basename(p["file"])[:-4]: p for p in cm["parts"]}
    for nm, p in P.items():   # 2.7 mass sanity: estimate >= 0.25 x solid volume x 1.24 g/cm3
        import trimesh
        v = trimesh.load(os.path.join(ROOT, p["file"]), force="mesh").volume / 1000
        assert p["est_grams"] >= 0.25 * v * 1.24, nm
    assert cm["summary"]["total_grams"] <= 72 * 0.9, "light tier needs 10 % headroom under 72 g"
    settings = {"layer_mm": 0.2, "wall_loops": 2, "top_shell_layers": 5, "bottom_shell_layers": 3,
                "sparse_infill_pct": 15, "brim": False, "supports": False}
    bb = lambda k: [round(x, 1) for x in P[k]["bbox_mm"]]
    parts = [
        {"id": "outer_disc", "name": "outer disc", "qty": 1, "bbox_mm": bb("outer_disc"), "min_wall_mm": 1.3,
         "role": "frame: base Ø120 × 3 with A-Z raised round the edge, the central hub (Ø28, 26 notches) and the pin hole",
         "load_path": True, "small": False,
         "marks": ["A-Z raised 1 mm, 7 mm tall, round the edge", "start dot Ø3 raised 1 mm outside the A",
                   "26 notches round the hub (one per letter)"],
         "print_face": "flat underside on the bed, letters up; no supports", "settings": settings},
        {"id": "inner_disc", "name": "inner disc", "qty": 1, "bbox_mm": bb("inner_disc"), "min_wall_mm": 1.3,
         "role": "moving: turns on the hub; A-Z raised facing the outer letters; 2 spring arms with a bump each click into the hub notches",
         "load_path": True, "small": False,
         "marks": ["A-Z raised 1 mm, 6 mm tall, round the edge", "start dot Ø3 raised 1 mm outside the A",
                   "finger hole Ø14", "raised star (9 mm) on the star-way side of the finger hole",
                   "raised ring (9 mm) on the ring-way side of the finger hole", "variant letter M cut 0.6 mm"],
         "print_face": "flat underside on the bed, letters up; no supports", "settings": settings},
        {"id": "pin", "name": "pin", "qty": 1, "bbox_mm": bb("pin"), "min_wall_mm": 1.6,
         "role": "pin: knob Ø36 holds the inner disc on the hub; split shaft Ø8 snaps under the outer disc (one ridge)",
         "load_path": True, "small": False,
         "marks": ["size letter M cut 0.6 mm in the knob top"],
         "print_face": "knob top on the bed, shaft up; no supports", "settings": settings},
    ]
    json.dump(parts, open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    oracle = {
        "clicks": count_clicks(), "clicks_p10": count_clicks(), "key_pia": 3, "key2": 5,
        "words": {"PIA_star3": read_word("PIA", 3), "SLD_ring3": read_word("SLD", -3), "SLD_star3": read_word("SLD", 3),
                  "note_ring3": read_word("WHD DW IRXU", -3), "note2_ring5": read_word("GWNSL F UJSHNQ", -5),
                  "note2_ring4": read_word("GWNSL F UJSHNQ", -4), "note2_ring6": read_word("GWNSL F UJSHNQ", -6),
                  "SLD_star3_total_shift_from_PIA": 6},
        "direction": {"star_way": "inner disc turns counter-clockwise seen from above (push the finger hole towards the star)",
                      "ring_way": "clockwise seen from above (push towards the ring)",
                      "read_rule": "find the letter on the OUTER ring, read the inner letter next to it",
                      "star_way_moves": "P on the outer ring shows S on the inner ring after 3 clicks star way"},
        "profile_star_again": ["start dots together", "3 clicks star way", "SLD becomes VOG"],
        "profile_ring_way": ["start dots together", "3 clicks ring way", "SLD becomes PIA"],
        "evidence": {"pia_to_sld_shift": 3, "sld_star_again_shift_total": 6, "sld_ring_back_shift_total": 0, "keys_possible": 25},
        "eye": "reading straight down from above the wheel (any height): letters lie flat, inner and outer letters side by side; no sight line involved",
        "note": "computed from the model (lo_1.letter_at, count_clicks), not bench-tested",
    }
    json.dump(oracle, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    top = BASE_T + BOSS_H
    pol = lambda r, a, z: [round(r * math.cos(math.radians(a)), 2), round(r * math.sin(math.radians(a)), 2), round(z, 2)]
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0],
          "face": "posed frame: z up from the table, outer disc on the table, A at +y; letters clockwise seen from above; star way = counter-clockwise"}]
    for i, c in enumerate(ALPHA):
        F.append({"part": "outer_disc", "feature": f"letter_{c}", "xyz": pol(OUT_LET_R, letter_angle(i), BASE_T + RAISE), "face": "top"})
        F.append({"part": "inner_disc", "feature": f"letter_{c}", "xyz": pol(IN_LET_R, letter_angle(i), BASE_T + INNER_T + RAISE), "face": "top (rest position)"})
    F += [{"part": "outer_disc", "feature": "start_dot", "xyz": pol(OUT_DOT_R, 90, BASE_T + RAISE), "face": "top"},
          {"part": "inner_disc", "feature": "start_dot", "xyz": pol(IN_DOT_R, 90, BASE_T + INNER_T + RAISE), "face": "top"},
          {"part": "inner_disc", "feature": "finger_hole", "xyz": pol(FINGER_R, FINGER_ANG, BASE_T + INNER_T), "face": "top, Ø14 through"},
          {"part": "inner_disc", "feature": "star_mark", "xyz": pol(MARK_R, STAR_ANG, BASE_T + INNER_T + RAISE), "face": "top, raised star, counter-clockwise side of the finger hole"},
          {"part": "inner_disc", "feature": "ring_mark", "xyz": pol(MARK_R, RING_ANG, BASE_T + INNER_T + RAISE), "face": "top, raised ring, clockwise side of the finger hole"},
          {"part": "inner_disc", "feature": "variant_letter", "xyz": [0, 26.0, BASE_T + INNER_T], "face": "top, cut"},
          {"part": "outer_disc", "feature": "hub_notches", "xyz": [0, BOSS_D / 2, top], "face": "side of the hub, 26 notches"},
          {"part": "outer_disc", "feature": "pin_hole", "xyz": [0, 0, top], "face": "top of the hub, Ø8.2"},
          {"part": "pin", "feature": "knob", "xyz": [0, 0, top + KNOB_T + CUP_DEPTH], "face": "knob top, Ø36 (posed)"},
          {"part": "pin", "feature": "snap_ridge", "xyz": [0, 0, BASE_T - SNAP_GAP - RET_L], "face": "under the outer disc, in the recess (posed)"}]
    for li in BUMP_LETTERS:
        F.append({"part": "inner_disc", "feature": f"spring_arm_bump_{ALPHA[li]}", "xyz": pol(BOSS_D / 2, letter_angle(li), BASE_T + INNER_T / 2), "face": "bore, clicks into a hub notch"})
    json.dump(F, open(os.path.join(HERE, "features.json"), "w"), indent=1, ensure_ascii=False)
    rows = {"outer_disc": ["outer disc: A-Z, start dot, hub with 26 notches", "1", "flat, letters up"],
            "inner_disc": ["inner disc M: A-Z, start dot, 2 spring arms, finger hole, star and ring", "1", "flat, letters up"],
            "pin": ["pin M: knob Ø36, split snap shaft Ø8.0", "1", "knob top on the bed"],
            "inner_disc_S": ["inner disc S (bore 28.60, bump 0.60: only if the wheel turns too stiffly)", "0", "flat, letters up"],
            "inner_disc_L": ["inner disc L (bore 28.45, bump 0.90: only if the wheel slips past its clicks)", "0", "flat, letters up"],
            "pin_S": ["pin S (shaft 7.85: only if the pin will not go in)", "0", "knob top on the bed"],
            "pin_L": ["pin L (shaft 8.15: only if the pin falls out)", "0", "knob top on the bed"]}
    json.dump(rows, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1, ensure_ascii=False)
    return oracle
