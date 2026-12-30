#!/usr/bin/env python3
"""PL+5 Count the Wind: rotor and handle, parametric parts (build123d).

Rotor: one piece. Four hollow, pointed cups on a flat cross; every cup's open mouth stands upright and faces the same way round.
The mouth is a square standing on its corner, so the roof of every cup is a gable and prints without support. In the middle
stands a hub with a wide, blind, conical hole. Handle: one piece. A foot, a grip, a hand guard (a disc on a cone), a neck and a
blunt, round tip. The rotor hangs on the tip by its own weight, with its centre of mass below the tip, so it stays level when the
handle leans a little. Nothing is pressed, clipped, glued or cut.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-359): no outside geometry. The cup
anemometer is a public 19th-century instrument.
Run:  .venv/bin/python experiments/PL+5/cad/pl_plus_5.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Plane, Polygon, Pos, Rectangle, Rot, loft, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
PLA = 1.24                # g/cm3
EDGE = 0.4                # first-layer chamfer
UP = (Align.CENTER, Align.CENTER, Align.MIN)
# rotor
CUPS = 4
MOUTH_HALF = 28.0         # middle of the mouth to a corner, inside
CUP_R = 54.0              # rotor axis to the middle of a mouth
CUP_DEPTH = 40.0          # mouth to the point where the inner slopes would meet
CUP_INNER_END = 36.0      # the hollow ends here, in a small square
CUP_BACK = 1.5            # plastic behind it: the cup ends in a blunt square, 5.4 mm wide
CUP_RISE = 12.0           # the point lies this much higher than the middle of the mouth: the lower ridge then rises at 45 degrees
WALL_CORNER = 2.1         # the outer square stands this far outside the inner one, corner to corner; straight through the wall that is
                          # WALLS below: at least 1.2 mm everywhere (asserted)
WALL_LEVEL = 1.2          # wall at the cut corners
CORNER_CUT = 2.0          # the outer and the upper corner of every mouth are cut off, so no sharp corner leads when the rotor turns
MOUTH_Z = 29.2            # height of the middle of the mouth above the bed: 1.2 mm of plastic under the lowest corner, cut flat by the bed
BAR_T, BAR_H = 2.4, 8.0   # the cross under the cups
BAR_END = 63.0            # its half length
HUB_R0, HUB_R1 = 14.2, 8.0        # hub outside, at the bed and at its top
SEAT_Z = 41.0             # height of the seat (the flat end of the hole) above the bed: the pivot
SEAT_R = 2.0              # the flat seat; a 4 mm bridge
SEAT_CONE = 4.0           # height of the 45-degree roof under the seat
HOLE_R0 = 12.4            # the hole at the bed
HUB_TOP = 2.4             # plastic above the seat
# handle
FOOT_R, FOOT_H = 22.0, 3.0
GRIP_R = 9.0
GUARD_Z = 84.0            # the guard's cone starts here
GUARD_R, GUARD_T = 25.0, 2.0
GUARD_CONE = 18.0         # 16 mm out over 18 mm up: 42 degrees from upright
RUN_GAP = 16.0            # lowest edge of the rotor above the hand guard
NECK_R0, NECK_R1 = 4.5, 4.0       # neck at the guard, and at its blunt end
# the blunt end: a 45-degree shoulder from NECK_R1 to NIB_R1 ...
NIB_R1, NIB_H = 1.6, 1.6  # ... with a small nib on it. Only the nib touches the rotor; the shoulder behind it is 8 mm across
TIP_R = 1.0               # round end of the nib
TIP_CONE = NIB_H + (NECK_R1 - NIB_R1)     # end of the straight neck to the tip
GUARD_TOP = GUARD_Z + GUARD_CONE + GUARD_T
TIP_Z = GUARD_TOP + RUN_GAP + SEAT_Z
WALL_MIN_THROUGH = 1.2

_spec = importlib.util.spec_from_file_location("pl_plus_5_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def pyramid(y0, y1, grow):
    """part of the cup's pyramid between two planes y0 and y1: a square on its corner that shrinks to a point at CUP_DEPTH and rises
    by CUP_RISE on the way; grow: corner growth (0 inside, WALL_CORNER outside)"""
    def sq(y):
        h = MOUTH_HALF * (1 - y / CUP_DEPTH) + grow
        return Plane(origin=(0, y, CUP_RISE * y / CUP_DEPTH), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * Rot(0, 0, 45) * Rectangle(h * math.sqrt(2), h * math.sqrt(2))
    return loft([sq(y0), sq(y1)])


def walls():
    """mm straight through the sloping walls of a cup: roof and lower sides; and as the printer lays them, measured level"""
    out = {}
    for n, sg in (("roof", 1), ("lower side", -1)):
        # the inner face: sg * (z - rise * y / depth) + x = MOUTH_HALF * (1 - y / depth); the outer one is WALL_CORNER further along x
        gy, gz = (MOUTH_HALF - sg * CUP_RISE) / CUP_DEPTH, float(sg)
        out[n] = {"through": round(WALL_CORNER / math.sqrt(1 + gy * gy + gz * gz), 3), "level": round(WALL_CORNER / math.sqrt(1 + gy * gy), 3)}
    return out


def cup_outer():
    lim = MOUTH_HALF - CORNER_CUT + WALL_LEVEL
    return pyramid(0, CUP_INNER_END + CUP_BACK, WALL_CORNER) & Pos(lim - 100, 0, lim - 100) * Box(200, 200, 200)


def cup_inner():
    lim = MOUTH_HALF - CORNER_CUT
    return pyramid(0, CUP_INNER_END, 0) & Pos(lim - 100, 0, lim - 100) * Box(200, 200, 200)


def rotor():
    body = None
    for i in range(CUPS):
        c = Pos(CUP_R, 0, MOUTH_Z) * cup_outer()
        b = Pos(BAR_END / 2, BAR_T / 2, 0) * Box(BAR_END, BAR_T, BAR_H, align=UP)
        s = Rot(0, 0, 360 / CUPS * i) * (c + b)
        body = s if body is None else body + s
    body += Cone(HUB_R0, HUB_R1, SEAT_Z + HUB_TOP, align=UP)
    for i in range(CUPS):
        body -= Rot(0, 0, 360 / CUPS * i) * (Pos(CUP_R, 0, MOUTH_Z) * cup_inner())
    body -= Pos(0, 0, -50) * Box(400, 400, 50, align=UP)       # the bed cuts the lowest corners flat
    r1 = SEAT_R + SEAT_CONE
    body -= Cone(HOLE_R0, r1, SEAT_Z - SEAT_CONE, align=UP)
    body -= Pos(0, 0, SEAT_Z - SEAT_CONE) * Cone(r1, SEAT_R, SEAT_CONE, align=UP)
    at = HOLE_R0 + (r1 - HOLE_R0) * EDGE / (SEAT_Z - SEAT_CONE)     # the hole's radius at the top of its first-layer chamfer
    body -= Cone(at + EDGE, at, EDGE, align=UP)
    return body


def handle():
    """one turned solid: the outline is revolved round the upright axis"""
    zc = TIP_Z - TIP_CONE
    pts = [(0, 0), (FOOT_R - EDGE, 0), (FOOT_R, EDGE), (FOOT_R, FOOT_H), (GRIP_R + 6, FOOT_H), (GRIP_R, FOOT_H + 6), (GRIP_R, GUARD_Z),
           (GUARD_R, GUARD_Z + GUARD_CONE), (GUARD_R, GUARD_TOP - 0.6), (GUARD_R - 0.6, GUARD_TOP), (NECK_R0 + 3, GUARD_TOP),
           (NECK_R0, GUARD_TOP + 3), (NECK_R1, zc), (NIB_R1, TIP_Z - NIB_H)]
    n = 8                                                      # the round end of the nib, down to 20 degrees above its equator
    a0 = math.radians(20)
    pts += [(TIP_R * math.cos(a), TIP_Z - TIP_R + TIP_R * math.sin(a)) for a in (a0 + (math.pi / 2 - a0) * k / n for k in range(n))]
    pts += [(0, pts[-1][1])]                                   # a flat 0.3 mm wide: a true pole gives a faulty mesh
    return revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z)


def _vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def lean_max(tol=0.0):
    """degrees the rotor may lean against the neck before the hole touches it; hole smaller and neck thicker by tol (diameters)"""
    lo, hi = 0.0, 40.0
    rad = lambda d: NIB_R1 + (d - NIB_H) if d < TIP_CONE else NECK_R1 + (NECK_R0 - NECK_R1) * (d - TIP_CONE) / (TIP_Z - TIP_CONE - GUARD_TOP)
    neck = [(k * 0.2, rad(k * 0.2) + tol / 2) for k in range(int(NIB_H / 0.2), int(SEAT_Z / 0.2))]      # (below the tip, radius)
    r1 = SEAT_R + SEAT_CONE

    def ok(deg):
        a = math.radians(deg)
        for d, r in neck:
            # the neck's edge point (r, -d) seen from the leaning rotor
            x, y = r * math.cos(a) + d * math.sin(a), d * math.cos(a) - r * math.sin(a)
            if y > SEAT_Z:
                continue
            hole = (SEAT_R + y if y < SEAT_CONE else r1 + (HOLE_R0 - r1) * (y - SEAT_CONE) / (SEAT_Z - SEAT_CONE)) - tol / 2
            if x > hole:
                return False
        return True
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if ok(m) else (lo, m)
    return lo


def assembly_checks(P):
    R, H = P["rotor"], P["handle"]
    out = {}
    # 1 the hole is open, blind, ends in the flat seat; the hub is closed above it
    assert not R.is_inside((0, 0, 1)) and not R.is_inside((0, 0, SEAT_Z - 0.1)) and R.is_inside((0, 0, SEAT_Z + HUB_TOP / 2))
    # 2 every cup is open in front and closed behind, all four the same way round
    for i in range(CUPS):
        t = math.radians(360 / CUPS * i)
        p = lambda x, y, z: (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t), z)
        assert not R.is_inside(p(CUP_R, 0.5, MOUTH_Z)) and not R.is_inside(p(CUP_R, CUP_INNER_END - 1, MOUTH_Z + CUP_RISE * CUP_INNER_END / CUP_DEPTH))
        assert R.is_inside(p(CUP_R, CUP_INNER_END + CUP_BACK / 2, MOUTH_Z + CUP_RISE * CUP_INNER_END / CUP_DEPTH)), i
    # 3 posed: hanging on the tip, all round and leaning; nothing touches
    lift = GUARD_TOP + RUN_GAP
    for turn in (0, 22.5, 45, 67.5):
        assert _vol((Pos(0, 0, lift + 0.02) * Rot(0, 0, turn) * R) & H) < 1.0
    out["lean_free_deg"] = {k: round(lean_max(v), 1) for k, v in (("nominal", 0.0), ("hole -0.15, neck +0.15", 0.3), ("hole +0.15, neck -0.15", -0.3))}
    lean = out["lean_free_deg"]["hole -0.15, neck +0.15"]
    assert lean >= 8, lean
    for turn in (0, 45):
        assert _vol((Pos(0, 0, TIP_Z + 0.05) * Rot(0, lean - 0.5, 0) * Rot(0, 0, turn) * Pos(0, 0, -SEAT_Z) * R) & H) < 1.0
    # 4 the rotor must be lifted this far before it comes off; tip clear at the sides of the flat seat
    out["lift_to_come_off_mm"] = SEAT_Z
    assert SEAT_R > TIP_R
    # 5 gap over the guard, the guard hides the hand
    out["rotor_above_guard_mm"], out["guard_across_mm"], out["grip_length_mm"] = RUN_GAP, 2 * GUARD_R, GUARD_Z - FOOT_H - 6
    assert GUARD_R - GRIP_R >= 15 and RUN_GAP >= 12
    # 6 steady: centre of mass below the pivot
    com = R.center()
    out["mass_below_pivot_mm"] = round(SEAT_Z - com.Z, 1)
    out["balance_off_mm"] = round(math.hypot(com.X, com.Y), 3)
    assert out["mass_below_pivot_mm"] >= 10 and out["balance_off_mm"] < 0.2
    # 7 numbers for the model, solid plastic (walls thinner than two skins print solid)
    I = R.matrix_of_inertia[2][2]
    out["rotor_g_solid"] = round(R.volume * PLA / 1000, 2)
    out["rotor_inertia_g_mm2"] = round(I * PLA / 1000)
    out["mouth_area_mm2"] = round(2 * MOUTH_HALF ** 2 - 2 * CORNER_CUT ** 2, 1)
    # 8 the push that would snap the neck, at the tip (bending across layers, 25 MPa assumed)
    out["neck_snaps_at_N"] = round(25 * math.pi * (NECK_R0 * 1.0) ** 3 / 4 / (TIP_Z - GUARD_TOP), 1)
    assert out["neck_snaps_at_N"] >= 15 * 0.3 * 9.81 * 0.3
    out["cup_walls_mm"] = walls()
    assert min(w["through"] for w in out["cup_walls_mm"].values()) >= WALL_MIN_THROUGH - 1e-9, out["cup_walls_mm"]
    assert min(WALL_LEVEL, CUP_BACK, MOUTH_Z - MOUTH_HALF) >= WALL_MIN_THROUGH - 1e-9
    # 9 sizes
    for n, p in P.items():
        s = p.bounding_box().size
        out[n + "_size_mm"] = [round(v, 1) for v in (s.X, s.Y, s.Z)]
        assert max(s.X, s.Y, s.Z) <= 170 and min(s.X, s.Y, s.Z) >= 30
    out["handle_height_mm"] = round(TIP_Z, 1)
    out["tip_radius_mm"] = TIP_R
    # energy and rim speed at the fastest count a child can follow
    w = 2 * math.pi * 3
    out["at_3_turns_a_second"] = {"rim_speed_m_s": round(w * 0.083, 1), "energy_mJ": round(0.5 * out["rotor_inertia_g_mm2"] * 1e-9 * w * w * 1000, 1)}
    # slopes under the cup: lower ridge
    out["lower_ridge_from_level_deg"] = round(math.degrees(math.atan((MOUTH_HALF + CUP_RISE) / CUP_DEPTH)), 1)
    return out


def main():
    import trimesh
    P = {"rotor": rotor(), "handle": handle()}
    assert all(len(p.solids()) == 1 for p in P.values())
    chk = assembly_checks(P)
    out = os.path.join(HERE, "out")
    bbox = {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"mass_g": chk["rotor_g_solid"], "inertia": chk["rotor_inertia_g_mm2"], "area": chk["mouth_area_mm2"], "radius": CUP_R,
           "lean_free": chk["lean_free_deg"]["hole -0.15, neck +0.15"], "below": chk["mass_below_pivot_mm"], "seat": SEAT_Z, "neck": NECK_R0}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] / x - 1) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0, h = MODEL.base(), MODEL.homes()
    r = lambda t: [round(x, 1) for x in t]
    orc = {"open_low": round(h["open"][0]), "open_high": round(h["open"][2]), "open_middle": round(h["open"][1]),
           "wall_low": round(h["wall"][0]), "wall_high": round(h["wall"][2]),
           "walk_low": round(h["walk"][0]), "walk_high": round(h["walk"][2]),
           "spin_check_s": MODEL.COAST_OK, "spin_check_ok_pct": round(100 * h["spin_check_ok"], 1), "runs_on_s_9_of_10_homes": r(h["coast"]),
           "goes_first": "the pointed backs, always; counter-clockwise seen from above" if MODEL.push(p0, 3.0, 0.0) > 0 else "the open sides",
           "homes_direction_seen_pct": round(100 * h["direction_seen"]), "homes_open_beats_wall_by_3_pct": round(100 * h["open_beats_wall_by_3"]),
           "homes_no_difference_pct": round(100 * h["no_difference"], 1), "homes_walk_turns_pct": round(100 * h["walk_turns"]),
           "starts_at_m_s": round(MODEL.starts_at(p0), 1), "wait_s": p0["wait"], "count_s": p0["count"],
           "push_open_side_over_back": round(p0["c_open"] / p0["c_back"], 1),
           "push_open_side_over_back_range": [round(1.0 / 0.65, 1), round(1.4 / 0.42, 1)],
           "high_1.8m_turns": r(h["high"]), "low_0.4m_turns": r(h["low"]), "homes_high_beats_low_by_2_pct": round(100 * h["high_beats_low_by_2"]),
           "rotor_g": chk["rotor_g_solid"], "rim_speed_at_3_turns_a_second_m_s": chk["at_3_turns_a_second"]["rim_speed_m_s"],
           "energy_at_3_turns_a_second_mJ": chk["at_3_turns_a_second"]["energy_mJ"], "rotor_across_mm": bbox["rotor"][0], "handle_height_mm": chk["handle_height_mm"]}
    assert orc["goes_first"].startswith("the pointed") and orc["homes_open_beats_wall_by_3_pct"] >= 90
    print(json.dumps(chk, indent=1)); print(json.dumps(orc, indent=1))

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    for i in range(CUPS):
        t = math.radians(360 / CUPS * i)
        q = lambda x, y, z: (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t), z)
        back, rise = CUP_INNER_END + CUP_BACK, CUP_RISE * (CUP_INNER_END + CUP_BACK) / CUP_DEPTH
        f("rotor", f"mouth_{i + 1}", q(CUP_R, 0, MOUTH_Z), "middle of the open side of a cup")
        f("rotor", f"back_{i + 1}", q(CUP_R, back, MOUTH_Z + rise), "blunt end of the pointed back; the cup moves this way (answer: not before the result page)")
        f("rotor", f"roof_{i + 1}", q(CUP_R, back / 2, MOUTH_Z + rise / 2 + MOUTH_HALF * (1 - back / 2 / CUP_DEPTH) + WALL_CORNER), "roof edge of a cup: the paper strip is folded over it here")
        f("rotor", f"outer_edge_{i + 1}", q(CUP_R + MOUTH_HALF - CORNER_CUT + WALL_LEVEL, 0, MOUTH_Z), "outermost edge of the rotor, cut flat")
        f("rotor", f"bar_{i + 1}", q(20, BAR_T / 2, BAR_H), "top of the cross bar")
    f("rotor", "hole", (0, 0, 0), "open end of the hole, below")
    f("rotor", "seat", (0, 0, SEAT_Z), "flat end of the hole: sits on the nib")
    f("rotor", "hub_top", (0, 0, SEAT_Z + HUB_TOP), "top of the hub, closed")
    f("handle", "nib", (0, 0, TIP_Z), "round nib at the blunt top: pencil lead goes here, the rotor sits here")
    f("handle", "neck", (0, -NECK_R0, GUARD_TOP + 25), "neck, front")
    f("handle", "guard_top", (0, 0, GUARD_TOP), "top of the hand guard")
    f("handle", "guard_edge", (0, -GUARD_R, GUARD_TOP - GUARD_T / 2), "edge of the hand guard, front")
    f("handle", "grip", (0, -GRIP_R, (FOOT_H + 6 + GUARD_Z) / 2), "middle of the grip, front: the hand holds here, under the guard")
    f("handle", "foot", (0, 0, 0), "underside of the foot")
    f("handle", "rotor_bottom", (0, 0, GUARD_TOP + RUN_GAP), "place of the rotor's own z = 0 when it hangs on the nib")

    def pj(i, wall, role, load, face):
        return {"id": i, "name": i, "qty": 1, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role, "load_path": load, "small": False, "marks": [], "print_face": face}
    pp = [pj("rotor", WALL_MIN_THROUGH, "turns in the wind: four cups on a cross, with a hub", False, "the cross on the bed, cups standing, closed hub top up: as in use"),
          pj("handle", 2 * NIB_R1, "is held in one hand; the rotor hangs on its blunt tip", True, "foot on the bed, tip up: as in use")]
    rows = {p["id"]: [p["name"], "1", p["print_face"]] for p in pp}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
