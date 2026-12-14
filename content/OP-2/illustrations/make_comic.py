#!/usr/bin/env python3
"""OP-2 comic script (14-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/OP-2/script.md (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover picture,
the facts strip, the map panel with its worked example, the everyday-life tiles, the page-14 activity and the who's who.
The stand and the mirrors in the story are the CAD renders of make_comic_figs.py (op_2.py solids, op_2.mirror_posed).

Story rules (script.md, "Held on every panel"): Signora Ines or Signora Rosa is within reach of the children in every
panel; every mirror the children handle is a printed mirror wrapped in foil; the only glass mirrors are the lift's walls,
fixed, which nobody touches; candles are only drawn on paper (no flame anywhere but in a drawing); the printer is shown
only on page 5, the children away from it; no words drawn into the art. Answer discipline (pages 1-10): no picture shows
how many copies a pair of mirrors makes (the lift corner is hidden by Rosa's shoulder; the stand is empty or the mirrors
lie flat; the cover shows the mirrors' taped backs). The ring insets (what Teo sees) appear only from page 11.

Run: .venv/bin/python content/OP-2/illustrations/make_comic.py   (after make_figs.py and make_comic_figs.py)
"""
import math
import zlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import figlib as L  # noqa: E402
from comic import ComicPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
ASSET_REL = "../../../design/style/assets.svg"
WOOD, WOOD_D = "#b98a55", "#8a6438"
STEEL, STEEL_D = "#d9dde2", "#aeb5bd"
GLASS = "#cfe2ec"
FOILC = "#cdd5dd"
SKIN = "#c9906a"


# ---------------------------------------------------------------- props (panel mm)
def table(x, y, w, legs=22):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="3" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x + 4},{y + 3} v{legs} M{x + w - 4},{y + 3} v{legs}" stroke="{WOOD_D}" stroke-width="1.6"/>')


def paper(x, y, w, h, rot=0, inner=""):
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + h / 2:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" '
            f'height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>{inner}</g>')


def candle(cx, cy, s, col=CORAL, dashed=False, ang=90):
    """a candle drawn on paper: body and a drawn flame (never a real flame); s = length (mm), pointing ang (deg)"""
    r = math.radians(ang)
    ux, uy = math.cos(r), -math.sin(r)
    nx, ny = -uy, ux
    h, w = s * 0.62, s * 0.2
    b0 = (cx - ux * s / 2, cy - uy * s / 2)
    pts = [(b0[0] + nx * w, b0[1] + ny * w), (b0[0] - nx * w, b0[1] - ny * w),
           (b0[0] - nx * w + ux * h, b0[1] - ny * w + uy * h), (b0[0] + nx * w + ux * h, b0[1] + ny * w + uy * h)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + " Z"
    f0 = (b0[0] + ux * h, b0[1] + uy * h)
    tip = (b0[0] + ux * s, b0[1] + uy * s)
    fl = (f'M{f0[0] + nx * w * 0.8:.2f},{f0[1] + ny * w * 0.8:.2f} Q{tip[0] + nx * w:.2f},{tip[1] + ny * w:.2f} {tip[0]:.2f},{tip[1]:.2f} '
          f'Q{tip[0] - nx * w:.2f},{tip[1] - ny * w:.2f} {f0[0] - nx * w * 0.8:.2f},{f0[1] - ny * w * 0.8:.2f} Z')
    da = ' stroke-dasharray="0.9 0.7"' if dashed else ""
    ff = "none" if dashed else "#f3c34a"
    bf = "none" if dashed else "#ffffff"
    return (f'<path d="{d}" fill="{bf}" stroke="{col}" stroke-width="{max(0.3, s * 0.07):.2f}" stroke-linejoin="round"{da}/>'
            f'<path d="{fl}" fill="{ff}" stroke="{col}" stroke-width="{max(0.3, s * 0.06):.2f}"{da}/>')


def arrow_mark(x0, y0, x1, y1, w=0.9, col=INK):
    a = math.atan2(y1 - y0, x1 - x0)
    hd = 2.4 * w / 0.9
    bx, by = x1 - math.cos(a) * hd, y1 - math.sin(a) * hd
    nx, ny = -math.sin(a) * hd * 0.55, math.cos(a) * hd * 0.55
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x1:.2f},{y1:.2f} L{bx + nx:.2f},{by + ny:.2f} L{bx - nx:.2f},{by - ny:.2f} Z" fill="{col}"/>')


def foil_sheet(x, y, w, h, rot=0):
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + h / 2:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'fill="{FOILC}" stroke="{MIST}" stroke-width="0.4"/><path d="M{x + w * 0.2:.2f},{y + h * 0.3:.2f} l{w * 0.25:.2f},{h * 0.2:.2f} '
            f'M{x + w * 0.55:.2f},{y + h * 0.6:.2f} l{w * 0.2:.2f},{-h * 0.15:.2f}" stroke="#ffffff" stroke-width="0.5"/></g>')


def dev(name, cx, bottom, w):
    """a CAD render (make_comic_figs.py) centred at cx, its bottom on the table line `bottom`, w mm wide"""
    m, w_, h_ = nest_svg(F(name), 0, 0, w=w)
    m, w_, h_ = nest_svg(F(name), cx - w_ / 2, bottom - h_, w=w)
    return m, (cx - w_ / 2, bottom - h_, cx + w_ / 2, bottom)


def zoom(name, cx, cy, r, lead=None):
    """a round inset (a ring-*.svg or any square svg) of radius r centred at (cx, cy); lead = (x, y) a pointer to its subject"""
    m, _, _ = nest_svg(F(name), cx - r, cy - r, w=2 * r)
    cid = f"z{zlib.crc32(repr((name, cx, cy, r)).encode()) % 10 ** 8}"
    m = (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
         f'<g clip-path="url(#{cid})">{m}</g>')
    o = ""
    if lead:
        o += f'<path d="M{lead[0]:.2f},{lead[1]:.2f} L{cx:.2f},{cy:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>'
    return o + f'<circle cx="{cx}" cy="{cy}" r="{r + 0.6}" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>' + m, (cx - r, cy - r, cx + r, cy + r)


def card(path, x, y, w=20, rot=0):
    """a guess card held by its guesser: the same empty V(s) as the Guess first! card (guess-90 / guess-same / guess-45),
    redrawn at story size with its number at 4.6 mm (12.8 pt; in-art text rule); the '=' signs are drawn as strokes"""
    h = w * 0.62
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h:.2f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>']
    if "same" in path:
        for i, a in enumerate((90, 60, 45)):
            cx = x + w * (0.17 + 0.33 * i)
            o.append(vee(cx, y + h - 2, a, w * 0.2, MIST, 0.6))
            if i < 2:
                ex = cx + w * 0.165
                o.append(f'<path d="M{ex - 1:.2f},{y + h * 0.55:.2f} h2 M{ex - 1:.2f},{y + h * 0.55 + 1.2:.2f} h2" stroke="{INK}" stroke-width="0.45"/>')
    else:
        a = 90 if "90" in path else 45
        o.append(vee(x + w / 2, y + h - 1.5, a, h * 0.85, MIST, 0.8))
        o.append(f'<text x="{x + w / 2:.2f}" y="{y + h * 0.5:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.6" '
                 f'font-weight="800" fill="{INK}">{a}</text>')
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + h / 2:.2f})">{"".join(o)}</g>'), (x, y, x + w, y + h)


def logbook_open(x, y, w=26, h=16, inner="", rot=-6):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
            f'<rect x="{x - 1.2}" y="{y - 1.2}" width="{w + 2.4}" height="{h + 2.4}" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="{x}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x + w / 2 + 0.4}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'{inner}</g>')


def star(cx, cy, r, fill=SUN):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<path d="M{" L".join(pts)} Z" fill="{fill}" stroke="{INK}" stroke-width="0.35"/>'


def vee(cx, cy, ang, r, col=MIST, w=0.8):
    a0, a1 = math.radians(90 + ang / 2), math.radians(90 - ang / 2)
    return (f'<path d="M{cx + r * math.cos(a0):.2f},{cy - r * math.sin(a0):.2f} L{cx},{cy} L{cx + r * math.cos(a1):.2f},'
            f'{cy - r * math.sin(a1):.2f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')


def fist(x, y, k=1.0, skin=SKIN):
    return (f'<rect x="{x - 2.6 * k:.2f}" y="{y - 2.2 * k:.2f}" width="{5.2 * k:.2f}" height="{4.4 * k:.2f}" rx="{1.8 * k:.2f}" '
            f'fill="{skin}" stroke="{INK}" stroke-width="{0.45 * k:.2f}"/>')


def ghost(sid, x, base, h, clip, opacity=0.55):
    """a mirror copy in the lift's fixed glass wall: the character symbol, faded and clipped to the glass (clip = rect)"""
    from comic import viewbox
    vb = viewbox(sid)
    k = h / vb[3]
    cid = f"g{zlib.crc32(repr((sid, x, base, h)).encode()) % 10 ** 8}"
    cx0, cy0, cx1, cy1 = clip
    return (f'<clipPath id="{cid}"><rect x="{cx0}" y="{cy0}" width="{cx1 - cx0}" height="{cy1 - cy0}"/></clipPath>'
            f'<g clip-path="url(#{cid})" opacity="{opacity}"><use href="{ASSET_REL}#{sid}" x="{x - vb[2] * k / 2:.2f}" '
            f'y="{base - 190 * k:.2f}" width="{vb[2] * k:.2f}" height="{h:.2f}"/></g>')


def lift(p, corner=46.0, mirrors=True, doors=False, w=89.0, h=129.0):
    """the building's lift from inside: two fixed glass mirror walls meeting in a corner, a hand rail, a floor"""
    p.tint(STEEL)
    fl = h * 0.8
    o = [f'<path d="M0,{fl:.1f} L{corner},{fl - 8:.1f} L{w},{fl:.1f} V{h} H0 Z" fill="#b9b2a6" stroke="{INK}" stroke-width="0.5"/>']
    if mirrors:
        top = 10.0
        o.append(f'<path d="M3,{top + 6} L{corner},{top} V{fl - 10:.1f} L3,{fl - 3:.1f} Z" fill="{GLASS}" stroke="{INK}" stroke-width="0.6"/>')
        o.append(f'<path d="M{corner},{top} L{w - 3},{top + 6} V{fl - 3:.1f} L{corner},{fl - 10:.1f} Z" fill="{GLASS}" stroke="{INK}" stroke-width="0.6"/>')
        for gx in (10, corner + 10):
            o.append(f'<path d="M{gx},{top + 22} l9,-9 M{gx + 4},{top + 30} l13,-13" stroke="#ffffff" stroke-width="1.2" stroke-linecap="round"/>')
    if doors:
        o.append(f'<rect x="{w * 0.22:.1f}" y="6" width="{w * 0.56:.1f}" height="{fl - 6:.1f}" fill="{STEEL_D}" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{w / 2:.1f},6 V{fl:.1f}" stroke="{INK}" stroke-width="0.6"/>')
    # hand rail along the walls
    o.append(f'<path d="M3,{fl - 26:.1f} L{corner},{fl - 32:.1f} L{w - 3},{fl - 26:.1f}" fill="none" stroke="{INK}" stroke-width="2.4" '
             f'stroke-linecap="round" stroke-linejoin="round"/><path d="M3,{fl - 26:.1f} L{corner},{fl - 32:.1f} L{w - 3},{fl - 26:.1f}" '
             f'fill="none" stroke="#f4f6f8" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>')
    p.raw("".join(o))
    return fl


def front_table(p, T, x0=-2, x1=91, bottom=140):
    """a table seen from the front, drawn after the characters standing behind it: top board at T, apron to the bottom"""
    p.raw(f'<rect x="{x0}" y="{T}" width="{x1 - x0}" height="{bottom - T}" fill="#c9a77d" stroke="{INK}" stroke-width="0.6"/>'
          f'<rect x="{x0}" y="{T - 1.5}" width="{x1 - x0}" height="3.2" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>')


def face_y(who, base, h):
    return base - (190 - {"mira": 60, "teo": 84, "pia": 64, "ines": 46, "rosa": 52}[who]) * h / 200.0


def lamp(x, y, k=1.0, flip=1):
    """a desk lamp standing on the table (foot at x, y); flip=-1: the shade points left"""
    return (f'<g transform="translate({x},{y}) scale({flip * k},{k})"><rect x="-5" y="-1.6" width="10" height="1.6" rx="0.6" fill="{MIST}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M0,-1.6 L-3,-14 L5,-20" fill="none" stroke="{INK}" stroke-width="0.9"/>'
            f'<path d="M2,-22 L10,-17 L7,-13 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
            f'<circle cx="8" cy="-14" r="1.4" fill="#fff6c8" stroke="{INK}" stroke-width="0.3"/></g>')


def window(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff1fb" stroke="{INK}" stroke-width="0.8"/>'
            f'<path d="M{x + w / 2},{y} V{y + h} M{x},{y + h / 2} H{x + w}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x + 3},{y + 8} l6,-5" stroke="#ffffff" stroke-width="1.2" stroke-linecap="round"/>'
            f'<rect x="{x - 2}" y="{y + h}" width="{w + 4}" height="2.6" fill="#efe9dc" stroke="{INK}" stroke-width="0.6"/>')


def phone(x, y, k=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({k})"><rect x="-3" y="-5" width="6" height="10" rx="1" fill="{INK}"/>'
            f'<rect x="-2.3" y="-4" width="4.6" height="7.6" fill="#9fd0ef"/></g>')


def notes(x, y):
    return "".join(f'<g transform="translate({x + dx},{y + dy})"><circle cx="0" cy="0" r="1.1" fill="{PLUM}"/>'
                   f'<path d="M1,0 V-4.2 l2,0.8" fill="none" stroke="{PLUM}" stroke-width="0.5"/></g>'
                   for dx, dy in ((0, 0), (5, -4), (10, 1)))


def straws(x, y):
    o = f'<path d="M{x - 5},{y - 9} h10 l-1.2,9 h-7.6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    for dx, ln, col in ((-2.5, 15, CORAL), (0, 19, SKY), (2.4, 12, LEAF)):
        o += f'<path d="M{x + dx},{y - 3} V{y - 3 - ln}" stroke="{INK}" stroke-width="1.5"/><path d="M{x + dx},{y - 3} V{y - 3 - ln}" stroke="{col}" stroke-width="0.8"/>'
    return o


def thought(x, y, w, h, inner, tail):
    """a thought bubble (cloud) with small circles towards `tail` (the thinker's head)"""
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h * 0.45:.1f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
    sx, sy = x + w * 0.7, y + h
    for i, r in enumerate((1.8, 1.2)):
        t = (i + 1) / 3
        o.append(f'<circle cx="{sx + (tail[0] - sx) * t:.1f}" cy="{sy + (tail[1] - sy) * t:.1f}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    return "".join(o) + inner


def light_path(pts, col=SUN):
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    o = f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.3" stroke-dasharray="1.6 1"/><path d="{d}" fill="none" stroke="{col}" stroke-width="0.7" stroke-dasharray="1.6 1"/>'
    for a, b in zip(pts, pts[1:]):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        u = (b[0] - a[0], b[1] - a[1])
        ln = math.hypot(*u) or 1
        o += arrow_mark(m[0] - u[0] / ln, m[1] - u[1] / ln, m[0] + u[0] / ln * 1.6, m[1] + u[1] / ln * 1.6, 0.7, col)
    return o


def crinkle(cx, cy, r):
    """foil close up: tiny hills and creases (panel 14's round inset)"""
    import random
    rnd = random.Random(7)
    o = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FOILC}" stroke="{INK}" stroke-width="0.8"/>']
    for _ in range(26):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0, r * 0.8)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a)
        s = rnd.uniform(2, 4)
        o.append(f'<path d="M{x - s:.2f},{y + s * 0.4:.2f} Q{x:.2f},{y - s:.2f} {x + s:.2f},{y + s * 0.4:.2f}" fill="#eef2f5" stroke="{MIST}" stroke-width="0.35"/>')
    return "".join(o)


def printer_sign(x, y, s=7.0):
    """a sign with a printer symbol (no words)"""
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + s * 0.2:.2f}" y="{y + s * 0.3:.2f}" width="{s * 0.6:.2f}" height="{s * 0.4:.2f}" fill="{MIST}"/>'
            f'<rect x="{x + s * 0.3:.2f}" y="{y + s * 0.15:.2f}" width="{s * 0.4:.2f}" height="{s * 0.2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="{x + s * 0.3:.2f}" y="{y + s * 0.62:.2f}" width="{s * 0.4:.2f}" height="{s * 0.22:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')


def hands(x, base, h, pose):
    """where a character's hands are in the asset symbol (measured on the contact sheet), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h), "point-l": (x - 0.42 * h, base - 0.37 * h),
            "talk-r": (x + 0.2 * h, base - 0.5 * h), "talk-l": (x - 0.2 * h, base - 0.5 * h),
            "side-l": (x - 0.17 * h, base - 0.4 * h), "side-r": (x + 0.17 * h, base - 0.4 * h)}[pose]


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




# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
# panel 1: the lift, two mirror walls; two Teo copies wave back; Rosa's shoulder hides the corner
p = pg.panel(0).alt(
    "Inside the building's lift, going down. Two fixed glass mirror walls meet in a corner behind Teo. Teo, grinning in his "
    "coral-red boots, waves at them with both hands; in the glass two faded Teo copies wave back, one on each wall. Signora "
    "Rosa stands right beside him, holding a folded sheet of paper. Hidden: her shoulder covers the corner, so nobody "
    "can count how many Teos the corner makes.")
fl = lift(p, corner=58.0)
clipL, clipR = (3, 10, 58, fl - 4), (58, 10, 86, fl - 4)
p.raw(ghost("teo-cheer-r", 26, fl - 12, 52, clipL) + ghost("teo-cheer-l", 76, fl - 12, 52, clipR))
p.char("teo", "cheer", "r", x=24, base=126, h=74)
p.char("rosa", "stand", "l", x=62, base=128, h=100)
hx, hy = hands(62, 128, 100, "side-l")
p.raw(paper(hx - 3.5, hy - 1, 7, 9, rot=-8) + fist(hx, hy + 2, 1.1, "#c9906a"))
p.caption("Teo rides down in the lift with Signora Rosa.", w=56)
say(p, "teo", "Look! More Teos wave back!", x=22, y=34, w=34)

# panel 2: Rosa shows the paper with one candle; Teo looks through the Looker
p = pg.panel(1).alt(
    "The same lift, facing the closed steel doors. Signora Rosa unfolds her paper and shows Teo: one candle drawn in marker, "
    "alone in the middle of the page. Teo looks at it through the Looker. Hidden: the mirror corner is behind them, out of "
    "the panel.")
fl = lift(p, mirrors=False, doors=True)
p.char("rosa", "talk", "l", x=62, base=128, h=100)
hx, hy = hands(62, 128, 100, "talk-l")
P2 = (hx - 14, hy - 8, 20, 15)
p.raw(paper(*P2, rot=-4, inner=candle(P2[0] + P2[2] / 2, P2[1] + P2[3] / 2, 9.0, INK)))
p.char("teo", "look", "r", x=18, base=128, h=70)
BOX2 = (P2[0] - 1, P2[1] - 1, P2[0] + P2[2] + 1, P2[1] + P2[3] + 1)
say(p, "rosa", "My grandson Luca turns 6 on Sunday.", x=26, y=16, w=40, avoid=[BOX2])
say(p, "rosa", "I drew one candle for his card.", x=58, y=26, w=30, avoid=[BOX2])

# panel 3: close on Rosa; a thought bubble: a card with a ring of empty dashed candle outlines and a "?"
p = pg.panel(2).alt(
    "Close on Signora Rosa, the paper with one candle in her hand. Above her a thought bubble shows a birthday card with a "
    "ring of six candle outlines, all empty and dashed, a question mark in the middle: a wish, not a result. Teo looks from "
    "the paper to the mirror wall. Hidden: no mirror copy of the candle is drawn.")
lift(p, corner=20.0)
p.char("teo", "think", "l", x=12, base=130, h=56)
p.char("rosa", "talk", "l", x=64, base=176, h=150)
hx, hy = hands(64, 176, 150, "talk-l")
p.raw(paper(hx - 8, hy - 14, 18, 14, rot=-6, inner=candle(hx + 1, hy - 7, 8.5, INK)))
ring6 = "".join(candle(26 + 12 * math.cos(math.radians(90 + 60 * i)), 28 - 12 * math.sin(math.radians(90 + 60 * i)), 6.5,
                       MIST, dashed=True, ang=90 + 60 * i) for i in range(6))
TB = (4, 4, 50, 54)
p.raw(thought(4, 4, 44, 44, f'<rect x="10" y="9" width="32" height="34" rx="1.5" fill="#fff8e6" stroke="{INK}" stroke-width="0.5"/>' + ring6
              + f'<text x="26" y="31" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="900" fill="{PLUM}">?</text>', (56, 52)))
say(p, "rosa", "But I want 6 candles in a ring.", x=70, y=22, w=30, avoid=[TB])

# panel 4: the doors open on the basement corridor; Teo holds Rosa's hand and points back at the lift corner
p = pg.panel(3).bg("lobby", pan=0.12, zoom=1.15).alt(
    "The lift doors open on the basement corridor; ahead is a door with a printer sign (a picture, no words). Teo and Signora "
    "Rosa step out together, Teo holding Rosa's hand and pointing back at the lift's mirror corner; Rosa has her paper in "
    "the other hand. Hidden: the mirror corner is seen edge-on, no reflections drawn.")
p.raw(f'<rect x="0" y="8" width="20" height="100" fill="{STEEL}" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M3,14 L17,18 V96 L3,100 Z" fill="{GLASS}" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="20" y="8" width="3" height="100" fill="{STEEL_D}" stroke="{INK}" stroke-width="0.5"/>')
p.raw(printer_sign(66, 24, 8))
p.char("teo", "point", "l", x=40, base=126, h=72)
p.char("rosa", "talk", "r", x=68, base=124, h=94)
tx_, ty_ = hands(40, 126, 72, "side-r")
p.raw(fist(tx_ + 2.5, ty_ + 2, 1.1, SKIN))
hx, hy = hands(68, 124, 94, "talk-r")
p.raw(paper(hx - 4, hy - 12, 9, 12, rot=8, inner=candle(hx + 0.5, hy - 6, 5.0, INK)))
say(p, "teo", "Can two mirrors make the other candles?", x=15, y=84, w=24, auto=False)
say(p, "rosa", "Let's ask in the Hum Room!", x=60, y=24, w=30)
pg.save(F("comic-1.svg"))
pg1 = pg

# page 5: panels 5-8 ----------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.0, zoom=1.1).alt(
    "The Hum Room. Mira, her Logbook under her arm, and Pia, a pencil in her pocket, look up from the table. Signora Ines "
    "stands by the table. Coil sits on the windowsill by the plant pot, antennae straight up. Teo runs in, arms wide; Signora "
    "Rosa comes in behind him with her paper. The printer is in the far corner, off. No mirrors in this panel.")
p.coil("surprised", x=24, base=50, h=8)
p.char("rosa", "stand", "r", x=10, base=120, h=80)
p.char("teo", "surprised", "r", x=30, base=130, h=66)
p.char("ines", "stand", "l", x=84, base=122, h=90)
p.char("mira", "stand", "l", x=56, base=126, h=58)
p.char("pia", "stand", "l", x=70, base=130, h=56)
p.caption("The Hum Room: Signora Ines and Coil the snail.", x=34, y=4, w=52)
say(p, "teo", "Mira! Pia! Mirrors made more Teos!", x=30, y=38, w=34)

p = pg.panel(1).bg("humroom", pan=0.55, zoom=1.3).alt(
    "The same table. Signora Rosa's candle paper lies on the table. Pia cheers, remembering; a dashed line with arrows "
    "runs from the candle drawing on the table straight to her eye. Behind her on the table stands the box camera with a "
    "tiny hole she built before. Mira opens her Logbook. Signora Ines leans on the table, listening, one hand on its edge. "
    "No mirrors in this panel.")
p.char("ines", "stand", "l", x=48, base=124, h=86)
p.char("pia", "cheer", "r", x=16, base=132, h=64)
p.char("mira", "write", "l", x=74, base=136, h=62)
front_table(p, 116)
p.raw(paper(28, 113, 16, 4, inner=candle(36, 115, 3.0, INK)))
p.raw(fist(48 - 0.2 * 86, 116, 1.0, "#c9906a"))
# the box camera with a tiny hole (the object the recall is about, H61), on the table behind Pia; no lamp (D5)
p.raw(f'<rect x="2" y="104" width="11" height="9" rx="0.6" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="12.6" cy="108.5" r="0.7" fill="{INK}"/><rect x="0.5" y="105.5" width="1.6" height="6" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
pe = (16 + 3.5, face_y("pia", 132, 64))
# D5 (round 1): the light ray starts at the candle drawing on the table and ends at Pia's eye, arrowheads towards the eye
p.raw(light_path([(35.5, 113.5), (pe[0] + 1.2, pe[1] + 0.6)]))
say(p, "pia", "I remember!", x=14, y=42)
p.caption("Light goes in straight lines, from a thing into your eye.", x=40, y=4, w=46)
say(p, "mira", "How do mirrors make more?", x=72, y=50, w=30)

p = pg.panel(2).bg("humroom", pan=0.98, zoom=1.2).alt(
    "The printer has stopped, in the far corner; the children stand back at the table. Signora Ines brings over the new prints "
    "and sets them on the table: one stand with four slots and two plain flat grey mirrors, no foil yet. Teo reaches for a "
    "mirror, then stops himself, hands up, and looks at Mira and Pia. Hidden: nothing is in the slots.")
p.char("ines", "talk", "l", x=70, base=124, h=92)
p.char("pia", "stand", "r", x=6, base=130, h=56)
p.char("mira", "stand", "r", x=17, base=134, h=58)
p.char("teo", "cheer", "r", x=36, base=128, h=66)   # stage 4: hands up, stopping himself, clear of the prints
front_table(p, 116)
m, BX7 = dev("cad-dev-flat.svg", 64, 116.5, 32)
p.raw(m)
p.caption("Ines printed a stand and two mirrors.", w=42)
say(p, "teo", "Wait! Guess-then-Go!", x=22, y=54, w=30, avoid=[BX7])

p = pg.panel(3).bg("humroom", pan=0.7, zoom=1.4).alt(
    "The table close up. Signora Ines holds up a piece of kitchen foil and points at the stand; a round close-up shows the stand "
    "from above with its slot labels A, 90, 60 and 45. Mira draws one arrow, about 2 cm long, on a fresh sheet of paper. "
    "Rosa's candle paper lies to one side. Hidden: the mirrors lie flat, so nothing is copied.")
p.char("ines", "talk", "l", x=76, base=136, h=96)
hx, hy = hands(76, 136, 96, "talk-l")
p.raw(foil_sheet(hx - 9, hy - 16, 18, 16, rot=-10))   # Q43: about face width (a foil piece 10 x 12 cm)
p.char("mira", "write", "r", x=14, base=144, h=64)
front_table(p, 118)
p.raw(paper(4, 115, 26, 6, inner=arrow_mark(11, 118, 23, 118, 0.8)))
p.raw(paper(66, 115, 18, 6, inner=candle(75, 118, 3.4, INK)))
m, BX8 = dev("cad-dev-flat.svg", 46, 118.5, 22)
p.raw(m)
z, ZB8 = zoom("stand-labels.svg", 22, 40, 14, lead=(44, 110))
p.raw(z)
say(p, "ines", "Foil, never glass!", x=50, y=10)
say(p, "ines", "90, 60, 45: how wide the mirrors open.", x=50, y=66, w=26, auto=False)
say(p, "mira", "First, test with an arrow!", x=37, y=98, w=22, auto=False)
pg.save(F("comic-2.svg"))
pg2 = pg

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) -------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=172, first=9)
p = pg.panel(0).bg("humroom", pan=0.38, zoom=1.7).alt(
    "The table. The stand sits empty beside Mira's arrow paper; both mirrors lie flat beside it. Signora Ines stands at the "
    "table, hands in her coverall pockets. Mira holds up her own guess card: a wide V with an open angle, marked 90. "
    "Hidden: nothing is in the slots; no copies are drawn.")
p.char("ines", "stand", "r", x=12, base=86, h=66)
p.char("mira", "talk", "l", x=74, base=88, h=56)
front_table(p, 66, x1=58)
m, BX9 = dev("cad-dev-flat.svg", 30, 66.5, 20)
p.raw(m + paper(42, 63.5, 12, 4, inner=arrow_mark(44.5, 65.5, 51.5, 65.5, 0.5)))
hx, hy = hands(74, 88, 56, "talk-l")
c, CB9 = card("guess-90.svg", hx - 14, hy - 12, 17)
p.raw(c)
say(p, "ines", "Which slot will show the most arrows?", x=24, y=13, w=36, avoid=[BX9, CB9])
say(p, "mira", "My guess: 90. It's the biggest number.", x=57, y=31, w=26, auto=False)

p = pg.panel(1).bg("humroom", pan=0.62, zoom=1.7).alt(
    "Pia holds up her own guess card: three Vs, wide, middle and narrow, with equals signs between them. The mirrors still "
    "lie flat on the table. Signora Ines is at the table. Hidden: no copies are drawn on any card.")
p.char("ines", "stand", "r", x=12, base=84, h=66)
p.char("pia", "talk", "l", x=68, base=88, h=56)
front_table(p, 64, x1=46)
m, BX10 = dev("cad-dev-flat.svg", 28, 64.5, 18)
p.raw(m)
hx, hy = hands(68, 88, 56, "talk-l")
c, CB10 = card("guess-same.svg", hx - 18, hy - 12, 20)
p.raw(c)
say(p, "pia", "My guess: they're all the same.", x=28, y=12, w=32, auto=False)
say(p, "pia", "It's two mirrors every time.", x=56, y=33, w=24, auto=False)

p = pg.panel(2).bg("humroom", pan=0.2, zoom=1.7).alt(
    "Teo holds up his own drawing: a narrow, pointy V marked 45, with a big exclamation mark beside it. Mira and Pia look at "
    "it. Signora Ines is at the table. Hidden: no copies are drawn on the card or the table.")
p.char("ines", "stand", "l", x=82, base=82, h=66)
p.char("mira", "think", "l", x=60, base=88, h=46)
p.char("pia", "stand", "l", x=72, base=92, h=40)
p.char("teo", "talk", "r", x=20, base=88, h=60)
hx, hy = hands(20, 88, 60, "talk-r")
c, CB11 = card("guess-45.svg", hx - 3, hy - 12, 17)
p.raw(c)
p.fx("!", CB11[2] + 4, CB11[1] + 10, size=10, rot=8)
say(p, "teo", "My guess: 45. It's the pointiest!", x=46, y=13, w=34, avoid=[CB11])

p = pg.panel(3).bg("humroom", pan=0.75, zoom=1.7).alt(
    "The three children tap fists in the middle, between them. The stand is still empty and the mirrors lie flat. "
    "Signora Ines and Signora Rosa stand by the table. Coil waits on the table edge. Hidden: no mirror is in a slot; no "
    "result.")
p.char("ines", "stand", "l", x=82, base=80, h=62)
p.char("rosa", "stand", "l", x=68, base=82, h=56)
p.char("teo", "build", "r", x=28, base=88, h=52)
p.char("mira", "point", "r", x=8, base=90, h=46)
p.char("pia", "point", "l", x=50, base=92, h=46)
front_table(p, 66, x0=56)
m, BX12 = dev("cad-dev-flat.svg", 72, 66.5, 16)
p.raw(m)
p.coil("wait", x=84, base=66, h=6)
mh = hands(8, 90, 46, "point-r")
ph = hands(50, 92, 46, "point-l")
th = hands(28, 88, 52, "build")   # three fists meet in one stack (stage 4: the tap reads as one action)
for (fx_, fy_) in (mh, ph, th):
    p.raw(fist(fx_, fy_, 0.8, "#c9906a"))
p.fx("Tap!", 38, 80, size=6, rot=-6)
say(p, "teo", "Go!", x=40, y=26)
p.caption("Your turn! Guess first, then build.", x=3, y=4, w=40)
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.35, zoom=1.3).alt(
    "The Hum Room table. Teo's two foil mirrors stand in the stand at slot A and slot 45 on his arrow paper; his foil is "
    "crumpled, with many small creases. Teo leans over from the open end, looking down into the V, frowning; Pia and Mira "
    "lean in. Signora Ines stands at the table. A round close-up shows what Teo sees: about four arrows, wobbly and "
    "smeared, hard to tell apart.")
p.char("ines", "stand", "l", x=84, base=122, h=86)
p.char("mira", "stand", "r", x=6, base=128, h=50)
p.char("pia", "stand", "r", x=18, base=132, h=54)
p.char("teo", "think", "l", x=60, base=130, h=64)
front_table(p, 112)
p.raw(paper(22, 109, 30, 5))
m, BX13 = dev("cad-dev-back45.svg", 37, 112, 20)
p.raw(m + "".join(f'<path d="M{x},{y} l1.2,-1 l1.2,1 l1.2,-0.8" fill="none" stroke="{INK}" stroke-width="0.35"/>'
                  for x, y in ((31, 100), (39, 99), (34, 105))))
z, ZB13 = zoom("ring-45-wobbly.svg", 20, 34, 15, lead=(36, 96))
p.raw(z)
p.caption("Teo pressed his foil on with his fingers.", x=38, y=4, w=48)
say(p, "teo", "All wobbly! I can't count them.", x=32, y=72, w=30, auto=False)

p = pg.panel(1).bg("humroom", pan=0.45, zoom=1.35).alt(
    "Teo holds one foil mirror, pulled out of slot 45, and looks at its foil through the Looker. A round close-up shows the "
    "foil: tiny bumps and creases. Mira and Pia look too; Pia has the answer: rub it with paper. Signora Ines sits beside Teo.")
p.char("ines", "talk", "l", x=80, base=124, h=88)
p.char("mira", "stand", "r", x=6, base=128, h=52)
p.char("pia", "stand", "r", x=56, base=130, h=50)
p.char("teo", "look", "r", x=26, base=134, h=74)
hx, hy = hands(26, 134, 74, "side-l")
m, MB14 = dev("cad-mirror-foil.svg", hx + 12, hy + 16, 13)
p.raw(m + fist(hx + 6, hy + 10, 1.0))
p.raw(crinkle(48, 46, 13) + f'<path d="M{hx + 16},{hy + 5} L44,58" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
ZB14 = (35, 33, 61, 59)
say(p, "teo", "The foil has tiny bumps!", x=20, y=30, w=26, avoid=[ZB14, MB14], auto=False)
say(p, "ines", "What could make the foil flat?", x=72, y=26, w=28, avoid=[ZB14, MB14])
say(p, "pia", "Let's rub it with paper!", x=52, y=72, w=22, avoid=[ZB14, MB14], auto=False)

p = pg.panel(2).bg("humroom", pan=0.6, zoom=1.3).alt(
    "Pia rubs Teo's foil flat with a folded sheet of paper, from the middle out; small arrows go from the middle to the edges. "
    "Teo has pushed the mirror back into slot 45, long edge down, and holds the stand with his hand. Signora Ines is at the "
    "table. A round close-up shows what Teo sees now: sharp arrows all round.")
p.char("ines", "stand", "l", x=86, base=118, h=80)
p.char("pia", "build", "r", x=16, base=130, h=66)
p.char("teo", "build", "l", x=66, base=130, h=64)
front_table(p, 110)
# D6 (round 1): the fix pictured large: the foil-grey mirror flat on the table in front of Pia, a folded white paper on
# it under her hand, motion arrows from the middle out
p.raw(f'<path d="M3,110 L9,99 L33,99 L31,110 Z" fill="{FOILC}" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M8,104 l5,2 M20,102 l6,3" stroke="#ffffff" stroke-width="0.6"/>'
      f'<path d="M12,107 L15,100.5 L25,100.5 L23,107 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M13.5,104 L24,104" stroke="{MIST}" stroke-width="0.35"/>'
      + fist(18.5, 101.5, 1.0) + arrow_mark(25, 96.5, 32, 96.5, 0.6, CORAL) + arrow_mark(13, 96.5, 6, 96.5, 0.6, CORAL))
p.raw(paper(32, 107, 28, 5))
m, BX15 = dev("cad-dev-back45.svg", 46, 110, 18)
p.raw(m)
z, ZB15 = zoom("ring-45.svg", 62, 36, 15, lead=(46, 94))
p.raw(z)
p.caption("Flat now! Slot 90 shows 4. Slot 60 shows 6. Slot 45 shows 8.", x=3, y=4, w=42)
say(p, "teo", "Sharp now!", x=30, y=56, w=24, avoid=[ZB15, BX15])

p = pg.panel(3).bg("humroom", pan=0.7, zoom=1.35).alt(
    "Mira at the table, her Logbook open at her guess, the wide-V card tucked inside. She holds her rubber just above it, not "
    "touching it yet, lips pressed together. Pia holds up her own card with three equal Vs and shakes her head, smiling. "
    "Signora Ines sits beside Mira, one hand on the table.")
p.char("ines", "stand", "r", x=12, base=118, h=86)
p.char("mira", "worry", "l", x=40, base=136, h=70)
p.char("pia", "talk", "l", x=76, base=136, h=60)
front_table(p, 118)
hx, hy = hands(76, 136, 60, "talk-l")
c, CB16 = card("guess-same.svg", hx - 18, hy - 16, 18)
p.raw(c)
p.raw(card("guess-90.svg", 46, 108, 13, rot=-8)[0])
say(p, "pia", "Not the same at all! Now I know.", x=62, y=14, w=34, avoid=[CB16])
say(p, "mira", "And 90 showed the fewest.", x=24, y=40, w=28, avoid=[CB16])
pg.save(F("comic-4.svg"))
pg4 = pg

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("humroom", pan=0.3, zoom=1.4).alt(
    "Mira has lowered the rubber and turned to the back of her Logbook, to the page with a star at the top: her Best Wrong "
    "Guesses page. She writes her guess there with a small drawing of the wide V. Signora Ines sits beside her. Coil watches "
    "from the table edge.")
p.char("ines", "talk", "l", x=76, base=124, h=86)
p.char("mira", "write", "r", x=28, base=140, h=80)
front_table(p, 112)
p.raw(logbook_open(40, 98, 30, 18, rot=0, inner=star(62.5, 102.5, 2.6) + vee(62.5, 112, 90, 6, INK, 0.8)
                   + f'<path d="M43,104 h9 M43,108 h9 M43,112 h7" stroke="{MIST}" stroke-width="0.4"/>'))
p.coil("idle", x=10, base=112, h=7)
say(p, "ines", "What did it teach you?", x=60, y=14, w=28)
say(p, "mira", "A big number isn't more arrows.", x=24, y=30, w=30)
p.caption("Mira keeps her guess on her Best Wrong Guesses page.", x=3, y=113, w=74)

p = pg.panel(1).bg("humroom", pan=0.5, zoom=1.3).alt(
    "Teo bends low at the open end of the stand at slot 45, one eye just above the mirror tops. A dashed light path with "
    "arrowheads goes from the arrow on the paper, off one mirror, into that eye. Mira points at the table of numbers in her "
    "Logbook. Signora Ines listens.")
p.char("ines", "stand", "r", x=4, base=118, h=84)
# D r2 (fx-r5-OP-2-2): Teo bends low at the open end, his eye just above the mirror tops (as steps 11, 16, 19, 23 show);
# the dashed path goes arrow -> one mirror -> his near eye and stops there (not through his face or the Looker)
TEO_H = 64
_bx = dev("cad-dev-back45.svg", 46, 118, 20)[1]
TEO_BASE = _bx[1] - 1.6 + (190 - 84) * TEO_H / 200.0      # face line 1.6 mm above the mirror tops
p.char("teo", "talk", "l", x=66, base=TEO_BASE, h=TEO_H)
p.char("mira", "write", "r", x=22, base=130, h=72)
front_table(p, 118)
p.raw(paper(32, 115, 30, 5))
m, BX18 = dev("cad-dev-back45.svg", 46, 118, 20)
p.raw(m)
EYE18 = (66 - 0.058 * TEO_H - 0.9, face_y("teo", TEO_BASE, TEO_H) + 1.1)
print("p12 panel 2: mirror tops", round(BX18[1], 1), "eye", tuple(round(v, 1) for v in EYE18))
p.raw(light_path([(44, 116.5), (50.5, BX18[1] + 6), EYE18]))
say(p, "teo", "Light bounces off the mirrors into my eye!", x=34, y=12, w=34)
say(p, "mira", "Slot times count makes 360 each time!", x=21, y=110, w=38, auto=False)

p = pg.panel(2).bg("humroom", pan=0.8, zoom=1.3).alt(
    "Signora Rosa's candle paper lies under the stand; the mirror is now in slot 60. A round close-up shows six candles in a "
    "ring in the mirrors, the real one too. Rosa takes a photo with her phone, beaming; Mira cheers beside her. "
    "Signora Ines stands beside them.")
p.char("ines", "stand", "r", x=6, base=120, h=80)
p.char("rosa", "talk", "l", x=80, base=134, h=96)
p.char("mira", "cheer", "r", x=40, base=128, h=58)
front_table(p, 120)
p.raw(paper(12, 117, 32, 5, inner=candle(28, 119.5, 3, INK)))
m, BX19 = dev("cad-dev-back60.svg", 28, 120, 18)
p.raw(m)
hx, hy = hands(80, 134, 96, "talk-l")
p.raw(phone(hx + 1, hy - 3, 1.0, -12))
z, ZB19 = zoom("ring-60-candles.svg", 18, 26, 14, lead=(28, 104))
p.raw(z)
say(p, "mira", "Slot 60 showed 6 arrows. So, 6 candles!", x=40, y=52, w=34, avoid=[ZB19])
p.caption("Rosa takes a photo for Luca's card.", x=46, y=4, w=40)

p = pg.panel(3).bg("lobby", pan=1.0, zoom=1.2).alt(
    "Next Pull. The stairwell landing by the closed window, on the way home; everyone stands on the flat landing floor. A "
    "cup of clean drinking straws of different lengths stands on the windowsill. Pia blows across the top of her own straw, "
    "lips not touching it, and small music notes come out. Signora Ines stands beside the children. Coil stops beside the "
    "cup, antennae asking.")
p.raw(window(10, 12, 30, 34) + straws(30, 48.3))
p.coil("question", x=18, base=48.3, h=6)
p.char("ines", "stand", "l", x=80, base=124, h=92)
p.char("teo", "stand", "r", x=12, base=130, h=54)
p.char("pia", "build", "r", x=46, base=130, h=70)
my_ = 130 - (190 - 79.4) * 70 / 200.0   # Pia's mouth (tools/comic.py HEADS), panel mm
hx, hy = hands(46, 130, 70, "build")
SX = 46 + 1.7   # the straw stands upright, its top just under her lower lip, so she blows across it (stage 4)
p.raw(f'<path d="M{SX},{my_ + 1.6:.1f} L{SX},{hy:.1f}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
      f'<path d="M{SX},{my_ + 1.6:.1f} L{SX},{hy:.1f}" stroke="{CORAL}" stroke-width="0.9" stroke-linecap="round"/>')
p.raw(notes(54, my_ - 6))
p.fx("Fweee!", 66, my_ - 14, size=7)
p.caption("Why does each straw sing a different note?", x=44, y=4, w=42)
pg.save(F("comic-5.svg"))
pg5 = pg


# ================================================================ cover, map, facts, tiles, activity, who's who
def seat_wall(p, W, H, seat_y):
    """the stairwell by the window seat in daylight: wall, a closed window, the stair rail at the right edge"""
    p.tint("#efe9f3")
    p.raw(window(W * 0.3, 6, W * 0.4, seat_y - 30)
          + f'<path d="M{W - 18},{H} L{W},{H - 30}" stroke="{INK}" stroke-width="1.6"/><path d="M{W - 18},{H - 26} L{W},{H - 56}" '
          f'stroke="{WOOD_D}" stroke-width="2"/>')


def seat(p, W, H, seat_y):
    """the built-in window seat, drawn in front of the children who lean in from behind it (nobody stands on it)"""
    p.raw(f'<rect x="{W * 0.16:.1f}" y="{seat_y}" width="{W * 0.66:.1f}" height="4" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.7"/>'
          f'<rect x="{W * 0.17:.1f}" y="{seat_y + 4}" width="{W * 0.64:.1f}" height="{H - seat_y - 4:.1f}" fill="#c9a77d" stroke="{INK}" stroke-width="0.7"/>')


pg = ComicPage("Cover", h=120, rows=1, cols=1, first=0)
p = pg.panel(0).alt(
    "The stairwell window seat in daylight, the window closed. On the seat lies a sheet of paper with the printed stand on "
    "it, both foil-wrapped mirrors standing in it, seen from behind: their taped backs face the reader, so nothing between "
    "them shows. Teo, Pia and Mira lean in from the far side of the seat to look down into the mirrors; Signora Ines stands "
    "beside them. Coil sits on the window seat, antennae asking. Hidden: every arrow and every copy.")
seat_wall(p, 182, 120, 88)
p.char("teo", "look", "r", x=58, base=114, h=80)
p.char("pia", "think", "l", x=122, base=122, h=80)
p.char("mira", "surprised", "l", x=142, base=126, h=74)
seat(p, 182, 120, 88)
p.char("ines", "stand", "l", x=166, base=122, h=100)
p.raw(paper(70, 85, 40, 4))
m, _ = dev("cad-dev-back45.svg", 90, 88.5, 30)
p.raw(m)
p.coil("question", x=42, base=88, h=9)
pg.save(F("cover.svg"))


def facts():
    O = L.ORC
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "40 min (6–8) · 50 min (9–12)"),
            (["icon-difficulty-2"], "difficulty 2")]
    right = [(["icon-print-hours"], f"print about {O['printed_h_estimate']:.1f} h, {round(O['printed_g_estimate']):d} g (model estimate)"),
             (["arc-3"], "builds on OP-1: light goes in straight lines"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=42, rows=1, cols=1, first=0, frame=False)   # R52: 2 mm more above the slogan
    p = pg.panel(0).tint("#ffffff")
    for col, cells in ((3, left), (78, right)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 2 + r * 11.5
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 9, y, 9)
            p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="4.1" '
                  f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="91" y="40" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def mapmark():
    """page 13: Pia points at circle 14 on the map; the worked example: a tiny ring of arrows in circle 14, the trail
    coloured to circle 15, Coil arriving last"""
    pg = ComicPage("Mark the map", h=44, w=84, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=2.0).alt(
        "The big map on the Hum Room wall: circles 11 to 13 are marked; in circle 14 a tiny ring of arrows is drawn; the trail "
        "is coloured on to circle 15, where Coil arrives last. Pia stands beside the map and points at circle 14.")
    C = [(6, 36, "11"), (16, 24, "12"), (27, 34, "13"), (40, 22, "14"), (52, 10, "15")]
    p.raw(f'<path d="M6,36 L16,24 L27,34 L40,22" fill="none" stroke="{MIST}" stroke-width="1.2" stroke-dasharray="1 2"/>'
          f'<path d="M40,22 L52,10" fill="none" stroke="{CORAL}" stroke-width="1.4"/>')
    for cx, cy, n in C:
        r = 8.2 if n == "14" else 4.2
        done = n in ("11", "12", "13")
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#fff1c2" if done or n == "14" else "#ffffff"}" stroke="{INK}" '
              f'stroke-width="0.6" stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(f'<text x="30" y="17" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">14</text>'
          f'<text x="57.5" y="9" text-anchor="start" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">15</text>')
    for i in range(8):
        a = math.radians(i * 45)
        x, y = 40 + 5 * math.cos(a), 22 - 5 * math.sin(a)
        d = a + math.pi / 2
        p.raw(arrow_mark(x - 1.4 * math.cos(d), y + 1.4 * math.sin(d), x + 1.4 * math.cos(d), y - 1.4 * math.sin(d), 0.45, SKY))
    p.coil("trail", x=54, base=12.4, h=4.4)
    # Pia's pointing hand (point-l) aimed at circle 14 by geometry
    h = 48.0
    px, base = 72.0, 50.0
    hx, hy = hands(px, base, h, "point-l")
    dy = 22 - hy
    base += dy
    p.char("pia", "point", "l", x=px, base=base, h=h)
    pg.save(F("mapmark.svg"))
    return hands(px, base, h, "point-l")


def tile(name, body, title, w=38, h=26):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    # changing room: two hinged mirrors at an angle, a coat on a hook, nobody in it
    body = (f'<rect x="0" y="0" width="38" height="26" fill="#f3efe6" stroke="none"/><path d="M0,21 H38" />'
            f'<path d="M8,3 L19,6 V22 L8,24 Z" fill="{GLASS}"/><path d="M19,6 L30,3 V24 L19,22 Z" fill="{GLASS}"/>'
            f'<path d="M11,9 l4,-3 M22,9 l4,-3" stroke="#ffffff" stroke-width="0.8"/>'
            f'<path d="M33,5 v2 q0,1 -1,1" fill="none"/><path d="M32,8 l-2.5,9 h6 l-2.5,-9 Z" fill="{SKY}"/>')
    tile("life-room.svg", body, "An empty changing room: two tall mirrors joined at an angle, and a coat on a hook.")
    # kaleidoscope lying on a table next to a few coloured paper bits
    body = (f'<rect x="0" y="0" width="38" height="26" fill="#f6f2ea" stroke="none"/><path d="M0,19 H38" />'
            f'<rect x="4" y="10" width="20" height="7" rx="1.5" fill="{PLUM}"/><ellipse cx="24" cy="13.5" rx="1.6" ry="3.5" fill="#e9eef3"/>'
            f'<ellipse cx="4" cy="13.5" rx="1.4" ry="3.5" fill="{SUN}"/>')   # F27 (round 1): the tube alone, no loose bits
    tile("life-kaleido.svg", body, "A kaleidoscope tube lying on a table, alone.")
    # bike reflector on a parked bike, close up: many tiny corners
    cells = "".join(f'<path d="M{x},{y} l1.4,-1.2 l1.4,1.2 l-1.4,1.2 Z" fill="#f08a5d" stroke-width="0.2"/>'
                    for x in (18.6, 21.4, 24.2) for y in (9.2, 11.6, 14.0))
    body = (f'<rect x="0" y="0" width="38" height="26" fill="#eef1f4" stroke="none"/><circle cx="8" cy="22" r="12" fill="none" stroke-width="1.6"/>'
            f'<path d="M8,22 L30,4" stroke-width="1.2"/><rect x="17.6" y="6.8" width="10" height="9.8" rx="2" fill="{CORAL}"/>' + cells)
    tile("life-reflector.svg", body, "A red bike reflector on a parked bike, close up: inside it, many tiny corners.")
    # one snowflake on a dark mitten: six matching arms
    arms = ""
    for i in range(6):
        a = math.radians(90 + 60 * i)
        x, y = 19 + 8 * math.cos(a), 13 - 8 * math.sin(a)
        arms += f'<path d="M19,13 L{x:.2f},{y:.2f}" stroke="#ffffff" stroke-width="0.9"/>'
        for t in (0.55,):
            bx, by = 19 + 8 * t * math.cos(a), 13 - 8 * t * math.sin(a)
            for s in (-1, 1):
                b2 = a + s * math.radians(40)
                arms += f'<path d="M{bx:.2f},{by:.2f} l{3 * math.cos(b2):.2f},{-3 * math.sin(b2):.2f}" stroke="#ffffff" stroke-width="0.7"/>'
    body = (f'<rect x="0" y="0" width="38" height="26" fill="#f3f6fa" stroke="none"/>'
            f'<path d="M6,25 V10 q0,-8 13,-8 q13,0 13,8 V25 Z" fill="#2f4a6b"/>' + arms)
    tile("life-snow.svg", body, "One snowflake on a dark mitten: six matching arms round its middle.")


def activity():
    """page 14 (activity D, design_frame): one narrow slice at the real angle of slot 45 and at true size (1 unit = 1 mm),
    the two mirror lines 90 mm long, the stand's footprint at true size as a grey shape marked 'stand here'"""
    import activities as A
    X = L.X
    cx, cy = 18.0, 66.0                   # the corner of the V (the slice's point), page mm
    R = X.MIRROR_L
    P = lambda x, y: (cx + x, cy - y)
    a = math.radians(45.0)
    o = []
    # the slice: white, from the corner to the mirrors' far ends
    o.append(f'<path d="M{cx},{cy} L{cx + R:.2f},{cy} A{R},{R} 0 0 0 {cx + R * math.cos(a):.2f},{cy - R * math.sin(a):.2f} Z" '
             f'fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    # the stand's footprint (op_2.outline_pts, true size), grey
    from shapely.geometry import Polygon
    fp = Polygon(X.outline_pts("M")[0]).union(Polygon(X.foot_pts("M"))).buffer(0.3, join_style=2).buffer(-0.3, join_style=2)   # D8: no seam line
    pts = [P(x, y) for x, y in fp.exterior.coords]
    o.append('<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f' Z" fill="#c9ced4" stroke="{INK}" stroke-width="0.5"/>')
    # the two mirror lines
    for ang in (0.0, a):
        o.append(f'<path d="M{cx},{cy} L{cx + R * math.cos(ang):.2f},{cy - R * math.sin(ang):.2f}" stroke="{INK}" stroke-width="1.4" '
                 f'stroke-linecap="round"/>')
    o.append(A.t(cx + 13, cy - 3.5, "stand here", 4.6, 700))
    # D8 (round 1): the rotation's scene, the stairwell window seat (a closed window and the seat's edge), drawn in the
    # corner outside the slice; Signora Rosa (line art) with her one-candle card stands there, fully outside the wedge
    o.append(f'<rect x="4" y="3" width="20" height="15" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M14,3 V18 M4,10.5 H24" stroke="{INK}" stroke-width="0.4"/>'
             f'<rect x="2" y="18" width="40" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<use href="#rosa-talk-l--line" x="25" y="1" width="14" height="19"/>')
    o.append(f'<rect x="38" y="6" width="8" height="7" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
             + candle(42, 9.5, 4.0, INK))
    # D r2 (fx-r5-OP-2-2): type D complete (PAGE12_ROTATION wk 14): predict the look AND how many, then test and record
    # what was seen. activities.design_frame (shared, read-only) has one ask column, so the column is drawn here, over
    # the full-width frame, with the same box, tick boxes and 11 pt text the tool uses.
    W_, H_, col = A.W, 84.0, 60.0
    gx = W_ - col
    c = [f'<rect x="{gx:.2f}" y="0.3" width="{col - 0.3:.2f}" height="{H_ - 0.6:.2f}" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
    y = 3 + A.TXT

    def ticks(y, labs):
        out = []
        for lab in labs:
            out.append(f'<rect x="{gx + 3:.2f}" y="{y:.2f}" width="6" height="6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
            out.append(A.t(gx + 11, y + 3 + A.TXT * 0.36, lab, A.TXT, 500))
            y += 8.5
        return out, y
    c.append(A.t(gx + 3, y, "The next F looks", A.TXT, 700))
    t_, y = ticks(y + 2.5, ["the same", "back to front"])
    c += t_
    c.append(A.t(gx + 3, y + 3.0, "How many Fs will you", A.TXT, 700))
    c.append(A.t(gx + 3, y + 3.0 + A.TXT * 1.3, "see? ____", A.TXT, 700))
    y += 3.0 + A.TXT * 1.3 + 3.0
    c.append(f'<path d="M{gx + 3:.2f},{y:.2f} H{W_ - 3:.2f}" stroke="{MIST}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>')
    y += 3.0 + A.TXT
    c.append(A.t(gx + 3, y, "What I saw", A.TXT, 700))
    t_, y = ticks(y + 2.5, ["the same", "back to front"])
    c += t_
    c.append(A.t(gx + 3, y + 3.0, "How many? ____", A.TXT, 700))
    c.append(A.t(gx + 3, y + 3.0 + A.TXT * 1.4, "Say it or write it.", A.TXT, 500))
    yend = y + 3.0 + A.TXT * 1.4
    assert yend < H_ - 2, yend
    A.design_frame(F("activity.svg"), starter="".join(o) + "".join(c), hint="",
                   choices=[], ask="", lines=0, h=H_, grid=False, title="Design your own pattern: The next F looks: the same, "
                   "back to front. How many Fs will you see? What I saw: the same, back to front. How many? Say it or write it.")


def whos_who():
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([pg1, pg2, pg3, pg4, pg5], item="OP-2")
    whoswho(cast, F("whoswho.svg"))


if __name__ == "__main__":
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
