#!/usr/bin/env python3
"""The activity on the booklet's last page (HUMAN_DIRECTIVES 12; plan: design/PAGE12_ROTATION.md; how-to: design/COMIC_HOWTO.md §6).

Every generator writes one SVG (1 unit = 1 mm, 182 mm wide = the A4 content width, about 95-125 mm high) as LINE
ART for printing: no fills apart from white and Ink, characters and backgrounds are the asset symbols turned into
line art (comic.lineart). All text is >= 11 pt (3.9 mm; a lint refuses smaller sizes), and every activity that has
an answer carries an answer key in small print (11 pt, Mist, printed upside down in a corner).

    import sys; sys.path.insert(0, "<root>/tools")
    import activities as A

    A.join_dots(F("activity.svg"), symbol="coil-idle", n=28)                       # (a) from a symbol outline
    A.join_dots(F("activity.svg"), path="M0,0 C ...", n=32, scene=my_scene)          #     or any SVG path d
    A.maze(F("activity.svg"), cols=10, rows=6, seed=4, theme="gears",              # (b) one-solution grid maze
           start_icon=A.icon("crank"), end_icon=A.icon("clock"))
    A.spot_differences(F("activity.svg"), scene, changes)                          # (c) two scenes, N changes
    A.find_and_count(F("activity.svg"), scene, [A.Item("gear", 7, "gears"), ...])  # (d) hidden objects
    A.design_frame(F("activity.svg"), starter=A.shaft_starter(), choices=[...])    # (e) design your own + predict

A `scene` is a function scene(p) (or scene(p, on) for spot_differences) that draws into a comic Panel exactly like
make_comic.py does (p.bg, p.char, p.coil, p.prop, p.raw, p.img); the generator turns it into line art. Captions and
bubbles are allowed but rarely needed (the page's half-title says what to do).

story.md, the last page: 12 or 14, tools/booklet_format.py (bottom ~40 %):
    <div class="half-title">Find and count!</div>
    ![](illustrations/activity.svg){.comic}
alt_text.py: the SVG carries its own <title> (what to do + the answer), list it in OWN_TITLE.

Demo of every generator: .venv/bin/python scratch/st12/demo_activities.py (PNGs in scratch/st12/).
"""
import html
import io
import math
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comic import (ASSETS, FONT, INK, MIST, PAPER, PT, ColourPage, cap_w, lineart, lineart_defs, symbols,  # noqa: E402
                   viewbox)

TXT = 3.9            # 11.06 pt: instructions, labels, answer key
NUM = 4.0            # 11.3 pt: join-the-dots numbers
MIN_MM = 11.0 * PT   # 3.881 mm
W = 182.0
LINE = 0.6           # line-art stroke (mm)
GREY = "#9aa3ad"     # light guide lines (dot grids, hints): prints as a pale grey


# ================================================================ small helpers
def t(x, y, s, size=TXT, weight=600, anchor="start", fill=INK, extra=""):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{fill}"{extra}>{html.escape(s)}</text>')


def key_text(x, y, s, anchor="end"):
    """answer key: 11 pt, Mist, upside down (rotated 180 deg about the line's own centre, so it stays in place)"""
    tw = cap_w(s, TXT)
    cx = {"end": x - tw / 2, "start": x + tw / 2, "middle": x}[anchor]
    return t(x, y, s, TXT, 500, anchor, MIST, f' transform="rotate(180 {cx:.2f} {y - TXT * 0.35:.2f})"')


def _lint_text(svg, out):
    bad = [float(v) for v in re.findall(r'font-size="([\d.]+)"', svg) if float(v) < MIN_MM - 1e-3]
    if bad:
        raise SystemExit(f"activities: {out}: text below 11 pt ({min(bad):.2f} mm); never shrink text, make room")
    if re.search(r"<text[^>]*transform=\"[^\"]*scale", svg):
        raise SystemExit(f"activities: {out}: scaled text (check_pdf measures the printed size)")


def _write(out, w, h, title, body, defs=""):
    title = html.escape(title)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}mm" height="{h:.1f}mm" '
           f'role="img" aria-label="{title}"><title>{title}</title><defs>{defs}</defs>{body}</svg>')
    _lint_text(svg, out)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w", encoding="utf-8").write(svg)
    print(f"{out}: {w:.0f} x {h:.0f} mm")
    return out


def _merge_defs(*defs):
    """join <defs> contents, dropping repeated symbol ids"""
    seen, out = set(), []
    for d in defs:
        d = re.sub(r"^<defs>|</defs>$", "", d)
        for m in re.finditer(r'<symbol\b[^>]*\bid="([^"]+)"[^>]*>.*?</symbol>|<clipPath\b.*?</clipPath>', d, re.S):
            key = m.group(1) or m.group(0)
            if key not in seen:
                seen.add(key)
                out.append(m.group(0))
    return "".join(out)


def scene_markup(scene, out, w, h, uid, *args):
    """run scene(p, *args) on a one-panel ColourPage of w x h; returns (defs, body, panel) as line art"""
    pg = ColourPage("scene", w=w, h=h)
    p = pg.panel(0)
    scene(p, *args)
    defs, body = pg.body(out, uid=uid)
    return defs, body, p


def place(markup, x, y, w, h, vb_w, vb_h):
    """markup drawn in a vb_w x vb_h box, fitted (aspect kept) and centred in the box x, y, w, h"""
    k = min(w / vb_w, h / vb_h)
    return (f'<g transform="translate({x + (w - vb_w * k) / 2:.2f},{y + (h - vb_h * k) / 2:.2f}) scale({k:.4f})">'
            f'{markup}</g>')


# ================================================================ small line-art icons (centred on 0,0, size = mm)
def _gear_d(r_out, r_in, teeth):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        r = r_out if (i % 4) in (1, 2) else r_in
        pts.append((r * math.cos(a), r * math.sin(a)))
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"


def _ic(body, s, rot=0.0, sw=None):
    sw = sw if sw is not None else 0.5 / max(s / 10, 0.4)
    return (f'<g transform="rotate({rot:.1f}) scale({s / 10:.4f})" fill="{PAPER}" stroke="{INK}" '
            f'stroke-width="{sw:.2f}" stroke-linejoin="round" stroke-linecap="round">{body}</g>')


ICONS = {   # drawn in a 10 x 10 box centred on 0,0
    "gear": lambda: f'<path d="{_gear_d(5, 3.9, 9)}"/><circle r="1.3"/>',
    "nut": lambda: '<path d="M5,0 L2.5,4.33 L-2.5,4.33 L-5,0 L-2.5,-4.33 L2.5,-4.33 Z"/><circle r="2"/>',
    "marble": lambda: '<circle r="4.4"/><path d="M-2.4,-1.6 Q-1.8,-3 -0.4,-3.2" fill="none"/>',
    "star": lambda: "<path d=\"M" + " L".join(
        f"{(4.9 if i % 2 == 0 else 2.1) * math.sin(math.pi * i / 5):.2f},{-(4.9 if i % 2 == 0 else 2.1) * math.cos(math.pi * i / 5):.2f}"
        for i in range(10)) + ' Z"/>',
    "drop": lambda: '<path d="M0,-5 C2,-2 3.6,0 3.6,1.6 A3.6,3.6 0 0 1 -3.6,1.6 C-3.6,0 -2,-2 0,-5 Z"/>',
    "leaf": lambda: '<path d="M-4.6,3.6 C-4,-2.6 0.6,-4.8 4.6,-4.6 C4.6,0.4 1.6,4.4 -4.6,3.6 Z"/><path d="M-4.6,3.6 L2,-2" fill="none"/>',
    "cam": lambda: ('<path d="M-3.6,1.2 C-3.6,-2.6 -1.4,-4.8 0.6,-4.8 C3,-4.8 4.2,-2.4 3.6,0.6 C3,3.6 0.8,4.4 -1,4.2 '
                    'C-2.8,4 -3.6,3 -3.6,1.2 Z"/><circle cx="-0.6" cy="1.2" r="1"/>'),
    "block": lambda: ('<path d="M-4,-2 L0,-4.4 L4,-2 L4,2.6 L0,5 L-4,2.6 Z"/><path d="M-4,-2 L0,0.4 L4,-2 M0,0.4 L0,5" '
                      'fill="none"/>'),
    "feather": lambda: ('<path d="M-4.4,4.4 C-3,0 0,-3.6 4.4,-4.6 C3.8,-0.6 0.6,3.2 -4.4,4.4 Z"/><path d="M-4.4,4.4 '
                        'L2.4,-2.6" fill="none"/>'),
    "key": lambda: '<circle cx="-2.6" cy="0" r="2.2"/><path d="M-0.4,0 L4.6,0 M3,0 L3,1.8 M4.4,0 L4.4,1.4" fill="none"/>',
    "bolt": lambda: '<path d="M-1.4,-4.6 L1.4,-4.6 L1.4,4.6 L-1.4,4.6 Z M-3,-4.6 L3,-4.6"/><path d="M-1.4,-2 L1.4,-1.2 M-1.4,0.4 L1.4,1.2 M-1.4,2.8 L1.4,3.6" fill="none"/>',
    "clock": lambda: '<circle r="4.6"/><path d="M0,0 L0,-3 M0,0 L2.2,1" fill="none"/>',
    "crank": lambda: ('<circle cx="-1.6" cy="1.6" r="3"/><path d="M-1.6,1.6 L3,-3" fill="none" stroke-width="1.6"/>'
                      '<circle cx="3" cy="-3" r="1.4"/>'),
    "bucket": lambda: '<path d="M-3.6,-2 L3.6,-2 L2.8,4.4 L-2.8,4.4 Z"/><path d="M-3.6,-2 Q0,-6.4 3.6,-2" fill="none"/>',
    "syringe": lambda: ('<path d="M-4.8,-1.2 L2,-1.2 L2,1.2 L-4.8,1.2 Z M2,-0.4 L4.8,-0.4 L4.8,0.4 L2,0.4 Z"/>'
                        '<path d="M-6,-2 L-6,2 M-6,0 L-4.8,0 M-3,-1.2 L-3,0 M-1,-1.2 L-1,0" fill="none"/>'),
    "up": lambda: '<path d="M0,-5 L4,0 L1.6,0 L1.6,5 L-1.6,5 L-1.6,0 L-4,0 Z"/>',
    "down": lambda: '<path d="M0,5 L4,0 L1.6,0 L1.6,-5 L-1.6,-5 L-1.6,0 L-4,0 Z"/>',
    "wait": lambda: '<path d="M-5,-1.6 L5,-1.6 L5,1.6 L-5,1.6 Z"/>',
    "flag": lambda: '<path d="M-3,4.6 L-3,-4.6" fill="none"/><path d="M-3,-4.6 L4,-2.8 L-3,-0.8 Z"/>',
}


def icon(name, s=10.0, rot=0.0):
    """an icon as a function (cx, cy, s, rot) -> markup, for Item(...) and maze start/end icons"""
    if name not in ICONS:
        raise KeyError(f"icon {name!r}: known {', '.join(sorted(ICONS))} (or pass 'sym:<symbol id>' / a function)")
    return lambda cx, cy, s=s, rot=rot: f'<g transform="translate({cx:.2f},{cy:.2f})">{_ic(ICONS[name](), s, rot)}</g>'


def sym_icon(sid):
    """an asset symbol (e.g. coil-idle) as an icon function; drawn as line art (needs its --line def: see _sym_defs)"""
    vb = viewbox(sid)

    def f(cx, cy, s, rot=0.0):
        k = s / max(vb[2], vb[3])
        return (f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot:.1f})"><use href="#{sid}--line" '
                f'x="{-vb[2] * k / 2:.2f}" y="{-vb[3] * k / 2:.2f}" width="{vb[2] * k:.2f}" height="{vb[3] * k:.2f}"/></g>')
    return f


def _drawer(d):
    if callable(d):
        return d
    if isinstance(d, str) and d.startswith("sym:"):
        return sym_icon(d[4:])
    return lambda cx, cy, s, rot=0.0: f'<g transform="translate({cx:.2f},{cy:.2f})">{_ic(ICONS[d](), s, rot)}</g>'


# ================================================================ (a) join the dots
def _ring_from_path(d):
    from svgpathtools import parse_path
    p = parse_path(d)
    n = max(400, int(p.length() * 4))
    pts = [p.point(i / n) for i in range(n)]
    return [(z.real, z.imag) for z in pts]


def _ring_from_symbol(sid):
    """outer silhouette of a symbol: the union of its filled shapes and stroked lines (svgelements + shapely)"""
    import svgelements as se
    from shapely.geometry import LineString, Polygon
    from shapely.ops import unary_union
    vb = viewbox(sid)
    s = symbols()[sid]
    inner = s[s.index(">") + 1: s.rindex("</symbol>")]
    doc = se.SVG.parse(io.StringIO(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, vb))}" '
                                   f'width="{vb[2]}" height="{vb[3]}">{inner}</svg>'), reify=True)
    geoms, sws = [], []
    for el in doc.elements():
        if not isinstance(el, se.Shape) or isinstance(el, se.Text):
            continue
        if el.values.get("visibility") == "hidden":
            continue
        try:                                          # shadows and tints are not part of the outline
            if float(el.values.get("opacity", 1)) < 0.6 or float(el.values.get("fill-opacity", 1)) < 0.6:
                continue
        except ValueError:
            pass
        try:
            path = se.Path(el)
            if len(path) == 0:
                continue
            L = path.length(error=1e-2)
        except Exception:
            continue
        if not L:
            continue
        k = max(24, int(L * 2))
        pts = [path.point(i / k) for i in range(k + 1)]
        pts = [(q.x, q.y) for q in pts if q is not None]
        fill = el.fill is not None and el.fill.value is not None and str(el.fill) not in ("none",)
        sw = float(el.stroke_width or 0) if el.stroke is not None and el.stroke.value is not None else 0.0
        if fill and sw:
            sws.append(sw)                            # outline strokes of filled shapes
        try:
            if fill and len(pts) > 3:
                g = Polygon(pts).buffer(0)
                if sw:
                    g = g.buffer(sw / 2)
                geoms.append(g)
            elif sw and len(pts) > 1:
                geoms.append(LineString(pts).buffer(sw / 2))
        except Exception:
            continue
    u = unary_union(geoms).buffer(0.6).buffer(-0.6)
    if u.geom_type == "MultiPolygon":
        u = max(u.geoms, key=lambda g: g.area)
    u = Polygon(u.exterior.coords)                    # holes do not matter for the outline
    osw = max(sws) if sws else 0.0                    # the outline stroke of the filled shapes
    mid = u.buffer(-osw / 2)                          # dots sit on the drawn outline's centre line
    if mid.geom_type == "MultiPolygon":
        mid = max(mid.geoms, key=lambda g: g.area)
    inner = u.buffer(-osw - 0.7)                      # what show_inside may draw: the outline stroke is cut away
    return list(mid.exterior.coords), inner


def _pick_dots(ring, n, min_gap):
    """n dots on a closed ring: corners first (Douglas-Peucker), then evenly along the long edges"""
    from shapely.geometry import LinearRing, Point
    lr = LinearRing(ring)
    lo, hi = 0.0, lr.length / 4
    for _ in range(40):                       # tolerance giving about 55 % of the dots as corners
        mid = (lo + hi) / 2
        if len(lr.simplify(mid).coords) - 1 > n * 0.55:
            lo = mid
        else:
            hi = mid
    corners = list(lr.simplify(hi).coords)[:-1]
    ds = sorted({lr.project(Point(c)) for c in corners})
    while len(ds) < n:                       # split the longest gap
        gaps = [((ds[(i + 1) % len(ds)] - ds[i]) % lr.length or lr.length, i) for i in range(len(ds))]
        g, i = max(gaps)
        ds.append((ds[i] + g / 2) % lr.length)
        ds.sort()
    while len(ds) > 3:                       # merge dots closer than min_gap
        gaps = [((ds[(i + 1) % len(ds)] - ds[i]) % lr.length, i) for i in range(len(ds))]
        g, i = min(gaps)
        if g >= min_gap:
            break
        ds.pop((i + 1) % len(ds))
    pts = [lr.interpolate(d).coords[0] for d in ds]
    return pts


def join_dots(out, path=None, symbol=None, points=None, n=30, w=W, h=105, box=None, scene=None, show_inside=True,
              start_corner="top", title="Join the dots", label=None, clockwise=True, extra=""):
    """(a) Join the dots. The picture comes from `path` (an SVG path d), `symbol` (an asset symbol id: its outer
    silhouette) or `points` (your own list). It is fitted into box=(x, y, w, h) (default: the middle of the page) and
    turned into n dots (20-40; corners kept), numbered >= 11 pt outside the line, dot 1 ringed with "Start".
    show_inside (symbol only): the symbol's inner details are drawn as line art, its outline left for the child.
    scene: optional scene(p) drawn around it as line art (keep it light). label: what the picture is (for <title>)."""
    from shapely.geometry import LineString, Polygon
    if not 20 <= n <= 40:
        raise SystemExit("join_dots: use 20-40 dots")
    box = box or (w * 0.2, 8, w * 0.6, h - 14)
    poly = None
    if symbol:
        ring, poly = _ring_from_symbol(symbol)
    elif path:
        ring = _ring_from_path(path)
    elif points:
        ring = list(points)
    else:
        raise SystemExit("join_dots: give path=, symbol= or points=")
    xs, ys = [p[0] for p in ring], [p[1] for p in ring]
    x0, y0, bw, bh = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    k = min(box[2] / bw, box[3] / bh)
    ox, oy = box[0] + (box[2] - bw * k) / 2 - x0 * k, box[1] + (box[3] - bh * k) / 2 - y0 * k
    tf = lambda p: (ox + p[0] * k, oy + p[1] * k)
    ring_mm = [tf(p) for p in ring]
    if Polygon(ring_mm).exterior.is_ccw != clockwise:     # SVG y is down: is_ccw in maths = clockwise on paper
        ring_mm = ring_mm[::-1]
    perim = LineString(ring_mm + [ring_mm[0]]).length
    dots = _pick_dots(ring_mm, n, min(7.0, perim / n * 0.6))
    if start_corner == "top":
        i0 = min(range(len(dots)), key=lambda i: (dots[i][1], dots[i][0]))
    else:
        i0 = min(range(len(dots)), key=lambda i: (dots[i][0], dots[i][1]))
    dots = dots[i0:] + dots[:i0]
    shape = Polygon(dots).buffer(0)
    # numbers: outside the shape, along the outward normal, not touching other numbers or dots
    from shapely.geometry import box as sbox, Point
    placed, labels = [], []
    obst = [Point(d).buffer(1.4) for d in dots]
    for i, (x, y) in enumerate(dots):
        s = str(i + 1)
        tw, th = len(s) * NUM * 0.62, NUM * 0.78
        px, py = dots[i - 1]
        nx_, ny_ = dots[(i + 1) % len(dots)]
        tx, ty = nx_ - px, ny_ - py
        L = math.hypot(tx, ty) or 1
        nrm = (ty / L, -tx / L)
        if shape.contains(Point(x + nrm[0] * 2, y + nrm[1] * 2)):
            nrm = (-nrm[0], -nrm[1])
        base = math.atan2(nrm[1], nrm[0])
        best = None
        for dist in (3.4, 4.6, 6.0):
            for da in (0, 25, -25, 50, -50, 75, -75, 100, -100, 140, -140, 180):
                a = base + math.radians(da)
                cx, cy = x + math.cos(a) * (dist + tw / 2 * abs(math.cos(a))), y + math.sin(a) * (dist + th / 2 * abs(math.sin(a)))
                bb = sbox(cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2)
                if (any(bb.intersects(o) for o in placed) or any(bb.intersects(o) for j, o in enumerate(obst) if j != i)
                        or bb.intersects(shape.exterior) or bb.intersects(shape)
                        or cx - tw / 2 < 0.5 or cx + tw / 2 > w - 0.5 or cy - th / 2 < 0.5 or cy + th / 2 > h - 0.5):
                    continue
                best = (cx, cy, bb)
                break
            if best:
                break
        if best is None:          # fall back: outward, accept a touch
            cx, cy = x + nrm[0] * 4.2, y + nrm[1] * 4.2
            best = (cx, cy, sbox(cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2))
            print(f"join_dots: number {s} is crowded; fewer dots or a bigger box would help")
        placed.append(best[2])
        labels.append(t(best[0], best[1] + th / 2, s, NUM, 600, "middle"))
    defs, body = "", ""
    if scene:
        defs, body, _ = scene_markup(scene, out, w, h, "jdsc")
    inside = ""
    if symbol and show_inside and poly is not None:
        vb = viewbox(symbol)
        sk = k
        geos = [] if poly.is_empty else [poly] if poly.geom_type == "Polygon" else list(poly.geoms)
        if geos:
            clip = " ".join("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in map(tf, g.exterior.coords)) + " Z" for g in geos)
            defs += f'<clipPath id="jd-inside"><path d="{clip}"/></clipPath>'
            inside = (f'<g clip-path="url(#jd-inside)"><use href="#{symbol}--line" x="{ox + vb[0] * sk:.2f}" '
                      f'y="{oy + vb[1] * sk:.2f}" width="{vb[2] * sk:.2f}" height="{vb[3] * sk:.2f}"/></g>')
    dots_svg = "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.85" fill="{INK}"/>' for x, y in dots)
    sx, sy = dots[0]
    start = (f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="2.3" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    # "Start" label: beside dot 1, away from the shape
    lab_w = cap_w("Start", TXT)
    cand = [(sx - lab_w - 4.5, sy - 3.5), (sx + 4.5, sy - 3.5), (sx - lab_w / 2, sy - 6), (sx - lab_w - 4.5, sy + 1)]
    for lx, ly in cand:
        bb = sbox(lx, ly - TXT * 0.8, lx + lab_w, ly + 0.6)
        if not any(bb.intersects(o) for o in placed) and not bb.intersects(shape) and lx > 0 and lx + lab_w < w and ly - 4 > 0:
            break
    start += t(lx, ly, "Start", TXT, 700)
    bodyall = body + inside + extra + dots_svg + start + "".join(labels)
    defs_all = _merge_defs(defs, lineart_defs(bodyall))
    return _write(out, w, h, f"{title}: join the dots from 1 to {len(dots)} and back to 1" +
                  (f" to find {label}." if label else "."), bodyall, defs_all)


# ================================================================ (b) maze
def maze_grid(cols, rows, seed, start=(0, 0), end=None):
    """a perfect maze (randomised depth-first search: exactly one path between any two cells).
    Returns (open_set, solution) where open_set holds frozenset({a, b}) for each open passage between cells."""
    end = end or (cols - 1, rows - 1)
    rnd = random.Random(seed)
    seen, stack, opened = {start}, [start], set()
    while stack:
        c, r = stack[-1]
        nb = [(c + dc, r + dr) for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))
              if 0 <= c + dc < cols and 0 <= r + dr < rows and (c + dc, r + dr) not in seen]
        if not nb:
            stack.pop()
            continue
        n = rnd.choice(nb)
        opened.add(frozenset((stack[-1], n)))
        seen.add(n)
        stack.append(n)
    prev, q = {start: None}, [start]
    while q:
        cur = q.pop(0)
        for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cur[0] + dc, cur[1] + dr)
            if n not in prev and frozenset((cur, n)) in opened:
                prev[n] = cur
                q.append(n)
    sol, cur = [], end
    while cur is not None:
        sol.append(cur)
        cur = prev[cur]
    return opened, sol[::-1]


def _maze_svg(cols, rows, opened, cell, x0, y0, theme, sw=0.9, entry=None, exit_=None):
    o = []
    if theme == "pipes":
        from shapely.geometry import box as sbox
        from shapely.ops import unary_union
        hw = cell * 0.27
        parts = []
        for c in range(cols):
            for r in range(rows):
                cx, cy = x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell
                parts.append(sbox(cx - hw, cy - hw, cx + hw, cy + hw))
        for e in opened:
            (a, b) = tuple(e)
            ax, ay = x0 + (a[0] + 0.5) * cell, y0 + (a[1] + 0.5) * cell
            bx, by = x0 + (b[0] + 0.5) * cell, y0 + (b[1] + 0.5) * cell
            parts.append(sbox(min(ax, bx) - hw, min(ay, by) - hw, max(ax, bx) + hw, max(ay, by) + hw))
        for (c, r), side in ((entry, -1), (exit_, 1)):
            if c is None:
                continue
            cy = y0 + (r + 0.5) * cell
            xa = x0 + (c + 0.5) * cell
            xb = x0 - 2 if side < 0 else x0 + cols * cell + 2
            parts.append(sbox(min(xa, xb), cy - hw, max(xa, xb), cy + hw))
        u = unary_union(parts).buffer(0.9, join_style=1).buffer(-0.9, join_style=1)
        geoms = [u] if u.geom_type == "Polygon" else list(u.geoms)
        d = ""
        for g in geoms:
            for ring in [g.exterior] + list(g.interiors):
                d += "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in ring.coords) + " Z "
        o.append(f'<path d="{d}" fill="{PAPER}" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
        return "".join(o)
    if theme == "gears":
        for c in range(cols):
            for r in range(rows):
                cx, cy = x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell
                o.append(f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({-13.5 if (c + r) % 2 == 0 else 4.5})">'
                         f'<path d="{_gear_d(cell * 0.47, cell * 0.37, 10)}" fill="{PAPER}" stroke="{INK}" '
                         f'stroke-width="0.35"/><circle r="{cell * 0.07:.2f}" fill="{PAPER}" stroke="{INK}" '
                         f'stroke-width="0.35"/></g>')
    # walls
    segs = []
    for c in range(cols):
        for r in range(rows):
            x, y = x0 + c * cell, y0 + r * cell
            if r == 0:
                segs.append((x, y, x + cell, y))
            if c == 0 and (c, r) != entry:
                segs.append((x, y, x, y + cell))
            if c == cols - 1 and (c, r) != exit_:
                segs.append((x + cell, y, x + cell, y + cell))
            if r == rows - 1:
                segs.append((x, y + cell, x + cell, y + cell))
            if c + 1 < cols and frozenset(((c, r), (c + 1, r))) not in opened:
                segs.append((x + cell, y, x + cell, y + cell))
            if r + 1 < rows and frozenset(((c, r), (c, r + 1))) not in opened:
                segs.append((x, y + cell, x + cell, y + cell))
    d = " ".join(f"M{a:.2f},{b:.2f} L{c_:.2f},{d_:.2f}" for a, b, c_, d_ in segs)
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    return "".join(o)


def maze(out, cols=11, rows=7, seed=1, w=W, h=100, theme="walls", start_icon=None, end_icon=None,
         start_label="Start", end_label="Finish", start_row=0, end_row=None, title="Maze", task=None, key=True,
         icon_size=16.0, path_letters=None, decoys=12):
    """(b) A one-solution maze from a grid seed, entered on the left (row start_row), left on the right (end_row).
    theme: "walls" (classic), "gears" (a gear in every cell: follow the gear chain where the walls let gears mesh),
    "pipes" (walk inside the tubes: water adventures). start_icon / end_icon: icon("crank"), sym_icon("coil-idle"),
    or any f(cx, cy, s) -> markup. task: what the child does (for <title>). Answer key: the solved maze, small and
    upside down, in the right-hand column.
    path_letters="GEARS": the letters sit in order along the one solution path (a secret word), and `decoys` other
    letters sit in dead ends, so only the right path spells the word (cells >= 9 mm)."""
    end_row = rows - 1 if end_row is None else end_row
    side = icon_size + 8
    key_w = 34.0 if key else 0
    cell = min((w - 2 * side - 2) / cols, (h - 4) / rows)
    if cell < 7.5:
        raise SystemExit(f"maze: cells {cell:.1f} mm are too small for a child's pencil (>= 7.5 mm): fewer cols/rows")
    gw, gh = cols * cell, rows * cell
    x0, y0 = (w - gw) / 2, (h - gh) / 2
    opened, sol = maze_grid(cols, rows, seed, (0, start_row), (cols - 1, end_row))
    o = [_maze_svg(cols, rows, opened, cell, x0, y0, theme, 0.9 if theme != "gears" else 1.1,
                   (0, start_row), (cols - 1, end_row))]
    if path_letters:
        word = path_letters.replace(" ", "")
        if len(word) > len(sol) - 2:
            raise SystemExit("maze: the word is longer than the path")
        step = (len(sol) - 1) / (len(word) + 1)
        on = {sol[round(step * (i + 1))]: ch for i, ch in enumerate(word)}
        rnd = random.Random(seed + 101)
        off = [(c, r) for c in range(cols) for r in range(rows) if (c, r) not in set(sol)]
        rnd.shuffle(off)
        abc = "ABCDEFGHIKLMNOPRSTUVWY"
        on.update({cl: rnd.choice(abc) for cl in off[:decoys]})
        for (c, r), ch in on.items():
            o.append(t(x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell + TXT * 0.36, ch, max(TXT, 4.4), 700, "middle"))
    sy, ey = y0 + (start_row + 0.5) * cell, y0 + (end_row + 0.5) * cell
    o.append(f'<path d="M{x0 - 5:.2f},{sy:.2f} l3.2,0 m-1.6,-1.6 l1.6,1.6 l-1.6,1.6" fill="none" stroke="{INK}" '
             f'stroke-width="0.7" stroke-linecap="round"/>')
    if start_icon:
        o.append(_drawer(start_icon)(x0 - side / 2 - 3, sy, icon_size))
    if end_icon:
        o.append(_drawer(end_icon)(x0 + gw + side / 2 + 3, ey, icon_size))
    lab_y = lambda yy: yy + icon_size / 2 + TXT * 1.1 if yy + icon_size / 2 + TXT * 1.3 < h else yy - icon_size / 2 - 1.5
    o.append(t(x0 - side / 2 - 3, lab_y(sy), start_label, TXT, 700, "middle"))
    o.append(t(x0 + gw + side / 2 + 3, lab_y(ey), end_label, TXT, 700, "middle"))
    if key:   # small solved copy, upside down, in the right-hand column, in the half away from the end icon
        colw = w - (x0 + gw)
        kc = min(2.4, (colw - 2) / cols)
        kw, kh = cols * kc, rows * kc
        kx = w - kw - 0.5
        ky = 0.5 if ey > h / 2 else h - kh - 0.5
        mini = _maze_svg(cols, rows, opened, kc, 0, 0, "walls", 0.25, (0, start_row), (cols - 1, end_row))
        pl = " L".join(f"{(c + 0.5) * kc:.2f},{(r + 0.5) * kc:.2f}" for c, r in sol)
        mini += (f'<path d="M{-kc:.2f},{(start_row + .5) * kc:.2f} L{pl} L{(cols + 1) * kc:.2f},{(end_row + .5) * kc:.2f}" '
                 f'fill="none" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')
        o.append(f'<g transform="translate({kx + kw:.2f},{ky + kh:.2f}) rotate(180)" opacity="0.75">{mini}</g>')
    body = "".join(o)
    return _write(out, w, h, f"{title}: {task or 'find the one way from ' + start_label + ' to ' + end_label}. "
                  f"The answer is printed small and upside down in the corner.", body, lineart_defs(body))


# ================================================================ (c) spot the differences
def spot_differences(out, scene, changes, w=W, h=118, title="Spot the differences", task=None, key_h=21.0):
    """(c) Two copies of one scene side by side; the right one has N deliberate changes (3-7, usually 5).
    scene(p, on): draw the scene into panel p (89 mm wide); `on` is the set of change ids to apply.
    changes: [(id, (x, y), r, "what changed")]: (x, y) and r mark the change in panel mm (for the answer key).
    Checks that every change on its own alters the picture. Answer key: the changed scene, small and upside down,
    with a ring round each change; a row of N tick circles under the pictures."""
    n = len(changes)
    if not 3 <= n <= 7:
        raise SystemExit("spot_differences: use 3-7 changes")
    ids = [c[0] for c in changes]
    pw = (w - 4) / 2
    ph = h - key_h - 2.5
    base = scene_markup(scene, out, pw, ph, "sdA", set())[1]
    for cid in ids:
        if scene_markup(scene, out, pw, ph, "sdA", {cid})[1] == base:
            raise SystemExit(f"spot_differences: change {cid!r} does not change the picture")
    dA, bA, _ = scene_markup(scene, out, pw, ph, "sdA", set())
    dB, bB, _ = scene_markup(scene, out, pw, ph, "sdB", set(ids))
    dK, bK, _ = scene_markup(scene, out, pw, ph, "sdK", set(ids))
    bK = re.sub(r"<text\b.*?</text>", "", bK, flags=re.S)
    o = [bA, f'<g transform="translate({pw + 4:.2f},0)">{bB}</g>']
    # tick row
    ty = ph + 2.5 + key_h / 2
    o.append(t(0, ty + TXT * 0.36, f"Found:", TXT, 700))
    x = cap_w("Found:", TXT) + 4
    for i in range(n):
        o.append(f'<circle cx="{x + 3.2 + i * 8:.2f}" cy="{ty:.2f}" r="3" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    # key: scale so it fits in 15 mm height at the right
    kk = key_h / ph
    kw = pw * kk
    rings = "".join(f'<circle cx="{x_:.2f}" cy="{y_:.2f}" r="{r_ + 1.5:.2f}" fill="none" stroke="{INK}" '
                    f'stroke-width="{0.45 / kk:.2f}"/>' for _, (x_, y_), r_, _l in changes)
    kx, ky = w - kw - 0.3, ph + 2.2
    o.append(f'<g transform="translate({kx + kw:.2f},{ky + key_h:.2f}) rotate(180) scale({kk:.4f})">'
             f'<g opacity="0.55">{bK}</g>{rings}</g>')
    o.append(key_text(kx - 2, ty + TXT * 0.36, "Answers"))
    body = "".join(o)
    what = "; ".join(c[3] for c in changes)
    return _write(out, w, h, f"{title}: two pictures; the right one has {n} changes. Answers: {what}.", body,
                  _merge_defs(dA, dB, dK))


# ================================================================ (d) find and count
class Item:
    """n copies of a small thing to hide: draw = icon name ("gear", "nut", "marble", "star", "drop", "leaf", "cam",
    "block", "feather", "key", "bolt", "clock", "crank", "bucket", "syringe", "flag"), "sym:<symbol id>" or a function
    (cx, cy, s, rot) -> markup; label = plural for the key ("gears"); size in mm (6-10 reads well)."""

    def __init__(self, draw, n, label, size=7.5, rotate=True):
        self.draw, self.n, self.label, self.size, self.rotate = draw, n, label, size, rotate


def find_and_count(out, scene, items, w=W, h=110, seed=1, avoid=(), title="Find and count", task=None):
    """(d) A busy line-art scene with small things hidden in it, and a tally column: picture + "How many?" + a box.
    scene(p): draws the scene (p.bg, p.char, ... as in make_comic.py). Items never cover a face, a caption or each
    other, nor any rectangle in avoid=[(x, y, w, h)] (scene mm). Answer key upside down under the tally."""
    from shapely.geometry import Point, box as sbox
    col = 40.0
    sw_, sh_ = w - col - 3, h
    defs, body, p = scene_markup(scene, out, sw_, sh_, "fc")
    rnd = random.Random(seed)
    keep = [Point(fx, fy).buffer(fr * 1.05) for c in p.chars for fx, fy, fr in c["faces"]]
    for ly in p.layers:              # whole characters too (their fixed traits stay visible), Coil included
        if ly[0] == "use" and not ly[1].startswith(("bg-", "prop-")):
            _, sid, x, y, ww, hh = ly
            mx = 0.2 if not sid.startswith("coil") else 0.0
            keep.append(sbox(x + ww * mx, y + hh * 0.05, x + ww * (1 - mx), y + hh * 0.97))
    keep += [sbox(c["x"], c["y"], c["x"] + c["w"], c["y"] + c["h"]) for c in p.captions]
    keep += [sbox(x, y, x + ww, y + hh) for x, y, ww, hh in avoid]
    placed, o = [], []
    for it in items:
        dr = _drawer(it.draw)
        for k in range(it.n):
            for attempt in range(4000):
                x = rnd.uniform(it.size * 0.7, sw_ - it.size * 0.7)
                y = rnd.uniform(it.size * 0.7, sh_ - it.size * 0.7)
                c = Point(x, y).buffer(it.size * 0.55)
                if any(c.intersects(g) for g in keep) or any(c.distance(g) < 3.0 for g in placed):
                    continue
                placed.append(c)
                rot = rnd.uniform(-35, 35) if it.rotate else 0
                o.append(dr(x, y, it.size, rot))
                break
            else:
                raise SystemExit(f"find_and_count: no room for {it.label} {k + 1}: fewer items or a bigger scene")
    sc = body + "".join(o)
    # tally column
    tx = sw_ + 3
    rowh = min(24.0, (h - 12) / len(items))
    tl = [f'<rect x="{tx:.2f}" y="0.3" width="{col - 0.3:.2f}" height="{h - 0.6:.2f}" rx="3" fill="{PAPER}" '
          f'stroke="{INK}" stroke-width="0.6"/>', t(tx + col / 2, 7, "How many?", TXT, 700, "middle")]
    for i, it in enumerate(items):
        cy = 12 + rowh * (i + 0.5)
        tl.append(_drawer(it.draw)(tx + 9, cy, min(12.0, it.size * 1.5), 0))
        tl.append(f'<rect x="{tx + 19:.2f}" y="{cy - 5:.2f}" width="15" height="10" rx="1.5" fill="{PAPER}" '
                  f'stroke="{INK}" stroke-width="0.6"/>')
    ans = ", ".join(f"{it.n} {it.label}" for it in items)
    nb = ", ".join(f"{it.n}\u00a0{it.label.replace(' ', chr(160))}" for it in items)
    kx = tx + col - 2.5
    lines = _key_lines("Answers: " + nb, col - 5)
    for j, ln in enumerate(lines):                 # upside down: the first line sits lowest on the page
        tl.append(key_text(kx, h - 2.5 - (len(lines) - 1 - j) * TXT * 1.2, ln, "end"))
    allb = sc + "".join(tl)
    return _write(out, w, h, f"{title}: {task or 'find the hidden things in the picture and count them'}. "
                  f"Answers: {ans}.", allb, _merge_defs(defs, lineart_defs(allb)))


def _key_lines(s, width):
    out, cur = [], ""
    for wd in s.split(" "):
        if cur and cap_w(cur + " " + wd, TXT) > width:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    out.append(cur)
    # upside down text reads bottom line first: reverse so the first words are read first after turning the page
    return out[::-1]


# ================================================================ (e) design your own
def shaft_starter(cx, cy, r=2.6, label="shaft", label_fill=MIST):
    """starter for a cam / wheel design: the shaft hole with a cross and a small label"""
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{PAPER}" stroke="{INK}" stroke-width="0.7"/>'
            f'<path d="M{cx - r * 0.6:.2f},{cy:.2f} L{cx + r * 0.6:.2f},{cy:.2f} M{cx:.2f},{cy - r * 0.6:.2f} '
            f'L{cx:.2f},{cy + r * 0.6:.2f}" stroke="{INK}" stroke-width="0.5"/>'
            + (f'<rect x="{cx + r + 0.8:.2f}" y="{cy + r + 0.2:.2f}" width="{cap_w(label, TXT) + 1.4:.2f}" '
               f'height="{TXT * 1.15:.2f}" fill="{PAPER}"/>' + t(cx + r + 1.5, cy + r + TXT, label, TXT, 500, "start", label_fill)
               if label else ""))


def design_frame(out, starter=None, hint="Draw your own here.", choices=(), ask="My guess:", after="I tested it:",
                 w=W, h=100, frames=1, frame_labels=None, grid=True, lines=2, title="Design your own", helper=None,
                 hint_fill=MIST):
    """(e) A drawing frame (or 2-3 side by side, frame_labels=["Before", "After"]) with a light dot grid and an
    optional starter (markup in page mm, e.g. shaft_starter(55, 50)), and a prediction column: ask + tick boxes for
    `choices` = [("goes up", icon or None), ...] + after + write lines. Text >= 11 pt.
    helper: a character symbol id (e.g. "pia-point-l") drawn as line art at the foot of the guess column."""
    col = 58.0 if choices or lines else 0
    fw = (w - col - 4 * frames) / frames if col else (w - 4 * (frames - 1)) / frames
    o = []
    for i in range(frames):
        x = i * (fw + 4)
        o.append(f'<rect x="{x + 0.3:.2f}" y="0.3" width="{fw - 0.6:.2f}" height="{h - 0.6:.2f}" rx="3" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="0.7" stroke-dasharray="2.4 1.6"/>')
        top = 2.5 + TXT
        if frame_labels:
            o.append(t(x + 3, top + 0.5, frame_labels[i], TXT, 700))
            top += TXT * 1.4
        if hint and i == 0:
            o.append(t(x + fw / 2 if not frame_labels else x + 3 + cap_w(frame_labels[0], TXT) + 3, 2.5 + TXT + 0.5,
                       hint, TXT, 500, "middle" if not frame_labels else "start", hint_fill))
        if grid:
            dots = []
            gx0, gy0 = x + 5, top + 4
            for gx in range(int((fw - 10) // 6) + 1):
                for gy in range(int((h - gy0 - 4) // 6) + 1):
                    dots.append(f"M{gx0 + gx * 6:.2f},{gy0 + gy * 6:.2f} h0.01")
            o.append(f'<path d="{" ".join(dots)}" stroke="{GREY}" stroke-width="0.7" stroke-linecap="round"/>')
    if starter:
        o.append(starter)
    if col:
        cx = w - col
        o.append(f'<rect x="{cx:.2f}" y="0.3" width="{col - 0.3:.2f}" height="{h - 0.6:.2f}" rx="3" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="0.6"/>')
        y = 3 + TXT
        o.append(t(cx + 3, y, ask, TXT, 700))
        y += 3
        for lab, ic in choices:
            o.append(f'<rect x="{cx + 3:.2f}" y="{y:.2f}" width="6" height="6" rx="1" fill="{PAPER}" stroke="{INK}" '
                     f'stroke-width="0.6"/>')
            tx = cx + 11
            if ic:
                o.append(_drawer(ic)(cx + 15, y + 3, 7.5))
                tx = cx + 21
            o.append(t(tx, y + 3 + TXT * 0.36, lab, TXT, 500))
            y += 9.5
        if lines:
            y += 2.5
            o.append(t(cx + 3, y + TXT * 0.6, after, TXT, 700))
            y += 4
            for k in range(lines):
                y += 9
                o.append(f'<path d="M{cx + 3:.2f},{y:.2f} L{w - 3:.2f},{y:.2f}" stroke="{INK}" stroke-width="0.4"/>')
        if y > h - 2:
            raise SystemExit(f"design_frame: the guess column needs {y:.0f} mm; make h bigger or drop a choice/line")
        if helper and h - y > 22:
            hh = min(h - y - 3, 46.0)
            vb = viewbox(helper)
            hs = hh * vb[3] / 190                  # symbol box height (feet at y 190 of 200)
            hw = vb[2] * hs / vb[3]
            o.append(f'<use href="#{helper}--line" x="{w - col / 2 - hw / 2:.2f}" y="{h - 1.5 - hh:.2f}" '
                     f'width="{hw:.2f}" height="{hs:.2f}"/>')
    body = "".join(o)
    return _write(out, w, h, f"{title}: {hint} " + (f"{ask} " + ", ".join(c[0] for c in choices) + "." if choices else ""),
                  body, lineart_defs(body))
