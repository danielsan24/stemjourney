#!/usr/bin/env python3
"""Instructional line-art from the real CAD parts (picture-part fidelity by construction).

    from figure import Item, render_svg
    items = [Item(part_shape, world_fn, "sun"), ...]       # world_fn maps local (N,3) -> world (N,3)
    render_svg(items, "iso", "content/MS-1/illustrations/step-1.svg", callouts=[(x, y, 1)], arrows=[...])

World frame: X right, Y away from the viewer, Z up. Views:
  front  - looking along +Y (screen x = X, screen y = Z)
  top    - looking down -Z (screen x = X, screen y = -Y)
  side   - looking along -X from +X
  iso    - 3/4 view from front-right-above
Each part is drawn as flat-shaded facets (coplanar triangles merged with shapely) in a palette colour,
back-to-front, with an Ink silhouette outline (bible §7: Ink outlines, flat fills, no gradients).
Callouts are the asset library's numbered Sun circles (<use href="...assets.svg#callout-N">);
arrows use #arrow. Coordinates for callouts/arrows are given in WORLD mm and projected.
"""
import math
import os

import numpy as np
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

PALETTE = {"ink": "#1f2328", "paper": "#ffffff", "sky": "#2f6fb0", "leaf": "#2e8b57", "sun": "#e0a100",
           "coral": "#d4553a", "plum": "#7a4fa3", "mist": "#59636e", "pale": "#f2e3b3", "grey": "#c9ced4"}
ASSETS_REL = "design/style/assets.svg"


class Item:
    def __init__(self, shape, world=None, colour="sun", label=None, inside=None, bias=0.0):
        """inside: another Item this one sits in (e.g. blocks in a pan). The container is drawn as
        back facets -> outline -> contents -> front facets, so contents show correctly."""
        self.shape, self.world, self.colour, self.label, self.inside = shape, world or (lambda v: v), colour, label, inside
        self.bias = bias   # added to the part's depth for draw order (parts mounted ON another part's face)


def _rx(t):
    t = math.radians(t)
    return np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]])


def _rz(t):
    t = math.radians(t)
    return np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])


def camera(view):
    """Return 3x3 R: camera coords = R @ world, with screen x = c0, screen y(up) = c1, depth toward viewer = c2."""
    if view == "front":
        return np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)
    if view == "top":
        return np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], float)
    if view == "side":
        return np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)
    if view == "iso":
        return _rx(-62) @ _rz(-28) @ np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]], float)
    if view == "front-high":   # front view raised ~25 deg so you can see into cups
        return _rx(-65) @ np.eye(3)
    if view == "iso-left":
        return _rx(-62) @ _rz(28)
    raise ValueError(view)


def _hex(c):
    c = PALETTE.get(c, c)
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)


def _shade(colour, k):
    rgb = _hex(colour)
    rgb = rgb * (0.72 + 0.28 * k) + 255 * 0.0
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, x))) for x in rgb)


def tess(shape, tol=0.08):
    vs, ts = shape.tessellate(tol, 0.3)
    V = np.array([[v.X, v.Y, v.Z] for v in vs], float)
    F = np.array(ts, int)
    return V, F


def render_svg(items, view, out_path, callouts=(), arrows=(), width_mm=170, margin=6, labels=(), extra_svg="",
               depth_key="mean", marks=()):
    """marks: (X, Y, Z, symbol_id, size_frac, rotate_deg, flip) - any asset symbol centred on a projected
    world point, size as a fraction of the figure's larger side."""
    R = camera(view)
    light = np.array([-0.35, 0.55, 0.76])
    light /= np.linalg.norm(light)
    groups = []   # (depth, polygon, fill)
    sils = []     # (depth, polygon)
    allpts = []
    for it in items:
        V, F = tess(it.shape)
        W = it.world(V)
        C = W @ R.T
        tri = C[F]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        nn = np.linalg.norm(n, axis=1)
        keep = nn > 1e-9
        tri, n, nn = tri[keep], n[keep], nn[keep]
        n = n / nn[:, None]
        front = n[:, 2] > 1e-3
        tri, n = tri[front], n[front]
        if len(tri) == 0:
            continue
        allpts.append(tri.reshape(-1, 3)[:, :2])
        key = np.round(n * 12).astype(int)
        part_depth = float(C[:, 2].mean()) + it.bias
        polys_all = []
        uniq = {}
        for i, k in enumerate(map(tuple, key)):
            uniq.setdefault(k, []).append(i)
        for k, idx in uniq.items():
            ps = [SPoly(t[:, :2]) for t in tri[idx]]
            ps = [p.buffer(0.02) for p in ps if p.area > 1e-6]
            if not ps:
                continue
            u = unary_union(ps).buffer(-0.02)
            nk = np.array(k, float)
            nk /= max(np.linalg.norm(nk), 1e-9)
            shade = max(0.0, float(nk @ light))
            d = float(tri[idx][:, :, 2].mean())
            groups.append((part_depth, d, u, _shade(it.colour, shade), id(it)))
            polys_all.append(u)
        sils.append((part_depth, unary_union([p.buffer(0.05) for p in polys_all]).buffer(-0.05), id(it)))
    pts = np.vstack(allpts)
    lo, hi = pts.min(0), pts.max(0)
    for cx in callouts:
        p = (np.array(cx[:3]) @ R.T)[:2]
        lo, hi = np.minimum(lo, p - 6), np.maximum(hi, p + 6)
    span = hi - lo
    s = (width_mm - 2 * margin) / span[0]
    h_mm = span[1] * s + 2 * margin

    def tx(p):
        return margin + (p[0] - lo[0]) * s, margin + (hi[1] - p[1]) * s

    def path(poly):
        out = []
        geoms = getattr(poly, "geoms", [poly])
        for g in geoms:
            if g.is_empty or not hasattr(g, "exterior"):
                continue
            for ring in [g.exterior] + list(g.interiors):
                c = [tx(p) for p in ring.coords]
                out.append("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in c) + " Z")
        return " ".join(out)

    body = []
    by_item = {}
    for g in groups:
        by_item.setdefault(g[4], {"pd": g[0], "g": [], "sil": None})["g"].append(g)
    for spd, sil, iid in sils:
        by_item.setdefault(iid, {"pd": spd, "g": [], "sil": None})["sil"] = sil
    contents = {}
    for it in items:
        if it.inside is not None:
            contents.setdefault(id(it.inside), []).append(id(it))
    inside_ids = {iid for v in contents.values() for iid in v}

    def facets(rec, sel=lambda g: True, ghost=False):
        op = ' fill-opacity="0.38" stroke-opacity="0.38"' if ghost else ""
        for g in sorted([g for g in rec["g"] if sel(g)], key=lambda g: g[1]):
            body.append(f'<path d="{path(g[2])}" fill="{g[3]}" stroke="{g[3]}" stroke-width="0.2"{op} '
                        f'stroke-linejoin="round" fill-rule="evenodd"/>')

    def outline(rec):
        if rec["sil"] is not None:
            body.append(f'<path d="{path(rec["sil"])}" fill="none" stroke="{PALETTE["ink"]}" stroke-width="0.7" '
                        f'stroke-linejoin="round" fill-rule="evenodd"/>')

    for iid, rec in sorted(by_item.items(), key=lambda kv: kv[1]["pd"]):   # back to front
        if iid in inside_ids:
            continue
        if iid in contents:
            # instructional convention: draw the whole container, then its contents on top, so the
            # child sees what is in the pan (a ghosted front wall was tried and read as muddy)
            thr = float("inf")
            facets(rec, lambda g: g[1] <= thr)
            outline(rec)
            for cid in sorted(contents[iid], key=lambda c: by_item[c]["pd"] if c in by_item else 0):
                if cid in by_item:
                    facets(by_item[cid]); outline(by_item[cid])
            facets(rec, lambda g: g[1] > thr, ghost=True)   # see-through front wall (instructional x-ray)
        else:
            facets(rec); outline(rec)
    rel = os.path.relpath(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ASSETS_REL),
                          os.path.dirname(os.path.abspath(out_path)))
    for a in arrows:   # (world_from, world_to)
        p0 = tx((np.array(a[0]) @ R.T)[:2]); p1 = tx((np.array(a[1]) @ R.T)[:2])
        ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
        ln = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        aw = max(6.0, max(width_mm, h_mm) * 0.06)
        body.append(f'<use href="{rel}#arrow" x="0" y="{-aw / 2:.2f}" width="{ln:.2f}" height="{aw:.2f}" preserveAspectRatio="none" '
                    f'transform="translate({p0[0]:.2f},{p0[1]:.2f}) rotate({ang:.1f})"/>')
    for c in callouts:   # (X, Y, Z, n)
        p = tx((np.array(c[:3]) @ R.T)[:2])
        cs = max(9.0, max(width_mm, h_mm) * 0.12)
        body.append(f'<use href="{rel}#callout-{c[3]}" x="{p[0] - cs / 2:.2f}" y="{p[1] - cs / 2:.2f}" width="{cs:.2f}" height="{cs:.2f}"/>')
    for (X, Y, Z, sid, frac, rot, flip) in marks:
        p = tx((np.array([X, Y, Z]) @ R.T)[:2])
        sz = max(width_mm, h_mm) * frac
        fl = " scale(-1,1)" if flip else ""
        body.append(f'<g transform="translate({p[0]:.2f},{p[1]:.2f}) rotate({rot}){fl}"><use href="{rel}#{sid}" '
                    f'x="{-sz / 2:.2f}" y="{-sz / 2:.2f}" width="{sz:.2f}" height="{sz:.2f}"/></g>')
    for (X, Y, Z, text) in labels:
        p = tx((np.array([X, Y, Z]) @ R.T)[:2])
        body.append(f'<text x="{p[0]:.2f}" y="{p[1]:.2f}" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
                    f'font-size="4.2" font-weight="700" fill="{PALETTE["ink"]}">{text}</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width_mm:.1f} {h_mm:.1f}" '
           f'width="{width_mm:.1f}mm" height="{h_mm:.1f}mm">' + "".join(body) + extra_svg + "</svg>")
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    open(out_path, "w").write(svg)
    return out_path
