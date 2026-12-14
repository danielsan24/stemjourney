#!/usr/bin/env python3
"""FL-1 figure library (stage 3, s3-FL-1): the connector from the CAD (experiments/FL-1/cad/fl_1.py), the bought
bottles from the PCO 1881 neck figures in fl_1.py, hands, arrows and labels. Every figure is composed at PRINT size
(1 unit = 1 mm on the A4 page), so text sizes are print sizes (TXT = 4.0 mm = 11.3 pt).

The connector:
- outside views ('front', 'iso') are tools/figure.py renders of the connector's OUTSIDE solid: the CAD grip outline,
  chamfer and fillet exactly as fl_1.connector() builds them, and the debossed size letter (fl_1.stroke_text at
  MARK_H) drawn dark on its floor. The bores, thread ridges and middle wall are inside, hidden from these views
  (true occlusion); figure.py merges facets by normal per part, so a hollow solid would show its inside through
  the wall, which is why the outside solid is rendered.
- the mouth seen in iso and the section of the middle wall are drawn from the same fl_1 parameters (r_root, HALF_L,
  cone_h, HOLE_D, HOLE_L).
Bottles are bought objects (PCO 1881 neck: NECK_E, NECK_T, NECK_PITCH, NECK_FREE_L from fl_1.py; the body is a
common 1.5 L bottle, about 90 mm across and 300 mm tall). In the joined pair each bottle's lip sits at the stop
fl_1.stop() computes (features.json bottle_lip_bottom / bottle_lip_top)."""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "FL-1", "cad"))
import fl_1 as X  # noqa: E402

INK, SUN, CORAL, SKY, LEAF, PLUM, MIST = "#1f2328", "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3", "#59636e"
WATER, GLASS, SKIN, TAPE = "#9ccbec", "#eef6fc", "#e9b48f", "#454b54"   # TAPE: glossy black PVC electrical tape (fx-FL-1-2, B r2 #62; was a paper-beige)
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
TXT = 4.0                      # 11.3 pt
TMP = os.path.join(ROOT, "scratch", "FL-1", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
F = lambda n: os.path.join(HERE, n)

FEAT = {f["feature"]: f["xyz"] for f in json.load(open(os.path.join(ROOT, "experiments", "FL-1", "cad", "features.json")))
        if f["part"] == "connector_M"}
H_M = X.height("M")
LIP_BOT, LIP_TOP = FEAT["bottle_lip_bottom"][2], FEAT["bottle_lip_top"][2]
R_OUT = X.GRIP_R0 + X.GRIP_A


# ------------------------------------------------------------------ CAD renders of the connector
def _outer(v="M"):
    from build123d import Axis, Cone, Cylinder, Polygon, Pos, extrude, fillet
    H = X.height(v)
    rmax = X.GRIP_R0 + X.GRIP_A
    body = extrude(Polygon(*X.grip_outline(), align=None), amount=H)
    ch_h = X.BOT_CHAMFER / X.T(math.radians(X.FLANK_LOW_DEG))
    env = Cone(rmax - X.BOT_CHAMFER, rmax, ch_h, align=None) + Pos(0, 0, ch_h) * Cylinder(rmax, H - ch_h, align=None)
    env = fillet(env.edges().sort_by(Axis.Z)[-1], X.TOP_FILLET)
    return body & env


def _letter(v="M"):
    from build123d import Plane, extrude
    H = X.height(v)
    pl = Plane(origin=(0, -(X.GRIP_R0 - X.GRIP_A - X.MARK_D) - 0.05, H / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return extrude(pl * X.stroke_text(v, height=X.MARK_H), amount=0.3)


_REN = {}


def conn_render(view="front", v="M"):
    """(inner svg markup, origin xy, 2x3 matrix M: local = o + M @ world) of the connector's outside."""
    key = (view, v)
    if key in _REN:
        return _REN[key]
    from figure import Item, render_svg
    p = os.path.join(TMP, f"conn-{view}-{v}.svg")
    probes = {"o": (0, 0, 0), "x": (10, 0, 0), "y": (0, 10, 0), "z": (0, 0, 10)}
    render_svg([Item(_outer(v), None, "sun"), Item(_letter(v), None, "#3a2a00", bias=100)], view, p, width_mm=60, margin=1,
               labels=[(*xyz, "@@" + k) for k, xyz in probes.items()])
    t = open(p).read()
    pos = {}
    for m in list(re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>@@(\w+)</text>', t)):
        pos[m.group(3)] = (float(m.group(1)), float(m.group(2)))
        t = t.replace(m.group(0), "")
    o = pos["o"]
    M = [[(pos[a][0] - o[0]) / 10 for a in "xyz"], [(pos[a][1] - o[1]) / 10 for a in "xyz"]]
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    vb = [float(q) for q in re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    _REN[key] = (inner, o, M, vb)
    return _REN[key]


def connector(px, py, k, view="front", rot=0.0, v="M", mouth=True):
    """the connector placed so that its world origin (bottom mouth centre) lands at print point (px, py), k print mm per
    world mm. rot: rotation on the page (180 = flipped over). In iso a mouth (bore r_root, the hole HOLE_D below it) is
    drawn on the top face from the CAD parameters."""
    inner, o, M, vb = conn_render(view, v)
    s = math.sqrt(sum(q * q for q in M[0]))          # local units per world mm (camera rows are unit vectors)
    f = k / s
    g = (f'<g transform="translate({px:.2f},{py:.2f}) rotate({rot}) scale({f:.4f}) translate({-o[0]:.3f},{-o[1]:.3f})">'
         + inner)
    if view == "iso" and mouth:
        def pr(X_, Y_, Z_):
            return (o[0] + M[0][0] * X_ + M[0][1] * Y_ + M[0][2] * Z_, o[1] + M[1][0] * X_ + M[1][1] * Y_ + M[1][2] * Z_)
        H = X.height(v)
        ring = lambda r, z: " L".join("%.3f,%.3f" % pr(r * math.cos(a / 48 * 2 * math.pi), r * math.sin(a / 48 * 2 * math.pi), z)
                                      for a in range(48))
        # the mouth (bore with its lead-in) on the top face; the hole lies deeper, hidden by the front wall in this view
        g += (f'<path d="M{ring(X.r_root(v) + X.LEAD_IN, H)} Z" fill="#8a6400" stroke="{INK}" stroke-width="0.25"/>'
              f'<path d="M{ring(X.r_root(v) - X.RIDGE_H, H)} Z" fill="#6b4e00" stroke="none"/>')
    return g + "</g>"


def conn_size(k, view="front"):
    """print width and height of the connector at k mm per world mm"""
    inner, o, M, vb = conn_render(view)
    s = math.sqrt(sum(q * q for q in M[0]))
    return vb[2] * k / s, vb[3] * k / s, (o[0] - vb[0]) * k / s, (o[1] - vb[1]) * k / s


# ------------------------------------------------------------------ the bottle (bought object), side view
NECK_R = X.NECK_E / 2          # lip / thread root radius (12.1)
THREAD_R = X.NECK_T / 2        # thread outside (13.7)
_PROF = [(0.0, NECK_R), (X.NECK_FREE_L, NECK_R), (X.NECK_FREE_L, 14.3), (X.NECK_FREE_L + 2.0, 14.3),
         (X.NECK_FREE_L + 2.0, 12.8), (14.6, 12.8), (14.6, 16.6), (16.6, 16.6), (16.6, 12.8), (22.0, 12.8)]
for i in range(1, 13):        # shoulder: 22 -> 80 mm deep, radius 12.8 -> 45
    t = i / 12
    _PROF.append((22.0 + 58.0 * t, 12.8 + (45.0 - 12.8) * math.sin(t * math.pi / 2) ** 1.4))
_PROF += [(150.0, 45.0), (153.0, 43.6), (156.0, 45.0), (290.0, 45.0)]
for i in range(1, 7):
    a = i / 6 * math.pi / 2
    _PROF.append((290.0 + 10.0 * math.sin(a), 35.0 + 10.0 * math.cos(a)))
_PROF.append((300.0, 0.0))
BOTTLE_L = 300.0


def r_at(d):
    for (d0, r0), (d1, r1) in zip(_PROF, _PROF[1:]):
        if d0 <= d <= d1 and d1 > d0:
            return r0 + (r1 - r0) * (d - d0) / (d1 - d0)
    return 0.0


def _vol(d0, d1, n=400):
    return sum(math.pi * r_at(d0 + (d1 - d0) * (i + 0.5) / n) ** 2 * (d1 - d0) / n for i in range(n)) / 1000.0   # mL


def level(ml, low="base"):
    """depth (from the lip) of the water surface for ml millilitres collected at the low end"""
    lo, hi = 0.0, BOTTLE_L
    for _ in range(40):
        mid = (lo + hi) / 2
        v = _vol(mid, BOTTLE_L) if low == "base" else _vol(0.0, mid)
        if (v > ml) == (low == "base"):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _poly(pts):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"


def bottle(m, lipZ, up=True, water=0.0, X0=0.0, bubbles=(), tornado=False, label=True, crop=None):
    """a bottle in side view. m(X, Z) -> print (x, y). up=True: standing (lip on top, body below the lip);
    up=False: neck down. water: millilitres, collected at the low end. crop: (d_max) draw only the first d_max mm from
    the lip, ending in a zig-zag break line. bubbles: list of (d, dx, r) bubble circles (world mm). tornado: a tornado
    with a clear air tunnel down the middle (reveal pictures only)."""
    sgn = -1 if up else 1
    W = lambda x, d: m(X0 + x, lipZ + sgn * d)
    dmax = crop if crop else BOTTLE_L
    prof = [(d, r) for d, r in _PROF if d <= dmax] + ([(dmax, r_at(dmax))] if crop else [])
    right = [W(r, d) for d, r in prof]
    left = [W(-r, d) for d, r in reversed(prof)]
    o = []
    if crop:
        zz = [W(r_at(dmax) * (1 - 2 * i / 8), dmax + (2.5 if i % 2 else 0)) for i in range(9)]
        outline = right + zz[1:-1] + left
    else:
        outline = right + left
    o.append(f'<path d="{_poly(outline)}" fill="{GLASS}" stroke="none"/>')
    if water > 0:
        low = "base" if up else "neck"
        dl = level(water, low)
        if low == "base":
            ds = [dl] + [d for d, _ in prof if d > dl]
        else:
            ds = [d for d, _ in prof if d < dl] + [dl]
        ds = [d for d in ds if d <= dmax]
        if ds:
            rr = [r_at(d) - 0.8 for d in ds]
            pts = [W(r, d) for d, r in zip(ds, rr)] + [W(-r, d) for d, r in reversed(list(zip(ds, rr)))]
            o.append(f'<path d="{_poly(pts)}" fill="{WATER}" stroke="none"/>')
            if tornado:
                o.append(tornado_core(W, min(dl, dmax)))
    for d, dx, r in bubbles:
        cx, cy = W(dx, d)
        rr = abs(m(r, 0)[0] - m(0, 0)[0])
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="0.35"/>')
    # neck thread (single start, NECK_PITCH) as slanted lines, the tamper bead and the support ring are in the outline
    for i in range(int((X.NECK_FREE_L - 2.4) / X.NECK_PITCH) + 1):
        d0 = X.NECK_THREAD_TOP + i * X.NECK_PITCH
        if d0 + X.NECK_PITCH > dmax:
            break
        a, b = W(-THREAD_R, d0), W(THREAD_R, d0 + X.NECK_PITCH * 0.5)
        o.append(f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{MIST}" stroke-width="0.35"/>')
    if not crop:
        for d in (296.0,):
            a, b = W(-30, d), W(30, d)
    o.append(f'<path d="{_poly(outline)}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')
    return "".join(o)


def tornado_core(W, d_top):
    """the swirl's tornado: a clear air tunnel down the middle of the water, narrowing to the hole (reveal only).
    W(x, d) maps bottle coordinates; the bottle is neck down, so the hole is at d = 0."""
    pts_r, pts_l = [], []
    for i in range(21):
        d = d_top * i / 20
        w = 3.5 + (min(d_top, 230) * 0.05) * (d / d_top) ** 1.6 * 4.0
        pts_r.append(W(min(w, r_at(d) - 3), d))
        pts_l.append(W(-min(w, r_at(d) - 3), d))
    path = _poly(pts_r + list(reversed(pts_l)))
    spiral = ""
    for i in range(10):
        d = d_top * (0.08 + 0.09 * i)
        wr = r_at(d) - 4
        a, b = W(-wr, d - 4), W(wr, d + 4)
        spiral += f'<path d="M{a[0]:.2f},{a[1]:.2f} Q{(a[0] + b[0]) / 2:.2f},{b[1] + 1.2:.2f} {b[0]:.2f},{b[1]:.2f}" fill="none" stroke="{SKY}" stroke-width="0.35"/>'
    return spiral + f'<path d="{path}" fill="#ffffff" stroke="{SKY}" stroke-width="0.45"/>'


def pair(m, top_ml=0.0, bottom_ml=0.0, flipped=False, bubbles=(), tornado=False, k=None, view="front"):
    """the joined bottles. Not flipped: the full bottle stands at the bottom (as built, page 6). flipped: the pair is
    turned over, so the bottle that was at the bottom is now on top. m(X, Z) world -> print; the connector sits from
    Z = 0 to H_M, bottom bottle lip at LIP_BOT, top bottle lip at LIP_TOP (features.json)."""
    o = bottle(m, LIP_BOT, up=True, water=bottom_ml)
    o += bottle(m, LIP_TOP, up=False, water=top_ml, bubbles=bubbles, tornado=tornado)
    kk = abs(m(1, 0)[0] - m(0, 0)[0])
    if flipped:
        px, py = m(0, H_M)
        o += connector(px, py, kk, view, rot=180)
    else:
        px, py = m(0, 0)
        o += connector(px, py, kk, view)
    return o


def mapping(k, x0, y0):
    return lambda Xw, Zw: (x0 + k * Xw, y0 - k * Zw)


def cavity_water(m, ring_only=False):
    """water in the connector's upper cavity (from the top bottle's lip down the cone to the hole), world -> print"""
    H, rr, hc = H_M, X.r_root("M"), X.cone_h("M")
    pts = [(-rr, LIP_TOP), (rr, LIP_TOP), (rr, H - X.HALF_L), (X.HOLE_D / 2, H - X.HALF_L - hc), (-X.HOLE_D / 2, H - X.HALF_L - hc),
           (-rr, H - X.HALF_L)]
    return f'<path d="{_poly([m(x, z) for x, z in pts])}" fill="{WATER}" stroke="none"/>'


def section(m):
    """the connector cut along its axis, from the CAD parameters (fl_1: GRIP_R0 + GRIP_A, r_root, HALF_L, cone_h,
    HOLE_D, HOLE_L, ridge profile) in world (X, Z) -> print"""
    H, rr, hc = H_M, X.r_root("M"), X.cone_h("M")
    z1, z2 = X.HALF_L, X.HALF_L + hc
    half = [(R_OUT, 0), (R_OUT, H), (rr, H), (rr, H - z1), (X.HOLE_D / 2, H - z2), (X.HOLE_D / 2, z2), (rr, z1), (rr, 0)]
    o = ""
    for sgn in (1, -1):
        pts = [m(sgn * r, z) for r, z in half]
        o += f'<path d="{_poly(pts)}" fill="{SUN}" stroke="{INK}" stroke-width="0.45" stroke-linejoin="round"/>'
    return o



# ------------------------------------------------------------------ marks
def text(x, y, s, size=TXT, anchor="middle", weight=700, fill=INK, halo=True):
    h = f' stroke="#ffffff" stroke-width="{size * 0.28:.2f}" stroke-linejoin="round" paint-order="stroke"' if halo else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" fill="{fill}"{h} '
            f'text-anchor="{anchor}" dominant-baseline="central">{s}</text>')


def bold_arrow(p0, p1, w=1.3, head=4.2, hl=3.8, fill=INK):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    q = lambda u, v: (p0[0] + u * ux + v * nx, p0[1] + u * uy + v * ny)
    pts = [q(0, -w / 2), q(L - hl, -w / 2), q(L - hl, -head / 2), q(L, 0), q(L - hl, head / 2), q(L - hl, w / 2), q(0, w / 2)]
    return (f'<path d="{_poly(pts)}" fill="{fill}" stroke="#ffffff" stroke-width="0.5" stroke-linejoin="round" '
            'paint-order="stroke"/>')


def arc_arrow(cx, cy, rx, ry, a0, a1, w=1.1, head=3.6, col=INK):
    """an arrow along an ellipse (page angles in degrees, y down: 0 = right, 90 = down), from a0 to a1"""
    n = 50
    pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
           for i in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    # stop the line short of the tip, the head ends at the arc's end
    body = pts[:-2]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in body)
    tip = (x2 + ux * head * 0.5, y2 + uy * head * 0.5)
    b = (tip[0] - ux * head * 1.15, tip[1] - uy * head * 1.15)
    hd = f'M{tip[0]:.2f},{tip[1]:.2f} L{b[0] - uy * head * 0.55:.2f},{b[1] + ux * head * 0.55:.2f} L{b[0] + uy * head * 0.55:.2f},{b[1] - ux * head * 0.55:.2f} Z'
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.0:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{hd}" fill="{col}" stroke="#ffffff" stroke-width="0.4" paint-order="stroke"/>'), tip


def hand(x, y, ang=0.0, s=1.0, sleeve=None):
    """THE hand of this booklet's step figures: a hand cut at the wrist (no arm, no character), palm at (x, y), fingers
    pointing along ang (degrees, page, 0 = right), s = hand length / 9 mm. sleeve: an optional cuff colour."""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="0.45" '
         f'stroke-linejoin="round">']
    if sleeve:
        o.append(f'<rect x="-7.4" y="-3.4" width="3.2" height="6.8" rx="0.8" fill="{sleeve}"/>')
    o.append(f'<path d="M-4.6,-3 L1.5,-3.2 Q4.6,-3.2 4.6,-1.6 L4.6,1.6 Q4.6,3.2 1.5,3.2 L-4.6,3 Z" fill="{SKIN}"/>'
             f'<path d="M-1.2,-3 Q0.6,-5.6 2.6,-4.6 Q3.2,-4.1 1.6,-2.9" fill="{SKIN}"/>'
             f'<path d="M1.6,-1.1 L4.0,-1.1 M1.6,0.6 L4.0,0.6" fill="none" stroke-width="0.3"/>'
             f'<path d="M-4.6,-3 L-4.6,3" stroke-width="0.6"/></g>')
    return "".join(o)


def qcloud(cx, cy, rw, rh):
    """the '?' cloud that hides what is in the top bottle"""
    bumps = []
    n = 10
    for i in range(n):
        a = 2 * math.pi * i / n
        bumps.append(f'<ellipse cx="{cx + rw * 0.78 * math.cos(a):.2f}" cy="{cy + rh * 0.78 * math.sin(a):.2f}" '
                     f'rx="{rw * 0.36:.2f}" ry="{rh * 0.30:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    return ("".join(bumps) + f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rw * 0.86:.2f}" ry="{rh * 0.84:.2f}" fill="#ffffff"/>'
            + text(cx, cy + 0.3, "?", size=min(rw, rh) * 1.1, weight=900, fill=PLUM, halo=False))


def sun_num(cx, cy, n, r=3.4):
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
            + text(cx, cy + 0.2, str(n), size=TXT, weight=900, halo=False))


def sink(x0, x1, y, depth=6.0):
    """the sink under the bottles: a basin rim and the plughole"""
    xm = (x0 + x1) / 2
    return (f'<path d="M{x0:.2f},{y - depth * 0.3:.2f} L{x0 + 2:.2f},{y + depth * 0.7:.2f} L{x1 - 2:.2f},{y + depth * 0.7:.2f} '
            f'L{x1:.2f},{y - depth * 0.3:.2f}" fill="#dfe6ec" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
            f'<path d="M{x0 - 2:.2f},{y - depth * 0.3:.2f} L{x1 + 2:.2f},{y - depth * 0.3:.2f}" stroke="{INK}" stroke-width="0.8" '
            'stroke-linecap="round"/>')


TAPE_W = 19.0                  # the top-up roll's width (spec 8: 19 mm x 10 m), world mm


def tape_wrap(m, lipZ, up=True, X0=0.0, turns=2, dmax=None):
    """fx-FL-1-3 (K r3 #1): the tape wound round the neck as ONE band the roll's full width (TAPE_W, 19 mm), its top
    edge just below the rim (0.4 mm), following the neck's outline (thread, tamper bead, support ring); two turns lie
    on top of each other, so they are one band. dmax: stop at a crop line."""
    sgn = -1 if up else 1
    d0, d1 = 0.4, 0.4 + TAPE_W
    if dmax is not None:
        d1 = min(d1, dmax)
    ds = sorted({d0, d1, *[d for d, _ in _PROF if d0 < d < d1], *[d0 + i * 0.5 for i in range(int((d1 - d0) / 0.5) + 1)]})
    rad = lambda d: max(r_at(d), THREAD_R if d <= X.NECK_FREE_L else 0.0) + 0.35
    right = [m(X0 + rad(d), lipZ + sgn * d) for d in ds]
    left = [m(X0 - rad(d), lipZ + sgn * d) for d in reversed(ds)]
    return f'<path d="{_poly(right + left)}" fill="{TAPE}" stroke="{INK}" stroke-width="0.35" stroke-linejoin="round"/>'


_FACES = {}


def text_w(s, size=TXT, weight=700):
    """advance width (mm) of s in Avenir Next at `size` mm, for placing marks on a word (D r3 #4)"""
    from fontTools.ttLib import TTCollection
    idx = {700: 0, 600: 2, 800: 0, 400: 7, 500: 5, 900: 8}[weight]
    if idx not in _FACES:
        f = TTCollection("/System/Library/Fonts/Avenir Next.ttc").fonts[idx]
        _FACES[idx] = (f.getBestCmap(), f["hmtx"].metrics, f["head"].unitsPerEm)
    cmap, hm, upm = _FACES[idx]
    return sum(hm[cmap[ord(c)]][0] for c in s if ord(c) in cmap) * size / upm


def jug(x, y, s=1.0, tilt=-35):
    """a plastic measuring jug (home object), tilted to pour; (x, y) = the spout"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({tilt}) scale({s:.3f})" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round">'
            f'<path d="M0,0 L2,3 L2,22 Q2,24 4,24 L18,24 Q20,24 20,22 L20,2 Z" fill="{GLASS}"/>'
            f'<path d="M2.2,10 L19.8,10 L19.8,22 Q19.8,23.8 18,23.8 L4,23.8 Q2.2,23.8 2.2,22 Z" fill="{WATER}" stroke="none"/>'
            f'<path d="M0,0 L2,3 L2,22 Q2,24 4,24 L18,24 Q20,24 20,22 L20,2 Z" fill="none"/>'
            f'<path d="M20,5 Q27,6 27,12 Q27,18 20,19" fill="none" stroke-width="1.4"/>'
            + "".join(f'<path d="M15,{y_} L19,{y_}" stroke-width="0.35"/>' for y_ in (8, 12, 16, 20)) + "</g>")


def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def save(name, w, h, body):
    open(F(name), "w", encoding="utf-8").write(svg(w, h, body))
    return F(name)
