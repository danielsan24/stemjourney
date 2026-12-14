#!/usr/bin/env python3
"""BI-3 comic script (14-page booklet: tools/booklet_format.py BI-3; guide design/COMIC_HOWTO.md; bubble helpers from
content/BI-2/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 join-the-dots. Characters are
<use>s of design/style/assets.svg (facing variants, never mirrored). The pots, bridges, tubes and film lids are CAD renders
(make_comic_figs.py). Words in the art: only the pot letters, through comic.l10n_art (art.pot_a ...), at 4.6 mm; every
colour cue also has its letter and its drawing (A empty dish, B sugar cube, C salt shaker). Timers have no digits.

Held on every panel (script.md): every tube is open and its end is under water; nobody tastes anything; only a grown-up
holds warm water, yeast packets and stretched rubber bands; pots stand in the washing-up bowl. Before page 11 no picture
shows foam, a swollen film lid, or one pot with more bubbles than another.

Run: .venv/bin/python content/BI-3/illustrations/make_comic.py
"""
import math
import os
import sys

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


import json  # noqa: E402
import comic as _comic  # noqa: E402


def ART(key, src):
    """words drawn into the comic art go through comic.l10n_art (tools/l10n.py); the English build keeps src"""
    f = getattr(_comic, "l10n_art", None)
    return f(key, src) if f else src


RP = json.load(open(F("rig_points.json")))
FILMC = "#dff0fa"
DOUGH, DOUGH_D = "#f3e3c3", "#d9c08f"
INES = "Signora Ines stands at the table, within reach."
POTCOL = {"A": SKY, "B": SUN, "C": PLUM}


def dish(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0.6" rx="3.2" ry="1.1" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<ellipse cx="0" cy="0.3" rx="2.0" ry="0.55" fill="#eef0f2" stroke="{INK}" stroke-width="0.25"/></g>')


def cube(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round">'
            f'<path d="M-2,-0.6 L0,-1.6 L2,-0.6 L0,0.4 Z" fill="#ffffff"/><path d="M-2,-0.6 L0,0.4 L0,2.6 L-2,1.6 Z" fill="#eceff3"/>'
            f'<path d="M2,-0.6 L0,0.4 L0,2.6 L2,1.6 Z" fill="#d9dee5"/></g>')


def shaker(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3">'
            f'<path d="M-1.6,2.6 L-1.3,-0.8 L1.3,-0.8 L1.6,2.6 Z" fill="#ffffff"/><path d="M-1.3,-0.8 Q0,-2.8 1.3,-0.8 Z" fill="#c9ced6"/></g>')


ICON = {"A": dish, "B": cube, "C": shaker}


def tag(x, y, L, s=1.0):
    """a pot's tag: its letter (>= 4.6 mm), its colour and its drawing"""
    lt = ART(f"pot_{L.lower()}", L)
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-6.2" y="-3.3" width="12.4" height="6.6" rx="1" fill="#fffbe9" '
            f'stroke="{POTCOL[L]}" stroke-width="0.8"/>{T(-2.9, 1.7, lt, size=TXT)}{ICON[L](3.0, 0.2, 0.85)}</g>')


def tag_size(s):
    return 12.4 * s


def rig(p, cx, bottom, w, name="rig-ab.svg", tags=True, bubbles=None):
    """the CAD render of two pairs in the bowl; tags on all four pots; bubbles = {L: n} drawn at the tube ends"""
    x, y, ww, hh = img_at(p, name, cx, bottom, w)
    k = ww / RP[name]["w"]
    P = lambda key: (x + RP[name][key][0] * k, y + RP[name][key][1] * k)
    o = ""
    if tags:
        s = max(0.75, min(1.0, w / 70))   # letters stay >= 4.6 mm x 0.75? no: never under 12.8 pt, so s >= 1 below
        for L in "AB":
            for key in (f"tag_w_{L}", f"tag_y_{L}"):
                tx, ty = P(key)
                o += tag(tx, ty, L, 1.0)
    if bubbles:
        for L, n in bubbles.items():
            ex, ey = P(f"end_{L}")
            for kk in range(n):
                o += (f'<circle cx="{ex + (0.8 if kk % 2 else -0.6):.2f}" cy="{ey - 1.6 - 2.1 * kk:.2f}" r="{max(0.45, 0.9 - 0.06 * kk):.2f}" '
                      f'fill="#ffffff" stroke="{SKY}" stroke-width="0.35"/>')
    p.raw(o)
    return (x, y, ww, hh), P


def dough_bowl(x, base, s=1.0, risen=True):
    top = -24 if risen else -12
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
            f'<path d="M-14,-10 h28 l-4,10 h-20 Z" fill="#e6e0d2" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-15,-9 Q0,{top * 1.6} 15,-9 Z" fill="{DOUGH}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-6,{top * 0.82:.1f} Q2,{top * 0.95:.1f} 10,{top * 0.7:.1f} l3,7 Q4,{top * 0.6:.1f} -4,{top * 0.62:.1f} Z" fill="#cfe0f0" stroke="{INK}" stroke-width="0.5"/></g>')


def card(x, y, s=1.0, rot=0):
    """Signora Rosa's recipe card: a drawn yeast packet, a water drop, then a grey smudge (no words)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})"><rect x="0" y="0" width="22" height="13" rx="1" fill="#fffdf4" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="2" y="3" width="4.4" height="6" fill="#f6efd6" stroke="{INK}" stroke-width="0.3"/><circle cx="4.2" cy="6.6" r="1" fill="#d9bf8c"/>'
            f'<path d="M8,6 h2 M9.2,5 l1,1 l-1,1" stroke="{INK}" stroke-width="0.3" fill="none"/>'
            f'<path d="M12.6,3.6 C13.6,5 14.2,6 14.2,6.8 A1.6,1.6 0 0 1 11,6.8 C11,6 11.6,5 12.6,3.6 Z" fill="#96c8ee" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M15.4,6 h1.6 M16.4,5 l1,1 l-1,1" stroke="{INK}" stroke-width="0.3" fill="none"/>'
            f'<ellipse cx="19.4" cy="6.6" rx="2.2" ry="2.6" fill="#9aa0a6" fill-opacity="0.75"/><ellipse cx="18.8" cy="7.4" rx="1.4" ry="1.2" fill="#7d838a" fill-opacity="0.6"/></g>')


def packet(x, y, s=1.0, rot=0, opened=False):
    top = '<path d="M-3,-4 l1,-0.8 l1,0.8 l1,-0.8 l1,0.8 l1,-0.8 l1,0.8" fill="none" stroke="#1f2328" stroke-width="0.3"/>' if opened else ""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})"><rect x="-3" y="-4" width="6" height="8" rx="0.4" fill="#f6efd6" stroke="{INK}" stroke-width="0.4"/>'
            f'{top}<path d="M-3,-2.6 h6" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.5 0.4"/><circle cx="0" cy="1" r="1.5" fill="#d9bf8c" stroke="{INK}" stroke-width="0.25"/></g>')


def saucer(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0" rx="8" ry="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<ellipse cx="0" cy="-0.6" rx="3.6" ry="1.1" fill="#d9bf8c" stroke="{INK}" stroke-width="0.3"/></g>')


def bread_slice(x, y, s=1.0):
    holes = "".join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * 0.7:.2f}" fill="#e8cf9b" stroke="{INK}" stroke-width="0.2"/>'
                    for a, b, r in ((-2.5, -2, 0.8), (1.8, -3, 0.6), (0, 0.5, 0.9), (-3, 2.6, 0.6), (2.6, 1.8, 0.7), (0.6, -5, 0.5)))
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-6,5 V-3 Q-7,-8 -3,-8.6 Q0,-10 3,-8.6 Q7,-8 6,-3 V5 Z" fill="#c48a4a" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M-5,4.2 V-2.8 Q-6,-7.2 -2.6,-7.6 Q0,-8.8 2.6,-7.6 Q6,-7.2 5,-2.8 V4.2 Z" fill="#f7e7c4"/>{holes}</g>')


def ypot(x, base, s=1.0, L=None):
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-6,-14 L6,-14 L4.8,0 L-4.8,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
         f'<ellipse cx="0" cy="-14" rx="6" ry="1.3" fill="#e3e5e2" stroke="{INK}" stroke-width="0.45"/></g>')
    return o


def logbook(x, y, w, h, inner=""):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate(-3)"><rect x="-1.2" y="-1.2" width="{w + 2.4:.2f}" height="{h + 2.4:.2f}" rx="1.2" '
            f'fill="{SUN}" stroke="{INK}" stroke-width="0.5"/><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<path d="M{w / 2:.2f},0 V{h:.2f}" stroke="{MIST}" stroke-width="0.3"/>{inner}</g>')


def bean_root(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0" rx="3" ry="1.9" fill="#e8d3a6" stroke="{INK}" stroke-width="0.35"/>'
            f'<path d="M0.4,1.6 Q0.8,4 0.2,7" fill="none" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>'
            f'<path d="M0.4,1.6 Q0.8,4 0.2,7" fill="none" stroke="#f6f1e7" stroke-width="0.5" stroke-linecap="round"/></g>')


def sinkfront(x, y, w, h):
    return (f'<rect x="{x - 4:.2f}" y="{y:.2f}" width="{w + 6:.2f}" height="{h - y + 2:.2f}" fill="#dfe5ea" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x:.2f},{y + 2:.2f} h{w - 2:.2f} l-3,8 h{-(w - 8):.2f} Z" fill="#c4ccd3" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + w / 2:.2f},{y:.2f} v-14 q0,-4 6,-4 v4" fill="none" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x + w / 2 + 6:.2f},{y - 14:.2f} v12" stroke="{SKY}" stroke-width="1.0" stroke-dasharray="1.2 0.8"/>')


def timer(x, y, r=5.0, minutes=0):
    """a timer that counts up: no digits; its red hand points at the minute (one turn = 30 minutes)"""
    a = math.radians(minutes * 12)
    ticks = "".join(f'<path d="M{x + (r - 1.2) * math.sin(math.radians(t)):.2f},{y - (r - 1.2) * math.cos(math.radians(t)):.2f} '
                    f'L{x + (r - 0.4) * math.sin(math.radians(t)):.2f},{y - (r - 0.4) * math.cos(math.radians(t)):.2f}" stroke="{INK}" stroke-width="0.35"/>'
                    for t in range(0, 360, 60))
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x - 1.2:.2f}" y="{y - r - 1.6:.2f}" width="2.4" height="1.6" fill="{INK}"/>{ticks}'
            f'<path d="M{x:.2f},{y:.2f} L{x + (r - 1.4) * math.sin(a):.2f},{y - (r - 1.4) * math.cos(a):.2f}" stroke="{CORAL}" stroke-width="0.8" stroke-linecap="round"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{INK}"/>')


def gcard(x, y, L, w=13.0):
    """a guess card held up: the tag of its pot, or A = B"""
    h = w * 0.72
    o = f'<g transform="translate({x:.2f},{y:.2f})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>'
    if L == "same":
        a, b = ART("pot_a", "A"), ART("pot_b", "B")
        o += T(w * 0.22, h * 0.66, a, size=TXT) + T(w * 0.5, h * 0.66, "=", size=TXT) + T(w * 0.78, h * 0.66, b, size=TXT)
    else:
        o += T(w * 0.3, h * 0.66, ART(f"pot_{L.lower()}", L), size=TXT) + ICON[L](w * 0.72, h * 0.48, 1.1)
    return o + "</g>"


def kitchen_bowl_table(p, table):
    kitchen(p, table=table, window=True)


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The Kitchen Lab in the morning. A big bowl of bread dough has risen high under its cloth. Signora Rosa, a card in "
                    "one hand, looks at it with delight; Signora Ines stands beside the bowl; Mira, Teo and Pia stand round the table. "
                    "No sugar in the picture.")
scene(p, [("rosa", "talk", "r", 14, 76), ("mira", "stand", "l", 54, 46), ("teo", "stand", "l", 66, 48), ("pia", "stand", "l", 76, 44),
          ("ines", "stand", "l", 82, 60)])
p.raw(dough_bowl(38, TY + 8, 1.0))
rx_, ry_ = hand_at(14, TY + 76 * 0.2, 76, "talk-r")
p.raw(card(rx_ - 2, ry_ - 6, 0.5, rot=-8))
p.caption("Signora Ines's bread dough has grown big under its cloth.", w=56, x=2, y=2.5)
say(p, "rosa", "I want bread like that for Luca!", avoid=[(22, TY - 18, 56, TY + 8)])

p = pg.panel(1).alt("Close-up of Signora Rosa's card in her hand: a drawn yeast packet, an arrow, a water drop, an arrow, then a grey "
                    "smudge. Mira bends over it and points at the smudge, not touching it.")
kitchen(p, table=TY, window=False)
p.char("mira", "point", "r", x=18, base=TY + 12, h=60)
p.char("rosa", "stand", "l", x=80, base=TY + 16, h=80)
table_top(p, TY)
p.raw(card(30, TY + 3, 1.3, rot=-4))
p.caption("Signora Rosa's card.", w=34, x=2, y=2.5)
p.raw(f'<path d="M78,78 q-6,-2 -6,-6" fill="none" stroke="{INK}" stroke-width="0.6"/>')
say(p, "mira", "Yeast, warm water, then... a smudge!", *beside(p, "mira", "Yeast, warm water, then... a smudge!", "r", 34, dy=6, dx=0), w=34)
say(p, "rosa", "What else goes in?", *beside(p, "rosa", "What else goes in?", "l", 24, dy=-12, dx=0), w=24)

p = pg.panel(2).alt("Signora Rosa holds up one small yeast packet with both hands, worried. Signora Ines holds out a second packet of her "
                    "own to the children. Mira and Teo look.")
scene(p, [("rosa", "talk", "r", 16, 76), ("mira", "stand", "r", 46, 40), ("teo", "stand", "r", 56, 42), ("ines", "talk", "l", 80, 64)])
rx_, ry_ = hand_at(16, TY + 76 * 0.2, 76, "talk-r")
p.raw(packet(rx_ + 1, ry_ - 2, 1.2))
ix, iy = hand_at(80, TY + 64 * 0.2, 64, "talk-l")
p.raw(packet(ix - 1, iy - 2, 1.2))
say(p, "rosa", "This is my last packet of yeast.", 34.0, 26.0, w=34)
say(p, "ines", "Keep it safe. Test with mine.", 58.0, 50.0, w=30)

p = pg.panel(3).alt("A little dry yeast on a saucer on the table. Teo, at arm's length, looks at it through the Looker. Pia points at a "
                    "slice of bread full of small holes beside the saucer. Signora Ines's hand rests on the saucer's edge.")
scene(p, [("teo", "look", "r", 14, 58), ("pia", "point", "l", 64, 46), ("ines", "stand", "l", 80, 60)])
p.raw(saucer(40, TY + 8, 1.2) + bread_slice(54, TY + 6, 0.9))
say(p, "teo", "It's just powder. Is it breathing?", *beside(p, "teo", "It's just powder. Is it breathing?", "r", 30, dy=-34, dx=0), w=28)
say(p, "pia", "Bread has holes. Were they bubbles?", *beside(p, "pia", "Bread has holes. Were they bubbles?", "l", 28, dy=2, dx=0), w=28)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The Kitchen Lab table. Mira holds her Logbook open on a drawing of a bean with a root growing down. Teo, Pia and "
                    "Signora Ines look.")
scene(p, [("mira", "build", "r", 20, 56), ("teo", "stand", "l", 56, 50), ("pia", "stand", "l", 70, 46), ("ines", "stand", "l", 81, 60)])
hx, hy = hand_at(20, TY + 56 * 0.2, 56, "build")
p.raw(logbook(hx - 4, hy - 10, 24, 14, bean_root(6, 4, 0.9) + bean_root(17, 4, 0.9)))
p.caption("A dry bean looked asleep, but with water its root grew down.", w=56, x=2, y=2.5)
say(p, "mira", "Does yeast need more than water?", avoid=[(hx - 6, hy - 12, hx + 22, hy + 6)])

p = pg.panel(1).alt("Three yoghurt pots in a row on the table, each with a tag: A with an empty dish in front, B with a sugar cube in "
                    "front, C with a salt shaker in front. Pia holds the empty jug with both hands; Teo points at the dishes; Mira names "
                    "the pots.")
scene(p, [("pia", "build", "r", 12, 50), ("teo", "point", "r", 28, 48), ("mira", "talk", "l", 80, 46)])
ox = 42
for i, L in enumerate("ABC"):
    x = ox + i * 14
    p.raw(ypot(x, TY + 4, 1.0) + tag(x, TY - 3, L, 1.0))
p.raw(dish(ox, TY + 9, 1.1) + cube(ox + 14, TY + 8.6, 1.1) + shaker(ox + 28, TY + 8.0, 1.2))
hx, hy = hand_at(12, TY + 50 * 0.2, 50, "build")
p.prop("prop-jug", hx - 5, hy - 8, 10)
say(p, "pia", "Same yeast and water in every pot.", 28.0, 24.0, w=32)
say(p, "mira", "A, nothing. B, sugar. C, salt.", 56.0, 48.0, w=30)

p = pg.panel(2).alt("On the table lie one tube with its film lid flat at one end and its free end in the leg of a printed bridge "
                    "(CAD render); the tube's end is open. Pia points at the open end, her hands clear of the parts. A pot of cold "
                    "water stands beside them. Signora Ines points at the film lid, one eyebrow up. Teo beside them.")
scene(p, [("pia", "point", "r", 12, 60), ("teo", "stand", "l", 66, 44), ("ines", "talk", "l", 82, 64)])
kb = img_at(p, "rig-kit.svg", 40, TY + 16, 42)
p.raw(ypot(57, TY + 8, 1.0) + f'<path d="M51.4,{TY - 5:.2f} h11.2 l-0.4,3 h-10.4 Z" fill="#cfe6f7"/>')
say(p, "ines", "Where could the gas get out?", 62.0, 30.0, w=30)
say(p, "pia", "Through the open tube!", *beside(p, "pia", "Through the open tube!", "r", 22, dy=-10), w=22)
say(p, "teo", "Then we can count bubbles!", *beside(p, "teo", "Then we can count bubbles!", "l", 22, dy=10), w=22)

p = pg.panel(3).alt("The sink. Mira, Teo and Pia wash their hands with soap; Signora Ines holds the towel. Coil the snail sits on the "
                    "window ledge, far from the tap.")
p.tint(WALL)
sill = kitchen(p, table=TY, window=True)
p.raw(f'<rect x="0" y="{TY:.2f}" width="{p.w:.2f}" height="{p.h - TY + 2:.2f}" fill="#e7e2d6" stroke="{INK}" stroke-width="0.5"/>')
for who, pose, face, x, h in (("mira", "build", "r", 10, 48), ("teo", "build", "r", 26, 50), ("pia", "build", "l", 44, 44), ("ines", "talk", "l", 66, 62)):
    p.char(who, pose, face, x=x, base=TY + h * 0.22, h=h)
p.raw(sinkfront(6, TY - 2, 40, p.h))
p.coil("idle", x=sill + 4, base=38.0, h=8, face="l")
p.caption("Mira, Teo and Pia wash hands. Coil the snail waits.", w=54, x=2, y=2.5)
say(p, "ines", "Nobody tastes anything.", avoid=[(0, TY - 20, 50, p.h)])
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=168, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
T6 = H6 - 16
p = pg.panel(0).alt("The pots stand ready in the washing-up bowl (CAD render): pairs A and B, each yeast pot touching its water pot, "
                    "flat film lids, open tubes into the water pots. Pia reaches for the timer; Teo holds up a hand like a stop sign. "
                    + INES + " No bubbles.")
scene(p, [("teo", "point", "r", 10, 50), ("pia", "build", "l", 66, 46), ("ines", "stand", "l", 81, 54)], table=T6, window=False)
fr, _ = rig(p, 38, T6 + 12, 46)
p.raw(timer(56, T6 + 6, 3.4, 0))
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "teo", "Wait! Guess first!", avoid=AV)
say(p, "pia", "Fists together!", avoid=AV)

p = pg.panel(1).alt("Three fists together over the table, each on its own child's arm: Mira, Teo and Pia lean in. Signora Ines asks, "
                    "hands in her pockets. Teo has a fizzy-drink glass in a small thought bubble.")
scene(p, [("ines", "ask", "r", 9, 56), ("mira", "build", "r", 27, 46), ("pia", "build", "l", 40, 44), ("teo", "build", "l", 53, 48)], table=T6, window=False)
p.raw(f'<circle cx="76" cy="14" r="7" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/><circle cx="70" cy="24" r="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<circle cx="67" cy="28.4" r="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M73,10 h6 l-0.8,9 h-4.4 Z" fill="#d9eef8" stroke="{INK}" stroke-width="0.4"/>'
      + "".join(f'<circle cx="{75 + (i % 2):.2f}" cy="{17 - i * 2:.2f}" r="0.5" fill="#ffffff" stroke="{SKY}" stroke-width="0.25"/>' for i in range(3)))
say(p, "ines", "Which tube makes more bubbles?", *beside(p, "ines", "Which tube makes more bubbles?", "r", 30, dy=-30), w=30)
say(p, "teo", "My guess: pot B. Fizzy drinks are sweet.", *beside(p, "teo", "My guess: pot B. Fizzy drinks are sweet.", "r", 22, dy=6), w=22)

p = pg.panel(2).alt("Mira talks, frowning, thinking of sticky sugar water. Pia shrugs and points at the one jug that fills "
                    "all the pots.")
scene(p, [("mira", "talk", "r", 14, 50), ("pia", "point", "l", 56, 46)], table=T6, window=False)
p.prop("prop-jug", 30, T6 - 6, 10)
say(p, "mira", "My guess: pot A. Sugar makes water sticky.", 26.0, 14.0, w=34)
say(p, "pia", "My guess: the same. All get warm water.", *beside(p, "pia", "My guess: the same. All get warm water.", "r", 24, dy=0), w=24)

p = pg.panel(3).alt("The three children each hold up a guess card: Teo the card with B and a sugar cube, Mira the card with A and an "
                    "empty dish, Pia the card with an equals sign between A and B. Behind them the pots in the bowl, all alike, film "
                    "lids flat. Signora Ines beside them.")
scene(p, [("teo", "build", "r", 12, 50), ("mira", "build", "r", 32, 48), ("pia", "build", "l", 54, 46), ("ines", "stand", "l", 82, 54)],
      table=T6, window=False)
AV = []
for who, x, hgt, L in (("teo", 12, 50, "B"), ("mira", 32, 48, "A"), ("pia", 54, 46, "same")):
    cx, cy = hand_at(x, T6 + hgt * 0.2, hgt, "build")
    p.raw(gcard(cx - 6.5, cy - 4, L))
    AV.append((cx - 7.5, cy - 5, cx + 7.5, cy + 6))
p.caption("Your turn! Guess first, then turn the page.", w=58, x=2, y=2.5)
say(p, "mira", "Guess-then-Go!", avoid=AV, widths=(34, 38))
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The Kitchen Lab. The pots in the washing-up bowl (CAD render); the same few bubbles rise at the end of every "
                    "tube. Pia throws up her hands. Mira writes in her Logbook. The timer's hand stands at 8 minutes. " + INES)
scene(p, [("pia", "surprised", "r", 12, 52), ("mira", "write", "l", 72, 48), ("ines", "stand", "l", 81, 58)])
fr, _ = rig(p, 42, TY + 10, 46, bubbles={"A": 2, "B": 2})
p.raw(timer(60, TY - 2, 4.0, 8))
p.caption("The first count, at 8 minutes.", w=40, x=2, y=2.5)
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "pia", "No difference! Every tube bubbles.", 34.0, 28.0, w=32)
say(p, "mira", "Even pot A, with nothing in it!", 58.0, 56.0, w=30)

p = pg.panel(1).alt("Pia is about to lift the pots away; Signora Ines asks, hands in her pockets. Mira points at the timer. Teo waits, "
                    "chin on his hand.")
scene(p, [("pia", "build", "r", 14, 50), ("mira", "point", "r", 34, 46), ("ines", "ask", "l", 84, 60)])
p.char("teo", "think", "l", x=62, base=TY + 10, h=44)
p.raw(timer(46, TY - 4, 4.0, 9))
say(p, "ines", "What would a patient scientist do?", avoid=[(40, TY - 10, 52, TY + 2)])
say(p, "mira", "Wait. Then count again.", avoid=[(40, TY - 10, 52, TY + 2)])

p = pg.panel(2).alt("The timer's hand stands at 20 minutes. Close view of the pots (CAD render): a stream of bubbles at tube B's end; "
                    "the end of tube A is still. The film lid on pot B is a little swollen. Teo looks through the Looker, amazed; "
                    "Signora Ines within reach.")
scene(p, [("teo", "surprised", "r", 12, 54), ("ines", "stand", "l", 81, 58)], window=False)
fr, _ = rig(p, 48, TY + 14, 56, name="rig-ab-swollen.svg", bubbles={"B": 6})
p.raw(timer(76, 30, 4.4, 20))
p.caption("At 20 minutes...", w=34, x=2, y=2.5)
p.fx("Blip! Blip! Blip!", 52, 18, size=5.0, rot=-6)
say(p, "teo", "Look! Pot B keeps bubbling!", avoid=[(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3]), (40, 8, 72, 24)])

p = pg.panel(3).alt("Mira shows two columns of her table: first count alike, second count different, the numbers hidden by her hand. "
                    "Pia holds her palm near the outside of pot A, which is still. Teo nods.")
scene(p, [("mira", "build", "r", 12, 52), ("pia", "point", "r", 34, 46), ("teo", "stand", "l", 58, 46)])
hx, hy = hand_at(14, TY + 52 * 0.2, 52, "build")
inner = "".join(f'<path d="M2,{3 + 3 * i} h20" stroke="{MIST}" stroke-width="0.3"/>' for i in range(4))
p.raw(logbook(hx - 4, hy - 10, 24, 14, inner) + f'<rect x="{hx + 8:.2f}" y="{hy - 8:.2f}" width="8" height="9" rx="3" fill="#e9b98f" stroke="{INK}" stroke-width="0.4"/>')
p.raw(ypot(46, TY + 6, 1.0) + tag(46, TY - 1, "A", 1.0))
say(p, "pia", "So why did pot A bubble before?", 58.0, 20.0, w=34)
say(p, "mira", "Warm air! It swelled and left.", 26.0, 46.0, w=30)
say(p, "teo", "Now pot A is quiet.", *beside(p, "teo", "Now pot A is quiet.", "r", 22, dy=-2), w=22)
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 12 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("Mira's Logbook open on her guess, a drawn tag A; her rubber hovers over it and stops. Signora Ines beside her.")
scene(p, [("mira", "write", "r", 22, 60), ("ines", "ask", "l", 80, 62)])
hx, hy = hand_at(22, TY + 60 * 0.2, 60, "write")
p.raw(logbook(hx + 2, hy - 6, 26, 15, tag(7.0, 7, "A", 1.0)))
p.raw(f'<rect x="{hx + 16:.2f}" y="{hy - 16:.2f}" width="7" height="4" rx="1" fill="#f7c6d0" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M{hx + 19:.2f},{hy - 11:.2f} v3" stroke="{INK}" stroke-width="0.4" stroke-dasharray="0.8 0.6"/>')
say(p, "ines", "What did that guess teach you?", avoid=[(hx, hy - 18, hx + 30, hy + 12)])
say(p, "mira", "I guessed A. Sugar did not stop yeast.", avoid=[(hx, hy - 18, hx + 30, hy + 12)])

p = pg.panel(1).alt("The sink. Signora Ines has lifted the film lids and pours a pot away under running water. Teo explains with wide "
                    "arms; Pia holds the salt shaker; Mira washes her hands.")
p.tint(WALL)
kitchen(p, table=TY, window=False)
p.raw(f'<rect x="0" y="{TY:.2f}" width="{p.w:.2f}" height="{p.h - TY + 2:.2f}" fill="#e7e2d6" stroke="{INK}" stroke-width="0.5"/>')
for who, pose, face, x, h in (("teo", "cheer", "r", 10, 52), ("pia", "build", "r", 28, 46), ("mira", "build", "l", 50, 46), ("ines", "talk", "l", 76, 64)):
    p.char(who, pose, face, x=x, base=TY + h * 0.22, h=h)
p.raw(sinkfront(40, TY - 2, 40, p.h))
ix, iy = hand_at(76, TY + 64 * 0.22, 64, "talk-l")
p.raw(f'<g transform="translate(66.0,{TY - 1:.2f}) rotate(-50)">{ypot(0, 0, 0.7)}</g>')
px_, py_ = hand_at(28, TY + 46 * 0.22, 46, "build")
p.raw(shaker(px_, py_ - 2, 1.6))
say(p, "teo", "Yeast is alive! It feeds on sugar.", avoid=[(36, TY - 22, 89, p.h)])
say(p, "pia", "Yeast can't use salt as food.", avoid=[(36, TY - 22, 89, p.h)])

p = pg.panel(2).alt("Signora Rosa's kitchen. Her own clean jug with foam standing high in it; beside it her opened last packet and an "
                    "empty sugar spoon. The wall clock has a small arc arrow: some time has passed. She points at the foam. The card "
                    "with the smudge lies in front. The children watch, hands behind their backs; Luca claps. No oven in the picture.")
p.tint("#f6e7d2")
table_top(p, TY)
for who, pose, face, x, h in (("rosa", "cheer", "r", 14, 76), ("mira", "stand", "l", 60, 44), ("teo", "stand", "l", 70, 46), ("pia", "stand", "l", 80, 42)):
    p.char(who, pose, face, x=x, base=TY + h * 0.2, h=h)
p.char("luca", "stand", "l", x=48, base=TY + 6, h=32)
p.raw(f'<path d="M30,{TY + 6:.2f} h12 l-1,-14 h-10 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M31,{TY - 8:.2f} Q36,{TY - 20:.2f} 41,{TY - 8:.2f} Z" fill="#f7efd9" stroke="{INK}" stroke-width="0.5"/>'
      + "".join(f'<circle cx="{33 + i * 2.2:.2f}" cy="{TY - 10 - (i % 2) * 2:.2f}" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.25"/>' for i in range(4))
      + packet(46, TY + 2, 0.9, rot=-10, opened=True)
      + f'<path d="M22,{TY + 9:.2f} q4,-1 6,0" stroke="{INK}" stroke-width="0.6" fill="none"/><ellipse cx="21" cy="{TY + 9:.2f}" rx="2.2" ry="1" fill="#e6e6e6" stroke="{INK}" stroke-width="0.4"/>'
      + card(26, TY + 12, 0.8, rot=-6))
p.raw(f'<circle cx="62" cy="20" r="7" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/><path d="M62,20 v-5 M62,20 l3.4,2" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M57,11 A9.5,9.5 0 0 1 70,13" fill="none" stroke="{CORAL}" stroke-width="0.7"/><path d="M70,13 l-2.6,-0.2 l1.2,2.2 Z" fill="{CORAL}"/>')
p.caption("Pot B kept bubbling, so the smudge means sugar.", w=52, x=2, y=2.5)
say(p, "rosa", "It's foaming! Now, bread for Luca!", avoid=[(28, TY - 22, 50, TY + 22), (54, 12, 72, 28)])

p = pg.panel(3).alt("Signora Rosa's hall, flat floor. Teo stands still, one hand flat on his chest, puzzled. Mira and Pia lean in to "
                    "listen. Coil, last as always, antennae in an exclamation mark.")
p.tint("#efe4cf")
p.raw(f'<rect x="0" y="{TY + 8:.2f}" width="{p.w:.2f}" height="{p.h - TY:.2f}" fill="#c9b48f" stroke="{INK}" stroke-width="0.5"/>')
for who, pose, face, x, h in (("teo", "think", "r", 24, 60), ("mira", "stand", "l", 56, 50), ("pia", "stand", "l", 72, 46)):
    p.char(who, pose, face, x=x, base=TY + 8 + h * 0.2, h=h)
p.coil("surprised", x=84, base=TY + 16, h=8, face="l")
p.caption("Teo puts a hand on his chest.", w=40, x=2, y=2.5)
say(p, "teo", "Something is thumping in here.")
say(p, "pia", "Can we hear it?")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    PAGE[0] = "cover"
    p = pg.panel(0).alt("The Kitchen Lab table. In the washing-up bowl (CAD render), two pairs of pots: yeast pots A and B with flat "
                        "film lids, each touching a water pot with the same letter; a tube runs up from each yeast pot through a "
                        "bridge's leg and down into its water pot. A big question mark between the two water pots. Mira, Teo and Pia "
                        "lean in, hands off the pots; Coil on the table; Signora Ines within reach behind them. No bubbles, no foam.")
    kitchen(p, table=96.0)
    for who, pose, face, x, h in (("mira", "stand", "r", 18, 72), ("teo", "look", "r", 42, 70), ("ines", "stand", "l", 146, 86), ("pia", "cheer", "l", 166, 66)):
        p.char(who, pose, face, x=x, base=96 + h * 0.2, h=h)
    table_top(p, 96.0)
    fr, P = rig(p, 94, 129, 96)
    a, b = P("tag_w_A"), P("tag_w_B")
    p.raw(T((a[0] + b[0]) / 2 + 2, fr[1] + 2, "?", size=16.0, colour=PLUM))
    p.coil("question", x=134, base=120, h=10, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def two_pots_mark(cx, cy, s=1.0):
    """the worked example: two pots; one with a sugar cube beside it and many bubbles, one with hardly any"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    for x, many in ((-5, False), (5, True)):
        o += f'<path d="M{x - 3.4},-1 L{x + 3.4},-1 L{x + 2.6},8 L{x - 2.6},8 Z" fill="#cfe6f7" stroke="{INK}" stroke-width="0.5"/>'
        o += f'<path d="M{x},-6 V5" stroke="{INK}" stroke-width="1.3"/><path d="M{x},-6 V5" stroke="#ececE4" stroke-width="0.7"/>'
        for k in range(5 if many else 1):
            o += f'<circle cx="{x + (0.9 if k % 2 else -0.8)}" cy="{3.4 - 1.6 * k}" r="0.6" fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>'
    o += cube(9.6, -4, 0.9)
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=62, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 28 is marked; Mira holds her pencil at "
                                                        "circle 29, where two pots are drawn, one with many bubbles and a sugar cube "
                                                        "beside it, one with hardly any; the dotted trail to circle 30 is half "
                                                        "coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(two_pots_mark(37.4, 17.6, 0.5))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="17" cy="16" r="12" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + two_pots_mark(16.0, 14.0, 1.05) + T(4, 5.0, "29", size=TXT)
            + f'<path d="M29.5,15 Q34,8 40,14" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "30", size=TXT))
    t = ("Worked example for circle 29: a dashed circle with two pots; one has many bubbles and a sugar cube beside it, one has "
         "hardly any. The trail to circle 30 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title, w=42.0, h=14.0, x0=0.0):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} 0 {w} {h}" width="18mm" height="{18 * h / w:.1f}mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-bread.svg", bread_slice(21, 8.6, 0.9), "A slice of bread full of small holes.", w=18.0, x0=12.0)
    tile("life-pizza.svg", f'<path d="M8,12 h26 l-2,-4 h-22 Z" fill="#e6e0d2"/><path d="M9,8.4 Q21,0 33,8.4 Z" fill="{DOUGH}"/>'
         f'<path d="M8,9 Q21,1.6 34,9 l1.4,2.4 Q21,4.6 6.6,11.4 Z" fill="#f2d4d4"/>', "A bowl of pizza dough risen under a cloth.", w=32.0, x0=5.0)
    tile("life-cheese.svg", f'<path d="M10,12 L34,12 L34,5 L10,2 Z" fill="#f4d35e"/>'
         + "".join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r * 0.8:.2f}" fill="#e0b93c"/>' for a, b, r in ((15, 6, 1.4), (22, 8.6, 1.2), (28, 6.4, 1.6), (31, 10, 0.8))),
         "A piece of cheese with holes.", w=28.0, x0=8.0)
    tile("life-fizzy.svg", f'<path d="M16,1.6 h10 l-1.2,11.2 h-7.6 Z" fill="#e3f2fb"/>'
         + "".join(f'<circle cx="{19 + (i % 3) * 2:.1f}" cy="{11 - i * 1.4:.1f}" r="0.5" fill="#ffffff" stroke="{SKY}" stroke-width="0.25"/>' for i in range(7)),
         "A glass of fizzy water with bubbles rising.", w=16.0, x0=13.0)


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-2"], "difficulty 2", 66, 1),
             (["icon-clock"], "session 40 min (6–8), 58 min (9–12), with set-up and clean-up", 3, 9),
             (["icon-print-hours"], "print a day ahead, about 1.9 h, about 62.5 g (model estimates)", 3, 17),
             (["icon-warning"], "grown-up: page 2 first", 108, 1)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: join the dots (activity J)
def loaf_points():
    """a risen loaf: a domed top, sides that bulge a little, a flat bottom (x right, y down)"""
    pts = [(-21.0, 0.0), (21.0, 0.0), (20.0, -10.0)]
    for i in range(1, 6):
        a = math.pi * i / 6
        pts.append((20.0 * math.cos(a), -10.0 - 20.0 * math.sin(a)))
    pts.append((-20.0, -10.0))
    return pts


def activity():
    import activities as A
    A.join_dots(F("activity.svg"), points=loaf_points(), n=20, w=62.0, h=58.0, box=(19, 7, 36, 42), start_corner="left", clockwise=False, label="a risen loaf")


def whos_who(cast):
    import whoswho as WW
    # Luca is drawn on page 12: give the shared who's who a crop for him here (BI-3 only; tools/whoswho.py unchanged)
    WW.CROP.setdefault("luca", ("luca-stand", 100, 64, 44))
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa", "luca"] if c in cast or c == "luca"]
    WW.whoswho(order, F("whoswho.svg"), roles={"ines": "Kitchen Lab keeper", "rosa": "neighbour", "luca": "Rosa's grandson"}, names={"luca": "Luca"}, w=182.0)


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="BI-3")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
