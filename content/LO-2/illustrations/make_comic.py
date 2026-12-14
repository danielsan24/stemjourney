#!/usr/bin/env python3
"""LO-2 comic script (14-page booklet: tools/booklet_format.py LO-2; guide design/COMIC_HOWTO.md; bubble and terrace helpers
from content/LO-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 activity (D: colour the
wheels). The counter is the CAD render of make_comic_figs.py: at rest (0 0 0 0, turn 0) before page 11; a reading only
on pages 11 and 12.

Held on every roof panel (script.md): the club works at the low table in the middle of the roof terrace, far from the
railing; Signora Ines stands at the table within arm's reach in every roof panel (no sitting pose in the asset set: the
alt text says "stands"). The railing is chest-high with a fine mesh; nobody climbs, leans over or sits on it. The printer
appears only in the Hum Room (panel 6), the children at the door, away from it. No tool in any panel. The tin is opened
only with its dial. Before page 11 no picture shows a reading past turn 0 except the planned wrong start of panel 7 (one
loose wheel, its cut marks 1 0 1 0, no turn count); the tin's dial shows 0 0 until page 12. Words drawn in the art go
through comic.l10n_art (ART).

Run: .venv/bin/python content/LO-2/illustrations/make_comic.py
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
STRINGC = "#8a6d3b"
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



def _cands(p, who, text, gap=0.8, avoid=(), widths=(20, 22, 24, 26, 28, 30, 34, 38)):
    """every bubble place for one line: inside the panel, over no face, caption or `avoid` rect, tail tip at the mouth
    (<= TAIL_MAX face radii); [(score, cx, cy, ww, hh, tip, r)]"""
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    taken = [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions] + list(avoid)
    faces = [f for ch in p.chars for f in ch["faces"]]
    out = []
    for ww in widths:
        lines = wrap(text, ww - 5, BUBBLE_MM)
        if len(lines) > 4:
            continue
        hh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
        for cx in [ww / 2 + 1.2 + 1.5 * i for i in range(int((p.w - ww - 2.4) / 1.5) + 1)]:
            for cy in [hh / 2 + 1.2 + 1.5 * j for j in range(int((p.h - hh - 2.4) / 1.5) + 1)]:
                Rr = (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)
                if any(Rr[0] < t[2] + 1 and t[0] < Rr[2] + 1 and Rr[1] < t[3] + 1 and t[1] < Rr[3] + 1 for t in taken):
                    continue
                bad = False
                for fx, fy, fr in faces:
                    nx, ny = min(max(fx, Rr[0]), Rr[2]), min(max(fy, Rr[1]), Rr[3])
                    if math.hypot(nx - fx, ny - fy) < fr * 1.02:
                        bad = True
                        break
                if bad:
                    continue
                tip, r = _tip(c, cx, cy, gap)
                if tip is None or r > TAIL_MAX - 0.05:
                    continue
                if any(_seg_rect(cx, cy, tip[0], tip[1], t) for t in taken):
                    continue
                L = math.hypot(cx - tip[0], cy - tip[1])
                out.append((L + 0.05 * ww, cx, cy, ww, hh, tip, r))
    out.sort()
    return out


def say_all(p, lines, avoid=(), top=1500, try_only=False):
    """place all bubbles of a panel together (depth-first over each line's best places): reading order (each bubble
    below the one before it, or wholly to its right), no two bubbles overlap, no tail passes under another bubble"""
    C_ = [_cands(p, w, t, avoid=avoid)[:top] for w, t in lines]
    best = [None]

    def rect(b):
        return (b[1] - b[3] / 2, b[2] - b[4] / 2, b[1] + b[3] / 2, b[2] + b[4] / 2)

    def ok(prev, b):
        R2 = rect(b)
        for q in prev:
            R1 = rect(q)
            if R1[0] < R2[2] + 1 and R2[0] < R1[2] + 1 and R1[1] < R2[3] + 1 and R2[1] < R1[3] + 1:
                return False
            if _seg_rect(b[1], b[2], b[5][0], b[5][1], R1) or _seg_rect(q[1], q[2], q[5][0], q[5][1], R2):
                return False
        if prev:
            q = prev[-1]
            right = R2[0] >= rect(q)[2] + 1.0
            if not (b[2] >= q[2] + 2.0 or right):
                return False
            if right and R2[1] < rect(prev[0])[1] - 1.0:       # a bubble to the right starts no higher than the first one
                return False
            if not right and R2[1] < rect(q)[1] - 1.0:
                return False
        return True

    deep = [0]

    def dfs(i, prev, sc):
        deep[0] = max(deep[0], i)
        if best[0] and sc >= best[0][0]:
            return
        if i == len(lines):
            best[0] = (sc, list(prev))
            return
        for b in C_[i]:
            if ok(prev, b):
                dfs(i + 1, prev + [b], sc + b[0])
    dfs(0, [], 0.0)
    if not best[0]:
        if try_only:
            if os.environ.get("SAYDBG"):
                print("   cands", [len(c) for c in C_], "depth", deep[0], [ch["who"] + str(tuple(round(v) for v in ch["mouth"])) for ch in p.chars])
            return False
        print(f"  NO JOINT PLACE on {PAGE[0]}: {lines}")
        for w, t in lines:
            say(p, w, t, avoid=avoid)
        return
    for (w, t), b in zip(lines, best[0][1]):
        TAILS.append((PAGE[0], w, t, b[6]))
        p.say(w, t, b[1], b[2], w=b[3], tail_to=b[5])
    return True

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




# ================================================================ the roof terrace and props
WOOD_D2 = "#7d5a35"


def rails(p):
    return 0.31 * p.h, 0.48 * p.h


def terrace(p, door=None, floor=None, clock4=False):
    """the roof terrace: sky, the railing far behind (a fine mesh), the floor; the roof door (door = x), with a clock face
    above it showing 4 o'clock (clock4)"""
    w, h = p.w, p.h
    RAIL_TOP, RAIL_BOT = rails(p)
    floor = RAIL_BOT if floor is None else floor
    p.tint(SKYC)
    o = [f'<rect x="0" y="{floor:.2f}" width="{w:.2f}" height="{h - floor:.2f}" fill="{FLOOR}"/>']
    for i in range(1, 6):
        yy = floor + (h - floor) * (i / 6) ** 1.4
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.35"/>')
    o.append(f'<rect x="0" y="{RAIL_TOP:.2f}" width="{w:.2f}" height="{RAIL_BOT - RAIL_TOP:.2f}" fill="#ffffff" fill-opacity="0.35"/>')
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="#c4ccd4" stroke-width="0.25"/>' for x in [i * 1.6 for i in range(int(w / 1.6) + 1)]]
    o += [f'<path d="M{x:.2f},{RAIL_TOP:.2f} V{RAIL_BOT:.2f}" stroke="{INK}" stroke-width="0.7"/>' for x in [6 + i * 22 for i in range(int(w / 22) + 1)]]
    o.append(f'<path d="M0,{RAIL_TOP:.2f} H{w:.2f}" stroke="{INK}" stroke-width="1.2"/><path d="M0,{RAIL_BOT - 1:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    if door is not None:
        o.append(f'<rect x="{door:.2f}" y="14" width="26" height="{floor - 14 + 22:.2f}" fill="#efe4cf" stroke="{INK}" stroke-width="0.6"/>'
                 f'<rect x="{door + 3:.2f}" y="17" width="20" height="{floor + 5:.2f}" fill="#7a5a3a" stroke="{INK}" stroke-width="0.5"/>'
                 f'<circle cx="{door + 19:.2f}" cy="{floor - 4:.2f}" r="0.9" fill="{SUN}"/>')
        if clock4:
            cx, cy, r = door + 13, 8.5, 5.6
            o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
                     + "".join(f'<path d="M{cx + r * 0.82 * math.cos(math.radians(a)):.2f},{cy + r * 0.82 * math.sin(math.radians(a)):.2f} L{cx + r * 0.95 * math.cos(math.radians(a)):.2f},{cy + r * 0.95 * math.sin(math.radians(a)):.2f}" stroke="{INK}" stroke-width="0.4"/>' for a in range(0, 360, 30))
                     + f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r * 0.78:.2f}" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>'
                     f'<path d="M{cx:.2f},{cy:.2f} L{cx + r * 0.5 * math.cos(math.radians(-90 + 120)):.2f},{cy + r * 0.5 * math.sin(math.radians(-90 + 120)):.2f}" stroke="{INK}" stroke-width="0.8" stroke-linecap="round"/>')
    p.raw("".join(o))


def bench(p, x0, x1, top, legs=12.0):
    """the low wooden bench of the roof terrace (as in PL-1 panel 20)"""
    p.raw(f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="5" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
          f'<rect x="{x0 + 4:.2f}" y="{top + 5:.2f}" width="3" height="{legs:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
          f'<rect x="{x1 - 7:.2f}" y="{top + 5:.2f}" width="3" height="{legs:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')


def table(p, x0, x1, top, legs=True):
    """a low table: its top at y = top, drawn in front of whoever stands behind it"""
    o = f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="4" rx="0.8" fill="{TABLE}" stroke="{INK}" stroke-width="0.55"/>'
    if legs:
        o += (f'<rect x="{x0 + 3:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="{x1 - 6:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(o)


def gearmark(x, y, r=2.6):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.55:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>'
            f'<circle cx="{x:.2f}" cy="{y - r:.2f}" r="0.45" fill="{INK}"/>')





def card_held(x, y, w, kind):
    """a guess card held up: the same symbols as the page-6 cards (make_figs.card_art), no words"""
    import make_figs as M
    h = w * 0.62
    s = w / 42.0 * 0.95
    return (f'<g><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>'
            + f'<g transform="translate({x + w / 2:.2f},{y + h * 0.5:.2f}) scale({s:.3f})">{M.card_art(0, 0, kind, 1.0)}</g></g>')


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
    return (f'<circle cx="{(cx + tx) / 2 + 1:.2f}" cy="{(cy + ry + ty) / 2:.2f}" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>') + inner


def gear(cx, cy, r, teeth, rot=0.0, fill="#d9dee4"):
    pts = []
    for k in range(teeth * 4):
        a = math.radians(rot + k * 360 / (teeth * 4))
        rr = r if k % 4 in (1, 2) else r * 0.82
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return (f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{fill}" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.22:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>')



def chair(x, base, h=24.0):
    return (f'<rect x="{x - 8:.2f}" y="{base - h * 0.45:.2f}" width="16" height="2.4" fill="{WOOD}" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x - 8:.2f}" y="{base - h:.2f}" width="2.4" height="{h:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x + 5.6:.2f}" y="{base - h * 0.45:.2f}" width="2.4" height="{h * 0.45:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')




TY = 100.0



# ================================================================ LO-2 props
BRASS, BRASS_D = "#d9b45a", "#a7832f"
TINC, TINC_D = "#7fa7b8", "#4f7585"
DARKC = "#3b4450"


def counter_img(p, cx, bottom, w):
    """the printed counter at rest (CAD render, make_comic_figs.py): every wheel at 0, turn 0"""
    return img_at(p, "cad-counter.svg", cx, bottom, w)


def box_of_wheels(x, y, s=1.0):
    """Signora Rosa's small cardboard box of old clock-shop wheels (brass, all sizes)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">'
    o += gear(-6, -9, 5.4, 9, fill=BRASS) + gear(3, -11, 4.2, 7, rot=10, fill=BRASS) + gear(9, -8, 3.2, 6, fill="#e6c878")
    o += (f'<path d="M-13,-6 L13,-6 L11,6 L-11,6 Z" fill="#c9a26b" stroke="{INK}" stroke-width="0.5"/>'
          f'<path d="M-13,-6 L-17,-10 L-9,-10 Z M13,-6 L17,-10 L9,-10 Z" fill="#b48d58" stroke="{INK}" stroke-width="0.4"/>')
    return o + "</g>"


def tin(x, y, w, dial=("0", "0"), opened=False, with_tag=True, key=False):
    """the small square tin with a two-number dial on its lid (each 0 to 9); a paper tag tied to it"""
    h = w * 0.62
    o = ""
    if opened:
        o += (f'<rect x="{x:.2f}" y="{y + h * 0.25:.2f}" width="{w:.2f}" height="{h * 0.75:.2f}" rx="1" fill="{TINC}" stroke="{INK}" stroke-width="0.5"/>'
              f'<rect x="{x + 1.4:.2f}" y="{y + h * 0.28:.2f}" width="{w - 2.8:.2f}" height="{h * 0.3:.2f}" fill="#2f3b44"/>'
              f'<path d="M{x:.2f},{y + h * 0.25:.2f} L{x + w * 0.1:.2f},{y - h * 0.6:.2f} L{x + w * 1.1:.2f},{y - h * 0.6:.2f} L{x + w:.2f},{y + h * 0.25:.2f} Z" fill="{TINC_D}" stroke="{INK}" stroke-width="0.5"/>')
        dx, dy = x + w * 0.28, y - h * 0.32
    else:
        o += (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{TINC}" stroke="{INK}" stroke-width="0.5"/>'
              f'<rect x="{x - 0.6:.2f}" y="{y:.2f}" width="{w + 1.2:.2f}" height="{h * 0.3:.2f}" rx="1" fill="{TINC_D}" stroke="{INK}" stroke-width="0.5"/>')
        dx, dy = x + w * 0.28, y + h * 0.36
    dw = 6.4
    for i, d in enumerate(dial):
        bx = dx + i * (dw + 1.2)
        o += f'<rect x="{bx:.2f}" y="{dy:.2f}" width="{dw:.2f}" height="7.4" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
        o += T(bx + dw / 2, dy + 5.9, ART("dial_" + d, d), size=4.6)
    if key:
        o += (f'<rect x="{x + w * 0.3:.2f}" y="{y + h * 0.36:.2f}" width="{w * 0.4:.2f}" height="{h * 0.2:.2f}" rx="1" fill="{BRASS}" stroke="{INK}" stroke-width="0.45"/>'
              f'<circle cx="{x + w * 0.36:.2f}" cy="{y + h * 0.46:.2f}" r="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
    if with_tag:
        tx, ty = x + w + 2.0, y + h * 0.5
        o += f'<path d="M{x + w:.2f},{y + h * 0.4:.2f} Q{tx:.2f},{ty - 3:.2f} {tx + 1:.2f},{ty:.2f}" fill="none" stroke="{STRINGC}" stroke-width="0.4"/>'
        o += paper_tag(tx, ty - 3.5, 18, 7, 1.7)
    return o


def paper_tag(x, y, w, h, r=1.6, rot=0.0):
    """the tag: four circles in a row, dark, light, dark, dark (no words in the art)"""
    o = f'<g transform="rotate({rot:.1f} {x + w / 2:.2f} {y + h / 2:.2f})">'
    o += (f'<path d="M{x + 3:.2f},{y:.2f} H{x + w:.2f} V{y + h:.2f} H{x + 3:.2f} L{x:.2f},{y + h / 2:.2f} Z" fill="#f7efd8" stroke="{INK}" stroke-width="0.45"/>'
          f'<circle cx="{x + 2.4:.2f}" cy="{y + h / 2:.2f}" r="0.5" fill="#ffffff" stroke="{INK}" stroke-width="0.25"/>')
    gap = (w - 6) / 4
    for i, dark in enumerate((1, 0, 1, 1)):
        o += f'<circle cx="{x + 5 + gap * (i + 0.5):.2f}" cy="{y + h / 2:.2f}" r="{r:.2f}" fill="{DARKC if dark else "#ffffff"}" stroke="{INK}" stroke-width="0.35"/>'
    return o + "</g>"


def sheet(x, y, rows, w=40.0, rot=0.0, rings=(), head=True, size=4.6):
    """a paper table (the child's table): rows = [(turn, 'd d d d' or '')]; rings = [(row index, col index)]"""
    rh = size * 1.25
    cw = (w - 9.0) / 4
    h = rh * (len(rows) + (1 if head else 0)) + 2
    o = f'<g transform="rotate({rot:.1f} {x + w / 2:.2f} {y + h / 2:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    yy = y + 1
    if head:
        for c, lab in enumerate(("4", "3", "2", "1")):
            o += T(x + 9 + cw * (c + 0.5), yy + size, lab, size=size, colour=MIST)
        yy += rh
    for r, (turn, vals) in enumerate(rows):
        o += f'<path d="M{x:.2f},{yy:.2f} h{w:.2f}" stroke="#b7bec6" stroke-width="0.3"/>'
        o += T(x + 4.5, yy + size, str(turn), size=size, colour=MIST)
        for c, v in enumerate(vals.split() if vals else []):
            o += T(x + 9 + cw * (c + 0.5), yy + size, ART("digit_" + v, v), size=size)
        for rr, cc in rings:
            if rr == r:
                o += f'<ellipse cx="{x + 9 + cw * (cc + 0.5):.2f}" cy="{yy + size * 0.62:.2f}" rx="{cw * 0.42:.2f}" ry="{size * 0.62:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.5"/>'
        yy += rh
    return o + "</g>"


def lentil_board(cx, cy, s=1.0):
    """the recall in Mira's Logbook: rows of pins, one lentil's zigzag path"""
    o = ""
    for r in range(4):
        for c in range(r + 1):
            o += f'<circle cx="{cx + (c - r / 2) * 5 * s:.2f}" cy="{cy + r * 4 * s:.2f}" r="{0.6 * s:.2f}" fill="{INK}"/>'
    pts = [(cx, cy - 3 * s), (cx - 2.5 * s, cy + 2 * s), (cx, cy + 6 * s), (cx + 2.5 * s, cy + 10 * s), (cx, cy + 14 * s)]
    o += f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    o += f'<circle cx="{cx:.2f}" cy="{cy + 14 * s:.2f}" r="{1.1 * s:.2f}" fill="#c9823f" stroke="{INK}" stroke-width="0.3"/>'
    return o


def logbook_open(x, y, w, h, inner=""):
    return (f'<rect x="{x - 1:.2f}" y="{y - 1:.2f}" width="{w + 2:.2f}" height="{h + 2:.2f}" rx="1" fill="{SUN}" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M{x + w / 2:.2f},{y:.2f} V{y + h:.2f}" stroke="{MIST}" stroke-width="0.3"/>' + inner)


def wheel_close(p, cx, bottom, w):
    return img_at(p, "cad-wheel.svg", cx, bottom, w)


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
p = pg.panel(0).alt("The roof terrace, afternoon. At the low table in the middle, far from the railing, Signora Rosa sets down a "
                    "small cardboard box of old clock-shop wheels, brass, of all sizes. Mira, Teo and Pia stand at the table; Signora "
                    "Ines stands beside them, within arm's reach. The railing is far behind; nobody is near it.")
terrace(p)
p.char("rosa", "talk", "r", x=16, base=TY + 30, h=80)
for who, pose, face, x, h in (("mira", "stand", "l", 46, 52), ("teo", "look", "l", 60, 54), ("pia", "stand", "l", 73, 46)):
    p.char(who, pose, face, x=x, base=TY + h * 0.36, h=h)
p.char("ines", "stand", "l", x=88, base=TY + 30, h=82)
table(p, 0, p.w, TY)
p.raw(box_of_wheels(22, TY + 2, 0.8))
p.caption("Signora Rosa brings Mira, Teo and Pia old clock-shop wheels.", w=52, x=2, y=2.5)
say(p, "rosa", "For your club!")

p = pg.panel(1).alt("Pia lifts a small square tin from the bottom of the box. On its lid, a dial of two number wheels, set to 0 0. "
                    "The lid is shut. A paper tag is tied to it. Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "l", x=86, base=TY + 30, h=82)
p.char("pia", "build", "r", x=22, base=TY + 22, h=62)
table(p, 0, p.w, TY)
p.raw(box_of_wheels(64, TY - 1, 0.9))
hx, hy = hand_at(22, TY + 22, 62, "build")
p.raw(tin(hx - 2, hy - 18, 22, with_tag=True))
p.caption("At the bottom: a locked tin. It won't open!", w=40, x=2, y=2.5)
say(p, "pia", "The lock has two number wheels.", avoid=[(hx - 3, hy - 32, hx + 44, hy)])

p = pg.panel(2).alt("Close-up: the paper tag tied to the tin. On it, below the old handwriting, four circles in a row: dark, light, "
                    "dark, dark. Coil the snail sits on the tin's lid, antennae in a question mark. Signora Rosa shrugs; Signora "
                    "Ines stands beside her.")
p.tint("#fbf7ec")
p.raw(tin(3, 48, 46, with_tag=False))
p.raw(f'<path d="M49,56 Q53,60 54,63" fill="none" stroke="{STRINGC}" stroke-width="0.5"/>' + paper_tag(49, 54, 38, 17, 3.6, rot=4))
p.coil("question", x=24, base=48.3, h=9, face="r")
p.char("rosa", "talk", "l", x=64, base=p.h + 30, h=84)
p.char("ines", "stand", "l", x=86, base=p.h + 34, h=80)
p.caption("The tag says: “The number is what the wheels say.”", w=60, x=2, y=2.5)
say(p, "rosa", "I never knew what the circles mean!", avoid=[(46, 62, 90, 86)])

p = pg.panel(3).alt("Teo reads the tag through the Looker; Mira, Pia and Signora Ines lean in at the table. The tin lies on the "
                    "table, its dial at 0 0. The caption is the Explorer's Question.")
terrace(p)
for who, pose, face, x, h in (("mira", "stand", "r", 12, 54), ("teo", "look", "r", 32, 58), ("pia", "think", "l", 54, 48)):
    p.char(who, pose, face, x=x, base=TY + h * 0.36, h=h)
p.char("ines", "talk", "l", x=80, base=TY + 30, h=84)
table(p, 0, p.w, TY)
p.raw(tin(30, TY + 4, 22))
p.caption("Four circles, not numbers.", w=48, x=2, y=2.5)
say(p, "teo", "Which wheels? The tag has no numbers!")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("At the table, Mira holds up her Logbook, open at a drawing of the lentil board: rows of pins and one lentil's "
                    "zigzag path, left or right at every pin. Teo and Pia look. Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "l", x=86, base=TY + 30, h=82)
p.char("teo", "look", "r", x=10, base=TY + 24, h=54)
p.char("pia", "stand", "r", x=24, base=TY + 22, h=46)
p.char("mira", "build", "l", x=50, base=TY + 24, h=60)
table(p, 0, p.w, TY)
hx, hy = hand_at(50, TY + 24, 60, "build")
p.raw(logbook_open(hx - 13, hy - 7, 26, 19, lentil_board(hx - 6.5, hy - 4, 0.9) + lentil_board(hx + 6.5, hy - 4, 0.9)))
p.caption("The lentil board! At each pin, a lentil went left or right.", w=60, x=2, y=2.5)
say(p, "mira", "Left or right! Two ways!", avoid=[(hx - 15, hy - 9, hx + 15, hy + 14)])

p = pg.panel(1).bg("humroom", pan=0.3, zoom=1.4).alt("The Hum Room. Signora Ines stands at the printer; on its bed lie flat "
                                                    "printed parts: a long base with steps and four round wheels. Mira, Teo and Pia "
                                                    "wait at the door, away from the printer.")
p.prop("prop-printer", 34, 62, 34)
p.raw("".join(f'<ellipse cx="{50 + k * 4.2:.2f}" cy="91.6" rx="1.8" ry="0.7" fill="#9fc4e0" stroke="{INK}" stroke-width="0.3"/>' for k in range(4))
      + f'<rect x="40" y="90.8" width="7" height="1.6" fill="#f3f1ea" stroke="{INK}" stroke-width="0.3"/>')
p.char("ines", "stand", "l", x=82, base=124, h=74)
for who, face, x, h in (("mira", "r", 8, 50), ("teo", "r", 18, 52), ("pia", "r", 27, 44)):
    p.char(who, "stand", face, x=x, base=126, h=h)
p.raw(f'<rect x="1" y="74" width="34" height="56" fill="none" stroke="{WOOD_D}" stroke-width="1.2"/>')
p.caption("Signora Ines prints a counter. It has four wheels.", w=50, x=2, y=2.5)

p = pg.panel(2).alt("Back at the low table. Close-up of one wheel in Pia's hand: round its edge, four cut marks 1, 0, 1, 0. Teo "
                    "points at the marks. The other three wheels lie in a pile on the table, marks turned away. Signora Ines stands "
                    "at the table.")
terrace(p)
p.char("ines", "stand", "l", x=90, base=TY + 30, h=82)
p.char("teo", "point", "r", x=48, base=TY + 24, h=52)
p.char("pia", "build", "l", x=70, base=TY + 22, h=58)
table(p, 0, p.w, TY)
hx, hy = hand_at(70, TY + 22, 58, "build")
wb = wheel_close(p, hx - 4, hy + 4, 14)
z = img_at(p, "cad-wheel-top.svg", 24, 58, 38)
p.raw(f'<circle cx="{z[0] + z[2] / 2:.2f}" cy="{z[1] + z[3] / 2:.2f}" r="{z[2] / 2 + 1.5:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>'
      f'<line x1="{z[0] + z[2] * 0.85:.2f}" y1="{z[1] + z[3] * 0.85:.2f}" x2="{wb[0] + 2:.2f}" y2="{wb[1] + 2:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>')
for k in range(3):
    p.raw(f'<ellipse cx="{12 + k * 2:.2f}" cy="{TY + 5 - k * 1.6:.2f}" rx="7" ry="2.2" fill="#9fc4e0" stroke="{INK}" stroke-width="0.45"/>')
say(p, "pia", "Each wheel only says 0 or 1.", avoid=[R(wb)[0], R(z)[0]])
say(p, "teo", "How can 0 and 1 count?", avoid=[R(wb)[0], R(z)[0]])

p = pg.panel(3).alt("Mira lays the tag beside her Logbook and draws four boxes under the four circles. Signora Ines points at a "
                    "dark circle, then a light one. Coil sits at the edge of the table.")
terrace(p)
p.char("ines", "ask", "l", x=78, base=TY + 30, h=84)
p.char("mira", "write", "r", x=24, base=TY + 22, h=60)
table(p, 0, p.w, TY)
p.raw(paper_tag(34, TY + 3, 26, 9, 2.2))
p.raw(logbook_open(36, TY + 14, 28, 14, "".join(f'<rect x="{39 + i * 6:.2f}" y="{TY + 18:.2f}" width="4.6" height="5" fill="none" stroke="{INK}" stroke-width="0.35"/>' for i in range(4))))
p.coil("idle", x=6, base=TY + 3.2, h=6, face="r")
p.raw(tin(4, TY + 12, 22, with_tag=False))
p.caption("Signora Ines: a dark circle is 1, a light one is 0.", w=44, x=2, y=2.5)
say(p, "mira", "The tag says 1 0 1 1.")
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=178, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("The counter stands built on the low table: the crank at the left, wheels 1 and 2 in front, wheels 3 and 4 "
                    "higher behind them, every wheel at 0. Pia's hand reaches for the knob; Teo holds his fist out with the "
                    "'1 turn' card (one curved arrow) and her hand stops. Signora Ines smiles at the table.")
H = p.h
terrace(p)
p.char("ines", "stand", "l", x=88, base=H - 2, h=58)
p.char("pia", "build", "l", x=76, base=H - 6, h=42)
table(p, 40, 89, H - 22)
cb9 = counter_img(p, 64, H - 19, 26)
p.char("teo", "point", "r", x=34, base=H + 2, h=74)
hx, hy = hand_at(34, H + 2, 74, "point-r")
p.raw(card_held(hx - 2, hy - 8, 16, "1"))
p.caption("Teo: “My guess: after 1 turn. One crank turns them all at once.”", w=54, x=2, y=2.5)
say_all(p, [("teo", "Wait! Guess first!"), ("teo", "When will wheel 4 first show 1?")], avoid=[R(cb9)[0], (hx - 2, hy - 8, hx + 14, hy + 2)])

p = pg.panel(1).alt("Mira holds up the '4 turns' card (four curved arrows) and counts the four wheels of the counter with her "
                    "pencil. Signora Ines stands behind her.")
terrace(p)
p.char("ines", "stand", "r", x=12, base=H - 4, h=56)
table(p, 0, 50, H - 22)
cb10 = counter_img(p, 26, H - 19, 30)
p.char("mira", "point", "l", x=66, base=H + 2, h=58)
hx, hy = hand_at(66, H + 2, 58, "point-l")
p.raw(card_held(hx - 6, hy - 22, 22, "4"))
say_all(p, [("mira", "My guess: after 4 turns."), ("mira", "Because there are 4 wheels.")], avoid=[(hx - 7, hy - 23, hx + 17, hy - 8), R(cb10)[0]])

p = pg.panel(2).alt("Pia holds up the '8 turns' card (eight curved arrows in two rows) and points at wheel 4, on the highest step "
                    "at the back of the counter. Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "l", x=88, base=H + 4, h=54)
table(p, 0, 72, H - 22)
cb = counter_img(p, 26, H - 19, 34)
p.char("pia", "point", "l", x=62, base=H + 2, h=58)
hx, hy = hand_at(62, H + 2, 58, "point-l")
p.raw(card_held(hx + 4, hy - 30, 20, "8"))
p.caption("Wheel 4 sits on the highest step, at the back.", w=40, x=2, y=2.5)
say(p, "pia", "My guess: after 8 turns.", avoid=[(hx + 3, hy - 31, hx + 25, hy - 17)])

p = pg.panel(3).alt("Teo turns to the reader, fist out. Behind him Mira and Pia hold up their cards; Signora Ines stands at the "
                    "table. The counter stands at rest behind the cards.")
terrace(p)
p.char("ines", "stand", "r", x=38, base=H - 20, h=50)
table(p, 24, 74, H - 32)
counter_img(p, 52, H - 30, 22)
p.char("mira", "point", "r", x=10, base=H - 16, h=40)
hx, hy = hand_at(10, H - 16, 40, "point-r")
p.raw(card_held(hx - 4, hy - 12, 14, "4"))
p.char("pia", "point", "l", x=82, base=H - 16, h=38)
hx, hy = hand_at(82, H - 16, 38, "point-l")
p.raw(card_held(hx - 10, hy - 12, 14, "8"))
p.char("teo", "point", "r", x=50, base=H + 10, h=56)
say_all(p, [("ines", "What do you think will happen?"), ("teo", "Your turn. Guess first!")])
pg.save(F("comic-3.svg"))
STORY.append(pg)


# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=186, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The low table on the roof terrace; Signora Ines stands at the table. Pia turns the knob, one hand flat on the "
                    "base. In a close-up circle beside it, wheel 4 shows 1 at the arrow on its pin. Mira jumps up, her '4 turns' card "
                    "high. Teo counts on his fingers: 4.")
H = p.h
terrace(p)
p.char("pia", "build", "r", x=14, base=H - 12, h=44)
p.char("teo", "think", "l", x=52, base=H - 14, h=38)
p.char("mira", "cheer", "l", x=70, base=H - 10, h=44)
p.char("ines", "stand", "l", x=88, base=H + 2, h=62)
table(p, 0, p.w, H - 30)
counter_img(p, 30, H - 27, 26)
z = img_at(p, "cad-w4-one.svg", 40, 52, 24)
p.raw(f'<line x1="{z[0] + 4:.2f}" y1="{z[1] + z[3] - 3:.2f}" x2="24" y2="{H - 38:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>')
hx, hy = hand_at(70, H - 10, 44, "talk-l")
p.raw(card_held(hx + 2, hy - 26, 14, "4"))
p.caption("After 4 turns…", w=26, x=2, y=2.5)
say(p, "mira", "Wheel 4 shows 1! I was right!", avoid=[R(z)[0], (hx + 1, hy - 27, hx + 17, hy - 17)])

p = pg.panel(1).alt("Teo looks through the Looker at Mira's table: in the turn 0 row, wheel 3 has a 1 written in it (0 1 0 0). "
                    "Pia's hand is off the knob. Mira stops mid-cheer. Signora Ines stands at the table.")


def panel14(p, tx, px, mx, ix, sx):
    p.layers, p.chars, p.bubbles, p.captions, p.fxs = [], [], [], [], []
    terrace(p)
    p.char("ines", "stand", "r" if ix < 45 else "l", x=ix, base=H + 2, h=50)
    p.char("teo", "look", "r" if tx < sx else "l", x=tx, base=H + 8, h=58)
    p.char("pia", "think", "l" if px > tx else "r", x=px, base=H - 10, h=40)
    p.char("mira", "surprised", "l" if mx > tx else "r", x=mx, base=H - 10, h=40)
    table(p, 0, p.w, H - 30)
    p.raw(sheet(sx, H - 27, [(0, "0 1 0 0"), (1, "0 1 0 1")], w=40, rings=[(0, 1)]))
    return say_all(p, [("teo", "Look at turn 0."), ("teo", "Wheel 3 already showed 1!"), ("pia", "Oops. Not a fair start.")],
                   avoid=[(sx, H - 28, sx + 40, H - 8)], try_only=True)


for lay in ((24, 44, 8, 92, 48), (26, 46, 10, 92, 50), (20, 34, 8, 90, 50), (18, 32, 6, 90, 52), (22, 36, 10, 88, 50), (40, 75, 87, 8, 46), (20, 62, 76, 88, 34), (60, 16, 30, 88, 6), (50, 16, 30, 88, 4), (30, 66, 80, 8, 44), (36, 18, 70, 88, 44)):
    if panel14(p, *lay):
        print("  panel 14 layout", lay)
        break
else:
    raise SystemExit("panel 14: no layout")

p = pg.panel(2).alt("Three small pictures in a row: wheels lifted off, wheel 4 first, and set back with 0 at the arrow on each pin; "
                    "the counter at 0 0 0 0; the table filling turn by turn, wheel 4's column 0 0 0 0 0 0 0 0 and a 1 at turn 8, "
                    "ringed. Pia points at the 1. Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "l", x=88, base=H + 4, h=56)
p.char("pia", "cheer", "r", x=40, base=H - 22, h=48)
table(p, 0, p.w, H - 34)
counter_img(p, 6, H - 31, 22)
rows = [("0", "0"), ("1", "0"), ("…", "…"), ("7", "0"), ("8", "1")]
rh = 4.6 * 1.25
CX = 64.0
Y0 = H - 60
o = f'<rect x="{CX:.2f}" y="{Y0 - 1:.2f}" width="22" height="{rh * len(rows) + 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
for i, (t, v) in enumerate(rows):
    yy = Y0 + i * rh
    o += T(CX + 5, yy + 4.6, t, size=4.6, colour=MIST) + T(CX + 15, yy + 4.6, v if v == "…" else ART("digit_" + v, v), size=4.6)
o += f'<ellipse cx="{CX + 15:.2f}" cy="{Y0 + 4 * rh + 2.9:.2f}" rx="3.4" ry="3.0" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
p.raw(o)
p.caption("All set to 0. Count again.", w=40, x=2, y=2.5)
say_all(p, [("pia", "Turn 8! Wheel 4 shows 1."), ("pia", "My guess was right!")], avoid=[(CX, Y0 - 1, CX + 22, Y0 + rh * len(rows) + 1)])

p = pg.panel(3).alt("Mira writes '4 turns' in her Logbook on the page 'Best Wrong Guesses', smiling. Teo points at the table: "
                    "rings at turns 2, 4 and 6 in wheel 2's column. Coil sits on the table edge, antennae up. Signora Ines stands at "
                    "the table.")
terrace(p)


def panel16(p, tx, mx, mb, sx):
    p.layers, p.chars, p.bubbles, p.captions, p.fxs = [], [], [], [], []
    terrace(p)
    p.char("ines", "stand", "r", x=7, base=H + 2, h=48)
    p.char("teo", "point", "r", x=tx, base=H - 12, h=54)
    p.char("mira", "write", "l", x=mx, base=H + mb, h=60)
    table(p, 0, p.w, H - 26)
    p.coil("surprised", x=sx - 4, base=H - 26, h=6, face="r")
    p.raw(sheet(sx, H - 29, [(2, "0 0 1 0"), (4, "0 1 0 0"), (6, "0 1 1 0")], w=40, rings=[(0, 2), (1, 2), (2, 2)], head=True))
    hx, hy = hand_at(mx, H + mb, 60, "write")
    p.raw(logbook(hx - 24, hy + 1, 24, 12, star=True, rot=-4) + T(hx - 11, hy + 10, ART("four_turns", "4 turns"), size=4.6, colour=CORAL))
    lb = (hx - 25, hy - 1, hx + 1, hy + 15)
    return say_all(p, [("teo", "Wheel 2 waits for two changes."), ("mira", "Each wheel is twice as slow."),
                       ("teo", "Not all together! Now I know why.")], avoid=[(sx, H - 30, sx + 40, H - 4), lb], try_only=True)


for lay in ((40, 84, -6, 2), (16, 80, -6, 22), (18, 76, -6, 24), (20, 74, -4, 26), (18, 76, -6, 44), (22, 72, -2, 2), (24, 60, -2, 56), (20, 74, -8, 30), (16, 78, -10, 36), (30, 70, -6, 2)):
    if panel16(p, *lay):
        print("  panel 16 layout", lay)
        break
else:
    raise SystemExit("panel 16: no layout")
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 12 ----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
p = pg.panel(0).alt("The low table. Mira holds the tag beside her table; her finger is on the row for turn 11, which reads 1 0 1 1. "
                    "Pia turns the knob with one hand flat on the base; the counter, seen from above, shows 1 0 1 1. Signora Rosa "
                    "and Signora Ines lean in.")
H = p.h
terrace(p)
p.char("mira", "point", "r", x=12, base=TY + 22, h=54)
p.char("pia", "build", "l", x=50, base=TY + 18, h=46)
p.char("rosa", "stand", "l", x=70, base=TY + 30, h=76)
p.char("ines", "stand", "l", x=88, base=TY + 30, h=80)
table(p, 0, p.w, TY)
img_at(p, "cad-1011.svg", 58, TY + 26, 24)
p.raw(sheet(18, TY + 3, [(10, "1 0 1 0"), (11, "1 0 1 1")], w=34, rings=[(1, 0), (1, 1), (1, 2), (1, 3)], head=False))
p.raw(paper_tag(20, TY - 9, 26, 9, 2.2))
p.caption("Dark, light, dark, dark is 1 0 1 1.", w=40, x=2, y=2.5)
say(p, "mira", "1 0 1 1 is turn 11!")

p = pg.panel(1).alt("Signora Rosa turns the tin's dial to 1 and 1. The lid springs open. Inside: a small brass key tag stamped with "
                    "a shop sign. Rosa's hand is at her mouth, delighted. Signora Ines stands beside her.")
terrace(p)
p.char("rosa", "cheer", "r", x=24, base=TY + 30, h=82)
p.char("ines", "stand", "l", x=84, base=TY + 30, h=80)
table(p, 0, p.w, TY)
p.raw(tin(44, TY - 8, 26, dial=("1", "1"), opened=True, with_tag=False, key=True))
p.fx("Click!", x=44, y=TY - 44)
p.caption("The dial at 11. Click!", w=34, x=2, y=2.5)
say(p, "rosa", "The key tag of my first shop!")

p = pg.panel(2).alt("Pia turns on, one turn at a time, one hand flat on the base; the counter has shown 1 1 1 1 and all four wheels "
                    "click back to 0 0 0 0. Teo writes 16 in the table, laughing. Signora Ines stands at the table.")
terrace(p)
p.char("pia", "build", "r", x=14, base=TY + 22, h=56)
p.char("teo", "write", "l", x=70, base=TY + 22, h=56)
p.char("ines", "stand", "l", x=88, base=TY + 30, h=82)
table(p, 0, p.w, TY)
cb19 = counter_img(p, 40, TY + 3, 30)
p.raw(sheet(50, TY + 5, [(15, "1 1 1 1"), (16, "0 0 0 0")], w=34, head=False))
p.fx("Click-click-click-click", x=44, y=TY - 40, size=5.6, rot=-4)
say_all(p, [("pia", "Turn 16: back to 0 0 0 0!")], avoid=[R(cb19)[0], (50, TY + 4, 84, TY + 18)])

p = pg.panel(3).alt("Packing up at the low table. The sun comes out; the railing's shadow, a row of thin stripes, slides across the "
                    "terrace floor towards the table. Coil sits in the shadow's path, antennae waiting. Teo points at the stripes "
                    "from beside the table; Signora Ines stands beside him. Nobody goes to the railing.")
terrace(p)
fl = rails(p)[1]
p.raw("".join(f'<path d="M{6 + i * 7:.2f},{fl + 2:.2f} L{-6 + i * 7 + 18:.2f},{p.h:.2f}" stroke="#b9b1a0" stroke-width="2.2" stroke-opacity="0.7"/>' for i in range(10)))
p.coil("wait", x=34, base=p.h - 10, h=7, face="r")
p.char("teo", "point", "l", x=70, base=TY + 26, h=56)
p.char("ines", "stand", "l", x=88, base=TY + 30, h=80)
table(p, 58, p.w, TY + 8)
p.caption("The railing's shadow moves across the floor.", w=40, x=2, y=2.5)
say(p, "teo", "Could the sun be a clock too?")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The roof terrace, afternoon. On the low table in the middle, far from the railing, stands the printed "
                        "counter at the start, every wheel at 0: the base with its four rising steps, four wheels and the crank with "
                        "its round knob. Beside it Signora Rosa's small old tin with a two-number dial, turned away, and a paper tag "
                        "tied to it: four circles, dark, light, dark, dark. Mira, Teo (the Looker round his neck) and Pia lean in; "
                        "Signora Rosa smiles behind the tin; Signora Ines stands at the table. Coil sits on the tin's lid, antennae "
                        "in a question mark. No reading anywhere.")
    terrace(p)
    for who, pose, face, x, h in (("mira", "think", "r", 14, 62), ("rosa", "stand", "l", 134, 76), ("teo", "look", "l", 150, 62),
                                  ("pia", "build", "l", 165, 54), ("ines", "stand", "l", 180, 84)):
        p.char(who, pose, face, x=x, base=100 + h * 0.34, h=h)
    table(p, 24, 150, 100)
    p.raw(tin(28, 88, 22, dial=("", ""), with_tag=True))
    p.coil("question", x=38, base=88.2, h=8, face="r")
    counter_img(p, 100, 103, 74)
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def four_circles(cx, cy, states, r=2.4, gap=6.0):
    return "".join(f'<circle cx="{cx + (i - 1.5) * gap:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{DARKC if s else "#ffffff"}" stroke="{INK}" stroke-width="0.45"/>'
                   for i, s in enumerate(states))


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 34 is marked; Pia holds her pencil at "
                                                        "circle 35, where four small circles are drawn; the dotted trail to circle 36 "
                                                        "is half coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(four_circles(38, 18, (0, 0, 0, 0), r=1.2, gap=3.0))
    p.coil("trail", x=46, base=24, h=5)
    p.char("pia", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + four_circles(15, 13, (1, 0, 1, 0), r=2.2, gap=5.4) + T(15, 23.5, "10", size=TXT) + T(4, 5.0, "35", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "36", size=TXT))
    t = ("Worked example for circle 35: a dashed circle with four small circles drawn in it, dark, light, dark, light, and 10 "
         "under them; the trail to circle 36 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 16" width="40mm" height="16mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    hand = (f'<rect x="14" y="8" width="12" height="7" rx="2.4" fill="{SKIN}"/>'
            + "".join(f'<rect x="{14.4 + i * 2.9:.2f}" y="{(1.5 if up else 5.5):.2f}" width="2.4" height="{(7 if up else 3):.2f}" rx="1.1" fill="{SKIN}"/>' for i, up in enumerate((1, 0, 1, 1)))
            + f'<path d="M14,11 l-3,-3" stroke-width="1.6"/><path d="M14,11 l-3,-3" stroke="{SKIN}" stroke-width="0.9"/>')
    tile("life-fingers.svg", hand, "A hand with some fingers up and some down.")
    tile("life-photo.svg", f'<rect x="13" y="1" width="9" height="14" rx="1.5" fill="#ffffff"/><rect x="14.2" y="2.6" width="6.6" height="9" fill="#cfe3f2"/>'
         f'<path d="M14.6,10.6 l2,-3 l1.6,2 l1.2,-1.4 l1.4,2.4" fill="none" stroke-width="0.4"/>'
         + "".join(f'<rect x="{24 + (k % 4) * 3:.2f}" y="{3 + (k // 4) * 3:.2f}" width="2" height="2" fill="{INK if (k * 7) % 3 else "#ffffff"}" stroke-width="0.3"/>' for k in range(12)),
         "A phone showing a photo, and a small grid of dark and light squares.")
    tile("life-odometer.svg", f'<rect x="8" y="4" width="24" height="9" rx="1.2" fill="#2f3b44"/>'
         + "".join(f'<rect x="{9.4 + i * 5.6:.2f}" y="5.2" width="4.6" height="6.6" rx="0.6" fill="#ffffff" stroke-width="0.3"/>' for i in range(4)),
         "A car's distance counter: a row of number wheels in a dark window.")
    tile("life-clock.svg", f'<circle cx="20" cy="8" r="6.6" fill="#ffffff"/>' + "".join(f'<path d="M{20 + 5.4 * math.cos(a * math.pi / 6):.2f},{8 + 5.4 * math.sin(a * math.pi / 6):.2f} l{0.9 * math.cos(a * math.pi / 6):.2f},{0.9 * math.sin(a * math.pi / 6):.2f}" stroke-width="0.4"/>' for a in range(12))
         + f'<path d="M20,8 v-4.4 M20,8 l3,1.6" stroke-width="0.7"/>', "A clock face with its minute hand and hour hand.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-9-12"], ART("facts_ages", "ages 9–12"), 3, 1),
             (["icon-difficulty-2"], ART("facts_difficulty", "difficulty 2"), 50, 1),
             (["icon-clock"], ART("facts_time", "55 min"), 100, 1),
             (["icon-print-hours"], ART("facts_print", "print about 1.6 h, about 51 g (model estimates)"), 3, 9),
             ([], ART("facts_home", "from home: a pencil and paper"), 112, 9),
             (["arc-6"], ART("facts_place", "builds on: Adventures 33 and 34 (secret wheel, lentil board); recap on page 5"), 3, 17),
             (["icon-warning"], ART("facts_grownup", "grown-up: start with the Grown-up check"), 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: colour the wheels (activity D)
def activity():
    """line art: the low table on the roof terrace, far from the railing, Signora Ines at the table, Coil on the tin; three
    rows of four empty circles labelled 5, 9 and 12, each circle labelled with its wheel; the key upside down in a corner"""
    w, h = 118.0, 50.0
    o = [f'<rect x="0.3" y="0.3" width="{w - 0.6}" height="{h - 0.6}" rx="1.5" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>']
    o.append(f'<path d="M2,12 H34 M2,15 H34" stroke="{INK}" stroke-width="0.4"/>' + "".join(f'<path d="M{4 + i * 6},12 V15" stroke="{INK}" stroke-width="0.3"/>' for i in range(6)))
    o.append(f'<rect x="4" y="30" width="30" height="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/><path d="M7,32.6 V44 M31,32.6 V44" stroke="{INK}" stroke-width="0.45"/>')
    o.append(tin(12, 23, 12, dial=("", ""), with_tag=False).replace(TINC, "#ffffff").replace(TINC_D, "#ffffff"))
    x0 = 50.0
    o.append(T(x0 + 1, 6.2, ART("act_wheel", "wheel"), size=3.9, weight=700, anchor="end"))
    for i, lab in enumerate(("4", "3", "2", "1")):
        o.append(T(x0 + 10 + i * 15, 6.2, lab, size=4.6, weight=800))
    for r, n in enumerate((5, 9, 12)):
        y = 14.0 + r * 12.0
        o.append(T(x0 - 4, y + 1.6, str(n), size=4.6))
        for i in range(4):
            o.append(f'<circle cx="{x0 + 10 + i * 15:.2f}" cy="{y:.2f}" r="4.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<g transform="rotate(180 {w - 34:.2f} {h - 4:.2f})">' + T(w - 34, h - 2.6, ART("act_key", "5 = 0101 · 9 = 1001 · 12 = 1100"), size=3.9, weight=600, colour=MIST) + "</g>")
    body = "".join(o)
    import activities as A  # noqa: F401  (the page-14 activity tools; this one is drawn here)
    t = ("Colour the wheels: line art of the low table on the roof terrace with the tin on it; three rows of four empty circles, "
         "labelled 5, 9 and 12 at the left and wheel 4, wheel 3, wheel 2, wheel 1 at the top; a small answer key upside down "
         "in the corner.")
    open(F("activity.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                       f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"mira": "measures", "teo": "notices", "pia": "builds", "coil": "the snail",
                                               "ines": "workshop keeper", "rosa": "neighbour"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="LO-2")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
