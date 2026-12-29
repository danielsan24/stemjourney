#!/usr/bin/env python3
"""CH+5 The Crystal Garden Tray: parametric part (build123d).

One part: a flat tray with a low rim and three round wells, S, E and B. Every well has its own wall with an empty strip round it, so
salt water that creeps over a wall, or seeps through it, lands in the strip and not in the next well. In front of each well a letter
and a 10 mm scale bar are cut into the floor, level with the crystals: a photo from straight above shows both at the same scale.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-297): no outside geometry.
Run:  .venv/bin/python experiments/CH+5/cad/ch_plus_5.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, GeomType, Pos, RectangleRounded, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
LAYER = 0.2
FLOOR = 2.0                     # 10 layers: solid with 6 bottom and 6 top shell layers
WELL_D, WELL_DEPTH, WELL_T = 40.0, 10.0, 2.0    # inside; floor to rim; wall: solid with 3 wall loops on each side
WELL_BEVEL = 1.0                # 45 degree inside corner: thicker joint, easier to wipe
TOP_EDGE = 0.4                  # blunt top edges
STRIP = 6.0                     # empty strip between two wells, and between wells and rim
APRON = 17.0                    # floor in front of the wells, for letters and scale bars
RIM_T, RIM_H = 2.0, 4.0         # rim wall; its height above the floor
CORNER = 8.0
EDGE = 0.4                      # first-layer chamfer
MARK_DEEP = 0.8
LETTER_H, LETTER_STROKE = 10.0, 1.6
BAR_LEN, BAR_LINE, TICK_H = 10.0, 1.0, 5.0      # scale bar: 10 mm from the outside of one end tick to the outside of the other
NUM_H, NUM_STROKE = 4.0, 0.8
MARK_X = 12.0                   # letter this far left of the middle of its well, scale bar this far right
WELLS = ("S", "E", "B")
FILL_ML, FILL_MAX_ML = 5.0, 10.0    # card; worst: 5 ml more water into a well that is still full (9-12)
PLA = 1.24

_spec = importlib.util.spec_from_file_location("ch_plus_5_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

WELL_OD = WELL_D + 2 * WELL_T
PITCH = WELL_OD + STRIP
IN_L = 3 * WELL_OD + 4 * STRIP
IN_W = WELL_OD + STRIP + APRON
LONG, WIDE, HIGH = IN_L + 2 * RIM_T, IN_W + 2 * RIM_T, FLOOR + WELL_DEPTH
WELL_Y = IN_W / 2 - STRIP - WELL_OD / 2
MARK_Y = -IN_W / 2 + APRON / 2
B = (Align.CENTER, Align.CENTER, Align.MIN)


def well_x(i):
    return (i - 1) * PITCH


def cavity():
    """the hollow of one well, floor at z = 0"""
    c = Cylinder(WELL_D / 2, WELL_DEPTH + 1, align=B)
    return chamfer(c.edges().sort_by(Axis.Z)[0], WELL_BEVEL)


def scale_bar():
    """top view of the bar, middle at (0, 0): a line with an upright tick at each end"""
    s = Box(BAR_LEN, BAR_LINE, MARK_DEEP + 1, align=B)
    for x in (-1, 1):
        s += Pos(x * (BAR_LEN - BAR_LINE) / 2, 0, 0) * Box(BAR_LINE, TICK_H, MARK_DEEP + 1, align=B)
    return s


def tray():
    p = extrude(RectangleRounded(LONG, WIDE, CORNER), FLOOR + RIM_H)
    p -= Pos(0, 0, FLOOR) * extrude(RectangleRounded(IN_L, IN_W, CORNER - RIM_T), RIM_H + 1)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    for i in range(3):
        w = Cylinder(WELL_OD / 2, HIGH, align=B)
        p += Pos(well_x(i), WELL_Y, 0) * w
    for i in range(3):
        p -= Pos(well_x(i), WELL_Y, FLOOR) * cavity()
    rims = [e for e in p.edges().filter_by(GeomType.CIRCLE) if abs(e.center().Z - HIGH) < 1e-3]
    p = chamfer(rims, TOP_EDGE)
    z = FLOOR - MARK_DEEP
    for i, s in enumerate(WELLS):
        p -= Pos(well_x(i) - MARK_X, MARK_Y, z) * extrude(stroke_text(s, height=LETTER_H, stroke=LETTER_STROKE), MARK_DEEP + 1)
        p -= Pos(well_x(i) + MARK_X, MARK_Y + 3.0, z) * scale_bar()
        p -= Pos(well_x(i) + MARK_X, MARK_Y - 3.6, z) * extrude(stroke_text("10", height=NUM_H, stroke=NUM_STROKE), MARK_DEEP + 1)
    return p


def ml_at(depth):
    """ml in a well filled to this depth"""
    r, b = WELL_D / 2, WELL_BEVEL
    d = min(depth, b)
    cone = math.pi * ((r - b + d) ** 3 - (r - b) ** 3) / 3
    return (cone + math.pi * r * r * max(0.0, depth - b)) / 1000


def depth_of(ml):
    lo, hi = 0.0, WELL_DEPTH
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ml_at(mid) < ml else (lo, mid)
    return lo


def assembly_checks(p):
    out = {}
    s = p.bounding_box().size
    out["size_mm"] = [round(s.X, 1), round(s.Y, 1), round(s.Z, 1)]
    assert max(s.X, s.Y, s.Z) <= 170 and abs(s.X - LONG) < .01 and abs(s.Z - HIGH) < .01
    # 1. every well is a closed cup: open above, solid floor below, solid wall all round, at all heights
    for i in range(3):
        x = well_x(i)
        assert not p.is_inside((x, WELL_Y, FLOOR + 0.1)) and not p.is_inside((x, WELL_Y, HIGH - 0.1))
        for rr in (0.0, 0.5, 0.95):
            for a in range(0, 360, 30):
                assert p.is_inside((x + rr * WELL_D / 2 * math.cos(math.radians(a)), WELL_Y + rr * WELL_D / 2 * math.sin(math.radians(a)), FLOOR / 2))
        for z in (FLOOR + 1.5, FLOOR + WELL_DEPTH / 2, HIGH - 1.0):
            for a in range(0, 360, 10):
                c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
                for rr in (WELL_D / 2 + 0.1, WELL_D / 2 + WELL_T - 0.1):
                    assert p.is_inside((x + rr * c, WELL_Y + rr * q, z)), (i, z, a)
                assert not p.is_inside((x + (WELL_OD / 2 + 0.2) * c, WELL_Y + (WELL_OD / 2 + 0.2) * q, z))     # the empty strip
    assert round(FLOOR / LAYER) <= 6 + 6 and round((FLOOR - MARK_DEEP) / LAYER) >= 6        # solid floor, also under the marks
    out["floor_layers"], out["floor_layers_under_marks"] = round(FLOOR / LAYER), round((FLOOR - MARK_DEEP) / LAYER)
    # 2. volumes
    out["fill_depth_mm"] = round(depth_of(FILL_ML), 1)
    out["well_to_the_brim_ml"] = round(ml_at(WELL_DEPTH), 1)
    assert ml_at(WELL_DEPTH) > FILL_MAX_ML * 1.12
    free = IN_L * IN_W - 3 * math.pi * WELL_OD ** 2 / 4 - (4 - math.pi) * (CORNER - RIM_T) ** 2
    out["strip_holds_ml"] = round(free * RIM_H / 1000, 1)
    assert free * RIM_H / 1000 > 3 * FILL_ML, "the rim must hold all three wells if they empty"
    # 3. carrying: tilt at which 5 ml and 5.6 ml reach the brim; above it water stands in the strip
    for name, ml in (("tilt_to_spill_deg", FILL_ML), ("tilt_to_spill_deg_overfull", FILL_ML * 1.12)):
        out[name] = round(math.degrees(math.atan((WELL_DEPTH - depth_of(ml)) / (WELL_D / 2))), 1)
    assert out["tilt_to_spill_deg_overfull"] > 12
    # 4. marks: at the depth asked for, level with the crystals, clear of wells and rim
    assert MARK_Y + LETTER_H / 2 < WELL_Y - WELL_OD / 2 - 1 and MARK_Y - LETTER_H / 2 > -IN_W / 2 + 1
    for i in range(3):
        x = well_x(i) + MARK_X
        for dx in (-(BAR_LEN - BAR_LINE) / 2, 0, (BAR_LEN - BAR_LINE) / 2):
            assert not p.is_inside((x + dx, MARK_Y + 3.0, FLOOR - MARK_DEEP + 0.05)) and p.is_inside((x + dx, MARK_Y + 3.0, FLOOR - MARK_DEEP - 0.05))
        for sx in (-1, 1):
            assert p.is_inside((x + sx * (BAR_LEN / 2 + 0.1), MARK_Y + 3.0, FLOOR - 0.1))
            assert not p.is_inside((x + sx * (BAR_LEN / 2 - 0.1), MARK_Y + 3.0, FLOOR - 0.1))
    out["scale_bar_mm"] = BAR_LEN
    out["scale_bar_below_well_floor_mm"] = 0.0
    # 5. looking in: from straight above everything; from 45 degrees the front wall hides this much of the floor
    out["floor_hidden_at_45_deg_mm"] = WELL_DEPTH
    # 6. weight and tipping: flat, nothing raised
    out["solid_g"] = round(p.volume * PLA / 1000, 1)
    return out


def main():
    import trimesh
    p = tray()
    chk = assembly_checks(p)
    print(json.dumps(chk, indent=1))
    m = trimesh.load(export_part(p, os.path.join(HERE, "out"), "tray"), force="mesh")
    assert m.is_watertight and len(m.split()) == 1
    bbox = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"well_d": WELL_D, "well_depth": WELL_DEPTH, "fill_ml": FILL_ML}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    h, pc = MODEL.homes(), lambda x: round(100 * x)
    r1 = lambda v: [("over 30" if x > 30 else round(x, 1)) for x in v]
    sh = {k: MODEL.homes(w)["share"] for k, w in (("prepared_wells", "the prepared wells: 30 mm, 15 mm deep, half full"),
          ("pinhole_cover", "the prepared cover: cling film with 3 pinholes"), ("anticaking_salt", "table salt with an anti-caking agent (E535, E536, E538)"),
          ("damp_room", "a damp room, 65 to 80 % humidity"), ("filled_to_brim", "wells filled to the brim"))}
    orc = {"homes_three_shapes_in_a_week_pct": pc(h["share"]["shapes"]), "homes_crystals_in_all_wells_by_day_6_pct": pc(h["share"]["all_seen"]),
           "homes_salt_cubes_pct": pc(h["share"]["salt_ok"]), "homes_epsom_needles_pct": pc(h["share"]["epsom_ok"]),
           "homes_soda_crust_pct": pc(h["share"]["soda_ok"]),
           **{f"homes_three_shapes_{k}_pct": pc(v["shapes"]) for k, v in sh.items()},
           "salt_cubes_anticaking_pct": pc(sh["anticaking_salt"]["salt_ok"]),
           **{f"{w}_{k}_days_5_50_95pct": r1(h[f"{w}_{k}"]) for w in ("seen", "dry") for k in MODEL.KINDS},
           "salt_cube_mm_5_50_95pct": r1(h["cube"]), "epsom_needle_mm_5_50_95pct": r1(h["needle"]),
           "soda_left_in_pot_pct": pc(h["share"]["undissolved"]),
           "scale_bar_mm": BAR_LEN, "fill_ml": FILL_ML, "fill_depth_mm": chk["fill_depth_mm"], "well_to_the_brim_ml": chk["well_to_the_brim_ml"],
           "strip_holds_ml": chk["strip_holds_ml"], "tilt_to_spill_deg": chk["tilt_to_spill_deg"], "wells": 3}
    print(json.dumps(orc))
    assert orc["homes_three_shapes_in_a_week_pct"] >= 85

    feats = []

    def f(name, xyz, face):
        feats.append({"part": "tray", "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    names = {"S": "kitchen salt", "E": "Epsom salt", "B": "baking soda"}
    for i, s in enumerate(WELLS):
        x = well_x(i)
        f(f"well_{s}", (x, WELL_Y, FLOOR), f"middle of the floor of well {s} ({names[s]}), {WELL_D:.0f} mm across inside")
        f(f"water_{s}", (x, WELL_Y, FLOOR + chk["fill_depth_mm"]), f"middle of the water surface with {FILL_ML:.0f} ml in well {s}")
        f(f"brim_{s}", (x, WELL_Y - WELL_D / 2 - WELL_T / 2, HIGH), f"top of the wall of well {s}, front")
        f(f"letter_{s}", (x - MARK_X, MARK_Y, FLOOR), f"letter {s}, cut into the floor in front of the well")
        f(f"scale_{s}", (x + MARK_X, MARK_Y + 3.0, FLOOR), "middle of the 10 mm scale bar")
        f(f"scale_{s}_left", (x + MARK_X - BAR_LEN / 2, MARK_Y + 3.0, FLOOR), "left end of the scale bar (outside of the tick)")
        f(f"scale_{s}_right", (x + MARK_X + BAR_LEN / 2, MARK_Y + 3.0, FLOOR), "right end of the scale bar (outside of the tick)")
    f("strip", (PITCH / 2, WELL_Y, FLOOR), "empty strip between well E and well B")
    f("rim_front", (0, -(WIDE - RIM_T) / 2, FLOOR + RIM_H), "rim, front, top")
    f("rim_left", (-(LONG - RIM_T) / 2, 0, FLOOR + RIM_H), "rim, left end, top")
    f("rim_right", ((LONG - RIM_T) / 2, 0, FLOOR + RIM_H), "rim, right end, top")
    f("phone", (0, WELL_Y, 200), "camera, straight above, 20 cm over the table, for the daily photo")

    pp = [{"id": "tray", "name": "tray", "qty": 1, "bbox_mm": bbox, "min_wall_mm": FLOOR - MARK_DEEP,
           "role": "three wells for the salt waters, letters and 10 mm scale bars, rim that catches drips", "load_path": False, "small": False,
           "marks": ["S", "E", "B", "10 mm scale bar in front of each well", "10"], "print_face": "flat floor on the bed, wells open upwards"}]
    rows = {q["id"]: [q["name"], "1", q["print_face"]] for q in pp}
    for n, x in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(x, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
