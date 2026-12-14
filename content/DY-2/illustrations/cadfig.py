#!/usr/bin/env python3
"""DY-2 figure helpers. Every printed part is the CAD solid of experiments/DY-2/cad/dy_2.py, placed by the CAD's own
posing: dy_2.posed(which) (spin frame: the spindle's tip at z = 0, the top's underside at TIP_OUT = 8 mm) and
dy_2.starter_posed() (the fork round the spindle just above the winding line). Named points (bore, letters, tip, depth
groove, tape mark, winding line, arrow, size letter, fork slot) come from cad/features.json.

Spin frame (mm): spindle axis x = y = 0, the D-flat of the spindle and of the bore towards +x, the reader at -y.
Shading and outlines follow tools/figure.py (flat facets, Ink silhouette); the projected facets are kept as geometry so
a figure can be cropped, scaled to an exact cell size and given arrows at CAD features (pattern of content/MS-2).
The spindle is drawn in three pieces (below the top, inside it, above it), so the top hides the part in its bore.
"""
import html
import json
import math
import os
import pickle
import sys

import numpy as np
from shapely.geometry import Polygon as SPoly
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "DY-2", "cad")
TMP = os.path.join(ROOT, "scratch", "DY-2", "s3-r6-DY-2", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import figure as FG  # noqa: E402

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
CARD = "#d9b98c"          # the cardboard box lid
CARD_D = "#b8935f"
TABLE = "#e6e9ed"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9                 # 11.06 pt at print size
PT = 72 / 25.4
COLOUR = {"top_a": SKY, "top_b": CORAL, "spindle": SUN, "starter": LEAF}
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CAD, "features.json")))}


def feat(part, name):
    return np.array(FEAT[(part, name)]["xyz"], float)


_MESH = None


def meshes():
    """{name: (V, F)} in the spin frame: top_a / top_b at their posed height (underside at 8 mm), the spindle in three
    pieces (spindle_low: tip to 8 mm; spindle_in_a / spindle_in_b: inside each top; spindle_hi_a / spindle_hi_b: above
    each top's face), the whole spindle (spindle), the starter posed round the spindle, and the tops alone on the table
    (top_a_flat / top_b_flat: underside at z = 0)."""
    global _MESH
    if _MESH is not None:
        return _MESH
    src = os.path.join(CAD, "dy_2.py")
    cache = os.path.join(TMP, "meshes.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(src):
        _MESH = pickle.load(open(cache, "rb"))
        return _MESH
    import dy_2 as D
    from build123d import Box, Pos
    out = {}
    for w in ("A", "B"):
        t, s = D.posed(w)
        k = w.lower()
        out[f"top_{k}"] = FG.tess(t)
        out[f"top_{k}_flat"] = FG.tess(D.top(w))
        out[f"top_{k}_cut"] = FG.tess(D.top(w) - Pos(0, -50, 0) * Box(140, 100, 100))     # front half cut away: the section
        ztop = D.body_top_z(w)
        out[f"spindle_hi_{k}"] = FG.tess(s - Pos(0, 0, ztop - 100) * Box(60, 60, 200))
        out[f"spindle_in_{k}"] = FG.tess(s - Pos(0, 0, ztop + 100) * Box(60, 60, 200) - Pos(0, 0, D.TIP_OUT - 100) * Box(60, 60, 200))
    s = D.spindle_spin("M")
    out["spindle"] = FG.tess(s)
    out["spindle_low"] = FG.tess(s - Pos(0, 0, D.TIP_OUT + 100) * Box(60, 60, 200))
    out["starter"] = FG.tess(D.starter_posed())
    out["starter_flat"] = FG.tess(D.starter())
    out["_info"] = dict(tip_out=D.TIP_OUT, wind_z=D.WIND_LINE_Z, top_d=D.TOP_D, ztop_a=D.body_top_z("A"),
                        ztop_b=D.body_top_z("B"), r=D.SPINDLE_D["M"] / 2, flat_r=D.SPINDLE_FLAT_R, fork_z=D.WIND_LINE_Z + D.GROOVE_D + 1.0,
                        st_t=D.ST_T, slot_x=D.slot_bottom_x(), hub_r=D.HUB_A_D / 2, ring_ri=D.RING_B_ID / 2,
                        hub_h=D.HUB_A_H, ring_h=D.RING_B_H, web_a=D.WEB_A_T, web_b=D.WEB_B_T, boss_r=D.BOSS_B_D / 2,
                        tape_z=D.TAPE_MARK_Z, arrow_z=D.ARROW_Z, size_z=D.SIZE_Z, L=D.SPINDLE_L)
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
        self.rot_z, self.layer, self.rot = rot_z, layer, rot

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


def top_on_spindle(which, dx=0.0, dy=0.0, rot_z=0.0, lift=0.0, spindle=True):
    """a top on its spindle, as the CAD poses it (dy_2.posed): drawn spindle-below, top, spindle-above.
    lift: the spindle lifted along its axis (before it is pushed home)."""
    k = which.lower()
    it = []
    if spindle:
        it.append(Item("spindle", mesh="spindle_low", dx=dx, dy=dy, dz=lift, rot_z=rot_z, layer=0))
    it.append(Item(f"top_{k}", dx=dx, dy=dy, rot_z=rot_z, layer=1))
    if spindle:
        it.append(Item("spindle", mesh=f"spindle_hi_{k}", dx=dx, dy=dy, dz=lift, rot_z=rot_z, layer=2))
    return it


# ---------------------------------------------------------------- projection
def camera(view):
    if isinstance(view, tuple):          # (elevation deg, azimuth deg): from the front (-y), turned by azimuth
        el, az = view
        return FG._rx(-(90 - el)) @ FG._rz(-az)
    return FG.camera(view)


LIGHT = np.array([-0.35, 0.55, 0.76]) / np.linalg.norm([-0.35, 0.55, 0.76])


class Proj:
    def __init__(self, items, view):
        self.R = camera(view)
        self.recs = []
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
            groups = {}
            for i, kk in enumerate(map(tuple, np.round(n * 12).astype(int))):
                flat = abs(wn[i][2]) > 0.95          # a flat face: one group per height, outlined (hub top vs web)
                groups.setdefault(kk + ((round(float(wtri[i][:, 2].mean()), 1),) if flat else (None,)), []).append(i)
            facets = []
            for kk, idx in groups.items():
                ps = [SPoly(t[:, :2]).buffer(0.02) for t in tri[idx] if SPoly(t[:, :2]).area > 1e-6]
                if not ps:
                    continue
                u = unary_union(ps).buffer(-0.02)
                nk = np.array(kk[:3], float)
                nk /= max(np.linalg.norm(nk), 1e-9)
                facets.append((float(tri[idx][:, :, 2].mean()), u, FG._shade(it.colour, max(0.0, float(nk @ LIGHT))), kk[3] is not None))
            sil = unary_union([f[1].buffer(0.05) for f in facets]).buffer(-0.05) if facets else None
            self.recs.append({"it": it, "depth": float(Cc[:, 2].mean()), "facets": facets, "sil": sil})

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

    def _part(self, r, lw, o):
        op = ' fill-opacity="0.35" stroke-opacity="0.4"' if r["it"].ghost else ""
        for dep, u, col, flat in sorted(r["facets"], key=lambda f: f[0]):
            o.append(f'<path d="{self.d(u)}" fill="{col}" stroke="{col}" stroke-width="0.12" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
            if flat and u.area * self.s * self.s > 4.0:
                o.append(f'<path d="{self.d(u)}" fill="none" stroke="{INK}" stroke-width="{lw * 0.55:.2f}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
        if r["sil"] is not None and not r["sil"].is_empty:
            o.append(f'<path d="{self.d(r["sil"])}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')

    def draw(self, lw=0.3):
        """by layer (spindle below the top, the top, the spindle above it, the starter), then by depth"""
        o = []
        for r in sorted(self.P.recs, key=lambda r: (r["it"].layer, r["depth"])):
            self._part(r, lw, o)
        return "".join(o)

    def sil(self):
        return unary_union([r["sil"] for r in self.P.recs if r["sil"] is not None])


def auto_region(proj, pad=0.04, only=None):
    sils = [r["sil"] for r in proj.recs if r["sil"] is not None and (only is None or r["it"].name in only)]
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


def lid(F, cx=0.0, cy=0.0, half=95.0, z=0.0, rim=12.0):
    """the cardboard box lid on the table, open side up (30 cm across in life; drawn as a cut-out corner region)"""
    def poly(pts, fill, sw=0.35):
        q = [F.w(p) for p in pts]
        return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)} Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
    x0, x1, y0, y1 = cx - half, cx + half, cy - half, cy + half
    o = poly([(x0, y1, z), (x1, y1, z), (x1, y1, z + rim), (x0, y1, z + rim)], CARD_D)      # back wall (inside face)
    o += poly([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], CARD)                    # floor of the lid
    return o


def lid_front(F, cx=0.0, cy=0.0, half=95.0, z=0.0, rim=12.0):
    q = [F.w(p) for p in [(cx - half, cy - half, z), (cx + half, cy - half, z), (cx + half, cy - half, z + rim), (cx - half, cy - half, z + rim)]]
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)} Z" fill="{CARD}" fill-opacity="0.0" stroke="{INK}" stroke-width="0.35"/>'


def spindle_marks(F, dx=0.0, dy=0.0, lift=0.0, letters=True, which=None, size=None):
    """the spindle's cut marks at their CAD heights (features.json): the depth groove and the winding line as rings
    round the spindle; T, the winding arrow and M on the flat (+x). Only what is above the top's face shows."""
    i = info()
    r = i["r"]
    o = []
    ztop = {"A": i["ztop_a"], "B": i["ztop_b"]}.get(which, -1)
    lw = max(0.25, F.s * 0.55)
    for nm in ("depth_groove", "winding_line"):
        z = feat("spindle", nm)[2] - (0.6 if nm == "depth_groove" else 0.0) + lift
        if which and (i["tip_out"] < z < ztop):
            continue
        pts = [F.w((dx + r * math.cos(a), dy + r * math.sin(a), z)) for a in np.linspace(math.pi, 2 * math.pi, 19)]
        o.append(f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{INK}" stroke-width="{lw:.2f}"/>')
    return "".join(o)
