#!/usr/bin/env python3
"""The pictures of the card MS+3 "The Stretchy Weighing Scale", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MS+3/illustrations/make_figs.py [name ...]
World frame of the CAD: x right, y into the table (0 = table edge), z up (0 = the hanger's upper face).
The pointer's height for n loads is the CAD's own model value. Marks 3 and 4 are drawn on page 6 only.
Household things (table, book, bands, string, pot, syringe, bowl) are plain solids to scale; bands and string are drawn a little thick.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (14, 24)                           # the one viewpoint of the hero and every step: a little from above and from the right
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MS+3")
M = P.cad("experiments/MS+3/cad/ms_plus_3.py")
I = P.num("nums", lambda: dict(t=M.T, neck=M.NECK_Y, slot=M.SLOT_Y, pt=M.PT, seat=M.SEAT, th=M.TIP_HALF, len=M.PAPER_L - M.FLAP, flap=M.FLAP,
                               tips=[-M.MODEL.tip(M.nominal(), n) for n in range(5)]))
TIPS, NY = I["tips"], -I["neck"]
HANG = I["seat"] + 100                    # from the tips down to the pot's rim
POT_D, POT_H, POT_B = 95.0, 110.0, 70.0
FLOOR = -I["t"] - 700.0                   # the lowest table the card allows
BOOK_Y = 30.0                             # the book's front edge, 3 cm behind the table edge: the taped flap ends at 19 mm
TABLE, WOOD, BAND, PAGES, BOWL, STRING = "#e6cfa6", "#d9b478", "#f0c04a", "#f7f3e6", "#7fbf9b", "#b58a5c"
SW = 52.5                                 # width of an A4 strip
YF = -I["slot"] - 0.76                    # the strip's front face


# ---------------------------------------------------------------- household solids
class V:
    def __init__(self, p):
        self.X, self.Y, self.Z = map(float, p)


class Tube:
    """a round thread along a smooth path (closed or open), as a mesh"""

    def __init__(self, pts, r, closed=True, n=16, step=7):
        q = [np.array(p, float) for p in pts]
        m = len(q)
        path = []
        for i in range(m if closed else m - 1):
            a, b, c, d = ((q[(i + k) % m] for k in (-1, 0, 1, 2)) if closed else (q[max(i - 1, 0)], q[i], q[i + 1], q[min(i + 2, m - 1)]))
            for t in np.arange(step) / step:
                path.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        if not closed:
            path.append(q[-1])
        path = np.array(path)
        k = len(path)
        tan = np.array([(path[(i + 1) % k] - path[i - 1]) if closed else (path[min(i + 1, k - 1)] - path[max(i - 1, 0)]) for i in range(k)])
        tan /= np.linalg.norm(tan, axis=1)[:, None]
        u = np.cross(tan[0], [0.31, 0.77, 0.55])
        self.v, self.f = [], []
        for i in range(k):
            u = u - tan[i] * (u @ tan[i])
            u /= np.linalg.norm(u)
            w = np.cross(tan[i], u)
            self.v += [path[i] + r * (math.cos(2 * math.pi * j / n) * u + math.sin(2 * math.pi * j / n) * w) for j in range(n)]
        shift = 0
        if closed:                                               # the frame turns on the way round: join it to the nearest corner
            shift = min(range(n), key=lambda s: np.linalg.norm(self.v[(k - 1) * n] - self.v[s]))
        for i in range(k if closed else k - 1):
            for j in range(n):
                a, b = i * n + j, i * n + (j + 1) % n
                i2, s = ((i + 1) % k, shift if i == k - 1 else 0)
                c, d = i2 * n + (j + s) % n, i2 * n + (j + 1 + s) % n
                self.f += [(a, b, d), (a, d, c)]
        if not closed:
            for ring, rev in ((0, True), (k - 1, False)):
                for j in range(1, n - 1):
                    t = (ring * n, ring * n + j, ring * n + j + 1)
                    self.f.append(t[::-1] if rev else t)

    def tessellate(self, tol, ang):
        return [V(p) for p in self.v], self.f


def tube(name, pts, r, col, **k):
    return P.add(name, Tube(pts, r, **k), col, id=None)


def strip_shape():
    from build123d import Align, Box, Pos
    s = Pos(0, -I["slot"], 0) * Box(SW, 1.5, I["len"], align=(Align.CENTER, Align.CENTER, Align.MAX))
    return s + Pos(0, -I["slot"] - 0.75, 0) * Box(SW, I["flap"], 1.5, align=(Align.CENTER, Align.MIN, Align.MIN))


def slab(x, y, z):
    def make():
        from build123d import Align, Box
        return Box(x, y, z, align=(Align.CENTER, Align.MIN, Align.MAX))
    return make


P.add("hanger", lambda: M.hanger_in_use(), C.SKY)
P.add("pointer", lambda: M.pointer(), C.CORAL)
P.add("strip", strip_shape, C.PAPER, id=None, label="paper strip")
P.add("tape", lambda: C.block(64, 14, 0.5), "#bcd7ea", id=None)
P.add("table", slab(900, 420, 26), TABLE, id=None)
P.add("floor", slab(1600, 1400, 10), "#e9ecf0", id=None)
P.add("cover", lambda: C.block(200, 145, 4), C.PLUM, id=None)
P.add("spine", lambda: C.block(4, 145, 40), C.PLUM, id=None)
P.add("pages", lambda: C.block(190, 137, 32), PAGES, id=None)
P.add("pot", lambda: C.cup(POT_D, POT_H, 1.6, d_bottom=POT_B), "#cfdcea", id=None, label="pot")
P.add("bowl", lambda: C.cup(330, 130, 4, d_bottom=250), BOWL, id=None, label="bowl")
P.add("bead", lambda: C.turned([(0, -4), (2.6, -3.2), (3.2, 0), (2.6, 3.2), (0, 4)]), BAND, id=None)
P.add("knot", lambda: C.turned([(0, -2.6), (2.2, -1.4), (2.2, 1.4), (0, 2.6)]), "#8d6b4a", id=None)
P.add("pencil", lambda: C.turned([(0, 0), (3.6, 14), (3.6, 120), (0, 120)]), C.LEAF, id=None)
P.add("barrel", lambda: C.turned([(0, 0), (2, 0), (2, 10), (10.5, 12), (10.5, 92), (15, 92), (15, 95), (9.2, 95), (9.2, 13), (0, 13)]), C.GLASS, id=None)
P.add("plunger", lambda: C.turned([(0, 0), (9, 0), (9, 6), (3, 6), (3, 88), (12, 88), (12, 91), (0, 91)]), C.GREY, id=None)
P.add("skewer", lambda: C.turned([(0, 0), (1.6, 9), (1.6, 150), (0, 150)]), WOOD, id=None)


def water(ml):
    """the water of `ml` in the pot"""
    lo, hi = 0.0, POT_H
    for _ in range(40):
        z = (lo + hi) / 2
        r = lambda q: POT_B / 2 + (POT_D - POT_B) / 2 * q / POT_H - 1.65
        vol = sum(math.pi * r(1.6 + (z - 1.6) * (i + 0.5) / 60) ** 2 * (z - 1.6) / 60 for i in range(60)) / 1000
        lo, hi = (z, hi) if vol < ml else (lo, z)
    return P.add(f"water{ml}", lambda: C.cup_water(POT_D, POT_H, z, 1.6, d_bottom=POT_B), C.WATER, id=None)


# ---------------------------------------------------------------- the set-up, posed with the CAD's own numbers
def base(sc, floor=False, dbook=0.0):
    sc.put("table", at=(0, 0, -I["t"]))
    if floor:
        sc.put("floor", at=(0, -700, FLOOR))
        sc.put("bowl", at=(0, NY, FLOOR))
    h = sc.put("hanger")
    y = BOOK_Y + 72.5
    sc.put("cover", at=(0, y, dbook)); sc.put("pages", at=(1, y, 4 + dbook)); sc.put("cover", at=(0, y, 36 + dbook)); sc.put("spine", at=(-98, y, dbook))
    return h


def strip(sc, tape=True):
    s = sc.put("strip")
    if tape:
        sc.put("tape", at=(0, 13, 1.5))
    return s


def chain(sc, tip):
    """two bands from the neck to the pointer's upper seat"""
    n = f"{tip:.0f}"
    top, end = 1.4, tip + I["seat"] - 1.4
    k = end / 2 - 2
    r = 1.6
    tube("bandA" + n, [(0, NY, k + 1), (-4.5, NY, k * 0.72), (-7.6, NY, k * 0.35), (-7.5, NY, -3), (-6.2, NY, top), (0, NY, top + 0.2), (6.2, NY, top), (7.5, NY, -3),
                       (7.6, NY, k * 0.35), (4.5, NY, k * 0.72)], r, BAND)
    y = I["pt"] / 2 + r + 0.15
    m = (k + end) / 2
    tube("bandB" + n, [(0, NY, k - 1), (-4.5, NY - 1, m + 8), (-3, NY - y, end + 14), (0, NY - y, end + 4), (0, NY - y * 0.7, end - 0.3), (0, NY, end - 0.6),
                       (0, NY + y * 0.7, end - 0.3), (0, NY + y, end + 4), (3, NY + y, end + 14), (4.5, NY + 1, m + 8)], r, BAND)
    sc.put("bandA" + n); sc.put("bandB" + n)
    sc.put("bead", at=(0, NY, k))


def pointer(sc, tip):
    return sc.put("pointer", at=(0, NY + I["pt"] / 2, tip), tilt=[("x", 90)])


def string(sc, tip):
    z, r = tip - I["seat"] + 1.3, 1.25
    y = I["pt"] / 2 + r + 0.15
    rim = tip - HANG
    n = f"{tip:.0f}"
    tube("loop" + n, [(0, NY, z - 20), (-2, NY - y, z - 11), (0, NY - y, z - 4), (0, NY - y * 0.7, z), (0, NY, z + 0.3), (0, NY + y * 0.7, z), (0, NY + y, z - 4), (2, NY + y, z - 11)], r, STRING)
    x = POT_B / 2 + (POT_D - POT_B) / 2 * (POT_H - 10) / POT_H
    for s in (-1, 1):
        nm = f"leg{'ab'[s > 0]}{n}"
        tube(nm, [(0, NY, z - 20), (s * x * 0.5, NY, (z - 20 + rim) / 2), (s * (x - 1), NY, rim + 2), (s * (x + 1.6), NY, rim - 5), (s * (x + 0.6), NY, rim - 10)], r, STRING, closed=False)
        sc.put(nm)
        sc.put("knot", at=(s * (x + 1), NY, rim - 10), tilt=[("y", 90)])
    sc.put("loop" + n); sc.put("knot", at=(0, NY, z - 20))


def pot(sc, rim, ml=0):
    p = sc.put("pot", at=(0, NY, rim - POT_H), see=True)
    if ml:
        sc.put(water(ml), at=(0, NY, rim - POT_H), water=True)
    return p


def rig(sc, n, **k):
    """everything hanging still with n loads"""
    base(sc, **k)
    strip(sc)
    t = TIPS[n]
    chain(sc, t)
    q = pointer(sc, t)
    string(sc, t)
    pot(sc, t - HANG, n * 40)
    return q


def syringe(sc, at, ml, tilt):
    tl = [("y", tilt)]
    sc.put("barrel", at=at, tilt=tl, see=True)
    top = 13 + ml * 3.75
    a = math.radians(tilt)
    d = lambda z: (at[0] + z * math.sin(a), at[1], at[2] + z * math.cos(a))
    P.add(f"sw{ml}", lambda: C.cylinder(18.2, ml * 3.75), C.WATER, id=None)
    sc.put(f"sw{ml}", at=d(13.1), tilt=tl, water=True)
    sc.put("plunger", at=d(top + 0.3), tilt=tl)
    return d(top + 91)


def chip(pic, x, y, name):
    """the "new in this step" badge at a free place of the picture"""
    d = P.defs[name]
    pic.add(C.chip(x, y, 1, d["label"], d["colour"])[0])


def mark(pic, fr, n, size=C.LAB, num=True):
    """a pencil line on the paper from the pointer's tip outwards, with its number on the paper above it;
    small pictures have room for the numbers 0, 2 and 4 only: num=False leaves one out"""
    z = TIPS[n]
    a, b = fr.w((I["th"] - 3.2, YF, z)), fr.w((SW / 2 - 0.8, YF, z))
    a = (fr.w((I["th"], NY - I["pt"] / 2, z))[0] + 0.2, a[1])
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" stroke="{C.INK}" stroke-width="{0.45 if size == C.LAB else 0.6}"/>')
    if num:
        pic.add(C.text(min((a[0] + b[0]) / 2, b[0] - 1.35), (a[1] + b[1]) / 2 - size * 0.1, str(n), size, weight=800))
    return fr.w((SW / 2, YF, z))


ALL = ["hanger", "pointer"]
S, T = (88.5, 62), (88.5, 40)       # a step picture on page 4, on page 5


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    q = rig(sc, 2, floor=True)
    pic = C.Picture("hero", "The finished scale. A blue hanger lies on a table under a heavy book and sticks out over the edge. A long paper strip hangs from it. In front of the strip "
                    "two rubber bands, one below the other, carry a red pointer, and under the pointer hangs a pot with a little water. A bowl stands on the floor below.",
                    size=(98, 186), page=1, kind="cover", state=ALL, shows_answer=False, hides="2 loads hang in the pot; the marks are 0, 1 and 2 only")
    fr = pic.scene(sc, VIEW, crop=((0, -10, -278), 172))
    for n in (0, 1, 2):
        mark(pic, fr, n, num=n != 1)
    t = TIPS[2]
    for x, y, s, w in ((18, 9, "heavy book", (-70, BOOK_Y, 20)), (82, 37, "hanger", (30, -16, 0)), (15, 40, "table", (-120, 0, -20)),
                       (20, 57, "2 rubber bands", (-7.4, NY - 1, -45)), (79, 52, "paper strip", (18, YF, -80)), (15, 84, "pointer", q.pt((-14, 0, I["pt"]))),
                       (84, 118, "pot", (46, NY - 8, t - HANG - 45)), (15, 140, "bowl", (-120, NY + 60, FLOOR + 100))):
        pic.pointer(fr, x, y, s, w)
    return pic


def parts():
    sc, s2 = C.Scene(P), C.Scene(P)
    sc.put("hanger")
    s2.put("pointer")
    pic = C.Picture("parts", "The two printed parts: the blue hanger, a flat plate with a slot and a wide head, and the red pointer with two hooks and two tips.",
                    size=(79, 58), page=1, kind="bom", state=ALL, shows_answer=False)
    fr = pic.scene(sc, (38, 38), box=(3, 9, 43, 34))
    f2 = pic.scene(s2, (55, 0), box=(53, 14, 22, 28))
    pic.add(C.boxed(14, 5.4, "hanger ×1"), C.boxed(63.5, 5.4, "pointer ×1"))
    pic.pointer(fr, 8, 51.5, "neck", (0, NY, 0))
    pic.pointer(fr, 22, 51.5, "slot", (12, -I["slot"] + 1.4, 0))
    pic.pointer(fr, 37, 51.5, "ridge", (33, -1.5, -8))
    pic.pointer(f2, 64, 51.5, "2 hooks", (0, -27.5, I["pt"]))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def hitch(tag, k, L):
    """band B looped through band A and through itself; k = 1 loose, small k = snug"""
    r, w = 1.5, 13 * k
    a = [(0, -0.7 * w, 0), (0, 0.7 * w, 0), (-5 * k, w, 0), (-12, w, 0), (-L, max(w, 7) * 0.9, 0), (-L - 6, 0, 0), (-L, -max(w, 7) * 0.9, 0), (-12, -w, 0), (-5 * k, -w, 0)]
    e, y, o = 11 * k + 2.4, 3.4 * k + 1.0, 8 * k + 2.0
    half = [(L, 7, 0), (e + 12, y + 2, 0.4), (e, y, 0.2), (e * 0.45, y, 2.2), (0, y, 3.4), (-4.4, y + 1, 0), (0, o, -3.4), (e * 0.5, o + 1.4, -1), (e - 1, o, 2.4), (e, y, 3.7)]
    tube("jA" + tag, a, r, BAND)
    tube("jB" + tag, half + [(p, -q, z) for p, q, z in reversed(half)] + [(L + 6, 0, 0)], r, C.LEAF)


def adult_chain():
    hitch("1", 1.0, 58)
    hitch("2", 0.22, 58)
    pic = C.Picture("adult-chain", "Two rubber bands are joined. Picture 1: the green band goes through the yellow band and then through itself. Picture 2: the join is pulled snug.",
                    size=(82, 37), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only two rubber bands")
    for i, tag in enumerate("12"):
        sc = C.Scene(P)
        sc.put("jA" + tag); sc.put("jB" + tag)
        pic.scene(sc, (90, 0), box=(12, 2.2 + i * 17.8, 67, 15))
        pic.add(C.badge(6.5, 9.7 + i * 17.8, tag))
    return pic


def adult_pot():
    sc = C.Scene(P)
    string(sc, 0)
    pot(sc, -HANG)
    sc.put("skewer", at=(49.4, NY, -HANG - 10), tilt=[("y", 90)])
    pic = C.Picture("adult-pot", "The pot with two holes opposite each other, 1 cm under its rim. An end of the string is knotted into each hole, and the middle of the string has a small loop. The skewer points at one hole.",
                    size=(82, 38), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: an empty pot")
    fr = pic.scene(sc, (12, 0), crop=((14, NY, -87), 131))
    pic.pointer(fr, 16, 9, "small loop", (-2, NY - 4.6, -I["seat"] - 9.7))
    pic.pointer(fr, 63, 13, "string, 40 cm", (22, NY, -78))
    pic.pointer(fr, 69, 26, "skewer", (105, NY - 1.5, -HANG - 10))
    a, b = fr.w((-47.5, NY, -HANG)), fr.w((-46.4, NY, -HANG - 10))
    pic.add(f'<path d="M{a[0] - 1:.2f},{a[1]:.2f}H{a[0] - 7:.2f}M{b[0] - 2.6:.2f},{b[1]:.2f}H{a[0] - 7:.2f}" stroke="{C.INK}" stroke-width="0.45"/>',
            C.text(a[0] - 8, (a[1] + b[1]) / 2 + 1.4, "1 cm", anchor="end"))
    return pic


def adult_fold():
    pic = C.Picture("adult-fold", "The paper is folded in half lengthwise, then in half lengthwise again. It becomes a long strip about 5 cm wide.",
                    size=(82, 31), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="nothing: a plain sheet")
    k, y, x, x2, x3 = 0.074, 2.2, 6.0, 41.0, 66.5
    H, w = 297 * k, 210 * k
    rect = lambda x, w: f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{H:.2f}" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.5"/>'
    dash = lambda x: f'<path d="M{x:.2f},{y + 0.6}V{y + H - 0.6:.2f}" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1.1"/>'
    pic.add(rect(x, w), dash(x + w / 2), C.curve_arrow(x + w - 3, y + 14, x + 4, y + 14, 4.5))
    pic.add(rect(x2, w / 2), rect(x2 + 0.8, w / 2 - 0.8), dash(x2 + w / 4), C.curve_arrow(x2 + w / 2 - 1.5, y + 14, x2 + 1.8, y + 14, 3))
    pic.add(rect(x3, w / 4))
    for a in (28, 53.0):
        pic.add(C.arrow(a + 1, y + 8, a + 9, y + 8, w=0.9, hs=3))
    pic.add(C.text(x + w / 2, 28.6, "A4 sheet"), C.text(x3 + w / 8, 28.6, "about 5 cm"))
    return pic


def adult_trial():
    """the strip with its 0 and the stretch where the tips may end; no pointer, so no hint at where 4 is"""
    pic = C.Picture("adult-trial", "The paper strip with the mark 0. After 4 loads the tips must be in the green part: at least 25 mm below 0 and at least 2 cm above the end of the paper.",
                    size=(82, 41), page=2, kind="inset", state=[], drawn=[], shows_answer=False, hides="only the two limits are drawn, not where the pointer stops")
    k, x, w, z0 = 0.305, 28.0, 23.0, 4.2
    yy = lambda mm: z0 + mm * k
    end = I["len"] + TIPS[0]
    e, y1, y2 = yy(end), yy(25), yy(end - 20)
    pic.add(f'<path d="M{x},1V{e:.2f}H{x + w:.2f}V1" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.5"/>',
            f'<rect x="{x + 0.25}" y="{y1:.2f}" width="{w - 0.5:.2f}" height="{y2 - y1:.2f}" fill="#bfe3cc"/>',
            f'<path d="M{x},{y1:.2f}h{w:.2f}M{x},{y2:.2f}h{w:.2f}" stroke="{C.LEAF}" stroke-width="0.7" stroke-dasharray="1.6 1"/>',
            f'<path d="M{x + w * 0.66:.2f},{z0}H{x + w:.2f}" stroke="{C.INK}" stroke-width="0.8"/>', C.text(x + w * 0.52, z0 + 1.6, "0", 4.6),
            C.text(x + w / 2, (y1 + y2) / 2 - 0.8, "tips stop"), C.text(x + w / 2, (y1 + y2) / 2 + 4.0, "in here"))
    X = x + w + 3
    for a, b, s in ((z0, y1, "25 mm"), (y2, e, "2 cm")):
        pic.add(C.arrow(X, (a + b) / 2, X, a, w=0.6, hs=2), C.arrow(X, (a + b) / 2, X, b, w=0.6, hs=2),
                C.text(X + 3, (a + b) / 2 - 0.9, "at least", anchor="start"), C.text(X + 3, (a + b) / 2 + 3.9, s, anchor="start"))
    pic.add(C.text(x - 2, z0 + 1.4, "empty pot", anchor="end"), C.text(x - 2, e, "paper's end", anchor="end"))
    return pic


def adult_away():
    """the stay-clear space under the table edge, and the arm's length"""
    sc = C.Scene(P)
    rig(sc, 0, floor=True)
    pic = C.Picture("adult-away", "The set-up from the side. An eye looks at the pointer from in front, an arm's length away and level with it. The space under the table edge is crossed out.",
                    size=(82, 81), page=3, kind="inset", state=ALL, shows_answer=False, hides="the empty pot: no load, no mark")
    fr = pic.scene(sc, (4, 80), crop=((0, -118, -325), 402), lw=0.2)
    e, t = fr.w((0, NY - 345, TIPS[0])), fr.w((0, NY - 6, TIPS[0]))
    pic.add(C.eye(e[0], e[1], 1.3), f'<path d="M{e[0] + 7:.2f},{e[1]:.2f}H{t[0] - 1:.2f}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.3"/>',
            C.text((e[0] + t[0]) / 2 + 1, e[1] - 2.2, "arm's length"))
    a = fr.w((0, 110, -330))
    pic.add(C.cross(a[0], a[1], 8), C.text(a[0], a[1] + 8.6, "nobody"), C.text(a[0], a[1] + 13.4, "under here"))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc = C.Scene(P)
    base(sc, dbook=45)
    pic = C.Picture("step-1", "Step 1: the blue hanger lies on the table and its ridge touches the table edge. The heavy book comes down onto it. The close-up from the side shows the ridge under the plate, against the edge of the table.",
                    size=S, page=4, kind="build", step=1, state=["hanger"], new=[("hanger", 1)], shows_answer=False, hides="nothing: no band yet")
    fr = pic.scene(sc, VIEW, crop=((25, 0, 59), 142))
    pic.arrow(fr, (-5, BOOK_Y, 45), (-5, BOOK_Y, 0), "hanger.tongue, where the book lies", w=1.5, hs=4.4)
    z = C.Scene(P)
    y = BOOK_Y + 72.5
    z.put("table", at=(-420, 0, -I["t"])); z.put("hanger")
    z.put("cover", at=(0, y, 0)); z.put("pages", at=(1, y, 4)); z.put("cover", at=(0, y, 36))
    zf = pic.zoom(None, (33, 11, 4), 30, (69.5, 43.5), 17, sc=z, view=(0, 90), ring=False)
    pic.pointer(zf, 45, 56.5, "ridge", (33, -1.5, -8.5))
    (x0, y0), (x1, _) = zf.w((33, 0, 6)), zf.w((33, BOOK_Y, 6))
    pic.add(f'<path d="M{x0:.2f},{y0 + 2.6:.2f}V{y0 - 1.4:.2f}" stroke="{C.INK}" stroke-width="0.4"/>', C.dim(x0, y0, x1, y0, "").split("<rect")[0], C.text((x0 + x1) / 2, y0 - 1.8, "3 cm"))
    return pic


def step2():
    sc = C.Scene(P)
    base(sc)
    strip(sc)
    pic = C.Picture("step-2", "Step 2: the paper strip hangs down through the slot of the hanger. Its top 3 cm is folded back onto the hanger, towards the book, and taped.",
                    size=S, page=4, kind="build", step=2, state=["hanger"], no_new_parts_reason="the paper strip is not a printed part", shows_answer=False, hides="nothing: an empty strip")
    fr = pic.scene(sc, VIEW, crop=((25, 0, 8), 128))
    pic.arrow(fr, (0, YF, -24), (0, YF, -78), "strip (down through the slot)", w=1.5, hs=4.4)
    pic.pointer(fr, 14, 54, "paper strip", (-20, YF, -64))
    zf = pic.zoom(None, (0, 2, 0), 40, (69, 42.5), 17.5, sc=sc, view=(52, 24), ring=False)
    pic.pointer(zf, 47, 56.5, "tape", (-20, 12, 2))
    return pic


def step3():
    sc = C.Scene(P)
    base(sc); strip(sc)
    t = TIPS[0]
    chain(sc, t); pointer(sc, t)
    pic = C.Picture("step-3", "Step 3: the top rubber band hangs round the neck of the hanger, behind the wide head. The bottom band sits in the upper hook of the pointer. Two close-ups show both places.",
                    size=S, page=4, kind="build", step=3, state=ALL, new_parts=[{"id": "pointer", "qty": 1}], shows_answer=False, hides="no pot yet, no mark")
    fr = pic.scene(sc, VIEW, crop=((46, 0, -92), 142))
    zf = pic.zoom(fr, (0, NY, -6), 24, (46, 20), 13, view=(38, 24), ring=False)
    pic.zoom(fr, (0, NY, t + 20), 21, (72, 45), 15.3, ring=False)
    x, y = zf.w((0, NY, 1.5))
    pic.arrow(zf, (x, y - 8.5), (x, y), "hanger.neck (top band)")
    pic.add(C.boxed(66, 14, "neck"), C.boxed(45, 37.5, "upper hook"))
    chip(pic, 59.3, 22, "pointer")
    return pic


def step4():
    sc = C.Scene(P)
    rig(sc, 0)
    t = TIPS[0]
    pic = C.Picture("step-4", "Step 4: the pot hangs in the lower hook of the pointer. A child's hand holds the edge of the strip between finger and thumb. The close-up shows a pencil drawing a short line on the paper at the pointer's tip. The line is called 0.",
                    size=S, page=4, kind="build", step=4, state=ALL, omitted=["hanger"], new=[("pot", 1)], no_new_parts_reason="the pot is not a printed part", shows_answer=False, hides="mark 0 only")
    fr = pic.scene(sc, VIEW, crop=((52, 0, t - 78), 150))
    pic.arrow(fr, (0, NY, t - 98), (0, NY, t - 54), "pointer.lower hook (string of the pot)", w=1.3, hs=4)
    hx, hy = fr.w((-SW / 2 + 1, YF, t - 32))
    pic.add(C.hand(hx, hy, 1.0, 188, "pinch"))
    z = sc.copy()
    z.put("pencil", at=(24.6, YF - 0.6, t), tilt=[("x", 62), ("z", 52)])
    zf = pic.zoom(fr, (20, YF, t + 1), 17, (66, 37), 21, sc=z, view=(0, 24))
    a, b, c = zf.w((I["th"] - 3.6, YF, t)), zf.w((24.6, YF, t)), zf.w((21.5, YF, t + 4.4))
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" stroke="{C.INK}" stroke-width="0.9"/>', C.text(c[0], c[1], "0", 6))
    return pic


def pour(name, step, ml, tip, tag, alt, **k):
    """the pot with a syringe over it; the pointer and the paper strip are above the picture"""
    sc = C.Scene(P)
    rim = tip - HANG
    string(sc, tip); pot(sc, rim, ml)
    end = syringe(sc, (8, NY - 22, rim - 1), 5, 66)
    pic = C.Picture(name, alt, size=T, page=5, kind="try", step=step, state=ALL, omitted=ALL, shows_answer=False, **k)
    fr = pic.scene(sc, VIEW, crop=((24, NY, rim - 27), 190))
    g, c = fr.w((-47, NY, rim - 3)), fr.w(end)
    pic.add(C.hand(g[0], g[1], 1.0, 168, "pinch", cuff=C.GROWN), C.hand(c[0] - 1, c[1] + 0.5, 1.0, 16, "pinch"), C.boxed(70, 34, tag))
    return pic


def step5():
    return pour("step-5", 5, 40, TIPS[1], "1 load = 40 ml", "Step 5: a grown-up's hand holds the pot still by its rim. The child's hand presses the syringe, and water runs into the pot.",
                hides="only the pot is drawn, not the strip")


def step8():
    return pour("step-8", 8, 160, TIPS[4], "loads 3 and 4", "Step 8: loads 3 and 4 go into the pot. A grown-up's hand holds it still by its rim and the child's hand presses the syringe.",
                hides="only the pot is drawn; the strip and its marks are out of the picture")


def step6():
    sc = C.Scene(P)
    rig(sc, 2)
    t = TIPS[2]
    pic = C.Picture("step-6", "Step 6: the pointer has moved down. An eye looks at it from the same height. The paper has the marks 0, 1 and 2, each at the place of the pointer's tip.",
                    size=T, page=5, kind="try", step=6, state=ALL, omitted=["hanger"], shows_answer=False, hides="marks 0, 1 and 2 only")
    fr = pic.scene(sc, (0, 24), crop=((24, 0, t + 12), 68))
    for n in (0, 1, 2):
        b = mark(pic, fr, n, size=5.4)
    pic.add(C.eye(78, b[1], 1.5), f'<path d="M70,{b[1]:.2f}H{b[0] + 1.5:.2f}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.3"/>', C.text((70 + b[0]) / 2 + 0.7, b[1] - 1.8, "level", 5))
    return pic


def guess(letter, d, alt):
    """the strip's lower half: marks 0, 1, 2 and a cross at the guess"""
    pic = C.Picture("guess-" + letter, alt, size=(57, 35), page=5, kind="guess", state=[], drawn=[], shows_answer=False, hides="three guesses, drawn alike")
    k, w, x, z0 = 0.265, 25.0, 11.0, 5.0
    pic.add(f'<path d="M{x},0.8V{z0 + (I["len"] + TIPS[0]) * k:.2f}H{x + w}V0.8" fill="{C.PAPER}" stroke="{C.INK}" stroke-width="0.5"/>')
    for n in (0, 1, 2):
        y2 = z0 + (TIPS[0] - TIPS[n]) * k
        pic.add(f'<path d="M{x + w - 7},{y2:.2f}H{x + w}" stroke="{C.INK}" stroke-width="0.8"/>', C.text(x + w - 3.6, y2 - 0.7, str(n), C.LAB, weight=800) if n != 1 else "")
    y = z0 + d * k
    pic.add(C.cross(x + w - 4, y, 4.4), C.text(x + w + 3, y + 1.9, "4?", 5.4, anchor="start", weight=800))
    pic.add(C.arrow(x + 5, z0, x + 5, y2, w=1.0, hs=3.2, colour="#8a929c"), C.arrow(x + 12, y2, x + 12, y, w=1.2, hs=min(3.6, (y - y2) * 0.7)))
    return pic


def step9():
    sc = C.Scene(P)
    t = TIPS[0]
    rim = t - HANG
    string(sc, t); pot(sc, rim)
    pic = C.Picture("step-9", "Step 9: the pot is empty and dry again. A tennis ball, the mystery thing, goes into it.",
                    size=T, page=5, kind="try", step=9, state=ALL, omitted=ALL, shows_answer=False, hides="only the pot is drawn, no strip")
    fr = pic.scene(sc, VIEW, crop=((24, NY, rim - 1), 178))
    x, y = fr.w((0, NY, rim + 42))
    r = 33 * fr.s
    c = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"'
    pic.add(c + ' fill="#cddc4b"/>', f'<path d="M{x + r * 0.5:.2f},{y - r * 0.87:.2f}A{r:.2f},{r:.2f} 0 0 1 {x - r * 0.5:.2f},{y + r * 0.87:.2f}A{r * 1.25:.2f},{r * 1.25:.2f} 0 0 0 {x + r * 0.5:.2f},{y - r * 0.87:.2f}Z" fill="#b4c437"/>',
            f'<path d="M{x - r * 0.95:.2f},{y - r * 0.3:.2f}Q{x:.2f},{y - r * 0.2:.2f} {x + r * 0.2:.2f},{y - r * 0.98:.2f}M{x - r * 0.3:.2f},{y + r * 0.95:.2f}Q{x:.2f},{y + r * 0.2:.2f} {x + r * 0.98:.2f},{y + r * 0.2:.2f}" fill="none" stroke="#ffffff" stroke-width="0.9"/>',
            c + f' fill="none" stroke="{C.INK}" stroke-width="0.45"/>', C.boxed(70, 10, "mystery thing"), C.leader(70 - 15.5, 10, x + r * 0.8, y - r * 0.1), C.boxed(70, 31, "empty, dry pot"))
    pic.arrow(fr, (0, NY, rim + 6), (0, NY, rim - 62), "pot (mystery thing goes in)", w=1.5, hs=4.4)
    return pic


# ---------------------------------------------------------------- page 6
def science():
    """the lower hook with the two pulls"""
    sc = C.Scene(P)
    t = TIPS[2]
    chain(sc, t); pointer(sc, t); string(sc, t)
    pic = C.Picture("science", "The pointer between the rubber bands and the string of the pot. An arrow up: the bands pull up. An arrow down, just as long: the pot pulls down.",
                    size=(63, 24), page=6, kind="science", state=ALL, omitted=["hanger"], shows_answer=True)
    fr = pic.scene(sc, (0, 24), crop=((32, NY, t), 66))
    y = fr.w((0, NY, t))[1]
    pic.add(C.arrow(28.5, y - 1.2, 28.5, 1.8, w=1.8, hs=4.4), C.arrow(28.5, y + 1.2, 28.5, 22.2, w=1.8, hs=4.4), C.text(32, 7.6, "bands pull up", anchor="start"), C.text(32, 19.2, "pot pulls down", anchor="start"))
    return pic


def answer():
    pic = C.Picture("answer", "The scale three times: with the empty pot, with 2 loads and with 4 loads. With 2 loads the pointer stops at mark 2. With 4 loads the bands are much longer and the pointer stops at mark 4, about twice as far below 0.",
                    size=(107, 73), page=6, kind="science", state=ALL, shows_answer=True)
    for x, n, t in ((14, 0, "empty pot"), (39.5, 2, "2 loads"), (77.5, 4, "4 loads")):
        sc = C.Scene(P)
        sc.put("hanger"); strip(sc, tape=False); chain(sc, TIPS[n]); pointer(sc, TIPS[n]); string(sc, TIPS[n])
        fr = pic.scene(sc, (2, 20), region=(-60, -258, 60, 6), box=(x - 20, 9, 40, 63.5))
        for m in range(0, n + 1):
            b = mark(pic, fr, m, num=m % 2 == 0)
        pic.add(C.boxed(x, 5.6, t))
        if n:
            y0, X = fr.w((0, YF, TIPS[0]))[1], b[0] + 2.6
            pic.add(C.arrow(X, y0, X, b[1], w=1.2, hs=3.6))
            for q, z in enumerate(("this far",) if n == 2 else ("about", "twice", "as far")):
                pic.add(C.text(X + 2.6, (y0 + b[1]) / 2 + 1.4 + (q - (n > 2)) * 4.9, z, anchor="start"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-chain": adult_chain, "adult-pot": adult_pot, "adult-fold": adult_fold, "adult-trial": adult_trial,
        "adult-away": adult_away, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6,
        "guess-a": lambda: guess("a", 41, "Guess A: the cross for 4 is only a little below 2."),
        "guess-b": lambda: guess("b", 2 * (TIPS[0] - TIPS[2]), "Guess B: the cross for 4 is as far below 2 as 2 is below 0."),
        "guess-c": lambda: guess("c", 97, "Guess C: the cross for 4 is much further down, close to the end of the paper."),
        "step-8": step8, "step-9": step9, "science": science, "answer": answer}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
