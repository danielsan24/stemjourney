#!/usr/bin/env python3
"""AC-3 comic script (14-page booklet: tools/booklet_format.py AC-3; guide: design/COMIC_HOWTO.md).

Words: content/AC-3/script.md, every bubble, caption and sound word as written. 20 panels: part 1 = panels 1-12
(pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover picture, the facts strip, the who's who strip, the
map panel and the page-14 join-the-dots. Bubble helpers (say, tail_lint, hands) copied from content/AC-1 (FL-5, FL-3).

Held on every panel (script): no lamp, chain or cable is touched by a child; the caretaker is never drawn (panel 18
shows his closed toolbox); on the landing everyone stands on the flat floor, away from the stairs; the stairwell door is
shut only by Signora Rosa, the children well back from its edge; the printer runs only on page 5, children away from it;
while bobs swing, every face is back one ruler-length and only Teo's hand goes in (panel 13). The bobs carry no numbers.
Answer discipline before page 11: no snake, no zig-zag, no tallies, no lamp or bob drawn ahead of another, no lamps on
chains of the same length; the lamps are drawn in one line, each tipped the same way by the same amount.
The frame and bobs are the CAD renders of make_figs.py (cad-frame*.svg, posed by ac_3.py's place_* functions).

Run: .venv/bin/python content/AC-3/illustrations/make_comic.py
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
ORC = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "AC-3", "cad", "oracle.json")))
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




# ---------------------------------------------------------------- AC-3 scene pieces
SKIN = {"teo": "#7b4b2a", "mira": "#b57650", "pia": "#f2c9a0", "ines": "#e8b48e", "rosa": "#e2b08c"}
SHADE, SHADE_D, CHAIN = "#f2d27a", "#b8913a", "#5d646c"


def lamps(p, xs, ytop, lens, ang=0.0, star=None, motion=False, ceiling=True, s=1.0):
    """three lamps, all the same (one round shade), on chains of the given lengths from a ceiling at ytop, each tipped by
    ang degrees (the same for all: none ahead). star = (i, j): a small impact star between shades i and j."""
    o = []
    if ceiling:
        o.append(f'<rect x="0" y="0" width="{p.w:.2f}" height="{ytop:.2f}" fill="#e8dcc6"/>'
                 f'<path d="M0,{ytop:.2f} H{p.w:.2f}" stroke="{INK}" stroke-width="0.6"/>')
    ends = []
    a = math.radians(ang)
    for x, L in zip(xs, lens):
        ex, ey = x + L * math.sin(a), ytop + L * math.cos(a)
        o.append(f'<rect x="{x - 2.4 * s:.2f}" y="{ytop:.2f}" width="{4.8 * s:.2f}" height="{1.6 * s:.2f}" fill="{MIST}" stroke="{INK}" stroke-width="0.35"/>')
        n = max(2, int(L / (2.2 * s)))
        for k in range(n):
            t0 = k / n
            cx, cy = x + (ex - x) * (t0 + 0.5 / n), ytop + (ey - ytop) * (t0 + 0.5 / n)
            o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{0.55 * s:.2f}" ry="{1.05 * s:.2f}" fill="none" stroke="{CHAIN}" stroke-width="{0.4 * s:.2f}" '
                     f'transform="rotate({-ang:.1f} {cx:.2f} {cy:.2f})"/>')
        o.append(f'<g transform="translate({ex:.2f},{ey:.2f}) rotate({-ang:.1f}) scale({s:.3f})">'
                 f'<path d="M-1.4,0 h2.8 v1.6 h-2.8 Z" fill="{MIST}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-7.5,8 Q-7,1.6 0,1.6 Q7,1.6 7.5,8 Z" fill="{SHADE}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M-7.5,8 h15" stroke="{SHADE_D}" stroke-width="0.8"/>'
                 f'<ellipse cx="0" cy="8.6" rx="2" ry="1.1" fill="#fff6cf" stroke="{INK}" stroke-width="0.35"/></g>')
        ends.append((ex, ey))
        if motion:
            for j in (1, 2):
                o.append(f'<path d="M{ex - 9 * s - j * 1.6:.2f},{ey + 3 * s:.2f} q-1.6,{2.2 * s:.2f} 0,{4.4 * s:.2f}" fill="none" stroke="{INK}" stroke-width="0.45" stroke-linecap="round"/>'
                         f'<path d="M{ex + 9 * s + j * 1.6:.2f},{ey + 3 * s:.2f} q1.6,{2.2 * s:.2f} 0,{4.4 * s:.2f}" fill="none" stroke="{INK}" stroke-width="0.45" stroke-linecap="round"/>')
    if star:
        i, j = star
        sx = (ends[i][0] + ends[j][0]) / 2
        sy = (ends[i][1] + ends[j][1]) / 2 + 6 * s
        pts = []
        for k in range(16):
            r = (3.4 if k % 2 == 0 else 1.4) * s
            t = math.pi * k / 8
            pts.append(f"{sx + r * math.cos(t):.2f},{sy + r * math.sin(t):.2f}")
        o.append(f'<polygon points="{" ".join(pts)}" fill="#fff3a0" stroke="{CORAL}" stroke-width="0.4"/>')
    p.raw("".join(o))
    return ends


def landing(p, floor=0.84, door=None, stairs=None, window=None, wall="#efe2cc"):
    """the ground-floor stairwell landing: wall, flat tiled floor; the stairwell door; stairs going up behind a banister"""
    w, h = p.w, p.h
    fy = h * floor
    p.tint(wall)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{fy:.2f}" fill="{wall}"/>',
         f'<rect x="0" y="{fy - 3:.2f}" width="{w:.2f}" height="3" fill="#d9c7a8" stroke="{INK}" stroke-width="0.4"/>',
         f'<rect x="0" y="{fy:.2f}" width="{w:.2f}" height="{h - fy:.2f}" fill="#cfc3b0"/>']
    for i in range(1, 9):
        o.append(f'<path d="M{w * i / 9:.2f},{fy:.2f} L{w * i / 9 + (i - 4.5) * 3:.2f},{h:.2f}" stroke="#b3a68f" stroke-width="0.35"/>')
    if window is not None:
        wx, wy, ww, wh = window
        o.append(f'<rect x="{wx - 2:.2f}" y="{wy - 2:.2f}" width="{ww + 4:.2f}" height="{wh + 4:.2f}" fill="#d6c3a2" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{wx:.2f}" y="{wy:.2f}" width="{ww:.2f}" height="{wh:.2f}" fill="#d8ebf7" stroke="{INK}" stroke-width="0.45"/>'
                 f'<path d="M{wx + ww / 2:.2f},{wy:.2f} v{wh:.2f}" stroke="#d6c3a2" stroke-width="1.4"/>')
    if stairs is not None:
        sx, side = stairs
        x1 = w if side > 0 else 0
        for i in range(6):
            yy = fy - i * 6
            xx = sx + side * i * 7
            if (x1 - xx) * side <= 0:
                break
            o.append(f'<path d="M{xx:.2f},{yy:.2f} V{yy - 6:.2f} H{x1:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
                     f'<rect x="{min(xx, x1):.2f}" y="{yy - 6:.2f}" width="{abs(x1 - xx):.2f}" height="6" fill="#b98a55" opacity="0.55"/>')
        o.append(f'<path d="M{sx:.2f},{fy - 26:.2f} L{x1:.2f},{fy - 26 - 36 * abs(x1 - sx) / 42:.2f}" stroke="#8a6438" stroke-width="2.2" stroke-linecap="round"/>')
        o.append(f'<rect x="{sx - 1.5:.2f}" y="{fy - 28:.2f}" width="3" height="28" fill="#8a6438" stroke="{INK}" stroke-width="0.4"/>')
    if door is not None:
        dx, dw, ang = door        # ang: 0 shut, > 0 swinging (drawn as a narrowing leaf)
        dh = min(fy - 4, 78)
        o.append(f'<rect x="{dx - 2:.2f}" y="{fy - dh - 2:.2f}" width="{dw + 4:.2f}" height="{dh + 2:.2f}" fill="#f6f1e6" stroke="{INK}" stroke-width="0.6"/>')
        if ang:
            k = 1 - ang
            o.append(f'<rect x="{dx:.2f}" y="{fy - dh:.2f}" width="{dw:.2f}" height="{dh:.2f}" fill="#8fb3c9" stroke="{INK}" stroke-width="0.4"/>'
                     f'<path d="M{dx + dw:.2f},{fy - dh:.2f} l{-dw * k:.2f},-3 v{dh + 6:.2f} l{dw * k:.2f},-3 Z" fill="#6f8f5e" stroke="{INK}" stroke-width="0.5"/>')
        else:
            o.append(f'<rect x="{dx:.2f}" y="{fy - dh:.2f}" width="{dw:.2f}" height="{dh:.2f}" fill="#6f8f5e" stroke="{INK}" stroke-width="0.5"/>'
                     f'<rect x="{dx + 3:.2f}" y="{fy - dh + 4:.2f}" width="{dw - 6:.2f}" height="{dh * 0.38:.2f}" fill="#bcd6e4" stroke="{INK}" stroke-width="0.4"/>'
                     f'<path d="M{dx + 2.5:.2f},{fy - dh * 0.45:.2f} h4" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
    p.raw("".join(o))
    return fy


def frame_img(p, xc, ytable, w, name="cad-frame"):
    """the printed frame (CAD render) standing on a table top at ytable; returns a point function (cad-points.json)"""
    P = PTS[name]
    k = w / P["w"]
    y = ytable - k * max(P["foot_l"][1], P["foot_r"][1]) + 0.4
    p.img(F(f"{name}.svg"), xc - w / 2, y, w=w)
    return lambda key: (xc - w / 2 + k * P[key][0], y + k * P[key][1])


def table(p, x0, x1, top, floor, depth=7.0):
    return p.raw(f'<path d="M{x0 + 3:.2f},{top - depth:.2f} H{x1 - 3:.2f} L{x1:.2f},{top:.2f} H{x0:.2f} Z" fill="#d2a873" stroke="{INK}" stroke-width="0.45"/>'
                 f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="3" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
                 + "".join(f'<rect x="{lx:.2f}" y="{top + 3:.2f}" width="2.4" height="{max(0, floor - top - 3):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
                           for lx in (x0 + 3, x1 - 5.4)))


def chair_back(x, top, h):
    """a chair back seen from behind the sitter (covers the legs; the child sits on it)"""
    return (f'<rect x="{x - 7:.2f}" y="{top:.2f}" width="14" height="{h:.2f}" rx="1.2" fill="#c99b64" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M{x - 7:.2f},{top + 4:.2f} h14" stroke="{WOOD_D}" stroke-width="0.6"/>')


def phone(x, y, num=None, s=1.0):
    """the phone timer held up; num drawn >= 4.6 mm (in-art text rule)"""
    o = (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.2f})"><rect x="-4.5" y="-7" width="9" height="14" rx="1.6" fill="#2b2f36" stroke="{INK}" stroke-width="0.4"/>'
         f'<rect x="-3.6" y="-5.6" width="7.2" height="11" rx="0.6" fill="#ffffff"/></g>')
    if num:
        o += (f'<text x="{x:.2f}" y="{y + 1.8 * s:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{4.8 * max(1, s):.2f}" '
              f'font-weight="800" fill="{INK}">{num}</text>')
    return o


def motion_arcs(pts, n=2, L=5.0):
    """front-back swing marks: short curved strokes beside each point (after the reveal only)"""
    o = ""
    for i, (x, y, a) in enumerate(pts):
        for j in range(n):
            r = L + j * 1.8
            o += (f'<path d="M{x - r:.2f},{y + 1:.2f} q{r:.2f},{3 + a:.2f} {2 * r:.2f},0" fill="none" stroke="{INK}" '
                  f'stroke-width="0.4" stroke-linecap="round" transform="rotate({a * 6:.1f} {x:.2f} {y:.2f})"/>')
    return o


def guess_card(p, letter, x, y, w=26):
    """the guess card (the same drawing as the Guess first! card), held by its guesser: bottom edge at y"""
    hh = w * 30 / 54
    m, w_, h_ = nest_svg(F(f"guess-{letter}.svg"), x - w / 2 + 1, y - hh - 1, None, w - 2)
    p.raw(f'<rect x="{x - w / 2:.2f}" y="{y - hh - 2:.2f}" width="{w:.2f}" height="{hh + 2:.2f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' + m)
    return (x - w / 2, y - hh - 2, x + w / 2, y)


def logbook_open(x, y, w, h, inner=""):
    return (f'<g><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + 0.8:.2f}" y="{y + 0.8:.2f}" width="{w / 2 - 1.1:.2f}" height="{h - 1.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="{x + w / 2 + 0.3:.2f}" y="{y + 0.8:.2f}" width="{w / 2 - 1.1:.2f}" height="{h - 1.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>{inner}</g>')


def bags(x, y):
    return (f'<path d="M{x:.2f},{y:.2f} h9 l1,11 h-11 Z" fill="#e9d9b8" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M{x + 2:.2f},{y:.2f} q2.5,-4 5,0" fill="none" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 3:.2f},{y - 2:.2f} l1,-3 l1.4,3" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>')


def toolbox(x, y):
    return (f'<rect x="{x:.2f}" y="{y - 8:.2f}" width="18" height="8" rx="0.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 5:.2f},{y - 8:.2f} v-2.4 h8 v2.4" fill="none" stroke="{INK}" stroke-width="0.8"/>'
            f'<path d="M{x:.2f},{y - 5:.2f} h18" stroke="{INK}" stroke-width="0.35"/>')


def parts_on_table(p, x, ytop, w):
    """the fresh prints lying on the table: two stands, two beam halves, six bobs, a gauge (CAD renders)"""
    p.img(F("cad-stand.svg"), x, ytop - 9, w=9)
    p.img(F("cad-stand.svg"), x + 6, ytop - 9, w=9)
    p.img(F("cad-beam.svg"), x + 15, ytop - 8, w=10)
    p.img(F("cad-beam.svg"), x + 22, ytop - 8, w=10)
    for i in range(6):
        p.img(F("cad-bob.svg"), x + 32 + (i % 3) * 4.6, ytop - 9 + (i // 3) * 3.6, w=5)
    p.img(F("cad-gauge.svg"), x + w - 10, ytop - 9, w=9)


# ======================================================================= page 4: panels 1-4 (the landing)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).alt(
    "The ground-floor stairwell landing. Signora Rosa has just come in through the stairwell door with two shopping bags; "
    "behind her the heavy door swings shut with a bang. Mira, Teo and Pia stand on the flat landing floor, well back from "
    "the door and away from the stairs, and wave at her. The lamps are out of the picture.")
fy = landing(p, door=(4, 26, 0.35), stairs=(64, 1))
p.char("rosa", "stand", "r", x=40, base=fy + 14, h=86)
p.raw(bags(30, fy - 2) + bags(47, fy - 2))
p.char("mira", "stand", "l", x=58, base=p.h - 1, h=52)
p.char("teo", "cheer", "l", x=72, base=p.h - 1, h=50)
p.char("pia", "stand", "l", x=84, base=p.h - 1, h=48)
p.caption("Signora Rosa comes home. Behind her, the stairwell door slams.", w=52)
p.fx("BANG!", 16, 46, size=8, rot=-10)
say(p, "teo", "Hello, Signora Rosa!", x=66, y=52)

p = pg.panel(1).alt(
    "Looking up from the landing: three lamps, all the same round shade, hang from the high ceiling on a long, a middle and "
    "a short chain; the shades hang at nearly one height. All three swing together, drawn in one line and each tipped the "
    "same way by the same amount: no lamp is ahead. Rosa, Teo, Mira and Pia look up from the landing floor.")
fy = landing(p, floor=0.86)
lamps(p, [22, 44, 66], 12, [36, 32, 28], ang=12, motion=True)
p.char("rosa", "stand", "r", x=12, base=p.h + 16, h=80)
p.char("teo", "look", "r", x=34, base=p.h + 6, h=50)
p.char("mira", "think", "l", x=56, base=p.h + 6, h=50)
p.char("pia", "surprised", "l", x=76, base=p.h + 6, h=48)
p.caption("Three lamps, all the same. On a long, a middle and a short chain.", y=2.0, w=60)
say(p, "mira", "They all swing together.", x=56, y=68)

p = pg.panel(2).alt(
    "The same three lamps a moment later: they have drifted apart, and two shades touch in the middle with a small star. "
    "Every lamp has motion lines of the same length; no lamp is drawn ahead, and the two that touch are the middle one "
    "and its neighbour, at the same angle. The children stand to the side of the lamps, not under them; Teo looks up "
    "through the Looker; Pia points up.")
fy = landing(p, floor=0.86)
lamps(p, [26, 44, 62], 12, [36, 32, 28], ang=0, star=(0, 1), motion=True)
p.char("pia", "point", "l", x=60, base=p.h + 4, h=50)
p.char("teo", "look", "l", x=74, base=p.h + 4, h=52)
p.char("mira", "stand", "l", x=86, base=p.h + 6, h=48)
p.fx("Clink!", 14, 70, size=8, rot=-6)
say(p, "teo", "Now they swing apart!", x=60, y=50)
say(p, "pia", "And the shades bump.", x=36, y=74)

p = pg.panel(3).alt(
    "The lamps are close together again, swinging gently, drawn in one line at the same angle. Signora Rosa has put her bags "
    "down and points up, worried; Mira, Teo and Pia stand beside her on the landing floor.")
fy = landing(p, floor=0.86)
lamps(p, [40, 58, 76], 10, [30, 26, 22], ang=6, s=0.85)
p.raw(bags(4, fy + 2))
p.char("rosa", "talk", "r", x=20, base=p.h + 6, h=92)
p.char("mira", "think", "l", x=56, base=p.h + 4, h=50)
p.char("teo", "stand", "l", x=70, base=p.h + 4, h=48)
p.char("pia", "think", "l", x=84, base=p.h + 6, h=46)
say(p, "rosa", "Every time the door slams, they clink.", x=22, y=22, w=34)
say(p, "rosa", "One day a shade will crack!", x=58, y=56, w=32)
pg.save(F("comic-1.svg"))
pg1 = pg

# ======================================================================= page 5: panels 5-8
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).alt(
    "The landing. Pia points up at the chains; Signora Rosa holds her bags again; Mira opens her sun-yellow Logbook; Teo "
    "stands beside them. Everyone is on the flat landing floor, away from the stairs. The lamps hang still, side by side.")
fy = landing(p, floor=0.86)
lamps(p, [14, 28, 42], 5, [14, 12, 10], ang=0, s=0.6)
p.char("pia", "point", "r", x=12, base=p.h - 1, h=50)
p.char("rosa", "stand", "r", x=40, base=p.h - 1, h=84)
p.raw(bags(44, fy + 4))
p.char("teo", "stand", "l", x=62, base=p.h + 4, h=44)
p.char("mira", "write", "l", x=80, base=p.h + 2, h=48)
say(p, "pia", "Mira, the caretaker can change the chains!", x=18, y=44)
say(p, "rosa", "Which change stops the clink?", x=64, y=28)
say(p, "mira", "Teo, Pia, let's ask Signora Ines.", x=70, y=70, w=28)

p = pg.panel(1).bg("humroom", pan=0.2).alt(
    "The Hum Room in the basement. Signora Ines stands by the workbench in her sky-blue coverall. Coil sits in the plant pot "
    "by the window with question-mark antennae. Mira, Teo and Pia come in. The printer stands in the far corner, switched "
    "off. No frame yet.")
p.coil("question", x=80, base=64, h=9)
p.char("ines", "ask", "l", x=70, base=p.h - 2, h=96)
p.char("mira", "stand", "r", x=14, base=p.h - 1, h=56)
p.char("teo", "stand", "r", x=28, base=p.h - 1, h=52)
p.char("pia", "stand", "r", x=42, base=p.h - 1, h=50)
p.caption("The Hum Room: Signora Ines and Coil the snail.", w=50)
say(p, "ines", "How could you find out?", x=50, y=40)

p = pg.panel(2).bg("humroom", pan=0.7).alt(
    "The printer in the far corner has stopped; the children stand back at the table, away from it. Signora Ines has carried "
    "the new prints to the table: two stands, two beam halves, six bobs and a gauge, lying flat. Teo's hand had reached for "
    "a bob; he stops it in mid-air, his other hand up, palm out. Nothing is built; no bob hangs.")
table(p, 4, 70, 92, p.h - 2)
parts_on_table(p, 8, 92, 60)
p.char("ines", "talk", "l", x=78, base=p.h - 2, h=94)
p.char("teo", "surprised", "r", x=16, base=p.h + 14, h=54)
p.char("mira", "stand", "r", x=34, base=p.h + 18, h=48)
p.char("pia", "think", "r", x=50, base=p.h + 18, h=48)
p.caption("Ines prints a frame and six bobs.", w=44)
say(p, "teo", "Wait! Guess-then-Go first!", x=26, y=60, w=34)

p = pg.panel(3).bg("humroom", pan=0.45).alt(
    "The table. The frame stands built, its feet taped down; six bobs hang still from their string loops, bob 1 with the "
    "longest string on the left, bob 6 with the shortest on the right. Signora Ines, beside the table, points at bob 1 "
    "and bob 6. Mira, Teo and Pia sit on chairs in front of the table, one ruler-length back, hands in their laps. No "
    "motion lines.")
table(p, 2, 66, 74, p.h - 2)
f = frame_img(p, 34, 74, 58)
p.char("ines", "talk", "l", x=80, base=p.h - 2, h=94)
p.char("mira", "stand", "r", x=12, base=p.h + 22, h=46)
p.char("teo", "stand", "r", x=30, base=p.h + 22, h=46)
p.char("pia", "stand", "l", x=48, base=p.h + 22, h=46)
say(p, "ines", "Bob 1 is long. Bob 6 is short.", x=24, y=12, w=40)
say(p, "ines", "Hands out of the frame when they swing!", x=58, y=90, w=30)
pg.save(F("comic-2.svg"))
pg2 = pg

# ======================================================================= page 6: panels 9-12 (row height for the guess box)
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9)
p = pg.panel(0).bg("humroom", pan=0.45).alt(
    "The table with the frame; the six bobs hang still. Signora Ines stands beside it, hands in her coverall pockets. Teo "
    "holds up his guess card: the frame with bob 1 circled. Nothing swings.")
table(p, 30, 88, 44, p.h)
frame_img(p, 62, 44, 34)
p.char("ines", "stand", "l", x=80, base=p.h + 6, h=66)
p.char("teo", "stand", "r", x=16, base=p.h + 10, h=50)
guess_card(p, "a", 30, 64, 22)
say(p, "ines", "Which makes more swings in 10 seconds?", x=58, y=10, w=44)
say(p, "teo", "My guess: bob 1. It swings the biggest.", x=40, y=30, w=30)

p = pg.panel(1).bg("humroom", pan=0.6).alt(
    "Mira holds up her guess card: two bobs side by side with an equals sign between them. Her Logbook lies open beside "
    "her. Pia looks at her. The bobs hang still.")
p.char("mira", "stand", "r", x=26, base=p.h + 10, h=54)
guess_card(p, "c", 40, 50, 24)
p.raw(logbook_open(4, 56, 18, 9))
p.char("pia", "think", "l", x=76, base=p.h + 10, h=52)
say(p, "mira", "My guess: the same. They're all the same.", x=50, y=14, w=40)

p = pg.panel(2).bg("humroom", pan=0.3).alt(
    "Pia holds up her guess card: the frame with bob 6 circled. With her other hand she points at the beam above bob 6 on the "
    "frame behind her. The bobs hang still.")
table(p, 40, 88, 40, p.h)
frame_img(p, 66, 40, 32)
p.char("pia", "point", "r", x=22, base=p.h + 10, h=52)
guess_card(p, "b", 14, 54, 22)
say(p, "pia", "My guess: bob 6. It's nearest the beam.", x=30, y=12, w=40)

p = pg.panel(3).bg("humroom", pan=0.5).alt(
    "The three children tap fists in front of the frame, their guess cards in their other hands. Signora Ines stands by the "
    "table; Coil, in the plant pot, has dotted antennae. Every bob hangs still; no result.")
table(p, 52, 88, 40, p.h)
frame_img(p, 72, 40, 28)
p.char("teo", "cheer", "r", x=14, base=p.h + 10, h=48)
p.char("mira", "cheer", "r", x=31, base=p.h + 12, h=46)
p.char("pia", "cheer", "l", x=48, base=p.h + 12, h=46)
p.char("ines", "stand", "l", x=82, base=p.h + 4, h=62)
p.coil("wait", x=84, base=26, h=6)
p.fx("Tap!", 22, 26, size=6.5)
say(p, "teo", "Guess-then-Go!", x=18, y=9)
p.caption("Your turn!", x=60, y=58)
pg.save(F("comic-3.svg"))
pg3 = pg

# ======================================================================= page 11: panels 13-16
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.45).alt(
    "The Hum Room table, the frame with its feet taped down. Teo sits upright on a chair in front, his arm stretched out, "
    "his face back one ruler-length, letting go of bob 6; bobs 1 to 5 already swing at different angles. Mira and Pia sit "
    "beside him, one ruler-length back, hands in their laps. Signora Ines stands at the side holding the phone timer. "
    "Coil is in the plant pot.")
table(p, 18, 78, 70, p.h)
f = frame_img(p, 48, 70, 46)
p.raw(motion_arcs([(*f(f"bob{i}"), a) for i, a in zip(range(1, 6), (2, -1, 3, -2, 1))]))
p.char("teo", "point", "r", x=30, base=p.h + 6, h=58)
p.char("mira", "stand", "r", x=10, base=p.h + 14, h=50)
p.char("pia", "stand", "l", x=60, base=p.h + 14, h=50)
p.char("ines", "stand", "l", x=82, base=p.h - 2, h=86)
p.raw(phone(*hands(82, p.h - 2, 86, "talk-l")))
p.coil("idle", x=84, base=40, h=6)
p.caption("Teo can't wait. He starts the bobs by hand, one at a time.", w=56)
say(p, "teo", "Go, go, go!", x=12, y=46)

p = pg.panel(1).bg("humroom", pan=0.45).alt(
    "The six bobs swing every which way, twisting: a jumble of motion lines. The phone timer in Signora Ines's hand shows "
    "10. The children stare from their chairs, hands in their laps; Teo scratches his curls.")
table(p, 18, 78, 66, p.h)
f = frame_img(p, 46, 66, 46)
p.raw(motion_arcs([(*f(f"bob{i}"), a) for i, a in zip(range(1, 7), (3, -3, 1, -4, 4, -2))], n=3))
p.char("teo", "think", "r", x=30, base=p.h + 12, h=56)
p.char("mira", "surprised", "r", x=10, base=p.h + 14, h=50)
p.char("pia", "surprised", "l", x=54, base=p.h + 14, h=50)
p.char("ines", "ask", "l", x=80, base=p.h - 2, h=88)
p.raw(phone(80 - 0.2 * 88, p.h - 2 - 0.5 * 88, "10", 1.1))
p.fx("Wobble, wobble!", 30, 14, size=6.4)
say(p, "ines", "Ten! What was different at the start?", x=60, y=34, w=36)

p = pg.panel(2).bg("humroom", pan=0.45).alt(
    "The bobs hang still again. Pia, standing at the end of the table, holds the ruler flat against the fronts of all six "
    "bobs, both hands on its end outside the frame, and pushes them back a little. Teo and Mira watch from their chairs, faces back.")
table(p, 18, 82, 70, p.h)
f = frame_img(p, 50, 70, 50, name="cad-frame-back")
b1, b6 = f("bob1"), f("bob6")
p.char("pia", "build", "r", x=8, base=p.h - 2, h=70)
hx, hy = hands(8, p.h - 2, 70, "build")
# the ruler: one straight bar flat across the six middle holes (right end higher), as in the step-10 picture;
# Pia holds its left end, outside the frame
dx, dy = b6[0] - b1[0], b6[1] - b1[1]
ra = (hx, b1[1] + (hx - b1[0]) * dy / dx)
rb = (b6[0] + 5, b6[1] + 5 * dy / dx)
p.raw(f'<path d="M{ra[0]:.2f},{ra[1]:.2f} L{rb[0]:.2f},{rb[1]:.2f}" fill="none" stroke="{INK}" stroke-width="3.3" stroke-linecap="round"/>'
      f'<path d="M{ra[0]:.2f},{ra[1]:.2f} L{rb[0]:.2f},{rb[1]:.2f}" fill="none" stroke="#f4f1e6" stroke-width="2.6" stroke-linecap="round"/>')
if abs(hy - ra[1]) > 0.5:
    p.raw(f'<path d="M{hx:.2f},{hy:.2f} L{ra[0]:.2f},{ra[1]:.2f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>')
p.coil("idle", x=b6[0] + 12, base=b6[1] + 4, h=5)
p.char("teo", "stand", "r", x=42, base=p.h + 16, h=48)
p.char("mira", "stand", "l", x=64, base=p.h + 16, h=48)
p.caption("Pia pushes all six back about 2 cm, with the ruler.", w=56)
p.fx("Whoosh!", 67, 11, size=6)
say(p, "pia", "Now all at once. Go!", x=26, y=50)

p = pg.panel(3).bg("humroom", pan=0.45).alt(
    "After the ruler start: Signora Ines's timer shows 10 and the six bobs hang in one line again; behind them a faint "
    "wavy line shows the snake they made, the short bobs on the right ahead. Teo points at bob 6; Mira writes in her "
    "Logbook. All three sit one ruler-length back.")
table(p, 22, 74, 56, p.h)
f = frame_img(p, 48, 56, 40)
pts = [f(f"bob{i}") for i in range(1, 7)]
p.raw(f'<path d="M' + " L".join(f"{x:.2f},{y + 6 + 3 * math.sin(i * 1.1):.2f}" for i, (x, y) in enumerate(pts)) +
      f'" fill="none" stroke="{PLUM}" stroke-width="0.6" stroke-dasharray="1.4 1"/>')
p.char("pia", "cheer", "r", x=10, base=p.h + 8, h=54)
p.char("teo", "point", "r", x=36, base=p.h + 8, h=54)
p.char("mira", "write", "l", x=62, base=p.h + 8, h=52)
p.char("ines", "stand", "l", x=88, base=p.h - 2, h=70)
p.raw(phone(88 - 0.2 * 70, p.h - 2 - 0.5 * 70, "10", 1.1))
say(p, "pia", "Ten! All six together again!", x=14, y=68)
say(p, "teo", f"Bob 6: {ORC['n6_model']:.0f} swings. Bob 1: {ORC['n1_model']:.0f}!", x=40, y=72)
say(p, "mira", "The short one swings faster!", x=64, y=76)
pg.save(F("comic-4.svg"))
pg4 = pg

# ======================================================================= page 12: panels 17-20
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("humroom", pan=0.8).alt(
    "Mira's Logbook lies open at her guess, two bobs with an equals sign; her hand holds a rubber over it. Pia puts a hand "
    "on Mira's arm. Teo looks on. On the board behind, a card shows a band stretched over three pins, its short part wobbling.")
p.char("mira", "write", "r", x=48, base=p.h + 8, h=56)
mx, my = hands(48, p.h + 8, 56, "build")
lb = logbook_open(mx - 10, my - 2, 26, 13)
p.raw(lb)
m, _, _ = nest_svg(F("guess-c.svg"), mx + 3.4, my - 1.2, None, 11)
p.raw(m)
p.raw(f'<rect x="{mx + 1:.2f}" y="{my - 5:.2f}" width="6" height="3.4" rx="0.8" fill="#f4a6b4" stroke="{INK}" stroke-width="0.4"/>')
p.char("pia", "talk", "r", x=14, base=p.h + 8, h=52)
p.char("teo", "think", "l", x=82, base=p.h + 10, h=46)
# the band on the board (the earlier idea the caption recalls): a card pinned on the board, a band stretched over
# three pins; its short part (right) wobbles fast, its long part slowly
p.raw(f'<rect x="62" y="15.5" width="22" height="12" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M65,21.5 L81,21.5" stroke="{CORAL}" stroke-width="0.9"/>'
      f'<path d="M75.5,19 q1.4,2.5 0,5 M77.5,18.6 q1.6,2.9 0,5.8 M79.5,19 q1.4,2.5 0,5" fill="none" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M67,20.2 q3,1.3 6,0" fill="none" stroke="{INK}" stroke-width="0.3"/>'
      + "".join(f'<circle cx="{x}" cy="21.5" r="0.9" fill="{INK}"/>' for x in (65, 74, 81)))
p.caption("Remember the stretched band? Its shorter part wobbled faster.", x=2.5, y=2.5, w=60)
say(p, "pia", "Wait! What did your guess teach you?", x=18, y=56)
# round 3 D: one Mira bubble beside her head, off her body and her Logbook, its tail to her mouth (two Mira
# bubbles found no place whose tails did not cross)
_mf = [c for c in p.chars if c["who"] == "mira"][-1]["faces"][0]
_body = (_mf[0] - 16, _mf[1] + _mf[2], _mf[0] + 16, p.h)
say(p, "mira", "Strings matter! I'll keep it. Best Wrong Guesses!", x=67, y=60, w=30, avoid=[_body])

p = pg.panel(1).alt(
    "Back on the landing. The three lamps now hang on three chains of the same length, side by side. The caretaker's closed "
    "toolbox stands by the wall; he is not drawn. Signora Rosa, Mira, Teo and Pia stand on the flat landing floor, away "
    "from the stairs, looking up. Pia holds her Logbook page with the counts.")
fy = landing(p, floor=0.86)
lamps(p, [30, 48, 66], 12, [30, 30, 30])
p.raw(toolbox(68, fy + 2))
p.char("rosa", "cheer", "r", x=14, base=p.h + 6, h=84)
p.char("mira", "stand", "l", x=38, base=p.h + 16, h=48)
p.char("teo", "look", "l", x=52, base=p.h + 16, h=46)
p.char("pia", "write", "l", x=84, base=p.h + 18, h=46)
p.caption("The caretaker hangs all three lamps on chains of the same length.", x=34, y=50, w=52)

p = pg.panel(2).alt(
    "Signora Rosa shuts the stairwell door hard, on purpose, her hand on the handle, then claps. The children stand well "
    "back from the door and to the side of the lamps. Above, the three lamps on equal chains swing side by side, in one "
    "line. Coil arrives last, slowly, on the landing floor, just as the lamps stop.")
fy = landing(p, floor=0.86, door=(60, 24, 0))
lamps(p, [16, 32, 48], 8, [26, 26, 26], ang=8, motion=True, s=0.8)
p.char("rosa", "talk", "l", x=56, base=p.h + 4, h=84)
p.char("mira", "cheer", "r", x=10, base=p.h + 4, h=42)
p.char("teo", "cheer", "r", x=24, base=p.h + 4, h=40)
p.char("pia", "cheer", "r", x=37, base=p.h + 4, h=40)
p.coil("trail", x=80, base=p.h - 3, h=7)
p.fx("BANG!", 76, 40, size=8)
p.caption("Same length: they swing together. No clink!", x=2.5, y=40, w=44)

p = pg.panel(3).alt(
    "The next morning: a small clock on the wall shows morning. Sunlight through the stairwell window puts a small rainbow "
    "on the landing wall. Teo and Pia look at the rainbow on the wall, not at the window; Mira points at it. Coil is on the "
    "floor below with question-mark antennae. Nobody looks at the sun.")
fy = landing(p, floor=0.86, window=(6, 14, 22, 30))
rb = "".join(f'<path d="M48,{60 - i * 1.6:.2f} q14,-12 28,0" fill="none" stroke="{c}" stroke-width="1.6"/>'
             for i, c in enumerate(("#7a4fa3", "#2f6fb0", "#2e8b57", "#e0a100", "#ee8a1c", "#d4553a")))
p.raw(f'<path d="M28,24 L48,58 M28,40 L76,60" stroke="#fff3b0" stroke-width="2.5" opacity="0.6"/>' + rb)
p.raw(f'<circle cx="80" cy="14" r="5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/><path d="M80,14 v-3.4 M80,14 l2.6,1.2" stroke="{INK}" stroke-width="0.5"/>')
p.char("teo", "look", "r", x=30, base=p.h + 14, h=50)
p.char("pia", "think", "r", x=50, base=p.h + 16, h=48)
p.char("mira", "point", "r", x=12, base=p.h + 14, h=50)
p.coil("question", x=76, base=p.h - 3, h=7)
say(p, "teo", "Look! A rainbow on the wall!", x=56, y=84, w=30)
pg.save(F("comic-5.svg"))
pg5 = pg


# ======================================================================= cover, facts, map, activity, who's who
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt(
        "The stairwell landing, seen from the flat landing floor. A small table stands against the wall, away from the "
        "stairs; on it the printed frame: two stands, the beam across their heads and six bobs hanging still in a row from "
        "their string loops, the longest string on the left, the shortest on the right. Mira, Teo and Pia sit on the "
        "landing floor in front of the table, faces back, looking. High above, three lamps, all the same, hang still on a "
        "long, a middle and a short chain. Coil sits on the table's edge with question-mark antennae. Nothing moves.")
    fy = landing(p, floor=0.80, stairs=(150, 1))
    lamps(p, [50, 74, 98], 6, [14, 11, 8], s=0.8)
    table(p, 40, 124, 78, fy + 6)
    frame_img(p, 82, 78, 66)
    p.coil("question", x=46, base=78, h=8)
    p.char("mira", "stand", "r", x=40, base=p.h + 18, h=56)
    p.char("teo", "look", "r", x=82, base=p.h + 18, h=54)
    p.char("pia", "stand", "l", x=122, base=p.h + 18, h=54)
    pg.save(F("cover.svg"))


def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "35 min (6–8) · 50 min (9–12)"),
             (["icon-difficulty-2"], "difficulty 2"),
             (["icon-print-hours"], f"print about {ORC['print_h']:.1f} h, {ORC['mass_g']:.0f} g (model estimate)"),
             (["arc-1"], "builds on: Stretch a Note (AC-2),\nfair timing with a phone timer (MS-2)"), (["icon-warning"], "Grown-up: page 2 first")]
    pg = ComicPage("Facts", h=34, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, t) in enumerate(cells):
        r, c = divmod(i, 3) if i < 3 else (1 if i < 5 else 2, 0 if i == 3 else 1 if i == 4 else 0)
        if i < 3:
            x, y = (2, 64, 150)[c], 1
        elif i == 3:
            x, y = 2, 10.5
        elif i == 4:
            x, y = 96, 10.5
        else:
            x, y = 2, 20
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 8, y, 7.5)
        tx = x + 9 + 8 * max(0, len(icons) - 1)
        # round 3 P: the builds-on cell names both episodes; it runs on two lines (same 4.0 type), the second
        # beside "Grown-up: page 2 first"
        body = t if "\n" not in t else "".join(f'<tspan x="{tx:.1f}" dy="{0 if k == 0 else 4.6}">{u}</tspan>'
                                                for k, u in enumerate(t.split("\n")))
        p.raw(f'<text x="{tx:.1f}" y="{y + 5.3:.1f}" font-family="{FONT}" font-size="4.0" '
              f'font-weight="600" fill="{INK}">{body}</text>')
    p.raw(f'<text x="178" y="30.3" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def mapmark():
    pg = ComicPage("Mark the map", h=34, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.0).alt(
        "The journey map on the wall: circle 16, circle 17 and circle 18 on a dotted trail. Pia points at circle 17. In "
        "circle 17 the worked example: a long bob and a short bob, each with small swing marks. The trail from circle 17 "
        "to circle 18 is coloured in, and Coil arrives last along it.")
    C = {17: (33, 16), 18: (53, 22)}
    p.raw(f'<path d="M18,6 Q22,10 25,12" fill="none" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.6 1.2"/>'
          f'<path d="M33,16 Q44,27 53,22" fill="none" stroke="{SUN}" stroke-width="2.4" stroke-linecap="round"/>')
    for n, (x, y) in C.items():
        p.raw(f'<circle cx="{x}" cy="{y}" r="{8 if n == 17 else 5}" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{"" if n == 17 else "1.4 1"}"/>')
    p.raw(f'<text x="53" y="23.6" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{MIST}">18</text>'
          f'<text x="33" y="6.6" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">17</text>')
    p.raw(f'<path d="M27,10 h12" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M30,10 L30,20 M36,10 L36,15" stroke="{INK}" stroke-width="0.35"/>'
          f'<circle cx="30" cy="20.5" r="1.6" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
          f'<circle cx="36" cy="15.5" r="1.6" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
          f'<path d="M27.6,22.6 q2.4,1.4 4.8,0 M33.6,17.6 q2.4,1.4 4.8,0" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    p.coil("trail", x=45, base=29, h=5)
    p.char("pia", "point", "r", x=8, base=34.5, h=32)
    pg.save(F("mapmark.svg"))


def activity():
    import activities as A
    T = lambda x, y: (40 + (x - 20) * 0.72, 8 + (y - 8) * 0.55)
    # feet dots (1, 12, 13, 22) and the ground 6 mm higher than round 2, so their numbers clear the panel's bottom border
    pts = [T(*q) for q in [(20, 84), (45, 8), (135, 8), (160, 84), (144, 84), (124, 32), (102, 32), (102, 76), (78, 76), (78, 32), (56, 32), (36, 84)]]

    def scene(p):
        g = lambda x, y: "{:.2f},{:.2f}".format(*T(x, y))
        gy = T(0, 85)[1]   # ground only outside the swing's feet, so no line crosses the numbers 1, 10, 16, 17, 22
        p.raw(f'<path d="M0,{gy:.2f} H33 M149,{gy:.2f} H182" stroke="{INK}" stroke-width="0.6"/>')
        p.char("ines", "stand", "l", x=160, base=52.5, h=48)
        p.char("pia", "stand", "r", x=8, base=52.5, h=28)
        p.char("mira", "stand", "r", x=20, base=52.5, h=28)
        p.coil("idle", x=176, base=52.4, h=4)
        # round 3 D (PAGE12_ROTATION row J, "the park swing and its arc"): the seat's arc, a dashed curve with an
        # arrowhead under the seat, clear of every dot and number
        p.raw(f'<path d="M66,50.6 Q90,61.6 113.5,50.6" fill="none" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.8 1.2"/>'
              f'<path d="M110.6,50.4 L114.4,49.9 L113.0,53.4 Z" fill="{INK}"/>')
    A.join_dots(F("activity.svg"), points=pts, n=22, h=60, start_corner="left", box=(min(q[0] for q in pts), min(q[1] for q in pts),
                max(q[0] for q in pts) - min(q[0] for q in pts), max(q[1] for q in pts) - min(q[1] for q in pts)), scene=scene,
                title="Join the dots", label="the park swing: a tall frame with two long chains and a seat, nothing pre-drawn")


def whos_who():
    from comic import check_names
    import whoswho as WW
    cast = check_names([(4, pg1), (5, pg2), (6, pg3), (11, pg4), (12, pg5)], item="AC-3")
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast or c == "coil"]
    WW.whoswho(order, F("whoswho.svg"), roles={"rosa": "neighbour"}, w=150.0)


if __name__ == "__main__":
    tail_lint()
    cover()
    facts()
    mapmark()
    activity()
    whos_who()
