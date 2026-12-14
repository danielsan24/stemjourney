#!/usr/bin/env python3
"""MC-3 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

20 panels: part 1 = panels 1-12 (booklet pages 3-5, before the instructions), part 2 = panels 13-20 (pages 9-10).
Also the cover picture, the congratulations/map panel, the facts and home-kit strips, the map stamp example, the
everyday-life tiles and the colouring page. Characters are <use>s of design/style/assets.svg (facing variants -l/-r,
never mirrored); the pulleys, the gauge and set-ups B and C are drawn from the CAD (run make_figs.py, then
make_comic_figs.py, then this).

Round-8 judge D fixes carried into the new pictures: the characters' guesses are story panels (9-11), not part of
Try it; Signora Rosa's own hand grips and pulls the rope in the hook panel (1); the A and B figures are separate,
with big letters (make_figs.py setups_split); the parts overview draws the two blocks apart (make_figs.py tray).
Round-8 judge G: the gauge's 1 and ½ marks are introduced in panel 6, before any guess.

Run: .venv/bin/python content/MC-3/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, ColourPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)

import comic as _comic  # noqa: E402

# fx5-10 (judge H r10): the Hum Room wall map shows stations 1-4 marked (this is adventure 5), the same state as the
# p. 11 map panel. The shared bg-humroom symbol marks 2; every Hum Room panel colours circles 3 and 4 over it.
_bg = _comic.Panel.bg


def _bg_map(self, name, pan=0.0, zoom=1.0, dy=0.0):
    r = _bg(self, name, pan, zoom, dy)
    if name == "humroom":
        k = self.h / 124.0 * zoom
        bx, by = -(300.0 * k - self.w) * pan, self.h - 124.0 * k + dy
        for x, y in ((220, 44), (232, 28)):
            self.raw(f'<circle cx="{bx + x * k:.2f}" cy="{by + y * k:.2f}" r="{4 * k:.2f}" fill="{SUN}" stroke="{MIST}" '
                     f'stroke-width="{0.6 * k:.2f}"/>')
    return r


_comic.Panel.bg = _bg_map
WOOD = "#b98a55"
WICKER = "#c8a165"
ROPE = "#6b5a45"


# ---------------------------------------------------------------- episode props (simple shapes, panel mm)
def wheel(cx, cy, r, fill=SUN):
    """a pulley wheel seen face-on, with its pin"""
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.3:.2f}" fill="{PLUM}" stroke="{INK}" stroke-width="0.5"/>')


def rope(pts, w=0.9, col=ROPE):
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def basket(x, y, w=18, h=10, washing=True):
    """a wicker washing basket; (x, y) = top-left of the basket body, with its handle"""
    o = (f'<path d="M{x + 2:.2f},{y:.2f} Q{x + w / 2:.2f},{y - h * 0.9:.2f} {x + w - 2:.2f},{y:.2f}" fill="none" '
         f'stroke="{INK}" stroke-width="0.7"/>')
    if washing:
        o += (f'<path d="M{x + 2:.2f},{y + 0.5:.2f} q3,-5 7,-2 q4,-4 7,1" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/>'
              f'<path d="M{x + 9:.2f},{y + 0.5:.2f} q2,-3 5,-1" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>')
    o += (f'<path d="M{x:.2f},{y:.2f} h{w} l-2,{h} h{-(w - 4)} Z" fill="{WICKER}" stroke="{INK}" stroke-width="0.7" '
          f'stroke-linejoin="round"/>')
    o += "".join(f'<path d="M{x + 1:.2f},{y + h * f:.2f} h{w - 2}" stroke="#8a6438" stroke-width="0.45"/>' for f in (0.35, 0.7))
    return o


def balcony(x, y, w=40):
    """a little balcony with a railing; (x, y) = top-left of the railing"""
    o = f'<rect x="{x}" y="{y + 10}" width="{w}" height="3" fill="#d9cdb8" stroke="{INK}" stroke-width="0.6"/>'
    o += f'<path d="M{x},{y} h{w}" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>'
    o += "".join(f'<path d="M{x + 2 + i * 4:.2f},{y} v10" stroke="{MIST}" stroke-width="0.7"/>' for i in range(int(w / 4)))
    return o


def bracket(x0, y0, x1, y1):
    """the wheel's arm sticking out from the wall"""
    return f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{MIST}" stroke-width="1.6" stroke-linecap="round"/>'


def rosa_hand(x, base, h, face="l"):
    """where Signora Rosa's raised hand is in rosa-talk-l / -r (measured on the symbol)"""
    return (x - 0.174 * h if face == "l" else x + 0.176 * h), base - 0.53 * h


def logbook_page(x, y, w=40, h=26, lines=(), rot=-4):
    o = [f'<g transform="translate({x},{y}) rotate({rot})">',
         f'<rect x="-2" y="-2" width="{w + 4}" height="{h + 4}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="3" y="{8 + i * 8}" font-family="{FONT}" font-size="4.6" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def machine(p, name, x, y, h):
    """a CAD render standing on a line (x = centre, y = the line under it)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    return p.img(F(name), x - w / 2, y - hh, h=h)


def shelf(x, y, w=34):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="2.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x + 3},{y + 2.2} l3,5 M{x + w - 3},{y + 2.2} l-3,5" stroke="{INK}" stroke-width="0.6"/>')


def parts_basket(x, y, w=22, h=12):
    """the Hum Room's parts basket, full of printed bits (x, y = top-left)"""
    o = "".join(f'<rect x="{x + 2 + 4.6 * k:.2f}" y="{y - 3 - (k % 2) * 1.6:.2f}" width="4" height="4" rx="0.8" '
                f'fill="{[SUN, CORAL, SKY, LEAF][k % 4]}" stroke="{INK}" stroke-width="0.45"/>' for k in range(4))
    o += (f'<path d="M{x},{y} h{w} l-2,{h} h{-(w - 4)} Z" fill="{SKY}" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
          f'<path d="M{x + 3},{y + 4} h{w - 6} M{x + 3},{y + 8} h{w - 6}" stroke="#ffffff" stroke-width="0.5"/>')
    return o


def loop_flower(cx, cy, R=10.0, r=6.2, d=5.0, col=PLUM, w=0.45):
    """a spirograph-style looping flower (hypotrochoid): the same loops all the way round"""
    pts = []
    for i in range(0, 721):
        t = math.radians(i * 2.5)
        x = (R - r) * math.cos(t) + d * math.cos((R - r) / r * t)
        y = (R - r) * math.sin(t) - d * math.sin((R - r) / r * t)
        pts.append((cx + x, cy + y))
    return rope(pts, w=w, col=col)


def birthday_card(x, y, w=34, h=26, rot=-5):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="#fdf6e8" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="{x + 1.5}" y="{y + 1.5}" width="{w - 3}" height="{h - 3}" fill="none" stroke="{SUN}" stroke-width="0.5"/>'
            + loop_flower(x + w / 2, y + h / 2, R=h * 0.42, r=h * 0.42 * 0.62, d=h * 0.42 * 0.5) + "</g>")


def snail_ticks(x, y0, n, step):
    """fx5-9 (judge K r9): the snail strip held beside the string, from the wheel down: a paper strip with an ink tick
    every snail-length, numbered 1..n from the wheel (so the start flag sat at 1, as on p. 7)"""
    o = (f'<rect x="{x + 1.2:.2f}" y="{y0 - 1.5:.2f}" width="6" height="{n * step + 4:.2f}" rx="0.6" fill="#f2e3b3" '
         f'stroke="{INK}" stroke-width="0.5"/>')
    for i in range(n + 1):
        yy = y0 + i * step
        o += f'<path d="M{x + 1.2:.2f},{yy:.2f} h6" stroke="{INK}" stroke-width="0.6"/>'
        if i:
            o += (f'<text x="{x + 8.4:.2f}" y="{yy + 1.4:.2f}" font-family="{FONT}" font-size="4.3" font-weight="800" '
                  f'fill="{INK}">{i}</text>')
    return o


def wheel_windows(cx, cy, r):
    """the six web windows of the printed wheel (wheel.png), drawn on the face-on disc"""
    import math as _m
    return "".join(f'<circle cx="{cx + 0.62 * r * _m.cos(_m.radians(a)):.2f}" cy="{cy + 0.62 * r * _m.sin(_m.radians(a)):.2f}" '
                   f'r="{0.13 * r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>' for a in range(30, 390, 60))


# ---------------------------------------------------------------- pr5: tails that end beside the mouth, not on the hair
def side_tail(p, side=None, below=14.0):
    """End the last bubble's tail beside the speaker's cheek, a little below eye level (near the mouth), on the bubble's
    side (or `side` = -1 left / +1 right), just outside the face and hair circles, instead of on the crown. Uses the
    public tail_to field of the bubble; the speaker check of say() still runs. Prints a note if the tail line passes
    through any face on its way."""
    b = p.bubbles[-1]
    c = b["spk"]
    fx, fy, fr = c["face"]
    s = side or (1 if b["cx"] >= c["mouth"][0] else -1)
    a = math.radians(below)
    ux, uy = s * math.cos(a), math.sin(a)
    t = 0.0
    while any(math.hypot(fx + ux * t - hx, fy + uy * t - hy) < hr for hx, hy, hr in c["faces"]):
        t += 0.25
    t += 0.8
    tx, ty = fx + ux * t, fy + uy * t
    b["tail_to"] = (tx, ty)
    # clearance check along the tail (from the bubble's edge to 1.5 mm before the tip)
    n = 60
    for ch in p.chars:
        for hx, hy, hr in (ch["faces"][:1] if ch is c else ch["faces"]):
            for i in range(n):
                q = i / n
                x, y = b["cx"] + (tx - b["cx"]) * q, b["cy"] + (ty - b["cy"]) * q
                if abs(x - b["cx"]) < b["w"] / 2 and abs(y - b["cy"]) < b["h"] / 2:
                    continue
                if math.hypot(tx - x, ty - y) < 1.5:
                    break
                if math.hypot(x - hx, y - hy) < hr - 0.3:
                    print(f"TAIL panel {p.page.first + p.i}: {b['text']!r} crosses {ch['who']}'s head")
                    break
    return p



# ---------------------------------------------------------------- fx5-10 (judge D r10): tails END AT THE MOUTH
# Ported from MC-1's make_comic.py (fx2-10): the tip is the point just outside the head outline (face circle and
# Teo's hair circle) nearest the mouth that the bubble centre can reach without crossing the head; the script fails
# (tail_lint) when a bubble sits so that its tail can only reach the top or back of the head (> TAIL_MAX face radii).
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX, GOAL = [], 0.9, 0.75


def _tip(p, c, x, y, gap=0.8):
    """the reachable point just outside the speaker's head nearest the mouth, and its distance in face radii"""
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
    """Bubble near (x, y) whose tail ends at the mouth (tail_lint). With auto=True, if (x, y) does not give a tail
    within 0.85 face radii of the mouth, the nearest position on a 1 mm grid that does is used, keeping the bubble
    inside the panel, off every face, off Pia's hearing aid, off earlier bubbles and captions, off the `avoid`
    rectangles (x0, y0, x1, y1: props the story needs to show), and below or right of the earlier speaker's bubble."""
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
        for (a, t) in tails:     # an earlier tail must not run under this bubble
            if seg_box(a, t, (x0, y0, x1, y1)) and not (x0 <= a[0] <= x1 and y0 <= a[1] <= y1):
                return False
        return True

    def cross(a, b, c_, d):
        f = lambda p_, q, r_: (q[0] - p_[0]) * (r_[1] - p_[1]) - (q[1] - p_[1]) * (r_[0] - p_[0])
        return f(a, b, c_) * f(a, b, d) < 0 and f(c_, d, a) * f(c_, d, b) < 0

    def tail_clear(cx, cy, t):   # this tail must not run under an earlier bubble or caption, nor cross an earlier tail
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


# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("street", pan=0.05).alt(
    "Spindle Street. Signora Rosa pulls her washing basket up to her balcony. The rope runs over one little wheel on an "
    "arm under the balcony; her raised hand grips the rope's free end and pulls it down. Puff, puff.")
p.raw(balcony(2, 14, 34) + bracket(36, 8, 54, 8) + wheel(54, 12, 4.2))
hx, hy = rosa_hand(76, 125, 92, "l")
p.raw(rope([(49.8, 12), (49.8, 50)]) + basket(41, 50, 18, 10))
p.raw(rope([(58.2, 12), (hx, hy - 1)]) + rope([(hx, hy + 1), (hx - 0.5, hy + 16)]))
p.motion([(hx - 4.5, hy - 2, hx - 4.5, hy + 5), (hx - 7.0, hy, hx - 7.0, hy + 6)])
p.char("rosa", "talk", "l", x=76, base=125, h=92)
p.coil("idle", x=14, base=124, h=7)
p.caption("Spindle Street. Signora Rosa's washing day.", w=47)   # d12-5: names Rosa
p.raw('<rect x="5" y="86" width="40" height="13" rx="3" fill="#ffffff" opacity="0.92"/>')   # fx5-10 (judge R): plain patch
p.fx("puff... puff...", 24, 96, size=6.5, rot=-6, colour=PLUM)
say(p, "rosa", "Up you go, basket!", x=34, y=70, w=28)

p = pg.panel(1).bg("street", pan=0.3, zoom=1.35).alt(
    "Closer: the basket has stopped halfway up. Signora Rosa holds the rope, out of breath. Teo looks up, surprised.")
p.raw(bracket(4, 6, 22, 6) + wheel(22, 10, 5.2))
hx, hy = rosa_hand(30, 132, 100, "l")
p.raw(rope([(16.8, 10), (16.8, 46)]) + basket(6, 46, 22, 12))
p.raw(rope([(27.2, 10), (hx, hy - 1)]) + rope([(hx, hy + 1), (hx - 1, hy + 18)]))
p.char("rosa", "talk", "l", x=30, base=132, h=100)
p.char("teo", "surprised", "l", x=72, base=134, h=78)
say(p, "rosa", "Phew! Stuck halfway. So heavy!", x=60, y=30, w=34)

p = pg.panel(2).bg("humroom", pan=0.85).alt(
    "Down in the Hum Room, Teo tries to lift the heavy parts basket onto the top shelf. He can't. Oof!")
p.raw(shelf(48, 34, 36))
p.char("teo", "build", "r", x=30, base=124, h=74)
p.raw(parts_basket(19, 101, 24, 12))
p.coil("question", x=76, base=124, h=8, face="l")
p.caption("Teo and Coil the snail, in the Hum Room.")   # d12-5: names Teo, Coil
p.fx("oof!", 56, 96, size=8, rot=8)
say(p, "teo", "Too heavy for the top shelf!", x=64, y=62, w=36)

p = pg.panel(3).bg("humroom", pan=0.35).alt(
    "Pia wants to build a crane with four wheels; more must be better. Signora Ines asks whether a wheel makes the basket lighter.")
# fx5-11 (judge D r11): Pia turns to the tool wall (point-l) so her bubble sits upper-left and its tail ends at her
# mouth; Ines's bubble sits above-left of her head, off her shoulder, its tail to her mouth
p.char("pia", "point", "l", x=40, base=126, h=80)
p.char("ines", "stand", "l", x=75, base=124, h=100)
# d12-5: Ines names Pia here; Ines is named in the panel-5 caption (page 4)
say(p, "pia", "A crane with four wheels!", x=17, y=56, w=30, avoid=[(56, 54, 89, 129)], goal=0.9)
say(p, "ines", "Pia, does a wheel make it easier?", x=50, y=18, w=30, avoid=[(56, 54, 89, 129)])
pg.save(F("comic-1.svg"))
pg1 = pg

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("bench").alt(
    "Close-up on the workbench: two pulleys (a block with a wheel on a pin), the string and the bottle hook. Ines names them.")
p.img(F("cad-pulleys.svg"), 36, 36, h=40)
p.prop("prop-bottle", 75, 88, 24)
p.raw(f'<ellipse cx="60" cy="113" rx="14" ry="5" fill="none" stroke="{INK}" stroke-width="0.8"/>'
      f'<ellipse cx="60" cy="113" rx="10" ry="3.4" fill="none" stroke="{INK}" stroke-width="0.6"/>')
p.coil("surprised", x=54, base=124, h=9, face="l")
p.char("ines", "talk", "r", x=15, base=168, h=118)
# fx5-13 (judge H r13, HD12): the reused pins named as the thing, no adventure number
p.caption("Signora Ines: a pulley is a wheel with a string over it.", w=70)
say(p, "ines", "Look: the same pins as your gear wheels!", x=52, y=92, w=36, avoid=[(34, 34, 84, 76), (44, 106, 76, 120), (73, 86, 89, 114)], goal=0.9)

p = pg.panel(1).bg("humroom", pan=0.6, zoom=1.3).alt(
    "Mira holds up the stretch gauge. Its pointer is on the 1 mark: that is the full bottle. The ½ mark is the half-full bottle.")
p.img(F("predict-same.svg"), 50, 44, h=54)
p.char("mira", "point", "r", x=22, base=146, h=104)
p.caption("Mira's gauge: 1 = the full bottle. ½ = half full.", w=52)   # d12-5: names Mira
say(p, "mira", "Pull harder: the pointer goes further.", x=50, y=30, w=40, avoid=[(44, 33, 89, 100)])

p = pg.panel(2).bg("humroom", pan=0.12).alt(
    "Teo grabs the string to pull straight away with one wheel at the top. Mira stops him: guess first.")
p.char("teo", "point", "r", x=16, base=124, h=74)
p.char("mira", "point", "l", x=76, base=124, h=76)   # fx5-13 (judge D r13): room for her bubble beside her face
# fx5-13 (judge D r13): Teo's bubble moves left over his own head, so Mira's sits beside her face, off her torso and
# pointing arm, with a tail that ends at her mouth
say(p, "teo", "One wheel at the top. Pull!", x=56, y=14, w=36, auto=False)
say(p, "mira", "Wait, Teo! Guess first!", x=60, y=54, lines=["Wait, Teo!", "Guess first!"], auto=False)

p = pg.panel(3).bg("humroom", pan=0.5).alt("Signora Ines asks where the pointer will stop. Mira, Pia and Teo think. Coil waits.")
p.char("ines", "stand", "r", x=15, base=124, h=94)
p.char("mira", "think", "l", x=40, base=126, h=64)
p.char("pia", "think", "l", x=59, base=126, h=59)
p.char("teo", "think", "l", x=77, base=126, h=54)
p.coil("wait", x=28, base=125, h=8)
say(p, "ines", "Where will the pointer stop?", x=55, y=14, w=40)
pg.save(F("comic-2.svg"))
pg2 = pg

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9)
p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.6).alt("Teo's guess: Rosa's single wheel did not help, but a wheel that moves will make it easier.")
p.char("teo", "point", "r", x=22, base=78, h=60)
say(p, "teo", "Rosa's wheel didn't help. A moving one will!", x=62, y=17, w=40)   # d12-5 (judge E r12)

p = pg.panel(1).bg("humroom", pan=0.1, zoom=1.6).alt("Pia's guess: a wheel that moves will still be heavy.")
p.char("pia", "think", "l", x=66, base=78, h=66)
say(p, "pia", "A moving wheel? I think it's still heavy!", x=29, y=15, lines=["A moving wheel?", "I think it's", "still heavy!"])

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.6).alt("Mira writes her guess in her Logbook: exactly half, 150 g.")
p.char("mira", "write", "r", x=22, base=78, h=68)
say(p, "mira", "My guess: exactly half. 150 g!", x=62, y=17, w=40)
p.caption("½ of the full bottle = 150 g", x=49, y=54, w=38)   # fx5-11 (judge E r11): Mira's grams for 6-8 listeners

p = pg.panel(3).tint("#efe7f7").alt("Pia and Mira turn to you, the reader.")
p.char("pia", "point", "l", x=50, base=78, h=60)
p.char("mira", "talk", "l", x=74, base=78, h=66)
say(p, "pia", "Your turn! Guess first!", x=17, y=18, w=28)
say(p, "mira", "Then build it!", x=53, y=9)
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2 (pages 9-10)
GX, GY, PX, PB, PH, MX, MH, PBX, PBY = 21, 92, 53.5, 134, 68, 19, 100, 76, 109   # p. 9 panel 2 layout (fx5-10)
TBX, TBH, TX = float(os.environ.get("TBX", 24)), float(os.environ.get("TBH", 64)), float(os.environ.get("TX", 55))
# page 9: panels 13-16 ----------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("lobby", pan=0.05).alt(
    "Lift B: the string goes over one wheel at the top, hung on a door handle. Teo pulls the gauge down at the side; "
    "the pointer stops on 1. Still on 1, no easier.")
p.raw(f'<rect x="2" y="-2" width="40" height="114" fill="#b98a55" stroke="{INK}" stroke-width="0.7"/>'
      f'<rect x="6" y="8" width="32" height="40" rx="1" fill="none" stroke="#8a6438" stroke-width="0.6"/>'
      f'<rect x="6" y="56" width="32" height="46" rx="1" fill="none" stroke="#8a6438" stroke-width="0.6"/>')
machine(p, "cad-b.svg", TBX, 124, TBH)
p.char("teo", "surprised", "l", x=TX, base=127, h=72)   # his hand on the gauge end
p.caption("Lift B: one wheel at the top.")
say(p, "teo", "Still on 1! No easier!", x=77, y=95, w=21)

p = pg.panel(1).bg("lobby", pan=0.05).alt(
    "Lift C: Pia hangs the bottle on the second wheel, which moves with it. Two strings hold the bottle. Pia pulls the "
    "gauge down: much easier.")
p.raw(f'<rect x="0" y="-2" width="44" height="114" fill="#b98a55" stroke="{INK}" stroke-width="0.7"/>'
      f'<rect x="5" y="8" width="34" height="40" rx="1" fill="none" stroke="#8a6438" stroke-width="0.6"/>'
      f'<rect x="5" y="56" width="34" height="46" rx="1" fill="none" stroke="#8a6438" stroke-width="0.6"/>')
# fx5-10 (judge D r10): Pia pulls the gauge DOWN (her hand grips its end; the gauge hangs low, at her chest), a
# down arrow beside it; the bottle is just off the floor cardboard; caption 'Lift C' matches panel 1's 'Lift B'.
p.raw(f'<rect x="2" y="113.5" width="40" height="2.2" rx="0.5" fill="#c8a165" stroke="{INK}" stroke-width="0.5"/>')
p.raw(f'<path d="M{GX + 6:.1f},{GY - 14:.1f} V{GY + 2:.1f}" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>'
      f'<path d="M{GX + 3.6:.1f},{GY - 1:.1f} L{GX + 6:.1f},{GY + 3.2:.1f} L{GX + 8.4:.1f},{GY - 1:.1f} Z" fill="{INK}"/>')
machine(p, "cad-c-pull.svg", MX, 112, MH)
p.char("pia", "point", "l", x=PX, base=PB, h=PH)     # her hand grips the gauge's end and pulls it down
p.caption("Lift C: a wheel that moves.")
p.fx("slow and steady", 22, 122, size=4.6, rot=-4, colour=PLUM)
say(p, "pia", "It moves with the bottle. Much easier!", x=PBX, y=PBY, w=24)

p = pg.panel(2).bg("bench", zoom=1.1).alt(
    "Teo holds the snail strip beside the string, from the wheel down to the tape flag: the flag is at 5. "
    "He started at 1, so he pulled 4; the bottle went up 2. Coil watches.")
p.raw(wheel(18, 30, 9) + wheel_windows(18, 30, 9) + rope([(27, 30), (27, 106)], w=1.0, col=INK))
p.raw(snail_ticks(27, 30, 5, 15))
p.raw(f'<rect x="20" y="103" width="7" height="4" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>')
p.coil("question", x=10, base=124, h=9)
p.char("teo", "point", "l", x=78, base=128, h=58)
say(p, "teo", "Up 2 snail-lengths, but I pulled 4!", x=56, y=66, w=31, avoid=[(8, 19, 40, 110), (40, 101, 89, 129)], goal=0.9)

p = pg.panel(3).bg("humroom", pan=0.28, zoom=1.3).alt(
    "Mira's gauge reads 180 grams, not 150. She wants to erase her guess. Signora Ines asks what 180 tells her.")
# fx5-11 (judge D r11 lesson): each bubble sits beside its speaker's face, level with the mouth, never on a shoulder;
# Ines stands partly out of the panel edge (close-up) to make room between the two faces
p.char("mira", "worry", "r", x=20, base=126, h=100)
p.char("ines", "stand", "l", x=77, base=128, h=104)
say(p, "mira", "180, not 150. Erase it?", x=49, y=46, w=24, auto=False)
say(p, "ines", "Wait. What does 180 tell you?", x=50, y=73, w=24, auto=False)
pg.save(F("comic-4.svg"))
pg4 = pg

# page 10: panels 17-20 ---------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("bench").alt(
    "Mira's Logbook: guess 150 g, got 180 g, keep both. The caption: why 180 g? Mostly rubbing; the moving "
    "wheel's own weight adds a little. Mira: squeak, the wheels rub. Teo says keep it, it's evidence.")
p.char("teo", "point", "r", x=15, base=127, h=64)
p.char("mira", "point", "l", x=72, base=134, h=88)
p.raw(logbook_page(30, 100, 37, 24, [("guess: 150 g", INK), ("got: 180 g", INK), ("keep both!", PLUM)], rot=-3))
# d12-5 (judge M r12): friction is the main reason for 180 g, not 150 g; the moving wheel's weight is the smaller one
p.caption("Why 180 g? Mostly rubbing. The moving wheel's weight adds a little.", w=70)
say(p, "mira", "Squeak! The wheels rub!", x=46, y=50, w=34, avoid=[(27, 95, 70, 128)])
say(p, "teo", "Keep it. It's evidence!", x=44, y=86, w=24, avoid=[(27, 95, 70, 128)], goal=0.9)

p = pg.panel(1).bg("humroom", pan=0.45).alt(
    "Pia trims her crane to two wheels: two strings share the bottle. Teo: half the pull, twice the string.")
p.raw('<g transform="translate(-4,0)">' + f'<rect x="30" y="30" width="24" height="42" fill="#ffffff" stroke="{INK}" stroke-width="0.6" transform="rotate(3 42 51)"/>'
      f'<path d="M33,34 h18" stroke="{INK}" stroke-width="0.9"/>'
      + rope([(36, 34), (36, 52)], w=0.6, col=INK) + rope([(48, 34), (48, 52)], w=0.6, col=INK)
      + f'<path d="M36,52 a6,6 0 0 0 12,0" fill="none" stroke="{INK}" stroke-width="0.6"/>' + wheel(42, 52, 3.6)
      + f'<path d="M42,55.6 v3" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M39,58.6 h6 v2 l2,2 v7 h-10 v-7 l2,-2 Z" fill="#c9ced4" stroke="{INK}" stroke-width="0.5"/>'
      f'<text x="31.5" y="46" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{PLUM}">½</text>'
      f'<text x="49.5" y="46" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{PLUM}">½</text>' + '</g>')
p.char("pia", "point", "r", x=18, base=126, h=76)
p.char("teo", "point", "l", x=76, base=128, h=60)
say(p, "pia", "Two strings share it. Two wheels are enough!", x=48, y=80, w=33, auto=False)
say(p, "teo", "About half the pull, twice the string!", x=48, y=109, w=27, auto=False)

p = pg.panel(2).bg("street", pan=0.05).alt(
    "Back on Spindle Street: Signora Rosa's basket now hangs from a hook under a wheel that moves. Her rope is tied to "
    "the beam, runs down and under the moving wheel, up and over the top wheel, and down to her hand: two ropes hold "
    "the moving wheel. She pulls, and up it goes. Teo shows her how far to pull.")
# fx5-11 (judge D r11): the basket's handle hangs IN a hook under the moving wheel (no gap); the rope runs from the
# beam anchor down, UNDER the moving wheel, up OVER the top wheel and down to Rosa's hand, so two rope segments
# visibly hold the moving wheel. The rope is drawn round the outside of both wheels (in their grooves).
TWX, TWY, TWR = 56.0, 12.0, 4.2                       # top wheel
MWX, MWY, MWR = 46.0, 29.0, 5.0                       # moving wheel
AX = MWX - MWR - 0.6                                  # anchor on the beam, straight above the moving wheel's left side
hx, hy = rosa_hand(76, 125, 88, "l")
RR = 0.6                                              # rope sits just outside the wheel rim
under = [(MWX - (MWR + RR) * math.cos(math.radians(a)), MWY + (MWR + RR) * math.sin(math.radians(a))) for a in range(0, 181, 15)]
over = [(TWX - (TWR + RR) * math.cos(math.radians(a)), TWY - (TWR + RR) * math.sin(math.radians(a))) for a in range(0, 181, 15)]
p.raw(balcony(2, 14, 30) + bracket(30, 8, TWX, 8) + wheel(TWX, TWY, TWR))
p.raw(f'<circle cx="{AX:.2f}" cy="8" r="1.3" fill="{INK}"/>')                    # the knot on the beam
# the moving wheel's strap (axle down to the hook) and the hook, then the basket hanging in it
p.raw(f'<rect x="{MWX - 1.1:.2f}" y="{MWY:.2f}" width="2.2" height="{MWR + 3.4:.2f}" rx="0.6" fill="{MIST}" stroke="{INK}" stroke-width="0.45"/>')
HKY = MWY + MWR + 3.4                                 # top of the hook
p.raw(basket(MWX - 9.0 - 1.6, HKY + 3.6 + 4.5, 18, 10, washing=False))
p.raw(f'<path d="M{MWX:.2f},{HKY - 0.4:.2f} V{HKY + 1.8:.2f} A1.6,1.6 0 1 1 {MWX - 3.2:.2f},{HKY + 1.8:.2f}" fill="none" '
      f'stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
p.raw(wheel(MWX, MWY, MWR))
p.raw(rope([(AX, 8)] + under[:1]) + rope(under) + rope([under[-1], over[0]]) + rope(over)
      + rope([over[-1], (hx, hy - 1)]) + rope([(hx, hy + 1), (hx - 0.5, hy + 14)]))
p.char("rosa", "talk", "l", x=76, base=125, h=88)
p.char("teo", "point", "r", x=18, base=126, h=56)
p.caption("Back on Spindle Street.", x=62, y=2.5, w=25.5)
say(p, "rosa", "Same basket, about half the pull!", x=44, y=74, w=31, auto=False)
say(p, "teo", "Our moving wheel! Pull twice as far!", x=45, y=80, w=28, avoid=[(30, 4, 63, 66), (57, 4, 64, 84)])

p = pg.panel(3).bg("humroom", pan=0.62, zoom=1.2).alt(
    "Next time: on Signora Ines's shelf, an old birthday card with a perfect looping flower, the same loops all the way "
    "round. Teo points at it. Coil waits beside it.")
p.raw(shelf(30, 62, 50) + birthday_card(38, 34, 36, 28))
p.coil("wait", x=74, base=62, h=8, face="l")
p.char("teo", "point", "r", x=20, base=128, h=72)
p.caption("Next time...")
say(p, "teo", "Nobody can draw that by hand!", x=58, y=86, w=38)
pg.save(F("comic-5.svg"))
pg5 = pg

# ================================================================ cover, congratulations, kit, tiles, colouring
pg = ComicPage("Cover", h=168, rows=1, cols=1, first=0)
p = pg.panel(0).bg("lobby", pan=0.3, zoom=1.0).alt(
    "On a door handle, a bottle hangs on a wheel that moves, held by two strings; the string goes over a top wheel to "
    "the stretch gauge. Teo points at the gauge, Mira writes, Pia points, Ines watches, Coil waits.")
p.raw(f'<rect x="68" y="-2" width="58" height="178" fill="#b98a55" stroke="{INK}" stroke-width="0.8"/>'
      f'<rect x="75" y="10" width="44" height="58" rx="1" fill="none" stroke="#8a6438" stroke-width="0.7"/>'
      f'<rect x="75" y="78" width="44" height="88" rx="1" fill="none" stroke="#8a6438" stroke-width="0.7"/>')
machine(p, "cad-c-story.svg", 96, 158, 116)
p.char("pia", "point", "r", x=24, base=176, h=112)
p.char("mira", "write", "r", x=50, base=178, h=104)
p.char("teo", "point", "l", x=140, base=178, h=84)
p.char("ines", "stand", "l", x=168, base=172, h=118)
p.coil("idle", x=114, base=166, h=10, face="l")
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=50, rows=1, cols=1, first=0)
p = pg.panel(0).bg("mapwall", zoom=1.75).alt(
    "The big map on the Hum Room wall: circles 1 to 4 are marked; circle 5 shows a bottle held by two strings and a little "
    "wheel; Coil leaves a trail to circle 6. Mira stands beside circle 5 and points at it; Teo cheers.")
CIRC = [(22, 40, "1", True), (38, 20, "2", True), (54, 38, "3", True), (70, 20, "4", True), (88, 34, "5", False),
        (99, 12.5, "6", False)]   # fx5-10: panel 60 -> 50 mm (page 11 fit), everything 8 mm up
p.raw(f'<path d="M22,40 Q28,26 38,20 Q50,16 54,38 Q62,42 70,20 Q80,16 88,34" fill="none" stroke="{MIST}" '
      f'stroke-width="1.6" stroke-dasharray="1 2"/>'
      f'<path d="M88,34 Q101,26 99,17" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for cx, cy, num, done in CIRC:
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx - 9}" y="{cy - 7}" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">{num}</text>')
p.raw(wheel(88, 31, 2.2) + rope([(85.8, 31), (85.8, 37)], w=0.5, col=INK) + rope([(90.2, 31), (90.2, 37)], w=0.5, col=INK)
      + f'<rect x="85.6" y="37" width="4.8" height="4" rx="0.6" fill="#c9ced4" stroke="{INK}" stroke-width="0.4"/>')
p.coil("trail", x=101, base=26, h=6)
# Mira stands right of circle 5 and points left AT it (pr5: she used to point at circle 1)
p.char("mira", "point", "l", x=117.5, base=64, h=66)   # fx5-10 (judge R): her fingertip ends on circle 5
p.char("teo", "cheer", "l", x=163, base=64, h=54)
say(p, "mira", "Circle 5 is yours!", x=144, y=12)
pg.save(F("mapmark.svg"))


# home-kit strip (page 2): props from the asset library, named as in the kit list
def kit():
    """r9: + the A3 journey map and coloured pencils (pages 11-12); two-line labels.
    fx5-11 (judge D r11): the pictured items are exactly the 'From home' list on page 2, in the same order (string,
    rubber bands, bottle, kitchen scale, ruler, 2 paper strips, tape, scissors, map, covered pot (yoghurt pot + cling
    film), cardboard, pencils); the string is a loose hank with a free end (it used to read as Teo's Looker)."""
    # fx5-10 (judge R r10): labels 4.0 mm = 11.3 pt, columns sized to their labels
    items = [("string", "string", "2 m"), ("prop-rubber-band", "rubber", "bands"), ("prop-bottle", "bottle +", "water"),
             ("scale", "kitchen", "scale"), ("prop-ruler", "ruler", ""), ("strips", "2 paper", "strips"),
             ("prop-tape", "tape", ""), ("prop-scissors-safe", "scissors", ""), ("cardboard", "card-", "board"),
             ("pencil", "pencil", ""), ("colours", "colours", ""), ("prop-map", "map", ""), ("pot", "covered", "pot")]
    # d12-5 (HUMAN_DIRECTIVES 12): Needed first (string ... pencil), then Nice to have (colours, map, covered pot)
    cw = lambda t: 0.53 * 4.0 * len(t)
    ws = [max(cw(l1), cw(l2), 12.0) for _, l1, l2 in items]
    gap = (182.0 - sum(ws)) / len(ws)
    xs, acc = [], gap / 2
    for wv in ws:
        xs.append(acc + wv / 2)
        acc += wv + gap
    pg = ComicPage("From home", h=23.6, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (sid, l1, l2) in enumerate(items):
        x = xs[i]
        if sid == "strips":     # the plain scale strip and the snail strip (a line every 3 cm)
            p.raw(f'<rect x="{x - 5.4}" y="1.6" width="4.0" height="11.8" rx="0.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<rect x="{x + 0.6}" y="0.8" width="4.4" height="13" rx="0.4" fill="#f2e3b3" stroke="{INK}" stroke-width="0.5"/>'
                  + "".join(f'<path d="M{x + 0.6},{0.8 + 2.6 * k} h4.4" stroke="{INK}" stroke-width="0.45"/>' for k in range(1, 5)))
        elif sid == "cardboard":
            p.raw(f'<path d="M{x - 7},11 L{x + 3},4 L{x + 7},7 L{x - 3},14 Z" fill="#c8a165" stroke="{INK}" '
                  f'stroke-width="0.6" stroke-linejoin="round"/>')
        elif sid == "string":   # a loose hank of string: overlapping loose loops and one free end
            p.raw(f'<path d="M{x - 5.5},8 C{x - 6},2.5 {x + 4},2 {x + 4.5},6.5 C{x + 5},11 {x - 3},12.5 {x - 4.5},9 '
                  f'C{x - 6},5.5 {x - 1},3.5 {x + 2.5},5 C{x + 6},6.5 {x + 3},12 {x - 1.5},11.5" fill="none" stroke="{INK}" '
                  f'stroke-width="0.75" stroke-linecap="round"/>'
                  f'<path d="M{x - 5.5},8 C{x - 6},12 {x - 3},14 {x + 1},13.5 S{x + 6},12.5 {x + 7},14.5" fill="none" '
                  f'stroke="{INK}" stroke-width="0.75" stroke-linecap="round"/>')
        elif sid == "scale":
            p.raw(f'<rect x="{x - 7.0}" y="4" width="14" height="9" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="0.6"/>'
                  f'<rect x="{x - 4}" y="7" width="8" height="3.5" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
                  f'<path d="M{x - 8.0},4 h16" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
        elif sid == "pot":      # a yoghurt pot with cling film stretched over the top
            p.prop("prop-cup", x - 6.5, 0.8, 12.5)
            p.raw(f'<path d="M{x - 5.6},2.6 Q{x},0.6 {x + 5.6},2.6 L{x + 5.0},4.6 Q{x},3.2 {x - 5.0},4.6 Z" fill="#dff1fb" '
                  f'stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" opacity="0.95"/>')
        elif sid in ("pencil", "colours"):  # fx5-13 (judge B r13): the pencil (Needed) apart from the colours (Nice to have)
            for k, col in ([(0, "#c9ced4")] if sid == "pencil" else [(1, CORAL), (2, SKY)]):
                mx = x + (0.0 if sid == "pencil" else -2.25 + 4.5 * (k - 1))
                p.raw(f'<path d="M{mx},12.6 L{mx},4" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>'
                      f'<path d="M{mx},12.6 L{mx},4.5" stroke="{SUN if k == 0 else col}" stroke-width="2.1" stroke-linecap="butt"/>'
                      f'<path d="M{mx - 1.5},4.5 L{mx},1.2 L{mx + 1.5},4.5 Z" fill="#f3d2b3" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>'
                      f'<path d="M{mx - 0.5},2.4 L{mx},1.2 L{mx + 0.5},2.4 Z" fill="{INK if k == 0 else col}"/>')
        else:
            p.prop(sid, x - 6.5, 0.3, 13)
        for k, line in enumerate((l1, l2)):
            if line:
                p.raw(f'<text x="{x:.2f}" y="{18.4 + 4.4 * k}" text-anchor="middle" font-family="{FONT}" font-size="4.0" '
                      f'font-weight="600" fill="{INK}">{line}</text>')
    pg.save(F("kit.svg"))


# everyday-life tiles (page 12): simple original drawings, 80 x 34 mm each
def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    # pr5: each machine is drawn working: the rope or cable runs over its wheels, the pull arrow and the moving load.
    def arrow(x1, y1, x2, y2, col=INK, w=0.7):
        a = math.atan2(y2 - y1, x2 - x1)
        h1 = (x2 - 1.6 * math.cos(a - 0.5), y2 - 1.6 * math.sin(a - 0.5))
        h2 = (x2 - 1.6 * math.cos(a + 0.5), y2 - 1.6 * math.sin(a + 0.5))
        return (f'<path d="M{x1},{y1} L{x2},{y2} M{h1[0]:.2f},{h1[1]:.2f} L{x2},{y2} L{h2[0]:.2f},{h2[1]:.2f}" '
                f'fill="none" stroke="{col}" stroke-width="{w}"/>')
    # 1 a flagpole: the rope goes up one side, over the wheel at the top, and down the other; the flag rides on it
    body = (f'<rect x="2" y="31" width="76" height="2" fill="#c9ced4"/><path d="M36,31 V5" stroke-width="1.6"/>'
            f'<path d="M33.2,4.6 V25 M38.8,4.6 V25" stroke="{ROPE}" stroke-width="0.6"/>'
            f'<path d="M33.2,4.6 a2.8,2.8 0 0 1 5.6,0" fill="none" stroke="{ROPE}" stroke-width="0.6"/>'
            + wheel(36, 4.6, 2.5, fill="#c9ced4")
            + f'<path d="M38.8,8 h14 l-3,4 l3,4 h-14 Z" fill="{CORAL}"/>'
            f'<path d="M31.5,25.5 h9" stroke-width="0.9"/>'
            + arrow(29, 15, 29, 24) + arrow(57, 17, 57, 8)
            + f'<text x="20" y="29.5" font-family="{FONT}" font-size="3.9" font-weight="700" stroke="none" fill="{INK}">pull</text>')
    tile("life-flag.svg", body, "A flagpole: the rope runs up to a small wheel at the top and back down; pulling one side down sends the flag up the other.")
    # 2 a crane: the cable runs over the trolley's wheels and round the hook block's wheels; four strands hold the load
    body = (f'<path d="M10,33 V4 h60" stroke-width="1.4" fill="none"/><path d="M10,4 l8,-3 M10,4 l8,6" stroke-width="0.6"/>'
            f'<rect x="45" y="1.5" width="14" height="5" rx="1" fill="{SUN}"/>'
            + wheel(48.5, 4, 1.6, fill="#ffffff") + wheel(55.5, 4, 1.6, fill="#ffffff")
            + "".join(f'<path d="M{47 + 3 * k + (0 if k < 2 else 1)},6 V16" stroke-width="0.45"/>' for k in range(4))
            + f'<rect x="45" y="15" width="14" height="5" rx="1" fill="{SUN}"/>'
            + wheel(48.5, 17.5, 1.6, fill="#ffffff") + wheel(55.5, 17.5, 1.6, fill="#ffffff")
            + f'<path d="M52,20 v2.5 q0,2.5 -2,2.5 q-1.6,0 -1.6,-1.6" fill="none" stroke-width="0.9"/>'
            f'<path d="M50.5,24.5 L42,28.5 M50.5,24.5 L62,28.5" stroke-width="0.45"/>'
            f'<rect x="41" y="28.5" width="22" height="4" fill="#c49a64"/>'
            + arrow(68, 30, 68, 22))
    tile("life-crane.svg", body, "A building crane: the cable runs over wheels in the trolley and round wheels in the hook block; four strands share the crate's weight and lift it.")
    # 3 a well: a bucket on a rope over a wheel; pull the free end down, the bucket comes up
    body = (f'<path d="M22,8 L40,2 L58,8 Z" fill="{CORAL}"/><path d="M26,8 V24 M54,8 V24" stroke-width="1.0"/>'
            f'<path d="M37,11 V17 M43,11 V22" stroke="{ROPE}" stroke-width="0.6"/>'
            f'<path d="M37,11 a3,3 0 0 1 6,0" fill="none" stroke="{ROPE}" stroke-width="0.6"/>'
            + wheel(40, 11, 2.7, fill="#c9ced4")
            + f'<path d="M34.5,17 h5 l-0.6,4 h-3.8 Z" fill="{SKY}"/>'
            f'<rect x="22" y="24" width="36" height="9" fill="#c9ced4"/><path d="M22,28.5 h36" stroke-width="0.4"/>'
            + arrow(46, 13, 46, 21) + arrow(31, 21, 31, 14))
    tile("life-well.svg", body, "An old well: a bucket hangs on a rope over a wheel under a little roof; pulling the other end of the rope down lifts the bucket.")
    # 4 a washing line looped round two wheels: pull the top strand one way, the washing on the bottom strand goes the other
    body = (f'<rect x="2" y="4" width="16" height="24" fill="#e6dccb"/><rect x="62" y="4" width="16" height="24" fill="#e6dccb"/>'
            f'<rect x="5" y="8" width="10" height="12" fill="#ffffff"/><rect x="65" y="8" width="10" height="12" fill="#ffffff"/>'
            + wheel(20, 12, 1.8, fill="#c9ced4") + wheel(60, 12, 1.8, fill="#c9ced4")
            + f'<path d="M20,10.2 H60 M20,13.8 H60" stroke-width="0.45"/>'
            f'<path d="M28,13.8 h7 v8 h-7 Z" fill="{SKY}"/><path d="M42,13.8 h6 l1,6 h-8 Z" fill="{SUN}"/>'
            + arrow(34, 7, 24, 7) + arrow(40, 25, 50, 25)
            + f'<text x="36" y="8.2" font-family="{FONT}" font-size="3.9" font-weight="700" stroke="none" fill="{INK}">pull</text>')
    tile("life-line.svg", body, "A washing line looped round two wheels between two windows: pulling the top strand one way moves the washing on the bottom strand the other way.")


# page 12 activity (d12-5, HUMAN_DIRECTIVES 12, design/PAGE12_ROTATION.md week 5 = S "spot the differences"): the
# building's courtyard under Signora Rosa's balcony. A rope runs over one wheel on an arm under the balcony: Rosa pulls
# her end down and the bucket goes up (the wheel changes the pull's direction). Teo watches, Coil is near. Five changes
# in the right-hand copy (props, positions and scenery only; nobody's fixed traits change).
SD_CHANGES = [("rope", (47, 77), 7, "the loose end of the rope lies on the ground"),
              ("load", (30, 50), 6, "the bucket is empty"),
              ("coil", (13, 27), 5, "Coil has moved up to the window sill"),
              ("flower", (79, 4), 5, "the flower in the pot on the balcony is gone"),
              ("window", (14, 18), 7, "the window has a curtain")]


def sd_scene(p, on):
    GY = 82.0                                               # the courtyard floor
    o = [f'<rect x="0" y="0" width="89" height="{GY}" fill="#f3ead9" stroke="none"/>',
         f'<path d="M0,{GY} H89" stroke="{INK}" stroke-width="0.8"/>']
    o += [f'<path d="M{x},{GY} l-3,4.5" stroke="{INK}" stroke-width="0.45"/>' for x in range(10, 89, 14)]   # paving
    # the window, left
    o.append(f'<rect x="4" y="8" width="20" height="20" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
             f'<path d="M14,8 V28 M4,18 H24" stroke="{INK}" stroke-width="0.6"/>'
             f'<rect x="2.5" y="28" width="23" height="2.2" fill="#d9cdb8" stroke="{INK}" stroke-width="0.6"/>')
    if "window" in on:                                      # a curtain drawn across the left half
        o.append(f'<path d="M4.4,8.4 H13.6 Q10,18 12.5,27.6 H4.4 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.6"/>')
    # Signora Rosa's balcony, top right, and the flower pot on its railing
    o.append(balcony(46, 10, 40))
    o.append(f'<path d="M76,5 h6 l-0.8,5 h-4.4 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
    if "flower" not in on:
        o.append(f'<path d="M79,5 V1.8" stroke="{INK}" stroke-width="0.5"/>'
                 f'<circle cx="79" cy="1.6" r="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>')
    # the wheel on its arm under the balcony; the bucket rope (left side) and Rosa's rope (right side)
    hx, hy = rosa_hand(56, GY, 56, "l")
    o.append(bracket(48, 23, 34, 28) + wheel(34, 28, 4.0))
    if "load" not in on:                                    # three apples in the bucket
        o += [f'<circle cx="{x}" cy="{y}" r="2.1" fill="{LEAF}" stroke="{INK}" stroke-width="0.5"/>'
              for x, y in ((27, 52.4), (30.4, 51.2), (33.6, 52.4))]
    o.append(rope([(30, 28), (30, 46.5)]) + f'<path d="M24.6,53 Q30,44 35.4,53" fill="none" stroke="{INK}" stroke-width="0.7"/>'
             f'<path d="M24,53 h12 l-1.6,10 h-8.8 Z" fill="{SKY}" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>')
    o.append(rope([(38, 28), (hx, hy - 1)]))
    if "rope" in on:                                        # the loose end runs down and lies on the floor
        o.append(rope([(hx, hy + 1), (hx - 0.6, GY - 1.2), (hx + 7, GY - 0.8), (hx + 4, GY - 3)]))
    else:
        o.append(rope([(hx, hy + 1), (hx - 0.5, hy + 16)]))
    # pull down, up it goes
    o.append(f'<path d="M19,62 V49 M16.6,52 L19,48.6 L21.4,52" fill="none" stroke="{INK}" stroke-width="0.8" '
             f'stroke-linecap="round" stroke-linejoin="round"/>')
    p.raw("".join(o))
    p.char("rosa", "talk", "l", x=56, base=GY + 1, h=56)
    p.char("teo", "point", "l", x=78, base=GY + 2, h=42)
    if "coil" in on:
        p.coil("idle", x=13, base=28.2, h=6)
    else:
        p.coil("idle", x=10, base=GY + 0.5, h=6)


def activity():
    import activities as A
    A.spot_differences(F("activity.svg"), sd_scene, SD_CHANGES, h=110,
                       title="Spot the 5 differences in the courtyard: Signora Rosa pulls the rope down over the wheel "
                             "and the bucket goes up; Teo and Coil watch")


def whos_who():
    """page 2 (HUMAN_DIRECTIVES 12): one face + name + role for every character drawn in the comic story"""
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])
    whoswho(cast, F("whoswho.svg"))


# cover facts strip: icons from the asset library + short facts (11 pt)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-difficulty-2"], "medium"),
             (["icon-clock"], "45 min (6–8) · 55 min (9–12)"), (["icon-print-hours"], "print: about 1.5 h, 50 g"),
             (["arc-1"], "builds on adventures 1 and 2"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=36, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, t) in enumerate(cells):
        r, c = divmod(i, 2)
        x, y = 3 + c * 92, 2 + r * 11.5
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 9, y, 9)
        p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="3.9" '
              f'font-weight="600" fill="{INK}">{t}</text>')
    pg.save(F("facts.svg"))


def mapstamp():
    """map page: a worked example (a bottle held by two strings and a little wheel) and a practise circle"""
    body = (f'<circle cx="22" cy="17" r="15" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            f'<path d="M12,6 h20" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>'
            + rope([(17, 6), (17, 15)], w=0.7, col=INK) + rope([(27, 6), (27, 15)], w=0.7, col=INK)
            + f'<path d="M17,15 a5,5 0 0 0 10,0" fill="none" stroke="{INK}" stroke-width="0.7"/>' + wheel(22, 15, 3.0)
            + f'<path d="M22,18 v2" stroke="{INK}" stroke-width="0.7"/>'
            f'<path d="M19.5,20 h5 v2 l2,2 v6 h-9 v-6 l2,-2 Z" fill="#c9ced4" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
            f'<circle cx="68" cy="17" r="15" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            f'<text x="22" y="39" text-anchor="middle" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">Example</text>'
            f'<text x="68" y="39" text-anchor="middle" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">Practise here</text>')
    t = "Stamp example: a bottle held by two strings with a little wheel, drawn in a circle; an empty circle to practise in."
    open(F("mapstamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 41" width="90mm" height="41mm" '
                                       f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


facts()
mapstamp()
kit()
tiles()
activity()
whos_who()
print("comic pages written")

tail_lint()
import alt_text  # noqa: E402
alt_text.apply(HERE)
