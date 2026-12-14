#!/usr/bin/env python3
"""BI-3 figure helpers (stage 3, s3-r7b-BI-3).

The printed part is the CAD solid experiments/BI-3/cad/bi_3.py bridge(), posed as the CAD's features.json frame note says:
print frame = bar on z = 0, leg up +z, tube axis x = y = 0, leg open towards +y; LEG DOWN = turned half round the y axis
((x, y, z) -> (-x, y, -z)); in the bowl every bar is turned BAR_TURN (27 degrees) to the row of pots, all the same way.
The household things (yoghurt pots, water, cling film, tape collar, tube, rubber band, tape strips) are meshes built here
from the CAD's own sizes (TUBE_D, TUBE_IN_POT, COLLAR_D, LEG_L, TUBE_PEEK ...).

Hidden surfaces are solved per pixel (a z-buffer rasteriser, not a painter's sort), so an open pot shows its inside, the
tube shows its open end, and nothing shows through a front face. Cling film and water are see-through layers blended over
what lies behind them. Outlines come from breaks in depth, object and normal. The result is a PNG embedded in the SVG; every
label, arrow and hand is vector, placed at projected CAD points (Scene.p()).
"""
import base64
import io
import math
import os
import pickle
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "BI-3", "cad")
TMP = os.path.join(ROOT, "scratch", "BI-3", "s3-r7b-BI-3", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)

INK = "#1f2328"
BRIDGEC = (236, 168, 40)       # bridge (orange-yellow PLA)
POTC = (246, 246, 242)
POTIN = (222, 224, 220)
WATERC = (150, 200, 238)
FILMC = (205, 232, 248)
TUBEC = (236, 236, 228)        # soft silicone tube (clear-white)
TAPEC = (244, 226, 160)
BANDC = (196, 92, 150)
MIXC = (214, 186, 140)         # yeast mix
TABLEC = (243, 236, 224)


# ---------------------------------------------------------------- the CAD part
def bridge_mesh():
    src = os.path.join(CAD, "bi_3.py")
    cache = os.path.join(TMP, "bridge.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(src):
        return pickle.load(open(cache, "rb"))
    import bi_3 as D
    import figure as FG
    V, Fc = FG.tess(D.bridge(), tol=0.06)
    info = dict(BAR_T=D.BAR_T, LEG_L=D.LEG_L, Z_TIP=D.Z_TIP, Z_LINE=D.Z_LINE, TUBE_PEEK=D.TUBE_PEEK, TUBE_IN_POT=D.TUBE_IN_POT,
                COLLAR_D=D.COLLAR_D, COLLAR_H=D.COLLAR_H, TUBE_D=D.TUBE_D, BAR_TURN=D.BAR_TURN, BAR_L=D.BAR_L, POT_D=D.POT_D, POT_H=D.POT_H)
    out = (V, Fc, info)
    pickle.dump(out, open(cache, "wb"))
    return out


V_BR, F_BR, INFO = bridge_mesh()
BAR_T, Z_TIP, Z_LINE = INFO["BAR_T"], INFO["Z_TIP"], INFO["Z_LINE"]
TUBE_R = 2.5                   # 5 mm outside (the booklet's tube)
COLLAR_R = INFO["COLLAR_D"] / 2 - 0.5
COLLAR_H = 18.0
TURN = INFO["BAR_TURN"]

# a pot: 75 mm across the top, 58 mm across the bottom, 85 mm tall (inside the CAD's 60-90 mm, >= 70 mm tall)
POT_R1, POT_R0, POT_H = 37.5, 29.0, 85.0
PITCH = 2 * POT_R1 + 1.0       # the yeast pot touches its water pot


def rz(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)


def rx(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], float)


LEG_DOWN = np.diag([-1.0, 1.0, -1.0])     # half a turn round the y axis (features.json frame note)


class Obj:
    def __init__(self, V, F, col, alpha=None, oid=None, shade_back=0.55, outline=True):
        self.V, self.F, self.col, self.alpha, self.oid = np.asarray(V, float), np.asarray(F, int), col, alpha, oid
        self.shade_back, self.outline = shade_back, outline


def place(V, R=np.eye(3), t=(0, 0, 0)):
    return np.asarray(V, float) @ np.asarray(R, float).T + np.asarray(t, float)


# ---------------------------------------------------------------- household meshes
def surf_rev(profile, n=72):
    """surface of revolution round z: profile = [(r, z), ...] (open, one-sided list; both sides are drawn)"""
    P = len(profile)
    V, F = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        for r, z in profile:
            V.append((r * math.cos(a), r * math.sin(a), z))
    for i in range(n):
        j = (i + 1) % n
        for k in range(P - 1):
            a, b, c, d = i * P + k, j * P + k, j * P + k + 1, i * P + k + 1
            F += [(a, b, c), (a, c, d)]
    return np.array(V), np.array(F)


def pot_meshes(c, mix=False, water=None):
    """an open yoghurt pot centred at c (x, y on the table, z = 0): outside, rim bead, inside, floor; optional yeast mix
    (opaque) and water (see-through) at height water"""
    x, y = c
    out = []
    prof_out = [(POT_R0, 0.0), (POT_R1, POT_H - 2.0), (POT_R1 + 1.2, POT_H - 1.0), (POT_R1 + 0.8, POT_H), (POT_R1 - 0.6, POT_H)]
    V, F = surf_rev(prof_out)
    out.append(Obj(place(V, t=(x, y, 0)), F, POTC, oid="pot"))
    prof_in = [(POT_R1 - 0.6, POT_H), (POT_R1 - 1.2, POT_H - 2.0), (POT_R0 - 1.0, 1.0), (0.0, 1.0)]
    V, F = surf_rev(prof_in)
    out.append(Obj(place(V, t=(x, y, 0)), F, POTIN, oid="potin", outline=False))
    if mix:
        V, F = surf_rev([(0.0, 7.0), (POT_R0 + 0.5, 7.0)])
        out.append(Obj(place(V, t=(x, y, 0)), F, MIXC, oid="mix"))
    if water is not None:
        r = POT_R0 - 1.0 + (POT_R1 - 1.2 - POT_R0 + 1.0) * (water - 1.0) / (POT_H - 3.0)
        V, F = surf_rev([(0.0, water), (r, water)])
        out.append(Obj(place(V, t=(x, y, 0)), F, WATERC, alpha=0.55, oid="water"))
    return out


def film_meshes(c, band=True):
    """the film lid on a pot at c: a flat sheet over the rim with a hole round the tube, its skirt down the outside of
    the pot (trimmed 3 cm below the rim), the rubber band round the skirt"""
    x, y = c
    out = []
    z = POT_H + 0.5
    V, F = surf_rev([(COLLAR_R + 0.2, z), (POT_R1 + 1.4, z), (POT_R1 + 1.9, z - 2.0), (POT_R1 + 1.0, z - 30.0)], n=96)
    out.append(Obj(place(V, t=(x, y, 0)), F, FILMC, alpha=0.55, oid="film", outline=False))
    if band:
        V, F = surf_rev([(POT_R1 + 2.4, z - 9.0), (POT_R1 + 2.6, z - 10.5), (POT_R1 + 2.4, z - 12.0)], n=96)
        out.append(Obj(place(V, t=(x, y, 0)), F, BANDC, oid="band"))
    return out


def collar_meshes(c):
    """the taped collar: film gathered round the tube and three turns of tape, at most 2 cm tall and 1 cm thick"""
    x, y = c
    z = POT_H + 0.5
    V, F = surf_rev([(TUBE_R, z + COLLAR_H), (COLLAR_R, z + COLLAR_H), (COLLAR_R, z + 1.0), (COLLAR_R + 1.0, z)], n=48)
    return [Obj(place(V, t=(x, y, 0)), F, TAPEC, oid="collar")]


def tube_mesh(path, r=TUBE_R, n=20, col=TUBEC, oid="tube"):
    """a soft tube swept along path (list of xyz), both ends open: its inside shows dark"""
    P = np.asarray(path, float)
    # resample evenly
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    m = max(2, int(s[-1] / 1.5))
    ss = np.linspace(0, s[-1], m)
    P = np.stack([np.interp(ss, s, P[:, k]) for k in range(3)], axis=1)
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None]
    ref = np.array([0.3, 0.2, 0.93])
    N0 = np.cross(T[0], ref)
    N0 /= np.linalg.norm(N0)
    Ns = []
    N = N0
    for t in T:
        N = N - t * (N @ t)
        N /= np.linalg.norm(N)
        Ns.append(N.copy())
    V, F = [], []
    for i, (p, t, N) in enumerate(zip(P, T, Ns)):
        B = np.cross(t, N)
        for k in range(n):
            a = 2 * math.pi * k / n
            V.append(p + r * (math.cos(a) * N + math.sin(a) * B))
    for i in range(m - 1):
        for k in range(n):
            a, b = i * n + k, i * n + (k + 1) % n
            c, d = (i + 1) * n + (k + 1) % n, (i + 1) * n + k
            F += [(a, b, c), (a, c, d)]
    return Obj(np.array(V), np.array(F), col, oid=oid, shade_back=0.25)


def box(c, size, R=np.eye(3), col=TAPEC, oid="tape", alpha=None):
    sx, sy, sz = size
    V = np.array([(x, y, z) for x in (-sx / 2, sx / 2) for y in (-sy / 2, sy / 2) for z in (-sz / 2, sz / 2)])
    F = [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]
    return Obj(place(V, R, c), F, col, oid=oid, alpha=alpha)


# ---------------------------------------------------------------- poses
def bridge_obj(R, t, oid="bridge"):
    return Obj(place(V_BR, R, t), F_BR, BRIDGEC, oid=oid)


def bridge_down(c, turn=TURN):
    """leg down on a pot at c: the bar's flat (bed) face up, its other face on the rim; leg in the pot"""
    R = rz(turn) @ LEG_DOWN
    return R, np.array([c[0], c[1], POT_H + BAR_T])


def bridge_up(c, turn=TURN):
    """leg up on a yeast pot's film lid: the flat face on the film"""
    return rz(turn), np.array([c[0], c[1], POT_H + 0.6])


def bpt(pose, xyz):
    R, t = pose
    return tuple(np.asarray(xyz, float) @ R.T + t)


def tape_on_bar_ends(pose, top_z):
    """a strip of tape over each bar end, down onto the pot's outside"""
    R, t = pose
    out = []
    for sx in (-1, 1):
        e = np.array([sx * 51.0, -2.0, 0.0]) @ R.T + t
        d = (np.array([sx, 0, 0]) @ R.T)
        d[2] = 0
        d /= np.linalg.norm(d)
        ang = math.degrees(math.atan2(d[1], d[0]))
        out.append(box((e[0], e[1], top_z + 0.3), (14, 16, 0.5), rz(ang)))
    return out


# ---------------------------------------------------------------- camera and rasteriser
def camera(el, az):
    """orthographic camera: az turns the world round z, el lifts the eye; cam x right, y up, z towards the eye"""
    return rx(-(90 - el)) @ rz(-az)


LIGHT = np.array([-0.35, 0.45, 0.82])
LIGHT /= np.linalg.norm(LIGHT)


class Scene:
    def __init__(self, objs, view=(28, -28)):
        self.objs = [o for o in objs if o is not None]
        self.R = camera(*view)

    def cam(self, xyz):
        return np.asarray(xyz, float) @ self.R.T

    def bounds(self, only=None):
        pts = np.concatenate([o.V for o in self.objs if only is None or o.oid in only])
        C = pts @ self.R.T
        return C[:, 0].min(), C[:, 1].min(), C[:, 0].max(), C[:, 1].max()

    def fit(self, w, h, pad=1.0, region=None, only=None):
        x0, y0, x1, y1 = region or self.bounds(only)
        s = min((w - 2 * pad) / (x1 - x0), (h - 2 * pad) / (y1 - y0))
        self.s = s
        self.ox = (w - (x1 - x0) * s) / 2 - x0 * s
        self.oy = (h - (y1 - y0) * s) / 2 + y1 * s
        self.w, self.h = w, h
        return self

    def p(self, xyz):
        """world point -> figure mm"""
        c = self.cam(xyz)
        return float(self.ox + c[0] * self.s), float(self.oy - c[1] * self.s)

    def render(self, ppm=12.0, ss=2, lw=0.28):
        W, H = int(round(self.w * ppm)) * ss, int(round(self.h * ppm)) * ss
        k = ppm * ss
        col = np.zeros((H, W, 3), float)
        col[:] = 255.0
        dep = np.full((H, W), -np.inf)
        oid = np.zeros((H, W), int)
        nrm = np.zeros((H, W, 3), float)
        cov = np.zeros((H, W), bool)
        ids = {}
        trans = []
        for o in self.objs:
            if o.alpha is not None:
                trans.append(o)
                continue
            self._raster(o, k, col, dep, oid, nrm, cov, ids)
        # outlines on the opaque picture
        edge = np.zeros((H, W), bool)
        d = dep.copy()
        d[~cov] = -1e6
        tol = 1.2 / self.s      # a depth step of more than about 1.2 mm of the scene
        for sh in ((0, 1), (1, 0), (1, 1), (1, -1)):
            a = np.roll(np.roll(d, sh[0], 0), sh[1], 1)
            ao = np.roll(np.roll(oid, sh[0], 0), sh[1], 1)
            an = np.roll(np.roll(nrm, sh[0], 0), sh[1], 1)
            e = (np.abs(a - d) > tol * self.s) | ((ao != oid) & (np.maximum(a, d) > -1e5)) | (((an * nrm).sum(2) < 0.80) & cov)
            edge |= e
        r = max(1, int(round(lw * k / 2)))
        from scipy.ndimage import binary_dilation
        edge = binary_dilation(edge, iterations=max(0, r - 1)) if r > 1 else edge
        ink = np.array([31, 35, 40], float)
        col[edge] = ink
        # see-through layers, far to near, each blended where it is in front of the opaque picture
        for o in sorted(trans, key=lambda o: float((o.V @ self.R.T)[:, 2].mean())):
            c2 = np.zeros((H, W, 3))
            d2 = np.full((H, W), -np.inf)
            o2 = np.zeros((H, W), int)
            n2 = np.zeros((H, W, 3))
            v2 = np.zeros((H, W), bool)
            self._raster(o, k, c2, d2, o2, n2, v2, {})
            m = v2 & (d2 > dep)
            col[m] = col[m] * (1 - o.alpha) + c2[m] * o.alpha
            cov |= v2
            # the film's and water's own rim line
            e2 = np.zeros((H, W), bool)
            for sh in ((0, 1), (1, 0)):
                e2 |= (np.roll(np.roll(v2, sh[0], 0), sh[1], 1) != v2)
            e2 &= (np.maximum(d2, np.roll(d2, 1, 0)) > dep) | v2 & (d2 > dep)
            col[e2] = col[e2] * 0.35 + np.array([90, 140, 170]) * 0.65
        img = col.reshape(H // ss, ss, W // ss, ss, 3).mean(axis=(1, 3))
        alpha = cov.reshape(H // ss, ss, W // ss, ss).mean(axis=(1, 3))
        rgba = np.dstack([img, 255 * np.clip(alpha * 1.0 + 0.0, 0, 1)])
        # anything drawn by a see-through layer counts as covered too
        im = Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA")
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        return buf.getvalue()

    def _raster(self, o, k, col, dep, oid, nrm, cov, ids):
        H, W = dep.shape
        C = o.V @ self.R.T
        X = (self.ox + C[:, 0] * self.s) * k
        Y = (self.oy - C[:, 1] * self.s) * k
        Z = C[:, 2]
        i = ids.setdefault(o.oid, len(ids) + 1) if ids is not None else 1
        base = np.array(o.col, float)
        WN = np.cross(o.V[o.F[:, 1]] - o.V[o.F[:, 0]], o.V[o.F[:, 2]] - o.V[o.F[:, 0]])
        ln = np.linalg.norm(WN, axis=1)
        ok = ln > 1e-12
        for f, wn, good in zip(o.F, WN, ok):
            if not good:
                continue
            x, y, z = X[f], Y[f], Z[f]
            x0, x1 = max(int(math.floor(x.min())), 0), min(int(math.ceil(x.max())), W - 1)
            y0, y1 = max(int(math.floor(y.min())), 0), min(int(math.ceil(y.max())), H - 1)
            if x0 > x1 or y0 > y1:
                continue
            den = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(den) < 1e-9:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            l0 = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / den
            l1 = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / den
            l2 = 1 - l0 - l1
            inside = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
            if not inside.any():
                continue
            zz = l0 * z[0] + l1 * z[1] + l2 * z[2]
            sub = dep[y0:y1 + 1, x0:x1 + 1]
            m = inside & (zz > sub)
            if not m.any():
                continue
            n = wn / np.linalg.norm(wn)
            nc = n @ self.R.T
            front = nc[2] >= 0
            if not front:
                n, nc = -n, -nc
            lam = 0.90 + 0.12 * max(0.0, float(n @ LIGHT))
            if not front:
                lam *= o.shade_back
            c = np.clip(base * lam, 0, 255)
            sub[m] = zz[m]
            col[y0:y1 + 1, x0:x1 + 1][m] = c
            oid[y0:y1 + 1, x0:x1 + 1][m] = i if o.outline else -i
            nrm[y0:y1 + 1, x0:x1 + 1][m] = nc if o.outline else np.array([0, 0, 1.0])
            cov[y0:y1 + 1, x0:x1 + 1][m] = True

    def image(self, ppm=12.0, ss=2, lw=0.28):
        png = self.render(ppm=ppm, ss=ss, lw=lw)
        b = base64.b64encode(png).decode()
        return (f'<image x="0" y="0" width="{self.w:.2f}" height="{self.h:.2f}" preserveAspectRatio="none" '
                f'href="data:image/png;base64,{b}"/>')


# ---------------------------------------------------------------- tube paths (CAD sizes)
def arch(p0, p1, rise):
    """the tube over the gap: up out of the yeast-pot leg, a round arch, down into the water-pot leg"""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    pts = []
    for t in np.linspace(0, 1, 40):
        q = p0 + (p1 - p0) * t
        q[2] = p0[2] + (p1[2] - p0[2]) * t + rise * math.sin(math.pi * t)
        pts.append(q)
    return pts
