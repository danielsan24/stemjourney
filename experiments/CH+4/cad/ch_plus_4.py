#!/usr/bin/env python3
"""CH+4 Molecules You Can Hold: parametric parts (build123d).

Nine balls (2 carbon, 3 oxygen, 4 hydrogen), 4 pegs and 2 links build water, carbon dioxide and methane, one after the other.
The holes point where scientists have measured the bonds. A square peg (single bond) is slit at both ends: each half is a small
spring with a bump, so one size holds on every printer. A link (double bond) has two bars and fits only the flat slots.
Every size of a joint, a ball or an angle lives in ../model.py; this file adds only shape.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-271): no outside geometry.
Outside numbers (bond angles and lengths): NIST CCCBDB, SRD 101, URLs in ../model.py; facts, cited only.
Run:  .venv/bin/python "experiments/CH+4/cad/ch_plus_4.py"
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cylinder, Plane, Polygon, Pos, Sphere, Vector, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadlib  # noqa: E402
from cadlib import export_part, stroke_text  # noqa: E402

_glyphs = cadlib._glyphs                       # the shared stroke font has no H and no O yet: own centre lines, same style
cadlib._glyphs = lambda: {**_glyphs(), "H": (0.65, [[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)]]),
                          "O": (0.9, [cadlib._arc(.5, .5, .5, .5, 0, 360)])}

_spec = importlib.util.spec_from_file_location("ch_plus_4_model", os.path.join(HERE, "..", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

# ---------------- parameters (mm) that are not a joint; every part is modelled as it prints, z = 0 is the bed ------------
INTER_MACHINE_VARIATION_MM = 0.15
BED_DEG = 44.0            # a ball is cut flat at this latitude: no overhang over 45 degrees
LEVEL = 11.7              # middle of a ball to the flat it lies on: the same on every atom of water and carbon dioxide
OVER = 6.0                # a hole cutter reaches this far past the round surface
ROOF = 1.004              # height to width of the standing square
LETTER_H, LETTER_S, LETTER_DEEP = 8.0, 1.2, 0.7
PAD = 1.0                 # the letter stands on a small flat, this deep under the round surface
TIP_SLOPE = math.radians(20)   # lead-in at each tip and the back of each bump
BUMP_FLAT = 0.6           # flat top of a bump
SPRING_SHUT = 0.02        # posed checks: springs pushed in to this much less than the hole
LINK_CH = 0.3             # bevel of the link's edges
LINK_ROUND = 1.5          # round inside corners of the link
PLA, G = 1.24, 9.81

UP = Vector(0, 0, 1)
CARBON_LEGS_DEG = -19.471220634490695          # three holes this far below level: tetrahedron, one hole straight up


# ---------------------------------------------------------------- directions
def aim(az, el=0.0):
    a, e = math.radians(az), math.radians(el)
    return Vector(math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))


def side_up(d):
    """two directions square to d: u lies level, v is the one that points up (for a hole straight up: v = -x)"""
    u = Vector(0, 1, 0) if abs(d.Z) > 0.999 else UP.cross(d).normalized()
    return u, d.cross(u)


def frame(d, at, on_corner):
    """a place at distance `at` along d: x runs along d, z points up (or half-way between up and level: standing on its corner)"""
    u, v = side_up(d)
    return Plane(d * at, x_dir=d, z_dir=(u + v).normalized() if on_corner else v).location


WATER_DIRS = [aim(-M.WATER_DEG / 2), aim(M.WATER_DEG / 2)]
CO2_DIRS = [aim(0), aim(M.CO2_DEG)]
METHANE_DIRS = [UP] + [aim(a, CARBON_LEGS_DEG) for a in (0, 120, 240)]


# ---------------------------------------------------------------- parts, middle of the ball at the origin
def hole(d, R):
    """square hole standing on its corner; a hair taller than wide, so that its roof stays just under 45 degrees"""
    w = M.HOLE / math.sqrt(2)
    h = w * ROOF
    u, v = side_up(d)
    return extrude(Plane(d * (R - M.DEEP), x_dir=u, z_dir=d).location * Polygon((w, 0), (0, h), (-w, 0), (0, -h), align=None), M.DEEP + OVER)


def slot(d, R):
    L = M.DEEP + OVER
    return frame(d, R - M.DEEP + L / 2, False) * Box(L, M.SLOT_T, M.SLOT_W)


def letter(ch, d, R):
    u, v = side_up(d)
    top = v if abs(d.Z) < 0.999 else Vector(0, 1, 0)
    sk = Plane(d * (R - PAD - LETTER_DEEP), x_dir=top.cross(d), z_dir=d).location * stroke_text(ch, height=LETTER_H, stroke=LETTER_S)
    return extrude(sk, 3 * PAD, dir=tuple(d)) + Plane(d * (R - PAD + 5), z_dir=d).location * Box(30, 30, 10)


def cut_flat(body, d, level):
    return body - Plane(d * (level + 20), z_dir=d).location * Box(80, 80, 40)


def bed_level(R):
    return R * math.sin(math.radians(BED_DEG))


def hydrogen():
    b = cut_flat(Sphere(M.R_H), -UP, bed_level(M.R_H))
    v = side_up(UP)[1]
    return cut_flat(b, -v, LEVEL) - hole(UP, M.R_H) - letter("H", v, M.R_H), bed_level(M.R_H)


def oxygen_double():
    b = cut_flat(Sphere(M.R_O), -UP, bed_level(M.R_O))
    v = side_up(UP)[1]
    return cut_flat(b, -v, LEVEL) - slot(UP, M.R_O) - letter("O", v, M.R_O), bed_level(M.R_O)


def oxygen_water():
    b = cut_flat(Sphere(M.R_O), -UP, LEVEL)
    for d in WATER_DIRS:
        b -= hole(d, M.R_O)
    return b - letter("O", UP, M.R_O), LEVEL


def carbon_double():
    b = cut_flat(Sphere(M.R_C), -UP, LEVEL)
    for d in CO2_DIRS:
        b -= slot(d, M.R_C)
    return b - letter("C", UP, M.R_C), LEVEL


def carbon_four():
    b = cut_flat(Sphere(M.R_C), -UP, bed_level(M.R_C))
    for d in METHANE_DIRS:
        b -= hole(d, M.R_C)
    for a in (60, 180, 300):
        b -= letter("C", aim(a, 8), M.R_C)
    return b, bed_level(M.R_C)


def outline(half, bulge):
    """half outline of one end, from the tip: lead-in, bump, back slope, body"""
    tip = bulge / 2 - M.BUMP * math.tan(TIP_SLOPE)
    back = M.BUMP + BUMP_FLAT + (bulge / 2 - half) / math.tan(TIP_SLOPE)
    return [(0, tip), (M.BUMP, bulge / 2), (M.BUMP + BUMP_FLAT, bulge / 2), (back, half)]


def bar(half, bulge, thick, bevel):
    L = M.PEG_L / 2
    q = [(x - L, y) for x, y in outline(half, bulge)]
    pts = q + [(-x, y) for x, y in reversed(q)] + [(-x, -y) for x, y in q] + [(x, -y) for x, y in reversed(q)]
    b = extrude(Polygon(*reversed(pts), align=None), thick)
    for i in (0, -1):
        f = b.faces().sort_by(Axis.Z)[i]
        b = chamfer(f.outer_wire().edges(), bevel)
    return b


def peg(bulge=None):
    b = bar(M.PEG_W / 2, bulge or M.BULGE, M.PEG_T, M.PEG_CH)
    for s in (-1, 1):
        r, L = M.SLIT / 2, M.PEG_L / 2
        b -= Pos(s * (L - (M.SLIT_L - r) / 2 + 1), 0, M.PEG_T / 2) * Box(M.SLIT_L - r + 2, M.SLIT, 2 * M.PEG_T)
        b -= Pos(s * (L - M.SLIT_L + r), 0, M.PEG_T / 2) * Cylinder(r, 2 * M.PEG_T)
    return b


def link(bulge=None):
    b = bar(M.LINK_W / 2, bulge or M.LINK_BULGE, M.LINK_T, LINK_CH)
    gap, L = M.LINK_W - 2 * M.BAR_W, M.PEG_L / 2
    for s in (-1, 1):
        c = Pos(s * (M.WEB / 2 + L / 2), 0, M.LINK_T / 2) * Box(L, gap, 2 * M.LINK_T)
        inner = [e for e in c.edges().filter_by(Axis.Z) if abs(e.center().X) < L / 2]
        b -= fillet(inner, LINK_ROUND)
    return b


# ---------------------------------------------------------------- posed molecules (for checks and pictures); middle atom at 0
def put(shape_c, d_world, arm):
    """an end atom (its hole points up, middle at the origin) set at distance arm along d, hole towards the middle, letter up"""
    u, v = side_up(d_world)
    a = Plane((0, 0, 0), x_dir=UP, z_dir=side_up(UP)[1]).location
    b = Plane(d_world * arm, x_dir=-d_world, z_dir=v).location
    return b * a.inverse() * shape_c


def pose(kind, C=None):
    """{name: solid} of one built molecule. C: solids with the ball's middle at the origin (built when left out).
    water and carbon dioxide lie on z = -LEVEL; methane stands on three hydrogens, see methane_floor()"""
    C = C or centred()
    mid, end, dirs, arm, j, jt, corner = {
        "water": ("oxygen_water", "hydrogen", WATER_DIRS, M.ARM_W, "peg", M.PEG_T, True),
        "carbon_dioxide": ("carbon_double", "oxygen_double", CO2_DIRS, M.ARM_C, "link", M.LINK_T, False),
        "methane": ("carbon_four", "hydrogen", METHANE_DIRS, M.ARM_M, "peg", M.PEG_T, True)}[kind]
    out, R = {mid: C[mid]}, {"oxygen_water": M.R_O}.get(mid, M.R_C)
    for i, d in enumerate(dirs, 1):
        jj = Pos(0, 0, -jt / 2) * C[j]
        if not corner:                                   # the link's width stands upright, like the slot
            jj = Plane((0, 0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location * jj
        out[f"{j}_{i}"] = frame(d, R - M.DEEP + M.PEG_L / 2, corner) * jj
        out[f"{end}_{i}"] = put(C[end], d, arm)
    return out


def centred(closed=False):
    """all parts, balls with their middle at the origin; closed: pegs and links with their springs pushed in"""
    return {"hydrogen": hydrogen()[0], "oxygen_water": oxygen_water()[0], "oxygen_double": oxygen_double()[0],
            "carbon_four": carbon_four()[0], "carbon_double": carbon_double()[0],
            "peg": peg(M.HOLE - SPRING_SHUT) if closed else peg(), "link": link(M.SLOT_W - SPRING_SHUT) if closed else link()}


# ---------------------------------------------------------------- checks
def vol(x):
    return 0.0 if x is None else (x.volume if hasattr(x, "volume") else sum(s.volume for s in x))


def angle(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, a.dot(b)))))


def assembly_checks(P):
    t, out = INTER_MACHINE_VARIATION_MM, {}
    for n, s in P.items():
        assert len(s.solids()) == 1, n
    # 1. holes are open to their full depth, on the solids; the angles are the measured ones
    C = centred()
    for n, dirs, R, half in (("hydrogen", [UP], M.R_H, 0), ("oxygen_water", WATER_DIRS, M.R_O, 0), ("oxygen_double", [UP], M.R_O, 0),
                             ("carbon_double", CO2_DIRS, M.R_C, 0), ("carbon_four", METHANE_DIRS, M.R_C, 0)):
        for d in dirs:
            for q in (R - 0.2, R - M.DEEP / 2, R - M.DEEP + 0.1):
                assert not C[n].is_inside(tuple(d * q)), f"{n}: hole blocked"
            assert C[n].is_inside(tuple(d * (R - M.DEEP - 1))), f"{n}: hole too deep"
    out["water_deg"] = round(angle(*WATER_DIRS), 2)
    out["co2_deg"] = round(angle(*CO2_DIRS), 2)
    out["methane_deg"] = [round(angle(a, b), 2) for i, a in enumerate(METHANE_DIRS) for b in METHANE_DIRS[i + 1:]]
    assert abs(out["water_deg"] - M.WATER_DEG) < 0.01 and out["co2_deg"] == 180 and max(abs(a - M.METHANE_DEG) for a in out["methane_deg"]) < 0.01
    # 2. joints at nominal and at the worst sizes (hole and peg off in opposite directions)
    dp = M.ASSUMPTIONS["peg"]["range"][1]
    for nm, room, body in (("peg_width", M.HOLE, M.PEG_W), ("peg_thickness", M.HOLE, M.PEG_T), ("link_width", M.SLOT_W, M.LINK_W), ("link_thickness", M.SLOT_T, M.LINK_T)):
        out[nm + "_clearance_mm"] = [round(room - body + e, 2) for e in (0, -t - dp, t + dp)]
        assert out[nm + "_clearance_mm"][1] >= 0.1, nm
    p0 = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    for kind in ("peg", "link"):
        s = {k: dict(p0, fit=f, peg=g) for k, (f, g) in {"nominal": (0, 0), "tight": (-t, dp), "loose": (t, -dp)}.items()}
        out[kind + "_squeeze_each_side_mm"] = {k: round(M.squeeze(v, kind), 3) for k, v in s.items()}
        out[kind + "_push_N"] = {k: round(M.push(v, kind), 1) for k, v in s.items()}
        out[kind + "_pull_out_N"] = {k: round(M.hold(v, kind), 1) for k, v in s.items()}
        out[kind + "_strain_pct"] = {k: round(M.spring(v, M.squeeze(v, kind), kind)[1], 2) for k, v in s.items()}
        assert out[kind + "_squeeze_each_side_mm"]["loose"] >= 0.1 and out[kind + "_strain_pct"]["tight"] <= 3.0
    assert (M.BULGE + dp - M.HOLE + t) / 2 < M.SLIT / 2, "the slit closes before the peg is in"
    # 3. only the right part goes in: a peg is too thick for a slot, a link too wide for a hole
    assert min(M.PEG_W, M.PEG_T) - dp > M.SLOT_T + t and M.LINK_W - dp > M.HOLE + t
    # 4. posed molecules: nothing cuts into anything else (springs pushed in)
    K = centred(closed=True)
    weigh = {n: vol(s) for n, s in K.items()}
    for kind in ("water", "carbon_dioxide", "methane"):
        A = pose(kind, K)
        names = list(A)
        worst = max(vol(A[a] & A[b]) for i, a in enumerate(names) for b in names[i + 1:])
        out[f"overlap_{kind}_mm3"] = round(worst, 3)
        assert worst < 1.0, kind
        zs = [s.bounding_box().min.Z for n, s in A.items() if n.split("_")[0] in ("hydrogen", "oxygen", "carbon")]
        out[f"lowest_points_{kind}_mm"] = [round(z, 2) for z in zs]
        if kind != "methane":
            assert max(zs) - min(zs) < 0.02, "lies flat, every ball on its flat side"
        else:
            low = sorted(zs)
            assert sum(1 for z in zs if z - low[0] < 0.02) == 3 and low[3] - low[0] > 10, "stands on exactly three"
            box = [s.bounding_box() for s in A.values()]
            out["methane_tall_mm"] = round(max(b.max.Z for b in box) - low[0], 1)
            reach = M.ARM_M * math.cos(math.radians(CARBON_LEGS_DEG))
            h = -low[0]
            out["methane_tips_at_deg"] = round(math.degrees(math.atan(reach / 2 / h)), 1)
            m = (4 * weigh["hydrogen"] + weigh["carbon_four"] + 4 * weigh["peg"]) * PLA / 1000      # as if solid: the heaviest it can be
            out["methane_solid_g"] = round(m, 1)
            out["methane_tip_push_N"] = round(m / 1000 * G * reach / 2 / h, 2)
            out["hangs_from_one_peg_N"] = round((m - weigh["hydrogen"] * PLA / 1000) / 1000 * G, 2)
            assert out["hangs_from_one_peg_N"] < M.NEED
    # 5. sizes
    for n, s in P.items():
        b = s.bounding_box().size
        assert max(b.X, b.Y, b.Z) >= 30
    out["ball_across_mm"] = {"hydrogen": 2 * M.R_H, "oxygen": 2 * M.R_O, "carbon": 2 * M.R_C}
    out["prong_mm"] = [round((M.PEG_W - M.SLIT) / 2, 2), M.PEG_T, M.SLIT_L]
    out["wall_between_holes_oxygen_mm"] = round(wall(WATER_DIRS[0], WATER_DIRS[1], M.R_O), 2)
    out["wall_between_holes_carbon_mm"] = round(wall(METHANE_DIRS[0], METHANE_DIRS[1], M.R_C), 2)
    assert min(out["wall_between_holes_oxygen_mm"], out["wall_between_holes_carbon_mm"]) >= 1.6
    out["raised_load"] = "none: the models stand on a table and weigh a few dozen grams"
    out["solid_g"] = {k: round(v.volume * PLA / 1000, 1) for k, v in P.items()}
    return out


def wall(a, b, R):
    """thinnest plastic between two holes, on the shapes"""
    return hole(a, R).distance_to(hole(b, R))


NAMES = {
    "hydrogen": ("hydrogen ball", 4, "end atom, one square hole, letter H", "small flat on the bed, hole up"),
    "oxygen_water": ("water oxygen", 1, "middle atom of water, two square holes, letter O", "flat on the bed, letter up"),
    "oxygen_double": ("slot oxygen", 2, "end atom of carbon dioxide, one slot, letter O", "small flat on the bed, slot up"),
    "carbon_four": ("four-hole carbon", 1, "middle atom of methane, four square holes, letter C on three sides", "small flat on the bed, one hole up"),
    "carbon_double": ("slot carbon", 1, "middle atom of carbon dioxide, two slots, letter C", "flat on the bed, letter up"),
    "peg": ("peg", 4, "single bond, slit at both ends", "flat, as exported"),
    "link": ("link", 2, "double bond, two bars", "flat, as exported"),
}
MARKS = {"hydrogen": ["H"], "oxygen_water": ["O"], "oxygen_double": ["O"], "carbon_four": ["C", "C", "C"], "carbon_double": ["C"]}


def ball_wall(n):
    """thinnest plastic of one ball: between two holes, and from a hole to a flat side or to the letter's pocket"""
    v, low = side_up(UP)[1], lambda R: (-UP, bed_level(R))
    R, cut, dirs, flats, letters = {
        "hydrogen": (M.R_H, hole, [UP], [low(M.R_H), (-v, LEVEL)], [("H", v)]),
        "oxygen_water": (M.R_O, hole, WATER_DIRS, [(-UP, LEVEL)], [("O", UP)]),
        "oxygen_double": (M.R_O, slot, [UP], [low(M.R_O), (-v, LEVEL)], [("O", v)]),
        "carbon_four": (M.R_C, hole, METHANE_DIRS, [low(M.R_C)], [("C", aim(a, 8)) for a in (60, 180, 300)]),
        "carbon_double": (M.R_C, slot, CO2_DIRS, [(-UP, LEVEL)], [("C", UP)])}[n]
    holes = [cut(d, R) & Sphere(R) for d in dirs]
    out = [Plane(d * (at + 20), z_dir=d).location * Box(80, 80, 40) for d, at in flats] + [letter(c, d, R) for c, d in letters]
    return min([a.distance_to(b) for i, a in enumerate(holes) for b in holes[i + 1:]] + [a.distance_to(b) for a in holes for b in out])


MIN_WALL = {"peg": (M.PEG_W - M.SLIT) / 2, "link": M.BAR_W, **{n: ball_wall(n) for n in NAMES if n not in ("peg", "link")}}


def printed():
    """every part as it stands on the bed; and the height of each ball's middle above the bed"""
    B = {"hydrogen": hydrogen(), "oxygen_water": oxygen_water(), "oxygen_double": oxygen_double(), "carbon_four": carbon_four(), "carbon_double": carbon_double()}
    return {**{n: Pos(0, 0, z) * s for n, (s, z) in B.items()}, "peg": peg(), "link": link()}, {n: z for n, (s, z) in B.items()}


def dump(name, data):
    with open(os.path.join(HERE, name + ".json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def main():
    import trimesh
    P, Z = printed()
    P = {n: P[n] for n in NAMES}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    bbox = {}
    for n, s in P.items():
        m = trimesh.load(export_part(s, os.path.join(HERE, "out"), n), force="mesh")
        bbox[n] = [round(float(x), 1) for x in m.bounds[1] - m.bounds[0]]
    p0 = {k: v["value"] for k, v in {**M.INPUTS, **M.ASSUMPTIONS}.items()}
    H = M.homes(p0, 20261126)
    q = lambda k: [round(sorted(o[k] for o in H)[int(x * (len(H) - 1))], 1) for x in (.05, .5, .95)]
    big = M.bigger()
    orc = {"water_deg": chk["water_deg"], "co2_deg": chk["co2_deg"], "methane_deg": round(M.METHANE_DEG, 1), "corner_deg": 90,
           "water_outside_corner_mm": round(M.offset(p0, M.WATER_DEG, M.ARM_W, 90), 1), "water_outside_corner_homes_mm": q("w"),
           "co2_beside_edge_homes_mm": q("c"), "water_outside_cm": round(M.offset(p0, M.WATER_DEG, M.ARM_W, 90) / 10), "ball_smallest_mm": round(2 * M.R_H), "atoms_in_water": 3, "atoms_in_carbon_dioxide": 3, "atoms_in_methane": 5,
           "hydrogens_that_touch_the_table": sum(1 for z in chk["lowest_points_methane_mm"][1:] if z - min(chk["lowest_points_methane_mm"]) < 0.02), "methane_tall_mm": chk["methane_tall_mm"],
           "arms_mm": {"water": M.ARM_W, "carbon_dioxide": M.ARM_C, "methane": M.ARM_M},
           "million_times_bigger": [round(b) for b in big], "million_times_bigger_at_least": 100 * math.floor(min(big) / 100),
           "letter_tops_above_flat_side_mm": {"water": [LEVEL + M.R_O - PAD, LEVEL + M.R_H - PAD], "carbon_dioxide": [LEVEL + M.R_C - PAD, LEVEL + M.R_O - PAD]},
           "homes_all_joints_and_shapes_pct": round(100 * sum(o["seen"] for o in H) / len(H), 1),
           "push_peg_homes_N": q("push"), "pull_peg_homes_N": q("hold"), "push_link_homes_N": q("push2"), "pull_link_homes_N": q("hold2"),
           "pieces": sum(v[1] for v in NAMES.values()), "balls": 9, "pegs": 4, "links": 2,
           "ball_across_mm": chk["ball_across_mm"], "peg_long_mm": round(M.PEG_L),
           "eye": "straight above the paper, which lies on top of the balls; the height does not matter"}
    print(json.dumps(orc))
    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    v0 = side_up(UP)[1]
    for n, R in (("hydrogen", M.R_H), ("oxygen_double", M.R_O)):
        c = Vector(0, 0, Z[n])
        f(n, "middle", c, "middle of the ball")
        f(n, "hole" if n == "hydrogen" else "slot", c + UP * R, "mouth of the " + ("square hole" if n == "hydrogen" else "slot"))
        f(n, "letter", c + v0 * (R - PAD), "letter; up when the molecule lies on the table")
        f(n, "flat_side", c - v0 * LEVEL, "flat side opposite the letter: the molecule lies on it")
    for n, R, dirs, w in (("oxygen_water", M.R_O, WATER_DIRS, "hole"), ("carbon_double", M.R_C, CO2_DIRS, "slot"), ("carbon_four", M.R_C, METHANE_DIRS, "hole")):
        c = Vector(0, 0, Z[n])
        f(n, "middle", c, "middle of the ball")
        for i, d in enumerate(dirs, 1):
            f(n, f"{w}_{i}", c + d * R, f"mouth of {w} {i}")
        if n == "carbon_four":
            for i, a in enumerate((60, 180, 300), 1):
                f(n, f"letter_{i}", c + aim(a, 8) * (R - PAD), "letter C")
        else:
            f(n, "letter", c + UP * (R - PAD), "letter, top")
            f(n, "flat_side", (0, 0, 0), "flat side: the molecule lies on it")
    for n, th, w in (("peg", M.PEG_T, M.BULGE), ("link", M.LINK_T, M.LINK_BULGE)):
        f(n, "middle", (0, 0, th), "middle, top side: hold it here")
        for s, a in ((-1, "left"), (1, "right")):
            f(n, f"tip_{a}", (s * M.PEG_L / 2, 0, th / 2), "tip")
            f(n, f"bump_{a}", (s * (M.PEG_L / 2 - M.BUMP - BUMP_FLAT / 2), w / 2, th / 2), "bump that grips in the hole")
    f("peg", "slit", (M.PEG_L / 2 - M.SLIT_L / 2, 0, M.PEG_T), "slit: the two halves spring together")
    f("link", "bar", (M.PEG_L / 4, M.LINK_W / 2 - M.BAR_W / 2, M.LINK_T), "one of the two bars")
    pp, rows = [], {}
    for n, (nm, qty, role, face) in NAMES.items():
        pp.append({"id": n, "name": nm, "qty": qty, "bbox_mm": bbox[n], "min_wall_mm": round(MIN_WALL[n], 2),
                   "role": role, "load_path": n in ("peg", "link"), "small": False, "marks": MARKS.get(n, []), "print_face": face})
        rows[n] = [nm, str(qty), face]
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        dump(n, d)


if __name__ == "__main__":
    main()
