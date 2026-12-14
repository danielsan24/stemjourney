#!/usr/bin/env python3
"""FL-2 technical figures, drawn from the real CAD parts (experiments/FL-2/cad/fl_2.py), posed by the CAD's own
functions: the cap sits at edge_z(pull) on the tube (fl_2.edge_z, the posed assembly the oracle measures), the scale
marks are drawn where fl_2.mark_heights() cuts them, and every arrow tip and label is taken from the same CAD
geometry as cad/features.json. Household things (water bowl, kitchen scale, tape, hand) are modelled simply here.

World frame (tools/figure.py): X right, Y away from the viewer, Z up. The tube is turned so that its scale (at +X in
the CAD) faces the reader in every figure: one orientation for the whole booklet (stage-3 rule 9).
Each figure is written at its PRINTED width (1 unit = 1 mm on the page; story.md shows it at 100 % width), so text
at 4.0 units prints at 11.3 pt.

Run: .venv/bin/python content/FL-2/illustrations/make_figs.py   (writes the SVGs and figures.json)
"""
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "FL-2", "cad"))
import fl_2 as X  # noqa: E402
import figure as _figure  # noqa: E402
from figure import Item, render_svg, camera  # noqa: E402
_TESS = {}
_tess0 = _figure.tess


def _tess_cached(shape, tol=0.08):
    k = (id(shape), tol)
    if k not in _TESS:
        _TESS[k] = (shape, _tess0(shape, tol))
    return _TESS[k][1]


_figure.tess = _tess_cached
from build123d import Align, Box, Cylinder, Pos  # noqa: E402

out = lambda n: os.path.join(HERE, n)
C3 = (Align.CENTER, Align.CENTER, Align.MIN)
FONT = "Avenir Next, Helvetica, Arial, sans-serif"
INK = "#1f2328"
WATER = "#d3e6f6"
WATER_TOP = "#9cc4e6"
TAPE = "#eef1f4"
SKIN = "#d9a47a"
TUBE_C, CAP_C, POD_C, LID_C = "sun", "coral", "plum", "grey"
LAB = 4.0            # printed label size (mm) = 11.3 pt
FIGS = []            # figures.json manifest

cal = X.calibrate()
HTS = X.mark_heights(cal)
PULL_TOP = X.pull_for(cal, X.SCALE_HI_ML)            # cap edge on the long top mark
PULL_MID = X.pull_for(cal, 160)                       # the comic's middle mark (page 9, after the reveal) only
HUNT_ML = 170                                         # fx-FL-2-2: the cap drawn in the hunt pictures (no number named)
PULL_HUNT = X.pull_for(cal, HUNT_ML)
print("building CAD solids ...")
TUBE = X.tube(cal)
CAP = X.cap("M", in_use=True)
POD = {1: X.pod(1), 2: X.pod(2)}
LID = X.lid()
ORC = json.load(open(os.path.join(ROOT, "experiments", "FL-2", "cad", "oracle.json")))
FEAT = {(f["part"], f["feature"]): f["xyz"] for f in json.load(open(os.path.join(ROOT, "experiments", "FL-2", "cad", "features.json")))}

ROT = np.array([[0.0, 1.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])   # the CAD's +X (the scale) turned to face the reader


def T(Rm, t):
    Rm, t = np.asarray(Rm, float), np.asarray(t, float)
    return lambda V: V @ Rm.T + t


def P(local, base=(0, 0, 0)):
    """a point in the tube's CAD frame -> world (tube turned, standing at base)"""
    return tuple(np.asarray(local, float) @ ROT.T + np.asarray(base, float))


def along(u, p0):
    u = np.array(u, float); u /= np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    xv = np.cross(a, u); xv /= np.linalg.norm(xv)
    return T(np.column_stack([xv, np.cross(u, xv), u]), p0)


def rod(p0, p1, r, colour, bias=0.0):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    L = float(np.linalg.norm(p1 - p0))
    return Item(Cylinder(radius=r, height=L, align=C3), along(p1 - p0, p0), colour, bias=bias)


# ---------------------------------------------------------------- the device, posed
def ticks(base, bias=60.0, below=999.0):
    """the cut scale marks, drawn darkened (as after the grown-up's marker, page 2), where fl_2.mark_heights puts them"""
    R = X.TUBE_OD / 2
    it = []
    for v, z in HTS.items():
        if z > below - 0.6:
            continue     # none under the cap
        # fx-FL-2-2 (D r2 #9): the scale is drawn the same way everywhere: a short mark every 2 ml (drawn thinner, so
        # the four small marks between two numbers stay apart at print size), a long mark every 10 ml
        L = X.TICK_TOP if v == X.SCALE_HI_ML else (X.TICK_LONG if v % X.NUM_STEP_ML == 0 else X.TICK_SHORT)
        th = X.MARK_T if v % X.NUM_STEP_ML == 0 else X.MARK_T * 0.5
        sh = Box(0.4, L, th, align=(Align.MIN, Align.CENTER, Align.CENTER))
        loc = np.array([R + 0.02, X.STRIP_Y0 + L / 2, z])
        it.append(Item(sh, lambda V, loc=loc: (V + loc) @ ROT.T + np.asarray(base, float), "ink", bias=bias))
    return it


def device(pull=0.0, base=(0, 0, 0), tape=False, cap=True, numbers=(140, 160, 180), cap_lift=0.0, tape_loose=False):
    """tube (scale to the reader), the cap at the posed height edge_z(pull) (+ cap_lift when it is not on yet),
    optional tape over the cap edge. Pods are inside the tube and hidden by its wall (true occlusion)."""
    base = np.asarray(base, float)
    ez = X.edge_z(pull)
    items = [Item(TUBE, T(ROT, base), TUBE_C)] + ticks(base, below=(ez + cap_lift) if cap else 999.0)
    labels = []
    if cap:
        items.append(Item(CAP, T(ROT, base + np.array([0, 0, ez + cap_lift])), CAP_C, bias=200.0))
    if tape:
        z0 = ez
        k = 0.55 if tape_loose else 1.0
        items.append(Item(Cylinder(X.CAP_OD / 2 + 0.5, 5.0, align=C3), T(ROT, base + np.array([0, 0, z0])), TAPE, bias=300.0))
        items.append(Item(Cylinder(X.TUBE_OD / 2 + 0.5, 5.0 * k, align=(Align.CENTER, Align.CENTER, Align.MAX)),
                          T(ROT, base + np.array([0, 0, z0])), TAPE, bias=300.0))
    R = X.TUBE_OD / 2
    for v in numbers:
        z = HTS[v]
        if cap and z > ez + cap_lift:
            continue     # under the cap: not visible
        labels.append(num_label(v, base))
    return items, labels


def num_label(v, base=(0, 0, 0), k=0.383):
    """fx-FL-2-2 (D r2 #9): the scale number of the v-ml mark: 140, 160, 180 right of the marks (where the CAD cuts
    them), 150 and 170 just left of the marks, so five numbers fit at 11 pt in a small figure"""
    R = X.TUBE_OD / 2
    if (v // 10) % 2 == 0:
        return (*P((R, X.STRIP_Y0 + X.NUM_X0 + 0.5, HTS[v] - 1.6), base), str(v))
    w = 0.62 * LAB * len(str(v)) / k
    x = P((R, X.STRIP_Y0 - 1.0, 0), base)[0] - w
    return (x, P((R, X.STRIP_Y0, 0), base)[1], HTS[v] + np.asarray(base, float)[2] - 1.6, str(v))


def hand(c, toward, r=8.0, wrist=9.0, bias=400.0, span=None):
    """the hand helper (fx-FL-2-1, judge D63: fingers, not a disc): four fingers wrapped across the front of the part
    at c, a thumb, and the back of the hand cut at the wrist towards `toward`"""
    c = np.array(c, float); u = np.array(toward, float); u /= np.linalg.norm(u)
    half = span if span is not None else X.CAP_OD / 2 + 1.0
    it = []
    for k, dz in enumerate((3.3, -3.3)):     # two broad fingers: thin rods turn to ink outlines at print size
        x0 = c[0] - half + (0.0 if k else 2.0)
        it.append(rod((x0, c[1] - 0.8, c[2] + dz), (c[0] + half * 0.55, c[1] - 0.8, c[2] + dz), r=3.1, colour=SKIN, bias=bias))
    back = c + np.array([half * 0.55 + 3.0, 0.0, 0.0])
    it.append(Item(Box(7.0, 6.0, 12.5, align=(Align.CENTER, Align.CENTER, Align.CENTER)), T(np.eye(3), back), SKIN, bias=bias - 0.5))
    it.append(rod(tuple(back), tuple(back + u * wrist), r=3.4, colour=SKIN, bias=bias - 1.0))
    return it


def hand2d(px, py, tw, grip=True, k=1.0):
    """fx-FL-2-2 (judge D r2 #8): a hand drawn flat in printed mm, cut at the wrist. (px, py) = the tube's right edge
    at the grip height, tw = the tube's printed width. grip=True: four fingers wrapped round the front of the tube,
    the thumb over them, palm and wrist to the right. grip=False: the same hand opened and moved off the tube
    (fingers straight, spread), with a short curved 'let go' arrow from the tube to the hand."""
    sk, ink = SKIN, INK
    k = min(1.0, tw / 17.0)                         # the hand is drawn for a 17 mm tube and scaled to this one
    X0_, Y0_ = px, py
    px, py, tw = 0.0, 0.0, tw / k
    o = []
    if grip:
        fx0 = px - tw * 0.62                       # fingertips on the front of the tube
        o.append(f'<path d="M{px + 3.0:.2f},{py - 2.6:.2f} h6.5 l0.6,5.6 h-7.1 Z" fill="{sk}" stroke="{ink}" '
                 f'stroke-width="0.3" stroke-linejoin="round"/>')                      # wrist, cut at the frame side
        o.append(f'<rect x="{px - 1.0:.2f}" y="{py - 3.9:.2f}" width="5.6" height="7.6" rx="2.2" fill="{sk}" stroke="{ink}" '
                 f'stroke-width="0.3"/>')                                              # palm and back of the hand
        for j in range(4):
            fy = py - 3.4 + j * 1.75
            ln = px + 2.2 - fx0 - (0.6 if j in (0, 3) else 0.0)
            o.append(f'<rect x="{px + 2.2 - ln:.2f}" y="{fy:.2f}" width="{ln:.2f}" height="1.6" rx="0.8" fill="{sk}" '
                     f'stroke="{ink}" stroke-width="0.28"/>')                          # four fingers
        o.append(f'<path d="M{px + 0.6:.2f},{py - 3.9:.2f} q-2.6,-0.3 -3.6,-1.9 q-0.3,-0.9 0.6,-1.0 q1.5,0.4 3.6,1.2 Z" '
                 f'fill="{sk}" stroke="{ink}" stroke-width="0.28" stroke-linejoin="round"/>')   # thumb on top
    else:
        hx = px + 3.2                               # the hand has moved off the tube
        o.append(f'<path d="M{hx + 2.0:.2f},{py + 2.6:.2f} l6.2,2.8 l-1.8,3.6 l-6.0,-3.0 Z" fill="{sk}" stroke="{ink}" '
                 f'stroke-width="0.3" stroke-linejoin="round"/>')                      # wrist
        o.append(f'<rect x="{hx:.2f}" y="{py - 1.6:.2f}" width="5.4" height="5.6" rx="2.0" fill="{sk}" stroke="{ink}" '
                 f'stroke-width="0.3"/>')                                              # palm
        for j, a in enumerate((-14, -5, 4, 13)):
            cx, cy = hx + 0.8 + j * 1.3, py - 1.2
            o.append(f'<rect x="{cx - 0.7:.2f}" y="{cy - 4.2:.2f}" width="1.4" height="4.6" rx="0.7" fill="{sk}" stroke="{ink}" '
                     f'stroke-width="0.26" transform="rotate({a} {cx:.2f} {cy:.2f})"/>')  # fingers open, spread
        o.append(f'<rect x="{hx - 2.6:.2f}" y="{py + 0.2:.2f}" width="3.4" height="1.5" rx="0.75" fill="{sk}" stroke="{ink}" '
                 f'stroke-width="0.26" transform="rotate(-35 {hx:.2f} {py + 1.0:.2f})"/>')     # thumb, open
        # 'let go': a short curved arrow from the tube's edge out to the open hand
        o.append(f'<path d="M{px + 0.4:.2f},{py + 4.6:.2f} q2.6,1.4 5.0,0.2" fill="none" stroke="{ink}" stroke-width="0.6" '
                 f'stroke-linecap="round"/><path d="M{px + 5.6:.2f},{py + 4.8:.2f} l-1.9,-1.1 l0.5,1.9 Z" fill="{ink}" '
                 f'stroke="{ink}" stroke-width="0.3" stroke-linejoin="round"/>')
    return f'<g transform="translate({X0_:.2f},{Y0_:.2f}) scale({k:.3f})">' + "".join(o) + "</g>"


def bowl(x0, x1, z_floor, z_water, y_back=60.0, wall=3.0):
    """a plastic bowl seen from the front, cut open at the front (back wall, floor, sides) and its water"""
    w, cx = x1 - x0, (x0 + x1) / 2
    it = [Item(Box(w, 2.0, z_water - z_floor, align=C3), T(np.eye(3), (cx, y_back, z_floor)), WATER, bias=-2000),
          Item(Box(w, 2.0, 1.6, align=C3), T(np.eye(3), (cx, y_back - 3.0, z_water - 1.6)), WATER_TOP, bias=-1900),
          Item(Box(w + 2 * wall, 60.0, wall, align=(Align.CENTER, Align.CENTER, Align.MAX)), T(np.eye(3), (cx, y_back - 30.0, z_floor)), "grey", bias=-1800),
          Item(Box(wall, 2.0, z_water - z_floor + 18.0, align=C3), T(np.eye(3), (x0 - wall / 2, y_back - 40, z_floor)), "grey", bias=-1700),
          Item(Box(wall, 2.0, z_water - z_floor + 18.0, align=C3), T(np.eye(3), (x1 + wall / 2, y_back - 40, z_floor)), "grey", bias=-1700)]
    return it


def scale_items(cx, z_top, disp="0 g"):
    """a kitchen scale: body and plate; the display text is a label"""
    it = [Item(Box(110.0, 70.0, 26.0, align=(Align.CENTER, Align.CENTER, Align.MAX)), T(np.eye(3), (cx, 20.0, z_top - 3.0)), "grey", bias=-50),
          Item(Box(90.0, 60.0, 3.0, align=C3), T(np.eye(3), (cx, 20.0, z_top - 3.0)), "paper", bias=-40),
          Item(Box(56.0, 1.0, 14.0, align=C3), T(np.eye(3), (cx, 20.0 - 35.6, z_top - 23.0)), "paper", bias=-30)]
    return it, [(cx - 13.0, -16.0, z_top - 19.5, disp)]


# ---------------------------------------------------------------- SVG post-processing (from MC-3's make_figs.py)
def ink_arrows(path, k=1.0, shaft=0.85, head=(3.0, 2.8)):
    t = open(path).read()

    def rep(m):
        ln, x, y, a = float(m.group(1)), float(m.group(3)), float(m.group(4)), float(m.group(5))
        sw, hl, hw = shaft / k, head[0] / k, head[1] / k
        hl = min(hl, 0.6 * ln)
        return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({a:.1f})" class="ink-arrow">'
                f'<path d="M{sw / 2:.2f},0 L{ln - hl * 0.8:.2f},0" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
                f'<path d="M{ln - hl:.2f},{-hw / 2:.2f} L{ln:.2f},0 L{ln - hl:.2f},{hw / 2:.2f} Z" fill="{INK}" stroke="{INK}" '
                f'stroke-width="{sw * 0.4:.2f}" stroke-linejoin="round"/></g>')
    t = re.sub(r'<use href="[^"]*#arrow" x="0" y="[-\d.]+" width="([\d.]+)" height="([\d.]+)" preserveAspectRatio="none" '
               r'transform="translate\(([-\d.]+),([-\d.]+)\) rotate\(([-\d.]+)\)"/>', rep, t)
    open(path, "w").write(t)


def relabel(path, size=LAB, anchor="start"):
    t = open(path).read()
    t = t.replace('font-size="4.2" font-weight="700"',
                  f'font-size="{size}" font-weight="700" text-anchor="{anchor}" stroke="#ffffff" '
                  f'stroke-width="{size * 0.22:.2f}" paint-order="stroke"')
    open(path, "w").write(t)


def scale_of(items, view, width_mm, margin, extra_pts=()):
    """printed mm per world mm of a render_svg call (same computation as figure.py) and the projection"""
    from figure import tess
    R = camera(view)
    pts = []
    for it in items:
        V, F = tess(it.shape)
        pts.append((it.world(V) @ R.T)[:, :2])
    pts = np.vstack(pts)
    lo, hi = pts.min(0), pts.max(0)
    s = (width_mm - 2 * margin) / (hi - lo)[0]
    return s


def dots(arrows=(), labels=(), lab_mm=LAB, k=0.4):
    """invisible specks at arrow ends and label extents so the figure's frame includes them (removed by drop_specks)"""
    pts = []
    for a in arrows:
        pts += [a[0], a[1]]
    for (x, y, z, t) in labels:
        w = 0.62 * lab_mm * len(t) / k
        pts += [(x, y, z - 1.5 / k), (x + w, y, z + lab_mm / k)]
    return [Item(Box(0.02, 0.02, 0.02), T(np.eye(3), p), "paper", bias=-9999) for p in pts]


def drop_specks(path, tol=0.4):
    t = open(path).read()

    def keep(m):
        xy = [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+),(-?[\d.]+)", m.group(1))]
        if not xy:
            return m.group(0)
        xs, ys = [a for a, _ in xy], [b for _, b in xy]
        return "" if (max(xs) - min(xs) < tol and max(ys) - min(ys) < tol) else m.group(0)
    t = re.sub(r'<path d="([^"]*)"[^>]*/>', keep, t)
    open(path, "w").write(t)


def projector(items, view, width_mm, margin):
    """the world -> printed-mm map render_svg will use for these items (same lo/hi/scale computation)"""
    from figure import tess
    Rc = camera(view)
    pts = np.vstack([(it.world(tess(it.shape)[0]) @ Rc.T)[:, :2] for it in items])
    lo, hi = pts.min(0), pts.max(0)
    s = (width_mm - 2 * margin) / (hi - lo)[0]
    return (lambda w: (margin + ((np.asarray(w, float) @ Rc.T)[0] - lo[0]) * s,
                       margin + (hi[1] - (np.asarray(w, float) @ Rc.T)[1]) * s)), s


def fig(name, items, page, kind, width, arrows=(), labels=(), view="front", margin=3.0, entry=None, extra_svg="",
        tips=(), k=None, frame=(), overlay=None):
    """render one figure at its printed width; tips: [(target feature id, arrow tip world, target world)] for the
    manifest (tip gap in printed mm)"""
    p = out(name)
    k = k or width / 125.0
    items = list(items) + dots(arrows, labels, k=k)
    # fx-FL-2-1 (D67, Q76): one frame for a whole row, so every figure of the row has the same scale and height
    items += [Item(Box(0.02, 0.02, 0.02), T(np.eye(3), q), "paper", bias=-9999) for q in frame]
    new = [x for x in (entry or {}).get("new_parts", []) if x.get("id") != "kitchen scale" or True]
    if new:
        names = {"tube": "tube", "cap_M": "cap", "pod_1": "pod 1", "pod_2": "pod 2", "lid": "lid"}
        txt = " · ".join(f"×{x['qty']} {names.get(x['id'], x['id'])}" for x in new)
        from figure import tess as _t
        zs = np.vstack([it.world(_t(it.shape)[0]) for it in items if it.colour != "paper"])
        items.append(Item(Box(0.02, 0.02, 0.02), T(np.eye(3), (zs[:, 0].min(), 0, zs[:, 2].max() + 7.0 / k)), "paper", bias=-9999))
        extra_svg += (f'<text x="1" y="4.2" font-family="{FONT}" font-size="{LAB}" font-weight="800" fill="#7a4fa3" '
                      f'stroke="#ffffff" stroke-width="0.9" paint-order="stroke">{txt}</text>')
    if overlay is not None:                      # fx-FL-2-2: 2-D drawing (hands, break lines) placed from world points
        tx, sc = projector(items, view, width, margin)
        extra_svg = overlay(tx, sc) + extra_svg
    render_svg(items, view, p, arrows=arrows, labels=labels, width_mm=width, margin=margin, extra_svg=extra_svg)
    drop_specks(p)
    ink_arrows(p)
    relabel(p)
    s = scale_of(items, view, width, margin)
    e = {"file": name, "page": page, "kind": kind}
    e.update(entry or {})
    Rc = camera(view)   # the gap is measured on the page: both points projected, depth dropped
    e["arrows"] = [{"target": t, "tip_gap_mm": round(float(np.linalg.norm(((np.subtract(a, b)) @ Rc.T)[:2])) * s, 2)} for t, a, b in tips]
    e.setdefault("min_text_pt", round(LAB / (25.4 / 72), 1))
    FIGS.append(e)
    return p


R = X.TUBE_OD / 2
EZ_IN, EZ_TOP, EZ_MID = X.edge_z(0.0), X.edge_z(PULL_TOP), X.edge_z(PULL_MID)
TOP_OF = lambda pull: X.edge_z(pull) + X.CAP_H     # cap top height
FRONT = -R - 1.0                                    # y of the tube's front surface (world, after ROT)
ALL = ["tube", "cap_M", "pod_1", "pod_2", "lid"]
HIDDEN = ["pod_1", "pod_2", "lid"]                  # inside the closed tube once it is built


# ---------------------------------------------------------------- parts tray (page 2)
BOM_W = 108.0   # printed width of the parts tray (fx-FL-2-1: page-2 room; labels stay 4.2 mm, shown at this width)


# mfx-FL-2 (localization master fix): room for each parts-tray label: about 1.9x its English width (comic.cap_w estimate
# at 4.2 mm), or the widest translation written on 2026-11-28 if wider ("×2 couvercle", fr: 25.8 mm). Fixed numbers, not
# read from locales/, so the figure does not change when a translation does.
BOM_TGT = {"×2 lid": 25.8}


def l10n_room(lab, size, factor=1.9):
    from comic import cap_w
    return max(factor * cap_w(lab, size), BOM_TGT.get(lab, 0.0))


def bom():
    """fx-FL-2-3 (judge D r3 #3): every printed part in its own column, drawn in the same raised view as the page-6
    build steps (pods: the same purple cylinders, lids: the same white discs), all at ONE scale; the 'xN name' label
    centred under its picture; the parts at least 4 mm apart; the 180 / 140 numbers right of the tube outline, level
    with their marks. Each part is rendered alone (figure.render_svg) and the five are placed side by side.
    mfx-FL-2: each column has room for its label at about 1.9x the English width (l10n_room), so the translated
    labels neither touch nor clip; the tray gets wider (page-2 column room), never taller."""
    import tempfile
    view, k, M, GAP, LB = "front-high", 0.20, 0.4, 4.0, 4.2
    lw = lambda t: 0.62 * LB * len(t)                      # label width at 4.2 mm (the estimate dots() uses)
    room = lambda t: max(lw(t), l10n_room(t, LB))
    cols = [("tube", [Item(TUBE, T(ROT, (0, 0, 0)), TUBE_C)] + ticks((0, 0, 0)), "×1 tube"),
            ("cap", [Item(CAP, T(ROT, (0, 0, 0)), CAP_C)], "×1 cap"),
            ("pod1", [Item(POD[1], T(np.eye(3), (0, 0, 0)), POD_C)], "×1 pod 1"),
            ("pod2", [Item(POD[2], T(np.eye(3), (0, 0, 0)), POD_C)], "×1 pod 2"),
            ("lid", [Item(LID, T(np.diag([1.0, -1.0, -1.0]), (0, 0, X.LID_FLANGE + 14.0)), LID_C, bias=1.0),
                     Item(LID, T(np.diag([1.0, -1.0, -1.0]), (0, 0, X.LID_FLANGE)), LID_C)], "×2 lid")]
    parts, x, H = [], 0.0, 0.0
    tmp = tempfile.mkdtemp(prefix=".bom_", dir=HERE)          # inside the project; removed below
    for name, items, lab in cols:
        Rc = camera(view)
        from figure import tess as _t
        pts = np.vstack([(it.world(_t(it.shape)[0]) @ Rc.T)[:, :2] for it in items])
        wpart = (pts[:, 0].max() - pts[:, 0].min()) * k + 2 * M
        f = os.path.join(tmp, name + ".svg")
        render_svg(items, view, f, width_mm=wpart, margin=M)
        t = open(f).read()
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t).group(1).split()]
        inner = t[t.index(">") + 1:t.rindex("</svg>")]
        extra_w = 0.0
        nums = ""
        if name == "tube":                                  # the end numbers right of the outline, level with the marks
            tx, _ = projector(items, view, wpart, M)
            for v in (140, 180):
                px, py = tx((X.TUBE_OD / 2, -X.TUBE_OD / 2, HTS[v]))
                nums += (f'<text x="{wpart + 0.8:.2f}" y="{py + 1.5:.2f}" font-family="{FONT}" font-size="{LB}" '
                         f'font-weight="700" fill="{INK}">{v}</text>')
            extra_w = 0.8 + lw("180")
        left = max(wpart / 2, room(lab) / 2)                # the label is centred under the part itself
        right = max(wpart / 2 + extra_w, room(lab) / 2)
        parts.append((name, inner, vb, wpart, left + right, lab, nums, left))
        H = max(H, vb[3])
    o, x = [], 0.0
    for name, inner, vb, wpart, colw, lab, nums, left in parts:
        px = x + left - wpart / 2
        py = H - vb[3]                                       # every part stands on one base line
        o.append(f'<svg x="{px:.2f}" y="{py:.2f}" width="{vb[2]:.2f}" height="{vb[3]:.2f}" viewBox="0 0 {vb[2]:.2f} {vb[3]:.2f}" '
                 f'overflow="visible">{inner}{nums}</svg>')
        cx = px + wpart / 2                                  # the label centred under the part itself
        o.append(f'<text x="{cx:.2f}" y="{H + LB + 0.6:.2f}" font-family="{FONT}" font-size="{LB}" font-weight="700" '
                 f'text-anchor="middle" fill="{INK}">{lab}</text>')
        x += colw + GAP
    import shutil
    shutil.rmtree(tmp, ignore_errors=True)
    W, Ht = x - GAP, H + LB + 1.8
    open(out("bom.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {Ht:.1f}" '
                                   f'width="{W:.1f}mm" height="{Ht:.1f}mm">' + "".join(o) + "</svg>")
    FIGS.append({"file": "bom.svg", "page": 2, "kind": "bom", "parts_in_state": ALL, "parts_drawn": ALL, "arrows": [],
                 "new_parts": [{"id": "tube", "qty": 1}, {"id": "cap_M", "qty": 1}, {"id": "pod_1", "qty": 1},
                               {"id": "pod_2", "qty": 1}, {"id": "lid", "qty": 2}], "shows_answer": False, "min_text_pt": 11.9,
                 "layout": "fx-FL-2-3: one column per part, one scale (raised view, as page 6), label centred under each part",
                 "hides": "parts only, out of the water"})


# ---------------------------------------------------------------- Build it (page 6): one step, one change, one picture
SW6 = 42.0   # printed width of a page-6 step figure


FRAME6 = [(-R - 24.0, 0, -1.0), (R + 24.0, 0, X.TUBE_H + 12.0 + X.POD_H + 22.0)]   # fx-FL-2-1: steps 1-5 share one frame
WIN = Pos(R / 2 + 1.5, 0, 4.0) * Box(R + 3.0, 1.5 * R, 58.0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def sealed_pod(n, base, bias=50.0, inside=None):
    """a pod as the child is handed it (fx-FL-2-1, Q73): lid glued in (its flange on the rim) and a band of cling film
    and tape round the rim"""
    base = np.asarray(base, float)
    flip = np.diag([1.0, -1.0, -1.0])
    lid_t = T(flip, base + np.array([0, 0, X.POD_H + X.LID_FLANGE]))
    band = Cylinder(X.POD_OD / 2 + 0.45, 7.0, align=C3)
    return [Item(POD[n], T(np.eye(3), base), POD_C, bias=bias, inside=inside),
            Item(LID, lid_t, LID_C, bias=bias + 1, inside=inside),
            Item(band, T(np.eye(3), base + np.array([0, 0, X.POD_H - 4.5])), TAPE, bias=bias + 2, inside=inside)]


def step_pod(n):
    """fx-FL-2-1 (D10): the tube seen a little from above (open top) with a cut-away window; the step's END state is
    drawn: step 1 pod 1 resting on the floor inside, step 2 pod 2 landing on top of pod 1 (both seen in the window)"""
    tube_cut = Item(TUBE - WIN, T(ROT, (0, 0, 0)), TUBE_C)
    items = [tube_cut]
    items += sealed_pod(1, (0, 0, X.TUBE_FLOOR), inside=tube_cut)
    if n == 2:
        items += sealed_pod(2, (0, 0, X.TUBE_FLOOR + X.POD_H + X.LID_FLANGE), bias=60.0, inside=tube_cut)
    tip = (0, 0, X.TUBE_H + 3.0)          # centre plane: in the raised view the tip lands on the open top
    arrows = [((0, 0, X.TUBE_H + 30.0), tip)]
    st = ["tube", "pod_1"] + (["pod_2"] if n == 2 else [])
    fig(f"step-{n}.svg", items, 6, "build", SW6, arrows=arrows, view="front-high", frame=FRAME6,
        tips=[("tube.open_end", tip, P(FEAT[("tube", "open_end")]))],
        entry={"step": str(n), "parts_in_state": st + ["lid"], "parts_drawn": st + ["lid"],
               "omitted_named_in_caption": ["lid"],
               "omitted_note": "the lids are glued in the pods (drawn on them); the tube is drawn with a cut-away window",
               "new_parts": [{"id": f"pod_{n}", "qty": 1}], "shows_answer": False, "hides": "no water: build only"})


def callout(z, text, tape=False):
    """fx-FL-2-1 (Q17, Q18, D11): the number of the tick the cap edge sits on, level with the edge, beside the cap"""
    return (X.CAP_OD / 2 + (2.6 if tape else 2.0), 0, z - 1.7, text)


def step3():
    items, labels = device(pull=PULL_TOP, cap_lift=14.0, numbers=(140, 150, 160, 170, 180))
    top = TOP_OF(PULL_TOP) + 14.0
    tip = (0, FRONT - 40, X.TUBE_H + 4.0)
    arrows = [((0, FRONT - 40, top + 22), (0, FRONT - 40, top + 4))]
    fig("step-3.svg", items, 6, "build", SW6, arrows=arrows, labels=labels, frame=FRAME6,
        tips=[("tube.open_end", (0, 0, X.edge_z(PULL_TOP) + 14.0), P(FEAT[("tube", "open_end")]))],
        entry={"step": "3", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "new_parts": [{"id": "cap_M", "qty": 1}], "shows_answer": False, "hides": "no water: build only",
               "tip_note": "the cap's open end is drawn over the tube's open end; the arrow pushes the cap down onto it"})


def step4():
    items, labels = device(pull=0.0, numbers=())
    top = TOP_OF(0.0)
    tip = (0, FRONT - 40, top + 2.0)
    arrows = [((0, FRONT - 40, top + 24), tip)]
    labels = [callout(EZ_IN, str(ORC["reading_cap_in"]))]
    fig("step-4.svg", items, 6, "build", SW6, arrows=arrows, labels=labels, frame=FRAME6,
        tips=[("cap_M.closed_top", tip, (0, 0, top))],
        entry={"step": "4", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "new_parts": [], "no_new_parts_reason": "pushes the cap of step 3 down; end state: the cap edge on the 142 tick",
               "reading_callout": ORC["reading_cap_in"], "shows_answer": False, "hides": "no water"})


def step5():
    items, labels = device(pull=0.0, tape=True, numbers=())
    arrows = [((-R - 22, FRONT - 30, EZ_IN + 1.0), (-R - 3.0, FRONT - 30, EZ_IN + 1.0))]
    fig("step-5.svg", items, 6, "build", SW6, arrows=arrows, labels=[callout(EZ_IN, str(ORC["reading_cap_in"]), True)],
        frame=FRAME6, tips=[("tube.tape_seam_band", (-R - 3.0, FRONT, EZ_IN + 1.0), (-R, FRONT, EZ_IN))],
        entry={"step": "5", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "new_parts": [{"id": "tape", "qty": 1, "note": "one turn, household"}], "reading_callout": ORC["reading_cap_in"],
               "shows_answer": False, "hides": "no water"})


def step6():
    items, lab = scale_items(0.0, 0.0, "0 g")
    tip = (12.0, -16.0, -10.0)
    arrows = [((40.0, -16.0, 14.0), (14.0, -16.0, -8.0))]
    fig("step-6.svg", items, 6, "build", SW6, arrows=arrows, labels=lab,
        tips=[("scale.display", (14.0, -16.0, -8.0), tip)],
        entry={"step": "6", "parts_in_state": [], "parts_drawn": [], "new_parts": [{"id": "kitchen scale", "qty": 1}],
               "shows_answer": False, "hides": "no tube yet"})


def step7():
    items, lab = scale_items(0.0, 0.0, "160 g")
    d, labels = device(pull=0.0, tape=True, base=(0, 20.0, 0.0), numbers=(140,))
    items += [Item(i.shape, i.world, i.colour, bias=i.bias + 100) for i in d]
    tip = (0, FRONT, TOP_OF(0.0) + 2.0)
    arrows = [((0, FRONT, TOP_OF(0.0) + 26), tip)]
    fig("step-7.svg", items, 6, "build", SW6, arrows=arrows, labels=lab,
        tips=[("cap_M.closed_top", tip, (0, 0, TOP_OF(0.0)))],
        entry={"step": "7", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "new_parts": [], "no_new_parts_reason": "the built tube goes on the scale", "shows_answer": False,
               "hides": "no water: the weight only (the grams are the adult's target, page 2)"})


# ---------------------------------------------------------------- Try it (pages 7-8)
SW7 = 34.0    # printed width of a page-7 figure
SW8 = 27.5    # printed width of a page-8 figure
ZF, ZW = 0.0, 115.0         # bowl floor and water surface (world mm) for the water figures (drawn shallower than 15 cm to fit)
X0, X1 = -38.0, 38.0
GZF, GZW = -30.0, 160.0     # the deeper bowl of the Guess first! cards (top, middle and bottom must read apart)


def water_fig(name, page, step, pull, zbase, held=False, arrows=(), lab=(), tape=True, q=False, entry=None, tips=(), frame=()):
    items = bowl(X0, X1, ZF, ZW)
    d, labels = device(pull=pull, tape=tape, base=(0, 0, zbase), numbers=())
    items += d
    ov = None
    if held:
        gz = zbase + TOP_OF(pull) - 12.0
        ov = lambda tx, sc: hand2d(*tx((R, 0, gz)), tw=X.TUBE_OD * sc, grip=(held != "open"))
    if q:
        lab = list(lab) + [(R + 4.0, -80, zbase + TOP_OF(pull) - 10, "?")]
    e = {"step": str(step), "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
         "shows_answer": False}
    e.update(entry or {})
    return fig(name, items, page, "try", SW7, arrows=arrows, labels=list(lab), entry=e, tips=tips, frame=frame, overlay=ov)


def paper_items(c, w=30.0, h=16.0):
    """fx-FL-2-2 (judge B r2 #16, brief decision 1): a sheet of kitchen paper (home kit 'paper'), folded once, held
    against the tube: white with its fold line (no towel anywhere)"""
    c = np.asarray(c, float)
    return [Item(Box(w, 1.0, h, align=C3), T(np.eye(3), c), "paper", bias=500),
            Item(Box(w + 0.2, 0.3, 0.5, align=C3), T(np.eye(3), c + np.array([0, -0.7, h * 0.5])), "grey", bias=501)]


def bowl_deep_top(x0, x1, z_cut, z_water, wall=3.0):
    """fx-FL-2-2 (judge D r2 #8): the SAME deep container as steps 9-11, cut off by the picture below z_cut: water
    and side walls run to the cut, no floor (a break line is drawn there by deep_break), so it never reads as a tray"""
    w, cx, y_back = x1 - x0, (x0 + x1) / 2, 60.0
    return [Item(Box(w, 2.0, z_water - z_cut, align=C3), T(np.eye(3), (cx, y_back, z_cut)), WATER, bias=-2000),
            Item(Box(w, 2.0, 1.6, align=C3), T(np.eye(3), (cx, y_back - 3.0, z_water - 1.6)), WATER_TOP, bias=-1900),
            Item(Box(wall, 2.0, z_water - z_cut + 18.0, align=C3), T(np.eye(3), (x0 - wall / 2, y_back - 40, z_cut)), "grey", bias=-1700),
            Item(Box(wall, 2.0, z_water - z_cut + 18.0, align=C3), T(np.eye(3), (x1 + wall / 2, y_back - 40, z_cut)), "grey", bias=-1700)]


def deep_break(tx, x0, x1, z_cut, wall=3.0):
    """the break line across the bottom of a cut-off deep container (the water goes on below)"""
    a, b = tx((x0 - wall, 0, z_cut)), tx((x1 + wall, 0, z_cut))
    n = 8
    pts = " ".join(f"L{a[0] + (b[0] - a[0]) * i / n:.2f},{a[1] - (0.0 if i % 2 == 0 else 1.0):.2f}" for i in range(1, n + 1))
    a, b = (a[0] + 0.6, a[1]), (b[0] - 0.6, b[1])
    return (f'<path d="M{a[0] - 0.8:.2f},{a[1] - 0.9:.2f} L{b[0] + 0.8:.2f},{b[1] - 0.9:.2f} V{b[1] + 3:.2f} H{a[0] - 0.8:.2f} Z" fill="#ffffff"/>'
            f'<path d="M{a[0]:.2f},{a[1] - 0.9:.2f} {pts.replace(",", ",~").replace(",~", ",")}" fill="none" stroke="{INK}" stroke-width="0.4" '
            f'stroke-linejoin="round" transform="translate(0,-0.9)"/>')


def ghost_edge(tx, z_old, z_new):
    """fx-FL-2-3 (D r3 #7): where the cap edge WAS: a dashed outline of the cap's lower part, from its old edge up to
    the new edge (drawn over the tube that the cap has uncovered)"""
    hw = X.CAP_OD / 2
    a, b = tx((-hw, -60, z_old)), tx((hw, -60, z_old))
    c, d = tx((-hw, -60, z_new - 1.5)), tx((hw, -60, z_new - 1.5))
    return (f'<path d="M{c[0]:.2f},{c[1]:.2f} L{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f} L{d[0]:.2f},{d[1]:.2f}" fill="none" '
            f'stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.1 0.8"/>')


def ghost_cap(tx, z_old, z_new):
    """fx-FL-2-3 (D r3 #7, step 20): where the cap WAS before it slid down: a dashed outline of its upper part, above
    the solid cap"""
    hw = X.CAP_OD / 2
    a, b = tx((-hw, -60, z_old + X.CAP_H)), tx((hw, -60, z_old + X.CAP_H))
    c, d = tx((-hw, -60, z_new + X.CAP_H)), tx((hw, -60, z_new + X.CAP_H))
    return (f'<path d="M{c[0]:.2f},{c[1]:.2f} L{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f} L{d[0]:.2f},{d[1]:.2f}" fill="none" '
            f'stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.1 0.8"/>')


def try14_strip():
    """fx-FL-2-4 (judge D r4 #2): step 14 as a 2 x 2 picture strip in the 27.5 mm slot. Each frame is drawn from the
    CAD parts at one shared scale (one world frame for all four)."""
    import tempfile
    CW, CH, G, TOPH = 13.25, 17.0, 1.0, 5.6               # cell width/height (printed mm), gap, the '×1 paper' line
    FR = [(-62.0, 0, -12.0), (92.0, 0, 170.0)]           # one world frame for the four cells (same scale)
    sc = (CW - 2 * 0.6) / (FR[1][0] - FR[0][0])
    def frame_items():
        return [Item(Box(0.02, 0.02, 0.02), T(np.eye(3), q), "paper", bias=-9999) for q in FR]
    def arrow2d(a, b, col=INK):
        (x0, y0), (x1, y1) = a, b
        L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
        hl, hw = 1.5, 1.4
        bx, by = x1 - ux * hl, y1 - uy * hl
        return (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{col}" stroke-width="0.55" stroke-linecap="round"/>'
                f'<path d="M{x1:.2f},{y1:.2f} L{bx - uy * hw / 2:.2f},{by + ux * hw / 2:.2f} L{bx + uy * hw / 2:.2f},{by - ux * hw / 2:.2f} Z" '
                f'fill="{col}" stroke="{col}" stroke-width="0.2" stroke-linejoin="round"/>')
    def cell(items, ov):
        items = list(items) + frame_items()
        tx, _ = projector(items, "front", CW, 0.6)
        fd, tmp = tempfile.mkstemp(suffix=".svg", dir=os.path.join(ROOT, "scratch", "FL-2", "fx-FL-2-4"))
        os.close(fd)
        render_svg(items, "front", tmp, width_mm=CW, margin=0.6, extra_svg=ov(tx))
        drop_specks(tmp)
        t = open(tmp).read(); os.remove(tmp)
        vb = re.search(r'viewBox="([^"]*)"', t).group(1)
        body = re.sub(r'^.*?<svg[^>]*>', "", t, flags=re.S)
        body = re.sub(r'<title>.*?</title>', "", body, flags=re.S).replace("</svg>", "")
        return vb, body
    cells = []
    # (1) cap off: lifted clear of the tube, arrow up beside it
    LIFT = X.TUBE_H - EZ_IN + 8.0
    d, _ = device(pull=0.0, numbers=(), cap_lift=LIFT)
    zl = EZ_IN + LIFT
    cells.append(cell(d, lambda tx: arrow2d(tx((-X.CAP_OD / 2 - 9, -80, zl + 4)), tx((-X.CAP_OD / 2 - 9, -80, zl + 44)))))
    # (2) the open tube tipped over the sink (open end down to the right), drops falling into the sink
    th = math.radians(125.0)
    Rt = np.array([[math.cos(th), 0.0, math.sin(th)], [0.0, 1.0, 0.0], [-math.sin(th), 0.0, math.cos(th)]])
    base = np.array([-30.0, 0.0, 120.0])
    it2 = [Item(TUBE, T(Rt @ ROT, base), TUBE_C)]
    sx0, sx1, sz = 0.0, 88.0, 0.0                       # the sink: a grey basin under the open end
    it2 += [Item(Box(sx1 - sx0 + 6, 40.0, 3.0, align=C3), T(np.eye(3), ((sx0 + sx1) / 2, 40, sz)), "grey", bias=-1800),
            Item(Box(3.0, 2.0, 34.0, align=C3), T(np.eye(3), (sx0, 0, sz)), "grey", bias=-1700),
            Item(Box(3.0, 2.0, 34.0, align=C3), T(np.eye(3), (sx1, 0, sz)), "grey", bias=-1700)]
    mouth = Rt @ np.array([0.0, 0.0, X.TUBE_H]) + base
    def drops(tx):
        o = ""
        for dx, dz in ((-6, -14), (4, -26), (-2, -40), (6, -52)):
            x, y = tx((mouth[0] + dx, -80, mouth[2] + dz))
            o += (f'<path d="M{x:.2f},{y - 1.0:.2f} q0.75,0.9 0.6,1.3 a0.6,0.6 0 0 1 -1.2,0 q-0.15,-0.4 0.6,-1.3 Z" '
                  f'fill="#3d8bd4" stroke="{INK}" stroke-width="0.15"/>')
        return o
    cells.append(cell(it2, drops))
    # (3) dry the rim with a sheet of paper (arrow onto the paper); the cap waits beside the tube, open end up
    d, _ = device(pull=0.0, cap=False, numbers=())
    d.append(Item(X.cap("M", in_use=True), T(ROT, (58.0, 0, 0)), CAP_C, bias=100.0))
    def sheet(tx):                                          # a sheet of paper (white, fold line) wiping the rim
        cx, cy = tx((4.0, -80, X.TUBE_H))
        pts = [(-2.6, -1.9), (3.4, -2.5), (3.0, 1.3), (-2.9, 1.7)]
        poly = " ".join(f"{cx + u:.2f},{cy + v:.2f}" for u, v in pts)
        return (f'<polygon points="{poly}" fill="#ffffff" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>'
                f'<path d="M{cx - 2.75:.2f},{cy - 0.1:.2f} L{cx + 3.2:.2f},{cy - 0.6:.2f}" stroke="#9aa3ad" stroke-width="0.2"/>'
                + arrow2d((cx - 3.6, cy - 6.6), (cx - 1.4, cy - 2.6)))
    cells.append(cell(d, sheet))
    # (4) cap back on: just above its place, arrow down
    d, _ = device(pull=0.0, numbers=(), cap_lift=14.0)
    zl = EZ_IN + 14.0 + X.CAP_H
    cells.append(cell(d, lambda tx: arrow2d(tx((-X.CAP_OD / 2 - 9, -80, zl + 30)), tx((-X.CAP_OD / 2 - 9, -80, zl - 6)))))
    W = 2 * CW + G
    H = TOPH + 2 * CH + G
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}" width="{W:.1f}mm" height="{H:.1f}mm" role="img" aria-label="">',
         f'<title></title>',
         f'<text x="1" y="4.2" font-family="{FONT}" font-size="{LAB}" font-weight="800" fill="#7a4fa3" stroke="#ffffff" '
         f'stroke-width="0.9" paint-order="stroke">×1 paper</text>']
    for n, (vb, body) in enumerate(cells):
        x, y = (n % 2) * (CW + G), TOPH + (n // 2) * (CH + G)
        vw, vh = [float(v) for v in vb.split()[2:]]
        o.append(f'<rect x="{x + 0.15:.2f}" y="{y + 0.15:.2f}" width="{CW - 0.3:.2f}" height="{CH - 0.3:.2f}" rx="1.2" fill="#ffffff" '
                 f'stroke="#9aa3ad" stroke-width="0.3"/>')
        o.append(f'<svg x="{x:.2f}" y="{y + (CH - vh) / 2:.2f}" width="{vw:.2f}" height="{vh:.2f}" viewBox="{vb}">{body}</svg>')
    o.append("</svg>")
    p = out("try-14.svg")
    open(p, "w").write("".join(o))
    FIGS.append({"file": "try-14.svg", "page": 7, "kind": "try", "step": "14", "parts_in_state": ALL,
                 "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
                 "new_parts": [{"id": "paper", "qty": 1, "note": "home kit: a sheet of kitchen paper"}], "shows_answer": False,
                 "frames": ["cap off (arrow up)", "tube tipped over the sink, drops", "paper dries the rim (arrow), cap beside",
                            "cap back on (arrow down)"],
                 "action_note": "fx-FL-2-4 (D r4 #2): one step, a 2 x 2 strip: every action of the step text drawn",
                 "arrows": [], "no_arrow_reason": "2-D arrows inside the strip frames (one per action that moves a part)",
                 "min_text_pt": round(LAB / (25.4 / 72), 1), "hides": "out of the water: emptying and drying only"})
    return p


def try_figs():
    """fx-FL-2-1: step 14 (dry with a towel) is new, so Try it 2 is steps 12-17 and the hunt 18-23 (one action per
    step, BUILDER rule 14); every reading is a callout level with the cap edge naming the tick it sits on (Q17, Q18)"""
    CIN, CTOP = str(ORC["reading_cap_in"]), str(ORC["reading_cap_out"])
    ZC = ZW - 34.0
    F7 = [(-R - 26.0, 0, 0.0), (R + 26.0, 0, 0.0)]        # page 7 row 1: one width, one scale
    F8 = [(-R - 12.0, 0, 0.0), (R + 34.0, 0, 0.0)]        # page 7 row 2 and page 8 (27.5 mm figures)
    # 8: look at the cap edge (cap in): the arrow ends at the cap edge; the callout names its tick, 142
    items, _ = device(pull=0.0, tape=True, numbers=())
    a0 = (R + 14, FRONT - 20, EZ_IN - 24)
    fig("try-8.svg", items, 7, "try", SW7, arrows=[(a0, (R + 2.0, FRONT - 20, EZ_IN - 1.0))], labels=[callout(EZ_IN, CIN, True)],
        frame=F7, tips=[("tube.cap_edge_cap_in", (R + 2.0, FRONT, EZ_IN - 1.0), (R, FRONT, EZ_IN))],
        entry={"step": "8", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "reading_callout": ORC["reading_cap_in"], "shows_answer": False, "hides": "out of the water: the reading only (cap in)"})
    # 9: a hand lets go of the cap-in tube under the water, upright
    zb = 18.0
    water_fig("try-9.svg", 7, 9, 0.0, zb, held="open", frame=F7,
              entry={"hides": "cap in only (the baseline, page 4); the cap-out test is not drawn",
                     "no_arrow_reason": "fx-FL-2-2 (D r2 #8): the open hand and its short curved 'let go' arrow show the release"})
    # 10: count to 15 while it goes down (cap in: the baseline already seen on page 4)
    water_fig("try-10.svg", 7, 10, 0.0, ZF, lab=[(X0 + 2, -80, ZW - 14, "1, 2 … 15")], frame=F7,
              entry={"hides": "cap in only (the baseline seen on page 4)"})
    # 11: say what it did (cap in)
    water_fig("try-11.svg", 7, 11, 0.0, ZF, lab=[(X0 + 4, -80, ZW - 14, "say it")], frame=F7,
              entry={"hides": "cap in only (the baseline seen on page 4)"})
    # 12: take the tube out of the water (arrow up)
    zb = ZW + 3.0                                          # ZC: the deep container, cut off below (no floor, break line)
    items = bowl_deep_top(X0, X1, ZC, ZW)
    d, _ = device(pull=0.0, tape=True, base=(0, 0, zb), numbers=())
    items += d
    gz = zb + TOP_OF(0.0) - 12.0
    fig("try-12.svg", items, 7, "try", SW8, arrows=[((-R - 7, FRONT - 30, zb + 10), (-R - 7, FRONT - 30, zb + 60))],
        tips=[("tube.side", (-R - 7, FRONT, zb + 10), (-R - 1, FRONT, zb + 10))], frame=[(q[0], 0, ZC) for q in F8],
        overlay=lambda tx, sc: hand2d(*tx((R, 0, gz)), tw=X.TUBE_OD * sc) + deep_break(tx, X0, X1, ZC),
        entry={"step": "12", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "shows_answer": False, "hides": "the tube is out of the water"})
    # 13: peel off the tape (a loose tape end, arrow away from the seam)
    items, _ = device(pull=0.0, tape=True, tape_loose=True, numbers=())
    items.append(Item(Box(16.0, 0.6, 5.0, align=(Align.MIN, Align.CENTER, Align.CENTER)), T(np.eye(3), (R + 0.5, FRONT - 0.5, EZ_IN + 2.5)), TAPE, bias=20))
    fig("try-13.svg", items, 7, "try", SW8, arrows=[((R + 17, FRONT - 20, EZ_IN + 2.5), (R + 32, FRONT - 20, EZ_IN + 2.5))],
        frame=F8, tips=[("tube.tape_seam_band", (R + 17, FRONT, EZ_IN + 2.5), (R + 16.5, FRONT, EZ_IN + 2.5))],
        entry={"step": "13", "adult_help": "6-8: a grown-up may start the peel (R r2 #57)", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "shows_answer": False, "hides": "out of the water"})
    # 14 (fx-FL-2-4, judge D r4 #2): one step, four small frames in the same slot, read left to right, top to
    # bottom: (1) cap off, arrow up; (2) the open tube tipped over the sink, drops falling; (3) a sheet of paper
    # dries the tube rim, arrow on it, the cap beside it; (4) cap back on, arrow down. Every action of the step text
    # is drawn, so the step count and the page fit do not change.
    try14_strip()
    # 15: slide the cap out to the top mark (fx-FL-2-3, judge D r3 #7: a dashed ghost of the cap edge where it was, at
    # 142, the solid cap edge at 180, and the arrow on the cap rim from the old edge to the new one)
    items, _ = device(pull=PULL_TOP, numbers=())
    XA = -X.CAP_OD / 2 + 5.0
    fig("try-15.svg", items, 7, "try", SW8, arrows=[((XA, FRONT - 40, EZ_IN + 0.6), (XA, FRONT - 40, EZ_TOP - 0.4))],
        labels=[callout(EZ_TOP, CTOP)], frame=F8, overlay=lambda tx, sc: ghost_edge(tx, EZ_IN, EZ_TOP),
        tips=[("tube.cap_edge_top_mark", (XA, FRONT, EZ_TOP - 0.4), (XA, FRONT, EZ_TOP))],
        entry={"step": "15", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "reading_callout": ORC["reading_cap_out"], "shows_answer": False,
               "hides": "out of the water: the cap position only, no result"})
    # 16: a new turn of tape over the cap edge at the top mark
    items, labels = device(pull=PULL_TOP, tape=True, numbers=())
    fig("try-16.svg", items, 7, "try", SW8, arrows=[((-R - 12, FRONT - 30, EZ_TOP + 1), (-R - 3, FRONT - 30, EZ_TOP + 1))],
        labels=[callout(EZ_TOP, CTOP, True)], frame=F8,
        tips=[("tube.tape_seam_band", (-R - 3, FRONT, EZ_TOP + 1), (-R, FRONT, EZ_TOP))],
        entry={"step": "16", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "reading_callout": ORC["reading_cap_out"], "shows_answer": False, "hides": "out of the water"})
    # 17: the cap-out tube held in a hand just ABOVE the water, a big "?": the result is hidden
    zb = ZW + 4.0
    items = bowl_deep_top(X0, X1, ZC, ZW)
    d, _ = device(pull=PULL_TOP, tape=True, base=(0, 0, zb), numbers=())
    items += d
    gz17 = zb + TOP_OF(PULL_TOP) - 12.0
    p = fig("try-17.svg", items, 7, "try", SW8, labels=[(R + 14, -80, zb - 4, "?")], frame=[(q[0], 0, ZC) for q in F8],
            overlay=lambda tx, sc: hand2d(*tx((R, 0, gz17)), tw=X.TUBE_OD * sc) + deep_break(tx, X0, X1, ZC),
            entry={"step": "17", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
                   "shows_answer": False, "no_arrow_reason": "a hand holds it still above the water",
                   "hides": "the result of the cap-out test: the tube is held above the water with a question mark"})
    big_q(p)
    # ---- page 8: the hunt (fx-FL-2-2, judges C r2 #25, N, M, decision 5): no hunt picture names a mark or puts the
    # cap edge on 160. The drawn cap sits at HUNT_ML (170, an arbitrary mark 5 small marks below the top mark); every
    # callout at the cap edge is a "?" (the child's own mark), and labels stand in clear space beside the tube (R #54).
    EZ_H = X.edge_z(PULL_HUNT)
    Q = "?"
    # 18: choose a mark: the state step 17 leaves (cap on at the top mark, taped); an arrow and "?" at a lower tick
    items, _ = device(pull=PULL_TOP, tape=True, numbers=())
    fig("try-18.svg", items, 8, "try", SW8, arrows=[((-R - 12, FRONT - 20, HTS[HUNT_ML]), (-R - 2, FRONT - 20, HTS[HUNT_ML]))],
        labels=[(-R - 11, -80, HTS[HUNT_ML] + 4, Q)], frame=F8,
        tips=[(f"tube.tick_{HUNT_ML}", (-R - 2, FRONT, HTS[HUNT_ML]), (-R, FRONT, HTS[HUNT_ML]))],
        entry={"step": "18", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "chosen_mark": "?", "shows_answer": False, "hides": "no water; the cap still at the top mark, as step 17 left it; no number named"})
    # 19: steps 12 to 14 again: out of the water, tape off (the cap still at the top mark)
    items, _ = device(pull=PULL_TOP, tape=True, tape_loose=True, numbers=())
    items.append(Item(Box(16.0, 0.6, 5.0, align=(Align.MIN, Align.CENTER, Align.CENTER)), T(np.eye(3), (R + 0.5, FRONT - 0.5, EZ_TOP + 2.5)), TAPE, bias=20))
    fig("try-19.svg", items, 8, "try", SW8, arrows=[((R + 17, FRONT - 20, EZ_TOP + 2.5), (R + 32, FRONT - 20, EZ_TOP + 2.5))],
        labels=[(-R - 4, 0, TOP_OF(PULL_TOP) + 8, "12 to 14")], frame=F8,
        tips=[("tube.tape_seam_band", (R + 17, FRONT, EZ_TOP + 2.5), (R + 16.5, FRONT, EZ_TOP + 2.5))],
        entry={"step": "19", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "shows_answer": False, "hides": "out of the water"})
    # 20: slide the cap edge down to your mark (from the top mark): a "?" at the cap edge (fx-FL-2-3, judge D r3 #7: the
    # dashed ghost of the cap where it was, at the top mark, and the arrow on the cap rim, down to the new edge)
    items, _ = device(pull=PULL_HUNT, numbers=())
    XA = -X.CAP_OD / 2 + 5.0
    fig("try-20.svg", items, 8, "try", SW8, arrows=[((XA, FRONT - 40, EZ_H + 18.0), (XA, FRONT - 40, EZ_H + 0.4))],
        labels=[callout(EZ_H, Q)], frame=F8, overlay=lambda tx, sc: ghost_cap(tx, EZ_TOP, EZ_H),
        tips=[(f"tube.tick_{HUNT_ML}", (XA, FRONT, EZ_H + 0.4), (XA, FRONT, EZ_H))],
        entry={"step": "20", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "chosen_mark": "?", "shows_answer": False, "hides": "no water; the mark is the child's choice (a '?')"})
    # 21: new tape at your mark
    items, _ = device(pull=PULL_HUNT, tape=True, numbers=())
    fig("try-21.svg", items, 8, "try", SW8, arrows=[((-R - 12, FRONT - 30, EZ_H + 1), (-R - 3, FRONT - 30, EZ_H + 1))],
        labels=[callout(EZ_H, Q, True)], frame=F8,
        tips=[("tube.tape_seam_band", (-R - 3, FRONT, EZ_H + 1), (-R, FRONT, EZ_H))],
        entry={"step": "21", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "chosen_mark": "?", "shows_answer": False, "hides": "no water"})
    # 22: steps 8 to 11 again: held above the SAME deep container with a "?" (labels beside the tube, not on it)
    zb = ZW + 4.0
    items = bowl_deep_top(X0, X1, ZC, ZW)
    d, _ = device(pull=PULL_HUNT, tape=True, base=(0, 0, zb), numbers=())
    items += d
    gz22 = zb + TOP_OF(PULL_HUNT) - 12.0
    p = fig("try-22.svg", items, 8, "try", SW8, labels=[(-R - 30, -80, zb + TOP_OF(PULL_HUNT) + 4, "8 to 11"), (R + 14, -80, zb - 4, Q)],
            frame=[(q[0], 0, ZC) for q in F8],
            overlay=lambda tx, sc: hand2d(*tx((R, 0, gz22)), tw=X.TUBE_OD * sc) + deep_break(tx, X0, X1, ZC),
            entry={"step": "22", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
                   "shows_answer": False, "no_arrow_reason": "the tests of steps 8 to 11, result hidden",
                   "hides": "the result at the child's mark: held above the water with a question mark"})
    big_q(p)
    # 23: the next mark: higher or lower? (arrows up and down from the cap edge, at the child's mark "?")
    items, _ = device(pull=PULL_HUNT, tape=False, numbers=())
    fig("try-23.svg", items, 8, "try", SW8,
        arrows=[((-R - 8, FRONT - 20, EZ_H), (-R - 8, FRONT - 20, EZ_H + 14)),
                ((-R - 8, FRONT - 20, EZ_H), (-R - 8, FRONT - 20, EZ_H - 14))],
        labels=[callout(EZ_H, Q)], frame=F8,
        tips=[("tube.cap_edge", (-R - 8, FRONT, EZ_H), (-R, FRONT, EZ_H))] * 2,
        entry={"step": "23", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"], "omitted_named_in_caption": HIDDEN,
               "chosen_mark": "?", "shows_answer": False, "hides": "no water; the next mark is the child's choice"})


def scale_inset():
    """fx-FL-2-1 (Q19, G31): the real scale at 2:1, every 2-ml tick where fl_2.mark_heights() cuts it (1.2 mm apart on
    the tube, 2.4 mm here), long ticks and numbers every 10 ml, and the cap's lower edge on the 142 tick (cap in).
    Plain SVG drawn from the CAD heights; 1 unit = 1 printed mm."""
    k, W, H = 2.0, 44.0, 40.0
    v0, v1 = 138, 154
    zc = (HTS[140] + HTS[150]) / 2
    y = lambda v: H / 2 - (HTS[v] - zc) * k           # page y of the tick of v ml
    x0 = 12.0
    o = [f'<rect x="0.3" y="0.3" width="{W - 0.6}" height="{H - 0.6}" rx="2" fill="#fbf6e8" stroke="{INK}" stroke-width="0.4"/>',
         f'<rect x="{x0 - 4}" y="1.5" width="22" height="{H - 3}" fill="#e7b33f" stroke="none"/>']
    for v in range(140, v1 + 1, 2):
        L = (X.TICK_LONG if v % 10 == 0 else X.TICK_SHORT) * k * 0.55
        o.append(f'<path d="M{x0},{y(v):.2f} h{L:.2f}" stroke="{INK}" stroke-width="{X.MARK_T * k * 0.75:.2f}"/>')
        if v % 10 == 0:
            o.append(f'<text x="{x0 + L + 1.2:.2f}" y="{y(v) + 1.4:.2f}" font-family="{FONT}" font-size="{LAB}" font-weight="700" '
                     f'fill="{INK}">{v}</text>')
    ye = y(ORC["reading_cap_in"])
    # the cap drawn see-through (outline and a light tint), so the marks it covers still show; its edge is solid
    o.append(f'<rect x="{x0 - 5}" y="1.0" width="24" height="{ye - 1.0:.2f}" fill="#e46f4f" fill-opacity="0.28" stroke="{INK}" '
             f'stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
    o.append(f'<path d="M{x0 - 5},{ye:.2f} h24" stroke="#c0392b" stroke-width="1.0"/>')
    o.append(f'<text x="{x0 + 21.5:.2f}" y="{ye + 1.4:.2f}" font-family="{FONT}" font-size="{LAB}" font-weight="800" fill="{INK}">142</text>')
    # mfx-FL-2: "cap" sits inside the cap's own outline, top left, above the 154 mark: room for about 1.9x its English
    # width to the box edge (it was right of the cap, 10 mm to the edge, and its translations clipped there)
    yc = min(5.6, y(v1) - 3.2)
    o.append(f'<text x="{x0 - 3.2:.2f}" y="{yc:.2f}" font-family="{FONT}" font-size="{LAB}" font-weight="600" fill="{INK}">cap</text>')
    o.append(f'<path d="M{x0 + 19.5:.2f},{ye:.2f} h1.6" stroke="{INK}" stroke-width="0.5"/>')
    yb = H - 2.0
    # fx-FL-2-2 (D r2 #9): a magnifier says "drawn bigger"; "×N" keeps its one meaning (how many parts)
    mx, my = 6.0, yb - 1.4
    o.append(f'<circle cx="{mx:.2f}" cy="{my:.2f}" r="2.1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
             f'<path d="M{mx + 1.5:.2f},{my + 1.5:.2f} l2.2,2.2" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
    o.append(f'<text x="{mx + 5.0:.1f}" y="{yb:.1f}" font-family="{FONT}" font-size="{LAB}" font-weight="600" '
             f'fill="{INK}">1 mark = 2 ml</text>')
    t = ("The scale on the tube, seen through a magnifier, drawn twice as big: a short mark every 2 ml, a long mark and a number every 10 ml (140, 150). "
         "The cap edge, cap pushed in, sits on the first short mark above 140: 142.")
    open(out("scale.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm" '
                                     f'role="img" aria-label="{t}"><title>{t}</title>{"".join(o)}</svg>')
    FIGS.append({"file": "scale.svg", "page": 6, "kind": "scale", "parts_in_state": ["tube", "cap_M"], "parts_drawn": ["tube", "cap_M"],
                 "arrows": [], "shows_answer": False, "min_text_pt": 11.3, "scale": "2:1 from fl_2.mark_heights()",
                 "hides": "the scale only (cap in, the baseline)"})


def big_q(path):
    """make the '?' label big (12 mm), in Plum"""
    t = open(path).read()
    t = re.sub(r'(<text [^>]*?)font-size="[\d.]+"([^>]*>)\?</text>',
               lambda m: m.group(1) + 'font-size="12" fill="#7a4fa3"' + m.group(2).replace('fill="#1f2328"', "") + "?</text>", t)
    open(path, "w").write(t)


# ---------------------------------------------------------------- Guess first! cards (page 5) and the science (page 11)
def guess_card(name, letter, zbase, tilt=False):
    """the same tube (cap at the top mark, taped) at the top / middle / bottom of the water: the three options"""
    items = bowl(-48.0, 48.0, GZF, GZW)
    d, _ = device(pull=PULL_TOP, tape=True, base=(0, 0, zbase), numbers=())
    items += d
    p = out(name)
    render_svg(items, "front", p, width_mm=30, margin=1.0)   # the letter is printed under the card (story.md), 11 pt
    FIGS.append({"file": name, "page": 5, "kind": "guess", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"],
                 "omitted_named_in_caption": HIDDEN, "arrows": [], "shows_answer": False, "min_text_pt": None,
                 "hides": "a guess option, not a result: the three cards differ only by the tube's height in the water"})


WHY_W = 60.0
WHY_WEIGHT, WHY_PUSH = "#b35900", "#0b4f8a"   # fx-FL-2-4: arrow key colours (orange down, blue up)


def why():
    """fx-FL-2-2 (judge D r2 #7; M r2 #12, why_68 note): the same pods in a short tube (cap in) and a long tube (cap at
    the top mark), both ALL under the water at the moment they are let go. On each tube a down arrow 'weight' of the
    same length (160 g) and an up arrow 'water pushes up' drawn to the same scale: 142 g on the short tube (shorter
    than its weight: it sinks) and 180 g on the long tube (longer than its weight, the longest arrow: it rises). The
    grams are written at the arrow ends; a key under the picture names the arrows."""
    XL = 128.0
    WZ = 140.0                                               # this picture's water: both tubes fully under, off the floor
    items = bowl(-58.0, 186.0, ZF, WZ)
    # fx-FL-2-4 (judge M r4 #6): the short tube rests on the floor (it sinks); the long tube is drawn lifted off the
    # floor in mid-water (it rises), with short motion lines under it, still all under the water
    zb, zb2 = 0.0, 20.0
    d1, _ = device(pull=0.0, tape=True, base=(0, 0, zb), numbers=())
    d2, _ = device(pull=PULL_TOP, tape=True, base=(XL, 0, zb2), numbers=())
    items += d1 + d2
    y = FRONT - 40
    Lw = 80.0                                                # 160 g
    up_s = Lw * ORC["v_in"] / ORC["mass_total"]              # 142 g of water pushed aside (all under)
    up_l = Lw * ORC["v_out"] / ORC["mass_total"]             # 180 g of water pushed aside (all under)
    t1, t2 = zb + TOP_OF(0.0), zb2 + TOP_OF(PULL_TOP)
    assert t2 < WZ - 3.0, "the long tube must stay all under the water"
    # each pair shares one base line beside its tube: the down arrow (weight) ends on it, the up arrow (water pushes
    # up) starts on it, so their lengths compare at a glance
    # fx-FL-2-3 (judge D r3 #4): both pairs on ONE base line, so the two weight arrows are the same length AND start
    # and end at the same heights (same weight); the up arrows start there too: shorter on the short tube, longer on
    # the long tube
    a_s0 = a_l0 = 18.0                                       # fx-FL-2-4: one base line for both pairs (D r3 #4 kept)
    arrows = [((-R - 10, y, a_s0 + Lw), (-R - 10, y, a_s0)), ((R + 10, y, a_s0), (R + 10, y, a_s0 + up_s)),
              ((XL - R - 10, y, a_l0 + Lw), (XL - R - 10, y, a_l0)), ((XL + R + 10, y, a_l0), (XL + R + 10, y, a_l0 + up_l))]
    p = out("why.svg")
    wl = [(-R - 4, -80, max(t1, a_s0 + Lw) + 8, "short tube"), (XL - R - 14, -80, max(t2, a_l0 + up_l) + 4, "long tube"),
          ]   # fx-FL-2-2: the key (arrows, grams) is printed beside the picture in story.md
    items += dots(arrows, wl, LAB, 0.29)
    tx, _s = projector(items, "front", WHY_W, 2)
    mot = ""
    for dx in (-12.0, 0.0, 12.0):                            # motion lines under the lifted long tube (it rises)
        a, b = tx((XL + dx, -80, 3.0)), tx((XL + dx, -80, zb2 - 3.0))
        mot += (f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{INK}" stroke-width="0.4" '
                f'stroke-linecap="round" stroke-dasharray="1.2 1.0"/>')
    render_svg(items, "front", p, arrows=arrows, labels=wl, width_mm=WHY_W, margin=2, extra_svg=mot)   # fx-FL-2-3: 60 mm, shown at 100 % (page-11 room)
    drop_specks(p); ink_arrows(p); relabel(p)
    # fx-FL-2-4 (judge D r4 #3): a colour and shape key: every down arrow (weight) orange, every up arrow (push up)
    # blue; story.md prints the same arrow, in the same colour, on the bold words "same weight" and "bigger push up"
    t = open(p).read()
    for rot, col in (("rotate(90.0)", WHY_WEIGHT), ("rotate(-90.0)", WHY_PUSH)):
        t = re.sub(r'(<g transform="translate\([-\d.]+,[-\d.]+\) ' + re.escape(rot) + r'" class="ink-arrow">.*?</g>)',
                   lambda m: m.group(1).replace(INK, col), t, flags=re.S)
    open(p, "w").write(t)
    FIGS.append({"file": "why.svg", "page": 11, "kind": "science", "parts_in_state": ALL, "parts_drawn": ["tube", "cap_M"],
                 "omitted_named_in_caption": HIDDEN, "arrows": [], "shows_answer": True, "min_text_pt": 11.3,
                 "arrow_scale": {"weight_g": ORC["mass_total"], "push_short_g": ORC["v_in"], "push_long_g": ORC["v_out"],
                                 "state": "both tubes all under water; the short tube rests on the floor (sinks), the long tube is drawn lifted in mid-water with motion lines (rises)",
                                 "key": "down arrows orange = weight, up arrows blue = push up; the same arrows and colours on the bold words in story.md"},
                 "hides": "after the reveal (page 11)"})


# ---------------------------------------------------------------- device renders for the comic and the cover
def comic_renders():
    for name, pull, tape in (("cad-dev-in.svg", 0.0, True), ("cad-dev-top.svg", PULL_TOP, True), ("cad-dev-mid.svg", PULL_MID, True)):
        d, labels = device(pull=pull, tape=tape, numbers=())
        p = out(name)
        render_svg(d, "front", p, width_mm=40, margin=0.5)
    # back view (scale away from the reader) for the cover: Teo's towel hides where the cap sits
    ROTB = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
    render_svg([Item(TUBE, T(ROTB, (0, 0, 0)), TUBE_C), Item(CAP, T(ROTB, (0, 0, EZ_MID)), CAP_C, bias=200.0)], "front",
               out("cad-dev-back.svg"), width_mm=40, margin=0.5)
    # the loose printed parts for panel 7 (tube, cap beside it, two pods)
    items = [Item(TUBE, T(ROT, (0, 0, 0)), TUBE_C)] + ticks((0, 0, 0))
    items.append(Item(CAP, T(ROT, (58, 0, 0)), CAP_C))
    items.append(Item(POD[1], T(np.eye(3), (106, 0, 0)), POD_C))
    items.append(Item(POD[2], T(np.eye(3), (106, 0, 32)), POD_C))
    render_svg(items, "front", out("cad-parts.svg"), width_mm=60, margin=0.5)


def manifest():
    json.dump(FIGS, open(out("figures.json"), "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    bom()
    step_pod(1); step_pod(2); step3(); step4(); step5(); step6(); step7()
    try_figs()
    scale_inset()
    guess_card("guess-a.svg", "A", GZW - TOP_OF(PULL_TOP) + 9.8)
    guess_card("guess-b.svg", "B", (GZF + GZW) / 2 - TOP_OF(PULL_TOP) / 2)
    guess_card("guess-c.svg", "C", GZF)
    why()
    comic_renders()
    manifest()
    import alt_text
    alt_text.apply(HERE)
    print("figures written:", len(FIGS))
