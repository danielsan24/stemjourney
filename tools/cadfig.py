#!/usr/bin/env python3
"""Step pictures from the real CAD parts: the shared drawing helper of the activity cards (LESSONS 101).

A picture is made of real build123d solids, posed with the CAD's own numbers, drawn with flat fills and Ink outlines.
Hidden surfaces are removed exactly, facet by facet, also between parts that pass through each other: nobody sets a
drawing order by hand. All output is SVG in mm (1 unit = 1 mm at print size) with a <title> as alt text.

WORKED EXAMPLE (content/XX+1/illustrations/make_figs.py; run it from the repository root with .venv/bin/python)

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
    import cadfig as C
    P = C.Parts("XX+1")                                                   # mesh cache: scratch/XX+1/fig_tmp/
    M = P.cad("experiments/XX+1/cad/xx_plus_1.py")                        # imported only when something is not cached
    TOP = P.num("top", lambda: M.TOP)                                     # a number of the CAD, cached too
    P.add("board", lambda: M.board(), C.SKY, marks=[TOP - 0.6])           # marks: floor heights of the cut numbers
    P.add("pin", lambda: M.pin("M"), C.PLUM, id="pin_M", label="pin")     # id: the part id of contract.json
    man = C.Manifest(HERE)                                                # figures.json, for tools/precheck.py
    sc = C.Scene(P); board = sc.put("board"); pin = sc.put("pin", at=(0, 15, TOP + 40))
    pic = C.Picture("step-1", "The pin goes into the hole of the board.", size="3col", page=2, kind="build", step=1,
                    state=["board", "pin"], new=[("pin", 1)], shows_answer=False, hides="nothing: no result yet")
    fr = pic.scene(sc, view=(50, -20))
    pic.arrow(fr, pin.pt((0, 0, -30)), board.feat("hole 15"), "board.hole 15")    # its gap to the target is recorded
    pic.save(man); man.write()

Then LOOK at it: .venv/bin/python tools/render.py png <svg> --out scratch/XX+1/step-1.png

PARTS      Parts(id).add(name, shape or callable, colour, marks=, decals=, id=, label=). A callable is run only when the
           CAD file, any project module it imported, or the callable's own code changed. marks: what is inked, a number
           (up-facing faces at that own z) or ("-y", value) / ("+x", value) ... (faces with that normal at that value) or
           f(normal, centre) -> bool. halo=C.PAPER: a white rim round them (default none). decals: [(points, colour)] flat shapes laid on a face, e.g. a white arrow over a cut-through.
           .sub(new, of, [planes]) a piece of a part (seldom needed: hidden surfaces are exact). .features(path): features.json.
           Bought things: C.cylinder, C.cup, C.block, C.turned give simple solids; add them with id=None (not a printed part).
SCENE      sc.put(name, at=(x,y,z), rz=deg, tilt=[("x",deg),...], colour=, ghost=, see=, layer=, cut=) -> Item.
           Order: rz about the own z first, then the tilts about the world axes, then the move to `at`.
           ghost: "it was / will be here" (pale, dashed). see: a see-through wall. layer: a manual override; a higher layer is
           drawn over every lower one, whatever the depth (default 0; normally never needed). item.pt(own xyz) and
           item.feat("name") give world points. sc.copy() for the next step. sc.line(p, q) a dashed axis hidden by the parts.
           sc.explode([items], gap=) spreads items upwards, with their axis. sc.cut(point, normal) cuts every part not put with
           cut=False and takes away the side the normal points to; cut faces are pale and hatched. sc.water(solid) see-through water.
FRAME      pic.scene(sc, view, room=, crop=(world point, half width in mm)) -> Frame. view = (elevation, azimuth) in degrees:
           (90, 0) from above, (0, 0) from the front (-y); azimuth > 0 shows the right side (+x), < 0 the left side. fr.w(world point) -> (x, y) in the picture.
           fr.shows(world point): False when a part hides it. Use the SAME view for one device through a whole card.
PICTURE    sizes: "3col" 56 x 42, "2col" 84 x 56, "wide" 174 x 60, "front" 174 x 110 mm, or (w, h). new=[(part, n)] draws the
           "new in this step" chips on top and fills new_parts. pic.top: free from this y on. pic.arrow, pic.turn, pic.pointer,
           pic.zoom (pass None for `fr` to leave out the ring and leader); pic.add(svg) takes any helper below, drawn over the scene. pic.save prints a WARNING for text that leaves the picture,
           texts on top of each other, text on an arrow tip, a named target that is hidden, a part in `state` that cannot be seen,
           an arrow shorter than 5 mm (lift the part more, or crop closer).
2D (mm)    text label boxed badge word leader arrow curve_arrow flat_turn hand eye tick_box tick cross water ruler dim chip.
           Text is 3.9 mm (11.06 pt); a size under 11 pt raises an error.

Self-test: .venv/bin/python tools/cadfig.py --selftest   ->  scratch/cadfig/selftest.svg and .png (a contact sheet)
"""
import functools
import hashlib
import html
import importlib
import json
import math
import os
import pickle
import re
import sys
import zlib

import numpy as np
import shapely
from shapely import STRtree
from shapely.geometry import Point, Polygon, box as sbox
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import figure as FG  # noqa: E402

INK, PAPER, MIST = FG.PALETTE["ink"], FG.PALETTE["paper"], FG.PALETTE["mist"]
SKY, LEAF, SUN, CORAL, PLUM = (FG.PALETTE[k] for k in ("sky", "leaf", "sun", "coral", "plum"))
GREY, PALE = "#e3e6ea", "#eef1f4"
BG = "#f5f7f9"
WATER, WATER_TOP, WATER_LINE = "#8ec5ea", "#c4e2f5", "#2f6fb0"
GLASS = "#dcebf3"
SKIN, SKIN_CHILD = "#8d5b3d", "#e9b98f"  # the grown-up's hand and the child's hand: the same pair on every card
GROWN, CHILD = "#9cc0e4", "#a8d8b9"       # sleeve cuffs: the grown-up's hand, the child's hand
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
PT = 72 / 25.4
LAB = 3.9                                 # 11.06 pt
MIN_PT = 11.0
SIZES = {"3col": (56.0, 42.0), "2col": (84.0, 56.0), "wide": (174.0, 60.0), "front": (174.0, 110.0)}
LIGHT = np.array([-0.35, 0.62, 0.70]) / np.linalg.norm([-0.35, 0.62, 0.70])      # from the reader's upper left (camera frame)
LEVELS = 8                                # flat shades per colour
SMOOTH_DEG = 25.0                         # faces that meet at less than this get no line between them
EPS = 0.03                                # mm of depth: closer than this counts as touching
VERSION = 8                               # part of the cache key: raise it when the mesh or face code changes


# ================================================================ parts: solids -> planar faces, cached
def _code_key(fn):
    """changes when the callable's own code, defaults or simple captured values change"""
    def walk(c):
        out = [c.co_code.hex(), repr(c.co_names)]
        for k in c.co_consts:
            out += walk(k) if hasattr(k, "co_code") else [repr(k)]
        return out
    if isinstance(fn, functools.partial):
        return f"{_code_key(fn.func)}|{fn.args!r}|{sorted(fn.keywords.items())!r}"
    if not hasattr(fn, "__code__"):
        return repr(getattr(fn, "__qualname__", type(fn)))
    simple = (int, float, str, bool, tuple, type(None))
    cells = [c.cell_contents for c in (fn.__closure__ or ())]
    cap = [repr(v) for v in list(fn.__defaults__ or ()) + cells if isinstance(v, simple)]
    return hashlib.md5("|".join(walk(fn.__code__) + cap).encode()).hexdigest()


class _LazyCad:
    def __init__(self, path):
        self.__dict__["_path"], self.__dict__["_mod"] = path, None

    def _load(self):
        if self._mod is None:
            d, f = os.path.split(self._path)
            sys.path.insert(0, d)
            self.__dict__["_mod"] = importlib.import_module(os.path.splitext(f)[0])
        return self._mod

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return getattr(self._load(), name)


def _planes_faces(V, F, marks):
    """[(polygon in the plane (u, v), O, U, V, N, patch, kind)] of a triangle mesh: coplanar triangles become one face,
    faces that meet smoothly share a patch number (no line is drawn inside a patch)"""
    import trimesh
    m = trimesh.Trimesh(V, F, process=True)
    m.update_faces(m.nondegenerate_faces())
    m.merge_vertices(digits_vertex=5)
    n = len(m.faces)
    ang = m.face_adjacency_angles
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components

    def comps(limit):
        e = m.face_adjacency[ang < math.radians(limit)]
        return connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False)[1]
    flat, patch = comps(0.1), comps(SMOOTH_DEG)
    tri, nor, ar = m.triangles, m.face_normals, m.area_faces
    order = np.argsort(flat, kind="stable")
    groups = np.split(order, np.flatnonzero(np.diff(flat[order])) + 1)
    out, gid = [], []

    def one(idx):
        big = idx[np.argmax(ar[idx])]
        N, O = nor[big], tri[big][0]
        dev = np.abs((tri[idx].reshape(-1, 3) - O) @ N).max()
        if dev > 0.001 and len(idx) > 1:                       # not flat after all: single triangles
            for i in idx:
                one(np.array([i]))
            return
        U = tri[big][1] - O
        U = U / np.linalg.norm(U)
        W = np.cross(N, U)
        q = tri[idx] - O
        uv = np.stack([q @ U, q @ W], axis=-1)
        ps = shapely.polygons(uv)
        ps = ps[shapely.area(ps) > 1e-7]
        if not len(ps):
            return
        g = ps[0] if len(ps) == 1 else _polys(shapely.buffer(shapely.union_all(shapely.buffer(ps, 0.002, join_style="mitre")), -0.002, join_style="mitre"))
        if shapely.area(ps).sum() - g.area > 0.01:             # GEOS can return nothing when it shrinks a sound polygon
            r = _polys(shapely.union_all(ps, grid_size=1e-4))
            if r.area - g.area > 0.01 + 0.004 * r.length:      # more than rounding is gone: take the plain union
                g = r
        if g.is_empty:
            return
        c = tri[idx].reshape(-1, 3).mean(0)
        out.append((g, O, U, W, N, int(patch[big]), "mark" if any(_is_mark(k, N, c) for k in marks) else "face"))
        gid.append((int(flat[idx[0]]), c))
    for idx in groups:
        one(idx)
    floors = {g[0]: f for g, f in zip(gid, out) if f[6] == "mark"}        # the low walls round a mark are inked with its floor
    near = {}
    for a, b in flat[m.face_adjacency]:
        if a != b:
            near.setdefault(int(a), set()).add(int(b))
            near.setdefault(int(b), set()).add(int(a))
    for i, ((g, c), f) in enumerate(zip(gid, out)):
        if f[6] == "face" and any(abs(floors[k][4] @ f[4]) < 0.3 and 0 < (c - floors[k][1]) @ floors[k][4] < 1.2 for k in near.get(g, ()) if k in floors):
            out[i] = f[:6] + ("mark",)
    return np.asarray(m.vertices), np.asarray(m.faces), out


def _is_mark(k, N, c):
    if callable(k):
        return bool(k(N, c))
    if isinstance(k, (tuple, list)):
        s, v = k
        a = "xyz".index(s[-1])
        return N[a] * (-1 if s[0] == "-" else 1) > 0.95 and abs(c[a] - v) < 0.05
    return N[2] > 0.95 and abs(c[2] - k) < 0.05


def _polys(g):
    """only the polygons of a geometry"""
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    return unary_union([q for q in getattr(g, "geoms", []) if q.geom_type in ("Polygon", "MultiPolygon")]) if hasattr(g, "geoms") else Polygon()


def _and(a, b):
    """polygons common to a and b; pieces that are not quite valid are mended first"""
    try:
        return _polys(shapely.intersection(a, b))
    except shapely.errors.GEOSException:
        return _polys(shapely.intersection(_polys(shapely.make_valid(a)), b, grid_size=1e-4))


def _minus(g, front):
    """g without the pieces in front of it. GEOS can fail, or silently return nothing, on needle-thin pieces, so each result
    is checked by its area (never less than g minus everything in front) and the next way is tried"""
    best = None
    for way in range(4):
        try:
            if way < 2:
                u = shapely.buffer(shapely.union_all(front, grid_size=1e-4), 0.002, join_style="mitre")
                r = shapely.difference(g, u, grid_size=1e-4 if way == 0 else None)
            else:
                k = 1e-4 if way == 2 else 1e-3
                u = unary_union([shapely.buffer(_polys(shapely.make_valid(q)), 0.002, quad_segs=1) for q in front])
                r = shapely.difference(shapely.set_precision(shapely.make_valid(g), k), shapely.set_precision(u, k), grid_size=k)
        except shapely.errors.GEOSException:
            continue
        least = g.area - shapely.area(shapely.union_all(front, grid_size=1e-4)) - 0.004 * u.length - 1e-3
        if least <= r.area <= g.area + 1e-3:
            return r
        best = r if best is None or r.area > best.area else best
    return best if best is not None else g


class Parts:
    """the registry of a card's parts; see the module docstring"""

    def __init__(self, eid, tmp=None):
        self.eid, self.tmp = eid, tmp or os.path.join(ROOT, "scratch", eid, "fig_tmp")
        os.makedirs(self.tmp, exist_ok=True)
        self.defs, self._mesh, self._feat, self.cads = {}, {}, {}, []

    # ---- sources and cache
    def cad(self, path):
        p = path if os.path.isabs(path) else os.path.join(ROOT, path)
        if not os.path.exists(p):
            raise FileNotFoundError(p)
        self.cads.append(p)
        f = os.path.join(os.path.dirname(p), "features.json")
        if os.path.exists(f):
            self.features(f)
        return _LazyCad(p)

    def features(self, path):
        for f in json.load(open(path if os.path.isabs(path) else os.path.join(ROOT, path), encoding="utf-8")):
            if f.get("xyz") is not None:
                self._feat.setdefault(f["part"], []).append((f["feature"], tuple(map(float, f["xyz"]))))

    def _deps(self):
        """the project files this process has imported so far (CAD files and what they import), with their times"""
        fs = set(self.cads)
        for m in list(sys.modules.values()):
            f = getattr(m, "__file__", None)
            if f and os.path.abspath(f).startswith(os.path.join(ROOT, "experiments")):
                fs.add(os.path.abspath(f))
        fs.add(os.path.join(HERE, "cadlib.py"))
        return {f: os.path.getmtime(f) for f in fs if os.path.exists(f)}

    def _cached(self, name, key, make):
        path = os.path.join(self.tmp, re.sub(r"[^\w.+-]", "_", name) + ".pkl")
        try:
            with open(path, "rb") as fh:
                c = pickle.load(fh)
            if c["key"] == key and set(self.cads) <= set(c["deps"]) and all(os.path.exists(f) and os.path.getmtime(f) == t for f, t in c["deps"].items()):
                return c["val"]
        except (OSError, EOFError, KeyError, pickle.PickleError, AttributeError, ImportError):
            pass
        val = make()
        with open(path + ".new", "wb") as fh:
            pickle.dump({"key": key, "deps": self._deps(), "val": val}, fh)
        os.replace(path + ".new", path)
        return val

    def num(self, name, fn):
        """a number (or any plain value) of the CAD, cached like a mesh: P.num("top", lambda: M.TOP)"""
        return self._cached("num." + name, (VERSION, _code_key(fn)), fn)

    # ---- parts
    def add(self, name, shape, colour=GREY, marks=(), decals=(), id="", label=None, tol=0.05, ang=0.2, halo=None):
        """id="" -> the name itself is the contract's part id; id=None -> a bought thing, not listed in figures.json.
        halo: a colour (C.PAPER) for a thin rim round the inked marks, so that they stay clear on a dark part in greyscale"""
        self.defs[name] = dict(shape=shape, colour=colour, marks=list(marks), decals=list(decals), id=name if id == "" else id,
                               label=label or name, tol=tol, ang=ang, halo=halo, planes=None, of=None)
        self._mesh.pop(name, None)
        return name

    def sub(self, name, of, planes, **k):
        """a piece of part `of`: planes = [(point, normal)] in its own frame; the side a normal points to is taken away"""
        d = dict(self.defs[of], of=of, planes=planes)
        d.update(k)
        self.defs[name] = d
        return name

    def faces(self, name):
        """(V, F, faces) in the part's own frame"""
        if name in self._mesh:
            return self._mesh[name]
        if name not in self.defs:
            raise KeyError(f"cadfig: no part '{name}'; registered: {', '.join(self.defs)}")
        d = self.defs[name]
        if d["of"]:
            V, F, fs = self.faces(d["of"])
            out = (V, F, _cut_faces(V, F, fs, [(np.array(p, float), _unit(n)) for p, n in d["planes"]], cap="face"))
        else:
            def make():
                s = d["shape"]() if callable(d["shape"]) and not hasattr(d["shape"], "tessellate") else d["shape"]
                vs, ts = s.tessellate(d["tol"], d["ang"])
                return _planes_faces(np.array([[v.X, v.Y, v.Z] for v in vs], float), np.array(ts, int), d["marks"])
            if callable(d["shape"]) and not hasattr(d["shape"], "tessellate"):
                mk = [_code_key(k) if callable(k) else k for k in d["marks"]]
                out = self._cached("mesh." + name, (VERSION, _code_key(d["shape"]), repr(mk), d["tol"], d["ang"]), make)
            else:
                out = make()
            for pts, col in d["decals"]:
                out = (out[0], out[1], out[2] + [_decal(np.array(pts, float), col, out[0])])
        self._mesh[name] = out
        return out


def _unit(v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def _decal(p, col, V):
    """a flat shape facing away from the middle of the part"""
    N = _unit(np.cross(p[1] - p[0], p[2] - p[1]))
    for i in range(2, len(p) - 1):
        if np.linalg.norm(N) > 0.5:
            break
        N = _unit(np.cross(p[i] - p[0], p[i + 1] - p[i]))
    if N @ (p.mean(0) - (V.min(0) + V.max(0)) / 2) < 0:
        N = -N
    U = _unit(p[1] - p[0])
    W = np.cross(N, U)
    q = p - p[0]
    return (Polygon(np.stack([q @ U, q @ W], -1)), p[0], U, W, N, -1, "decal:" + col)


def _half(a, b, c, L=1e4):
    """the part of the plane where a x + b y + c > 0, as a big polygon (None: nowhere, True: everywhere)"""
    k = math.hypot(a, b)
    if k < 1e-9:
        return True if c > 0 else None
    n = np.array([a, b]) / k
    p = -c / k * n
    t = np.array([-n[1], n[0]])
    return Polygon([p - L * t, p + L * t, p + L * t + L * n, p - L * t + L * n])


def _cut_faces(V, F, faces, planes, cap="cut"):
    """faces with the side each plane's normal points to taken away, and the cut faces (caps) added"""
    import trimesh
    out = list(faces)
    for k, (P0, N0) in enumerate(planes):
        P0 = P0 + N0 * 1.3e-3                       # never exactly through a vertex
        keep = []
        for f in out:
            g, O, U, W, N, pa, kind = f
            h = _half(-(U @ N0), -(W @ N0), -((O - P0) @ N0))
            if h is None:
                continue
            if h is not True:
                g = _and(g, h)
                if g.is_empty:
                    continue
            keep.append((g, O, U, W, N, pa, kind))
        sec = trimesh.Trimesh(V, F, process=False).section(plane_origin=P0, plane_normal=N0)
        if sec is not None:
            p2, T = sec.to_2D() if hasattr(sec, "to_2D") else sec.to_planar()
            O, U, W = T[:3, 3], T[:3, 0], T[:3, 1]
            for g in p2.polygons_full:
                for j, (P1, N1) in enumerate(planes):
                    if j != k:
                        h = _half(-(U @ N1), -(W @ N1), -((O - P1) @ N1))
                        g = Polygon() if h is None else g if h is True else _and(g, h)
                if not g.is_empty:
                    keep.append((g, O, U, W, N0, -100 - k, cap))
        out = keep
    return out


# ---- simple solids for bought or household things (axis = z, bottom at z = 0)
def cylinder(d, h, hole=0.0):
    from build123d import Align, Cylinder
    a = (Align.CENTER, Align.CENTER, Align.MIN)
    c = Cylinder(d / 2, h, align=a)
    return c - Cylinder(hole / 2, h, align=a) if hole else c


def block(x, y, z):
    from build123d import Align, Box
    return Box(x, y, z, align=(Align.CENTER, Align.CENTER, Align.MIN))


def turned(profile):
    """a turned solid from [(radius, z), ...], a closed outline on one side of the axis"""
    from build123d import Axis, Plane, Polygon as BPoly, revolve
    return revolve(Plane.XZ * BPoly(*profile, align=None), Axis.Z)


def cup(d, h, wall=2.0, floor=None, d_bottom=None):
    """an open vessel: glass, jar, tub, beaker (d_bottom: narrower or wider at the bottom)"""
    r, b, f = d / 2, (d_bottom or d) / 2, floor or wall
    rf = b + (r - b) * f / h
    return turned([(0, 0), (b, 0), (r, h), (r - wall, h), (rf - wall, f), (0, f)])


def cup_water(d, h, level, wall=2.0, floor=None, d_bottom=None):
    """the water in cup(...) up to z = level; its sides stay 0.05 mm off the wall"""
    r, b, f = d / 2, (d_bottom or d) / 2, floor or wall
    at = lambda z: b + (r - b) * z / h - wall - 0.05
    return turned([(0, f + 0.05), (at(f), f + 0.05), (at(level), level), (0, level)])


# ================================================================ scene
_AX = {"x": lambda c, s: [[1, 0, 0], [0, c, -s], [0, s, c]], "y": lambda c, s: [[c, 0, s], [0, 1, 0], [-s, 0, c]],
       "z": lambda c, s: [[c, -s, 0], [s, c, 0], [0, 0, 1]]}


class Item:
    def __init__(self, parts, name, at=(0, 0, 0), rz=0.0, tilt=(), colour=None, ghost=False, see=False, layer=0, cut=True, marks=True, water=False):
        self.parts, self.name, self.at, self.rz, self.tilt = parts, name, np.array(at, float), rz, list(tilt)
        self.colour = colour or parts.defs[name]["colour"]
        self.ghost, self.see, self.layer, self.cut, self.marks, self.water = ghost, see, layer, cut, marks, water

    @property
    def R(self):
        M = np.eye(3)
        for ax, deg in [("z", self.rz)] + self.tilt:
            a = math.radians(deg)
            M = np.array(_AX[ax](math.cos(a), math.sin(a)), float) @ M
        return M

    def pt(self, xyz):
        """own point -> world point"""
        return tuple(float(v) for v in self.R @ np.array(xyz, float) + self.at)

    def feat(self, start, part=None):
        """world point of a named point of features.json (the start of its name is enough)"""
        part = part or next((k for k in (self.name, self.parts.defs[self.name]["id"], self.parts.defs[self.name]["of"]) if k in self.parts._feat), self.name)
        fs = self.parts._feat.get(part, [])
        hit = [v for n, v in fs if n == start] or [v for n, v in fs if n.startswith(start)]
        if not hit:
            raise KeyError(f"cadfig: part '{part}' has no feature '{start}'; it has: {', '.join(n for n, _ in fs)}")
        return self.pt(hit[0])

    def move(self, dx=0, dy=0, dz=0):
        self.at = self.at + np.array([dx, dy, dz], float)
        return self

    def verts(self):
        return self.parts.faces(self.name)[0] @ self.R.T + self.at

    def bounds(self):
        v = self.verts()
        return v.min(0), v.max(0)


class Scene:
    def __init__(self, parts):
        self.parts, self.items, self.lines, self.cuts = parts, [], [], []

    def copy(self):
        import copy
        s = Scene(self.parts)
        s.items, s.lines, s.cuts = [copy.copy(i) for i in self.items], list(self.lines), list(self.cuts)
        return s

    def put(self, name, **k):
        it = Item(self.parts, name, **k)
        self.items.append(it)
        return it

    def get(self, name, n=0):
        """the n-th item of that name (after a copy(), whose items are new objects)"""
        return [i for i in self.items if i.name == name][n]

    def water(self, solid, name="water", **k):
        """see-through water: a solid (or a callable) in world coordinates"""
        self.parts.add(name, solid, WATER, id=None)
        return self.put(name, water=True, **k)

    def line(self, p, q, colour=INK, w=0.35, dash="1.1 0.8"):
        self.lines.append((np.array(p, float), np.array(q, float), colour, w, dash))

    def cut(self, point, normal):
        self.cuts.append((np.array(point, float), _unit(normal)))

    def explode(self, items, gap=10.0, line=True, start=None):
        """move the items (first = lowest) straight up so that `gap` mm of air is between neighbours; dashed axis through them"""
        z = items[0].bounds()[1][2] if start is None else start
        for it in items[1:]:
            lo, hi = it.bounds()
            it.move(dz=z + gap - lo[2])
            z = z + gap + hi[2] - lo[2]
        if line:
            x, y = items[-1].at[:2]
            self.line((x, y, items[0].bounds()[0][2]), (x, y, items[-1].bounds()[0][2]))


def camera(view):
    if isinstance(view, str):
        return FG.camera(view)
    el, az = view
    return FG._rx(-(90 - el)) @ FG._rz(-az)


def _shade(c, k):
    """FG._shade; a pale colour gets softer shadows, so that glass and white paper do not look grey"""
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    if min(a) < 200:
        return FG._shade(c, k)
    return "#%02x%02x%02x" % tuple(int(v * (0.84 + 0.16 * k)) for v in a)


def _mix(c, k, to=(255, 255, 255)):
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(round(u + (v - u) * k)) for u, v in zip(a, to))


class Proj:
    """a scene seen from one side: planar facets in camera mm (x right, y up, z towards the reader)"""

    def __init__(self, scene, view):
        self.scene, self.view, self.R = scene, view, camera(view)
        self.f = []                    # dicts: g polygon, a b c depth plane (z = a x + b y + c), item, patch, kind, col
        for k, it in enumerate(scene.items):
            V, F, faces = scene.parts.faces(it.name)
            Ri = it.R
            planes = [(Ri.T @ (p - it.at), Ri.T @ n) for p, n in scene.cuts] if it.cut else []
            if planes:
                faces = _cut_faces(V, F, faces, planes)
            C = self.R @ Ri
            o = self.R @ it.at
            for g, O, U, W, N, pa, kind in faces:
                n = C @ N
                if n[2] < 0.01:
                    continue
                O2, U2, W2 = C @ O + o, C @ U, C @ W
                g2 = shapely.transform(g, lambda q, O2=O2, U2=U2, W2=W2: O2[:2] + q[:, :1] * U2[:2] + q[:, 1:2] * W2[:2])
                if g2.area < 1e-5:
                    continue
                if not g2.is_valid:
                    g2 = _polys(shapely.make_valid(g2))
                sh = max(0.0, float(n @ LIGHT))
                sh = round(sh * LEVELS) / LEVELS
                if kind == "mark" and it.marks:
                    col = INK
                elif kind.startswith("decal:"):
                    col = kind[6:]
                elif it.water:
                    col = WATER_TOP if (Ri @ N)[2] > 0.95 and kind != "cut" else WATER
                elif kind == "cut":
                    col = _mix(it.colour, 0.55)
                else:
                    col = _shade(it.colour, sh)
                a, b = -n[0] / n[2], -n[1] / n[2]
                self.f.append(dict(g=g2, a=a, b=b, c=O2[2] - a * O2[0] - b * O2[1], item=k, patch=pa, kind=kind.split(":")[0], col=col))
        if not self.f:
            raise ValueError("cadfig: nothing to draw in this scene")

    def p(self, xyz):
        c = self.R @ np.array(xyz, float)
        return float(c[0]), float(c[1])

    def bounds(self, only=None):
        b = np.array([f["g"].bounds for f in self.f if only is None or only(self.scene.items[f["item"]])])
        for p, q, *_ in (self.scene.lines if only is None else ()):
            for e in (p, q):
                x, y = self.p(e)
                b = np.vstack([b, [x, y, x, y]])
        return b[:, 0].min(), b[:, 1].min(), b[:, 2].max(), b[:, 3].max()

    # ---- hidden surfaces
    def visible(self, region):
        """sets f["v"], the visible part of every facet, for the facets that touch `region`; returns them.
        Opaque facets hide everything behind them. A see-through item (see, ghost, water) is hidden by opaque parts and by
        its own nearer facets, and hides nothing else."""
        items = self.scene.items
        rb = sbox(*region)
        fs = [f for f in self.f if f["g"].intersects(rb)]
        for f in fs:                                            # a 0.00001 mm grid: without it GEOS now and then returns a wrong overlap
            f["g"] = _polys(shapely.set_precision(f["g"], 1e-5))
        fs = [f for f in fs if not f["g"].is_empty]
        gs = np.array([f["g"] for f in fs], object)
        thin = np.array([items[f["item"]].see or items[f["item"]].ghost or items[f["item"]].water for f in fs], bool)
        it = np.array([f["item"] for f in fs])
        lay = np.array([items[f["item"]].layer for f in fs], float)
        pat = np.array([f["patch"] for f in fs])
        dec = np.array([f["kind"] == "decal" for f in fs], bool)
        A, B, D = (np.array([f[k] for f in fs]) for k in "abc")
        tree = STRtree(gs)
        self._tree, self._fs, self._thin = tree, fs, thin
        i, j = tree.query(gs, predicate="intersects")                       # does j hide a part of i ?
        ok = (i != j) & ((~thin[j]) | (it[i] == it[j]))
        i, j = i[ok], j[ok]
        ov = shapely.intersection(gs[i], gs[j], grid_size=1e-5)
        ok = (shapely.area(ov) > 1e-4) & ((it[i] != it[j]) | (pat[i] != pat[j]) | ~shapely.is_empty(shapely.buffer(ov, -0.012)))    # strips of one round face hardly overlap: rounding, not hiding
        i, j, ov = i[ok], j[ok], ov[ok]
        front = [[] for _ in fs]
        if len(i):
            xy, k = shapely.get_coordinates(ov, return_index=True)
            d = (A[j] - A[i])[k] * xy[:, 0] + (B[j] - B[i])[k] * xy[:, 1] + (D[j] - D[i])[k]
            lo, hi = np.full(len(i), np.inf), np.full(len(i), -np.inf)
            np.minimum.at(lo, k, d)
            np.maximum.at(hi, k, d)
            for q in range(len(i)):
                a, b = i[q], j[q]
                if it[a] != it[b] and lay[a] != lay[b]:
                    if lay[b] > lay[a]:
                        front[a].append(ov[q])
                elif it[a] == it[b] and dec[a] != dec[b] and lo[q] > -EPS * 4 and hi[q] < EPS * 4:
                    if dec[b]:
                        front[a].append(ov[q])
                elif hi[q] <= EPS and lo[q] >= -EPS:                         # they lie in one plane: the later part is drawn
                    if it[b] > it[a]:
                        front[a].append(ov[q])
                elif lo[q] >= -EPS:
                    front[a].append(ov[q])
                elif hi[q] > EPS:                                            # they cross: only the nearer side hides
                    h = _half(A[b] - A[a], B[b] - B[a], D[b] - D[a])
                    if h is not None:
                        front[a].append(ov[q] if h is True else _and(ov[q], h))
        for n, f in enumerate(fs):
            f["v"] = f["g"] if not front[n] else _polys(_minus(f["g"], front[n]))
        return [f for f in fs if f["v"].area > 1e-4]

    def depth_at(self, x, y, skip_thin=True):
        """[(z, facet)] over a camera point, nearest first (after visible())"""
        out = []
        for n in self._tree.query(Point(x, y), predicate="intersects"):
            f = self._fs[n]
            if not (skip_thin and self._thin[n]):
                out.append((f["a"] * x + f["b"] * y + f["c"], n, f))
        return sorted(out, key=lambda t: -t[0])

    def hides(self, xyz, slack=0.6):
        c = self.R @ np.array(xyz, float)
        d = self.depth_at(c[0], c[1])
        return bool(d) and d[0][0] > c[2] + slack


class Frame:
    """a projected scene placed in a box of the picture: camera mm (y up) -> picture mm (y down)"""

    def __init__(self, proj, region, box):
        self.P = proj
        x0, y0, x1, y1 = region
        bx, by, bw, bh = box
        self.box = box
        self.s = min(bw / (x1 - x0), bh / (y1 - y0))
        ww, hh = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.ox, self.oy, self.x0, self.y0 = bx + (bw - ww) / 2, by + (bh - hh) / 2 + hh, x0, y0
        m = 1.0 / self.s
        a, b = self.inv(bx, by + bh), self.inv(bx + bw, by)
        self.region = (a[0] - m, a[1] - m, b[0] + m, b[1] + m)
        self.vis = None

    def f(self, x, y):
        return self.ox + self.s * (x - self.x0), self.oy - self.s * (y - self.y0)

    def inv(self, X, Y):
        return (X - self.ox) / self.s + self.x0, (self.oy - Y) / self.s + self.y0

    def w(self, xyz):
        """world point -> picture (x, y)"""
        return self.f(*self.P.p(xyz))

    def shows(self, xyz):
        """is this world point on top (no opaque part more than 0.6 mm in front of it)?"""
        self._see()
        return not self.P.hides(xyz)

    def _see(self):
        if self.vis is None:
            self.vis = self.P.visible(self.region)
        return self.vis

    def d(self, g):
        out = []
        g = g.simplify(0.012 / self.s)
        for q in getattr(g, "geoms", [g]):
            if q.geom_type != "Polygon" or q.is_empty:
                continue
            for ring in [q.exterior] + list(q.interiors):
                c = np.asarray(ring.coords)[:-1]
                X, Y = self.ox + self.s * (c[:, 0] - self.x0), self.oy - self.s * (c[:, 1] - self.y0)
                out.append("M" + " ".join(f"{a:.2f},{b:.2f}" for a, b in zip(X, Y)) + "Z")
        return "".join(out)

    def seen(self, min_mm2=0.4):
        """indices of the items of which something can be seen in the box"""
        bx, by, bw, bh = self.box
        a, b = self.inv(bx, by + bh), self.inv(bx + bw, by)
        r, ar = sbox(a[0], a[1], b[0], b[1]), {}
        for f in self._see():
            ar[f["item"]] = ar.get(f["item"], 0) + shapely.intersection(f["v"], r).area * self.s ** 2
        return {k for k, v in ar.items() if v > min_mm2}

    def draw(self, lw=0.38, crop=False):
        items, vis = self.P.scene.items, self._see()
        o, s = [], self.s
        by = {}
        for f in vis:
            by.setdefault(f["item"], []).append(f)
        far = lambda k: float(np.mean([self.P.R @ v for v in items[k].bounds()], axis=0)[2])
        thin = lambda k: items[k].see or items[k].ghost or items[k].water
        opaque = [k for k in by if not thin(k)]
        glass = sorted((k for k in by if thin(k)), key=lambda k: (items[k].layer, far(k)))
        rb = sbox(*self.region)

        def union(gs, e=0.004):
            g = unary_union([shapely.buffer(q, e, join_style="mitre") for q in gs])
            return _and(shapely.buffer(g, -e, join_style="mitre"), rb)

        def close(g):                                             # narrow slits (< 0.08 mm on paper) between the strips of a round face
            return shapely.buffer(shapely.buffer(g, 0.04 / s, quad_segs=2), -0.04 / s, quad_segs=2)

        def fills(k, op=""):
            cols = {}
            for f in by[k]:
                cols.setdefault(f["col"], []).append(f["v"])
            for c, gs in cols.items():
                if op:
                    e = 0.12 / s                                  # no specks
                    g = shapely.buffer(shapely.buffer(union(gs), -e, join_style="mitre"), e, join_style="mitre")
                    o.append(f'<path d="{self.d(g)}" fill="{c}" fill-rule="evenodd"{op}/>')
                else:
                    o.append(f'<path d="{self.d(union(gs))}" fill="{c}" stroke="{c}" stroke-width="0.09" stroke-linejoin="round" fill-rule="evenodd"/>')

        def lines(k, w, col=INK, extra=""):
            ps = {}
            for f in by[k]:
                if f["kind"] in ("mark", "decal"):
                    continue
                ps.setdefault((f["patch"], f["kind"]), []).append(f["v"])
            for (pa, kind), gs in ps.items():
                g = close(union(gs))
                e = 0.16 / s                                      # a sliver thinner than 0.3 mm on paper gets no line of its own
                if g.area * s * s < 0.6 or shapely.buffer(g, -e).is_empty:
                    continue
                o.append(f'<path d="{self.d(g)}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round"{extra}/>')
            hatch = [f["v"] for f in by[k] if f["kind"] == "cut"]
            if hatch and not items[k].water:
                o.append(self._hatch(union(hatch), FG._shade(items[k].colour, 0.0)))

        def outline(k, w, col=INK, extra=""):
            e = 0.05 / s
            g = shapely.buffer(shapely.buffer(union([f["v"] for f in by[k]], 0.02), -e, join_style="mitre"), e, join_style="mitre")
            g = close(g)
            g = shapely.MultiPolygon([Polygon(q.exterior, [h for h in q.interiors if Polygon(h).area * s * s > 2.5])      # no heavy line in a tiny hole
                                       for q in getattr(g, "geoms", [g]) if not q.is_empty and q.area * s * s > 0.15])
            if not g.is_empty:
                o.append(f'<path d="{self.d(g)}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round"{extra}/>')
        for k in opaque:
            fills(k)
        for k in opaque:
            lines(k, lw * 0.5)
        for k in opaque:                                          # opt-in (Parts.add halo=): a rim round the marks, on the part's own visible faces
            rim = self.P.scene.parts.defs[items[k].name].get("halo")
            mk = [f["v"] for f in by[k] if f["kind"] == "mark"] if rim and items[k].marks else []
            if mk:
                mk = union(mk)
                r = min(0.35, 0.7 * s) / s
                g = _and(shapely.buffer(mk, r), union([f["v"] for f in by[k]], 0.02))
                o.append(f'<path d="{self.d(g)}" fill="{rim}" fill-rule="evenodd"/><path d="{self.d(mk)}" fill="{INK}" fill-rule="evenodd"/>')
        for ln in self.P.scene.lines:
            o.append(self._line3(*ln))
        for k in glass:
            i = items[k]
            if i.water:
                fills(k, ' fill-opacity="0.62"')
                outline(k, lw * 0.8, WATER_LINE)
                top = [f["v"] for f in by[k] if f["col"] == WATER_TOP]
                top = shapely.buffer(shapely.buffer(union(top), -0.12 / s), 0.12 / s) if top else Polygon()
                if not top.is_empty:
                    o.append(f'<path d="{self.d(top)}" fill="none" stroke="{WATER_LINE}" stroke-width="{lw * 0.8:.2f}" stroke-linejoin="round"/>')
            elif i.ghost:
                fills(k, ' fill-opacity="0.22"')
                outline(k, lw * 1.05, INK, ' stroke-dasharray="1.3 0.9"')
            else:
                fills(k, ' fill-opacity="0.26"')
                lines(k, lw * 0.45, INK, ' stroke-opacity="0.6"')
                outline(k, lw * 0.9)
        for k in opaque:                                          # last: a part in water or behind glass keeps its Ink outline
            outline(k, lw)
        body = "".join(o)
        if crop:
            bx, by_, bw, bh = self.box
            body = _clipped(body, f'<rect x="{bx:.2f}" y="{by_:.2f}" width="{bw:.2f}" height="{bh:.2f}"/>')
        return body

    def _hatch(self, g, col, step=1.5):
        x0, y0, x1, y1 = g.bounds
        st = step * math.sqrt(2) / self.s
        n0, n1 = math.floor((x0 - y1) / st), math.ceil((x1 - y0) / st)
        seg = shapely.MultiLineString([[(n * st + y0, y0), (n * st + y1, y1)] for n in range(n0, n1 + 1)])
        cut = shapely.intersection(seg, shapely.buffer(g, -0.1 / self.s))
        d = "".join("M%.2f,%.2fL%.2f,%.2f" % (*self.f(*q.coords[0]), *self.f(*q.coords[-1])) for q in getattr(cut, "geoms", [cut]) if q.geom_type == "LineString" and not q.is_empty)
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.22"/>'

    def _line3(self, p, q, col, w, dash):
        n = 240
        run, out = [], []
        for i in range(n + 1):
            x = p + (q - p) * i / n
            if self.P.hides(x, 0.05):
                run = []
            else:
                if not run:
                    out.append(run)
                run.append(self.w(x))
                if len(run) == 1:
                    out[-1] = run
        d = "".join("M%.2f,%.2fL%.2f,%.2f" % (*r[0], *r[-1]) for r in out if len(r) > 1)
        return (f'<path d="{d}" stroke="#ffffff" stroke-width="{w + 0.5:.2f}" stroke-dasharray="{dash}" fill="none"/>'
                f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" fill="none"/>')


# ================================================================ picture and manifest
_UID = ["c", 0]


def _uid():
    _UID[1] += 1
    return f"{_UID[0]}{_UID[1]}"


def _clipped(body, shape):
    i = _uid()
    return f'<defs><clipPath id="{i}">{shape}</clipPath></defs><g clip-path="url(#{i})">{body}</g>'


def clip(body, x, y, w, h, r=2.2, border=True, fill=BG):
    q = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}"'
    return f'{q} fill="{fill}"/>' + _clipped(body, q + "/>") + (f'{q} fill="none" stroke="{INK}" stroke-width="0.45"/>' if border else "")


def svg(w, h, body, title=None):
    t = f"<title>{html.escape(title)}</title>" if title else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">{t}{body}</svg>'


def _xy(p, fr=None):
    """a 3-number world point (through its frame) or a 2-number picture point -> picture point"""
    if len(p) == 3:
        if fr is None:
            raise ValueError("cadfig: a world point needs its frame")
        return fr.w(p)
    return float(p[0]), float(p[1])


class Picture:
    def __init__(self, name, alt, size="3col", frame=True, new=(), chips_at="left", **man):
        """man: rows of figures.json: page, kind ("build", "try", "bom", "inset", "guess", "science", "cover"), step, state (the part
        names in the assembly now), omitted (named in the caption, not drawn), no_new_parts_reason, shows_answer, hides"""
        self.name = name[:-4] if name.endswith(".svg") else name
        _UID[:] = [f"c{zlib.crc32(self.name.encode()) & 0xffffff:x}_", 0]
        self.w, self.h = SIZES[size] if isinstance(size, str) else size
        self.alt, self.frame, self.new, self.chips_at, self.man = alt, frame, list(new), chips_at, man
        self.under, self.over, self.arrows, self.frames, self.warn = [], [], [], [], []
        self.parts = None
        self.top = 1.8 + (6.2 if self.new else 0)              # one row of chips; more rows: see _chips
        self.tips = []

    # ---- the scene
    def scene(self, sc, view, box=None, room=(0, 0, 0, 0), crop=None, pad=1.0, lw=0.38, region=None):
        """room = (top, right, bottom, left) mm kept free round the drawing; crop = (world point, half width in world mm)"""
        self.parts = sc.parts
        if self.new:
            self.top = 1.8 + self._chips()[1]
        P = Proj(sc, view)
        if box is None:
            t, r, b, l = room
            if crop:                                            # a crop fills the whole picture
                box = (0, 0, self.w, self.h)
            else:
                box = (1.8 + l, self.top + t, self.w - 3.6 - l - r, self.h - self.top - 1.8 - t - b)
        if crop:
            (x, y), k = P.p(crop[0]), crop[1]
            region = (x - k, y - k * box[3] / box[2], x + k, y + k * box[3] / box[2])
        elif region is None:
            region = P.bounds()
            region = (region[0] - pad * 0.2, region[1] - pad * 0.2, region[2] + pad * 0.2, region[3] + pad * 0.2)
        fr = Frame(P, region, box)
        self.under.append(fr.draw(lw=lw, crop=bool(crop)))
        self.frames.append(fr)
        return fr

    def add(self, *svgs):
        self.over += svgs
        return self

    # ---- arrows and pointers to real points
    def _aim(self, fr, tip, at, target):
        x, y = _xy(at, fr)
        self.arrows.append({"target": target, "tip_gap_mm": round(math.hypot(tip[0] - x, tip[1] - y), 2)})
        self.tips.append((tip, target))
        if not (0 <= tip[0] <= self.w and 0 <= tip[1] <= self.h):
            self.warn.append(f"the arrow to {target} ends outside the picture")

    def arrow(self, fr, start, at, target, short=0.0, bend=0.0, tip=None, **k):
        """a movement arrow from `start` to the real point `at` (world points, or picture points with 2 numbers).
        short: stop this many mm before it; tip: end somewhere else (the gap to `at` is recorded); bend: curve it (mm sideways)"""
        a, t = _xy(start, fr), _xy(tip if tip is not None else at, fr)
        L = math.hypot(t[0] - a[0], t[1] - a[1]) or 1.0
        if L - short < 5:
            self.warn.append(f"the arrow to {target} is only {L - short:.1f} mm long: lift the part more, or crop closer")
        t = (t[0] - (t[0] - a[0]) / L * short, t[1] - (t[1] - a[1]) / L * short)
        self.over.append(curve_arrow(*a, *t, bend, **k) if bend else arrow(*a, *t, **k))
        self._aim(fr, t, at, target)
        return t

    def turn(self, fr, centre, r, a0, a1, target, at=None, axis="z", **k):
        """a turning arrow round a world axis through `centre`, from angle a0 to a1 (deg; a1 < a0 = clockwise seen from the axis' + end).
        at: the world point its head ends at (e.g. the knob), if it has one; else the end of its own circle is the target"""
        pts = [fr.w(_ring(centre, r, a0 + (a1 - a0) * i / 60, axis)) for i in range(61)]
        self.over.append(poly_arrow(pts, **k))
        self._aim(fr, pts[-1], at if at is not None else _ring(centre, r, a1, axis), target)

    def pointer(self, fr, x, y, s, at, anchor="middle", box=True, colour=INK, size=LAB):
        """a label at (x, y) with a line to a real point; warns when a part hides that point"""
        t = _xy(at, fr)
        if len(at) == 3 and not fr.shows(at):
            self.warn.append(f"label '{s}' points at a hidden point")
        w = tw(s, size) + 2.4
        cx = x + w / 2 if anchor == "start" else x - w / 2 if anchor == "end" else x
        if box:
            self.over.append(leader(cx, y, *t) + boxed(cx, y, s, size=size, colour=colour))
        else:                                                   # the line starts at the text's edge, on the target's side
            dx, dy = t[0] - cx, t[1] - y
            k = min((w / 2 - 0.5) / max(abs(dx), 1e-6), (size * 0.62) / max(abs(dy), 1e-6), 1.0)
            self.over.append(leader(cx + dx * k, y + dy * k, *t) + text(cx, y + size * 0.36, s, size))

    def zoom(self, fr, at, half, centre, r, sc=None, view=None, lw=0.45, ring=True):
        """a round close-up: `half` world mm round the world point `at`, drawn in a circle of radius r mm at `centre`.
        sc / view: another scene or view for the close-up (default: the same). Returns its Frame."""
        P = Proj(sc or fr.P.scene, view or fr.P.view)
        x, y = P.p(at)
        cx, cy = centre
        z = Frame(P, (x - half, y - half, x + half, y + half), (cx - r, cy - r, 2 * r, 2 * r))
        inner = z.draw(lw=lw)
        c = f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"'
        o = ""
        if fr is not None:
            sx, sy = fr.w(at)
            rs = max(1.4, half * fr.s) if ring else 0.0
            L = math.hypot(cx - sx, cy - sy)
            if L > r + rs:
                ux, uy = (cx - sx) / L, (cy - sy) / L
                d = f"M{sx + ux * rs:.2f},{sy + uy * rs:.2f}L{cx - ux * r:.2f},{cy - uy * r:.2f}"
                o += f'<path d="{d}" stroke="#ffffff" stroke-width="1.2"/><path d="{d}" stroke="{INK}" stroke-width="0.45"/>'
            if ring:
                q = f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="{rs:.2f}" fill="none"'
                o = f'{q} stroke="#ffffff" stroke-width="1.2"/>' + o + f'{q} stroke="{INK}" stroke-width="0.45"/>'
        self.over.append(o + f'{c} fill="{BG}"/>' + _clipped(inner, c + "/>") + f'{c} fill="none" stroke="{INK}" stroke-width="0.7"/>')
        z.clip_r = (cx, cy, r)
        return z

    # ---- chips, checks, output
    def _chips(self):
        d = self.parts.defs if self.parts else {}
        cs = [chip(0, 0, q, d[n]["label"] if n in d else n, d[n]["colour"] if n in d else GREY) for n, q in self.new]
        rows, x = [[]], 0.0
        for c, (n, q) in zip(cs, self.new):
            if rows[-1] and x + c[1] > self.w - 4:
                rows.append([])
                x = 0.0
            rows[-1].append((n, q, c[1]))
            x += c[1] + 1.4
        o = []
        for r, row in enumerate(rows):
            tot = sum(c[2] for c in row) + 1.4 * (len(row) - 1)
            x = 2.0 if self.chips_at == "left" else self.w - 2.0 - tot
            for n, q, w in row:
                o.append(chip(x, 1.9 + r * 6.0, q, d[n]["label"] if n in d else n, d[n]["colour"] if n in d else GREY)[0])
                x += w + 1.4
        return "".join(o), 6.2 * len(rows)

    def _lint(self, body):
        T = []
        for m in re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)" text-anchor="(\w+)"[^>]*?font-size="([\d.]+)" font-weight="(\d+)"[^>]*>([^<]*)</text>', body):
            x, y, an, size, wt, s = float(m[1]), float(m[2]), m[3], float(m[4]), int(m[5]), html.unescape(m[6])
            w = tw(s, size, wt)
            x0 = x - w if an == "end" else x - w / 2 if an == "middle" else x
            T.append((x0, y - size * 0.74, x0 + w, y + size * 0.06, s, size))
        m = 0.8 if self.frame else 0.0
        for a, t in enumerate(T):
            if t[0] < m or t[1] < m or t[2] > self.w - m or t[3] > self.h - m:
                self.warn.append(f"text '{t[4]}' leaves the picture ({t[0]:.1f},{t[1]:.1f} to {t[2]:.1f},{t[3]:.1f})")
            for u in T[a + 1:]:
                if min(t[2], u[2]) - max(t[0], u[0]) > 0.2 and min(t[3], u[3]) - max(t[1], u[1]) > 0.2:
                    self.warn.append(f"texts '{t[4]}' and '{u[4]}' overlap")
            for (x, y), n in self.tips:
                if t[0] - 0.3 < x < t[2] + 0.3 and t[1] - 0.3 < y < t[3] + 0.3:
                    self.warn.append(f"text '{t[4]}' covers the arrow tip at {n}")
        return round(min((t[5] for t in T), default=LAB) * PT, 2)

    def svg(self):
        body = "".join(self.under) + "".join(self.over) + (self._chips()[0] if self.new else "")
        return clip(body, 0.3, 0.3, self.w - 0.6, self.h - 0.6) if self.frame else body

    def save(self, man=None, folder=None):
        """writes <name>.svg to the manifest's folder (or `folder`), adds the row to the manifest, prints the warnings; returns the path"""
        body = self.svg()
        pt = self._lint(body)
        path = os.path.join(folder or man.folder, self.name + ".svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg(self.w, self.h, body, self.alt))
        m = dict(self.man)
        defs = self.parts.defs if self.parts else {}
        ids = lambda ns: list(dict.fromkeys(defs[n]["id"] if n in defs else n for n in ns if n not in defs or defs[n]["id"]))
        drawn = []
        for fr in self.frames:
            drawn += [fr.P.scene.items[k].name for k in sorted(fr.seen()) if not fr.P.scene.items[k].ghost]
        if "state" not in m and m.get("kind") in ("build", "try"):
            raise ValueError(f"cadfig: {self.name}: give state=[...], the parts in the assembly at this step")
        state = ids(m.pop("state", drawn))
        row = {"file": self.name + ".svg", "min_text_pt": pt, "page": m.pop("page", None), "kind": m.pop("kind", None)}
        if "step" in m:
            row["step"] = str(m.pop("step"))
        omit = ids(m.pop("omitted", []))
        drawn = ids(m.pop("drawn", drawn))
        row.update(parts_in_state=state, parts_drawn=drawn)
        if omit:
            row["omitted_named_in_caption"] = omit
        row["new_parts"] = [{"id": defs[n]["id"] if n in defs else n, "qty": q} for n, q in self.new if n not in defs or defs[n]["id"]]
        row["arrows"] = self.arrows
        row.update(m)
        for n in sorted(set(state) - set(drawn) - set(omit)):
            self.warn.append(f"part '{n}' is in the state but cannot be seen: show it, or omitted=[...] and name it in the caption")
        for n in sorted(set(drawn) - set(state)):
            self.warn.append(f"part '{n}' is drawn but not in the state")
        for a in self.arrows:
            if a["tip_gap_mm"] > 3.0:
                self.warn.append(f"the arrow to {a['target']} ends {a['tip_gap_mm']} mm from it (limit 3)")
        for t in dict.fromkeys(self.warn):
            print(f"WARNING {self.name}: {t}")
        self.row = row
        if man is not None:
            man.add(row)
        return path


class Manifest:
    """figures.json of an illustrations folder, in the format tools/precheck.py reads. Rows of other files stay as they are."""

    def __init__(self, folder):
        self.folder, self.path = folder, os.path.join(folder, "figures.json")
        self.rows = json.load(open(self.path, encoding="utf-8")) if os.path.exists(self.path) else []

    def add(self, row):
        k = next((i for i, r in enumerate(self.rows) if r["file"] == row["file"]), None)
        if k is None:
            self.rows.append(row)
        else:
            self.rows[k] = row

    def write(self):
        self.rows = [r for r in self.rows if os.path.exists(os.path.join(self.folder, r["file"]))]
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(self.rows, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        return self.path


# ================================================================ 2D helpers (picture mm)
@functools.lru_cache(None)
def _font(weight):
    """the booklet's font for measuring, where the system has it"""
    try:
        from PIL import ImageFont
        want = "Heavy" if weight >= 800 else "Bold" if weight >= 700 else "Demi Bold" if weight >= 600 else "Medium"
        for i in range(14):
            f = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 100, index=i)
            if f.getname()[1] == want:
                return f
    except (OSError, ImportError):
        pass
    return None


def tw(s, size=LAB, weight=700):
    """width of a text in mm"""
    f = _font(weight)
    if f:
        return f.getlength(s) * size / 100
    from comic import cap_w
    return cap_w(s, size) * 1.08


def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK, extra=""):
    if size * PT < MIN_PT - 0.005:
        raise ValueError(f"cadfig: '{s}' would print at {size * PT:.1f} pt; the least is {MIN_PT} pt (size {MIN_PT / PT:.2f})")
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}"{extra}>{html.escape(s)}</text>')


def label(x, y, s, size=LAB, anchor="middle", weight=700):
    """text with a white ground"""
    w = tw(s, size, weight)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0 - 0.6:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1.2:.2f}" height="{size * 1.2:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.92"/>'
            + text(x, y, s, size, anchor, weight))


def boxed(x, y, s, size=LAB, colour=INK, fill=PAPER):
    """text or a number in a white box; (x, y) is its centre"""
    w, h = max(tw(s, size, 800) + 2.6, size * 1.5), size * 1.42
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{fill}" stroke="{colour}" stroke-width="0.45"/>'
            + text(x, y + size * 0.36, s, size, weight=800, colour=colour))


def badge(x, y, s, r=3.2, fill=PAPER, colour=PLUM, size=5.0):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{colour}" stroke-width="0.6"/>'
            + text(x, y + size * 0.36, s, size=size, weight=800, colour=colour))


def word(x, y, s, size=5.6, colour=CORAL, tilt=-8):
    """a sound or a feeling: Click!"""
    return text(x, y, s, size, weight=900, colour=colour,
                extra=f' transform="rotate({tilt} {x} {y})" stroke="#ffffff" stroke-width="1" paint-order="stroke" stroke-linejoin="round"')


def leader(x0, y0, x1, y1, dot=True):
    d = f"M{x0:.2f},{y0:.2f}L{x1:.2f},{y1:.2f}"
    return (f'<path d="{d}" stroke="#ffffff" stroke-width="1.1"/><path d="{d}" stroke="{INK}" stroke-width="0.42"/>'
            + (f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="0.7" fill="{INK}" stroke="#ffffff" stroke-width="0.3"/>' if dot else ""))


def poly_arrow(pts, w=1.1, hs=3.6, colour=INK, dash=None):
    """an arrow along pts; its head ends exactly at the last point"""
    x1, y1 = pts[-1]
    total = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    hs = min(hs, total * 0.62)
    k = next((j for j in range(len(pts) - 2, -1, -1) if math.dist(pts[j], (x1, y1)) >= hs * 0.92), 0)
    a, b = pts[k], pts[k + 1]                                   # the shaft ends hs * 0.92 before the tip
    t = 0.0
    if math.dist(a, (x1, y1)) > hs * 0.92:
        lo, hi = 0.0, 1.0
        for _ in range(24):
            t = (lo + hi) / 2
            q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            lo, hi = (t, hi) if math.dist(q, (x1, y1)) > hs * 0.92 else (lo, t)
    end = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    L = math.dist(end, (x1, y1)) or 1.0
    ux, uy = (x1 - end[0]) / L, (y1 - end[1]) / L
    q = hs * 0.56
    head = f"M{x1:.2f},{y1:.2f}L{x1 - ux * hs - uy * q:.2f},{y1 - uy * hs + ux * q:.2f}L{x1 - ux * hs + uy * q:.2f},{y1 - uy * hs - ux * q:.2f}Z"
    d = "M" + " ".join(f"{u:.2f},{v:.2f}" for u, v in list(pts[:k + 1]) + [end])
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.1:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linejoin="round"{da}/><path d="{head}" fill="{colour}"/>')


def arrow(x0, y0, x1, y1, w=1.1, hs=3.4, colour=INK, dash=None):
    return poly_arrow([(x0, y0), (x1, y1)], w, hs, colour, dash)


def curve_arrow(x0, y0, x1, y1, bend=6.0, w=1.1, hs=3.4, colour=INK, dash=None):
    """bend: how far the middle leaves the straight line, in mm (> 0: to the left when you walk from start to tip)"""
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    cx, cy = (x0 + x1) / 2 + (y1 - y0) / L * bend * 2, (y0 + y1) / 2 - (x1 - x0) / L * bend * 2
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * cy + t * t * y1) for t in (i / 40 for i in range(41))]
    return poly_arrow(pts, w, hs, colour, dash)


def flat_turn(cx, cy, r, a0, a1, w=1.1, hs=3.6, colour=INK):
    """a turning arrow flat on the paper (deg, 0 = right, 90 = up)"""
    return poly_arrow([(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 60)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / 60))) for i in range(61)], w, hs, colour)


def _ring(c, r, deg, axis="z"):
    a, b = r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))
    d = {"z": (a, b, 0), "x": (0, a, b), "y": (b, 0, a)}[axis]
    return tuple(float(u + v) for u, v in zip(c, d))


def chip(x, y, qty, name, col):
    """new in this step: a swatch and "2 x pin"; (x, y) top left. Returns (svg, width)"""
    t = f"{qty} × {name}"
    w = tw(t) + 6.0
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="5.2" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x + 1.1:.2f}" y="{y + 1.25:.2f}" width="2.7" height="2.7" rx="0.5" fill="{col}" stroke="{INK}" stroke-width="0.25"/>'
            + text(x + 4.7, y + 4.0, t, anchor="start")), w


def tick_box(x, y, s=6.0, ticked=False):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>' + (tick(x + s / 2, y + s / 2, s * 0.7) if ticked else "")


def tick(x, y, s=5.0, colour=LEAF):
    d = f"M{x - s * 0.45:.2f},{y + s * 0.02:.2f}L{x - s * 0.12:.2f},{y + s * 0.36:.2f}L{x + s * 0.48:.2f},{y - s * 0.4:.2f}"
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{s * k:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for c, k in ((PAPER, 0.38), (colour, 0.2)))


def cross(x, y, s=5.0, colour=CORAL):
    k = s * 0.36
    d = f"M{x - k:.2f},{y - k:.2f}L{x + k:.2f},{y + k:.2f}M{x + k:.2f},{y - k:.2f}L{x - k:.2f},{y + k:.2f}"
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{s * q:.2f}" stroke-linecap="round"/>' for c, q in ((PAPER, 0.38), (colour, 0.2)))


def hand(x, y, s=1.0, ang=0.0, kind="pinch", cuff=CHILD, skin=None):
    """a hand cut at the wrist by a sleeve cuff (GROWN / CHILD). (x, y): the grip point; the arm goes off along `ang` (deg,
    0 = to the right, 90 = up). s = 1: about 17 mm long. pinch: thumb and finger round a knob or a pin; flat: fingers laid flat
    on an edge, thumb below; point: one finger out (or pressing)."""
    skin = skin or (SKIN if cuff == GROWN else SKIN_CHILD)
    segs = {"pinch": [((7.5, 0.4), (12.2, 0), 6.2), ((6.0, -2.6), (2.0, -3.6), 2.5), ((2.0, -3.6), (-0.6, -1.7), 2.3),
                      ((6.0, 2.6), (1.0, 2.3), 2.6), ((7.6, -2.4), (4.2, -4.4), 2.4)],
            "flat": [((7.5, 0), (12.5, 0), 6.6), ((6.5, -3.0), (0.2, -3.5), 2.1), ((6, -1.0), (-1.4, -1.2), 2.1),
                     ((6, 1.0), (-1.2, 1.1), 2.1), ((6.5, 2.9), (0.4, 3.3), 2.0), ((9, 3.2), (4.8, 6.2), 2.4)],
            "point": [((7.5, 0.4), (12.2, 0), 6.2), ((6.0, -1.6), (-0.2, -0.6), 2.3), ((6.6, 0.8), (3.4, 1.0), 2.4),
                      ((6.8, 2.8), (4.0, 3.0), 2.4), ((8, -3), (4.6, -3.6), 2.3)]}[kind]
    line = lambda a, b, w, c: f'<path d="M{a[0]},{a[1]}L{b[0]},{b[1]}" stroke="{c}" stroke-width="{w:.2f}" stroke-linecap="round" fill="none"/>'
    lw = 0.42 / s
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({-ang:.1f}) scale({s:.3f})">']
    o += [line(a, b, w + 2 * lw, INK) for a, b, w in segs] + [line(a, b, w, skin) for a, b, w in segs]
    if kind == "flat":
        o += [f'<path d="M{x0},{yy}L6.6,{yy}" stroke="{INK}" stroke-width="{lw:.2f}" stroke-linecap="round"/>' for x0, yy in ((-0.6, -2.35), (-1.4, 0), (-0.4, 2.2))]
    else:
        o.append(f'<path d="M4.6,-1.3q1.4,0.6 1.6,1.6" stroke="{INK}" stroke-width="{lw:.2f}" fill="none" stroke-linecap="round"/>')
    o.append(f'<rect x="12.4" y="-4.3" width="5.2" height="8.6" rx="1.2" fill="{cuff}" stroke="{INK}" stroke-width="{lw:.2f}"/></g>')
    return "".join(o)


def eye(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-4.6,0Q0,-4.4 4.6,0Q0,4.4 -4.6,0Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle r="1.8" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/><circle r="0.75" fill="{INK}"/></g>')


def water(x, y, w, h, wave=0.5):
    """flat water fill, its surface line on top at y"""
    n = max(2, int(round(w / 7)))
    q = w / n / 2
    top = f"M{x:.2f},{y:.2f}" + "".join(f"q{q / 2:.2f},{-wave * 2:.2f} {q:.2f},0q{q / 2:.2f},{wave * 2:.2f} {q:.2f},0" for _ in range(n))
    return (f'<path d="{top}V{y + h:.2f}H{x:.2f}Z" fill="{WATER}" fill-opacity="0.62"/>'
            f'<path d="{top}" fill="none" stroke="{WATER_LINE}" stroke-width="0.6" stroke-linecap="round"/>')


def dim(x0, y0, x1, y1, s, off=0.0, size=LAB, colour=INK):
    """a dimension: a line with two heads and its size in the middle; off: moved sideways (mm), with thin lines back"""
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = uy, -ux
    a, b = (x0 + nx * off, y0 + ny * off), (x1 + nx * off, y1 + ny * off)
    o = ""
    if off:
        e = 1.2 * (1 if off > 0 else -1)
        o = "".join(f'<path d="M{p[0]:.2f},{p[1]:.2f}L{q[0] + nx * e:.2f},{q[1] + ny * e:.2f}" stroke="{colour}" stroke-width="0.25"/>' for p, q in (((x0, y0), a), ((x1, y1), b)))
    k = 1.0
    for p, d in ((a, 1), (b, -1)):
        o += (f'<path d="M{p[0]:.2f},{p[1]:.2f}L{p[0] + d * ux * 2.2 - nx * k:.2f},{p[1] + d * uy * 2.2 - ny * k:.2f}'
              f'L{p[0] + d * ux * 2.2 + nx * k:.2f},{p[1] + d * uy * 2.2 + ny * k:.2f}Z" fill="{colour}"/>')
    o += f'<path d="M{a[0] + ux * 2:.2f},{a[1] + uy * 2:.2f}L{b[0] - ux * 2:.2f},{b[1] - uy * 2:.2f}" stroke="{colour}" stroke-width="0.45"/>'
    return o + label((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + size * 0.36, s, size)


def ruler(x, y, cm, mm=1.0, h=7.0, numbers=True):
    """a ruler `cm` centimetres long from (x, y), its zero at x; mm = picture mm for one real millimetre (fr.s for a scene seen square on)"""
    w = cm * 10 * mm
    o = f'<rect x="{x - 1.5:.2f}" y="{y:.2f}" width="{w + 3:.2f}" height="{h}" rx="0.7" fill="#fbf3d5" stroke="{INK}" stroke-width="0.4"/>'
    for i in range(int(cm * 10) + 1):
        if (mm < 0.7 and i % 5) or (mm < 0.25 and i % 10):
            continue
        k = 2.4 if i % 10 == 0 else 1.8 if i % 5 == 0 else 1.1
        o += f'<path d="M{x + i * mm:.2f},{y:.2f}v{k}" stroke="{INK}" stroke-width="{0.32 if i % 10 == 0 else 0.2}"/>'
    if numbers:
        st = next(n for n in (1, 2, 5, 10, 20, 50) if n * 10 * mm > tw("00") + 0.8)
        o += "".join(text(x + n * 10 * mm, y + h - 0.9, str(n), anchor="middle") for n in range(0, int(cm) + 1, st))
    return o


# ================================================================ self-test
def sheet(pics, cols=3, gap=4.0):
    """several pictures (Picture objects) on one contact sheet: (width, height, svg body)"""
    x = y = rowh = W = 0.0
    o = []
    for i, p in enumerate(pics):
        if i % cols == 0 and i:
            x, y, rowh = 0.0, y + rowh + gap, 0.0
        o.append(f'<g transform="translate({x:.2f},{y:.2f})">{p.svg()}</g>')
        x, rowh = x + p.w + gap, max(rowh, p.h)
        W = max(W, x - gap)
    return W, y + rowh, "".join(o)


def selftest():
    from build123d import Pos
    out = os.path.join(ROOT, "scratch", "cadfig")
    P = Parts("cadfig")
    P.add("plate", lambda: block(60, 40, 6) - Pos(-15, 0, 0) * cylinder(10, 6) - Pos(15, 0, 0) * cylinder(10, 6) - Pos(0, -14, 5.2) * block(16, 3, 2), SKY, marks=[5.2])
    P.add("peg", lambda: cylinder(9.6, 26) + Pos(0, 0, 26) * cylinder(16, 4), PLUM)
    P.add("ring", lambda: cylinder(22, 8, hole=10.4), CORAL)
    P.add("jar", lambda: cup(60, 70, 3), GLASS, id=None)
    P.add("ball", lambda: turned([(0, 0)] + [(9 * math.sin(math.radians(a)), 9 - 9 * math.cos(math.radians(a))) for a in range(10, 171, 10)] + [(0, 18)]), SUN)
    pics = []

    def pic(n, alt, **k):
        p = Picture(n, alt, **k)
        pics.append(p)
        return p
    s = Scene(P)
    s.put("plate")
    g = s.put("peg", at=(-15, 0, 24))
    s.put("peg", at=(15, 0, -18))
    p = pic("t-pass", "A peg goes into a hole; another one is through the plate.", new=[("peg", 2), ("plate", 1)], kind="build", step=1, state=["plate", "peg"])
    fr = p.scene(s, (35, -25), room=(0, 0, 0, 0))
    p.arrow(fr, g.pt((0, 0, 0)), (-15, 0, 6), "plate.hole")
    s2 = Scene(P)
    s2.put("plate"), s2.put("peg", at=(15, 0, -18), cut=False), s2.put("ring", at=(15, 0, 6))
    s2.put("ring", at=(-15, 0, 6), ghost=True)
    s2.cut((0, 0, 0), (0, -1, 0))
    p = pic("t-cut", "Cut open: the peg stays whole.")
    fr = p.scene(s2, (25, -25), room=(6, 0, 0, 0))
    p.pointer(fr, 12, 5, "ring", (6.5, 0, 12))
    s3 = Scene(P)
    s3.put("jar"), s3.put("ball", at=(0, 0, 32), cut=False)
    s3.water(lambda: cup_water(60, 70, 48, 3))
    s3.cut((0, 0, 0), (0, -1, 0))
    p = pic("t-water", "A ball floats in a jar that is cut open.")
    fr = p.scene(s3, (18, 0), room=(0, 14, 0, 0))
    p.pointer(fr, 46, 14, "water", (24, 0, 46))
    s4 = Scene(P)
    s4.put("jar", see=True), s4.put("ball", at=(0, 0, 3))
    p = pic("t-see", "A ball in a jar with see-through walls.")
    fr = p.scene(s4, (20, 0), room=(0, 0, 0, 22))
    p.add(eye(9, 22), hand(14, 34, 0.7, 180, "point"))
    s5 = Scene(P)
    a = [s5.put("plate", at=(-15, 0, 0)), s5.put("ring"), s5.put("peg", tilt=[("x", 180)])]
    s5.explode(a, gap=9)
    p = pic("t-explode", "The parts above each other on their axis.")
    fr = p.scene(s5, (28, -30), room=(0, 0, 0, 0))
    s6 = s.copy()
    p = pic("t-zoom", "A close-up of the mark.")
    fr = p.scene(s6, (50, 0), room=(0, 24, 0, 0))
    p.zoom(fr, (0, -14, 6), 11, (43, 14), 11.5)
    p.turn(fr, (15, 0, 14), 13, 200, -60, "peg")
    q = pic("t-2d", "The flat helpers.", size="2col")
    q.add(water(4, 34, 24, 10), ruler(6, 46, 6, 0.8), dim(4, 30, 28, 30, "24 mm", off=4), boxed(8, 8, "15"), badge(18, 8, "?"), tick_box(24, 5, ticked=True), cross(36, 8), tick(43, 8),
          curve_arrow(34, 32, 48, 22, 3), arrow(34, 38, 48, 38), flat_turn(58, 30, 6, 210, -60), hand(56, 12, 1, 0, "pinch"), hand(66, 40, 0.9, 0, "flat", cuff=GROWN), word(14, 20, "Click!"),
          label(36, 17, "label"))
    q = pic("t-3d", "Seen from above.")
    q.scene(s6, (90, 0))
    os.makedirs(out, exist_ok=True)
    for p in pics:
        p.save(folder=P.tmp)
    W, H, body = sheet(pics)
    path = os.path.join(out, "selftest.svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg(W, H, body, "cadfig self-test"))
    import render
    render.svg_to_png(path, path[:-4] + ".png", 2000)
    assert pics[0].arrows[0]["tip_gap_mm"] == 0 and {"peg", "plate"} == set(pics[0].row["parts_drawn"])
    print(path, path[:-4] + ".png")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(__doc__)
