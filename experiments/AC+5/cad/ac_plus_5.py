#!/usr/bin/env python3
"""AC+5 The Copycat Comb: parametric parts (build123d) for the activity card. Run:  .venv/bin/python experiments/AC+5/cad/ac_plus_5.py

Original design, redesign from concept: no outside geometry, no outside number.

What it is: a printed arch stands in two printed feet. The comb's bar hangs from two hooks of the arch by two short loops of
string. Three teeth (long, short, long) hang from the bar by three loops of the same size. Everything swings from side to side,
in the plane of the arch, so the child sees it from the front and the arch is stiff that way.

World frame (mm): x along the bar, the child sits at -y, z up, the table at z = 0. Every part is built in its print frame
(flat on the bed); arch and teeth are drawn with their height along +y and stood up by up().
All five loops are the same: tied round the end of a foot (the gauge), so their inner perimeter is 2 x (FOOT_W + FOOT_T).
"""
import importlib.util
import json
import math
import os
import sys

from build123d import (Axis, Polygon, Pos, Rectangle, RectangleRounded, Rot, SlotCenterToCenter,
                       chamfer, extrude)

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(EXP, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cadlib import export_part  # noqa: E402
import check_mesh as CM  # noqa: E402

OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- bought object
STRING_D = (0.5, 1.0, 1.5)      # thin string: thinnest, nominal, thickest allowed
TOL = 0.15                      # printer-to-printer variation of an opening
EDGE_CH = 0.4                   # first-layer chamfer on the bed-face edges

# ---------------------------------------------------------------- arch (height along +y in the print frame)
ARCH_W, ARCH_H, ARCH_T = 170.0, 170.0, 5.0
LEG_W = 9.0                     # leg width in the swing plane
BEAM_H = 8.0
GUSSET = 12.0
HOOK_X = 58.0                   # the two hooks, |x|
SEAT_W = 3.0                    # string seat of a hook: free fit for string up to 1.5 (+1.5)
LIP_W, LIP_H = 2.5, 2.5         # lip that keeps the string on the hook
HOOK_GAP = 3.0                  # way in above the lip: free fit for string up to 1.5 (+1.5)
ARM_T = 4.0                     # arm under the seat
STEM_W = 5.0
SEAT_Y = ARCH_H - BEAM_H - HOOK_GAP - LIP_H     # 156.5: the string's seat above the leg ends

# ---------------------------------------------------------------- foot; its end is also the gauge for the loops
FOOT_W, FOOT_L, FOOT_T = 34.0, 110.0, 3.0
SOCKET_CLR = 0.2                # location fit of a leg in its socket; loose: a turn of tape round the leg
SOCKET_WALL = 2.4
COLLAR_H = 9.0                  # above the plate
GAUGE_ZONE = 10.0               # solid strip at each end where the loops are tied
FOOT_WIN = (22.0, 31.0)         # window to save plastic, one each side of the socket
FOOT_R = 3.0                    # round corners: a loop slides off

# ---------------------------------------------------------------- bar (the comb's back)
BAR_L, BAR_W, BAR_T = 132.0, 16.0, 3.0
TOOTH_X = (-37.0, 0.0, 37.0)
NOTCH_X = (-HOOK_X, *TOOTH_X, HOOK_X)
NOTCH_W, NOTCH_D = 4.0, 1.8     # notch in both edges: free for string up to 1.5 (+2.5), so that a loop can lean 30 degrees in it without bending

# ---------------------------------------------------------------- teeth (y = 0 is the string seat; the tip at y = -L)
TOOTH_T = 8.0
L_LONG, L_SHORT = 95.0, 42.0    # seat to tip
STICK_W = 6.0
HEAD_W, HEAD_UP, HEAD_DOWN = 14.0, 8.0, 12.0
BOB_W = 20.0
BOB_LONG, BOB_SHORT = 46.0, 20.0
SLOT_W = 2.2                    # free fit for string up to 1.5 (+0.7)
SLOT_RUN, SLOT_DROP = 9.0, 4.6  # the slot runs out to the edge and down: the weight keeps the string in the seat
CORNER = 4.0

SMALL_PARTS_MM = 30.0
RHO = 1.24e-3                   # g/mm3, PLA
FILL_TOOTH, FILL_BAR = 0.97, 0.70   # printed mass / solid mass: teeth at 100 % infill, bar with the stock profile; checked against the slicer


def _bed_chamfer(p):
    f = p.faces().sort_by(Axis.Z)[0]
    return chamfer(f.edges(), EDGE_CH)


def _rect(x0, x1, y0, y1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2) * Rectangle(x1 - x0, y1 - y0)


def arch():
    W, H = ARCH_W / 2, ARCH_H
    s = _rect(-W, W, H - BEAM_H, H)
    for k in (-1, 1):
        o = lambda a, b, y0, y1: _rect(min(k * a, k * b), max(k * a, k * b), y0, y1)
        s += o(W - LEG_W, W, 0, H)
        tri = [(k * (W - LEG_W), H - BEAM_H), (k * (W - LEG_W - GUSSET), H - BEAM_H), (k * (W - LEG_W), H - BEAM_H - GUSSET)]
        s += Polygon(*tri[::k], align=None)         # counter-clockwise on both sides: the face looks up
        a = HOOK_X - SEAT_W / 2
        s += o(a - LIP_W, a + SEAT_W + STEM_W, SEAT_Y - ARM_T, SEAT_Y)          # arm
        s += o(a - LIP_W, a, SEAT_Y - ARM_T, SEAT_Y + LIP_H)                    # lip, towards the middle
        s += o(a + SEAT_W, a + SEAT_W + STEM_W, SEAT_Y - ARM_T, H - BEAM_H)     # stem
    return _bed_chamfer(extrude(s, ARCH_T))


def foot():
    p = extrude(RectangleRounded(FOOT_W, FOOT_L, FOOT_R), FOOT_T)
    for k in (-1, 1):
        yc = k * (FOOT_L / 2 - GAUGE_ZONE - FOOT_WIN[1] / 2)
        p -= Pos(0, yc, 0) * extrude(RectangleRounded(*FOOT_WIN, 2.0), FOOT_T * 2, both=True)
    hx, hy = LEG_W + SOCKET_CLR, ARCH_T + SOCKET_CLR
    top = FOOT_T + COLLAR_H
    p += extrude(RectangleRounded(hx + 2 * SOCKET_WALL, hy + 2 * SOCKET_WALL, 1.5), top)
    p -= Pos(0, 0, FOOT_T) * extrude(Rectangle(hx, hy), COLLAR_H + 1)
    rim = [e for e in p.edges() if abs(e.center().Z - top) < 1e-6 and abs(e.center().X) <= hx / 2 + 1e-6 and abs(e.center().Y) <= hy / 2 + 1e-6]
    p = chamfer(rim, EDGE_CH * 2)
    return p


def bar():
    s = RectangleRounded(BAR_L, BAR_W, 2.0)
    for x in NOTCH_X:
        for k in (-1, 1):
            s -= Pos(x, k * BAR_W / 2) * Rectangle(NOTCH_W, 2 * NOTCH_D)
    return _bed_chamfer(extrude(s, BAR_T))


def tooth(kind="long"):
    L, bob = (L_LONG, BOB_LONG) if kind == "long" else (L_SHORT, BOB_SHORT)
    s = Pos(0, (HEAD_UP - HEAD_DOWN) / 2) * RectangleRounded(HEAD_W, HEAD_UP + HEAD_DOWN, 3.0)
    s += _rect(-STICK_W / 2, STICK_W / 2, -L + bob / 2, -HEAD_DOWN + 4)
    s += Pos(0, -L + bob / 2) * RectangleRounded(BOB_W, bob, CORNER)
    ang = math.degrees(math.atan2(-SLOT_DROP, SLOT_RUN))
    n = math.hypot(SLOT_RUN, SLOT_DROP)
    s -= Pos(SLOT_RUN / 2, -SLOT_DROP / 2) * Rot(0, 0, ang) * SlotCenterToCenter(n, SLOT_W)
    return _bed_chamfer(extrude(s, TOOTH_T))


PARTS = {"arch": arch, "foot": foot, "bar": bar, "tooth_long": lambda: tooth("long"), "tooth_short": lambda: tooth("short")}
QTY = {"arch": 1, "foot": 2, "bar": 1, "tooth_long": 2, "tooth_short": 1}


# ================================================================ the hanging geometry
P_IN = 2 * (FOOT_W + FOOT_T)                      # inner perimeter of a loop tied round the foot's end
W_N = BAR_W - 2 * NOTCH_D                         # bar width between two notches


def drops(p_in=P_IN):
    """(hook seat -> bar's underside, bar's top face -> tooth seat), mm, for a loop of this inner perimeter. A loop is a hoop that
    leans about its two cross-strands: over the hook and under the bar, or over the bar and through the tooth's seat."""
    up = (p_in - W_N - 2 * BAR_T - ARCH_T) / 2
    dn = (p_in - W_N - 2 * BAR_T - TOOTH_T) / 2
    return math.sqrt(up ** 2 - ((W_N - ARCH_T) / 2) ** 2) + BAR_T, math.sqrt(dn ** 2 - ((W_N - TOOTH_T) / 2) ** 2) + BAR_T


H_UP, H_DN = drops()
Z_HOOK = FOOT_T + SEAT_Y
Z_BAR = Z_HOOK - H_UP                             # underside of the bar
Z_SEAT = Z_BAR + BAR_T - H_DN                             # the string in a tooth's seat
LEG_X = ARCH_W / 2 - LEG_W / 2


def up(p, t):
    """print frame (height along y, thickness along z) -> standing in the plane y = 0"""
    return Rot(90, 0, 0) * Pos(0, 0, -t / 2) * p


def place_arch():
    return Pos(0, 0, FOOT_T) * up(arch(), ARCH_T)


def place_foot(k):
    return Pos(k * LEG_X, 0, 0) * foot()


def place_bar(dx=0.0, dz=0.0):
    return Pos(dx, 0, Z_BAR + dz) * bar()


def place_tooth(kind, seat_x, seat_z, deg=0.0):
    """deg > 0: the tip swings to +x"""
    return Pos(seat_x, 0, seat_z) * Rot(0, -deg, 0) * up(tooth(kind), TOOTH_T)


def mass_props(p, fill=FILL_TOOTH):
    """(grams, distance seat -> centre of mass mm, turning inertia about the centre of mass g mm2) from the solid x fill"""
    m = p.volume * RHO * fill
    c = p.center()
    I = p.matrix_of_inertia[2][2] * RHO * fill    # about the thickness axis, through the centre of mass
    return m, -c.Y, I


# ================================================================ checks
def vol(a, b):
    x = a & b
    if x is None:
        return 0.0
    return sum(s.volume for s in x.solids()) if hasattr(x, "solids") else 0.0


def model():
    s = importlib.util.spec_from_file_location("ac5_model", os.path.join(EXP, "model.py"))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def inside(p, x, y, z):
    return any(s.is_inside((x, y, z)) for s in p.solids())


def assembly_checks(P):
    out = {}
    # 1 fits at nominal and at +-0.15
    fits = {"string in a bar notch": NOTCH_W, "string in a tooth slot": SLOT_W, "string in a hook seat": SEAT_W, "string over a hook's lip": HOOK_GAP}
    for n, w in fits.items():
        assert w - TOL >= STRING_D[2] + 0.3, n
    lean = math.degrees(math.atan((NOTCH_W - TOL - STRING_D[2]) / BAR_T))
    out["1 a loop can lean in its notch without touching, thickest string, degrees"] = round(lean, 1)
    assert lean > 25
    assert SOCKET_CLR - TOL > 0
    out["1 string openings less the thickest string (1.5 mm), at -0.15 mm"] = {n: round(w - TOL - STRING_D[2], 2) for n, w in fits.items()}
    out["1 leg in its socket: clearance mm at -0.15 / nominal / +0.15"] = [round(SOCKET_CLR + d, 2) for d in (-TOL, 0, TOL)]
    # 2 openings on the solids
    A, B, F, TL, TS = P["arch"], P["bar"], P["foot"], P["tooth_long"], P["tooth_short"]
    for k in (-1, 1):
        assert not inside(A, k * HOOK_X, SEAT_Y + 1, 2.5) and inside(A, k * HOOK_X, SEAT_Y - 2, 2.5), "hook seat"
        assert not inside(A, k * (HOOK_X - 3), SEAT_Y + LIP_H + 1.5, 2.5) and inside(A, k * (HOOK_X - 2.7), SEAT_Y + 1, 2.5), "lip and way in"
        for x in NOTCH_X:
            assert not inside(B, x, k * (BAR_W / 2 - 1), 2) and inside(B, x, k * (BAR_W / 2 - NOTCH_D - 1), 2), "notch"
    assert not inside(F, 0, 0, FOOT_T + 1) and inside(F, 0, 0, 1.5), "socket with a floor"
    for T in (TL, TS):
        assert not inside(T, 0, 0, 3) and not inside(T, 6.5, -6.5 * SLOT_DROP / SLOT_RUN, 3), "slot open to the edge"
        assert inside(T, 0, SLOT_W / 2 + 0.6, 3), "roof over the seat"
    # 3 posed assembly at rest, and swinging (nonlinear model below gives the path; here the solids at its extremes)
    Ap, Fp = place_arch(), [place_foot(-1), place_foot(1)]
    Bp = place_bar()
    teeth = [place_tooth(k, x, Z_SEAT) for k, x in zip(("long", "short", "long"), TOOTH_X)]
    allp = [("arch", Ap), ("foot L", Fp[0]), ("foot R", Fp[1]), ("bar", Bp), ("tooth 1", teeth[0]), ("tooth 2", teeth[1]), ("tooth 3", teeth[2])]
    for i in range(len(allp)):
        for j in range(i + 1, len(allp)):
            assert vol(allp[i][1], allp[j][1]) < 1.0, (allp[i][0], allp[j][0])
    M = model()
    p0 = {**{k: v["value"] for k, v in M.INPUTS.items()}, **{k: v["value"] for k, v in M.ASSUMPTIONS.items()}}
    # the model uses this file's numbers
    ml, dl, Il = mass_props(TL)
    ms, ds, Is = mass_props(TS)
    mb = B.volume * RHO * FILL_BAR
    want = {"m_long": ml, "d_long": dl, "i_long": Il, "m_short": ms, "d_short": ds, "i_short": Is, "m_bar": mb, "h_up": H_UP, "h_dn": H_DN,
            "tip_long": L_LONG, "tip_short": L_SHORT}
    print("CAD numbers for model.py INPUTS:", {k: round(v, 2) for k, v in want.items()})
    for k, v in want.items():
        assert abs(p0[k] - v) <= 0.011 * abs(v), f"model.py {k} = {p0[k]}, CAD {v:.2f}"
    gap = ARCH_W / 2 - LEG_W - TOOTH_X[2] - BOB_W / 2
    collar = gap - (SOCKET_WALL + SOCKET_CLR / 2)
    out["3 way a long tooth's tip can be pushed out: to the leg, to the foot's collar mm"] = [round(gap, 1), round(collar, 1)]
    assert p0["start_mm"] <= gap
    out["3 tips above the table, long / short mm"] = [round(Z_SEAT - L_LONG, 1), round(Z_SEAT - L_SHORT, 1)]
    out["3 long tip above the table when every loop hangs 4 mm longer mm"] = round(Z_SEAT - L_LONG - 8, 1)
    assert Z_SEAT - L_LONG - 8 > 3
    tr = M.nonlinear(p0, T=16.0)                                     # tips, bar and angles against time
    least = {"tooth 1 to tooth 2": 99.0, "tooth 2 to tooth 3": 99.0, "bar to a leg": 99.0, "tooth 3 to the right leg": 99.0}
    import numpy as np
    for n in range(0, len(tr["t"]), 25):                             # 2D outlines are enough: everything moves in one plane
        be, al, th = tr["beta"][n], tr["alpha"][n], tr["theta"][n]
        X = H_UP * math.sin(be)
        left, right = [], []
        for i, L in enumerate((L_LONG, L_SHORT, L_LONG)):
            x0 = TOOTH_X[i] + X + H_DN * math.sin(al[i]); z0 = -H_DN * math.cos(al[i])
            bob = (BOB_LONG, BOB_SHORT, BOB_LONG)[i]
            prof = []
            for s in np.linspace(-HEAD_UP, L, 40):
                w = BOB_W / 2 if s > L - bob else HEAD_W / 2 if s < HEAD_DOWN else STICK_W / 2
                prof.append((z0 - s * math.cos(th[i]), x0 + s * math.sin(th[i]) - w, x0 + s * math.sin(th[i]) + w))
            left.append(prof)
        def gap_between(a, b):
            return min(q[1] - p_[2] for p_ in a for q in b if abs(p_[0] - q[0]) < 3.0)
        least["tooth 1 to tooth 2"] = min(least["tooth 1 to tooth 2"], gap_between(left[0], left[1]))
        least["tooth 2 to tooth 3"] = min(least["tooth 2 to tooth 3"], gap_between(left[1], left[2]))
        least["bar to a leg"] = min(least["bar to a leg"], ARCH_W / 2 - LEG_W - BAR_L / 2 - abs(X))
        least["tooth 3 to the right leg"] = min(least["tooth 3 to the right leg"], ARCH_W / 2 - LEG_W - max(q[2] for q in left[2]))
    out["3 least gaps while swinging from the full start mm"] = {k: round(float(v), 1) for k, v in least.items()}
    assert min(least.values()) > 1.5, least
    # 4 no snap fits; the leg lifts out of its socket by hand
    out["4 snap fits"] = "none: legs lift out, loops slip off, nothing clicks"
    # 5 the numbers of the card
    R = {k: fn(p0) for k, (_, fn, _) in M.RESULTS.items()}
    out["5 model results at nominal"] = {k: round(float(v), 2) for k, v in R.items()}
    # 6 string range: loops tied from 0.5 to 1.5 mm string keep the same inner perimeter
    out["6 loop inner perimeter mm (all five)"] = P_IN
    out["6 loop laid flat, end to end mm"] = P_IN / 2
    assert P_IN / 2 == 37.0 and FOOT_W == 34.0, "the card and model.py quote 37 mm and a 34 mm foot"
    out["6 drops mm: hook to bar, bar to seat"] = [round(H_UP, 2), round(H_DN, 2)]
    # walls
    roof = HEAD_UP - SLOT_W / 2
    assert roof >= 1.6 and HEAD_W / 2 - SLOT_W / 2 >= 1.6 and SOCKET_WALL >= 1.6
    out["2 walls mm: roof over the seat, back of the head, hook arm, collar"] = [round(roof, 2), HEAD_W / 2 - SLOT_W / 2, ARM_T, SOCKET_WALL]
    for n, p in P.items():
        assert max(p.bounding_box().size) >= SMALL_PARTS_MM, n
    out["size of every part, longest side mm"] = {n: round(max(p.bounding_box().size), 1) for n, p in P.items()}
    return out, R, tr


def mass_checks():
    g = {}
    for nm, q in QTY.items():
        m = CM.load(os.path.join(OUT, f"{nm}.stl"))
        e = float(CM.estimate(m, 1.24, 0.2)[0])
        assert e >= 0.25 * abs(m.volume) / 1000 * 1.24, nm
        g[nm] = e
    assert sum(g[n] * q for n, q in QTY.items()) <= 0.9 * 72, "light tier, stock estimate"
    for nm in ("tooth_long", "tooth_short"):                         # 100 % infill
        g[nm] = PARTS[nm]().volume * RHO * FILL_TOOTH
    tot = sum(g[n] * q for n, q in QTY.items())
    zc = (g["arch"] * 105 + g["bar"] * Z_BAR + (2 * g["tooth_long"] + g["tooth_short"]) * Z_HOOK + 2 * g["foot"] * 3) / tot
    push = tot / 1000 * 9.81 * (FOOT_L / 2) / (ARCH_H + FOOT_T)
    side = tot / 1000 * 9.81 * (LEG_X + FOOT_W / 2) / (ARCH_H + FOOT_T)
    return {"7 grams each, teeth solid": {k: round(v, 1) for k, v in g.items()}, "7 total g": round(tot, 1),
            "8 push at the top of the arch that tips it, front to back / side to side N": [round(push, 2), round(side, 2)],
            "8 effective height of the weight mm": round(zc)}


# ================================================================ outputs
PRINT = {
    "arch": ("arch (two hooks for the bar's loops)", "1", "flat on its back"),
    "foot": ("foot (socket for a leg; its end is the gauge for the loops)", "2", "plate on the bed, socket up"),
    "bar": ("bar (the comb's back: five pairs of notches)", "1", "flat"),
    "tooth_long": ("long tooth (slot with the string seat at the top)", "2", "flat"),
    "tooth_short": ("short tooth (the same head)", "1", "flat"),
}
NAMES = {"arch": "arch", "foot": "foot", "bar": "bar", "tooth_long": "long tooth", "tooth_short": "short tooth"}
ROLE = {"arch": "frame", "foot": "frame", "bar": "moving", "tooth_long": "moving", "tooth_short": "moving"}
MARKS = {"arch": [], "foot": [], "bar": ["five pairs of notches 3 mm wide: the two outer pairs for the hanging loops, the three inner pairs for the teeth"],
         "tooth_long": [], "tooth_short": []}
MIN_WALL = {"arch": 2.5, "foot": 2.4, "bar": 4.0, "tooth_long": 5.9, "tooth_short": 5.9}


def features():
    F = []
    add = lambda part, feature, xyz, face: F.append({"part": part, "feature": feature, "xyz": [round(float(v), 2) for v in xyz], "face": face})
    for k, n in ((-1, "left"), (1, "right")):
        add("arch", f"{n} hook: string seat", (k * HOOK_X, SEAT_Y, ARCH_T / 2), "edge")
        add("arch", f"{n} hook: way in above the lip", (k * (HOOK_X - 3), SEAT_Y + LIP_H + HOOK_GAP / 2, ARCH_T / 2), "edge")
        add("arch", f"{n} leg end", (k * LEG_X, 0, ARCH_T / 2), "end")
        add("arch", f"{n} leg, inner side at the long tip's height", (k * (ARCH_W / 2 - LEG_W), Z_SEAT - L_LONG + 10, ARCH_T / 2), "inner edge")
    for i, x in enumerate(NOTCH_X):
        for k, n in ((-1, "front"), (1, "back")):
            add("bar", f"notch {i + 1} {n}", (x, k * (BAR_W / 2 - NOTCH_D), BAR_T), "edge")
    for k, n in ((-1, "front"), (1, "back")):
        add("foot", f"{n} end: tie the loops round here", (0, k * (FOOT_L / 2 - GAUGE_ZONE / 2), FOOT_T), "top")
    add("foot", "socket", (0, 0, FOOT_T + COLLAR_H), "top")
    for nm, L, bob in (("tooth_long", L_LONG, BOB_LONG), ("tooth_short", L_SHORT, BOB_SHORT)):
        add(nm, "string seat", (0, 0, TOOTH_T / 2), "slot")
        add(nm, "slot: way in", (HEAD_W / 2, -HEAD_W / 2 * SLOT_DROP / SLOT_RUN, TOOTH_T / 2), "right edge")
        add(nm, "tip", (0, -L, TOOTH_T / 2), "end")
        add(nm, "wide end, left side (push here)", (-BOB_W / 2, -L + bob / 2, TOOTH_T / 2), "edge")
        add(nm, "wide end, right side (push here)", (BOB_W / 2, -L + bob / 2, TOOTH_T / 2), "edge")
    add("assembly", "arch: stand it up with up(), then add this", (0, 0, FOOT_T), "place_arch()")
    add("assembly", "bar's underside at rest", (0, 0, Z_BAR), "place_bar()")
    for x, n in zip(TOOTH_X, ("left long tooth", "short tooth", "right long tooth")):
        add("assembly", f"{n}: its string seat at rest", (x, 0, Z_SEAT), "place_tooth()")
    add("assembly", "eye of the child: in front, level with the teeth", (0, -400, 90), "front")
    return F


def main():
    P = {n: f() for n, f in PARTS.items()}
    for n, p in P.items():
        assert len(p.solids()) == 1, n
        export_part(p, OUT, n)
    chk, R, tr = assembly_checks(P)
    chk |= mass_checks()
    M = model()
    json.dump(chk, open(os.path.join(HERE, "assembly_checks.json"), "w"), indent=1, ensure_ascii=False)
    json.dump({k: list(v) for k, v in PRINT.items()}, open(os.path.join(HERE, "notes_rows.json"), "w"), indent=1, ensure_ascii=False)
    json.dump([{"id": n, "name": NAMES[n], "qty": QTY[n], "bbox_mm": [round(v, 2) for v in tuple(P[n].bounding_box().size)], "min_wall_mm": MIN_WALL[n],
                "role": ROLE[n], "load_path": n in ("arch", "foot", "bar"), "small": False, "marks": MARKS[n], "print_face": PRINT[n][2]} for n in P],
              open(os.path.join(HERE, "parts.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(features(), open(os.path.join(HERE, "features.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(M.oracle(R, tr), open(os.path.join(HERE, "oracle.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(chk, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
