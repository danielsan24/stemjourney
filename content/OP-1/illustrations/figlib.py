#!/usr/bin/env python3
"""OP-1 figure library: every printed part is the CAD solid of experiments/OP-1/cad/op_1.py, posed by the CAD's own
posed() (lid face = the hole at z = 0, tube from LID_FACE_T, viewer at its stop), rendered by tools/figure.py.

Two world poses (both proper rotations of the CAD frame):
  STAND  the camera standing on its lid end (build steps 1-3): world = posed (x, y, z), lid end down
  LIE    the camera lying along world X, the lid (and the hole) at the LEFT, the viewer's rim at the RIGHT
         (every figure from step 4 on): world (X, Y, Z) = (z, x, y)
A render is placed in a figure at s printed mm per world mm; R.pt(world xyz) gives the printed point of any CAD
feature (features.json), so arrows, zoom circles and marks end on their targets (STAGE3 technical rule 2).
Household things (paper square, window, hand, eye, footprints) are simple shapes here, in printed mm.
CAD renders are cached in scratch/OP-1/s3-r5-OP-1/cache (rebuilt when missing or when op_1.py is newer).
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
CADDIR = os.path.join(ROOT, "experiments", "OP-1", "cad")
sys.path.insert(0, CADDIR)
CACHE = os.path.join(ROOT, "scratch", "OP-1", "s3b-r5-OP-1", "cache")
F = lambda n: os.path.join(HERE, n)

ORC = json.load(open(os.path.join(CADDIR, "oracle.json")))
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CADDIR, "features.json")))}
PARTS = {p["id"]: p for p in json.load(open(os.path.join(CADDIR, "parts.json")))["parts"]}
NAME = {k: v["name"] for k, v in PARTS.items()}

FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM, GREY = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3", "#c9ced4"
SKIN = "#d9a47a"
PLA = "#3d4452"          # the camera is printed in black or another dark colour (page 2): a dark slate, so the
PLA_LID = "#4a5262"      # shading still reads; the lids a shade lighter so the joint shows
LAB = 3.95               # printed label size (mm): 11.2 pt
PT = 25.4 / 72

# ---------------------------------------------------------------- CAD numbers (read from the CAD module)
import op_1 as X  # noqa: E402

S_SCREEN = X.S_SCREEN()                               # hole to paper, 65.0
Z_VIEW = X.LID_FACE_T + X.TUBE_L + X.PAPER_T + X.stop_depth() - X.SLEEVE_L   # viewer's sleeve mouth (posed)
Z_RIM = Z_VIEW + X.VIEW_TOTAL                         # rim top (posed) = features assembly.eye
LID_H = X.LID_FACE_T + X.LID_SKIRT                    # 9.2
HOLE = {1: X.HOLE_1, 2: X.HOLE_2}
# features.json assembly.eye (S_SCREEN + eye_to_screen) is 0.74 mm short of the posed rim top (stop_depth counted
# with the other sign in op_1.eye_to_screen); the figures use the posed solids, so the rim is drawn where posed() puts it
# and arrows that aim at the eye end use Z_RIM. Reported to the orchestrator (not a stage 3 change).
EYE_FEATURE_GAP = Z_RIM - FEAT[("assembly", "eye")]["xyz"][2]


def LIE(V):
    """posed (x, y, z) -> world (z, x, y): axis along X, lid at the left"""
    return np.stack([V[:, 2], V[:, 0], V[:, 1]], axis=1)


def lie_pt(x, y, z):
    return (z, x, y)


# ---------------------------------------------------------------- shapes
_SH = {}


def shape(key):
    """build123d solids, posed frame. keys: tube, viewer, lid1, lid2, paper_flat, paper_cap"""
    if key in _SH:
        return _SH[key]
    from build123d import Box, Pos, Align
    P = X.posed("M")
    if key == "tube":
        s = P["tube"]
    elif key == "viewer":
        s = P["viewer"]
    elif key in ("lid1", "lid2"):
        s = X._lid_noribs(int(key[-1]), "M")
    elif key == "paper_flat":      # an 80 mm square laid flat on the tube's back end (step 1)
        s = Pos(0, 0, S_SCREEN) * Box(80, 80, 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN))
    elif key == "paper_cap":       # the same square once the viewer holds it: flat across the end, its edges folded
        w = X.TUBE_OUT + 2 * X.PAPER_T * 3   # down the tube's sides under the sleeve (15 mm overhang)
        top = Pos(0, 0, S_SCREEN) * Box(w, w, 0.3, align=(Align.CENTER, Align.CENTER, Align.MIN))
        sides = Pos(0, 0, S_SCREEN - 15) * (Box(w, w, 15, align=(Align.CENTER, Align.CENTER, Align.MIN))
                                            - Box(X.TUBE_OUT, X.TUBE_OUT, 15, align=(Align.CENTER, Align.CENTER, Align.MIN)))
        s = top + sides
    else:
        raise KeyError(key)
    _SH[key] = s
    return s


# ---------------------------------------------------------------- render with a known mapping
class R:
    """a CAD render placed in a figure: s printed mm per world mm; (ox, oy) = where the render's world point `anchor`
    lands in the figure. pt(world) -> figure mm. svg() -> markup."""

    def __init__(self, parts, view, s, anchor, ox, oy, pose="lie"):
        """parts: [(key, colour, dz_posed)] posed-frame solids, each shifted by dz along the camera axis
        (a lid pulled off, the viewer lifted before it goes on)"""
        self.parts, self.view, self.s, self.pose = parts, view, s, pose
        from figure import camera
        self.Rm = camera(view)
        body, lo, hi = _render_cached(parts, view, pose)
        self.body, self.lo, self.hi = body, lo, hi
        ax, ay = self._raw(anchor)
        self.dx, self.dy = ox - ax * s, oy - ay * s

    def _w(self, p):
        p = np.array(p, float)
        return p

    def _raw(self, world):
        c = (np.array(world, float) @ self.Rm.T)[:2]
        return c[0] - self.lo[0], self.hi[1] - c[1]

    def pt(self, world):
        x, y = self._raw(world)
        return self.dx + x * self.s, self.dy + y * self.s

    def posed_pt(self, x, y, z, dz=0.0):
        """a point given in the posed CAD frame (z along the axis) -> figure mm"""
        z = z + dz
        return self.pt(lie_pt(x, y, z) if self.pose == "lie" else (x, y, z))

    def vec(self, world_dir):
        a = self.pt((0, 0, 0))
        b = self.pt(world_dir)
        return b[0] - a[0], b[1] - a[1]

    def svg(self):
        return (f'<g transform="translate({self.dx:.3f},{self.dy:.3f}) scale({self.s:.5f})">{self.body}</g>')


def _key(parts, view, pose):
    src = open(os.path.join(CADDIR, "op_1.py"), "rb").read()
    h = hashlib.sha1(src + repr((parts, view, pose, "rank-r1")).encode()).hexdigest()[:16]
    return h


def _render_cached(parts, view, pose):
    os.makedirs(CACHE, exist_ok=True)
    k = _key(parts, view, pose)
    p = os.path.join(CACHE, k + ".json")
    if os.path.exists(p):
        d = json.load(open(p))
        return d["body"], np.array(d["lo"]), np.array(d["hi"])
    from figure import Item, render_svg, camera, tess
    from build123d import Pos, Polygon, extrude, Plane
    # tools/figure.py merges every facet of one Item that has the same normal and sorts the merged groups, so a hollow
    # part shows its far inside wall through its near outside wall. Each part is therefore cut into four wedges round
    # the camera axis (the diagonals of the square section) and the wedges are drawn far side first, then near side;
    # inside each side tube, then viewer and lid (their sleeve and skirt lie outside the tube), then paper.
    Rm = camera(view)
    # judge Q r1: the folded paper lies between the tube and the viewer's sleeve, so it is drawn before the viewer
    # (true occlusion: only the strip below the sleeve shows, 15 mm of fold minus the 12 mm sleeve)
    RANK = {"tube": 0, "paper_cap": 0.5, "paper_flat": 0.5, "viewer": 1, "lid1": 2, "lid2": 2}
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
            side = float((W_(d) @ Rm.T)[0, 2])          # + = towards the viewer
            raw.append((side, RANK.get(key, 5), piece, col))
    sides = sorted({round(r[0], 6) for r in raw})
    items = []
    for side, rank, piece, col in raw:
        it = Item(piece, LIE if pose == "lie" else None, col)
        V, _ = tess(piece)
        mean = float((it.world(V) @ Rm.T)[:, 2].mean())
        it.bias = (sides.index(round(side, 6)) * 10 + rank) * 1000.0 - mean
        items.append(it)
    # bounds exactly as render_svg computes them (front-facing facets)
    from shapely.geometry import Polygon as SPoly
    from shapely.ops import unary_union
    pts, polys = [], []
    for it in items:
        V, Fc = tess(it.shape)
        W = it.world(V)
        C = W @ Rm.T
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
    # the wedges' own ink outlines would cross the flat end faces: drop them, draw the whole silhouette once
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


# ---------------------------------------------------------------- marks on the CAD (where the CAD puts them)
GLYPH = {1: "M-0.16,-0.26 L0.06,-0.46 L0.06,0.46",
         2: "M-0.24,-0.22 C-0.24,-0.52 0.24,-0.52 0.24,-0.22 C0.24,0.02 -0.22,0.18 -0.25,0.46 L0.27,0.46"}


def glyph(n, h, transform):
    """the numeral as a drawn mark (a path, not type: it is a shape cut in the part, not text to read at 11 pt);
    h = glyph height in the transform's units"""
    d = GLYPH[n]
    d = re.sub(r"(-?[\d.]+),(-?[\d.]+)", lambda m: f"{float(m.group(1)) * h:.3f},{float(m.group(2)) * h:.3f}", d)
    return (f'<g transform="{transform}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{d}" stroke="{INK}" stroke-width="{h * 0.26:.3f}"/>'
            f'<path d="{d}" stroke="#e8ecf1" stroke-width="{h * 0.14:.3f}"/></g>')


def numeral(r, n, dz=0.0):
    """the cut numeral 1 / 2 on a lid's outer face (features.json lid_n.numeral: 10 mm tall, 14 mm above the hole,
    reads from the front), drawn on the face's plane in the render's projection (LIE pose; face normal -X)"""
    f = FEAT[(f"lid_{n}", "numeral")]
    h = f["height_mm"]
    cx, cy = r.posed_pt(0, f["xyz"][1], 0, dz)
    ux = r.vec((0, -1, 0))        # glyph x: seen from the front (from -X), right is world -Y
    uy = r.vec((0, 0, -1))        # glyph y (down): world -Z
    m = f"matrix({ux[0]:.4f},{ux[1]:.4f},{uy[0]:.4f},{uy[1]:.4f},{cx:.3f},{cy:.3f})"
    return glyph(n, h, m)


def numeral_front(cx, cy, s, n):
    """the numeral on a lid seen straight from the front: centre of the lid at (cx, cy), s mm per world mm"""
    f = FEAT[(f"lid_{n}", "numeral")]
    h = f["height_mm"] * s
    return glyph(n, h, f"translate({cx:.3f},{cy - f['xyz'][1] * s:.3f})")


def lid_front(cx, cy, s, n, col=PLA_LID):
    """a lid seen straight at its outer face (the CAD outline: rounded square lo, hole HOLE[n], numeral)"""
    lo = X.lid_in("M") + 2 * X.LID_WALL
    r = X.INNER_R + X.LID_WALL
    w = lo * s
    d = HOLE[n] * s
    return (f'<rect x="{cx - w / 2:.2f}" y="{cy - w / 2:.2f}" width="{w:.2f}" height="{w:.2f}" rx="{r * s:.2f}" fill="{col}" '
            f'stroke="{INK}" stroke-width="0.5"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{d / 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            + numeral_front(cx, cy, s, n))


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


def window(x, y, w, h, sun=False):
    """a window with daylight: frame, four panes, Spindle Street's two houses and the red bus (judge D r2 #30: the street
    of the comic, not hills); no sun drawn unless sun=True"""
    g = y + h * 0.86                  # the street line
    o = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#dceefb" stroke="{INK}" stroke-width="0.6"/>']
    for x0, ww, top, col in ((0.06, 0.38, 0.5, "#e8b48a"), (0.52, 0.4, 0.58, "#d98c6a")):
        X0, W_, T = x + w * x0, w * ww, y + h * top
        o.append(f'<path d="M{X0:.2f},{g:.2f} V{T:.2f} L{X0 + W_ / 2:.2f},{T - h * 0.13:.2f} L{X0 + W_:.2f},{T:.2f} V{g:.2f} Z" '
                 f'fill="{col}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<rect x="{x + 0.3:.2f}" y="{g:.2f}" width="{w - 0.6:.2f}" height="{y + h - g - 0.3:.2f}" fill="#9aa3ad"/>')
    o.append(f'<rect x="{x + w * 0.3:.2f}" y="{g - h * 0.11:.2f}" width="{w * 0.42:.2f}" height="{h * 0.11:.2f}" rx="{h * 0.02:.2f}" '
             f'fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/>')
    o += [f'<path d="M{x + w / 2:.2f},{y:.2f} V{y + h:.2f} M{x:.2f},{y + h * 0.45:.2f} H{x + w:.2f}" stroke="{INK}" stroke-width="0.5"/>',
          f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>',
          f'<rect x="{x - 1:.2f}" y="{y + h:.2f}" width="{w + 2:.2f}" height="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>']
    return "".join(o)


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
