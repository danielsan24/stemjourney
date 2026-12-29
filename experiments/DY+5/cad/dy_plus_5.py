#!/usr/bin/env python3
"""DY+5 The Ice Cube Race: parametric part (build123d).

One part, the coat: a wide round cover that stands over a yoghurt pot with ice in it and keeps a layer of still air round it.
It prints closed end down. In use it is turned over: the open end, with its hem, stands on the tray; the snowflake is on top.
Two small holes go through the top, so that the coat can never seal over a face. Nothing mates, clips or carries a load.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-076): no outside geometry.
Run:  .venv/bin/python experiments/DY+5/cad/dy_plus_5.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Pos, Rot, chamfer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm); z = 0 is the print bed = the top of the coat in use ----------------
INTER_MACHINE_VARIATION_MM = 0.15
POT_MAX_W = 95.0          # widest yoghurt pot allowed, across its rim
POT_MAX_H = 78.0          # tallest yoghurt pot allowed
GAP_SIDE = 3.5            # still air each side of the widest pot (loose cover, no fit)
GAP_TOP = 4.0             # still air above the tallest pot
COAT_ID = POT_MAX_W + 2 * GAP_SIDE
INSIDE_H = POT_MAX_H + GAP_TOP
WALL = 1.25               # stock profile: two outer lines and the gap between them filled, so solid; not load-bearing
TOP_T = 1.8               # closed end
HEM_W = 3.0               # the hem sticks out this far: a wide foot, something to hold, and no thin edge
HEM_T = 1.6               # upright part of the hem, above its 45 degree underside
HOLE_D = 4.0              # two air holes in the closed end
HOLE_R = 20.0             # distance of each hole from the middle
MARK_DEPTH = 0.6          # snowflake (rule: >= 0.6)
MARK_W = 1.6
ARM_IN, ARM_OUT = 7.0, 30.0   # the six arms do not meet in the middle, so no cut mark is a long bridge over the bed
BARB_AT, BARB_L = 17.0, 9.0   # the small strokes on each arm
BED_CHAMFER = 0.6         # outer bottom edge
EDGE = 0.4                # hem edges and hole mouths, soft to the finger
PLA = 1.24                # g/cm3

LOW = (Align.CENTER, Align.CENTER, Align.MIN)
OD = COAT_ID + 2 * WALL
HEM_D = OD + 2 * HEM_W
H = TOP_T + INSIDE_H
HOLES = [(HOLE_R * math.cos(math.radians(a)), HOLE_R * math.sin(math.radians(a))) for a in (30, 210)]   # between the arms

_spec = importlib.util.spec_from_file_location("dy_plus_5_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def coat():
    body = Cylinder(OD / 2, H, align=LOW)
    body = chamfer(body.faces().sort_by(Axis.Z)[0].edges(), BED_CHAMFER)
    hem = Pos(0, 0, H - HEM_T) * Cylinder(HEM_D / 2, HEM_T, align=LOW)
    hem = chamfer(hem.faces().sort_by(Axis.Z)[-1].edges(), EDGE)
    body += hem + Pos(0, 0, H - HEM_T - HEM_W) * Cone(OD / 2, HEM_D / 2, HEM_W, align=LOW)
    body -= Pos(0, 0, TOP_T) * Cylinder(COAT_ID / 2, H, align=LOW)
    body -= Pos(0, 0, H - EDGE) * Cone(COAT_ID / 2, COAT_ID / 2 + EDGE, EDGE, align=LOW)
    for x, y in HOLES:
        body -= Pos(x, y, 0) * Cylinder(HOLE_D / 2, 3 * TOP_T)
        body -= Pos(x, y, 0) * Cone(HOLE_D / 2 + EDGE, HOLE_D / 2, EDGE, align=LOW)
    for a in range(0, 360, 60):
        body -= Rot(0, 0, a) * Pos((ARM_IN + ARM_OUT) / 2, 0, 0) * Box(ARM_OUT - ARM_IN, MARK_W, 2 * MARK_DEPTH)
        for s in (-1, 1):
            body -= Rot(0, 0, a) * Pos(BARB_AT, 0, 0) * Rot(0, 0, 60 * s) * Pos(BARB_L / 2, 0, 0) * Box(BARB_L, MARK_W, 2 * MARK_DEPTH)
    return body


def pot(w, h, base):
    """a yoghurt pot of the given rim, height and base, standing on the tray, seen in the coat's print frame (upside down)"""
    return Pos(0, 0, H - h) * Cone(w / 2, base / 2, h, align=LOW)


def assembly_checks(c):
    tol = INTER_MACHINE_VARIATION_MM
    out = {"coat_inside_mm": [COAT_ID, INSIDE_H], "volume_mm3": round(c.volume), "solid_g": round(c.volume * PLA / 1000, 1)}
    assert len(c.solids()) == 1
    out["side_gap_widest_pot_mm"] = (COAT_ID - POT_MAX_W) / 2
    out["side_gap_worst_mm"] = round((COAT_ID - tol - POT_MAX_W) / 2, 2)
    assert out["side_gap_worst_mm"] >= 3.0 and INSIDE_H - tol - POT_MAX_H >= 3.0
    for w, h, b in ((POT_MAX_W, POT_MAX_H, 72), (60, 55, 44)):              # widest and tallest pot, a small pot: nothing touches
        x = c & pot(w, h, b)
        v = 0.0 if x is None else (x.volume if hasattr(x, "volume") else sum(s.volume for s in x))
        assert v < 1.0, (w, h, v)
    # air holes: open on the solid, and one face can not close the coat in any other way: the hem is flat, the holes are far apart
    for x, y in HOLES:
        for z in (0.1, TOP_T / 2, TOP_T - 0.1):
            assert not c.is_inside((x, y, z)), "air hole is blocked"
    assert c.is_inside((HOLE_R, 0, TOP_T - 0.3)) and not c.is_inside((HOLE_R, 0, MARK_DEPTH / 2)), "snowflake is not cut"
    # the plastic between a hole and the snowflake's nearest arm
    bx, by = BARB_AT + BARB_L / 2, BARB_L * math.sin(math.radians(60))                  # tip of a small stroke, at 60 degrees to its arm
    hx, hy = HOLES[0]
    out["hole_to_arm_mm"] = round(math.hypot(hx - bx, hy - by) - MARK_W / 2 - HOLE_D / 2 - EDGE, 2)
    assert out["hole_to_arm_mm"] >= 1.2
    out["top_under_mark_mm"] = TOP_T - MARK_DEPTH
    assert out["top_under_mark_mm"] >= 1.2
    out["hem_width_mm"] = HEM_D
    out["raised_load"] = "none: the coat stands on its hem, nothing hangs or rests on it"
    # steadiness, standing empty: sideways push at the top edge that tips it (model estimate)
    out["tip_push_N"] = round(c.volume * PLA / 1e6 * 9.81 * (HEM_D / 2) / H, 2)
    return out


def main():
    import trimesh
    c = coat()
    chk = assembly_checks(c)
    m = trimesh.load(export_part(c, os.path.join(HERE, "out"), "coat"), force="mesh")
    bbox = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    grams = c.volume * PLA / 1000
    cad = {"coat_id": COAT_ID, "coat_h": INSIDE_H, "coat_g": grams}
    print("CAD values:", {k: round(v, 1) for k, v in cad.items()}, bbox)
    print(chk)
    bad = {k: (MODEL.INPUTS[k]["value"], round(v, 1)) for k, v in cad.items() if abs(MODEL.INPUTS[k]["value"] / v - 1) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0 = {k: v["value"] for k, v in {**MODEL.INPUTS, **MODEL.ASSUMPTIONS}.items()}
    share, a, b, order = MODEL.homes(p0, 4000, 20261126, p0["minutes"])
    r = lambda v: [round(x, 1) for x in MODEL.band(v)]
    ice = [round(p0["water"] - MODEL.melted(p0, k), 1) for k in ("bare", "coat")]
    t_share, _, t, _ = MODEL.homes(p0, 4000, 20261126, p0["minutes"], "towel")
    orc = {"water_bare_ml": r(a)[1], "water_bare_ml_5_50_95": r(a), "water_coat_ml": r(b)[1], "water_coat_ml_5_50_95": r(b),
           "homes_seen_share": round(share, 3), "homes_at_least_1_ml_more_share": round(order, 3),
           "water_towel_ml_5_50_95": r(t), "homes_towel_seen_share": round(t_share, 3),
           "water_frozen_ml": p0["water"], "minutes": p0["minutes"], "ice_left_g_bare_coat_nominal": ice,
           "coat_g_solid": round(grams, 1), "pot_max_width_mm": POT_MAX_W, "pot_max_height_mm": POT_MAX_H,
           "coat_inside_mm": [COAT_ID, INSIDE_H], "coat_outside_mm": [HEM_D, H]}
    print(json.dumps(orc))
    assert share >= 0.95, "the difference must be seen in at least 95 % of the simulated homes"

    feats = []

    def f(name, xyz, face):
        feats.append({"part": "coat", "feature": name, "xyz": [round(float(q), 2) for q in xyz], "face": face})
    f("snowflake", (0, 0, 0), "closed end, on the bed in the print; on top in use")
    for i, (x, y) in enumerate(HOLES, 1):
        f(f"air_hole_{i}", (x, y, 0), "air hole through the closed end; on top in use")
    f("hem_front", (0, -HEM_D / 2, H - HEM_T / 2), "hem, front; stands on the tray in use")
    f("wall_front", (0, -OD / 2, H / 2), "outside wall, front, half way up")
    f("wall_inside", (0, COAT_ID / 2, H / 2), "inside wall, back, half way up")
    f("inside_top", (0, 0, TOP_T), "inside of the closed end")
    f("open_end", (0, 0, H), "middle of the open end; at tray level in use")
    f("pot_place", (0, 0, H), "the pot's base stands here in use: middle of the open end, pot upright on the tray")
    f("hand_left", (-OD / 2, 0, H * 0.6), "a hand holds here to lift the coat")
    f("hand_right", (OD / 2, 0, H * 0.6), "a hand holds here to lift the coat")
    pp = [{"id": "coat", "name": "coat", "qty": 1, "bbox_mm": bbox, "min_wall_mm": TOP_T - MARK_DEPTH,
           "role": "cover that keeps still air round one pot", "load_path": False, "small": False,
           "marks": ["snowflake, cut 0.6 mm deep in the closed end", "two 4 mm air holes"],
           "print_face": "closed end with the snowflake on the bed, open end up"}]
    rows = {"coat": ["coat", "1", "closed end on the bed, open end up"]}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
