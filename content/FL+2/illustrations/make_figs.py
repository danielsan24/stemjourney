#!/usr/bin/env python3
"""The pictures of the card FL+2 "The Claw Game", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/FL+2/illustrations/make_figs.py [name ...]
The syringes are plain solids to scale, the middle home of model.py: 15.2 mm inside, 14 mm from the wings to the thumb rest when pushed in.
Their lines agree with the jaws: thumb rest = 14 mm + 5.5 mm for each line. No picture before page 6 shows the jaws closed on the ball
(a guess picture shows only an arrow and a pale jaw for each of the three answers).
"""
import functools
import json
import math
import os
import sys
from types import SimpleNamespace as NS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("FL+2")
M = P.cad("experiments/FL+2/cad/fl_plus_2.py")
O = json.load(open(os.path.join(ROOT, "experiments", "FL+2", "cad", "oracle.json"), encoding="utf-8"))
P.add("frame", lambda: M.frame(), C.SKY)
P.add("slider", lambda: M.slider(), C.CORAL)
P.features("experiments/FL+2/cad/features.json")
AX = P.num("ax", lambda: M.AX_Z - 0.35)
RAILZ = P.num("railz", lambda: M.BASE_T)
THUMB_SLOT = P.num("thumb_slot", lambda: M.THUMB_SLOT)
WING_SLOT = P.num("wing_slot", lambda: M.WING_SLOT)

# ---------------- bought things, simple and to scale
BORE, OUT = 15.2, 16.6
ML = 1000 / (math.pi * BORE ** 2 / 4)     # mm of travel for one line
L0, WING, WT, TH, TT = 11.0, 77.0, 2.0, 14.0, 2.5   # heights along the syringe: line 0, wings; thumb rest above the wings, its thickness
PLASTIC, SEAL = "#f3f5f7", "#3a3f47"


def _barrel():
    from build123d import Pos
    b = C.turned([(0, 0), (1.2, 0), (2.0, L0 - 2), (OUT / 2, L0 - 1), (OUT / 2, WING), (BORE / 2, WING), (BORE / 2, L0), (0, L0)])
    wings = Pos(0, 0, WING - 0.01) * (C.block(18, 32, WT) - C.cylinder(BORE, WT))
    return b + wings


def _rod():
    h = 77 - L0 + TH - 5 - TT
    return C.block(13, 1.8, h) + C.block(1.8, 13, h)


P.add("barrel", _barrel, "#e8f1f7", id=None)
P.add("seal", lambda: C.cylinder(BORE - 0.2, 5), SEAL, id=None)
P.add("rod", _rod, PLASTIC, id=None)
P.add("thumb", lambda: C.cylinder(22, TT), PLASTIC, id=None)
P.add("tray", lambda: C.block(560, 400, 6), "#efe3cf", id=None)
P.add("table", lambda: C.block(2400, 1400, 4), "#e9edf1", id=None)
P.add("wide tray", lambda: C.block(2400, 1800, 6), "#efe3cf", id=None)       # a scene that looks only at the middle of the tray
P.add("towel", lambda: C.block(120, 170, 9), "#e4dcf0", id=None)
P.add("pot", lambda: C.cup(70, 72, 1.6, d_bottom=54), "#f7e9c4", id=None)
JD, JB, JH, JW = 104.0, 90.0, 150.0, 2.4
P.add("jug", lambda: C.cup(JD, JH, JW, d_bottom=JB), C.GLASS, id=None)


def _handle():
    from build123d import Pos
    b = Pos(0, 0, 30) * (C.block(36, 12, 96) - Pos(-4, 0, 11) * C.block(28, 14, 74))
    return Pos(JD / 2 + 14, 0, 0) * b


P.add("jug handle", _handle, C.GLASS, id=None)


def _level(ml):
    lo, hi = 3.0, JH
    for _ in range(50):
        h = (lo + hi) / 2
        r0 = JB / 2 - JW
        r1 = JB / 2 + (JD - JB) / 2 * h / JH - JW
        v = math.pi * (h - JW) / 3 * (r0 * r0 + r0 * r1 + r1 * r1) / 1000
        lo, hi = (h, hi) if v < ml else (lo, h)
    return h


LEVEL = _level(500)


class Pipe:
    """a round line (tube, rubber band) as triangles in the form cadfig expects from a solid"""

    def __init__(self, pts, r, closed=False, n=16):
        self.v, self.t = [], []
        np = C.np
        p = np.array(pts, float)
        m = len(p)
        up = None
        for i in range(m):
            a, b = p[(i - 1) % m if closed else max(i - 1, 0)], p[(i + 1) % m if closed else min(i + 1, m - 1)]
            d = C._unit(b - a)
            if up is None:
                up = np.array([0, 0, 1.0]) if abs(d[2]) < 0.9 else np.array([1.0, 0, 0])
            u = C._unit(up - d * (up @ d))
            w = np.cross(d, u)
            up = u
            for j in range(n):
                t = 2 * math.pi * j / n
                self.v.append(tuple(p[i] + r * (math.cos(t) * u + math.sin(t) * w)))
        for i in range(m if closed else m - 1):
            q = (i + 1) % m
            for j in range(n):
                a, b, c, d = i * n + j, i * n + (j + 1) % n, q * n + (j + 1) % n, q * n + j
                self.t += [(a, b, c), (a, c, d)]
        if not closed:
            for i, s in ((0, 1), (m - 1, -1)):
                self.v.append(tuple(p[i]))
                k = len(self.v) - 1
                for j in range(n):
                    a, b = i * n + j, i * n + (j + 1) % n
                    self.t.append((k, b, a) if s > 0 else (k, a, b))

    def tessellate(self, tol, ang):
        return [NS(X=float(a), Y=float(b), Z=float(c)) for a, b, c in self.v], self.t


def curve(pts, n=10):
    """a smooth line through the points (Catmull-Rom)"""
    np = C.np
    p = np.array(pts, float)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for k in range(n):
            t = k / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [tuple(v) for v in out] + [tuple(p[-1])]


def pipe(sc, name, pts, r=3.0, colour=C.WATER_TOP, closed=False, smooth=10, **k):
    q = curve(pts, smooth) if smooth else pts
    if os.environ.get("LENGTH"):
        print(name, round(sum(math.dist(a, b) for a, b in zip(q, q[1:]))), "mm")
    P.add(name, Pipe(q, r, closed), colour, id=None)
    return sc.put(name, **k)


class Syringe:
    """tip at `at`; the black ring's edge on line `ring`, `ml` of water in front of it"""

    def __init__(self, sc, at, ring, ml=None, tilt=(), rz=0.0, solid=False):
        k = dict(tilt=list(tilt), rz=rz)
        ml = ring if ml is None else ml
        self.b = sc.put("barrel", at=at, see=True, **k)
        if ml > 0.05:
            n = f"in{ml:g}{'s' if solid else ''}"          # solid: in the frame, so that the frame's thick outer line does not show through
            P.add(n, functools.partial(C.cylinder, BORE - 0.3, ml * ML - 0.1), "#b5dcf4" if solid else C.WATER, id=None)
            sc.put(n, at=self.b.pt((0, 0, L0 + 0.05)), water=not solid, **k)
        z = L0 + ring * ML + 0.1
        self.ring = ring
        self.top = WING + TH + ring * ML                 # top of the thumb rest
        for n, h in (("seal", z), ("rod", z + 5), ("thumb", self.top - TT)):
            sc.put(n, at=self.b.pt((0, 0, h)), **k)

    def at(self, h, ang=0.0, r=OUT / 2):
        a = math.radians(ang)
        return self.b.pt((r * math.cos(a), r * math.sin(a), h))

    def line(self, n, ang=0.0):
        return self.at(L0 + n * ML, ang)

    def marks(self, fr, mid, half=42, hi=10, check=True, bold=None):
        """one short mark for each 1 ml round the own angle `mid`; only the pieces nothing hides"""
        o = ""
        for i in range(hi + 1):
            h = half if i % 5 == 0 else half * 0.62
            run, runs = [], []
            for s in range(11):
                w = self.line(i, mid - h + 2 * h * s / 10)
                if not check or fr.shows(w):
                    run.append(fr.w(w))
                else:
                    runs.append(run)
                    run = []
            for q in runs + [run]:
                if len(q) > 1:
                    o += f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in q)}" fill="none" stroke="{C.INK}" stroke-width="{0.45 if i % 5 == 0 else 0.28}"/>'
        return o


# ---------------- scenes
V = (47, -16)                             # the claw, lying on the tray: one viewpoint
VJ = (16, 0)                              # the jug: one viewpoint
VU = (12, 10)                             # the claw held upright
S = (84, 50)
LIE = [("y", 90)]                         # a syringe lying down, its tip to the left
BALL = (20, -37, 20)


def _ball():
    """a crumpled paper ball 40 mm across, taped"""
    import random
    from build123d import Sphere  # noqa: F401
    import trimesh
    rnd = random.Random(5)
    m = trimesh.creation.icosphere(subdivisions=2, radius=20.0)
    vs = [tuple(c * (1 - 0.07 * rnd.random()) for c in v) for v in m.vertices]
    return NS(tessellate=lambda tol, ang: ([NS(X=float(a), Y=float(b), Z=float(c)) for a, b, c in vs], [tuple(int(i) for i in f) for f in m.faces]))


P.add("ball", _ball(), "#fbf7ea", id=None)


def ground(sc, wide=True, at=(0, 0)):
    if wide:
        sc.put("wide tray", at=(0, 0, -6.1), layer=-2)
    else:
        sc.put("table", at=(at[0], at[1], -10.2), layer=-3)
        sc.put("tray", at=(at[0], at[1], -6.1), layer=-2)


def both(x0, y0, x1, y1):
    """an arrow with two heads"""
    m = ((x0 + x1) / 2, (y0 + y1) / 2)
    return C.arrow(*m, x0, y0) + C.arrow(*m, x1, y1) + f'<path d="M{x0 * 0.7 + x1 * 0.3:.2f},{y0 * 0.7 + y1 * 0.3:.2f}L{x0 * 0.3 + x1 * 0.7:.2f},{y0 * 0.3 + y1 * 0.7:.2f}" stroke="{C.INK}" stroke-width="1.1"/>'


def gap_of(line, pulled):
    return TH + line * ML + ((WING_SLOT - WT) + (THUMB_SLOT - TT) if pulled else 0)


def claw(sc, line, pulled=False, ball=None, band=True, water=True):
    """the claw flat on the tray, its syringe on `line`; pushed: the wings lie on the jaw side of their slot, pulled: on the rail side"""
    f = sc.put("frame")
    s = sc.put("slider", at=(gap_of(line, pulled), 0, RAILZ))
    y = Syringe(sc, (-WING + (WING_SLOT - WT if pulled else 0), 0, AX), line, tilt=LIE, ml=None if water else 0, solid=True)
    if band:
        rubber(sc)
    if ball is not None:
        sc.put("ball", at=ball)
    return f, s, y


def rubber(sc, x0=-37.2, x1=-26.8, z=8.5):
    r = OUT / 2 + 1.4
    yp, zp = 16.8, z
    d = math.hypot(yp, AX - zp)
    a = math.atan2(zp - AX, yp) + math.acos(r / d)        # where the band touches the barrel
    arc = [(r * math.cos(t), AX + r * math.sin(t)) for t in [a + (math.pi - 2 * a) * i / 14 for i in range(15)]]
    one = [(x1, yp - 1.5, zp)] + [(x1, u, v) for u, v in arc] + [(x1, -yp + 1.5, zp)]
    two = [(x0, -yp + 1.5, zp)] + [(x0, u, v) for u, v in reversed(arc)] + [(x0, yp - 1.5, zp)]
    ends = lambda s, a, b: [(a, s * yp, zp), (b, s * yp, zp)]
    pts = one + ends(-1, x1 - 1.5, x0 + 1.5) + two + ends(1, x0 + 1.5, x1 - 1.5)
    return pipe(sc, "band", pts, r=1.4, colour=C.SUN, closed=True, smooth=0)


HY = -112.0                               # the hand syringe lies in front of the claw


def hand_syringe(sc, line, x=-62.0, y=HY):
    return Syringe(sc, (x - 15, y, 10.5), line, tilt=LIE)


def link(sc, x0=-77.0, x1=-77.0, dx=0.0):
    """the water-filled tube from the claw syringe's tip to the hand syringe's tip"""
    turn = [(-122 + 33 * math.cos(math.radians(a)), -56 + 42 * math.sin(math.radians(a)), 19 - 16 * (a - 90) / 480) for a in range(90, 571, 30)]
    pts = [(x0 + 6 + dx, 0, AX), (x0 - 14, -2, AX)] + turn + [(-112, HY + 6, 4), (x1 - 14, HY, 9.6), (x1 + 6, HY, 10.5)]
    return pipe(sc, "tube", pts, smooth=6)


def hands(pic, fr, y, s=1.0):
    """two child's hands on the hand syringe: one round the barrel, one at the thumb rest; both arms come from below, so that the way along the syringe is free"""
    a, b = fr.w(y.at(40, 180)), fr.w(y.at(y.top, 180))
    pic.add(C.hand(a[0] - 1, a[1] + 3.6, s, -105, "pinch"), C.hand(b[0], b[1] + 2.6, s, -62, "pinch"))


def shove(pic, fr, y, kind, d=15.0):
    """the arrow of the hand plunger, in line with the syringe: 'push' ends at the thumb rest, 'pull' starts there"""
    p, q = fr.w(y.at(y.top, 180, 0)), fr.w(y.at(y.top - 40, 180, 0))
    L = math.hypot(p[0] - q[0], p[1] - q[1])
    ux, uy = (p[0] - q[0]) / L, (p[1] - q[1]) / L
    a, b = (p[0] + 1.6 * ux, p[1] + 1.6 * uy), (p[0] + d * ux, p[1] + d * uy)
    if kind == "push":
        a, b = b, a
    pic.arrow(fr, a, b, "hand plunger's thumb rest (" + kind + ")", tip=b)
    pic.add(C.boxed((a[0] + b[0]) / 2 + 2.5, (a[1] + b[1]) / 2 - 5.2, kind))


def holder(pic, fr, s=1.0):
    """a grown-up's hand on the claw's handle"""
    x, y = fr.w((-45, 44, 12))
    pic.add(C.hand(x, y, s, 158, "flat", cuff=C.GROWN))


def seen(fr, points):
    """the visible point with the most visible neighbours in the list"""
    v = [p for p in points if fr.shows(p)]
    return max(v, key=lambda p: sum(math.dist(p, q) < 4 for q in v))


def jug(sc, x=0, y=0, handle=True, towel=False):
    j = sc.put("jug", at=(x, y, 0), see=True)
    if handle:
        sc.put("jug handle", at=(x, y, 0), see=True)
    P.add("jug water", lambda: C.cup_water(JD, JH, LEVEL, JW, d_bottom=JB), C.WATER, id=None)
    sc.put("jug water", at=(x, y, 0), water=True)
    return j


def bubbles(x, y, n=6, s=1.0):
    o = ""
    for i in range(n):
        r = (0.9 + 0.35 * (i % 3)) * s
        o += f'<circle cx="{x + 1.6 * math.sin(i * 2.1) * s:.2f}" cy="{y - i * 2.7 * s:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.WATER_LINE}" stroke-width="0.35"/>'
    return o


# ---------------------------------------------------------------- page 1
def upright(sc, line, pulled, z, x=0.0, ball=None):
    """the claw held by its handle, jaws down; z: height of the jaw tips over the tray. Returns the items and own point -> world point"""
    before = len(sc.items)
    f, s, y = claw(sc, line, pulled, ball=ball)
    R = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]                 # a quarter turn: the jaws, own -y, point down; the syringe faces the reader
    T = C.np.array([x, 20.0, z + 54.0])
    for it in sc.items[before:]:
        it.at = C.np.array(R, float) @ it.at + T
        it.tilt = it.tilt + [("x", 90)]
    return f, s, y, lambda p: tuple(C.np.array(R, float) @ C.np.array(p, float) + T)


def hero():
    sc = C.Scene(P)
    ground(sc, wide=False, at=(40, -20))
    f, s, y, w = upright(sc, 8, False, 24, x=-40)
    sc.put("ball", at=(-11, 0, 19))
    sc.put("pot", at=(118, 60, 0))
    h = Syringe(sc, (72, -86, 11), 0.0, tilt=LIE)
    pts = [w((-71, 0, AX)), w((-90, 0, AX)), w((-122, -14, AX)), (-184, -30, 44), (-176, -62, 8), (-130, -92, 3.2), (-40, -104, 3.2), (40, -90, 8), (66, -86, 11), (78, -86, 11)]
    pipe(sc, "tube", pts, smooth=8)
    pic = C.Picture("hero", "A grown-up's hand holds the blue claw by its handle over a tray. The red moving jaw stands wide open and a paper ball lies on the tray between the jaws. A thin tube full of water leads to a second syringe in a child's hands. A yoghurt pot stands ready.",
                    size=(182, 88), page=1, kind="cover", state=["frame", "slider"], shows_answer=False, hides="the jaws stand open, the ball lies on the tray")
    fr = pic.scene(sc, (20, 8), crop=((8, 0, 63), 206))
    x0, y0 = fr.w(w((8, 56, 6)))
    pic.add(y.marks(fr, 180), h.marks(fr, 180, check=False))
    pic.add(C.hand(x0, y0 - 0.8, 1.55, 32, "flat", cuff=C.GROWN))
    a, b = fr.w(h.at(42, 180)), fr.w(h.at(h.top, 180))
    pic.add(C.hand(a[0], a[1] + 4, 1.45, -70, "pinch"), C.hand(b[0] + 0.5, b[1] + 1.5, 1.45, -8, "pinch"))
    return pic


def parts():
    sc = C.Scene(P)
    f = sc.put("frame", at=(-60, 50, 0))
    s = sc.put("slider", at=(72, 50, 0))
    a = Syringe(sc, (-112, -48, 10), 3, ml=0, tilt=LIE)
    b = Syringe(sc, (-112, -88, 10), 3, ml=0, tilt=LIE)
    coil = [(66 + (25 + 0.9 * t) * math.cos(t), -66 + (22 + 0.9 * t) * math.sin(t), 3 + 0.3 * t) for t in [k * 0.12 for k in range(135)]]
    pipe(sc, "tube", coil, colour="#eaf2f6", smooth=0)
    pic = C.Picture("parts", "Printed: one blue frame with a handle, one red slider. From home: two equal syringes without needles and a thin tube.", size=(86, 80), page=1, kind="bom",
                    state=["frame", "slider"], new=[], shows_answer=False)
    fr = pic.scene(sc, V, room=(8, 2, 8, 2))
    pic.add(a.marks(fr, 180), b.marks(fr, 180))
    pic.pointer(fr, 20, 6, "frame ×1", f.pt((-20, 57, 12)))
    pic.pointer(fr, 67, 6, "slider ×1", s.pt((2.5, -10, 28)))
    pic.pointer(fr, 24, 74.5, "syringe ×2", b.at(55, 180))
    pic.pointer(fr, 66, 74.5, "tube, 50 cm", tuple(C.np.array(coil[91]) + (0, 0, 3)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
A = (82, 43)


def adult_fit1():
    sc = C.Scene(P)
    sc.put("frame")
    s = sc.put("slider", at=(48, 0, RAILZ))
    pic = C.Picture("adult-fit-1", "Test fit 1: the red slider sits on the rail of the blue frame. A double arrow shows that it glides to and fro.", size=A, page=2, kind="inset",
                    state=["frame", "slider"], shows_answer=False, hides="no syringe yet")
    fr = pic.scene(sc, V, room=(0, 2, 5, 0))
    a, b = fr.w((22, -60, 0)), fr.w((74, -60, 0))
    pic.add(both(a[0], a[1] + 2, b[0], b[1] + 2))
    pic.pointer(fr, 75, 33, "rail", (86, -5, 6.2))
    pic.pointer(fr, 71, 6, "slider", s.pt((2.5, 8, 28)))
    return pic


def adult_fit2():
    sc = C.Scene(P)
    f, s, y = claw(sc, 5, band=False, water=False)
    pic = C.Picture("adult-fit-2", "Test fit 2: a dry syringe lies in both seats of the frame, its wings in the wing slot, its thumb rest in the thumb slot of the slider.", size=(82, 50), page=2, kind="inset",
                    state=["frame", "slider"], shows_answer=False, hides="a dry syringe, no water and no ball")
    fr = pic.scene(sc, V, room=(6, 0, 5, 0))
    pic.pointer(fr, 26, 5.2, "wing slot", (1.8, 13.2, 31))
    pic.pointer(fr, 62, 5.2, "thumb slot", s.pt((-2.3, 11.2, 23)))
    pic.pointer(fr, 14, 45, "seat", (-47.5, -11, 25.5))
    pic.pointer(fr, 34, 45, "seat", (-2.5, -11, 31))
    return pic


def adult_ball():
    sc = C.Scene(P)
    sc.put("ball", at=(0, 0, 20))
    pic = C.Picture("adult-ball", "A tight ball of taped paper lies on a ruler. It is 40 mm across, from 0 to 4 cm.", size=(82, 34), page=2, kind="inset", state=[], shows_answer=False, hides="only the ball")
    fr = pic.scene(sc, (90, 0), region=(-40, -23, 64, 22))
    a, b = fr.w((-20, 0, 40)), fr.w((20, 0, 40))
    pic.add(C.ruler(a[0], fr.w((0, -20.5, 0))[1] - 5.0, 7, mm=fr.s, h=7.6))
    k = fr.w((0, 14, 0))[1]
    pic.add(C.label(b[0] + 4, k + 4, "40 mm across", anchor="start"))
    return pic


def adult_setup():
    sc = C.Scene(P)
    ground(sc, wide=False, at=(20, 0))
    jug(sc, -150, 60)
    sc.put("towel", at=(385, 0, -6))
    claw_empty(sc, 0, -40)
    for v in (62, 22):
        Syringe(sc, (96, v, 9), 0, tilt=LIE)
    sc.put("ball", at=(245, -30, 19))
    pipe(sc, "tube", [(160 + (25 + 0.9 * t) * math.cos(t), -110 + (25 + 0.9 * t) * math.sin(t), 3 + 0.3 * t) for t in [k * 0.12 for k in range(135)]], colour="#eaf2f6", smooth=0)
    pipe(sc, "band", [(-110 + 30 * math.cos(t), -110 + 18 * math.sin(t), 2) for t in [k * math.pi / 20 for k in range(40)]], r=4, colour=C.SUN, closed=True, smooth=0)
    pic = C.Picture("adult-setup", "A tray on a table. On it stand a plastic jug with 500 ml of water, the claw, two syringes, the coiled tube, a rubber band and the paper ball. A towel lies next to the tray.", size=(82, 47), page=2, kind="inset",
                    state=["frame", "slider"], shows_answer=False, hides="nothing is joined")
    fr = pic.scene(sc, (32, 0), crop=((80, 0, 22), 385))
    pic.pointer(fr, 46, 6, "500 ml of water", (-130, 20, LEVEL))
    pic.pointer(fr, 72, 14, "towel", (385, 30, 3))
    pic.pointer(fr, 14, 40, "tray", (-150, -140, 0))
    return pic


def claw_empty(sc, x=0, y=0):
    f = sc.put("frame", at=(x, y, 0))
    s = sc.put("slider", at=(x + 40, y, RAILZ))
    return f, s, None


# ---------------------------------------------------------------- page 4: build
def step1():
    sc = C.Scene(P)
    ground(sc)
    f = sc.put("frame")
    s = sc.put("slider", at=(118, 0, RAILZ))
    pic = C.Picture("step-1", "Step 1: the red slider is in front of the open end of the rail, its thumb slot towards the frame. An arrow shows it sliding onto the rail.", size=S, page=4, kind="build", step=1,
                    state=["frame", "slider"], new=[("frame", 1), ("slider", 1)], shows_answer=False, hides="no water yet")
    fr = pic.scene(sc, V, crop=((59, 8, 12), 122))
    pic.arrow(fr, (150, -62, RAILZ), (92, -62, RAILZ), "frame.rail_open_end (slider moves this way)")
    pic.pointer(fr, 68, 5, "thumb slot", s.pt((-2.3, 11.2, 23)))
    pic.pointer(fr, 44, 45, "rail", (70, -5, 6.2))
    pic.pointer(fr, 10, 45, "frame", f.pt((-48, -14, 3)))
    pic.pointer(fr, 75.6, 32, "slider", s.pt((26, 0, 5.9)))
    return pic


def jug_step(n, alt, line, ml, tip, tilt):
    sc = C.Scene(P)
    ground(sc)
    jug(sc)
    y = Syringe(sc, tip, line, ml, tilt=tilt, rz=90)
    pic = C.Picture(f"step-{n}", alt, size=S, page=4, kind="build", step=n, state=[], new=[], no_new_parts_reason="only a syringe and the jug", shows_answer=False, hides="the claw is not in the picture")
    return sc, pic, y


def step2():
    sc, pic, y = jug_step(2, "Step 2: the tip of the hand syringe is deep in the water of the jug. A child's hand pulls the plunger up to line 10.", 10, 10, (-10, 0, 16), [("y", 14)])
    fr = pic.scene(sc, VJ, crop=((8, 0, 104), 172))
    pic.add(y.marks(fr, 180, check=False))
    h = fr.w(y.at(y.top, 0))
    pic.add(C.hand(h[0] + 1, h[1] + 0.5, 1.2, 50, "pinch"))
    a, b = y.at(y.top - 60, 0), y.at(y.top - 6, 0)
    p, q = fr.w(a), fr.w(b)
    pic.arrow(fr, (p[0] - 11, p[1]), (q[0] - 11, q[1]), "plunger (pull up)")
    pic.pointer(fr, 70, 24, "line 10", y.line(10, 225))
    pic.pointer(fr, 14, 40, "tip", y.at(3, 180, 1.5))
    return pic


def step3():
    sc = C.Scene(P)
    y = Syringe(sc, (-58, 0, 90), 9, 9, tilt=[("y", 180)], rz=90)
    y2 = Syringe(sc, (62, 0, 90), 9, 9, tilt=[("y", 180)], rz=90)
    pipe(sc, "tube", [(62, 0, 84), (62, 0, 96), (64, 0, 118), (84, 0, 136), (112, 0, 126), (124, 0, 90), (124, 0, 30), (118, 0, -10)], colour="#eaf2f6", smooth=8)
    pic = C.Picture("step-3", "Step 3, two pictures. Left: the hand syringe points up; a finger taps it, and the air bubble rises to the tip and is pushed out. Right: a grown-up's hand pushes the tube onto the tip, as far as it goes.",
                    size=S, page=4, kind="build", step=3, state=[], new=[], no_new_parts_reason="only the syringe and the tube", shows_answer=False, hides="the claw is not in the picture")
    fr = pic.scene(sc, (6, 0), crop=((6, 0, 52), 128))
    for q in (y, y2):
        pic.add(q.marks(fr, 180, check=False))
    pic.add(f'<path d="M42,1V49" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1.2"/>')
    a = fr.w((-58, 0, 90))
    pic.add(bubbles(a[0], fr.w((0, 0, 72))[1], 2, 0.8), f'<circle cx="{a[0]:.2f}" cy="{a[1] - 2.6:.2f}" r="0.9" fill="#ffffff" stroke="{C.WATER_LINE}" stroke-width="0.35"/>')
    t = fr.w((-49, 0, 60))
    pic.add(C.hand(t[0] + 0.6, t[1], 0.95, 8, "point"))
    pic.add(C.text(t[0] + 11, t[1] - 8, "tap"))
    pic.add(C.arrow(a[0] - 9, 45, a[0] - 9, 33))
    g = fr.w((62, 0, 104))
    pic.add(C.hand(g[0] - 1.6, g[1], 1.15, 172, "pinch", cuff=C.GROWN))
    pic.arrow(fr, (g[0] + 7, g[1] - 4), (g[0] + 7, g[1] + 7), "tube onto the tip")
    return pic


def step4():
    sc = C.Scene(P)
    ground(sc)
    jug(sc, -10)
    end = (-26, 0, 22)
    y = Syringe(sc, (116, 0, 42), 6, 6, rz=90)
    tube_in(sc, (116, 0, 42), end)
    pic = C.Picture("step-4", "Step 4: the tube leads from the hand syringe into the jug, its free end deep in the water. A close-up shows what comes first: bubbles come out of the tube's end. Then a child's hand pulls the plunger back to line 6.", size=S, page=4, kind="build", step=4,
                    state=[], new=[], no_new_parts_reason="only the syringe, the tube and the jug", shows_answer=False, hides="the claw is not in the picture")
    fr = pic.scene(sc, VJ, crop=((14, 0, 110), 172))
    pic.add(y.marks(fr, 180, check=False))
    h = fr.w(y.at(y.top, 0))
    pic.add(C.hand(h[0] + 1, h[1] + 0.5, 1.1, 20, "pinch"))
    p = fr.w(y.at(y.top - 14, 0))
    pic.arrow(fr, (p[0] - 7, p[1] + 11), (p[0] - 7, p[1] + 1), "plunger (pull back)")
    pic.pointer(fr, 75.5, 39, "line 6", y.line(6, 225))
    z = pic.zoom(fr, end, 17, (13.5, 34), 12)
    e = z.w((end[0], 0, end[2]))
    pic.add(bubbles(e[0] - 4.6, e[1] + 4, 5, 1.0))
    pic.add(C.boxed(13.5, 18, "first: push"), C.boxed(55.5, 5, "then: pull"))
    return pic


def tube_in(sc, tip, end):
    x, y, z = tip
    pts = [(x, y, z + 6), (x, y, z - 6), (x - 7, y, z - 24), (x - 24, y, z - 32), (x - 42, y, z - 14), (x - 48, y, z + 40), (x - 64, y, z + 98), (x - 92, y, z + 128), (end[0] + 18, 0, z + 104), (end[0] + 5, 0, 90), (end[0] + 1, 0, 40), end]
    return pipe(sc, "tube", pts, smooth=8)


def step5():
    sc, pic, y = jug_step(5, "Step 5: the tip of the claw syringe is deep in the water. First the plunger goes to line 4 and in again, two times. Then it stops on line 2, as drawn.", 2, 2, (-10, 0, 16), [("y", 14)])
    fr = pic.scene(sc, VJ, crop=((-6, 0, 88), 150))
    pic.add(y.marks(fr, 180, check=False))
    h = fr.w(y.at(y.top, 0))
    pic.add(C.hand(h[0] + 1, h[1] + 0.5, 1.2, 50, "pinch"))
    p, q = fr.w(y.at(y.top - 26, 0)), fr.w(y.at(y.top + 6, 0))
    pic.add(both(p[0] - 8, p[1] + 2, q[0] - 8, q[1] - 2))
    pic._aim(fr, (q[0] - 8, q[1] - 2), (q[0] - 8, q[1] - 2), "plunger (in and out, twice)")
    pic.pointer(fr, 69, 40, "then: line 2", y.line(2, 225))
    pic.add(C.boxed(17, 8, "first: to line 4"), C.boxed(17, 15, "2 times"))
    return pic


# ---------------------------------------------------------------- page 5: try
T = (84, 43)


def step6():
    sc = C.Scene(P)
    ground(sc)
    jug(sc, -30)
    y = Syringe(sc, (-34, 0, 34), 2, 2, tilt=[("y", 22)], rz=90)
    d = C.np.array([math.sin(math.radians(22)), 0, math.cos(math.radians(22))])
    t0 = C.np.array([-34.0, 0, 34.0])
    e = t0 - d * 2
    pipe(sc, "tube", [tuple(e), tuple(e - d * 9), (-50, 0, 12), (-64, 0, 22), (-70, 0, 60), (-72, 0, 120), (-88, 0, 172), (-124, 0, 160), (-150, 0, 80), (-190, 0, 10)], smooth=8)
    pic = C.Picture("step-6", "Step 6: the free end of the tube and the tip of the claw syringe meet deep in the water of the jug. A close-up shows the tube sliding onto the tip. Two grown-up's hands do it.", size=S, page=4, kind="build", step=6,
                    state=[], new=[], no_new_parts_reason="only the syringe, the tube and the jug", shows_answer=False, hides="the claw is not in the picture")
    fr = pic.scene(sc, VJ, crop=((22, 0, 82), 150))
    pic.add(y.marks(fr, 180, check=False))
    h = fr.w(y.at(66, 0))
    pic.add(C.hand(h[0] + 1.0, h[1], 1.1, 55, "pinch", cuff=C.GROWN))
    k = fr.w((-67, 0, 30))
    pic.add(C.hand(k[0], k[1], 1.1, 84, "pinch", cuff=C.GROWN))
    z = pic.zoom(fr, tuple(t0), 17, (65, 26), 17)
    a = z.w(tuple(t0 - d * 11 + C.np.array([-7.5, 0, 0])))
    b = z.w(tuple(t0 + d * 5 + C.np.array([-7.5, 0, 0])))
    pic.arrow(z, a, b, "tube onto the tip", tip=b)
    return pic


def step7():
    sc = C.Scene(P)
    ground(sc)
    f, s, y = claw(sc, 2)
    link(sc)
    pic = C.Picture("step-7", "Step 7: the claw syringe lies in the frame: tip away from the jaws, wings in the wing slot, thumb rest in the thumb slot. The rubber band goes under both posts' heads and over the barrel.", size=T, page=5, kind="build", step=7,
                    state=["frame", "slider"], new=[], no_new_parts_reason="only the syringe and the rubber band are new", shows_answer=False, hides="the jaws are nearly together, with no ball: the start position")
    fr = pic.scene(sc, V, crop=((4, -2, 12), 108))
    pic.add(y.marks(fr, 180))
    e = fr.w((-20, 0, AX + OUT / 2))
    pic.arrow(fr, (e[0], e[1] - 15), (-20, 0, AX + OUT / 2), "claw syringe (down into the seats)", tip=(e[0], e[1] - 1))
    pic.pointer(fr, 48.3, 5.2, "wing slot", (1.8, 13.2, 31))
    pic.pointer(fr, 71.6, 5.2, "thumb slot", s.pt((-2.3, 11.2, 23)))
    pic.pointer(fr, 14.5, 10, "rubber band", (-37.2, 0, AX + OUT / 2 + 2.8))
    pic.pointer(fr, 22, 39.5, "post", (-32, -14, 17))
    pic.pointer(fr, 45, 39.5, "wings", seen(fr, [y.at(WING - 0.05, a, q) for a in range(-180, 180, 6) for q in (15, 13, 11, 9)]))
    pic.pointer(fr, 70, 39.5, "thumb rest", seen(fr, [y.at(y.top - TT - 0.05, a, q) for a in range(-130, -60, 10) for q in (10.5, 9)]))
    return pic


def step8():
    sc = C.Scene(P)
    ground(sc, at=(0, -30))
    f, s, y = claw(sc, 8, ball=BALL)
    hy = hand_syringe(sc, 0)
    link(sc)
    pic = C.Picture("step-8", "Step 8: the hand syringe is pushed right in. The red jaw has moved away and the jaws stand wide open. A second arrow shows the red jaw's way, to the right. The paper ball lies loose between the jaws. A grown-up's hand holds the handle.", size=T, page=5, kind="try", step=8,
                    state=["frame", "slider"], new=[], no_new_parts_reason="only the paper ball is new", shows_answer=False, hides="the jaws are open and the ball lies loose")
    fr = pic.scene(sc, V, crop=((4, -42, 10), 170))
    pic.add(y.marks(fr, 180), hy.marks(fr, 180))
    hands(pic, fr, hy)
    holder(pic, fr)
    shove(pic, fr, hy, "push")
    q = fr.w(s.pt((5, -45, 20)))
    pic.arrow(fr, (q[0] + 1.5, q[1]), (q[0] + 13, q[1] - 2.2), "moving jaw (away from the fixed jaw)", tip=(q[0] + 13, q[1] - 2.2))
    pic.pointer(fr, 69, 6, "moving jaw", s.pt((2.5, -26, 28)))
    return pic


def step9():
    sc = C.Scene(P)
    ground(sc, at=(0, -30))
    f, s, y = claw(sc, 8, ball=BALL)
    hy = hand_syringe(sc, 0)
    link(sc)
    pic = C.Picture("step-9", "Step 9: the start of the pull. The hand plunger is still right in and an arrow at its thumb rest shows the pull. A grown-up's hand holds the claw's handle. The jaws are still open and a question mark stands at the moving jaw.", size=(62, 50), page=5, kind="try", step=9,
                    state=["frame", "slider"], new=[], no_new_parts_reason="nothing new, only the pull", shows_answer=False, hides="the start of the pull; what the jaw does is a question mark")
    fr = pic.scene(sc, V, crop=((-17, -54, 10), 146))
    pic.add(y.marks(fr, 180), hy.marks(fr, 180))
    hands(pic, fr, hy)
    holder(pic, fr)
    shove(pic, fr, hy, "pull")
    q = fr.w(s.pt((2.5, -30, 28)))
    pic.add(C.badge(q[0] + 10.6, q[1] + 1, "?", r=3.8))
    return pic


def guess(k, alt):
    sc = C.Scene(P)
    f = sc.put("frame")
    g = gap_of(8, False)
    if k == "b":
        sc.put("slider", at=(40, 0, RAILZ), ghost=True)
    if k == "c":
        sc.put("slider", at=(g + 13, 0, RAILZ), ghost=True)
    s = sc.put("slider", at=(g, 0, RAILZ))
    sc.put("ball", at=BALL)
    pic = C.Picture("guess-" + k, alt, size=(55, 28), page=5, kind="guess", state=["frame", "slider"], shows_answer=False, hides="one of three guesses, all drawn alike")
    fr = pic.scene(sc, (90, 0), crop=((36, -39, 0), 58))
    j = fr.w((g + 2.5, -47, 31))
    if k == "a":
        pic.add(C.boxed(j[0], j[1] + 6.4, "stays"))
    elif k == "b":
        pic.add(C.arrow(j[0] - 1, j[1] + 6.2, j[0] - 13, j[1] + 6.2))
    else:
        pic.add(C.arrow(j[0] + 1, j[1] + 6.2, j[0] + 13, j[1] + 6.2))
    return pic


# ---------------------------------------------------------------- page 6
HELD = (18.6, -37, 20)


def grip_line():
    return (38.0 - TH - (WING_SLOT - WT) - (THUMB_SLOT - TT)) / ML


def answer():
    sc = C.Scene(P)
    ground(sc, at=(0, -30))
    f, s, y = claw(sc, grip_line(), pulled=True, ball=HELD)
    hy = hand_syringe(sc, O["hand_line_at_grip_ml"])
    link(sc, dx=WING_SLOT - WT)
    pic = C.Picture("answer", "The hand plunger is pulled back to about line 5; an arrow at its thumb rest shows the pull. The red jaw has moved in, and both jaws hold the paper ball.", size=(84, 42), page=6, kind="science", state=["frame", "slider"], shows_answer=True, hides="")
    fr = pic.scene(sc, V, crop=((4, -42, 10), 170))
    pic.add(y.marks(fr, 180), hy.marks(fr, 180))
    hands(pic, fr, hy)
    holder(pic, fr)
    shove(pic, fr, hy, "pull")
    q = fr.w(s.pt((5, -45, 28)))
    pic.add(C.arrow(q[0] + 14.5, q[1] - 1.5, q[0] + 2.5, q[1] + 0.8))
    pic.pointer(fr, 11, 37.5, "line 5", hy.line(5, 180))
    return pic


def science():
    sc = C.Scene(P)
    a = Syringe(sc, (0, 0, 46), 4, tilt=LIE)
    b = Syringe(sc, (0, 0, 0), 5, tilt=LIE)
    arc = [(-14 + 23 * math.cos(math.radians(t)), 0, 23 + 23 * math.sin(math.radians(t))) for t in range(90, 271, 12)]
    pipe(sc, "tube", [(6, 0, 46)] + arc + [(6, 0, 0)], smooth=0)
    pic = C.Picture("science", "The two syringes one above the other, joined by the tube. 1: a hand pulls the plunger of the lower syringe out. 2: a gauge sign marks the water between. 3: two arrows show the room's air pressing the claw plunger in.", size=(80, 34), page=6, kind="science",
                    state=[], shows_answer=True, hides="")
    fr = pic.scene(sc, (0, 0), crop=((59, 0, 23), 102))
    pic.add(a.marks(fr, -90, check=False), b.marks(fr, -90, check=False))
    e = fr.w(a.at(L0 + 4 * ML + 5, 0, 0))
    for dy in (-1.9, 1.9):
        pic.add(C.arrow(e[0] + 13, e[1] + dy, e[0] + 0.4, e[1] + dy, w=0.9, hs=2.8))
    pic.add(C.badge(e[0] + 17, e[1], "3", r=3.0))
    t = fr.w(b.at(b.top, 0, 0))
    pic.add(C.hand(t[0] - 0.5, t[1], 0.85, -14, "pinch"), C.arrow(t[0] - 12, t[1] - 6.4, t[0] - 1, t[1] - 6.4), C.badge(t[0] - 16, t[1] - 6.4, "1", r=3.0))
    k = fr.w((-37, 0, 23))
    pic.add(C.badge(k[0] + 5.6, k[1], "2", r=3.0))
    pic.add(C.label(30, fr.w((0, 0, 32))[1] + 1.4, "claw syringe"), C.label(30, fr.w((0, 0, 14))[1] + 1.4, "hand syringe"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit-1": adult_fit1, "adult-fit-2": adult_fit2, "adult-ball": adult_ball, "adult-setup": adult_setup, 
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8, "step-9": step9,
        "guess-a": lambda: guess("a", "Guess A: the red jaw stays where it is."), "guess-b": lambda: guess("b", "Guess B: the red jaw moves towards the blue jaw."),
        "guess-c": lambda: guess("c", "Guess C: the red jaw moves further away."), "answer": answer, "science": science}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
            print("ok", n, flush=True)
    man.write()

