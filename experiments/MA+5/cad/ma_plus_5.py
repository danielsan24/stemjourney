#!/usr/bin/env python3
"""MA+5 The Oval-Drawing Machine: parametric parts (build123d).

Original design, Apache-2.0 (The StemJourney contributors). The trammel (two sliders in crossed grooves) is a classical geometric
construction; no outside geometry and no outside number was used. No part of another station is used; only the pencil size of MA-1
(experiments/MA-1/cad/ma_1.py:46-49, bore of insert L) is repeated in ../model.py.
Run:  .venv/bin/python experiments/MA+5/cad/ma_plus_5.py

Four files, five parts, all printed as they stand here, no supports:
  cross   x1: lies in the middle of a sheet of paper; two crossed grooves, open at their ends; four thin webs for the tape
  slider  x2: a block with a peg; both are the same; drops into a groove from above
  arm     x1: a flat bar: hole B at its end, holes 1, 2, 3 for slider A, a hole with two cut corners for the pencil holder
  holder  x1: stands on the paper; the arm drops over it onto its shoulder; the pencil slides down through it

The sizes of the mechanism (PB, PA, CROSS_HALF, BLOCK_L, BLOCK_W, GROOVE_FREE, PEG_FREE, BORE, GUIDE_TOP) live in ../model.py.
World (use) frame, for figures: x to the right along the long side of the paper, y away from the reader, z up, paper z = 0, middle of the
cross x = y = 0. machine(parts, hole, t) gives the posed parts with the arm turned to the angle t (degrees; 0 = arm to the right).
"""
import json
import math
import os
import sys

from build123d import Align, Axis, Box, Cone, Cylinder, Plane, Polygon, Pos, Rectangle, RectangleRounded, Rot, chamfer, extrude

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(HERE, ".."))
from cadlib import export_part, stroke_text  # noqa: E402
import model as M  # noqa: E402
import expect as EX  # noqa: E402

OUT = os.path.join(HERE, "out")
BOT = (Align.CENTER, Align.CENTER, Align.MIN)
MACHINE_VAR = 0.15                 # +/-0.15 mm machine variation every fit is checked at
EF = 0.4                           # 45 degree bevel on bed edges: a first-layer lip never narrows a fit

# ---------------- cross (mm) ----------------
FLOOR = 2.0                        # under the grooves
GROOVE_DEEP = 6.0
CROSS_H = FLOOR + GROOVE_DEEP
GROOVE_W = M.BLOCK_W + M.GROOVE_FREE   # 8.4: free sliding fit
RAIL_W = 22.0                      # width of each bar of the cross: 6.8 mm of wall beside the groove
WEB_LEG = 26.0                     # thin webs in the four inner corners: the tape goes on these
WEB_T = 1.6
WEB_END = 6.0                      # width of a web at its ends: no thin points
LEAD = 1.2                         # bevel on the four corners of the crossing: a slider never catches there
FOLD_W, FOLD_DEEP = 3.0, 3.0       # V-notch in the end of each floor: the fold of the paper shows in it
MARK_DEEP, MARK_H = 0.8, 4.4       # letters A and B beside the grooves
# ---------------- slider ----------------
BLOCK_PROUD = 2.0                  # block above the cross: the arm rides on it and clears the cross
BLOCK_H = GROOVE_DEEP + BLOCK_PROUD
NOSE = 1.6                         # bevel on the four upright edges of the block
PEG_D = 6.0
PEG_TIP = 1.0                      # bevel on the peg's tip: lead-in, no sharp edge
# ---------------- arm ----------------
ARM_W, ARM_T, ARM_R = 22.0, 4.0, 5.0
PEG_HOLE = PEG_D + M.PEG_FREE      # 6.4: free turning fit
PEG_UP = 4.0                       # peg above the arm: it stays in its hole when the arm is lifted a little
LABEL_OFF = PEG_HOLE / 2 + 3.9    # middle of a letter or number beside its hole
PEG_H = ARM_T + PEG_UP
ARM_TAIL, ARM_HEAD = 11.0, 14.0    # arm beyond peg B and beyond the pencil
ARM_Z = CROSS_H + BLOCK_PROUD      # underside of the arm above the paper
# ---------------- pencil holder ----------------
KEY = 13.2                         # square that the arm drops over ...
KEY_CUT = 4.0                      # ... with two corners cut off on the outer side: it goes in one way only
KEY_FREE = 0.40                    # free fit: the arm drops on
FOOT_IN, FOOT_OUT, FOOT_Y = 6.6, 13.0, 15.5   # foot: towards the cross, outwards, half its width
KEY_TOP = ARM_Z + ARM_T + 2.0      # the square ends 2 mm above the arm; a round tube goes on
WINDOW_W, WINDOW_H = 10.0, 9.0     # tunnel under the holder: the drawn line passes through and the point can be seen
BORE_IN = 1.0                      # funnel at the top of the bore


def ground(p, amount=EF):
    """bevel on every bed-face edge"""
    return chamfer(p.faces().sort_by(Axis.Z)[0].edges(), amount)


def cross():
    size = 2 * M.CROSS_HALF
    plan = Rectangle(size, RAIL_W) + Rectangle(RAIL_W, size)
    p = extrude(plan, amount=CROSS_H)
    p = ground(p)
    h = RAIL_W / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts = [(sx * x, sy * y) for x, y in web_outline()]
            p += extrude(Polygon(*(pts if sx * sy > 0 else pts[::-1]), align=None), amount=WEB_T)      # counter-clockwise: goes up
    cut = Rectangle(size + 2, GROOVE_W) + Rectangle(GROOVE_W, size + 2) + Rot(0, 0, 45) * Rectangle(*[_crossing()] * 2)
    p -= Pos(0, 0, FLOOR) * extrude(cut, amount=GROOVE_DEEP + 1)
    e = M.CROSS_HALF
    for a in range(4):                                   # V-notches for the folds
        half = FOLD_W / 2 * (FOLD_DEEP + 1) / FOLD_DEEP
        v = Polygon((e - FOLD_DEEP, 0), (e + 1, -half), (e + 1, half), align=None)      # counter-clockwise: goes up
        p -= Rot(0, 0, 90 * a) * extrude(v, amount=FLOOR + 1)
    side = (RAIL_W + GROOVE_W) / 4                       # middle of the wall beside a groove
    for s in (-1, 1):
        p -= Pos(s * (e - 6), side, CROSS_H - MARK_DEEP) * extrude(stroke_text("A", height=MARK_H), amount=MARK_DEEP + 1)
        p -= Pos(side, s * (e - 6), CROSS_H - MARK_DEEP) * extrude(stroke_text("B", height=MARK_H), amount=MARK_DEEP + 1)
    return p


def web_outline():
    """corners of the web in the corner x > 0, y > 0; it reaches 1 mm into the bars"""
    i, e = RAIL_W / 2 - 1, RAIL_W / 2 + WEB_LEG
    j = RAIL_W / 2 + WEB_END
    return [(i, i), (e, i), (e, j), (j, e), (i, e)]


def _crossing():
    """side of the square, turned by 45 degrees, that bevels the four corners of the crossing by LEAD"""
    return (GROOVE_W + LEAD) * math.sqrt(2)


def slider():
    b = Box(M.BLOCK_L, M.BLOCK_W, BLOCK_H, align=BOT)
    b = chamfer(b.edges().filter_by(Axis.Z), NOSE)
    b = ground(b)
    b = chamfer(b.faces().sort_by(Axis.Z)[-1].edges(), EF)
    peg = Cylinder(PEG_D / 2, PEG_H, align=BOT)
    peg = chamfer(peg.edges().sort_by(Axis.Z)[-1:], PEG_TIP)
    return b + Pos(0, 0, BLOCK_H) * peg


def key(grow=0.0):
    """the square with two cut corners, +x = outwards, away from the cross"""
    k = (KEY + grow) / 2
    c = KEY_CUT - grow * (1 - 1 / math.sqrt(2))          # the cut faces have a little more play than the straight ones
    return Polygon((-k, -k), (k - c, -k), (k, -k + c), (k, k - c), (k - c, k), (-k, k), align=None)


def arm():
    """peg B at x = 0, the pencil at x = PB"""
    x0, x1 = -ARM_TAIL, M.PB + ARM_HEAD
    p = extrude(Pos((x0 + x1) / 2, 0) * RectangleRounded(x1 - x0, ARM_W, ARM_R), amount=ARM_T)
    p = ground(p)
    p = chamfer(p.faces().sort_by(Axis.Z)[-1].edges(), EF)
    for x in [0.0] + [M.PB - v for v in M.PA.values()]:
        p -= Pos(x, 0, 0) * Cylinder(PEG_HOLE / 2, ARM_T, align=BOT)
        p -= Pos(x, 0, 0) * Cone(PEG_HOLE / 2 + EF, PEG_HOLE / 2, EF, align=BOT)
    p -= Pos(M.PB, 0, 0) * extrude(key(KEY_FREE), amount=ARM_T)
    rim = [e for e in p.faces().sort_by(Axis.Z)[0].edges() if abs(e.center().X - M.PB) < KEY / 2 + 1 and abs(e.center().Y) < KEY / 2 + 1]
    assert len(rim) == 6, "the lower edge of the hole for the pencil holder"
    p = chamfer(rim, EF)                                 # 45 degree bevel, like the peg holes: no ledge over air
    for x, s in [(0.0, "B")] + [(M.PB - v, k) for k, v in M.PA.items()]:
        p -= Pos(x, LABEL_OFF, ARM_T - MARK_DEEP) * extrude(stroke_text(s, height=MARK_H), amount=MARK_DEEP + 1)
    return p


def holder():
    foot = Pos((FOOT_OUT - FOOT_IN) / 2, 0) * Rectangle(FOOT_OUT + FOOT_IN, 2 * FOOT_Y)
    p = extrude(foot, amount=ARM_Z)
    p = chamfer(p.edges().filter_by(Axis.Z), 2.0)
    p = ground(p)
    p += extrude(key(), amount=KEY_TOP)
    p += Cylinder(KEY / 2, M.GUIDE_TOP, align=BOT)
    p = chamfer(p.edges().sort_by(Axis.Z)[-1:], 0.8)
    p -= Cylinder(M.BORE / 2, M.GUIDE_TOP, align=BOT)
    p -= Pos(0, 0, M.GUIDE_TOP - BORE_IN) * Cone(M.BORE / 2, M.BORE / 2 + BORE_IN, BORE_IN, align=BOT)
    w = WINDOW_W / 2                                      # steep gable, no bridge
    p -= extrude(Plane.XZ * Polygon((-w, 0), (w, 0), (0, WINDOW_H), align=None), amount=FOOT_Y + 1, both=True)
    return p


# ================================================================ use poses
def machine(P, hole="1", t=0.0, pencil=None, with_arm=True):
    """{name: posed part}: cross, slider_a, slider_b, holder, arm"""
    d, r = M.PB - M.PA[hole], math.radians(t)
    c, s = math.cos(r), math.sin(r)
    out = {"cross": P["cross"], "slider_a": Pos(d * c, 0, FLOOR) * P["slider"], "slider_b": Pos(0, -d * s, FLOOR) * Rot(0, 0, 90) * P["slider"],
           "holder": Pos(M.PB * c, M.PA[hole] * s, 0) * Rot(0, 0, t) * P["holder"]}
    if with_arm:
        out["arm"] = Pos(0, -d * s, ARM_Z) * Rot(0, 0, t) * P["arm"]
    return out


def vol(a, b):
    r = a & b
    if r is None:
        return 0.0
    return sum(q.volume for q in r) if isinstance(r, (list, tuple)) else r.volume


def clear_gap(hole, slop=0.0):
    """smallest distance, seen from above, between the holder's foot and the cross (with its webs) over a full turn"""
    from shapely import affinity
    from shapely.geometry import Polygon as SP, box
    e, h = M.CROSS_HALF, RAIL_W / 2
    base = box(-e, -h, e, h).union(box(-h, -e, h, e))
    for sx in (-1, 1):
        for sy in (-1, 1):
            base = base.union(SP([(sx * x, sy * y) for x, y in web_outline()]))
    foot = box(-FOOT_IN, -FOOT_Y, FOOT_OUT, FOOT_Y)
    return min(affinity.translate(affinity.rotate(foot, t, origin=(0, 0)), M.PB * math.cos(math.radians(t)),
                                  M.PA[hole] * math.sin(math.radians(t))).distance(base) for t in range(0, 361)) - slop


def reach(hole):
    """how far the foot gets from the middle: along the paper's long side and along its short side"""
    X = Y = 0.0
    for i in range(0, 721):
        t = math.radians(i / 2)
        for u, v in ((FOOT_OUT, FOOT_Y), (FOOT_OUT, -FOOT_Y)):
            X = max(X, M.PB * math.cos(t) + u * math.cos(t) - v * math.sin(t))
            Y = max(Y, M.PA[hole] * math.sin(t) + u * math.sin(t) + v * math.cos(t))
    return X, Y


def assembly_checks(P):
    out = {}
    C, S, A, H = P["cross"], P["slider"], P["arm"], P["holder"]
    # 1 fits at nominal and with both parts off by the machine variation
    fits = {"slider in a groove": (GROOVE_W, M.BLOCK_W), "peg in an arm hole": (PEG_HOLE, PEG_D), "arm on the pencil holder": (KEY + KEY_FREE, KEY)}
    for n, (hole, part) in fits.items():
        assert 0.35 <= hole - part <= 0.50 + 1e-9, f"{n}: free class"
        assert hole - part - MACHINE_VAR >= 0.2, f"{n}: still free when the opening prints tight"
        out[f"play, {n} (tight, nominal, loose) mm"] = [round(hole - part + v, 2) for v in (-MACHINE_VAR, 0, MACHINE_VAR)]
    for d in (7.0, 8.5):
        assert M.BORE - MACHINE_VAR - d > 0, "every pencil from 7.0 to 8.5 mm slides through"
    out["pencil bore, play for a 7.0 / 8.5 mm pencil"] = [round(M.BORE - 7.0, 2), round(M.BORE - 8.5, 2)]
    # 2 on the solids
    assert all(len(q.solids()) == 1 for q in P.values()), "one body each"
    for x, y in ((30, 0), (0, 30), (0, 0), (M.CROSS_HALF - 4, 0)):
        assert not C.is_inside((x, y, FLOOR + 0.2)) and C.is_inside((x, y, FLOOR - 0.2)), "groove and floor"
    for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = M.CROSS_HALF - FOLD_DEEP / 2
        assert not C.is_inside((x * q, y * q, FLOOR / 2)), "notch for the fold is cut right through the floor"
        q = RAIL_W / 2 + 4
        assert C.is_inside((x * q + y * q, y * q - x * q, WEB_T / 2)), "web for the tape"
    for k, v in {"B": M.PB, **M.PA}.items():
        x = M.PB - v
        assert not A.is_inside((x, 0, ARM_T / 2)) and A.is_inside((x - PEG_HOLE / 2 - 0.3, 0, ARM_T / 2)), f"arm hole {k}"
    for z in (0.5, 12, 30, M.GUIDE_TOP - 0.2):
        assert not H.is_inside((0, 0, z)), "pencil bore is open"
    assert not A.is_inside((M.PB, 0, ARM_T / 2))
    hs = sorted([0.0] + [M.PB - v for v in M.PA.values()])
    land = min(b - a for a, b in zip(hs, hs[1:])) - PEG_HOLE
    side = (ARM_W - KEY - KEY_FREE) / 2
    out["arm: least land between two holes, beside the holder hole mm"] = [round(land, 2), round(side, 2)]
    assert land >= 1.6 and side >= 1.6 and ARM_HEAD - (KEY + KEY_FREE) / 2 >= 1.6
    wall = (KEY - M.BORE) / 2
    out["holder: wall round the bore mm"] = round(wall, 2)
    assert wall >= 1.6
    for q in P.values():
        s = q.bounding_box().size
        assert 30 < max(s.X, s.Y, s.Z) < 170, "no small part; fits every bed"
    # the holder goes into the arm one way only
    for a in (90, 180, 270):
        assert vol(Pos(M.PB, 0, 0) * A, Pos(M.PB, 0, 0) * Pos(M.PB, 0, 0) * Rot(0, 0, a) * extrude(key(), amount=ARM_T)) > 1 or \
            vol(A, Pos(M.PB, 0, 0) * Rot(0, 0, a) * extrude(key(), amount=ARM_T)) > 5, "wrong way round does not go in"
    # 3 posed through the turn
    worst = 0.0
    for k in M.PA:
        for t in range(0, 360, 15):
            b = machine(P, k, t)
            ks = sorted(b)
            for i, x in enumerate(ks):
                assert b[x].bounding_box().min.Z > -0.01, "nothing under the paper"
                for y in ks[i + 1:]:
                    worst = max(worst, vol(b[x], b[y]))
        sl = MACHINE_VAR + (M.PEG_FREE + M.GROOVE_FREE + KEY_FREE) / 2
        out[f"hole {k}: gap holder to cross, all play used up mm"] = round(clear_gap(k, sl), 1)
        assert clear_gap(k, sl) >= 1.0, "the holder never touches the cross"
        out[f"hole {k}: gap between the two sliders mm"] = round(M.gap_of_blocks(M.PB - M.PA[k]), 1)
        assert M.gap_of_blocks(M.PB - M.PA[k]) >= 2.0
        X, Y = reach(k)
        out[f"hole {k}: the foot reaches from the middle (sideways, up-down) mm"] = [round(X, 1), round(Y, 1)]
        assert X < 279.4 / 2 and Y < 210 / 2, "the foot stays on an A4 or a Letter sheet"
        # guided length of a slider at the end of its travel
        g = M.CROSS_HALF - (M.PB - M.PA[k] - M.BLOCK_L / 2)
        out[f"hole {k}: slider still in its groove at the end of its travel mm"] = round(min(g, M.BLOCK_L), 1)
        assert g >= 0.6 * M.BLOCK_L and M.PB - M.PA[k] < M.CROSS_HALF, "it cannot tip or run out while the arm is on"
    assert worst < 1.0, f"parts intersect by {worst} mm3"
    out["largest overlap of two parts over the turn mm3"] = round(worst, 3)
    assert M.BLOCK_L > 2 * (GROOVE_W + LEAD), "a slider is held on both sides of the crossing"
    # 4 the drawn oval, from the posed holders: half width and half height
    for k in M.PA:
        xs = [machine(P, k, t, with_arm=False)["holder"] for t in (0, 90)]
        cx = (xs[0].bounding_box().max.X - FOOT_OUT, xs[1].bounding_box().max.Y - FOOT_OUT)
        assert abs(cx[0] - M.PB) < 0.01 and abs(cx[1] - M.PA[k]) < 0.01
        out[f"hole {k}: oval width x height mm"] = [round(2 * cx[0], 1), round(2 * cx[1], 1)]
    # at the top slider A, at the far side slider B is exactly in the middle of the cross (the explanation on the card)
    top, far = machine(P, "3", 90), machine(P, "3", 0)
    assert abs(top["slider_a"].bounding_box().center().X) < 0.01 and abs(far["slider_b"].bounding_box().center().Y) < 0.01
    # 5 strength: a peg pushed sideways by 50 N at the middle of the arm (abuse: a hand leaning on the arm)
    out["peg bending at a 50 N sideways push MPa"] = round(50 * ARM_T / 2 / (math.pi * PEG_D ** 3 / 32), 1)
    assert 50 * ARM_T / 2 / (math.pi * PEG_D ** 3 / 32) < 12, "well under PLA across the layers"
    # 6 the pencil holder: sideways push (N) at the top of the holder that tips it, held only by its own and half the arm's weight
    g = lambda q: q.volume / 1000 * 1.24
    w = (g(H) + g(A) / 2) * 9.81e-3
    out["sideways push at the holder's top that tips it, nobody holding, N"] = round(w * FOOT_Y / M.GUIDE_TOP, 2)
    out["solid grams"] = {k: round(g(q), 1) for k, q in P.items()}
    return out


def features(P):
    F = []
    add = lambda part, f, xyz, face: F.append({"part": part, "feature": f, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    e, side, h = M.CROSS_HALF, (RAIL_W + GROOVE_W) / 4, RAIL_W / 2
    add("cross", "middle of the crossing", (0, 0, FLOOR), "groove floor")
    for a, n in ((0, "right"), (90, "far"), (180, "left"), (270, "near")):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        add("cross", f"notch for the fold, {n} end", ((e - FOLD_DEEP / 2) * c, (e - FOLD_DEEP / 2) * s, FLOOR), "floor end")
    for s, n in ((1, "right"), (-1, "left")):
        add("cross", f"letter A, {n}", (s * (e - 6), side, CROSS_H), "top")
    for s, n in ((1, "far"), (-1, "near")):
        add("cross", f"letter B, {n}", (side, s * (e - 6), CROSS_H), "top")
    for sx in (-1, 1):
        for sy in (-1, 1):
            add("cross", f"web for the tape, {'far' if sy > 0 else 'near'} {'right' if sx > 0 else 'left'}", (sx * (h + WEB_LEG / 3), sy * (h + WEB_LEG / 3), WEB_T), "top")
    add("slider", "peg", (0, 0, BLOCK_H + PEG_H), "top")
    add("slider", "block", (M.BLOCK_L / 3, 0, BLOCK_H), "top")
    for k, v in {"B": M.PB, **M.PA}.items():
        add("arm", f"hole {k}", (M.PB - v, 0, ARM_T), "top")
        add("arm", f"mark {k}", (M.PB - v, LABEL_OFF, ARM_T), "top")
    add("arm", "hole for the pencil holder", (M.PB, 0, ARM_T), "top")
    add("arm", "cut corners of that hole", (M.PB + KEY / 2 - KEY_CUT / 2, KEY / 2 - KEY_CUT / 2, ARM_T), "top")
    add("holder", "bore for the pencil", (0, 0, M.GUIDE_TOP), "top")
    add("holder", "shoulder the arm rests on", (FOOT_OUT - 2, FOOT_Y - 3, ARM_Z), "top of the foot")
    add("holder", "cut corner", (KEY / 2 - KEY_CUT / 2, KEY / 2 - KEY_CUT / 2, KEY_TOP), "side")
    add("holder", "window to the pencil point", (0, -FOOT_Y, WINDOW_H / 3), "side")
    add("holder", "pencil point", (0, 0, 0), "paper")
    for k in M.PA:
        for t, n in ((0, "right"), (90, "top"), (180, "left"), (270, "bottom")):
            add("assembly", f"oval of hole {k}, {n}", (M.PB * math.cos(math.radians(t)), M.PA[k] * math.sin(math.radians(t)), 0), "paper")
    add("assembly", "eye: straight above the end of the ruler, 30 cm over the paper", (M.PB, 0, 300), "world")
    return F


def oracle(res):
    p = EX.nominal_params(M)
    o = M.homes(p, 20261126, 1000)
    q = lambda k: [round(sorted(x[k] for x in o)[int(f * (len(o) - 1))]) for f in (.05, .5, .95)]
    pct = lambda k: round(100 * sum(1 for x in o if x[k]) / len(o), 1)
    cm = lambda v: round(v / 10)
    return {"width_cm": cm(M.width(p)), "height_1_cm": cm(M.height(p, "1")), "height_2_cm": cm(M.height(p, "2")), "height_3_cm": cm(M.height(p, "3")),
            "height_change_cm": cm(M.height(p, "1") - M.height(p, "3")), "slider_a_moves_cm": cm(M.PA["1"] - M.PA["3"]),
            "pencil_to_b_cm": round(M.PB / 10, 1), "pencil_to_hole_cm": {k: round(v / 10, 1) for k, v in M.PA.items()},
            "oval_mm (width, height)": {k: [2 * M.PB, 2 * v] for k, v in M.PA.items()},
            "read_by_a_child_mm (5th, middle, 95th)": {k: q(k) for k in ("w1", "h1", "w3", "h3", "h2")},
            "homes_percent": {k: pct(k) for k in ("seen", "sleeve", "turns", "predict", "pencil_moves")},
            "sequence": ["hole 1: rounder oval", "hole 3: same width, lower oval", "9-12, hole 2: in between"],
            "eye_position": "straight above the end of the ruler, about 30 cm over the flat paper (named point in features.json); the line lies on the paper, so there is no parallax",
            "_note": "model estimates (experiments/MA+5/model.py), not bench-tested"}


NAMES = {"cross": ("cross", 1), "slider": ("slider", 2), "arm": ("arm", 1), "holder": ("pencil holder", 1)}
MARKS = {"cross": ["A at both ends of one groove", "B at both ends of the other groove", "a V-notch at each of the four ends for the folds of the paper"],
         "slider": ["no letters or numbers"], "arm": ["B at the end hole", "1, 2 and 3 at the holes for slider A"], "holder": ["no letters; two cut corners: the arm goes on one way only"]}
FACE = {"cross": "its smooth underside, grooves up", "slider": "the block, peg up", "arm": "its plain side, letters up", "holder": "its foot, tube up"}
WALLS = {"cross": WEB_T, "slider": PEG_D, "arm": round(M.PA["1"] - M.PA["2"] - PEG_HOLE, 2), "holder": 1.6}
ROLE = {"cross": "frame", "slider": "moving", "arm": "moving", "holder": "moving"}


def write_outputs(P, res):
    dump = lambda o, n: json.dump(o, open(os.path.join(HERE, n), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    pj = []
    for k, q in P.items():
        s = q.bounding_box().size
        pj.append({"id": k, "name": NAMES[k][0], "qty": NAMES[k][1], "bbox_mm": [round(s.X, 2), round(s.Y, 2), round(s.Z, 2)], "min_wall_mm": WALLS[k],
                   "role": ROLE[k], "load_path": k != "cross", "small": False, "marks": MARKS[k], "print_face": FACE[k]})
    dump(pj, "parts.json"); dump(features(P), "features.json"); dump(oracle(res), "oracle.json"); dump(res, "assembly_checks.json")
    dump({"cross": ["cross (two crossed grooves, four thin webs for the tape)", "1", "underside down, grooves up"],
          "slider": ["slider (block with a peg; both are the same)", "2", "block down, peg up"],
          "arm": ["arm (holes B, 1, 2, 3 and one for the pencil holder)", "1", "flat, letters up"],
          "holder": ["pencil holder", "1", "standing on its foot"]}, "notes_rows.json")


if __name__ == "__main__":
    parts = {"cross": cross(), "slider": slider(), "arm": arm(), "holder": holder()}
    checks = assembly_checks(parts)
    for n_, p_ in parts.items():
        export_part(p_, OUT, n_)
        print(n_, p_.bounding_box().size, round(p_.volume / 1000, 2), "cm3")
    write_outputs(parts, checks)
    print("assembly checks: all passed")
    for k_, v_ in checks.items():
        print(f"  {k_}: {v_}")
