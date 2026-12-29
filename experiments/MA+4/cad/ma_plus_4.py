#!/usr/bin/env python3
"""MA+4 The Bridge That Holds Itself Up: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). The over-and-under stick bridge is a centuries-old public idea; no
outside geometry and no outside number was used. No part of another station is used.
Run:  .venv/bin/python experiments/MA+4/cad/ma_plus_4.py

Three parts, all printed flat, no supports:
  long stick   x6, all the same: two notches on one long edge near the ends, one notch on the other edge in the middle (up in use)
  cross stick  x3, all the same: round, one flat to lie on, two ring marks for the inner pair of long sticks
  deck         x1: a plate with a low lip that drops over the four stick ends at the top; its other side has rings to centre a pot

The sizes of the weave live in ../model.py (S, OV, T_ST, W_ST, D_ROD, DEP, NOTCH_CLEAR, LANES, R_END) and are read from there.
World (use) frame, for figures: x along the bridge (left to right), y away from the reader, z up, table top z = 0, middle x = y = 0.
bridge(parts) gives the posed parts; bridge(parts, frames=2) the small bridge that stays when the left cross stick is out.
"""
import json
import math
import os
import sys
import tempfile

from build123d import (Align, Axis, Box, Circle, Cylinder, Plane, Polygon, Pos, RectangleRounded, Rot, chamfer, extrude, revolve)

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, render_preview  # noqa: E402
import model as M  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15            # +/-0.15 mm machine variation every opening is checked at

# ---------------- long stick (mm) ----------------
L_LONG = 2 * (M.S + M.OV)     # 152
NOTCH_D = M.D_ROD + M.NOTCH_CLEAR   # free fit (+0.35..+0.50): the cross stick drops in and slides out sideways
EDGE, EDGE_H = 0.4, 0.5       # bevel all round, wide x high (steeper than 45 degrees, so it prints on the bed face too)
                              # no sharp edge, and the first-layer lip stays out of the notches
# ---------------- cross stick ----------------
ROD_END = 13.0                # cross stick beyond the outermost long stick: finger grip for the pull
L_ROD = 2 * (M.LANES[3] + M.W_ST / 2 + ROD_END)
FLAT_ANGLE = 45.0             # the flat is cut where the round side reaches 45 degrees: prints without supports
RING_W, RING_DEEP = 1.2, 0.6  # ring marks: the inner long sticks go just outside them
RING_Y = M.LANES[2] - M.W_ST / 2 - RING_W / 2
# ---------------- deck ----------------
DECK_T = 2.4
LIP_H, LIP_T = 4.0, 2.4       # lip that drops over the four stick ends
LIP_CLEAR = 2.0               # loose fit all round, on purpose: the deck drops on
RINGS = (50.0, 65.0)          # centring rings for the pot (outer diameters)
CUT_W, CUT_DEEP = 1.2, 0.8    # the rings are V-shaped grooves in the bed face, wide x deep: steep sides, no bridge;
                              # DECK_T - CUT_DEEP = 1.6 is left under them
DECK_R = 8.0
DECK_MIN = 72.0               # smallest side of the plate: the 65 mm ring and a rim


def lip_half(p):
    """half the inside of the lip: over the stick ends at the depth of the lip, plus LIP_CLEAR"""
    ang, mid, _ = M.pose(p)
    c = M._w(mid[1], ang[1], (p["S"] + p["OV"] - M.R_END, p["t"] / 2 - M.R_END))
    reach = c[0] + M.R_END * math.cos(ang[1]) + max(0.0, LIP_H - M.R_END * (1 - math.sin(ang[1]))) * math.tan(ang[1])
    return reach + LIP_CLEAR, M.LANES[3] + M.W_ST / 2 + LIP_CLEAR


def bevel(p, i):
    f = p.faces().sort_by(Axis.Z)[i]
    return chamfer(f.edges(), EDGE, EDGE_H, reference=f)


def long_stick():
    sk = RectangleRounded(L_LONG, M.T_ST, M.R_END)
    up = M.T_ST / 2 + NOTCH_D / 2 - M.DEP
    sk -= Pos(0, up) * Circle(NOTCH_D / 2)
    for x in (-M.S, M.S):
        sk -= Pos(x, -up) * Circle(NOTCH_D / 2)
    p = extrude(sk, amount=M.W_ST)
    return bevel(bevel(p, 0), -1)


def cross_stick():
    r = M.D_ROD / 2
    p = Rot(0, 90, 0) * Cylinder(r, L_ROD)
    p = chamfer(p.edges().filter_by(lambda e: e.geom_type.name == "CIRCLE"), 1.0)
    for s in (-1, 1):
        ring = Rot(0, 90, 0) * (Cylinder(r + 1, RING_W) - Cylinder(r - RING_DEEP, RING_W))
        p -= Pos(s * RING_Y, 0, 0) * ring
    h = r * math.sin(math.radians(FLAT_ANGLE))
    p -= Pos(0, 0, -h) * Box(L_ROD + 2, 4 * r, 2 * r, align=(Align.CENTER, Align.CENTER, Align.MAX))
    return Pos(0, 0, h) * p


def deck():
    hx, hy = lip_half(nominal())
    sx, sy = max(DECK_MIN, 2 * (hx + LIP_T)), max(DECK_MIN, 2 * (hy + LIP_T))
    p = extrude(RectangleRounded(sx, sy, DECK_R), amount=DECK_T)
    p = bevel(p, 0)
    lip = RectangleRounded(2 * (hx + LIP_T), 2 * (hy + LIP_T), 4.0) - RectangleRounded(2 * hx, 2 * hy, 1.6)
    p += Pos(0, 0, DECK_T) * extrude(lip, amount=LIP_H)
    for d in RINGS:                                     # V section turned about the middle axis
        r = d / 2 - CUT_W / 2
        p -= revolve(Plane.XZ * Polygon((r - CUT_W / 2, 0), (r + CUT_W / 2, 0), (r, CUT_DEEP), align=None), Axis.Z)
    v = Polygon((-CUT_W / 2, 0), (CUT_W / 2, 0), (0, CUT_DEEP), align=None)
    p -= extrude(Plane.XZ * v, amount=6, both=True) + extrude(Plane.YZ * v, amount=6, both=True)
    return p


def nominal():
    return EX.nominal_params(M)


# ================================================================ use poses
def _long(P, mid, ang, y):
    return Pos(mid[0], y, mid[1]) * Rot(0, -math.degrees(ang), 0) * Pos(0, M.W_ST / 2, 0) * Rot(90, 0, 0) * P["long_stick"]


def _rod(P, c):
    h = M.D_ROD / 2 * math.sin(math.radians(FLAT_ANGLE))
    return Pos(c[0], 0, c[1]) * Rot(0, 0, 90) * Pos(0, 0, -h) * P["cross_stick"]


def leaning_angle(p, C):
    """pair 1 in the small bridge: outer end on the table, its end notch over the middle cross stick"""
    lo, hi = 0.0, 1.0
    q = M.q_of(p)
    for _ in range(60):
        a = (lo + hi) / 2
        o = M.rot((p["S"], -q), a)
        m = (C["M"][0] - o[0], C["M"][1] - o[1])
        lo, hi = (a, hi) if M.foot_of(p, m, a, -1)[1] > 0 else (lo, a)
    return a, m


def bridge(P, frames=3, with_deck=False, middle=True):
    """{name: posed part}: L/M/R cross sticks, 1n/1f, 2n/2f, 3n/3f long sticks (n = near the reader), deck"""
    p = nominal()
    ang, mid, C = M.pose(p, frames)
    if frames == 2:
        a, m = leaning_angle(p, C)
        ang, mid = {**ang, 1: a}, {**mid, 1: m}
    out = {c: _rod(P, v) for c, v in C.items() if middle or c != "M"}
    for k in ang:
        for tag, s in (("n", -1), ("f", 1)):
            out[f"{k}{tag}"] = _long(P, mid[k], ang[k], s * M.LANES[k])
    if with_deck:
        out["deck"] = Pos(0, 0, M.tip(p, 1)[1] + DECK_T) * Rot(180, 0, 0) * P["deck"]
    return out


def stage(P, n):
    """posed parts of the other step pictures. 1: level pair on the left and right cross sticks, all flat on the table, middle cross stick
    on top. 2: the left pair is in; the level pair's right ends stand on the table, the right cross stick lies loose under their notches. 'pile': what is left without the middle cross stick."""
    p = nominal()
    q, lie = M.q_of(p), M.D_ROD / 2 * math.sin(math.radians(FLAT_ANGLE))     # lie: middle of a cross stick lying on its flat
    if n == 1:
        ang, mid = {2: 0.0}, {2: (0.0, lie + q)}
        C = {"L": (-M.S, lie), "R": (M.S, lie), "M": (0.0, lie + 2 * q)}
    elif n == 2:
        a0, m0, c0 = M.pose(p, 2)                           # the mirror image of the small bridge; the right cross stick lies loose
        flip = lambda v: (-v[0], v[1])
        ang, mid = {1: -a0[3], 2: -a0[2]}, {1: flip(m0[3]), 2: flip(m0[2])}
        C = {"L": flip(c0["R"]), "M": flip(c0["M"]), "R": (M._w(mid[2], ang[2], (M.S, -q))[0], lie)}
    else:
        h = p["t"] / 2
        ang, mid = {1: 0.0, 2: 0.0, 3: 0.0}, {1: (-M.S, h), 3: (M.S, h), 2: (0.0, h + 2 * q)}
        C = {"L": (-M.S, h + q), "R": (M.S, h + q)}
    out = {c: _rod(P, v) for c, v in C.items()}
    for k in ang:
        for tag, sg in (("n", -1), ("f", 1)):
            out[f"{k}{tag}"] = _long(P, mid[k], ang[k], sg * M.LANES[k])
    return out


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P):
    out, nom = {}, nominal()
    A, R, D = P["long_stick"], P["cross_stick"], P["deck"]
    # 1 fits, nominal and at the machine variation (both parts off, each its own way)
    for a in (-MACHINE_VAR, 0, MACHINE_VAR):
        assert NOTCH_D + a > M.D_ROD, "the cross stick drops into the notch"
    assert NOTCH_D - MACHINE_VAR >= M.D_ROD + MACHINE_VAR, "also when hole and stick are both off"
    half = math.degrees(math.acos(1 - M.DEP / (NOTCH_D / 2)))
    out["notch_half_angle_deg"] = round(half, 1)
    assert half > FLAT_ANGLE + 5, "the notch is wider than the flat, so the flat never lets the cross stick sink or roll"
    # 2 on the solids
    up = M.T_ST / 2
    assert not A.is_inside((0, up - M.DEP + 0.2, M.W_ST / 2)) and A.is_inside((0, up - M.DEP - 0.2, M.W_ST / 2)), "middle notch"
    for x in (-M.S, M.S):
        assert not A.is_inside((x, -up + M.DEP - 0.2, M.W_ST / 2)) and A.is_inside((x, -up + M.DEP + 0.2, M.W_ST / 2)), "end notch"
    for k, q in P.items():
        assert len(q.solids()) == 1, k
        s = sorted((q.bounding_box().size.X, q.bounding_box().size.Y, q.bounding_box().size.Z))
        assert s[2] >= 70 and s[2] < 170, f"{k}: long enough not to be a small part, and fits every bed"
    out["least_wall_under_a_notch_mm"] = M.T_ST - M.DEP
    left = DECK_T - CUT_DEEP                               # the mesh check samples walls: it cannot see a narrow groove
    assert left >= 1.6 - 1e-9, "at least 1.6 mm of deck is left under the pot rings and the cross"
    assert CUT_DEEP > CUT_W / 2, "the sides of the grooves are steeper than 45 degrees"
    for x in (0.0, RINGS[0] / 2 - CUT_W / 2, RINGS[1] / 2 - CUT_W / 2):
        assert D.is_inside((x, 0, CUT_DEEP + 0.05)) and not D.is_inside((x, 0, CUT_DEEP - 0.1)), "groove depth on the solid"
    out["least_deck_under_a_groove_mm"] = round(left, 2)
    # 3 posed: the whole bridge with its deck, without the middle cross stick, and the small bridge
    for name, b in (("whole bridge with deck", bridge(P, with_deck=True)), ("small bridge", bridge(P, frames=2)), ("step 1", stage(P, 1)),
                    ("step 2, left pair in", stage(P, 2)), ("flat pile", stage(P, "pile"))):
        ks, worst = sorted(b), 0.0
        for i, x in enumerate(ks):
            assert b[x].bounding_box().min.Z > -0.05, f"{name}: {x} is not below the table"
            for y in ks[i + 1:]:
                worst = max(worst, vol(b[x], b[y]))
        assert worst < 1.0, f"{name}: parts intersect by {worst} mm3"
        out[f"{name}: largest overlap mm3"] = round(worst, 3)
        out[f"{name}: highest point mm"] = round(max(v.bounding_box().max.Z for v in b.values()), 1)
    c1 = stage(P, 2)["L"].bounding_box()
    out["step 2: middle of the left cross stick above the table mm"] = round((c1.min.Z + c1.max.Z) / 2, 1)
    c1 = bridge(P)["R"].bounding_box()
    out["step 3: middle of the right cross stick above the table mm"] = round((c1.min.Z + c1.max.Z) / 2, 1)
    # step 2 stands by itself: the mirror image of the small bridge, here even with no friction on the table
    assert M.stands(dict(nom, mu_table=0.0), frames=2, load=False), "the half-built bridge stands while the child fetches the next sticks"
    b = bridge(P, with_deck=True)
    tops = {k: b[k].bounding_box().max.Z for k in ("1n", "1f", "3n", "3f")}
    assert max(tops.values()) - min(tops.values()) < 0.05, "the four stick ends are level"
    assert abs(max(tops.values()) - M.tip(nom, 1)[1]) < 0.4, "model and CAD agree on the height"
    out["height_of_stick_ends_cad_mm"] = round(max(tops.values()), 1)
    out["span_cad_mm"] = round(b["3n"].bounding_box().max.X - b["1n"].bounding_box().min.X, 1)
    # the middle cross stick slides out sideways when its load is off: no overlap anywhere on its way
    c = bridge(P)
    lift = 0.3
    for d in range(0, int(L_ROD) + 10, 8):
        m = Pos(0, -d, 0) * c["M"]
        assert all(vol(m, Pos(0, 0, lift if k[0] in "13" else 0) * c[k]) < 1.0 for k in c if k != "M"), f"pull at {d} mm"
    # 4 it stands: middle home, whole / empty / pot; and it falls without the middle one
    assert M.stands(nom) and M.stands(nom, load=False) and M.stands(dict(nom, mu=0.0, mu_table=0.0)), "stands, even with no friction"
    assert not M.stands(nom, gone="M", load=False) and M.stands(nom, frames=2, load=False), "falls without the middle, small bridge without the left one"
    # 5 deck: retention and tipping
    hx, hy = lip_half(nom)
    x, z = M.tip(nom, 1)
    w = (200.0 + 12.0 + nom["deck_g"]) * M.G0
    cg = 45.0 + DECK_T
    out["deck_lip_inside_mm"] = [round(2 * hx, 1), round(2 * hy, 1)]
    out["deck_may_slide_each_way_mm"] = LIP_CLEAR
    out["full_load_N"] = round(w, 2)
    out["push_at_the_waters_middle_that_tips_pot_and_deck_N"] = round(w * x / cg, 2)
    out["push_that_tips_the_pot_alone_50mm_base_N"] = round((212 * M.G0) * 25 / 45, 2)
    assert w * x / cg > 0.8, "steadier than a light touch"
    out["pot_may_stand_off_centre_mm"] = round(x, 1)
    # 6 strength
    out["stress_with_the_pot_MPa"] = round(M.bending(nom, w), 1)
    out["stress_at_50N_MPa"] = round(M.bending(nom, 50.0), 1)
    assert M.bending(nom, 50.0) < 25, "under half of PLA's strength when a child pushes with 5 kg"
    # 7 grams the model uses
    for k, key in (("long_stick", "long_g"), ("cross_stick", "rod_g"), ("deck", "deck_g")):
        g = P[k].volume / 1000 * 1.24
        out[f"{k}_solid_g"] = round(g, 1)
        assert abs(g - nom[key]) < 0.6, f"model.py {key} = {nom[key]}, CAD solid {g:.1f}"
    return out


def features(P):
    F, p = [], nominal()
    ang, mid, C = M.pose(p)
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    z = M.W_ST / 2
    add("long_stick", "middle notch (up in use)", (0, M.T_ST / 2 - M.DEP, z), "+y edge")
    add("long_stick", "end notch, left (down in use)", (-M.S, -M.T_ST / 2 + M.DEP, z), "-y edge")
    add("long_stick", "end notch, right (down in use)", (M.S, -M.T_ST / 2 + M.DEP, z), "-y edge")
    for s, n in ((-1, "left"), (1, "right")):
        add("cross_stick", f"ring mark, {n}", (s * RING_Y, 0, M.D_ROD / 2 * (1 + math.sin(math.radians(FLAT_ANGLE))) - RING_DEEP), "top")
        add("cross_stick", f"end to pull, {n}", (s * L_ROD / 2, 0, M.D_ROD / 2), "end")
    add("deck", "middle cross of the pot side", (0, 0, 0), "bed face = up in use")
    for d in RINGS:
        add("deck", f"ring {d:.0f} mm, right side", (d / 2 - CUT_W / 2, 0, 0), "bed face = up in use")
    add("deck", "lip (down in use)", (0, lip_half(p)[1] + LIP_T / 2, DECK_T + LIP_H), "top in print")
    A = "assembly"
    for c, n in (("L", "left"), ("M", "middle"), ("R", "right")):
        add(A, f"{n} cross stick, middle", (C[c][0], 0, C[c][1]), "world")
        add(A, f"{n} cross stick, near end", (C[c][0], -L_ROD / 2, C[c][1]), "world")
    for k, n in ((1, "left"), (2, "level"), (3, "right")):
        add(A, f"{n} pair, middle of the near stick", (mid[k][0], -M.LANES[k] - M.W_ST / 2, mid[k][1]), "world")
    for k, sg, n in ((1, -1, "left"), (3, 1, "right")):
        f = M.foot_of(p, mid[k], ang[k], sg)
        add(A, f"{n} foot, near stick", (f[0], -M.LANES[k], 0), "world")
        t = M.tip(p, k)
        add(A, f"top end of the {n} pair, near stick", (t[0], -M.LANES[k], t[1]), "world")
    add(A, "highest point (measure here)", (M.tip(p, 1)[0], -M.LANES[1], M.tip(p, 1)[1]), "world")
    add(A, "pot side of the deck, middle", (0, 0, M.tip(p, 1)[1] + DECK_T), "world")
    add(A, "eye: level with the top, 30 cm in front", (0, -300, M.tip(p, 1)[1]), "world")
    return F


def oracle(res):
    p = nominal()
    o = M.homes(p, 20261126, 600)
    pct = lambda k: round(100 * sum(1 for x in o if x[k]) / len(o), 1)
    r = lambda k: [round(sorted(x[k] for x in o)[int(f * (len(o) - 1))]) for f in (.05, .5, .95)]
    a = M.pose(p)[0]
    return {"height_whole_mm": round(M.height(p)), "height_pile_mm": round(M.flat_pile(p)), "height_small_mm": round(M.small_bridge(p)),
            "span_mm": round(M.span(p)), "headroom_mm": round(M.headroom(p)), "max_water_ml": 200, "sticks": 9,
            "bridge_height_cm": round(M.height(p) / 10), "pile_height_cm": round(M.flat_pile(p) / 10), "small_height_cm": round(M.small_bridge(p) / 10),
            "slope_of_the_outer_pairs_deg": round(math.degrees(a[1]), 1),
            "homes_percent": {k: pct(k) for k in ("notched", "steady", "no_friction", "plain", "no_middle", "small")},
            "read_by_a_child_mm (5th, middle, 95th)": {"whole": r("read_h"), "pile": r("read_f"), "small": r("read_s")},
            "eye_position": "ruler upright on the table beside the near top stick end, eye level with the top, about 30 cm in front (named point 'eye' in features.json)",
            "sequence_of_heights": ["whole bridge", "without the middle cross stick: flat pile", "9-12, without an end cross stick: a smaller bridge"],
            "_note": "model estimates (experiments/MA+4/model.py), not bench-tested; max_water_ml is set by the design"}


NAMES = {"long_stick": ("long stick", 6), "cross_stick": ("cross stick", 3), "deck": ("deck", 1)}
MARKS = {"long_stick": ["one notch in the middle of one edge (up in use)", "two notches near the ends of the other edge (down in use)", "no letters or numbers"],
         "cross_stick": ["two ring marks: the inner long sticks go just outside them", "one flat side", "no letters or numbers"],
         "deck": ["two rings (50 and 65 mm) and a small cross to centre the pot, cut 0.8 mm deep", "a lip 4 mm high on the other side", "no letters or numbers"]}
FACE = {"long_stick": "its flat side (6 mm wide way up)", "cross_stick": "its flat", "deck": "the pot side, with the rings; lip up"}
WALLS = {"long_stick": 6.0, "cross_stick": 6.8, "deck": round(DECK_T - CUT_DEEP, 2)}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, q in P.items():
        s = q.bounding_box().size
        pj.append({"id": k, "name": NAMES[k][0], "qty": NAMES[k][1], "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": "frame", "load_path": True, "small": False, "marks": MARKS[k], "print_face": FACE[k]})
    dump(pj, "parts.json"); dump(features(P), "features.json"); dump(oracle(res), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"long_stick": ["long stick (three notches; all six are the same)", "6", "flat on its side"],
          "cross_stick": ["cross stick (round, one flat, two ring marks; all three are the same)", "3", "flat side down"],
          "deck": ["deck (lip one side, rings for the pot on the other)", "1", "rings down, lip up"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"long_stick": long_stick(), "cross_stick": cross_stick(), "deck": deck()}
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    # a second preview: the pot side of the deck (rings and cross), as the card shows it
    with tempfile.TemporaryDirectory() as tmp:
        export_part(Rot(180, 0, 0) * parts["deck"], tmp, "deck_ring_side", preview=False)
        render_preview(os.path.join(tmp, "deck_ring_side.stl"), os.path.join(OUT, "preview", "deck_ring_side.png"), title="deck, ring side")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
