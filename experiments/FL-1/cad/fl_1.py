#!/usr/bin/env python3
"""FL-1 A Tornado in a Bottle: the bottle connector (build123d), S / M / L thread variants.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-031): no geometry was taken
from any published tornado tube. The thread is generated here from the neck's published nominal figures.

Attribution (third-party source of figures; NOTICE.md attribution table, research/url_ledger.csv):
  source:   BOSL2, bottlecaps.scad (pco1881_neck, pco1810_neck)
  author:   Revar Desmera and BOSL2 contributors (Copyright (c) 2017-2019 Revar Desmera)
  licence:  BSD 2-Clause, checked at the source (LICENSE file of the master branch, read 2026-11-27 08:49 UTC via
            raw.githubusercontent.com, HTTP 200; no release tag or commit hash was recorded at that read)
  URL:      https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad
  adapted:  the nominal neck figures (below) and the trapezoid thread-profile formula; no code copied. The connector
            geometry itself (bore, ridges, cones, hole, grip) is original and built here in build123d.
  verified at the source 2026-11-27: PCO 1881 thread_od 27.4, pitch 2.70; PCO 1810 thread_od 27.43, pitch 3.18;
  neck_d 26.19 (mm). The other neck figures below were read from the same file by s2a-FL-1.
Run:  .venv/bin/python experiments/FL-1/cad/fl_1.py

The part: a short tube, printed upright (axis vertical, the end below the size letter's foot on the bed: the thread
ridges' steep 40-degree flank must face down, so it is not printed upside down). Each end has an
internal single-start thread for the neck of a common 28 mm drinks bottle, PCO 1881 finish (bought object: we do not
print it). In the middle a solid wall with one HOLE_D hole joins the two halves. The wall's two faces are cones at
CONE_DEG from the axis, so its underside prints without supports and without a flat bridge. A bottle screws in until
the top of its thread meets the cone (the stop); its lip then sits just short of the cone, and the tape wrap on the
thread is the seal (spec 6, 8): two turns of stretchy plastic electrical (PVC) tape, pulled tight (not paper tape).
Why the lip cannot seat on the cone first (judge K, round 1 #7; see lip_seat_check()): between the top of the bottle's
thread (radius NECK_T / 2) and the lip (radius NECK_E / 2) the cavity must narrow by 1.6 mm over the 1.7 mm
(NECK_THREAD_TOP) between them, i.e. a down-facing surface at >= 43.3 deg from the axis, steeper than the 42 deg
print limit asserted below (45 - 3); a flat seat ledge would be a bridge. So the tape stays the seal. Outside: 12 smooth grip lobes and a debossed size letter (M; S or L on the variants).

Fits with an object we do not print (the bottle neck): the connector fits the PCO 1881 neck only (pitch 2.7 mm,
single start). The older, taller PCO 1810 neck (pitch 3.18 mm) is NOT fitted: over its 2.25 turns of thread the pitch
difference adds up to about 1 mm, so it binds; the booklet says "both bottles with the same, common 28 mm fizzy-drink
neck" and the fix box sends a binding connector to "check both bottles have the same neck" first.
"""
import json
import math
import os
import sys

from build123d import (Axis, Cone, Cylinder, Helix, Plane, Polygon, Pos, Vector, extrude, fillet, sweep)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- bought object: the bottle neck, PCO 1881 finish (28 mm drinks bottle) ----------------
# Source: BOSL2, bottlecaps.scad (pco1881_neck, pco1810_neck), Revar Desmera and BOSL2 contributors, BSD 2-Clause,
# https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad (master, read 2026-11-27); nominal figures and the
# thread-profile formula adapted, no code copied (see the module docstring and NOTICE.md).
# Nominal figures from the open-source BOSL2 library (bottlecaps.scad, pco1881_neck: thread_od 27.4, threadbase_d 24.20,
# thread_pitch 2.70, flank_angle 15, turns 650/360, inner_d 21.74, lip_h 1.70, tamper_base_h 11.20; its trapezoid
# thread profile: widths pitch/2 +- depth tan(flank)). Not read from the ISBT drawing and not measured here: a human
# checks one neck with calipers (print_notes, Needs a human).
NECK_T = 27.4            # thread outside diameter "T" (spec: about 27.4)
NECK_E = 24.20           # thread base diameter (root); the lip's outside is this cylinder
NECK_PITCH = 2.70        # single start, right hand
NECK_TURNS = 650 / 360   # length of the bottle's thread
NECK_FLANK_DEG = 15.0    # flank angle to the plane square to the axis
NECK_DEPTH = (NECK_T - NECK_E) / 2
NECK_RIDGE_BASE = NECK_PITCH / 2 + NECK_DEPTH * math.tan(math.radians(NECK_FLANK_DEG))    # axial width at the root
NECK_RIDGE_CREST = NECK_PITCH / 2 - NECK_DEPTH * math.tan(math.radians(NECK_FLANK_DEG))   # axial width at the crest
NECK_LIP_ID = 21.74      # bore of the neck mouth
NECK_FREE_L = 11.20      # lip to the top of the tamper-band bead (the connector's end must stay above it)
NECK_THREAD_TOP = 1.70   # lip to the start of the bottle's thread
NECK_SMALL_T, NECK_LARGE_T = NECK_T - 0.25, NECK_T + 0.10   # smallest / largest neck in the checks: ASSUMED band, not measured, no cited source (print_notes 'Which neck'; Needs a human)
PCO1810_PITCH, PCO1810_T = 3.18, 27.43   # the older, taller 1810 neck (BOSL2 pco1810_neck): not fitted (asserted to bind)

# ---------------- fits (mm, diametral) ----------------
BOUGHT_COMP = 0.15       # +0.15 on any bore that receives a bought object (brief rule)
THREAD_CLEAR = {"S": 0.30, "M": 0.50, "L": 0.70}   # free fit on the thread; S tighter, L looser (0.2 apart: bottle brands vary)
MACHINE_VAR = 0.15       # +-0.15 printer variation applied in the checks
RIDGE_H = 0.9            # radial height of the connector's thread ridge
RIDGE_CREST = 0.3        # axial width of the ridge's flat crest (1.5 layers at 0.2 mm)
FLANK_LOW_DEG = 40.0     # down-facing flank, degrees from vertical (overhang <= 45 with margin)
FLANK_UP_DEG = 75.0      # up-facing flank, degrees from vertical (no overhang limit)
RIDGE_EMBED = 0.3        # flanks continued into the wall so the union is one clean body
RIDGE_END_GAP = 0.3      # axial gap between the ridge band's end and the cone (and the band's top in the stop check)
LEAD_IN = 0.8            # radial size of the mouth chamfer at FLANK_LOW_DEG (first-layer chamfer + lead-in)
RIDGE_START = 1.3        # first ridge starts this far in from the mouth (above the lead-in chamfer)
HALF_L = 8.5             # thread bore depth from each mouth to the start of the cone
CONE_DEG = 40.0          # middle-wall cones, degrees from the axis (overhang <= 45 with margin)
HOLE_D = 10.0            # THE hole: the lever for the flow (expected.md, spec 13). Named once, used everywhere
HOLE_L = 2.0             # straight length of the hole between the two cones
BOOL_EPS = 0.01          # overlap of the hole cylinder into the cones (clean boolean; no effect on the size)

# ---------------- outside ----------------
GRIP_R0, GRIP_A, GRIP_N = 17.4, 0.6, 12   # lobed grip: r = R0 + A cos(N theta), outside 36 mm
BOT_CHAMFER = 0.6        # radial, bottom outer edge, at FLANK_LOW_DEG
TOP_FILLET = 1.5         # top outer edge rounded (child holds it)
MIN_WALL = 2.0           # load-bearing wall under the thread (1 kg of water hangs from it)
MARK_H, MARK_D = 5.0, 0.6   # size letter: cap height and minimum depth (cut into the grip, mid-height)
LETTER_PLANE_OFF = 0.5   # the letter's sketch plane sits this far outside the grip's largest radius

T = math.tan


def r_root(v):
    """radius of the connector's thread groove (the bore) for variant v."""
    return (NECK_T + THREAD_CLEAR[v] + BOUGHT_COMP) / 2


def r_crest(v):
    return r_root(v) - RIDGE_H


def cone_h(v):
    return (r_root(v) - HOLE_D / 2) / T(math.radians(CONE_DEG))


def height(v):
    return 2 * (HALF_L + cone_h(v)) + HOLE_L


def ridge_dims():
    dz_low = RIDGE_H / T(math.radians(FLANK_LOW_DEG))
    dz_up = RIDGE_H / T(math.radians(FLANK_UP_DEG))
    return dz_low, dz_up, dz_low + RIDGE_CREST + dz_up


def ridge_profile_rz(v, grow=0.0, embed=0.0):
    """connector ridge in the axial section (r, z), z from the ridge's lowest point at the bore. grow > 0 = printed
    fatter. embed > 0 continues both flanks into the wall (no vertex on the bore surface: a clean boolean union)."""
    dz_low, dz_up, base = ridge_dims()
    rc = r_crest(v) - grow
    kl, ku = dz_low / RIDGE_H, dz_up / RIDGE_H
    return [(r_root(v) + embed, -grow - embed * kl), (rc, dz_low - grow), (rc, dz_low + RIDGE_CREST + grow),
            (r_root(v) + embed, base + grow + embed * ku)]


def ridge(v, z0, length):
    """one helical ridge, right hand, from z0 over `length` (the ridge's lowest point)."""
    _, _, base = ridge_dims()
    helix = Helix(NECK_PITCH, length, r_root(v))
    pts = ridge_profile_rz(v, embed=RIDGE_EMBED)
    prof = Plane.XZ * Polygon(*[(r, z) for r, z in pts], align=None)
    s = sweep(prof, path=helix, is_frenet=True)
    return Pos(0, 0, z0) * s


def grip_outline():
    n = 240
    return [((GRIP_R0 + GRIP_A * math.cos(GRIP_N * 2 * math.pi * i / n)) * math.cos(2 * math.pi * i / n),
             (GRIP_R0 + GRIP_A * math.cos(GRIP_N * 2 * math.pi * i / n)) * math.sin(2 * math.pi * i / n)) for i in range(n)]


def connector(v="M"):
    H = height(v)
    rmax = GRIP_R0 + GRIP_A
    body = extrude(Polygon(*grip_outline(), align=None), amount=H)
    ch_h = BOT_CHAMFER / T(math.radians(FLANK_LOW_DEG))
    env = Cone(rmax - BOT_CHAMFER, rmax, ch_h, align=None) + Pos(0, 0, ch_h) * Cylinder(rmax, H - ch_h, align=None)
    env = fillet(env.edges().sort_by(Axis.Z)[-1], TOP_FILLET)
    body = body & env
    rr, hc = r_root(v), cone_h(v)
    li_h = LEAD_IN / T(math.radians(FLANK_LOW_DEG))
    cav = (Cylinder(rr, HALF_L, align=None)
           + Cone(rr + LEAD_IN, rr, li_h, align=None)
           + Pos(0, 0, HALF_L) * Cone(rr, HOLE_D / 2, hc, align=None)
           + Pos(0, 0, HALF_L + hc - BOOL_EPS) * Cylinder(HOLE_D / 2, HOLE_L + 2 * BOOL_EPS, align=None))
    top = Pos(0, 0, H) * (cav.mirror(Plane.XY))   # cavities are solids of revolution: mirroring them is exact
    body = body - cav - top
    _, _, base = ridge_dims()
    L = HALF_L - RIDGE_START - base - RIDGE_END_GAP      # the ridge ends before the cone starts
    for z0 in (RIDGE_START, H - HALF_L + RIDGE_END_GAP):
        body = body + ridge(v, z0, L)
    # size letter, debossed into the grip at mid-height (always >= MARK_D deep, deeper on the lobes)
    pl = Plane(origin=(0, -(rmax + LETTER_PLANE_OFF), H / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    depth = (rmax + LETTER_PLANE_OFF) - (GRIP_R0 - GRIP_A - MARK_D)
    letter = extrude(pl * stroke_text(v, height=MARK_H), amount=-depth)
    body = body - letter
    return body


# ---------------- checks ----------------
def _neck_ridge_rz(t_d, e_d=NECK_E):
    """bottle ridge in the axial section (r, z), centred on z = 0."""
    return [(e_d / 2 - 0.5, -NECK_RIDGE_BASE / 2), (e_d / 2, -NECK_RIDGE_BASE / 2), (t_d / 2, -NECK_RIDGE_CREST / 2),
            (t_d / 2, NECK_RIDGE_CREST / 2), (e_d / 2, NECK_RIDGE_BASE / 2), (e_d / 2 - 0.5, NECK_RIDGE_BASE / 2)]


def thread_section(v, grow, t_d, pitch=NECK_PITCH, turns=3):
    """Equal-lead helices meet exactly as their axial sections do, so the fit is checked in 2D (r, z).
    Returns (axial play mm, radial clearance at the bottle crest, radial clearance at the bottle root, overlap at best
    position mm2). grow: printed ridge fatter (+) or thinner (-), radius; the groove root moves the other way."""
    from shapely.geometry import Polygon as SP
    from shapely.ops import unary_union
    nut = unary_union([SP([(r, z + k * NECK_PITCH) for r, z in ridge_profile_rz(v, grow)]) for k in range(-1, turns + 1)])
    best, free = None, []
    steps = 270
    for i in range(steps):
        s = NECK_PITCH * i / steps
        bot = unary_union([SP([(r, z + s + k * pitch) for r, z in _neck_ridge_rz(t_d)]) for k in range(turns)])
        a = nut.intersection(bot).area
        if a < 1e-6:
            free.append(s)
        best = a if best is None else min(best, a)
    play = (len(free) / steps) * NECK_PITCH if free else 0.0
    crest_gap = (r_root(v) - grow) - t_d / 2
    root_gap = (r_crest(v) - grow) - NECK_E / 2
    return play, crest_gap, root_gap, best


def stop(v, td=NECK_T):
    """How far the bottle screws in (lip depth from the connector's mouth) and what stops it: the top of the bottle's
    thread on the cone, the lip on the cone, or the connector's end on the tamper bead."""
    tc = T(math.radians(CONE_DEG))
    cand = {"thread on the cone": HALF_L + (r_root(v) - td / 2) / tc + NECK_THREAD_TOP,
            "lip on the cone": HALF_L + (r_root(v) - NECK_E / 2) / tc,
            "tamper bead": NECK_FREE_L}
    by = min(cand, key=cand.get)
    lip = cand[by]
    _, _, base = ridge_dims()
    ridge_top = HALF_L - RIDGE_END_GAP                         # highest point of the connector's ridge band
    th_hi = lip - NECK_THREAD_TOP                              # bottle thread band in connector z
    th_lo = th_hi - NECK_TURNS * NECK_PITCH - NECK_RIDGE_BASE
    engaged = NECK_TURNS * max(0.0, min(th_hi, ridge_top) - max(th_lo, RIDGE_START)) / (th_hi - th_lo)
    return {"lip_depth_mm": round(lip, 2), "by": by, "lip_gap_mm": round(cand["lip on the cone"] - lip, 2),
            "engaged_turns": round(engaged, 2), "lip_to_hole_mm": round(HALF_L + cone_h(v) - lip, 2)}


def lip_seat_check():
    """Can the bottle's lip touch the cone before the top of its thread does (judge K r1 #7)? The cavity must go from
    radius >= NECK_T / 2 (thread top, free) to <= NECK_E / 2 (lip, contact) within NECK_THREAD_TOP axially. Returns the
    smallest wall angle from the axis that needs, and the largest the down-facing (bottom-half) cone may have."""
    need = math.degrees(math.atan(((NECK_T - NECK_E) / 2) / NECK_THREAD_TOP))
    allowed = 45 - 3
    return {"needed_deg_from_axis": round(need, 1), "allowed_deg": allowed, "possible": need <= allowed}


def assembly_checks():
    out = {}
    ls = lip_seat_check()
    assert not ls["possible"] or CONE_DEG >= ls["needed_deg_from_axis"], "the lip could seat on the cone: revisit the seal"
    out["lip seat on the cone before the thread (K r1 #7)"] = ls
    dz_low, dz_up, base = ridge_dims()
    # print rules on the parameters
    assert FLANK_LOW_DEG <= 45 - 3 and CONE_DEG <= 45 - 3, "down-facing surfaces stay under 45 deg from vertical"
    assert base < NECK_PITCH - 0.3, "ridge turns do not touch each other"
    for v in THREAD_CLEAR:
        # 1 mating pair: connector thread on the PCO 1881 neck, nominal and +-0.15, smallest and largest neck.
        #   M and L screw on at every corner; S (the tighter one) at a nominal printer, and is allowed to be tight at the
        #   worst corner (fat print and the largest neck): that is what S is for.
        for g in (-MACHINE_VAR / 2, 0.0, MACHINE_VAR / 2):        # radius: the bore prints 0.15 small / large (diametral)
            for td in (NECK_SMALL_T, NECK_T, NECK_LARGE_T):
                play, cg, rg, ov = thread_section(v, g, td)
                need = 0.2 if (v != "S" or g <= 0) else 0.1
                assert play >= need, f"{v} grow {g} T {td}: the neck does not screw in (axial play {play:.2f})"
                assert cg > 0.0 and rg > 0.0, f"{v} grow {g} T {td}: radial contact (crest {cg:.2f}, root {rg:.2f})"
                engage = td / 2 - (r_crest(v) - g)
                assert engage >= 0.25, f"{v} grow {g} T {td}: thread engagement {engage:.2f} < 0.25 mm"
        play, cg, rg, _ = thread_section(v, 0.0, NECK_T)
        out[f"{v}: bore {2 * r_root(v):.2f}, crest dia {2 * r_crest(v):.2f}, axial play / radial crest / root mm"] = (
            round(play, 2), round(cg, 3), round(rg, 3))
        out[f"{v}: thread engagement mm (nominal neck)"] = round(NECK_T / 2 - r_crest(v), 3)
        # walls under the thread groove (lobe valleys)
        assert GRIP_R0 - GRIP_A - r_root(v) - MACHINE_VAR / 2 >= MIN_WALL, f"{v}: wall under the thread < {MIN_WALL}"
        # the neck body passes the ridge crests; the bottle stops on the cone before the end meets the tamper bead
        assert r_crest(v) - MACHINE_VAR / 2 > NECK_E / 2 + 0.2
        for td in (NECK_SMALL_T, NECK_T, NECK_LARGE_T):
            st = stop(v, td)
            assert st["by"] != "tamper bead", f"{v} T {td}: the connector's end meets the tamper bead first"
            assert st["lip_gap_mm"] <= 0.6, f"{v} T {td}: lip {st['lip_gap_mm']} mm short of the cone"
            assert st["engaged_turns"] >= 1.2, f"{v} T {td}: only {st['engaged_turns']} turns of thread engaged"
        st = stop(v)
        assert NECK_LIP_ID > HOLE_D, "the hole is smaller than the neck: the hole sets the flow, not the neck"
        out[f"{v}: bottle stop (nominal neck)"] = st
        # 6 household item: the PCO 1810 neck does not fit (pitch 3.18): binds within its thread length
        play1810, _, _, _ = thread_section(v, 0.0, PCO1810_T, pitch=PCO1810_PITCH, turns=3)
        assert play1810 < 0.05, f"{v}: a 1810 neck would screw in (play {play1810:.2f}); booklet says PCO 1881 only"
        out["PCO 1810 neck (pitch 3.18) screws in"] = False
    # 2 holes and interfaces on the exported solid
    for v in THREAD_CLEAR:
        c = connector(v)
        H = height(v)
        bb = c.bounding_box()
        assert abs(bb.size.Z - H) < 0.05 and bb.size.X <= 2 * (GRIP_R0 + GRIP_A) + 0.05
        mid = HALF_L + cone_h(v) + HOLE_L / 2
        assert not c.is_inside(Vector(0, 0, mid)), "the hole is open"
        assert c.is_inside(Vector(HOLE_D / 2 + 0.5, 0, mid)), "solid wall round the hole"
        assert not c.is_inside(Vector(HOLE_D / 2 - 0.3, 0, mid)), "hole diameter at least HOLE_D - 0.6"
        for z in (HALF_L / 2, H - HALF_L / 2):
            assert not c.is_inside(Vector(0, 0, z)) and not c.is_inside(Vector(r_crest(v) - 0.2, 0, z)), "bore open"
            assert c.is_inside(Vector(r_root(v) + 0.5, 0, z)), "wall solid behind the thread"
        assert c.is_valid and len(c.solids()) == 1, f"{v}: one solid"
        for zlo, zhi in ((RIDGE_START, HALF_L - RIDGE_END_GAP), (H - HALF_L + RIDGE_END_GAP, H - RIDGE_START)):
            hits = [z / 20 for z in range(int(zlo * 20), int(zhi * 20)) if c.is_inside(Vector(r_crest(v) + 0.3, 0, z / 20))]
            assert len(hits) >= 2, f"{v}: thread ridges missing on the exported solid ({zlo:.1f}-{zhi:.1f})"
        out[f"{v}: size mm"] = (round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2))
        out[f"{v}: volume cm3"] = round(c.volume / 1000, 2)
    # 3 posed assembly: two bottles, one each end; nothing moves, so the posed check is the thread section above,
    #   plus the two lips stay apart (the hole between them)
    assert HOLE_L + 2 * min(cone_h(v) for v in THREAD_CLEAR) > 5.0
    # 4 snap fits: none. Screwed by hand; unscrews by hand (anticlockwise, looking at the connector's mouth).
    # 5 the mechanism: the hole is the only way between the bottles; oracle() runs the model with HOLE_D
    # 7 mass sanity (after cad_check.py has written check_mesh.json)
    cm = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cm):
        d = json.load(open(cm))
        for p in d["parts"]:
            nm = os.path.basename(p["file"])[:-4]
            v = nm.split("_")[-1]
            vol = connector(v).volume / 1000
            assert p["est_grams"] >= 0.25 * vol * 1.24, f"{nm}: estimate {p['est_grams']} g below 0.25 x solid mass"
        assert d["summary"]["total_grams"] <= 0.9 * 72, "10 % headroom under 72 g"
        out["mass sanity"] = "ok"
    return out


def oracle():
    """Every contract measurement, from the episode's model (experiments/FL-1/model.py) run as tools/expect.py runs it,
    with the hole taken from this CAD (HOLE_D) instead of the planned value."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import expect as EX
    mod = EX.load_model("FL-1")
    p0 = EX.nominal_params(mod)
    planned_hole = p0["hole_d_mm"]
    p0["hole_d_mm"] = HOLE_D
    ranges = {k: v["range"] for k, v in mod.ASSUMPTIONS.items()}
    seed, n = 20261126, 2000            # tools/expect.py report() defaults
    res = {}
    for i, (rk, (label, fn, unit)) in enumerate(mod.RESULTS.items()):
        res[rk] = (fn(p0), EX.run_noisy(fn, p0, ranges, n, seed + i))
    o = {"t_swirl_p05": round(res["T_swirl"][1]["p05"], 1), "t_swirl_p95": round(res["T_swirl"][1]["p95"], 1),
         "t_noswirl_p05": round(res["T_noswirl"][1]["p05"], 1),
         "t_noswirl_p95": round(res["T_noswirl"][1]["p95"], 1),
         "t_swirl_nominal": round(res["T_swirl"][0], 1), "t_noswirl_nominal": round(res["T_noswirl"][0], 1),
         "ratio_nominal": round(res["ratio"][0], 2), "ratio_p05": round(res["ratio"][1]["p05"], 2),
         "hole_d_mm": HOLE_D, "hole_d_planned_mm": planned_hole,
         "lip_to_hole_mm": {v: stop(v)["lip_to_hole_mm"] for v in THREAD_CLEAR},
         "profile_no_swirl": ["flip", "glug", "glug", "may stop", "empty or 120+"],
         "profile_swirl": ["flip", "5 circles", "hold still", "tornado forms", "pours without stopping", "empty"],
         "_note": ("seconds for about 1 litre; model estimate (model.py, seed 20261126, 2000 runs, 5th-95th percentile over the "
                   "assumed ranges), hole from fl_1.HOLE_D. h_end_m is kept from model.py: it is mostly the bottle's shoulder "
                   "and neck, which the CAD does not define; the connector's own lip-to-hole length is given per variant. "
                   "Not bench-tested.")}
    return o


def features(v="M"):
    H = height(v)
    rmax = GRIP_R0 + GRIP_A
    mid = HALF_L + cone_h(v) + HOLE_L / 2
    seat = stop(v)["lip_depth_mm"]
    f = [("hole", (0, 0, mid), "axis, middle wall"), ("mouth_bottom", (0, 0, 0), "bed face, bottle 1 goes in here"),
         ("mouth_top", (0, 0, H), "top face, bottle 2 goes in here"), ("thread_bottom", (r_root(v), 0, HALF_L / 2), "inside"),
         ("thread_top", (r_root(v), 0, H - HALF_L / 2), "inside"), ("bottle_lip_bottom", (NECK_E / 2, 0, seat), "inside, at the stop"),
         ("bottle_lip_top", (NECK_E / 2, 0, H - seat), "inside, at the stop"), ("size_letter", (0, -(GRIP_R0 + GRIP_A), H / 2), "outside -Y"),
         ("grip", (rmax, 0, H / 2), "outside lobes"), ("middle_wall", (HOLE_D / 2 + 3, 0, mid), "solid round the hole")]
    return [{"part": f"connector_{v}", "feature": k, "xyz": [round(c, 2) for c in p], "face": face} for k, p, face in f]


if __name__ == "__main__":
    chk = assembly_checks()
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    out = os.path.join(HERE, "out")
    for v in ("M", "S", "L"):
        p = connector(v)
        export_part(p, out, f"connector_{v}")
        bb = p.bounding_box()
        print(f"connector_{v}: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f}")
    o = oracle()
    json.dump(o, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    print("oracle:", {k: o[k] for k in ("t_swirl_p05", "t_swirl_p95", "t_noswirl_p05")})
    json.dump(sum((features(v) for v in ("M", "S", "L")), []), open(os.path.join(HERE, "features.json"), "w"), indent=1)
