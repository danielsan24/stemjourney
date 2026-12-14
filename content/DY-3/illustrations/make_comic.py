#!/usr/bin/env python3
"""DY-3 comic script (14-page booklet: tools/booklet_format.py DY-3; guide design/COMIC_HOWTO.md; structure from
content/DY-2, never its content).

20 panels: part 1 = panels 1-12 (booklet pages 4-6, before the instructions), part 2 = panels 13-20 (pages 11-12).
Also the cover, the facts strip, the who's who strip, the map-mark panel and its worked example (stamp), the four
everyday-life tiles and the page-14 join-the-dots activity. Characters are <use>s of design/style/assets.svg (facing
variants -l/-r, never mirrored: Pia's hearing aid stays on her LEFT ear). The racer is the CAD render of
make_comic_figs.py (run it first).

Held on every panel (script.md): the racer runs only on the dry floor of the covered passage, along the string; nobody
stands in front of it; the children stand behind it or beside the string, their faces high above the floor and never
near a back wheel; Signora Ines is in the passage within reach whenever the racer runs. The puddle lies outside the
passage, beyond the chalk line, in the open courtyard; nobody stands in it. Rain falls only beyond the passage roof.
Before page 11 nothing runs, the back wheels are bare and no stop point is shown.

Run: .venv/bin/python content/DY-3/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WALL, WALL_D = "#eadcc4", "#d6c3a2"
FLOORC, FLOOR_D = "#cfc7b8", "#b9b0a0"
RAIN_BG = "#c9d8e6"
WATER = "#8fb3d6"
WOOD, WOOD_D = "#b98a55", "#8a6438"
STRING = "#8a6d4b"
SKIN = "#e9b98f"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


# ---------------------------------------------------------------- scenery (panel mm)
def rain(x0, y0, x1, y1, n=None):
    o = [f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="{RAIN_BG}"/>']
    k = 0
    xs = x0 + 2.0
    while xs < x1 - 1:
        for j in range(int((y1 - y0) / 9) + 1):
            yy = y0 + 3 + j * 9 + (k % 3) * 3
            if yy + 4 < y1:
                o.append(f'<path d="M{xs:.2f},{yy:.2f} l-1.0,4.0" stroke="#5f84a8" stroke-width="0.4" stroke-linecap="round"/>')
        xs += 3.6
        k += 1
    return "".join(o)


def passage(p, floor=96.0, arches=True, end_x=None, door=None, bin_door=None, roof=10.0):
    """the covered passage of Spindle Street, seen from the side: the top beam, the courtyard wall with open arches (rain
    beyond them), the dry tiled floor. end_x: the passage ends there (open courtyard, rain, beyond it). door = (x, w):
    Signora Rosa's ground-floor door. bin_door = (x, w): the bin-store door, beside the passage."""
    w, h = p.w, p.h
    p.tint(WALL)
    xe = w if end_x is None else end_x
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{floor:.2f}" fill="{WALL}"/>']
    if arches:
        aw, gap = 18.0, 9.0
        x = 4.0
        top = roof + 6.0
        while x + aw < xe - 2:
            o.append(rain(x, top, x + aw, floor - 14.0))
            o.append(f'<path d="M{x:.2f},{floor - 14:.2f} L{x:.2f},{top + aw / 2:.2f} A{aw / 2:.2f},{aw / 2:.2f} 0 0 1 {x + aw:.2f},{top + aw / 2:.2f} '
                     f'L{x + aw:.2f},{floor - 14:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>')
            o.append(f'<rect x="{x - 0.6:.2f}" y="{floor - 14:.2f}" width="{aw + 1.2:.2f}" height="3" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>')
            x += aw + gap
    o.append(f'<rect x="0" y="0" width="{xe:.2f}" height="{roof:.2f}" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
    if door:
        dx, dw = door
        o.append(f'<rect x="{dx - 1.5:.2f}" y="{floor - 44:.2f}" width="{dw + 3:.2f}" height="44" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{dx:.2f}" y="{floor - 42:.2f}" width="{dw:.2f}" height="42" fill="#7a5c48" stroke="{INK}" stroke-width="0.4"/>'
                 f'<circle cx="{dx + dw - 3:.2f}" cy="{floor - 20:.2f}" r="0.8" fill="{SUN}"/>')
    if bin_door:
        bx, bw = bin_door
        o.append(f'<rect x="{bx:.2f}" y="{floor - 38:.2f}" width="{bw:.2f}" height="38" fill="#6d7c8a" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{bx + 2:.2f},{floor - 30:.2f} h{bw - 4:.2f} M{bx + 2:.2f},{floor - 24:.2f} h{bw - 4:.2f}" stroke="#56636f" stroke-width="0.6"/>')
    o.append(f'<rect x="0" y="{floor:.2f}" width="{xe:.2f}" height="{h - floor:.2f}" fill="{FLOORC}"/>')
    for i in range(1, 6):
        yy = floor + (h - floor) * i / 6
        o.append(f'<path d="M0,{yy:.2f} H{xe:.2f}" stroke="{FLOOR_D}" stroke-width="0.35"/>')
    o.append(f'<path d="M0,{floor:.2f} L{xe:.2f},{floor:.2f}" stroke="{INK}" stroke-width="0.5"/>')
    if end_x is not None:
        o.append(rain(end_x, 0, w, h))
        o.append(f'<rect x="{end_x:.2f}" y="{floor + (h - floor) * 0.15:.2f}" width="{w - end_x:.2f}" height="{h - floor:.2f}" fill="#b5b9bd"/>')
        o.append(f'<rect x="{end_x - 2.5:.2f}" y="0" width="3" height="{floor:.2f}" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))


def puddle(x, y, w, d=None):
    d = d or w * 0.18
    return f'<ellipse cx="{x + w / 2:.2f}" cy="{y:.2f}" rx="{w / 2:.2f}" ry="{d / 2:.2f}" fill="{WATER}" stroke="#5f84a8" stroke-width="0.5"/>'


def chalk(x, y, half=6.0):
    return f'<path d="M{x - 1.2:.2f},{y - half:.2f} L{x + 1.2:.2f},{y + half:.2f}" stroke="#ffffff" stroke-width="1.5" stroke-linecap="round"/>'


def string_on_floor(x0, x1, y, n, step, start=True):
    """the marked string along the floor from x0 (the start line, a strip of tape) towards x1; a mark every `step` mm"""
    o = [f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{STRING}" stroke-width="0.6"/>']
    for i in range(1, n + 1):
        xx = x0 + i * step
        if xx > x1:
            break
        o.append(f'<path d="M{xx:.2f},{y - 1.3:.2f} L{xx:.2f},{y + 1.3:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    if start:
        o.append(f'<rect x="{x0 - 1.2:.2f}" y="{y - 3.0:.2f}" width="2.4" height="6.0" fill="#9fb6cc" stroke="{INK}" stroke-width="0.3"/>')
    return "".join(o)


def img_at(p, name, cx, bottom, h=None, w=None):
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, h=hh)
    return (cx - ww / 2, bottom - hh, ww, hh)


def note(x, y, s=1.0, rot=0):
    """Signora Rosa's folded paper note"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})"><rect x="-4" y="-3" width="8" height="6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M-4,-3 L0,0.5 L4,-3" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')


def band_loop(x, y, s=1.0):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{3.6 * s:.2f}" ry="{1.6 * s:.2f}" fill="none" stroke="#c0392b" stroke-width="{0.7 * s:.2f}"/>'


def heap(x, y):
    """Pia's heap of 'just in case' bits: a cork, a clothes peg, a cotton reel"""
    return (f'<rect x="{x - 5:.2f}" y="{y - 3:.2f}" width="4" height="5" rx="0.8" fill="#c9a26b" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x:.2f}" y="{y - 6:.2f}" width="1.8" height="7" rx="0.4" fill="#d8b27a" stroke="{INK}" stroke-width="0.35" transform="rotate(20 {x} {y})"/>'
            f'<rect x="{x + 2.4:.2f}" y="{y - 2.6:.2f}" width="4" height="4.6" fill="#f2f2f2" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + 2.4:.2f},{y - 1.6:.2f} h4 M{x + 2.4:.2f},{y + 1.0:.2f} h4" stroke="{CORAL}" stroke-width="0.8"/>')


def pot_of_parts(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-5,-10 L5,-10 L4,0 L-4,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-5.6,-10 L5.6,-10" stroke="{INK}" stroke-width="0.9"/><path d="M-2,-10 L-3,-15 M1,-10 L2.5,-14.5" stroke="#d8b27a" stroke-width="1.1"/></g>')


def AL(key, src):
    """words drawn into the art: translatable through tools/l10n.py (unit art.<key>); '|' is a line break.
    The English build has no hook and keeps src."""
    import comic as _c
    f = getattr(_c, "l10n_art", None)
    return [q.strip() for q in (f(key, src) if f else src).split("|")]


def logbook(x, y, w, h, rows=(), rot=-3, size=TXT, under=None):
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="-1.6" y="-1.6" width="{w + 3.2:.2f}" height="{h + 3.2:.2f}" rx="1.6" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>',
         f'<path d="M{w / 2:.2f},0 L{w / 2:.2f},{h:.2f}" stroke="{MIST}" stroke-width="0.4"/>']
    for t, dx, dy, col in rows:
        o.append(T(dx, dy, t, size=size, anchor="start", colour=col))
    if under:
        o.append(under)
    o.append("</g>")
    return "".join(o)


def card(x, y, w, txt, rot=0):
    """a guess card held up, a big number on it (>= 4.6 mm)"""
    h = w * 0.7
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
            f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>' + T(w / 2, h * 0.72, txt, size=max(TXT, w * 0.42)) + "</g>")


def rockets(x, y, s=1.0):
    o = []
    for i, a in enumerate((25, 45, 65)):
        L = 7.0 * s
        x0, y0 = x + i * 4.2 * s, y
        x1, y1 = x0 + L * math.cos(math.radians(a)), y0 - L * math.sin(math.radians(a))
        o.append(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{CORAL}" stroke-width="{1.0 * s:.2f}" stroke-linecap="round"/>')
    return "".join(o)


def cross(x, y, r=1.4):
    return f'<path d="M{x - r:.2f},{y - r:.2f} L{x + r:.2f},{y + r:.2f} M{x - r:.2f},{y + r:.2f} L{x + r:.2f},{y - r:.2f}" stroke="{PLUM}" stroke-width="0.6"/>'


def spin_lines(cx, cy, r):
    """blur arcs round a whizzing wheel (after the reveal page only)"""
    o = ""
    for a0 in (20, 200):
        pts = [(cx + r * math.cos(math.radians(a0 + t)), cy - r * math.sin(math.radians(a0 + t))) for t in range(0, 100, 10)]
        o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>'
    return o


def hand_at(x, base, h, pose):
    """where a character's hand is in the asset symbol (measured on the contact sheet, as in FL-3 / MS-2), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


# ---------------------------------------------------------------- bubble tails (MS-2's say / tail_lint, unchanged)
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


def R(b):
    return [(b[0], b[1], b[0] + b[2], b[1] + b[3])]


INES_ALT = "Signora Ines stands in the passage within reach."
RS = "cad-racer-side.svg"
RT = "cad-racer-side-tyres.svg"

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The covered passage along the courtyard of Spindle Street; rain pours beyond its arches. Signora Rosa, "
                    "silver curls and a plum cardigan, stands at her ground-floor door holding a folded paper note. Mira, Teo "
                    "and Pia come along the dry passage. No racer.")
passage(p, floor=96.0, door=(4, 18))
p.char("rosa", "talk", "r", x=30, base=128, h=78)
hx, hy = hand_at(30, 128, 78, "talk-r")
p.raw(note(hx + 1, hy, 1.0, rot=-8))
p.char("mira", "stand", "l", x=56, base=130, h=50)
p.char("teo", "stand", "l", x=70, base=132, h=52)
p.char("pia", "stand", "l", x=84, base=130, h=46)
p.caption("Rainy bin day at Spindle Street. Signora Rosa has a note.", x=44, y=2.5, w=43)
p.fx("Splish!", 56, 40, size=7, rot=-8, colour=SKY)

p = pg.panel(1).alt("The far end of the passage: the bin-store door is in the wall beside the passage, a white chalk line on the "
                    "passage floor; beyond the passage cover, out in the open courtyard, a wide rain puddle. Signora Rosa points "
                    "down the passage. The children stand beside her, dry under cover.")
passage(p, floor=88.0, end_x=70.0, bin_door=(48, 16))
p.raw(chalk(60, 108, 9) + puddle(74, 116, 15, 6))
p.char("rosa", "talk", "r", x=12, base=130, h=74)
p.char("pia", "stand", "r", x=28, base=132, h=44)
p.char("mira", "stand", "r", x=40, base=134, h=46)
sa(p, "rosa", "This note must reach the bin store.", "r", 34, dy=-44)
sa(p, "rosa", "But nobody wants to walk in the rain!", "r", 34, dy=-16)

p = pg.panel(2).alt("Close-up of the floor at the end of the passage: the white chalk line, and a little way past it, out in the "
                    "open courtyard under the rain, the puddle begins. Signora Rosa stands on the dry side and points at the line.")
passage(p, floor=58.0, end_x=56.0, arches=False)
p.raw(chalk(40, 100, 16) + puddle(58, 110, 30, 12))
p.char("rosa", "talk", "r", x=16, base=130, h=98)
sa(p, "rosa", "Stop it on my chalk line.", "r", 32, dy=-30)
sa(p, "rosa", "Not past it, into the puddle!", "r", 32, dy=-6)

p = pg.panel(3).alt("In the dry passage Pia holds up a rubber band, a heap of just-in-case bits in her other arm: a cork, a "
                    "clothes peg, a cotton reel. Teo and Mira look at the heap. Coil the snail sits by the wall, antennae in a "
                    "question mark. No racer.")
passage(p, floor=84.0)
p.char("pia", "build", "r", x=22, base=130, h=74)
hx, hy = hand_at(22, 130, 74, "build")
p.raw(heap(hx - 2, hy + 1) + band_loop(hx + 9, hy - 10, 1.2))
p.char("teo", "think", "l", x=60, base=132, h=58)
p.char("mira", "stand", "l", x=78, base=130, h=56)
p.coil("question", x=44, base=126, h=10, face="l")
p.caption("Pia brings a cork, a peg and a reel. Coil the snail watches.", w=50)
say(p, "pia", "A rubber band racer can carry the note!")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The Hum Room door opens onto the passage. Signora Ines brings a pot of printed parts: the chassis with its "
                    "straw pieces, wheels, the hook collar. The children gather round her. The racer is not put together.")
passage(p, floor=70.0, door=(66, 20))
p.char("ines", "talk", "l", x=70, base=130, h=100)
hx, hy = hand_at(70, 130, 100, "talk-l")
img_at(p, "cad-chassis.svg", hx - 10, hy + 6, w=24)
img_at(p, "cad-wheel.svg", hx - 26, hy + 8, w=9)
img_at(p, "cad-collar.svg", hx - 16, hy + 14, w=7)
p.raw(note(hx - 10, hy - 4, 0.8, rot=-6))
p.char("teo", "stand", "r", x=14, base=130, h=56)
p.char("pia", "cheer", "r", x=32, base=132, h=50)
p.caption("Signora Ines printed a racer for them.", w=52)
say(p, "ines", "Chassis, wheels and a hook collar.", avoid=[(hx - 30, hy - 6, hx + 4, hy + 16)])

p = pg.panel(1).alt("Mira lays a string straight along the dry passage floor from a tape start line towards the chalk line, and "
                    "touches a mark on it. Teo counts on his fingers. Signora Ines stands behind them.")
passage(p, floor=84.0)
p.raw(string_on_floor(6, 89, 118, 8, 13.0))
p.char("ines", "stand", "r", x=12, base=116, h=86)
p.char("mira", "point", "r", x=38, base=120, h=56)
p.char("teo", "think", "l", x=74, base=118, h=54)
say(p, "mira", "A mark each 50 cm.")
say(p, "teo", "One, two, three, four, five, six marks!")

p = pg.panel(2).alt("Mira holds up six fingers; behind her the string runs along the passage floor to the chalk line. Signora "
                    "Rosa watches from her door.")
passage(p, floor=84.0, door=(68, 18))
p.raw(string_on_floor(4, 80, 112, 6, 12.0) + chalk(76, 112, 6))
p.char("rosa", "stand", "l", x=77, base=128, h=62)
p.char("mira", "cheer", "r", x=24, base=130, h=74)
p.char("teo", "think", "l", x=50, base=130, h=60)
p.caption("Mira and Teo count six marks. The line is 3 m away.", w=50)

p = pg.panel(3).alt("Teo holds up Mira's yellow Logbook, open at an empty page. Mira and Pia lean "
                    "in. Signora Ines stands beside them. Nothing runs.")
passage(p, floor=70.0)
p.char("ines", "stand", "l", x=80, base=126, h=88)
p.char("teo", "build", "r", x=20, base=130, h=70)
hx, hy = hand_at(20, 130, 70, "build")
p.raw(logbook(hx - 12, hy - 8, 24, 11, rot=-4))
p.char("mira", "stand", "l", x=52, base=132, h=54)
p.char("pia", "stand", "l", x=66, base=134, h=48)
say(p, "teo", "One test, one change.")
sa(p, "ines", "Change only the winds. Keep the rest.", "l", 30, dy=-34)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
p = pg.panel(0).alt("Pia has put the racer together, back wheels bare; it stands still at the start line on the passage floor. "
                    "Teo holds out his hand: wait. Signora Ines stands behind them. Nothing is wound; nothing runs.")
passage(p, floor=H6 - 26)
p.raw(string_on_floor(44, 89, H6 - 5, 4, 12.0))
p.char("ines", "stand", "l", x=82, base=H6 - 6, h=62)
p.char("pia", "build", "r", x=14, base=H6 + 2, h=46)
p.char("teo", "point", "l", x=62, base=H6 + 2, h=50)
img_at(p, RS, 34, H6 - 3, w=20)
say(p, "teo", "Wait! Guess first, then Go!")

p = pg.panel(1).alt("Signora Ines holds up her fingers, counting. Teo grins and holds up a card with 5. The racer stands still "
                    "at the start line. Nothing runs.")
passage(p, floor=H6 - 26)
p.char("ines", "talk", "l", x=76, base=H6 + 10, h=80)
p.char("teo", "build", "r", x=18, base=H6 + 8, h=58)
img_at(p, RS, 46, H6 - 3, w=18)
hx, hy = hand_at(18, H6 + 8, 58, "build")
p.raw(card(hx - 5, hy - 4, 11, "5"))
say(p, "ines", "How many winds to the line?")
say(p, "teo", "My guess: 5 winds, it's a tiny car!", avoid=[(hx - 6, hy - 5, hx + 7, hy + 5)])

p = pg.panel(2).alt("Mira holds up a card with 20; Pia holds up a card with 15. Each card is held by its guesser. Coil sits by "
                    "the string, antennae in a question mark. Nothing runs.")
passage(p, floor=H6 - 26)
p.raw(string_on_floor(4, 89, H6 - 6, 6, 14.0, start=False))
p.char("mira", "build", "r", x=16, base=H6 + 8, h=58)
hx, hy = hand_at(16, H6 + 8, 58, "build")
p.raw(card(hx - 6, hy - 4, 12, "20"))
p.char("pia", "build", "l", x=72, base=H6 + 10, h=54)
px, py = hand_at(72, H6 + 10, 54, "build")
p.raw(card(px - 6, py - 4, 12, "15"))
p.coil("question", x=44, base=H6 - 7, h=8, face="l")
AV = [(hx - 7, hy - 5, hx + 7, hy + 5), (px - 7, py - 5, px + 7, py + 5)]
sa(p, "mira", "My guess: 20 winds, the most!", "r", 30, dy=-26)
sa(p, "pia", "My guess: 15 winds, far but not farthest.", "l", 30, dy=-4)

p = pg.panel(3).alt("The three children tap fists high above the racer, each holding a card: 5, 20, 15. Signora Ines stands "
                    "beside them. The racer is still at the start line. No result.")
passage(p, floor=H6 - 26)
p.char("ines", "stand", "r", x=9, base=H6 - 4, h=62)
for who, x, h, txt in (("teo", 30, 46, "5"), ("mira", 54, 44, "20"), ("pia", 77, 40, "15")):
    p.char(who, "build", "l" if x > 60 else "r", x=x, base=H6 + 6, h=h)
    hx, hy = hand_at(x, H6 + 6, h, "build")
    p.raw(card(hx - 5, hy - 4, 10, txt))
img_at(p, RS, 66, H6 - 2, w=14)
p.fx("Go!", 52, 34, size=9, rot=-6)
p.caption("Your turn! Guess first.", x=22, y=2.5, w=44)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The passage floor. The racer, back wheels bare, sits a hand's width past the start line; its back wheels "
                    "whizz round in place, blurred. Pia let go a moment ago and stands behind it. Signora Ines stands behind "
                    "the children. Nobody is in front of the racer.")
passage(p, floor=84.0)
p.raw(string_on_floor(18, 89, 124, 5, 16.0))
b = img_at(p, RS, 34, 125, w=26)
p.raw(spin_lines(b[0] + b[2] * 0.2, b[1] + b[3] * 0.55, b[3] * 0.55))
p.char("pia", "surprised", "r", x=50, base=118, h=48)
p.char("ines", "stand", "r", x=22, base=110, h=80)
p.fx("Zzzip!", 68, 112, size=7, rot=-6)
p.caption("Ten winds. The racer creeps a hand's width.", w=50)

p = pg.panel(1).alt("The wheels have stopped. Teo stands to one side of the racer, his face high above it, looking down at the "
                    "back wheels. Mira and Pia stand behind. Signora Ines only raises an eyebrow.")
passage(p, floor=84.0)
p.raw(string_on_floor(18, 89, 124, 5, 16.0))
img_at(p, RS, 34, 125, w=26)
p.char("teo", "look", "l", x=66, base=120, h=62)
p.char("ines", "ask", "r", x=14, base=114, h=86)
say(p, "teo", "The wheels spin, but it stays!")
say(p, "ines", "What do you think is wrong?")

p = pg.panel(2).alt("Pia has put her heap of just-in-case bits into the pot and holds up only two rubber bands; one is already "
                    "stretched into the groove of a back wheel. Mira watches.")
passage(p, floor=70.0)
p.raw(pot_of_parts(12, 128, 1.2) + heap(10, 112))
p.char("pia", "build", "r", x=34, base=128, h=70)
hx, hy = hand_at(34, 128, 70, "build")
p.raw(band_loop(hx - 4, hy - 2, 1.2) + band_loop(hx + 4, hy - 2, 1.2))
img_at(p, RT, 52, 128, w=26)
p.char("mira", "stand", "l", x=80, base=128, h=60)
say(p, "pia", "Only one change: two tyres.")
say(p, "mira", "Now they can grip the floor.")

p = pg.panel(3).alt("The racer, tyres on, has run far down the string; Mira stands at the mark where it stopped with her pencil. "
                    "Two earlier stop points are pencil crosses beside the string, the second nearly twice as far from the start "
                    "as the first. Teo stands by the first cross. Signora Ines stands with them; nobody in front of the racer.")
passage(p, floor=84.0)
p.raw(string_on_floor(4, 89, 124, 6, 14.0) + cross(18, 129) + cross(32, 129))
img_at(p, RT, 66, 125, w=18)
p.char("teo", "talk", "r", x=16, base=116, h=56)
p.char("ines", "stand", "r", x=40, base=112, h=76)
p.char("mira", "write", "l", x=82, base=118, h=56)
p.caption("Tyres on. 5 winds: about 1 m. 10 winds: about 2 m.", w=46)
say(p, "teo", "My 5 winds only went 1 m!")
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("After 20 winds the racer has rolled past the chalk line and stopped at the very edge of the puddle, out in "
                    "the open courtyard; it does not touch the water. The children stand under cover behind the chalk line "
                    "with Signora Ines, who will fetch the racer. Signora Rosa gasps at her door.")
passage(p, floor=80.0, end_x=58.0, door=(4, 16))
p.raw(string_on_floor(10, 54, 122, 3, 14.0, start=False) + chalk(50, 120, 8) + puddle(70, 124, 19, 7))
img_at(p, RT, 64, 124, w=14)
p.raw(note(64, 117, 0.7, rot=-6))
p.char("rosa", "surprised" if False else "talk", "r", x=12, base=114, h=66)
p.char("ines", "stand", "r", x=38, base=118, h=76)
p.char("mira", "surprised", "r", x=26, base=130, h=50)
p.caption("20 winds: past the line, nearly into the puddle!", x=40, y=2.5, w=47)
say(p, "rosa", "Oh! My note!")

p = pg.panel(1).alt("Mira's eraser hovers over 20 in her Logbook; Signora Ines stands beside her. Mira stops, smiles, and writes "
                    "it on the Best Wrong Guesses page instead.")
passage(p, floor=70.0)
p.char("mira", "write", "r", x=20, base=128, h=74)
p.char("ines", "ask", "l", x=84, base=130, h=88)
_bw = AL("bwg", "Best Wrong|Guesses:")
p.raw(logbook(4, 100, 50, 16, [("20", 2.0, 8.0, INK), (_bw[0], 15.0, 6.6, PLUM), (_bw[-1] + " 20", 15.0, 13.4, PLUM)], rot=-2))
say(p, "ines", "What did it teach you?")
say(p, "mira", "Too far! 20 is my Best Wrong Guess.", avoid=[(2, 96, 56, 120)])

p = pg.panel(2).alt("Pia has wound 15 winds; the racer stops right on the chalk line. Signora Ines stands with the children "
                    "behind the start line side. Teo jumps and points at the line; Mira writes 15 in the Logbook; Signora Rosa "
                    "claps at her door.")
passage(p, floor=80.0, end_x=74.0, door=(4, 16))
p.raw(string_on_floor(10, 70, 122, 4, 14.0, start=False) + chalk(62, 120, 8))
img_at(p, RT, 60, 124, w=14)
p.char("rosa", "cheer", "r", x=12, base=114, h=64)
p.char("pia", "cheer", "r", x=28, base=128, h=48)
p.char("teo", "point", "r", x=44, base=126, h=50)
p.char("ines", "stand", "l", x=86, base=110, h=70)
say(p, "pia", "15 winds: right on the line!")
say(p, "teo", "More winds, farther. 15 is just right.")

p = pg.panel(3).alt("Next bin day: Signora Rosa tapes her folded note on the chassis while Pia holds the racer at the start "
                    "line. Inset: back in the Hum Room, the racer is parked on a shelf beside two printed tops; on the table a "
                    "small curved shape like an upside-down boat, which Teo has spun one way; it slows. Coil beside it, "
                    "antennae in a question mark.")
passage(p, floor=84.0, door=(4, 16))
img_at(p, RS, 34, 128, w=20)
p.raw(note(34, 112, 1.0, rot=-6))
p.char("rosa", "talk", "r", x=12, base=118, h=66)
p.char("pia", "build", "l", x=52, base=130, h=48)
p.raw('<g transform="translate(54,12) scale(1.2) translate(-56,-58)">' + f'<rect x="56" y="58" width="32" height="44" fill="#f6f2ea" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="58" y="66" width="28" height="1.6" fill="{WOOD}"/>'
      f'<ellipse cx="64" cy="64" rx="3" ry="1.4" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
      f'<ellipse cx="71" cy="64" rx="3" ry="1.4" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
      f'<rect x="58" y="88" width="28" height="1.6" fill="{WOOD}"/>'
      f'<path d="M66,87 Q72,82 78,87 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M64,80 A8,3 0 0 1 80,80" fill="none" stroke="{INK}" stroke-width="0.4"/><path d="M80,80 l-1.6,-1 l0.2,1.8 Z" fill="{INK}"/></g>')
# inset raised into the empty wall above the heads and enlarged 1.2x (stage 4: it was small and under Teo's bubble)
img_at(p, RS, 80.4, 22.6, w=10.8)
p.coil("question", x=60, base=48, h=6, face=None)
p.char("teo", "think", "l", x=82, base=118, h=40)
say(p, "rosa", "Every bin day: 15 winds!")
say(p, "teo", "What if I spin it the other way?")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The covered passage of Spindle Street, rain falling beyond its arches. The racer stands still on the "
                        "floor at a start line, its back wheels bare; a string with a mark every 50 cm runs away from it along "
                        "the floor and out of the picture. Mira, Teo and Pia stand behind the start line, behind the racer; "
                        "Signora Ines stands behind them. Coil sits by the string. No motion lines, no stop point.")
    passage(p, floor=96.0)
    p.raw(string_on_floor(108, 182, 134, 6, 16.0))
    p.char("ines", "stand", "r", x=16, base=128, h=104)
    p.char("mira", "point", "r", x=40, base=134, h=64)
    p.char("teo", "cheer", "r", x=60, base=136, h=62)
    p.char("pia", "think", "r", x=80, base=134, h=56)
    img_at(p, "cad-racer-iso.svg", 100, 144, w=40)
    p.coil("question", x=150, base=128, h=10, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def racer_mark(cx, cy, s=1.0):
    """the racer from the side as a few lines, a spiral over its back axle and an arrow to a line"""
    o = (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
         f'<rect x="-7" y="-2" width="12" height="2" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/>'
         f'<circle cx="-5" cy="1" r="2.2" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/><circle cx="3" cy="1" r="2.2" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>')
    pts = []
    for i in range(55):
        a = math.radians(i * 20)
        r = 0.2 + 2.2 * i / 55
        pts.append((-5 + r * math.cos(a), -6 + r * math.sin(a)))
    o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{PLUM}" stroke-width="0.4"/>'
    o += f'<path d="M6,-1 L13,-1" stroke="{CORAL}" stroke-width="0.7"/><path d="M13,-2.4 L15.4,-1 L13,0.4 Z" fill="{CORAL}"/>'
    o += f'<path d="M16.5,-5 L16.5,3" stroke="{INK}" stroke-width="0.8"/></g>'
    return o


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: circle 21 is marked; Mira holds her "
                                                        "pencil at circle 22, where the racer is drawn with a spiral over its back "
                                                        "axle and an arrow to a line; the dotted trail to circle 23 is half "
                                                        "coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, num, done in ((18, 30, "21", True), (38, 18, "22", False), (54, 30, "23", False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(racer_mark(36.5, 20, 0.42))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + racer_mark(12.5, 18, 0.95) + T(4, 5.0, "22", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "23", size=TXT))
    t = ("Worked example for circle 22: a dashed circle with the racer drawn from the side, a spiral over its back axle and an "
         "arrow to a line; the trail to circle 23 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    windup = (f'<rect x="8" y="10" width="20" height="11" rx="3" fill="{CORAL}"/><circle cx="12" cy="23" r="3" fill="{SUN}"/>'
              f'<circle cx="24" cy="23" r="3" fill="{SUN}"/><path d="M28,15 L33,15" stroke-width="1"/>'
              f'<path d="M33,11 L33,19 L36,17 L36,13 Z" fill="#9aa3ad"/><path d="M2,27 L38,27" stroke="{MIST}"/>')
    tile("life-windup.svg", windup, "A wind-up toy car with a key at its back.")
    box = (f'<path d="M8,14 L30,14 L30,26 L8,26 Z" fill="{WOOD}"/><path d="M8,14 L14,8 L36,8 L30,14 Z" fill="#d8b27a"/>'
           f'<path d="M30,14 L36,8 L36,20 L30,26 Z" fill="{WOOD_D}"/><circle cx="19" cy="20" r="2.4" fill="#e6e6e6"/>'
           f'<path d="M4,6 q2,-3 4,0 M34,3 q2,-3 4,0" fill="none" stroke="{PLUM}"/>')
    tile("life-musicbox.svg", box, "A music box with its lid open; little music notes above it.")
    pull = (f'<path d="M10,20 L12,13 L26,13 L30,20 Z" fill="{SKY}"/><circle cx="14" cy="22" r="3" fill="#3b3f46"/>'
            f'<circle cx="27" cy="22" r="3" fill="#3b3f46"/><path d="M36,18 L32,18" stroke-width="0.9"/><path d="M34,16 L32,18 L34,20" fill="none"/>'
            f'<path d="M2,26 L38,26" stroke="{MIST}"/>')
    tile("life-pullback.svg", pull, "A pull-back toy car on the floor, an arrow pointing back.")
    bike = (f'<circle cx="10" cy="19" r="7" fill="none" stroke="#3b3f46" stroke-width="1.6"/><circle cx="30" cy="19" r="7" fill="none" stroke="#3b3f46" stroke-width="1.6"/>'
            f'<path d="M10,19 L17,11 L27,11 L30,19 M17,11 L20,19 L27,11" fill="none" stroke="{LEAF}" stroke-width="0.9"/>'
            f'<path d="M2,27 L38,27" stroke="{MIST}"/>')
    tile("life-bike.svg", bike, "A bicycle with black rubber tyres on the ground.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-2"], "difficulty 2", 66, 1),
             (["icon-clock"], "45 min (6–8), 60 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.9 h, 58 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-4"], "smooth floor 5 m long; builds on: wheels fixed on an axle, a fair test", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: join the dots (activity J)
def activity():
    H = 35.0
    G = H - 3.0   # ground line
    pg = ColourPage("Join the dots", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The courtyard race track on a dry day, chalk lines on the ground. Signora Rosa "
                        "watches from her door; Mira, Teo and Pia stand behind the start line with Signora Ines. Numbered dots "
                        "1 to 30 make the outline of the racer at the finish line; Coil sits at the finish flag.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/><path d="M0,{G} L182,{G}" stroke="{INK}" stroke-width="0.5"/>'
          f'<path d="M72,{H} L74,{G} M170,{H} L168,{G}" stroke="{INK}" stroke-width="0.8"/>'
          f'<path d="M172,{G} L172,{G-23} L181,{G-20} L172,{G-17}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<rect x="1" y="{G-25}" width="14" height="25" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    # 30 dots round the racer outline (a box body and two wheel arcs), spaced about 7 mm apart so no two numbers touch
    yb, r, top = 21.0, 6.5, 10.5
    path = [(84, yb), (84, top), (160, top), (160, yb), (156, yb)]
    path += [(148 + r * math.cos(math.radians(a)), yb + r * math.sin(math.radians(-a))) for a in range(0, -181, -30)][1:]
    path += [(107, yb)]
    path += [(99 + r * math.cos(math.radians(a)), yb + r * math.sin(math.radians(-a))) for a in range(0, -181, -30)][1:]
    seg = list(zip(path, path[1:] + path[:1]))
    L = sum(math.dist(a, b) for a, b in seg)
    pts = []
    for i in range(30):
        d = L * i / 30
        for a, b in seg:
            l = math.dist(a, b)
            if d <= l:
                pts.append((a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l))
                break
            d -= l
    for i, (x, y) in enumerate(pts):
        if y < top + 0.1:
            lx, ly = x, y - (2.0 if i % 2 else 6.0)   # top edge: number above, staggered so two-digit numbers never touch
        elif x < 84.1:
            lx, ly = x - 3.6, y + 1.6                # left side: number to the left
        elif x > 159.9:
            lx, ly = x + 3.6, y + 1.6                # right side: number to the right
        elif y > yb + 0.1:                           # wheel arcs: number outward from the wheel centre
            cx0 = 148 if x > 123 else 99
            dx, dy = x - cx0, y - yb
            k = (r + 4.0) / math.hypot(dx, dy)
            lx, ly = cx0 + dx * k, yb + dy * k + 1.1
        elif x > 155.0:
            lx, ly = x + 3.8, y + 1.6                # underside corner by the right side: number to the right
        else:
            lx, ly = x, y - (2.0 if i % 2 else 6.2)   # underside: number above, inside the body, staggered
        p.raw(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>' + T(lx, ly, str(i + 1), size=TXT, anchor="middle", weight=600))
    p.coil("idle", x=176, base=G, h=6, face="l")
    p.char("rosa", "cheer", "r", x=8, base=G, h=23)
    p.char("ines", "stand", "r", x=24, base=G + 2.5, h=28)
    p.char("mira", "cheer", "r", x=38, base=G + 2.5, h=22)
    p.char("teo", "point", "r", x=50, base=G + 2.5, h=21)
    p.char("pia", "cheer", "r", x=63, base=G + 2.5, h=19)
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"rosa": "neighbour, ground floor"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="DY-3")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
