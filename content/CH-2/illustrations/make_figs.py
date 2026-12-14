#!/usr/bin/env python3
"""CH-2 technical figures (stage 3, s3-r7-CH-2): the parts tray (page 2), the three guess cards (page 6), steps 1-6
(page 7), Try it 1 steps 7-14 (page 8), Try it 2 steps 15-22 (page 9), the tick row (page 10) and the science contrast
(page 11, after the reveal). Writes figures.json.

Every printed part is the CAD solid of experiments/CH-2/cad/ch_2.py in its use frame (cadfig.py: trough(), upright_use(),
bar_use(), clip_use()); a part that moves is the same projection shifted along z (orthographic: a z shift is a fixed 2D
offset). Paper strips are household items, drawn in the same projection in the plane of the clip jaws
(features.json strip_N_start_line / strip_N_end), hidden behind the trough's walls except through its opening.
Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at the
wrist. Before page 11 no strip shows a colour: dots are plain dark grey, the wet part of a strip is light grey.
Every colour shown after the reveal also carries a pattern and its colour word (colour-blind readers).

Run: .venv/bin/python content/CH-2/illustrations/make_figs.py [figure ...]
"""
import json
import math
import os
import sys

from shapely.geometry import MultiPoint, Polygon as SPoly
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
VIEW = (22, -20)          # every frame figure: from the front, a little above and from the left (rule 9: one orientation)
DOTC = "#3a3f45"          # a dot before the reveal: plain dark grey
WETC = "#d9dde2"          # the wet part of a strip before the reveal: light grey
WATERC = "#bcd8ef"
PAPERC = "#ffffff"
BROWN = "#8a5a2b"
BLUE, YELLOW, PINK, PURPLE, GREEN = "#2f6fb0", "#f2c230", "#e0569a", "#8a5cb8", "#3a9a5a"
HATCH = "#c9ced5"
ROLLC = "#f4f1e8"

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, colour=C.INK):
    t = tr(s)
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight, colour=colour)


def tag(x, y, s, col, anchor="middle"):
    t = tr(s)
    w = lab_w(t) + 4.9
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
            f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
            + C.text(x0 + 3.9, y, t, size=LAB, anchor="start", weight=700))


def patterns():
    """colour + texture for every band colour (colour-blind cue), and the hatch"""
    o = ('<defs><pattern id="hatch" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="1.6" height="1.6" fill="{HATCH}"/><path d="M0,0 L0,1.6" stroke="#9aa3ad" stroke-width="0.45"/></pattern>')
    o += (f'<pattern id="p-blue" width="1.4" height="1.4" patternUnits="userSpaceOnUse"><rect width="1.4" height="1.4" fill="{BLUE}"/>'
          f'<path d="M0,0.7 H1.4" stroke="#ffffff" stroke-opacity="0.55" stroke-width="0.3"/></pattern>'
          f'<pattern id="p-yellow" width="1.6" height="1.6" patternUnits="userSpaceOnUse"><rect width="1.6" height="1.6" fill="{YELLOW}"/>'
          f'<circle cx="0.8" cy="0.8" r="0.28" fill="{C.INK}" fill-opacity="0.45"/></pattern>'
          f'<pattern id="p-pink" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="1.6" height="1.6" fill="{PINK}"/>'
          f'<path d="M0.8,0 V1.6" stroke="#ffffff" stroke-opacity="0.6" stroke-width="0.35"/></pattern>'
          f'<pattern id="p-purple" width="1.6" height="1.6" patternUnits="userSpaceOnUse"><rect width="1.6" height="1.6" fill="{PURPLE}"/>'
          f'<path d="M0.8,0 V1.6 M0,0.8 H1.6" stroke="#ffffff" stroke-opacity="0.5" stroke-width="0.25"/></pattern>'
          f'<pattern id="p-green" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="1.6" height="1.6" fill="{GREEN}"/>'
          f'<path d="M0.8,0 V1.6" stroke="#ffffff" stroke-opacity="0.55" stroke-width="0.3"/></pattern></defs>')
    return o


BANDFILL = {"blue": "url(#p-blue)", "yellow": "url(#p-yellow)", "pink": "url(#p-pink)", "purple": "url(#p-purple)", "green": "url(#p-green)"}


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, patterns() + body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None, extra=""):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}{extra}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def badge(x, y, n):
    return C.badge(x, y, str(n), r=2.9)


# ---------------------------------------------------------------- the frame (CAD), one projection for every figure
_P = {}


def proj(view=VIEW):
    if view not in _P:
        items = C.frame_items(clips=(1, 2, 3, 4, 5))
        _P[view] = C.Proj(items, view)
    return _P[view]


def fr(box, only, view=VIEW, pad=0.03, region=None, extra=()):
    """a Frame of the full projection fitted to the parts in `only` (plus extra world points)"""
    P = proj(view)
    if region is None:
        x0, y0, x1, y1 = C.auto_region(P, pad=0.0, only=only)
        for xyz in extra:
            px, py = P.p(xyz)
            x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
        dx, dy = (x1 - x0) * pad, (y1 - y0) * pad
        region = (x0 - dx, y0 - dy, x1 + dx, y1 + dy)
    return C.Frame(P, region, box)


def off(Fr, dz):
    """the 2D offset of a z shift (orthographic)"""
    a, b = Fr.w((0, 0, 0)), Fr.w((0, 0, dz))
    return b[0] - a[0], b[1] - a[1]


def draw(Fr, names, dz=0.0, lw=0.25, ghost=False):
    g = Fr.paint(names, lw)
    if dz or ghost:
        ox, oy = off(Fr, dz)
        op = ' opacity="0.45"' if ghost else ""
        g = f'<g transform="translate({ox:.2f},{oy:.2f})"{op}>{g}</g>'
    return g


def P2(Fr, xyz):
    return Fr.P.p(xyz)


def opening(Fr):
    """the trough's open top (inner rim), projected mm"""
    a, b = I["TR_L"] / 2 - I["WALL"], I["TR_W"] / 2 - I["WALL"]
    return SPoly([P2(Fr, (x, y, I["TR_H"])) for x, y in ((-a, -b), (a, -b), (a, b), (-a, b))])


def trough_sil(Fr):
    return [r["sil"] for r in Fr.P.recs if r["it"].name == "trough"][0]


def front_hides(Fr):
    """what of the trough stands in front of a hanging strip (projected mm): the front wall and the end walls up to the strip's
    plane. The back wall is behind the strip, so its rim never shows through the paper."""
    X, Y, w, zt = I["TR_L"] / 2, I["TR_W"] / 2, I["WALL"], I["TR_H"]
    ys = I["CLIP_Y0"] + I["LEG_T"]
    out = []
    for x0, x1, y0, y1 in ((-X, X, -Y, -Y + w), (-X, -X + w, -Y, ys), (X - w, X, -Y, ys)):
        out.append(MultiPoint([P2(Fr, (x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (0, zt)]).convex_hull)
    return unary_union(out)


def water(Fr, part="all"):
    """the water surface at the fill line, seen through the opening; part 'back' (behind the strips' plane) or 'front'"""
    a, b = I["TR_L"] / 2 - I["WALL"] - 0.2, I["TR_W"] / 2 - I["WALL"] - 1.0
    ys = I["CLIP_Y0"] + I["LEG_T"]
    y0, y1 = {"all": (-b, b), "back": (ys, b), "front": (-b, ys)}[part]
    z = I["Z_FILL"]
    w = SPoly([P2(Fr, (x, y, z)) for x, y in ((-a, y0), (a, y0), (a, y1), (-a, y1))]).intersection(opening(Fr))
    return f'<path d="{Fr.d(w)}" fill="{WATERC}" fill-opacity="{0.85 if part != "front" else 0.55}" stroke="#6f9cc4" stroke-width="0.2"/>'


def strip3d(Fr, place, notch=0, dz=0.0, dot=True, start=True, letter=None, note=False, under=False, cloud=False, hidden=True):
    """a paper strip hanging from the clip at `place` (1-5): bottom end Z_STRIP_END (5 mm lower on the arrow notch), up to
    the jaw tips (10 mm inside the jaws); start line 15 mm up, a plain grey dot on it (or at the very end: under=True)."""
    x = I["PLACES"][place - 1]
    y = I["CLIP_Y0"] + I["LEG_T"]
    zb = I["Z_STRIP_END"] - notch * I["NOTCH_STEP"] + dz
    zt = zb + I["STRIP_L"] - I["JAW_L"]
    hw = I["STRIP_W"] / 2
    sp = SPoly([P2(Fr, (x + a, y, z)) for a, z in ((-hw, zb), (hw, zb), (hw, zt), (-hw, zt))])
    if hidden and dz < I["TR_H"]:
        sp = sp.difference(front_hides(Fr))
    o = f'<path d="{Fr.d(sp)}" fill="{PAPERC}" stroke="{C.INK}" stroke-width="0.25" stroke-linejoin="round"/>'
    zs = zb + I["START_LINE"]
    if start:
        a, b = Fr.w((x - hw + 1, y, zs)), Fr.w((x + hw - 1, y, zs))
        o += poly([a, b], "#6b7078", 0.25)
    if note:
        a, b = Fr.w((x - hw + 3, y, zs)), Fr.w((x + hw - 3, y, zs))
        o += poly([a, b], DOTC, 0.9)
    elif dot:
        zc = zb + 1.6 if under else zs
        cx, cy = Fr.w((x, y, zc))
        o += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{max(0.45, 1.5 * Fr.s):.2f}" fill="{DOTC}"/>'
    if cloud:
        cx, cy = Fr.w((x, y - 3, zb))
        px, py = P2(Fr, (x, y, zb + 1.6))         # the cloud stays in the water: cut at the trough's opening
        e = SPoly([(px + 13 * math.cos(a / 20 * math.pi), py + 2.6 * math.sin(a / 20 * math.pi)) for a in range(40)]).intersection(opening(Fr))
        o += f'<path d="{Fr.d(e)}" fill="#6f767e" fill-opacity="0.5"/>'
    if letter:
        cx, cy = Fr.w((x, y, zt - 14))
        o += smark(cx, cy, letter)
    return o


STRIP_MARK = {1: "*", 2: "A", 3: "B", 4: "Br", 5: "?"}      # the child's own pencil marks, step 16 on (* = a drawn star)


def star(cx, cy, r=1.7, col="#3b4046"):
    pts = [(cx + (r if k % 2 == 0 else r * 0.42) * math.sin(math.pi * k / 5), cy - (r if k % 2 == 0 else r * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
    return poly(pts, col, 0.3, fill=col, close=True)


def smark(cx, cy, m, size=LAB, halo=False):
    """a strip's mark (letter, ? or star), centred on (cx, cy); halo: white behind it where it is wider than the strip"""
    o = ""
    if halo:
        w = 3.6 if m == "*" else lab_w(m, size)
        o = f'<rect x="{cx - w / 2 - 0.25:.2f}" y="{cy - size * 0.5:.2f}" width="{w + 0.5:.2f}" height="{size:.2f}" rx="0.5" fill="#ffffff"/>'
    return o + (star(cx, cy) if m == "*" else C.text(cx, cy + size * 0.36, m, size=size, weight=800, colour="#3b4046"))


def strip_marks(Fr, places, dz=0.0, frac=0.80, halo=True):
    """the marks on hanging strips, at one height, drawn last so nothing covers them"""
    o = ""
    for p in places:
        cx, cy = Fr.w((I["PLACES"][p - 1], I["CLIP_Y0"] + I["LEG_T"], I["Z_STRIP_END"] + dz + I["STRIP_L"] * frac))
        o += smark(cx, cy, STRIP_MARK[p], halo=halo)
    return o


def tick(x, y, s=2.4):
    d = f"M{x - s * 0.5:.2f},{y:.2f} L{x - s * 0.1:.2f},{y + s * 0.45:.2f} L{x + s * 0.6:.2f},{y - s * 0.55:.2f}"
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{C.LEAF}" stroke-width="1.0" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(x, y, s=2.2):
    d = f"M{x - s / 2:.2f},{y - s / 2:.2f} l{s:.2f},{s:.2f} M{x + s / 2:.2f},{y - s / 2:.2f} l{-s:.2f},{s:.2f}"
    return (f'<path d="{d}" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{C.CORAL}" stroke-width="1.0" stroke-linecap="round"/>')


def holders(Fr, z=62.0, s=0.5):
    """a grown-up's two hands, one on each upright (cut at the wrist), as in the steps that put the top bar on or take it off"""
    o = ""
    for side in (-1, 1):
        x, y = Fr.w((side * (I["UP_XC"] + 3), I["UP_Y0"], z))
        o += C.hand(x, y, s=s, ang=0 if side > 0 else 180)
    return o


# ---------------------------------------------------------------- household items, drawn flat
def strip2d(x, y, w=8.0, h=40.0, dot="start", wet=None, letter=None, note=False, bands=(), start=True, dashed_edge=None, mark=None,
            line=True):
    """a strip lying flat / seen straight on: top-left (x, y), the bottom end at y + h; start line at 15/120 of h from the
    bottom; dot: 'start' | 'end' | None; wet: fraction of the length wet from the bottom (light grey); bands: [(frac, colour)]"""
    s = h / 120.0
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{PAPERC}" stroke="{C.INK}" stroke-width="0.35"/>'
    if wet:
        o += f'<rect x="{x + 0.18:.2f}" y="{y + h - wet * h:.2f}" width="{w - 0.36:.2f}" height="{wet * h - 0.18:.2f}" fill="{WETC}"/>'
    if dashed_edge:
        ye = y + h - dashed_edge * h
        o += poly([(x, ye), (x + w, ye)], C.INK, 0.35, dash="1 0.8")
    ys = y + h - 15 * s
    if start and line:
        o += poly([(x + 0.5, ys), (x + w - 0.5, ys)], "#6b7078", 0.3)
    bh = min(2.8, 0.1 * h)
    for frac, col in bands:
        yb = y + h - frac * h
        o += f'<rect x="{x + 1.0:.2f}" y="{yb - bh / 2:.2f}" width="{w - 2.0:.2f}" height="{bh:.2f}" rx="{bh * 0.42:.2f}" fill="{BANDFILL[col]}" stroke="{C.INK}" stroke-width="0.2"/>'
    if note:
        o += poly([(x + 1.5, ys), (x + w - 1.5, ys)], DOTC, 1.1)
    elif dot == "start":
        o += f'<circle cx="{x + w / 2:.2f}" cy="{ys:.2f}" r="{max(0.5, 1.5 * s):.2f}" fill="{DOTC}"/>'
    elif dot == "end":
        o += f'<circle cx="{x + w / 2:.2f}" cy="{y + h - max(0.6, 1.5 * s):.2f}" r="{max(0.5, 1.5 * s):.2f}" fill="{DOTC}"/>'
    if mark is not None:
        ym = y + h - mark * h
        o += poly([(x + w * 0.2, ym), (x + w * 0.8, ym)], "#4a4f56", 0.5)
    if letter:
        o += smark(x + w / 2, y + 20 * s, letter)
    return o


def pen(x, y, ang=0.0, s=1.0, body="#2b2f33", tape=None, capped=False):
    """a felt-tip pen, tip at (x, y), lying along ang (deg; 0 = tip to the left, body to the right); tape: letter on tape"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.2f})">'
    o += f'<path d="M0,0 L2.2,-0.8 L2.2,0.8 Z" fill="{body}" stroke="{C.INK}" stroke-width="0.25"/>'
    o += f'<path d="M2.2,-1.4 L5.0,-2.0 L5.0,2.0 L2.2,1.4 Z" fill="#e8e8e8" stroke="{C.INK}" stroke-width="0.3"/>'
    o += f'<rect x="5.0" y="-2.1" width="18" height="4.2" rx="1.0" fill="{body}" stroke="{C.INK}" stroke-width="0.3"/>'
    if capped:
        o += f'<rect x="-1.0" y="-2.4" width="7.0" height="4.8" rx="1.2" fill="{body}" stroke="{C.INK}" stroke-width="0.3"/>'
    if tape:
        o += f'<rect x="10.5" y="-2.5" width="6.4" height="5.0" fill="#f6edc8" stroke="{C.INK}" stroke-width="0.3"/>'
    o += "</g>"
    if tape:
        a = math.radians(ang)
        cx, cy = x + (13.7 * s) * math.cos(a), y + (13.7 * s) * math.sin(a)
        o += C.text(cx, cy + 1.4, tr(tape), size=LAB, weight=800)
    return o


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def ruler(x, y, L=40.0, h=4.0, marks=15):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{L:.2f}" height="{h:.2f}" fill="#f7efd2" stroke="{C.INK}" stroke-width="0.35"/>'
    return o


def pot(x, base, w=8.0, h=9.0, liquid=WATERC):
    o = poly([(x - w / 2, base - h), (x + w / 2, base - h), (x + w * 0.38, base), (x - w * 0.38, base)], C.INK, 0.4, fill="#ffffff", close=True)
    if liquid:
        o += poly([(x - w * 0.47, base - h * 0.62), (x + w * 0.47, base - h * 0.62), (x + w * 0.38, base - 0.3), (x - w * 0.38, base - 0.3)], "none", 0.1, fill=liquid, close=True)
    o += f'<ellipse cx="{x:.2f}" cy="{base - h:.2f}" rx="{w / 2:.2f}" ry="{w * 0.12:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    return o


def roll_sheet(x, y, w, h):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.6" fill="{ROLLC}" stroke="#9aa3ad" stroke-width="0.4"/>'
    for i in range(1, int(w / 4)):
        o += f'<circle cx="{x + i * 4:.2f}" cy="{y + 1.4:.2f}" r="0.25" fill="#c8c2b0"/><circle cx="{x + i * 4:.2f}" cy="{y + h - 1.4:.2f}" r="0.25" fill="#c8c2b0"/>'
    return o


def bowl_floor(x0, y0, x1, y1):
    return f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="3" fill="#e3ebf2" stroke="#8fa3b6" stroke-width="0.5"/>'


def tickbox(x, y, s=5.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'


def eye(x, y, r=2.4):
    return (f'<path d="M{x - r * 1.6:.2f},{y:.2f} Q{x:.2f},{y - r * 1.3:.2f} {x + r * 1.6:.2f},{y:.2f} Q{x:.2f},{y + r * 1.3:.2f} {x - r * 1.6:.2f},{y:.2f} Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.55:.2f}" fill="{C.INK}"/>')


def clock(x, y, r, label_txt):
    o = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    o += f'<path d="M{x:.2f},{y:.2f} L{x:.2f},{y - r * 0.7:.2f} M{x:.2f},{y:.2f} L{x + r * 0.5:.2f},{y + r * 0.1:.2f}" stroke="{C.INK}" stroke-width="0.5" stroke-linecap="round"/>'
    o += f'<path d="M{x:.2f},{y - r:.2f} A{r:.2f},{r:.2f} 0 0 1 {x + r:.2f},{y:.2f} L{x:.2f},{y:.2f} Z" fill="{C.SUN}" fill-opacity="0.45"/>'
    return o + label(x, y + r + 4.4, label_txt, halo=False)


def no_hand(x, y, r=3.4):
    """hands off: a hand in a crossed circle"""
    return (C.hand(x, y, s=0.42, ang=-90, press=True) + f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
            f'<path d="M{x - r * 0.7:.2f},{y + r * 0.7:.2f} L{x + r * 0.7:.2f},{y - r * 0.7:.2f}" stroke="{C.CORAL}" stroke-width="0.6"/>')


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 30.0
    body = ""
    arrows = []
    # trough
    Fr = fr((1.0, 5.0, 50.0, H - 17.0), ["trough"])
    body += draw(Fr, ["trough"])
    a = Fr.w(C.feat("trough", "fill_line_rib"))
    body += C.arrow(a[0] - 4.0, a[1] - 6.0, a[0] - 0.1, a[1] - 0.15, w=0.45, hs=1.4)
    body += label(a[0] - 4.6, a[1] - 5.4, "fill line", anchor="end", halo=False, weight=600)
    arrows.append({"target": "trough.fill_line_rib", "tip_gap_mm": tipgap(Fr, (a[0] - 0.1, a[1] - 0.15), C.feat("trough", "fill_line_rib"))})
    body += tag(26.0, H - 6.6, "×1 trough", C.MIST) + C.text(26.0, H - 0.8, tr("157 × 110 × 18 mm"), size=LAB, weight=600)
    # upright, standing, with its tag beside it
    Fr = fr((54.0, 0.5, 8.0, H - 1.0), ["upright_l"])
    body += draw(Fr, ["upright_l"])
    body += tag(82.0, 12.0, "×2 upright", C.MIST) + C.text(82.0, 18.6, tr("14 × 3 × 129 mm"), size=LAB, weight=600)
    body += C.text(82.0, 25.0, tr("scale 0 to 100"), size=LAB, weight=600)
    # top bar
    Fr = fr((104.0, 3.0, 46.0, 9.0), ["bar"])
    body += draw(Fr, ["bar"])
    body += label(127.0, 17.2, "places 1 to 5", halo=False, weight=600)
    body += tag(127.0, H - 6.6, "×1 top bar", C.MIST) + C.text(127.0, H - 0.8, tr("160 × 10 × 3 mm"), size=LAB, weight=600)
    # clip
    Fr = fr((156.0, 1.0, 24.0, H - 13.0), ["clip:3"])
    body += draw(Fr, ["clip:3"])
    body += tag(163.5, H - 6.6, "×5 clip", C.MIST) + C.text(163.5, H - 0.8, tr("32 × 16 × 12 mm"), size=LAB, weight=600)
    save("bom.svg", W, H, body, "What you need, the printed parts: the trough with its fill line inside (×1, 157 × 110 × 18 mm); one "
         "upright with its mm scale 0 to 100 (×2, 14 × 3 × 129 mm); the top bar with places 1 to 5 (×1, 160 × 10 × 3 mm); a clip "
         "(×5, 32 × 16 × 12 mm). White PLA.",
         page=2, kind="bom", parts_in_state=["trough", "upright", "top_bar", "strip_clip"], parts_drawn=["trough", "upright", "top_bar", "strip_clip"],
         new_parts=[{"id": "trough", "qty": 1}, {"id": "upright", "qty": 2}, {"id": "top_bar", "qty": 1}, {"id": "strip_clip", "qty": 5}],
         arrows=arrows, shows_answer=False, hides="no strip, no water")


# ================================================================ page 6: guess cards (and the tick row on page 10)
def guess_art(x, y, kind, h=20.0):
    """black line only, differing by shape: stays (one dot), only brown (black strip + brown strip with a wavy line), changes
    (one dot with the same wavy lines above)"""
    o = ""
    if kind == "stays":
        o += strip2d(x - 3.5, y, 7.0, h, dot="start", start=False)
    elif kind == "brown":
        o += strip2d(x - 9.0, y, 7.0, h, dot="start", start=False)
        o += strip2d(x + 2.0, y, 7.0, h, dot="start", start=False)
        ys = y + h - 15 * h / 120
        o += (f'<path d="M{x + 3.2:.2f},{ys - 3.0:.2f} q0.9,-1.2 1.8,0 t1.8,0 t1.8,0" fill="none" stroke="{C.INK}" stroke-width="0.45"/>'
              f'<path d="M{x + 3.2:.2f},{ys - 5.2:.2f} q0.9,-1.2 1.8,0 t1.8,0 t1.8,0" fill="none" stroke="{C.INK}" stroke-width="0.45"/>')
        o += f'<rect x="{x + 2.6:.2f}" y="{y - 0.2:.2f}" width="5.8" height="2.0" fill="{BROWN}" stroke="{C.INK}" stroke-width="0.25"/>'
    else:
        o += strip2d(x - 3.5, y, 7.0, h, dot="start", start=False)
        ys = y + h - 15 * h / 120
        for dy in (3.0, 5.2):        # the same wavy sign for "changes" as on the brown card: no band drawn before the result
            o += f'<path d="M{x - 2.7:.2f},{ys - dy:.2f} q0.9,-1.2 1.8,0 t1.8,0 t1.8,0" fill="none" stroke="{C.INK}" stroke-width="0.45"/>'
    return o


GUESS = [("guess-stays.svg", "stays", "stays"), ("guess-brown.svg", "brown", "only brown"), ("guess-hides.svg", "hides", "changes")]
GALT = {"stays": "one strip with one round dark dot near its bottom, nothing above it",
        "brown": "two strips: the black-pen strip with one dot and nothing above it; beside it a strip with a brown top (the brown pen) and wavy lines above its dot",
        "hides": "one strip with one dot and wavy lines above it, no colour"}


def guess_cards():
    W, H = 56.0, 30.0
    for name, kind, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += guess_art(W / 2, 2.4, kind, h=20.0) + C.text(W / 2, H - 2.4, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: {GALT[kind]}; the word '{word}' under it.", page=6, kind="guess", parts_in_state=[],
             parts_drawn=[], arrows=[], shows_answer=False, hides="one option of three, all offered; black line only, no colour")


def tick_row():
    W, H = 182.0, 34.0
    body = label(0.5, 6.0, "My guess:", anchor="start", halo=False)
    x = max(lab_w(tr("My guess:")), 23.0) + 3.0
    cw = 38.0
    for name, kind, word in GUESS:
        body += f'<rect x="{x:.2f}" y="0.5" width="{cw}" height="25" rx="1.8" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.4"/>'
        body += guess_art(x + (cw - 7) / 2, 1.6, kind, h=16.0)
        body += C.text(x + (cw - 7) / 2, 23.8, tr(word), size=LAB, weight=700)
        body += tickbox(x + cw - 6.2, 2.0)
        x += cw + 2.5
    body += tickbox(x + 0.5, 2.0) + label(x + 6.8, 6.2, "not sure", anchor="start", halo=False)
    body += label(0.5, 32.4, "The black dot:", anchor="start", halo=False)
    x = max(lab_w(tr("The black dot:")), 23.0) + 4.0
    for word in ("stayed black", "changed", "not sure"):
        body += tickbox(x, 28.4) + label(x + 6.4, 32.4, word, anchor="start", halo=False)
        x += lab_w(tr(word)) + 16.0
    save("find-rows.svg", W, H, body, "Two tick rows. My guess, with the three guess cards again (stays, only brown, changes) and not sure. Below it, what the "
         "black dot did: stayed black, changed, or not sure.", page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the same three drawings as the guess cards; all results offered, none marked")


# ================================================================ page 7: steps 1-6 (56 x 40 mm)
SW, SH = 56.0, 52.0


def step1():
    body = bowl_floor(0.6, 6.0, SW - 0.6, SH - 0.6)
    Fr = fr((3.0, 9.0, SW - 6.0, SH - 14.0), ["trough"])
    body += draw(Fr, ["trough"])
    rb = C.feat("trough", "fill_line_rib")
    a = Fr.w((rb[0] + 30, rb[1], rb[2]))
    zx, zy, zr = SW - 10.0, 9.5, 8.6
    k = 3.4
    wx, wy = Fr.P.p((rb[0] + 30, rb[1], rb[2]))
    h = zr / (k * Fr.s)
    zin = draw(C.Frame(Fr.P, (wx - h, wy - h, wx + h, wy + h), (zx - zr, zy - zr, 2 * zr, 2 * zr)), ["trough"], lw=0.5)
    body += C.zoom(zx, zy, zr, zin + C.arrow(zx - 5.4, zy + 6.2, zx - 0.3, zy + 0.3, w=0.5, hs=1.5), src=a, uid="z1")
    body += label(1.5, 4.6, "fill line", anchor="start", halo=False)
    body += label(2.0, SH - 2.0, "bowl", anchor="start", halo=False, weight=600)
    save("step-1.svg", SW, SH, body, "Step 1: the empty trough standing in the washing-up bowl; a zoom circle shows the fill line, a "
         "ridge on the inside of the back wall, below the rim, with an arrow on it.", page=7, kind="build", step="1", parts_in_state=["trough"],
         parts_drawn=["trough"], new_parts=[{"id": "trough", "qty": 1}],
         arrows=[{"target": "trough.fill_line_rib", "tip_gap_mm": 0.0}], shows_answer=False, hides="trough empty")


def bowl_back(Fr):
    """the washing-up bowl (as in step 1) behind the trough: the trough stands in it from step 1 on"""
    x0, y0, x1, y1 = trough_sil(Fr).bounds
    a, b = Fr.f(x0, y1), Fr.f(x1, y0)
    return bowl_floor(a[0] - 1.0, a[1] - 1.0, b[0] + 1.0, b[1] + 1.0)


def step2():
    only = ["trough", "upright_l", "upright_r"]
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 2.0), only, pad=0.02,
            extra=[(s * (I["UP_XC"] + 8), 20, I["Z_BAR_TOP"] + 41) for s in (-1, 1)])
    body = draw(Fr, ["trough"])
    body += draw(Fr, ["upright_l", "upright_r"], dz=40.0)
    body = bowl_back(Fr) + body
    arrows = []
    for s, n in ((-1, "left"), (1, "right")):
        sk = C.feat("trough", "socket_" + n)
        tx, ty = Fr.w(sk)
        top = Fr.w((sk[0], sk[1], sk[2] + 25.0))
        body += C.arrow(top[0], top[1], tx, ty, w=0.7, hs=2.2, colour=C.CORAL)
        arrows.append({"target": "trough.socket_" + n, "tip_gap_mm": tipgap(Fr, (tx, ty), sk)})
    body += label(SW / 2, 13.0, "scale to you", halo=True, weight=600)
    save("step-2.svg", SW, SH, body, "Step 2: the trough in the washing-up bowl, the two uprights held just above the sockets at its back corners, scales "
         "facing the front; an arrow points down into each socket.", page=7, kind="build", step="2",
         parts_in_state=["trough", "upright"], parts_drawn=["trough", "upright"], new_parts=[{"id": "upright", "qty": 2}],
         arrows=arrows, shows_answer=False, hides="no strip, no water")


_PB = {}


def bar_flat_frame(box, view=(62, -20)):
    if view not in _PB:
        _PB[view] = C.Proj([C.Item("bar", dz=-I["Z_BAR_BOT"])], view)
    P = _PB[view]
    return C.Frame(P, C.auto_region(P, pad=0.03), box)


def step3():
    Fr = bar_flat_frame((1.0, 12.0, SW - 2.0, 20.0))
    bar = Fr.draw(lw=0.3)
    body = bar
    pts = []
    for i in range(5):
        p = C.feat("top_bar", f"place_number_{i + 1}")
        x, y = Fr.w((p[0], p[1], p[2] - I["Z_BAR_BOT"]))
        pts.append((x, y))
        body += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.7" fill="none" stroke="{C.CORAL}" stroke-width="0.4"/>'
        body += C.text(x - 0.6, y - 3.2, str(i + 1), size=LAB, weight=800)
    body += label(1.0, 5.0, "numbers up", anchor="start", halo=False)
    zx, zy, zr, k = SW - 13.5, SH - 13.0, 11.6, 4.2
    x, y = pts[4]
    nz = C.feat("top_bar", "place_number_5")
    wx, wy = Fr.P.p((nz[0] + 2.2, nz[1], nz[2] - I["Z_BAR_BOT"]))
    h = zr / (k * Fr.s)
    zin = C.Frame(Fr.P, (wx - h, wy - h, wx + h, wy + h), (zx - zr, zy - zr, 2 * zr, 2 * zr)).draw(lw=0.4)
    body += C.zoom(zx, zy, zr, zin, src=(x, y + 1.7), uid="z3")
    body += label(2.0, SH - 4.0, "table", anchor="start", halo=False, weight=600, colour=C.MIST)
    save("step-3.svg", SW, SH, body, "Step 3: the top bar lying flat on the table, seen from above: the numbers 1, 2, 3, 4 and 5 cut in its top face "
         "are ringed and written beside it; a zoom circle shows the cut 5 and the slot beside it. The trough and uprights stand as in step 2 (not shown).",
         page=7, kind="build", step="3", parts_in_state=["trough", "upright", "top_bar"], parts_drawn=["top_bar"],
         omitted_named_in_caption=["trough", "upright"], new_parts=[{"id": "top_bar", "qty": 1}],
         arrows=[{"target": f"top_bar.place_number_{i + 1}", "tip_gap_mm": 0.0} for i in range(5)], shows_answer=False, hides="the trough and uprights stand as in step 2 (not drawn)")


def step4():
    """the bottom 42 mm of the strip, 1.15 x real size, bottom end at the left; the ruler's 0 is exactly at the strip's end"""
    k, x0, y0, w = 1.15, 5.0, 12.0, 20 * 1.15 * 0.75
    L = 42 * k
    body = (f'<path d="M{x0 + L:.2f},{y0:.2f} L{x0:.2f},{y0:.2f} L{x0:.2f},{y0 + w:.2f} L{x0 + L:.2f},{y0 + w:.2f} l1.2,-4.3 l-2.4,-4.3 l2.4,-4.3 Z" '
            f'fill="#ffffff" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round"/>')
    yr = y0 + w
    body += f'<rect x="{x0:.2f}" y="{yr:.2f}" width="{L:.2f}" height="8.6" fill="#f7efd2" stroke="{C.INK}" stroke-width="0.35"/>'
    for mm in range(0, 43):
        xx = x0 + mm * k
        if 0 < mm < 42:
            body += poly([(xx, yr), (xx, yr + (3.2 if mm % 10 == 0 else (2.5 if mm % 5 == 0 else 1.6)))], C.INK, 0.22)
    for cm in range(0, 5):
        body += C.text(x0 + cm * 10 * k + (1.2 if cm == 0 else (-1.2 if cm == 4 else 0)), yr + 7.4, str(cm), size=LAB, weight=700)
    xs = x0 + 15 * k
    body += poly([(xs, y0 + 0.4), (xs, yr - 0.2)], "#555b62", 0.6)
    body += pencil(xs + 1.9, y0 + 5.0, 0.95, ang=-38)
    body += label(x0, 5.0, "bottom end", anchor="start", halo=False, weight=600)
    body += C.arrow(x0 + 4.0, 6.4, x0 + 0.5, y0 - 0.2, w=0.45, hs=1.4)
    yb = yr + 12.0
    body += (f'<path d="M{x0:.2f},{yb - 1.6:.2f} v3.2 M{xs:.2f},{yb - 1.6:.2f} v3.2 M{x0:.2f},{yb:.2f} H{xs:.2f}" stroke="{C.CORAL}" stroke-width="0.6"/>')
    body += label((x0 + xs) / 2, yb + 6.0, "15 mm", halo=False)
    body += label(xs + 4.0, yb + 1.4, "start line", anchor="start", halo=False)
    body += C.arrow(xs + 3.4, yb - 0.4, xs + 0.3, yr + 3.6, w=0.45, hs=1.3)
    save("step-4.svg", SW, SH, body, "Step 4: the bottom end of a paper strip, enlarged, with a ruler along it, its 0 exactly at the bottom end, centimetres "
         "numbered 0 to 4 and a line for each millimetre; a pencil draws the start line across the strip at 1.5 cm: 15 mm. Trough, uprights and top bar not shown.",
         page=7, kind="try", step="4", parts_in_state=["trough", "upright", "top_bar"],
         parts_drawn=[], omitted_named_in_caption=["trough", "upright", "top_bar"], new_parts=[], arrows=[], shows_answer=False, hides="a plain paper strip; the printed parts wait (not drawn)")


def scale_zoom(box, z0, z1, side="left"):
    """the upright's front face from scale z0 to z1 (mm above the start line), straight on"""
    P = _scale_proj()
    xc = -I["UP_XC"] if side == "left" else I["UP_XC"]
    zz = I["Z_START"]
    reg = (P.p((xc - 9, 0, zz + z0))[0], P.p((xc, 0, zz + z0))[1], P.p((xc + 9, 0, zz))[0], P.p((xc, 0, zz + z1))[1])
    Fr = C.Frame(P, reg, box)
    return Fr


_PS = {}


def _scale_proj():
    if "s" not in _PS:
        _PS["s"] = C.Proj([C.Item("upright_l")], (0.0001, 0))
    return _PS["s"]


def step5():
    Fr = scale_zoom((14.0, 1.0, 26.0, SH - 2.0), -3.0, 22.0)
    body = f'<clipPath id="c5"><rect x="12" y="0.5" width="30" height="{SH - 1:.2f}"/></clipPath><g clip-path="url(#c5)">{Fr.draw(lw=0.3)}</g>'
    xc = -I["UP_XC"]
    zz = I["Z_START"]
    a, b = Fr.w((xc + 7.0, 0, zz + 4.0)), Fr.w((xc + 7.0, 0, zz + 5.0))
    body += C.arrow(a[0] + 6.0, a[1] + 5.0, a[0] + 1.0, a[1] + 0.2, w=0.45, hs=1.4) + C.arrow(b[0] + 6.0, b[1] - 4.0, b[0] + 1.0, b[1] - 0.2, w=0.45, hs=1.4)
    body += label(a[0] + 6.5, (a[1] + b[1]) / 2 + 1.4, "1 mm", anchor="start", halo=False)
    body += label(2.0, 6.0, "scale", anchor="start", halo=False, weight=600)
    save("step-5.svg", SW, SH, body, "Step 5: close up on an upright's scale, from 0 to 20: two arrows point at two neighbouring small "
         "lines, 1 mm apart. Trough and top bar not shown.", page=7, kind="try", step="5", parts_in_state=["trough", "upright", "top_bar"], parts_drawn=["upright"],
         omitted_named_in_caption=["trough", "top_bar"], new_parts=[], arrows=[{"target": "upright.scale_0_left", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="close-up: the rest of the frame is not drawn")


def step6():
    Fr = scale_zoom((4.0, 1.0, 26.0, SH - 2.0), -12.0, 16.0)
    body = f'<clipPath id="c6"><rect x="2" y="0.5" width="30" height="{SH - 1:.2f}"/></clipPath><g clip-path="url(#c6)">{Fr.draw(lw=0.3)}</g>'
    xc = -I["UP_XC"]
    z0 = Fr.w((xc, 0, I["Z_START"]))
    # a strip seen straight on, beside the upright: its start line level with the 0
    sx = 38.0
    s = Fr.s
    top = 1.0
    bot = z0[1] + 15 * s
    body += f'<rect x="{sx:.2f}" y="{top:.2f}" width="{20 * s * 0.6:.2f}" height="{bot - top:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
    body += poly([(sx + 0.5, z0[1]), (sx + 20 * s * 0.6 - 0.5, z0[1])], "#555b62", 0.45)
    body += poly([(z0[0] + 4.0, z0[1]), (sx - 0.5, z0[1])], C.CORAL, 0.5, dash="1.2 0.8")
    body += label(sx + 6.0, bot + 4.6, "start line", anchor="middle", halo=False, weight=600)
    body += f'<circle cx="{z0[0]:.2f}" cy="{z0[1]:.2f}" r="3.2" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    save("step-6.svg", SW, SH, body, "Step 6: close up on the bottom of an upright's scale with the 0 marked; a dashed line runs level "
         "from the 0 to the pencil start line of a strip drawn beside it. Trough and top bar not shown.", page=7, kind="try", step="6",
         parts_in_state=["trough", "upright", "top_bar"], parts_drawn=["upright"], omitted_named_in_caption=["trough", "top_bar"], new_parts=[],
         arrows=[{"target": "upright.scale_0_left", "tip_gap_mm": 0.0}], shows_answer=False, hides="the strip is plain white")


# ================================================================ page 8: Try it 1, steps 7-14 (42 x 46 mm)
BW, BH = 42.0, 46.0


def step7():
    body = strip2d(10.0, 2.0, 9.0, 28.0, dot="end", start=True)
    body += pen(15.2, 29.9, ang=30, s=0.95, tape="A")
    body += C.arrow(5.5, BH - 9.5, 11.6, 31.2, w=0.45, hs=1.4)
    body += label(1.0, BH - 5.4, "bottom end", anchor="start", halo=False, weight=600)
    save("step-7.svg", BW, BH, body, "Step 7: a strip with its start line; pen A puts a dot on the very bottom end of the strip, below "
         "the start line.", page=8, kind="try", step="7", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         shows_answer=False, hides="the dot is plain grey")


_PC = {}


def clip_frame(box, places=(3,), view=VIEW, extra=()):
    key = (tuple(places), view)
    if key not in _PC:
        _PC[key] = C.Proj(C.frame_items(trough=False, uprights=False, bar=False, clips=places), view)
    P = _PC[key]
    x0, y0, x1, y1 = C.auto_region(P, pad=0.0)
    for xyz in extra:
        px, py = P.p(xyz)
        x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
    return C.Frame(P, (x0 - 1, y0 - 1, x1 + 1, y1 + 1), box)


def step8():
    jaws = C.feat("clip", "jaws")
    Fr = clip_frame((1.0, 1.0, BW - 2.0, BH - 2.0), (3,), extra=[(jaws[0], jaws[1], jaws[2] - 22.0)])
    body = strip3d(Fr, 3, dz=-4.0, dot=True, under=True, hidden=False)
    body += Fr.draw(lw=0.3)
    tx, ty = Fr.w(jaws)
    body += C.arrow(tx + 10.0, ty + 14.0, tx + 10.0, ty + 5.0, w=0.55, hs=1.6)
    body += label(tx + 11.0, ty + 2.0, "stop", anchor="start", halo=False, weight=600) if False else ""
    body += label(2.0, BH - 2.0, "jaws", anchor="start", halo=False, weight=600)
    body += C.arrow(9.0, BH - 5.4, tx - 1.6, ty + 0.4, w=0.45, hs=1.4)
    save("step-8.svg", BW, BH, body, "Step 8: a clip held upright, jaws down; the strip's top end goes up into the jaws, an arrow up: "
         "push it in up to the stop.", page=8, kind="try", step="8", parts_in_state=["strip_clip"], parts_drawn=["strip_clip"],
         new_parts=[{"id": "strip_clip", "qty": 1}], arrows=[{"target": "strip_clip.jaws", "tip_gap_mm": tipgap(Fr, (tx - 1.6, ty + 0.4), jaws)}],
         shows_answer=False, hides="the dot at the end is plain grey")


def bar_hand(names_clips, box, raise_clips=(), strips=(), notch_zoom=False):
    """the top bar held in the hand (uprights and trough not drawn), clips at their places"""
    only = ["bar"] + ["clip:%d" % p for p in names_clips]
    Fr = fr(box, only, extra=[(I["PLACES"][0], 0, I["Z_BAR_TOP"] - 118.0)] if strips else [])
    return Fr


def clip_profile(cx, cy, scale, gap):
    """the CAD clip and top bar seen from the side that carries the cut arrow; the child's side is left; the bar `gap` mm behind
    the end of the notch nearer the jaws; (cx, cy) = the clip's middle"""
    if "prof" not in _PC:
        _PC["prof"] = C.Proj([C.Item("clip", colour=C.COLOUR["clip"]), C.Item("bar")], (0.0001, 90))
    P = _PC["prof"]
    n = C.feat("clip", "notch_normal")
    j = C.feat("clip", "jaws")
    px, py = P.p((0, I["BAR_YC"], j[2] + I["HANDLE_TOP"] / 2))
    Fr = C.Frame(P, (px - 10, py - 10, px + 10, py + 10), (cx - 10 * scale, cy - 10 * scale, 20 * scale, 20 * scale))
    dx = Fr.w((0, I["BAR_YC"] + gap, n[2]))[0] - Fr.w((0, I["BAR_YC"], n[2]))[0]
    o = f'<g transform="translate({dx:.2f},0)">{Fr.draw(lw=0.35, only=["bar"])}</g>' + Fr.draw(lw=0.35, only=["clip"])
    return Fr, o, dx


def step9():
    P = proj()
    pl = C.feat("top_bar", "place_1")
    cx, cy = P.p(pl)
    Fr = C.Frame(P, (cx - 20, cy - 24, cx + 46, cy + 13), (0.5, 0.0, BW - 1.0, 21.0))
    body = draw(Fr, ["bar"])
    body += strip3d(Fr, 1, dot=False, start=False, hidden=False)
    body += draw(Fr, ["bar", "clip:1"])
    hx, hy = Fr.w((I["PLACES"][0] + 36, I["BAR_YC"], I["Z_BAR_TOP"]))
    body += C.hand(hx, hy + 1.0, s=0.7, ang=0)
    body = f'<clipPath id="c9"><rect x="0" y="0" width="{BW}" height="18.6"/></clipPath><g clip-path="url(#c9)">{body}</g>'
    body += label(BW - 1.0, 17.0, "place 1", anchor="end", halo=True, weight=600)
    # the side view, large: which notch
    y0, h = 19.4, BH - 19.8
    F2, inner, dx = clip_profile(19.0, y0 + h / 2, 0.74, 13.5)
    nz, lo = C.feat("clip", "notch_normal"), C.feat("clip", "notch_lower_arrow")
    f = F2.w((0, I["CLIP_Y0"], nz[2]))
    body += (f'<rect x="0.5" y="{y0:.2f}" width="{BW - 1:.2f}" height="{h:.2f}" rx="2.5" fill="#ffffff" stroke="{C.INK}" stroke-width="0.55"/>' + inner)
    body += C.arrow(2.2, f[1], f[0] - 0.4, f[1], w=0.9, hs=2.6, colour=C.CORAL)
    nb = F2.w((0, I["BAR_YC"] + 8.5, nz[2]))
    up = F2.w((0, I["BAR_YC"] + 8.5, lo[2]))
    body += tick(BW - 4.6, nb[1] + 0.2, 3.6) + cross(nb[0] + 5.0, up[1], 2.8)
    save("step-9.svg", BW, BH, body, "Step 9: the top bar held in a hand, off the frame; the clip, with its strip, on place 1. Below, the clip "
         "large, from the side: an arrow pushes it from its front towards the bar. The notch nearer the jaws, level with the bar, has a tick; the "
         "notch with the small cut arrow beside it has a cross.", page=8, kind="try",
         step="9", parts_in_state=["top_bar", "strip_clip"], parts_drawn=["top_bar", "strip_clip"], omitted_named_in_caption=[], new_parts=[],
         arrows=[{"target": "strip_clip.notch_normal", "tip_gap_mm": 0.4}, {"target": "strip_clip.notch_lower_arrow", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="the dot is below the crop")


def side_arrow(Fr, side, z, L, up=False):
    """an arrow beside the frame, outside the bar's end: the bar goes down onto (or up off) the uprights; returns the end"""
    x, y = Fr.w((side * (I["TR_L"] / 2 + 4), I["BAR_YC"], z))
    x = min(max(x + side * 1.6, 1.4), Fr.ox + Fr.s * (Fr.P.p((I["TR_L"] / 2, 0, 0))[0] - Fr.x0) + 6)
    y = max(y, L / 2 + 0.9)
    return (x, y, C.arrow(x, y + L / 2, x, y - L / 2, w=0.6, hs=1.8) if up else C.arrow(x, y - L / 2, x, y + L / 2, w=0.6, hs=1.8))


def frame_fig(box, bar_dz=None, clips=(), strips=(), water_on=True, extra_body="", under=False, cloud=False, letters=None, notes=(),
              crop=None, hold=False, marks=False):
    """the whole frame in the bowl (trough + uprights); bar_dz None = no bar, else the bar (with its clips and strips) shifted"""
    only = ["trough", "upright_l", "upright_r"]
    Fr = fr(box, only + ["bar"], extra=[(x, 0, I["Z_BAR_TOP"] + (bar_dz or 0) + (9 if bar_dz is not None else 0)) for x in (-70, 70)]
            + ([(-94, 16, 60), (94, 16, 60)] if hold else []), region=crop)
    o = bowl_back(Fr) + draw(Fr, ["trough", "upright_l", "upright_r"])
    if water_on:
        o += water(Fr, "back")
    for p in strips:
        o += strip3d(Fr, p, dz=bar_dz or 0.0, under=under, cloud=cloud, letter=(letters or {}).get(p), note=(p in notes),
                     hidden=(not bar_dz) or bar_dz < 2)
    if water_on:
        o += water(Fr, "front")
    if bar_dz is not None:
        o += draw(Fr, ["bar"] + ["clip:%d" % p for p in clips], dz=bar_dz)
    if marks:
        o += strip_marks(Fr, strips, dz=bar_dz or 0.0)
    if hold:
        o += holders(Fr)
    return Fr, o


def step10():
    Fr, body = frame_fig((1.0, 0.5, BW - 2.0, BH - 1.0), bar_dz=None, water_on=True)
    a = Fr.w((-25, 0, I["Z_FILL"]))
    body += pot(a[0] - 1.0, a[1] - 12.0, w=7.6, h=7.6)
    body += poly([(a[0] + 1.6, a[1] - 13.4), (a[0] + 2.2, a[1] - 0.4)], "#6f9cc4", 1.1)
    rb = C.feat("trough", "fill_line_rib")
    q = (34.0, rb[1], rb[2])
    f = Fr.w(q)
    body += C.arrow(f[0] - 1.0, f[1] - 9.4, f[0], f[1] - 0.1, w=0.5, hs=1.5)
    body += label(f[0] - 1.0, f[1] - 10.4, "fill line", halo=False, weight=600)
    save("step-10.svg", BW, BH, body, "Step 10: the trough with its two uprights; water is poured from a yoghurt pot into the trough, up "
         "to the fill line: an arrow points at the water's edge on the ridge inside the back wall. The top bar is not on yet.", page=8, kind="try", step="10",
         parts_in_state=["trough", "upright"], parts_drawn=["trough", "upright"], new_parts=[],
         arrows=[{"target": "trough.fill_line_rib", "tip_gap_mm": tipgap(Fr, (f[0], f[1] - 0.1), q)}],
         shows_answer=False, hides="the top bar with the strip waits in the hand (not drawn)")


def step11():
    Fr, body = frame_fig((1.0, 1.0, BW - 2.0, BH - 2.0), bar_dz=14.0, clips=(1,), strips=(1,), under=True, hold=True)
    for s in (-1, 1):
        body += side_arrow(Fr, s, I["Z_BAR_TOP"] + 4.0, 8.0)[2]
    save("step-11.svg", BW, BH, body, "Step 11: the top bar, with the clip and strip at place 1, is lowered onto the uprights: arrows "
         "down onto their tips. A grown-up's two hands hold the uprights. The water is at the fill line.", page=8, kind="try", step="11",
         parts_in_state=["trough", "upright", "top_bar", "strip_clip"], parts_drawn=["trough", "upright", "top_bar", "strip_clip"], new_parts=[],
         arrows=[{"target": "top_bar.place_1", "tip_gap_mm": 0.0}], shows_answer=False, hides="the end dot is plain grey")


def step12():
    P = proj()
    a = P.p((I["PLACES"][0], 0, I["Z_STRIP_END"]))
    crop = (a[0] - 22, a[1] - 12, a[0] + 30, a[1] + 26)
    Fr, body = frame_fig((1.0, 1.0, BW - 2.0, BH - 2.0), bar_dz=0.0, clips=(1,), strips=(1,), under=True, crop=crop)
    body = f'<clipPath id="c12"><rect x="1" y="1" width="{BW - 2}" height="{BH - 2}"/></clipPath><g clip-path="url(#c12)">{body}</g>'
    d = Fr.w((I["PLACES"][0], I["CLIP_Y0"] + I["LEG_T"], I["Z_STRIP_END"] + 1.6))
    body += C.text(d[0] + 6.0, d[1] + 2.0, "?", size=LAB * 1.3, weight=800, colour=C.PLUM)
    body += eye(BW - 7.0, 5.0) + C.arrow(BW - 9.5, 7.0, d[0] + 2.0, d[1] - 1.4, w=0.45, hs=1.3)
    body += clock(7.0, 7.0, 4.4, "1 min") if False else ""
    body += label(2.0, 5.0, "1 min", anchor="start", halo=True)
    save("step-12.svg", BW, BH, body, "Step 12: close up on the bottom of the practice strip in the trough: its dot at the very end is "
         "under the water, with a question mark; an eye watches it for 1 minute. Uprights, top bar and clip not shown (close-up).", page=8, kind="try", step="12",
         parts_in_state=["trough", "upright", "top_bar", "strip_clip"], parts_drawn=["trough"], omitted_named_in_caption=["upright", "top_bar", "strip_clip"], new_parts=[],
         arrows=[{"target": "strip.strip_1_end", "tip_gap_mm": 1.6}], shows_answer=False,
         hides="what the dot does is not drawn: a plain dot and a question mark")


def lift_off(name, step, places, page, alt, box, notes=(), letters=None, under=False, marks=False):
    Fr, body = frame_fig(box, bar_dz=18.0, under=under, clips=sorted({1, *places}), strips=places, water_on=True, notes=notes, letters=letters,
                         hold=True, marks=marks)
    body += side_arrow(Fr, -1, I["Z_BAR_TOP"] + 6.0, 7.0, up=True)[2]
    x, y, a = side_arrow(Fr, 1, I["Z_BAR_TOP"] + 6.0, 7.0, up=True)
    rx, ry = box[0] + box[2] - 10.5, box[1] + box[3] - 5.6
    body += a + roll_sheet(rx, ry, 10.5, 5.6)
    body += C.arrow(rx + 8.4, ry - 5.0, rx + 8.4, ry + 2.0, w=0.6, hs=1.8)
    save(name, box[2] + 2, box[3] + 2, body, alt, page=page, kind="try", step=str(step),
         parts_in_state=["trough", "upright", "top_bar", "strip_clip"], parts_drawn=["trough", "upright", "top_bar", "strip_clip"], new_parts=[],
         arrows=[{"target": "top_bar.place_3", "tip_gap_mm": 0.0}], shows_answer=False, hides="the strips are plain white with grey dots")


def step13():
    lift_off("step-13.svg", 13, (1,), 8, "Step 13: the top bar lifted up off the uprights, the strip hanging from its clip; a grown-up's two hands "
             "hold the uprights; an arrow up and an arrow to a sheet of kitchen roll beside the trough.", (1.0, 1.0, BW - 2.0, BH - 2.0), under=True)


def step14():
    P = proj()
    cx, cy = P.p(C.feat("top_bar", "place_1"))
    Fr = C.Frame(P, (cx - 17, cy - 52, cx + 41, cy + 13), (0.5, 0.5, BW - 1.0, BH - 1.0))
    body = strip3d(Fr, 1, dz=-13.0, dot=False, start=False, hidden=False)
    body += draw(Fr, ["bar", "clip:1"])
    hx, hy = Fr.w((I["PLACES"][0] + 34, I["BAR_YC"], I["Z_BAR_TOP"]))
    body += C.hand(hx, hy + 1.0, s=0.75, ang=0)
    x, y = Fr.w((I["PLACES"][0] + 17, 0, I["Z_BAR_TOP"] - 32))
    body += C.arrow(x, y, x, y + 11.0, w=0.7, hs=2.2)
    body = f'<clipPath id="c14"><rect x="0" y="0" width="{BW}" height="{BH}"/></clipPath><g clip-path="url(#c14)">{body}</g>'
    save("step-14.svg", BW, BH, body, "Step 14: the top bar held in a hand, off the frame; the practice strip is pulled down out of the "
         "clip's jaws, an arrow down. The clip stays on place 1.", page=8, kind="try", step="14", parts_in_state=["top_bar", "strip_clip"],
         parts_drawn=["top_bar", "strip_clip"], new_parts=[], arrows=[], shows_answer=False, hides="only the top of the practice strip is drawn")


# ================================================================ page 9: Try it 2, steps 15-22 (42 x 30 mm)
TW, TH = 42.0, 30.0


def step15():
    body = ""
    for i, t in enumerate(("A", "B", "brown", "*")):
        x = 1.5 + i * 9.4
        body += strip2d(x, 1.5, 7.0, 22.0, dot="start")
        if t == "*":
            body += star(x + 3.5, TH - 2.8)
        else:
            body += label(x + 3.5, TH - 1.4, t, anchor="middle", halo=False, weight=700)
    body += pen(24.0, 20.4, ang=-52, s=0.62, body=BROWN)
    save("step-15.svg", TW, TH, body, "Step 15: four strips, each with one small grey dot on its start line: for pen A, pen B, the "
         "brown pen (a brown pen on its dot) and, marked with a star, the pen the child chose.", page=9, kind="try", step="15", parts_in_state=[], parts_drawn=[], new_parts=[],
         arrows=[], shows_answer=False, hides="dots plain grey")


def step16():
    body = ""
    for i, t in enumerate(("A", "B", "Br", "*", "?")):
        x = 0.4 + i * 6.7
        body += strip2d(x, 1.0, 5.9, 27.4, dot="start", letter=t, note=(t == "?"), start=(t != "?"))
    yt = 1.0 + 20 * 27.4 / 120
    body += f'<path d="M34.2,1 h1.6 M34.2,{yt:.2f} h1.6 M35,1 V{yt:.2f}" stroke="{C.CORAL}" stroke-width="0.5"/>'
    body += label(TW - 0.3, 4.6, "2 cm", anchor="end", halo=False, weight=600) if False else label(36.0, 10.0, "2", anchor="start", halo=False, weight=600) if False else ""
    body += label(TW - 0.2, 10.4, "2 cm", anchor="end", halo=True, weight=600)
    body += pencil(35.0, 15.6, 0.45, ang=52)
    save("step-16.svg", TW, TH, body, "Step 16: five strips marked in pencil 2 cm below their top ends: A, B, Br, a star for the child's own pen, and a "
         "question mark on the mystery note, which has a short thick line and no start line.", page=9, kind="try", step="16", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="dots plain grey")


def step17():
    jaws = C.feat("clip", "jaws")
    dz = -16.0
    Fr = clip_frame((0.5, 0.5, TW - 1.0, TH - 1.0), (1, 2, 3, 4, 5), extra=[(I["PLACES"][0], jaws[1], jaws[2] - 112.0 + dz + 2)])
    body = ""
    for p in (1, 2, 3, 4, 5):
        body += strip3d(Fr, p, dz=dz, start=(p != 5), note=(p == 5), hidden=False)
    body += Fr.draw(lw=0.25)
    body += strip_marks(Fr, (1, 2, 3, 4, 5), dz=dz, frac=0.74)
    for p in (1, 2, 3, 4, 5):
        x, y = Fr.w((I["PLACES"][p - 1], jaws[1], jaws[2]))
        x2, y2 = Fr.w((I["PLACES"][p - 1], jaws[1], jaws[2] - 22.0))
        body += C.arrow(x2, y2, x, y - 0.2, w=0.5, hs=1.5, colour=C.CORAL)
    save("step-17.svg", TW, TH, body, "Step 17: five clips in a row and a strip pushed up into each one's jaws: the star, A, B and Br strips, each with a dot on "
         "its start line, and the mystery note, marked ?, with its short thick line.", page=9, kind="try", step="17", parts_in_state=["strip_clip"], parts_drawn=["strip_clip"],
         new_parts=[], arrows=[{"target": "strip_clip.jaws", "tip_gap_mm": 0.2}], shows_answer=False, hides="dots plain grey")


def step18():
    only = ["bar", "clip:1", "clip:2", "clip:3", "clip:4", "clip:5"]
    Fr = fr((0.5, 0.5, TW - 1.0, TH - 1.0), only, extra=[(I["PLACES"][0], 0, I["Z_BAR_TOP"] - 66), (I["PLACES"][4], 0, I["Z_BAR_TOP"] + 32), (100, 0, I["Z_BAR_TOP"])])
    body = ""
    for p in (1, 2, 3, 4, 5):
        body += strip3d(Fr, p, note=(p == 5), start=(p != 5), hidden=False)
    body += draw(Fr, only)
    for p in (1, 2, 3, 4, 5):
        x, y = Fr.w((I["PLACES"][p - 1], I["CLIP_Y0"], I["Z_BAR_TOP"] - 40))
        body += smark(x, y, STRIP_MARK[p], halo=True)
        x, y = Fr.w((I["PLACES"][p - 1], I["CLIP_Y0"], I["Z_BAR_TOP"] + 15))
        body += label(x, y - 1.0, str(p), halo=False, weight=700)
    hx, hy = Fr.w((84, I["BAR_YC"], I["Z_BAR_TOP"]))
    body += C.hand(hx, hy + 0.5, s=0.5, ang=0)
    body = f'<clipPath id="c18"><rect x="0" y="0" width="{TW}" height="{TH}"/></clipPath><g clip-path="url(#c18)">{body}</g>'
    save("step-18.svg", TW, TH, body, "Step 18: the top bar held in a hand by its end, off the frame; clips with strips on places 1 (star), 2 (A), "
         "3 (B), 4 (Br) and 5 (the mystery note, marked ?).", page=9, kind="try", step="18", parts_in_state=["top_bar", "strip_clip"],
         parts_drawn=["top_bar", "strip_clip"], new_parts=[], arrows=[], shows_answer=False, hides="dots plain grey")


def step19():
    Fr, body = frame_fig((1.0, 1.0, TW - 2.0, TH - 2.0), bar_dz=14.0, clips=(1, 2, 3, 4, 5), strips=(1, 2, 3, 4, 5), notes=(5,), hold=True, marks=True)
    for s in (-1, 1):
        body += side_arrow(Fr, s, I["Z_BAR_TOP"] + 4.0, 6.0)[2]
    save("step-19.svg", TW, TH, body, "Step 19: the top bar with the five marked strips is lowered onto the uprights: arrows down onto their "
         "tips; a grown-up's two hands hold the uprights; the water is at the fill line.", page=9, kind="try", step="19", parts_in_state=["trough", "upright", "top_bar", "strip_clip"],
         parts_drawn=["trough", "upright", "top_bar", "strip_clip"], new_parts=[], arrows=[{"target": "top_bar.place_1", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="dots plain grey")


def step20():
    Fr, body = frame_fig((14.0, 1.0, TW - 15.0, TH - 2.0), bar_dz=0.0, clips=(1, 2, 3, 4, 5), strips=(1, 2, 3, 4, 5), notes=(5,), marks=True)
    body += clock(7.0, 7.0, 4.6, "15 min")
    body += eye(7.0, 22.0)
    save("step-20.svg", TW, TH, body, "Step 20: the frame with the five marked strips hanging in the water; a timer at 15 minutes and a "
         "watching eye: hands off, just watch.", page=9, kind="try", step="20", parts_in_state=["trough", "upright", "top_bar", "strip_clip"],
         parts_drawn=["trough", "upright", "top_bar", "strip_clip"], new_parts=[], arrows=[], shows_answer=False,
         hides="no wet part and no colour drawn: what the water does is the child's own look")


def step21():
    lift_off("step-21.svg", 21, (1, 2, 3, 4, 5), 9, "Step 21: at 15 minutes the top bar is lifted up off the uprights with the five marked strips; "
             "a grown-up's two hands hold the uprights; an arrow to a sheet of kitchen roll.", (1.0, 1.0, TW - 2.0, TH - 2.0), notes=(5,), marks=True)


def step22():
    P = proj()
    y, zw = I["CLIP_Y0"] + I["LEG_T"], I["Z_START"] + 66.0
    cx, cy = P.p((I["PLACES"][3], y, zw + 14))
    Fr = C.Frame(P, (cx - 46, cy - 35, cx + 52, cy + 35), (0.8, 0.8, TW - 1.6, TH - 1.6))
    body = roll_sheet(0.8, 0.8, TW - 1.6, TH - 1.6)
    hw = I["STRIP_W"] / 2
    for p in (3, 4, 5):
        x = I["PLACES"][p - 1]
        body += strip3d(Fr, p, dot=False, hidden=False)
        q = [Fr.w((x + a, y, z)) for a, z in ((-hw + 0.6, zw - 70), (hw - 0.6, zw - 70), (hw - 0.6, zw), (-hw + 0.6, zw))]
        body += poly(q, WETC, 0.1, fill=WETC, close=True)
        if p < 5:
            body += poly([Fr.w((x - 7, y, zw)), Fr.w((x + (7 if p == 3 else 0), y, zw))], "#3b4046", 0.7)
    body += draw(Fr, ["bar", "clip:3", "clip:4", "clip:5"])
    for p in (3, 4, 5):
        cx, cy = Fr.w((I["PLACES"][p - 1], y, zw + 13))
        body += smark(cx, cy, STRIP_MARK[p])
    tx, ty = Fr.w((I["PLACES"][3], y, zw))
    body += pencil(tx + 2.2, ty + 1.6, 0.7, ang=38)
    body = f'<clipPath id="c22"><rect x="0.8" y="0.8" width="{TW - 1.6}" height="{TH - 1.6}" rx="0.6"/></clipPath><g clip-path="url(#c22)">{body}</g>'
    save("step-22.svg", TW, TH, body, "Step 22: close up on three strips, B, Br and ?, still in their clips on the top bar, lying on kitchen roll, the wet part light grey; a "
         "pencil draws a mark at the top of each wet edge.", page=9, kind="try", step="22", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         shows_answer=False, hides="the wet part is light grey; no colours drawn before page 11")


# ================================================================ page 11: the science contrast (after the reveal)
def contrast():
    W, H = 172.0, 36.0
    sh = 30.0
    body = strip2d(4.0, 1.0, 9.0, sh, dot="start")
    body += C.text(8.5, H - 0.6, tr("before"), size=LAB, weight=700)
    body += C.arrow(16.0, 16.0, 25.0, 16.0, w=0.6, hs=1.8)
    bands = [(0.70, "yellow"), (0.55, "pink"), (0.40, "blue")]
    body += strip2d(28.0, 1.0, 9.0, sh, dot=None, wet=0.93, bands=bands, dashed_edge=0.93)
    body += C.arrow(41.0, 26.0, 41.0, 10.0, w=0.6, hs=1.8, colour="#2f6fb0")
    body += C.text(32.5, H - 0.6, tr("after"), size=LAB, weight=700)
    for frac, col in bands:
        y = 1.0 + sh - frac * sh
        body += label(44.0, y + 1.4, col, anchor="start", halo=False, weight=600)
    x0 = 70.0
    body += f'<rect x="{x0:.2f}" y="22.0" width="26" height="12" rx="1.5" fill="{WATERC}" stroke="#6f9cc4" stroke-width="0.4"/>'
    body += strip2d(x0 + 8.5, 1.0, 9.0, 30.0, dot="end", start=True)
    body += f'<ellipse cx="{x0 + 13:.2f}" cy="31.0" rx="8" ry="2.2" fill="#8f969e" fill-opacity="0.5"/>'
    for k, t in enumerate(("If the dot starts under the water,", "the ink spreads out.", "Most of it goes into the water,", "not up the strip.")):
        body += label(x0 + 29.0, 8.0 + 5.6 * k, t, anchor="start", halo=False, weight=600)
    save("contrast-strip.svg", W, H, body, "Why it works: left, a strip with one dark dot on the start line; then the same strip later: the "
         "wet part reaches a dashed wet edge, and above the start line there are bands, labelled yellow, pink and blue, each with its "
         "own pattern; an arrow up for the climbing water. Right, a practice strip with its dot at the very end, under the water, and "
         "a grey cloud in the water: if the dot starts under the water, the ink spreads out. Most of it goes into the water, not up the strip.",
         page=11, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True, hides="after the reveal page")


ALL = ["bom", "guess_cards", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9", "step10",
       "step11", "step12", "step13", "step14", "step15", "step16", "step17", "step18", "step19", "step20", "step21", "step22", "step22", "tick_row",
       "contrast"]


def main():
    only = sys.argv[1:]
    for n in ALL:
        if not only or n in only:
            globals()[n]()
    if only and os.path.exists(F("figures.json")):
        old = [e for e in json.load(open(F("figures.json"))) if e["file"] not in {m["file"] for m in MAN}]
        man = sorted(old + MAN, key=lambda e: e.get("page") or 0)
    else:
        man = MAN
    json.dump(man, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
