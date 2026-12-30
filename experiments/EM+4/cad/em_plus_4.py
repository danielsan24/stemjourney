#!/usr/bin/env python3
"""EM+4 Leaves That Push Apart: parametric part (build123d).

One part: a round lid for a pot cut from a drinks bottle. On top a raised square shows where the foil goes; a shallow groove holds the
flat half of a bent paper clip so that it cannot turn, and a slot lets the other half hang down as a hook for two foil leaves. The
plastic lid keeps the charge in foil, clip and leaves. Arcs underneath help to set the lid in the middle of the pot.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-086): no outside geometry.
Run:  .venv/bin/python experiments/EM+4/cad/em_plus_4.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Polygon, Pos, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
LID_D = 120.0
LID_T = 2.0
LID_EDGE = 0.6            # top edge, so tape folds over without tearing
BED_EDGE = 0.4            # first-layer chamfer
PAD = 70.0                # raised square = size of the foil square
PAD_T = 1.2
PAD_R = 3.0
SLOT_X, SLOT_Y = 5.0, 12.0     # slot for the hanging half of the clip: free fit, the clip drops through
SLOT_EDGE = 0.4
GROOVE_W = 12.0           # free fit for the flat half of the clip
GROOVE_D = 0.4            # two layers of 0.20 mm, well under the thinnest wire, so the foil always lies on the wire
RINGS = (80.0, 90.0, 100.0, 110.0)     # underside: middle the pot by eye
RING_W, RING_D = 1.2, 0.6
RING_ARC = 14.0           # the rings are short arcs, so nothing has to be bridged
MARK_D = 0.6
WORD_X = 44.0             # middle of the word LOOK
ARROW_X = 49.0            # tip of the arrow, it points at the leaves
MARK_H = 5.0
ARROW_L, ARROW_W = 5.0, 8.0
# things that are not printed
POT_D = (80.0, 110.0)     # bottle, outside
POT_T = (0.2, 0.5)
POT_H = 150.0             # cut this far above the table
FOOT_RISE = 28.0          # highest point of a bottle's bottom inside; assumed, not measured
WIRE_D = (0.8, 1.2)       # paper clip, about 3 cm long
CLIP_W = (5.0, 10.0)      # width of a clip
CLIP_L = (28.0, 35.0)
HOOK_W = (3.5, 8.0)       # width of its inner loop
HANG = (18.0, 32.0)       # how far the hook reaches below the top of the raised square
LEAF_L, LEAF_W = 70.0, 5.0
LEAF_TOP = 5.0            # foil above the hole
HOLE_D = 2.0              # hole poked with a pencil point
INTER_MACHINE_VARIATION_MM = 0.15
PLA = 1.24                # g/cm3

_spec = importlib.util.spec_from_file_location("em_plus_4_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

UP = (Align.CENTER, Align.CENTER, Align.MIN)
TOP = LID_T + PAD_T


def lid():
    """print orientation = use orientation: flat side with the arcs on the bed, raised square up. x = towards the person who looks; leaves open along y"""
    p = Cylinder(LID_D / 2, LID_T, align=UP)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), LID_EDGE)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), BED_EDGE)
    p += Pos(0, 0, LID_T) * fillet(Box(PAD, PAD, PAD_T, align=UP).edges().filter_by(Axis.Z), PAD_R)
    # groove for the flat half of the clip: from the slot out through the edge of the raised square
    p -= Pos(PAD / 4 + 1, 0, TOP - GROOVE_D) * Box(PAD / 2 + 2, GROOVE_W, 2 * GROOVE_D, align=UP)
    p -= Box(SLOT_X, SLOT_Y, 4 * TOP)
    p -= _slot_edge()
    for d in RINGS:
        ring = Cylinder(d / 2 + RING_W / 2, RING_D, align=UP) - Cylinder(d / 2 - RING_W / 2, RING_D, align=UP)
        for x, y in ((-1, 0), (0, 1), (0, -1)):                 # short arcs, back, left and right: none under the word LOOK
            p -= ring & Pos(x * LID_D / 4, y * LID_D / 4, 0) * Box(LID_D / 2 if x else RING_ARC, LID_D / 2 if y else RING_ARC, 4 * LID_T)
    word = extrude(stroke_text("L00K", height=MARK_H), amount=2 * MARK_D)      # LOOK (the stroke font has no letter O, its zero is the same shape); read by the person who looks from the front
    p -= Pos(WORD_X, 0, LID_T - MARK_D) * Rot(0, 0, 90) * word
    arrow = Polygon((ARROW_X, 0), (ARROW_X + ARROW_L, -ARROW_W / 2), (ARROW_X + ARROW_L, ARROW_W / 2), align=None)
    p -= Pos(0, 0, LID_T - MARK_D) * extrude(arrow, amount=2 * MARK_D)
    return p


def _slot_edge():
    """bevel round the slot on the bed side: no first-layer lip that catches the wire"""
    b = Box(SLOT_X + 2 * SLOT_EDGE, SLOT_Y + 2 * SLOT_EDGE, SLOT_EDGE, align=UP)
    return chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), SLOT_EDGE * 0.99)


def posed(wire=1.0, clip_w=8.0, clip_l=31.0, hook_w=5.5, hang=25.0, pot_d=90.0, spread=0.0):
    """things that are not printed, in lid coordinates (underside of the lid = 0). Boxes stand for wires; spread = degrees of each leaf"""
    r, out = wire / 2, {}
    z0 = TOP - GROOVE_D + r                                   # flat half lies in the groove
    bar = lambda x0, x1, y0, y1, za, zb: Pos((x0 + x1) / 2, (y0 + y1) / 2, (za + zb) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(zb - za))
    w, h = clip_w / 2 - r, hook_w / 2 - r
    flat = bar(0, clip_l - r, -w - r, -w + r, z0 - r, z0 + r) + bar(clip_l - wire, clip_l, -w - r, w + r, z0 - r, z0 + r)
    flat += bar(clip_l * 0.35, clip_l - r, w - r, w + r, z0 - r, z0 + r) + bar(-r, r, -w - r, h + r, z0 - r, z0 + r)
    zb = TOP - hang
    hook = bar(-r, r, h - r, h + r, zb, z0) + bar(-r, r, -h - r, h + r, zb, zb + wire) + bar(-r, r, -h - r, -h + r, zb, -6.0)
    out["clip"] = flat + hook
    leaf = Pos(0, 0, -(LEAF_L - LEAF_TOP) / 2) * Box(LEAF_W, 0.1, LEAF_L + LEAF_TOP)
    leaf -= Rot(90, 0, 0) * Cylinder(HOLE_D / 2, 1)
    for name, side in (("leaf_left", -1), ("leaf_right", 1)):
        out[name] = Pos(0, side * 0.6, zb + wire - HOLE_D / 2) * Rot(side * spread, 0, 0) * leaf
    out["pot"] = Pos(0, 0, -POT_H) * (Cylinder(pot_d / 2, POT_H, align=UP) - Cylinder(pot_d / 2 - POT_T[1], POT_H, align=UP))
    out["foil"] = Pos(0, 0, TOP - GROOVE_D + wire) * Box(PAD, PAD, 0.05, align=UP)
    return out


def assembly_checks(p):
    out, tol = {}, INTER_MACHINE_VARIATION_MM
    assert len(p.solids()) == 1
    bb = p.bounding_box()
    assert abs(bb.min.Z) < 1e-6 and all(abs(a - b) < 0.01 for a, b in zip((bb.size.X, bb.size.Y, bb.size.Z), (LID_D, LID_D, TOP)))
    # slot open right through, groove open to the edge of the square, floor under the groove
    for z in (0.1, LID_T / 2, TOP - 0.1):
        for y in (0, SLOT_Y / 2 - 0.3):
            assert not p.is_inside((0, y, z))
    for x in (SLOT_X / 2 + 1, PAD / 4, PAD / 2 - 0.5):
        for y in (0, GROOVE_W / 2 - 0.3, -GROOVE_W / 2 + 0.3):
            assert not p.is_inside((x, y, TOP - GROOVE_D / 2)) and p.is_inside((x, y, TOP - GROOVE_D - 0.3))
    assert p.is_inside((-PAD / 4, 0, TOP - 0.2))
    # clip: every size drops through the slot, lies in the groove and stands proud of it, so the foil touches the wire
    out["room_hook_in_slot_mm"] = [round(SLOT_Y - HOOK_W[1] - tol, 2), round(SLOT_X - WIRE_D[1] - tol, 2)]
    out["room_clip_in_groove_mm"] = round(GROOVE_W - CLIP_W[1] - tol, 2)
    out["wire_proud_of_groove_mm"] = [round(WIRE_D[0] - GROOVE_D - tol, 2), round(WIRE_D[1] - GROOVE_D + tol, 2)]
    assert min(out["room_hook_in_slot_mm"]) >= 0.35 and out["room_clip_in_groove_mm"] >= 0.35 and out["wire_proud_of_groove_mm"][0] >= 0.2
    assert CLIP_L[0] > SLOT_X / 2 + 10                  # the flat half cannot follow through the slot: it is longer than the slot is wide
    # pot: lid covers the cut edge of every allowed bottle; the leaves clear the bottom at the longest hook
    out["lid_over_pot_edge_mm"] = [round((LID_D - d) / 2, 1) for d in POT_D[::-1]]
    assert out["lid_over_pot_edge_mm"][0] >= 4 and min(RINGS) <= POT_D[0] and max(RINGS) >= POT_D[1]
    out["leaf_tips_above_pot_bottom_mm"] = [round(POT_H + TOP - h - LEAF_L - FOOT_RISE, 1) for h in HANG[::-1]]
    assert out["leaf_tips_above_pot_bottom_mm"][0] >= 10
    # leaves and wall: opening of the middle home in the narrowest bottle
    tip = MODEL.gap(MODEL.base()) / 2
    out["leaf_tip_to_wall_at_rubbed_bottle_mm"] = round(POT_D[0] / 2 - POT_T[1] - tip, 1)
    assert out["leaf_tip_to_wall_at_rubbed_bottle_mm"] > 5
    # hole in a leaf: free to tilt on the wire
    out["leaf_can_tilt_deg"] = round(math.degrees(math.acos(WIRE_D[1] / HOLE_D)))
    assert out["leaf_can_tilt_deg"] >= 40
    # posed: nothing cuts into the lid or the pot, leaves closed and open, small and large clip and bottle
    for wire, cw, cl, hw, hang in ((1.0, 8.0, 31.0, 5.5, 25.0), (WIRE_D[0], CLIP_W[0], CLIP_L[0], HOOK_W[0], HANG[0]), (WIRE_D[1], CLIP_W[1], CLIP_L[1], HOOK_W[1], HANG[1])):
        for d in POT_D:
            for spread in (0.0, 15.0):
                q = posed(wire, cw, cl, hw, hang, d, spread)
                for name in ("clip", "leaf_left", "leaf_right", "pot"):
                    both = p & q[name]
                    assert both is None or both.volume < 1.0, (name, both.volume)
                for name in ("leaf_left", "leaf_right"):
                    both = q["pot"] & q[name]
                    assert both is None or both.volume < 0.01
    m = p.volume * PLA / 1000
    out["lid_solid_mass_g"] = round(m, 1)
    out["thinnest_floor_mm"] = {"over a ring": round(LID_T - RING_D, 2), "under a mark": round(LID_T - MARK_D, 2)}
    assert all(p.is_inside((r / 2, y, RING_D / 2)) for r in RINGS for y in (0, 8, -8))        # no arc under the word
    assert not any(p.is_inside((-r / 2, 0, RING_D / 2)) for r in RINGS)
    return out


def main():
    import trimesh
    p = lid()
    chk = assembly_checks(p)
    print(json.dumps(chk, indent=1))
    m = trimesh.load(export_part(p, os.path.join(HERE, "out"), "lid"), force="mesh")
    bbox = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"foil_side": PAD, "leaf_l": LEAF_L, "leaf_w": LEAF_W}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 1e-6}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0, h = MODEL.base(), MODEL.homes()
    damp, dirty = MODEL.homes({"_damp": True}), MODEL.homes({"_dirty": True})
    pct = lambda x: round(100 * x)
    word = lambda mm: "push apart" if mm >= MODEL.SEEN_MM else "hang still"
    orc = {"leaves_bottle_not_rubbed": word(MODEL.gap(p0, p0["stray"])), "leaves_bottle_rubbed": word(MODEL.gap(p0)), "leaves_after_finger_trick": word(MODEL.gap_kept(p0)),
           "homes_first_go_pct": pct(h["first"]), "homes_after_help_rows_pct": pct(h["helped"]), "homes_still_when_not_rubbed_pct": pct(h["no_plain"]),
           "homes_first_go_damp_day_pct": pct(damp["first"]), "homes_after_help_rows_damp_day_pct": pct(damp["helped"]), "homes_first_go_bottle_not_rinsed_pct": pct(dirty["first"]),
           "first_go_of_20_homes": round(20 * h["first"]), "damp_day_of_20_homes": round(20 * damp["first"]), "finger_trick_of_20_homes": round(20 * h["kept"]),
           "homes_finger_trick_pct": pct(h["kept"]),
           "tips_open_mm_5_50_95": [round(x) for x in h["gap"]], "first_movement_mm_5_25_50_75_95": [round(x) for x in h["high"]],
           "first_movement_cm_middle_half": [round(h["high"][1] / 10), round(h["high"][3] / 10)],
           "tips_open_cm_middle": round(h["gap"][1] / 10),
           "foil_kV_where_the_bottle_stops_50_95": [round(x, 1) for x in h["kv"][:2]], "tick_mJ_middle_and_most": [round(x, 2) for x in h["mj"]],
           "door_handle_spark_mJ_person_100pF_5kV": round(0.5 * 100e-12 * 5000 ** 2 * 1e3, 2),
           "lid_mm": LID_D, "foil_square_cm": PAD / 10, "leaf_cut_cm": [(LEAF_L + LEAF_TOP) / 10, LEAF_W / 10], "hole_from_top_cm": LEAF_TOP / 10, "pot_height_cm": POT_H / 10,
           "bottle_diameter_cm": [POT_D[0] / 10, POT_D[1] / 10],
           "profile_not_rubbed": ["bottle high above", "comes down slowly", "one finger above the foil", "leaves hang still"],
           "profile_rubbed": ["bottle high above", "comes down slowly", "leaves push apart", "bottle goes up", "leaves fall back"]}
    print(json.dumps(orc))
    assert orc["leaves_bottle_not_rubbed"] == "hang still" and orc["leaves_bottle_rubbed"] == "push apart"
    assert orc["homes_first_go_pct"] >= 85 and orc["homes_after_help_rows_pct"] >= 95
    assert orc["tick_mJ_middle_and_most"][1] < orc["door_handle_spark_mJ_person_100pF_5kV"] / 5

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("lid", "raised_square", (0, -PAD / 4, TOP), "top of the raised square: the foil square lies here")
    f("lid", "raised_square_corner", (PAD / 2 - 1, -PAD / 2 + 1, TOP), "corner of the raised square, front right")
    f("lid", "square_side_left", (0, -PAD / 2, TOP), "left side of the square, seen by the person who looks: tape the foil here")
    f("lid", "square_side_right", (0, PAD / 2, TOP), "right side of the square: tape the foil here")
    f("lid", "slot", (0, 0, TOP), "slot in the middle: the hanging half of the clip goes down here")
    f("lid", "slot_below", (0, 0, 0), "slot seen from below")
    f("lid", "groove", (PAD / 4, 0, TOP - GROOVE_D), "shallow groove: the flat half of the clip lies here")
    f("lid", "groove_end", (PAD / 2, 0, TOP - GROOVE_D), "open end of the groove at the edge of the square")
    f("lid", "word_look", (WORD_X, 0, LID_T), "the word LOOK, cut in; whoever reads it sees the leaves from the right side")
    f("lid", "arrow", (ARROW_X, 0, LID_T), "tip of the arrow, it points at the leaves")
    f("lid", "rim_front", (LID_D / 2, 0, LID_T / 2), "rim at the word LOOK")
    f("lid", "rim_back", (-LID_D / 2, 0, LID_T / 2), "rim, back: tape to the pot")
    f("lid", "rim_left", (0, -LID_D / 2, LID_T / 2), "rim, left: tape to the pot")
    f("lid", "rim_right", (0, LID_D / 2, LID_T / 2), "rim, right: tape to the pot")
    f("lid", "ring_90", (0, -45.0, 0), "underside, left: second arc from the middle, on a ring 90 mm across")
    f("lid", "ring_outer", (0, -55.0, 0), "underside, left: outer arc, on a ring 110 mm across")
    zb = TOP - 25.0
    f("not_printed", "hook_bottom", (0, 0, zb), "lowest point of the paper clip under the lid (clip 31 mm long); both leaves hang here")
    f("not_printed", "hook_open_end", (0, -2.25, -6.0), "open end of the hook: the leaves slip on here")
    f("not_printed", "leaf_tip_left", (0, -0.6, zb - LEAF_L), "tip of the left leaf, hanging")
    f("not_printed", "leaf_tip_right", (0, 0.6, zb - LEAF_L), "tip of the right leaf, hanging")
    f("not_printed", "pot_foot", (0, 0, -POT_H), "middle of the bottom of the pot, on the table")
    f("not_printed", "bottle_axis_one_finger", (0, 0, TOP + 15 + 45), "axis of a lying bottle, 90 mm across, one finger above the foil")
    parts = [{"id": "lid", "name": "lid", "qty": 1, "load_path": False, "small": False, "marks": ["LOOK", "arrow", "four rings of short arcs underneath"], "bbox_mm": bbox, "min_wall_mm": round(LID_T - RING_D, 2),
              "role": "closes the pot, keeps the charge in the foil, holds the paper-clip hook", "print_face": "flat side with the arcs on the bed, raised square up"}]
    rows = {"lid": ["lid", "1", "flat, raised square up"]}
    for name, d in (("oracle", orc), ("features", feats), ("parts", parts), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, name + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
