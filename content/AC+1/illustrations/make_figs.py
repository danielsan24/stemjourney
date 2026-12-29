#!/usr/bin/env python3
"""The pictures of the card AC+1 "The Wave Ladder", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/AC+1/illustrations/make_figs.py [name ...]
Two world frames of the CAD. Hanging: X along the bars, the child at -Y, Z up, 0 = the top handle, 13 = the bottom handle, bar 6 has
the coloured dot. In the racks: x across, y along the row, the child at -y. Every turned ladder is a moment of model.py. String is a
real tube, drawn thicker than it is where the picture is small. The wave that comes back from a held bottom is drawn on page 6 only;
the guess pictures show three made-up endings, drawn alike.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

HV = (24, 0)                              # the hanging ladder: straight from the front, as the child sees it
RV = (38, 32)                             # the row in the racks
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("AC+1")
M = P.cad("experiments/AC+1/cad/ac_plus_1.py")
I = P.num("nums", lambda: dict(n=M.N_BARS, p=M.PITCH, sx=M.STRING_X, hy=M.HOLE_Y, jam=M.jam_y(1.0), bt=M.BAR_T, ht=M.HANDLE_T, base=M.RACK_BASE, rl=M.RACK_L,
                               mid=M.MID_HOLE_Y, dx=M.BAR_L / 2 - M.PAD_X / 2, dy=M.PAD_Y / 2, dz=M.BAR_T - M.DOT_DEPTH, dr=M.DOT_D / 2, half=M.BAR_L / 2, tow=M.TOWER_Y))


def moments():
    """angles (deg, > 0: the dot towards the child) of all 14 parts at the swings of bar 6, from the model"""
    m = M.model()
    out = {}
    for b in ("free", "held"):
        o = np.degrees(m.simulate(m.nominal(), b)[:, 0, :])
        w = m.swings(np.radians(o[:, 6]))
        out[b] = [[round(float(v), 1) for v in o[int(t / m.DT)]] for _, t in w[:3]]
    return out


WAVE = P.num("moments", moments)
REST = [0.0] * 14
STRING, DOT = C.CORAL, C.PLUM
N = I["n"] + 1
P.add("bar", lambda: M.bar(), C.SUN)
P.add("bar6", lambda: M.bar(), C.SUN, id="bar", label="bar",
      decals=[([(I["dx"] + I["dr"] * math.cos(a), I["dy"] + I["dr"] * math.sin(a), I["dz"]) for a in np.linspace(0, 2 * math.pi, 41)[:-1]], DOT)])
P.add("handle", lambda: M.handle(), C.SKY)
P.add("rack", lambda: M.rack(), C.GREY)
ROLL_D, ROLL_W, ROLL_H = 62, 24, 32       # a roll of tape of about 80 g
P.add("roll", lambda: C.cylinder(ROLL_D, ROLL_W, hole=ROLL_H), "#d9b98a", id=None, label="roll of tape")
P.add("core", lambda: C.cylinder(ROLL_H, ROLL_W + 0.4, hole=ROLL_H - 5), "#f0e6d2", id=None)
P.add("tip", lambda: C.cylinder(2.6, 14), "#ffffff", id=None)


# ---------------------------------------------------------------- string: tubes as meshes
class Mesh:
    """triangles in the form cadfig expects from a solid"""

    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        class V:
            __slots__ = ("X", "Y", "Z")

            def __init__(s, p):
                s.X, s.Y, s.Z = map(float, p)
        return [V(p) for p in self.v], self.t

    def tube(self, pts, d, n=20):
        q = [np.array(p, float) for p in pts]
        u = lambda v: v / np.linalg.norm(v)
        last = len(q) - 1
        tan = [u(q[1] - q[0]) if i == 0 else u(q[-1] - q[-2]) if i == last else u(u(q[i] - q[i - 1]) + u(q[i + 1] - q[i])) for i in range(len(q))]
        e = np.array([1.0, 0, 0]) if abs(tan[0][0]) < 0.8 else np.array([0, 1.0, 0])
        k0 = len(self.v)
        for p, t in zip(q, tan):
            e = u(e - t * (e @ t))
            f = np.cross(t, e)
            self.v += [p + d / 2 * (math.cos(a) * e + math.sin(a) * f) for a in (2 * math.pi * j / n for j in range(n))]
        for i in range(last):
            r, s = k0 + i * n, k0 + (i + 1) * n
            for j in range(n):
                k = (j + 1) % n
                self.t += [(r + j, r + k, s + k), (r + j, s + k, s + j)]
        for base, p, flip in ((k0, q[0], True), (k0 + last * n, q[-1], False)):
            c = len(self.v)
            self.v.append(p)
            self.t += [(c, base + (j + 1) % n, base + j) if flip else (c, base + j, base + (j + 1) % n) for j in range(n)]
        return self

    def ball(self, c, r, n=14):
        k0, m = len(self.v), n // 2
        c = np.array(c, float)
        self.v.append(c + [0, 0, r])
        for i in range(1, m):
            a = math.pi * i / m
            self.v += [c + r * np.array([math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)]) for b in (2 * math.pi * j / n for j in range(n))]
        end = len(self.v)
        self.v.append(c - [0, 0, r])
        at = lambda i, j: k0 + 1 + (i - 1) * n + j % n
        for j in range(n):
            self.t += [(k0, at(1, j), at(1, j + 1)), (end, at(m - 1, j + 1), at(m - 1, j))]
            for i in range(1, m - 1):
                self.t += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
        return self


def rounded(pts, r=3.0, n=5):
    """an open polyline with its corners rounded"""
    q = [np.array(p, float) for p in pts]
    out = [q[0]]
    for a, p, b in zip(q, q[1:], q[2:]):
        la, lb = np.linalg.norm(a - p), np.linalg.norm(b - p)
        k = min(r, la * 0.45, lb * 0.45)
        s, e = p + (a - p) / la * k, p + (b - p) / lb * k
        out += [(1 - t) ** 2 * s + 2 * t * (1 - t) * p + t * t * e for t in np.linspace(0, 1, n + 1)]
    return out + [q[-1]]


_n = [0]


def string(sc, mesh, **k):
    _n[0] += 1
    nm = f"string{_n[0]}"
    P.add(nm, mesh, STRING, id=None, label="string")
    return sc.put(nm, **k)


def knot(m, c, d, away=(0, 0, 1), tail=9.0, across=(1, 0, 0)):
    """a double knot at c with two short tails"""
    c, a, x = np.array(c, float), np.array(away, float), np.array(across, float)
    m.ball(c - x * d * 0.55, d * 0.95)
    m.ball(c + x * d * 0.55, d * 0.95)
    for s in (-1, 1):
        m.tube(rounded([c, c + a * tail * 0.5 + s * x * tail * 0.5, c + a * tail * 0.45 + s * x * tail], 2), d * 0.85)


# ---------------------------------------------------------------- the hanging ladder
def th(i):
    return I["ht"] if i in (0, N) else I["bt"]


def hang(sc, i, deg, colour6=True, **k):
    """part i as in the CAD's hang(); deg > 0 brings the dot towards the child"""
    a = math.radians(-deg)
    at = (math.sin(a) * I["jam"], -math.cos(a) * I["jam"], -I["p"] * i - th(i) / 2)
    return sc.put("handle" if i in (0, N) else "bar6" if i == 6 and colour6 else "bar", at=at, rz=-deg, **k)


def spot(i, deg, x, y=None, z=0.0):
    """world point of a point of part i: x along it, y measured from the string line, z from its middle"""
    a = math.radians(-deg)
    y = 0 if y is None else y
    return (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), -I["p"] * i + z)


def dot_at(deg, i=6):
    return spot(i, deg, I["dx"], I["dy"] - I["jam"], I["bt"] / 2)


def ladder(sc, deg, d=2.0, first=0, last=N, roll=True, top=True):
    out = {i: hang(sc, i, deg[i]) for i in range(first, last + 1)}
    m = Mesh()
    for s in (-1, 1):
        for i in range(first, last):
            m.tube([spot(i, deg[i], s * I["sx"], 0, 0), spot(i + 1, deg[i + 1], s * I["sx"], 0, 0)], d)
    if first > 0:                                             # the strings go on upwards, out of the picture
        for s in (-1, 1):
            m.tube([spot(first, deg[first], s * I["sx"]), spot(first - 1, deg[first - 1], s * I["sx"])], d)
    elif top:                                                 # over the top handle to the knot
        z = th(0) / 2 + d / 2
        for s in (-1, 1):
            m.tube(rounded([spot(0, deg[0], s * I["sx"], 0, 0), spot(0, deg[0], s * I["sx"], 0, z + 1), spot(0, deg[0], 0, 0, z + 1.5)], 2), d)
        knot(m, spot(0, deg[0], 0, 0, z + 2.0), d, (0, 0, 1), 8)
    if last == N:                                             # under the bottom handle, from hole to hole
        z = -th(N) / 2 - d / 2 - 0.2
        m.tube(rounded([spot(N, deg[N], -I["sx"], 0, 0), spot(N, deg[N], -I["sx"], 0, z), spot(N, deg[N], I["sx"], 0, z), spot(N, deg[N], I["sx"], 0, 0)], 1.5), d)
        if roll:
            hung_roll(sc, m, deg[N], d)
    else:
        for s in (-1, 1):
            m.tube([spot(last, deg[last], s * I["sx"]), spot(last + 1, deg[last + 1], s * I["sx"])], d)
    string(sc, m)
    return out


ROLL_DROP = 100.0                                             # bottom handle to the roll's upper edge


def hung_roll(sc, m, deg, d):
    """the 30 cm string: through the middle hole and round the handle's flat edge, a knot, one strand, round the ring of the roll"""
    y = I["mid"] - I["jam"]
    f = -I["jam"] - d / 2 - 0.4
    zt, zb = th(N) / 2 + d / 2, -th(N) / 2 - d / 2
    kn = np.array(spot(N, deg, 0, (y + f) / 2, zb - 7))
    a = [spot(N, deg, 0, y, zb + 1), spot(N, deg, 0, y, zt), spot(N, deg, 0, f, zt), spot(N, deg, 0, f, zb)]
    m.tube(rounded([kn] + a + [kn], 1.2), d)
    knot(m, kn, d, (0, -0.3, -0.6), 7)
    x, yk, _ = kn
    top = -I["p"] * N - ROLL_DROP
    w = (ROLL_D - ROLL_H) / 2 + 3
    k2 = (x, yk, top + 9)
    m.tube([kn, k2], d)
    q = ROLL_W / 2 + d / 2 + 0.6                                   # round the ring, front and back
    m.tube(rounded([k2, (x, yk - q, top), (x, yk - q, top - w), (x, yk + q, top - w), (x, yk + q, top), k2], 2), d)
    knot(m, k2, d, (0, -0.3, 0.7), 7)
    for nm, e in (("roll", 0), ("core", 0.2)):
        sc.put(nm, at=(x, yk + ROLL_W / 2 + e, top - ROLL_D / 2), tilt=[("x", 90)])
    sc.roll = (x, yk - ROLL_W / 2, top - ROLL_D / 2)


# ---------------------------------------------------------------- the row in the racks
def yrow(i):
    return I["p"] / 2 + I["p"] * i


def stand(sc, i, dz=0.0):
    return sc.put("handle" if i in (0, N) else "bar6" if i == 6 else "bar", at=(0, yrow(i) + th(i) / 2, I["base"] + dz), tilt=[("x", 90)])


def racks(sc):
    return [sc.put("rack"), sc.put("rack", at=(0, 2 * I["rl"], 0), rz=180)]


def strand(sc, z, d, front, far=16, ends=True, m=None):
    """the string through all holes; z(i) = its height above the flat edge in part i; front: loose ends towards the child"""
    m = m or Mesh()
    for s in (-1, 1):
        pts = [(s * I["sx"], yrow(i), I["base"] + z(i)) for i in range(N + 1)]
        end = [(s * p[0], p[1], p[2]) for p in front][::-1] if ends else []
        m.tube(rounded(end + pts + [(s * I["sx"], yrow(N) + far * 0.6, pts[-1][2])], 4), d)
    zf = I["base"] + z(N)
    y = yrow(N) + far * 0.6
    m.tube([(I["sx"] * math.cos(t), y + (far * 0.4) * math.sin(t), zf) for t in np.linspace(0, math.pi, 13)], d)
    return string(sc, m)


# ---------------------------------------------------------------- 2D helpers: hands and people
def line(pts, w, col, extra=""):
    return f'<path d="M{" ".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def limb(pts, w, col, lw=0.45):
    return line(pts, w + 2 * lw, C.INK) + line(pts, w, col)


def ring(fr, deg, r=2.6, i=6, at=None):
    X, Y = fr.w(at or dot_at(deg, i))
    q = f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{r}" fill="none"'
    return f'{q} stroke="#ffffff" stroke-width="1.7"/>{q} stroke="{C.INK}" stroke-width="0.8"/>'


def six(deg):
    """a point on the end of bar 6 that has no dot: its label never covers the coloured dot"""
    return spot(6, deg, -I["half"] + 5, 2, I["bt"] / 2)


def fit(box, x0, x1, top):
    """a region of the scene (camera mm) that fills the box exactly, from `top` downwards"""
    return (x0, top - (x1 - x0) * box[3] / box[2], x1, top)


def top_hands(fr, deg, s, cuff=C.CHILD, arms=(-24, 204)):
    """the child's two hands at the ends of the top handle"""
    o = []
    for x, a in ((I["half"] - 5, arms[0]), (-I["half"] + 5, arms[1])):
        X, Y = fr.w(spot(0, deg, x, -1, 0))
        o.append(C.hand(X, Y, s, a, "pinch", cuff=cuff))
    return "".join(o)


def fingers(pic, fr, deg, s):
    """the helper's hands: at each end one finger in front of the bottom handle and one behind it"""
    back, front = "", ""
    lw = 0.42
    for k in (-1, 1):
        X, Y = fr.w(spot(N, deg, k * (I["half"] - 13), 0, 0))
        g = 3.0 * s
        kx = X + k * 13 * s
        back += limb([(kx, Y - 1.0 * s), (X, Y - g)], 2.6 * s, C.SKIN, lw)
        front += limb([(kx + k * 7 * s, Y + 1.5 * s), (kx + k * 3 * s, Y + 0.6 * s)], 6.6 * s, C.SKIN, lw)
        front += limb([(kx + k * 1.0 * s, Y + 2.2 * s), (X, Y + g)], 2.6 * s, C.SKIN, lw) + line([(kx + k * 2.5 * s, Y + 0.8 * s), (kx + k * 1.0 * s, Y + 2.2 * s)], 2.6 * s, C.SKIN)
        x0 = kx + k * 8.5 * s
        front += f'<rect x="{min(x0, x0 + k * 6 * s):.2f}" y="{Y - 2.9 * s:.2f}" width="{6 * s:.2f}" height="{9 * s:.2f}" rx="{1.2 * s:.2f}" fill="{C.GROWN}" stroke="{C.INK}" stroke-width="0.42"/>'
    pic.under.insert(0, back)
    pic.add(front)


def face(x, y, r, d, skin, hair="#5b4636"):
    """a head from the side, looking to the right (d = 1) or the left (-1)"""
    q = lambda a, b: f"{x + d * a * r:.2f},{y + b * r:.2f}"
    st = f'stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"'
    return (f'<path d="M{q(0.94, -0.12)}L{q(1.2, 0.18)}L{q(0.92, 0.28)}Z" fill="{skin}" {st}/><circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{skin}" {st}/>'
            f'<path d="M{q(0.95, -0.32)}A{r:.2f},{r:.2f} 0 1 {0 if d > 0 else 1} {q(-0.8, 0.6)}Q{q(-0.35, 0.1)} {q(-0.2, -0.35)}Q{q(0.4, -0.3)} {q(0.95, -0.32)}Z" fill="{hair}" {st}/>'
            f'<circle cx="{x + d * 0.55 * r:.2f}" cy="{y - 0.02 * r:.2f}" r="{0.11 * r:.2f}" fill="{C.INK}"/>'
            f'<path d="M{q(0.45, 0.5)}Q{q(0.65, 0.62)} {q(0.8, 0.48)}" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>')


def child_stands(x, floor, k, hand):
    """a child of 135 cm from the side, looking right; k = picture mm for 1 cm; hand = where the hands are"""
    y = lambda cm: floor - cm * k
    sh, el = (x, y(104)), (x + 1 * k, y(84))
    o = limb([(x - 1 * k, y(62)), (x - 2 * k, y(4))], 9 * k, "#3d5a80") + limb([(x + 1 * k, y(62)), (x + 2 * k, y(4))], 9 * k, "#4f6f99")
    for a in (-2, 2):
        o += limb([(x + a * k, y(2.6)), (x + (a + 10) * k, y(2.6))], 5 * k, C.INK, 0.1)
    o += limb([(x, y(102)), (x, y(66))], 19 * k, C.CHILD) + limb([(x + 1 * k, y(112)), (x + 0.5 * k, y(108))], 7 * k, C.SKIN_CHILD)
    o += face(x + 1.5 * k, y(123), 11.5 * k, 1, C.SKIN_CHILD)
    return o + limb([el, hand], 6 * k, C.SKIN_CHILD) + limb([sh, el], 8 * k, "#8cc4a0") + limb([(hand[0] - 0.5 * k, hand[1]), hand], 7 * k, C.SKIN_CHILD)


def helper_sits(x, floor, k, hand):
    """a grown-up who sits on the floor, from the side, looking left, arms straight to the bottom handle"""
    y = lambda cm: floor - cm * k
    o = limb([(x, y(9)), (x - 26 * k, y(30)), (x - 40 * k, y(5))], 12 * k, "#6b5b73")
    o += limb([(x - 42 * k, y(3)), (x - 50 * k, y(3))], 6 * k, C.INK, 0.1)
    o += limb([(x + 2 * k, y(54)), (x, y(14))], 24 * k, C.GROWN) + limb([(x + 1 * k, y(70)), (x + 1 * k, y(66))], 9 * k, C.SKIN)
    o += face(x, y(84), 13 * k, -1, C.SKIN, "#3b3b46")
    s = (x + 1 * k, y(57))
    e = (s[0] + (hand[0] - s[0]) * 0.55, s[1] + (hand[1] - s[1]) * 0.55)
    return o + limb([e, hand], 6.5 * k, C.SKIN) + limb([s, e], 9 * k, "#7fa9d2")


def side_ladder(x, y, k):
    """the ladder from its side, true to scale: x = the string line, y = the top handle; returns (svg, bottom handle y, roll's middle y)"""
    p = I["p"] / 10 * k
    o = line([(x, y), (x, y + p * N)], 0.5, STRING) + line([(x, y + p * N), (x, y + p * N + ROLL_DROP / 10 * k)], 0.5, STRING)
    for i in range(N + 1):
        col, w, h = (C.SKY, 1.9 * k, 0.9) if i in (0, N) else (C.SUN, 1.4 * k, 0.7)
        o += f'<rect x="{x - w / 2:.2f}" y="{y + p * i - h / 2:.2f}" width="{w:.2f}" height="{h}" fill="{col}" stroke="{C.INK}" stroke-width="0.28"/>'
    yb = y + p * N + ROLL_DROP / 10 * k
    o += f'<rect x="{x - 1.2 * k:.2f}" y="{yb:.2f}" width="{2.4 * k:.2f}" height="{ROLL_D / 10 * k:.2f}" rx="0.4" fill="#d9b98a" stroke="{C.INK}" stroke-width="0.4"/>'
    return o, y + p * N, yb + ROLL_D / 20 * k


def scene_people(pic, box, k, helper=True):
    """child, ladder and helper on one floor; box = (x of the child, floor y)"""
    x0, floor = box
    pic.add(f'<rect x="0.5" y="{floor:.2f}" width="{pic.w - 1:.2f}" height="{pic.h - floor - 0.5:.2f}" fill="#dfe3e8"/>', line([(0.5, floor), (pic.w - 0.5, floor)], 0.5, C.INK))
    xl, yt = x0 + 38 * k, floor - 86 * k
    sv, yb, yr = side_ladder(xl, yt, k)
    if helper:
        pic.add(helper_sits(xl + 56 * k, floor, k, (xl + 2.5 * k, yb)))
    pic.add(sv, child_stands(x0, floor, k, (xl - 1.5 * k, yt)))
    return xl, yt, yb, yr


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    w = WAVE["free"][0]
    ladder(sc, w, 2.0)
    pic = C.Picture("hero", "The finished ladder hangs from a child's two hands. Two blue handles, one at the top and one at the bottom, and twelve yellow bars hang on two red strings. "
                    "A roll of tape hangs below. A wave runs down: the middle bars are turned, the bars above and below are at rest. The dot of bar 6 is coloured.",
                    size=(98, 196), page=1, kind="cover", state=["bar", "handle"], shows_answer=False, hides="only the wave on its way down, bottom free")
    fr = pic.scene(sc, HV, box=(20, 14, 58, 176), lw=0.4)
    pic.add(top_hands(fr, w[0], 1.05))
    pic.add(ring(fr, w[6], 4.2))
    pic.arrow(fr, (90, fr.w((0, 0, -100))[1]), (90, fr.w((0, 0, -215))[1]), "the way of the wave (beside the ladder)", w=1.6, hs=4.6)
    pic.add(C.boxed(87, fr.w((0, 0, -84))[1], "wave"))
    for X, Y, n, at in ((18, 8, "top handle", spot(0, w[0], -36, -2, 2.2)), (82, 8, "knot", (0, -1.6, 6.6)),
                        (12, fr.w((0, 0, -150))[1], "bar 6", six(w[6])), (14, fr.w((0, 0, -245))[1], "bar", spot(10, w[10], -52, 0, 1.2)),
                        (17, fr.w((0, 0, -338))[1], "bottom handle", spot(13, 0, -44, -3, 2.2)), (80, fr.w((0, 0, -372))[1], "string", (0.1, -4.6, -372)),
                        (17, 184, "roll of tape", (sc.roll[0] - 22, sc.roll[1], sc.roll[2]))):
        pic.pointer(fr, X, Y, n, at)
    return pic


def parts():
    sc = C.Scene(P)
    for k in range(12):
        sc.put("bar", at=(0, -k * 19, 0))
    for k in range(2):
        sc.put("handle", at=(0, 26 + k * 42, 0))
        sc.put("rack", at=(100 + k * 42, -81, 0))
    pic = C.Picture("parts", "The printed parts laid out: twelve bars, each with a dot at one end, two handles and two racks.", size=(79, 86), page=1, kind="bom",
                    state=["bar", "handle", "rack"], new=[], shows_answer=False)
    fr = pic.scene(sc, (90, 0), room=(0, 0, 8, 5))
    y = 80.5
    X, Y = fr.w((-60, 51, 0))
    pic.add(C.leader(X, Y, *fr.w((-30, 32, 4))))
    pic.pointer(fr, X, Y, "2 handles", (-30, 72, 4.4))
    pic.pointer(fr, 20, y, "12 bars", (-40, -206, 2.4))
    X, Y = fr.w((121, -111, 0))
    pic.add(C.leader(X, Y, *fr.w((142, -77, 1.6))))
    pic.pointer(fr, X, Y, "2 racks", (100, -77, 1.6))
    pic.pointer(fr, 46, y, "dot", (I["dx"], -209 + 2.2, 2.4))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def tower(z_in, d=1.5, part="bar", tip=False):
    """one part in front of the reader, a string through its right hole at height z_in"""
    sc = C.Scene(P)
    it = sc.put(part, at=(0, 0, 0), tilt=[("x", 90)])
    m = Mesh()
    m.tube([(I["sx"], -40, z_in), (I["sx"], 40, z_in)], d)
    string(sc, m)
    return sc, it


def adult_slit():
    pic = C.Picture("adult-slit", "Two close-ups of a bar. Left: the string goes through the round hole. Right: the string is pulled down into the narrow slit under the hole, where it jams above the slit's end.",
                    size=(82, 43), page=2, kind="inset", state=["bar"], drawn=["bar"], shows_answer=False, hides="nothing: one bar only")
    P_ = [(21, I["hy"], "1 through"), (61, I["jam"], "2 down: it jams")]
    for x, z, t in P_:
        sc, it = tower(z)
        sc.items[-1].at = np.array([0, 0, 0.0])
        zf = pic.zoom(None, (I["sx"], 0, 8.4), 9.5, (x, 17), 15.5, sc=sc, view=(12, 24), lw=0.5)
        pic.parts = P
        pic.add(C.boxed(x, 37.8, t))
        if z == I["jam"]:
            s, e = zf.w((-0.2, -1.2, 14)), zf.w((-0.2, -1.2, 6.4))
            pic.arrow(zf, s, e, "string, down into the slit (beside it)", w=1.4, hs=4)
    return pic


def adult_weigh():
    sc = C.Scene(P)
    P.add("scale", lambda: C.block(150, 120, 14), "#dfe4ea", id=None)
    P.add("plate", lambda: C.cylinder(100, 4), "#f4f6f8", id=None)
    sc.put("scale")
    sc.put("plate", at=(0, 12, 14))
    sc.put("roll", at=(0, 12, 18))
    sc.put("core", at=(0, 12, 18))
    pic = C.Picture("adult-weigh", "A roll of tape lies on a kitchen scale. The sign says 50 to 120 grams.", size=(82, 27), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only the roll")
    fr = pic.scene(sc, (32, -18), box=(3, 1.5, 46, 24))
    q = [fr.w(p) for p in ((-26, -60, 4), (26, -60, 4), (26, -60, 11), (-26, -60, 11))]
    pic.add('<path d="M' + " ".join(f"{a:.2f},{b:.2f}" for a, b in q) + f'Z" fill="#c9e2d2" stroke="{C.INK}" stroke-width="0.35"/>')
    pic.add(C.boxed(66, 9, "50 to 120 g"), C.tick(66, 18, 7))
    return pic


def adult_people():
    pic = C.Picture("adult-people", "A child stands on the floor and holds the ladder by its top handle, elbows against the sides. A grown-up sits on the floor with straight arms and holds the bottom handle. "
                    "Both faces are far from the ladder. The roll of tape hangs free, with no foot under it.",
                    size=(82, 71), page=3, kind="inset", state=[], shows_answer=False, hides="everything hangs still")
    k = 0.47
    xl, yt, yb, yr = scene_people(pic, (13, 67), k)
    pic.add(C.leader(41, 19, xl + 0.2, yt + 6), C.boxed(41, 19, "ladder"), C.leader(52, 8, 44, yb - 1.4), C.boxed(62, 8, "straight arms"))
    pic.add(C.leader(30, 60, xl, yr + 1.2), C.boxed(30, 60, "keep clear"))
    return pic


def adult_roll():
    sc = C.Scene(P)
    d = 2.0
    ladder(sc, REST, d, first=12)
    pic = C.Picture("adult-roll", "The bottom handle and the roll of tape. The short string goes through the middle hole and round the handle, with a double knot. A single string goes down about 10 centimetres to the roll and round its ring, with a double knot.",
                    size=(82, 66), page=3, kind="inset", state=["handle", "bar"], shows_answer=False, hides="everything hangs still")
    fr = pic.scene(sc, (20, -16), region=None, box=(4, 2, 50, 62))
    z = -I["p"] * N
    pic.pointer(fr, 65, 27, "double knot", (1.6, -3.4, z - 9.6))
    pic.pointer(fr, 65, 45, "double knot", (1.6, -3.4, z - ROLL_DROP + 9))
    pic.pointer(fr, 65, 56, "roll of tape", (20, sc.roll[1], sc.roll[2]))
    pic.pointer(fr, 65, 13, "bottom handle", (46, -3, z + 2.2))
    a, b = fr.w((-34, 0, z - 4)), fr.w((-34, 0, z - ROLL_DROP))
    pic.add(C.dim(a[0], a[1], b[0], b[1], "10 cm"))
    return pic


# ---------------------------------------------------------------- page 4: build
S = (88.5, 43)
FREE_Z = lambda i: I["hy"]
JAM_Z = lambda i: I["jam"]
RACKED = ["rack", "handle", "bar"]


def row_scene(string_z=None, d=2.4, front=None):
    sc = C.Scene(P)
    racks(sc)
    it = [stand(sc, i) for i in range(N + 1)]
    if string_z:
        strand(sc, string_z, d, front)
    return sc, it


REGION_ROW = [None]


def row_picture(pic, sc, box, lw=0.32):
    return pic.scene(sc, RV, box=box, lw=lw)


FRONT = lambda h: [(I["sx"], -6, I["base"] + h), (I["sx"] + 2, -34, 4), (I["sx"] + 5, -100, 1.4)]


def step1():
    sc, it = row_scene()
    pic = C.Picture("step-1", "Step 1: the two racks lie end to end. A handle stands in the wide slot at each end, twelve bars stand between them, flat edge down. All dots are on the right and look at you. "
                    "A ring marks the coloured dot of bar 6, the sixth bar counted from you. The close-up shows a handle going down into the wide slot and a bar into a narrow slot.",
                    size=S, page=4, kind="build", step=1, state=RACKED, new=[("rack", 2), ("handle", 2), ("bar", 12)], shows_answer=False, hides="nothing: building")
    fr = row_picture(pic, sc, (2, 8.6, 64, 33.6))
    pic.add(ring(fr, 0, 2.7, at=it[6].pt((I["dx"], I["dy"], I["dz"]))))
    for i in (1, 6):
        x, y = fr.w(it[i].pt((-I["half"] + 6, 11, I["bt"])))
        pic.pointer(fr, 8 if i == 1 else 18, y - (7 if i == 1 else 8), f"bar {i}", it[i].pt((-I["half"] + 6, 9, I["bt"])))
    z = C.Scene(P)
    racks(z)
    h, b = stand(z, 0, 26), stand(z, 1, 26)
    zf = pic.zoom(None, (0, 28, 17), 34, (72, 26.4), 15.4, sc=z, view=(30, 34), lw=0.4)
    for i, x in ((0, -14.5), (1, 14.5)):
        pic.arrow(zf, (x, yrow(i) - th(i) / 2, 27), (x, yrow(i), 9), f"rack.{'wide' if i == 0 else 'narrow'} slot", w=1.2, hs=3.2, tip=zf.w((x, yrow(i) - th(i) / 2, 10.5)))
    pic.pointer(zf, 46, 38.8, "wide slot", (-15.5, yrow(0), I["base"] + 3.0))
    return pic


def step2():
    sc = C.Scene(P)
    racks(sc)
    [stand(sc, i) for i in range(N + 1)]
    strand(sc, FREE_Z, 2.4, FRONT(I["hy"]))
    pic = C.Picture("step-2", "Step 2: the string goes away from you through all the right holes, turns round behind the far handle, and comes back through all the left holes. Both ends are on your side. "
                    "The close-up shows the string's end, stiff with tape, in front of the right hole of a bar.",
                    size=S, page=4, kind="build", step=2, state=RACKED, new=[], no_new_parts_reason="the string is a home item; no printed part is added", shows_answer=False, hides="nothing: building")
    fr = row_picture(pic, sc, (15, 2.2, 71.5, 38.8))
    for s, t, a, b in ((1, "1", -100, -44), (-1, "2", -44, -100)):
        x = s * (I["sx"] + 17)
        pic.arrow(fr, (x, a, 2), (x, b, 2), f"string, {'away from you' if s > 0 else 'back to you'} (beside it)", w=1.3, hs=3.6)
        q = fr.w((s * (I["sx"] + 60), -56 + 12 * s, 2))
        pic.add(C.badge(q[0], q[1], t))
    z = C.Scene(P)
    z.put("bar", at=(0, 0, 0), tilt=[("x", 90)])
    m = Mesh()
    m.tube(rounded([(I["sx"], -20, I["hy"]), (I["sx"], -34, I["hy"] - 1), (I["sx"] + 2, -60, I["hy"] - 8)], 6), 1.5)
    string(z, m)
    z.put("tip", at=(I["sx"], -20, I["hy"]), tilt=[("x", 90)])
    zf = pic.zoom(None, (I["sx"] - 1, -9, 8.0), 13, (16, 16), 14.2, sc=z, view=(24, 40), lw=0.45)
    pic.arrow(zf, (I["sx"], -19, I["hy"]), (I["sx"], -1.5, I["hy"]), "bar.right hole", w=1.3, hs=3.6)
    pic.pointer(zf, 19, 26.5, "tape", (I["sx"], -25, I["hy"] + 1.3))
    return pic


def step3():
    sc, it = row_scene(JAM_Z, 2.4, FRONT(I["jam"]))
    pic = C.Picture("step-3", "Step 3: both strings now sit low in the slits of all bars and handles. The close-up shows two hands, one on each side of a bar, that pull the string down into the slit.",
                    size=S, page=4, kind="build", step=3, state=RACKED, new=[], no_new_parts_reason="the string is pulled into the slits; no part is added", shows_answer=False, hides="nothing: building")
    fr = row_picture(pic, sc, (15, 2.2, 71.5, 38.8))
    pic.pointer(fr, 43, 5, "start here", (-30, yrow(N), I["base"] + 9))
    z = C.Scene(P)
    z.put("bar", at=(0, 0, 0), tilt=[("x", 90)])
    m = Mesh()
    m.tube(rounded([(I["sx"], -22, I["jam"] - 1.5), (I["sx"], -1.2, I["jam"]), (I["sx"], 1.2, I["jam"]), (I["sx"], 22, I["jam"] - 1.5)], 2), 1.5)
    string(z, m)
    zf = pic.zoom(None, (2.0, 0, 6.5), 17, (16.5, 16.5), 14.8, sc=z, view=(16, 62), lw=0.45)
    a, b = zf.w((I["sx"], -14, I["jam"] - 0.5)), zf.w((I["sx"], 9.5, I["jam"] - 0.4))
    pic.add(C._clipped(C.hand(a[0], a[1], 0.5, 235, "pinch") + C.hand(b[0], b[1], 0.5, -55, "pinch"), '<circle cx="16.5" cy="16.5" r="14.5"/>'))
    s = zf.w((I["sx"], -1.2, 24))
    pic.arrow(zf, (s[0], s[1]), (I["sx"], -1.2, I["tow"] + 0.6), "string and bar.slit (from above)", w=1.4, hs=4)
    return pic


LOW = 14                                                  # a low view: the loop round the flat edge shows


def step4():
    d = 2.4
    sc = C.Scene(P)
    racks(sc)
    [stand(sc, i) for i in range(N + 1)]
    m = Mesh()
    zf_ = I["base"] + I["jam"]
    yk = yrow(0) - th(0) / 2 - 3
    for s in (-1, 1):
        m.tube(rounded([(s * I["sx"], yrow(0), zf_), (s * I["sx"], yk, zf_), (0, yk - 1, zf_)], 2), d)
    knot(m, (0, yk - 1, zf_), d, (0, -1, 0), 14)
    strand(sc, JAM_Z, d, None, far=6, ends=False, m=m)
    m2 = Mesh()                                              # the roll's string: middle hole, round the flat edge, a knot, one strand, round the roll's ring
    y0, y1, zm = yrow(N) - th(N) / 2, yrow(N) + th(N) / 2, I["base"] + I["mid"]
    zl = I["base"] + d / 2                                   # under the flat edge, on the floor of the rack
    kn = (0, y1 + 20, 4.2)
    m2.tube(rounded([kn, (0, y1 + 1, zm), (0, y0 - 1.6, zm), (0, y0 - 1.6, zl), (0, y1 + 1, zl), kn], 1.2), d)
    knot(m2, kn, d, (0, 1, 0), 9)
    ry = y1 + ROLL_DROP + ROLL_D / 2
    k2 = (0, ry - ROLL_D / 2 - 8, 3.0)
    m2.tube([kn, k2], d)
    zr, yi = ROLL_W + d / 2 + 0.6, ry - ROLL_H / 2 + 4
    m2.tube(rounded([k2, (0, ry - ROLL_D / 2 - 2, zr), (0, yi, zr), (0, yi, 1)], 2), d)
    knot(m2, k2, d, (0, -1, 0.2), 9)
    string(sc, m2)
    sc.put("roll", at=(0, ry, 0))
    sc.put("core", at=(0, ry, 0))
    pic = C.Picture("step-4", "Step 4: a double knot joins both string ends in front of the near handle, the top handle. Behind the far handle the roll of tape lies on the table, tied to the handle's middle hole. Two close-ups show the two knots.",
                    size=S, page=4, kind="build", step=4, state=RACKED, new=[("roll", 1)], no_new_parts_reason="knots and the roll of tape; no printed part is added", shows_answer=False, hides="nothing: building")
    fr = row_picture(pic, sc, (15, 2.2, 69, 38.8))
    z1 = pic.zoom(fr, (0, yk, zf_), 19, (75, 24.6), 12, sc=sc, view=(30, 24), lw=0.4)
    pic.add(C.boxed(73.5, 39.4, "top handle"))
    pic.arrow(fr, (26, y1 + 22, 0), (26, y1 + 84, 0), "roll of tape (the pull that checks the knots, beside the string)", w=1.3, hs=3.4)
    z2 = pic.zoom(fr, (0, y1 + 7, zm), 22, (13.2, 19), 11, sc=sc, view=(LOW, 180 - 58), lw=0.4)
    pic.add(C.boxed(17.6, 32.9, "bottom handle"), C.boxed(15, 39, "from behind"))
    return pic


# ---------------------------------------------------------------- page 5: try
T = (88.5, 46)


def step5():
    pic = C.Picture("step-5", "Step 5: left, a child stands on the floor and holds the ladder, elbows against the sides. Right, what the child sees: both hands hold the ends of the top handle, all dots are up and on the right, all bars rest.",
                    size=T, page=5, kind="try", step=5, state=["bar", "handle"], new=[], no_new_parts_reason="the ladder is lifted; no part is added", shows_answer=False, hides="all bars rest")
    sc = C.Scene(P)
    ladder(sc, REST, 2.0, last=7)
    b = (40.5, 3, 30.5, 42.7)          # the strings run on to the edge of the picture
    fr = pic.scene(sc, HV, box=b, lw=0.34, region=fit(b, -72, 72, 24))
    pic.add(top_hands(fr, 0, 0.55))
    pic.pointer(fr, 81, 33, "dots", spot(4, 0, I["dx"], -4, 1.2))
    pic.add(f'<rect x="0.5" y="0.5" width="32" height="{T[1] - 1}" fill="{C.BG}"/>')
    k = 0.31
    pic.w_, pic.w = pic.w, 32.6
    xl, yt, yb, yr = scene_people(pic, (10, 44), k, helper=False)
    pic.w = pic.w_
    pic.add(line([(32.4, 0.6), (32.4, T[1] - 0.6)], 0.45, C.INK), C.arrow(xl + 4.6, yt + 13, xl + 4.6, yt + 2, w=1.3, hs=3.6))
    return pic


def wave_ladder(pic, deg, box, d=3.2, lw=0.28):
    """the whole ladder; the roll's string runs down out of the picture from the middle hole of the bottom handle"""
    sc = C.Scene(P)
    it = ladder(sc, deg, d)
    top, lo = 30, -I["p"] * N * math.cos(math.radians(HV[0])) - 32
    x, y, w, h = box
    h2 = pic.h - 0.4 - y                                     # the box reaches the edge of the picture, at the same scale
    return sc, it, pic.scene(sc, HV, box=(x, y, w, h2), lw=lw, region=(-74, top - (top - lo) * h2 / h, 74, top))


def step6():
    pic = C.Picture("step-6", "Step 6: left, the top handle seen from above: the right hand turns it towards you, the left hand away, and straight back. Right, the ladder: the wave runs down, and bar 6 has swung with its coloured dot towards you.",
                    size=T, page=5, kind="try", step=6, state=["bar", "handle"], new=[], no_new_parts_reason="no part is added", shows_answer=False, hides="only the wave on its way down")
    w = WAVE["free"][0]
    sc, it, fr = wave_ladder(pic, w, (51.5, 1.5, 28.5, 42))
    pic.add(top_hands(fr, w[0], 0.5))
    y0, y1 = fr.w((0, 0, -60))[1], fr.w((0, 0, -190))[1]
    pic.arrow(fr, (84.8, y0), (84.8, y1), "the way of the wave (beside the ladder)", w=1.4, hs=4)
    pic.add(ring(fr, w[6]))
    pic.pointer(fr, 46.8, 33, "bar 6", six(w[6]))
    t = C.Scene(P)                                            # the top handle from above: rest pale, turned full
    deg = 45
    hang(t, 0, 0, ghost=True)
    hang(t, 0, deg)
    f2 = pic.scene(t, (90, 0), box=(5, 8.5, 29, 29), lw=0.36, region=(-85, -85, 85, 85))
    for x, a, tx in ((I["half"] - 8, -80, "right"), (-I["half"] + 8, -100, "left")):
        X, Y = f2.w(spot(0, deg, x, -1, 2))
        pic.add(C.hand(X, Y, 0.5, a, "pinch"))
    for a0, a1 in ((-4, -36), (176, 144)):
        pts = [f2.w((84 * math.cos(math.radians(a0 + (a1 - a0) * i / 20)), 84 * math.sin(math.radians(a0 + (a1 - a0) * i / 20)), 0)) for i in range(21)]
        pic.add(C.poly_arrow(pts, w=1.3, hs=3.4))
    pic.add(C.text(19.6, 6.5, "from above"), C.text(19.6, 42.8, "there, back, still!", weight=800), line([(39, 0.6), (39, T[1] - 0.6)], 0.45, C.INK))
    return pic


def step7():
    sc = C.Scene(P)
    ladder(sc, REST, 1.8, first=10)
    pic = C.Picture("step-7", "Step 7: the bottom of the ladder. At each end of the bottom handle the helper has one finger in front and one finger behind. The string of the hanging roll goes on down, untouched.",
                    size=T, page=5, kind="try", step=7, state=["bar", "handle"], new=[], no_new_parts_reason="only the helper's fingers are added", shows_answer=False, hides="all bars rest")
    b = (20, 1, 48, 44.6)
    fr = pic.scene(sc, HV, box=b, lw=0.4, region=fit(b, -72, 72, -206))
    fingers(pic, fr, 0, 1.0)
    pic.pointer(fr, 24, 40, "to the roll", (0, -4.6, -I["p"] * N - 40))
    X, Y = fr.w(spot(N, 0, I["half"] - 13))
    pic.add(C.leader(72, Y + 13, X + 1.5, Y + 3.0), C.boxed(72, Y + 13, "in front"), C.leader(74, Y - 12, X + 1.2, Y - 3.0), C.boxed(74, Y - 13, "behind"))
    return pic


def step8():
    pic = C.Picture("step-8", "Step 8: the child sends the same wave from the top. The helper's fingers hold the bottom handle. A card with a question mark hides which side bar 6 swings to when the wave comes back.",
                    size=T, page=5, kind="try", step=8, state=["bar", "handle"], new=[], no_new_parts_reason="no part is added", shows_answer=False, hides="a question mark stands for the wave that comes back")
    w = WAVE["held"][0]
    sc, it, fr = wave_ladder(pic, w, (19, 1.5, 36, 42))
    pic.add(top_hands(fr, w[0], 0.5))
    fingers(pic, fr, 0, 0.42)
    y0, y1 = fr.w((0, 0, -50))[1], fr.w((0, 0, -262))[1]
    pic.arrow(fr, (59, y0), (59, y1), "the way of the wave (beside the ladder)", w=1.4, hs=4)
    pic.add(C.arrow(66, y1, 66, y0, w=1.4, hs=4, dash="2 1.4"), C.badge(66, (y0 + y1) / 2 + 2, "?", r=4.2, size=6.4, colour=C.INK))
    ex, ey = 79, fr.w(dot_at(w[6]))[1] + 0
    pic.add(C.eye(79, 12, 1.1), C.text(79, 20, "watch", weight=700), C.text(79, 25, "bar 6", weight=800))
    pic.pointer(fr, 10, 24, "bar 6", six(w[6]))
    pic.add(ring(fr, w[6]))
    return pic


def bump(c, a, s=1.9):
    return [a * math.exp(-((i - c) / s) ** 2) for i in range(14)]


def guess(letter, what, deg):
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: {what} Left, the wave goes down. Right, what could happen next, with a question mark.",
                    size=(57, 30), page=5, kind="guess", state=["bar", "handle"], shows_answer=False, hides="three guesses, drawn alike; none is marked")
    reg = (-74, -I["p"] * N * math.cos(math.radians(HV[0])) - 24, 74, -62)
    for x, w, dn in ((5.2, bump(6, 42), True), (32.8, deg, False)):
        sc = C.Scene(P)
        ladder(sc, w, 3.4, first=3)
        fr = pic.scene(sc, HV, box=(x, 0.6, 16.6, 29), lw=0.25, region=reg)
        fingers(pic, fr, 0, 0.25)
    y0, y1 = 6, 20.5
    pic.add(C.arrow(27.5, y0, 27.5, y1, w=1.2, hs=3.4))
    if letter != "a":
        pic.add(C.arrow(53.6, 21.5, 53.6, 10.2, w=1.2, hs=3.4))
    pic.add(C.badge(53.0, 6.4, "?", r=2.8, size=4.6, colour=C.INK))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Three ladders. First: the wave goes down, the coloured dot of bar 6 swings towards you. Second, bottom free: the wave comes back and the dot swings towards you again. "
                    "Third, bottom held by fingers: the wave comes back and the dot swings away from you.",
                    size=(104, 47), page=6, kind="science", state=["bar", "handle"], shows_answer=True)
    for k, (w, a, b, up) in enumerate(((WAVE["free"][0], "the wave", "goes down", False), (WAVE["free"][1], "bottom free:", "same side", True), (WAVE["held"][1], "bottom held:", "other side", True))):
        x = 2 + 34 * k
        sc, it, fr = wave_ladder(pic, w, (x + 3.5, 12.5, 24, 32.4), d=3.4, lw=0.26)
        if k == 2:
            fingers(pic, fr, w[N], 0.24)
        pic.add(C.text(x + 16, 6, a, weight=700), C.text(x + 16, 11, b, weight=800))
        y0, y1 = fr.w((0, 0, -80))[1], fr.w((0, 0, -250))[1]
        pic.arrow(fr, (x + 30.6, y1 if up else y0), (x + 30.6, y0 if up else y1), "the way of the wave (beside the ladder)", w=1.3, hs=3.6)
        pic.add(ring(fr, w[6]))
        if k:
            pic.add(line([(x - 0.6, 2), (x - 0.6, 45)], 0.3, C.INK))
    return pic


def science():
    sc = C.Scene(P)
    deg = {0: 0, 5: 38, 6: 0}
    d = 1.8
    m = Mesh()
    hang(sc, 5, 38)
    hang(sc, 6, 0, colour6=False)
    for s in (-1, 1):
        a, b = spot(5, 38, s * I["sx"]), spot(6, 0, s * I["sx"])
        m.tube([a, b], d)
        m.tube([a, (a[0], a[1], a[2] + 9)], d)
        m.tube([b, (b[0], b[1], b[2] - 14)], d)
    string(sc, m)
    pic = C.Picture("science", "Two bars close up. The upper bar is turned. The two strings between the bars are twisted, and an arrow shows how they pull the lower bar round the same way.",
                    size=(66, 40), page=6, kind="science", state=["bar"], shows_answer=False, hides="only the link between two bars")
    fr = pic.scene(sc, (17, 0), box=(2, 3, 62, 35), lw=0.42, region=(-72, -170, 72, -90))
    z = -I["p"] * 6 + 1.2
    q = [fr.w((76 * math.cos(math.radians(a)) - 6, 76 * math.sin(math.radians(a)) - 16, z - 2)) for a in np.linspace(0, -46, 20)]
    pic.add(C.poly_arrow(q, w=1.3, hs=3.6))
    pic._aim(fr, q[-1], (76 * math.cos(math.radians(-46)) - 6, 76 * math.sin(math.radians(-46)) - 16, z - 2), "bar (its right end, towards you)")
    a, b = np.array(spot(5, 38, I["sx"])), np.array(spot(6, 0, I["sx"]))
    pic.pointer(fr, 48, 8, "twisted strings", tuple((a + b) / 2 + np.array([0, -0.9, 0])))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-slit": adult_slit, "adult-weigh": adult_weigh, "adult-people": adult_people, "adult-roll": adult_roll,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8,
        "guess-a": lambda: guess("a", "the wave stops at the held handle.", [0.0] * 14),
        "guess-b": lambda: guess("b", "the wave comes back, bar 6 on the same side as before.", bump(6, 32)),
        "guess-c": lambda: guess("c", "the wave comes back, bar 6 on the other side.", bump(6, -32)), "answer": answer, "science": science}

if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
