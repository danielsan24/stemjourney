#!/usr/bin/env python3
"""BI-2 comic script (14-page booklet: tools/booklet_format.py BI-2; guide design/COMIC_HOWTO.md; bubble helpers from
content/BI-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 spot-the-differences
picture. Characters are <use>s of design/style/assets.svg (facing variants, never mirrored). The window frame in the
stand is a CAD render (make_comic_figs.py). No English words are drawn in the art: every word is in a bubble, caption
or fx (L10N); guess cards carry arrows only (their shapes differ), clips carry digits.

Held on every panel (script.md): the children never hold a loose bean; only Signora Ines or Signora Rosa handles beans
and soil; nobody eats a bean; a sealed pouch is never opened; water only in a small cup or at the sink, with Signora
Ines within reach; everyone washes hands after beans, pouch or soil. Before page 11 no picture shows a root: every pouch
is drawn before any root, seen from the back, or covered.

Run: .venv/bin/python content/BI-2/illustrations/make_comic.py
"""
import math
import os
import sys


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WALL, TILE = "#eef0e4", "#d9dcc6"
TABLE, TABLE_D = "#c99a63", "#9c7244"
PAPERC = "#f7f4ec"
WATERC = "#cfe6f7"
TXT = 4.6


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def kitchen(p, table=100.0, window=True, wx=None):
    """the Kitchen Lab: wall with a tile band, a bright window with its inside sill (Coil's place)"""
    w = p.w
    p.tint(WALL)
    o = [f'<rect x="0" y="{table - 20:.2f}" width="{w:.2f}" height="20" fill="{TILE}"/>']
    for i in range(int(w / 6) + 1):
        o.append(f'<path d="M{i * 6:.2f},{table - 20:.2f} v20" stroke="#c3c7ad" stroke-width="0.3"/>')
    x0 = None
    if window:
        x0 = (w - 34) if wx is None else wx
        o.append(f'<rect x="{x0:.2f}" y="8" width="28" height="30" fill="#e3f2fb" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{x0 + 14:.2f},8 v30 M{x0:.2f},23 h28" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{x0 - 2:.2f}" y="38" width="32" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))
    return (x0 + 6) if window else None


def table_top(p, y):
    p.raw(f'<rect x="0" y="{y:.2f}" width="{p.w:.2f}" height="{p.h - y + 2:.2f}" fill="{TABLE}" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M0,{y + 4:.2f} H{p.w:.2f}" stroke="{TABLE_D}" stroke-width="0.8"/>')

def pot(x, base, s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-3.6,-7 L3.6,-7 L2.8,0 L-2.8,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M-3.3,-4.4 L3.3,-4.4 L2.8,0 L-2.8,0 Z" fill="{WATERC}"/><path d="M-3.6,-7 L3.6,-7 L2.8,0 L-2.8,0 Z" fill="none" stroke="{INK}" stroke-width="0.45"/></g>')


def img_at(p, name, cx, bottom, w):
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, w=ww)
    return (cx - ww / 2, bottom - hh, ww, hh)


def hand_at(x, base, h, pose):
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


# ---------------------------------------------------------------- bubble tails (CH-1's say / tail_lint, unchanged)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


def _tip(c, x, y, gap=0.8):
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, 6):
            ph = math.radians(i)
            tx, ty = fx + R * math.cos(ph), fy + R * math.sin(ph)
            if any(math.hypot(tx - gx, ty - gy) < gr + gap * 0.5 for gx, gy, gr in circles):
                continue
            if any(_seg_hits(x, y, tx, ty, gx, gy, gr) for gx, gy, gr in circles):
                continue
            d = math.hypot(tx - mx, ty - my)
            if best is None or d < best[0]:
                best = (d, tx, ty)
    if best is None:
        return None, 99.0
    r = best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0
    return (best[1], best[2]), r


def _seg_rect(x0, y0, x1, y1, r, pad=0.6):
    for i in range(21):
        t = i / 20
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if r[0] - pad < x < r[2] + pad and r[1] - pad < y < r[3] + pad:
            return True
    return False


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(22, 26, 30, 34, 38, 42), below=None, low=4.0):
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    taken = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    taken += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions]
    prev_cy = max([b["cy"] for b in p.bubbles], default=-1e9) if below is None else below
    faces = [f for ch in p.chars for f in ch["faces"]]
    if x is not None:
        tip, r = _tip(c, x, y, gap)
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, x, y, w=w, tail_to=tip) if tip else p.say(who, text, x, y, w=w)
    cands = []
    for ww in ((w,) if w else widths):
        lines = wrap(text, ww - 5, BUBBLE_MM)
        if len(lines) > 4:
            continue
        hh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
        for cx in [ww / 2 + 1.2 + 2.0 * i for i in range(int((p.w - ww - 2.4) / 2.0) + 1)]:
            for cy in [hh / 2 + 1.2 + 2.0 * j for j in range(int((p.h - hh - 2.4) / 2.0) + 1)]:
                if cy > my + low:
                    continue
                if p.bubbles and cy < prev_cy + 2.0 and cx - ww / 2 < p.bubbles[-1]["cx"] + p.bubbles[-1]["w"] / 2 + 1.0:
                    continue
                R = (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)
                if any(R[0] < t[2] + 1 and t[0] < R[2] + 1 and R[1] < t[3] + 1 and t[1] < R[3] + 1 for t in taken):
                    continue
                if any(R[0] < t[2] and t[0] < R[2] and R[1] < t[3] and t[1] < R[3] for t in avoid):
                    continue
                bad = False
                for fx, fy, fr in faces:
                    nx, ny = min(max(fx, R[0]), R[2]), min(max(fy, R[1]), R[3])
                    if math.hypot(nx - fx, ny - fy) < fr * 1.02:
                        bad = True
                        break
                if bad:
                    continue
                d = math.hypot(cx - mx, cy - my) - 0.5 * min(ww, hh)
                over = 14.0 if abs(cx - mx) < ww / 2 + 2 else 0.0
                cands.append((d + 0.08 * ww + over, cx, cy, ww))
    cands.sort()
    why = {"tail": 0, "cross": 0}
    for sc, cx, cy, ww in cands[:4000]:
        tip, r = _tip(c, cx, cy, gap)
        if tip is None or r > TAIL_MAX - 0.05:
            why["tail"] += 1
            continue
        if any(_seg_rect(cx, cy, tip[0], tip[1], t) for t in taken):
            why["cross"] += 1
            continue
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, cx, cy, w=ww, tail_to=tip)
    if low < 16.0:
        return say(p, who, text, avoid=avoid, widths=widths, below=below, low=low + 6.0)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


def beside(p, who, text, side, w, dy=0.0, dx=0.0):
    """(x, y) of a bubble BESIDE the speaker's face (side 'l' or 'r'), its lower part level with the mouth (CH-1's sa());
    used as say(p, who, text, *beside(...), w=w) so that tools/reading_check.py counts the bubble"""
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["faces"][0]
    Rr = max(r for _, _, r in c["faces"])
    lines = wrap(text, w - 5, BUBBLE_MM)
    bh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
    mx, my = c["mouth"]
    x = fx + (1 if side == "r" else -1) * (Rr + w / 2 + 2.0) + dx
    y = my - bh / 2 + 2.0 + dy
    x = min(max(x, w / 2 + 1.2), p.w - w / 2 - 1.2)
    y = min(max(y, bh / 2 + 1.2), p.h - bh / 2 - 1.2)
    return x, y


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


TY = 100.0


def scene(p, chars, table=TY, coil=None, window=True):
    sill = kitchen(p, table=table, window=window)
    for who, pose, face, x, h in chars:
        p.char(who, pose, face, x=x, base=table + h * 0.2, h=h)
    if coil and sill is not None:
        p.coil(coil, x=sill + 4, base=38.0, h=8, face="l")
    table_top(p, table)


sys.path.insert(0, HERE)
import make_figs as M  # noqa: E402  (the bean drawing)

SOIL, TERRA, PAVE = "#7a5a3c", "#c8714a", "#d9d2c3"
FILMC = "#dff0fa"
INES = "Signora Ines stands at the table, within reach."


def courtyard(p, ground=104.0):
    """Signora Rosa's courtyard: a yellow wall, paving, a tap with soap on the wall"""
    p.tint("#f4e6c4")
    o = [f'<rect x="0" y="{ground:.2f}" width="{p.w:.2f}" height="{p.h - ground + 2:.2f}" fill="{PAVE}" stroke="{INK}" stroke-width="0.5"/>']
    for i in range(int(p.w / 14) + 1):
        o.append(f'<path d="M{i * 14:.2f},{ground:.2f} l-6,{p.h - ground:.2f}" stroke="#bfb6a3" stroke-width="0.4"/>')
    o.append(f'<path d="M0,{ground + 10:.2f} H{p.w:.2f}" stroke="#bfb6a3" stroke-width="0.4"/>')
    p.raw("".join(o))


def bigpot(x, base, s=1.0, beans=0):
    """Rosa's flower pot of soil; beans = how many beans lie on the soil, about to be pushed in"""
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
         f'<path d="M-14,-22 L14,-22 L10,0 L-10,0 Z" fill="{TERRA}" stroke="{INK}" stroke-width="0.6"/>'
         f'<rect x="-15.5" y="-25" width="31" height="4" rx="1" fill="{TERRA}" stroke="{INK}" stroke-width="0.6"/>'
         f'<ellipse cx="0" cy="-25" rx="14" ry="2.2" fill="{SOIL}" stroke="{INK}" stroke-width="0.4"/>')
    for i in range(beans):
        o += M.bean(-7 + i * 7, -25.4, 4.0, [30, 150, 260, 80][i % 4])
    return o + "</g>"


def basil(x, base, s=1.0, roots=False):
    """Signora Rosa's basil in its pot; roots=True cuts the pot open (Pia's thought: the roots are below)"""
    o = f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
    o += f'<path d="M-4.6,-7 L4.6,-7 L3.4,0 L-3.4,0 Z" fill="{SOIL if roots else TERRA}" stroke="{TERRA if roots else INK}" stroke-width="{1.0 if roots else 0.45}"/>'
    if roots:
        o += "".join(f'<path d="{d}" fill="none" stroke="#f6f1e7" stroke-width="0.6" stroke-linecap="round"/>'
                     for d in ("M0,-7 Q-0.4,-4 0,-0.9", "M0,-6 Q-1.8,-4 -2.2,-1.4", "M0,-6 Q1.8,-4 2.2,-1.4"))
    o += f'<path d="M0,-7 V-14 M0,-10 l-3,-2 M0,-11 l3,-2" stroke="{LEAF}" stroke-width="0.9" fill="none"/>'
    o += "".join(f'<ellipse cx="{a}" cy="{b}" rx="2" ry="1.3" fill="{LEAF}" stroke="{INK}" stroke-width="0.25"/>' for a, b in ((-3.4, -12.4), (3.4, -13.4), (0, -15), (-2, -9.4), (2.2, -10)))
    return o + "</g>"


def cup(x, base, s=1.0):
    return pot(x, base, s)


def pouch(x, y, w, kind="damp", rot=0):
    """a sealed pouch, w wide: 'damp' (white paper, four beans on day 1, no root), 'back' (white paper only),
    'flood' (water lying at the bottom, beans pale), 'empty' (open film, damp paper, no beans)"""
    h = w
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">'
    o += f'<rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="#b9b2a0" stroke-width="0.4"/>'
    if kind == "flood":
        o += f'<rect x="{-w / 2:.2f}" y="{h * 0.05:.2f}" width="{w:.2f}" height="{h * 0.45:.2f}" fill="{WATERC}" stroke="none"/>'
        for i in range(4):
            o += M.bean(-w * 0.33 + i * w * 0.22, h * 0.32, w * 0.17, [10, 160, 80, 200][i], colour="#efe3c8")
        o += f'<path d="M{-w / 2:.2f},{h * 0.05:.2f} q{w / 8:.2f},-1 {w / 4:.2f},0 t{w / 4:.2f},0 t{w / 4:.2f},0 t{w / 4:.2f},0" fill="none" stroke="{SKY}" stroke-width="0.4"/>'
    elif kind in ("damp", "empty"):
        if kind == "damp":
            for i, r in enumerate((0, 180, 90, 0)):
                o += M.bean(-w * 0.33 + i * w * 0.22, -h * 0.22, w * 0.17, r)
    o += f'<rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{FILMC}" fill-opacity="0.45" stroke="#7fb0cc" stroke-width="0.4"/>'
    if kind != "empty":
        o += (f'<rect x="{-w / 2 - 0.6:.2f}" y="{-h / 2 - 0.6:.2f}" width="{w + 1.2:.2f}" height="1.6" fill="#f4e7b2" stroke="#b8a46a" stroke-width="0.25"/>'
              f'<rect x="{-w / 2 - 0.6:.2f}" y="{h / 2 - 1.0:.2f}" width="{w + 1.2:.2f}" height="1.6" fill="#f4e7b2" stroke="#b8a46a" stroke-width="0.25"/>')
    return o + "</g>"


def gcard(x, y, w, kind, rot=0):
    """a guess card held up: arrows only, their shapes differ (up, sideways with a bar at its tail, down)"""
    h = w * 0.8
    col = {"up": SKY, "side": LEAF, "down": CORAL}[kind]
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
         f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>')
    cx, cy, L, hs = w / 2, h / 2, h * 0.32, w * 0.2
    if kind == "up":
        pts = (cx, cy + L, cx, cy - L)
    elif kind == "down":
        pts = (cx, cy - L, cx, cy + L)
    else:
        pts = (cx - w * 0.32, cy, cx + w * 0.32, cy)
        o += f'<path d="M{pts[0]:.2f},{cy - w * 0.1:.2f} v{w * 0.2:.2f}" stroke="{col}" stroke-width="{w * 0.06:.2f}"/>'
    x0, y0, x1, y1 = pts
    Ln = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / Ln, (y1 - y0) / Ln
    bx, by = x1 - ux * hs, y1 - uy * hs
    o += f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{col}" stroke-width="{w * 0.08:.2f}"/>'
    o += f'<path d="M{x1:.2f},{y1:.2f} L{bx - uy * hs * 0.7:.2f},{by + ux * hs * 0.7:.2f} L{bx + uy * hs * 0.7:.2f},{by - ux * hs * 0.7:.2f} Z" fill="{col}"/>'
    return o + "</g>"


def logbook(x, y, w, h, inner=""):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate(-3)"><rect x="-1.2" y="-1.2" width="{w + 2.4:.2f}" height="{h + 2.4:.2f}" rx="1.2" '
            f'fill="{SUN}" stroke="{INK}" stroke-width="0.5"/><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<path d="M{w / 2:.2f},0 V{h:.2f}" stroke="{MIST}" stroke-width="0.3"/>{inner}</g>')


def sink(x, y, w=40.0):
    """the Kitchen Lab sink with its tap (x, y = rim left end)"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="10" fill="#dfe5ea" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 3:.2f},{y + 1:.2f} h{w - 6:.2f} l-2,7 h{-(w - 10):.2f} Z" fill="#c4ccd3" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + w / 2:.2f},{y:.2f} v-12 q0,-4 6,-4 v4" fill="none" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x + w / 2 + 6:.2f},{y - 12:.2f} v6" stroke="{WATERC}" stroke-width="1.2" stroke-dasharray="1 0.8"/>')


def sinkfront(x, y, w, h):
    """the same sink seen from the front: a counter before the children, the basin's rim, the tap with running water"""
    return (f'<rect x="{x - 4:.2f}" y="{y:.2f}" width="{w + 6:.2f}" height="{h - y + 2:.2f}" fill="#dfe5ea" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x:.2f},{y + 2:.2f} h{w - 2:.2f} l-3,8 h{-(w - 8):.2f} Z" fill="#c4ccd3" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + 5:.2f},{y + 5:.2f} q4,-1.4 8,0 t8,0 t8,0 t8,0" fill="none" stroke="{SKY}" stroke-width="0.6"/>')


def binbox(x, base, s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-6,-14 L6,-14 L5,0 L-5,0 Z" fill="#9aa3ad" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="-7" y="-16" width="14" height="2.4" rx="0.8" fill="#7d8791" stroke="{INK}" stroke-width="0.5"/></g>')


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
GY = 104.0
p = pg.panel(0).alt("Signora Rosa's courtyard in the morning. A big flower pot full of soil stands on the paving. Signora Rosa "
                    "holds a yoghurt pot of soaked beans and turns one bean between her fingers, frowning. Mira, Teo and Pia stand "
                    "by, hands behind their backs; Signora Ines beside them. Her basil grows in a small pot. No root on any bean.")
courtyard(p, GY)
for who, pose, face, x, h in (("rosa", "talk", "r", 16, 76), ("mira", "stand", "l", 50, 44), ("teo", "stand", "l", 60, 46), ("pia", "stand", "l", 70, 42), ("ines", "stand", "l", 80, 58)):
    p.char(who, pose, face, x=x, base=GY + h * 0.2, h=h)
p.raw(bigpot(40, GY + 22, 1.0) + basil(63, GY + 23, 1.15))
hx, hy = hand_at(18, GY + 16, 80, "talk-r")
p.raw(cup(hx + 2, hy + 6, 1.2) + M.bean(hx + 1, hy - 5, 4.0, 40))
p.caption("Signora Rosa wants to plant beans in her pot.", w=50, x=2, y=2.5)
say(p, "rosa", "Which way is the top?", avoid=[(hx - 6, hy - 9, hx + 8, hy + 8)])

p = pg.panel(1).alt("Close-up: Signora Rosa's fingers hold one soaked bean in front of the soil of her pot; a big question mark "
                    "floats beside it. Mira and Teo look at it. No root on the bean.")
courtyard(p, GY)
p.char("mira", "stand", "r", x=12, base=GY + 10, h=50)
p.char("teo", "look", "r", x=30, base=GY + 10, h=52)
p.char("rosa", "talk", "l", x=78, base=GY + 16, h=80)
p.raw(bigpot(52, GY + 22, 1.1))
hx, hy = hand_at(78, GY + 16, 80, "talk-l")
p.raw(M.bean(hx - 4, hy - 4, 7.0, 200) + T(hx - 13.5, hy + 1.5, "?", size=10.0, colour=PLUM))
say(p, "rosa", "If I plant it upside down...", 21.0, 40.0, w=34)
say(p, "rosa", "...will its root grow into the sky?", 61.0, 41.0, w=36)

p = pg.panel(2).alt("Teo points at the soil in the pot, his hands off it. Signora Ines shakes her head kindly. Pia and Mira listen.")
courtyard(p, GY)
for who, pose, face, x, h in (("teo", "point", "r", 14, 54), ("pia", "stand", "r", 58, 44), ("mira", "stand", "l", 68, 46), ("ines", "talk", "l", 80, 60)):
    p.char(who, pose, face, x=x, base=GY + h * 0.2, h=h)
p.raw(bigpot(42, GY + 22, 1.0))
say(p, "teo", "Let's dig one up and look!", 40.0, 60.0, w=30)
say(p, "ines", "Digging would hurt it, Teo.", 68.0, 49.0, w=26)

p = pg.panel(3).alt("Teo's face lights up; he draws a square in the air with both hands. Mira and Pia grin. Signora Ines beside them.")
courtyard(p, GY)
for who, pose, face, x, h in (("teo", "cheer", "r", 20, 60), ("mira", "cheer", "l", 56, 50), ("pia", "cheer", "l", 70, 48), ("ines", "stand", "l", 86, 62)):
    p.char(who, pose, face, x=x, base=GY + h * 0.2, h=h)
p.raw(f'<rect x="28" y="40" width="20" height="20" fill="none" stroke="{SKY}" stroke-width="0.9" stroke-dasharray="2 1.4"/>')
say(p, "teo", "We need a window into the soil!", avoid=[(27, 39, 49, 61)])
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The Kitchen Lab table. Mira holds up her Logbook with a drawing of a round drop of water over salt grains. "
                    "Teo and Pia listen. Signora Ines at the table.")
scene(p, [("mira", "build", "r", 20, 56), ("teo", "stand", "l", 56, 54), ("pia", "stand", "l", 70, 48), ("ines", "stand", "l", 86, 62)])
hx, hy = hand_at(20, TY + 56 * 0.2, 56, "build")
inner = (f'<path d="M3,9 Q7,3 11,9 Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/><path d="M1,9.2 H13" stroke="{INK}" stroke-width="0.3"/>'
         + "".join(f'<rect x="{16 + i * 2.2:.2f}" y="{6 + (i % 2):.2f}" width="1.6" height="1.6" fill="#eef4f8" stroke="{INK}" stroke-width="0.25"/>' for i in range(3)))
p.raw(logbook(hx - 4, hy - 8, 24, 13, inner))
p.caption("Mira remembers: a round drop of water made salt grains look big.", w=54, x=2, y=2.5)
say(p, "mira", "Let's look closely again!", avoid=[(hx - 6, hy - 10, hx + 22, hy + 6)])

p = pg.panel(1).alt("Pia holds up the printed window frame (CAD render): an empty window with the millimetre grid, the bean line "
                    "and the arrow. Beside her, Signora Ines lays four soaked beans on damp paper on cling film. The children "
                    "point, hands off the beans. No root.")
scene(p, [("pia", "build", "r", 12, 52), ("mira", "point", "r", 34, 46), ("teo", "point", "r", 50, 46), ("ines", "talk", "l", 84, 62)])
hx, hy = hand_at(12, TY + 52 * 0.2, 52, "build")
fr = img_at(p, "cad-frame-empty.svg", hx + 1, hy + 17.5, 18)
p.raw(f'<rect x="56" y="{TY + 6:.2f}" width="26" height="12" fill="{FILMC}" stroke="#7fb0cc" stroke-width="0.4"/>'
      f'<rect x="58" y="{TY + 7:.2f}" width="12" height="10" fill="#ffffff" stroke="#b9b2a0" stroke-width="0.3"/>'
      + "".join(M.bean(60 + i * 2.7, TY + 10, 2.4, r) for i, r in enumerate((0, 180, 90, 0))))
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "pia", "Our window! With a grid.", avoid=AV)
say(p, "mira", "One goes upside down!", avoid=AV)
say(p, "teo", "And one on its side!", avoid=AV)

p = pg.panel(2).alt("Signora Ines holds open a second pouch she made with four more beans; Teo, beside her, pours a small cup of "
                    "water into it. Teo holds only the cup; Ines holds the pouch and will seal it. Signora Ines is within reach.")
scene(p, [("teo", "point", "r", 16, 56), ("ines", "talk", "l", 72, 66)])
ix, iy = hand_at(72, TY + 66 * 0.2, 66, "talk-l")
p.raw(pouch(ix - 8, iy + 9, 15, "empty"))
tx, ty = hand_at(16, TY + 56 * 0.2, 56, "point-r")
p.raw(f'<g transform="translate({tx - 4.5:.2f},{ty - 0.5:.2f}) rotate(62)">{cup(0, 0, 1.2)}</g>'
      f'<path d="M{tx + 4:.2f},{ty - 2.5:.2f} q4.5,0.5 5,7" stroke="{SKY}" stroke-width="0.8" fill="none"/>')
say(p, "teo", "More water. So they're never thirsty!", avoid=[(34, 60, 89, 129)])

p = pg.panel(3).alt("Signora Ines, at the table, holds Teo's sloshing pouch and the damp pouch side by side, both sealed; the "
                    "children look from one to the other. Coil sits on the table edge. No root in either pouch.")
scene(p, [("mira", "look" if False else "stand", "r", 12, 50), ("teo", "stand", "r", 28, 52), ("pia", "stand", "r", 44, 48), ("ines", "talk", "l", 78, 66)])
ix, iy = hand_at(78, TY + 66 * 0.2, 66, "talk-l")
p.raw(pouch(ix - 5, iy + 8, 12, "flood") + pouch(ix + 10, iy + 8, 12, "damp"))
p.coil("idle", x=58, base=TY + 12, h=8, face="l")
p.caption("Mira, Teo, Pia and Coil the snail watch Signora Ines.", w=50, x=2, y=2.5)
say(p, "ines", "What else does a bean need, besides water?", avoid=[(ix - 13, iy + 1, ix + 18, iy + 16)])
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=168, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
T6 = H6 - 18
p = pg.panel(0).alt("The window frame stands upright in the stand on the table (CAD render) with the damp pouch inside: four "
                    "beans, no root. Pia reaches to slide clip 1 on. Teo puts his hand up like a stop sign. " + INES)
scene(p, [("teo", "point", "r", 14, 52), ("pia", "build", "l", 62, 50), ("ines", "stand", "l", 84, 56)], table=T6, window=False)
fr = img_at(p, "cad-frame-day1.svg", 38, T6 + 8, 26)
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "teo", "Wait! Guess first!", avoid=AV)
say(p, "pia", "Yes, before we look!", avoid=AV)

p = pg.panel(1).alt("The window frame in the stand on the table (CAD render), four beans, no root. A round close-up shows the "
                    "upside-down bean, its scar towards the top. Signora Ines asks about it; Teo points at it. No root.")
scene(p, [("teo", "point", "r", 12, 52), ("ines", "ask", "l", 80, 58)], table=T6, window=False)
fr = img_at(p, "cad-frame-day1.svg", 59, T6 + 8, 20)
bx, by = fr[0] + 20 * 0.335, fr[1] + 20 * 0.40
p.raw(f'<path d="M{bx:.2f},{by:.2f} L57,37" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>'
      f'<circle cx="56.5" cy="33" r="7" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>' + M.bean(56.5, 33, 9.6, 180))
AV = [(46, 21, 62, 37), (fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "ines", "Which way will this bean's root go?", 67.0, 13.4, w=34)
say(p, "teo", "My guess: up. It starts pointing up.", *beside(p, "teo", "My guess: up. It starts pointing up.", "r", 22, dy=0), w=22)

p = pg.panel(2).alt("Mira taps the paper in the window frame with one flat finger. Pia thinks of a basil pot: a small thought "
                    "picture of Signora Rosa's basil, its pot cut open, the roots below. Signora Ines at the table.")
scene(p, [("mira", "point", "r", 16, 50), ("pia", "think", "l", 62, 48), ("ines", "stand", "l", 84, 56)], table=T6, window=False)
fr = img_at(p, "cad-frame-day1.svg", 38, T6 + 8, 22)
p.raw(f'<circle cx="70" cy="22" r="10" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' + basil(70, 30.4, 1.05, roots=True)
      + f'<circle cx="64" cy="35" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><circle cx="62" cy="38.6" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3]), (59, 11, 81, 33)]
say(p, "mira", "My guess: sideways. The paper's in the way.", avoid=AV)
say(p, "pia", "My guess: down. Plants have roots below.", avoid=AV)

p = pg.panel(3).alt("The three children each hold up a different guess card: Teo the card with an arrow pointing up, Mira the "
                    "card with an arrow pointing to the side, Pia the card with an arrow pointing down. The pouch in the frame: "
                    "four beans, no root. Signora Ines beside them.")
scene(p, [("teo", "build", "r", 12, 50), ("mira", "build", "r", 34, 48), ("pia", "build", "l", 56, 46), ("ines", "stand", "l", 82, 56)],
      table=T6, window=False)
AV = []
for who, x, hgt, kind in (("teo", 12, 50, "up"), ("mira", 34, 48, "side"), ("pia", 56, 46, "down")):
    cx, cy = hand_at(x, T6 + hgt * 0.2, hgt, "build")
    p.raw(gcard(cx - 6, cy - 3, 12, kind))
    AV.append((cx - 7, cy - 4, cx + 7, cy + 7))
p.caption("Your turn! Guess first, then turn the page.", w=58, x=2, y=2.5)
say(p, "mira", "Guess-then-Go!", avoid=AV, widths=(34, 38))
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("Day 3, the Kitchen Lab table. Signora Ines holds Teo's sealed pouch up: the beans lie in a puddle at the "
                    "bottom, pale and soft, no root. The window frame stands behind in the stand, turned away (CAD render: only "
                    "the back plate shows). Teo stares. " + INES)
scene(p, [("teo", "surprised", "r", 18, 56), ("ines", "talk", "l", 76, 66)])
ix, iy = hand_at(76, TY + 66 * 0.2, 66, "talk-l")
img_at(p, "cad-frame-back.svg", 44, TY + 6, 26)
p.raw(pouch(ix - 6, iy - 6, 16, "flood"))
p.caption("Day 3.", w=24, x=2, y=2.5)
say(p, "teo", "No roots! But they had lots of water!", avoid=[(ix - 15, iy - 15, ix + 3, iy + 3), (30, 60, 58, 108)])

p = pg.panel(1).alt("At the sink. Signora Ines drops the sealed pouch, unopened, into the bin. Mira, Teo and Pia wash their "
                    "hands at the sink; Signora Ines beside them, within reach.")
p.tint(WALL)
p.raw(f'<rect x="0" y="{TY:.2f}" width="{p.w:.2f}" height="{p.h - TY + 2:.2f}" fill="#e7e2d6" stroke="{INK}" stroke-width="0.5"/>')
for who, pose, face, x, h in (("pia", "build", "r", 11, 48), ("mira", "stand", "r", 28, 54), ("teo", "build", "l", 46, 46), ("ines", "talk", "l", 82, 66)):
    p.char(who, pose, face, x=x, base=TY + h * 0.22, h=h)
ix, iy = hand_at(80, TY + 66 * 0.22, 66, "talk-l")
p.raw(sinkfront(3, TY - 3, 50, p.h))
p.raw(binbox(66, TY + 20, 1.2) + pouch(ix - 8, iy + 2, 10, "flood", rot=20))
say(p, "ines", "Sealed and unopened, into the bin.", avoid=[(56, iy - 8, 76, TY + 20)])
say(p, "pia", "A puddle covers them. Beans need air!", 22.0, 54.0, w=34)

p = pg.panel(2).alt("At the sink, Teo wrings a sheet of kitchen roll until it stops dripping. Signora Ines beside him holds the "
                    "fresh cling film, within reach.")
p.tint(WALL)
p.raw(f'<rect x="0" y="{TY:.2f}" width="{p.w:.2f}" height="{p.h - TY + 2:.2f}" fill="#e7e2d6" stroke="{INK}" stroke-width="0.5"/>')
p.char("teo", "build", "r", x=24, base=TY + 12, h=58)
p.char("ines", "talk", "l", x=76, base=TY + 14, h=66)
tx, ty = hand_at(24, TY + 12, 58, "build")
p.raw(sinkfront(5, TY + 1, 44, p.h))
p.raw(f'<path d="M{tx - 10:.2f},{ty - 3:.2f} q3,-2 6,1.5 q4,2 8,0 q3,-3.5 6,-1.5 l1,6 q-4,1.5 -7,-1.4 q-4,-1.8 -8,0 q-3,3 -7,1.4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M{tx - 3:.2f},{ty - 1:.2f} l2,3.4 M{tx:.2f},{ty - 0.8:.2f} l2,3.4 M{tx + 3:.2f},{ty - 1.2:.2f} l2,3.4" stroke="#b9b2a0" stroke-width="0.4"/>'
      f'<path d="M{tx:.2f},{ty + 4.5:.2f} v2.4 M{tx + 2:.2f},{ty + 8:.2f} v1.8" stroke="{SKY}" stroke-width="0.9" stroke-linecap="round"/>')
ix, iy = hand_at(76, TY + 14, 66, "talk-l")
p.raw(f'<rect x="{ix - 9:.2f}" y="{iy - 2:.2f}" width="12" height="11" fill="{FILMC}" fill-opacity="0.8" stroke="#7fb0cc" stroke-width="0.5"/>')
p.caption("Later that day.", w=36, x=2, y=2.5)
p.fx("Drip... drip...", 27.0, TY + 17, size=4.6, rot=-4)
say(p, "teo", "Again! But different! Damp, not dripping.", avoid=[(8, 80, 89, 129), (ix - 12, iy - 6, 89, 129)])

p = pg.panel(3).alt("Day 5. The children look at the window frame from the front (CAD render). In the pouch, the upside-down "
                    "bean's root came out pointing up, curved round and grew down; the on-its-side bean's root turned down too; "
                    "the two usual-way beans have roots going down. Day-marker clips 3, 4 and 5 sit on the flange, each lower. "
                    + INES)
scene(p, [("mira", "surprised", "r", 12, 50), ("pia", "cheer", "r", 26, 48), ("ines", "stand", "l", 86, 62)])
fr = img_at(p, "cad-frame-roots.svg", 56, TY + 10, 40)
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
p.caption("Day 5. The damp pouch.", w=34, x=2, y=2.5)
say(p, "mira", "It curved round! It grows down!", avoid=AV)
say(p, "pia", "Every root went down.", avoid=AV)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("Two pictures of the same window frame. Small, in a round-cornered inset: before the turn, upright in the "
                    "stand, every root straight down; a curved arrow shows the quarter turn Mira gave it. Big, on the table, the "
                    "next day (CAD render): the frame stands on its left edge, the old part of each root lies sideways, and only "
                    "the tip has bent down. Pia points, Teo wonders, Mira answers him.")
scene(p, [("mira", "stand", "r", 8, 46), ("pia", "surprised", "l", 65.5, 44), ("teo", "think", "l", 80, 46)], window=False)
p.raw(f'<rect x="3" y="16" width="32" height="33" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
img_at(p, "cad-frame-before.svg", 19, 47.5, 29)
p.raw(M.curved(9, 50.5, 13, 70, bend=0.35, w=1.1, hs=3.4))
fr = img_at(p, "cad-frame-turned.svg", 36, TY + 12, 38)
p.caption("They turn the window. Next day.", w=50, x=38, y=2.5)
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3]), (2, 15, 37, 72)]
say(p, "pia", "Only the tip bent down!", 46.4, 59.5, w=24)
say(p, "teo", "Does it know what's down?", 69.5, 106.0, w=34)
say(p, "mira", "It feels the pull down.", 24.0, 119.5, w=36)

p = pg.panel(1).alt("Mira's Logbook lies open on the table and shows her guess: an arrow pointing to the side. She holds her rubber in her hand and stops. Signora "
                    "Ines stands beside her, asking.")
scene(p, [("mira", "talk", "r", 22, 58), ("ines", "ask", "l", 74, 66)])
mx_, my_ = hand_at(22, TY + 58 * 0.2, 58, "talk-r")
inner = (f'<path d="M3,7 H17" stroke="{LEAF}" stroke-width="0.9"/><path d="M19,7 l-3,-2 v4 Z" fill="{LEAF}"/>'
         f'<path d="M3,5 v4" stroke="{LEAF}" stroke-width="0.6"/>')
p.raw(logbook(14, TY - 2, 24, 13, inner)
      + f'<rect x="{mx_ - 4.5:.2f}" y="{my_ + 1.2:.2f}" width="7" height="4" rx="0.9" fill="#f2a6a6" stroke="{INK}" stroke-width="0.4" transform="rotate(-20 {mx_:.2f} {my_:.2f})"/>')
AV = [(mx_ - 6, my_ - 6, mx_ + 8, my_ + 4), (12, TY - 4, 42, TY + 14)]
say(p, "ines", "What did that guess teach you?", avoid=AV)
say(p, "mira", "The paper didn't stop it!", avoid=AV)

p = pg.panel(2).alt("The courtyard. Signora Rosa drops new beans from her own bag into her pot of soil, each lying a different "
                    "way, without looking which way is up; Mira watches. A tap and soap by the courtyard wall. Signora Ines beside them.")
courtyard(p, GY)
p.raw(f'<rect x="70" y="58" width="12" height="4" fill="#9aa3ad" stroke="{INK}" stroke-width="0.4"/><path d="M76,58 v-5 h4" fill="none" stroke="{INK}" stroke-width="1.2"/>'
      f'<rect x="72" y="66" width="6" height="3" rx="1" fill="#f7d3e0" stroke="{INK}" stroke-width="0.3"/>')
for who, pose, face, x, h in (("rosa", "talk", "r", 19, 72), ("mira", "stand", "l", 62, 50), ("ines", "stand", "l", 86, 62)):
    p.char(who, pose, face, x=x, base=GY + h * 0.2, h=h)
p.raw(bigpot(38, GY + 22, 1.0, beans=3))
rx, ry = hand_at(19, GY + 72 * 0.2, 72, "talk-r")
p.raw(M.bean(rx + 0.5, ry + 3.4, 5.0, 200)
      + f'<path d="M{rx + 0.5:.2f},{ry + 6.4:.2f} v3" stroke="{INK}" stroke-width="0.5" stroke-dasharray="0.8 0.6"/>')
p.caption("The upside-down bean's root turned down. Rosa plants beans any way up.", w=56, x=2, y=2.5)
say(p, "rosa", "No sky roots! Wash hands.", avoid=[(22, 80, 56, 104)])

p = pg.panel(3).alt("Later, the Kitchen Lab. A bowl of bread dough under a cloth has grown fat and round, lifting the cloth. "
                    "Coil stops beside it, antennae in an exclamation mark. Mira points.")
scene(p, [("mira", "point", "r", 18, 56), ("ines", "stand", "l", 86, 62)])
p.raw(f'<path d="M38,{TY + 6:.2f} h30 l-4,10 h-22 Z" fill="#e6e0d2" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M37,{TY + 7:.2f} Q53,{TY - 18:.2f} 69,{TY + 7:.2f} Z" fill="#f3e3c3" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M36,{TY + 8:.2f} Q53,{TY - 16:.2f} 70,{TY + 8:.2f} l2,4 Q53,{TY - 10:.2f} 34,{TY + 12:.2f} Z" fill="#cfe0f0" stroke="{INK}" stroke-width="0.5"/>')
p.coil("surprised", x=76, base=TY + 12, h=8, face="l")
p.caption("Ines's bread dough grew.", w=46, x=2, y=2.5)
say(p, "mira", "Is something in the dough breathing?", avoid=[(34, TY - 18, 72, TY + 16)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Kitchen Lab table near the window, in the shade. The window frame stands upright in the stand, arrow "
                        "up (CAD render); the sealed pouch inside shows four soaked beans on white paper in a row on the bean line "
                        "(one upside down, one on its side, two the usual way). No root on any bean. Mira, Teo and Pia lean in; Coil sits on the window sill.")
    sill = kitchen(p, table=92.0)
    for who, pose, face, x, h in (("mira", "stand", "r", 22, 62), ("teo", "look", "r", 48, 62), ("pia", "cheer", "l", 160, 58)):
        p.char(who, pose, face, x=x, base=92 + h * 0.42, h=h)
    p.coil("question", x=sill + 4, base=38.0, h=9, face="l")
    table_top(p, 92.0)
    img_at(p, "cad-frame-day1.svg", 100, 120, 52)
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def sprout_mark(cx, cy, s=1.0):
    """the upside-down bean: its root starts at the top, curves round and goes down; the shoot dashed (only if you saw one)"""
    rt = "M0,-1.4 C1.5,-6.5 7.4,-6 6.6,0 Q6.2,4 6.4,10.5"
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">{M.bean(0, 0, 8.0, 180)}'
            f'<path d="{rt}" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
            f'<path d="{rt}" fill="none" stroke="#f6f1e7" stroke-width="1.0" stroke-linecap="round"/>'
            f'<path d="M-0.8,-1.6 Q-3.4,-5 -2.4,-10" fill="none" stroke="{LEAF}" stroke-width="0.8" stroke-dasharray="1.2 1"/>'
            f'<ellipse cx="-0.4" cy="-10.4" rx="2" ry="0.9" fill="none" stroke="{LEAF}" stroke-width="0.6" stroke-dasharray="1 0.7"/></g>')


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=62, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 27 is marked; Mira holds her pencil "
                                                        "at circle 28, where an upside-down bean is drawn, its root curving round "
                                                        "and down; the dotted trail to circle 29 is half coloured. Coil, "
                                                        "last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(sprout_mark(36.4, 18, 0.45))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="17" cy="16" r="12" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + sprout_mark(14.5, 16, 0.88) + T(4, 5.0, "28", size=TXT)
            + f'<path d="M29.5,15 Q34,8 40,14" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "29", size=TXT))
    t = ("Worked example for circle 28: a dashed circle with an upside-down bean, its root curving round and down, and a dashed shoot (draw it only if you saw one); the "
         "trail to circle 29 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-carrot.svg", f'<rect x="2" y="10" width="36" height="18" fill="#cfa77b" stroke="none"/><path d="M2,10 H38"/>'
         f'<path d="M16,10 L24,10 L20,27 Z" fill="#f08a3c"/><path d="M20,10 l-4,-7 M20,10 l0,-8 M20,10 l4,-7" stroke="{LEAF}" stroke-width="1.1"/>',
         "A carrot in the ground: its orange root grows down into the soil, its green leaves up.")
    tile("life-hill.svg", f'<path d="M2,28 L38,17 L38,28 Z" fill="#b9d89c"/>'
         + "".join(f'<path d="M{x},{28 - (x - 2) * 11 / 36:.1f} V{18 - (x - 2) * 11 / 36:.1f}" stroke="#8a5a3c" stroke-width="1.2"/>'
                   f'<circle cx="{x}" cy="{15 - (x - 2) * 11 / 36:.1f}" r="4" fill="{LEAF}"/>' for x in (10, 22, 33)),
         "Three trees on a sloping hill; every trunk grows straight up.")
    tile("life-packet.svg", f'<rect x="12" y="2" width="16" height="26" rx="1" fill="#fff3c4"/><path d="M12,8 H28"/>'
         f'<ellipse cx="20" cy="17" rx="4" ry="2.6" fill="#e8d3a6"/><path d="M15,24 h10 M15,26 h7" stroke="{MIST}"/>',
         "A seed packet with a bean drawn on it.")
    tile("life-sill.svg", f'<rect x="24" y="2" width="14" height="22" fill="#e3f2fb"/><path d="M2,24 H38"/>'
         f'<path d="M6,24 L14,24 L13,18 L7,18 Z" fill="{TERRA}"/><path d="M10,18 Q12,10 20,6" fill="none" stroke="{LEAF}" stroke-width="1"/>'
         f'<ellipse cx="19" cy="8" rx="2.6" ry="1.2" fill="{LEAF}"/><ellipse cx="14" cy="12" rx="2.2" ry="1" fill="{LEAF}"/>',
         "A plant in a pot on a windowsill; its shoot leans towards the window.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "set-up 30 min (6–8), 40 min (9–12), then 5 to 10 min a day; day 7: 20 to 30 min", 3, 9),
             (["icon-print-hours"], "print a day ahead, about 2.7 h, about 85 g (model estimates)", 3, 17),
             (["icon-warning"], "grown-up: page 2 first", 108, 1)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: spot the differences (activity S)
def activity():
    H = 44.0
    pg = ColourPage("Spot the differences", h=H, rows=1, cols=2, first=0)
    for i, (day, img, coil_x) in enumerate(((2, "cad-frame-d2.svg", 10), (6, "cad-frame-d6.svg", 78))):
        p = pg.panel(i).alt(f"Line art to colour, day {day}: the Kitchen Lab windowsill, a shaded table near the window; the window "
                            f"frame stands in the stand in the same place. " + ("The bean has a tiny root; clip 2 on the edge; "
                                                                                "Coil on the left of the sill." if day == 2 else
                                                                                "A long root goes down and a small shoot with one "
                                                                                "leaf goes up; clip 6 lower on the edge; Coil on "
                                                                                "the right of the sill; a cloud in the window.") + " Mira and Teo look on, hands behind their backs.")
        p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{H:.2f}" fill="#ffffff"/>'
              f'<rect x="30" y="2" width="28" height="12" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/><path d="M44,2 v12 M30,8 h28" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="2" y="14" width="{p.w - 4:.2f}" height="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M0,41 H{p.w:.2f}" stroke="{INK}" stroke-width="0.6"/>')
        img_at(p, img, p.w / 2, 43, 28)
        p.coil("idle", x=coil_x, base=14, h=5.0, face="l")
        kids = (("mira", 10, 32), ("teo", 21, 28))
        if i == 1:      # the fifth difference: a cloud in the window
            p.raw(f'<path d="M35,11 q-2.6,-0.4 -1.6,-2.6 q0.6,-1.4 2.2,-0.8 q1,-2.6 3.4,-1 q2.6,-0.2 2,2.2 q1.4,2 -1,2.2 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        for who, x, h in kids:
            p.char(who, "stand", "r", x=x, base=H + 4, h=h)
        p.raw(T(p.w - 6, 7.0, f"{day}", size=6.0))
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"ines": "Kitchen Lab keeper", "rosa": "neighbour"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="BI-2")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
