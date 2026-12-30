#!/usr/bin/env python3
"""EM+5 Charge You Can Carry: parametric parts (build123d).

Two parts. The pad frame is an open grid: a flat sheet cut from a plastic bottle is taped on it, 5 mm of air above the table (on the
table itself the sheet's charge is mostly spent on the table; see ../model.py). It is also the template for cutting the sheet. The
plate is a disc with a long handle and a knob in one piece; the disc is wrapped in kitchen foil, the bare handle keeps the charge
away from the hand.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-325): no outside geometry.
Run:  .venv/bin/python experiments/EM+5/cad/em_plus_5.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Pos, chamfer, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
# pad frame
FRAME_L, FRAME_W = 110.0, 100.0   # long side goes round the bottle, short side along it
FRAME_H = 5.0             # height of the sheet above the table
RIM_W = 6.0               # flat rim that the sheet is taped to
RIB_W = 2.4               # inner ribs, they carry the sheet while it is rubbed
RIBS_L, RIBS_W = 3, 3     # inner ribs across the long side, across the short side
CORNER_R = 8.0            # round corners: the sheet is cut round them, so it has no sharp corner either
RIM_EDGE = 1.0            # top edge, so the tape folds over without tearing
BED_EDGE = 0.4            # first-layer chamfer
# plate
PLATE_D = 80.0
PLATE_T = 3.0
PLATE_EDGE = 0.8          # both edges: the foil folds round without tearing
STEM_D = 14.0
ROOT_FLARE = 5.0          # 45 degree cone where the stem meets the disc
KNOB_D = 34.0             # at least 30 across
KNOB_T = 8.0
KNOB_EDGE = 2.0
PLATE_H = 120.0           # over all
LEAN = 0.90               # mm outwards per mm of height under the knob: 42 degrees from upright (rule: 45 or less)
# things that are not printed
SHEET_T = (0.2, 0.5)      # bottle wall
FOIL_ROOM = 1.0           # foil folds round the edge of the plate, each side
TAPE_ON_SHEET = 8.0       # the tape covers this much of the sheet at most
TAPE_W_MIN = 15.0         # width of the tape: over the sheet, down the side and round under the frame
FOIL_SQUARE = 140.0       # side of the foil square: its sides just reach the foot of the stem
STRIP_L, STRIP_W, STRIP_TAPED = 100.0, 10.0, 20.0
HAND_CLEAR_MIN = 60.0     # bare plastic between the foil and the lowest finger on the knob
INTER_MACHINE_VARIATION_MM = 0.15
PLA, WALLS = 1.24, 0.85   # g/cm3; two wall loops of the stock profile
SIDE_PUSH = 10.0          # N sideways at the knob while the plate is pressed on the pad
LAYER_STRENGTH = 25.0     # MPa across the layers of PLA; assumed, not measured

_spec = importlib.util.spec_from_file_location("em_plus_5_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

UP = (Align.CENTER, Align.CENTER, Align.MIN)
KNOB_CONE = (KNOB_D - STEM_D) / 2 / LEAN
KNOB_Z = PLATE_H - KNOB_T - KNOB_CONE          # where the knob starts to widen


def rib_places(length, count):
    """centres of the inner ribs, evenly between the two rims"""
    return [length * (i / (count + 1) - 0.5) for i in range(1, count + 1)]


def pad_frame():
    """print orientation = use orientation, flat on the bed"""
    outer = fillet(Box(FRAME_L, FRAME_W, FRAME_H, align=UP).edges().filter_by(Axis.Z), CORNER_R)
    outer = chamfer(outer.faces().sort_by(Axis.Z)[-1].edges(), RIM_EDGE)
    outer = chamfer(outer.faces().sort_by(Axis.Z)[0].edges(), BED_EDGE)
    f = outer - Box(FRAME_L - 2 * RIM_W, FRAME_W - 2 * RIM_W, 3 * FRAME_H)
    for x in rib_places(FRAME_L, RIBS_L):
        f += Pos(x, 0, 0) * Box(RIB_W, FRAME_W - RIM_W, FRAME_H, align=UP)
    for y in rib_places(FRAME_W, RIBS_W):
        f += Pos(0, y, 0) * Box(FRAME_L - RIM_W, RIB_W, FRAME_H, align=UP)
    return f


def plate():
    """print orientation = use orientation: disc on the bed, knob up"""
    d = Cylinder(PLATE_D / 2, PLATE_T, align=UP)
    d = chamfer(d.faces().sort_by(Axis.Z)[-1].edges() + d.faces().sort_by(Axis.Z)[0].edges(), PLATE_EDGE)
    d += Pos(0, 0, PLATE_T) * Cone(STEM_D / 2 + ROOT_FLARE, STEM_D / 2, ROOT_FLARE, align=UP)
    d += Pos(0, 0, PLATE_T - 1) * Cylinder(STEM_D / 2, PLATE_H - PLATE_T - 1, align=UP)
    d += Pos(0, 0, KNOB_Z) * Cone(STEM_D / 2, KNOB_D / 2, KNOB_CONE, align=UP)
    knob = Pos(0, 0, PLATE_H - KNOB_T) * Cylinder(KNOB_D / 2, KNOB_T, align=UP)
    return d + fillet(knob.faces().sort_by(Axis.Z)[-1].edges(), KNOB_EDGE)


def assembly_checks(frame, pl):
    out, tol = {}, INTER_MACHINE_VARIATION_MM
    for part, size in ((frame, (FRAME_L, FRAME_W, FRAME_H)), (pl, (PLATE_D, PLATE_D, PLATE_H))):
        assert len(part.solids()) == 1
        bb = part.bounding_box()
        assert abs(bb.min.Z) < 1e-6 and all(abs(a - b) < 0.01 for a, b in zip((bb.size.X, bb.size.Y, bb.size.Z), size))
    # frame: open cells right through, ribs in place, the sheet lies on one flat top
    xs, ys = rib_places(FRAME_L, RIBS_L), rib_places(FRAME_W, RIBS_W)
    cx, cy = (xs[0] + xs[1]) / 2, (ys[0] + ys[1]) / 2
    for z in (0.2, FRAME_H / 2, FRAME_H - 0.2):
        assert not frame.is_inside((cx, cy, z))
        assert frame.is_inside((xs[0], cy, z)) and frame.is_inside((cx, ys[0], z)) and frame.is_inside((0, FRAME_W / 2 - RIM_W / 2, z))
    top = [f for f in frame.faces() if abs(f.center().Z - FRAME_H) < 1e-6]
    out["frame_top_area_share_pct"] = round(100 * sum(f.area for f in top) / (FRAME_L * FRAME_W))
    out["widest_open_cell_mm"] = round(max(xs[1] - xs[0], ys[1] - ys[0]) - RIB_W, 1)
    # the wrapped plate lies wholly on the sheet, off the tape on both sides
    room = lambda side: (side - PLATE_D) / 2 - FOIL_ROOM - TAPE_ON_SHEET - tol
    out["room_plate_to_tape_mm"] = [round(room(FRAME_L), 2), round(room(FRAME_W), 2)]
    assert min(out["room_plate_to_tape_mm"]) > 0
    out["tape_left_to_fold_under_mm"] = round(TAPE_W_MIN - TAPE_ON_SHEET - FRAME_H - SHEET_T[1], 1)
    assert out["tape_left_to_fold_under_mm"] >= 1
    # plate resting on the pad: thinnest and thickest sheet, nothing cuts into anything
    for t in SHEET_T:
        sheet = Pos(0, 0, FRAME_H) * Box(FRAME_L, FRAME_W, t, align=UP)
        posed = Pos(0, 0, FRAME_H + t) * pl
        for a, b in ((frame, sheet), (sheet, posed), (frame, posed)):
            both = a & b
            assert both is None or both.volume < 1.0
    # foil square covers underside, edge and the whole top up to the stem
    out["foil_reaches_to_mm_from_stem_axis"] = round(PLATE_D / 2 - (FOIL_SQUARE / 2 - PLATE_D / 2 - PLATE_T), 1)
    assert STEM_D / 2 <= out["foil_reaches_to_mm_from_stem_axis"] <= PLATE_D / 2 - 20      # the touch point is well on the foil
    # bare plastic between the foil and the hand on the knob
    out["bare_handle_mm"] = round(KNOB_Z - PLATE_T - ROOT_FLARE, 1)
    assert out["bare_handle_mm"] >= HAND_CLEAR_MIN
    # nothing under 30 mm if the stem ever broke
    out["smallest_piece_if_the_stem_snaps_mm"] = min(PLATE_D, KNOB_D)
    assert out["smallest_piece_if_the_stem_snaps_mm"] >= 30
    # stem, printed upright, two wall loops only
    ri, ro = STEM_D / 2 - WALLS, STEM_D / 2
    out["stem_bending_MPa_at_10_N_sideways"] = round(SIDE_PUSH * (PLATE_H - PLATE_T) * ro / (math.pi / 4 * (ro ** 4 - ri ** 4)), 1)
    assert out["stem_bending_MPa_at_10_N_sideways"] < LAYER_STRENGTH / 2
    m = pl.volume * PLA / 1000
    out["plate_solid_mass_g"], out["frame_solid_mass_g"] = round(m, 1), round(frame.volume * PLA / 1000, 1)
    out["push_that_tips_the_standing_plate_N"] = round(m * 9.81e-3 * (PLATE_D / 2 - PLATE_EDGE) / PLATE_H, 3)
    out["overhang_deg"] = round(math.degrees(math.atan(LEAN)), 1)
    return out


def main():
    import trimesh
    frame, pl = pad_frame(), plate()
    chk = assembly_checks(frame, pl)
    print(json.dumps(chk, indent=1))
    bbox = {}
    for name, part in (("pad_frame", frame), ("plate", pl)):
        m = trimesh.load(export_part(part, os.path.join(HERE, "out"), name), force="mesh")
        bbox[name] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"plate_d": PLATE_D, "pad_h": FRAME_H, "strip_l": STRIP_L, "strip_w": STRIP_W}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 1e-6}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0, h = MODEL.base(), MODEL.homes()
    pct = lambda x: round(100 * x)
    swings = lambda touch: "swings over" if MODEL.kilovolts(p0, touch) >= MODEL.swing_kv(p0, p0["fingers"]) else "hangs still"
    orc = {"strip_no_touch": swings(False), "strip_touch": swings(True),
           "homes_first_go_pct": pct(h["first"]), "homes_after_help_rows_pct": pct(h["helped"]),
           "homes_strip_still_without_touch_pct": pct(h["no_touch_no"]),
           "homes_first_go_flat_on_table_pct": pct(MODEL.homes({"_table": True})["first"]),
           "homes_first_go_damp_day_pct": pct(MODEL.homes({"_damp": True})["first"]),
           "reach_touch_mm_5_50_95": [round(x) for x in h["reach"]], "reach_no_touch_mm_5_50_95": [round(x) for x in h["reach_no"]],
           "lifts_from_one_rubbing_10_25_50_90": h["lifts"], "homes_5_lifts_or_more_pct": pct(h["lifts5"]), "homes_10_lifts_or_more_pct": pct(h["lifts10"]),
           "plate_kV_middle_and_most": [round(h["kv"][1], 1), round(h["kv"][2], 1)], "tick_mJ_middle_and_most": [round(x, 2) for x in h["mj"]],
           "door_handle_spark_mJ_person_100pF_5kV": round(0.5 * 100e-12 * 5000 ** 2 * 1e3, 2),
           "first_go_of_20_homes": round(20 * h["first"]), "damp_day_of_20_homes": round(20 * MODEL.homes({"_damp": True})["first"]),
           "ten_lifts_of_20_homes": round(20 * h["lifts10"]), "swings_from_cm_low": round(h["reach"][0] / 10), "swings_from_cm_high": round(h["reach"][2] / 10),
           "without_touch_cm_most": round(h["reach_no"][2] / 10),
           "frame_mm": [FRAME_L, FRAME_W, FRAME_H], "plate_mm": PLATE_D, "plate_height_mm": PLATE_H, "knob_mm": KNOB_D,
           "foil_square_cm": FOIL_SQUARE / 10, "strip_cut_cm": [(STRIP_L + STRIP_TAPED) / 10, STRIP_W / 10], "strip_free_cm": STRIP_L / 10,
           "profile_no_touch": ["plate on the pad", "lift", "strip hangs still"],
           "profile_touch": ["plate on the pad", "touch the foil", "finger away", "lift", "strip swings over"]}
    print(json.dumps(orc))
    assert orc["strip_no_touch"] == "hangs still" and orc["strip_touch"] == "swings over"
    assert orc["homes_first_go_pct"] >= 80 and orc["homes_after_help_rows_pct"] >= 95
    assert orc["tick_mJ_middle_and_most"][1] < orc["door_handle_spark_mJ_person_100pF_5kV"] / 5

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("pad_frame", "sheet_centre", (0, 0, FRAME_H), "level where the bottle sheet lies; the plate is set down here")
    f("pad_frame", "short_side", (FRAME_L / 2, 0, FRAME_H / 2), "short side, right: the sheet curls up here, tape these two sides first")
    f("pad_frame", "short_side_left", (-FRAME_L / 2, 0, FRAME_H / 2), "short side, left: tape this one first too")
    f("pad_frame", "long_side", (0, -FRAME_W / 2, FRAME_H / 2), "long side, front: tape second; one hand holds the frame here while rubbing")
    f("pad_frame", "long_side_back", (0, FRAME_W / 2, FRAME_H / 2), "long side, back: tape second")
    f("pad_frame", "corner", (FRAME_L / 2 - CORNER_R * (1 - math.sqrt(0.5)), -FRAME_W / 2 + CORNER_R * (1 - math.sqrt(0.5)), FRAME_H), "round corner, front right")
    f("pad_frame", "rib_crossing", (rib_places(FRAME_L, RIBS_L)[0], rib_places(FRAME_W, RIBS_W)[0], FRAME_H), "crossing of two inner ribs")
    f("plate", "underside", (0, 0, 0), "flat underside, foil lies smooth here")
    f("plate", "edge", (0, -PLATE_D / 2, PLATE_T / 2), "edge, front: the foil folds round here")
    f("plate", "edge_right", (PLATE_D / 2, 0, PLATE_T / 2), "edge, right: held beside the strip")
    f("plate", "touch_point", (0, -(PLATE_D / 2 - 12), PLATE_T), "top of the disc near the edge: one finger touches the foil here")
    f("plate", "stem_middle", (0, -STEM_D / 2, (PLATE_T + ROOT_FLARE + KNOB_Z) / 2), "bare stem, front: no foil, no fingers")
    f("plate", "knob_side", (0, -KNOB_D / 2, PLATE_H - KNOB_T / 2), "side of the knob, front: fingers hold here")
    f("plate", "knob_under", (0, -(STEM_D + KNOB_D) / 4, KNOB_Z + KNOB_CONE / 2), "sloping underside of the knob")
    f("plate", "knob_top", (0, 0, PLATE_H), "top of the knob")
    common = {"qty": 1, "load_path": False, "small": False, "marks": []}
    parts = [{"id": "pad_frame", "name": "pad frame", **common, "bbox_mm": bbox["pad_frame"], "min_wall_mm": RIB_W, "role": "holds the bottle sheet flat, 5 mm above the table; template for cutting it", "print_face": "flat on the bed, larger bevel up"},
             {"id": "plate", "name": "plate", **common, "bbox_mm": bbox["plate"], "min_wall_mm": PLATE_T, "role": "wrapped in foil, carries the charge; held by the knob", "print_face": "disc on the bed, knob up"}]
    rows = {"pad_frame": ["pad frame", "1", "flat, as it lies on the plate"], "plate": ["plate", "1", "disc on the bed, knob up"]}
    for name, d in (("oracle", orc), ("features", feats), ("parts", parts), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, name + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
