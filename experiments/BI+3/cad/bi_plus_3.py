#!/usr/bin/env python3
"""BI+3 Damp or Dry? A Minibeast Choice: parametric parts (build123d).

Three loose parts, stacked: a base with a low rim, a ring of walls, a lid. Two paper-towel squares lie on the base, one in each
room. The wall stands on their edges and holds them flat, so no woodlouse can hide under a towel. The bar across the wall covers
the gap between the towels; the rib under it keeps water from crossing. Lid off, wall off: only a base with open ends is left, and
the woodlice walk out. The two rooms are the same in every way.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-289): no outside geometry.
Run:  .venv/bin/python experiments/BI+3/cad/bi_plus_3.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import os
import sys

from build123d import Align, Axis, Box, Plane, Pos, RectangleRounded, chamfer, extrude, loft

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
TOL = 0.15                # machine-to-machine variation
EDGE = 0.4                # first-layer chamfer
# base
BASE_L, BASE_W = 134.0, 66.0    # inside the rim
FLOOR = 1.2
RIM_T, RIM_H = 1.6, 4.0         # rim wall; its height above the floor
RIM_CORNER = 4.0                # inside corner radius
TAB_L, TAB_W, TAB_T = 15.0, 40.0, 2.0   # hand tabs at both ends, as wide as the opening in the rim
TAB_CORNER = 5.0
RIB_W, RIB_H = 2.4, 1.2         # rib between the towels
LETTER_H, LETTER_DEEP, LETTER_STROKE = 9.0, 0.8, 1.4
# wall
WALL_GAP = 1.5                  # free all round between wall and rim: room for a towel edge that curls up (loose fit, no variants)
WALL_T, WALL_H = 1.6, 18.0
WALL_CORNER = 3.5               # outside corner radius
FOOT, FOOT_H = 3.0, 1.2         # the foot stands out this far inwards, to press on the towels; above it a 45 degree slope
BAR_W, BAR_H, BAR_BEVEL = 12.0, 2.8, 1.2
GROOVE_W, GROOVE_D = 3.6, 1.6   # under the bar, over the rib: rib + 1.2
SLOT_W, SLOT_Z, SLOT_H = 1.0, 5.5, 8.0  # air slots: narrower than a grown woodlouse
SLOT_PITCH, SLOT_FIRST, SLOTS_SIDE = 8.0, 12.0, 7
SLOTS_END = 5
# lid
LID_T, LIP_T, LIP_H = 1.2, 1.2, 4.0
LID_GAP = 0.5                   # free fit, on each side of the wall
# paper towel, cut by the grown-up
TOWEL, TOWEL_MIN = 65.0, 63.0   # side of a square, folded double
TOWEL_T = (0.3, 1.2)            # thickness when pressed: assumed, not measured
WOODLOUSE_W = 3.0               # narrowest grown woodlouse allowed on the card (8 mm long or more): assumed, not measured
PLA = 1.24

_spec = importlib.util.spec_from_file_location("bi_plus_3_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

WALL_L, WALL_W = BASE_L - 2 * WALL_GAP, BASE_W - 2 * WALL_GAP      # outside
LID_L, LID_W = WALL_L + 2 * (LID_GAP + LIP_T), WALL_W + 2 * (LID_GAP + LIP_T)
B = (Align.CENTER, Align.CENTER, Align.MIN)


def slab(length, width, r, h, z=0.0):
    return Pos(0, 0, z) * extrude(RectangleRounded(length, width, r), h)


def base():
    outer = slab(BASE_L + 2 * RIM_T, BASE_W + 2 * RIM_T, RIM_CORNER + RIM_T, FLOOR + RIM_H)
    body = outer - slab(BASE_L, BASE_W, RIM_CORNER, RIM_H + 1, FLOOR)
    end = BASE_L / 2 + RIM_T
    tabs = extrude(RectangleRounded(2 * (end + TAB_L), TAB_W, TAB_CORNER), TAB_T)
    keep_out = Box(BASE_L, BASE_W, TAB_T + 1, align=B)
    openings = Pos(0, 0, FLOOR) * Box(2 * end + 1, TAB_W, RIM_H + 1, align=B)
    body = body - openings + (tabs - Pos(0, 0, FLOOR) * keep_out)
    body = chamfer(body.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    body += Pos(0, 0, FLOOR) * Box(RIB_W, BASE_W, RIB_H, align=B)
    for s, x in (("A", -1), ("B", 1)):
        t = extrude(stroke_text(s, height=LETTER_H, stroke=LETTER_STROKE), LETTER_DEEP + 1)
        body -= Pos(x * (end + TAB_L / 2), 0, TAB_T - LETTER_DEEP) * t
    return body


def slot_spots():
    """(x, y, along) of every air slot; along: the wall it is in runs along x or y"""
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            out += [(sx * (SLOT_FIRST + i * SLOT_PITCH), sy * (WALL_W - WALL_T) / 2, "x") for i in range(SLOTS_SIDE)]
        out += [(sx * (WALL_L - WALL_T) / 2, (i - (SLOTS_END - 1) / 2) * SLOT_PITCH, "y") for i in range(SLOTS_END)]
    return out


def wall():
    li, wi, ri = WALL_L - 2 * WALL_T, WALL_W - 2 * WALL_T, WALL_CORNER - WALL_T
    w = slab(WALL_L, WALL_W, WALL_CORNER, WALL_H)
    w = chamfer(w.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    small = RectangleRounded(li - 2 * FOOT, wi - 2 * FOOT, ri)
    w -= Pos(0, 0, -1) * extrude(small, FOOT_H + 1)
    w -= loft([Pos(0, 0, FOOT_H) * small, Pos(0, 0, FOOT_H + FOOT) * RectangleRounded(li, wi, ri)])
    w -= slab(li, wi, ri, WALL_H, FOOT_H + FOOT)
    bar = Box(BAR_W, wi + WALL_T, BAR_H, align=B)
    bar = chamfer(bar.faces().sort_by(Axis.Z)[-1].edges().filter_by(Axis.Y), BAR_BEVEL)
    w += bar
    w -= Pos(0, 0, -1) * Box(GROOVE_W, WALL_W + 1, GROOVE_D + 1, align=B)
    for x, y, along in slot_spots():
        dx, dy = (SLOT_W, 3 * WALL_T) if along == "x" else (3 * WALL_T, SLOT_W)
        w -= Pos(x, y, SLOT_Z) * Box(dx, dy, SLOT_H, align=B)
    return w


def lid():
    """print orientation: flat top on the bed, lip up. In use it is turned over"""
    p = slab(LID_L, LID_W, WALL_CORNER + LID_GAP + LIP_T, LID_T + LIP_H)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    return p - slab(LID_L - 2 * LIP_T, LID_W - 2 * LIP_T, WALL_CORNER + LID_GAP, LIP_H + 1, LID_T)


def wall_z(towel):
    return FLOOR + towel


def lid_in_use(part, towel):
    return Pos(0, 0, wall_z(towel) + WALL_H + LID_T + 0.01) * part.rotate(Axis.X, 180)


def _vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def assembly_checks(P):
    out = {}
    b, w, d = P["base"], P["wall"], P["lid"]
    # 1. fits, measured on the solids, nominal and with both parts 0.15 mm off
    ws, bs, ds = (p.bounding_box().size for p in (w, b, d))
    assert abs(ws.X - WALL_L) < .01 and abs(ws.Y - WALL_W) < .01
    fits = {"wall in rim": (BASE_L - ws.X, BASE_W - ws.Y), "lid over wall": (ds.X - 2 * LIP_T - ws.X, ds.Y - 2 * LIP_T - ws.Y),
            "groove over rib": (GROOVE_W - RIB_W,)}
    out["clearance_total_mm"] = {k: {"nominal": round(min(v), 2), "worst": round(min(v) - 2 * TOL, 2)} for k, v in fits.items()}
    assert all(v["worst"] >= 0.35 for v in out["clearance_total_mm"].values()), out
    assert GROOVE_D - RIB_H >= 0.35                                    # the wall never hangs on the rib, even without towels
    # 2. posed: thin and thick towels, nothing cuts into anything
    for t in TOWEL_T:
        wp, dp = Pos(0, 0, wall_z(t)) * w, lid_in_use(d, t)
        for q, r in ((b, wp), (wp, dp), (b, dp)):
            assert _vol(q & r) < 1.0, (t, _vol(q & r))
        assert wall_z(t) + WALL_H - LIP_H > FLOOR + RIM_H               # the lid's lip stays above the rim
        assert t < RIM_H - 1.0                                         # the rim still holds the wall in place
    out["wall_held_by_rim_mm"] = [round(RIM_H - t, 1) for t in TOWEL_T]
    # 3. every towel edge is under the foot or the bar, wherever the towel lies, for every size allowed, and with the wall pushed
    #    aside as far as it goes: along the pod the rib stops its groove, across the pod the rim stops it
    play_x, play_y = min(WALL_GAP, (GROOVE_W - RIB_W) / 2), WALL_GAP
    out["wall_sideways_play_mm"] = {"along": round(play_x, 2), "across": round(play_y, 2)}
    foot_in_x, foot_in_y = WALL_L / 2 - WALL_T - FOOT, WALL_W / 2 - WALL_T - FOOT
    cover = {}
    for side in (TOWEL_MIN, TOWEL):
        lo = max(RIB_W / 2, 0) + side                                   # pushed against the rib: its far edge
        near = BASE_L / 2 - side                                        # pushed against the rim: its edge at the bar
        across = side - BASE_W / 2                                      # pushed against one long rim: the other edge
        cover[side] = {"end": round(lo - foot_in_x - play_x, 2), "bar": round(BAR_W / 2 - near - play_x, 2), "side": round(across - foot_in_y - play_y, 2)}
    out["towel_edge_under_the_wall_off_centre_mm"] = cover
    assert min(min(v.values()) for v in cover.values()) >= 0.8, cover
    assert TOWEL <= min(BASE_L / 2 - RIB_W / 2, BASE_W)
    # 4. holes and slots on the solid
    spots = slot_spots()
    for x, y, _ in spots:
        assert not w.is_inside((x, y, SLOT_Z + SLOT_H / 2)) and w.is_inside((x, y, SLOT_Z - 1.0)) and w.is_inside((x, y, WALL_H - 1))
    assert SLOT_W + TOL < WOODLOUSE_W / 2
    out["slots_in_each_room"] = len(spots) // 2
    # 5. both rooms the same: the wall is its own mirror image
    m = w.mirror(Plane.YZ)
    assert _vol(w - m) < 0.5 and _vol(m - w) < 0.5
    out["rooms_mirror_images"] = True
    # 6. the way out: floor and tab at both ends, no rim in the way
    for s in (-1, 1):
        x = s * (BASE_L / 2 + RIM_T / 2)
        assert not b.is_inside((x, 0, TAB_T + 0.2)) and b.is_inside((x, 0, FLOOR / 2)) and b.is_inside((x, BASE_W / 2 - 3, FLOOR + RIM_H - 1))
    out["step_on_the_way_out_mm"] = round(TAB_T - FLOOR, 2)
    out["bar_step_mm"] = BAR_H
    # 7. sizes
    out["room_mm"] = [round(WALL_L / 2 - WALL_T - BAR_W / 2, 2), round(WALL_W - 2 * WALL_T, 2), WALL_H]
    out["longest_part_mm"] = round(max(max(p.bounding_box().size) for p in P.values()), 1)
    assert out["longest_part_mm"] <= 170
    out["height_closed_mm"] = [round(wall_z(t) + WALL_H + LID_T, 1) for t in TOWEL_T]
    g = {k: p.volume * PLA / 1000 for k, p in P.items()}
    out["solid_g"] = {k: round(v, 1) for k, v in g.items()}
    # 8. raised loads: none. Sideways push at the lid's top edge that tips wall and lid over their long edge
    out["push_tips_wall_and_lid_N"] = round((g["wall"] + g["lid"]) * 9.81e-3 * (WALL_W / 2) / (WALL_H + LID_T), 2)
    return out


def main():
    import trimesh
    P = {"base": base(), "wall": wall(), "lid": lid()}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    out, bbox = os.path.join(HERE, "out"), {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        assert m.is_watertight and len(m.split()) == 1, n
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    # the assembled pod, for a look: lid lifted off
    t = 0.6
    from build123d import Compound
    export_part(Compound([P["base"], Pos(0, 0, wall_z(t)) * P["wall"]]), os.path.join(ROOT, "scratch", "BI+3"), "pod_open")
    export_part(Compound([P["base"], Pos(0, 0, wall_z(t)) * P["wall"], lid_in_use(P["lid"], t)]), os.path.join(ROOT, "scratch", "BI+3"), "pod_closed")
    cad = {"room_len": chk["room_mm"][0], "room_w": chk["room_mm"][1], "room_h": WALL_H, "slots": chk["slots_in_each_room"],
           "slot_area": SLOT_W * SLOT_H, "slot_len": WALL_T}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    h = MODEL.homes()
    pc = lambda x: round(100 * x)
    orc = {"count_minutes": list(MODEL.COUNTS), "animals": 6, "count_boxes": 18,
           "mean_in_damp_at_1_4_8_12_min": [round(MODEL.mean_count(MODEL.base(), m), 1) for m in (1, 4, 8, 12)],
           "homes_last_count_4_or_more_pct": pc(h["last"]["more"]), "homes_last_count_3_pct": pc(h["last"]["tie"]),
           "homes_last_count_2_or_fewer_pct": pc(h["last"]["less"]),
           "homes_three_counts_more_in_damp_pct": pc(h["total"]["more"]), "homes_three_counts_tie_pct": pc(h["total"]["tie"]),
           "three_counts_damp_9_of_10_homes": [h["total"]["p05"], h["total"]["p95"]],
           "homes_two_runs_all_counts_more_in_damp_pct": pc(h["both_total"]["more"]),
           "last_count_share_of_homes_pct": {str(i): pc(x) for i, x in enumerate(h["dist_last"])},
           "homes_last_count_4_or_more_pct_loose_towels": pc(MODEL.homes("towels lying loose: the dry one makes a hiding place")["last"]["more"]),
           "homes_last_count_4_or_more_pct_no_slots": pc(MODEL.homes("the same without air slots")["last"]["more"]),
           "homes_last_count_4_or_more_pct_no_lid": pc(MODEL.homes("no lid: both rooms bright")["last"]["more"]),
           "homes_more_in_damp_after_1_min_pct": pc(MODEL.homes(counts=(1,))["last"]["more"]),
           "minutes_in_pod_max": 12, "minutes_from_first_catch_to_release_max": 20,
           "towel_mm": [TOWEL_MIN, TOWEL], "room_mm": chk["room_mm"], "slot_mm": SLOT_W}
    print(json.dumps(orc))
    assert orc["homes_three_counts_more_in_damp_pct"] >= 80

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    end = BASE_L / 2 + RIM_T
    for s, n in ((-1, "A"), (1, "B")):
        f("base", f"letter_{n}", (s * (end + TAB_L / 2), 0, TAB_T), f"letter {n} cut into the hand tab, top")
        f("base", f"way_out_{n}", (s * (end - RIM_T / 2), 0, FLOOR), f"opening in the rim at end {n}, floor")
        f("base", f"towel_{n}", (s * (RIB_W / 2 + TOWEL / 2 + 0.4), 0, FLOOR), f"middle of the paper-towel square in room {n} ({TOWEL:.0f} mm square)")
        f("wall", f"room_{n}", (s * (BAR_W / 2 + chk['room_mm'][0] / 2), 0, 0), f"middle of room {n}, on the towel")
        f("wall", f"slots_front_{n}", (s * (SLOT_FIRST + 3 * SLOT_PITCH), -WALL_W / 2, SLOT_Z + SLOT_H / 2), f"air slots of room {n}, outside, front")
        f("wall", f"grip_{n}", (s * WALL_L / 4, -WALL_W / 2, WALL_H), "top edge, front: fingers lift the wall by both long sides")
    f("base", "rib", (0, 0, FLOOR + RIB_H), "rib between the two towels, top")
    f("base", "rim_front", (0, -(BASE_W / 2 + RIM_T / 2), FLOOR + RIM_H), "rim, front, top")
    f("wall", "bar", (0, 0, BAR_H), "middle bar, top: the woodlice are let in here")
    f("wall", "foot_front", (30, -(WALL_W / 2 - WALL_T - FOOT), FOOT_H), "foot that presses on the towel, inside, front")
    f("lid", "outside", (0, 0, 0), "flat top of the lid (on the bed when printed); in use (x, -y, height - z)")
    f("lid", "lip_front", (0, -LID_W / 2, LID_T + LIP_H / 2), "lip, outside, front")

    def pj(i, wall_mm, role, marks, face):
        return {"id": i, "name": i, "qty": 1, "bbox_mm": bbox[i], "min_wall_mm": wall_mm, "role": role, "load_path": False,
                "small": False, "marks": marks, "print_face": face}
    pp = [pj("base", FLOOR, "floor of both rooms; hand tabs at both ends", ["A", "B"], "floor on the bed, rim up"),
          pj("wall", WALL_T, "walls of both rooms, middle bar, air slots", [], "foot on the bed, open side up"),
          pj("lid", LID_T, "keeps both rooms equally dark", [], "flat top on the bed, lip up")]
    rows = {p["id"]: [p["name"], "1", p["print_face"]] for p in pp}
    for n, x in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(x, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
