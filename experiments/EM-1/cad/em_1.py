#!/usr/bin/env python3
"""EM-1 The Invisible Pull Maze: parametric parts (build123d), stage 2A, build run 7 (s2a-r7-EM-1).

Original design, redesign from concept (spec section 11): no outside geometry, no outside numbers except the euro
coin sizes, which are public facts of the coins (no licence). Run:
    .venv/bin/python experiments/EM-1/cad/em_1.py

Parts (names and counts as in contract.json): rim frame x1, tile x4, wand x1, capsule x5 (one file per letter:
capsule_R, capsule_P, capsule_C, capsule_F, capsule_K). Every part is modelled in its print orientation, z = 0 the bed.

SEALING (no glue): the wand and the five capsules print on one plate with ONE print pause before the layer at
PAUSE_Z = 6.2 mm. At the pause the grown-up drops the coin / clip / foil / card pad into each capsule pocket, the magnet
last into the wand, and resumes; the printer closes a solid roof over every pocket. Nothing comes out unless the part
is broken. The wand pocket floor is the 1.0 mm skin (model.py "skin"); the capsule floor is 1.0 mm (model.py "floor").
"""
import importlib.util
import json
import os
import sys

from build123d import Box, Cone, Cylinder, Pos, chamfer, extrude, Axis

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

OUT = os.path.join(HERE, "out")


def load_model():
    spec = importlib.util.spec_from_file_location("em1_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = load_model()
P0 = {k: v["value"] for k, v in MODEL.INPUTS.items()} | {k: v["value"] for k, v in MODEL.ASSUMPTIONS.items()}

# ---------------------------------------------------------------- physics sizes (model.py; never retyped)
SKIN = MODEL.INPUTS["skin"]["value"]      # wand skin over the magnet face, mm
FLOOR = MODEL.INPUTS["floor"]["value"]    # capsule floor under the coin, mm
TILE_H = MODEL.INPUTS["tile"]["value"]    # one tile, mm

# ---------------------------------------------------------------- bought / household objects
MAGNET_D, MAGNET_T = 25.0, 5.0            # N42 disc magnet (top-up), mm
MAGNET_TOL = 0.10                         # magnet size tolerance (vendor class +-0.1), mm
COIN_D = {"1c": 16.25, "2c": 18.75, "5c": 21.25, "10c": 19.75}   # euro coin diameters, mm (public coin specification)
COIN_T = {"1c": 1.67, "2c": 1.67, "5c": 1.67, "10c": 1.93}       # euro coin thicknesses, mm
CLIP_L_MAX = 32.0                         # paper clip, longest allowed (spec section 8)
CLIP_T = 1.0                              # paper clip wire, mm
CORK_T_MAX = 5.0                          # card pad (was a cork slice), thickest allowed (was 6 mm; the common pause height sets it)
FOIL_T_MAX = 5.0                          # foil ball pressed flat by the grown-up, thickest allowed
CARD_W = 140.0                            # the grown-up's card square, mm
CARD_T = (1.0, 2.0)                       # card thickness range, mm

# ---------------------------------------------------------------- fits and clearances (named; fit class in comment)
MAGNET_POCKET_D = MAGNET_D + 0.30         # location fit +0.15 plus +0.15 for a bought object -> 25.30
MAGNET_POCKET_H = MAGNET_T + 0.20         # free +0.20 over the magnet: the roof's first layer lands 0.2 above it
CAPSULE_POCKET_D = 33.0                   # free: holds the 32 mm clip with +0.50 each way (free/rotating class)
COIN_POCKET_D = 22.0                      # free: the largest coin (5 cent, 21.25) +0.75
DISC_POCKET_D = 25.6                      # free: foil disc <= 24 mm, card pad 17 mm squares (24 mm diagonal), +0.6
POCKET_D = {"R": COIN_POCKET_D, "C": COIN_POCKET_D, "P": CAPSULE_POCKET_D, "F": DISC_POCKET_D, "K": DISC_POCKET_D}
CAPSULE_POCKET_H = 5.20                   # free: every content <= 5.0 mm, +0.20 under the roof
CARD_OVERLAP_MIN = 3.0                    # the card must lie on the rim by >= 3 mm each side (taped at two corners)
LEG_CLEAR_H = 25.0                        # table to rim underside: the wand (10 mm) passes under with 15 mm spare
PAUSE_Z = FLOOR + CAPSULE_POCKET_H        # 6.2 mm: the one pause height (wand: SKIN + MAGNET_POCKET_H, asserted)
LAYER = 0.20
CH = 0.4                                  # first-layer chamfer
MAX_BRIDGE = 20.0                         # widest flat roof over a pocket; above the pocket a 45 deg cone narrows to it
VENT_D = 1.0                              # vent from each sealed pocket to the outside (one body per file); nothing <= 1 mm is inside

# ---------------------------------------------------------------- part sizes (not fits)
RIM_OUT, RIM_W, RIM_T = 146.0, 6.0, 3.0
LEG_W, LEG_WALL = 14.0, 1.6
TILE_W, TILE_TOP, TILE_WALL = 60.0, 1.2, 1.2
ROOF = 1.2                                # flat roof over each pocket (6 layers)
BRIDGE_D = MAX_BRIDGE - 0.4
CONE_RISE = 1.10                          # rise / run of the pocket cone: 42 deg from vertical, inside the 45 deg rule after tessellation
CONE_MAG = CONE_RISE * (MAGNET_POCKET_D - BRIDGE_D) / 2
def cone_cap(d):
    return CONE_RISE * (d - BRIDGE_D) / 2
HEAD_D, HANDLE_W, WAND_L = 32.0, 16.0, 120.0
HEAD_H = PAUSE_Z + CONE_MAG + ROOF
CAP_D, LETTER_H, LETTER_RAISE = 36.0, 14.0, 1.0
def cap_h(letter):
    return PAUSE_Z + cone_cap(POCKET_D[letter]) + ROOF
DOT_D, DOT_DEPTH = 4.0, 0.8               # three dots on the wand's skin face: "this face to the card"
LETTERS = ["R", "P", "C", "F", "K"]
CONTENTS = {"R": "a 1, 2 or 5 cent coin (copper-plated steel, the runner)", "P": "a paper clip <= 32 mm (steel)",
            "C": "a 10 cent coin (Nordic gold, not pulled)", "F": "aluminium foil pressed into a flat disc <= 24 mm across, <= 5 mm thick", "K": "a card pad: 17 mm card squares taped into a stack <= 5 mm thick"}


def rim_frame():
    """print frame: card side (rim top) on the bed, legs up. Use frame: turned over, legs on the table."""
    inner = RIM_OUT - 2 * RIM_W
    p = Pos(0, 0, RIM_T / 2) * Box(RIM_OUT, RIM_OUT, RIM_T) - Pos(0, 0, RIM_T / 2) * Box(inner, inner, RIM_T + 1)
    p = chamfer(p.edges().group_by(Axis.Z)[0], CH)
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = (sx * (RIM_OUT - LEG_W) / 2, sy * (RIM_OUT - LEG_W) / 2)
            leg = Pos(c[0], c[1], RIM_T + LEG_CLEAR_H / 2) * Box(LEG_W, LEG_W, LEG_CLEAR_H)
            p += Pos(c[0], c[1], RIM_T / 2) * Box(LEG_W, LEG_W, RIM_T)   # solid corner under each leg
            leg -= Pos(c[0], c[1], RIM_T + LEG_CLEAR_H / 2 + 0.5) * Box(LEG_W - 2 * LEG_WALL, LEG_W - 2 * LEG_WALL, LEG_CLEAR_H)
            p += leg
    return p


def pocket(d, h, cone, z0):
    """a pocket of diameter d, height h from z0, then a 45 deg cone up to BRIDGE_D (no flat bridge over 20 mm)."""
    v = Pos(0, 0, z0 + h / 2) * Cylinder(d / 2, h)
    v += Pos(0, 0, z0 + h + cone / 2) * Cone(d / 2, BRIDGE_D / 2, cone)
    return v


def tile():
    """print frame: the top (where the runner sits) on the bed, open side up."""
    t = Pos(0, 0, TILE_H / 2) * Box(TILE_W, TILE_W, TILE_H)
    t -= Pos(0, 0, TILE_TOP + TILE_H / 2) * Box(TILE_W - 2 * TILE_WALL, TILE_W - 2 * TILE_WALL, TILE_H)
    return chamfer(t.edges().group_by(Axis.Z)[0], CH)


def wand():
    """print frame: the skin face (magnet side, goes against the card) on the bed. Pocket open to PAUSE_Z."""
    head = Pos(0, 0, HEAD_H / 2) * Cylinder(HEAD_D / 2, HEAD_H)
    hl = WAND_L - HEAD_D / 2 - HANDLE_W / 2
    handle = Pos(hl / 2, 0, HEAD_H / 2) * Box(hl, HANDLE_W, HEAD_H) + Pos(hl, 0, HEAD_H / 2) * Cylinder(HANDLE_W / 2, HEAD_H)
    w = head + handle
    w = chamfer(w.edges().group_by(Axis.Z)[0], CH)
    w -= pocket(MAGNET_POCKET_D, MAGNET_POCKET_H, CONE_MAG, SKIN)
    w -= Pos(0, 0, HEAD_H) * Cylinder(VENT_D / 2, 2 * ROOF + 1)
    for i in range(3):   # three dots cut into the skin face on the handle: "this face to the card"
        w -= Pos(HEAD_D / 2 + 8 + 9 * i, 0, 0) * Cylinder(DOT_D / 2, 2 * DOT_DEPTH)
    return w


def capsule(letter):
    """print frame: floor on the bed, raised letter up. The pocket is a closed void after the pause."""
    CAP_H = cap_h(letter)
    c = Pos(0, 0, CAP_H / 2) * Cylinder(CAP_D / 2, CAP_H)
    c = chamfer(c.edges().group_by(Axis.Z)[0], CH)
    c -= pocket(POCKET_D[letter], CAPSULE_POCKET_H, cone_cap(POCKET_D[letter]), FLOOR)
    c -= Pos(0, -8.5, CAP_H) * Cylinder(VENT_D / 2, 2 * ROOF + 1)
    c += Pos(0, 0, CAP_H) * extrude(stroke_text(letter, height=LETTER_H, bold=True), LETTER_RAISE)
    return c


def build():
    d = {"rim_frame": rim_frame(), "tile": tile(), "wand": wand()}
    for L in LETTERS:
        d[f"capsule_{L}"] = capsule(L)
    return d


# ---------------------------------------------------------------- assembly checks
def assembly_checks(parts):
    res = {}
    # 1 mating pairs at nominal and +-0.15 (print error) with the magnet at +-tolerance
    for e in (-0.15, 0.0, 0.15):
        assert MAGNET_POCKET_D + e >= MAGNET_D + MAGNET_TOL + 0.0, ("magnet pocket", e)
        assert MAGNET_POCKET_H + e >= MAGNET_T + MAGNET_TOL - 0.05, ("magnet pocket height", e)
    res["fits"] = {"magnet_pocket_d": MAGNET_POCKET_D, "magnet_pocket_h": MAGNET_POCKET_H, "bridge_d": BRIDGE_D, "vent_d": VENT_D}
    # one pause height for every pocket
    assert abs((SKIN + MAGNET_POCKET_H) - PAUSE_Z) < 1e-9, "wand pocket top != capsule pocket top"
    assert abs(PAUSE_Z / LAYER - round(PAUSE_Z / LAYER)) < 1e-6, "pause not on a layer boundary"
    res["pause"] = {"z_mm": PAUSE_Z, "before_layer": round(PAUSE_Z / LAYER) + 1}
    # 2 holes on the exported solids: pocket centre is empty, skin and floor are solid
    w = parts["wand"]
    assert not w.is_inside((0, 0, PAUSE_Z - 1)) and w.is_inside((0, 0, SKIN / 2)) and w.is_inside((5, 0, HEAD_H - 0.5))
    for L in LETTERS:
        c = parts[f"capsule_{L}"]
        assert not c.is_inside((10, 0, FLOOR + 1)) and c.is_inside((10, 0, FLOOR / 2)) and c.is_inside((10, 0, cap_h(L) - 0.5))
    assert not w.is_inside((HEAD_D / 2 + 8, 0, DOT_DEPTH / 2)), "dot mark missing"
    # 3 the wand passes under the rim between the legs; the card rests on the rim
    span = RIM_OUT - 2 * LEG_W
    assert span >= HEAD_D + 20 and LEG_CLEAR_H >= HEAD_H + 10
    assert (CARD_W - (RIM_OUT - 2 * RIM_W)) / 2 >= CARD_OVERLAP_MIN and CARD_W <= RIM_OUT, "card must overlap the rim by >= 3 mm each side"
    res["frame"] = {"span_between_legs": span, "under_rim": LEG_CLEAR_H, "card_overlap_each_side": (CARD_W - (RIM_OUT - 2 * RIM_W)) / 2}
    # 4 no snap fits; 6 household items fit the capsule pocket (smallest and largest)
    for k, dd in COIN_D.items():
        assert dd + 0.3 <= COIN_POCKET_D and COIN_T[k] <= CAPSULE_POCKET_H - 0.2
    assert 25.0 + 0.5 <= DISC_POCKET_D and 24.0 + 0.5 <= DISC_POCKET_D
    assert CLIP_L_MAX + 0.5 <= CAPSULE_POCKET_D and CORK_T_MAX <= CAPSULE_POCKET_H - 0.2 and FOIL_T_MAX <= CAPSULE_POCKET_H - 0.2
    # 5 the gap the booklet relies on, with the parts printed
    base_card = {c: SKIN + c + FLOOR for c in CARD_T}
    res["gap_on_card_mm"] = base_card
    assert abs(SKIN - P0["skin"]) < 1e-9 and abs(FLOOR - P0["floor"]) < 1e-9 and abs(TILE_H - P0["tile"]) < 1e-9
    bb = parts["tile"].bounding_box()
    assert abs(bb.max.Z - bb.min.Z - TILE_H) < 1e-6
    # 8 raised loads: none (the runner sits on a 60 mm tile stack; a 4-tile stack is 24 mm tall on a 60 mm base)
    res["stack4_tip"] = "no raised load: a stack of 4 tiles is 24 mm tall on a 60 mm square; nothing hangs"
    return res


def oracle():
    zl = MODEL.zlim(P0)
    lo = {**P0, **{k: (v["range"][0] if k in ("chi_eff", "k_side") else v["range"][1]) for k, v in MODEL.ASSUMPTIONS.items()}}
    o = {"stack_low": 11.1, "stack_high": 16.2,
         "_note": "stack_low/high are model.py p05/p95 of stack_at_stop over every assumption range (expected.md); recomputed nominal below with the as-built skin, floor and tile",
         "stack_at_stop_nominal_mm": round(zl - MODEL.base(P0), 1), "zlim_nominal_mm": round(zl, 1),
         "gap_1tile_mm": round(MODEL.base(P0) + TILE_H, 1), "gap_2tile_mm": round(MODEL.base(P0) + 2 * TILE_H, 1),
         "gap_4tile_mm": round(MODEL.base(P0) + 4 * TILE_H, 1),
         "pull_on_card_N": round(MODEL.fz(MODEL.base(P0), P0), 2), "pull_4tile_N": round(MODEL.fz(MODEL.base(P0) + 4 * TILE_H, P0), 3),
         "capsule_sort": {"R": "pulled", "P": "pulled", "C": "not pulled", "F": "not pulled", "K": "not pulled"},
         "stack_heights_mm": {"1 tile": TILE_H, "2 tiles": 2 * TILE_H, "4 tiles": 4 * TILE_H},
         "contents_limits_mm": {"pocket_height": CAPSULE_POCKET_H, "item_thickness_max": CORK_T_MAX,
                                "cork_slice": {"across_max": 25.0, "thick_max": CORK_T_MAX}, "foil": {"flat_disc_across_max": 24.0, "thick_max": FOIL_T_MAX},
                                "clip_length_max": CLIP_L_MAX, "coin_pocket_d": COIN_POCKET_D, "disc_pocket_d": DISC_POCKET_D, "clip_pocket_d": CAPSULE_POCKET_D},
         "wand_orientation": "the face with three dots goes against the card (magnet side, 1.0 mm skin)",
         "profile_runner": ["on the card: follows", "1 tile: follows", "2 tiles: either way", "4 tiles: stays"]}
    return o


PRINT = {
    "rim_frame": ("rim frame (open square 146 mm, 6 mm rim, 4 hollow legs 25 mm)", "1", "rim top (card side) on the bed, legs up; brim 5 mm"),
    "tile": ("tile (open-bottom shell 60 × 60 × 6)", "4", "top face on the bed, open side up"),
    "wand": ("wand (head Ø 32 with sealed magnet, handle, 3 dots)", "1",
             "skin face (3 dots) on the bed"),
}
for _L in LETTERS:
    PRINT[f"capsule_{_L}"] = (f"capsule {_L} (Ø 36, sealed pocket, raised letter {_L})", "1",
                              "floor on the bed, letter up")


def write_outputs(parts, res):
    pj = []
    for n, s in parts.items():
        bb = s.bounding_box()
        q = 4 if n == "tile" else 1
        e = {"id": n, "name": n.replace("_", " "), "qty": q,
             "bbox_mm": [round(bb.max.X - bb.min.X, 2), round(bb.max.Y - bb.min.Y, 2), round(bb.max.Z - bb.min.Z, 2)],
             "min_wall_mm": {"rim_frame": LEG_WALL, "tile": TILE_WALL, "wand": SKIN}.get(n, FLOOR),
             "role": {"rim_frame": "frame", "tile": "spacer", "wand": "magnet holder"}.get(n, "sealed sample"),
             "load_path": n == "rim_frame", "small": False,
             "marks": {"rim_frame": ["none"], "tile": ["none"],
                       "wand": ["three dots 4 mm, 0.8 mm deep, on the skin face of the handle: this face to the card"]}.get(
                 n, [f"raised letter {n[-1]}, 14 mm tall, 1.0 mm high, on top"]),
             "print_face": PRINT[n][2].split(";")[0],
             "infill": "15 % (stock)"}
        if n == "wand" or n.startswith("capsule"):
            e["print_pause"] = (f"print pause before the layer at {PAUSE_Z:.1f} mm (layer {res['pause']['before_layer']} at 0.20 mm); "
                                + ("drop the magnet in last" if n == "wand" else f"drop in {CONTENTS[n[-1]]}"))
            e["contract_part"] = "wand" if n == "wand" else "capsule"
        pj.append(e)
    json.dump(pj, open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(oracle(), open(os.path.join(HERE, "oracle.json"), "w"), indent=1, ensure_ascii=False)
    feats = [
        {"part": "rim_frame", "feature": "rim top (card rests here, taped at two corners)", "xyz": [0, RIM_OUT / 2 - RIM_W / 2, 0], "face": "bed face (top in use)"},
        {"part": "rim_frame", "feature": "leg", "xyz": [(RIM_OUT - LEG_W) / 2, (RIM_OUT - LEG_W) / 2, RIM_T + LEG_CLEAR_H], "face": "leg end (on the table in use)"},
        {"part": "rim_frame", "feature": "gap under the rim side (wand passes)", "xyz": [0, RIM_OUT / 2, RIM_T + LEG_CLEAR_H / 2], "face": "side"},
        {"part": "tile", "feature": "top (runner sits here)", "xyz": [0, 0, 0], "face": "bed face (top in use)"},
        {"part": "wand", "feature": "magnet (sealed) under the skin", "xyz": [0, 0, SKIN], "face": "skin face"},
        {"part": "wand", "feature": "orientation mark: three dots on the magnet side; hold this face up against the card", "xyz": [HEAD_D / 2 + 17, 0, 0], "face": "skin face"},
        {"part": "wand", "feature": "handle end", "xyz": [WAND_L - HEAD_D / 2, 0, HEAD_H / 2], "face": "side"},
        {"part": "capsule_F", "feature": "pocket: foil pressed into a flat disc <= 24 mm across, <= 5 mm thick", "xyz": [0, 0, FLOOR], "face": "inside"},
        {"part": "capsule_K", "feature": "pocket: card pad of 17 mm squares, <= 5 mm thick", "xyz": [0, 0, FLOOR], "face": "inside"},
    ] + [{"part": f"capsule_{L}", "feature": f"letter {L}", "xyz": [0, 0, round(cap_h(L) + LETTER_RAISE, 2)], "face": "top"} for L in LETTERS]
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
