#!/usr/bin/env python3
"""The pictures of the card AC+5 "The Copycat Comb", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/AC+5/illustrations/make_figs.py [name ...]
World frame of the CAD: x along the bar, the child at -y, z up. String is a real tube round the real parts, drawn a little thicker
than it is (STR, per picture) so that it reads; its places are the CAD's own seats and notches. Before page 6 no picture shows
another tooth swinging: in step 8 the two other teeth are covered by "?" cards.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (14, -16)                          # the one viewpoint of every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("AC+5")
M = P.cad("experiments/AC+5/cad/ac_plus_5.py")


def swing_numbers():
    """angles (rad) of bar and teeth: held out at the start, and the swing sizes of the oracle"""
    m = M.model()
    p = {**{k: v["value"] for k, v in m.INPUTS.items()}, **{k: v["value"] for k, v in m.ASSUMPTIONS.items()}}
    r = m.nonlinear(p, T=0.2)
    first = lambda a: [float(v) for v in np.ravel(np.asarray(a)[0])]
    return dict(b=first(r["beta"])[0], a=first(r["alpha"]), t=first(r["theta"]))


I = P.num("nums", lambda: dict(zb=M.Z_BAR, zh=M.Z_HOOK, zs=M.Z_SEAT, up=M.H_UP, dn=M.H_DN, tx=M.TOOTH_X, hx=M.HOOK_X, wn=M.W_N / 2, bt=M.BAR_T,
                               tt=M.TOOTH_T, at=M.ARCH_T, ll=M.L_LONG, ls=M.L_SHORT, lx=M.LEG_X, bw=M.BAR_W, fw=M.FOOT_W, ft=M.FOOT_T, fl=M.FOOT_L))
START = P.num("start", swing_numbers)
STRING = C.CORAL
P.add("arch", lambda: M.place_arch(), C.SKY)
P.add("arch_flat", lambda: M.arch(), C.SKY, id="arch", label="arch")
P.add("foot", lambda: M.foot(), C.GREY)
P.add("bar", lambda: M.bar(), C.SUN)
P.add("tooth_long", lambda: M.up(M.tooth("long"), M.TOOTH_T), C.LEAF, label="long tooth")
P.add("tooth_short", lambda: M.up(M.tooth("short"), M.TOOTH_T), C.PLUM, label="short tooth")
P.add("long_flat", lambda: M.tooth("long"), C.LEAF, id="tooth_long")
P.add("short_flat", lambda: M.tooth("short"), C.PLUM, id="tooth_short")
P.add("loop", None, STRING, id=None)       # only for the badge "3 x loop"
P.add("tape", lambda: C.block(54, 14, 0.6), "#f4e3a6", id=None)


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

    def tube(self, pts, d, closed=False, n=16):
        q = [np.array(p, float) for p in pts]
        N = len(q)
        tan = []
        for i in range(N):
            a, b = (q[i - 1], q[(i + 1) % N]) if closed else (q[max(i - 1, 0)], q[min(i + 1, N - 1)])
            u = lambda v: v / np.linalg.norm(v)
            if closed or 0 < i < N - 1:
                tan.append(u(u(q[i] - a) + u(b - q[i])))
            else:
                tan.append(u(b - a))
        e = np.array([1.0, 0, 0]) if abs(tan[0][0]) < 0.8 else np.array([0, 1.0, 0])
        e = e - tan[0] * (e @ tan[0])
        k0 = len(self.v)
        for p, t in zip(q, tan):
            e = e - t * (e @ t)
            e = e / np.linalg.norm(e)
            f = np.cross(t, e)
            for j in range(n):
                a = 2 * math.pi * j / n
                self.v.append(p + d / 2 * (math.cos(a) * e + math.sin(a) * f))
        for i in range(N if closed else N - 1):
            r, s = k0 + i * n, k0 + (i + 1) % N * n
            for j in range(n):
                k = (j + 1) % n
                self.t += [(r + j, r + k, s + k), (r + j, s + k, s + j)]
        if not closed:
            for base, p, flip in ((k0, q[0], True), (k0 + (N - 1) * n, q[-1], False)):
                c = len(self.v)
                self.v.append(p)
                self.t += [(c, base + (j + 1) % n, base + j) if flip else (c, base + j, base + (j + 1) % n) for j in range(n)]
        return self

    def ball(self, c, r, n=16):
        k0, m = len(self.v), n // 2
        c = np.array(c, float)
        self.v.append(c + [0, 0, r])
        for i in range(1, m):
            a = math.pi * i / m
            for j in range(n):
                b = 2 * math.pi * j / n
                self.v.append(c + r * np.array([math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)]))
        end = len(self.v)
        self.v.append(c - [0, 0, r])
        at = lambda i, j: k0 + 1 + (i - 1) * n + j % n
        for j in range(n):
            self.t += [(k0, at(1, j), at(1, j + 1)), (end, at(m - 1, j + 1), at(m - 1, j))]
            for i in range(1, m - 1):
                self.t += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
        return self


def rounded(pts, r, closed=True, n=5):
    """a polyline with its corners rounded"""
    q = [np.array(p, float) for p in pts]
    out = []
    for i, p in enumerate(q):
        if not closed and i in (0, len(q) - 1):
            out.append(p)
            continue
        a, b = q[i - 1], q[(i + 1) % len(q)]
        la, lb = np.linalg.norm(a - p), np.linalg.norm(b - p)
        k = min(r, la * 0.45, lb * 0.45)
        s, e = p + (a - p) / la * k, p + (b - p) / lb * k
        out += [(1 - t) ** 2 * s + 2 * t * (1 - t) * p + t * t * e for t in np.linspace(0, 1, n + 1)]
    return out


_n = [0]


def string(sc, mesh, **k):
    _n[0] += 1
    nm = f"string{_n[0]}"
    P.add(nm, mesh, STRING, id=None, label="loop")
    return sc.put(nm, **k)


def loop(sc, yz, d, x=0.0, z0=0.0, lean=0.0, knot=True, tail=7.0, **k):
    """a loop round parts, in the plane x = 0: corners (y, z) from its top, z0 = the height it leans about; knot halfway down in front.
    Corners run: top left (front), top right, ..., so that the last corner joins the first on the front side."""
    m = Mesh()
    m.tube([(0, y, z) for y, z in rounded(yz, 2.6)], d, closed=True)
    kn = None
    if knot:
        zs = [z for _, z in yz]
        zk = (max(zs) + min(zs)) / 2 if knot is True else knot
        front = sorted([p for p in yz if p[0] < 0], key=lambda p: -p[1])
        for (y0, a), (y1, b) in zip(front, front[1:]):
            if b <= zk <= a:
                yk = y0 + (y1 - y0) * (a - zk) / ((a - b) or 1)
        kn = (0, yk - 0.2, zk)
        m.ball(kn, d * 0.95)
        for s in (-1, 1):
            m.tube([kn, (s * tail * 0.45, yk - 1.2, zk - tail * 0.15), (s * tail * 0.75, yk - 1.4, zk - tail * 0.75)], d * 0.75)
    m.v = [np.array(v) - [0, 0, z0] for v in m.v]
    it = string(sc, m, at=(x, 0, z0), tilt=[("y", -math.degrees(lean))], **k)
    it.knot = None if kn is None else it.pt((kn[0], kn[1], kn[2] - z0))
    return it


def hook_yz(d):
    r, w, a = d / 2, I["wn"], I["at"] / 2
    return [(-(a + r), I["zh"] + r), (a + r, I["zh"] + r), (w + r, I["zb"] + I["bt"]), (w + r, I["zb"] - r), (-(w + r), I["zb"] - r), (-(w + r), I["zb"] + I["bt"])]


def tooth_yz(d):
    r, w, t = d / 2, I["wn"], I["tt"] / 2
    zt, zs = I["zb"] + I["bt"] + r, I["zs"] + 1.1 - min(r, 1.1)
    return [(-(w + r), zt), (w + r, zt), (w + r, I["zb"]), (t + r, zs), (-(t + r), zs), (-(w + r), I["zb"])]


def free_yz(d):
    """a loop that only hangs on the bar"""
    r, w = d / 2, I["wn"]
    zt, b = I["zb"] + I["bt"] + r, 7
    arc = [((w + r) * math.cos(a), I["zb"] + I["bt"] - 21 - (w + r) * math.sin(a)) for a in np.linspace(0, math.pi, 9)]
    return [(-(w + r), zt), (w + r, zt)] + arc


def feet(sc, tape=True):
    """the two feet, taped to the table at both ends (the safe set-up)"""
    if tape:
        for k in (-1, 1):
            for y in (-1, 1):
                sc.put("tape", at=(k * I["lx"], y * 49, I["ft"]))
    return [sc.put("foot", at=(k * I["lx"], 0, 0)) for k in (-1, 1)]


def comb(d=3.0, teeth=("long", "short", "long"), b=0.0, a=(0, 0, 0), t=(0, 0, 0), stand=True, hung=True, ends=True, sc=None):
    """the comb posed with the CAD's numbers. b, a, t: lean of the end loops, the tooth loops and the teeth (rad, > 0: to the right)"""
    sc = sc or C.Scene(P)
    out = dict(loops=[], teeth=[], ends=[])
    if stand:
        out["arch"] = sc.put("arch")
        out["feet"] = feet(sc)
    X = I["up"] * math.sin(b)
    out["bar"] = sc.put("bar", at=(X, 0, I["zb"]))
    if ends:
        for s in (-1, 1):
            out["ends"].append(loop(sc, hook_yz(d) if hung else free_yz(d), d, x=s * I["hx"], z0=I["zh"], lean=b))
    zt = I["zb"] + I["bt"]
    for i, (k, x) in enumerate(zip(teeth, I["tx"])):
        al, th = a[i], t[i]
        out["loops"].append(loop(sc, tooth_yz(d) if k else free_yz(d), d, x=x + X, z0=zt, lean=al))
        if k:
            seat = (x + X + I["dn"] * math.sin(al), 0, zt - I["dn"] * math.cos(al))
            out["teeth"].append(sc.put("tooth_" + k, at=seat, tilt=[("y", -math.degrees(th))]))
        else:
            out["teeth"].append(None)
    return sc, out


def held(i, mm):
    """tooth i held out mm to the left by a finger: the CAD model's start shape, scaled"""
    k = -mm / 26.0
    a, t = [0, 0, 0], [0, 0, 0]
    a[i], t[i] = START["a"][0] * k, START["t"][0] * k
    return dict(b=START["b"] * k, a=a, t=t)


def touch():
    """mm to push the left long tooth until its solid touches the arch's leg"""
    lo, hi = 20.0, 34.0
    for _ in range(14):
        m = (lo + hi) / 2
        v = comb(3.0, stand=False, **held(0, m))[1]["teeth"][0].verts()
        lo, hi = (m, hi) if v[:, 0].min() > -(I["lx"] - 4.5) + 0.05 else (lo, m)
    return lo


def bob(it, side=0, up=23):
    """a point on the front of a tooth's wide end; side -1 left edge, 1 right edge"""
    L = I["ll"] if it.name == "tooth_long" else I["ls"]
    return it.pt((side * 10, -I["tt"] / 2, -L + (up if it.name == "tooth_long" else 10)))


ALL = ["arch", "foot", "bar", "tooth_long", "tooth_short"]
S = (88.5, 52)                              # a step picture, two to a row


# ---------------------------------------------------------------- page 1
def hero():
    sc, o = comb(3.0)
    pic = C.Picture("hero", "The finished comb hangs still. Two grey feet hold a blue arch. A yellow bar hangs from two hooks of the arch on two loops of string. "
                    "Three teeth hang from the bar: long, short, long. A child's finger is about to push the left long tooth.",
                    size=(182, 94), page=1, kind="cover", state=ALL, shows_answer=False, hides="everything hangs still")
    fr = pic.scene(sc, VIEW, room=(1, 0, 1, 0))
    x, y = fr.w(bob(o["teeth"][0], 1))
    pic.add(C.hand(x + 1.6, y, 1.35, -28, "point"))
    t = o["teeth"]
    for X, Y, n, at in ((25, 14, "arch", (-80, -2.5, 150)), (25, 36, "bar", (-64, -8, I["zb"] + 1.5)), (25, 60, "long tooth", t[0].pt((-6, -4, -70))),
                        (155, 14, "loop of string", o["ends"][1].pt((0, -5.6, -9))), (155, 44, "short tooth", t[1].pt((6, -4, -30))), (155, 60, "long tooth", t[2].pt((6, -4, -70))),
                        (25, 82, "foot", (-I["lx"] - 14, -30, 3))):
        pic.pointer(fr, X, Y, n, at)
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("arch_flat", at=(0, 0, 0))
    for n, x in (("long_flat", -50), ("long_flat", -22), ("short_flat", 34)):
        sc.put(n, at=(x, 122, 0))
    sc.put("bar", at=(0, -22, 0))
    for x in (112, 152):
        sc.put("foot", at=(x, 115, 0))
    for i in range(5):
        m = Mesh()
        m.tube([(5 * math.cos(t), 17.5 * math.sin(t), 1.5) for t in np.linspace(0, 2 * math.pi, 41)[:-1]], 2.6, closed=True)
        m.ball((-5, 0, 1.6), 2.4)
        for k in (-1, 1):
            m.tube([(-5, 0, 1.6), (-8.5, k * 3.5, 1.6)], 2.0)
        string(sc, m, at=(98 + 18 * i, 6, 0))
    pic = C.Picture("parts", "The parts laid out: one arch, two feet, one bar, two long teeth, one short tooth and five loops of string.", size=(98, 78), page=1,
                    kind="bom", state=ALL, new=[], shows_answer=False)
    fr = pic.scene(sc, (62, 0), room=(1, 1, 7, 1))
    w = fr.w
    for t, x, y, ats in (("arch", 0, 148, [(0, 166, 5)]), ("2 long teeth", -36, 2, [(-50, 34, 8), (-22, 34, 8)]), ("short tooth", 34, 50, [(34, 85, 8)]),
                         ("bar", 0, -52, [(0, -26, 3)]), ("2 feet", 132, 42, [(112, 65, 3), (152, 65, 3)]), ("5 loops of string", 129, -32, [(134, -11, 2)])):
        X, Y = w((x, 0, 0))[0], w((0, y, 0))[1]
        for at in ats[1:]:
            pic.add(C.leader(X, Y, *w(at)))
        pic.pointer(fr, X, Y, t, ats[0])
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_string():
    pic = C.Picture("adult-string", "The string check. Left, with a tick: a soft string sticks out sideways from two fingers and its end sinks down steeply. Right, with a cross: a stiff string stays out nearly straight.",
                    size=(82, 37), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only string")

    def strand(x, y, end):                      # 6 cm at 0.42, bending evenly from flat to `end` degrees down
        L, n, p = 60 * 0.42, 30, [(x, y)]
        for i in range(n):
            a = math.radians(end * min(1, (i + 0.5) / n * 1.5))
            p.append((p[-1][0] + L / n * math.cos(a), p[-1][1] + L / n * math.sin(a)))
        d = "M" + " ".join(f"{a:.2f},{b:.2f}" for a, b in p)
        o = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for c, w in ((C.INK, 1.9), (STRING, 1.2)))
        return o, p[-1]
    for x, end, t, ok in ((14, 84, "soft: good", True), (55, 12, "too stiff", False)):
        o, e = strand(x, 9, end)
        pic.add(f'<path d="M{x:.2f},9L{x + 17:.2f},26" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1.1"/>', C.text(x + 6.5, 24, "halfway", anchor="end"))
        pic.add(o, C.hand(x - 0.2, 9, 0.75, 180, "pinch", cuff=C.GROWN))
        pic.add((C.tick if ok else C.cross)(x - 4, 32, 4.6), C.text(x + 0.6, 33.4, t, anchor="start"))
    pic.add(f'<path d="M41,2V35" stroke="{C.INK}" stroke-width="0.4"/>', C.label(30, 6, "6 cm out"), C.label(70, 6, "6 cm out"))
    return pic


def adult_loop():
    sc = C.Scene(P)
    f = sc.put("foot")
    d, w, t = 2.0, I["fw"] / 2, I["ft"]
    m = Mesh()
    y = -50
    m.tube([(a, y, b) for a, b in rounded([np.array(p) for p in ((-w - 1, t + 1), (w + 1, t + 1), (w + 1, -1), (-w - 1, -1))], 2.0)], d, closed=True)
    m.ball((4, y, t + 1.6), 2.2)
    for s in (-1, 1):
        m.tube([(4, y, t + 1.8), (4 + s * 5, y - 2, t + 3.5), (4 + s * 10, y - 3, t + 2.4)], 1.6)
    string(sc, m)
    pic = C.Picture("adult-loop", "A piece of string goes once round the flat end of a foot, snug, with a double knot on top. An arrow shows how the loop slides off the end.",
                    size=(82, 43), page=2, kind="inset", state=["foot"], shows_answer=False, hides="nothing: only a foot")
    fr = pic.scene(sc, (38, -38), crop=((0, -48, 3), 48))
    pic.arrow(fr, (0, -60, 0), (0, -80, 0), "loop (off the end of the foot)", w=1.4, hs=4)
    pic.pointer(fr, 60, 8, "foot", (13, -22, 3))
    pic.pointer(fr, 18, 34, "double knot", (4, -51, t + 3.4))
    return pic


def adult_fit():
    sc = C.Scene(P)
    sc.put("arch", at=(0, 0, 26))
    feet(sc, tape=False)
    pic = C.Picture("adult-fit", "A leg of the arch goes straight down into the socket of a foot.", size=(82, 35), page=2, kind="inset", state=["arch", "foot"], shows_answer=False, hides="nothing: no teeth")
    fr = pic.scene(sc, (30, -24), crop=((-62, 0, 22), 62))
    pic.arrow(fr, (-I["lx"], 0, 27), (-I["lx"], 0, 12), "foot.socket", w=1.3, hs=3.6)
    pic.pointer(fr, 14, 9, "leg", (-I["lx"], -2.5, 50))
    pic.pointer(fr, 62, 14, "foot", (-I["lx"] + 12, 6, 3))
    return pic


def adult_table():
    sc = C.Scene(P)
    sc.put("arch")
    feet(sc)
    pic = C.Picture("adult-table", "The arch stands in its two feet. Four strips of tape hold both ends of both feet to the table.", size=(82, 66), page=3, kind="inset",
                    state=["arch", "foot"], shows_answer=False, hides="nothing: no teeth")
    fr = pic.scene(sc, (24, -20), room=(0, 0, 0, 0))
    x, y = fr.w((0, 0, 60))
    pic.add(C.leader(x, y, *fr.w((-I["lx"] + 22, -49, 3.6))), C.leader(x, y, *fr.w((I["lx"] - 24, -49, 3.6))), C.leader(x, y, *fr.w((-I["lx"] + 24, 49, 3.6))), C.leader(x, y, *fr.w((I["lx"] - 24, 49, 3.6))),
            C.boxed(x, y, "4 strips of tape"))
    return pic


def adult_face():
    sc, o = comb(4.0)
    pic = C.Picture("adult-face", "The comb seen from its side. A child's face stays 30 cm, a ruler-length, away from the teeth.", size=(82, 44), page=3, kind="inset",
                    state=ALL, shows_answer=False, hides="everything hangs still")
    fr = pic.scene(sc, (8, 52), box=(50, 5, 30, 34), lw=0.3)
    y = fr.w((-37, -4, 70))[1]
    x1 = fr.w((-47, -4, 60))[0]
    x0 = x1 - 300 * fr.s * 0.97                     # 30 cm at the picture's own scale
    r = 7.6
    pic.add(f'<circle cx="{x0 - r + 0.6:.2f}" cy="{y:.2f}" r="{r}" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>',
            f'<path d="M{x0 + 0.2:.2f},{y - 0.6:.2f}q1.9,1.1 -0.2,2.2" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>',
            f'<path d="M{x0 - 2 * r + 0.8:.2f},{y + 1.5:.2f}A{r},{r} 0 0 1 {x0 - 1.4:.2f},{y - 4.6:.2f}Q{x0 - 7:.2f},{y - 5:.2f} {x0 - 2 * r + 0.8:.2f},{y + 1.5:.2f}Z" fill="#5b4636" stroke="{C.INK}" stroke-width="0.45"/>',
            f'<circle cx="{x0 - 2.6:.2f}" cy="{y - 0.9:.2f}" r="0.75" fill="{C.INK}"/>', f'<path d="M{x0 - 3.4:.2f},{y + 3.6:.2f}q1.4,0.9 2.6,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>')
    pic.add(C.dim(x0 + 2.2, y, x1, y, "30 cm"))
    return pic


# ---------------------------------------------------------------- page 4: build
def step1():
    sc = C.Scene(P)
    sc.put("bar", at=(0, 0, I["zb"]))
    d = 2.0
    for x in I["tx"][:2]:
        loop(sc, free_yz(d), d, x=x, z0=I["zb"])
    mv = loop(sc, free_yz(d), d, x=84, z0=I["zb"])
    pic = C.Picture("step-1", "Step 1: a hand holds the bar. Two loops hang in its second and third pair of notches. The third loop slides on from the right end, to the fourth pair.",
                    size=S, page=4, kind="build", step=1, state=["bar"], new=[("bar", 1), ("loop", 3)], shows_answer=False, hides="nothing: no teeth yet")
    fr = pic.scene(sc, VIEW, region=None, room=(3, 2, 0, 7))
    n = (I["tx"][2], -8, I["zb"] + 3)
    a = fr.w((84, 0, I["zb"] + 14))
    b = fr.w((37, 0, I["zb"] + 14))
    pic.arrow(fr, a, b, "bar.notch 4 (the arrow runs above the bar)", w=1.4, hs=4)
    x, y = fr.w((-62, -4, I["zb"] + 2))
    pic.add(C.hand(x, y, 1.0, 196, "pinch"))
    return pic


def step2():
    d = 2.0
    sc, o = comb(d, teeth=(None,) * 3, stand=False, hung=False)
    pic = C.Picture("step-2", "Step 2: five loops hang on the bar, one in each pair of notches. The close-up shows how a loop sits in a pair of notches: over the bar and down on both sides.",
                    size=S, page=4, kind="build", step=2, state=["bar"], new=[("loop", 2)], no_new_parts_reason="two more loops of string; no printed part is added", shows_answer=False, hides="nothing: no teeth yet")
    fr = pic.scene(sc, VIEW, box=(3, 9, 82, 18))
    z = C.Scene(P)
    z.put("bar", at=(0, 0, I["zb"]))
    for x in (I["tx"][2], I["hx"]):
        loop(z, free_yz(1.8), 1.8, x=x, z0=I["zb"])
    pic.zoom(None, (I["hx"], -6, I["zb"] - 1), 17, (45, 37.4), 13, sc=z, view=(34, -30), ring=False)
    for k in (-1, 1):
        x, y = fr.w((k * I["hx"], 0, I["zb"] - 30))
        pic.arrow(fr, (x, y + 11), (x, y + 1.6), f"loop at the {'left' if k < 0 else 'right'} end", w=1.4, hs=4)
        pic.add(C.text(x, y + 16, "end"))
    return pic


def side_by_side(name, alt, step, teeth, new, state, zoomer, no_new=None, big=19.8):
    """the whole comb at the left, a big round close-up at the right"""
    sc, o = comb(3.6, teeth=teeth)
    k = dict(no_new_parts_reason=no_new) if no_new else {}
    pic = C.Picture(name, alt, size=S, page=4, kind="build", step=step, state=state, new=new, shows_answer=False, hides="everything hangs still", **k)
    fr = pic.scene(sc, VIEW, box=(1.8, 8.4, 43, 41.8), lw=0.32)
    zoomer(pic, fr, o, (66, 30.4 if new else 26), big)
    return pic


def step3():
    def zoomer(pic, fr, o, c, r):
        z = C.Scene(P)                              # the loop on its way: beside the hook's tip, its top level with the gap
        z.put("arch")
        z.put("bar", at=(10, 0, I["zb"] + 3))
        x = -I["hx"]
        loop(z, [(y, h + 3) for y, h in hook_yz(1.8)], 1.8, x=x + 10, z0=I["zb"])
        zf = pic.zoom(fr, (x + 5, 0, I["zh"] - 8.5), 17.5, c, r, sc=z, view=(6, -8), ring=True)
        zh = I["zh"]
        q = [zf.w((x + dx, -2.6, zh + dz)) for dx, dz in ((9, 4.0), (6, 4.2), (3, 4.2), (1.2, 3.8), (0.2, 2.6), (0, 0.6))]
        pic.add(C.poly_arrow([tuple(p) for p in rounded([(*p, 0) for p in q], 2, closed=False) for p in [p[:2]]], w=0.7, hs=2.4))
        pic._aim(zf, q[-1], (x, -2.6, zh), "arch.left hook, string seat")
        pic.pointer(zf, 51, 35, "hook", (x - 1, -2.5, zh - 2.4))
        pic.pointer(zf, 52, 46.5, "bar", (x + 4.6, -8, I["zb"] + 4.5))
    return side_by_side("step-3", "Step 3: the bar hangs from the two hooks of the arch on its two end loops. The close-up shows how an end loop slips over the tip of the left hook.", 3,
                        (None,) * 3, [("arch", 1), ("foot", 2)], ["arch", "foot", "bar"], zoomer)


def slot_zoom(kind, i):
    def zoomer(pic, fr, o, c, r):
        z = C.Scene(P)
        d = 1.8
        z.put("bar", at=(0, 0, I["zb"]))
        x = I["tx"][i]
        loop(z, tooth_yz(d), d, x=x, z0=I["zb"])
        t = z.put("tooth_" + kind, at=(x - 11.5, 0, I["zs"] + 5.2))
        zf = pic.zoom(fr, (x - 3, 0, I["zs"] + 7), 21, c, r, sc=z, view=(10, -16))
        a = zf.w((x + 11, -4.5, I["zs"] - 5))
        q = (x - 11.5, -4, I["zs"] + 5.2)
        s, e = zf.w((q[0] - 8, -4, q[2] - 7)), zf.w((q[0] + 6, -4, q[2] - 9.5))
        pic.pointer(zf, 80, 44, "slot", t.pt((4.2, -4, -2.1)))
        pic.arrow(zf, (s[0], s[1] + 3), (e[0] + 1, e[1] + 3), "tooth (to the right, slot onto the string)", w=1.4, hs=4)
    return zoomer


def step4():
    return side_by_side("step-4", "Step 4: the two long teeth hang in the second and fourth loop. The close-up shows a tooth on its way: the string at the bottom of the loop goes into the slot of the tooth.", 4,
                        ("long", None, "long"), [("tooth_long", 2)], ["arch", "foot", "bar", "tooth_long"], slot_zoom("long", 0))


def step5():
    def zoomer(pic, fr, o, c, r):
        z = C.Scene(P)
        comb(1.8, sc=z)
        zf = pic.zoom(fr, (0, 0, I["zs"] - 4), 30, c, r, sc=z, view=VIEW)
        a, b = zf.w((17, -4, I["zs"] + 6)), zf.w((17, -4, I["zs"] - 16))
        pic.arrow(zf, a, b, "tooth_short (it sinks until the string is at the top of its slot)", w=1.4, hs=4)
        pic.add(C.tick(82, 9, 7))
    return side_by_side("step-5", "Step 5: the short tooth hangs in the middle loop, between the two long teeth. The close-up shows it with its string at the top of the slot.", 5,
                        ("long", "short", "long"), [("tooth_short", 1)], ALL, zoomer)


def step6():
    def zoomer(pic, fr, o, c, r):
        z = C.Scene(P)
        _, q = comb(1.8, sc=z)
        zf = pic.zoom(fr, (-I["hx"] + 12, 0, I["zb"] + 4), 32, c, r, sc=z, view=VIEW)
        X, Y = 78, 22
        for it in (q["ends"][0], q["loops"][0]):
            x, y = zf.w(it.knot)
            q0 = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.8" fill="none"'
            pic.arrow(zf, (X, Y), it.knot, "knot, halfway down its loop", short=2.95, w=0.9, hs=2.8)
            pic.add(f'{q0} stroke="#ffffff" stroke-width="1.8"/>{q0} stroke="{C.INK}" stroke-width="0.8"/>')
        pic.add(C.boxed(X, Y, "knots"), C.tick(82, 6, 7))
    return side_by_side("step-6", "Step 6: the whole comb hangs still and touches nothing. The close-up rings two knots: each hangs halfway down its loop.", 6,
                        ("long", "short", "long"), [], ALL, zoomer, no_new="everything hangs still; no part is added", big=22.5)


# ---------------------------------------------------------------- page 5: guess and try
def guess(letter, marks, what):
    sc, o = comb(4.0)
    pic = C.Picture("guess-" + letter, f"Guess {letter.upper()}: {what} is ringed, with a question mark. A finger pushes the left long tooth. Everything still hangs straight.",
                    size=(57, 46), page=5, kind="guess", state=ALL, shows_answer=False, hides="three guesses, drawn alike; everything hangs still")
    fr = pic.scene(sc, (0, 0), room=(0, 0, 0, 0), lw=0.32)
    s = fr.s
    x, y = fr.w(bob(o["teeth"][0], 1, 12))
    pic.add(C.hand(x + 0.9, y, 0.62, -24, "point"))
    for i in marks:
        t = o["teeth"][i]
        lo, hi = t.bounds()
        a, b = fr.w((lo[0], 0, hi[2])), fr.w((hi[0], 0, lo[2]))
        q = f'<rect x="{a[0] - 1.5:.2f}" y="{a[1] - 1.5:.2f}" width="{b[0] - a[0] + 3:.2f}" height="{b[1] - a[1] + 3:.2f}" rx="2.4" fill="none"'
        pic.add(f'{q} stroke="#ffffff" stroke-width="2"/>{q} stroke="{C.INK}" stroke-width="0.9" stroke-dasharray="2.4 1.4"/>')
        pic.add(C.badge((a[0] + b[0]) / 2, b[1] + 0.6, "?", r=2.8, size=4.6, colour=C.INK))
    return pic


def step7():
    sc, o = comb(3.0, **held(0, touch()))
    rest = I["tx"][0]
    sc.put("tooth_long", at=(rest, 0, I["zs"]), ghost=True)
    pic = C.Picture("step-7", "Step 7: a child's finger pushes the left long tooth out to the left until it touches the arch. A pale dashed tooth shows where it hung. The other two teeth hang still.",
                    size=(57, 47), page=5, kind="try", step=7, state=ALL, shows_answer=False, hides="the moment before the tooth is let go: the others hang still")
    fr = pic.scene(sc, VIEW, room=(0, 0, 0, 0))
    t = o["teeth"][0]
    x, y = fr.w(bob(t, 1, 14))
    pic.add(C.hand(x + 1.1, y, 0.72, -24, "point"))
    b = fr.w(bob(t, 1, 52))
    pic.arrow(fr, (b[0] + 9, b[1]), (b[0] + 0.8, b[1]), "tooth_long (out to the arch)", w=1.4, hs=4)
    pic.add(C.arrow(x + 12, y + 0.2, x + 18, y + 4.2, w=0.9, hs=2.8))
    return pic


def card(x, y, w, h):
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.6" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>'
            + C.text(x, y + 2.6, "?", 7, weight=800))


def step8():
    sc, o = comb(3.0)
    pic = C.Picture("step-8", "Step 8: the left long tooth swings, no hand touches anything. An eye watches the two other teeth. A card with a question mark covers each of them.",
                    size=(57, 47), page=5, kind="try", step=8, state=ALL, shows_answer=False, hides="a question-mark card covers each of the two other teeth; only their loops can be seen",
                    omitted=["tooth_short"])
    fr = pic.scene(sc, VIEW, room=(0, 9, 0, 0))
    t = o["teeth"][0]
    p0, p1 = fr.w((I["tx"][0] - 20, -4, I["zs"] - 92)), fr.w((I["tx"][0] + 20, -4, I["zs"] - 92))
    x, y = fr.w(t.pt((0, -4, -95)))
    pic.add(span(p0[0], p1[0], y + 1.6, 2.2))
    top, bot = fr.w((0, -4, I["zs"] + 9.5))[1], fr.w((I["tx"][1], -4, 8))[1]
    e = (50.4, fr.w((108, 0, 92))[1])
    pic.add(f'<path d="M{e[0]:.2f},{e[1]:.2f}H{fr.w((I["tx"][2], -4, 0))[0] + 6:.2f}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.8 1.2"/>')
    for i in (1, 2):
        pic.add(card(fr.w((I["tx"][i], -4, 0))[0], (top + bot) / 2, 6.0, bot - top))
    pic.add(C.eye(e[0], e[1], 1.05))
    return pic


def double_arc(x0, x1, y, sag, w=1.3, hs=3.0, col=C.INK):
    """a swing arc under a tip, a head at each end"""
    pts = [(x0 + (x1 - x0) * i / 40, y - sag * (2 * i / 40 - 1) ** 2) for i in range(41)]
    m = pts[len(pts) // 2:]
    return C.poly_arrow(pts[:len(pts) // 2 + 1][::-1], w, hs, col) + C.poly_arrow(m, w, hs, col)


def span(x0, x1, y, h):
    """a swing's true width under a tip: a line with a head at each end, exactly from x0 to x1"""
    k = h * 0.62
    return (f'<path d="M{x0 + h * 0.8:.2f},{y:.2f}H{x1 - h * 0.8:.2f}" stroke="{C.INK}" stroke-width="{0.9 if h > 1.5 else 0.7}"/>'
            + "".join(f'<path d="M{a:.2f},{y:.2f}L{a + d * h:.2f},{y - k:.2f}V{y + k:.2f}Z" fill="{C.INK}"/>' for a, d in ((x0, 1), (x1, -1))))


def step9():
    k = 12 / 26.0
    # the short tooth held out 12 mm at its tip by a finger: loop and tooth lean alike
    th = -math.asin(12 / (I["dn"] + I["ls"]))
    sc, o = comb(3.0, a=(0, th, 0), t=(0, th, 0))
    sc.put("tooth_short", at=(0, 0, I["zs"]), ghost=True)
    pic = C.Picture("step-9", "Step 9: all teeth hang still. A child's finger pushes the short tooth a finger-width to the left. The two long teeth hang still.",
                    size=(57, 47), page=5, kind="try", step=9, state=ALL, shows_answer=False, hides="the moment before the tooth is let go: the others hang still")
    fr = pic.scene(sc, VIEW)
    t = o["teeth"][1]
    x, y = fr.w(bob(t, 1))
    pic.add(C.hand(x + 1.1, y, 0.68, -68, "point"))
    a = fr.w(t.pt((3, -4, -20)))
    pic.arrow(fr, (a[0] + 8, a[1]), (a[0] + 0.5, a[1]), "tooth_short (a finger-width)", w=1.3, hs=3.6)
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sc, o = comb(3.0)
    twin, short, first = 13.2, 4.7, 8.4
    for i, (kind, mm) in enumerate((("long", first), ("short", short), ("long", twin))):
        L = I["dn"] + (I["ll"] if kind == "long" else I["ls"])
        for s in (-1, 1):
            th = s * math.asin(mm / L)
            zt = I["zb"] + I["bt"]
            sc.put("tooth_" + kind, at=(I["tx"][i] + I["dn"] * math.sin(th), 0, zt - I["dn"] * math.cos(th)), tilt=[("y", -math.degrees(th))], ghost=True, layer=-1)
    pic = C.Picture("answer", "The comb a few seconds after the push. Arrows show how far each tooth swings to each side: the pushed long tooth some way, the short tooth only a little, the other long tooth furthest.",
                    size=(84, 57), page=6, kind="science", state=ALL, shows_answer=True)
    fr = pic.scene(sc, (0, 0), region=(-98, -17, 98, 136.5), box=(1, 1, 82, 55))
    for i, (L, mm, s) in enumerate(((I["ll"], first, "you pushed"), (I["ls"], short, "a little"), (I["ll"], twin, "copycat!"))):
        x0, y = fr.w((I["tx"][i] - mm, 0, I["zs"] - L))
        x1 = fr.w((I["tx"][i] + mm, 0, 0))[0]
        y += 1.9
        pic.add(span(x0, x1, y, 1.0 if i == 1 else 1.9))
        pic.add(C.boxed((x0 + x1) / 2, y + (5.2 if i == 1 else 4.6), s))
    return pic


def science():
    """a playground swing: small pushes at the right moment, and the swing grows"""
    W, H = 66, 40
    pic = C.Picture("science", "A child on a playground swing. A hand gives a small push each time the swing comes back. Dashed arcs 1, 2 and 3 show the swing growing.", size=(W, H), page=6,
                    kind="science", state=[], shows_answer=True)
    px, py, L = 33, 3.2, 22.5
    at = lambda a, l=L: (px + l * math.sin(math.radians(a)), py + l * math.cos(math.radians(a)))
    bar = lambda a, b, w, c: "".join(f'<path d="M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}" stroke="{k}" stroke-width="{q}" stroke-linecap="round"/>' for k, q in ((C.INK, w + 0.8), (c, w)))
    pic.add(f'<path d="M0.8,38.6H65.2" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(bar((px, py), (18, 38.6), 1.8, C.SKY), bar((px, py), (48, 38.6), 1.8, C.SKY))
    a = -42
    s = at(a)
    ux, uy = math.sin(math.radians(a)), math.cos(math.radians(a))          # along the rope, down
    vx, vy = uy, -ux                                                       # along the seat, to the front (right)
    q = lambda f, u: (s[0] + vx * f - ux * u, s[1] + vy * f - uy * u)      # f: forward, u: up the rope
    for i, (g, l) in enumerate(((14, 25.5), (23, 29), (32, 32.5))):
        pts = [at(t, l) for t in np.linspace(-g, g, 30)]
        pic.add(f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="none" stroke="{C.INK}" stroke-width="0.7" stroke-dasharray="1.8 1.2"/>')
        pic.add(C.badge(*at(g + 4.5, l), str(i + 1), r=2.6, size=4.2))
    pic.add(bar((px, py), s, 0.6, STRING))
    pic.add(bar(q(0.4, 1.2), q(5.2, 1.4), 2.8, C.SKY), bar(q(5.2, 1.4), q(6.6, -4.2), 2.2, C.SKY), bar(q(0, 1.4), q(0.4, 7.4), 4.2, C.LEAF), bar(q(-3.2, 0), q(4, 0), 1.0, C.SUN))
    h = q(0.8, 13)
    pic.add(bar(q(0.4, 7), q(0.2 + 0.0, 10.5), 1.4, C.SKIN_CHILD), f'<circle cx="{h[0]:.2f}" cy="{h[1]:.2f}" r="3.2" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>',
            f'<path d="M{h[0] - 3.2:.2f},{h[1] + 0.6:.2f}A3.2,3.2 0 0 1 {h[0] + 2.4:.2f},{h[1] - 2.1:.2f}Q{h[0] - 1:.2f},{h[1] - 2:.2f} {h[0] - 3.2:.2f},{h[1] + 0.6:.2f}Z" fill="#5b4636" stroke="{C.INK}" stroke-width="0.4"/>')
    b = q(-2.6, 5)
    pic.add(C.hand(b[0] - 0.4, b[1], 0.6, 180, "flat", cuff=C.GROWN))
    pic.add(C.text(8.5, 9, "push!", 4.4))
    return pic


def hold():
    sc, o = comb(3.0)
    pic = C.Picture("hold", "A grown-up's two hands hold the bar still, one at each end. The three teeth hang still.", size=(56, 42), page=6, kind="try", state=ALL,
                    omitted=["foot"], shows_answer=False, hides="everything hangs still")
    fr = pic.scene(sc, VIEW, region=None, crop=((0, 0, 112), 92))
    for s, ang in ((-1, 200), (1, -20)):
        x, y = fr.w((s * 63, -8, I["zb"] + 1))
        pic.add(C.hand(x, y, 0.85, ang, "pinch", cuff=C.GROWN))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-string": adult_string, "adult-loop": adult_loop, "adult-fit": adult_fit, "adult-table": adult_table, "adult-face": adult_face,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6,
        "guess-a": lambda: guess("a", (1,), "the short tooth"), "guess-b": lambda: guess("b", (2,), "the other long tooth"), "guess-c": lambda: guess("c", (1, 2), "each of the two other teeth"),
        "step-7": step7, "step-8": step8, "step-9": step9, "answer": answer, "science": science, "hold": hold}
if __name__ == "__main__":
    pics = []
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
            pics.append(r)
    man.write()
    if "--sheet" in sys.argv or os.environ.get("SHEET"):
        W, H, body = C.sheet(pics, cols=int(os.environ.get("SHEET", 3)))
        p = os.path.join(C.ROOT, "scratch", "AC+5", "sheet.svg")
        open(p, "w", encoding="utf-8").write(C.svg(W, H, body))
        import render
        render.svg_to_png(p, p[:-4] + ".png", 2000)
