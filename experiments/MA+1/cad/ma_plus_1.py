#!/usr/bin/env python3
"""MA+1 How Many Pointy Cups Fill the Box?: parametric parts (build123d).

Four open, hollow parts in two pairs: a square box with a pyramid, a round box with a cone. In each pair the mouth and the inside
depth are the same. All four stand equally tall. While one pair is in use, the box of the other pair is the stand: the pyramid
sits tip-down in the round box, the cone tip-down in the square box, by their own weight.
The inside of a cup runs to a point; outside the tip is 6 mm wide and blunt, so the wall grows thicker towards it.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-321): no outside geometry.
Run:  .venv/bin/python experiments/MA+1/cad/ma_plus_1.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Circle, Pos, Rectangle, RectangleRounded, Rot, chamfer, extrude, loft

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
MOUTH = 50.0              # inside width (square) or diameter (round) of all four mouths
DEPTH = 48.0              # inside depth of all four parts
FLOOR = 1.2               # box floor, 6 layers; the same amount of solid plastic lies beyond a cup's inner point
HEIGHT = DEPTH + FLOOR    # outside height of all four parts
BOX_WALL = 1.3            # box wall
BOX_CORNER = 1.2          # outside corner radius of the square box
CUP_WALL = 1.5            # cup wall at the mouth, measured level (1.3 mm straight through the wall); thicker towards the tip
CUP_CORNER = 1.2          # outside corner radius of the pyramid at the mouth
TIP = 6.0                 # width of the blunt tip, outside
POINT = 0.2               # the inside ends this wide, 0.2 mm short of a true point (a true point gives a faulty mesh); changes nothing in ml
TIP_CORNER = 1.0
TIP_CHAMFER = 0.8
LEDGE = 4.0               # the rim a hand holds stands out this far from the cup, and past the stand below it
LEDGE_T = 2.0             # thickness of that rim
LEDGE_CORNER = 4.0        # its corner radius (pyramid)
EDGE = 0.4                # first-layer chamfer, and the outside rim edge of the boxes
TIP_CLEAR_MIN = 0.5       # a seated cup's tip hangs at least this far above the floor of its stand
LEDGE_CLEAR_MIN = 0.4     # its rim stays at least this far above the stand's edge, so the slopes carry it (location class or looser)
SALT = 1.25               # g/ml, only for the push that tips a full cup (model.py has the range)
PLA = 1.24                # g/cm3

_spec = importlib.util.spec_from_file_location("ma_plus_1_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

CUP_OUT = MOUTH + 2 * CUP_WALL                              # cup outside, at the mouth
LEAN = (CUP_OUT - TIP) / 2 / HEIGHT                         # outside slope: mm inwards per mm of height


def outline(kind, width, corner):
    return Circle(width / 2) if kind == "round" else RectangleRounded(width, width, corner)


def mouth(kind):
    return Circle(MOUTH / 2) if kind == "round" else Rectangle(MOUTH, MOUTH)


def box(kind):
    """print orientation = use orientation: floor on the bed, open side up"""
    b = extrude(outline(kind, MOUTH + 2 * BOX_WALL, BOX_CORNER), HEIGHT)
    b = chamfer(b.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    b = chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), EDGE)
    return b - Pos(0, 0, FLOOR) * extrude(mouth(kind), HEIGHT)


def cup_solid(kind):
    """the outside of a cup, filled: mouth on the bed, tip up"""
    c = loft([outline(kind, CUP_OUT, CUP_CORNER), Pos(0, 0, HEIGHT) * outline(kind, TIP, TIP_CORNER)])
    c = chamfer(c.faces().sort_by(Axis.Z)[-1].edges(), TIP_CHAMFER)
    r = extrude(outline(kind, CUP_OUT + 2 * LEDGE, LEDGE_CORNER), LEDGE_T)
    r = chamfer(r.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    return c + chamfer(r.faces().sort_by(Axis.Z)[-1].edges(), EDGE)


def cavity(kind):
    end = Circle(POINT / 2) if kind == "round" else Rectangle(POINT, POINT)
    return loft([mouth(kind), Pos(0, 0, DEPTH * (1 - POINT / MOUTH)) * end])


def cup(kind):
    c = cup_solid(kind) - cavity(kind)
    # first-layer chamfer of the mouth's edge
    e = [x for x in c.faces().sort_by(Axis.Z)[0].inner_wires()[0].edges()]
    return chamfer(e, EDGE)


BOX_NAME = {"square": "square_box", "round": "round_box"}
CUP_NAME = {"square": "pyramid", "round": "cone"}
STAND = {"square": "round", "round": "square"}              # the box that holds the cup of this pair


def seat_height(kind, grow=0.0):
    """how far the cup's rim (its mouth) stands above the edge of its stand; grow: cup wider (+) or stand narrower (+) by this much"""
    reach = (MOUTH / 2 - grow / 2)
    if kind == "square":                                    # pyramid in the round box: its four rounded edges meet the ring
        # half width w with corner radius r reaches (w - r) * sqrt(2) + r; the radius shrinks from CUP_CORNER to TIP_CORNER
        lo, hi = 0.0, HEIGHT
        for _ in range(60):
            z = (lo + hi) / 2
            w = CUP_OUT / 2 - LEAN * z
            r = CUP_CORNER + (TIP_CORNER - CUP_CORNER) * z / HEIGHT
            lo, hi = (z, hi) if (w - r) * math.sqrt(2) + r > reach else (lo, z)
        return lo
    return (CUP_OUT / 2 - reach) / LEAN                     # cone in the square box: it meets the middle of each side


def seated(kind, part, lift=0.02):
    """a cup, tip down, in its stand (the stand's floor is at z = 0)"""
    return Pos(0, 0, HEIGHT + seat_height(kind) + lift) * Rot(180, 0, 0) * part


def _vol(s):
    if s is None:
        return 0.0
    return s.volume if hasattr(s, "volume") else sum(x.volume for x in s)


def assembly_checks(P):
    out = {"fill_ml": {}, "seat": {}}
    tol = INTER_MACHINE_VARIATION_MM
    for k in ("square", "round"):
        b, c = P[BOX_NAME[k]], P[CUP_NAME[k]]
        a = mouth(k).area
        # what each part holds, filled level: from the exported solids
        vb = (extrude(Pos(0, 0, FLOOR) * mouth(k), DEPTH) - b).volume / 1000
        vc = (cup_solid(k).volume - c.volume) / 1000
        out["fill_ml"][BOX_NAME[k]], out["fill_ml"][CUP_NAME[k]] = round(vb, 2), round(vc, 2)
        assert abs(vb - a * DEPTH / 1000) < 0.01 and abs(vb / vc - 3) < 0.02, (k, vb, vc)
        # equally tall, open, closed at the end
        for p in (b, c):
            bb = p.bounding_box()
            assert abs(bb.size.Z - HEIGHT) < 0.01 and abs(bb.min.Z) < 1e-6, bb
        assert not b.is_inside((0, 0, FLOOR + 0.1)) and b.is_inside((0, 0, FLOOR / 2))
        assert not c.is_inside((0, 0, DEPTH - 1)) and c.is_inside((0, 0, DEPTH + FLOOR / 2))
        # the cup in its stand, nominal and with cup and stand 0.15 mm off, both ways
        s = P[BOX_NAME[STAND[k]]]
        rows = {}
        for tag, g in (("nominal", 0.0), ("cup +0.15, stand -0.15", 2 * tol), ("cup -0.15, stand +0.15", -2 * tol)):
            h = seat_height(k, g)
            rows[tag] = {"rim_above_stand_mm": round(h, 2), "ledge_clear_mm": round(h - LEDGE_T, 2), "tip_above_floor_mm": round(DEPTH + h - HEIGHT, 2)}
            assert h - LEDGE_T >= LEDGE_CLEAR_MIN and DEPTH + h - HEIGHT >= TIP_CLEAR_MIN, (k, tag, rows)
        assert _vol(seated(k, c) & s) < 1.0, (k, _vol(seated(k, c) & s))
        # it really rests there: 1 mm lower it would cut into the stand
        assert _vol(seated(k, c, lift=-1.0) & s) > 1.0, k
        # sideways push at the rim that starts to tip the full cup off its stand, and that tips cup and stand together
        m_cup, m_box = c.volume * PLA / 1000, s.volume * PLA / 1000
        full = m_cup + vc * SALT
        arm = MOUTH / 2 / math.sqrt(2)      # four contacts 25 mm from the middle, 90 degrees apart: middle to the line between two of them
        h = rows["nominal"]["rim_above_stand_mm"]
        push_cup = full * 9.81e-3 * arm / h
        foot = (MOUTH + 2 * BOX_WALL) / 2 - EDGE
        push_all = (full + m_box) * 9.81e-3 * foot / (HEIGHT + h)
        # a cup seated on slopes rights itself: centre of mass below 4 R (R: circle through both contacts and the point of the slopes)
        slope = LEAN * (math.sqrt(2) if k == "square" else 1)
        R = MOUTH / 2 / math.sin(2 * math.atan(slope))
        com = 0.75 * DEPTH + FLOOR                                         # salt's centre above the tip (the plastic's lies lower or level)
        assert com < 4 * R
        assert slope > 0.40, slope                                         # steeper than plastic on plastic holds: it lifts out, never jams
        rows["push_tips_cup_N"], rows["push_tips_both_N"] = round(push_cup, 2), round(push_all, 2)
        rows["stand"] = BOX_NAME[STAND[k]]
        rows["height_seated_mm"] = round(HEIGHT + h, 1)
        out["seat"][CUP_NAME[k]] = rows
    out["rim_past_stand_mm"] = round(CUP_OUT / 2 + LEDGE - (MOUTH / 2 + BOX_WALL), 1)        # room for fingertips under the rim
    assert out["rim_past_stand_mm"] >= 4
    # blunt: the flat of the tip after its chamfer
    out["tip_flat_mm"] = TIP - 2 * TIP_CHAMFER
    out["smallest_part_side_mm"] = round(min(min(p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z) for p in P.values()), 1)
    assert out["smallest_part_side_mm"] >= 30 and out["tip_flat_mm"] >= 4
    # walls: level thickness at the mouth and near the tip, straight through
    ang = math.atan((MOUTH / 2) / DEPTH)
    out["cup_wall_at_mouth_mm"] = round(CUP_WALL * math.cos(ang), 2)
    assert out["cup_wall_at_mouth_mm"] >= 1.2 and BOX_WALL >= 1.2 and FLOOR >= 1.2
    out["overhang_deg"] = round(math.degrees(ang), 1)
    assert out["overhang_deg"] < 45
    return out


def main():
    import trimesh
    P = {"square_box": box("square"), "pyramid": cup("square"), "round_box": box("round"), "cone": cup("round")}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    out = os.path.join(HERE, "out")
    bbox = {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    v = chk["fill_ml"]
    cad = {"v_square_box": v["square_box"], "v_pyramid": v["pyramid"], "v_round_box": v["round_box"], "v_cone": v["cone"],
           "width": MOUTH, "depth": DEPTH}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] / x - 1) > 0.005}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0 = MODEL.base()
    card, m = MODEL.homes(), MODEL.masses(p0)
    lo = MODEL.masses(dict(p0, loose=MODEL.ASSUMPTIONS["loose"]["range"][0], settle=MODEL.ASSUMPTIONS["settle"]["range"][0], pack_box=0, pack_cup=0))
    hi = MODEL.masses(dict(p0, loose=MODEL.ASSUMPTIONS["loose"]["range"][1], settle=MODEL.ASSUMPTIONS["settle"]["range"][1], pack_box=.5, pack_cup=.5))
    ratio = MODEL.scale_ratio()
    orc = {"cups_square": MODEL.counted(p0, "square"), "cups_round": MODEL.counted(p0, "round"),
           "cups_exact_nominal": round(MODEL.cups(p0), 2), "cups_exact_9_of_10_homes": [round(card["N_p05"], 2), round(card["N_p95"], 2)],
           "homes_counting_3_square_pct": round(100 * card["three"], 1), "homes_counting_3_both_pairs_pct": round(100 * card["both"], 1),
           "homes_level_within_5mm_after_3_pct": round(100 * card["near"], 1),
           "gap_after_1_2_3_cups_mm": [round(MODEL.gap(p0, n), 1) for n in (1, 2, 3)],
           "gap_after_3_cups_9_of_10_homes_mm": [round(card["gap3_p05"], 1), round(card["gap3_p95"], 1)],
           "one_cup_is_mm_of_box": round(DEPTH / 3, 1), "fill_ml": v,
           "salt_g_nominal": {k: round(x) for k, x in m.items()},
           "salt_g_range": {k: [math.floor(lo[k]), math.ceil(hi[k])] for k in m},
           "box_over_cup_by_weight_9_of_10_homes": [round(ratio[0], 1), round(ratio[1], 1)],
           "width_halfway_down_mm": MOUTH / 2, "area_halfway_down_share": 0.25,
           "share_of_cup_in_top_half": 1 - 0.5 ** 3, "tent_shape_cups": 2,
           "mouth_mm": MOUTH, "depth_mm": DEPTH, "outside_height_mm": HEIGHT,
           "salt_needed_g_max": math.ceil(hi["square_box"]), "salt_out_g": 300}
    # what is left of 300 g while the last cup is filled: more than a cup must be there to spoon from
    orc["salt_left_g_after_the_square_box_is_full_min"] = orc["salt_out_g"] - orc["salt_needed_g_max"]
    print(json.dumps(orc))
    assert orc["cups_square"] == orc["cups_round"] == 3
    assert orc["homes_counting_3_both_pairs_pct"] >= 95 and orc["salt_left_g_after_the_square_box_is_full_min"] >= 100

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    for k in ("square", "round"):
        b, c, w = BOX_NAME[k], CUP_NAME[k], MOUTH / 2 + BOX_WALL
        f(b, "rim_front", (0, -w, HEIGHT), "top edge, front")
        f(b, "mouth", (0, 0, HEIGHT), "middle of the open top")
        f(b, "floor", (0, 0, FLOOR), "inside floor, middle")
        f(b, "side_front", (0, -w, HEIGHT / 2), "outside, front")
        for n in (1, 2):
            f(b, f"salt_level_{n}", (0, 0, FLOOR + DEPTH * n / 3), f"salt level after {n} cup(s) (model, nothing lost): never show it before the result page")
        # print position (mouth on the bed, tip up); tip-down position = (x, -y, HEIGHT - z)
        f(c, "mouth", (0, 0, 0), "middle of the open mouth, on the bed when printed, up in use")
        f(c, "rim_edge", (0, -(CUP_OUT / 2 + LEDGE), LEDGE_T / 2), "edge of the rim that the hand holds")
        r = CUP_OUT / 2 + LEDGE
        q = (r - LEDGE_CORNER) + LEDGE_CORNER / math.sqrt(2) if k == "square" else r / math.sqrt(2)
        f(c, "pour_corner", (q, -q, 0), "corner to pour over" if k == "square" else "any place of the rim to pour over")
        f(c, "tip", (0, 0, HEIGHT), "blunt tip, outside")
        f(c, "inner_point", (0, 0, DEPTH), "inside point")
        f(c, "halfway", (0, -MOUTH / 4, DEPTH / 2), "inside, halfway down: 25 mm wide")
        f(c, "seat", (0, 0, seat_height(k)), f"level of the edge of the {BOX_NAME[STAND[k]].replace('_', ' ')} when the cup sits in it tip down")

    def pj(i, name, wall, role, face):
        return {"id": i, "name": name, "qty": 1, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role, "load_path": False,
                "small": False, "marks": [], "print_face": face}
    cw = chk["cup_wall_at_mouth_mm"]
    pp = [pj("square_box", "square box", FLOOR, "box; stand for the cone", "floor on the bed, open side up"),
          pj("pyramid", "pyramid", cw, "pointy cup", "open mouth on the bed, tip up"),
          pj("round_box", "round box", FLOOR, "box; stand for the pyramid", "floor on the bed, open side up"),
          pj("cone", "cone", cw, "pointy cup", "open mouth on the bed, tip up")]
    rows = {p["id"]: [p["name"], "1", p["print_face"]] for p in pp}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
