#!/usr/bin/env python3
"""FL-4: the CAD solids of experiments/FL-4/cad/fl_4.py rendered once by tools/figure.py (flat-shaded, Ink outline),
cached as cad-*.svg with their projection frame in cad-frames.json, and placed in 2-D scenes in world mm.

A render file has 1 unit = 1 world mm (width = span + 2 * margin). place(name, s, ox, oy) puts it so that the camera
point (c0, c1) of every world point lands on page (ox + s * c0, oy - s * c1): the same map the scenes use for the bought
things (syringes, tube, jug), so arrows and labels take their end points from features.json in world mm.
Views: front (c0 = x, c1 = z; the viewer is in front, at -y) and side (from +x: c0 = y, c1 = z; the front is on the left).
"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "FL-4", "cad"))
import fl_4 as X  # noqa: E402
import figure as FG  # noqa: E402

F = lambda n: os.path.join(HERE, n)
MARGIN = 1.0
FRAMES = F("cad-frames.json")
SPLIT_Y = X.LIP_Y1 + 0.1            # in front of this: the lips, the clip, the front strip (drawn over the box and syringe)


def _ext(shape, view):
    V, Fa = FG.tess(shape)
    C = V @ FG.camera(view).T
    tri = C[Fa]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    nn = np.linalg.norm(n, axis=1)
    k = nn > 1e-9
    tri, n = tri[k], n[k] / nn[k][:, None]
    tri = tri[n[:, 2] > 1e-3]
    pts = tri.reshape(-1, 3)[:, :2]
    return pts.min(0), pts.max(0)


def pieces():
    from build123d import Pos
    S = X.stand("M")
    big = 400
    front = S & X.box(-big, big, -big, SPLIT_Y, -1, 300)
    back = S & X.box(-big, big, SPLIT_Y, big, -1, 300)
    return {
        "stand-front-back": (back, "front", "sun"),
        "stand-front-front": (front, "front", "sun"),
        "stand-side": (S, "side", "sun"),
        "stand-iso": (S, "iso", "sun"),
        "box-front": (X.box_part(), "front", "coral"),
        "box-side": (X.box_part(), "side", "coral"),
        "box-iso": (X.box_part(), "iso", "coral"),
    }


def build(force=False):
    fr = json.load(open(FRAMES)) if os.path.exists(FRAMES) and not force else {}
    todo = [k for k in pieces_names() if k not in fr or not os.path.exists(F(f"cad-{k}.svg"))]
    if not todo:
        return fr
    P = pieces()
    for k in todo:
        shp, view, col = P[k]
        lo, hi = _ext(shp, view)
        w = float(hi[0] - lo[0]) + 2 * MARGIN
        FG.render_svg([FG.Item(shp, None, col)], view, F(f"cad-{k}.svg"), width_mm=w, margin=MARGIN)
        fr[k] = {"lo": [float(lo[0]), float(lo[1])], "hi": [float(hi[0]), float(hi[1])], "view": view}
        json.dump(fr, open(FRAMES, "w"), indent=1)
        print("rendered", k)
    return fr


def pieces_names():
    return ["stand-front-back", "stand-front-front", "stand-side", "stand-iso", "box-front", "box-side", "box-iso"]


_C = {}


def body(name):
    if name not in _C:
        t = open(F(f"cad-{name}.svg")).read()
        m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
        b = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", t.strip())
        _C[name] = (b, float(m.group(1)), float(m.group(2)))
    return _C[name]


_FR = None


def place(name, s, ox, oy, dx=0.0, dz=0.0, opacity=None):
    """the render `name` with world offset (dx along c0, dz up) at page scale s; (ox, oy) = page point of c = (0, 0)"""
    global _FR
    if _FR is None:
        _FR = json.load(open(FRAMES))
    f = _FR[name]
    b, w, h = body(name)
    k = (w - 2 * MARGIN) / (f["hi"][0] - f["lo"][0])
    tx = ox + s * (f["lo"][0] + dx) - s * MARGIN / k
    ty = oy - s * (f["hi"][1] + dz) - s * MARGIN / k
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return f'<g transform="translate({tx:.3f},{ty:.3f}) scale({s / k:.5f})"{op}>{b}</g>'


def iso_xy(p):
    """camera (c0, c1) of a world point in the iso view"""
    c = FG.camera("iso") @ np.array(p, float)
    return float(c[0]), float(c[1])


if __name__ == "__main__":
    build(force="--force" in sys.argv)
