#!/usr/bin/env python3
"""The pictures of the card EM+2 "Weighing an Invisible Pull", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/EM+2/illustrations/make_figs.py [name ...]
World axes are those of the CAD: x = 0, y = 0 the middle of the magnet, +x along the handle to the scale; z = 0 the scale's platform.
The table lies TABLE below it: a scale whose platform is 32 mm high, so the wand is in the middle slot. The screw is posed with the CAD's own
rule (90 degrees of turn for each mm of opening). Its thread is drawn from the CAD's own radius r(angle, height), sampled along the helix.
No picture before page 6 shows a reading other than 0 or "? g".
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import numpy as np  # noqa: E402
import shapely  # noqa: E402
import cadfig as C  # noqa: E402

VIEW = (15, -30)                          # the one viewpoint: from the front left, looking down a little
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("EM+2")
M = P.cad("experiments/EM+2/cad/em_plus_2.py")
O = json.load(open(os.path.join(ROOT, "experiments", "EM+2", "cad", "oracle.json"), encoding="utf-8"))
N = P.num("dims", lambda: dict(nut_h=M.NUT_H, rim_h=M.RIM_H, rim_r=M.RIM_R, lid=M.LID_T, ring=M.RING_R, ringw=M.RING_W, mark=M.MARK, pitch=M.PITCH, screw_l=M.SCREW_L,
                               shelf=[M.shelf_z(k) for k in range(M.SLOTS)], front=M.FRONT, nut_r=M.NUT_R, tab=M.TAB_L, foot_t=M.BASE_T, base_r=M.BASE_R, bottle_x=M.BACK + M.FRAME_L / 2 + M.WALL / 2,
                               plate=M.PLATE_T, wand_h=M.EM1.HEAD_H, head=M.EM1.HEAD_D, wand_l=M.EM1.WAND_L, cap_h=M.EM1.cap_h("R"), cap_d=M.EM1.CAP_D, raise_=M.EM1.LETTER_RAISE,
                               floor=M.EM1.FLOOR, skin=M.EM1.SKIN, mag_d=M.EM1.MAGNET_D, mag_t=M.EM1.MAGNET_T, dot=M.EM1.DOT_DEPTH, paper=M.PAPER, point=M.POINT_R, bore=M.BORE_R,
                               root=M.R_ROOT, major=M.R_MAJOR))
SLOT = 1                                  # the middle slot
SHELF = N["shelf"][SLOT]
JACK = N["nut_h"] + N["rim_h"]            # table to lid, screw right down
UP0 = 21.0 + 2 / 3                        # opening between rim and nut at turn 0: the pointer then looks at the reader (240 degrees)
TABLE = SHELF - N["paper"] - UP0 - JACK   # the table, under the platform (z = 0)
STAND, NUT, SCREW, WAND, CAPS = "#8cc6ea", "#b79bd8", C.SUN, C.CORAL, "#8fd0ae"
WOOD, TAPE, BODY, PLATE, STEEL, MAG = "#ead9bd", "#fbf3c4", "#f1f3f5", "#d3dae1", "#c3ccd6", "#69788a"
EDGE = N["front"]                         # edge of the scale's platform


class Mesh:
    """a triangle mesh for cadfig: it asks a solid only for tessellate()"""

    def __init__(self, V, T):
        self.V, self.T = V, T

    def tessellate(self, tol, ang):
        from types import SimpleNamespace as S
        return [S(X=a, Y=b, Z=c) for a, b, c in self.V], self.T


class Soup:
    def __init__(self):
        self.V, self.T = [], []

    def grid(self, X, flip=False):
        """X[row][column] = (x, y, z): two triangles for each cell"""
        n0, (r, c) = len(self.V), (len(X), len(X[0]))
        self.V += [tuple(p) for row in X for p in row]
        for i in range(r - 1):
            for j in range(c - 1):
                a, b, d, e = n0 + i * c + j, n0 + i * c + j + 1, n0 + (i + 1) * c + j + 1, n0 + (i + 1) * c + j
                for t in ((a, b, d), (a, d, e)):
                    self.T.append(t[::-1] if flip else t)

    def rings(self, q, prof, flip=False):
        """surface through circles: prof = [(r, z)], r a number or one value for each angle"""
        self.grid([[(a * math.cos(t), a * math.sin(t), z) for a, t in zip(np.broadcast_to(np.asarray(r, float), (len(q),)), q)] for r, z in prof], flip)

    def mesh(self):
        v, i = np.unique(np.round(np.array(self.V), 4), axis=0, return_inverse=True)
        t = i.reshape(-1)[np.array(self.T)]
        t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
        return Mesh(v.tolist(), t.tolist())


NQ = 96


def thread_rows(q, z0, z1, crest, flank, pitch, rfun):
    """rows along the helix, cut off at z0 and z1: crest and root come out as clean bands"""
    offs = [-crest / 2 - flank, -crest / 2, crest / 2, crest / 2 + flank]
    rows = []
    for k in range(int(math.floor(z0 / pitch)) - 2, int(math.ceil(z1 / pitch)) + 2):
        for o in offs:
            z = np.clip(k * pitch + o + pitch * q / (2 * math.pi), z0, z1)
            r = np.array([float(rfun(np.array([a % (2 * math.pi)]), b)[0]) for a, b in zip(q, z)])
            rows.append([(c * math.cos(a), c * math.sin(a), b) for a, b, c in zip(q, z, r)])
    return rows


def screw_mesh():
    """the screw in its print frame, lid at z = 0; every size from the CAD"""
    s, q = Soup(), np.linspace(0, 2 * math.pi, NQ * 2 + 1)
    x0, y0 = math.sqrt(M.RIM_R ** 2 - (M.POINT_W / 2) ** 2), M.POINT_W / 2
    lim = math.asin(y0 / M.RIM_R)
    qq = np.where(q > math.pi, q - 2 * math.pi, q)
    rim = M.RIM_R - M.GRIP_DEEP * (1 - np.cos(q * M.GRIPS)) / 2
    tip = np.where(np.abs(qq) <= lim + 2e-3, M.POINT_R * y0 / (np.sin(np.abs(qq)) * (M.POINT_R - x0) + np.cos(qq) * y0), 0.0)
    rim = np.maximum(rim, tip)
    z1 = M.RIM_H + M.SCREW_L
    s.rings(q, [(rim, 0.0), (0, 0)], flip=True)                                                  # lid
    s.rings(q, [(rim, 0.0), (rim, M.RIM_H)])                                  # rim
    s.rings(q, [(rim, M.RIM_H), (M.R_ROOT, M.RIM_H)])
    q2 = np.linspace(0, 2 * math.pi, NQ + 1)
    s.grid(thread_rows(q2, M.RIM_H, z1, M.CREST, M.FLANK, M.PITCH, lambda a, z: M.screw_r(a, z)))
    s.rings(q2, [(M.R_ROOT - 0.1, z1), (M.BORE_R, z1), (M.BORE_R, M.LID_T), (0, M.LID_T)])
    return s.mesh()


def ribs():
    """the four ribs inside the screw, and the dashes of the ring on its lid"""
    from build123d import Cylinder, Pos, Rot, Align, Box
    a = (Align.CENTER, Align.CENTER, Align.MIN)
    o = None
    for t in M.RIB_AT:
        b = Rot(0, 0, math.degrees(t)) * (Pos((M.CAP_R + M.BORE_R) / 2, 0, M.LID_T) * Box(M.BORE_R - M.CAP_R + 0.6, M.RIB_W, M.RIB_H, align=a))
        o = b if o is None else o + b
    return o


def dashes():
    n, o = M.DASHES, []
    for i in range(n):
        t = [2 * math.pi * (i + 0.7 * k / 6) / n for k in range(7)]
        o.append(([(r * math.cos(a), r * math.sin(a), 0.0) for r, w in ((M.RING_R, t), (M.RING_R + M.RING_W, t[::-1])) for a in w], C.INK))
    return o


def nut_mesh(nt=NQ + 1):
    s = Soup()
    half, ht = M.TAB_L / 2, M.TAB_W / 2
    e, k = math.acos(ht / M.BASE_R), math.atan2(half, ht)
    ex = [v for a in (0.0, math.pi) for v in (a + k, a + e, a + math.pi - k, a + math.pi - e)]
    q = np.array(sorted({round(v % (2 * math.pi), 6) for v in list(np.linspace(0, 2 * math.pi, NQ + 1)[:-1]) + ex}) + [2 * math.pi])
    c, d = np.maximum(np.abs(np.cos(q)), 1e-9), np.maximum(np.abs(np.sin(q)), 1e-9)
    foot = np.maximum(M.BASE_R, np.minimum(half / d, ht / c))
    zt = M.NUT_H - M.ENGAGE
    s.rings(q, [(M.LOW_R, 0), (foot, 0), (foot, M.BASE_T), (M.NUT_R, M.BASE_T), (M.NUT_R, M.NUT_H), (M.R_MAJOR + M.CLEAR_R, M.NUT_H)])
    q2 = np.linspace(0, 2 * math.pi, nt)
    s.grid(thread_rows(q2, zt, M.NUT_H, M.CREST_N, M.FLANK, M.PITCH, lambda a, z: M.nut_r(a, z)), flip=True)
    s.rings(q2, [(M.LOW_R, 0), (M.LOW_R, zt)], flip=True)
    return s.mesh()


def sector(r0, r1, a0, a1, z0, z1, n=10):
    from build123d import Plane, Polygon, Pos, extrude
    p = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, t in ((r1, 1), (r0, -1)) for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)][::t]]
    e = extrude(Plane.XY * Polygon(*p, align=None), z1 - z0)
    return Pos(0, 0, z0 - e.bounding_box().min.Z) * e


def scale_body():
    """a flat kitchen scale: the platform's edge at x = EDGE, the display and the tare key on a slope at the front"""
    from build123d import Plane, Polygon, extrude
    h = -TABLE
    p = [(-98, -h), (78, -h), (78, -5), (-74, -5), (-98, -5 - SLOPE)]
    return extrude(Plane.YZ.offset(EDGE + 5) * Polygon(*p, align=None), 150)


def lcd():
    from build123d import Plane, Polygon, extrude
    on = lambda t: np.array([-74 - 24 * t, -5 - SLOPE * t])
    a, b = on(0.88), on(0.12)
    n = np.array([-SLOPE, 24]) / math.hypot(SLOPE, 24)
    p = [a, b, b + n * 0.4, a + n * 0.4]
    return extrude(Plane.YZ.offset(LCD_X - 19) * Polygon(*[tuple(map(float, v)) for v in p], align=None), 38)


def key():
    """the tare key, a round button on the slope"""
    from build123d import Location, Cylinder, Pos, Rot
    a = math.degrees(math.atan2(SLOPE, 24))
    return Pos(KEY_X, -86, -5 - SLOPE / 2) * Rot(a, 0, 0) * Cylinder(8, 3)


SLOPE = 22.0
LCD_X, KEY_X = EDGE + 28, EDGE + 58
LCD_AT = (LCD_X, -86.2, -5 - SLOPE / 2)


def bottle_mesh():
    """a 0.5 litre drinks bottle, 65 mm across"""
    s = Soup()
    s.rings(np.linspace(0, 2 * math.pi, 73), [(0, 0), (31, 0), (32.5, 3), (32.5, 150), (14, 184), (13, 192), (0, 192)])
    return s.mesh()


def _rows_tape():
    from build123d import Pos
    y1, t = N["tab"] / 2, N["foot_t"]
    return Pos(0, (31 + y1) / 2, t) * C.block(20, y1 - 31 + 0.5, 0.5) + Pos(0, y1 + 0.25, 0) * C.block(20, 0.5, t + 0.5) + Pos(0, y1 + 8, 0) * C.block(20, 15, 0.5)


P.add("stand", lambda: M.stand(), STAND)
P.add("nut", nut_mesh, NUT)
P.add("nut_open", lambda: nut_mesh(85), NUT, id="nut")      # the parts picture looks into the thread: with these facets cadfig loses no sliver there
P.add("screw", screw_mesh, SCREW, decals=dashes())
P.add("ribs", ribs, SCREW, id=None)
P.add("wand", lambda: M.EM1.wand(), WAND, marks=[("-z", N["dot"])])
P.add("capsule_R", lambda: M.EM1.capsule("R"), CAPS, marks=[N["cap_h"] + N["raise_"]], label="capsule R")
P.add("scale", scale_body, BODY, id=None)
P.add("platform", lambda: C.block(160, 150, 4), PLATE, id=None)
P.add("lcd", lcd, "#cfe3d2", id=None)
P.add("key", key, "#8b97a5", id=None)
P.add("table", lambda: C.block(900, 900, 6), WOOD, id=None)
P.add("tape_foot", _rows_tape, TAPE, id=None)
P.add("tape_mark", lambda: sector(N["nut_r"] + 0.05, N["nut_r"] + 0.45, 222, 258, N["nut_h"] - 19, N["nut_h"] - 1), TAPE, id=None)
P.add("line", lambda: sector(N["nut_r"] + 0.4, N["nut_r"] + 0.7, 238.6, 241.4, N["nut_h"] - 16, N["nut_h"] - 1.2, 2), C.INK, id=None)
P.add("tape_rim", lambda: sector(N["rim_r"] + 0.05, N["rim_r"] + 0.5, 235, 245, 0.4, N["rim_h"] - 0.4), TAPE, id=None)
P.add("strip", lambda: C.block(22, 96, 0.2), "#ffffff", id=None)
P.add("bottle", bottle_mesh, "#bfe0f2", id=None)
P.add("cap", lambda: C.cylinder(29, 14), "#3f7fbd", id=None)
P.features("experiments/EM+2/cad/features.json")


def whole(name):
    """Known fault of cadfig: the union of coplanar triangles can lose a face. Compare every plane of the mesh with its drawn faces, put a
    lost face back, and stop if any area is still missing."""
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    skip = [f for f in faces if f[6].startswith("decal")]
    faces = [f for f in faces if not f[6].startswith("decal")]
    lost = ar.sum() - sum(f[0].area for f in faces)
    if abs(lost) < 1.0:
        return
    nor = cr / np.maximum(2 * ar, 1e-12)[:, None]
    left, extra = ar > 1e-6, []
    while left.any():
        i = int(np.argmax(np.where(left, ar, 0)))
        n0, o = nor[i], tri[i][0]
        same = left & (nor @ n0 > 0.999999) & (np.abs((tri - o) @ n0).max(1) < 0.002)
        same[i] = True
        left &= ~same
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
    P._mesh[name] = (V, F, faces + extra + skip)
    gap = ar.sum() - sum(f[0].area for f in faces + extra)
    print(f"{name}: {len(extra)} lost face(s) put back, {lost:.1f} mm2")
    if abs(gap) > 1.0:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


for _n in ("stand", "nut", "nut_open", "screw", "wand", "capsule_R"):
    whole(_n)


# ---------------------------------------------------------------- scenes
def up_at(turn):
    """opening between rim and nut after `turn` turns down from the paper gap"""
    return UP0 - turn * N["pitch"]


def put_screw(sc, up, at=(0, 0), z=None, rz=0.0):
    """the screw in use: turned over about x, lid up. up: opening between rim and nut (its turn follows the thread)"""
    a = 90.0 + 90.0 * up + rz
    base = TABLE if z is None else z
    return sc.put("screw", at=(at[0], at[1], base + JACK + up), rz=-a, tilt=[("x", 180)])


def rig(turn=None, up=None, wand=True, bottle=True, jack=True, tape=True, mark=True, scale=True, stand=True, table=True, capsule=False):
    """the whole experiment. turn: turns down from the paper gap; or up: the opening itself (0 = right down)"""
    sc, it = C.Scene(P), {}
    if table:
        it["table"] = sc.put("table", at=(80, 0, TABLE - 6.02), rz=VIEW[1])
    if scale:
        it["scale"] = sc.put("scale")
        it["platform"] = sc.put("platform", at=(EDGE + 80, 3, -4))
        it["lcd"] = sc.put("lcd")
        it["key"] = sc.put("key")
    if stand:
        it["stand"] = sc.put("stand", at=(0, 0, 0.02))
    if bottle:
        z = N["plate"] + 0.04
        it["bottle"] = sc.put("bottle", at=(N["bottle_x"], 0, z))
        it["cap"] = sc.put("cap", at=(N["bottle_x"], 0, z + 191))
    if wand:
        it["wand"] = sc.put("wand", at=(0, 0, SHELF + 0.04))
    if jack:
        u = up if up is not None else up_at(turn or 0)
        it["nut"] = sc.put("nut", at=(0, 0, TABLE))
        it["screw"] = put_screw(sc, u)
        if tape:
            it["tape"] = sc.put("tape_foot", at=(0, 0, TABLE))
            it["tape2"] = sc.put("tape_foot", at=(0, 0, TABLE), rz=180)
        if mark:
            it["mark"] = sc.put("tape_mark", at=(0, 0, TABLE))
            it["line"] = sc.put("line", at=(0, 0, TABLE))
    return sc, it


def shown(pic, fr, s, size=4.6):
    """the number on the scale's display, laid on its slope"""
    a, b, c = (np.array(fr.w(LCD_AT)), np.array(fr.w((LCD_AT[0] + 10, *LCD_AT[1:]))), np.array(fr.w((LCD_AT[0], LCD_AT[1] - 7.37, LCD_AT[2] - 6.76))))
    u, v = (b - a) / 10, (c - a) / 10
    u, v = u / np.linalg.norm(u), v / np.linalg.norm(v)
    x, y = a
    m = f"translate({x:.2f},{y:.2f}) matrix({u[0]:.3f},{u[1]:.3f},{v[0]:.3f},{v[1]:.3f},0,0) translate({-x:.2f},{-y:.2f})"
    pic.add(C.text(x, y + size * 0.36, s, size, weight=800, extra=f' transform="{m}"'))


ALL = ["stand", "wand", "nut", "screw"]
S, CROP = (88, 45), ((64, 0, 6), 114)   # page 4: a step picture, two to a row, and its crop
S5, CROP5 = (88, 56), ((64, 0, 9), 108)   # page 5: the same viewpoint, a little nearer
LID = lambda up: TABLE + JACK + up        # height of the lid
LEFT = lambda r: (-r * math.cos(math.radians(VIEW[1])), -r * math.sin(math.radians(VIEW[1])))      # the outermost point of a circle on the left of the picture


def gap_line(pic, fr, up, off=1.0):
    """a size line in the gap between head and lid, at the left side of the head; returns its middle"""
    x, y0 = fr.w((*LEFT(N["head"] / 2), SHELF))
    _, y1 = fr.w((*LEFT(N["head"] / 2), LID(up)))
    pic.add(two_heads(x - off, y0, x - off, y1))
    return x - off, (y0 + y1) / 2


def two_heads(x0, y0, x1, y1, w=0.6, hs=2.2):
    """a size: one line with a head at each end"""
    L = math.hypot(x1 - x0, y1 - y0)
    hs = min(hs, L * 0.42)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    q = hs * 0.5
    head = lambda x, y, a, b: f"M{x:.2f},{y:.2f}L{x - a * hs - b * q:.2f},{y - b * hs + a * q:.2f}L{x - a * hs + b * q:.2f},{y - b * hs - a * q:.2f}Z"
    d = f"M{x0 + ux * hs * 0.8:.2f},{y0 + uy * hs * 0.8:.2f}L{x1 - ux * hs * 0.8:.2f},{y1 - uy * hs * 0.8:.2f}"
    h = head(x1, y1, ux, uy) + head(x0, y0, -ux, -uy)
    return (f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 0.9}" fill="none"/><path d="{h}" fill="#ffffff" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{C.INK}" stroke-width="{w}" fill="none"/><path d="{h}" fill="{C.INK}"/>')


def tag(pic, x, y, s, at, fr=None):
    """a boxed label with a line to a point, drawn without a hidden-point check (cut views, close-ups)"""
    t = fr.w(at) if fr is not None else at
    pic.add(C.leader(x, y, *t), C.boxed(x, y, s))


def pencil(x, y, ang, L=26):
    """a pencil whose tip is at (x, y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><path d="M0,0L4.6,-1.5V1.5Z" fill="#f1dcb8" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/><path d="M0,0L1.5,-0.5V0.5Z" fill="{C.INK}"/>'
            f'<rect x="4.6" y="-1.5" width="{L}" height="3" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.4"/></g>')


# ---------------------------------------------------------------- page 1
def hero():
    sc, it = rig(turn=2)
    pic = C.Picture("hero", "A stand and a full bottle on a kitchen scale. The stand holds the wand, whose round head sticks out beside the scale. Under the head stands a yellow screw in a purple nut on the table. There is a gap of air between them. The scale shows a question mark.",
                    size=(104, 118), page=1, kind="cover", state=ALL, shows_answer=False, hides="the display shows a question mark")
    fr = pic.scene(sc, VIEW, crop=((68, 0, 72), 142))
    shown(pic, fr, "? g", 5)
    pic.pointer(fr, 24, 44, "magnet wand", it["wand"].pt((2, -8, N["wand_h"])))
    pic.pointer(fr, 53, 34, "stand", it["stand"].pt((80, 0, 64.4)))
    x, y = gap_line(pic, fr, up_at(2), 1.4)
    pic.add(C.leader(9, 66, x - 0.6, y, dot=False), C.boxed(9, 66, "gap"))
    pic.pointer(fr, 10, 93, "screw", (-22.4 * math.cos(math.radians(30)), -22.4 * math.sin(math.radians(30)), LID(up_at(2)) - 11))
    pic.pointer(fr, 14, 111, "nut", it["nut"].pt((-20, -18, 5)))
    pic.pointer(fr, 88, 111, "kitchen scale", (EDGE + 20, -97.9, TABLE + 4))
    return pic


def parts():
    sc = C.Scene(P)
    a = sc.put("stand", at=(0, 0, 0))
    b = sc.put("nut_open", at=(-20, 0, 0))
    c = sc.put("screw", at=(-42, -72, 47), rz=60, tilt=[("x", 180)])
    d = sc.put("wand", at=(50, -100, 0), tilt=[("x", -62)])
    e = sc.put("capsule_R", at=(7, -92, 0), tilt=[("x", 52), ("z", -25)])
    pic = C.Picture("parts", "The five parts. The stand has three slots and a flat frame. The nut has two flat feet. The screw has a closed lid with a dashed ring, and a pointer on its rim. The wand has three dots. Capsule R has the letter R on its back.",
                    size=(92, 74), page=1, kind="bom", state=ALL + ["capsule_R"], new=[], shows_answer=False)
    fr = pic.scene(sc, (24, -30), room=(7, 2, 7, 2))
    pic.pointer(fr, 72, 6, "stand ×1", a.pt((90, 0, 64.4)))
    pic.pointer(fr, 20, 6, "nut ×1", b.pt((-23.4, -8.5, 20)))
    pic.pointer(fr, 13, 69, "screw ×1", c.pt((0, 22.5, 20)))
    pic.pointer(fr, 78, 69, "wand ×1", d.pt((70, 0, 0)))
    pic.pointer(fr, 44, 69, "capsule R ×1", e.pt((-9, -10, N["cap_h"])))
    return pic


# ---------------------------------------------------------------- page 2: the grown-up, before the day
A = (83, 28.5)


def adult_fit():
    sc = C.Scene(P)
    n = sc.put("nut", at=(0, 0, TABLE))
    s = put_screw(sc, 14)
    st = C.Scene(P)
    pic = C.Picture("adult-fit", "Left: the screw stands in the nut; an arrow turns its rim to the right, and it goes down. Right: the screw is right down, its rim sits on the nut.", size=A, page=2, kind="inset", state=["nut", "screw"], shows_answer=False, hides="no wand")
    sc.put("table", at=(0, 0, TABLE - 6.02), rz=VIEW[1])
    n2 = sc.put("nut", at=(91, -18, TABLE))
    s2 = put_screw(sc, 0, at=(91, -18))
    fr = pic.scene(sc, (24, -30), crop=((62, 30, TABLE + 28), 118))
    c = (0, 0, LID(14))
    pic.turn(fr, (0, 0, LID(14) + 5), 20, 330, 130, "screw.rim (turn right: down)", w=1.2)
    pic.pointer(fr, 65, 5.4, "rim on the nut", (91 + 12, -18 - 22, LID(0) - 4))
    pic.pointer(fr, 8, 24.4, "nut", n.pt((-22, -11, 24)))
    return pic


def adult_capsule():
    sc = C.Scene(P)
    s = sc.put("screw", at=(0, 0, 0), rz=100)
    r = sc.put("ribs", at=(0, 0, 0), rz=100)
    c = sc.put("capsule_R", at=(0, 0, 62), rz=-30)
    pic = C.Picture("adult-capsule", "Left: capsule R goes into the open end of the screw, its letter R up. Right, cut open and from above: the capsule lies on the lid, and two crossed strips of tape hold it.", size=(83, 40), page=2, kind="inset",
                    state=["screw", "capsule_R"], shows_answer=False, hides="no wand")
    fr = pic.scene(sc, (32, -30), crop=((53, 30, 14), 122))
    pic.arrow(fr, fr.w(c.pt((0, 0, -3)))[0:2] and (fr.w((0, 0, 60))[0] - 11.5, fr.w((0, 0, 72))[1]), (fr.w((0, 0, 60))[0] - 11.5, fr.w((0, 0, 72))[1] + 14), "screw.open end (capsule goes in)")
    pic.pointer(fr, 23, 5.4, "letter R looks at you", c.pt((-2, 3, N["cap_h"] + N["raise_"])))
    pic.pointer(fr, 11.8, 34.5, "closed lid", (-21, -14, 1.5))
    z = C.Scene(P)
    zs = z.put("screw")
    z.put("ribs")
    zc = z.put("capsule_R", at=(0, 0, N["lid"]), rz=-0.01)
    zf = pic.zoom(None, (0, 0, 20), 25, (62, 21), 16.5, sc=z, view=(90, 0), ring=False)
    for ang in (45, 135):
        k, L = zf.s, N["bore"] - 0.4
        x, y = zf.w((0, 0, 10))
        pic.add(f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><rect x="{-L * k:.2f}" y="{-6 * k:.2f}" width="{2 * L * k:.2f}" height="{12 * k:.2f}" fill="{TAPE}" fill-opacity="0.72" stroke="{C.INK}" stroke-width="0.4"/></g>')
    pic.add(C.boxed(60, 36.4, "two strips of tape"))
    return pic


def adult_slot():
    sc, it = rig(up=0, tape=False, mark=False)
    pic = C.Picture("adult-slot", "Straight from the front: the stand on the scale with the bottle on its frame, and the wand in the middle slot. The screw is right down in its nut under the wand's head. A size line shows the gap between head and lid: at least 17 mm. The stand's front is level with the edge of the platform.",
                    size=(83, 40), page=2, kind="inset", state=ALL, shows_answer=False, hides="no reading")
    fr = pic.scene(sc, VIEW, crop=((31, 0, 18), 104))
    x, y = gap_line(pic, fr, 0, 1.6)
    pic.add(C.boxed(x - 10.5, y - 2.9, "at least"), C.boxed(x - 9.5, y + 3.1, "17 mm"))
    edge = lambda z: fr.w((EDGE, -(M.EM1.HANDLE_W / 2 + M.SLOT_PLAY + M.WALL), z))
    (bx, b1), (_, b0) = edge(N["shelf"][2] + N["wand_h"]), edge(N["shelf"][0])
    d = f"M{bx - 0.4:.2f},{b1:.2f}H{bx + 1.6:.2f}V{b0:.2f}H{bx - 0.4:.2f}"      # one bracket over the three slots; the crack below them stays outside
    pic.add(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.7"/><path d="{d}" fill="none" stroke="{C.INK}" stroke-width="0.8"/>', C.boxed(bx + 10.6, (b0 + b1) / 2, "3 slots"))
    a = fr.w((EDGE, -20, 1.5))
    pic.pointer(fr, 55, 36.4, "front level with the edge", (EDGE + 0.1, -19, 1.5))
    return pic


# ---------------------------------------------------------------- page 3: the grown-up, on the day
def across(x0, x1, y):
    return two_heads(x0, y, x1, y)


def adult_away():
    sc = C.Scene(P)
    w = sc.put("wand")
    pic = C.Picture("adult-away", "From above: the wand lies at least 10 cm away from a phone and a bank card.", size=(83, 35), page=3, kind="inset", state=["wand"], shows_answer=False, hides="only the wand")
    k, x1 = 0.25, 26.0
    x0 = x1 + 100 * k + 16 * k
    fr = pic.scene(sc, (90, 0), region=(-x0 / k, -19 / k, (83 - x0) / k, 19 / k), box=(0, 0, 83, 38))
    a = fr.w((-16, 0, 10))
    pic.under.insert(0, f'<rect x="0" y="0" width="83" height="38" fill="{WOOD}"/>')
    pic.add(f'<rect x="{x1 - 75 * k:.2f}" y="-16" width="{75 * k:.2f}" height="36" rx="2.4" fill="#39424f" stroke="{C.INK}" stroke-width="0.5"/><rect x="{x1 - 75 * k + 1.2:.2f}" y="-16" width="{75 * k - 2.4:.2f}" height="34.4" rx="1.2" fill="#c3d2e0"/>')
    pic.add(C.text(x1 - 75 * k / 2, 11.5, "phone"))
    pic.add(f'<rect x="{x1 - 85.6 * k:.2f}" y="22.4" width="{85.6 * k:.2f}" height="{54 * k:.2f}" rx="1" fill="#8fd0ae" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(C.text(x1 - 85.6 * k / 2, 28.2, "bank"), C.text(x1 - 85.6 * k / 2, 32.8, "card"))
    pic.add(across(x1 + 0.3, a[0] - 0.3, a[1]), C.text((x1 + a[0]) / 2, a[1] - 2.4, "at least"), C.text((x1 + a[0]) / 2, a[1] + 5.4, "10 cm"))
    pic.add(C.leader(69, 8, *fr.w((60, 4, 10))), C.boxed(69, 8, "wand"))
    return pic


def adult_pinch():
    sc, it = rig(turn=4)
    pic = C.Picture("adult-pinch", "The wand's head over the lid of the screw. A red cross marks the gap between them: no fingers here. Tape holds both feet of the nut.", size=(83, 43), page=3, kind="inset", state=ALL, shows_answer=False, hides="the display is not in the picture")
    fr = pic.scene(sc, VIEW, crop=((34, 0, -4), 84))
    x, y = fr.w((-3, -16, LID(up_at(4)) + 10))
    pic.add(C.cross(x, y, 9), C.leader(64, y - 1, x + 2.8, y, dot=False), C.boxed(64, y - 1, "no fingers here"))
    pic.pointer(fr, 62, 31, "tape on both feet", (0, -44, TABLE + 3))
    return pic


# ---------------------------------------------------------------- page 4: build it
def step(n, name, alt, state, new, hides, sc, kind="build", page=4, crop=CROP, size=S, reason=None, view=VIEW):
    k = dict(no_new_parts_reason=reason) if reason else {}
    pic = C.Picture(name, alt, size=size, page=page, kind=kind, step=n, state=state, new=new, shows_answer=False, hides=hides, **k)
    return pic, pic.scene(sc, view, crop=crop)


def step1():
    sc, it = rig(wand=False, jack=False)
    pic, fr = step(1, "step-1", "Step 1: the stand is on the scale, its three slots over the edge at the left. A grown-up's hand sets the full bottle on the stand's frame. A round close-up shows the stand's front level with the edge of the platform.",
                   ["stand"], [("stand", 1)], "no wand, the display is off", sc)
    b = fr.w((N["bottle_x"] - 32, 0, 78))
    c = fr.w((N["bottle_x"], -33, 70))
    pic.arrow(fr, (c[0] - 8, 2.5), (c[0] - 8, 13), "stand.bottle frame (bottle goes on)", w=1.4, hs=4)
    pic.add(C.hand(c[0] + 1, c[1] + 8, 1.5, 14, "flat", cuff=C.GROWN))
    z = pic.zoom(fr, (EDGE + 2, -20, 0), 13, (16.5, 25), 12.5, sc=sc)
    pic.add(C.boxed(16.5, 41, "at the edge"))
    return pic


def step2():
    sc, it = rig(jack=False)
    it["wand"].move(dx=-30)
    pic, fr = step(2, "step-2", "Step 2: a child's hand slides the wand's handle into the middle slot of the stand. The round close-up shows the wand from below: three dots.", ["stand", "wand"], [("wand", 1)], "no screw yet", sc)
    w = it["wand"]
    pic.arrow(fr, w.pt((42, -8, 27)), w.pt((78, -8, 27)), "stand.slot 2 (handle slides in)", w=1.4, hs=4)
    x, y = fr.w(w.pt((-10, -10, 4)))
    pic.add(C.hand(x + 1, y - 2, 1.4, 168, "pinch"))
    z = C.Scene(P)
    zw = z.put("wand")
    zf = pic.zoom(None, (28, 0, 0), 24, (15.5, 33.5), 12, sc=z, view=(-60, -30), ring=False)
    pic.add(C.leader(44, 41, *zf.w((33, -0.6, 0.8))), C.boxed(44, 41, "three dots down"))
    return pic


def step3():
    sc, it = rig(jack=False)
    pic, fr = step(3, "step-3", "Step 3: a finger presses the round tare key on the scale. The display shows 0.", ["stand", "wand"], [], "the display shows 0", sc, reason="nothing new: the scale is set to 0", crop=((64, 0, 1), 114))
    shown(pic, fr, "0 g", 4.4)
    x, y = fr.w((KEY_X, -87, -5 - SLOPE / 2 + 2))
    pic.add(C.hand(x, y, 1.5, 58, "point"))
    pic.arrow(fr, (x - 11, y - 12), (KEY_X, -87, -5 - SLOPE / 2 + 2), "scale.tare key (press)", tip=(x - 2.2, y - 1.5), w=1.3, hs=3.6)
    pic.add(C.leader(71.5, 41, x + 1, y + 1.8), C.boxed(71.5, 41, "tare or zero"))
    return pic


def step4():
    sc, it = rig(up=0, mark=False)
    pic, fr = step(4, "step-4", "Step 4: the screw is right down in its nut, under the wand's head. A grown-up's hand sticks tape over the front foot of the nut; the other foot is taped already. The round close-up, straight from above, shows the dashed ring all round the wand's head.", ALL, [("nut", 1), ("screw", 1)], "the display is off", sc)
    t = fr.w((0, -46, TABLE + 1))
    pic.add(C.hand(t[0] + 3.4, t[1] + 1.2, 1.4, -8, "flat", cuff=C.GROWN))
    pic.arrow(fr, (t[0] + 5, t[1] - 13), (0, -40, TABLE + N["foot_t"] + 0.5), "nut.tab_left (tape goes on)", w=1.3, hs=3.6)
    pic.pointer(fr, 8, 20, "tape", (-6, 50, TABLE + 0.6))
    zf = pic.zoom(None, (0, 0, 40), 23, (73.5, 16), 12.5, sc=sc, view=(90, 0), ring=False)
    pic.add(C.leader(70, 32.4, *zf.w((0, -17.5, 0))), C.boxed(70, 32.4, "ring all round"))
    return pic


def step5a():
    sc, it = rig(turn=0, mark=False)
    st = sc.put("strip", at=(-20.5, -14.3, LID(UP0) + 0.05), rz=-55)
    pic, fr = step(5, "step-5a", "Step 5, first half: a strip of paper lies between the wand's head and the lid. An arrow turns the rim to the left, and the screw has gone up. One hand holds the end of the strip.", ALL, [("strip of paper", 1)], "no reading", sc, reason="only a strip of paper is new")
    e = fr.w(st.pt((0, -45, 0)))
    pic.add(C.hand(e[0] + 0.5, e[1], 1.4, 205, "pinch"))
    pic.turn(fr, (0, 0, LID(UP0) - 1), 35, 262, 318, "screw.rim (turn left: up)", w=1.4, hs=4)
    pic.add(C.boxed(58, 39, "against the clock: up"))
    return pic


def step5b():
    sc, it = rig(turn=0)
    pic, fr = step(5, "step-5b", "Step 5, second half: a strip of tape is on the nut, straight under the pointer. A child's hand draws a line on it with a pencil. The round close-up on the right shows the line right below the pointer's tip. The round close-up on the left shows the other case: the pointer is not at the front, so a small bit of tape on the front of the rim is the pointer, and the line is right below it.",
                   ALL, [], "no reading", sc, reason="only tape and a pencil line are new", crop=((34, 0, 6), 114))
    a = math.radians(240)
    p = fr.w(((N["nut_r"] + 0.7) * math.cos(a), (N["nut_r"] + 0.7) * math.sin(a), TABLE + N["nut_h"] - 14))
    pic.add(pencil(p[0], p[1], 152), C.hand(p[0] - 10, p[1] + 5, 1.4, 205, "pinch"))
    zf = pic.zoom(None, (0, -24, TABLE + N["nut_h"] + 6), 24, (72.5, 25), 13.4, sc=sc, view=VIEW, ring=False)
    q = lambda f, r, z: f.w((r * math.cos(a), r * math.sin(a), TABLE + z))
    u, v = q(zf, N["point"], N["nut_h"] + UP0), q(zf, N["nut_r"] + 0.7, N["nut_h"] - 1.4)
    pic.arrow(None, (u[0], u[1] + 0.9), (float(v[0]), float(v[1]) + 0.6), "nut.mark (line under the pointer)", w=0.8, hs=2.6)
    pic.add(C.leader(66, 6, *q(zf, N["point"], N["nut_h"] + UP0 + 3)), C.boxed(66, 6, "pointer"), C.leader(56, 41.5, *q(zf, N["nut_r"] + 0.7, N["nut_h"] - 10)), C.boxed(56, 41.5, "line"))
    # the other case: the same opening, another screw whose thread leaves the pointer at the far side; tape on the rim is the pointer
    z = C.Scene(P)
    z.put("nut", at=(0, 0, TABLE))
    put_screw(z, UP0, rz=130)
    z.put("tape_mark", at=(0, 0, TABLE)), z.put("line", at=(0, 0, TABLE))
    z.put("tape_rim", at=(0, 0, LID(UP0) - N["rim_h"]))
    zg = pic.zoom(None, (0, -24, TABLE + N["nut_h"] + 6), 24, (14, 14), 13.4, sc=z, view=VIEW, ring=False)
    u, v = q(zg, N["rim_r"] + 0.5, N["nut_h"] + UP0), q(zg, N["nut_r"] + 0.7, N["nut_h"] - 1.4)
    pic.arrow(None, (u[0], u[1] + 0.9), (float(v[0]), float(v[1]) + 0.6), "nut.mark (line under the tape pointer)", w=0.8, hs=2.6)
    pic.add(C.leader(14, 30.6, *q(zg, N["rim_r"] + 0.5, N["nut_h"] + UP0 + 3.5)), C.boxed(14, 30.6, "tape pointer"))
    return pic


# ---------------------------------------------------------------- page 5: guess, try it
def guess(k):
    """three staircases, drawn alike: the pull left after 0 to 4 turns, as the guess has it"""
    lev = {"a": [1, 0.75, 0.5, 0.25, 0], "b": [1, 0.36, 0.14, 0.05, 0], "c": [1, 0.95, 0.9, 0.85, 0]}[k]
    alt = {"a": "Guess A: a staircase of four equal steps down.", "b": "Guess B: a staircase with one big step first, then small ones.", "c": "Guess C: a staircase that stays almost level, then drops all at once."}[k]
    pic = C.Picture("guess-" + k, alt, size=(56, 37), page=5, kind="guess", state=[], shows_answer=False, hides="three guesses, drawn alike")
    x0, w, y0, h = 7.0, 8.6, 25.6, 19.5
    d = f"M{x0},{y0}" + "".join(f"L{x0 + i * w:.2f},{y0 - h * v:.2f}H{x0 + (i + 1) * w:.2f}" for i, v in enumerate(lev)) + f"V{y0}Z"
    pic.add(f'<path d="{d}" fill="{C.CORAL}" fill-opacity="0.55" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/><path d="M{x0 - 2},{y0}H{x0 + 5 * w + 1}" stroke="{C.INK}" stroke-width="0.7"/>')
    pic.add("".join(C.text(x0 + (i + 0.5) * w, y0 + 4.6, str(i)) for i in range(5)))
    pic.add(C.text(48.6, 6.6, "pull"), C.text(x0 + 2.5 * w, y0 + 9.2, "full turns down"))
    return pic


def rim_hand(fr, top):
    """a child's hand from the left: finger and thumb lie on the ridged side of the rim, one over the other, both between the lid's top and the rim's lower edge"""
    r = N["rim_r"] + 0.5
    at = lambda deg, z: fr.w((r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)), top - z))      # 240 degrees looks at the reader, 150 is the left end
    finger, thumb = [at(d, 2.2) for d in range(160, 214, 4)], [at(d, 5.0) for d in range(160, 197, 4)]
    x, y = at(152, 3.5)
    palm = (x - 9.5, y + 3.6)
    run = lambda p: "M" + "L".join(f"{a:.2f},{b:.2f}" for a, b in p)
    arm, web = ([palm, (x - 17, y + 7.0)], 8.0), ([palm, (x - 3.6, y + 0.6)], 5.0)
    finger, thumb = ([(palm[0] + 0.5, palm[1] - 2.2), (x - 3.5, y - 1.9)] + finger, 1.8), ([(palm[0] + 1, palm[1] + 1.8), (x - 3.5, y + 2.3)] + thumb, 1.8)
    draw = lambda c, k, *limbs: "".join(f'<path d="{run(p)}" stroke="{c}" stroke-width="{w + k:.2f}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' for p, w in limbs)
    o = draw(C.INK, 0.84, arm, web, thumb, finger) + draw(C.SKIN_CHILD, 0, arm, web, thumb) + draw(C.INK, 0.84, (finger[0][1:], 1.8)) + draw(C.SKIN_CHILD, 0, finger, arm)
    a = math.degrees(math.atan2(3.4, -7.5))
    return o + f'<g transform="translate({x - 17:.2f},{y + 7.0:.2f}) rotate({a:.1f})"><rect x="0" y="-5.6" width="7" height="11.2" rx="1.5" fill="{C.CHILD}" stroke="{C.INK}" stroke-width="0.42"/></g>'


def step7():
    sc, it = rig(turn=0)
    pic, fr = step(7, "step-7", "Step 7: nobody touches anything. The strip is gone. A child's eye looks at the scale's display, which shows a question mark.", ALL, [], "the display shows a question mark", sc, kind="try", page=5, crop=CROP5, size=S5, reason="nothing new")
    shown(pic, fr, "? g", 4.4)
    a = fr.w(LCD_AT)
    pic.add(f'<path d="M50,50.5L{a[0] - 8.6:.2f},{a[1] + 2.2:.2f}" stroke="#ffffff" stroke-width="1.6"/><path d="M50,50.5L{a[0] - 8.6:.2f},{a[1] + 2.2:.2f}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.6 1"/>', C.eye(46, 50.5, 1.1))
    pic.add(C.boxed(23, 6, "hands off the table"))
    return pic


def step8():
    sc, it = rig(turn=1)
    pic, fr = step(8, "step-8", "Step 8: a child's hand has turned the rim one full turn to the right. The other hand steadies the nut. The screw is lower and the pointer is over the line again. The round close-up shows the gap: 4 mm wider.", ALL, [], "no reading shown", sc, kind="try", page=5, crop=CROP5, size=S5, reason="nothing new")
    shown(pic, fr, "? g", 4.4)
    u = up_at(1)
    pic.turn(fr, (0, 0, LID(u) - 4), 36, 318, 262, "screw.rim (turn right: down)", w=1.4, hs=4)
    g = fr.w((25, -14, TABLE + 18))
    pic.add(rim_hand(fr, LID(u)), C.hand(g[0], g[1], 1.4, -8, "flat"))
    zf = pic.zoom(None, (-12, 0, LID(u) + 2.4), 11, (73, 17), 13.5, sc=sc, view=(0, 0), ring=False)
    x, a = zf.w((-18.6, 0, SHELF))
    b = zf.w((-18.6, 0, LID(u)))[1]
    pic.add(two_heads(x, a, x, b, hs=1.6), C.leader(73, 36, x + 0.6, (a + b) / 2, dot=False), C.boxed(73, 36, "4 mm wider"))
    return pic


# ---------------------------------------------------------------- page 6: the result
READ = [O[f"g{t}_middle"] for t in range(5)]


def answer():
    pic = C.Picture("answer", "An example, an estimate. Five bars: " + ", ".join(f"{t} turns {g} g" for t, g in enumerate(READ)) + ". The first turn takes away the most.", size=(84, 41), page=6, kind="result", state=[], shows_answer=True)
    x0, w, y0, h = 6.6, 14.4, 30.2, 20.2
    for t, g in enumerate(READ):
        x, k = x0 + t * w, h * g / READ[0]
        pic.add(f'<rect x="{x:.2f}" y="{y0 - k:.2f}" width="10" height="{k:.2f}" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.5"/>')
        pic.add(C.text(x + 5, y0 - k - 1.6, f"{g} g", 4.4, weight=800), C.text(x + 5, y0 + 5, str(t)))
    a, b = y0 - h, y0 - h * READ[1] / READ[0]
    x = x0 + w + 5
    pic.add(f'<path d="M{x0 + 10},{a}H{x + 3}" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1"/>', C.arrow(x, a, x, b - 6.6, w=1.4, hs=3.6, colour=C.PLUM))
    pic.add(C.boxed(x + 26, a + 2.8, "the first turn"), C.boxed(x + 26, a + 9, "takes the most"), C.text(56, 5.6, "an example (estimate)"))
    pic.add(f'<path d="M{x0 - 3},{y0}H{x0 + 5 * w}" stroke="{C.INK}" stroke-width="0.7"/>', C.text(x0 + 2 * w + 5, y0 + 9.6, "full turns down"))
    return pic


P.add("magnet", lambda: C.cylinder(N["mag_d"], N["mag_t"]), MAG, id=None)
P.add("coin", lambda: C.cylinder(18.75, 1.67), "#c98a5a", id=None)


def _section():
    """the screw cut in two through its axis, at turn 0 in use: lid, rim and wall with the thread, as one solid (own frame: lid top at z = 0, down)"""
    from build123d import Plane, Polygon, extrude
    a = math.radians(90 + 90 * UP0)
    zz = np.arange(M.RIM_H, M.RIM_H + M.SCREW_L, 0.1)
    side = lambda q: [(float(M.screw_r(np.array([q % (2 * math.pi)]), z)[0]), -z) for z in zz]
    e = -(M.RIM_H + M.SCREW_L)
    p = [(-26, 0), (26, 0), (26, -M.RIM_H)] + side(a) + [(M.BORE_R, e), (M.BORE_R, -M.LID_T), (-M.BORE_R, -M.LID_T), (-M.BORE_R, e)] + [(-r, z) for r, z in side(a - math.pi)[::-1]] + [(-26, -M.RIM_H)]
    return extrude(Plane.XZ * Polygon(*p, align=None), 4, both=True)


P.add("section", _section, SCREW, id=None)


def science():
    """cut open, straight from the front; the two arrows of a panel are equally long, and to scale between the panels (the middle readings)"""
    pic = C.Picture("science", "Cut open, twice. Left, the paper gap: the magnet in the wand is close to the coin under the lid. Crowded lines run from magnet to coin. A long arrow pulls the coin up, an equally long arrow pulls the magnet down. Right, one turn later: the lines have spread out, and both arrows are much shorter.",
                    size=(84, 43), frame=False, page=6, kind="science", state=["wand", "nut", "screw", "capsule_R"], shows_answer=True)
    for i, (t, s) in enumerate(((0, "0 turns"), (1, "1 turn"))):
        sc = C.Scene(P)
        u = up_at(t)
        sc.put("wand", at=(0, 0, SHELF)), sc.put("nut", at=(0, 0, TABLE))
        put_screw(sc, u)
        sc.put("section", at=(0, 0, LID(u)))
        sc.put("magnet", at=(0, 0, SHELF + N["skin"]))
        zc = LID(u) - N["lid"]
        sc.put("capsule_R", at=(0, 0, zc), tilt=[("x", 180)])
        sc.put("coin", at=(0, 0, zc - N["floor"] - 1.67))
        sc.cut((0, 0, 0), (0, -1, 0))
        box = (0.4 + i * 42.4, 0.4, 40.8, 42.2)
        pr = C.Proj(sc, (0, 0))
        k = 27.0
        cx, cy = pr.p((2, 0, SHELF - 3.4))
        hh = k * box[3] / box[2]
        fr = C.Frame(pr, (cx - k, cy - hh, cx + k, cy + hh), box)
        pic.parts = P
        pic.under.append(C.clip(fr.draw(lw=0.38, crop=True), *box))
        pic.frames.append(fr)
        za, zb = SHELF + N["skin"], zc - N["floor"]
        for j in range(-4, 5):                              # the lines of the pull: crowded at the magnet, further apart below it
            pts = []
            for n in range(13):
                d = 13.0 * n / 12
                x = j * 2.4 * (1 + (d / 7.5) ** 1.6)
                z = za - d
                if z < zb and abs(x) < 9.4 or abs(x) > 21:
                    break
                pts.append(fr.w((x, 0, z)))
            pic.add(f'<path d="M' + " ".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="#ffffff" stroke-width="1.1"/><path d="M' + " ".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="{C.SKY}" stroke-width="0.55"/>')
        L = 15.0 * READ[t] / READ[0]
        a, b = fr.w((-17.6, 0, SHELF + 3.5)), fr.w((23.5, 0, zc - N["floor"] - 0.8))
        tails = ((a, fr.w((-10.5, 0, SHELF + 3.5))), (b, fr.w((7.6, 0, zc - N["floor"] - 0.8))))       # each arrow starts at a dot on its own body
        link = lambda col, w, rr: "".join(f'<path d="M{q[0]:.2f},{q[1]:.2f}H{x:.2f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><circle cx="{q[0]:.2f}" cy="{q[1]:.2f}" r="{rr}" fill="{col}"/>' for (x, y), q in tails)
        pic.add(link("#ffffff", 2.0, 1.6))
        pic.add(C.arrow(a[0], a[1], a[0], a[1] + L, w=1.6, hs=3.6, colour=C.PLUM), C.arrow(b[0], b[1], b[0], b[1] - L, w=1.6, hs=3.6, colour=C.PLUM))
        pic.add(link(C.PLUM, 1.1, 1.15))
        pic.add(C.boxed(box[0] + 20.4, 4.4, s))
        if i == 0:
            pic.add(C.leader(10, 11, *fr.w((-6, 0, SHELF + 3.5))), C.boxed(10, 11, "magnet"), C.leader(12.4, 38.4, *fr.w((-6, 0, zc - N["floor"] - 0.8))), C.boxed(12.4, 38.4, "steel coin"))
        else:
            x = 4 * 2.4 * (1 + (6.0 / 7.5) ** 1.6)
            pic.add(C.leader(box[0] + 20.4, 38.4, *fr.w((-x, 0, za - 6.0))), C.boxed(box[0] + 20.4, 38.4, "the magnet's pull"))
    return pic


def further():
    pic = C.Picture("further", "A graph on squared paper: five dots for 0, 1, 2, 3 and 4 turns, joined by a smooth curve. A dashed line goes up from one and a half turns to the curve, with a question mark.", size=(60, 40), page=6, kind="try", state=[], shows_answer=True)
    x0, w, y0, h = 12.6, 10.2, 28.4, 21.0
    pic.add("".join(f'<path d="M{x0 + i * w / 2:.2f},{y0}V{y0 - h - 3}" stroke="#c9d6e2" stroke-width="0.25"/>' for i in range(10)) + "".join(f'<path d="M{x0},{y0 - i * 4.6:.2f}H{x0 + 4.5 * w:.2f}" stroke="#c9d6e2" stroke-width="0.25"/>' for i in range(7)))
    from scipy.interpolate import PchipInterpolator
    f = PchipInterpolator(range(5), np.log(np.array(READ, float)))
    X = lambda t: x0 + t * w
    Y = lambda t: y0 - h * math.exp(float(f(t))) / READ[0]
    pic.add('<path d="M' + " ".join(f"{X(t):.2f},{Y(t):.2f}" for t in np.linspace(0, 4, 81)) + f'" fill="none" stroke="{C.CORAL}" stroke-width="0.9"/>')
    pic.add("".join(f'<circle cx="{X(t):.2f}" cy="{Y(t):.2f}" r="1.2" fill="{C.INK}"/>' for t in range(5)))
    pic.add(f'<path d="M{x0},{y0 - h - 4}V{y0}H{x0 + 4.6 * w}" fill="none" stroke="{C.INK}" stroke-width="0.7"/>')
    pic.add(f'<path d="M{X(1.5):.2f},{y0}V{Y(1.5):.2f}H{x0}" fill="none" stroke="{C.PLUM}" stroke-width="0.7" stroke-dasharray="1.6 1.1"/>', C.boxed(6.4, Y(1.5), "?", size=5, colour=C.PLUM))
    pic.add("".join(C.text(X(t), y0 + 4.8, str(t)) for t in range(5)), C.text(X(2), y0 + 10.0, "full turns down"), C.text(9, 6, "g"), C.boxed(X(1.5) + 11, Y(1.5) - 8, "1½ turns?", colour=C.PLUM))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-capsule": adult_capsule, "adult-slot": adult_slot, "adult-away": adult_away, "adult-pinch": adult_pinch,
        "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5a": step5a, "step-5b": step5b,
        "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"), "step-7": step7, "step-8": step8, "answer": answer, "science": science, "further": further}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
