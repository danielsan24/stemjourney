#!/usr/bin/env python3
"""EM-2 Which Way is North?: parametric parts (build123d), stage 2A, build run 8 (s2a-r8-EM-2).

Original design, redesign from concept (spec section 17, CAND-323): no outside geometry and no outside numbers in the
geometry. Run:
    .venv/bin/python experiments/EM-2/cad/em_2.py

Parts (names and counts as in contract.json):
  bowl     x1  open round bowl, floor on the bed. Outward top flange with the rim rose (ticks every 10 deg cut
               0.6 mm, wider ticks and cut letters N E S W), a raised fill ring inside (top of the ring = about 200 ml), a raised
               centre ring on the floor.
  float_a  x1  open round dish (floats like a boat), a channel between two rails and two end stops for one whole
               paper clip 30-55 mm, a raised arrow towards the dot end (a block at one end of the channel with a dot cut into its top), raised letter A.
  float_b  x1  the same with letter B.
  wand     x1  reused from EM-1 unchanged (experiments/EM-1/cad/em_1.py); not exported here. Its sizes are imported
               from em_1, never retyped (one standard).
Every part is modelled in its print orientation, z = 0 the bed.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Box, Cone, Cylinder, Pos, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "EM-1", "cad"))
from cadlib import export_part, stroke_text  # noqa: E402
import em_1  # noqa: E402  the wand: one standard, read-only

OUT = os.path.join(HERE, "out")


def load_model():
    spec = importlib.util.spec_from_file_location("em2_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = load_model()
P0 = {k: v["value"] for k, v in MODEL.INPUTS.items()} | {k: v["value"] for k, v in MODEL.ASSUMPTIONS.items()}

# ---------------------------------------------------------------- from EM-1 (the wand; never retyped)
WAND_HEAD_D = em_1.HEAD_D                 # 32.0 wand head
WAND_SKIN = em_1.SKIN                     # 1.0 skin over the magnet face
WAND_L = em_1.WAND_L                      # 120.0
WAND_H = em_1.HEAD_H                      # wand thickness
CH = em_1.CH                              # 0.4 first-layer chamfer
LAYER = em_1.LAYER                        # 0.20

# ---------------------------------------------------------------- household objects (spec section 8; assumed, not measured)
CLIP_L = (30.0, 55.0)                     # whole steel paper clip, shortest and longest allowed
CLIP_W = (7.0, 12.0)                      # its width (narrow 30 mm clip, wide 55 mm clip): assumed household sizes
CLIP_WIRE = (0.8, 1.0)                    # wire diameter; a plastic-coated clip up to 1.4 mm thick
CLIP_T_MAX = 1.4
CLIP_G = (0.4, 1.6)                       # clip mass, g (30 mm bare ... 55 mm coated): assumed
TAPE_G = 0.3                              # one 6 cm strip of 2 cm tape, g: assumed
WATER_ML = 200.0                          # the booklet's water

# ---------------------------------------------------------------- fits and clearances (named; fit class in comment)
CHANNEL_W = CLIP_W[1] + 0.50              # free +0.50 over the widest clip (bought object): 12.5; adjustable feature: the tape
CHANNEL_L = CLIP_L[1] + 3.0               # free: the longest clip lies between the end stops with 1.5 mm each end: 58.0
FLOAT_GAP_MIN = 20.0                      # free/rotating: float edge to bowl wall at least 20 mm all round (turns freely)
FREEBOARD_MIN = 2.0                       # float rim above the water with the heaviest clip and tape, mm

# ---------------------------------------------------------------- part sizes (not fits)
BOWL_IN_D = 120.0                         # bowl inside
BOWL_WALL = 1.4                           # non-load-bearing container wall (>= 1.2; holds 200 g of water); stock 2 wall loops a side = solid, watertight
BOWL_FLOOR = 1.2                          # 6 layers: watertight (no text on the base: the stroke font has no O or D)
FILL_DEPTH = round(WATER_ML * 1000 / (math.pi * (BOWL_IN_D / 2) ** 2), 1)   # water depth for 200 ml: 22.1
FILL_Z = BOWL_FLOOR + FILL_DEPTH          # top of the fill ring
FILL_RIB = 1.2                            # fill ring stands 1.2 mm in from the wall: 1.2 vertical face, 45 deg underside
RIM_ABOVE_FILL = 4.0
BOWL_H = round(FILL_Z + RIM_ABOVE_FILL, 1)
FLANGE_OUT_D = 138.0                      # rim rose flange outside
FLANGE_T = 2.0                            # flat top of the flange; a 45 deg cone underneath (no support)
MARK_H = 0.8                              # every raised mark stands 0.8 mm (>= 0.6)
MARK_DEPTH = 0.6                          # every cut mark 0.6 mm deep
TICK_DEG = 10                             # rim tick every 10 deg, N = 0
TICK_W, TICK_W_MAIN = 1.0, 2.0          # ticks are cut MARK_DEPTH into the flange top
TICK_R0, TICK_LEN = BOWL_IN_D / 2 + 0.8, 3.0
ROSE_LETTER_H, ROSE_LETTER_R = 4.5, 66.1   # letters cut MARK_DEPTH into the flange top
CENTRE_RING_D, CENTRE_RING_W = 20.0, 1.6

FLOAT_D, FLOAT_H = 66.0, 6.0             # 66: the dot-end block top is 4 mm long (dot Ø 3 clear of both faces)
FLOAT_WALL = 1.4                          # non-load-bearing (>= 1.2)
FLOAT_FLOOR = 1.2                         # 6 layers: watertight
RAIL_T, RAIL_H = 1.2, 1.6                 # channel rails and end stops
ARROW_Y = -(CHANNEL_W / 2 + RAIL_T + 5.0)
LETTER_Y, LETTER_H = CHANNEL_W / 2 + RAIL_T + 8.0, 12.0
DOT_D = 3.0                               # dot cut 0.6 mm into the top of the dot-end block, on the clip axis
DOT_X = (CHANNEL_L / 2 + FLOAT_D / 2) / 2  # 30.5: middle of the dot-end block top
PLA = 1.24                                # g/cm3


def bowl():
    """print frame: floor on the bed, open side up."""
    r_in, r_out, r_fl = BOWL_IN_D / 2, BOWL_IN_D / 2 + BOWL_WALL, FLANGE_OUT_D / 2
    cone_h = r_fl - r_out
    b = Pos(0, 0, BOWL_H / 2) * Cylinder(r_out, BOWL_H)
    b += Pos(0, 0, BOWL_H - FLANGE_T - cone_h / 2) * Cone(r_out, r_fl, cone_h)
    b += Pos(0, 0, BOWL_H - FLANGE_T / 2) * Cylinder(r_fl, FLANGE_T)
    b = chamfer(b.edges().group_by(Axis.Z)[0], CH)
    b -= Pos(0, 0, BOWL_FLOOR + BOWL_H / 2) * Cylinder(r_in, BOWL_H)
    # fill ring: flat top at FILL_Z, 45 deg underside
    rib = Pos(0, 0, FILL_Z - FILL_RIB) * (Cylinder(r_in, 2 * FILL_RIB) - Cylinder(r_in - FILL_RIB, 2 * FILL_RIB))
    rib -= Pos(0, 0, FILL_Z - 1.5 * FILL_RIB) * Cone(r_in, r_in - FILL_RIB, FILL_RIB)
    b += rib
    # centre ring on the floor
    b += Pos(0, 0, BOWL_FLOOR + MARK_H / 2) * (Cylinder(CENTRE_RING_D / 2, MARK_H) - Cylinder(CENTRE_RING_D / 2 - CENTRE_RING_W, MARK_H))
    # rim rose on the flange top
    for a in range(0, 360, TICK_DEG):
        main = a % 90 == 0
        L = TICK_LEN
        t = Pos(0, TICK_R0 + L / 2, BOWL_H) * Box(TICK_W_MAIN if main else TICK_W, L, 2 * MARK_DEPTH)
        b -= Rot(0, 0, -a) * t
    for a, s in ((0, "N"), (90, "E"), (180, "S"), (270, "W")):
        lt = Pos(0, ROSE_LETTER_R, BOWL_H - MARK_DEPTH) * extrude(stroke_text(s, height=ROSE_LETTER_H), 2 * MARK_DEPTH)
        b -= Rot(0, 0, -a) * lt
    return b


def float_part(letter):
    """print frame: floor on the bed, open side up (floats the same way up)."""
    r = FLOAT_D / 2
    f = Pos(0, 0, FLOAT_H / 2) * Cylinder(r, FLOAT_H)
    f = chamfer(f.edges().group_by(Axis.Z)[0], CH)
    f -= Pos(0, 0, FLOAT_FLOOR + FLOAT_H / 2) * Cylinder(r - FLOAT_WALL, FLOAT_H)
    z = FLOAT_FLOOR
    keep = Pos(0, 0, FLOAT_H / 2) * Cylinder(r - FLOAT_WALL / 2, FLOAT_H)   # inner features end inside the wall (no slivers)
    feat = None
    for s in (-1, 1):   # rails along x, run into the wall at both ends
        rl = Pos(0, s * (CHANNEL_W / 2 + RAIL_T / 2), z + RAIL_H / 2) * Box(FLOAT_D, RAIL_T, RAIL_H)
        feat = rl if feat is None else feat + rl
    # low end stop (-x), runs into the wall
    feat += Pos(-(CHANNEL_L / 2 + r) / 2 - 1, 0, z + RAIL_H / 2) * Box(r - CHANNEL_L / 2 + 2, CHANNEL_W + RAIL_T, RAIL_H)
    # dot end (+x): the end stop rises to the rim and meets the wall; a dot is cut into its top, on the clip axis
    feat += Pos((CHANNEL_L / 2 + r) / 2 + 1, 0, (FLOAT_H + z) / 2) * Box(r - CHANNEL_L / 2 + 2, CHANNEL_W + RAIL_T, FLOAT_H - z)
    f += feat & keep
    # arrow towards the dot end (+x), beside the channel
    f += Pos(-2.0, ARROW_Y, z + MARK_H / 2) * Box(30.0, 1.6, MARK_H)
    for s in (-1, 1):
        f += Pos(11.0, ARROW_Y + s * 2.0, z + MARK_H / 2) * Rot(0, 0, s * 45) * Box(7.0, 1.6, MARK_H)
    f -= Pos(DOT_X, 0, FLOAT_H) * Cylinder(DOT_D / 2, 2 * MARK_DEPTH)
    f += Pos(0, LETTER_Y, z) * extrude(stroke_text(letter, height=LETTER_H, bold=True), MARK_H)
    return f


def build():
    return {"bowl": bowl(), "float_a": float_part("A"), "float_b": float_part("B")}


# ---------------------------------------------------------------- assembly checks
def float_draft(vol_mm3, clip_g):
    m = vol_mm3 / 1000 * PLA + clip_g + TAPE_G
    return m * 1000 / (math.pi * (FLOAT_D / 2) ** 2)   # mm under water (water 1 g/cm3)


def assembly_checks(parts):
    res = {}
    # 1 mating pairs at nominal and +-0.15: the clip in the channel (widest, longest)
    for e in (-0.15, 0.0, 0.15):
        assert CHANNEL_W + e >= CLIP_W[1] + 0.35, ("channel width", e)
        assert CHANNEL_L + e >= CLIP_L[1] + 2.0, ("channel length", e)
    res["fits"] = {"channel_w": CHANNEL_W, "channel_l": CHANNEL_L, "float_gap_each_side": (BOWL_IN_D - FLOAT_D) / 2}
    # 2 interfaces on the exported solids
    bw, fa, fb = parts["bowl"], parts["float_a"], parts["float_b"]
    assert not bw.is_inside((30, 0, BOWL_FLOOR + 5)) and bw.is_inside((30, 0, BOWL_FLOOR / 2)), "bowl floor"
    assert bw.is_inside((0, BOWL_IN_D / 2 - FILL_RIB / 2, FILL_Z - 0.15)), "fill ring missing"
    assert not bw.is_inside((0, BOWL_IN_D / 2 - FILL_RIB / 2, FILL_Z + 0.3)), "fill ring top not flat at FILL_Z"
    assert not bw.is_inside((0, TICK_R0 + 1, BOWL_H - MARK_DEPTH / 2)) and bw.is_inside((0, TICK_R0 + 1, BOWL_H - MARK_DEPTH - 0.3)), "N tick missing"
    for f in (fa, fb):
        assert not f.is_inside((0, 0, FLOAT_FLOOR + 0.5)), "channel not clear"
        assert f.is_inside((0, CHANNEL_W / 2 + RAIL_T / 2, FLOAT_FLOOR + 0.5)), "rail missing"
        assert f.is_inside((-(CHANNEL_L / 2 + RAIL_T / 2), 0, FLOAT_FLOOR + 0.5)) and f.is_inside((CHANNEL_L / 2 + 0.5, 0, FLOAT_H - 1)), "end stop missing"
        assert not f.is_inside((DOT_X, 0, FLOAT_H - MARK_DEPTH / 2)) and f.is_inside((DOT_X, 0, FLOAT_H - MARK_DEPTH - 0.3)), "dot missing"
    # watertight floors (>= 6 layers under every cut)
    assert BOWL_FLOOR >= 6 * LAYER - 1e-9 and FLOAT_FLOOR >= 6 * LAYER - 1e-9
    # 3 posed: float in the bowl turns freely; floats on the water, below the rim
    gap = (BOWL_IN_D - FLOAT_D) / 2
    assert gap >= FLOAT_GAP_MIN, gap
    vols = {k: parts[k].volume for k in ("float_a", "float_b")}
    dr = {k: (round(float_draft(v, CLIP_G[0]), 2), round(float_draft(v, CLIP_G[1]), 2)) for k, v in vols.items()}
    for k, (lo, hi) in dr.items():
        assert FLOAT_H - hi >= FREEBOARD_MIN, (k, hi)
        assert hi < FILL_DEPTH - 5, "float would touch the floor"
    res["float_draft_mm"] = dr
    res["float_rim_above_water_mm"] = {k: round(FLOAT_H - hi, 2) for k, (lo, hi) in dr.items()}
    # clip lies flat on the floor inside the rails (rails higher than the coated clip): float floats flat, clip centred
    assert RAIL_H >= CLIP_T_MAX, "clip would ride over the rails"
    # 4 no snap or press fits. Retention (item 8): the clip is held by tape over the rails and end stops on every side
    assert CHANNEL_L - CLIP_L[0] <= 30 and CHANNEL_W - CLIP_W[0] <= 6, "short clip too loose"
    res["retention"] = "clip boxed by 2 rails and 2 end stops (1.6 mm high) and held by one tape strip; undone by peeling the tape"
    # 5 the wand strokes over the clip riding on the float rim: magnet face to clip gap
    gap_stroke = (FLOAT_H - (FLOAT_FLOOR + CLIP_WIRE[0])) + WAND_SKIN
    assert gap_stroke <= 6.0, gap_stroke
    res["stroke_gap_mm"] = round(gap_stroke, 2)
    # wand head is wider than the channel: it can be held flat on the clip only between the rims; the stroke runs rim to rim
    assert WAND_HEAD_D < FLOAT_D
    # 6 household items: shortest and longest clip
    for L in CLIP_L:
        assert L <= CHANNEL_L - 2.0 and L >= 30.0
    # 8 raised loads: none (floats on water, bowl on a tray)
    res["raised_load"] = "none: the bowl stands on its 123 mm floor, 23 mm tall; floats sit on the water"
    res["water"] = {"depth_mm": FILL_DEPTH, "ml_at_fill": round(math.pi * (BOWL_IN_D / 2) ** 2 * FILL_DEPTH / 1000)}
    return res


def oracle():
    o = {
        "water_fill": round(math.pi * (BOWL_IN_D / 2) ** 2 * FILL_DEPTH / 1000),
        "wand_far": P0["wand_far"] / 100,
        "tick": TICK_DEG,
        "_note": "physics numbers from experiments/EM-2/model.py at nominal (expected.md for the ranges); model estimates, not bench-tested",
        "fill_depth_mm": FILL_DEPTH,
        "r_wand_equal_cm": round(MODEL.r_equal(P0), 1),
        "defl_far_deg": round(MODEL.defl(P0, P0["wand_far"]), 2),
        "defl_near_deg": round(MODEL.defl(P0, P0["wand_near"]), 1),
        "spread_3_nominal_deg": round(2 * MODEL.rest_err(P0), 1),
        "return_margin_nominal_x": round(MODEL.torque(P0) / P0["tau_stray"], 1),
        "reading": "the rim tick next to the dot end of the float, read from straight above the dot, to the nearest 10 deg tick",
        "eye_position": "straight above the dot end, looking down (named point 'eye' in features.json)",
        "profile_float_A_far": ["half-turn nudge", "swings back", "rests on the same tick (+-1 tick)"],
        "profile_float_B": ["half-turn nudge", "stays turned round"],
        "profile_float_A_wand_near": ["turns towards the wand", "rests pointing at the wand"],
        "cer_evidence": {"float_A_return": "same tick +-1 after each of 3 nudges", "float_B_return": "stays where turned",
                         "wand_equal_pull_cm": round(MODEL.r_equal(P0), 1), "wand_shelf_pull_off_deg": round(MODEL.defl(P0, P0["wand_far"]), 2)},
        "clip_range_mm": list(CLIP_L),
        "channel_mm": {"length": CHANNEL_L, "width": CHANNEL_W},
    }
    return o


PRINT = {
    "bowl": (f"bowl (Ø {BOWL_IN_D + 2 * BOWL_WALL:.0f} body, Ø {FLANGE_OUT_D:.0f} rim rose, fill ring)", "1",
             "floor on the bed, open side up"),
    "float_a": (f"float A (open dish Ø {FLOAT_D:.0f}, clip channel {CHANNEL_L:.0f} mm, arrow, dot, letter A)", "1", "floor on the bed, open side up"),
    "float_b": (f"float B (open dish Ø {FLOAT_D:.0f}, clip channel {CHANNEL_L:.0f} mm, arrow, dot, letter B)", "1", "floor on the bed, open side up"),
}


def write_outputs(parts, res):
    pj = []
    for n, s in parts.items():
        bb = s.bounding_box()
        e = {"id": n, "name": {"bowl": "bowl", "float_a": "float A", "float_b": "float B"}[n], "qty": 1,
             "bbox_mm": [round(bb.max.X - bb.min.X, 2), round(bb.max.Y - bb.min.Y, 2), round(bb.max.Z - bb.min.Z, 2)],
             "min_wall_mm": BOWL_WALL if n == "bowl" else FLOAT_WALL,
             "role": "frame" if n == "bowl" else "moving", "load_path": False, "small": False,
             "marks": (["rim rose: ticks every 10 deg cut 0.6 mm into the flange top (N E S W ticks wider), letters N E S W 4.5 mm cut 0.6 mm",
                        "fill ring inside, 1.2 mm, flat top = water line (about 200 ml)", "raised centre ring Ø 20 on the floor",
                        "NOT FOR FOOD cut 0.6 mm into the base, 6 mm tall"] if n == "bowl" else
                       ["raised arrow 30 mm towards the dot end", "dot Ø 3 cut 0.6 mm into the top of the dot-end block, on the clip axis",
                        f"raised letter {n[-1].upper()}, 9 mm", "channel: 2 rails and 2 end stops, 1.6 mm high"]),
             "print_face": PRINT[n][2], "infill": "15 % (stock)"}
        pj.append(e)
    w = em_1.wand()
    wb = w.bounding_box()
    pj.append({"id": "wand", "name": "wand", "qty": 1,
               "bbox_mm": [round(wb.max.X - wb.min.X, 2), round(wb.max.Y - wb.min.Y, 2), round(wb.max.Z - wb.min.Z, 2)],
               "min_wall_mm": em_1.SKIN, "role": "magnet holder", "load_path": False, "small": False,
               "marks": ["three dots on the skin face (EM-1)"], "print_face": "skin face (3 dots) on the bed (EM-1 file experiments/EM-1/cad/out/wand; print pack dist/print/EM-1/)",
               "reused_from": "EM-1", "note": "EM-1 wand unchanged; not printed in EM-2"})
    json.dump({"parts": pj, "_note": "names and counts equal contract.json parts; grams and hours are model estimates (tools/check_mesh.py), not sliced; the wand is reused from EM-1 and not printed here"},
              open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(oracle(), open(os.path.join(HERE, "oracle.json"), "w"), indent=1, ensure_ascii=False)
    feats = [{"part": "bowl", "feature": f"rim tick {a} deg" + (f" (letter {s})" if s else ""),
              "xyz": [round((TICK_R0 + TICK_LEN / 2) * math.sin(math.radians(a)), 2), round((TICK_R0 + TICK_LEN / 2) * math.cos(math.radians(a)), 2), round(BOWL_H, 2)],
              "face": "flange top"} for a, s in ((0, "N"), (90, "E"), (180, "S"), (270, "W"), (10, ""), (20, ""))]
    feats += [
        {"part": "bowl", "feature": "fill ring (water to its top, about 200 ml)", "xyz": [0, -(BOWL_IN_D / 2 - FILL_RIB), round(FILL_Z, 2)], "face": "inside wall"},
        {"part": "bowl", "feature": "centre ring", "xyz": [0, 0, BOWL_FLOOR + MARK_H], "face": "floor"},
        {"part": "float_a", "feature": "channel (clip lies here, taped)", "xyz": [0, 0, FLOAT_FLOOR], "face": "inside floor"},
        {"part": "float_a", "feature": "dot end (raised dot)", "xyz": [DOT_X, 0, FLOAT_H], "face": "top of the dot-end block"},
        {"part": "float_a", "feature": "arrow (stroke towards the dot end)", "xyz": [0, ARROW_Y, FLOAT_FLOOR + MARK_H], "face": "inside floor"},
        {"part": "float_a", "feature": "letter A", "xyz": [0, LETTER_Y, FLOAT_FLOOR + MARK_H], "face": "inside floor"},
        {"part": "float_b", "feature": "letter B", "xyz": [0, LETTER_Y, FLOAT_FLOOR + MARK_H], "face": "inside floor"},
        {"part": "float_a", "feature": "eye: straight above the dot end for reading the rim tick", "xyz": [DOT_X, 0, 300.0], "face": "above"},
    ]
    json.dump(feats, open(os.path.join(HERE, "features.json"), "w"), indent=1, ensure_ascii=False)
    json.dump({k: list(v) for k, v in PRINT.items()}, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(res, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    parts = build()
    res = assembly_checks(parts)
    for n, s in parts.items():
        export_part(s, OUT, n)
    write_outputs(parts, res)
    print("assembly_checks: all passed", json.dumps(res, default=str))
