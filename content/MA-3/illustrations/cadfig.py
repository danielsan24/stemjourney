#!/usr/bin/env python3
"""MA-3 figure helpers (stage 3, s3-r9-MA-3). Parts are the CAD solids of experiments/MA-3/cad/ma_3.py posed by its own
functions (board(), guard(), foot_use(side, foot()), pointer_use(pointer())), then carried from the board frame (x across,
y up the board, z out of the face towards the guard) into the use frame of these figures: z up from the table, x across
the board (bin 1 left, bin 8 right), -y towards the child (the guard side). World = (x, -z, y + FOOT_FLOOR): a pure
rotation, so every feature of features.json maps by the same function bw(). Projection, shading, outlines, text, arrow,
hand and zoom are the helpers of content/PL-1/illustrations/cadfig.py (from CH-2), unchanged.
"""
import html
import json
import math
import os
import pickle
import sys

import numpy as np
import shapely
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "MA-3", "cad")
TMP = os.path.join(ROOT, "scratch", "MA-3", "s3-r9-MA-3", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import figure as FG  # noqa: E402

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
FLOOR = "#e6e9ed"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9                 # 11.06 pt at print size
PT = 72 / 25.4
COLOUR = {"board": "#f3f1ea", "guard": "#dfe8f1", "foot": "#e8dcc6", "pointer": "#f6e7c4", "panel": "#eef6fb"}
SMOOTH = ()
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CAD, "features.json")))}
FOOT_FLOOR = 5.0


def bw(xyz):
    """board frame -> world (use frame)"""
    x, y, z = xyz
    return np.array([x, -z, y + FOOT_FLOOR], float)


def feat(part, name):
    return bw(FEAT[(part, name)]["xyz"])


_MESH = None


def meshes():
    """{name: (V, F)} in the use frame: board, guard, foot_l, foot_r, pointer (hanging on its peg)."""
    global _MESH
    if _MESH is not None:
        return _MESH
    src = os.path.join(CAD, "ma_3.py")
    cache = os.path.join(TMP, "meshes.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(src):
        _MESH = pickle.load(open(cache, "rb"))
        return _MESH
    import ma_3 as D
    assert abs(D.FOOT_FLOOR - FOOT_FLOOR) < 1e-9
    R = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    sh = np.array([0, 0, FOOT_FLOOR])
    out = {}
    for k, s in (("board", D.board()), ("guard", D.guard()), ("foot_l", D.foot_use(-1, D.foot())), ("foot_r", D.foot_use(1, D.foot())),
                 ("pointer", D.pointer_use(D.pointer()))):
        V, Fc = FG.tess(s, tol=0.05)
        out[k] = (V @ R.T + sh, Fc)
    out["_info"] = {k: getattr(D, k) for k in ("BOARD_W", "BOARD_L", "BOARD_T", "XI", "P", "ROWS", "BINS", "BOT_H", "BIN_H",
                                                "Y_DIV_TOP", "Y_GATE", "PEG_X", "PEG_Y", "GUARD_Y0", "PANEL_NOM", "GUARD_T",
                                                "PIN_D", "ROW_DY", "TIP_L", "FOOT_X", "FOOT_Z", "FOOT_H", "MARK_D", "Y_ROOF",
                                                "ROOF_FLAT", "Y_ARM_END", "ARM_X")}
    out["_info"]["Y_ROW"] = dict(D.Y_ROW)
    out["_info"]["pins"] = list(D.pins())
    pickle.dump(out, open(cache, "wb"))
    _MESH = out
    return out


def info():
    return meshes()["_info"]


class Item:
    def __init__(self, name, mesh=None, dx=0.0, dy=0.0, dz=0.0, colour=None, ghost=False, rot_z=0.0, layer=0, rot=(), cut=None):
        """cut: None (all of it), "face" (only the cut face at y = 0 of a *_cut mesh), "back" (all but the cut face)"""
        self.name, self.mesh, self.dx, self.dy, self.dz, self.ghost, self.cut = name, mesh or name, dx, dy, dz, ghost, cut
        self.colour = colour or COLOUR.get(name.split(":")[0], SUN)
        self.rot_z, self.rot = rot_z, rot
        self.layer = layer

    def M(self):
        """the item's rotation (rot: [(axis, deg), ...] applied in order, then rot_z)"""
        Rm = np.eye(3)
        for ax, deg in list(self.rot) + ([("z", self.rot_z)] if self.rot_z else []):
            a = math.radians(deg)
            c, s_ = math.cos(a), math.sin(a)
            r = {"x": [[1, 0, 0], [0, c, -s_], [0, s_, c]], "y": [[c, 0, s_], [0, 1, 0], [-s_, 0, c]],
                 "z": [[c, -s_, 0], [s_, c, 0], [0, 0, 1]]}[ax]
            Rm = np.array(r) @ Rm
        return Rm

    def pt(self, xyz):
        """a point of the part's own frame (features.json) in the world, as this item places it"""
        return tuple(np.array(xyz, float) @ self.M().T + np.array([self.dx, self.dy, self.dz]))

    def world(self):
        V, Fc = meshes()[self.mesh]
        W = V.copy() @ self.M().T
        return W + np.array([self.dx, self.dy, self.dz]), Fc


# ---------------------------------------------------------------- projection
def camera(view):
    if isinstance(view, tuple):          # (elevation deg, azimuth deg): from the front (-y), turned by azimuth
        el, az = view
        return FG._rx(-(90 - el)) @ FG._rz(-az)
    return FG.camera(view)


LIGHT = np.array([-0.35, 0.55, 0.76]) / np.linalg.norm([-0.35, 0.55, 0.76])


MARKC = "#565d66"         # the floor of a cut mark (ticks, numbers, arrow, symbol): drawn dark, so the mark can be read


def _shade(colour, k):
    rgb = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(max(0, min(255, c * (0.80 + 0.20 * k)))) for c in rgb)


def _is_mark(mesh, wn, w0):
    """the floor of a mark cut 0.6 mm deep (ma_3.py MARK_D) in a face towards the child (-y): bin numbers on the board,
    middle mark, side lines and up arrow on the guard"""
    I = meshes()["_info"]
    m = mesh.split(":")[0]
    if wn[1] > -0.99:
        return False
    if m == "board":
        return abs(w0[1] + (I["BOARD_T"] - I["MARK_D"])) < 0.05
    if m == "guard":
        return abs(w0[1] + (I["BOARD_T"] + I["PANEL_NOM"] + I["GUARD_T"] - I["MARK_D"])) < 0.05
    return False


def _clean(u):
    """valid polygons only, on a 0.0001 mm grid"""
    u = shapely.set_precision(shapely.make_valid(u), 1e-4)
    if u.geom_type == "GeometryCollection":
        u = unary_union([g for g in u.geoms if g.geom_type in ("Polygon", "MultiPolygon")])
    return u


class Proj:
    def __init__(self, items, view):
        self.R = camera(view)
        self.recs, self._vis = [], {}
        for it in items:
            W, Fc = it.world()
            Cc = W @ self.R.T
            tri = Cc[Fc]
            wtri = W[Fc]
            wn = np.cross(wtri[:, 1] - wtri[:, 0], wtri[:, 2] - wtri[:, 0])
            n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            nn = np.linalg.norm(n, axis=1)
            keep = nn > 1e-9
            tri, n, wtri, wn = tri[keep], n[keep] / nn[keep][:, None], wtri[keep], wn[keep] / nn[keep][:, None]
            fr = n[:, 2] > 1e-3
            if getattr(it, "cut", None):
                onc = (wn[:, 1] < -0.99) & (np.abs(wtri[:, :, 1]).max(axis=1) < 0.05)
                fr = fr & (onc if it.cut == "face" else ~onc)
            tri, n, wtri, wn = tri[fr], n[fr], wtri[fr], wn[fr]
            # planar facets: one group per plane (normal and offset), so two parallel faces are never merged
            groups = {}
            for i, kk in enumerate(map(tuple, np.round(wn * 50).astype(int))):
                groups.setdefault(kk + (round(float(wn[i] @ wtri[i][0]), 1),), []).append(i)
            facets = []
            for kk, idx in groups.items():
                ps = [SPoly(t[:, :2]).buffer(0.004, join_style=2) for t in tri[idx] if SPoly(t[:, :2]).area > 1e-7]
                if not ps:
                    continue
                u = unary_union(ps).buffer(-0.004, join_style=2)
                u = _clean(u)
                if u.is_empty:
                    continue
                big = max(idx, key=lambda i: SPoly(tri[i][:, :2]).area)
                nk, p0 = n[big], tri[big][0]
                dark = _is_mark(it.mesh, wn[big], wtri[big][0] - np.array([it.dx, it.dy, it.dz])) if not (it.rot or it.rot_z) else False
                col = MARKC if dark else _shade(it.colour, max(0.0, float(nk @ LIGHT)))
                line = (not dark) and not u.buffer(-0.45).is_empty
                if it.name.split(":")[0] in SMOOTH:     # a turned part: no facet lines on its curved faces
                    line = False
                facets.append({"poly": u, "col": col, "plane": (nk, p0), "mark": dark, "item": len(self.recs), "line": line})
            sil = unary_union([f["poly"].buffer(0.05) for f in facets]).buffer(-0.05) if facets else None
            self.recs.append({"it": it, "depth": float(Cc[:, 2].mean()), "facets": facets, "sil": sil})

    def visible(self, idx):
        """[(facet, visible polygon)] of the records idx drawn together: every facet minus the facets in front of it.
        Two facets of real solids never cross, so one depth comparison per overlap decides which is in front."""
        key = tuple(sorted(idx))
        if key in self._vis:
            return self._vis[key]
        fs = [f for i in key for f in self.recs[i]["facets"]]
        tree = STRtree([f["poly"] for f in fs])

        def z(f, x, y):
            nk, p0 = f["plane"]
            return p0[2] - (nk[0] * (x - p0[0]) + nk[1] * (y - p0[1])) / nk[2]
        out = []
        for i, f in enumerate(fs):
            front = []
            for j in tree.query(f["poly"]):
                if j == i:
                    continue
                g = fs[j]
                ov = shapely.intersection(f["poly"], g["poly"], grid_size=1e-4)
                for c in getattr(ov, "geoms", [ov]):
                    if c.geom_type != "Polygon" or c.area < 1e-4:
                        continue
                    q = c.representative_point()
                    if z(g, q.x, q.y) > z(f, q.x, q.y) + 1e-3:
                        front.append(c)
            v = shapely.difference(f["poly"], unary_union(front).buffer(0.003), grid_size=1e-4) if front else f["poly"]
            if not v.is_empty and v.area > 1e-4:
                out.append((f, v))
        self._vis[key] = out
        return out

    def p(self, xyz):
        c = np.array(xyz, float) @ self.R.T
        return float(c[0]), float(c[1])

    def depth(self, xyz):
        return float((np.array(xyz, float) @ self.R.T)[2])


class Frame:
    """maps projected mm (y up) to figure mm (y down): fig = (ox + s (x - x0), oy - s (y - y0))"""

    def __init__(self, proj, region, box):
        self.P = proj
        x0, y0, x1, y1 = region
        bx, by, bw, bh = box
        self.s = min(bw / (x1 - x0), bh / (y1 - y0))
        ww, hh = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.ox = bx + (bw - ww) / 2
        self.oy = by + (bh - hh) / 2 + hh
        self.x0, self.y0 = x0, y0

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

    def paint(self, names=None, lw=0.3, layers=True):
        """the parts `names` (prefix before ':' is enough; None = all) with the hidden surfaces removed between all of them"""
        idx = [i for i, r in enumerate(self.P.recs) if names is None or r["it"].name in names or r["it"].name.split(":")[0] in names]
        vis = self.P.visible(idx)
        o = []
        for f, v in vis:
            o.append(f'<path d="{self.d(v)}" fill="{f["col"]}" stroke="{f["col"]}" stroke-width="0.08" stroke-linejoin="round" fill-rule="evenodd"/>')
        for f, v in vis:
            if f["line"] and f["poly"].area * self.s * self.s > 1.0:
                o.append(f'<path d="{self.d(v)}" fill="none" stroke="{INK}" stroke-width="{lw * 0.55:.2f}" stroke-linejoin="round" fill-rule="evenodd"/>')
        for i in idx:       # each part's outline, where it is not hidden by another part
            mine = [v for f, v in vis if f["item"] == i]
            if mine:
                u = unary_union([v.buffer(0.05) for v in mine]).buffer(-0.05)
                o.append(f'<path d="{self.d(u)}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"/>')
        return "".join(o)

    def draw(self, lw=0.3, only=None):
        return self.paint(only, lw)

    def sil(self):
        return unary_union([r["sil"] for r in self.P.recs if r["sil"] is not None])


def auto_region(proj, pad=0.04, only=None):
    sils = [r["sil"] for r in proj.recs if r["sil"] is not None and (only is None or r["it"].name in only or r["it"].name.split(":")[0] in only)]
    x0, y0, x1, y1 = unary_union(sils).bounds
    px, py = (x1 - x0) * pad, (y1 - y0) * pad
    return (x0 - px, y0 - py, x1 + px, y1 + py)


def frame(items, view, box, region=None, pad=0.04):
    P = Proj(items, view)
    return Frame(P, region or auto_region(P, pad=pad), box)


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


def arc_arrow(cx, cy, rx, ry, a0, a1, w=0.7, hs=2.2, colour=INK):
    """elliptical arc arrow (a curved turning arrow seen at a slant), angles in degrees, head at a1"""
    n = 36
    pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs * 0.7, y2 + uy * hs * 0.7)
    bx, by = tip[0] - ux * hs, tip[1] - uy * hs
    head = f"M{tip[0]:.2f},{tip[1]:.2f} L{bx - uy * hs * 0.6:.2f},{by + ux * hs * 0.6:.2f} L{bx + uy * hs * 0.6:.2f},{by - ux * hs * 0.6:.2f} Z"
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/><path d="{head}" fill="{colour}"/>')


def hand(cx, cy, s=1.0, ang=0.0, press=False):
    """THE hand helper of this booklet (MS-2's helper, same drawing): a hand seen from above, cut at the wrist, centred on
    its grip point; wrist along `ang` (deg, 0 = wrist to the right). s = 1 is about 14 mm long. press: fingers flat."""
    o = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.42 / s:.3f}" stroke-linejoin="round">']
    o.append(f'<path d="M3.5,-3.4 L10.5,-3.0 L10.5,3.0 L3.5,3.4 Z" fill="{SKIN}"/>')
    o.append(f'<path d="M10.5,-3.0 L10.5,3.0" stroke-width="{0.7 / s:.3f}"/>')
    o.append(f'<ellipse cx="2.2" cy="0" rx="4.6" ry="4.3" fill="{SKIN}"/>')
    if press:
        for dy, L in [(-3.2, 5.4), (-1.1, 6.2), (1.1, 6.0), (3.1, 5.0)]:
            o.append(f'<rect x="{-2.0 - L:.2f}" y="{dy - 0.95:.2f}" width="{L + 1.2:.2f}" height="1.9" rx="0.95" fill="{SKIN}"/>')
        o.append(f'<path d="M1.5,3.6 Q-1,6.8 -3.2,6.6" fill="none" stroke="{INK}" stroke-width="{2.1 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M1.5,3.6 Q-1,6.8 -3.2,6.6" fill="none" stroke="{SKIN}" stroke-width="{1.3 / s:.3f}" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
        o.append(f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
    o.append("</g>")
    return "".join(o)


def zoom(cx, cy, r, inner, src=None, uid="z"):
    o = ""
    if src:
        o += f'<line x1="{src[0]:.2f}" y1="{src[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>'
    return (o + f'<defs><clipPath id="{uid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath></defs>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{uid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.55"/>')


def badge(x, y, label, r=3.0, fill=SUN, size=LAB):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.4"/>'
            + text(x, y + size * 0.36, label, size=size, weight=800))


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')






def items(board=True, guard=True, feet=True, pointer=True, pointer_dz=0.0, pointer_dx=0.0):
    out = []
    if board:
        out.append(Item("board"))
    if guard:
        out.append(Item("guard"))
    if feet:
        out += [Item("foot_l", colour=COLOUR["foot"]), Item("foot_r", colour=COLOUR["foot"])]
    if pointer:
        out.append(Item("pointer", dz=pointer_dz, dx=pointer_dx))
    return out
