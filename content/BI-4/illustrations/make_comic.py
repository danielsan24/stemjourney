#!/usr/bin/env python3
"""BI-4 comic script (14-page booklet: tools/booklet_format.py BI-4; guide design/COMIC_HOWTO.md; bubble helpers from
content/BI-2/illustrations/make_comic.py, never its content; Luca as in content/AC-1, now the asset luca-*).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp). Characters are <use>s of design/style/assets.svg (facing variants,
never mirrored). The heart cup and the ear cup are CAD renders (make_comic_figs.py). No English words are drawn in the
art: every word is in a bubble, a caption or an fx (L10N); guess cards carry symbols only (arrow down, equals sign,
arrow up: their shapes differ); the Logbook pages carry drawings and bars, never words or digits.

Held on every panel (script.md): the ear cup rests on the outside of an ear (never at or in the ear canal: the cup is
drawn beside the ear, its rim outside); the tube hangs free and is never round a neck or near a mouth; the person
listened to holds the heart cup on their own chest, over their clothes; nobody knocks on a cup or speaks into one;
nobody holds the listener while moving. Before page 11 no picture shows beat marks, two rows of different length, a
filled table or a racing heart. Pia's hearing aid stays on her left ear; she listens with her right ear.

Run: .venv/bin/python content/BI-4/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import comic as _comic  # noqa: E402
from comic import ComicPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WALL, TILE = "#eef0e4", "#d9dcc6"
TABLE, TABLE_D = "#c99a63", "#9c7244"
WATERC = "#cfe6f7"
WOOD, WOOD_D = "#d7b48a", "#9c7244"
CLOTH, CLOTH_D = "#e8c99b", "#b98f5a"     # the giant puppet's cloth
TXT = 4.6
HEARTC, EARC, TUBEC = "#f08c7a", "#8fc3e8", "#e9eef2"
JUMPER, JUMPER_D = "#c9a7d8", "#9b78ad"


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def kitchen(p, table=100.0, window=True, wx=None):
    """the Kitchen Lab: wall with a tile band, a bright window with its inside sill (Coil's place)"""
    w = p.w
    p.tint(WALL)
    o = [f'<rect x="0" y="{table - 20:.2f}" width="{w:.2f}" height="20" fill="{TILE}"/>']
    for i in range(int(w / 6) + 1):
        o.append(f'<path d="M{i * 6:.2f},{table - 20:.2f} v20" stroke="#c3c7ad" stroke-width="0.3"/>')
    x0 = None
    if window:
        x0 = (w - 34) if wx is None else wx
        o.append(f'<rect x="{x0:.2f}" y="8" width="28" height="30" fill="#e3f2fb" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{x0 + 14:.2f},8 v30 M{x0:.2f},23 h28" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{x0 - 2:.2f}" y="38" width="32" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))
    return (x0 + 6) if window else None


def table_top(p, y):
    p.raw(f'<rect x="0" y="{y:.2f}" width="{p.w:.2f}" height="{p.h - y + 2:.2f}" fill="{TABLE}" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M0,{y + 4:.2f} H{p.w:.2f}" stroke="{TABLE_D}" stroke-width="0.8"/>')


def img_at(p, name, cx, cy, w):
    """a CAD render centred on (cx, cy), w wide"""
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, cy - hh / 2, w=ww)
    return (cx - ww / 2, cy - hh / 2, ww, hh)


def sym_pt(x, base, h, ux, uy, lift=0.0):
    """a point of a character symbol (units 0..200, feet at 190) in panel mm"""
    k = h / 200.0
    return x - 100 * k + ux * k, base - 190 * k + (uy - lift) * k


# hand points of the poses used here (symbol units, read from design/style/assets.svg; the -l / -r variants differ)
HANDS = {("teo", "build"): [(89, 141), (111, 141)], ("pia", "build"): [(89, 125), (111, 125)],
         ("pia", "cheer"): [(68, 68), (132, 68)], ("ines", "ask", "r"): [(74, 128), (140, 62)], ("ines", "ask"): [(74, 128), (140, 62)],
         ("ines", "ask", "l"): [(126, 128), (60, 62)], ("ines", "stand"): [(74, 128), (126, 128)],
         ("ines", "talk", "l"): [(126, 128), (58, 80)], ("mira", "build"): [(89, 121), (111, 121)],
         ("rosa", "talk", "r"): [(75, 131), (135, 85)], ("rosa", "stand"): [(75, 131), (125, 131)],
         ("pia", "surprised", "l"): [(52, 111), (148, 111)], ("mira", "talk", "l"): [(124, 140), (66, 92)]}


def hand(who, pose, i, x, base, h, face=None):
    ux, uy = HANDS.get((who, pose, face)) or HANDS[(who, pose)]
    ux, uy = (HANDS.get((who, pose, face)) or HANDS[(who, pose)])[i]
    return sym_pt(x, base, h, ux, uy)


def tube(pts, w=1.3):
    """the soft tube between the cups, hanging free"""
    import cadfig as C
    return C.tube_path(pts, w)


# ---------------------------------------------------------------- bubble tails (CH-1's say / tail_lint, unchanged)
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


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(22, 26, 30, 34, 38, 42), below=None, low=4.0, dy=0.0, dx=0.0):
    """a bubble: placed at (x, y); or, when x is a side ('l' / 'r') and y a width, beside the face (sb); or searched"""
    if isinstance(x, str):
        return sb(p, who, text, x, y, dy=dy, dx=dx, avoid=avoid)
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
                over = 14.0 if abs(cx - mx) < ww / 2 + 2 else 0.0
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
    if low < 16.0:
        return say(p, who, text, avoid=avoid, widths=widths, below=below, low=low + 6.0)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


def beside(p, who, text, side, w, dy=0.0, dx=0.0):
    """(x, y) of a bubble BESIDE the speaker's face (side 'l' or 'r'), its lower part level with the mouth (BI-2)"""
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
    return x, y


def sb(p, who, text, side, w, dy=0.0, dx=0.0, avoid=()):
    """a bubble beside the face: the first of a small search around (side, w, dy, dx) that keeps its tail at the mouth,
    covers no face, overlaps no bubble, caption or avoid box and stays inside the panel"""
    from comic import wrap, BUBBLE_MM
    taken = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    taken += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions] + list(avoid)
    faces = [f for ch in p.chars for f in ch["faces"]]
    c = [c for c in p.chars if c["who"] == who][-1]
    tries = []
    for s in ((side, "l" if side == "r" else "r")):
        for ww in (w, w - 4, w + 4, w + 8, w - 6, w + 12):
            for ddy in [dy + k * 3 for k in (0, -1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6, -7, -8, -9, -10, -11, -12)]:
                for ddx in (dx, dx + 3, dx - 3, dx + 6, dx - 6, dx + 10, dx - 10, dx - 14):
                    tries.append((ww, s, ddy, ddx))
    why = {}
    for ww, s, ddy, ddx in tries:
        x, y = beside(p, who, text, s, ww, ddy, ddx)
        lines = wrap(text, ww - 5, BUBBLE_MM)
        if len(lines) > 4:
            continue
        hh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
        R = (x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2)
        if R[0] < 0.8 or R[1] < 0.8 or R[2] > p.w - 0.8 or R[3] > p.h - 0.8:
            why["edge"] = why.get("edge", 0) + 1
            continue
        if any(R[0] < q[2] + 1 and q[0] < R[2] + 1 and R[1] < q[3] + 1 and q[1] < R[3] + 1 for q in taken):
            why["taken"] = why.get("taken", 0) + 1
            continue
        if any(math.hypot(min(max(fx, R[0]), R[2]) - fx, min(max(fy, R[1]), R[3]) - fy) < fr * 1.05 for fx, fy, fr in faces):
            why["face"] = why.get("face", 0) + 1
            continue
        tip, r = _tip(c, x, y)
        if tip is None or r > TAIL_MAX - 0.08:
            why["tail"] = why.get("tail", 0) + 1
            continue
        if any(_seg_rect(x, y, tip[0], tip[1], q) for q in taken):
            why["cross"] = why.get("cross", 0) + 1
            continue
        return say(p, who, text, x, y, w=ww)
    print(f"  sb: no place for {who}: {text!r}; falling back {why} mouth={c['mouth']} faces={c['faces']} panel={p.w:.0f}x{p.h:.0f}")
    return say(p, who, text, *beside(p, who, text, side, w, dy, dx), w=w)


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


def luca(p, pose, face, x, base, h):
    """Luca (asset luca-<pose>[-<face>]); his head and mouth for the bubble tails (AC-1 make_comic.luca geometry)"""
    sid = f"luca-{pose}" + (f"-{face}" if face and pose == "stand" else "")
    k = h / 200.0
    left, top = x - 100 * k, base - 190 * k
    p.layers.append(("use", sid, left, top, 200 * k, h))
    g = {"l": -1, "r": 1}.get(face, 0) if pose == "stand" else 0
    p.chars.append(dict(who="luca", sid=sid, mouth=(left + (100 + g * 5) * k, top + 86 * k),
                        face=(left + (100 + g * 3) * k, top + 66 * k, 34 * k), faces=[(left + (100 + g * 3) * k, top + 66 * k, 34 * k)]))


# ---------------------------------------------------------------- props, drawn flat
def drum(x, base, s=1.0, hand_over=False):
    """Pia's yoghurt-pot drum: a pot with cling film tied over its top"""
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.45 / s:.3f}" stroke-linejoin="round">'
         f'<path d="M-5,-9 L5,-9 L4,0 L-4,0 Z" fill="#ffffff"/><path d="M-4.6,-6 L4.6,-6" stroke="{SKY}" stroke-width="{0.8 / s:.3f}"/>'
         f'<ellipse cx="0" cy="-9" rx="5.6" ry="1.4" fill="#e3f2fb"/><path d="M-5.4,-8.2 L5.4,-8.2" stroke="{CORAL}" stroke-width="{0.6 / s:.3f}"/></g>')
    return o


def beats(x, y, n, w, colour=CORAL):
    """n short beat marks over w mm (after page 11 only)"""
    return "".join(f'<path d="M{x + (i + 0.5) * w / n - 0.5:.2f},{y:.2f} v-2.4 M{x + (i + 0.5) * w / n + 0.5:.2f},{y:.2f} v-1.6" '
                   f'stroke="{colour}" stroke-width="0.6" stroke-linecap="round"/>' for i in range(n))


def giant(x, base, h, pose="sit"):
    """the big cloth giant puppet: soft arms and legs, a friendly face, a red paper heart sewn on its chest.
    pose: carry (lying along x, feet to the left), sit, dance (arms flying, one knee up), rest (sitting, head down)"""
    k = h / 100.0
    st = f'stroke="{INK}" stroke-width="{0.5 / k:.3f}" stroke-linejoin="round" stroke-linecap="round"'
    heart = '<path d="M-3,-62 c0,-3 4,-3 4,0 c0,-3 4,-3 4,0 c0,3 -4,5 -4,7 c0,-2 -4,-4 -4,-7 Z" fill="#d4553a" transform="translate(-1,0)"/>'
    limb = lambda d, wdt=7: (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{wdt + 1.2:.1f}" stroke-linecap="round"/>'
                             f'<path d="{d}" fill="none" stroke="{CLOTH}" stroke-width="{wdt:.1f}" stroke-linecap="round"/>')
    if pose == "dance":
        arms = limb("M-10,-70 Q-24,-84 -30,-98") + limb("M10,-70 Q26,-80 30,-96")
        legs = limb("M-6,-40 Q-9,-20 -10,-2") + limb("M6,-40 Q18,-30 14,-16")
        head_y, tilt = -88, -8
    elif pose in ("sit", "rest"):
        arms = limb("M-10,-70 Q-18,-56 -16,-44") + limb("M10,-70 Q18,-56 16,-44")
        legs = limb("M-6,-40 Q-6,-34 -18,-34 Q-22,-20 -22,-4") + limb("M6,-40 Q6,-34 18,-34 Q22,-20 22,-4")
        head_y, tilt = (-84, 0) if pose == "sit" else (-80, 18)
    else:   # carry: drawn upright here, rotated as a whole below
        arms = limb("M-10,-70 Q-20,-60 -22,-48") + limb("M10,-70 Q20,-60 22,-48")
        legs = limb("M-6,-40 Q-7,-20 -8,-2") + limb("M6,-40 Q7,-20 8,-2")
        head_y, tilt = -88, 0
    body = (f'<path d="M-12,-76 Q0,-80 12,-76 L13,-40 Q0,-34 -13,-40 Z" fill="{CLOTH}" {st}/>'
            f'<path d="M-9,-46 h18" stroke="{CLOTH_D}" stroke-width="{0.5 / k:.3f}"/>')
    face = (f'<g transform="translate(0,{head_y}) rotate({tilt})"><circle cx="0" cy="0" r="11" fill="{CLOTH}" {st}/>'
            f'<path d="M-10,-4 Q-6,-14 0,-12 Q6,-14 10,-4 Q6,-9 0,-8 Q-6,-9 -10,-4 Z" fill="#8a5a3c" {st}/>'
            + ('<path d="M-5,1 q2,-2 4,0 M1,1 q2,-2 4,0" fill="none" stroke="#1f2328" stroke-width="1"/>' if pose == "rest" else
               '<circle cx="-4" cy="0" r="1.4" fill="#1f2328"/><circle cx="4" cy="0" r="1.4" fill="#1f2328"/>')
            + '<path d="M-3.4,4.6 q3.4,3 6.8,0" fill="none" stroke="#1f2328" stroke-width="0.9"/>'
            '<circle cx="-6.6" cy="3" r="1.6" fill="#f0a08a"/><circle cx="6.6" cy="3" r="1.6" fill="#f0a08a"/></g>')
    g = legs + arms + body + heart + face
    if pose == "carry":
        return f'<g transform="translate({x:.2f},{base:.2f}) rotate(-78) scale({k:.3f})">{g}</g>'
    return f'<g transform="translate({x:.2f},{base:.2f}) scale({k:.3f})">{g}</g>'


def chair(x, base, s=1.0, back="r"):
    """a steady chair seen from the front-side, seat at base - 9 s, its back on side back"""
    bx = 9.0 if back == "r" else -9.0
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.5 / s:.3f}" stroke-linejoin="round">'
            f'<rect x="{bx - 1:.1f}" y="-24" width="2.2" height="24" fill="{WOOD}"/>'
            f'<rect x="-10" y="-10.5" width="20" height="2.6" fill="{WOOD}"/>'
            f'<rect x="-9.4" y="-8" width="2" height="8" fill="{WOOD_D}"/><rect x="7.4" y="-8" width="2" height="8" fill="{WOOD_D}"/></g>')


def logbook(x, y, w, h, inner="", rot=-3):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="-1.2" y="-1.2" width="{w + 2.4:.2f}" height="{h + 2.4:.2f}" rx="1.2" '
            f'fill="{SUN}" stroke="{INK}" stroke-width="0.5"/><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<path d="M{w / 2:.2f},0 V{h:.2f}" stroke="{MIST}" stroke-width="0.3"/>{inner}</g>')


def gcard(x, y, w, kind, rot=0):
    """a guess card held up: symbols only, their shapes differ (arrow down, equals sign, arrow up)"""
    h = w * 0.8
    col = {"faster": SKY, "same": LEAF, "slower": CORAL}[kind]
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
         f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>')
    cx, cy, L, hs = w / 2, h / 2, h * 0.32, w * 0.2
    if kind == "same":
        o += (f'<rect x="{cx - w * 0.3:.2f}" y="{cy - h * 0.2:.2f}" width="{w * 0.6:.2f}" height="{h * 0.13:.2f}" fill="{col}"/>'
              f'<rect x="{cx - w * 0.3:.2f}" y="{cy + h * 0.07:.2f}" width="{w * 0.6:.2f}" height="{h * 0.13:.2f}" fill="{col}"/>')
        return o + "</g>"
    x0, y0, x1, y1 = (cx, cy + L, cx, cy - L) if kind == "faster" else (cx, cy - L, cx, cy + L)
    uy = -1 if kind == "faster" else 1
    by = y1 - uy * hs
    o += f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{by:.2f}" stroke="{col}" stroke-width="{w * 0.08:.2f}"/>'
    o += f'<path d="M{x1:.2f},{y1:.2f} L{x1 - hs * 0.7:.2f},{by:.2f} L{x1 + hs * 0.7:.2f},{by:.2f} Z" fill="{col}"/>'
    return o + "</g>"


def jumper_on(x, base, h):
    """a thick knitted jumper over Teo's T-shirt (his torso in symbol units: 70..130 x 104..160)"""
    k = h / 200.0
    left, top = x - 100 * k, base - 190 * k
    P = lambda ux, uy: (left + ux * k, top + uy * k)
    a, b = P(68, 104), P(132, 162)
    b = (b[0], min(b[1], TY))
    o = (f'<rect x="{a[0]:.2f}" y="{a[1]:.2f}" width="{b[0] - a[0]:.2f}" height="{b[1] - a[1]:.2f}" rx="{6 * k:.2f}" fill="{JUMPER}" '
         f'stroke="{INK}" stroke-width="0.45"/>')
    for j in range(int((b[1] - a[1]) / 2.2)):
        yy = a[1] + 1.4 + j * 2.2
        for i in range(int((b[0] - a[0]) / 2.0)):
            xx = a[0] + 1.0 + i * 2.0
            o += f'<path d="M{xx:.2f},{yy:.2f} l0.5,1 l0.5,-1" fill="none" stroke="{JUMPER_D}" stroke-width="0.25"/>'
    return o


TY = 100.0
INES = "Signora Ines is in the room, within reach."


def scene(p, chars, table=TY, coil=None, window=True):
    sill = kitchen(p, table=table, window=window)
    for who, pose, face, x, h in chars:
        p.char(who, pose, face, x=x, base=table + h * 0.2, h=h)
    if coil and sill is not None:
        p.coil(coil, x=sill + 4, base=38.0, h=8, face="l")
    table_top(p, table)


def humroom(p, ground=112.0):
    p.bg("humroom", pan=0.3, zoom=1.0)


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=226, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("Pia's kitchen, the Kitchen Lab. Teo sits quite still behind the table, both hands flat on his chest, eyes "
                    "wide; he is not out of breath. Pia, at the table, ties cling film over a yoghurt pot to make a drum. No "
                    "marks round Teo's chest.")
scene(p, [("teo", "build", "r", 22, 60), ("pia", "build", "l", 66, 52)])
# stage 4: Teo holds nothing here; the build-pose gadget is covered by his shirt and both hands lie flat on his chest
_k = 60 / 200.0
_l, _t = 22 - 100 * _k, TY + 60 * 0.2 - 190 * _k
_pt = lambda ux, uy: (_l + ux * _k, _t + uy * _k)
_sx, _sy = _pt(84, 131)
p.raw(f'<rect x="{_sx:.2f}" y="{_sy:.2f}" width="{32 * _k:.2f}" height="{19 * _k:.2f}" fill="#794ea2"/>')
for _ux in (91, 109):
    _hx, _hy = _pt(_ux, 126)
    p.raw(f'<ellipse cx="{_hx:.2f}" cy="{_hy:.2f}" rx="{8.5 * _k:.2f}" ry="{6 * _k:.2f}" fill="#6f4a33" stroke="{INK}" stroke-width="0.4"/>')
hx, hy = hand("pia", "build", 0, 66, TY + 52 * 0.2, 52)
p.raw(drum(hx + 2, TY + 9, 1.1))
p.caption("Teo sits still in Pia's kitchen.", w=44, x=2, y=2.5)
say(p, "teo", "Something thumps in here!")

p = pg.panel(1).alt("The kitchen door. Signora Rosa and Luca walk in carrying a big cloth giant puppet between them: soft arms "
                    "and legs, a friendly face, a red paper heart sewn on its chest. The giant's feet drag on the floor.")
p.tint(WALL)
p.raw(f'<rect x="56" y="14" width="30" height="100" fill="#cfa77b" stroke="{INK}" stroke-width="0.6"/><circle cx="60" cy="66" r="1.3" fill="{INK}"/>'
      f'<rect x="0" y="112" width="{p.w:.2f}" height="20" fill="#e2d3b8"/>')
p.char("rosa", "stand", "r", x=14, base=124, h=74)
luca(p, "stand", "l", 76, 124, 46)
p.raw(f'<g transform="translate(46,104) rotate(-80)">' + giant(0, 26, 48, "carry").replace("rotate(-78)", "rotate(0)") + "</g>")
p.caption("Signora Rosa and Luca bring a giant puppet.", w=50, x=2, y=2.5)
say(p, "rosa", "It's for tonight's show!", avoid=[(16, 70, 74, 116)])

p = pg.panel(2).alt("The giant sits on a chair, held up by Signora Rosa from behind with both hands. Luca stands beside it, "
                    "acting the show for the others.")
kitchen(p, table=TY, window=False)
luca(p, "stand", "r", 14, 124, 56)
p.char("rosa", "stand", "l", x=74, base=108, h=66)
p.raw(chair(62, 124, 1.6))
p.raw(giant(62, 110, 50, "sit"))
say(p, "luca", "The giant sits, dances, then rests.", "r", 30, dy=-20)
say(p, "luca", "I'll check with my own heart!", "r", 28, dy=4)

p = pg.panel(3).alt("Pia holds the yoghurt-pot drum, her other hand lifted above it, not moving: she does not know what to "
                    "play. Mira, her Logbook open on an empty page, holds up three fingers. The giant sits behind them.")
kitchen(p, table=TY, window=False)
p.raw(chair(60, 86, 1.0) + giant(60, 76, 32, "sit"))
p.char("pia", "talk", "r", x=36, base=124, h=54)
p.char("mira", "talk", "l", x=80, base=124, h=58)
dx, dy = sym_pt(36, 124, 54, 72, 140)
p.raw(drum(dx + 2.6, dy + 2.0, 1.1))
say(p, "pia", "My drum plays its heartbeat. But how?", "l", 28, dy=-6)
say(p, "mira", "Three scenes. Does the drumbeat change?", "l", 30, dy=6)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Mira's Logbook lies open on a drawing: a pot, a tube and a pot of water with bubbles. Mira taps the drawn "
                    "tube. Teo and Pia look. Signora Ines at the table.")
scene(p, [("mira", "point", "r", 14, 56), ("teo", "stand", "l", 58, 54), ("pia", "stand", "l", 72, 48), ("ines", "stand", "l", 86, 60)])
inner = (f'<path d="M3,10 L4,4 L9,4 L10,10 Z" fill="#f3e3c3" stroke="{INK}" stroke-width="0.3"/>'
         f'<path d="M7,4 Q8,0 14,1 Q18,2 18,6" fill="none" stroke="{MIST}" stroke-width="0.7"/>'
         f'<path d="M15,10 L15.6,5 L21,5 L21.6,10 Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>'
         f'<circle cx="18" cy="7.6" r="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/><circle cx="19.4" cy="6.4" r="0.5" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/>')
hx, hy = sym_pt(14, TY + 56 * 0.2, 56, 156, 98)
p.raw(logbook(hx + 1, TY + 1, 24, 12, inner, rot=-8))
p.caption("A tube carried the yeast's bubbles from the pot into the water.", w=60, x=2, y=2.5)
say(p, "mira", "Could a tube carry a sound too?", avoid=[(hx - 6, TY - 2, hx + 22, TY + 16)])

p = pg.panel(1).alt("Signora Ines lays three things on the table: the heart cup (CAD render, bigger, with a ring groove), the "
                    "ear cup (CAD render, smaller, plain) and a new, clean tube, coiled. Pia claps her hands together, "
                    "seeing the idea. Teo looks.")
scene(p, [("pia", "cheer", "r", 14, 50), ("ines", "talk", "l", 80, 64)])
img_at(p, "cad-heart.svg", 48, TY + 6, 11)
img_at(p, "cad-ear.svg", 62, TY + 7, 8.5)
p.raw(f'<ellipse cx="55" cy="{TY + 15:.2f}" rx="7" ry="2.6" fill="none" stroke="{INK}" stroke-width="1.9"/>'
      f'<ellipse cx="55" cy="{TY + 15:.2f}" rx="7" ry="2.6" fill="none" stroke="{TUBEC}" stroke-width="1.1"/>')
AV = [(40, TY - 2, 70, TY + 20)]
say(p, "ines", "What could these three do?", "l", 28, dy=-14, avoid=AV)
say(p, "pia", "A heartbeat listener!", "r", 24, dy=-4, avoid=AV)

p = pg.panel(2).alt("The listener is built. Signora Ines holds the ear cup (CAD render) beside her own ear, resting on the "
                    "outside, and lifts one eyebrow; the tube hangs free down to the heart cup on the table. Pia lifts a "
                    "finger: she knows the answer.")
scene(p, [("pia", "talk", "r", 14, 52), ("ines", "ask", None, 62, 70)])
ib = TY + 70 * 0.2
ex, ey = sym_pt(62, ib, 70, 129, 52)
img_at(p, "cad-heart.svg", 78, TY + 7, 10)
p.raw(tube([(ex + 1.0, ey + 2.6), (ex + 4, ey + 14), (ex + 8, TY - 4), (76, TY + 5)]))
img_at(p, "cad-ear-side.svg", ex, ey, 3.4)
say(p, "ines", "Outside the ear. And before you listen?", "l", 26, dy=-8, avoid=[(ex - 3, ey - 10, ex + 12, TY)])
say(p, "pia", "I ask first, Signora Ines!", "r", 24, dy=0, avoid=[(ex - 3, ey - 10, ex + 12, TY)])

p = pg.panel(3).alt("Pia looks at Teo and waits, the ear cup (CAD render) low in her hands; the tube hangs free to the heart "
                    "cup on the table. Teo nods with a big smile. Mira holds her Logbook. Coil sits on the table edge. A "
                    "folded damp kitchen roll lies by the cups. The giant watches from its chair by the window.")
kitchen(p, table=TY)
p.raw(chair(78, TY - 4, 1.0) + giant(78, TY - 14, 30, "sit"))
for who, pose, face, x, h in (("pia", "build", "r", 14, 52), ("teo", "cheer", "l", 40, 56), ("mira", "talk", "l", 60, 56)):
    p.char(who, pose, face, x=x, base=TY + h * 0.2, h=h)
table_top(p, TY)
hx, hy = hand("pia", "build", 1, 14, TY + 52 * 0.2, 52)
img_at(p, "cad-ear.svg", hx - 1.5, hy, 5.6)
img_at(p, "cad-heart.svg", 30, TY + 8, 10)
p.raw(tube([(hx - 1, hy + 2), (hx + 2, TY + 6), (24, TY + 9), (27, TY + 8)]))
p.raw(f'<rect x="40" y="{TY + 6:.2f}" width="9" height="4" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
      f'<path d="M41,{TY + 8:.2f} h7" stroke="#cfe0f0" stroke-width="0.5"/>')
p.coil("idle", x=74, base=TY + 12, h=8, face="l")
p.caption("The plan: sit, count. Dance, count. Rest, count.", w=60, x=2, y=2.5)
say(p, "pia", "May I listen to your heart?")
say(p, "teo", "Yes! Ready, Mira?")
p.caption("Coil the snail waits.", w=48, x=36, y=p.h - 10.5)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=168, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
T6 = H6 - 18
p = pg.panel(0).alt("Pia reaches for the listener (CAD render) lying on the table. Teo holds up one flat hand like a stop "
                    "sign. Signora Ines asks, hands in her pockets.")
scene(p, [("pia", "point", "r", 14, 50), ("teo", "talk", "l", 58, 52), ("ines", "stand", "l", 82, 58)], table=T6, window=False)
fr = img_at(p, "cad-listener.svg", 38, T6 + 7, 26)
AV = [(fr[0], fr[1], fr[0] + fr[2], fr[1] + fr[3])]
say(p, "teo", "Wait! Guess first!", avoid=AV)
say(p, "ines", "After the dance, what will the heart do?", avoid=AV)

p = pg.panel(1).alt("Teo holds up a guess card with an arrow that points up. In a small thought bubble: the stairs of the "
                    "house. Signora Ines listens.")
scene(p, [("teo", "build", "r", 26, 54)], table=T6, window=False)
cx, cy = hand("teo", "build", 0, 26, T6 + 54 * 0.2, 54)
p.raw(gcard(cx - 1, cy - 4.5, 13, "faster"))
p.raw(f'<circle cx="76" cy="13" r="9" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M69,18 h3.5 v-3.5 h3.5 v-3.5 h3.5 v-3.5 h3.5" fill="none" stroke="{INK}" stroke-width="0.9"/>'
      f'<circle cx="64" cy="25" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><circle cx="60" cy="29" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
AV = [(cx - 2, cy - 6, cx + 13, cy + 6), (58, 2, 88, 31)]
say(p, "teo", "My guess: faster.", 52.0, 44.0, w=26)
say(p, "teo", "I puff quickly after the stairs.", 58.0, 64.0, w=34)

p = pg.panel(2).alt("Mira holds up a card with an equals sign; the kitchen clock hangs on the wall behind her. Pia holds up a "
                    "card with an arrow that points down; she rubs her knee.")
p.tint(WALL)
p.raw(f'<rect x="0" y="{T6 - 20:.2f}" width="{p.w:.2f}" height="20" fill="{TILE}"/>'
      f'<circle cx="12" cy="44" r="6" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/><path d="M12,44 v-4.2 M12,44 h3" stroke="{INK}" stroke-width="0.6"/>')
for who, pose, face, x, h in (("mira", "build", "r", 34, 46), ("pia", "build", "l", 76, 44)):
    p.char(who, pose, face, x=x, base=T6 + h * 0.2, h=h)
table_top(p, T6)
for who, x, h, kind in (("mira", 34, 46, "same"), ("pia", 76, 44, "slower")):
    cx, cy = hand(who, "build", 0, x, T6 + h * 0.2, h)
    p.raw(gcard(cx - 1, cy - 4, 11, kind))
say(p, "mira", "My guess: the same.", "l", 24, dy=-8)
say(p, "mira", "A clock ticks the same all day.", "r", 26, dy=-14)
say(p, "pia", "My guess: slower.", "l", 22, dy=10)
p.caption("Pia: “My legs go slowly when I am tired.”", w=60, x=p.w - 62, y=p.h - 14)

p = pg.panel(3).alt("Mira, Teo and Pia hold their three fists together, each on their own arm; with the other hand each holds "
                    "their own card: Mira the equals sign, Teo the arrow up, Pia the arrow down. They look out at the reader.")
scene(p, [("mira", "build", "r", 16, 50), ("teo", "build", "r", 44, 52), ("pia", "build", "l", 72, 48)], table=T6, window=False)
for who, x, h, kind in (("mira", 16, 50, "same"), ("teo", 44, 52, "faster"), ("pia", 72, 48, "slower")):
    cx, cy = hand(who, "build", 0 if who != "pia" else 1, x, T6 + h * 0.2, h)
    p.raw(gcard(cx - 5.5, cy - 7, 11, kind))
p.caption("Your turn!", w=30, x=2, y=2.5)
p.fx("Guess-then-Go!", 50.0, 22.0, size=6.4, rot=-6)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The kitchen. Teo, behind the table, wears a thick knitted jumper over his plum T-shirt and holds the heart "
                    "cup (CAD render) on it himself, a little tilted. Pia has just lifted the ear cup from her right ear and "
                    "frowns; her hearing aid is on her left ear. The tube hangs free between them. Signora Ines stands beside "
                    "them with the timer.")
scene(p, [("teo", "build", "r", 18, 58), ("pia", "surprised", "l", 52, 52), ("ines", "stand", "l", 82, 62)])
tb = TY + 58 * 0.2
p.raw(jumper_on(18, tb, 58))
hc = sym_pt(18, tb, 58, 102, 136)
img_at(p, "cad-heart-back.svg", hc[0], hc[1], 8.5)
pb = TY + 52 * 0.2
ph = sym_pt(52, pb, 52, 52, 108)
img_at(p, "cad-ear.svg", ph[0] - 1.0, ph[1] - 3.0, 5.4)
p.raw(tube([(hc[0] + 2.5, hc[1] + 2.5), (32, TY + 9), (ph[0] - 3, TY + 4), (ph[0] - 1, ph[1] - 1)]))
ih = hand("ines", "stand", 0, 82, TY + 62 * 0.2, 62)
p.raw(f'<rect x="{ih[0] - 2.6:.2f}" y="{ih[1] - 3.6:.2f}" width="5.2" height="6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<circle cx="{ih[0]:.2f}" cy="{ih[1] - 0.6:.2f}" r="1.6" fill="none" stroke="{INK}" stroke-width="0.3"/>')
AV = [(hc[0] - 6, hc[1] - 6, hc[0] + 6, TY), (ph[0] - 5, ph[1] - 7, ph[0] + 3, ph[1] + 2)]
say(p, "pia", "Only jumper noise!", "r", 24, dy=-18, avoid=AV)
say(p, "teo", "Again, jumper off!", "r", 22, dy=-12, avoid=AV)

p = pg.panel(1).alt("The jumper hangs over the back of a chair. Teo, in his T-shirt, holds the heart cup (CAD render) flat near "
                    "the middle of his chest, a little to his own left. Pia, with wide, delighted eyes, holds the ear cup on "
                    "the outside of her right ear; two small sound marks, close together, beside it. Signora Ines, at the "
                    "edge, holds the timer.")
kitchen(p, table=TY, window=False)
p.raw(chair(8, TY + 2, 1.2) + f'<path d="M15,{TY - 26:.2f} q-4,0 -4,6 l0,14 h7 l0,-14 q0,-6 -3,-6 Z" fill="{JUMPER}" stroke="{INK}" stroke-width="0.4"/>')
for who, pose, face, x, h in (("teo", "build", "r", 28, 58), ("pia", "cheer", "l", 58, 52), ("ines", "stand", "l", 94, 56)):
    p.char(who, pose, face, x=x, base=TY + h * 0.2, h=h)
table_top(p, TY)
tb = TY + 58 * 0.2
hc = sym_pt(28, tb, 58, 104, 134)
img_at(p, "cad-heart-back.svg", hc[0], hc[1], 8.5)
pb = TY + 52 * 0.2
ear = sym_pt(58, pb, 52, 72, 65, lift=5)
cupc = (ear[0] - 2.2, ear[1] + 0.6)
p.raw(tube([(hc[0] + 2.5, hc[1] + 2.5), (44, TY + 8), (cupc[0] - 4, TY - 4), (cupc[0] - 2.4, cupc[1] + 1.5)]))
img_at(p, "cad-ear-side.svg", cupc[0], cupc[1], 3.4)
p.raw(f'<path d="M{cupc[0] - 4.6:.2f},{cupc[1] - 3:.2f} q-1.6,1.6 0,3.2 M{cupc[0] - 6.2:.2f},{cupc[1] - 4:.2f} q-2.4,2.6 0,5.2" '
      f'fill="none" stroke="{CORAL}" stroke-width="0.6" stroke-linecap="round"/>')
p.caption("T-shirt only. Cup flat.", w=36, x=2, y=2.5)
p.fx("Lub-dub!", 30.0, 24.0, size=5.4, rot=-6)
say(p, "pia", "There! Two sounds, one beat!", 76.0, 64.0, w=20)

p = pg.panel(2).alt("After the dance and the rest. Teo sits behind the table, out of his jumper; his boots and the Looker lie "
                    "together by the wall. Mira's Logbook is open: three bars, short, long, short, for sitting still, just "
                    "after the dance and after the rest. Her rubber hovers over her guess, an equals sign, and stops. "
                    "Signora Ines beside her, the timer in her hand.")
kitchen(p, table=TY, window=False)
p.raw(f'<path d="M4,{TY - 8:.2f} h4 v6 h3 v2.6 h-7 Z M10,{TY - 8:.2f} h4 v6 h3 v2.6 h-7 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
p.prop("prop-looker", 18, TY - 8, 6)
for who, pose, face, x, h in (("teo", "stand", "r", 26, 56), ("mira", "write", "l", 56, 56), ("ines", "stand", "l", 82, 60)):
    p.char(who, pose, face, x=x, base=TY + h * 0.2, h=h)
table_top(p, TY)
inner = (f'<rect x="2" y="2" width="5" height="1.8" fill="{SKY}"/><rect x="2" y="5" width="8.4" height="1.8" fill="{CORAL}"/>'
         f'<rect x="2" y="8" width="5.4" height="1.8" fill="{SKY}"/>'
         f'<rect x="15" y="4" width="6" height="1.2" fill="{LEAF}"/><rect x="15" y="6.4" width="6" height="1.2" fill="{LEAF}"/>')
p.raw(logbook(40, TY + 3, 24, 11, inner))
p.raw(f'<rect x="57" y="{TY + 1:.2f}" width="5" height="3" rx="0.8" fill="#f2a6a6" stroke="{INK}" stroke-width="0.35" transform="rotate(-15 59 {TY + 2:.2f})"/>')
p.caption("Teo's counts: still 21, just after 30, rested 22.", w=50, x=2, y=2.5)
say(p, "ines", "What did it teach you?", "l", 26, dy=-34, avoid=[(38, TY - 2, 66, TY + 16)])
say(p, "mira", "Not a clock! I keep my wrong guess.", "l", 28, dy=2, avoid=[(38, TY - 2, 66, TY + 16)])

p = pg.panel(3).alt("Teo explains with both arms up wide. Pia looks at her own card, the arrow down, and laughs. Mira copies the "
                    "equals sign onto a Logbook page for her best wrong guesses, under a star. " + INES)
scene(p, [("teo", "cheer", "r", 12, 52), ("pia", "build", "l", 52, 46), ("mira", "write", "l", 84, 46)], window=False)
cx, cy = hand("pia", "build", 1, 52, TY + 46 * 0.2, 46)
p.raw(gcard(cx - 7, cy - 8, 11, "slower"))
p.raw(logbook(64, TY + 4, 20, 10, f'<path d="M3,3 l1,2 l2,0.2 l-1.6,1.3 l0.6,2 l-2,-1.2 l-2,1.2 l0.6,-2 l-1.6,-1.3 l2,-0.2 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.2" transform="translate(1,0)"/>'
                                  f'<rect x="12" y="3.6" width="6" height="1.1" fill="{LEAF}"/><rect x="12" y="5.8" width="6" height="1.1" fill="{LEAF}"/>'))
say(p, "teo", "I danced. My body needed more blood.", 36.0, 58.0, w=28)
say(p, "pia", "So it beat faster, not slower!", 70.0, 58.0, w=28)
say(p, "teo", "Then I rested. It slowed down.", 36.0, 98.0, w=26)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("Evening, the show in the Hum Room (the basement workshop): a clear floor, the printer off, no tools in "
                    "reach (the tools hang high on the wall board), lamps on. One scene: the giant dances, arms flying; Pia's hands "
                    "are a blur on her pot drum, with many beat marks close together above it. Mira holds the Logbook open for Pia.")
p.bg("humroom", pan=0.0, zoom=1.0)
p.raw(giant(24, 124, 52, "dance"))   # fix-r8-BI-4-r1 (D r1 #3): one scene per panel, no split
p.char("pia", "build", "l", x=60, base=128, h=48)
d2 = hand("pia", "build", 0, 60, 128, 48)
p.raw(drum(d2[0] + 2.0, d2[1] + 6.0, 0.65) + beats(d2[0] - 30.0, d2[1] + 2.0, 9, 26))
p.raw(f'<path d="M{d2[0] - 3:.2f},{d2[1] - 1:.2f} l-2,-1 M{d2[0] - 3:.2f},{d2[1] + 1.4:.2f} l-2.4,0" stroke="{INK}" stroke-width="0.4"/>')
p.char("mira", "talk", "l", x=84, base=128, h=40)
p.caption("The giant dances: the drum goes fast.", w=50, x=2, y=2.5)
p.fx("Boom!", 14.0, 40.0, size=6.0, rot=-8)
say(p, "pia", "Just like Teo's counts! And yours?", 52.0, 52.0, w=28)

p = pg.panel(1).alt("The giant rests on its chair, head down. Pia drums gently. Luca, in front, sits on the floor after "
                    "dancing along, beaming; Signora Rosa claps. The tools hang high on the wall board, out of reach. A few beat marks over the drum.")
p.bg("humroom", pan=0.7, zoom=1.0)
p.raw(chair(24, 104, 1.6) + giant(24, 92, 50, "rest"))
p.char("rosa", "cheer", "l", x=80, base=124, h=66)
p.char("pia", "build", "l", x=56, base=124, h=50)
d3 = hand("pia", "build", 0, 56, 124, 50)
p.raw(drum(d3[0] + 2.0, d3[1] + 6.0, 0.75) + beats(d3[0] + 6.0, d3[1] + 2.0, 3, 12))
luca(p, "sit", None, 40, 128, 36)
p.caption("The giant rests: the drum slows down again.", w=50, x=2, y=2.5)
say(p, "luca", "I danced too. It's right!", 14.0, 114.0, w=24)

p = pg.panel(2).alt("The big journey map on the Hum Room wall. Six drawn marks in a row in their circles: a cabbage, a drop, a "
                    "pen, a bean, a yeast pot with bubbles, a heart. Mira points along them; Teo and Coil, last on the map's "
                    "edge, look.")
p.bg("mapwall", pan=0.5, zoom=1.0)
marks = [
    f'<circle cx="0" cy="0" r="3" fill="#7fbf6a" stroke="{INK}" stroke-width="0.3"/><path d="M-2,0 q2,-2 4,0" fill="none" stroke="#3c7a33" stroke-width="0.3"/>',
    f'<path d="M0,-3 Q3,1 0,3 Q-3,1 0,-3 Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>',
    f'<path d="M-3,2.4 L2,-2.6 L3,-1.6 L-2,3.4 Z" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>',
    f'<ellipse cx="0" cy="0" rx="3" ry="1.9" fill="#e8d3a6" stroke="{INK}" stroke-width="0.3"/>',
    f'<path d="M-2.4,3 L-2.8,-2 L2.8,-2 L2.4,3 Z" fill="#f3e3c3" stroke="{INK}" stroke-width="0.3"/><circle cx="0" cy="-3.2" r="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/><circle cx="1.6" cy="-4.2" r="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/>',
    f'<path d="M-2.6,-1 c0,-2 2.6,-2 2.6,0 c0,-2 2.6,-2 2.6,0 c0,2 -2.6,3.4 -2.6,4.2 c0,-0.8 -2.6,-2.2 -2.6,-4.2 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>']
for i, m in enumerate(marks):
    x = 12 + i * 12.6
    p.raw(f'<circle cx="{x:.2f}" cy="40" r="5.4" fill="#fff1c2" stroke="{INK}" stroke-width="0.5"/><g transform="translate({x:.2f},40)">{m}</g>')
    if i:
        p.raw(f'<path d="M{x - 7.2:.2f},40 h1.8" stroke="{CORAL}" stroke-width="0.8" stroke-dasharray="0.8 0.6"/>')
p.coil("idle", x=86, base=46, h=6, face="l")
p.char("mira", "point", "r", x=16, base=126, h=60)
p.char("teo", "stand", "l", x=66, base=126, h=58)
p.caption("Back in the Hum Room, the map has six Kitchen Lab marks.", w=56, x=2, y=2.5)
say(p, "mira", "Cabbage, drop, pen, bean, yeast, heart!", avoid=[(4, 32, 84, 50)])

p = pg.panel(3).alt("The roof terrace in morning light, behind a tall railing; the children stand in the middle, away from the "
                    "railing, with Signora Ines. She holds the magnet wand in one hand and a bowl with a little water in the "
                    "other. Coil on the bowl's rim, antennae in a question mark.")
p.tint("#dff0fb")
p.raw(f'<rect x="0" y="80" width="{p.w:.2f}" height="50" fill="#d9d2c3"/>'
      + "".join(f'<path d="M{i * 6 + 2:.2f},44 V80" stroke="{INK}" stroke-width="0.6"/>' for i in range(15))
      + f'<path d="M0,44 H{p.w:.2f} M0,62 H{p.w:.2f}" stroke="{INK}" stroke-width="1.0"/>'
      f'<circle cx="74" cy="18" r="7" fill="#ffe08a" stroke="{INK}" stroke-width="0.4"/>')
for who, pose, face, x, h in (("mira", "stand", "r", 10, 50), ("teo", "stand", "r", 24, 52), ("pia", "stand", "r", 37, 48),
                              ("ines", "ask", "l", 60, 64)):
    p.char(who, pose, face, x=x, base=124, h=h)
wx, wy = hand("ines", "ask", 1, 60, 124, 64, face="l")
bx, by = hand("ines", "ask", 0, 60, 124, 64, face="l")
p.raw(f'<path d="M{wx:.2f},{wy:.2f} l-5,-8" stroke="{CORAL}" stroke-width="1.4" stroke-linecap="round"/><path d="M{wx - 4.2:.2f},{wy - 6.6:.2f} l-1,-1.6" stroke="#c9ced4" stroke-width="1.4" stroke-linecap="round"/>'
      f'<path d="M{bx - 6:.2f},{by - 1:.2f} q6,6 12,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><path d="M{bx - 4.6:.2f},{by + 0.4:.2f} q4.6,2.6 9.2,0" fill="none" stroke="{SKY}" stroke-width="0.5"/>')
p.coil("question", x=bx + 4, base=by - 0.6, h=5.5, face="l")
p.caption("Next morning, on the roof terrace.", w=44, x=2, y=2.5)
say(p, "ines", "Which way is north?", 79.0, 72.0, w=18)
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Pia's kitchen table. The listener lies on it (CAD render): the heart cup and the ear cup joined by the "
                        "tube in a loose loop. Beside the table sits the giant cloth puppet, its head above the table, and a "
                        "yoghurt-pot drum stands on the table. Mira, Teo, Pia and Luca lean in, curious; Coil on the table. "
                        "No beat marks, no numbers, nobody dancing.")
    kitchen(p, table=92.0)
    p.raw(chair(160, 128, 2.0) + giant(160, 108, 70, "sit"))
    for who, pose, face, x, h in (("mira", "stand", "r", 22, 62), ("teo", "look", "r", 48, 62), ("pia", "cheer", "l", 128, 58)):
        p.char(who, pose, face, x=x, base=92 + h * 0.2, h=h)
    luca(p, "stand", "l", 104, 92 + 44 * 0.2, 44)
    table_top(p, 92.0)
    img_at(p, "cad-listener.svg", 88, 108, 56)
    p.raw(drum(140, 112, 1.5))
    p.coil("question", x=46, base=116, h=9, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def heart_mark(cx, cy, s=1.0, n=3, sign="chair"):
    """a heart with n beat marks above it, and a small chair (sitting) or two small feet (just after the move)"""
    o = (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})"><path d="M-4,-1 c0,-3.4 4,-3.4 4,0 c0,-3.4 4,-3.4 4,0 '
         f'c0,3.2 -4,5.4 -4,6.8 c0,-1.4 -4,-3.6 -4,-6.8 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
    o += "".join(f'<path d="M{-5 + (i + 0.5) * 10 / n:.2f},-5.6 v-2.2" stroke="{CORAL}" stroke-width="0.6" stroke-linecap="round"/>' for i in range(n))
    if sign == "chair":
        o += f'<path d="M5.6,8 v-5 M5.6,5.4 h3 v2.6 M8.6,0.6 v4.8" fill="none" stroke="{INK}" stroke-width="0.5"/>'
    else:
        o += f'<ellipse cx="6" cy="6.6" rx="1.4" ry="0.8" fill="{INK}"/><ellipse cx="8.6" cy="5.2" rx="1.4" ry="0.8" fill="{INK}"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=62, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 29 is marked; Teo holds his pencil "
                                                        "at circle 30, where two hearts are drawn: one with few beat marks and a "
                                                        "small chair, one with many beat marks and two small feet; the dotted "
                                                        "trail to circle 31 is half coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(heart_mark(34.4, 18.6, 0.34, 2, "chair") + heart_mark(39.6, 18.6, 0.34, 5, "feet"))
    p.coil("trail", x=46, base=24, h=5)
    p.char("teo", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="17" cy="16" r="12" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + heart_mark(11.6, 16.4, 0.62, 3, "chair") + heart_mark(20.4, 16.4, 0.62, 7, "feet") + T(4, 5.0, "30", size=TXT)
            + f'<path d="M29.5,15 Q34,8 40,14" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "31", size=TXT))
    t = ("Worked example for circle 30: a dashed circle with two hearts: one with few beat marks and a small chair (sitting), "
         "one with many beat marks and two small feet (just after the move); the trail to circle 31 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "session about 38 min (6–8) or 46 min (9–12), plus get ready 4 min and clean-up 3 min", 3, 9),
             (["icon-print-hours"], "print a day ahead, about 1 h, about 30 g (model estimates); test fit 3 min", 3, 17),
             (["icon-warning"], "grown-up: page 2 first", 108, 1)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


def whos_who(cast):
    import whoswho as WW
    WW.CROP["luca"] = ("luca-stand", 100, 66, 44)
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa", "luca"] if c in cast + ["luca"]]
    WW.whoswho(order, F("whoswho.svg"), roles={"ines": "Lab keeper", "rosa": "neighbour", "luca": "Rosa's grandson"},
               names={"luca": "Luca"})


tail_lint()
_comic.NAMES.setdefault("luca", ["Luca"])
_comic.DISPLAY.setdefault("luca", "Luca")
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="BI-4")
whos_who(CAST)
cover()
mapmark()
stamp()
facts()
print("comic pages written")
