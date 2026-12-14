#!/usr/bin/env python3
"""AC-1 comic script (14-page booklet: tools/booklet_format.py AC-1; guide: design/COMIC_HOWTO.md).

Words: content/AC-1/script.md (every bubble, caption and sound word is the script's; one change, written as a
Judgement call in judges/logs and the stage reply: panel 3's third Rosa line becomes a caption, because a speaker has at
most two bubbles in a panel). 20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12).
Also the cover picture, the facts strip, the who's who strip (with Luca), the map panel, the everyday-life tiles and the
page-14 activity (type C, find and count). Bubble helpers (say, tail_lint) are copied from content/FL-5 (FL-3).

Held on every panel (script): Signora Ines or Signora Rosa is within reach of the children; on the landing the window is
closed, everyone stands on the flat landing floor away from the stairs (behind a banister), nobody climbs the shelf; each
child plays only their own straws, sitting at a table; no scissors drawn; the printer is never shown running.
Answer discipline before page 11: no tube has its own sound lines; notes are one size, never placed by straw; guess cards
show rings and "=" only. Luca (Rosa's grandson, 6, pyjamas) is not in design/style/assets.svg: he is drawn here
(luca()), original art in the same flat style, never mirrored with a negative scale.

Run: .venv/bin/python content/AC-1/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, ColourPage, nest_svg, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT  # noqa: E402

F = lambda n: os.path.join(HERE, n)
PTS = json.load(open(F("cad-points.json")))
ORC = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "AC-1", "cad", "oracle.json")))
WALL, WALL_D, FLOOR, FLOOR_D = "#efe2cc", "#d9c7a8", "#b98a55", "#8a6438"
WOOD, WOOD_D = "#b98a55", "#8a6438"
METAL, METAL_D = "#aab3bc", "#6f7a85"
ORANGE = "#ee8a1c"
SKIN_L = "#e2a77c"
COLS = {"teo": SKY, "pia": LEAF, "mira": ORANGE}


# ---------------------------------------------------------------- bubbles (helper code from content/FL-5, FL-3)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX, GOAL = [], 0.9, 0.88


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


def hands(x, base, h, pose="build"):
    """where a character's hands are in the asset symbol (measured on the contact sheet), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h), "point-l": (x - 0.42 * h, base - 0.37 * h),
            "talk-r": (x + 0.2 * h, base - 0.5 * h), "talk-l": (x - 0.2 * h, base - 0.5 * h)}.get(pose, (x, base - 0.35 * h))


# ---------------------------------------------------------------- Luca (drawn here; not in the asset library)
def luca(p, x, base, h, face=None, pose="stand"):
    """Luca, 6, Rosa's grandson: short brown hair, sky-blue striped pyjamas, slippers. Symbol-like units 0..200
    (feet at 190), scaled to height h; face l / r turns the eyes. pose: stand | rub (a fist at one eye) | sit."""
    k = h / 200.0
    g = {"l": -1, "r": 1}.get(face, 0)
    hx, hy, hr = 100.0, 66.0, 34.0
    PJ, PJ_D, SK, HAIR = "#9cc3e6", "#5f8fbf", SKIN_L, "#6b4426"
    o = [f'<g transform="translate({x - 100 * k:.2f},{base - 190 * k:.2f}) scale({k:.4f})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">']
    if pose == "sit":
        o.append(f'<path d="M78,150 h56 v18 h-56 Z" fill="{PJ}"/><path d="M78,168 h70 v16 h-70 Z" fill="{PJ}"/>'
                 f'<ellipse cx="156" cy="180" rx="12" ry="8" fill="{CORAL}"/>')
    else:
        o.append(f'<rect x="80" y="138" width="18" height="44" rx="4" fill="{PJ}"/><rect x="102" y="138" width="18" height="44" rx="4" fill="{PJ}"/>'
                 f'<ellipse cx="88" cy="186" rx="13" ry="6" fill="{CORAL}"/><ellipse cx="112" cy="186" rx="13" ry="6" fill="{CORAL}"/>')
    o.append(f'<rect x="72" y="96" width="56" height="58" rx="14" fill="{PJ}"/>')
    for yy in (110, 124, 138):
        o.append(f'<path d="M74,{yy} h52" stroke="{PJ_D}" stroke-width="3"/>')
    o.append(f'<circle cx="100" cy="104" r="3" fill="#ffffff" stroke-width="1.4"/><circle cx="100" cy="122" r="3" fill="#ffffff" stroke-width="1.4"/>')
    if pose == "rub":
        o.append(f'<path d="M126,104 q22,10 6,-34" fill="none" stroke="{PJ}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M126,104 q22,10 6,-34" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round" opacity="0"/>'
                 f'<circle cx="128" cy="66" r="10" fill="{SK}"/>')
        o.append(f'<path d="M74,104 q-14,20 -6,40" fill="none" stroke="{PJ}" stroke-width="14" stroke-linecap="round"/><circle cx="68" cy="146" r="8" fill="{SK}"/>')
    else:
        o.append(f'<path d="M74,104 q-14,20 -6,40" fill="none" stroke="{PJ}" stroke-width="14" stroke-linecap="round"/><circle cx="68" cy="146" r="8" fill="{SK}"/>'
                 f'<path d="M126,104 q14,20 6,40" fill="none" stroke="{PJ}" stroke-width="14" stroke-linecap="round"/><circle cx="132" cy="146" r="8" fill="{SK}"/>')
    o.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{SK}"/>'
             f'<path d="M66,62 q4,-36 34,-36 q32,0 34,36 q-10,-14 -20,-16 q-6,8 -16,4 q-10,8 -22,0 q-6,4 -10,12 Z" fill="{HAIR}"/>'
             f'<circle cx="{66:.1f}" cy="70" r="6" fill="{SK}"/><circle cx="{134:.1f}" cy="70" r="6" fill="{SK}"/>')
    ex = 100 + g * 5
    if pose == "rub":
        o.append(f'<path d="M{ex - 16},70 q4,-3 8,0" fill="none" stroke-width="2.6" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{ex - 12}" cy="68" r="3.6" fill="{INK}" stroke="none"/><circle cx="{ex + 12}" cy="68" r="3.6" fill="{INK}" stroke="none"/>')
    o.append(f'<ellipse cx="{ex - 20}" cy="80" rx="5" ry="3" fill="#f0a08a" stroke="none"/><ellipse cx="{ex + 20}" cy="80" rx="5" ry="3" fill="#f0a08a" stroke="none"/>')
    if pose == "rub":
        o.append(f'<ellipse cx="{ex}" cy="86" rx="4" ry="5" fill="{INK}" stroke="none"/>')
    else:
        o.append(f'<path d="M{ex - 6},84 q6,6 12,0" fill="none" stroke-width="2.6" stroke-linecap="round"/>')
    o.append("</g>")
    p.raw("".join(o))
    P = lambda ux, uy: (x - 100 * k + ux * k, base - 190 * k + uy * k)
    mouth = P(ex, 86)
    fc = P(hx + g * 3, hy)
    p.chars.append(dict(who="luca", sid="luca", mouth=mouth, face=(*fc, hr * k), faces=[(*fc, hr * k)]))
    return p


# ---------------------------------------------------------------- the landing (helper shape from content/OP-1)
def landing(p, floor=0.8, stairs=None, door=None, window=None, shelf=None, night=False):
    """the second-floor landing: wall, floorboards; stairs going down with a banister in front of them; Rosa's flat door;
    the closed old window; the long shelf at a grown-up's chest height with the row of old metal tubes."""
    w, h = p.w, p.h
    fy = h * floor
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{fy:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{fy - 4:.2f}" width="{w:.2f}" height="4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>',
         f'<rect x="0" y="{fy:.2f}" width="{w:.2f}" height="{h - fy:.2f}" fill="{FLOOR}"/>']
    for i in range(1, 7):
        o.append(f'<path d="M0,{fy + (h - fy) * i / 7:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.4"/>')
    if door is not None:
        dx, dw, open_ = door
        o.append(f'<rect x="{dx - 2:.2f}" y="{fy - 74:.2f}" width="{dw + 4:.2f}" height="74" fill="#f6f1e6" stroke="{INK}" stroke-width="0.6"/>')
        if open_:
            o.append(f'<rect x="{dx:.2f}" y="{fy - 72:.2f}" width="{dw:.2f}" height="72" fill="#3b3f46" stroke="{INK}" stroke-width="0.5"/>'
                     f'<path d="M{dx:.2f},{fy - 72:.2f} l{-dw * 0.35:.2f},4 v64 l{dw * 0.35:.2f},4 Z" fill="#7a5a3c" stroke="{INK}" stroke-width="0.5"/>')
        else:
            o.append(f'<rect x="{dx:.2f}" y="{fy - 72:.2f}" width="{dw:.2f}" height="72" fill="#7a5a3c" stroke="{INK}" stroke-width="0.5"/>'
                     f'<circle cx="{dx + dw - 4:.2f}" cy="{fy - 36:.2f}" r="1.2" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>')
    if window is not None:
        wx, wy, ww, wh = window
        sky = "#24304a" if night else "#d8ebf7"
        o.append(f'<rect x="{wx - 2.5:.2f}" y="{wy - 2.5:.2f}" width="{ww + 5:.2f}" height="{wh + 5:.2f}" fill="#d6c3a2" stroke="{INK}" stroke-width="0.6"/>'
                 f'<rect x="{wx:.2f}" y="{wy:.2f}" width="{ww:.2f}" height="{wh:.2f}" fill="{sky}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{wx + ww / 2:.2f},{wy:.2f} v{wh:.2f} M{wx:.2f},{wy + wh / 2:.2f} h{ww:.2f}" stroke="#d6c3a2" stroke-width="1.6"/>'
                 f'<path d="M{wx + ww / 2:.2f},{wy:.2f} v{wh:.2f} M{wx:.2f},{wy + wh / 2:.2f} h{ww:.2f}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<rect x="{wx - 4:.2f}" y="{wy + wh + 2.5:.2f}" width="{ww + 8:.2f}" height="2.6" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
        p.sill = (wx - 4, wy + wh + 2.5, ww + 8)
    if stairs is not None:
        tx, side = stairs
        x1 = w if side > 0 else 0
        o.append(f'<path d="M{tx:.2f},{fy:.2f} L{x1:.2f},{fy:.2f} L{x1:.2f},{h:.2f} L{tx:.2f},{h:.2f} Z" fill="#7d5a3a"/>')
        for i in range(4):
            yy = fy + 5 + i * 7
            o.append(f'<path d="M{tx + side * (2 + i * 5):.2f},{yy:.2f} H{x1:.2f}" stroke="{INK}" stroke-width="0.6"/>')
        o.append(f'<path d="M{tx:.2f},{fy - 30:.2f} L{x1:.2f},{fy - 30 + 24:.2f}" stroke="{FLOOR_D}" stroke-width="2.6" stroke-linecap="round"/>')
        for i in range(8):
            bx = tx + side * (2 + i * 4.2)
            if (x1 - bx) * side < 0:
                break
            yt = fy - 30 + 24 * (bx - tx) / (x1 - tx)
            o.append(f'<path d="M{bx:.2f},{yt:.2f} V{fy + i * 2:.2f}" stroke="{FLOOR_D}" stroke-width="1.1"/>')
        o.append(f'<rect x="{tx - side * 1.5 - 1.5:.2f}" y="{fy - 33:.2f}" width="3" height="34" fill="{FLOOR_D}" stroke="{INK}" stroke-width="0.4"/>')
    p.raw("".join(o))
    if shelf is not None:
        p.raw(tube_shelf(*shelf))
    return fy


# the row of old metal tubes: heights (mm at scale 1), in an unordered row; tube index 5 is the shortest
TUBES = [34, 22, 40, 27, 31, 14, 37, 19]
SHORT = TUBES.index(min(TUBES))


def tube_shelf(x0, ytop, wid, s=1.0, lid=False, sound=False):
    """the long shelf (its top at ytop) with the eight old tubes standing on it, open at the top; returns markup.
    lid=True: the round lid on the shortest tube. sound=True: sound lines from the whole row with one '?'."""
    o = [f'<rect x="{x0:.2f}" y="{ytop:.2f}" width="{wid:.2f}" height="{2.6 * s:.2f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
         f'<path d="M{x0 + 3 * s:.2f},{ytop + 2.6 * s:.2f} l{2 * s:.2f},{6 * s:.2f} M{x0 + wid - 3 * s:.2f},{ytop + 2.6 * s:.2f} l{-2 * s:.2f},{6 * s:.2f}" stroke="{WOOD_D}" stroke-width="{1.2 * s:.2f}"/>']
    n = len(TUBES)
    pitch = (wid - 6 * s) / n
    tops = []
    for i, th in enumerate(TUBES):
        cx = x0 + 3 * s + pitch * (i + 0.5)
        r = min(pitch * 0.36, 3.0 * s)
        H = th * s
        o.append(f'<rect x="{cx - r:.2f}" y="{ytop - H:.2f}" width="{2 * r:.2f}" height="{H:.2f}" fill="{METAL}" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M{cx - r * 0.45:.2f},{ytop - H + 1:.2f} v{H - 2:.2f}" stroke="#d8dde2" stroke-width="{r * 0.35:.2f}"/>'
                 f'<ellipse cx="{cx:.2f}" cy="{ytop - H:.2f}" rx="{r:.2f}" ry="{r * 0.35:.2f}" fill="#3b4148" stroke="{INK}" stroke-width="0.4"/>')
        tops.append((cx, ytop - H, r))
        if lid and i == SHORT:
            o.append(f'<ellipse cx="{cx:.2f}" cy="{ytop - H - 0.4:.2f}" rx="{r + 0.9:.2f}" ry="{r * 0.45 + 0.4:.2f}" fill="#8d8f93" stroke="{INK}" stroke-width="0.45"/>')
    if sound:
        top = min(t[1] for t in tops)
        for j in range(3):
            yy = top - 4 - j * 3.2
            o.append(f'<path d="M{x0 + 6:.2f},{yy:.2f} q{wid / 8:.2f},-2.2 {wid / 4:.2f},0 t{wid / 4:.2f},0 t{wid / 4:.2f},0" fill="none" stroke="{PLUM}" stroke-width="0.6" stroke-linecap="round"/>')
    tube_shelf.tops = tops
    return "".join(o)


def wind(x, y, n=3, L=22, col="#9fb4c8"):
    return "".join(f'<path d="M{x:.2f},{y + i * 4:.2f} q{L / 3:.2f},-3 {L * 2 / 3:.2f},0 q{L / 6:.2f},2 {L / 3:.2f},-1" fill="none" stroke="{col}" stroke-width="0.8" stroke-linecap="round"/>' for i in range(n))


def qmark(x, y, size=7, col=PLUM):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="900" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.12:.2f}" paint-order="stroke">?</text>')


def note(x, y, s=1.0, col=INK):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.2f})"><ellipse cx="-1.1" cy="1.6" rx="1.35" ry="1.0" '
            f'transform="rotate(-20 -1.1 1.6)" fill="{col}"/><path d="M0.15,1.4 V-3.6 q1.6,0.9 2.4,2.4" fill="none" '
            f'stroke="{col}" stroke-width="0.45" stroke-linecap="round"/></g>')


def lid_disc(x, y, r=4.0):
    return (f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r * 0.55:.2f}" fill="#8d8f93" stroke="{INK}" stroke-width="0.5"/>'
            f'<ellipse cx="{x:.2f}" cy="{y - 0.5:.2f}" rx="{r * 0.6:.2f}" ry="{r * 0.3:.2f}" fill="#b8babd"/>')


def table_front(x0, x1, top, floor, depth=8.0):
    return (f'<path d="M{x0 + 3:.2f},{top - depth:.2f} H{x1 - 3:.2f} L{x1:.2f},{top:.2f} H{x0:.2f} Z" fill="#d2a873" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="3.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
            + "".join(f'<rect x="{lx:.2f}" y="{top + 3.2:.2f}" width="2.4" height="{max(0, floor - top - 3.2):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
                      for lx in (x0 + 3, x1 - 5.4)))


def table_cover(x0, x1, top, h=60):
    """the front of a table seen at child height: covers the sitters' legs (the children sit behind it)"""
    return (f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="3.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x0 + 1:.2f}" y="{top + 3.2:.2f}" width="{x1 - x0 - 2:.2f}" height="{h:.2f}" fill="#c99b64" stroke="{INK}" stroke-width="0.45"/>')


def device(p, who, xc, ytable, w):
    """the child's holder with its straws (CAD render cad-dev-<who>.svg) standing on a table top at ytable"""
    P = PTS[f"dev-{who}"]
    k = w / P["w"]
    y = ytable - k * max(P["base_l"][1], P["base_r"][1]) + 0.6
    p.img(F(f"cad-dev-{who}.svg"), xc - w / 2, y, w=w)
    return lambda key: (xc - w / 2 + k * P[key][0], y + k * P[key][1])


def device_held(p, top_xy, w, straw=1):
    """the holder held level by its two ends below the chin (CAD front render): the top of straw `straw` at top_xy"""
    P = PTS["dev-front"]
    k = w / P["w"]
    tx, ty = P[f"top{straw}"]
    x, y = top_xy[0] - k * tx, top_xy[1] - k * ty
    p.img(F("cad-dev-front.svg"), x, y, w=w)
    f = lambda key: (x + k * P[key][0], y + k * P[key][1])
    return f, k


def grip_hands(p, f, k, skin):
    o = ""
    for key in ("grip_l", "grip_r"):
        gx, gy = f(key)
        o += f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="{max(1.6, 10 * k):.2f}" fill="{skin}" stroke="{INK}" stroke-width="0.4"/>'
    p.raw(o)


SKIN = {"teo": "#7b4b2a", "mira": "#b57650", "pia": "#f2c9a0", "ines": "#e8b48e"}


def straws_lying(x, y, s, col, n=8, gap=1.15):
    """a child's eight cut straws lying on the table, side by side (lengths to scale), stripes on the left"""
    o = []
    for i in range(n):
        L = ORC["lengths_mm"][i] * s
        yy = y + i * gap
        o.append(f'<rect x="{x:.2f}" y="{yy:.2f}" width="{L:.2f}" height="0.55" rx="0.2" fill="#f3f6f9" stroke="{INK}" stroke-width="0.15"/>'
                 f'<rect x="{x + 20 * s:.2f}" y="{yy:.2f}" width="{max(0.6, 3 * s):.2f}" height="0.55" fill="{col}"/>')
    return "".join(o)


def holder_flat(p, xc, ytable, w):
    P = PTS["holder"]
    k = w / P["w"]
    y = ytable - k * max(P["base_l"][1], P["base_r"][1]) + 0.5
    p.img(F("cad-holder.svg"), xc - w / 2, y, w=w)


def guess_card(p, letter, x, y, w=24):
    """the guess card (the same drawing as the Guess first! card), held by its guesser: bottom edge at y"""
    m, w_, h_ = nest_svg(F(f"guess-{letter}.svg"), x - w / 2 + 1, y - w * 34 / 56 - 1, None, w - 2)
    p.raw(f'<rect x="{x - w / 2:.2f}" y="{y - w * 34 / 56 - 2:.2f}" width="{w:.2f}" height="{w * 34 / 56 + 2:.2f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' + m)
    return (x - w / 2, y - w * 34 / 56 - 2, x + w / 2, y)


def logbook_open(x, y, w, h, inner=""):
    return (f'<g><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + 0.8:.2f}" y="{y + 0.8:.2f}" width="{w / 2 - 1.1:.2f}" height="{h - 1.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="{x + w / 2 + 0.3:.2f}" y="{y + 0.8:.2f}" width="{w / 2 - 1.1:.2f}" height="{h - 1.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>{inner}</g>')


def printer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="30" height="26" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="3" y="3" width="24" height="17" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="10" y="4" width="10" height="2.4" fill="{MIST}"/><path d="M4,19 h22" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="26" cy="23" r="1.1" fill="{MIST}"/></g>')


def name_card(x, y, col):
    return (f'<path d="M{x:.2f},{y:.2f} l3,-4 h7 l3,4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + 4:.2f},{y - 2:.2f} h5" stroke="{col}" stroke-width="1.2"/>')


def puff(x, y, s=1.0):
    return f'<g fill="#ffffff" stroke="{MIST}" stroke-width="0.4">' + "".join(
        f'<circle cx="{x + dx * s:.2f}" cy="{y + dy * s:.2f}" r="{r * s:.2f}"/>' for dx, dy, r in ((-1.6, 0.4, 1.6), (0, -0.8, 1.9), (1.6, 0.6, 1.5))) + "</g>"


def sound_lines(x, y, s=1.0, n=2):
    return "".join(f'<path d="M{x + 1.6 * i * s:.2f},{y - 2.2 * s * (i + 1):.2f} q{2.4 * s * (i + 1):.2f},{1.6 * s * (i + 1):.2f} 0,{4.4 * s * (i + 1):.2f}" '
                   f'fill="none" stroke="{PLUM}" stroke-width="0.5" stroke-linecap="round" transform="rotate(-90 {x:.2f} {y:.2f})"/>' for i in range(n))


def blow_across(x, y, L=6):
    return (f'<path d="M{x - 1:.2f},{y:.2f} H{x + L:.2f}" stroke="{SKY}" stroke-width="0.55" stroke-dasharray="1 0.7"/>'
            f'<path d="M{x + L:.2f},{y - 1:.2f} l1.6,1 l-1.6,1 Z" fill="{SKY}"/>')


# ======================================================================= page 4: panels 1-4 (the landing)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).alt(
    "Night on the second-floor landing of Spindle Street, lit by one wall lamp. Below the closed landing window, a long shelf "
    "at a grown-up's chest height holds a row of eight old metal tubes, open at the top, each a different length. Curly wind "
    "lines come in at the edge of the old window frame and pass over the tube tops. Sound lines rise from the whole row "
    "together, with one question mark: no tube has sound lines of its own. Signora Rosa stands in her open flat door holding "
    "her grandson Luca's hand; Luca, in pyjamas, rubs his eyes. The stairs are on the far side, behind a banister.")
fy = landing(p, stairs=(68, 1), door=(4, 24, True), window=(32, 18, 30, 26), night=True)
p.raw(tube_shelf(28, 74, 40, 1.0, sound=True))
p.raw(wind(30, 20, 3, 14) + wind(40, 56, 2, 22))
p.raw(qmark(48, 40, 8))
p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="#1b2440" opacity="0.28"/>')
p.raw(f'<circle cx="80" cy="14" r="3" fill="#fff3b0" stroke="{INK}" stroke-width="0.4"/><path d="M80,6 v5" stroke="{INK}" stroke-width="0.5"/>')
p.char("rosa", "stand", "r", x=16, base=124, h=88)
luca(p, 34, 126, 46, face="l", pose="rub")
p.caption("On windy nights, the landing sings.", w=46)
p.fx("Hooo! Hooo! Eeeee!", 58, 30, size=5.4, rot=-6)
say(p, "luca", "Granny, that squeal woke me again!", x=40, y=58, w=32)

p = pg.panel(1).alt(
    "Next morning, the same landing in daylight. The window is closed and there are no wind lines. Teo, Pia and Mira stand on "
    "the flat landing floor in front of the shelf, away from the stairs. Teo looks up at the tubes through the Looker. "
    "Signora Rosa stands with them, Luca holding her hand. The tubes are quiet: no sound lines; no tube is marked.")
fy = landing(p, stairs=(78, 1), window=(18, 14, 32, 26))
p.raw(tube_shelf(10, 72, 46, 1.0))
p.char("rosa", "talk", "r", x=70, base=124, h=86)
luca(p, 84, 126, 40, face="l")
p.char("mira", "stand", "r", x=12, base=130, h=60)
p.char("pia", "stand", "r", x=28, base=131, h=56)
p.char("teo", "look", "l", x=46, base=132, h=56)
p.caption("Next morning, Signora Rosa shows Teo, Pia and Mira.", w=56)
say(p, "rosa", "Every tube is a different length.", x=58, y=30, w=34)

p = pg.panel(2).alt(
    "Rosa sweeps her open hand along the whole row of tubes, worried; her hand covers no single tube. Mira writes in her "
    "Logbook; Pia and Teo look up at the row from the floor. No tube is pointed out or marked.")
fy = landing(p, window=(28, 8, 30, 24))
p.raw(tube_shelf(14, 62, 60, 1.1))
p.char("rosa", "talk", "l", x=72, base=134, h=94)
p.char("mira", "write", "r", x=14, base=134, h=58)
p.char("pia", "think", "r", x=32, base=136, h=52)
p.char("teo", "stand", "r", x=48, base=138, h=48)
p.caption("It wakes her grandson Luca.", x=2.5, y=113, w=40)
say(p, "rosa", "One tube squeals.", x=18, y=58, w=26, auto=False)
say(p, "rosa", "The highest note of them all!", x=30, y=76, w=40, auto=False)

p = pg.panel(3).alt(
    "Signora Rosa holds up one round metal lid in her open hand, at her shoulder, away from the shelf; the lid is near no "
    "tube. Pia frowns at the row of tubes; Teo scratches his curls.")
fy = landing(p, stairs=(72, 1), window=(6, 12, 26, 22))
p.raw(tube_shelf(2, 64, 40, 1.0))
p.char("rosa", "talk", "l", x=58, base=126, h=90)
p.raw(lid_disc(*hands(58, 126, 90, "talk-l"), 4.6))
p.char("pia", "think", "r", x=12, base=134, h=56)
p.char("teo", "think", "r", x=38, base=136, h=52)
say(p, "rosa", "The caretaker left one lid.", x=70, y=16, w=30)
say(p, "pia", "But which tube squeals?", x=14, y=70, w=24)
pg.save(F("comic-1.svg"))
pg1 = pg

# ======================================================================= page 5: panels 5-8
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).alt(
    "The same landing. Signora Ines arrives at the top of the stairs, one hand on the banister, and steps onto the flat landing "
    "floor. Teo waves her over from the shelf; Mira stands beside him. Signora Rosa stands with the children at the shelf. "
    "Coil sits on the closed windowsill. No sound lines from the tubes.")
fy = landing(p, stairs=(60, 1), window=(8, 12, 26, 22))
p.raw(tube_shelf(2, 66, 40, 1.0))
p.coil("surprised", x=14, base=p.sill[1] + 0.2, h=7)
p.char("ines", "talk", "l", x=72, base=124, h=92)
p.char("rosa", "stand", "r", x=8, base=124, h=78)
p.char("teo", "point", "r", x=30, base=132, h=54)
p.char("mira", "talk", "r", x=46, base=134, h=58)
p.caption("Coil comes too.", x=40, y=3, w=40)
say(p, "teo", "No wind today!", x=30, y=48, w=30)
say(p, "mira", "Nobody can hear it.", x=56, y=66, w=24)

p = pg.panel(1).alt(
    "Teo, standing on the floor, looks up at the open top of the tallest tube through the Looker. Mira taps the bottom of a "
    "tube with one knuckle. Signora Ines stands beside them, hands in her coverall pockets. No sound lines.")
fy = landing(p, window=(46, 6, 26, 20))
p.raw(tube_shelf(6, 70, 70, 1.25))
p.char("ines", "ask", "l", x=76, base=136, h=96)
p.char("teo", "look", "r", x=14, base=140, h=60)
p.char("mira", "point", "r", x=36, base=140, h=60)
say(p, "mira", "Open at the top, closed at the bottom.", x=22, y=70, w=32)
say(p, "ines", "What makes one tube high, another low?", x=60, y=36, w=34)

p = pg.panel(2).alt(
    "Mira opens her Logbook at a small sketch of a water clock: a bottle, a float and a pointer. Pia, beside her, points at a "
    "jar of old straws on the windowsill; Signora Ines holds up a new, closed packet of straws from her bag. Nothing about notes.")
fy = landing(p, window=(62, 30, 22, 40))
sx_, sy_ = p.sill[0] + 9, p.sill[1]
p.raw(f'<rect x="{sx_:.2f}" y="{sy_ - 8:.2f}" width="6" height="8" rx="1" fill="#eaf4fb" stroke="{INK}" stroke-width="0.4"/>'
      + "".join(f'<path d="M{sx_ + 1.2 + i * 1.2:.2f},{sy_ - 7:.2f} l{(i - 1.5) * 0.6:.2f},-7" stroke="{c}" stroke-width="0.8"/>' for i, c in enumerate((CORAL, SKY, LEAF, SUN))))
p.char("ines", "ask", "r", x=14, base=128, h=92)
ix, iy = 14 + 0.204 * 92, 128 - 0.55 * 92
p.raw(f'<rect x="{ix - 1:.2f}" y="{iy - 13:.2f}" width="9" height="13" rx="1" fill="#f6f2e8" stroke="{INK}" stroke-width="0.45"/>'
      + "".join(f'<path d="M{ix + 0.4 + i * 1.6:.2f},{iy - 11:.2f} v10" stroke="{MIST}" stroke-width="0.5"/>' for i in range(4)))
p.char("pia", "point", "r", x=50, base=sy_ + 0.37 * 54 + 2, h=54)
p.char("mira", "write", "r", x=36, base=138, h=62)
mx, my = hands(36, 138, 62, "build")
# the water clock sketch, big enough to read (r1 D): bottle, water level, float, pointer on a scale
bx, by = mx - 12.5, my - 15.5
clock = (f'<path d="M{bx:.2f},{by:.2f} h6 v13 h-6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<path d="M{bx + 0.2:.2f},{by + 7:.2f} h5.6 v5.8 h-5.6 Z" fill="#9fd0ee"/>'
         f'<path d="M{bx:.2f},{by + 7:.2f} h6" stroke="{SKY}" stroke-width="0.5"/>'
         f'<ellipse cx="{bx + 3:.2f}" cy="{by + 6.6:.2f}" rx="1.6" ry="0.7" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
         f'<path d="M{bx + 3:.2f},{by + 6:.2f} V{by - 1.2:.2f} h4.2" fill="none" stroke="{CORAL}" stroke-width="0.5"/>'
         + "".join(f'<path d="M{bx + 8.2:.2f},{by + 0.5 + i * 2.4:.2f} h2" stroke="{INK}" stroke-width="0.3"/>' for i in range(5))
         + f'<path d="M{bx + 3:.2f},{by + 13.6:.2f} v1.2" stroke="{SKY}" stroke-width="0.6"/>')
p.raw(logbook_open(mx - 14, my - 18, 28, 18, clock))
p.caption("In the water clock, less water made the pointer drop more slowly.", w=70)
say(p, "mira", "I remember!", x=14, y=84, w=24)
say(p, "pia", "Straws are little tubes. Let's try straws!", x=66, y=88, w=28)

p = pg.panel(3).bg("humroom", pan=0.05, zoom=1.15).alt(
    "The Hum Room, the next day. On the table: three printed holders, each with 8 cut straws of different lengths lying beside "
    "it, each child's straws with a stripe of their own colour (Teo blue, Pia green, Mira orange), and a name card at each "
    "place. The printer stands in the far corner, finished and still. Teo reaches for a straw, then stops himself, both hands "
    "up. Mira and Pia sit at the table. Signora Ines stands at the table. No straw is in a socket; no note symbol; no scissors.")
p.raw(printer(62, 56, 0.75))
p.char("ines", "stand", "l", x=80, base=118, h=84)
p.char("mira", "stand", "r", x=14, base=118, h=58)
p.char("pia", "stand", "r", x=36, base=120, h=54)
p.char("teo", "surprised", "r", x=58, base=122, h=56)
top = 118.0
p.raw(table_front(1, 88, top, 140, 11))
for i, (who, xc) in enumerate((("mira", 16), ("pia", 43), ("teo", 70))):
    holder_flat(p, xc, top - 6, 22)
    p.raw(straws_lying(xc - 9, top - 4.6, 0.11, COLS[who], gap=0.5))
    p.raw(name_card(xc + 6, top - 0.4, COLS[who]))
p.caption("Ines printed holders and cut straws.", w=56)
say(p, "teo", "First we guess. Then we go!", x=50, y=34, w=30)
pg.save(F("comic-2.svg"))
pg2 = pg

# ======================================================================= page 6: panels 9-12 (short panels; Guess first! below)
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=172, first=9)
TB = 76.0     # the table's front edge: the children sit behind it
p = pg.panel(0).bg("humroom", pan=0.3, zoom=1.6).alt(
    "The Hum Room table. Each child sits at their own holder; the straws still lie beside the holders. Signora Ines stands "
    "at the table. Teo holds up his guess card A: the row of straws with a ring round the longest one. No note symbol.")
p.char("ines", "ask", "r", x=12, base=96, h=70)
p.char("teo", "build", "l", x=70, base=82, h=60)
p.raw(table_cover(0, 89, TB, 12))
CB = guess_card(p, "a", 70, 75, 20)
say(p, "ines", "Which straw will sing the highest note?", x=24, y=10, w=44)
say(p, "teo", "My guess: the longest straw!", x=42, y=31, w=36, avoid=[CB], auto=False)
say(p, "teo", "Biggest is loudest!", x=34, y=51, w=26, avoid=[CB], auto=False)

p = pg.panel(1).bg("humroom", pan=0.55, zoom=1.6).alt(
    "Mira holds up her guess card B: the same row of straws with '=' signs between them. Signora Ines at the table. No note symbol.")
p.char("ines", "stand", "l", x=80, base=96, h=70)
p.char("mira", "build", "r", x=26, base=84, h=62)
p.raw(table_cover(0, 89, TB, 12))
CB = guess_card(p, "b", 26, 75, 20)
say(p, "mira", "My guess: they all sing the same.", x=52, y=14, w=28, avoid=[CB])
say(p, "mira", "They're all the same straws.", x=52, y=40, w=26, avoid=[CB])

p = pg.panel(2).bg("humroom", pan=0.15, zoom=1.6).alt(
    "Pia holds up her guess card C: the row of straws with a ring round the shortest one; a tiny mouse is drawn in the corner "
    "of her card. Mira and Teo look at it. Signora Ines at the table. No note symbol.")
p.char("ines", "stand", "r", x=8, base=96, h=70)
p.char("mira", "stand", "l", x=70, base=94, h=54)
p.char("teo", "stand", "l", x=84, base=96, h=50)
p.char("pia", "build", "r", x=30, base=84, h=60)
p.raw(table_cover(0, 89, TB, 12))
b = CB = guess_card(p, "c", 30, 75, 20)
p.raw(f'<g transform="translate({b[0] + 2.6:.2f},{b[1] + 2.6:.2f})"><ellipse cx="0" cy="0" rx="1.6" ry="1" fill="{MIST}"/>'
      f'<circle cx="-1.4" cy="-0.8" r="0.6" fill="{MIST}"/><path d="M1.5,0 q1.5,0 1.6,-1.2" fill="none" stroke="{MIST}" stroke-width="0.25"/></g>')
say(p, "pia", "My guess: the shortest straw.", x=36, y=9, w=34, avoid=[CB])
say(p, "pia", "Small things squeak, like a mouse!", x=14, y=30, w=24, avoid=[CB])

p = pg.panel(3).bg("humroom", pan=0.9, zoom=1.6).alt(
    "The three children tap fists above the table, their cards on the table. The straws still lie beside the holders. "
    "Signora Ines stands by the table. Coil waits on the table. No straw is played; no result.")
p.char("ines", "stand", "l", x=80, base=96, h=70)
p.char("mira", "cheer", "r", x=14, base=92, h=56)
p.char("pia", "cheer", "r", x=34, base=94, h=54)
p.char("teo", "cheer", "l", x=54, base=94, h=54)
p.raw(table_cover(0, 89, TB, 12))
p.coil("wait", x=70, base=TB, h=6)
p.caption("Your turn!", x=3, y=3)
say(p, "teo", "Go!", x=66, y=30, w=12)
pg.save(F("comic-3.svg"))
pg3 = pg


def why_bubble(x, y, w, h):
    """panel 18's thought bubble: the long and the short straw with one wave shape each and their wobble traces (no words)"""
    o = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
    for sx, L, cyc in ((x + 7, h - 8, 2), (x + w / 2 + 5, (h - 8) / 2, 4)):
        yb = y + h - 3
        yt = yb - L
        rw = 2.4
        o.append(f'<rect x="{sx - rw:.2f}" y="{yt:.2f}" width="{2 * rw:.2f}" height="{L:.2f}" fill="#eaf2fa" stroke="{INK}" stroke-width="0.4"/>'
                 f'<path d="M{sx - rw - 0.8:.2f},{yb:.2f} h{2 * rw + 1.6:.2f}" stroke="{INK}" stroke-width="1.2"/>')
        pts = [(sx + s_ * (rw - 0.5) * math.sin(u / 20 * math.pi / 2), yb - u / 20 * L) for s_ in (1, -1) for u in (range(21) if s_ > 0 else range(20, -1, -1))]
        o.append('<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="#9cc8ec" stroke="{SKY}" stroke-width="0.3"/>')
        tx0, tw = sx + rw + 2, w / 2 - rw - 6
        tr = [(tx0 + j / 80 * tw, yt + 3 - 2.2 * math.sin(2 * math.pi * cyc * j / 80)) for j in range(81)]
        o.append('<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in tr) + f'" fill="none" stroke="{PLUM}" stroke-width="0.45"/>')
    o.append(f'<circle cx="{x - 2:.2f}" cy="{y + h - 4:.2f}" r="1.3" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
             f'<circle cx="{x - 4.5:.2f}" cy="{y + h - 1:.2f}" r="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    return "".join(o)


def player(p, who, x, base, h, straw=1, w=None, face="r", pose="stand", table=122.0):
    """a child holding their holder level by its two ends below the chin, the top of straw `straw` at the lower lip;
    the feet line is chosen so the whole holder shows above the table's edge (base is ignored)"""
    from comic import HEADS
    w = w or 0.26 * h
    mu = HEADS[who]["mouth"][1]
    base = (table - 2 - 0.98 * w) + h * (190 - mu) / 200
    p.char(who, pose, face, x=x, base=base, h=h)
    m = [c for c in p.chars if c["who"] == who][-1]["mouth"]
    f, k = device_held(p, (m[0], m[1] + 0.012 * h), w, straw=straw)
    grip_hands(p, f, k, SKIN[who])
    return f, m


# ======================================================================= page 11: panels 13-16
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.5).alt(
    "The Hum Room table. Teo holds his holder by its two ends below his chin, lips closed round the top of straw 1. One small "
    "puff cloud at his lips; no music note. Signora Ines sits at the table beside him. Pia and Mira watch.")
p.char("ines", "stand", "l", x=80, base=126, h=86)
p.char("pia", "stand", "r", x=10, base=124, h=58)
f, m = player(p, "teo", 44, 142, 100)
p.raw(puff(m[0] + 5, m[1] - 3, 1.0))
p.raw(table_cover(0, 89, 122, 10))
p.fx("Pfff!", m[0] + 12, m[1] - 12, size=6)
say(p, "teo", "Only a puff. No note!", x=24, y=18, w=24)

p = pg.panel(1).bg("humroom", pan=0.7, zoom=1.5).alt(
    "Signora Ines turns one flat hand over the top of her other fist, like wind passing over a tube top (a gesture, no straw). "
    "Mira holds her holder below her chin, the top of her straw 1 resting lightly against her lower lip, and blows a thin "
    "stream across the top (a small dashed arrow passes over the opening). One music-note symbol above her straw.")
p.char("ines", "talk", "r", x=18, base=124, h=88)
ix, iy = hands(18, 124, 88, "talk-r")
p.raw(f'<path d="M{ix - 2:.2f},{iy - 4:.2f} q4,-4 9,-1" fill="none" stroke="{SKY}" stroke-width="0.6" stroke-dasharray="1 0.7"/>')
f, m = player(p, "mira", 62, 144, 100, face="l")
t1 = f("top1")
p.raw(blow_across(t1[0] - 1, t1[1] - 0.6, 5) + note(t1[0] + 22, t1[1] - 6, 1.4))
p.raw(table_cover(0, 89, 122, 10))
say(p, "ines", "Where does the wind go on the tubes?", x=30, y=14, w=34)
p.fx("Hooo!", 74, 52, size=5.5)
say(p, "mira", "Across the top!", x=66, y=34, w=22)

p = pg.panel(2).bg("humroom", pan=0.2, zoom=1.4).alt(
    "All three children play, holders below their chins, each blowing across the top of their own straw. Above Teo's holder, "
    "a little staff: straw 1 with a low note, straw 8 with a high note (the straw-8 note higher). Pia counts on her fingers: three.")
p.char("pia", "cheer", "r", x=10, base=126, h=56)
player(p, "mira", 30, 128, 58, straw=1)
f, m = player(p, "teo", 62, 142, 90, face="l")
sx, sy = 66, 40
p.raw(f'<rect x="{sx:.2f}" y="{sy:.2f}" width="20" height="12" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      + "".join(f'<path d="M{sx + 1:.2f},{sy + 2.5 + i * 2:.2f} h18" stroke="{MIST}" stroke-width="0.25"/>' for i in range(4))
      + note(sx + 5, sy + 8.0, 0.9) + note(sx + 14, sy + 3.5, 0.9)
      + f'<text x="{sx + 4.5:.2f}" y="{sy + 17.4:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">1</text>'
      + f'<text x="{sx + 14:.2f}" y="{sy + 17.4:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">8</text>')
p.raw(table_cover(0, 89, 122, 10))
p.caption("Straw 1, straw 8, three times each. Then all eight.", w=56)
say(p, "pia", "The shortest sings the highest!", x=22, y=46, w=28)
say(p, "teo", "Not the longest. I was wrong!", x=50, y=66, w=28)

p = pg.panel(3).bg("humroom", pan=0.85, zoom=1.6).alt(
    "Mira at the table, her Logbook open at her '=' guess card. She holds her rubber just above it, not touching it yet, lips "
    "pressed together. Signora Ines sits beside her, one hand on the table.")
p.char("ines", "talk", "l", x=76, base=130, h=88)
p.char("mira", "worry", "r", x=30, base=152, h=100)
mx, my = hands(30, 152, 100, "build")
p.raw(f'<rect x="{mx + 6:.2f}" y="{my - 8:.2f}" width="13" height="8.5" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      + f'<svg x="{mx + 6.5:.2f}" y="{my - 7.6:.2f}" width="12" height="7.5" viewBox="0 0 56 34">' + open(F("guess-b.svg")).read().split(">", 1)[1].rsplit("</svg>", 1)[0] + "</svg>")
say(p, "mira", "All the same? No.", x=22, y=14, w=24)
say(p, "ines", "What did it teach you?", x=66, y=26, w=26)
say(p, "mira", "Each length has its own note.", x=24, y=40, w=26)
pg.save(F("comic-4.svg"))
pg4 = pg

# ======================================================================= page 12: panels 17-20
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("humroom", pan=0.5, zoom=1.5).alt(
    "Mira lowers the rubber and writes on the back page of her Logbook, headed with a star (her Best Wrong Guesses page): "
    "'all the same: no', with a tiny row of straws. Teo, beside her, blows across his straw 1 a little harder, once: bigger "
    "sound lines, the same single note symbol. Signora Ines sits with them.")
p.char("ines", "stand", "l", x=84, base=124, h=84)
p.char("mira", "write", "r", x=18, base=134, h=74)
mx, my = hands(18, 134, 74, "build")
p.raw(f'<path d="M{mx + 4:.2f},{my - 6:.2f} l1,2 2,0.2 -1.6,1.4 0.5,2.2 -1.9,-1.2 -1.9,1.2 0.5,-2.2 -1.6,-1.4 2,-0.2 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/>')
f, m = player(p, "teo", 58, 144, 90, face="l")
t1 = f("top1")
p.raw(blow_across(t1[0] - 1, t1[1] - 0.5, 5) + sound_lines(t1[0] + 3, t1[1] - 6, 1.6, 3) + note(t1[0] + 10, t1[1] - 14, 1.3))
p.raw(table_cover(0, 89, 122, 10))
p.caption("Mira keeps her guess on her Best Wrong Guesses page.", w=60)
say(p, "teo", "Biggest? No: harder is louder!", x=64, y=34, w=28)

p = pg.panel(1).bg("humroom", pan=0.25, zoom=1.5).alt(
    "Teo holds his holder below his chin, straw 8 at his lip, thinking. A thought bubble beside him shows a long straw and a "
    "short straw, each with one wave shape inside from the closed bottom to the open top (the short one half as long), and "
    "beside each top a wobble trace over the same time: slow and wide for the long straw, fast and tight for the short one. "
    "Pia and Mira listen. Signora Ines sits at the table.")
p.char("ines", "stand", "r", x=8, base=108, h=66)
p.char("pia", "stand", "r", x=20, base=116, h=52)
f, m = player(p, "teo", 48, 0, 84, straw=8, pose="think")
p.raw(why_bubble(50, 6, 34, 26))
p.raw(table_cover(0, 89, 122, 10))
say(p, "teo", "The air inside wobbles!", x=74, y=50, w=24)
say(p, "teo", "In short straws it wobbles faster.", x=76, y=86, w=24)
say(p, "pia", "The shortest straw sang the highest note.", x=17, y=108, w=28)

p = pg.panel(2).alt(
    "The landing at dusk, the window closed. Everyone stands on the flat landing floor, away from the stairs. Signora Ines, "
    "standing on the floor with no stool, puts the round lid on the shortest tube. Mira cheers; Signora Rosa and Luca "
    "watch. Faint wind lines start at the gap in the window frame.")
fy = landing(p, stairs=(76, 1), window=(8, 8, 30, 24), night=True)
p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="#5a4a7a" opacity="0.15"/>')
sh = tube_shelf(2, 84, 52, 1.25, lid=True)
lx, ly, lr = tube_shelf.tops[SHORT]
p.raw(sh + wind(40, 12, 2, 10))
IH, IB = 88, 130
p.char("ines", "ask", "r", x=lx - 0.204 * IH, base=IB, h=IH)
# pre-review: Mira stands ON the landing floor (she floated on the wall, her pointing hand on the wrong tube; on the
# floor her hand could only meet Ines's arm), so she cheers instead of pointing; Ines's hand at the lid carries the action.
p.char("mira", "cheer", "l", x=lx + 0.34 * 56 + 4, base=ly + 0.47 * 56 + 14, h=56)
p.char("rosa", "stand", "r", x=8, base=130, h=72)
luca(p, 22, 132, 38, face="r")
p.caption("That windy night, nothing squealed. Luca slept.", x=46, y=3, w=40)
say(p, "mira", "So the shortest tube gets the lid!", x=66, y=40, w=30)

p = pg.panel(3).alt(
    "Next morning on the landing, Luca sits on the flat landing floor by Rosa's door with a toy guitar: a small box with one "
    "rubber band stretched over it. He plucks the band with one fingertip, the box on his lap, his face away from it; one note "
    "symbol. Signora Rosa stands in her doorway, within reach. Coil sits beside the guitar, antennae a question mark. No hand "
    "presses or shortens the band.")
fy = landing(p, door=(50, 26, True))
p.char("rosa", "stand", "l", x=63, base=110, h=82)
luca(p, 30, 122, 46, face="l", pose="sit")
p.raw(f'<rect x="34" y="100" width="18" height="10" rx="1.5" fill="#c98a4a" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="43" cy="105" r="2.4" fill="#5e3b20" stroke="{INK}" stroke-width="0.35"/>'
      f'<path d="M35,104.6 H51" stroke="{CORAL}" stroke-width="0.6"/>')
p.raw(note(46, 90, 1.3))
p.coil("question", x=18, base=124, h=8)
p.fx("Plink!", 52, 84, size=5.4)
say(p, "luca", "Always the same note!", x=20, y=40, w=26)
p.caption("How can one rubber band play high and low?", x=30, y=3, w=56)
pg.save(F("comic-5.svg"))
pg5 = pg


# ======================================================================= cover, facts, map, tiles, activity, who's who
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).alt(
        "The landing of Spindle Street in daylight, the window closed. On the long shelf below the window: a row of eight old "
        "metal tubes, open at the top, each a different length, and beside them a printed holder with its eight cut straws, "
        "their tops stepping down from left to right. Teo, Pia and Mira stand on the landing floor and look at the tubes; Signora "
        "Ines stands with them. Coil sits on the windowsill with a question mark. No sound lines and no music notes on any tube "
        "or straw; no lid on any tube.")
    fy = landing(p, floor=0.82, stairs=(150, 1), window=(36, 12, 50, 34))
    p.raw(tube_shelf(14, 76, 96, 1.6))
    P = PTS["dev-teo"]
    w = 38
    k = w / P["w"]
    p.raw(f'<rect x="104" y="76" width="44" height="{2.6 * 1.6:.2f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
          f'<path d="M142,{76 + 4.2:.2f} l-3,9.6" stroke="{WOOD_D}" stroke-width="1.9"/>')
    p.img(F("cad-dev-teo.svg"), 124 - w / 2, 76 - k * max(P["base_l"][1], P["base_r"][1]) + 0.6, w=w)
    p.coil("question", x=48, base=p.sill[1] + 0.2, h=9)
    p.char("ines", "stand", "l", x=168, base=146, h=118)
    p.char("mira", "stand", "l", x=52, base=150, h=70)
    p.char("teo", "look", "l", x=78, base=150, h=64)
    p.char("pia", "point", "l", x=104, base=150, h=66)
    pg.save(F("cover.svg"))


def facts():
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "39 min (6–8) · 49 min (9–12)"),
            (["icon-difficulty-2"], "difficulty 2")]
    right = [(["icon-print-hours"], f"print about {ORC['printed_h_rounded']:.1f} h, {ORC['mass']:.0f} g (estimate)"),
             (["arc-4"], "builds on: a change in level"), ([], "changes a speed"),
             (["icon-warning"], "Grown-up: page 2 first")]
    pg = ComicPage("Facts", h=44, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells, dy in ((3, left, 11.0), (80, right, 8.6)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 1.5 + r * dy
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 8.5, y, 8)
            p.raw(f'<text x="{x + 9.5 + 8.5 * max(0, len(icons) - 1):.1f}" y="{y + 5.6:.1f}" font-family="{FONT}" font-size="4.0" '
                  f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="35" y="41.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def mapmark():
    pg = ComicPage("Mark the map", h=34, w=70, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.0).alt(
        "The journey map on the wall: circle 14, circle 15 and circle 16 on a dotted trail. Pia points at circle 15. In circle 15 "
        "the worked example: a tiny row of straws, long to short, with one music note. The trail from circle 15 to circle 16 is "
        "coloured in, and Coil arrives last along it.")
    C = {15: (36, 17), 16: (61, 21)}
    p.raw(f'<path d="M20,6 Q26,10 30,12" fill="none" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.6 1.2"/>'
          f'<path d="M36,16 Q50,26 61,21" fill="none" stroke="{SUN}" stroke-width="2.4" stroke-linecap="round"/>')
    for n, (x, y) in C.items():
        p.raw(f'<circle cx="{x}" cy="{y}" r="{8 if n == 15 else 5.5}" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{"" if n == 15 else "1.4 1"}"/>')
    p.raw(f'<text x="61" y="22.6" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{MIST}">16</text>'
          f'<text x="36" y="6.4" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">15</text>')
    for i in range(6):
        h = 9 - i * 1.2
        p.raw(f'<rect x="{31.2 + i * 1.7:.2f}" y="{21 - h:.2f}" width="1.1" height="{h:.2f}" fill="#f3f6f9" stroke="{INK}" stroke-width="0.25"/>')
    p.raw(f'<rect x="30.4" y="21" width="11.6" height="1.2" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/>' + note(40.5, 12.0, 0.8))
    p.coil("trail", x=50, base=27, h=6)
    p.char("pia", "point", "r", x=9, base=34.5, h=34)    # her pointing hand at circle 15 (hands(): x + 0.42 h, base - 0.37 h)
    pg.save(F("mapmark.svg"))
    hx, hy = hands(9, 34.5, 34, "point-r")
    print(f"mapmark: Pia's hand at ({hx:.1f}, {hy:.1f}); circle 15 at {C[15]}")


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 30" width="80mm" height="30mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    bg = lambda c: f'<rect x="0" y="0" width="80" height="30" fill="{c}" stroke="none"/>'
    body = (bg("#eef6fb") + f'<rect x="0" y="25" width="80" height="5" fill="{WOOD}" stroke="none"/>'
            f'<path d="M34,25 v-13 q0,-3 3,-5 v-3 h6 v3 q3,2 3,5 v13 Z" fill="#e8f3fb" stroke="{INK}"/>'
            f'<path d="M34.3,24.6 v-7 h11.4 v7 Z" fill="#8ec1ea" stroke="none"/>'
            f'<path d="M24,3 H48" stroke="{SKY}" stroke-dasharray="1.4 1"/><path d="M48,1.8 l2.2,1.2 l-2.2,1.2 Z" fill="{SKY}"/>'
            + note(56, 6, 1.4))
    tile("life-bottle.svg", body, "A plastic bottle with some water in it stands on a table; a dashed arrow passes across its open top; one music note. No person.")
    body = (bg("#f7f1e3") + f'<g transform="rotate(-12 40 15)"><rect x="10" y="12" width="60" height="5" rx="2.4" fill="#e9d3a8"/>'
            f'<path d="M10,13 h-4 l-2,1.5 l2,1.5 h4" fill="#e9d3a8"/>'
            + "".join(f'<circle cx="{24 + i * 6}" cy="14.5" r="1" fill="{INK}"/>' for i in range(6)) + "</g>"
            f'<g fill="{SKIN_L}"><rect x="22" y="6" width="9" height="6" rx="2.5"/><rect x="45" y="15" width="10" height="6" rx="2.5"/>'
            f'<rect x="51" y="9" width="2.2" height="5" rx="1"/><rect x="55" y="8" width="2.2" height="5" rx="1"/></g>')
    tile("life-recorder.svg", body, "A recorder held by two hands, cut at the wrist; two fingers near its bottom end are lifted off their holes.")
    body = (bg("#eef6fb") + f'<path d="M10,6 L40,1 L70,6 Z" fill="#c98a4a"/><path d="M22,9 H58" stroke-width="0.8"/>'
            + "".join(f'<path d="M{25 + i * 6},6.5 V9"/><rect x="{24 + i * 6}" y="9" width="2" height="{18 - i * 2.4:.1f}" rx="0.8" fill="{METAL}"/>' for i in range(6))
            + f'<path d="M4,14 q5,-2 9,0 M4,18 q5,-2 9,0" fill="none" stroke="#9fb4c8"/>')
    tile("life-chimes.svg", body, "Wind chimes under a porch roof: six metal rods of different lengths hang from a bar; wind lines beside them.")
    cols = [CORAL, SUN, LEAF, SKY, PLUM, ORANGE, CORAL]
    body = (bg("#f7f1e3") + f'<path d="M8,12 L72,16 M8,26 L72,22" stroke="{WOOD_D}" stroke-width="1.2"/>'
            + "".join(f'<rect x="{10 + i * 8.6:.1f}" y="{9 + i * 0.6:.1f}" width="7" height="{20 - i * 1.9:.1f}" rx="1" fill="{cols[i]}"/>' for i in range(7))
            + f'<path d="M30,4 L48,13" stroke-width="1"/><circle cx="49" cy="13.5" r="1.8" fill="#ffffff"/>')
    tile("life-xylophone.svg", body, "A xylophone: seven wooden bars of different lengths in a row on a frame, a beater resting on it.")


def activity():
    import activities as A

    def long_straw(cx, cy, s, rot=0.0):
        return (f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot:.1f})"><rect x="{-s * 0.7:.2f}" y="-0.8" width="{s * 1.4:.2f}" '
                f'height="1.6" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/></g>')

    def short_straw(cx, cy, s, rot=0.0):
        return (f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot:.1f})"><rect x="{-s * 0.3:.2f}" y="-0.8" width="{s * 0.6:.2f}" '
                f'height="1.6" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/></g>')

    def scene(p):
        p.bg("street", pan=0.55, zoom=1.0)
        p.char("ines", "stand", "r", x=14, base=97, h=66)
        p.char("teo", "stand", "r", x=46, base=88, h=40)
        p.char("pia", "stand", "r", x=64, base=88, h=40)
        p.char("mira", "stand", "l", x=84, base=88, h=42)
        p.raw(table_front(34, 98, 78, 97, 6))
        for xc in (46, 64, 84):
            p.raw(f'<rect x="{xc - 6:.1f}" y="73.5" width="12" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')   # holders, straws put away
        p.char("rosa", "stand", "l", x=124, base=97, h=60)
        luca(p, 106, 97, 30, face="r", pose="sit")
        p.raw(f'<rect x="109" y="86" width="9" height="5" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M109.5,88.4 H117.5" stroke="{INK}" stroke-width="0.4"/>')
        p.raw(f'<path d="M130,88 h8 l-1,8 h-6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        p.coil("idle", x=134, base=88, h=5)
    A.find_and_count(F("activity.svg"), scene, [A.Item(long_straw, 5, "long straws", size=8.0), A.Item(short_straw, 6, "short straws", size=8.0)],
                     h=100, seed=7, avoid=[(32, 60, 70, 40)], title="Find and count",
                     task="find the hidden long straws and short straws in the courtyard on a music afternoon and count them")


def whos_who():
    """who's who for page 2: the six library characters through tools/whoswho.py's own layout code, plus Luca (drawn
    here), so the strip names everyone the comic draws."""
    from comic import check_names
    import whoswho as WW
    cast = check_names([(4, pg1), (5, pg2), (6, pg3), (11, pg4), (12, pg5)], item="AC-1", extra={"luca": ["Luca"]})
    order = [c for c in ["teo", "pia", "mira", "coil", "ines", "rosa"] if c in cast]
    roles = {"rosa": "neighbour"}
    # the strip goes to a temporary file (tools/l10n.py takes its roles as ww.* units and skips that file); its text is
    # wrapped in CDATA (same rendering) so that the label scan of the final whoswho.svg sees only Luca's lines below,
    # which then get translation units of their own (fig.whoswho.*): before, "Rosa's grandson" printed in English.
    base, h = WW.whoswho(order, F(".whoswho-base.svg"), roles=roles, w=158.0)
    out = F("whoswho.svg")
    import re
    import html
    t = re.sub(r"(<text\b[^>]*>)([^<]*)(</text>)", lambda m: m.group(1) + "<![CDATA[" + html.unescape(m.group(2)) + "]]>" + m.group(3),
               open(base, encoding="utf-8").read())
    os.remove(base)
    # append Luca on the right in the same style (head in a round tint frame, name, role)
    r = 6.6
    cx, x0 = 172.0, 160.0
    from types import SimpleNamespace
    q = SimpleNamespace(raws=[], chars=[])
    head = []

    class _P:
        def __init__(self):
            self.chars, self.layers = [], []

        def raw(self, s):
            head.append(s)
    luca(_P(), 0, 0, 1)   # warm-up: nothing kept
    head.clear()
    pp = _P()
    k = 2 * r / 70.0
    luca(pp, 0, 0, 200 * k * 1.0, face=None)
    g = "".join(head)
    uid = "wwluca"
    luca_head = (f'<clipPath id="{uid}"><circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}"/></clipPath>'
                 f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="#fff1c2"/>'
                 f'<g clip-path="url(#{uid})"><g transform="translate({cx:.2f},{1 + r + 190 * k - 66 * k + 0.5:.2f})">{g}</g></g>'
                 f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    ty = 1 + 2 * r + 1.4 + 4.2 * 0.9
    txt = (f'<text x="{cx:.2f}" y="{ty:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.20" font-weight="700" fill="{INK}">Luca</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">Rosa\'s</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12 + 3.9 * 1.18:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">grandson</text>')
    import re
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
    hh = max(float(vb.group(2)), ty + 4.2 * 1.12 + 3.9 * 1.18 + 1.2)
    t = re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="[\d.]+mm" height="[\d.]+mm"', f'viewBox="0 0 182.0 {hh:.1f}" width="182.0mm" height="{hh:.1f}mm"', t, 1)
    t = t.replace("</title>", "; Luca, Rosa's grandson</title>", 1)
    t = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{m.group(1)}; Luca, Rosa&#x27;s grandson"', t, 1)
    t = t.replace("</svg>", luca_head + txt + "</svg>")
    open(out, "w", encoding="utf-8").write(t)
    print(f"whoswho.svg: + Luca, {hh:.1f} mm high")


if __name__ == "__main__":
    cover()
    facts()
    mapmark()
    tiles()
    activity()
    whos_who()
    tail_lint()
    try:
        import alt_text  # noqa: E402
        alt_text.apply(HERE)
    except ImportError:
        pass
    print("comic pages written")
