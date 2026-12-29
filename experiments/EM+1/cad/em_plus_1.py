#!/usr/bin/env python3
"""EM+1 How Far Does the Magnet Reach?: the stand, one parametric part (build123d).

One upright frame, printed lying on its back. On top a drawer, open in front, takes the magnet wand of EM-1 lying flat, three dots
down; a low ridge keeps the wand from sliding out. Under the drawer is the gap, with a scale just behind it: 0 at the stand's underside,
a line every 5 mm, numbers every 10. In the base, right under the magnet, a hole leads the string down, under the raised base and out to
the front. Pulling the string lowers the clip. Two flat feet are taped to the table.

Axes as printed: x = width, y = up in use, z = depth (0 = the back, on the bed; DEPTH = the front in use). y = 0 is the top of the base.
Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-333): no outside geometry.
Run:  .venv/bin/python experiments/EM+1/cad/em_plus_1.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Box, Cylinder, Cone, Plane, Polygon, Pos, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MODEL = _load("em_plus_1_model", "experiments", "EM+1", "model.py")
EM1 = _load("em_1", "experiments", "EM-1", "cad", "em_1.py")       # the real wand

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
PLA = 1.24                      # g/cm3
DEPTH = 46.0                    # back to front
INSIDE = 66.0                   # between the columns
ROOM = 100.0                    # base to the underside of the drawer
COL_T = 2.0                     # columns
BASE_T = 2.4                    # base
FLOOR_T = 2.0                   # floor of the drawer, between wand and gap
LIFT = 4.0                      # the base stands this high, the string runs under it
FOOT_W, FOOT_T = 16.0, 2.4      # flat feet, outside the columns
# the drawer and its fits
WAND_D, WAND_H, HANDLE_W = EM1.HEAD_D, EM1.HEAD_H, EM1.HANDLE_W
AXIS_Z = 25.0                   # middle of the magnet, from the back
PLAY = 0.4                      # free fit: wand head to the stops, handle to the shoulder block
RIDGE = 1.2                     # ridge at the front edge of the floor
OVER = 0.6                      # free fit: room over the wand when it is lifted across the ridge
CAVITY_H = WAND_H + RIDGE + OVER
ROOF_T, STOP_T = 1.6, 2.0
SHOULDER_X, SHOULDER_H = 14.2, 8.0
ROOF_R = 20.0                   # right end of the roof
# string
HOLE_D = 4.0                    # string hole; free for any string, stops a 2 cm tape flag
HOLE_CH = 0.8                   # round-off at both ends
# scale
SCALE_L, SCALE_R = -9.5, 14.0   # left and right edge
SCALE_FACE = 14.0               # its face, from the back
SCALE_WALL, SCALE_T = 1.8, 2.6
MARK_DEPTH, MARK_W = 0.8, 0.9
DIGIT_H, DIGIT_X = 6.0, 8.9
MARKS_TO = 50
CLIP_W = 8.0                    # paper clip, width


def block(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


HALF = INSIDE / 2 + COL_T
FLOOR_Y = ROOM + FLOOR_T        # top of the drawer's floor
LEFT = -(WAND_D / 2 + PLAY)     # left stop
BACK = AXIS_Z - WAND_D / 2 - PLAY
SHOULDER_Z = AXIS_Z - HANDLE_W / 2 - PLAY


def stand():
    s = block(-HALF, HALF, -BASE_T, 0, 0, DEPTH)
    for g in (-1, 1):
        a, b = sorted((g * INSIDE / 2, g * HALF))
        s += block(a, b, -BASE_T - LIFT, FLOOR_Y, 0, DEPTH)
        a, b = sorted((g * INSIDE / 2, g * (HALF + FOOT_W)))
        s += block(a, b, -BASE_T - LIFT, -BASE_T - LIFT + FOOT_T, 0, DEPTH)
    s += block(-HALF, HALF, ROOM, FLOOR_Y, 0, DEPTH)
    top = FLOOR_Y + CAVITY_H
    s += block(LEFT - STOP_T, SHOULDER_X, FLOOR_Y, top, 0, BACK)                 # back stop
    s += block(LEFT - STOP_T, LEFT, FLOOR_Y, top + ROOF_T, 0, DEPTH)             # left stop
    s += block(LEFT - STOP_T, ROOF_R, top, top + ROOF_T, 0, DEPTH)               # roof
    s += block(SHOULDER_X, HALF, FLOOR_Y, FLOOR_Y + SHOULDER_H, 0, SHOULDER_Z)   # shoulder block behind the handle
    s += block(SHOULDER_X, ROOF_R, FLOOR_Y, top, 0, BACK)
    # ridge: 45 degrees up, flat, to the front edge
    z0 = AXIS_Z + WAND_D / 2 + PLAY
    prof = Plane.YZ * Polygon((FLOOR_Y - 0.5, z0 - 0.5), (FLOOR_Y + RIDGE, z0 + RIDGE), (FLOOR_Y + RIDGE, DEPTH), (FLOOR_Y - 0.5, DEPTH), align=None)
    s += Pos(LEFT, 0, 0) * extrude(prof, ROOF_R - LEFT)
    # scale: a hollow post against the back
    s += block(SCALE_L, SCALE_R, -0.5, ROOM + 0.5, 0, SCALE_FACE)
    s -= block(SCALE_L + SCALE_WALL, SCALE_R - SCALE_WALL, 0, ROOM, -1, SCALE_FACE - SCALE_T)
    for mm in range(5, MARKS_TO + 1, 5):
        y, long_ = ROOM - mm, mm % 10 == 0
        s -= block(SCALE_L + 0.8, 3.8 if long_ else -0.5, y - MARK_W / 2, y + MARK_W / 2, SCALE_FACE - MARK_DEPTH, SCALE_FACE + 1)
        if long_:
            s -= Pos(DIGIT_X, y, SCALE_FACE - MARK_DEPTH) * extrude(stroke_text(str(mm), height=DIGIT_H), MARK_DEPTH + 1)
    # string hole, under the magnet
    s -= Pos(0, -BASE_T / 2, AXIS_Z) * Rot(90, 0, 0) * Cylinder(HOLE_D / 2, BASE_T + 2)
    for y, turn in ((-HOLE_CH / 2, -90), (-BASE_T + HOLE_CH / 2, 90)):
        s -= Pos(0, y, AXIS_Z) * Rot(turn, 0, 0) * Cone(HOLE_D / 2, HOLE_D / 2 + HOLE_CH, HOLE_CH)
    # the base's lower front edge, where the string bends
    e = [e for e in s.edges() if abs(e.center().Z - DEPTH) < 1e-6 and abs(e.center().Y + BASE_T) < 1e-6 and abs(e.center().X) < 1]
    s = chamfer(e, 1.0)
    return s


def wand_in_place(lift=0.0, dx=0.0, dz=0.0):
    """the real EM-1 wand (its own z = 0 is the skin face with the dots) lying in the drawer, dots down"""
    w = Rot(-90, 0, 0) * EM1.wand()     # its z axis (skin to roof) becomes +y; the handle stays along +x
    return Pos(dx, FLOOR_Y + lift, AXIS_Z + dz) * w


def vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def assembly_checks(S):
    out = {}
    w = wand_in_place(0.02)
    bb = w.bounding_box()
    assert abs(bb.min.Y - FLOOR_Y - 0.02) < 1e-3 and bb.max.X > 100, "wand not dots down with its handle to the right"
    # 1 the real wand fits, at nominal and with everything 0.15 mm tighter
    assert vol(w & S) < 1.0
    for dx in (-INTER_MACHINE_VARIATION_MM, INTER_MACHINE_VARIATION_MM):
        for dz in (-INTER_MACHINE_VARIATION_MM, INTER_MACHINE_VARIATION_MM):
            assert vol(wand_in_place(0.02 + INTER_MACHINE_VARIATION_MM, dx, dz) & S) < 1.0, (dx, dz)
    # 2 it slides in from the front, lifted over the ridge
    for k in range(0, 9):
        v = vol(wand_in_place(RIDGE + OVER / 2, 0, 5.0 * k) & S)
        assert v < 1.0, ("path", k, v)
    # 3 it is held: pushed out to the front, the left, the right or up by 2 mm it meets the stand
    held = {n: round(vol(wand_in_place(0.02, *d) & S), 1) for n, d in (("front", (0, 2)), ("back", (0, -2)), ("left", (-2, 0)), ("right", (2, 0)))}
    held["up"] = round(vol(wand_in_place(RIDGE + OVER + 0.5) & S), 1)
    assert min(held.values()) > 1.0, held
    out["wand_held_mm3_at_2_mm"] = held
    a = math.radians(45)
    m_wand = 12.1 + 18.4       # g: wand (EM-1 check_mesh) + magnet 25 x 5 mm at 7.5 g/cm3
    mu = 0.3
    out["push_to_slide_wand_over_ridge_N"] = round(m_wand * 9.81e-3 * (math.sin(a) + mu * math.cos(a)) / (math.cos(a) - mu * math.sin(a)), 2)
    # 4 one dot shows under the handle, beside the stand
    third = EM1.HEAD_D / 2 + 8 + 18
    assert third - EM1.DOT_D / 2 > HALF
    out["third_dot_clear_of_stand_mm"] = round(third - EM1.DOT_D / 2 - HALF, 1)
    # 5 hole open, straight under the magnet; way under the base open to the front; scale stands clear of the clip
    assert not S.is_inside((0, -BASE_T / 2, AXIS_Z)) and S.is_inside((HOLE_D, -BASE_T / 2, AXIS_Z))
    for z in range(int(AXIS_Z), int(DEPTH) + 1, 3):
        assert not S.is_inside((0, -BASE_T - LIFT / 2, z))
    out["clip_to_scale_mm"] = round(AXIS_Z - SCALE_FACE, 1)
    out["clip_turned_edgeways_to_scale_mm"] = round(AXIS_Z - SCALE_FACE - CLIP_W / 2, 1)
    assert out["clip_turned_edgeways_to_scale_mm"] >= 5
    # reading error from an eye that is 30 mm too high or too low, 400 mm away
    out["reading_error_eye_30mm_off_mm"] = round(30 * (AXIS_Z - SCALE_FACE) / 400, 1)
    # 6 marks are cut and the plastic behind them stays
    for mm in range(5, MARKS_TO + 1, 5):
        assert not S.is_inside((-6, ROOM - mm, SCALE_FACE - MARK_DEPTH / 2)) and S.is_inside((-6, ROOM - mm, SCALE_FACE - MARK_DEPTH - 0.3)), mm
    assert SCALE_T - MARK_DEPTH >= 1.2 - 1e-9
    assert SCALE_R - SCALE_L - 2 * SCALE_WALL <= 20.0
    # 7 room: longest clips, widest reach
    h = MODEL.homes()
    out["clip_end_above_base_mm_least"] = {"one clip": round(h["low_min"], 1), "two clips": round(h["low2_min"], 1)}
    assert h["low2_min"] > 3 and MARKS_TO > h["reach1"][2] + 10
    # 8 steady
    com, vS = S.center(), S.volume * PLA / 1000
    g = vS + m_wand
    y0 = -BASE_T - LIFT
    zc = (vS * com.Z + m_wand * AXIS_Z) / g
    out["stand_g_solid"], out["with_wand_g"] = round(vS, 1), round(g, 1)
    top = FLOOR_Y + CAVITY_H - y0
    out["push_that_tips_it_at_the_top_untaped_N"] = {"to the front": round(g * 9.81e-3 * (DEPTH - zc) / top, 2), "to the back": round(g * 9.81e-3 * zc / top, 2)}
    out["slides_at_N_untaped"] = round(0.3 * g * 9.81e-3, 2)
    F, _ = MODEL.clip_pull(SKIN_TO_GAP + 0.3, Br=1.32)
    out["pull_off_N"] = round(F, 2)
    out["sheet_test_pull_times_weight"] = round(MODEL.ratio(MODEL.base(), MODEL.INPUTS["sheet_gap"]["value"]), 1)
    s = S.bounding_box().size
    out["size_mm"] = [round(v, 1) for v in (s.X, s.Y, s.Z)]
    assert max(s.X, s.Y, s.Z) <= 170 and min(s.X, s.Y, s.Z) >= 30
    return out


SKIN_TO_GAP = EM1.SKIN + FLOOR_T


def main():
    import trimesh
    S = stand()
    assert len(S.solids()) == 1
    for k, v in (("skin", EM1.SKIN), ("floor", FLOOR_T), ("room", ROOM), ("R", EM1.MAGNET_D / 2), ("L", EM1.MAGNET_T)):
        assert abs(MODEL.INPUTS[k]["value"] - v) < 1e-9, ("model.py INPUTS differ from the CAD", k)
    chk = assembly_checks(S)
    m = trimesh.load(export_part(S, os.path.join(HERE, "out"), "stand"), force="mesh")
    bbox = [round(float(v), 2) for v in m.bounds[1] - m.bounds[0]]
    h = MODEL.homes(); lid, left = MODEL.steel_lid()
    r1 = lambda t: [round(x, 1) for x in t]
    pc = lambda k: round(100 * h[k])
    orc = {"reach_low": math.floor(h["reach1"][0]), "reach_high": round(h["reach1"][2]), "reach_middle": round(h["reach1"][1]),
           "two_low": round(h["reach2"][0]), "two_high": round(h["reach2"][2]), "two_middle": round(h["reach2"][1]), "two_less_middle": round(h["less"][1]),
           "sheet_gap_mm": MODEL.INPUTS["sheet_gap"]["value"], "sheet_pull_times_weight": r1(h["sheet"]), "tries_differ_by_mm": r1(h["spread"]),
           "homes_past_15_mm_pct": pc("floats_past_15"), "homes_guess_25_nearest_pct": pc("guess"), "homes_sheets_stay_pct": pc("sheets_stay"),
           "homes_sheets_stay_3_mm_before_the_end_pct": pc("sheets_stay_near_the_end"), "homes_two_less_pct": pc("two_less"), "homes_two_not_half_pct": pc("two_not_half"),
           "steel_lid_drops_clip_pct": round(100 * lid), "steel_lid_pull_left_times_weight": r1(left),
           "magnet_face_to_underside_mm": SKIN_TO_GAP, "pull_off_N": chk["pull_off_N"], "size_mm": bbox,
           "eye": "level with the tip of the clip, about 40 cm in front"}
    print(json.dumps(chk, indent=1)); print(json.dumps(orc, indent=1))
    feats = []

    def f(name, xyz, face):
        feats.append({"part": "stand", "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("drawer", (0, FLOOR_Y + CAVITY_H / 2, DEPTH), "open front of the drawer: the wand goes in here, dots down, handle to the right")
    f("wand_axis", (0, FLOOR_Y, AXIS_Z), "place of the wand's own origin (middle of the magnet, skin face) when it lies in the drawer; the wand is turned -90 degrees about x")
    f("ridge", (0, FLOOR_Y + RIDGE, DEPTH), "low ridge that keeps the wand in")
    f("third_dot", (EM1.HEAD_D / 2 + 26, FLOOR_Y, AXIS_Z), "third dot of the wand, seen from below beside the stand")
    f("handle_out", (EM1.WAND_L - EM1.HEAD_D / 2, FLOOR_Y + WAND_H / 2, AXIS_Z), "end of the wand's handle, sticking out to the right")
    f("underside", (0, ROOM, AXIS_Z), "underside of the drawer: the clip sticks here first; 0 of the scale")
    f("scale_0", (SCALE_L, ROOM, SCALE_FACE), "0 of the scale")
    for mm in range(5, MARKS_TO + 1, 5):
        f(f"scale_{mm}", (SCALE_L + 0.8, ROOM - mm, SCALE_FACE), f"line at {mm} mm" + (", with its number" if mm % 10 == 0 else ""))
    f("clip_tip_at_15", (0, ROOM - 15, AXIS_Z), "tip of the clip in the sheet test")
    f("clip_tip_at_reach", (0, ROOM - orc["reach_middle"], AXIS_Z), "tip of the clip at the widest gap (answer: result page only)")
    f("hole", (0, 0, AXIS_Z), "string hole in the base, under the magnet")
    f("string_out", (0, -BASE_T - LIFT / 2, DEPTH), "the string comes out here, under the front edge of the base")
    f("foot_left", (-(HALF + FOOT_W / 2), -BASE_T - LIFT + FOOT_T, DEPTH / 2), "left foot: tape goes over it")
    f("foot_right", (HALF + FOOT_W / 2, -BASE_T - LIFT + FOOT_T, DEPTH / 2), "right foot: tape goes over it")
    f("table", (0, -BASE_T - LIFT, DEPTH / 2), "table top")
    pj = [{"id": "stand", "name": "stand", "qty": 1, "bbox_mm": bbox, "min_wall_mm": min(COL_T, ROOF_T), "role": "holds the wand up over the gap; scale; string hole",
           "load_path": True, "small": False, "marks": ["a line every 5 mm from 5 to 50, 0.8 mm deep", "numbers 10, 20, 30, 40, 50, 6 mm tall, 0.8 mm deep"],
           "print_face": "its back on the bed, open front up"}]
    rows = {"stand": ["stand", "1", pj[0]["print_face"]]}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pj), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
