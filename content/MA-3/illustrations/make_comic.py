#!/usr/bin/env python3
"""MA-3 comic script (14-page booklet: tools/booklet_format.py MA-3; guide design/COMIC_HOWTO.md; bubble helpers from
content/PL-1/illustrations/make_comic.py (from CH-2), never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 activity (C: find and count).
The lentil board is the CAD render of make_comic_figs.py.

Held on every panel (script.md): on the roof terrace the children work at the low table, far from the railing, and
Signora Ines sits or stands at the table within arm's reach in every roof panel. Nobody climbs, leans over or sits on
the railing. The printer appears only in the Hum Room (panel 6), the children at the door. The scissors appear only in
panel 7, in Signora Ines's hand, no child present. Before page 11 no picture shows lentils in the bins: the lentils are in
the closed jar, under Signora Ines's hand (panel 7) or together in the hopper at the top. Words drawn in the art go
through comic.l10n_art (ART).

Run: .venv/bin/python content/MA-3/illustrations/make_comic.py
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
SKYC, FLOOR, FLOOR_D = "#dff0fb", "#ddd6c8", "#c9c0ae"
WOOD, WOOD_D = "#c99a63", "#9c7244"
TABLE, TABLE_D = "#d9b98c", "#a8875a"
FANC, FANC_D = "#9aa3ad", "#6f7882"
POTC, LEAFC = "#d4774a", "#4f9a55"
SKIN = "#e9b98f"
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



def rails(p):
    return 0.31 * p.h, 0.48 * p.h


def terrace(p, shelf=None, pots="edge", fan=None, fan_on=False, tree=False, door=None, floor=None):
    """the roof terrace: sky, the railing far behind (a fine mesh), the floor; an old wooden shelf against the wall
    (shelf = x of its left end), Signora Rosa's three pots on it ('edge' = at its front edge, 'mid' = in the middle), the
    grey fan box on the floor (fan = x), a tree top bending in the wind (tree), the roof door (door = x)."""
    w, h = p.w, p.h
    RAIL_TOP, RAIL_BOT = rails(p)
    floor = RAIL_BOT if floor is None else floor
    p.tint(SKYC)
    o = []
    if tree:
        o.append(f'<path d="M{w - 16:.2f},{RAIL_TOP:.2f} Q{w - 14:.2f},18 {w - 4:.2f},10" fill="none" stroke="{WOOD_D}" stroke-width="1.6"/>'
                 f'<ellipse cx="{w - 6:.2f}" cy="12" rx="11" ry="7" fill="{LEAFC}" stroke="{INK}" stroke-width="0.5" transform="rotate(24 {w - 6:.2f} 12)"/>'
                 f'<path d="M{w - 34:.2f},10 q5,-2 10,0 M{w - 36:.2f},17 q6,-2 12,0 M{w - 33:.2f},24 q5,-2 10,0" fill="none" stroke="{MIST}" stroke-width="0.6" stroke-linecap="round"/>')
    o.append(f'<rect x="0" y="{floor:.2f}" width="{w:.2f}" height="{h - floor:.2f}" fill="{FLOOR}"/>')
    for i in range(1, 6):
        yy = floor + (h - floor) * (i / 6) ** 1.4
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.35"/>')
    # railing: posts, two rails, the mesh
    o.append(f'<rect x="0" y="{RAIL_TOP:.2f}" width="{w:.2f}" height="{RAIL_BOT - RAIL_TOP:.2f}" fill="#ffffff" fill-opacity="0.35"/>')
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="#c4ccd4" stroke-width="0.25"/>' for x in [i * 1.6 for i in range(int(w / 1.6) + 1)]]
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="{INK}" stroke-width="0.7"/>' for x in [6 + i * 22 for i in range(int(w / 22) + 1)]]
    o.append(f'<path d="M0,{RAIL_TOP:.2f} H{w:.2f}" stroke="{INK}" stroke-width="1.2"/><path d="M0,{RAIL_BOT - 1:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    if door is not None:
        o.append(f'<rect x="{door:.2f}" y="6" width="26" height="{floor - 6 + 22:.2f}" fill="#efe4cf" stroke="{INK}" stroke-width="0.6"/>'
                 f'<rect x="{door + 3:.2f}" y="9" width="20" height="{floor + 13:.2f}" fill="#7a5a3a" stroke="{INK}" stroke-width="0.5"/>'
                 f'<circle cx="{door + 19:.2f}" cy="{floor - 4:.2f}" r="0.9" fill="{SUN}"/>')
    p.raw("".join(o))
    if shelf is not None:
        p.raw(shelf_svg(shelf, pots))
    if fan is not None:
        p.raw(fan_box(fan, floor + 30, on=fan_on))


def table(p, x0, x1, top, legs=True):
    """a low table: its top at y = top, drawn in front of whoever stands behind it"""
    o = f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="4" rx="0.8" fill="{TABLE}" stroke="{INK}" stroke-width="0.55"/>'
    if legs:
        o += (f'<rect x="{x0 + 3:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="{x1 - 6:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(o)


def logbook(x, y, w, h, star=False, rot=-4):
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="-1" y="-1" width="{w + 2:.2f}" height="{h + 2:.2f}" rx="1" fill="{SUN}" stroke="{INK}" stroke-width="0.45"/>'
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
         + "".join(f'<path d="M1.5,{3.5 + i * 2.4:.2f} h{w - 3:.2f}" stroke="#b7bec6" stroke-width="0.3"/>' for i in range(int((h - 4) / 2.4))))
    if star:
        r = min(w, h) * 0.16
        pts = [(w * 0.24 + (r if k % 2 == 0 else r * 0.42) * math.sin(math.pi * k / 5), h * 0.22 - (r if k % 2 == 0 else r * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
        o += f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
    return o + "</g>"


def thought(cx, cy, rx, ry, inner, tail_to):
    tx, ty = tail_to
    o = (f'<circle cx="{(cx + tx) / 2 + 1:.2f}" cy="{(cy + ry + ty) / 2:.2f}" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    return o + inner


# ================================================================ MA-3 props
JARC, LENTC, WOODB = "#e9f3f8", "#c9772f", "#b98a55"
STICK = [CORAL, SUN, SKY, LEAF, PLUM]


def board(p, cx, bottom, w, kind=""):
    """the lentil board, CAD render (make_comic_figs.py): '' = lentils in the hopper, bare, book, hill, hill-2/6/4, paths"""
    return img_at(p, "cad-board%s.svg" % (("-" + kind) if kind else ""), cx, bottom, w)


def jar(x, base, s=1.0):
    """a closed glass jar of dried lentils"""
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><rect x="-6" y="-15" width="12" height="15" rx="2" fill="{JARC}" stroke="{INK}" stroke-width="0.5"/>'
         f'<rect x="-5" y="-9" width="10" height="8.4" rx="1.4" fill="{LENTC}"/>'
         + "".join(f'<circle cx="{-4 + (i % 5) * 2:.2f}" cy="{-8 + (i // 5) * 1.7:.2f}" r="0.6" fill="#a85f22"/>' for i in range(20))
         + f'<rect x="-6.6" y="-18" width="13.2" height="3.4" rx="1" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/></g>')
    return o


def old_board(x, y, w, h):
    """Signora Rosa's old wooden party board: rows of pins, no bins, no cover (not the printed board)"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="{WOODB}" stroke="{INK}" stroke-width="0.5"/>'
    for r in range(6):
        n = r + 2
        for i in range(n):
            px = x + w / 2 + (i - (n - 1) / 2) * w / 9
            o += f'<circle cx="{px:.2f}" cy="{y + h * 0.14 + r * h * 0.14:.2f}" r="0.55" fill="#5b3b1c"/>'
    return o


def ypot(x, base, s=1.0, num=None, stickers=0):
    """a yoghurt pot (party pot), optional number on its side and stickers in it"""
    o = f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
    for k in range(min(stickers, 4)):
        o += f'<rect x="{-3 + k * 1.6:.2f}" y="{-10.5 - (k % 2):.2f}" width="2.6" height="2.6" fill="{STICK[k % 5]}" stroke="{INK}" stroke-width="0.2"/>'
    o += (f'<path d="M-4,-9 L4,-9 L3.2,0 L-3.2,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
          f'<rect x="-4.4" y="-9.8" width="8.8" height="1.4" rx="0.6" fill="#eef1f4" stroke="{INK}" stroke-width="0.35"/>')
    if num is not None:
        o += T(0, -2.4, str(num), size=TXT)
    return o + "</g>"


def pots(x0, base, gap, s=1.0, nums=None, stickers=0):
    return "".join(ypot(x0 + k * gap, base, s, None if nums is None else nums[k], stickers) for k in range(8))


def sticker_sheet(x, y, w=12.0, h=9.0, rot=0):
    o = f'<g transform="rotate({rot} {x:.2f} {y:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    for i in range(3):
        for j in range(2):
            o += f'<circle cx="{x + 2.4 + i * 3.6:.2f}" cy="{y + 2.6 + j * 3.6:.2f}" r="1.2" fill="{STICK[(i + j) % 5]}"/>'
    return o + "</g>"


def card_held(x, y, w, kind):
    """a guess card held up: the same bars as the page-6 cards (make_figs.bars), no words"""
    import make_figs as M
    h = w * 0.62
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>'
            + M.bars(x + w * 0.12, y + h * 0.14, w * 0.76, h * 0.7, kind))


def balance(cx, cy, s=1.0):
    """the thought picture (MS-1): a balance, level, its pointer on the middle mark"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})"><path d="M-14,0 H14" stroke="{INK}" stroke-width="1.2"/>'
            f'<path d="M0,0 V12" stroke="{INK}" stroke-width="0.8"/><path d="M-5,14 L5,14 L0,8 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M-14,0 v4 M14,0 v4" stroke="{INK}" stroke-width="0.5"/><path d="M-18,4 h8 l-1,2 h-6 Z M10,4 h8 l-1,2 h-6 Z" fill="#cfd5db" stroke="{INK}" stroke-width="0.35"/>'
            f'<path d="M0,-1 V-9" stroke="{CORAL}" stroke-width="0.8"/><path d="M-2.4,-10.5 H2.4" stroke="{INK}" stroke-width="0.7"/></g>')


def gears(x, base, s=1.0):
    o = f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><rect x="-10" y="-5" width="20" height="5" rx="0.6" fill="{WOODB}" stroke="{INK}" stroke-width="0.45"/>'
    for gx, gy, r in ((-4, -7, 4.2), (4, -6, 3.0)):
        teeth = "".join(f'<path d="M{gx + r * math.cos(a):.2f},{gy + r * math.sin(a):.2f} L{gx + (r + 1.2) * math.cos(a):.2f},{gy + (r + 1.2) * math.sin(a):.2f}" stroke="#8a8f96" stroke-width="1.3"/>'
                        for a in [k * math.pi / 6 for k in range(12)])
        o += teeth + f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="#b8bec6" stroke="{INK}" stroke-width="0.4"/><circle cx="{gx}" cy="{gy}" r="{r * 0.3:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
    return o + "</g>"


def bunting(p, y=6.0):
    o = f'<path d="M0,{y:.2f} Q{p.w / 2:.2f},{y + 6:.2f} {p.w:.2f},{y:.2f}" fill="none" stroke="{INK}" stroke-width="0.4"/>'
    n = int(p.w / 8)
    for i in range(n):
        x = 4 + i * 8
        t = x / p.w
        yy = y + 6 * 4 * t * (1 - t) * 0.5 * 2 / 2
        o += f'<path d="M{x - 2.4:.2f},{yy:.2f} L{x + 2.4:.2f},{yy:.2f} L{x:.2f},{yy + 4:.2f} Z" fill="{STICK[i % 5]}" stroke="{INK}" stroke-width="0.3"/>'
    p.raw(o)


def courtyard(p):
    p.tint("#f4efe4")
    p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h * 0.55:.2f}" fill="#efe1c8"/>'
          + "".join(f'<rect x="{6 + i * 24:.2f}" y="{p.h * 0.12:.2f}" width="12" height="16" fill="#cfe3f0" stroke="{INK}" stroke-width="0.4"/>' for i in range(int(p.w / 24) + 1))
          + f'<rect x="0" y="{p.h * 0.55:.2f}" width="{p.w:.2f}" height="{p.h * 0.45:.2f}" fill="#d9d2c3"/>')
    bunting(p)


def humroom(p, night=False):
    p.bg("humroom", pan=0.3)
    if night:
        p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="#1d2a4a" fill-opacity="0.28"/>')


INES = "Signora Ines sits at the table, within arm's reach."


def roof_close(p, rail=(6.0, 16.0)):
    """a closer view of the roof terrace: a strip of sky, the railing far behind (fine mesh), the floor"""
    w, h = p.w, p.h
    t, b = rail
    p.tint(SKYC)
    o = [f'<rect x="0" y="{b:.2f}" width="{w:.2f}" height="{h - b:.2f}" fill="{FLOOR}"/>']
    o += [f'<path d="M{x:.2f},{t:.2f} V{b:.2f}" stroke="#c4ccd4" stroke-width="0.25"/>' for x in [i * 1.6 for i in range(int(w / 1.6) + 1)]]
    o += [f'<path d="M{x:.2f},{t:.2f} V{b:.2f}" stroke="{INK}" stroke-width="0.6"/>' for x in [6 + i * 22 for i in range(int(w / 22) + 1)]]
    o.append(f'<path d="M0,{t:.2f} H{w:.2f}" stroke="{INK}" stroke-width="1.0"/><path d="M0,{b - 0.6:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.6"/>')
    p.raw("".join(o))


# ================================================================ PART 1 (pages 4-6)
TY = 100.0


def kid(p, who, pose, face, x, h=48):
    p.char(who, pose, face, x=x, base=TY + h * 0.36, h=h)


def flat_board(x, y, w=18.0):
    """Rosa's old pin board lying flat on the table (seen at a slant)"""
    o = f'<path d="M{x:.2f},{y:.2f} L{x + w:.2f},{y:.2f} L{x + w - 3:.2f},{y - 5:.2f} L{x + 3:.2f},{y - 5:.2f} Z" fill="{WOODB}" stroke="{INK}" stroke-width="0.45"/>'
    for r in range(3):
        for i in range(5 + r):
            o += f'<circle cx="{x + 4 + i * (w - 8) / (4 + r) - r * 0.6:.2f}" cy="{y - 4 + r * 1.4:.2f}" r="0.35" fill="#5b3b1c"/>'
    return o


pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
RC = (8.0, 34.0)
p = pg.panel(0).alt("The roof terrace, afternoon. At the low table, far from the railing, Signora Rosa sets down a closed glass jar "
                    "of dried lentils and her old wooden party board with rows of pins, no bins, no cover. Mira, Teo and Pia are at "
                    "the table; Signora Ines stands beside them, within arm's reach. The railing is far behind; nobody near it.")
roof_close(p, RC)
p.char("rosa", "talk", "r", x=16, base=TY + 34, h=96)
p.char("ines", "stand", "l", x=78, base=TY + 34, h=94)
kid(p, "mira", "stand", "l", 40, 58)
kid(p, "teo", "look", "l", 53, 60)
kid(p, "pia", "surprised", "l", 65, 54)
table(p, 2, 88, TY)
p.raw(jar(20, TY, 1.0) + flat_board(40, TY, 24))
p.caption("Signora Rosa brings her lentil jar.", w=40, x=47, y=2.5)
say(p, "rosa", "Party on Saturday!")

p = pg.panel(1).alt("Signora Rosa holds up a sheet of stickers and points at 8 empty yoghurt pots in a row on the table. Pia "
                    "counts the pots with one finger. Signora Ines stands at the table, within arm's reach.")
roof_close(p, RC)
p.char("rosa", "talk", "r", x=16, base=TY + 34, h=96)
p.char("ines", "stand", "l", x=78, base=TY + 34, h=94)
kid(p, "pia", "point", "l", 60, 58)
table(p, 2, 88, TY)
p.raw(pots(31, TY, 5.6, 0.75) + sticker_sheet(26, TY - 56, 13, 10, -8))
p.caption("Party game: a lentil lands in a bin. You get a sticker from that pot.", w=40, x=47, y=2.5)
say(p, "rosa", "I have 100 stickers and 8 pots.")

p = pg.panel(2).alt("Signora Rosa frowns at the 8 empty pots on the table. Coil the snail sits on the jar's lid, antennae in a "
                    "question mark. Mira opens her Logbook; Teo holds up his Looker. Signora Ines stands at the table.")
roof_close(p, RC)
p.char("rosa", "talk", "r", x=16, base=TY + 34, h=96)
p.char("ines", "stand", "l", x=79, base=TY + 34, h=92)
kid(p, "mira", "write", "l", 40, 56)
kid(p, "teo", "look", "l", 62, 58)
table(p, 2, 88, TY)
p.raw(jar(74, TY, 1.0) + pots(30, TY, 4.6, 0.6))
p.coil("question", x=74, base=TY - 18.2, h=7, face="l")
p.caption("Coil the snail looks on.", w=34, x=53, y=2.5)
sa(p, "rosa", "How many in each pot?", "r", 34, dy=-34)
sa(p, "rosa", "No pot runs out, please!", "r", 26, dy=-10, dx=8)

p = pg.panel(3).alt("Teo reads through the Looker; Mira, Pia and Signora Ines lean in at the table. On it, the jar and Rosa's old "
                    "pin board lying flat. The caption is the Explorer's Question.")
roof_close(p, RC)
p.char("ines", "talk", "l", x=78, base=TY + 34, h=94)
p.char("teo", "look", "r", x=15, base=TY + 30, h=72)
kid(p, "mira", "think", "l", 42, 56)
kid(p, "pia", "stand", "l", 55, 52)
table(p, 2, 88, TY)
p.raw(jar(72, TY, 0.95) + flat_board(34, TY, 22))
p.caption("We can't guess one lentil. Can we guess where 80 lentils go?", w=58, x=2, y=2.5)
say(p, "ines", "Teo, Mira, Pia: what could we make?")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Mira looks at Rosa's old pin board on the roof table. A thought picture behind her: the balance from the Hum "
                    "Room, level, its pointer on the middle mark. Signora Ines stands at the table, within arm's reach.")
roof_close(p, RC)
p.char("ines", "stand", "l", x=76, base=TY + 34, h=94)
kid(p, "mira", "think", "l", 50, 62)
table(p, 2, 88, TY)
p.raw(flat_board(16, TY, 22))
p.raw(thought(26, 40, 22, 14, balance(26, 44, 1.0), (44, 62)))
p.caption("Fair test: the pointer sits on the middle mark.", w=40, x=48, y=2.5)
say(p, "mira", "Check the zero first!")

p = pg.panel(1).alt("The Hum Room. Signora Ines lifts the new printed board off the stopped printer: rows of pins, bins 1 to 8, "
                    "the hopper and a peg at the top; no lentils. Mira, Teo and Pia watch from the doorway on the right, away "
                    "from the printer.")
humroom(p)
p.prop("prop-printer", 2, 72, 36)
p.char("ines", "stand", "r", x=34, base=124, h=84)
board(p, 47, 96, 20, "bare")
for who, pose, x, h in (("pia", "point", 62, 40), ("mira", "stand", 72, 42), ("teo", "stand", 81, 44)):
    p.char(who, pose, "l", x=x, base=128, h=h)
p.caption("In the workshop (the Hum Room), Signora Ines prints a new board.", w=44, x=2, y=2.5)
say(p, "pia", "Bins 1 to 8. And a pointer!")

p = pg.panel(2).alt("Night in the Hum Room; no children. Signora Ines alone at the workbench tapes a clear panel over the board, "
                    "which lies flat; the scissors lie beside her hand. The closed jar of lentils stands on a high shelf behind her. "
                    "The lentils are drawn as a small group under her hand at the top of the board, not in bins.")
humroom(p, night=True)
p.raw(f'<rect x="56" y="30" width="32" height="3" fill="{WOODB}" stroke="{INK}" stroke-width="0.5"/>' + jar(74, 30, 0.9))
p.char("ines", "ask", "r", x=34, base=126, h=88)
p.raw(f'<rect x="30" y="98" width="59" height="4" fill="{WOODB}" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M44,98 L80,98 L84,90 L48,90 Z" fill="#e3e0d8" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M45,97.4 L79.4,97.4 L83,90.6 L48.6,90.6 Z" fill="#cfe9f7" fill-opacity="0.55" stroke="#7fb3d1" stroke-width="0.4"/>'
      f'<path d="M44,98 L80,98 M84,90 L48,90" stroke="#f6edc8" stroke-width="1.4"/>'
      + "".join(f'<circle cx="{50 + i * 1.6:.2f}" cy="{93 + (i % 2) * 0.8:.2f}" r="0.6" fill="{LENTC}"/>' for i in range(6)))
p.prop("prop-scissors-safe", 62, 99, 6)
p.caption("Signora Ines seals 80 lentils in behind a clear cover.", w=44, x=44, y=2.5)

p = pg.panel(3).alt("The roof terrace, the low table. The board stands in its two feet, guard on, the pointer hanging from its peg; "
                    "every lentil together in the hopper at the top, the bins empty. Teo looks through the guard at the rows "
                    "of pins. Teo holds the Looker; Signora Ines stands at the table, within arm's reach.")
roof_close(p, RC)
p.char("ines", "stand", "l", x=80, base=TY + 34, h=94)
p.char("teo", "look", "r", x=14, base=TY + 30, h=72)
table(p, 2, 88, TY)
bx = board(p, 50, TY + 1.0, 38)
p.caption("Teo looks at the pins.", w=30, x=56, y=2.5)
say(p, "teo", "So many pins! Where will they bounce?")
sa(p, "ines", "Count one by one. Write each number down.", "l", 30, dy=6)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=186, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Teo holds his fist out towards the board: Pia's hand stops. Teo holds up the one-tall-pile card (one tall bar "
                    "in the middle). Signora Ines smiles at the table. Every lentil is in the hopper; the bins are empty.")
H = p.h
roof_close(p)
p.char("ines", "stand", "l", x=80, base=H + 18, h=62)
table(p, 40, 89, H - 18)
board(p, 62, H - 17, 18)
p.char("pia", "build", "l", x=76, base=H + 10, h=40)
p.char("teo", "point", "r", x=14, base=H + 8, h=58)
hx, hy = hand_at(14, H + 8, 58, "point-r")
p.raw(card_held(hx - 2, hy + 2, 16, "tall"))
sa(p, "teo", "Wait! Guess first! My guess: one tall pile.", "r", 40, dy=-30)
sa(p, "teo", "They fall straight down from the gate.", "r", 36, dy=0, dx=4)

p = pg.panel(1).alt("Pia holds the flat card up over her head: eight short bars, all the same. Signora Ines stands behind her.")
roof_close(p)
p.char("ines", "stand", "r", x=14, base=H + 14, h=70)
p.char("pia", "cheer", None, x=50, base=H + 14, h=60)
p.raw(card_held(50 - 0.16 * 60 - 17, H + 14 - 0.6 * 60 - 10.5, 18, "flat"))
sa(p, "pia", "My guess: flat.", "r", 22, dy=-12)
sa(p, "pia", "The pins share them out evenly.", "r", 26, dy=14)

p = pg.panel(2).alt("Mira holds the hill card up over her head (bars low at both ends, tall in the middle). Signora Ines stands "
                    "beside her.")
roof_close(p)
p.char("mira", "cheer", None, x=30, base=H + 14, h=62)
p.char("ines", "stand", "l", x=80, base=H + 14, h=70)
p.raw(card_held(30 - 0.16 * 62 - 17, H + 14 - 0.6 * 62 - 10.5, 18, "hill"))
sa(p, "mira", "My guess: a hill.", "r", 24, dy=-12)
sa(p, "mira", "Like the sand in an egg timer.", "r", 26, dy=14)

p = pg.panel(3).alt("Teo turns to the reader, fist out. Behind him Pia and Mira hold their cards; Signora Ines at the table. The "
                    "board stands in its feet, every lentil in the hopper at the top; the bins are empty.")
roof_close(p)
p.char("ines", "stand", "l", x=80, base=H + 12, h=62)
table(p, 52, 89, H - 22)
board(p, 68, H - 21, 15)
p.char("pia", "stand", "r", x=40, base=H - 2, h=40)
p.char("mira", "stand", "l", x=56, base=H - 2, h=42)
p.raw(card_held(29, H - 34, 12, "flat") + card_held(58, H - 36, 12, "hill"))
p.char("teo", "point", None, x=16, base=H + 10, h=62)
say(p, "teo", "Your turn. Guess first!")
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=196, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The roof terrace, the low table; Signora Ines at the table. The board stands with a book under its right "
                    "foot, so it leans to the left; the pointer's tip hangs off the middle mark. Most lentils lie in bins 1, 2 and 3. "
                    "Teo points at them, delighted.")
H = p.h
roof_close(p)
p.char("ines", "stand", "l", x=82, base=H + 16, h=66)
table(p, 24, 89, H - 20)
board(p, 54, H - 19, 40, "book")
p.char("teo", "point", "r", x=13, base=H + 8, h=60)
p.caption("Teo's first run: a book under one foot.", w=36, x=2, y=2.5)
say(p, "teo", "The lentils like the left!")

p = pg.panel(1).alt("Close to the board with the book under its right foot: Mira points at the pointer's tip, far from the middle "
                    "mark; Pia holds up one finger; Teo slides the book away. Signora Ines watches from the table.")
roof_close(p)
p.char("mira", "point", "r", x=12, base=72, h=58)
p.char("pia", "point", "l", x=80, base=70, h=52)
table(p, 2, 89, H - 16)
board(p, 44, H - 15, 32, "book")
p.char("ines", "stand", "r", x=24, base=H + 34, h=60)
p.char("teo", "build", "l", x=76, base=H + 10, h=40)
sa(p, "mira", "Was that fair?", "r", 20, dy=-10, dx=-2)
sa(p, "pia", "Check the zero first!", "l", 24, dy=-2, dx=2)
sa(p, "teo", "The board was leaning!", "l", 26, dy=0)

p = pg.panel(2).alt("Three pictures in a row, run 1, run 2, run 3: the board level, the pointer on the middle mark. A star marks "
                    "where the first lentil lands: bin 2, then bin 6, then bin 4. In each, the same hill of lentils: tall in bins 4 "
                    "and 5, almost empty in bins 1 and 8. Teo and Signora Ines stand at the table between runs.")
roof_close(p)
table(p, 2, 89, H - 26)
for i, k in enumerate((2, 6, 4)):
    board(p, 17 + i * 27.5, H - 25, 25, f"hill-{k}")
p.char("teo", "stand", "r", x=10, base=H + 16, h=46)
p.char("ines", "stand", "l", x=80, base=H + 30, h=56)
p.caption("First lentil: bin 2, then 6, then 4. The same hill every run.", w=60, x=2, y=2.5)
say(p, "teo", "One lentil? Nobody knows!")

p = pg.panel(3).alt("The contrast picture, big: the board without its guard, one lentil's zigzag path (blue) to a middle bin, and "
                    "one path (red, dashed) to bin 1 that bounces left at every pin. Pia points at the red path; Mira writes in her Logbook; "
                    "Teo grins. Coil on the table edge, antennae '!'. Signora Ines at the table.")
roof_close(p)
p.char("mira", "write", "r", x=11, base=74, h=60)
p.char("pia", "point", "l", x=81, base=82, h=58)
p.char("ines", "stand", "l", x=88, base=H + 34, h=60)
table(p, 2, 89, H - 14)
board(p, 57, H - 13, 28, "paths")
p.char("teo", "cheer", "r", x=10, base=H + 16, h=34)
p.coil("surprised", x=76, base=H - 14, h=6, face="l")
say(p, "pia", "Bin 1? Every bounce goes left!", 66, 13, w=36)
say(p, "mira", "The middle has many ways down.", 33, 34, w=23)
say(p, "mira", "My hill! But not because of sand.", 33, 62, w=24)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
NUMS = [3, 8, 16, 23, 23, 16, 8, 3]
p = pg.panel(0).alt("The low table on the roof terrace. The 8 yoghurt pots in a row, each with a number of stickers written on its "
                    "side: 3, 8, 16, 23, 23, 16, 8, 3. Mira reads the counts from her Logbook; Teo drops stickers into the "
                    "pots. Signora Ines and Signora Rosa at the table.")
roof_close(p, (8.0, 34.0))
p.char("rosa", "stand", "r", x=12, base=TY + 34, h=92)
p.char("ines", "stand", "l", x=80, base=TY + 34, h=92)
p.char("mira", "write", "r", x=30, base=TY + 14, h=60)
p.char("teo", "build", "r", x=50, base=TY + 12, h=58)
table(p, 2, 88, TY)
p.raw(pots(10.0, TY + 13, 9.4, 1.05, nums=NUMS, stickers=2))
p.caption("They fill the pots like their pile, plus spares.", w=40, x=47, y=2.5)
say(p, "mira", "Most stickers in the middle pots.", avoid=[(2, TY - 16, 88, TY + 4)])
sa(p, "teo", "A few at the edges.", "r", 22, dy=12, dx=-2)

p = pg.panel(1).alt("The courtyard on Saturday, the party table under bunting. Mira takes her turn with the board: Signora Rosa "
                    "stands right beside the board as Mira turns it with her; Signora Ines hands out stickers. No toddlers at the table. The "
                    "middle pots are nearly empty, but every pot still has a sticker in it.")
courtyard(p)
p.char("rosa", "cheer", "r", x=14, base=TY + 30, h=78)
kid(p, "mira", "build", "l", 44, 48)
p.char("ines", "talk", "l", x=74, base=TY + 30, h=78)
table(p, 2, 88, TY)
board(p, 30, TY + 1, 20, "hill")
p.raw(pots(50, TY, 4.6, 0.6, stickers=1) + sticker_sheet(52, TY - 22, 10, 7, 10))
p.caption("Saturday: the lentil game at the party.", w=40, x=46, y=14)
say(p, "rosa", "Spares in every pot. None ran out!")

p = pg.panel(2).alt("Under the bunting, Teo hands Mira his one-tall-pile card; Mira's Logbook lies open, "
                    "Teo's tall-pile guess drawn on it, a star beside it. Pia laughs; Coil on the table, antennae '!'. Signora Ines stands at the table.")
courtyard(p)
p.char("teo", "point", "r", x=16, base=TY + 22, h=58)
kid(p, "mira", "write", "l", 46, 52)
kid(p, "pia", "cheer", "l", 60, 44)
p.char("ines", "stand", "l", x=76, base=TY + 30, h=76)
table(p, 2, 88, TY)
hx, hy = hand_at(16, TY + 22, 58, "point-r")
p.raw(card_held(hx - 2, hy - 8, 14, "tall") + logbook(48, TY - 7, 13, 9, star=True, rot=-4))
p.coil("surprised", x=66, base=TY, h=6, face="l")
say(p, "teo", "My guess was wrong. Write it too!")
say(p, "mira", "Wrong guesses help us learn.")

p = pg.panel(3).alt("Signora Rosa sets a small box of old gear wheels on the party table. Coil sits on the biggest gear, "
                    "antennae in dots. The children lean in; Signora Ines beside them.")
courtyard(p)
p.char("rosa", "talk", "r", x=14, base=TY + 30, h=78)
kid(p, "mira", "think", "l", 46, 46)
kid(p, "teo", "look", "l", 57, 48)
kid(p, "pia", "surprised", "l", 67, 42)
p.char("ines", "stand", "l", x=78, base=TY + 30, h=74)
table(p, 2, 88, TY)
p.raw(gears(34, TY, 1.3))
p.coil("wait", x=29, base=TY - 10.5, h=6, face="r")
p.caption("Signora Rosa's next present: old gear wheels from her clock shop.", w=52, x=35, y=14)
say(p, "rosa", "Can wheels count without fingers?")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The courtyard on party day, a long table with bunting above. On the table stands the printed board in its "
                        "two feet, guard on, the pointer hanging at the top; every lentil together in the hopper at the top. In front "
                        "of it, 8 empty yoghurt pots in a row and a sheet of stickers. Signora Rosa behind the table, smiling; Mira, "
                        "Teo and Pia lean in; Coil on the edge of the table, antennae in a question mark. No lentil in any bin, no "
                        "sticker in any pot.")
    courtyard(p)
    for who, pose, face, x, h in (("rosa", "cheer", "r", 30, 84), ("mira", "think", "r", 58, 58), ("teo", "look", "l", 140, 60),
                                  ("pia", "point", "l", 158, 54)):
        p.char(who, pose, face, x=x, base=100 + h * 0.34, h=h)
    table(p, 6, 176, 100)
    board(p, 100, 101, 44)
    p.raw(pots(124, 100, 6.4, 0.85) + sticker_sheet(16, 92, 12, 8, -6))
    p.coil("question", x=170, base=100, h=8, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def hill_mark(cx, cy, s=1.0, nums=False):
    """a small hill of lentil dots in 8 bins under three rows of pins (outline only)"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    for r in range(3):
        n = r + 4
        for i in range(n):
            o += f'<circle cx="{(i - (n - 1) / 2) * 2.2:.2f}" cy="{-7 + r * 2.0:.2f}" r="0.4" fill="{INK}"/>'
    o += f'<path d="M-9,7 H9" stroke="{INK}" stroke-width="0.4"/>' + "".join(f'<path d="M{-9 + k * 2.25:.2f},1.5 V7" stroke="{INK}" stroke-width="0.3"/>' for k in range(9))
    for k, n in enumerate((0, 1, 2, 4, 4, 2, 1, 0)):
        for j in range(n):
            o += f'<circle cx="{-7.9 + k * 2.25:.2f}" cy="{6.2 - j * 1.3:.2f}" r="0.55" fill="{LENTC}"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=84, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 33 is marked; Mira holds her pencil "
                                                        "at circle 34, where a small hill of lentils in bins is drawn under three "
                                                        "rows of pins; the dotted trail to circle 35 is half coloured. Coil, last "
                                                        "as always, on the trail.")
    p.raw(f'<path d="M14,12 Q30,14 52,30" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M52,30 Q64,18 74,14" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((14, 12, True), (52, 30, False), (74, 14, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(hill_mark(52, 30, 0.7))
    p.coil("trail", x=66, base=22, h=5)
    p.char("mira", "point", "r", x=27, base=52, h=34)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 34.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + hill_mark(15, 14, 1.1) + T(4, 5.0, "34", size=TXT)
            + T(15, 33.0, ART("stamp_ways", "1, 7, 21, 35"), size=TXT)
            + f'<path d="M30,13 Q35,7 40,13" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="15.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 25.0, "35", size=TXT))
    t = ("Worked example for circle 34: a dashed circle with a small hill of lentils in 8 bins under three rows of pins, the "
         "numbers 1, 7, 21, 35 beside it; the trail to circle 35 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 16" width="40mm" height="16mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def die(x, y, n):
    P = {1: [(0, 0)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)]}
    return (f'<rect x="{x - 4.5:.2f}" y="{y - 4.5:.2f}" width="9" height="9" rx="1.6" fill="#ffffff"/>'
            + "".join(f'<circle cx="{x + a * 2.4:.2f}" cy="{y + b * 2.4:.2f}" r="0.8" fill="{INK}" stroke="none"/>' for a, b in P[n]))


def tiles():
    tile("life-dice.svg", die(14, 8, 3) + die(26, 8, 4), "Two dice, one showing 3 and one showing 4.")
    tile("life-coin.svg", f'<circle cx="20" cy="8" r="6.5" fill="{SUN}"/><circle cx="20" cy="8" r="4.6" fill="none"/>'
         f'<path d="M10,12 q-3,-4 0,-8 M30,4 q3,4 0,8" fill="none" stroke="{MIST}"/>', "A coin spinning in the air.")
    hs = (5, 8, 11, 12, 11, 8, 5)
    tile("life-heights.svg", "".join(f'<rect x="{7 + i * 4:.2f}" y="{14 - hs[i]:.2f}" width="3" height="{hs[i]:.2f}" rx="1" fill="{SKY}"/>' for i in range(7))
         + '<path d="M5,14 h30"/>', "Seven bars like children in a row: a few short, most of middle height, a few tall.")
    0 and tile("life-weather.svg", f'<path d="M12,8 q0,-5 5,-5 q2,-3 6,-1 q5,0 5,5 q3,0 3,3 q0,2 -3,2 h-15 q-3,0 -3,-2 q0,-2 2,-2 Z" fill="#ffffff"/>'
         + "".join(f'<path d="M{15 + i * 4:.2f},13 l-1,2.4" stroke="{SKY}"/>' for i in range(4)), "A rain cloud with drops falling.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], ART("facts_ages", "ages 6–8 and 9–12"), 3, 1),
             (["icon-difficulty-2"], ART("facts_difficulty", "difficulty 2"), 66, 1),
             (["icon-clock"], ART("facts_time", "35 min (6–8), 50 min (9–12)"), 108, 1),
             (["icon-print-hours"], ART("facts_print", "print about 2.5 h, about 78 g (model estimates); lentils sealed in the day before"), 3, 9),
             (["arc-6"], ART("facts_place", "a flat table indoors; builds on: check the zero first"), 3, 17),
             (["icon-warning"], ART("facts_grownup", "grown-up: start with the Grown-up check"), 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: find and count (activity C)
FIND = [1, 4, 7, 10, 9, 6, 3, 1]


def activity():
    H, W = 52.0, 122.0
    pg = ColourPage("Find and count", w=W, h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The low table on the roof terrace, far from the railing: a big drawing of a lentil "
                        "board with lentils in its 8 bins, among cups, pencils and Coil the snail; Signora Ines sits at the table. "
                        "A tally column 'How many?' for bins 1 to 8. The answer key is printed small and upside down in a corner.")
    p.raw(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    x0, y0, bw, bh = 6.0, 6.0, 7.4, 30.0
    o = f'<rect x="{x0 - 2:.2f}" y="{y0 - 4:.2f}" width="{8 * bw + 4:.2f}" height="{bh + 12:.2f}" rx="1.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
    for r in range(4):
        n = r + 5
        for i in range(n):
            o += f'<circle cx="{x0 + 4 * bw + (i - (n - 1) / 2) * bw:.2f}" cy="{y0 + 1 + r * 3.2:.2f}" r="0.6" fill="none" stroke="{INK}" stroke-width="0.4"/>'
    yb = y0 + bh
    for k in range(9):
        o += f'<path d="M{x0 + k * bw:.2f},{y0 + 14:.2f} V{yb:.2f}" stroke="{INK}" stroke-width="0.5"/>'
    o += f'<path d="M{x0:.2f},{yb:.2f} H{x0 + 8 * bw:.2f}" stroke="{INK}" stroke-width="0.6"/>'
    for k, n in enumerate(FIND):
        for j in range(n):
            col, row = j % 2, j // 2
            o += f'<ellipse cx="{x0 + k * bw + 2.3 + col * 2.8:.2f}" cy="{yb - 1.3 - row * 2.4:.2f}" rx="1.2" ry="0.95" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
        o += T(x0 + (k + 0.5) * bw, yb + 5.6, str(k + 1), size=4.6)
    tx = 76.0
    o += T(tx + 10, 6.0, ART("act_howmany", "How many?"), size=4.6)
    for k in range(8):
        o += T(tx + 2, 11.5 + k * 5.0, str(k + 1), size=4.6, anchor="start") + f'<rect x="{tx + 7:.2f}" y="{7.8 + k * 5.0:.2f}" width="10" height="4.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    key = ART("act_key", "1 4 7 10 9 6 3 1")
    o += f'<g transform="rotate(180 30 {H - 4:.2f})">' + T(30, H - 2.6, key, size=4.6, weight=500) + "</g>"
    p.raw(o)
    p.char("ines", "stand", "l", x=106, base=H + 4, h=40)
    p.coil("idle", x=66, base=H - 4, h=6, face="r")
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), w=182.0)


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="MA-3")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
