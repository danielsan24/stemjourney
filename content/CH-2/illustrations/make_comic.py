#!/usr/bin/env python3
"""CH-2 comic script (14-page booklet: tools/booklet_format.py CH-2; guide design/COMIC_HOWTO.md; bubble and scene helpers
from content/CH-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 strips activity.
The frame is the CAD render of make_comic_figs.py; loose strips are make_figs.strip2d. No English words are drawn in the
art: every word is a bubble, caption or fx; pens carry the single letters A and B (the pens' names in every locale).
Before page 11 no strip shows a colour (dots dark grey, no band). After it, every band colour also has its pattern.

Held on every panel (script.md): Pia's kitchen table; the trough always stands in a plastic washing-up bowl; Signora Rosa
stands at the table within reach in every kitchen panel. No scissors, knife, kettle or anything hot. Nobody puts a pen,
strip or finger in a mouth or near an eye; no cup or glass on the table. Coil sits on the window box outside the window.

Run: .venv/bin/python content/CH-2/illustrations/make_comic.py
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
WALL, TILE = "#f3e6cf", "#e2d3b6"
TABLE, TABLE_D = "#c99a63", "#9c7244"
BOWL = "#cfe0ee"
TXT = 4.6


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def kitchen(p, table=92.0, window=True, wx=None):
    """Pia's kitchen: wall with a tile band, a closed window with its inside sill (Coil's place), the table top"""
    w, h = p.w, p.h
    p.tint(WALL)
    o = [f'<rect x="0" y="{table - 22:.2f}" width="{w:.2f}" height="22" fill="{TILE}"/>']
    for i in range(int(w / 6) + 1):
        o.append(f'<path d="M{i * 6:.2f},{table - 22:.2f} v22" stroke="#cdbb98" stroke-width="0.3"/>')
    if window:
        x0 = (w - 34) if wx is None else wx
        o.append(f'<rect x="{x0:.2f}" y="8" width="28" height="30" fill="#cfe6f5" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{x0 + 14:.2f},8 v30 M{x0:.2f},23 h28" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{x0 - 2:.2f}" y="38" width="32" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))
    return (x0 + 6 if window else None)


def table_top(p, y, x0=0.0, x1=None):
    x1 = p.w if x1 is None else x1
    p.raw(f'<rect x="{x0:.2f}" y="{y:.2f}" width="{x1 - x0:.2f}" height="{p.h - y + 2:.2f}" fill="{TABLE}" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M{x0:.2f},{y + 4:.2f} H{x1:.2f}" stroke="{TABLE_D}" stroke-width="0.8"/>')


def bowl(p, cx, y, w, front=False):
    """the washing-up bowl on the table, seen a little from above: first the inside and the back rim, then (front=True, after the
    frame is drawn) the front wall, so that what stands in the bowl is inside it; returns the y of the bowl's floor line"""
    h = w * 0.32
    rx, ry, yr = w / 2, h * 0.42, y - h
    if not front:
        p.raw(f'<ellipse cx="{cx:.2f}" cy="{yr:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#e6f0f7" stroke="{INK}" stroke-width="0.6"/>')
    else:
        p.raw(f'<path d="M{cx - rx:.2f},{yr:.2f} A{rx:.2f},{ry:.2f} 0 0 0 {cx + rx:.2f},{yr:.2f} L{cx + w * 0.44:.2f},{y:.2f} L{cx - w * 0.44:.2f},{y:.2f} Z" '
              f'fill="{BOWL}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
    return yr + ry


def plate_in(p, name, cx, y, w):
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, y - hh, w=ww)


def jug(x, base, s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-5,-16 L5,-16 L6,0 L-6,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-5.4,-10 L5.4,-10 L6,0 L-6,0 Z" fill="{CAB}"/><path d="M-6,0 L-5,-16 L5,-16 L6,0 Z" fill="none" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M5.5,-13 q4,1 3,6 q-1,3 -3.4,3" fill="none" stroke="{INK}" stroke-width="0.6"/><path d="M-5,-16 l-2,-1.6" stroke="{INK}" stroke-width="0.5"/></g>')


def cup(x, base, n, cloudy=False, s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-3.6,-8 L3.6,-8 L2.8,0 L-2.8,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M-3.3,-5 L3.3,-5 L2.8,0 L-2.8,0 Z" fill="{"#eef0f2" if cloudy else "#e4f0f8"}"/>'
            f'<path d="M-3.6,-8 L3.6,-8 L2.8,0 L-2.8,0 Z" fill="none" stroke="{INK}" stroke-width="0.45"/></g>'
            + T(x, base + 5.2 * s, str(n), size=TXT))


def pot(x, base, tape="#f6edc8", liquid="#e4f0f8", s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-3.4,-7 L3.4,-7 L2.7,0 L-2.7,0 Z" fill="{liquid}" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="-3.2" y="-5" width="6.4" height="2" fill="{tape}" stroke="{INK}" stroke-width="0.25"/></g>')


def syr(x, ytip, L=14.0, col=None, tapec=None):
    o = f'<rect x="{x - 1.4:.2f}" y="{ytip - L:.2f}" width="2.8" height="{L - 1.5:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    if col:
        o += f'<rect x="{x - 1.0:.2f}" y="{ytip - L * 0.45:.2f}" width="2.0" height="{L * 0.45 - 1.6:.2f}" fill="{col}"/>'
    o += (f'<path d="M{x - 0.5:.2f},{ytip - 1.5:.2f} L{x:.2f},{ytip:.2f} L{x + 0.5:.2f},{ytip - 1.5:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
          f'<path d="M{x - 2.6:.2f},{ytip - L:.2f} h5.2 M{x:.2f},{ytip - L:.2f} v-4 M{x - 1.8:.2f},{ytip - L - 4:.2f} h3.6" stroke="{INK}" stroke-width="0.6"/>')
    if tapec:
        o += f'<rect x="{x - 1.6:.2f}" y="{ytip - L * 0.8:.2f}" width="3.2" height="2.2" fill="{tapec}" stroke="{INK}" stroke-width="0.25"/>'
    return o


def card(x, y, w, inner="?", rot=0):
    """a guess card held up: a question mark, or a pattern; no words drawn"""
    h = w * 0.7
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
         f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>')
    if inner == "?":
        o += T(w / 2, h * 0.75, "?", size=max(TXT, w * 0.5), colour=PLUM)
    else:
        o += f'<ellipse cx="{w / 2:.2f}" cy="{h / 2:.2f}" rx="{w * 0.36:.2f}" ry="{h * 0.26:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    return o + "</g>"


def looker(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle r="3" fill="#e8f4fb" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M2.1,2.1 L5.5,5.5" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/></g>')


def img_at(p, name, cx, bottom, w):
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, w=ww)
    return (cx - ww / 2, bottom - hh, ww, hh)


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


ROSA = "Signora Rosa stands at the table, within reach."
TY = 100.0     # table top in a 129 mm panel


def scene(p, chars, table=TY, coil=None, window=True):
    """kitchen, the characters behind the table, then the table top in front of them"""
    sill = kitchen(p, table=table, window=window)
    for who, pose, face, x, h in chars:
        p.char(who, pose, face, x=x, base=table + h * 0.2, h=h)
    if coil and sill is not None:
        p.coil(coil, x=sill + 4, base=38.0, h=8, face="l")
    table_top(p, table)

sys.path.insert(0, HERE)
import make_figs as M  # noqa: E402

PEN = "#2b2f33"
CAB = "#7b4fa0"


def frame_in(p, name, cx, base, w):
    """the washing-up bowl and the trough + frame (CAD render) standing in it; returns the render box"""
    y = bowl(p, cx, base, w * 1.2)
    box = img_at(p, name, cx, y + w * 0.035, w)
    bowl(p, cx, base, w * 1.2, front=True)
    return box


def penc(x, y, letter=None, ang=0.0, s=1.0, body=PEN):
    """a capped felt-tip lying / held; the tape carries a single letter (A or B), at least 12.8 pt"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.2f})">'
    o += (f'<rect x="-9" y="-1.6" width="18" height="3.2" rx="0.9" fill="{body}" stroke="{INK}" stroke-width="0.35"/>'
          f'<rect x="-10.5" y="-1.9" width="5.6" height="3.8" rx="1.0" fill="{body}" stroke="{INK}" stroke-width="0.35"/>')
    if letter:
        o += f'<rect x="-1.2" y="-2.9" width="6.2" height="5.8" fill="#f6edc8" stroke="{INK}" stroke-width="0.3"/>'
        o += T(1.9, 1.75, letter, size=4.8)
    return o + "</g>"


SKINS = {"mira": "#b07a52", "teo": "#6f4a33", "pia": "#f3d2b3", "rosa": "#c9906a"}


def thumb(p, who, x, y, r=1.7):
    """the fingers of a raised hand, drawn over the thing it holds"""
    p.raw(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r * 0.8:.2f}" fill="{SKINS[who]}" stroke="{INK}" stroke-width="0.5"/>')


def catnote(x, y, w=18.0, cut=False):
    """the cat drawing: black lines on white paper (cut: a thin strip is missing from its right edge)"""
    h = w * 0.75
    ww = w - (3.0 if cut else 0)
    s = w / 18.0
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{ww:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<g transform="translate({x + 7 * s:.2f},{y + 8 * s:.2f}) scale({s:.2f})" fill="none" stroke="{INK}" stroke-width="0.6" stroke-linecap="round">'
            f'<ellipse cx="0" cy="2" rx="5" ry="3.4"/><circle cx="-4" cy="-2.4" r="2.4"/><path d="M-5.8,-4 l0.4,-2 l1.2,1.4 M-2.6,-4.4 l0.6,-1.8 l0.8,1.6"/>'
            f'<path d="M5,2 q3,-1 2,-5"/></g>')


def card2(x, y, w, inner="dot"):
    """a 'my guess' card held up: a dot, a dot with '?', or a dot beside a brown pen mark; no words drawn"""
    h = w * 0.7
    o = (f'<g transform="translate({x:.2f},{y:.2f})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
         f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>')
    o += f'<circle cx="{w * 0.35:.2f}" cy="{h / 2:.2f}" r="{w * 0.1:.2f}" fill="{INK}"/>'
    if inner == "q":
        o += T(w * 0.72, h * 0.78, "?", size=max(TXT, w * 0.45), colour=PLUM)
    if inner == "brown":
        o += f'<rect x="{w * 0.58:.2f}" y="{h * 0.3:.2f}" width="{w * 0.3:.2f}" height="{h * 0.4:.2f}" rx="0.6" fill="{M.BROWN}"/>'
    return o + "</g>"


def strips_flat(x, y, keys, w=6.0, h=28.0, gap=2.0, bands=True, dot=None, names=False):
    """names: A / B or a little cat in each strip's dry top; strips lying flat / held up: keys from make_comic_figs.BANDS (A, B, brown, note); dot: plain dots, no bands"""
    import make_comic_figs as CF
    o = ""
    for i, k in enumerate(keys):
        bb = [((CF.I["START_LINE"] + mm) / 120.0, col) for mm, col in CF.BANDS[k]] if bands else ()
        o += M.strip2d(x + i * (w + gap), y, w, h, dot=None if bands else "start", bands=bb, wet=(95 / 120.0 if bands else None),
                       note=(k == "note" and not bands))
        if names:
            cx = x + i * (w + gap) + w / 2
            if k == "note":
                o += (f'<g transform="translate({cx:.2f},{y + h * 0.105:.2f}) scale({w / 12:.2f})" fill="none" stroke="{INK}" stroke-width="0.9">'
                      '<ellipse cx="0" cy="2" rx="4" ry="2.8"/><circle cx="-3.2" cy="-1.8" r="2"/><path d="M-4.8,-3 l0.3,-1.8 l1.1,1.2 M-2.2,-3.4 l0.5,-1.5 l0.8,1.4 M4,2 q2.4,-1 1.6,-4"/></g>')
            else:
                o += T(cx, y + h * 0.105 + 1.7, k)
    return o


def defs():
    return M.patterns()


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("Pia's family kitchen on a sunny Saturday. On the table a little black-line drawing of a cat on a piece of white kitchen roll, "
                    "no name on it, and two capped black felt-tips with tape labels A and B. Pia points at the drawing. Signora "
                    "Rosa smiles and will not tell. No strip, no water, no colour but black.")
p.raw(defs())
scene(p, [("pia", "point", "r", 16, 58), ("rosa", "talk", "l", 70, 80)])
p.raw(catnote(34, TY + 6, 20) + penc(66, TY + 10, "A", -8) + penc(64, TY + 18, "B", 6))
p.caption("A cat, drawn on kitchen roll, lies on Pia's table.", w=48)
sa(p, "pia", "Who drew my cat?", "r", 24, dx=4, dy=4)
sa(p, "rosa", "Not telling! Can you find out?", "l", 30, dy=-18, dx=4)

p = pg.panel(1).alt("Teo holds up pen A; Signora Rosa holds up pen B, smiling. Both pens are capped. The cat drawing lies on the table.")
scene(p, [("teo", "talk", "l", 24, 66), ("rosa", "talk", "r", 65, 80)])
hx, hy = hand_at(24, TY + 66 * 0.2, 66, "talk-l")
p.raw(penc(hx - 1.6, hy - 1, "A", -105, 1.0))
thumb(p, "teo", hx - 1.2, hy + 2.6, 2.0)
rx, ry = hand_at(65, TY + 80 * 0.2, 80, "talk-r")
p.raw(penc(rx - 0.5, ry - 1, "B", -80, 1.0) + catnote(34, TY + 8, 16))
thumb(p, "rosa", rx + 0.5, ry + 4.2, 2.2)
p.caption("Pen A is from Pia's kitchen. Pen B is Signora Rosa's.", w=44, x=2, y=2.5)
sa(p, "teo", "This one writes black.", "r", 20, dy=9, dx=-1)
sa(p, "rosa", "Mine writes black too.", "l", 25, dy=-21, dx=2)

p = pg.panel(2).alt("Two black test lines on white paper, marked A and B. Teo looks at them through his Looker, a small magnifier: in its circle "
                    "both lines are plain black, just thicker. Signora Rosa stands at the table behind him.")
scene(p, [("teo", "look", "r", 18, 64), ("rosa", "stand", "l", 74, 72)])
p.raw(f'<rect x="20" y="{TY + 5:.2f}" width="46" height="19" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
for yy, lt in ((TY + 10.5, "A"), (TY + 18.5, "B")):
    p.raw(T(26, yy + 1.7, lt) + f'<path d="M31,{yy:.2f} h30" stroke="{PEN}" stroke-width="1.3" stroke-linecap="round"/>')
p.raw(f'<circle cx="47" cy="{TY + 14.5:.2f}" r="8" fill="#e8f4fb" stroke="{INK}" stroke-width="0.9"/>'
      f'<path d="M40.2,{TY + 10.3:.2f} h13.6 M40.2,{TY + 18.7:.2f} h13.6" stroke="{PEN}" stroke-width="2.4"/><path d="M52.8,{TY + 20.2:.2f} l5.6,5.6" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>')
sa(p, "teo", "Both lines look just black.", "r", 23, dx=-2)

p = pg.panel(3).alt("Mira, chin on hand, looks from pen A to pen B lying on the table. Signora Rosa stands at the table. Coil the "
                    "snail sits on the window box outside the closed window, antennae in a question mark.")
scene(p, [("mira", "think", "r", 22, 62), ("rosa", "stand", "l", 71, 76)], coil="question")
p.raw(penc(46, TY + 10, "A", 0, 1.1) + penc(64, TY + 16, "B", 0, 1.1))
say(p, "mira", "Two black pens. How can we tell?")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Signora Rosa holds up a thin paper strip with a short black line across it, cut from the edge of the cat "
                    "drawing; the cut drawing lies on the table. No scissors in the picture. Pia and Teo look.")
p.raw(defs())
scene(p, [("rosa", "talk", "r", 22, 82), ("pia", "stand", "l", 54, 56), ("teo", "stand", "l", 74, 58)])
rx, ry = hand_at(22, TY + 82 * 0.2, 82, "talk-r")
p.raw(M.strip2d(rx - 2, ry - 30, 5, 30, dot=None, note=True, start=False) + catnote(36, TY + 6, 18, cut=True))
thumb(p, "rosa", rx + 0.6, ry - 0.5, 2.3)
p.caption("Signora Rosa cut a strip from the cat drawing. This strip is the mystery note.", w=56, x=2, y=2.5)
say(p, "rosa", "It has the black line.", avoid=[(rx - 4, ry - 32, rx + 5, ry + 2)])

p = pg.panel(1).alt("Pia points at the empty trough in a washing-up bowl, with the frame fitted: two uprights and the top bar. "
                    "Three paper strips lie on the table: one marked A, one marked B, one with the thick black line: the mystery note. Signora Rosa stands at the table.")
scene(p, [("pia", "point", "r", 14, 56), ("rosa", "stand", "l", 72, 74)], table=86.0)
frame_in(p, "cad-frame.svg", 50, 124, 50)
for i, lt in enumerate(("A", "B", None)):
    p.raw(M.strip2d(2.5 + i * 7.0, 95, 6, 30, dot="start", note=(lt is None)) + (T(5.5 + i * 7.0, 101.5, lt) if lt else ""))
say(p, "pia", "One strip for each pen.", 32, 20, w=36)
say(p, "pia", "And the note strip.", 48, 40, w=28)

p = pg.panel(2).alt("Mira holds a plain white strip and looks thoughtful. A small thought picture behind her: three plastic pots "
                    "and a jug of purple water. Signora Rosa stands at the table.")
scene(p, [("mira", "talk", "l", 25, 64), ("rosa", "stand", "l", 74, 72)])
hx, hy = hand_at(25, TY + 64 * 0.2, 64, "talk-l")
p.raw(M.strip2d(hx - 3.5, hy - 2, 5, 24, dot=None, start=False))
thumb(p, "mira", hx - 0.8, hy + 0.2, 2.0)
p.raw(f'<ellipse cx="63" cy="31" rx="17" ry="11" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="47" cy="43" r="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><circle cx="42.5" cy="48" r="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      + jug(55, 37, 0.6) + "".join(pot(63 + i * 5, 38, s=0.7) for i in range(3)))
p.raw(f'<path d="M45.6,46 L46,44" stroke="{INK}" stroke-width="0"/>')
p.caption("Cabbage water changed colour and showed us which cups were sour.", w=52, x=2, y=2.5)
sa(p, "mira", "Maybe water can help again.", "r", 24, dx=-1)

p = pg.panel(3).alt("All five round the table: Mira, Teo, Pia and Signora Rosa at the table, Coil on the window box outside. Pia "
                    "holds the yoghurt pot of water over the bowl, not yet poured. The trough in the bowl is empty.")
scene(p, [("rosa", "stand", "r", 16, 76), ("mira", "stand", "r", 34, 54), ("teo", "stand", "l", 54, 56), ("pia", "talk", "l", 75, 52)],
      coil="idle")
frame_in(p, "cad-frame.svg", 40, TY + 25, 30)
px, py = hand_at(75, TY + 52 * 0.2, 52, "talk-l")
p.raw(pot(px - 1, py + 4, s=1.1))
thumb(p, "pia", px + 1.4, py + 1, 1.8)
p.caption("Mira, Teo, Pia, Signora Rosa and Coil the snail get ready.", w=52, x=2, y=2.5)
say(p, "pia", "Ready, team?")
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
T6 = H6 - 20
p = pg.panel(0).alt("Teo holds up a flat hand: stop. Pia's pot stays above the bowl, nothing poured. Signora Rosa smiles. The "
                    "trough is empty, no strip on the frame.")
scene(p, [("teo", "point", "r", 16, 52), ("pia", "talk", "l", 54, 46), ("rosa", "cheer", "l", 74, 58)], table=T6, window=False)
frame_in(p, "cad-frame.svg", 34, H6 - 2, 22)
px, py = hand_at(54, T6 + 46 * 0.2, 46, "talk-l")
p.raw(pot(px - 1, py + 4, s=1.0))
thumb(p, "pia", px + 1.2, py + 1, 1.6)
say(p, "teo", "Wait! Guess first!")

p = pg.panel(1).alt("Teo holds up his own guess card with a plain black dot drawn on it. Signora Rosa stands at the table.")
scene(p, [("teo", "talk", "l", 24, 56), ("rosa", "stand", "l", 77.5, 58)], table=T6, window=False)
hx, hy = hand_at(24, T6 + 56 * 0.2, 56, "talk-l")
p.raw(card2(hx - 11, hy - 1, 14, "dot"))
thumb(p, "teo", hx + 0.6, hy + 2.5, 1.9)
AV = [(hx - 7, hy - 7, hx + 7, hy + 4)]
sa(p, "teo", "My guess: black stays black.", "r", 36, dy=-25, dx=-3)
sa(p, "teo", "Black is the darkest colour.", "r", 28, dy=2, dx=-2)

p = pg.panel(2).alt("Mira holds her guess card, a dot beside a brown mark, and points at the capped brown pen on the table. "
                    "Signora Rosa stands at the table.")
scene(p, [("mira", "talk", "l", 26, 56), ("rosa", "stand", "l", 75, 58)], table=T6, window=False)
hx, hy = hand_at(26, T6 + 56 * 0.2, 56, "talk-l")
p.raw(card2(hx - 11, hy - 1, 14, "brown") + penc(50, T6 + 10, None, 0, 1.3, body=M.BROWN))
thumb(p, "mira", hx + 0.6, hy + 2.5, 1.9)
sa(p, "mira", "My guess: only the brown pen changes.", "r", 38, dy=-24)
sa(p, "mira", "Brown looks muddy.", "r", 30, dy=0)

p = pg.panel(3).alt("Pia holds her guess card, a black dot with a question mark beside it. Behind her Signora "
                    "Rosa smiles. No strip in the trough.")
scene(p, [("pia", "talk", "l", 26, 52), ("rosa", "stand", "l", 77.5, 58)], table=T6, window=False)
hx, hy = hand_at(26, T6 + 52 * 0.2, 52, "talk-l")
p.raw(card2(hx - 11, hy - 1, 14, "q"))
thumb(p, "pia", hx + 0.6, hy + 2.5, 1.8)
sa(p, "pia", "My guess: black changes on wet paper.", "r", 38, dy=-26)
sa(p, "pia", "My pen smudged on my wet hand.", "r", 31, dy=3, dx=-2)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=144, first=13, page=11)
PAGE[0] = "p13"
H = pg.panels[0].h
TT = H - 22
p = pg.panel(0).alt("Pia's kitchen table, the trough in the bowl. Teo's practice strip hangs from the frame with its dot at the "
                    "very bottom end, under the water; a faint grey cloud spreads in the water. Signora Rosa at the table.")
p.raw(defs())
scene(p, [("teo", "surprised", "r", 16, 54), ("rosa", "stand", "l", 78, 52)], table=TT, window=False)
frame_in(p, "cad-frame-practice.svg", 48, H - 2, 38)
say(p, "teo", "My dot went into the water!", 50, 10, w=44)

p = pg.panel(1).alt("Mira points at the pencil start line on a new strip that Teo holds, its dot on the start line; the trough "
                    "with its fill line is beside them. Signora Rosa at the table.")
scene(p, [("mira", "point", "r", 15, 56), ("rosa", "stand", "l", 78, 54), ("teo", "talk", "l", 61, 46)], table=TT, window=False)
frame_in(p, "cad-frame.svg", 34, H - 2, 24)
hx, hy = hand_at(61, TT + 46 * 0.2, 46, "talk-l")
p.raw(M.strip2d(hx - 3, hy - 2, 6, 24, dot="start"))
thumb(p, "teo", hx + 0.4, hy + 0.4, 1.9)
say(p, "mira", "Too low! Dot on the start line.", x=44, y=10, w=44)

p = pg.panel(2).alt("The answer shows now: five strips hang on the frame. The star strip, the child's own pen, has green and blue bands. Pen A's black dot has opened into blue and yellow "
                    "bands; pen B's into green, pink and purple bands; the brown strip has pink and "
                    "yellow bands; the strips are marked with a star, A, B, Br and ?; each colour has its own pattern. The children lean in; Signora Rosa smiles.")
scene(p, [("pia", "cheer", "r", 11, 42), ("rosa", "cheer", "l", 77, 56)], table=TT, window=False)
frame_in(p, "cad-frame-bands.svg", 45, H - 1.5, 50)
say(p, "pia", "Black hides other colours!", 24, 10, w=40)

p = pg.panel(3).alt("Mira holds her guess card and rubs at it with the end of her pencil. Teo stops her hand gently. Signora "
                    "Rosa stands at the table; the brown strip lies on the table.")
scene(p, [("mira", "write", "r", 24, 58), ("teo", "talk", "l", 58, 56), ("rosa", "stand", "l", 77, 56)], table=TT, window=False)
hx, hy = hand_at(24, TT + 58 * 0.2, 58, "write")
p.raw(card2(hx - 6, hy - 4, 12, "brown") + strips_flat(6, TT + 2, ["brown"], w=5, h=18))
AV = [(hx - 7, hy - 5, hx + 7, hy + 5)]
say(p, "mira", "Erase my guess?", avoid=AV)
say(p, "teo", "No! Keep it. It taught us something.", avoid=AV)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=232, first=17, page=12)
PAGE[0] = "p17"
H = pg.panels[0].h
TT = H - 26
p = pg.panel(0).alt("Pia points down at three strips lying on the table: the note strip lies between pen A's strip and pen B's strip, all three dry, bands showing with "
                    "their patterns. Signora Rosa at the table.")
p.raw(defs())
scene(p, [("pia", "point", "r", 15, 60), ("rosa", "stand", "l", 72, 72)], table=TT - 24, window=False)
p.raw(strips_flat(26, TT - 19, ["A", "note", "B"], w=9, h=42, gap=5, names=True))
say(p, "pia", "Pen A and pen B look different.", 34, 20, w=40)

p = pg.panel(1).alt("The three strips side by side on the table: the note strip's bands sit at the same heights, with the same "
                    "colours and patterns, as pen B's. Mira traces from the note's bands to pen B's with her finger. Teo looks.")
scene(p, [("mira", "point", "r", 12, 56), ("teo", "talk", "l", 72, 54)], table=TT - 26, window=False)
p.raw(strips_flat(28, TT - 22, ["A", "note", "B"], w=9, h=44, gap=6, names=True))
p.raw(f'<path d="M50.8,{TT - 22 + 44 - (15 + 20) / 120 * 44:.2f} H59.2 M50.8,{TT - 22 + 44 - (15 + 46) / 120 * 44:.2f} H59.2 M50.8,{TT - 22 + 44 - (15 + 72) / 120 * 44:.2f} H59.2" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1 0.8"/>')
p.caption("The note strip has the same bands as pen B.", w=46, x=2, y=2.5)
say(p, "teo", "Same ink! Was it Signora Rosa?")

p = pg.panel(2).alt("Signora Rosa laughs and holds pen B; Pia cheers behind the cat drawing. Teo writes on a small board.")
scene(p, [("rosa", "cheer", "r", 19, 76), ("pia", "cheer", "l", 48, 52), ("teo", "write", "l", 73, 54)], table=TT, window=False)
hx, hy = hand_at(19, TT + 76 * 0.2, 76, "talk-r")
p.raw(penc(7, hy - 4, "B", -60, 1.0) + catnote(42, TT - 6, 14))
tx, ty = hand_at(73, TT + 54 * 0.2, 54, "write")
p.raw(f'<rect x="{tx - 12:.2f}" y="{ty - 1:.2f}" width="14" height="10" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      + "".join(f'<path d="M{tx - 10:.2f},{ty + 2 + i * 2.6:.2f} h10" stroke="{MIST}" stroke-width="0.4"/>' for i in range(3)))
say(p, "rosa", "Yes! I drew it to thank you.")

p = pg.panel(3).alt("Clearing up. Pia lifts a damp sheet of kitchen roll from the windowsill: a bean on it has split its skin and a "
                    "tiny white tip pokes out. Teo lowers his Looker to it. Coil on the window box, antennae in an exclamation mark.")
scene(p, [("pia", "stand", "r", 18, 54), ("teo", "look", "l", 64, 56)], table=TT, coil="surprised")
hx, hy = hand_at(18, TT + 54 * 0.2, 54, "build")
p.raw(f'<rect x="{hx - 2:.2f}" y="{hy - 3:.2f}" width="22" height="5" rx="0.8" fill="{M.ROLLC}" stroke="{INK}" stroke-width="0.4"/>'
      f'<ellipse cx="{hx + 10:.2f}" cy="{hy - 5.4:.2f}" rx="5" ry="3" fill="#c9a36b" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M{hx + 8:.2f},{hy - 8:.2f} q3,1.6 5,0.2" fill="none" stroke="{INK}" stroke-width="0.7"/>'
      f'<path d="M{hx + 13:.2f},{hy - 7.4:.2f} q2.4,-3 4.4,-1.4" fill="none" stroke="{INK}" stroke-width="2.0" stroke-linecap="round"/>'
      f'<path d="M{hx + 13:.2f},{hy - 7.4:.2f} q2.4,-3 4.4,-1.4" fill="none" stroke="#ffffff" stroke-width="1.3" stroke-linecap="round"/>' )
thumb(p, "pia", hx - 1, hy - 0.5, 2.0)
thumb(p, "pia", hx + 4, hy + 2.0, 2.0)
say(p, "teo", "A bean on wet paper is opening!", 30, 40, w=42)
p.caption("Next time: what is inside a bean?", w=40, x=2, y=2.5)
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Pia's kitchen table. In the middle the ink lab: the frame in its trough, in a washing-up bowl, with three white paper strips hanging. "
                        "A little black-line drawing of a cat and two capped black felt-tips with tape labels A and B lie beside it. Mira, Teo and Pia lean in; Teo holds his Looker. Signora Rosa stands at the table. Coil "
                        "sits on the window box outside the window, antennae in a question mark. No band, no colour on the strips.")
    sill = kitchen(p, table=92.0)
    for who, pose, face, x, h in (("rosa", "stand", "r", 18, 92), ("mira", "stand", "r", 43, 70), ("teo", "look", "l", 133, 70),
                                  ("pia", "think", "l", 157, 62)):
        p.char(who, pose, face, x=x, base=92 + h * 0.42, h=h)
    p.coil("question", x=sill + 4, base=38.0, h=9, face="l")
    table_top(p, 92.0)
    frame_in(p, "cad-frame-strips.svg", 91, 125, 64)
    p.raw(catnote(8, 99, 30) + penc(148, 104, "A", -8, 1.5) + penc(152, 117, "B", 6, 1.5))
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def strips_mark(cx, cy, s=1.0):
    """two small strips side by side, stripes at different heights (outline only)"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    for i, ys in enumerate(((-1.0, -4.0), (-2.5, -6.0, 1.0))):
        x = (i - 0.5) * 6.0
        o += f'<rect x="{x - 2:.2f}" y="-8" width="4" height="14" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
        o += f'<circle cx="{x:.2f}" cy="4.2" r="0.5" fill="{INK}"/>'
        for y in ys:
            o += f'<rect x="{x - 1.4:.2f}" y="{y:.2f}" width="2.8" height="1.2" fill="none" stroke="{INK}" stroke-width="0.35"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 26 is marked; Pia holds her pencil "
                                                        "at circle 27, where two small strips are drawn side by side with stripes "
                                                        "at different heights; the dotted trail to circle 28 is half coloured. "
                                                        "Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(strips_mark(38, 18.6, 0.62))
    p.coil("trail", x=46, base=24, h=5)
    p.char("pia", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + strips_mark(15, 16, 1.0) + T(4, 5.0, "27", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "28", size=TXT))
    t = ("Worked example for circle 27: a dashed circle with two small strips drawn side by side, their stripes at different "
         "heights; the trail to circle 28 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-rain.svg", '<rect x="10" y="9" width="20" height="18" fill="#ffffff"/>'
         + "".join(f'<path d="M13,{14 + i * 4} q3,1.6 6,0 t6,0" fill="none" stroke="#3f5aa8" stroke-width="0.7"/>' for i in range(3))
         + "".join(f'<path d="M{x},{y} l-1,2.4" stroke="#6f9cc4" stroke-width="0.6"/>' for x, y in ((8, 3), (16, 2), (24, 4), (32, 2), (36, 6))),
         "A letter in the rain: raindrops fall and the ink lines on the paper have gone fuzzy.")
    tile("life-green.svg", f'<rect x="8" y="12" width="24" height="6" rx="1.4" fill="{M.GREEN}"/><path d="M8,13 L3,15 L8,17 Z" fill="#ffffff"/>'
         f'<circle cx="16" cy="24" r="3" fill="{M.BLUE}"/><path d="M21,24 h4 M23,22 v4" stroke-width="0.8"/>'
         f'<circle cx="29" cy="24" r="3" fill="{M.YELLOW}"/>', "A green felt-tip pen; below it a blue spot plus a yellow spot.")
    tile("life-filter.svg", f'<path d="M8,6 L32,6 L22,26 L18,26 Z" fill="#fbf6ec"/><circle cx="20" cy="18" r="1.4" fill="{INK}"/>'
         f'<path d="M14,11 q6,-3 12,0" fill="none" stroke="{M.BLUE}" stroke-width="1.2"/><path d="M15.5,14 q4.5,-2 9,0" fill="none" stroke="{M.YELLOW}" stroke-width="1.2"/>',
         "A wet paper coffee filter with a pen dot; above the dot, a blue ring and a yellow ring.")
    tile("life-detective.svg", '<rect x="6" y="8" width="18" height="16" fill="#ffffff"/>'
         + "".join(f'<path d="M9,{12 + i * 3} h12" stroke="{INK}" stroke-width="0.5"/>' for i in range(4))
         + f'<circle cx="26" cy="16" r="6" fill="#e8f4fb" fill-opacity="0.7" stroke-width="0.9"/><path d="M30.5,20.5 l5,5" stroke-width="1.6"/>',
         "A handwritten note under a big magnifying glass.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "35 min (6–8), 50 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.9 h, 61 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-5"], "kitchen table, in a washing-up bowl; builds on: colours can tell us about a liquid", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: finish the strips (activity F)
def activity():
    H, D = 140.0, 40.0
    pg = ColourPage("Finish the strips", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. Pia's kitchen at the end of the day: a window with Coil on the window box outside. On "
                        "the table a frame with three strips: marked A, B and Br (brown); each shows "
                        "only a dot on the start line and a dashed wet edge, empty above. Mira, Teo and Pia stand with coloured "
                        "pencils on the table; Signora Rosa stands beside them.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/>')
    p.raw(f'<rect x="128" y="4" width="34" height="32" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<path d="M145,4 v32 M128,20 h34" stroke="{INK}" stroke-width="0.6"/><rect x="125" y="36" width="40" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    p.raw(f'<rect x="8" y="{6 + D}" width="5" height="62" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<rect x="99" y="{6 + D}" width="5" height="62" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<rect x="4" y="{3 + D}" width="104" height="4" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')
    for i, x in enumerate((22, 48, 74)):
        p.raw(f'<rect x="{x + 4}" y="{0.6 + D}" width="8" height="10" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<rect x="{x}" y="{10 + D}" width="16" height="64" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<path d="M{x + 1},{62 + D} h14" stroke="{INK}" stroke-width="0.4"/><circle cx="{x + 8}" cy="{62 + D}" r="1.2" fill="{INK}"/>'
              f'<path d="M{x},{22 + D} h16" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>')
        p.raw(T(x + 8, 17.6 + D, ("A", "B", ART("strip_brown", "Br"))[i], size=5.0))
    p.raw(f'<rect x="6" y="{68 + D}" width="100" height="12" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')     # the trough's front wall hides the strip ends
    p.char("rosa", "stand", "r", x=122, base=86 + D, h=60)
    p.char("mira", "stand", "r", x=141, base=88 + D, h=50)
    p.char("teo", "stand", "l", x=158, base=88 + D, h=52)
    p.char("pia", "stand", "l", x=173, base=88 + D, h=46)
    p.raw(f'<rect x="0" y="{80 + D}" width="182" height="20" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    for i in range(3):
        p.raw(f'<rect x="{126 + i * 16}" y="{86 + D}" width="12" height="2.6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5" transform="rotate(-8 {132 + i * 16} {87 + D})"/>')
    p.coil("idle", x=152, base=36, h=8, face="l")
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "rosa", "ines"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"rosa": "neighbour", "ines": "workshop keeper"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="CH-2")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
