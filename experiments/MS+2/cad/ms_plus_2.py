#!/usr/bin/env python3
"""MS+2 The Overflow Can Detective: parametric part (build123d).

One part: a tall, slim water can. A V-shaped notch in the rim opens into a spout that slopes down to a drip nose, so all water above
the bottom of the notch runs out over a pot and the last drops fall from one point, clear of the can. Slim, because every
half millimetre that the water stands higher or lower is a mistake of 0.9 ml. Tall, because small spoons must go right under.

Printed upside down, rim on the bed: then the spout, the drip nose, the cone-shaped floor and the wide foot need no supports.
All geometry below is written as the can stands in use (z = 0 is the table); as_printed() turns it over.

Original design, Apache-2.0 (The StemJourney contributors). The overflow can is a classical method; no outside geometry.
Run:  .venv/bin/python experiments/MS+2/cad/ms_plus_2.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Box, Face, Polygon, Polyline, Pos, Rot, Vector, Wire, extrude, loft, make_face, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
BORE_D = 48.0                   # inside; takes a stone up to STONE_W wide
WALL = 1.6                      # 4 wall loops, no infill between them: holds water
HIGH = 169.0                    # table to rim (envelope 170)
FREEBOARD = 14.0                # bottom of the notch to the rim: room for the water to rise while a stone goes in
CONE_DEG = 43.0                 # floor cone, from upright (under 45: printed as a roof)
CONE_T = 2.0                    # floor thickness, square to the cone
APEX_Z = 3.6                    # inside tip of the floor above the table
APEX_FLAT = 0.6                 # radius of the blunt tip of the cone
FOOT_R, FOOT_T, FOOT_RING = 45.0, 1.3, 6.0     # foot radius, skirt wall, upright ring at the table
FOOT_TOP = 30.0                 # where the skirt leaves the wall
COLLAR, COLLAR_H = 4.4, 6.0     # rim made wider: grip, blunt edge, and the first layers on the bed
NOTCH_HALF = 11.0               # half the notch at the rim, at the wall
TIP_X = 65.0                    # drip nose from the middle of the can
TIP_HALF = 6.5                  # half the spout at its end, at the rim
SPOUT_FALL = 8.0                # the spout's floor falls this much from the wall to the end
SPOUT_T = 1.8                   # spout wall
NOSE_DOWN, NOSE_L, NOSE_W = 9.0, 2.4, 3.2      # drip nose: below the spout's floor; length of its blunt point; width
NOSE_IN = 1.4                   # the nose starts this far under the spout's floor
EDGE = 0.4                      # first-layer chamfer
STONE_W, STONE_L = 42.0, 80.0   # largest stone (card)
SPOON_L = 140.0                 # longest small spoon (card)
SPOON_LIFT = 8.0                # three handle ends jam this far above the tip of the cone (assumed)
POT_H = 120.0                   # tallest pot (card)
PLA = 1.24

_spec = importlib.util.spec_from_file_location("ms_plus_2_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

R = BORE_D / 2
RO = R + WALL
WEIR_Z = HIGH - FREEBOARD                       # the water level when the last drop has fallen
CONE_H = R / math.tan(math.radians(CONE_DEG))
CONE_TOP = APEX_Z + CONE_H
TIP_FLOOR_Z = WEIR_Z - SPOUT_FALL
NOSE_Z = TIP_FLOOR_Z - NOSE_DOWN


def shell():
    """the round body: rim collar, wall, cone floor, foot skirt, as one turned profile"""
    c = math.radians(CONE_DEG)
    drop = CONE_T / math.sin(c)                 # upright distance between the two cone faces
    side = CONE_T / math.cos(c)                 # level distance
    skirt = FOOT_T / math.cos(math.atan((FOOT_R - RO) / (FOOT_TOP - FOOT_RING)))
    k = (FOOT_R - RO) / (FOOT_TOP - FOOT_RING)
    # under the skirt: where the inside of the skirt meets the outside of the cone
    # skirt inside: r = RO - skirt + k (FOOT_TOP - z);  cone outside: r = (z - (APEX_Z - drop)) tan c
    z = (RO - skirt + k * FOOT_TOP + (APEX_Z - drop) * math.tan(c)) / (math.tan(c) + k)
    r = (z - (APEX_Z - drop)) * math.tan(c)
    assert r < RO and side > WALL
    f = APEX_FLAT
    pts = [(0, APEX_Z + f / math.tan(c)), (f, APEX_Z + f / math.tan(c)), (R, CONE_TOP), (R, HIGH - EDGE), (R + EDGE, HIGH), (RO + COLLAR - EDGE, HIGH), (RO + COLLAR, HIGH - EDGE),
           (RO + COLLAR, HIGH - 1.6), (RO, HIGH - 1.6 - COLLAR_H), (RO, FOOT_TOP), (FOOT_R, FOOT_RING), (FOOT_R, 0),
           (FOOT_R - FOOT_T, 0), (FOOT_R - FOOT_T, FOOT_RING - 0.3), (r, z), (f, APEX_Z - drop + f / math.tan(c)), (0, APEX_Z - drop + f / math.tan(c))]
    face = make_face(Polyline(*[(x, 0, y) for x, y in pts], close=True))
    return revolve(face, Axis.Z, 360)


def section(x, half, top, bottom):
    """an upside-down-tent section of the spout, at distance x from the middle"""
    return Face(Wire.make_polygon([Vector(x, -half, top), Vector(x, half, top), Vector(x, 0, bottom)], close=True))


def _line(x, a, b):
    """value at x on the straight line through a at the wall (x = RO) and b at the end (x = TIP_X)"""
    return a + (b - a) * (x - RO) / (TIP_X - RO)


def trough(grow, x0, x1, above=0.0):
    """the wedge between the spout's floor line and the rim, grown by `grow` (square to its sides)"""
    out = []
    for x in (x0, x1):
        half, floor = _line(x, NOTCH_HALF, TIP_HALF), _line(x, WEIR_Z, TIP_FLOOR_Z)
        slope = half / (HIGH - floor)           # sideways per mm up
        g_side = grow * math.sqrt(1 + slope ** 2)
        g_down = g_side / slope
        out.append(section(x, half + g_side + slope * above, HIGH + above, floor - g_down))
    return loft(out, ruled=True)


def can():
    body = shell()
    out = trough(SPOUT_T, RO - 0.8, TIP_X)
    bore = extrude(Pos(0, 0, 0) * Polygon(*[(R * math.cos(a), R * math.sin(a)) for a in [2 * math.pi * i / 90 for i in range(90)]], align=None), HIGH + 5)
    keep_low = TIP_FLOOR_Z - 4.0                # the grown wedge ends in a thin keel: cut it off level
    out -= Pos(40, 0, keep_low - 50) * Box(200, 200, 100)
    back = TIP_X - NOSE_L - 13.0                # the nose grows out of the spout's underside, hidden inside it at its back end
    floor = lambda x: _line(x, WEIR_Z, TIP_FLOOR_Z)
    nose = make_face(Polyline((TIP_X, 0, floor(TIP_X) - NOSE_IN), (TIP_X, 0, NOSE_Z), (TIP_X - NOSE_L, 0, NOSE_Z),
                              (back, 0, floor(back) - NOSE_IN - 2.0), (back, 0, floor(back) - NOSE_IN), close=True))
    nose = extrude(nose, NOSE_W / 2, both=True)
    p = body + (out - bore) + nose
    p -= trough(0.0, R - 14.0, TIP_X + 6.0, above=1.0)
    return p


def as_printed(p):
    return Pos(0, 0, HIGH) * (Rot(180, 0, 0) * p)


def water_ml(z):
    """ml of water in the can filled to height z"""
    h = z - APEX_Z
    t = math.tan(math.radians(CONE_DEG))
    cone = min(h, CONE_H)
    return (math.pi * t * t * cone ** 3 / 3 + math.pi * R * R * max(0.0, h - CONE_H)) / 1000


def assembly_checks(p):
    out = {}
    s = p.bounding_box().size
    out["size_mm"] = [round(s.X, 1), round(s.Y, 1), round(s.Z, 1)]
    assert max(s.X, s.Y, s.Z) <= 170 and abs(s.Z - HIGH) < 0.02 and len(p.solids()) == 1
    cs = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a)))
    # 1. it holds water: solid wall all round from the floor to the bottom of the notch, solid floor
    for z in [CONE_TOP + 1 + i * 6 for i in range(int((WEIR_Z - 1 - CONE_TOP) / 6) + 1)] + [WEIR_Z - 0.6]:
        for a in range(0, 360, 10):
            c, q = cs(a)
            assert not p.is_inside(((R - 0.1) * c, (R - 0.1) * q, z))
            for rr in (R + 0.15, RO - 0.1):
                assert p.is_inside((rr * c, rr * q, z)), (rr, a, z)
    for f in (0.0, 0.25, 0.5, 0.75, 0.95):
        for a in range(0, 360, 30):
            c, q = cs(a)
            z = APEX_Z + f * CONE_H
            assert not p.is_inside((f * R * c, f * R * q, z + 0.9)) and p.is_inside((f * R * c, f * R * q, z - 0.3))
            assert p.is_inside((f * R * c, f * R * q, z - 2.2))
    # 2. the way out: open from the bore to the end, falling all the way, solid under and beside it
    last = HIGH
    for i in range(0, 41):
        x = R - 2 + i * (TIP_X - R + 2) / 40
        z = _line(x, WEIR_Z, TIP_FLOOR_Z)
        assert not p.is_inside((x, 0, z + 0.4)) and not p.is_inside((x, 0, HIGH - 0.5))
        if x > R + 0.3 and x < TIP_X - 0.1:
            assert p.is_inside((x, 0, z - 0.4)) and p.is_inside((x, 0, z - 1.5)), x
            assert z < last
            last = z
    # the highest point of the way out is where it leaves the bore: this is the water level
    level = _line(R, WEIR_Z, TIP_FLOOR_Z)
    out["water_level_mm"] = round(level, 1)
    # 3. the drip nose is the lowest point out there, and clear of the can
    assert p.is_inside((TIP_X - 0.5, 0, NOSE_Z + 0.5)) and not p.is_inside((TIP_X - 0.5, 0, NOSE_Z - 0.2))
    for x in (TIP_X - NOSE_L - 6, TIP_X - 20, RO + 6):
        assert not p.is_inside((x, 0, NOSE_Z + 1.0)), "under the spout is air: a drop cannot run back to the can"
    out["nose_above_table_mm"] = round(NOSE_Z, 1)
    out["nose_beyond_foot_mm"] = round(TIP_X - FOOT_R, 1)
    assert NOSE_Z - POT_H >= 10 and TIP_X - FOOT_R >= 18
    # 4. what goes in: the largest stone and the longest spoons are right under water
    assert STONE_W + 5 <= BORE_D
    stone_low = APEX_Z + (STONE_W / 2) / math.sin(math.radians(CONE_DEG)) - STONE_W / 2      # a round end resting in the cone
    out["water_over_largest_stone_mm"] = round(level - stone_low - STONE_L, 1)
    out["water_over_longest_spoon_mm"] = round(level - APEX_Z - SPOON_LIFT - SPOON_L, 1)
    assert out["water_over_longest_spoon_mm"] >= 1.5 - 1e-6, out
    assert out["water_over_largest_stone_mm"] > 30
    out["depth_mm"] = round(level - APEX_Z, 1)
    out["water_ml"] = round(water_ml(level))
    out["area_mm2"] = round(math.pi * R * R)
    out["half_mm_of_water_ml"] = round(math.pi * R * R * 0.5 / 1000, 2)
    out["freeboard_mm"] = round(HIGH - level, 1)
    out["freeboard_ml"] = round(math.pi * R * R * (HIGH - level) / 1000)
    # 5. standing: push at the rim that tips the full can (model estimate, not bench-tested)
    plastic = p.volume * PLA / 1000
    zc = p.center().Z
    h = level - CONE_TOP
    vc, vt = water_ml(CONE_TOP), water_ml(level) - water_ml(CONE_TOP)
    zw = (vc * (APEX_Z + 0.75 * CONE_H) + vt * (CONE_TOP + h / 2)) / (vc + vt)
    m = plastic + vc + vt
    z_all = (plastic * zc + (vc + vt) * zw) / m
    side = FOOT_R                                 # round foot
    xc = plastic * p.center().X / m
    out["solid_g"] = round(plastic, 1)
    out["full_g"] = round(m)
    out["tips_at_push_on_rim_N"] = round(m / 1000 * 9.81 * (side - xc) / HIGH, 2)
    out["tips_at_push_at_middle_N"] = round(m / 1000 * 9.81 * (side - xc) / z_all, 2)
    out["tips_at_lean_deg"] = round(math.degrees(math.atan((side - xc) / z_all)), 1)
    # a tall drinking glass for comparison: 60 mm foot, 150 mm tall, 300 g of glass, 300 g of water
    out["drinking_glass_tips_at_push_on_rim_N"] = round(0.6 * 9.81 * 30 / 150, 2)
    assert out["tips_at_push_on_rim_N"] >= 0.6 and out["tips_at_lean_deg"] > 20
    # 6. bed contact, printed upside down
    b = as_printed(p).faces().sort_by(Axis.Z)[0]
    out["bed_contact_mm2"] = round(b.area)
    assert b.area > 800, b.area
    return out


def solid_of(pts):
    """a turned solid from (r, z) points"""
    return revolve(make_face(Polyline(*[(x, 0, y) for x, y in pts], close=True)), Axis.Z, 360)


def water_solid(level=None):
    """the water in the can up to `level` (default: the bottom of the notch), for pictures; world frame"""
    z = level or _line(R, WEIR_Z, TIP_FLOOR_Z)
    f, g = APEX_FLAT, 0.05
    a = APEX_Z + f / math.tan(math.radians(CONE_DEG))
    return solid_of([(0, a + g), (f, a + g), (R - g, CONE_TOP + g), (R - g, z), (0, z)])


# where things stand in use, world frame (z = 0: the tray; the can's middle at x = y = 0; the spout points to +x)
POT_X = FOOT_R + 30.0                           # middle of an ordinary pot, 90 mm across at its rim, 60 mm at its foot, touching the can's foot
STONE_REST_Z = APEX_Z + (17.0 / math.sin(math.radians(CONE_DEG)) - 17.0)   # low end of a 34 mm wide stone resting in the cone


def to_print(xyz):
    """a point of the standing can in the coordinates of the mesh (printed upside down)"""
    x, y, z = xyz
    return (x, -y, HIGH - z)


def write_json(p, chk, bbox):
    cad = {"bore_d": BORE_D, "freeboard": chk["freeboard_mm"], "notch_half": NOTCH_HALF}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 0.06}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"
    h, two, pc = MODEL.homes(), MODEL.two_stones(), lambda x: round(100 * x, 1)
    r1 = lambda v: [round(x, 1) for x in v]
    r0 = lambda v: [round(x) for x in v]
    ways = {k: MODEL.homes(w)["share"] for k, w in zip(("one_spoon", "wide_can_80", "prepared_can_one_spoon", "no_waiting", "filled_by_eye", "stone_with_holes"), list(MODEL.WAYS)[1:])}
    orc = {"stone_times_5_50_95pct": r1(h["stone"]), "spoons_times_5_50_95pct": r1(h["spoons"]),
           "stone_g_5_50_95pct": r0(h["stone_g"]), "spoons_g_5_50_95pct": r0(h["spoons_g"]),
           "stone_water_g_5_50_95pct": r0(h["stone_w"]), "spoons_water_g_5_50_95pct": r0(h["spoons_w"]),
           "homes_spoons_clearly_larger_pct": pc(h["share"]["clear"]), "homes_stone_2_to_3_pct": pc(h["share"]["stone_band"]),
           "homes_spoons_6_to_10_pct": pc(h["share"]["spoon_band"]),
           **{f"homes_clear_{k}_pct": pc(v["clear"]) for k, v in ways.items()},
           **{f"homes_spoons_6_to_10_{k}_pct": pc(v["spoon_band"]) for k, v in ways.items()},
           "spout_test_18_to_22_g_pct": pc(MODEL.spout_test()),
           "two_stones_same_rock_differ_middle_p95": [round(two["middle"], 2), round(two["p95"], 2)],
           "two_stones_within_half_pct": pc(two["within_half"]),
           "water_climbs_mm_5_50_95pct": r1(h["rise"]), "homes_water_stays_inside_pct": pc(h["share"]["dry"]),
           "homes_water_stays_inside_dropped_in_1_s_pct": pc(MODEL.homes(lower_s=1.0)["share"]["dry"]),
           "can_holds_ml": chk["water_ml"], "half_mm_of_water_ml": chk["half_mm_of_water_ml"], "depth_mm": chk["depth_mm"],
           "bore_mm": BORE_D, "stone_max_wide_mm": STONE_W, "stone_max_long_mm": STONE_L, "spoon_max_long_mm": SPOON_L, "pot_max_tall_mm": POT_H,
           "nose_above_table_mm": chk["nose_above_table_mm"], "full_can_g": chk["full_g"], "tips_at_push_on_rim_N": chk["tips_at_push_on_rim_N"],
           "tips_at_lean_deg": chk["tips_at_lean_deg"]}
    for a in ("stone_times", "spoons_times", "stone_water_g", "spoons_water_g"):          # single numbers, for the pre-check
        orc[a + "_low"], _, orc[a + "_high"] = orc[a + "_5_50_95pct"]
    print(json.dumps(orc))
    assert orc["homes_spoons_clearly_larger_pct"] >= 95 and orc["homes_spoons_6_to_10_pct"] >= 90 and orc["homes_water_stays_inside_pct"] >= 95

    level = chk["water_level_mm"]
    feats = []

    def f(name, xyz, face):
        feats.append({"part": "can", "feature": name, "xyz": [round(float(c), 2) for c in to_print(xyz)],
                      "xyz_in_use": [round(float(c), 2) for c in xyz], "face": face})
    f("rim", (-(RO + COLLAR / 2), 0, HIGH), "top of the rim, on the side away from the spout")
    f("rim_front", (0, -(RO + COLLAR / 2), HIGH), "top of the rim, front")
    f("notch", (R, 0, level), "bottom of the notch: the water level when the last drop has fallen")
    f("spout_middle", ((RO + TIP_X) / 2, 0, _line((RO + TIP_X) / 2, WEIR_Z, TIP_FLOOR_Z)), "floor of the spout, half way out")
    f("spout_side", ((RO + TIP_X) / 2, -(NOTCH_HALF + TIP_HALF) / 2 - SPOUT_T, HIGH), "top edge of the spout, front")
    f("spout_end", (TIP_X, 0, TIP_FLOOR_Z), "end of the spout's floor")
    f("nose", (TIP_X - NOSE_L / 2, 0, NOSE_Z), "point of the drip nose: the drops fall here")
    f("wall_front", (0, -RO, 90.0), "outside of the wall, front, half way up")
    f("foot_front", (0, -FOOT_R, FOOT_RING / 2), "upright ring of the foot, front")
    f("foot_left", (-FOOT_R, 0, FOOT_RING / 2), "upright ring of the foot, side away from the spout: tape goes here")
    f("foot_tape_front", (-FOOT_R * 0.5, -FOOT_R * 0.866, FOOT_RING / 2), "upright ring of the foot: first strip of tape")
    f("foot_tape_back", (-FOOT_R * 0.5, FOOT_R * 0.866, FOOT_RING / 2), "upright ring of the foot: second strip of tape")
    f("floor_tip", (0, 0, APEX_Z + APEX_FLAT / math.tan(math.radians(CONE_DEG))), "lowest point inside")
    f("water_top", (0, 0, level), "middle of the water surface, full can")
    f("pot_middle", (POT_X, 0, 0), "middle of the pot on the tray, under the nose")
    f("stone_rest", (0, 0, STONE_REST_Z), "low end of a 34 mm wide stone standing in the can")
    f("spoons_rest", (0, 0, APEX_Z + SPOON_LIFT), "handle ends of the three spoons standing in the can (assumed)")

    pp = [{"id": "can", "name": "can", "qty": 1, "bbox_mm": bbox, "min_wall_mm": FOOT_T,
           "role": "holds the water; notch, spout and drip nose let all water above one level run out over the pot", "load_path": False, "small": False,
           "marks": [], "print_face": "rim on the bed, foot up (upside down)"}]
    rows = {q["id"]: [q["name"], "1", q["print_face"]] for q in pp}
    for n, x in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(x, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


def main():
    import trimesh
    p = can()
    chk = assembly_checks(p)
    print(json.dumps(chk, indent=1))
    pr = as_printed(p)
    m = trimesh.load(export_part(pr, os.path.join(HERE, "out"), "can"), force="mesh")
    assert m.is_watertight and len(m.split()) == 1
    bbox = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    if os.environ.get("CAD_ONLY"):
        return
    write_json(p, chk, bbox)


if __name__ == "__main__":
    main()
