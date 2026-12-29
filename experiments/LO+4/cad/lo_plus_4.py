#!/usr/bin/env python3
"""LO+4 The Five-and-One Bead Counter: parametric parts (build123d).

One frame (three rods, a middle bar, two end bars, all in one piece) and 15 wide beads: 12 marked 1, three marked 5.
No skewer, no glue, no snap, no small part. A bead is a block with a groove underneath that is narrower at its mouth than the rod,
so it cannot be lifted off. Each stretch of rod has one narrow place, one bead long: only there a bead goes on, straight down.
A bead that rests at either end of its travel is held by the wide rod.
Beads and frame lie on the table in use: a bead stays where it is put.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-396): no outside geometry, no outside number.
Run:  .venv/bin/python experiments/LO+4/cad/lo_plus_4.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import os
import sys

from build123d import Align, Axis, Box, Plane, Polygon, Pos, Rectangle, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part, stroke_text  # noqa: E402

# ---------------- parameters (mm) ----------------
INTER_MACHINE_VARIATION_MM = 0.15
SMALL_PART = 30.0         # project rule: everything a child handles is at least this long

ONES, FIVES, RODS = 4, 1, 3
PITCH = 35.0              # rod to rod
BEAD_W = 32.0             # bead across the rod: over 30 mm, so no bead is a small part
BEAD_L = 12.0             # bead along the rod
TRAVEL = 14.0             # free way of each group of beads
STACK_CLEAR = 0.6         # extra way for four beads that each came out 0.15 mm long (free fit)

ROD_W = 8.0               # widest part of the rod
ROD_FOOT = 4.0            # its width on the bed
ROD_RISE = (ROD_W - ROD_FOOT) / 2       # the sides lean out at 45 degrees
ROD_SIDE_TOP = 3.6        # height where the sides end
ROD_TOP = 5.0             # height of the rod
SIDE_CLEAR = 0.5          # free fit: each side of the rod to the bead's groove, measured level
TOP_CLEAR = 0.6           # free fit: rod top to the roof of the groove (three layers: a sagging bridge does not touch)
ROOF_RUN = 0.95           # the groove's upper slopes: mm inwards per mm of height, a little steeper than 45 degrees
ROOF = 2.2                # plastic above the groove, under the bead's top
BEAD_H = ROD_TOP + TOP_CLEAR + ROOF
WINDOW_CLEAR = 1.0        # free fit: narrow place longer than a bead by this
WINDOW = BEAD_L + WINDOW_CLEAR
LEAD = 1.0                # the wide rod starts with a slant this long on each side

BAR_L = 7.0               # middle bar, along the rods
END_L = 6.0               # end bars, along the rods
END_H = 5.0
CORNER = 2.0
EDGE = 0.4                # first-layer chamfer
BEAD_BEVEL = 2.0          # top edges towards the next bead: two beads make a groove for a fingertip
BEAD_CORNER = 1.5
MARK_DEPTH = 0.6
MARK_BEAD = 5.5           # height of the 1 and 5 on the beads
MARK_BAR = 5.4            # height of 100, 10, 1 on the middle bar
MARK_STROKE = 1.0

UP_LEN = FIVES * BEAD_L + TRAVEL + STACK_CLEAR
LOW_LEN = ONES * BEAD_L + TRAVEL + STACK_CLEAR
FRAME_W = (RODS - 1) * PITCH + BEAD_W + 2.0
PLACES = ["100", "10", "1"]             # left to right
Y_BAR = (0.0, BAR_L)                    # the middle bar lies from y = 0 to BAR_L; lower beads below it, 5-beads above
CUT = 1.0                               # tools reach this far past a face
PLA = 1.24                              # g/cm3
LOW3 = (Align.CENTER, Align.MIN, Align.MIN)

_spec = importlib.util.spec_from_file_location("lo_plus_4_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def rod_x(i):
    return (i - (RODS - 1) / 2) * PITCH


def prism(pts, y0, y1):
    """profile (x, z) drawn out from y0 to y1"""
    f = Plane.XZ * Polygon(*pts, align=None)
    s = extrude(f, amount=(y1 - y0) / 2, both=True)
    return Pos(0, (y0 + y1) / 2, 0) * s


def half(pts):
    """right half of a profile, bottom to top, mirrored to a full outline"""
    return pts + [(-x, z) for x, z in reversed(pts)]


def rod_profile():
    w, f = ROD_W / 2, ROD_FOOT / 2
    slope = ROD_TOP - ROD_SIDE_TOP
    return half([(f, 0), (w, ROD_RISE), (w, ROD_SIDE_TOP), (w - slope, ROD_TOP)])


def groove_profile():
    """the rod's outline, SIDE_CLEAR wider on each side; the upper slopes end at the roof"""
    w, f = ROD_W / 2 + SIDE_CLEAR, ROD_FOOT / 2 + SIDE_CLEAR
    roof = ROD_TOP + TOP_CLEAR
    z = ROD_SIDE_TOP + SIDE_CLEAR / 2
    return half([(f - CUT, -CUT), (f, 0), (w, ROD_RISE), (w, z), (w - ROOF_RUN * (roof - z), roof)])


GROOVE_MOUTH = ROD_FOOT + 2 * SIDE_CLEAR      # the groove alone, on the bed; the finished mouth is wider: see mouth_of()
MIN_HOLD = 2.1            # the rod is wider than the mouth by at least this at the worst of both parts


def window_y():
    """the narrow places: (low y, high y) below and above the bar, in the middle of the first bead's way"""
    mid = (BEAD_L + TRAVEL + STACK_CLEAR) / 2
    return (-mid - WINDOW / 2, -mid + WINDOW / 2), (BAR_L + mid - WINDOW / 2, BAR_L + mid + WINDOW / 2)


def frame():
    """print pose = use pose: flat, marks up"""
    def bar(y, length, h):
        b = Pos(0, y, 0) * Box(FRAME_W, length, h, align=LOW3)
        b = fillet(b.edges().filter_by(Axis.Z), CORNER)
        b = chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), EDGE)
        return chamfer(b.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    f = bar(0, BAR_L, BEAD_H) + bar(BAR_L + UP_LEN, END_L, END_H) + bar(-LOW_LEN - END_L, END_L, END_H)
    for i in range(RODS):
        r = prism(rod_profile(), -LOW_LEN - END_L / 2, BAR_L + UP_LEN + END_L / 2)
        for lo, hi in window_y():
            n, w = ROD_FOOT / 2, ROD_W / 2 + CUT             # seen from above: straight sides, slanted ends that lead a bead in
            far = LEAD * (w - n) / (ROD_W / 2 - n)
            for s in (1, -1):
                plan = Polygon((s * n, lo), (s * w, lo - far), (s * w, hi + far), (s * n, hi), align=None)
                r -= Pos(0, 0, -CUT) * extrude(plan, ROD_TOP + 2 * CUT, dir=(0, 0, 1))
        f += Pos(rod_x(i), 0, 0) * r
    for i, t in enumerate(PLACES):
        f -= Pos(rod_x(i), BAR_L / 2, BEAD_H - MARK_DEPTH) * extrude(stroke_text(t, MARK_BAR, MARK_STROKE), MARK_DEPTH + CUT)
    return f


def bead(mark):
    """print pose = use pose: groove down, mark up; the bead's lower edge (towards the child) is at y = 0"""
    b = Pos(0, 0, 0) * Box(BEAD_W, BEAD_L, BEAD_H, align=LOW3)
    b = fillet(b.edges().filter_by(Axis.Z), BEAD_CORNER)
    v = BEAD_BEVEL
    side = Plane.YZ * Polygon((-CUT, -CUT), (BEAD_L + CUT, -CUT), (BEAD_L + CUT, BEAD_H - v - CUT), (BEAD_L - v, BEAD_H), (v, BEAD_H),
                              (-CUT, BEAD_H - v - CUT), align=None)
    b = b & extrude(side, BEAD_W, both=True)
    b = chamfer(b.faces().sort_by(Axis.Z)[0].edges(), EDGE)
    b -= prism(groove_profile(), -CUT, BEAD_L + CUT)
    # a wider mouth at both ends and along the bed, so the groove finds the rod and a first-layer lip does not rub
    m = GROOVE_MOUTH / 2
    b -= prism(half([(m + EDGE + CUT, -CUT), (m, EDGE)]), -CUT, BEAD_L + CUT)
    return b - Pos(0, BEAD_L / 2, BEAD_H - MARK_DEPTH) * extrude(stroke_text(mark, MARK_BEAD, MARK_STROKE), MARK_DEPTH + CUT)


def mouth_of(b):
    """narrowest opening of the finished bead's groove, measured on level cuts through the bead below the rod's widest height"""
    probe, best = ROD_W + 2, None
    for k in range(1, 41):
        z = 0.05 * k
        f = Plane.XY.offset(z) * Pos(0, BEAD_L / 2) * Rectangle(probe, 1.0)
        c = f & b
        solid = 0.0 if c is None else c.area if hasattr(c, "area") else sum(x.area for x in c)
        w = probe - solid
        best = w if best is None else min(best, w)
    return round(best, 3)


def bead_y(kind, k, at_bar):
    """y of a bead's lower edge. kind '1': k = 0 (next to the bar) .. 3; kind '5': k = 0"""
    if kind == "5":
        return BAR_L if at_bar else BAR_L + UP_LEN - BEAD_L
    return -(k + 1) * BEAD_L if at_bar else -LOW_LEN + (ONES - 1 - k) * BEAD_L


def positions(number):
    """[(kind, rod, k, at_bar, (x, y))] of all 15 beads when the counter shows this number"""
    out = []
    for i, (f, o) in enumerate(MODEL.show(number)):
        out.append(("5", i, 0, bool(f), (rod_x(i), bead_y("5", 0, bool(f)))))
        out += [("1", i, k, k < o, (rod_x(i), bead_y("1", k, k < o))) for k in range(ONES)]
    return out


def _vol(s):
    if s is None:
        return 0.0
    return s.volume if hasattr(s, "volume") else sum(x.volume for x in s)


def assembly_checks(P):
    tol = INTER_MACHINE_VARIATION_MM
    F, B = P["frame"], {"1": P["bead_1"], "5": P["bead_5"]}
    out = {"fits": {}, "numbers_posed": {}, "held": {}}
    mouths = {k: mouth_of(b) for k, b in B.items()}
    mouth = mouths["1"]
    assert abs(mouths["5"] - mouth) < 1e-6, mouths
    # 1 fits at nominal and at the worst of both parts
    for n, gap in (("groove_sides_total", 2 * SIDE_CLEAR), ("groove_roof", TOP_CLEAR), ("window_length", WINDOW_CLEAR),
                   ("groove_mouth_over_narrow_rod", mouth - ROD_FOOT)):
        out["fits"][n] = {"nominal": round(gap, 2), "opening -0.15": round(gap - tol, 2), "opening -0.15, rod +0.15": round(gap - 2 * tol, 2)}
        assert gap - 2 * tol >= 0.3, n
    hold = ROD_W - mouth
    out["fits"]["groove_mouth_mm"] = round(mouth, 2)
    out["fits"]["mouth_narrower_than_rod"] = {"nominal": round(hold, 2), "opening +0.15": round(hold - tol, 2), "opening +0.15, rod -0.15": round(hold - 2 * tol, 2)}
    assert hold - 2 * tol >= MIN_HOLD - 1e-6, hold
    # 2 every number the card shows: no two parts cut into each other
    for n in (0, 1, 3, 4, 5, 6, 9, 10, 12, 13, 19, 47, 77, 85, 99, 100, 125, 999):
        ps = positions(n)
        assert MODEL.value(tuple((int(any(q[0] == "5" and q[1] == i and q[3] for q in ps)),
                                  sum(q[0] == "1" and q[1] == i and q[3] for q in ps)) for i in range(RODS))) == n
        solids = [Pos(x, y, 0) * B[k] for k, _, _, _, (x, y) in ps]
        cut = max(_vol(s & F) for s in solids)
        boxes = sorted((round(x, 2), y) for _, _, _, _, (x, y) in ps)
        near = min((b[1] - a[1] for a, b in zip(boxes, boxes[1:]) if a[0] == b[0]))
        assert cut < 1.0 and near >= BEAD_L - 1e-6, (n, cut, near)
        out["numbers_posed"][n] = round(cut, 3)
    # 3 the narrow place: a bead goes straight up and down there and nowhere else
    lows, ups = window_y()
    for kind, (lo, hi), rest in (("1", lows, [bead_y("1", 0, True), bead_y("1", 0, True) - TRAVEL - STACK_CLEAR]),
                                 ("5", ups, [bead_y("5", 0, True), bead_y("5", 0, False)])):
        x = rod_x(1)
        y = (lo + hi - BEAD_L) / 2
        for lift in (0, 1, 2, 3, 4, 5, 6):
            assert _vol((Pos(x, y, lift) * B[kind]) & F) < 1.0, (kind, lift)
        for r in rest:                       # at rest it is caught: lifted 2 mm it cuts into the rod's shoulders
            held = _vol((Pos(x, r, 2.0) * B[kind]) & F)
            under = min(BEAD_L, max(0, lo - r) + max(0, r + BEAD_L - hi))
            out["held"][f"{kind} at y {round(r, 1)}"] = {"wide_rod_under_bead_mm": round(under, 1), "cut_if_lifted_2mm_mm3": round(held, 1)}
            assert held > 5 and under >= 4, (kind, r, held, under)
    k2 = bead_y("1", 1, True)
    u2 = max(0, lows[0] - k2) + max(0, k2 + BEAD_L - lows[1])
    out["held"]["second 1-bead at the bar, wide rod under it (mm)"] = round(min(BEAD_L, u2), 1)
    assert min(BEAD_L, u2) >= 4
    # 4 sizes, walls, bridge
    for n, p in P.items():
        bb = p.bounding_box().size
        assert max(bb.X, bb.Y) >= SMALL_PART and abs(p.bounding_box().min.Z) < 1e-6, n
    z = ROD_SIDE_TOP + SIDE_CLEAR / 2
    out["roof_bridge_mm"] = round(2 * (ROD_W / 2 + SIDE_CLEAR - ROOF_RUN * (ROD_TOP + TOP_CLEAR - z)), 1)
    out["roof_under_mark_mm"] = round(ROOF - MARK_DEPTH, 2)
    assert out["roof_bridge_mm"] <= 20 and out["roof_under_mark_mm"] >= 1.2
    out["gap_between_rods_beads_mm"] = PITCH - BEAD_W
    # 5 marks are really cut
    for n, x, y, w in [("frame", rod_x(i), BAR_L / 2, MARK_BAR * 3) for i in range(RODS)] + [(b, 0, BEAD_L / 2, MARK_BEAD) for b in ("bead_1", "bead_5")]:
        probe = Pos(x, y, BEAD_H - MARK_DEPTH) * Box(w, MARK_BAR, MARK_DEPTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
        gone = _vol(probe) - _vol(probe & P[n])
        out.setdefault("mark_cut_mm3", {})[f"{n} at x {x:.0f}"] = round(gone, 2)
        assert gone > 1.5, (n, x, gone)
    # 6 the model uses the sizes of this file
    cad = {"bead_len": BEAD_L, "travel": TRAVEL, "window": WINDOW, "rail_w": ROD_W, "throat": mouth, "window_rail_w": ROD_FOOT, "roof_gap": TOP_CLEAR}
    assert all(abs(MODEL.CAD[k] - v) < 1e-3 for k, v in cad.items()), cad
    out["frame_mm"] = [round(FRAME_W, 1), round(END_L * 2 + LOW_LEN + BAR_L + UP_LEN, 1), round(BEAD_H, 1)]
    out["solid_g"] = {n: round(p.volume * PLA / 1000, 1) for n, p in P.items()}
    return out


def assembled(number, P):
    return [("frame", P["frame"])] + [(f"bead_{k}", Pos(x, y, 0) * P[f"bead_{k}"]) for k, _, _, _, (x, y) in positions(number)]


def main():
    import trimesh
    P = {"frame": frame(), "bead_1": bead("1"), "bead_5": bead("5")}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    out = os.path.join(HERE, "out")
    bbox = {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    if "--pose" in sys.argv:                 # a look at the whole counter: scratch/LO+4/pose_<n>.png
        from build123d import Compound
        d = os.path.join(ROOT, "scratch", "LO+4")
        for n in (0, 9, 10):
            export_part(Compound(children=[s for _, s in assembled(n, P)]), d, f"pose_{n}")
    rep = MODEL.report()
    c, h = rep["counting"], rep["homes_pct"]["chosen: travel 14 mm"]
    orc = {"beads": RODS * (ONES + FIVES), "beads_marked_1": RODS * ONES, "beads_marked_5": RODS * FIVES, "rods": RODS,
           "beads_per_rod": ONES + FIVES, "most_on_one_rod": c["most_on_one_rod"], "largest_number": c["numbers_shown"][1],
           "nine_at_bar": MODEL.show(9), "ten_at_bar": MODEL.show(10), "guess_values": c["guess_values"], "sum_47_38": c["sums"]["47 + 38"]["sum"], "sum_58_67": c["sums"]["58 + 67"]["sum"], "sums": c["sums"],
           "bead_width_mm": BEAD_W, "travel_mm": TRAVEL, "homes_all_ok_pct": h["all"], "homes": rep["homes_pct"],
           "_note": "show() lists per rod (100, 10, 1): beads marked 5 at the bar, beads marked 1 at the bar. The numbers are arithmetic; the homes are a model estimate with assumed ranges (experiments/LO+4/model.py), not bench-tested."}
    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    lows, ups = window_y()
    for i, t in enumerate(PLACES):
        f("frame", f"mark {t}", (rod_x(i), BAR_L / 2, BEAD_H), "top of the middle bar")
        f("frame", f"narrow place, 1-beads, {t} rod", (rod_x(i), sum(lows) / 2, ROD_TOP), "top of the rod")
        f("frame", f"narrow place, 5-bead, {t} rod", (rod_x(i), sum(ups) / 2, ROD_TOP), "top of the rod")
    f("frame", "middle bar, edge for the 1-beads", (0, 0, BEAD_H), "front edge of the bar")
    f("frame", "middle bar, edge for the 5-beads", (0, BAR_L, BEAD_H), "back edge of the bar")
    f("frame", "end bar near the child", (0, -LOW_LEN - END_L / 2, END_H), "top")
    f("frame", "end bar far from the child", (0, BAR_L + UP_LEN + END_L / 2, END_H), "top")
    for k in ("1", "5"):
        f(f"bead_{k}", f"mark {k}", (0, BEAD_L / 2, BEAD_H), "top")
        f(f"bead_{k}", "groove", (0, 0, ROD_TOP / 2), "underneath, open at both ends")
        f(f"bead_{k}", "right end, to push", (BEAD_W / 2, BEAD_L / 2, BEAD_H / 2), "side")
    for kind, k, name in (("1", 0, "first 1-bead"), ("1", 3, "fourth 1-bead"), ("5", 0, "5-bead")):
        for b in (True, False):
            y = bead_y(kind, k, b) + BEAD_L / 2
            f("assembly", f"{name}, ones rod, {'at the bar' if b else 'away from the bar'}", (rod_x(2), y, BEAD_H), "top of the bead")

    parts = [
        {"id": "frame", "name": "frame", "qty": 1, "bbox_mm": bbox["frame"], "min_wall_mm": ROD_FOOT, "role": "frame", "load_path": True, "small": False,
         "marks": ["100, 10 and 1 cut into the middle bar"], "print_face": "flat, marks up"},
        {"id": "bead_1", "name": "1-bead", "qty": RODS * ONES, "bbox_mm": bbox["bead_1"], "min_wall_mm": chk["roof_under_mark_mm"], "role": "moving",
         "load_path": False, "small": False, "marks": ["1 cut into the top"], "print_face": "groove down, mark up"},
        {"id": "bead_5", "name": "5-bead", "qty": RODS * FIVES, "bbox_mm": bbox["bead_5"], "min_wall_mm": chk["roof_under_mark_mm"], "role": "moving",
         "load_path": False, "small": False, "marks": ["5 cut into the top"], "print_face": "groove down, mark up"}]
    rows = {"frame": ["frame (three rods, middle bar, two end bars)", "1", "flat, marks up"],
            "bead_1": ["1-bead", str(RODS * ONES), "groove down, mark up"], "bead_5": ["5-bead", str(RODS * FIVES), "groove down, mark up"]}
    for n, d in (("oracle", orc), ("features", feats), ("parts", parts), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
