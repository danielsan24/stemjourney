#!/usr/bin/env python3
"""MA-2 Spinning Patterns: parametric parts (build123d). A 72-tooth ring (internal gear) taped to paper, and two
drawing wheels (24 and 18 teeth) that roll inside it with a marker in a pen hole. The 9-12 band also rolls MC-1's
gear 30 and gear 45 inside the ring (reused, not printed here), the marker in their 6.3 mm crank hole.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-387): no outside geometry.
The gear standard is MC-1's (experiments/MC-1/cad/mc_1.py: module 2, 20 deg, TIP_RELIEF, BACKLASH, GEAR_T, PEN_HOLE,
CRANK_HOLE), imported, never redefined. The wheels' outline is the same call as mc_1.gear(); the ring's tooth spaces
are the involutes of the same base circle (the internal-gear counterpart of that call).
Run:  .venv/bin/python experiments/MA-2/cad/ma_2.py
Writes out/*.stl, *.3mf, preview/*.png, and parts.json, oracle.json, features.json beside this file.
"""
import json
import math
import os
import sys

from build123d import (Align, Circle, Cylinder, Polygon, Pos, Rectangle, RectangleRounded, Rot, Vector, extrude, loft)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MC-1", "cad"))
import mc_1  # noqa: E402  (the gear standard; read-only)
from cadlib import export_part, involute_gear_points, stroke_text, stroke_geom  # noqa: E402

# ---------------- the gear standard, from MC-1 (never redefined here) ----------------
MODULE, BACKLASH, BACKLASH_EASY = mc_1.MODULE, mc_1.BACKLASH, mc_1.BACKLASH_EASY
TIP_RELIEF, GEAR_T = mc_1.TIP_RELIEF, mc_1.GEAR_T
PEN_HOLE, CRANK_HOLE = mc_1.PEN_HOLE, mc_1.CRANK_HOLE   # 4.5 pen hole (new wheels), 6.3 crank hole (MC-1 gears)
RA, RF = mc_1.RA, mc_1.RF                               # tip and root radius of an external gear
PRESSURE_DEG = 20.0                                     # cadlib.involute_gear_points default, as in mc_1.gear()
MC1_OUT = os.path.join(ROOT, "experiments", "MC-1", "cad", "out")
REUSED = {"gear30": "gear 30", "gear45": "gear 45"}     # MC-1 meshes, not printed here

# ---------------- MA-2 parameters (mm) ----------------
Z_RING = 72              # ring teeth (internal gear)
Z_W24, Z_W18 = 24, 18    # the two new wheels (their names carry the count)
# ring (internal gear): tooth tips at pitch r - MODULE + TIP_RELIEF, roots at pitch r + 1.25 MODULE (= MC-1 depths)
RING_WALL = 4.5          # solid wall outside the tooth roots (load-bearing: >= 1.6; spec: wall to r >= 78)
RING_SPACE0_DEG = 90.0   # tooth space 0 is centred on +Y: the start triangle points at it ("triangle at the top")
TAB_T = 2.0              # tape tabs: flat, 2 mm thick, at the four diagonals, on the bed face
TAB_W = 20.0             # tab width (a strip of household tape is 18-25 mm wide)
TAB_R_OUT = 98.0         # tab reach from the ring centre (round end of radius TAB_W / 2)
BOSS_HW, BOSS_R = 18.0, 86.0   # boss on the wall at the start triangle: half-width and reach (holds triangle and "72")
BOSS_CORNER = 4.0        # rounded corners of the boss
MARK_GAP_RING = 1.6      # solid wall between the tooth roots and the triangle tip (load-bearing rule >= 1.6)
MARK_LEN, MARK_BASE = mc_1.MARK_LEN, mc_1.MARK_BASE    # start triangle 6 x 6 (MC-1 size), cut through
RING_LABEL_DX = 11.0     # "72" beside the triangle (to its right, reading with the triangle at the top)
# first-layer chamfer against elephant's foot (stage-2A rule): bed-face edge of every tooth flank and every bore
FIRST_LAYER_CHAMFER = 0.4
# wheels: pen holes PEN_HOLE (4.5) through a thinned floor, so a thin marker reaches the paper
PEN_FLOOR = 3.0          # floor under the pen holes (counterbored from the top): the marker seats 3 mm above the paper
PEN_RECESS_D = 7.6       # counterbore round each pen hole, from the top down to PEN_FLOOR (room for the marker's cone)
W24_OUTER_R, W24_INNER_R = 14.0, 7.0     # pen-hole radii from the wheel centre (spec section 8 plan, kept)
W18_OUTER_R, W18_INNER_R = 10.0, 4.5
OUTER_HOLE_DEG, INNER_HOLE_DEG = 270.0, 90.0   # outer hole on -Y, inner on +Y (they would overlap on one radius)
WHEEL_ARROW_R0_FRAC = 0.32   # through-cut arrow along local +X (pointing at a tooth), MC-1 proportions
WHEEL_ARROW_R1_FRAC = 0.87
ARROW_WALL = 1.6         # solid between the arrow tip and the tooth roots (MC-1 arrow rule)
LABEL_H, LABEL_DEPTH = 4.0, 0.6   # debossed tooth-count numbers (marks: >= 3 mm tall, >= 0.6 mm deep)
LABEL_FRAC = 0.58        # wheel label at -X, 0.58 x pitch radius (MC-1 position)
LABEL_GAP = 1.0          # clear gap between the outlines of neighbouring label glyphs (fx-MA-2-1, judge A r1: the
                         # stroke font's own spacing put the '2' and the '4' close together)
LABEL_CLOSE = 0.35       # the label outline is closed by this radius: the 0.16 mm sliver in the counter of the '4'
                         # (judge A r1) and the wedge between the flag and the stem of the '1' are debossed too
# assumed marker class (NOT measured; print_notes "Needs a human"): a thin felt-tip whose conical tip is no wider than
# 4.5 mm for its last MARKER_L45 mm and no wider than 6.3 mm for its last MARKER_L63 mm (linear in between).
MARKER_L45, MARKER_L63 = 5.5, 8.5
PENCIL_HALF_ANGLE_DEG = 11.0   # a sharpened pencil (sharpener cone about 22 deg included): reaches further
MARKER_REACH_MIN = 1.5   # the tip must reach at least 1.5 mm below the underside (spec section 8)
INTER_MACHINE = 0.15     # +-0.15 mm printed-size variation (stage-2A rule)
MEASURE_TOL = 0.3        # oracle: a section loop is a round hole of diameter d if its extent is within this of d

RP = lambda z: MODULE * z / 2
RING_RP = RP(Z_RING)
RING_TIP_R = RING_RP - MODULE + TIP_RELIEF          # 70.4: inner ends of the ring's teeth
RING_ROOT_R = RING_RP + 1.25 * MODULE               # 74.5: bottoms of the ring's tooth spaces
RING_OUT_R = RING_ROOT_R + RING_WALL                # 79.0
CD = lambda z: RING_RP - RP(z)                      # centre distance of a wheel rolling inside the ring
HOLES = {"wheel_24": (Z_W24, W24_OUTER_R, W24_INNER_R), "wheel_18": (Z_W18, W18_OUTER_R, W18_INNER_R)}


def _inv(a):
    return math.tan(a) - a


def ring_space_points(backlash=BACKLASH, grow=0.0):
    """Outline of the ring's tooth spaces as one polygon (the 'cutter' taken out of the ring): involute flanks of the
    ring's base circle from the tooth tips (RING_TIP_R) to the roots (RING_ROOT_R). Each ring tooth is thinned by
    backlash / 2 (as mc_1 thins each external gear). grow > 0 widens the spaces by `grow` normal to every flank and
    moves the tips out by `grow` (the bed-face chamfer section), with the same vertex count for a ruled loft."""
    pa = math.radians(PRESSURE_DEG)
    rb = RING_RP * math.cos(pa)
    t_half = (math.pi * MODULE / 2 + backlash / 2) / (2 * RING_RP) + grow / rb
    r0, r1 = RING_TIP_R + grow, RING_ROOT_R
    n = 8
    pts = []
    for k in range(Z_RING):
        c = math.radians(RING_SPACE0_DEG) + 2 * math.pi * k / Z_RING
        fl = []
        for i in range(n + 1):
            r = r0 + (r1 - r0) * i / n
            fl.append((r, t_half + _inv(pa) - _inv(math.acos(min(1.0, rb / r)))))
        pts += [(r * math.cos(c - th), r * math.sin(c - th)) for r, th in fl]
        pts += [(r * math.cos(c + th), r * math.sin(c + th)) for r, th in reversed(fl)]
    return pts


def wheel_points(z, backlash=BACKLASH, shrink=0.0):
    """mc_1.gear()'s outline; shrink > 0 thins every flank by `shrink` (normal) and lowers the tips by `shrink`
    (the bed-face chamfer section, same vertex count)."""
    rb = RP(z) * math.cos(math.radians(PRESSURE_DEG))
    return involute_gear_points(z, MODULE, backlash=backlash + 4 * RP(z) * shrink / rb, tip_relief=TIP_RELIEF + shrink)


def chamfered_prism(top_pts, bottom_pts, height):
    """prism of outline top_pts, height `height`, whose first FIRST_LAYER_CHAMFER mm lofts from bottom_pts (45 deg)"""
    f0 = Polygon(*bottom_pts, align=None)
    f1 = Pos(0, 0, FIRST_LAYER_CHAMFER) * Polygon(*top_pts, align=None)
    return loft([f0, f1], ruled=True) + Pos(0, 0, FIRST_LAYER_CHAMFER) * extrude(
        Polygon(*top_pts, align=None), amount=height - FIRST_LAYER_CHAMFER)


def ring_triangle():
    """start triangle (x, y): tip MARK_GAP_RING outside the tooth roots, pointing at tooth space 0"""
    a = math.radians(RING_SPACE0_DEG)
    ux, uy, px, py = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
    r0 = RING_ROOT_R + MARK_GAP_RING
    r1 = r0 + MARK_LEN
    return [(ux * r0, uy * r0), (ux * r1 + px * MARK_BASE / 2, uy * r1 + py * MARK_BASE / 2),
            (ux * r1 - px * MARK_BASE / 2, uy * r1 - py * MARK_BASE / 2)]


def ring_label_pos():
    tri = ring_triangle()
    cy = sum(p[1] for p in tri) / 3
    return RING_LABEL_DX, cy


def ring_tabs():
    """the four tape tabs (2D faces): a TAB_W strip from inside the wall out to TAB_R_OUT, round end, at 45 + 90 k"""
    out = []
    L = TAB_R_OUT - TAB_W / 2 - (RING_OUT_R - RING_WALL / 2)
    for k in range(4):
        a = 45 + 90 * k
        strip = Pos(RING_OUT_R - RING_WALL / 2 + L / 2, 0) * Rectangle(L, TAB_W) + Pos(TAB_R_OUT - TAB_W / 2, 0) * Circle(TAB_W / 2)
        out.append(Rot(0, 0, a) * strip)
    return out


def ring():
    boss = Pos(0, (BOSS_R + RING_ROOT_R) / 2) * RectangleRounded(2 * BOSS_HW, BOSS_R - RING_ROOT_R, BOSS_CORNER)
    body = Circle(RING_OUT_R) + boss
    r = extrude(body, amount=GEAR_T)
    for t in ring_tabs():
        r += extrude(t, amount=TAB_T)
    # tooth spaces, with the 0.4 mm first-layer chamfer on every flank's bed-face edge
    r -= chamfered_prism(ring_space_points(), ring_space_points(grow=FIRST_LAYER_CHAMFER), GEAR_T)
    r -= extrude(Polygon(*ring_triangle(), align=None), amount=GEAR_T + 1, both=True)   # start triangle, cut through
    lx, ly = ring_label_pos()
    r -= Pos(lx, ly, GEAR_T - LABEL_DEPTH) * extrude(stroke_text(str(Z_RING), height=LABEL_H), amount=LABEL_DEPTH + 0.01)
    return r


def wheel_arrow(z):
    r0 = WHEEL_ARROW_R0_FRAC * RP(z)
    r1 = min(WHEEL_ARROW_R1_FRAC * RP(z), RF(z) - ARROW_WALL)
    L = r1 - r0
    hw, sw = min(4.5, 0.55 * L), min(2.2, 0.22 * L)
    return [(r0, -sw), (r0 + L * 0.55, -sw), (r0 + L * 0.55, -hw), (r1, 0), (r0 + L * 0.55, hw), (r0 + L * 0.55, sw), (r0, sw)]


def pen_xy(r, deg):
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def wheel(key, backlash=BACKLASH):
    z, r_out, r_in = HOLES[key]
    w = chamfered_prism(wheel_points(z, backlash), wheel_points(z, backlash, shrink=FIRST_LAYER_CHAMFER), GEAR_T)
    w -= extrude(Polygon(*wheel_arrow(z), align=None), amount=GEAR_T + 1, both=True)   # arrow, cut through
    for r, deg in ((r_out, OUTER_HOLE_DEG), (r_in, INNER_HOLE_DEG)):
        x, y = pen_xy(r, deg)
        w -= Pos(x, y, 0) * Cylinder(radius=PEN_HOLE / 2, height=2 * GEAR_T, align=(Align.CENTER, Align.CENTER, Align.CENTER))
        w -= Pos(x, y, PEN_FLOOR) * Cylinder(radius=PEN_RECESS_D / 2, height=GEAR_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
        # bed-face chamfer of the pen hole (FIRST_LAYER_CHAMFER at 45 deg)
        w -= Pos(x, y, 0) * loft([Circle(PEN_HOLE / 2 + FIRST_LAYER_CHAMFER),
                                  Pos(0, 0, FIRST_LAYER_CHAMFER) * Circle(PEN_HOLE / 2)], ruled=True)
    w -= Pos(-LABEL_FRAC * RP(z), 0, GEAR_T - LABEL_DEPTH) * extrude(label_sketch(str(z) + ("E" if backlash != BACKLASH else "")), amount=LABEL_DEPTH + 0.01)
    return w


def label_sketch(s, h=LABEL_H, gap=LABEL_GAP, close=LABEL_CLOSE):
    """the wheel label as a centred build123d Sketch: the stroke-font glyphs (stroke width as stroke_text's default)
    placed glyph by glyph with their outlines `gap` apart, then morphologically closed by `close` mm, so every gap
    narrower than 2 x close inside the debossed area (a glyph's tiny counter, the wedge where two strokes meet) is
    debossed too: no rib or island of the top face is left under about 2 x close wide (fx-MA-2-1, judge A r1)."""
    from shapely.affinity import translate
    from shapely.geometry.polygon import orient
    from shapely.ops import unary_union
    from build123d import Sketch
    stroke = max(0.6, 0.14 * h)
    geoms, x = [], 0.0
    for ch in s:
        g = stroke_geom(ch, h, stroke)
        b = g.bounds
        geoms.append(translate(g, x - b[0], 0.0))
        x += (b[2] - b[0]) + gap
    g = unary_union(geoms).buffer(close, quad_segs=8).buffer(-close, quad_segs=8)
    minx, miny, maxx, maxy = g.bounds
    g = translate(g, -(minx + maxx) / 2, -(miny + maxy) / 2)
    sk = None
    for poly in (list(g.geoms) if hasattr(g, "geoms") else [g]):
        poly = orient(poly, 1.0)
        f = Polygon(*list(poly.exterior.coords)[:-1], align=None)
        for hole in poly.interiors:
            f = f - Polygon(*list(hole.coords)[:-1], align=None)
        sk = f if sk is None else sk + f
    return Sketch() + sk


# =====================================================================================================================
# checks
# =====================================================================================================================
def _sh_wheel(z, backlash):
    from shapely.geometry import Polygon as SP
    return SP(involute_gear_points(z, MODULE, backlash=backlash, tip_relief=TIP_RELIEF))


def _sh_cutter(backlash):
    from shapely.geometry import Polygon as SP
    return SP(ring_space_points(backlash))


def mesh_check(z, wheel_bl, ring_bl, n_phi=11):
    """Internal mesh of a z-tooth wheel in the ring, 2D on the real outlines (shapely). The wheel's centre is held by
    hand, not by an axle, so it sits wherever the teeth let it: for each rolling position phi over one ring pitch, find
    the deepest centre distance a_free(phi) at which the wheel overlaps no ring tooth (wheel free to turn within its
    backlash). Returns the overlap at the nominal centre distance and the a_free profile."""
    from shapely import affinity
    cut = _sh_cutter(ring_bl)
    W = _sh_wheel(z, wheel_bl)
    a_nom = CD(z)
    p0 = RING_SPACE0_DEG

    def overlap(phi, a, dpsi):
        psi = p0 + (phi - p0) * (1 - Z_RING / z) + dpsi
        g = affinity.rotate(W, psi, origin=(0, 0))
        g = affinity.translate(g, a * math.cos(math.radians(phi)), a * math.sin(math.radians(phi)))
        return g.difference(cut).area

    def a_free(phi, dpsi):
        lo, hi = a_nom - (RA(z) + a_nom - RING_TIP_R) - 0.05, a_nom + 2.0
        assert overlap(phi, lo, dpsi) < 1e-6
        for _ in range(16):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if overlap(phi, mid, dpsi) < 1e-4 else (lo, mid)
        return lo

    pitch = 360.0 / Z_RING
    res = {"nominal_overlap_mm2": 0.0, "a_free": []}
    play = math.degrees((abs(wheel_bl) + abs(ring_bl) + 0.6) / RP(z))
    for i in range(n_phi):
        phi = p0 + pitch * i / n_phi
        best_psi = 0.0
        res["nominal_overlap_mm2"] = max(res["nominal_overlap_mm2"], min(overlap(phi, a_nom, d * play / 10) for d in range(-10, 11)))
        cands = [play * (j / 10) for j in range(-10, 11)]
        vals = [(a_free(phi, d), d) for d in cands]
        af, best_psi = max(vals)
        step = play / 10
        for j in range(-4, 5):
            af = max(af, a_free(phi, best_psi + step * j / 4))
        res["a_free"].append(af)
    return res


def internal_mesh_checks():
    """Assert the internal mesh of every wheel used in the ring (18, 24 and MC-1's 30 and 45) at nominal and at the
    +-0.15 mm machine variation: no tooth overlap at the nominal centre distance (nominal and loose), a smooth roll
    (the hand feels at most a small radial bump), tips never bottom in the ring's roots, and a working depth that a
    light hand cannot lose (the designed slip needs the wheel pulled in by about 3 mm)."""
    out = {}
    pa = math.radians(PRESSURE_DEG)
    # the ring is a valid internal gear: tips outside its base circle, tooth tips >= 1.2 mm thick, spaces open at the root
    rb = RING_RP * math.cos(pa)
    assert RING_TIP_R > rb + 1.0, "ring tips on the involute (outside the base circle)"
    th = lambda r: (math.pi * MODULE / 2 + BACKLASH / 2) / (2 * RING_RP) + _inv(pa) - _inv(math.acos(rb / r))
    tip_tooth = 2 * math.pi * RING_TIP_R / Z_RING - 2 * th(RING_TIP_R) * RING_TIP_R
    root_space = 2 * th(RING_ROOT_R) * RING_ROOT_R
    assert tip_tooth >= 1.2 and root_space >= 0.8, (tip_tooth, root_space)
    out["ring tooth tip thickness mm"] = round(tip_tooth, 2)
    out["ring space width at the root mm"] = round(root_space, 2)
    cases = {"nominal": (BACKLASH, BACKLASH),
             "tight (-0.15: every tooth 0.15 fat)": (BACKLASH - 2 * INTER_MACHINE, BACKLASH - 2 * INTER_MACHINE),
             "loose (+0.15)": (BACKLASH + 2 * INTER_MACHINE, BACKLASH + 2 * INTER_MACHINE)}
    for z in (Z_W18, Z_W24, 30, 45):
        # tooth-count conditions of a 20 deg internal pair (fouling / trochoid interference needs a small difference)
        assert Z_RING - z >= 12, f"{z}: tooth difference {Z_RING - z} too small for an internal pair"
        assert CD(z) + RA(z) < RING_ROOT_R, f"{z}: tips clear the ring roots at the nominal centre distance"
        for name, (wb, rbk) in cases.items():
            r = mesh_check(z, wb, rbk)
            af = r["a_free"]
            a_nom = CD(z)
            tip_clear = RING_ROOT_R - (max(af) + RA(z))
            depth = min(af) + RA(z) - RING_TIP_R
            bump = max(af) - min(af)
            if not name.startswith("tight"):
                assert r["nominal_overlap_mm2"] < 1e-3, f"{z} {name}: teeth overlap at the nominal centre distance ({r['nominal_overlap_mm2']:.4f} mm2)"
            assert bump <= 0.30, f"{z} {name}: radial bump {bump:.3f} mm while rolling (binding spot)"
            assert tip_clear >= 0.0, f"{z} {name}: wheel tips bottom in the ring roots ({tip_clear:.3f} mm)"
            assert depth >= 2.8, f"{z} {name}: working depth {depth:.2f} mm (slips too easily)"
            out[f"mesh {z} {name.split(' ')[0]}: a_free - a_nom min/max, bump, tip clearance, depth mm"] = (
                round(min(af) - a_nom, 3), round(max(af) - a_nom, 3), round(bump, 3), round(tip_clear, 3), round(depth, 2))
    return out


def marker_checks():
    """Marker reach through the new wheels' pen holes (PEN_HOLE in a PEN_FLOOR floor) and through MC-1's crank holes
    (CRANK_HOLE through GEAR_T), for the assumed marker class and a sharpened pencil, at nominal and +-0.15 mm."""
    slope = (CRANK_HOLE - PEN_HOLE) / (MARKER_L63 - MARKER_L45)      # diameter growth per mm along the marker tip
    L_of = lambda d: MARKER_L45 + (d - PEN_HOLE) / slope             # how far from the point the cone is d wide
    P_of = lambda d: d / (2 * math.tan(math.radians(PENCIL_HALF_ANGLE_DEG)))
    out = {}
    for what, hole, seat in (("wheel pen hole", PEN_HOLE, PEN_FLOOR), ("MC-1 crank hole", CRANK_HOLE, GEAR_T)):
        for dv in (-INTER_MACHINE, 0.0, INTER_MACHINE):
            reach = L_of(hole + dv) - seat
            assert reach >= MARKER_REACH_MIN, f"{what} {hole + dv:.2f}: marker reaches only {reach:.2f} mm below the part"
            assert P_of(hole + dv) - seat >= MARKER_REACH_MIN
        out[f"{what}: marker reach below the underside mm (-0.15 / nom / +0.15)"] = tuple(
            round(L_of(hole + dv) - seat, 2) for dv in (-INTER_MACHINE, 0.0, INTER_MACHINE))
        out[f"{what}: pencil reach mm"] = round(P_of(hole) - seat, 1)
        out[f"{what}: shortest marker tip that still draws (no wider than the hole) mm"] = seat
    # the cone clears the counterbore wall up to the wheel's top face (no second seat above the floor)
    cone_r_top = (PEN_HOLE + slope * (GEAR_T - PEN_FLOOR)) / 2
    assert PEN_RECESS_D / 2 - cone_r_top >= 0.3, "counterbore clears the marker cone"
    out["counterbore clearance to the marker cone at the top face mm"] = round(PEN_RECESS_D / 2 - cone_r_top, 2)
    # the marker stays inside the ring's teeth on every wheel (hole + cone radius at the seat)
    for z, d in ((Z_W24, W24_OUTER_R), (Z_W18, W18_OUTER_R)):
        assert CD(z) + d + PEN_RECESS_D / 2 < RING_TIP_R - 1.0, f"wheel {z}: marker reaches the ring teeth"
    return out


def solid_checks(parts):
    """holes, arrows, marks and walls on the exported solids (a point on the axis is not inside the part)"""
    out = {}
    rg = parts["ring"]
    assert len(rg.solids()) == 1
    a = math.radians(RING_SPACE0_DEG)
    for k in range(Z_RING):   # every tooth space open at its pitch point, every tooth solid
        c = a + 2 * math.pi * k / Z_RING
        assert not rg.is_inside(Vector(RING_RP * math.cos(c), RING_RP * math.sin(c), GEAR_T / 2)), f"space {k} open"
        c2 = c + math.pi / Z_RING
        assert rg.is_inside(Vector(RING_RP * math.cos(c2), RING_RP * math.sin(c2), GEAR_T / 2)), f"tooth {k} solid"
    # the chamfer: on the bed face the space is FIRST_LAYER_CHAMFER wider than at mid-height (checked at the pitch circle)
    rb = RING_RP * math.cos(math.radians(PRESSURE_DEG))
    th = (math.pi * MODULE / 2 + BACKLASH / 2) / (2 * RING_RP)
    edge = a + th + (FIRST_LAYER_CHAMFER * 0.5) / RING_RP
    assert not rg.is_inside(Vector(RING_RP * math.cos(edge), RING_RP * math.sin(edge), 0.05)), "ring bed-face chamfer"
    assert rg.is_inside(Vector(RING_RP * math.cos(edge), RING_RP * math.sin(edge), GEAR_T / 2)), "ring flank above the chamfer"
    tri = ring_triangle()
    cx, cy = sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3
    assert not rg.is_inside(Vector(cx, cy, GEAR_T / 2)) and not rg.is_inside(Vector(cx, cy, 0.1)), "triangle cut through"
    assert rg.is_inside(Vector(0, RING_ROOT_R + MARK_GAP_RING / 2, GEAR_T / 2)), "wall between roots and triangle tip"
    assert rg.is_inside(Vector(cx + MARK_BASE, cy, GEAR_T / 2)), "boss solid beside the triangle"
    for k in range(4):
        t = math.radians(45 + 90 * k)
        rr = TAB_R_OUT - TAB_W / 2
        assert rg.is_inside(Vector(rr * math.cos(t), rr * math.sin(t), TAB_T / 2)) and not rg.is_inside(
            Vector(rr * math.cos(t), rr * math.sin(t), TAB_T + 0.5)), f"tab {k}: {TAB_T} mm thick"
    bb = rg.bounding_box()
    out["ring bbox mm"] = (round(bb.size.X, 1), round(bb.size.Y, 1), round(bb.size.Z, 1))
    out["ring wall outside the roots mm"] = RING_WALL
    for key, (z, r_out, r_in) in HOLES.items():
        w = parts[key]
        assert len(w.solids()) == 1, key
        for r, deg in ((r_out, OUTER_HOLE_DEG), (r_in, INNER_HOLE_DEG)):
            x, y = pen_xy(r, deg)
            for zz in (0.1, PEN_FLOOR / 2, PEN_FLOOR + 0.5, GEAR_T - 0.1):
                assert not w.is_inside(Vector(x, y, zz)), f"{key} hole r={r} open at z={zz}"
            u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
            for s in (1, -1):   # floor solid round the 4.5 hole; counterbore open; wall round the counterbore
                assert w.is_inside(Vector(x + s * (PEN_HOLE / 2 + 0.5), y, PEN_FLOOR / 2)), f"{key} floor round hole r={r}"
                assert not w.is_inside(Vector(x + s * (PEN_RECESS_D / 2 - 0.2), y, PEN_FLOOR + 0.5)), f"{key} counterbore r={r}"
            wall = RF(z) - (r + PEN_RECESS_D / 2) if deg == OUTER_HOLE_DEG else None
            if wall is not None:
                assert wall >= 1.6, f"{key}: {wall:.2f} mm between the counterbore and the tooth roots"
                out[f"{key} counterbore to tooth roots mm"] = round(wall, 2)
            assert w.is_inside(Vector(x + u[0] * (PEN_RECESS_D / 2 + 0.6), y + u[1] * (PEN_RECESS_D / 2 + 0.6), GEAR_T - 0.3))
        # the two counterbores and the arrow keep >= 1.6 mm of solid between them
        (xo, yo), (xi, yi) = pen_xy(r_out, OUTER_HOLE_DEG), pen_xy(r_in, INNER_HOLE_DEG)
        assert math.hypot(xo - xi, yo - yi) - PEN_RECESS_D >= 1.6
        from shapely.geometry import Point as SPt, Polygon as SP
        arr = SP(wheel_arrow(z))
        for (x, y) in ((xo, yo), (xi, yi)):
            gap = arr.distance(SPt(x, y)) - PEN_RECESS_D / 2
            assert gap >= 1.6, f"{key}: arrow {gap:.2f} mm from a counterbore"
        ax = (wheel_arrow(z)[0][0] + wheel_arrow(z)[3][0]) / 2
        assert not w.is_inside(Vector(ax, 0, GEAR_T / 2)), f"{key} arrow cut through"
        assert w.is_inside(Vector(RF(z) - 0.8, 0, GEAR_T / 2)), f"{key} rim solid past the arrow tip"
        # the tooth flank chamfer on the bed face
        rb = RP(z) * math.cos(math.radians(PRESSURE_DEG))
        th = (math.pi * MODULE / 2 - BACKLASH / 2) / (2 * RP(z))
        e = 2 * math.pi / z * 1 + th - (FIRST_LAYER_CHAMFER * 0.5) / RP(z)
        assert not w.is_inside(Vector(RP(z) * math.cos(e), RP(z) * math.sin(e), 0.05)) and w.is_inside(
            Vector(RP(z) * math.cos(e), RP(z) * math.sin(e), GEAR_T / 2)), f"{key} bed-face tooth chamfer"
        assert 2 * RA(z) >= 30, f"{key} is >= 30 mm across (not a small part)"
        bb = w.bounding_box()
        out[f"{key} bbox mm"] = (round(bb.size.X, 1), round(bb.size.Y, 1), round(bb.size.Z, 1))
    return out


def posed_checks(parts):
    """posed assembly (build123d solids): each new wheel in the ring at the start pose (arrow at the triangle) and half
    a pitch on, no intersection; the triangle is never covered by a wheel; MC-1's gear 30 / 45 likewise."""
    out = {}
    rg = parts["ring"]
    wheels = {"wheel_24": (Z_W24, parts["wheel_24"]), "wheel_18": (Z_W18, parts["wheel_18"])}
    z30, z45 = mc1_teeth("gear30"), mc1_teeth("gear45")
    wheels["gear30"] = (z30, mc_1.gear(z30, crank_r=mc1_crank_r("gear30")))
    wheels["gear45"] = (z45, mc_1.gear(z45, crank_r=mc1_crank_r("gear45")))
    tri_tip_r = RING_ROOT_R + MARK_GAP_RING
    for key, (z, w) in wheels.items():
        for frac in (0.0, 0.5):
            phi = RING_SPACE0_DEG + frac * 360 / Z_RING
            psi = RING_SPACE0_DEG + (phi - RING_SPACE0_DEG) * (1 - Z_RING / z)
            pw = Pos(CD(z) * math.cos(math.radians(phi)), CD(z) * math.sin(math.radians(phi)), 0) * Rot(0, 0, psi) * w
            v = (rg & pw).volume
            assert v < 1.0, f"{key} intersects the ring ({v:.2f} mm3) at phi {phi:.2f}"
            out[f"posed {key} phi+{frac} pitch: ring & wheel mm3"] = round(v, 3)
        assert tri_tip_r - (CD(z) + RA(z)) >= 1.0, f"{key} covers the start triangle"
    return out


def mass_checks():
    """mass sanity (stage-2A rule 7) on check_mesh.json, once it exists: estimate >= 0.25 x solid volume x 1.24 g/cm3,
    total >= 10 % under the 72 g design target read from the file"""
    p = os.path.join(HERE, "check_mesh.json")
    if not os.path.exists(p):
        return {"mass": "check_mesh.json not written yet: run tools/cad_check.py, then this file again"}
    import trimesh
    d = json.load(open(p))
    out = {}
    for r in d["parts"]:
        m = trimesh.load(os.path.join(ROOT, r["file"]), force="mesh")
        floor = 0.25 * m.volume / 1000 * 1.24
        assert r["est_grams"] >= floor, f"{r['file']}: estimate {r['est_grams']} g under 0.25 x solid"
        out[f"mass {os.path.basename(r['file'])}: est / solid g"] = (r["est_grams"], round(m.volume / 1000 * 1.24, 1))
    S = d["summary"]
    assert S["total_grams"] <= 0.9 * S["design_target"]["grams"], "less than 10 % headroom under the design target"
    return out


# ---------------- measured from the CAD meshes (tooth counts and hole radii are never retyped) ----------------
def _section_loops(stl, zc):
    import trimesh
    m = trimesh.load(stl, force="mesh")
    sec = m.section(plane_origin=[0, 0, zc], plane_normal=[0, 0, 1])
    return [l[:, :2] for l in sec.discrete]


def count_teeth(stl, internal=False):
    """teeth on the outline at mid-face: runs of the outline beyond the middle of the tooth depth (external: the
    outermost loop, runs above; internal: the loop between the ring's tips and roots, runs below)"""
    loops = _section_loops(stl, GEAR_T / 2)
    rads = [[math.hypot(x, y) for x, y in l] for l in loops]
    if internal:
        r = next(r for r in rads if RING_TIP_R - 1 < min(r) and max(r) < RING_ROOT_R + 1)
        flags = [v < (RING_TIP_R + RING_ROOT_R) / 2 for v in r]
    else:
        r = max(rads, key=max)
        flags = [v > (max(r) + min(r)) / 2 for v in r]
    return sum(1 for i in range(len(flags)) if flags[i] and not flags[i - 1])


def hole_radii(stl, zc, dia, tol=MEASURE_TOL):
    """distance from the part centre of every round hole of diameter ~dia in the section at height zc"""
    out = []
    for l in _section_loops(stl, zc):
        ext = l.max(0) - l.min(0)
        if abs(ext[0] - dia) < tol and abs(ext[1] - dia) < tol:
            c = (l.max(0) + l.min(0)) / 2
            out.append(round(float(math.hypot(c[0], c[1])), 3))
    return sorted(out)


def mc1_teeth(name):
    return count_teeth(os.path.join(MC1_OUT, name + ".stl"))


def mc1_crank_r(name):
    r = hole_radii(os.path.join(MC1_OUT, name + ".stl"), GEAR_T / 2, CRANK_HOLE)
    assert len(r) == 1, (name, r)
    return round(r[0], 2)


def draw(z_ring, z, d, hole_deg, steps_per_tooth=60):
    """the child's procedure on the model: arrow at the start triangle, marker in the hole at d from the wheel centre,
    push the wheel along the teeth (no slip: one ring tooth per wheel tooth) until the arrow points at the triangle
    again. Returns (laps, points): laps = times round the ring, points = local maxima of the marker's distance from
    the ring centre on the closed curve."""
    rp_r, rp_w = MODULE * z_ring / 2, MODULE * z / 2
    a = rp_r - rp_w
    p0 = RING_SPACE0_DEG
    rad, k = [], 0
    pos0 = None
    while True:
        for s in range(steps_per_tooth):
            t = k + s / steps_per_tooth                       # ring teeth rolled
            phi = p0 + 360.0 * t / z_ring
            psi = p0 + (phi - p0) * (1 - z_ring / z)
            cx, cy = a * math.cos(math.radians(phi)), a * math.sin(math.radians(phi))
            mx = cx + d * math.cos(math.radians(psi + hole_deg))
            my = cy + d * math.sin(math.radians(psi + hole_deg))
            if pos0 is None:
                pos0 = (mx, my)
            rad.append(math.hypot(mx, my))
        k += 1
        # the wheel is back at the triangle after whole laps; its arrow points at it when the arrow tooth is home
        if k % z_ring == 0:
            phi = p0 + 360.0 * k / z_ring
            psi = (p0 + (phi - p0) * (1 - z_ring / z)) % 360
            if min(abs(psi - p0 % 360), 360 - abs(psi - p0 % 360)) < 1e-6:
                break
        assert k < 100 * z_ring
    n = len(rad)
    pts = sum(1 for i in range(n) if rad[i] > rad[i - 1] and rad[i] >= rad[(i + 1) % n])
    return k // z_ring, pts


def oracle(parts_stl):
    """every contract measurement, computed by running the child's procedure on the model with the tooth counts and
    hole radii measured on the meshes (new parts from out/, gear 30 / 45 from MC-1's out/)."""
    zr = count_teeth(parts_stl["ring"], internal=True)
    wheels = {}
    for key in ("wheel_24", "wheel_18"):
        z = count_teeth(parts_stl[key])
        rr = hole_radii(parts_stl[key], PEN_FLOOR / 2, PEN_HOLE)
        assert len(rr) == 2, (key, rr)
        wheels[key] = (z, {"outer": (rr[1], OUTER_HOLE_DEG), "inner": (rr[0], INNER_HOLE_DEG)})
    for key in REUSED:
        wheels[key] = (mc1_teeth(key), {"crank": (mc1_crank_r(key), 270.0)})
    assert zr == Z_RING and wheels["wheel_24"][0] == Z_W24 and wheels["wheel_18"][0] == Z_W18
    o = {"ring_teeth_counted": zr}
    mid = {"wheel_24": "w24", "wheel_18": "w18", "gear30": "g30", "gear45": "g45"}
    for key, (z, holes) in wheels.items():
        o[f"teeth_{mid[key]}_counted"] = z
        a = MODULE * (zr - z) / 2
        o[f"centre_distance_{mid[key]}_mm"] = a
        res = {}
        for hn, (d, deg) in holes.items():
            laps, pts = draw(zr, z, d, deg)
            res[hn] = (laps, pts)
            sfx = f"{mid[key]}_{hn}"
            o[f"hole_radius_{sfx}_mm"] = d
            o[f"depth_{sfx}_mm"] = round((a + d) - abs(a - d), 2)     # farthest minus nearest marker distance from the ring centre
            o[f"span_{sfx}_mm"] = round(2 * (a + d), 1)               # widest size of the pattern on the paper
            o[f"spacing_{sfx}_mm"] = round(2 * math.pi * (a + d) / pts, 1)
            o[f"points_{sfx}"] = pts
        first = "outer" if "outer" in holes else "crank"
        o[f"points_{mid[key]}"], o[f"laps_{mid[key]}"] = res[first][1], res[first][0]
        # the hole changes the size, never the count (why_hole), and the rule of why_rule_912 holds on the curve
        assert len({p for _, p in res.values()}) == 1 and len({l for l, _ in res.values()}) == 1, key
        g = math.gcd(zr, z)
        assert o[f"points_{mid[key]}"] == zr // g and o[f"laps_{mid[key]}"] == z // g, key
    o["_note"] = ("Computed by ma_2.oracle(): tooth counts counted on the meshes (ring, wheel_24, wheel_18 in out/; gear30, "
                  "gear45 in experiments/MC-1/cad/out/), pen and crank hole radii measured on the meshes; the child's procedure "
                  "(arrow at the start triangle, roll without slip until the arrow points at it again) run on the pitch circles; "
                  "points = local maxima of the marker's distance from the ring centre. depth = farthest minus nearest distance "
                  "of the marker from the ring centre; span = widest size of the pattern; spacing = between neighbouring points "
                  "along the outside. Model values, not bench-tested.")
    o["profile_pattern"] = ["arrow at the start triangle", "roll along the teeth", "one point each time all the wheel's teeth have rolled along the ring",
                            "arrow back at the start triangle: pattern closed"]
    return o


def assembly_checks(parts=None):
    parts = parts or build()
    out = {}
    out.update(internal_mesh_checks())
    out.update(marker_checks())
    out.update(solid_checks(parts))
    out.update(posed_checks(parts))
    out.update(mass_checks())
    return out


def build():
    return {"ring": ring(), "wheel_24": wheel("wheel_24"), "wheel_18": wheel("wheel_18")}


def features(parts):
    """named points for the illustrator, part coordinates (mm), z up as printed (the top face is z = GEAR_T)"""
    F = []
    add = lambda part, feat, xyz, face: F.append({"part": part, "feature": feat, "xyz": [round(v, 2) for v in xyz], "face": face})
    tri = ring_triangle()
    add("ring", "centre", (0, 0, 0), "bed")
    add("ring", "start triangle tip (points at tooth space 0)", (*tri[0], GEAR_T), "top")
    add("ring", "start triangle centre", (sum(p[0] for p in tri) / 3, sum(p[1] for p in tri) / 3, GEAR_T), "top")
    add("ring", "label 72", (*ring_label_pos(), GEAR_T), "top")
    add("ring", "tooth space 0 (under the triangle), pitch circle", (0, RING_RP, GEAR_T / 2), "teeth")
    add("ring", "tooth tip circle radius", (RING_TIP_R, 0, GEAR_T), "teeth")
    for k in range(4):
        t = math.radians(45 + 90 * k)
        rr = TAB_R_OUT - TAB_W / 2
        add("ring", f"tape tab {k + 1} centre", (rr * math.cos(t), rr * math.sin(t), TAB_T), "top")
    for key, (z, r_out, r_in) in HOLES.items():
        ar = wheel_arrow(z)
        add(key, "centre", (0, 0, GEAR_T), "top")
        add(key, "arrow tip (points at a tooth)", (ar[3][0], 0, GEAR_T), "top")
        add(key, "arrow tail", (ar[0][0], 0, GEAR_T), "top")
        add(key, "outer pen hole", (*pen_xy(r_out, OUTER_HOLE_DEG), GEAR_T), "top")
        add(key, "inner pen hole", (*pen_xy(r_in, INNER_HOLE_DEG), GEAR_T), "top")
        add(key, f"label {z}", (-LABEL_FRAC * RP(z), 0, GEAR_T), "top")
        add(key, "tooth tip radius", (RA(z), 0, GEAR_T), "teeth")
    for key in REUSED:
        z = mc1_teeth(key)
        add(key, "crank hole (marker), MC-1 geometry", (0, -mc1_crank_r(key), GEAR_T), "top")
        add(key, "arrow (through-cut, MC-1) direction +X, tip", (mc_1.arrow_dims(z)[1], 0, GEAR_T), "top")
        add(key, "tooth tip radius", (RA(z), 0, GEAR_T), "teeth")
    for key, z in (("wheel_24", Z_W24), ("wheel_18", Z_W18), ("gear30", mc1_teeth("gear30")), ("gear45", mc1_teeth("gear45"))):
        add(key, "start pose in the ring: wheel centre (ring coordinates)", (0, CD(z), 0), "ring frame")
    return F


def parts_json(parts):
    mesh = json.load(open(os.path.join(HERE, "check_mesh.json"))) if os.path.exists(os.path.join(HERE, "check_mesh.json")) else {"parts": []}
    wall = {os.path.basename(r["file"])[:-4]: r["wall"]["p05_mm"] for r in mesh["parts"]}
    mc1 = json.load(open(os.path.join(ROOT, "experiments", "MC-1", "cad", "check_mesh.json")))
    mc1_bb = {os.path.basename(r["file"])[:-4]: r["bbox_mm"] for r in mc1["parts"]}
    P = []
    bb = lambda s: [round(s.bounding_box().size.X, 1), round(s.bounding_box().size.Y, 1), round(s.bounding_box().size.Z, 1)]
    P.append({"id": "ring", "name": "ring", "qty": 1, "bbox_mm": bb(parts["ring"]), "min_wall_mm": min(RING_WALL, MARK_GAP_RING),
              "min_wall_p05_mesh_mm": wall.get("ring"), "role": "frame", "load_path": True, "small": False,
              "marks": ["start triangle cut through, pointing at one tooth space", "debossed number 72 (0.6 mm deep, 4 mm tall)"],
              "print_face": "flat, tabs down (the tabs and the chamfered tooth edges are on the bed)"})
    for key, nm in (("wheel_24", "wheel 24"), ("wheel_18", "wheel 18")):
        z, r_out, r_in = HOLES[key]
        P.append({"id": key, "name": nm, "qty": 1, "bbox_mm": bb(parts[key]),
                  "min_wall_mm": round(min(RF(z) - (r_out + PEN_RECESS_D / 2), PEN_FLOOR, ARROW_WALL), 2),
                  "min_wall_p05_mesh_mm": wall.get(key), "role": "moving", "load_path": True, "small": False,
                  "marks": ["start arrow cut through, pointing at one tooth", f"debossed number {z} (0.6 mm deep, 4 mm tall)",
                            f"outer pen hole r = {r_out}, inner pen hole r = {r_in} (Ø {PEN_HOLE}, counterbored to a {PEN_FLOOR} mm floor)"],
                  "print_face": "flat, numbers up (chamfered tooth edges on the bed)"})
    for key, nm in REUSED.items():
        P.append({"id": key, "name": nm, "qty": 1, "bbox_mm": mc1_bb[key], "min_wall_mm": None, "role": "moving",
                  "load_path": True, "small": False, "reused_from": "MC-1", "printed_here": False,
                  "marks": ["MC-1 through-cut arrow (start arrow)", f"debossed number {mc1_teeth(key)}",
                            f"crank hole Ø {CRANK_HOLE} at r = {mc1_crank_r(key)} (the marker hole here)"],
                  "print_face": "MC-1: flat"})
    return P


if __name__ == "__main__":
    parts = build()
    if "--post" in sys.argv:   # after tools/cad_check.py: mass sanity on check_mesh.json and parts.json walls, no re-export
        print(mass_checks())
        json.dump(parts_json(parts), open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
        sys.exit(0)
    out = os.path.join(HERE, "out")
    for nm, p in parts.items():
        export_part(p, out, nm)
        bb = p.bounding_box()
        print(f"{nm:10s} {bb.size.X:6.1f} x {bb.size.Y:6.1f} x {bb.size.Z:6.1f}")
    print("assembly checks:")
    for k, v in assembly_checks(parts).items():
        print(f"  {k}: {v}")
    stl = {nm: os.path.join(out, nm + ".stl") for nm in parts}
    json.dump(oracle(stl), open(os.path.join(HERE, "oracle.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(features(parts), open(os.path.join(HERE, "features.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(parts_json(parts), open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    print("oracle:", {k: v for k, v in json.load(open(os.path.join(HERE, "oracle.json"))).items() if k.startswith(("points_", "laps_")) and k.count("_") == 1})
