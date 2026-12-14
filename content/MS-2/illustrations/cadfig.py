#!/usr/bin/env python3
"""MS-2 figure helpers. Every printed part is the CAD solid (experiments/MS-2/cad/ms_2.py build()), placed by the CAD's own
posing: the tank and the scale are built in assembly coordinates; the float and the pointer by ms_2_checks.float_pose()
(float bottom at max(level - draft, inside-rib top), the pointer's foot in the float's pocket); the stopper by
ms_2.stopper_in(n); the big bottle as in ms_2_checks.bottle() (a 90 mm bottle lying ALONG the ribs, in their dip).
Named points (holes, jet windows, sockets, notches, rib marks, scale lines) come from cad/features.json.

Assembly frame (mm): tank axis x = y = 0, z = 0 at the middle of the holes, holes towards -x, bottle at +x, the reader
at -y. Shading and outlines follow tools/figure.py (flat facets, Ink silhouette); here the projected facets are kept as
geometry so a figure can be cropped, scaled to an exact cell size and given arrows at CAD features.
"""
import html
import json
import math
import os
import pickle
import sys

import numpy as np
from shapely.geometry import Polygon as SPoly, box as sbox
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "MS-2", "cad")
TMP = os.path.join(ROOT, "scratch", "MS-2", "fx-r5-MS-2-1", "fig_tmp")   # fixer fx-r5-MS-2-1: its own scratch (LESSONS 31)
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import figure as FG  # noqa: E402  (camera, tessellation, shading of tools/figure.py)

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
WATER = "#7fb3e6"
BOTTLE_C = "#cfe4f6"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
FLOOR = "#e6e9ed"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9          # 11.06 pt at print size
PT = 72 / 25.4     # pt per mm
COLOUR = {"tank": SKY, "scale": SUN, "float": CORAL, "pointer": PLUM, "stopper": LEAF, "bottle": BOTTLE_C}
FEAT = {f["feature"]: f for f in json.load(open(os.path.join(CAD, "features.json")))}


def feat(name):
    return np.array(FEAT[name]["xyz"], float)


# ---------------------------------------------------------------- CAD parts (built once, tessellated once, cached)
_MESH = None


def meshes():
    """{name: (V, F)} in the part's own build frame (tank, scale: assembly; float, pointer: bottom at z = 0;
    stopper_1 / stopper_2: seated in hole 1 / 2 by ms_2.stopper_in; bottle: lying on the ribs; tank_cut: the tank with
    its front half (y < 0) cut away, for the figures that show inside)"""
    global _MESH
    if _MESH is not None:
        return _MESH
    src = [os.path.join(CAD, f) for f in ("ms_2.py", "ms_2_checks.py")]
    cache = os.path.join(TMP, "meshes.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > max(map(os.path.getmtime, src)):
        _MESH = pickle.load(open(cache, "rb"))
        return _MESH
    import ms_2 as M
    import ms_2_checks as MC
    from build123d import Box, Pos, Rot, Cylinder, Cone
    parts, info = M.build()
    out = {k: FG.tess(v) for k, v in parts.items()}
    for n in (1, 2):
        out[f"stopper_{n}"] = FG.tess(M.stopper_in(n) - Pos(0, 0, M.BOSS_TOP - 50) * Box(400, 400, 100))   # seated: the pin is inside the bore
        out[f"stopper_free_{n}"] = FG.tess(M.stopper_in(n))
    out["tank_cut"] = FG.tess(parts["tank"] - Pos(0, -60, 80) * Box(140, 120, 200))
    # the big bottle (not printed): 90 mm wide, about 270 mm long, lying along the ribs (ms_2_checks.bottle, r = 45)
    r = 45.0
    zc = MC.bottle_z(r) + 0.05
    L = 200.0
    b = Pos(M.BOTTLE_X, 0, zc) * Rot(90, 0, 0) * Cylinder(r, L)
    b += Pos(M.BOTTLE_X, L / 2 + 15, zc) * Rot(-90, 0, 0) * Cone(r, 14, 30)
    b += Pos(M.BOTTLE_X, L / 2 + 36, zc) * Rot(-90, 0, 0) * Cylinder(13, 14)
    b += Pos(M.BOTTLE_X, -L / 2 - 6, zc) * Rot(90, 0, 0) * Cylinder(r - 3, 12)
    out["bottle"] = FG.tess(b)
    out["cap"] = FG.tess(Pos(M.BOTTLE_X, L / 2 + 46, zc) * Rot(-90, 0, 0) * Cylinder(15, 10))
    info = dict(info, slot_bottom=M.FLOAT_H - M.FLOAT_POCKET_DEPTH, irib_top=M.IRIB_TOP, float_h=M.FLOAT_H, bottle_z=zc)
    out["_info"] = info
    pickle.dump(out, open(cache, "wb"))
    _MESH = out
    return out


def info():
    return meshes()["_info"]


def float_bottom(level):
    """ms_2_checks.float_pose: the float floats at water level `level` (mm above the holes) or rests on the inside ribs"""
    i = info()
    return max(level - i["draft"], i["irib_top"])


def pointer_top(level):
    i = info()
    return float_bottom(level) + i["slot_bottom"] + i["pointer_len"]


class Item:
    def __init__(self, name, dz=0.0, dx=0.0, dy=0.0, colour=None, ghost=False, mesh=None, rot_x=0.0):
        self.name, self.dz, self.dx, self.dy, self.ghost = name, dz, dx, dy, ghost
        self.mesh = mesh or name
        self.colour = colour or COLOUR.get(name.split("_")[0], SUN)
        self.rot_x = rot_x

    def world(self):
        V, F = meshes()[self.mesh]
        W = V.copy()
        if self.rot_x:
            a = math.radians(self.rot_x)
            Rm = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
            W = W @ Rm.T
        return W + np.array([self.dx, self.dy, self.dz]), F


def assembly(level=None, stopper=None, bottle=True, scale=True, floatp=True, tank="tank", lift_scale=0.0,
             lift_float=0.0, dx_float=0.0):
    """the clock as the booklet shows it; level None = empty tank"""
    lv = -10.0 if level is None else level
    it = [Item("tank", mesh=tank, colour=SKY)]
    if floatp:
        zb = float_bottom(lv) + lift_float
        it.append(Item("float", dz=zb, dx=dx_float))
        it.append(Item("pointer", dz=zb + info()["slot_bottom"], dx=dx_float))
    if scale:
        it.append(Item("scale", dz=lift_scale))
    if stopper:
        it.append(Item(f"stopper_{stopper}", colour=LEAF))
    if bottle:
        it.append(Item("bottle", colour=BOTTLE_C))
        it.append(Item("cap", colour=CORAL))
    return it


# ---------------------------------------------------------------- projection
def camera(view):
    if isinstance(view, tuple):          # (elevation deg, azimuth deg): from the front (-y), turned by azimuth
        el, az = view
        return FG._rx(-(90 - el)) @ FG._rz(-az)
    return FG.camera(view)


LIGHT = np.array([-0.35, 0.55, 0.76]) / np.linalg.norm([-0.35, 0.55, 0.76])


class Proj:
    """the projected facets of a list of Items; 2D coordinates in mm (screen x right, screen y up)"""

    def __init__(self, items, view):
        self.R = camera(view)
        self.recs = []
        for it in items:
            W, F = it.world()
            C = W @ self.R.T
            tri = C[F]
            n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            nn = np.linalg.norm(n, axis=1)
            keep = nn > 1e-9
            tri, n = tri[keep], n[keep] / nn[keep][:, None]
            fr = n[:, 2] > 1e-3
            tri, n = tri[fr], n[fr]
            groups = {}
            for i, k in enumerate(map(tuple, np.round(n * 12).astype(int))):
                groups.setdefault(k, []).append(i)
            facets = []
            for k, idx in groups.items():
                ps = [SPoly(t[:, :2]).buffer(0.02) for t in tri[idx] if SPoly(t[:, :2]).area > 1e-6]
                if not ps:
                    continue
                u = unary_union(ps).buffer(-0.02)
                nk = np.array(k, float); nk /= max(np.linalg.norm(nk), 1e-9)
                facets.append((float(tri[idx][:, :, 2].mean()), u, FG._shade(it.colour, max(0.0, float(nk @ LIGHT)))))
            sil = unary_union([f[1].buffer(0.05) for f in facets]).buffer(-0.05) if facets else None
            self.recs.append({"it": it, "depth": float(C[:, 2].mean()), "facets": facets, "sil": sil})

    def p(self, xyz):
        c = np.array(xyz, float) @ self.R.T
        return float(c[0]), float(c[1])

    def bounds(self):
        b = unary_union([r["sil"] for r in self.recs if r["sil"] is not None]).bounds
        return b


class Frame:
    """maps projected mm (y up) to figure mm (y down) inside a figure: fig = (ox + s (x - x0), oy - s (y - y1))"""

    def __init__(self, proj, region, box, align="c"):
        """region = (x0, y0, x1, y1) in projected mm, fitted into box = (bx, by, bw, bh) in figure mm"""
        self.P = proj
        x0, y0, x1, y1 = region
        bx, by, bw, bh = box
        self.s = min(bw / (x1 - x0), bh / (y1 - y0))
        ww, hh = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.ox = bx + (bw - ww) / 2
        self.oy = by + (bh - hh) / 2 + hh if align == "c" else by + bh
        self.x0, self.y0 = x0, y0
        self.clip = box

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

    def _rec(self, name):
        return next((r for r in self.P.recs if r["it"].name == name), None)

    def _poly(self, pts3):
        from shapely.geometry import MultiPoint
        return MultiPoint([self.P.p(q) for q in pts3]).convex_hull

    def occluders(self):
        """projected regions that hide what is inside the tank: the tank's silhouette minus its open top (the rim's
        inside circle), and the scale's slot block (the pointer runs through it)"""
        import ms_2 as M
        t = self._rec("tank")
        occ = None
        if t is not None and t["sil"] is not None:
            ring = [(M.COLLAR_R * math.cos(a), M.COLLAR_R * math.sin(a), M.Z_RIM) for a in np.linspace(0, 2 * math.pi, 73)]
            occ = t["sil"].difference(self._poly(ring))
        sl = self._rec("scale")
        blk = None
        if sl is not None:
            bx = M.SLOT_W / 2 + M.SLOT_WALL
            y0, y1 = -M.SLOT_T / 2 - M.SLOT_WALL, M.BACK_Y
            z0, z1 = M.BRIDGE_Z, M.BRIDGE_Z + M.BRIDGE_H
            blk = self._poly([(x, y, z) for x in (-bx, bx) for y in (y0, y1) for z in (z0, z1)])
        return occ, blk

    def _part(self, r, lw, o, region=None):
        op = ' fill-opacity="0.35" stroke-opacity="0.4"' if r["it"].ghost else ""
        for dep, u, col in sorted(r["facets"], key=lambda f: f[0]):
            if region is not None:
                u = u.intersection(region)
                if u.is_empty:
                    continue
            o.append(f'<path d="{self.d(u)}" fill="{col}" stroke="{col}" stroke-width="0.12" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
        sil = r["sil"]
        if sil is not None and region is not None:
            sil = sil.intersection(region)
        if sil is not None and not sil.is_empty:
            o.append(f'<path d="{self.d(sil)}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')

    def draw(self, lw=0.35, skip=()):
        """the bottle by depth; then tank, float (hidden by the tank's wall), scale, pointer (hidden by the tank's wall
        and the scale's slot block), stopper, anything else"""
        o = []
        recs = [r for r in self.P.recs if r["it"].name not in skip]
        names = [r["it"].name for r in recs]
        occ, blk = self.occluders()
        U = sbox(-1e4, -1e4, 1e4, 1e4)
        reg_in = U.difference(occ) if occ is not None else None
        reg_ptr = reg_in.difference(blk) if (reg_in is not None and blk is not None) else (U.difference(blk) if blk is not None else reg_in)
        tank = self._rec("tank") or self._rec("tank_cut")
        td = tank["depth"] if tank else 0
        back = [r for r in recs if r["it"].name in ("bottle", "cap") and r["depth"] < td]
        front = [r for r in recs if r["it"].name in ("bottle", "cap") and r["depth"] >= td]
        seq = sorted(back, key=lambda r: r["depth"])
        rank = {"tank": 0, "tank_cut": 0, "float": 1, "scale": 2, "pointer": 3}
        mid = sorted([r for r in recs if r["it"].name not in ("bottle", "cap")], key=lambda r: (rank.get(r["it"].name, 4), r["depth"]))
        for r in seq:
            self._part(r, lw, o)
        for r in mid:
            nm = r["it"].name
            if nm == "float" and r["it"].dx == 0 and r["it"].dz < 160:
                self._part(r, lw, o, reg_in if "tank" in names else None)
            elif nm == "pointer" and r["it"].dx == 0:
                self._part(r, lw, o, reg_ptr if ("tank" in names or "scale" in names) else None)
            else:
                self._part(r, lw, o)
        for r in sorted(front, key=lambda r: r["depth"]):
            self._part(r, lw, o)
        return "".join(o)


def auto_region(proj, pad=0.04, only=None):
    sils = [r["sil"] for r in proj.recs if r["sil"] is not None and (only is None or r["it"].name in only)]
    x0, y0, x1, y1 = unary_union(sils).bounds
    px, py = (x1 - x0) * pad, (y1 - y0) * pad
    return (x0 - px, y0 - py, x1 + px, y1 + py)


# ---------------------------------------------------------------- 2D drawing helpers (figure mm)
def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{html.escape(s)}</text>')


def arrow(x0, y0, x1, y1, w=0.8, hs=2.4, colour=INK, halo=True):
    """straight motion arrow, head at (x1, y1)"""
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


def arc_arrow(cx, cy, r, a0, a1, w=0.7, hs=2.0, colour=INK):
    n = 30
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs * 0.7, y2 + uy * hs * 0.7)
    bx, by = tip[0] - ux * hs, tip[1] - uy * hs
    head = f"M{tip[0]:.2f},{tip[1]:.2f} L{bx - uy * hs * 0.6:.2f},{by + ux * hs * 0.6:.2f} L{bx + uy * hs * 0.6:.2f},{by - ux * hs * 0.6:.2f} Z"
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/><path d="{head}" fill="{colour}"/>')


def hand(cx, cy, s=1.0, ang=0.0, press=False):
    """THE hand helper of this booklet (MA-2's helper, same drawing): a hand seen from above, cut at the wrist (a
    straight cut, no arm), centred on its grip point; wrist along `ang` (deg, 0 = wrist to the right).
    s = 1 is about 14 mm long. press: fingers flat (pushing / covering a hole); else a pinch grip."""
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


def clip(uid, x, y, w, h, inner):
    return (f'<defs><clipPath id="{uid}"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid})">{inner}</g>')


def badge(x, y, label, r=3.0, fill=SUN, size=LAB):
    """step number marker: a Sun circle (build) """
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.4"/>'
            + text(x, y + size * 0.36, label, size=size, weight=800))


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def jet(F, n, length=45.0, drop=6.0, w=None):
    """a short, low jet from hole n's jet window along the sink floor (projected through the figure's camera).
    Every jet before page 13 uses the same length (the answer is not drawn)."""
    p0 = feat(f"jet_window_{n}")
    pts = []
    for i in range(13):
        t = i / 12
        pts.append(F.w((p0[0] - length * t, p0[1] - 6 * t * (1 if n == 1 else -1) * 0, p0[2] - drop * t * t)))
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    ww = w or max(0.5, F.s * 2.5)
    return (f'<path d="{d}" fill="none" stroke="{WATER}" stroke-width="{ww + 0.5:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{SKY}" stroke-width="{ww * 0.45:.2f}" stroke-linecap="round" opacity="0.8"/>')


def floor(F, x0=-80, x1=160, y0=-110, y1=110, z=-6.0, fill=FLOOR):
    pts = [F.w((x0, y0, z)), F.w((x1, y0, z)), F.w((x1, y1, z)), F.w((x0, y1, z))]
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} Z" fill="{fill}" stroke="none"/>'
