#!/usr/bin/env python3
"""The pictures of the card OP+5 "The Spinning Picture Drum", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/OP+5/illustrations/make_figs.py [name ...]
World frame: the drum's axis is z, the table z = 0, the child looks from -y, the base's tab points to +x (the grown-up's side).
The paper strip and its balls are real thin solids bent round the CAD's inner wall, ball heights from the CAD's ball_z().
view_from() draws the same drum in true perspective from the child's eye. Before page 6 no picture shows a turning drum's balls:
they are covered by a "?"; only the three guess pictures show what a child may expect.
"""
import json
import math
import os
import sys

import numpy as np
import shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cadfig as C  # noqa: E402

VIEW = (42, 24)                          # the one viewpoint of the drum in the steps
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("OP+5")
M = P.cad("experiments/OP+5/cad/op_plus_5.py")
P.features("experiments/OP+5/cad/features.json")
I = P.num("nums", lambda: dict(n=M.N, pitch=M.PITCH, h=M.PIC_H, tab=M.TAB, rin=M.R_IN, rout=M.R_OUT, floor=M.FLOOR, s0=M.SLIT_Z0, s1=M.SLIT_Z1, sw=M.SLIT_W,
                               H=M.DRUM_H, z=M.Z_DRUM, bw=M.BALL_W, bh=M.BALL_H, balls=[M.ball_z(k) for k in range(M.N)], end=M.TAB_END, ridge=M.RIDGE_X,
                               pin=M.PLATE_T + M.PIN_H, hub=M.HUB_D / 2, hubtop=M.HUB_TOP))
O = json.load(open(os.path.join(ROOT, "experiments", "OP+5", "cad", "oracle.json"), encoding="utf-8"))
EYE_UP = O["eye_above_rim_mm"][1]
HIGH = 200.0                             # step 7: the eye this far above the rim sees the paper over it
NARROW = O["looks_narrower_share"]
DARK, BALL, PAPER = C.SKY, C.PLUM, "#ffffff"
WOOD = "#e9cfa3"
P.add("drum", lambda: M.drum(), DARK)
P.add("base", lambda: M.base(), C.SUN)
S = (88.5, 50)
L6, L12 = 6 * I["pitch"], 12 * I["pitch"]


# ---------------------------------------------------------------- the paper strip as thin solids
class Mesh:
    def __init__(self):
        self.v, self.t = [], []

    def tessellate(self, tol, ang):
        class V:
            __slots__ = ("X", "Y", "Z")

            def __init__(s, p):
                s.X, s.Y, s.Z = map(float, p)
        return [V(p) for p in self.v], self.t

    def sheet(self, rows_front, rows_back):
        """a closed thin sheet from two grids of points [i][j]"""
        k0, n, m = len(self.v), len(rows_front), len(rows_front[0])
        for g in (rows_front, rows_back):
            for r in g:
                self.v += [np.array(p, float) for p in r]
        a = lambda i, j: k0 + i * m + j
        b = lambda i, j: k0 + n * m + i * m + j
        q = lambda p, r, s, t: self.t.extend([(p, r, s), (p, s, t)])
        for i in range(n - 1):
            for j in range(m - 1):
                q(a(i, j), a(i + 1, j), a(i + 1, j + 1), a(i, j + 1))
                q(b(i, j + 1), b(i + 1, j + 1), b(i + 1, j), b(i, j))
            q(a(i, 0), b(i, 0), b(i + 1, 0), a(i + 1, 0))
            q(a(i + 1, m - 1), b(i + 1, m - 1), b(i, m - 1), a(i, m - 1))
        for j in range(m - 1):
            q(a(0, j + 1), b(0, j + 1), b(0, j), a(0, j))
            q(a(n - 1, j), b(n - 1, j), b(n - 1, j + 1), a(n - 1, j + 1))
        return self


def flat(u, z, d):
    """strip lying on the table, pictures up: along u, across z, d above it"""
    return (u, z, d)


def ring(u0=0.0, r=I["rin"] - 0.4):
    """strip standing round the wall, pictures inwards; u0 is at the middle of the far wall; later boxes go to the right for the child"""
    def f(u, z, d):
        a = math.pi / 2 - (u - u0) / (r - 0.15)
        return ((r - d) * math.cos(a), (r - d) * math.sin(a), z)
    return f


_n = [0]


def put(sc, mesh, col, **k):
    _n[0] += 1
    nm = f"paper{_n[0]}"
    P.add(nm, mesh, col, id=None, label="strip")
    return sc.put(nm, **k)


def strip(sc, f, u0, u1, coloured=range(12), at=(0, 0, 0), lines=True, step=2.0, t=0.4, **k):
    """paper from u0 to u1 and the balls of every whole box in it. f: flat or ring()"""
    us = np.linspace(u0, u1, max(2, int((u1 - u0) / step) + 1))
    zs = (0, I["h"])
    put(sc, Mesh().sheet([[f(u, z, t) for z in zs] for u in us], [[f(u, z, 0) for z in zs] for u in us]), PAPER, at=at, **k)
    for b in range(12):
        c = (b + 0.5) * I["pitch"]
        if coloured is None or c - I["pitch"] / 2 < u0 - 0.1 or c + I["pitch"] / 2 > u1 + 0.1:
            continue
        A = np.linspace(-math.pi / 2, math.pi / 2, 25)
        w, h, z0 = I["bw"] / 2, I["bh"] / 2, I["balls"][b]
        gr = lambda d: [[f(c + w * math.sin(a), z0 + h * math.cos(a) * s, d) for s in (-1, 1)] for a in A * 0.985]
        put(sc, Mesh().sheet(gr(t + 0.2), gr(t + 0.05)), BALL if b in coloured else PAPER, at=at, **k)
    if lines:
        for b in range(13):
            u = b * I["pitch"]
            if u0 + 1 < u < u1 - 1:
                p, q = (np.array(f(u, z, t + 0.3)) + at for z in (0.3, I["h"] - 0.3))
                sc.line(p, q, colour="#8c959f", w=0.25, dash="0.9 0.7")


def device(sc=None, up=0.0, spin=0.0, paper=True, base=True, u0=0.0):
    sc = sc or C.Scene(P)
    b = sc.put("base") if base else None
    d = sc.put("drum", at=(0, 0, I["z"] + up), rz=spin)
    if paper:
        strip(sc, ring(u0), 0.0, L12 - 0.5, at=(0, 0, I["z"] + up + I["floor"]))
    return sc, b, d


# ---------------------------------------------------------------- flat things
def pth(g, fill, stroke=None, w=0.3, extra=""):
    if g.is_empty:
        return ""
    d = ""
    for q in getattr(g, "geoms", [g]):
        if q.geom_type != "Polygon":
            continue
        for r in [q.exterior, *q.interiors]:
            d += "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in r.coords[:-1]) + "Z"
    return f'<path d="{d}" fill="{fill}" fill-rule="evenodd"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else "") + extra + "/>"


def pencil2d(x, y, ang, L=26, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><path d="M0,0L-1.7,-5V-{L}H1.7V-5Z" fill="{BALL}" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/>'
            f'<path d="M0,0L-1.7,-5H1.7Z" fill="{WOOD}" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/><path d="M0,0L-0.7,-2.1H0.7Z" fill="{BALL}" stroke="{C.INK}" stroke-width="0.25"/></g>')


def scissors2d(x, y, ang, s=1.0, open_=14):
    """tips point along `ang` (0 = right), pivot at (x, y)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang}) scale({s})">'
    for k in (-1, 1):
        o += (f'<g transform="rotate({k * open_ / 2}) scale(1,{k})"><path d="M-3,-1.5L18,-0.2L18,0.3L-3,1.7Z" fill="#dfe3e8" stroke="{C.INK}" stroke-width="0.4" stroke-linejoin="round"/>'
              f'<path d="M-3,0L-7,2.2" stroke="{C.INK}" stroke-width="3.2"/><path d="M-3,0L-7,2.2" stroke="{C.CORAL}" stroke-width="2.4"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.INK}" stroke-width="2.5" transform="rotate(-20 -10.6 4.2)"/>'
              f'<ellipse cx="-10.6" cy="4.2" rx="4.6" ry="3" fill="none" stroke="{C.CORAL}" stroke-width="1.7" transform="rotate(-20 -10.6 4.2)"/></g>')
    return o + f'<circle r="0.8" fill="{C.INK}"/></g>'


def face(x, y, r=7.6, ang=0.0, wink=True):
    """a child's head from the side, looking to the right; (x, y) is its eye; ang: tilted down (deg)"""
    cx, cy = -(r - 2.2), 0.9
    e = (f'<path d="M-1,-0.2q1,0.9 2,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>' if wink is None else f'<circle r="{r / 9:.2f}" fill="{C.INK}"/>')
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><circle cx="{cx:.2f}" cy="{cy}" r="{r}" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{cx + r - 0.4:.2f},{cy - 0.6}q2.2,1.3 -0.2,2.6" fill="{C.SKIN_CHILD}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M{cx - r + 0.2:.2f},{cy + 1.5}A{r},{r} 0 0 1 {cx + r - 1.8:.2f},{cy - 4.6 * r / 7.6:.2f}Q{cx + r - 7.6:.2f},{cy - 5 * r / 7.6:.2f} {cx - r + 0.2:.2f},{cy + 1.5}Z" fill="#5b4636" stroke="{C.INK}" stroke-width="0.45"/>'
            f'{e}<path d="M{cx + r - 4.2:.2f},{cy + r * 0.52:.2f}q1.5,0.9 2.8,0" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/></g>')


def dashed(x0, y0, x1, y1, col=C.INK):
    d = f"M{x0:.2f},{y0:.2f}L{x1:.2f},{y1:.2f}"
    return f'<path d="{d}" stroke="#ffffff" stroke-width="1.5"/><path d="{d}" stroke="{col}" stroke-width="0.65" stroke-dasharray="1.6 1.1"/>'


def quest(x, y, r=5.0):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>' + C.text(x, y + r * 0.42, "?", r * 1.25, weight=900))


# ---------------------------------------------------------------- true perspective from the child's eye
class Eye:
    """the drum seen from an eye 300 mm from its near side, `up` mm above the rim (drum frame, z = 0 at its underside)"""

    def __init__(self, up, cx, cy, width, aim=34.0):
        self.E = np.array([0, -(I["rout"] + 300.0), I["H"] + up])
        self.f = np.array([0, 0, aim]) - self.E
        self.f = self.f / np.linalg.norm(self.f)
        self.u = np.cross([1.0, 0, 0], self.f)
        self.o, self.k = (cx, cy), 1.0
        self.k = width / 2 / abs(self.p((I["rout"], 0, 40))[0] - cx)

    def p(self, q):
        d = np.array(q, float) - self.E
        z = d @ self.f
        return self.o[0] + self.k * 300 * d[0] / z, self.o[1] - self.k * 300 * (d @ self.u) / z

    def wall(self, r, a0, a1, z0, z1):
        """a patch of a cylinder round the axis (deg)"""
        A = np.radians(np.linspace(a0, a1, 40))
        return Polygon([self.p((r * math.cos(a), r * math.sin(a), z0)) for a in A] + [self.p((r * math.cos(a), r * math.sin(a), z1)) for a in A[::-1]]).buffer(0)

    def disc(self, r, z):
        return Polygon([self.p((r * math.cos(a), r * math.sin(a), z)) for a in np.linspace(0, 2 * math.pi, 90)[:-1]])

    def ball(self, x, z, w=I["bw"], h=I["bh"]):
        """a ball on the far wall: x along the paper from its middle, z above the strip's lower edge"""
        r = I["rin"] - 0.2
        return Polygon([self.p((r * math.sin((x + w / 2 * math.cos(t)) / r), r * math.cos((x + w / 2 * math.cos(t)) / r), I["floor"] + z + h / 2 * math.sin(t))) for t in np.linspace(0, 2 * math.pi, 40)[:-1]])


def view_from(up, cx, cy, width, inside, spin=0.0, window=False, blur=False):
    """svg of the drum from the eye. inside(e) -> [(shape, fill, stroke, extra)] on the far wall's paper. window: the slits of the turning
    drum have run together into one clear band"""
    e = Eye(up, cx, cy, width)
    R, H = I["rout"], I["H"]
    reach = math.degrees(math.acos(R / -e.E[1]))
    near = e.wall(R, -90 - reach, -90 + reach, 0, H).union(e.wall(R, -90 - reach, -90 + reach, 0, 0.1))
    half = math.degrees(I["sw"] / 2 / R)
    slits = [e.wall(R, -90 + 30 * k + spin - half, -90 + 30 * k + spin + half, I["s0"], I["s1"]) for k in range(-2, 3)]
    band = e.wall(R, -90 - 74, -90 + 74, I["s0"], I["s1"])
    rim, mouth = e.disc(R, H), e.disc(I["rin"], H)
    near = near.union(rim).buffer(0.1).buffer(-0.1).difference(mouth)
    hole = band if window else Polygon() if blur else unary_union(slits)
    see = unary_union([mouth, hole])
    o = [pth(see, "#1d4a7c")]
    lay = [(e.wall(I["rin"], 90 + 30 * k + spin - half, 90 + 30 * k + spin + half, I["s0"], I["s1"]), C.BG, C.INK, "") for k in range(-2, 3)] if not (window or blur) else []
    if blur:
        lay = [(e.wall(I["rin"], 0, 180, I["s0"], I["s1"]), "#5d83ab", None, "")]
    lay += [(e.disc(I["rin"], I["floor"]), "#17406d", None, ""), (e.wall(I["rin"], 0, 180, I["floor"], I["floor"] + I["h"]), PAPER, C.INK, "")]
    for g, fill, st, ex in lay + inside(e):
        o.append(pth(g.buffer(0).intersection(see), fill, st, 0.3, ex))
    hub = [e.disc(I["hub"], z) for z in (I["floor"], I["hubtop"])]            # the closed hub stands in the middle of the floor
    o.append(pth(unary_union(hub).convex_hull.intersection(see), "#17406d", C.INK, 0.3))
    o.append(pth(hub[1].intersection(see), "#2f6cae", C.INK, 0.3))
    if window:
        o.append(pth(band, DARK, None, extra=' fill-opacity="0.13"'))
    o.append(pth(near.difference(hole), DARK, C.INK, 0.45))
    o.append(pth(rim.difference(mouth), "#4a86c5", C.INK, 0.3))
    if blur:
        o.append(pth(band.difference(mouth), "#17406d", None, extra=' fill-opacity="0.22"'))
    if window:
        o.append(pth(band, "none", C.INK, 0.4))
    return "".join(o), e


def balls_still(shift=0.0):
    def f(e):
        return [(e.ball((k * I["pitch"]) + shift, I["balls"][(6 + k) % 12]), BALL, C.INK, "") for k in range(-3, 4)]
    return f


ALL = ["drum", "base"]


# ---------------------------------------------------------------- page 1
def hero():
    sc, b, d = device()
    pic = C.Picture("hero", "The finished drum on its base. A dark blue drum with slits all round its wall stands on a yellow base with a long tab. "
                    "Inside, a white paper strip with purple balls stands against the wall, below the slits. A grown-up's hand holds the tab.",
                    size=(182, 94), page=1, kind="cover", state=ALL, shows_answer=False, hides="the drum stands still: no motion and no smear is drawn")
    fr = pic.scene(sc, VIEW, room=(0, 40, 1, 40))
    x, y = fr.w((94, 2, 3))
    pic.add(C.hand(x + 2, y - 0.5, 1.9, 4, "flat", cuff=C.GROWN))
    for X, Y, n, at in ((22, 14, "rim", d.pt((-I["rin"] - 0.8, 0, I["H"]))), (22, 36, "slits", d.pt((-I["rout"] * 0.5, -I["rout"] * 0.866, 34.5))), (22, 60, "drum", d.pt((-I["rout"] * 0.7, -I["rout"] * 0.714, 14))),
                        (152, 16, "paper strip", d.pt((14, 40.9, 21))), (152, 40, "tab", (78, 6, 3)), (98, 87, "base", (44, -13, 3))):
        pic.pointer(fr, X, Y, n, at)
    return pic


def parts():
    sc = C.Scene(P)
    sc.put("drum", at=(-62, 6, 0))
    sc.put("base", at=(38, 0, 0))
    pic = C.Picture("parts", "The two printed parts side by side: the drum, open at the top, and the base with its pin and its tab.", size=(98, 52), page=1, kind="bom", state=ALL, shows_answer=False)
    fr = pic.scene(sc, (38, 0), room=(0, 1, 7, 1))
    pic.add(C.boxed(fr.w((-62, 0, 0))[0], 46.5, "drum ×1"))
    pic.add(C.boxed(fr.w((66, 0, 0))[0], 46.5, "base ×1"))
    pic.pointer(fr, fr.w((62, 0, 0))[0], 9, "pin", (38, -5, 14))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def the_strip():
    """the CAD's own strip at true size, with a size line under it; nothing is scaled"""
    src = open(os.path.join(ROOT, "experiments", "OP+5", "strip.svg"), encoding="utf-8").read()
    x0, x1 = 3.0, 3.0 + O["strip_half_with_tab_mm"]
    body = src[src.index("<g "):src.rindex("</svg>")]
    body += C.dim(x0, 67.2, x1, 67.2, "14.4 cm: measure it on your copy")
    head = '<svg xmlns="http://www.w3.org/2000/svg" width="150mm" height="70mm" viewBox="0 0 150 70"><title>The picture strip at true size, in two halves. Half A has boxes 1 to 6 and tab A, half B has boxes 7 to 12 and tab B. Each box holds one ball, a little higher or lower than the one before.</title>'
    open(os.path.join(HERE, "strip.svg"), "w", encoding="utf-8").write(head + body + "</svg>\n")
    man.add(dict(file="strip.svg", min_text_pt=round(3.9 * C.PT, 2), page=2, kind="inset", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
                 hides="twelve still drawings; nothing turns"))


def adult_fit():
    sc, b, d = device(up=34, paper=False)
    pic = C.Picture("adult-fit", "The empty drum goes straight down onto the pin of the base. A close-up shows the pin's small tip.", size=(82, 50), page=2, kind="inset", state=ALL, shows_answer=False, hides="an empty drum")
    fr = pic.scene(sc, (12, 24), box=(9, 2.5, 45, 45))
    pic.arrow(fr, (-58, 0, 92), (-58, 0, 52), "drum (beside it: straight down onto the pin)", w=1.4, hs=4)
    z = C.Scene(P)
    z.put("base")
    pic.zoom(fr, (0, 0, I["pin"] - 4), 10, (66, 18), 13.5, sc=z)
    pic.add(C.boxed(66, 38.5, "pin's tip"))
    return pic


def adult_seats():
    """from above, true to scale: who is where"""
    sc, b, d = device(u0=0)
    pic = C.Picture("adult-seats", "Seen from above. The child sits in front of the drum. The tab points to the grown-up, who sits at the side, holds the tab flat with one hand and pushes the rim from the side with a finger of the other. An arrow shows the drum turning.",
                    size=(82, 58), page=3, kind="inset", state=ALL, shows_answer=False, hides="the paper is seen from above, edge on; no ball can be seen")
    fr = pic.scene(sc, (90, 0), box=(12, 8, 46, 31))
    x, y = fr.w((86, 0, 3))
    pic.add(C.hand(x, y + 1, 1.5, -12, "flat", cuff=C.GROWN))
    a = math.radians(38)
    x, y = fr.w((I["rout"] * math.cos(a), I["rout"] * math.sin(a), 76))
    pic.add(C.hand(x, y, 1.5, 24, "point", cuff=C.GROWN))
    pic.turn(fr, (0, 0, 76), 27, 40, 170, "drum turns (inside the rim)", w=1.4, hs=4)
    cx = fr.w((0, 0, 0))[0]
    pic.add(C.boxed(66, 43.5, "grown-up"), C.boxed(cx, 53, "child looks from here"))
    pic.add(C.arrow(cx, 49, cx, 41, w=1.4, hs=4))
    pic.arrows.append({"target": "drum, from the child's side", "tip_gap_mm": 1.0})
    return pic


def adult_light():
    """side view at one scale: eye, drum, lamp"""
    sc, b, d = device()
    sc.cut((0, 0, 0), (1, 0, 0))
    pic = C.Picture("adult-light", "Seen from the side. The child's eye is 30 cm from the drum. A lamp on the ceiling shines into the open drum from above.", size=(82, 44), page=3, kind="inset",
                    state=ALL, shows_answer=False, hides="the drum stands still")
    k = 0.155
    fr = pic.scene(sc, (0, 90), box=(65.5, 40 - 76 * k - 0.4, 92 * k, 76 * k), region=(-46, 0, 46, 76), lw=0.28)
    pic.add(f'<path d="M1,40H81" stroke="{C.INK}" stroke-width="0.6"/>')
    ex, ey = fr.w((0, -I["rout"] - 300, I["z"] + I["H"] + EYE_UP))
    X, Y = fr.w((0, -I["rout"], 40))
    pic.add(face(ex, ey, 7.6, 12))
    pic.add(C.dim(ex, 36, X, 36, "30 cm"))
    lx, ly = fr.w((0, 0, 0))[0], 9
    pic.add(f'<path d="M{lx:.2f},1V{ly - 4}" stroke="{C.INK}" stroke-width="0.7"/><path d="M{lx - 7:.2f},{ly}Q{lx:.2f},{ly - 9} {lx + 7:.2f},{ly}Z" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.45"/>')
    for q in (-3.5, 0, 3.5):
        pic.add(f'<path d="M{lx + q:.2f},{ly + 2}L{lx + q * 0.9:.2f},{fr.w((0, 0, 82))[1]:.2f}" stroke="{C.SUN}" stroke-width="0.8" stroke-dasharray="2 1.2"/>')
    pic.add(C.text(lx - 9, 8, "steady light", anchor="end"))
    return pic


# ---------------------------------------------------------------- page 4: build
def lay(sc, y, half, coloured):
    a = 0 if half == "A" else 6
    strip(sc, flat, a * I["pitch"], a * I["pitch"] + L6 + I["tab"], coloured, at=(-a * I["pitch"], y, 0))


def tab_text(pic, fr, x, y, s):
    X, Y = fr.w((x, y, 1))
    pic.add(C.text(X, Y + 1.4, s, weight=500))


def numbers(pic, fr, y, first):
    for i in range(6):
        X, Y = fr.w(((i + 0.5) * I["pitch"], y + I["h"], 1))
        pic.add(C.text(X, Y - 1.3, str(first + i), weight=600))


def step1():
    sc = C.Scene(P)
    lay(sc, 38, "A", range(6))
    lay(sc, 0, "B", range(6, 9))
    pic = C.Picture("step-1", "Step 1: the two halves of the strip, still on the copied page. The balls get the same dark colour, one after another. The paper round them stays white.", size=S, page=4, kind="build", step=1,
                    state=[], no_new_parts_reason="only the paper strip", shows_answer=False, hides="still drawings on paper")
    fr = pic.scene(sc, (90, 0), box=(2.4, 7.5, 83.7, 36.5))
    pic.under.insert(0, '<rect x="0" y="0" width="88.5" height="50" fill="#ffffff"/>')
    x, y = fr.w((3.55 * I["pitch"], I["balls"][9] - 1, 1))
    pic.add(pencil2d(x, y, 128, 22), C.hand(x + 11.5, y + 9, 1.35, -38, "pinch"))
    y9 = fr.w((0, 6, 1))[1]
    pic.arrow(fr, (fr.w((0.5 * I["pitch"], 0, 1))[0], y9), (fr.w((2.7 * I["pitch"], 0, 1))[0], y9), "strip, the next ball", w=1.2, hs=3.6)
    numbers(pic, fr, 38, 1)
    numbers(pic, fr, 0, 7)
    for h, y in (("A", 50), ("B", 12)):
        tab_text(pic, fr, L6 + 3, y, h)
    return pic


def step2():
    sc = C.Scene(P)
    lay(sc, 48, "A", range(12))
    lay(sc, 0, "B", range(12))
    pic = C.Picture("step-2", "Step 2: half A is cut out, with its tab still on. Scissors in a grown-up's hand now cut along the outside line of half B.", size=S, page=4, kind="build", step=2,
                    state=[], no_new_parts_reason="only the paper strip", shows_answer=False, hides="still drawings on paper")
    fr = pic.scene(sc, (90, 0), box=(2.4, 1.6, 83.7, 42.6))
    y1 = fr.w((0, I["h"] + 9, 0))[1]
    pic.under.insert(0, f'<rect x="0" y="{y1:.2f}" width="88.5" height="{50 - y1:.2f}" fill="#ffffff"/><path d="M0,{y1:.2f}H88.5" stroke="{C.INK}" stroke-width="0.35"/>')
    numbers(pic, fr, 0, 7)
    for h, y in (("A", 64), ("B", 12)):
        tab_text(pic, fr, L6 + 3, y, h)
    x, y = fr.w((3.6 * I["pitch"], 0, 0))
    pic.add(scissors2d(x, y, 180, 0.95), C.hand(x + 11, y, 1.15, -4, "pinch", cuff=C.GROWN))
    pic.arrow(fr, (x - 19, y), (4.5, y), "strip, along the outside line", w=1.3, hs=3.8)
    pic.pointer(fr, 62, fr.w((0, 48, 0))[1] + 4, "the tab stays on", (L6 + 3, 50.5, 0.5))
    return pic


def step3():
    sc = C.Scene(P)
    a = 5.0
    strip(sc, flat, -0.0, L6 + I["tab"], range(12), at=(0, 0, 0))
    strip(sc, flat, L6, L12 + I["tab"], range(12), at=(0, 0, 0.7))
    pic = C.Picture("step-3", "Step 3: the two halves joined. Tab A lies hidden behind the first box of the other half, and the two boxes touch. A small picture shows the back: a strip of tape lies over the join.", size=S, page=4, kind="build", step=3,
                    state=[], no_new_parts_reason="only the paper strip and tape", shows_answer=False, hides="still drawings on paper")
    fr = pic.scene(sc, (90, 0), box=(2, 3, 84.5, 22), crop=((L6, 12, 0), 62))
    (x0, y0), (x1, y1) = fr.w((L6 + 0.4, 23, 2)), fr.w((L6 + I["tab"], 1, 2))
    pic.add(f'<path d="M{x0:.2f},{y0:.2f}H{x1:.2f}V{y1:.2f}H{x0:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.45" stroke-dasharray="1.1 0.8"/>')
    pic.add(C.leader(66, 30, (x0 + x1) / 2, y1 - 1.6), C.boxed(66, 30.5, "tab A is behind"))
    xj, yj = fr.w((L6 - 1, 0, 1))
    pic.arrow(fr, (xj - 26, yj + 3), (xj, yj + 3), "strip, tab A slides behind the other half", w=1.3, hs=3.8)
    # the back
    z = C.Scene(P)
    strip(z, lambda u, q, d: (-u, q, -d), L6 - 34, L6 + I["tab"], (), lines=False)
    strip(z, lambda u, q, d: (-u, q, -d - 0.7), L6, L6 + 36, (), lines=False)
    fb = C.Frame(C.Proj(z, (90, 0)), (-L6 - 36, -2, -L6 + 34, 26), (4, 33, 40, 16))
    pic.under.append(fb.draw())
    X, Y = fb.w((-L6 - 6, 3, 0))
    X1, Y1 = fb.w((-L6 + 8, 21, 0))
    X0 = fb.w((-L6 - 14, 3, 0))[0]
    pic.add(f'<rect x="{X0:.2f}" y="{Y1:.2f}" width="{X1 - X0:.2f}" height="{Y - Y1:.2f}" fill="#f4e3a6" fill-opacity="0.9" stroke="{C.INK}" stroke-width="0.4"/>')
    pic.add(C.leader(52, 43, X1 - 2, (Y + Y1) / 2), C.text(53, 44.4, "tape at the back", anchor="start"))
    return pic


def step4():
    sc = C.Scene(P)
    u0 = 0.0
    d = sc.put("drum")
    strip(sc, ring(u0), 0.0, L12 - 0.5, at=(0, 0, I["floor"]))
    pic = C.Picture("step-4", "Step 4: the strip stands in the drum, pictures inwards, on the floor and under the slits. A close-up shows tab B sliding behind the strip's other end.", size=S, page=4, kind="build", step=4,
                    state=["drum"], new=[("drum", 1)], shows_answer=False, hides="the drum stands still")
    fr = pic.scene(sc, (46, 0), box=(2, 9, 50, 39))
    z = C.Scene(P)
    strip(z, ring(0.0, I["rin"] - 3.2), 0.0, 40, at=(0, 0, 0))
    strip(z, ring(0.0, I["rin"]), -34, 0.1, at=(0, 0, 0), lines=False)
    f = ring(0.0, I["rin"])
    # box 12 with its ball, then tab B a little way out, so that the slide can be seen
    strip(z, lambda u, q, t: f(u - L12, q, t), 11 * I["pitch"], L12 + 0.1)
    strip(z, f, 0.0, I["tab"], lines=False)
    zz = pic.zoom(fr, d.pt((0, I["rin"], I["floor"] + 12)), 19, (68.5, 28.5), 18.5, sc=z, view=(38, 0))
    return pic, fr, zz, d


def step5():
    sc, b, d = device(up=0)
    pic = C.Picture("step-5", "Step 5: the drum hangs on the pin of the base. A close-up, cut open, shows the pin inside the hub under the drum, and the air between drum and base.", size=S, page=4, kind="build", step=5,
                    state=ALL, new=[("base", 1)], shows_answer=False, hides="the drum stands still")
    fr = pic.scene(sc, VIEW, box=(2, 14, 52, 34))
    x, y = fr.w((0, 0, 76))
    pic.arrow(fr, (x, 9.2), (0, 0, I["z"] + 40), "drum (straight down on the pin)", w=1.5, hs=4.2)
    z = C.Scene(P)
    z.put("base")
    z.put("drum", at=(0, 0, I["z"]))
    z.cut((0, 0, 0), (0, -1, 0))
    zz = pic.zoom(None, (0, 0, 14), 19, (69.5, 25), 17.5, sc=z, view=(4, 0))
    return pic, zz


# ---------------------------------------------------------------- page 5: try
def step6():
    sc, b, d = device()
    sc.cut((0, 0, 0), (1, 0, 0))
    pic = C.Picture("step-6", "Step 6, left: seen from the side, cut open. The child's eye is 30 cm from the drum and 10 cm above the rim. A dashed line goes from the eye down through a near slit to the strip on the far wall. "
                    "Right: what the child sees while the drum stands still: thin slices of the balls through the slits, from the bottom edge of the strip to its top edge.",
                    size=(182, 41), page=5, kind="try", step=6, state=ALL, no_new_parts_reason="the same drum", shows_answer=False, hides="the drum stands still")
    k = 0.166
    fr = pic.scene(sc, (0, 90), box=(101, 37.6 - 76 * k, 92 * k, 76 * k), region=(-46, 0, 46, 76), lw=0.32)
    pic.under.insert(0, f'<path d="M1,38H124" stroke="{C.INK}" stroke-width="0.6"/>')
    E = (0, -I["rout"] - 300, I["z"] + I["H"] + EYE_UP)
    ex, ey = fr.w(E)
    far = (0, I["rin"] - 0.6, I["z"] + I["floor"] + I["h"] / 2)
    fx, fy = fr.w(far)
    pic.add(dashed(ex, ey, fx, fy))
    pic.add(face(ex, ey, 7.2, 14))
    nx = fr.w((0, -I["rout"], 0))[0]
    pic.add(C.dim(ex, 34, nx, 34, "about 30 cm"))
    ry, tx = fr.w((0, 0, I["z"] + I["H"]))[1], nx - 8
    pic.add(f'<path d="M{nx:.2f},{ry:.2f}H{tx - 1.5:.2f}M{ex + 3:.2f},{ey:.2f}H{tx + 1.5:.2f}" stroke="{C.INK}" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>')
    pic.add(C.dim(tx, ry, tx, ey, "about 10 cm"))
    pic.add(C.text(103, 5.8, "strip on the far wall", anchor="middle"), C.leader(116, 7.8, fx, fy))
    body, e = view_from(EYE_UP, 154, 23.0, 30, balls_still())
    pic.add(f'<path d="M126,1V40" stroke="{C.INK}" stroke-width="0.4"/>', C.text(154, 5.8, "you see this"), body)
    # the clear path really is clear: the line passes the near wall inside a slit
    t = 300.0 / (300 + I["rout"] + I["rin"])
    zn = E[2] + (far[2] - E[2]) * t - I["z"]
    assert I["s0"] + 3 < zn < I["s1"] - 3, zn
    return pic


def guess(which):
    alt = {"a": "Guess A: through the turning drum only a grey smear.", "b": "Guess B: the balls race round, one behind the other; an arrow points sideways.", "c": "Guess C: every ball hops on its own spot; an arrow up and down at each ball."}[which]
    pic = C.Picture(f"guess-{which}", alt, size=(56, 23.5), page=5, kind="guess", state=ALL, drawn=ALL, shows_answer=False, hides="one of three equal guesses")
    xs = [-26, 0, 26]

    def ins(e):
        if which == "a":
            return [(e.wall(I["rin"] - 0.2, 8, 172, I["floor"] + 3, I["floor"] + 21), "#aab1ba", None, "")]
        zs = {"b": (12, 12, 12), "c": (12, 12, 12)}[which]
        return [(e.ball(x, z, 9, 9), BALL, C.INK, "") for x, z in zip(xs, zs)]
    body, e = view_from(EYE_UP, 28, 11.8, 42, ins, window=True)
    pic.add(body)
    if which == "b":
        for a, b in ((-19, -8), (7, 18)):
            pic.add(C.arrow(*e.p((a, 40, 13.6)), *e.p((b, 40, 13.6)), w=1.0, hs=2.8))
    if which == "c":
        for x in xs:
            X, Y = e.p((I["rin"] * math.sin(x / I["rin"]), I["rin"] * math.cos(x / I["rin"]), 13.6))
            for s in (-1, 1):
                pic.add(C.arrow(X, Y + s * 3.2, X, Y + s * 6.8, w=0.9, hs=2.4))
    return pic


def turning(name, step, alt, eye_hi):
    """true to scale: the eye stands at its real place in the world of the CAD (30 cm away; HIGH or EYE_UP above the rim). The drum is
    drawn see-through, so that the line of sight can be followed to the paper on the far wall; the paper has no balls: a "?" stands for them"""
    top = I["z"] + I["H"]
    up = HIGH if eye_hi else EYE_UP
    E = np.array([0, -I["rout"] - 300, top + up])
    T = np.array([0, I["rin"] - 0.6, I["z"] + I["floor"] + I["h"] * (0.75 if eye_hi else 0.5)])
    at = lambda y: E + (T - E) * (y - E[1]) / (T[1] - E[1])
    if eye_hi:
        assert at(-I["rin"])[2] > top + 3, "the line passes over the near rim"
    else:
        assert I["s0"] + 3 < at(-I["rout"])[2] - I["z"] < I["s1"] - 3, "the line passes through the near slit"
    sc = C.Scene(P)
    sc.put("base")
    d = sc.put("drum", at=(0, 0, I["z"]), see=True)
    strip(sc, ring(), 0.0, L12 - 0.5, coloured=None, at=(0, 0, I["z"] + I["floor"]), lines=False)
    pic = C.Picture(name, alt, size=(88.5, 43), page=5, kind="try", step=step, state=ALL, no_new_parts_reason="the same drum", shows_answer=False, hides="the paper is drawn blank; a question mark stands for what the turning drum shows")
    k, view = 0.122, (14, 62)
    fr = C.Frame(C.Proj(sc, view), (-80, -70, 80, 150), (54 - 80 * k, 35.6 - 150 * k, 160 * k, 220 * k))
    pic.parts = sc.parts
    pic.under.append(fr.draw(lw=0.32))
    pic.frames.append(fr)
    a, b = fr.w((0, E[1], 0)), fr.w((0, -I["rout"], 0))
    pic.add(C.dim(*a, *b, "about 30 cm"))
    yd = -I["rout"] - 78
    q0, q1 = fr.w((0, yd, top)), fr.w((0, yd, top + up))
    ex, ey = fr.w(E)
    pic.add("".join(f'<path d="M{u[0]:.2f},{u[1]:.2f}L{v[0]:.2f},{v[1]:.2f}" stroke="{C.INK}" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>' for u, v in ((fr.w((0, -I["rout"], top)), q0), (fr.w(E + [0, 24, 0]), q1))))
    tx, ty = fr.w(T)
    sx, sy = fr.w(at(E[1] + 22))
    pic.add(dashed(sx, sy, tx, ty), C.dim(*q0, *q1, "").replace(C.label((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2 + C.LAB * 0.36, ""), ""), C.label(q0[0] + 13.6, 18.5 if eye_hi else 19.4, "about 20 cm" if eye_hi else "about 10 cm"), f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.8" fill="{C.INK}"/>')
    pic.add(face(ex, ey, 6.0, 26 if eye_hi else 14))
    x, y = fr.w((100, 0, 3))
    pic.add(C.hand(x + 1.6, y + 0.2, 0.8, -14, "flat", cuff=C.GROWN))
    g = math.radians(50)
    x, y = fr.w((I["rout"] * math.cos(g), I["rout"] * math.sin(g), top))
    pic.add(C.hand(x, y, 0.85, 24, "point", cuff=C.GROWN))
    pic.turn(fr, (0, 0, 16), I["rout"] + 3, -92, 8, "drum turns", w=1.1, hs=3.2)
    pic.add(C.text(72.4, 6.6, "over the rim" if eye_hi else "through a slit"), quest(72.8, 12.6, 3.9))
    return pic


# ---------------------------------------------------------------- page 6
def answer():
    pic = C.Picture("answer", "Left: over the rim, the balls of the turning drum have run into one long purple smear. Right: through the slits, six round balls stand side by side, sharp, each a little higher or lower than the next, with an arrow up and down at each.",
                    size=(182, 41), page=6, kind="science", state=ALL, drawn=ALL, shows_answer=True)

    def smear(e):
        lo = e.wall(I["rin"] - 0.2, 10, 170, I["floor"] + 1.7, I["floor"] + 22.3)
        o = [(lo, "#d9cbe6", None, "")]
        sm = O["smear_over_the_top_mm_5_50_95"][1]
        for k in range(-3, 4):
            o.append((e.ball(k * I["pitch"], I["balls"][(6 + k) % 12], I["bw"] + sm, I["bh"]), BALL, None, ' fill-opacity="0.28"'))
        return o

    def row(e):
        s = I["pitch"] * NARROW
        return [(e.ball((k - 2.5) * s, I["balls"][(k + 1) % 12], I["bw"] * NARROW, I["bh"]), BALL, C.INK, "") for k in range(6)]
    b, e = view_from(330, 46, 21.5, 44, smear, blur=True)
    pic.add(b)
    b, e = view_from(EYE_UP, 136, 20.5, 65, row, window=True)
    pic.add(b, f'<path d="M91,1V40" stroke="{C.INK}" stroke-width="0.4"/>')
    s = I["pitch"] * NARROW
    for k in range(6):
        x = (k - 2.5) * s
        X, Y = e.p((I["rin"] * math.sin(x / I["rin"]), I["rin"] * math.cos(x / I["rin"]), I["floor"] + I["balls"][(k + 1) % 12]))
        r = 8 * 65 / 91.6 / 2 * 0.8 + 0.5
        for q in (-1, 1):
            pic.add(C.arrow(X, Y + q * (r + 0.2), X, Y + q * (r + 3.7), w=0.8, hs=2.2))
    pic.add(C.boxed(46, 37.7, "over the rim"), C.boxed(136, 38, "through the slits"))
    return pic


def science():
    pic = C.Picture("science", "Three short looks through a slit, one after another. In each look the ball is a little higher. An arrow leads to one ball that moves up.", size=(66, 37), page=6, kind="science", state=[], shows_answer=True)
    y0, H = 8.2, 17.0
    Y = lambda k: y0 + 2 + H + 2.6 - I["balls"][k]
    ball = lambda x, k, op=1: f'<ellipse cx="{x:.2f}" cy="{Y(k):.2f}" rx="3.5" ry="3.5" fill="{BALL}" fill-opacity="{op}" stroke="{C.INK}" stroke-width="0.4"/>'
    for i in range(3):
        x = 3 + i * 14.4
        pic.add(f'<rect x="{x}" y="{y0}" width="12.6" height="{H + 4}" fill="{DARK}" stroke="{C.INK}" stroke-width="0.45"/><rect x="{x + 2}" y="{y0 + 2}" width="8.6" height="{H}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>',
                ball(x + 6.3, i + 1), C.text(x + 6.3, 6.2, f"look {i + 1}" if i == 0 else str(i + 1)))
    pic.add(C.text(24, 34.4, "short looks"), C.arrow(45.4, y0 + 10.5, 51.4, y0 + 10.5, w=1.2, hs=3.4))
    pic.add(ball(57.5, 1, 0.2), ball(57.5, 2, 0.4), ball(57.5, 3), C.arrow(57.5, Y(3) - 3.9, 57.5, Y(3) - 10.4, w=1.1, hs=3.2), C.text(56.5, 29.8, "moving"), C.text(56.5, 34.4, "ball"))
    return pic


def own():
    """three of the twelve boxes of a strip of your own: a wide face opens its mouth and shuts it again"""
    pic = C.Picture("own", "An idea for your own strip: a face, drawn wide. In box 1 its mouth is shut, in box 7 it is wide open, in box 12 it is nearly shut again.", size=(56, 24), page=6, kind="science", state=[], shows_answer=False)
    k = 0.62
    w, h, y = I["pitch"] * k, I["h"] * k, 2.6
    for i, (b, m) in enumerate(((1, 0.35), (7, 2.6), (12, 0.9))):
        x = 1.6 + i * (w + 5)
        cx, cy = x + w / 2, y + h / 2
        pic.add(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/><ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="6.2" ry="4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.5"/>'
                f'<circle cx="{cx - 2.6:.2f}" cy="{cy - 1.9:.2f}" r="0.7" fill="{C.INK}"/><circle cx="{cx + 2.6:.2f}" cy="{cy - 1.9:.2f}" r="0.7" fill="{C.INK}"/><ellipse cx="{cx:.2f}" cy="{cy + 1.3:.2f}" rx="2.6" ry="{m * 0.8:.2f}" fill="{C.INK}"/>',
                C.text(cx, y + h + 4.6, f"box {b}" if i == 0 else str(b)))
        if i < 2:
            pic.add(C.text(x + w + 2.5, cy, "…", 5))
    return pic


# ---------------------------------------------------------------- run
def finish4():
    pic, fr, z, d = step4()
    a, b = z.w((-14, I["rin"] - 2.5, 28.5)), z.w((2.5, I["rin"] - 1, 28))
    pic.arrow(z, a, b, "tab B behind the other end (above the paper's edge)", w=1.3, hs=3.6)
    pic.pointer(z, 79, 11.5, "tab B", ring(0.0, I["rin"])(4.4, 23.3, 0.45))
    pic.pointer(z, 76, 45.5, "other end", (2.6, I["rin"] - 3.6, 8))
    return pic


def finish5():
    pic, z = step5()
    pic.pointer(z, 69, 46, "pin", (0, 0, 9))
    return pic


FIGS = dict(hero=hero, parts=parts, strip=the_strip, **{"adult-fit": adult_fit, "adult-seats": adult_seats, "adult-light": adult_light, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": finish4, "step-5": finish5, "step-6": step6,
            "guess-a": lambda: guess("a"), "guess-b": lambda: guess("b"), "guess-c": lambda: guess("c"),
            "step-7": lambda: turning("step-7", 7, "Step 7: the grown-up holds the tab with one hand and pushes the rim with a finger of the other. The drum turns. The child is 30 cm away. The eye is about 20 cm above the rim, much higher than before. A dashed line goes over the near rim down to the paper strip on the far wall. The drum is drawn see-through. A question mark hides what is seen.", True),
            "step-8": lambda: turning("step-8", 8, "Step 8: the drum still turns. The child's eye is lower again, about 10 cm above the rim and 30 cm away. A dashed line goes down through a near slit to the paper strip on the far wall. The drum is drawn see-through. A question mark hides what is seen.", False),
            "answer": answer, "science": science, "own": own})
for n, f in FIGS.items():
    if ONLY and n not in ONLY:
        continue
    r = f()
    if r is not None:
        r.save(man)
man.write()
