#!/usr/bin/env python3
"""OP-2 figure library. The stand and the mirrors are the CAD solids of experiments/OP-2/cad/op_2.py, rendered by
tools/figure.py and posed by the CAD's own posing function (op_2.mirror_posed(angle)); the foil and the tape are thin
solids laid on the same posed mirror (op_2.FOLD, op_2.WRAP_BACK). Labels, arrows and eyes take their points from
cad/features.json and cad/oracle.json (eye_position, arrow_spot).

Every figure is written at its printed size (1 unit = 1 mm). Text 4.0 mm = 11.3 pt.
World frame (the CAD's): z up from the paper, the corner of the V at O, slot A along +x.
"""
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "OP-2", "cad")
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import op_2 as X  # noqa: E402

ORC = json.load(open(os.path.join(CAD, "oracle.json")))
FEAT = {(f["part"], f["feature"]): f["xyz"] for f in json.load(open(os.path.join(CAD, "features.json")))}
F = lambda n: os.path.join(HERE, n)

FONT = "Avenir Next, Helvetica, Arial, sans-serif"
INK = "#1f2328"
MIST = "#59636e"
SUN = "#e0a100"
SKY = "#2f6fb0"
CORAL = "#d4553a"
PLUM = "#7a4fa3"
LEAF = "#2e8b57"
SKIN = "#d9a47a"
PLASTIC = "#7fa7d1"        # the printed mirror (bare)
FOIL = "#cdd5dd"           # foil, front (plain grey: no reflection is drawn anywhere before page 11)
FOIL_D = "#aeb8c2"
TAPE = "#efe2b0"
PAPER = "#ffffff"
TABLE = "#efe3cf"
LAB = 4.0                  # 11.3 pt
PT = 25.4 / 72

ANG = {"90": 90.0, "60": 60.0, "45": 45.0}
SLOT_W = X.slot_w("M")


# ---------------------------------------------------------------- CAD solids
_SOL = {}


def stand():
    if "stand" not in _SOL:
        _SOL["stand"] = X.stand("M")
    return _SOL["stand"]


def mirror_flat():
    if "mirror" not in _SOL:
        _SOL["mirror"] = X.mirror()
    return _SOL["mirror"]


def _pose(a, lift=0.0):
    """the location op_2.mirror_posed(a) gives a mirror (local box: x along the length from the corner end, y across
    the thickness, centred, z up from the bottom edge), as a function on (N, 3) arrays; lift raises it (mm)."""
    w = SLOT_W
    s0 = 0.05
    side = X._side(a)
    r = math.radians(a)
    c, s = math.cos(r), math.sin(r)

    def f(V):
        V = np.asarray(V, float)
        x = V[:, 0] + s0
        y = V[:, 1] + side * w / 2.0
        z = V[:, 2] + X.SLOT_FLOOR + X.EPS + lift
        return np.stack([c * x - s * y, s * x + c * y, z], axis=1)
    return f


def wrapped(a, lift=0.0, foil=True, tape=True, plastic=PLASTIC, view="iso"):
    """Items of one mirror in the slot at angle a: the CAD plate (op_2.mirror_posed's box) plus the foil on its front
    (towards the V, the side that faces the other mirror) and the folded foil and 4 tape strips on its back."""
    from build123d import Box, Align
    from figure import Item
    L, H, T = X.MIRROR_L, X.MIRROR_H, X.MIRROR_T
    fs = -X._side(a)          # +1: foil face on local +y; -1: on local -y
    pose = _pose(a, lift)
    from figure import camera
    r = math.radians(a)
    nf = np.array([-fs * math.sin(r), fs * math.cos(r), 0.0])          # world normal of the foil face
    front_seen = float((camera(view) @ nf)[2]) > 0                       # the foil face is towards the viewer
    bf, bb = (2.0, -2.0) if front_seen else (-2.0, 2.0)                  # draw the near side's foil/tape after the plate
    items = [Item(Box(L, T, H, align=(Align.MIN, Align.CENTER, Align.MIN)), pose, plastic)]
    if foil:
        f = 0.3
        items.append(Item(Box(L, f, H, align=(Align.MIN, Align.CENTER, Align.MIN)),
                          lambda V, p=pose: p(np.asarray(V, float) + [0, fs * (T / 2 + f / 2), 0]), FOIL, bias=bf))
        fold = (X.WRAP_BACK) / 2.0           # foil folded round each long edge onto the back
        for z0 in (0.0, H - fold):
            items.append(Item(Box(L, f, fold, align=(Align.MIN, Align.CENTER, Align.MIN)),
                              lambda V, p=pose, z0=z0: p(np.asarray(V, float) + [0, -fs * (T / 2 + f / 2), z0]), FOIL_D, bias=bb))
    if tape and foil:
        tw, tl = 12.0, 26.0
        for x0, z0 in ((L * 0.3, 2.0), (L * 0.7, 2.0), (L * 0.3, H - tl - 2.0), (L * 0.7, H - tl - 2.0)):
            items.append(Item(Box(tw, 0.5, tl, align=(Align.CENTER, Align.CENTER, Align.MIN)),
                              lambda V, p=pose, x0=x0, z0=z0: p(np.asarray(V, float) + [x0, -fs * (T / 2 + 0.6), z0]), TAPE, bias=bb * 1.5))
    return items


# ---------------------------------------------------------------- rendering with a known world -> figure mapping
def project_info(items, view, width_mm, margin):
    from figure import camera, tess
    R = camera(view)
    pts = []
    for it in items:
        V, _ = tess(it.shape)
        pts.append((it.world(V) @ R.T)[:, :2])
    pts = np.vstack(pts)
    lo, hi = pts.min(0), pts.max(0)
    s = (width_mm - 2 * margin) / (hi - lo)[0]
    h = (hi - lo)[1] * s + 2 * margin

    def tx(p):
        q = np.asarray(p, float) @ R.T
        return float(margin + (q[0] - lo[0]) * s), float(margin + (hi[1] - q[1]) * s)
    return tx, s, h


def render(name, items, view, width_mm, margin=1.0, force=False):
    """render once into illustrations/cad-*.svg; returns (body, w, h, tx) with tx: world xyz -> svg mm"""
    from figure import render_svg
    p = F(name)
    tx, s, h = project_info(items, view, width_mm, margin)
    if force or not os.path.exists(p) or os.environ.get("OP2_RERENDER"):
        render_svg(items, view, p, width_mm=width_mm, margin=margin)
    t = open(p).read()
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
    body = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", re.sub(r"<title>.*?</title>", "", t, flags=re.S))
    return body, float(m.group(1)), float(m.group(2)), tx


def place(sprite, x, y, k):
    """a rendered sprite (body, w, h, tx) with its svg origin at page (x, y), scaled k"""
    body = sprite[0]
    return f'<g transform="translate({x:.3f},{y:.3f}) scale({k:.4f})">{body}</g>'


# ---------------------------------------------------------------- plan (top view) helpers
class Plan:
    """world (X, Y) mm -> page mm: x = ox + s X, y = oy - s Y"""
    def __init__(self, s, ox, oy):
        self.s, self.ox, self.oy = s, ox, oy

    def __call__(self, X_, Y_=None):
        if Y_ is None:
            X_, Y_ = X_[0], X_[1]
        return self.ox + self.s * X_, self.oy - self.s * Y_

    def d(self, pts, close=True):
        return "M" + " L".join("%.2f,%.2f" % self(p) for p in pts) + (" Z" if close else "")


_TOP = {}


def stand_top():
    """the stand rendered from above (figure.py 'top' view), 1 unit = 1 mm; returns (body, lo_x, hi_y)"""
    if "s" not in _TOP:
        from figure import Item
        it = [Item(stand(), None, "sun")]
        from figure import tess
        V, _ = tess(stand())
        lo_x, hi_y = V[:, 0].min(), V[:, 1].max()
        span = V[:, 0].max() - lo_x
        body, w, h, tx = render("cad-stand-top.svg", it, "top", float(span) + 2.0, 1.0)
        _TOP["s"] = (body, float(lo_x) - 1.0, float(hi_y) + 1.0)
    return _TOP["s"]


def mark_paths(pl, sw=None):
    """the cut slot labels and the size letter as the CAD cuts them (cadlib stroke font, op_2.label_pos)"""
    from cadlib import stroke_geom
    from shapely.affinity import rotate, translate
    out = []
    for lab in X.LABELS:
        a = X.LABELS[lab][0]
        x, y = X.label_pos(lab)
        x0 = -X.label_len(lab) / 2
        for ch in lab:
            g = stroke_geom(ch, X.MARK_H, max(0.6, 0.14 * X.MARK_H))
            b = g.bounds
            g = translate(g, x0 + X._glyph_w(ch) / 2 - (b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
            g = rotate(g, a, origin=(0, 0))
            g = translate(g, x, y)
            out.append(g)
            x0 += X._glyph_w(ch) + X.DIGIT_GAP
    u = X._u(X.SIZE_ANG)
    g = stroke_geom("M", X.MARK_H, max(0.6, 0.14 * X.MARK_H))
    b = g.bounds
    g = translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
    g = rotate(g, X.SIZE_ANG - 90, origin=(0, 0))
    out.append(translate(g, u[0] * X.SIZE_R, u[1] * X.SIZE_R))
    d = []
    for g in out:
        for p in getattr(g, "geoms", [g]):
            d.append(pl.d(list(p.exterior.coords)))
    return f'<path d="{" ".join(d)}" fill="#8a6400"/>'


def slot_paths(pl, angles=("A", "90", "60", "45")):
    out = []
    for k in angles:
        a = 0.0 if k == "A" else ANG[k]
        out.append(pl.d(X._strip(a, SLOT_W, 0.0, X.rim_r(a))))
    return f'<path d="{" ".join(out)}" fill="#6b4f00"/>'


def stand_plan(pl, marks=True):
    """the stand from above at plan pl (the CAD render, its slots and its cut marks)"""
    body, lo_x, hi_y = stand_top()
    k = pl.s
    o = (f'<g transform="translate({pl.ox + k * lo_x:.3f},{pl.oy - k * hi_y:.3f}) scale({k:.4f})">{body}</g>'
         + slot_paths(pl))
    if marks:
        o += mark_paths(pl)
    return o


def mirror_plan(pl, a, ghost=False, lift_dx=(0.0, 0.0)):
    """a mirror in the slot at angle a, from above: the footprint of op_2.mirror_posed(a) (front = foil, back = tape)"""
    L, T = X.MIRROR_L, X.MIRROR_T
    pose = _pose(a)
    fs = -X._side(a)
    body = pose(np.array([[0, -T / 2, 0], [L, -T / 2, 0], [L, T / 2, 0], [0, T / 2, 0]]))[:, :2] + np.array(lift_dx)
    foil = pose(np.array([[0, fs * T / 2, 0], [L, fs * T / 2, 0]]))[:, :2] + np.array(lift_dx)
    sw = max(0.35, pl.s * 1.6)
    if ghost:
        return (f'<path d="{pl.d(body)}" fill="none" stroke="{MIST}" stroke-width="{sw * 0.7:.2f}" stroke-dasharray="1.2 0.8"/>')
    return (f'<path d="{pl.d(body)}" fill="{FOIL_D}" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<path d="{pl.d(foil, False)}" stroke="#ffffff" stroke-width="{sw * 0.6:.2f}"/>')


def bisector(a):
    return math.radians(a / 2.0)


def spot(k):
    """oracle arrow_spot for slot k (world mm)"""
    return FEAT[("stand", f"drawing_spot_{k}")][:2]


def real_arrow(pl, cx, cy, ang_deg, length=None, col=INK, w=None):
    """the child's arrow (about 2 cm, oracle arrow_spot.length_mm), centred at world (cx, cy), pointing ang_deg"""
    Lw = length or ORC["arrow_spot"]["length_mm"]
    r = math.radians(ang_deg)
    p0 = (cx - Lw / 2 * math.cos(r), cy - Lw / 2 * math.sin(r))
    p1 = (cx + Lw / 2 * math.cos(r), cy + Lw / 2 * math.sin(r))
    a, b = pl(p0), pl(p1)
    ww = w or max(0.45, pl.s * 2.2)
    return arrow(a[0], a[1], b[0], b[1], ww, max(1.4, pl.s * 7.0), col)


# ---------------------------------------------------------------- drawing helpers (page mm)
def arrow(x0, y0, x1, y1, w=0.7, head=2.6, col=INK):
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    bx, by = x1 - ux * head, y1 - uy * head
    hw = head * 0.6
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx + ux * head * 0.2:.2f},{by + uy * head * 0.2:.2f}" stroke="{col}" stroke-width="{w:.2f}" '
            f'stroke-linecap="round"/><path d="M{x1:.2f},{y1:.2f} L{bx - uy * hw:.2f},{by + ux * hw:.2f} L{bx + uy * hw:.2f},{by - ux * hw:.2f} Z" '
            f'fill="{col}" stroke="{col}" stroke-width="{w * 0.4:.2f}" stroke-linejoin="round"/>')


def motion(x0, y0, x1, y1, w=0.9, head=3.0):
    """the motion arrow (coral, white halo)"""
    return (arrow(x0, y0, x1, y1, w + 0.9, head + 0.5, "#ffffff") + arrow(x0, y0, x1, y1, w, head, CORAL))


def curved(cx, cy, r, a0, a1, w=0.8, head=4.0, col=CORAL):
    """an arc arrow round (cx, cy) from page angle a0 to a1 (deg, 0 = right, clockwise positive), head >= 4 mm"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    x0, y0 = p(a0)
    am = a1 - math.copysign(head / r * 57.3 * 0.8, a1 - a0)
    xm, ym = p(am)
    xe, ye = p(a1)
    large = 1 if abs(am - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    ang = math.atan2(ye - ym, xe - xm)
    ux, uy = math.cos(ang), math.sin(ang)
    hw = head * 0.6
    bx, by = xe - ux * head, ye - uy * head
    return (f'<path d="M{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 {large} {sweep} {xm:.2f},{ym:.2f}" fill="none" stroke="#ffffff" '
            f'stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 {large} {sweep} {xm:.2f},{ym:.2f}" fill="none" stroke="{col}" '
            f'stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="M{xe:.2f},{ye:.2f} L{bx - uy * hw:.2f},{by + ux * hw:.2f} L{bx + uy * hw:.2f},{by - ux * hw:.2f} Z" fill="{col}"/>')


def label(x, y, t, size=LAB, anchor="start", col=INK, weight=800, halo=True):
    h = f' stroke="#ffffff" stroke-width="{size * 0.22:.2f}" paint-order="stroke"' if halo else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{col}"{h}>{t}</text>')


def ring_label(x, y, t, size=LAB, col=CORAL):
    """a slot label ringed (the new slot)"""
    w = max(size * 1.25, len(t) * size * 0.62 + 1.8)
    return (f'<ellipse cx="{x:.2f}" cy="{y - size * 0.36:.2f}" rx="{w / 2:.2f}" ry="{size * 0.78:.2f}" fill="#ffffff" stroke="{col}" '
            f'stroke-width="0.6"/>' + label(x, y, t, size, "middle", INK, 800, False))


def qmark(x, y, size=9.0, col=PLUM):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{size:.2f}" font-weight="900" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.12:.2f}" paint-order="stroke">?</text>')


def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def hand(x, y, k=1.0, side=1, grip=False, ang=0.0):
    """the hand helper, cut at the wrist: flat (grip False: an open hand pressing down, seen from above) or gripping;
    side = +1 the wrist goes off to the right, -1 to the left"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({side * k:.3f},{k:.3f})">']
    sk = SKIN
    if grip:
        o.append(f'<path d="M3.0,-2.8 h7.5 l0.8,5.8 h-8.3 Z" fill="{sk}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>')
        o.append(f'<rect x="-1.2" y="-4.0" width="5.8" height="7.8" rx="2.3" fill="{sk}" stroke="{INK}" stroke-width="0.32"/>')
        for j in range(4):
            fy = -3.5 + j * 1.8
            ln = 6.4 - (0.7 if j in (0, 3) else 0.0)
            o.append(f'<rect x="{2.2 - ln:.2f}" y="{fy:.2f}" width="{ln:.2f}" height="1.65" rx="0.82" fill="{sk}" stroke="{INK}" stroke-width="0.28"/>')
    else:
        # an open hand from above: palm, four fingers pointing left, thumb below; the wrist goes off to the right
        o.append(f'<path d="M4.6,-2.6 h7.0 v5.4 h-7.0 Z" fill="{sk}" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
        o.append(f'<rect x="-0.4" y="-3.2" width="6.2" height="6.6" rx="2.2" fill="{sk}" stroke="{INK}" stroke-width="0.3"/>')
        for j in range(4):
            fy = -3.1 + j * 1.55
            ln = 4.6 - (0.9 if j in (0, 3) else 0.0)
            o.append(f'<rect x="{-ln + 0.6:.2f}" y="{fy:.2f}" width="{ln:.2f}" height="1.4" rx="0.7" fill="{sk}" stroke="{INK}" stroke-width="0.26"/>')
        o.append(f'<rect x="0.6" y="2.6" width="3.6" height="1.5" rx="0.75" fill="{sk}" stroke="{INK}" stroke-width="0.26" '
                 f'transform="rotate(28 2.4 3.3)"/>')
    o.append("</g>")
    return "".join(o)


def fingertip(x, y, k=1.0, ang=0.0):
    """one finger pressing down from above (the hand helper's finger, cut at the knuckle line)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({k:.3f})">'
            f'<path d="M-1.1,0 v-6 h2.2 v6 Z" fill="{SKIN}" stroke="{INK}" stroke-width="0.28"/>'
            f'<ellipse cx="0" cy="0" rx="1.1" ry="0.9" fill="{SKIN}" stroke="{INK}" stroke-width="0.28"/>'
            f'<path d="M-0.6,-0.2 h1.2" stroke="#b47f57" stroke-width="0.2"/></g>')


def eye(x, y, k=1.0, look=-1):
    """the open eye looking in (look = -1: towards the left), drawn from the side"""
    o = (f'<g transform="translate({x:.2f},{y:.2f}) scale({look * k:.3f},{k:.3f})">'
         f'<path d="M2.6,0 Q0.4,-2.0 -2.2,0 Q0.4,2.0 2.6,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
         f'<circle cx="-0.9" cy="0" r="0.95" fill="{SKY}"/><circle cx="-1.1" cy="0" r="0.42" fill="{INK}"/>'
         f'<path d="M2.6,-1.2 Q0.6,-3.0 -2.0,-1.7" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')
    return o


def pencil(x, y, k=1.0, ang=-35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({k:.3f})">'
            f'<path d="M0,0 l2.4,-1.2 h14 v2.4 h-14 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>'
            f'<path d="M0,0 l2.4,-1.2 v2.4 Z" fill="#f2d7a6" stroke="{INK}" stroke-width="0.25"/><path d="M0,0 l0.9,-0.45 v0.9 Z" fill="{INK}"/>'
            f'<rect x="16.4" y="-1.2" width="2.2" height="2.4" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/></g>')


def marker(x, y, k=1.0, ang=-35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({k:.3f})">'
            f'<path d="M0,0 l2.0,-1.0 h2.2 v2.0 h-2.2 Z" fill="{INK}"/>'
            f'<rect x="4.2" y="-1.8" width="13" height="3.6" rx="0.8" fill="#3d4652" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="12" y="-1.9" width="5.4" height="3.8" rx="0.8" fill="{INK}"/></g>')


def tape_icon(x, y, w=5.0, h=2.2, ang=0.0):
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{TAPE}" stroke="{INK}" '
            f'stroke-width="0.28" transform="rotate({ang} {x:.2f} {y:.2f})"/>')


def foil_rect(x, y, w, h, shiny=False, sw=0.35):
    """a piece of foil (page mm), crinkle lines; shiny: the bright side with a sparkle"""
    fill = "#e9eef3" if shiny else FOIL
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{MIST}" stroke-width="{sw:.2f}"/>'
    if shiny:
        o += sparkle(x + w * 0.5, y + h * 0.5, min(w, h) * 0.3)
    return o


def sparkle(cx, cy, r):
    return (f'<path d="M{cx:.2f},{cy - r:.2f} Q{cx + r * 0.15:.2f},{cy - r * 0.15:.2f} {cx + r:.2f},{cy:.2f} '
            f'Q{cx + r * 0.15:.2f},{cy + r * 0.15:.2f} {cx:.2f},{cy + r:.2f} Q{cx - r * 0.15:.2f},{cy + r * 0.15:.2f} {cx - r:.2f},{cy:.2f} '
            f'Q{cx - r * 0.15:.2f},{cy - r * 0.15:.2f} {cx:.2f},{cy - r:.2f} Z" fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>')


def strip(items, w, y=0.0, size=LAB):
    """'parts for this step' strip: [(icon_svg_fn(x, y), "×1 mirror"), ...] on rows; returns (svg, height)"""
    o, x, yy = [], 0.6, y + 0.4
    rowh = 5.4
    for icon, text in items:
        tw = len(text) * size * 0.56 + (6.0 if icon else 0)
        if x + tw > w and x > 1:
            x, yy = 0.6, yy + rowh
        if icon:
            o.append(icon(x + 2.4, yy + rowh / 2))
            x += 5.6
        o.append(label(x, yy + rowh * 0.74, text, size, "start", INK, 700, False))
        x += len(text) * size * 0.56 + 2.2
    hgt = yy + rowh - y + 0.4
    return (f'<rect x="0.2" y="{y + 0.2:.2f}" width="{w - 0.4:.2f}" height="{hgt - 0.4:.2f}" rx="1.2" fill="#fbf3dc" stroke="{SUN}" '
            f'stroke-width="0.35"/>' + "".join(o)), hgt


# small icons for strips
def ic_mirror(x, y):
    return f'<rect x="{x - 2.3:.2f}" y="{y - 2.0:.2f}" width="4.6" height="4.0" fill="{PLASTIC}" stroke="{INK}" stroke-width="0.3"/>'


def ic_mirror_wrapped(x, y):
    return f'<rect x="{x - 2.3:.2f}" y="{y - 2.0:.2f}" width="4.6" height="4.0" fill="{FOIL}" stroke="{INK}" stroke-width="0.3"/>'


def ic_foil(x, y):
    return (f'<path d="M{x - 2.4:.2f},{y - 2.1:.2f} h4.8 v4.2 h-4.8 Z" fill="{FOIL}" stroke="{MIST}" stroke-width="0.3"/>'
            f'<path d="M{x - 1.6:.2f},{y + 0.6:.2f} l1.2,-1.0 l1.0,0.8 l1.0,-0.9" fill="none" stroke="{MIST}" stroke-width="0.2"/>')


def ic_tape(x, y):
    return tape_icon(x, y, 4.6, 2.0, -20)


def ic_stand(x, y):
    return (f'<path d="M{x - 2.3:.2f},{y + 2.2:.2f} v-4.4 a4.4,4.4 0 0 1 4.4,4.4 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>')


def ic_paper(x, y):
    return f'<rect x="{x - 1.8:.2f}" y="{y - 2.3:.2f}" width="3.6" height="4.6" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'


def ic_marker(x, y):
    return marker(x - 2.6, y + 1.6, 0.32, -30)
