#!/usr/bin/env python3
"""FL-4 comic script (14-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/FL-4/script.md (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover picture,
the map panel, the facts and home-kit strips, the everyday-life tiles and the page-14 activity (maze, theme pipes).
The water lift in the story is the CAD render of figlib.py / cadview.py (the same stand, box and syringes as the steps).

Story rules (script, held on every panel): a grown-up (Signora Ines) is within reach wherever water, a syringe or the
tube is in the picture; children never stand on the stairs while the box is carried; the printer runs with the children
away from it; no tube or syringe near a face. Answer discipline (pages 1-10): the lift's seal is on line 0 and the box
is down in every picture; the guess cards show arrows of different lengths, never a numbered line.

Run: .venv/bin/python content/FL-4/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402
import figlib as L  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WATER, WATER_EDGE = L.WATER, L.WATER_EDGE
CARD = "#c79a62"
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


# ---------------------------------------------------------------- bubbles: tails that end at the mouth (MC-3 helper)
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
            print(f"NO PLACE panel {p.page.first + p.i}: {text!r} faces={[(round(a),round(b),round(r)) for a,b,r in c['faces']]} mouth={tuple(round(v) for v in c['mouth'])} bw={bw:.0f} bh={bh:.0f}")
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

def table(x, y, w, paper=True):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="3" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
         f'<path d="M{x + 4},{y + 3} v22 M{x + w - 4},{y + 3} v22" stroke="{WOOD_D}" stroke-width="1.6"/>')
    if paper:
        o += f'<path d="M{x + 6},{y + 0.2} l{w - 12},0 l-2,-1.2 l{-(w - 16)},0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    return o




# ---------------------------------------------------------------- props (panel mm)
def device(cx, floor, s, ml=0.0, tube_to=None, tube_water=True, over="", hand_syr=None, bubble=False):
    """the club's water lift (CAD render), front view, its base on `floor` (panel y), centre of the base at cx.
    hand_syr = (kind, tip_x, tip_y, ml, ang): a hand syringe joined to the tube's free end"""
    V = L.View(s, cx, floor)
    o = L.rig(V, ml=ml, tube_to=tube_to, tube_water=tube_water, over=over)
    if bubble:   # air under the lift's seal (after the reveal only): an outlined white circle
        bx, by = L.lift_line_xy(V, ml - 0.9)
        o += f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="{2.6 * s / 0.3:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    if hand_syr:
        k, tx, ty, hm, ang = hand_syr
        o += L.syringe(k, tx, ty, s, ml=hm, ang=ang, water=tube_water)
    return o, V


def free_end(V, dx=-60.0):
    """the tube's free end lying dry on the paper in front of the stand"""
    cx, cy = L.clip_xy(V)
    return [(cx - 4 * V.s, cy + 0.5), (cx + dx * V.s, cy + 0.6)]


def cbox(x, y, w=22, h=15):
    """Rosa's heavy cardboard box (x, y = top-left)"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w}" height="{h}" rx="0.8" fill="{CARD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x:.2f},{y + 3:.2f} h{w}" stroke="#a87c48" stroke-width="0.6"/><rect x="{x + w / 2 - 2:.2f}" y="{y:.2f}" width="4" '
            f'height="{h}" fill="#e6d4a8" stroke="{INK}" stroke-width="0.3"/>')


def sketch(x, y, w=24, h=17, rot=-4):
    """Pia's pencil sketch: a box on a syringe that stands up, a tube to a second syringe (lines only, no numbers)"""
    o = (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
         f'<g fill="none" stroke="{MIST}" stroke-width="0.5"><rect x="{x + 15}" y="{y + 2.5}" width="6" height="3"/>'
         f'<rect x="{x + 16.5}" y="{y + 6}" width="3" height="7"/><path d="M{x + 18},{y + 13} v1.6 H{x + 6} v-2"/>'
         f'<rect x="{x + 4.5}" y="{y + 5}" width="3" height="7"/></g></g>')
    return o


def wave_lines(x, y, n=3, w=12):
    return "".join(f'<path d="M{x},{y + 2.4 * i} q2,-1 4,0 t4,0 t4,0" fill="none" stroke="{MIST}" stroke-width="0.4"/>' for i in range(n))


def held_syr(kind, x, y, s, ang=0.0, ml=0.0, water=False):
    return L.syringe(kind, x, y, s, ml=ml, ang=ang, water=water)


def bracket(x, y0, y1, k=1.0):
    return (f'<path d="M{x:.2f},{y0:.2f} h{-1.2 * k:.2f} V{y1:.2f} h{1.2 * k:.2f}" fill="none" stroke="{INK}" stroke-width="0.45" '
            f'stroke-dasharray="0.9 0.6"/>')


def rubber(x, y):
    return f'<rect x="{x - 2.4:.2f}" y="{y - 1.4:.2f}" width="4.8" height="2.8" rx="0.6" fill="#f3a7a0" stroke="{INK}" stroke-width="0.35"/>'


def rain_tub(x, base, w=34, h=30):
    return (f'<path d="M{x - w / 2:.2f},{base - h:.2f} L{x - w / 2 + 2:.2f},{base:.2f} H{x + w / 2 - 2:.2f} L{x + w / 2:.2f},{base - h:.2f} Z" '
            f'fill="#6e8796" stroke="{INK}" stroke-width="0.7"/><path d="M{x - w / 2:.2f},{base - h:.2f} H{x + w / 2:.2f}" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x - w / 2 + 1:.2f},{base - h * 0.6:.2f} H{x + w / 2 - 1:.2f} M{x - w / 2 + 1.6:.2f},{base - h * 0.25:.2f} H{x + w / 2 - 1.6:.2f}" '
            f'stroke="#4d6270" stroke-width="0.8"/>')


def shell(x, y, k=1.0):
    """an empty screw-shaped shell (a long turret shell): no words"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate(-20) scale({k:.3f})">']
    for i in range(5):
        w = 7 - i * 1.2
        o.append(f'<path d="M{-w / 2:.2f},{-i * 2.6:.2f} Q0,{-i * 2.6 + 1.6:.2f} {w / 2:.2f},{-i * 2.6:.2f} L{w / 2 - 0.6:.2f},{-i * 2.6 - 2.6:.2f} '
                 f'Q0,{-i * 2.6 - 1.2:.2f} {-w / 2 + 0.6:.2f},{-i * 2.6 - 2.6:.2f} Z" fill="#e9d7b5" stroke="{INK}" stroke-width="0.4"/>')
    o.append("</g>")
    return "".join(o)


def landing(x0, x1, y):
    """the stair landing seen from below: a floor slab and a handrail"""
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="4" fill="#cdbfe0" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x0},{y - 14} H{x1}" stroke="{INK}" stroke-width="0.9"/>'
            + "".join(f'<path d="M{x},{y - 14} V{y}" stroke="{INK}" stroke-width="0.5"/>' for x in range(int(x0) + 3, int(x1), 6)))


def door(x, y, w=16, h=34):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8fb0d8" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="{x + w - 3}" cy="{y + h / 2}" r="0.8" fill="{SUN}"/>')


def fistup(x, y, k=1.0, skin="#6f4a33"):
    return (f'<rect x="{x - 2.2 * k:.2f}" y="{y - 2.0 * k:.2f}" width="{4.4 * k:.2f}" height="{4.0 * k:.2f}" rx="{1.4 * k:.2f}" fill="{skin}" '
            f'stroke="{INK}" stroke-width="{0.4 * k:.2f}"/>')


def finger_up(x, y, k=1.0, skin="#c98e5f"):
    return (f'<rect x="{x - 2.0 * k:.2f}" y="{y - 1.2 * k:.2f}" width="{4.0 * k:.2f}" height="{3.6 * k:.2f}" rx="{1.3 * k:.2f}" fill="{skin}" '
            f'stroke="{INK}" stroke-width="{0.35 * k:.2f}"/><rect x="{x - 0.6 * k:.2f}" y="{y - 5.0 * k:.2f}" width="{1.3 * k:.2f}" height="{4.4 * k:.2f}" '
            f'rx="{0.6 * k:.2f}" fill="{skin}" stroke="{INK}" stroke-width="{0.3 * k:.2f}"/>')


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
# panel 1: the stairwell; Ines carries the heavy box up; Rosa behind on the handrail; the children wait at the side
p = pg.panel(0).bg("lobby", pan=1.0, zoom=1.0).alt(
    "The stairwell of Spindle Street. Signora Ines carries Signora Rosa's heavy cardboard box up the stairs with both hands, "
    "three steps up. Signora Rosa walks up behind her, one hand on the handrail. Mira, Teo and Pia wait on the ground floor, to the "
    "side of the stairs and away from the bottom step, looking up. No lift, no syringe.")
p.char("rosa", "stand", "r", x=48, base=112, h=74)
p.char("ines", "stand", "r", x=70, base=92, h=80)
p.raw(cbox(62, 48, 18, 13))
p.char("mira", "think", "r", x=8, base=126, h=50)
p.char("teo", "stand", "r", x=18, base=128, h=40)
p.char("pia", "stand", "r", x=28, base=128, h=44)   # round 2 (F): a step further from the stairs
p.caption("Signora Ines carries Signora Rosa's heavy box up the stairs.", w=56)
say(p, "rosa", "Thank you, Ines! It is so heavy.", x=30, y=48, w=30)

# panel 2: the landing: the box beside Rosa's door; Rosa shows her stiff thumb; the children below
p = pg.panel(1).bg("lobby", pan=0.45, zoom=1.0).alt(
    "The landing at the top of the stairs. Ines has set the heavy box down on the landing floor beside Rosa's door. Rosa holds "
    "up her right hand and shows her thumb, bent only a little; Ines stands beside her. Below, on the ground floor, the three "
    "children wait to the side of the stairs, looking up; nobody leans over the handrail.")
p.raw(f'<rect x="0" y="66" width="89" height="63" fill="#ebe5f3"/>')
p.raw(door(62, 30, 14, 36))
p.raw(cbox(64, 55, 16, 11))
p.char("ines", "stand", "l", x=50, base=68, h=50)
p.char("rosa", "talk", "l", x=32, base=68, h=48)
p.raw(landing(0, 89, 66))
p.char("teo", "point", "r", x=18, base=128, h=42)
p.char("mira", "stand", "r", x=8, base=128, h=48)
p.char("pia", "think", "r", x=30, base=128, h=44)
say(p, "rosa", "My thumb is stiff.", x=14, y=14, w=24)
say(p, "rosa", "It bends only a little.", x=14, y=32, w=24)
say(p, "teo", "Next time, could a lift carry your box?", x=60, y=92, w=30)

# panel 3: the Hum Room table; Pia's sketch; Mira's Logbook open
p = pg.panel(2).bg("humroom", pan=0.15, zoom=1.15).alt(
    "The Hum Room. Mira, Teo and Pia sit at the table with Signora Rosa; Signora Ines stands beside them. Pia holds up her pencil "
    "sketch: a box on top of a syringe that stands up, and a tube to a second syringe (lines only, no numbers). Mira's yellow "
    "Logbook lies open. No real syringe, no water.")
p.char("ines", "stand", "r", x=12, base=120, h=84)
p.char("rosa", "stand", "l", x=84, base=118, h=64)
p.char("pia", "build", "r", x=24, base=134, h=70)
p.raw(sketch(12, 103, 24, 17))
p.char("mira", "write", "l", x=56, base=142, h=74)
p.char("teo", "stand", "l", x=78, base=128, h=48)   # round 2 (D): Teo in front of Mira and Rosa, face, Looker and boots seen
say(p, "pia", "What if water lifts it?", x=42, y=64, w=24)
say(p, "mira", "Let's build a model first, Pia!", x=40, y=96, w=30, avoid=[(12, 101, 37, 121)])

# panel 4: Ines alone at the running printer; the children and Rosa at the far door
p = pg.panel(3).bg("humroom", pan=0.92, zoom=1.25).alt(
    "The Hum Room. Signora Ines stands alone at the running printer, which prints the stand and the box. Mira, Teo, Pia and "
    "Signora Rosa wait at the open door on the far side of the room, well away from it.")
p.raw(f'<rect x="46" y="66" width="36" height="3" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M50,69 v40 M78,69 v40" stroke="{WOOD_D}" stroke-width="1.6"/>' + printer(48, 40, 1.0))
p.raw(f'<rect x="58" y="51" width="7" height="8" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>')
p.char("ines", "stand", "l", x=70, base=126, h=88)
p.raw(door(2, 50, 22, 62))
p.char("rosa", "stand", "r", x=8, base=114, h=50)
p.char("mira", "stand", "r", x=18, base=116, h=40)
p.char("teo", "stand", "r", x=26, base=118, h=32)
p.char("pia", "stand", "r", x=34, base=118, h=36)
p.caption("Ines prints a stand and a box. Mira, Teo and Pia stay away.", w=58)
pg.save(F("comic-1.svg"))
pg1 = pg

pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
# panel 5: the built water lift on the table; Pia points at the box; Coil by the jug
p = pg.panel(0).bg("humroom", pan=0.35, zoom=1.2).alt(
    "The Hum Room table, on kitchen paper. The built water lift: the stand with the plastic jug of water on its two rails; the lift "
    "syringe stands tip down in the holder, lines to the front, wings on top of the holder, its seal on line 0; the box sits on its "
    "plunger at the bottom of the channel. The tube runs from the clip; its free end lies dry on the paper, joined to nothing. Pia "
    "points at the box; Coil sits by the jug; Signora Ines stands at the table, within reach. Hidden: no push, the box is down.")
p.raw(table(2, 96, 86))
dev, V = device(42, 96, 0.24)
p.raw(dev)
p.raw(L.tube(free_end(V, -70), 0.24, water=False))
p.char("ines", "stand", "l", x=80, base=128, h=96)
p.char("pia", "point", "r", x=8, base=134, h=72)
p.coil("idle", x=27, base=95.6, h=7)
p.caption("Coil the snail looks at the new water lift.", w=44)
say(p, "pia", "The box rides on the lift syringe.", x=30, y=34, w=28)

# panel 6: close-up of the holder's open front: Mira's finger at line 5; the seal on line 0
p = pg.panel(1).bg("bench", zoom=1.4).alt(
    "Close-up of the holder's open front. Mira's finger points at line 5 on the lift syringe; the seal is still on line 0 and "
    "the box is down. Signora Rosa leans in to look; Signora Ines is beside them. Nothing has moved.")
s6 = 0.72
V6 = L.View(s6, 40 - s6 * 59, 137)
p.char("ines", "stand", "l", x=88, base=140, h=96)
p.raw(V6.place("stand-front-back") + L.lift(V6, 0, water=True) + L.box_front(V6, 0) + V6.place("stand-front-front"))
l5 = L.lift_line_xy(V6, 5)
p.char("rosa", "stand", "r", x=6, base=146, h=84)
p.char("mira", "point", "l", x=l5[0] + 6 + 0.42 * 64, base=l5[1] + 0.37 * 64, h=64)
say(p, "mira", "The landing is line 5 on the lift.", x=64, y=18, w=30)

# panel 7: Pia holds the thin and the wide syringe, empty; brackets show line 5 to line 0
p = pg.panel(2).bg("humroom", pan=0.6, zoom=1.3).alt(
    "Pia holds up the thin syringe in one hand and the wide syringe in the other, both empty, plungers right in, joined to "
    "nothing. A dotted bracket beside each barrel shows the length from its line 5 to its line 0: long on the thin syringe, "
    "short on the wide syringe. Signora Rosa looks at them and rubs her thumb; Signora Ines stands beside Pia.")
p.char("ines", "stand", "r", x=8, base=130, h=94)
p.char("pia", "cheer", "r", x=42, base=136, h=76)
sk = 0.36
for kind, x in (("thin", 30.3), ("wide", 53.5)):
    p.raw(L.syringe(kind, x, 87.5 - L.SYR[kind]["bar"] * sk, sk, ml=0, ang=0))
    tx_, ty_ = x, 87.5 - L.SYR[kind]["bar"] * sk
    a = L.syr_point(kind, tx_, ty_, sk, 0, L.line_dist(kind, 0))
    b_ = L.syr_point(kind, tx_, ty_, sk, 0, L.line_dist(kind, 5))
    p.raw(bracket(x - L.SYR[kind]["D"] / 2 * sk - 1.0, a[1], b_[1]))
p.char("rosa", "stand", "l", x=76, base=134, h=74)
p.caption("The thin syringe needs a long push. The wide syringe's push is short.", w=50)
say(p, "rosa", "My thumb can only push a short way.", x=64, y=52, w=28)

# panel 8: Teo grabs the wide syringe, then stops: Guess-then-Go first; Mira holds up one finger
p = pg.panel(3).bg("humroom", pan=0.3, zoom=1.2).alt(
    "Teo has grabbed the wide syringe from the table and turned towards the tube's free end; now he stops, the syringe held up, tip down, pointing at no one, "
    "his other hand a fist. Mira holds up one finger. The lift is untouched: the seal on line 0, the box down. Signora Ines "
    "stands beside the table. No join, no push.")
p.raw(table(30, 98, 58))
dev, V = device(64, 98, 0.18)
p.raw(dev + L.tube(free_end(V, -60), 0.18, water=False))
p.char("ines", "stand", "l", x=84, base=128, h=92)
p.char("teo", "talk", "r", x=24, base=132, h=70)
fx_, fy_ = 24 + 0.158 * 70, 132 - 0.38 * 70
p.raw(L.syringe("wide", fx_, fy_ + 8, 0.3, ml=0, ang=180) + fistup(fx_, fy_, 1.1))   # round 2 (F): held tip down, at no one
p.char("mira", "stand", "r", x=8, base=136, h=66)
p.raw(finger_up(19.5, 88, 1.0))
say(p, "teo", "Wait! We guess first, then we go!", x=40, y=24, w=28)
pg.save(F("comic-2.svg"))
pg2 = pg

pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=166, first=9)
# panel 9: Ines asks: thin or wide?
p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.4).alt(
    "The Hum Room table. The thin and the wide syringe lie on the paper, joined to nothing; the lift is untouched, the box down. "
    "Signora Ines stands at the table and asks; Signora Rosa sits beside her; the children face them.")
p.raw(table(4, 50, 80))
p.raw(L.syringe("thin", 30, 48.4, 0.22, ml=0, ang=90) + L.syringe("wide", 56, 47.4, 0.22, ml=0, ang=90))
p.char("ines", "ask", "l", x=72, base=72, h=58)
p.char("rosa", "stand", "l", x=86, base=74, h=44)
p.char("teo", "stand", "r", x=8, base=74, h=34)
p.char("mira", "stand", "r", x=19, base=74, h=42)
say(p, "ines", "Thin or wide: which lifts the box higher?", x=34, y=14, w=32)

# panel 10: Teo holds card A
p = pg.panel(1).bg("humroom", pan=0.75, zoom=1.5).alt(
    "Teo holds up card A: a wide syringe with a tall up-arrow beside a box, and a thin syringe with a short up-arrow beside a box "
    "(no lines, no numbers). Signora Ines stands at the table. No real push, no reading.")
p.char("ines", "stand", "l", x=80, base=74, h=58)
p.char("teo", "stand", "r", x=18, base=72, h=52)
p.raw(card("guess-teo.svg", 5, 52, w=26, rot=-3) + fistup(6, 63, 1.0) + fistup(30, 62, 1.0))
say(p, "teo", "My guess: the wide one lifts it higher.", x=58, y=12, w=30)
say(p, "teo", "It's bigger!", x=50, y=46, w=20)

# panel 11: Mira holds card B
p = pg.panel(2).bg("humroom", pan=0.1, zoom=1.5).alt(
    "Mira holds up card B: a thin syringe with a tall up-arrow beside a box, and a wide syringe with a short up-arrow beside a "
    "box. Signora Ines stands at the table. No real push, no reading.")
p.char("ines", "stand", "r", x=8, base=74, h=58)
p.char("mira", "stand", "l", x=64, base=72, h=56)
p.raw(card("guess-mira.svg", 51, 49, w=26, rot=3) + fistup(52, 60, 0.9, skin="#c98e5f") + fistup(76, 62, 0.9, skin="#c98e5f"))
say(p, "mira", "My guess: the thin one lifts it higher.", x=30, y=12, w=30)
say(p, "mira", "Its plunger goes further.", x=34, y=46, w=26)

# panel 12: Pia holds card C; Teo and Mira raise their fists towards hers
p = pg.panel(3).bg("humroom", pan=0.55, zoom=1.5).alt(
    "Pia holds up card C: the thin syringe and the wide syringe, each with an up-arrow of the same length beside a box, and an "
    "equals sign between them (no lines, no numbers). Teo and Mira raise their fists towards hers. Signora Rosa and Signora Ines "
    "watch.")
p.char("ines", "stand", "l", x=84, base=74, h=52)
p.char("mira", "cheer", "r", x=24, base=74, h=46)
p.char("teo", "cheer", "r", x=9, base=76, h=40)
p.char("pia", "stand", "l", x=50, base=72, h=54)
p.raw(card("guess-pia.svg", 38, 51, w=24, rot=-2) + fistup(39, 62, 0.9, skin="#f1c7a3") + fistup(61, 61, 0.9, skin="#f1c7a3"))
say(p, "pia", "What if it's a tie?", x=22, y=10, w=24)
say(p, "pia", "It's the same box.", x=70, y=14, w=20)
say(p, "teo", "Guess-then-Go!", x=17, y=26, w=31, avoid=[(37, 50, 63, 76)])
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2 (pages 11-12): after the test
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
# panel 13: Teo joined the dry tube and pushes: the tube's air went into the lift ahead of the water; Boing!
# Round 1 fix (judge M): after the push the lift's seal (and the box) is up at about line 4, a clear air gap of about
# 2.5 lines sits right under the seal, and the water that followed the air is below it, down to the tip (model.py:
# a dry 35 cm tube of 4 mm inside puts 3.0 to 3.8 ml of air into the lift; the lift falls 0.55 to 1.5 ml short of line 5).
AIR_SEAL, AIR_GAP = 4.2, 2.5


def air_gap(V, ml_seal, gap):
    """air under the lift's seal after a dry-tube push: white, outlined, from the seal down `gap` lines"""
    x, y0 = L.lift_line_xy(V, ml_seal)
    _, y1 = L.lift_line_xy(V, ml_seal - gap)
    r = (L.SYR["lift"]["D"] / 2 - 0.8) * V.s
    return (f'<path d="M{x - r:.2f},{y0:.2f} V{y1 - r * 0.6:.2f} Q{x:.2f},{y1 + r * 0.5:.2f} {x + r:.2f},{y1 - r * 0.6:.2f} V{y0:.2f} Z" '
            f'fill="#ffffff" stroke="{INK}" stroke-width="{max(0.35, 0.5 * V.s / 0.3):.2f}"/>')


p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.2).alt(
    "The water lift on the paper, the jug on the rails. Teo, in a hurry, pushed the tube's dry free end onto the thin syringe "
    "and has pushed the plunger right in. The tube's air went ahead of the water into the lift: the lift's seal and the box are up "
    "at about line 4, a tall gap of air (white, outlined) sits right under the seal, and water (blue) is below it down to the tip; "
    "his thumb bounces back. Signora Ines stands beside the table, within reach; every face is away from the joins. Coil, on the "
    "table edge, antennae '!'.")
p.char("ines", "stand", "l", x=86, base=128, h=96)
p.raw(table(18, 100, 70))
dev, V = device(56, 100, 0.26, ml=AIR_SEAL, tube_water=True)
cx, cy = L.clip_xy(V)
tipx, tipy = 14 + 0.26 * 42 + 7.0, 118.5   # stage 4: the syringe sits in Teo's fists (thumb rest at his left fist: pushing)
p.raw(dev + air_gap(V, AIR_SEAL, AIR_GAP)
      + L.tube([(cx - 1, cy + 0.4), (tipx + 12, cy + 1.0), (tipx + 7, tipy - 3), (tipx + 3, tipy), (tipx, tipy)], 0.26, water=True))
p.char("teo", "build", "r", x=14, base=134, h=66)
p.raw(L.syringe("thin", tipx, tipy, 0.26, ml=0, ang=90, water=True))
p.coil("surprised", x=26, base=99.6, h=7)
p.fx("Boing!", 50, 64, size=8)
say(p, "teo", "Springy! A bubble under the seal!", x=36, y=18, w=30)

# panel 14: Pia points at the air gap under the lift's seal; Mira writes (Teo still holds the plunger in, off the panel)
p = pg.panel(1).bg("bench", zoom=1.35).alt(
    "Close by the lift: Teo still holds the plunger in (off the picture). The lift's seal and the box are up at about line 4; "
    "a tall gap of air sits right under the seal, water below it. Pia points at the air, her face well away from the join. "
    "Mira writes in her Logbook. Signora Ines stands beside the jug. Beside Pia's words, a small picture: a closed plastic "
    "bottle squeezed in at its middle by two arrows, a little smaller.")
p.char("ines", "stand", "r", x=8, base=132, h=100)
s14 = 0.55
V14 = L.View(s14, 40 - s14 * 59, 108 + s14 * 35)
p.raw(V14.place("stand-front-back") + L.lift(V14, AIR_SEAL, water=True) + air_gap(V14, AIR_SEAL, AIR_GAP)
      + L.box_front(V14, AIR_SEAL) + V14.place("stand-front-front"))
bx, by = L.lift_line_xy(V14, AIR_SEAL - AIR_GAP / 2)
p.char("mira", "write", "r", x=22, base=132, h=78)   # round 2 (D): same scale as the others
p.char("pia", "point", "l", x=bx + 6 + 0.42 * 80, base=by + 0.37 * 80, h=80)
say(p, "pia", "Squeeze air, and it gets smaller.", x=70, y=26, w=28)
# round 2 (judge H, orchestrator decision 2): a small picture of the squeezed plastic bottle beside Pia's recall (a thought
# inset, no words, no 'remember' pointer): the same closed bottle twice, then squeezed by two hands, a little smaller


def squeezed_bottle(x, y, w=19, h=21):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    cx, top = x + w / 2, y + 3.0
    o.append(f'<rect x="{cx - 1.6:.2f}" y="{top:.2f}" width="3.2" height="2.2" rx="0.4" fill="{CORAL}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<path d="M{cx - 1.4:.2f},{top + 2.2:.2f} L{cx - 3.6:.2f},{top + 5.0:.2f} L{cx - 3.6:.2f},{top + 7.5:.2f} Q{cx - 1.2:.2f},{top + 10.5:.2f} '
             f'{cx - 3.6:.2f},{top + 13.5:.2f} L{cx - 3.6:.2f},{top + 16.0:.2f} H{cx + 3.6:.2f} L{cx + 3.6:.2f},{top + 13.5:.2f} '
             f'Q{cx + 1.2:.2f},{top + 10.5:.2f} {cx + 3.6:.2f},{top + 7.5:.2f} L{cx + 3.6:.2f},{top + 5.0:.2f} L{cx + 1.4:.2f},{top + 2.2:.2f} Z" '
             f'fill="#eaf4fb" stroke="{INK}" stroke-width="0.45"/>')
    for sgn in (-1, 1):   # two squeezing hands as arrows pressing in at the waist
        x0 = cx + sgn * 8.2
        o.append(L.arrow(x0, top + 10.5, cx + sgn * 2.6, top + 10.5, 0.7, 1.6, col=INK))
    return "".join(o)


p.raw(squeezed_bottle(68.5, 45))

# panel 15: the wide syringe, a short push with the palm: line 5; Mira reads it.
# Round 1 fix (judges F and D): Pia holds the wide syringe upright, tip DOWN towards the table, joined to the tube; the
# tip and the join are low, below the table top, far from every face; Teo stands at the far side; no white card near the lift.
p = pg.panel(2).bg("humroom", pan=0.55, zoom=1.2).alt(
    "Later. The tube is full of water (blue, hatched) and joined to the wide syringe. Pia holds the wide syringe upright, its "
    "tip down towards the table and joined to the tube, and pushes the plunger right in with her palm: a short push. Mira, eyes "
    "level with the lift's seal, reads it: the seal is on line 5, the red box up. Every face is well away from the tip and the "
    "join: Teo stands behind the table, two head-widths from the join, and Mira stands behind the table by the lift. Signora Ines "
    "stands behind Pia, within reach.")
p.char("ines", "stand", "r", x=8, base=112, h=84)
# round 2 (D): Teo and Mira stand behind the table at the others' scale (the table hides their legs), not small heads at the foot
p.char("teo", "surprised", "r", x=30, base=114, h=64)
p.char("mira", "think", "l", x=82, base=116, h=62)
p.raw(table(10, 100, 78))
dev, V = device(58, 100, 0.22, ml=5.0)
cx, cy = L.clip_xy(V)
p.char("pia", "build", "r", x=13, base=146, h=66)
hx_, hy_ = 36.0, 101.0
wt = (hx_, hy_ + L.thumb_dist("wide", 0) * 0.22 + 0.8)
p.raw(dev + L.tube([(cx - 1, cy + 0.4), (cx - 3, cy + 8.0), (cx - 4, wt[1] + 4), (wt[0] + 2, wt[1] + 4), wt], 0.22, water=True))
p.raw(L.syringe("wide", wt[0], wt[1], 0.22, ml=0, ang=180, water=True) + L.hand(hx_, hy_ + 0.4, 0.55, palm=True, ang=180))
p.caption("They fill the tube with water first. Then they join it.", x=2, y=2, w=48)   # stage 4: moved from panel 14 to the panel that shows the full, joined tube
say(p, "mira", "Thin: line 5. Wide: line 5 too!", x=52, y=14, w=28)
say(p, "teo", "The wide one is not higher!", x=46, y=40, w=24)

# panel 16: Mira, the rubber above her guess card B; Ines: what did it teach you?
p = pg.panel(3).bg("bench", zoom=1.3).alt(
    "Mira at the table, her Logbook open at her guess card B. Her rubber is in her hand, just above the card, not touching it. "
    "Signora Ines sits beside her, one hand on the table.")
p.char("ines", "talk", "l", x=76, base=152, h=100)
p.char("mira", "worry", "r", x=30, base=152, h=100)
p.raw(card("guess-mira.svg", 20, 116, w=14, rot=-2) + rubber(36, 112))
say(p, "mira", "My guess was wrong. Should I erase it?", x=26, y=14, w=30)   # judgement call: "Rub it out?" is on the reading_check idiom list
say(p, "ines", "What did it teach you?", x=66, y=40, w=26)
pg.save(F("comic-4.svg"))
pg4 = pg

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
# panel 17: Mira keeps card B and writes a new line under it
p = pg.panel(0).bg("bench", zoom=1.25).alt(
    "Mira lowers the rubber and keeps her guess card B. Under it she writes a new line in her Logbook (wavy lines, no words). "
    "Teo and Pia look over her shoulder; Signora Ines is beside her.")
p.char("ines", "stand", "l", x=86, base=140, h=96)
p.char("teo", "stand", "r", x=10, base=140, h=78)
p.char("pia", "stand", "l", x=62, base=138, h=82)
p.char("mira", "write", "r", x=36, base=154, h=92)
p.raw(f'<rect x="22" y="112" width="20" height="16" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>' + card("guess-mira.svg", 23.5, 113, w=12) + wave_lines(25, 124, 2))
say(p, "mira", "I'll keep it. Same 5 ml, same lift!", x=40, y=16, w=30, lines=["I'll keep it.", "Same 5 ml,", "same lift!"])   # round 2 (judge M): true, tied to the volume; <= 8 words

# panel 18: Teo holds both syringes; a small diagram: water from a hand syringe along the tube into the lift
p = pg.panel(1).bg("humroom", pan=0.85, zoom=1.3).alt(
    "Teo holds up the thin syringe and the wide syringe, both empty. Beside them, a small diagram: a blue arrow of water (wave "
    "hatch) goes from a hand syringe along the tube into the lift syringe. Pia holds up her card C and smiles. Signora Ines "
    "beside them.")
p.char("ines", "stand", "l", x=90, base=128, h=84)
p.char("teo", "cheer", "r", x=20, base=140, h=70)
hy_ = 140 - 0.776 * 70
for kind, x in (("thin", 20 - 0.124 * 70 - 2.0), ("wide", 20 + 0.124 * 70 + 3.4)):
    p.raw(L.syringe(kind, x, hy_ - 0.3 * (L.SYR[kind]["bar"] - 12), 0.3, ml=0, ang=0))
dg = (f'<rect x="36" y="32" width="40" height="22" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      + L.tube([(50, 48), (58, 48), (62, 50.6), (68, 50.6), (70, 49)], 0.12, water=True)
      + L.syringe("thin", 50, 48, 0.12, ml=5, ang=90, water=True)
      + L.syringe("lift", 70, 49, 0.12, ml=5, ang=180, water=True)
      + f'<path d="M40,40 q12,-6 26,-2" fill="none" stroke="{SKY}" stroke-width="2.2"/><path d="M40,40 q12,-6 26,-2" fill="none" stroke="#ffffff" '
        f'stroke-width="0.4" stroke-dasharray="1 1"/>' + L.arrow(64, 37.6, 69, 39, 1.0, 2.4, col=SKY))
p.raw(dg)
p.char("pia", "build", "l", x=66, base=130, h=68)
p.raw(card("guess-pia.svg", 57, 97, w=18, rot=4))
say(p, "teo", "5 ml goes out, 5 ml goes in!", x=22, y=14, w=30)
say(p, "pia", "Water hardly squashes. It was a tie!", x=48, y=80, w=22)

# panel 19: Story Return: Rosa uses the wide syringe; her box goes up to the landing
p = pg.panel(2).bg("humroom", pan=0.5, zoom=1.2).alt(
    "The Hum Room table. Signora Rosa pushes the wide syringe's plunger with her palm, a short push; Signora Ines holds the jug's "
    "handle, within reach. The lift's seal is on line 5: the box is up at the landing. Rosa smiles; the children cheer, hands away "
    "from the box and the top bar.")
p.char("ines", "talk", "l", x=60, base=118, h=84)
p.raw(table(14, 112, 74))
dev, V = device(58, 112, 0.24, ml=5.0)
cx, cy = L.clip_xy(V)
hx_, hy_ = 12 + 0.2 * 84, 136 - 0.5 * 84
wt = (hx_, hy_ + L.thumb_dist("wide", 0) * 0.24 + 0.8)
p.raw(dev + L.tube([(cx - 1, cy + 0.4), (40, cy + 2.0), (34, wt[1] + 4), (wt[0] + 2, wt[1] + 4), wt], 0.24, water=True))
p.char("rosa", "talk", "r", x=12, base=136, h=84)
p.raw(L.syringe("wide", wt[0], wt[1], 0.24, ml=0, ang=180, water=True) + L.hand(hx_, hy_ + 0.4, 0.6, palm=True, ang=180, skin="#c9906a"))
p.char("mira", "cheer", "l", x=60, base=140, h=48)   # round 2 (D): upper bodies, not heads on the frame edge
p.char("teo", "cheer", "l", x=72, base=142, h=46)
p.char("pia", "cheer", "l", x=84, base=140, h=48)
p.caption("Rosa pushes the wide syringe: the model box rides to the landing.", w=56)
say(p, "rosa", "A short push! I can do it!", x=26, y=34, w=26)

# panel 20: Next Pull: the courtyard, the rain tub; Coil and a screw-shaped shell
p = pg.panel(3).bg("street", pan=0.6, zoom=1.2).alt(
    "Next Pull. The courtyard outside the Hum Room. Signora Ines stands right beside the rain tub, one hand on its rim; no child "
    "is near it. On the tub's rim, Coil looks at an empty, screw-shaped shell, antennae '?'.")
p.raw(rain_tub(44, 124, 40, 36))
p.char("ines", "talk", "l", x=70, base=134, h=92)
p.coil("question", x=33, base=88, h=9, face="r")
p.raw(shell(44, 87.5, 0.8))
p.caption("Coil finds a shell by a rain tub. Can a twisty shape lift water?", w=56)
pg.save(F("comic-5.svg"))
pg5 = pg

# ================================================================ cover, map, kit, facts, tiles, activity
pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.25, zoom=1.0).alt(
    "The Hum Room table on kitchen paper. The water lift: the stand with the plastic jug of water on its two rails; the lift syringe "
    "stands tip down in the holder, lines to the front, its seal on line 0; the box sits on its plunger at the bottom of the "
    "channel. The tube runs from the clip, its free end lying dry on the paper. The thin and the wide syringe lie side by side in "
    "front, joined to nothing. Teo looks at the lift through the Looker; Pia holds the wide syringe up, not joined; Mira has her "
    "yellow Logbook, closed. Signora Rosa watches, one hand on her cheek; Signora Ines stands at the table, within reach. Coil sits "
    "by the jug, antennae asking. No push: the box is down.")
p.char("ines", "stand", "l", x=150, base=128, h=116)
p.char("rosa", "stand", "r", x=36, base=118, h=84)
p.raw(table(36, 112, 128))
dev, V = device(98, 112, 0.42)
p.raw(dev + L.tube(free_end(V, -36), 0.42, water=False))
p.raw(L.syringe("thin", 72, 115.6, 0.3, ml=0, ang=90) + L.syringe("wide", 106, 114.8, 0.3, ml=0, ang=90))
p.coil("question", x=54, base=111.6, h=10)
p.char("mira", "stand", "r", x=17, base=150, h=92)
p.char("teo", "look", "r", x=34, base=152, h=78)
p.char("pia", "build", "l", x=168, base=156, h=88)
p.raw(L.syringe("wide", 172, 140 - L.SYR["wide"]["bar"] * 0.34, 0.34, ml=0, ang=0))
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=36, rows=1, cols=1, first=0)
p = pg.panel(0).tint("#f3ead8").alt(
    "The big map on the Hum Room wall: circles 1 to 9 are marked; circle 10 shows the worked example, two tiny lift syringes side "
    "by side with their seals on the same line and a dotted line through both; the trail to circle 11 is coloured in. Coil, arriving last, has reached circle 10 and looks at it.")
p.raw('<rect x="3" y="2.5" width="176" height="31" rx="1" fill="#ffffff" stroke="#59636e" stroke-width="0.5"/>')
CIRC = [(12, 26, "1"), (23, 13, "2"), (34, 26, "3"), (45, 13, "4"), (56, 26, "5"), (67, 13, "6"), (78, 26, "7"), (89, 13, "8"),
        (100, 26, "9"), (116, 18, "10"), (134, 8, "11")]
p.raw(f'<path d="M12,26 ' + " ".join(f"L{x},{y}" for x, y, _ in CIRC[1:10]) + f'" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-dasharray="1 2"/>'
      f'<path d="M116,18 L134,8" fill="none" stroke="{SUN}" stroke-width="2.2"/>')
for i, (cx, cy, num) in enumerate(CIRC):
    done = i < 9
    r = 9.0 if num == "10" else 5.0
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#fff1c2" if done or num == "10" else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(f'<text x="{cx - r - 0.6}" y="{cy + 1.6}" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">{num}</text>')
# round 1 (judge H): the example is a finding, not a logo: two lift syringes side by side, each seal on the same line
# (line 5), a dotted level line through both seals; a thin and a wide hand syringe under them
for lx in (112.5, 119.5):
    p.raw(L.syringe("lift", lx, 24.5, 0.085, ml=5, ang=180, water=True))
ys = 24.5 - L.line_dist("lift", 5) * 0.085
p.raw(f'<path d="M109.5,{ys:.2f} H122.5" stroke="{CORAL}" stroke-width="0.45" stroke-dasharray="0.8 0.6"/>')
p.coil("trail", x=101, base=33.2, h=6, face="r")
pg.save(F("mapmark.svg"))


def kit():
    """page 2 home kit (contract.home): a Needed row and a Nice to have row"""
    # round 2 (judge B, orchestrator decision 1): the tube is a costed top-up (1 m); kitchen paper moved to Nice to have
    needed = [("prop-syringe", "3 syringes", "5, 10, 20 ml"), ("tube", "tube 35 cm", "(top-up)"), ("prop-jug", "jug 1 l", "+ water"),
              ("scissors", "scissors", ""), ("prop-ruler", "ruler", "(9–12)")]
    nice = [("paper", "kitchen", "paper, cloth"), ("prop-pencil", "pencil", ""), ("prop-map", "journey", "map"),
            ("colours", "coloured pencils", "or markers"), ("pot", "yoghurt", "pots")]
    pg = ComicPage("From home", h=26.4, rows=1, cols=1, first=0, frame=False)   # round 2: rows 12.6 mm (two label lines), text sizes kept
    p = pg.panel(0).tint("#ffffff")
    for row, (title, items) in enumerate((("Needed", needed), ("Nice to have", nice))):
        y = row * 13.2
        p.raw(f'<rect x="0" y="{y + 0.5}" width="182" height="12.6" rx="2" fill="{"#fff8e6" if row == 0 else "#eef7f1"}" stroke="{INK}" stroke-width="0.4"/>'
              + "".join(f'<text x="3" y="{y + (8.3 if row == 0 else 5.6 + 4.6 * j):.2f}" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{INK}">{t}</text>'
                        for j, t in enumerate([title] if row == 0 else ["Nice to", "have"])))
        x = 24.0 if row == 0 else 28.0
        from comic import cap_w
        need = [9.6 + max(cap_w(l_, 4.0) for l_ in lab if l_) + 2.0 for sid, *lab in items]
        spare = (182.0 - x - sum(need)) / len(items)
        assert spare >= 0, f"kit row {row}: {-spare * len(items):.1f} mm short"
        for (sid, *lab), nd in zip(items, need):
            cw = nd + spare
            ix = x + 3.75
            p.raw(f'<g transform="translate({ix:.2f},{y + 1.5:.2f}) scale(0.5) translate({-ix:.2f},{-(y + 1.5):.2f})">')
            draw_kit(p, sid, ix, y + 1.5)
            p.raw("</g>")
            labs = [l_ for l_ in lab if l_]
            y0, dy = (y + 5.6, 4.5) if len(labs) < 3 else (y + 5.0, 4.4)
            if len(labs) == 1:
                y0 = y + 8.0
            for k, line in enumerate(labs):
                p.raw(f'<text x="{ix + 5.8:.2f}" y="{y0 + dy * k:.2f}" text-anchor="start" font-family="{FONT}" font-size="4.0" '
                      f'font-weight="600" fill="{INK}">{line}</text>')
            x += cw
    pg.save(F("kit.svg"))


def draw_kit(p, sid, x, y):
    if sid == "water":
        p.raw(f'<path d="M{x},{y + 1} q5,6 5,9 a5,5 0 0 1 -10,0 q0,-3 5,-9 Z" fill="{WATER}" stroke="{INK}" stroke-width="0.6"/>')
    elif sid == "paper":
        p.raw(f'<rect x="{x - 4.5}" y="{y + 1}" width="9" height="11.5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    elif sid == "tube":
        p.raw(f'<path d="M{x - 4},{y + 11} q-2,-8 4,-8 q6,0 3,6 q-3,5 -6,0" fill="none" stroke="{INK}" stroke-width="2.4"/>'
              f'<path d="M{x - 4},{y + 11} q-2,-8 4,-8 q6,0 3,6 q-3,5 -6,0" fill="none" stroke="#eef4f8" stroke-width="1.4"/>')
    elif sid == "colours":
        for k, col in enumerate([SUN, PLUM, CORAL]):
            mx = x - 3.4 + 3.4 * k
            p.raw(f'<path d="M{mx},{y + 12} L{mx},{y + 3}" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
                  f'<path d="M{mx},{y + 12} L{mx},{y + 3.3}" stroke="{col}" stroke-width="1.9"/>')
    elif sid == "scissors":   # drawn here: no scissors symbol in design/style/assets.svg (grown-up's tool, round 1 judge B)
        p.raw(f'<path d="M{x - 4},{y + 1.5} L{x + 2.5},{y + 8.5} M{x + 4},{y + 1.5} L{x - 2.5},{y + 8.5}" stroke="{MIST}" stroke-width="1.1" stroke-linecap="round"/>'
              f'<circle cx="{x - 3.4}" cy="{y + 10.6}" r="2.1" fill="none" stroke="{CORAL}" stroke-width="1.0"/>'
              f'<circle cx="{x + 3.4}" cy="{y + 10.6}" r="2.1" fill="none" stroke="{CORAL}" stroke-width="1.0"/>')
    elif sid == "pot":
        p.prop("prop-cup", x - 6, y, 12)
    else:
        p.prop(sid, x - 6, y - 0.4, 12.5)


def tile(name, body, title):
    s_ = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 26" width="80mm" height="26mm" role="img" '
          f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
          f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(s_)


def tiles():
    # 1 brakes: a pedal, a thin tube to a wheel (cut away), no person
    b = (f'<rect x="0" y="0" width="80" height="26" fill="#f4f6f8" stroke="none"/>'
         f'<path d="M8,22 L14,8 L18,9 L12,22 Z" fill="#9aa3ad"/><rect x="9" y="5" width="9" height="3" rx="1" fill="#59636e"/>'
         f'<path d="M15,9 H40 V13 H56" fill="none" stroke="{SKY}" stroke-width="1.6"/>'
         f'<circle cx="64" cy="13" r="11" fill="#3b4148"/><circle cx="64" cy="13" r="6.5" fill="#c9ced4"/>'
         f'<rect x="54" y="9" width="4" height="8" rx="1" fill="{CORAL}"/>')
    tile("life-brakes.svg", b, "A car's brake pedal; a thin tube of liquid runs from it to a brake beside the wheel (cut away). No person.")
    # 2 digger: an arm lifted by a shiny cylinder
    b = (f'<rect x="0" y="0" width="80" height="26" fill="#f4f6f8" stroke="none"/><rect x="6" y="14" width="24" height="8" rx="2" fill="{SUN}"/>'
         f'<rect x="10" y="8" width="12" height="7" fill="{SUN}"/><circle cx="10" cy="23" r="2.4" fill="#3b4148"/><circle cx="26" cy="23" r="2.4" fill="#3b4148"/>'
         f'<path d="M22,11 L46,4 L66,14" fill="none" stroke="{SUN}" stroke-width="3"/><path d="M66,14 l4,8 h-8 Z" fill="#59636e"/>'
         f'<path d="M26,15 L44,7" stroke="#59636e" stroke-width="2.4"/><path d="M26,15 L36,10.6" stroke="#dfe3e8" stroke-width="1.4"/>')
    tile("life-digger.svg", b, "A digger on a building site lifts its arm; a shiny cylinder pushes the arm up.")
    # 3 hairdresser's chair: a foot pumps a pedal under the chair
    b = (f'<rect x="0" y="0" width="80" height="26" fill="#f4f6f8" stroke="none"/><rect x="30" y="4" width="18" height="10" rx="2" fill="{PLUM}"/>'
         f'<rect x="28" y="12" width="22" height="4" rx="1.5" fill="{PLUM}"/><rect x="37" y="16" width="4" height="6" fill="#c9ced4"/>'
         f'<rect x="30" y="22" width="18" height="2" rx="1" fill="#59636e"/><path d="M48,21 l8,-2" stroke="#59636e" stroke-width="1.6"/>'
         f'<path d="M58,19 q3,-4 8,-2 l1,3 q-5,2 -9,1 Z" fill="#3b4148"/>')
    tile("life-chair.svg", b, "A hairdresser's chair; the hairdresser's foot pumps the pedal beside its base, and the seat goes up.")
    # 4 jumping spider
    b = (f'<rect x="0" y="0" width="80" height="26" fill="#f4f6f8" stroke="none"/><ellipse cx="38" cy="12" rx="7" ry="5" fill="#59636e"/>'
         f'<circle cx="31" cy="11" r="4" fill="#3b4148"/><circle cx="29.5" cy="10" r="1" fill="#ffffff"/>'
         f'<path d="M42,14 L50,20 L58,24 M43,12 L52,16 L60,19" fill="none" stroke="#3b4148" stroke-width="1.2"/>'
         f'<path d="M34,15 L30,21 M36,16 L35,22" fill="none" stroke="#3b4148" stroke-width="1"/>'
         f'<path d="M62,6 l4,-2 M62,10 h5" stroke="{MIST}" stroke-width="0.8"/>')
    tile("life-spider.svg", b, "A jumping spider straightens its back legs to jump.")


import re as _re


def _lineart(o):
    """round 2 (judge D): the maze's pictures are uncoloured line art for the child to colour: every fill becomes white"""
    return _re.sub(r'fill="(?!none)[^"]*"', 'fill="#ffffff"', o)


def lift_icon(cx, cy, s):
    """the landing (stairwell scene): the printed stand's silhouette (two uprights and the top bar) round the lift syringe, tip
    down, with the printed box on its plunger (round 2, judge Q: the real lift, not a platform); the landing slab with its
    handrail and Signora Rosa's cardboard box beside it; the maze's exit pipe runs on under the lift and up into its tip"""
    k = s / (L.thumb_dist("lift", 0) + 16)
    hw = PIPE_HW
    tip = cy - hw - 3.0                # the lift's tip sits just above the exit pipe; a short tube joins them
    top = tip - L.thumb_dist("lift", 0) * k
    xe = cx - 15.5                     # the end of the maze's own exit pipe (activities.maze: grid edge + 2)
    o = (f'<path d="M{xe:.2f},{cy:.2f} H{cx + 1.5:.2f}" fill="none" stroke="{INK}" stroke-width="{2 * hw + 0.9:.2f}"/>'
         f'<path d="M{cx + 1.5:.2f},{cy - hw:.2f} a{hw:.2f},{hw:.2f} 0 0 1 0,{2 * hw:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.9"/>'
         f'<path d="M{xe - 1.2:.2f},{cy:.2f} H{cx + 1.6:.2f}" fill="none" stroke="#ffffff" stroke-width="{2 * hw - 0.9:.2f}"/>')
    o += L.tube([(cx, cy - hw + 0.6), (cx, tip + 0.3)], 0.3, water=False, od=5.5)
    bw = 40 * k
    o += L.syringe("lift", cx, tip, k, ml=0, ang=180) + (f'<rect x="{cx - bw / 2:.2f}" y="{top - 13 * k:.2f}" width="{bw:.2f}" '
                                                         f'height="{13 * k:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
    # the stand: base, two uprights and the top bar, a little wider than the box
    ux, ut = bw / 2 + 1.4, top - 13 * k - 3.2
    o += (f'<path d="M{cx - ux:.2f},{tip + 1.0:.2f} V{ut:.2f} H{cx + ux:.2f} V{tip + 1.0:.2f}" fill="none" stroke="{INK}" stroke-width="0.7"/>'
          f'<rect x="{cx - ux - 2:.2f}" y="{tip + 1.0:.2f}" width="{2 * ux + 4:.2f}" height="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    # the landing slab (left of the lift, above the maze's exit pipe), its handrail and Rosa's cardboard box
    ly = ut + 1.0
    x_l0, x_l1 = cx - ux - 15.0, cx - ux - 0.8
    o += (f'<rect x="{x_l0:.2f}" y="{ly:.2f}" width="{x_l1 - x_l0:.2f}" height="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
          f'<path d="M{x_l0:.2f},{ly - 9:.2f} H{x_l1:.2f}" stroke="{INK}" stroke-width="0.6"/>'
          + "".join(f'<path d="M{x_:.2f},{ly - 9:.2f} V{ly:.2f}" stroke="{INK}" stroke-width="0.35"/>' for x_ in (x_l0 + 1, x_l0 + 5, x_l0 + 9, x_l1 - 1))
          + cbox(x_l0 + 3.0, ly - 6.4, 8, 6.4))
    return _lineart(o)


def syr_icon(cx, cy, s):
    """the wide syringe lying, tip to the right, at the maze's one entrance (line art)"""
    k = s / (L.thumb_dist("wide", 5) + 2)
    return _lineart(L.syringe("wide", cx + s / 2, cy, k, ml=5, ang=90, water=False))


def stairwell(x0, y0, gw, gh, sy):
    """round 2 (judge D): the rotation's story scene round the maze, line art: the floor and the foot of the stairs at the wide
    syringe (bottom left), the flight rising up the left side, and its handrail; the landing is drawn with the lift"""
    xa, xb = 2.0, x0 - 3.0
    floor = sy + 4.0
    o = [f'<path d="M0.5,{floor:.2f} H{x0 - 1:.2f}" stroke="{INK}" stroke-width="0.7"/>']
    n, top = 5, sy - 40.0
    stp_w, stp_h = (xb - xa) / n, (floor - 8.0 - top) / n
    d = f"M{xa:.2f},{floor - 8.0:.2f}"
    yy, xx = floor - 8.0, xa
    for i in range(n):
        yy -= stp_h
        d += f" V{yy:.2f}"
        xx += stp_w
        d += f" H{xx:.2f}"
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    o.append(f'<path d="M{xa:.2f},{floor - 8.0 - 9:.2f} L{xb:.2f},{yy - 9:.2f}" stroke="{INK}" stroke-width="0.6"/>'
             + "".join(f'<path d="M{xa + stp_w * (i + 0.5):.2f},{floor - 8.0 - stp_h * (i + 1):.2f} v-{8.6 - 0.0:.2f}" stroke="{INK}" '
                       f'stroke-width="0.35"/>' for i in range(n)))
    return "".join(o)


PIPE_HW = 0.0


def activity():
    """page 14 maze (design/PAGE12_ROTATION.md row 10): theme pipes, the child walks inside the tube from the wide syringe at the
    foot of the stairs (bottom left) to the lift syringe at the landing (top right). Round 1 (judge D): exit joined to the lift's
    tip, no answer-key thumbnail. Round 2 (judges D, Q): the stairwell drawn round the maze, every picture uncoloured line art,
    the lift drawn as the printed stand with its box."""
    global PIPE_HW
    import activities as A
    cols, rows, h = 11, 7, 104
    side = 21.0 + 8
    cell = min((A.W - 2 * side - 2) / cols, (h - 4) / rows)
    PIPE_HW = cell * 0.27
    start_row, end_row = rows - 1, 2
    out = F("activity.svg")
    A.maze(out, cols=cols, rows=rows, seed=7, h=h, theme="pipes", start_icon=syr_icon, end_icon=lift_icon,
           start_label="wide syringe", end_label="lift", title="Follow the tube", icon_size=21.0, key=False,
           start_row=start_row, end_row=end_row,
           task="Follow the tube from the wide syringe at the foot of the stairs to the lift at the landing; colour it; 9-12: count its bends.")
    gw, gh = cols * cell, rows * cell
    x0, y0 = (A.W - gw) / 2, (h - gh) / 2
    sy = y0 + (start_row + 0.5) * cell
    svg = open(out, encoding="utf-8").read()
    svg = svg.replace(" The answer is printed small and upside down in the corner.", " The stairwell is drawn round it: the "
                      "stairs rise on the left from the wide syringe; the lift stands on the landing, top right. Line art to colour.")
    i = svg.index("</defs>") + len("</defs>")
    svg = svg[:i] + stairwell(x0, y0, gw, gh, sy) + svg[i:]
    open(out, "w", encoding="utf-8").write(svg)


def whos_who():
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(4, pg1), (5, pg2), (6, pg3), (11, pg4), (12, pg5)], item="FL-4")
    whoswho(cast, F("whoswho.svg"))


def facts():
    O = L.ORC
    h_ = O.get("printed_h_estimate")
    g_ = O.get("printed_g_estimate")
    pr = f"print about {float(h_):.1f} h, {int(float(g_) + 0.5):d} g (model estimate)" if h_ is not None and g_ is not None else "print: see page 2"
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], ("up to 45 min (6–8),", "60 min (9–12)")),
            (["icon-difficulty-2"], "difficulty 2")]
    right = [(["icon-print-hours"], pr), (["arc-2"], "builds on: squeezing air; a fair test (9–12: three tries)"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=44, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells in ((3, left), (72, right)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 2 + r * 11.5
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 9, y, 9)
            lines = t if isinstance(t, tuple) else (t,)   # round 2 (R, P): the time cell wraps, so no icon covers it
            ys = (y + 6.3,) if len(lines) == 1 else (y + 4.0, y + 8.7)
            for t1, yy in zip(lines, ys):
                p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{yy:.1f}" font-family="{FONT}" font-size="4.1" '
                      f'font-weight="600" fill="{INK}">{t1}</text>')
    p.raw(f'<text x="91" y="41.5" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


if __name__ == "__main__":
    facts()
    kit()
    tiles()
    activity()
    whos_who()
    tail_lint()
    import alt_text  # noqa: E402
    alt_text.apply(HERE)
    print("comic pages written")
