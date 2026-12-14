#!/usr/bin/env python3
"""AC-2 comic script (14-page booklet: tools/booklet_format.py AC-2; guide: design/COMIC_HOWTO.md).

Words: content/AC-2/script.md (every bubble, caption and sound word is the script's). 20 panels: part 1 = panels 1-12
(pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's who (with Luca), map panel,
everyday-life tiles and the page-14 activity (type S, spot the differences). Helper code (say, tail_lint, luca, landing,
table, logbook, printer) copied from content/AC-1/illustrations/make_comic.py.

Held on every panel (script): Signora Ines or Signora Rosa is within reach; whoever plucks is at the long side of the
board, face above it, the band's ends pointing left and right; only Ines stretches a band on; nobody on the stairs;
the lamps only watched. The board is the CAD render (cad-dev-*.svg, seen from the far side: the children stand behind
the board on its number side). Before page 11: the band drawn still, no note signs, guess cards with plain signs.
Run: .venv/bin/python content/AC-2/illustrations/make_comic.py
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
ORC = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "AC-2", "cad", "oracle.json")))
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


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 30" width="80mm" height="30mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)



# ======================================================================= AC-2 helpers
STEEL, STEEL_D, GLASS = "#c9cfd6", "#8f99a3", "#dbe9f2"
SKIN = {"teo": "#7b4b2a", "mira": "#b57650", "pia": "#f2c9a0", "ines": "#e8b48e", "rosa": "#e8b48e"}
BANDC = "#8a4f2a"


def lift(p, floor_no=None, w=89.0, h=129.0, doors_open=False):
    """the building's lift from inside (helper shape from content/OP-2): back wall, hand rail, floor; a floor light"""
    p.tint(STEEL)
    fl = h * 0.84
    o = [f'<rect x="0" y="0" width="{w}" height="{fl:.1f}" fill="{STEEL}"/>',
         f'<path d="M0,{fl:.1f} H{w} V{h} H0 Z" fill="#b9b2a6" stroke="{INK}" stroke-width="0.5"/>',
         f'<path d="M3,{fl - 34:.1f} H{w - 3}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
         f'<path d="M3,{fl - 34:.1f} H{w - 3}" stroke="#f4f6f8" stroke-width="1.1" stroke-linecap="round"/>']
    if floor_no is not None:
        o.append(f'<rect x="{w * 0.78 - 6:.1f}" y="3" width="12" height="9" rx="1.5" fill="#2b2f36" stroke="{INK}" stroke-width="0.5"/>'
                 f'<text x="{w * 0.78:.1f}" y="10.6" text-anchor="middle" font-family="{FONT}" font-size="6.4" font-weight="800" fill="{SUN}">{floor_no}</text>'
                 f'<path d="M{w * 0.78 + 8:.1f},10 l2.5,-4 l2.5,4 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>')
    p.raw("".join(o))
    return fl


def dev(p, name, xc, ytable, w):
    """the board on its box (CAD render, seen from the far side) standing on a table top at ytable"""
    P = PTS[name]
    k = w / P["w"]
    y = ytable - k * max(P["near_l"][1], P["near_r"][1]) + 0.4
    p.img(F(name), xc - w / 2, y, w=w)
    return lambda key: (xc - w / 2 + k * P[key][0], y + k * P[key][1])


def tip(x, y, skin, ang=90):
    """a fingertip on the band (the hand belongs to the character whose arm reaches here)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><rect x="-0.9" y="-4.2" width="1.8" height="4.4" rx="0.9" '
            f'fill="{skin}" stroke="{INK}" stroke-width="0.3"/></g>')


def table(p, T, x0=0, x1=89, h=40):
    p.raw(table_cover(x0, x1, T, h))


def card_held(p, kind, x, y, w=16):
    """a guess card (plain sign only), held up: centre x, bottom y"""
    h = w * 0.72
    o = f'<rect x="{x - w / 2:.2f}" y="{y - h:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    cx, cy, s = x, y - h / 2, w / 12
    if kind == "same":
        o += f'<path d="M{cx - 3 * s:.2f},{cy - 1.3 * s:.2f} h{6 * s:.2f} M{cx - 3 * s:.2f},{cy + 1.3 * s:.2f} h{6 * s:.2f}" stroke="{PLUM}" stroke-width="{s:.2f}" stroke-linecap="round"/>'
    else:
        d = -1 if kind == "up" else 1
        o += (f'<path d="M{cx:.2f},{cy - d * 3.6 * s:.2f} V{cy + d * 1.4 * s:.2f}" stroke="{PLUM}" stroke-width="{s:.2f}" stroke-linecap="round"/>'
              f'<path d="M{cx - 2.4 * s:.2f},{cy + d * 0.8 * s:.2f} L{cx:.2f},{cy + d * 3.8 * s:.2f} L{cx + 2.4 * s:.2f},{cy + d * 0.8 * s:.2f} Z" fill="{PLUM}"/>')
    p.raw(o)
    return (x - w / 2, y - h, x + w / 2, y)


def band_slack(x, y, w=7):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{w / 2:.2f}" ry="{w / 5:.2f}" fill="none" stroke="{BANDC}" stroke-width="0.7"/>'


def waves(x, y, s=1.0):
    return "".join(f'<path d="M{x + i * 2.2 * s:.2f},{y - (2 + i) * s:.2f} q{1.6 * s:.2f},{(2 + i) * s:.2f} 0,{(4 + 2 * i) * s:.2f}" fill="none" '
                   f'stroke="{PLUM}" stroke-width="0.5" stroke-linecap="round"/>' for i in range(3))


def croak(x, y):
    return f'<path d="M{x:.2f},{y:.2f} l2,-1.5 l1,2 l2,-2 l1,2.2 l2,-1.6" fill="none" stroke="{MIST}" stroke-width="0.6"/>'


def stand_at(p, who, pose, face, hx, hy, h, key="build"):
    """place a character so that its hand (hands(): pose key) is at (hx, hy)"""
    fx = {"build": 0.0, "point-r": 0.42, "point-l": -0.42, "talk-r": 0.2, "talk-l": -0.2}[key]
    fy = {"build": 0.33, "point-r": 0.37, "point-l": 0.37, "talk-r": 0.5, "talk-l": 0.5}[key]
    x, base = hx - fx * h, hy + fy * h
    p.char(who, pose, face, x=x, base=base, h=h)
    return x, base


def humroom(p, pan, zoom=1.5):
    return p.bg("humroom", pan=pan, zoom=zoom)


T = 113.0     # table top in the tall Hum Room panels


# ======================================================================= page 4: panels 1-4 (the lift, the landing)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).alt(
    "Inside the building's lift, going up; the doors are shut and the floor light shows 1. Signora Rosa stands in the middle "
    "holding little Luca's hand; Teo in coral boots and Pia in green dungarees, a rubber band round her pocket button, stand "
    "beside her. Rosa sings, mouth open, eyes shut, one hand up. No note signs are drawn.")
lift(p, 1)
p.char("teo", "stand", "r", x=12, base=124, h=56)
p.char("rosa", "cheer", "l", x=46, base=124, h=88)
luca(p, 62, 126, 42, face="l")
p.char("pia", "stand", "l", x=78, base=126, h=56)
p.raw(band_slack(78.5, 103.5, 4))
p.caption("Every time the lift goes up, Signora Rosa sings to Luca.", w=56)
say(p, "rosa", "La, la, LA! The Going-up song!", x=30, y=34, w=34)

p = pg.panel(1).alt(
    "The same lift, a floor higher (the floor light shows 2). Rosa holds her throat; a small grey scribble comes out of her "
    "mouth, a croak, not a note. Luca looks up at her, worried. Teo and Pia look at each other.")
lift(p, 2)
p.char("rosa", "talk", "r", x=24, base=124, h=88)
rm = [c for c in p.chars if c["who"] == "rosa"][-1]["mouth"]
p.raw(croak(rm[0] + 3, rm[1]))
luca(p, 44, 126, 42, face="l")
p.char("teo", "think", "r", x=62, base=126, h=54)
p.char("pia", "think", "l", x=80, base=126, h=54)
say(p, "rosa", "Oh! My voice is so tired today.", x=30, y=16, w=34)
say(p, "luca", "Sing it, Nonna! The three notes!", x=60, y=40, w=30)

p = pg.panel(2).alt(
    "The lift doors are open on a landing; everyone steps out onto the flat landing floor together, Rosa still holding Luca's "
    "hand. Pia holds the rubber band up between two fingers, not stretched. Teo looks at it through the Looker.")
landing(p, door=(60, 26, True))
p.char("rosa", "talk", "r", x=12, base=124, h=86)
luca(p, 28, 126, 40, face="r")
p.char("teo", "look", "r", x=48, base=128, h=54)
p.char("pia", "point", "l", x=72, base=128, h=56)
hx, hy = hands(72, 128, 56, "point-l")
p.raw(band_slack(hx - 1, hy - 1.5, 5))
say(p, "pia", "What if a rubber band sings it?", x=66, y=30, w=30)
say(p, "rosa", "Three notes that go up, on one band?", x=26, y=24, w=32)

p = pg.panel(3).alt(
    "The landing by the lift. Rosa bends to Pia, pointing at her band, holding Luca's hand. Teo, holding Luca's other hand, "
    "points at the lift button for the basement, a down-arrow symbol with no words.")
landing(p)
p.raw(f'<rect x="76" y="50" width="8" height="14" rx="1" fill="{STEEL}" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="80" cy="57" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><path d="M78.6,56 h2.8 l-1.4,2.4 Z" fill="{INK}"/>')
p.char("pia", "stand", "r", x=12, base=128, h=54)
p.char("rosa", "talk", "l", x=34, base=124, h=86)
luca(p, 50, 126, 40, face="r")
p.char("teo", "point", "r", x=64, base=128, h=54)
say(p, "rosa", "Teo, which note goes first?", x=30, y=20, w=30)
say(p, "teo", "Let's ask in the Hum Room!", x=66, y=34, w=30)
pg.save(F("comic-1.svg"))
pg1 = pg

# ======================================================================= page 5: panels 5-8 (the Hum Room)
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = humroom(pg.panel(0), 0.1, 1.3).alt(
    "The Hum Room. Mira, her Logbook under her arm, looks up from the table. Signora Ines stands by the table. Coil sits in a "
    "plant pot by the window, antennae '!'. Teo and Pia come in first; Rosa and Luca come in behind them, hand in hand. "
    "The printer is in the far corner, off. No board yet.")
p.raw(printer(64, 58, 0.6))
p.char("rosa", "stand", "r", x=8, base=122, h=78)
luca(p, 20, 124, 36, face="r")
p.char("teo", "talk", "r", x=34, base=126, h=54)
p.char("pia", "stand", "r", x=46, base=127, h=52)
p.char("mira", "surprised", "l", x=64, base=127, h=54)
p.char("ines", "stand", "l", x=80, base=122, h=84)
p.raw(f'<path d="M50,72 h10 l-1.5,8 h-7 Z" fill="#c98a4a" stroke="{INK}" stroke-width="0.4"/>')
p.coil("surprised", x=55, base=72, h=7)
p.caption("In the Hum Room: Signora Ines, Mira and Coil.", w=56)
say(p, "teo", "Mira, Rosa needs help!", x=28, y=40, w=26)

p = humroom(pg.panel(1), 0.45, 1.5).alt(
    "The same table. Pia lays her band on the table, slack. Mira opens her Logbook and taps a small drawing of a straw in "
    "it. Teo pretends to blow across a straw, cheeks puffed. Signora Ines leans on the table, listening. No board yet.")
p.char("teo", "think", "r", x=12, base=124, h=56)
p.char("pia", "build", "r", x=32, base=124, h=54)
p.char("mira", "write", "l", x=56, base=124, h=56)
p.char("ines", "talk", "l", x=78, base=122, h=84)
table(p, T)
p.raw(band_slack(34, T + 1.5, 6))
mx, my = hands(56, 124, 56, "build")
p.raw(logbook_open(mx - 10, T - 9, 20, 10, f'<rect x="{mx - 7:.2f}" y="{T - 8:.2f}" width="1.6" height="7" fill="#ffffff" stroke="{CORAL}" stroke-width="0.4"/>'))
say(p, "mira", "I remember!", x=56, y=34, w=28)
p.caption("Air inside a straw shook back and forth to make its note.", x=2.5, y=3, w=48)
say(p, "pia", "Can a band sing too?", x=24, y=56, w=24)

p = humroom(pg.panel(2), 0.8, 1.4).alt(
    "The printer has stopped, in the far corner, and the children stand back at the table. Signora Ines brings over the new "
    "prints: one long board with three posts and three slots, and one bridge with the letter M, lying flat. Pia reaches for "
    "the band to hook it on; Teo holds up both hands, palms out, stopping her. No band is on the board.")
p.raw(printer(66, 54, 0.6))
p.char("pia", "build", "r", x=12, base=124, h=54)
p.char("teo", "surprised", "l", x=32, base=125, h=56)
p.char("ines", "stand", "l", x=70, base=124, h=84)
table(p, T)
P = PTS["cad-board.svg"]
p.img(F("cad-board.svg"), 36, T - 18, w=44)
p.img(F("cad-bridge-flat.svg"), 18, T - 6, w=16)
p.raw(band_slack(10, T + 2, 5))
p.caption("Ines printed a board and a bridge.", w=40)
say(p, "teo", "Wait, Pia! Guess first, then go!", x=30, y=34, w=30)

p = humroom(pg.panel(3), 0.3, 1.5).alt(
    "The table. The board lies on an empty cereal box, no band on it. Signora Ines points at the three slots; the bridge "
    "stands in her other hand, not in a slot. Mira writes 90, 60, 30 in her Logbook. Pia and Teo watch; Rosa and Luca stand at "
    "the end of the table.")
p.char("mira", "write", "r", x=10, base=124, h=54)
p.char("pia", "stand", "r", x=24, base=124, h=50)
p.char("teo", "stand", "r", x=36, base=125, h=52)
p.char("ines", "talk", "l", x=64, base=122, h=84)
p.char("rosa", "stand", "l", x=82, base=124, h=74)
luca(p, 76, 126, 34, face="l")
table(p, T)
f = dev(p, "cad-dev-bare.svg", 44, T + 3, 44)
ix, iy = hands(64, 122, 84, "talk-l")
p.img(F("cad-bridge.svg"), ix - 6, iy - 7, w=10)
say(p, "ines", "Slots 90, 60 and 30 for the bridge.", x=50, y=14, w=34)
say(p, "ines", "Faces back when I stretch it!", x=26, y=40, w=28)
pg.save(F("comic-2.svg"))
pg2 = pg

# ======================================================================= page 6: panels 9-12 (short)
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=172, first=9)
TB = 70.0
p = humroom(pg.panel(0), 0.3, 1.7).alt(
    "The table. The board lies on the box with no band on it; the bridge stands beside it on the table. Signora Ines stands "
    "at the table, hands in her coverall pockets. Mira holds up her guess card: an arrow pointing down.")
p.char("ines", "stand", "r", x=12, base=96, h=70)
p.char("mira", "build", "l", x=72, base=80, h=48)
table(p, TB)
dev(p, "cad-dev-bare.svg", 40, TB + 3, 30)
p.img(F("cad-bridge.svg"), 56, TB - 4, w=7)
CB = card_held(p, "down", *hands(72, 80, 48, "build"), w=13)
say(p, "ines", "Slot 90 to 30: higher, lower, same?", x=20, y=12, w=30)
say(p, "mira", "My guess: lower. 30 is a smaller number.", x=52, y=16, w=30, avoid=[CB])

p = humroom(pg.panel(1), 0.55, 1.7).alt(
    "Pia holds up her guess card: an '=' sign. She holds the slack band up in her other hand. Signora Ines is at the table. "
    "No band on the board.")
p.char("ines", "stand", "l", x=80, base=96, h=70)
p.char("pia", "build", "r", x=26, base=78, h=56)
table(p, TB)
dev(p, "cad-dev-bare.svg", 54, TB + 3, 30)
CB = card_held(p, "same", *hands(26, 78, 56, "build"), w=14)
p.raw(band_slack(16, 44, 5))
say(p, "pia", "My guess: the same. It's the same band.", x=50, y=16, w=34, avoid=[CB])

p = humroom(pg.panel(2), 0.15, 1.7).alt(
    "Teo holds up his own drawing: an arrow pointing up, with a tiny mouse beside it. Mira and Pia look at it. Signora Ines "
    "is at the table. No band on the board.")
p.char("ines", "stand", "r", x=8, base=96, h=70)
p.char("teo", "build", "r", x=34, base=78, h=56)
p.char("mira", "stand", "l", x=66, base=80, h=50)
p.char("pia", "stand", "l", x=80, base=80, h=48)
table(p, TB)
_hx, _hy = hands(34, 78, 56, "build")
b = CB = card_held(p, "up", _hx, _hy + 10, w=14)
p.raw(f'<g transform="translate({b[2] - 3:.2f},{b[3] - 2.5:.2f})"><ellipse cx="0" cy="0" rx="1.6" ry="1" fill="{MIST}"/>'
      f'<circle cx="-1.4" cy="-0.8" r="0.6" fill="{MIST}"/></g>')
say(p, "teo", "My guess: higher. Little things squeak!", x=58, y=16, w=30, avoid=[CB])

p = humroom(pg.panel(3), 0.9, 1.7).alt(
    "The three children tap fists above the table, cards in their other hands. The board lies on the box, still with no "
    "band. Signora Ines, Rosa and Luca stand by the table. Coil, antennae '...'. No result.")
p.char("rosa", "stand", "r", x=6, base=96, h=62)
luca(p, 18, 84, 30, face="r")
p.char("mira", "cheer", "r", x=30, base=80, h=50)
p.char("pia", "cheer", "r", x=46, base=80, h=48)
p.char("teo", "cheer", "l", x=62, base=80, h=50)
p.char("ines", "stand", "l", x=82, base=96, h=70)
table(p, TB)
dev(p, "cad-dev-bare.svg", 48, TB + 3, 26)
p.coil("wait", x=70, base=TB + 1, h=6)
p.fx("Tap!", 46, 22, size=5.4)
p.caption("Your turn!", x=3, y=3)
say(p, "teo", "Go!", x=72, y=26, w=12)
pg.save(F("comic-3.svg"))
pg3 = pg


def plucker(p, who, f, slot, h=58, face="r", side=-1):
    """`who` stands behind the board at its long side, face above it; one fingertip at the pluck point of `slot`"""
    px, py = f(f"pluck{slot}") if slot else f("mid")
    x, base = stand_at(p, who, "build", face, px + side * 2, py - 2, h)
    return px, py


# ======================================================================= page 11: panels 13-16
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = humroom(pg.panel(0), 0.4, 1.5).alt(
    "The Hum Room table. The board lies on the cereal box; Signora Ines has just hooked the band round post A and her hand "
    "is coming away from it. Teo stands at the long side of the board, face above it, and plucks the band in the middle with "
    "a small sideways pull. The bridge lies on the table beside the box. Pia and Mira, back at the same long side after "
    "standing an arm's length back while Ines stretched the band on. The band lies flat on the board.")
p.char("pia", "stand", "r", x=10, base=124, h=52)
p.char("mira", "stand", "r", x=22, base=125, h=54)
p.char("ines", "talk", "l", x=78, base=122, h=84)
table(p, T)
f = dev(p, "cad-dev-free.svg", 46, T + 3, 50)
px, py = f("mid")
p.char("teo", "build", "r", x=px, base=py - 2 + 0.33 * 58, h=58)
table(p, T)
f = dev(p, "cad-dev-free.svg", 46, T + 3, 50)
p.raw(tip(px, py - 1, SKIN["teo"]))
p.img(F("cad-bridge-flat.svg"), 70, T + 1, w=12)
p.fx("Thup.", px + 22, py + 22, size=6, rot=0)
say(p, "teo", "Thup? That's not a note!", x=40, y=22, w=30)

p = humroom(pg.panel(1), 0.6, 1.5).alt(
    "Teo bends to look through the Looker at the side of the board, his face still above the board, not in line with the "
    "band's ends. A round inset shows the band lying flat on the board. Pia points at the bridge on the table. Signora Ines "
    "sits beside them.")
p.char("ines", "ask", "r", x=10, base=124, h=82)
p.char("teo", "look", "r", x=40, base=128, h=58)
p.char("pia", "point", "l", x=72, base=126, h=54)
table(p, T)
f = dev(p, "cad-dev-free.svg", 44, T + 3, 46)
p.img(F("cad-bridge-flat.svg"), 66, T + 1, w=12)
mx, my = f("mid")
p.raw(f'<circle cx="74" cy="60" r="9" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="66" y="62" width="16" height="3" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M66,61.6 H82" stroke="{BANDC}" stroke-width="0.9"/>'
      f'<path d="M{mx:.1f},{my:.1f} L66.5,64" stroke="{INK}" stroke-width="0.3" stroke-dasharray="1 0.7"/>')
say(p, "teo", "It's lying flat on the board.", x=30, y=14, w=30)
say(p, "ines", "What could give it room?", x=16, y=40, w=24)
say(p, "pia", "The bridge!", x=72, y=36, w=18)

p = humroom(pg.panel(2), 0.25, 1.5).alt(
    "Pia has pushed the bridge into slot 90 under the band. She plucks the part between the start post and the bridge, "
    "face above the board, her other hand on the board; small wavy sound lines come from the band (no note signs). Teo and "
    "Mira lean back, smiling. Signora Ines sits beside them.")
p.char("teo", "cheer", "r", x=10, base=124, h=54)
p.char("mira", "cheer", "r", x=24, base=125, h=54)
p.char("ines", "stand", "l", x=80, base=122, h=84)
f = dev(p, "cad-dev-90.svg", 50, T + 3, 52)
px, py = f("pluck90")
p.char("pia", "build", "l", x=px, base=py - 2 + 0.33 * 56, h=56)
table(p, T)
f = dev(p, "cad-dev-90.svg", 50, T + 3, 52)
p.raw(tip(px, py - 1, SKIN["pia"]) + waves(px - 4, py - 8, 1.0))
p.fx("Bwong!", 14, 70, size=6)
say(p, "pia", "Now it sings!", x=70, y=30, w=20)

p = humroom(pg.panel(3), 0.75, 1.5).alt(
    "Mira at the table with the results card: the cells for 60 and 30 both show the arrow up circled. Teo moves the bridge "
    "to slot 30, one hand on the board. Pia holds up her '=' card and shakes her head, smiling. Mira's Logbook lies open at "
    "her guess 'lower'; she holds her eraser just above it, not touching it yet.")
p.char("pia", "build", "r", x=12, base=118, h=52)
card_held(p, "same", *hands(12, 118, 52, "build"), w=12)
p.char("mira", "worry", "r", x=34, base=124, h=56)
f = dev(p, "cad-dev-30.svg", 62, T + 3, 44)
bx, by = f("slot30")
p.char("teo", "build", "l", x=bx + 3, base=by - 4 + 0.33 * 56, h=56)
table(p, T)
f = dev(p, "cad-dev-30.svg", 62, T + 3, 44)
cx0, cy0 = 22, T + 4
cardsvg = f'<rect x="{cx0:.1f}" y="{cy0:.1f}" width="20" height="9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
for i, lab in enumerate(("90", "60", "30")):
    xx = cx0 + 1 + i * 6.4
    cardsvg += f'<path d="M{xx + 5.6:.1f},{cy0:.1f} v9" stroke="{INK}" stroke-width="0.25"/>' if i < 2 else ""
    if i:
        cardsvg += (f'<path d="M{xx + 2.6:.1f},{cy0 + 6.8:.1f} v-4.2 m-1.4,1.4 l1.4,-1.4 l1.4,1.4" fill="none" stroke="{PLUM}" stroke-width="0.5"/>'
                    f'<circle cx="{xx + 2.6:.1f}" cy="{cy0 + 4.6:.1f}" r="2.6" fill="none" stroke="{CORAL}" stroke-width="0.45"/>')
p.raw(cardsvg)
p.caption("Slot 60 was higher than 90. Slot 30 was higher again.", w=60)
say(p, "pia", "Not the same at all! I was wrong.", x=20, y=40, w=28)
say(p, "teo", "Higher, like my guess!", x=70, y=46, w=26)
pg.save(F("comic-4.svg"))
pg4 = pg

# ======================================================================= page 12: panels 17-20
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = humroom(pg.panel(0), 0.5, 1.5).alt(
    "Mira lowers the eraser and writes on the back page of her Logbook, headed with a star (her Best Wrong Guesses page): "
    "'lower' with a small arrow down. Signora Ines sits beside her. Coil watches from the table edge.")
p.char("mira", "write", "r", x=30, base=128, h=70)
p.char("ines", "talk", "l", x=74, base=124, h=84)
table(p, T)
mx, my = hands(30, 128, 70, "build")
p.raw(logbook_open(mx - 12, T - 11, 24, 12, f'<path d="M{mx + 3:.2f},{T - 9.5:.2f} l1,2 2,0.2 -1.6,1.4 0.5,2.2 -1.9,-1.2 -1.9,1.2 0.5,-2.2 -1.6,-1.4 2,-0.2 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/>'
                      f'<path d="M{mx + 4:.2f},{T - 5:.2f} v4 m-1.4,-1.4 l1.4,1.4 l1.4,-1.4" fill="none" stroke="{PLUM}" stroke-width="0.5"/>'))
p.coil("idle", x=56, base=T + 0.5, h=6)
say(p, "ines", "What did it teach you?", x=66, y=30, w=26)
say(p, "mira", "Small number, higher note! Best wrong guess!", x=26, y=40, w=30)
p.caption("Mira's Best Wrong Guesses page.", x=2.5, y=3, w=40)

p = humroom(pg.panel(1), 0.2, 1.5).alt(
    "Teo holds his two hands apart wide, then close together, beside the board (bridge in slot 30). Mira points at her card. "
    "Pia lifts the board and its box a little with both hands, the band still on it, her face above it. Signora Ines listens, "
    "right beside Pia.")
p.char("teo", "talk", "r", x=12, base=128, h=62)
p.char("mira", "point", "r", x=34, base=128, h=52)
p.char("ines", "stand", "l", x=84, base=122, h=80)
p.char("pia", "build", "l", x=60, base=T - 4 + 0.33 * 54 - 6, h=54)
table(p, T)
f = dev(p, "cad-dev-30.svg", 60, T - 4, 32)
say(p, "teo", "The short part wobbles faster. That sounds higher!", x=20, y=40, w=30)
say(p, "mira", "Half of 60! Like 60, only higher!", x=36, y=60, w=24)
say(p, "pia", "The box makes it louder, not higher.", x=62, y=40, w=24)

p = pg.panel(2).alt(
    "Inside the lift, going up; the floor light shows 2. Pia holds the cereal box flat at her chest, the board on top, its two "
    "ends pointing at the lift walls; Signora Ines stands right behind her, within reach. Pia, at the long side, plucks with a "
    "small sideways pull, face above the board; Teo has just moved the bridge. Rosa stands behind Pia at the same long side, Luca on the floor beside "
    "her, holding her hand, both an arm's length back, beaming; Mira holds the card up beside Teo. Nobody stands at either end of the board.")
lift(p, 2)
p.char("rosa", "cheer", "r", x=12, base=122, h=84)
luca(p, 24, 124, 40, face="r")
p.char("mira", "stand", "r", x=34, base=126, h=50)
p.char("teo", "stand", "r", x=50, base=126, h=52)
p.char("ines", "stand", "l", x=78, base=122, h=84)
f = dev(p, "cad-dev-30.svg", 62, 98, 34)
px, py = f("pluck30")
p.char("pia", "build", "l", x=px + 2, base=py + 0.33 * 54, h=54)
f = dev(p, "cad-dev-30.svg", 62, 98, 34)
p.raw(tip(px, py - 1, SKIN["pia"]) + waves(px - 3, py - 8, 0.9))
p.caption("Going up! Pia plays 90, then 60, then 30.", w=50)
say(p, "rosa", "My Going-up song!", x=24, y=30, w=26)

p = pg.panel(3).alt(
    "Next Pull. The stairwell landing, on the way home; everyone stands on the flat landing floor, Signora Ines beside the "
    "children. Somebody has just shut the stairwell door below. Two lamps hang from the ceiling on cords, one long and one "
    "short, and both swing. Coil, on the windowsill, watches with his head going left and right, antennae '?'. Nobody "
    "touches the lamps.")
landing(p, window=(8, 30, 24, 22))
for cx, L in ((44, 46), (70, 24)):
    p.raw(f'<path d="M{cx},0 L{cx + 6},{L}" stroke="{INK}" stroke-width="0.5"/>'
          f'<path d="M{cx + 1},{L} h10 l-2,-5 h-6 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
          f'<path d="M{cx - 3},{L - 2} q-2,3 0,6 M{cx + 14},{L - 2} q2,3 0,6" fill="none" stroke="{MIST}" stroke-width="0.5"/>')
p.coil("question", x=18, base=p.sill[1] + 0.2, h=7)
p.char("ines", "stand", "r", x=12, base=124, h=82)
p.char("pia", "think", "r", x=36, base=126, h=50)
p.char("teo", "look", "r", x=54, base=127, h=52)
p.char("mira", "think", "l", x=74, base=126, h=50)
p.caption("What sets how fast a hanging lamp swings?", x=2.5, y=3, w=38)
pg.save(F("comic-5.svg"))
pg5 = pg


# ======================================================================= cover, facts, map, tiles, activity, who's who
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.2).alt(
        "The Hum Room table. An empty cereal box lies on its biggest side; the board lies on top, the band stretched from the "
        "start post to post A, the bridge standing in slot 60. Pia stands at the long side of the board, face above it, one "
        "finger plucking the band sideways. Signora Ines stands beside her; Teo and Mira watch from the same long side. Coil, "
        "antennae '?', on the box. No note signs, no wiggle lines; the band is drawn still.")
    TT = 124.0
    p.char("teo", "look", "r", x=30, base=146, h=66)
    p.char("mira", "stand", "r", x=52, base=146, h=66)
    f = dev(p, "cad-dev-60.svg", 104, TT + 4, 84)
    px, py = f("pluck60")
    p.char("pia", "build", "l", x=px + 2, base=py + 0.33 * 64, h=64)
    p.char("ines", "stand", "l", x=156, base=146, h=110)
    p.raw(table_cover(0, 182, TT, 30))
    f = dev(p, "cad-dev-60.svg", 104, TT + 4, 84)
    p.raw(tip(px, py - 1, SKIN["pia"]))
    a, b = f("far_l"), f("near_r_top")
    p.coil("question", x=f("near_l_top")[0] + 8, base=f("near_l_top")[1] + 1, h=8)
    pg.save(F("cover.svg"))


def facts():
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "40 min (6–8) · 50 min (9–12)"),
            (["icon-difficulty-1"], "difficulty 1")]
    right = [(["icon-print-hours"], f"print about {ORC['print_h']:.1f} h, {ORC['mass_g']:.0f} g (model estimate)"),
             (["arc-4"], "builds on: a note comes"), ([], "from something that shakes"),
             (["icon-warning"], "Grown-up: page 2 first")]
    pg = ComicPage("Facts", h=44, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells, dy in ((3, left, 11.0), (80, right, 8.6)):
        for r, (icons, t_) in enumerate(cells):
            x, y = col, 1.5 + r * dy
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 8.5, y, 8)
            p.raw(f'<text x="{x + 9.5 + 8.5 * max(0, len(icons) - 1):.1f}" y="{y + 5.6:.1f}" font-family="{FONT}" font-size="4.0" '
                  f'font-weight="600" fill="{INK}">{t_}</text>')
    p.raw(f'<text x="35" y="41.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def mapmark():
    pg = ComicPage("Mark the map", h=34, w=70, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.0).alt(
        "The journey map on the wall: circle 15, circle 16 and circle 17 on a dotted trail. Teo points at circle 16. In circle 16 "
        "the worked example: a tiny band with a long wiggle and a short wiggle, the same height. The trail from circle 16 to "
        "circle 17 is coloured in, and Coil arrives last along it.")
    C = {16: (36, 17), 17: (61, 21)}
    p.raw(f'<path d="M20,6 Q26,10 30,12" fill="none" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.6 1.2"/>'
          f'<path d="M36,16 Q50,26 61,21" fill="none" stroke="{SUN}" stroke-width="2.4" stroke-linecap="round"/>')
    for n, (x, y) in C.items():
        p.raw(f'<circle cx="{x}" cy="{y}" r="{8 if n == 16 else 5.5}" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{"" if n == 16 else "1.4 1"}"/>')
    p.raw(f'<text x="61" y="22.6" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{MIST}">17</text>'
          f'<text x="36" y="6.4" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">16</text>')
    wl = "".join(f"{'L' if i else 'M'}{29.5 + i * 0.35:.2f},{15 + 1.6 * math.sin(i / 20 * 2 * math.pi):.2f}" for i in range(21))
    ws = "".join(f"{'L' if i else 'M'}{29.5 + i * 0.35:.2f},{20 + 1.6 * math.sin(i / 20 * 6 * math.pi):.2f}" for i in range(21))
    p.raw(f'<path d="{wl}" fill="none" stroke="{BANDC}" stroke-width="0.6"/><path d="{ws}" fill="none" stroke="{BANDC}" stroke-width="0.6"/>')
    p.coil("trail", x=50, base=27, h=6)
    p.char("teo", "point", "r", x=9, base=34.5, h=34)
    pg.save(F("mapmark.svg"))


def tiles():
    bg = lambda c: f'<rect x="0" y="0" width="80" height="30" fill="{c}" stroke="none"/>'
    strings = "".join(f'<path d="M{24 + i * 3.2:.1f},{5 + i * 1.4:.1f} V{27 - i * 0.2:.1f}" stroke-width="0.3"/>' for i in range(9))
    body = (bg("#f7f1e3") + f'<rect x="0" y="27" width="80" height="3" fill="{WOOD}" stroke="none"/>'
            f'<path d="M20,27 L22,3 Q40,0 56,16 L54,27 Z" fill="none" stroke="{WOOD_D}" stroke-width="1.6"/>' + strings)
    tile("life-harp.svg", body, "A harp standing in a room, nobody playing: strings of many lengths, long at one side, short at the other.")
    body = (bg("#eef6fb") + f'<rect x="8" y="6" width="64" height="20" rx="8" fill="#5b3a7a"/>'
            f'<path d="M16,16 q6,-9 14,-6 q6,-4 12,0 q8,-3 12,6 q-4,9 -12,6 q-6,4 -12,0 q-8,3 -14,-6 Z" fill="#c9783a"/>'
            f'<rect x="42" y="14.6" width="26" height="2.6" fill="#3a2a1a"/><path d="M22,15.2 H68 M22,16.4 H68" stroke-width="0.2"/>')
    tile("life-violin.svg", body, "A violin lying in its open case, its strings running along its neck.")
    body = (bg("#f7f1e3") + f'<path d="M6,6 H74 V24 Q50,26 40,14 Q30,6 6,6 Z" fill="#2b2b2b"/>'
            + "".join(f'<path d="M{10 + i * 4},{8} V{9 + 16 - i * 1.4:.1f}" stroke="#d9c38a" stroke-width="0.6"/>' for i in range(12))
            + f'<rect x="6" y="24" width="68" height="4" fill="#ffffff"/>' + "".join(f'<path d="M{8 + i * 4},24 v4" stroke-width="0.3"/>' for i in range(17)))
    tile("life-piano.svg", body, "The inside of an open piano, seen from above: wires of many lengths, long at one side, short at the other, over a row of keys.")
    body = (bg("#eef6fb") + f'<circle cx="34" cy="12" r="8" fill="{SKIN_L}"/><path d="M26,10 q1,-9 9,-8 q7,1 7,7 q-4,-3 -8,-3 q-5,0 -8,4 Z" fill="#3a2a1a"/>'
            f'<circle cx="37" cy="11" r="0.8" fill="{INK}" stroke="none"/><path d="M36,15.5 h3" stroke-width="0.5"/>'
            f'<rect x="31" y="19" width="6" height="7" fill="{SKIN_L}"/><path d="M24,30 q10,-6 20,0" fill="{SKY}"/>'
            f'<rect x="36" y="20" width="9" height="2" rx="1" fill="{SKIN_L}"/><rect x="36" y="22.4" width="9" height="2" rx="1" fill="{SKIN_L}"/>'
            + "".join(f'<path d="M{45 + i * 2.4},{14 - i} q1.6,{1 + i} 0,{2 + 2 * i}" fill="none" stroke="{PLUM}"/>' for i in range(3)))
    tile("life-voice.svg", body, "A child humming, two fingers resting gently on the front of the throat; small hum lines beside the mouth.")


def activity():
    import activities as A

    def scene(p, on):
        p.bg("bench", pan=0.4, zoom=1.0)
        p.char("ines", "stand", "r", x=10, base=76, h=52)
        sx = 20
        p.raw(f'<rect x="2" y="22" width="16" height="2" fill="{WOOD}" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M{sx - 13},{22} l1,-5 h5 l1,5 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        if "spare" not in on:
            p.raw(band_slack(sx - 10.5, 18.6, 4))
        p.char("rosa", "stand", "l", x=80, base=76, h=46)
        luca(p, 70, 76, 22, face="r")
        p.char("mira", "stand", "r", x=26, base=73, h=34)
        name = f"cad-dev-{'30' if 'slot' in on else '60'}{'B' if 'post' in on else ''}.svg"
        P = PTS[name]
        w = 34
        k = w / P["w"]
        y = 64 - k * max(P["near_l"][1], P["near_r"][1])
        p.raw(f'<rect x="28" y="64" width="40" height="3" fill="{WOOD}" stroke="{INK}" stroke-width="0.4"/>')
        p.char("pia", "build", "l", x=48, base=69, h=34)
        p.img(F(name), 48 - w / 2, y, w=w)
        cx_ = 60 if "clip" in on else 42
        p.raw(f'<rect x="{cx_ - 1.5}" y="45.5" width="3" height="1.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>')
        if "coil" in on:
            p.coil("idle", x=62, base=64, h=5)
        else:
            p.coil("idle", x=36, base=y + 6, h=5)

    A.spot_differences(F("activity.svg"), scene,
                       [("slot", (48, 59), 6, "the bridge is in slot 30, not slot 60"),
                        ("post", (58, 57), 5, "the band is on post B, not post A"),
                        ("spare", (9.5, 18.6), 4, "the spare band is missing from the yoghurt pot"),
                        ("clip", (51, 46), 9, "Pia's hair clip is on the other side"),
                        ("coil", (49, 61), 13, "Coil is on the bench, not on the box")],
                       h=100, title="Spot the differences",
                       task="spot the 5 differences between the two concerts")


def whos_who():
    from comic import check_names
    import whoswho as WW
    cast = check_names([(4, pg1), (5, pg2), (6, pg3), (11, pg4), (12, pg5)], item="AC-2", extra={"luca": ["Luca"]})
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    # as AC-1: the strip goes to a temporary file (tools/l10n.py takes its roles as ww.* units and skips that file);
    # its text is wrapped in CDATA (same rendering) so the label scan of whoswho.svg sees only Luca's lines below,
    # which get units of their own (fig.whoswho.*): before, "Rosa's grandson" printed in English in every locale.
    import html
    import re as _re
    base, h = WW.whoswho(order, F(".whoswho-base.svg"), roles={"rosa": "neighbour"}, w=158.0)
    out = F("whoswho.svg")
    t_ = _re.sub(r"(<text\b[^>]*>)([^<]*)(</text>)", lambda m: m.group(1) + "<![CDATA[" + html.unescape(m.group(2)) + "]]>" + m.group(3),
                 open(base, encoding="utf-8").read())
    os.remove(base)
    r = 6.6
    cx = 172.0
    head = []

    class _P:
        def __init__(self):
            self.chars, self.layers = [], []

        def raw(self, s):
            head.append(s)
    k = 2 * r / 70.0
    luca(_P(), 0, 0, 200 * k)
    g = "".join(head)
    luca_head = (f'<clipPath id="wwluca"><circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}"/></clipPath>'
                 f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="#fff1c2"/>'
                 f'<g clip-path="url(#wwluca)"><g transform="translate({cx:.2f},{1 + r + 190 * k - 66 * k + 0.5:.2f})">{g}</g></g>'
                 f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    ty = 1 + 2 * r + 1.4 + 4.2 * 0.9
    txt = (f'<text x="{cx:.2f}" y="{ty:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.20" font-weight="700" fill="{INK}">Luca</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">Rosa\'s</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12 + 3.9 * 1.18:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">grandson</text>')
    import re
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t_)
    hh = max(float(vb.group(2)), ty + 4.2 * 1.12 + 3.9 * 1.18 + 1.2)
    t_ = re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="[\d.]+mm" height="[\d.]+mm"', f'viewBox="0 0 182.0 {hh:.1f}" width="182.0mm" height="{hh:.1f}mm"', t_, 1)
    t_ = t_.replace("</title>", "; Luca, Rosa's grandson</title>", 1)
    t_ = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{m.group(1)}; Luca, Rosa&#x27;s grandson"', t_, 1)
    t_ = t_.replace("</svg>", luca_head + txt + "</svg>")
    open(out, "w", encoding="utf-8").write(t_)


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
