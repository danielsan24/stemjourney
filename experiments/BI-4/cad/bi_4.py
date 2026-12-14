#!/usr/bin/env python3
"""BI-4 Listen to Your Heart: heart cup and ear cup for a 50 cm piece of soft tubing. build123d.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-292): no geometry, text or
images copied, no outside dimension used.
Run:  .venv/bin/python experiments/BI-4/cad/bi_4.py      (then tools/cad_check.py, see print_notes.md)

Part frame = print frame, the same for both cups: the axis of the cup is x = y = 0; z = 0 is the flat back (on the bed),
z = CUP_H is the rim. +z points at the chest or the ear; the tube comes in from below, through the back, going +z.
Profile from the back: lead-in chamfer, tapered socket (SOCK_L deep), a cone down to the sound hole (the stop: the tube
cannot pass), the sound hole, a shallow hollow, a rim rounded on both edges. Nothing stands higher than the rim.
Judgement call: both cups are 24 mm thick (plan 20 and 18). A 5 mm and a 6 mm tube only both fit one socket when the
taper is gentle and long (17 mm), and the long taper replaces S / M / L sizes.
"""
import importlib.util
import json
import math
import os
import random
import sys

from build123d import Axis, Cylinder, GeomType, Plane, Polygon, Pos, Vector, fillet, revolve

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------------------------------------------------------- household item (not printed)
TUBE_OD = (5.0, 6.0)     # soft flexible tubing, outside, smallest and largest allowed (contract home.needed)
TUBE_ID = (3.0, 4.0)     # inside (contract home.needed)
TUBE_L_CM = 50.0         # one piece (contract tube_len)
TUBE_E = (2.0, 5.0)      # N/mm2, soft tubing (assumed, not measured)
MU = 0.5                 # rubbery tube on PLA, dry (assumed, not measured)
PRINT_TOL = 0.15         # a printer that prints holes this much smaller or larger
# ---------------------------------------------------------------- cups
HEART_D, EAR_D = 50.0, 40.0
RIM_W = 5.0              # rim width, before rounding
RIM_R = 2.2              # both edges of the rim are rounded (the plan asks for at least 2)
HOLLOW = 5.0             # rim down to the sound hole
HOLLOW_RISE = 1.0        # the hollow's floor rises this much from the hole to the wall
CORNER_R = 1.5           # inside corner, easy to wipe
BACK_CH = 1.5            # 45-degree chamfer round the back edge (bed side)
# ---- the one fit: tapered socket, PRESS on soft tubing (the tube gives, the cup does not)
SOCK_MOUTH = 6.6         # width at the back face: 0.6 over the largest tube
SOCK_END = 4.5           # width at the stop: 0.5 under the smallest tube
SOCK_L = 17.0            # depth to the stop; the tube's end goes in until it stops, at least PUSH_MIN
PUSH_MIN = 10.0          # contract push_depth
LEAD = 0.8               # 45-degree lead-in at the mouth, also the first-layer chamfer
STOP_L = 1.0             # cone from the socket end to the sound hole: the stop, no flat ceiling
HOLE_D = 3.0             # sound hole, smaller than every allowed tube
HOLE_L = 1.0             # straight length of the sound hole, its edge included
HOLE_CH = 0.6            # soft edge where the hole meets the hollow
# ---- ring groove round the heart cup's side (tells it from the ear cup by touch)
GROOVE_W, GROOVE_DEEP = 4.4, 1.8      # sides under 45 degrees, so it prints without support
GROOVE_Z = 12.0

Z_FLOOR = SOCK_L + STOP_L + HOLE_L    # 19: the hollow's floor at the sound hole
CUP_H = Z_FLOOR + HOLLOW              # 24


def sock_d(depth, tol=0.0):
    """socket width at a depth from the back face"""
    return SOCK_MOUTH + (SOCK_END - SOCK_MOUTH) * depth / SOCK_L + tol


def touch_depth(od, tol=0.0):
    """depth at which a tube of this width first touches the socket all round"""
    return max(0.0, (SOCK_MOUTH + tol - od) * SOCK_L / (SOCK_MOUTH - SOCK_END))


# ================================================================= parts
def cup(d, groove):
    r = d / 2
    r_in = r - RIM_W
    side = [(r - BACK_CH, 0), (r, BACK_CH)]
    if groove:
        side += [(r, GROOVE_Z - GROOVE_W / 2), (r - GROOVE_DEEP, GROOVE_Z), (r, GROOVE_Z + GROOVE_W / 2)]
    prof = side + [(r, CUP_H), (r_in, CUP_H), (r_in, Z_FLOOR + HOLLOW_RISE),
                   (HOLE_D / 2 + HOLE_CH, Z_FLOOR), (HOLE_D / 2, Z_FLOOR - HOLE_CH), (HOLE_D / 2, SOCK_L + STOP_L),
                   (SOCK_END / 2, SOCK_L), (sock_d(LEAD) / 2, LEAD), (sock_d(LEAD) / 2 + LEAD, 0)]
    c = revolve(Plane.XZ * Polygon(*prof, align=None), Axis.Z)

    def ring(rad, z):
        e = [e for e in c.edges().filter_by(GeomType.CIRCLE) if abs(e.radius - rad) < 1e-3 and abs(e.center().Z - z) < 1e-3]
        assert e, ("edge not found", rad, z)
        return e
    c = fillet(ring(r, CUP_H) + ring(r_in, CUP_H), RIM_R)
    return fillet(ring(r_in, Z_FLOOR + HOLLOW_RISE), CORNER_R)


def heart_cup():
    return cup(HEART_D, True)


def ear_cup():
    return cup(EAR_D, False)


def tube_end(od, depth, length=40.0):
    """the tube's end pushed `depth` into a cup (part frame), for the posed check and for figures"""
    return Pos(0, 0, depth - length / 2) * (Cylinder(od / 2, length) - Cylinder(od / 2 - 1.0, length + 2))


# ================================================================= checks
def sharpest_convex_deg(shape, z_from):
    """largest convex angle between neighbouring mesh faces above z_from (a rounded rim has only small ones)"""
    import numpy as np
    import trimesh
    v, f = shape.tessellate(0.01, 0.1)
    m = trimesh.Trimesh([tuple(p) for p in v], f, process=True)
    e = m.vertices[m.face_adjacency_edges].mean(axis=1)
    big = (m.area_faces[m.face_adjacency] > 1e-4).all(axis=1)
    k = (e[:, 2] > z_from) & m.face_adjacency_convex & big
    return float(np.degrees(m.face_adjacency_angles[k]).max())


def hoop(od, wall, depth, tol, e):
    """(push or pull force N, mean squeeze) of a thin soft ring in the taper, from the touch depth to `depth`"""
    t = touch_depth(od, tol)
    if depth <= t:
        return 0.0
    eps = (od - sock_d(depth, tol)) / od / 2          # mean over the touching length
    p = e * eps * wall / ((od - wall) / 2)
    return MU * p * math.pi * od * (depth - t)


def assembly_checks(heart, ear):
    R = {}
    for nm, s, d in (("heart_cup", heart, HEART_D), ("ear_cup", ear, EAR_D)):
        b = s.bounding_box()
        R[nm + "_mm"] = [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)]
        assert abs(b.min.Z) < 1e-3 and abs(b.size.Z - CUP_H) < 1e-2 and abs(b.size.X - d) < 1e-2
        assert len(s.solids()) == 1 and s.is_valid
        # 2. the sound path is open on the solid, from the back to the rim; solid beside it
        z = 0.05
        while z < CUP_H + 2:
            assert not s.is_inside(Vector(0, 0, z)), ("sound path closed", nm, z)
            z += 0.25
        # socket width measured on the solid at several depths
        for dep in (LEAD + 0.2, 5.0, PUSH_MIN, 15.0, SOCK_L - 0.1):
            w = sock_d(dep) / 2
            assert not s.is_inside(Vector(w - 0.03, 0, dep)) and s.is_inside(Vector(w + 0.03, 0, dep)), (nm, dep)
        # the tube cannot come through: material all round the sound hole, inside the smallest tube's outline
        for k in range(12):
            a = math.radians(30 * k)
            q = (HOLE_D / 2 + 0.1)
            assert s.is_inside(Vector(q * math.cos(a), q * math.sin(a), SOCK_L + STOP_L + 0.1)), "stop missing"
        # WALL: nothing in the hollow and nothing higher than the rim
        for rr in (0, 4, 8, d / 2 - RIM_W - 1.6):
            for k in range(12):
                a = math.radians(30 * k)
                for zz in (Z_FLOOR + HOLLOW_RISE + 0.8, CUP_H - 1, CUP_H + 0.01):
                    assert not s.is_inside(Vector(rr * math.cos(a), rr * math.sin(a), zz)), ("something in the hollow", nm)
        ang = sharpest_convex_deg(s, Z_FLOOR + HOLLOW_RISE)
        R[nm + "_rim_sharpest_step_deg"] = round(ang, 1)
        assert ang < 20, ("sharp edge on the rim", nm, ang)
        # 3. posed: each tube pushed to where it touches does not cut into the cup
        for od in TUBE_OD:
            v = (tube_end(od, min(touch_depth(od), SOCK_L) - 0.02) & s)
            assert (v.volume if v else 0.0) < 1.0, (nm, od)
    assert HOLE_D < min(TUBE_OD) and min(HEART_D, EAR_D) >= 30.0
    assert RIM_R >= 2.0 and 2 * RIM_R <= RIM_W
    R["ear_wall"] = (f"ear cup {EAR_D:.0f} mm across: cannot enter the ear canal; the hollow is empty and {HOLLOW:.0f} mm deep, nothing is "
                     f"higher than the rim; rim edges rounded {RIM_R} mm; the tube stops {CUP_H - SOCK_L:.0f} mm below the rim")
    # 1. and 6. the one fit, both ends of the tube range, at -0.15 / 0 / +0.15 mm
    R["socket"] = {}
    for od in TUBE_OD:
        wall = 1.0
        for tol in (-PRINT_TOL, 0.0, PRINT_TOL):
            t = touch_depth(od, tol)
            # how deep: the 5 mm tube goes to the stop; the 6 mm tube is only required to reach PUSH_MIN
            dep = SOCK_L if od == TUBE_OD[0] else PUSH_MIN
            row = {"starts_to_grip_at_mm": round(t, 1), "depth_mm": dep,
                   "squeeze_there_mm": round(od - sock_d(dep, tol), 2),
                   "inside_left_open_mm": round(od - 2 * wall - (od - sock_d(dep, tol)), 2),
                   "push_or_pull_N": [round(hoop(od, wall, dep, tol, e), 1) for e in TUBE_E]}
            R["socket"][f"{od:.0f} mm tube, {tol:+.2f}"] = row
            assert 0.15 <= t < dep - 1.5, row                  # enters by hand, then grips over 1.5 mm or more
            assert 0.3 <= row["squeeze_there_mm"] <= 0.85, row
            assert row["inside_left_open_mm"] >= 2.0, row
    assert SOCK_L >= PUSH_MIN
    # weight that hangs on a joint: ear cup or heart cup with the whole tube
    solid = {k: v.volume / 1000 * 1.24 for k, v in (("heart_cup", heart), ("ear_cup", ear))}
    R["solid_g"] = {k: round(v, 1) for k, v in solid.items()}
    tube_g = math.pi / 4 * (TUBE_OD[0] ** 2 - TUBE_ID[0] ** 2) * TUBE_L_CM * 10 / 1000 * 1.15
    hang = (solid["heart_cup"] + tube_g) * 9.81 / 1000        # solid mass: more than the printed cup weighs
    R["hanging_weight_N"] = round(hang, 2)
    R["raised_load"] = "none: the cups are held in the hand or lie on the table; no stand, nothing to tip"
    R["retention"] = ("tube held by the taper alone (friction, model estimate); tape is the named remedy; if a joint opens, the loose "
                      "end is the cup or the bare tube in the hand, so the booklet says: if a cup comes off, stop listening")
    R["undo"] = "twist and pull the tube out of the cup by hand"
    assert math.degrees(math.atan2(GROOVE_DEEP, GROOVE_W / 2)) < 45
    return R


def oracle(R):
    """contract.measurements; the beats are computed with the family's procedure in ../model.py"""
    sp = importlib.util.spec_from_file_location("bi4_model", os.path.join(HERE, "..", "model.py"))
    M = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(M)
    p0 = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    assert abs(p0["tube_len"] * 100 - TUBE_L_CM) < 1e-9 and TUBE_ID[0] <= p0["tube_in"] <= TUBE_ID[1]
    rng = random.Random(20261126)
    ups, lefts = [], []
    for _ in range(4000):
        p = dict(p0)
        for k, a in M.ASSUMPTIONS.items():
            p[k] = rng.uniform(*a["range"])
        ups.append(M.RESULTS["up15"][1](p)); lefts.append(M.RESULTS["left15"][1](p))
    ups.sort(); lefts.sort()
    nom = {k: round(M.RESULTS[k][1](p0), 1) for k in ("rest15", "after15", "m1", "m2", "late15")}
    return {"window": p0["win"], "tube_len": TUBE_L_CM, "tube_out_hi": TUBE_OD[1], "push_depth": PUSH_MIN,
            "up_lo": round(ups[int(.05 * len(ups))], 1), "up_hi": round(ups[int(.95 * len(ups))], 1),
            "left": round(lefts[-1], 1),
            "tube_out_lo": TUBE_OD[0], "socket_depth_mm": SOCK_L, "cup_height_mm": CUP_H,
            "heart_cup_across_mm": HEART_D, "ear_cup_across_mm": EAR_D, "sound_hole_mm": HOLE_D,
            "story_counts_model": nom,
            "evidence_912_beats_per_minute": {k: round(4 * v) for k, v in nom.items()},
            "phases": ["sitting still", "just after the move", "after 3 minutes of sitting"],
            "note": ("model estimates, not bench-tested. up_lo / up_hi: 5 and 95 % of 4000 simulated homes; left: the largest true "
                     "difference in those homes (without counting slips). push_depth is the least depth: every tube is pushed in "
                     "until it stops, a 5 mm tube goes 17 mm in. No number here is a normal or a healthy heart rate.")}


def features():
    note = ("part frame = print frame, both cups: axis x = y = 0, z = 0 flat back (on the bed), z = 24 rim. +z points at the chest or "
            "the ear. The tube comes in through the back, moving +z. 'out' is the direction away from the plastic at that point")
    F = [{"part": "note", "feature": "frame", "xyz": [0, 0, 0], "face": note}]
    for part, d in (("heart_cup", HEART_D), ("ear_cup", EAR_D)):
        r = d / 2
        pts = [("rim", [r - RIM_W / 2, 0, CUP_H], [0, 0, 1], "rounded rim: rests flat on the " + ("chest" if part == "heart_cup" else "outside of the ear")),
               ("hollow", [(r - RIM_W) / 2, 0, None], [0, 0, 1], "floor of the shallow hollow"),
               ("sound_hole", [0, 0, Z_FLOOR], [0, 0, 1], "middle of the 3 mm sound hole, in the hollow (open)"),
               ("socket_mouth", [0, 0, 0], [0, 0, -1], "middle of the tube socket, in the flat back (open); the tube goes in along +z"),
               ("tube_stop", [0, 0, SOCK_L], [0, 0, -1], "a 5 mm tube's end stops here, 17 mm in (open)"),
               ("tube_10_mm", [0, 0, PUSH_MIN], [0, 0, -1], "the least depth of the tube's end, 10 mm in (open)"),
               ("back", [r / 2, 0, 0], [0, 0, -1], "flat back, where the fingers hold or the cup lies"),
               ("side_left", [-r, 0, CUP_H - 6], [-1, 0, 0], "side, label point"),
               ("side_right", [r, 0, CUP_H - 6], [1, 0, 0], "side, label point")]
        if part == "heart_cup":
            pts += [("ring_groove_left", [-(r - GROOVE_DEEP), 0, GROOVE_Z], [-1, 0, 0], "bottom of the ring groove round the side"),
                    ("ring_groove_right", [r - GROOVE_DEEP, 0, GROOVE_Z], [1, 0, 0], "bottom of the ring groove round the side"),
                    ("ring_groove_front", [0, -(r - GROOVE_DEEP), GROOVE_Z], [0, -1, 0], "bottom of the ring groove round the side")]
        for f, xyz, out, face in pts:
            if f == "hollow":
                a, b = HOLE_D / 2 + HOLE_CH, r - RIM_W
                xyz = [xyz[0], 0, round(Z_FLOOR + HOLLOW_RISE * (xyz[0] - a) / (b - a), 3)]
            F.append({"part": part, "feature": f, "xyz": xyz, "out": out, "face": face})
    return F


def check_features(F, shapes):
    """every point is on the skin with the right sign: air just outside, plastic just inside ('open' points: air on the axis)"""
    n = 0
    for f in F[1:]:
        s, p, o = shapes[f["part"]], Vector(*f["xyz"]), Vector(*f["out"])
        assert not s.is_inside(p + o * 0.1), f
        if "(open)" not in f["face"]:
            assert s.is_inside(p - o * 0.1), f
        n += 1
    return f"{n} points: air outside, plastic inside, signs right"


SETTINGS = {"layer_mm": 0.2, "wall_loops": 3, "top_shell_layers": 5, "bottom_shell_layers": 4, "sparse_infill_pct": 15,
            "brim": False, "supports": False, "filament": "PLA, any colour", "note": "model estimate, no slicer"}


def parts_json(shapes, R):
    rows = []
    for pid, name, role, marks in (
            ("heart_cup", "heart cup", "hollow side flat on the chest, over the T-shirt; tube socket in the back",
             ["one ring groove round the side, 4.4 mm wide, 1.8 mm deep (no letters, no numbers)"]),
            ("ear_cup", "ear cup", "hollow side rests on the outside of the ear; tube socket in the back", ["none: plain side"])):
        b = shapes[pid].bounding_box()
        rows.append({"id": pid, "name": name, "qty": 1, "bbox_mm": [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)],
                     "min_wall_mm": RIM_W, "role": role, "load_path": False, "small": False, "marks": marks,
                     "print_face": "flat back with the tube socket on the bed, hollow side up; no supports, no brim",
                     "watertight": "no: it never holds water, only a damp wipe. It should not leak air beside the sound hole: 3 wall loops do that",
                     "settings": SETTINGS, "print_note": "3 walls (wall loops), 15 % infill, 5 top and 4 bottom layers"})
    return rows


def notes_table_by_settings():
    """after tools/notes_table.py: put each part's grams and hours at the print settings line into its table row, so that the
    rows add up to the total (the tool writes the stock-profile figure per part). Same model as tools/cad_check.py."""
    import re
    D = json.load(open(os.path.join(HERE, "check_mesh.json")))
    S, st = D["summary"], D["summary"]["print_settings"]
    skin = (2 * (0.42 + 0.45 * (st["walls"] - 1)) + (st["top"] + st["bottom"]) * 0.2 / 2) / 3
    pn = os.path.join(HERE, "print_notes.md")
    txt, g_sum, h_sum = open(pn).read(), 0.0, 0.0
    for r in D["parts"]:
        vol, shell = r["volume_cm3"] * 1000, r["area_mm2"] * skin
        printed = min(vol, shell) + max(0.0, vol - shell) * st["infill"] / 100
        g, h = round(printed / 1000 * 1.24, 1), round(printed / 8 / 3600, 2)
        g_sum += g; h_sum += h
        nm = os.path.basename(r["file"])[:-4]
        txt, n = re.subn(rf"(\| `out/{nm}` \|.*\|) [\d.]+ \| [\d.]+ \|\n", rf"\g<1> {g} | {h:.2f} |\n", txt)
        assert n == 1, nm
    assert abs(g_sum - S["total_grams"]) < 0.051 and abs(h_sum + 0.15 * S["plates"] - S["total_hours"]) < 0.011, (g_sum, h_sum)
    open(pn, "w").write(txt)
    print(f"  table: {g_sum:.1f} g, {h_sum:.2f} h + 0.15 h per plate = {S['total_grams']} g, {S['total_hours']} h")


if __name__ == "__main__":
    if "--table" in sys.argv:
        notes_table_by_settings()
        sys.exit(0)
    shapes = {"heart_cup": heart_cup(), "ear_cup": ear_cup()}
    R = assembly_checks(shapes["heart_cup"], shapes["ear_cup"])
    F = features()
    R["features"] = check_features(F, shapes)
    for k, v in R.items():
        print(f"  {k}: {v}")

    def dump(name, obj):
        json.dump(obj, open(os.path.join(HERE, name), "w"), indent=1, ensure_ascii=False)
    dump("checks.json", {"checks": R})
    if "--no-export" not in sys.argv:
        for k, s in shapes.items():
            export_part(s, os.path.join(HERE, "out"), k)
    O = oracle(R)
    cm = os.path.join(HERE, "check_mesh.json")
    if os.path.exists(cm):     # as estimated by tools/cad_check.py (run it, then this file once more with --no-export)
        S = json.load(open(cm))["summary"]
        O["printed_g_estimate"], O["print_hours_estimate"] = S["total_grams"], S["total_hours"]
    print("  oracle:", O)
    dump("oracle.json", O)
    dump("features.json", F)
    dump("parts.json", parts_json(shapes, R))
    dump("notes_rows.json", {"heart_cup": ["heart cup: ring groove round the side", "1", "back on the bed, hollow side up"],
                             "ear_cup": ["ear cup: plain side", "1", "back on the bed, hollow side up"]})
