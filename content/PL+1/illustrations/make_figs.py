#!/usr/bin/env python3
"""The pictures of the card PL+1 "Stars on the Ceiling", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/PL+1/illustrations/make_figs.py [name ...]
World frame of the CAD: the box stands on the table (z = 0), its middle at x = y = 0; the phone slides in from +y.
The stars on the ceiling are drawn from the card's own light model (experiments/PL+1/model.py): their size, how soft their
edges are and where they lie. They are drawn as somebody sees them who looks up from below.
The two printed parts are both made in one very dark filament; they are drawn lighter, in two colours, so that they stay clear.
The phone is a plain block with assumed sizes: 74 x 152 x 9 mm, its torch 30 mm from one long edge and 27 mm from the short edge.
"""
import importlib.util
import math
import os
import sys

import shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (34, 150)                          # the one viewpoint of the hero and every step
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("PL+1")
M = P.cad("experiments/PL+1/cad/pl_plus_1.py")
I = P.num("nums", lambda: dict(plough=M.plough(), ring=M.ring(), z=M.PLATE_Z, out=M.OUT, gap=M.GAP, capd=M.CAP_D, capt=M.CAP_T, foot=M.FOOT_L))
PLOUGH, RING, PZ, OUT = I["plough"], I["ring"], I["z"], I["out"]
_s = importlib.util.spec_from_file_location("pl1_model", os.path.join(ROOT, "experiments", "PL+1", "model.py"))
MODEL = importlib.util.module_from_spec(_s)
_s.loader.exec_module(MODEL)
BASE = dict(MODEL.base(), off_box=0.0)

NIGHT, WALLC, STAR, TABLE = "#1e2747", "#2f3a61", "#fff0b8", "#e6cfa6"
SLATE, CAPC = "#7286a8", C.PLUM
PT_, PW, PL_, SIDE, TOP = 9.0, 74.0, 152.0, 30.0, 27.0     # the phone (assumed)
BUMP = 2.5
CAPZ = PT_ + BUMP


# ---------------------------------------------------------------- solids
def _rr(x0, y0, x1, y1, r, z0, h):
    from build123d import Pos, RectangleRounded, extrude
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z0) * extrude(RectangleRounded(x1 - x0, y1 - y0, r), h)


def _tape():
    from build123d import Plane, Polygon as BP, Pos, extrude
    z = BUMP + I["capt"]
    p = [(-26, 0.02), (-20.5, 0.02), (-16, z), (16, z), (20.5, 0.02), (26, 0.02), (26, 0.5), (20.8, 0.5), (16.2, z + 0.5), (-16.2, z + 0.5), (-20.8, 0.5), (-26, 0.5)]
    return Pos(-6, 0, PT_) * extrude(Plane.YZ * BP(*p, align=None), 12)


P.add("star_box", lambda: M.star_box(), SLATE, label="star box")
P.add("cap", lambda: M.cap(), CAPC)
P.add("body", lambda: _rr(-SIDE, -TOP, PW - SIDE, PL_ - TOP, 9, 0, PT_), "#cdd9e6", id=None, label="phone",
      decals=[([(3 - SIDE, 3 - TOP, 0), (PW - SIDE - 3, 3 - TOP, 0), (PW - SIDE - 3, PL_ - TOP - 3, 0), (3 - SIDE, PL_ - TOP - 3, 0)], "#46506a")])
P.add("bump", lambda: _rr(-10, -19, 10, 19, 9, PT_, BUMP), "#8d9bb0", id=None)
P.add("lens", lambda: C.cylinder(12, 0.4), "#2a3040", id=None)
P.add("led", lambda: C.cylinder(7, 0.4), "#f9e07a", id=None)
P.add("tape", _tape, "#f4e6a2", id=None)
P.add("paper", lambda: C.block(210, 297, 0.4), C.PAPER, id=None, label="paper")
P.add("table", lambda: C.block(1500, 1500, 10), TABLE, id=None)
P.add("darktable", lambda: C.block(1500, 1500, 10), "#4a4a63", id=None)
P.add("darkpaper", lambda: C.block(210, 297, 0.4), "#c9cfdf", id=None)
P.add("held", lambda: C.block(210, 148, 0.6), C.PAPER, id=None, label="white paper")


def phone(sc, dy=0.0, cap=False, dz=0.4, tape=None, tilt=(), dx=0.0):
    """the phone on its screen, its torch at (dx, dy)"""
    def at(x, y, z):
        q = [x, y, z]
        if tilt:                                       # turned over: torch down
            q = [x, -y, -z]
        return (q[0] + dx, q[1] + dy, q[2] + dz)
    k = dict(tilt=list(tilt))
    b = sc.put("body", at=at(0, 0, 0), **k)
    sc.put("bump", at=at(0, 0, 0), **k)
    for y in (-11.5, 11.5):
        sc.put("lens", at=at(0, y, CAPZ), **k)
    sc.put("led", at=at(0, 0, CAPZ), **k)
    if cap:
        sc.put("cap", at=at(0, 0, CAPZ + 0.45))
    if cap if tape is None else tape:
        for x in (-22, 22):
            sc.put("tape", at=at(x, 0, 0.45))
    return b


def bench(sc, dark=False):
    """a table with its back edge level in the picture, so that the wall shows behind it"""
    n = "darkdesk" if dark else "desk"
    P.add(n, lambda: C.block(1100, 350, 10), "#5b5a78" if dark else TABLE, id=None)
    sc.put(n, at=(30, 75, -10.4), rz=VIEW[1])
    sc.put("darkpaper" if dark else "paper", at=(15, 60, -0.4))


def room(sc, dark=False):
    sc.put("darktable" if dark else "table", at=(0, 0, -10.4))
    sc.put("darkpaper" if dark else "paper", at=(15, 60, -0.4), rz=0)


# ---------------------------------------------------------------- the stars, from the light model
def _bands(holes, cap, half, n=72, levels=(0.03, 0.08, 0.16, 0.27, 0.4, 0.55, 0.72, 0.9)):
    """[(level, polygon)] in mm on the plate: where the ceiling gets at least that share of the light in the middle of one star without the cap"""
    c = (sum(h[0] for h in holes) / len(holes), sum(h[1] for h in holes) / len(holes))
    top = MODEL.light(BASE, (0, 0), [(0, 0)], False)
    H = [(x - c[0], y - c[1]) for x, y in holes]
    g = [[(-half + 2 * half * i / n, -half + 2 * half * j / n) for j in range(n + 1)] for i in range(n + 1)]
    v = [[MODEL.light(BASE, p, H, cap) / top for p in row] for row in g]
    out = []
    for L in levels:
        ps = []
        for i in range(n):
            for j in range(n):
                q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                    pts = []
                    for a, b in zip(t, t[1:] + t[:1]):
                        va, vb, pa, pb = v[a[0]][a[1]], v[b[0]][b[1]], g[a[0]][a[1]], g[b[0]][b[1]]
                        if va >= L:
                            pts.append(pa)
                        if (va >= L) != (vb >= L):
                            k = (L - va) / (vb - va)
                            pts.append((pa[0] + (pb[0] - pa[0]) * k, pa[1] + (pb[1] - pa[1]) * k))
                    if len(pts) > 2:
                        ps.append(Polygon(pts))
        u = unary_union([p.buffer(1e-4) for p in ps]).simplify(0.01) if ps else None
        out.append((L, u))
    return [(L, u) for L, u in out if u is not None and not u.is_empty]


RAW = {(k, cap): _bands(h, cap, half) for k, h, half in (("star", [(0, 0)], 3.6), ("ring", [(x - RING[0][0], y - RING[0][1]) for x, y in RING], 7.0)) for cap in (False, True)}


def light(kind, at, cap, f, sky=NIGHT, dim=1.0, scale=1.0):
    """one star or the ring as nested flat shades; f: plate point -> picture point"""
    o = []
    for L, g in RAW[(kind, cap)]:
        q = shapely.transform(g, lambda a: [f(at[0] + x * scale, at[1] + y * scale) for x, y in a])
        d = "".join("M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in list(r.coords)[:-1]) + "Z" for p in getattr(q, "geoms", [q]) if p.geom_type == "Polygon" for r in [p.exterior] + list(p.interiors))
        o.append(f'<path d="{d}" fill="{C._mix(sky, min(1, L ** 0.55 * 1.06 * dim), tuple(int(STAR[i:i + 2], 16) for i in (1, 3, 5)))}" fill-rule="evenodd"/>')
    return "".join(o)


def below(cx, cy, k):
    """the ceiling, seen by somebody who looks up: left and right change sides"""
    return lambda x, y: (cx - x * k, cy - y * k)


def plough(cap, f, **k):
    return "".join(light("star", p, cap, f, **k) for p in PLOUGH.values())


def ask(x, y, r=5.0, size=6.4):
    """a question mark in a dashed ring: here the reader looks for himself"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{WALLC}" stroke="#ffffff" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>' + C.text(x, y + size * 0.36, "?", size, weight=900, colour="#ffffff"))


def rect(x, y, w, h, c):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}"/>'


def poly(pts, c, op=1.0, stroke=None):
    return f'<path d="M{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}Z" fill="{c}" fill-opacity="{op}"' + (f' stroke="{stroke}" stroke-width="0.4" stroke-linejoin="round"' if stroke else "") + "/>"


def white(x, y, s, size=C.LAB, anchor="middle"):
    return C.text(x, y, s, size, anchor, colour="#ffffff")


# ---------------------------------------------------------------- page 1
def night_scene(name, alt, size, ceil, cap, stars, rows, crop, **k):
    """the box at the bottom, the ceiling at the top. The ceiling is drawn much closer than it is"""
    W, H = size
    pic = C.Picture(name, alt, size=size, state=["star_box"] + (["cap"] if cap else []), omitted=["cap"] if cap else [], shows_answer=False, **k)
    x0, x1, yb = ceil                                     # the back edge of the ceiling
    pic.under.append(rect(0, 0, W, H, WALLC))
    pic.under.append(poly([(0, 0), (W, 0), (x1, yb), (x0, yb)], NIGHT, stroke="#8c98c4") + f'<path d="M{x0},{yb}V{H}M{x1},{yb}V{H}" stroke="#8c98c4" stroke-width="0.4"/>')
    sc = C.Scene(P)
    bench(sc, True)
    sc.put("star_box")
    phone(sc, cap=cap)
    fr = pic.scene(sc, VIEW, crop=crop)
    a = math.radians(VIEW[1])
    rx, fx = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def up(x, y):                                         # plate mm -> the ceiling in one-point perspective; far = lower in the picture
        r, d = x * rx[0] + y * rx[1], x * fx[0] + y * fx[1]
        t = 1 / (1 + (d + rows[1]) * rows[2])
        yv = rows[3]
        return (W * rows[0] + r * rows[4] * t, yv - (yv - rows[5]) * t)
    holes = [(p, up(*p)) for p in PLOUGH.values()] + [(RING[0], up(*RING[0]))]
    for (x, y), (u, v) in holes:
        q = fr.w((x, y, PZ))
        n = 3.4 if (x, y) != RING[0] else 4.6
        for k, op in ((1, 0.15),) if stars else ((0.3, 0.05), (0.42, 0.05), (0.54, 0.05), (0.66, 0.05)):      # no stars: the light fades out below the ceiling
            X, Y = q[0] + (u - q[0]) * k, q[1] + (v - q[1]) * k
            pic.add(poly([(q[0] - 0.35, q[1]), (q[0] + 0.35, q[1]), (X + n * k, Y), (X - n * k, Y)], STAR, op))
    for x, y in list(PLOUGH.values()) + list(RING):       # every open hole shines
        q = fr.w((x, y, PZ))
        pic.add(f'<ellipse cx="{q[0]:.2f}" cy="{q[1]:.2f}" rx="{0.8 * fr.s * 1.25:.2f}" ry="{0.8 * fr.s * 0.75:.2f}" fill="{STAR}"/>')
    if stars:
        pic.add(plough(False, up))
    return pic, fr, up


def hero():
    pic, fr, up = night_scene("hero", "A dark room. On a table stands the star box, a square box with small holes in its top. A phone lies under it with its torch on. Light goes up from every hole, and seven big soft stars "
                              "shine on the ceiling, in the shape of the Plough. Beside them a question mark hides one more place. The ceiling is drawn much closer than it is.",
                              (174, 96), (30, 144, 33), False, True, (0.465, 30, 0.02, 66, 4.55, -6), ((0, 34, 101), 188), page=1, kind="cover", hides="the seven stars without the cap; the ring is hidden behind a question mark")
    u, v = up(*RING[0])
    pic.add(ask(u, v, 4.6))
    for x, y, s, w in ((26, 74, "star box", (OUT, 6, 52)), (140, 86, "phone", (0, 66, PT_ + 0.4))):
        pic.pointer(fr, x, y, s, w)
    pic.add(C.boxed(126, 8, "ceiling"), C.boxed(150, 56, "not to scale"))
    return pic


def parts():
    a, b = C.Scene(P), C.Scene(P)
    a.put("star_box"); b.put("cap")
    pic = C.Picture("parts", "The two printed parts. The star box: a square box, open below, with 14 small holes in its star plate, two long walls with feet and two short walls. The cap: a flat round disc with one tiny hole in the middle of a funnel.",
                    size=(98, 68), page=1, kind="bom", state=["star_box", "cap"], shows_answer=False)
    fr = pic.scene(a, VIEW, box=(3, 11, 58, 46))
    f2 = pic.scene(b, VIEW, box=(66, 24, 28, 22), crop=((0, 0, 1), 14 / fr.s))      # both parts at one scale
    assert abs(f2.s / fr.s - 1) < 0.02, (f2.s, fr.s)
    pic.add(C.boxed(20, 5.8, "star box ×1"), C.boxed(80, 22, "cap ×1"))
    pic.pointer(fr, 66, 7.5, "star plate", (-25, 25, PZ))
    e = fr.w((OUT, 20, 34))
    pic.add(C.leader(17, 62, *e))
    pic.pointer(fr, 17, 62, "2 short walls", (26, OUT, 32))
    q = fr.w((*RING[0], PZ))
    for c, w in (("#ffffff", 1.0), (C.INK, 0.45)):
        pic.add(f'<ellipse cx="{q[0]:.2f}" cy="{q[1]:.2f}" rx="3.2" ry="2.3" fill="none" stroke="{c}" stroke-width="{w}"/>')
    pic.add(C.leader(42, 6, q[0] + 1.6, q[1] - 2.0, dot=False), C.boxed(42, 6, "ring"))
    pic.pointer(fr, 50, 62, "foot", (-OUT + 1.2, OUT + 16, 5))
    r = M.CAP_HOLE_D / 2 + M.FUNNEL_SLOPE * (M.CAP_T - M.SKIN)              # the funnel's edge: the line ends there, without a dot
    a = math.radians(VIEW[1])
    e = f2.w((r * math.sin(a), -r * math.cos(a), I["capt"]))
    pic.add(C.leader(80, 49, *e, dot=False), C.boxed(80, 49, "tiny hole"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3
def adult_fit():
    """from above, the box cut open level: a phone whose torch is near its other long edge, 14 mm from it, tried under both short walls"""
    side = 14.0                                            # this phone's torch to its nearer long edge; the wide side is PW - side
    P.add("body2", lambda: _rr(side - PW, -TOP, side, PL_ - TOP, 9, 0, PT_), "#cdd9e6", id=None, label="phone")
    pic = C.Picture("adult-fit", "Which short wall? The star box cut open and seen from above, twice, with the same phone. Left, with a cross: the phone goes in under one short wall; its wide side stops at a long wall and the torch "
                    "is not in the middle. Right, with a tick: the phone goes in under the other short wall, and the torch is under the middle of the box.",
                    size=(80, 37), page=2, kind="inset", state=["star_box"], shows_answer=False, hides="nothing: the torch is off")
    for k, ok in ((0, False), (1, True)):
        sc = C.Scene(P)
        sc.put("star_box")
        # left: in under the short wall at +y, the wide side at the long wall at -x. Right: turned, in under the short wall at +x
        at, rz = ((0, 0, 0), -90) if ok else ((PW - side - M.INNER / 2, 0, 0), 0)
        for n, z in (("body2", 0), ("bump", 0), ("led", CAPZ)):
            sc.put(n, at=(at[0], at[1], z), rz=rz, cut=False)
        sc.cut((0, 0, 50), (0, 0, 1))
        fr = pic.scene(sc, (90, 180), box=(0.3 + 39.9 * k, 0.3, 39.5, 36.4), crop=((26, 25, 0) if ok else (6, 25, 0), 78))
        c = M.INNER / 2 + M.WALL / 2
        q = [fr.w(v) for v in ((-c, c - 3, 50), (-c, -c, 50), (c - 3, -c, 50), (c, -c + 4, 50), (c, c, 50), (-c + 4, c, 50))]
        pt = lambda v: f"{v[0]:.2f},{v[1]:.2f}"
        # the two long walls: solid and thick. The two short walls: dashed, the phone goes under them
        pic.add("".join(f'<path d="M{pt(q[0])}L{pt(q[1])}L{pt(q[2])}" fill="none" stroke="{a}" stroke-width="{w}" stroke-linejoin="round"/>' for a, w in ((C.INK, 1.9), (SLATE, 1.1))),
                f'<path d="M{pt(q[3])}L{pt(q[4])}L{pt(q[5])}" fill="none" stroke="#ffffff" stroke-width="0.8" stroke-dasharray="1.3 1.3"/>')
        m = fr.w((0, 0, 40))                               # the middle of the box
        pic.add("".join(f'<circle cx="{m[0]:.2f}" cy="{m[1]:.2f}" r="2.3" fill="none" stroke="{a}" stroke-width="{w}"/>' for a, w in (("#ffffff", 1.3), (C.INK, 0.6))))
        pic.add((C.tick if ok else C.cross)(4.8 + 39.9 * k, 32.4, 6))
        if ok:
            pic.pointer(fr, 71, 32.6, "torch", (0, 0, CAPZ))
            pic.arrow(fr, (100, 28, PT_), (57, 28, PT_), "star_box.short_wall_x (the phone goes under it)", w=1.3, hs=3.6)
            e = fr.w((c, 38, 50))
            pic.add(C.leader(56, 26.6, *e), C.boxed(56, 26.6, "short wall"))
        else:
            pic.arrow(fr, (24, 91, PT_), (24, 53, PT_), "star_box.short_wall_y (the phone goes under it)", w=1.3, hs=3.6)
            pic.pointer(fr, 27, 32.6, "long wall", (-c, 12, 50))
            pic.add(C.leader(22, 20.6, m[0], m[1] + 2.4, dot=False), C.boxed(22, 20.6, "middle"))
    pic.add(f'<path d="M40,0.3V36.7" stroke="{C.INK}" stroke-width="0.5"/>')
    return pic


def adult_cap():
    sc = C.Scene(P)
    phone(sc, cap=True, tape=False)
    sc.cut((0, 0, 0), (1, 0, 0))
    pic = C.Picture("adult-cap", "The cap on the torch, cut open and very large. The flat side lies on the phone. The funnel is on top. The tiny hole is over the middle of the torch.",
                    size=(80, 18), page=2, kind="inset", state=["cap"], shows_answer=False, hides="nothing: the torch is off")
    fr = pic.scene(sc, (0, 90), crop=((0, 0, CAPZ + 1.0), 13))
    pic.pointer(fr, 64, 4.0, "funnel up", (0, 1.5, CAPZ + 2.0))
    pic.pointer(fr, 14, 4.0, "cap", (0, -4.6, CAPZ + 1.3))
    pic.pointer(fr, 62, 14.4, "torch", (0, 2.4, CAPZ + 0.3))
    return pic


def adult_eyes():
    sc = C.Scene(P)
    bench(sc); sc.put("star_box"); phone(sc)
    pic = C.Picture("adult-eyes", "Where to look. An eye that looks down at the holes of the box is crossed out. An eye that looks up at the ceiling has a tick.",
                    size=(80, 37), page=3, kind="inset", state=["star_box"], shows_answer=False, hides="nothing: no stars drawn")
    fr = pic.scene(sc, VIEW, crop=((-8, 34, 78), 178))
    q = fr.w((2, -2, PZ))
    pic.add(f'<path d="M0.6,5H79.4" stroke="{C.INK}" stroke-width="0.9"/>', C.label(61, 11, "ceiling"))
    pic.add(C.eye(12, 14, 1.3), C.arrow(18.5, 15.5, q[0] - 3, q[1] - 2, w=1.1), C.cross(12, 23, 6))
    pic.add(C.eye(61, 25, 1.3), C.arrow(61, 19.6, 61, 12.6, w=1.1), C.tick(72, 25, 7))
    return pic


# ---------------------------------------------------------------- pages 4 and 5
def step1():
    sc = C.Scene(P)
    room(sc); b = sc.put("star_box")
    pic = C.Picture("step-1", "Step 1: the star box stands on a sheet of paper with its star plate on top. It stands on its two long walls and their feet. The two short walls end above the paper.",
                    size=(58, 47), page=4, kind="build", step=1, state=["star_box"], new=[("star_box", 1)], shows_answer=False, hides="nothing: no light yet")
    fr = pic.scene(sc, VIEW, crop=((0, 6, 55), 104))
    q = fr.w((20, -30, PZ))
    pic.arrow(fr, (q[0], 8.6), (20, -30, PZ), "star_box.star plate", w=1.5, hs=4.4)
    pic.pointer(fr, 51, 30, "foot", (-OUT + 1.2, OUT + 14, 8)); pic.pointer(fr, 7.5, 20, "foot", (OUT + 18, -OUT + 1.2, 6))
    pic.pointer(fr, 11, 42.5, "paper", (25, 42.5))
    return pic


def step2():
    pic = C.Picture("step-2", "Step 2 in three small pictures. a: a grown-up holds the phone with its torch pointing down at the table; the torch is on. b: a hand covers the torch and the phone is turned over. "
                    "c: the phone lies on its screen and slides under the short wall of the star box. The other hand holds the box by a long wall.",
                    size=(174, 36), page=4, kind="build", step=2, state=["star_box"], no_new_parts_reason="the phone is not a printed part", shows_answer=False, hides="nothing: no ceiling drawn")
    w = 57.4
    # a: torch down
    sc = C.Scene(P)
    room(sc)
    phone(sc, dz=84, tilt=[("x", 180)])
    fr = pic.scene(sc, VIEW, box=(0.3, 0.3, w, 35.4), crop=((-4, -34, 32), 92))
    a, b = fr.w((0, 0, 84 - CAPZ)), fr.w((0, 0, 0))
    r = 34 * fr.s
    e = f'<ellipse cx="{b[0]:.2f}" cy="{b[1]:.2f}" rx="{r:.2f}" ry="{r * math.sin(math.radians(VIEW[0])):.2f}" fill="#ffe27a" fill-opacity="0.75"/>'
    pic.under.append(e + poly([(a[0] - 1, a[1]), (a[0] + 1, a[1]), (b[0] + r, b[1]), (b[0] - r, b[1])], "#ffe27a", 0.5))
    s2 = C.Scene(P)                                          # the phone again, over its light
    phone(s2, dz=84, tilt=[("x", 180)])
    fr = pic.scene(s2, VIEW, box=(0.3, 0.3, w, 35.4), crop=((-4, -34, 32), 92))
    h = fr.w((40, -62, 84))
    pic.add(C.hand(h[0], h[1], 1.25, 185, "pinch", cuff=C.GROWN))
    # b: covered and turned
    sc = C.Scene(P)
    room(sc); phone(sc, dz=40)
    fr = pic.scene(sc, VIEW, box=(58.3, 0.3, w, 35.4), crop=((4, 34, 40), 88))
    h = fr.w((-1, 2, 40 + CAPZ))
    pic.add(C.hand(h[0] - 1.5, h[1] + 1.2, 1.35, 168, "flat", cuff=C.GROWN))
    c, d = fr.w((-8, 112, 40 + PT_)), fr.w((-8, 36, 40 + PT_))              # end over end: the near end goes over to the far end, as from a to b
    pic.add(C.curve_arrow(c[0], c[1], d[0], d[1], -7, w=1.3, hs=4.2))
    # c: under the box
    sc = C.Scene(P)
    room(sc); sc.put("star_box"); phone(sc, dy=8)
    fr = pic.scene(sc, VIEW, box=(116.3, 0.3, w, 35.4), crop=((-4, 52, 36), 118))
    pic.arrow(fr, (-4, 128, PT_ + 0.4), (-4, 58, PT_ + 0.4), "star_box.short_wall_y (the phone goes under it)", w=1.4, hs=4.2, short=0)
    h, g = fr.w((-26, 140, PT_)), fr.w((-OUT, 22, 48))
    pic.add(C.hand(h[0], h[1], 1.15, -38, "pinch", cuff=C.GROWN), C.hand(g[0] + 1, g[1], 1.0, 25, "flat", cuff=C.GROWN))
    for x, n in ((5, "a"), (63, "b"), (121, "c")):
        pic.add(C.badge(x, 5.2, n, r=3.3))
    pic.add(f'<path d="M58,0.3V35.7M116,0.3V35.7" stroke="{C.INK}" stroke-width="0.5"/>')
    pic.add(C.label(29, 32.8, "torch on, down"), C.label(87, 32.8, "cover, turn over"), C.label(133.5, 32.8, "slide it under"))
    return pic


def step3():
    pic = C.Picture("step-3", "Step 3: the dark ceiling, seen from below. Seven big soft stars shine on it. Beside them is a dashed ring with a question mark: how many dots are there?",
                    size=(58, 40), page=4, kind="try", step=3, state=["star_box"], omitted=["star_box"], drawn=[], shows_answer=False, hides="the ring: a question mark stands in its place")
    f = below(29, 20.5, 0.96)
    pic.under.append(rect(0, 0, 58, 40, NIGHT))
    x, y = f(*RING[0])
    pic.add(plough(False, f), ask(x, y, 5, 6.4))
    pic.add(white(x - 9, y + 1.6, "the ring", anchor="end"), white(24, 4.8, "7 big stars: the Plough"))
    return pic


def step4():
    sc = C.Scene(P)
    room(sc); phone(sc, cap=True)
    pic = C.Picture("step-4", "Step 4: the phone lies on its screen. The round cap lies over its torch, and two strips of tape hold the cap's rim. The close-up looks straight down into the cap: the pale window of the torch shows in the tiny hole.",
                    size=(64, 42), page=5, kind="build", step=4, state=["cap"], new=[("cap", 1)], chips_at="left", shows_answer=False, hides="nothing: the torch is off")
    fr = pic.scene(sc, (48, 150), crop=((-22, -1, 0), 54))
    q = fr.w((0, 0, CAPZ + 2.4))
    pic.arrow(fr, (fr.w((0, -11, CAPZ + 2.4))[0], 9.2), (0, -11, CAPZ + 2.4), "cap (down onto the torch)", w=1.5, hs=4.4)
    pic.zoom(fr, (0, 0, CAPZ + 1), 4.4, (50.5, 14), 11.5, view=(90, 150))
    pic.add(C.boxed(48, 30, "pale window"))
    pic.pointer(fr, 9, 36, "tape", (22, 4, CAPZ + I["capt"] + 0.9))
    return pic


def guess(letter, alt, draw):
    pic = C.Picture("guess-" + letter, alt, size=(54, 18), page=5, kind="guess", state=[], drawn=[], shows_answer=False, hides="three guesses, drawn alike, for one star; the ring is not drawn")
    pic.under.append(rect(0, 0, 54, 18, NIGHT))
    f = lambda cx: below(cx, 9, 2.85)
    pic.add(light("star", (0, 0), False, f(12.5)), f'<path d="M23,9H29" stroke="#ffffff" stroke-width="1.1"/><path d="M32,9l-3.6,-2.2v4.4z" fill="#ffffff"/>')
    pic.add(draw(f(41.5)))
    return pic


def guess_a():
    return guess("a", "Guess A: one star, and then nothing: a dashed empty circle.", lambda f: '<circle cx="41.5" cy="9" r="7" fill="none" stroke="#ffffff" stroke-width="0.6" stroke-dasharray="1.6 1.2"/>')


def guess_b():
    return guess("b", "Guess B: one star, and then a star of the same size, much darker.", lambda f: light("star", (0, 0), False, f, dim=0.38))


def guess_c():
    return guess("c", "Guess C: one star, and then a smaller star.", lambda f: light("star", (0, 0), False, f, scale=0.5))


def step6():
    pic, fr, up = night_scene("step-6", "Step 6: the lamp is off. The phone with the cap lies under the star box again and light goes up from the holes. On the ceiling there is only a large question mark.",
                              (58, 41), (9, 49, 15), True, False, (0.5, 30, 0.02, 34, 1.6, -4), ((0, 34, 92), 150), page=5, kind="try", step=6, hides="the ceiling: a question mark stands in its place")
    pic.add(ask(29, 8.2, 6.4, 9))
    return pic


def step7():
    sc = C.Scene(P)
    room(sc); sc.put("star_box"); phone(sc, dy=100, cap=True)
    pic = C.Picture("step-7", "Step 7: the lamp is on again. A grown-up's hand pulls the phone out from under the star box.",
                    size=(58, 29), page=5, kind="try", step=7, state=["star_box", "cap"], shows_answer=False, hides="nothing: the lamp is on, no stars")
    fr = pic.scene(sc, VIEW, crop=((-6, 96, 42), 176))
    a = fr.w((7, 140, PT_))
    pic.arrow(fr, (7, 134, PT_ + 0.4), (7, 186, PT_ + 0.4), "phone (out)", w=1.5, hs=4.4)
    h, g = fr.w((-26, 208, PT_)), fr.w((-OUT, 22, 48))
    pic.add(C.hand(h[0], h[1], 1.15, -30, "pinch", cuff=C.GROWN), C.hand(g[0] + 1, g[1], 1.0, 25, "flat", cuff=C.GROWN))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "The ceiling twice. Without the cap: seven big soft stars, and the ring is one bright smudge. With the cap: seven small stars, and the ring is seven separate dots, one in the middle and six round it.",
                    size=(114, 37), page=6, kind="science", state=["star_box", "cap"], omitted=["star_box", "cap"], drawn=[], shows_answer=True)
    pic.under.append(rect(0, 0, 114, 37, NIGHT))
    for cx, cap, t, r in ((28.5, False, "without the cap", "smudge"), (85.5, True, "with the cap", "7 dots")):
        f = below(cx, 21, 0.86)
        x, y = f(*RING[0])
        pic.add(plough(cap, f), light("ring", RING[0], cap, f), C.boxed(cx, 4.4, t), white(x - 7.5, y + 1.4, r, anchor="end"))
        pic.add(white(cx - 26.5, f(*PLOUGH["Alkaid"])[1] + 7.6, "star: about 5 cm" if cap else "star: about 12 cm", anchor="start"))
    pic.add('<path d="M57,0.3V36.7" stroke="#ffffff" stroke-width="0.7"/>')
    return pic


def science():
    """the light's way through two neighbours of the ring: lamp, plate and ceiling to one drawn-out scale"""
    pic = C.Picture("science", "Light goes in straight lines through two holes. Left: a wide torch makes two wide dots that run into one. Right: a tiny light makes two narrow dots with dark between them.",
                    size=(62, 37), page=6, kind="science", state=[], drawn=[], shows_answer=True)
    yl, yp, yc = 30.2, 21.7, 9.6
    q = (yp - yc) / (yl - yp)                                # how far the picture is thrown, drawn short; all widths keep the model's ratios
    k = 2.3 / (MODEL.INPUTS["pitch"]["value"] / 2)
    p2, h, tiny = 2.3, (BASE["hole"] - BASE["shrink"]) / 2 * k, (BASE["cap_hole"] - BASE["shrink"]) / 2 * k
    for cx, s, t in ((15.6, BASE["torch"] / 2 * k, "wide torch"), (46.4, tiny, "tiny light")):
        end = lambda x, e, g: cx + x + g * h + (x + g * h - e * s) * q
        spots = [(end(x, 1, -1), end(x, -1, 1)) for x in (-p2, p2)]
        for x, (L, R) in zip((-p2, p2), spots):
            pic.add(poly([(cx - s, yl), (cx + s, yl), (cx + x + h, yp), (cx + x - h, yp)], "#ffd84a", 0.4), poly([(cx + x - h, yp), (cx + x + h, yp), (R, yc), (L, yc)], "#ffd84a", 0.4))
            pic.add("".join(f'<path d="M{cx + e * s:.2f},{yl}L{cx + x - e * h:.2f},{yp}L{end(x, e, -e):.2f},{yc}" stroke="{C.INK}" stroke-width="0.3" fill="none"/>' for e in (-1, 1)))
        runs = [(spots[0][0], spots[1][1])] if spots[0][1] > spots[1][0] else spots
        pic.add("".join(f'<rect x="{L:.2f}" y="{yc - 2.4}" width="{R - L:.2f}" height="2.4" fill="#ffbf1f" stroke="{C.INK}" stroke-width="0.4"/>' for L, R in runs))
        seg = [(-14.2, -p2 - h), (-p2 + h, p2 - h), (p2 + h, 14.2)]
        pic.add("".join(f'<rect x="{cx + u:.2f}" y="{yp - 0.9}" width="{v - u:.2f}" height="1.8" fill="{SLATE}" stroke="{C.INK}" stroke-width="0.35"/>' for u, v in seg))
        pic.add(f'<rect x="{cx - s:.2f}" y="{yl}" width="{2 * s:.2f}" height="2.2" fill="#ffd84a" stroke="{C.INK}" stroke-width="0.5"/>', C.text(cx, 35.7, t))
    pic.add(f'<path d="M1,{yc}H61" stroke="{C.INK}" stroke-width="0.7"/>', f'<path d="M31,11V36" stroke="{C.INK}" stroke-width="0.4" stroke-dasharray="1.4 1.2"/>',
            C.text(15.6, 5.8, "one smudge"), C.text(46.4, 5.8, "two dots"), C.leader(7, 27.4, 15.6 - 2.3, 21.7), C.boxed(7, 27.4, "holes"))
    return pic


def further():
    sc = C.Scene(P)
    bench(sc); sc.put("star_box"); phone(sc, cap=True)
    sc.put("held", at=(0, 0, PZ + 100)); sc.put("held", at=(0, 0, PZ + 300), ghost=True)
    pic = C.Picture("further", "White paper is held flat 10 cm above the star box. A dashed sheet shows the second place, 30 cm above the box. An eye looks at the paper from above.",
                    size=(38, 43), page=6, kind="science", state=["star_box", "cap"], omitted=["cap"], shows_answer=False)
    fr = pic.scene(sc, (16, 150), crop=((-6, 0, 212), 192))
    return pic, fr


def further_():
    pic, fr = further()
    zb, z1, z2 = (fr.w((0, 0, z))[1] for z in (PZ, PZ + 100, PZ + 300))
    for x, z, s, lx in ((27.4, z1, "10 cm", 20.5), (31.8, z2, "30 cm", 30.6)):
        pic.add(C.arrow(x, (zb + z) / 2, x, zb, w=0.6, hs=2), C.arrow(x, (zb + z) / 2 + 1.5, x, z, w=0.6, hs=2), C.label(lx, (zb + z) / 2 + 1.4, s))
    pic.add(C.eye(17.5, 3.0, 0.7), C.arrow(17.5, 5.2, 17.5, 9.0, w=0.9, hs=2.8))
    h = fr.w((105, -20, PZ + 100))
    pic.add(C.hand(h[0] + 2, h[1] - 0.5, 0.62, 165, "flat", cuff=C.GROWN))
    return pic


FIGS = {"hero": hero, "parts": parts, "adult-fit": adult_fit, "adult-cap": adult_cap, "adult-eyes": adult_eyes, "step-1": step1, "step-2": step2, "step-3": step3,
        "step-4": step4, "guess-a": guess_a, "guess-b": guess_b, "guess-c": guess_c, "step-6": step6, "step-7": step7, "answer": answer, "science": science, "further": further_}
if __name__ == "__main__":
    for n, f in FIGS.items():
        if not ONLY or n in ONLY:
            f().save(man)
    man.write()
