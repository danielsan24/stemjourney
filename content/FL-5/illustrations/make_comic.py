#!/usr/bin/env python3
"""FL-5 comic script (16-page booklet: tools/booklet_format.py FL-5; guide: design/COMIC_HOWTO.md).

Words: content/FL-5/script.md (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 13-14). Also the cover picture, the
facts and home-kit strips, the map panel, the everyday-life tiles and the page-16 activity (type F, finish the screw).
The device in the story is the CAD render of make_comic_figs.py (cad-*.svg, cad-points.json).

Story rules (script Held line): Ines is within reach wherever open water is in the picture (rain tub, bowl, sink); the
two seed trays stand on the courtyard table beside the bowl: the low tray's edge as high as the cup's rim, the high
tray on a plank, its edge as high as the top of flag H; the child who turns keeps the other hand on the bowl's rim;
nobody points at the screw while it turns; no words drawn into the art except the numbers 25 and 45, the arrow numbers
1 and 2 and the letter H. Answer discipline (pages 1-12): the screw is never in a seat, no water in the cup, no count.

Run: .venv/bin/python content/FL-5/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, ColourPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT  # noqa: E402

F = lambda n: os.path.join(HERE, n)
PTS = json.load(open(F("cad-points.json")))
ORC = json.load(open(os.path.join(HERE, "..", "..", "..", "experiments", "FL-5", "cad", "oracle.json")))
WOOD, WOOD_D = "#b98a55", "#8a6438"
WATER, WATER_EDGE = "#8ec1ea", "#3f7fbf"
SOIL = "#6b4a2e"
SKIN = "#d9a47a"


# ---------------------------------------------------------------- bubbles: tails that end at the mouth (helper code from
# content/FL-3/illustrations/make_comic.py, a passed booklet)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX, GOAL = [], 0.9, 0.88   # 0.9 face radii, as in every episode; the fix is always placement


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
            print(f"NO PLACE panel {p.page.first + p.i}: {text!r} face={[tuple(round(v) for v in f_) for f_ in c['faces']]} mouth={tuple(round(v) for v in c['mouth'])} bw={bw:.0f} bh={bh:.0f} prev={(round(prev['cx']),round(prev['cy'])) if prev else None}")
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
            "talk-r": (x + 0.2 * h, base - 0.5 * h), "talk-l": (x - 0.2 * h, base - 0.5 * h),
            "hold-teo": (x + 0.158 * h, base - 0.38 * h), "hold-ines": (x + 0.204 * h, base - 0.55 * h)}.get(pose, (x, base - 0.35 * h))


# ---------------------------------------------------------------- props (panel mm)
def table(x0, x1, y, floor, leg=True):
    o = f'<rect x="{x0:.2f}" y="{y:.2f}" width="{x1 - x0:.2f}" height="2.6" rx="0.6" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
    if leg:
        for lx in (x0 + 3, x1 - 5):
            o += f'<rect x="{lx:.2f}" y="{y + 2.6:.2f}" width="2.2" height="{floor - y - 2.6:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
    return o


def tub(x, y, w=18, h=16):
    """the rain tub: knee-high, open at the top, water inside"""
    return (f'<path d="M{x:.2f},{y:.2f} h{w} l-1.6,{h} h{-(w - 3.2):.2f} Z" fill="#5d7f94" stroke="{INK}" stroke-width="0.6"/>'
            f'<ellipse cx="{x + w / 2:.2f}" cy="{y:.2f}" rx="{w / 2:.2f}" ry="2.2" fill="{WATER}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x + 1:.2f},{y + h * 0.4:.2f} h{w - 2.2:.2f} M{x + 1.4:.2f},{y + h * 0.75:.2f} h{w - 3:.2f}" stroke="{INK}" stroke-width="0.4"/>')


def tray_v(x, y, w, d=4.5):
    return (f'<path d="M{x:.2f},{y:.2f} h{w:.2f} l-0.8,{d} h{-(w - 1.6):.2f} Z" fill="#8a5a34" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 0.8:.2f},{y + 0.4:.2f} q{w / 4:.2f},-1.4 {w / 2 - 0.8:.2f},0 q{w / 4:.2f},1.2 {w / 2 - 0.8:.2f},0" fill="{SOIL}"/>')


def plank_v(x, y, w, t=2.6):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{t:.2f}" fill="#c49a62" stroke="{INK}" stroke-width="0.45"/>'


def trays_on_table(x_low, x_high, ytab, w=16):
    """the low tray on the table top, the high tray on its plank (about 3 cm higher)"""
    return plank_v(x_high - 1.5, ytab - 2.6, w + 3) + tray_v(x_high, ytab - 2.6 - 4.5, w) + tray_v(x_low, ytab - 4.5, w)


def mug(x, y, s=1.0, full=False, slop=False):
    o = (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.2f})"><path d="M-2.4,-3 h4.8 v5.4 q0,0.8 -0.8,0.8 h-3.2 q-0.8,0 -0.8,-0.8 Z" '
         f'fill="{SKY}" stroke="{INK}" stroke-width="0.4"/><path d="M2.4,-1.8 q1.8,0 1.8,1.5 q0,1.5 -1.8,1.5" fill="none" stroke="{INK}" stroke-width="0.45"/>')
    if full:
        o += f'<ellipse cx="0" cy="-3" rx="2.4" ry="0.6" fill="{WATER}" stroke="{INK}" stroke-width="0.25"/>'
    if slop:
        o += f'<path d="M-2.4,-3 q-1.2,1.5 -1,3.5" fill="none" stroke="{WATER_EDGE}" stroke-width="0.6"/>' + \
             f'<circle cx="-3.6" cy="2.2" r="0.6" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="0.2"/>'
    return o + "</g>"


def printer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="30" height="26" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="3" y="3" width="24" height="17" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="12" y="11" width="6" height="9" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="10" y="4" width="10" height="2.4" fill="{MIST}"/><path d="M4,19 h22" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="26" cy="23" r="1.1" fill="{LEAF}"/></g>')


def logbook_closed(x, y, w=7, h=9, rot=0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="0.6" '
            f'fill="{SUN}" stroke="{INK}" stroke-width="0.45"/><path d="M{-w / 2 + 1},{-h / 2} v{h}" stroke="{INK}" stroke-width="0.3"/></g>')


def cad(p, name, x, y, w):
    """place a CAD render (cad-<name>.svg) with its top-left at (x, y), w wide; returns a point mapper"""
    P = PTS[name]
    k = w / P["w"]
    p.img(F(f"cad-{name}.svg"), x, y, w=w)
    return lambda key: (x + k * P[key][0], y + k * P[key][1]), k


def level_line(a, b, col=PLUM):
    return (f'<path d="M{a[0]:.2f},{a[1]:.2f} H{b[0]:.2f}" stroke="#ffffff" stroke-width="1.1"/>'
            f'<path d="M{a[0]:.2f},{a[1]:.2f} H{b[0]:.2f}" stroke="{col}" stroke-width="0.6" stroke-dasharray="1.4 1"/>')


def drop(x, y, k=1.0):
    return (f'<path d="M{x:.2f},{y - 1.6 * k:.2f} q{1.1 * k:.2f},{1.4 * k:.2f} {1.1 * k:.2f},{2.2 * k:.2f} '
            f'a{1.1 * k:.2f},{1.1 * k:.2f} 0 0 1 {-2.2 * k:.2f},0 q0,{-0.8 * k:.2f} {1.1 * k:.2f},{-2.2 * k:.2f} Z" '
            f'fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="{0.3 * k:.2f}"/>')


def turn_arc(cx, cy, r, way, col):
    """a turning arrow round the crank (way 1 or 2: the arrow numbers cut into the crank), drawn as an arc"""
    a0, a1 = (200, 470) if way == 1 else (340, 70)
    pts = []
    for i in range(25):
        a = math.radians(a0 + (a1 - a0) * i / 24)
        pts.append((cx + r * math.cos(a), cy + 0.6 * r * math.sin(a)))
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    ang = math.atan2(yb - ya, xb - xa)
    hd = 2.4
    bx, by = xb - hd * math.cos(ang), yb - hd * math.sin(ang)
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts[:-1]) + f" L{bx:.2f},{by:.2f}"
    px, py = -math.sin(ang), math.cos(ang)
    tri = f"{xb:.2f},{yb:.2f} {bx + px * 1.5:.2f},{by + py * 1.5:.2f} {bx - px * 1.5:.2f},{by - py * 1.5:.2f}"
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.6"/><path d="{d}" fill="none" stroke="{col}" stroke-width="0.8"/>'
            f'<polygon points="{tri}" fill="{col}" stroke="{INK}" stroke-width="0.2"/>')


def num_badge(x, y, n, col):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
            f'<text x="{x:.2f}" y="{y + 1.7:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.8" font-weight="800" fill="{col}">{n}</text>')


def card_held(x, y, letter, w=24):
    """a guess card (the same drawing as the Guess first! card), held at its bottom edge by the guesser"""
    from comic import nest_svg
    m, w_, h_ = nest_svg(F(f"card-{letter}-held.svg"), x - w / 2, y - w * 22 / 50, None, w)
    return m, (x - w / 2, y - w * 22 / 50, x + w / 2, y)


def table_front(x0, x1, top, floor, depth=9.0):
    """the courtyard table seen from the front: its top (a strip going back), the front edge and two legs"""
    return (f'<path d="M{x0 + 3:.2f},{top - depth:.2f} H{x1 - 3:.2f} L{x1:.2f},{top:.2f} H{x0:.2f} Z" fill="#d2a873" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="3.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
            + "".join(f'<rect x="{lx:.2f}" y="{top + 3.2:.2f}" width="2.4" height="{floor - top - 3.2:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
                      for lx in (x0 + 3, x1 - 5.4)))


def table_scene(p, name, xc, top, w, floor=129.0, x0=None, x1=None):
    """the table with a CAD render standing on it: the render's table line (its front-left corner) sits on the table top.
    Draw characters who stand behind the table before calling this. Returns the point mapper."""
    P = PTS[name]
    k = w / P["w"]
    x = xc - w / 2
    y = top - k * P["table_l"][1] - 1.0
    p.raw(table_front(x0 if x0 is not None else x - 2, x1 if x1 is not None else x + w + 2, top, floor))
    f, _ = cad(p, name, x, y, w)
    return f


# ======================================================================= page 4: panels 1-4
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("street", pan=0.1, zoom=1.15).alt(
    "The courtyard of Spindle Street on a sunny morning. A small open rain tub stands on the paving; Signora Ines stands right "
    "beside it with one hand on its rim. On the courtyard table: two seed trays of dry brown soil, the low one on the table top, "
    "the high one on a thick plank lying flat on the table. Mira walks to the high tray with a full plastic mug; water slops "
    "over its side. Pia and Teo hold empty mugs.")
p.raw(tub(2, 98, 18, 22))
p.char("ines", "stand", "r", x=22, base=124, h=82)
p.raw(table_front(50, 88, 92, 129, 6))
p.raw(trays_on_table(54, 70, 92, 15))
p.char("pia", "stand", "r", x=36, base=128, h=50)
p.raw(mug(*hands(36, 128, 50, "build"), 1.0))
p.char("teo", "stand", "r", x=48, base=130, h=50)
p.raw(mug(*hands(48, 130, 50, "build"), 1.0))
p.char("mira", "build", "r", x=66, base=134, h=54)
mx, my = hands(66, 134, 54, "build")
p.raw(mug(mx + 3, my - 1, 1.1, full=True, slop=True))
p.caption("Mira, Pia and Teo water a low tray and a high tray.", w=60)
p.fx("Splish!", 72, 70, size=6)
say(p, "mira", "Mug after mug. So slow!", x=66, y=44, w=28)

p = pg.panel(1).bg("street", pan=0.55, zoom=1.3).alt(
    "Same place. Pia stands at the table beside the plank and looks at the high tray, an empty mug in her hand. A wet trail "
    "of spilt water runs across the paving. Ines stands beside the rain tub.")
p.raw(f'<path d="M4,124 q20,-4 34,1 q18,4 44,-1" fill="none" stroke="{WATER}" stroke-width="2.2" stroke-linecap="round"/>')
p.raw(table_front(3, 44, 92, 129, 6))
p.raw(trays_on_table(6, 24, 92, 15))
p.raw(tub(66, 98, 18, 22))
p.char("ines", "stand", "l", x=80, base=124, h=82)
p.char("pia", "think", "l", x=52, base=134, h=64)
p.raw(mug(*hands(52, 134, 64, "build"), 1.1))
p.caption("The high tray is up on a plank.", w=44)
say(p, "pia", "If only water could walk uphill!", x=40, y=40, w=34)

p = pg.panel(2).bg("street", pan=0.3, zoom=1.5).alt(
    "Teo kneels on the paving by the table, the Looker at his eye. Coil the snail climbs the side of the plank; his sun-yellow "
    "spiral shell is big in the Looker's lens. Ines stands beside the rain tub, just behind Teo.")
p.raw(tub(4, 88, 16, 22))
p.char("ines", "stand", "r", x=18, base=120, h=86)
p.raw(table_front(44, 92, 80, 132, 6))
p.raw(plank_v(52, 74, 30, 6))
p.raw(tray_v(54, 69.5, 26))
p.coil("trail", x=70, base=84, h=12, face="l")
p.char("teo", "look", "r", x=40, base=150, h=80)
p.raw(f'<circle cx="74" cy="104" r="10" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>')
p.raw(f'<g transform="translate(74,104) scale(1.6)"><circle r="4.2" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M0,0 m-0.6,0 a0.6,0.6 0 1 1 1.2,0 a1.4,1.4 0 1 1 -2.8,0 a2.2,2.2 0 1 1 4.4,0 a3,3 0 1 1 -6,0" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')
p.raw(f'<path d="M66,84 L70,95" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1 1"/>')
p.caption("Coil the snail climbs the plank.", w=44)
say(p, "teo", "Look! Coil's shell is a spiral.", x=64, y=40, w=34)

p = pg.panel(3).bg("street", pan=0.75, zoom=1.2).alt(
    "Signora Ines, still beside the rain tub, bends towards the three children, pencil through her bun. They look up at her. "
    "Coil sits on the plank with his antennae making a question mark.")
p.raw(tub(70, 96, 17, 24))
p.char("ines", "ask", "l", x=62, base=126, h=94)
p.raw(table_front(2, 24, 100, 129, 5))
p.raw(plank_v(4, 97.4, 18, 2.6))
p.coil("question", x=14, base=97, h=8)
p.char("pia", "stand", "r", x=10, base=138, h=44)
p.char("mira", "think", "r", x=30, base=134, h=54)
p.char("teo", "stand", "r", x=46, base=138, h=46)
p.caption("Signora Ines stays by the rain tub.", w=46)
say(p, "ines", "Can a spiral carry anything?", x=34, y=22, w=32)
say(p, "mira", "Up to both trays?", x=14, y=64, w=22)
pg.save(F("comic-1.svg"))
pg1 = pg

# ======================================================================= page 5: panels 5-8
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.92, zoom=1.2).alt(
    "The Hum Room. Ines stands alone at the running printer, which is printing the screw. The three children wait at the open "
    "door on the far side of the room, well away from it. Coil is on the door frame.")
p.raw(printer(46, 70, 1.1))
p.char("ines", "talk", "r", x=36, base=128, h=100)
p.raw(f'<rect x="2" y="54" width="18" height="74" fill="#efe6d4" stroke="{INK}" stroke-width="0.6"/>')
p.char("mira", "stand", "r", x=6, base=128, h=40)
p.char("pia", "stand", "r", x=12, base=129, h=36)
p.char("teo", "stand", "r", x=18, base=130, h=36)
p.coil("idle", x=11, base=58, h=6)
p.caption("Ines prints a screw, a stand, a crank and a cup.", x=24, y=3, w=62)
p.caption("The children stay away from the printer.", x=24, y=20, w=62)

TOP = 98.0
p = pg.panel(1).bg("street", pan=0.45, zoom=1.3).alt(
    "The courtyard table next to the rain tub. On the table, beside the two seed trays: a plastic washing-up bowl with water "
    "about 3 cm deep. The stand stands in it, its cup side to the front, flag H on its post, with the full measuring jug on its "
    "two long side rails. Pia, behind the table, holds the screw with its crank above the bowl in both hands, in no seat, and "
    "a dotted line runs from her finger to the window and the top seat. Ines stands at the table, within reach of the bowl. "
    "Hidden: the screw is in no seat.")
p.char("ines", "stand", "l", x=82, base=114, h=80)
f = table_scene(p, "table", 54, TOP, 70)
p.char("pia", "build", "r", x=16, base=132, h=62)
hx, hy = hands(16, 132, 62, "build")
p.img(F("cad-screw-held.svg"), hx - 8, hy - 20, w=26)
w_ = f("window")
p.raw(f'<path d="M{hx + 8:.2f},{hy - 3:.2f} L{w_[0]:.2f},{w_[1] - 1.5:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.9 0.9"/>')
say(p, "pia", "Two tilts: 25 or 45 degrees.", x=40, y=26, w=34)

p = pg.panel(2).tint("#f3efe6").alt(
    "Close-up at table height. The screw lies on the table beside the bowl, out of its seats. Mira points at the cup's rim on the "
    "stand, then at flag H. Two straight, level dotted lines run from them to the edges of the two seed trays beside the bowl on "
    "the same table: the cup's rim to the low tray's edge, the top of flag H to the high tray's edge. Ines stands beside the bowl.")
P7 = PTS["level-table"]
k7 = 89.0 / P7["w"]
y7 = 112.0 - k7 * P7["table_l"][1]
p.char("ines", "stand", "l", x=78, base=96, h=64)
p.char("mira", "point", "r", x=22, base=96, h=58)
p.raw(f'<rect x="0" y="112" width="89" height="17" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
f7, _ = cad(p, "level-table", 0, y7, 89.0)
p.raw(level_line(f7("cup_rim_mid"), f7("low_edge_l")))
p.raw(level_line(f7("flag_top"), f7("high_edge_r")))
say(p, "mira", "Low tray: as high as the cup's rim.", x=48, y=14, w=40)
say(p, "mira", "High tray: as high as flag H.", x=50, y=36, w=34)

p = pg.panel(3).bg("street", pan=0.8, zoom=1.3).alt(
    "Same table. Teo reaches for the crank of the screw lying on the table and stops, his hand in the air. Mira holds up one "
    "finger, her Logbook under her arm. Ines stands beside the bowl. The screw stays out of its seats; nothing turns.")
p.char("ines", "stand", "l", x=84, base=112, h=76)
f = table_scene(p, "table-lying", 56, TOP, 66)
p.char("mira", "talk", "r", x=9, base=134, h=56)
p.char("teo", "point", "r", x=30, base=136, h=54)
say(p, "teo", "Can I turn it now?", x=52, y=14, w=24)
say(p, "mira", "Fair test: change one thing each time.", x=18, y=40, w=32)   # below Teo's question: read second
say(p, "teo", "Only the tilt. Guess-then-Go first!", x=58, y=48, w=30)
pg.save(F("comic-2.svg"))
pg2 = pg

# ======================================================================= page 6: panels 9-12 (short panels; Guess first! box below)
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9)
p = pg.panel(0).bg("street", pan=0.2, zoom=1.9).alt(
    "The courtyard table. The screw lies beside the bowl, out of its seats. Ines stands at the table with her hands behind her "
    "back; the children face her. Beside the bowl, the two seed trays.")
p.char("mira", "stand", "l", x=58, base=56, h=26)
p.char("pia", "stand", "l", x=68, base=57, h=24)
p.char("teo", "stand", "l", x=78, base=58, h=24)
f = table_scene(p, "table-lying", 62, 56, 52, floor=72)
p.char("ines", "stand", "r", x=16, base=74, h=66)
say(p, "ines", "Low tray, high tray: which tilt?", x=50, y=12, w=36)

for i, (who, letter, l1, l2) in enumerate((("mira", "a", "My guess: 25 for both trays.", "It is the smaller number."),
                                            ("pia", "b", "My guess: 45 for both trays.", "It points higher up."),
                                            ("teo", "c", "My guess: one tilt for each tray.", "Two trays, two tilts. Go!"))):
    alts = ["Mira holds up card A in both hands: the two trays, each with a small gentle screw marked 25 beside it, not touching it, "
            "no water drawn. Ines stands at the table. Hidden: any water, any spout beside an edge.",
            "Pia holds up card B in both hands: the two trays, each with a small steep screw marked 45 beside it, not touching it, "
            "no water drawn. Ines stands at the table.",
            "Teo holds up his own drawing, card C, in both hands: a gentle screw marked 25 by the low tray and a steep screw marked "
            "45 by the high tray, not touching them, no water drawn. Mira and Pia raise their fists towards his. Ines stands at the table."]
    p = pg.panel(i + 1).bg("street", pan=(0.6, 0.35, 0.85)[i], zoom=1.9).alt(alts[i])
    p.char("ines", "stand", "l", x=84, base=72, h=40)
    p.raw(table_front(72, 89, 62, 72, 3))
    if who == "teo":
        p.char("mira", "cheer", "l", x=63, base=74, h=20)
        p.char("pia", "cheer", "l", x=72, base=75, h=19)
    p.char(who, "build", "r", x=20, base=70, h=50)
    hx, hy = hands(20, 70, 50, "build")
    m, box = card_held(hx, hy + 1.5 + 24 * 22 / 50, letter, w=24)    # fx-r5-FL-5-1 (judge D): held at its top edge
    p.raw(m)
    say(p, who, l1, x=46, y=22, w=30, avoid=[box])
    say(p, who, l2, x=48, y=56, w=26, avoid=[box])
pg.save(F("comic-3.svg"))
pg3 = pg

# ======================================================================= page 13: panels 13-16 (the answer is shown from here)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("street", pan=0.5, zoom=1.3).alt(
    "The courtyard table beside the rain tub. In the plastic washing-up bowl, the stand holds the screw at 25 through the window; "
    "the full jug is on the rails; the cup is slid in. Teo, behind the table, turns the crank straight away the way arrow 1 "
    "points, his hands at the crank and the bowl's rim. The cup is dry. Ines stands at the table, within reach of the bowl. "
    "Coil on the table edge, antennae a question mark.")
p.char("teo", "build", "l", x=74, base=112, h=56)
f = table_scene(p, "dev25", 50, TOP, 64)
p.char("ines", "stand", "r", x=10, base=126, h=84)
c = f("crank_c")
p.raw(turn_arc(c[0], c[1], 6.5, 1, CORAL))
p.raw(num_badge(c[0] + 9, c[1] - 6, 1, CORAL))
p.coil("question", x=28, base=TOP - 1.0, h=7)
p.fx("Creak, creak.", 30, 20, size=6)
say(p, "teo", "Ten turns. No water!", x=50, y=40, w=28)

p = pg.panel(1).bg("street", pan=0.2, zoom=1.3).alt(
    "Same table. Teo has let go of the crank. Ines, beside the bowl, looks at the children. Pia points at arrow 2 on the crank; nothing turns.")
p.char("ines", "ask", "l", x=84, base=112, h=78)
f = table_scene(p, "dev25", 52, TOP, 64)
c = f("crank_c")
p.raw(num_badge(c[0] + 7, c[1] - 7, 2, LEAF))
p.char("teo", "stand", "r", x=8, base=136, h=50)
p.char("pia", "point", "r", x=24, base=138, h=56)
p.raw(f'<path d="M{24 + 0.42 * 56:.2f},{138 - 0.37 * 56:.2f} L{c[0] + 3:.2f},{c[1] - 5:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.9 0.9"/>')
say(p, "ines", "What could we change?", x=50, y=14, w=30)
say(p, "pia", "What if we turn the other way?", x=22, y=56, w=32)

p = pg.panel(2).bg("street", pan=0.7, zoom=1.3).alt(
    "Pia has turned the way arrow 2 points and has let go; the screw has stopped and the last drops fall into the cup. Teo, "
    "hands behind his back and his head a hand's length away, looks through the Looker at the still screw; "
    "the round close-up is a side cut-away of the tilted screw: water sits in pockets between the turns of the spiral. Ines stands beside the bowl.")
p.char("teo", "look", "l", x=76, base=110, h=54)
f = table_scene(p, "dev25", 50, TOP, 64)
p.char("pia", "stand", "r", x=8, base=136, h=50)
p.char("ines", "stand", "r", x=26, base=134, h=74)
zx, zy, zr = 22.0, 30.0, 14.0
cid = "lk15"
p.raw(f'<clipPath id="{cid}"><circle cx="{zx}" cy="{zy}" r="{zr}"/></clipPath><circle cx="{zx}" cy="{zy}" r="{zr}" fill="#ffffff"/>')
p.raw(f'<g clip-path="url(#{cid})">')
p.img(F("cad-pockets25.svg"), zx - 24.0, zy - 10.0, w=50.0)    # the screw cut open at 25: water in its pockets
p.raw("</g>")
p.raw(f'<circle cx="{zx}" cy="{zy}" r="{zr}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
st = f("screw_top")
p.raw(f'<path d="M{zx + zr * 0.75:.2f},{zy + zr * 0.7:.2f} L{st[0] - 1:.2f},{st[1] - 1:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.9 0.9"/>')
sp = f("spout")
for i in range(2):
    p.raw(drop(sp[0], sp[1] + 2.0 + 1.8 * i, 0.45))
p.fx("Plip! Plip!", 44, 8, size=6)
say(p, "teo", "Water sits in little pockets!", x=58, y=28, w=30)

p = pg.panel(3).tint("#f3efe6").alt(
    "Later, same table: the screw now sits at 45 in the top seat, its spout above flag H. Mira's Logbook lies open at the filled "
    "results card: small numbers in the 25 row, bigger numbers in the 45 row; in the spout column a down sign at 25 and an up sign "
    "at 45 beside a small flag. Above the card, Mira's old guess, card A. Mira holds her rubber over it. Ines stands beside her.")
p.char("ines", "stand", "l", x=82, base=84, h=62)
p.char("mira", "worry", "r", x=16, base=132, h=60)
bx, by = 38.0, 80.0
p.raw(f'<rect x="{bx}" y="{by}" width="48" height="46" rx="1.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
m, box = card_held(bx + 24, by + 14, "a", w=26)
p.raw(m)
p.raw(f'<rect x="{bx + 2}" y="{by + 16}" width="44" height="28" fill="#fffaf0" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M{bx + 2},{by + 30} h44" stroke="{MIST}" stroke-width="0.3"/>')
for j, (t, a1, b1, d) in enumerate(((25, "9", "10", "down"), (45, "26", "29", "up"))):
    yy = by + 26 + j * 13
    p.raw(f'<text x="{bx + 4}" y="{yy}" font-family="{FONT}" font-size="4.8" font-weight="800" fill="{INK}">{t}</text>'
          f'<text x="{bx + 17}" y="{yy}" font-family="{FONT}" font-size="4.8" fill="{SKY}">{a1}</text>'
          f'<text x="{bx + 26}" y="{yy}" font-family="{FONT}" font-size="4.8" fill="{SKY}">{b1}</text>')
    ax = bx + 38
    p.raw(f'<path d="M{ax},{yy - 4} v6 M{ax},{yy - 4} h3.2 v2.2 h-3.2" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/>')
    if d == "down":
        p.raw(f'<path d="M{ax + 5},{yy - 5} v4.6 l-1.3,-1.3 M{ax + 5},{yy - 0.4} l1.3,-1.3" fill="none" stroke="{CORAL}" stroke-width="0.7"/>')
    else:
        p.raw(f'<path d="M{ax + 5},{yy + 0.4} v-4.8 l-1.3,1.3 M{ax + 5},{yy - 4.4} l1.3,1.3" fill="none" stroke="{LEAF}" stroke-width="0.7"/>')
p.raw(f'<rect x="{bx + 30}" y="{by + 2}" width="7" height="3.4" rx="0.8" fill="#f6c9d0" stroke="{INK}" stroke-width="0.35"/>')
p.caption("They count at 25 and at 45, and look at flag H.", w=60)
say(p, "mira", "My guess was wrong. Erase it?", x=36, y=66, w=30, avoid=[(bx, by, bx + 48, by + 46)])
say(p, "ines", "What did it teach you?", x=60, y=36, w=22, avoid=[(bx, by, bx + 48, by + 46)])
pg.save(F("comic-4.svg"))
pg4 = pg

# ======================================================================= page 14: panels 17-20
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).tint("#f3efe6").alt(
    "Mira keeps her guess and writes under it in the Logbook: next to card A she draws a tick beside a small low tray. Teo and "
    "Pia look over her shoulder. Ines stands beside the bowl.")
p.char("ines", "stand", "r", x=10, base=128, h=100)
p.char("pia", "stand", "r", x=21, base=116, h=56)
p.char("teo", "stand", "r", x=32, base=116, h=58)   # fx-r6-FL-5-3 D r2 #5: out from behind Mira
p.char("mira", "write", "r", x=46, base=140, h=74)
bx, by = 6.0, 98.0
p.raw(f'<rect x="{bx}" y="{by}" width="34" height="28" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
m, box = card_held(bx + 17, by + 13, "a", w=28)
p.raw(m)
p.raw(tray_v(bx + 6, by + 18, 10, 3.5) + f'<path d="M{bx + 20},{by + 20} l2,2.4 l4,-5" fill="none" stroke="{LEAF}" stroke-width="1"/>')
say(p, "mira", "25 fills the cup in fewer turns.", x=74, y=72, w=28, avoid=[(bx, by, bx + 34, by + 28)])
say(p, "mira", "I keep my guess for the low tray.", x=74, y=106, w=28, avoid=[(bx, by, bx + 34, by + 28)])

p = pg.panel(1).bg("street", pan=0.4, zoom=1.3).alt(
    "At the stand: the screw at 45 in the top seat; nothing turns and nobody's hand is on the crank. Pia points at the spout, "
    "which is above flag H. Teo holds up his card C. Ines stands beside the bowl.")
p.char("ines", "stand", "l", x=84, base=112, h=78)
f = table_scene(p, "dev45", 52, TOP, 64)
sp = f("spout")
p.char("pia", "point", "r", x=24, base=136, h=56)
p.raw(f'<path d="M{24 + 0.42 * 56:.2f},{136 - 0.37 * 56:.2f} L{sp[0] - 1:.2f},{sp[1]:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.9 0.9"/>')
p.char("teo", "build", "r", x=44, base=132, h=46)   # fx-r6-FL-5-3 D r2 #6: in front, face visible
hx, hy = hands(44, 132, 46, "build")
m, box = card_held(hx, 132 - 0.16 * 46, "c", w=24)   # below his face (D r2 #6)
p.raw(m)
say(p, "pia", "The spout is above flag H!", x=22, y=40, w=30)
say(p, "teo", "It depends on how high the water goes.", x=72, y=114, w=30)

p = pg.panel(2).tint("#f3efe6").alt(
    "The courtyard table at table height: the bowl and the stand right beside the two seed trays; Ines stands beside the bowl, "
    "within reach. The full jug stands on the stand's rails. The screw is at 45 in the top seat; Pia, behind the table, has turned "
    "the crank; drops fall from the spout into the cup. A straight, level dotted line runs from the spout across to the high tray's "
    "edge: the spout is above it. Small inset, Mira's Logbook sketch: the stand at 25, a level dotted line from its spout to the "
    "low tray's edge (the spout is above it) and on to the high tray's edge (the spout is below it). Mira and Teo watch, hands "
    "away from the screw. No water falls on the trays.")
P19 = PTS["level45"]
k19 = 89.0 / P19["w"]
y19 = 112.0 - k19 * P19["table_l"][1]
p.char("ines", "stand", "l", x=80, base=96, h=62)
p.char("pia", "build", "r", x=46, base=96, h=48)
p.char("mira", "stand", "r", x=14, base=96, h=46)
p.char("teo", "stand", "l", x=64, base=98, h=42)
p.raw(f'<rect x="0" y="112" width="89" height="17" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
f19, _ = cad(p, "level45", 0, y19, 89.0)
sp = f19("spout")
p.raw(level_line((sp[0] + 1, sp[1]), f19("high_edge_r")))
p.raw(drop(sp[0], sp[1] + 2.0, 0.45))
ix, iy, iw = 2.0, 26.0, 50.0
P25 = PTS["level25"]
k25 = iw / P25["w"]
p.raw(f'<rect x="{ix - 1}" y="{iy - 1.5}" width="{iw + 2}" height="{P25["h"] * k25 + 3:.2f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
g25, _ = cad(p, "level25", ix, iy, iw)
s25 = g25("spout")
p.raw(level_line((g25("low_edge_l")[0], s25[1]), g25("high_edge_r")))
p.caption("High tray: 45. Low tray: 25.", w=60)
# fx-r6-FL-5-3 (D r2 #7, E r2 #15-16): the payoff of p4 "Mug after mug. So slow!", clear of the inset; Coil reaches the high tray
he = f19("high_edge_r")
p.coil("surprised", x=he[0] - 3, base=he[1] - 0.5, h=7)
INSET = [(ix - 1, iy - 1.5, ix + iw + 1, iy + P25["h"] * k25 + 1.5)]
say(p, "mira", "Arrow 2 points the way that lifts pockets.", x=66, y=30, w=30, avoid=INSET)   # kept (E r1 #16 ledger), off the inset
say(p, "pia", "No more mugs!", x=28, y=66, w=22, avoid=INSET)

p = pg.panel(3).bg("humroom", pan=0.3, zoom=1.25).alt(
    "The Hum Room, later. The old wall clock has stopped; its hands do not move. Ines stands at the sink; under the tap, a slow "
    "drip falls into a plastic yoghurt pot. Coil sits on the sink's edge and watches the drops, antennae making three dots. Teo points at the clock. Caption: in the Hum Room.")
p.raw(f'<circle cx="22" cy="34" r="11" fill="#ffffff" stroke="{INK}" stroke-width="0.9"/>'
      f'<path d="M22,34 v-7 M22,34 h5" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>'
      + "".join(f'<path d="M{22 + 9 * math.cos(math.radians(a)):.2f},{34 + 9 * math.sin(math.radians(a)):.2f} l{1.4 * math.cos(math.radians(a)):.2f},{1.4 * math.sin(math.radians(a)):.2f}" stroke="{INK}" stroke-width="0.6"/>' for a in range(0, 360, 30)))
p.raw(f'<rect x="40" y="92" width="34" height="38" fill="#dfe3e8" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="43" y="92" width="28" height="7" rx="1" fill="#cfd6dd" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M70,92 v-14 h-8 v3" fill="none" stroke="{MIST}" stroke-width="2.2"/>'
      f'<path d="M57.4,84 h8.2 l-0.9,8 h-6.4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
      f'<path d="M58.0,88 h7.0 l-0.45,3.6 h-6.1 Z" fill="{WATER}"/><path d="M57.6,85.6 h7.8" stroke="{CORAL}" stroke-width="0.8"/>')
p.raw(drop(62, 84.5, 0.6))
p.char("ines", "stand", "l", x=84, base=128, h=80)
p.coil("wait", x=52, base=92, h=7)
p.char("teo", "point", "l", x=40, base=140, h=60)
p.raw(f'<path d="M{40 - 0.42 * 60 + 1:.2f},{140 - 0.37 * 60:.2f} L22,46" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.9 0.9"/>')
p.caption("In the Hum Room.", x=2, y=3, w=34)
say(p, "teo", "The clock stopped!", x=48, y=56, w=24)
say(p, "ines", "Can drips tell the time?", x=56, y=20, w=26)
p.fx("Drip… drip.", 34, 66, size=5.2)
pg.save(F("comic-5.svg"))
pg5 = pg


# ======================================================================= cover, facts, kit, map, tiles, activity
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("street", pan=0.5, zoom=1.0).alt(
        "The courtyard table on Spindle Street. A plastic washing-up bowl with water; in it the stand, with the full measuring jug "
        "on its rails. Pia, in front of the table, holds the printed screw, crank on, in both hands, in no seat. Teo looks at the crank's "
        "arrows through the Looker. Mira holds her yellow Logbook, closed. Beside the bowl, the low seed tray on the table and the "
        "high tray on its plank. Ines stands beside the bowl. Coil sits on the table edge with a question mark. Hidden: the screw "
        "in a seat, the spout beside flag H, any water in the cup.")
    top = 112.0
    # device at the comic panels' scale (render width about 1.13 x a child's height, as on page 5), not twice it;
    # Pia stands in front of the table, left of the bowl, so the held screw is far from flag H and nobody is behind the jug
    p.char("ines", "stand", "l", x=170, base=132, h=110)
    p.char("mira", "build", "r", x=16, base=134, h=74)
    p.char("teo", "look", "l", x=84, base=124, h=72)
    f = table_scene(p, "table", 124, top, 84, floor=150, x0=4, x1=178)
    p.char("pia", "build", "r", x=46, base=150, h=74)
    hx, hy = hands(46, 150, 74, "build")
    p.img(F("cad-screw-held.svg"), hx - 8, hy - 15, w=31)
    mx, my = hands(16, 134, 74, "build")
    p.raw(logbook_closed(mx, my, 8, 10))
    p.coil("question", x=172, base=top - 1.0, h=9)
    pg.save(F("cover.svg"))


def facts():
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "45 min (6–8) · 60 min (9–12)"),
            (["icon-difficulty-2"], "difficulty 2")]
    right = [(["icon-print-hours"], f"print about {ORC['printed_h_estimate']:.1f} h, {ORC['printed_g_estimate']:.0f} g (model estimate)"),
             (["arc-2"], "builds on: a fair test with repeated tries;"), ([], "following a shape as it turns"),
             (["icon-warning"], "Grown-up: page 2 first")]
    pg = ComicPage("Facts", h=44, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells, dy in ((3, left, 11.0), (66, right, 8.6)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 1.5 + r * dy
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 8.5, y, 8)
            p.raw(f'<text x="{x + 9.5 + 8.5 * max(0, len(icons) - 1):.1f}" y="{y + 5.6:.1f}" font-family="{FONT}" font-size="4.0" '
                  f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="35" y="41.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def kit():
    """page 2 home kit (contract.home): pictures of the Needed items and the Nice-to-have items (labels 4.0 mm)"""
    pg = ComicPage("From home", h=20, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    p.raw(f'<rect x="0" y="0.5" width="104" height="19" rx="2" fill="#fff8e6" stroke="{INK}" stroke-width="0.4"/>'
          f'<rect x="106" y="0.5" width="76" height="19" rx="2" fill="#eef7f1" stroke="{INK}" stroke-width="0.4"/>'
          f'<text x="3" y="6" font-family="{FONT}" font-size="4.0" font-weight="800" fill="{INK}">Needed</text>'
          f'<text x="109" y="6" font-family="{FONT}" font-size="4.0" font-weight="800" fill="{INK}">Nice to have</text>')

    def item(x, draw, lab):
        p.raw(f'<g transform="translate({x:.2f},7)">{draw}</g>')
        p.raw(f'<text x="{x + 5:.2f}" y="18" text-anchor="middle" font-family="{FONT}" font-size="4.0" font-weight="600" fill="{INK}">{lab}</text>')
    sink = (f'<path d="M0,2 h12 l-1.4,5.6 h-9.2 Z" fill="#dfe8ef" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M0.7,4.6 h10.6 l-0.8,3 h-9 Z" fill="{WATER}"/>')
    jug = (f'<path d="M2,0 h7 v8 h-7 Z" fill="#eef3f7" stroke="{INK}" stroke-width="0.4"/><path d="M2.2,2 h6.6 v5.8 h-6.6 Z" fill="#9cc8ec"/>'
           f'<path d="M9,1.4 q2.6,0 2.6,2.3 q0,2.3 -2.6,2.3" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    pot = f'<path d="M2.4,0.6 h6.6 l-0.9,7.4 h-4.8 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="0.4"/>'
    paper = f'<path d="M1.2,0.8 h8.6 v7 h-8.6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4" transform="rotate(-5 5 4)"/>'
    pencil = (f'<g transform="translate(0,5) rotate(-30)"><rect x="0" y="-0.9" width="10" height="1.8" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
              f'<path d="M0,-0.9 L-2,0 L0,0.9 Z" fill="#f2d7b0" stroke="{INK}" stroke-width="0.25"/></g>')
    clock = (f'<circle cx="5" cy="4" r="3.8" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
             f'<path d="M5,4 v-2.6 M5,4 h2" stroke="{INK}" stroke-width="0.45"/>')
    mapi = f'<rect x="0.5" y="0.6" width="10" height="7.4" fill="#fffaf0" stroke="{INK}" stroke-width="0.4"/><path d="M2,6 q3,-4 7,-3" fill="none" stroke="{SKY}" stroke-width="0.6"/>'
    cols = "".join(f'<path d="M{3 + 2.4 * i},8 v-7" stroke="{c}" stroke-width="1.6" stroke-linecap="round"/>' for i, c in enumerate((CORAL, SKY, LEAF)))
    x = 22.0
    for d, lab in ((sink, "water"), (jug, "jug"), (pot, "pot"), (paper, "paper")):
        item(x, d, lab)
        x += 20.0
    CLOCK_LABEL = "clock&#8288;"   # trailing WORD JOINER: l10n.py skips a label equal to a comic line ("clock" wraps alone in comic-5); fx-r6-FL-5-clock
    x = 112.0
    for d, lab in ((pencil, "pencil"), (clock, CLOCK_LABEL), (mapi, "map"), (cols, "colours")):
        item(x, d, lab)
        x += 17.5
    pg.save(F("kit.svg"))


def mapmark():
    pg = ComicPage("Mark the map", h=42, w=96, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.0).alt(
        "The journey map on the wall: circle 10, circle 11 and circle 12 on a dotted trail. Coil, arriving last along the trail, "
        "faces circle 11. In circle 11 the worked example: a tilted spiral with drops at its top. The trail from circle 11 to "
        "circle 12 is coloured in.")
    C = {10: (14, 26), 11: (46, 20), 12: (80, 24)}
    p.raw(f'<path d="M14,26 Q30,12 46,18" fill="none" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.6 1.2"/>'
          f'<path d="M46,18 Q64,28 80,24" fill="none" stroke="{SUN}" stroke-width="2.4" stroke-linecap="round"/>')
    for n, (x, y) in C.items():
        p.raw(f'<circle cx="{x}" cy="{y}" r="{9 if n == 11 else 6}" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{"" if n == 11 else "1.4 1"}"/>')
    p.raw(f'<text x="14" y="27.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{MIST}">10</text>'
          f'<text x="80" y="25.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{MIST}">12</text>'
          f'<text x="46" y="7.2" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">11</text>')
    # the worked example in circle 11: a tilted spiral, drops at its top
    p.raw(f'<g transform="translate(46,18) rotate(-35)"><rect x="-6.5" y="-2.4" width="13" height="4.8" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
          + "".join(f'<path d="M{-4 + 2.6 * i},-2.4 l1.6,4.8" stroke="{INK}" stroke-width="0.35"/>' for i in range(4)) + "</g>")
    p.raw(drop(52.4, 12.4, 0.6) + drop(54.0, 15.4, 0.5))
    p.coil("trail", x=24, base=40, h=8)
    pg.save(F("mapmark.svg"))


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 30" width="80mm" height="30mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def big_screw(x0, y0, x1, y1, r, turns, col=SUN):
    a = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    o = f'<g transform="translate({x0:.2f},{y0:.2f}) rotate({math.degrees(a):.2f})"><rect x="0" y="{-r}" width="{L:.2f}" height="{2 * r}" rx="{r * 0.3:.2f}" fill="{col}"/>'
    for i in range(turns):
        xx = L * (i + 0.5) / turns
        o += f'<path d="M{xx - r * 0.5:.2f},{-r} L{xx + r * 0.5:.2f},{r}" stroke-width="0.6"/>'
    return o + "</g>"


def silhouette(x, base, h, reach=0, col="#5d6d7e"):
    """a neutral filled figure (head, coat, legs), feet at (x, base), height h; reach -1 / +1 = one arm out to that side"""
    k = h / 15.0
    hd = f'<circle cx="{x:.2f}" cy="{base - 13.4 * k:.2f}" r="{1.6 * k:.2f}" fill="{col}" stroke="none"/>'
    body = (f'<path d="M{x - 2.2 * k:.2f},{base - 6.0 * k:.2f} L{x - 1.8 * k:.2f},{base - 11.2 * k:.2f} Q{x:.2f},{base - 12.2 * k:.2f} '
            f'{x + 1.8 * k:.2f},{base - 11.2 * k:.2f} L{x + 2.2 * k:.2f},{base - 6.0 * k:.2f} Z" fill="{col}" stroke="none"/>'
            f'<path d="M{x - 1.0 * k:.2f},{base - 6.2 * k:.2f} V{base:.2f} M{x + 1.0 * k:.2f},{base - 6.2 * k:.2f} V{base:.2f}" '
            f'stroke="{col}" stroke-width="{1.3 * k:.2f}" stroke-linecap="round"/>')
    arm = ""
    if reach:
        arm = (f'<path d="M{x + reach * 1.4 * k:.2f},{base - 10.4 * k:.2f} L{x + reach * 5.6 * k:.2f},{base - 9.6 * k:.2f}" '
               f'stroke="{col}" stroke-width="{1.1 * k:.2f}" stroke-linecap="round"/>')
    return hd + body + arm


def tiles():
    sky = f'<rect x="0" y="0" width="80" height="30" fill="#e9f3fb" stroke="none"/>'
    body = (sky + f'<path d="M0,22 h30 v8 h-30 Z" fill="{WATER}" stroke="none"/><path d="M30,22 L52,10 H80 V30 H30 Z" fill="#8fbf6a"/>'
            + big_screw(16, 26, 50, 9, 3.2, 5, WOOD) + f'<path d="M49,9 q2,-1 4,1" fill="none" stroke="{WATER_EDGE}" stroke-width="0.8"/>'
            + silhouette(60, 22.0, 15.0, reach=-1))    # fx-r5-FL-5-1 (judge D): a filled neutral figure, no stick figure
    tile("life-farm.svg", body, "Long ago: a big wooden screw at a riverbank, turned by a farmer who stands on the dry bank; water goes up to a field.")
    body = (f'<rect x="0" y="0" width="80" height="30" fill="#eef0f2" stroke="none"/><path d="M4,28 L60,6 h16 v22 Z" fill="#c9ced4"/>'
            + big_screw(10, 25, 62, 6, 3.4, 7) + big_screw(18, 27, 70, 9, 3.4, 7)
            + f'<rect x="64" y="2" width="12" height="8" fill="{MIST}"/><path d="M2,28 h12" stroke="{WATER_EDGE}" stroke-width="1.2"/>')
    tile("life-works.svg", body, "Two giant screws lie side by side in a long concrete channel at a water works; a motor house stands at the top.")
    body = (f'<rect x="0" y="0" width="80" height="30" fill="#f7f1e3" stroke="none"/><rect x="56" y="4" width="16" height="24" rx="2" fill="#c9ced4"/>'
            f'<path d="M56,4 q8,-4 16,0" fill="#aeb6bf"/>' + big_screw(12, 27, 58, 6, 2.8, 0, "#9aa4ae")
            + f'<path d="M8,27 l6,-3 l3,3 Z" fill="{SUN}"/>' + "".join(f'<circle cx="{14 + i * 1.6}" cy="{25.6 - i * 0.6}" r="0.6" fill="{SUN}"/>' for i in range(4)))
    tile("life-grain.svg", body, "On a farm: a long closed tube with a screw inside lifts grain from a heap up into a tall bin; nobody is near the machine.")
    # tile 4 (fx-r5-FL-5-1, judge D: the row is filled): a chocolate fountain; its centre tube cut open on one side shows
    # the screw inside that lifts the chocolate; the chocolate runs down over the tiers. No people, no water.
    CH, CH_D = "#7a4a2a", "#5a3420"
    body = (f'<rect x="0" y="0" width="80" height="30" fill="#f7efe6" stroke="none"/><path d="M14,27 h52 v3 h-52 Z" fill="#d9c3a5"/>'
            f'<path d="M28,27 h24 l-3,-4 h-18 Z" fill="#c9ced4"/>'
            f'<ellipse cx="40" cy="19.5" rx="12" ry="1.8" fill="{CH}"/><ellipse cx="40" cy="12" rx="7.5" ry="1.4" fill="{CH}"/>'
            f'<ellipse cx="40" cy="5.6" rx="3.6" ry="1.0" fill="{CH}"/>'
            f'<rect x="38.2" y="4.6" width="3.6" height="18.6" fill="#e6e9ed"/>'
            + "".join(f'<path d="M38.2,{6.2 + 2.6 * i:.1f} L41.8,{7.8 + 2.6 * i:.1f}" stroke="{CH_D}" stroke-width="0.55"/>' for i in range(6))
            + f'<path d="M36.4,5.8 q-1.6,3 -3.8,5.8 M43.6,5.8 q1.6,3 3.8,5.8 M32.6,12.4 q-2.6,3.4 -5.6,6.6 M47.4,12.4 q2.6,3.4 5.6,6.6" '
            f'fill="none" stroke="{CH}" stroke-width="0.9"/>'
            f'<path d="M40,4.2 l-1.2,-1.6 M40,4.2 l1.2,-1.6" stroke="{CH}" stroke-width="0.6"/>')
    tile("life-choc.svg", body, "A chocolate fountain on a table: its centre tube is drawn cut open, with a screw inside that lifts the chocolate to the top; the chocolate runs down over three tiers. No people.")


def activity():
    """page 16, activity F (design/PAGE12_ROTATION.md week 11): finish the screw. Line art: the courtyard, a garden water butt
    with its lid on, Ines beside it; below its tap a plastic washing-up bowl; a big screw at a tilt from the bowl up to a raised
    garden bed. The tube is drawn, with only the bottom two turns of the spiral; the rest is a dashed guide up the tube."""
    pg = ColourPage("Finish the screw", w=182.0, h=80.0)
    p = pg.panel(0).bg("street", pan=0.6, zoom=0.9).alt(
        "Finish the screw: the courtyard with a garden water butt, lid on, and Signora Ines beside it. Below its tap, a plastic "
        "washing-up bowl with water. A big screw stands at a tilt from the bowl up to a raised garden bed: its tube is drawn with "
        "only the bottom two turns of the spiral; the rest is a dashed guide up the tube. Teo holds a pencil; Coil sits on the "
        "water butt's lid.")
    p.raw(f'<rect x="28" y="30" width="22" height="40" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<rect x="26" y="27" width="26" height="4" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<path d="M50,58 h4 v3" fill="none" stroke="{INK}" stroke-width="0.8"/>')
    p.raw(f'<path d="M52,66 h32 l-2,8 h-28 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/><path d="M54,69 h28" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(f'<rect x="114" y="36" width="42" height="38" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          + "".join(f'<path d="M{118 + 8 * i},36 q3,-6 6,0" fill="none" stroke="{INK}" stroke-width="0.5"/>' for i in range(5))
          + f'<path d="M114,42 h42" stroke="{INK}" stroke-width="0.5"/>'
          + "".join(f'<path d="M{117 + 4.4 * i:.1f},{74 - 2 * (i % 2)} v-4 M{117 + 4.4 * i:.1f},{71 - 2 * (i % 2)} l-1.4,-1.4 M{117 + 4.4 * i:.1f},{71 - 2 * (i % 2)} l1.4,-1.4" stroke="{INK}" stroke-width="0.4" fill="none"/>' for i in range(9)))   # the raised bed: soil line and seedlings
    # the big screw: tube from the bowl up to the bed; the first two turns drawn, the rest a dashed guide
    x0, y0, x1, y1, r = 66.0, 70.0, 118.0, 34.0, 6.0
    a = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    o = f'<g transform="translate({x0},{y0}) rotate({math.degrees(a):.2f})"><rect x="0" y="{-r}" width="{L:.2f}" height="{2 * r}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
    for i in range(6):
        xx = 6 + 11 * i
        if i < 2:
            o += f'<path d="M{xx - 3},{-r} L{xx + 3},{r}" stroke="{INK}" stroke-width="0.8"/>'
        else:
            o += f'<path d="M{xx - 3},{-r} L{xx + 3},{r}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.2 1.4"/>'
    p.raw(o + "</g>")
    p.char("ines", "stand", "r", x=14, base=80, h=62)   # beside the water butt, not over it, fully in the frame
    p.coil("idle", x=39, base=27, h=6)
    p.char("teo", "write", "l", x=164, base=82, h=48)
    pg.save(F("activity.svg"))


def whos_who():
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(4, pg1), (5, pg2), (6, pg3), (13, pg4), (14, pg5)], item="FL-5")
    whoswho(cast, F("whoswho.svg"))


if __name__ == "__main__":
    cover()
    facts()
    kit()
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
