#!/usr/bin/env python3
"""The pictures of the card MC+5 "The Floating Tower", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MC+5/illustrations/make_figs.py [name ...]
World frame of the CAD: the base as printed on the table, its arm at the back (+y), the child at -y; the top is the same frame, placed by
the numbers of top_place(). String is a real tube through the real slits, drawn thicker than it is (STR) so that it reads. The loose ends are
drawn too: a 30 cm piece is much longer than the tower is high. Before page 6 no picture shows the top after the hands let go of it.
"""
import math
import os
import sys

import numpy as np
import shapely

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (24, -20)                          # the one viewpoint of every step
ONLY = {a for a in sys.argv[1:] if not a.startswith("-")}
man = C.Manifest(HERE)
P = C.Parts("MC+5")
M = P.cad("experiments/MC+5/cad/mc_plus_5.py")
N = P.num("nums", lambda: dict(H=M.M.H, A=M.A, V=M.V_AXIS, R=M.R_LEG, mouth=M.MOUTH, hol=M.MARK_Z, ridge=M.HOLLOW_H, knot=M.knot_low(2.3) + 2.3, pad=M.T_PAD, leg=M.T_LEG, wleg=M.W_LEG, mark=M.M.MARK,
                               deep=M.DOT_DEEP, ang=dict(M.ANG), piece=M.STRING_PIECE, fall=M.table_angle({"frame": M.frame()}), rcol=M.R_COL, dot=M.DOT_R))
H, A, V, R, HOL, PAD, FALL = N["H"], N["A"], N["V"], N["R"], N["hol"], N["pad"], N["fall"]
OUT, MID, TAPE = "#ee5a40", "#ffffff", "#f4e3a6"
KNOT = 35.0                               # string used up by the double knot and its short end
TAIL = N["piece"] - KNOT - N["mark"]      # loose end of an outside string past its pen mark
STR = 3.0

_draw = C.Frame.draw


def draw_all(self, lw=0.38, crop=False):
    """cadfig's drawing over a plain fill of every visible facet: its union of the facets of one colour can drop a face (known fault)"""
    items, o = self.P.scene.items, []
    for f in self._see():
        i = items[f["item"]]
        if not (i.see or i.ghost or i.water) and f["v"].area * self.s ** 2 > 0.05:
            o.append(f'<path d="{self.d(f["v"])}" fill="{f["col"]}" fill-rule="evenodd"/>')
    bx, by, bw, bh = self.box
    return C._clipped("".join(o), f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}"/>') + _draw(self, lw=lw, crop=crop)


C.Frame.draw = draw_all


def whole(name):
    """Known fault of cadfig: the union of coplanar triangles can lose a face. Compare every plane of the mesh with its drawn faces,
    put a lost face back, and stop if any area is still missing."""
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    nor = cr / np.maximum(2 * ar, 1e-12)[:, None]
    todo, extra = set(np.flatnonzero(ar > 1e-6)), []
    while todo:
        i = max(todo, key=lambda j: ar[j])
        n0, o = nor[i], tri[i][0]
        same = [j for j in todo if nor[j] @ n0 > 0.999999 and abs((tri[j] - o) @ n0).max() < 0.002]
        todo -= set(same)
        near = [f for f in faces if f[4] @ n0 > 0.999999 and abs((f[1] - o) @ n0) < 0.002]
        if ar[same].sum() - sum(f[0].area for f in near) < 0.5:
            continue
        u = (tri[i][1] - o) / np.linalg.norm(tri[i][1] - o)
        w = np.cross(n0, u)
        g = shapely.union_all(shapely.polygons(np.stack([(tri[same] - o) @ u, (tri[same] - o) @ w], axis=-1)))
        drawn = []
        for f in near:
            flat = lambda c: np.stack([(f[1] + np.array(c) @ np.array([f[2], f[3]]) - o) @ u, (f[1] + np.array(c) @ np.array([f[2], f[3]]) - o) @ w], axis=-1)
            drawn += [shapely.Polygon(flat(q.exterior.coords), [flat(h.coords) for h in q.interiors]) for q in getattr(f[0], "geoms", [f[0]])]
        if drawn:
            g = shapely.difference(g, shapely.union_all(drawn))
        for q in getattr(g, "geoms", [g]):
            if q.area > 0.5:
                extra.append((q, o, u, w, n0, max(f[5] for f in faces) + 1 + len(extra), "face"))
    P._mesh[name] = (V, F, faces + extra)
    gap = ar.sum() - sum(f[0].area for f in P._mesh[name][2])
    if extra:
        print(f"{name}: {len(extra)} lost face(s) put back")
    if abs(gap) > 1.0:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


P.add("base", lambda: M.frame(), C.SKY, id="frame", label="frame")
P.add("top", lambda: M.frame(), C.SUN, id="frame", label="frame", marks=[("-z", N["deep"])])
P.add("base_d", lambda: M.frame(), C.SKY, id="frame", label="frame", marks=[("-z", N["deep"])])
P.add("s_out", None, OUT, id=None, label="outside string")
P.add("s_mid", None, MID, id=None, label="middle string")
P.add("s_tape", None, TAPE, id=None, label="tape")
P.add("table", lambda: C.block(900, 900, 4), "#f1e6d2", id=None)
for _n in ("base", "top", "base_d"):
    whole(_n)


# ---------------------------------------------------------------- string: tubes as meshes
class Mesh:
    """triangles in the form cadfig expects from a solid"""

    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        class W:
            __slots__ = ("X", "Y", "Z")

            def __init__(s, p):
                s.X, s.Y, s.Z = map(float, p)
        return [W(p) for p in self.v], self.t

    def tube(self, pts, d, n=20):
        q = [np.array(pts[0], float)]
        for p in pts[1:]:
            if np.linalg.norm(np.array(p, float) - q[-1]) > 0.05:
                q.append(np.array(p, float))
        u = lambda v: v / np.linalg.norm(v)
        tan = [u(q[min(i + 1, len(q) - 1)] - q[max(i - 1, 0)]) for i in range(len(q))]
        e = np.array([1.0, 0, 0]) if abs(tan[0][0]) < 0.8 else np.array([0, 1.0, 0])
        k0 = len(self.v)
        for p, t in zip(q, tan):
            e = u(e - t * (e @ t))
            f = np.cross(t, e)
            self.v += [p + d / 2 * (math.cos(2 * math.pi * j / n) * e + math.sin(2 * math.pi * j / n) * f) for j in range(n)]
        for i in range(len(q) - 1):
            r, s = k0 + i * n, k0 + (i + 1) * n
            for j in range(n):
                k = (j + 1) % n
                self.t += [(r + j, r + k, s + k), (r + j, s + k, s + j)]
        for b, p, flip in ((k0, q[0], True), (k0 + (len(q) - 1) * n, q[-1], False)):
            c = len(self.v)
            self.v.append(p)
            self.t += [(c, b + (j + 1) % n, b + j) if flip else (c, b + j, b + (j + 1) % n) for j in range(n)]
        return self

    def ball(self, c, r, n=16):
        k0, m, c = len(self.v), n // 2, np.array(c, float)
        self.v.append(c + [0, 0, r])
        for i in range(1, m):
            a = math.pi * i / m
            self.v += [c + r * np.array([math.sin(a) * math.cos(2 * math.pi * j / n), math.sin(a) * math.sin(2 * math.pi * j / n), math.cos(a)]) for j in range(n)]
        end = len(self.v)
        self.v.append(c - [0, 0, r])
        at = lambda i, j: k0 + 1 + (i - 1) * n + j % n
        for j in range(n):
            self.t += [(k0, at(1, j), at(1, j + 1)), (end, at(m - 1, j + 1), at(m - 1, j))]
            for i in range(1, m - 1):
                self.t += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
        return self


def smooth(pts, n=10):
    """a smooth curve through the points (Catmull-Rom)"""
    q = [np.array(p, float) for p in pts]
    q = [2 * q[0] - q[1]] + q + [2 * q[-1] - q[-2]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [q[-2]]


def length(pts):
    return sum(np.linalg.norm(np.array(b, float) - np.array(a, float)) for a, b in zip(pts, pts[1:]))


def cut_to(pts, L):
    """the first L mm of a curve"""
    out = [np.array(pts[0], float)]
    for p in pts[1:]:
        p = np.array(p, float)
        s = np.linalg.norm(p - out[-1])
        if s >= L:
            return out + [out[-1] + (p - out[-1]) * L / s]
        L -= s
        out.append(p)
    return out


def at_len(pts, L):
    return tuple(cut_to(pts, L)[-1])


def curl(p, deg, L, bend, d=STR, step=3.0):
    """a string lying on the table from p, heading deg, turning by `bend` degrees per mm"""
    z, out, a = d / 2, [], deg
    x, y = p[0], p[1]
    for i in range(int(L / step)):
        a += (bend(i * step) if callable(bend) else bend) * step
        x, y = x + step * math.cos(math.radians(a)), y + step * math.sin(math.radians(a))
        out.append((x, y, z))
    return out


_n = [0]


def string(sc, pts, colour, d=STR, knot=None, marks=(), kr=2.3, end=None, **k):
    """one piece of string; knot: a point with a double knot (end: which way its short end sticks out); marks: distances along pts of a pen mark"""
    _n[0] += 1
    m = Mesh().tube(pts, d)
    if knot is not None:
        m.ball(knot, kr)
        if end is not None:
            m.tube([knot, np.array(knot, float) + np.array(end, float)], d * 0.85)
    nm = f"string{_n[0]}"
    P.add(nm, m, colour, id=None, label="string")
    it = sc.put(nm, **k)
    for s in marks:                       # the pen mark: a dark sleeve, 4 mm long
        _n[0] += 1
        P.add(f"string{_n[0]}", Mesh().tube([at_len(pts, s - 2), at_len(pts, s + 2)], d + 0.5), C.INK, id=None, label="pen mark")
        sc.put(f"string{_n[0]}", **k)
    return it


# ---------------------------------------------------------------- the frames in the world
def polar(r, deg, z=0.0):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)), z)


ANG = N["ang"]
OVER = {"dot": "dot", "arm": "plain", "plain": "arm"}      # the top's leg stands over this leg of the base (way 0)


def put_top(sc, fall=0.0, lift=0.0, **k):
    zp = H - (A - V)
    a = math.radians(fall)
    h = H - zp
    return sc.put("top", at=(h * math.sin(a), 0, zp + h * math.cos(a) + lift), rz=-ANG["dot"], tilt=[("x", 180), ("z", ANG["dot"])] + ([("y", fall)] if fall else []), **k)


def tape(sc, legs=("dot", "plain"), r=31, w=15.0, side=14.0):
    """5 cm strips over two legs of the base, stuck to the table on both sides"""
    y0, y1, t, z = N["wleg"] / 2, N["wleg"] / 2 + side, 0.5, N["leg"]
    prof = [(-y1, 0), (-y0 - 1.5, 0), (-y0, z), (y0, z), (y0 + 1.5, 0), (y1, 0), (y1, t), (y0 + 1.5 + t, t), (y0 + t, z + t), (-y0 - t, z + t), (-y0 - 1.5 - t, t), (-y1, t)]

    def solid():
        from build123d import Plane, Polygon, extrude
        return extrude(Plane.YZ * Polygon(*prof, align=None), w)
    P.add("tape", solid, TAPE, id=None, label="tape")
    return [sc.put("tape", at=polar(r - w / 2 + (0 if n != "arm" else 14), ANG[n]), rz=ANG[n]) for n in legs]


def out_dir(n):
    return np.array(polar(1, ANG[n]))


def knot_out(n):
    return polar(R, ANG[n], N["knot"])      # a drawn knot (2.3 mm) pulled up against the roof of the hollow


def lying(sc, n, bend=0.75, d=STR, heading=None, marks=True, L=None):
    """an outside string slid into a leg of the base, its free end lying on the table"""
    p, u = polar(R, ANG[n]), out_dir(n)
    pts = smooth([(p[0], p[1], 3), (p[0], p[1], PAD + 3), tuple(np.array(p) + u * 5 + [0, 0, PAD + 9]), tuple(np.array(p) + u * 14 + [0, 0, PAD + 5]), tuple(np.array(p) + u * 21 + [0, 0, d / 2])], 8)
    pts += curl(pts[-1], (heading if heading is not None else ANG[n]), 300, bend, d)
    pts = cut_to(pts, L or (N["mark"] + TAIL))
    return string(sc, pts, OUT, d, knot=knot_out(n), end=polar(7, ANG[n] + 8), marks=[N["mark"]] if marks else [])


def tail(start, u, L, d=STR, reach=16, side=1, up=2.5):
    """a loose end: out of the hollow, down to the table, and a curl on it"""
    s, u = np.array(start, float), np.array(u, float)
    u = u / np.linalg.norm(u[:2])
    zt = s[2]
    pts = [s, s + u * 6 + [0, 0, up], s + u * (reach * 0.8) + [0, 0, up - 3]]
    if zt > 25:
        pts += [s + u * reach + [0, 0, -zt * 0.25], s + u * (reach + 1.5) + [0, 0, -zt * 0.6], s + u * (reach + 3) + [0, 0, -zt + 10]]
    pts = smooth(pts, 8)
    e = pts[-1]
    a = math.degrees(math.atan2(u[1], u[0]))
    pts += smooth([e, (e[0] + u[0] * 2.5, e[1] + u[1] * 2.5, 3.5), (e[0] + u[0] * 7, e[1] + u[1] * 7, d / 2)], 6)[1:]
    pts += curl(pts[-1], a, 200, side * 2.6, d)
    return cut_to(pts, L)


def tight(sc, n, d=STR, ends=True, side=1, mark=True, lift=0.0):
    """an outside string (named after the TOP's leg) from the knot under the base to the slit of the top, with its loose end"""
    b = OVER[n]
    p, u = polar(R, ANG[b]), out_dir(b)
    zt = H - HOL + lift
    pts = [(p[0], p[1], 3), (p[0], p[1], zt)]
    if ends:
        pts = pts[:1] + tail((p[0], p[1], zt), u, TAIL, d, side=side)
    string(sc, pts, OUT, d, knot=knot_out(b), end=polar(7, ANG[b] + 8))
    if mark:                               # in the hollow of the top, where the string comes out of the slit
        _n[0] += 1
        P.add(f"string{_n[0]}", Mesh().tube([(p[0], p[1], zt - 3.4), (p[0], p[1], zt + 0.6)], d + 0.5), C.INK, id=None)
        sc.put(f"string{_n[0]}")
    return pts


def mid_tight(sc, d=STR, ends=True, colour=MID):
    """the middle string: knot under the top's arm tip, up through both slits, its loose end over the base's arm"""
    pts = [(0, 0, H - A - 2), (0, 0, A)]
    if ends:
        pts = [pts[0]] + smooth([(0, 0, A), (0, 3, A + 3), (0, 9, A - 0.5), (0, 22, A - 14.5), (0, 36, A - 28.5), (0, 42, A - 38), (0, 43.5, 40), (0, 45, 12), (0, 50, STR / 2)], 8) + curl((0, 50), 90, 200, 2.2, d)
        pts = cut_to(pts, N["piece"] - KNOT)
    return string(sc, pts, colour, d, knot=(0, 0, H - A - 2.4), end=(5, -4, -3))


def mid_loose(sc, d=STR, lift=0.0, reach=34, side=1):
    """the middle string in the top's arm tip only: knot below the tip, the free end hangs down in front and lies on the table"""
    z = H - A + V + lift
    pts = [(0, 0, H - A - 2 + lift)] + smooth([(0, 0, z), (0, -3, z + 5), (-6, -9, z + 5), (-12, -15, z - 6), (-15, -19, z * 0.45), (-18, -24, 6), (-20, -32, d / 2)], 8) + curl((-20, -32), 250, 250, side * 1.1, d)
    return string(sc, cut_to(pts, N["piece"] - KNOT), MID, d, knot=(0, 0, H - A - 2.4 + lift), end=(5, -4, -3))


def tower(dot=True, d=STR, ends=True, mid=True, taped=True, outs=("dot", "arm", "plain"), sc=None):
    sc = sc or C.Scene(P)
    b = sc.put("base")
    t = put_top(sc)
    for n, s in zip(("dot", "arm", "plain"), (-1, 1, 0.3)):
        if n in outs and (n != "dot" or dot):
            tight(sc, n, d, ends, side=s)
    if mid:
        mid_tight(sc, d, ends)
    if taped:
        tape(sc)
    return sc, b, t


S = (88.5, 39.5)                         # page 4
S5 = (88.5, 40)                           # page 5
G = C.GROWN


def pic_(name, alt, **k):
    k.setdefault("shows_answer", False)
    return C.Picture(name, alt, **k)


def dot_label(pic, fr, x, y, at, s="dot"):
    """a label whose line stops at the edge of the black dot, so that the dot itself stays in sight"""
    t = fr.w(at)
    L = math.dist((x, y), t)
    k = max(0.0, 1 - (3.0 * fr.s + 0.5) / L)
    pic.add(C.leader(x, y, x + (t[0] - x) * k, y + (t[1] - y) * k, dot=False), C.boxed(x, y, s))


# ---------------------------------------------------------------- page 1
def hero():
    sc, b, t = tower()
    pic = pic_("hero", "The finished tower. A blue frame, the base, stands on the table with its arm up. A yellow frame, the top, hangs over it upside down. One white middle string joins the two arm tips "
               "and three red outside strings join the leg ends. The two frames do not touch.", size=(100, 122), page=1, kind="cover", state=["frame"], hides="the tower stands on all four strings")
    fr = pic.scene(sc, VIEW, room=(13, 0, 13, 0))
    p, u = polar(R, 330), out_dir("plain")
    loose = at_len(tail((p[0], p[1], H - HOL), u, TAIL), TAIL - 14)
    for X, Y, n, at in ((78, 8, "top", polar(28, 330, H)), (50, 115, "base", polar(14, 330, 6)),
                        (69, 105, "outside string", (*polar(R, 330)[:2], 40)), (24, 115, "middle string", (0, -1, 56)), (86, 97, "loose end", loose)):
        pic.pointer(fr, X, Y, n, at)
    dot_label(pic, fr, 20, 8, polar(N["dot"], 210, H))
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("base", at=(0, 0, 0))
    x = 138
    sc.put("top", at=(x, 0, A), rz=-ANG["dot"], tilt=[("x", 180), ("z", ANG["dot"])])
    pic = pic_("parts", "The one printed part, drawn twice. Left: the frame stands as it is printed, with its arm up. Right: the same frame turned upside down; now you see the dot on one leg and the hollows under the leg ends. "
               "Below: three pieces of string with a knot and a pen mark, and one with only a knot.", size=(104, 84), page=1, kind="bom", state=["frame"])
    fr = pic.scene(sc, VIEW, box=(3, 9, 98, 47))
    pic.add(C.text(24, 6.4, "arm up", weight=800), C.text(82, 6.4, "upside down", weight=800))
    for X, Y, n, at in ((33, 14, "arm", (0, 33, 60)), (39, 34, "leg", polar(38, 330, 6)), (10, 38, "slit", polar(R - 4, 210, PAD)), (50, 16.8, "hollow", (x + polar(R - 0.5, 210)[0] + polar(2.2, 120)[0], polar(R - 0.5, 210)[1] + polar(2.2, 120)[1], A - 1.6))):
        pic.pointer(fr, X, Y, n, at)
    dot_label(pic, fr, 61.5, 33.5, (x + polar(N["dot"], 210)[0], polar(N["dot"], 210)[1], A))
    for i, (col, t) in enumerate(((OUT, "3 outside strings"), (MID, "1 middle string"))):
        y = 65 + i * 11
        pic.add(strand2(5, y, 52, col, mark=21 if col == OUT else None))
        pic.add(C.text(62, y + 1.4, t, anchor="start"))
    return pic


def strand2(x, y, L, col, mark=None, w=1.3, kx=2.6):
    """a flat string from x to x + L with a double knot near its left end; mark: a pen mark that far from the knot"""
    d = f"M{x:.2f},{y:.2f}H{x + L:.2f}"
    o = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{k}" stroke-linecap="round"/>' for c, k in ((C.INK, w + 0.8), (col, w)))
    o += f'<circle cx="{x + kx:.2f}" cy="{y:.2f}" r="1.7" fill="{col}" stroke="{C.INK}" stroke-width="0.45"/>'
    if mark:
        o += f'<path d="M{x + kx + mark:.2f},{y - 1.7:.2f}v3.4" stroke="{C.INK}" stroke-width="1.5"/>'
    return o


def broken(x, y):
    """a break mark across a flat string: the piece is longer than it is drawn"""
    return (f'<path d="M{x - 1.6:.2f},{y + 2.6:.2f}L{x + 0.4:.2f},{y - 2.6:.2f}H{x + 2.0:.2f}L{x:.2f},{y + 2.6:.2f}Z" fill="#ffffff"/>'
            f'<path d="M{x - 1.6:.2f},{y + 2.6:.2f}L{x + 0.4:.2f},{y - 2.6:.2f}M{x:.2f},{y + 2.6:.2f}L{x + 2.0:.2f},{y - 2.6:.2f}" stroke="{C.INK}" stroke-width="0.5" fill="none"/>')


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_string():
    k = 0.62                                     # mm on paper for one real mm
    pic = pic_("adult-string", "A piece of string lies along a ruler, its knot at 0. The pen mark is at 10 cm. A break mark shows that the string goes on. Three pieces have a knot and a pen mark, the fourth has only a knot.", size=(82, 46), page=2, kind="inset",
               state=[], hides="nothing: only string")
    x0 = 7
    pic.add(C.ruler(x0, 21, 10.6, k, h=8), strand2(x0 - 5, 17.5, 77, OUT, mark=100 * k, kx=5), broken(x0 + 107 * k + 1.5, 17.5))
    pic.add(C.leader(20, 7, x0, 15.4), C.boxed(20, 6, "double knot"), C.leader(62, 7, x0 + 100 * k, 15.2), C.boxed(62, 6, "pen mark"))
    pic.add(strand2(3, 35, 30, OUT, mark=14), C.text(37, 36.4, "× 3: outside strings", anchor="start"), strand2(3, 41.5, 30, MID), C.text(37, 42.9, "× 1: middle string", anchor="start"))
    return pic


def end_scene(sag=0.0, d=1.6):
    """one leg end of the base with an outside string in its slit"""
    sc = C.Scene(P)
    sc.put("base", at=(0, 0, sag))
    p = polar(R, ANG["dot"])
    string(sc, [(p[0], p[1], 3 + sag), (p[0], p[1], 62 + sag)], OUT, d, knot=(p[0], p[1], N["knot"] + sag), kr=2.3, end=polar(5, 218, -0.6))
    return sc, p


def adult_fit():
    sc, p = end_scene()
    pic = pic_("adult-fit", "Test fit at one leg end, twice. Left, from above: the string is slid into the slit from the open end until it jams. Right, from below: its knot lies wholly in the hollow under the leg end.", size=(82, 44), page=2,
               kind="inset", state=["frame"], drawn=["frame"], hides="nothing: one frame only")
    a = pic.zoom(None, (p[0] - 3, p[1] - 2, 9), 19, (20.5, 22), 19.4, sc=sc, view=(48, -20), ring=False)
    b = pic.zoom(None, (p[0] - 1, p[1] - 1, 3), 16, (61.5, 22), 19.4, sc=sc, view=(-38, -20), ring=False)
    s, e = polar(R + 24, 210, 8), polar(R + 9, 210, 8)
    pic.arrow(a, s, e, "string (into the slit from the open end)", w=1.3, hs=3.6)
    pic.pointer(a, 25, 39, "slit", tuple(np.array(polar(R + 3, 210, 8)) + np.array(polar(1.6, 300))))
    pic.pointer(b, 61, 39, "knot in the hollow", (p[0], p[1], 0.6))
    return pic


def adult_table():
    sc, b, t = tower(ends=False)
    x1 = 262                                     # the table's edge: 20 cm from the nearest leg end
    P.add("desk", lambda: C.block(430, 230, 14), "#f1e6d2", id=None)
    sc.put("desk", at=(x1 - 215, 0, -14))
    pic = pic_("adult-table", "The tower stands at least 20 cm from the edge of a level table. Two strips of tape hold two legs of the base.", size=(82, 45), page=2, kind="inset", state=["frame"],
               hides="the tower stands on all four strings")
    fr = pic.scene(sc, (20, 0), box=(1, 2, 80, 41), crop=None, region=(-86, -76, 290, 122))
    a, e = fr.w((62, -33, 0)), fr.w((262, -33, 0))
    pic.add(C.dim(a[0], a[1] + 2, e[0], e[1] + 2, "20 cm or more"))
    pic.pointer(fr, 16, 39, "tape", polar(31, 210, 6.6))
    return pic


def head(x, y, r, look=1, tilt=0, skin=C.SKIN_CHILD, hair="#5b4636", bun=False):
    """a child's head from the side; look = 1: to the right; bun: a second child, with the hair tied up"""
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({tilt}) scale({look},1)">'
         + (f'<circle cx="{-r * 0.95:.2f}" cy="{-r * 0.62:.2f}" r="{r * 0.42:.2f}" fill="{hair}" stroke="{C.INK}" stroke-width="0.45"/>' if bun else "") +
         f'<circle r="{r}" fill="{skin}" stroke="{C.INK}" stroke-width="0.45"/>'
         f'<path d="M{r - 0.3:.2f},-0.6q1.9,1.1 -0.2,2.2" fill="{skin}" stroke="{C.INK}" stroke-width="0.45"/>'
         f'<path d="M{-r:.2f},1.4A{r},{r} 0 0 1 {r * 0.78:.2f},{-r * 0.62:.2f}Q{r * 0.1:.2f},{-r * 0.7:.2f} {-r:.2f},1.4Z" fill="{hair}" stroke="{C.INK}" stroke-width="0.45"/>'
         f'<circle cx="{r * 0.62:.2f}" cy="-0.8" r="0.75" fill="{C.INK}"/><path d="M{r * 0.5:.2f},{r * 0.48:.2f}q1.3,0.8 2.2,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/></g>')
    return o


SECOND = ("#b97a4f", "#26211f", True)     # another child than on page 5


def adult_arm():
    sc = C.Scene(P)
    sc.put("base")
    pic = pic_("adult-arm", "Left, with a cross: a child bends over the base with the face above the arm that points up. Right, with a tick: the child keeps the face to the side, away from the arm.", size=(82, 56), page=3, kind="inset",
               state=["frame"], hides="nothing: one frame only")
    for x, ok in ((2, False), (42, True)):
        fr = pic.scene(sc, VIEW, box=(x + (0 if not ok else 1), 22, 33, 31), lw=0.3)
        if ok:
            pic.add(head(69.5, 19, 7.2, -1, 0, *SECOND), C.tick(48, 7, 6))
        else:
            q = fr.w((0, 0, A))
            pic.add(head(q[0] + 1.5, q[1] - 10.5, 7.2, 1, 62, *SECOND), C.cross(34, 7, 6))
    pic.add(f'<path d="M41,2V54" stroke="{C.INK}" stroke-width="0.4"/>')
    return pic


def adult_hold():
    sc, b, t = tower(ends=False)
    pic = pic_("adult-hold", "Where the grown-up's hands go: one hand holds the middle of the top, the other presses the middle of the base down.", size=(82, 68), page=3, kind="inset", state=["frame"],
               hides="the tower stands on all four strings, held by hand")
    fr = pic.scene(sc, VIEW, box=(1.5, 12, 50, 54))
    hold(pic, fr, 0.95)
    pic.add(C.text(50, 15, "hold the top", anchor="start"), C.text(50, 63, "press the base", anchor="start"))
    return pic


def hold(pic, fr, s=0.8, base=True, top=True):
    """the grown-up's hands: on the middle of the top, and on the middle of the base"""
    if top:
        x, y = fr.w((2, 0, H + 1))
        pic.add(C.hand(x, y, s, 62, "pinch", cuff=G))
    if base:
        x, y = fr.w(polar(13, 300, 6))
        pic.add(C.hand(x, y, s, -52, "flat", cuff=G))


# ---------------------------------------------------------------- page 4: build
def side(name, alt, step, sc, zoomer, new=(), big=15.6, box=None, kind="build", hands=None, page=4, no_new=None, view=VIEW, region=None, centre=None, hides="nothing: the tower is not finished yet", **k):
    if no_new:
        k["no_new_parts_reason"] = no_new
    pic = pic_(name, alt, size=S5 if page == 5 else S, page=page, kind=kind, step=step, state=["frame"], new=list(new), hides=hides, **k)
    fr = pic.scene(sc, view, box=box or ((1.6, 8.2, 44.5, 30.0) if new else (1.6, 2, 44.5, 35.9)), lw=0.32, region=region)
    if hands:
        hands(pic, fr)
    zoomer(pic, fr, centre or (66.6, 23.2 if new else 19.75), big)
    return pic


def lying3(sc, d=STR):
    lying(sc, "dot", bend=-0.55, d=d, heading=235)
    lying(sc, "plain", bend=0.55, d=d, heading=305)
    lying(sc, "arm", bend=0.7, d=d, heading=60)


def step1():
    sc = C.Scene(P)
    sc.put("base")
    lying3(sc)

    def z(pic, fr, c, r):
        zs, p = end_scene()
        zf = pic.zoom(fr, (p[0], p[1], 6), 15, c, r, sc=zs, view=(3, -40))
        pic.arrow(zf, polar(R + 30, 210, 17), polar(R + 5, 210, 17), "string (into the slit from the open end)", w=1.4, hs=4)
        k = zf.w((p[0], p[1], N["knot"]))
        pic.pointer(zf, 66, 35.6, "knot", (k[0] - 0.6, k[1]))
    return side("step-1", "Step 1: the blue frame stands with its arm up. An outside string sits in the slit of each of its three leg ends. The close-up shows one leg end: the string slides in from the open end, and its knot lies in the hollow below.",
                1, sc, z, [("base", 1), ("s_out", 3)], region=(-104, -72, 104, 96))


def step2():
    sc = C.Scene(P)
    sc.put("base")
    lying3(sc)
    tape(sc)

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        zs.put("base")
        tape(zs, legs=("plain",))
        zf = pic.zoom(fr, polar(31, 330, 4), 25, c, r, sc=zs, view=(38, -20))
        for q in (19, -19):
            u = np.array(polar(1, 330)) * 31 + np.array(polar(1, 60)) * (q * 0.8)
            a = zf.w((u[0], u[1], 0.6))
            pic.arrow(zf, (a[0], a[1] - 11), a, "tape, pressed onto the table", w=1.3, hs=3.6)
    return side("step-2", "Step 2: two strips of tape go over the two legs of the base that have no arm. The close-up shows one strip: over the leg and stuck to the table on both sides.", 2, sc, z,
                [("tape", 2)], region=(-104, -72, 104, 96), no_new="two strips of tape; no printed part is added")


def top_standing(sc, d=STR):
    sc.put("top")
    pts = [(0, 0, A + 2)] + smooth([(0, 0, A - V), (0, -1, 40), (-1, -4, 14), (-4, -11, 8), (-9, -20, 3), (-14, -28, d / 2)], 8) + curl((-14, -28), 240, 250, 0.9, d)
    string(sc, cut_to(pts, N["piece"] - KNOT), MID, d, knot=(0, 0, A + 2.2), end=(6, -3, 2))


def step3():
    sc = C.Scene(P)
    top_standing(sc)

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        top_standing(zs, 1.8)
        zf = pic.zoom(fr, (0, 2, A - 6), 17, c, r, sc=zs, view=(28, -24))
        pic.arrow(zf, (-1, -30, A - 9), (-1, -10, A - 9), "string (into the slit at the arm's tip)", w=1.4, hs=4)
        pic.pointer(zf, 73, 11.5, "knot on top", (0, 0, A + 3.4))
    return side("step-3", "Step 3: the yellow frame stands on the table with its arm up. The middle string sits in the slit at the arm's tip. The close-up shows the knot on top of the tip.", 3, sc, z,
                [("top", 1), ("s_mid", 1)], region=(-78, -46, 78, 106))


def step4():
    sc = C.Scene(P)
    sc.put("base")
    lying3(sc)
    tape(sc)
    put_top(sc)
    mid_loose(sc)

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        zs.put("base")
        put_top(zs)
        mid_loose(zs, 1.8)
        zf = pic.zoom(fr, (6, 0, 48), 44, c, r, sc=zs, view=(10, -20))
        pic.pointer(zf, 60, 5, "tip of the base", (-3.5, -7, A - 3))
        pic.pointer(zf, 57, 35.9, "tip of the top", (1, -4.8, H - A + 4))
        pic.arrow(zf, polar(42, 330, 17), polar(7, 330, 17), "top (in from the side, its tip under the tip of the base)", w=1.6, hs=4.4)
        pic.add(C.tick(84.5, 5.5, 5))

    def hands(pic, fr):
        hold(pic, fr, 0.7, base=False)
    return side("step-4", "Step 4: a grown-up's hand holds the yellow frame upside down over the blue base. The two arms are over different legs. The close-up shows the two arm tips: an arrow brings the top in from the side, until its tip is under the tip of the base.", 4, sc, z,
                [], region=(-94, -54, 94, 144), hands=hands, no_new="the frame of step 3, turned over; no part is added")


def step5():
    sc = C.Scene(P)
    tower(sc=sc, mid=False)
    mid_loose(sc)

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        put_top(zs)
        string(zs, smooth([(*polar(R, 210)[:2], 60), (*polar(R, 210)[:2], H + 6), tuple(np.array(polar(R + 6, 210, H + 12))), tuple(np.array(polar(R + 18, 210, H + 8))), tuple(np.array(polar(R + 26, 210, H - 20)))], 8), OUT, 1.8)
        P.add("mk", Mesh().tube([(*polar(R, 210)[:2], H - HOL - 0.5), (*polar(R, 210)[:2], H - HOL + 4)], 2.3), C.INK, id=None)
        zs.put("mk")
        p = polar(R, 210)
        zf = pic.zoom(fr, (p[0], p[1], H - 1), 16, c, r, sc=zs, view=(44, -8))
        pic.arrow(zf, polar(R + 22, 214, H - 5), polar(R + 9.5, 211, H - 5), "string (into the slit from the open end)", w=1.4, hs=4)
        pic.pointer(zf, 72, 35.9, "pen mark", (p[0], p[1], H - HOL + 2.4))

    def hands(pic, fr):
        hold(pic, fr, 0.7, base=False)
    return side("step-5", "Step 5: each outside string goes up into the leg end above it. The grown-up still holds the top. The close-up looks down into the hollow of one leg end: the pen mark is just where the string comes out of the slit.", 5, sc, z,
                [], region=(-94, -54, 94, 144), hands=hands, no_new="the strings of step 1 go into the top; no part is added")


def step6():
    sc = C.Scene(P)
    tower(sc=sc, mid=False)
    pull = [(0, 0, H - A - 2), (0, 0, A)] + smooth([(0, 0, A), (-3, -3, A + 3), (-14, -9, A + 5), (-30, -20, A + 8)], 8)[1:]
    e = pull[-1]
    pts = pull + smooth([e, (-34, -24, A + 4), (-37, -28, A - 14), (-38, -31, 40), (-40, -36, 8), (-42, -42, 1.5)], 8)[1:] + curl((-42, -42), 280, 200, 1.0)
    string(sc, cut_to(pts, N["piece"] - KNOT), MID, knot=(0, 0, H - A - 2.4), end=(5, -4, -3))

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        zs.put("base")
        mid = [(0, 0, 40), (0, 0, A + 14)]
        string(zs, mid, MID, 1.8)
        g = [(0, -15, 40), (0, -15, A + 14)]
        string(zs, g, MID, 1.8, ghost=True)
        zf = pic.zoom(fr, (0, -8, A - 4), 22.5, c, r, sc=zs, view=(16, -48))
        pic.arrow(zf, (0, -20, A - 20), (0, -20, A - 2), "middle string (pulled up)", w=1.4, hs=4)
        pic.arrow(zf, (0, -14, A + 6), (0, -1.5, A + 6), "middle string (into the slit)", w=1.4, hs=4)
        q = zf.w((0, -26, A - 12)), zf.w((0, -8, A + 12.5))
        pic.add(C.badge(*q[0], "1", colour=C.INK, r=2.8, size=4.6), C.badge(*q[1], "2", colour=C.INK, r=2.8, size=4.6))

    def hands(pic, fr):
        hold(pic, fr, 0.7)
        x, y = fr.w(e)
        pic.add(C.hand(x, y, 0.72, 196, "pinch"))
        a = fr.w(polar(44, 330, H))
        pic.arrow(fr, polar(44, 330, H + 3), (a[0], a[1] - 7.5), "top (rises)", w=1.1, hs=3.2)
    return side("step-6", "Step 6: one grown-up's hand steadies the top, the other presses the base down. A small arrow shows that the top rises. A child's hand pulls the middle string up. The close-up shows two arrows at the tip of the base's arm: 1, up; 2, into the slit.", 6, sc, z,
                [], region=(-94, -54, 94, 144), hands=hands, no_new="the middle string of step 3 goes into the base; no part is added")


# ---------------------------------------------------------------- page 5: try
def step7():
    sc, b, t = tower()

    def z(pic, fr, c, r):
        zs, _, _ = tower(ends=False, d=1.8)
        zf = pic.zoom(fr, (0, 0, 55), 27, c, r, sc=zs, view=VIEW)
        pic.pointer(zf, 72.5, 12, "only string", (0.4, -1.6, 58))
    pic = side("step-7", "Step 7: nobody holds the tower. The top stands on its four strings over the base. A label points at the dot on the top. The close-up shows the middle string between the two arm tips: nothing else joins them.", 7, sc, z, [],
               kind="try", page=5, region=(-94, -54, 94, 122), box=(1.6, 5, 44.5, 34.5), centre=(66.4, 20.5), big=18.4, no_new="no part is added", hides="the tower stands on all four strings; no result yet")
    dot_label(pic, pic.frames[0], 9, 6, polar(N["dot"], 210, H))
    return pic


def off_dot(sc, d=STR, fall=0.0, lift=0.0, out=32.0, ends=False):
    """the outside string at the dot, still in the top's leg, off the base: its knot hangs well outside the leg end, with a clear gap;
    ends: with the loose end above the top's leg, as in step 8"""
    if ends:
        string(sc, tail(polar(R, 210, H - HOL), out_dir("dot"), TAIL, side=-1), OUT, d)
    u = out_dir("dot")
    s = np.array(polar(R, 210, H - HOL + lift))
    low = np.array(polar(R + out, 210, 9))
    pts = smooth([s, s - [0, 0, 12], s * [1, 1, 0] + u * out * 0.45 + [0, 0, 50], low], 10)
    string(sc, pts, OUT, d, knot=low, end=(-4, -3, -4))


def slack(a, b, L, d, colour, sc, push=(0, 0, -1), knot=None, end=None):
    """a string of length L between two points nearer than L: it hangs in a bow"""
    a, b = np.array(a, float), np.array(b, float)
    lo, hi = 0.0, 80.0
    f = lambda k: [np.maximum(a + (b - a) * t + np.array(push, float) * k * 4 * t * (1 - t), [-1e9, -1e9, d / 2]) for t in np.linspace(0, 1, 30)]
    for _ in range(30):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if length(f(m)) < L else (lo, m)
    string(sc, f(lo), colour, d, knot=knot, end=end)


def fallen(fall, d=STR, ends=False, taped=True, dot_string=True):
    """the string at the dot is off, the top has tipped by `fall` degrees round the lower end of the middle string"""
    sc = C.Scene(P)
    sc.put("base")
    t = put_top(sc, fall)
    own = lambda n: t.pt((*polar(R, ANG[n])[:2], HOL))
    for n in ("arm", "plain"):
        b = polar(R, ANG[OVER[n]])
        a, e = (b[0], b[1], PAD - 1), own(n)
        g = math.dist((b[0], b[1], HOL), e)
        if g < N["mark"] - 0.5:
            slack(a, e, N["mark"] - 5, d, OUT, sc, push=(0.35, -0.5 if n == "arm" else 0.5, -0.55), knot=knot_out(OVER[n]), end=polar(7, ANG[OVER[n]] + 8))
        else:
            string(sc, [(b[0], b[1], 3), e], OUT, d, knot=knot_out(OVER[n]), end=polar(7, ANG[OVER[n]] + 8))
    k, m = t.pt((0, 0, A + 2)), t.pt((0, 0, A - V))
    string(sc, [k, m, (0, 0, A - V), (0, 0, A)], MID, d, knot=k, end=(-5, -3, -1))
    if ends:
        pts = smooth([(0, 0, A), (0, 3, A + 3), (0, 9, A - 0.5), (0, 22, A - 14.5), (0, 36, A - 28.5), (0, 42, A - 38), (0, 43.5, 40), (0, 45, 12), (0, 50, STR / 2)], 8)
        string(sc, pts, MID, d)
    if dot_string:
        p = np.array(own("dot"))
        q = np.array([p[0] - 16, p[1] - 34, max(3, p[2] - 96)])
        if fall < 60:                       # guess C: the free end stands off to the outside, clear of the base
            q = p + out_dir("dot") * 40 + [0, 0, -86]
        string(sc, smooth([p, p + [0, -2, -10], (p + q) / 2 + [2, -4, 0], q], 10), OUT, d, knot=q, end=(-5, -4, 0))
    if taped:
        tape(sc)
    return sc, t


def guess(letter):
    if letter == "a":
        sc, b, t = tower(dot=False, ends=False, d=3.2)
        off_dot(sc, 3.2)
        alt = "Guess A: the top stays up, level, on the strings that are left."
    elif letter == "b":
        sc = C.Scene(P)
        sc.put("base")
        tape(sc)
        dz = -19.0
        put_top(sc, lift=dz)
        for n in ("arm", "plain"):
            b = polar(R, ANG[OVER[n]])
            slack((b[0], b[1], PAD - 1), (b[0], b[1], H - HOL + dz), N["mark"] - 5, 3.2, OUT, sc, push=(math.cos(math.radians(ANG[OVER[n]])) * 0.8, 0.3, 0), knot=knot_out(OVER[n]))
        off_dot(sc, 3.2, lift=dz, out=36)
        string(sc, [(0, 0, H - A + V + dz), (0, 0, A)], MID, 3.2)
        alt = "Guess B: the top drops straight down onto the base. It is still level."
    else:
        sc, t = fallen(32, d=3.2)
        alt = "Guess C: the top leans far over and falls to one side."
    pic = pic_("guess-" + letter, alt + " The string at the dot is off the base.", size=(57, 35), page=5, kind="guess", state=["frame"], hides="one of three guesses, drawn alike; no result")
    fr = pic.scene(sc, VIEW, box=(2, 1.5, 53, 32), region=(-80, -26, 96, 138), lw=0.32)
    if letter == "b":
        for q in (polar(40, 330, H + dz + 5), polar(6, 90, H + dz + 9)):
            a = fr.w(q)
            pic.add(C.arrow(a[0], a[1] - 7.5, a[0], a[1], w=1.4, hs=4))
    if letter == "c":
        x, y = fr.w((44, 0, H + 24))
        pic.add(C.curve_arrow(x - 12, y + 0.5, x + 8, y + 8, 2.4, w=1.4, hs=4))
    if letter == "a":
        x, y = fr.w((30, 0, H + 14))
        pic.add(C.text(x + 4, y, "stays", 4.6, weight=800))
    return pic


def step8():
    sc, b, t = tower(dot=False)
    p = polar(R, 210)
    u = out_dir("dot")
    zt = H - HOL
    tl = tail((p[0], p[1], zt), u, TAIL, side=-1)
    string(sc, tl, OUT)
    lo = np.array(polar(R + 22, 210, 10))
    string(sc, smooth([(p[0], p[1], zt), (p[0], p[1], zt - 10), tuple(np.array(p) + u * 10 + [0, 0, 52]), tuple(lo)], 10), OUT, knot=lo, end=(-4, -3, -4))

    def z(pic, fr, c, r):
        zs = C.Scene(P)
        zs.put("base")
        q = np.array(polar(R + 18, 210, 3))
        string(zs, [q, q + [0, 0, 50]], OUT, 1.6, knot=q, kr=2.2, end=polar(5, 218, -0.6))
        string(zs, [(p[0], p[1], 3), (p[0], p[1], 60)], OUT, 1.6, ghost=True)
        zf = pic.zoom(fr, polar(R + 5, 210, 9), 18, c, r, sc=zs, view=(14, -14))
        pic.arrow(zf, polar(R + 1, 210, 17), polar(R + 17, 210, 17), "string (out of the slit of the base)", w=1.4, hs=4)

    def hands(pic, fr):
        hold(pic, fr, 0.7)
        x, y = fr.w(lo + [0, 0, 6])
        pic.add(C.hand(x, y, 0.72, 200, "pinch"))
    pic = side("step-8", "Step 8: one grown-up's hand holds the middle of the top still, the other holds the base. A child's hand slides the string at the dot out of the base. The close-up shows the string moving out of the slit towards the open end.", 8, sc, z, [],
               kind="try", page=5, region=(-104, -54, 94, 144), box=(1.6, 1.8, 44.5, 37.5), centre=(66.4, 20.5), big=18.4, hands=hands, no_new="one string is taken off; no part is added",
               hides="the grown-up holds the top still: no result yet")
    dot_label(pic, pic.frames[0], 9, 6, polar(N["dot"], 210, H))
    return pic


def step9():
    sc, b, t = tower(dot=False)
    off_dot(sc, ends=True)
    pic = pic_("step-9", "Step 9: the child's hands and face are well away from the tower. The grown-up's hand is about to let go of the top. Three, two, one, and a question mark: what will the top do?", size=S5, page=5, kind="try", step=9, state=["frame"],
               no_new_parts_reason="no part is added", hides="the moment before the hand lets go, with a question mark: no result")
    fr = pic.scene(sc, VIEW, box=(1.6, 1.8, 48, 37.5), region=(-94, -54, 94, 144), lw=0.32)
    hold(pic, fr, 0.7, base=False)
    pic.add(C.text(73, 9.8, "3 … 2 … 1", 5.2, weight=800), C.badge(52, 8, "?", r=4.4, size=7, colour=C.PLUM))
    pic.add(head(73, 20, 6.6, -1), C.hand(62.5, 26.5, 0.74, -96, "flat"), C.hand(83, 26.5, 0.74, -84, "flat"))
    pic.add(C.text(73, 38.2, "away"))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    sc, t = fallen(FALL, ends=True)
    pic = pic_("answer", "The result: the top has tipped right over, away from the dot. The leg with the dot points up, another leg end lies on the table. The top still hangs on the white middle string.", size=(76, 53), page=6, kind="science",
               state=["frame"], shows_answer=True)
    fr = pic.scene(sc, VIEW, room=(8, 0, 6, 0))
    pic.pointer(fr, 56, 6.5, "leg with the dot", t.pt(polar(48, 210, 4)))
    pic.pointer(fr, 60, 47.8, "on the table", t.pt(polar(R + 2, ANG["arm"], PAD - 1)))
    pic.pointer(fr, 18, 47.8, "middle string", (-0.5, -1.6, 56))
    return pic


def science():
    sc, b, t = tower(ends=False, taped=False)
    pic = pic_("science", "Why it works: at the middle a big arrow points up, the middle string pulls the top up. At each of the three leg ends of the top an arrow points down, the outside strings pull the legs down.", size=(58, 50), page=6, kind="science",
               state=["frame"], shows_answer=True)
    fr = pic.scene(sc, VIEW, room=(7, 6, 7, 6))
    for i, n in enumerate(("dot", "plain", "arm")):
        q = polar(R, ANG[n])
        s = 0.0                                 # the arrow lies on its string
        z1 = 58 if n == "arm" else 88
        a, e = fr.w((q[0], q[1], z1)), fr.w((q[0], q[1], z1 - 40))
        pic.add(C.arrow(a[0] + s, a[1], e[0] + s, e[1], w=1.7, hs=5, colour=C.CORAL))
    a, e = fr.w((0, 0, 40)), fr.w((0, 0, A - V))        # the arrow lies on the white middle string
    pic.add(C.leader(29, 43, a[0], a[1], dot=False), C.arrow(a[0], a[1], e[0], e[1], w=1.7, hs=5), C.boxed(29, 45, "middle string pulls up"))
    pic.add(C.boxed(29, 5, "outside strings pull down"))
    return pic


def further():
    sc, b, t = tower(dot=False, ends=False)
    p = polar(R, 210)
    s = (p[0], p[1], H - HOL)
    zm = 56.0
    low = polar(R + 25, 210, 24)          # the end below the marker stands off to the outside, well clear of the slit
    string(sc, smooth([s, (p[0], p[1], zm + 10), (p[0], p[1], zm - 6), tuple(np.array(polar(R + 9, 210, 36))), low], 8), OUT, knot=low, end=(-4, -3, -4))
    P.add("marker", lambda: C.turned([(0, 0), (6, 0), (6, 84), (6.8, 84), (6.8, 128), (5, 132), (0, 132)]), C.LEAF, id=None)
    P.add("wrap", lambda: C.cylinder(20, 18), TAPE, id=None)
    c = np.array([p[0], p[1], zm]) + np.array(polar(1, 210)) * 8.4
    d_ = np.array(polar(1, 120))
    it = sc.put("marker", at=c - d_ * 66, tilt=[("y", 90), ("z", 120)])
    sc.put("wrap", at=c - d_ * 9, tilt=[("y", 90), ("z", 120)])
    pic = pic_("further", "9 to 12: the string at the dot is off the base. A marker with its cap on is taped across that string, halfway up, and hangs free. The top stands level again.", size=(58, 44), page=6, kind="try", step="9-12",
               state=["frame"], shows_answer=True)
    fr = pic.scene(sc, VIEW, room=(0, 0, 8, 0))
    pic.pointer(fr, 18, 39.5, "marker, cap on", it.pt((0, 0, 112)))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-string": adult_string, "adult-fit": adult_fit, "adult-table": adult_table, "adult-arm": adult_arm, "adult-hold": adult_hold,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-8": step8, "step-9": step9,
        "answer": answer, "science": science, "further": further}


def main():
    pics = []
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            r = f()
            r.save(man)
            pics.append(r)
    if not ONLY:
        man.rows = [r for r in man.rows if r["file"][:-4] in FIGS]
    man.write()
    if "--png" in sys.argv:
        import render
        d = os.path.join(C.ROOT, "scratch", "MC+5", "b")
        for r in pics:
            render.svg_to_png(os.path.join(HERE, r.name + ".svg"), os.path.join(d, r.name + ".png"), 1600)


if __name__ == "__main__":
    main()
