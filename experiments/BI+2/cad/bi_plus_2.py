#!/usr/bin/env python3
"""BI+2 The Bottle That Breathes: parametric parts (build123d).

Three parts. The windpipe goes in through the cut end of a drinks bottle, stem first: its cone closes the bottle's neck from inside,
the nut on the stem pulls it tight from outside. Two film lungs hang on its two branches. The handle holds the middle of the loose
film sheet that closes the cut end: the film goes over the handle's head and a rubber band holds it under the head, so the film is
never pierced and the handle cannot pull out. The length of the handle's shaft sets how far the sheet starts pushed in.

Original design, Apache-2.0 (The StemJourney contributors). Redesign from concept (CAND-316): no outside geometry.
Run:  .venv/bin/python experiments/BI+2/cad/bi_plus_2.py
Writes out/*.stl, *.3mf, preview/*.png, parts.json, features.json, oracle.json, notes_rows.json, assembly_checks.json.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Align, Axis, Compound, Cone, Cylinder, Helix, Plane, Polygon, Pos, chamfer, extrude, fillet, loft, sweep

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402

# ---------------- parameters (mm) ----------------
TOL = 0.15                # machine-to-machine variation
EDGE = 0.4                # first-layer chamfer
# bought: the bottle. Neck bore of a 28 mm drinks bottle 21.74 mm, thread base 24.20 mm:
# source: BOSL2, bottlecaps.scad (pco1881_neck); author: Revar Desmera and BOSL2 contributors (Copyright (c) 2017-2019 Revar Desmera);
# licence: BSD 2-Clause; URL: https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad; adapted: two nominal neck figures only
# (bore 21.74 mm, thread base 24.20 mm), no code or geometry copied; read for FL-1 (experiments/FL-1/cad/fl_1.py). Everything else about the bottle: assumed, not measured.
NECK_BORE = (21.0, 25.0)        # allowed bore
NECK_NOM = 21.74
NECK_RIM_OD = 24.2              # outside of the rim, smallest
NECK_LEN = (12.0, 24.0)         # from the rim to where the bore begins to widen
BOTTLE_R = (30.0, 35.0)
CUT_BELOW_RING = 150.0          # the grown-up's cut, below the ring under the neck's thread
# windpipe, from the feet up
SPIG_OFF = 10.5                 # each branch, from the middle
SPIG_D, LIP_D = 11.4, 13.0      # under the rubber band; lip that keeps the band on
LIP_H, SPIG_H = 1.6, 12.0
SPIG_BORE = 8.0
FORK_H = 12.0                   # the two branches run together
TRUNK_D, TRUNK_H = 16.0, 1.6
CONE_D, CONE_TOP_D, CONE_H = 27.0, 19.0, 8.5
SLOPE = 43.0                    # degrees from the axis: flares that hang over
FLARE_H = (CONE_D - TRUNK_D) / 2 / math.tan(math.radians(SLOPE))
BORE = 9.0
STEM_L = 34.0
# thread between stem and nut
THREAD_D, PITCH = 16.0, 4.0
THREAD_DEEP, CREST = 1.2, 0.8
FLANK = 42.0                    # degrees from the axis: no overhang over 45
THREAD_CLEAR = 0.5              # free fit, on the diameter
THREAD_AX = 0.4                 # and along the axis, each side
EMBED = 0.3
JOIN = 0.1                      # overlap of the bores where they meet (a clean cut; no effect on a fit)
# nut
NUT_R, NUT_WAVE, NUT_N, NUT_H = 17.4, 0.8, 10, 10.0
LEAD_IN = 1.2
LEAD_ANGLE = 37.0               # degrees from the axis
# handle, from the grip up
GRIP_H = 6.0
SHAFT_D = 13.0
UP = 32.0                       # how far in the film leaves the shaft when the grip's top is level with the bottle's edge
BAND_ZONE = 6.0                 # room for the rubber band under the head
HEAD_D, HEAD_H, HEAD_ROUND = 24.0, 4.0, 2.5
SHAFT_L = UP + BAND_ZONE
HEAD_FLARE = (HEAD_D - SHAFT_D) / 2 / math.tan(math.radians(SLOPE))
# film, cut by the grown-up
LEG = 90.0                      # each lung: the bag's corner, 9 cm along both edges
SHEET = 200.0                   # square sheet
PLA = 1.24

_spec = importlib.util.spec_from_file_location("bi_plus_2_model", os.path.join(HERE, "..", "model.py"))
MODEL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MODEL)

B = (Align.CENTER, Align.CENTER, Align.MIN)
TAN = math.tan(math.radians(FLANK))
Z_FORK = SPIG_H
Z_TRUNK = Z_FORK + FORK_H
Z_FLARE = Z_TRUNK + TRUNK_H
Z_CONE = Z_FLARE + FLARE_H
Z_STEM = Z_CONE + CONE_H
PIPE_H = Z_STEM + STEM_L
HANDLE_H = GRIP_H + SHAFT_L + HEAD_FLARE + HEAD_H
R_OUT, R_CORE = THREAD_D / 2, THREAD_D / 2 - THREAD_DEEP
NUT_BORE_R = R_OUT + THREAD_CLEAR / 2
NUT_CREST_R = R_CORE + THREAD_CLEAR / 2


def cyl(d, h, z=0.0, x=0.0):
    return Pos(x, 0, z) * Cylinder(d / 2, h, align=B)


def con(d0, d1, h, z=0.0, x=0.0):
    return Pos(x, 0, z) * Cone(d0 / 2, d1 / 2, h, align=B)


def stem_ridge_rz(embed=0.0):
    """outside thread, axial section (r, z), its lowest point at z = 0"""
    dz, e = THREAD_DEEP / TAN, embed / TAN
    return [(R_CORE - embed, -e), (R_OUT, dz), (R_OUT, dz + CREST), (R_CORE - embed, 2 * dz + CREST + e)]


def nut_ridge_rz(embed=0.0):
    """inside thread: fills the stem's groove less the clearance; z measured from the same point as the stem's ridge"""
    dz = THREAD_DEEP / TAN
    lo = lambda r: dz + CREST + (R_OUT - r) / TAN + THREAD_AX        # upper flank of the ridge below
    hi = lambda r: PITCH + dz - (R_OUT - r) / TAN - THREAD_AX        # lower flank of the ridge above
    a, b = NUT_BORE_R + embed, NUT_CREST_R
    return [(a, lo(a)), (b, lo(b)), (b, hi(b)), (a, hi(a))]


def ridge(rz, r, length):
    prof = Plane.XZ * Polygon(*rz, align=None)
    return sweep(prof, path=Helix(PITCH, length, r), is_frenet=True)


def windpipe():
    body = None
    for s in (-1, 1):
        x = s * SPIG_OFF
        leg = con(LIP_D - 2 * EDGE, LIP_D, EDGE, 0, x) + cyl(LIP_D, LIP_H - EDGE, EDGE, x)
        step = (LIP_D - SPIG_D) / 2
        leg += cyl(SPIG_D, SPIG_H - LIP_H, LIP_H, x) + con(SPIG_D, LIP_D, step, SPIG_H - step, x)
        leg += loft([Plane.XY.offset(Z_FORK) * Pos(x, 0) * _disc(LIP_D), Plane.XY.offset(Z_TRUNK) * _disc(TRUNK_D)])
        body = leg if body is None else body + leg
    body += cyl(TRUNK_D, TRUNK_H, Z_TRUNK) + con(TRUNK_D, CONE_D, FLARE_H, Z_FLARE) + con(CONE_D, CONE_TOP_D, CONE_H, Z_CONE)
    body += cyl(2 * R_CORE, STEM_L, Z_STEM)
    thread = Pos(0, 0, Z_STEM - 1.0) * ridge(stem_ridge_rz(EMBED), R_CORE, STEM_L + 1.0 - 4.0)
    body += thread
    keep = cyl(80, Z_STEM + STEM_L - LEAD_IN * 1.5) + con(THREAD_D + 0.6, THREAD_D - 2 * LEAD_IN, LEAD_IN * 1.5, PIPE_H - LEAD_IN * 1.5)
    body = body & keep
    # the way for the air, one cutter: two branch bores, two slanting bores, the stem's bore
    cut = cyl(BORE, STEM_L + Z_STEM - Z_TRUNK + 2, Z_TRUNK - JOIN)
    for s in (-1, 1):
        x = s * SPIG_OFF
        cut += cyl(SPIG_BORE, Z_FORK + 1 + JOIN, -1, x) + con(SPIG_BORE + 2 * EDGE, SPIG_BORE, EDGE, 0, x)
        cut += loft([Plane.XY.offset(Z_FORK) * Pos(x, 0) * _disc(SPIG_BORE - JOIN), Plane.XY.offset(Z_TRUNK) * _disc(BORE - JOIN)])
    return body - cut


def _disc(d):
    from build123d import Circle
    return Circle(d / 2)


def lobed(r, wave, n, h):
    pts = []
    for i in range(240):
        a = 2 * math.pi * i / 240
        q = r + wave * math.cos(n * a)
        pts.append((q * math.cos(a), q * math.sin(a)))
    p = extrude(Polygon(*pts, align=None), h)
    env = con(2 * (r + wave - EDGE), 2 * (r + wave), EDGE) + cyl(2 * (r + wave), h - 2 * EDGE, EDGE) + con(2 * (r + wave), 2 * (r + wave - EDGE), EDGE, h - EDGE)
    return p & env


def nut():
    # thread joined to a tall ring first, then trimmed to the nut's outside: joining a trimmed thread loses it without an error
    tall = Pos(0, 0, -3 * PITCH) * (cyl(2 * (NUT_R + NUT_WAVE + 1), NUT_H + 6 * PITCH) - cyl(2 * NUT_BORE_R, NUT_H + 8 * PITCH, -PITCH))
    tall += Pos(0, 0, -PITCH) * ridge(nut_ridge_rz(EMBED), NUT_BORE_R, NUT_H + 2 * PITCH)
    body = tall & lobed(NUT_R, NUT_WAVE, NUT_N, NUT_H)
    w, tip = 2 * (NUT_BORE_R + EDGE), 2 * (NUT_CREST_R - EDGE)       # the cone runs on past the thread's crest: a clean cut
    lead = con(w, tip, (w - tip) / 2 / math.tan(math.radians(LEAD_ANGLE)))
    return body - lead - Pos(0, 0, NUT_H) * lead.mirror(Plane.XY)


def handle():
    p = lobed(NUT_R, NUT_WAVE, NUT_N, GRIP_H) + cyl(SHAFT_D, SHAFT_L, GRIP_H)
    z = GRIP_H + SHAFT_L
    head = con(SHAFT_D, HEAD_D, HEAD_FLARE, z) + cyl(HEAD_D, HEAD_H, z + HEAD_FLARE)
    p += head
    return fillet(p.edges().group_by(Axis.Z)[-1], HEAD_ROUND)


def _vol(s):
    return 0.0 if s is None else (s.volume if hasattr(s, "volume") else sum(x.volume for x in s))


def contact(bore):
    """height on the windpipe where the cone meets a neck of this bore"""
    return Z_CONE + (CONE_D - bore) / 2 / ((CONE_D - CONE_TOP_D) / 2 / CONE_H)


def bottle(r, neck_len, bore, half_angle=30.0, wall=1.0):
    """bottle, neck up, z = 0 where the bore begins to widen: neck, cone shoulder, body down to the cut"""
    sh = (r - bore / 2) / math.tan(math.radians(half_angle))
    ro = bore / 2 + wall
    out = cyl(2 * ro, neck_len) + Pos(0, 0, -sh) * Cone(r + wall, ro, sh, align=B) + Pos(0, 0, -CUT_BELOW_RING) * Cylinder(r + wall, CUT_BELOW_RING - sh, align=B)
    ins = cyl(bore, neck_len + 1, -0.01) + Pos(0, 0, -sh) * Cone(r, bore / 2, sh, align=B) + Pos(0, 0, -CUT_BELOW_RING - 1) * Cylinder(r, CUT_BELOW_RING + 1 - sh, align=B)
    return out - ins


def assembly_checks(P):
    out = {}
    w, n, h = P["windpipe"], P["nut"], P["handle"]
    # 1. thread: the axial sections of stem and nut never touch, nominal and with both 0.15 mm off; and still hold each other
    from shapely.geometry import Polygon as SP
    from shapely.ops import unary_union
    stem = unary_union([SP([(r, z + k * PITCH) for r, z in stem_ridge_rz(0.2)]) for k in range(-1, 4)])
    nt = unary_union([SP([(r, z + k * PITCH) for r, z in nut_ridge_rz(0.2)]) for k in range(-1, 3)])
    out["thread_smallest_gap_mm"] = round(stem.distance(nt), 3)
    assert stem.distance(nt) >= TOL + 0.05                                       # each part 0.075 mm fat all round still turns
    out["thread_overlap_mm"] = round(R_OUT - NUT_CREST_R, 2)
    assert R_OUT - NUT_CREST_R - TOL >= 0.6
    out["thread_turns_in_nut"] = round(NUT_H / PITCH, 1)
    # 2. bores on the solid: a clear way from the top to each branch
    for z in (Z_TRUNK + 1, Z_CONE, Z_STEM + 5, PIPE_H - 1):
        assert not w.is_inside((0, 0, z)) and w.is_inside((BORE / 2 + 0.6, 0, z)), z
    for s in (-1, 1):
        assert not w.is_inside((s * SPIG_OFF, 0, 3)) and w.is_inside((s * (SPIG_OFF + SPIG_BORE / 2 + 0.6), 0, 5))
        for f in (.2, .5, .8):
            assert not w.is_inside((s * SPIG_OFF * (1 - f), 0, Z_FORK + f * FORK_H))
    out["walls_mm"] = {"stem": round(R_CORE - BORE / 2, 2), "branch": round((SPIG_D - SPIG_BORE) / 2, 2), "nut": round(NUT_R - NUT_WAVE - NUT_BORE_R, 2)}
    assert min(out["walls_mm"].values()) >= 1.6
    # 3. posed in the smallest and the largest bottle: the cone seats, the nut reaches the rim, the fork stays clear of the shoulder
    pose = {}
    for bore in (NECK_BORE[0], NECK_NOM, NECK_BORE[1]):
        assert CONE_TOP_D + 2 * TOL < bore < CONE_D - 2 * TOL
        zc = contact(bore)
        for nl in NECK_LEN:
            for r in BOTTLE_R:
                b = bottle(r, nl, bore)
                wp = Pos(0, 0, -zc - 0.05) * w
                assert _vol(wp & b) < 1.0, (bore, nl, r, _vol(wp & b))
            left = PIPE_H - zc - nl                                    # stem above the rim
            assert left >= NUT_H, (bore, nl, left)
            assert Z_STEM <= zc + nl + 1.0, (bore, nl)                 # the thread begins below the rim, so the nut can pull tight
            pose[f"bore {bore}, neck {nl:.0f}"] = {"stem_above_rim": round(left, 1), "above_nut": round(left - NUT_H, 1)}
    out["stem_above_the_rim_mm"] = pose
    assert 2 * (NUT_R - NUT_WAVE) - 2 > NECK_BORE[1] + 2 * 1.5              # the nut covers the widest rim
    # the threads are really there, on the exported solids, over their whole length
    teeth = lambda p, r, z0, z1: sum(p.is_inside((r, 0, z0 + i * 0.1)) != p.is_inside((r, 0, z0 + (i + 1) * 0.1)) for i in range(int((z1 - z0) * 10)))
    out["thread_edges_on_the_solids"] = {"stem": teeth(w, (R_OUT + R_CORE) / 2, Z_STEM + 1, PIPE_H - 6), "nut": teeth(n, (NUT_BORE_R + NUT_CREST_R) / 2, 0.0, NUT_H)}
    assert out["thread_edges_on_the_solids"]["stem"] >= 12 and out["thread_edges_on_the_solids"]["nut"] >= 4, out["thread_edges_on_the_solids"]
    assert w.is_valid and n.is_valid and h.is_valid
    # nut on the stem, on the solids: turned to fit, no cut
    zc = contact(NECK_NOM)
    z_nut = Z_STEM + 14.0
    cuts = [_vol((Pos(0, 0, z_nut + k * PITCH / 16) * n) & w) for k in range(16)]
    out["nut_on_stem_overlap_mm3"] = {"turned to fit": round(min(cuts), 2), "pushed on without turning": round(max(cuts), 1)}
    assert min(cuts) < 1.0 and max(cuts) > 50
    # 4. lungs, handle and sheet, sheet pushed in: do they fit above each other?
    hang = LEG / math.sqrt(2) - 12
    lungs_low = max(contact(b) for b in NECK_BORE) + hang                  # below the neck
    head = SHAFT_L + HEAD_FLARE + HEAD_H                                 # above the cut edge, grip's top level with it
    out["lungs_end_below_neck_mm"], out["head_above_cut_edge_mm"] = round(lungs_low, 1), round(head, 1)
    out["room_between_lungs_and_head_mm"] = round(CUT_BELOW_RING - lungs_low - head, 1)
    assert out["room_between_lungs_and_head_mm"] >= 3.0
    # 5. the sheet reaches: over the head, under it, out to the edge, and up the outside
    over = HEAD_D / 2 + HEAD_H + math.hypot(HEAD_FLARE, (HEAD_D - SHAFT_D) / 2) + BAND_ZONE
    grip = {}
    for r in BOTTLE_R:
        grip[f"bottle {2 * r:.0f} mm wide"] = round(SHEET / 2 - over - math.hypot(UP, r - SHAFT_D / 2), 1)
    out["sheet_up_the_outside_mm"] = grip
    assert min(grip.values()) >= 18
    # 6. bands stay on
    out["lung_band_lip_mm"], out["head_over_shaft_mm"] = round((LIP_D - SPIG_D) / 2, 2), round((HEAD_D - SHAFT_D) / 2, 2)
    out["between_the_branches_mm"] = round(2 * SPIG_OFF - SPIG_D, 1)
    assert not h.is_inside((SHAFT_D / 2 + 1, 0, GRIP_H + SHAFT_L - 3)) and h.is_inside((HEAD_D / 2 - 1, 0, HANDLE_H - HEAD_H + 0.5))
    # 7. shaft: 10 N sideways at the grip, held at the head
    out["shaft_stress_MPa_10N_sideways"] = round(10 * SHAFT_L / (math.pi * SHAFT_D ** 3 / 32), 2)
    assert out["shaft_stress_MPa_10N_sideways"] < 5
    # 8. sizes
    out["heights_mm"] = {"windpipe": round(PIPE_H, 1), "handle": round(HANDLE_H, 1), "nut": NUT_H}
    out["solid_g"] = {k: round(p.volume * PLA / 1000, 1) for k, p in P.items()}
    for p in P.values():
        assert 30 <= max(p.bounding_box().size) <= 170
    return out


def main():
    import trimesh
    P = {"windpipe": windpipe(), "nut": nut(), "handle": handle()}
    chk = assembly_checks(P)
    print(json.dumps(chk, indent=1))
    out, bbox = os.path.join(HERE, "out"), {}
    for k, p in P.items():
        m = trimesh.load(export_part(p, out, k), force="mesh")
        assert m.is_watertight and len(m.split()) == 1, k
        bbox[k] = [round(float(x), 2) for x in m.bounds[1] - m.bounds[0]]
    # the assembled thing, cut open, for a look
    from build123d import Box
    zc = contact(NECK_NOM)
    nl = 20.0
    half = Pos(0, 100, -60) * Box(200, 200, 400)
    model = [bottle(32.5, nl, NECK_NOM) & half, Pos(0, 0, -zc) * P["windpipe"], Pos(0, 0, nl) * P["nut"], Pos(0, 0, -CUT_BELOW_RING - GRIP_H) * P["handle"]]
    export_part(Compound(model), os.path.join(ROOT, "scratch", "BI+2"), "assembled")

    cad = {"bore": BORE, "bore_lung": SPIG_BORE, "pipe_len": PIPE_H, "spigot": SPIG_D, "up": UP, "leg": LEG}
    bad = {k: (MODEL.INPUTS[k]["value"], x) for k, x in cad.items() if abs(MODEL.INPUTS[k]["value"] - x) > 0.05}
    assert not bad, f"model.py INPUTS differ from the CAD: {bad}"
    pc = lambda x: round(100 * x)
    H = {k: MODEL.homes(k) for k in MODEL.WAYS}
    card = H[next(iter(MODEL.WAYS))]
    th = MODEL.homes(**MODEL.THUMB)
    orc = {"homes_a_lung_grows_pct": pc(card["one"]), "homes_both_lungs_grow_pct": pc(card["both"]),
           "fatter_lung_grows_by_mm_5_50_95": card["growth"], "fatter_lung_width_mm_5_50_95": card["width"], "new_room_ml_5_50_95": card["sweep"],
           "homes_a_lung_grows_pct_thumb_on_hole": pc(th["one"]), "thumb_growth_mm_5_50_95": th["growth"],
           "homes_a_lung_grows_pct_other_arrangements": {k: pc(v["one"]) for k, v in list(H.items())[1:]},
           "homes_a_lung_grows_pct_stiff_film": pc(MODEL.homes(open_a=(3.0, 60.0), open_b=(3.0, 60.0))["one"]),
           "sheet_pushed_in_mm": UP, "lung_corner_mm": LEG, "sheet_square_mm": SHEET, "cut_below_neck_ring_mm": CUT_BELOW_RING}
    print(json.dumps(orc, indent=1))
    assert orc["homes_a_lung_grows_pct"] >= 80 and orc["homes_a_lung_grows_pct_thumb_on_hole"] < 5

    feats = []

    def f(part, name, xyz, face):
        feats.append({"part": part, "feature": name, "xyz": [round(float(c), 2) for c in xyz], "face": face})
    f("windpipe", "hole", (0, 0, PIPE_H), "the hole at the top: the only way in for air; the thumb goes here")
    f("windpipe", "stem", (R_OUT, 0, Z_STEM + STEM_L / 2), "threaded stem, side")
    f("windpipe", "cone", ((CONE_D + CONE_TOP_D) / 4, 0, Z_CONE + CONE_H / 2), "cone that closes the bottle's neck from inside")
    f("windpipe", "neck_contact", (NECK_NOM / 2, 0, contact(NECK_NOM)), "where the cone meets a 21.7 mm neck")
    for s, q in ((-1, "left"), (1, "right")):
        f("windpipe", f"branch_{q}", (s * SPIG_OFF, 0, 0), f"open end of the {q} branch")
        f("windpipe", f"band_{q}", (s * (SPIG_OFF + SPIG_D / 2), 0, (LIP_H + SPIG_H) / 2), f"groove for the {q} lung's rubber band, outside")
    f("nut", "rim_face", (NECK_RIM_OD / 2, 0, 0), "flat face that presses on the bottle's rim (either face will do)")
    f("nut", "side", (NUT_R, 0, NUT_H / 2), "wavy side for the fingers")
    f("handle", "grip", (NUT_R, 0, GRIP_H / 2), "grip, side: the fingers hold it here")
    f("handle", "level", (NUT_R - 2, 0, GRIP_H), "top of the grip: level with the bottle's cut edge while the sheet is fixed")
    f("handle", "band", (SHAFT_D / 2, 0, GRIP_H + SHAFT_L - BAND_ZONE / 2), "rubber band goes here, right under the head, over the film")
    f("handle", "film_leaves", (SHAFT_D / 2, 0, GRIP_H + UP), "the film turns outwards here")
    f("handle", "head", (0, 0, HANDLE_H), "head: the middle of the film sheet lies on it")

    def pj(i, wall_mm, role, face, load):
        return {"id": i, "name": i, "qty": 1, "bbox_mm": bbox[i], "min_wall_mm": wall_mm, "role": role, "load_path": load, "small": False, "marks": [], "print_face": face}
    pp = [pj("windpipe", chk["walls_mm"]["branch"], "the way in for air: one hole at the top, two branches for the lungs, cone that closes the bottle's neck", "two branch ends on the bed, stem up", True),
          pj("nut", chk["walls_mm"]["nut"], "pulls the windpipe's cone tight in the bottle's neck", "flat face on the bed", True),
          pj("handle", SHAFT_D, "holds the middle of the film sheet; its length sets how far the sheet starts pushed in", "grip on the bed, head up", True)]
    rows = {p["id"]: [p["name"], "1", p["print_face"]] for p in pp}
    for k, x in (("oracle", orc), ("features", feats), ("parts", pp), ("notes_rows", rows), ("assembly_checks", chk)):
        with open(os.path.join(HERE, k + ".json"), "w", encoding="utf-8") as fh:
            json.dump(x, fh, indent=1, ensure_ascii=False)
            fh.write("\n")


if __name__ == "__main__":
    main()
