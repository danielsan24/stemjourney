#!/usr/bin/env python3
"""PL+1 Stars on the Ceiling: star box and cap, parametric parts (build123d).

Star box: one piece, open below. A thin square star plate on four walls. Two walls reach down to the table; the other two end
GAP above it, so that a phone lying on the table, torch up, slides under them. The two long walls run on past the box as feet,
because the corner over the phone has no leg. Cap: one flat round disc with a small hole in the middle of a funnel; it is taped over the torch.
Star box, thick plate: the same box with 1.2 mm of plastic round every hole and between the holes of the ring, an optional reprint. All print flat, the box with its star plate on the bed, so every light hole is an upright hole and nothing is bridged.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-046): no
outside geometry; star positions from Wikidata, CC0-1.0, see STARS.
Run:  .venv/bin/python experiments/PL+1/cad/pl_plus_1.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, RectangleRounded, Rot, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm); the box is drawn as it stands on the table, z up ----------------
PLA = 1.24                # g/cm3
UP = (Align.CENTER, Align.CENTER, Align.MIN)
INNER = 84.0              # inside of the box
WALL = 1.2
OUT = INNER / 2 + WALL    # half the outside
CORNER_R = 3.0            # upright corners, outside
PLATE_Z = 78.0            # table to the outer face of the star plate
PLATE_T = 1.2
GAP = 20.0                # free height for the phone under the two short walls: free clearance, see PHONE_* below
FOOT_L = 26.0             # the feet reach this far past the box
FOOT_T = 2.4              # thickness of a foot: the wall and as much again outside
FOOT_TIP = 6.0            # height of a foot at its end
FOOT_X0 = 30.0            # the foot starts here, in a point
FOOT_RISE = 1.1           # up per 1 out: 42 degrees from upright when printed
# light holes
HOLE_D = 1.6              # star hole; free: only light goes through
CAP_HOLE_D = 1.6          # hole of the cap; free: only light goes through
SKIN = 0.8                # plastic left round every light hole
SKIN_THICK = PLATE_T      # the optional thick star box: no thin spots
RING_PITCH_THICK = 2.8    # and its ring: 1.2 mm of plastic between two neighbours
RELIEF_CONE = 1.0         # the plate gets thinner round a hole, at 45 degrees or flatter
RELIEF_D = 5.0            # width of the thin spot round a star hole, at the skin
RING_PITCH = 2.6          # middle to middle of two neighbours of the ring
RING_RELIEF_D = 11.0
RING_AT = (0.0, -13.0)
PLOUGH_LONG = 40.0        # first to last star of the Plough on the plate
PLOUGH_AT = (0.0, 7.0)    # middle of the Plough's outline
# cap
CAP_D, CAP_T = 44.0, 2.0
FUNNEL_SLOPE = 1.0        # 45 degrees: no slanting ray to a star hole is cut off
EDGE = 0.4                # first-layer chamfer of the cap
# household: a phone with its case (assumed, not measured)
PHONE_T = (7.0, 13.0)     # thickness with or without a case
BUMP = (0.0, 4.0)         # camera bump on top of it
PHONE_W = (64.0, 80.0)
TORCH_SIDE = (10.0, 40.0)  # torch to the nearer long edge
TORCH_TOP = (10.0, 38.0)  # torch to the top edge
# source: Wikidata, right ascension (P6257) and declination (P6258), degrees, J2000, of seven items; author: Wikidata contributors;
# licence: CC0-1.0; read 2026-12-29. Adapted: positions projected to a flat plane, turned and scaled to place the seven star holes.
# Dubhe https://www.wikidata.org/wiki/Q13084        Merak https://www.wikidata.org/wiki/Q13096    Phecda https://www.wikidata.org/wiki/Q13099
# Megrez https://www.wikidata.org/wiki/Q850779      Alioth https://www.wikidata.org/wiki/Q13091   Mizar https://www.wikidata.org/wiki/Q66477109
# Alkaid https://www.wikidata.org/wiki/Q13093
STARS = {"Dubhe": (165.931965, 61.751035), "Merak": (165.460332, 56.382434), "Phecda": (178.457697, 53.694760),
         "Megrez": (183.856503, 57.032615), "Alioth": (193.507290, 55.959823), "Mizar": (200.981419, 54.925352),
         "Alkaid": (206.885157, 49.313267)}

_spec = importlib.util.spec_from_file_location("pl_plus_1_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)


def sky_flat():
    """the seven stars on a flat plane that touches the sky in their middle, in degrees-like units: x to the east, y to the north"""
    v = {n: (math.cos(math.radians(d)) * math.cos(math.radians(r)), math.cos(math.radians(d)) * math.sin(math.radians(r)), math.sin(math.radians(d)))
         for n, (r, d) in STARS.items()}
    m = [sum(p[i] for p in v.values()) for i in range(3)]
    k = math.sqrt(sum(c * c for c in m))
    m = [c / k for c in m]
    h = math.hypot(m[0], m[1])
    e = (-m[1] / h, m[0] / h, 0.0)
    n = (-m[2] * m[0] / h, -m[2] * m[1] / h, h)
    dot = lambda a, b: sum(p * q for p, q in zip(a, b))
    return {s: (dot(p, e) / dot(p, m), dot(p, n) / dot(p, m)) for s, p in v.items()}


def plough():
    """holes in the plate, x and y as seen from above. The sky is seen from below, with east on the left, so east lies at +x here"""
    f = sky_flat()
    a, b = f["Dubhe"], f["Alkaid"]
    # turned a little, so that bowl and handle lie level; never mirrored
    t = -math.atan2(b[1] - f["Merak"][1], b[0] - f["Merak"][0])
    q = {s: (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)) for s, (x, y) in f.items()}
    k = PLOUGH_LONG / math.dist(a, b)
    xs, ys = [p[0] for p in q.values()], [p[1] for p in q.values()]
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return {s: ((x - cx) * k + PLOUGH_AT[0], (y - cy) * k + PLOUGH_AT[1]) for s, (x, y) in q.items()}


def ring(pitch=RING_PITCH):
    return [RING_AT] + [(RING_AT[0] + pitch * math.cos(math.pi / 3 * i), RING_AT[1] + pitch * math.sin(math.pi / 3 * i)) for i in range(6)]


def foot():
    """in the plane of the wall at y = -OUT, running out to +x"""
    x1 = OUT + FOOT_L
    pts = [(FOOT_X0, 0), (x1 - 2, 0), (x1, 2), (x1, FOOT_TIP), (FOOT_X0, FOOT_TIP + FOOT_RISE * (x1 - FOOT_X0))]
    return Pos(0, WALL - OUT, 0) * extrude(Plane.XZ * Polygon(*pts, align=None), FOOT_T)


def star_box(skin=SKIN, pitch=RING_PITCH):
    b = extrude(RectangleRounded(2 * OUT, 2 * OUT, CORNER_R), PLATE_Z) - Pos(0, 0, -1) * extrude(RectangleRounded(INNER, INNER, CORNER_R - WALL), PLATE_Z - PLATE_T + 1)
    # the two short walls: everything beyond the two long ones is cut away up to GAP
    b -= Pos(200 - OUT + CORNER_R, 200 - OUT + CORNER_R, -1) * Box(400, 400, GAP + 1, align=UP)
    f = foot()
    b += f + f.mirror(Plane((0, 0, 0), x_dir=(0, 0, 1), z_dir=(1, -1, 0)))
    zi, zs = PLATE_Z - PLATE_T, PLATE_Z - skin
    rel = lambda x, y, d: Pos(x, y, zi) * Cone(d / 2 + RELIEF_CONE * (zs - zi), d / 2, zs - zi, align=UP)
    if zs > zi:
        for x, y in plough().values():
            b -= rel(x, y, RELIEF_D)
        b -= rel(*RING_AT, RING_RELIEF_D)
    for x, y in list(plough().values()) + ring(pitch):
        b -= Pos(x, y, zi - 1) * Cylinder(HOLE_D / 2, PLATE_T + 2, align=UP)
    return b


def cap():
    r = CAP_D / 2
    c = Cone(r - EDGE, r, EDGE, align=UP) + Pos(0, 0, EDGE) * Cylinder(r, CAP_T - EDGE, align=UP)
    h = CAP_T - SKIN
    c -= Pos(0, 0, SKIN) * Cone(CAP_HOLE_D / 2, CAP_HOLE_D / 2 + FUNNEL_SLOPE * h, h, align=UP)
    return c - Pos(0, 0, -1) * Cylinder(CAP_HOLE_D / 2, CAP_T + 2, align=UP)


def for_print(b):
    """star plate on the bed"""
    return Pos(0, 0, PLATE_Z) * Rot(180, 0, 0) * b


def _vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def assembly_checks(B, C, T):
    out, H = {}, list(plough().values()) + ring()
    # 1 every light hole is open; solid between neighbours; the ring and the Plough stay apart
    for x, y in H:
        assert all(not B.is_inside((x, y, PLATE_Z - t)) for t in (0.1, 0.5, 1.1))
        assert B.is_inside((x + HOLE_D / 2 + 0.3, y, PLATE_Z - 0.4)) or math.dist((x, y), RING_AT) < 4
    assert all(not C.is_inside((0, 0, z)) for z in (0.1, SKIN / 2, CAP_T - 0.1)) and C.is_inside((CAP_HOLE_D / 2 + 0.3, 0, SKIN / 2))
    gaps = sorted(math.dist(a, b) for i, a in enumerate(H) for b in H[:i])
    out["holes"] = len(H)
    out["web_in_ring_mm"] = round(gaps[0] - HOLE_D, 2)
    pl = list(plough().values())
    out["closest_plough_stars_mm"] = round(min(math.dist(a, b) for i, a in enumerate(pl) for b in pl[:i]), 2)
    out["ring_to_plough_mm"] = round(min(math.dist(a, b) for a in pl for b in ring()), 2)
    out["furthest_hole_mm"] = round(max(math.hypot(*a) for a in H), 2)
    assert out["web_in_ring_mm"] >= 0.95 and out["closest_plough_stars_mm"] > 6 and out["ring_to_plough_mm"] > 10
    # 2 the true shape: angles between stars in the sky against lengths on the plate; not mirrored for a viewer below
    f, q = sky_flat(), plough()
    k = math.dist(q["Dubhe"], q["Alkaid"]) / math.dist(f["Dubhe"], f["Alkaid"])
    assert all(abs(math.dist(q[a], q[b]) - k * math.dist(f[a], f[b])) < 1e-6 for a in q for b in q)
    crs = lambda g: (g["Merak"][0] - g["Dubhe"][0]) * (g["Alkaid"][1] - g["Dubhe"][1]) - (g["Merak"][1] - g["Dubhe"][1]) * (g["Alkaid"][0] - g["Dubhe"][0])
    assert crs(f) * crs(q) > 0
    out["plough_stars_mm"] = {s: [round(c, 2) for c in p] for s, p in q.items()}
    # 3 posed with phones: smallest and largest, torch near a corner and in the middle; nothing touches; torch under the middle of the box
    n, low = 0, 99.0
    for t in PHONE_T:
        for w in PHONE_W:
            for side in (TORCH_SIDE[0], min(TORCH_SIDE[1], w / 2)):
                for top in TORCH_TOP:
                    for bump in BUMP:
                        ph = Pos(-side, -top, 0) * Box(w, 160, t, align=(Align.MIN,) * 3)
                        if bump:
                            ph += Pos(0, 0, t) * Cylinder(9.0, bump, align=UP)
                        lid = Pos(0, 0, t + bump) * C
                        assert _vol(ph & B) < 1e-3, (t, w, side, top)
                        assert _vol(lid & B) < 1e-3
                        n += 1
                        low = min(low, GAP - (t + bump + CAP_T))
    out["phones_posed"], out["clearance_over_thickest_phone_with_bump_and_cap_mm"] = n, round(low, 2)
    assert low >= 0.95
    # 3b the same phones mirrored, the torch near the other long edge: under the first short wall the wide side meets a long wall when it is
    # wider than half the box; turned and slid in under the other short wall every one of them fits
    n, first = 0, 0
    for t in PHONE_T:
        for w in PHONE_W:
            for side in (TORCH_SIDE[0], min(TORCH_SIDE[1], w / 2)):
                for top in TORCH_TOP:
                    for bump in BUMP:
                        ph = Pos(side - w, -top, 0) * Box(w, 160, t, align=(Align.MIN,) * 3)
                        if bump:
                            ph += Pos(0, 0, t) * Cylinder(9.0, bump, align=UP)
                        lid = Pos(0, 0, t + bump) * C
                        fits = _vol(ph & B) < 1e-3
                        assert fits == (w - side <= INNER / 2), (t, w, side, top)
                        assert _vol((Rot(0, 0, -90) * ph) & B) < 1e-3 and _vol(lid & B) < 1e-3, (t, w, side, top)
                        n, first = n + 1, first + fits
    out["mirrored_phones_posed"] = {"phones": n, "fit_under_first_short_wall": first, "fit_under_other_short_wall": n}
    # 4 it stands: three points on the table, and the weight well inside them
    bb = B.bounding_box()
    c = B.center()
    xr, yr = OUT + FOOT_L - 2, WALL - OUT - FOOT_T / 2
    margin = (xr + yr - (c.X + c.Y)) / math.sqrt(2)
    m = B.volume * PLA / 1000
    out["box_g_solid"], out["cap_g_solid"] = round(m, 1), round(C.volume * PLA / 1000, 1)
    out["weight_inside_edge_mm"] = round(margin, 1)
    out["tips_at_deg"] = round(math.degrees(math.atan(margin / c.Z)), 1)
    out["push_at_top_that_tips_it_N"] = round(m / 1000 * 9.81 * margin / PLATE_Z, 2)
    assert abs(bb.min.Z) < 1e-6 and margin >= 12 and out["tips_at_deg"] >= 15
    # 5 light path: a straight line from the torch to every hole is free of the cap's funnel; and light that leaks under the short walls stays low
    z_t = PHONE_T[0] + 1
    out["steepest_ray_deg"] = round(math.degrees(math.atan(out["furthest_hole_mm"] / (PLATE_Z - PHONE_T[1] - BUMP[1] - CAP_T))), 1)
    assert out["steepest_ray_deg"] < 45
    out["light_leaks_up_to_deg_above_level"] = round(math.degrees(math.atan((GAP - z_t) / (INNER / 2))), 1)
    # 6 sizes
    assert T.is_inside((RELIEF_D / 2 + plough()["Dubhe"][0] - 0.3, plough()["Dubhe"][1], PLATE_Z - 1.1)) and T.bounding_box().size == B.bounding_box().size
    HT = pl + ring(RING_PITCH_THICK)
    assert all(not T.is_inside((x, y, PLATE_Z - t)) for x, y in HT for t in (0.1, 0.6, 1.1))
    out["web_in_ring_thick_box_mm"] = round(min(math.dist(a, b) for i, a in enumerate(HT) for b in HT[:i]) - HOLE_D, 2)
    assert out["web_in_ring_thick_box_mm"] >= WALL
    for nme, p in (("star_box", B), ("cap", C)):
        s = p.bounding_box().size
        out[nme + "_size_mm"] = [round(v, 1) for v in (s.X, s.Y, s.Z)]
        assert max(s.X, s.Y, s.Z) <= 170 and sorted((s.X, s.Y, s.Z))[1] >= 30
    # 7 paper on two heights and ceiling: how much bigger the picture is
    d = PLATE_Z - MODEL.base()["led_z"]
    out["plough_on_ceiling_cm"] = [round(PLOUGH_LONG * (1000 * D + d) / d / 10) for D in MODEL.ASSUMPTIONS["ceiling"]["range"]]
    return out


def main():
    import trimesh
    B, C, T = star_box(), cap(), star_box(SKIN_THICK, RING_PITCH_THICK)
    assert all(len(x.solids()) == 1 for x in (B, C, T))
    chk = assembly_checks(B, C, T)
    P = {"star_box": for_print(B), "cap": C, "star_box_thick": for_print(T)}
    out, bbox = os.path.join(HERE, "out"), {}
    for n, p in P.items():
        m = trimesh.load(export_part(p, out, n), force="mesh")
        assert m.is_watertight
        bbox[n] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    cad = {"hole": HOLE_D, "cap_hole": CAP_HOLE_D, "pitch": RING_PITCH, "skin": SKIN, "plate_z": PLATE_Z, "far_star": chk["furthest_hole_mm"]}
    assert MODEL.WAYS["thick star box: 1.2 mm of plastic at every hole"] == {"plate_skin": SKIN_THICK, "pitch": RING_PITCH_THICK}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 0.05}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"

    h, half, paper = MODEL.homes(), MODEL.homes("a room that is only half dark (0.5 to 3 lx)"), MODEL.homes("that same room, a white paper 30 cm above the box")
    small = MODEL.homes("phones with a very small torch, 2 to 2.6 mm")
    scrap = MODEL.homes("small torch under a scrap of thin white paper, dots caught on a white paper 30 cm above the box")
    thick = MODEL.homes("thick star box: 1.2 mm of plastic at every hole")
    r1 = lambda t: [round(x, 1) for x in t]
    pc = lambda x: round(100 * x)
    orc = {"ring_dots": len(ring()), "plough_stars": len(STARS),
           "homes_smudge_pct": pc(h["smudge"]), "homes_seven_pct": pc(h["seven"]), "homes_change_seen_pct": pc(h["both"]), "homes_whole_plough_pct": pc(h["all_stars"]),
           "homes_thick_box_change_seen_pct": pc(thick["both"]), "homes_thick_box_whole_plough_pct": pc(thick["all_stars"]),
           "homes_half_dark_pct": pc(half["both"]), "homes_half_dark_paper_pct": pc(paper["both"]), "homes_small_torch_pct": pc(small["both"]),
           "homes_small_torch_scrap_pct": pc(scrap["both"]), "light_cap_over_no_cap": round(MODEL.RESULTS["lux_cap"][1](MODEL.base()) / MODEL.RESULTS["lux_bare"][1](MODEL.base()), 2),
           "holes": len(STARS) + len(ring()), "star_cap_middle_cm": round(h["star_cap"][1], 1), "star_no_cap_middle_cm": round(h["star_bare"][1], 1),
           "star_no_cap_cm": r1(h["star_bare"]), "star_cap_cm": r1(h["star_cap"]), "narrower_times": r1(h["ratio"]), "light_cap_lx": [round(x, 2) for x in h["lux_cap"]],
           "paper_10cm_mm": r1(h["p10"]), "paper_30cm_mm": r1(h["p30"]), "paper_grows_pct": pc(h["paper_grows"]),
           "plough_on_ceiling_cm": chk["plough_on_ceiling_cm"], "torch_minutes_max": 5,
           "phone_and_case_mm_max": PHONE_T[1], "phone_gap_mm": GAP}
    print(json.dumps(chk, indent=1)); print(json.dumps(orc, indent=1))
    assert orc["homes_change_seen_pct"] >= 90

    feats = []

    def f(part, name, xyz, face):
        x, y, z = xyz
        if part == "star_box":           # part coordinates are those of the file: star plate down
            y, z = -y, PLATE_Z - z
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in (x, y, z)], "face": face})
    for s, (x, y) in plough().items():
        f("star_box", "star_" + s.lower(), (x, y, PLATE_Z), f"hole of {s}, outside")
    for i, (x, y) in enumerate(ring()):
        f("star_box", f"ring_{i}", (x, y, PLATE_Z), "middle hole of the ring" if i == 0 else "hole of the ring")
    f("star_box", "plate_middle", (0, 0, PLATE_Z), "middle of the star plate, outside: the torch goes under here")
    f("star_box", "short_wall_x", (OUT, 0, GAP), "lower edge of a short wall: the phone slides in under it")
    f("star_box", "short_wall_y", (0, OUT, GAP), "lower edge of the other short wall")
    f("star_box", "open_corner", (OUT, OUT, GAP), "the corner without a leg: it stands over the phone")
    f("star_box", "long_wall_x", (-OUT, 0, PLATE_Z / 2), "middle of a long wall, outside: hold here")
    f("star_box", "long_wall_y", (0, -OUT, PLATE_Z / 2), "middle of the other long wall, outside: hold here")
    f("star_box", "foot_x", (OUT + FOOT_L, -OUT, 0), "end of a foot, on the table")
    f("star_box", "foot_y", (-OUT, OUT + FOOT_L, 0), "end of the other foot, on the table")
    f("cap", "hole", (0, 0, CAP_T), "small hole at the bottom of the funnel; funnel side up, away from the torch")
    f("cap", "underside", (0, 0, 0), "flat side: lies on the phone, over the torch")
    f("cap", "rim_left", (-CAP_D / 2, 0, CAP_T), "rim: a strip of tape goes over it")
    f("cap", "rim_right", (CAP_D / 2, 0, CAP_T), "rim: a strip of tape goes over it")

    def pj(i, name, wall, role, face, qty=1):
        return {"id": i, "name": name, "qty": qty, "bbox_mm": bbox[i], "min_wall_mm": wall, "role": role, "load_path": False, "small": False, "marks": [], "print_face": face}
    pp = [pj("star_box", "star box", SKIN, "stands over the phone's torch; light comes out of its 14 holes only", "star plate on the bed, open side and feet up: upside down"),
          pj("cap", "cap", SKIN, "covers the torch except for one small hole", "flat side on the bed, funnel up: as in use"),
          dict(pj("star_box_thick", "thick star box", WALL, "optional reprint of the star box, only if its thin spots tear or come out with gaps", "star plate on the bed, open side and feet up: upside down", 0), variant=True)]
    rows = {p["id"]: [p["name"], str(p["qty"]), p["print_face"]] for p in pp}
    for n, d in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, n + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
