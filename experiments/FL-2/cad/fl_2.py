#!/usr/bin/env python3
"""FL-2 Float, Sink or Hover?: parametric parts (build123d).

A closed-bottom tube with a cut ml scale, a closed-top cap that slides over it (its lower edge is the read line), two
coin pods (sealed by the adult) and their two lids. The child changes only the outside size of the sealed tube (the
cap slid in or out); the weight stays the same (the same two pods every time).

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-149): no outside geometry.
Run:  .venv/bin/python experiments/FL-2/cad/fl_2.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json.

The scale is calibrated on the CAD: the outside size (volume) of the closed tube is measured on the posed solids (the
union of the tube's and the cap's outer shapes) with the cap fully in and with the cap pulled out; every 2 ml mark is
then cut at the height where the cap's lower edge gives that volume, and the top mark is checked again on a posed
solid. The numbers the adult is told to expect (oracle.json) are computed from these volumes and from the episode's
expected-result model (experiments/FL-2/model.py): nothing is typed twice.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import (Align, Box, Cylinder, Plane, Pos, Rot, extrude, chamfer, Axis)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
# Fit classes (rule 25, diametral): press -0.05..+0.10, location +0.15..+0.25, free / sliding +0.35..+0.50,
# +0.15 on any bore that receives a bought object. INTER_MACHINE_VARIATION_MM is the +-0.15 printer spread.
INTER_MACHINE_VARIATION_MM = 0.15
# tube (prints standing on its floor, open end up)
TUBE_OD = 46.0            # outside of the tube: the cap slides over it; sets ml per mm of cap travel
TUBE_H = 75.0             # overall tube height, floor included
TUBE_WALL = 2.0           # side wall, printed as 5 wall loops (all perimeters, water-tight; print notes)
TUBE_FLOOR = 2.0          # floor, 10 solid layers at 0.20 mm
SCALE_PAD = 0.6           # extra wall inside, behind the scale strip, so 2.0 mm stays under every cut mark
SCALE_PAD_HALF_DEG = 28.0 # half-angle of that inner pad (covers the strip, +-23 deg, with margin)
TUBE_LEAD = 0.6           # lead-in chamfer on the tube's top outer edge (the edge that enters the cap bore)
BED_CHAMFER = 0.4         # first-layer chamfer on bed-face outer edges (elephant foot)
# cap (prints standing on its closed top, open end up)
CAP_OD = 50.4             # outside of the cap
CAP_H = 40.0              # overall cap height, top included
CAP_TOP = 2.4             # closed top, 12 solid layers; the size letter is cut 0.6 into it
CAP_FREE = {"S": 0.35, "M": 0.45, "L": 0.55}   # free / sliding diametral clearance over TUBE_OD (one 0.10 step apart)
CAP_BORE = {k: TUBE_OD + v for k, v in CAP_FREE.items()}   # 46.35 / 46.45 / 46.55: the S / M / L caps
CAP_LEAD = 0.6            # lead-in chamfer on the cap bore's mouth (the read edge's inside; the outside edge stays sharp)
CAP_MIN_OVERLAP = 13.0    # the cap never comes out further than this overlap on the tube (top mark is checked against it)
TAPE_T = (0.04, 0.13)     # household tape thickness, clear tape .. masking tape (shim fit, bought object)
# scale (cut into the tube; never raised: the cap slides over it)
MARK_DEPTH = 0.6          # every mark and number cut 0.6 deep (rule: >= 0.6)
MARK_T = 0.6              # height of a tick groove (3 layers); 2 ml = about 1.2 mm, so 0.6 mm of land between ticks
MARK_STEP_ML = 2          # a tick every 2 ml
NUM_STEP_ML = 10          # a number every 10 ml
SCALE_LO_ML, SCALE_HI_ML = 140, 180   # numbers from 140 to 180; 180 is the long top mark
TICK_SHORT, TICK_LONG, TICK_TOP = 3.0, 6.0, 8.4    # tick lengths along the surface (top mark longest)
NUM_H = 4.0               # number height (rule: >= 3 mm)
NUM_X0 = 9.2              # numbers start 9.2 mm after the tick start (clear of the long ticks and the top mark)
STRIP_Y0 = -9.0           # scale strip starts here (tube at +X faces the reader; strip centred on +X)
# pods (print standing on the floor, open end up) and lids (print flange down)
POD_OD = 36.0             # larger than the 31.7 mm small-parts cylinder, with or without its wrapping
POD_WALL = 1.2            # pod side wall (not load-bearing: coins sit loose; cling film and tape wrap it)
POD_BORE = POD_OD - 2 * POD_WALL   # 33.6: coin bore (bought object: coins up to COIN_MAX_D + clearance)
POD_H = 28.0              # overall pod height
POD_FLOOR = 1.8           # pod floor; the pod number is cut 0.6 into its outer (bed) face
POD_LEAD = 0.4            # lead-in chamfer on the pod rim's inner edge (the lid plug enters it)
LID_GLUE_GAP = 0.40       # glue fit (free class): diametral gap the white glue ring fills (adjustable feature: the glue)
LID_PLUG_D = POD_BORE - LID_GLUE_GAP   # 33.3 plug
LID_PLUG_H = 2.4          # plug depth into the pod bore
LID_FLANGE = 1.6          # flange (sits on the pod rim), Ø POD_OD
LID_PLUG_WALL = 1.6       # the plug is a ring (lighter); its hollow opens into the pod
LID_LEAD = 0.4            # chamfer on the plug's top edge (the edge that enters the pod bore)
POD_NUM_H = 8.0           # pod number cut into the pod's bottom face
SIZE_LETTER_H = 8.0       # S / M / L cut into the cap's top
EDGE_PICK = 0.1           # selects the bore's circular edge (shorter than the outer one) for a chamfer; not a fit
SMALL_PARTS_D = 31.7      # small-parts test cylinder (inside diameter, mm)
COIN_MAX_D = 32.0         # largest coin the pod bore takes (+1.6 clearance)
COIN_REF = {"name": "20 cent euro coin", "d": 22.25, "t": 2.14, "g": 5.74}   # lightest coin per mm of stack that still fits the weight (asserted)
WATER_DEPTH = 150.0       # sink or plastic bowl, about 15 cm (spec §8)
SINK_TIME_S = 15          # the child counts to 15 before calling it


# ---------------- the expected-result model (physics and its assumption ranges; not retyped here) ----------------
def _model():
    spec = importlib.util.spec_from_file_location("fl2_model", os.path.join(HERE, "..", "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = _model()
RHO = MODEL.INPUTS["rho"]["value"]


# ---------------- solids ----------------
def tube_outer():
    """outside shape of the tube (filled): the volume the tube's outside pushes aside, before the marks"""
    s = Cylinder(TUBE_OD / 2, TUBE_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = chamfer(s.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    s = chamfer(s.edges().group_by(Axis.Z)[-1], TUBE_LEAD)
    return s


def cap_outer():
    """outside shape of the cap (filled), in use orientation: top at z = CAP_H, read edge at z = 0"""
    s = Cylinder(CAP_OD / 2, CAP_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = chamfer(s.edges().group_by(Axis.Z)[-1], BED_CHAMFER)   # the top is on the bed when printed
    return s


def ring(r_out, r_in, z0, h):
    return (Pos(0, 0, z0) * Cylinder(r_out, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
            - Pos(0, 0, z0 - 1) * Cylinder(r_in, h + 2, align=(Align.CENTER, Align.CENTER, Align.MIN)))


def mark_heights(cal):
    """{ml: z of the tick centre on the tube} from the CAD calibration (cap edge height -> outside volume)"""
    z_in, v_in, slope = cal["edge_z_in"], cal["v_in_ml"], cal["ml_per_mm"]
    return {v: z_in + (v - v_in) / slope for v in range(SCALE_LO_ML, SCALE_HI_ML + 1, MARK_STEP_ML)}


def scale_cuts(cal):
    """the ticks and numbers as one solid to cut from the tube (all exactly MARK_DEPTH deep, radially)"""
    R = TUBE_OD / 2
    shell = ring(R + 1.0, R - MARK_DEPTH, 0.0, TUBE_H)
    cuts = None
    for v, z in mark_heights(cal).items():
        top = v == SCALE_HI_ML
        L = TICK_TOP if top else (TICK_LONG if v % NUM_STEP_ML == 0 else TICK_SHORT)
        t = Pos(R, STRIP_Y0 + L / 2, z) * Box(4.0, L, MARK_T)
        cuts = t if cuts is None else cuts + t
        if v % NUM_STEP_ML == 0:
            sk = stroke_text(str(v), height=NUM_H, align=(Align.MIN, Align.CENTER))
            pl = Plane(origin=(R + 1.0, STRIP_Y0 + NUM_X0, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
            cuts = cuts + extrude(pl * sk, amount=-4.0)
    return cuts & shell


def tube(cal):
    s = tube_outer()
    bore = Pos(0, 0, TUBE_FLOOR) * Cylinder(TUBE_OD / 2 - TUBE_WALL, TUBE_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    R_in = TUBE_OD / 2 - TUBE_WALL
    # inner pad behind the scale: a ring sector SCALE_PAD thick, +-SCALE_PAD_HALF_DEG round +X
    pad = ring(R_in + 0.1, R_in - SCALE_PAD, TUBE_FLOOR - 0.1, TUBE_H - TUBE_FLOOR + 0.1)
    w = 2 * (R_in + 1) * math.sin(math.radians(SCALE_PAD_HALF_DEG))
    pad = pad & (Pos((R_in + 2) / 2, 0, TUBE_H / 2) * Box(R_in + 2, w, TUBE_H + 2))
    pad = pad - Pos(0, 0, TUBE_H) * Box(TUBE_OD, TUBE_OD, 2 * TUBE_LEAD)   # stays below the lead-in at the top
    s = s - bore + pad
    return s - scale_cuts(cal)


def cap(size="M", in_use=False):
    """closed-top cap; in_use: read edge at z = 0, top up. Print orientation: top on the bed (rotated 180 about X)."""
    s = cap_outer()
    bore_d = CAP_BORE[size]
    bore = Pos(0, 0, -1) * Cylinder(bore_d / 2, CAP_H - CAP_TOP + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = s - bore
    s = chamfer([e for e in s.edges().group_by(Axis.Z)[0] if e.length < math.pi * (bore_d + EDGE_PICK)], CAP_LEAD)
    # size letter cut into the top, readable from above in use
    sk = stroke_text(size, height=SIZE_LETTER_H)
    s = s - extrude(Plane.XY.offset(CAP_H) * sk, amount=-MARK_DEPTH)
    if in_use:
        return s
    return Pos(0, 0, CAP_H) * Rot(180, 0, 0) * s


def pod(n):
    """coin pod; prints on its floor; the number n is cut into the outer bottom face (bed face), readable from below"""
    s = Cylinder(POD_OD / 2, POD_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = chamfer(s.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    s = s - Pos(0, 0, POD_FLOOR) * Cylinder(POD_BORE / 2, POD_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s = chamfer([e for e in s.edges().group_by(Axis.Z)[-1] if e.length < math.pi * (POD_BORE + EDGE_PICK)], POD_LEAD)
    sk = stroke_text(str(n), height=POD_NUM_H)
    # seen from below (looking up +Z) the text must read correctly: mirror it by cutting on a plane facing -Z
    pl = Plane(origin=(0, 0, 0), x_dir=(-1, 0, 0), z_dir=(0, 0, -1))
    s = s - extrude(pl * sk, amount=-MARK_DEPTH)
    return s


def lid():
    """lid: flange on the bed, plug up"""
    f = Cylinder(POD_OD / 2, LID_FLANGE, align=(Align.CENTER, Align.CENTER, Align.MIN))
    f = chamfer(f.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    p = Pos(0, 0, LID_FLANGE) * Cylinder(LID_PLUG_D / 2, LID_PLUG_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    p = chamfer(p.edges().group_by(Axis.Z)[-1], LID_LEAD)
    p = p - Pos(0, 0, LID_FLANGE) * Cylinder(LID_PLUG_D / 2 - LID_PLUG_WALL, LID_PLUG_H + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return f + p


# ---------------- calibration and posed assembly ----------------
def edge_z(pull_mm):
    """height of the cap's read edge above the tube's bed face, cap pulled out pull_mm from fully in"""
    return TUBE_H - (CAP_H - CAP_TOP) + pull_mm


def envelope_ml(pull_mm, tube_solid=None):
    """outside volume (ml) of the closed tube with the cap pulled out pull_mm: union of the outer shapes"""
    filled = tube_outer() if tube_solid is None else (tube_solid + Pos(0, 0, TUBE_FLOOR) * Cylinder(
        TUBE_OD / 2 - TUBE_WALL, TUBE_H - TUBE_FLOOR, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    env = filled + Pos(0, 0, edge_z(pull_mm)) * cap_outer()
    return env.volume / 1000.0


def calibrate():
    """scale calibration from two posed envelopes (no marks yet): cap fully in, and pulled out 20 mm"""
    v0, v1 = envelope_ml(0.0), envelope_ml(20.0)
    return {"edge_z_in": edge_z(0.0), "v_in_ml": v0, "ml_per_mm": (v1 - v0) / 20.0}


def pull_for(cal, ml):
    return (ml - cal["v_in_ml"]) / cal["ml_per_mm"]


def assembly_checks(cal=None, parts=None):
    cal = cal or calibrate()
    out = {}
    t = parts["tube"] if parts else tube(cal)
    tol = INTER_MACHINE_VARIATION_MM
    # 1. mating pairs at nominal and +-0.15 (diametral clearances)
    for k, b in CAP_BORE.items():
        for d in (-tol, 0.0, tol):
            c = (b + d) - TUBE_OD
            assert c > 0.15, f"cap {k} at {d:+.2f}: clearance {c:.2f}"
    assert CAP_FREE["M"] >= 0.35 and CAP_FREE["M"] <= 0.50, "M cap is not in the free / sliding class"
    assert abs(CAP_BORE["M"] - CAP_BORE["S"] - 0.10) < 1e-9 and abs(CAP_BORE["L"] - CAP_BORE["M"] - 0.10) < 1e-9
    # tape shim (one turn round the tube under the cap edge): the loosest M cap still slides with the thickest tape
    for tt in TAPE_T:
        c = CAP_BORE["M"] + tol - (TUBE_OD + 2 * tt)
        assert c > 0.0, f"tape shim {tt}: cap cannot slide on"
    out["tape_shim_takes_up_mm"] = [round(2 * TAPE_T[0], 2), round(2 * TAPE_T[1], 2)]
    # pods slide into the tube freely (wrapped: cling film and one turn of tape, about 0.3 mm on the diameter)
    tube_id_min = TUBE_OD - 2 * TUBE_WALL - 2 * SCALE_PAD - tol
    assert tube_id_min - (POD_OD + 0.3 + tol) > 3.0, "wrapped pod does not drop freely into the tube"
    assert 2 * POD_H + LID_FLANGE * 2 <= TUBE_H - TUBE_FLOOR - 5.0, "two pods with lids do not fit below the tube's top"
    # lid plug in pod bore (glue gap) at +-0.15
    for d in (-tol, tol):
        g = (POD_BORE + d) - (LID_PLUG_D - d)
        assert g > 0.0, f"lid plug does not enter the pod at {d:+.2f}"
    # coins: bought objects; the largest coin drops in, and the lightest-per-mm reference coin reaches the weight
    assert POD_BORE - tol - COIN_MAX_D >= 1.2, "coin bore too tight for the largest coin"
    # small parts: pods and lids are wider than the test cylinder
    assert POD_OD > SMALL_PARTS_D + 3.0 and min(POD_OD, POD_H) >= 28.0
    # 2. holes and interfaces on the exported solids (points inside the bores are not inside the parts)
    c_m = cap("M", in_use=True)
    assert not t.is_inside((0, 0, TUBE_H / 2)), "tube bore is not open"
    assert t.is_inside((TUBE_OD / 2 - TUBE_WALL / 2, 0.0, TUBE_H / 2)), "tube wall missing"
    assert t.is_inside((0, 0, TUBE_FLOOR / 2)), "tube floor missing"
    assert not c_m.is_inside((0, 0, (CAP_H - CAP_TOP) / 2)), "cap bore is not open"
    assert c_m.is_inside((CAP_OD / 4, 0, CAP_H - CAP_TOP / 2)), "cap top missing"
    assert c_m.is_inside((CAP_OD / 2 - 0.5, 0, CAP_H / 2)), "cap wall missing"
    p1 = pod(1)
    assert not p1.is_inside((0, 0, POD_H / 2)), "pod bore is not open"
    # marks: a point just inside the surface at a tick is air (cut), and 2.0 mm of wall remains under it
    hts = mark_heights(cal)
    R = TUBE_OD / 2
    for v in (SCALE_LO_ML, 160, SCALE_HI_ML):
        z = hts[v]
        y = STRIP_Y0 + 1.0
        x = math.sqrt(R ** 2 - y ** 2)
        assert not t.is_inside((x - MARK_DEPTH / 2, y, z)), f"tick {v} not cut"
        assert t.is_inside((x - MARK_DEPTH - 0.2, y, z)) and t.is_inside((x - MARK_DEPTH - TUBE_WALL + 0.1, y, z)), f"wall under tick {v} < {TUBE_WALL}"
    # 3. posed assembly, cap in and cap at the top mark: no intersection; overlap kept
    pull_top = pull_for(cal, SCALE_HI_ML)
    for nm, pull in (("cap_in", 0.0), ("cap_top_mark", pull_top)):
        posed = Pos(0, 0, edge_z(pull)) * c_m
        inter = (posed & t).volume
        assert inter < 1.0, f"{nm}: cap and tube intersect {inter:.2f} mm3"
    overlap_top = TUBE_H - edge_z(pull_top)
    assert overlap_top >= CAP_MIN_OVERLAP, f"top mark leaves {overlap_top:.1f} mm overlap"
    assert pull_top > 0
    out["overlap_at_top_mark_mm"] = round(overlap_top, 2)
    out["cap_travel_to_top_mark_mm"] = round(pull_top, 2)
    # the cap-in read edge sits on the scale (between the lowest number and the top mark)
    assert hts[SCALE_LO_ML] < edge_z(0.0) < hts[SCALE_HI_ML]
    # ticks 2 ml apart leave land between grooves
    land = (hts[SCALE_LO_ML + MARK_STEP_ML] - hts[SCALE_LO_ML]) - MARK_T
    assert land >= 0.55, f"land between ticks {land:.2f}"
    out["tick_pitch_mm"] = round(hts[SCALE_LO_ML + MARK_STEP_ML] - hts[SCALE_LO_ML], 3)
    # the top mark, re-measured on a posed solid with the real (marked) tube, gives its number
    v_top = envelope_ml(pull_top, tube_solid=t)
    assert abs(v_top - SCALE_HI_ML) < 0.5, f"top mark measures {v_top:.2f} ml"
    v_in_marked = envelope_ml(0.0, tube_solid=t)
    out["v_top_mark_measured_ml"] = round(v_top, 2)
    out["v_in_measured_ml"] = round(v_in_marked, 2)
    # 5. the mechanism, with the adult's target weight: cap in sinks, top mark floats, change-over inside the scale
    mass = target_mass(cal)
    assert mass - RHO * v_in_marked > 5.0 and RHO * v_top - mass > 5.0
    sw = mass / RHO
    assert hts[SCALE_LO_ML] < hts[SCALE_LO_ML] + (sw - SCALE_LO_ML) / cal["ml_per_mm"] < hts[SCALE_HI_ML]
    # 6. household items: the reference coin stack reaches the coin mass per pod in the pod's free height
    coins = mass - printed_mass_estimate() - TAPE_G
    stack = POD_H - POD_FLOOR - LID_PLUG_H
    per_pod = coins / 2
    need = per_pod / COIN_REF["g"] * COIN_REF["t"]
    assert need <= stack, f"{COIN_REF['name']}s: {per_pod:.0f} g needs {need:.1f} mm, the pod holds {stack:.1f} mm"
    out["coin_stack_room_mm"] = round(stack, 1)
    out["coins_g_per_pod"] = round(per_pod, 1)
    out["ref_coin_stack_mm"] = round(need, 1)
    # water depth: the tube, cap out, plus a floating margin, fits under about 15 cm of water
    assert edge_z(pull_top) + CAP_H + 20.0 < WATER_DEPTH
    # 4. no snap fits here (sliding cap, glued lid): nothing to strain-check
    return out


TAPE_G = 1.5    # one turn of tape on the seam, about 1-2 g (model estimate; the adult weighs the whole tube with it)


def target_mass(cal):
    """the adult's target weight: the middle of the scale in grams of water, rounded to 5 g (spec §16)"""
    mid = (cal["v_in_ml"] + SCALE_HI_ML) / 2.0
    return 5.0 * round(RHO * mid / 5.0)


PLA_G_CM3 = 1.24
WATERTIGHT = ("tube", "cap_M", "cap_S", "cap_L")   # printed at 100 % infill, 5 wall loops (print_notes.md)


def solid_grams(part):
    """fx-FL-2-2 (judge A r2 #15): a water-tight part printed at 100 % infill is solid plastic: its grams are its
    exported mesh volume x PLA density, not the stock-infill volume model of tools/check_mesh.py"""
    import trimesh
    return trimesh.load(os.path.join(HERE, "out", f"{part}.stl"), force="mesh").volume / 1000.0 * PLA_G_CM3


def part_grams():
    """per-part printed grams (model estimate, no slicer): tube and caps solid (100 % infill), pods and lids from
    check_mesh.json (stock settings; they are already near-solid)"""
    d = json.load(open(os.path.join(HERE, "check_mesh.json")))
    g = {os.path.basename(r["file"])[:-4]: r["est_grams"] for r in d["parts"]}
    for k in WATERTIGHT:
        g[k] = solid_grams(k)
    return g


def printed_mass_estimate():
    """printed grams of one episode set (tube, cap M, two pods, two lids); tube and cap at 100 % infill"""
    p = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(p) and os.path.exists(os.path.join(HERE, "out", "tube.stl")):
        g = part_grams()
        if all(k in g for k in ("tube", "cap_M", "pod_1", "pod_2", "lid")):
            return g["tube"] + g["cap_M"] + g["pod_1"] + g["pod_2"] + 2 * g["lid"]
    return 68.0   # first run only, before check_mesh.json exists (replaced on the next export)


def printed_hours_estimate():
    """hours of one episode set on one plate: tube and cap M at their solid volume / 8 mm3/s (the check_mesh.py flow),
    pods and lids from check_mesh.json minus its 0.10 h stand-alone overhead each, plus 0.15 h for the plate"""
    d = json.load(open(os.path.join(HERE, "check_mesh.json")))
    h = {os.path.basename(r["file"])[:-4]: r["est_hours"] - 0.10 for r in d["parts"]}
    for k in ("tube", "cap_M"):
        h[k] = solid_grams(k) / PLA_G_CM3 * 1000.0 / 8.0 / 3600.0
    return h["tube"] + h["cap_M"] + h["pod_1"] + h["pod_2"] + 2 * h["lid"] + 0.15


# ---------------- oracle: the child's procedure on the model ----------------
def oracle(cal, checks, t):
    hts = mark_heights(cal)
    v_in = checks["v_in_measured_ml"]
    v_out = checks["v_top_mark_measured_ml"]
    mass = target_mass(cal)
    p = {k: v["value"] for k, v in MODEL.INPUTS.items()}
    p.update({k: v["value"] for k, v in MODEL.ASSUMPTIONS.items()})
    p.update({"mass_g": mass, "v_in_ml": v_in, "area_mm2": cal["ml_per_mm"] * 1000.0,
              "travel_mm": checks["cap_travel_to_top_mark_mm"], "end_area_mm2": math.pi / 4 * CAP_OD ** 2})
    sw = MODEL.switch_ml(p)
    # spread of the change-over from the model's assumption ranges (scale error, print volume error), all corners
    corners = []
    for se in MODEL.ASSUMPTIONS["scale_err_g"]["range"]:
        for ve in MODEL.ASSUMPTIONS["vol_err_ml"]["range"]:
            q = dict(p, scale_err_g=se, vol_err_ml=ve)
            corners.append(MODEL.switch_ml(q))
    lo, hi = min(corners), max(corners)
    reading = lambda z: min(hts, key=lambda v: abs(hts[v] - z))   # the mark the child reads at the cap edge
    net_in = MODEL.net(p, 0.0)
    net_out = MODEL.net(p, p["travel_mm"])
    above_ml = (RHO * v_out - mass) / RHO
    return {
        "mass_total": mass,
        "v_in": round(v_in, 1),
        "v_out": round(v_out, 1),
        "switch_lo": 5 * math.floor(lo / 5),
        "switch_hi": 5 * math.ceil(hi / 5),
        "switch_nominal_ml": round(sw, 1),
        "switch_spread_ml": [round(lo, 1), round(hi, 1)],
        "reading_cap_in": reading(edge_z(0.0)),
        "reading_cap_out": reading(edge_z(p["travel_mm"])),
        "net_pull_down_cap_in_g": round(net_in, 1),
        "net_pull_down_cap_out_g": round(net_out, 1),
        "cap_out_part_above_water_ml": round(above_ml, 1),
        "cap_out_cap_above_water_mm": round(above_ml * 1000 / (math.pi / 4 * CAP_OD ** 2), 1),
        "ml_per_mm": round(cal["ml_per_mm"], 3),
        "ml_per_mark": MARK_STEP_ML,
        "mm_per_mark": checks["tick_pitch_mm"],
        "cap_travel_mm": checks["cap_travel_to_top_mark_mm"],
        "overlap_at_top_mark_mm": checks["overlap_at_top_mark_mm"],
        "height_cap_in_mm": round(edge_z(0.0) + CAP_H, 1),
        "height_cap_out_mm": round(edge_z(p["travel_mm"]) + CAP_H, 1),
        "sink_speed_cap_in_cm_s": round(MODEL.speed_cm_s(p, net_in), 1),
        "drift_speed_1g_cm_s": round(MODEL.speed_cm_s(p, 1.0), 1),
        "coins_g_total": round(mass - printed_mass_estimate() - TAPE_G, 0),
        "printed_g_estimate": round(printed_mass_estimate(), 1),
        "printed_h_estimate": round(printed_hours_estimate(), 2),
        "part_g_estimate": {k: round(v, 1) for k, v in part_grams().items()},
        "coins_g_window": [round(mass - 3.0), round(mass + 3.0)],
        "profile_cap_in": ["let go", "sinks to the bottom"],
        "profile_cap_out": ["let go", "rises", "floats, cap top above the water"],
        "profile_near_switch": ["let go", "drifts slowly up or down"],
        "evidence_rows": [
            {"setting": "cap in", "ml": reading(edge_z(0.0)), "g": mass, "result": "sinks"},
            {"setting": "top mark", "ml": reading(edge_z(p["travel_mm"])), "g": mass, "result": "floats"}],
        "_note": ("Computed by experiments/FL-2/cad/fl_2.py: v_in / v_out are the outside volumes of the posed CAD solids "
                  "(tube with its cut marks + cap) with the cap fully in and at the top mark; the scale marks are cut at the "
                  "heights the calibration gives, so the reading at the cap edge equals the outside size. mass_total is the "
                  "adult's target, the middle of the scale in grams of water rounded to 5 g. switch_* use model.py "
                  "(switch_ml at every corner of scale_err_g and vol_err_ml), rounded outward to 5 ml. Coin grams use the "
                  "printed-mass estimate: tube and caps solid (mesh volume x 1.24 g/cm3, printed at 100 % infill), pods and "
                  "lids from check_mesh.json (fx-FL-2-2, judge A r2); hours the same way at 8 mm3/s plus 0.15 h per plate "
                  "(model estimate, no slicer)."),
    }


def features(cal):
    hts = mark_heights(cal)
    R = TUBE_OD / 2
    f = []
    for v, z in hts.items():
        L = TICK_TOP if v == SCALE_HI_ML else (TICK_LONG if v % NUM_STEP_ML == 0 else TICK_SHORT)
        f.append({"part": "tube", "feature": f"tick_{v}", "xyz": [round(math.sqrt(R ** 2 - (STRIP_Y0 + L / 2) ** 2), 2), round(STRIP_Y0 + L / 2, 2), round(z, 2)], "face": "+X outside"})
        if v % NUM_STEP_ML == 0:
            yc = STRIP_Y0 + NUM_X0 + 4.4
            f.append({"part": "tube", "feature": f"number_{v}", "xyz": [round(math.sqrt(R ** 2 - yc ** 2), 2), round(yc, 2), round(z, 2)], "face": "+X outside"})
    f += [
        {"part": "tube", "feature": "top_mark", "xyz": [round(math.sqrt(R ** 2 - (STRIP_Y0 + TICK_TOP / 2) ** 2), 2), round(STRIP_Y0 + TICK_TOP / 2, 2), round(hts[SCALE_HI_ML], 2)], "face": "+X outside"},
        {"part": "tube", "feature": "open_end", "xyz": [0, 0, TUBE_H], "face": "+Z"},
        {"part": "tube", "feature": "floor_foot", "xyz": [0, 0, 0], "face": "-Z (bed)"},
        {"part": "tube", "feature": "cap_edge_cap_in", "xyz": [R, 0, round(edge_z(0.0), 2)], "face": "read line, cap in (assembly)"},
        {"part": "tube", "feature": "cap_edge_top_mark", "xyz": [R, 0, round(hts[SCALE_HI_ML], 2)], "face": "read line, cap at the top mark (assembly)"},
        {"part": "tube", "feature": "tape_seam_band", "xyz": [R, 0, round(edge_z(0.0), 2)], "face": "one turn of tape over the cap edge (assembly)"},
        {"part": "cap_M", "feature": "read_edge", "xyz": [CAP_OD / 2, 0, 0], "face": "lower edge in use (z = 0, in-use coordinates)"},
        {"part": "cap_M", "feature": "closed_top", "xyz": [0, 0, CAP_H], "face": "+Z in use"},
        {"part": "cap_M", "feature": "size_letter", "xyz": [0, 0, CAP_H], "face": "+Z in use (cut 0.6 mm)"},
        {"part": "pod_1", "feature": "number", "xyz": [0, 0, 0], "face": "-Z bottom (cut 0.6 mm)"},
        {"part": "pod_2", "feature": "number", "xyz": [0, 0, 0], "face": "-Z bottom (cut 0.6 mm)"},
        {"part": "pod_1", "feature": "coin_bore", "xyz": [0, 0, POD_FLOOR], "face": "+Z open end"},
        {"part": "lid", "feature": "plug", "xyz": [0, 0, LID_FLANGE + LID_PLUG_H], "face": "+Z (enters the pod)"},
        {"part": "lid", "feature": "flange", "xyz": [0, 0, 0], "face": "-Z (outside when glued)"},
    ]
    return f


def parts_json(mesh_bbox):
    def bb(n):
        return mesh_bbox.get(n)
    rows = [
        {"id": "tube", "name": "tube", "qty": 1, "bbox_mm": bb("tube"), "min_wall_mm": TUBE_WALL, "role": "body", "load_path": False, "small": False,
         "marks": [f"cut ml scale (0.6 mm deep): a tick every {MARK_STEP_ML} ml, numbers every {NUM_STEP_ML} ml from {SCALE_LO_ML} to {SCALE_HI_ML}, the {SCALE_HI_ML} tick is the long top mark; no words"],
         "print_face": "floor on the bed, open end up"},
        {"id": "cap_M", "name": "cap", "qty": 1, "bbox_mm": bb("cap_M"), "min_wall_mm": round((CAP_OD - CAP_BORE["M"]) / 2, 2), "role": "moving", "load_path": False, "small": False,
         "marks": ["letter M cut into the closed top"], "print_face": "closed top on the bed, open end up"},
        {"id": "pod_1", "name": "pod 1", "qty": 1, "bbox_mm": bb("pod_1"), "min_wall_mm": POD_WALL, "role": "weight", "load_path": False, "small": False,
         "marks": ["number 1 cut into the bottom"], "print_face": "bottom on the bed, open end up"},
        {"id": "pod_2", "name": "pod 2", "qty": 1, "bbox_mm": bb("pod_2"), "min_wall_mm": POD_WALL, "role": "weight", "load_path": False, "small": False,
         "marks": ["number 2 cut into the bottom"], "print_face": "bottom on the bed, open end up"},
        {"id": "lid", "name": "lid", "qty": 2, "bbox_mm": bb("lid"), "min_wall_mm": LID_FLANGE, "role": "seal", "load_path": False, "small": False,
         "marks": [], "print_face": "flange on the bed, plug up"},
        {"id": "cap_S", "name": "S cap", "qty": 0, "variant": True, "bbox_mm": bb("cap_S"), "min_wall_mm": round((CAP_OD - CAP_BORE["S"]) / 2, 2), "role": "moving", "load_path": False, "small": False,
         "marks": ["letter S cut into the closed top"], "print_face": "closed top on the bed, open end up"},
        {"id": "cap_L", "name": "L cap", "qty": 0, "variant": True, "bbox_mm": bb("cap_L"), "min_wall_mm": round((CAP_OD - CAP_BORE["L"]) / 2, 2), "role": "moving", "load_path": False, "small": False,
         "marks": ["letter L cut into the closed top"], "print_face": "closed top on the bed, open end up"},
    ]
    return rows


NOTES_ROWS = {
    "tube": ["tube (closed bottom, cut ml scale 140-180, inner pad behind the scale)", "1", "standing on its floor, open end up; 5 wall loops, 100 % infill"],
    "cap_M": ["cap M (bore 46.45, default)", "1", "standing on its closed top; 5 wall loops, 100 % infill"],
    "cap_S": ["cap S (bore 46.35: only if the M cap slides down by itself)", "0", "standing on its closed top; 5 wall loops, 100 % infill"],
    "cap_L": ["cap L (bore 46.55: only if the M cap will not slide on)", "0", "standing on its closed top; 5 wall loops, 100 % infill"],
    "pod_1": ["pod 1 (coin holder, 1 cut into the bottom)", "1", "standing on its bottom, open end up"],
    "pod_2": ["pod 2 (coin holder, 2 cut into the bottom)", "1", "standing on its bottom, open end up"],
    "lid": ["lid (plug glued into a pod)", "2", "flange down, plug up"],
}
QTY = {"tube": 1, "cap_M": 1, "cap_S": 0, "cap_L": 0, "pod_1": 1, "pod_2": 1, "lid": 2}


# ---------------------------------------------------------------- extra preview views (fx-FL-2-1, judge Q r1 #20)
# A third view in out/preview/<part>.png showing what the booklet names: the tube from +X (the cut ml scale and its
# 140-180 numbers), the caps and pods from below (the cut S / M / L letter, the 1 / 2).
import numpy as np  # noqa: E402  (preview views only)


def _Rx(t):
    t = np.radians(t)
    return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])


def _Rz(t):
    t = np.radians(t)
    return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])


# camera matrices: screen x = row 0, screen y (up) = row 1, depth towards the viewer = row 2
FROM_PLUS_X = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)     # looking at the +X face (the scale), z up
FROM_BELOW = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, -1]], float)    # looking up at the bed face (-Z)
VIEWS = {"tube": (FROM_PLUS_X, "scale side (+X)"), "cap_M": (FROM_BELOW, "closed top, from outside (letter)"),
         "cap_S": (FROM_BELOW, "closed top, from outside (letter)"), "cap_L": (FROM_BELOW, "closed top, from outside (letter)"),
         "pod_1": (FROM_BELOW, "bottom (number)"), "pod_2": (FROM_BELOW, "bottom (number)")}


def add_views(out_dir, size=520):
    import trimesh
    from PIL import Image, ImageDraw
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
    from cadlib import _view
    for name, (R, what) in VIEWS.items():
        stl = os.path.join(out_dir, f"{name}.stl")
        png = os.path.join(out_dir, "preview", f"{name}.png")
        if not (os.path.exists(stl) and os.path.exists(png)):
            continue
        mesh = trimesh.load(stl, force="mesh")
        ext0 = float((mesh.bounds[1] - mesh.bounds[0]).max())
        v, f = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=max(ext0 / 90, 0.5))
        tris = v[f] - mesh.bounds.mean(0)
        third = _view(tris, R, size, np.array([0.45, 0.35, 0.82]))
        # the cut marks are only 0.6 mm deep: draw every facet that lies in a cut (between 0.25 and 1.0 mm below the
        # face it is cut into) in Ink on top, so the scale, the letters and the numbers read in the preview
        c = tris.mean(1)
        if name == "tube":
            r = np.hypot(c[:, 0], c[:, 1]); cut = (r < 23.0 - 0.25) & (r > 23.0 - 1.0) & (c[:, 0] > 5.0)
        else:
            z0 = tris[:, :, 2].min(); cut = (c[:, 2] > z0 + 0.25) & (c[:, 2] < z0 + 1.0) & (np.hypot(c[:, 0], c[:, 1]) < 15.0)
        v2 = tris @ R.T
        xy = v2[:, :, :2]
        lo, hi = xy.reshape(-1, 2).min(0), xy.reshape(-1, 2).max(0)
        k = (size * 0.84) / max((hi - lo).max(), 1e-6)
        off = (size - (hi - lo) * k) / 2
        pts = (xy - lo) * k + off
        pts[:, :, 1] = size - pts[:, :, 1]
        d3 = ImageDraw.Draw(third)
        for i in np.where(cut)[0]:
            d3.polygon([tuple(q) for q in pts[i]], fill=(31, 35, 40))
        base = Image.open(png).convert("RGB")
        if base.width > size * 2 + 20:         # already has a third view: rebuild from the first two
            base = base.crop((0, 0, size * 2 + 10, base.height))
        outi = Image.new("RGB", (base.width + size + 10, base.height), "white")
        outi.paste(base, (0, 0))
        outi.paste(third, (base.width + 10, base.height - size))
        d = ImageDraw.Draw(outi)
        d.text((base.width + 18, 6), f"third view: {what}", fill=(31, 35, 40))
        outi.save(png)
        print("preview", png)



if __name__ == "__main__":
    import trimesh
    cal = calibrate()
    print("calibration:", {k: round(v, 4) for k, v in cal.items()})
    t = tube(cal)
    parts = {"tube": t, "cap_M": cap("M"), "cap_S": cap("S"), "cap_L": cap("L"), "pod_1": pod(1), "pod_2": pod(2), "lid": lid()}
    checks = assembly_checks(cal, parts)
    print("assembly checks:", checks)
    out = os.path.join(HERE, "out")
    bbox = {}
    for nm, p in parts.items():
        stl = export_part(p, out, nm)
        m = trimesh.load(stl, force="mesh")
        bbox[nm] = [round(float(x), 2) for x in (m.bounds[1] - m.bounds[0])]
        print(f"{nm:8s} {bbox[nm]}  {p.volume / 1000:.2f} cm3")
    orc = oracle(cal, checks, t)
    json.dump(orc, open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(cal), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(bbox), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump(NOTES_ROWS, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
    print("oracle:", {k: v for k, v in orc.items() if not k.startswith("_")})
    add_views(out)                # fx-FL-2-1 (Q20): third preview view showing the scale, the letters and the pod numbers
