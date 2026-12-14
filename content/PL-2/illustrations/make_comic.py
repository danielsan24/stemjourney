#!/usr/bin/env python3
"""PL-2 comic script (14-page booklet: tools/booklet_format.py PL-2; guide design/COMIC_HOWTO.md; bubble helpers say(),
sa() and the tail lint from content/PL-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 activity (S: spot the
differences, morning and afternoon roof). The sun clock is the CAD render of make_comic_figs.py (no shadow, no dot on
it); shadows and dots are drawn flat here.

Held on every roof panel (script.md): the club works on the flat middle of the roof terrace, far from the railing;
Signora Ines is under the awning beside her folding chair, within arm's reach (the library has no sitting pose: she
stands by the chair). The railing is chest-high with a fine mesh; nobody climbs or leans on it; nobody is near the
chimney pot. Nobody looks up at the sun: the sun is never drawn in a story panel; every eye-line is down at the paper or
the tiles. Sun hats on the three children and Signora Ines on the roof; a water bottle on the chair. Teo's Looker is not
drawn (tucked in his shirt). The printer appears only in the Hum Room, the children at the door. Before page 11 no
picture shows the row of dots, a ringed shortest dot or a clock beside a short shadow: clocks are shown face-on only as
guess cards, or turned away (Rosa's watch, the kitchen clock), or in Mira's plan with no shadow.
Words drawn in the art go through comic.l10n_art (ART).

Run: .venv/bin/python content/PL-2/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402
import comic as _comic  # noqa: E402


def ART(key, src):
    """words drawn into the comic art go through comic.l10n_art (tools/l10n.py); the English build keeps src"""
    f = getattr(_comic, "l10n_art", None)
    return f(key, src) if f else src


F = lambda n: os.path.join(HERE, n)
SKYC, FLOOR, FLOOR_D = "#dff0fb", "#e3d3bd", "#cdb99d"
WOOD, WOOD_D = "#c99a63", "#9c7244"
BRICK, CLAY = "#b5653f", "#d4774a"
AWN, AWN2 = "#2f6fb0", "#ffffff"
SHADE = "#b9b2a6"
SHADOWC = "#8d8a84"
SKIN = "#e9b98f"
HAT, HAT_D = "#f1d48a", "#c9a64e"
TXT = 4.6


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def img_at(p, name, cx, bottom, w):
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, w=ww)
    return (cx - ww / 2, bottom - hh, ww, hh)


def hand_at(x, base, h, pose):
    """where a character's hand is in the asset symbol (measured on the contact sheet, as in CH-2), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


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


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(28, 32, 36, 40, 44), below=None, low=4.0):
    """a bubble beside the speaker's face: if x / y are not given, the position (and width) is searched so that the
    bubble is inside the panel, covers no face, overlaps no bubble, caption or `avoid` rect (x0, y0, x1, y1), sits
    below the panel's earlier bubbles (reading order) and its tail ends at the mouth (<= TAIL_MAX face radii) without
    passing under another bubble."""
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
                over = 14.0 if abs(cx - mx) < ww / 2 + 2 else 0.0      # straight above the head: the tail lands on the hair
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
    if low < 16.0:      # second pass: a bubble may sit beside the face a little below the mouth (the tail lint is unchanged)
        return say(p, who, text, avoid=avoid, widths=widths, below=below, low=low + 6.0)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


def sa(p, who, text, side, w, dy=0.0, dx=0.0):
    """a bubble BESIDE the speaker's face (side 'l' or 'r'), its lower part level with the mouth, so the tail runs
    sideways to the mouth (pattern of content/FL-1); clamped inside the panel"""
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
    return say(p, who, text, x, y, w=w)


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")



# ================================================================ the roof terrace
def rails(p):
    return 0.26 * p.h, 0.40 * p.h


def terrace(p, awning=None, chimney=None, line=None, rail_shadow=False, floor=None):
    """the roof terrace in sun: sky, the railing far behind (a fine mesh), the tiled floor; awning = (x0, x1) of the
    awning's front edge with its shade on the floor; chimney = (x, scale); line = (x0, y0, x1, y1) the old noon line"""
    w, h = p.w, p.h
    RAIL_TOP, RAIL_BOT = rails(p)
    floor = RAIL_BOT if floor is None else floor
    p.tint(SKYC)
    o = [f'<rect x="0" y="{floor:.2f}" width="{w:.2f}" height="{h - floor:.2f}" fill="{FLOOR}"/>']
    for i in range(1, 7):
        yy = floor + (h - floor) * (i / 7) ** 1.3
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.35"/>')
    for i in range(-6, 10):
        x0 = w / 2 + i * 14
        o.append(f'<path d="M{x0 * 0.6 + w * 0.2:.2f},{floor:.2f} L{x0 + (x0 - w / 2) * 0.8:.2f},{h:.2f}" stroke="{FLOOR_D}" stroke-width="0.3"/>')
    o.append(f'<rect x="0" y="{RAIL_TOP:.2f}" width="{w:.2f}" height="{RAIL_BOT - RAIL_TOP:.2f}" fill="#ffffff" fill-opacity="0.35"/>')
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="#c4ccd4" stroke-width="0.25"/>' for x in [i * 1.6 for i in range(int(w / 1.6) + 1)]]
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="{INK}" stroke-width="0.7"/>' for x in [6 + i * 22 for i in range(int(w / 22) + 1)]]
    o.append(f'<path d="M0,{RAIL_TOP:.2f} H{w:.2f}" stroke="{INK}" stroke-width="1.2"/><path d="M0,{RAIL_BOT - 1:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    if rail_shadow:
        for i in range(12):
            x = -10 + i * 9
            o.append(f'<path d="M{x:.2f},{floor + 2:.2f} L{x + 14:.2f},{h:.2f}" stroke="{SHADOWC}" stroke-width="1.4" stroke-opacity="0.45"/>')
    p.raw("".join(o))
    if chimney:
        p.raw(chimney_svg(chimney[0], floor + 1.5, chimney[1]))
    if line:
        p.raw(noon_line(*line))
    if awning:
        p.raw(awning_svg(*awning, top=0.0, h=p.h))


def noon_line(x0, y0, x1, y1, w=2.0):
    return (f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{INK}" stroke-width="{w + 0.7:.2f}" stroke-linecap="butt"/>'
            f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="#ffffff" stroke-width="{w:.2f}" stroke-linecap="butt"/>')


def chimney_svg(x, base, s=1.0):
    """the chimney pot: a short round clay pot on a low brick stack (at the far side of the terrace)"""
    o = f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
    o += f'<rect x="-7" y="-12" width="14" height="12" fill="{BRICK}" stroke="{INK}" stroke-width="0.5"/>'
    o += "".join(f'<path d="M-7,{-12 + k * 3:.2f} H7" stroke="#8e4b2d" stroke-width="0.3"/>' for k in range(1, 4))
    o += f'<path d="M-4,-12 L-3.2,-20 L3.2,-20 L4,-12 Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.5"/>'
    o += f'<ellipse cx="0" cy="-20" rx="3.4" ry="1" fill="#7a3b22" stroke="{INK}" stroke-width="0.4"/>'
    return o + "</g>"


def awning_svg(x0, x1, top=0.0, h=129.0):
    """the striped awning's front edge at the top of the panel, between x0 and x1"""
    o = ""
    n = max(2, int((x1 - x0) / 6))
    for i in range(n):
        xa = x0 + (x1 - x0) * i / n
        xb = x0 + (x1 - x0) * (i + 1) / n
        o += f'<path d="M{xa:.2f},{top:.2f} L{xb:.2f},{top:.2f} L{xb:.2f},{top + 9:.2f} Q{(xa + xb) / 2:.2f},{top + 12:.2f} {xa:.2f},{top + 9:.2f} Z" fill="{AWN if i % 2 == 0 else AWN2}" stroke="{INK}" stroke-width="0.45"/>'
    return o


def shade(x0, x1, y0, y1):
    return f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y0:.2f} L{x1 + 8:.2f},{y1:.2f} L{x0 - 8:.2f},{y1:.2f} Z" fill="{SHADE}" fill-opacity="0.55"/>'


def chair(x, base, s=1.0, bottle=True):
    """Signora Ines's folding chair (seen from the side) with a water bottle on the seat"""
    o = f'<g transform="translate({x:.2f},{base:.2f}) scale({s})" stroke="{INK}" stroke-linejoin="round">'
    o += f'<path d="M-7,0 L5,-14 M7,0 L-5,-14" stroke="{WOOD_D}" stroke-width="1.3"/>'
    o += f'<rect x="-7" y="-16" width="14" height="2.6" rx="0.6" fill="{SKY}" stroke-width="0.4"/>'
    o += f'<path d="M5,-14 L7,-30" stroke="{WOOD_D}" stroke-width="1.2"/><rect x="5" y="-30" width="3" height="13" rx="0.6" fill="{SKY}" stroke-width="0.4" transform="rotate(8 6 -24)"/>'
    if bottle:
        o += f'<rect x="-5" y="-23" width="3.4" height="7" rx="0.8" fill="#bfe3f2" stroke-width="0.35"/><rect x="-4.4" y="-24.5" width="2.2" height="1.6" fill="{SKY}" stroke-width="0.3"/>'
    return o + "</g>"


def hat(p, who, k=1.0):
    """a straw sun hat on the character's head (from the face circle of the last p.char of `who`)"""
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["faces"][0]
    if len(c["faces"]) > 1:      # Teo's hair circle is higher: sit the hat on it
        hx, hy, hr = c["faces"][1]
        top = min(fy - fr, hy - hr * 0.6)
    else:
        top = fy - fr
    by = top + fr * 0.55 * k
    o = (f'<ellipse cx="{fx:.2f}" cy="{by:.2f}" rx="{fr * 1.45 * k:.2f}" ry="{fr * 0.28 * k:.2f}" fill="{HAT}" stroke="{INK}" stroke-width="{max(0.3, fr * 0.06):.2f}"/>'
         f'<path d="M{fx - fr * 0.78 * k:.2f},{by:.2f} Q{fx - fr * 0.8 * k:.2f},{top - fr * 0.35 * k:.2f} {fx:.2f},{top - fr * 0.38 * k:.2f} Q{fx + fr * 0.8 * k:.2f},{top - fr * 0.35 * k:.2f} {fx + fr * 0.78 * k:.2f},{by:.2f} Z" fill="{HAT}" stroke="{INK}" stroke-width="{max(0.3, fr * 0.06):.2f}"/>'
         f'<path d="M{fx - fr * 0.76 * k:.2f},{by - fr * 0.12:.2f} Q{fx:.2f},{by - fr * 0.3:.2f} {fx + fr * 0.76 * k:.2f},{by - fr * 0.12:.2f}" fill="none" stroke="{CORAL}" stroke-width="{fr * 0.14:.2f}"/>')
    p.raw(o)
    # the hat is part of the head: no bubble may cover it
    c["faces"].append((fx, top, fr * 0.9))


def kid(p, who, pose, face, x, base, h, hat_on=True):
    p.char(who, pose, face, x=x, base=base, h=h)
    if hat_on:
        hat(p, who)


def sheet(x, y, w, d, slant=0.25):
    """a sheet of paper lying on the tiles, seen from a little above (a parallelogram), tape at its corners"""
    pts = [(x, y + d), (x + w, y + d), (x + w - w * slant * 0.2, y), (x + w * slant * 0.2, y)]
    o = f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    for a, b in pts:
        o += f'<rect x="{a - 1.4:.2f}" y="{b - 0.9:.2f}" width="2.8" height="1.8" fill="#f6edc8" stroke="{INK}" stroke-width="0.2" transform="rotate(30 {a:.2f} {b:.2f})"/>'
    return o


def sunclock(p, cx, bottom, w, paper=True):
    """the CAD render of the sun clock (stand, stick, cap; on its taped sheet if paper)"""
    return img_at(p, "cad-sunclock.svg" if paper else "cad-sunclock-bare.svg", cx, bottom, w)


def box_geo(b):
    return b[0], b[1], b[2], b[3]


def foot_of(b):
    """the stick's foot point in a cad-sunclock placement (measured on the render: x 0.533, y 0.80 of its box)"""
    x, y, w, h = b
    return x + w * 0.535, y + h * 0.84


def cap_shadow(x, y, rx=3.2, ry=1.3, line_from=None):
    o = ""
    if line_from:
        o += f'<path d="M{line_from[0]:.2f},{line_from[1]:.2f} L{x:.2f},{y:.2f}" stroke="{SHADOWC}" stroke-width="0.9" stroke-opacity="0.85"/>'
    return o + f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{SHADOWC}" fill-opacity="0.85"/>'


def dotp(x, y, r=0.7, ring=False):
    o = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{INK}"/>'
    if ring:
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 3.2:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.5"/>'
    return o


def clockface(cx, cy, r, hour=None, minute=0):
    o = f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="{max(0.25, r * 0.12):.2f}"/>'
    if hour is not None:
        am = math.radians(minute * 6 - 90)
        ah = math.radians((hour % 12 + minute / 60) * 30 - 90)
        o += (f'<path d="M{cx:.2f},{cy:.2f} l{r * 0.8 * math.cos(am):.2f},{r * 0.8 * math.sin(am):.2f}" stroke="{SKY}" stroke-width="{max(0.2, r * 0.12):.2f}" stroke-linecap="round"/>'
              f'<path d="M{cx:.2f},{cy:.2f} l{r * 0.5 * math.cos(ah):.2f},{r * 0.5 * math.sin(ah):.2f}" stroke="{CORAL}" stroke-width="{max(0.3, r * 0.2):.2f}" stroke-linecap="round"/>')
    return o


def clock_back(cx, cy, r):
    """a clock turned away: its plain back, a hook, no face"""
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{r * 0.45:.2f}" ry="{r:.2f}" fill="#d9dde2" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M{cx:.2f},{cy - r:.2f} v-2" stroke="{INK}" stroke-width="0.5"/>')


def card_held(x, y, w, kind):
    """a guess card held up: the same clock face as the page-6 cards (make_figs.card_art), no words"""
    import make_figs as M
    h = w * 0.86
    s = w / 24.0
    return (f'<g><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>'
            + f'<g transform="translate({x + w / 2:.2f},{y + h / 2:.2f}) scale({s * 0.95:.3f})">{M.card_art(0, 0, kind, 1.0)}</g></g>')


def logbook(x, y, w, h, star=False, rot=-4, inner=""):
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="-1" y="-1" width="{w + 2:.2f}" height="{h + 2:.2f}" rx="1" fill="{SUN}" stroke="{INK}" stroke-width="0.45"/>'
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
    if not inner:
        o += "".join(f'<path d="M1.5,{3.5 + i * 2.4:.2f} h{w - 3:.2f}" stroke="#b7bec6" stroke-width="0.3"/>' for i in range(int((h - 4) / 2.4)))
    o += inner
    if star:
        r = min(w, h) * 0.16
        pts = [(w * 0.18 + (r if k % 2 == 0 else r * 0.42) * math.sin(math.pi * k / 5), h * 0.2 - (r if k % 2 == 0 else r * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
        o += f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
    return o + "</g>"


def pencil2(x, y, ang=-50, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="3" y="-0.9" width="11" height="1.8" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/>'
            f'<path d="M3,-0.9 L0,0 L3,0.9 Z" fill="#f3dcb5" stroke="{INK}" stroke-width="0.25"/><rect x="14" y="-0.9" width="1.8" height="1.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/></g>')


def paint_pot(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-3,0 L-2.4,5 L2.4,5 L3,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<ellipse cx="0" cy="0" rx="3" ry="0.9" fill="#f3d23a" stroke="{INK}" stroke-width="0.35"/><path d="M-3,0 Q0,-4 3,0" fill="none" stroke="{INK}" stroke-width="0.3"/></g>')


def brush(x, y, ang=40, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-0.6" width="9" height="1.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.25"/>'
            f'<path d="M9,-1 L12.5,-0.7 L12.5,0.7 L9,1 Z" fill="#f3d23a" stroke="{INK}" stroke-width="0.25"/></g>')


def watch_band(x, y):
    """a wristwatch seen from its back on a wrist (its face turned away from the reader)"""
    return (f'<rect x="{x - 2.4:.2f}" y="{y - 1.2:.2f}" width="4.8" height="2.4" rx="0.6" fill="#6b4f3a" stroke="{INK}" stroke-width="0.3"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.5" fill="#c8ccd1" stroke="{INK}" stroke-width="0.3"/>')


def scraps(x, y):
    o = ""
    for i, (dx, dy, r) in enumerate(((0, 0, -8), (5, -2, 6), (10, 1, -3))):
        o += (f'<g transform="rotate({r} {x + dx:.2f} {y + dy:.2f})"><rect x="{x + dx:.2f}" y="{y + dy:.2f}" width="7" height="5" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
              + "".join(f'<circle cx="{x + dx + 1.5 + k * 1.6:.2f}" cy="{y + dy + 3.6 - k * 0.6:.2f}" r="0.35" fill="{INK}"/>' for k in range(3)) + "</g>")
    return o


TY = 100.0


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
H = 129.0
p = pg.panel(0).alt("The roof terrace in late-morning sun. An old white line is painted across the tiles in the middle, far from "
                    "the railing. At the far side the chimney pot, a short clay pot on a low brick stack, nobody near it. Signora "
                    "Rosa, in a sun hat, holds a paint pot and a brush and frowns down at the line. Signora Ines stands under the "
                    "striped awning beside her folding chair. Everyone looks down at the tiles; the sun is out of the picture.")
terrace(p, awning=(0, 30), chimney=(74, 1.0), line=(14, 112, 86, 92))
p.raw(shade(0, 30, rails(p)[1], 128) + chair(20, 112, 0.9))
kid(p, "ines", "stand", "r", 10, 122, 70)
kid(p, "rosa", "talk", "l", 58, 128, 78)
hx, hy = hand_at(58, 128, 78, "talk-l")
p.raw(paint_pot(hx - 2, hy + 1) + brush(hx + 14, hy + 2, ang=120))
p.caption("An old white line crosses the roof terrace: Signora Rosa's noon line.", w=44, x=44, y=2.5)
say(p, "rosa", "I'll paint it over!")

p = pg.panel(1).alt("Close-up of Signora Rosa in her sun hat, tapping the wristwatch on her other wrist; its face is turned away "
                    "from the reader. Behind her, small, Mira and Pia in sun hats look down at the white line on the tiles.")
terrace(p, line=(0, 118, 50, 108))
kid(p, "mira", "think", "r", 14, 112, 40)
kid(p, "pia", "stand", "r", 30, 114, 38)
kid(p, "rosa", "talk", "l", 64, 168, 130)
hx, hy = hand_at(64, 168, 130, "talk-l")
p.raw(watch_band(hx + 4, hy + 6))
sa(p, "rosa", "Yesterday the chimney's shadow touched it.", "l", 30, dy=-26, dx=4)
say(p, "rosa", "My watch said ten past one!")

p = pg.panel(2).alt("Teo sits in the awning's shade with a stack of paper scraps, each with a few pencil dots. Coil the snail sits "
                    "on the tiles right in the striped shadow of the railing, antennae in a question mark. Signora Ines stands by "
                    "her folding chair beside Teo. Teo looks down at Coil.")
terrace(p, awning=(0, 60), rail_shadow=True)
p.raw(shade(0, 60, rails(p)[1], 128) + chair(50, 118, 0.9))
_fl, _H = rails(p)[1], p.h
_t = (120 - _fl - 2) / (_H - _fl - 2)
_x0 = 80 - 14 * _t - 8  # one railing-shadow stripe, drawn wide, with Coil inside it and Teo's pencil dots along its edge (judge D r1)
p.raw(f'<path d="M{_x0:.2f},{_fl + 2:.2f} L{_x0 + 14:.2f},{_fl + 2:.2f} L{_x0 + 28:.2f},{_H:.2f} L{_x0 + 14:.2f},{_H:.2f} Z" fill="{SHADOWC}" fill-opacity="0.8"/>'
      + "".join(f'<circle cx="{_x0 + 14 + 14 * k / 8 - 0.6:.2f}" cy="{_fl + 2 + (_H - _fl - 2) * k / 8:.2f}" r="1.0" fill="{INK}"/>' for k in range(1, 8)))
kid(p, "ines", "stand", "r", 64, 124, 76)
kid(p, "teo", "write", "r", 22, 126, 58)
hx, hy = hand_at(22, 126, 58, "write")
p.raw(scraps(hx - 6, hy - 2))
p.coil("question", x=80, base=120, h=9, face="l")
p.caption("Teo dotted the railing's shadow all morning. Coil the snail sits in the shadow.", w=52, x=2, y=14)

p = pg.panel(3).alt("Mira, Teo and Pia in sun hats crouch at the white noon line and look down at the chimney pot's round shadow "
                    "on the tiles, a hand's width short of the line. Signora Ines stands behind them under the awning. The "
                    "caption is the Explorer's Question.")
terrace(p, awning=(60, 89), chimney=(80, 0.8), line=(0, 120, 89, 106))
p.raw(shade(60, 89, rails(p)[1], 128) + cap_shadow(46, 107, 5, 1.8))
kid(p, "ines", "stand", "l", 80, 118, 66)
kid(p, "mira", "build", "r", 16, 130, 46)
kid(p, "teo", "build", "l", 62, 132, 46)
kid(p, "pia", "build", "l", 36, 134, 42)
p.caption("Can a stick and its shadow tell us what time it is?", w=46, x=2, y=2.5)
say(p, "mira", "Is the line wrong, or the watch?")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("In the awning's shade. Pia holds a pencil upright on a sheet of paper lying in the sun at the shade's edge; "
                    "the pencil's thin, sharp shadow lies across the paper. Mira holds her Logbook open; Teo points at the shadow's "
                    "sharp edge. Signora Ines stands by her chair beside them.")
terrace(p, awning=(0, 89))
p.raw(shade(0, 48, rails(p)[1], 128))
p.raw(sheet(44, 108, 30, 10) + f'<path d="M58,113 L76,108" stroke="{SHADOWC}" stroke-width="0.9"/>')
kid(p, "ines", "stand", "r", 8, 120, 70)
kid(p, "mira", "write", "r", 26, 132, 50)
kid(p, "teo", "point", "l", 82, 130, 52)
kid(p, "pia", "build", "l", 64, 134, 44)
p.raw(f'<path d="M58,113 L58,98" stroke="{SUN}" stroke-width="1.2" stroke-linecap="round"/><path d="M58,98 l-0.6,-1.6 l1.2,0 Z" fill="#f3dcb5" stroke="{INK}" stroke-width="0.2"/>')
p.caption("Light goes in straight lines. So the stick blocks it and leaves a sharp shadow.", w=60, x=2, y=14)

p = pg.panel(1).bg("humroom", pan=0.15, zoom=1.0).alt("The Hum Room. Signora Ines stands at the printer; on the printer bed lie the "
                                                     "three printed parts: a round stand, a small round cap and a long flat strip. "
                                                     "Mira, Teo and Pia wait at the door, away from the printer. Pia holds her "
                                                     "sketch pad: a big drawing of a curved dial with an arc and a wedge, crossed "
                                                     "out; under it a small drawing of a round foot, a stick and a cap.")
p.prop("prop-printer", 2, 60, 40)
p.img(F("cad-printed.svg"), 6, 82, w=28)
p.char("ines", "stand", "l", x=40, base=126, h=80)
p.raw(f'<rect x="64" y="34" width="25" height="95" fill="#9c7244" stroke="{INK}" stroke-width="0.5"/><rect x="66" y="36" width="21" height="93" fill="#efe4cf" stroke="{INK}" stroke-width="0.4"/>')
p.char("mira", "stand", "l", x=70, base=128, h=46)
p.char("teo", "stand", "l", x=84, base=128, h=48)
p.char("pia", "talk", "l", x=60, base=130, h=46)
hx, hy = hand_at(60, 130, 46, "talk-l")
pad = (f'<g transform="translate({hx - 16:.2f},{hy - 14:.2f})"><rect x="0" y="0" width="15" height="19" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
       f'<path d="M2,8 A6,6 0 0 1 13,8" fill="none" stroke="{INK}" stroke-width="0.4"/><path d="M7.5,8 L3,3 M7.5,8 L12,3" stroke="{INK}" stroke-width="0.35"/>'
       f'<path d="M2,1.5 L13,9.5 M13,1.5 L2,9.5" stroke="{CORAL}" stroke-width="0.6"/>'
       f'<ellipse cx="7.5" cy="17" rx="3" ry="0.8" fill="none" stroke="{INK}" stroke-width="0.35"/><path d="M7.5,17 V11.6" stroke="{INK}" stroke-width="0.35"/><rect x="6" y="11" width="3" height="0.8" fill="none" stroke="{INK}" stroke-width="0.3"/></g>')
p.raw(pad)
p.caption("Pia draws a sun clock, then rubs some parts out. Signora Ines prints the rest.", w=44, x=44, y=2.5)
say(p, "pia", "What does it really need?")

p = pg.panel(2).alt("The kitchen of Mira's flat. Mira points at the wall clock, which is turned so its face is away from the "
                    "reader; with her other hand she writes in her yellow Logbook. Pia and Teo sit at the table. No shadow in the "
                    "picture.")
p.tint("#f4ead8")
p.raw(f'<rect x="0" y="0" width="89" height="112" fill="#eef3e6"/><rect x="0" y="112" width="89" height="17" fill="#d8c3a2"/>'
      f'<rect x="56" y="12" width="26" height="22" fill="#cfe6f5" stroke="{INK}" stroke-width="0.6"/><path d="M69,12 V34 M56,23 H82" stroke="{INK}" stroke-width="0.4"/>'
      + clock_back(9, 96, 6))
p.char("pia", "stand", "r", x=60, base=118, h=46)
p.char("teo", "stand", "l", x=80, base=118, h=48)
p.raw(f'<rect x="46" y="98" width="43" height="4" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/><rect x="50" y="102" width="3" height="27" fill="{WOOD_D}"/><rect x="84" y="102" width="3" height="27" fill="{WOOD_D}"/>')
p.char("mira", "point", "l", x=34, base=132, h=62)
p.caption("Mira, at home.", w=24, x=2, y=2.5)
say(p, "mira", "Our kitchen clock was moved in March.")
say(p, "mira", "Let's write that down.")

p = pg.panel(3).alt("Back on the roof terrace, in the flat middle, far from the railing. Mira holds up her Logbook, open at a row "
                    "of ten small clock faces from 11:00 to 15:30, with no shadows drawn. A sheet of paper is taped on the tiles; "
                    "Coil sits on its corner. Signora Ines stands by her chair under the awning.")
terrace(p, awning=(54, 89))
p.raw(shade(54, 89, rails(p)[1], 128) + chair(80, 112, 0.9))
p.raw(sheet(20, 112, 34, 12))
p.coil("idle", x=50, base=124, h=6)
kid(p, "ines", "stand", "l", 70, 120, 70)
kid(p, "mira", "point", "r", 16, 132, 60)
hx, hy = hand_at(16, 132, 60, "point-r")
faces = "".join(clockface(2.6 + 3.2 * (i % 5), 3.0 + 4.4 * (i // 5), 1.4, 11 + (i // 2), 30 * (i % 2)) for i in range(10))
p.raw(logbook(hx - 1, hy - 10, 17, 10, rot=0, inner=faces))
say(p, "mira", "One stick. A dot every half hour.", 34, 30, w=32)
say(p, "mira", "Change nothing else.", 42, 52, w=28)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=178, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Late morning on the roof terrace: the sun clock stands built on its taped sheet on the tiles; no dots. Pia "
                    "reaches for a pencil; Teo holds his fist out and her hand stops. Teo holds the 2 o'clock card. Signora Ines "
                    "smiles by her chair under the awning. All eyes on the cards.")
H = p.h
terrace(p, awning=(60, 89))
p.raw(shade(60, 89, rails(p)[1], H) + chair(82, H - 14, 0.7))
kid(p, "ines", "stand", "l", 82, H - 16, 44)
b = sunclock(p, 52, H - 4, 26)
kid(p, "pia", "build", "l", 72, H + 22, 32)
kid(p, "teo", "point", "r", 14, H + 12, 62)
hx, hy = hand_at(14, H + 12, 62, "point-r")
p.raw(card_held(hx - 4, hy - 15, 13, "c"))
say(p, "teo", "Guess first! This is the last guess card!", 42, 34, w=40)
say(p, "teo", "My guess: 2 o'clock. Tiles feel hottest then.", 54, 62, w=32)

p = pg.panel(1).alt("Mira holds up the 12 o'clock card, very sure, her Logbook under her arm. Signora Ines stands behind her under "
                    "the awning.")
terrace(p, awning=(0, 30))
p.raw(shade(0, 30, rails(p)[1], H))
kid(p, "ines", "stand", "r", 14, H - 6, 50)
kid(p, "mira", "point", "r", 44, H + 4, 60)
hx, hy = hand_at(44, H + 4, 60, "point-r")
p.raw(card_held(hx - 6, hy - 16, 16, "a") + logbook(30, H - 30, 10, 8))
say(p, "mira", "My guess: 12 o'clock.", avoid=[(hx - 7, hy - 17, hx + 11, hy + 1)])
say(p, "mira", "Twelve is the middle of the day.", avoid=[(hx - 7, hy - 17, hx + 11, hy + 1)])

p = pg.panel(2).alt("Pia holds up the 1 o'clock card with one hand and pats her tummy with the other. Signora Ines stands beside "
                    "her.")
terrace(p, awning=(60, 89))
p.raw(shade(60, 89, rails(p)[1], H))
kid(p, "ines", "stand", "l", 80, H - 6, 50)
kid(p, "pia", "point", "r", 34, H + 4, 58)
hx, hy = hand_at(34, H + 4, 58, "point-r")
p.raw(card_held(hx - 6, hy - 16, 16, "b"))
say(p, "pia", "My guess: 1 o'clock.", avoid=[(hx - 7, hy - 17, hx + 11, hy + 1)])
say(p, "pia", "We eat lunch at one!", avoid=[(hx - 7, hy - 17, hx + 11, hy + 1)])

p = pg.panel(3).alt("Teo turns to the reader, fist out. Behind him Mira and Pia hold up their cards (12 o'clock, 1 o'clock); "
                    "Signora Ines stands by her chair. The sun clock stands behind Teo; its shadow is hidden behind his boots.")
terrace(p, awning=(64, 89))
p.raw(shade(64, 89, rails(p)[1], H))
kid(p, "ines", "stand", "l", 82, H - 16, 46)
sunclock(p, 62, H - 12, 18)
kid(p, "mira", "point", "r", 12, H - 18, 40)
hx, hy = hand_at(12, H - 18, 40, "point-r")
p.raw(card_held(hx - 5, hy - 12, 11, "a"))
kid(p, "pia", "point", "l", 70, H - 10, 36)
hx, hy = hand_at(70, H - 10, 36, "point-l")
p.raw(card_held(hx - 6, hy - 12, 11, "b"))
kid(p, "teo", "point", "r", 38, H + 6, 60)
say(p, "teo", "Your turn. Guess first!")
pg.save(F("comic-3.svg"))
STORY.append(pg)


# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=150, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The roof terrace, the sun clock on its taped sheet. Mira crouches beside the stick, not over it, and has "
                    "ringed the 12:00 dot. Teo, crouched beside her, points at the next dot, 12:30, a little nearer the stick; "
                    "Pia's pencil adds the 13:00 dot nearer still. Signora Ines stands by her chair under the awning.")
H = p.h
terrace(p, awning=(70, 89))
p.raw(shade(70, 89, rails(p)[1], H))
kid(p, "ines", "stand", "l", 82, H - 10, 40)
b = sunclock(p, 46, H - 1, 46)
fx_, fy_ = foot_of(b)
d12, d1230, d13 = (fx_ - 20, fy_ - 7.5), (fx_ - 14, fy_ - 6.2), (fx_ - 8, fy_ - 5.4)
p.raw(dotp(*d12, ring=True) + dotp(*d1230) + dotp(*d13))
kid(p, "teo", "point", "r", 10, H + 8, 44)
kid(p, "mira", "build", "l", 72, H + 6, 34)
kid(p, "pia", "build", "l", 58, H + 8, 32)
p.raw(pencil2(d13[0] + 0.4, d13[1] - 0.2, ang=-35, s=0.8))
say(p, "teo", "12:30 is nearer!")

p = pg.panel(1).alt("Later: Mira sits back on her heels, her Logbook raised and her pencil's rubber ready over her 12 o'clock "
                    "guess. On the sheet the dots come nearer the stick and then go further again; the nearest dot is hidden "
                    "behind Mira's Logbook. Signora Ines leans forward by her chair.")
terrace(p, awning=(64, 89))
p.raw(shade(64, 89, rails(p)[1], H))
kid(p, "ines", "ask", "l", 80, H - 4, 50)
b = sunclock(p, 46, H - 4, 32)
fx_, fy_ = foot_of(b)
for k in range(7):
    t_ = k / 6
    p.raw(dotp(fx_ - 16 + 26 * t_, fy_ - 6.6 + 9 * (t_ - 0.5) ** 2 * 1.8))
kid(p, "mira", "worry", "r", 20, H + 6, 52)
sa(p, "mira", "It's broken! The sun is late!", "r", 30, dy=-22, dx=-2)
say(p, "ines", "Which is wrong: dots or clock?")

p = pg.panel(2).alt("Pia snaps her fingers. Mira opens her Logbook at the page from the kitchen, with a small drawing of the "
                    "kitchen clock and an arrow. Teo looks at it. Signora Ines stands by her chair.")
terrace(p, awning=(0, 26))
p.raw(shade(0, 26, rails(p)[1], H))
kid(p, "ines", "stand", "r", 10, H - 8, 46)
kid(p, "mira", "write", "r", 36, H + 6, 50)
kid(p, "teo", "stand", "l", 78, H + 8, 50)
kid(p, "pia", "cheer", "l", 58, H + 4, 46)
say(p, "pia", "Clocks went forward in spring!")

p = pg.panel(3).alt("Mira writes in her Logbook on a page with a star, Best Wrong Guesses, smiling, without rubbing anything out. "
                    "Teo draws on a sheet: a high Sun over a short shadow and a low Sun over a long shadow. Coil sits on the "
                    "sheet, antennae up in surprise. Signora Ines stands by her chair.")
terrace(p, awning=(64, 89))
p.raw(shade(64, 89, rails(p)[1], H))
kid(p, "ines", "stand", "l", 82, H - 8, 44)
kid(p, "mira", "write", "r", 18, H + 6, 50)
kid(p, "teo", "build", "l", 66, H + 12, 40)
p.raw(sheet(34, H - 16, 28, 13, slant=0.1))
for x0, sy, L in ((40, H - 13, 2.5), (52, H - 9, 8)):
    p.raw(f'<circle cx="{x0 - 3:.2f}" cy="{sy:.2f}" r="1.1" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/>'
          f'<path d="M{x0:.2f},{H - 5:.2f} v-5" stroke="{INK}" stroke-width="0.5"/><path d="M{x0:.2f},{H - 4.6:.2f} h{L:.2f}" stroke="{SHADOWC}" stroke-width="1"/>')
p.coil("surprised", x=58, base=H - 12, h=5, face="l")
say(p, "mira", "Keep it. Evidence!")
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 12 ----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
H = 129.0
p = pg.panel(0).alt("The next day on the roof terrace. Everyone crouches by the white noon line, eyes on the tiles: the chimney "
                    "pot's round shadow now touches the line. Signora Rosa holds her wristwatch out towards Mira, its face towards "
                    "the children and away from the reader. Signora Ines stands beside them. Nobody is near the chimney pot.")
terrace(p, chimney=(82, 0.8), line=(0, 124, 89, 104))
p.raw(cap_shadow(50, 114.0, 6, 2.2, line_from=(82, rails(p)[1] + 1.5)))  # the chimney pot's shadow, its round tip touching the noon line (judge D r1)
kid(p, "ines", "stand", "r", 56, 104, 46)
kid(p, "rosa", "talk", "l", 76, 130, 68)
hx, hy = hand_at(76, 130, 68, "talk-l")
p.raw(watch_band(hx + 2, hy + 2))
kid(p, "mira", "build", "r", 14, 138, 48)
kid(p, "pia", "build", "r", 32, 144, 40)
p.caption("Next day, at ten past one, the shadow touches the noon line.", w=48, x=2, y=2.5)
_shtip = ((44, 109, 57, 118),)  # keep the chimney shadow's tip on the noon line in view (judge D r1)
say(p, "mira", "Our shortest dot was 13:00 too!", avoid=_shtip)
say(p, "pia", "So the noon line is right!", avoid=_shtip)

p = pg.panel(1).alt("Signora Rosa bends down and paints small yellow words beside the white line: sun noon. Teo holds the paint "
                    "pot for her. Coil watches from the tiles. Signora Ines stands by her chair under the awning.")
terrace(p, awning=(0, 26), line=(0, 120, 89, 110))
p.raw(shade(0, 26, rails(p)[1], H) + T(40, 124, ART("sun_noon", "sun noon"), size=5.0, colour="#c89400"))
kid(p, "ines", "stand", "r", 10, 118, 64)
kid(p, "rosa", "stand", "l", 66, 134, 76)
hx, hy = hand_at(66, 134, 76, "build")
p.raw(brush(hx - 10, hy + 2, ang=110))
kid(p, "teo", "build", "r", 18, 142, 44)
hx, hy = hand_at(18, 142, 44, "build")
p.raw(paint_pot(hx + 3, hy - 3))
p.coil("idle", x=82, base=126, h=6, face="l")
say(p, "rosa", "I'll keep my noon line!")

p = pg.panel(2).tint("#f2ead8").alt("The Hum Room. The whole journey map on the wall is full: six arcs, "
                                                     "thirty-six circles and Coil's silver trail joining them. Mira stands on "
                                                     "the floor, her Logbook open at the star page, Best Wrong Guesses, reading "
                                                     "aloud, proud. Teo and Pia laugh and hold up their own wrong-guess cards. "
                                                     "Signora Ines stands and smiles.")
mp = f'<rect x="4" y="16" width="81" height="46" rx="1" fill="#fffdf4" stroke="{INK}" stroke-width="0.6"/>'
k = 0
for arc in range(6):
    for j in range(6):
        cx = 10 + arc * 13.6 + (j % 2) * 4
        cy = 22 + j * 6.6
        mp += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.1" fill="#fff1c2" stroke="{INK}" stroke-width="0.35"/>'
        k += 1
mp += f'<path d="M10,22 ' + " ".join(f"L{10 + a * 13.6 + (j % 2) * 4:.2f},{22 + (j if a % 2 == 0 else 5 - j) * 6.6:.2f}" for a in range(6) for j in range(6)) + f'" fill="none" stroke="#b8c2cc" stroke-width="0.9"/>'
p.raw(mp)
kid(p, "ines", "stand", "l", 80, 128, 78, hat_on=False)
kid(p, "teo", "cheer", "l", 60, 128, 52, hat_on=False)
p.raw(f'<rect x="64" y="78" width="9" height="7" rx="1" fill="#fff8e1" stroke="{INK}" stroke-width="0.35" transform="rotate(8 68 81)"/>')
kid(p, "pia", "cheer", "r", 40, 128, 48, hat_on=False)
p.raw(f'<rect x="28" y="84" width="9" height="7" rx="1" fill="#fff8e1" stroke="{INK}" stroke-width="0.35" transform="rotate(-8 32 88)"/>')
kid(p, "mira", "write", "r", 16, 130, 56, hat_on=False)
p.raw(logbook(10, 92, 14, 10, star=True, rot=-4))
p.caption("Mira reads her wrong guesses. Each taught her something.", w=40, x=2, y=2.5)
say(p, "mira", "Today: 12 o'clock. Wrong!")
say(p, "teo", "Me too!")

p = pg.panel(3).bg("mapwall", pan=0.95, zoom=2.2).alt("Close-up of the journey map: the last circle, 36, with a stick and a row "
                                                       "of dots drawn in it. Coil has reached it and keeps going: the silver "
                                                       "trail curls off the edge of the map towards small side-quest dots nobody "
                                                       "has visited. Teo looks at it from the side.")
p.raw(f'<circle cx="40" cy="52" r="16" fill="#fff1c2" stroke="{INK}" stroke-width="0.7"/>'
      f'<path d="M40,62 v-14" stroke="#a9845a" stroke-width="1.4"/><rect x="37.4" y="46.6" width="5.2" height="1.4" fill="#f6e7c4" stroke="{INK}" stroke-width="0.3"/>'
      + "".join(dotp(28 + k * 4, 58 - 3.0 * math.sin(k / 5 * math.pi)) for k in range(6))
      + f'<path d="M54,56 Q66,66 72,52 T84,40" fill="none" stroke="#c4ccd4" stroke-width="1.6" stroke-dasharray="2 1.4"/>'
      + "".join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.7"/>' for x, y in ((78, 34), (86, 48), (70, 26))))
p.coil("trail", x=66, base=62, h=7)
kid(p, "teo", "point", "r", 10, 136, 50, hat_on=False)
p.caption("Coil goes on to the next dot on the map.", w=50, x=2, y=2.5)
say(p, "teo", "Which dot next?")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The roof terrace in sun, from low down. An old white line is painted across the tiles; the chimney pot's "
                        "round shadow lies a hand's width short of it. Mira, Teo and Pia in sun hats crouch on the tiles beside the "
                        "sun clock on its taped sheet: a round stand, a stick and a round cap, no dots. Signora Ines stands by her "
                        "folding chair under the awning, within reach. Coil sits on the painted line, antennae in a question mark. "
                        "Everyone looks down at the tiles. No clock or watch anywhere; the sun is outside the picture.")
    terrace(p, awning=(140, 182), chimney=(120, 1.2), line=(0, 106, 182, 82))
    p.raw(shade(140, 182, rails(p)[1], 130) + chair(170, 110, 1.0) + cap_shadow(122, 95, 6, 2.0))
    kid(p, "ines", "stand", "l", 156, 118, 76)
    sunclock(p, 62, 122, 44)
    kid(p, "mira", "build", "r", 24, 140, 56)
    kid(p, "teo", "build", "l", 104, 144, 52)
    kid(p, "pia", "build", "l", 128, 146, 48)
    p.coil("question", x=78, base=119, h=8, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def stick_mark(cx, cy, s=1.0, ring=True, n=5):
    """circle 36's drawing: a stick, a curved row of dots, one ringed, a small Sun beside it"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    o += f'<path d="M0,6 v-9" stroke="#a9845a" stroke-width="1.2"/><rect x="-2" y="-4" width="4" height="1.2" fill="#f6e7c4" stroke="{INK}" stroke-width="0.25"/>'
    pts = [(-8 + k * 4, 2 - 3.2 * math.sin(k / (n - 1) * math.pi)) for k in range(n)]
    o += "".join(dotp(x, y, 0.6) for x, y in pts)
    if ring:
        x, y = pts[n // 2]
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.8" fill="none" stroke="{CORAL}" stroke-width="0.45"/>'
    o += f'<circle cx="8" cy="-6" r="1.5" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 35 is marked; Mira holds her pencil "
                                                        "at circle 36, where a stick and a curved row of dots are drawn, one dot "
                                                        "ringed, a small Sun beside it; the dotted trail goes on past circle 36 to "
                                                        "a small side-quest dot. Coil, last as always, on the trail.")
    p.raw(f'<path d="M14,32 Q22,18 34,20" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M34,20 Q46,20 52,32" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, r, done in ((14, 32, 6, True), (34, 20, 8, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(f'<circle cx="53" cy="33" r="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.7"/>')
    p.raw(stick_mark(34, 20.4, 0.62))
    p.coil("trail", x=44, base=26, h=5)
    p.char("mira", "point", "r", x=8, base=52, h=34)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 50.0, 32.0
    body = (f'<circle cx="16" cy="16" r="14" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + stick_mark(16, 16, 1.25) + T(4, 5.0, "36", size=TXT)
            + f'<path d="M30,16 Q36,8 43,13" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="45.5" cy="15.5" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>')
    t = ("Worked example for circle 36: a dashed circle with a stick, five dots in a curve, one ringed, and a small Sun beside it; "
         "Coil's trail is drawn on past the circle to a small side-quest dot.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 16" width="40mm" height="16mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-sundial.svg", f'<rect x="8" y="1" width="24" height="14" fill="#efe4cf"/>'
         + "".join(f'<path d="M20,4 l{8 * math.cos(math.radians(a)):.2f},{8 * math.sin(math.radians(a)):.2f}" stroke-width="0.35"/>' for a in range(20, 170, 25))
         + f'<path d="M20,4 l0,6" stroke-width="1"/><path d="M20,4 l-5,7" stroke="{SHADOWC}" stroke-width="1"/>',
         "A sundial painted on an old wall: lines fan out from a short rod, and the rod's shadow lies on one line.")
    tile("life-floorline.svg", f'<path d="M4,14 L36,14 L30,3 L10,3 Z" fill="#efe4cf"/><path d="M20,3 L20,14" stroke="{SUN}" stroke-width="1.2"/>'
         f'<ellipse cx="20" cy="9" rx="2" ry="1" fill="#fff1a8"/><path d="M14,1 l5,7" stroke="#fff1a8" stroke-width="0.8"/>',
         "A floor in an old building with a long line across it; a small spot of sunlight sits on the line.")
    tile("life-ownshadow.svg", f'<circle cx="10" cy="4" r="1.6" fill="#ffffff"/><path d="M10,5.6 v5 M10,7 l-2,2 M10,7 l2,2 M10,10.6 l-1.6,3.4 M10,10.6 l1.6,3.4" />'
         f'<path d="M10,14.2 h3" stroke="{SHADOWC}" stroke-width="1.2"/>'
         f'<circle cx="26" cy="4" r="1.6" fill="#ffffff"/><path d="M26,5.6 v5 M26,7 l-2,2 M26,7 l2,2 M26,10.6 l-1.6,3.4 M26,10.6 l1.6,3.4"/>'
         f'<path d="M26,14.2 h12" stroke="{SHADOWC}" stroke-width="1.2"/>',
         "A child at midday with a short shadow, and the same child in the evening with a very long shadow.")
    tile("life-region.svg", f'<path d="M4,3 L36,3 L36,13 L4,13 Z" fill="#e6f0e0"/><path d="M20,3 v10" stroke-dasharray="1 0.8" stroke-width="0.3"/>'
         + f'<circle cx="31" cy="6" r="1.6" fill="{SUN}"/><circle cx="9" cy="9" r="1.6" fill="{SUN}" fill-opacity="0.45"/>'
         + f'<path d="M12,9 L28,6.4" stroke="{CORAL}" stroke-width="0.4"/><path d="M28,6.4 l-1.4,-0.2 l0.4,1.2 Z" fill="{CORAL}" stroke="none"/>',
         "A wide region on a map with one clock time: the Sun reaches its highest point over the east side first, then over the west side.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], ART("facts_ages", "ages 6–8 and 9–12"), 3, 1),
             (["icon-difficulty-2"], ART("facts_difficulty", "difficulty 2"), 66, 1),
             (["icon-clock"], ART("facts_time", "45 min (6–8), 60 min (9–12)"), 108, 1),
             (["icon-print-hours"], ART("facts_print", "print about 0.8 h, about 23 g (model estimates)"), 3, 9),
             (["arc-6"], ART("facts_place", "one sunny day, 11:00 to 15:30, outdoors; builds on: light goes in straight lines"), 3, 17),
             (["icon-warning"], ART("facts_grownup", "grown-up: start with the Grown-up check"), 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: spot the differences (activity S)
def activity():
    import activities as A

    def scene(p, on):
        w, h = p.w, p.h
        afternoon = "shadow" in on
        p.raw(f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff"/>')
        rt, rb = 0.20 * h, 0.34 * h
        p.raw(f'<path d="M0,{rt:.2f} H{w:.2f} M0,{rb:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.6"/>'
              + "".join(f'<path d="M{x:.2f},{rt:.2f} V{rb:.2f}" stroke="{INK}" stroke-width="0.5"/>' for x in range(4, int(w), 14)))
        # awning shade: left in the morning, right in the afternoon
        if "shade" in on:
            p.raw(awning_svg(w - 26, w) + f'<path d="M{w - 26:.2f},{rb:.2f} H{w:.2f} V{h - 6:.2f} H{w - 34:.2f} Z" fill="none" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.2 1"/>')
        else:
            p.raw(awning_svg(0, 26) + f'<path d="M0,{rb:.2f} H26 L34,{h - 6:.2f} H0 Z" fill="none" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.2 1"/>')
        # the chimney pot and its shadow
        p.raw(chimney_svg(w * 0.72, rb + 2, 0.8))
        cs = 1 if "chimney" in on else -1
        p.raw(f'<ellipse cx="{w * 0.72 + cs * 12:.2f}" cy="{rb + 6:.2f}" rx="4" ry="1.4" fill="none" stroke="{INK}" stroke-width="0.4"/>')
        # the stick on its sheet and its long shadow
        sx, sy = w * 0.5, h * 0.72
        p.raw(sheet(sx - 15, sy - 5, 30, 7, slant=0.1)
              + f'<path d="M{sx:.2f},{sy:.2f} v-14" stroke="{INK}" stroke-width="0.9"/><rect x="{sx - 2.5:.2f}" y="{sy - 15.4:.2f}" width="5" height="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
              + f'<path d="M{sx:.2f},{sy:.2f} l{(13 if afternoon else -13):.2f},-2.4" stroke="{INK}" stroke-width="1.0" stroke-dasharray="1.4 0.6"/>')
        # plant pot: in the shade or in the sun
        px = (w - 16) if "pot" in on else 12
        p.raw(f'<g transform="translate({px:.2f},{h - 10:.2f})"><path d="M-3,-6 L3,-6 L2.2,0 L-2.2,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M0,-6 Q-1,-10 -3,-11 M0,-6 Q1,-10 3,-12" fill="none" stroke="{INK}" stroke-width="0.5"/></g>')
        p.char("ines", "stand", "r" if "shade" not in on else "l", x=(8 if "shade" not in on else w - 8), base=h - 1, h=h * 0.78)
        p.char("mira", "build", "r", x=sx - 22, base=h + 3, h=h * 0.62)
        p.char("pia", "build", "l", x=sx + 22, base=h + 3, h=h * 0.58)
        if "coil" in on:
            p.coil("idle", x=20, base=h * 0.55, h=3.6, face="l")
        else:
            p.coil("idle", x=sx - 30, base=h - 8, h=3.6)

    A.spot_differences(F("activity.svg"), scene,
                       [("shadow", (51.5, 25), 7, "the stick's shadow points the other way"),
                        ("chimney", (76, 18.5), 4, "the chimney pot's shadow is on its other side"),
                        ("shade", (78, 16), 9, "the awning and its shade are on the other side"),
                        ("pot", (73, 24), 4, "the plant pot is in the shade, not in the sun"),
                        ("coil", (20, 18), 3.5, "Coil is on another tile")],
                       h=60, title="Spot the differences: the roof in the morning and in the afternoon",
                       task="find five differences between the morning and the afternoon roof")


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"teo": "magnifier: the Looker"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="PL-2")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
