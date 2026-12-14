#!/usr/bin/env python3
"""BI-4 figure helpers (stage 3, s3-r7b-BI-4). Every printed part is the CAD solid of experiments/BI-4/cad/bi_4.py,
read from its exported meshes (cad/out/heart_cup.stl, ear_cup.stl, the same solids as heart_cup() and ear_cup()) in
part coordinates (features.json: z = 0 flat back with the tube socket, z = 24 rim, +z towards the chest or the ear).

Hidden surfaces: every front-facing triangle is kept only if a ray from its centre towards the eye hits nothing
(trimesh ray test over all parts in the picture), so a wall behind the hollow or behind another part is never drawn
over a nearer face. Visible triangles are merged by part and shade (shapely) and painted back to front; the part's
silhouette gets an ink outline. Text, arrows and the hand helper are the 2D helpers of content/BI-2/illustrations/cadfig.py.
"""
import html
import json
import math
import os
import pickle

import numpy as np
import shapely
import trimesh
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "BI-4", "cad")
TMP = os.path.join(ROOT, "scratch", "BI-4", "s3-r7b-BI-4", "fig_tmp")
os.makedirs(TMP, exist_ok=True)

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9                 # 11.06 pt at print size
PT = 72 / 25.4
HEARTC = "#f08c7a"        # heart cup (any PLA colour; drawn coral-pink, always named by a word too)
EARC = "#8fc3e8"          # ear cup (drawn sky blue, always named by a word too)
TUBEC = "#e9eef2"         # clear tube
COLOUR = {"heart_cup": HEARTC, "ear_cup": EARC}
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CAD, "features.json")))}
ORACLE = json.load(open(os.path.join(CAD, "oracle.json")))


def feat(part, name):
    return np.array(FEAT[(part, name)]["xyz"], float)


_MESH = None


def meshes():
    global _MESH
    if _MESH is None:
        _MESH = {}
        for n in ("heart_cup", "ear_cup"):
            m = trimesh.load(os.path.join(CAD, "out", n + ".stl"))
            _MESH[n] = (np.asarray(m.vertices, float), np.asarray(m.faces, int))
    return _MESH


def rot(axis, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
                     "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis], float)


class Item:
    """a CAD part placed in the world: rotations (applied in order) then a translation"""
    def __init__(self, name, rots=(), at=(0, 0, 0), colour=None):
        self.name, self.at, self.colour = name, np.array(at, float), colour or COLOUR[name]
        M = np.eye(3)
        for ax, d in rots:
            M = rot(ax, d) @ M
        self.M = M

    def pt(self, xyz):
        return np.array(xyz, float) @ self.M.T + self.at

    def dir(self, v):
        return np.array(v, float) @ self.M.T

    def world(self):
        V, Fc = meshes()[self.name]
        return V @ self.M.T + self.at, Fc


def camera(view):
    el, az = view
    rx = rot("x", -(90 - el))
    rz = rot("z", -az)
    return rx @ rz


def _shade(colour, k):
    c = colour.lstrip("#")
    rgb = np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float) * (0.62 + 0.38 * k)
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, x))) for x in rgb)


LIGHT = np.array([-0.35, 0.55, 0.76]) / np.linalg.norm([-0.35, 0.55, 0.76])


class Proj:
    def __init__(self, items, view):
        self.R = camera(view)
        key = repr([(it.name, it.M.round(5).tolist(), it.at.round(4).tolist()) for it in items]) + repr(view)
        import hashlib
        cache = os.path.join(TMP, hashlib.sha1(key.encode()).hexdigest()[:16] + ".pkl")
        eye = self.R.T @ np.array([0.0, 0.0, 1.0])
        if os.path.exists(cache) and os.path.getmtime(cache) > max(os.path.getmtime(os.path.join(CAD, "out", n + ".stl")) for n in ("heart_cup", "ear_cup")):
            vis = pickle.load(open(cache, "rb"))
        else:
            Ws, Fs, off = [], [], 0
            for it in items:
                W, Fc = it.world()
                Ws.append(W)
                Fs.append(Fc + off)
                off += len(W)
            big = trimesh.Trimesh(np.vstack(Ws), np.vstack(Fs), process=False)
            vis = []
            for it in items:
                W, Fc = it.world()
                m = trimesh.Trimesh(W, Fc, process=False)
                fr = m.face_normals @ eye > 1e-3
                c = m.triangles_center[fr] + eye * 2e-3
                hit = big.ray.intersects_any(c, np.tile(eye, (len(c), 1)))
                idx = np.nonzero(fr)[0][~hit]
                vis.append(idx)
            pickle.dump(vis, open(cache, "wb"))
        self.recs = []
        for it, idx in zip(items, vis):
            W, Fc = it.world()
            m = trimesh.Trimesh(W, Fc, process=False)
            nrm = m.face_normals[idx]
            Cc = W @ self.R.T
            tri = Cc[Fc[idx]]
            k = np.clip(nrm @ LIGHT, 0, 1)
            lev = np.round(k * 7) / 7
            groups = {}
            for i, l in enumerate(lev):
                groups.setdefault(float(l), []).append(i)
            facets = []
            for l, ii in groups.items():
                arr = tri[ii][:, :, :2]
                ps = shapely.polygons(np.concatenate([arr, arr[:, :1]], axis=1))
                ps = ps[shapely.area(ps) > 1e-7]
                if not len(ps):
                    continue
                u = shapely.union_all(shapely.buffer(ps, 0.03, quad_segs=1)).buffer(-0.03, quad_segs=1)
                facets.append((float(tri[ii][:, :, 2].mean()), u, _shade(it.colour, l)))
            sil = unary_union([f[1].buffer(0.06, quad_segs=2) for f in facets]).buffer(-0.06, quad_segs=2) if facets else None
            if sil is not None:   # the outline is the outer edge only: no ink inside the part
                sil = unary_union([SPoly(g.exterior) for g in getattr(sil, "geoms", [sil]) if hasattr(g, "exterior") and g.area > 0.5])
            # crease lines: an edge between two faces more than 40 degrees apart, at least one of them visible
            vset = np.zeros(len(Fc), bool)
            vset[idx] = True
            adj, ang = m.face_adjacency, m.face_adjacency_angles
            ed = m.face_adjacency_edges
            keep = (ang > math.radians(40)) & (vset[adj[:, 0]] | vset[adj[:, 1]])
            # an edge on the silhouette is drawn by the outline; an edge whose faces both face away is hidden
            fn = m.face_normals @ eye
            keep &= (fn[adj[:, 0]] > 1e-3) & (fn[adj[:, 1]] > 1e-3)
            creases = Cc[ed[keep]][:, :, :2]
            base = _shade(it.colour, 0.6)
            self.recs.append({"it": it, "depth": float(Cc[:, 2].mean()), "facets": facets, "sil": sil, "creases": creases, "base": base})

    def p(self, xyz):
        c = np.array(xyz, float) @ self.R.T
        return float(c[0]), float(c[1])

    def depth(self, xyz):
        return float((np.array(xyz, float) @ self.R.T)[2])


class Frame:
    def __init__(self, proj, region, box):
        self.P = proj
        x0, y0, x1, y1 = region
        bx, by, bw, bh = box
        self.s = min(bw / (x1 - x0), bh / (y1 - y0))
        ww, hh = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.ox = bx + (bw - ww) / 2
        self.oy = by + (bh - hh) / 2 + hh
        self.x0, self.y0 = x0, y0
        self.box = box

    def f(self, x, y):
        return self.ox + self.s * (x - self.x0), self.oy - self.s * (y - self.y0)

    def w(self, xyz):
        return self.f(*self.P.p(xyz))

    def d(self, poly):
        out = []
        for g in getattr(poly, "geoms", [poly]):
            if g.is_empty or not hasattr(g, "exterior"):
                continue
            for ring in [g.exterior] + list(g.interiors):
                out.append("M" + " L".join("%.2f,%.2f" % self.f(x, y) for x, y in ring.coords) + " Z")
        return " ".join(out)

    def part(self, r, lw=0.3):
        o = []
        if r["sil"] is not None and not r["sil"].is_empty:
            o.append(f'<path d="{self.d(r["sil"])}" fill="{r["base"]}" stroke="none" fill-rule="evenodd"/>')
        for dep, u, col in sorted(r["facets"], key=lambda f: f[0]):
            o.append(f'<path d="{self.d(u)}" fill="{col}" stroke="{col}" stroke-width="0.12" stroke-linejoin="round" fill-rule="evenodd"/>')
        if len(r["creases"]):
            segs = " ".join("M%.2f,%.2f L%.2f,%.2f" % (self.f(*a) + self.f(*b)) for a, b in r["creases"])
            o.append(f'<path d="{segs}" fill="none" stroke="{INK}" stroke-width="{lw * 0.5:.2f}" stroke-linecap="round" stroke-opacity="0.8"/>')
        if r["sil"] is not None and not r["sil"].is_empty:
            o.append(f'<path d="{self.d(r["sil"])}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"/>')
        return "".join(o)

    def draw(self, lw=0.3, between=None):
        """parts back to front; between(name) may return SVG drawn right before that part (a tube behind it)"""
        o = []
        for r in sorted(self.P.recs, key=lambda r: r["depth"]):
            if between:
                o.append(between(r["it"].name) or "")
            o.append(self.part(r, lw))
        return "".join(o)


def auto_region(proj, pad=0.04, extra=()):
    sils = [r["sil"] for r in proj.recs if r["sil"] is not None]
    x0, y0, x1, y1 = unary_union(sils).bounds
    for x, y in extra:
        x0, y0, x1, y1 = min(x0, x), min(y0, y), max(x1, x), max(y1, y)
    px, py = (x1 - x0) * pad, (y1 - y0) * pad
    return (x0 - px, y0 - py, x1 + px, y1 + py)


def frame(items, view, box, region=None, pad=0.04, extra=()):
    P = Proj(items, view)
    return Frame(P, region or auto_region(P, pad=pad, extra=[P.p(e) for e in extra]), box)


# ---------------------------------------------------------------- the tube (household item: a soft tube, drawn as a band)
def tube_path(pts, od_mm, colour=TUBEC, cap=True):
    """a soft tube through the 2D points (figure mm), od_mm wide on the page"""
    d = "M" + " ".join(("%.2f,%.2f" % p) if i == 0 else ("L%.2f,%.2f" % p) for i, p in enumerate(pts))
    if len(pts) > 2:
        d = smooth_d(pts)
    lc = "round" if cap else "butt"
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{od_mm + 0.5:.2f}" stroke-linecap="{lc}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{od_mm - 0.1:.2f}" stroke-linecap="{lc}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{od_mm * 0.22:.2f}" stroke-linecap="{lc}" stroke-opacity="0.8"/>')


def smooth_d(pts):
    """a smooth path through pts (Catmull-Rom as cubic Beziers)"""
    P = [np.array(p, float) for p in pts]
    d = "M%.2f,%.2f" % tuple(P[0])
    for i in range(len(P) - 1):
        p0 = P[i - 1] if i > 0 else P[i]
        p1, p2 = P[i], P[i + 1]
        p3 = P[i + 2] if i + 2 < len(P) else P[i + 1]
        c1 = p1 + (p2 - p0) / 6
        c2 = p2 - (p3 - p1) / 6
        d += " C%.2f,%.2f %.2f,%.2f %.2f,%.2f" % (c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    return d


# ---------------------------------------------------------------- 2D helpers (figure mm)
def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{html.escape(s)}</text>')


def arrow(x0, y0, x1, y1, w=0.8, hs=2.4, colour=INK, halo=True):
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs * 0.6:.2f},{by + ux * hs * 0.6:.2f} L{bx + uy * hs * 0.6:.2f},{by - ux * hs * 0.6:.2f} Z"
    o = ""
    if halo:
        o += (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
              f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round"/>')
    return o + (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
                f'<path d="{head}" fill="{colour}"/>')


def hand(cx, cy, s=1.0, ang=0.0, press=False):
    """the hand helper (CH-1 / MS-2 / BI-2 drawing): seen from above, cut at the wrist, centred on its grip point"""
    o = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.42 / s:.3f}" stroke-linejoin="round">']
    o.append(f'<path d="M3.5,-3.4 L10.5,-3.0 L10.5,3.0 L3.5,3.4 Z" fill="{SKIN}"/>')
    o.append(f'<path d="M10.5,-3.0 L10.5,3.0" stroke-width="{0.7 / s:.3f}"/>')
    o.append(f'<ellipse cx="2.2" cy="0" rx="4.6" ry="4.3" fill="{SKIN}"/>')
    if press:
        for dy, L in [(-3.2, 5.4), (-1.1, 6.2), (1.1, 6.0), (3.1, 5.0)]:
            o.append(f'<rect x="{-2.0 - L:.2f}" y="{dy - 0.95:.2f}" width="{L + 1.2:.2f}" height="1.9" rx="0.95" fill="{SKIN}"/>')
    else:
        o.append(f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
        o.append(f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
    o.append("</g>")
    return "".join(o)


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def ring(Fr, it, r, z, lw=0.25, colour=INK, n=96):
    """a circle of the part (part coordinates: radius r round the axis, height z) drawn as a thin ink line: the edge of a
    rounded rim, which has no crease for the outline pass to find"""
    pts = [Fr.w(it.pt([r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z])) for i in range(n + 1)]
    return (f'<path d="M' + " L".join("%.2f,%.2f" % p for p in pts) + f'" fill="none" stroke="{colour}" stroke-width="{lw:.2f}" stroke-opacity="0.75"/>')
