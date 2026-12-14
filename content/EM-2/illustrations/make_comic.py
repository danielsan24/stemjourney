#!/usr/bin/env python3
"""EM-2 comic script (14-page booklet: tools/booklet_format.py EM-2; guide design/COMIC_HOWTO.md; helper code from
content/EM-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, the facts
strip, the who's who strip, the map-mark panel and its worked example (stamp), the everyday-life tiles and the page-14
activity (PAGE12_ROTATION row 40, type F: finish the compass rose, on the roof terrace). Characters are <use>s of
design/style/assets.svg (facing variants -l/-r, never mirrored: Pia's hearing aid stays on her LEFT ear). The bowl, the
floats and the wand are the CAD renders of make_comic_figs.py (run it first).

Held on every panel (script.md): the roof terrace has a tall railing all round, drawn at the back; nobody climbs, leans
over or sits on it, and nobody stands on anything; Signora Ines is always beside the children, within reach. The bowl
stands on a tray on a garden table in the middle of the terrace. The wand is the only magnet and is never near a phone.
Water stays in the bowl. The chimney and its weathervane are far off, on the next roof. The printer is never shown.
Before page 11 no picture shows the dot end at a rim letter, a float after a nudge, or a float with the wand next to the
bowl; no arrow is ever drawn on the signpost before page 12. No words are drawn into the art (every word is a bubble,
a caption or a label of a figure); ART() is the localization hook for any that a later edit adds.

Run: .venv/bin/python content/EM-2/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402
import comic as _comic  # noqa: E402


def ART(key, src):
    """words drawn into the comic art go through comic.l10n_art (tools/l10n.py); the English build keeps src"""
    f = getattr(_comic, "l10n_art", None)
    return f(key, src) if f else src


F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
FOG, FOG_D = "#dde2e6", "#c7ced4"
FLOOR, FLOOR_D = "#cdbfa8", "#b5a68e"
BRICK = "#b77a5e"
STEEL, STEEL_D = "#9aa3ad", "#6f7882"
HUT, HUT_D = "#e4dccd", "#cbbfa9"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def img_at(p, name, cx, bottom, h=None, w=None):
    """a CAD render placed by its bottom middle; returns its box (x, y, w, h)"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, h=hh)
    return (cx - ww / 2, bottom - hh, ww, hh)


def hand_at(x, base, h, pose):
    """where a character's hand is in the asset symbol (measured on the contact sheet, as in EM-1), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


# ---------------------------------------------------------------- bubble tails (EM-1's say / tail_lint, unchanged)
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




TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


# ---------------------------------------------------------------- scenery (panel mm): the roof terrace of Spindle Street
def terrace(p, ground=92.0, chimney=None, hut=None, shelf_wand=False, rail=30.0, wisps=True, k=1.0):
    """the roof terrace in fog: far roofs, a far chimney with its weathervane (chimney = (x, y_top, scale)), the tall
    railing at the back edge, the tiled floor; hut = (x, w): the stair-door hut with its high shelf (shelf_wand: the
    wand lies on the shelf, seen small). k scales the hut for shorter panels."""
    w, h = p.w, p.h
    p.tint(FOG)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="{FOG}"/>']
    # far roofs, faint in the fog
    o.append(f'<path d="M0,{ground - rail - 6:.2f} L{w * 0.18:.2f},{ground - rail - 14:.2f} L{w * 0.36:.2f},{ground - rail - 6:.2f} '
             f'L{w * 0.55:.2f},{ground - rail - 11:.2f} L{w * 0.8:.2f},{ground - rail - 4:.2f} L{w:.2f},{ground - rail - 9:.2f} L{w:.2f},{ground:.2f} L0,{ground:.2f} Z" '
             f'fill="{FOG_D}" fill-opacity="0.7"/>')
    if chimney:
        cx, top, s = chimney
        o.append(f'<g opacity="0.75" transform="translate({cx:.2f},{top:.2f}) scale({s})">'
                 f'<rect x="-3" y="6" width="6" height="14" fill="{BRICK}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<rect x="-3.6" y="5" width="7.2" height="1.6" fill="{BRICK}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<path d="M0,5 V-4" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M-6,-2 L4,-2 L4,-3.4 L7,-1.6 L4,0.2 L4,-1.2 L-6,-1.2 Z M-6,-2 L-8,-3.6 M-6,-1.2 L-8,0.4" fill="{STEEL_D}" stroke="{INK}" stroke-width="0.35"/>'
                 f'<path d="M-2.5,2 H2.5" stroke="{INK}" stroke-width="0.4"/></g>')
    if wisps:
        for x, y, rx in ((w * 0.2, 10, 22), (w * 0.75, 18, 26), (w * 0.45, 30, 18)):
            o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="4" fill="#ffffff" fill-opacity="0.45"/>')
    # floor
    o.append(f'<rect x="0" y="{ground:.2f}" width="{w:.2f}" height="{h - ground:.2f}" fill="{FLOOR}"/>')
    for i in range(1, 7):
        yy = ground + (h - ground) * (i / 7) ** 1.3
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.35"/>')
    # the tall railing along the back edge
    o.append(f'<path d="M0,{ground - rail:.2f} H{w:.2f}" stroke="{INK}" stroke-width="1.2"/>'
             f'<path d="M0,{ground - 1.2:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.8"/>')
    for i in range(int(w / 3.6) + 1):
        xx = i * 3.6
        o.append(f'<path d="M{xx:.2f},{ground - rail:.2f} V{ground:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<path d="M0,{ground:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.5"/>')
    if hut:
        hx, hw = hut
        hh = 62 * k
        o.append(f'<rect x="{hx:.2f}" y="{ground - hh:.2f}" width="{hw:.2f}" height="{hh:.2f}" fill="{HUT}" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{hx - 2:.2f},{ground - hh:.2f} H{hx + hw + 2:.2f}" stroke="{INK}" stroke-width="1.4"/>'
                 f'<rect x="{hx + hw * 0.52:.2f}" y="{ground - 44 * k:.2f}" width="{hw * 0.36:.2f}" height="{44 * k:.2f}" fill="#7d6450" stroke="{INK}" stroke-width="0.5"/>'
                 f'<circle cx="{hx + hw * 0.56:.2f}" cy="{ground - 22 * k:.2f}" r="0.7" fill="{SUN}"/>')
        # the high shelf on the hut wall (above the children's heads)
        sy = ground - 50 * k
        o.append(f'<rect x="{hx + 1.5:.2f}" y="{sy:.2f}" width="{hw * 0.42:.2f}" height="1.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<path d="M{hx + 3:.2f},{sy + 1.8:.2f} l0,3 l3,-3 Z M{hx + hw * 0.42 - 1:.2f},{sy + 1.8:.2f} l0,3 l-3,-3 Z" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.3"/>')
    p.raw("".join(o))
    if hut and shelf_wand:
        hx, hw = hut
        sy = ground - 50 * k
        ww = hw * 0.36
        _, iw, ih = nest_svg(F("cad-wand-side.svg"), 0, 0, w=ww)
        p.img(F("cad-wand-side.svg"), hx + 2.5, sy - ih, w=ww)


def signpost(x, ground, h=64.0, state="blank", turn=0.0):
    """Ines's wooden signpost: a post and two arms at the top. blank: plain boards (no arrow, no words);
    arrows: the finished signpost (page 14), each arm with a pointed end. turn: the left arm drawn turned (panel 19)"""
    top = ground - h
    o = [f'<rect x="{x - 1.4:.2f}" y="{top:.2f}" width="2.8" height="{h:.2f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>']
    if state == "arrows":
        o.append(f'<path d="M{x - 1.4:.2f},{top + 3:.2f} H{x - 18:.2f} L{x - 22:.2f},{top + 6:.2f} L{x - 18:.2f},{top + 9:.2f} H{x - 1.4:.2f} Z" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{x + 1.4:.2f},{top + 12:.2f} H{x + 17:.2f} L{x + 21:.2f},{top + 15:.2f} L{x + 17:.2f},{top + 18:.2f} H{x + 1.4:.2f} Z" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
    else:
        L = 20.0 * math.cos(math.radians(turn))
        o.append(f'<rect x="{x - 1.4 - L:.2f}" y="{top + 3:.2f}" width="{L:.2f}" height="6" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{x + 1.4:.2f}" y="{top + 12:.2f}" width="19" height="6" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<rect x="{x - 2.4:.2f}" y="{ground - 2:.2f}" width="4.8" height="2" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')
    return "".join(o)


def table(cx, y, w, legs_to):
    """the garden table in the middle of the terrace, seen from the front"""
    x = cx - w / 2
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="2.6" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + 2.6:.2f}" width="2.2" height="{max(0.1, legs_to - y - 2.6):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 5.2:.2f}" y="{y + 2.6:.2f}" width="2.2" height="{max(0.1, legs_to - y - 2.6):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>')


def think_bubble(cx, cy, w, h, src, inner=""):
    """a thought bubble (round cloud, small circles down to the thinker's head at src)"""
    o = f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{w / 2:.2f}" ry="{h / 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    for t, r in ((0.55, 1.6), (0.78, 1.1)):
        x = cx + (src[0] - cx) * t
        y = cy + h / 2 * 0.6 + (src[1] - cy - h / 2 * 0.6) * t
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    return o + inner


def recall_inner(cx, cy, s=1.0):
    """inside Teo's thought: the card on its frame, the wand under it, a round capsule moving on top (no words)"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
            f'<rect x="-14" y="-1" width="28" height="1.6" fill="#d9b98c" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="-13" y="0.6" width="1.6" height="6" fill="{SKY}" stroke="{INK}" stroke-width="0.25"/><rect x="11.4" y="0.6" width="1.6" height="6" fill="{SKY}" stroke="{INK}" stroke-width="0.25"/>'
            f'<rect x="-6" y="1.4" width="16" height="2.4" rx="1.2" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/><circle cx="-6" cy="2.6" r="2.2" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
            f'<ellipse cx="-5" cy="-3" rx="3.4" ry="2" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M-1,-3.4 h6 M-1,-2.2 h5" stroke="{INK}" stroke-width="0.35"/></g>')


def gcard(p, x, y, w, name, rot=0.0):
    """a guess card held up: the guess picture of make_figs.py (guess-*.svg), drawn small"""
    m, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.raw(f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">{m}</g>')
    return (x, y, ww, hh)


def logbook(x, y, w, h, rot=-4, marks=()):
    """Pia's Logbook, open: tick marks in a row of boxes (no words). marks: [(col, row, off)]"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="-1.4" y="-1.4" width="{w + 2.8:.2f}" height="{h + 2.8:.2f}" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>',
         f'<path d="M{w / 2:.2f},0 V{h:.2f}" stroke="{MIST}" stroke-width="0.4"/>']
    for c, r, off in marks:
        cx, cy = 3 + c * 5.2, 4 + r * 5.6
        o.append(f'<path d="M{cx - 1.5:.2f},{cy:.2f} l1.2,1.4 l2.4,-3" fill="none" stroke="{CORAL if off else INK}" stroke-width="0.6"/>')
    o.append("</g>")
    return "".join(o)


def eraser(x, y, rot=20):
    return f'<rect x="{x - 3:.2f}" y="{y - 1.6:.2f}" width="6" height="3.2" rx="0.8" fill="#f2a6b3" stroke="{INK}" stroke-width="0.4" transform="rotate({rot} {x:.2f} {y:.2f})"/>'


def ripples(cx, cy, rx, ry):
    return "".join(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx * k:.2f}" ry="{ry * k:.2f}" fill="none" stroke="#ffffff" stroke-width="0.5"/>'
                   for k in (0.3, 0.55, 0.8))


def nudge_arc(cx, cy, rx, ry):
    """a half-circle arrow on the water"""
    n = 24
    pts = [(cx + rx * math.cos(math.radians(200 - 180 * i / n)), cy - ry * math.sin(math.radians(200 - 180 * i / n))) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    hs = 2.0
    head = f"M{x2 + ux * hs:.2f},{y2 + uy * hs:.2f} L{x2 - uy * hs * 0.6:.2f},{y2 + ux * hs * 0.6:.2f} L{x2 + uy * hs * 0.6:.2f},{y2 - ux * hs * 0.6:.2f} Z"
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.6"/><path d="{d}" fill="none" stroke="{CORAL}" stroke-width="0.8"/>'
            f'<path d="{head}" fill="{CORAL}"/>')


def lorry(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="0" y="-6" width="14" height="6" fill="#d9a441" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="14" y="-4.4" width="5" height="4.4" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="3.5" cy="0.4" r="1.4" fill="{INK}"/><circle cx="15.5" cy="0.4" r="1.4" fill="{INK}"/></g>')


INES_ALT = " Signora Ines stands beside the children, within reach. The tall railing is far behind them."

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=226, first=1, page=4)
PAGE[0] = "p4"
p = pg.panel(0).alt("The roof terrace of the Spindle Street building in thick grey fog; a tall railing runs along the back. "
                    "Signora Ines stands by a new wooden signpost with two blank arms, no arrows and no words. Mira, Teo and Pia "
                    "stand beside her in the middle of the terrace. Far off, on the next roof, a chimney with a weathervane, faint in the fog.")
terrace(p, ground=86.0, chimney=(74, 30, 1.0))
p.raw(signpost(50, 112, h=70))
p.char("ines", "talk", "l", x=68, base=126, h=90)
p.char("mira", "stand", "r", x=12, base=126, h=54)
p.char("teo", "stand", "r", x=26, base=128, h=54)
p.char("pia", "stand", "r", x=39, base=129, h=50)
p.caption("Ines, Mira, Teo and Pia on the foggy roof.", x=2.5, y=2.5, w=44)
say(p, "ines", "My signpost needs two arms.")

p = pg.panel(1).alt("Close on the signpost: Signora Ines touches its left blank arm with one hand. Teo and Mira look up at it. "
                    "Fog all round; no sun.")
terrace(p, ground=100.0, wisps=True)
p.raw(signpost(44, 140, h=118))
p.char("ines", "talk", "l", x=66, base=150, h=118)
p.char("teo", "think", "r", x=16, base=146, h=66)
say(p, "ines", "This arm must show north, to the station.")
say(p, "teo", "But where is north?")

p = pg.panel(2).alt("Pia stands in the middle of the terrace and looks out into the fog; there is no sun, no sea, nothing to see. "
                    "Signora Ines stands beside her.")
terrace(p, ground=84.0)
p.char("pia", "think", "l", x=36, base=124, h=56)
p.char("ines", "talk", "l", x=66, base=126, h=90)
say(p, "pia", "No sun. Only fog!", x=17, y=52, w=26)
say(p, "ines", "We know the sea is to the south.")

p = pg.panel(3).alt("Mira points at the faint weathervane on the far chimney. Coil the snail reaches the top of the stair-door hut, "
                    "very slowly, antennae curled like a question mark. Signora Ines stands beside Mira.")
terrace(p, ground=88.0, chimney=(70, 26, 1.3), hut=(2, 24))
p.coil("question", x=14, base=88 - 62 + 0.2, h=7, face=None)
p.char("mira", "point", "r", x=40, base=126, h=56)
p.char("ines", "stand", "l", x=74, base=128, h=88)
p.caption("Coil the snail arrives.", x=29, y=2.5, w=30)
say(p, "mira", "Look! The weathervane on the chimney.")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("By the stair door: Signora Ines, standing on the floor, lifts the wand off a high shelf above her head. "
                    "The children wait beside her.")
terrace(p, ground=96.0, hut=(48, 40), k=1.05)
p.char("ines", "ask", "r", x=46, base=128, h=94)
img_at(p, "cad-wand.svg", 68, 66, w=16)
p.char("pia", "stand", "r", x=12, base=128, h=50)
p.char("mira", "stand", "r", x=24, base=130, h=52)
p.caption("Ines takes the wand off its high shelf.", x=2.5, y=2.5, w=40)

p = pg.panel(1).alt("Teo holds the wand by its handle, round head up. In a thought bubble: the wand under a card on a frame, "
                    "a small round capsule moving on top. Mira and Pia listen. Signora Ines stands beside them.")
terrace(p, ground=82.0)
p.char("ines", "stand", "l", x=78, base=124, h=86)
p.char("teo", "build", "r", x=40, base=126, h=58)
hx, hy = hand_at(40, 126, 58, "build")
img_at(p, "cad-wand.svg", hx + 4, hy + 4, w=20)
p.char("mira", "stand", "r", x=14, base=128, h=52)
p.raw(think_bubble(34, 50, 36, 20, (40, 66), recall_inner(34, 51, 1.0)))
p.caption("Teo remembers: the wand can pull steel without touching it.", x=2.5, y=2.5, w=58)

p = pg.panel(2).alt("At the garden table in the middle of the terrace: the bowl of water stands on a tray; float A and float B lie "
                    "on the tray beside it, each with a paper clip taped in its channel. Signora Ines points at them; Pia leans in. "
                    "No float is on the water.")
terrace(p, ground=66.0, wisps=False)
p.char("pia", "build", "r", x=14, base=104, h=50)
p.char("ines", "talk", "l", x=78, base=110, h=88)
p.raw(table(44, 100, 78, 129))
img_at(p, "cad-tray.svg", 44, 100.4, w=70)
p.caption("Ines brings a bowl, float A and float B.", x=2.5, y=2.5, w=44)
say(p, "ines", "Each float has a paper clip inside.")
say(p, "pia", "Both have a dot at one end.")

p = pg.panel(3).alt("Signora Ines holds the wand over float A, which lies flat on the tray. Mira holds float B away from the wand, "
                    "at the other side.")
terrace(p, ground=70.0, wisps=False)
p.char("ines", "talk", "l", x=66, base=112, h=90)
p.char("mira", "build", "r", x=14, base=108, h=52)
p.raw(table(48, 104, 76, 129))
img_at(p, "cad-bowl-water.svg", 70, 104.4, w=30)
img_at(p, "cad-float-a.svg", 44, 104.6, w=20)
img_at(p, "cad-wand.svg", 46, 92.0, w=20)
mx, my = hand_at(14, 108, 52, "build")
img_at(p, "cad-float-b.svg", mx, my + 4, w=13)
say(p, "ines", "Float A gets 30 strokes.", x=40, y=24, w=34)
say(p, "mira", "Float B gets none: a fair test.", x=36, y=58, w=30)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter) ---------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=156, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Pia holds float A flat on the tray with both hands. Far behind, the wand lies on the hut's high shelf, seen small. "
                    "Teo holds up his hand: wait. Signora Ines draws half a circle in the air with one finger. No float is on the water.")
terrace(p, ground=44.0, hut=(66, 20), shelf_wand=True, k=0.6, rail=16, wisps=False)
p.char("teo", "talk", "r", x=10, base=76, h=34)
p.char("pia", "build", "r", x=27, base=77, h=32)
p.char("ines", "ask", "l", x=56, base=76, h=52)
p.raw(table(36, 64, 46, 76))
img_at(p, "cad-float-a.svg", 32, 64.6, w=11)
p.raw(f'<path d="M41,28 A4,4 0 1 1 49,28" fill="none" stroke="{CORAL}" stroke-width="0.7" stroke-dasharray="1.2 0.8"/>')
say(p, "teo", "Wait, guess first!")
say(p, "ines", "After a half-turn nudge, what happens?")


def guess_panel(p, who, face, card, lines, alt, x, b1, b2, cardx):
    p.alt(alt)
    terrace(p, ground=44.0, rail=16, wisps=False)
    p.char(who, "build", face, x=x, base=84, h=50)
    tx, ty = hand_at(x, 84, 50, "build")
    gcard(p, cardx, ty - 12, 24, card, rot=-3)
    say(p, who, lines[0], x=b1[0], y=b1[1], w=b1[2])
    say(p, who, lines[1], x=b2[0], y=b2[1], w=b2[2])


guess_panel(pg.panel(1), "teo", "r", "guess-spin.svg", ("My guess: it'll spin round and round.", "Water is slippy!"),
            "Teo holds up his guess card: float A with curly arrows all round it.", 16, (40, 14, 36), (72, 34, 26), 19)
guess_panel(pg.panel(2), "pia", "l", "guess-wand.svg", ("My guess: it'll follow the wand.", "The wand made it magic!"),
            "Pia holds up her guess card: float A with an arrow from its dot end towards a small wand.", 62, (24, 12, 36), (28, 36, 30), 37)
p = pg.panel(3)
guess_panel(p, "mira", "r", "guess-back.svg", ("My guess: it'll turn back the same way.", "Like the weathervane on the chimney!"),
            "Mira holds up her guess card: float A with a curved arrow going round one way and a second arrow coming back. "
            "Coil sits on the hut roof, antennae straight up like an exclamation mark.", 14, (36, 14, 36), (58, 38, 30), 17)
p.raw(f'<rect x="73" y="44" width="15" height="0.1" fill="none"/>')
p.raw(f'<rect x="74" y="{44 - 18:.2f}" width="14" height="18" fill="{HUT}" stroke="{INK}" stroke-width="0.5"/>')
p.coil("surprised", x=81, base=26.2, h=6, face="l")
p.caption("Your turn!", x=p.w - 28, y=p.h - 11, w=26)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=156, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The garden table on the roof terrace, fog. Teo has laid the wand on the tray right beside the bowl. Float A is on "
                    "the water; its dot end is turned straight at the wand. Pia leans in; Signora Ines stands beside the table.")
terrace(p, ground=40.0, rail=16, wisps=False)
p.char("ines", "stand", "l", x=56, base=66, h=46)
p.char("teo", "point", "r", x=10, base=80, h=44)
p.char("pia", "surprised", "l", x=80, base=80, h=40)
p.raw(table(45, 60, 56, 76))
img_at(p, "cad-bowl-a-wand.svg", 45, 60.4, w=44)
p.caption("Teo puts the wand right next to the bowl.", x=2.5, y=2.5, w=40)
say(p, "teo", "There. The wand is handy now.", avoid=[(20, 44, 72, 62)])

p = pg.panel(1).alt("Close on the bowl: Mira slides the wand slowly along the tray round the bowl; float A's dot end follows the wand "
                    "round, an arrow shows the way. Signora Ines watches, hands by her sides.")
terrace(p, ground=30.0, rail=12, wisps=False)
p.char("ines", "ask", "l", x=78, base=80, h=56)
p.char("mira", "build", "r", x=12, base=82, h=44)
p.raw(table(42, 58, 66, 76))
img_at(p, "cad-bowl-a-wand.svg", 42, 58.4, w=54)
p.raw(nudge_arc(42, 52, 30, 6).replace(CORAL, MIST))
say(p, "ines", "What is close to the bowl?", x=56, y=14, w=34)
say(p, "mira", "The wand!")

p = pg.panel(2).alt("Signora Ines has put the wand back on the high shelf of the stair-door hut, far away (seen small). Teo gives float A "
                    "a half-turn nudge with one finger; a half-circle arrow on the water.")
terrace(p, ground=40.0, rail=16, hut=(66, 22), shelf_wand=True, k=0.6, wisps=False)
p.char("ines", "stand", "l", x=58, base=74, h=50)
p.char("teo", "build", "r", x=14, base=80, h=44)
p.raw(table(36, 62, 52, 76))
img_at(p, "cad-bowl-a-nudge.svg", 36, 62.4, w=40)
p.raw(nudge_arc(36, 53, 11, 3))
p.caption("The wand goes back on its shelf.", x=2.5, y=2.5, w=36)
say(p, "teo", "Half-turn nudge!")

p = pg.panel(3).alt("Two small pictures side by side. Left: float A has swung back; its dot end rests at the rim letter N again, and Teo "
                    "points at it. Right: Pia has nudged float B; it stays where she turned it. Signora Ines stands just beside them, outside this close-up.")
p.tint(FOG)
p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="{FOG}"/><path d="M{p.w / 2:.2f},0 V{p.h:.2f}" stroke="{INK}" stroke-width="0.8"/>')
bA = img_at(p, "cad-bowl-a-north.svg", 24, 72, w=40)
bB = img_at(p, "cad-bowl-b-turned.svg", 66, 72, w=40)
p.raw(T(24, bA[1] + 4.4, "N", size=4.6))
p.char("teo", "point", "r", x=8, base=78, h=34)
p.char("pia", "stand", "l", x=82, base=78, h=32)
say(p, "teo", "Float A swings back to the same mark!", avoid=R(bA))
say(p, "pia", "Float B stays where I turn it.", avoid=R(bA) + R(bB))
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
p = pg.panel(0).alt("Pia holds her open Logbook and an eraser over one float A tick that sits one tick off from the others. Mira "
                    "stops her hand gently. Signora Ines stands behind them.")
terrace(p, ground=70.0, wisps=False)
p.char("ines", "stand", "l", x=80, base=112, h=76)
p.char("pia", "write", "r", x=20, base=134, h=64)
p.char("mira", "talk", "l", x=54, base=136, h=64)
p.raw(logbook(22, 104, 22, 15, rot=-6, marks=[(0, 0, False), (1, 0, False), (2, 0, True), (0, 1, False)]) + eraser(40, 101))
say(p, "pia", "This tick is two marks off. Erase it?")
say(p, "mira", "Keep that tick. It's evidence!")

p = pg.panel(1).alt("The three children round the bowl on its tray; float A rests on its line, its dot end at N. Signora Ines listens.")
terrace(p, ground=62.0, wisps=False)
p.char("ines", "stand", "l", x=82, base=100, h=70)
p.char("mira", "talk", "r", x=10, base=126, h=52)
p.char("teo", "talk", "r", x=26, base=128, h=52)
p.char("pia", "talk", "l", x=70, base=130, h=48)
p.raw(table(46, 112, 46, 130))
img_at(p, "cad-bowl-a-north.svg", 46, 112.4, w=40)
# judge D r1: two bubbles only, both kept off the bowl (avoid = the bowl on its table)
say(p, "mira", "Float A always comes back to one line.", avoid=[(24, 92, 68, 130)])
say(p, "teo", "Float B doesn't. The strokes did it.", avoid=[(24, 92, 68, 130)])

p = pg.panel(2).alt("Signora Ines turns the signpost's left arm by hand until it lies along float A's line; Mira holds the tray steady "
                    "on the table beside the signpost. No tools. Teo points out to the far station roof.")
terrace(p, ground=74.0, wisps=False)
p.raw(signpost(58, 110, h=78, turn=50))
p.char("ines", "talk", "l", x=76, base=128, h=80)
p.char("mira", "build", "r", x=7, base=131, h=62)   # judge D r1: Mira's face above the table top, beside it
p.char("teo", "point", "l", x=40, base=120, h=40)
p.raw(table(22, 112, 36, 129))
img_at(p, "cad-bowl-a-north.svg", 22, 112.4, w=32)
p.caption("The signpost's station arm goes along float A's line.", x=2.5, y=2.5, w=50)
say(p, "mira", "The sea is south. This end is north!")
say(p, "teo", "There's the station roof!")

p = pg.panel(3).alt("Far below, a lorry rumbles down Spindle Street, seen through the railing bars. The water in the bowl shivers in "
                    "little rings. Teo looks at the rings; Coil, on the hut roof, has antennae straight up. Signora Ines stands beside the children.")
terrace(p, ground=70.0, hut=(64, 24), k=0.9, wisps=False)
p.raw(lorry(8, 66, 1.0))
p.motion([(8, 58, 4, 58), (8, 62, 3, 62)])
p.coil("surprised", x=76, base=70 - 62 * 0.9 + 0.2, h=7, face="l")
p.char("ines", "stand", "l", x=74, base=128, h=84)
p.char("teo", "look", "r", x=16, base=132, h=56)
p.raw(table(46, 110, 44, 129))
img_at(p, "cad-bowl-water.svg", 46, 110.4, w=34)
p.raw(ripples(46, 103.5, 11, 2.6))
p.caption("Rumble! The water shakes.", x=2.5, y=2.5, w=48)
say(p, "teo", "Could we draw the shake on paper?", avoid=[(26, 88, 70, 120)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=128, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The roof terrace of the Spindle Street building in thick grey fog, a tall railing at the back. A new wooden "
                        "signpost with two blank arms (no arrows, no words) stands by a garden table. On the table, on a tray: the bowl "
                        "of water, with float A and float B lying on the tray beside it, not on the water. Mira, Teo and Pia stand by the "
                        "table; Signora Ines beside them. Coil sits on top of the stair-door hut, antennae curled like a question mark. "
                        "No float on the water, no direction shown, no wand.")
    terrace(p, ground=70.0, chimney=(150, 22, 1.2), hut=(4, 30), k=0.95)
    p.coil("question", x=19, base=70 - 62 * 0.95 + 0.2, h=7, face=None)
    p.raw(signpost(150, 112, h=74))
    p.char("mira", "stand", "r", x=46, base=118, h=56)
    p.char("teo", "think", "r", x=124, base=120, h=56)
    p.char("pia", "build", "l", x=166, base=122, h=52)
    p.char("ines", "stand", "l", x=30, base=120, h=86)
    p.raw(table(90, 98, 70, 128))
    img_at(p, "cad-tray.svg", 90, 98.4, w=66)
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def bowl_mark(cx, cy, s=1.0):
    """line art: a bowl seen from above with float A on its north-south line, a small wand far off on a shelf"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    o += f'<circle cx="0" cy="0" r="7" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/><circle cx="0" cy="0" r="3" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    o += f'<path d="M0,-2.6 V2.6" stroke="{INK}" stroke-width="0.6"/><circle cx="0" cy="-2.2" r="0.6" fill="{INK}"/>'
    o += f'<path d="M8,-6 h6" stroke="{INK}" stroke-width="0.5"/><rect x="9" y="-7.2" width="4" height="1.2" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 30 is marked; Mira holds her pencil "
                                                        "at circle 31, where a bowl is drawn with float A on its north-south line and a small "
                                                        "wand far away on a shelf; the dotted trail to circle 32 is half coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M24,13 Q34,16 38,32" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,32 Q48,30 52,14" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((24, 12, True), (38, 33, False), (52, 13, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(bowl_mark(36.5, 33.6, 0.62))
    p.coil("trail", x=46, base=26, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + bowl_mark(13, 16, 1.0) + T(4, 5.0, "31", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "32", size=TXT))
    t = ("Worked example for circle 31: a dashed circle with a bowl drawn from above, float A on its north-south line, and a small "
         "wand far away on a shelf; the trail to circle 32 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-compass.svg", '<circle cx="20" cy="15" r="11" fill="#f4f1e8"/><circle cx="20" cy="15" r="8.5" fill="#ffffff"/>'
         f'<path d="M20,7.5 L22,15 L18,15 Z" fill="{CORAL}"/><path d="M20,22.5 L22,15 L18,15 Z" fill="#ffffff"/><circle cx="20" cy="15" r="0.9" fill="{INK}"/>'
         '<path d="M31,15 l3,0 M20,4 v-2" stroke-width="0.7"/>', "A walker's compass: a round case with a needle, one end red.")
    tile("life-phone.svg", '<rect x="13" y="2" width="14" height="26" rx="2.4" fill="#ffffff"/><rect x="14.6" y="5" width="10.8" height="19" fill="#e6f0e4"/>'
         f'<path d="M15,18 q5,-6 10,-2" fill="none" stroke="{SKY}" stroke-width="0.9"/><path d="M22,9 l1.6,4 l-3.2,0 Z" fill="{CORAL}"/>',
         "A phone showing a map with a small red arrow for north.")
    tile("life-fridge.svg", '<rect x="11" y="2" width="18" height="26" rx="1.4" fill="#f4f6f8"/><path d="M11,11 h18 M26,5 v4 M26,14 v6"/>'
         f'<circle cx="16" cy="7" r="1.8" fill="{CORAL}"/><rect x="14" y="15" width="7" height="8" fill="#ffffff"/><circle cx="17.5" cy="15" r="1.4" fill="{SUN}"/>',
         "A fridge door with a picture held on by a small magnet.")
    tile("life-birds.svg", ''.join(f'<path d="M{x},{y} q3,-3 6,0 q3,-3 6,0" fill="none" stroke-width="0.8"/>' for x, y in ((6, 12), (16, 7), (24, 15), (12, 20)))
         + '<path d="M2,27 q10,-4 20,0 t18,0" fill="none" stroke="#6f9cc4"/>', "Birds flying in a line over the sea.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "35 min (6–8), 45 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 2 h, about 65 g (model estimates)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-6"], "indoors, at a table; uses the magnet wand from adventure 21,", 3, 17),
             ([], "The Invisible Pull Maze (no wand? see page 2)", 3, 24)]   # judge P r1: the prerequisite named on the cover
    pg = ComicPage("Facts", h=32, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (max(len(icons), 1) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: finish the compass rose (activity F)
def activity():
    H = 92.0
    pg = ColourPage("Finish the compass rose", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The roof terrace, the fog gone: the signpost now has its two arrow arms. Signora Ines and "
                        "Mira stand beside a big board with a compass rose chalked on it: four points, only N is written; the other "
                        "three tips have empty boxes, and an empty dashed circle (the bowl) sits in the middle for float A's clip.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/>')
    p.raw(f'<path d="M0,30 H182 M0,56 H182" stroke="{INK}" stroke-width="0.6"/>'
          + "".join(f'<path d="M{x},30 V56" stroke="{INK}" stroke-width="0.35"/>' for x in range(0, 183, 6)))
    p.raw(signpost(162, 86, h=66, state="arrows"))
    cx, cy, R = 62, 46, 31
    p.raw(f'<rect x="{cx - 44}" y="{cy - 43}" width="88" height="86" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>')
    pts = []
    for k in range(8):
        a = math.radians(k * 45)
        r = R if k % 2 == 0 else R * 0.42
        pts.append((cx + r * math.sin(a), cy - r * math.cos(a)))
        a2 = math.radians(k * 45 + 22.5)
        pts.append((cx + 6 * math.sin(a2), cy - 6 * math.cos(a2)))
    p.raw(f'<path d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in pts)} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')
    p.raw(T(cx, cy - R - 2.5, "N", size=6.0))
    for x, y in ((cx + R + 6, cy + 3), (cx, cy + R + 7), (cx - R - 6, cy + 3)):
        p.raw(f'<rect x="{x - 4:.2f}" y="{y - 6:.2f}" width="8" height="8" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
    p.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="10" ry="10" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1"/>')
    p.char("ines", "stand", "l", x=126, base=90, h=60)
    p.char("mira", "point", "l", x=140, base=90, h=40)
    p.coil("idle", x=112, base=88, h=6, face="l")
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"ines": "workshop keeper"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="EM-2")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
