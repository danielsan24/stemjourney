#!/usr/bin/env python3
"""The pictures of the card DY+4 "The Windmill Lifter", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/DY+4/illustrations/make_figs.py [name ...]
World frame = the stand's frame in the CAD: x out from the table towards the child, x = 0 the table edge, y across, z up from
the table top. The wheel sits in the pose of the CAD (nominal skewer). String is drawn thicker than it is, so that it reads.
Before page 6 no picture shows a wheel that turns or a passenger that rises.
"""
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (20, 38)                           # the one viewpoint of the build steps
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("DY+4")
M = P.cad("experiments/DY+4/cad/dy_plus_4.py")
WOOD, STICK, TAPE, CARD, PAPER, STR = "#ead9bd", "#c99a62", "#f6d767", "#dcae72", "#ffffff", C.CORAL


def nums():
    wp = M.wheel_pose(M.SKEWER_D[1])
    return dict(wx=wp.position.X, wz=wp.position.Z, a=M.tilt(M.SKEWER_D[1]), tx=M.TAIL_X, tz=M.axis_z(M.TAIL_X), L=M.SKEWER_L, fx=M.FOOT_X1, ft=M.FOOT_T, fw=M.FOOT_W,
                d0=M.Z_DRUM0, d1=M.Z_DRUM1, ztop=M.Z_TOP, g0=M.Z_GROOVE0, g1=M.Z_GROOVE1, hub=M.HUB_R, vx=M.V_X1 - M.V_T, bx=M.TAIL_X - M.BACK_T + M.BOX_L, az=M.AXIS_Z, fup=M.FORK_UP,
                flag=M.STRING_FLAG, pas=M.STRING_PASS, lift=M.LIFT_IN_DEG, r=M.TUBE_R, free=M.BLADE_FREE, bw=M.BLADE_W, sw=M.STEM_W, sl=M.STEM_L, zsl=M.Z_SLANT, zf=M.Z_FLAT, ze=M.Z_EDGE)


N = P.num("dims", nums)
SKIN2 = "#a86f4a"                         # the second hand of the card has another skin tone
M_ROLL = P.num("roll", lambda: M.ROLL)
KINDS = ("flat", "slanted", "edge")


def whole(name):
    """tools/cadfig.py can lose a face when it joins the triangles of one plane (GEOS returns an empty union). Compare every
    plane of the mesh with its drawn faces, put a lost face back, and stop if any area is still missing."""
    import shapely
    V, F, faces = P.faces(name)
    tri = V[F]
    cr = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ar = np.linalg.norm(cr, axis=1) / 2
    nor = cr / np.maximum(2 * ar, 1e-12)[:, None]
    todo, extra = set(np.flatnonzero(ar > 1e-6)), []
    while todo:
        i = max(todo, key=lambda j: ar[j])
        N0, O = nor[i], tri[i][0]
        same = [j for j in todo if nor[j] @ N0 > 0.999999 and abs((tri[j] - O) @ N0).max() < 0.002]
        todo -= set(same)
        mine = [f for f in faces if f[4] @ N0 > 0.999 and abs((f[1] - O) @ N0) < 0.05]
        if ar[same].sum() - sum(f[0].area for f in mine) < 0.5:
            continue
        U = (tri[i][1] - O) / np.linalg.norm(tri[i][1] - O)
        W = np.cross(N0, U)
        g = shapely.union_all(shapely.polygons(np.stack([(tri[same] - O) @ U, (tri[same] - O) @ W], axis=-1)), grid_size=1e-4)
        for f in mine:
            for q in getattr(f[0], "geoms", [f[0]]):
                p3 = f[1] + np.array(q.exterior.coords) @ np.array([f[2], f[3]]) - O
                g = shapely.difference(g, shapely.Polygon(np.stack([p3 @ U, p3 @ W], axis=-1)))
        for q in getattr(g, "geoms", [g]):
            if q.area > 0.5:
                extra.append((q, O, U, W, N0, max(f[5] for f in faces) + 1 + len(extra), "face"))
    P._mesh[name] = (V, F, faces + extra)
    gap = ar.sum() - sum(f[0].area for f in P._mesh[name][2])
    if extra:
        print(f"make_figs: {name}: {len(extra)} lost face(s) put back")
    if abs(gap) > 1.0:
        raise SystemExit(f"make_figs: {name}: {gap:.1f} mm2 of its surface is not drawn")


# ---------------------------------------------------------------- parts
P.add("wheel", lambda: M.wheel(), C.SKY)
P.add("stand", lambda: M.stand(), C.PLUM)
for _n in ("wheel", "stand"):
    whole(_n)
P.add("skewer", lambda: C.cylinder(3.5, 120), STICK, id=None)
for _k in KINDS:
    P.add("blade_" + _k, (lambda k: lambda: M.blade(k, 0.0, 0.5))(_k), CARD, id=None, label="blade")
P.add("blade", lambda: M.blade("flat", 0.0, 0.5), CARD, id=None)
P.add("table", lambda: _box((-230, 0), (-170, 170), (-22, 0)), WOOD, id=None)
P.add("tape_bit", lambda: _box((-0.3, 0.3), (-14, 14), (-10, 8)), TAPE, id=None)
P.add("table2", lambda: _box((-60, 720), (-110, 140), (-22, 0)), WOOD, id=None)
P.add("flag", lambda: _box((-0.5, 0.5), (0, 40), (-10, 10)), TAPE, id=None)
P.add("string", lambda: C.cylinder(2.4, 20), STR, id=None, label="string")
P.add("tape_bits", lambda: _box((0, 10), (0, 10), (0, 1)), TAPE, id=None, label="tape strip")
P.add("tape_pass", lambda: _band([(-11, 0), (-2.4, 0), (-1.5, 1.9), (1.5, 1.9), (2.4, 0), (11, 0)], 1.0, 12.0), TAPE, id=None, label="tape")
P.add("tape_top", lambda: _box((-2.9, 2.9), (-9, 9), (-11, -1)), TAPE, id=None, label="tape")
P.add("fan", lambda: _box((-0.8, 0.8), (-105, 105), (0, 297)), CARD, id=None)
P.add("floor", lambda: _box((-520, 1050), (-520, 620), (-8, 0)), "#dfe6ea", id=None)
P.add("line", lambda: _box((-16, 16), (-200, 200), (0, 0.8)), TAPE, id=None)
P.add("far_table", lambda: _box((-420, 0), (-330, 330), (-22, 0)), WOOD, id=None)
P.add("leg", lambda: _box((-20, 20), (-20, 20), (-700, -22)), WOOD, id=None)
P.add("card_load", lambda: _load(), CARD, id=None)
P.add("passenger", lambda: _box((-0.4, 0.4), (-30, 30), (-80, 0)), PAPER, id=None)
P.add("tape_back", lambda: _box((N["fx"] + 2, N["fx"] + 21), (-62, 62), (0, 0.4)) , TAPE, id=None, label="tape")
P.add("tape_step", lambda: _strip(-30, 30, N["fx"] + 2, N["fx"] + 21), TAPE, id=None, label="tape strip")
P.add("tape_over", lambda: _over(), TAPE, id=None, label="tape strip")


def _box(x, y, z):
    from build123d import Align, Box, Pos
    return Pos((x[0] + x[1]) / 2, (y[0] + y[1]) / 2, z[0]) * Box(x[1] - x[0], y[1] - y[0], z[1] - z[0], align=(Align.CENTER, Align.CENTER, Align.MIN))


def _patch(d, arc=62.0):
    """a short piece of tape on the drum, over a string of thickness d that runs round the drum: it lies on the drum on both sides of
    the string and has a bump over it. Own frame: the drum's axis is z, the middle of the piece looks along +x, the string is at z = 0"""
    from build123d import Axis, Plane, Polygon, Rot, revolve
    r0, h, t = N["r"] + 0.05, d / 2, 0.5
    low = [(r0, -5.2), (r0, -h - 0.9), (r0 + d, -h), (r0 + d, h), (r0, h + 0.9), (r0, 5.2)]
    return Rot(0, 0, -arc / 2) * revolve(Plane.XZ * Polygon(*(low + [(a + t, b) for a, b in low[::-1]]), align=None), Axis.Z, arc)


def _load():
    """a piece of card 80 x 120 mm folded in half, open a little"""
    from build123d import Plane, Polygon, extrude
    return extrude(Plane.XZ * Polygon((-0.5, 0), (0.5, 0), (5, -60), (4, -60), (0, -5), (-4, -60), (-5, -60), align=None), 40, both=True)


def _band(pts, x0, x1):
    """a strip of tape that follows the outline pts (y, z), 0.5 mm thick"""
    from build123d import Plane, Polygon, Pos, extrude
    up = [(y, z + 0.6) for y, z in pts]
    return Pos(x0, 0, 0) * extrude(Plane.YZ * Polygon(*(pts + up[::-1]), align=None), x1 - x0)


def _strip(a, b, x0, x1):
    t = N["ft"] + 0.05
    return _band([(-62, 0.05), (a - 0.7, 0.05), (a - 0.1, t), (b + 0.1, t), (b + 0.7, 0.05), (62, 0.05)], x0, x1)


def _over():
    """the second strip: over the skewer, down to the foot, across it and onto the table"""
    x0, x1 = N["bx"] + 1.5, N["vx"] - 1.5
    zs = N["az"] + (x0 + x1) / 2 * math.tan(math.radians(N["a"])) + 1.8
    t = N["ft"] + 0.05
    return _band([(-62, 0.05), (-30.7, 0.05), (-30.1, t), (-17, t), (-2.2, zs - 0.6), (0, zs), (2.2, zs - 0.6), (17, t), (30.1, t), (30.7, 0.05), (62, 0.05)], x0, x1)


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

    def tube(self, pts, d, n=12):
        q = [np.array(p, float) for p in pts]
        u = lambda v: v / np.linalg.norm(v)
        K = len(q)
        tan = [u(u(q[i] - q[max(i - 1, 0)]) + u(q[min(i + 1, K - 1)] - q[i])) if 0 < i < K - 1 else u(q[min(i + 1, K - 1)] - q[max(i - 1, 0)]) for i in range(K)]
        e = np.array([1.0, 0, 0]) if abs(tan[0][0]) < 0.8 else np.array([0, 1.0, 0])
        k0 = len(self.v)
        for p, t in zip(q, tan):
            e = u(e - t * (e @ t))
            f = np.cross(t, e)
            for j in range(n):
                a = 2 * math.pi * j / n
                self.v.append(p + d / 2 * (math.cos(a) * e + math.sin(a) * f))
        for i in range(K - 1):
            r, s = k0 + i * n, k0 + (i + 1) * n
            for j in range(n):
                k = (j + 1) % n
                self.t += [(r + j, r + k, s + k), (r + j, s + k, s + j)]
        for base, p, flip in ((k0, q[0], True), (k0 + (K - 1) * n, q[-1], False)):
            c = len(self.v)
            self.v.append(p)
            self.t += [(c, base + (j + 1) % n, base + j) if flip else (c, base + j, base + (j + 1) % n) for j in range(n)]
        return self


_n = [0]


def tube(sc, pts, d, colour=STR):
    _n[0] += 1
    nm = f"tube{_n[0]}"
    P.add(nm, Mesh().tube(pts, d), colour, id=None, label="string")
    return sc.put(nm)


# ---------------------------------------------------------------- the windmill, posed with the CAD's numbers
def wheel(sc, turn=0.0, blades=None, only=None, **k):
    """the wheel in the fork; blades: a kind of slot. The wheel is turned so that the blades always make an X."""
    rz = turn + (45.0 if blades == "edge" else 0.0)
    rz += 0.7 if blades == "edge" else 0.0      # cadfig draws a stray box round an edge blade that is seen exactly end-on
    pose = dict(tilt=[("y", -90 - N["a"])], at=(N["wx"], 0, N["wz"]))
    w = sc.put("wheel", rz=rz, **pose, **k)
    w.blades = []
    if blades:
        for i in range(4):
            if only is None or i in only:
                w.blades.append(sc.put("blade_" + blades, rz=rz + (0 if blades == "edge" else 45) + 90 * i, **pose, **k))
    return w


def skewer(sc, **k):
    return sc.put("skewer", tilt=[("y", 90 - N["a"])], at=(N["tx"], 0, N["tz"]), **k)


def wrap(w, d, angles):
    """points of a string of thickness d that lies on the drum: angle 0 = the +y side, 90 degrees = the top, 180 = the -y side"""
    n = w.R[:, 2]
    c = np.array(w.pt((0, 0, (N["d0"] + N["d1"]) / 2)))
    u = [e - (e @ n) * n for e in (np.array([0, 1.0, 0]), np.array([0, 0, 1.0]))]
    u = [e / np.linalg.norm(e) for e in u]
    return [tuple(c + (N["r"] + d / 2) * (math.cos(a) * u[0] + math.sin(a) * u[1])) for a in angles]


END = 0.93 * math.pi                      # the string's end on the drum of a lying wheel: under the tape, on the side the viewer sees


def string(sc, w, d=2.2, wound=0.0, end=True):
    """from the drum straight down; wound: mm already on the drum. Returns the world x, y of the hanging string and its z at the drum"""
    top = w.pt((0, 0, (N["d0"] + N["d1"]) / 2))
    x, y, z = top[0], N["r"] + d / 2, top[2]
    ang = lambda a, dx=0.0: (x + dx, (N["r"] + d / 2) * math.cos(a), z + (N["r"] + d / 2) * math.sin(a))
    if wound:
        pts = [ang(a, 4.6 - 9.2 * i / 119) for i, a in enumerate(np.linspace(2 * math.pi * 4, 0, 120))]
        x = pts[-1][0]
    else:
        pts = wrap(w, d, np.linspace(END, 0, 14))
        drum_tape(sc, w, d, (0, math.cos(0.8 * math.pi), math.sin(0.8 * math.pi)))
    low = z - (N["pas"] - wound)
    if end:
        tube(sc, pts + [(x, y, z - 6), (x, y, low - 8)], d)
        sc.put("flag", at=(x, y, z - (N["flag"] - wound)))
        sc.put("passenger", at=(x, y, low))
        sc.put("tape_top", at=(x, y, low))
    return x, y, z


def drum_tape(sc, w, d, look):
    """the short piece of tape that lies on the drum over the string's end; look: the world direction its middle faces"""
    nm = f"drum_tape_{d:g}"
    if nm not in P.defs:
        P.add(nm, (lambda q: lambda: _patch(q))(d), TAPE, id=None, label="tape")
    loc = w.R.T @ np.array(look, float)
    return sc.put(nm, rz=w.rz + math.degrees(math.atan2(loc[1], loc[0])), tilt=w.tilt, at=w.pt((0, 0, (N["d0"] + N["d1"]) / 2)))


def face(fr, at):
    """the drawing on the passenger: a smile and two arms up"""
    q = lambda b, c: fr.w(at(b, c))
    L = lambda *p, w=0.4: '<path d="M' + "L".join(f"{a:.2f},{b:.2f}" for a, b in (q(*r) for r in p)) + f'" fill="none" stroke="{C.INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    circ = [(13 * math.cos(t), -26 + 13 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 28)]
    smile = [(7 * math.cos(t), -26 + 7 * math.sin(t)) for t in np.linspace(math.radians(205), math.radians(335), 10)]
    eyes = "".join(f'<circle cx="{q(s, -23)[0]:.2f}" cy="{q(s, -23)[1]:.2f}" r="{max(0.22, 1.7 * fr.s):.2f}" fill="{C.INK}"/>' for s in (-5, 5))
    return L(*circ) + L(*smile) + eyes + L((0, -39), (0, -60)) + L((-18, -40), (0, -47), (18, -40)) + L((-11, -74), (0, -60), (11, -74))


def table(sc):
    return sc.put("table")


V = (22, 44)
S = (88.5, 43)                            # the steps of page 4 ...
S2 = (88.5, 50)                           # ... steps 1 and 2
T = (88.5, 36.5)                            # steps 7 and 8
TALL = (88.5, 47)
ALL = ["wheel", "stand"]


def windmill(blades=None, tapes=2, strung=True, wound=0.0, big=False, **k):
    """the whole thing at the table edge"""
    sc = C.Scene(P)
    (sc.put("far_table"), [sc.put("leg", at=(x, y, 0)) for x in (-45, -375) for y in (-285, 285)]) if big else sc.put("table")
    sc.put("stand")
    if tapes:
        sc.put("tape_step")
    if tapes > 1:
        sc.put("tape_over")
    skewer(sc)
    w = wheel(sc, blades=blades, **k)
    p = string(sc, w, wound=wound, d=5.0 if big else 2.4) if strung else None
    return sc, w, p


def dot(fr, p):
    return fr.w(p)


# ---------------------------------------------------------------- page 1
def crop_frame(pic, sc, view, at, half, box, lw=0.38, edge=True):
    """a scene cropped to a box of the picture; at = the world point in the middle, half = half its width in mm"""
    PR = C.Proj(sc, view)
    x, y = PR.p(at)
    bx, by, bw, bh = box
    fr = C.Frame(PR, (x - half, y - half * bh / bw, x + half, y + half * bh / bw), box)
    pic.parts = sc.parts
    pic.under.append(C.clip(fr.draw(crop=True, lw=lw), *box, r=0, border=False))
    pic.frames.append(fr)
    return fr


def hero():
    pic = C.Picture("hero", "The finished windmill stands at the edge of a table. A purple stand is taped to the table. A blue wheel with four card blades sits in it, in front of the table edge. "
                    "A small picture shows the whole windmill: a string hangs from the wheel, with a tape flag, and a card passenger at its end, just above the floor.",
                    size=(182, 98), page=1, kind="cover", state=ALL, shows_answer=False, hides="the wheel stands still and the passenger hangs at its starting place")
    sc, w, p = windmill("flat", turn=6)
    fr = crop_frame(pic, sc, V, (26, 0, 0), 182, (0, 0, 124, 98))
    b, c, _ = whole_scene(pic, (124, 0, 58, 98), "flat", turn=6)
    pic.add(f'<path d="M124,0V98" stroke="{C.INK}" stroke-width="0.7"/>')
    pic.pointer(fr, 26, 74, "stand", (-9, -25, N["ft"] + 0.1))
    pic.pointer(fr, 14, 50, "tape", (-73, -50, 0.7))
    pic.pointer(fr, 106, 56, "wheel", w.pt((16, 8, 0)))
    pic.pointer(fr, 106, 14, "card blade", w.pt((62, 62, 2.0)))
    X, Y, Z = c
    pic.pointer(b, 166, 45, "string", (X + 2.4, Y + 1, Z - 250))
    pic.pointer(b, 166, 60, "flag", (X, Y + 28, Z - 400))
    pic.pointer(b, 142, 78, "passenger", (X, Y - 22, Z - 612))
    return pic


def whole_scene(pic, box, blades, view=(12, 60), wound=0.0, extra=None, turn=0.0, half=None, at=(40, 0, -270), lw=0.3, only=None, loads=0):
    sc, w, p = windmill(blades, wound=wound, big=True, turn=turn, only=only)
    sc.put("floor", at=(0, 0, -700))
    if extra:
        extra(sc)
    fr = crop_frame(pic, sc, view, at, half or 440 * box[2] / box[3], box, lw)
    pic.add(face(fr, passenger_at(p, wound)))
    return fr, p, w


def passenger_at(p, wound=0.0):
    x, y, z = p[0], p[1], p[2] - N["pas"] + wound
    return lambda b, c: (x + 0.5, y + b, z + c)


def parts():
    sc = C.Scene(P)
    sc.put("wheel", at=(-46, 0, 0))
    sc.put("stand", at=(86, 0, 0))
    pic = C.Picture("parts", "The two printed parts: the wheel, a round plate with card slots and a long drum, and the stand with its fork.", size=(98, 62), page=1, kind="bom", state=ALL, new=[], shows_answer=False)
    fr = pic.scene(sc, (32, -35), room=(1, 1, 8, 1))
    for t, x in (("1 wheel", 25), ("1 stand", 74)):
        pic.add(C.boxed(x, 57, t))
    return pic


# ---------------------------------------------------------------- pages 2 and 3
def adult_cut():
    pic = C.Picture("adult-cut", "The card pieces with their sizes. A blade is 56 mm wide and 122 mm long; two corners, 21 mm wide and 12 mm long, are cut away at one short end, so that a tongue 14 mm wide is left. The passenger is 60 by 80 mm.",
                    size=(82, 46), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only card")
    k = 0.23
    x, y = 16, 9.5
    W, L, t, c = 56 * k, 122 * k, 14 * k, 12 * k
    pts = [(x, y + c), (x + (W - t) / 2, y + c), (x + (W - t) / 2, y), (x + (W + t) / 2, y), (x + (W + t) / 2, y + c), (x + W, y + c), (x + W, y + L), (x, y + L)]
    pic.add(f'<rect x="{x}" y="{y}" width="{W:.2f}" height="{c:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1"/>')
    pic.add('<path d="M' + "L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'Z" fill="{CARD}" stroke="{C.INK}" stroke-width="0.6" stroke-linejoin="round"/>')
    pic.add(C.dim(x, y + L, x + W, y + L, "56", off=-3.6), C.dim(x, y, x, y + L, "122", off=-5.5))
    pic.add(C.leader(x + W / 2, y - 3.6, x + W / 2, y + 1.6), C.text(x + W / 2 + 1, y - 4.4, "tongue 14 wide"))
    pic.add(C.leader(x + W + 7.4, y + 1.5, x + W - 2.6, y + 1.5), C.text(x + W + 8.4, y + 0.4, "cut away 21 × 12,", anchor="start"), C.text(x + W + 8.4, y + 4.8, "both sides", anchor="start"))
    pic.add(C.text(x + W / 2, y + 18, "blade"), C.text(x + W / 2, y + 23.5, "× 4"))
    px, py, pw, ph = 58, 21.4, 60 * k, 80 * k
    pic.add(f'<rect x="{px}" y="{py}" width="{pw:.2f}" height="{ph:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>')
    pic.add(C.text(px + pw / 2, py - 1.4, "passenger"), C.text(px + pw / 2, py + 14, "× 1"), C.dim(px, py + ph, px + pw, py + ph, "60", off=-3.6), C.dim(px, py, px, py + ph, "80", off=-4.4))
    pic.add(C.text(42, 33, "all sizes"), C.text(42, 37.4, "in mm"))
    return pic


def adult_skewer():
    pic = C.Picture("adult-skewer", "A wooden skewer beside a ruler. From its blunt end 12 cm are measured. The piece with the point goes in the bin.",
                    size=(82, 27.6), page=2, kind="inset", state=[], shows_answer=False, hides="nothing: only a skewer")
    k, x, y = 0.38, 5.0, 8.9
    L = 120 * k
    pic.add(C.ruler(x, y + 4.4, 13, k, h=7.4))
    pic.add(f'<rect x="{x:.2f}" y="{y - 1.1}" width="{L:.2f}" height="2.2" rx="0.4" fill="{STICK}" stroke="{C.INK}" stroke-width="0.45"/>')
    x2 = x + L + 3
    pic.add(f'<path d="M{x2:.2f},{y - 1.1}H{x2 + 16:.2f}L{x2 + 22:.2f},{y}L{x2 + 16:.2f},{y + 1.1}H{x2:.2f}Z" fill="{STICK}" stroke="{C.INK}" stroke-width="0.45" stroke-linejoin="round"/>')
    pic.add(f'<path d="M{x + L + 1.5:.2f},{y - 5}V{y + 3.6}" stroke="{C.INK}" stroke-width="0.6" stroke-dasharray="1.3 0.9"/>')
    pic.add(C.text(x + L / 2, y - 4.2, "12 cm, both ends blunt"), C.text(x2 + 12, y - 4.2, "bin"), C.arrow(x2 + 12, y + 3, x2 + 12, y + 13), f'<path d="M{x2 + 7},{y + 11.5}l1.2,6.5h7.6l1.2,-6.5" fill="none" stroke="{C.INK}" stroke-width="0.8" stroke-linejoin="round"/>')
    return pic


def adult_slots():
    sc = C.Scene(P)
    w = sc.put("wheel", rz=-68)
    pic = C.Picture("adult-slots", "The wheel stands on its closed front. Labels show the three kinds of card slot at its rim: a flat slot at the very bottom, a slanted slot just above it, and an edge slot that stands upright.",
                    size=(82, 31.5), page=2, kind="inset", state=["wheel"], shows_answer=False, hides="nothing: no blades, no wind")
    fr = pic.scene(sc, (24, 0), crop=((0, 0, 5.5), 45))
    pic.pointer(fr, 13, 27.5, "flat", mouth(w, "flat"))
    pic.pointer(fr, 14, 11, "slanted", mouth(w, "slanted"))
    pic.pointer(fr, 68, 8, "edge", mouth(w, "edge", 0, 3))
    pic.pointer(fr, 68, 44, "closed front", w.pt((24 * math.cos(math.radians(30)), 14, 0.7))) if False else None
    return pic


def mouth(w, kind, i=None, out=0.0):
    """the world point in the middle of the mouth of a slot; i: which of the four (default: the one nearest the viewer at -y)"""
    z = {"flat": N["zf"], "slanted": N["zsl"], "edge": N["ze"] + out}[kind]
    a0 = 0 if kind == "edge" else 45
    pts = [w.pt((N["hub"] * math.cos(math.radians(a0 + 90 * k)), N["hub"] * math.sin(math.radians(a0 + 90 * k)), z)) for k in range(4)]
    return min(pts, key=lambda q: q[1]) if i is None else pts[i]


def adult_setup():
    pic = C.Picture("adult-setup", "The set-up from the side. The windmill stands at the table edge. A line of tape, the fan line, lies on the floor 50 cm in front of the wheel.",
                    size=(82, 52), page=3, kind="inset", state=ALL, shows_answer=False, hides="the wheel stands still and the passenger hangs at its starting place")
    fr, p, w = whole_scene(pic, (0, 0, 82, 52), "flat", view=SIDE, at=(265, 0, -300), half=765, extra=lambda sc: sc.put("line", at=(LINE, 0, -700)))
    fifty(pic, fr)
    pic.pointer(fr, 66, 30, "fan line", (LINE, 120, -699))
    return pic


SIDE = (9, 34)
LINE = 67 + 500                           # 50 cm in front of the wheel's front


def fifty(pic, fr):
    z, y = -699, 0
    a, b = fr.w((67, y, z)), fr.w((LINE, y, z))
    u = fr.w((67, 0, 21 - 30))
    pic.add(f'<path d="M{u[0]:.2f},{u[1]:.2f}L{fr.w((67, 0, z))[0]:.2f},{fr.w((67, 0, z))[1]:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.3 1"/>')
    pic.add(C.dim(*a, *b, "50 cm"))


# ---------------------------------------------------------------- page 4: build it
def step1():
    sc = C.Scene(P)
    sc.put("table"); sc.put("stand"); sc.put("tape_step")
    pic = C.Picture("step-1", "Step 1: the stand is on the table, its front edge exactly on the table edge, the fork towards the room. One strip of tape goes across the back of its foot, onto the table on both sides.",
                    size=S2, page=4, kind="build", step=1, state=["stand"], new=[("stand", 1), ("tape_step", 1)], shows_answer=False, hides="nothing: no wheel yet")
    fr = crop_frame(pic, sc, V, (-26, 0, 14), 94, (0, 0, *S2))
    pic.pointer(fr, 72, 18, "fork", (0, 8.5, 21))
    pic.pointer(fr, 14, 38, "pocket", (N["bx"], -3.9, 12))
    pic.pointer(fr, 70, 38.5, "front edge", (0, -20, 1.2))
    pic.arrow(fr, (N["fx"] + 11, -48, 40), (N["fx"] + 11, -48, 1), "stand.tape_back", w=1.3)
    return pic


def step2():
    sc = C.Scene(P)
    sc.put("table2")
    w = sc.put("wheel", rz=30)
    e = 3.0
    zc, r = (N["d0"] + N["d1"]) / 2, N["r"] + e / 2
    a = [math.radians(v) for v in np.linspace(200, 270, 12)]
    drum_tape(sc, w, e, (math.cos(math.radians(216)), math.sin(math.radians(216)), 0))
    tube(sc, [(r * math.cos(t), r * math.sin(t), zc) for t in a] + [(30, -r + 0.5, zc - 3), (90, -r + 1, 14), (120, -r + 1, 2.2), (N["pas"] + 9, -r + 1, 2.2)], e)
    sc.put("flag", at=(N["flag"], -r - 1, 1.5), tilt=[("y", -90)])
    sc.put("passenger", at=(N["pas"], -r + 1, 2.0), tilt=[("y", -90)])
    sc.put("tape_pass", at=(N["pas"], -r + 1, 2.45))
    pic = C.Picture("step-2", "Step 2: the wheel stands on its closed front. One end of the string lies on the drum, between the two rings, with a short piece of tape over it. A tape flag is folded round the string 40 cm from the drum. 60 cm from the drum the other end lies on the passenger, with a short piece of tape over it.",
                    size=S2, page=4, kind="build", step=2, state=["wheel"], new=[("wheel", 1), ("passenger", 1), ("tape_bits", 3), ("string", 1)], shows_answer=False, hides="nothing: no blades yet")
    pic.chips_at = "right"
    fr = crop_frame(pic, sc, (34, 0), (318, 0, 121), 385, (0, 0, *S2), lw=0.3)
    draw = lambda b, c: (N["pas"] - c, -r + 1 + b, 2.6)
    pic.add(face(fr, draw))
    y0 = fr.w((0, -60, 0))[1]
    for L, off, t in ((N["flag"], 0, "40 cm"), (N["pas"], 6.2, "60 cm")):
        X0, X1 = fr.w((0, 0, 0))[0], fr.w((L, 0, 0))[0]
        pic.add(C.dim(X0, y0 + off, X1, y0 + off, t))
    z = pic.zoom(fr, (0, 0, zc), 13, (14.2, 14.2), 13.2, view=(20, -30))
    pic.pointer(z, 34.6, 18.5, "drum", (2.6, -3.0, zc + 6.6))
    pic.zoom(fr, (N["flag"], 14, 1.5), 34, (50.4, 24.6), 8.8)
    pic.pointer(fr, 62.2, 18.0, "flag", (52, 22.9))
    R, q = 9.9, (77.4, 24.6)
    zp = pic.zoom(fr, (N["pas"] + 15, -r + 1, 2), 29, q, R)
    pic.add(C._clipped(face(zp, draw), f'<circle cx="{q[0]}" cy="{q[1]}" r="{R}"/>'))
    t = zp.w((N["pas"] + 6.5, -r + 1 + 6, 3))
    pic.arrow(zp, (t[0], t[1] - 7.4), t, "tape over the string's end on the passenger", w=1.1, hs=3)
    return pic


def lifted(it, up, dx=1.0, dz=-0.5):
    """the pose while the tail goes into the pocket: the CAD's own way in (assembly_checks)"""
    h = np.array([N["bx"], 0, N["az"] + N["bx"] * math.tan(math.radians(N["a"])) + 1.75])
    a = math.radians(-up)
    R = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    it.at = R @ (it.at - h) + h + np.array([dx, 0, dz])
    it.tilt = it.tilt + [("y", -up)]
    return it


def hang(sc, w, d=2.4):
    """the string of a wheel that is not in the stand yet"""
    drum_tape(sc, w, d, (0, math.cos(0.8 * math.pi), math.sin(0.8 * math.pi)))
    pts = wrap(w, d, np.linspace(END, 0, 14))
    x, y, z = pts[-1]
    tube(sc, pts + [(x, y, z - 300)], d)


def step3():
    sc = C.Scene(P)
    sk = skewer(sc)
    w = wheel(sc)
    dx = 62
    w.at = w.at + np.array([dx, 0, dx * math.tan(math.radians(N["a"]))])
    hang(sc, w)
    pic = C.Picture("step-3", "Step 3: the wheel slides onto the skewer, its drum first. The close-up, cut open, shows the skewer's end against the closed front of the wheel.",
                    size=S, page=4, kind="build", step=3, state=["wheel"], new=[("skewer", 1)], no_new_parts_reason="the skewer is a bought thing; no printed part is added", shows_answer=False, hides="nothing: no blades yet")
    fr = crop_frame(pic, sc, V, (12, 0, 12), 136, (0, 0, *S))
    pic.arrow(fr, (62, -14, 40), (14, -14, 38), "skewer (the wheel slides along it)", w=1.4, hs=4)
    x, y = fr.w((N["tx"] + 6, 0, N["tz"]))
    pic.add(C.hand(x, y, 0.95, 176, "pinch", skin=SKIN2))
    z = C.Scene(P)
    skewer(z); wheel(z, turn=45)
    z.cut((0, 0, 0), (0, -1, 0))
    zf = pic.zoom(None, (40, 0, 21), 34, (13.4, 30.2), 11.8, sc=z, view=(6, 0))
    pic.add(C.leader(42, 38, *zf.w((65.6, 0, 21.4))), C.boxed(42, 38, "closed end"))
    return pic


def step4():
    sc, w, p = windmill(None)
    pic = C.Picture("step-4", "Step 4: the wheel's thin neck lies in the fork of the stand. A second strip of tape goes over the skewer and across the stand, onto the table on both sides. The close-up shows the way in: the skewer's tail is in the pocket, the wheel is held up a little, then its neck goes down into the fork.",
                    size=S, page=4, kind="build", step=4, state=ALL, new=[("tape_over", 1)], no_new_parts_reason="the wheel joins the stand; only a strip of tape is new", shows_answer=False, hides="nothing: no blades yet")
    fr = crop_frame(pic, sc, V, (18, 0, 9), 118, (0, 0, *S))
    z = C.Scene(P)
    z.put("table"); z.put("stand"); z.put("tape_step")
    up = 14
    lifted(skewer(z), up)
    w2 = lifted(wheel(z), up)
    hang(z, w2)
    zf = pic.zoom(None, (-4, 0, 26), 60, (71.4, 26.2), 15.8, sc=z, view=(14, 14))
    n = w2.pt((0, 0, (N["g0"] + N["g1"]) / 2))
    pic.arrow(zf, (n[0], 0, n[2] + 40), (n[0], 0, n[2] + 5), "wheel.fork_groove (down into the fork)", w=1.2, hs=3.4)
    return pic


# ---------------------------------------------------------------- the guess and page 5
NAMES = {"flat": "flat", "slanted": "slanted", "edge": "edge-on"}


def guess(k, kind, alt):
    pic = C.Picture(f"guess-{k}", alt, size=(57, 28), page=4, kind="guess", state=ALL, shows_answer=False, hides="the wheel stands still; the passenger is not in the picture")
    sc, w, p = windmill(kind)
    crop_frame(pic, sc, FRONT, (45, 0, 6), 200, (0, 0, 57, 28))
    return pic


def guess_a():
    return guess("a", "flat", "The windmill with four blades in the flat slots: every blade shows its whole broad side.")


def guess_b():
    return guess("b", "slanted", "The windmill with four blades in the slanted slots: every blade is turned like a half-open door.")


def guess_c():
    return guess("c", "edge", "The windmill with four blades in the edge slots: every blade shows only its thin edge.")


FRONT = (12, 72)


def slot_mark(fr, w, kind):
    """a thick coloured line round the mouth of the slot the blade goes into"""
    z0, roll, a0 = {"flat": (N["zf"], 0.0, 45), "slanted": (N["zsl"], M_ROLL, 45), "edge": (N["ze"], 90.0, 0)}[kind]
    c, s, ca, sa = (f(math.radians(v)) for v, f in ((roll, math.cos), (roll, math.sin), (a0, math.cos), (a0, math.sin)))
    q = []
    for u, t in ((-8.5, -1.9), (8.5, -1.9), (8.5, 1.9), (-8.5, 1.9)):
        y, z = u * c - t * s, u * s + t * c + z0
        q.append(fr.w(w.pt((N["hub"] * ca - y * sa, N["hub"] * sa + y * ca, z))))
    d = "M" + "L".join(f"{a:.2f},{b:.2f}" for a, b in q) + "Z"
    return "".join(f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{v}" stroke-linejoin="round"/>' for k, v in (("#ffffff", 1.7), (C.CORAL, 0.8)))


def slots(step, kind, alt, size=T, new=()):
    pic = C.Picture(f"step-{step}", alt, size=size, page=5, kind="try", step=step, state=ALL, new=list(new), no_new_parts_reason="the same four card blades; no printed part is added",
                    shows_answer=False, hides="the wheel stands still; only the way the blades sit is shown")
    sc, w, p = windmill(kind)
    h = 88.5 / 2 / 0.18
    fr = crop_frame(pic, sc, FRONT, (45, 108, 4), h, (0, 0, *size))
    z = C.Scene(P)
    table(z); z.put("stand"); z.put("tape_step"); z.put("tape_over"); skewer(z)
    w2 = wheel(z, blades=kind, only=(0,), turn=-45 if kind != "edge" else -45)
    string(z, w2, d=2.4)
    b = w2.blades[0]
    b.at = b.at + np.array([0, 0, 21.0])
    tall = size is TALL
    r = 19.4 if tall else 14.8
    m = w2.pt((N["hub"], 0, 0)) if kind == "edge" else mouth(w2, kind, 0)
    zf = pic.zoom(None, (m[0] - 5, 0, 50), 33, (88.5 - r - 2.2, size[1] / 2 + 3), r, sc=z, view=(34, -40))
    q = zf.w((m[0], 0, 62))
    dx = 11.6 if tall else 10.0
    pic.add(slot_mark(zf, w2, kind), C.label(min(88.5 - r - 2.2, 70.2), size[1] / 2 + 3 - r - 2.4, "seen from behind"))
    pic.arrow(zf, (q[0] + dx, q[1] - 6), (q[0] + dx, q[1] + 5.5), f"wheel.{kind}_slot (down into the slot; drawn beside the blade)", w=1.3, hs=3.6)
    return pic, fr, zf, z, w2, b, m


def step5():
    pic, fr, zf, *_ = slots(5, "flat", "Step 5: four card blades sit in the flat slots, their broad sides to the child. The close-up, seen from behind, shows the tongue of a blade going down into a flat slot at the rim, next to the closed front.", size=TALL, new=[("blade", 4)])
    cx, cy, r = 88.5 - 19.4 - 2.2, TALL[1] / 2 + 3, 19.4
    pic.add(C._clipped(C.hand(cx - 9.6, cy + 7.6, 0.95, 205, "pinch"), f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'))
    return pic


def step7():
    return slots(7, "slanted", "Step 7: the four blades sit in the slanted slots. The close-up, seen from behind, shows the tongue of a blade going down into a slanted slot, just behind the flat one.")[0]


def step8():
    return slots(8, "edge", "Step 8: the four blades sit in the edge slots, their thin edges to the child. The close-up, seen from behind, shows the tongue of a blade going down into an edge slot, between two slanted ones.")[0]


def step6():
    pic = C.Picture("step-6", "Step 6: a hand holds the big card behind the fan line, 50 cm in front of the wheel, and fans wind at the wheel. The passenger hangs at its starting place just above the floor, with a question mark beside it.", size=TALL, page=5, kind="try", step=6, state=ALL, no_new_parts_reason="nothing is added: the child fans", shows_answer=False, hides="the passenger is drawn at its starting place with a question mark")
    fr, p, w = whole_scene(pic, (0, 0, *TALL), "flat", view=SIDE, at=(275, 0, -298), half=905, extra=lambda sc: (sc.put("line", at=(LINE, 0, -700)), sc.put("fan", at=(640, 0, -120), tilt=[("y", 12)])))
    fifty(pic, fr)
    x, y = fr.w((640, -20, -108))
    pic.add(C.hand(x, y, 0.85, -38, "pinch"))
    for dz in (70, 20, -30):
        a, b = fr.w((560, 0, 20 + dz)), fr.w((120, 0, 20 + dz * 0.9))
        pic.add(C.curve_arrow(*a, *b, bend=1.2, w=0.9, hs=3, colour="#2f6fb0"))
    pic.add(C.label(fr.w((390, 0, 0))[0], fr.w((390, 0, 125))[1] + 1.2, "wind"))
    X, Y = fr.w((p[0], p[1] + 30, p[2] - N["pas"] - 30))
    pic.add(C.badge(X + 6, Y - 1, "?"))
    pic.pointer(fr, 77, 37, "fan line", (LINE, 120, -699))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Three pictures side by side. Flat blades: the wheel stands still and the passenger hangs at its starting place. Slanted blades: the wheel turns, the string is wound up, the flag is at the drum and the passenger is up. "
                    "Edge-on blades: the wheel stands still and the passenger hangs at its starting place.", size=(182, 51), page=6, kind="science", state=ALL, shows_answer=True)
    for i, kind in enumerate(KINDS):
        bx = i * 182 / 3
        up = kind == "slanted"
        fr, p, w = whole_scene(pic, (bx, 0, 182 / 3, 51), kind, view=(8, 66), at=(30, 0, -285), half=507, wound=N["flag"] if up else 0.0)
        if i:
            pic.add(f'<path d="M{bx:.2f},0V51" stroke="{C.INK}" stroke-width="0.7"/>')
        pic.add(C.boxed(bx + 47, 46.5, NAMES[kind]), (C.tick if up else C.cross)(bx + 22, 44.5, 7))
        if up:
            pts = [fr.w((70, 152 * math.cos(t), 21 + 152 * math.sin(t))) for t in np.linspace(math.radians(-32), math.radians(36), 30)]
            pic.add(C.poly_arrow(pts, w=1.3, hs=4, colour=C.CORAL))
            a, b = fr.w((p[0], 62, -580)), fr.w((p[0], 62, -230))
            pic.add(C.arrow(*a, *b, w=1.3, hs=4, colour=C.CORAL))
    return pic


BLUE = "#2f6fb0"


def science(k, kind, alt):
    """a blade seen from its tip: the wind comes from the left"""
    pic = C.Picture(f"science-{k}", alt, size=(54, 33), page=6, kind="science", state=[], shows_answer=True)
    cx, cy, L = 27, 18, 10 if kind != "slanted" else 12
    ang = {"flat": 90, "slanted": -45, "edge": 0}[kind]
    ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
    w = lambda *q, **k: C.poly_arrow(list(q), w=0.9, hs=3, colour=BLUE, **k)
    if kind == "flat":
        for y in (11, 18, 25):
            pic.add(w((5, y), (24.6, y)))
        pic.add(C.arrow(30, 18, 45, 18, w=2.2, hs=5.5, colour=C.CORAL), C.text(41, 25.5, "straight"), C.text(41, 30, "back"))
    elif kind == "slanted":
        for dx, y in ((-7, 11), (0, 18), (7, 25)):
            x = cx + dx - 1.6
            pic.add(w((5, y), (x - 2.5, y), (x - 0.6, y + 1.2), (x - 0.4, y + 3.0), (x - 0.4, y + 5.9)))
        pic.add(C.arrow(32, 17, 32, 3, w=2.2, hs=5.5, colour=C.CORAL), C.text(44.3, 7, "round"), C.text(44.3, 12, "the circle"),
                C.arrow(36.5, 21, 45.5, 21, w=1.3, hs=3.6, colour=C.CORAL), C.text(43, 27.5, "back"))
    else:
        for y in (12, 24):
            pic.add(w((5, y), (49, y)))
        pic.add(w((5, 18), (13.5, 18)))
        pic.add(C.text(27, 30.2, "slips past"))
    a, b = (cx - ux * L, cy - uy * L), (cx + ux * L, cy + uy * L)
    d = f"M{a[0]:.2f},{a[1]:.2f}L{b[0]:.2f},{b[1]:.2f}"
    pic.add(f'<path d="{d}" stroke="{C.INK}" stroke-width="3.2"/><path d="{d}" stroke="{CARD}" stroke-width="2.2"/>', C.text(4.5, 6.0, "wind", anchor="start", colour=BLUE))
    return pic


def science_a():
    return science("a", "flat", "A flat blade seen from its tip. The wind hits it full on and pushes it straight back.")


def science_b():
    return science("b", "slanted", "A slanted blade seen from its tip. The wind hits it and is turned aside, downwards in the picture. Part of the push moves the blade the other way, round the circle; a smaller arrow shows that it is also pushed back.")


def science_c():
    return science("c", "edge", "An edge-on blade seen from its tip. The wind slips past on both sides.")


def further():
    pic = C.Picture("further", "Left: a piece of card, folded in half, is taped to the lower end of the passenger. Right: the wheel with only two slanted blades, which face each other.",
                    size=(84, 35), page=6, kind="try", state=ALL, new=[], no_new_parts_reason="only folded card is added", shows_answer=True)
    sc = C.Scene(P)
    tube(sc, [(0, 0, 90), (0, 0, 0)], 2.2)
    sc.put("passenger")
    sc.put("card_load", at=(0, 0, -74))
    sc.put("tape_bit", at=(1.0, 0, -76))
    a = crop_frame(pic, sc, (10, 58), (0, 0, -56), 122, (0, 0, 38, 35))
    pic.add(face(a, lambda b, c: (0.5, b, c)))
    sc, w, p = windmill("slanted", only=(0, 2))
    crop_frame(pic, sc, FRONT, (45, 0, 6), 175, (38, 0, 46, 35))
    pic.add(f'<path d="M38,0V35" stroke="{C.INK}" stroke-width="0.7"/>')
    return pic


FIGS = [hero, parts, adult_cut, adult_skewer, adult_slots, adult_setup, step1, step2, step3, step4, guess_a, guess_b, guess_c, step5, step6, step7, step8, answer, science_a, science_b, science_c, further]
_NAME = lambda f: re.sub(r"step(\d)", r"step-\1", f.__name__).replace("_", "-")

if __name__ == "__main__":
    for f in FIGS:
        if ONLY and _NAME(f) not in ONLY:
            continue
        f().save(man)
    man.write()
