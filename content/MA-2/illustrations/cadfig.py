#!/usr/bin/env python3
"""MA-2 figure helpers: every printed part is drawn from its as-built mesh (experiments/MA-2/cad/out/*.stl; gear 30 and
gear 45 from the gear set's meshes in experiments/MC-1/cad/out/, read-only), as a top view made of two horizontal
sections of the mesh: the lower one (tabs, through holes) and the upper one (the top face with its debossed number,
the cut-through arrow or triangle and the pen-hole counterbores). The parts are flat prisms, so this top view is the
exact solid seen from above. Poses come from the CAD's own posing rule (ma_2.posed_checks / ma_2.draw): a wheel with z
teeth, after t ring teeth have rolled, has its centre at CD(z) at angle phi = RING_SPACE0_DEG + 360 t / 72 and is turned
by psi = RING_SPACE0_DEG + (phi - RING_SPACE0_DEG)(1 - 72 / z). Named points (triangle tip, arrow tip, holes, tabs)
come from cad/features.json.

World frame: mm, X right, Y up (the start triangle at the top, as the booklet always shows it). A View maps world
mm to figure mm (print size), so line widths and text sizes below are print sizes.
"""
import json
import math
import os
import sys

import numpy as np
import trimesh
from shapely import affinity
from shapely.geometry import Polygon, MultiPolygon, Point, LineString, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "MA-2", "cad")
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
sys.path.insert(0, os.path.join(ROOT, "experiments", "MC-1", "cad"))
import ma_2 as X  # noqa: E402  (parameters and the posing rule; nothing is rebuilt here)

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
SHEET = "#fbfaf6"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 4.0          # figure label size, mm at print size (11.3 pt)
PT = 25.4 / 72

STL = {"ring": os.path.join(CAD, "out", "ring.stl"), "wheel_24": os.path.join(CAD, "out", "wheel_24.stl"),
       "wheel_18": os.path.join(CAD, "out", "wheel_18.stl"),
       "gear30": os.path.join(ROOT, "experiments", "MC-1", "cad", "out", "gear30.stl"),
       "gear45": os.path.join(ROOT, "experiments", "MC-1", "cad", "out", "gear45.stl")}
TEETH = {"wheel_24": X.Z_W24, "wheel_18": X.Z_W18, "gear30": 30, "gear45": 45}
NAME = {"ring": "ring", "wheel_24": "wheel 24", "wheel_18": "wheel 18", "gear30": "gear 30", "gear45": "gear 45"}
COLOUR = {"ring": SKY, "wheel_24": SUN, "wheel_18": CORAL, "gear30": LEAF, "gear45": PLUM}
FEAT = json.load(open(os.path.join(CAD, "features.json")))
ORACLE = json.load(open(os.path.join(CAD, "oracle.json")))


def feat(part, startswith):
    for f in FEAT:
        if f["part"] == part and f["feature"].startswith(startswith):
            return tuple(f["xyz"])
    raise KeyError((part, startswith))


# holes (local part coords): outer / inner pen holes of the new wheels, the crank hole of the gear-set gears
HOLE = {"wheel_24": {"outer": feat("wheel_24", "outer pen hole")[:2], "inner": feat("wheel_24", "inner pen hole")[:2]},
        "wheel_18": {"outer": feat("wheel_18", "outer pen hole")[:2], "inner": feat("wheel_18", "inner pen hole")[:2]},
        "gear30": {"outer": feat("gear30", "crank hole")[:2]}, "gear45": {"outer": feat("gear45", "crank hole")[:2]}}
TRI_TIP = feat("ring", "start triangle tip")[:2]
TRI_C = feat("ring", "start triangle centre")[:2]
TABS = [feat("ring", f"tape tab {k} centre")[:2] for k in (1, 2, 3, 4)]


def shade(c, k):
    c = c.lstrip("#")
    rgb = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    if k < 1:
        rgb = [x * k for x in rgb]
    else:
        rgb = [x + (255 - x) * (k - 1) for x in rgb]
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, v))) for v in rgb)


_SEC = {}


def section(key, z):
    k = (key, round(z, 2))
    if k not in _SEC:
        m = trimesh.load(STL[key])
        s = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        f = getattr(s, "to_2D", None) or s.to_planar
        p, _ = f(to_2D=np.eye(4))
        _SEC[k] = unary_union([g for g in p.polygons_full])
    return _SEC[k]


class Part:
    """top view of one printed part from its mesh: base = section near the bed, top = section just under the top face"""

    def __init__(self, key):
        self.key = key
        lo = 1.0
        hi = X.GEAR_T - 0.3
        self.base = section(key, lo).buffer(0)
        self.top = section(key, hi).buffer(0)

    def posed(self, geom, cx=0.0, cy=0.0, rot=0.0):
        return affinity.translate(affinity.rotate(geom, rot, origin=(0, 0)), cx, cy)


def pose(key, t=0.0):
    """CAD pose of wheel `key` in the ring after t ring teeth have rolled (ma_2.posed_checks / ma_2.draw):
    returns (cx, cy, psi_deg)"""
    z = TEETH[key]
    p0 = X.RING_SPACE0_DEG
    phi = p0 + 360.0 * t / X.Z_RING
    psi = p0 + (phi - p0) * (1 - X.Z_RING / z)
    a = X.CD(z)
    return a * math.cos(math.radians(phi)), a * math.sin(math.radians(phi)), psi


def local_to_world(xy, cx, cy, psi):
    c, s = math.cos(math.radians(psi)), math.sin(math.radians(psi))
    return cx + xy[0] * c - xy[1] * s, cy + xy[0] * s + xy[1] * c


def hole_world(key, t=0.0, hole="outer"):
    cx, cy, psi = pose(key, t)
    return local_to_world(HOLE[key][hole], cx, cy, psi)


def pattern(key, hole="outer", t_end=None, n_per_tooth=24):
    """the marker's path (world xy) for the child's procedure, as ma_2.draw runs it: from the start pose until the
    arrow points at the start triangle again (or until t_end ring teeth)"""
    z = TEETH[key]
    g = math.gcd(X.Z_RING, z)
    T = X.Z_RING * z // g if t_end is None else t_end
    pts = [hole_world(key, i / n_per_tooth, hole) for i in range(int(T * n_per_tooth) + 1)]
    return pts


class View:
    """world mm -> figure mm: fig = (ox + s x, oy - s y)"""

    def __init__(self, s, ox, oy):
        self.s, self.ox, self.oy = s, ox, oy

    def pt(self, x, y):
        return self.ox + self.s * x, self.oy - self.s * y

    def geom(self, g):
        return affinity.affine_transform(g, [self.s, 0, 0, -self.s, self.ox, self.oy])


def path_d(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        if p.is_empty or not hasattr(p, "exterior"):
            continue
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)
            out.append("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in c) + " Z")
    return " ".join(out)


def draw_part(v, key, cx=0.0, cy=0.0, rot=0.0, colour=None, lw=0.45, ghost=False):
    """SVG markup of a part posed at (cx, cy) turned by rot (deg), in View v. Through holes are left open (the paper
    shows), recesses (number, counterbores) are a darker shade of the part colour."""
    P = Part(key)
    col = colour or COLOUR[key]
    base = v.geom(P.posed(P.base, cx, cy, rot))
    top = v.geom(P.posed(P.top, cx, cy, rot))
    base_solid = Polygon(base.exterior) if hasattr(base, "exterior") else unary_union([Polygon(g.exterior) for g in base.geoms])
    rec = base.intersection(base_solid.difference(top)).difference(top)
    # recess = inside the part, open at the top, closed at the bottom; strip the outer step (tabs) from it
    top_solid = Polygon(top.exterior) if hasattr(top, "exterior") else unary_union([Polygon(g.exterior) for g in top.geoms])
    rec = rec.intersection(top_solid)
    op = ' fill-opacity="0.35" stroke-opacity="0.45"' if ghost else ""
    o = [f'<path d="{path_d(base)}" fill="{shade(col, 1.18)}" stroke="{INK}" stroke-width="{lw:.2f}" fill-rule="evenodd" stroke-linejoin="round"{op}/>',
         f'<path d="{path_d(top)}" fill="{col}" stroke="{INK}" stroke-width="{lw * 0.8:.2f}" fill-rule="evenodd" stroke-linejoin="round"{op}/>']
    if not rec.is_empty:
        o.append(f'<path d="{path_d(rec)}" fill="{shade(col, 0.62)}" stroke="{INK}" stroke-width="{lw * 0.35:.2f}" fill-rule="evenodd"{op}/>')
    return "".join(o)


def draw_wheel_at(v, key, t=0.0, **kw):
    cx, cy, psi = pose(key, t)
    return draw_part(v, key, cx, cy, psi, **kw)


# ---------------------------------------------------------------- props (not printed parts)
def sheet(v, x0, y0, x1, y1, fill=SHEET, lw=0.4, dash=False):
    (a, b), (c, d) = v.pt(x0, y1), v.pt(x1, y0)
    da = ' stroke-dasharray="1.4 1"' if dash else ""
    return f'<rect x="{a:.2f}" y="{b:.2f}" width="{c - a:.2f}" height="{d - b:.2f}" fill="{fill}" stroke="{MIST}" stroke-width="{lw}"{da}/>'


def hide_sheet(cx, cy, w, h, q_size=None, rot=-4):
    """a second sheet laid over the pattern area, with a big '?' (figure mm)"""
    q = q_size or min(w, h) * 0.55
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot})">'
            f'<rect x="{-w / 2 + 0.8:.2f}" y="{-h / 2 + 0.8:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{MIST}" opacity="0.25"/>'
            f'<rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<text x="0" y="{q * 0.36:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{q:.2f}" font-weight="800" '
            f'fill="{PLUM}">?</text></g>')


def tape_strip(v, x, y, ang, L=26.0, W=19.0):
    """a strip of household tape over a tab (world mm, centred at x, y, along angle ang)"""
    g = affinity.rotate(box(-L / 2, -W / 2, L / 2, W / 2), ang, origin=(0, 0))
    g = affinity.translate(g, x, y)
    return f'<path d="{path_d(v.geom(g))}" fill="#f3e6b0" fill-opacity="0.82" stroke="{MIST}" stroke-width="0.35"/>'


def marker(tip, lean=(0.42, 0.9), L=22.0, W=4.6, colour=CORAL, cap=False):
    """a thin felt-tip marker standing in a hole, drawn leaning towards the viewer (figure mm): tip at `tip`"""
    lx, ly = lean
    n = math.hypot(lx, ly); ux, uy = lx / n, -ly / n
    px, py = -uy, ux
    tx, ty = tip
    cone = 3.2
    a = (tx + ux * cone, ty + uy * cone)
    pts_cone = [(tx, ty), (a[0] + px * W * 0.32, a[1] + py * W * 0.32), (a[0] - px * W * 0.32, a[1] - py * W * 0.32)]
    b0 = (a[0] + px * W / 2, a[1] + py * W / 2); b1 = (a[0] - px * W / 2, a[1] - py * W / 2)
    e = (a[0] + ux * L, a[1] + uy * L)
    b2 = (e[0] - px * W / 2, e[1] - py * W / 2); b3 = (e[0] + px * W / 2, e[1] + py * W / 2)
    o = [f'<path d="M{pts_cone[0][0]:.2f},{pts_cone[0][1]:.2f} L{pts_cone[1][0]:.2f},{pts_cone[1][1]:.2f} L{pts_cone[2][0]:.2f},{pts_cone[2][1]:.2f} Z" fill="#f4efe6" stroke="{INK}" stroke-width="0.35"/>',
         f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="{W * 0.12:.2f}" fill="{colour}"/>',
         f'<path d="M{b0[0]:.2f},{b0[1]:.2f} L{b1[0]:.2f},{b1[1]:.2f} L{b2[0]:.2f},{b2[1]:.2f} L{b3[0]:.2f},{b3[1]:.2f} Z" fill="{shade(colour, 1.55)}" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>',
         f'<path d="M{(b2[0] * 0.7 + b1[0] * 0.3):.2f},{(b2[1] * 0.7 + b1[1] * 0.3):.2f} L{(b3[0] * 0.7 + b0[0] * 0.3):.2f},{(b3[1] * 0.7 + b0[1] * 0.3):.2f} '
         f'L{b3[0]:.2f},{b3[1]:.2f} L{b2[0]:.2f},{b2[1]:.2f} Z" fill="{colour}" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>']
    return "".join(o)


def marker_grip(tip, lean=(0.42, 0.9), L=22.0, W=4.6, at=0.62):
    """where a hand holds the marker (figure mm)"""
    lx, ly = lean
    n = math.hypot(lx, ly); ux, uy = lx / n, -ly / n
    return tip[0] + ux * (3.2 + L * at), tip[1] + uy * (3.2 + L * at)


def hand(cx, cy, s=1.0, ang=0.0, pinch=False, press=False):
    """THE hand helper of this booklet (every hand in a step or Try-it figure is this one): a right hand seen from
    above, cut at the wrist (a straight cut, no arm), centred on its grip point (cx, cy), wrist pointing along `ang`
    (deg, 0 = wrist to the right-down). s = 1 is about 14 mm long. pinch: thumb and finger tips meet at the grip
    point (holding a marker); press: the fingers spread flat (pushing a part down)."""
    o = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.42 / s:.3f}" stroke-linejoin="round">']
    # wrist stub to +x, palm, fingers towards -x
    o.append(f'<path d="M3.5,-3.4 L10.5,-3.0 L10.5,3.0 L3.5,3.4 Z" fill="{SKIN}"/>')
    o.append(f'<path d="M10.5,-3.0 L10.5,3.0" stroke-width="{0.7 / s:.3f}"/>')
    o.append(f'<ellipse cx="2.2" cy="0" rx="4.6" ry="4.3" fill="{SKIN}"/>')
    if press:
        for k, (dy, L) in enumerate([(-3.2, 5.4), (-1.1, 6.2), (1.1, 6.0), (3.1, 5.0)]):
            o.append(f'<rect x="{-2.0 - L:.2f}" y="{dy - 0.95:.2f}" width="{L + 1.2:.2f}" height="1.9" rx="0.95" fill="{SKIN}"/>')
        o.append(f'<path d="M1.5,3.6 Q-1,6.8 -3.2,6.6" fill="none" stroke="{INK}" stroke-width="{2.1 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M1.5,3.6 Q-1,6.8 -3.2,6.6" fill="none" stroke="{SKIN}" stroke-width="{1.3 / s:.3f}" stroke-linecap="round"/>')
    else:
        # pinch: index and thumb round the grip point at (0, 0) seen from above, the other fingers curled
        o.append(f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
        o.append(f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
        o.append(f'<path d="M0.2,-4.0 Q-1.6,-5.0 -1.2,-3.4 M1.6,-4.4 Q0.2,-5.6 0.2,-4.0" fill="none" stroke-width="{0.35 / s:.3f}"/>')
    o.append("</g>")
    return "".join(o)


def arrow(x0, y0, x1, y1, w=0.9, hs=2.6, colour=INK, halo=True):
    """straight motion arrow (figure mm), head at (x1, y1)"""
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs * 0.62:.2f},{by + ux * hs * 0.62:.2f} L{bx + uy * hs * 0.62:.2f},{by - ux * hs * 0.62:.2f} Z"
    o = ""
    if halo:
        o += (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 1.0:.2f}" stroke-linecap="round"/>'
              f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>')
    return o + (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
                f'<path d="{head}" fill="{colour}"/>')


def arc_arrow(cx, cy, r, a0, a1, w=0.9, hs=2.8, colour=INK, halo=True):
    """curved arrow (figure mm, angles in degrees, counter-clockwise on paper when a1 > a0), head at a1"""
    n = 40
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs * 0.6, y2 + uy * hs * 0.6)
    bx, by = tip[0] - ux * hs, tip[1] - uy * hs
    head = f"M{tip[0]:.2f},{tip[1]:.2f} L{bx - uy * hs * 0.62:.2f},{by + ux * hs * 0.62:.2f} L{bx + uy * hs * 0.62:.2f},{by - ux * hs * 0.62:.2f} Z"
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    o = ""
    if halo:
        o += (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.0:.2f}" stroke-linecap="round"/>'
              f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>')
    return o + f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/><path d="{head}" fill="{colour}"/>', tip


def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK):
    import html as _h
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{_h.escape(s)}</text>')


def svg(w, h, body, title=None):
    import html as _h
    t = f'<title>{_h.escape(title)}</title>' if title else ""
    ar = f' role="img" aria-label="{_h.escape(title)}"' if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm"{ar}>'
            f'{t}{body}</svg>')


def zoom(cx, cy, r, inner, src=None, k=1.0):
    """a round close-up (figure mm): `inner` is markup already drawn for a View centred on (cx, cy)"""
    cid = f"z{abs(hash((round(cx, 2), round(cy, 2), r))) % 10 ** 8}"
    o = ""
    if src:
        o += f'<line x1="{src[0]:.2f}" y1="{src[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1.4 1"/>'
    return (o + f'<defs><clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath></defs>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/>'
            f'<g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.7"/>')
