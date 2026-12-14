#!/usr/bin/env python3
"""AC-3 figure library (renderer and SVG helpers copied from content/AC-1/illustrations/figlib.py; content is AC-3's).

Every printed part drawn is the CAD solid of experiments/AC-3/cad/ac_3.py, posed by ac_3's own place_stand, place_beam,
place_bob and place_gauge (assembly frame of assembly_poses.json: x along the row, bob 1 on the child's LEFT; y from the
child (-y) to the stand posts (+y); z up, z = 0 the beam line, the table at z = -156). The posed solids are tessellated
once and cached in scratch/AC-3/s3-r6-AC-3/meshcache/ (delete it after a CAD change). Strings and skewers are household
things, drawn as thin tubes on the poses' lines: each string a V from hole A down to the hook seat and up to hole B.
Named points come from cad/features.json (FEAT, FEATS for repeated names).
"""
import base64
import io
import json
import math
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "AC-3", "cad")
CACHE = os.path.join(ROOT, "scratch", "AC-3", "s3-r6-AC-3", "meshcache")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import figure as FG  # noqa: E402

F = lambda n: os.path.join(HERE, n)
_FL = json.load(open(os.path.join(CAD, "features.json")))
FEAT = {}
FEATS = {}
for f in _FL:
    FEATS.setdefault(f["feature"], []).append(f)
    FEAT.setdefault(f["feature"], np.array(f["xyz"], float))
POSES = json.load(open(os.path.join(CAD, "assembly_poses.json")))
ORACLE = json.load(open(os.path.join(CAD, "oracle.json")))
PARTS = {p["id"]: p for p in json.load(open(os.path.join(CAD, "parts.json")))}

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
GREY, PALE = "#c9ced4", "#f2e3b3"
ORANGE = "#ee8a1c"
WOOD, STRING_C = "#c8a06a", "#6b5a4a"
WATER, WATER_EDGE = "#8ec1ea", "#3f7fbf"
SKIN = "#d9a47a"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.95          # label size in mm at print size (11.2 pt)
PT_PER_MM = 72 / 25.4
FRAME_C, BOB_C, GAUGE_C, HEAVY_C = SUN, SKY, "#f4f6f8", PLUM

L = list(ORACLE["gauge_lines_mm"])           # beam line -> middle of bob 1..6
BX = list(ORACLE["bob_x_mm"])
TABLE_Z = -ORACLE["beam_h_mm"]
D_EYE = ORACLE["hook_to_middle_mm"]
VH = ORACLE["string_holes_apart_mm"] / 2


# ---------------------------------------------------------------- posed CAD solids (cached tessellation)
def _build_all():
    sys.path.insert(0, CAD)
    import ac_3 as A
    from build123d import Rot
    P = A.build()
    out = {"stand_L": A.place_stand(P["stand"], -1), "stand_R": A.place_stand(P["stand"], 1),
           "beam_A": A.place_beam(P["beam_half"], "A"), "beam_B": A.place_beam(P["beam_half"], "B"),
           "bob_loose": A._centre(P["bob"]), "heavy_loose": A._centre(P["heavy_bob"]),
           "gauge_loose": A._centre(P["gauge"]), "stand_loose": A._centre(P["stand"]),
           "beam_loose": A._centre(P["beam_half"])}
    for i in range(1, 7):
        out[f"bob_{i}"] = A.place_bob(P["bob"], i, A.BOB_HOLE, A.BOB_T)
        out[f"bob_{i}_back"] = A.place_bob(P["bob"], i, A.BOB_HOLE, A.BOB_T, swing_mm=ORACLE["push_mm"])
        out[f"bob_{i}_pull"] = A.place_bob(P["bob"], i, A.BOB_HOLE, A.BOB_T, swing_mm=-60.0)
        out[f"gauge_{i}"] = A.place_gauge(P["gauge"], i)
    out["heavy_3"] = A.place_bob(P["heavy_bob"], 3, A.HB_HOLE, A.HB_T)
    os.makedirs(CACHE, exist_ok=True)
    for k, s in out.items():
        from build123d import export_stl
        import trimesh
        tmp = os.path.join(CACHE, k + ".stl")
        export_stl(s, tmp, tolerance=0.03, angular_tolerance=0.2)
        m = trimesh.load(tmp, force="mesh")
        np.savez(os.path.join(CACHE, k + ".npz"), V=np.asarray(m.vertices, float), F=np.asarray(m.faces, int))
        os.remove(tmp)


def mesh(name):
    fn = os.path.join(CACHE, name + ".npz")
    if not os.path.exists(fn):
        _build_all()
    d = np.load(fn)
    return d["V"], d["F"]


def part(name, col):
    V, Fc = mesh(name)
    return [(V, Fc, col, "solid")]


def rot_x(a):
    a = math.radians(a)
    return np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])


def swing_angle(i, swing_mm):
    return math.degrees(math.asin(max(-0.99, min(0.99, swing_mm / L[i - 1]))))


def seat(i, swing_mm=0.0):
    return rot_x(swing_angle(i, swing_mm)) @ np.array([BX[i - 1], 0.0, -L[i - 1] + D_EYE])


def middle(i, swing_mm=0.0):
    return rot_x(swing_angle(i, swing_mm)) @ np.array([BX[i - 1], 0.0, -L[i - 1]])


def rod(p0, p1, r, col, sections=12):
    """a thin round rod from p0 to p1 (string, skewer)"""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    ln = np.linalg.norm(d)
    u = d / ln
    a = np.cross(u, [0, 0, 1.0] if abs(u[2]) < 0.9 else [1.0, 0, 0])
    a /= np.linalg.norm(a)
    b = np.cross(u, a)
    t = np.linspace(0, 2 * math.pi, sections, endpoint=False)
    ring = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b
    V = np.vstack([p0 + r * ring, p1 + r * ring])
    n = sections
    Fc = []
    for k in range(n):
        j = (k + 1) % n
        Fc += [[k, j, n + j], [k, n + j, n + k]]
    return (V, np.array(Fc, int), col, "solid")


def string(i, swing_mm=0.0):
    s = seat(i, swing_mm)
    a, b = np.array([BX[i - 1] - VH, 0, 0.0]), np.array([BX[i - 1] + VH, 0, 0.0])
    up = np.array([0, 0, 2.6])
    ca, cb = a + np.array([7.0, 0, 0]) + up, b - np.array([7.0, 0, 0]) + up
    return [rod(a, s, 0.55, STRING_C), rod(s, b, 0.55, STRING_C), rod(a + up, ca, 0.55, STRING_C), rod(b + up, cb, 0.55, STRING_C)]


def skewers():
    out = []
    for y in (-25.0, 25.0):
        out.append(rod((-120, y, 4.5), (120, y, 4.5), 1.75, WOOD))
    return out


def frame(strings=range(1, 7)):
    it = part("stand_L", FRAME_C) + part("stand_R", FRAME_C) + part("beam_A", FRAME_C) + part("beam_B", FRAME_C) + skewers()
    for i in strings:
        it += string(i)
    return it


def bobs(ks=range(1, 7), state="rest", heavy3=False):
    it = []
    for i in ks:
        if heavy3 and i == 3:
            it += part("heavy_3", HEAVY_C)
        else:
            it += part(f"bob_{i}" + ("" if state == "rest" else "_" + state), BOB_C)
    return it


def full(state="rest", heavy3=False, ks=range(1, 7)):
    it = part("stand_L", FRAME_C) + part("stand_R", FRAME_C) + part("beam_A", FRAME_C) + part("beam_B", FRAME_C) + skewers()
    sw = {"rest": 0.0, "back": ORACLE["push_mm"], "pull": -60.0}[state]
    for i in range(1, 7):
        it += string(i, sw if i in ks else 0.0)
    for i in ks:
        if heavy3 and i == 3:
            it += part("heavy_3", HEAVY_C)
        else:
            it += part(f"bob_{i}" + ("" if state == "rest" else "_" + state), BOB_C)
    return it


# ---------------------------------------------------------------- cameras
def cam(view="iso", az=-28.0, el=28.0):
    """3x3: camera = R @ world; screen x = c0, screen y up = c1, depth towards the viewer = c2.
    'iso' as tools/figure.py (from the child's side, to the right, 28 degrees above); 'view' may be 'custom' with
    az (degrees, - = from the right) and el (degrees above the horizon)."""
    if view == "custom":
        return FG._rx(-(90 - el)) @ FG._rz(az)
    return FG.camera(view)


# ---------------------------------------------------------------- the renderer
LIGHT = np.array([-0.35, 0.55, 0.76])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def _hex(c):
    c = c.lstrip("#")
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def _raster(P, D, tid, W, H, zbuf, ibuf):
    """z-buffer fill of triangles P (T,3,2 pixel coords), D (T,3) depth (larger = nearer); tid (T,) ids"""
    xmin = np.floor(P[:, :, 0].min(1)).astype(int)
    ymin = np.floor(P[:, :, 1].min(1)).astype(int)
    xmax = np.ceil(P[:, :, 0].max(1)).astype(int)
    ymax = np.ceil(P[:, :, 1].max(1)).astype(int)
    keep = (xmax >= 0) & (ymax >= 0) & (xmin < W) & (ymin < H)
    xmin, ymin = np.maximum(xmin, 0), np.maximum(ymin, 0)          # sample only the part inside the picture
    xmax, ymax = np.minimum(xmax, W - 1), np.minimum(ymax, H - 1)
    size = np.maximum(xmax - xmin, ymax - ymin) + 1
    k = 2
    lo = 0
    while True:
        sel = np.nonzero(keep & (size > lo) & (size <= k))[0]
        lo = k
        if len(sel):
            chunk = max(1, 2_000_000 // (k * k))
            for c0 in range(0, len(sel), chunk):
                s = sel[c0:c0 + chunk]
                oy, ox = np.mgrid[0:k, 0:k]
                px = xmin[s][:, None] + ox.ravel()[None, :]
                py = ymin[s][:, None] + oy.ravel()[None, :]
                cx, cy = px + 0.5, py + 0.5
                a, b, c = P[s, 0], P[s, 1], P[s, 2]
                area = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0])
                ok_t = np.abs(area) > 1e-12
                area = np.where(ok_t, area, 1.0)
                w0 = ((b[:, 0, None] - cx) * (c[:, 1, None] - cy) - (b[:, 1, None] - cy) * (c[:, 0, None] - cx)) / area[:, None]
                w1 = ((c[:, 0, None] - cx) * (a[:, 1, None] - cy) - (c[:, 1, None] - cy) * (a[:, 0, None] - cx)) / area[:, None]
                w2 = 1.0 - w0 - w1
                inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6) & ok_t[:, None]
                inside &= (px >= 0) & (py >= 0) & (px < W) & (py < H)
                d = w0 * D[s, 0, None] + w1 * D[s, 1, None] + w2 * D[s, 2, None]
                ids = np.broadcast_to(tid[s][:, None], px.shape)
                pix, dd, ii = (py * W + px)[inside], d[inside], ids[inside]
                # tiny triangles that cover no pixel centre: splat their centroid
                none = ~inside.any(1)
                if none.any():
                    cpx = np.floor(P[s][none, :, 0].mean(1)).astype(int)
                    cpy = np.floor(P[s][none, :, 1].mean(1)).astype(int)
                    okc = (cpx >= 0) & (cpy >= 0) & (cpx < W) & (cpy < H)
                    pix = np.concatenate([pix, (cpy * W + cpx)[okc]])
                    dd = np.concatenate([dd, D[s][none].mean(1)[okc]])
                    ii = np.concatenate([ii, tid[s][none][okc]])
                if not len(pix):
                    continue
                o = np.lexsort((dd, pix))
                pix, dd, ii = pix[o], dd[o], ii[o]
                last = np.r_[pix[1:] != pix[:-1], True]
                pix, dd, ii = pix[last], dd[last], ii[last]
                upd = dd > zbuf[pix]
                zbuf[pix[upd]] = dd[upd]
                ibuf[pix[upd]] = ii[upd]
        if lo >= size[keep].max(initial=0):
            break
        k *= 2


class Shot:
    """one rendered picture: items = list of (V world, F, colour, kind 'solid' | 'water');
    R = camera; fit: world points to frame (default all solid vertices); w, h = figure size in mm; margin in mm.
    scale/centre may be given (mm per world mm, centre in camera-plane mm) to keep several frames identical."""

    def __init__(self, items, R, w, h, fit=None, margin=1.5, scale=None, centre=None, dpmm=12, ss=3, line=0.28, exclude=None):
        self.R, self.w, self.h = R, w, h
        solids = [it for it in items if it[3] == "solid"]
        if fit is None:
            fit = np.vstack([it[0] for it in solids])
        Cf = np.asarray(fit, float) @ R.T
        lo, hi = Cf[:, :2].min(0), Cf[:, :2].max(0)
        if scale is None:
            scale = min((w - 2 * margin) / max(hi[0] - lo[0], 1e-6), (h - 2 * margin) / max(hi[1] - lo[1], 1e-6))
        if centre is None:
            centre = (lo + hi) / 2
        self.s, self.c = float(scale), np.asarray(centre, float)
        if exclude is not None:   # keep these points (flag H) right of the frame: slide the view to the left
            ex = np.asarray(exclude, float) @ R.T
            self.c[0] = min(self.c[0], float(ex[:, 0].min()) - (w / 2 + 1.0) / self.s)
        px = dpmm * ss
        W, H = int(round(w * px)), int(round(h * px))
        self.W, self.H = W, H
        zbuf = np.full(W * H, -np.inf)
        ibuf = np.full(W * H, -1, dtype=np.int64)
        cols, norms, partid = [], [], []
        tri_off = 0
        P_all, D_all, id_all = [], [], []
        for pi, (V, Fc, colour, kind) in enumerate(solids):
            C = V @ R.T
            sx = (w / 2 + (C[:, 0] - self.c[0]) * self.s) * px
            sy = (h / 2 - (C[:, 1] - self.c[1]) * self.s) * px
            tri = np.stack([np.c_[sx, sy][Fc[:, 0]], np.c_[sx, sy][Fc[:, 1]], np.c_[sx, sy][Fc[:, 2]]], 1)
            dep = C[:, 2][Fc]
            n = np.cross(C[Fc[:, 1]] - C[Fc[:, 0]], C[Fc[:, 2]] - C[Fc[:, 0]])
            nn = np.linalg.norm(n, axis=1)
            n = n / np.maximum(nn, 1e-12)[:, None]
            n[n[:, 2] < 0] *= -1   # two-sided
            P_all.append(tri)
            D_all.append(dep)
            id_all.append(np.arange(len(Fc)) + tri_off)
            norms.append(n)
            base = _hex(colour)
            shade = np.clip(n @ LIGHT, 0, 1)
            cols.append(base[None, :] * (0.72 + 0.28 * shade[:, None]))
            partid.append(np.full(len(Fc), pi))
            tri_off += len(Fc)
        P_all, D_all, id_all = np.vstack(P_all), np.vstack(D_all), np.concatenate(id_all)
        cols, norms, partid = np.vstack(cols), np.vstack(norms), np.concatenate(partid)
        _raster(P_all, D_all, id_all, W, H, zbuf, ibuf)
        hit = ibuf >= 0
        img = np.ones((W * H, 3)) * 255.0
        alpha = np.zeros(W * H)
        img[hit] = cols[ibuf[hit]]
        alpha[hit] = 1.0
        # water: front-most water surface, blended over what is behind it
        self._water_edge = None
        for V, Fc, colour, kind in [it for it in items if it[3] in ("water", "clear")]:
            C = V @ R.T
            sx = (w / 2 + (C[:, 0] - self.c[0]) * self.s) * px
            sy = (h / 2 - (C[:, 1] - self.c[1]) * self.s) * px
            tri = np.stack([np.c_[sx, sy][Fc[:, 0]], np.c_[sx, sy][Fc[:, 1]], np.c_[sx, sy][Fc[:, 2]]], 1)
            wz = np.full(W * H, -np.inf)
            wi = np.full(W * H, -1, dtype=np.int64)
            _raster(tri, C[:, 2][Fc], np.arange(len(Fc)), W, H, wz, wi)
            n = np.cross(C[Fc[:, 1]] - C[Fc[:, 0]], C[Fc[:, 2]] - C[Fc[:, 0]])
            n = n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
            n[n[:, 2] < 0] *= -1
            front = (wi >= 0) & (wz > zbuf)
            wc = _hex(colour)
            k = 0.45 + 0.25 * (np.abs(n[wi[front], 1]) < 0.5)   # top surface lighter than the cut faces
            mix = 0.55 if kind == "water" else 0.3
            bare = front & (alpha < 0.5)            # clear plastic with nothing drawn behind it: see-through
            img[front] = img[front] * (1 - mix) + wc * mix
            if kind == "clear":
                img[bare] = wc
                alpha[bare] = 0.28
            img[front] *= (0.9 + 0.1 * k[:, None])
            alpha[front & ~(bare if kind == "clear" else np.zeros_like(front))] = 1.0
            wedge = np.zeros((H, W), bool)
            wim = wi.reshape(H, W)
            wn = np.where(wim >= 0, np.round(n[np.maximum(wim, 0), 1] * 3) + 10 * np.round(n[np.maximum(wim, 0), 2] * 3), -99)
            wedge[:, 1:] |= wn[:, 1:] != wn[:, :-1]
            wedge[1:, :] |= wn[1:, :] != wn[:-1, :]
            wedge &= (wim >= 0) | np.roll(wim >= 0, 1, 0) | np.roll(wim >= 0, 1, 1)
            self._water_edge = wedge if self._water_edge is None else (self._water_edge | wedge)
        # ink outlines: part boundary, crease, depth step, silhouette
        I = ibuf.reshape(H, W)
        Z = np.where(hit, zbuf, -1e9).reshape(H, W)
        pid = np.where(I >= 0, partid[np.maximum(I, 0)], -1)
        Nn = norms[np.maximum(I, 0)].reshape(H, W, 3)
        edge = np.zeros((H, W), bool)
        for ax in (0, 1):
            a = [slice(None), slice(None)]
            b = [slice(None), slice(None)]
            a[ax], b[ax] = slice(1, None), slice(None, -1)
            a, b = tuple(a), tuple(b)
            e = pid[a] != pid[b]
            e |= (np.abs(Z[a] - Z[b]) > 2.5 / self.s / px * 3 + 1.2) & (pid[a] >= 0)
            e |= ((Nn[a] * Nn[b]).sum(-1) < math.cos(math.radians(38))) & (pid[a] >= 0) & (pid[a] == pid[b])
            edge[a] |= e
        wedge = self._water_edge
        r = max(1, int(round(line * px / 2)))
        from scipy.ndimage import binary_dilation
        edge = binary_dilation(edge, iterations=r)
        img = img.reshape(H, W, 3)
        alpha = alpha.reshape(H, W)
        if wedge is not None:
            wedge = binary_dilation(wedge, iterations=max(1, r - 1)) & ~edge
            img[wedge] = _hex(WATER_EDGE)
            alpha[wedge] = 1.0
        img[edge] = _hex(INK)
        alpha[edge] = 1.0
        rgba = np.dstack([img, alpha * 255]).astype(np.uint8)
        im = Image.fromarray(rgba, "RGBA").resize((int(round(w * dpmm)), int(round(h * dpmm))), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        self.png = base64.b64encode(buf.getvalue()).decode()

    def p(self, xyz):
        """world point -> figure mm (x right, y down)"""
        C = np.asarray(xyz, float) @ self.R.T
        return (self.w / 2 + (C[0] - self.c[0]) * self.s, self.h / 2 - (C[1] - self.c[1]) * self.s)

    def image(self, x=0.0, y=0.0):
        return (f'<image x="{x:.2f}" y="{y:.2f}" width="{self.w:.2f}" height="{self.h:.2f}" '
                f'href="data:image/png;base64,{self.png}"/>')


# ---------------------------------------------------------------- SVG helpers (print mm)
def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def save(name, w, h, body, title=None):
    open(F(name), "w").write(svg(w, h, body, title))
    return name


def text(x, y, s, size=LAB, anchor="middle", weight=700, fill=INK, halo=True):
    s = s.replace("&", "&amp;")
    h = (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" '
         f'text-anchor="{anchor}" fill="#ffffff" stroke="#ffffff" stroke-width="{size * 0.28:.2f}" '
         f'stroke-linejoin="round">{s}</text>') if halo else ""
    return h + (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" '
                f'text-anchor="{anchor}" fill="{fill}">{s}</text>')


def arrow(x0, y0, x1, y1, w=0.7, head=2.2, col=CORAL, outline=True):
    """straight arrow, head at (x1, y1) (the tip touches the target)"""
    a = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * math.cos(a), y1 - head * math.sin(a)
    hw = head * 0.62
    px, py = -math.sin(a), math.cos(a)
    pts = f"{x1:.2f},{y1:.2f} {bx + px * hw:.2f},{by + py * hw:.2f} {bx - px * hw:.2f},{by - py * hw:.2f}"
    o = ""
    if outline:
        o += (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 0.7:.2f}" stroke-linecap="round"/>'
              f'<polygon points="{pts}" fill="#ffffff" stroke="#ffffff" stroke-width="0.7" stroke-linejoin="round"/>')
    return o + (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
                f'<polygon points="{pts}" fill="{col}" stroke="{INK}" stroke-width="0.2" stroke-linejoin="round"/>')


def curved_arrow(cx, cy, rx, ry, a0, a1, w=0.75, head=2.4, col=CORAL, rot=0.0):
    """an arc arrow round (cx, cy) from angle a0 to a1 (degrees, screen: 0 = right, 90 = down), head at a1"""
    pts = []
    n = 24
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    # stop the line short of the head
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    ang = math.atan2(yb - ya, xb - xa)
    bx, by = xb - head * math.cos(ang), yb - head * math.sin(ang)
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts[:-1]) + f" L{bx:.2f},{by:.2f}"
    hw = head * 0.62
    px, py = -math.sin(ang), math.cos(ang)
    tri = f"{xb:.2f},{yb:.2f} {bx + px * hw:.2f},{by + py * hw:.2f} {bx - px * hw:.2f},{by - py * hw:.2f}"
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.7:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<polygon points="{tri}" fill="{col}" stroke="{INK}" stroke-width="0.2" stroke-linejoin="round"/>')


def hand(x, y, k=1.0, side=1, grip=True, ang=0.0):
    """the hand helper, cut at the wrist (from content/FL-3/illustrations/figlib.py): fingers wrapped round a thing
    whose edge is at (x, y); side = +1 the wrist goes off to the right, -1 to the left; grip False = open hand"""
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


def zoom(cx, cy, r, inner, tx, ty, ink=INK, cid=None):
    """a round close-up at (cx, cy) radius r with a dashed line to the target (tx, ty); inner is clipped by it"""
    cid = cid or f"zc{int(cx * 10)}{int(cy * 10)}{int(r * 10)}{abs(hash(inner)) % 9973}"
    ang = math.atan2(ty - cy, tx - cx)
    ex, ey = cx + r * math.cos(ang), cy + r * math.sin(ang)
    return (f'<path d="M{ex:.2f},{ey:.2f} L{tx:.2f},{ty:.2f}" stroke="{ink}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>'
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="1.3" fill="none" stroke="{ink}" stroke-width="0.4"/>'
            f'<clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{ink}" stroke-width="0.6"/>')


def qcloud(x, y, r=4.0, label=True):
    """a '?' cloud that hides something (what it hides is written in figures.json and the alt text)"""
    bumps = []
    for i in range(8):
        a = 2 * math.pi * i / 8
        bumps.append(f'<circle cx="{x + r * 0.78 * math.cos(a):.2f}" cy="{y + r * 0.62 * math.sin(a):.2f}" r="{r * 0.42:.2f}"/>')
    body = "".join(bumps) + f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r * 0.85:.2f}" ry="{r * 0.7:.2f}"/>'
    o = (f'<g fill="#ffffff" stroke="{INK}" stroke-width="0.9">{body}</g>'
         f'<g fill="#ffffff" stroke="none">{body}</g>')
    if label:
        o += (f'<text x="{x:.2f}" y="{y + r * 0.42:.2f}" font-family="{FONT}" font-size="{max(LAB, r * 1.2):.2f}" '
              f'font-weight="800" text-anchor="middle" fill="{PLUM}">?</text>')
    return o


def drop(x, y, k=1.0, col=WATER_EDGE):
    return (f'<path d="M{x:.2f},{y - 1.6 * k:.2f} q{1.1 * k:.2f},{1.4 * k:.2f} {1.1 * k:.2f},{2.2 * k:.2f} '
            f'a{1.1 * k:.2f},{1.1 * k:.2f} 0 0 1 {-2.2 * k:.2f},0 q0,{-0.8 * k:.2f} {1.1 * k:.2f},{-2.2 * k:.2f} Z" '
            f'fill="{WATER}" stroke="{col}" stroke-width="{0.3 * k:.2f}"/>')


def eye(x, y, k=1.0, facing=1):
    """an eye looking along +x (facing=1) or -x"""
    s = facing
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s * k:.2f},{k:.2f})">'
            f'<path d="M-3,0 Q0,-2.6 3,0 Q0,2.6 -3,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="0.9" cy="0" r="1.15" fill="{SKY}" stroke="{INK}" stroke-width="0.25"/>'
            f'<circle cx="1.1" cy="0" r="0.5" fill="{INK}"/></g>')


def tick_row(items):
    return items
