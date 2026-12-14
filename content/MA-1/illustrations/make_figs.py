#!/usr/bin/env python3
"""MA-1 step figures from the real CAD parts (experiments/MA-1/cad/ma_1.py).
Run: .venv/bin/python content/MA-1/illustrations/make_figs.py

World frame (tools/figure.py): X right, Y away from the viewer, Z up; the table is Z = 0.
Rollers in use lie on the table with their axle along Y (web side towards the viewer) and roll along X.
The height of a roller's centre is computed from the real outline (support function), so every picture
of a roller on the table touches the table, and a book on top sits exactly WIDTH = 40 mm up.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MA-1", "cad"))
import ma_1 as X  # noqa: E402
from figure import Item, render_svg  # noqa: E402
from build123d import (Align, Box, Cone, Cylinder, Polygon, Pos, RegularPolygon, Rot, extrude)  # noqa: E402

P = X.build()
out = lambda n: os.path.join(HERE, n)
PROF = {s: X.profile_points(s) for s in ("tri", "round")}
SNAIL = 30.0     # one snail-length (bible: 3 cm)
PITCH = X.WIDTH + SNAIL
STRIP_W = 80.0   # cv4: 8 cm strip (was 10 cm); overhangs a 32 mm roller by 24 mm each side (sp7 follow-up)


def M(fn):
    return lambda V: np.array([fn(*v) for v in V])


def height(shape, phi):
    """centre height of a roller turned by phi (deg) resting on the table."""
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    pr = PROF[shape]
    return -float(np.min(pr[:, 0] * s + pr[:, 1] * c))


def lying(shape, xc, phi=0.0, y0=0.0, zc=None):
    """roller lying on the table, axle along +Y starting at y0 (web end nearest the viewer)."""
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    h = height(shape, phi) if zc is None else zc
    return M(lambda x, y, z: (xc + x * c - y * s, y0 + z, h + x * s + y * c))


def tri(xc, phi=0.0, y0=0.0, zc=None):
    return Item(P["roller_tri"], lying("tri", xc, phi, y0, zc), "sun")


def rnd(xc, phi=0.0, y0=0.0, zc=None):
    return Item(P["roller_round"], lying("round", xc, phi, y0, zc), "coral")


BOOK = Box(300, STRIP_W, 5, align=(Align.CENTER, Align.MIN, Align.MIN))       # the flat cardboard strip, 30 x 8 cm (home kit, not printed)
CARD_L, CARD_H = 210.0, 148.0                                                   # A5 card standing upright on its long edge
CLOSE_H = 60.0   # close-ups (Guess first, Why it works): only the bottom 6 cm of the same A5 card is drawn
BOTTLE = (Cylinder(32.5, 165, align=(Align.CENTER, Align.CENTER, Align.MIN)) +
          Pos(0, 0, 165) * Cone(32.5, 12, 26, align=(Align.CENTER, Align.CENTER, Align.MIN)) +
          Pos(0, 0, 191) * Cylinder(14, 14, align=(Align.CENTER, Align.CENTER, Align.MIN)))   # 0.5 l plastic bottle, real size (prop)
PENCIL = (extrude(RegularPolygon(3.6, 6), amount=150) +
          Pos(0, 0, 150) * Cone(3.6, 0.6, 16, align=(Align.CENTER, Align.CENTER, Align.MIN)))   # hexagonal pencil


CARDBOARD = "#c8a165"   # fx4-11 (judge D r11): the same brown as the p2 'cardboard' kit icon, in every figure


def book(xc, zc=X.WIDTH, tilt=0.0):
    c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    return Item(BOOK, M(lambda x, y, z: (xc + x * c - z * s, y - (STRIP_W - X.ROLLER_LEN) / 2, zc + x * s + z * c)), CARDBOARD)   # centred on the rollers


TABLE = Box(1, 1, 1, align=(Align.MIN, Align.MIN, Align.MAX))


def table(x0, x1, y0=-90, y1=120):
    """the table top (front views): a thin strip at Z = 0"""
    return Item(Box(x1 - x0, y1 - y0, 3, align=(Align.MIN, Align.MIN, Align.MAX)),
                M(lambda x, y, z: (x0 + x, y0 + y, z)), "mist")


# ---------------- parts tray (print orientation, as they come off the bed), labelled in the figure ----------------
from itertools import product  # noqa: E402
import re as _re  # noqa: E402
from figure import camera  # noqa: E402
TRAY_W, TRAY_MARGIN = 170, 3
LABEL_PT = 12.0   # label size in figure mm; the {.tiny} tray (36 mm high) prints at about 0.35 scale: >= 11 pt on paper (checked in the PDF)


def tray():
    items, groups = [], {}
    rows = [[("gate", "sky", "width gate"), ("roller_tri", "sun", "3 triangle rollers"), ("roller_tri", "sun", "3 triangle rollers"),
             ("roller_tri", "sun", "3 triangle rollers")],
            [("insert_S", "plum", "inserts  S"), ("insert_M", "plum", "M"), ("insert_L", "plum", "L"),
             ("roller_round", "coral", "3 round rollers"), ("roller_round", "coral", "3 round rollers"),
             ("roller_round", "coral", "3 round rollers")]]
    y = 0.0
    for row in rows:
        x, depth = 0.0, 0.0
        for nm, colr, lab in row:
            bb = P[nm].bounding_box()
            dx, dy = x - bb.min.X, y - bb.min.Y
            items.append(Item(P[nm], M(lambda a, b, c, dx=dx, dy=dy: (a + dx, b + dy, c)), colr))
            if nm == "roller_round":   # the start notch (top rim, -Y side): placeholder for its pointer label (last round roller wins)
                notch = (dx, dy - (X.WIDTH / 2 - X.WALL / 2), X.ROLLER_LEN - 1.0)
            groups.setdefault(lab, []).extend((cx + dx, cy + dy, cz) for cx, cy, cz in product(
                (bb.min.X, bb.max.X), (bb.min.Y, bb.max.Y), (bb.min.Z, bb.max.Z)))
            x += bb.size.X + 12
            depth = max(depth, bb.size.Y)
        y -= depth + 22
    R = camera("iso")
    side = {"width gate": "left", "3 triangle rollers": "above", "inserts  S": "below-r", "M": "below", "L": "below",
            "3 round rollers": "below"}
    allS = np.array([q for pts in groups.values() for q in pts]) @ R.T
    sc = (TRAY_W - 2 * TRAY_MARGIN) / (allS[:, 0].max() - allS[:, 0].min())
    fs = LABEL_PT / sc
    labels = []
    for lab, pts in groups.items():
        S = np.array(pts) @ R.T
        lo, hi = S[:, :2].min(0), S[:, :2].max(0)
        w = 0.56 * fs * len(lab)
        sx, sy = {"below": ((lo[0] + hi[0]) / 2 - w / 2, lo[1] - 0.9 * fs),
                  "below-r": ((lo[0] + hi[0]) / 2 + 0.3 * fs - w, lo[1] - 0.9 * fs),
                  "above": ((lo[0] + hi[0]) / 2 - w / 2, hi[1] + 0.3 * fs),
                  "left": (lo[0] - w - 0.6 * fs, (lo[1] + hi[1]) / 2 - 0.35 * fs)}[side[lab]]
        wx, wy, wz = R.T @ np.array([sx, sy, 0.0])
        labels.append((wx, wy, wz, lab))
    labels.append((*notch, "@n"))
    return items, labels


def fit_labels(path, pt):
    """grow the viewBox to hold the text labels (render_svg sizes the figure from the parts only)"""
    s = open(path).read().replace('font-size="4.2"', f'font-size="{pt}"')
    vb = [float(v) for v in _re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    x0, y0, x1, y1 = 0.0, 0.0, vb[2], vb[3]
    for m in _re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>([^<]*)</text>', s):
        tx, ty, w = float(m.group(1)), float(m.group(2)), 0.6 * pt * len(m.group(3))
        x0, x1, y0, y1 = min(x0, tx - 1), max(x1, tx + w + 1), min(y0, ty - pt), max(y1, ty + 2)
    W, H = x1 - x0, y1 - y0
    s = _re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                f'viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}" width="{W:.1f}mm" height="{H:.1f}mm"', s, count=1)
    open(path, "w").write(s)



def dim_lines(path, pairs, zkey, ink="#1f2328"):
    """replace placeholder labels by drafting dimension lines: a dashed extension line down from each gap edge
    (placeholder at the roller's widest point) to the dimension line (height of the zkey placeholder), and a
    line with an arrowhead at each end spanning the gap, so the label below reads as a gap, not a roller size"""
    s = open(path).read()
    pos = {m.group(3): (float(m.group(1)), float(m.group(2)))
           for m in _re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>(@[^<]*)</text>', s)}
    s = _re.sub(r'<text [^>]*>@[^<]*</text>', "", s)
    yd = pos[zkey][1]
    g = []
    for a, b in pairs:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        for x, y in ((xa, ya), (xb, yb)):
            g.append(f'<path d="M{x:.2f},{y:.2f} V{yd + 1.6:.2f}" stroke="{ink}" stroke-width="0.4" stroke-dasharray="1.2,0.8"/>')
        h, w = 2.4, 1.0
        g.append(f'<path d="M{xa + h:.2f},{yd:.2f} H{xb - h:.2f}" stroke="{ink}" stroke-width="0.55"/>')
        g.append(f'<path d="M{xa:.2f},{yd:.2f} l{h},{-w} v{2 * w} Z M{xb:.2f},{yd:.2f} l{-h},{-w} v{2 * w} Z" fill="{ink}"/>')
    s = s.replace("</svg>", "".join(g) + "</svg>")
    open(path, "w").write(s)


_ti, _tl = tray()
render_svg(_ti, "iso", out("parts.svg"), width_mm=TRAY_W, labels=_tl, margin=TRAY_MARGIN)


def notch_label(path, pt=LABEL_PT, ink="#1f2328"):
    """r7 (judge G): a pointer label 'start notch' on one round roller's top rim, so the 9-12 per-turn
    instruction refers to a feature already shown in the parts picture"""
    s = open(path).read()
    m = _re.search(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>@n</text>', s)
    nx, ny = float(m.group(1)), float(m.group(2))
    s = s.replace(m.group(0), "")
    tx, ty = nx + 2.2 * pt, ny + 1.4 * pt
    lead = (f'<path d="M{tx - 0.4 * pt:.2f},{ty - 0.35 * pt:.2f} L{nx + 1.2:.2f},{ny + 0.6:.2f}" stroke="{ink}" stroke-width="0.9" fill="none"/>'
            f'<circle cx="{nx:.2f}" cy="{ny:.2f}" r="1.6" fill="none" stroke="{ink}" stroke-width="0.8"/>')
    txt = (f'<text x="{tx:.2f}" y="{ty:.2f}" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
           f'font-size="4.2" font-weight="700" fill="{ink}">start notch</text>')
    s = s.replace("</svg>", lead + txt + "</svg>")
    open(path, "w").write(s)


notch_label(out("parts.svg"))
fit_labels(out("parts.svg"), LABEL_PT)

# ---------------- 1. width gate: stand a roller in window A and turn it ----------------
xa = -(X.BAR_W + X.GATE_A + X.BAR_W + X.GATE_B + 2 * X.BAR_W) / 2 + X.BAR_W + X.GATE_A / 2   # centre of window A
gate_i = Item(P["gate"], None, "sky")
standing = Item(P["roller_tri"], M(lambda x, y, z: (xa + x * math.cos(0.4) - y * math.sin(0.4) - 0.0,
                                                     x * math.sin(0.4) + y * math.cos(0.4) + 1.5, z)), "sun", inside=gate_i)
xb = xa + X.GATE_A / 2 + X.BAR_W + X.GATE_B / 2
render_svg([gate_i, standing], "iso", out("step-1.svg"), width_mm=120, margin=4,
           callouts=[(xa - 60, -20, 30, 1)],
           labels=[(xa - 6, -X.WIN_L / 2 - X.END_W, X.BAR_H / 2, "@A"), (xb - 4, -6, 3, "B")],
           marks=[(xa, 0, X.ROLLER_LEN - 6, "arrow-turn", 0.24, 0, False)])
fit_labels(out("step-1.svg"), 8.0)   # window labels: A on window A's front end bar (the roller fills the window), B inside window B
# top view of the same, used in Why it works (9-12): touches both sides in any position
render_svg([gate_i, standing], "top", out("gate-top.svg"), width_mm=80, margin=4)

# ---------------- 2. three round rollers in a row, one snail-length apart ----------------
# front view: the gaps are visible and labelled; the third roller is being laid down
row = [table(-PITCH - 35, PITCH + 35), rnd(-PITCH), rnd(0), rnd(PITCH, zc=X.WIDTH / 2 + 30)]
render_svg(row, "front", out("step-2.svg"), width_mm=120, margin=3,
           callouts=[(-PITCH - 20, -80, 85, 2)],
           labels=[(-PITCH / 2 - 15, -80, -22, "3 cm"), (PITCH / 2 - 15, -80, -22, "3 cm"),
                   (-PITCH + 20, -80, 20, "@0"), (-20, -80, 20, "@1"), (20, -80, 20, "@2"), (PITCH - 20, -80, 20, "@3"),
                   (0, -80, -9, "@z"), (PITCH - 22, -80, X.WIDTH / 2 + 30, "@t3")])
_m3 = _re.search(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>@t3</text>', open(out("step-2.svg")).read())
T3 = (float(_m3.group(1)), float(_m3.group(2)))      # top-left of the roller being laid down (figure units)
dim_lines(out("step-2.svg"), [("@0", "@1"), ("@2", "@3")], "@z")
fit_labels(out("step-2.svg"), 6.0)

# ---------------- fx4-10 (judge D r10): picture helpers (placeholders '@..' give projected points) ----------------
INK_ = "#1f2328"
FONT_ = 'font-family="Avenir Next, Helvetica, Arial, sans-serif" font-weight="700"'


def pop_marks(path):
    """read an SVG, return (svg text without the '@' placeholder labels, {name: (x, y)} in figure units)"""
    s = open(path).read()
    pos = {m.group(3): (float(m.group(1)), float(m.group(2)))
           for m in _re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>(@[^<]*)</text>', s)}
    return _re.sub(r'<text [^>]*>@[^<]*</text>', "", s), pos


def get_vb(s):
    return [float(v) for v in _re.search(r'viewBox="([^"]+)"', s).group(1).split()]


def set_vb(s, x0, y0, W, H):
    return _re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                   f'viewBox="{x0:.1f} {y0:.1f} {W:.1f} {H:.1f}" width="{W:.1f}mm" height="{H:.1f}mm"', s, count=1)


def add_svg(s, body):
    return s.rstrip()[:-len("</svg>")] + body + "</svg>"


def label(x, y, t, pt, anchor="start", fill=INK_):
    """bold label with a white halo, so it reads over the picture"""
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" {FONT_} font-size="{pt}" fill="{fill}" '
            f'stroke="#ffffff" stroke-width="{pt * 0.28:.2f}" stroke-linejoin="round" paint-order="stroke">{t}</text>')


def leader(x1, y1, x2, y2, sw=0.5, dot=True):
    o = f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{INK_}" stroke-width="{sw}" fill="none"/>'
    if dot:
        o += f'<circle cx="{x2:.2f}" cy="{y2:.2f}" r="{sw * 1.6:.2f}" fill="{INK_}"/>'
    return o


def head(x, y, ang, size, fill=INK_):
    """filled arrowhead with its tip at (x, y), pointing along ang (degrees, SVG frame)"""
    a = math.radians(ang)
    bx, by = x - size * math.cos(a), y - size * math.sin(a)
    nx, ny = -math.sin(a) * size * 0.5, math.cos(a) * size * 0.5
    return f'<path d="M{x:.2f},{y:.2f} L{bx + nx:.2f},{by + ny:.2f} L{bx - nx:.2f},{by - ny:.2f} Z" fill="{fill}"/>'


def dbl_arrow(x1, y1, x2, y2, sw, size, col=INK_):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    k = size / max(math.hypot(x2 - x1, y2 - y1), 1e-6)
    return (f'<path d="M{x1 + (x2 - x1) * k:.2f},{y1 + (y2 - y1) * k:.2f} L{x2 - (x2 - x1) * k:.2f},{y2 - (y2 - y1) * k:.2f}" '
            f'stroke="{col}" stroke-width="{sw}" fill="none"/>' + head(x2, y2, a, size, col) + head(x1, y1, a + 180, size, col))


def badge(cx, cy, d, n):
    """a numbered Sun step circle like the asset callouts (any number; two digits drawn a little narrower)"""
    r = d / 2 * 17 / 20
    fs = d * (21 if len(str(n)) == 1 else 16.5) / 40
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#e0a100" stroke="{INK_}" stroke-width="{d * 2.2 / 40:.2f}"/>'
            f'<text x="{cx:.2f}" y="{cy + fs * 0.36:.2f}" text-anchor="middle" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
            f'font-weight="800" font-size="{fs:.2f}" fill="{INK_}">{n}</text>')


def renumber(path, mapping):
    """replace the asset callouts N by badges with new numbers (Try it continues the Build numbering: 5, 6, ...)"""
    s = open(path).read()

    def f(m):
        n, x, y, w = int(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))
        return badge(x + w / 2, y + w / 2, w, mapping.get(n, n))
    s = _re.sub(r'<use href="[^"]*#callout-(\d)"\s+x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="[-\d.]+"/>', f, s)
    open(path, "w").write(s)


# ---------------- 4. snap the M insert into a triangle roller's hub ----------------
def roller_axis_x(nm, x0, colr):
    """roller lying with its axle along +X (web end at x0), a flat side down."""
    h = height("tri", 0) if "tri" in nm else X.WIDTH / 2
    return Item(P[nm], M(lambda x, y, z: (x0 + z, x, h + y)), colr)


def insert_axis_x(x0, gap, nm="insert_M"):
    h = height("tri", 0)
    return Item(P[nm], M(lambda x, y, z: (x0 - X.FLANGE_T - gap + z, x, h + y)), "plum")


GAP4 = 46.0   # fx4-10: a wider gap, so the arrow from the prong tips into the hub is long enough to read
_h4 = height("tri", 0)
_tip4 = -X.FLANGE_T - GAP4 + P["insert_M"].bounding_box().size.Z
render_svg([roller_axis_x("roller_tri", 0, "sun"), insert_axis_x(0, GAP4)], "iso", out("step-4.svg"), width_mm=120, margin=3,
           arrows=[((_tip4 + 3, 0, _h4), (-2, 0, _h4))],      # fx4-10 (judge D r10): prongs first, into the hub
           callouts=[(-85, 0, 50, 4)],
           labels=[(-58, 0, -12, "M")])
fit_labels(out("step-4.svg"), 10.5)
# fx4-10 (judge D r10): after-state inset, top right: the insert seated, flange flush with the hub, 'click!'
import tempfile  # noqa: E402
_fd, _tmp4 = tempfile.mkstemp(suffix=".svg", dir=HERE)
os.close(_fd)
render_svg([roller_axis_x("roller_tri", 0, "sun"), insert_axis_x(0, 0)], "iso", _tmp4, width_mm=60, margin=2)
_t4 = open(_tmp4).read()
os.remove(_tmp4)
_iw, _ih = get_vb(_t4)[2:]
_s = open(out("step-4.svg")).read()
_vb = get_vb(_s)
_R = 27.0                                   # inset circle radius (figure units)
_icx, _icy = _vb[0] + _vb[2] - _R - 1.0, _vb[1] - _R * 0.55
_k = (2 * _R * 0.78) / max(_iw, _ih)
_inner = _re.sub(r'<svg [^>]*>', f'<svg x="{_icx - _iw * _k / 2:.2f}" y="{_icy - _ih * _k / 2:.2f}" width="{_iw * _k:.2f}" '
                 f'height="{_ih * _k:.2f}" viewBox="0 0 {_iw:.1f} {_ih:.1f}">', _t4, count=1)
_s = add_svg(_s, f'<circle cx="{_icx:.2f}" cy="{_icy:.2f}" r="{_R:.2f}" fill="#ffffff" stroke="{INK_}" stroke-width="0.8"/>' + _inner
             + f'<path d="M{_icx - _R * 0.95:.2f},{_icy + _R * 0.55:.2f} q-8,4 -16,12" stroke="{INK_}" stroke-width="0.6" fill="none" stroke-dasharray="1.6 1.1"/>'
             + label(_icx - _R * 1.05, _icy - _R * 0.55, "click!", 10.5, "end"))
_ntop = _icy - _R - 1.5
open(out("step-4.svg"), "w").write(set_vb(_s, _vb[0], min(_vb[1], _ntop), _vb[2], _vb[3] + max(0.0, _vb[1] - _ntop)))

# ---------------- the pencil wheel and its trace on a card ----------------
Y0 = 0.0                                 # roller web end (towards the viewer)
CARD_Y = Y0 + X.ROLLER_LEN + 8           # card just behind the roller's far end
phi_t, xs, hs = X.centre_path("tri", turns=1.25, n=900)


def ribbon(px, pz, half=0.7):
    pts = [(a, b + half) for a, b in zip(px, pz)] + [(a, b - half) for a, b in zip(px[::-1], pz[::-1])]
    return extrude(Polygon(*pts, align=None), amount=0.4)


def on_card(shape_xz, colr="mist"):
    # sketch in X-Z, laid on the card's front face
    return Item(shape_xz, M(lambda x, y, z: (x, CARD_Y - 0.4 + z, y)), colr)


def wheel_scene(shape, line, phi_end_deg, x_end, card_x0, card_len=CARD_L, bottle=False, card_h=CARD_H):
    # centre_path turns clockwise (rolling to +X); lying() takes counter-clockwise angles
    zc = height(shape, -phi_end_deg)
    r = (tri if shape == "tri" else rnd)(x_end, -phi_end_deg, Y0)
    ins = Item(P["insert_M"], M(lambda x, y, z: (x_end + x, Y0 - X.FLANGE_T + z, zc + y)), "plum")
    pen = Item(PENCIL, M(lambda x, y, z: (x_end + x, CARD_Y - 150.6 + z, zc + y)), "leaf")
    card = Item(Box(card_len, 1.0, card_h, align=(Align.MIN, Align.MIN, Align.MIN)),
                M(lambda x, y, z: (card_x0 + x, CARD_Y + y, z)), "paper")
    its = [table(card_x0 - 5, card_x0 + card_len + 5, -60, CARD_Y + 80), card, r, ins, pen]
    if bottle:   # the full 0.5 l bottle (home kit), standing right behind the upright card, real size
        its.insert(1, Item(BOTTLE, M(lambda x, y, z: (card_x0 + 60 + x, CARD_Y + 1 + 33 + y, z)), "sky"))
    if line is not None:
        its.append(on_card(ribbon(*line)))
    return its


# Try it: the triangle wheel draws a wave (1.25 turns), ending where the roller is now
phi_end = math.degrees(phi_t[-1])
x_off = -60.0
line_tri = (xs + x_off, hs)
render_svg(wheel_scene("tri", line_tri, phi_end, xs[-1] + x_off, x_off - 15, bottle=True),
           "front", out("try-it.svg"), width_mm=150)

# the pencil wheel (iso): insert in the hub, pencil through the middle, no card
zc0 = height("tri", 0)
wheel = [tri(0, 0, Y0), Item(P["insert_M"], M(lambda x, y, z: (x, Y0 - X.FLANGE_T + z, zc0 + y)), "plum"),
         Item(PENCIL, M(lambda x, y, z: (x, X.ROLLER_LEN + 8 - 150.6 + z, zc0 + y)), "leaf")]
render_svg(wheel, "iso", out("wheel.svg"), width_mm=70, margin=4)   # comic panel 15 uses this one (no step number)

# Guess first (6-8): will the pencil draw a straight line or a wavy line?
z_now = height("tri", -phi_end)
# fx4-13 (judge C r13): predict-straight.svg / predict-wavy.svg (options C and D) are drawn by make_comic.py
# predict_cd(): a triangle wheel on a pencil rolling on the floor, its middle dotted, no card, tape or bottle

# Guess first (6-8): will the book ride bumpy or smooth on the triangle rollers?
smooth = [table(-205, 160), tri(-PITCH, 0), tri(0, 37), tri(PITCH, 74), book(0)]
render_svg(smooth, "front", out("predict-smooth.svg"), width_mm=80, margin=3,
           arrows=[((-215, -80, 43), (-160, -80, 43))])
bumpy = [table(-205, 160), tri(-PITCH, 0), tri(0, 37), tri(PITCH, 74), book(0, zc=X.WIDTH + 6, tilt=6)]
render_svg(bumpy, "front", out("predict-bumpy.svg"), width_mm=80, margin=3,
           arrows=[((-215, -80, 48), (-160, -80, 48))])

# ---------------- Why it works: the book stays at 40 mm, but the middles are at different heights ----------------
DOT = Cylinder(2.4, 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
phis = (0, 30, 60)        # flat side down (middle low), half-way, corner down (middle high)
items = [table(-155, 155), book(0, zc=X.WIDTH - 0.3)]   # r9: 0.3 mm down = the tessellation chord loss (39.89 at 60 deg), so the tangent contact draws as touching
for k, ph in enumerate(phis):
    xc = (k - 1) * PITCH
    items.append(tri(xc, ph))
    zc = height("tri", ph)
    items.append(Item(DOT, M(lambda x, y, z, xc=xc, zc=zc: (xc + x, -2.5 + z, zc + y)), "plum"))
lo, hi = height("tri", 0), height("tri", 60)
# fx4-10 (judge D r10): two equal double-headed width arrows, beside the first roller (flat side down) and the
# last (corner down): the same length, table to cardboard; 'same width' under them
_wx = 0.5 * X.WIDTH + 6
render_svg(items, "front", out("why.svg"), width_mm=120,   # r9 (judge Q): heavier outlines than 150, so the rollers visibly touch both lines at print scale
           labels=[(-PITCH - _wx, -80, 0, "@a0"), (-PITCH - _wx, -80, X.WIDTH, "@a1"),
                   (PITCH + _wx, -80, 0, "@b0"), (PITCH + _wx, -80, X.WIDTH, "@b1")])
_s, _p = pop_marks(out("why.svg"))
_vb = get_vb(_s)
_g = ""
for _k0, _k1 in (("@a0", "@a1"), ("@b0", "@b1")):
    (_x0, _y0), (_x1, _y1) = _p[_k0], _p[_k1]
    _g += dbl_arrow(_x0, _y0 - 0.5, _x1, _y1 + 0.5, 0.55, 1.8, "#7a4fa3")
_ly = _vb[1] + _vb[3] + 6.0
_g += (label(_p["@a0"][0] + 4, _ly, "same width", 6.0, "middle", "#7a4fa3") + label(_p["@b0"][0] - 4, _ly, "same width", 6.0, "middle", "#7a4fa3"))
_s = add_svg(_s, _g)
open(out("why.svg"), "w").write(set_vb(_s, _vb[0] - 2, _vb[1], _vb[2] + 4, _vb[3] + 8.0))

# the round wheel draws a straight line (9-12 comparison, Try it)
phi_r, xr, hr = X.centre_path("round", turns=1.25, n=400)
render_svg(wheel_scene("round", (xr + x_off, hr), math.degrees(phi_r[-1]), xr[-1] + x_off, x_off - 15, bottle=True),
           "front", out("trace-round.svg"), width_mm=80, margin=3)
render_svg(wheel_scene("tri", line_tri, phi_end, xs[-1] + x_off, x_off - 15, card_h=CLOSE_H),
           "front", out("trace-tri.svg"), width_mm=80, margin=3)
# fx4-10 (judge D r10): Why it works, wheel: the same close-up plus a dashed level line through the middle's
# average height and an up/down arrow at the hub labelled 'middle' (trace-tri.svg itself stays as the comic uses it)
_hm = float(hs.mean())
_zc_end = height("tri", -phi_end)
render_svg(wheel_scene("tri", line_tri, phi_end, xs[-1] + x_off, x_off - 15, card_h=CLOSE_H),
           "front", out("why-wheel.svg"), width_mm=80, margin=3,
           labels=[(x_off - 10, -80, _hm, "@l0"), (xs[-1] + x_off + 30, -80, _hm, "@l1"),
                   (xs[-1] + x_off - 34, -80, float(hs.min()) - 3, "@u0"), (xs[-1] + x_off - 34, -80, float(hs.max()) + 3, "@u1")])
_s, _p = pop_marks(out("why-wheel.svg"))
_vb = get_vb(_s)
(_x0, _y0), (_x1, _y1) = _p["@l0"], _p["@l1"]
(_u0x, _u0y), (_u1x, _u1y) = _p["@u0"], _p["@u1"]
_g = (f'<path d="M{_x0:.2f},{_y0:.2f} H{_x1:.2f}" stroke="#7a4fa3" stroke-width="0.6" stroke-dasharray="2 1.3"/>'
      + dbl_arrow(_u0x, _u0y + 1.5, _u1x, _u1y - 1.5, 0.6, 1.9, "#7a4fa3")
      + label(_u0x - 2.5, _vb[1] - 1.2, "middle", 5.8, "end", "#7a4fa3")   # fx4-13: 5.8 so it stays >= 11 pt at the 24 mm figure height
      + leader(_u0x - 2.0, _vb[1] - 0.6, _u1x - 0.8, _u1y - 1.0, 0.4, dot=False))
_s = add_svg(_s, _g)
open(out("why-wheel.svg"), "w").write(set_vb(_s, _vb[0], _vb[1] - 6.0, _vb[2], _vb[3] + 6.0))
print("figures written; bob", round(hs.max() - hs.min(), 2), "mm; per turn", round(X.centre_path("tri")[1][-1], 1), "mm")


# =====================================================================================================
# Rework cycle (fx4b): parts-for-this-step strips, the Ride 1 / Ride 2 figure, the pictured trace steps
# =====================================================================================================
from build123d import Axis, Sphere, fillet  # noqa: E402
import tempfile  # noqa: E402

INK = "#1f2328"
FONT = 'font-family="Avenir Next, Helvetica, Arial, sans-serif" font-weight="700"'


def table_under(x0, x1, y0, y1):
    """table top for the iso views (light grey): always drawn first (bias), so it never covers the parts on it"""
    t = table(x0, x1, y0, y1)
    t.bias, t.colour = -1e5, "grey"
    return t


def resize_callouts(path, k):
    """scale every callout circle in an SVG about its centre, kept inside the viewBox
    (the step-4 and trace callouts printed smaller than 1-3)."""
    s = open(path).read()
    vx, vy, vw, vh = [float(v) for v in _re.search(r'viewBox="([^"]+)"', s).group(1).split()]

    def f(m):
        x, y, w, h = map(float, m.group(2, 3, 4, 5))
        cx, cy = x + w / 2, y + h / 2
        nw, nh = w * k, h * k
        nx = min(max(cx - nw / 2, vx + 0.3), vx + vw - nw - 0.3)
        ny = min(max(cy - nh / 2, vy + 0.3), vy + vh - nh - 0.3)
        return f'{m.group(1)} x="{nx:.2f}" y="{ny:.2f}" width="{nw:.2f}" height="{nh:.2f}"'
    s = _re.sub(r'(<use href="[^"]*#callout-\d")\s+x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"', f, s)
    open(path, "w").write(s)


resize_callouts(out("step-4.svg"), 1.3)


# ---------- parts for this step: one small column per Build step, each part drawn from the CAD, with xN ----------
def icon(items, view="iso"):
    """render items to an SVG string; return (inner svg, w, h) in figure mm"""
    fd, tmp = tempfile.mkstemp(suffix=".svg", dir=HERE)
    os.close(fd)
    render_svg(items, view, tmp, width_mm=40, margin=1.5)
    t = open(tmp).read()
    os.remove(tmp)
    vb = [float(v) for v in _re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    rel = os.path.relpath(os.path.join(ROOT, "design/style/assets.svg"), HERE)
    return t, vb[2], vb[3]


def strip(entries, icon_w=14.0, gap=2.5, pt=5.0):
    """entries: [(items, 'x3'), ...] stacked top to bottom; the xN label sits right of each icon.
    Returns (svg body, W, H) in strip units."""
    body, y = [], 0.0
    for items, lab in entries:
        t, w, h = icon(items)
        ih = icon_w * h / w
        inner = _re.sub(r'<svg [^>]*>', f'<svg x="0" y="{y:.2f}" width="{icon_w:.2f}" height="{ih:.2f}" viewBox="0 0 {w:.1f} {h:.1f}">', t, count=1)
        body.append(inner)
        body.append(f'<text x="{icon_w + 1.0:.2f}" y="{y + ih / 2 + pt * 0.36:.2f}" {FONT} font-size="{pt}" fill="{INK}">{lab}</text>')
        y += ih + gap
    return "".join(body), icon_w + 1.0 + pt * 1.35, y - gap


COL_W, STEP_MAXH = 89.5, 46.0   # step-grid column width and figure max-height on the A4 page (templates/booklet-base.css)
MIN_TEXT_MM = 4.25              # 12 pt


def add_parts(path, entries, where):
    """parts for this step: put the xN strip into the step figure, beside the picture.
    where = 'right' / 'left' (the viewBox is extended) or (x, y) (an empty corner of the picture).
    The strip is scaled so its xN labels print at >= 12 pt on the A4 page."""
    sv = open(path).read()
    x0, y0, W, H = [float(v) for v in _re.search(r'viewBox="([^"]+)"', sv).group(1).split()]
    body, sw, sh = strip(entries)
    ext, k = 0.0, 1.0
    for _ in range(6):          # the extension changes the print scale, which changes the strip size: iterate
        scale = min(COL_W / (W + ext), STEP_MAXH / H)
        k = MIN_TEXT_MM / (5.0 * scale)
        ext = 0.0 if isinstance(where, tuple) else sw * k + 3
    if where == "right":
        px, py, nx0, nW = x0 + W + 3, y0 + (H - sh * k) / 2, x0, W + ext
    elif where == "left":
        px, py, nx0, nW = x0 - ext, y0 + (H - sh * k) / 2, x0 - ext, W + ext
    else:
        px, py, nx0, nW = where[0], where[1], x0, W
    g = f'<g transform="translate({px:.2f},{py:.2f}) scale({k:.4f})">{body}</g>'
    sv = _re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                 f'viewBox="{nx0:.1f} {y0:.1f} {nW:.1f} {H:.1f}" width="{nW:.1f}mm" height="{H:.1f}mm"', sv, count=1)
    sv = sv.rstrip()[:-len("</svg>")] + g + "</svg>"
    open(path, "w").write(sv)
    return px, py, k


add_parts(out("step-1.svg"), [([Item(P["gate"], None, "sky")], "×1"), ([Item(P["roller_tri"], None, "sun")], "×1")], "right")
_p2 = add_parts(out("step-2.svg"), [([Item(P["roller_round"], None, "coral")], "×3")], (34, 1))
# fx4-11 (judge D r11): the orientation change is pictured: a turn arrow from the upright roller icon down to the
# roller lying on its side, labelled 'lay it down'
_s, _ = pop_marks(out("step-2.svg"))
_ix, _iy = _p2[0] + 14.0 * _p2[2] * 0.5, _p2[1] + 14.0 * _p2[2] * 1.05      # bottom middle of the upright icon
_ex, _ey = T3[0] - 1.5, T3[1] + 1.0
_cx, _cy = _ix + 2, _ey + 6
_s = add_svg(_s, f'<path d="M{_ix:.2f},{_iy:.2f} Q{_cx:.2f},{_cy:.2f} {_ex - 2.6:.2f},{_ey:.2f}" stroke="{INK_}" stroke-width="0.9" fill="none"/>'
             + head(_ex, _ey, math.degrees(math.atan2(_ey - _cy, _ex - 2.6 - _cx)), 3.0)
             + label(63.5, 8.5, "lay it down", 5.6, "start"))
open(out("step-2.svg"), "w").write(_s)
annotate_A = True
add_parts(out("step-4.svg"), [([Item(P["insert_M"], None, "plum")], "×1"), ([Item(P["roller_tri"], None, "sun")], "×1")], "left")
# d12-4 (D r12, non-blocking): callout 4 goes to the top-left corner of its figure, as for steps 1-3
_s = open(out("step-4.svg")).read()
_vb = get_vb(_s)
_s = _re.sub(r'(<use href="[^"]*#callout-4")\s+x="[-\d.]+" y="[-\d.]+"',
             lambda m: f'{m.group(1)} x="{_vb[0] + 0.5:.2f}" y="{_vb[1] + 0.5:.2f}"', _s)
open(out("step-4.svg"), "w").write(_s)


# ---------- a flat hand (hands only, no character), modelled simply: palm, four fingers, thumb ----------
def hand_shape():
    """outline of a flat right hand seen from above (palm + four fingers + thumb as rounded capsules), 14 mm thick"""
    from shapely.geometry import LineString, box as sbox
    from shapely.ops import unary_union as uu
    palm = sbox(-40, -38, 30, 38).buffer(8, join_style=1).buffer(-6, join_style=1)
    fingers = [LineString([(28, yy), (28 + ln, yy)]).buffer(8.0) for yy, ln in ((-27, 40), (-9, 52), (9, 56), (27, 48))]
    thumb = LineString([(5, -36), (38, -58)]).buffer(8.5)
    wrist = sbox(-70, -30, -38, 30)
    g = uu([palm, wrist, thumb] + fingers).simplify(0.3)
    return extrude(Polygon(*list(g.exterior.coords)[:-1], align=None), amount=14)


HAND = hand_shape()


def hand(xc, zc):
    """right hand lying flat on top of the cardboard, fingers pointing in the push direction (+X), thumb towards the viewer"""
    return Item(HAND, M(lambda x, y, z: (xc + x, 22 + y, zc + z)), "pale")


# ---------- Try it: Ride 1 (round rollers) and Ride 2 (triangle rollers swapped in) ----------
SHIFT = 470.0


def arm_shape():
    """side view of a forearm coming down from the upper left and a hand lying flat on the cardboard
    (hands only, no character): a profile in X-Z, 60 mm thick across Y"""
    from shapely.geometry import LineString
    from shapely.ops import unary_union as uu
    hand_p = LineString([(-40, 9), (45, 6)]).buffer(8.0)          # flat hand, fingertips forward (+X)
    thumb_p = LineString([(-25, 14), (10, 15)]).buffer(6.0)
    arm_p = LineString([(-100, 46), (-45, 16)]).buffer(13.0)       # forearm, up and back
    g = uu([hand_p, thumb_p, arm_p]).simplify(0.3)
    sk = Polygon(*list(g.exterior.coords)[:-1], align=None)
    return extrude(sk, amount=60)


ARM = arm_shape()


def arm(xc, zc):
    """forearm + flat hand resting on the cardboard top (zc), hand centred near xc"""
    return Item(ARM, M(lambda x, y, z: (xc + x, -10 - z, zc + y)), "pale", bias=50)


# ---------------- 3. book on top; push from the back edge; the back roller comes out and goes to the front ----------------
# fx4-11 (judge D r11): a flat hand on the cardboard's back edge, an Ink push arrow along the cardboard, 'back' and
# 'front' named, and the roller's move as an Ink arc (Coral stays for warnings) to its new place at the front (dashed)
items = [table(-240, 215), rnd(-185), rnd(-20), rnd(50), book(10), arm(-78, X.WIDTH + 5)]
render_svg(items, "front", out("step-3.svg"), width_mm=120, margin=3,
           arrows=[((-12, -80, 66), (95, -80, 66))],      # push: along the cardboard, from the hand forwards
           callouts=[(-250, -80, 150, 3)],
           labels=[(-185, -80, 48, "@a"), (-5, -80, 205, "@c"), (178, -80, 50, "@b"), (178, -80, 20, "@g"), (198, -80, 20, "@r"),
                   (-140, -80, -4, "@back"), (160, -80, -4, "@front"), (40, -80, 66, "@push")])
_s, _p = pop_marks(out("step-3.svg"))
(_ax, _ay), (_cx, _cy), (_bx, _by), (_gx, _gy), (_rx, _ry) = _p["@a"], _p["@c"], _p["@b"], _p["@g"], _p["@r"]
_gr = abs(_rx - _gx)
_vb = get_vb(_s)
_s = add_svg(_s, f'<circle cx="{_gx:.2f}" cy="{_gy:.2f}" r="{_gr:.2f}" fill="#fbe3dc" stroke="{INK_}" stroke-width="0.45" stroke-dasharray="1.4 1"/>'
             f'<circle cx="{_gx:.2f}" cy="{_gy:.2f}" r="{_gr * 0.32:.2f}" fill="#ffffff" stroke="{INK_}" stroke-width="0.35" stroke-dasharray="1 0.8"/>'
             f'<path d="M{_ax:.2f},{_ay:.2f} Q{_cx:.2f},{_cy:.2f} {_bx:.2f},{_by - 1.2:.2f}" stroke="{INK_}" stroke-width="0.8" fill="none" stroke-dasharray="2.2 1.3"/>'
             + head(_bx, _by, math.degrees(math.atan2(_by - _cy, _bx - _cx)), 3.0)
             + label(_p["@back"][0], _p["@back"][1] + 6.2, "back", 5.6, "middle")
             + label(_p["@front"][0], _p["@front"][1] + 6.2, "front", 5.6, "middle")
             + label(_p["@push"][0], _p["@push"][1] - 2.2, "push", 5.6, "middle"))
_top = min(_vb[1], (_ay + 2 * _cy + _by) / 4 - 3)
_bot = max(_vb[1] + _vb[3], _p["@back"][1] + 8)
open(out("step-3.svg"), "w").write(set_vb(_s, _vb[0] - 3, _top - 1, _vb[2] + 3, _bot - _top + 1))
add_parts(out("step-3.svg"), [([Item(Box(300, STRIP_W, 5), None, CARDBOARD)], "×1")], (84, 1))


def ride_frame(dz, kind):
    """one ride, drawn dz below the first (the two rides are stacked: Ride 1 on top, Ride 2 below)
    fx4-13 (judge D r13): Ride 2 shows only the swapped-in triangle rollers and the '?': no cardboard and no hand,
    so the picture does not answer 'Bumpy or smooth?' before the child tries it"""
    rs = [rnd(-PITCH), rnd(0), rnd(PITCH)] if kind == "round" else [tri(-PITCH, 0), tri(0, 37), tri(PITCH, 74)]
    its = [table(-190, 170)] + rs + ([book(0), arm(-10, X.WIDTH + 5)] if kind == "round" else [])
    for it in its:
        f = it.world
        it.world = (lambda V, f=f: f(V) + np.array([0.0, 0.0, dz]))
    return its


DZ = -100.0
ride = ride_frame(0, "round") + ride_frame(DZ, "tri")
render_svg(ride, "front", out("ride.svg"), width_mm=120, margin=3,
           arrows=[((45, -80, 70), (150, -80, 70)), ((45, -80, 70 + DZ), (150, -80, 70 + DZ)),
                   ((-160, -80, 28), (-160, -80, 76 + DZ))],
           callouts=[(-160, -80, 52, 1), (-160, -80, 52 + DZ, 2)],
           labels=[(0, -80, 62 + DZ, "?")])
fit_labels(out("ride.svg"), 4.6)
resize_callouts(out("ride.svg"), 0.95)
_r = open(out("ride.svg")).read().replace('font-size="4.6" font-weight="700" fill="#1f2328">?<', 'font-size="9" font-weight="700" fill="#1f2328">?<')
open(out("ride.svg"), "w").write(_r)


# ---------- the pencil trace, step by step (iso, from the front-right) ----------
TAPE_W = 14.0
PAPER_Y0, PAPER_W = -14.0, 38.0   # paper strip under the roller (Y0..ROLLER_LEN), in front of the tape


def trace_base(card_x0=-120.0, card_len=CARD_L, tape=True):
    card = Item(Box(card_len, 1.0, CARD_H, align=(Align.MIN, Align.MIN, Align.MIN)), M(lambda x, y, z: (card_x0 + x, CARD_Y + y, z)), "paper", bias=-1e4)
    its = [table_under(card_x0 - 6, card_x0 + card_len + 6, -112, CARD_Y + 45), card,
           Item(BOTTLE, M(lambda x, y, z: (card_x0 + 60 + x, CARD_Y + 1 + 33 + y, z)), "sky", bias=-2e4)]
    # r9 (judge K): the paper strip (home kit, >= 20 cm) lies on the table along the card; the roller rolls on it
    its.append(Item(Box(card_len - 10, PAPER_W, 0.4, align=(Align.MIN, Align.MIN, Align.MIN)),
                    M(lambda x, y, z: (card_x0 + 5 + x, PAPER_Y0 + y, z)), "paper", bias=-9.5e3))
    if tape:   # one strip of tape along the card's bottom edge: half on the table, half on the card
        its.append(Item(Box(card_len - 10, TAPE_W, 0.8, align=(Align.MIN, Align.MAX, Align.MIN)),
                        M(lambda x, y, z: (card_x0 + 5 + x, CARD_Y + y, z)), "pale", bias=-9e3))
        its.append(Item(Box(card_len - 10, 0.8, TAPE_W, align=(Align.MIN, Align.MAX, Align.MIN)),
                        M(lambda x, y, z: (card_x0 + 5 + x, CARD_Y + y, z)), "pale", bias=-8e3))
    return its


def pencil_wheel(shape, xc, phi=0.0, pushed=True, nm="insert_M"):
    """roller standing on the table, axle along +Y; insert in its hub; pencil through it towards the card"""
    zc = height(shape, phi)
    r = (tri if shape == "tri" else rnd)(xc, phi, Y0)
    ins = Item(P[nm], M(lambda x, y, z: (xc + x, Y0 - X.FLANGE_T + z, zc + y)), "plum")
    back = 0.0 if pushed else 40.0
    pen = Item(PENCIL, M(lambda x, y, z: (xc + x, CARD_Y - 150.6 - back + z, zc + y)), "leaf")
    return [r, ins, pen], zc


from hands import pinch_svg  # noqa: E402  (d12-4: a drawn hand replaces the two 'fingertips' cylinders)
PINCH = 13.0   # the fingertips pinch the pencil 13 mm from its end


def pen_marks(xc, zc, yend):
    """projected points for the drawn hand: the pinch point on the pencil axis, a point further along the pencil,
    and one 20 mm straight up (for the scale)"""
    return [(xc, yend + PINCH, zc, "@pe"), (xc, yend + PINCH + 90, zc, "@pd"), (xc, yend + PINCH, zc + 20, "@pu")]


def add_pinch(path, scale=1.0):
    """d12-4 (judge D r12): draw a child's hand pinching the pencil end (hands.py), in the flat-fill style of the
    pushing hand of steps 3/5/6, on top of the render; the viewBox grows to hold the forearm"""
    s = open(path).read()
    pos = {}
    for nm in ("@pe", "@pd", "@pu"):
        m = _re.search(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>%s</text>' % nm, s)
        pos[nm] = (float(m.group(1)), float(m.group(2)))
        s = s.replace(m.group(0), "")
    k = math.hypot(pos["@pu"][0] - pos["@pe"][0], pos["@pu"][1] - pos["@pe"][1]) / 20.0
    g, (bx0, by0, bx1, by1) = pinch_svg(pos["@pe"], pos["@pd"], k, scale=scale)
    s = add_svg(s, g)
    x0, y0, W, H = get_vb(s)
    nx0, ny0 = min(x0, bx0 - 1), min(y0, by0 - 1)
    nx1, ny1 = max(x0 + W, bx1 + 1), max(y0 + H, by1 + 1)
    open(path, "w").write(set_vb(s, nx0, ny0, nx1 - nx0, ny1 - ny0))
    return pos


def annotate(path, specs, pt=7.4):
    """fx4-10 (judge D r10): named callouts. specs: (placeholder, text, dx, dy, anchor[, leader]); the text sits
    at placeholder + (dx, dy) with a leader line back to the placeholder; the viewBox grows to hold the text."""
    s, pos = pop_marks(path)
    x0, y0, W, H = get_vb(s)
    x1, y1 = x0 + W, y0 + H
    g = ""
    for sp in specs:
        key, t, dx, dy, anc = sp[:5]
        lead = sp[5] if len(sp) > 5 else True
        ax, ay = pos[key]
        tx, ty = ax + dx, ay + dy
        w = 0.58 * pt * len(t)
        lx = {"start": tx, "middle": tx - w / 2, "end": tx - w}[anc]
        if lead:
            ex = min(max(ax, lx), lx + w)
            ey = ty - pt * 0.35 if abs(ex - ax) > 0.5 else (ty - pt * 0.95 if ay < ty else ty + 0.8)
            g += leader(ex, ey, ax, ay, 0.45)
        g += label(tx, ty, t, pt, anc)
        x0, x1, y0, y1 = min(x0, lx - 1), max(x1, lx + w + 1), min(y0, ty - pt - 0.5), max(y1, ty + 1.5)
    s = add_svg(s, g)
    open(path, "w").write(set_vb(s, x0, y0, x1 - x0, y1 - y0))


CALL_T = (-128, CARD_Y, 178)   # step number: top left, beside the card's top corner
# 9 (was 1): tape the card upright, bottle behind, paper strip along the card; every referent named in the picture
render_svg(trace_base(), "iso", out("trace-1.svg"), width_mm=90, margin=4, callouts=[(*CALL_T, 1)],
           labels=[(40, CARD_Y, 95, "@card"), (-40, CARD_Y + 34, 185, "@bottle"), (75, CARD_Y - 0.8, 7, "@tape"),
                   (55, 6, 0.4, "@paper")])
annotate(out("trace-1.svg"), [("@card", "card", 0, 0, "middle", False), ("@bottle", "plastic bottle", 14, -2, "start"),
                              ("@tape", "tape", 14, 2, "start"), ("@paper", "paper strip", 10, 13, "start")])
# 10 (was 2): push the pencil in until its tip touches the card
its, zc = pencil_wheel("tri", 20, pushed=True)
render_svg(trace_base() + its, "iso", out("trace-2.svg"), width_mm=90, margin=4,
           arrows=[((75, -150, zc + 30), (75, -30, zc + 30))], callouts=[(*CALL_T, 2)],
           labels=[(52, CARD_Y - 1, zc, "@tip"), (20, -95, zc, "@pencil")])
annotate(out("trace-2.svg"), [("@tip", "tip touches", 10, -14, "start"), ("@pencil", "pencil", -10, 10, "end")])
# 11 (was 3): two fingertips on the pencil end, roll along the card; the wave starts to appear
phi3, xs3, hs3 = X.centre_path("tri", turns=1.0, n=500)
x3 = xs3[-1] - 110
its, zc = pencil_wheel("tri", x3, -math.degrees(phi3[-1]))
wave3 = Item(ribbon(xs3 - 110, hs3, 1.6), M(lambda x, y, z: (x, CARD_Y - 1.0 + z, y)), "ink", bias=-7e3)
render_svg(trace_base() + its, "iso"   # d12-4 (D r12): the card is left blank: the reader first sees the wave on their own card
          , out("trace-3.svg"), width_mm=90, margin=4,
           arrows=[((x3 + 30, -60, 6), (x3 + 110, -60, 6)),                      # roll along the card
                   ((x3 - 10, CARD_Y - 265, zc + 60), (x3 - 10, CARD_Y - 150, zc + 60))],   # push gently towards the card
           callouts=[(*CALL_T, 3)],
           labels=[(x3 + 110, -60, 6, "@roll"), (x3 - 10, CARD_Y - 265, zc + 60, "@push"), (x3, CARD_Y - 150.6 + PINCH, zc, "@tips")]
           + pen_marks(x3, zc, CARD_Y - 150.6))
add_pinch(out("trace-3.svg"), 1.2)
annotate(out("trace-3.svg"), [("@roll", "roll this way", 2, 13, "middle", False), ("@push", "push gently", -3, -17, "end", False),
                              ("@push", "to the card", -3, -10, "end", False), ("@tips", "2 fingertips", -17, 3, "end")])
# 12 (was 4): a grown-up moves the insert from the triangle roller to a round roller (closer framing, both named)
zt, zr = height("tri", 0), X.WIDTH / 2
t4 = [table_under(-100, 100, -55, 70), tri(-58, 0, Y0), rnd(58, 0, Y0),
      Item(P["insert_M"], M(lambda x, y, z: (0 + x, Y0 - 30 + z, zr + 34 + y)), "plum")]
render_svg(t4, "iso", out("trace-4.svg"), width_mm=90, margin=4,
           arrows=[((-50, -40, zt + 26), (-14, -30, zr + 42)), ((14, -30, zr + 42), (54, -20, zr + 16))],
           callouts=[(-110, -40, 60, 4)],
           labels=[(-58, -40, -4, "@tri"), (58, -40, -4, "@rnd")])
annotate(out("trace-4.svg"), [("@tri", "triangle", 0, 8, "middle", False), ("@rnd", "round", 0, 8, "middle", False)], pt=5.6)
for _n, _new in ((1, 9), (2, 10), (3, 11), (4, 12)):   # Try it continues the Build numbering (judge D r10): 9-12
    resize_callouts(out(f"trace-{_n}.svg"), 1.65)
    renumber(out(f"trace-{_n}.svg"), {_n: _new})
renumber(out("ride.svg"), {1: 5, 2: 6})                  # Ride 1 = step 5, Ride 2 = step 6
# 7: the pencil wheel for Try it, with its own step number and two fingertips on the pencil's long end
# fx4-11 (judge D r11): the wheel stands on the table (a ground plane) on the paper strip; the roll arrow runs along
# the strip, square to the pencil; the two beige shapes are named 'fingertips'
_yend = X.ROLLER_LEN + 8 - 150.6
def wheel_on_table():
    its = [table_under(-75, 150, _yend - 30, 60),
           Item(Box(215, PAPER_W, 0.4, align=(Align.MIN, Align.MIN, Align.MIN)), M(lambda x, y, z: (-65 + x, -3 + y, z)), "paper", bias=-9.5e3),
           tri(0, 0, Y0), Item(P["insert_M"], M(lambda x, y, z: (x, Y0 - X.FLANGE_T + z, zc0 + y)), "plum"),
           Item(PENCIL, M(lambda x, y, z: (x, _yend + z, zc0 + y)), "leaf")]
    return its
render_svg(wheel_on_table(), "iso", out("wheel-step.svg"), width_mm=70, margin=4, callouts=[(-95, -60, 95, 7)],
           arrows=[((40, -3 + PAPER_W / 2, 0.5), (135, -3 + PAPER_W / 2, 0.5))],
           labels=[(135, -3 + PAPER_W / 2, 0.5, "@roll"), (0, _yend + PINCH, zc0, "@tips")] + pen_marks(0, zc0, _yend))
add_pinch(out("wheel-step.svg"), 1.2)
annotate(out("wheel-step.svg"), [("@roll", "roll", 2, 7, "middle", False), ("@tips", "fingertips", -15, -4, "end")], pt=5.6)
resize_callouts(out("wheel-step.svg"), 1.5)
# comic p9 panel 15: the same wheel on the bench, held by Pia's fingertips (light peach skin), no number, no arrow;
# '@tips' is kept as an invisible marker so make_comic.py can join Pia's arm to the fingertips
# d12-4 (judge D r12): no fingertip cylinders; invisible markers 'tips' (6 mm from the pencil end, on its axis) and
# 'tipdir' (further along the pencil) let make_comic.py put Pia's own hand round the pencil end, along the pencil
# fx4-13 (judge D r13): the paper strip is drawn under the wheel, so it stands on the bench, and a 'ground' marker
# (the near end of the contact line) lets make_comic.py put the wheel on the bench top and the bump marks there
render_svg(wheel_on_table()[1:], "iso-left", out("wheel-hold.svg"), width_mm=70, margin=3,
           labels=[(0, _yend + 6, zc0, "@tips"), (0, _yend + 96, zc0, "@dir"), (0, Y0, 0.0, "@ground")])
_s, _p = pop_marks(out("wheel-hold.svg"))
_s = add_svg(_s, f'<circle id="tips" cx="{_p["@tips"][0]:.2f}" cy="{_p["@tips"][1]:.2f}" r="0.1" fill="none"/>'
             f'<circle id="tipdir" cx="{_p["@dir"][0]:.2f}" cy="{_p["@dir"][1]:.2f}" r="0.1" fill="none"/>'
             f'<circle id="ground" cx="{_p["@ground"][0]:.2f}" cy="{_p["@ground"][1]:.2f}" r="0.1" fill="none"/>')
open(out("wheel-hold.svg"), "w").write(_s)
# close-up results for the trace (no bottle; same card, bottom 6 cm), after step 3 and after step 4
render_svg(wheel_scene("round", (xr + x_off, hr), math.degrees(phi_r[-1]), xr[-1] + x_off, x_off - 15, card_h=CLOSE_H),
           "front", out("trace-round-close.svg"), width_mm=80, margin=3)
annotate(out("step-1.svg"), [("@A", "A", -9, 9, "end")], pt=8.0)   # fx4-11 (Q/R/D r11): 'A' clear of the roller

# fx4-11 (judge D r11, non-blocking): step 12 has a small picture of the result: the round wheel's straight line
# above the triangle wheel's wave, on the card
_s = open(out("trace-4.svg")).read()
_vb = get_vb(_s)
_bx, _bw, _bh = _vb[0] + _vb[2] - 63, 62, 17   # fx4-13: wider, for the two blank-line labels
_by = _vb[1] - _bh + 6          # above the rollers: the viewBox grows upwards to hold it
_wv = " ".join(f"{_bx + 3 + t * 0.2:.2f},{_by + 12.5 - 1.6 * math.sin(t / 30 * 2 * math.pi):.2f}" for t in range(0, 101, 2))
_s = add_svg(_s, f'<rect x="{_bx:.2f}" y="{_by:.2f}" width="{_bw}" height="{_bh}" rx="1.2" fill="#ffffff" stroke="{INK_}" stroke-width="0.45"/>'
             f'<path d="M{_bx + 2:.2f},{_by + 7.4:.2f} h13 M{_bx + 2:.2f},{_by + 14.9:.2f} h13" stroke="#8c959f" stroke-width="0.4" stroke-dasharray="1.2 0.9"/>'
             + label(_bx + 16.5, _by + 6.6, "line 1 (triangle)", 4.3) + label(_bx + 16.5, _by + 14.1, "line 2 (round)", 4.3))   # fx4-13 (N r13): blank lines, no result
open(out("trace-4.svg"), "w").write(set_vb(_s, _vb[0], _by - 0.5, _vb[2], _vb[3] + (_vb[1] - _by) + 0.5))


def notch_inset(path, ink=INK_):
    """fx4-11 (judge Q r11): the 3 x 2 mm start notch is too small to see at A4 scale; a round zoom inset beside the
    'start notch' label shows a piece of the round roller's rim with the notch cut in it"""
    s = open(path).read()
    m = _re.search(r'<circle cx="([-\d.]+)" cy="([-\d.]+)" r="1.6" fill="none"', s)
    nx, ny = float(m.group(1)), float(m.group(2))
    cx, cy, R = nx + 52, ny - 16, 11
    g = (f'<path d="M{nx + 1.6:.2f},{ny:.2f} L{cx - R:.2f},{cy:.2f}" stroke="{ink}" stroke-width="0.6" stroke-dasharray="1.4 1"/>'
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R}" fill="#ffffff" stroke="{ink}" stroke-width="0.8"/>'
         f'<clipPath id="nclip"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R - 0.4}"/></clipPath><g clip-path="url(#nclip)">'
         f'<rect x="{cx - R:.2f}" y="{cy - 2:.2f}" width="{2 * R:.2f}" height="{R + 2:.2f}" fill="#d4553a" stroke="{ink}" stroke-width="0.6"/>'
         f'<rect x="{cx - 2.2:.2f}" y="{cy - 2.3:.2f}" width="4.4" height="4.6" fill="#ffffff" stroke="{ink}" stroke-width="0.6"/></g>')
    s = add_svg(s, g)
    x0, y0, W, H = get_vb(s)
    open(path, "w").write(set_vb(s, x0, y0, max(W, cx + R + 1 - x0), max(H, cy + R + 1 - y0)))


notch_inset(out("parts.svg"))
print("rework figures written")
