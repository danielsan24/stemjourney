#!/usr/bin/env python3
"""The pictures of the card MS+2 "The Overflow Can Detective", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/MS+2/illustrations/make_figs.py [name ...]
World frame of the CAD: z = 0 is the tray, the can's middle at x = y = 0, the spout points to +x.
The mesh is the printed one (upside down), turned over with the CAD's own numbers. Household things (stone, spoons, bands, string,
pots, jug, scale, tray) are plain solids to scale. No picture before page 6 shows a reading or the water a thing pushed out.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (16, -14)                          # the one viewpoint of the hero and every step: from the front, a little from above
CUTV = (12, 0)                            # the cut-open can is seen square on its cut
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("MS+2")
M = P.cad("experiments/MS+2/cad/ms_plus_2.py")
P.features("experiments/MS+2/cad/features.json")
N = P.num("nums", lambda: dict(high=M.HIGH, level=M._line(M.R, M.WEIR_Z, M.TIP_FLOOR_Z), nose=M.NOSE_Z, tip=M.TIP_X, nl=M.NOSE_L, foot=M.FOOT_R, ring=M.FOOT_RING,
                               pot=M.POT_X, stone=M.STONE_REST_Z, spoons=M.APEX_Z + M.SPOON_LIFT, ro=M.RO, bore=M.R))
NOSE = (N["tip"] - N["nl"] / 2, 0, N["nose"])
POT_D, POT_H, POT_B = 90.0, 85.0, 60.0    # an ordinary yoghurt pot
STONE, STEEL, BAND, STRING, TRAY = "#9a948c", "#c3ccd6", "#e0564a", "#a8743c", "#b9d8c2"
CAN, POT, POT2, JUG, SCALE = C.SUN, "#f6f1f7", "#d9c7e6", C.GLASS, "#5d6673"
SA, SB, SC_ = 19.0, 17.0, 30.0            # half the stone: 38 x 34 x 60 mm
SPOON = 126.0
BAND_Z = 82.0                             # the band sits on the handles just below the bowls


# ---------------------------------------------------------------- household solids
class V:
    def __init__(self, p):
        self.X, self.Y, self.Z = map(float, p)


class Mesh:
    def __init__(self, v, f):
        self.v, self.f = v, f

    def tessellate(self, tol, ang):
        return [V(p) for p in self.v], self.f


def tube(pts, r, closed=False, n=18, step=8):
    """a round thread along a smooth path"""
    q = [np.array(p, float) for p in pts]
    m, path = len(q), []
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
    v, f = [], []
    for i in range(k):
        u = u - tan[i] * (u @ tan[i])
        u /= np.linalg.norm(u)
        w = np.cross(tan[i], u)
        v += [path[i] + r * (math.cos(2 * math.pi * j / n) * u + math.sin(2 * math.pi * j / n) * w) for j in range(n)]
    shift = min(range(n), key=lambda s: np.linalg.norm(v[(k - 1) * n] - v[s])) if closed else 0
    for i in range(k if closed else k - 1):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            i2, s = (i + 1) % k, shift if i == k - 1 else 0
            c, d = i2 * n + (j + s) % n, i2 * n + (j + 1 + s) % n
            f += [(a, b, d), (a, d, c)]
    if not closed:
        for ring, rev in ((0, True), (k - 1, False)):
            for j in range(1, n - 1):
                t = (ring * n, ring * n + j, ring * n + j + 1)
                f.append(t[::-1] if rev else t)
    return Mesh(v, f)


def stone_r(d, k=1.0):
    """a point of the stone's skin in direction d (its low end at z = 0): an egg with soft bumps"""
    x, y, z = d
    b = 1 + 0.035 * math.sin(2.1 * x + 1.3 * z + 0.6) + 0.03 * math.sin(2.7 * z - 1.9 * x)
    t = 1 - 0.10 * z                      # a little thinner at the top
    return (SA * x * b * t + (k - 1) * SA * x, SB * y * b * t + (k - 1) * SA * y, SC_ + SC_ * z + (k - 1) * SA * z)


def ball(fn, nu=36, nv=20):
    v = [fn((0, 0, -1))]
    for i in range(1, nv):
        a = math.pi * i / nv
        v += [fn((math.sin(a) * math.cos(2 * math.pi * j / nu), math.sin(a) * math.sin(2 * math.pi * j / nu), -math.cos(a))) for j in range(nu)]
    v.append(fn((0, 0, 1)))
    f, q = [], lambda i, j: 1 + (i - 1) * nu + j % nu
    for j in range(nu):
        f.append((0, q(1, j + 1), q(1, j)))
        f.append((len(v) - 1, q(nv - 1, j), q(nv - 1, j + 1)))
        for i in range(1, nv - 1):
            f += [(q(i, j), q(i, j + 1), q(i + 1, j + 1)), (q(i, j), q(i + 1, j + 1), q(i + 1, j))]
    return Mesh([np.array(p) for p in v], f)


def ring(plane, k=1.05, n=20):
    a = [2 * math.pi * i / n for i in range(n)]
    d = [(math.cos(t), 0, math.sin(t)) if plane == "xz" else (0, math.cos(t), math.sin(t)) for t in a]
    if plane == "side":                   # an upright ring turned towards the front
        d = [(0.5 * math.cos(t), -0.866 * math.cos(t), math.sin(t)) for t in a]
    return tube([stone_r(p, k) for p in d], 1.3, closed=True, step=3)


def spoon():
    """a small steel spoon standing on its handle's end: length along z, its hollow side to -y"""
    a, b, d, t = 21.0, 14.0, 6.5, 1.3     # half length, half width and depth of the bowl; thickness
    zc, nu, nr = SPOON - a, 40, 8
    v, f = [], []

    def skin(a, b, d, back):
        i0 = len(v)
        v.append((0, d, zc))
        for i in range(1, nr + 1):
            r = math.sin(math.pi / 2 * i / nr)
            for j in range(nu):
                q = 2 * math.pi * j / nu
                v.append((b * r * math.cos(q), d * math.sqrt(max(0.0, 1 - r * r)), zc + a * r * math.sin(q)))
        at = lambda i, j: i0 + 1 + (i - 1) * nu + j % nu
        tri = []
        for j in range(nu):
            tri.append((i0, at(1, j), at(1, j + 1)))
            for i in range(1, nr):
                tri += [(at(i, j), at(i + 1, j), at(i + 1, j + 1)), (at(i, j), at(i + 1, j + 1), at(i, j + 1))]
        f.extend(tri if not back else [q[::-1] for q in tri])
        return at
    ins, out = skin(a - t, b - t, d, False), skin(a, b, d + t, True)
    for j in range(nu):
        f.extend([(ins(nr, j), out(nr, j), out(nr, j + 1)), (ins(nr, j), out(nr, j + 1), ins(nr, j + 1))])
    prof = [(0, 5.0), (1.2, 6.0), (10, 6.2), (60, 3.2), (zc - a + 1.6, 3.4)]
    i0, y0, y1 = len(v), 0.2, 2.2
    for z, w in prof:
        v.extend([(-w, y0, z), (w, y0, z), (w, y1, z), (-w, y1, z)])
    q4 = lambda a, b, c, d: f.extend([(a, b, c), (a, c, d)])
    for i in range(len(prof) - 1):
        for k in range(4):
            q4(i0 + 4 * i + k, i0 + 4 * i + (k + 1) % 4, i0 + 4 * i + 4 + (k + 1) % 4, i0 + 4 * i + 4 + k)
    q4(i0 + 3, i0 + 2, i0 + 1, i0)
    m = i0 + 4 * (len(prof) - 1)
    q4(m, m + 1, m + 2, m + 3)
    return Mesh([np.array(p, float) for p in v], f)


def jug():
    from build123d import Align, Box, Pos, Rot
    c = C.cup(88, 112, 2.2, d_bottom=74)
    lip = C.turned([(0, 0), (12, 25), (9.8, 25), (0, 4.6)])
    out = Pos(42, 0, 87) * lip
    return c + (out - Pos(0, 0, 60) * C.cylinder(83, 80)) - Pos(42, 0, 87.05) * C.turned([(0, 4.6), (9.8, 25.1), (0, 25.1)])


def jug_handle():
    return tube([(-41, 0, 98), (-58, 0, 101), (-70, 0, 88), (-70, 0, 54), (-58, 0, 34), (-38, 0, 28)], 5)


JT, JS = 62.0, 1.0                        # the jug's tilt while it pours


def jug_water(tilt=JT, ml=None):
    """water in the jug turned by `tilt` about y: up to the level of the lip"""
    from build123d import Align, Box, Pos, Rot
    inside = C.turned([(0, 2.4), (34.8, 2.4), (41.7, 111.9), (0, 111.9)])
    a = math.radians(tilt)
    lipz = -math.sin(a) * 41.6 + math.cos(a) * 105
    low = Rot(0, tilt, 0) * inside
    return low & (Pos(0, 0, lipz) * Box(600, 600, 600, align=(Align.CENTER, Align.CENTER, Align.MAX)))


def tray_shape(x, y, h=16.0, w=3.0):
    from build123d import Align, Box, Pos
    al = (Align.CENTER, Align.CENTER, Align.MIN)
    return Pos(0, 0, -w) * (Box(x, y, h + w, align=al) - Pos(0, 0, w) * Box(x - 2 * w, y - 2 * w, h + w, align=al))


def water_back():
    """a thin skin inside the back half of the can, so that the water looks blue and not green"""
    from build123d import Box, Pos
    r = N["bore"] - 0.25
    w = C.turned([(0.6, 4.6), (r, M.CONE_TOP + 0.3), (r, N["level"] - 0.3), (r - 0.8, N["level"] - 0.3), (r - 0.8, M.CONE_TOP + 1.2), (0.6, 5.8)])
    return w & (Pos(0, 100.3, 100) * Box(200, 200, 400))


def scale_body():
    from build123d import Align, Axis, Box, Pos, chamfer, fillet
    b = C.block(170, 190, 22)
    return fillet(b.edges().filter_by(Axis.Z), 14)


P.add("can", lambda: M.as_printed(M.can()), CAN)
P.add("water", lambda: M.water_solid(), C.WATER, id=None)
P.add("back", lambda: water_back(), "#d6ebf8", id=None)       # pale ground behind the see-through water of the cut-open can
P.add("stone", ball(stone_r), STONE, id=None)
P.add("waterstone", ball(stone_r), C.WATER, id=None)
P.add("bandx", ring("xz"), BAND, id=None)
P.add("bandy", ring("side"), BAND, id=None)
P.add("spoon", spoon(), STEEL, id=None)
P.add("bundle", tube([(8.5 * math.cos(t), 1.8 + 9.5 * math.sin(t), 0) for t in [2 * math.pi * i / 12 for i in range(12)]], 2.2, closed=True, step=4), BAND, id=None)
P.add("knot", lambda: C.turned([(0, -2.6), (2.4, -1.4), (2.4, 1.4), (0, 2.6)]), "#7d5228", id=None)
P.add("pot", lambda: C.cup(POT_D, POT_H, 1.4, d_bottom=POT_B), POT, id=None, label="weighed pot")
P.add("pot2", lambda: C.cup(POT_D, POT_H, 1.4, d_bottom=POT_B), POT2, id=None, label="other pot")
P.add("tray", lambda: tray_shape(300, 210), TRAY, id=None)
P.add("table", lambda: C.block(1400, 900, 12), "#ead7b2", id=None)
P.add("scale", scale_body, SCALE, id=None)
P.add("plate", lambda: C.cylinder(150, 5), "#e6eaef", id=None)
P.add("jug", jug, JUG, id=None)
P.add("handle", jug_handle(), JUG, id=None)
P.add("jugwater", lambda: jug_water(), C.WATER, id=None)
P.add("marker", lambda: C.turned([(0, 0), (1.6, 3), (3, 9), (6, 12), (6, 110), (0, 110)]), C.PLUM, id=None)
P.add("strip", lambda: C.block(26, 16, 0.8), "#8fb9dd", id=None)


# ---------------------------------------------------------------- the things, posed with the CAD's own numbers
def can(sc, **k):
    return sc.put("can", at=(0, 0, N["high"]), tilt=[("x", 180)], **k)


def string(sc, name, a, b, sway=0.0):
    m = [(a[i] + b[i]) / 2 for i in range(3)]
    P.add(name, tube([a, (m[0] + sway, m[1], m[2]), b], 1.2), STRING, id=None)
    sc.put(name, cut=False)


def stone(sc, at, top, tag, tilt=(), hang=True, rz=0.0):
    """the stone with its two bands; its string goes up to the world point `top`"""
    s = sc.put("stone", at=at, rz=rz, tilt=tilt, cut=False)
    sc.put("bandx", at=at, rz=rz, tilt=tilt, cut=False); sc.put("bandy", at=at, rz=rz, tilt=tilt, cut=False)
    k = s.pt((0, 0, 2 * SC_ + 2.0))
    sc.put("knot", at=k, cut=False)
    if hang:
        string(sc, "st" + tag, k, top)
    return s


def spoons(sc, at, top, tag, tilt=(), hang=True):
    """three spoons, handles down, fanned a little about the band"""
    base = C.Scene(P)
    h = base.put("spoon", at=at, tilt=tilt)
    for i, (fan, dy, up) in enumerate(((0, -5.0, 0), (-4.5, 0.6, 4.5), (4.5, 6.2, 9))):
        a = math.radians(fan)
        own = (-BAND_Z * math.sin(a), dy, BAND_Z - BAND_Z * math.cos(a) + up)
        sc.put("spoon", at=h.pt(own), tilt=[("y", fan)] + list(tilt), cut=False)
    sc.put("bundle", at=h.pt((0, 0, BAND_Z)), tilt=tilt, cut=False)
    k = h.pt((0, 13.5, BAND_Z + 1))
    sc.put("knot", at=k, cut=False)
    if hang:
        P.add("sp" + tag, tube([k, h.pt((4, 17.5, BAND_Z + 26)), h.pt((3, 11, SPOON + 14)), top], 1.2), STRING, id=None)
        sc.put("sp" + tag, cut=False)
    return h


def ground(sc, tape=True, table=True):
    if table:
        sc.put("table", at=(0, 100, -15.2))
    sc.put("tray", at=(35, 0, 0))
    c = can(sc)
    if tape:
        for y in (-1, 1):
            tapes(sc, y)
    return c


def tapes(sc, y):
    """one strip from the foot's sloping skirt down to the tray, on the side away from the spout"""
    r, z = N["foot"], N["ring"]
    a = math.atan2(y * 0.866, -0.5) if y > 0 else math.atan2(-0.866, -0.5)
    c, s = math.cos(a), math.sin(a)
    w = 8.0
    k = (r - N["ro"]) / (30.0 - z)
    prof = [(r - k * 13 + 0.7, z + 13.5), (r + 0.7, z + 0.4), (r + 0.9, 0.7), (r + 16, 0.7)]
    v, f = [], []
    for u, h in prof:
        for q in (-w, w):
            v.append((u * c - q * s, u * s + q * c, h))
    for u, h in prof:
        for q in (-w, w):
            v.append(((u - 0.5) * c - q * s, (u - 0.5) * s + q * c, h - 0.6))
    m = len(prof) * 2
    for i in range(len(prof) - 1):
        a0, b0, c0, d0 = 2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3
        f += [(a0, c0, d0), (a0, d0, b0), (m + a0, m + d0, m + c0), (m + a0, m + b0, m + d0), (a0, m + c0, c0), (a0, m + a0, m + c0), (b0, d0, m + d0), (b0, m + d0, m + b0)]
    n = "tape" + ("b" if y > 0 else "f")
    P.add(n, Mesh([np.array(p) for p in v], f), "#8fb9dd", id=None)
    sc.put(n, cut=False)


def weigh(sc, at=(0, 0, 0)):
    x, y, z = at
    sc.put("scale", at=at)
    sc.put("plate", at=(x, y + 14, z + 22))
    return (x, y + 14, z + 27)


def display(pic, fr, at, s="? g"):
    x, y = fr.w((at[0], at[1] - 95, at[2] + 11))
    w, h = 62 * fr.s, max(15 * fr.s, 5.2)
    pic.add(f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#dff0dc" stroke="{C.INK}" stroke-width="0.4"/>', C.text(x, y + 1.45, s, weight=800))


def drop(x, y, s=1.0):
    return (f'<path d="M{x:.2f},{y:.2f}c{0.5 * s:.2f},{1.0 * s:.2f} {1.1 * s:.2f},{1.6 * s:.2f} {1.1 * s:.2f},{2.4 * s:.2f}a{1.1 * s:.2f},{1.1 * s:.2f} 0 1 1 {-2.2 * s:.2f},0'
            f'c0,{-0.8 * s:.2f} {0.6 * s:.2f},{-1.4 * s:.2f} {1.1 * s:.2f},{-2.4 * s:.2f}Z" fill="{C.WATER}" stroke="{C.WATER_LINE}" stroke-width="0.3"/>')


def drops(pic, fr, zs=(130, 112, 96), s=1.2):
    for z in zs:
        x, y = fr.w((NOSE[0], 0, z))
        pic.add(drop(x, y, s))


def pour(sc, lip):
    """the jug pours at the world point `lip` (its lip), from the left"""
    a = math.radians(JT)
    l = (math.cos(a) * 52 + math.sin(a) * 111, 0, -math.sin(a) * 52 + math.cos(a) * 111)
    at = tuple(lip[i] - l[i] for i in range(3))
    for n in ("jug", "handle"):
        sc.put(n, at=at, tilt=[("y", JT)], see=n == "jug", cut=False)
    sc.put("jugwater", at=at, water=True, cut=False)
    z0, z1 = 0.0, lip[2] - N["level"]
    P.add("stream", tube([(lip[0] - 1, 0, lip[2] - 1), (lip[0] + 4, 0, lip[2] - 8), (lip[0] + 6, 0, lip[2] - 24), (lip[0] + 6.5, 0, N["level"] - 1)], 2.6), C.WATER, id=None)
    sc.put("stream", cut=False)
    return at


ST = ["can"]
S = (57.3, 65)                            # a step picture on page 4
T = {5: (46, 45), 6: (74, 45), 7: (52, 45), 8: (56, 45), 9: (68, 45), 10: (48, 45)}     # the step pictures of page 5


# ---------------------------------------------------------------- page 1
def hero():
    sc = C.Scene(P)
    ground(sc)
    sc.put("pot", at=(N["pot"], 0, 0))
    stone(sc, (-30, 0, 214), (-30, 0, 330), "h")
    spoons(sc, (84, 0, 192), (84, 0, 350), "h")
    pic = C.Picture("hero", "The finished set-up. A tall yellow can stands in a green tray, its foot taped down. A spout at its rim drips into a white pot. Above it a child's hand holds a stone on a string, "
                    "and a grown-up's hand holds a bundle of three steel spoons on a string.", size=(98, 175), page=1, kind="cover", state=ST, shows_answer=False, hides="no reading and no water in sight")
    fr = pic.scene(sc, VIEW, crop=((32, 0, 155), 142))
    drops(pic, fr, (128, 106), 1.6)
    h, g = fr.w((-30, 0, 322)), fr.w((84, 0, 344))
    pic.add(C.hand(h[0], h[1], 1.5, 160, "pinch"), C.hand(g[0], g[1], 1.5, 20, "pinch", cuff=C.GROWN))
    for x, y, s, w in ((13, 62, "stone", (-46, -10, 236)), (84, 71, "3 spoons", (87, -3, 224)), (12, 97, "can", (-23, -12, 105)), (84, 84, "spout", (56, -9, 164)), (84, 95, "drip nose", (NOSE[0], -1.4, NOSE[2] + 5)),
                       (87, 113, "pot", (100, -24, 50)), (12, 122, "tape", (-29, -48.5, 2)), (30, 161, "tray", (-60, -104.6, 6))):
        pic.pointer(fr, x, y, s, w if s != "tape" else fr.w(w))
    return pic


def parts():
    a = C.Scene(P)
    can(a)
    pic = C.Picture("parts", "The one printed part, the yellow can: a tall tube with a wide foot. At its rim is a notch that opens into a spout, with a small drip nose under its end.",
                    size=(79, 74), page=1, kind="bom", state=ST, shows_answer=False)
    fr = pic.scene(a, (24, -20), box=(2, 4, 45, 66))
    pic.add(C.boxed(64, 6.5, "can ×1"))
    zf = pic.zoom(None, (42, 0, 157), 29, (59.5, 41), 18, sc=a, view=(42, 66), ring=False)
    pic.pointer(zf, 50, 19.5, "notch", (24.2, 0, 155.8))
    pic.pointer(zf, 70.5, 21.5, "spout", (46, 2.5, 153.5))
    pic.pointer(zf, 62, 65.5, "drip nose", (N["tip"], 0, NOSE[2] + 3))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_tie():
    pic = C.Picture("adult-tie", "Left: the stone with two rubber bands round it, crosswise, and a string tied to them at the top. Right: three spoons in a bundle. A rubber band is wound round the handles just below the bowls, and a string is tied to it.",
                    size=(82, 48), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only the things and their strings")
    a, b = C.Scene(P), C.Scene(P)
    stone(a, (0, 0, 0), (2, 0, 96), "t")
    spoons(b, (0, 0, 0), (0, 4, 160), "t")
    fa = pic.scene(a, (8, 0), region=(-36, -6, 36, 84), box=(2, 5, 36, 41))
    fb = pic.scene(b, (8, 0), region=(-46, -4, 46, 146), box=(46, 1.5, 34, 45))
    pic.pointer(fa, 10.5, 9, "string", (0.4, -1, 76))
    pic.pointer(fa, 41, 35, "2 bands", fa.w(tuple(stone_r((0.5 * math.cos(-0.6), -0.866 * math.cos(-0.6), math.sin(-0.6)), 1.09))))
    pic.pointer(fb, 48, 25, "band", (-8, -4.6, BAND_Z))
    pic.pointer(fb, 48, 43, "handles", (-2, -5, 30))
    return pic


def cutaway(sc, level=None):
    sc.cut((0, 0, 0), (0, -1, 0))
    can(sc)
    if level:
        sc.put("back", cut=False)
        sc.put(level, water=True)


def levelline(pic, fr, x0, x1, s=None, tx=None, anchor="middle"):
    a, b = fr.w((x0, 0, N["level"])), fr.w((x1, 0, N["level"]))
    pic.add(f'<path d="M{a[0]:.2f},{a[1]:.2f}H{b[0]:.2f}" stroke="{C.CORAL}" stroke-width="0.7" stroke-dasharray="1.8 1.2"/>')
    if s:
        pic.add(C.text(tx or a[0] - 1, a[1] + 1.4, s, anchor=anchor))


def adult_fit():
    pic = C.Picture("adult-fit", "The dry can, drawn cut open, twice. Left: the stone stands on the bottom. Right: the three spoons stand in it, handles down. Both stay below the dashed line at the notch.",
                    size=(82, 51), page=2, kind="inset", state=ST, shows_answer=False, hides="the can is dry: no water")
    for i, x in enumerate((2, 42)):
        sc = C.Scene(P)
        cutaway(sc)
        (stone if i == 0 else spoons)(sc, (0, 0, N["stone"] if i == 0 else N["spoons"]), (0, 0, 196), f"f{i}")
        fr = pic.scene(sc, CUTV, region=(-52, -14, 70, 185), box=(x, 1.5, 38, 48))
        levelline(pic, fr, -36, 72)
        fr0 = fr if i == 0 else fr0
    pic.pointer(fr0, 33, 28, "notch", fr0.w((24.6, 0, N["level"] - 0.3)))
    return pic


def adult_setup():
    sc = C.Scene(P)
    ground(sc)
    sc.put("pot", at=(N["pot"], 0, 0))
    weigh(sc, (300, 0, -15))
    pic = C.Picture("adult-setup", "The can stands in the tray. Two strips of tape hold its foot on the side away from the spout. A pot stands under the nose, close to the foot. The scale stands beside the tray on a dry place.",
                    size=(82, 70), page=3, kind="inset", state=ST, shows_answer=False, hides="nothing: empty can, empty pot")
    fr = pic.scene(sc, (24, -14), crop=((132, 0, 62), 268))
    display(pic, fr, (300, 0, -15), "0 g")
    pic.pointer(fr, 12, 9, "can", (-24, -10, 120))
    pic.pointer(fr, 11, 55, "2 strips", (-31, -54, 1.4))
    pic.pointer(fr, 35, 9, "spout", (50, -9.5, 166))
    pic.pointer(fr, 42, 20, "nose", (NOSE[0], -1.4, NOSE[2] + 4))
    pic.pointer(fr, 48, 31, "pot", (98, -26, 55))
    pic.pointer(fr, 37, 56, "tray", (90, -104.6, 6))
    pic.pointer(fr, 68, 24, "scale", (300, 20, 12))
    return pic


# ---------------------------------------------------------------- page 4
def step1():
    pic = C.Picture("step-1", "Step 1: the dry stone with its bands and string lies on the scale. Below, the three dry spoons lie on the scale. Both displays show a question mark.",
                    size=S, page=4, kind="build", step=1, state=ST, omitted=ST, no_new_parts_reason="only home things on this step", shows_answer=False, hides="'?' on the scale")
    for i in range(2):
        sc = C.Scene(P)
        at = weigh(sc)
        if i == 0:
            stone(sc, (at[0] - 30, at[1], at[2] + SB + 2), (0, 0, 0), "1", tilt=[("y", 90)], hang=False, rz=-90)
            P.add("s1a", tube([(31, 14, 47), (52, 10, 34), (62, -14, 28.4), (36, -34, 28.4), (4, -40, 28.4), (-24, -32, 28.4)], 1.4), STRING, id=None)
            sc.put("s1a")
        else:
            spoons(sc, (at[0] - 62, at[1] - 16, at[2] + 8), (0, 0, 0), "1", tilt=[("x", 90), ("z", 90)], hang=False)
            P.add("s1b", tube([(21, -2, 44), (36, -28, 32), (24, -46, 28.4), (-4, -50, 28.4), (-30, -42, 28.4)], 1.4), STRING, id=None)
            sc.put("s1b")
        y0 = 1.0 + i * 31.6
        fr = pic.scene(sc, (30, 0), region=(-98, -58, 98, 80), box=(3, y0, 51.3, 31.4))
        display(pic, fr, (0, 0, 0))
        if i == 0:
            pic.arrow(fr, (52, y0 + 3), sc.get("stone").pt((6, 4, 58)), "stone (onto the scale)", w=1.4, hs=4)
        else:
            pic.arrow(fr, (53.5, y0 + 1.6), sc.get("spoon", 2).pt((0, -4, 112)), "3 spoons (onto the scale)", w=1.4, hs=4)
        pic.add(C.boxed(9.5 if i == 0 else 13, y0 + 4.2, "stone" if i == 0 else "3 spoons"))
    pic.add(f'<path d="M3,32.6H54.3" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.4 1.2"/>')
    return pic


def potlabel(pic, fr, x, s="? g", h=46, size=4.6, z=0.0):
    p = fr.w((x, -POT_B / 2 - 8, h + z))
    pic.add(C.text(p[0], p[1] + size * 0.36, s, size, weight=800))


def step2():
    sc = C.Scene(P)
    at = weigh(sc)
    sc.put("pot", at=at)
    sc.put("marker", at=(18, -26, at[2] + 44), tilt=[("y", 62), ("z", -24)])
    pic = C.Picture("step-2", "Step 2: one empty, dry pot stands on the scale. A marker writes the pot's weight on its side. Both show a question mark.",
                    size=S, page=4, kind="build", step=2, state=ST, omitted=ST, no_new_parts_reason="only home things on this step", shows_answer=False, hides="'?' on the scale and on the pot")
    fr = pic.scene(sc, (22, 0), crop=((6, 0, 49), 100))
    display(pic, fr, (0, 0, 0))
    potlabel(pic, fr, -8, h=48, size=5, z=at[2])
    m = fr.w(sc.get("marker").pt((0, 0, 62)))
    pic.add(C.hand(m[0], m[1], 1.25, 14, "pinch"), C.boxed(28.6, 60.4, "empty, dry pot"))
    pic.arrow(fr, (fr.w((0, 0, 0))[0], 2.2), (0, 0, at[2] + 88), "pot (onto the scale)", w=1.5, hs=4.2)
    return pic


def filling(name, step, alt, page, stone_out=False, **k):
    sc = C.Scene(P)
    ground(sc)
    sc.put("pot2", at=(N["pot"], 0, 0))
    at = pour(sc, (-14, 0, 196))
    if stone_out:
        stone(sc, (-108, 32, SB + 2), (0, 0, 0), "8", tilt=[("y", 90), ("z", 8)], hang=False, rz=-90)
        kn = sc.get("knot").pt((0, 0, 0))
        P.add("s8", tube([kn, (kn[0] - 6, kn[1] - 16, 9), (kn[0] - 14, kn[1] - 36, 1.8), (-76, -12, 1.8), (-92, -10, 1.8), (-106, -18, 1.8)], 1.5), STRING, id=None)
        sc.put("s8", cut=False)
    pic = C.Picture(name, alt, size=S if page == 4 else T[8], page=page, kind="build" if page == 4 else "try", step=step, state=ST, shows_answer=False, **k)
    c, w = ((2, 0, 116), 128) if page == 4 else ((-10, 0, 116), 159)
    fr = pic.scene(sc, VIEW, crop=(c, w))
    for u, w, g, cuff in ((-50, 30, 215, C.CHILD), (47, 62, 128, C.GROWN)):        # the child pours, the grown-up steadies the jug
        a = math.radians(JT)
        h = fr.w((at[0] + math.cos(a) * u + math.sin(a) * w, 0, at[2] - math.sin(a) * u + math.cos(a) * w))
        pic.add(C.hand(h[0], h[1], 0.9, g, "flat", cuff=cuff))
    pic.arrow(fr, (NOSE[0] + 24, 0, 134), (NOSE[0] + 24, 0, POT_H - 6), "other pot (water runs in)", w=1.4, hs=4)
    return pic, fr, sc, at


def step3():
    pic, fr, sc, at = filling("step-3", 3, "Step 3: the child pours water from the jug into the can; a grown-up's hand steadies the jug. Water runs out of the spout and falls from the nose into the other pot. A close-up of the can, cut open, shows the water level with the bottom of the notch.",
                              4, new=[("can", 1)], hides="the can is full, nothing is in it yet")
    pic.chips_at = "right"
    drops(pic, fr, (128, 106), 1.3)
    z = C.Scene(P)
    cutaway(z, "water")
    zf = pic.zoom(None, (30, 0, 152), 25, (14.6, 49.4), 13, sc=z, view=CUTV, ring=False)
    levelline(pic, zf, 6, 26)
    pic.add(C.boxed(11.5, 57.6, "full"))
    pic.pointer(fr, 45, 60, "other pot", (N["pot"] + 6, -33, 22))
    return pic


def guess(letter, alt):
    pic = C.Picture("guess-" + letter, alt, size=(57.3, 30), page=4, kind="guess", state=[], shows_answer=False, hides="three guesses, drawn with the same care")
    def st(box):
        sc = C.Scene(P)
        stone(sc, (0, 0, 0), (0, 0, 80), "g", hang=False)
        return pic.scene(sc, (8, 0), region=(-34, -6, 34, 72), box=box)

    def sp(box):
        sc = C.Scene(P)
        spoons(sc, (0, 0, 0), (0, 0, 0), "g", hang=False)
        return pic.scene(sc, (8, 0), region=(-30, -2, 30, 134), box=box)
    if letter == "a":
        st((13, 2, 31, 27))
    elif letter == "b":
        sp((13, 2, 31, 27))
    else:
        st((3, 4.5, 22, 22)); sp((33, 2, 20, 27))
        pic.add(C.text(29, 18.5, "=", 9, weight=900))
    return pic


# ---------------------------------------------------------------- page 5
def step5():
    sc = C.Scene(P)
    ground(sc)
    sc.put("water", water=True)
    sc.put("pot", at=(N["pot"], 0, 0))
    pic = C.Picture("step-5", "Step 5: the weighed, dry pot stands under the nose of the can, close to the foot. An arrow shows that it came from the side.",
                    size=T[5], page=5, kind="try", step=5, state=ST, no_new_parts_reason="the can stands since step 3", shows_answer=False, hides="the weighed pot is empty")
    fr = pic.scene(sc, VIEW, crop=((58, 0, 86), 120))
    potlabel(pic, fr, N["pot"])
    pic.arrow(fr, (156, 0, 30), (111, 0, 30), "weighed pot (under the nose)", w=1.5, hs=4.2)
    pic.add(C.boxed(30.5, 41.2, "weighed pot"))
    return pic


def sinking(name, step, alt, **k):
    sc = C.Scene(P)
    cutaway(sc, "water")
    sc.put("tray", at=(35, 0, 0), cut=False); sc.put("table", at=(0, 100, -15.2), cut=False)
    sc.put("pot", at=(N["pot"], 0, 0), cut=False)
    top = (0, 0, 226)
    # the spoons stand behind the cut plane, all three under the see-through water
    (stone if step == 6 else spoons)(sc, (0, 0, N["stone"]) if step == 6 else (0, 5.3, N["spoons"]), top, f"s{step}")
    pic = C.Picture(name, alt, size=T[step], page=5, kind="try", step=step, state=ST, no_new_parts_reason="the can stands since step 3", shows_answer=False, **k)
    fr = pic.scene(sc, CUTV, crop=((22, 0, 109), 203 if step == 6 else 187))
    potlabel(pic, fr, N["pot"], h=44)
    drops(pic, fr, (128, 106), 1.3)
    h = fr.w((0, 0, 216))
    pic.add(C.hand(h[0], h[1], 1.05, 14, "pinch"))
    pic.arrow(fr, (-70, 0, 196), (-70, 0, 136), (-70, 0, 136) and "can (the thing goes down)", w=1.5, hs=4.2)
    pic.add(C.text(fr.w((-70, 0, 205))[0], fr.w((-70, 0, 204))[1], "1 2 3 4 5"))
    pic.add(C.boxed(fr.w((-79 if step == 6 else -77, 0, 0))[0], fr.w((0, 0, 82))[1], "cut open"))
    return pic


def step6():
    return sinking("step-6", 6, "Step 6: the can is drawn cut open. The stone stands on the bottom, right under water, with its bands on. A child's hand holds the string above the can, clear of the water. Drops fall from the nose into the weighed pot.",
                   hides="the pot hides the water inside it")


def step7():
    sc = C.Scene(P)
    at = weigh(sc)
    sc.put("pot", at=at)
    pic = C.Picture("step-7", "Step 7: the pot with its water stands on the scale. Below: the pot with water minus the empty pot is the water.",
                    size=T[7], page=5, kind="try", step=7, state=ST, omitted=ST, no_new_parts_reason="only the pot and the scale", shows_answer=False, hides="'?' on the scale; the pot hides the water inside it")
    fr = pic.scene(sc, (22, 0), region=(-90, -50, 90, 124), box=(8, 1.2, 36, 27.8))
    display(pic, fr, (0, 0, 0))
    potlabel(pic, fr, 0, "? g", h=44, z=at[2])
    small(pic, 11.5, 33.9, True); pic.add(C.text(20.3, 36.6, "−", 7, weight=900)); small(pic, 28.8, 33.9, False); pic.add(C.text(37, 36.6, "=", 7, weight=900))
    pic.add(drop(44, 28.5, 3.2), C.text(44.6, 43.2, "water"), C.text(11.5, 43.2, "with water"), C.text(29.4, 43.2, "empty"))
    return pic


def small(pic, x, y, wet):
    """a little pot, cut open: with water or empty"""
    w, b, h = 5.2, 3.6, 10.0
    d = lambda t: b + (w - b) * t
    if wet:
        pic.add(f'<path d="M{x - d(.45)},{y + h / 2 - h * .45}H{x + d(.45)}L{x + b},{y + h / 2}H{x - b}Z" fill="{C.WATER}"/>')
    pic.add(f'<path d="M{x - w},{y - h / 2}L{x - b},{y + h / 2}H{x + b}L{x + w},{y - h / 2}" fill="none" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>')


def step8():
    pic, fr, sc, at = filling("step-8", 8, "Step 8: the wet stone lies in the tray. Its string lies beside it. The child fills the can again from the jug; a grown-up's hand steadies the jug. Water runs out of the spout into the other pot.",
                              5, stone_out=True, no_new_parts_reason="the can stands since step 3", hides="nothing is in the can")
    drops(pic, fr, (128, 106), 1.2)
    pic.pointer(fr, 13, 25, "stone out", (-86, 22, 33))
    return pic


def step9():
    return sinking("step-9", 9, "Step 9: the can is drawn cut open. The three spoons stand in it, handles down, right under water. A child's hand holds the string above the can. Drops fall from the nose into the weighed pot.",
                   hides="the pot hides the water inside it")


def step10():
    """the worked example: 60 g and 15 g"""
    pic = C.Picture("step-10", "Step 10, an example: a thing of 60 g pushes out 15 g of water. The thing is as heavy as four such lots of water.",
                    size=T[10], page=5, kind="try", step=10, state=ST, omitted=ST, drawn=[], no_new_parts_reason="only a sum", shows_answer=False, hides="the example is 60 g and 15 g, not a real thing")
    pic.add(C.boxed(24, 4.6, "an example"))
    P.add("cube", lambda: C.block(20, 20, 20), C.PLUM, id=None)
    P.add("wcube", lambda: C.block(20, 20, 20), C.WATER, id=None)
    a = C.Scene(P); a.put("cube")
    pic.scene(a, (24, 24), box=(2.5, 14, 11, 11))
    pic.add(C.text(8.3, 28.2, "60 g"), C.text(18, 22.6, "=", 8, weight=900))
    for i in range(4):
        b = C.Scene(P); b.put("wcube")
        x, y = 21.5 + (i % 2) * 12.6, 7.8 + (i // 2) * 13.3
        pic.scene(b, (24, 24), box=(x, y, 11, 9.6))
        pic.add(C.text(x + 5.8, y + 12.9, "15 g"))
    pic.add(C.text(24, 38.8, "60 g ÷ 15 g = 4", 4.8, weight=800), C.text(24, 43.0, "4 times as heavy"))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "The answer. The stone is as heavy as about 2 to 3 lots of its own water. The three spoons are as heavy as about 6 to 10 lots of their own water.",
                    size=(180, 36.5), page=6, kind="science", state=[], shows_answer=True)
    a, b = C.Scene(P), C.Scene(P)
    stone(a, (0, 0, 0), (0, 0, 80), "a", hang=False)
    spoons(b, (0, 0, 0), (0, 0, 0), "a", tilt=[("y", 88.7)], hang=False)
    pic.scene(a, (8, 0), region=(-34, -3, 34, 66), box=(12, 1, 24, 16))
    pic.scene(b, (21, 1.3), region=(-2, -20, 138, 22), box=(5, 19.6, 40, 16))
    for y, lo, hi, s in ((9.3, 2, 3, "about 2 to 3 times"), (28, 6, 10, "about 6 to 10 times")):
        pic.add(C.text(51, y + 3, "=", 9, weight=900))
        for i in range(hi):
            pic.add(lot(61 + i * 8.6, y, i < lo))
        pic.add(C.text(61 + hi * 8.6 - 1.5, y + 1.6, s, 4.6, anchor="start", weight=800) if hi < 5 else C.text(61 + hi * 8.6 - 2.5, y - 1.2, "about", 4.6, anchor="start", weight=800)
                + C.text(61 + hi * 8.6 - 2.5, y + 4.6, "6 to 10 times", 4.6, anchor="start", weight=800))
    pic.add(f'<path d="M4,18.1H176" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.4 1.2"/>')
    pic.add(lot(146, 9.3, True), C.text(153, 7.6, "its own", anchor="start"), C.text(153, 12.6, "water, once", anchor="start"))
    return pic


def lot(x, y, sure):
    """one lot of the thing's own water: a drop; a dashed, empty one = up to here"""
    s = 4.0
    d = f"M{x},{y - 7}c{.5 * s},{1.0 * s} {.95 * s},{1.55 * s} {.95 * s},{2.35 * s}a{.95 * s},{.95 * s} 0 1 1 {-1.9 * s},0c0,{-.8 * s} {.45 * s},{-1.35 * s} {.95 * s},{-2.35 * s}Z"
    return f'<path d="{d}" fill="{C.WATER if sure else C.PAPER}" stroke="{C.WATER_LINE}" stroke-width="0.6"' + ("/>" if sure else ' stroke-dasharray="1.3 0.9"/>')


def science():
    pic = C.Picture("science", "The stone, and beside it the same shape made of water. Both take the same room. The stone has more stuff in it.",
                    size=(56, 41), page=6, kind="science", state=[], shows_answer=True)
    for n, x, s in (("stone", 1.5, "stone"), ("waterstone", 28.5, "its water")):
        sc = C.Scene(P)
        sc.put(n)
        pic.scene(sc, (8, 0), region=(-26, -3, 26, 64), box=(x, 1.5, 26, 28))
        pic.add(C.text(x + 13, 34, s))
    pic.add(C.text(28, 38.8, "the same room"))
    return pic


FIGS = [hero, parts, adult_tie, adult_fit, adult_setup, step1, step2, step3,
        lambda: guess("a", "Guess A: the stone."), lambda: guess("b", "Guess B: the three spoons."), lambda: guess("c", "Guess C: the stone and the spoons, with an equals sign between them."),
        step5, step6, step7, step8, step9, step10, answer, science]
NAMES = ["hero", "parts", "adult-tie", "adult-fit", "adult-setup", "step-1", "step-2", "step-3", "guess-a", "guess-b", "guess-c", "step-5", "step-6", "step-7", "step-8", "step-9", "step-10", "answer", "science"]
for nm, fn in zip(NAMES, FIGS):
    if not ONLY or nm in ONLY:
        fn().save(man)
if not ONLY:
    man.write()
