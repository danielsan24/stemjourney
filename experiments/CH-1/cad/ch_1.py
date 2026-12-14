#!/usr/bin/env python3
"""CH-1 Cabbage Colour Detective: the drop plate, build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-274, Kitchen Lab 4 Kids and
Frugal Fun 4 Boys red-cabbage activities, read for understanding only): no geometry, text or images copied. No outside
dimension is used.
Run:  .venv/bin/python experiments/CH-1/cad/ch_1.py

Frame (= print frame = use frame): the plate lies flat, bottom face on the bed / in the bowl at z = 0, wells open up.
x along the long edge (columns 1-4), y across (rows A-C, A at the back / top of the page).
- A solid slab PLATE_L x PLATE_W x PLATE_H with rounded corners and a flat bottom (the whole bottom is the foot).
- 3 x 4 blind wells (rows A-C, columns 1-4), WELL_D across, WELL_DEPTH deep, FLOOR_T of solid plastic under each.
- Grid labels cut in the top face: letters A, B, C left of the rows, numbers 1-4 above the columns (well A1 = row A,
  column 1). "5 + 5" and a crossed-out fork-and-cup symbol (not for food) cut in the front strip. No words.
No fits: nothing mates with anything (a syringe tip, about 2 mm, only goes into an open well), so no fit variants.
Judgement call: the four feet of stage 1 are replaced by the flat bottom. Feet under a slab leave a 100 mm unsupported
bridge (rule: <= 20 mm) or need supports, a flat bottom cannot rock in the bowl, and no foot can snap off (no small part).
"""
import json
import math
import os
import sys

from build123d import (Box, Circle, Cylinder, Pos, Rectangle, Rot, RectangleRounded, Axis, chamfer, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---- plate
PLATE_L = 120.0          # long edge, x (spec: <= 130, bowl bottom >= 150)
PLATE_W = 98.0           # short edge, y (spec: <= 100, bowl bottom >= 120)
PLATE_H = 9.0            # total height
CORNER_R = 6.0           # rounded corners in plan
BED_CH = 0.4             # first-layer chamfer on the bottom outer edge (elephant foot)
TOP_CH = 0.6             # chamfer on the top outer edge (no sharp edge for hands)
# ---- wells (blind cups; liquid never meets a hole)
ROWS, COLS = 3, 4
WELL_D = 21.0            # well diameter at the top (spec: >= 18; a 5 ml syringe tip about 2 mm fits with room)
FLOOR_T = 2.4            # solid floor under each well = 12 layers of 0.2 mm (6 bottom + 6 top shell layers: no infill)
WELL_DEPTH = PLATE_H - FLOOR_T   # 6.6 mm
WELL_BOT_CH = 1.0        # 45 deg chamfer where floor meets wall (self-supporting; easy to wipe clean)
WELL_TOP_CH = 0.5        # chamfer on the well rim
PITCH = 26.0             # centre to centre; wall between wells = PITCH - WELL_D = 5 mm
GRID_X0 = -PLATE_L / 2 + 13.0 + WELL_D / 2   # column 1 centre (13 mm left margin for the row letters)
GRID_Y0 = PLATE_W / 2 - 10.0 - WELL_D / 2    # row A centre (10 mm top margin for the column numbers)
MIN_WALL = 1.6           # load-bearing wall minimum (brief section 1)
# ---- marks (cut, >= 0.6 deep, >= 3 tall)
MARK_D = 0.8
LABEL_H = 6.0            # A-C and 1-4
FIVE_H = 6.0             # "5 + 5"
PLUS_ARM = 4.4           # plus sign: arm length
PLUS_T = 1.0             # plus sign: stroke
SYM_R = 6.0              # not-for-food symbol: ring outer radius
SYM_RING_T = 1.1
# ---- volumes the booklet uses (model, not measured)
DROP_ML = 0.05           # one drop from a 5 ml syringe pushed slowly, tip down (common pharmacy value 0.05 ml; assumed)


def well_centre(r, c):
    return (GRID_X0 + c * PITCH, GRID_Y0 - r * PITCH)


def well_name(r, c):
    return f"{'ABC'[r]}{c + 1}"


def well_cutter():
    """one well as a positive solid, bottom at z = FLOOR_T."""
    w = Pos(0, 0, FLOOR_T + WELL_DEPTH / 2 + 0.5) * Cylinder(WELL_D / 2, WELL_DEPTH + 1.0)
    w = chamfer(w.edges().sort_by(Axis.Z)[0], WELL_BOT_CH)
    return w


def plus_sketch():
    return Rectangle(PLUS_ARM, PLUS_T) + Rectangle(PLUS_T, PLUS_ARM)


def five_plus_five():
    s5 = stroke_text("5", height=FIVE_H)
    return [(Pos(-9, 0) * s5), (Pos(0, 0) * plus_sketch()), (Pos(9, 0) * s5)]


def no_food_symbol():
    """crossed-out cup and fork: ring + slash over a cup outline and a three-tine fork (cut lines)."""
    ring = Circle(SYM_R) - Circle(SYM_R - SYM_RING_T)
    cup = (Pos(-1.7, -0.5) * (Rectangle(3.6, 4.8) - Pos(0, 0.6) * Rectangle(2.0, 4.8)))
    fork = Pos(2.6, -2.2) * Rectangle(0.8, 4.4)
    for dx in (-1.0, 0.0, 1.0):
        fork = fork + Pos(2.6 + dx, 1.4) * Rectangle(0.6, 2.8)
    fork = fork + Pos(2.6, 0.0) * Rectangle(2.6, 0.7)
    slash = Rot(0, 0, 45) * Rectangle(2 * SYM_R - 1.0, SYM_RING_T)
    return ring + cup + fork + slash


FRONT_Y = -PLATE_W / 2 + 7.0     # centre line of the front strip
FIVE_X = -PLATE_L / 2 + 30.0
SYM_X = PLATE_L / 2 - 14.0


def drop_plate():
    p = Pos(0, 0, PLATE_H / 2) * extrude(RectangleRounded(PLATE_L, PLATE_W, CORNER_R), PLATE_H)
    p = Pos(0, 0, 0) * p
    bb = p.bounding_box()
    p = Pos(0, 0, -bb.min.Z) * p
    p = chamfer(p.edges().group_by(Axis.Z)[0], BED_CH)
    p = chamfer(p.edges().group_by(Axis.Z)[-1], TOP_CH)
    for r in range(ROWS):
        for c in range(COLS):
            x, y = well_centre(r, c)
            p = p - Pos(x, y, 0) * well_cutter()
    top = PLATE_H - MARK_D
    cuts = []
    for r in range(ROWS):
        cuts.append(Pos(-PLATE_L / 2 + 6.5, well_centre(r, 0)[1]) * stroke_text("ABC"[r], height=LABEL_H))
    for c in range(COLS):
        cuts.append(Pos(well_centre(0, c)[0], PLATE_W / 2 - 6.0) * stroke_text(str(c + 1), height=LABEL_H))
    cuts += [Pos(FIVE_X, FRONT_Y) * s for s in five_plus_five()]
    cuts.append(Pos(SYM_X, FRONT_Y) * no_food_symbol())
    for s in cuts:
        p = p - Pos(0, 0, top) * extrude(s, MARK_D + 1.0)
    # rim chamfer on every well
    try:
        rims = [e for e in p.edges().filter_by(lambda e: abs(e.center().Z - PLATE_H) < 1e-3 and
                                              abs(e.radius - WELL_D / 2) < 1e-3 if e.geom_type.name == "CIRCLE" else False)]
        p = chamfer(rims, WELL_TOP_CH)
    except Exception:
        pass
    return p


# ------------------------------------------------------------------ checks
def well_volume_ml():
    w = well_cutter() & (Pos(0, 0, FLOOR_T + WELL_DEPTH / 2) * Box(WELL_D + 2, WELL_D + 2, WELL_DEPTH))
    return w.volume / 1000.0


def fill_height_mm(ml):
    """height of liquid in a well holding ml (chamfered floor), by bisection on the solid."""
    lo, hi = 0.0, WELL_DEPTH
    for _ in range(40):
        mid = (lo + hi) / 2
        v = (well_cutter() & (Pos(0, 0, FLOOR_T + mid / 2) * Box(WELL_D + 2, WELL_D + 2, mid))).volume / 1000.0
        lo, hi = (mid, hi) if v < ml else (lo, mid)
    return round((lo + hi) / 2, 2)


def assembly_checks(p):
    res = {}
    bb = p.bounding_box()
    res["plate_mm"] = [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)]
    assert bb.size.X <= 130.0 and bb.size.Y <= 100.0, "plate over 130 x 100 (bowl check)"
    assert bb.size.X <= 150.0 - 20 and bb.size.Y <= 120.0 - 20, "needs 10 mm play each side in the smallest bowl"
    assert abs(bb.min.Z) < 1e-6
    # wells: size, walls, floor, on the exported solid
    assert WELL_D >= 18.0
    wall_between = PITCH - WELL_D
    x1, y1 = well_centre(0, 0); x4, y3 = well_centre(ROWS - 1, COLS - 1)[0], well_centre(ROWS - 1, 0)[1]
    edge_walls = {"left": x1 - WELL_D / 2 + PLATE_L / 2, "right": PLATE_L / 2 - (well_centre(0, COLS - 1)[0] + WELL_D / 2),
                  "back": PLATE_W / 2 - (y1 + WELL_D / 2), "front": (y3 - WELL_D / 2) + PLATE_W / 2}
    for k, v in edge_walls.items():
        assert v >= MIN_WALL, (k, v)
    assert wall_between >= MIN_WALL and FLOOR_T >= 2.0
    res["wall_between_wells_mm"] = wall_between
    res["edge_walls_mm"] = {k: round(v, 2) for k, v in edge_walls.items()}
    res["floor_mm"] = FLOOR_T
    from build123d import Vector
    for r in range(ROWS):
        for c in range(COLS):
            x, y = well_centre(r, c)
            assert not p.is_inside(Vector(x, y, FLOOR_T + 1.0)), well_name(r, c)     # well is open
            assert p.is_inside(Vector(x, y, FLOOR_T / 2)), well_name(r, c)           # floor is solid
    # labels sit in solid material, clear of the wells
    lab_clear = min(GRID_X0 - WELL_D / 2 - (-PLATE_L / 2 + 6.5 + LABEL_H * 0.4),
                    (PLATE_W / 2 - 6.0 - LABEL_H / 2) - (GRID_Y0 + WELL_D / 2),
                    (well_centre(ROWS - 1, 0)[1] - WELL_D / 2) - (FRONT_Y + SYM_R))
    assert lab_clear > 0.5, lab_clear
    res["label_clear_of_wells_mm"] = round(lab_clear, 2)
    # volumes
    v = well_volume_ml()
    res["well_ml"] = round(v, 2)
    assert 1.6 <= v <= 2.6, v
    v55, vc = 10 * DROP_ML, 1.0 + DROP_ML
    res["fill_5_5_ml"] = v55; res["fill_5_5_fraction"] = round(v55 / v, 2); res["fill_5_5_height_mm"] = fill_height_mm(v55)
    res["fill_contrast_ml"] = vc; res["fill_contrast_fraction"] = round(vc / v, 2); res["fill_contrast_height_mm"] = fill_height_mm(vc)
    res["fill_10_drop_fix_ml"] = 15 * DROP_ML; res["fill_10_drop_fix_fraction"] = round(15 * DROP_ML / v, 2)
    assert vc / v <= 0.6 and 15 * DROP_ML / v <= 0.5
    res["dilution_A2"] = "5 / (5 + 5) = 1/2 cabbage water"
    res["dilution_A4"] = f"1 / (20 + 1) = 1/21 cabbage water; {round((1 / 2) / (1 / 21), 1)} times weaker"
    vol = p.volume
    res["solid_g"] = round(vol / 1000 * 1.24, 1)
    res["raised_loads"] = "none: the plate lies flat in the bowl; nothing stands on it (model estimate, not bench-tested)"
    res["retention"] = "one part, no joints; the bowl's walls keep it in place"
    res["watertight"] = ("blind wells: no opening through the floor; floor 2.4 mm = 12 solid layers with 6 bottom + "
                         "6 top shell layers; 3 wall loops round every well; adult leak test after printing")
    return res


def oracle(chk):
    return {
        "drops": 5, "contrast_ml": 1,
        "plate_size": PLATE_L, "plate_mm": chk["plate_mm"],
        "bowl_min_cm": [15, 12],
        "well_ml": chk["well_ml"], "well_diameter_mm": WELL_D, "well_depth_mm": WELL_DEPTH,
        "fill_5_5_fraction": chk["fill_5_5_fraction"], "fill_contrast_fraction": chk["fill_contrast_fraction"],
        "dilution": {"A2_5_plus_5": "1/2", "A4_1ml_plus_1_drop": "1/21", "times_weaker": 10.5},
        "drop_ml_assumed": DROP_ML,
        "note": "plate_size is the plate's long edge in mm; the booklet's p2 regex captures the bowl's 15 cm (>= plate + 30 mm). Volumes are model estimates; the drop size is assumed.",
    }


def features():
    F = []
    for r in range(ROWS):
        for c in range(COLS):
            x, y = well_centre(r, c)
            F.append({"part": "drop_plate", "feature": f"well_{well_name(r, c)}", "xyz": [round(x, 2), round(y, 2), PLATE_H],
                      "face": f"top, well {well_name(r, c)} rim centre ({WELL_D:.0f} mm across)"})
        F.append({"part": "drop_plate", "feature": f"label_{'ABC'[r]}", "xyz": [-PLATE_L / 2 + 6.5, round(well_centre(r, 0)[1], 2), PLATE_H], "face": "top, row letter cut"})
    for c in range(COLS):
        F.append({"part": "drop_plate", "feature": f"label_{c + 1}", "xyz": [round(well_centre(0, c)[0], 2), PLATE_W / 2 - 6.0, PLATE_H], "face": "top, column number cut"})
    F += [{"part": "drop_plate", "feature": "five_plus_five", "xyz": [FIVE_X, FRONT_Y, PLATE_H], "face": "top, front strip, '5 + 5' cut"},
          {"part": "drop_plate", "feature": "not_for_food", "xyz": [SYM_X, FRONT_Y + 0.5, PLATE_H], "face": "top, front strip, crossed-out cup and fork"},
          {"part": "note", "feature": "frame", "xyz": [0, 0, 0], "face": "plate centre on the table; row A at the back (+y), column 1 on the left (-x); seen from above"}]
    return F


def parts_json(p, chk):
    bb = p.bounding_box()
    return [{"id": "drop_plate", "name": "drop plate", "qty": 1,
             "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
             "min_wall_mm": FLOOR_T, "role": "frame: 3 x 4 open wells for 5 + 5 drops; holds liquid",
             "load_path": False, "small": False,
             "marks": [f"row letters A, B, C and column numbers 1-4, cut {MARK_D} mm deep, {LABEL_H:.0f} mm tall",
                       f"'5 + 5' cut {MARK_D} mm deep, {FIVE_H:.0f} mm tall, front strip",
                       "crossed-out cup and fork (not for food), 12 mm, front strip"],
             "print_face": "flat bottom on the bed, wells open up; no supports, no brim",
             "watertight": "must hold liquid: blind wells over a 2.4 mm solid floor; print with wall loops 3, top 6 / bottom 6 shell layers so the floor is all solid; leak test after printing (fill every well with water, 10 min on a dry paper towel: no wet spot)",
             "settings": {"layer_mm": 0.2, "wall_loops": 3, "top_shell_layers": 6, "bottom_shell_layers": 6,
                          "sparse_infill_pct": 15, "brim": False, "supports": False, "filament": "PLA"},
             "infill": "15 %", "brim": False,
             "print_note": "PLA; no ironing needed; a print with gaps in a well floor is binned",
             "solid_g_100pc": chk["solid_g"]}]


PARTS = {"drop_plate": drop_plate}

if __name__ == "__main__":
    plate = drop_plate()
    chk = assembly_checks(plate)
    print("assembly checks:")
    for k, val in chk.items():
        print(f"  {k}: {val}")
    json.dump({"checks": chk}, open(os.path.join(HERE, "checks.json"), "w"), indent=1, default=str)
    if "--no-export" not in sys.argv:
        export_part(plate, os.path.join(HERE, "out"), "drop_plate")
    json.dump(oracle(chk), open(os.path.join(HERE, "oracle.json"), "w"), indent=1)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1)
    json.dump(parts_json(plate, chk), open(os.path.join(HERE, "parts.json"), "w"), indent=1)
    json.dump({"drop_plate": ["drop plate: 3 x 4 wells (A1-C4) about 2 ml, '5 + 5', not-for-food symbol", "1",
                              "flat bottom on the bed, wells up; no supports, no brim"]},
              open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1)
