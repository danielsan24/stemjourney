#!/usr/bin/env python3
"""MS-2 comic script (16-page booklet: tools/booklet_format.py MS-2; guide design/COMIC_HOWTO.md; reference MC-1).

20 panels: part 1 = panels 1-12 (booklet pages 4-6, before the instructions), part 2 = panels 13-20 (pages 13-14).
Also the cover, the facts strip, the who's who strip, the map-mark panel and its worked example (stamp), the
everyday-life tiles, the spot-the-differences page and the three guess cards. Characters are <use>s of
design/style/assets.svg (facing variants -l/-r, never mirrored: Pia's hearing aid stays on her LEFT ear). The clock is
the CAD render (make_comic_figs.py, from cadfig.py): run make_comic_figs.py first.

Held on every panel (script.md): wherever the clock or any water is drawn, Signora Ines stands right beside the sink.
Before page 13 the tank is empty and no jet, time, filled table or plot line is drawn.

Run: .venv/bin/python content/MS-2/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
STEEL, STEEL_D = "#dfe3e8", "#b9c0c8"
WATER = "#7fb3e6"
PAPER = "#ffffff"
SKIN = "#e9b98f"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


# ---------------------------------------------------------------- props (panel mm)
def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def sink(x, rim, w, depth=16.0, legs_to=None, drain=True):
    """the Hum Room's low workshop sink, cut open at the front: worktop band, steel basin, cabinet below.
    Returns the svg and the basin floor y (the clock stands there)."""
    fl = rim + depth
    o = [f'<rect x="{x - 5:.2f}" y="{rim - 2.5:.2f}" width="{w + 10:.2f}" height="3.2" rx="0.8" fill="#e9e4d8" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M{x:.2f},{rim + 0.7:.2f} L{x:.2f},{fl:.2f} L{x + w:.2f},{fl:.2f} L{x + w:.2f},{rim + 0.7:.2f}" fill="{STEEL}" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M{x + 1:.2f},{fl - 3:.2f} L{x + w - 1:.2f},{fl - 3:.2f}" stroke="{STEEL_D}" stroke-width="0.5"/>']
    if drain:
        o.append(f'<ellipse cx="{x + w - 7:.2f}" cy="{fl - 1.4:.2f}" rx="3" ry="0.9" fill="#6b7480" stroke="{INK}" stroke-width="0.4"/>')
    if legs_to:
        o.append(f'<rect x="{x - 3:.2f}" y="{fl:.2f}" width="{w + 6:.2f}" height="{legs_to - fl:.2f}" fill="#f3efe6" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{x + w / 2 + 3:.2f},{fl + 2:.2f} L{x + w / 2 + 3:.2f},{legs_to - 2:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    return "".join(o), fl


def clock(p, name, cx, floor_y, h):
    """the CAD-rendered clock standing on the basin floor (cx = middle of the render)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    p.img(F(name), cx - w / 2, floor_y - hh, h=h)
    return cx - w / 2, floor_y - hh, w, hh


def table(x, y, w, legs_to):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="3" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + 3:.2f}" width="2.4" height="{legs_to - y - 3:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 5.4:.2f}" y="{y + 3:.2f}" width="2.4" height="{legs_to - y - 3:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>')


def tower(x, y, s=1.0, wobble=0):
    """the half-built tower of wooden blocks (x = centre, y = table top)"""
    cols = [WOOD, SUN, "#c9a06a", LEAF, WOOD, CORAL]
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s}) rotate({wobble})">']
    for i, c in enumerate(cols):
        dx = (-1.2, 1.0, -0.6, 0.8, -1.0, 0.4)[i]
        o.append(f'<rect x="{-5 + dx:.2f}" y="{-3.4 * (i + 1):.2f}" width="10" height="3.4" fill="{c}" stroke="{INK}" stroke-width="0.5"/>')
    o.append("</g>")
    return "".join(o)


def block(x, y, s=1.0, c=SUN):
    return f'<rect x="{x - 4 * s:.2f}" y="{y - 1.7 * s:.2f}" width="{8 * s:.2f}" height="{3.4 * s:.2f}" fill="{c}" stroke="{INK}" stroke-width="0.5"/>'


def wall_clock(cx, cy, r, dots=True):
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r + 1.2}" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for k in range(12):
        a = math.radians(k * 30)
        o.append(f'<path d="M{cx + (r - 1.8) * math.sin(a):.2f},{cy - (r - 1.8) * math.cos(a):.2f} L{cx + (r - 0.5) * math.sin(a):.2f},'
                 f'{cy - (r - 0.5) * math.cos(a):.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<path d="M{cx},{cy} L{cx - r * 0.45:.2f},{cy + r * 0.3:.2f} M{cx},{cy} L{cx + r * 0.1:.2f},{cy - r * 0.75:.2f}" '
             f'stroke="{INK}" stroke-width="0.8" stroke-linecap="round"/>')
    if dots:
        o += [f'<circle cx="{cx - 3 + 3 * i}" cy="{cy - r - 4}" r="0.9" fill="{MIST}"/>' for i in range(3)]
    return "".join(o)


def pour_bottle(x, y, s=1.0, tilt=0, water=False):
    """the plastic pouring bottle, cap on (x, y = bottom middle)"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({tilt}) scale({s})">',
         f'<path d="M-4,0 L-4,-13 Q-4,-16 -1.6,-17.5 L-1.6,-20 L1.6,-20 L1.6,-17.5 Q4,-16 4,-13 L4,0 Z" fill="#dcecf8" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M-3.2,-1 L-3.2,-10 L3.2,-10 L3.2,-1 Z" fill="{WATER}" opacity="0.6"/>' if water else "",
         f'<rect x="-2" y="-22.4" width="4" height="2.6" rx="0.5" fill="{LEAF}" stroke="{INK}" stroke-width="0.5"/>' if not water else "",
         "</g>"]
    return "".join(o)


def phone(x, y, s=1.0):
    """a phone timer, screen blank (no time is ever shown before page 13)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-3" y="-5.5" width="6" height="11" rx="1.2" fill="#3b3f46" '
            f'stroke="{INK}" stroke-width="0.5"/><rect x="-2.3" y="-4.4" width="4.6" height="8" rx="0.4" fill="#cfe4f6"/>'
            f'<circle cx="0" cy="2" r="1.3" fill="{CORAL}"/></g>')


def logbook(x, y, w, h, rows=(), rot=-3, size=TXT, under=None):
    """Mira's yellow Logbook, open, with big words / numbers (>= 4.52 mm). rows: [(text, x_off, y_off, colour)]"""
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


def card(x, y, w, kind, letter_size=TXT, face_down=False, rot=0):
    """a guess card (the picture choice of page 6): letter, then T and L each with a time bar.
    A: the two bars the same length; B: T long, L short; C: L long, T short. No water, no jet, no number."""
    h = w * 0.68
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.05:.2f}" fill="{"#fff1c2" if not face_down else SKY}" '
         f'stroke="{INK}" stroke-width="{max(0.4, w * 0.014):.2f}"/>']
    if face_down:
        o.append(f'<path d="M{w * 0.15:.2f},{h * 0.2:.2f} L{w * 0.85:.2f},{h * 0.8:.2f} M{w * 0.85:.2f},{h * 0.2:.2f} L{w * 0.15:.2f},{h * 0.8:.2f}" '
                 f'stroke="#ffffff" stroke-width="{w * 0.03:.2f}" opacity="0.6"/>')
    else:
        ls = letter_size
        o.append(T(w * 0.14, h * 0.5 + ls * 0.45, kind, size=min(ls * 1.25, h * 0.5), colour=PLUM))
        full = w * 0.52
        bars = {"A": (0.62, 0.62), "B": (1.0, 0.36), "C": (0.36, 1.0)}[kind]
        for i, (lab, frac) in enumerate(zip(("T", "L"), bars)):
            yy = h * (0.32 + 0.4 * i)
            o.append(T(w * 0.35, yy + ls * 0.36, lab, size=ls))
            o.append(f'<rect x="{w * 0.43:.2f}" y="{yy - h * 0.1:.2f}" width="{full * frac:.2f}" height="{h * 0.2:.2f}" rx="{h * 0.05:.2f}" '
                     f'fill="{CORAL if lab == "T" else SKY}" stroke="{INK}" stroke-width="{max(0.35, w * 0.01):.2f}"/>')
    o.append("</g>")
    return "".join(o), h


def thought(cx, cy, rx, ry, inner, src):
    """a thought cloud with an inner picture, and three small circles to the thinker's head"""
    o = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
    for i, r in enumerate((1.8, 1.3, 0.9)):
        t = (i + 1) / 4
        o.append(f'<circle cx="{cx + (src[0] - cx) * (0.55 + t * 0.4):.2f}" cy="{cy + (src[1] - cy) * (0.55 + t * 0.4):.2f}" r="{r}" '
                 f'fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    return "".join(o) + inner


def joined_bottles(cx, cy, s=1.0):
    """two bottles joined neck to neck: water going down, a bubble of air going up through the hole between them"""
    o = [f'<g transform="translate({cx},{cy}) scale({s})">',
         f'<path d="M-5,-22 L5,-22 L5,-7 Q5,-4 1.4,-2.5 L1.4,0 L-1.4,0 L-1.4,-2.5 Q-5,-4 -5,-7 Z" fill="#dcecf8" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M-4.4,-21.4 L4.4,-21.4 L4.4,-14 L-4.4,-14 Z" fill="{WATER}" opacity="0.7"/>',
         f'<path d="M-5,22 L5,22 L5,7 Q5,4 1.4,2.5 L1.4,0 L-1.4,0 L-1.4,2.5 Q-5,4 -5,7 Z" fill="#dcecf8" stroke="{INK}" stroke-width="0.6"/>',
         f'<path d="M-4.4,21.4 L4.4,21.4 L4.4,12 L-4.4,12 Z" fill="{WATER}" opacity="0.7"/>',
         f'<path d="M-0.5,-13 L-0.5,10" stroke="{SKY}" stroke-width="1.2"/>',
         f'<path d="M-2.2,4 l1.7,2.4 l1.7,-2.4" fill="none" stroke="{SKY}" stroke-width="0.6"/>',
         f'<circle cx="1.0" cy="-5" r="1.3" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>',
         f'<circle cx="1.6" cy="-10" r="1.0" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>',
         f'<path d="M3.2,-3 l0,-5 m-1.1,1.4 l1.1,-1.4 l1.1,1.4" fill="none" stroke="{INK}" stroke-width="0.4"/>',
         "</g>"]
    return "".join(o)


def zoom_circle(path, cx, cy, r, src_xy=None, k=0.92):
    m, w, h = nest_svg(path, 0, 0, w=2 * r * k)
    if h > 2 * r * k:
        m, w, h = nest_svg(path, 0, 0, h=2 * r * k)
    o = ""
    if src_xy:
        o += (f'<line x1="{src_xy[0]:.2f}" y1="{src_xy[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" '
              f'stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
    uid = f"zc{int(cx * 10)}{int(cy * 10)}"
    return (o + f'<defs><clipPath id="{uid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
            f'<g clip-path="url(#{uid})"><g transform="translate({cx - w / 2:.2f},{cy - h / 2:.2f})">{m}</g></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.8"/>')


def hand_at(x, base, h, pose):
    """where a character's hand is in the asset symbol (measured on the contact sheet, as in FL-3), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


def dotted_landing(x0, y, x1):
    return (f'<path d="M{x0:.2f},{y:.2f} Q{(x0 + x1) / 2:.2f},{y - 3:.2f} {x1:.2f},{y:.2f}" fill="none" stroke="{SKY}" '
            f'stroke-width="0.6" stroke-dasharray="1 1.2" opacity="0.8"/>'
            f'<ellipse cx="{x1:.2f}" cy="{y:.2f}" rx="1.6" ry="0.5" fill="none" stroke="{SKY}" stroke-width="0.5" stroke-dasharray="0.8 0.8"/>')


def jet2d(x0, y0, length, drop=2.2, w=1.2):
    """a short, low jet in panel mm (after the reveal only: the CAD renders carry their own jet)"""
    pts = [(x0 - length * t, y0 + drop * t * t) for t in [i / 10 for i in range(11)]]
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    return (f'<path d="{d}" fill="none" stroke="{WATER}" stroke-width="{w + 0.5}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{SKY}" stroke-width="{w * 0.45}" stroke-linecap="round"/>')


# ---------------------------------------------------------------- bubble tails (MC-1's say / tail_lint, unchanged)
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


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(22, 26, 30, 34, 38, 42), below=None):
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
                if cy > my + 4.0:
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
    for sc, cx, cy, ww in cands[:900]:
        tip, r = _tip(c, cx, cy, gap)
        if tip is None or r > TAIL_MAX - 0.05:
            why["tail"] += 1
            continue
        if any(_seg_rect(cx, cy, tip[0], tip[1], t) for t in taken):
            why["cross"] += 1
            continue
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, cx, cy, w=ww, tail_to=tip)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


def sink_scene(p, sx, rim, sw, dev, dev_h, dev_dx=0.0, legs_to=129, ines=None, depth=16.0):
    """the sink with the clock on its floor; ines = (x, h, face, pose): Signora Ines right beside the sink"""
    s, fl = sink(sx, rim, sw, depth=depth, legs_to=legs_to)
    p.raw(s)
    box = clock(p, dev, sx + sw / 2 + dev_dx, fl, dev_h) if dev else None
    return fl, box


# ================================================================ PART 1 (pages 4-6)
SINK_ALT = "Signora Ines stands right beside the sink, behind its edge, within reach."


def ines_sink(p, sx=30, sw=42, rim=94, depth=16, dev="cad-dev-empty.svg", dev_h=46, ix=80, ih=100, ibase=None, pose="stand",
              face="l", dev_dx=0.0, legs_to=None):
    """Signora Ines behind the sink's edge (drawn first), then the sink and the clock on its floor"""
    if ix is not None:
        p.char("ines", pose, face, x=ix, base=ibase or rim + 34, h=ih)
    s, fl = sink(sx, rim, sw, depth=depth, legs_to=legs_to or p.h)
    p.raw(s)
    box = clock(p, dev, sx + sw / 2 + dev_dx, fl - 0.6, dev_h) if dev else None
    return fl, box


def R(b):
    return [(b[0], b[1], b[0] + b[2], b[1] + b[3])]


# page 4: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).bg("humroom", pan=0.15).alt("The Hum Room. On the wall, the old round clock has stopped: its hands do not "
                                           "move. Teo, in his coral-red boots, looks up at it. Behind him Mira and Pia stand at "
                                           "the table by a half-built tower of wooden blocks. No water anywhere, no water clock yet.")
p.raw(wall_clock(66, 26, 9))
p.char("mira", "stand", "r", x=50, base=114, h=54)
p.char("pia", "stand", "l", x=76, base=114, h=52)
p.raw(table(40, 98, 48, 116) + tower(63, 98, 0.9))
p.char("teo", "surprised", "r", x=20, base=126, h=74)
p.caption("The Hum Room clock has stopped.")
say(p, "teo", "Our tower game needs a clock!", avoid=[(55, 12, 78, 37)])

p = pg.panel(1).bg("humroom", pan=0.7, zoom=1.45).alt("At the table: Pia puts one more wooden block on the tower and it "
                                                      "wobbles. Mira holds her Logbook; Teo watches, hands on the table.")
p.char("teo", "stand", "r", x=10, base=132, h=58)
p.char("mira", "write", "l", x=80, base=134, h=60)
p.char("pia", "build", "l", x=56, base=136, h=60)
p.raw(table(2, 108, 85, 129) + tower(28, 108, 1.2, wobble=-4))
hx, hy = hand_at(56, 136, 60, "build")
p.raw(block(hx, hy - 1, 1.2, CORAL))
p.motion([(20, 88, 17, 82), (38, 88, 41, 82)], INK)
p.caption("Mira, Teo and Pia play the tower game.")
p.fx("Wobble!", 22, 80, size=6, rot=-6)
say(p, "pia", "Each turn must be the same time!", avoid=[(18, 86, 40, 110), (6, 72, 40, 88)])

p = pg.panel(2).bg("humroom", pan=0.45, zoom=1.0).alt("The Hum Room's low sink, its rim at the children's waist, drain open. "
                                                     "On the sink floor stands the printed water clock: the round tank on its "
                                                     "foot, the big bottle lying along the two ribs, the scale on the rim, the "
                                                     "stopper in hole 2. The tank is empty: no water, no jet, nothing on a timer. "
                                                     + SINK_ALT + " Mira and Teo face her.")
fl, bx = ines_sink(p, sx=26, sw=50, rim=92, dev_h=56, ix=80, pose="talk", face="l")
p.char("mira", "stand", "r", x=9, base=134, h=56)
p.char("teo", "stand", "r", x=22, base=138, h=48)
p.caption("Signora Ines printed a water clock.")
say(p, "ines", "One filling gives two turns: T and L.", avoid=R(bx))

p = pg.panel(3).bg("humroom", pan=0.9, zoom=1.7).alt("Close on the scale of the clock: the Fill triangle and the lines 150, "
                                                     "130, 80 and 60; beside them two bars of the same length, T from 150 to "
                                                     "130 and L from 80 to 60. Mira points at them. Teo looks up at Signora "
                                                     "Ines, who stands right beside the sink at the edge of the picture. No water, no jet.")
p.char("ines", "stand", "r", x=6, base=104, h=92)
SW, SH = nest_svg(F("cad-dev-scale.svg"), 0, 0, h=80)[1:]
SX, SY = 24, 30
p.img(F("cad-dev-scale.svg"), SX, SY, h=80)
p.char("mira", "point", "l", x=88, base=138, h=80)
p.char("teo", "look", "r", x=14, base=142, h=50)
say(p, "mira", "T and L: both drops are 20 millimetres.", avoid=[(SX, SY, SX + SW, SY + 70)])
say(p, "teo", "Can one filling make two fair turns?", avoid=[(SX, SY, SX + SW, SY + 66)])
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).bg("humroom", pan=0.55, zoom=1.2).alt("At the sink: Pia bends to look at the bottom of the tank's front. A "
                                                      "round close-up shows the two small open holes side by side, one with 1 dot, "
                                                      "one with 2 dots, a yellow ring round each hole; no stopper yet. Coil sits on the sink's "
                                                      "edge, level with the L mark on the scale. " + SINK_ALT +
                                                      " The tank is empty: no water, no jet.")
fl, bx = ines_sink(p, sx=34, sw=44, rim=96, dev="cad-dev-empty-s0.svg", dev_h=50, ix=84)
p.raw(zoom_circle(F("cad-dev-holes.svg"), 24, 40, 17, src_xy=(bx[0] + bx[2] * 0.2, fl - 4), k=1.0))
p.coil("idle", x=72, base=94, h=6, face="l")
p.char("pia", "point", "r", x=12, base=140, h=56)
p.caption("Coil the snail sits by the L.")
say(p, "pia", "Look! The tank has two holes.", avoid=[(7, 23, 41, 57)] + R(bx))

p = pg.panel(1).bg("humroom", pan=0.25, zoom=1.1).alt("Signora Ines, right beside the sink, holds up the closed plastic pouring "
                                                      "bottle. Teo spreads his arms wide. Pia listens. No water in the tank.")
p.char("ines", "talk", "r", x=62, base=128, h=100)
hx, hy = hand_at(62, 128, 100, "talk-r")
s, fl = sink(70, 96, 30, legs_to=129)
p.raw(s)
p.raw(pour_bottle(hx + 1.5, hy + 5, 0.8))
p.char("teo", "surprised", "r", x=16, base=134, h=68)
p.char("pia", "stand", "r", x=36, base=138, h=56)
say(p, "ines", "I can fill it again for each turn.")
say(p, "teo", "One filling is quicker!")

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.25).alt("Teo's hand was half-way to the pouring bottle in Signora Ines's hand; "
                                                       "he stops, turns back, and holds his fist out to the others for the "
                                                       "Guess-then-Go tap. Signora Ines stays right beside the sink, the bottle "
                                                       "closed. No water in the tank.")
p.char("ines", "talk", "l", x=72, base=128, h=100)
hx, hy = hand_at(72, 128, 100, "talk-l")
s, fl = sink(60, 98, 40, legs_to=129)
p.raw(s)
p.raw(pour_bottle(hx - 1, hy + 5, 0.8))
p.char("pia", "build", "r", x=12, base=140, h=52)
p.char("teo", "point", "l", x=40, base=134, h=66)
p.motion([(46, 82, 50, 79), (46, 86, 51, 86)], INK)
say(p, "teo", "Wait! Guess-then-Go first!", avoid=[(56, 0, 89, 129)], widths=(32, 36))
say(p, "ines", "How could you find out?")

p = pg.panel(3).bg("humroom", pan=0.35, zoom=1.5).alt("Pia looks down into the open top of the empty tank. A thought picture "
                                                      "beside her head: two bottles joined neck to neck, water going down and a "
                                                      "bubble of air going up through the hole between them. " + SINK_ALT +
                                                      " No water in the tank.")
fl, bx = ines_sink(p, sx=34, sw=40, rim=100, depth=14, dev_h=56, ix=84, ih=106)
p.char("pia", "stand", "r", x=16, base=140, h=66)
p.raw(thought(19, 54, 10, 13, joined_bottles(19, 54, 0.5), (19, 84)))
p.caption("Pia remembers: air must get in, or water can't get out.", w=62)   # fx-r5-MS-2-1: E, R, M r1 (no back-reference)
say(p, "pia", "This tank is open, so air gets in.", avoid=[(8, 40, 30, 68)] + R(bx))
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=160, first=9, page=6)
PAGE[0] = "p9"
p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.1).alt("Around the sink: Signora Ines stands right beside it, hands behind her "
                                                     "back. Mira, Teo and Pia each hold a card, face down. The clock is empty: "
                                                     "no water, no jet, no times.")
fl, bx = ines_sink(p, sx=50, sw=30, rim=56, depth=9, dev_h=24, ix=80, ih=64, ibase=78)
for (who, x, h) in (("mira", 10, 44), ("teo", 25, 42), ("pia", 40, 40)):
    p.char(who, "build", "r", x=x, base=80, h=h)
    hx, hy = hand_at(x, 80, h, "build")
    p.raw(card(hx - 4, hy - 3.5, 8, "A", face_down=True)[0])
say(p, "ines", "Will T and L take the same time?", avoid=R(bx))

p = pg.panel(1).bg("humroom", pan=0.8, zoom=1.4).alt("Mira holds up card A: the letters T and L, each with a time bar; the "
                                                    "two bars are the same length. Signora Ines stands right beside the sink "
                                                    "at the edge of the picture. No water, no jet, no times.")
p.char("ines", "stand", "l", x=86, base=82, h=70)
s, fl = sink(68, 58, 30, depth=9, legs_to=78)
p.raw(s)
p.char("mira", "build", "r", x=16, base=80, h=50)
hx, hy = hand_at(16, 80, 50, "build")
cs, ch = card(hx + 1, hy - 12, 24, "A")
p.raw(cs)
CA = [(hx + 1, hy - 12, hx + 25, hy + 5)]
say(p, "mira", "My guess: the same.", avoid=CA)
say(p, "mira", "Both drops are 20 millimetres.", avoid=CA, widths=(30, 34))

p = pg.panel(2).bg("humroom", pan=0.2, zoom=1.4).alt("Teo holds up card B: T's time bar is long, L's is short. Signora Ines "
                                                    "stands right beside the sink at the edge of the picture. No water, no jet, no times.")
p.char("ines", "stand", "r", x=2, base=82, h=70)
s, fl = sink(-8, 58, 28, depth=9, legs_to=78)
p.raw(s)
p.char("teo", "build", "l", x=72, base=80, h=50)
hx, hy = hand_at(72, 80, 50, "build")
cs, ch = card(hx - 12, hy - 4, 24, "B")
p.raw(cs)
CB = [(hx - 25, hy - 12, hx - 1, hy + 5)]
say(p, "teo", "My guess: T takes longer.", x=40, y=13, w=32)
say(p, "teo", "T goes first.", x=54, y=33, w=22)

p = pg.panel(3).bg("humroom", pan=0.5, zoom=1.15).alt("Pia holds up card C: L's time bar is long, T's is short, "
                                                     "and Coil sits on the sink's edge by the L mark of the scale. "
                                                     + SINK_ALT + " The clock is empty: no water, "
                                                     "no jet, no times.")
fl, bx = ines_sink(p, sx=50, sw=30, rim=54, depth=9, dev_h=22, ix=84, ih=58, ibase=76)
p.coil("idle", x=76, base=52.5, h=5, face="l")
p.char("pia", "build", "r", x=14, base=80, h=48)
hx, hy = hand_at(14, 80, 48, "build")
cs, ch = card(hx + 1, hy - 11, 22, "C")
p.raw(cs)
CC = [(hx + 1, hy - 11, hx + 23, hy + 5)] + R(bx)
p.fx("Tap!", 42, 72, size=6, rot=-6)
say(p, "pia", "My guess: L takes longer.", x=36, y=13, w=34)
say(p, "pia", "Coil is slow. Coil sits by L!", x=40, y=34, w=30)  # fx-r6-MS-2-3: E r2
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 13-14)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=13)
PAGE[0] = "p13"
p = pg.panel(0).bg("humroom", pan=0.3, zoom=1.15).alt("Later: the tank is empty after the third run; " + SINK_ALT +
                                                      " Hands off the clock. On the table, Mira's Logbook is open at the hole 1 "
                                                      "table, the middle times circled: T 12 and L 18. Teo holds the phone timer "
                                                      "and looks at his card B; Pia taps card C. Coil on the sink's edge.")
fl, bx = ines_sink(p, sx=50, sw=34, rim=70, depth=12, dev_h=34, ix=84, ih=84, ibase=104)
p.coil("question", x=78, base=68.5, h=6, face="l")
p.char("mira", "talk", "r", x=12, base=124, h=60)
p.char("teo", "build", "l", x=72, base=124, h=52)
hx, hy = hand_at(72, 124, 52, "build")
p.raw(phone(hx, hy - 2, 0.9))
p.char("pia", "stand", "r", x=44, base=126, h=50)
p.raw(table(2, 104, 84, 129))
p.raw(logbook(4, 96, 28, 16, [("T 12", 1.5, 6.6, INK), ("L 18", 1.5, 13.8, INK)], rot=-2,
              under=f'<ellipse cx="9.5" cy="5.2" rx="4.4" ry="3.2" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
                    f'<ellipse cx="9.5" cy="12.4" rx="4.4" ry="3.2" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'))
p.raw(card(28, 105, 14, "C", rot=-4)[0] + card(56, 105, 14, "B", rot=4)[0])
p.caption("Three runs with hole 1.")
say(p, "mira", "T about 12 seconds, L about 18!", avoid=[(2, 93, 34, 113)] + R(bx))

p = pg.panel(1).bg("humroom", pan=0.6, zoom=1.35).alt("A run in progress, seen from the side of the sink: the pointer's top "
                                                      "is between 80 and 60; the jet from hole 1 is short and low. A faint "
                                                      "dotted line on the sink floor shows where the jet landed at the Fill "
                                                      "line, further out. Teo stands back, not leaning on the sink, and looks "
                                                      "through the Looker at the jet; Pia points at hole 2's two dots. "
                                                      "Signora Ines stands right beside the sink, hands off the clock.")
p.char("ines", "stand", "l", x=86, base=130, h=100)
s, fl = sink(6, 78, 72, depth=18, legs_to=129)
p.raw(s)
bx = clock(p, "cad-dev-low1.svg", 42, fl - 0.6, 58)
p.char("teo", "look", "r", x=10, base=148, h=54)
p.char("pia", "point", "l", x=62, base=134, h=46)
p.fx("Pssss…", 20, 66, size=6, rot=-4, colour=SKY)
say(p, "teo", "Full tank, long jet. Low tank, short jet!", avoid=R(bx), widths=(30, 34))
say(p, "pia", "What if a bigger hole makes them fair?", x=50, y=86, w=28)   # fx-r5-MS-2-1: E r1; fx-r6-MS-2-3: tail lint

p = pg.panel(2).bg("humroom", pan=0.85, zoom=1.2).alt("At the table: Mira's Logbook is open at the 2 x 2 grid, filled in: "
                                                      "hole 1 T 12, L 18; hole 2 T 5, L 6; seconds saved 7 and 12. The clock "
                                                      "stands in the sink, the stopper now in hole 1; " + SINK_ALT +
                                                      " Teo looks over Mira's shoulder.")
fl, bx = ines_sink(p, sx=52, sw=34, rim=72, depth=12, dev="cad-dev-empty-s1.svg", dev_h=34, ix=86, ih=84, ibase=106)
p.char("teo", "think", "l", x=70, base=128, h=52)
p.char("mira", "stand", "r", x=14, base=128, h=60)
p.raw(table(2, 108, 84, 129))
GRID = [("T", 14, 6.2, MIST), ("L", 24, 6.2, MIST),
        ("1", 2, 13, INK), ("12", 12, 13, INK), ("18", 22, 13, INK),
        ("2", 2, 20, INK), ("5", 13.5, 20, INK), ("6", 23.5, 20, INK),
        ("7", 13.5, 27, PLUM), ("12", 22, 27, PLUM)]
p.raw(logbook(24, 76, 34, 30, GRID, rot=-2))
p.caption("With hole 2, both turns are quicker. L is still longer.", w=60)
say(p, "mira", "Hole 2 saves more seconds at L!", avoid=[(24, 74, 62, 108)] + R(bx))

p = pg.panel(3).bg("humroom", pan=0.15, zoom=1.3).alt("Mira, at the table, holds her rubber over her old guess at the top of "
                                                      "the page, A: the same. Pia sits beside her and puts a hand on the "
                                                      "Logbook. " + SINK_ALT + " The tank is empty.")
fl, bx = ines_sink(p, sx=54, sw=32, rim=66, depth=11, dev_h=30, ix=86, ih=80, ibase=100)
p.char("mira", "worry", "r", x=20, base=130, h=66)
p.char("pia", "build", "l", x=50, base=130, h=54)
p.raw(table(2, 112, 84, 129))
p.raw(logbook(4, 100, 34, 13, [("A: the same", 1.5, 8.0, INK)], rot=0))
say(p, "mira", "My guess was wrong. I'll erase it.", avoid=[(2, 98, 40, 114)] + R(bx))
say(p, "pia", "What did it teach you?", avoid=[(2, 98, 40, 114)] + R(bx))
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=14)
PAGE[0] = "p17"
p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.35).alt("Mira keeps her guess and writes a new line under it in her Logbook. "
                                                      "Teo and Pia look over her shoulder. The clock and the sink are not in "
                                                      "this picture.")
p.char("teo", "think", "l", x=60, base=124, h=56)
p.char("pia", "stand", "l", x=82, base=124, h=52)
p.char("mira", "write", "r", x=20, base=130, h=66)
p.raw(table(2, 110, 85, 129))
p.raw(logbook(32, 100, 34, 14, [("A: the same", 1.5, 6.4, INK)], rot=-3,
              under=f'<path d="M2,10.5 q2,-1.5 4,0 t4,0 t4,0 t4,0 t4,0 t4,0 t4,0" fill="none" stroke="{PLUM}" stroke-width="0.7"/>'))
say(p, "mira", "I'll keep it. Equal drops, not equal times.", avoid=[(30, 98, 68, 116)])

p = pg.panel(1).bg("humroom", pan=0.4, zoom=1.2).alt("At the sink, a run with the tank full: the pointer's top is high and the "
                                                     "jet from hole 1 is the longer one, still low along the sink floor. Signora "
                                                     "Ines stands right beside the sink. Teo stands back from the sink and "
                                                     "looks at the high water through the Looker; Pia holds up her hand and "
                                                     "shakes her head.")
p.char("ines", "stand", "l", x=86, base=130, h=100)
s, fl = sink(6, 78, 72, depth=18, legs_to=129)
p.raw(s)
bx = clock(p, "cad-dev-full1.svg", 42, fl - 0.6, 58)
p.char("teo", "look", "r", x=10, base=148, h=54)
p.char("pia", "talk", "l", x=82, base=104, h=46)
# stage 4 (s4-r5-MS-2): Pia stands at the sink's right end, in front of Ines, and both bubbles sit in one row under the
# clock, Teo's first (left), so neither covers the scale, the tank or the jet and the order is the script's (Teo, then Pia)
say(p, "teo", "Deeper water pushes harder, so it's faster!", avoid=R(bx), widths=(30, 34))
say(p, "pia", "So one filling can't give two fair turns.", x=72.6, y=112.6, w=30)

p = pg.panel(2).bg("humroom", pan=0.55, zoom=1.1).alt("The table with the tower game. Teo holds a block, ready; Mira watches "
                                                     "the pointer, ready to tap the timer. In the sink, Signora Ines has just "
                                                     "poured: the pointer's top is at the Fill triangle and the pouring bottle is "
                                                     "down on the sink's edge. She stands right beside the sink. Coil arrives "
                                                     "at the table's edge, slowly, just as the turn ends.")
fl, bx = ines_sink(p, sx=46, sw=36, rim=84, depth=14, dev="cad-dev-fill1.svg", dev_h=44, ix=84, ih=96, ibase=124, pose="talk")
p.raw(pour_bottle(80, 82, 0.55))
p.raw(table(2, 102, 42, 129) + tower(28, 102, 1.0))
p.char("teo", "build", "r", x=12, base=128, h=56)
hx, hy = hand_at(12, 128, 56, "build")
p.raw(block(hx, hy, 1.0, CORAL))
p.char("mira", "talk", "r", x=29, base=134, h=50)
p.coil("trail", x=42, base=102, h=5)
# fx-r5-MS-2-1: E r1 (hole 2 in the resolution), C r1 (a child says the fix)
p.caption("Even hole 2 can't make T and L equal.", w=60)
say(p, "ines", "I'll fill it to the Fill line again.", avoid=R(bx))
say(p, "mira", "Same hole, same stretch, every turn!", avoid=R(bx), below=-1e9)

p = pg.panel(3).tint("#4a4560").alt("Next time: the Stairwell landing, in the dim. A thin beam of light comes through a "
                                   "coin-sized hole in the landing shutter. On the white wall opposite: a fuzzy, upside-down "
                                   "picture of the street, with a tiny upside-down bus. Teo and Pia stand by the white wall, "
                                   "away from the landing's edge, and stare at the picture; nobody looks into the beam. "
                                   "Signora Ines stands with them. Coil sits on the window ledge.")
LAND = (f'<rect x="0" y="0" width="89" height="129" fill="#4a4560"/>'
        f'<rect x="54" y="18" width="32" height="50" fill="#6d6684" stroke="{INK}" stroke-width="0.6"/>'
        + "".join(f'<path d="M54,{22 + 5 * i} L86,{22 + 5 * i}" stroke="#5a5470" stroke-width="0.5"/>' for i in range(9))
        + f'<circle cx="70" cy="40" r="1.3" fill="#fff6cf"/>'
        f'<rect x="50" y="68" width="38" height="3" fill="#8b84a3" stroke="{INK}" stroke-width="0.5"/>'
        f'<rect x="2" y="14" width="40" height="56" fill="#f4f1ea" stroke="{INK}" stroke-width="0.6"/>'
        f'<path d="M70,40 L42,17 L42,67 Z" fill="#fff6cf" opacity="0.30"/>'
        # the picture on the wall: a street drawn the right way up, then turned upside-down (rotate 180) about its middle
        f'<g transform="translate(22,42) rotate(180)" opacity="0.92">'
        f'<rect x="-18" y="-24" width="36" height="18" fill="#cfe4f6"/>'
        f'<path d="M-17,-6 L-17,-15 L-12,-20 L-7,-15 L-7,-6 Z M-4,-6 L-4,-13 L1,-18 L6,-13 L6,-6 Z M9,-6 L9,-16 L13,-21 L17,-16 L17,-6 Z" '
        f'fill="#d9cbb0" stroke="#8b8070" stroke-width="0.4"/>'
        f'<path d="M-15,-13 h3 v3 h-3 Z M-2,-11 h3 v3 h-3 Z M11,-14 h3 v3 h-3 Z" fill="#8fb3d6"/>'
        f'<rect x="-18" y="-6" width="36" height="14" fill="#a39b8c"/>'
        f'<path d="M-16,1 h6 M-4,1 h6 M8,1 h6" stroke="#f4f1ea" stroke-width="0.8"/>'
        f'<rect x="-11" y="-6" width="20" height="9" rx="1.6" fill="{SUN}" stroke="#6b604f" stroke-width="0.5"/>'
        f'<path d="M-9.5,-4.5 h4 v3 h-4 Z M-4.5,-4.5 h4 v3 h-4 Z M0.5,-4.5 h4 v3 h-4 Z" fill="#cfe4f6"/>'
        f'<rect x="5.5" y="-4.5" width="2.5" height="6" fill="#cfe4f6"/>'
        f'<circle cx="-6" cy="3.4" r="1.9" fill="{INK}"/><circle cx="4.5" cy="3.4" r="1.9" fill="{INK}"/></g>'
        f'<rect x="0" y="104" width="89" height="25" fill="#5c5674"/>')
p.raw(LAND)
p.coil("question", x=80, base=68, h=7, face="l")
p.char("ines", "stand", "l", x=70, base=128, h=84)
p.char("pia", "surprised", "l", x=50, base=130, h=54)
p.char("teo", "surprised", "l", x=16, base=132, h=56)
p.caption("On the landing, light comes through a hole.", w=50, x=2.5, y=2.5)   # fx-r5-MS-2-1: R r1 (no new word)
say(p, "teo", "The street is upside-down!", avoid=[(6, 24, 40, 58)], widths=(30, 34))
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=178, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("humroom", pan=0.5, zoom=1.05).alt(
        "The Hum Room, the low workshop sink with its drain open. On the sink floor stands the printed water clock: the round "
        "tank on its foot, the full big bottle lying along the two ribs, the scale on the rim with its lines and the letters T "
        "and L. The tank is empty: no water, no jet. Signora Ines stands right beside the sink, one hand on its edge. Teo holds "
        "the Looker up to the scale. Mira holds her yellow Logbook, closed. Pia holds a wooden block; the half-built tower "
        "stands on the table behind them, and the stopped wall clock hangs above it. Coil sits on the sink's edge.")
    p.raw(wall_clock(30, 30, 11))
    p.raw(table(6, 108, 48, 140) + tower(26, 108, 1.4))
    p.char("ines", "stand", "l", x=172, base=172, h=136)
    s, fl = sink(86, 110, 80, depth=26, legs_to=178)
    p.raw(s)
    clock(p, "cad-dev-empty.svg", 128, fl - 0.6, 84)
    p.coil("question", x=160, base=108, h=11, face="l")
    p.char("mira", "stand", "r", x=14, base=176, h=90)
    p.char("pia", "build", "r", x=38, base=178, h=80)
    hx, hy = hand_at(38, 178, 80, "build")
    p.raw(block(hx, hy, 1.6, CORAL))
    p.char("teo", "look", "r", x=64, base=180, h=86)
    pg.save(F("cover.svg"))


# ================================================================ map mark + its worked example
def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=34, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=1.0, zoom=1.75).alt("The big map on the Hum Room wall: circle 11 is marked; circle 12 "
                                                          "shows a tiny tank with a long jet and a short jet; a dotted trail "
                                                          "runs on to circle 13. Coil, arriving last, points at circle 12.")
    DY = -18
    CIRC = [(104, 44 + DY, "11", True), (132, 30 + DY, "12", False), (160, 42 + DY, "13", False)]
    p.raw(f'<g transform="translate(0,{DY})"><path d="M104,44 Q118,28 132,30" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-dasharray="1 2"/>'
          f'<path d="M132,30 Q148,30 160,42" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/></g>')
    for cx, cy, num, done in CIRC:
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>' + T(cx - 10, cy - 6, num, size=4.0))
    cx, cy = 132, 30 + DY
    p.raw(mini_tank(cx - 2, cy + 4.5, 0.5))
    # Coil points at circle 12: the antenna line is aimed by geometry from Coil's head to the circle's edge
    p.coil("trail", x=62, base=30, h=10)
    hx, hy = 57.5, 22.5
    ang = math.atan2(cy - hy, cx - hx)
    ex, ey = cx - 9 * math.cos(ang), cy - 9 * math.sin(ang)
    p.raw(f'<path d="M{hx + 6:.2f},{hy:.2f} L{ex:.2f},{ey:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 1"/>'
          f'<path d="M{ex:.2f},{ey:.2f} l{-2.2 * math.cos(ang - 0.45):.2f},{-2.2 * math.sin(ang - 0.45):.2f} M{ex:.2f},{ey:.2f} '
          f'l{-2.2 * math.cos(ang + 0.45):.2f},{-2.2 * math.sin(ang + 0.45):.2f}" stroke="{INK}" stroke-width="0.6"/>')
    p.char("teo", "cheer", "r", x=22, base=48, h=44)
    pg.save(F("mapmark.svg"))


def mini_tank(x, y, s=1.0, jets=True):
    """a tiny tank (x = left wall foot, y = floor) with a long jet from up high and a short jet from low down"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">',
         f'<rect x="0" y="-16" width="8" height="16" rx="1" fill="{SKY}" stroke="{INK}" stroke-width="0.8"/>']
    if jets:
        o.append(f'<path d="M0,-2 Q-6,-2 -11,0" fill="none" stroke="{WATER}" stroke-width="1.4"/>'
                 f'<path d="M0,-2 Q-3,-1.6 -5,0" fill="none" stroke="{SKY}" stroke-width="1.4" transform="translate(16,0) scale(-1,1) translate(-8,0)"/>')
    o.append("</g>")
    return "".join(o)


def stamp():
    """worked example for page 15: circle 12 with a tiny tank (a long jet and a short jet), the trail to 13 coloured"""
    w, h = 46.0, 30.0
    tank_l = (f'<rect x="6" y="6" width="6" height="14" rx="1" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/>'
              f'<rect x="6.6" y="8" width="4.8" height="11.4" fill="{WATER}"/>'
              f'<path d="M6,19 Q1,19 -1,21.5" fill="none" stroke="{SKY}" stroke-width="0.9"/>')
    tank_r = (f'<rect x="16" y="6" width="6" height="14" rx="1" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/>'
              f'<rect x="16.6" y="16" width="4.8" height="3.4" fill="{WATER}"/>'
              f'<path d="M16,19 Q14.6,19.5 14,21.5" fill="none" stroke="{SKY}" stroke-width="0.9"/>')
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            f'<g transform="translate(1.5,0)">{tank_l}{tank_r}</g>'
            + T(4, 4.6, "12", size=3.9)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 26.5, "13", size=3.9))
    t = ("Worked example for circle 12: a dashed circle with two tiny tanks, the left one full with a long jet, the right one "
         "nearly empty with a short jet; the trail to circle 13 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ guess cards (page 6 picture choice)
def guess_cards():
    alts = {"A": "Card A: the letters T and L, each with a time bar; the two bars are the same length.",
            "B": "Card B: the letters T and L, each with a time bar; T's bar is long, L's bar is short.",
            "C": "Card C: the letters T and L, each with a time bar; L's bar is long, T's bar is short."}
    for k in "ABC":
        w = 48.0
        body, h = card(0.5, 0.5, w - 1, k, letter_size=5.0)
        H = 30.0
        open(F(f"guess-{k.lower()}.svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {H}" width="{w}mm" height="{H}mm" role="img" '
            f'aria-label="{alts[k]}"><title>{alts[k]}</title><g transform="translate(0,{(H - h - 1) / 2:.2f})">{body}</g></svg>')


# ================================================================ everyday-life tiles (page 16)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    pot = (f'<path d="M6,4 L22,4 L20,22 L8,22 Z" fill="#d79b6a"/>'
           + "".join(f'<path d="M{8 + i * 0.25:.2f},{7 + 3.2 * i:.2f} l3,0" stroke-width="0.4"/>' for i in range(5))
           + f'<path d="M19.6,20 Q27,20 29,24" fill="none" stroke="{SKY}" stroke-width="0.9"/>'
           f'<path d="M24,24 L36,24 L34,28 L26,28 Z" fill="#e7eef5"/><path d="M26,25.6 L34,25.6" stroke="{SKY}" stroke-width="0.8"/>')
    tile("life-pot.svg", pot, "A pot with lines inside and a small hole near the bottom; water runs out into a bowl.")
    sink_t = (f'<path d="M1,6 L18,6 L16.5,16 L2.5,16 Z" fill="{STEEL}"/><path d="M2,8 L17,8 L16.6,15 L2.6,15 Z" fill="{WATER}" stroke="none"/>'
              f'<path d="M7,15 q2.5,-2 5,0" fill="none" stroke="#ffffff" stroke-width="0.5"/>'
              f'<path d="M21,6 L38,6 L36.5,16 L22.5,16 Z" fill="{STEEL}"/><path d="M23,14 L36,14 L35.8,15 L23.2,15 Z" fill="{WATER}" stroke="none"/>'
              f'<path d="M27,15 q2.5,-1 5,0" fill="none" stroke="#ffffff" stroke-width="0.5"/>'
              f'<path d="M9.5,16 L9.5,20 M29.5,16 L29.5,20" stroke-width="0.8"/>'
)
    tile("life-sink.svg", sink_t, "A kitchen sink with its plug pulled, once full and once nearly empty; the water swirls into the drain.")
    tower_t = (f'<path d="M8,2 L20,2 L19,10 L9,10 Z" fill="{SKY}"/><path d="M11,10 L10,22 M17,10 L18,22 M11,14 L17,14" fill="none"/>'
               f'<path d="M14,10 L14,24 L34,24" fill="none" stroke="{SKY}" stroke-width="1"/>'
               + "".join(f'<path d="M{22 + 6 * i},24 L{22 + 6 * i},19 L{25 + 6 * i},16 L{28 + 6 * i},19 L{28 + 6 * i},24 Z" fill="#f3e3c8"/>' for i in range(3)))
    tile("life-tower.svg", tower_t, "A tall water tower above a row of houses, with a pipe running down to them.")
    sand = "".join(f'<g transform="translate({x},2)"><path d="M0,0 L12,0 M0,24 L12,24" stroke-width="0.8"/>'
                   f'<path d="M1,0 Q1,9 6,12 Q11,9 11,0 M1,24 Q1,15 6,12 Q11,15 11,24" fill="#ffffff"/>'
                   f'<path d="{top}" fill="{SUN}" stroke="none"/><path d="{bot}" fill="{SUN}" stroke="none"/>'
                   f'<path d="M6,12 L6,{22 if x < 20 else 14}" stroke="{SUN}" stroke-width="0.5"/></g>'
                   for x, top, bot in ((5, "M1.6,2 Q2,8 6,11 Q10,8 10.4,2 Z", "M3,23.4 Q6,20 9,23.4 Z"),
                                       (23, "M4.2,8 Q5,10 6,11 Q7,10 7.8,8 Z", "M1.6,23.4 Q2,17 6,15 Q10,17 10.4,23.4 Z")))
    tile("life-sand.svg", sand, "A sand timer full at the top, and the same sand timer nearly empty at the top.")


# ================================================================ facts strip (cover)
def facts():
    # fx-r5-MS-2-2 (orchestrator decision r2): the cover gives the water-tight estimate (5 wall loops, solid walls),
    # about 99 g / 2.9 h from the solid volumes, not the 86.5 g / 2.56 h stock-settings figure in check_mesh.json
    MESH = json.load(open(os.path.join(ROOT, "experiments", "MS-2", "cad", "check_mesh.json")))["summary"]
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-2"], "difficulty 2", 66, 1),
             (["icon-clock"], "44 min (6–8), 56 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 2.9 h, about 99 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-2"], "builds on: a fair comparison; timed tries and the middle of three", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ spot the differences (page 16, PAGE12_ROTATION week 12)
def activity():
    import activities as A
    PW = (182.0 - 4) / 2

    def scene(p, on):
        # Pia's family kitchen: wall tiles, a window sill with Coil, the kitchen sink with the clock, drain open
        p.raw("".join(f'<path d="M0,{12 + 8 * i} L{PW},{12 + 8 * i}" stroke="{INK}" stroke-width="0.25"/>' for i in range(6)))
        p.raw(f'<rect x="56" y="6" width="26" height="20" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<path d="M69,6 L69,26" stroke="{INK}" stroke-width="0.5"/><rect x="54" y="26" width="30" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        p.coil("idle", x=76, base=26, h=6, face="l")
        s, fl = sink(30, 62, 40, depth=16, legs_to=93)
        p.raw(s)
        # the clock: tank, foot, bottle along the ribs, scale; pointer at one of two lines; the open hole and its jet
        tx, tb = 42, fl
        o = [f'<rect x="{tx - 6}" y="{tb - 2}" width="30" height="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
             f'<ellipse cx="{tx + 14}" cy="{tb - 7}" rx="9" ry="5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
             f'<rect x="{tx}" y="{tb - 24}" width="8" height="22" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>',
             f'<rect x="{tx + 1.5}" y="{tb - 42}" width="5" height="18" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
        for i in range(5):
            o.append(f'<path d="M{tx + 1.5},{tb - 40 + 4 * i} l5,0" stroke="{INK}" stroke-width="0.4"/>')
        py = tb - 40 + 4 * (3 if "pointer" in on else 1)
        o.append(f'<path d="M{tx + 4},{py} l0,6" stroke="{INK}" stroke-width="1.2"/>')
        # holes: dots show which one runs (the stopper is in the other)
        stop_low = "hole" in on
        hy1, hy2 = tb - 3.2, tb - 6.2
        o.append(f'<circle cx="{tx - 0.4}" cy="{hy1}" r="0.6" fill="{INK}"/>')
        o.append(f'<circle cx="{tx - 0.4}" cy="{hy2 - 0.8}" r="0.5" fill="{INK}"/><circle cx="{tx - 0.4}" cy="{hy2 + 0.6}" r="0.5" fill="{INK}"/>')
        sy = hy2 if stop_low else hy1
        o.append(f'<path d="M{tx - 0.4},{sy} l-4,-1.6 l0,1.4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        jy = hy1 if stop_low else hy2
        L = 8 if "jet" in on else 14
        o.append(f'<path d="M{tx - 0.5},{jy} Q{tx - L * 0.6},{jy} {tx - L},{tb - 0.4}" fill="none" stroke="{INK}" stroke-width="0.7"/>')
        p.raw("".join(o))
        # kitchen paper roll on its stand (change: gone)
        p.raw(f'<rect x="10" y="57" width="1" height="3" fill="{INK}"/><rect x="6" y="59" width="9" height="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        if "paper" not in on:
            p.raw(f'<rect x="7" y="47" width="7" height="12" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<ellipse cx="10.5" cy="47" rx="3.5" ry="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        p.raw(f'<rect x="10" y="44" width="1" height="16" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="0" y="60" width="28" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        # people: Teo with the timer, Pia on the floor watching, Signora Ines right beside the sink
        p.char("teo", "build", "r", x=14, base=92, h=40)
        hx, hy = hand_at(14, 92, 40, "build")
        p.raw(f'<rect x="{hx - 2.6}" y="{hy - 4.6}" width="5.2" height="8" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
              + (T(hx, hy + 1.3, "3", size=3.9) if "timer" not in on else T(hx, hy + 1.3, "8", size=3.9)))
        p.char("pia", "think", "r", x=26, base=95, h=36)
        p.char("ines", "stand", "l", x=78, base=92, h=56)

    changes = [("jet", (35, 70), 5, "the jet is shorter"),
               ("pointer", (46.5, 48), 4, "the pointer's top is at a different line"),
               ("hole", (40, 73), 4, "the stopper is in the other hole, so the jet comes from the other hole"),
               ("timer", (14, 72), 4, "the timer shows a different number"),
               ("paper", (10.5, 52), 6, "the kitchen paper roll is gone from its stand")]
    A.spot_differences(F("activity.svg"), scene, changes, h=118, title="Spot the differences in Pia's family kitchen")


tail_lint()
from whoswho import whoswho  # noqa: E402
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (13, STORY[3]), (14, STORY[4])], item="MS-2")
whoswho(["mira", "teo", "pia", "coil", "ines"], F("whoswho.svg"))
cover()
mapmark()
stamp()
guess_cards()
tiles()
facts()
activity()
print("comic pages written")
