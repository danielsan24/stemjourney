#!/usr/bin/env python3
"""CH+2 The Sieve Tower: parametric parts (build123d).

Five round parts that stack: a base, three sieves (holes 6, 3 and 1 mm wide) and a lid. The three sieves are the same outside, so
they stack in any order; the order is what the child changes. The foot of each sieve drops 5 mm into the part below and rests on a
cone, so the tower cannot slide apart; it lifts apart by hand. A sieve floor is two crossed layers of bars.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-301): no outside geometry.
Run:  .venv/bin/python experiments/CH+2/cad/ch_plus_2.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Circle, Plane, Polyline, Pos, Rectangle, Rot, extrude, make_face, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
BODY_D = 67.8             # outside width of the base and the sieves: five parts fit one 220 mm plate
WALL = 1.2                # side wall; carries only the parts and the mix above it (under 100 g)
NEST_CLEAR = 0.50         # foot of a sieve (or ring of the lid) in the part below, on the diameter: free class
NEST_DEEP = 5.0           # straight part of the foot
CONE_H = 1.7              # the foot widens to the body over this height (under 45 degrees, no support)
CONE_IN_LIFT = 1.0        # the inside cone starts this much higher, so the wall stays 1.2 mm thick
RIM_CHAMFER = 0.4         # inside edge of each rim: the cone of the part above rests on it
EDGE = 0.4                # first-layer chamfer
SIEVE_H = 24.2            # height of a sieve
BASE_H = 20.0             # height of the base
BASE_FLOOR = 1.6          # solid floor of the base and the lid
LID_D = 69.0              # the lid stands out past the body: an edge to lift it by
HOLES = {"sieve_6": 6.0, "sieve_3": 3.0, "sieve_1": 1.0}     # width of the square holes
BARS = {6.0: (1.7, 2.0), 3.0: (1.6, 1.6), 1.0: (1.2, 1.4)}   # hole: (width of a bar, height of each of the two crossed layers); the fewer the bars, the thicker; 1.7 = four printed lines
FINGER = 12.0             # width of a fingertip pressing on a sieve floor
STRESS_OK = 30.0          # MPa along the lines, about half of what printed PLA takes (assumed)
MARK_H = 10.0             # the raised number on the side
MARK_OUT = 0.6            # how far it stands out
PLA = 1.24                # g/cm3

_spec = importlib.util.spec_from_file_location("ch_plus_2_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

RO = BODY_D / 2
RI = RO - WALL                            # inside of the body
FO = RI - NEST_CLEAR / 2                  # outside of the foot
FI = FO - WALL                            # inside of the foot = edge of the sieve floor
FLOOR_T = {n: 2 * BARS[h][1] for n, h in HOLES.items()}


def turn(pts):
    return revolve(make_face(Polyline(*[(r, 0, z) for r, z in pts], close=True)), Axis.Z)


def cone_z(r):
    """height at which the outside of a sieve reaches radius r"""
    return NEST_DEEP + (r - FO) / (RO - FO) * CONE_H


# how far a sieve's bottom sits below the rim of the part under it: the cone meets the lower or the upper edge of the rim chamfer
DROP = min(cone_z(RI) + RIM_CHAMFER, cone_z(RI + RIM_CHAMFER))
PITCH = SIEVE_H - DROP                    # from one sieve to the next in the tower


def strips(hole):
    """middles of the open strips between the bars, whole strips only; centred on a strip or on a bar, whichever opens more"""
    p, lim, best = hole + BARS[hole][0], FI - hole / 2, []
    for off in (0.0, p / 2):
        n = int((lim + p) / p) + 1
        c = [k * p + off for k in range(-n - 1, n + 1) if abs(k * p + off) <= lim]
        best = c if len(c) > len(best) else best
    return best


def layer(hole, turned):
    t = BARS[hole][1]
    d = extrude(Circle(FI + WALL / 2), t)
    gaps = [Pos(0, c, 0) * extrude(Rectangle(2 * RO, hole), t) for c in strips(hole)]
    cut = gaps[0] + gaps[1:]
    if turned:
        cut = Rot(0, 0, 90) * cut
    return d - (cut & extrude(Circle(FI), t))


def shell():
    """side wall of a sieve: foot, cone, body"""
    zc = NEST_DEEP + CONE_H
    return turn([(FI, 0), (FO - EDGE, 0), (FO, EDGE), (FO, NEST_DEEP), (RO, zc), (RO, SIEVE_H), (RI + RIM_CHAMFER, SIEVE_H),
                 (RI, SIEVE_H - RIM_CHAMFER), (RI, zc + CONE_IN_LIFT), (FI, NEST_DEEP + CONE_IN_LIFT)])


def mark(text, z):
    """raised number on the front (-y), upright when the part stands as it is stacked"""
    t = extrude(Plane.XZ * stroke_text(text, height=MARK_H, bold=True), RO + MARK_OUT)
    keep = extrude(Circle(RO + MARK_OUT + 1), SIEVE_H) - extrude(Circle(RO - WALL / 2), SIEVE_H)
    return (Pos(0, 0, z) * t) & keep


MARK_Z = (NEST_DEEP + CONE_H + SIEVE_H) / 2


def sieve(hole):
    s = shell() + layer(hole, False) + Pos(0, 0, BARS[hole][1]) * layer(hole, True)
    return s + mark(str(int(hole)), MARK_Z)


def base():
    return turn([(0, 0), (RO - EDGE, 0), (RO, EDGE), (RO, BASE_H), (RI + RIM_CHAMFER, BASE_H), (RI, BASE_H - RIM_CHAMFER),
                 (RI, BASE_FLOOR), (0, BASE_FLOOR)])


def lid():
    """printed upside down: the smooth top of the lid lies on the bed"""
    r, h = LID_D / 2, BASE_FLOOR + NEST_DEEP
    return turn([(0, 0), (r - EDGE, 0), (r, EDGE), (r, BASE_FLOOR), (FO, BASE_FLOOR), (FO, h - EDGE), (FO - EDGE, h), (FI, h),
                 (FI, BASE_FLOOR), (0, BASE_FLOOR)])


def tower(order):
    """heights of the parts, standing on the table; order: sieves from the bottom up"""
    z, top, pose = 0.0, BASE_H, {"base": 0.0}
    for n in order:
        z = top - DROP
        pose[n] = z
        top = z + SIEVE_H
    pose["lid"] = top                     # the lid is turned over: its flange rests on the top rim
    return pose


def posed(P, order, lift=0.02):
    pose = tower(order)
    k, out = 0, {}
    for n in ["base"] + list(order):
        out[n] = Pos(0, 0, pose[n] + k * lift) * P[n]
        k += 1
    out["lid"] = Pos(0, 0, pose["lid"] + BASE_FLOOR + k * lift) * Rot(180, 0, 0) * P["lid"]
    return out


def _vol(s):
    if s is None:
        return 0.0
    return s.volume if hasattr(s, "volume") else sum(x.volume for x in s)


ORDER_A = ("sieve_6", "sieve_3", "sieve_1")      # tower A, from the bottom up: 1 on top
ORDER_B = ("sieve_1", "sieve_3", "sieve_6")      # tower B: 6 on top


def assembly_checks(P):
    out, tol = {}, INTER_MACHINE_VARIATION_MM
    # 1. fit of every foot and of the lid ring, nominal and worst both ways (each of the two diameters 0.15 mm off)
    fit = {"nominal": NEST_CLEAR, "tight": NEST_CLEAR - 2 * tol, "loose": NEST_CLEAR + 2 * tol}
    assert fit["tight"] >= 0.15, fit
    out["nest_clearance_mm"] = {k: round(v, 2) for k, v in fit.items()}
    # the cone still lands on the rim, never past it, when loose
    assert RO - RI > fit["loose"] / 2 + RIM_CHAMFER
    # 2. both towers: nothing overlaps; every foot really rests (1 mm lower it cuts into the part below)
    for tag, order in (("tower_A", ORDER_A), ("tower_B", ORDER_B)):
        q = posed(P, order)
        seq = ["base"] + list(order) + ["lid"]
        for a, b in zip(seq, seq[1:]):
            assert _vol(q[a] & q[b]) < 1.0, (tag, a, b, _vol(q[a] & q[b]))
            assert _vol(q[a] & (Pos(0, 0, -1.0) * q[b])) > 1.0, (tag, a, b)
            # a sideways push cannot part them: 1 mm to the side cuts in as well
            assert _vol(q[a] & (Pos(1.0, 0, 0) * q[b])) > 1.0, (tag, a, b)
    out["tower_height_mm"] = round(tower(ORDER_A)["lid"] + BASE_FLOOR, 1)
    out["foot_in_part_below_mm"] = round(DROP, 2)
    # 3. holes: open right through on the exported solid, and counted
    sv = {}
    for n, h in HOLES.items():
        c, (bw, bt) = strips(h), BARS[h]
        holes = [(x, y) for x in c for y in c if math.hypot(abs(x) + h / 2, abs(y) + h / 2) <= FI]
        for x, y in holes[::max(1, len(holes) // 40)]:
            for z in (bt / 2, 1.5 * bt):
                assert not P[n].is_inside((x, y, z)), (n, x, y, z)
            assert P[n].is_inside((x + (h + bw) / 2, y, 1.5 * bt)) or abs(x) + h > FI, (n, x, y)
        sv[n] = {"hole_mm": h, "whole_holes": len(holes), "bar_mm": bw, "open_share": round(h * h / (h + bw) ** 2, 3),
                 # a fingertip rests on this many bars, half of them in each layer; each bar is taken as a beam on its two ends
                 "finger_push_N": round(2 * FINGER / (h + bw) * 4 * STRESS_OK * bw * bt ** 2 / 6 / (2 * FI), 1)}
        assert sv[n]["finger_push_N"] >= 5, sv
    out["sieves"] = sv
    # 4. room between two sieve floors, and in the base under the lowest one
    out["room_between_floors_mm"] = round(PITCH - max(FLOOR_T.values()), 1)
    out["room_under_top_lid_mm"] = round(SIEVE_H - max(FLOOR_T.values()) - NEST_DEEP, 1)
    out["room_in_base_mm"] = round(BASE_H - DROP - BASE_FLOOR, 1)
    out["floor_area_cm2"] = round(math.pi * FI ** 2 / 100, 1)
    out["base_area_cm2"] = round(math.pi * RI ** 2 / 100, 1)
    heap = sum(MODEL.biggest_mix_ml().values()) / out["floor_area_cm2"] * 10   # all four things on one sieve, widest beans, biggest caps
    out["deepest_mix_mm"] = round(heap, 1)
    assert heap < min(out["room_between_floors_mm"], out["room_under_top_lid_mm"]) - 1, heap
    assert MODEL.BEAN_THICK_MAX < min(out["room_between_floors_mm"], out["room_under_top_lid_mm"])
    out["water_in_base_mm"] = round(MODEL.WATER_ML / out["base_area_cm2"] * 10, 1)
    assert out["water_in_base_mm"] < out["room_in_base_mm"] - 3
    # 5. weight, and the push at the lid that tips the tower (it slides first on a tray unless friction is above tip_ratio)
    g = {n: round(p.volume * PLA / 1000, 1) for n, p in P.items()}
    total = sum(g.values()) + MODEL.mix_grams()
    out["solid_g"], out["tower_with_mix_g"] = g, round(total)
    arm = RO - EDGE
    out["push_at_lid_tips_N"] = round(total * 9.81e-3 * arm / out["tower_height_mm"], 2)
    out["tip_ratio_at_lid"] = round(arm / out["tower_height_mm"], 2)
    # 6. every part 30 mm or more across
    out["smallest_width_mm"] = round(min(p.bounding_box().size.X for p in P.values()), 1)
    assert out["smallest_width_mm"] >= 30
    out["cone_deg_from_vertical"] = round(math.degrees(math.atan((RO - FO) / CONE_H)), 1)
    assert out["cone_deg_from_vertical"] < 45
    return out


def main():
    import trimesh
    P = {"base": base(), **{n: sieve(h) for n, h in HOLES.items()}, "lid": lid()}
    for n, p in P.items():
        assert len(p.solids()) == 1, (n, len(p.solids()))
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    want = {"hole_6": HOLES["sieve_6"], "hole_3": HOLES["sieve_3"], "hole_1": HOLES["sieve_1"], "bar_6": BARS[6.0][0], "bar_3": BARS[3.0][0], "bar_1": BARS[1.0][0],
            "floor_cm2": chk["floor_area_cm2"], "base_cm2": chk["base_area_cm2"]}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in want.items() if abs(MODEL.INPUTS[k]["value"] / x - 1) > 0.005}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"
    out = os.path.join(HERE, "out")
    bbox = {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]

    orc = MODEL.oracle()
    orc.update({"tower_height_mm": chk["tower_height_mm"], "outside_width_mm": BODY_D, "lid_width_mm": LID_D,
                "hole_widths_mm": [6, 3, 1], "room_between_floors_mm": chk["room_between_floors_mm"],
                "whole_holes": {k: v["whole_holes"] for k, v in chk["sieves"].items()},
                "water_in_base_mm": chk["water_in_base_mm"], "smallest_part_width_mm": chk["smallest_width_mm"]})
    print(json.dumps(orc, ensure_ascii=False))
    assert orc["homes_tower_B_sorted_pct"] >= 95 and orc["homes_tower_A_not_sorted_pct"] >= 95

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("base", "rim_front", (0, -RO, BASE_H), "top edge, front")
    f("base", "floor", (0, 0, BASE_FLOOR), "inside floor, middle: here lies what falls through")
    f("base", "side_front", (0, -RO, BASE_H / 2), "outside, front: one hand holds here")
    for n, h in HOLES.items():
        c = strips(h)
        a = min(c, key=abs)
        f(n, "number", (0, -RO - MARK_OUT, MARK_Z), f"raised number {int(h)}, front")
        f(n, "hole", (a, a, FLOOR_T[n]), "a hole near the middle, top side")
        f(n, "floor", (0, 0, FLOOR_T[n]), "sieve floor, top side: here lies what does not fall through")
        f(n, "rim_front", (0, -RO, SIEVE_H), "top edge, front")
        f(n, "foot", (0, -FO, NEST_DEEP / 2), "the foot that drops into the part below")
        f(n, "side_right", (RO, 0, MARK_Z), "outside, right: a hand holds here")
    f("lid", "top", (0, 0, 0), "smooth side: on the bed when printed, up in the tower")
    f("lid", "dish", (0, 0, BASE_FLOOR), "9-12: lid upside down, the drops of salt water go here")
    f("lid", "edge", (0, -LID_D / 2, BASE_FLOOR / 2), "edge to lift the lid by")
    for tag, order in (("tower_A", ORDER_A), ("tower_B", ORDER_B)):
        for n, z in tower(order).items():
            f(n, f"height_in_{tag}", (0, 0, z), "height of the part's own z = 0 above the table" if n != "lid" else
              "height of the rim the lid's flange rests on; the lid is turned over")

    def pj(i, name, role, face, marks, wall=WALL):
        return {"id": i, "name": name, "qty": 1, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role, "load_path": False,
                "small": False, "marks": marks, "print_face": face}
    sf = "sieve floor on the bed, open side up"
    pp = [pj("base", "base", "stands under the tower and catches what falls through every sieve", "floor on the bed, open side up", [])]
    pp += [pj(n, n.replace("_", " "), f"sieve with square holes {int(h)} mm wide", sf, [f"raised number {int(h)} on the side"])
           for n, h in HOLES.items()]
    pp.append(pj("lid", "lid", "closes the tower; upside down, a dish for salt water (9-12)", "smooth top on the bed, ring up", []))
    rows = {p["id"]: [p["name"], "1", p["print_face"]] for p in pp}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
