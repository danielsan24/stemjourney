#!/usr/bin/env python3
"""The pictures of the card CH+5 "The Crystal Garden Tray", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/CH+5/illustrations/make_figs.py [name ...]
World frame: the child sits at -y, z up, the table top at z = 0. The tray is the CAD's; the water in it stands as deep as the CAD
says for its ml. Pots, spoon, syringe, bowl and plate are plain solids to scale; the water in a pot is worked out from its ml, also
when the pot is tilted. Before page 6 no picture shows a crystal: a well that has dried is hidden behind a "?".
On page 6 the crystals have the sizes of the model (cad/oracle.json): salt cubes 0.4 to 2.5 mm, Epsom needles from 11 mm.
"""
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (50, 0)                          # the one viewpoint of the hero and of every picture with the tray: the marks in its floor show whole
POTS = (40, 0)                          # page 4, the three pots only: the spoons and the syringe stand clear of the mouths
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("CH+5")
M = P.cad("experiments/CH+5/cad/ch_plus_5.py")
O = json.load(open(os.path.join(ROOT, "experiments", "CH+5", "cad", "oracle.json"), encoding="utf-8"))
I = P.num("nums", lambda: dict(fl=M.FLOOR, wd=M.WELL_D, bev=M.WELL_BEVEL, md=M.MARK_DEEP, wy=M.WELL_Y, pitch=M.PITCH, high=M.HIGH, od=M.WELL_OD, my=M.MARK_Y,
                               d5=M.depth_of(5.0), d10=M.depth_of(10.0), d25=M.depth_of(2.5)))
DEPTH = {5: I["d5"], 10: I["d10"], 2.5: I["d25"]}
WELLS = "SEB"
NAME = {"S": "kitchen salt", "E": "Epsom salt", "B": "baking soda"}
wx = {s: (i - 1) * I["pitch"] for i, s in enumerate(WELLS)}
TABLE, PLATE, PAPER, STEEL, POT, SEAL = "#ead9bd", "#f1f4f7", "#ffffff", "#cfd6dd", "#dcebf3", "#3a3f46"
P.add("tray", lambda: M.tray(), C.PLUM, marks=[I["fl"] - I["md"]], halo=C.PAPER)

PLATE_FLOOR, SHEET = 3.0, 0.6
TZ = PLATE_FLOOR + SHEET                  # the tray stands on the kitchen paper on the plate
P.add("table", lambda: C.block(1400, 900, 20), TABLE, id=None)
P.add("plate", lambda: C.turned([(0, 0), (92, 0), (119, 11), (118, 13), (97, PLATE_FLOOR), (0, PLATE_FLOOR)]), PLATE, id=None)


def dimples(L, W, step=11.0):
    out = []
    for i in range(int(L // step)):
        for j in range(int(W // step)):
            x, y = (i - (L // step - 1) / 2) * step, (j - (W // step - 1) / 2) * step
            out.append(([(x + 1.1 * math.cos(a), y + 1.1 * math.sin(a), SHEET) for a in [math.radians(d) for d in range(0, 360, 60)]], "#c9d0d8"))
    return out


P.add("sheet", lambda: C.block(172, 86, SHEET), PAPER, id=None, label="kitchen paper", decals=dimples(172, 86))
P.add("folded", lambda: C.block(110, 110, 2), PAPER, id=None, decals=[([(x, y, z + 1.4) for x, y, z in q], c) for q, c in dimples(110, 110)])
POT_D, POT_B, POT_H, POT_W = 66.0, 48.0, 60.0, 1.2
P.add("pot", lambda: C.cup(POT_D, POT_H, POT_W, d_bottom=POT_B), POT, id=None)
P.add("bowl", lambda: C.cup(150, 62, 3, d_bottom=84), C.LEAF, id=None)
P.add("bowl_water", lambda: C.cup_water(150, 62, 24, 3, d_bottom=84), C.WATER, id=None)


# ---------------------------------------------------------------- spoon, salts, syringe
def _spoon(b=44.0, w=30.0, L=135.0, d=7.0):
    from build123d import Pos, Sphere, scale
    s = scale(Sphere(1), (b / 2, w / 2, d)) - scale(Sphere(1), (b / 2 - 1.3, w / 2 - 1.3, d - 1.3))
    s = s & (Pos(0, 0, -20) * C.block(200, 200, 20))
    return Pos(0, 0, d) * s + Pos(b / 2 - 1 + (L - b) / 2, 0, d - 1.5) * C.block(L - b, 7, 1.5)


class _heap:
    """a level salt load in the spoon: 1 full, 0.5 its front half (towards the tip), 0.25 half of that; its flat top and its cut sides"""

    def __init__(self, part):
        self.part = part

    def tessellate(self, tol, ang):
        from types import SimpleNamespace as N
        A, B, D, top = 22 - 1.5, 15 - 1.5, 7 - 1.5, 6.6
        a0, a1 = {1.0: (0, 360), 0.5: (90, 270), 0.25: (180, 270)}[self.part]
        n = 48
        v = [(0, 0, top)] + [(A * math.cos(t), B * math.sin(t), top) for t in [math.radians(a0 + (a1 - a0) * i / n) for i in range(n + 1)]]
        f = [(0, i, i + 1) for i in range(1, n + 1)]
        if self.part < 1:
            for t, turn in ((a0, 1), (a1, 0)):                  # the cut sides, a quarter ellipse each
                k, c, q = len(v), math.cos(math.radians(t)), math.sin(math.radians(t))
                v += [(0, 0, top)] + [(A * c * math.cos(u), B * q * math.cos(u), top - D * math.sin(u)) for u in [math.pi / 2 * i / 16 for i in range(17)]]
                f += [((k, k + i, k + i + 1) if turn else (k, k + i + 1, k + i)) for i in range(1, 17)]
        return [N(X=float(x), Y=float(y), Z=float(z)) for x, y, z in v], f


P.add("spoon", lambda: _spoon(), STEEL, id=None)
for _n, _k in (("load1", 1.0), ("load05", 0.5), ("load025", 0.25)):
    P.add(_n, _heap(_k), "#ffffff", id=None)

BORE, ML = 15.9, 1000 / (math.pi * 15.9 ** 2 / 4)          # a 10 ml syringe: mm of plunger travel for 1 ml
P.add("barrel", lambda: C.turned([(0, 0), (1.1, 0), (2.1, 9), (8.9, 11), (8.9, 74), (13, 74), (13, 76), (7.95, 76), (7.95, 12), (1.2, 10), (0.0, 10)]), "#e8f1f7", id=None)
P.add("seal", lambda: C.cylinder(15.7, 6), SEAL, id=None)
P.add("rod", lambda: C.cylinder(9, 62) + C.block(3, 3, 1), "#f3f5f7", id=None)
P.add("thumb", lambda: C.cylinder(20, 2.4), "#f3f5f7", id=None)


def syringe(sc, at, ml, tilt=(), rz=0.0):
    """tip at `at`, the barrel standing up from it; ml of water in it. Returns a function: height along the syringe -> world point"""
    k = dict(tilt=list(tilt), rz=rz)
    b = sc.put("barrel", at=at, see=True, **k)
    z = 12.1 + ml * ML
    if ml:
        P.add(f"syr{ml}", lambda h=ml * ML - 0.2: C.cylinder(15.6, h), C.WATER, id=None)
        sc.put(f"syr{ml}", at=b.pt((0, 0, 12.1)), water=True, **k)
    for n, h in (("seal", z), ("rod", z + 6), ("thumb", z + 68)):
        sc.put(n, at=b.pt((0, 0, h)), **k)
    return lambda h, x=0, y=0: b.pt((x, y, h))


def syringe_scale(fr, at, half=True):
    """the marks of the barrel, drawn on its front: a line for each ml, numbers at 5 and 10"""
    o = ""
    for i in range(0, 11):
        h = 12.1 + i * ML
        a = -150 if i % 5 == 0 else -130
        q = [fr.w(at(h, 8.9 * math.cos(math.radians(d)), 8.9 * math.sin(math.radians(d)))) for d in range(a, -84, 6)]
        o += f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in q)}" fill="none" stroke="{C.INK}" stroke-width="{0.5 if i % 5 == 0 else 0.3}"/>'
    return o


# ---------------------------------------------------------------- pots with their water
def pot(sc, s, at, ml=0.0, tilt=0.0):
    """a pot on the table at (x, y); tilt: leaning to the right (deg), its lower edge on the table"""
    t = [("y", tilt)] if tilt else []
    a = math.radians(tilt)
    p = sc.put("pot", at=(at[0], at[1], POT_B / 2 * math.sin(a)), tilt=t, see=True)
    if ml:
        def inner():
            from build123d import Axis, Pos
            r = lambda z: POT_B / 2 + (POT_D - POT_B) / 2 * z / POT_H - POT_W - 0.05
            g = C.turned([(0, POT_W + 0.05), (r(POT_W), POT_W + 0.05), (r(POT_H - 1), POT_H - 1), (0, POT_H - 1)])
            g = (g.rotate(Axis.Y, tilt) if tilt else g)
            lo, hi, box = 0.0, 90.0, lambda h: Pos(0, 0, -200) * C.block(400, 400, 200 + h)
            for _ in range(24):
                m = (lo + hi) / 2
                w = g & box(m)
                lo, hi = (m, hi) if (w.volume if w else 0) < ml * 1000 else (lo, m)
            return g & box(hi)
        n = f"pw_{ml}_{tilt}"
        P.add(n, inner, C.WATER, id=None)
        sc.put(n, at=p.at, water=True)
    return p


def pot_letter(pic, fr, p, s, size=None, deg=-90, up=0.62):
    """the marker letter on the front of the pot"""
    r = POT_B / 2 + (POT_D - POT_B) / 2 * up
    a = math.radians(deg)
    x, y = fr.w(p.pt((r * math.cos(a), r * math.sin(a), POT_H * up)))
    k = size or max(C.LAB, 26 * fr.s)
    pic.add(C.text(x, y + k * 0.36, s, k, weight=900, extra=' stroke="#ffffff" stroke-width="0.8" paint-order="stroke" stroke-linejoin="round"'))


def tray(sc, water=None, at=(0, 0, 0), plate=True):
    """the tray on its paper on the plate; water: {well: ml}"""
    x, y, z = at
    if plate:
        sc.put("plate", at=(x, y, z))
        sc.put("sheet", at=(x, y, z + PLATE_FLOOR))
        z += TZ
    t = sc.put("tray", at=(x, y, z))
    for s, ml in (water or {}).items():
        d, r, b = DEPTH[ml], I["wd"] / 2 - 0.05, I["bev"]
        n = f"well_{ml}"
        P.add(n, lambda d=d, r=r, b=b: C.turned([(0, 0.05), (r - b, 0.05), (r, b), (r, d), (0, d)]), C.WATER, id=None)
        sc.put(n, at=(x + wx[s], y + I["wy"], z + I["fl"]), water=True)
    return t


def well(t, s, z=None):
    """world point in the middle of well s at the height z over the tray's underside (default: its floor)"""
    return t.pt((wx[s], I["wy"], I["fl"] if z is None else z))


def drops(x0, y0, x1, y1, w=1.3):
    d = f"M{x0:.2f},{y0:.2f}L{x1:.2f},{y1:.2f}"
    return (f'<path d="{d}" stroke="{C.WATER_LINE}" stroke-width="{w + 0.6}" stroke-linecap="round"/><path d="{d}" stroke="{C.WATER_TOP}" stroke-width="{w}" stroke-linecap="round"/>')


def drain(pic, fr, tip, to):
    """the thin stream from the syringe's tip to the water"""
    a, b = fr.w(tip), fr.w(to)
    pic.add(drops(a[0], a[1] + 0.4, a[0], max(b[1], a[1] + 1.2), max(0.7, 2.4 * fr.s)))


def scene(table=True):
    sc = C.Scene(P)
    if table:
        sc.put("table", at=(0, 100, -20.05))
    return sc


def qmark(pic, x, y, r=3.4):
    pic.add(C.badge(x, y, "?", r=r, size=r * 1.6, colour=C.INK))


# ---------------------------------------------------------------- page 1
def hero():
    sc = scene()
    t = tray(sc, {"S": 5, "E": 5, "B": 2.5})
    ps = {s: pot(sc, s, (x, 146), 5) for s, x in (("S", -140), ("E", -60), ("B", 20))}
    tip = well(t, "B", 19)
    q = syringe(sc, tip, 2.5, [("y", 16), ("x", -8)])
    pic = C.Picture("hero", "The dark tray with its three wells S, E and B stands on kitchen paper on a white plate. Wells S and E hold clear water. A child's hand pushes clear water from a syringe into well B. "
                    "Behind the plate stand three pots marked S, E and B.", size=(182, 90), page=1, kind="cover", state=["tray"], shows_answer=False, hides="only clear water: nothing has dried")
    fr = pic.scene(sc, VIEW, crop=((0, 73, 18), 193))
    for s in WELLS:
        pot_letter(pic, fr, ps[s], s)
    drain(pic, fr, tip, well(t, "B", 5))
    pic.add(syringe_scale(fr, q))
    x, y = fr.w(q(12.1 + 2.5 * ML + 70))
    pic.add(C.hand(x - 1, y + 0.6, 1.5, 28, "pinch"))
    pic.pointer(fr, 19, 74, "clear water", well(t, "S", 2 + DEPTH[5]), size=4.4)
    pic.pointer(fr, 164, 62, "syringe", q(50, 8.0, -3), size=4.4)
    pic.pointer(fr, 14, 40, "3 pots", ps["S"].pt((-27.5, -8, 34)), size=4.4)
    return pic


def parts():
    sc = C.Scene(P)
    t = sc.put("tray")
    pic = C.Picture("parts", "The one printed part, the tray, seen from above and in front: three round wells, a letter S, E or B and a 10 mm bar in front of each, and a low rim all round.",
                    size=(98, 62), page=1, kind="bom", state=["tray"], shows_answer=False, hides="an empty tray")
    fr = pic.scene(sc, (52, 0), room=(9, 2, 9, 2))
    pic.pointer(fr, 49, 6.4, "3 wells", well(t, "E"))
    pic.pointer(fr, 13, 55.5, "letter", t.pt((wx["S"] - 12 - 2.6, I["my"], I["fl"])))
    pic.pointer(fr, 57, 55.5, "10 mm bar", t.pt((wx["E"] + 7.4, I["my"] + 0.9, I["fl"])))
    pic.pointer(fr, 84, 55.5, "rim", t.pt((74, -34.5, 6)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_leak():
    sc = scene()
    sc.put("sheet", at=(0, 0, 0))
    t = tray(sc, {s: 10 for s in WELLS}, at=(0, 0, SHEET), plate=False)
    pic = C.Picture("adult-leak", "Leak test: the tray stands on dry kitchen paper with 10 ml of water in every well. The paper and the floor of the tray round the wells must stay dry.",
                    size=(82, 48), page=2, kind="inset", state=["tray"], shows_answer=False, hides="only tap water")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 0), 104))
    pic.pointer(fr, 41, 6, "10 ml in each well", well(t, "E", 2 + DEPTH[10]))
    pic.pointer(fr, 21, 42.5, "paper: dry", (-77, -39, SHEET))
    pic.pointer(fr, 61, 42.5, "tray floor: dry", t.pt((25, -20, 2)))
    return pic


def adult_label():
    pic = C.Picture("adult-label", "Two salt packets. One label says: Ingredients: salt. It has a tick. The other says: Ingredients: salt, E535. It has a cross.", size=(82, 41), page=2, kind="inset", state=[],
                    shows_answer=False, hides="nothing: only packets")
    for x, two, good in ((4, "salt", True), (43, "salt, E535", False)):
        pic.add(f'<path d="M{x},7L{x + 3},3H{x + 35}L{x + 32},7Z" fill="#cddcf0" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>'
                f'<path d="M{x + 32},7L{x + 35},3V34L{x + 32},38Z" fill="#9db7d8" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>'
                f'<rect x="{x}" y="7" width="32" height="31" fill="#e6eef8" stroke="{C.INK}" stroke-width="0.6"/>',
                C.text(x + 16, 14.4, "SALT", 5.6, weight=900),
                f'<rect x="{x + 1.6}" y="17.4" width="28.8" height="12" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>',
                C.text(x + 16, 22, "Ingredients:"), C.text(x + 16, 27.4, two, weight=800),
                (C.tick if good else C.cross)(x + 16, 33.7, 5.6))
    return pic


def adult_table():
    sc = scene()
    t = tray(sc, at=(0, -30, 0))
    ps = {s: pot(sc, s, (x, 128)) for s, x in (("S", -84), ("E", 0), ("B", 84))}
    sc.put("bowl", at=(222, 95, 0))
    sc.put("bowl_water", at=(222, 95, 0), water=True)
    sc.put("folded", at=(212, -75, 0))
    sc.put("spoon", at=(-150, 60, 0), rz=-90)
    b = syringe(sc, (-190, 70, 9), 0, [("x", 90)])
    pic = C.Picture("adult-table", "The table, ready: the empty tray on kitchen paper on the plate, three empty pots marked S, E and B, a syringe, a spoon, a bowl one third full of water and some kitchen paper.",
                    size=(82, 47), page=3, kind="inset", state=["tray"], shows_answer=False, hides="empty tray and pots")
    fr = pic.scene(sc, (58, 0), crop=((24, 14, 0), 282))
    for s in WELLS:
        x, y = fr.w((ps[s].at[0], ps[s].at[1], POT_H))
        pic.add(C.text(x, y + 1.6, s, 4.6, weight=900, extra=' stroke="#ffffff" stroke-width="0.8" paint-order="stroke"'))
    pic.pointer(fr, 68, 5, "bowl", (222, 95, 24))
    pic.pointer(fr, 70, 42.8, "paper", (212, -105, 2))
    pic.pointer(fr, 41, 43.4, "plate", (-20, -136, 8.4))
    pic.pointer(fr, 11.5, 36, "spoon", (-150, -8, 6.9))
    pic.pointer(fr, 10.8, 5, "syringe", b(66, 0, 6))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = scene()
    X = {"S": -140, "E": 0, "B": 140}
    ps = {s: pot(sc, s, (X[s], 0)) for s in WELLS}
    sp = []
    for s, dx, dy, load in (("S", 0, 0, "load05"), ("E", -19, 0, "load1"), ("E", 19, 0, "load05"), ("B", 0, 0, "load025")):
        at = (X[s] + dx, 6 + dy, 104)
        sp.append(sc.put("spoon", at=at, rz=78))
        sc.put(load, at=at, rz=78)
    pic = C.Picture("step-1", "Step 1: three dry, empty pots marked S, E and B. Over pot S a spoon half full of kitchen salt, over pot E one full spoon and one half spoon of Epsom salt, over pot B a spoon with a quarter of baking soda.",
                    size=(182, 56), page=4, kind="build", step=1, state=[], new=[], no_new_parts_reason="only pots, a spoon and the salts; the tray waits on its plate", shows_answer=False, hides="dry white salts in a spoon, no crystal shapes")
    fr = pic.scene(sc, POTS, crop=((40, 0, 60), 218))
    for s, n, a in (("S", "½", "kitchen salt"), ("E", "1½", "Epsom salt"), ("B", "¼", "baking soda")):
        pot_letter(pic, fr, ps[s], s, 9)
        x, y = fr.w((X[s], 0, 0))
        pic.add(C.boxed(x + 30.5, y - 1.5, a, 4.4), C.text(x + 30.5, y - 9, n, 10, weight=900, colour=C.PLUM))
        pic.arrow(fr, (x, y - 28), (x, y - 18.5), f"pot {s} (the salt goes in)", w=1.5, hs=4)
    return pic


T2 = (88, 39)


def step2():
    sc = scene()
    ps = {s: pot(sc, s, (x, 0), ml) for s, x, ml in (("S", -88, 10), ("E", 0, 4), ("B", 88, 0))}
    tip = (13, 0, 26)
    q = syringe(sc, tip, 6, [("y", 18)])
    pic = C.Picture("step-2", "Step 2: a child's hand pushes warm water from the syringe into pot E. Pot S already has its 10 ml. Pot B is next. A close-up shows a full syringe: the front of the dark ring is at the mark 10.",
                    size=T2, page=4, kind="build", step=2, state=[], new=[], no_new_parts_reason="only pots, water and the syringe", shows_answer=False, hides="only water")
    fr = pic.scene(sc, POTS, crop=((45, 0, 62), 168))
    for s in WELLS:
        pot_letter(pic, fr, ps[s], s, 7, -112)
    drain(pic, fr, tip, (tip[0], 0, 6))
    pic.add(syringe_scale(fr, q))
    x, y = fr.w(q(12.1 + 6 * ML + 70))
    pic.add(C.hand(x - 0.8, y + 0.8, 1.15, 24, "pinch"))
    pic.arrow(fr, (x - 9, y + 1), (x - 9, y + 12), "plunger (pushed down)", w=1.3, hs=3.6)
    pic.add(gauge(73.5, 5.0, 10, 17))
    return pic


def gauge(x, y, ml, L):
    """a flat close-up of the syringe standing tip down: where the front of the dark ring stands for `ml`. (x, y): top middle; L: mm for 10 ml"""
    r, k = 4.0, L / 10
    y0 = y + 6 + L                                          # the 0 mark
    z = y0 - ml * k
    o = f'<rect x="{x - 12.5:.2f}" y="{y - 3.2:.2f}" width="25" height="{y0 - y + 11:.2f}" rx="2.2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    top = max(y - 1.6, z - 9)
    o += f'<rect x="{x - 1.9:.2f}" y="{top:.2f}" width="3.8" height="{z - 3 - top:.2f}" fill="#f3f5f7" stroke="{C.INK}" stroke-width="0.35"/>'
    o += f'<rect x="{x - r:.2f}" y="{z:.2f}" width="{2 * r}" height="{y0 - z:.2f}" fill="{C.WATER_TOP}"/>'
    o += f'<path d="M{x - r},{y}V{y0:.2f}L{x - 1},{y0 + 1.6:.2f}V{y0 + 5:.2f}H{x + 1}V{y0 + 1.6:.2f}L{x + r},{y0:.2f}V{y}" fill="none" stroke="{C.INK}" stroke-width="0.5" stroke-linejoin="round"/>'
    o += f'<rect x="{x - r + 0.25:.2f}" y="{z - 3:.2f}" width="{2 * r - 0.5:.2f}" height="3" fill="{SEAL}"/>'
    for i in range(11):
        w = 3.0 if i % 5 == 0 else 1.6
        o += f'<path d="M{x - r:.2f},{y0 - i * k:.2f}h{w}" stroke="{C.INK}" stroke-width="{0.5 if i % 5 == 0 else 0.3}"/>'
    for i in (5, 10):
        o += C.text(x - r - 1.0, y0 - i * k + 1.4, str(i), anchor="end", weight=900 if i == ml else 600)
    return o + C.arrow(x + 9.2, z, x + r + 0.3, z, w=0.9, hs=2.4)


def step3():
    sc = scene()
    ps = {s: pot(sc, s, (x, 0), 10) for s, x in (("S", -88), ("E", 0), ("B", 88))}
    sc.put("spoon", at=(12, 4, 8), rz=0, tilt=[("y", -66)])
    pic = C.Picture("step-3", "Step 3: a child's hand stirs pot E with the spoon. A clock shows one minute. The water in all three pots is clear.", size=T2, page=4, kind="build", step=3,
                    state=[], new=[], no_new_parts_reason="the pots are stirred; nothing new", shows_answer=False, hides="clear water")
    fr = pic.scene(sc, POTS, crop=((45, 0, 62), 168))
    for s in WELLS:
        pot_letter(pic, fr, ps[s], s, 7, -112)
    a = math.radians(66)
    x, y = fr.w((12 + 108 * math.cos(a), 4, 8 + 108 * math.sin(a)))
    pic.add(C.hand(x, y, 1.15, 20, "pinch"))
    cx, cy = fr.w((3, 0, POT_H + 1))
    pic.turn(fr, (3, 0, POT_H + 6), 30, 200, 520, "pot E (round and round with the spoon)", w=1.3, hs=3.6)
    pic.add(clock(75, 13, 8), C.boxed(75, 27, "1 minute"))
    return pic


def clock(x, y, r):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.8"/>'
    for i in range(12):
        a = math.radians(30 * i)
        o += f'<path d="M{x + r * 0.82 * math.sin(a):.2f},{y - r * 0.82 * math.cos(a):.2f}L{x + r * 0.93 * math.sin(a):.2f},{y - r * 0.93 * math.cos(a):.2f}" stroke="{C.INK}" stroke-width="0.45"/>'
    return o + C.flat_turn(x, y, r * 0.58, 90, -258, w=0.9, hs=2.8) + f'<path d="M{x},{y}V{y - r * 0.72:.2f}" stroke="{C.CORAL}" stroke-width="0.7" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="0.7" fill="{C.INK}"/>'


def guess(letter):
    """three wells from above. Every mark is a sign, not a drawing of a crystal"""
    alt = {"a": "Guess A: the same mark, a dot, in all three wells.", "b": "Guess B: a different mark in each well: a dot, a ring and a wave.", "c": "Guess C: all three wells are empty."}[letter]
    pic = C.Picture("guess-" + letter, alt, size=(57, 25), page=4, kind="guess", state=[], shows_answer=False, hides="signs only: dot, ring, wave; no crystal shape")
    for i, s in enumerate(WELLS):
        x, y = 10.5 + i * 18, 10.6
        pic.add(f'<circle cx="{x}" cy="{y}" r="8" fill="{C.PLUM}" stroke="{C.INK}" stroke-width="0.5"/><circle cx="{x}" cy="{y}" r="6.9" fill="#5a3a86" stroke="{C.INK}" stroke-width="0.35"/>',
                C.text(x, 23, s, 4.4, weight=900))
        k = {"a": "dot", "b": ("dot", "ring", "wave")[i], "c": ""}[letter]
        if k == "dot":
            pic.add(f'<circle cx="{x}" cy="{y}" r="3" fill="#ffffff"/>')
        elif k == "ring":
            pic.add(f'<circle cx="{x}" cy="{y}" r="3.8" fill="none" stroke="#ffffff" stroke-width="1.5"/>')
        elif k == "wave":
            pic.add(f'<path d="M{x - 4.4},{y}q1.1,-3.4 2.2,0t2.2,0t2.2,0t2.2,0" fill="none" stroke="#ffffff" stroke-width="1.5" stroke-linecap="round"/>')
    return pic


def step4():
    pic = C.Picture("step-4", "Step 4: on the left pot S is tilted. The tip of the syringe is in the clear water, and the plunger is pulled up. The close-up shows the front of the dark ring at the mark 5. On the right the syringe pushes the water into well S of the tray.",
                    size=(182, 42), page=5, kind="try", step=4, state=["tray"], new=[("tray", 1)], shows_answer=False, hides="only clear water")
    a = scene()
    p = pot(a, "S", (0, 0), 5, 28)
    low = (POT_B / 2 * math.cos(math.radians(28)) - 4, 0, 3.4)
    q = syringe(a, low, 5, [("y", 12)])
    fr = pic.scene(a, VIEW, box=(0, 0, 84, 42), region=region(a, (32, 0, 56), 108, 84, 42))
    pic.under[-1] = C._clipped(pic.under[-1], '<rect x="0" y="0" width="84" height="42"/>')
    pot_letter(pic, fr, p, "S", 8, -128, 0.42)
    pic.add(syringe_scale(fr, q))
    x, y = fr.w(p.pt((-POT_D / 2 + 2, -6, POT_H * 0.8)))
    pic.add(C.hand(x, y, 1.4, 176, "pinch"))
    x, y = fr.w(q(12.1 + 5 * ML + 69))
    pic.add(C.hand(x, y, 1.4, 22, "pinch"))
    pic.arrow(fr, (x - 9, y + 13), (x - 9, y + 1), "plunger (pulled up)", w=1.5, hs=4)
    pic.add(gauge(71, 6, 5, 18))
    b = scene()
    t = tray(b, {"S": 2.5})
    tip = well(t, "S", 17)
    r = syringe(b, tip, 2.5, [("y", 14)])
    f2 = pic.scene(b, VIEW, box=(84, 0, 98, 42), region=region(b, (0, -4, 42), 130, 98, 42))
    pic.under[-1] = C._clipped(pic.under[-1], '<rect x="84" y="0" width="98" height="42"/>') + f'<path d="M84,0V42" stroke="{C.INK}" stroke-width="0.6"/>'
    drain(pic, f2, tip, well(t, "S", 5))
    pic.add(syringe_scale(f2, r))
    x, y = f2.w(r(12.1 + 2.5 * ML + 69))
    pic.add(C.hand(x, y, 1.4, 22, "pinch"))
    pic.arrow(f2, (x - 9, y + 0.6), (x - 9, y + 10.5), "plunger (pushed down)", w=1.5, hs=4)
    pic.add(C.boxed(150, 8, "pot S into well S", 4.4), C.boxed(16, 38, "pull 5 ml", 4.4))
    return pic


def region(sc, at, half, w, h):
    x, y = C.Proj(sc, VIEW).p(at)
    return (x - half, y - half * h / w, x + half, y + half * h / w)


S = (52, 31)


def step5():
    sc = scene()
    sc.put("bowl")
    sc.put("bowl_water", water=True)
    q = syringe(sc, (0, 0, 14), 6, [("y", 14)])
    pic = C.Picture("step-5", "Step 5: the syringe stands with its tip in the bowl of water. A hand pulls the plunger up and pushes it down, two times.", size=S, page=5, kind="try", step=5, state=[], new=[],
                    no_new_parts_reason="the syringe is rinsed", shows_answer=False, hides="only water")
    fr = pic.scene(sc, VIEW, crop=((10, 0, 50), 104))
    pic.add(syringe_scale(fr, q))
    x, y = fr.w(q(12.1 + 6 * ML + 69))
    pic.add(C.hand(x, y, 1.15, 20, "pinch"), C.boxed(8.5, 6.5, "2 ×", 5.6))
    pic.arrow(fr, (11, 24), (11, 12), "plunger (up)", tip=(11, 12), w=1.3, hs=3.6)
    pic.arrow(fr, (17, 12), (17, 24), "plunger (down)", tip=(17, 24), w=1.3, hs=3.6)
    return pic


def step6():
    sc = C.Scene(P)
    t = tray(sc, {s: 5 for s in WELLS})
    pic = C.Picture("step-6", "Step 6: two hands of the grown-up hold the plate with the filled tray, one on each side. A dashed line shows that the plate is level.", size=(68, 31), page=5, kind="try", step=6, state=["tray"], new=[],
                    no_new_parts_reason="the filled tray is carried", shows_answer=False, hides="only clear water")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 1), 178))
    for s, ang in ((-1, 184), (1, -4)):
        x, y = fr.w((s * 109, -10, 10))
        pic.add(C.hand(x, y, 1.15, ang, "pinch", cuff=C.GROWN))
    y = fr.w(t.pt((0, -35.5, 0)))[1] + 2.6                              # just in front of the tray, on the plate
    pic.add(f'<path d="M17,{y:.2f}H51" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.2"/>', C.boxed(34, y + 4.4, "level and slow"), C.boxed(34, 4.3, "only the grown-up"))
    return pic


def step7():
    sc = scene()
    t = tray(sc)
    pic = C.Picture("step-7", "Step 7: the tray from straight above, as in a photo. A question mark lies over each well.", size=(52, 31), page=5, kind="try", step=7, state=["tray"], new=[],
                    no_new_parts_reason="the tray is only looked at", shows_answer=False, hides="a question mark lies over each well")
    fr = pic.scene(sc, (90, 0), crop=((0, 9, 0), 94))
    for s in WELLS:
        x, y = fr.w(well(t, s))
        qmark(pic, x, y, 3.6)
    pic.add(f'<rect x="14.5" y="1.4" width="23" height="7" rx="1.6" fill="{SEAL}" stroke="{C.INK}" stroke-width="0.5"/><circle cx="18.5" cy="4.9" r="1.7" fill="{C.SKY}" stroke="#ffffff" stroke-width="0.5"/>', C.text(29.1, 6.3, "photo", colour="#ffffff"))
    return pic


def record():
    """empty circles to draw in"""
    pic = C.Picture("record", "Nine empty circles to draw in: for each of three days one circle for well S, one for well E and one for well B, and a line for the day.", size=(182, 21.8), page=5, kind="try", state=[],
                    shows_answer=False, hides="empty circles")
    for k in range(3):
        x0 = 2 + k * 60
        if k:
            pic.add(f'<path d="M{x0 - 0.6:.1f},2.4V19.4" stroke="{C.INK}" stroke-width="0.35"/>')
        pic.add(C.text(x0 + 5, 7.4, "day", 4.2), f'<path d="M{x0 + 1},14.5H{x0 + 9.4}" stroke="{C.INK}" stroke-width="0.4"/>')
        for i, s in enumerate(WELLS):
            x = x0 + 18 + i * 16
            pic.add(f'<circle cx="{x}" cy="8.4" r="7.1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>', C.text(x, 20.2, s, 4.8, weight=900))
    return pic


# ---------------------------------------------------------------- page 6
def poly(pts, fill="#ffffff", w=0.2, extra=""):
    return f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}Z" fill="{fill}" stroke="{C.INK}" stroke-width="{w}" stroke-linejoin="round"{extra}/>'


def cubes(cx, cy, R, k, n=95, seed=4):
    """salt crystals from above: squares, some with the steps of a hollow top; edges 0.6 to 2.5 mm, k picture mm for 1 mm"""
    rnd, o, got = random.Random(seed), "", []
    for i in range(9000):
        if len(got) >= n:
            break
        e = min(2.5, max(0.6, rnd.lognormvariate(math.log(1.35), 0.42)))
        a, d = rnd.uniform(0, 6.283), (R - 1.4 * e) * math.sqrt(rnd.random())
        x, y = d * math.cos(a), d * math.sin(a)
        if all(math.hypot(x - u, y - v) > (e + f) * 0.66 for u, v, f in got):
            got.append((x, y, e))
    for x, y, e in got:
        t = rnd.uniform(0, 1.57)
        q = lambda f: [(cx + k * (x + f * e / 2 * (u * math.cos(t) - v * math.sin(t))), cy + k * (y + f * e / 2 * (u * math.sin(t) + v * math.cos(t)))) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        o += poly(q(1), w=0.22)
        if e > 1.3:
            o += poly(q(0.55), "#dfe8f1", 0.13)
    return o


def needles(cx, cy, R, k, seed=11):
    """Epsom needles: long, thin, in two fans that start at the wall; length 11 mm and more, about 1/12 as wide"""
    rnd, o = random.Random(seed), ""
    for a0, n, L0 in ((205, 7, 27), (20, 6, 24), (100, 4, 17)):
        a = math.radians(a0)
        bx, by = (R - 0.8) * math.cos(a), (R - 0.8) * math.sin(a)
        for i in range(n):
            t = a + math.pi + math.radians((i - (n - 1) / 2) * 15 + rnd.uniform(-3, 3))
            L = L0 * rnd.uniform(0.72, 1.05)
            while math.hypot(bx + L * math.cos(t), by + L * math.sin(t)) > R - 0.6 and L > 4:
                L -= 0.5
            if L < 9:
                continue
            w = L / 13 / 2
            u, v = math.cos(t), math.sin(t)
            e = [(0, -w), (L - 2.2 * w, -w), (L, 0), (L - 2.2 * w, w), (0, w)]
            q = [(cx + k * (bx + p * u - s * v), cy + k * (by + p * v + s * u)) for p, s in e]
            o += poly(q, w=0.24)
            m = [(cx + k * (bx + p * u), cy + k * (by + p * v)) for p in (0.4, L - 2)]
            o += f'<path d="M{m[0][0]:.2f},{m[0][1]:.2f}L{m[1][0]:.2f},{m[1][1]:.2f}" stroke="#9fb2c4" stroke-width="0.2"/>'
    return o


def crust(cx, cy, R, k, seed=3):
    """baking soda: a fine, uneven white crust, thicker at the wall"""
    rnd = random.Random(seed)
    def blob(r, wob, x=0.0, y=0.0, n=70):
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        return [(cx + k * (x + r * (1 + wob * (math.sin(3 * t + ph[0]) + 0.7 * math.sin(7 * t + ph[1]) + 0.5 * math.sin(13 * t + ph[2]))) * math.cos(t)),
                 cy + k * (y + r * (1 + wob * (math.sin(3 * t + ph[0]) + 0.7 * math.sin(7 * t + ph[1]) + 0.5 * math.sin(13 * t + ph[2]))) * math.sin(t))) for t in [6.2832 * i / n for i in range(n)]]
    o = poly(blob(R * 0.93, 0.018), "#ffffff", 0.25)
    for x, y, r in HOLES:
        o += poly(blob(r, 0.07, x, y, 40), C.PLUM, 0.25)
    for _ in range(420):
        a, d = rnd.uniform(0, 6.283), R * 0.9 * math.sqrt(rnd.random())
        x, y = d * math.cos(a), d * math.sin(a)
        if any(math.hypot(x - u, y - v) < r * 1.2 for u, v, r in HOLES):
            continue
        o += f'<circle cx="{cx + k * x:.2f}" cy="{cy + k * y:.2f}" r="{rnd.uniform(0.1, 0.24):.2f}" fill="#98a7b7"/>'
    return o


HOLES = ((-6, 4, 1.9), (7, -5, 1.5), (4, 9, 1.0))         # bare spots in the crust
GROW = {"S": cubes, "E": needles, "B": crust}


def answer():
    sc = C.Scene(P)
    t = sc.put("tray")
    pic = C.Picture("answer", "The tray from above after a week. In well S many small square cubes. In well E long thin needles. In well B a fine white crust. The bar in front of each well is 10 mm long.", size=(106, 53), page=6, kind="science",
                    state=["tray"], shows_answer=True)
    fr = pic.scene(sc, (90, 0), box=(2, 11, 102, 40.4))
    for s in WELLS:
        x, y = fr.w(well(t, s))
        pic.add(GROW[s](x, y, I["wd"] / 2 - 1.2, fr.s), C.text(x, 4.9, NAME[s]), C.text(x, 9.7, {"S": "small cubes", "E": "long needles", "B": "white crust"}[s], C.LAB, weight=800))
    return pic


def science():
    """a well cut open, twice, as wide and flat as the real one (40 mm wide, 10 mm deep): much water, then little. 24 pieces of salt in both"""
    pic = C.Picture("science", "Two drawings of a wide, flat well, cut open, with the same 24 pieces of salt. Top: lots of water, with the pieces spread out in it. Bottom: little water; arrows show water going up into the air. 21 pieces have lined up in a square pattern on the floor, 3 are still in the water.",
                    size=(66, 37), page=6, kind="science", state=[], shows_answer=True)
    rnd = random.Random(5)
    x, w, deep, t = 2.5, 40 * 1.02, 10 * 1.02, 1.5                      # inside width and depth of a well, 1.02 picture mm for 1 mm
    dot = lambda u, v: f'<circle cx="{u:.2f}" cy="{v:.2f}" r="0.78" fill="#ffffff" stroke="{C.INK}" stroke-width="0.3"/>'
    n = {}
    for key, top, level in (("lots", 2.6, 8.8), ("little", 22.6, 5.6)):
        y0 = top + deep                                                 # the floor of the well
        pic.add(f'<rect x="{x + t}" y="{y0 - level:.2f}" width="{w}" height="{level}" fill="{C.WATER_TOP}"/><path d="M{x + t},{y0 - level:.2f}h{w}" stroke="{C.WATER_LINE}" stroke-width="0.5"/>',
                f'<path d="M{x},{top}h{t}v{deep}h{w}v{-deep}h{t}v{deep + t}h{-w - 2 * t}Z" fill="{C.PLUM}" stroke="{C.INK}" stroke-width="0.4"/>')
        if key == "lots":
            pts = [(x + t + 2.9 + i * 5.0 + rnd.uniform(-1.3, 1.3), y0 - 1.6 - j * 2.8 + rnd.uniform(-0.5, 0.5)) for i in range(8) for j in range(3)]
        else:
            pts = [(x + t + w / 2 + (i - 3) * 1.6, y0 - 0.95 - j * 1.6) for i in range(7) for j in range(3)] + [(x + t + 5, y0 - 2.6), (x + t + 10.5, y0 - 1.5), (x + t + 34, y0 - 2.4)]
            for u in (8, w / 2, w - 8):
                pic.add(C.arrow(x + t + u, y0 - level - 1.2, x + t + u, 16.6, w=0.8, hs=2.6, colour=C.WATER_LINE))
        n[key] = len(pts)
        pic.add(*[dot(u, v) for u, v in pts])
    assert n["lots"] == n["little"] == 24, n                            # no salt is lost
    tx = 57
    for y, s, c in ((7, "lots of", C.INK), (11.4, "water", C.INK), (18.4, "water", C.WATER_LINE), (22.8, "leaves", C.WATER_LINE), (29.8, "little", C.INK), (34.2, "water", C.INK)):
        pic.add(C.text(tx, y, s, colour=c, weight=800))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-leak": adult_leak, "adult-label": adult_label, "adult-table": adult_table, "step-1": step1, "step-2": step2, "step-3": step3,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7,
        "record": record, "answer": answer, "science": science}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
