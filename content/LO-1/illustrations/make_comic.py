#!/usr/bin/env python3
"""LO-1 comic script (14-page booklet: tools/booklet_format.py LO-1; guide design/COMIC_HOWTO.md; bubble helpers from
content/PL-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 activity (M: the secret
path). The wheel is the CAD render of make_comic_figs.py, always at the start (the two dots together).

Held on every panel (script.md): on the roof terrace the children work at the low table or kneel by the bench, far from
the railing; Signora Ines stands or sits at the table within arm's reach in every roof panel. The railing is chest-high
with a fine mesh; only Coil sits near it. No printer in any roof scene. Signora Rosa's jar of lentils stays closed, in
her hands; her teapot stays on her own tray, never steaming, never on the children's table. Before page 11 no picture
shows a read word: papers show only coded words (SLD, KHOOR IURP WKH URRI, WHD DW IRXU) or blank lines. Words drawn in
the art go through comic.l10n_art (ART).

Run: .venv/bin/python content/LO-1/illustrations/make_comic.py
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


def cam(p, s, ax=None, ay=None, dx=0.0, dy=0.0):
    """fix-r9-LO-1-d (judge D r2): a closer camera. Everything drawn so far in the panel (scene, characters, props,
    sound words) is scaled by s about (ax, ay) (default: the panel's bottom centre) and shifted by dx, so the empty sky
    above the railing is cropped and the figures fill the panel. Face and mouth data move with it, so bubbles placed
    afterwards (say / sa / caption) still find the faces. Call once per panel, after the scene and before the words."""
    ax = p.w / 2 if ax is None else ax
    ay = p.h if ay is None else ay
    M = lambda x, y: (ax + s * (x - ax) + dx, ay + s * (y - ay) + dy)
    tx, ty = ax * (1 - s) + dx, ay * (1 - s) + dy
    out = []
    for ly in p.layers:
        if ly[0] == "use":
            _, sid, x, y, w, h = ly
            X, Y = M(x, y)
            out.append(("use", sid, X, Y, w * s, h * s))
        else:
            out.append(("raw", f'<g transform="matrix({s:.4f},0,0,{s:.4f},{tx:.3f},{ty:.3f})">{ly[1]}</g>'))
    p.layers = out
    for c in p.chars:
        c["mouth"] = M(*c["mouth"])
        c["faces"] = [(*M(fx, fy), fr * s) for fx, fy, fr in c["faces"]]
        c["face"] = c["faces"][0]
    p.fxs = [(t, *M(x, y), size, rot, col) for t, x, y, size, rot, col in p.fxs]
    p._cam = M
    return M


def camr(p, r):
    """a rect (x0, y0, x1, y1) drawn before cam(p, ...) in the panel's final coordinates"""
    M = getattr(p, "_cam", None)
    if not M:
        return r
    a, b = M(r[0], r[1])
    c, d = M(r[2], r[3])
    return (a, b, c, d)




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
    o = [f'<rect x="0" y="{floor:.2f}" width="{w:.2f}" height="{h - floor + 40:.2f}" fill="{FLOOR}"/>']   # +40: below the frame for cam()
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
        o += (f'<rect x="{x0 + 3:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top + 40:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="{x1 - 6:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top + 40:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(o)


def gearmark(x, y, r=2.6):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.55:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>'
            f'<circle cx="{x:.2f}" cy="{y - r:.2f}" r="0.45" fill="{INK}"/>')


def note(x, y, w, h, lines, rot=0.0, wheel=True, size=4.6):
    """the folded bench note: coded words (>= 12.8 pt) and a small drawn wheel (two circles)"""
    o = f'<g transform="rotate({rot:.1f} {x + w / 2:.2f} {y + h / 2:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#fffdf4" stroke="{INK}" stroke-width="0.5"/>'
    n = len(lines)
    for i, ln in enumerate(lines):
        o += T(x + (w - (7 if wheel else 0)) / 2, y + 2.2 + size * 1.02 * (i + 1), ln, size=size)
    if wheel:
        o += gearmark(x + w - 4.2, y + h - 4.2, 2.4)
    return o + "</g>"


def scrap(x, y, w, lines, rot=0.0, size=4.6):
    h = 2.0 + size * 1.15 * max(1, len(lines))
    o = f'<g transform="rotate({rot:.1f} {x + w / 2:.2f} {y + h / 2:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    for i, ln in enumerate(lines):
        o += T(x + w / 2, y + 1.0 + size * 1.08 * (i + 1), ln, size=size) if ln else f'<path d="M{x + 2:.2f},{y + 1.4 + size * 1.08 * (i + 1):.2f} h{w - 4:.2f}" stroke="#b7bec6" stroke-width="0.4"/>'
    return o + "</g>"


def wheel_img(p, cx, bottom, w, top=False):
    return img_at(p, "cad-wheel-top.svg" if top else "cad-wheel.svg", cx, bottom, w)


def card_held(x, y, w, kind):
    """a guess card held up: the same symbols as the page-6 cards (make_figs.card_art), no words"""
    import make_figs as M
    h = w * 0.62
    s = w / 56.0 * 1.15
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


def gears_thought(cx, cy):
    """the recall (MC-1): two meshing gears, a dot on one tooth, a curved arrow once round back to the dot"""
    o = gear(cx - 7, cy, 7.5, 10) + gear(cx + 6.6, cy + 1, 6.0, 8, rot=11, fill="#f2e3bf")
    o += f'<circle cx="{cx - 7:.2f}" cy="{cy - 7.2:.2f}" r="1.1" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
    r = 10.5
    pts = [(cx - 7 + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-80, 250, 6)]
    o += f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    o += f'<path d="M{x2 + ux * 1.6:.2f},{y2 + uy * 1.6:.2f} L{x2 - uy * 1.1:.2f},{y2 + ux * 1.1:.2f} L{x2 + uy * 1.1:.2f},{y2 - ux * 1.1:.2f} Z" fill="{CORAL}"/>'
    return o


def click_marks(x, y):
    return "".join(f'<path d="M{x + dx:.2f},{y + dy:.2f} l{lx:.2f},{ly:.2f}" stroke="{CORAL}" stroke-width="0.6" stroke-linecap="round"/>'
                   for dx, dy, lx, ly in ((0, 0, -2.4, -1.6), (1.2, -1.6, -0.4, -2.6), (2.8, -0.6, 1.8, -1.8)))


def tray(x, y, s=1.0):
    """Signora Rosa's tray: a teapot (no steam, lid on) and two cups"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-11" y="0" width="22" height="2" rx="0.8" fill="#b0855a" stroke="{INK}" stroke-width="0.4"/>'
            f'<ellipse cx="-2" cy="-4.2" rx="5.2" ry="4.2" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M3,-5 q3.8,-1 4.4,-4" fill="none" stroke="{INK}" stroke-width="0.9"/><path d="M-7,-6 q-2.6,1.6 0,3.6" fill="none" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="-4" y="-9.4" width="4" height="1.4" rx="0.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
            f'<rect x="5.2" y="-3" width="3.4" height="3" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="-10.6" y="-3" width="3.4" height="3" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/></g>')


def jar(x, y, s=1.0):
    """the closed plastic jar of dried lentils, the lid on"""
    dots = "".join(f'<circle cx="{-3.6 + (k % 5) * 1.8:.2f}" cy="{-1.2 - (k // 5) * 1.6:.2f}" r="0.55" fill="#c9823f"/>' for k in range(20))
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-5" y="-9" width="10" height="9" rx="1.6" fill="#e8f3f8" stroke="{INK}" stroke-width="0.45"/>'
            + dots + f'<rect x="-5.4" y="-11" width="10.8" height="2.4" rx="0.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/></g>')


def pegboard(x, y, w=24.0, h=12.0):
    """a small board with rows of wooden pegs (the next puzzle)"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.45"/>'
    for r in range(4):
        for c in range(6 - (r % 2)):
            o += f'<circle cx="{x + 2.6 + c * 3.8 + (1.9 if r % 2 else 0):.2f}" cy="{y + 2.0 + r * 2.7:.2f}" r="0.7" fill="{WOOD_D2}"/>'
    return o


def paper_wheel(x, y, r=4.4):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.62:.2f}" fill="#f2e3bf" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.6" fill="{INK}"/>')


def chair(x, base, h=24.0):
    return (f'<rect x="{x - 8:.2f}" y="{base - h * 0.45:.2f}" width="16" height="2.4" fill="{WOOD}" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x - 8:.2f}" y="{base - h:.2f}" width="2.4" height="{h:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x + 5.6:.2f}" y="{base - h * 0.45:.2f}" width="2.4" height="{h * 0.45:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')


def contrast_wheel(cx, cy, R):
    """panel 15: the wheel drawn flat (outer ring, inner disc), the letter P on the inner disc, an arrow 3 clicks the star
    way to S, and an arrow 3 clicks the ring way back to P"""
    o = (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R:.2f}" fill="#f3f1ea" stroke="{INK}" stroke-width="0.6"/>'
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R * 0.74:.2f}" fill="#9fc4e0" stroke="{INK}" stroke-width="0.5"/>'
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{R * 0.3:.2f}" fill="#f6e7c4" stroke="{INK}" stroke-width="0.5"/>')
    step = 360 / 26
    a_p = 200.0
    rr = R * 0.6
    for k in range(-1, 6):
        a = math.radians(a_p + k * step)
        o += f'<circle cx="{cx + rr * math.cos(a):.2f}" cy="{cy - rr * math.sin(a):.2f}" r="0.5" fill="{INK}"/>'
    pa = math.radians(a_p)
    o += T(cx + rr * math.cos(pa), cy - rr * math.sin(pa) + 1.6, "P", size=4.8)
    sa_ = math.radians(a_p + 3 * step * -1)
    o += T(cx + R * 0.87 * math.cos(sa_), cy - R * 0.87 * math.sin(sa_) + 1.6, "S", size=4.8)

    def arc(r, a0, a1, col):
        pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 24)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / 24))) for i in range(25)]
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        return (f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="{col}" stroke-width="1.1"/>'
                f'<path d="M{x2 + ux * 2.4:.2f},{y2 + uy * 2.4:.2f} L{x2 - uy * 1.6:.2f},{y2 + ux * 1.6:.2f} L{x2 + uy * 1.6:.2f},{y2 - ux * 1.6:.2f} Z" fill="{col}" stroke="{INK}" stroke-width="0.25"/>')
    o += arc(R * 0.78, a_p - 2, a_p - 3 * step + 4, SUN)
    o += arc(R * 0.46, a_p - 3 * step + 2, a_p - 4, SKY)
    return o


def past_z(x, y):
    """the inset: X Y Z, then A B C, an arrow round past Z"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="40" height="13" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    for i, ch in enumerate("XYZABC"):
        o += T(x + 4.2 + i * 6.3, y + 10.4, ch, size=4.8, colour=(CORAL if ch == "A" else INK))
    o += f'<path d="M{x + 17.0:.2f},{y + 3.6:.2f} q3.2,-3.4 6.4,0" fill="none" stroke="{CORAL}" stroke-width="0.6"/><path d="M{x + 23.4:.2f},{y + 3.6:.2f} l-1.6,-0.4 l0.6,-1.4 Z" fill="{CORAL}"/>'
    return o


TY = 100.0


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
p = pg.panel(0).alt("The roof terrace, afternoon. Pia kneels by the low wooden bench, on the side away from the railing, and holds up "
                    "the folded note she found under it: its front shows KHOOR IURP WKH URRI and a small drawn wheel. Signora Ines "
                    "sits at the low table next to the bench, within arm's reach. Coil the snail sits on the top of the railing, far "
                    "from the children, antennae in a question mark. Nobody else is near the railing.")
terrace(p)
bench(p, 2, 50, 106)
p.char("ines", "stand", "l", x=62, base=128, h=84)
table(p, 58, p.w, 108)
p.char("pia", "build", "r", x=18, base=134, h=60)
hx, hy = 31.0, 100.0
hx, hy = 34.0, 106.0
p.raw(note(hx - 2, hy - 15, 35, 15, ART("note_front", "KHOOR IURP|WKH URRI").split("|")[:2], rot=-6))
p.coil("question", x=70, base=rails(p)[0] + 0.3, h=7, face="l")
cam(p, 1.22, dx=5)
p.caption("Pia holds up the bench note.", w=40, x=2, y=2.5)
say(p, "pia", "Strange letters! And a little wheel.", avoid=[camr(p, (hx - 2, hy - 18, hx + 32, hy + 2))])

p = pg.panel(1).alt("At the low table, Teo holds the note upside down and looks at it through the Looker. Pia stands beside him. "
                    "Signora Ines stands at the table, within arm's reach.")
terrace(p)
p.char("ines", "stand", "l", x=68, base=128, h=84)
p.char("pia", "stand", "r", x=16, base=128, h=48)
p.char("teo", "look", "r", x=40, base=128, h=56)
table(p, 0, p.w, TY + 8)
hx, hy = 50.0, 96.0
p.raw(f'<g transform="rotate(180 {hx + 13.5:.2f} {hy - 4:.2f})">' + note(hx - 2, hy - 11, 31, 14, ART("note_front", "KHOOR IURP|WKH URRI").split("|")[:2], size=4.6) + "</g>")
cam(p, 1.22, dx=-2)
p.caption("Teo turns it upside down.", w=34, x=2, y=2.5)
say(p, "teo", "No help.", avoid=[camr(p, (hx - 2, hy - 20, hx + 28, hy + 4))])

p = pg.panel(2).alt("Mira holds her open Logbook and frowns at the note on the table: she has turned it over, its back shows WHD DW "
                    "IRXU. Coil the snail sits on the note's corner, antennae in a question mark. Teo and Pia look at Coil. Signora "
                    "Ines stands at the table, within arm's reach.")
terrace(p)
p.char("ines", "stand", "r", x=16, base=122, h=80)
p.char("mira", "think", "l", x=38, base=TY + 18, h=56)
p.char("teo", "look", "l", x=58, base=TY + 22, h=56)
p.char("pia", "stand", "l", x=74, base=TY + 22, h=46)
table(p, 0, p.w, TY)
p.raw(logbook(22, TY - 14, 12, 9, rot=-8))
p.raw(note(44, TY + 6, 32, 15, ART("note_back", "WHD DW|IRXU").split("|")[:2], wheel=False))
p.coil("question", x=75, base=TY + 9, h=6, face="l")
cam(p, 1.15, dx=2)
p.caption("Mira turns the note over. Coil sits on it.", w=40, x=46, y=2.5)
say(p, "mira", "Somebody wants to tell us something.", 22, 28, w=40)
say(p, "mira", "But who? And when?", 62, 60, w=30)

p = pg.panel(3).alt("Signora Ines, at the table, taps the little drawn wheel on the note and smiles; the three children lean in. The "
                    "caption is the Explorer's Question.")
terrace(p)
for who, pose, face, x, h in (("mira", "stand", "r", 12, 54), ("teo", "look", "r", 29, 56), ("pia", "think", "l", 45, 48)):
    p.char(who, pose, face, x=x, base=TY + h * 0.36, h=h)
p.char("ines", "talk", "l", x=69, base=TY + 30, h=84)
table(p, 0, p.w, TY)
p.raw(note(27, TY + 6, 39, 15, ART("note_front", "KHOOR IURP|WKH URRI").split("|")[:2]))
cam(p, 1.15, dx=3)
say(p, "ines", "A code! I have a wheel for codes.")
p.caption("A wheel made this code. Which way do we turn to read it?", w=56, x=2, y=2.5)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Mira looks at the note on the table. Behind her, a thought picture: two meshing gears, one with a dot on a tooth, "
                    "a curved arrow once round back to the dot. Signora Ines stands at the table, within reach.")
terrace(p)
p.char("mira", "think", "l", x=48, base=TY + 22, h=62)
p.char("ines", "stand", "l", x=67, base=TY + 30, h=82)
table(p, 0, 70, TY)
p.raw(note(10, TY + 6, 32, 15, ART("note_front", "KHOOR IURP|WKH URRI").split("|")[:2], rot=3))
p.raw(thought(24, 52, 20, 15, gears_thought(24, 53), (40, 68)))
cam(p, 1.12, dx=2, dy=-4)
p.caption("A full turn brings a wheel back, tooth by tooth.", w=40, x=2, y=2.5)

p = pg.panel(1).alt("The low table on the roof terrace. Signora Ines sets down the printed wheel: the outer disc with A to Z round its "
                    "edge, the inner disc on it, the pin knob in the middle, the two raised dots together. Pia turns the inner disc by "
                    "its finger hole, one hand flat on the outer disc; small click marks at the edge. Only A next to A at the dots is "
                    "legible.")
terrace(p)
p.char("ines", "talk", "l", x=70, base=TY + 30, h=84)
p.char("pia", "build", "r", x=16, base=TY + 18, h=54)
table(p, 0, p.w, TY)
wb = wheel_img(p, 44, TY + 3, 44)
p.raw(click_marks(wb[0] + wb[2] * 0.86, wb[1] + wb[3] * 0.45))
p.fx("Click!", x=wb[0] + wb[2] * 0.62, y=wb[1] - 6)
cam(p, 1.15, dx=3)
p.caption("Signora Ines brings the printed wheel: two discs, A to Z.", w=46, x=2, y=2.5)
say(p, "pia", "26 clicks in one full turn!", avoid=[camr(p, (wb[0] - 2, wb[1] - 16, wb[0] + wb[2] + 8, wb[1] + wb[3]))])

p = pg.panel(2).alt("Pia turns the inner disc, the finger hole moving towards the raised star, and writes on a scrap of paper: PIA, "
                    "and under it SLD. The wheel is drawn small; its letters are not legible. Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "l", x=64, base=TY + 30, h=82)
p.char("pia", "write", "r", x=20, base=TY + 22, h=62)
table(p, 0, p.w, TY)
wb = wheel_img(p, 54, TY + 3, 30)
p.raw(scrap(30, TY + 6, 18, [ART("pia", "PIA"), ART("sld", "SLD")]))
cam(p, 1.22, dx=4, dy=-12)
say(p, "pia", "Key 3, star way. PIA is now SLD!", avoid=[camr(p, (wb[0] - 1, wb[1] - 1, wb[0] + wb[2] + 1, wb[1] + wb[3] + 1))])

p = pg.panel(3).alt("Mira holds the scrap with SLD; Pia has set the wheel back to the start, the two dots together, and slides it to "
                    "Mira. Teo stands with the Looker. Signora Ines stands at the table.")
terrace(p)
p.char("teo", "stand", "r", x=12, base=TY + 20, h=54)
p.char("mira", "think", "r", x=30, base=TY + 18, h=54)
p.char("pia", "point", "l", x=50, base=TY + 18, h=46)
p.char("ines", "stand", "l", x=68, base=TY + 30, h=82)
table(p, 0, p.w, TY)
wb = wheel_img(p, 64, TY + 3, 22)
p.raw(scrap(22, TY + 6, 18, [ART("sld", "SLD")], rot=-5))
cam(p, 1.15, dx=3, dy=-12)
p.caption("Teo, Mira and Pia look at SLD.", w=36, x=2, y=2.5)
say(p, "mira", "Now I must read it. Which way?")
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=178, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Mira's hand reaches for the wheel; Teo holds his fist out over it, the star card in his fist, and her hand "
                    "stops. Signora Ines smiles at the table. The wheel lies still at the start.")
H = p.h
terrace(p)
p.char("ines", "stand", "l", x=88, base=H - 2, h=58)
p.char("mira", "build", "l", x=66, base=H - 6, h=44)
table(p, 26, 89, H - 22)
wheel_img(p, 48, H - 20, 22)
p.char("teo", "point", "r", x=16, base=H + 6, h=62)
hx, hy = hand_at(16, H + 6, 62, "point-r")
p.raw(card_held(hx - 2, hy - 8, 16, "star"))
say(p, "teo", "Wait! Guess first! Nobody touch it.", 40, 20, w=40)
say(p, "teo", "My guess: star way. Same way as Pia!", 43, 58, w=28)

p = pg.panel(1).alt("Pia holds up the either-way card: a star and a ring with a two-way arrow. Signora Ines stands behind her.")
terrace(p)
p.char("ines", "stand", "r", x=14, base=H - 4, h=56)
p.char("pia", "point", "r", x=46, base=H + 2, h=58)
hx, hy = hand_at(46, H + 2, 58, "point-r")
p.raw(card_held(hx - 12, hy - 16, 26, "either"))
sa(p, "pia", "My guess: either way.", "r", 26, dy=-22, dx=-4)
say(p, "pia", "Is 3 clicks back like 3 clicks on?", avoid=[(hx - 13, hy - 17, hx + 15, hy + 1)])

p = pg.panel(2).alt("Mira holds up the ring-way card, a ring with a curved arrow, and grins at Teo; her Logbook is under her arm. "
                    "Signora Ines stands beside her.")
terrace(p)
p.char("ines", "stand", "l", x=86, base=H + 8, h=50)
p.char("mira", "point", "r", x=22, base=H + 2, h=58)
hx, hy = hand_at(22, H + 2, 58, "point-r")
p.raw(card_held(hx - 8, hy - 4, 22, "ring") + logbook(2, H - 34, 12, 9))
say(p, "mira", "My guess: ring way.", 46, 8, w=26)
say(p, "mira", "I always pick the opposite of Teo!", 56, 33, w=32)

p = pg.panel(3).alt("Teo turns to the reader, fist out. Behind him Pia and Mira hold up their cards; Signora Ines stands at the table. "
                    "The wheel lies still at the start, the two dots together; the scrap with SLD next to it.")
terrace(p)
p.char("ines", "stand", "r", x=38, base=H - 20, h=50)
table(p, 24, 74, H - 32)
wheel_img(p, 56, H - 31, 18)
p.raw(scrap(28, H - 30, 12, [ART("sld", "SLD")], size=4.6))
p.char("pia", "point", "r", x=10, base=H - 16, h=40)
hx, hy = hand_at(10, H - 16, 40, "point-r")
p.raw(card_held(hx - 4, hy - 12, 14, "either"))
p.char("mira", "point", "l", x=82, base=H - 16, h=42)
hx, hy = hand_at(82, H - 16, 42, "point-l")
p.raw(card_held(hx - 10, hy - 12, 14, "ring"))
p.char("teo", "point", "r", x=50, base=H + 10, h=56)
say(p, "teo", "Your turn. Guess first!")
pg.save(F("comic-3.svg"))
STORY.append(pg)


# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=186, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The low table on the roof terrace; Signora Ines stands at the table. Teo turns the inner disc the star way, one "
                    "hand flat on the outer disc. The scrap now reads SLD, and under it VOG. Pia holds her nose in a pretend sneeze.")
H = p.h
terrace(p)
p.char("teo", "build", "r", x=19, base=H - 12, h=50)
p.char("pia", "surprised", "l", x=50, base=H - 14, h=46)
p.char("ines", "stand", "l", x=71, base=H + 2, h=60)
table(p, 0, p.w, H - 30)
wb = wheel_img(p, 38, H - 27, 26)
p.raw(scrap(36, H - 22, 16, [ART("sld", "SLD"), ART("vog", "VOG")], rot=4))
p.fx("Click!", x=wb[0] - 2, y=wb[1] - 2)
cam(p, 1.12, dx=0, dy=-4)
say(p, "teo", "Star way again: VOG!")
say(p, "pia", "My name sounds like a sneeze!", low=-8)

p = pg.panel(1).alt("Mira has set the two dots together and turns the finger hole towards the ring, three click marks. The scrap: SLD, "
                    "VOG, and now PIA. Teo and Pia lean in; Signora Ines stands at the table.")
terrace(p)
p.char("ines", "stand", "r", x=40, base=H - 10, h=54)
p.char("mira", "build", "r", x=16, base=H - 12, h=52)
p.char("teo", "look", "l", x=59, base=H - 10, h=46)
p.char("pia", "cheer", "l", x=78, base=H - 14, h=44)
table(p, 0, p.w, H - 30)
wb = wheel_img(p, 38, H - 27, 26)
p.raw(click_marks(wb[0] + wb[2] * 0.4, wb[1] + wb[3] + 1.0))
p.raw(scrap(58, H - 26, 16, [ART("sld", "SLD"), ART("vog", "VOG"), ART("pia", "PIA")], rot=-3))
say(p, "mira", "Back to the dots. 3 clicks, ring way.", 32, 19, w=34)
say(p, "pia", "That's me!", 63, 13, w=22)

p = pg.panel(2).alt("A big drawing of the wheel, flat: the letter P on the inner disc; a yellow arrow 3 clicks the star way to S on "
                    "the outer ring, then a blue arrow 3 clicks the ring way back to P. A small inset: X, Y, Z, then A, B, C, an "
                    "arrow round past Z. Teo points at it.")
p.tint("#fbf7ec")
p.raw(contrast_wheel(32, 56, 24))
p.raw(past_z(4, H - 16))
p.char("teo", "point", "l", x=80, base=H + 2, h=50)
p.caption("3 clicks one way, 3 clicks back. Past Z comes A.", w=44, x=2, y=2.5)
say(p, "teo", "The ring way moves every letter back!")

p = pg.panel(3).alt("Mira writes in her Logbook, grinning, on a page with a star; Pia looks over her shoulder, a little embarrassed; "
                    "Teo laughs. Coil sits on the table edge, antennae up. Signora Ines stands at the table.")
terrace(p)
table(p, 0, p.w, 50, legs=False)
p.char("teo", "cheer", "r", x=10, base=52, h=34)
p.char("ines", "stand", "l", x=78, base=56, h=44)
p.coil("surprised", x=28, base=50, h=6, face="r")
p.char("pia", "think", "r", x=14, base=H + 8, h=50)
p.char("mira", "write", "l", x=70, base=H + 14, h=80)
hx, hy = hand_at(70, H + 14, 80, "write")
p.raw(logbook(hx - 14, hy - 2, 16, 11, star=True, rot=-4))
say(p, "mira", "I was right. But for a silly reason!", 46, 14, w=38)
say(p, "pia", "Write my either-way guess down too.", 40, 59, w=32)
say(p, "mira", "Yes. Every guess, right or wrong.", 42, 80, w=36)
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 12 ----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
p = pg.panel(0).alt("The low table. Pia has set the wheel at the start, then 3 clicks the ring way; Mira holds the rooftop note. Under "
                    "KHOOR IURP WKH URRI, Teo has written HELLO FROM THE ROOF; under WHD DW IRXU on the back, TEA AT FOUR. Signora "
                    "Ines stands at the table.")
H = p.h
terrace(p)
p.char("mira", "stand", "r", x=12, base=TY + 22, h=54)
p.char("teo", "write", "r", x=34, base=TY + 18, h=54)
p.char("pia", "build", "l", x=56, base=TY + 18, h=46)
p.char("ines", "stand", "l", x=70, base=TY + 30, h=82)
table(p, 0, p.w, TY)
wheel_img(p, 66, TY + 3, 22)
cam(p, 1.15, dx=2, dy=-8)
p.raw(note(2, TY - 2, 66, 25, [ART("note_front", "KHOOR IURP|WKH URRI").replace("|", " "), ART("hello", "HELLO FROM THE ROOF"),
                                ART("note_back", "WHD DW|IRXU").replace("|", " "), ART("tea", "TEA AT FOUR")], wheel=False, size=4.6))
p.caption("Ring way, 3 clicks: HELLO FROM THE ROOF. TEA AT FOUR.", w=50, x=2, y=2.5)
say(p, "teo", "Here, at four!")

p = pg.panel(1).alt("Four o'clock: a clock face over the roof door shows 4. The children sit at the low table by the bench, far from "
                    "the railing. Signora Rosa comes through the roof door holding a tray with a teapot (no steam) and cups, and a "
                    "paper wheel under her arm. Signora Ines stands to greet her.")
terrace(p, door=4, clock4=True)
p.char("rosa", "talk", "r", x=22, base=128, h=78)
hx, hy = hand_at(22, 128, 78, "build")
p.raw(tray(hx + 4, hy - 2, 0.9) + paper_wheel(hx - 12, hy + 4, 4.0))
p.char("ines", "stand", "l", x=48, base=124, h=80)
for who, face, x, h in (("mira", "l", 61, 44), ("teo", "l", 70, 46), ("pia", "l", 78, 40)):
    p.char(who, "stand", face, x=x, base=TY + 28, h=h)
table(p, 55, p.w, TY + 14)
p.caption("At four o'clock, Signora Rosa comes with tea.", w=40, x=46, y=2.5)
say(p, "rosa", "You read my note!")

p = pg.panel(2).alt("The three children at the table: Pia turns the wheel, Mira writes a short coded reply on a scrap (not legible), "
                    "Teo folds the key scrap. Signora Rosa sits in a chair beside the table with her paper wheel; her tray stands on "
                    "the floor by her chair. Signora Ines stands at the table.")
terrace(p)
p.raw(chair(71, 130, 26))
p.char("rosa", "stand", "l", x=71, base=124, h=66)
hx, hy = hand_at(71, 124, 66, "point-l")
p.raw(paper_wheel(hx + 2, hy, 4.0) + tray(66, 128, 0.7))
p.char("ines", "stand", "r", x=23, base=TY + 30, h=80)
for who, pose, face, x, h in (("pia", "build", "r", 34, 46), ("mira", "write", "r", 48, 50), ("teo", "build", "l", 62, 50)):
    p.char(who, pose, face, x=x, base=TY + 18, h=h)
table(p, 0, 64, TY)
wheel_img(p, 21, TY + 3, 20)
p.raw(scrap(42, TY + 5, 14, ["", ""], size=4.6) + scrap(56, TY + 6, 8, [""], rot=8, size=3.0))
cam(p, 1.08, dx=0, dy=-6)
p.caption("The club codes a reply with a new key.", w=40, x=2, y=2.5)
say(p, "mira", "We wrote back with key 7!")

p = pg.panel(3).alt("Signora Rosa sits by the bench and holds a closed plastic jar of dried lentils on her lap, the lid on; she keeps it. "
                    "She has set a small board with rows of wooden pegs on the bench. Pia is already sketching the board. Coil peers "
                    "at the closed jar from the bench, antennae waiting. The children and Signora Ines look on; no child touches the jar.")
terrace(p)
bench(p, 34, 72, 104, legs=16)
p.raw(pegboard(44, 92))
p.raw(chair(70, 132, 26))
p.char("rosa", "talk", "l", x=70, base=126, h=66)
hx, hy = hand_at(70, 126, 66, "build")
p.raw(jar(hx, hy + 4, 0.9))
p.coil("wait", x=62, base=104, h=6, face="r")
p.char("ines", "stand", "r", x=23, base=128, h=80)
p.char("pia", "write", "r", x=36, base=132, h=48)
p.raw(logbook(40, 110, 12, 9, rot=-6))
cam(p, 1.08, dx=0, dy=-6)
p.caption("Signora Rosa brings lentils and a board of pegs.", w=46, x=2, y=2.5)
say(p, "rosa", "Next time: where do lentils land? Guess first!")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The roof terrace, afternoon. On the low wooden bench lie the wheel (the outer disc with A to Z round its edge, "
                        "the inner disc on it, the round pin knob in the middle, the two raised dots together) and the folded note "
                        "showing KHOOR IURP WKH URRI and a small drawn wheel. Mira, Teo and Pia lean in at the low table next to the "
                        "bench; Signora Ines sits beside them. Coil sits on the bench's end, antennae in a question mark. The railing "
                        "is far behind; nobody is near it. No read word anywhere.")
    terrace(p)
    for who, pose, face, x, h in (("mira", "think", "r", 44, 62), ("teo", "look", "l", 126, 62), ("pia", "build", "l", 141, 54),
                                  ("ines", "stand", "l", 155, 84)):
        p.char(who, pose, face, x=x, base=100 + h * 0.34, h=h)
    bench(p, 54, 120, 100, legs=26)
    wheel_img(p, 74, 102, 38)
    p.raw(note(87, 84, 35, 15, ART("note_front", "KHOOR IURP|WKH URRI").split("|")[:2], rot=-5))
    p.coil("question", x=58, base=100.2, h=8, face="r")
    cam(p, 1.25, ax=100.0, dx=-9.0, dy=-10)     # fix-r9-LO-1-d: crop the empty sky, Ines inside the frame
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def two_circles(cx, cy, s=1.0, key="4"):
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    o += f'<circle cx="0" cy="0" r="7" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/><circle cx="0" cy="0" r="4.2" fill="#e6f0f8" stroke="{INK}" stroke-width="0.45"/>'
    o += f'<path d="M-5.6,3.6 A6.6,6.6 0 0 0 5.6,3.6" fill="none" stroke="{CORAL}" stroke-width="0.6"/><path d="M5.6,3.6 l-1.8,0.2 l1.0,-1.6 Z" fill="{CORAL}"/>'
    o += T(0, 1.7, key, size=TXT) if key else ""
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 32 is marked; Pia holds her pencil at "
                                                        "circle 33, where two circles, one inside the other, a turn arrow and a key "
                                                        "number are drawn; the dotted trail to circle 34 is half coloured. Coil, "
                                                        "last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(two_circles(38, 18, 0.8, key=""))
    p.coil("trail", x=46, base=24, h=5)
    p.char("pia", "point", "r", x=5, base=54, h=34)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + two_circles(15, 15, 1.4) + T(4, 5.0, "33", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "34", size=TXT))
    t = ("Worked example for circle 33: a dashed circle with two circles drawn in it, one inside the other, a curved turn arrow and "
         "the key 4; the trail to circle 34 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 16" width="40mm" height="16mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-caesar.svg", f'<rect x="9" y="2" width="22" height="12" rx="1" fill="#e8d9b8"/><rect x="11" y="4" width="18" height="8" fill="#c9b48a"/>'
         + T(16, 10.4, "A", size=4.6) + T(25, 10.4, "D", size=4.6) + f'<path d="M18.4,8.6 h3.6 m-1.2,-1.2 l1.2,1.2 l-1.2,1.2" fill="none" stroke="{INK}" stroke-width="0.5"/>',
         "A Roman wax tablet with A and an arrow to D written on it.")
    tile("life-lock.svg", f'<rect x="12" y="5" width="16" height="10" rx="1.6" fill="{SUN}"/><path d="M15,5 v-2.4 a5,4 0 0 1 10,0 V5" fill="none" stroke-width="1"/>'
         f'<circle cx="20" cy="10" r="3.6" fill="#ffffff"/>' + "".join(f'<path d="M{20 + 2.8 * math.cos(a * math.pi / 5):.2f},{10 + 2.8 * math.sin(a * math.pi / 5):.2f} l{0.6 * math.cos(a * math.pi / 5):.2f},{0.6 * math.sin(a * math.pi / 5):.2f}" stroke-width="0.35"/>' for a in range(10)),
         "A padlock with a number dial that clicks round.")
    tile("life-clock.svg", f'<circle cx="20" cy="8" r="6.6" fill="#ffffff"/>' + "".join(f'<path d="M{20 + 5.4 * math.cos(a * math.pi / 6):.2f},{8 + 5.4 * math.sin(a * math.pi / 6):.2f} l{0.9 * math.cos(a * math.pi / 6):.2f},{0.9 * math.sin(a * math.pi / 6):.2f}" stroke-width="0.4"/>' for a in range(12))
         + f'<path d="M20,8 v-4.4 M20,8 l3,1.6" stroke-width="0.7"/>', "A clock face with its hands.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], ART("facts_ages", "ages 6–8 and 9–12"), 3, 1),
             (["icon-difficulty-1"], ART("facts_difficulty", "difficulty 1"), 66, 1),
             (["icon-clock"], ART("facts_time", "30 min (6–8), 45 min (9–12)"), 108, 1),
             (["icon-print-hours"], ART("facts_print", "print about 1.6 h, about 52 g (model estimates)"), 3, 9),
             (["arc-6"], ART("facts_place", "a table indoors; builds on: Gear Teeth Count (MC-1): a full turn brings a wheel back"), 3, 17),
             (["icon-warning"], ART("facts_grownup", "grown-up: start with the Grown-up check"), 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: the secret path (activity M)
def activity():
    """fix-r9-LO-1-d (judge D r2, row 3): drawn here, not with tools/activities.maze (whose walls read open at A4 and
    whose answer key sat as a stray thumbnail): a lobby with a bank of post boxes (design/PAGE12_ROTATION.md row 42,
    script.md page 14); a closed-wall grid maze (9 x 5 cells of 8 mm, one path: tools/activities.maze_grid); Teo's
    letter enters by the gap in the left wall, the path leaves by the gap in the right wall straight into Signora
    Rosa's post box (yellow). WHEEL sits in order on the one path; decoy letters sit only in dead ends. The answer key:
    the solved maze, small and upside down, framed, in the top-left corner above the letter."""
    import html as _h
    import activities as A
    W_, H_ = 118.0, 50.0
    cols, rows, cell, seed = 9, 5, 8.0, 17
    srow, erow = 3, 1
    x0, y0 = 21.0, 2.5
    opened, sol = A.maze_grid(cols, rows, seed, (0, srow), (cols - 1, erow))
    o = []
    # the lobby: wall, skirting, tiled floor
    o.append(f'<rect x="0" y="0" width="{W_}" height="{H_}" fill="#f4efe4"/>'
             f'<rect x="0" y="{H_ - 4.5:.2f}" width="{W_}" height="4.5" fill="{FLOOR}"/>'
             f'<path d="M0,{H_ - 4.5:.2f} H{W_}" stroke="{INK}" stroke-width="0.5"/>'
             + "".join(f'<path d="M{x:.2f},{H_ - 4.5:.2f} l-1.6,4.5" stroke="{FLOOR_D}" stroke-width="0.35"/>' for x in range(6, 118, 8)))
    # maze: white floor of the corridors, then every closed wall
    gw, gh = cols * cell, rows * cell
    o.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{gw:.2f}" height="{gh:.2f}" fill="#ffffff"/>')
    o.append(A._maze_svg(cols, rows, opened, cell, x0, y0, "walls", 1.2, (0, srow), (cols - 1, erow)))
    word = "WHEEL"
    step = (len(sol) - 1) / (len(word) + 1)
    on = {sol[round(step * (k + 1))]: ch for k, ch in enumerate(word)}
    deg = {}
    for e in opened:
        for c in e:
            deg[c] = deg.get(c, 0) + 1
    dead = sorted(c for c in deg if deg[c] == 1 and c not in set(sol))
    for c, ch in zip(dead, "BVPNGTK"):
        on[c] = ch
    for (c, r), ch in on.items():
        o.append(A.t(x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell + 1.6, ch, 4.6, 700, "middle"))
    # Teo's letter at the entrance, an arrow into the gap
    sy, ey = y0 + (srow + 0.5) * cell, y0 + (erow + 0.5) * cell
    lx, s_ = 9.5, 10.0
    o.append(f'<rect x="{lx - s_ * 0.45:.2f}" y="{sy - s_ * 0.3:.2f}" width="{s_ * 0.9:.2f}" height="{s_ * 0.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M{lx - s_ * 0.45:.2f},{sy - s_ * 0.3:.2f} L{lx:.2f},{sy + s_ * 0.05:.2f} L{lx + s_ * 0.45:.2f},{sy - s_ * 0.3:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M{lx + s_ * 0.5:.2f},{sy:.2f} H{x0 + 2.5:.2f} m-1.6,-1.6 l1.6,1.6 l-1.6,1.6" fill="none" stroke="{INK}" stroke-width="0.7" stroke-linecap="round"/>')
    o.append(A.t(lx, sy - s_ * 0.3 - 1.6, ART("act_start", "letter"), A.TXT, 700, "middle"))
    # the bank of post boxes (3 rows x 2), Signora Rosa's (yellow) at the exit row, next to the maze
    bx = x0 + gw + 1.2
    bw_, bh_ = 11.4, cell
    o.append(f'<rect x="{bx - 0.8:.2f}" y="{y0 - 0.8:.2f}" width="{2 * bw_ + 1.6:.2f}" height="{3 * bh_ + 1.6:.2f}" rx="0.8" fill="#b8c2cc" stroke="{INK}" stroke-width="0.6"/>')
    for r in range(3):
        for c in range(2):
            X, Y = bx + c * bw_, y0 + r * bh_
            rosa = (r == erow and c == 0)
            o.append(f'<rect x="{X + 0.5:.2f}" y="{Y + 0.5:.2f}" width="{bw_ - 1:.2f}" height="{bh_ - 1:.2f}" rx="0.6" fill="{SUN if rosa else "#ffffff"}" stroke="{INK}" stroke-width="0.5"/>'
                     f'<rect x="{X + 2.2:.2f}" y="{Y + 2.4:.2f}" width="{bw_ - 4.4:.2f}" height="1.3" rx="0.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
                     f'<circle cx="{X + bw_ - 2.4:.2f}" cy="{Y + bh_ - 2.6:.2f}" r="0.6" fill="{INK}"/>')
    o.append(f'<path d="M{x0 + gw - 1.5:.2f},{ey:.2f} H{bx + 2.4:.2f} m-1.6,-1.6 l1.6,1.6 l-1.6,1.6" fill="none" stroke="{INK}" stroke-width="0.7" stroke-linecap="round"/>')
    o.append(A.t(bx + bw_, y0 + 3 * bh_ + 5.0, ART("act_end", "post box"), A.TXT, 700, "middle"))
    # answer key: the solved maze, small, upside down, framed, bottom-left
    kc = 1.8
    kw, kh = cols * kc, rows * kc
    kx, ky = 2.0, 2.5
    mini = A._maze_svg(cols, rows, opened, kc, 0, 0, "walls", 0.25, (0, srow), (cols - 1, erow))
    pl = " L".join(f"{(c + 0.5) * kc:.2f},{(r + 0.5) * kc:.2f}" for c, r in sol)
    mini += (f'<path d="M{-kc:.2f},{(srow + .5) * kc:.2f} L{pl} L{(cols + 1) * kc:.2f},{(erow + .5) * kc:.2f}" '
             f'fill="none" stroke="{CORAL}" stroke-width="0.45" stroke-linejoin="round"/>')
    o.append(f'<rect x="{kx - 1:.2f}" y="{ky - 1:.2f}" width="{kw + 2:.2f}" height="{kh + 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
             f'<g transform="translate({kx + kw:.2f},{ky + kh:.2f}) rotate(180)" opacity="0.8">{mini}</g>')
    body = "".join(o)
    title = ("The secret path: in the lobby of the house, a maze between Teo's letter and the bank of post boxes; find the "
             "one path from the letter to Signora Rosa's yellow post box; the letters on the right path spell a secret word. "
             "The answer is printed small and upside down in the corner.")
    assert len(sol) >= 12 and len(dead) >= 4, (len(sol), len(dead))
    A._write(F("activity.svg"), W_, H_, title, body, A.lineart_defs(body))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"mira": "measures", "teo": "notices", "pia": "builds", "coil": "the snail",
                                               "ines": "workshop keeper", "rosa": "neighbour"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="LO-1")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
