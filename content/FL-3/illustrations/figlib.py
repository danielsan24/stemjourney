#!/usr/bin/env python3
"""FL-3 figure library: the divers are the CAD solids of experiments/FL-3/cad/fl_3.py, rendered once by tools/figure.py
(front view, dots turned to the reader) and placed in 2-D scenes by the CAD's own posing numbers (fl_3.waterline_rings,
fl_3.bubble_low, oracle.json). Household things (bottle, jug, syringe, hands) are modelled simply here, in world mm.

Every scene is drawn in world mm and mapped to printed mm by View(s, ox, oy): x_page = ox + s * x, y_page = oy - s * z.
A diver is placed by the point of its axis at z = 0 (the bottom face) and a tilt (degrees, + = top to the right).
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
sys.path.insert(0, os.path.join(ROOT, "experiments", "FL-3", "cad"))
import fl_3 as X  # noqa: E402

CAD = os.path.join(ROOT, "experiments", "FL-3", "cad")
ORC = json.load(open(os.path.join(CAD, "oracle.json")))
FEAT = {(f["part"], f["feature"]): f["xyz"] for f in json.load(open(os.path.join(CAD, "features.json")))}
F = lambda n: os.path.join(HERE, n)

FONT = "Avenir Next, Helvetica, Arial, sans-serif"
INK = "#1f2328"
WATER = "#cfe4f5"
WATER_EDGE = "#6fa6d6"
WATERLINE = "#4a86bf"   # fx-FL-3-8 (Q r8 #1, R r8 #33): the water surface line, darker than WATER_EDGE for a grey copy


def waterline_w(s, k):
    """width (printed mm) of the water surface line at s printed mm per world mm. fx-FL-3-8 (Q r8 #1): at most 0.4 of a
    ring pitch, so the surface (drawn behind the divers, in the middle of the land between ring n and ring n + 1:
    fl_3.waterline_rings) leaves ring n clear above it and ring n + 1 below it; never under 0.2 mm"""
    return max(0.2, min(max(0.35, s * k), 0.4 * X.RING_PITCH * s))
BOTTLE_C = "#eef7fc"
SKIN = "#d9a47a"
PLUM = "#7a4fa3"
CORAL = "#d4553a"
SKY = "#2f6fb0"
GREY = "#c9ced4"
LAB = 3.95            # printed label size (mm): 11.2 pt

DL = X.DIVER_L        # 74
DR = X.BODY_D / 2     # 9
MARGIN = 1.0          # margin of the diver renders (render mm = world mm)
RINGS_Z = X.RING_Z    # ring centres, ring 1 next to the tip
DOT_ANG = {n: X.dot_angles(n) for n in (1, 2, 3)}

# ---------------------------------------------------------------- the CAD divers, rendered once
_CACHE = {}


def _exterior(n):
    """diver n as the CAD builds it, without the inner air space (it is hidden by the body: true occlusion)"""
    from build123d import Axis, chamfer
    s = X.outer()
    s = chamfer(s.edges().group_by(Axis.Z)[0], X.BED_CHAMFER)
    s = chamfer([e for e in s.edges().group_by(Axis.Z)[-1]], X.TIP_CHAMFER)
    for z in X.RING_Z:
        s = s - X.ring_cut(z)
    for a in X.dot_angles(n):
        s = s - X.dot_cut(a)
    return s


ROTZ = np.array([[0.0, 1.0, 0.0], [-1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])   # CAD +X (the dots) turned to face the reader


def render_divers(force=False):
    """writes cad-diver-1/2/3.svg (outside) and cad-diver-section.svg (diver 1 cut through its axis, back half)"""
    from figure import Item, render_svg
    from build123d import Box, Align, Pos
    for n in (1, 2, 3):
        p = F(f"cad-diver-{n}.svg")
        if force or not os.path.exists(p):
            render_svg([Item(_exterior(n), lambda V: V @ ROTZ.T, "sun")], "front", p, width_mm=X.BODY_D + 2 * MARGIN, margin=MARGIN)
    p = F("cad-diver-section.svg")
    if force or not os.path.exists(p):
        back = Pos(0, 0, -5) * Box(60, 30, 100, align=(Align.CENTER, Align.MIN, Align.MIN))     # keep y >= 0 (away from the reader)
        sec = X.diver(1) & back
        render_svg([Item(sec, None, "sun")], "front", p, width_mm=X.BODY_D + 2 * MARGIN, margin=MARGIN)


def _inner(name):
    if name not in _CACHE:
        t = open(F(name)).read()
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        body = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", re.sub(r"<title>.*?</title>", "", t, flags=re.S))
        _CACHE[name] = (body, float(m.group(1)), float(m.group(2)))
    return _CACHE[name]


def marks(n, k=1.0, rings=True, dots=True):
    """the grown-up's marker over the rings and dots (page 2, Evening before), in render mm, where the CAD cuts them"""
    o = []
    x0 = MARGIN + DR
    ytop = MARGIN
    if rings:
        rs = X.STEM_D / 2 - 0.2
        for z in RINGS_Z:
            y = ytop + (DL - z)
            o.append(f'<path d="M{x0 - rs:.2f},{y:.2f} H{x0 + rs:.2f}" stroke="{INK}" stroke-width="{0.95 * k:.2f}"/>')
    if dots:
        for a in DOT_ANG[n]:
            x = x0 + DR * math.sin(math.radians(a))
            y = ytop + (DL - X.DOT_Z)
            rx = X.DOT_D / 2 * math.cos(math.radians(a)) * 0.9
            o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{X.DOT_D / 2 * 0.9:.2f}" fill="{INK}"/>')
    return "".join(o)


def diver(n, x, y, s, tilt=0.0, section=None, mark=True):
    """diver n with its bottom-centre at page point (x, y), s printed mm per world mm, tilt in degrees (+ = top to the
    right). section: None (outside, marked) or the z (world) of the lower surface of the air bubble (cut-away view,
    water below it, air above it, from fl_3.bubble_low)."""
    if section is None:
        body, w, h = _inner(f"cad-diver-{n}.svg")
        extra = marks(n) if mark else ""
    else:
        body, w, h = _inner("cad-diver-section.svg")
        extra = section_fill(section, ow=0.65 / s)
    # render frame: bottom centre of the diver at (MARGIN + DR, MARGIN + DL)
    return (f'<g transform="translate({x:.3f},{y:.3f}) rotate({tilt:.2f}) scale({s:.4f}) '
            f'translate({-(MARGIN + DR):.3f},{-(MARGIN + DL):.3f})">{body}{extra}</g>')


def _above(poly, z):
    """the part of polygon poly (x, z) with z >= z (Sutherland-Hodgman against one horizontal line)"""
    out = []
    for i, (x1, z1) in enumerate(poly):
        x0, z0 = poly[i - 1]
        in0, in1 = z0 >= z, z1 >= z
        if in0 != in1:
            t = (z - z0) / (z1 - z0)
            out.append((x0 + t * (x1 - x0), z))
        if in1:
            out.append((x1, z1))
    return out


def section_fill(z_bub, ow=1.5):
    """water in the hole and the air space below z_bub, air above it (render mm). fx-FL-3-1 (judge R r1): the air
    bubble is a closed shape with a dark outline (ow render mm, >= 0.5 printed mm) filled with a dot pattern, so its
    size reads in a greyscale copy"""
    x0, yt = MARGIN + DR, MARGIN
    Y = lambda z: yt + (DL - z)
    h, r = X.HOLE_D / 2, X.CAV_D / 2
    zt = X.ROOF_Z0 + (r - X.ROOF_TOP_R) / math.tan(math.radians(X.ROOF_HALF_DEG))
    cav = [(-h, 0), (h, 0), (h, X.BOTTOM_H), (r, X.BOTTOM_H), (r, X.ROOF_Z0), (X.ROOF_TOP_R, zt), (-X.ROOF_TOP_R, zt),
           (-r, X.ROOF_Z0), (-r, X.BOTTOM_H), (-h, X.BOTTOM_H)]
    d = "M" + " L".join(f"{x0 + a:.2f},{Y(b):.2f}" for a, b in cav) + " Z"
    o = [f'<clipPath id="cavclip{int(z_bub * 100)}"><path d="{d}"/></clipPath>',
         f'<path d="{d}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>',
         f'<g clip-path="url(#cavclip{int(z_bub * 100)})"><rect x="{x0 - 8:.2f}" y="{Y(z_bub):.2f}" width="16" height="{z_bub + 2:.2f}" '
         f'fill="{WATER}"/><path d="M{x0 - r:.2f},{Y(z_bub):.2f} H{x0 + r:.2f}" stroke="{WATER_EDGE}" stroke-width="0.6"/></g>']
    air = _above(cav, z_bub)
    if len(air) >= 3:
        da = "M" + " L".join(f"{x0 + a:.2f},{Y(b):.2f}" for a, b in air) + " Z"
        aid = f"airclip{int(z_bub * 100)}"
        dots = "".join(f'<circle cx="{x0 + dx:.2f}" cy="{Y(z_bub) - dz:.2f}" r="{0.45 * ow:.2f}" fill="{INK}"/>'
                       for dz in [1.6 + 2.6 * j for j in range(12)] for dx in [-5.2 + 2.6 * i + (1.3 if (int((dz - 1.6) / 2.6) % 2) else 0) for i in range(5)])
        o.append(f'<clipPath id="{aid}"><path d="{da}"/></clipPath><g clip-path="url(#{aid})">{dots}</g>'
                 f'<path d="{da}" fill="none" stroke="{INK}" stroke-width="{ow:.2f}" stroke-linejoin="round"/>')
    return "".join(o)


def bubble_z(rings=None, air_ml=None):
    """lower surface of the air bubble (world z) for a diver set to `rings` (oracle air_ml_at_rings) or holding air_ml"""
    va = air_ml if air_ml is not None else ORC["air_ml_at_rings"][str(rings)]
    return X.bubble_low(va * 1000.0)


def float_z(rings):
    """waterline on the diver (world z) for n rings showing: fl_3.waterline_rings"""
    return X.waterline_rings(rings)


BIG_BUBBLE_Z = X.SHOULDER_Z0 - ORC["big_bubble_body_out_mm"]    # waterline of the 5-ml diver: about 4 mm of body out


# ---------------------------------------------------------------- household things (world mm, modelled simply)
B_R, B_H, B_NECK_R, B_NECK_H, B_SHOULDER = 44.0, 320.0, 12.5, 22.0, 58.0   # a 1.5 L fizzy-drink bottle
B_WATER = B_H - B_NECK_H - B_SHOULDER + 4.0                                 # fx-FL-3-5 (K r5 #5): water just where the bottle starts to narrow
B_NECK_Z0 = B_H - B_NECK_H                                                  # where the neck starts


def bottle_path(sx, sy, s, squeeze=0.0):
    """outline of the bottle (no cap) with its foot at page (sx, sy); squeeze pulls the sides in at the middle"""
    R, N = B_R, B_NECK_R
    zs = B_NECK_Z0 - B_SHOULDER
    q = squeeze * R
    P = lambda x, z: f"{sx + s * x:.2f},{sy - s * z:.2f}"
    return (f"M{P(-R + 6, 0)} Q{P(-R, 0)} {P(-R, 8)} L{P(-R, 60)} Q{P(-R + q, zs * 0.55)} {P(-R, zs)} "
            f"Q{P(-R, zs + B_SHOULDER * 0.7)} {P(-N, B_NECK_Z0)} L{P(-N, B_H)} L{P(N, B_H)} L{P(N, B_NECK_Z0)} "
            f"Q{P(R, zs + B_SHOULDER * 0.7)} {P(R, zs)} Q{P(R - q, zs * 0.55)} {P(R, 60)} L{P(R, 8)} Q{P(R, 0)} {P(R - 6, 0)} Z")


def bottle(sx, sy, s, water=True, cap=True, squeeze=0.0, cap_lift=0.0, front=""):
    """the capped plastic bottle filled to just where it starts to narrow (fill rule; model.py head_ml, depth_cm); `front` is drawn between
    the water and the bottle's outline (the divers inside)"""
    d = bottle_path(sx, sy, s, squeeze)
    cid = f"bc{abs(hash((round(sx, 2), round(sy, 2), round(s, 4), squeeze))) % 10 ** 8}"
    o = [f'<clipPath id="{cid}"><path d="{d}"/></clipPath>',
         f'<path d="{d}" fill="{BOTTLE_C}"/>']
    if water:
        wz = water_z()
        o.append(f'<g clip-path="url(#{cid})"><rect x="{sx - s * 60:.2f}" y="{sy - s * wz:.2f}" width="{s * 120:.2f}" '
                 f'height="{s * wz + 1:.2f}" fill="{WATER}"/><path d="M{sx - s * 60:.2f},{sy - s * wz:.2f} h{s * 120:.2f}" '
                 f'stroke="{WATERLINE}" stroke-width="{waterline_w(s, 3):.2f}"/></g>')
    o.append(front)
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{max(0.4, s * 4.5):.2f}" stroke-linejoin="round"/>')
    # ridges of the foot, the neck ring
    o.append(f'<path d="M{sx - s * B_NECK_R * 1.25:.2f},{sy - s * (B_NECK_Z0 + 6):.2f} h{s * B_NECK_R * 2.5:.2f}" stroke="{INK}" '
             f'stroke-width="{max(0.4, s * 4):.2f}" stroke-linecap="round"/>')
    if cap:
        cz = B_H + cap_lift
        o.append(f'<rect x="{sx - s * (B_NECK_R + 2):.2f}" y="{sy - s * (cz + 16):.2f}" width="{s * (2 * B_NECK_R + 4):.2f}" '
                 f'height="{s * 16:.2f}" rx="{s * 2:.2f}" fill="{SKY}" stroke="{INK}" stroke-width="{max(0.4, s * 4):.2f}"/>')
        for k in range(1, 5):
            xx = sx - s * (B_NECK_R + 2) + s * (2 * B_NECK_R + 4) * k / 5
            o.append(f'<path d="M{xx:.2f},{sy - s * (cz + 14):.2f} v{s * 12:.2f}" stroke="#1d4f82" stroke-width="{max(0.25, s * 2):.2f}"/>')
    return "".join(o)


def water_z():
    """water level in the bottle (world z): just where the bottle starts to narrow (fx-FL-3-5, K r5 #5: the fill rule;
    the three 18 mm bodies float in the full 88 mm width, apart)"""
    return B_WATER


J_W, J_H, J_WATER = 120.0, 150.0, 100.0     # measuring jug: inside width, height, water about 10 cm deep (spec)


def jug(sx, sy, s, water=True, front="", wl=J_WATER, crop=None):
    """a plastic measuring jug seen from the side (front wall see-through); (sx, sy) = middle of its floor; front = things
    in the water; crop: draw only from z = crop[0] to crop[1] (break lines)"""
    W, H = J_W / 2, J_H
    P = lambda x, z: f"{sx + s * x:.2f},{sy - s * z:.2f}"
    d = f"M{P(-W - 4, H)} L{P(-W, 0)} L{P(W, 0)} L{P(W + 4, H)} L{P(W + 9, H + 3)} L{P(W + 1, H)}"
    inside = f"M{P(-W - 3, H)} L{P(-W + 0.5, 1)} L{P(W - 0.5, 1)} L{P(W + 3, H)} Z"
    o = [f'<path d="{inside}" fill="#f6fafc"/>']
    if water:
        o.append(f'<path d="M{P(-W - 3 * wl / H + 0.4, wl)} L{P(-W + 0.5, 1)} L{P(W - 0.5, 1)} L{P(W + 3 * wl / H - 0.4, wl)} Z" '
                 f'fill="{WATER}"/>')
    if water:   # fx-FL-3-8 (Q r8 #1): the waterline is drawn behind the divers, so it never covers a counted ring
        o.append(f'<path d="M{P(-W - 3 * wl / H + 0.4, wl)} L{P(W + 3 * wl / H - 0.4, wl)}" stroke="{WATERLINE}" '
                 f'stroke-width="{waterline_w(s, 2.5):.2f}"/>')
    o.append(front)
    sw = max(0.45, s * 3.5)
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
    # handle on the left, scale marks on the right wall
    o.append(f'<path d="M{P(-W - 3.4, H - 20)} q{-s * 26:.2f},{s * 6:.2f} {-s * 22:.2f},{s * 60:.2f} L{P(-W - 1.6, H - 90)}" '
             f'fill="none" stroke="{INK}" stroke-width="{sw * 1.6:.2f}" stroke-linecap="round"/>')
    for z in (40, 80, 120):
        o.append(f'<path d="M{P(W - 12, z)} h{s * 10:.2f}" stroke="{INK}" stroke-width="{sw * 0.6:.2f}"/>')
    return "".join(o)


def syringe(x, y, s, ml=0.0, ml_max=10.0, ang=0.0, label=None, plunger_arrow=0, tip_first=True):
    """a needle-free 10 ml syringe; (x, y) = page point of the TIP; ang = direction the tip points (deg, 0 = up,
    90 = right); ml = how far the plunger is out; plunger_arrow: +1 pull out, -1 push in (arrow on the thumb rest)"""
    L = SYR_L                     # barrel length for 10 ml
    r = 8.0
    ml_mm = L / ml_max            # mm of barrel per ml
    pull = ml * ml_mm             # the rod sticks out by the air drawn in
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.4f})">']
    # tip at (0, 0), barrel downward (+y)
    o.append(f'<path d="M-2,0 h4 v10 h-4 Z" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    o.append(f'<path d="M-{r},10 h{2 * r} v{L} h-{2 * r} Z" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>')
    o.append(f'<path d="M-{r + 7},{L + 10} h{2 * r + 14}" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>')
    for k in range(1, int(ml_max) + 1):
        yy = 10 + k * ml_mm
        o.append(f'<path d="M{r - (6 if k % 5 == 0 else 3.6)},{yy:.1f} h{6 if k % 5 == 0 else 3.6}" stroke="{INK}" stroke-width="1.0"/>')
    # air in the barrel (between the tip and the plunger seal), plunger seal and rod
    ys = 10 + ml * ml_mm
    if ml > 0:
        o.append(f'<rect x="-{r - 1}" y="11" width="{2 * r - 2}" height="{ys - 11:.1f}" fill="#f3f7fb"/>')
    o.append(f'<rect x="-{r - 0.8}" y="{ys:.1f}" width="{2 * r - 1.6}" height="5" fill="#59636e" stroke="{INK}" stroke-width="1.0"/>')
    o.append(f'<rect x="-2.4" y="{ys + 5:.1f}" width="4.8" height="{L + 12:.1f}" fill="#e6e8eb" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<rect x="-{r + 2}" y="{ys + L + 16:.1f}" width="{2 * r + 4}" height="4.5" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="1.4"/>')
    if plunger_arrow:
        a, b = ys + L + 2, ys + L + 24
        y0, y1 = (a, b) if plunger_arrow > 0 else (b, a)
        o.append(arrow_raw(-r - 9.0, y0, -r - 9.0, y1, 0.55 / s, 1.8 / s))
    o.append("</g>")
    return "".join(o)


SYR_L = 58.0


def syringe_len():
    return SYR_L + 31.5


def arrow_raw(x0, y0, x1, y1, w, head):
    """a straight ink arrow (any units); head length `head`"""
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    bx, by = x1 - ux * head, y1 - uy * head
    hw = head * 0.6
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx + ux * head * 0.2:.2f},{by + uy * head * 0.2:.2f}" stroke="{INK}" stroke-width="{w:.2f}" '
            f'stroke-linecap="round"/><path d="M{x1:.2f},{y1:.2f} L{bx - uy * hw:.2f},{by + ux * hw:.2f} L{bx + uy * hw:.2f},{by - ux * hw:.2f} Z" '
            f'fill="{INK}" stroke="{INK}" stroke-width="{w * 0.4:.2f}" stroke-linejoin="round"/>')


def arrow(x0, y0, x1, y1, w=0.8, head=2.8):
    return arrow_raw(x0, y0, x1, y1, w, head)


def curved_arrow(cx, cy, r, a0, a1, w=0.7, head=2.4):
    """an arc arrow round (cx, cy) from angle a0 to a1 (deg, 0 = right, clockwise positive on the page)"""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    x0, y0 = p(a0)
    am = a1 - math.copysign(head / r * 57.3 * 0.7, a1 - a0)
    xm, ym = p(am)
    xe, ye = p(a1)
    large = 1 if abs(am - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    return (f'<path d="M{x0:.2f},{y0:.2f} A{r:.2f},{r:.2f} 0 {large} {sweep} {xm:.2f},{ym:.2f}" fill="none" stroke="{INK}" '
            f'stroke-width="{w:.2f}" stroke-linecap="round"/>' + arrow_raw(xm, ym, xe, ye, w, head).split("/>", 1)[1])


def qmark(x, y, size=9.0, col=PLUM):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{size:.2f}" font-weight="900" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.12:.2f}" paint-order="stroke">?</text>')


def label(x, y, t, size=LAB, anchor="start", col=INK, weight=800):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.2:.2f}" paint-order="stroke">{t}</text>')


def bubbles(pts, s=1.0):
    return "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{WATER_EDGE}" stroke-width="{0.3 * s + 0.15:.2f}"/>'
                   for x, y, r in pts)


def hand(x, y, k=1.0, side=1, grip=True, ang=0.0):
    """the hand helper, cut at the wrist (never a loose fist): fingers wrapped round a thing whose edge is at (x, y);
    side = +1 the wrist goes off to the right, -1 to the left; grip False = the hand opened, moved off; ang rotates it"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({side * k:.3f},{k:.3f})">']
    sk = SKIN
    if grip:
        o.append(f'<path d="M3.0,-2.8 h7.5 l0.8,5.8 h-8.3 Z" fill="{sk}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>')
        o.append(f'<rect x="-1.2" y="-4.0" width="5.8" height="7.8" rx="2.3" fill="{sk}" stroke="{INK}" stroke-width="0.32"/>')
        for j in range(4):
            fy = -3.5 + j * 1.8
            ln = 6.4 - (0.7 if j in (0, 3) else 0.0)
            o.append(f'<rect x="{2.2 - ln:.2f}" y="{fy:.2f}" width="{ln:.2f}" height="1.65" rx="0.82" fill="{sk}" stroke="{INK}" stroke-width="0.28"/>')
        o.append(f'<path d="M0.6,-4.0 q-2.6,-0.3 -3.6,-1.9 q-0.3,-0.9 0.6,-1.0 q1.5,0.4 3.6,1.2 Z" fill="{sk}" stroke="{INK}" '
                 f'stroke-width="0.28" stroke-linejoin="round"/>')
    else:
        hx = 3.4
        o.append(f'<path d="M{hx + 2.0:.2f},2.6 l6.4,2.8 l-1.8,3.6 l-6.2,-3.0 Z" fill="{sk}" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
        o.append(f'<rect x="{hx:.2f}" y="-1.6" width="5.6" height="5.8" rx="2.0" fill="{sk}" stroke="{INK}" stroke-width="0.3"/>')
        for j, a in enumerate((-14, -5, 4, 13)):
            cx, cy = hx + 0.8 + j * 1.35, -1.2
            o.append(f'<rect x="{cx - 0.7:.2f}" y="{cy - 4.4:.2f}" width="1.45" height="4.8" rx="0.72" fill="{sk}" stroke="{INK}" '
                     f'stroke-width="0.26" transform="rotate({a} {cx:.2f} {cy:.2f})"/>')
        o.append(f'<rect x="{hx - 2.6:.2f}" y="0.2" width="3.4" height="1.5" rx="0.75" fill="{sk}" stroke="{INK}" stroke-width="0.26" '
                 f'transform="rotate(-35 {hx:.2f} 1.0)"/>')
    o.append("</g>")
    return "".join(o)


def squeeze_marks(x, y, side, k=1.0):
    """two short inward arrows beside a squeezing hand"""
    return (arrow(x + side * 4.0 * k, y - 1.6 * k, x + side * 1.0 * k, y - 1.6 * k, 0.5 * k, 1.4 * k)
            + arrow(x + side * 4.0 * k, y + 1.6 * k, x + side * 1.0 * k, y + 1.6 * k, 0.5 * k, 1.4 * k))


def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def zoom(cx, cy, r, inner, tx, ty, ink=INK):
    """a round close-up at (cx, cy) radius r with a dashed line to the target (tx, ty); inner = content drawn in the
    circle (already placed in page mm) and clipped by it"""
    cid = f"zc{int(cx * 10)}{int(cy * 10)}{int(r * 10)}"
    ang = math.atan2(ty - cy, tx - cx)
    ex, ey = cx + r * math.cos(ang), cy + r * math.sin(ang)
    return (f'<path d="M{ex:.2f},{ey:.2f} L{tx:.2f},{ty:.2f}" stroke="{ink}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>'
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="1.4" fill="none" stroke="{ink}" stroke-width="0.4"/>'
            f'<clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{ink}" stroke-width="0.6"/>')
