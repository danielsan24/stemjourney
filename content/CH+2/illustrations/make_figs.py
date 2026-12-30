#!/usr/bin/env python3
"""The pictures of the card CH+2 "The Sieve Tower", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/CH+2/illustrations/make_figs.py [name ...]     (SHEET=2 also makes a contact sheet)
World frame: the child sits at -y, z up, the tray's floor at z = 0. Both towers are posed with the CAD's own heights. Beans, lentils
and seeds have the middle sizes of model.py; salt grains are drawn a little larger than they are, or they could not be seen.
Before page 6 no picture shows what lies on which level after the sliding: opened levels carry a "?".
"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (30, -14)                          # the one viewpoint of every step
ONLY = set(a for a in sys.argv[1:] if not a.startswith("-"))
man = C.Manifest(HERE)
P = C.Parts("CH+2")
M = P.cad("experiments/CH+2/cad/ch_plus_2.py")
I = P.num("nums", lambda: dict(ro=M.RO, ri=M.RI, fi=M.FI, fo=M.FO, out=M.MARK_OUT, sh=M.SIEVE_H, bh=M.BASE_H, bf=M.BASE_FLOOR, ld=M.LID_D, mz=M.MARK_Z, drop=M.DROP,
                               ft={k: float(v) for k, v in M.FLOOR_T.items()}, a=M.tower(M.ORDER_A), b=M.tower(M.ORDER_B), s6=[float(c) for c in M.strips(6.0)], s1=[float(c) for c in M.strips(1.0)]))
S6, S3, S1 = "sieve_6", "sieve_3", "sieve_1"
ORDER = {"a": (S6, S3, S1), "b": (S1, S3, S6)}          # from the bottom up
RM = I["ro"] + I["out"] * 0.6
num = lambda N, c: math.hypot(c[0], c[1]) > RM and c[1] < 0          # the raised number: faces outside the body
P.add("base", lambda: M.base(), C.CORAL)
P.add(S6, lambda: M.sieve(6.0), C.SKY, marks=[num], halo=C.PAPER, label="sieve 6")
P.add(S3, lambda: M.sieve(3.0), C.LEAF, marks=[num], halo=C.PAPER, label="sieve 3")
P.add(S1, lambda: M.sieve(1.0), C.PLUM, marks=[num], halo=C.PAPER, label="sieve 1")
P.add("lid", lambda: M.lid(), C.SUN)
ALL = ["base", S6, S3, S1, "lid"]
BEAN, LENTIL, CHIA, SALT = "#a23a34", "#f09a4a", "#4b4640", "#ffffff"
STEEL = "#cfd6dd"



def _tray(x, y):
    from build123d import Pos
    return Pos(0, 0, -3) * (C.block(x, y, 14) - Pos(0, 0, 3) * C.block(x - 8, y - 8, 14))


P.add("tray", lambda: _tray(330, 230), STEEL, id=None)
P.add("bowl", lambda: C.cup(118, 46, 3, d_bottom=62), "#e7eef4", id=None)


def _cap():
    """the screw cap of a drink bottle, open side up: 30 mm wide with fine ribs; inside it holds about 6 ml, between the 4 and 7 ml of model.py"""
    from build123d import Pos, Rot
    c = C.cup(29.4, 13, 1.5, floor=1.5)
    for k in range(30):
        c = c + Rot(0, 0, 12 * k) * Pos(14.7, 0, 1.2) * C.block(1.2, 1.2, 10.2)
    return c


P.add("bottle cap", _cap, "#f3f5f7", id=None)
BORE, ML = 15.9, 1000 / (math.pi * 15.9 ** 2 / 4)          # a 10 ml syringe: mm of plunger travel for 1 ml
P.add("barrel", lambda: C.turned([(0, 0), (1.1, 0), (2.1, 9), (8.9, 11), (8.9, 74), (13, 74), (13, 76), (7.95, 76), (7.95, 12), (1.2, 10), (0.0, 10)]), "#e8f1f7", id=None)
P.add("seal", lambda: C.cylinder(15.7, 6), "#3a3f47", id=None)
P.add("rod", lambda: C.cylinder(9, 62), "#f3f5f7", id=None)
P.add("thumb", lambda: C.cylinder(20, 2.4), "#f3f5f7", id=None)


def syringe(sc, at, ml, tilt=()):
    """the tip at `at`, the barrel standing up from it, ml of water in it; returns: own point -> world point"""
    k = dict(tilt=list(tilt))
    b = sc.put("barrel", at=at, see=True, **k)
    P.add("in the syringe", lambda h=ml * ML - 0.2: C.cylinder(15.6, h), C.WATER, id=None)
    sc.put("in the syringe", at=b.pt((0, 0, 12.1)), water=True, **k)
    for n, h in (("seal", 0), ("rod", 6), ("thumb", 68)):
        sc.put(n, at=b.pt((0, 0, 12.1 + ml * ML + h)), **k)
    return b


# ---------------------------------------------------------------- food: small meshes
class Mesh:
    """triangles in the form cadfig expects from a solid"""

    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        from types import SimpleNamespace as N
        return [N(X=float(a), Y=float(b), Z=float(c)) for a, b, c in self.v], self.t

    def blob(self, c, r, turn=0.0, tip=0.0, n=16, m=8, bend=0.0):
        """an ellipsoid with half axes r; bend curves it like a kidney bean"""
        k0, ca, sa, ct, st = len(self.v), math.cos(turn), math.sin(turn), math.cos(tip), math.sin(tip)

        def put(x, y, z):
            y -= bend * (x / r[0]) ** 2
            x, z = x * ct + z * st, z * ct - x * st
            self.v.append((c[0] + x * ca - y * sa, c[1] + x * sa + y * ca, c[2] + z))
        put(0, 0, r[2])
        for i in range(1, m):
            a = math.pi * i / m
            for j in range(n):
                b = 2 * math.pi * j / n
                put(r[0] * math.sin(a) * math.cos(b), r[1] * math.sin(a) * math.sin(b), r[2] * math.cos(a))
        put(0, 0, -r[2])
        at = lambda i, j: k0 + 1 + (i - 1) * n + j % n
        end = len(self.v) - 1
        for j in range(n):
            self.t += [(k0, at(1, j), at(1, j + 1)), (end, at(m - 1, j + 1), at(m - 1, j))]
            for i in range(1, m - 1):
                self.t += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
        return self


def hill(r, h0, h1):
    """height of a heap at (x, y): h1 in the middle, h0 at its edge r"""
    return lambda x, y: h0 + (h1 - h0) * max(0.0, 1 - (math.hypot(x, y) / r) ** 2)


def heap(r, h0, h1, wob=0.0, seed=1):
    """a round, low heap"""
    m, n, k = Mesh(), 40, 7
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.3) for _ in range(3)]
    f = hill(r, h0, h1)
    m.v.append((0, 0, f(0, 0)))
    for i in range(1, k + 1):
        for j in range(n):
            a = 2 * math.pi * j / n
            q = r * i / k * (1 + wob * (math.sin(3 * a + ph[0]) + 0.6 * math.sin(5 * a + ph[1])) * (i / k) ** 2)
            m.v.append((q * math.cos(a), q * math.sin(a), f(r * i / k, 0) if i < k else 0.05))
    at = lambda i, j: 1 + (i - 1) * n + j % n
    for j in range(n):
        m.t.append((0, at(1, j), at(1, j + 1)))
        for i in range(1, k):
            m.t += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
    return m


def spread(n, r, gap, seed, keep=()):
    """up to n points in a circle of radius r, at least `gap` apart"""
    rnd, q = random.Random(seed), list(keep)
    k0 = len(q)
    for _ in range(9000):
        if len(q) - k0 >= n:
            break
        a, d = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.random())
        p = (d * math.cos(a), d * math.sin(a))
        if all(math.dist(p, o) >= gap for o in q):
            q.append(p)
    return q[k0:]


_n = [0]


def solid(sc, mesh, colour, at):
    _n[0] += 1
    nm = f"food{_n[0]}"
    P.add(nm, mesh, colour, id=None)
    return sc.put(nm, at=at)


def beans(sc, at, r, n=17, f=lambda x, y: 0, seed=3, sink=0.0):
    m, rnd = Mesh(), random.Random(seed)
    ps = spread(n, r - 6.5, 9.6, seed)
    for x, y in ps:
        m.blob((x, y, f(x, y) + 3.6 - sink), (6.9, 4.0, 3.6), rnd.uniform(0, 3.14), bend=1.3)
    solid(sc, m, BEAN, at)
    return ps


def lentils(sc, at, r, n=120, f=lambda x, y: 0, seed=5, gap=3.9, keep=()):
    m, rnd = Mesh(), random.Random(seed)
    for x, y in spread(n, r - 2.4, gap, seed, keep):
        m.blob((x, y, f(x, y) + 1.2 + rnd.uniform(0, 0.5)), (2.2, 2.2, 1.1), rnd.uniform(0, 3), rnd.uniform(-0.25, 0.25), n=10, m=4)
    solid(sc, m, LENTIL, at)


class Dots:
    """chia seeds and salt grains: drawn flat at real points, and only where no part hides them"""

    def __init__(self):
        self.g = []

    def add(self, kind, at, r, n, f, seed=8):
        rnd = random.Random(seed)
        for _ in range(n):
            a, d = rnd.uniform(0, 2 * math.pi), r * math.sqrt(rnd.random())
            x, y = d * math.cos(a), d * math.sin(a)
            self.g.append((kind, (at[0] + x, at[1] + y, at[2] + f(x, y) + 0.15), rnd.uniform(0, 180)))

    def svg(self, fr, el=30, least=0.0):
        o, k = [], fr.s
        for kind, p, a in self.g:
            if not fr.shows(p):
                continue
            x, y = fr.w(p)
            if not (fr.box[0] < x < fr.box[0] + fr.box[2] and fr.box[1] < y < fr.box[1] + fr.box[3]):
                continue
            if kind == "chia":
                o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{max(1.05 * k, 0.42):.2f}" ry="{max(0.65 * k, 0.27):.2f}" transform="rotate({a * 0.4 - 36:.0f} {x:.2f} {y:.2f})" fill="{CHIA}"/>')
            else:
                q = max(0.45 * k, 0.21)
                o.append(f'<rect x="{x - q:.2f}" y="{y - q:.2f}" width="{2 * q:.2f}" height="{2 * q:.2f}" transform="rotate({a:.0f} {x:.2f} {y:.2f})" fill="#ffffff" stroke="#8a929b" stroke-width="0.09"/>')
        return "".join(o)


MIXED = "#ecdcc4"
BEANS = 15                                  # counted, on every page


def mix(sc, dots, at, r, h0=5.0, h1=8.5, k=1.0, seed=3):
    """all four things together, as in the bowl"""
    f = hill(r, h0, h1)
    solid(sc, heap(r, h0, h1), MIXED, at)
    b = beans(sc, at, r, BEANS, f, seed, sink=2.4)
    lentils(sc, (at[0], at[1], at[2] - 0.9), r, int(70 * k), f, seed + 1, 4.4, [p for p in b])
    dots.add("chia", at, r - 1.5, int(330 * k), f, seed + 2)
    dots.add("salt", at, r - 1.5, int(420 * k), f, seed + 3)


def pile(sc, dots, what, at, r):
    """what lies on one level after 50 slides (page 6 only)"""
    if what == "top_a":                                     # beans, lentils and chia seeds together, no salt
        f = hill(r, 3.5, 6.5)
        solid(sc, heap(r, 3.5, 6.5), "#c9b18e", at)
        b = beans(sc, at, r, BEANS, f, 3, sink=2.2)
        lentils(sc, (at[0], at[1], at[2] - 0.9), r, 80, f, 4, 4.2, b)
        dots.add("chia", at, r - 1.5, 650, f, 5)
    elif what == "beans":
        beans(sc, at, r, BEANS, seed=11)
    elif what == "lentils":
        lentils(sc, at, r, 150, seed=5)
    elif what == "chia":
        f = hill(r - 3, 0.8, 1.9)
        solid(sc, heap(r - 3, 0.8, 1.9, 0.03), "#a49a8d", at)
        dots.add("chia", at, r - 3.5, 900, f, 6)
    elif what == "salt":
        f = hill(r - 3, 0.8, 1.9)
        solid(sc, heap(r - 3, 0.8, 1.9, 0.03, 4), "#fbfbfb", at)
        dots.add("salt", at, r - 3.5, 500, f, 7)


# ---------------------------------------------------------------- the tower
def floor_z(n):
    return I["bf"] if n == "base" else I["ft"][n]


def tower(sc, which, at=(0, 0, 0), lid=0.0, upto=9, gaps=None):
    """the parts of tower a or b on the tray; lid: mm it floats above its seat (None: no lid); gaps: {part: mm lifted}"""
    q, z = {}, I[which]
    gaps = gaps or {}
    for n in ("base",) + ORDER[which][:upto]:
        q[n] = sc.put(n, at=(at[0], at[1], at[2] + z[n] + gaps.get(n, 0)))
    if lid is not None:
        q["lid"] = sc.put("lid", at=(at[0], at[1], at[2] + z["lid"] + I["bf"] + lid), tilt=[("x", 180)])
    return q


def small_holes(pic, fr, it):
    """the 1 mm holes of sieve 1 at their real places, dark: at this scale the outlines of the bars are thinner than the pen, and the floor would look solid"""
    h, z, d = 0.5, I["ft"][S1], {"gap": [], "hole": []}
    see = lambda x, y: fr.shows(it.pt((x, y, z)))

    def quad(kind, x, y0, y1):
        d[kind].append("M" + "L".join("%.2f,%.2f" % fr.w(it.pt((*c, z))) for c in ((x - h, y0), (x + h, y0), (x + h, y1), (x - h, y1))) + "Z")
    for x in I["s1"]:
        e = math.sqrt(I["fi"] ** 2 - (abs(x) + h) ** 2)
        ys = [-e + 0.25 * k for k in range(int(8 * e) + 1) if see(x, -e + 0.25 * k)]
        if ys:
            quad("gap", x, ys[0], ys[-1])                               # the open strip between two upper bars, in shadow
        for y in I["s1"]:
            if math.hypot(abs(x) + h, abs(y) + h) <= I["fi"] and see(x, y - h) and see(x, y + h):
                quad("hole", x, y - h, y + h)
    pic.add(f'<path d="{"".join(d["gap"])}" fill="#2f1b43"/><path d="{"".join(d["hole"])}" fill="{C.INK}"/>')


def front(it, z=None, deg=-128):
    """a point on the front of a part, left of its number"""
    a = math.radians(deg)
    return it.pt((I["ro"] * math.cos(a), I["ro"] * math.sin(a), I["mz"] if z is None else z))


def both_ways(x0, x1, y, w=1.6, hs=4.4):
    """one arrow with a head at each end"""
    q = hs * 0.56
    head = "".join(f"M{x:.2f},{y:.2f}L{x + d * hs:.2f},{y - q:.2f}V{y + q:.2f}Z" for x, d in ((x0, 1), (x1, -1)))
    line = f"M{x0 + hs * 0.9:.2f},{y:.2f}H{x1 - hs * 0.9:.2f}"
    return (f'<path d="{line}" stroke="#ffffff" stroke-width="{w + 1.1:.2f}"/><path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="{line}" stroke="{C.INK}" stroke-width="{w}"/><path d="{head}" fill="{C.INK}"/>')


S = (57, 50)                                # a step picture, three to a row
S5 = (57, 45)                               # page 5: the help box below needs the room
S1H = (57, 53)                              # the first row: step 1 also shows three holes at their real size


# ---------------------------------------------------------------- page 1
def hero():
    sc, d = C.Scene(P), Dots()
    sc.put("tray")
    t = tower(sc, "a", at=(-62, 0, 0))
    sc.put("bowl", at=(40, 22, 0))
    mix(sc, d, (40, 22, 16), 41, 4, 10, 2.0)
    cap = sc.put("bottle cap", at=(32, -62, 0))
    pic = C.Picture("hero", "The finished tower stands on a baking tray: a red base, three sieves with the numbers 6, 3 and 1 from the bottom up, and a yellow lid. Beside it a bowl with a mix of beans, lentils, chia seeds and salt, and an empty bottle cap to measure with. "
                    "A round picture shows the other way to stack it: 1 at the bottom, 6 on top.", size=(182, 92), page=1, kind="cover", state=ALL, shows_answer=False, hides="closed towers and the mixed bowl: nothing is sorted")
    fr = pic.scene(sc, VIEW, crop=((26, 0, 22), 133))
    pic.add(d.svg(fr))
    z = C.Scene(P)
    b = tower(z, "b")
    zf = pic.zoom(None, (0, 0, 36), 55, (151, 32), 27, sc=z, view=VIEW, ring=False)
    pic.add(C.boxed(151, 64, "or this way: tower B?", 4.4), C.boxed(fr.w((-62, 0, 0))[0], 84.5, "tower A", 4.4))
    for X, Y, n, at in ((12, 7, "lid", t["lid"].pt((-26, 0, 0))), (12, 57, "base", front(t["base"], 10)), (84, 84.5, "bottle cap", cap.pt((-13.4, -6.5, 5)))):
        pic.pointer(fr, X, Y, n, at, size=4.4)
    for n in (S1, S6):                                                  # one label, three lines: all three sieves
        pic.add(C.leader(13, 42, *fr.w(front(t[n], deg=-112))))
    pic.pointer(fr, 13, 42, "3 sieves", front(t[S3], deg=-112), size=4.4)
    return pic


def parts():
    sc = C.Scene(P)
    X = {"base": (0, 0), "lid": (84, 0), S6: (-42, 106), S3: (42, 106), S1: (126, 106)}
    it = {n: sc.put(n, at=(X[n][0], X[n][1], 0)) for n in ALL}
    pic = C.Picture("parts", "The five parts: sieve 6 with wide holes, sieve 3 with smaller holes, sieve 1 with very small holes, the base and the lid. The number stands on the side of each sieve.",
                    size=(88, 70), page=1, kind="bom", state=ALL, shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, (52, 0), room=(1, 2, 7, 2))
    for n, s in ((S6, "sieve 6"), (S3, "sieve 3"), (S1, "sieve 1"), ("base", "base"), ("lid", "lid")):
        x, y = fr.w(it[n].pt((0, -I["ro"], 0)))
        pic.add(C.boxed(x, y + 4.2, s))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_fit():
    sc = C.Scene(P)
    t = tower(sc, "a", gaps={S6: 0, S3: 0, S1: 13}, lid=30)
    pic = C.Picture("adult-fit", "Test fit: base, sieve 6 and sieve 3 are stacked. Sieve 1 and the lid come down from above. A close-up, cut open, shows how a sieve's foot drops into the part below.",
                    size=(82, 50), page=2, kind="inset", state=ALL, shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, VIEW, box=(3, 2, 38, 46))
    for n, d in ((S1, 0),):
        x, y = fr.w(t[n].pt((I["ro"], 0, 12)))
        pic.arrow(fr, (x + 5, y - 6), (x + 5, y + 7), "tower (straight down)", w=1.4, hs=4)
    z = C.Scene(P)
    tower(z, "a", upto=2, lid=None)
    z.cut((0, 0, 0), (0, -1, 0))
    at = (-I["ro"] + 3, 0, I["a"][S3] + 5)
    zf = pic.zoom(fr, at, 13, (62, 22), 16.5, sc=z, view=(12, 0), ring=False)
    pic.pointer(zf, 63, 44.5, "foot sits inside", (-I["fo"] + 0.6, 0, I["a"][S3] + 3))
    return pic


def adult_window():
    sc = C.Scene(P)
    sc.put(S1)
    pic = C.Picture("adult-window", "Sieve 1 held up to a window: the light comes through its small holes.", size=(82, 30), page=2, kind="inset", state=[S1], shows_answer=False, hides="an empty sieve")
    pic.under.append(f'<rect x="4" y="1.4" width="74" height="27.2" fill="#cfe6f7" stroke="{C.INK}" stroke-width="0.6"/><path d="M41,1.4V28.6M4,15H78" stroke="#ffffff" stroke-width="2.6"/><path d="M41,1.4V28.6M4,15H78" stroke="{C.INK}" stroke-width="0.25"/>')
    fr = pic.scene(sc, (90, 0), box=(27, 1.6, 28, 26.8))
    pic.add(C.hand(54.4, 17.5, 1.1, -14, "pinch", cuff=C.GROWN))
    return pic


def adult_trial():
    sc, d = C.Scene(P), Dots()
    pic = C.Picture("adult-trial", "The trial over the tray: beans on sieve 6, lentils on sieve 3 and chia seeds on sieve 1. Each thing stays on its sieve.", size=(82, 45), page=2, kind="inset", state=[S6, S3, S1],
                    shows_answer=False, hides="the grown-up's own check of the shopping, one thing on one sieve; not a tower")
    sc.put("tray")
    for x, n, w in ((-80, S6, "ten"), (0, S3, "lentils"), (80, S1, "chia")):
        sc.put(n, at=(x, 0, 0))
        at = (x, 0, floor_z(n))
        beans(sc, at, I["fi"], BEANS, seed=12) if w == "ten" else pile(sc, d, w, at, I["fi"])
    fr = pic.scene(sc, (46, 0), crop=((0, 0, 12), 121))
    pic.add(d.svg(fr))
    for x, s in ((-80, "15 beans"), (0, "lentils"), (80, "chia seeds")):
        X, Y = fr.w((x, I["ro"], I["sh"]))
        pic.add(C.boxed(X, Y - 4.6, s))
    a, b = fr.w((-26, -52, 0)), fr.w((26, -52, 0))
    pic.add(both_ways(a[0], b[0], a[1] + 0.6, 1.1, 3.2))
    return pic


def adult_table():
    sc = C.Scene(P)
    sc.put("tray")
    sc.put("bowl", at=(-119, 45, 0))
    sc.put("bottle cap", at=(124, -44, 0))
    t = {}
    for n, p in ((S6, (-27, 46)), (S3, (44, 46)), (S1, (-108, -58)), ("base", (-27, -48)), ("lid", (44, -48))):
        t[n] = sc.put(n, at=(*p, 0))
    pic = C.Picture("adult-table", "The tray, ready: the empty bowl, the bottle cap, the three sieves, the base and the lid.", size=(82, 31), page=3, kind="inset", state=ALL, shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, (38, 0), crop=((0, 0, 0), 180))
    small_holes(pic, fr, t[S1])
    pic.pointer(fr, 70.4, 4.6, "bottle cap", (124, -44 + 13.2, 13))
    return pic


def grip(pic, fr, at, which="a", s=1.25, cuff=C.CHILD):
    """one hand on the lid, one on the base"""
    x, y = fr.w((at[0] + 16, at[1] - 20, I[which]["lid"] + I["bf"]))
    pic.add(C.hand(x, y, s, 24, "flat", cuff=cuff))
    x, y = fr.w((at[0] - I["ro"] * 0.86, at[1] - I["ro"] * 0.5, 9))
    pic.add(C.hand(x + 1.5, y, s, 186, "flat", cuff=cuff))


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc, d = C.Scene(P), Dots()
    sc.put("tray")
    sc.put("bowl", at=(0, 62, 0))
    mix(sc, d, (0, 62, 13), 38, 3, 7, 1.6)
    t = {}
    for n, x in ((S6, -74), (S3, 0), (S1, 74)):
        t[n] = sc.put(n, at=(x, -41, 0))
    sc.put("bottle cap", at=(-84, 40, 0))
    pic = C.Picture("step-1", "Step 1: the bowl holds the mix of beans, lentils, chia seeds and salt, with the bottle cap beside it. The three empty sieves stand in front, their numbers 6, 3 and 1 to the front. A round close-up shows, from above, the crossed bars and the small square holes of sieve 1. Under each sieve one of its holes is drawn at its real size: 6, 3 and 1 mm wide.", size=S1H, page=4, kind="build", step=1,
                    state=[S6, S3, S1], new=[], no_new_parts_reason="the three sieves are only looked at; the tower starts in step 2", shows_answer=False, hides="the mix in the bowl, empty sieves")
    fr = pic.scene(sc, (50, 0), crop=((0, 0, -6), 112))
    small_holes(pic, fr, t[S1])
    k = min(I["s1"], key=abs)
    pic.zoom(fr, t[S1].pt((k, k + 6, I["ft"][S1])), 4.6, (47.4, 10.4), 8.0, view=(90, 0))         # from straight above: through each hole the tray shows
    pic.add(d.svg(fr), f'<path d=M0.3,40.2H56.7V53H0.3Z fill="#ffffff"/><path d="M0.3,40.2H56.7" stroke="{C.INK}" stroke-width="0.45"/>', C.text(28.5, 51.4, "one hole, real size"))
    for x, h in ((-74, 6), (0, 3), (74, 1)):                        # true size on the page: 1 unit = 1 mm
        X = fr.w((x, 0, 0))[0]
        pic.add(f'<rect x="{X - h / 2:.2f}" y="{43.9 - h / 2:.2f}" width="{h}" height="{h}" fill="{C.INK}"/>')
    b = fr.w((0, 62, 24))
    pic.arrow(fr, (b[0], b[1] - 9.5), b, "bowl (the mix goes in)", w=1.6, hs=4.4)
    return pic


def step2():
    sc = C.Scene(P)
    sc.put("tray")
    t = tower(sc, "a", lid=None, gaps={S1: 24})
    pic = C.Picture("step-2", "Step 2: tower A. The base stands on the tray, sieve 6 and sieve 3 are on it. Sieve 1 comes down on top.", size=S1H, page=4, kind="build", step=2,
                    state=["base", S6, S3, S1], new=[("base", 1)], new_parts=[{"id": n, "qty": 1} for n in ("base", S6, S3, S1)], shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 60), 84))
    x, t3 = 24.6, "3 × sieve"                                          # the second chip: one swatch for each sieve
    pic.add(f'<rect x="{x}" y="1.9" width="{C.tw(t3) + 12.4:.2f}" height="5.2" rx="1.2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>', C.text(x + 11.1, 5.9, t3, anchor="start"),
            *(f'<rect x="{x + 1.1 + 3.2 * k:.2f}" y="3.15" width="2.7" height="2.7" rx="0.5" fill="{c}" stroke="{C.INK}" stroke-width="0.25"/>' for k, c in enumerate((C.SKY, C.LEAF, C.PLUM))))
    a = t[S1].pt((I["ro"] + 8, 0, 20))
    pic.arrow(fr, a, (a[0], a[1], a[2] - 34), "tower (sieve 1 straight down onto sieve 3)", w=1.6, hs=4.4)
    return pic


def guess(letter, marks, alt):
    pic = C.Picture("guess-" + letter, alt, size=(57, 40), page=4, kind="guess", state=ALL, shows_answer=False, hides="closed towers; the three guesses are drawn alike")
    both = letter == "c"
    for k, w in enumerate(marks):
        sc = C.Scene(P)
        tower(sc, w)
        fr = pic.scene(sc, VIEW, box=((1.5, 2, 25, 31) if k == 0 else (30.5, 2, 25, 31)) if both else (11, 1.4, 35, 32), lw=0.34)
        pic.add(C.text((14 if k == 0 else 43) if both else 28.5, 38, "tower " + w.upper(), 4.4))
    if both:
        pic.add(C.text(28.5, 20.5, "=", 8, weight=800))
    return pic


def step3():
    sc, d = C.Scene(P), Dots()
    sc.put("tray")
    t = tower(sc, "a", lid=24)
    mix(sc, d, (0, 0, I["a"][S1] + floor_z(S1)), I["fi"], 5, 10)
    sc.put("bottle cap", at=(68, -34, 0))
    pic = C.Picture("step-3", "Step 3: the whole mix lies in the top sieve, sieve 1. The empty bottle cap lies on the tray. The lid comes down onto it.", size=S, page=4, kind="try", step=3, state=ALL, new=[("lid", 1)], shows_answer=False,
                    hides="the mix before the sliding, all on the top sieve")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 62), 88))
    pic.add(d.svg(fr))
    a = t["lid"].pt((I["ro"] + 9, 0, 0))
    pic.arrow(fr, a, (a[0], a[1], a[2] - 30), "lid (straight down onto the top sieve)", w=1.6, hs=4.4)
    return pic


def slide(name, which, step, page, size=S, half=74):
    sc = C.Scene(P)
    sc.put("tray")
    tower(sc, which)
    pic = C.Picture(name, f"Step {step}: the closed tower {which.upper()} slides left and right on the tray. A child's one hand lies on the lid, the other holds the base.", size=size, page=page, kind="try", step=step, state=ALL, new=[], no_new_parts_reason="the closed tower slides; no part is added",
                    shows_answer=False, hides="a closed tower")
    fr = pic.scene(sc, VIEW, crop=((0, 0, 32), half))
    grip(pic, fr, (0, 0), which)
    x = fr.w((0, 0, 0))[0]
    pic.add(both_ways(x - 35 * fr.s, x + 35 * fr.s, size[1] - 3.8))             # as long as a hand is wide, about 7 cm to scale
    return pic


def step4():
    return slide("step-4", "a", 4, 4)


def opened(name, which, step, alt):
    """the grown-up lifts the top sieve off; a question mark hides what lies in it"""
    sc = C.Scene(P)
    sc.put("tray")
    top = ORDER[which][2]
    t = tower(sc, which, lid=None, gaps={top: 24})
    sc.put("lid", at=(74, -26, 0))
    pic = C.Picture(name, alt, size=S5, page=5, kind="try", step=step, state=ALL, new=[], no_new_parts_reason="the tower is opened; no part is added", shows_answer=False, hides="a question mark lies over each open sieve")
    fr = pic.scene(sc, VIEW, crop=((6, 0, 46), 84))
    x, y = fr.w(t[top].pt((I["ro"], 0, I["mz"])))
    pic.add(C.hand(x - 1.6, y + 1, 1.15, 12, "pinch", cuff=C.GROWN))
    x, y = fr.w(t[ORDER[which][1]].pt((-I["ro"] * 0.86, -I["ro"] * 0.5, I["mz"])))
    pic.add(C.hand(x + 1.8, y + 1, 1.15, 194, "pinch", cuff=C.GROWN))
    for n in (top, ORDER[which][1]):
        x, y = fr.w(t[n].pt((0, 0, I["sh"])))
        pic.add(C.badge(x, y + (0.4 if n == top else 1.6), "?", r=2.8, size=4.8, colour=C.INK))
    pic.arrow(fr, (7, 20), (7, 7.5), f"{top} (straight up)", tip=(7, 7.5), w=1.6, hs=4.4)
    return pic


def record():
    """two towers of empty boxes to write or draw in"""
    pic = C.Picture("record", "Two towers of empty boxes to write or draw in, from the top down. Tower A: sieve 1, sieve 3, sieve 6, base. Tower B: sieve 6, sieve 3, sieve 1, base.", size=(57, 78), page=5, kind="inset",
                    state=[], shows_answer=False, hides="empty boxes")
    pic.add(C.text(28.5, 5.4, "Write or draw what you see"))
    col = {S6: C.SKY, S3: C.LEAF, S1: C.PLUM, "base": C.CORAL}
    for w, x in (("a", 2.4), ("b", 29.4)):
        pic.add(C.text(x + 12.6, 10.9, "tower " + w.upper(), 4.4))
        for k, n in enumerate(list(ORDER[w][::-1]) + ["base"]):
            y = 13 + k * 15.9
            pic.add(f'<rect x="{x}" y="{y:.2f}" width="25.2" height="15" rx="1.4" fill="{col[n]}" stroke="{C.INK}" stroke-width="0.5"/><rect x="{x + 6.2:.2f}" y="{y + 0.9:.2f}" width="18.1" height="13.2" rx="0.9" fill="#ffffff" stroke="{C.INK}" stroke-width="0.3"/>')
            if n != "base":
                pic.add(C.text(x + 3.2, y + 9.2, n[-1], 4.6, weight=800, colour="#ffffff"))
        bx, by = x + 4.5, 13 + 47.7 + 7.5
        pic.add(C.text(bx, by, "base", weight=800, colour="#ffffff", extra=f' transform="rotate(-90 {bx:.2f} {by:.2f})"'))
    return pic


def step6():
    sc, d = C.Scene(P), Dots()
    sc.put("tray")
    sc.put("bowl", at=(0, 0, 0))
    mix(sc, d, (0, 0, 13), 38, 3, 7, 1.6)
    q = sc.put(S1, at=(34, 0, 88), tilt=[("y", -118)])
    pic = C.Picture("step-6", "Step 6: a grown-up's hand holds a sieve upside down over the bowl. Everything goes back into the bowl.", size=S5, page=5, kind="try", step=6, state=[S1], new=[], no_new_parts_reason="the parts are emptied; none is added",
                    shows_answer=False, hides="only the whole mix, back in the bowl")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 48), 87))
    pic.add(d.svg(fr))
    x, y = fr.w(q.pt((0, -10, 0)))
    pic.add(C.hand(x - 1.5, y - 2, 1.3, 16, "pinch", cuff=C.GROWN))
    a, b = fr.w((-10, 0, 84)), fr.w((-10, 0, 46))
    pic.arrow(fr, a, b, "bowl (everything goes back in)", tip=b, w=1.6, hs=4.4)
    return pic


def step7():
    sc = C.Scene(P)
    sc.put("tray")
    t = tower(sc, "b", lid=None, gaps={S6: 24})
    pic = C.Picture("step-7", "Step 7: tower B. The base stands on the tray, sieve 1 and sieve 3 are on it. Sieve 6 comes down on top.", size=S5, page=5, kind="try", step=7,
                    state=["base", S6, S3, S1], new=[], no_new_parts_reason="the same parts in another order", shows_answer=False, hides="empty parts")
    fr = pic.scene(sc, VIEW, crop=((4, 0, 47), 84))
    a = t[S6].pt((I["ro"] + 8, 0, 20))
    pic.arrow(fr, a, (a[0], a[1], a[2] - 34), "tower (sieve 6 straight down onto sieve 3)", w=1.6, hs=4.4)
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sc, d = C.Scene(P), Dots()
    X, Y = 80, 127
    what = {"a": ("top_a", None, None, "salt"), "b": ("beans", "lentils", "chia", "salt")}
    pos = {}
    for w, y in (("a", Y), ("b", 0)):
        for k, n in enumerate(list(ORDER[w][::-1]) + ["base"]):
            sc.put(n, at=(k * X, y, 0))
            pos[w, k] = (k * X, y)
            if what[w][k]:
                pile(sc, d, what[w][k], (k * X, y, floor_z(n)), I["ri"] if n == "base" else I["fi"])
    pic = C.Picture("answer", "The four levels of each tower after 50 slides, side by side. Tower A: beans, lentils and chia seeds lie together on sieve 1, sieves 3 and 6 are empty, salt lies in the base. "
                    "Tower B: beans on sieve 6, lentils on sieve 3, chia seeds on sieve 1, salt in the base.", size=(126, 58), page=6, kind="science", state=["base", S6, S3, S1], shows_answer=True)
    fr = pic.scene(sc, (44, 0), region=None, room=(0, 0, 5, 14))
    pic.add(d.svg(fr))
    names = {"a": ("the rest", "empty", "empty", "salt"), "b": ("beans", "lentils", "chia seeds", "salt")}
    for w in "ab":
        for k in range(4):
            x, y = fr.w((*pos[w, k], 0))
            y = fr.w((pos[w, k][0], pos[w, k][1] - I["ro"], 0))[1]
            pic.add(C.boxed(x, y + 2.6, names[w][k]))
        y = fr.w((*pos[w, 0], 14))[1]
        pic.add(C.text(8, y - 1.5, "tower", 3.9), C.text(8, y + 5.5, w.upper(), 8, weight=900, colour=C.PLUM))
    return pic


def science():
    """sieve 6 cut open through a row of holes: a bean is wider than a hole, the smaller bits fall"""
    sc = C.Scene(P)
    y0 = min(I["s6"], key=abs)
    sc.put(S6)
    sc.cut((0, y0, 0), (0, -1, 0))
    xs = sorted(sorted(I["s6"], key=abs)[:3])
    z = I["ft"][S6]
    pic = C.Picture("science", "Sieve 6 cut open, close up. A bean is wider than a hole: it lies on top and stays. A lentil, chia seeds and grains of salt are smaller and fall through.", size=(66, 34), page=6, kind="science", state=[S6], shows_answer=True)
    b, l = Mesh(), Mesh()
    b.blob((0, 0, 0), (6.9, 4.0, 3.6), math.pi / 2, n=28, m=16)
    l.blob((0, 0, 0), (2.2, 2.2, 1.1), 0.4, 1.1, n=24, m=12)
    P.add("a bean", b, BEAN, id=None), P.add("a lentil", l, LENTIL, id=None)
    dz = 3.6 * (1 - (3.0 / 4.0) ** 2) ** 0.5                             # the bean, 8 mm wide, rests on the two edges of a 6 mm hole
    sc.put("a bean", at=(xs[0], y0 + 7, z + dz), cut=False)
    sc.put("a lentil", at=(xs[1], y0 + 2.4, -1.7), cut=False)
    fr = pic.scene(sc, (6, 0), crop=((xs[1], y0, 2.7), 16.6))
    s = fr.s
    for dx, dz, q in ((-1.3, 1.4, "chia"), (1.2, -2.6, "chia"), (-0.4, -3.6, "salt"), (1.5, 2.4, "salt"), (-1.7, -2.2, "salt"), (0.3, 4.6, "salt")):
        x, y = fr.w((xs[2] + dx, y0, dz))
        pic.add(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{0.65 * s:.2f}" ry="{1.05 * s:.2f}" fill="{CHIA}" stroke="{C.INK}" stroke-width="0.3"/>' if q == "chia" else
                f'<rect x="{x - 0.19 * s:.2f}" y="{y - 0.19 * s:.2f}" width="{0.38 * s:.2f}" height="{0.38 * s:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.3"/>')
    pic.add(C.leader(40, 5, *fr.w((xs[0] + 1.6, y0, z + 4.6))), C.boxed(47, 5, "too wide: stays"), C.boxed(14.6, 29.8, "smaller: falls"))
    x, y = fr.w((xs[2] + 4.6, y0, -4))
    pic.add(C.arrow(x, y - 5, x, y + 3, w=1.4, hs=4))
    return pic


def paper():
    """a square of paper towel 100 mm wide in a sieve: flat on the floor, its edges up the side, corners highest"""
    m, n, r = Mesh(), 72, I["fi"] - 0.6
    R = lambda a: 50 / max(abs(math.cos(a)), abs(math.sin(a)))
    ring = []
    for q, z in ((0.0, 0), (r * 0.97, 0), (r, 1.2)):
        ring.append([(q * math.cos(2 * math.pi * j / n), q * math.sin(2 * math.pi * j / n), z) for j in range(n)])
    top = [(r * math.cos(a), r * math.sin(a), R(a) - r) for a in (2 * math.pi * j / n for j in range(n))]
    ring.append(top)
    for off in (0.0, 0.5):                                              # inside and outside face, 0.5 mm thick
        for k in range(len(ring)):
            f = 1 - off / r
            m.v += [(x * f, y * f, z + (off if k < 2 else 0)) for x, y, z in ring[k]]
    N = len(ring)
    at = lambda s, k, j: (s * N + k) * n + j % n
    for j in range(n):
        for k in range(N - 1):
            a, b, c, d = at(0, k, j), at(0, k, j + 1), at(0, k + 1, j + 1), at(0, k + 1, j)
            m.t += [(a, b, c), (a, c, d)] if k else [(a, c, d)]
            a, b, c, d = at(1, k, j), at(1, k, j + 1), at(1, k + 1, j + 1), at(1, k + 1, j)
            m.t += [(a, c, b), (a, d, c)] if k else [(a, d, c)]
        a, b, c, d = at(0, N - 1, j), at(0, N - 1, j + 1), at(1, N - 1, j + 1), at(1, N - 1, j)
        m.t += [(a, b, c), (a, c, d)]
    return m


def filt():
    sc = C.Scene(P)
    sc.put("tray")
    sc.put("base")
    z = I["a"][S6]
    sc.put(S1, at=(0, 0, z))
    P.add("paper towel", paper(), "#fdfdfb", id=None)
    sc.put("paper towel", at=(0, 0, z + I["ft"][S1]), rz=45)
    pic = C.Picture("filter", "9 to 12: sieve 1 stands on the base. A piece of paper towel lies in it, its edges up the side. Salt water is poured in slowly from a mug.", size=(48, 46), page=6, kind="try", state=["base", S1], shows_answer=False, hides="no salt can be seen")
    P.add("mug", lambda: C.cup(78, 88, 4), "#e7eef4", id=None)
    mug = sc.put("mug", at=(92, 0, 92), tilt=[("y", -66)])
    lip = mug.pt((-37, 0, 88))
    zf = z + I["ft"][S1] + 1.0                                         # the stream ends on the paper
    sc.water(C.cylinder(5, lip[2] + 1 - zf), name="stream", at=(lip[0] - 1.5, 0, zf))
    fr = pic.scene(sc, VIEW, crop=((26, 0, 52), 74))
    x, y = fr.w(mug.pt((30, -28, 30)))
    pic.add(C.hand(x, y, 1.2, -8, "flat"))
    return pic


def drops():
    sc = C.Scene(P)
    sc.put("lid")
    q = syringe(sc, (15, -12, 22), 4)
    pic = C.Picture("drops", "The lid upside down. A syringe with a little salt water points straight down over it, and a drop falls. Four drops already lie on the lid, apart from each other.", size=(48, 38), page=6, kind="try", state=["lid"], shows_answer=False, hides="wet drops: no salt yet")
    fr = pic.scene(sc, (30, 0), crop=((0, 0, 24), 58))
    k = fr.s
    for x, y in ((-3, -1), (-18, 6), (1, 15), (-12, -14)):
        X, Y = fr.w((x, y, I["bf"]))
        pic.add(f'<ellipse cx="{X:.2f}" cy="{Y:.2f}" rx="{3.6 * k:.2f}" ry="{2.2 * k:.2f}" fill="{C.WATER_TOP}" stroke="{C.WATER_LINE}" stroke-width="0.4"/><path d="M{X - 1.8 * k:.2f},{Y - 0.5 * k:.2f}q{0.7 * k:.2f},{-0.9 * k:.2f} {1.8 * k:.2f},{-0.9 * k:.2f}" stroke="#ffffff" stroke-width="0.5" fill="none" stroke-linecap="round"/>')
    X, Y = fr.w((15, -12, 12))                                          # the fifth drop, falling
    pic.add(f'<path d="M{X:.2f},{Y - 4 * k:.2f}C{X + 0.6 * k:.2f},{Y - 2 * k:.2f} {X + 2.4 * k:.2f},{Y - 0.6 * k:.2f} {X + 2.4 * k:.2f},{Y + 1.2 * k:.2f}A{2.4 * k:.2f},{2.4 * k:.2f} 0 1 1 {X - 2.4 * k:.2f},{Y + 1.2 * k:.2f}C{X - 2.4 * k:.2f},{Y - 0.6 * k:.2f} {X - 0.6 * k:.2f},{Y - 2 * k:.2f} {X:.2f},{Y - 4 * k:.2f}Z" fill="{C.WATER_TOP}" stroke="{C.WATER_LINE}" stroke-width="0.4"/>')
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-window": adult_window, "adult-trial": adult_trial, "adult-table": adult_table, "step-1": step1, "step-2": step2,
        "guess-a": lambda: guess("a", "a", "Guess A: tower A, with 1 on top."), "guess-b": lambda: guess("b", "b", "Guess B: tower B, with 6 on top."),
        "guess-c": lambda: guess("c", "ab", "Guess C: tower A equals tower B: no difference."), "step-3": step3, "step-4": step4,
        "step-5": lambda: opened("step-5", "a", 5, "Step 5: tower A is opened. A grown-up's one hand holds the lower part still, the other lifts sieve 1 straight up; the lid lies on the tray. A question mark lies over each open sieve."),
        "step-6": step6, "step-7": step7, "step-8": lambda: slide("step-8", "b", 8, 5, S5, 82),
        "step-9": lambda: opened("step-9", "b", 9, "Step 9: tower B is opened. A grown-up's one hand holds the lower part still, the other lifts sieve 6 straight up; the lid lies on the tray. A question mark lies over each open sieve."),
        "record": record, "answer": answer, "science": science, "filter": filt, "drops": drops}
if __name__ == "__main__":
    pics = []
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
            pics.append(r)
    man.write()
    if os.environ.get("SHEET"):
        w, h, body = C.sheet(pics, cols=int(os.environ["SHEET"]))
        p = os.path.join(C.ROOT, "scratch", "CH+2", "sheet.svg")
        open(p, "w", encoding="utf-8").write(C.svg(w, h, body))
        import render
        render.svg_to_png(p, p[:-4] + ".png", 2000)
