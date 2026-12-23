#!/usr/bin/env python3
"""FL+3 Beetle Boats: parametric parts (build123d).

Two open boats with the same rim height, the same length of wall and about the same amount of plastic; only the outline differs
(round, pointed). Twelve solid Ø32 beetles are the cargo: flat discs, so they stack; wing line, head line and spots are cut in.
No part meets another part except beetle in boat (free fit). Nothing is hollow, sealed or smaller than 32 mm.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-196): no outside geometry.
Run:  .venv/bin/python experiments/FL+3/cad/fl_plus_3.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Circle, Cylinder, Kind, Polygon, Pos, Rectangle, chamfer, extrude, fillet, offset

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
RIM_H = 12.0              # outside height of both boats: at 11 the difference falls to 2 beetles in the worst case
WALL = 1.25               # wall: 3 wall loops of a 0.4 mm nozzle, solid (holds water)
ROUND_D = 72.6            # round boat, outside: three beetles lie side by side
ROUND_FLOOR = 1.2         # floor, 6 solid layers
POINT_FLOOR = 1.8         # floor, 9 solid layers: the pointed boat then holds the same plastic as the round one
POINT_W = 37.0            # pointed boat, outside width of its straight middle
POINT_TIP = 36.0          # length of each pointed end before rounding
TIP_R = 3.0               # the two tips are rounded (no sharp corner)
SIDE_R = 6.0              # the corners where a pointed end starts
RIM_CHAMFER = 0.3         # rim edges, soft to the finger
BED_CHAMFER = 0.4         # first-layer chamfer, outer bottom edge
BEETLE_D = 32.0           # wider than the 31.7 mm small-parts cylinder
SMALL_PARTS_D = 31.7      # the small-parts test cylinder (as in the prepared spec)
BEETLE_T = 4.0
BEETLE_EDGE = 0.6         # beetle edge chamfer, top and bottom
MARK_DEPTH = 0.8          # wing line, head line and spots (rule: >= 0.6)
MARK_W = 1.4              # width of the cut lines
SPOT_D = 4.0
SPOTS = [(-7.5, 1.0), (7.5, 1.0), (-6.5, -7.5), (6.5, -7.5)]
HEAD_Y = 8.0              # the head line; the wing line runs from it to the tail
BEETLES = 12
FIT_BEETLE_MIN = 0.35     # beetles side by side in a boat: free class, diametral
SEAT_GAP = 0.2            # posed gap between two beetles

_spec = importlib.util.spec_from_file_location("fl_plus_3_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)
FLOOR = {"round": ROUND_FLOOR, "pointed": POINT_FLOOR}


def _pointed_outline(half):
    w = POINT_W / 2
    sk = Polygon((-half, -w), (half, -w), (half + POINT_TIP, 0), (half, w), (-half, w), (-half - POINT_TIP, 0), align=None)
    vs = sk.vertices().sort_by(Axis.X)
    sk = fillet([vs[0], vs[-1]], TIP_R)
    return fillet([v for v in sk.vertices() if abs(abs(v.Y) - w) < 1e-6], SIDE_R)


def _length(sk):
    return sum(e.length for e in sk.edges())


def _solve_half():
    """half length of the straight middle that gives the pointed boat the same length of wall as the round boat"""
    lo, hi = 10.0, 40.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _length(_pointed_outline(mid)) < math.pi * ROUND_D else (lo, mid)
    return (lo + hi) / 2


HALF = _solve_half()
POINT_L = _pointed_outline(HALF).bounding_box().size.X


def outline(kind):
    return Circle(ROUND_D / 2) if kind == "round" else _pointed_outline(HALF)


def inside(kind):
    return Circle(ROUND_D / 2 - WALL) if kind == "round" else offset(_pointed_outline(HALF), -WALL, kind=Kind.INTERSECTION)


def boat(kind):
    b = extrude(outline(kind), RIM_H)
    b = chamfer(b.faces().sort_by(Axis.Z)[0].edges(), BED_CHAMFER)
    b -= Pos(0, 0, FLOOR[kind]) * extrude(inside(kind), RIM_H)
    return chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), RIM_CHAMFER)


def beetle():
    c = Cylinder(BEETLE_D / 2, BEETLE_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    zs = c.edges().group_by(Axis.Z)
    c = chamfer(list(zs[0]) + list(zs[-1]), BEETLE_EDGE)
    tail = -BEETLE_D / 2 - 1
    cut = Pos(0, (HEAD_Y + tail) / 2) * Rectangle(MARK_W, HEAD_Y - tail)
    cut += Pos(0, HEAD_Y) * Rectangle(BEETLE_D + 2, MARK_W)
    for x, y in SPOTS:
        cut += Pos(x, y) * Circle(SPOT_D / 2)
    return c - Pos(0, 0, BEETLE_T - MARK_DEPTH) * extrude(cut, MARK_DEPTH + 1)


def seats(kind):
    """beetle centres of one layer"""
    if kind == "round":
        r = (BEETLE_D + SEAT_GAP) / math.sqrt(3)
        return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (90, 210, 330)]
    x = (BEETLE_D + SEAT_GAP) / 2
    return [(-x, 0.0), (x, 0.0)]


def _second_moment(kind, axis=0):
    """integral of x^2 (axis 0) or y^2 (axis 1) over the outline"""
    from shapely.geometry import Polygon as SP
    pts = []
    w = outline(kind).faces()[0].outer_wire()
    n = 1440
    for i in range(n):
        q = w.position_at(i / n)
        pts.append((q.X, q.Y))
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        a, b = (x0, x1) if axis == 0 else (y0, y1)
        s += (a * a + a * b + b * b) * (x0 * y1 - x1 * y0) / 12
    assert abs(SP(pts).area / outline(kind).area - 1) < 1e-3
    return abs(s)


def _vol(shape):
    if shape is None:
        return 0.0
    return shape.volume if hasattr(shape, "volume") else sum(s.volume for s in shape)


def assembly_checks(P):
    out = {"wall_length_mm": {k: round(_length(outline(k)), 1) for k in FLOOR},
           "boat_volume_mm3": {k: round(P[k + "_boat"].volume) for k in FLOOR}}
    wl, v = out["wall_length_mm"], out["boat_volume_mm3"]
    assert abs(wl["round"] - wl["pointed"]) < 0.2, wl
    assert abs(v["round"] / v["pointed"] - 1) < 0.03, v                    # same plastic within 3 % (under 0.3 g; a kitchen scale shows about the same)
    # beetles side by side: how much bigger could each beetle be? nominal, then beetle +0.15 and boat -0.15
    tol = INTER_MACHINE_VARIATION_MM
    r_in = ROUND_D / 2 - WALL
    out["round_clearance_mm"] = round(2 * r_in / (1 + 2 / math.sqrt(3)) - BEETLE_D, 2)
    out["round_clearance_worst_mm"] = round((2 * r_in - tol) / (1 + 2 / math.sqrt(3)) - (BEETLE_D + tol), 2)
    ins = inside("pointed").faces()[0]
    edges = ins.outer_wire()

    def pointed_room(grow):                                                 # wall distance from a beetle's centre, minus its radius
        d = BEETLE_D + grow
        return min((edges.distance_to(Pos(s * d / 2, 0) * Circle(0.001).faces()[0]) + 0.001 - d / 2) for s in (-1, 1))
    g = 0.0
    while pointed_room(g + 0.01) > 0:
        g += 0.01
    out["pointed_clearance_mm"] = round(g, 2)
    out["pointed_clearance_worst_mm"] = round(g - 2 * tol, 2)
    for k in FLOOR:
        assert out[k + "_clearance_mm"] >= FIT_BEETLE_MIN and out[k + "_clearance_worst_mm"] > 0, out
    # posed: a full layer meets neither the walls nor the next beetle
    for k in FLOOR:
        posed = [Pos(x, y, FLOOR[k]) * P["beetle"] for x, y in seats(k)]
        for i, b in enumerate(posed):
            assert _vol(b & P[k + "_boat"]) < 1, (k, i)
            assert all(_vol(b & c) < 1 for c in posed[:i]), (k, i)
        assert P[k + "_boat"].is_inside((0, 0, FLOOR[k] / 2)) and not P[k + "_boat"].is_inside((0, 0, FLOOR[k] + 0.2))
    for x, y in SPOTS + [(0, -4), (10, HEAD_Y)]:
        assert not P["beetle"].is_inside((x, y, BEETLE_T - MARK_DEPTH / 2)) and P["beetle"].is_inside((x, y, 1.0))
    assert BEETLE_D > SMALL_PARTS_D
    return out


def main():
    import trimesh
    P = {"round_boat": boat("round"), "pointed_boat": boat("pointed"), "beetle": beetle()}
    chk = assembly_checks(P)
    out = os.path.join(HERE, "out")
    bbox = {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"area_round": outline("round").area, "area_pointed": outline("pointed").area,
           "ix_round": _second_moment("round"), "ix_pointed": _second_moment("pointed"),
           "iy_round": _second_moment("round", 1), "iy_pointed": _second_moment("pointed", 1),
           "side_round": ROUND_D / 2, "side_pointed": POINT_W / 2,
           "edge_round": ROUND_D / 2, "edge_pointed": POINT_L / 2,
           "off_round": math.hypot(*seats("round")[0]), "off_pointed": seats("pointed")[1][0],
           "vol_round": P["round_boat"].volume, "vol_pointed": P["pointed_boat"].volume, "vol_beetle": P["beetle"].volume,
           "rim": RIM_H, "beetle_t": BEETLE_T}
    print("CAD values:", {k: round(v, 1) for k, v in cad.items()}, "L", round(POINT_L, 2))
    print(chk)
    bad = {k: (MODEL.INPUTS[k]["value"], round(v, 1)) for k, v in cad.items() if abs(MODEL.INPUTS[k]["value"] / v - 1) > 0.01}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    p0 = {k: v["value"] for k, v in {**MODEL.INPUTS, **MODEL.ASSUMPTIONS}.items()}
    rng = {k: v["range"] for k, v in MODEL.ASSUMPTIONS.items()}
    corners = [dict(p0, density=a, bulge=b, slip=c) for a in rng["density"] for b in rng["bulge"] for c in rng["slip"]]
    rho = p0["density"] / 1000
    mb = P["beetle"].volume * rho
    orc = {}
    for k in ("pointed", "round"):
        cs = [MODEL.carried(q, k) for q in corners]
        water = inside(k).area * (RIM_H - FLOOR[k]) / 1000
        orc["carried_" + k] = MODEL.carried(p0, k)
        orc["carried_" + k + "_range"] = [min(cs), max(cs)]
        orc["water_inside_g_" + k] = round(water, 1)
        orc["beetles_as_heavy_as_that_water_" + k] = round(water / mb, 1)
        orc["pushed_aside_at_rim_g_" + k] = round(outline(k).area * RIM_H / 1000, 1)
        orc["boat_g_" + k] = round(P[k + "_boat"].volume * rho, 1)
        orc["sinks_per_beetle_mm_" + k] = round(mb * 1000 / outline(k).area, 2)
        orc["empty_draft_mm_" + k] = round(MODEL.freeboard(p0, k, 0)[0], 1)
        orc["freeboard_mm_" + k] = {n: round(MODEL.freeboard(p0, k, n)[2], 1) for n in range(1, BEETLES + 1)}
    orc["min_difference"] = min(MODEL.carried(q, "round") - MODEL.carried(q, "pointed") for q in corners)
    orc.update(beetle_g=round(mb, 1), beetles_all_g=round(BEETLES * mb, 1), beetles=BEETLES, rim_mm=RIM_H,
               wall_length_mm=chk["wall_length_mm"]["round"], pointed_length_mm=round(POINT_L, 1))
    print(json.dumps(orc))
    assert orc["min_difference"] >= 3, "the round boat must win by 3 beetles or more in every corner of the ranges"
    assert orc["carried_round_range"][1] <= BEETLES, "more beetles needed"

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    for k in FLOOR:
        side = -(ROUND_D if k == "round" else POINT_W) / 2
        f(k + "_boat", "rim_front", (0, side, RIM_H), "top edge, front: water comes over the rim")
        f(k + "_boat", "floor", (0, 0, FLOOR[k]), "inside floor")
        for i, (x, y) in enumerate(seats(k), 1):
            f(k + "_boat", f"seat_{i}", (x, y, FLOOR[k]), "a beetle of the first layer lies here (centre of its underside)")
        for n in (0, 2, 4, 6):
            f(k + "_boat", f"waterline_{n}", (0, side, MODEL.freeboard(p0, k, n)[0]), f"outside water level with {n} beetles aboard (model)")
    f("pointed_boat", "tip_left", (-POINT_L / 2, 0, RIM_H), "pointed end")
    f("pointed_boat", "tip_right", (POINT_L / 2, 0, RIM_H), "pointed end")
    f("beetle", "top", (0, 0, BEETLE_T), "top face, cut marks up")
    f("beetle", "head", (0, 12, BEETLE_T), "head")
    f("beetle", "wing_line", (0, -4, BEETLE_T - MARK_DEPTH), "cut line")
    f("beetle", "spot", (*SPOTS[1], BEETLE_T - MARK_DEPTH), "cut spot")

    def pj(i, name, qty, wall, role, marks, face):
        return {"id": i, "name": name, "qty": qty, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role, "load_path": False,
                "small": False, "marks": marks, "print_face": face}
    pp = [pj("round_boat", "round boat", 1, ROUND_FLOOR, "boat", [], "flat floor on the bed, open side up"),
          pj("pointed_boat", "pointed boat", 1, WALL, "boat", [], "flat floor on the bed, open side up"),
          pj("beetle", "beetle", BEETLES, BEETLE_T - MARK_DEPTH, "cargo", ["wing line, head line and 4 spots, cut 0.8 mm deep"],
             "plain face on the bed, marks up")]
    rows = {"round_boat": ["round boat", "1", "flat, open side up; 3 wall loops, 100 % infill"],
            "pointed_boat": ["pointed boat", "1", "flat, open side up; 3 wall loops, 100 % infill"],
            "beetle": ["beetle", str(BEETLES), "flat, marks up; 100 % infill"]}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
