#!/usr/bin/env python3
"""CH+1 The Goo That Fights Back: parametric part (build123d).

One part, the pull disc: a round disc on a stem with a knob. It is pushed to the bottom of a yoghurt pot of cornstarch goo and
pulled out, slowly or fast. Three open channels run under the disc, so it stands on four narrow ribs: the goo gets under it and it
does not stick to the bottom of the pot. The edge under the disc leans out at 42 degrees; the knob's underside too: no supports.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-280): no outside geometry.
Run:  .venv/bin/python experiments/CH+1/cad/ch_plus_1.py
Writes out/*.stl, *.3mf, preview/*.png (and pull_disc_below.png, the channels seen from below), parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Box, Cone, Cylinder, Align, Pos, chamfer, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import _view, export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
DISC_D = 40.0             # disc across
CHANNEL_H = 4.0           # height of the channels under the disc
PLATE_T = 4.0             # solid disc above the channels
RIB_W = 3.0               # width of the two inner ribs
CHANNEL_W = 7.0           # width of a channel; the plate bridges it (rule: 20 or less)
TOP_EDGE = 0.8            # rounded-off top edge of the disc
STEM_D = 14.0
ROOT_FLARE = 5.0          # 45 degree cone where the stem meets the disc
KNOB_D = 34.0             # knob: at least 30 across
KNOB_T = 8.0              # height of the knob's straight side
KNOB_EDGE = 2.0
HEIGHT = 130.0            # over all
LEAN = 0.90               # mm outwards per mm of height: 42 degrees from upright, where disc and knob widen (rule: 45 or less)
# the pot (bought): what the card asks for
POT_H_MIN, POT_H_MAX = 70.0, 100.0     # height of the pot
POT_W_MIN = 55.0          # inside width at the bottom: a finger (15 mm) fits beside the disc
POT_ML_MIN = 200          # ml the pot holds at least, full to the rim
FINGER = 15.0
KNOB_ROOM = 20.0          # at least this much stem and knob stands above the rim
TUG = 70.0                # a hand's width: the fast pull stops there
INTER_MACHINE_VARIATION_MM = 0.15
PLA = 1.24                # g/cm3
WALLS = 0.85              # two wall loops of the stock profile
SIDE_PUSH = 10.0          # N sideways at the knob, disc jammed against the pot (a child leaning on it)
LAYER_STRENGTH = 25.0     # MPa across the layers of PLA; assumed, not measured

_spec = importlib.util.spec_from_file_location("ch_plus_1_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

UP = (Align.CENTER, Align.CENTER, Align.MIN)
EDGE_H = CHANNEL_H + PLATE_T
KNOB_CONE = (KNOB_D - STEM_D) / 2 / LEAN
KNOB_Z = HEIGHT - KNOB_T - KNOB_CONE    # where the knob starts to widen
CHANNELS_Y = (-(CHANNEL_W + RIB_W), 0.0, CHANNEL_W + RIB_W)


def pull_disc():
    """print orientation = use orientation: ribs on the bed, knob up"""
    foot_r = DISC_D / 2 - CHANNEL_H * LEAN
    plate = Pos(0, 0, CHANNEL_H) * Cylinder(DISC_D / 2, PLATE_T, align=UP)
    plate = chamfer(plate.faces().sort_by(Axis.Z)[-1].edges(), TOP_EDGE)
    d = plate + Cone(foot_r, DISC_D / 2, CHANNEL_H, align=UP)
    for y in CHANNELS_Y:
        d -= Pos(0, y, 0) * Box(2 * DISC_D, CHANNEL_W, CHANNEL_H, align=UP)
    knob = Pos(0, 0, HEIGHT - KNOB_T) * Cylinder(KNOB_D / 2, KNOB_T, align=UP)
    knob = fillet(knob.faces().sort_by(Axis.Z)[-1].edges(), KNOB_EDGE)
    d += Pos(0, 0, EDGE_H) * Cone(STEM_D / 2 + ROOT_FLARE, STEM_D / 2, ROOT_FLARE, align=UP)
    d += Pos(0, 0, EDGE_H - 1) * Cylinder(STEM_D / 2, HEIGHT - EDGE_H - 1, align=UP)
    d += Pos(0, 0, KNOB_Z) * Cone(STEM_D / 2, KNOB_D / 2, KNOB_CONE, align=UP)
    return d + knob


def assembly_checks(p):
    out, tol = {}, INTER_MACHINE_VARIATION_MM
    assert len(p.solids()) == 1
    bb = p.bounding_box()
    assert abs(bb.min.Z) < 1e-6 and abs(bb.size.Z - HEIGHT) < 0.01 and abs(bb.size.X - DISC_D) < 0.01
    # ribs: what stands on the bed and on the bottom of the pot, from the solid
    feet = [f for f in p.faces() if abs(f.center().Z) < 1e-6]
    assert len(feet) == len(CHANNELS_Y) + 1, len(feet)
    out["rib_area_mm2"] = round(sum(f.area for f in feet), 1)
    out["rib_length_mm"] = round(out["rib_area_mm2"] / RIB_W, 1)
    # the channels are open from side to side, and closed above
    for y in CHANNELS_Y:
        for x in (-DISC_D / 2 + 1, 0, DISC_D / 2 - 1):
            assert not p.is_inside((x, y, CHANNEL_H / 2)), (x, y)
        assert p.is_inside((0, y, CHANNEL_H + PLATE_T / 2))
    out["bridge_mm"] = CHANNEL_W
    assert CHANNEL_W <= 20 and RIB_W >= 1.6
    # the smallest allowed pot: the disc goes in with room for a finger on one side; the knob stands above the rim of the tallest
    out["room_beside_disc_min_mm"] = round(POT_W_MIN - DISC_D - 2 * tol, 1)
    assert out["room_beside_disc_min_mm"] + 2 * tol >= FINGER
    out["above_rim_mm"] = [HEIGHT - POT_H_MAX, HEIGHT - POT_H_MIN]
    assert HEIGHT - POT_H_MAX >= KNOB_ROOM + KNOB_EDGE
    # the fast pull stops a hand's width up: seen from the bottom of the lowest pot, the disc is then level with the rim, not above it
    out["disc_above_rim_after_tug_mm"] = TUG - POT_H_MIN
    assert out["disc_above_rim_after_tug_mm"] <= 0
    # knob and disc: nothing under 30 mm if the stem ever broke at either end
    out["smallest_piece_if_the_stem_snaps_mm"] = min(DISC_D, KNOB_D)
    assert out["smallest_piece_if_the_stem_snaps_mm"] >= 30
    # stem, printed upright with two wall loops (infill not counted)
    ri, ro = STEM_D / 2 - WALLS, STEM_D / 2
    inertia, ring = math.pi / 4 * (ro ** 4 - ri ** 4), math.pi * (ro ** 2 - ri ** 2)
    out["stem_bending_MPa_at_10_N_sideways"] = round(SIDE_PUSH * (HEIGHT - EDGE_H) * ro / inertia, 1)
    worst = max(MODEL.weight(dict(MODEL.base(), pot_g=25), 210, 600), 0)
    out["pull_on_stem_N_heaviest_pot_hardest_tug"] = round(worst, 1)
    out["stem_pull_MPa"] = round(worst / ring, 2)
    out["stem_pull_MPa_if_somebody_holds_the_pot_100_N"] = round(100 / ring, 1)
    assert out["stem_bending_MPa_at_10_N_sideways"] < LAYER_STRENGTH / 2 and 100 / ring < LAYER_STRENGTH / 2
    # standing empty in the pot: push at the knob that tips it (it then leans on the rim)
    m = p.volume * PLA / 1000
    c = p.center()
    out["solid_mass_g"] = round(m, 1)
    out["centre_of_mass_height_mm"] = round(c.Z, 1)
    out["push_that_tips_the_empty_disc_N"] = round(m * 9.81e-3 * (DISC_D / 2 - CHANNEL_H * LEAN) / HEIGHT, 3)
    out["overhang_deg"] = round(math.degrees(math.atan(LEAN)), 1)
    return out


def preview_below(stl, png):
    """a second preview, from below: the three open channels and the four ribs"""
    import numpy as np
    import trimesh
    mesh = trimesh.load(stl, force="mesh")
    v, f = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=2.0)
    a, b = math.radians(130), math.radians(25)
    tilt = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    turn = np.array([[math.cos(b), -math.sin(b), 0], [math.sin(b), math.cos(b), 0], [0, 0, 1]])
    _view((v - mesh.bounds.mean(0))[f], tilt @ turn, 700, np.array([0.3, 0.5, 0.8])).save(png)


def main():
    import trimesh
    p = pull_disc()
    chk = assembly_checks(p)
    print(json.dumps(chk, indent=1))
    m = trimesh.load(export_part(p, os.path.join(HERE, "out"), "pull_disc"), force="mesh")
    preview_below(os.path.join(HERE, "out", "pull_disc.stl"), os.path.join(HERE, "out", "preview", "pull_disc_below.png"))
    bbox = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"disc": DISC_D, "edge": EDGE_H, "land_w": RIB_W, "land_l": chk["rib_length_mm"]}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] / x - 1) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0, h = MODEL.base(), MODEL.homes()
    n = MODEL.tuned(p0)
    t = MODEL.trial(p0, n)
    pct = lambda x: round(100 * x)
    orc = {"pot_slow": "stays down" if t[0] else "comes up", "pot_fast": "comes up" if t[1] else "stays down",
           "spoons_water": int(p0["water"]), "spoons_starch_start": int(p0["starch"]), "spoons_starch_nominal": n,
           "spoons_starch_9_of_10_homes": [h["spoons"][0], h["spoons"][2]], "spoons_starch_low": h["spoons"][0], "spoons_starch_high": h["spoons"][2], "spoons_starch_most": h["spoons"][3],
           "starch_g_9_of_10_homes": [round(h["starch_g"][0]), round(h["starch_g"][2])], "starch_g_most": math.ceil(h["starch_g"][3]),
           "goo_depth_mm_9_of_10_homes": [round(h["depth_mm"][0]), round(h["depth_mm"][2])], "goo_ml_most": math.ceil(h["goo_ml"][3]),
           "pot_and_goo_g_9_of_10_homes": [round(h["weight_N"][0] / 9.81e-3), round(h["weight_N"][2] / 9.81e-3)],
           "homes_slow_pot_stays_pct": pct(h["slow"]), "homes_fast_pot_lifts_first_go_pct": pct(h["fast"]),
           "homes_both_first_go_pct": pct(h["first"]), "homes_both_after_help_row_pct": pct(h["helped"]),
           "homes_pot_stays_after_1_2_3_more_water_pct": [pct(h["thin"][x]) for x in (1, 2, 3)],
           "disc_mm": DISC_D, "knob_mm": KNOB_D, "height_mm": HEIGHT, "pot_height_mm": [POT_H_MIN, POT_H_MAX],
           "tug_mm": TUG, "profile_slow": ["disc rises", "disc leaves the goo", "pot still on the tray"],
           "profile_fast": ["disc and pot rise together", "disc slips out", "pot drops back"]}
    # goo of the fullest recipe, plus the 9-12 water, fits the smallest pot the card allows
    orc["pot_ml_smallest"] = POT_ML_MIN
    orc["goo_ml_most_with_3_more_water"] = math.ceil(h["goo_ml"][3] + 3 * MODEL.ASSUMPTIONS["spoon"]["range"][1])
    assert orc["goo_ml_most_with_3_more_water"] < POT_ML_MIN
    print(json.dumps(orc))
    assert orc["pot_slow"] == "stays down" and orc["pot_fast"] == "comes up"
    assert orc["homes_both_after_help_row_pct"] >= 95 and orc["homes_pot_stays_after_1_2_3_more_water_pct"][2] >= 95

    feats = []

    def f(name, xyz, face):
        feats.append({"part": "pull_disc", "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("knob_top", (0, 0, HEIGHT), "top of the knob")
    f("knob_side", (0, -KNOB_D / 2, HEIGHT - KNOB_T / 2), "side of the knob, front")
    f("knob_under", (0, -(STEM_D + KNOB_D) / 4, KNOB_Z + KNOB_CONE / 2), "sloping underside of the knob: fingers pull here")
    f("stem_middle", (0, -STEM_D / 2, (EDGE_H + KNOB_Z) / 2), "stem, front")
    f("disc_top", (0, -(DISC_D / 2 - 4), EDGE_H), "top face of the disc")
    f("disc_edge", (0, -DISC_D / 2, CHANNEL_H + PLATE_T / 2), "edge of the disc, front")
    f("disc_bottom", (0, 0, 0), "level of the ribs: stands on the bottom of the pot")
    for i, y in enumerate(CHANNELS_Y, 1):
        f(f"channel_{i}", (DISC_D / 2 - 1, y, CHANNEL_H / 2), "open end of a channel under the disc")
    f("rib", (0, RIB_W / 2 + CHANNEL_W / 2, 0), "one of the four ribs")
    parts = [{"id": "pull_disc", "name": "pull disc", "qty": 1, "bbox_mm": bbox, "min_wall_mm": RIB_W, "role": "pulled out of the goo",
              "load_path": True, "small": False, "marks": [], "print_face": "ribs on the bed, knob up"}]
    rows = {"pull_disc": ["pull disc", "1", "ribs on the bed, knob up"]}
    for name, d in (("oracle", orc), ("features", feats), ("parts", parts), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, name + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
