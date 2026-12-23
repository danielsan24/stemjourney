#!/usr/bin/env python3
"""MC+2 figure helpers. Every printed part is the CAD solid: board, bar and handle from experiments/MC+2/cad/mc_plus_2.py;
small gear, big gear, pin and knob from experiments/MC-1/cad/mc_1.py (reused parts). They are placed with the CAD's own
numbers (hole centres, start angles, TOP, turn(), knob radius), so a pose here is the pose of mc_plus_2.on_board(),
pin_at(), bar_at() and knob_on(). Named points come from cad/features.json.

Use frame (mm): x along the bar, gears at +y, the reader at -y (pointer nearest the reader), z = 0 on the table.
s = slide of the bar from 0; the bar moves to -x (left) when the gear turns clockwise.
Shading follows tools/figure.py; facet and arrow helpers follow content/DY-2/illustrations/cadfig.py. Cut marks (numbers,
letters, short marks) are filled with Ink, as after "go over the numbers with a marker".
"""
import html
import json
import math
import os
import pickle
import sys

import numpy as np
from shapely import area, buffer, polygons, union_all
from shapely.affinity import translate
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "experiments", "MC+2", "cad")
TMP = os.path.join(ROOT, "scratch", "MC+2", "s3", "fig_tmp")
os.makedirs(TMP, exist_ok=True)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, CAD)
import figure as FG  # noqa: E402

INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN = "#e9b98f"
PALE = "#eef1f4"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9                 # 11.06 pt at print size
PT = 72 / 25.4
COLOUR = {"board": SKY, "bar": SUN, "handle": "#e3e6ea", "gear15": CORAL, "gear30": LEAF, "pin": PLUM, "knob": PLUM}
FEAT = {(f["part"], f["feature"]): np.array(f["xyz"], float) for f in json.load(open(os.path.join(CAD, "features.json")))}
VIEW = (56, 0)            # the same view of the board in every step figure


def feat(part, start):
    return next(v for (p, n), v in FEAT.items() if p == part and n.startswith(start))


_MESH = None


def g_arrow(M, z):
    """outline of the arrow cut through a gear (mc_1.arrow_dims), in the gear's frame"""
    r0, r1, hw, sw = M.g.arrow_dims(z)
    m = r0 + (r1 - r0) * 0.55
    return [(r0, -sw), (m, -sw), (m, -hw), (r1, 0), (m, hw), (m, sw), (r0, sw)]


def meshes():
    """{name: (V, F)} in each part's own frame, and "_i": the CAD's numbers"""
    global _MESH
    if _MESH is not None:
        return _MESH
    srcs = [os.path.join(CAD, "mc_plus_2.py"), os.path.join(ROOT, "experiments", "MC-1", "cad", "mc_1.py")]
    cache = os.path.join(TMP, "meshes.pkl")
    if os.path.exists(cache) and os.path.getmtime(cache) > max(map(os.path.getmtime, srcs)):
        _MESH = pickle.load(open(cache, "rb"))
        return _MESH
    import mc_plus_2 as M
    from build123d import Box, Pos, Rot
    g = M.g
    big = lambda z0, z1: Pos(0, 0, (z0 + z1) / 2) * Box(400, 400, z1 - z0)
    out = {"board": FG.tess(M.board()), "bar": FG.tess(M.bar())}
    out["board_bit"] = FG.tess(M.board() & Pos(0, M.R_BIG, 0) * Box(46, 13, 200))     # a cut strip through hole 30 (step 16)
    h = M.handle()
    out["handle"] = FG.tess(h)
    out["handle_body"] = FG.tess(h & big(0, 20))
    out["gear15"], out["gear30"] = FG.tess(M.gear(15)), FG.tess(M.gear(30))
    pin = Rot(0, 90, 0) * Pos(0, 0, -g.PIN_FLAT) * g.pin("M")          # head on top (z = 0), axis down: as pin_at()
    out["pin"] = FG.tess(pin)
    out["pin_head"] = FG.tess(pin & big(-g.PIN_HEAD_T, 5))
    out["pin_mid"] = FG.tess(pin & big(-g.PIN_HEAD_T - M.BAR_T, -g.PIN_HEAD_T))
    out["pin_tail"] = FG.tess(pin & big(-60, -g.PIN_HEAD_T - M.BAR_T))
    out["pin_below"] = FG.tess(pin & big(-60, -g.PIN_HEAD_T - 0.01))
    knob = Rot(180, 0, 0) * g.crank()                                  # peg down, grip end on top (z = 0): as knob_on()
    out["knob"] = FG.tess(knob)
    out["knob_body"] = FG.tess(knob & big(-g.CRANK_BODY_L, 5))
    out["_i"] = dict(top=M.TOP, bar_t=M.BAR_T, gear_t=g.GEAR_T, head_t=g.PIN_HEAD_T, handle_t=M.HANDLE_T, travel=M.TRAVEL,
                     h15=M.HOLE15, h30=M.HOLE30, guides=M.GUIDES, st15=M.START15, st30=M.START30, knob_r=M.KNOB_R,
                     big_knob_r=M.BIG_KNOB_R, body_l=g.CRANK_BODY_L, seat=g.crank_seat(), module=g.MODULE, y_back=M.Y_BACK,
                     mark_d=M.MARK_D, lab_d=g.LABEL_DEPTH, size_d=g.SIZE_MARK_D, arrow_d=M.ARROW_D, front_d=M.FRONT_D,
                     arrows={f"gear{z}": g_arrow(M, z) for z in (15, 30)}, bar_l=M.BAR_L, board=(M.BOARD_W, M.BOARD_D, M.BOARD_Y0), board_t=g.BOARD_T)
    pickle.dump(out, open(cache, "wb"))
    _MESH = out
    return out


I = meshes()["_i"]
TOP = I["top"]
INKZ = {"bar": I["bar_t"] - I["mark_d"], "board": TOP - I["lab_d"], "gear30": I["gear_t"] - 0.6, "pin": -I["size_d"],
        "pin_head": -I["size_d"], "handle": I["handle_t"] - I["arrow_d"], "handle_body": I["handle_t"] - I["arrow_d"]}


def turn(z, s):
    return -math.degrees(s / (I["module"] * z / 2))


class Item:
    def __init__(self, name, mesh=None, at=(0, 0, 0), rz=0.0, tilt=(), colour=None, layer=0, ghost=False, marks=True):
        self.name, self.mesh, self.at, self.rz, self.tilt = name, mesh or name, np.array(at, float), rz, tilt
        self.colour = colour or COLOUR[name]
        self.layer, self.ghost, self.marks = layer, ghost, marks

    def R(self):
        M = np.eye(3)
        for ax, deg in [("z", self.rz)] + list(self.tilt):
            a = math.radians(deg)
            c, s = math.cos(a), math.sin(a)
            r = {"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
                 "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax]
            M = np.array(r) @ M
        return M

    def pt(self, xyz):
        return tuple(np.array(xyz, float) @ self.R().T + self.at)


# ---------------------------------------------------------------- the CAD's poses
def board():
    return [Item("board", layer=1)]


def bar(s=0.0, dx=0, dy=0, dz=0, layer=4, **k):
    return [Item("bar", at=(I["travel"] / 2 - s + dx, dy, TOP + dz), layer=layer, **k)]


def pin(hole, under, lift=0.0, flat=-90.0, base=0, head_layer=7, whole=False):
    """under: height of the head's underside above the board when seated (bar 5.2 / gear 6.0)"""
    at = (hole[0], hole[1], TOP + under + I["head_t"] + lift)
    rz = flat - 180
    if whole:
        return [Item("pin", mesh="pin_below", at=at, rz=rz, layer=base), Item("pin", mesh="pin_head", at=at, rz=rz, layer=base + 0.1)]
    return [Item("pin", mesh="pin_tail", at=at, rz=rz, layer=0), Item("pin", mesh="pin_mid", at=at, rz=rz, layer=2),
            Item("pin", mesh="pin_head", at=at, rz=rz, layer=head_layer)]


def guides(n=2, order=(0, 1)):
    return [q for i in order[:n] for q in pin(I["guides"][i], I["bar_t"])]


def gear(z, hole, rot, lift=0.0, layer=3, pin_in=True):
    """a gear on its pin (gear pin: flat side to the reader too, any way round is right); lift: above its seat"""
    out = []
    at = (hole[0], hole[1], TOP + lift)
    pz = TOP + I["gear_t"] + I["head_t"] + lift
    if pin_in and lift:
        out.append(Item("pin", mesh="pin_below", at=(hole[0], hole[1], pz), rz=90, layer=layer - 0.1))
    elif pin_in:
        out.append(Item("pin", mesh="pin_tail", at=(hole[0], hole[1], pz), rz=90, layer=0))
    out.append(Item(f"gear{z}", at=at, rz=rot, layer=layer))
    if pin_in:
        out.append(Item("pin", mesh="pin_head", at=(hole[0], hole[1], pz), rz=90, layer=layer + 0.2 if lift else 5))
    return out


def handle(hole, rot, lift=0.0, layer=6):
    return [Item("handle", mesh="handle" if lift else "handle_body", at=(hole[0], hole[1], TOP + I["gear_t"] + lift), rz=rot, layer=layer)]


def knob(hole, rot, big=False, lift=0.0, layer=8):
    r, face, loc = (I["big_knob_r"], I["gear_t"], -90) if big else (I["knob_r"], I["gear_t"] + I["handle_t"], 180)
    a = math.radians(rot + loc)
    at = (hole[0] + r * math.cos(a), hole[1] + r * math.sin(a), TOP + face + I["body_l"] + I["seat"] + lift)
    return [Item("knob", mesh="knob" if lift else "knob_body", at=at, layer=layer)]


def state(s=0.0, small=None, big=None, handle_on=False, knob_on=False, pins=2, bar_on=True, with_board=True, **k):
    """the whole device. small / big: hole name ("h15" / "h30") of the gear that is on the board"""
    it = board() if with_board else []
    if bar_on:
        it += bar(s, **k) + guides(pins)
    for z, h in ((15, small), (30, big)):
        if h:
            rot = I["st15" if h == "h15" else "st30"] + (turn(z, s) if s else 0)
            it += gear(z, I[h], rot)
            if handle_on and z == 15:
                it += handle(I[h], rot)
            if knob_on:
                it += knob(I[h], rot, big=z == 30)
    return it


# ---------------------------------------------------------------- projection
def camera(view):
    el, az = view
    return FG._rx(-(90 - el)) @ FG._rz(-az)


LIGHT = np.array([-0.35, 0.55, 0.76]) / np.linalg.norm([-0.35, 0.55, 0.76])
FCACHE = os.path.join(TMP, "facets.pkl")
_FAC = pickle.load(open(FCACHE, "rb")) if os.path.exists(FCACHE) and os.path.getmtime(FCACHE) > os.path.getmtime(os.path.join(TMP, "meshes.pkl")) else {}


class Proj:
    def __init__(self, items, view=VIEW):
        self.R = camera(view)
        n = len(_FAC)
        self.recs = [self._rec(it) for it in items]
        if len(_FAC) > n:
            pickle.dump(_FAC, open(FCACHE, "wb"))
        self.recs = [r for r in self.recs if r["facets"]]

    def _rec(self, it):
        """facets of one part: worked out once per mesh, turn and view, then moved to the part's place"""
        key = (it.mesh, it.marks, tuple(np.round(self.R @ it.R(), 6).ravel()), tuple(np.round(it.R(), 6).ravel()))
        if key not in _FAC:
            _FAC[key] = self._facets(it)
        c = self.R @ it.at
        mv = lambda g: translate(g, c[0], c[1])
        col = lambda v: INK if v is None else PAPER if v < 0 else FG._shade(it.colour, v)
        depth, facets, sil = _FAC[key]
        return {"it": it, "depth": depth + c[2], "facets": [(d + c[2], mv(u), col(v), fl) for d, u, v, fl in facets], "sil": mv(sil) if sil is not None else None}

    def _facets(self, it):
        V, Fc = meshes()[it.mesh]
        W = V @ it.R().T
        Cc = W @ self.R.T
        tri, ltri, wtri = Cc[Fc], V[Fc], W[Fc]
        n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        ln = np.cross(ltri[:, 1] - ltri[:, 0], ltri[:, 2] - ltri[:, 0])
        wn = np.cross(wtri[:, 1] - wtri[:, 0], wtri[:, 2] - wtri[:, 0])
        nn = np.linalg.norm(n, axis=1)
        ok = nn > 1e-9
        tri, n, ltri = tri[ok], n[ok] / nn[ok][:, None], ltri[ok]
        ln, wn = ln[ok] / nn[ok][:, None], wn[ok] / nn[ok][:, None]
        fr = n[:, 2] > 1e-3
        tri, n, ltri, ln, wn = tri[fr], n[fr], ltri[fr], ln[fr], wn[fr]
        groups = {}
        iz = INKZ.get(it.mesh) if it.marks else None
        for i in range(len(tri)):
            flat = bool(ln[i][2] > 0.95)
            z = float(ltri[i][:, 2].mean())
            ink = iz is not None and flat and abs(z - iz) < 0.03
            if it.mesh == "bar" and it.marks and ln[i][1] < -0.95 and abs(float(ltri[i][:, 1].mean()) - (I["y_back"] + I["front_d"])) < 0.05:
                ink = True
            key = tuple(np.round(n[i] * 12).astype(int)) + ((round(z, 1),) if flat else (None,)) + (ink,)
            groups.setdefault(key, []).append(i)
        facets = []
        for key, idx in groups.items():
            A = polygons(tri[idx][:, :, :2])
            A = A[area(A) > 1e-6]
            if not len(A):
                continue
            u = union_all(buffer(A, 0.02, quad_segs=1, join_style="bevel")).buffer(-0.02, join_style=2)
            nw = wn[idx].mean(0)
            nw /= max(np.linalg.norm(nw), 1e-9)
            top = 1e5 if key[3] is not None and nw[2] > 0.95 and abs(float(W[Fc][:, :, 2].max()) - float(wtri[ok][fr][idx][:, :, 2].mean())) < 0.05 else 0.0
            facets.append((float(tri[idx][:, :, 2].mean()) + top, u, None if key[-1] else max(0.0, float(nw @ LIGHT)), key[3] is not None and not key[-1]))
        sil = unary_union([f[1].buffer(0.05, join_style=2) for f in facets]).buffer(-0.05, join_style=2) if facets else None
        if it.mesh in I["arrows"]:        # the cut-through arrow, shown white so that it reads on every ground
            q = np.array([(a, b, I["gear_t"]) for a, b in I["arrows"][it.mesh]]) @ it.R().T @ self.R.T
            facets.append((1e6, polygons(q[:, :2]), -1.0, True))
        return float(Cc[:, 2].mean()), facets, sil

    def p(self, xyz):
        c = np.array(xyz, float) @ self.R.T
        return float(c[0]), float(c[1])


class Frame:
    """maps projected mm (y up) to figure mm (y down)"""

    def __init__(self, proj, region, box):
        self.P = proj
        x0, y0, x1, y1 = region
        bx, by, bw, bh = box
        self.s = min(bw / (x1 - x0), bh / (y1 - y0))
        ww, hh = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.ox, self.oy = bx + (bw - ww) / 2, by + (bh - hh) / 2 + hh
        self.x0, self.y0 = x0, y0
        self.clip = None

    def f(self, x, y):
        return self.ox + self.s * (x - self.x0), self.oy - self.s * (y - self.y0)

    def w(self, xyz):
        return self.f(*self.P.p(xyz))

    def d(self, poly):
        out = []
        for g in getattr(poly, "geoms", [poly]):
            if g.is_empty or not hasattr(g, "exterior"):
                continue
            g = g.simplify(0.05)
            if not hasattr(g, "exterior"):
                continue
            for ring in [g.exterior] + list(g.interiors):
                out.append("M" + " L".join("%.2f,%.2f" % self.f(x, y) for x, y in ring.coords) + " Z")
        return " ".join(out)

    def draw(self, lw=0.3, only=None):
        o = []
        for r in sorted(self.P.recs, key=lambda r: (r["it"].layer, r["depth"])):
            if only is not None and not only(r["it"]):
                continue
            op = ' fill-opacity="0.3" stroke-opacity="0.45"' if r["it"].ghost else ""
            for dep, u, col, flat in sorted(r["facets"], key=lambda f: f[0]):
                d = self.d(u)
                if not d:
                    continue
                o.append(f'<path d="{d}" fill="{col}" stroke="{col}" stroke-width="0.1" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
                if flat and u.area * self.s * self.s > 4.0:
                    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw * 0.55:.2f}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
            o.append(f'<path d="{self.d(r["sil"])}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" fill-rule="evenodd"{op}/>')
        return "".join(o)


def region(proj, pad=0.0, only=None):
    b = unary_union([r["sil"] for r in proj.recs if only is None or only(r["it"])]).bounds
    return (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)


def frame(items, box, view=VIEW, reg=None, pad=1.0):
    P = Proj(items, view)
    return Frame(P, reg or region(P, pad), box)


_N = [0]


def clip(body, x, y, w, h, r=1.5, border=True, fill="#ffffff"):
    _N[0] += 1
    i = f"k{_N[0]}"
    q = f'x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}"'
    return (f'<defs><clipPath id="{i}"><rect {q}/></clipPath></defs><rect {q} fill="{fill}"/><g clip-path="url(#{i})">{body}</g>'
            + (f'<rect {q} fill="none" stroke="{INK}" stroke-width="0.45"/>' if border else ""))


def zoom(cx, cy, r, inner, src=None, fill="#ffffff"):
    _N[0] += 1
    i = f"z{_N[0]}"
    o = ""
    if src:
        a = math.atan2(src[1] - cy, src[0] - cx)
        o = (f'<path d="M{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f} L{src[0]:.2f},{src[1]:.2f}" stroke="#ffffff" stroke-width="1"/>'
             f'<path d="M{cx + r * math.cos(a):.2f},{cy + r * math.sin(a):.2f} L{src[0]:.2f},{src[1]:.2f}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>')
    c = f'cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"'
    return (o + f'<defs><clipPath id="{i}"><circle {c}/></clipPath></defs><circle {c} fill="{fill}"/><g clip-path="url(#{i})">{inner}</g>'
            f'<circle {c} fill="none" stroke="{INK}" stroke-width="0.6"/>')


# ---------------------------------------------------------------- 2D helpers (figure mm)
def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{html.escape(s)}</text>')


def tw(s, size=LAB):
    from comic import cap_w
    return cap_w(s, size) * 1.03


def label(x, y, s, size=LAB, anchor="middle", weight=700):
    w = tw(s, size)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0 - 0.4:.2f}" y="{y - size * 0.9:.2f}" width="{w + 0.8:.2f}" height="{size * 1.16:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.92"/>'
            + text(x, y, s, size, anchor, weight))


def boxed(x, y, s, size=LAB + 0.3, colour=INK, fill="#ffffff"):
    """a number in a white box (names a hole's triangle); (x, y) is its centre"""
    w, h = tw(s, size) + 2.4, size * 1.35
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.1" fill="{fill}" stroke="{colour}" stroke-width="0.5"/>'
            + text(x, y + size * 0.36, s, size, weight=800, colour=colour))


def leader(x0, y0, x1, y1, dot=True):
    return (f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="#ffffff" stroke-width="1.0"/>'
            f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{INK}" stroke-width="0.4"/>'
            + (f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="0.65" fill="{INK}" stroke="#ffffff" stroke-width="0.25"/>' if dot else ""))


def arrow(x0, y0, x1, y1, w=0.95, hs=3.0, colour=INK, dash=None):
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs * 0.55:.2f},{by + ux * hs * 0.55:.2f} L{bx + uy * hs * 0.55:.2f},{by - ux * hs * 0.55:.2f} Z"
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 1.0:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{colour}" stroke-width="{w:.2f}"{da}/><path d="{head}" fill="{colour}"/>')


def poly_arrow(pts, w=1.0, hs=4.0, colour=INK):
    """a curved arrow through pts, head at the last point"""
    (x1, y1) = pts[-1]
    k = next((j for j in range(len(pts) - 2, -1, -1) if math.hypot(pts[j][0] - x1, pts[j][1] - y1) >= hs * 0.9), 0)
    bx, by = pts[k]
    L = math.hypot(x1 - bx, y1 - by) or 1
    ux, uy = (x1 - bx) / L, (y1 - by) / L
    head = f"M{x1:.2f},{y1:.2f} L{x1 - ux * hs - uy * hs * 0.55:.2f},{y1 - uy * hs + ux * hs * 0.55:.2f} L{x1 - ux * hs + uy * hs * 0.55:.2f},{y1 - uy * hs - ux * hs * 0.55:.2f} Z"
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts[:k + 1])
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.1:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linejoin="round"/><path d="{head}" fill="{colour}"/>')


def turn_arrow(Fr, centre, r, a0, a1, w=1.0, hs=4.0, colour=INK):
    """an arrow round `centre` (use-frame point) at radius r, from angle a0 to a1 (degrees, a1 < a0 = clockwise from above)"""
    n = 40
    pts = [Fr.w((centre[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), centre[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), centre[2]))
           for i in range(n + 1)]
    return poly_arrow(pts, w, hs, colour)


def flat_turn(cx, cy, r, a0, a1, w=1.0, hs=4.0, colour=INK):
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / 40))) for i in range(41)]
    return poly_arrow(pts, w, hs, colour)


def chip(x, y, qty, name, col):
    """'new in this step': ×N name with the part's colour; (x, y) top left. Returns (svg, width)"""
    t = f"×{qty} {name}"
    w = tw(t) + 5.6
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="5.0" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x + 1.0:.2f}" y="{y + 1.2:.2f}" width="2.6" height="2.6" rx="0.5" fill="{col}" stroke="{INK}" stroke-width="0.25"/>'
            + text(x + 4.4, y + 3.85, t, anchor="start")), w


def badge(x, y, s, r=3.2, fill="#ffffff", colour=PLUM, size=5.0):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{colour}" stroke-width="0.6"/>'
            + text(x, y + size * 0.36, s, size=size, weight=800, colour=colour))


def tick_box(x, y, s=6.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'


def hand(x, y, s=1.0, ang=0.0, kind="pinch", cuff=None, skin=SKIN):
    """THE hand of this booklet (one drawing at three grips), cut at the wrist by a sleeve cuff. (x, y): the grip point; the
    arm goes off along `ang` (deg, 0 = to the right, 90 = up). s = 1: about 17 mm long.
    pinch: thumb and finger round a knob or a pin; flat: fingers laid flat on an edge, thumb below; point: one finger out."""
    segs = {"pinch": [((7.5, 0.4), (12.2, 0), 6.2), ((6.0, -2.6), (2.0, -3.6), 2.5), ((2.0, -3.6), (-0.6, -1.7), 2.3),
                      ((6.0, 2.6), (1.0, 2.3), 2.6), ((7.6, -2.4), (4.2, -4.4), 2.4)],
            "flat": [((7.5, 0), (12.5, 0), 6.6), ((6.5, -3.0), (0.2, -3.5), 2.1), ((6, -1.0), (-1.4, -1.2), 2.1),
                     ((6, 1.0), (-1.2, 1.1), 2.1), ((6.5, 2.9), (0.4, 3.3), 2.0), ((9, 3.2), (4.8, 6.2), 2.4)],
            "point": [((7.5, 0.4), (12.2, 0), 6.2), ((6.0, -1.6), (-0.2, -0.6), 2.3), ((6.6, 0.8), (3.4, 1.0), 2.4),
                      ((6.8, 2.8), (4.0, 3.0), 2.4), ((8, -3), (4.6, -3.6), 2.3)]}[kind]
    line = lambda a, b, w, c: f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>'
    lw = 0.42 / s
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang:.1f}) scale({s:.3f})">']
    o += [line(a, b, w + 2 * lw, INK) for a, b, w in segs] + [line(a, b, w, skin) for a, b, w in segs]
    if kind == "flat":
        o += [f'<path d="M{x0},{yy} L6.6,{yy}" stroke="{INK}" stroke-width="{lw:.2f}" stroke-linecap="round"/>' for x0, yy in ((-0.6, -2.35), (-1.4, 0), (-0.4, 2.2))]
    else:
        o += [f'<path d="M4.6,-1.3 q1.4,0.6 1.6,1.6" stroke="{INK}" stroke-width="{lw:.2f}" fill="none" stroke-linecap="round"/>']
    o.append(f'<rect x="12.4" y="-4.3" width="5.2" height="8.6" rx="1.2" fill="{cuff or SKY}" stroke="{INK}" stroke-width="{lw:.2f}"/></g>')
    return "".join(o)


def eye(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-4.6,0 Q0,-4.4 4.6,0 Q0,4.4 -4.6,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle r="1.8" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/><circle r="0.75" fill="{INK}"/></g>')


def coil(x, base, w, rel="../../../design/style/assets.svg"):
    """Coil, w mm long (one snail-length when w is the scale's 30 mm): the asset symbol; its body is 106 of its 120 units"""
    W = w * 120 / 106.0
    H = W * 80 / 120
    return f'<use href="{rel}#coil-idle" x="{x - W * 10 / 120:.2f}" y="{base - H * 72 / 80:.2f}" width="{W:.2f}" height="{H:.2f}"/>'


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">{t}{body}</svg>')
