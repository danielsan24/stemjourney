#!/usr/bin/env python3
"""FL-3 The Diving Squeeze: parametric parts (build123d).

Three solid PLA divers (diver 1, 2, 3), identical except for the 1, 2 or 3 dots cut into the body. Each diver is a
Ø18 body with an open-bottom air space above a solid bottom (a Ø6 hole through it), a 45° shoulder and a Ø7 stem with
5 rings cut 3 mm apart, counted from the tip. The weight sits low (the solid bottom) and the air high (the air space
under the shoulder), so the diver floats upright; assembly_checks() asserts it from the CAD volumes and centroids.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-420): no outside geometry.
Run:  .venv/bin/python experiments/FL-3/cad/fl_3.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json.

Every number the adult is told to expect (oracle.json) is computed from the CAD solids (plastic volume, centroid,
the volume above each waterline, the air space) fed into the episode's expected-result model (experiments/FL-3/model.py):
nothing is typed twice.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Plane, Pos, Rot, Solid, chamfer, extrude, revolve, Polyline, make_face

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
# Fit classes (rule 25, diametral): press -0.05..+0.10, location +0.15..+0.25, free / rotating +0.35..+0.50,
# +0.15 on any bore that receives a bought object. INTER_MACHINE_VARIATION_MM is the +-0.15 printer spread.
INTER_MACHINE_VARIATION_MM = 0.15
# body (prints standing on its solid bottom, hole and air space open to the bed; no supports)
BODY_D = 18.0             # outside of the body: free fit through the bottle neck (bought object, below)
DIVER_L = 74.0            # overall length, bottom face to stem tip
BOTTOM_H = 26.0           # solid bottom: the weight sits low (26 mm: a full air space still floats upright, asserted)
HOLE_D = 6.0              # hole through the solid bottom: free fit for the syringe tip held under or in it (bought object)
CAV_D = 13.0              # air space: side wall (BODY_D - CAV_D) / 2 = 2.5 mm, load-bearing for the air (water-tight)
ROOF_HALF_DEG = 40.0      # air-space roof: cone, 40° from vertical (steeper than the 45° overhang rule: no bridge)
ROOF_TOP_R = 0.6          # the roof cone ends in a Ø1.2 flat (a 1.2 mm bridge), not a point
SHOULDER_DEG = 45.0       # outer shoulder from Ø18 to the stem (narrows upward: not an overhang)
ROOF_WALL = 2.0           # least wall between the roof and the shoulder / stem (all perimeters at 5 wall loops)
# stem and rings
STEM_D = 7.0              # stem: the part above the water is the spare air the child reads as rings
STEM_L = 18.0             # full-diameter stem above the shoulder
RINGS = 5                 # rings cut round the stem
RING_PITCH = 3.0          # ring k is centred k * RING_PITCH below the tip
RING_DEPTH = 0.6          # groove depth (rule: marks >= 0.6 mm deep)
RING_UP_DEG = 40.0        # groove upper flank (faces down): 40° from vertical, self-supporting
RING_LO_DEG = 45.0        # groove lower flank (faces up)
TIP_CHAMFER = 0.6         # stem tip edge (soft edge; not a fit)
# dots (diver number, no words)
DOT_D = 4.0               # dimple diameter at the surface (rule: marks >= 3 mm)
DOT_DEPTH = 0.8           # dimple depth (rule: >= 0.6); 45° cone sides, self-supporting
DOT_Z = 8.0               # dots sit on the solid bottom (6 mm of wall there), low on the body
DOT_PITCH_DEG = 30.0      # angle between neighbouring dots round the body (4.7 mm centre to centre, 0.7 mm land)
BED_CHAMFER = 0.4         # first-layer chamfer on the bed-face outer edge and on the hole's bed-face edge
# objects we do not print (bought / household); see the source lines
NECK_BORE_MIN = 21.0      # smallest inside of a fizzy-drink bottle neck we allow (28 mm PCO finish; spec §7 "about 21-22 mm")
# source: Stage 1 spec §7 design value "inside about 21-22 mm" for a 28 mm PCO 1881 / 1810 fizzy-drink neck finish
#         (ISBT / PCO standard, not read: no public drawing found 2026-11-27); not verified; the 2-minute test fit checks it
SYRINGE_TIP_D = 4.0       # needle-free syringe, Luer slip tip, about 4 mm at the tip
# source: "Luer connector", Universität Bremen, Sedimentology & Geochemistry, https://www.sedgeochem.uni-bremen.de/luer connector.html
#         (male Luer cone "typically 4mm at the tip"; a fact, no text or geometry copied; read 2026-11-27)
SMALL_PARTS_L = 57.0      # small-parts test cylinder depth (31.7 x 57 mm); a part longer than this is not a small part
JUG_WATER_MM = 100.0      # about 10 cm of water in the jug (spec §8)
BIG_AIR_ML = 5.0          # Try it 1: the big-bubble diver (5 ml from the syringe)
UPRIGHT_TILTS_DEG = (5.0, 10.0, 20.0)   # tilts at which every state must turn back upright
UPRIGHT_MIN_ARM_MM = 0.02   # least righting arm (buoyancy line to the centre of gravity) at those tilts
EDGE_PICK = 0.1           # selects the hole's circular edge (shorter than the outer one) for a chamfer; not a fit

# derived heights (z = 0 on the bed, z up = up in the water)
_R, _r, _rs = BODY_D / 2, CAV_D / 2, STEM_D / 2
SHOULDER_TOP = DIVER_L - STEM_L                                   # 56: stem starts
SHOULDER_Z0 = SHOULDER_TOP - (_R - _rs) / math.tan(math.radians(SHOULDER_DEG))   # 50.5: shoulder starts
ROOF_H = (_r - ROOF_TOP_R) / math.tan(math.radians(ROOF_HALF_DEG))   # roof cone height (to its small flat)


def _seg_dist(p, a, b):
    ax, az = a; bx, bz = b; px, pz = p
    dx, dz = bx - ax, bz - az
    t = max(0.0, min(1.0, ((px - ax) * dx + (pz - az) * dz) / (dx * dx + dz * dz)))
    return math.hypot(px - ax - t * dx, pz - az - t * dz)


def roof_wall(z0):
    """least wall (mm, in the section) between the air-space roof starting at z0 and the outside (shoulder, stem)"""
    apex = z0 + (_r - ROOF_TOP_R) / math.tan(math.radians(ROOF_HALF_DEG))
    outline = [(_R, SHOULDER_Z0), (_rs, SHOULDER_TOP), (_rs, DIVER_L)]
    best = 1e9
    for i in range(201):
        t = i / 200
        q = (_r - t * (_r - ROOF_TOP_R), z0 + t * (apex - z0))
        for a, b in zip(outline, outline[1:]):
            best = min(best, _seg_dist(q, a, b))
    return best


def _roof_z0():
    """highest roof start that keeps ROOF_WALL square to the shoulder and the stem everywhere"""
    lo, hi = BOTTOM_H, SHOULDER_TOP
    for _ in range(50):
        mid = (lo + hi) / 2
        if roof_wall(mid) >= ROOF_WALL:
            lo = mid
        else:
            hi = mid
    return lo


ROOF_Z0 = _roof_z0()      # roof starts here (top of the cylindrical part of the air space)
CAV_CYL_H = ROOF_Z0 - BOTTOM_H
RING_Z = [DIVER_L - k * RING_PITCH for k in range(1, RINGS + 1)]  # ring centres, ring 1 next to the tip


def _model():
    spec = importlib.util.spec_from_file_location("fl3_model", os.path.join(HERE, "..", "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = _model()
RHO_W = MODEL.INPUTS["rho_w"]["value"]
RHO_PLA = MODEL.ASSUMPTIONS["rho_pla"]["value"]
P0 = MODEL.INPUTS["p0_kpa"]["value"]


def _rev(pts):
    """solid of revolution about Z from an (r, z) outline (closed polyline in the XZ plane)"""
    face = make_face(Polyline(*[(r, 0, z) for r, z in pts], close=True))
    return revolve(face, Axis.Z, 360)


# ---------------- solids ----------------
def outer():
    """filled outside shape: body, shoulder, stem (no rings)"""
    pts = [(0, 0), (_R, 0), (_R, SHOULDER_Z0), (_rs, SHOULDER_TOP), (_rs, DIVER_L), (0, DIVER_L)]
    return _rev(pts)


def cavity():
    """the open-bottom void: the hole through the bottom plus the air space with its cone roof"""
    h = HOLE_D / 2
    zt = ROOF_Z0 + (_r - ROOF_TOP_R) / math.tan(math.radians(ROOF_HALF_DEG))
    pts = [(0, -1.0), (h, -1.0), (h, BOTTOM_H), (_r, BOTTOM_H), (_r, ROOF_Z0), (ROOF_TOP_R, zt), (0, zt)]
    return _rev(pts)


def ring_cut(z):
    """V groove round the stem centred at z: lower flank 45° (faces up), upper flank 40° from vertical (faces down)"""
    up = RING_DEPTH / math.tan(math.radians(RING_UP_DEG))
    lo = RING_DEPTH / math.tan(math.radians(RING_LO_DEG))
    zc = z - (up - lo) / 2           # keep the groove centred on z at the surface
    r0 = _rs - RING_DEPTH
    pts = [(r0, zc), (_rs + 1.0, zc - (RING_DEPTH + 1.0)), (_rs + 1.0, zc + (RING_DEPTH + 1.0) / math.tan(math.radians(RING_UP_DEG)))]
    # surface crossing: lower at zc - lo, upper at zc + up -> width lo + up, centred on z
    return _rev(pts)


def dot_cut(angle_deg):
    """conical dimple (45° sides) into the solid bottom, axis radial at angle_deg round Z"""
    top = DOT_D / 2
    bot = max(0.2, top - DOT_DEPTH)
    # the cone's wide end must sit outside the surface: wide face at r = R + 1, apex face at r = R - DOT_DEPTH
    c = Cone(top + 1.0, bot, DOT_DEPTH + 1.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return Rot(0, 0, angle_deg) * (Pos(_R + 1.0, 0, DOT_Z) * (Rot(0, -90, 0) * c))


def dot_angles(n):
    return [DOT_PITCH_DEG * (i - (n - 1) / 2) for i in range(n)]


def diver(n):
    s = outer()
    s = chamfer(s.edges().group_by(Axis.Z)[0], BED_CHAMFER)          # bed-face outer edge
    s = s - cavity()
    hole_edges = [e for e in s.edges().group_by(Axis.Z)[0] if e.length < math.pi * (HOLE_D + EDGE_PICK)]
    s = chamfer(hole_edges, BED_CHAMFER)                               # first-layer chamfer on the bed-face bore
    tip = [e for e in s.edges().group_by(Axis.Z)[-1]]
    s = chamfer(tip, TIP_CHAMFER)
    for z in RING_Z:
        s = s - ring_cut(z)
    for a in dot_angles(n):
        s = s - dot_cut(a)
    return s


# ---------------- volumes and buoyancy on the CAD ----------------
def _above(solid, z):
    return solid & (Pos(0, 0, z) * Box(60, 60, 200, align=(Align.CENTER, Align.CENTER, Align.MIN)))


def _below(solid, z):
    return solid & (Pos(0, 0, z) * Box(60, 60, 200, align=(Align.CENTER, Align.CENTER, Align.MAX)))


def _vol(s):
    try:
        return s.volume
    except Exception:
        return 0.0


def zc(s):
    return s.center().Z   # centre of volume (uniform density)


def bubble_low(va_mm3):
    """z of the lower surface of an air bubble of va_mm3 at the top of the air space (diver upright)"""
    cav = cavity_held()
    lo, hi = BOTTOM_H, ROOF_Z0 + ROOF_H
    for _ in range(30):
        mid = (lo + hi) / 2
        if _vol(_above(cav, mid)) > va_mm3:
            lo = mid
        else:
            hi = mid
    return hi


def cavity_held():
    """the part of the air space that holds air (above the solid bottom; air below it spills from the hole)"""
    return _above(cavity(), BOTTOM_H)


def tilted(part_plain, air_mm3, theta_deg, submerged=False, steps=26):
    """righting arm (mm) of a diver tilted theta_deg (top towards +X) holding air_mm3, from the CAD solids.
    The bubble is the highest air_mm3 of the tilted air space; floating: the waterline is found so that the water pushed
    aside (plastic + bubble below it) weighs as much as the plastic; submerged: all of it is under water.
    Positive = the diver turns back upright. Returns (arm_mm, waterline_z or None, bubble volume ml)."""
    R = Rot(0, theta_deg, 0)
    pl = R * part_plain
    cav = R * cavity_held()
    va = min(air_mm3, cav.volume)
    zlo, zhi = cav.bounding_box().min.Z, cav.bounding_box().max.Z
    for _ in range(steps):
        mid = (zlo + zhi) / 2
        if _vol(_above(cav, mid)) > va:
            zlo = mid
        else:
            zhi = mid
    bub = _above(cav, zhi)
    Vp = pl.volume
    cg = pl.center()
    if submerged:
        parts = [(pl, 1.0), (bub, 1.0)]
        h = None
    else:
        need = RHO_PLA * Vp / RHO_W
        bb = pl.bounding_box()
        lo, hi = bb.min.Z, bb.max.Z
        for _ in range(steps):
            mid = (lo + hi) / 2
            if _vol(_below(pl, mid)) + _vol(_below(bub, mid)) < need:
                lo = mid
            else:
                hi = mid
        h = (lo + hi) / 2
        parts = [(_below(pl, h), 1.0), (_below(bub, h), 1.0)]
    V = sum(_vol(q) for q, _ in parts)
    xb = sum(_vol(q) * q.center().X for q, _ in parts if _vol(q) > 1e-6) / V
    return xb - cg.X, h, bub.volume / 1000


def waterline_rings(n):
    """waterline for 'n rings showing': in the middle between ring n and ring n + 1 (counted from the tip)"""
    return DIVER_L - (n + 0.5) * RING_PITCH


def model_params(part):
    """the model's inputs replaced by the CAD's numbers"""
    p = {k: v["value"] for k, v in MODEL.INPUTS.items()}
    p.update({k: v["value"] for k, v in MODEL.ASSUMPTIONS.items()})
    out3 = DIVER_L - waterline_rings(3)
    spare3 = _above(part, waterline_rings(3)).volume
    p.update({"vp_ml": part.volume / 1000.0, "cavity_ml": cavity_held().volume / 1000.0,
              "stem_area_mm2": spare3 / out3})        # effective stem area, rings and tip chamfer included
    return p


# ---------------- assembly checks ----------------
def assembly_checks(parts):
    out = {}
    tol = INTER_MACHINE_VARIATION_MM
    d1 = parts["diver_1"]
    # 1. fits (all with objects we do not print), nominal and +-0.15 on the printed side
    for d in (-tol, 0.0, tol):
        c = NECK_BORE_MIN - (BODY_D + d)
        assert c >= 2.5, f"diver in the bottle neck at {d:+.2f}: clearance {c:.2f}"
        c2 = (HOLE_D + d) - SYRINGE_TIP_D
        assert c2 >= 1.5, f"syringe tip in the hole at {d:+.2f}: clearance {c2:.2f}"
    out["neck_clearance_mm"] = round(NECK_BORE_MIN - BODY_D, 2)
    out["syringe_tip_clearance_mm"] = round(HOLE_D - SYRINGE_TIP_D, 2)
    # 2. holes and interfaces on the exported solid
    for n, s in parts.items():
        assert not s.is_inside((0, 0, 0.2)), f"{n}: hole not open at the bed face"
        assert not s.is_inside((0, 0, BOTTOM_H / 2)), f"{n}: hole not through the bottom"
        assert not s.is_inside((0, 0, (BOTTOM_H + ROOF_Z0) / 2)), f"{n}: air space missing"
        assert not s.is_inside((0, 0, ROOF_Z0 + ROOF_H - 0.3)), f"{n}: roof apex not open"
        assert s.is_inside((0, 0, ROOF_Z0 + ROOF_H + 0.3)), f"{n}: no solid over the roof apex"
        assert s.is_inside(((_R + _r) / 2, 0, (BOTTOM_H + ROOF_Z0) / 2)), f"{n}: side wall missing"
        assert s.is_inside(((HOLE_D / 2 + _R) / 2, 0, BOTTOM_H - 1.0)), f"{n}: solid bottom missing"
        for k, z in enumerate(RING_Z, 1):
            assert not s.is_inside((_rs - RING_DEPTH / 2, 0, z)), f"{n}: ring {k} not cut"
            assert s.is_inside((_rs - RING_DEPTH - 0.2, 0, z)), f"{n}: stem core under ring {k}"
        nd = int(n[-1])
        for a in dot_angles(nd):
            x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
            assert not s.is_inside(((_R - DOT_DEPTH / 2) * x, (_R - DOT_DEPTH / 2) * y, DOT_Z)), f"{n}: dot at {a} not cut"
        # count the dots: probe every place a dot can be (1, 2 or 3 dots); exactly n are cut
        cut = 0
        for a in sorted(set(dot_angles(3) + dot_angles(2))):
            x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
            cut += not s.is_inside(((_R - DOT_DEPTH / 2) * x, (_R - DOT_DEPTH / 2) * y, DOT_Z))
        assert cut == nd, f"{n}: {cut} dots cut, want {nd}"
    # walls: side 2.5, roof and shoulder square wall, dot land, wall under the dots, stem core
    out["side_wall_mm"] = round(_R - _r, 2)
    dist = roof_wall(ROOF_Z0)
    assert dist >= ROOF_WALL - 0.01, f"roof-shoulder wall {dist:.2f}"
    out["roof_shoulder_wall_mm"] = round(dist, 2)
    assert (_R - HOLE_D / 2) - DOT_DEPTH >= 1.6, "wall under the dots"
    land = 2 * _R * math.sin(math.radians(DOT_PITCH_DEG) / 2) - DOT_D
    assert land >= 0.6, f"land between dots {land:.2f}"
    out["dot_land_mm"] = round(land, 2)
    up = RING_DEPTH / math.tan(math.radians(RING_UP_DEG)); lo = RING_DEPTH / math.tan(math.radians(RING_LO_DEG))
    ring_w = up + lo
    assert RING_PITCH - ring_w >= 1.2, "land between rings"
    assert RING_Z[0] + ring_w / 2 < DIVER_L - TIP_CHAMFER, "ring 1 runs into the tip chamfer"
    assert RING_Z[-1] - ring_w / 2 > SHOULDER_TOP + 1.0, "ring 5 runs into the shoulder"
    out["ring_width_mm"] = round(ring_w, 2)
    out["stem_core_mm"] = round(STEM_D - 2 * RING_DEPTH, 2)
    assert ROOF_HALF_DEG <= 45.0 and RING_UP_DEG <= 45.0, "overhang over 45°"
    # 3. no posed assembly of printed parts: the three divers never touch each other by design; in the bottle
    # neck one at a time (body 18 in the 21 mm neck)
    # 4. no snap or press fits: nothing to strain-check
    # 5. the mechanism: neutral air; floating upright in every state the booklet shows (righting arm > 0 when tilted)
    p = model_params(d1)
    va_n = MODEL.va_n(p) * 1000.0
    out["va_n_ml"] = round(va_n / 1000, 3)
    Vp = d1.volume
    air = {"neutral_submerged": va_n}
    for n in (1, 2, 3, 4):
        assert waterline_rings(n) > SHOULDER_TOP, "waterline off the stem"
        air[f"rings_{n}"] = RHO_PLA * Vp / RHO_W - _below(d1, waterline_rings(n)).volume   # bubble all under water
    air["big_bubble"] = BIG_AIR_ML * 1000.0
    up = {}
    for k, va in air.items():
        sub = k == "neutral_submerged"
        arms = {th: tilted(d1, va, th, submerged=sub) for th in UPRIGHT_TILTS_DEG}
        for th, (arm, h, vb) in arms.items():
            assert arm >= UPRIGHT_MIN_ARM_MM, f"{k}: tilted {th}°, righting arm {arm:.3f} mm (would not float upright)"
        arm0, h0, vb0 = tilted(d1, va, 0.0, submerged=sub)
        up[k] = {"air_ml": round(vb0, 3), "waterline_z_mm": None if h0 is None else round(h0, 2),
                 "righting_arm_mm": {str(th): round(v[0], 3) for th, v in arms.items()}}
    out["upright"] = up
    out["cg_z_mm"] = round(d1.center().Z, 2)
    wl_big = up["big_bubble"]["waterline_z_mm"]
    # big bubble: the air space is full (the rest of the 5 ml bubbles out), the whole stem and the top of the body show
    held = cavity_held().volume
    assert air["big_bubble"] > held and abs(up["big_bubble"]["air_ml"] * 1000 - held) < 5.0
    assert wl_big < SHOULDER_TOP, "the big-bubble diver does not float with its body out"
    dp_full = P0 * (held - va_n) / va_n
    assert dp_full > MODEL.ASSUMPTIONS["squeeze_912_kpa"]["range"][1], f"a full air space dives at {dp_full:.0f} kPa"
    out["big_bubble_waterline_z_mm"] = wl_big
    out["big_bubble_air_ml"] = round(held / 1000, 2)
    out["big_bubble_dive_kpa"] = round(dp_full, 1)
    out["cavity_full_ml"] = round(p["cavity_ml"], 3)
    # the bubble at 4 rings (the most air the booklet asks for) stays above the solid bottom: no air reaches the hole
    zb = bubble_low(air["rings_4"])
    assert zb > BOTTOM_H + 1.0, f"bubble reaches the hole: {zb:.1f}"
    out["bubble_low_z_4rings_mm"] = round(zb, 2)
    # full of water: sinks in the jug
    assert MODEL.RESULTS["full_net"][1](p) > 1.0
    # jug: a diver fits upright under about 10 cm of water with room to sink
    assert DIVER_L + 15.0 < JUG_WATER_MM
    # small parts: longer than the small-parts cylinder
    assert DIVER_L > SMALL_PARTS_L + 10.0
    # all three divers have the same plastic volume within 0.5 % (the dots differ): same neutral air
    vols = [s.volume for s in parts.values()]
    assert (max(vols) - min(vols)) / min(vols) < 0.005, "divers differ in volume"
    out["volumes_ml"] = {k: round(s.volume / 1000, 3) for k, s in parts.items()}
    # 7. mass sanity: solid grams, >= 10 % headroom under 72 g
    g = sum(s.volume for s in parts.values()) / 1000 * RHO_PLA
    assert g <= 0.9 * 72, f"{g:.1f} g leaves < 10 % headroom"
    out["solid_grams_total"] = round(g, 1)
    return out


# ---------------- A1 mini: native fit; the fits with objects we do not print, named ----------------
def _body_d(parts):
    bb = parts["diver_1"].bounding_box()
    return bb.max.X - bb.min.X


def _hole_d(parts):
    s = parts["diver_1"]
    lo, hi = 0.0, _R
    for _ in range(30):
        mid = (lo + hi) / 2
        if s.is_inside((mid, 0, BOTTOM_H / 2)):
            hi = mid
        else:
            lo = mid
    return 2 * (lo + hi) / 2


A1MINI_FITS = [
    {"name": "body_in_bottle_neck", "native_mm": BODY_D, "meets": "bought: fizzy-drink bottle neck (inside about 21-22 mm)", "measure": _body_d},
    {"name": "syringe_tip_hole", "native_mm": HOLE_D, "meets": "bought: needle-free syringe tip (about 4 mm)", "measure": _hole_d},
]


# ---------------- oracle: the child's procedure on the model ----------------
def oracle(parts, checks):
    d1 = parts["diver_1"]
    p = model_params(d1)
    spare = {n: _above(d1, waterline_rings(n)).volume / 1000 for n in (1, 2, 3, 4)}
    dp = {n: MODEL.dp_sink(p, n) for n in (1, 2, 3)}
    rd = MODEL.rings_drop(p, 5.0, 3)
    va_n = MODEL.va_n(p)
    ml_ring = (spare[3] - spare[2])
    order = sorted((1, 2, 3), key=lambda n: dp[n])
    return {
        "air_start": int(math.floor(va_n)),
        "rings_drop": int(round(rd)),
        "rings_drop_model": round(rd, 2),
        "va_n_ml": round(va_n, 2),
        "vp_ml": round(p["vp_ml"], 3),
        "solid_grams_each": round(p["vp_ml"] * RHO_PLA, 1),
        "cavity_full_ml": round(p["cavity_ml"], 2),
        "stem_area_eff_mm2": round(p["stem_area_mm2"], 2),
        "ml_per_ring": round(ml_ring, 3),
        "spare_ml": {str(n): round(v, 3) for n, v in spare.items()},
        "air_ml_at_rings": {str(n): round(va_n + spare[n], 2) for n in (1, 2, 3)},
        "dp_sink_kpa": {str(n): round(v, 1) for n, v in dp.items()},
        "kpa_per_ring": round(dp[2] - dp[1], 1),
        "first_dive_order_rings": order,
        "first_dive_order_divers": [{3: 1, 2: 2, 1: 3}[n] for n in order],
        "rise_margin_1ring_kpa": round(MODEL.rise_margin(p, 1), 1),
        "rise_margin_0ring_kpa": round(MODEL.rise_margin(p, -0.5), 1),
        "full_net_pull_g": round(p["vp_ml"] * (RHO_PLA - RHO_W), 2),
        "big_bubble_air_ml": checks["big_bubble_air_ml"],
        "big_bubble_body_out_mm": round(SHOULDER_TOP - checks["big_bubble_waterline_z_mm"], 1),
        "big_bubble_dive_kpa": checks["big_bubble_dive_kpa"],
        "upright_righting_arm_mm": {k: v["righting_arm_mm"] for k, v in checks["upright"].items()},
        "printed_g_estimate": checks["solid_grams_total"],
        "printed_h_estimate": round(sum(s.volume for s in parts.values()) / 8.0 / 3600.0 + 0.15, 2),
        "neck_clearance_mm": checks["neck_clearance_mm"],
        "profile_race": ["squeeze slowly", "1-ring diver dives", "2-ring diver dives", "3-ring diver dives (or not, for a soft squeeze)", "let go", "all rise"],
        "profile_full_diver": ["let go in the jug", "sinks", "stays down"],
        "profile_big_bubble": ["let go in the jug", "floats with its body out", "will not dive when squeezed"],
        "evidence_rows": [{"diver": {1: 3, 2: 2, 3: 1}[r], "rings": r, "squeeze_kpa_model": round(dp[r], 1), "order": order.index(r) + 1} for r in (3, 2, 1)],
        "_note": ("Computed by experiments/FL-3/cad/fl_3.py: vp_ml is diver 1's CAD solid volume (the three differ by under "
                  "0.5 % through their dots); spare_ml is the CAD volume above the waterline for n rings showing (between ring n "
                  "and n + 1, counted from the tip); these replace the model's INPUTS and model.py (va_n, dp_sink, rings_drop, "
                  "rise_margin) gives the rest. air_start is va_n rounded down to a whole ml (start low, then add); rings_drop is "
                  "the 5 kPa gentle squeeze on a 3-ring diver, rounded. Upright: the diver tilted 5, 10 and 20 degrees, the bubble "
                  "moved to the top of the tilted air space and the waterline found again; the righting arm (centre of the water "
                  "pushed aside minus the plastic's centre of gravity, across) is positive in every state, from CAD volumes. Grams: solid (100 % "
                  "infill) volume x 1.24 g/cm3; hours at 8 mm3/s + 0.15 h per plate (model estimate, no slicer)."),
    }


def features():
    f = []
    for k, z in enumerate(RING_Z, 1):
        f.append({"part": "diver_1", "feature": f"ring_{k}", "xyz": [_rs, 0, round(z, 2)], "face": "stem side (all round)"})
    for n in (1, 2, 3):
        f.append({"part": "diver_1", "feature": f"waterline_{n}_rings", "xyz": [_rs, 0, round(waterline_rings(n), 2)], "face": "jug water surface, between ring n and n + 1"})
    for nd in (1, 2, 3):
        for i, a in enumerate(dot_angles(nd), 1):
            f.append({"part": f"diver_{nd}", "feature": f"dot_{i}", "xyz": [round(_R * math.cos(math.radians(a)), 2), round(_R * math.sin(math.radians(a)), 2), DOT_Z], "face": "body side, +X (cut 0.8 mm)"})
    f += [
        {"part": "diver_1", "feature": "stem_tip", "xyz": [0, 0, DIVER_L], "face": "+Z top"},
        {"part": "diver_1", "feature": "stem_base", "xyz": [_rs, 0, SHOULDER_TOP], "face": "stem meets shoulder"},
        {"part": "diver_1", "feature": "shoulder", "xyz": [round((_R + _rs) / 2, 2), 0, round((SHOULDER_Z0 + SHOULDER_TOP) / 2, 2)], "face": "45° shoulder"},
        {"part": "diver_1", "feature": "body", "xyz": [_R, 0, round((BOTTOM_H + SHOULDER_Z0) / 2, 2)], "face": "side"},
        {"part": "diver_1", "feature": "air_space", "xyz": [0, 0, round((BOTTOM_H + ROOF_Z0) / 2, 2)], "face": "inside (hidden)"},
        {"part": "diver_1", "feature": "air_space_roof", "xyz": [0, 0, round(ROOF_Z0 + ROOF_H, 2)], "face": "inside (hidden)"},
        {"part": "diver_1", "feature": "solid_bottom", "xyz": [_R, 0, BOTTOM_H / 2], "face": "side, the heavy end"},
        {"part": "diver_1", "feature": "bottom_hole", "xyz": [0, 0, 0], "face": "-Z bottom (syringe tip goes under it)"},
    ]
    return f


def parts_json(bbox):
    rows = []
    for n in (1, 2, 3):
        rows.append({"id": f"diver_{n}", "name": f"diver {n}", "qty": 1, "bbox_mm": bbox[f"diver_{n}"],
                     "min_wall_mm": round(_R - _r, 2), "role": "diver", "load_path": False, "small": False,
                     "marks": [f"{n} dot{'s' if n > 1 else ''} cut into the body (no words)",
                               f"{RINGS} rings cut round the stem, {RING_PITCH:g} mm apart, counted from the tip"],
                     "print_face": "solid bottom on the bed (hole and air space open to the bed side), stem up"})
    return rows


NOTES_ROWS = {f"diver_{n}": [f"diver {n} ({n} dot{'s' if n > 1 else ''}, ring stem)", "1", "standing on its solid bottom, stem up; wall loops 5, sparse infill 100 %"] for n in (1, 2, 3)}
QTY = {f"diver_{n}": 1 for n in (1, 2, 3)}


# ---------------- extra preview view: the side with the dots and rings, marks drawn dark ----------------
import numpy as np  # noqa: E402

FROM_PLUS_X = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)


def add_views(out_dir, size=520):
    import trimesh
    from PIL import Image, ImageDraw
    from cadlib import _view
    for name in QTY:
        stl = os.path.join(out_dir, f"{name}.stl"); png = os.path.join(out_dir, "preview", f"{name}.png")
        mesh = trimesh.load(stl, force="mesh")
        v, f = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=0.5)
        tris = v[f] - mesh.bounds.mean(0)
        R = FROM_PLUS_X
        third = _view(tris, R, size, np.array([0.45, 0.35, 0.82]))
        c = tris.mean(1) + mesh.bounds.mean(0)
        r = np.hypot(c[:, 0], c[:, 1])
        cut = (((r < _R - 0.15) & (r > _R - DOT_DEPTH - 0.05) & (c[:, 2] < BOTTOM_H) & (c[:, 2] > 1.0)) |
               ((r < _rs - 0.1) & (r > _rs - RING_DEPTH - 0.05) & (c[:, 2] > SHOULDER_TOP + 0.5) & (c[:, 2] < DIVER_L - TIP_CHAMFER - 0.1)))
        cut &= c[:, 0] > 0
        v2 = tris @ R.T; xy = v2[:, :, :2]
        lo, hi = xy.reshape(-1, 2).min(0), xy.reshape(-1, 2).max(0)
        k = (size * 0.84) / max((hi - lo).max(), 1e-6); off = (size - (hi - lo) * k) / 2
        pts = (xy - lo) * k + off; pts[:, :, 1] = size - pts[:, :, 1]
        d3 = ImageDraw.Draw(third)
        for i in np.where(cut)[0]:
            d3.polygon([tuple(q) for q in pts[i]], fill=(31, 35, 40))
        base = Image.open(png).convert("RGB")
        if base.width > size * 2 + 20:
            base = base.crop((0, 0, size * 2 + 10, base.height))
        outi = Image.new("RGB", (base.width + size + 10, base.height), "white")
        outi.paste(base, (0, 0)); outi.paste(third, (base.width + 10, base.height - size))
        ImageDraw.Draw(outi).text((base.width + 18, 6), "third view: side +X (dots and rings drawn dark)", fill=(31, 35, 40))
        outi.save(png)


def section_view(part, png, size=520):
    """half section in the XZ plane: the solid bottom, the hole, the air space and its roof"""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (size, size), "white"); d = ImageDraw.Draw(img)
    k = size * 0.9 / DIVER_L
    st = 0.4   # sample the section on a 0.4 mm grid
    for ix in range(-int(_R / st) - 1, int(_R / st) + 2):
        for iz in range(0, int(DIVER_L / st) + 1):
            x, z = ix * st, iz * st
            if part.is_inside((x, 0.001, z)):
                d.rectangle([size / 2 + x * k, size - 20 - (z + st) * k, size / 2 + (x + st) * k, size - 20 - z * k], fill=(224, 161, 0))
    d.text((8, 6), "section through the axis: solid bottom with hole, air space, roof, stem", fill=(31, 35, 40))
    img.save(png)


if __name__ == "__main__":
    import trimesh
    parts = {f"diver_{n}": diver(n) for n in (1, 2, 3)}
    checks = assembly_checks(parts)
    print("assembly checks:", json.dumps(checks, indent=1))
    out = os.path.join(HERE, "out")
    bbox = {}
    for nm, p in parts.items():
        stl = export_part(p, out, nm)
        m = trimesh.load(stl, force="mesh")
        assert m.is_watertight and len(m.split(only_watertight=False)) == 1
        bbox[nm] = [round(float(x), 2) for x in (m.bounds[1] - m.bounds[0])]
        print(f"{nm:8s} {bbox[nm]}  {p.volume / 1000:.3f} cm3  mesh {m.volume / 1000:.3f}")
    orc = oracle(parts, checks)
    json.dump(orc, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(bbox), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump(NOTES_ROWS, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
    json.dump(checks, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1)
    print("oracle:", {k: v for k, v in orc.items() if not k.startswith("_")})
    add_views(out)
    section_view(parts["diver_1"], os.path.join(out, "preview", "diver_1_section.png"))
