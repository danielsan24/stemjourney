#!/usr/bin/env python3
"""FL-3 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/FL-3/script.md (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (booklet pages 3-5), part 2 = panels 13-20 (pages 9-10). Also the cover picture,
the map panel, the facts and home-kit strips, the map example, the everyday-life tiles and the page-12 activity.
The divers in the story are the CAD renders of figlib.py (run make_figs.py first), posed by fl_3.waterline_rings.

Story rules (contract story_rules): a grown-up (Ines or Rosa) is within reach in every scene with the jug, the full
bottle, the sink or the syringe; no words drawn into the art (bubbles, captions, fx only); squeezing is two hands round
the bottle; the syringe only pushes air into a diver under the water. Answer discipline (pages 3-5): no picture shows
which diver dives first: in the bottle the three divers are always drawn at the top, as set (3, 2, 1 rings).

Run: .venv/bin/python content/FL-3/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402
import figlib as L  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WATER, WATER_EDGE = L.WATER, L.WATER_EDGE
STEEL = "#dfe3e8"
SKIN = "#b07a52"
BOTTLE_H = L.B_H + 16.0          # bottle with its cap, world mm


# ---------------------------------------------------------------- props (panel mm)
def fish(cx, cy, s=1.0):
    """Pia's little printed fish (her toy, page 3)"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s:.3f})"><path d="M-4,0 q4,-3.4 8,0 q-4,3.4 -8,0 Z" fill="{CORAL}" '
            f'stroke="{INK}" stroke-width="0.5"/><path d="M4,0 l3,-2.2 v4.4 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>'
            f'<circle cx="-2" cy="-0.5" r="0.5" fill="{INK}"/></g>')


def cbottle(cx, bottom, h, divers=(), fish_z=None, squeeze=False, cap=True):
    """the capped plastic bottle, `h` mm tall with its cap, foot centre at (cx, bottom); divers = [(n, x, z[, tilt])]
    in world mm (figlib.top_divers-style poses); fish_z = height of Pia's fish (world mm)"""
    s = h / BOTTLE_H
    front = "".join(L.diver(d[0], cx + s * d[1], bottom - s * d[2], s, tilt=(d[3] if len(d) > 3 else 0.0)) for d in divers)
    if fish_z is not None:
        front += fish(cx, bottom - s * fish_z, s / 0.12 * 0.55)
    return L.bottle(cx, bottom, s, cap=cap, squeeze=0.05 if squeeze else 0.0, front=front), s


def top3(rings=None):
    """the three set divers floating at the top of the bottle (3, 2, 1 rings): fl_3.waterline_rings"""
    wz = L.water_z()
    rings = rings or {1: 3, 2: 2, 3: 1}
    return [(n, x, wz - L.float_z(rings[n])) for n, x in ((1, -29.0), (2, 0.0), (3, 29.0))]   # fx-FL-3-5: apart (D r5 #6)


def cjug(cx, bottom, s, front_divers=(), extra=""):
    front = "".join(L.diver(d[0], cx + s * d[1], bottom - s * d[2], s, tilt=(d[3] if len(d) > 3 else 0.0)) for d in front_divers)
    return L.jug(cx, bottom, s, front=front + extra)


def grip(x, y, k=1.0):
    """fingers of a character's two hands round a held bottle (drawn at that character's own hand position)"""
    o = ""
    for side in (-1, 1):
        o += (f'<rect x="{x + side * 3.2 * k - 1.6 * k:.2f}" y="{y - 2.2 * k:.2f}" width="{3.2 * k:.2f}" height="{4.4 * k:.2f}" '
              f'rx="{1.4 * k:.2f}" fill="{SKIN}" stroke="{INK}" stroke-width="{0.35 * k:.2f}"/>')
    return o


def squeeze_lines(x, y, half, k=1.0):
    o = ""
    for side in (-1, 1):
        for dy in (-1.6, 1.6):
            o += (f'<path d="M{x + side * (half + 3.6 * k):.2f},{y + dy * k:.2f} h{-side * 2.2 * k:.2f}" stroke="{INK}" '
                  f'stroke-width="{0.5 * k:.2f}" stroke-linecap="round"/>')
    return o


def table(x, y, w, paper=True):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="3" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
         f'<path d="M{x + 4},{y + 3} v22 M{x + w - 4},{y + 3} v22" stroke="{WOOD_D}" stroke-width="1.6"/>')
    if paper:
        o += f'<path d="M{x + 6},{y + 0.2} l{w - 12},0 l-2,-1.2 l{-(w - 16)},0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    return o


def csyringe(x, y, s, ang=0, ml=0.0):
    return L.syringe(x, y, s, ml=ml, ang=ang)


def frame_photo(x, y, w, h):
    """the old photo (Next Pull): young Ines's bus garage, a whole bus lifted high on one shining post; no words"""
    o = [f'<rect x="{x - 2}" y="{y - 2}" width="{w + 4}" height="{h + 4}" rx="1" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f4ead2" stroke="{INK}" stroke-width="0.5"/>',
         f'<rect x="{x}" y="{y + h * 0.78:.2f}" width="{w}" height="{h * 0.22:.2f}" fill="#d8ccb0"/>']
    px = x + w * 0.5
    by = y + h * 0.36                                # the bus's underside, high up
    o.append(f'<rect x="{px - 1.6:.2f}" y="{by:.2f}" width="3.2" height="{y + h * 0.8 - by:.2f}" fill="#e9edf1" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M{px - 0.6:.2f},{by + 2:.2f} v{y + h * 0.8 - by - 4:.2f}" stroke="#ffffff" stroke-width="0.6"/>'
             f'<rect x="{px - 5:.2f}" y="{by - 1:.2f}" width="10" height="1.6" fill="#9aa3ad" stroke="{INK}" stroke-width="0.4"/>')
    bw, bh = w * 0.82, h * 0.26
    bx = px - bw / 2
    o.append(f'<rect x="{bx:.2f}" y="{by - bh - 1:.2f}" width="{bw:.2f}" height="{bh:.2f}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>')
    for k in range(6):
        o.append(f'<rect x="{bx + 2 + k * (bw - 4) / 6:.2f}" y="{by - bh + 1:.2f}" width="{(bw - 4) / 6 - 1:.2f}" height="{bh * 0.38:.2f}" '
                 f'fill="#dff1fb" stroke="{INK}" stroke-width="0.35"/>')
    for wx in (bx + bw * 0.2, bx + bw * 0.8):
        o.append(f'<circle cx="{wx:.2f}" cy="{by - 1:.2f}" r="{bh * 0.2:.2f}" fill="{INK}"/>')
    return "".join(o)


def logbook_dots(n_dots, rings=False):
    """what is on an open Logbook page: dots (and ring marks), never words"""
    o = ""
    for i in range(n_dots):
        o += f'<circle cx="{-3 + i * 3:.2f}" cy="0" r="1" fill="{INK}"/>'
    return o


# ---------------------------------------------------------------- helpers copied from FL-2 make_comic.py (bubbles: tails end at the mouth)
def card(path, x, y, w=20, rot=0, letter_note=None):
    """a guess card: the Guess first! picture on white card, held by its guesser"""
    _, cw, ch = nest_svg(F(path), 0, 0, w=w - 3)
    m, _, _ = nest_svg(F(path), x + 1.5, y + 1.5, w=w - 3)
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + (ch + 3) / 2:.2f})"><rect x="{x}" y="{y}" width="{w}" height="{ch + 3:.2f}" '
            f'rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>{m}</g>')


def logbook_open(x, y, w=26, h=16, inner="", rot=-6):
    return (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">'
            f'<rect x="{x - 1.2}" y="{y - 1.2}" width="{w + 2.4}" height="{h + 2.4}" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="{x}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x + w / 2 + 0.4}" y="{y}" width="{w / 2 - 0.4}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'{inner}</g>')


def printer(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="30" height="26" rx="1.5" fill="#e6e8eb" stroke="{INK}" stroke-width="0.7"/>'
            f'<rect x="3" y="3" width="24" height="17" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="10" y="4" width="10" height="2.4" fill="{MIST}"/><path d="M4,19 h22" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="26" cy="23" r="1.1" fill="{LEAF}"/></g>')


def plant(x, y):
    return (f'<path d="M{x - 4},{y} h8 l-1,6 h-6 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x},{y} q-6,-6 -4,-12 M{x},{y} q1,-8 5,-11 M{x},{y} q-1,-5 1,-8" fill="none" stroke="{LEAF}" stroke-width="1.3"/>')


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


def fist(x, y, h):
    """Teo's own closed fist (the talk-r pose's fist, same skin and outline), redrawn in front of a held prop"""
    w, hh = 0.085 * h, 0.07 * h
    return (f'<rect x="{x - w / 2:.2f}" y="{y - hh / 2:.2f}" width="{w:.2f}" height="{hh:.2f}" rx="{hh * 0.42:.2f}" fill="#6f4a33" '
            f'stroke="{INK}" stroke-width="{0.012 * h:.2f}"/>'
            + "".join(f'<path d="M{x - w / 2 + w * f:.2f},{y - hh / 2 + 0.3:.2f} v{hh * 0.35:.2f}" stroke="{INK}" stroke-width="{0.006 * h:.2f}"/>'
                      for f in (0.33, 0.66)))


def hands(x, base, h, pose="build"):
    """where a character's hands are in the asset symbol (measured on the contact sheet), panel mm"""
    if pose == "build":
        return x, base - 0.33 * h
    if pose == "point-r":
        return x + 0.42 * h, base - 0.37 * h
    if pose == "point-l":
        return x - 0.42 * h, base - 0.37 * h
    if pose == "talk-r":
        return x + 0.2 * h, base - 0.5 * h
    if pose == "hold-teo":      # teo-talk-r: the raised fist at his side (fx-FL-2-2, measured on the contact sheet)
        return x + 0.158 * h, base - 0.38 * h
    if pose == "hold-ines":     # ines-talk-r: the raised hand at her side
        return x + 0.204 * h, base - 0.55 * h
    if pose == "talk-l":
        return x - 0.2 * h, base - 0.5 * h
    return x, base - 0.35 * h


def teo_hold(p, x, base, h, face, hands_at, far_ctrl=None):
    """fx-FL-3-4 (judge D r4 #5): Teo's stand pose with his own two arms reaching to the bottle beside him, so the
    squeezing hands belong to him. The asset's two arm strokes and hands are cut; each arm is redrawn from its shoulder
    (sleeve, then forearm) to a hand at hands_at[i] (panel mm), drawn over the bottle; the far arm bends low, under the
    Looker, so the Looker stays visible. hands_at = ((near_x, near_y), (far_x, far_y)); the near arm is the one on the
    bottle's side."""
    p.char("teo", "stand", face, x=x, base=base, h=h)
    sid = f"teo-stand-{face}"
    i = _ASSETS.index(f'id="{sid}"')
    j = _ASSETS.index("</symbol>", i)
    sym = _ASSETS[i:j]
    cut = sym.index('<path d="M86,121 Q78.3,136.6 79,154"')
    body = sym[sym.index(">", sym.index("<g")) + 1:cut]
    k = h / 200.0
    left, top_ = x - 100 * k, base - 190 * k
    nid = f"teo-hold-{face}-{int(x)}"
    p.layers[-1] = ("raw", f'<defs><symbol id="{nid}" viewBox="0 0 200 200"><g stroke-linecap="round" stroke-linejoin="round">{body}</g></symbol></defs>'
                           f'<use href="#{nid}" x="{left:.2f}" y="{top_:.2f}" width="{200 * k:.2f}" height="{h:.2f}"/>')
    P = lambda u, v: (left + u * k, top_ + v * k)
    (nx, ny), (fx, fy) = hands_at
    sl, sr = P(86, 121), P(114, 121)
    near, far = (sl, sr) if nx < x else (sr, sl)
    arms = []
    for (sx, sy), (hx, hy), bend, ctrl in ((far, (fx, fy), 9.0, far_ctrl), (near, (nx, ny), 2.0, None)):
        cx, cy = ctrl if ctrl else ((sx + hx) / 2, max(sy, hy) + bend)
        d = f"M{sx:.2f},{sy:.2f} Q{cx:.2f},{cy:.2f} {hx:.2f},{hy:.2f}"
        ux, uy = cx - sx, cy - sy
        L_ = math.hypot(ux, uy) or 1.0
        ex, ey = sx + ux / L_ * 3.6 * k * 2.2, sy + uy / L_ * 3.6 * k * 2.2
        arms.append(f'<path d="{d}" fill="none" stroke="#1f2328" stroke-width="{12.9 * k:.2f}" stroke-linecap="round"/>'
                    f'<path d="{d}" fill="none" stroke="#6f4a33" stroke-width="{8.5 * k:.2f}" stroke-linecap="round"/>'
                    f'<path d="M{sx:.2f},{sy:.2f} L{ex:.2f},{ey:.2f}" stroke="#1f2328" stroke-width="{15.4 * k:.2f}" stroke-linecap="round"/>'
                    f'<path d="M{sx:.2f},{sy:.2f} L{ex:.2f},{ey:.2f}" stroke="#7a4fa3" stroke-width="{11 * k:.2f}" stroke-linecap="round"/>'
                    f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{5.4 * k:.2f}" fill="#6f4a33" stroke="#1f2328" stroke-width="{2.2 * k:.2f}"/>')
    return "".join(arms)


# ================================================================ PART 1 (pages 3-5)
def held(x, base, h, divers=(), fish_z=None, squeeze=False, k=1.0, top=0.53, foot=0.10, gy=None, fingers=True):
    """a bottle held at chest height by a character standing at x (feet at base, symbol height h): its top stays under
    the chin (0.53 h), its foot at 0.1 h; the character's fingers round its middle at her or his own hand height.
    pr-FL-3: foot and gy (grip height) can be set so the cap clears a short character's chin (Teo: chin at 0.38 h);
    fingers=False when the character's own hands are drawn round the bottle (Rosa, rosa_hold)"""
    bh = (top - foot) * h
    bottom = base - foot * h
    b, s = cbottle(x, bottom, bh, divers=divers, fish_z=fish_z, squeeze=squeeze)
    gy = min(base - 0.36 * h, bottom - 0.45 * bh) if gy is None else gy
    half = L.B_R * s
    o = b + (grip(x, gy, k * h / 70.0) if fingers else "") + (squeeze_lines(x, gy, half, h / 70.0) if squeeze else "")
    return o, (x - half - 1, bottom - bh, x + half + 1, bottom)


_ASSETS = open(os.path.join(HERE, "..", "..", "..", "design", "style", "assets.svg"), encoding="utf-8").read()


def rosa_hold(p, x, base, h, face, divers=(), fish_z=None, squeeze=False):
    """pr-FL-3 (D: Rosa's grip was finger pads on the bottle while her own hands hung at her sides): Signora Rosa's
    stand pose with both forearms brought in to the bottle; her own two hands close round it (drawn over the bottle).
    The pose is her asset symbol with only the two arm strokes and hands redrawn (an inline symbol, rosa-hold-<face>)."""
    sid = f"rosa-stand-{face}"
    i = _ASSETS.index(f'id="{sid}"')
    j = _ASSETS.index("</symbol>", i)
    sym = _ASSETS[i:j]
    cut = sym.index('<path d="M82,94 Q73.5,111.6 75,131"')
    body = sym[sym.index(">", sym.index("<g")) + 1:cut]
    gy = base - 0.36 * h
    b, box = held(x, base, h, divers=divers, fish_z=fish_z, squeeze=squeeze, gy=gy, fingers=False)
    k = h / 200.0
    left, top_ = x - 100 * k, base - 190 * k
    half = (box[2] - box[0] - 2) / 2
    hy = (gy - top_) / k
    hxl, hxr = (x - half - left) / k, (x + half - left) / k
    arms = ""
    for (sx, cx, hx) in ((82, 76, hxl), (118, 124, hxr)):
        for col, w in (("#1f2328", 13.9), ("#7a4fa3", 9.5)):
            arms += f'<path d="M{sx},94 Q{cx},{(94 + hy) / 2 + 8:.1f} {hx:.1f},{hy:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    nid = f"rosa-hold-{face}-{int(x)}"
    p.layers[-1] = ("raw", f'<defs><symbol id="{nid}" viewBox="0 0 200 200"><g stroke-linecap="round" stroke-linejoin="round">{body}{arms}</g></symbol></defs>'
                           f'<use href="#{nid}" x="{left:.2f}" y="{top_:.2f}" width="{200 * k:.2f}" height="{h:.2f}"/>')
    hands_ = "".join(f'<circle cx="{left + hx * k:.2f}" cy="{gy:.2f}" r="{5.8 * k:.2f}" fill="#c9906a" stroke="#1f2328" stroke-width="{2.2 * k:.2f}"/>'
                     for hx in (hxl, hxr))
    p.raw(b + hands_)
    return box


pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("humroom", pan=0.3, zoom=1.15).alt(
    "The Hum Room. Pia squeezes her capped clear plastic bottle of water with both hands round its middle; inside, her little "
    "printed fish is halfway down, diving. Teo, the Looker on its string, and Mira, her Logbook under her arm, lean in. "
    "Signora Ines stands right beside Pia, within reach of the bottle.")
p.char("ines", "stand", "l", x=76, base=124, h=96)
p.char("pia", "build", "r", x=44, base=130, h=80)
b, box1 = held(44, 130, 80, fish_z=150, squeeze=True)
p.raw(b)
p.char("teo", "look", "r", x=14, base=130, h=62)
p.char("mira", "stand", "l", x=92, base=134, h=52)
p.caption("In the Hum Room, Pia squeezes her bottle. Teo and Mira watch.", w=62)
say(p, "teo", "The fish dives!", x=20, y=40, avoid=[box1])

p = pg.panel(1).bg("bench", zoom=1.2).alt(
    "Close-up. The bottle stands on kitchen paper on the bench; Pia's hands are open, off the bottle, and the fish is back "
    "at the top. Ines's blue coverall sleeve and hand rest on the bench right beside the bottle.")
p.raw(f'<path d="M8,104 h70 l-2,-2 h-66 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
b, s = cbottle(40, 104, 84, fish_z=262)
p.raw(b)
p.char("ines", "talk", "r", x=-6, base=170, h=150)
p.char("pia", "surprised", "l", x=80, base=166, h=120)
p.fx("Bloop!", 46, 14, size=8)
say(p, "pia", "I let go. Up it comes!", x=66, y=30, w=30, avoid=[(18, 16, 62, 104)])

p = pg.panel(2).bg("humroom", pan=0.7, zoom=1.25).alt(
    "Signora Rosa from downstairs, silver curls and plum cardigan, holds the bottle in both hands and squeezes very gently; "
    "the fish stays at the top. She looks at her hands. Ines stands beside her; Pia watches.")
p.char("ines", "stand", "r", x=12, base=124, h=94)
p.char("rosa", "stand", "r", x=42, base=130, h=88)
box3 = rosa_hold(p, 42, 130, 88, "r", fish_z=268)
p.char("pia", "think", "l", x=78, base=132, h=56)
p.caption("Signora Rosa from downstairs tries a soft squeeze.", w=54)
say(p, "rosa", "It stays at the top.", x=66, y=30, w=26, avoid=[box3])
say(p, "rosa", "My hands are not strong any more.", x=14, y=82, w=24, avoid=[box3])

p = pg.panel(3).bg("humroom", pan=0.55, zoom=1.2).alt(
    "Rosa has handed the bottle back to Pia and raises a finger, hopeful. Mira opens her Logbook. Ines stands at the table "
    "beside them.")
p.char("ines", "stand", "l", x=82, base=120, h=90)
p.char("rosa", "talk", "r", x=18, base=130, h=84)
p.char("pia", "build", "l", x=48, base=132, h=60)
b, box4 = held(48, 132, 60, fish_z=268)
p.raw(b)
p.char("mira", "write", "l", x=72, base=134, h=52)
say(p, "rosa", "Can you make one for a soft squeeze?", x=34, y=12, w=40)
say(p, "rosa", "And it must come back up!", x=40, y=32, w=32, avoid=[box4])
say(p, "mira", "We can try.", x=70, y=62, avoid=[box4])
pg.save(F("comic-1.svg"))
pg1 = pg

# page 4: panels 5-8 ----------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.05, zoom=1.2).alt(
    "The Hum Room. Ines holds Pia's bottle up to the light, eyebrows raised, a question face. Coil sits in the plant pot "
    "by the window, antennae making a question mark. Pia and Teo look up at her.")
p.char("ines", "talk", "r", x=36, base=126, h=100)
hx, hy = hands(36, 126, 100, "hold-ines")
b, s = cbottle(hx + 1.5, hy + 8, 26, fish_z=268)
p.raw(b)
p.char("pia", "stand", "r", x=12, base=130, h=54)
p.char("teo", "think", "l", x=76, base=130, h=56)
p.coil("question", x=16, base=52, h=8)
p.caption("Coil the snail watches.", x=2.5, y=4)
say(p, "ines", "What does the squeeze do inside?", x=64, y=30, w=34, avoid=[(hx - 5, hy - 20, hx + 8, hy + 10)])

p = pg.panel(1).bg("humroom", pan=0.92, zoom=1.25).alt(
    "Ines beside the 3D printer, which has just finished three divers; they stand on the bench: each a round body with 1, 2 "
    "or 3 dots and a stem with rings on top. Pia holds her bottle and looks at them.")
p.raw(table(26, 92, 50, paper=False))
for i, n in enumerate((1, 2, 3)):
    p.raw(L.diver(n, 38 + i * 11, 92, 0.3))
p.char("ines", "talk", "l", x=82, base=128, h=100)
p.char("pia", "build", "r", x=14, base=132, h=66)
b, box6 = held(14, 132, 66, fish_z=268)
p.raw(b)
p.caption("Ines prints three divers. They have 1, 2 and 3 dots.", w=58)
say(p, "pia", "My fish is a diver!", x=40, y=106, w=24, avoid=[box6, (32, 66, 72, 94)])

p = pg.panel(2).bg("humroom", pan=0.2, zoom=1.25).alt(
    "The jug of water on kitchen paper on the table; one diver floats upright in it, stem up, with rings above the water. "
    "Teo looks at the stem through the Looker; Mira beside him. Ines stands at the jug, within reach of the water.")
p.raw(table(20, 100, 56))
p.raw(cjug(46, 99.6, 0.26, [(1, 4.0, L.J_WATER - L.float_z(3))]))
p.char("teo", "look", "r", x=12, base=132, h=64)
p.char("mira", "stand", "r", x=28, base=136, h=50)
p.char("ines", "talk", "l", x=78, base=126, h=94)
p.caption("Mira thinks back.", w=44)
say(p, "mira", "Same weight, but bigger: it floats higher.", x=22, y=46, w=40, avoid=[(44, 58, 66, 100)])
say(p, "ines", "Count the rings above the water.", x=70, y=40, w=32, avoid=[(28, 58, 66, 100)])

p = pg.panel(3).bg("bench", zoom=1.25).alt(
    "Close-up of the jug: the three divers float side by side; diver 1 shows 3 rings, diver 2 shows 2 rings, diver 3 shows "
    "1 ring above the water. The syringe lies on the table beside the jug; Ines stands beside it. Mira writes in her Logbook; her page "
    "shows three dots and ring marks, no words.")
p.raw(cjug(40, 100, 0.52, [(1, -32.0, L.J_WATER - L.float_z(3)), (2, 0.0, L.J_WATER - L.float_z(2)), (3, 32.0, L.J_WATER - L.float_z(1))]))
p.char("ines", "talk", "l", x=88, base=180, h=150)
p.raw(csyringe(52, 104.0, 0.16, ang=90, ml=0.0))       # fx-FL-3-1 (D r1): on the table, not in Ines's hand
p.char("mira", "write", "r", x=12, base=168, h=96)
mx, my = 12, 168 - 0.33 * 96
p.raw(logbook_open(mx - 12, my - 4, 24, 13, rot=0, inner="".join(
    f'<circle cx="{mx - 8 + i * 3.4:.1f}" cy="{my:.1f}" r="1.0" fill="{INK}"/>' for i in range(3))
    + "".join(f'<path d="M{mx + 2 + i * 3.4:.1f},{my - 2:.1f} v4" stroke="{INK}" stroke-width="0.5"/>' for i in range(3))))
p.caption("Diver 1 shows 3 rings. Diver 2 shows 2. Diver 3 shows 1.", w=60)
pg.save(F("comic-2.svg"))
pg2 = pg

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) -------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9)
p = pg.panel(0).bg("humroom", pan=0.6, zoom=1.6).alt(
    "Ines has dropped the three set divers into the full bottle and holds the capped bottle out to the children; all three "
    "divers float at the top. Teo raises a fist.")
p.char("ines", "talk", "r", x=60, base=82, h=74)
hx, hy = hands(60, 82, 74, "hold-ines")
b, s = cbottle(hx + 3, hy + 10, 30, divers=top3())
p.raw(b)
BOT = [(hx - 4, hy - 22, hx + 10, hy + 12)]
p.char("teo", "cheer", "r", x=12, base=80, h=44)
say(p, "ines", "A slow squeeze, with both hands.", x=30, y=10, w=34, avoid=BOT)
say(p, "ines", "Which diver will dive first?", x=34, y=28, w=30, avoid=BOT)
say(p, "teo", "Guess-then-Go!", x=36, y=50, avoid=BOT)

p = pg.panel(1).bg("humroom", pan=0.15, zoom=1.6).alt(
    "Mira writes her guess in her open yellow Logbook: the page shows one dot, no words. Pencil up, sure of herself. "
    "Ines stands beside the capped bottle on the table.")
p.char("mira", "write", "r", x=24, base=80, h=56)
mx, my = 24, 80 - 0.33 * 56
p.raw(logbook_open(mx - 13, my + 2, 26, 12, inner=f'<circle cx="{mx - 6:.1f}" cy="{my + 8:.1f}" r="1.3" fill="{INK}"/>', rot=0))
p.raw(table(48, 56, 30, paper=True))
b, s = cbottle(62, 56, 24, divers=top3())
p.raw(b)
p.char("ines", "stand", "l", x=80, base=82, h=70)
say(p, "mira", "My guess: diver 1. It is number one.", x=36, y=12, w=40, avoid=[(54, 30, 70, 57)])

p = pg.panel(2).bg("humroom", pan=0.75, zoom=1.6).alt(
    "Teo holds up his drawing, card B (all three divers at the bottom), in his own hand. Pia holds up card C (diver 3 at "
    "the bottom) in her own hand. The capped bottle stands on the paper behind them; nobody squeezes it. Ines stands beside it.")
p.char("ines", "stand", "r", x=58, base=74, h=54)
p.raw(table(30, 54, 22))
b, s = cbottle(41, 54, 20, divers=top3())
p.raw(b)
p.char("teo", "point", "r", x=12, base=80, h=50)
hx, hy = hands(12, 80, 50, "point-r")
cB = (hx - 3, hy - 21, hx + 10, hy)
p.raw(card("guess-b.svg", hx - 3, hy - 21, 13))
p.char("pia", "point", "l", x=80, base=80, h=50)
hx2, hy2 = hands(80, 80, 50, "point-l")
cC = (hx2 - 10, hy2 - 21, hx2 + 3, hy2)
p.raw(card("guess-c.svg", hx2 - 10, hy2 - 21, 13))
say(p, "teo", "My guess: all at once! Same squeeze.", x=22, y=10, w=34, avoid=[cB, cC])
say(p, "pia", "My guess: diver 3. It sits lowest.", x=50, y=58, w=26, avoid=[cB, cC])

p = pg.panel(3).bg("humroom", pan=0.35, zoom=1.5).alt(
    "The three children tap fists over the table; the capped bottle stands on the paper, untouched, all three divers at the "
    "top. Ines stands beside it. Coil watches, antennae waiting.")
p.raw(table(30, 58, 30))
b, s = cbottle(45, 58, 22, divers=top3())
p.raw(b)
p.char("pia", "cheer", "r", x=14, base=80, h=46)
p.char("teo", "cheer", "l", x=74, base=80, h=46)
p.char("mira", "cheer", "r", x=30, base=82, h=40)
p.char("ines", "stand", "l", x=88, base=78, h=62)
p.coil("wait", x=56, base=57, h=6, face="l")
p.fx("Tap!", 44, 22, size=8)
p.caption("Your turn!", x=60, y=4)
say(p, "teo", "Go!", x=66, y=24)
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2 (pages 9-10)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.2).alt(
    "Pia squeezes the capped bottle as hard as she can, cheeks puffed: Teo's diver, filled right up with water, lies on the "
    "bottom; Pia's diver, with a big air bubble, bobs at the top. Teo has let go and stares. Ines stands beside them.")
p.char("ines", "stand", "l", x=82, base=122, h=92)
p.char("pia", "build", "r", x=44, base=134, h=100)
dv = [(1, -37.0, L.DR + 1.0, 90.0), (2, 14.0, L.water_z() - L.BIG_BUBBLE_Z)]
b, box13 = held(44, 134, 100, divers=dv, squeeze=True)
p.raw(b)
p.char("teo", "surprised", "r", x=14, base=134, h=62)
say(p, "teo", "I filled mine right up. It stays down!", x=22, y=12, w=40, avoid=[box13])
say(p, "pia", "Mine has lots of air. No dive!", x=74, y=74, w=24, avoid=[box13])

p = pg.panel(1).bg("bench", zoom=1.2).alt(
    "Mira at the jug with the syringe, pushing a little air into a diver from below, under the water; she holds the syringe "
    "low in front of her. Two divers already float in the jug, showing rings. Ines stands right beside her, hands in her "
    "coverall pockets.")
# pr-FL-3 (D: the syringe was hidden behind Mira's head): the jug higher and smaller, Mira beside it at full height,
# both her hands on the syringe whose tip is under diver 3's hole; divers 1 and 2 already float as set
JX, JF, JS = 50.0, 103.0, 0.4
Z1 = L.J_WATER - L.float_z(3)                          # fx-FL-3-3 (D r3 #7): left to right diver 1, 2, 3; Mira sets diver 1 (left)
p.raw(cjug(JX, JF, JS, [(1, -30.0, Z1), (2, 2.0, L.J_WATER - L.float_z(2)), (3, 32.0, L.J_WATER - L.float_z(1))]))
p.char("ines", "stand", "l", x=86, base=150, h=118)
MX, MB, MH = 17.0, 150.0, 96.0
p.char("mira", "build", "r", x=MX, base=MB, h=MH)
mk = MH / 200.0
mhy = MB - 190 * mk + 121 * mk                         # her hands (mira-build: hand circles at y 121)
hole = (JX + JS * -30.0, JF - JS * Z1)
ang = math.degrees(math.atan2(hole[0] - MX, -(hole[1] - mhy)))
p.raw(csyringe(hole[0], hole[1] + 0.4, JS, ang=ang, ml=0.6))
ux, uy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
for d in (11.0, 22.0):                                  # her two hands on the barrel and on the thumb rest
    p.raw(f'<circle cx="{hole[0] - ux * d:.2f}" cy="{hole[1] - uy * d:.2f}" r="{5.8 * mk:.2f}" fill="#b07a52" stroke="{INK}" stroke-width="{2.2 * mk:.2f}"/>')
p.caption("They set the divers again: 3, 2 and 1 rings.", w=56)
say(p, "mira", "Somewhere in between.", x=46, y=116, w=30, avoid=[(26, 42, 74, 103.5)])

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.2).alt(
    "The race. Teo squeezes the capped bottle slowly with both hands round it: diver 3 is near the bottom, diver 2 halfway "
    "down, diver 1 still at the top. Pia points at diver 3. Ines stands beside the table.")
p.char("ines", "stand", "l", x=86, base=118, h=84)
p.char("teo", "build", "r", x=40, base=134, h=100)
wz = L.water_z()
race = [(1, -19.0, wz - L.float_z(3)), (2, 0.0, 150.0), (3, 19.0, 30.0)]
b, box15 = held(40, 134, 100, divers=race, squeeze=True, top=0.36, foot=0.04, gy=134 - 0.33 * 100)   # cap under Teo's chin
p.raw(b)
p.char("pia", "point", "r", x=8, base=128, h=58)
p.fx("Bloop!", 62, 112, size=8)
say(p, "teo", "Diver 3 dives first! Not all at once.", x=74, y=76, w=26, avoid=[box15])
say(p, "pia", "My guess was right!", x=22, y=112, w=24, avoid=[box15])

p = pg.panel(3).bg("humroom", pan=0.2, zoom=1.5).alt(
    "Mira at the table, Logbook open, the rubber in her hand about to rub out her guess (one dot on her page, no words). "
    "Ines stands beside her, a hand on the table.")
# mfx2-FL-3 (bilingual k 0.80: Mira's two bubbles had no place beside her face): Mira smaller and left, Ines smaller
# and back (her face higher), so the lower right beside Mira's face holds both bubbles in English and enlarged by 1/k
p.char("mira", "worry", "r", x=22, base=142, h=86)
p.char("ines", "talk", "l", x=77, base=124, h=96)
p.raw(logbook_open(4, 115, 24, 12, inner=f'<circle cx="10" cy="121" r="1.3" fill="{INK}"/>', rot=0))
BOOK = [(2, 113, 30, 129)]
say(p, "ines", "What did it teach you?", x=46, y=30, w=34)
say(p, "mira", "The rings decide, not the diver's number.", x=60, y=77, w=40, avoid=BOOK)
say(p, "mira", "My wrong guess stays in my Logbook.", x=62, y=100, w=42, avoid=BOOK)
pg.save(F("comic-4.svg"))
pg4 = pg

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("humroom", pan=0.5, zoom=1.3).alt(
    "Teo holds the capped bottle in front of him with both hands round it and squeezes (inward arrows at his hands); the bottle "
    "is fully seen. Diver 3 (3 dots) has sunk to the bottom; diver 1 and diver 2 are still at the top, each about one ring lower. A round close-up "
    "with a dashed line to diver 3 shows inside it: the air bubble at its top, smaller than before (a dashed line marks "
    "where it ended). Ines stands beside him.")
# fx-FL-3-3 (D r3 #5): the bottle about twice as big, fully visible, caption off it; diver 3 at the bottom, the zoom on it
p.char("ines", "stand", "r", x=7, base=128, h=78)
wz = L.water_z()
# fx-FL-3-6 (judge D r6 #5): Teo in his standard build pose (assets.svg teo-build-l, no redrawn arm), the capped bottle
# held at his own hand height with both his hands round it and squeezing, as in the race panel 15 (held(): fingers and
# squeeze lines), plus the inward Ink arrows of pages 5, 7 and 8 (figlib.squeeze_marks); diver 3 on the bottom, the
# close-up on it keeps the smaller bubble readable
TX, TH = 60.0, 100.0
p.char("teo", "build", "l", x=TX, base=134, h=TH)
lower = [(3, -19.0, 30.0), (2, 0.0, wz - L.float_z(1)), (1, 19.0, wz - L.float_z(2))]
gy17 = 134 - 0.33 * TH
b, box17 = held(TX, 134, TH, divers=lower, squeeze=True, top=0.36, foot=0.04, gy=gy17)
BX, BB = TX, 134 - 0.04 * TH
BH = (0.36 - 0.04) * TH
s_b = BH / (L.B_H + 16.0)
half17 = L.B_R * s_b
kh = 1.1
p.raw(b + L.squeeze_marks(BX - half17 - 6.2, gy17, -1, k=kh) + L.squeeze_marks(BX + half17 + 6.2, gy17, 1, k=kh))
zb = L.bubble_z(air_ml=L.ORC["air_ml_at_rings"]["1"] * L.X.P0 / (L.X.P0 + 9.0))
k = 0.4                                                 # fx-FL-3-1 (Q r1): the body in the close-up: solid bottom, hole, air space
zc_, zr = 30.0, 20.0
yb_ = 20 + 11.5                                         # the diver's bottom in the close-up
inner = (f'<rect x="{zc_ - 13:.2f}" y="7" width="26" height="26" fill="{WATER}"/>'
         + L.diver(3, zc_, yb_, k, section=zb)
         + f'<path d="M{zc_ - 5:.2f},{yb_ - L.bubble_z(rings=1) * k:.2f} h10" stroke="{INK}" stroke-width="0.5" stroke-dasharray="0.9 0.6"/>')
tx, ty = BX - s_b * 19.0, BB - s_b * (30.0 + 40.0)
p.raw(L.zoom(zc_, zr, 13.0, inner, tx, ty))
ZB = (16, 6, 44, 34)
CAP17 = (50, 2, 88, 30)
TEO17 = (TX - 0.3 * TH, 134 - TH, TX + 0.3 * TH, 134)
# fx-FL-3-4 (D r4 #5): the caption moved off Teo's torso to the top right; Teo's bubble beside his head
p.caption("The diver weighs the same. It takes up less room, so it sinks.", x=50, y=3, w=37)   # fx-FL-3-3 (M r3 #10)
say(p, "teo", "The squeeze makes the bubble smaller.", x=78, y=82, w=19, avoid=[ZB, box17, CAP17])

p = pg.panel(1).bg("humroom", pan=0.62, zoom=1.3).alt(
    "At the jug on the table: a fresh diver for Rosa has just been set with the syringe, which lies beside the jug; the diver "
    "floats with 1 ring showing. Ines stands right behind the jug. Teo holds up his full diver; Mira counts on her fingers.")
p.char("ines", "stand", "r", x=46, base=112, h=92)
p.raw(table(26, 100, 44))
p.raw(cjug(46, 99.6, 0.3, [(3, 0.0, L.J_WATER - L.float_z(1))]))
p.raw(csyringe(64, 97.6, 0.18, ang=90, ml=0.3))
p.char("teo", "talk", "r", x=12, base=134, h=70)
hx, hy = hands(12, 134, 70, "hold-teo")
p.raw(L.diver(1, hx, hy + 2, 0.17) + fist(hx + 0.3, hy - 2, 70))
p.char("mira", "think", "l", x=80, base=124, h=60)
JUG = [(26, 62, 70, 100)]
p.caption("They set Rosa's diver to 1 ring.", w=46)
say(p, "teo", "Not 0 rings: mine stayed down.", x=36, y=116, w=30, avoid=JUG)   # fx-FL-3-4 (R r4 #7, E r4 #10): the count named
say(p, "mira", "Fewest rings, smallest squeeze.", x=64, y=108, w=22, avoid=JUG)

p = pg.panel(2).bg("humroom", pan=0.55, zoom=1.2).alt(
    "Signora Rosa squeezes the bottle softly with both hands; her diver is going down. A small second picture: her hands "
    "open, off the bottle, the diver back at the top. Pia and Mira cheer; Ines stands beside the table.")
p.char("ines", "stand", "r", x=10, base=122, h=86)
p.char("rosa", "stand", "r", x=38, base=134, h=92)
box19 = rosa_hold(p, 38, 134, 92, "r", divers=[(3, 0.0, 120.0)], squeeze=True)
up = [(3, 0.0, L.water_z() - L.float_z(1))]
b2, _ = cbottle(76, 46, 34, divers=up)
p.raw(f'<rect x="64" y="8" width="24" height="42" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>' + b2)
p.char("pia", "cheer", "l", x=72, base=134, h=40)
p.char("mira", "cheer", "r", x=58, base=136, h=36)
p.fx("Bloop!", 18, 116, size=7)                      # pr-FL-3: by the diving diver, off Ines's face
say(p, "rosa", "Down it goes!", x=64, y=62, avoid=[box19, (62, 6, 90, 52)])
say(p, "rosa", "And it comes back up!", x=66, y=82, w=26, avoid=[box19, (62, 6, 90, 52)])

p = pg.panel(3).bg("humroom", pan=0.9, zoom=1.4).alt(
    "Next Pull. Evening in the Hum Room. An old photo in a frame on the wall: Ines in her bus-garage coverall stands "
    "under a whole bus lifted high on one shining post. Coil sits on the frame, antennae asking. No words in the photo.")
p.raw('<rect x="0" y="0" width="89" height="129" fill="#1b2a4a" opacity="0.28"/>')
p.raw(frame_photo(14, 34, 62, 50))
p.char("ines", "stand", "r", x=26, base=79.5, h=14)
p.coil("question", x=66, base=32, h=8, face="l")
p.caption("Old photo: Ines at her bus garage.", w=56)   # fx-FL-3-2 (D r2 #6, E #18): matches what is drawn
p.caption("One post holds the bus up. How?", x=2.5, y=112, w=48)
pg.save(F("comic-5.svg"))
pg5 = pg

# ================================================================ cover, map, kit, facts, stamp, tiles, activity
pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.25, zoom=1.0).alt(
    "The Hum Room table with kitchen paper on it. Pia holds her capped clear plastic bottle of water upright with both hands "
    "round it; inside, the three printed divers (1, 2 and 3 dots, rings on their stems) float apart near the top. Signora "
    "Ines stands beside the table, within reach of the bottle. Coil sits on the paper, antennae asking. No race, no diver "
    "going down.")
p.raw(table(60, 112, 100))
p.char("ines", "stand", "l", x=140, base=148, h=118)
p.char("pia", "build", "r", x=86, base=150, h=110)
b, _ = held(86, 150, 110, divers=top3(), top=0.47, gy=124)   # fx-FL-3-5 (D r5 #8): the episode's device, not the fish
p.raw(b)
p.coil("question", x=40, base=112, h=10)
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=37, rows=1, cols=1, first=0)
p = pg.panel(0).bg("mapwall", zoom=2.2).alt(
    "The big map on the Hum Room wall: circles 1 to 8 are marked; circle 9 shows a "
    "bottle with a diver at the top (big bubble) and one at the bottom (small bubble) and two squeezing hands; Coil leaves a "
    "trail to circle 10. Mira stands beside circle 9 and points at it.")
CIRC = [(14, 26.5, "1"), (25, 13, "2"), (38, 26.5, "3"), (51, 13, "4"), (64, 26.5, "5"), (77, 13, "6"), (88.5, 26.5, "7"),
        (100, 13, "8"), (112, 24.5, "9"), (120.5, 7, "10")]
p.raw(f'<path d="M14,26.5 ' + " ".join(f"L{x},{y}" for x, y, _ in CIRC[1:9]) + f'" fill="none" stroke="{MIST}" stroke-width="1.4" stroke-dasharray="1 2"/>'
      f'<path d="M112,24.5 L120.5,7" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for i, (cx, cy, num) in enumerate(CIRC):
    done = i < 8
    r = 7.8 if num == "9" else 5.4
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    tx, ty = cx - r - 0.6, cy + 1.6
    p.raw(f'<text x="{tx}" y="{ty}" text-anchor="end" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">{num}</text>')
p.raw(f'<rect x="108.6" y="18.1" width="6.8" height="13" rx="1.4" fill="{WATER}" stroke="{INK}" stroke-width="0.35"/>'
      f'<rect x="110.6" y="19.1" width="1.4" height="3.2" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/><circle cx="111.3" cy="20.1" r="0.6" fill="#ffffff"/>'
      f'<rect x="112.4" y="26.9" width="1.4" height="3.2" fill="{SUN}" stroke="{INK}" stroke-width="0.25"/><circle cx="113.1" cy="27.4" r="0.3" fill="#ffffff"/>'
      f'<path d="M106.6,24.5 h1.6 M117.4,24.5 h-1.6" stroke="{INK}" stroke-width="0.6"/>')
p.coil("trail", x=122, base=19.2, h=5)
p.char("mira", "point", "l", x=150, base=58, h=60)
pg.save(F("mapmark.svg"))


def stamp():
    """the map example: circle 9 with a bottle, a diver with a big bubble at the top and one with a small bubble at the
    bottom, two squeezing hands; an empty circle to practise in"""
    def mark(cx, cy):
        o = (f'<rect x="{cx - 5}" y="{cy - 11}" width="10" height="20" rx="2" fill="{WATER}" stroke="{INK}" stroke-width="0.45"/>'
             f'<rect x="{cx - 2}" y="{cy - 12.6}" width="4" height="2" fill="{SKY}" stroke="{INK}" stroke-width="0.35"/>')
        for x, y, br in ((cx - 2.6, cy - 9.6, 1.0), (cx + 0.6, cy + 2.6, 0.5)):
            o += (f'<rect x="{x}" y="{y}" width="2.2" height="5.6" rx="0.4" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
                  f'<circle cx="{x + 1.1}" cy="{y + 1.6}" r="{br}" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/>')
        o += (f'<rect x="{cx - 8.6}" y="{cy - 1}" width="3.6" height="3" rx="1.2" fill="{SKIN}" stroke="{INK}" stroke-width="0.35"/>'
              f'<rect x="{cx + 5}" y="{cy - 1}" width="3.6" height="3" rx="1.2" fill="{SKIN}" stroke="{INK}" stroke-width="0.35"/>')
        return o
    body = (f'<circle cx="22" cy="16" r="15" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>' + mark(22, 17)
            + f'<circle cx="68" cy="16" r="15" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            f'<text x="22" y="38" text-anchor="middle" font-family="{FONT}" font-size="5.8" font-weight="800" fill="{INK}">Example</text>'
            f'<text x="69" y="38" text-anchor="middle" font-family="{FONT}" font-size="5.8" font-weight="800" fill="{INK}">Practise here</text>')
    t = ("Map example: circle 9 with a bottle: a diver with a big bubble at the top, one with a small bubble at the bottom, "
         "and two squeezing hands; an empty circle to practise in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 40" width="62mm" height="27.6mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


def kit():
    """page 2 home kit (contract.home): a Needed row and a Nice to have row; labels 4.3 mm"""
    # mfx-FL-3: "1.5 L" joins "bottle, cap," in one <text> (a leaf with letters, so it is a translatable label unit:
    # translators can write "1,5 l"); the label is now two lines, "fizzy-drink" / "bottle, cap, 1.5 L".
    needed = [("prop-bottle", "fizzy-drink", "bottle, cap, 1.5 L"), ("water", "water", ""), ("prop-jug", "measuring", "jug"),
              ("prop-syringe", "needle-free", "syringe 5 ml", "(0.2 ml lines)")]
    nice = [("paper", "paper", ""), ("prop-pencil", "pencil", ""), ("markers", "markers", ""), ("prop-map", "journey", "map"),
            ("colours", "coloured", "pencils", "or markers"), ("pot", "yoghurt", "pots")]   # fx-FL-3-7 (B r7 #6): HOME_KIT name
    pg = ComicPage("From home", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for row, (title, items) in enumerate((("Needed", needed), ("Nice to have", nice))):
        y = row * 16.6
        p.raw(f'<rect x="0" y="{y + 0.5}" width="182" height="15.8" rx="2" fill="{"#fff8e6" if row == 0 else "#eef7f1"}" stroke="{INK}" stroke-width="0.4"/>'
              + "".join(f'<text x="3" y="{y + (9.5 if row == 0 else 7.2 + 4.8 * j)}" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{INK}">{t}</text>'
                        for j, t in enumerate([title] if row == 0 else ["Nice to", "have"])))
        x = 24.0 if row == 0 else 28.0
        for (sid, *lab), w, below in zip(items, *_kit_cols(items, 182.0 - x, row)):
            ix = x + w / 2 if below else x + 3.75          # icon centre
            p.raw(f'<g transform="translate({ix:.2f},{y + 1.5:.2f}) scale(0.5) translate({-ix:.2f},{-(y + 1.5):.2f})">')
            draw_kit(p, sid, ix, y + 1.5)
            p.raw("</g>")
            if below:   # mfx-FL-3: a one-line label under its picture, centred in its column
                p.raw(f'<text x="{ix:.2f}" y="{y + 12.6:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.1" '
                      f'font-weight="600" fill="{INK}">{lab[0]}</text>')
                x += w
                continue
            y0, dy = (y + 7.0, 4.6) if len(lab) < 3 else (y + 5.0, 4.4)
            for k, line in enumerate(lab):
                if line:
                    p.raw(f'<text x="{ix + 5.8:.2f}" y="{y0 + dy * k:.2f}" text-anchor="start" font-family="{FONT}" font-size="4.1" '
                          f'font-weight="600" fill="{INK}">{line}</text>')
            x += w
    pg.save(F("kit.svg"))


# mfx-FL-3: the widest written translation line of each home-kit label (it, fr, es, de, 2026-11-30; "1,5 l" added to
# the bottle line). Fixed here, not read from locales/, so the l10n mirror draws the same strip.
KIT_TGT = {"fizzy-drink": ("flasche, Deckel, 1,5 l", "di bibita, tappo, 1,5 l", "refresco, tapón, 1,5 l"),
           "water": ("Wasser",), "measuring": ("medidora", "graduata"), "needle-free": ("(0,2-ml-Striche)", "(tacche 0,2 ml)"),
           "paper": ("Papier",), "pencil": ("matita", "crayon"), "markers": ("pennarelli", "rotula-"),
           "journey": ("del viaggio",), "coloured": ("oder Filzstifte", "de couleur", "o pennarelli"), "yoghurt": ("vasetti di",)}


def _kit_cols(items, avail, row):
    """mfx-FL-3: column widths for one home-kit row. Each label needs room for its widest line, English or written
    translation (KIT_TGT); the spare goes toward 1.9x the English width, shared in proportion, then evenly. In the
    'Nice to have' row a one-line label sits under its picture (column as wide as the label), the others right of it."""
    from comic import cap_w
    need, want, below = [], [], []
    for sid, *lab in items:
        en = max(cap_w(s, 4.1) for s in lab if s)
        tg = max([cap_w(s, 4.1) for s in KIT_TGT.get(lab[0], ())] + [en])
        b = row == 1 and not any(lab[1:])
        pad = 2.0 if b else 11.0                     # under: 1 mm each side; right: icon 3.75 + 5.8 to the text, 1.5 after
        need.append(max(tg, 6.5) + pad)
        want.append(max(tg, 1.9 * en, 6.5) + pad)
        below.append(b)
    spare = avail - sum(need)
    assert spare >= 0, f"home kit row {row}: {-spare:.1f} mm short"
    f = min(1.0, spare / max(1e-6, sum(want) - sum(need)))
    ws = [n + (t - n) * f for n, t in zip(need, want)]
    ws = [w_ + (avail - sum(ws)) / len(ws) for w_ in ws]
    return ws, below


def draw_kit(p, sid, x, y):
    if sid == "water":
        p.raw(f'<path d="M{x},{y + 1} q5,6 5,9 a5,5 0 0 1 -10,0 q0,-3 5,-9 Z" fill="{WATER}" stroke="{INK}" stroke-width="0.6"/>')
    elif sid == "paper":
        p.raw(f'<rect x="{x - 4.5}" y="{y + 1}" width="9" height="11.5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    elif sid in ("markers", "colours"):
        cols = [CORAL, SKY, LEAF] if sid == "markers" else [SUN, PLUM, CORAL]
        for k, col in enumerate(cols):
            mx = x - 3.4 + 3.4 * k
            w = 2.6 if sid == "markers" else 1.9
            p.raw(f'<path d="M{mx},{y + 12} L{mx},{y + 3}" stroke="{INK}" stroke-width="{w + 0.9}" stroke-linecap="round"/>'
                  f'<path d="M{mx},{y + 12} L{mx},{y + 3.3}" stroke="{col}" stroke-width="{w}"/>')
    elif sid == "pot":
        p.prop("prop-cup", x - 6, y, 12)
    else:
        p.prop(sid, x - 6, y - 0.4, 12.5)


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    deep = f'<rect x="0" y="0" width="80" height="34" fill="{WATER}" stroke="none"/>'
    body = (deep + f'<path d="M18,17 Q36,4 56,17 Q36,30 18,17 Z" fill="{SUN}"/><path d="M56,17 L66,9 V25 Z" fill="{SUN}"/>'
            f'<circle cx="25" cy="15" r="1.4" fill="{INK}"/><ellipse cx="38" cy="18" rx="5.6" ry="2.6" fill="#ffffff" stroke-dasharray="1 0.8"/>'
            f'<path d="M72,4 v24 M70,25 l2,3 l2,-3" fill="none" stroke-width="0.7"/>')
    tile("life-fish.svg", body, "A fish deep in the water; inside it, a small bag of air is drawn dashed; an arrow points deeper down.")
    body = (deep + f'<rect x="10" y="14" width="56" height="12" rx="6" fill="#5f6b78"/><rect x="34" y="8" width="10" height="6" rx="1" fill="#5f6b78"/>'
            f'<rect x="16" y="20" width="14" height="4.6" rx="2" fill="{WATER}" stroke-dasharray="1 0.8"/>'
            f'<rect x="46" y="20" width="14" height="4.6" rx="2" fill="{WATER}" stroke-dasharray="1 0.8"/>'
            f'<path d="M66,20 l5,-4 v8 Z" fill="#5f6b78"/>')
    tile("life-sub.svg", body, "A real submarine under the water; its two tanks, drawn dashed, are filling with water.")
    body = (deep + f'<circle cx="34" cy="14" r="6" fill="#c88a5c"/><rect x="28" y="9" width="12" height="5" rx="2" fill="#dff1fb"/>'
            f'<path d="M30,20 h10 l6,12 h-22 Z" fill="{CORAL}"/><circle cx="40.5" cy="15" r="1.4" fill="#ffffff"/>'
            f'<path d="M54,8 l-6,5 M58,15 l-7,1 M54,22 l-6,-4" stroke-width="0.8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="0.9" fill="#ffffff"/>' for x, y in ((30, 4), (32, 1.5), (60, 30), (66, 26))))
    tile("life-divers.svg", body, "A deep-sea diver under the water; small arrows show the water pushing on the air near the ear.")
    # fx-FL-3-2 (judge M r2 #8): two shut bottles, the same squeeze by two hands each: the one full of air dents in,
    # the one full of water does not (compressibility alone; no sponge)
    def btl(cx, dent, fill):
        side = "q-4.5,4 0,8" if dent else "v8"
        side_l = "q4.5,-4 0,-8" if dent else "v-8"
        return (f'<path d="M{cx - 4},4.6 h8 v3 q6,2.5 6,7 v1.5 {side} v5.5 q0,3 -3,3 h-14 q-3,0 -3,-3 v-5.5 {side_l} v-1.5 '
                f'q0,-4.5 6,-7 Z" fill="{fill}"/><rect x="{cx - 4}" y="1" width="8" height="3.6" rx="0.8" fill="{SKY}"/>')

    def hnd(x, y, side):
        return (f'<ellipse cx="{x}" cy="{y}" rx="2.4" ry="3.8" fill="#d9a17c"/>'
                f'<path d="M{x + side * 6},{y} h{-side * 2.6}" stroke-width="0.7"/><path d="M{x + side * 3.6},{y} l{side * 1.2},-1 M{x + side * 3.6},{y} l{side * 1.2},1" stroke-width="0.6"/>')
    body = (f'<rect x="0" y="0" width="80" height="34" fill="#ffffff" stroke="none"/>'
            + btl(22, True, "#ffffff") + hnd(10.4 + 4.5, 20, -1) + hnd(33.6 - 4.5, 20, 1)
            + btl(58, False, WATER) + hnd(46.0 - 0.6, 20, -1) + hnd(70.0 + 0.6, 20, 1))
    tile("life-sponge.svg", body, "Two shut plastic bottles squeezed the same way by two hands each: the empty one, full of air, "
         "is dented in; the one full of water keeps its shape.")


DIVER_PATH = None


def diver_outline():
    """the diver's outline from the CAD profile (fl_3: body, shoulder, stem with 5 rings), in mm, tip up"""
    X = L.X
    R, rs, d = X.BODY_D / 2, X.STEM_D / 2, X.RING_DEPTH
    pts = [(-R, 0), (R, 0), (R, X.SHOULDER_Z0), (rs, X.SHOULDER_TOP), (rs, X.DIVER_L), (-rs, X.DIVER_L),
           (-rs, X.SHOULDER_TOP), (-R, X.SHOULDER_Z0)]
    return [(x, X.DIVER_L - z) for x, z in pts]


def sink_scene(p):
    # fx-FL-3-1 (D, R r1): a kitchen, not the Hum Room (no printer, no tools): wall tiles, the sink with its tap and a
    # draining board; Signora Rosa right beside him.
    # fx-FL-3-2 (D r2 #7, rotation row "kitchen sink, Teo's hands on the bottle"): the sink is a tub with a rim in front
    # of the bottle (the bottle stands in it), the tap is a riser with a spout and a lever handle, Teo's hand grips the bottle
    p.tint("#f6f1e7")
    p.raw("".join(f'<path d="M0,{y} H182" stroke="#d9d0bf" stroke-width="0.4"/>' for y in range(8, 78, 10))
          + "".join(f'<path d="M{x},0 V78" stroke="#d9d0bf" stroke-width="0.4"/>' for x in range(10, 182, 14)))
    p.raw(f'<rect x="0" y="80" width="182" height="20" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          + "".join(f'<path d="M{x},81 v8" stroke="{INK}" stroke-width="0.4"/>' for x in range(112, 134, 4))
          + f'<path d="M110,90 h24" stroke="{INK}" stroke-width="0.5"/>')
    # the tap behind the sink, left of the bottle: riser, spout over the sink, lever handle
    p.raw(f'<path d="M33,92 V62 q0,-5 5,-5 h1.5 q2.5,0 2.5,2.5 V63" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
          f'<path d="M33,92 V62 q0,-5 5,-5 h1.5 q2.5,0 2.5,2.5 V63" fill="none" stroke="#ffffff" stroke-width="0.9" stroke-linecap="round"/>'
          f'<rect x="29.5" y="63" width="7" height="2.6" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')
    # the capped bottle, standing in the sink
    # fx-FL-3-7 (D r7 #3, R r7 #9): a shorter shoulder (narrows from y 21), so the bigger diver and its numbers fit
    p.raw(f'<path d="M58,6 h14 v6 q16,2 16,9 v67 q0,3 -3,3 h-40 q-3,0 -3,-3 v-67 q0,-7 16,-9 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
          f'<rect x="57" y="1" width="16" height="5.5" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')
    # fx-FL-3-3 (D r3 #9): water in the bottle up to about 2 cm below the neck, with its waterline; the diver floats in it
    p.raw(f'<path d="M43,{ACT_WY} h44 v{87.6 - ACT_WY:.2f} q0,3 -3,3 h-38 q-3,0 -3,-3 Z" fill="#e3eef6"/>'
          f'<path d="M43,{ACT_WY} h44" stroke="#6fa8d6" stroke-width="0.7"/>')
    if ACT_AIR:
        x0, y0, w0, h0 = ACT_AIR                          # a small air region inside the diver (dotted), under its shoulder
        p.raw(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w0:.2f}" height="{h0:.2f}" fill="#ffffff"/>'
              + "".join(f'<circle cx="{x0 + 0.9 + i * 1.5:.2f}" cy="{y0 + 0.9 + j * 1.5:.2f}" r="0.35" fill="{INK}"/>'
                        for i in range(int((w0 - 0.6) / 1.5)) for j in range(int((h0 - 0.6) / 1.5))))
    # the sink tub in front of the bottle's foot: rim and front wall
    # fx-FL-3-7: tub 4 mm lower with the taller bottle (front wall 3 mm, rim at y 92)
    p.raw(f'<path d="M26,93.5 h78 v3 q0,2.5 -2.5,2.5 h-73 q-2.5,0 -2.5,-2.5 Z" fill="#e3eef6" stroke="{INK}" stroke-width="0.8"/>'
          f'<rect x="23" y="92" width="84" height="3" rx="1.5" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>')
    # fx-FL-3-6 (judge D r6 #6, PAGE12_ROTATION "Teo's hands on the bottle"): Teo in his standard build pose, close
    # beside the bottle so both his hands (the pose's own two hands, at 0.33 h) are on its side
    # fx-FL-3-7 (D r7 #3): Teo stands clear of the bottle (his hair no longer covers its outline) and reaches to it with
    # his own two arms (teo_hold), both hands on its right side
    TXa, THa = 110.0, 80.0
    arms = teo_hold(p, TXa, 100, THa, "l", ((88.6, 60.0), (88.6, 71.0)))
    import re as _re                                   # line-art page: the cut body inline (a local symbol's href is
    lay = p.layers[-1][1]                              # renamed '--line' by the line-art pass and would vanish)
    m = _re.search(r'<g stroke-linecap="round" stroke-linejoin="round">(.*)</g></symbol></defs><use href="#[^"]+" '
                   r'x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)"', lay, _re.S)
    sc = float(m.group(4)) / 200.0
    p.layers[-1] = ("raw", f'<g transform="translate({m.group(2)},{m.group(3)}) scale({sc:.4f})" stroke-linecap="round" '
                           f'stroke-linejoin="round">{m.group(1)}</g>')
    p.raw(arms)
    # the five rings on the diver's stem, drawn light, so the joined dots show the ringed stem of the story's diver
    if ACT_RINGS:
        p.raw("".join(f'<path d="M{x0:.2f},{y:.2f} h{w:.2f}" stroke="{INK}" stroke-width="0.45" stroke-linecap="round"/>'
                      for x0, y, w in ACT_RINGS))
    p.char("rosa", "stand", "r", x=14, base=100, h=84)


ACT_WY, ACT_AIR, ACT_TOP, ACT_RINGS = 23.0, None, 19.5, []   # fx-FL-3-7: water 2 mm below where the bottle narrows


def activity():
    import activities as A
    global ACT_AIR, ACT_RINGS
    pts = diver_outline()
    X = L.X
    # fx-FL-3-6 (judge D r6 #6): the diver drawn smaller (0.55 x: about half the bottle's water height, narrow body,
    # ringed stem), floating with 3 rings above the waterline (as diver 1 is set), so the joined dots read as the
    # story's diver and not as a second bottle; dot 1 (the stem tip, 'Start') sits inside the bottle, clear of its
    # outline. 20 dots (was 24) keep the dots about 5 mm apart at this size (R r4 #8).
    # fx-FL-3-7 (D r7 #3, R r7 #9): the diver drawn 0.95 x (17 x 70 mm; was 0.55 x) in a bottle with a shorter shoulder,
    # so every dot is >= 6 mm from its neighbours; the numbers are then re-placed (relabel) inside the bottle, >= 1 mm
    # from each other and clear of every drawn line (bottle outline, waterline, rings, the diver's own outline).
    k = 0.95
    top = ACT_WY - (X.DIVER_L - 63.5) * k              # waterline between ring 3 and ring 4: 3 rings showing
    DX = 65.0                                          # the bottle's middle: 'Start' stays inside, clear of the shoulder line
    BOX = (DX - X.BODY_D * k / 2, top, X.BODY_D * k, X.DIVER_L * k)
    ACT_AIR = None
    rs = X.STEM_D / 2 * k
    ACT_RINGS = [(DX - rs + 0.5, top + (X.DIVER_L - z) * k, 2 * rs - 1.0) for z in X.RING_Z]
    A.join_dots(F("activity.svg"), points=pts, n=20, h=100, box=BOX, scene=sink_scene,
                extra=A.key_text(A.W - 3.0, 96.0, "a diver"),   # fx-FL-3-2 (D r2 #7): answer key, 11 pt Mist, upside down
                label="a diver floating in the water of the bottle that Teo holds in the kitchen sink, Signora Rosa beside him")
    relabel(F("activity.svg"), A.NUM, A.TXT)


def _bottle_inside():
    """the inside of the page-12 bottle (sink_scene outline), as a polygon in panel mm"""
    def quad(p0, c, p1, n=12):
        return [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * p1[0],
                 (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c[1] + t * t * p1[1]) for t in (i / n for i in range(n + 1))]
    return ([(58, 6.5), (72, 6.5), (72, 12)] + quad((72, 12), (88, 14), (88, 21)) + [(88, 88), (85, 91), (45, 91), (42, 88)]
            + quad((42, 21), (42, 14), (58, 12)) + [(58, 6.5)])


def relabel(path, NUM, TXT):
    """fx-FL-3-7 (D r7 #3, R r7 #9): re-place the join-the-dots numbers and 'Start' of the page-12 activity: inside the
    bottle (on its plain white or water background), >= 1 mm from every other number, >= 1.4 mm from every dot, clear of
    the waterline, the ring strokes and the diver's outline; same candidate positions as tools/activities.join_dots"""
    import re
    from shapely.geometry import Polygon, Point, LineString, box as sbox
    svg = open(path).read()
    dots = [(float(a), float(b)) for a, b in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="0.85"', svg)]
    inside = Polygon(_bottle_inside()).buffer(-0.7)
    shape = Polygon(dots).buffer(0)
    lines = [LineString([(43, ACT_WY), (87, ACT_WY)]).buffer(0.7)] + [LineString([(x0, y), (x0 + w, y)]).buffer(0.5)
                                                                      for x0, y, w in ACT_RINGS]
    dot_obst = [Point(d).buffer(1.4) for d in dots]
    placed = []

    def ok(bb, skip=None):
        return (inside.contains(bb) and not bb.intersects(shape.buffer(0.5)) and not any(bb.intersects(l) for l in lines)
                and not any(bb.intersects(o) for j, o in enumerate(dot_obst) if j != skip)
                and not any(bb.buffer(1.0).intersects(o) for o in placed))

    def sub(svg, txt, x, y):
        pat = re.compile(r'<text x="[\d.]+" y="[\d.]+"( text-anchor="[a-z]+"[^>]*>)' + re.escape(txt) + '</text>')
        return pat.sub(lambda m: f'<text x="{x:.2f}" y="{y:.2f}"{m.group(1)}{txt}</text>', svg, count=1)

    # 'Start' beside dot 1, inside the bottle and placed first
    from comic import cap_w
    sx, sy = dots[0]
    lw = cap_w("Start", TXT)
    cands = [(sx - 2.6 + d, sy - 2.0 - e) for e in (0.0, 0.3, 0.6) for d in (0.0, 0.6, 1.2)]          # in the neck, over dot 1
    cands += [(sx + d, sy + e) for e in (5.0, 5.5, 6.0, 6.5) for d in (-lw - 1.6, -lw - 2.0, -lw - 2.5, -lw - 3.4)]
    for lx, ly in cands:
        bb = sbox(lx, ly - TXT * 0.8, lx + lw, ly + 0.6)
        if ok(bb):
            break
    else:
        print("relabel: no clear place for Start"); lx, ly = sx - lw - 3.4, sy + 1.4; bb = sbox(lx, ly - TXT * 0.8, lx + lw, ly + 0.6)
    placed.append(bb)
    svg = sub(svg, "Start", lx, ly)
    n = len(dots)
    for i, (x, y) in enumerate(dots):
        s = str(i + 1)
        tw, th = len(s) * NUM * 0.62, NUM * 0.78
        px, py = dots[i - 1]
        nx_, ny_ = dots[(i + 1) % n]
        L_ = math.hypot(nx_ - px, ny_ - py) or 1
        nrm = ((ny_ - py) / L_, -(nx_ - px) / L_)
        if shape.contains(Point(x + nrm[0] * 2, y + nrm[1] * 2)):
            nrm = (-nrm[0], -nrm[1])
        base = math.atan2(nrm[1], nrm[0])
        best = None
        for dist in (2.4, 3.0, 3.6, 4.6, 6.0):
            for da in (0, 20, -20, 40, -40, 60, -60, 80, -80, 100, -100, 130, -130):
                a = base + math.radians(da)
                cx = x + math.cos(a) * (dist + tw / 2 * abs(math.cos(a)))
                cy = y + math.sin(a) * (dist + th / 2 * abs(math.sin(a)))
                bb = sbox(cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2)
                if ok(bb, i):
                    best = (cx, cy, bb)
                    break
            if best:
                break
        if best is None:
            raise SystemExit(f"relabel: no clear place for number {s}")
        placed.append(best[2])
        svg = sub(svg, s, best[0], best[1] + th / 2)
    open(path, "w").write(svg)


def whos_who():
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])
    whoswho(cast, F("whoswho.svg"))


def facts():
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "45 min (6–8) · 50 min (9–12)"),
            (["icon-difficulty-2"], "difficulty 2 · easy for 6–8")]
    right = [(["icon-print-hours"], f"print about {L.ORC['printed_h_estimate']:.1f} h, {L.ORC['printed_g_estimate']:.0f} g (model estimate, solid print)"),
             (["arc-2"], "builds on: float and sink, a fair test"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=40, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells in ((3, left), (72, right)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 2 + r * 11.5
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 9, y, 9)
            p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="4.1" '
                  f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="91" y="38" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


if __name__ == "__main__":
    facts()
    stamp()
    kit()
    tiles()
    activity()
    whos_who()
    tail_lint()
    import alt_text  # noqa: E402
    alt_text.apply(HERE)
    print("comic pages written")
