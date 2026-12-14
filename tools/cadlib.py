#!/usr/bin/env python3
"""Shared CAD helpers for part sources (build123d).

    from cadlib import export_part
    export_part(part, "experiments/MS-1/cad/out", "base")   # -> base.stl, base.3mf, preview/base.png

The preview is a small software render (numpy + Pillow; no OpenGL needed): an isometric view and a
top view side by side, flat-shaded, with a 10 mm scale bar. It is for judges (Q) and booklet authors.
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def export_part(part, out_dir, name, tol=0.01, ang=0.2, preview=True):
    from build123d import Mesher, export_stl
    os.makedirs(out_dir, exist_ok=True)
    stl = os.path.join(out_dir, f"{name}.stl")
    export_stl(part, stl, tolerance=tol, angular_tolerance=ang)
    m = Mesher()
    m.add_shape(part, linear_deflection=tol, angular_deflection=ang, part_number=name)
    m.write(os.path.join(out_dir, f"{name}.3mf"))
    if preview:
        os.makedirs(os.path.join(out_dir, "preview"), exist_ok=True)
        render_preview(stl, os.path.join(out_dir, "preview", f"{name}.png"), title=name)
    return stl


def _view(tris, R, size, light):
    v = tris @ R.T
    n = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])
    nn = np.linalg.norm(n, axis=1, keepdims=True)
    nn[nn == 0] = 1
    n = n / nn
    shade = np.clip(np.abs(n @ light), 0.15, 1.0)
    xy = v[:, :, :2]
    lo = xy.reshape(-1, 2).min(0)
    hi = xy.reshape(-1, 2).max(0)
    span = max((hi - lo).max(), 1e-6)
    s = (size * 0.84) / span
    off = (size - (hi - lo) * s) / 2
    pts = (xy - lo) * s + off
    pts[:, :, 1] = size - pts[:, :, 1]
    depth = v[:, :, 2].mean(1)
    img = Image.new("RGB", (size, size), "white")
    d = ImageDraw.Draw(img)
    base = np.array([224, 161, 0])  # palette Sun
    for i in np.argsort(depth):
        c = tuple(int(x) for x in (base * (0.35 + 0.65 * shade[i])))
        d.polygon([tuple(p) for p in pts[i]], fill=c, outline=None)
    # scale bar 10 mm
    d.line([(12, size - 14), (12 + 10 * s, size - 14)], fill=(31, 35, 40), width=3)
    d.text((14, size - 30), "10 mm", fill=(31, 35, 40))
    return img


def render_preview(stl_path, png_path, size=520, title=""):
    import trimesh
    mesh = trimesh.load(stl_path, force="mesh")
    ext0 = float((mesh.bounds[1] - mesh.bounds[0]).max())
    v, f = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=max(ext0 / 60, 0.8))
    tris = v[f] - mesh.bounds.mean(0)
    def Rx(t):
        t = np.radians(t)
        return np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])
    def Rz(t):
        t = np.radians(t)
        return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
    cam = Rx(-55) @ Rz(30)   # viewer in front (-y) and above; z up on screen
    left = _view(tris, cam, size, np.array([0.3, 0.5, 0.8]))
    right = _view(tris, np.eye(3), size, np.array([0.3, 0.4, 0.86]))
    out = Image.new("RGB", (size * 2 + 10, size + 28), "white")
    out.paste(left, (0, 28))
    out.paste(right, (size + 10, 28))
    d = ImageDraw.Draw(out)
    ext = mesh.bounds[1] - mesh.bounds[0]
    d.text((8, 6), f"{title}  {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm   left: 3/4 view   right: top view",
           fill=(31, 35, 40))
    out.save(png_path)
    return png_path


def involute_gear_points(z, m=2.0, pa_deg=20.0, backlash=0.15, tip_relief=0.0, n_inv=8):
    """2D outline (list of (x,y)) of an external involute spur gear, module m, z teeth.
    backlash: total circular backlash (mm) taken off each tooth thickness (printing clearance)."""
    import math
    pa = math.radians(pa_deg)
    rp = m * z / 2
    rb = rp * math.cos(pa)
    ra = rp + m - tip_relief
    rf = rp - 1.25 * m
    inv = lambda a: math.tan(a) - a
    # half tooth angle at pitch circle, minus backlash
    t_half = (math.pi * m / 2 - backlash / 2) / (2 * rp)
    phi_p = inv(pa)
    pts = []
    for k in range(z):
        c = 2 * math.pi * k / z
        flank = []
        r_start = max(rb, rf)
        for i in range(n_inv + 1):
            r = r_start + (ra - r_start) * i / n_inv
            a = math.acos(min(1.0, rb / r))
            th = t_half + phi_p - inv(a)   # angle from tooth centre line
            flank.append((r, th))
        left = [(r * math.cos(c - th), r * math.sin(c - th)) for r, th in flank]
        right = [(r * math.cos(c + th), r * math.sin(c + th)) for r, th in reversed(flank)]
        # root: go down to rf radially at the start of the left flank
        th0 = flank[0][1]
        root_l = (rf * math.cos(c - th0), rf * math.sin(c - th0))
        root_r = (rf * math.cos(c + th0), rf * math.sin(c + th0))
        pts += [root_l] + left + right + [root_r]
    return pts


# ---------------------------------------------------------------------------------------------------------------
# StemJourney stroke font -- original design, Apache-2.0, (c) The StemJourney contributors. No outside geometry:
# every glyph below is a hand-written centre-line skeleton (straight lines and elliptical arcs in a unit box),
# offset by stroke/2 with round ends and joins and unioned. It replaces build123d Text(), which copied glyph
# outlines from a system font (licence judge L, MC-2 r7). Defaults are printable at a 0.4 mm nozzle:
# stroke = 0.14 x height (0.18 x for bold), never under 0.6 mm; glyph width ~0.6 x height; gap 0.15 x height
# (never under stroke + 0.2 mm).
# ---------------------------------------------------------------------------------------------------------------
def _arc(cx, cy, rx, ry, a0, a1, step=10.0):
    import math
    n = max(2, int(abs(a1 - a0) / step) + 1)
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def _glyphs():
    A = _arc
    g = {
        " ": (0.6, []),
        "0": (0.6, [A(.5, .5, .5, .5, 0, 360)]),
        "1": (0.6, [[(.15, .75), (.6, 1), (.6, 0)]]),
        "2": (0.6, [A(.5, .72, .5, .28, 160, -30) + [(0, 0), (1, 0)]]),
        "3": (0.6, [A(.5, .75, .48, .25, 150, -90), A(.5, .25, .5, .25, 90, -150)]),
        "4": (0.6, [[(.72, 0), (.72, 1), (0, .3), (1, .3)]]),
        "5": (0.6, [[(.95, 1), (.12, 1)] + A(.5, .32, .5, .32, 135, -140)]),
        "6": (0.6, [A(.5, .5, .5, .5, 60, 180) + [(0, .3)], A(.5, .3, .5, .3, 0, 360)]),
        "7": (0.6, [[(0, 1), (1, 1), (.35, 0)]]),
        "8": (0.6, [A(.5, .765, .44, .235, 0, 360), A(.5, .27, .5, .27, 0, 360)]),
        "A": (0.65, [[(0, 0), (.5, 1), (1, 0)], [(.22, .36), (.78, .36)]]),
        "B": (0.6, [[(0, .53), (0, 1), (.6, 1)] + A(.6, .765, .36, .235, 90, -90) + [(0, .53), (.62, .53)]
                    + A(.62, .265, .38, .265, 90, -90) + [(0, 0), (0, .53)]]),
        "C": (0.6, [A(.5, .5, .5, .5, 45, 315)]),
        "E": (0.55, [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, .52), (.85, .52)]]),
        "G": (0.62, [A(.5, .5, .5, .5, 45, 360) + [(.55, .5)]]),
        "I": (0.45, [[(.5, 0), (.5, 1)], [(0, 1), (1, 1)], [(0, 0), (1, 0)]]),
        "L": (0.55, [[(0, 1), (0, 0), (1, 0)]]),
        "M": (0.8, [[(0, 0), (0, 1), (.5, .3), (1, 1), (1, 0)]]),
        "N": (0.65, [[(0, 0), (0, 1), (1, 0), (1, 1)]]),
        "F": (0.55, [[(1, 1), (0, 1), (0, 0)], [(0, .52), (.8, .52)]]),
        "K": (0.6, [[(0, 0), (0, 1)], [(1, 1), (.18, .38)], [(.42, .58), (1, 0)]]),
        "P": (0.6, [[(0, 0), (0, 1), (.6, 1)] + A(.6, .75, .4, .25, 90, -90) + [(0, .5)]]),
        "R": (0.6, [[(0, 0), (0, 1), (.6, 1)] + A(.6, .75, .4, .25, 90, -90) + [(0, .5)], [(.5, .5), (1, 0)]]),
        "S": (0.6, [A(.5, .75, .48, .25, 25, 270) + A(.5, .25, .5, .25, 90, -155)]),
        "T": (0.6, [[(0, 1), (1, 1)], [(.5, 1), (.5, 0)]]),
        "W": (0.85, [[(0, 1), (.25, 0), (.5, .7), (.75, 0), (1, 1)]]),
        "Y": (0.65, [[(0, 1), (.5, .5), (1, 1)], [(.5, .5), (.5, 0)]]),
    }
    g["9"] = (0.6, [[(1 - x, 1 - y) for x, y in s] for s in g["6"][1]])
    return g


def stroke_geom(s, h, stroke):
    """the label as a shapely (Multi)Polygon, baseline at y = 0, starting at x = 0 (used by stroke_text)."""
    from shapely.geometry import LineString
    from shapely.ops import unary_union
    G = _glyphs()
    gap = max(0.15 * h, stroke + 0.2)   # lands between debossed glyphs stay >= 1 nozzle line + margin
    lines, x0 = [], 0.0
    for ch in s:
        if ch not in G:
            raise ValueError(f"stroke_text: no glyph for {ch!r}")
        wf, strokes = G[ch]
        w = wf * h
        for st in strokes:
            pts = [(x0 + stroke / 2 + x * (w - stroke), stroke / 2 + y * (h - stroke)) for x, y in st]
            lines.append(LineString(pts))
        x0 += w + gap
    return unary_union([ln.buffer(stroke / 2, quad_segs=6) for ln in lines]).simplify(0.005)


def stroke_text(s, height=None, stroke=None, align=None, font_size=None, font_style=None, bold=False):
    """Original stroke-font label as a build123d Sketch (drop-in for Text(); see the header above).
    height: cap height in mm (font_size is accepted as an alias). bold / font_style=FontStyle.BOLD -> 0.18 x height.
    align: (x, y) build123d Align pair applied to the label's bounding box (default centred)."""
    from build123d import Align, Polygon, Sketch
    h = float(height if height is not None else font_size)
    if font_style is not None and "BOLD" in str(font_style).upper():
        bold = True
    if stroke is None:
        stroke = max(0.6, (0.18 if bold else 0.14) * h)
    align = align or (Align.CENTER, Align.CENTER)
    from shapely.affinity import translate
    from shapely.geometry.polygon import orient
    geom = stroke_geom(s, h, stroke)
    minx, miny, maxx, maxy = geom.bounds

    def _off(a, lo, hi):
        n = getattr(a, "name", str(a))
        return -lo if n == "MIN" else (-hi if n == "MAX" else -(lo + hi) / 2)
    # move the geometry itself (no Location on the result: builder-mode insert() would apply it twice)
    geom = translate(geom, _off(align[0], minx, maxx), _off(align[1], miny, maxy))
    polys = list(geom.geoms) if hasattr(geom, "geoms") else [geom]
    sk = None
    for p in polys:
        p = orient(p, 1.0)       # counter-clockwise outline: face normal +Z, so extrude(amount>0) goes up as with Text()
        f = Polygon(*list(p.exterior.coords)[:-1], align=None)
        for hole in p.interiors:
            f = f - Polygon(*list(hole.coords)[:-1], align=None)
        sk = f if sk is None else sk + f
    return Sketch() + sk
