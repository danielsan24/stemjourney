#!/usr/bin/env python3
"""AC-2 figure library (renderer and SVG helpers copied from content/AC-1/illustrations/figlib.py; content is AC-2's).

The printed parts are the CAD meshes experiments/AC-2/cad/out/{board,bridge}.stl (exported by ac_2.py in their PRINT
pose). They are put back in the assembly frame (assembly_poses.json "frame": x = 0 the start post's middle, +x towards
posts A and B, z = 0 the board's top face, the child at -y, the start post on the child's LEFT) by inverting ac_2.py's own
to_print(): board = print - (0, 0, BOARD_T); bridge: print = centre(Rot(0, -90, 0) * shape), so shape = Rot(0, 90, 0)
applied back, its foot down and its groove up, its 44 mm length along y, then moved to its slot (assembly_poses
in_slot_<n>.ridge_x). The root rib on the front of each post (stage 2A post-root revision) is part of the board mesh.
The rubber band (a household thing) is drawn as two thin round strands: round the back of each post neck at the band
seat (oracle band_seat_foot_mm), and, with the bridge in, over the bridge's top edge (oracle bridge_top_edge_height_mm).
The empty box is a plain cardboard block under the board.
"""
import base64
import io
import json
import math
import os
import sys

import numpy as np
import trimesh
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "AC-2", "cad")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import figure as FG  # noqa: E402  (camera matrices and palette of tools/figure.py)

F = lambda n: os.path.join(HERE, n)
FEAT = {f["feature"]: np.array(f["xyz"], float) for f in json.load(open(os.path.join(CAD, "features.json")))}
POSES = json.load(open(os.path.join(CAD, "assembly_poses.json")))
ORACLE = json.load(open(os.path.join(CAD, "oracle.json")))
PARTS = {p["id"]: p for p in json.load(open(os.path.join(CAD, "parts.json")))}

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
GREY, PALE = "#c9ced4", "#f2e3b3"
ORANGE = "#ee8a1c"
BOARDC = "#e0a100"      # the printed parts (one filament colour)
BAND = "#8a4f2a"        # a household rubber band (brown)
CARD, CARD_D = "#d8b98a", "#b8955f"   # the empty cardboard box
SKIN = "#d9a47a"
WATER, WATER_EDGE = "#8ec1ea", "#3f7fbf"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.95          # label size in mm at print size (11.2 pt)
PT_PER_MM = 72 / 25.4

BOARD_T = 5.0                                   # ac_2.py BOARD_T (the board's thickness: print z 0..5 is assembly z -5..0)
SLOT = {k: POSES["bridge"][f"in_slot_{k}"]["ridge_x"] for k in ("90", "60", "30")}
CREST = ORACLE["bridge_top_edge_height_mm"]     # 20 mm: the band crosses the bridge here
SEAT = ORACLE["band_seat_foot_mm"]              # 1 mm: the band's middle at a post's foot
NECK_R = ORACLE["post_neck_d_mm"] / 2
POST = {"start": (0.0, 0.0), "A": tuple(POSES["band"]["post_A"]), "B": tuple(POSES["band"]["post_B"])}
assert SLOT == {"90": 90.0, "60": 60.0, "30": 30.0}, SLOT
BOX = (-22.0, 172.0, -36.0, 36.0, -BOARD_T - 18.0, -BOARD_T)   # the empty box under the board (x0, x1, y0, y1, z0, z1)
R_BAND = 0.75

_MESH = {}


def mesh(name):
    """the CAD mesh in the ASSEMBLY frame (see the module text: the inverse of ac_2.py to_print)"""
    if name not in _MESH:
        m = trimesh.load(os.path.join(CAD, "out", f"{name}.stl"), force="mesh")
        V = np.asarray(m.vertices, float)
        if name == "board":
            V = V - np.array([0, 0, BOARD_T])
        elif name.startswith("bridge"):
            # print x = -z_asm + c1, print z = x_asm - c2 (Rot(0,-90,0)); the bbox fixes c1, c2: fin x -1.8..1.8, z foot..top
            V = np.c_[V[:, 2] - 1.8, V[:, 1], -V[:, 0] + 8.5]
            lo, hi = V.min(0), V.max(0)
            assert abs(lo[0] + 1.8) < 0.05 and abs(hi[0] - 1.8) < 0.05 and abs(hi[2] - 21.5) < 0.05 and abs(lo[2] + 4.5) < 0.05, (lo, hi)
        _MESH[name] = (V, np.asarray(m.faces, int))
    return _MESH[name]


def tf(V, T):
    return V @ T[:3, :3].T + T[:3, 3]


def Tmat(R=None, t=(0, 0, 0)):
    T = np.eye(4)
    if R is not None:
        T[:3, :3] = R
    T[:3, 3] = t
    return T


def rotz(a):
    a = math.radians(a)
    return np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])


def roty(a):
    a = math.radians(a)
    return np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])


def rotx(a):
    a = math.radians(a)
    return np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])


def box_mesh(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    b.apply_translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    return np.asarray(b.vertices, float), np.asarray(b.faces, int)


def merge(*ms):
    Vs, Fs, o = [], [], 0
    for V, Fc in ms:
        Vs.append(V)
        Fs.append(Fc + o)
        o += len(V)
    return np.vstack(Vs), np.vstack(Fs)


# ---------------------------------------------------------------- the parts posed (world mm)
def board():
    V, Fc = mesh("board")
    return [(V, Fc, BOARDC, "solid")]


def bridge(slot=None, lift=0.0, at=None, name="bridge"):
    """the bridge standing foot down, groove up, across the board; in slot '90' / '60' / '30', or at x = at; lifted by lift"""
    V, Fc = mesh(name)
    x = SLOT[slot] if slot is not None else (at if at is not None else 0.0)
    return [(V + np.array([x, 0, lift]), Fc, BOARDC, "solid")]


def bridge_flat(x, y, rot=0.0):
    """the bridge lying flat on the table / board top (its unmarked face down), long side along x after rot"""
    V, Fc = mesh("bridge")
    V = V @ roty(90).T            # fin face down
    V = V @ rotz(90 + rot).T
    V = V - np.array([0, 0, V[:, 2].min()])
    return [(V + np.array([x, y, 0]), Fc, BOARDC, "solid")]


def box():
    return [(*box_mesh(*BOX), CARD, "solid")]


def _tube(P, r=R_BAND, sections=14):
    """a round strand along the polyline P (n x 3)"""
    out = []
    for a, b in zip(P[:-1], P[1:]):
        d = b - a
        L = float(np.linalg.norm(d))
        if L < 1e-6:
            continue
        c = trimesh.creation.cylinder(radius=r, height=L, sections=sections)
        z = np.array([0, 0, 1.0])
        u = d / L
        ax = np.cross(z, u)
        s = np.linalg.norm(ax)
        if s > 1e-9:
            R = trimesh.transformations.rotation_matrix(math.atan2(s, float(np.dot(z, u))), ax / s)
            c.apply_transform(R)
        elif np.dot(z, u) < 0:
            c.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
        c.apply_translation((a + b) / 2)
        out.append((np.asarray(c.vertices, float), np.asarray(c.faces, int)))
        sp = trimesh.creation.icosphere(subdivisions=1, radius=r)
        sp.apply_translation(b)
        out.append((np.asarray(sp.vertices, float), np.asarray(sp.faces, int)))
    return merge(*out)


def _wrap(c, away, z, n=9):
    """half a loop round the back of a post neck at (c), on the side pointing along `away` (unit xy), at height z"""
    ang0 = math.atan2(away[1], away[0])
    r = NECK_R + R_BAND
    return [np.array([c[0] + r * math.cos(ang0 + a), c[1] + r * math.sin(ang0 + a), z])
            for a in np.linspace(-math.pi / 2, math.pi / 2, n)]


def band(end="A", slot=None, lift_at=None, flat_free=False, free_end=None):
    """the rubber band: hooked round the start post's neck and round post `end`'s neck (both at the seat), two strands
    side by side; with `slot`, both strands lie in the bridge's groove (CREST). lift_at = (x, z): a fingertip lifts both
    strands to z at x (step 7). free_end = (x, y): only hooked on the start post, the other end held at (x, y) (step 4).
    flat_free: the slack band lying flat on the board, hooked on the start post only (step 3)."""
    s = np.array(POST["start"])
    e = np.array(POST[end]) if free_end is None else np.array(free_end, float)
    u = (e - s) / np.linalg.norm(e - s)
    n = np.array([-u[1], u[0]])
    r = NECK_R + R_BAND
    if flat_free:
        L = 70.0
        e = s + u * L
    strands = []
    for side in (1, -1):
        p0 = np.array([*(s + side * n * r), SEAT])
        p1 = np.array([*((e if free_end is None or flat_free else e) + side * n * (r if free_end is None else 2.0)), SEAT if free_end is None else SEAT + 2])
        pts = [p0]
        if slot is not None:
            xs = SLOT[slot]
            t = xs / (e[0] - s[0])
            m = s + (e - s) * t
            pts.append(np.array([xs, m[1] + side * r, CREST + R_BAND]))
        if lift_at is not None:
            xl, zl = lift_at
            t = xl / (e[0] - s[0])
            m = s + (e - s) * t
            pts.append(np.array([xl, m[1] + side * r, zl]))
        pts.append(p1)
        strands.append(np.array(pts))
    back_s = _wrap(s, -u, SEAT)
    loops = [np.array(back_s)]
    if free_end is None and not flat_free:
        loops.append(np.array(_wrap(e, u, SEAT)))
    else:
        loops.append(np.array(_wrap(e, u, strands[0][-1][2], 9)) if not flat_free else np.array(_wrap(e, u, SEAT, 9)))
    meshes = [_tube(P) for P in strands + loops]
    V, Fc = merge(*meshes)
    return [(V, Fc, BAND, "solid")]


def pluck_point(slot):
    return FEAT[f"pluck_point_{slot}"]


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
