#!/usr/bin/env python3
"""BI-2 figure helpers (stage 3, s3-r7-BI-2). Every printed part is the CAD solid of experiments/BI-2/cad/bi_2.py,
posed by its own functions: frame_viewer() (viewer coordinates: front face z = 0, window centre at the origin, x right,
y up, z towards the viewer), back_plate_seated("M"), clip(n) posed on the right flange (its pointer jaw on the front
face, tip at the window's right edge: assembly_checks), stand(). World coordinates for a frame in the stand: z up, the
stand on z = 0, the frame's front towards -y (Rot(90, 0, 0) as in assembly_checks). Projection, shading, outlines,
text, arrow, hand and zoom are the helpers of content/BI-1/illustrations/cadfig.py.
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
CAD = os.path.join(ROOT, "experiments", "BI-2", "cad")
TMP = os.path.join(ROOT, "scratch", "BI-2", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import figure as FG  # noqa: E402

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN, SKIN_D = "#e9b98f", "#c98e62"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9                 # 11.06 pt at print size
PT = 72 / 25.4
FRAMEC = "#8fcf9a"        # window frame (green PLA)
MARKC = "#1d4d2b"          # the floor of a cut mark (shadow)
BACKC = "#f2c14e"         # back plate (yellow PLA)
CLIPC = "#79aee0"         # day-marker clips (blue PLA)
STANDC = "#f3f1ea"        # stand (white PLA)
COLOUR = {"frame": FRAMEC, "back_plate": BACKC, "stand": STANDC, "stand_front": STANDC, "stand_back": STANDC}
COLOUR.update({f"clip_{n}": CLIPC for n in range(1, 8)})
FEAT = {(f["part"], f["feature"]): f for f in json.load(open(os.path.join(CAD, "features.json")))}


def feat(part, name):
    return np.array(FEAT[(part, name)]["xyz"], float)


_MESH = None
CLIP_A = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float)   # print -> viewer (det +1), as bi_2.clip_posed(): jaws towards -x, pointer in front, digit up


def meshes():
    global _MESH
    if _MESH is not None:
        return _MESH
    src = os.path.join(CAD, "bi_2.py")
    cache = os.path.join(TMP, "meshes.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(src) and os.path.getmtime(cache) > os.path.getmtime(__file__):
        _MESH = pickle.load(open(cache, "rb"))
        return _MESH
    import bi_2 as D
    out = {"frame": FG.tess(D.frame_viewer(), tol=0.08), "back_plate": FG.tess(D.back_plate_seated("M"), tol=0.08),
           "stand": FG.tess(D.stand(), tol=0.08)}
    from build123d import Box, Pos
    st = D.stand()
    # the same solid in two halves (front: y < 0, towards the reader), so a frame in the slot is drawn between its walls
    out["stand_front"] = FG.tess(st & (Pos(0, -60, 0) * Box(300, 120, 200)), tol=0.08)
    out["stand_back"] = FG.tess(st & (Pos(0, 60, 0) * Box(300, 120, 200)), tol=0.08)
    for n in range(1, 8):
        out[f"clip_{n}"] = FG.tess(D.clip(n), tol=0.05)
    out["_info"] = dict(WIN=D.WIN, OUT=D.OUT, FLANGE_W=D.FLANGE_W, DEPTH=D.DEPTH, PLATE_T=D.PLATE_T, BEAN_LINE=D.BEAN_LINE,
                        STAND_BASE=D.STAND_BASE, CLIP_X0=D.OUT / 2 + D.FLANGE_W + D.CLIP_CLEAR + D.CLIP_SPINE,
                        CLIP_JAW_T=D.CLIP_JAW_T, CLIP_BACK_T=D.CLIP_BACK_T, CLIP_GAP=D.CLIP_GAP, CLIP_W=D.CLIP_W, FREE_D=D.FREE_D, POCKET=D.POCKET,
                        STAND_WALL_H=D.STAND_WALL_H, MARK_D=D.MARK_D, DIGIT_TOP=D.CLIP_W + D.CLIP_DIGIT_RAISE)
    pickle.dump(out, open(cache, "wb"))
    _MESH = out
    return out


def info():
    return meshes()["_info"]


class Item:
    """a mesh placed by: pre (3x3, applied first), rot list, then translation"""
    def __init__(self, name, mesh=None, dx=0.0, dy=0.0, dz=0.0, colour=None, ghost=False, rot_z=0.0, layer=0, rot=(), pre=None, cut=None):
        self.name, self.mesh, self.dx, self.dy, self.dz, self.ghost, self.cut = name, mesh or name, dx, dy, dz, ghost, cut
        self.colour = colour or COLOUR.get((mesh or name), SUN)
        self.rot_z, self.layer, self.rot, self.pre = rot_z, layer, rot, pre

    def M(self):
        Rm = np.eye(3) if self.pre is None else np.array(self.pre, float)
        for ax, deg in list(self.rot) + ([("z", self.rot_z)] if self.rot_z else []):
            a = math.radians(deg)
            c, s_ = math.cos(a), math.sin(a)
            r = {"x": [[1, 0, 0], [0, c, -s_], [0, s_, c]], "y": [[c, 0, s_], [0, 1, 0], [-s_, 0, c]],
                 "z": [[c, -s_, 0], [s_, c, 0], [0, 0, 1]]}[ax]
            Rm = np.array(r) @ Rm
        return Rm

    def pt(self, xyz):
        return tuple(np.array(xyz, float) @ self.M().T + np.array([self.dx, self.dy, self.dz]))

    def world(self):
        V, Fc = meshes()[self.mesh]
        W = V.copy() @ self.M().T
        return W + np.array([self.dx, self.dy, self.dz]), Fc


# ---------------------------------------------------------------- poses (viewer coordinates, then optional world pose)
def clip_on(n, y_mark, **kw):
    """clip(n) on the right flange: pointer (front) jaw on the front face, its tip at the window's right edge, centred on
    y_mark (assembly_checks: x of the spine's inner face = OUT/2 + FLANGE_W + CLIP_CLEAR)"""
    I = info()
    return Item(f"clip_{n}", pre=CLIP_A, dx=I["CLIP_X0"], dy=y_mark - I["CLIP_W"] / 2, dz=-(I["CLIP_BACK_T"] + I["CLIP_GAP"]), **kw)


def frame_v(**kw):
    return Item("frame", **kw)


def back_v(**kw):
    return Item("back_plate", **kw)


STAND_POSE = [("x", 90)]   # viewer -> world: front (+z) towards -y, viewer up (+y) = world up (+z)


def in_stand(item, turned=False):
    """put a viewer-coordinate item into the world, the frame standing in the stand: upright (bottom edge in the slot) or
    turned a quarter turn (left edge in the slot)"""
    I = info()
    rot = ([("z", 90)] if turned else []) + STAND_POSE
    item.rot = tuple(rot) + tuple(item.rot)
    # translation: viewer point p -> R p + t. Upright: body bottom y=-OUT/2 -> z=STAND_BASE; depth centre z=-DEPTH/2 -> y=0
    R = Item("x", rot=tuple(rot)).M()
    base = np.array([0.0, -I["OUT"] / 2, -I["DEPTH"] / 2]) if not turned else np.array([-I["OUT"] / 2, 0.0, -I["DEPTH"] / 2])
    w = base @ R.T
    pre_t = np.array([item.dx, item.dy, item.dz]) @ R.T
    item.dx, item.dy, item.dz = float(pre_t[0] - w[0]), float(pre_t[1] - w[1]), float(pre_t[2] - w[2] + I["STAND_BASE"])
    return item


def stand(**kw):
    return Item("stand", **kw)


# ---------------------------------------------------------------- projection
def camera(view):
    if isinstance(view, tuple):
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
            V0 = meshes()[it.mesh][0]
            ordered = it.mesh == "frame" or it.mesh.startswith("clip_")
            face = 1.0 if (self.R @ it.M() @ np.array([0.0, 0.0, 1.0]))[2] >= 0 else -1.0     # the part's own +z towards the eye?
            Cc = W @ self.R.T
            tri = Cc[Fc]
            wtri = W[Fc]
            ltri = V0[Fc]
            ln = np.cross(ltri[:, 1] - ltri[:, 0], ltri[:, 2] - ltri[:, 0])
            wn = np.cross(wtri[:, 1] - wtri[:, 0], wtri[:, 2] - wtri[:, 0])
            n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
            nn = np.linalg.norm(n, axis=1)
            keep = nn > 1e-9
            tri, n, wtri, wn = tri[keep], n[keep] / nn[keep][:, None], wtri[keep], wn[keep] / nn[keep][:, None]
            ltri, ln = ltri[keep], ln[keep] / np.maximum(np.linalg.norm(ln[keep], axis=1), 1e-12)[:, None]
            fr = n[:, 2] > 1e-3
            tri, n, ltri, ln = tri[fr], n[fr], ltri[fr], ln[fr]
            groups = {}
            for i, kk in enumerate(map(tuple, np.round(n * 12).astype(int))):
                flat = abs(ln[i][2]) > 0.95          # the part's own z planes stay apart: a cut mark's floor is not its face
                groups.setdefault(kk + ((round(float(ltri[i][:, 2].mean()), 1),) if flat else (None,)), []).append(i)
            facets = []
            for kk, idx in groups.items():
                ps = [SPoly(t[:, :2]).buffer(0.02) for t in tri[idx] if SPoly(t[:, :2]).area > 1e-6]
                if not ps:
                    continue
                u = unary_union(ps).buffer(-0.02)
                nk = np.array(kk[:3], float)
                nk /= max(np.linalg.norm(nk), 1e-9)
                dep = float(tri[idx][:, :, 2].mean())
                base, zl = it.colour, float(ltri[idx][:, :, 2].mean())
                if ordered:             # plate-like parts: painted plane by plane along their own z, so no wall shows through a face
                    dep += 1000.0 * round(float((ltri[idx][:, :, 2] * face).max()), 1) - (0.0 if kk[3] is not None else 500.0)
                if it.mesh == "frame" and kk[3] is not None and abs(zl + info()["MARK_D"]) < 0.06:
                    base = MARKC        # the floor of a cut mark
                if it.mesh.startswith("clip_") and kk[3] is not None and abs(zl - info()["DIGIT_TOP"]) < 0.06:
                    base = "#ffffff"    # the raised digit's top
                facets.append((dep, u, FG._shade(base, max(0.0, float(nk @ LIGHT))), kk[3] is not None))
            sil = unary_union([f[1].buffer(0.05) for f in facets]).buffer(-0.05) if facets else None
            self.recs.append({"it": it, "depth": float(Cc[:, 2].mean()), "facets": facets, "sil": sil})

    def p(self, xyz):
        c = np.array(xyz, float) @ self.R.T
        return float(c[0]), float(c[1])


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

    def f(self, x, y):
        return self.ox + self.s * (x - self.x0), self.oy - self.s * (y - self.y0)

    def w(self, xyz):
        xyz = tuple(xyz)
        return self.f(*self.P.p(xyz if len(xyz) == 3 else xyz + (0.0,)))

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
            if flat and (u.area * self.s * self.s > 4.0 or col == "#ffffff"):
                o.append(f'<path d="{self.d(u)}" fill="none" stroke="{INK}" stroke-width="{lw * 0.55:.2f}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
        if r["sil"] is not None and not r["sil"].is_empty:
            o.append(f'<path d="{self.d(r["sil"])}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')

    def ribs(self, it, n=19, pitch=1.0, rib=0.5, half=10.0, top=6.0, zr=0.6):
        """the stripe frame's window drawn with its ribs (Q r1): the CAD's 19 ribs, 0.5 mm wide, 1 mm apart, at the film
        plane, seen through the window's top opening; at booklet scale the mesh outlines alone merge into a black square"""
        w = lambda x, y, z: self.w(it.pt((x, y, z)))
        quad = lambda z, h=half: [w(-h, -h, z), w(h, -h, z), w(h, h, z), w(-h, h, z)]
        dd = lambda pts: "M" + " L".join("%.2f,%.2f" % (a, b) for a, b in pts) + " Z"
        uid = "rb%d" % (id(it) % 100000)
        o = [f'<clipPath id="{uid}"><path d="{dd(quad(top))}"/></clipPath><g clip-path="url(#{uid})">',
             f'<path d="{dd(quad(zr, half + 1))}" fill="#59626d"/>']
        for i in range(n):
            x = (i - (n - 1) / 2) * pitch
            o.append(f'<path d="{dd([w(x - rib / 2, -half, zr), w(x + rib / 2, -half, zr), w(x + rib / 2, half, zr), w(x - rib / 2, half, zr)])}" '
                     f'fill="{FRAMEC}" stroke="none"/>')
        o.append("</g>")
        o.append(f'<path d="{dd(quad(top))}" fill="none" stroke="{INK}" stroke-width="0.2" stroke-linejoin="round"/>')
        return "".join(o)

    def draw(self, lw=0.3, extra=None):
        """by layer, then by depth; extra(name) may return SVG drawn right after that item (a screen on the phone)"""
        o = []
        for r in sorted(self.P.recs, key=lambda r: (r["it"].layer, r["depth"])):
            self._part(r, lw, o)
            if extra:
                o.append(extra(r["it"].name) or "")
        return "".join(o)


def auto_region(proj, pad=0.04, only=None):
    sils = [r["sil"] for r in proj.recs if r["sil"] is not None and (only is None or r["it"].name in only)]
    x0, y0, x1, y1 = unary_union(sils).bounds
    px, py = (x1 - x0) * pad, (y1 - y0) * pad
    return (x0 - px, y0 - py, x1 + px, y1 + py)


def frame(items, view, box, region=None, pad=0.04, only=None):
    P = Proj(items, view)
    return Frame(P, region or auto_region(P, pad=pad, only=only), box)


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
    """the hand helper (CH-1 / MS-2 drawing): seen from above, cut at the wrist, centred on its grip point; wrist along ang"""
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


def zoom(cx, cy, r, inner, src=None, uid="z"):
    o = ""
    if src:
        o += f'<line x1="{src[0]:.2f}" y1="{src[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>'
    return (o + f'<defs><clipPath id="{uid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath></defs>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{uid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.55"/>')


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')
