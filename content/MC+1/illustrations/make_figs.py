#!/usr/bin/env python3
"""The pictures of the card MC+1 "The Click-Click Crane", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MC+1/illustrations/make_figs.py [name ...]
World frame of the CAD: table top z = 0, the nose looks to +x over the table's edge, the click arm is on the +y side; every picture looks from
there (VIEW). turn: degrees the winder has turned in the lifting direction. String is a real tube round the real drum and nose, drawn
thicker than it is (STR) so that it reads. The bottle hangs far below the table: it stands in its own panel, at one scale for all steps.
Before page 6 no picture shows the crane or the bottle after the hand has let go without a "?".
"""
import math
import os
import sys

import numpy as np
import shapely

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (42, 155)                          # the one viewpoint of the crane
LOW = (12, 155)                           # the bottle, from the same side, eye lower
ONLY = {a for a in sys.argv[1:] if not a.startswith("-")}
man = C.Manifest(HERE)
P = C.Parts("MC+1")
M = P.cad("experiments/MC+1/cad/mc_plus_1.py")
N = P.num("nums", lambda: dict(zw=M.Z_W, rd=M.R_DRUM, zd0=M.Z_W + M.WHEEL_T, zd1=M.Z_W + M.Z_DRUM1, zf=M.Z_W + M.Z_HUB, rh=M.STRING_R, rk=M.R_KNOB, zk=M.Z_W + M.Z_KNOB + M.KNOB_H, ys=M.Y_STR,
                               nr=M.NOSE_R, nx=M.NOSE_X1, nz=M.NOSE_Z, gd=M.GROOVE_D, th=M.TABLE_H, xe=M.X_EDGE, xb=M.X_BACK, t=M.T, md=M.MARK_D, contact=M.CONTACT, travel=M.TRAVEL,
                               turn2=2 * M.M.rise_turn(M.M.nominal()), sink=M.oracle({})["sink_mm (5th, middle, 95th)"][1], tab=M.tab_line(0), al=M.AL, ya=M.Y_ARM + M.AT / 2, rt=M.R_TIP, rb=M.R_BEAK, step=360 / M.N))
STR = 2.6
STRING, TAPE, TABLE, TOWEL, CAP = C.SUN, "#f6ecc4", "#f1e6d2", "#b9d8c2", C.LEAF
HANDLE = 150                              # turn at which the handle stands in the pictures: a whole number of clicks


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


P.add("base", lambda: M.base(), C.SKY, marks=[N["t"] - N["md"]])
P.add("base_out", lambda: M.base(arm=False) + M.arm_out(M.TRAVEL - 0.6), C.SKY, marks=[N["t"] - N["md"]], id="base", label="base")
P.add("base_ride", lambda: M.base(arm=False) + M.arm_out(M.slope_r(20) - M.R_BEAK + 0.35), C.SKY, marks=[N["t"] - N["md"]], id="base", label="base")
P.add("winder", lambda: M.winder(), C.CORAL)
P.add("pin", lambda: M.pin_at({"pin": M.pin()}), C.PLUM)          # in its place in the crane
P.add("pin_flat", lambda: M.pin(), C.PLUM, id="pin", label="pin")
P.add("table", lambda: C.block(1000, 1100, 25), TABLE, id=None)
P.add("leg", lambda: C.block(46, 46, N["th"] - 25), TABLE, id=None)
P.add("floor", lambda: C.block(9000, 9000, 4), "#eef1f3", id=None)
P.add("towel", lambda: C.block(190, 150, 6), TOWEL, id=None)
P.add("tape", lambda: M.extrude(M.Plane.YZ * M.Polygon((8, 4.05), (39, 4.05), (46, 0.05), (106, 0.05), (106, 0.75), (46.5, 0.75), (39.2, 4.75), (8, 4.75), align=None), 9.5, both=True), TAPE, id=None)
OUTER = [(0, 0), (29, 0), (31.5, 4), (31.5, 128), (27, 146), (13, 166), (12.5, 186), (0, 186)]
P.add("bottle", lambda: C.turned(OUTER), "#dcebf3", id=None)
P.add("cap", lambda: C.cylinder(29, 17), CAP, id=None)
for _n in ("base", "base_out", "base_ride", "winder", "pin", "pin_flat"):
    whole(_n)

NECK = 174.0                              # the string is tied here, on the neck under the cap
RN = 13.6
FOOT = -N["th"] + 12.0                    # top of the folded towel
XS = N["nx"] - N["nr"] + N["nr"] - N["gd"] + STR / 2  # the hanging string
UP = N["turn2"]                           # two turns: the lift of step 6
_k = [0]
WAIT = (-4.0, 86.0, 200)                  # step 2: the winder lies on the table beside the base: x, y, turn


def tube(sc, *paths, balls=(), d=STR, **k):
    _k[0] += 1
    m = Mesh()
    for p in paths:
        m.tube(p, d)
    for c, r in balls:
        m.ball(c, r)
    n = f"string{_k[0]}"
    P.add(n, m, STRING, id=None, label="string")
    return sc.put(n, **k)


def smooth(pts, n=8):
    """a soft curve through the points"""
    q = [np.array(p, float) for p in pts]
    q = [2 * q[0] - q[1]] + q + [2 * q[-1] - q[-2]]
    out = []
    for i in range(1, len(q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, e = q[i - 1:i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - e) * t * t + (3 * b - a - 3 * c + e) * t ** 3))
    return out + [q[-2]]


def hole(turn, lift=0.0):
    a = math.radians(180 - turn)
    return np.array([N["rh"] * math.cos(a), N["rh"] * math.sin(a), N["zf"] + lift])


def knot(turn, lift=0.0):
    h = hole(turn, lift)
    return [(h + [0, 0, 1.6], 2.7)], [h + [0, 0, 2.0], h + [3.5, 2.0, 4.0], h + [7.0, 4.5, 2.2]]


def over_nose(z0, z1):
    """from the drum over the groove of the nose, down to z1"""
    r, cx, cz = N["nr"] - N["gd"] + STR / 2, N["nx"] - N["nr"], N["nz"] - N["nr"]
    arc = [(cx + r * math.sin(math.radians(a)), N["ys"], cz + r * math.cos(math.radians(a))) for a in range(0, 91, 10)]
    return [(0, -(N["rd"] + STR / 2), z0)] + arc + [(cx + r, N["ys"], z1)]


def wound(sc, turn, wraps, z1=-260.0, d=STR, tail=()):
    """tail: more points after the nose, down to the bottle (bottle(string=False) gives them): one string without a join.
    the string from its knot round the drum, over the nose and down; wraps: whole turns on the drum besides the first part"""
    h = hole(turn)
    a0 = (180 - turn) % 360                             # where the string comes down from its hole
    W = (-90 - a0) % 360                                # seen from above, anticlockwise to where it leaves the drum
    W += 360 * wraps
    r = N["rd"] + STR / 2
    zs, ze = N["zd1"] - 1.4, max(N["zd0"] + 1.4, N["zd1"] - 1.4 - (STR + 0.1) * W / 360)
    pts = [h + [0, 0, 1], h + [0, 0, -2.5]]
    k = max(8, int(W / 8))
    for i in range(k + 1):
        a = math.radians(a0 + W * i / k)
        pts.append(np.array([r * math.cos(a), r * math.sin(a), zs + (ze - zs) * i / k]))
    balls, end = knot(turn)
    return tube(sc, pts + over_nose(ze, z1)[1:] + list(tail), end, balls=balls, d=d)


def slack(sc, turn, lift=0.0):
    """before step 5: the loose string from the winder over the table's edge, beside the nose"""
    h = hole(turn, lift)
    balls, end = knot(turn, lift)
    if lift:
        way = [h + [0, 0, 1], h + [0.5, 0.5, -8], (24, 16, 0.55 * (N["zf"] + lift)), (38, 12, 9), (47, 9, 5.6)]
    else:
        way = [h + [0, 0, 1], h + [1, 0.5, -3.5], (22, 10, 14.5), (32, 10, 12), (42, 9, 6), (47, 9, 5.5)]
    p = smooth(way)
    edge = [(50, 9, 5.2), (52, 9, 3.0), (52.2, 9, 0), (52.2, 9, -200)]
    return tube(sc, p + [np.array(q, float) for q in edge], end, balls=balls)


def crane(turn=HANDLE, base="base", winder=True, pin=True, tape=True, lift=0.0, table=True):
    sc = C.Scene(P)
    if table:
        sc.put("table", at=(N["xe"] - 500, 0, -25))
        sc.put("leg", at=(N["xe"] - 35, 515, -N["th"]))
    b = sc.put(base)
    if tape:
        sc.put("tape", at=(-79, 0, 0))
        sc.put("tape", at=(-79, 0, 0), rz=180).move(dx=0)
    w = sc.put("winder", at=(0, 0, N["zw"] + lift), rz=-turn - N["contact"]) if winder else None
    p = sc.put("pin") if pin else None
    return sc, b, w, p


def tab_at(t, z, off=0.0):
    """a point of the tab while the click arm is held out: t = 0 at its foot, 1 at its end; off: mm sideways to its two flat faces"""
    (x0, y0), (x1, y1), a = N["tab"]
    x, y = x0 + (x1 - x0) * t - math.sin(a) * off, y0 + (y1 - y0) * t + math.cos(a) * off
    cx, cy, r = -2 * N["al"] / 3, N["ya"], math.atan2(N["travel"] - 0.6, 2 * N["al"] / 3)
    return (cx + (x - cx) * math.cos(r) - (y - cy) * math.sin(r), cy + (x - cx) * math.sin(r) + (y - cy) * math.cos(r), z)


def grip(w):
    """a point on the handle for a hand"""
    return w.pt((N["rk"], 0, N["zk"] - N["zw"] - 9))


def bottle(sc, lift=0.0, z1=None, ghost=False, floor=True, hang=None, d=3.6, string=True):
    """the bottle with its string: on the towel (lift 0, upright) or hanging, leaning so that its weight is below the string.
    string=False: only the ring round the neck is drawn; returns the last points of the string for wound() or slack()"""
    hang = lift > 1 if hang is None else hang
    a = math.atan2(RN, 135.0) if hang else 0.0
    kx = np.array([XS, N["ys"], FOOT + lift + NECK])     # the knot stays under the nose
    R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    o = kx - R @ np.array([-RN, 0, NECK])                # the string runs up on the table side of the neck
    if floor:
        sc.put("floor", at=(0, 0, -N["th"] - 4))
        for i in range(2):
            sc.put("towel", at=(XS + 6, N["ys"], -N["th"] + 6 * i))
    q = dict(at=tuple(o), tilt=[("y", math.degrees(a))])
    if ghost:
        sc.put("bottle", ghost=True, **q)
        return o
    sc.put("bottle", see=True, **q)
    cp = o + R @ np.array([0, 0, 186])
    sc.put("cap", at=tuple(cp), tilt=[("y", math.degrees(a))])

    def wat(o=tuple(o), a=a):
        from build123d import Box, Pos, Rot
        body = Pos(*o) * Rot(0, math.degrees(a), 0) * (Pos(0, 0, 2) * C.cylinder(61, 100))
        return body & Pos(o[0], o[1], o[2] - 100 + 52) * Box(200, 200, 200)
    sc.water(wat, name=f"water{lift:.1f}{int(hang)}")
    ring = [o + R @ np.array([RN * math.cos(t), RN * math.sin(t), NECK - 4]) for t in np.linspace(0, 2 * math.pi, 33)]
    top = o + R @ np.array([-RN, 0, NECK - 4])
    if not string:
        tube(sc, ring, balls=[(top, 4.2)], d=d)
        return [kx + [0, 0, 24], top]
    z1 = z1 if z1 is not None else -150.0
    tube(sc, ring, [top, kx + [0, 0, 24], (XS, N["ys"], z1)], balls=[(top, 4.2)], d=d)
    return o


def panel(pic, x, y, w, h, lift=0.0, below=30.0, mm=430.0, **k):
    """the bottle under the table, in its own box; mm: real height shown"""
    pic.under.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.6" fill="#ffffff"/>')
    sc = C.Scene(P)
    o = bottle(sc, lift, z1=400.0, d=6, **k)
    s = h / mm
    mid = (XS - 5, N["ys"], -N["th"] - below + mm / 2)
    fr = pic.scene(sc, LOW, box=(x, y, w, h), crop=(mid, w / s / 2), lw=0.34)
    pic.under.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.6" fill="none" stroke="{C.INK}" stroke-width="0.45"/>')
    fr.o = o
    return fr


def ringed(x, y, r, col=C.INK):
    return "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in (("#ffffff", 1.8), (col, 0.8)))


S = (88.5, 47)                              # a step picture, two to a row
S4 = (88.5, 44)                             # the same on page 4
PW = 27.0                                   # the bottle's panel, at the left
ALL = ["base", "winder", "pin"]


def main_view(pic, sc, at=(-14, 0, 14), half=80.0, left=0.0, view=VIEW):
    return pic.scene(sc, view, box=(left, 0, pic.w - left, pic.h), crop=(at, half))


# ---------------------------------------------------------------- page 1
def hero():
    W, H = 98, 160
    sc, b, w, p = crane()
    wound(sc, HANDLE, 2, z1=-300, d=6, tail=bottle(sc, UP, d=6, string=False))
    pic = C.Picture("hero", "The finished crane, taped to the edge of a table. Its yellow string runs over the nose and down to a bottle with a little water, which hangs "
                    "over a folded towel. A child's hand holds the handle. A round close-up shows the crane: a blue base, a red winder with teeth and handle, a purple pin.",
                    size=(W, H), page=1, kind="cover", state=ALL, shows_answer=False, hides="the hand is on the handle")
    fr = pic.scene(sc, (16, 155), box=(0, 0, W, H), crop=((-104, 0, -352), 292))
    x, y = fr.w(grip(w))
    pic.add(C.hand(x, y, 0.62, 48, "pinch"))
    c = fr.w((-10, 0, 14))
    q = 14.5
    cx, cy, r = 61.6, 86.0, 34.6
    L = math.hypot(cx - c[0], cy - c[1])
    u = ((cx - c[0]) / L, (cy - c[1]) / L)
    pic.add(ringed(c[0], c[1], q), C.leader(c[0] + u[0] * q, c[1] + u[1] * q, cx - u[0] * r, cy - u[1] * r, dot=False))
    s2, b, w, p = crane()
    wound(s2, HANDLE, 2)
    z = pic.zoom(None, (-14, 0, 17), 84, (cx, cy), r, sc=s2, view=VIEW, lw=0.42)
    x, y = z.w(grip(w))
    pic.add(C.hand(x, y, 0.95, 40, "pinch"))
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("base", at=(0, 0, 0))
    w = sc.put("winder", at=(-20, 88, 0), rz=-160)
    p = sc.put("pin_flat", at=(84, 62, 0), rz=150)
    pic = C.Picture("parts", "The three parts: the blue base, the red winder and the purple pin.", size=(79, 70), page=1, kind="bom", state=ALL, new=[], shows_answer=False)
    fr = pic.scene(sc, VIEW, room=(0, 1, 0, 1))
    pic.pointer(fr, 14, 8, "base", (8, -34, 4))
    pic.pointer(fr, 39, 56.5, "winder", w.pt((-14, -14, 5)))
    pic.pointer(fr, 9, 42, "pin", p.pt((14, 0, 6.5)))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_knot():
    sc = C.Scene(P)
    t = 60
    sc.put("winder", at=(0, 0, N["zw"]), rz=-t - N["contact"])
    h = hole(t)
    balls, end = knot(t)
    tube(sc, smooth([h + [0, 0, 1], h + [2, 1, -5], h + [14, 6, -13], h + [30, 8, -17], h + [60, 4, -16]]), end, balls=balls)
    pic = C.Picture("adult-knot", "The winder from above. The string comes up through the small hole and ends in a big double knot on top.", size=(82, 34), page=2, kind="inset",
                    state=["winder"], shows_answer=False, hides="nothing: only the winder")
    fr = pic.scene(sc, VIEW, crop=((10, 0, 22), 50))
    pic.pointer(fr, 21, 7, "big double knot", (h[0] - 0.8, h[1] + 1.6, h[2] + 3.4))
    pic.pointer(fr, 13, 28, "string", h + [16, 8.5, -13])
    return pic


def adult_apart():
    sc = C.Scene(P)
    sc.put("base")
    sc.put("winder", at=(0, 0, N["zw"]), rz=-HANDLE - N["contact"])
    sc.put("pin", at=(0, 0, 0))
    pic = C.Picture("adult-apart", "The base from below. A grown-up's finger presses on the split tail of the pin, which ends level with the underside of the base, and pushes it up.", size=(82, 36), page=2, kind="inset", state=ALL, omitted=["winder"], shows_answer=False,
                    hides="nothing: no string")
    fr = pic.scene(sc, (-52, 155), crop=((-6, 0, 2), 62))
    x, y = fr.w((0, 0, 0.3))
    k = fr.s * 15 / 2.3                                 # a grown-up's fingertip is about 15 mm wide, wider than the 9.8 mm hole
    a = math.radians(38)
    hx, hy = x + 3.9, y + 3.9
    pic.add(C.hand(hx, hy, k, -38, "point", cuff=C.GROWN))
    nx, ny = hx + k * (1.0 * math.cos(a) + 0.55 * math.sin(a)), hy + k * (1.0 * math.sin(a) - 0.55 * math.cos(a))
    pic.add(f'<ellipse cx="{nx:.2f}" cy="{ny:.2f}" rx="{0.95 * k:.2f}" ry="{0.72 * k:.2f}" transform="rotate(38 {nx:.2f} {ny:.2f})" fill="#d9a988" stroke="{C.INK}" stroke-width="0.35"/>')
    pic.pointer(fr, 18, 29, "tail of the pin", next(q for q in ((a, b, 0.3) for a in (3, 2.6, 2, -2, -2.6, 3.2) for b in (1.6, -1.6, 2.2, -2.2)) if fr.shows(q) and fr.w(q)[0] < x))
    return pic


def adult_tie():
    pic = C.Picture("adult-tie", "The bottle stands on the folded towel. The string is tied round its neck, under the cap, and hangs a little loose.", size=(82, 38), page=2, kind="inset", state=[], shows_answer=False,
                    hides="nothing: the bottle stands on the towel")
    sc = C.Scene(P)
    o = bottle(sc, 0, z1=600)
    fr = pic.scene(sc, LOW, crop=((XS, N["ys"], FOOT + 100), 262))
    pic.pointer(fr, 15, 7, "cap on tight", o + [13, 6, 195])
    pic.pointer(fr, 58.5, 17, "tied round the neck", o + [-9, 11.5, NECK - 4])
    pic.pointer(fr, 64, 29, "about 150 ml", o + [-20, 24, 34])
    pic.pointer(fr, 16.5, 30, "folded towel", (XS + 66, N["ys"] - 6, FOOT))
    return pic


def adult_zones():
    sc, b, w, p = crane()
    wound(sc, HANDLE, 2)
    pic = C.Picture("adult-zones", "The crane with three places ringed where fingers, hair, scarves and sleeves stay away: 1 the teeth, 2 the drum, 3 the string. A child's hand holds the handle.", size=(82, 50), page=3, kind="inset", state=ALL, shows_answer=False,
                    hides="a hand is on the handle")
    fr = main_view(pic, sc, (-10, 0, 22), 82)
    x, y = fr.w(grip(w))
    pic.add(C.hand(x, y, 0.95, 40, "pinch"))
    for n, at, X, Y in (("1", (19, 11, N["zd0"]), 16, 44), ("2", (-4, 12.5, N["zd0"] + 5), 50, 45), ("3", (34, N["ys"], 14.5), 11, 9)):
        a, c = fr.w(at)
        d = math.hypot(X - a, Y - c)
        pic.add(ringed(a, c, 2.4, C.INK), C.leader(X, Y, a + (X - a) / d * 2.4, c + (Y - c) / d * 2.4, dot=False), C.badge(X, Y, n))
    return pic


def adult_room():
    sc, b, w, p = crane()
    wound(sc, HANDLE, 2, z1=-300, d=9, tail=bottle(sc, UP, d=9, string=False))
    pic = C.Picture("adult-room", "The whole place from the side: table, crane, bottle low over the towel. A dashed ring on the floor marks the space under and round the bottle: no feet, hands or heads there. The pin is too small to see here.",
                    size=(82, 58), page=3, kind="inset", state=ALL, omitted=["pin"], shows_answer=False, hides="a hand is on the handle")
    fr = pic.scene(sc, (16, 155), box=(0, 0, 82, 58), crop=((-150, 0, -362), 625))
    x, y = fr.w(grip(w))
    pic.add(C.hand(x, y, 0.42, 48, "pinch"))
    ring = [fr.w((XS + 200 * math.cos(t), N["ys"] + 200 * math.sin(t), -N["th"])) for t in np.linspace(0, 2 * math.pi, 61)]
    d = "M" + " ".join(f"{a:.2f},{c:.2f}" for a, c in ring) + "Z"
    pic.under.append(f'<path d="{d}" fill="none" stroke="{C.CORAL}" stroke-width="0.9" stroke-dasharray="2.4 1.5"/>')
    pic.pointer(fr, 63, 45, "keep this clear", (XS - 200, N["ys"], -N["th"]))
    return pic


# ---------------------------------------------------------------- pages 4 and 5: the steps
def step1():
    sc, b, w, p = crane(winder=False, pin=False)
    pic = C.Picture("step-1", "Step 1: the base lies flat at the edge of the table. Its straight front edge is level with the table's edge and only the nose sticks out. Two strips of tape hold the back corners. A grown-up's hand presses the tape down.",
                    size=S4, page=4, kind="build", step=1, state=["base"], new=[("base", 1)], shows_answer=False, hides="nothing: no bottle yet")
    fr = main_view(pic, sc, (-20, 5, 2), 92)
    x, y = fr.w((-79, 62, 0.8))
    pic.add(C.hand(x - 1, y - 1, 0.95, -48, "flat", cuff=C.GROWN))
    pic.arrow(fr, (-6, -50, 0), (47, -50, 0), "base (slides up to the table's edge)", w=1.4, hs=4)
    pic.pointer(fr, 8.6, 39.5, "nose", (56, N["ys"] + 5, 15.0))
    pic.pointer(fr, 31, 39.5, "edges level", (50, 14, 3.4))
    pic.pointer(fr, 78, 9, "tape", (-79, -16, 4.75))
    return pic


def waiting(sc, d, tail=(), z1=-260.0):
    """step 2: the winder lies on the table beside the base; its loose string runs over the table's edge beside the nose"""
    wx, wy, t = WAIT
    w = sc.put("winder", at=(wx, wy, 0), rz=-t)
    o, dz = np.array([wx, wy, 0.0]), -N["zw"]
    h = hole(t, dz) + o
    balls, end = knot(t, dz)
    way = smooth([h + [0, 0, 1], h + [5, -3, -8], h + [15, -9, -15], (37, 46, d / 2 + 0.3), (47, 37, d / 2 + 0.3)])
    over = [(50.5, 36, d / 2 - 0.3), (52 + d / 2, 35, -3), (52 + d / 2, 34, -16)]
    tube(sc, way + [np.array(q, float) for q in over] + (list(tail) or [np.array([52 + d / 2, 30, z1])]), [np.array(q) + o for q in end], balls=[(np.array(c) + o, q * max(1.0, d / 5)) for c, q in balls], d=d)
    return w


def step2():
    pic = C.Picture("step-2", "Step 2, two pictures. Left, the whole place: the bottle stands on the folded towel on the floor, right below the nose of the base, its cap on tight. Right, the crane from nearer: the winder lies on the table beside the base. Its loose string runs over the table's edge beside the nose, not in the groove, and down to the bottle.", size=S4, page=4, kind="build", step=2,
                    state=["base", "winder"], new=[], no_new_parts_reason="the winder only lies ready on the table; step 3 puts it on and counts it", shows_answer=False, hides="the bottle stands on the towel")
    L = 41.0
    s2, b, w, p = crane(winder=False, pin=False)
    waiting(s2, 9, tail=bottle(s2, 0, d=9, string=False))
    pic.under.append(f'<rect x="0" y="0" width="{L}" height="{S4[1]}" fill="#f5f7f9"/>')
    f2 = pic.scene(s2, (16, 155), box=(0, 0, L, S4[1]), crop=((-88, 0, -362), 368))
    pic.pointer(f2, 26.2, 23, "cap on tight", (XS - 14, N["ys"] + 5, FOOT + 195))
    pic.pointer(f2, 30, 33, "towel", (XS - 72, N["ys"] - 20, FOOT))
    pic.arrow(f2, (XS + 62, N["ys"], FOOT + 190), (XS + 62, N["ys"], FOOT + 45), "bottle (down onto the towel)", w=1.3, hs=3.6)
    s3, b, w, p = crane(winder=False, pin=False)
    w = waiting(s3, STR)
    f3 = pic.scene(s3, VIEW, box=(L, 0, 88.5 - L, S4[1]), crop=((8, 38, 8), 74))
    pic.add(f'<path d="M{L},0V{S4[1]}" stroke="{C.INK}" stroke-width="0.45"/>')
    pic.pointer(f3, L + 8, 8, "nose", (56, N["ys"] + 5, 15.0))
    pic.pointer(f3, 78, 39.5, "winder", w.pt((14, -14, N["zd0"] - N["zw"])))
    return pic


def step3():
    sc, b, w, p = crane(base="base_out", pin=False, lift=25)
    slack(sc, HANDLE, 25)
    pic = C.Picture("step-3", "Step 3: a hand pulls the tab of the click arm out, away from the winder. The winder goes straight down onto the post of the base; the loose string hangs from it.", size=S4, page=4, kind="build", step=3, state=["base", "winder"], new=[("winder", 1)],
                    shows_answer=False, hides="nothing: the string hangs loose")
    fr = main_view(pic, sc, (-10, 13, 8), 100)
    tx, ty = fr.w(tab_at(0.95, 15))
    pic.add(C.hand(tx, ty, 0.8, -50, "pinch"))
    pic.arrow(fr, (33, -12, 44), (33, -12, 6), "winder (straight down onto the post)", w=1.4, hs=4)
    pic.pointer(fr, 11, 39.5, "tab", next(q for q in (tab_at(t, z, o) for t in (0.45, 0.4, 0.5, 0.35, 0.55) for z in (11, 9, 13, 7) for o in (1.5, -1.5)) if fr.shows(q)))
    pic.arrow(fr, (37, 36, 15), (37, 64, 15), "tab (pull it out, away from the winder)", w=1.4, hs=3.8)
    pic.pointer(fr, 71, 39.5, "click arm", next(q for q in ((x, N["ya"] + dy, M.AH - 0.01) for x in (-22, -26, -18, -30) for dy in (3, 2, 4, 1, 0)) if fr.shows(q)))
    return pic


def step4():
    sc, b, w, p = crane()
    slack(sc, HANDLE)
    p.move(dz=40)
    pic = C.Picture("step-4", "Step 4: a hand pushes the pin down through the middle of the winder, split end first, until it snaps.", size=S4, page=4, kind="build", step=4, state=ALL, new=[("pin", 1)], shows_answer=False,
                    hides="nothing: the string hangs loose")
    fr = main_view(pic, sc, (-14, 0, 32), 86)
    x, y = fr.w((0, 0, N["zf"] + 40 + 6))
    pic.add(C.hand(x, y, 0.95, 118, "pinch"), C.word(63, 39, "Snap!"))
    c = fr.w((6.0, -5.0, N["zf"]))
    pic.arrow(fr, (c[0] - 5.2, c[1] - 15), (c[0] - 5.2, c[1] - 2.5), "pin (straight down into the winder's bore)", w=1.4, hs=4)
    return pic


def step5():
    sc, b, w, p = crane()
    wound(sc, HANDLE, 0)
    pic = C.Picture("step-5", "Step 5: the string lies in the groove of the nose and is just tight. A hand turns the handle clockwise, the way of the arrow on the base. A close-up shows the string in the groove.",
                    size=S4, page=4, kind="build", step=5, state=ALL, new=[], no_new_parts_reason="nothing is added: the string goes into the groove", shows_answer=False, hides="the bottle still stands on the towel")
    fr = main_view(pic, sc, (-2, 0, 28), 86)
    x, y = fr.w(grip(w))
    turn_arrow(pic, fr)
    pic.add(C.hand(x, y, 0.95, 40, "pinch"))
    pic.zoom(fr, (54, N["ys"], 12), 14, (13.2, 13.2), 11.7, sc=sc, view=(35, 120))
    return pic


def turn_arrow(pic, fr, back=False):
    """round the winder, outside the ring: clockwise from above lifts, anticlockwise lets down"""
    a = (112, 184) if back else (184, 112)
    pic.turn(fr, (0, 0, N["t"] + 54), 52, *a, "winder (" + ("back, by hand" if back else "the way of the arrow") + ")", w=1.5, hs=4.4)


def lifted(n, alt, wraps=2, base="base", **k):
    sc, b, w, p = crane(base=base)
    wound(sc, HANDLE, wraps)
    pic = C.Picture(n, alt, size=S, page=5, kind="try", state=ALL, **k)
    return pic, main_view(pic, sc, (-8, 0, 24), 82, left=PW), w


def step6():
    pic, fr, w = lifted("step-6", "Step 6: one hand presses on the back of the base, the other turns the handle clockwise, the way of the arrow. In the panel the bottle has left the towel and hangs above it.", step=6,
                        shows_answer=False, hides="the hand holds the handle")
    pf = panel(pic, 0.3, 0.3, PW, S[1] - 0.6, lift=UP)
    turn_arrow(pic, fr)
    x, y = fr.w(grip(w))
    pic.add(C.hand(x, y, 0.9, 62, "pinch"))
    x, y = fr.w((-64, 0, N["t"]))
    pic.add(C.hand(x, y, 0.95, 12, "flat"))
    a, c = pf.w((XS, N["ys"], FOOT + UP * 0.62)), pf.w((XS, N["ys"], FOOT + 12))
    pic.arrow(pf, (c[0], c[1]), (a[0], a[1]), "bottle (up from the towel)", w=1.3, hs=3.6)
    return pic


def step7():
    pic, fr, w = lifted("step-7", "Step 7: the hand has let go of the handle and is away from it. In the panel a big question mark stands in front of the bottle: what does it do?", step=7, shows_answer=False,
                        hides="a question mark covers the bottle: nothing shows where it goes")
    pf = panel(pic, 0.3, 0.3, PW, S[1] - 0.6, lift=UP)
    x, y = fr.w(grip(w))
    pic.add(C.hand(x + 13, y + 1, 0.95, 20, "flat"))
    a = pf.w((XS - 6, N["ys"], FOOT + UP + 92))
    pic.add(C.badge(a[0], a[1], "?", r=7.0, size=11))
    return pic


def step8():
    pic, fr, w = lifted("step-8", "Step 8, grown-up only: one hand holds the handle, the other holds the tab of the click arm out. The handle turns back slowly. In the panel the bottle goes down to the towel.", wraps=1, base="base_out", step=8,
                        shows_answer=False, hides="a grown-up lets the bottle down by hand")
    pf = panel(pic, 0.3, 0.3, PW, S[1] - 0.6, lift=UP / 2)
    turn_arrow(pic, fr, back=True)
    x, y = fr.w(grip(w))
    pic.add(C.hand(x, y, 0.95, 50, "pinch", cuff=C.GROWN))
    x, y = fr.w(tab_at(0.9, 15))
    pic.add(C.hand(x, y, 0.9, -60, "pinch", cuff=C.GROWN))
    a, c = pf.w((XS + 62, N["ys"], FOOT + 190)), pf.w((XS + 62, N["ys"], FOOT + 60))
    pic.arrow(pf, a, c, "bottle (down to the towel)", w=1.3, hs=3.6)
    return pic


def guess(k):
    alt = {"a": "Guess A: a long arrow goes from the bottle straight down to the towel.", "b": "Guess B: a chain of short arrows, one below the other, goes down to the towel.", "c": "Guess C: no arrow. The bottle stays at the dashed line."}[k]
    pic = C.Picture("guess-" + k, alt, size=(56, 36), page=5, kind="guess", state=[], shows_answer=False, hides="three guesses, drawn alike")
    sc = C.Scene(P)
    bottle(sc, UP, z1=420.0, d=5)
    fr = pic.scene(sc, LOW, crop=((XS - 60, N["ys"], FOOT + 184), 318))
    x = fr.w((XS - 140, N["ys"], FOOT))[0]
    y0, y1 = fr.w((XS, N["ys"], FOOT + UP))[1], fr.w((XS, N["ys"], FOOT))[1]
    if k == "a":
        pic.add(C.arrow(x, y0 - 12, x, y1, w=2.0, hs=6))
    elif k == "b":
        n = 4
        q = (y1 - y0 + 12) / n
        pic.add(*[C.arrow(x, y0 - 12 + i * q + 0.8, x, y0 - 12 + (i + 1) * q, w=1.4, hs=3.6) for i in range(n)])
    else:
        bx = fr.w((XS, N["ys"], 0))[0]
        pic.add(f'<path d="M{bx - 11:.2f},{y0 + 0.9:.2f}H{x + 6:.2f}" stroke="{C.INK}" stroke-width="1.1" stroke-dasharray="2.6 1.6"/>', C.text(x + 1, y0 - 2, "stays", 4.6))
    return pic


# ---------------------------------------------------------------- page 6
def teeth_view(pic, centre, r, base, turn, half=14.5):
    """a tooth and the click arm, from straight above"""
    sc = C.Scene(P)
    sc.put(base), sc.put("winder", at=(0, 0, N["zw"]), rz=-HANDLE - turn - N["contact"])
    return pic.zoom(None, (-3.5, 21.5, 8), half, centre, r, sc=sc, view=(90, 0))


def answer():
    sc, b, w, p = crane()
    wound(sc, HANDLE, 2)
    pic = C.Picture("answer", "After letting go: nobody touches the crane, and the bottle hangs still over the towel. The string is tight.",
                    size=(88.5, 52), page=6, kind="science", state=ALL, shows_answer=True)
    fr = main_view(pic, sc, (-8, 0, 24), 82, left=PW)
    pf = panel(pic, 0.3, 0.3, PW, 51.4, lift=UP)
    pic.pointer(pf, 13.8, 35, "hangs still", (XS - 10, N["ys"] + 20, FOOT + UP + 14))
    return pic


def science():
    pic = C.Picture("science", "The click arm and the teeth from above, twice. Left: the winder turns the way of the arrow, and the gentle side of a tooth pushes the click arm out. Right: the string pulls the winder back, and the steep side of a tooth stands against the click arm.",
                    size=(81, 46), page=6, kind="science", state=["base", "winder"], drawn=["base", "winder"], shows_answer=True)
    r = 18.0
    z1 = teeth_view(pic, (20, 20), r, "base_ride", 20)
    z2 = teeth_view(pic, (61, 20), r, "base", 0)
    pic.turn(z1, (0, 0, 10), 18.2, 116, 84, "winder (the way of the arrow)", w=1.5, hs=4.2)
    pic.turn(z2, (0, 0, 10), 16.0, 60, 92, "winder (pulled back by the string)", w=1.5, hs=4.2)
    pic.add(C.leader(40.5, 4.6, *z1.w((-3, 26.6, 9.8))), C.leader(40.5, 4.6, *z2.w((-4, 25, 9.8))), C.boxed(40.5, 4.6, "click arm"))
    a, b = math.radians(76), math.radians(80)
    pic.add(C.leader(40.5, 36, *z1.w((20.6 * math.cos(a), 20.6 * math.sin(a), 9.8))), C.leader(40.5, 36, *z2.w((22.6 * math.cos(b), 22.6 * math.sin(b), 9.8))), C.boxed(40.5, 36, "tooth"))
    pic.add(C.text(20, 43.4, "turning: free"), C.text(61, 43.4, "let go: stop"))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-knot": adult_knot, "adult-apart": adult_apart, "adult-tie": adult_tie, "adult-zones": adult_zones, "adult-room": adult_room,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5, "step-6": step6, "step-7": step7, "step-8": step8,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "answer": answer, "science": science}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
