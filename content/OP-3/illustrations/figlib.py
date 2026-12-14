#!/usr/bin/env python3
"""OP-3 figure library: every printed part is the CAD solid of experiments/OP-3/cad/op_3.py, posed by the CAD's own
posed() (the slit at z = 0, the tube from FACE_T, the eye cap turned about y with its rim at Z()['rim']), rendered by
tools/figure.py. Structure and the 2-D helpers (hand, eye, arrows, zoom) are copied from content/OP-1/illustrations/figlib.py.

One world pose (a proper rotation of the CAD frame):
  LIE  the catcher lying along world X, the slit cap at the LEFT, the eye cap's rim at the RIGHT, the two ▲ on top
       (+y of the CAD = world up): world (X, Y, Z) = (z, x, y)
A render is placed in a figure at s printed mm per world mm; R.posed_pt(x, y, z) gives the printed point of any CAD
feature (features.json), so arrows, rings and marks end on their targets (STAGE3 technical rule 2).
Household things (phone, lamp, curtain, hand, eye) are simple shapes here, in printed mm.
CAD renders are cached in scratch/OP-3/s3-r6-OP-3/cache (rebuilt when missing or when op_3.py is newer).
"""
import hashlib
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
CADDIR = os.path.join(ROOT, "experiments", "OP-3", "cad")
sys.path.insert(0, CADDIR)
CACHE = os.path.join(ROOT, "scratch", "OP-3", "s3-r6-OP-3", "cache")
F = lambda n: os.path.join(HERE, n)

ORC = json.load(open(os.path.join(CADDIR, "oracle.json")))
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CADDIR, "features.json")))}
PJ = json.load(open(os.path.join(CADDIR, "parts.json")))
PARTS = {p["id"]: p for p in PJ["parts"]}
NAME = {k: v["name"] for k, v in PARTS.items()}
NAME["lens_card"] = PJ["bought"][0]["name"]

FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM, GREY = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3", "#c9ced4"
SKIN = "#d9a47a"
PLA = "#3d4452"          # the caps (and the tube) are printed in black or another dark PLA (page 2): a dark slate, so
PLA_CAP = "#4a5262"      # the shading still reads; the caps a shade lighter so the joints show
RED, GREEN, BLUE = "#d63a2f", "#2e9b4f", "#2f5fd0"
LAB = 3.95               # printed label size (mm): 11.2 pt
PT = 25.4 / 72

import op_3 as X  # noqa: E402
ZZ = X.Z()
Z_RIM = ZZ["rim"]


def LIE(V):
    """posed (x, y, z) -> world (z, x, y): axis along X, slit cap at the left, ▲ on top"""
    return np.stack([V[:, 2], V[:, 0], V[:, 1]], axis=1)


def lie_pt(x, y, z):
    return (z, x, y)


# ---------------------------------------------------------------- shapes
_SH = {}


def shape(key):
    """build123d solids, posed frame. keys: tube, slit_cap, eye_cap, card (the lens card inside the eye cap)"""
    if key in _SH:
        return _SH[key]
    P = X.posed("M")
    s = {"tube": P["tube"], "slit_cap": P["slit_cap"], "eye_cap": P["eye_cap"]}.get(key)
    if key == "card":
        from build123d import Box, Pos, Align
        cw, chh = X.card_min()
        s = Pos(0, 0, ZZ["eye_cap_inner_face"] - X.CARD_T) * Box(cw + 4, chh + 6, X.CARD_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if s is None:
        raise KeyError(key)
    _SH[key] = s
    return s


# ---------------------------------------------------------------- render with a known mapping
class R:
    """a CAD render placed in a figure: s printed mm per world mm; (ox, oy) = where the render's world point `anchor`
    lands in the figure. pt(world) -> figure mm. svg() -> markup."""

    def __init__(self, parts, view, s, anchor, ox, oy, pose="lie"):
        """parts: [(key, colour, dz)] posed-frame solids, each shifted by dz along the catcher's axis (a cap pulled off)"""
        self.parts, self.view, self.s, self.pose = parts, view, s, pose
        from figure import camera
        self.Rm = camera(view)
        body, lo, hi = _render_cached(parts, view, pose)
        self.body, self.lo, self.hi = body, lo, hi
        ax, ay = self._raw(anchor)
        self.dx, self.dy = ox - ax * s, oy - ay * s

    def _raw(self, world):
        c = (np.array(world, float) @ self.Rm.T)[:2]
        return c[0] - self.lo[0], self.hi[1] - c[1]

    def pt(self, world):
        x, y = self._raw(world)
        return self.dx + x * self.s, self.dy + y * self.s

    def posed_pt(self, x, y, z, dz=0.0):
        z = z + dz
        return self.pt(lie_pt(x, y, z) if self.pose == "lie" else (x, y, z))

    def vec(self, world_dir):
        a = self.pt((0, 0, 0))
        b = self.pt(world_dir)
        return b[0] - a[0], b[1] - a[1]

    def size(self):
        return (self.hi[0] - self.lo[0]) * self.s, (self.hi[1] - self.lo[1]) * self.s

    def svg(self):
        return f'<g transform="translate({self.dx:.3f},{self.dy:.3f}) scale({self.s:.5f})">{self.body}</g>'


def _key(parts, view, pose):
    src = open(os.path.join(CADDIR, "op_3.py"), "rb").read()
    return hashlib.sha1(src + repr((parts, view, pose, "rank-r1")).encode()).hexdigest()[:16]


def _render_cached(parts, view, pose):
    os.makedirs(CACHE, exist_ok=True)
    k = _key(parts, view, pose)
    p = os.path.join(CACHE, k + ".json")
    if os.path.exists(p):
        d = json.load(open(p))
        return d["body"], np.array(d["lo"]), np.array(d["hi"])
    from figure import Item, render_svg, camera, tess
    from build123d import Pos, Polygon, extrude
    # tools/figure.py sorts merged facet groups, so a hollow part would show its far inside wall through its near outside
    # wall: each part is cut into four wedges round the axis (the diagonals of the square section) and the wedges are
    # drawn far side first, then near side; inside each side: tube, then the caps (their skirts lie outside the tube).
    Rm = camera(view)
    RANK = {"card": -0.5, "tube": 0, "slit_cap": 2, "eye_cap": 2}
    W_ = (lambda V: LIE(V)) if pose == "lie" else (lambda V: V)
    raw = []
    for key, col, dz in parts:
        sh = Pos(0, 0, dz) * shape(key) if dz else shape(key)
        for q in range(4):
            a = math.radians(90 * q)
            tri = [(0, 0), (300 * math.cos(a - math.pi / 4), 300 * math.sin(a - math.pi / 4)),
                   (300 * math.cos(a + math.pi / 4), 300 * math.sin(a + math.pi / 4))]
            prism = Pos(0, 0, -400) * extrude(Polygon(*tri, align=None), amount=800)
            piece = sh & prism
            if piece is None or not piece.volume > 1e-6:
                continue
            d = np.array([[math.cos(a), math.sin(a), 0.0]])
            side = float((W_(d) @ Rm.T)[0, 2])
            raw.append((side, RANK.get(key, 5), piece, col))
    sides = sorted({round(r[0], 6) for r in raw})
    items = []
    for side, rank, piece, col in raw:
        it = Item(piece, LIE if pose == "lie" else None, col)
        V, _ = tess(piece)
        mean = float((it.world(V) @ Rm.T)[:, 2].mean())
        it.bias = (sides.index(round(side, 6)) * 10 + rank) * 1000.0 - mean
        items.append(it)
    from shapely.geometry import Polygon as SPoly
    from shapely.ops import unary_union
    pts, polys = [], []
    for it in items:
        V, Fc = tess(it.shape)
        Wd = it.world(V)
        C = Wd @ Rm.T
        tri = C[Fc]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        nn = np.linalg.norm(n, axis=1)
        keep = nn > 1e-9
        tri, n = tri[keep], n[keep] / nn[keep][:, None]
        tri = tri[n[:, 2] > 1e-3]
        pts.append(tri.reshape(-1, 3)[:, :2])
        polys += [SPoly(t_[:, :2]).buffer(0.03) for t_ in tri]
    pts = np.vstack(pts)
    lo, hi = pts.min(0), pts.max(0)
    span = hi - lo
    tmp = os.path.join(CACHE, k + ".svg")
    render_svg(items, view, tmp, width_mm=span[0], margin=0.0)   # 1 unit = 1 world mm
    t = open(tmp).read()
    body = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    body = re.sub(r'<path d="[^"]*" fill="none" stroke="#1f2328" stroke-width="0.7"[^>]*/>', "", body)
    sil = unary_union(polys).buffer(-0.03)
    d = []
    for g in getattr(sil, "geoms", [sil]):
        for ring in [g.exterior] + list(g.interiors):
            if ring.length < 2:
                continue
            d.append("M" + " L".join(f"{x - lo[0]:.2f},{hi[1] - y:.2f}" for x, y in ring.coords) + " Z")
    body += f'<path d="{" ".join(d)}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linejoin="round" fill-rule="evenodd"/>'
    json.dump({"body": body, "lo": lo.tolist(), "hi": hi.tolist()}, open(p, "w"))
    return body, lo, hi


# ---------------------------------------------------------------- the ▲ and M marks (where the CAD cuts them)
def mark_centre(part, dz=0.0):
    """posed-frame centre (x, y, z) of a cap's ▲ in the assembled catcher, the cap shifted by dz along the axis"""
    f = FEAT[("assembly", f"{part}_triangle")]["xyz"]
    return f[0], f[1], f[2] + dz


def tri_mark(r, part, dz=0.0, scale=1.0, letter=True):
    """the cut ▲ (apex towards the eye, +z) and the size letter M beside it, drawn on the pad's top face in the render's
    projection: the CAD triangle TRI_W x TRI_H at the feature point, the letter at the feature's variant_letter x"""
    x, y, z = mark_centre(part, dz)
    h, w = X.TRI_H * scale, X.TRI_W * scale
    pts = [r.posed_pt(x - w / 2, y, z - h / 2), r.posed_pt(x + w / 2, y, z - h / 2), r.posed_pt(x, y, z + h / 2)]
    o = (f'<path d="M{pts[0][0]:.2f},{pts[0][1]:.2f} L{pts[1][0]:.2f},{pts[1][1]:.2f} L{pts[2][0]:.2f},{pts[2][1]:.2f} Z" '
         f'fill="#f4f6f8" stroke="{INK}" stroke-width="0.25" stroke-linejoin="round"/>')
    if letter:
        lx = -x            # the letter sits on the other side of the pad centre (features.json variant_letter)
        hh = X.VAR_H * 0.9
        a, b = r.posed_pt(lx - hh * 0.4, y, z - hh / 2), r.posed_pt(lx - hh * 0.4, y, z + hh / 2)
        c_, d_ = r.posed_pt(lx + hh * 0.4, y, z + hh / 2), r.posed_pt(lx + hh * 0.4, y, z - hh / 2)
        m = r.posed_pt(lx, y, z)
        o += (f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f} L{m[0]:.2f},{m[1]:.2f} L{c_[0]:.2f},{c_[1]:.2f} '
              f'L{d_[0]:.2f},{d_[1]:.2f}" fill="none" stroke="#e8ecf1" stroke-width="0.45" stroke-linejoin="round"/>')
    return o


# ---------------------------------------------------------------- 2-D helpers (printed mm)
def text(x, y, s, size=LAB, anchor="middle", weight=700, fill=INK, halo=True, stroke=None, sw=0.3):
    if stroke:
        h = f' stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round" paint-order="stroke"'
    elif halo:
        h = f' stroke="#ffffff" stroke-width="{size * 0.28:.2f}" stroke-linejoin="round" paint-order="stroke"'
    else:
        h = ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" fill="{fill}"{h} '
            f'text-anchor="{anchor}" dominant-baseline="central">{s}</text>')


def _poly(pts):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"


def arrow(p0, p1, w=1.1, head=3.6, hl=3.4, fill=CORAL):
    """a bold straight arrow, tip exactly at p1"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    q = lambda u, v: (p0[0] + u * ux + v * nx, p0[1] + u * uy + v * ny)
    pts = [q(0, -w / 2), q(L - hl, -w / 2), q(L - hl, -head / 2), q(L, 0), q(L - hl, head / 2), q(L - hl, w / 2), q(0, w / 2)]
    return (f'<path d="{_poly(pts)}" fill="{fill}" stroke="#ffffff" stroke-width="0.5" stroke-linejoin="round" '
            'paint-order="stroke"/>')


def arc_arrow(cx, cy, r, a0, a1, w=0.9, head=4.0, col=CORAL):
    """curved arrow on a circle (page angles, degrees, y down), head (>= 4 mm) at a1"""
    n = 40
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
           for i in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * head * 0.5, y2 + uy * head * 0.5)
    b = (tip[0] - ux * head, tip[1] - uy * head)
    hd = _poly([tip, (b[0] - uy * head * 0.5, b[1] + ux * head * 0.5), (b[0] + uy * head * 0.5, b[1] - ux * head * 0.5)])
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts[:-2])
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{hd}" fill="{col}"/>')


def hand(x, y, ang=0.0, s=1.0, sleeve=None):
    """THE hand of this booklet's figures: cut at the wrist (no arm, no character), palm at (x, y), fingers along ang
    (degrees, 0 = right), s = hand length / 9 mm (FL-1 helper, copied)"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="0.45" '
         f'stroke-linejoin="round">']
    if sleeve:
        o.append(f'<rect x="-7.4" y="-3.4" width="3.2" height="6.8" rx="0.8" fill="{sleeve}"/>')
    o.append(f'<path d="M-4.6,-3 L1.5,-3.2 Q4.6,-3.2 4.6,-1.6 L4.6,1.6 Q4.6,3.2 1.5,3.2 L-4.6,3 Z" fill="{SKIN}"/>'
             f'<path d="M-1.2,-3 Q0.6,-5.6 2.6,-4.6 Q3.2,-4.1 1.6,-2.9" fill="{SKIN}"/>'
             f'<path d="M1.6,-1.1 L4.0,-1.1 M1.6,0.6 L4.0,0.6" fill="none" stroke-width="0.3"/>'
             f'<path d="M-4.6,-3 L-4.6,3" stroke-width="0.6"/></g>')
    return "".join(o)


def eye(cx, cy, r=2.6, look=0.0):
    """an open eye seen from the side, looking right (look: pupil shift)"""
    return (f'<path d="M{cx - r * 1.4:.2f},{cy:.2f} Q{cx:.2f},{cy - r * 1.1:.2f} {cx + r * 1.4:.2f},{cy:.2f} '
            f'Q{cx:.2f},{cy + r * 1.1:.2f} {cx - r * 1.4:.2f},{cy:.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<circle cx="{cx + look:.2f}" cy="{cy:.2f}" r="{r * 0.5:.2f}" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
            f'<circle cx="{cx + look:.2f}" cy="{cy:.2f}" r="{r * 0.22:.2f}" fill="{INK}"/>')


def head_side(x, y, s=1.0, face="left", hair=INK):
    """a plain head seen from the side (no character, no name, no traits: a stand-in like the hand helper);
    (x, y) = the eye; face 'left' = looking to the left. s: 1.0 = about 26 mm from crown to neck."""
    k = -1 if face == "left" else 1
    ex, ey = -3.0, -0.5                       # the eye in local units (facing left)

    def Q(px, py):
        # facing left (k=-1): local x as is; facing right: mirrored about the eye
        X_ = x + ((px - ex) if k == -1 else (ex - px)) * s
        return f"{X_:.2f},{y + (py - ey) * s:.2f}"
    head = (f"M{Q(9,-9)} C{Q(4,-13)} {Q(-4,-12)} {Q(-5,-6)} L{Q(-5.4,-2)} Q{Q(-7.6,1)} {Q(-5.4,2.3)} "
            f"L{Q(-5.2,3.6)} Q{Q(-6.1,4.9)} {Q(-5.0,5.8)} Q{Q(-5.6,7.8)} {Q(-3.4,8.8)} Q{Q(0,10)} {Q(3,9)} "
            f"L{Q(3.6,13)} L{Q(10.4,13)} Q{Q(9.4,7)} {Q(11,3)} Q{Q(13.6,-4)} {Q(9,-9)} Z")
    hairp = f"M{Q(-5,-6)} C{Q(-4,-12)} {Q(4,-13)} {Q(9,-9)} Q{Q(13.6,-4)} {Q(11,3)} Q{Q(9,-1)} {Q(6,-2.4)} Q{Q(1,-6.6)} {Q(-5,-6)} Z"
    ear = Q(5.2, 1.2).split(",")
    return (f'<path d="{head}" fill="#f6e6d6" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
            f'<path d="{hairp}" fill="{hair}" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>'
            f'<ellipse cx="{ear[0]}" cy="{ear[1]}" rx="{1.3 * s:.2f}" ry="{2.0 * s:.2f}" fill="#f0d5bd" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{Q(-4.2,5.0)} L{Q(-2.6,5.0)}" stroke="{INK}" stroke-width="0.35"/>')


def no_sun(cx, cy, r=3.2):
    """a sun crossed out (never aim at the sun)"""
    rays = "".join(f'<path d="M{cx + r * 1.15 * math.cos(a):.2f},{cy + r * 1.15 * math.sin(a):.2f} L{cx + r * 1.6 * math.cos(a):.2f},'
                   f'{cy + r * 1.6 * math.sin(a):.2f}" stroke="{SUN}" stroke-width="0.6" stroke-linecap="round"/>'
                   for a in [i * math.pi / 4 for i in range(8)])
    return (rays + f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.8:.2f}" fill="{SUN}" stroke="{INK}" stroke-width="0.35"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 1.75:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.8"/>'
            f'<path d="M{cx - r * 1.24:.2f},{cy - r * 1.24:.2f} L{cx + r * 1.24:.2f},{cy + r * 1.24:.2f}" stroke="{CORAL}" stroke-width="0.8"/>')


def qmark(x, y, size=7.0, col=PLUM):
    return text(x, y, "?", size=size, weight=900, fill=col)


def footprint(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="1.3" ry="2.4" fill="{MIST}"/>'
            f'<ellipse cx="0" cy="-3.6" rx="1.0" ry="1.0" fill="{MIST}"/></g>')


def zoom(cx, cy, r, inner, tx=None, ty=None):
    """a round close-up of `inner` (markup centred on (0, 0)) with a leader to (tx, ty)"""
    cid = "z" + hashlib.sha1(f"{cx}{cy}{r}{inner[:60]}".encode()).hexdigest()[:8]
    o = ""
    if tx is not None:
        o += (f'<line x1="{tx:.2f}" y1="{ty:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" stroke-width="0.4" '
              f'stroke-dasharray="1.2 0.9"/>')
    return (o + f'<clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/>'
            f'<g clip-path="url(#{cid})"><g transform="translate({cx:.2f},{cy:.2f})">{inner}</g></g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')


def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def save(name, w, h, body):
    open(F(name), "w", encoding="utf-8").write(svg(w, h, body))
    return F(name)


def place(parts, view, s, cx, base, pose="lie", anchor=(0, 0, 0)):
    """render with its horizontal centre at cx and its lowest point on base; returns R (pt() valid after the move)"""
    r = R(parts, view, s, anchor, 0, 0, pose=pose)
    w, h = r.size()
    r.dx += cx - (r.dx + w / 2)
    r.dy += base - (r.dy + h)
    return r


CATCHER = [("tube", PLA, 0), ("slit_cap", PLA_CAP, 0), ("eye_cap", PLA_CAP, 0)]
