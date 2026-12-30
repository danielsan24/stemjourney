#!/usr/bin/env python3
"""OP+1 The Turn-Dark Window: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). No outside geometry. No OP-1 part is used.
Run:  .venv/bin/python experiments/OP+1/cad/op_plus_1.py

Two parts, both printed flat and open side up, no supports, no bridges:
  base  a round plate with the numbers 1 to 12 like a clock, a well for the dial and a pocket for film piece 1.
  dial  a round, open cup with a pointer; it turns in the base's well. A pocket in its floor holds film piece 2.

Both film pieces are the same oblong. An oblong pocket takes an oblong piece only one way round (or turned by half a turn, which is
the same for the film), so two pieces cut the same way from one sheet are lined up when the pointer is at 12.
Frame (both parts, print = use): z up from the bed, 0 = the axis, +y = the 12 and the pointer, x to the right seen from above.
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Circle, Cone, Cylinder, Polygon, Pos, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import model as MODEL  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
MACHINE_VAR = 0.15       # +/-0.15 mm machine variation every opening is checked at
DENSITY = 1.24
SLICED_G = 36.0          # both parts, slicer estimate (release/slicer.json)
LOW = (Align.CENTER, Align.CENTER, Align.MIN)

# ---------------- film (bought sheet, cut by the grown-up) ----------------
FILM_L, FILM_W = 45.0, 35.0      # each piece: 4.5 x 3.5 cm
FILM_T = (0.1, 0.8)              # thickness the card allows, without its cover sheets
CUT_ERR = 0.8                    # a side may come out this much too long or too short
FILM_CLEAR = 1.0                 # loose fit: pocket longer and wider than the piece (cut with scissors)
POCKET_L, POCKET_W = FILM_L + FILM_CLEAR, FILM_W + FILM_CLEAR
POCKET_T = FILM_T[1] + 0.1       # pocket depth: the thickest film stays below the tape
HOLE_D = 30.0                    # window
HOLE_CH = 0.4
FLOOR = 1.6                      # plastic under the film

# ---------------- dial and well ----------------
DIAL_D, DIAL_H = 70.0, 12.0
TURN_CLEAR = 0.6                 # outside the free class (0.35 to 0.50) on purpose: 0.45 + 0.15, because film dust and tape edges must not jam it
WELL_D = DIAL_D + TURN_CLEAR
WELL_H = 3.2                     # depth that keeps the dial in place
TAPE_D, TAPE_H = 64.0, 0.5       # shallow recess in the well: the tape on film piece 1 stays clear of the dial
TAPE_STRIP = (10.0, 25.0)        # the two bits of tape on each film piece, 1 x 2.5 cm
TAPE_IN = 17.0                   # inner edge of the tape, from the axis
CUP_D = 62.0                     # inside of the dial's grip ring
EDGE_CH = 0.4                    # first-layer chamfer
RIM_CH = 0.8
SCALLOPS, SCALLOP_R, SCALLOP_IN = 12, 6.0, 1.5     # finger hollows round the dial
PTR_R, PTR_W0, PTR_W1 = 40.5, 14.0, 2.4            # pointer: tip radius, width at the dial, width at the tip
PTR_SLOPE = 1.2                  # rise over reach of its underside: steeper than 45 degrees, prints without support
PTR_GAP = 0.8                    # pointer's underside starts this far above the base's top face

# ---------------- base ----------------
BASE_D = 106.0
WELL_Z = FLOOR + POCKET_T + TAPE_H        # floor the dial slides on
BASE_H = WELL_Z + WELL_H
MARK_DEPTH = 0.8
TICK_R0, TICK_R1 = 37.4, 41.5
TICK_W = 1.2
LABEL_R, LABEL_H, LABEL_S = 47.0, 6.5, 1.2


def at(hour, r):
    """a point on the clock face: 12 at +y, clockwise seen from above"""
    a = math.radians(30.0 * hour)
    return r * math.sin(a), r * math.cos(a)


def ring_cut(d, z0, z1):
    return Pos(0, 0, z0) * Cylinder(d / 2, z1 - z0, align=LOW)


def window_cut():
    """the round window through a floor, with a first-layer chamfer"""
    return Cylinder(HOLE_D / 2, 100) + Cone(HOLE_D / 2 + HOLE_CH, HOLE_D / 2, HOLE_CH, align=LOW)


def pocket_cut(top):
    return Pos(0, 0, FLOOR) * Box(POCKET_L, POCKET_W, top - FLOOR, align=LOW)


def marks():
    sk = None
    for h in range(1, 13):
        t = Rot(0, 0, -30.0 * h) * Polygon((-TICK_W / 2, TICK_R0), (TICK_W / 2, TICK_R0), (TICK_W / 2, TICK_R1), (-TICK_W / 2, TICK_R1), align=None)
        x, y = at(h, LABEL_R)
        n = Pos(x, y) * stroke_text(str(h), LABEL_H, stroke=LABEL_S)
        sk = t + n if sk is None else sk + t + n
    return sk


def base():
    p = Cylinder(BASE_D / 2, BASE_H, align=LOW)
    p = chamfer(p.edges().sort_by(Axis.Z)[0], EDGE_CH)
    p = chamfer(p.edges().sort_by(Axis.Z)[-1], RIM_CH)
    p -= ring_cut(WELL_D, WELL_Z, BASE_H + 1)
    p -= Pos(0, 0, BASE_H - EDGE_CH) * Cone(WELL_D / 2, WELL_D / 2 + EDGE_CH, EDGE_CH, align=LOW)
    p -= ring_cut(TAPE_D, WELL_Z - TAPE_H, WELL_Z + 1)
    p -= pocket_cut(WELL_Z)
    p -= window_cut()
    p -= Pos(0, 0, BASE_H - MARK_DEPTH) * extrude(marks(), amount=MARK_DEPTH + 1)
    return p


PTR_Z = WELL_H + PTR_GAP          # height in the dial where the pointer starts to lean out


def pointer():
    """a wedge that leans out (steeper than 45 degrees) from the dial's side"""
    r0 = DIAL_D / 2 - 2.0
    out = PTR_R - DIAL_D / 2
    top = Polygon((-PTR_W0 / 2, r0), (PTR_W0 / 2, r0), (PTR_W1 / 2, PTR_R), (-PTR_W1 / 2, PTR_R), align=None)
    w = extrude(top, amount=DIAL_H)
    z1 = PTR_Z + out * PTR_SLOPE
    keep = Cylinder(DIAL_D / 2 - 0.5, DIAL_H, align=LOW)
    keep += Pos(0, 0, PTR_Z) * Cone(DIAL_D / 2, PTR_R, out * PTR_SLOPE, align=LOW)
    keep += Pos(0, 0, z1) * Cylinder(PTR_R + 0.5, DIAL_H - z1, align=LOW)
    return w & keep


def dial():
    p = Cylinder(DIAL_D / 2, DIAL_H, align=LOW)
    for k in range(SCALLOPS):
        x, y = at(k + 0.5, DIAL_D / 2 + SCALLOP_R - SCALLOP_IN)
        p -= Pos(x, y, 0) * Cylinder(SCALLOP_R, 4 * DIAL_H)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), EDGE_CH)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), RIM_CH)
    p += pointer()
    p -= ring_cut(CUP_D, FLOOR + POCKET_T, DIAL_H + 1)
    p -= pocket_cut(FLOOR + POCKET_T + 1)
    p -= window_cut()
    return p


# ================================================================ use poses
def dial_in_use(hour=12.0, p=None, lift=0.0):
    """dial in the base with its pointer at a clock number"""
    return Pos(0, 0, WELL_Z + lift) * Rot(0, 0, -30.0 * hour) * (p or dial())


def film(part="base", hour=12.0, t=0.3):
    """a film piece in its pocket, for figures"""
    f = Pos(0, 0, FLOOR) * Box(FILM_L, FILM_W, t, align=LOW)
    return f if part == "base" else Pos(0, 0, WELL_Z) * Rot(0, 0, -30.0 * hour) * f


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(s.volume for s in r) if isinstance(r, (list, tuple)) else r.volume


def assembly_checks(P):
    out = {}
    B, D = P["base"], P["dial"]
    assert len(B.solids()) == 1 and len(D.solids()) == 1
    # 1 fits, nominal and at the machine variation
    assert 0.35 <= TURN_CLEAR - MACHINE_VAR and TURN_CLEAR + MACHINE_VAR <= 0.8, "dial turns freely in the well"
    out["dial_clearance_mm"] = [round(TURN_CLEAR - MACHINE_VAR, 2), TURN_CLEAR, round(TURN_CLEAR + MACHINE_VAR, 2)]
    assert FILM_CLEAR - MACHINE_VAR >= CUT_ERR, "a piece cut 0.8 mm too long still goes in"
    small_l, small_w = FILM_L - CUT_ERR, FILM_W - CUT_ERR
    for half, pocket in ((small_l, POCKET_L), (small_w, POCKET_W)):
        far = half - (pocket + MACHINE_VAR) / 2          # edge of a small piece pushed right to the other side
        assert far >= HOLE_D / 2 + MACHINE_VAR, "a small piece still covers the window"
    out["film_covers_past_the_window_mm"] = round(small_w - (POCKET_W + MACHINE_VAR) / 2 - HOLE_D / 2, 2)
    assert FILM_L - CUT_ERR > POCKET_W + MACHINE_VAR + 5, "the film cannot go in crossways"

    def play(l, w):
        """largest angle a piece l x w can lie askew in the pocket"""
        a = 0.0
        while l * math.cos(math.radians(a)) + w * math.sin(math.radians(a)) <= POCKET_L and l * math.sin(math.radians(a)) + w * math.cos(math.radians(a)) <= POCKET_W:
            a += 0.05
        return a
    out["film_askew_at_most_deg"] = {"cut to size": round(play(FILM_L, FILM_W), 1), "cut 0.8 mm small": round(play(small_l, small_w), 1)}
    lim = MODEL.ASSUMPTIONS["askew_base"]["range"][1]
    assert play(small_l, small_w) <= lim, "the model allows for this"
    assert FILM_T[1] <= POCKET_T, "the thickest film lies below the tape"
    # 2 openings on the solids
    for name, p in P.items():
        assert vol(p, Cylinder(HOLE_D / 2 - 0.1, 200)) < 0.01, f"{name}: window is open"
        assert not p.is_inside((POCKET_L / 2 - 0.3, 0, FLOOR + 0.3)) and p.is_inside((POCKET_L / 2 - 0.3, 0, FLOOR - 0.3)), f"{name}: pocket"
        assert p.is_inside((0, POCKET_W / 2 - 0.5, FLOOR - 0.3)) and not p.is_inside((0, POCKET_W / 2 - 0.5, FLOOR + 0.3)), f"{name}: pocket"
        assert not p.is_inside((POCKET_L / 2 - 0.3, POCKET_W / 2 - 0.3, FLOOR + 0.3)), f"{name}: pocket corner"
    # the tape: both bits lie inside the shallow recess and off the window
    far = math.hypot(TAPE_IN + TAPE_STRIP[0], TAPE_STRIP[1] / 2)
    assert TAPE_IN > HOLE_D / 2 + 1 and far < min(TAPE_D, CUP_D) / 2 and TAPE_IN + TAPE_STRIP[0] > POCKET_L / 2 + 3, "tape fits"
    slack = min(TAPE_D, CUP_D) / 2 - far
    assert slack >= 1.0, "a bit of tape cut or laid 1 mm off still clears the dial's ring"
    out["tape_corner_clears_the_dials_ring_mm"] = round(slack, 2)
    out["tape_reaches_onto_the_plastic_mm"] = TAPE_IN + TAPE_STRIP[0] - POCKET_L / 2
    # 3 posed: the dial touches nothing at any place, and lifts straight out
    for h in [x / 2 for x in range(0, 24)] + [0.25, 1.3]:
        assert vol(B, dial_in_use(h, D, 0.01)) < 0.01, f"dial clear at {h}"
    for l in (1, 3, 5):
        assert vol(B, dial_in_use(12, D, l)) < 0.01, "dial lifts out"
    for dx in (0.45, ):
        d = Pos(dx, 0, 0) * dial_in_use(12, D, 0.01)
        assert vol(B, d) > 0, "the well holds the dial sideways"
    out["dial_stands_above_base_mm"] = round(WELL_Z + DIAL_H - BASE_H, 2)
    out["pointer_above_marks_mm"] = round(WELL_Z + PTR_Z - BASE_H, 2)
    assert out["pointer_above_marks_mm"] >= 0.5
    # 4 marks: cut into solid plate, at the right place; numbers clear of the well, the ticks and the rim
    for h in range(1, 13):
        x, y = at(h, (TICK_R0 + TICK_R1) / 2)
        assert not B.is_inside((x, y, BASE_H - MARK_DEPTH / 2)) and B.is_inside((x, y, BASE_H - MARK_DEPTH - 0.3)), f"tick {h}"
        bb = stroke_text(str(h), LABEL_H, stroke=LABEL_S)
        cx, cy = at(h, LABEL_R)
        rs = [math.hypot(cx + v.X, cy + v.Y) for v in bb.vertices()]
        assert max(rs) < BASE_D / 2 - RIM_CH - 0.3 and min(rs) > WELL_D / 2 + 1.5, (h, min(rs), max(rs))
        for v in bb.vertices():          # no number runs into its own line
            a = math.radians(30 * h)
            rr, ss = (cx + v.X) * math.sin(a) + (cy + v.Y) * math.cos(a), (cx + v.X) * math.cos(a) - (cy + v.Y) * math.sin(a)
            assert not (rr < TICK_R1 + 0.8 and abs(ss) < TICK_W / 2 + 0.8), (h, rr, ss)
    assert MARK_DEPTH >= 0.6 and LABEL_H >= 3
    # the pointer is there, is one body with the dial and points at 12; its outer end leaves the end of the mark in view
    assert D.is_inside((0, PTR_R - 0.4, DIAL_H - 0.5)) and not D.is_inside((0, PTR_R - 0.4, PTR_Z)) and D.bounding_box().max.Y > PTR_R - 0.05
    assert D.is_inside((0, DIAL_D / 2 + 0.5, DIAL_H - 2))
    assert TICK_R1 - PTR_R >= 0.5
    # 5 the view: from an eye 30 cm above, the dial's ring hides nothing of the lower window
    eye = 300.0
    top_z = WELL_Z + FLOOR
    for off in (0.0, 40.0):
        # line from the eye (off to one side) to the near edge of the base's window
        x = off + (-HOLE_D / 2 - off) * (eye - WELL_Z - DIAL_H) / (eye - 0)
        assert abs(x) < CUP_D / 2, "grip ring does not hide the window"
    out["window_seen_at_30_cm_deg"] = round(2 * math.degrees(math.atan(HOLE_D / 2 / (eye - top_z))), 1)
    # 6 sizes, walls, mass
    for k, p in P.items():
        s = sorted((p.bounding_box().size.X, p.bounding_box().size.Y, p.bounding_box().size.Z))
        assert s[1] >= 30 and s[2] <= 170, f"{k}: {s}"
    ring = (DIAL_D - CUP_D) / 2 - SCALLOP_IN
    out["dial_ring_thinnest_mm"] = ring
    assert min(FLOOR, ring, (BASE_D - WELL_D) / 2) >= 1.6
    ledge = (DIAL_D - TAPE_D) / 2 - TURN_CLEAR / 2 - SCALLOP_IN
    out["dial_rests_on_ledge_mm"] = ledge
    assert ledge >= 1.0, "the dial rests on the ledge at every place, also at its hollows"
    # 7 a push that tips the base on a phone (model estimate): phone 70 mm wide under the paper, push down at the rim
    m = SLICED_G
    assert 0.5 * sum(p.volume for p in P.values()) / 1000 * DENSITY < m < sum(p.volume for p in P.values()) / 1000 * DENSITY
    phone = 35.0
    out["push_at_rim_that_tips_it_off_a_70mm_phone_N"] = round(m / 1000 * 9.81 * phone / (BASE_D / 2 - phone), 2)
    # pointer: 20 N sideways at the tip (model estimate)
    h_root = DIAL_H - PTR_Z
    s = 6 * 20.0 * (PTR_R - DIAL_D / 2) / (h_root * PTR_W0 ** 2) * 1.0
    out["pointer_stress_at_20N_MPa"] = round(s, 2)
    assert s < 10
    # 8 what the card quotes: from the model, on the clock
    n = MODEL.numbers()
    assert n["dark"] == [3, 9] and n["bright"] == [6, 12]
    out["darkest_at"], out["brightest_at"] = n["dark"], n["bright"]
    return out


def features():
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    add("base", "window, middle", (0, 0, FLOOR), "floor of the film pocket")
    add("base", "film pocket, right short end", (POCKET_L / 2, 0, FLOOR + POCKET_T), "inside, facing up")
    add("base", "film pocket, near long edge", (0, -POCKET_W / 2, FLOOR + POCKET_T), "inside, facing up")
    add("base", "tape, right bit, middle", (TAPE_IN + TAPE_STRIP[0] / 2, 0, FLOOR + POCKET_T), "inside, facing up")
    add("base", "well, ledge the dial turns on", (0, -(WELL_D + TAPE_D) / 4, WELL_Z), "inside, facing up")
    for h in range(1, 13):
        add("base", f"number {h}", (*at(h, LABEL_R), BASE_H), "top")
        add("base", f"mark {h}, outer end", (*at(h, TICK_R1), BASE_H), "top")
    add("base", "rim, where a hand holds it (left)", (-BASE_D / 2, 0, BASE_H / 2), "side")
    add("dial", "pointer, tip", (0, PTR_R, DIAL_H), "top")
    add("dial", "grip ring, right", ((DIAL_D + CUP_D) / 4, 0, DIAL_H), "top")
    add("dial", "window, middle", (0, 0, FLOOR), "floor of the film pocket")
    add("dial", "film pocket, right short end", (POCKET_L / 2, 0, FLOOR + POCKET_T), "inside, facing up")
    add("dial", "tape, right bit, middle", (TAPE_IN + TAPE_STRIP[0] / 2, 0, FLOOR + POCKET_T), "inside, facing up")
    A = "assembly"
    for h in (12, 1, 3, 6, 9):
        add(A, f"pointer tip at {h}", (*at(h, PTR_R), WELL_Z + DIAL_H), "base frame")
    add(A, "eye: straight above, 30 cm up", (0, 0, 300), "base frame")
    add(A, "paper and screen under the base", (0, 0, 0), "base frame")
    return F


def oracle(res):
    n, x = MODEL.numbers(), MODEL.summary()
    return {**{k: n[k] for k in ("dark_first", "dark_second", "bright_far", "percent_at_1", "percent_at_2")}, **x,
            "_note": "model estimates (experiments/OP+1/model.py), not bench-tested",
            "eye_position": "straight above the window, about 30 cm up: named point 'eye: straight above, 30 cm up' in features.json",
            "profile_turn_12_to_3": ["dims"], "profile_turn_3_to_6": ["brightens"], "profile_turn_6_to_9": ["dims"], "profile_turn_9_to_12": ["brightens"]}


MARKS = {"base": ["numbers 1 to 12 like a clock, all upright when 12 is far from you", "a short line at every number"],
         "dial": ["pointer on the rim", "12 finger hollows round the side", "no numbers or letters"]}
ROWS = {"base": ["base (clock numbers, well, film pocket)", "1", "flat, numbers up"],
        "dial": ["dial (pointer, grip ring, film pocket)", "1", "flat, open side up"]}
WALLS = {"base": FLOOR, "dial": FLOOR}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, p in P.items():
        s = p.bounding_box().size
        pj.append({"id": k, "name": k, "qty": 1, "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": "frame" if k == "base" else "moving", "load_path": False, "small": False, "marks": MARKS[k],
                   "print_face": "the plain back"})
    dump(pj, "parts.json"); dump(features(), "features.json"); dump(oracle(res), "oracle.json"); dump(ROWS, "notes_rows.json")
    dump(res, "assembly_checks.json")


if __name__ == "__main__":
    parts = {"base": base(), "dial": dial()}
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
