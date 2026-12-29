#!/usr/bin/env python3
"""AC+3 The String Telephone: parametric parts (build123d) for the activity card. Run:  .venv/bin/python experiments/AC+3/cad/ac_plus_3.py

Original design, redesign from concept: no outside geometry, no outside number.

What it is: two thin cups (one for each child) and one thick cup. Outside size, wall and keyhole are the same; only the floor differs.
cup_thin_strong is a spare version of the thin cup with a 1.2 mm floor: two of them replace both thin cups, only if a 0.8 mm floor prints badly.
The string's knot goes in through the round hole in the floor, slides along the slot to the middle and drops into a dent.
Every part is printed standing on its floor. Part frame (mm): z up from the bed, the floor's outside at z = 0, the rim at z = CUP_H,
the round hole at -y. In use the cup lies on its side: place_cup() turns the rim to the child, the string runs along x.
"""
import importlib.util
import json
import math
import os
import sys

from build123d import Axis, Circle, Pos, Rectangle, Rot, chamfer, extrude, fillet

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402
import check_mesh as CM  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- bought object
STRING_D = (1.0, 1.2, 1.5)      # kitchen string: thinnest allowed, nominal, thickest allowed
KNOT_K = (3.0, 4.5)             # a knot tied two or three times over is this many string widths across (assumed; the grown-up's tug test decides)
TOL = 0.15                      # printer-to-printer variation of an opening
EDGE_CH = 0.4                   # first-layer chamfer on the bed-face edges

# ---------------------------------------------------------------- cups
CUP_D, CUP_H, WALL = 60.0, 30.0, 1.6
FLOOR_THIN, FLOOR_THICK = 0.8, 3.0      # 4 and 15 layers of 0.20 mm
FLOOR_STRONG = 1.2              # spare thin cup: 6 layers
RIM_R = 0.6                     # rounded rim: it touches skin
BOSS_R, BOSS_T = 5.0, 2.0       # thick middle of a thin floor (height from the outside face)
BOSS_STRONG = 2.4               # the same middle on the spare thin cup
DENT_R, DENT_DEEP = 3.5, 0.8    # the dent the knot drops into: free on the largest knot (6.75 mm)
SLOT_W = 2.0                    # free fit for string up to 1.5 (+0.5); a knot of 3.0 mm or more cannot pass
HOLE_D = 8.0                    # round hole: free fit for the largest knot (6.75 mm, +1.25)
HOLE_Y = -10.0                  # its middle
RIBS, RIB_W, RIB_OUT, RIB_H = 6, 2.4, 1.2, 25.0      # raised ribs outside: only on the thick cup, to see and to feel

SMALL_PARTS_MM = 30.0
FULL_PULL = 15.0                # N, a firm tug on the string; more pulls the cup out of a child's fingers (assumed)
USE_PULL = 4.0                  # N, the strongest pull of the model's range
EA_LOW = 500.0                  # N, softest string the grown-up's stretch check lets through: 2 cm on 1 m at a pull of 10 N
STRENGTH = 45.0                 # MPa, printed PLA along its layers (assumed)

# ---------------------------------------------------------------- the room
STRING_L = 4.0                  # m, cup to cup
SMALL_ROOM_L = 3.0              # m, the same in a small room (pages 1 and 2)
FLOPPY_L = 3.5                  # m, one child half a metre nearer
EAR_H = (0.50, 0.70)            # m, ear above the floor, child of 6 to 12 sitting on the floor (assumed)


SIZES = {"thin": (FLOOR_THIN, BOSS_T), "thin_strong": (FLOOR_STRONG, BOSS_STRONG), "thick": (FLOOR_THICK, FLOOR_THICK)}     # floor, middle


def cup(kind="thin"):
    t, top = SIZES[kind]
    p = extrude(Circle(CUP_D / 2), CUP_H)
    p -= Pos(0, 0, t) * extrude(Circle(CUP_D / 2 - WALL), CUP_H)
    if top > t:
        p += extrude(Circle(BOSS_R), top)
    p -= Pos(0, 0, top - DENT_DEEP) * extrude(Circle(DENT_R), DENT_DEEP + 1)
    hole = Pos(0, HOLE_Y) * Circle(HOLE_D / 2)
    slot = Pos(0, HOLE_Y / 2) * Rectangle(SLOT_W, -HOLE_Y) + Circle(SLOT_W / 2)
    p -= extrude(hole + slot, 2 * FLOOR_THICK, both=True)
    p = chamfer(p.faces().sort_by(Axis.Z)[0].edges(), EDGE_CH)
    rim = [e for e in p.edges() if abs(e.bounding_box().min.Z - CUP_H) < 1e-6]
    p = fillet(rim, RIM_R)
    if kind == "thick":
        rib = extrude(Rectangle(2 * RIB_OUT, RIB_W), RIB_H)
        rib = chamfer(rib.faces().sort_by(Axis.Z)[0].edges() + rib.faces().sort_by(Axis.Z)[-1].edges(), EDGE_CH)
        for i in range(RIBS):
            p += Rot(0, 0, 360 * i / RIBS) * Pos(CUP_D / 2, 0, 0) * rib
    return p


PARTS = {"cup_thin": lambda: cup("thin"), "cup_thick": lambda: cup("thick"), "cup_thin_strong": lambda: cup("thin_strong")}
QTY = {"cup_thin": 2, "cup_thick": 1, "cup_thin_strong": 0}      # 0: a spare version, not on the plate
SPARE_QTY = {"cup_thin_strong": 2}                                 # this many in fit_variants.3mf


# ================================================================ in use (mm)
def place_cup(p, x=0.0, z=600.0, side=-1):
    """side -1: the child sits at -x, the rim faces -x, the string leaves the floor towards +x at (x, 0, z). side +1: mirrored.
    The round hole is above the string, so that a floppy string pulls the knot away from it."""
    return Pos(x, 0, z) * Rot(0, 0, 0 if side < 0 else 180) * Rot(0, -90, 0) * Rot(0, 0, 90) * p


def droop(d_m, l_m=STRING_L):
    """how far a string of l_m sags between two hands d_m apart, m (flat curve)"""
    return d_m * math.sqrt(3 / 8 * (l_m / d_m - 1))


# ================================================================ checks
def inside(p, x, y, z):
    return any(s.is_inside((x, y, z)) for s in p.solids())


def model():
    s = importlib.util.spec_from_file_location("ac3_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def floor_stress(pull, t=FLOOR_THIN):
    """MPa at the edge of the thick middle: round plate held at its edge, stiff middle, small bending (no help from stretching)"""
    a, b = CUP_D / 2 - WALL, BOSS_R
    return 3 * pull / (2 * math.pi * t**2) * (2 * a**2 / (a**2 - b**2) * math.log(a / b) - 1)


def assembly_checks(P):
    out = {}
    M = model()
    # 1 fits at nominal and at +-0.15
    knot = (STRING_D[0] * KNOT_K[0], STRING_D[2] * KNOT_K[1])
    assert SLOT_W - TOL - STRING_D[2] >= 0.3 and knot[0] - (SLOT_W + TOL) >= 0.8, "slot: string passes, knot does not"
    assert HOLE_D - TOL - knot[1] >= 0.5 and 2 * DENT_R - TOL - knot[1] >= 0, "hole and dent take the knot"
    out["1 knot across, smallest / largest mm (assumed)"] = [round(k, 2) for k in knot]
    out["1 string in the slot, clearance on the thickest at -0.15 / nominal / +0.15 mm"] = [round(SLOT_W + d - STRING_D[2], 2) for d in (-TOL, 0, TOL)]
    out["1 smallest knot wider than the slot by, at -0.15 / nominal / +0.15 mm"] = [round(knot[0] - SLOT_W - d, 2) for d in (-TOL, 0, TOL)]
    out["1 largest knot through the round hole, clearance at -0.15 / nominal / +0.15 mm"] = [round(HOLE_D + d - knot[1], 2) for d in (-TOL, 0, TOL)]
    out["1 largest knot in the dent, clearance at -0.15 / nominal / +0.15 mm"] = [round(2 * DENT_R + d - knot[1], 2) for d in (-TOL, 0, TOL)]
    # 2 openings and walls on the solids
    for n, p in P.items():
        t, top = SIZES[n[4:]]
        assert not inside(p, 0, HOLE_Y, t / 2) and not inside(p, 0, HOLE_Y / 2, t / 2) and not inside(p, 0, 0, 0.6), "hole, slot, middle open"
        assert inside(p, 2.2, 0, 0.6) and inside(p, -2.2, 0, 0.6) and inside(p, 0, 2.2, 0.6), "seat under the dent"
        assert not inside(p, 2.2, 0, top - 0.3) and inside(p, DENT_R + 0.7, 0, top - 0.3) and inside(p, 0, DENT_R + 0.7, top - 0.3), "dent with a rim round it"
        assert inside(p, 20, 0, t / 2) and not inside(p, 20, 0, t + 0.3), "floor thickness"
        assert max(p.bounding_box().size) >= SMALL_PARTS_MM
    out["2 seat under the knot mm, thin / thick / strong thin cup"] = [round(SIZES[k][1] - DENT_DEEP, 2) for k in ("thin", "thick", "thin_strong")]
    out["2 the knot must rise this far out of its dent before it can slide back mm"] = DENT_DEEP
    out["2 bridge of floor between the round hole and the thick middle mm"] = round(-HOLE_Y - HOLE_D / 2 - BOSS_R, 2)
    out["2 free depth from the knot to the rim mm (largest knot)"] = round(CUP_H - (BOSS_T - DENT_DEEP) - knot[1], 1)
    assert out["2 free depth from the knot to the rim mm (largest knot)"] >= 20
    # 3 posed pair: rims away from each other, floors facing, string axis through both middles
    A = place_cup(P["cup_thin"], 0, 600, -1)
    B = place_cup(P["cup_thin"], STRING_L * 1000, 600, 1)
    a, b = A.bounding_box(), B.bounding_box()
    assert abs(a.max.X) < 1e-6 and abs(a.min.X + CUP_H) < 1e-6 and abs(b.min.X - STRING_L * 1000) < 1e-6
    for q, x in ((A, -0.4), (B, STRING_L * 1000 + 0.4)):
        assert not inside(q, x, 0, 600) and not inside(q, x, 0, 600 - HOLE_Y) and inside(q, x, 0, 600 + HOLE_Y), "round hole above the string"
    # 4 no snap fits
    out["4 snap fits"] = "none: the knot goes in and out through the round hole"
    # 5 the floor holds; the model uses this file's sizes
    s15, s4 = floor_stress(FULL_PULL), floor_stress(USE_PULL)
    out["5 stress in the thin floor MPa: strongest pull in use (4 N) / firm tug (15 N)"] = [round(s4, 1), round(s15, 1)]
    out["5 the same in the 1.2 mm floor of the spare thin cup"] = [round(floor_stress(f, FLOOR_STRONG), 1) for f in (USE_PULL, FULL_PULL)]
    assert s15 < STRENGTH and s4 < STRENGTH / 4
    p0 = M.nominal()
    area = math.pi * HOLE_D**2 / 4 + SLOT_W * (-HOLE_Y - math.sqrt(HOLE_D**2 - SLOT_W**2) / 2) + math.pi * SLOT_W**2 / 8
    want = {"a_mm": CUP_D / 2 - WALL, "wall_mm": WALL, "depth_mm": CUP_H, "t_thin": FLOOR_THIN, "t_thick": FLOOR_THICK, "boss_r": BOSS_R, "boss_t": BOSS_T,
            "length_m": STRING_L, "hole_mm2": area}
    for k, v in want.items():
        assert abs(p0[k] - v) <= 0.02 * abs(v), f"model.py {k} = {p0[k]}, CAD {v:.2f}"
    assert M.FLOPPY_M == FLOPPY_L and M.STRONG == dict(t_thin=FLOOR_STRONG, boss_t=BOSS_STRONG) and M.SMALL_ROOM_M == SMALL_ROOM_L
    # 6 the string in the room: straight, and lying on the floor
    sag = droop(FLOPPY_L)
    flat = [round(1000 * p0["g_per_m"] / 1000 * 9.81 * STRING_L**2 / (8 * f), 0) for f in M.ASSUMPTIONS["pull_n"]["range"]]
    out["6 sag of the straight string mm, pull 0.7 / 4 N"] = flat
    out["6 the floppy string would hang down m, ears are 0.5 to 0.7 m up"] = round(sag, 2)
    assert sag > EAR_H[1] + 0.05, "the floppy string lies on the floor"
    # 7 a cup let go while the string is tight: string stretch -> cup speed -> how far it flies before it lands. All the stretch comes back
    # (cotton gives back less), a third of the string moves along, air drag on the cup's face: an upper estimate
    drag = 0.5 * 1.2 * math.pi * (CUP_D / 2000) ** 2
    for L, room in ((STRING_L, "4 m string"), (SMALL_ROOM_L, "3 m string, small room")):
        m = P["cup_thin"].volume * 1.24e-6 + p0["g_per_m"] / 1000 * L / 3
        fly = {}
        for nm, F in (("strongest pull in use 4 N", USE_PULL), ("firm tug 15 N", FULL_PULL)):
            v = math.sqrt(F**2 * L / EA_LOW / m)
            fly[nm] = [round(v, 1), round(m / drag * math.log(1 + drag / m * v * math.sqrt(2 * EAR_H[1] / 9.81)), 1)]
        out[f"7 a cup let go, {room} that stretches 2 cm per metre at 10 N: speed m/s, flight m (upper estimate)"] = fly
        assert fly["strongest pull in use 4 N"][1] < L / 2, "in use it never reaches the other child"
        # a firm tug, which the card forbids: it lands before the other child at 4 m, about at the other child's feet at 3 m
        assert fly["firm tug 15 N"][1] < (L if L == STRING_L else L + 0.1)
    # 8 loudness
    out["8 shouting into a cup gives at the other ear dB (model)"] = round(M.shout_level(p0))
    out["size of every part, longest side mm"] = {n: round(max(p.bounding_box().size), 1) for n, p in P.items()}
    cad = {"string_m": round(STRING_L), "straight_mm_sag": flat, "floppy_drop_m": round(sag, 2), "shout_db": round(M.shout_level(p0))}
    return out, M, cad


def mass_checks():
    g = {}
    for nm in QTY:
        m = CM.load(os.path.join(OUT, f"{nm}.stl"))
        e = float(CM.estimate(m, 1.24, 0.2)[0])
        assert e >= 0.25 * abs(m.volume) / 1000 * 1.24, nm
        g[nm] = round(e, 1)
    tot = sum(g[n] * q for n, q in QTY.items())
    assert tot <= 0.9 * 72, "light tier"
    return {"9 grams each (volume model)": g, "9 total g": round(tot, 1)}


# ================================================================ outputs
PRINT = {
    "cup_thin": ("thin cup (floor 0.8 mm; keyhole for the string's knot)", "2", "standing on its floor"),
    "cup_thick": ("thick cup (floor 3 mm; the same keyhole; six ribs outside)", "1", "standing on its floor"),
    "cup_thin_strong": ("strong thin cup (floor 1.2 mm; the same keyhole; only if a 0.8 mm floor tears or shows gaps)", "0", "standing on its floor"),
}
NAMES = {"cup_thin": "thin cup", "cup_thick": "thick cup", "cup_thin_strong": "strong thin cup"}
MARKS = {"cup_thin": [], "cup_thick": ["six raised ribs outside, 1.2 mm out, to see and to feel which cup it is"], "cup_thin_strong": []}
MIN_WALL = {"cup_thin": 0.8, "cup_thick": 1.6, "cup_thin_strong": 1.2}


def features():
    F = []
    add = lambda part, feature, xyz, face: F.append({"part": part, "feature": feature, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for n in PARTS:
        t, top = SIZES[n[4:]]
        add(n, "round hole, outside: the knot goes in here", (0, HOLE_Y, 0), "floor, outside")
        add(n, "round hole, inside", (0, HOLE_Y, t), "floor, inside")
        add(n, "slot, halfway", (0, HOLE_Y / 2, 0), "floor, outside")
        add(n, "middle, outside: the string leaves here", (0, 0, 0), "floor, outside")
        add(n, "dent, inside: the knot sits here", (0, 0, top - DENT_DEEP), "floor, inside")
        add(n, "floor, inside, away from the slot", (0, 18, t), "floor, inside")
        add(n, "rim", (0, CUP_D / 2 - WALL / 2, CUP_H), "rim")
        add(n, "wall, outside: hold here", (CUP_D / 2, 0, CUP_H / 2), "wall")
    add("cup_thick", "a rib", (CUP_D / 2 + RIB_OUT, 0, CUP_H / 2), "wall")
    add("assembly", "left cup: middle of its floor, string tight", (0, 0, 600), "place_cup(side=-1)")
    add("assembly", "right cup: middle of its floor, string tight", (STRING_L * 1000, 0, 600), "place_cup(side=+1)")
    add("assembly", "right cup: middle of its floor, string floppy (the string lies on the floor between the children)", (FLOPPY_L * 1000, 0, 600), "place_cup(side=+1)")
    return F


def main():
    P = {n: f() for n, f in PARTS.items()}
    for n, p in P.items():
        assert len(p.solids()) == 1, n
        export_part(p, OUT, n)
    chk, M, cad = assembly_checks(P)
    chk |= mass_checks()
    dump = lambda o, f: json.dump(o, open(os.path.join(HERE, f), "w"), indent=1, ensure_ascii=False)
    dump(chk, "assembly_checks.json")
    dump({k: list(v) for k, v in PRINT.items()}, "notes_rows.json")
    dump([{"id": n, "name": NAMES[n], "qty": QTY[n], "bbox_mm": [round(v, 2) for v in tuple(P[n].bounding_box().size)], "min_wall_mm": MIN_WALL[n],
           "role": "sound", "load_path": True, "small": False, "marks": MARKS[n], "print_face": PRINT[n][2], **({"print_qty": SPARE_QTY[n], "variant": True} if n in SPARE_QTY else {})} for n in P], "parts.json")
    dump(features(), "features.json")
    dump(M.oracle(cad), "oracle.json")
    print(json.dumps(chk, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
