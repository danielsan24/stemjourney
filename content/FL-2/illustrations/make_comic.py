#!/usr/bin/env python3
"""FL-2 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/FL-2/script.md (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (booklet pages 3-5), part 2 = panels 13-20 (pages 9-10). Also the cover picture,
the map panel, the facts and home-kit strips, the map example, the everyday-life tiles and the page-12 activity.
The tube and cap in the story are the CAD renders of make_figs.py (cad-dev-in / -top / -mid / -back, cad-parts):
run make_figs.py first. Answer discipline (pages 3-5): the tube with the cap at the top mark is never shown in the
water; the guess cards are the Guess first! pictures (guess-a/b/c.svg), held by their guessers.

Run: .venv/bin/python content/FL-2/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WATER, WATER_EDGE = "#bcd9f0", "#7fb0d8"
STEEL, STEEL_D = "#dfe3e8", "#9aa3ad"
SKIN = "#b07a52"


# ---------------------------------------------------------------- props (panel mm)
def water_rect(x, y, w, h, op=0.55):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{WATER}" opacity="{op}"/>'
            f'<path d="M{x:.2f},{y:.2f} h{w:.2f}" stroke="{WATER_EDGE}" stroke-width="0.8"/>')


def barrel(x, y, w, h, wl=0.25, cut=True):
    """the courtyard rain barrel (fx-FL-2-1, D64: a round wooden tub with bulging staves, an oval rim and curved hoops),
    with a cut-away window in its front so the water and what is in it show; (x, y) top-left; wl = water level (0 top)"""
    b = 2.6                                                  # bulge of the staves
    body = (f'M{x},{y} Q{x - b},{y + h / 2:.2f} {x},{y + h} Q{x + w / 2:.2f},{y + h + 3:.2f} {x + w},{y + h} '
            f'Q{x + w + b},{y + h / 2:.2f} {x + w},{y} Z')
    o = [f'<path d="{body}" fill="#d9b383" stroke="{INK}" stroke-width="0.8" stroke-linejoin="round"/>']
    for k in range(1, 6):                                    # staves
        sx = x + w * k / 6
        o.append(f'<path d="M{sx:.2f},{y + 1} Q{sx + (sx - x - w / 2) * 0.05:.2f},{y + h / 2:.2f} {sx:.2f},{y + h + 1.5:.2f}" '
                 f'stroke="{WOOD_D}" stroke-width="0.45" fill="none" opacity="0.7"/>')
    ix0, ix1, iy0, iy1 = x + 3.5, x + w - 3.5, y + 3.0, y + h - 3.5   # the cut-away window
    wy = y + h * wl
    o.append(f'<rect x="{ix0:.2f}" y="{iy0:.2f}" width="{ix1 - ix0:.2f}" height="{iy1 - iy0:.2f}" rx="2.5" fill="#efe6d2" '
             f'stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 0.9"/>')
    o.append(f'<rect x="{ix0 + 0.4:.2f}" y="{max(wy, iy0):.2f}" width="{ix1 - ix0 - 0.8:.2f}" height="{iy1 - max(wy, iy0) - 0.4:.2f}" '
             f'rx="2" fill="{WATER}"/>')
    o.append(f'<path d="M{ix0 + 0.4:.2f},{max(wy, iy0):.2f} H{ix1 - 0.4:.2f}" stroke="{WATER_EDGE}" stroke-width="0.8"/>')
    for f in (0.1, 0.9):                                     # hoops, curved round the tub
        hy = y + h * f
        o.append(f'<path d="M{x - (b * 0.4 if f > 0.5 else 0):.2f},{hy:.2f} Q{x + w / 2:.2f},{hy + 2.6:.2f} {x + w},{hy:.2f}" '
                 f'stroke="#5a5f66" stroke-width="1.5" fill="none"/>')
    o.append(f'<ellipse cx="{x + w / 2:.2f}" cy="{y:.2f}" rx="{w / 2:.2f}" ry="2.2" fill="#c69a64" stroke="{INK}" stroke-width="0.7"/>'
             f'<ellipse cx="{x + w / 2:.2f}" cy="{y + 0.3:.2f}" rx="{w / 2 - 1.6:.2f}" ry="1.3" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="0.4"/>')
    return "".join(o), wy


def cork(cx, cy, s=1.0):
    return (f'<rect x="{cx - 3.5 * s:.2f}" y="{cy - 2.4 * s:.2f}" width="{7 * s:.2f}" height="{4.2 * s:.2f}" rx="{1.2 * s:.2f}" '
            f'fill="#c8945a" stroke="{INK}" stroke-width="0.6"/>')


def stone(cx, cy, s=1.0):
    return (f'<path d="M{cx - 5 * s:.2f},{cy:.2f} q1,-4 5,-4.4 q5,0 5,4.4 Z" fill="#9aa0a6" stroke="{INK}" stroke-width="0.6" '
            f'stroke-linejoin="round"/>')


def submarine(cx, cy, s=1.0, crack=False, tilt=0):
    """Teo's sealed toy submarine (no door, no screw): a yellow capsule with a tower and a round window"""
    o = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({tilt}) scale({s:.3f})">',
         f'<rect x="-12" y="-4.5" width="24" height="9" rx="4.5" fill="{SUN}" stroke="{INK}" stroke-width="0.8"/>',
         f'<rect x="-3" y="-8.5" width="6" height="4.4" rx="1" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<path d="M0,-8.5 v-3 h2.5" fill="none" stroke="{INK}" stroke-width="0.7"/>',
         f'<circle cx="-5" cy="0" r="2.1" fill="#dff1fb" stroke="{INK}" stroke-width="0.6"/>',
         f'<circle cx="2" cy="0" r="2.1" fill="#dff1fb" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M12,-2 l3,-2 v8 l-3,-2" fill="{CORAL}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>']
    if crack:
        o.append(f'<path d="M6.5,-4.3 l1.2,2.2 l-1.4,1.6 l1.3,2.4" fill="none" stroke="{INK}" stroke-width="0.55"/>')
    o.append("</g>")
    return "".join(o)


def little_bottle(cx, cy, s=1.0, rot=0):
    """Pia's little empty plastic bottle with its cap on (closed)"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot}) scale({s:.3f})">'
            f'<path d="M-3,-7 h6 v2 q3,1.5 3,4.5 v9 q0,1.5 -1.5,1.5 h-9 q-1.5,0 -1.5,-1.5 v-9 q0,-3 3,-4.5 Z" fill="#e6f4fb" '
            f'stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
            f'<rect x="-2.6" y="-9.6" width="5.2" height="2.8" rx="0.6" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/></g>')
    # fx-FL-2-3 (E r3 #14): the light line across the bottle is gone: it read as a water line, and the bottle is empty


def ruler(x, y, w=16, rot=0):
    ticks = "".join(f'<path d="M{x + 1.5 + 1.6 * k:.2f},{y} v{1.4 if k % 5 else 2.2}" stroke="{INK}" stroke-width="0.3"/>' for k in range(int((w - 3) / 1.6)))
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y}" width="{w}" height="3.6" fill="{SUN}" stroke="{INK}" '
            f'stroke-width="0.5"/>{ticks}</g>')


def rubber_band(cx, cy):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="4" ry="1.8" fill="none" stroke="{CORAL}" stroke-width="0.9"/>'


def sink(x, y, w, h, wl=0.35):
    """the Hum Room sink: a steel basin cut open at the front, filled to wl (0 = top)"""
    wy = y + h * wl
    o = (f'<rect x="{x - 6}" y="{y - 3}" width="{w + 12}" height="4" rx="1" fill="#e9e4d8" stroke="{INK}" stroke-width="0.7"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{STEEL}" stroke="{INK}" stroke-width="0.8"/>'
         f'<rect x="{x + 1.2}" y="{wy:.2f}" width="{w - 2.4}" height="{y + h - wy - 1.2:.2f}" rx="1.5" fill="{WATER}" opacity="0.8"/>'
         f'<path d="M{x + 1.2},{wy:.2f} h{w - 2.4}" stroke="{WATER_EDGE}" stroke-width="0.8"/>')
    return o, wy


def sink_water_front(x, y, w, h, wl):
    """the water drawn again IN FRONT of a tube that is under the water (it reads as 'in the water')"""
    wy = y + h * wl
    return (f'<rect x="{x + 1.2}" y="{wy:.2f}" width="{w - 2.4}" height="{y + h - wy - 1.2:.2f}" fill="{WATER}" opacity="0.45"/>'
            f'<path d="M{x + 1.2},{wy:.2f} h{w - 2.4}" stroke="{WATER_EDGE}" stroke-width="0.8"/>')


def bubbles(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{WATER_EDGE}" stroke-width="0.4"/>' for x, y, r in pts)


def card(path, x, y, w=20, rot=0, letter_note=None):
    """a guess card: the Guess first! picture on white card, held by its guesser"""
    _, cw, ch = nest_svg(F(path), 0, 0, w=w - 3)
    m, _, _ = nest_svg(F(path), x + 1.5, y + 1.5, w=w - 3)
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + (ch + 3) / 2:.2f})"><rect x="{x}" y="{y}" width="{w}" height="{ch + 3:.2f}" '
            f'rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>{m}</g>')


def logbook_open(x, y, w=26, h=16, inner="", rot=-6):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
            f'<rect x="{x - 1.2}" y="{y - 1.2}" width="{w + 2.4}" height="{h + 2.4}" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="{x}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x + w / 2 + 0.4}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'{inner}</g>')


def printer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="30" height="26" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="3" y="3" width="24" height="17" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="10" y="4" width="10" height="2.4" fill="{MIST}"/><path d="M4,19 h22" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="26" cy="23" r="1.1" fill="{LEAF}"/></g>')


def plant(x, y):
    return (f'<path d="M{x - 4},{y} h8 l-1,6 h-6 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x},{y} q-6,-6 -4,-12 M{x},{y} q1,-8 5,-11 M{x},{y} q-1,-5 1,-8" fill="none" stroke="{LEAF}" stroke-width="1.3"/>')


def towel(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
            + "".join(f'<path d="M{x + 1},{y + h * f:.2f} h{w - 2}" stroke="{CORAL}" stroke-width="0.9"/>' for f in (0.25, 0.75)))


def balance(cx, by, tilt=14):
    """fx-FL-2-1 (D8, H27, R87): a small two-pan balance standing on the bench (feet line by), tipped down on the
    heavier side: a stone on the low (left) pan, a cork on the high (right) pan"""
    py = by - 18.0                                   # pivot
    L = 13.0
    dx, dy = L * math.cos(math.radians(tilt)), L * math.sin(math.radians(tilt))
    lx, ly, rx, ry = cx - dx, py + dy, cx + dx, py - dy
    o = [f'<path d="M{cx - 7},{by} h14 l-3,-3 h-8 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>',
         f'<path d="M{cx},{by - 3} V{py}" stroke="{INK}" stroke-width="1.4"/>',
         f'<path d="M{lx:.2f},{ly:.2f} L{rx:.2f},{ry:.2f}" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/>',
         f'<circle cx="{cx}" cy="{py}" r="1.3" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>']
    for (x, y) in ((lx, ly), (rx, ry)):
        o.append(f'<path d="M{x:.2f},{y:.2f} l-4,7 M{x:.2f},{y:.2f} l4,7" stroke="{INK}" stroke-width="0.4"/>'
                 f'<path d="M{x - 5.5:.2f},{y + 7:.2f} h11 q-1,3 -5.5,3 q-4.5,0 -5.5,-3 Z" fill="#dfe3e8" stroke="{INK}" stroke-width="0.6"/>')
    o.append(stone(lx, ly + 7, 0.75) + cork(rx, ry + 5.4, 0.8))
    return "".join(o)


def fish_bottle(x, y, s=1.0, squeeze=True):
    """a closed plastic water bottle with a tiny plastic fish inside (Next Pull)"""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<path d="M-5,-30 h10 v4 q6,3 6,9 v40 q0,3 -3,3 h-16 q-3,0 -3,-3 v-40 q0,-6 6,-9 Z" fill="#e6f4fb" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="-5.5" y="-34" width="11" height="4.6" rx="1" fill="{SKY}" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="-9.6" y="-16" width="19.2" height="38.6" fill="{WATER}" opacity="0.7"/>',
         f'<g transform="translate(0,{10 if squeeze else -8})"><path d="M-4,0 q4,-3.4 8,0 q-4,3.4 -8,0 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>'
         f'<path d="M4,0 l3,-2.2 v4.4 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/></g>']
    if squeeze:
        o.append(f'<path d="M-15,4 l4,0 M-15,8 l4,0 M15,4 l-4,0 M15,8 l-4,0" stroke="{INK}" stroke-width="0.7"/>')
        o.append(f'<path d="M0,2 v8 M-1.6,7.6 L0,10.4 L1.6,7.6" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    o.append("</g>")
    return "".join(o)


def machine(p, name, cx, bottom, h):
    """a CAD render with its bottom at `bottom` (centre x)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    p.img(F(name), cx - w / 2, bottom - hh, h=h)
    return cx - w / 2, bottom - hh, w, hh


# ---------------------------------------------------------------- bubbles: tails that end at the mouth (MC-3 helper)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX, GOAL = [], 0.9, 0.75   # 0.9 face radii, as in every episode; the fix is always placement


def _tip(p, c, x, y, gap=0.8):
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, 2):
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
    for ch in p.chars:
        if ch is not c and any(_seg_hits(x, y, best[1], best[2], hx, hy, hr - 0.3) for hx, hy, hr in ch["faces"]):
            r = 9.0
    return (best[1], best[2]), r


def say(p, who, text, x, y, w=None, lines=None, avoid=(), auto=True, goal=None):
    """Bubble near (x, y) whose tail ends at the mouth; with auto=True the nearest grid position that gives a good
    tail is used, off faces, Pia's hearing aid, earlier bubbles, captions and `avoid` boxes (x0, y0, x1, y1)."""
    GOAL_ = goal or GOAL
    c = [c for c in p.chars if c["who"] == who][-1]
    p.say(who, text, x, y, w=w, lines=lines)
    bw, bh = p.bubbles[-1]["w"], p.bubbles[-1]["h"]
    p.bubbles.pop()
    boxes = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    boxes += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions]
    ears = [(fx + fr * 0.95, fy + 1.0, 3.2) for ch in p.chars if ch["who"] == "pia" for fx, fy, fr in ch["faces"][:1]]
    prev = p.bubbles[-1] if p.bubbles else None
    tails = [((b["cx"], b["cy"]), b["tail_to"]) for b in p.bubbles if b.get("tail_to")]

    def seg_box(a, b, box):
        for i in range(41):
            q = i / 40
            px, py = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
            if box[0] - 0.5 < px < box[2] + 0.5 and box[1] - 0.5 < py < box[3] + 0.5:
                return True
        return False

    def ok(cx, cy):
        x0, y0, x1, y1 = cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2
        if x0 < 1.5 or y0 < 1.5 or x1 > p.w - 1.5 or y1 > p.h - 1.5:
            return False
        for ch in p.chars:
            for fx, fy, fr in ch["faces"]:
                if math.hypot(min(max(fx, x0), x1) - fx, min(max(fy, y0), y1) - fy) < fr + 0.6:
                    return False
        for ex, ey, er in ears:
            if math.hypot(min(max(ex, x0), x1) - ex, min(max(ey, y0), y1) - ey) < er:
                return False
        for a0, b0, a1, b1 in list(boxes) + list(avoid):
            if x0 < a1 + 0.8 and a0 < x1 + 0.8 and y0 < b1 + 0.8 and b0 < y1 + 0.8:
                return False
        if prev is not None and not (cy >= prev["cy"] - 1.0 or cx > prev["cx"] + 4.0):
            return False
        for (a, t) in tails:
            if seg_box(a, t, (x0, y0, x1, y1)) and not (x0 <= a[0] <= x1 and y0 <= a[1] <= y1):
                return False
        return True

    def cross(a, b, c_, d):
        f = lambda p_, q, r_: (q[0] - p_[0]) * (r_[1] - p_[1]) - (q[1] - p_[1]) * (r_[0] - p_[0])
        return f(a, b, c_) * f(a, b, d) < 0 and f(c_, d, a) * f(c_, d, b) < 0

    def tail_clear(cx, cy, t):
        return (not any(seg_box((cx, cy), t, bx) for bx in list(boxes) + list(avoid))
                and not any(cross((cx, cy), t, a, b) for a, b in tails))

    tip, r = _tip(p, c, x, y)
    if auto and not (r <= GOAL_ and ok(x, y) and tip and tail_clear(x, y, tip)):
        best = None
        for gx in range(2, int(p.w) - 1):
            for gy in range(2, int(p.h) - 1):
                d = math.hypot(gx - x, gy - y)
                if best is not None and d >= best[0]:
                    continue
                if not ok(gx, gy):
                    continue
                t2, r2 = _tip(p, c, gx, gy)
                if r2 <= GOAL_ and t2 and tail_clear(gx, gy, t2):
                    best = (d, gx, gy, t2, r2)
        if best is not None:
            _, x, y, tip, r = best
        else:
            print(f"NO PLACE panel {p.page.first + p.i}: {text!r}")
    TAILS.append((f"p{p.page.first + p.i}", who, f"{text}  @({x},{y})", r))
    if tip is None:
        return p.say(who, text, x, y, w=w, lines=lines)
    return p.say(who, text, x, y, w=w, lines=lines, tail_to=tip)


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<5} {who:<5} {r:5.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


def fist(x, y, h):
    """Teo's own closed fist (the talk-r pose's fist, same skin and outline), redrawn in front of a held prop"""
    w, hh = 0.085 * h, 0.07 * h
    return (f'<rect x="{x - w / 2:.2f}" y="{y - hh / 2:.2f}" width="{w:.2f}" height="{hh:.2f}" rx="{hh * 0.42:.2f}" fill="#6f4a33" '
            f'stroke="{INK}" stroke-width="{0.012 * h:.2f}"/>'
            + "".join(f'<path d="M{x - w / 2 + w * f:.2f},{y - hh / 2 + 0.3:.2f} v{hh * 0.35:.2f}" stroke="{INK}" stroke-width="{0.006 * h:.2f}"/>'
                      for f in (0.33, 0.66)))


def hands(x, base, h, pose="build"):
    """where a character's hands are in the asset symbol (measured on the contact sheet), panel mm"""
    if pose == "build":
        return x, base - 0.33 * h
    if pose == "point-r":
        return x + 0.42 * h, base - 0.37 * h
    if pose == "point-l":
        return x - 0.42 * h, base - 0.37 * h
    if pose == "talk-r":
        return x + 0.2 * h, base - 0.5 * h
    if pose == "hold-teo":      # teo-talk-r: the raised fist at his side (fx-FL-2-2, measured on the contact sheet)
        return x + 0.158 * h, base - 0.38 * h
    if pose == "hold-ines":     # ines-talk-r: the raised hand at her side
        return x + 0.204 * h, base - 0.55 * h
    if pose == "talk-l":
        return x - 0.2 * h, base - 0.5 * h
    return x, base - 0.35 * h


# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ----------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("street", pan=0.55).alt(
    "The courtyard of Spindle Street. Teo, Pia and Mira stand round the big wooden rain barrel; Signora Ines watches "
    "from the doorway behind them. A cork floats on top of the water next to Pia's pointing hand; a stone lies on the "
    "bottom, seen through the cut-away barrel. Teo stands on tiptoe in his coral boots.")
p.char("ines", "stand", "r", x=22, base=104, h=60)
p.char("mira", "stand", "r", x=46, base=108, h=72)
b, wy = barrel(26, 80, 40, 44, wl=0.18)
p.raw(b + stone(52, 120.4))
p.char("teo", "point", "r", x=14, base=128, h=66)
p.char("pia", "point", "l", x=78, base=127, h=70)
p.raw(cork(56, wy - 0.4, 1.15))      # fx-FL-2-2 (R r2 #19): the cork floats by Pia's pointing hand, in front
p.caption("Teo, Pia and Mira at the rain barrel.", w=52)
say(p, "pia", "A cork floats. A stone sinks.", x=70, y=36, w=30, avoid=[(48, 80, 64, 96)])

p = pg.panel(1).bg("street", pan=0.6, zoom=1.9, dy=30).alt(
    "Close-up into the barrel. Teo's small toy submarine lies on the bottom next to the stone. A small thought "
    "picture shows it yesterday, halfway down the water. Teo points down, upset.")
b, wy = barrel(6, 54, 60, 74, wl=0.06)
p.raw(b + stone(46, 126) + submarine(24, 122, 1.0))
p.raw(f'<circle cx="38" cy="78" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.4 1"/>'
      f'<rect x="27" y="72" width="22" height="16" fill="{WATER}" opacity="0.8"/>' + submarine(38, 80, 0.55)
      + f'<circle cx="30" cy="95" r="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1 0.7"/>'
      f'<circle cx="27" cy="100" r="1.0" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
p.char("teo", "point", "l", x=74, base=150, h=86)
say(p, "teo", "Yesterday it hovered in the middle.", x=34, y=14, w=44)
say(p, "teo", "Today it is on the bottom. It broke!", x=40, y=36, w=40, avoid=[(24, 64, 52, 92)])

p = pg.panel(2).bg("street", pan=0.2, zoom=1.3).alt(
    "Signora Ines stands at the rain barrel and lifts the dripping submarine out of the water; she holds it out to "
    "Teo, who points at it from beside the barrel: it has no door, no screw, no opening. Mira looks at it closely. "
    "No child reaches into the barrel.")
p.char("ines", "talk", "r", x=16, base=130, h=82)
hx, hy = hands(16, 130, 82, "hold-ines")
b, wy = barrel(22, 100, 28, 32, wl=0.2)
p.raw(b)
p.raw(submarine(hx + 4, hy - 1, 0.75) + f'<path d="M{hx - 1},{hy + 3} v3 M{hx + 7},{hy + 3} v4 M{hx + 3},{hy + 4} v3" '
      f'stroke="{WATER_EDGE}" stroke-width="0.8" stroke-linecap="round"/>')
p.char("teo", "point", "l", x=58, base=132, h=54)
p.char("mira", "think", "l", x=80, base=130, h=64)
p.caption("Ines lifts the submarine out.", w=44)
say(p, "teo", "It is sealed. Nobody can open it.", x=36, y=30, w=36)
say(p, "mira", "It got too heavy.", x=72, y=26, w=26)

BOT_X, BOT_Y = 21.5, 115.5
p = pg.panel(3).bg("street", pan=0.75, zoom=1.2).alt(
    "Pia puts a ruler and a rubber band from her dungaree pockets on the edge of the barrel; a little empty plastic "
    "bottle with its cap on sticks out of her dungaree pocket. Mira raises an eyebrow; Teo hugs the submarine.")
b, wy = barrel(30, 96, 34, 40, wl=0.2)
p.raw(b + ruler(31, 92, 14, -4) + rubber_band(48, 94))
p.char("pia", "point", "r", x=16, base=130, h=74)
# fx-FL-2-3 (D r3 #6): the little bottle (the page-10 drawing, palm-sized) sticking out of her dungaree pocket
p.raw(little_bottle(BOT_X, BOT_Y, 0.75)
      + f'<rect x="{BOT_X - 4.9:.2f}" y="{BOT_Y + 0.6:.2f}" width="9.8" height="7.6" rx="1.3" fill="#2e8b57" '
        f'stroke="{INK}" stroke-width="0.55"/>')
p.char("teo", "build", None, x=78, base=130, h=60)
hx, hy = hands(78, 130, 60)
p.raw(submarine(hx, hy - 3, 0.6))
p.caption("Pia's pockets: a ruler, a band, a little bottle.", w=70)
say(p, "pia", "Just in case!", x=40, y=40)
say(p, "teo", "Can it hover again?", x=66, y=56, w=30, avoid=[(50, 74, 66, 98)])
pg.save(F("comic-1.svg"))
pg1 = pg

# page 4: panels 5-8 ----------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.95).alt(
    "The Hum Room. Signora Ines stands at the printer, which has just finished a tube, a cap and two pods. Coil sits in "
    "the plant pot by the window. The three children carry the submarine in.")
p.raw(printer(44, 64, 1.1))
p.char("ines", "talk", "l", x=74, base=126, h=100)
p.char("teo", "build", None, x=14, base=128, h=58)
hx, hy = hands(14, 128, 58)
p.raw(submarine(hx, hy - 3, 0.55))
p.char("pia", "stand", "r", x=34, base=128, h=56)
p.coil("idle", x=58, base=126, h=8)
p.caption("The Hum Room. Ines and Coil the snail wait.", w=60)
say(p, "ines", "Is it only the weight that decides?", x=40, y=38, w=34)

p = pg.panel(1).bg("humroom", pan=0.35, zoom=1.5).alt(
    "Mira at the bench beside a small balance: a stone on one pan, a cork on the other; the beam is tipped down on the "
    "stone's side, the heavier side. Teo and Pia listen.")
p.char("mira", "talk", "r", x=24, base=158, h=110)
p.char("teo", "think", "l", x=74, base=130, h=60)
p.char("pia", "think", "l", x=88, base=132, h=56)
p.raw(f'<rect x="34" y="125" width="44" height="3" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>' + balance(56, 125))
say(p, "mira", "A balance goes down on the heavier side.", x=40, y=16, w=44)

p = pg.panel(2).bg("bench").alt(
    "On the bench: two pods, and the tube with the cap on, drawn twice: first the cap pushed in, then the same cap slid "
    "out, so the tube is longer; a two-headed arrow beside it shows the cap slides both ways. No water in this panel.")
_, wi, hi = nest_svg(F("cad-dev-in.svg"), 0, 0, w=13)
_, wt, ht = nest_svg(F("cad-dev-top.svg"), 0, 0, w=13)
BY = 78
p.img(F("cad-dev-in.svg"), 26, BY - hi, w=13)
p.img(F("cad-dev-top.svg"), 50, BY - ht, w=13)
ax = 66.5
p.raw(f'<path d="M{ax},{BY - hi + 2:.1f} V{BY - ht + 0.5:.1f}" stroke="{INK}" stroke-width="0.9"/>'
      f'<path d="M{ax - 2},{BY - hi:.1f} L{ax},{BY - hi + 3.4:.1f} L{ax + 2},{BY - hi:.1f} M{ax - 2},{BY - ht + 2.9:.1f} '
      f'L{ax},{BY - ht - 0.5:.1f} L{ax + 2},{BY - ht + 2.9:.1f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linejoin="round"/>'
      f'<path d="M41,{BY - 12} h6 M44.6,{BY - 14} L47,{BY - 12} L44.6,{BY - 10}" fill="none" stroke="{INK}" stroke-width="0.8"/>'
      + "".join(f'<rect x="{x}" y="{BY - 8.5}" width="8" height="8.5" rx="0.8" fill="{PLUM}" stroke="{INK}" stroke-width="0.6"/>' for x in (6, 15)))
x0, y0, w0, h0 = 4, BY - ht - 3, 66, ht + 3
p.char("pia", "talk", "l", x=80, base=150, h=80)
p.char("mira", "stand", "r", x=14, base=150, h=66)
p.caption("Ines prints a tube, a cap and two pods.", w=46)
say(p, "pia", "The cap slides. The tube gets longer!", x=46, y=90, w=34, avoid=[(x0 - 2, y0 - 4, x0 + w0 + 2, y0 + h0)])
say(p, "mira", "Fair test: same pods, only the cap moves.", x=44, y=115, w=36, avoid=[(x0 - 2, y0 - 4, x0 + w0 + 2, y0 + h0)])

p = pg.panel(3).bg("humroom", pan=0.6, zoom=1.2).alt(
    "The Hum Room sink, filled. Teo has let go of the tube with the cap pushed fully in: it lies on the bottom of the "
    "sink. Bubbles rise. Coil's antennae make an exclamation mark.")
SX, SY, SW, SH, WL = 14, 70, 60, 50, 0.22
s_, wy = sink(SX, SY, SW, SH, WL)
p.raw(s_)
x0, y0, w0, h0 = machine(p, "cad-dev-in.svg", 44, SY + SH - 1.4, 24)
p.raw(sink_water_front(SX, SY, SW, SH, WL) + bubbles([(50, 92, 1.2), (53, 85, 0.9), (48, 80, 0.7)]))
p.char("teo", "surprised", "l", x=80, base=130, h=62)
p.coil("surprised", x=8, base=68, h=8)
p.fx("Plop!", 22, 64, size=8)
say(p, "teo", "Cap in: it sinks, like the submarine!", x=46, y=22, w=40)
pg.save(F("comic-2.svg"))
pg2 = pg

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) -------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9)
p = pg.panel(0).bg("humroom", pan=0.55, zoom=1.6).alt(
    "Same room. Pia holds the tube, cap still pushed in, above the bench, not the water. Signora Ines points at the top "
    "mark on the tube with a pencil. Teo raises a fist.")
p.char("pia", "point", "r", x=13.5, base=80, h=56)
hx, hy = hands(13.5, 80, 56, "point-r")
mx0, my0, mw0, mh0 = machine(p, "cad-dev-in.svg", hx + 2, hy + 9, 17)
p.char("ines", "ask", "l", x=60, base=82, h=70)
p.char("teo", "cheer", "l", x=82, base=77.5, h=42)
TUBE_BOX = [(mx0 - 1.5, my0 - 1.5, mx0 + mw0 + 1.5, my0 + mh0 + 1.5)]   # fx-FL-2-4 (D r4 #4): no bubble or tail over the tube
say(p, "ines", "Now the cap goes to the top mark.", x=34, y=10, w=40, avoid=TUBE_BOX)
say(p, "ines", "What will the tube do?", x=78, y=24, w=18, avoid=TUBE_BOX, goal=0.9)
say(p, "teo", "Guess-then-Go!", x=68, y=66.5, avoid=TUBE_BOX)

p = pg.panel(1).bg("humroom", pan=0.15, zoom=1.6).alt(
    "Pia holds up card A in her own hand: a drawing of the tube at the top of the water. She grins.")
p.char("pia", "point", "r", x=26, base=80, h=60)
hx, hy = hands(26, 80, 60, "point-r")
p.raw(card("guess-a.svg", hx - 4, hy - 30, 18))
say(p, "pia", "My guess: it floats. Long boats float!", x=28, y=12, w=40)

p = pg.panel(2).bg("humroom", pan=0.7, zoom=1.6).alt(
    "Teo holds up card B in his own hand: a drawing of the tube in the middle of the water. Mira writes in her open "
    "yellow Logbook; her page shows the C picture, no words.")
p.char("teo", "point", "r", x=14, base=80, h=50)
hx, hy = hands(14, 80, 50, "point-r")
p.raw(card("guess-b.svg", hx - 6, hy - 22, 13))
p.char("mira", "write", "l", x=78, base=80, h=50)
mx, my = 78, 80 - 0.33 * 50
m_, _, _ = nest_svg(F("guess-c.svg"), mx - 9.2, my - 7, w=7.5)
p.raw(logbook_open(mx - 14, my - 9, 26, 16, inner=m_, rot=0))
say(p, "teo", "My guess: it hovers, like my submarine did!", x=24, y=14, w=40)
say(p, "mira", "My guess: it sinks again.", x=64, y=30, w=29)
say(p, "mira", "Same pods, same weight.", x=52, y=56, w=32)

p = pg.panel(3).bg("bench", zoom=1.0).alt(
    "Pia and Mira cheer. Teo holds the tube, cap still pushed in, at chest height beside him in his raised hand, out "
    "of the water; his face, his Looker and his boots show. Coil watches, antennae waiting.")
p.char("pia", "cheer", "r", x=14, base=78, h=50)
_, tw5, th5 = nest_svg(F("cad-dev-in.svg"), 0, 0, h=15)
hx, hy = hands(42, 80, 46, "hold-teo")
p.char("teo", "talk", "r", x=42, base=80, h=46)
p.img(F("cad-dev-in.svg"), hx - tw5 / 2 + 1.4, hy - th5 + 3, h=15)
p.raw(fist(hx + 0.3, hy, 46))
p.char("mira", "cheer", "l", x=76, base=78, h=50)
p.coil("wait", x=84, base=71, h=7, face="l")
p.fx("Tap!", 50, 34, size=8)
p.caption("Your turn!", x=60, y=4)
say(p, "teo", "Go!", x=18, y=14, avoid=[(42, 26, 64, 38)])
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2 (pages 9-10)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.6, zoom=1.2).alt(
    "The Hum Room sink. Pia has just let go of the tube with the cap at the top mark; it has come up and floats "
    "upright, the cap above the water. Water splashes. Teo jumps in his boots; Mira's pencil stops.")
s_, wy = sink(SX, SY, SW, SH, WL)
p.raw(s_)
_, dw, dh = nest_svg(F("cad-dev-top.svg"), 0, 0, h=30)
p.img(F("cad-dev-top.svg"), 40 - dw / 2, wy - dh * 0.10, h=30)
p.raw(sink_water_front(SX, SY, SW, SH, WL)
      + f'<path d="M30,{wy - 2:.1f} q-3,-4 -6,-2 M50,{wy - 2:.1f} q3,-4 6,-2 M36,{wy - 3:.1f} l-1,-4 M44,{wy - 3:.1f} l1,-4" '
      f'fill="none" stroke="{WATER_EDGE}" stroke-width="0.8" stroke-linecap="round"/>')
p.char("pia", "point", "l", x=80, base=132, h=64)
p.char("teo", "cheer", "r", x=8, base=134, h=56)       # fx-FL-2-2 (D r2 #39): standing on the floor
p.fx("Bloop!", 48, 100, size=8)
say(p, "teo", "It floats!", x=30, y=14)
say(p, "pia", "Same pods. Longer tube.", x=64, y=34, w=30)

p = pg.panel(1).bg("humroom", pan=0.3, zoom=1.5).alt(
    "Mira at the bench with her Logbook open: on the left page her guess, the tube on the bottom (sinks), on the right "
    "page what it did, the tube at the top (floats). She keeps both. Signora Ines beside her.")
p.char("mira", "worry", "r", x=26, base=160, h=112)
p.char("ines", "stand", "l", x=74, base=150, h=112)
gc, _, _ = nest_svg(F("guess-c.svg"), 6.5, 111, w=9)
ga, _, _ = nest_svg(F("guess-a.svg"), 18.5, 111, w=9)
p.raw(logbook_open(5, 109.5, 24, 15, inner=gc + ga, rot=0))
BOOK = [(3, 107, 31, 127)]
say(p, "ines", "What did it teach you?", x=60, y=14, w=34)
say(p, "mira", "The same weight can still float.", x=28, y=26, w=34, avoid=BOOK)
say(p, "mira", "I keep my wrong guess too.", x=42, y=46, w=30, avoid=BOOK)

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.2).alt(
    "Teo and Pia side by side at the sink, looking at the floating tube. Teo points at it and turns to the reader.")
s_, wy = sink(SX, SY, SW, SH, WL)
p.raw(s_)
p.img(F("cad-dev-top.svg"), 50 - dw / 2, wy - dh * 0.10, h=30)
p.raw(sink_water_front(SX, SY, SW, SH, WL))
p.char("teo", "point", "r", x=8, base=134, h=56)
p.char("pia", "think", "l", x=82, base=134, h=60)
say(p, "pia", "Why does it float now?", x=40, y=14, w=34)
say(p, "teo", "Tell us your idea first!", x=58, y=34, w=34)

p = pg.panel(3).bg("humroom", pan=0.45, zoom=1.2).alt(
    "Mira has set the cap edge at a mark in the middle of the scale; she points at the tube. Let go, it drifts "
    "very slowly, halfway down the water. Teo watches through the Looker. Coil's antennae wait.")
s_, wy = sink(SX, SY, SW, SH, 0.12)
p.raw(s_)
_, mw, mh = nest_svg(F("cad-dev-mid.svg"), 0, 0, h=26)
p.img(F("cad-dev-mid.svg"), 44 - mw / 2, SY + 14, h=26)
p.raw(sink_water_front(SX, SY, SW, SH, 0.12) + f'<path d="M58,{SY + 20} v6 M56.6,{SY + 24.6} L58,{SY + 27} L59.4,{SY + 24.6}" fill="none" stroke="{MIST}" stroke-width="0.6"/>'
      f'<path d="M30,{SY + 30} v-6 M28.6,{SY + 25.4} L30,{SY + 23} L31.4,{SY + 25.4}" fill="none" stroke="{MIST}" stroke-width="0.6"/>')
p.char("teo", "look", "l", x=82, base=134, h=62)
p.char("mira", "point", "r", x=10, base=134, h=60)
p.coil("wait", x=70, base=68, h=7, face="l")
p.caption("Mira tries a mark in the middle.", w=48)
say(p, "teo", "Nearly hover! But it never stays still.", x=56, y=36, w=36)
pg.save(F("comic-4.svg"))
pg4 = pg

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("bench", zoom=1.1).alt(
    "Mira's next mark: the tube floated, but a few minutes later it lies on the bottom of the sink, a few bubbles "
    "rising from the tape over the cap edge. Teo looks at the tape through the Looker; Pia points at it.")
s_, wy = sink(18, 40, 52, 42, 0.18)
p.raw(s_)
x0, y0, w0, h0 = machine(p, "cad-dev-mid.svg", 44, 40 + 42 - 1.4, 28)
SINK = [(10, 34, 78, 84)]
p.raw(sink_water_front(18, 40, 52, 42, 0.18) + bubbles([(x0 + w0 * 0.85, y0 + h0 * 0.45, 1.0), (x0 + w0 * 0.9, y0 + h0 * 0.3, 0.8),
                                                      (x0 + w0 * 0.84, y0 + h0 * 0.12, 0.7)]))
p.char("teo", "look", "l", x=80, base=152, h=84)
p.char("pia", "point", "r", x=12, base=152, h=70)
p.caption("Later, the floating tube sinks.", w=40)
say(p, "teo", "Water creeps under the tape!", x=56, y=96, w=34, avoid=SINK)
say(p, "pia", "Heavier, but not bigger.", x=34, y=100, w=28, avoid=SINK)

p = pg.panel(1).bg("street", pan=0.55, zoom=1.4).alt(
    "Back at the rain barrel. Teo looks through the Looker; a round close-up shows his submarine with a hair-thin "
    "crack in its side. Pia holds up her little plastic bottle in both hands.")
p.char("teo", "look", "r", x=20, base=130, h=80)
# what Teo sees through the Looker: a dashed sight line from the lens to a round close-up of the submarine and its crack
p.raw(f'<path d="M26,83 L25,55" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.4 1" fill="none"/>'
      f'<circle cx="25" cy="40" r="14" fill="#ffffff" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1.4 1"/>'
      + submarine(25, 41, 0.95, crack=True))
p.char("pia", "build", None, x=78, base=150, h=86)
hx, hy = hands(78, 150, 86, "build")
p.raw(little_bottle(hx, hy - 7, 1.1))      # held up in both hands
LOOK = [(10, 25, 40, 56)]
say(p, "teo", "A crack! Water got in.", x=59, y=25, w=24, avoid=LOOK)
say(p, "pia", "We can't make it lighter.", x=50, y=100, w=24, avoid=LOOK)
say(p, "pia", "But we can make it bigger!", x=50, y=119, w=42, avoid=LOOK)

p = pg.panel(2).bg("street", pan=0.5).alt(
    "Signora Ines stands at the rain barrel and lowers the submarine, with Pia's little empty closed bottle taped on top, "
    "into the water; it floats. Pia and Teo watch and cheer from beside the barrel; no child reaches in.")
p.char("ines", "talk", "r", x=14, base=128, h=80)
hx, hy = hands(14, 128, 80, "hold-ines")
b, wy = barrel(24, 88, 34, 40, wl=0.16)
p.raw(b + submarine(hx + 5, wy + 2, 0.75) + little_bottle(hx + 5, wy - 7, 0.75)
      + f'<path d="M{hx + 1.5},{wy - 2} h7" stroke="#e8e0c8" stroke-width="1.6"/>')
p.char("teo", "cheer", "r", x=64, base=130, h=54)
p.char("pia", "cheer", "l", x=80, base=130, h=56)
p.fx("Bloop!", 34, 112, size=7)
p.caption("Pia's empty bottle is taped on. Ines lowers it in.", w=56)
say(p, "teo", "It floats!", x=70, y=40)

p = pg.panel(3).bg("humroom", pan=0.9, zoom=1.4).alt(
    "Next Pull. Evening, the Hum Room. Pia holds a new closed plastic bottle, full of water, with a tiny plastic fish inside; her hand "
    "squeezes the bottle and the fish dives. Coil presses an eye to the plastic; antennae make an exclamation mark.")
p.char("pia", "build", "r", x=28, base=160, h=110)
hx, hy = hands(28, 160, 110)
p.raw(fish_bottle(hx + 17, hy - 4, 0.62))
p.coil("surprised", x=64, base=122, h=10, face="l")
p.caption("A bottle of water holds a plastic fish.", w=58)
p.caption("Squeeze: the fish dives. Let go: it rises. How?", x=2.5, y=17, w=58)
pg.save(F("comic-5.svg"))
pg5 = pg

# ================================================================ cover, map, kit, facts, stamp, tiles, activity
pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
p = pg.panel(0).bg("street", pan=0.5, zoom=1.0).alt(
    "The courtyard rain barrel, a round wooden tub with hoops; a cork floats in it. Teo stands beside the barrel in his "
    "coral boots, his Looker on its cord, and holds the printed tube upright at chest height to one side, out of the "
    "water, the cap pushed in. Coil sits on the barrel's rim, antennae asking. Pia and Mira look on.")
# fx-FL-2-2 (D r2 #11): Teo beside the barrel (face, Looker and coral boots visible) holds the tube in the asset's own
# raised hand at chest height to one side; the cap is pushed in (the baseline of page 4), so nothing is given away
b, wy = barrel(118, 102, 52, 44, wl=0.14)
p.raw(b + cork(150, wy - 0.4))
_, dw, dh = nest_svg(F("cad-dev-in.svg"), 0, 0, h=24)
hx, hy = hands(92, 148, 88, "hold-teo")
p.char("teo", "talk", "r", x=92, base=148, h=88)
p.img(F("cad-dev-in.svg"), hx - dw / 2 + 2.5, hy - dh + 5, h=24)
p.raw(fist(hx + 0.6, hy, 88))                                   # his fist closed round the tube, in front of it
p.char("pia", "point", "r", x=30, base=148, h=100)
p.char("mira", "stand", "r", x=62, base=148, h=94)
p.coil("question", x=162, base=101, h=9, face="l")
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=39, rows=1, cols=1, first=0)
p = pg.panel(0).bg("mapwall", zoom=1.75).alt(
    "The big map on the Hum Room wall: circles 1 to 7 are marked; circle 8 shows water with a short "
    "tube on the bottom, a long tube at the top and a small up-and-down arrow; Coil leaves a trail to circle 9. Mira stands beside circle 8 and points at it.")
# q32-FL-2 (Q-032): the circles are the map's station numbers, not weeks: 1 to 7 done, 8 is this adventure, 9 is next
CIRC = [(11, 17, "1"), (21, 29, "2"), (31, 15, "3"), (41, 28.5, "4"), (51, 14, "5"), (61, 28, "6"), (71, 13, "7"),
        (84, 26.6, "8"), (99, 13, "9")]
p.raw('<path d="M11,17 ' + " ".join(f"L{x},{y}" for x, y, _ in CIRC[1:8]) + f'" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-dasharray="1 2"/>'
      f'<path d="M84,26.6 Q97,25 99,13" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for i, (cx, cy, num) in enumerate(CIRC):
    done = i < 7
    r = 6.2 if num != "8" else 8.4
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx}" y="{cy - r - 1.2:.1f}" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">{num}</text>')
p.raw(f'<rect x="79.5" y="21.1" width="9" height="11" fill="{WATER}" stroke="{INK}" stroke-width="0.3"/>'
      f'<rect x="80.4" y="28.2" width="2.0" height="3.4" rx="0.4" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
      f'<rect x="84.6" y="19.2" width="2.0" height="4.6" rx="0.4" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M87.6,25.2 v3.2 M86.9,26.0 l0.7,-0.9 l0.7,0.9 M86.9,27.6 l0.7,0.9 l0.7,-0.9" fill="none" stroke="{INK}" stroke-width="0.3"/>')
p.coil("trail", x=99, base=24.6, h=5)
p.char("mira", "point", "l", x=119, base=57, h=62)
say(p, "mira", "Circle 8 is yours!", x=149, y=12)
pg.save(F("mapmark.svg"))


def stamp():
    """fx-FL-2-2 (H r2 #22): the map example records the child's own results: in water, the short tube (cap in) on the
    bottom, the long tube (top mark) at the top, and a small up-and-down arrow for a drift; an empty circle to practise in"""
    def tubes(cx, cy):
        o = f'<rect x="{cx - 11}" y="{cy - 9}" width="22" height="20" rx="2" fill="{WATER}" stroke="{INK}" stroke-width="0.4"/>'
        for x, y, h in ((cx - 7, cy + 4.4, 6.0), (cx + 1, cy - 11.5, 8.0)):        # short tube on the bottom, long at the top
            o += (f'<rect x="{x}" y="{y}" width="3.8" height="{h}" rx="0.6" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
                  f'<rect x="{x - 0.3}" y="{y - 0.4}" width="4.4" height="2.8" rx="0.5" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
        o += (f'<path d="M{cx + 8},{cy - 1} v8 M{cx + 6.6},{cy + 0.6} l1.4,-1.8 l1.4,1.8 M{cx + 6.6},{cy + 5.4} l1.4,1.8 l1.4,-1.8" '
              f'fill="none" stroke="{INK}" stroke-width="0.5"/>')
        return o
    body = (f'<circle cx="22" cy="17" r="15" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>' + tubes(22, 17)
            + f'<circle cx="68" cy="17" r="15" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            f'<text x="22" y="39" text-anchor="middle" font-family="{FONT}" font-size="5.4" font-weight="800" fill="{INK}">Example</text>'
            f'<text x="68" y="39" text-anchor="middle" font-family="{FONT}" font-size="5.4" font-weight="800" fill="{INK}">Practise here</text>')
    t = ("Map example: circle 8 with water and two little tubes: a short one on the bottom (cap in) and a long one at the top "
         "(top mark), and a small up-and-down arrow for a drift; an empty circle to practise in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 41" width="90mm" height="41mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# mfx-FL-2 (localization master fix): the room (mm, comic.cap_w estimate at 4.3 mm) each "Needed" item's label must
# have: its widest line, English or one of the translations written on 2026-11-28 (locales/{it,fr,es,de}/FL-2.yaml:
# "monedas," / "de cuisine" / "transparente" / "vinilica" / "Spülbecken"). Fixed numbers, not read from locales/, so the
# master and every l10n build mirror (which has no locales/) draw the same strip.
KIT_NEED = {"coins": 19.7, "scale": 21.5, "prop-tape": 25.5, "glue": 16.2, "film": 25.5, "paper": 13.4, "sink": 24.2}


def kit():
    """page 2 home kit (contract.home): a Needed row and a Nice to have row; labels 4.0 mm (11.3 pt)"""
    # fx-FL-2-2: paper (kitchen paper or newspaper) replaces the towel (B r2 #16); water is the sink (B r2 #17); clear
    # tape so the mark reads through it (K r2 #6); coins by weight (K r2 #5, the oracle's coins_g_total)
    coins = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "FL-2", "cad", "oracle.json")))["coins_g_total"]
    needed = [("coins", "coins,", f"{coins:.0f} g"), ("scale", "kitchen", "scale"), ("prop-tape", "clear", "tape"), ("glue", "white", "glue"),
              ("film", "cling", "film"), ("paper", "paper", ""), ("sink", "water in", "the sink")]
    nice = [("prop-pencil", "pencil", ""), ("markers", "markers", ""), ("prop-map", "journey", "map"),
            ("colours", "coloured", "pencils"), ("pot", "yoghurt", "pots")]
    pg = ComicPage("From home", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for row, (title, items) in enumerate((("Needed", needed), ("Nice to have", nice))):
        y = row * 16.6
        p.raw(f'<rect x="0" y="{y + 0.5}" width="182" height="15.8" rx="2" fill="{"#fff8e6" if row == 0 else "#eef7f1"}" stroke="{INK}" stroke-width="0.4"/>'
              f'<text x="3" y="{y + 9.5}" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{INK}">{title}</text>')
        x = 22.0 if row == 0 else 34.0
        cw = (182.0 - x) / len(items)
        cws = [cw] * len(items)
        if row == 0:
            # mfx-FL-2 (localization master fix): the row title gets room for about 1.9x "Needed" (it is drawn extra
            # bold); each item a column as wide as its widest label line (KIT_NEED), the spare shared out evenly, so
            # no translated label meets its neighbour or the title
            from comic import cap_w
            x = 3.0 + 1.9 * cap_w(title, 4.3) + 1.0
            need = [KIT_NEED[sid] for sid, _, _ in items]
            spare = (182.0 - 0.6 - x) - sum(need)
            cws = [n + spare / len(items) for n in need]
        for (sid, l1, l2), cw in zip(items, cws):
            cx = x + cw / 2
            p.raw(f'<g transform="translate({cx:.2f},{y + 1.5:.2f}) scale(0.5) translate({-cx:.2f},{-(y + 1.5):.2f})">')
            draw_kit(p, sid, cx, y + 1.5)
            p.raw("</g>")
            for k, line in enumerate((l1, l2)):
                if line:
                    p.raw(f'<text x="{cx:.2f}" y="{y + 10.6 + 4.3 * k}" text-anchor="middle" font-family="{FONT}" font-size="4.3" '
                          f'font-weight="600" fill="{INK}">{line}</text>')
            x += cw
    pg.save(F("kit.svg"))


def draw_kit(p, sid, x, y):
    if sid == "coins":
        p.raw("".join(f'<ellipse cx="{x + dx}" cy="{y + 9 - dy}" rx="4" ry="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
                      for dx, dy in ((-2, 0), (-2, 1.4), (-2, 2.8), (3, 0), (3, 1.4))))
    elif sid == "scale":
        p.raw(f'<rect x="{x - 6.5}" y="{y + 3}" width="13" height="7.5" rx="1.4" fill="#e6e8eb" stroke="{INK}" stroke-width="0.5"/>'
              f'<rect x="{x - 3.5}" y="{y + 5.6}" width="7" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M{x - 7.5},{y + 3} h15" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>')
    elif sid == "glue":
        p.raw(f'<path d="M{x - 3},{y + 3} h6 v8 h-6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M{x - 1.2},{y + 3} l1.2,-2.6 l1.2,2.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
    elif sid == "film":
        p.raw(f'<rect x="{x - 7}" y="{y + 4}" width="14" height="5" rx="2.5" fill="#dff1fb" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M{x + 5},{y + 9} q2,2 0,3.6 h-9" fill="none" stroke="{INK}" stroke-width="0.4"/>')
    elif sid == "bowl":
        p.raw(f'<path d="M{x - 8},{y + 4} h16 l-2.6,7 h-10.8 Z" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M{x - 7},{y + 5.6} h14" stroke="#dff1fb" stroke-width="0.9"/>')
    elif sid == "sink":
        p.raw(f'<path d="M{x - 9},{y + 4} h18 l-2.4,7 h-13.2 Z" fill="{STEEL}" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M{x - 8},{y + 5.6} h16" stroke="{WATER_EDGE}" stroke-width="0.9"/>'
              f'<path d="M{x + 5},{y + 4} v-3.4 h-3.4 v1.2" fill="none" stroke="{INK}" stroke-width="0.8"/>')
    elif sid == "paper":
        p.raw(f'<rect x="{x - 4.5}" y="{y + 1}" width="9" height="11.5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    elif sid in ("markers", "colours"):
        cols = [CORAL, SKY, LEAF] if sid == "markers" else [SUN, PLUM, CORAL]
        for k, col in enumerate(cols):
            mx = x - 3.4 + 3.4 * k
            w = 2.6 if sid == "markers" else 1.9
            p.raw(f'<path d="M{mx},{y + 12} L{mx},{y + 3}" stroke="{INK}" stroke-width="{w + 0.9}" stroke-linecap="round"/>'
                  f'<path d="M{mx},{y + 12} L{mx},{y + 3.3}" stroke="{col}" stroke-width="{w}"/>')
    elif sid == "pot":
        p.prop("prop-cup", x - 6, y, 12)
    else:
        p.prop(sid, x - 6, y - 0.4, 12.5)


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    sea = f'<rect x="0" y="20" width="80" height="14" fill="{WATER}" stroke="none"/><path d="M0,20 H80" stroke="{WATER_EDGE}"/>'
    # ship: a big hollow steel hull, low in the water
    body = (sea + f'<path d="M10,14 H70 L64,26 H16 Z" fill="#7d8894"/><path d="M16,26 H64" stroke="none"/>'
            f'<rect x="30" y="6" width="22" height="8" fill="#ffffff"/><rect x="44" y="1.5" width="5" height="4.5" fill="{CORAL}"/>'
            + "".join(f'<circle cx="{x}" cy="18" r="1" fill="#ffffff"/>' for x in (22, 30, 38, 46, 54)))
    tile("life-ship.svg", body, "A big steel ship floats low in the sea; it is hollow inside.")
    # fish with its air bag
    body = (f'<rect x="0" y="0" width="80" height="34" fill="{WATER}" stroke="none"/>'
            f'<path d="M18,17 Q36,4 56,17 Q36,30 18,17 Z" fill="{SUN}"/><path d="M56,17 L66,9 V25 Z" fill="{SUN}"/>'
            f'<circle cx="25" cy="15" r="1.4" fill="{INK}"/><ellipse cx="38" cy="18" rx="7" ry="3.4" fill="#ffffff" stroke-dasharray="1 0.8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="0.9" fill="#ffffff"/>' for x, y in ((14, 10), (11, 6), (13, 3))))
    tile("life-fish.svg", body, "A fish in the water; inside it, a small bag of air is drawn dashed.")
    # life jacket on a child swimming
    body = (sea + f'<circle cx="40" cy="12" r="4.4" fill="#c88a5c"/><path d="M30,16 h20 v8 h-20 Z" fill="{CORAL}"/>'
            f'<path d="M40,16 v8" stroke-width="0.5"/><path d="M28,22 l-6,-3 M52,22 l6,-3" stroke-width="1.6"/>')
    tile("life-jacket.svg", body, "A child swims with a coral life jacket on; head and shoulders stay above the water.")
    # real submarine with its tanks
    body = (f'<rect x="0" y="0" width="80" height="34" fill="{WATER}" stroke="none"/>'
            f'<rect x="10" y="14" width="56" height="12" rx="6" fill="#5f6b78"/><rect x="34" y="8" width="10" height="6" rx="1" fill="#5f6b78"/>'
            f'<rect x="16" y="20" width="14" height="4.6" rx="2" fill="#ffffff" stroke-dasharray="1 0.8"/>'
            f'<rect x="46" y="20" width="14" height="4.6" rx="2" fill="#ffffff" stroke-dasharray="1 0.8"/>'
            f'<path d="M66,20 l5,-4 v8 Z" fill="#5f6b78"/>')
    tile("life-sub.svg", body, "A real submarine under the water; two tanks along its bottom are drawn dashed.")


# page 12 activity (design/PAGE12_ROTATION.md: C "find and count", the courtyard fountain). fx-FL-2-2 (D r2 #10,
# M r2 #13): a busy courtyard scene (building wall, door, windows, ground, Teo and Pia with their fixed traits, Coil
# on the rim) around a round fountain basin seen from above at an angle, a spout in the middle. The story's things
# lie at irregular places in the water: corks FLOAT (drawn on the surface, ripple rings round them), stones SANK
# (on the floor, seen through the water: wavy water lines drawn over them, so they are partly hidden) and ONE
# waterlogged leaf DRIFTS slowly in the middle (half under the water lines, a small up-and-down arrow). No object
# rests in mid-water: hover is not shown as a common resting state. tools/activities.py places the tally icons and
# draws the scene; the positions inside the basin are chosen here (the tool's x, y only seeds them).
FC_W = 182.0 - 40.0 - 3.0         # scene width the tool gives (find_and_count: col 40, gap 3)
# mfx2-FL-2: the answer key leaves the 40 mm tally column (no room there for a translated key) for a band across
# the foot of the figure; the scene and the tally column are 12.5 mm shorter, the figure stays 182 x 100 mm.
FIG_H = 100.0
KEY_BAND = 12.5
FC_H = FIG_H - KEY_BAND
FC_DY = -10.0                     # the basin, spout and Pia's keep-clear zone move up with the shorter scene
FC_C, FC_RX, FC_RY = (FC_W / 2, 67.0 + FC_DY), 54.0, 23.0       # the basin's water surface (ellipse)
FC_SPOUT = (FC_W / 2 - 7, 44.0 + FC_DY, FC_W / 2 + 7, 69.0 + FC_DY)     # the spout column and its foot: nothing placed there
FC_POS = []
FC_SLOTS = {}


def _fc_slots(seed):
    """irregular positions inside the water ellipse, apart from each other and from the spout"""
    import random
    rnd = random.Random(seed)
    pts = []
    want = {"float": 6, "sink": 5, "drift": 1}
    out = {k: [] for k in want}
    for kind in ("drift", "float", "sink"):
        while len(out[kind]) < want[kind]:
            u, v = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            if u * u + v * v > 0.78:
                continue
            x, y = FC_C[0] + u * FC_RX, FC_C[1] + v * FC_RY
            if kind == "drift" and abs(u) > 0.45:
                continue                          # the drifting leaf: somewhere in the middle of the basin
            if FC_SPOUT[0] - 5 < x < FC_SPOUT[2] + 5 and FC_SPOUT[1] < y < FC_SPOUT[3] + 4:
                continue
            if x > FC_W - 31 and y > 52 + FC_DY:
                continue                          # fx-FL-2-3: clear of Pia, now fully inside the frame (D r3 #5)
            if any(math.hypot(x - a, (y - b) * 1.3) < 13.5 for a, b in pts):
                continue
            pts.append((x, y))
            out[kind].append((x, y))
    return out


def _in_scene(cx):
    return cx < FC_W


def _ripples(x, y, s):
    return (f'<path d="M{x - s * 0.95:.2f},{y + s * 0.15:.2f} q{s * 0.95:.2f},{s * 0.5:.2f} {s * 1.9:.2f},0" fill="none" '
            f'stroke="{INK}" stroke-width="0.4"/><path d="M{x - s * 1.2:.2f},{y + s * 0.38:.2f} q{s * 1.2:.2f},{s * 0.55:.2f} '
            f'{s * 2.4:.2f},0" fill="none" stroke="{INK}" stroke-width="0.3" stroke-dasharray="1.2 0.8"/>')


def _waves(x, y, w, n=2, gap=2.2):
    """water lines drawn OVER a thing that is under the water"""
    o = ""
    for j in range(n):
        yy = y + j * gap
        o += (f'<path d="M{x - w / 2:.2f},{yy:.2f} q{w / 8:.2f},-1 {w / 4:.2f},0 t{w / 4:.2f},0 t{w / 4:.2f},0 t{w / 4:.2f},0" '
              f'fill="none" stroke="{INK}" stroke-width="0.4"/>')
    return o


def floater(cx, cy, s, rot=0):
    """a cork floating on the surface, ripple rings round it"""
    if _in_scene(cx):
        cx, cy = FC_SLOTS["float"].pop()
        FC_POS.append(("float", cx, cy))
    return (f'<g><rect x="{cx - s * 0.45:.2f}" y="{cy - s * 0.42:.2f}" width="{s * 0.9:.2f}" height="{s * 0.5:.2f}" '
            f'rx="{s * 0.14:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy - s * 0.42:.2f}" rx="{s * 0.45:.2f}" ry="{s * 0.12:.2f}" fill="#ffffff" stroke="{INK}" '
            f'stroke-width="0.4"/>{_ripples(cx, cy, s * 0.62)}</g>')


def sunk(cx, cy, s, rot=0):
    """a stone on the basin floor, seen through the water (water lines over it)"""
    if _in_scene(cx):
        cx, cy = FC_SLOTS["sink"].pop()
        FC_POS.append(("sink", cx, cy))
    return (f'<g><path d="M{cx - s * 0.55:.2f},{cy + s * 0.2:.2f} q{s * 0.06:.2f},{-s * 0.62:.2f} {s * 0.55:.2f},{-s * 0.64:.2f} '
            f'q{s * 0.5:.2f},0 {s * 0.55:.2f},{s * 0.64:.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
            f'{_waves(cx, cy - s * 0.32, s * 1.3)}</g>')


def drifter(cx, cy, s, rot=0):
    """one waterlogged leaf drifting slowly in the middle: half under the water lines, a small up-and-down arrow"""
    if _in_scene(cx):
        cx, cy = FC_SLOTS["drift"].pop()
        FC_POS.append(("drift", cx, cy))
    else:
        cx -= 3.0                                   # tally icon: keep its arrow clear of the answer box
    return (f'<g><path d="M{cx - s * 0.55:.2f},{cy:.2f} q{s * 0.55:.2f},{-s * 0.55:.2f} {s * 1.1:.2f},0 q{-s * 0.55:.2f},{s * 0.55:.2f} '
            f'{-s * 1.1:.2f},0 Z M{cx - s * 0.55:.2f},{cy:.2f} h{s * 1.1:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'{_waves(cx + s * 0.25, cy + s * 0.08, s * 0.7, n=1)}'
            f'<path d="M{cx + s * 0.85:.2f},{cy - s * 0.4:.2f} v{s * 0.8:.2f} M{cx + s * 0.65:.2f},{cy - s * 0.2:.2f} l{s * 0.2:.2f},{-s * 0.25:.2f} '
            f'l{s * 0.2:.2f},{s * 0.25:.2f} M{cx + s * 0.65:.2f},{cy + s * 0.2:.2f} l{s * 0.2:.2f},{s * 0.25:.2f} l{s * 0.2:.2f},{-s * 0.25:.2f}" '
            f'fill="none" stroke="{INK}" stroke-width="0.45"/></g>')


def fc_scene(p):
    p.bg("street", pan=0.45, zoom=1.0)
    cx, cy = FC_C
    rx, ry = FC_RX + 5, FC_RY + 4
    p.raw(f'<path d="M{cx - rx:.2f},{cy:.2f} V{cy + 12:.2f} A{rx:.2f},{ry:.2f} 0 0 0 {cx + rx:.2f},{cy + 12:.2f} V{cy:.2f}" '
          f'fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'                                        # the basin's outer wall
          f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
          f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{FC_RX:.2f}" ry="{FC_RY:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          + "".join(f'<path d="M{cx - rx + 6 + 9 * k:.2f},{cy + ry * 0.86 + 6:.2f} v5" stroke="{INK}" stroke-width="0.3"/>' for k in range(12))
          + f'<rect x="{FC_SPOUT[0] + 3:.2f}" y="{FC_SPOUT[1]:.2f}" width="8" height="{FC_SPOUT[3] - FC_SPOUT[1] - 4:.2f}" fill="#ffffff" '
          f'stroke="{INK}" stroke-width="0.6"/>'
          f'<ellipse cx="{cx:.2f}" cy="{FC_SPOUT[3] - 4:.2f}" rx="7" ry="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
          f'<ellipse cx="{cx:.2f}" cy="{FC_SPOUT[1]:.2f}" rx="10" ry="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M{cx - 2:.2f},{FC_SPOUT[1] - 2:.2f} q-8,-10 -16,6 M{cx + 2:.2f},{FC_SPOUT[1] - 2:.2f} q8,-10 16,6 '
          f'M{cx:.2f},{FC_SPOUT[1] - 2:.2f} v-6" fill="none" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.6 1"/>')
    p.char("teo", "look", "r", x=10, base=FC_H - 2, h=46)
    p.char("pia", "point", "l", x=FC_W - 16, base=FC_H - 2, h=48)   # fx-FL-2-3: fully inside the frame (D r3 #5)
    p.coil("idle", x=cx + rx - 14, base=cy - ry + 3.5, h=6, face="l")


def _fc_ok():
    pts = [(x, y) for _, x, y in FC_POS]
    return len(pts) == 12 and all(math.hypot(a[0] - b[0], (a[1] - b[1]) * 1.3) >= 13.0
                                  for i, a in enumerate(pts) for b in pts[i + 1:])


def activity():
    import activities as A
    for seed in range(8, 400):
        FC_POS.clear()
        FC_SLOTS.clear()
        FC_SLOTS.update(_fc_slots(seed))
        A.find_and_count(F("activity.svg"), fc_scene,
                         [A.Item(floater, 6, "float", size=9, rotate=False),
                          A.Item(sunk, 5, "sink", size=9, rotate=False),
                          A.Item(drifter, 1, "drifts", size=10, rotate=False)],
                         h=FC_H, seed=seed, avoid=[(0, 0, 4, 4)],
                         title="Find and count in the fountain picture",
                         task="in the courtyard fountain, count the corks that float on the water (ripple rings), the "
                              "stones that sank to the bottom (seen through the water lines) and find the one leaf that "
                              "drifts slowly in the middle (an up-and-down arrow)")
        if _fc_ok():
            print("activity seed", seed)
            _key_band(F("activity.svg"))
            return
    raise SystemExit("activity: no seed keeps the items apart")


KEY_ROOM = 1.9                    # each key label gets room for 1.9x its English width on one line ...
KEY_LH = 3.9 * 1.18               # ... and for two lines (a '|' in a translation), as tools/l10n.py spaces them


def _key_band(path):
    """mfx2-FL-2: move the upside-down answer key from the tally column (where a translation ran past the box edge)
    to a band under the scene and the column. Same two <text> leaves, same words, same order (unit ids unchanged).
    Each label is anchored so that it grows inward: text-anchor start, rotated about a centre fixed from the English
    width, so its right end (before the page is turned) stays put and a longer translation grows to the left, into
    its own slot. The slots sit side by side: turned, "Answers: ..." is read first (left), then the rest."""
    import html as H
    import re as R
    from comic import cap_w
    svg = open(path, encoding="utf-8").read()
    keys = list(R.finditer(r'<text\b[^>]*transform="rotate\(180[^"]*"[^>]*>([^<]*)</text>', svg))
    assert len(keys) == 2, f"activity: expected 2 answer-key lines, found {len(keys)}"
    tag0 = keys[0].group(0)
    labels = [H.unescape(k.group(1)) for k in keys]          # file order: [second half, "Answers: ..."]
    for k in reversed(keys):
        svg = svg[:k.start()] + svg[k.end():]
    size = R.search(r'font-size="([\d.]+)"', tag0).group(1)
    fill = R.search(r'fill="([^"]+)"', tag0).group(1)
    font = R.search(r'font-family="([^"]+)"', tag0).group(1)
    weight = R.search(r'font-weight="([^"]+)"', tag0).group(1)
    fs = float(size)
    top, bot = FC_H + 1.2, FIG_H - 0.3
    c = (top + bot) / 2                                       # visual centre line of the band
    band = (f'<rect x="0.30" y="{top:.2f}" width="181.40" height="{bot - top:.2f}" rx="3" fill="#ffffff" '
            f'stroke="{INK}" stroke-width="0.6"/>')
    right = 182.0 - 2.5                                       # right end (unturned) of the first-read label
    w_first = cap_w(labels[1], fs)
    slots = {1: right, 0: right - KEY_ROOM * w_first - 5.0}  # the second label starts after the first one's room
    o = []
    for i in (0, 1):                                          # keep the file order of the two leaves
        s, r_ = labels[i], slots[i]
        tw = cap_w(s, fs)
        assert r_ - KEY_ROOM * tw > 2.0, "activity: no room for the key"
        y = c + fs * 0.35
        o.append(f'<text x="{r_ - tw:.2f}" y="{y:.2f}" text-anchor="start" font-family="{font}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{fill}" transform="rotate(180 {r_ - tw / 2:.2f} {c:.2f})">'
                 f'{H.escape(s, quote=False)}</text>')
    assert bot - top >= 2 * KEY_LH + fs * 0.4, "activity: key band too low for two lines"
    svg = svg.replace("</svg>", band + "".join(o) + "</svg>")
    svg = svg.replace(f'viewBox="0 0 182.0 {FC_H:.1f}" width="182.0mm" height="{FC_H:.1f}mm"',
                      f'viewBox="0 0 182.0 {FIG_H:.1f}" width="182.0mm" height="{FIG_H:.1f}mm"', 1)
    assert f'height="{FIG_H:.1f}mm"' in svg[:300]
    open(path, "w", encoding="utf-8").write(svg)


def whos_who():
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])
    whoswho(cast, F("whoswho.svg"))


ORC_F = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "FL-2", "cad", "oracle.json")))


def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-difficulty-1"], "easy"),
             (["icon-clock"], "40 min (6–8) · 55 min (9–12)"), (["icon-print-hours"], f"print {ORC_F['printed_h_estimate']:.2f} h, {ORC_F['printed_g_estimate']:.0f} g (model estimate)"),
             (["arc-1"], "builds on: weighing, a fair test"), (["icon-warning"], "grown-up: page 2, start the day before")]
    pg = ComicPage("Facts", h=46, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, t) in enumerate(cells):
        r, c = divmod(i, 2)
        x, y = 3 + c * 92, 2 + r * 11.5
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 9, y, 9)
        p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="4.3" '
              f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="91" y="42" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


if __name__ == "__main__":
    facts()
    stamp()
    kit()
    tiles()
    activity()
    whos_who()
    tail_lint()
    import alt_text  # noqa: E402
    alt_text.apply(HERE)
    print("comic pages written")
