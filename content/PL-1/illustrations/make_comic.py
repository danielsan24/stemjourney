#!/usr/bin/env python3
"""PL-1 comic script (14-page booklet: tools/booklet_format.py PL-1; guide design/COMIC_HOWTO.md; bubble helpers from
content/CH-2/illustrations/make_comic.py and Signor Aldo from content/DY-2/illustrations/make_comic.py, never their content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 activity (D: design your own
shake). The shake-drawer is the CAD render of make_comic_figs.py; strips with lines are drawn flat here.

Held on every panel (script.md): on the roof terrace the children stand at the shelf or the table, away from the
railing, and a grown-up (Signora Rosa or Signora Ines) stands within reach in every roof panel. The railing is chest-high
with a fine mesh; only Coil sits on it. The fan box is a grey metal box on the floor; only Signora Ines touches it,
switched off. No scissors, no coins (the bob's lid is always on), no string round anyone. Nobody lifts the shake-drawer
while the bob swings. Before page 11 no strip shows a line (only the roof strip of panel 6 shows the mystery zigzag) and
no picture shows a still bob over a moving base. Words drawn in the art (strip letters, the coded note, the activity
frames, the facts strip) go through comic.l10n_art (ART); strips carry the letters A, B, C only.

Run: .venv/bin/python content/PL-1/illustrations/make_comic.py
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



CAP, CARDIGAN, TROUSERS, HAIR_W = "#7a4fa3", "#6f8f72", "#5d6470", "#e6e6e6"


def aldo(p, x, base, h, face=None, pose="stand", brows=None):
    """Signor Aldo, an old man with a plum woollen cap, white moustache and a green cardigan. Symbol-like units 0..200
    (feet at 190), scaled to height h. pose: stand | hold (both hands up, a clothes peg in each) | fix (both hands up
    to the right, at the windmill's blades). brows: 'frown' or None (smile)."""
    k = h / 200.0
    g = {"l": -1, "r": 1}.get(face, 0)
    hx, hy, hr = 100.0, 58.0, 28.0
    o = [f'<g transform="translate({x - 100 * k:.2f},{base - 190 * k:.2f}) scale({k:.4f})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round">']
    o.append(f'<rect x="80" y="132" width="18" height="54" rx="4" fill="{TROUSERS}"/><rect x="102" y="132" width="18" height="54" rx="4" fill="{TROUSERS}"/>'
             f'<ellipse cx="88" cy="187" rx="13" ry="5" fill="#3b3f46"/><ellipse cx="112" cy="187" rx="13" ry="5" fill="#3b3f46"/>')
    o.append(f'<path d="M68,92 Q100,80 132,92 L136,146 L64,146 Z" fill="{CARDIGAN}"/>'
             f'<path d="M100,88 L100,146" stroke-width="1.6"/><circle cx="96" cy="104" r="2.2" fill="#ffffff" stroke-width="1"/><circle cx="96" cy="122" r="2.2" fill="#ffffff" stroke-width="1"/>')
    if pose == "shake":     # right arm out to the right at chest height: a handshake
        o.append(f'<path d="M70,98 q-14,24 -6,46" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="64" cy="148" r="8" fill="{SKIN}"/>'
                 f'<path d="M130,98 Q150,106 166,104" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="172" cy="104" r="8.5" fill="{SKIN}"/>')
    elif pose in ("hold", "fix"):
        rx = 150 if pose == "hold" else 158
        o.append(f'<path d="M72,98 Q50,80 52,52" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="52" cy="46" r="8.5" fill="{SKIN}"/>'
                 f'<path d="M128,98 Q{rx},80 {rx - 2},52" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="{rx - 2}" cy="46" r="8.5" fill="{SKIN}"/>')
    else:
        o.append(f'<path d="M70,98 q-14,24 -6,46" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="64" cy="148" r="8" fill="{SKIN}"/>'
                 f'<path d="M130,98 q14,24 6,46" fill="none" stroke="{CARDIGAN}" stroke-width="15" stroke-linecap="round"/><circle cx="136" cy="148" r="8" fill="{SKIN}"/>')
    o.append(f'<circle cx="{hx}" cy="{hy}" r="{hr}" fill="{SKIN}"/>'
             f'<path d="M72,52 Q72,22 100,20 Q128,22 128,52 Z" fill="{CAP}"/>'
             f'<rect x="70" y="44" width="60" height="10" rx="4" fill="{CAP}"/><circle cx="100" cy="17" r="6" fill="{CAP}"/>'
             f'<circle cx="71" cy="62" r="5" fill="{SKIN}"/><circle cx="129" cy="62" r="5" fill="{SKIN}"/>')
    ex = 100 + g * 4
    if brows == "frown":
        o.append(f'<path d="M{ex - 16},58 l9,3 M{ex + 16},58 l-9,3" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(f'<circle cx="{ex - 10}" cy="65" r="3.2" fill="{INK}" stroke="none"/><circle cx="{ex + 10}" cy="65" r="3.2" fill="{INK}" stroke="none"/>')
    o.append(f'<path d="M{ex - 14},76 q7,-6 14,0 q7,-6 14,0 q-7,5 -14,1 q-7,4 -14,-1 Z" fill="{HAIR_W}" stroke-width="1.6"/>')
    if brows == "frown":
        o.append(f'<path d="M{ex - 5},84 q5,-3 10,0" fill="none" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M{ex - 6},82 q6,5 12,0" fill="none" stroke-width="2.2" stroke-linecap="round"/>')
    o.append("</g>")
    p.raw("".join(o))
    P = lambda ux, uy: (x - 100 * k + ux * k, base - 190 * k + uy * k)
    mouth = P(ex, 82)
    fc = P(hx + g * 3, hy)
    p.chars.append(dict(who="aldo", sid="aldo", mouth=mouth, face=(*fc, hr * k), faces=[(*fc, hr * k), (*P(100, 30), 26 * k)]))
    return dict(lh=P(52, 46), rh=P(148 if pose == "hold" else 156, 46))




# ================================================================ the roof terrace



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


def shelf_svg(x, pots="edge", top=58.0, w=34.0, foot=92.0):
    """the old wooden shelf: two shelves on four legs, Rosa's three flower pots on the top shelf"""
    o = (f'<rect x="{x:.2f}" y="{top:.2f}" width="3" height="{foot - top:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
         f'<rect x="{x + w - 3:.2f}" y="{top:.2f}" width="3" height="{foot - top:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
         f'<rect x="{x - 1:.2f}" y="{top:.2f}" width="{w + 2:.2f}" height="3.4" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
         f'<rect x="{x - 1:.2f}" y="{top + 18:.2f}" width="{w + 2:.2f}" height="3" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
    if pots:
        xs = [x + w - 5.5, x + w - 14.5, x + w - 23.5] if pots == "edge" else [x + 7, x + 16, x + 25]
        dy = 1.6 if pots == "edge" else 0.0       # at the edge: the pots lean a little out
        for i, px in enumerate(xs):
            o += pot(px, top, lean=(6 if pots == "edge" and i == 0 else 0))
    return o


def pot(x, base, s=1.0, lean=0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) rotate({lean}) scale({s})">'
            f'<path d="M-3.6,-7 L3.6,-7 L2.6,0 L-2.6,0 Z" fill="{POTC}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M0,-7 Q-1,-11 -4,-13 M0,-7 Q1,-12 4,-14 M0,-7 Q0,-12 0,-15" fill="none" stroke="{LEAFC}" stroke-width="1.1" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-15.5" r="1.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/></g>')


def fan_box(x, base, on=False, s=1.0):
    """the grey metal fan box on the floor: a box with a round grille; hum lines when it is on"""
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><rect x="-9" y="-15" width="18" height="15" rx="1.2" fill="{FANC}" stroke="{INK}" stroke-width="0.5"/>'
         f'<circle cx="0" cy="-7.5" r="5.4" fill="{FANC_D}" stroke="{INK}" stroke-width="0.4"/>'
         + "".join(f'<path d="M-5,{-7.5 + d:.2f} H5" stroke="#cfd5db" stroke-width="0.35"/>' for d in (-3, -1.5, 0, 1.5, 3)))
    if on:
        o += "".join(f'<path d="M{sx * (11 + k * 2.6):.2f},{-12 + k * 1.2:.2f} q{sx * 1.4:.2f},2 0,4 q{sx * -1.4:.2f},2 0,4" fill="none" stroke="{CORAL}" stroke-width="0.55" stroke-linecap="round"/>'
                     for sx in (-1, 1) for k in range(2))
    return o + "</g>"


def table(p, x0, x1, top, legs=True):
    """a low table: its top at y = top, drawn in front of whoever stands behind it"""
    o = f'<rect x="{x0:.2f}" y="{top:.2f}" width="{x1 - x0:.2f}" height="4" rx="0.8" fill="{TABLE}" stroke="{INK}" stroke-width="0.55"/>'
    if legs:
        o += (f'<rect x="{x0 + 3:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="{x1 - 6:.2f}" y="{top + 4:.2f}" width="3" height="{p.h - top:.2f}" fill="{TABLE_D}" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(o)


def tape_marks(x0, x1, y):
    return "".join(f'<rect x="{x - 1.4:.2f}" y="{y - 1.2:.2f}" width="2.8" height="3.4" fill="#f6edc8" stroke="{INK}" stroke-width="0.3"/>' for x in (x0, x1))


def drawer(p, cx, bottom, w, bare=False):
    return img_at(p, "cad-drawer-bare.svg" if bare else "cad-drawer.svg", cx, bottom, w)


def zig(x, y, L, amp, n, vertical=False, w=0.6, colour="#2b2f33"):
    """a pen line along a strip: a zigzag of n half-swings (amp = half width), or almost straight when amp is tiny"""
    pts = []
    for i in range(n + 1):
        t = i / n
        a = (amp if i % 2 else -amp) if 0 < i < n else 0.0
        pts.append((x + a, y + t * L) if vertical else (x + t * L, y + a))
    return f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f'" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linejoin="round"/>'


def strip(x, y, L, wdt=7.0, line=None, letter=None, vertical=False, rot=0.0):
    """a paper strip (L long, wdt wide) seen flat; line: None (blank) | 'zig' (wide zigzag) | 'flat' (almost straight)"""
    W, H = (wdt, L) if vertical else (L, wdt)
    o = f'<g transform="rotate({rot:.1f} {x:.2f} {y:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{W:.2f}" height="{H:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    if line == "zig":
        o += zig(x + W / 2, y + 2, H - 4, W * 0.36, int(H / 2.4), vertical=True) if vertical else zig(x + 2, y + H / 2, W - 4, H * 0.36, int(W / 2.4))
    elif line == "flat":
        o += (f'<path d="M{x + W / 2:.2f},{y + 2:.2f} q0.3,{H * 0.25:.2f} 0,{H * 0.5:.2f} t0,{H * 0.5 - 4:.2f}" fill="none" stroke="#2b2f33" stroke-width="0.6"/>' if vertical
              else f'<path d="M{x + 2:.2f},{y + H / 2:.2f} q{W * 0.25:.2f},0.3 {W * 0.5:.2f},0 t{W * 0.5 - 4:.2f},0" fill="none" stroke="#2b2f33" stroke-width="0.6"/>')
    if letter:
        lx, ly = (x + W / 2, y + H - 3.0) if vertical else (x + W - 4.0, y + H / 2 + 1.6)
        o += (f'<rect x="{lx - 2.6:.2f}" y="{ly - 4.2:.2f}" width="5.2" height="5.4" fill="#ffffff"/>' + T(lx, ly, letter, size=TXT, colour="#3b4046"))
    return o + "</g>"


def card_held(x, y, w, kind):
    """a guess card held up: the same symbols as the page-6 cards (make_figs.card_art), no words"""
    import make_figs as M
    h = w * 0.62
    s = w / 56.0 * 1.15
    o = (f'<g><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>'
         + f'<g transform="translate({x + w / 2:.2f},{y + h * 0.46:.2f}) scale({s:.3f}) translate(0,-2.5)">{M.card_art(0, 0, kind, 1.0)}</g></g>')
    return o


def logbook(x, y, w, h, star=False, rot=-4):
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="-1" y="-1" width="{w + 2:.2f}" height="{h + 2:.2f}" rx="1" fill="{SUN}" stroke="{INK}" stroke-width="0.45"/>'
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
         + "".join(f'<path d="M1.5,{3.5 + i * 2.4:.2f} h{w - 3:.2f}" stroke="#b7bec6" stroke-width="0.3"/>' for i in range(int((h - 4) / 2.4))))
    if star:
        r = min(w, h) * 0.16
        pts = [(w * 0.24 + (r if k % 2 == 0 else r * 0.42) * math.sin(math.pi * k / 5), h * 0.22 - (r if k % 2 == 0 else r * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
        o += f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
    return o + "</g>"


def ruler(x, y, L, rot=0.0):
    return (f'<g transform="rotate({rot:.1f} {x:.2f} {y:.2f})"><rect x="{x:.2f}" y="{y:.2f}" width="{L:.2f}" height="3.4" fill="#f7efd2" stroke="{INK}" stroke-width="0.35"/>'
            + "".join(f'<path d="M{x + 1 + i * 2:.2f},{y:.2f} v{1.4 if i % 5 else 2.2}" stroke="{INK}" stroke-width="0.25"/>' for i in range(int((L - 2) / 2) + 1)) + "</g>")


def cloth(x, y, w=12.0, h=5.0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#9fc4e0" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M{x + 1:.2f},{y + h * 0.5:.2f} h{w - 2:.2f}" stroke="#6f9cc4" stroke-width="0.4"/>')


def capped_marker(x, y, ang=0.0, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.2f})"><rect x="0" y="-1.8" width="16" height="3.6" rx="0.8" fill="#3f6fb0" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="-5" y="-2.1" width="6" height="4.2" rx="1" fill="#2b4f86" stroke="{INK}" stroke-width="0.35"/></g>')


def lamps(cx, cy, s=1.0):
    """the thought picture: two hanging lamps in a stairwell, one on a long cord, one on a short cord, with swing arcs"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    o += '<path d="M-16,-14 H16" stroke="#1f2328" stroke-width="0.8"/>'
    for x0, L in ((-8, 20), (8, 10)):
        o += (f'<path d="M{x0},-14 V{-14 + L}" stroke="#1f2328" stroke-width="0.5"/>'
              f'<path d="M{x0 - 3.4},{-14 + L + 3.4} L{x0 - 1.4},{-14 + L} L{x0 + 1.4},{-14 + L} L{x0 + 3.4},{-14 + L + 3.4} Z" fill="{SUN}" stroke="#1f2328" stroke-width="0.4"/>'
              f'<path d="M{x0 - L * 0.45:.2f},{-14 + L * 0.95:.2f} Q{x0},{-14 + L * 1.25:.2f} {x0 + L * 0.45:.2f},{-14 + L * 0.95:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.5" stroke-dasharray="1 0.7"/>')
    return o + "</g>"


def thought(cx, cy, rx, ry, inner, tail_to):
    tx, ty = tail_to
    o = (f'<circle cx="{(cx + tx) / 2 + 1:.2f}" cy="{(cy + ry + ty) / 2:.2f}" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    return o + inner


def wheel(x, y, r=2.6):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>'
            + "".join(f'<path d="M{x:.2f},{y:.2f} l{r * math.cos(a):.2f},{r * math.sin(a):.2f}" stroke="{INK}" stroke-width="0.35"/>' for a in [k * math.pi / 3 for k in range(6)]))


def motion_lines(x, y, n=3, L=5.0, colour=INK):
    return "".join(f'<path d="M{x:.2f},{y + i * 2.2:.2f} h{-L:.2f} M{x + 30:.2f},{y + i * 2.2:.2f} h{L:.2f}" stroke="{colour}" stroke-width="0.5" stroke-linecap="round"/>' for i in range(n))


TY = 100.0
INES = "Signora Ines stands at the table, within reach."
ROSA = "Signora Rosa stands beside them, within reach."


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
p = pg.panel(0).alt("The roof terrace in the morning. An old wooden shelf stands far from the railing; Signora Rosa's three flower "
                    "pots stand right at the end of its top shelf, the last one leaning over the edge. Signora Rosa stands at the "
                    "shelf, one hand out in worry; Mira, Teo and Pia stand beside her. The railing is far behind, nobody near it. "
                    "No shake-drawer yet.")
terrace(p)
p.raw(shelf_svg(3, pots="edge", top=60, w=36))
for who, pose, face, x, h in (("rosa", "talk", "l", 46, 76), ("mira", "stand", "l", 62, 46), ("teo", "stand", "l", 74, 48),
                              ("pia", "surprised", "l", 86, 44)):
    p.char(who, pose, face, x=x, base=127, h=h)
p.caption("Signora Rosa's flower pots are at the shelf edge again.", w=42, x=2, y=2.5)
say(p, "rosa", "My pots moved to the edge again!")

p = pg.panel(1).alt("By the shelf, Signor Aldo (plum cap, white moustache) raises his arms towards a tree top bending in the wind; "
                    "Signora Rosa points down at the grey fan box on the floor between them, short hum lines round it. Nobody "
                    "touches the fan box.")
terrace(p, tree=True)
p.raw(shelf_svg(30, pots="edge", top=62, w=30))
aldo(p, 16, 127, 78, face="r", pose="fix")
p.char("rosa", "talk", "l", x=76, base=128, h=74)
p.raw(fan_box(52, 122, on=True, s=1.1))
sa(p, "aldo", "The wind rocks the old shelf slowly.", "r", 30, dy=-24, dx=2)
sa(p, "rosa", "No! My fan box rattles fast.", "l", 26, dy=2, dx=0)

p = pg.panel(2).alt("Signora Ines comes through the roof door carrying the shake-drawer in both hands: the base, the arch and the bob "
                    "hanging on two strings from the beam; a capped marker lies on the base. Coil the snail sits on the railing, "
                    "antennae up. Pia waits, happy, away from the railing.")
terrace(p, door=4)
p.char("ines", "stand", "r", x=26, base=128, h=88)
drawer(p, 30, 108, 30, bare=True)
p.raw(capped_marker(24, 106, 0, 0.7))
p.char("pia", "cheer", "l", x=76, base=128, h=54)
p.coil("question", x=66, base=rails(p)[0] + 0.3, h=7, face="l")
p.caption("Signora Ines brings a shake-drawer.", w=36, x=50, y=2.5)
say(p, "ines", "Can this tell us who is right?")

p = pg.panel(3).alt("The three children round the shake-drawer on a low table by the shelf, Signora Ines beside them. Pia's hands "
                    "touch the base; Mira looks at the hanging bob; Teo looks back at the fan box on the floor behind him. The strip "
                    "under the pen is blank. The caption is the Explorer's Question.")
terrace(p, fan=10)
for who, pose, face, x, h in (("teo", "stand", "l", 12, 58), ("pia", "build", "r", 30, 50), ("mira", "think", "l", 64, 58),
                              ("ines", "stand", "l", 82, 84)):
    p.char(who, pose, face, x=x, base=TY + h * 0.36, h=h)
table(p, 4, 86, TY)
drawer(p, 46, TY + 1.0, 32)
p.caption("Which shake can the hanging pen draw? A fast one or a slow one?", w=60, x=2, y=2.5)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Mira looks at the hanging bob of the shake-drawer on the table. Behind her, a thought picture: two hanging "
                    "lamps in a stairwell, one on a long cord, one on a short cord, each with a dashed swing arc. Signora Ines "
                    "stands at the table, within reach.")
terrace(p)
p.char("mira", "think", "l", x=60, base=TY + 22, h=62)
p.char("ines", "stand", "l", x=84, base=TY + 30, h=82)
table(p, 0, 52, TY)
drawer(p, 26, TY + 1.0, 40)
p.raw(thought(28, 28, 22, 15, lamps(28, 30, 1.0), (52, 52)))
p.caption("Every bob has its own swing. The short bob swung faster.", w=40, x=48, y=2.5)

p = pg.panel(1).alt("Another, windy morning: the tree top bends; the fan box on the floor has hum lines. The shake-drawer stands on "
                    "the shelf beside the pots. Signora Ines pulls a paper strip out of its base; Pia holds up the strip's far end. "
                    "The strip shows a zigzag line, no letter on it.")
terrace(p, tree=True)
p.raw(shelf_svg(2, pots="mid", top=80, w=40, foot=114))
p.raw(f'<g transform="translate(-9,18)">{pot(16, 62)}</g>')
drawer(p, 30, 80.5, 22)
p.raw(fan_box(14, 126, on=True))
p.char("ines", "talk", "l", x=56, base=122, h=78)
p.char("pia", "cheer", "l", x=84, base=128, h=50)
p.raw(strip(39, 77, 34, wdt=6.0, line="zig", rot=28))
p.caption("Windy morning, fan on: the strip shows a zigzag.", w=40, x=2, y=2.5)

p = pg.panel(2).alt("Mira, Teo and Pia hold the zigzag strip up between them at chest height, puzzled. Signor Aldo and Signora Rosa "
                    "look over their shoulders. Coil the snail sits on the railing behind, antennae in a question mark.")
terrace(p)
aldo(p, 40, 98, 58, face="r")
p.char("rosa", "stand", "l", x=80, base=104, h=64)
for who, pose, face, x, h in (("mira", "think", "r", 18, 54), ("teo", "surprised", "l", 46, 54), ("pia", "stand", "l", 70, 50)):
    p.char(who, pose, face, x=x, base=130, h=h)
p.raw(strip(16, 108, 56, wdt=6.0, line="zig"))
p.coil("question", x=46, base=rails(p)[0] + 0.3, h=7, face="r")
p.caption("Mira, Teo, Pia and Coil the snail look at the strip.", w=44, x=44, y=2.5)
say(p, "mira", "Wind or fan? Which one drew it?")

p = pg.panel(3).alt("A table on the roof terrace, away from the railing. Two short tape marks on the table. Signora Ines sets the "
                    "shake-drawer between them; Pia puts her hands on its grips, not moving yet. Signor Aldo and Signora Rosa "
                    "watch from behind. The strip is blank.")
terrace(p)
aldo(p, 30, 94, 54, face="r")
p.char("rosa", "stand", "l", x=62, base=94, h=56)
p.char("ines", "stand", "r", x=12, base=TY + 30, h=82)
p.char("pia", "build", "l", x=78, base=TY + 19, h=52)
table(p, 2, 88, TY)
db = drawer(p, 50, TY + 1.4, 34)
p.raw(tape_marks(db[0] - 1.5, db[0] + db[2] + 2.5, TY + 1.4))
p.caption("Signor Aldo and Signora Rosa watch. Signora Ines checks the marks.", w=56, x=2, y=2.5)
say(p, "pia", "Same 2 cm. Fast once, slow once.")
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=178, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Teo holds his fist out over the shake-drawer: Pia's hands stop on its base. Signora Ines smiles at the table. "
                    "The strip is blank.")
H = p.h
terrace(p)
p.char("ines", "stand", "l", x=90, base=H - 4, h=58)
p.char("pia", "build", "l", x=80, base=H - 12, h=38)
table(p, 40, 89, H - 22)
drawer(p, 68, H - 21, 26)
p.char("teo", "point", "r", x=14, base=H + 2, h=56)
sa(p, "teo", "Wait! Guess first! My guess: the slow push.", "r", 36, dy=-6, dx=-4)
say(p, "teo", "The slow push goes all 2 cm.")

p = pg.panel(1).alt("Pia holds up her guess card: two equal arrows and an equals sign. Signora Ines stands behind her.")
terrace(p)
p.char("ines", "stand", "r", x=14, base=H - 4, h=56)
p.char("pia", "point", "r", x=46, base=H + 2, h=58)
hx, hy = hand_at(46, H + 2, 58, "point-r")
p.raw(card_held(hx - 12, hy - 16, 24, "same"))
sa(p, "pia", "My guess: the same.", "r", 28, dy=-20, dx=-4)
say(p, "pia", "Both go 2 cm. Both lines match.", avoid=[(hx - 13, hy - 17, hx + 13, hy + 1)])

p = pg.panel(2).alt("Mira holds up her guess card, a hand with many short double arrows, and her open Logbook. Signora Rosa stands "
                    "beside her.")
terrace(p)
p.char("rosa", "stand", "l", x=82, base=H + 8, h=56)
p.char("mira", "point", "r", x=22, base=H + 2, h=58)
hx, hy = hand_at(22, H + 2, 58, "point-r")
p.raw(card_held(hx - 8, hy - 4, 22, "fast") + logbook(2, H - 34, 12, 9))
say(p, "mira", "My guess: the fast shake. 8 mm.", 44, 18, w=40)
say(p, "mira", "Fast is louder, so its line is wider.", 54, 47, w=28)

p = pg.panel(3).alt("Teo turns to the reader, fist out. Behind him Pia and Mira hold up their guess cards; Signora Ines stands at the "
                    "table with the shake-drawer standing still, its strip blank.")
terrace(p)
p.char("ines", "stand", "l", x=82, base=H - 18, h=56)
table(p, 62, 89, H - 32)
drawer(p, 76, H - 31, 18)
p.char("pia", "point", "r", x=10, base=H - 20, h=40)
hx, hy = hand_at(10, H - 20, 40, "point-r")
p.raw(card_held(hx - 7, hy - 11, 14, "same"))
p.char("mira", "point", "l", x=60, base=H - 20, h=42)
hx, hy = hand_at(60, H - 20, 42, "point-l")
p.raw(card_held(hx - 7, hy - 11, 14, "fast"))
p.char("teo", "point", "r", x=32, base=H + 4, h=58)
say(p, "teo", "Your turn. Guess first!")
pg.save(F("comic-3.svg"))
STORY.append(pg)


# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=186, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The roof terrace table, away from the railing. Signora Ines stands at the table and pulls strip B out of the "
                    "shake-drawer; Teo, behind the table, holds the base and pushes slowly between the tape marks. Strip B comes "
                    "out with an almost straight line.")
H = p.h
terrace(p)
p.char("teo", "build", "r", x=14, base=H - 10, h=50)
p.char("ines", "talk", "l", x=80, base=H - 2, h=66)
table(p, 0, p.w, H - 28)
db = drawer(p, 40, H - 27, 30)
p.raw(tape_marks(db[0] - 1.5, db[0] + db[2] + 2.5, H - 27) + strip(46, H - 34, 24, wdt=5.0, line="flat", letter=ART("strip_B", "B"), rot=-20))
say(p, "teo", "An almost straight line! Is it broken?")

p = pg.panel(1).alt("Close-up: Pia bends to look at the marker tip on a new strip A: it touches the paper (a ring round the tip). "
                    "Teo's hands rest on the base, ready. Signora Ines holds the strip's far end.")
terrace(p)
p.char("ines", "stand", "l", x=84, base=H - 2, h=64)
p.char("teo", "build", "l", x=66, base=H - 14, h=46)
table(p, 0, p.w, H - 30)
db = drawer(p, 40, H - 29, 36)
p.raw(f'<circle cx="{db[0] + db[2] * 0.5:.2f}" cy="{db[1] + db[3] * 0.87:.2f}" r="4" fill="none" stroke="{CORAL}" stroke-width="0.7"/>')
p.raw(strip(56, H - 34, 22, wdt=5.0, letter=ART("strip_A", "A"), rot=-20))
p.char("pia", "stand", "r", x=12, base=H + 2, h=56)
say(p, "pia", "The tip touches. Now the fast shake!")

p = pg.panel(2).alt("Teo, behind the table, shakes the base fast between the tape marks (red motion lines at both ends of the base); "
                    "the bob hangs almost still. Signora Ines pulls; strip A comes out with a wide zigzag. Teo stares at the bob.")
terrace(p)
p.char("teo", "surprised", "r", x=12, base=H - 10, h=52)
p.char("ines", "stand", "l", x=85, base=H + 6, h=58)
table(p, 0, p.w, H - 28)
db = drawer(p, 44, H - 27, 30)
p.raw("".join(f'<path d="M{db[0] - 1 - k * 2:.2f},{db[1] + db[3] * (0.8 + k * 0.05):.2f} h-4 M{db[0] + db[2] + 1 + k * 2:.2f},{db[1] + db[3] * (0.8 + k * 0.05):.2f} h4" stroke="{CORAL}" stroke-width="0.6" stroke-linecap="round"/>' for k in range(3)))
p.raw(strip(54, H - 33, 26, wdt=6.0, line="zig", letter=ART("strip_A", "A"), rot=-20))
p.caption("Strip A: a zigzag about 20 mm wide. Strip B: almost straight.", w=50, x=2, y=2.5)
say(p, "teo", "My slow-push guess was wrong!", 38, 33, w=36)
say(p, "teo", "The bob hardly moved!", 72, 40, w=24)

p = pg.panel(3).alt("Mira lays her ruler across strip A, then writes in her Logbook on a page headed with a star. Pia holds strips "
                    "A and B side by side. Signora Rosa smiles beside them.")
terrace(p)
p.char("rosa", "cheer", "l", x=82, base=H - 8, h=62)
p.char("mira", "write", "r", x=22, base=H - 8, h=54)
p.char("pia", "stand", "l", x=58, base=H - 8, h=46)
table(p, 0, p.w, H - 26)
p.raw(strip(4, H - 22, 30, wdt=6.0, line="zig", letter=ART("strip_A", "A")) + ruler(16, H - 24, 12, rot=90) + logbook(40, H - 23, 14, 10, star=True, rot=-4))
p.raw(strip(54, H - 40, 18, wdt=5.0, line="zig", letter=ART("strip_A", "A"), vertical=True) + strip(61, H - 40, 18, wdt=5.0, line="flat", letter=ART("strip_B", "B"), vertical=True))
p.caption("Mira's 8 mm was too small. She keeps a page for wrong guesses.", w=48, x=40, y=2.5)
say(p, "mira", "My 8 mm goes on Best Wrong Guesses!")
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 12 ----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
p = pg.panel(0).alt("The roof terrace table. Mira points at three strips laid side by side: the morning's roof strip with its "
                    "zigzag, strip A (a zigzag) and strip B (almost straight). Signora Rosa and Signor Aldo lean in; Signora Ines "
                    "stands at the table.")
H = p.h
terrace(p)
aldo(p, 12, 104, 66, face="r")
p.char("rosa", "talk", "l", x=82, base=104, h=68)
p.char("mira", "point", "r", x=30, base=TY + 18, h=52)
p.char("ines", "stand", "l", x=62, base=TY + 24, h=68)
table(p, 0, p.w, TY)
p.raw(strip(16, TY + 2, 22, wdt=5.0, line="zig", vertical=False) + strip(40, TY + 2, 22, wdt=5.0, line="zig", letter=ART("strip_A", "A"))
      + strip(64, TY + 2, 22, wdt=5.0, line="flat", letter=ART("strip_B", "B")))
p.caption("A zigzag means a fast shake, so the fan box drew it.", w=50, x=2, y=2.5)
say(p, "mira", "Not the wind. The fan!")

p = pg.panel(1).alt("The fan box is switched off, no hum lines. Signora Ines kneels and slides a folded cloth under it. The children "
                    "stand back by the shelf; Pia holds a second folded cloth.")
terrace(p)
p.raw(shelf_svg(52, pots="edge", top=62, w=34))
p.char("mira", "stand", "l", x=58, base=118, h=46)
p.char("teo", "stand", "l", x=70, base=118, h=48)
p.char("pia", "stand", "l", x=82, base=118, h=44)
p.raw(cloth(72, 100, 10, 4))
p.char("ines", "ask", "r", x=20, base=150, h=86)
p.raw(fan_box(36, 124, on=False, s=1.3) + cloth(24, 123, 16, 3.4))
p.caption("Fan box off. Teo's idea: a cloth under it.", w=40, x=2, y=2.5)
say(p, "pia", "Now a new strip, please!")

p = pg.panel(2).alt("The fan box is on again (small hum lines), a cloth under it. The shake-drawer stands on the shelf; Pia shows a "
                    "new strip with an almost straight line. The pots stand in the middle of the shelf. Signora Rosa and Signor "
                    "Aldo shake hands. The fan box stands on the floor by Signora Rosa; no child is near it.")
terrace(p)
p.raw(shelf_svg(3, pots="mid", top=70, w=40, foot=104))
drawer(p, 30, 70.5, 18)
p.raw(fan_box(63, 124, on=True) + cloth(53, 123.4, 20, 2.4))
p.char("pia", "point", "r", x=12, base=130, h=44)
hx, hy = hand_at(12, 130, 44, "point-r")
aldo(p, 44, 126, 72, face="r", pose="shake")
p.char("rosa", "talk", "l", x=82, base=128, h=72)
p.raw(strip(hx - 2, hy - 20, 22, wdt=5.0, line="flat", vertical=True))
p.caption("The next strip is almost straight.", w=40, x=2, y=2.5)
say(p, "aldo", "It was the fan box, Rosa!", avoid=[(hx - 5, hy - 22, hx + 3, hy + 2)])
say(p, "rosa", "Thank you, Aldo!")

p = pg.panel(3).alt("Pia kneels by the roof-terrace bench, on the side away from the railing, and holds up a folded note with "
                    "letters in code and a small drawing of a wheel. Coil sits on the railing, antennae in a question mark. "
                    "Signora Ines stands beside her.")
terrace(p)
p.raw(f'<rect x="4" y="100" width="44" height="5" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="8" y="105" width="3" height="14" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/><rect x="41" y="105" width="3" height="14" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')
p.char("ines", "stand", "l", x=80, base=128, h=84)
p.char("pia", "surprised", "r", x=26, base=132, h=50)
p.raw(f'<g transform="rotate(-4 48 101)"><rect x="28" y="90" width="40" height="21" fill="#fffdf4" stroke="{INK}" stroke-width="0.5"/>'
      + "".join(T(47, 98 + 6.8 * i, ln.strip(), size=4.6) for i, ln in enumerate(ART("note_code", "KHOOR IURP|WKH URRI").split("|")[:2]))
      + wheel(64.6, 108.2, 1.6) + "</g>")
p.coil("question", x=70, base=rails(p)[0] + 0.3, h=7, face="l")
p.caption("Pia finds a note with mixed-up letters and a wheel.", w=60, x=2, y=2.5)
say(p, "pia", "A secret note!", avoid=[(26, 86, 70, 114)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The roof terrace, morning. On a low table by the old wooden shelf stands the shake-drawer: the base flat "
                        "on the table, the arch over it, the bob hanging on two strings from the beam, the marker pointing down to a "
                        "blank paper strip. Next to the shelf, the grey fan box on the floor; Signora Rosa's three flower pots on the "
                        "shelf. Mira, Teo and Pia lean in at the table; Signora Ines stands beside them. Coil sits on the railing "
                        "behind, antennae in a question mark. The children are far from the railing. No line on the strip.")
    terrace(p, shelf=4, pots="edge", fan=50)
    for who, pose, face, x, h in (("mira", "think", "r", 60, 62), ("teo", "look", "l", 140, 62), ("pia", "build", "l", 158, 54),
                                  ("ines", "stand", "l", 174, 84)):
        p.char(who, pose, face, x=x, base=100 + h * 0.34, h=h)
    table(p, 56, 150, 100)
    drawer(p, 100, 101, 54)
    p.coil("question", x=110, base=rails(p)[0] + 0.3, h=9, face="l")
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def ab_mark(cx, cy, s=1.0):
    """two small strips: A with a zigzag, B with an almost straight line (outline only)"""
    o = f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
    o += f'<rect x="-6.5" y="-7" width="5" height="14" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    o += zig(-4.0, -6, 12, 1.6, 8, vertical=True, w=0.45)
    o += f'<rect x="1.5" y="-7" width="5" height="14" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    o += f'<path d="M4,-6 q0.2,6 0,12" fill="none" stroke="{INK}" stroke-width="0.45"/>'
    return o + "</g>"


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 31 is marked; Mira holds her pencil "
                                                        "at circle 32, where two small strips are drawn: A with a zigzag, B with an "
                                                        "almost straight line; the dotted trail to circle 33 is half coloured. Coil, "
                                                        "last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(ab_mark(38, 18.6, 0.62))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + ab_mark(15, 13, 1.1) + T(4, 5.0, "32", size=TXT)
            + T(10.6, 25.0, ART("strip_A", "A"), size=TXT) + T(19.4, 25.0, ART("strip_B", "B"), size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "33", size=TXT))
    t = ("Worked example for circle 32: a dashed circle with strip A (a zigzag) and strip B (an almost straight line) drawn in it; "
         "the trail to circle 33 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 16" width="40mm" height="16mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-quake.svg", f'<rect x="4" y="2" width="32" height="10" rx="1" fill="#ffffff"/>' + zig(6, 7, 28, 3.2, 18, w=0.5)
         + f'<path d="M4,14 h32" stroke="{WOOD_D}" stroke-width="1"/><path d="M10,14 l2,-2 l2,2 l2,-2 l2,2 l2,-2 l2,2" fill="none" stroke="{WOOD_D}" stroke-width="0.5"/>',
         "A seismometer drum: a paper sheet with a zigzag line, above the ground with a crack in it.")
    tile("life-washer.svg", f'<rect x="13" y="1" width="14" height="13" rx="1.2" fill="#ffffff"/><circle cx="20" cy="8.4" r="4" fill="#cfe6f5"/>'
         f'<path d="M15,14 v1.4 M25,14 v1.4" stroke-width="1"/><path d="M9,5 q-2,2 0,4 M31,5 q2,2 0,4 M7,4 q-3,3 0,6 M33,4 q3,3 0,6" fill="none" stroke="{CORAL}" stroke-width="0.5"/>',
         "A washing machine on its four feet, its door round; short shake lines on both sides.")
    tile("life-camera.svg", f'<rect x="15" y="2" width="10" height="6" rx="1" fill="#3b3f46"/><circle cx="20" cy="5" r="1.8" fill="#9fc4e0"/>'
         f'<path d="M20,8 v4" stroke-width="0.8"/><rect x="16" y="12" width="8" height="3" rx="0.8" fill="{FANC}"/><path d="M10,4 h3 M27,4 h3" stroke="{SKY}" stroke-width="0.5"/>',
         "A camera on a holder, a heavy weight hanging under it.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], ART("facts_ages", "ages 6–8 and 9–12"), 3, 1),
             (["icon-difficulty-2"], ART("facts_difficulty", "difficulty 2"), 66, 1),
             (["icon-clock"], ART("facts_time", "35 min (6–8), 45 min (9–12)"), 108, 1),
             (["icon-print-hours"], ART("facts_print", "print about 2.1 h, about 63 g (model estimates)"), 3, 9),
             (["arc-6"], ART("facts_place", "a table indoors; builds on: every bob has its own swing"), 3, 17),
             (["icon-warning"], ART("facts_grownup", "grown-up: start with the Grown-up check"), 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: design your own shake (activity D)
def activity():
    H, W = 38.0, 122.0
    pg = ColourPage("Design your own shake", w=W, h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. Signora Ines's workshop table: Mira, Teo and Pia each hold a blank strip; Signora Ines "
                        "stands beside them. Two empty strip frames to draw in: small shake and big shake.")
    p.raw(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    for i, (key, word) in enumerate((("act_small", "small shake"), ("act_big", "big shake"))):
        x = 2 + i * 37
        p.raw(f'<rect x="{x}" y="9" width="34" height="18" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
              + T(x + 17, 6.2, ART(key, word), size=4.6, weight=800))
    p.raw(f'<rect x="76" y="{H - 8}" width="{W - 76}" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    for who, face, x, h in (("mira", "r", 82, 30), ("teo", "r", 95, 31), ("pia", "l", 107, 28)):
        p.char(who, "stand", face, x=x, base=H + 2, h=h)
        p.raw(f'<rect x="{x - 2:.2f}" y="{H - 13:.2f}" width="4" height="9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    p.char("ines", "stand", "l", x=118, base=H + 2, h=36)
    pg.save(F("activity.svg"))


def whos_who(cast):
    """who's who for page 2: the library characters through tools/whoswho.py, plus Signor Aldo (drawn here, as in DY-2)"""
    import whoswho as WW
    import re
    import html
    order = [c for c in ["mira", "teo", "pia", "coil", "rosa", "ines"] if c in cast]
    base, h = WW.whoswho(order, F(".whoswho-base.svg"), w=150.0)
    t = open(base, encoding="utf-8").read()
    os.remove(base)
    r = 6.6
    cx = 166.0
    head = []

    class _P:
        def __init__(self):
            self.chars, self.layers = [], []

        def raw(self, s):
            head.append(s)
    k = 2 * r / 64.0
    aldo(_P(), 0, 0, 200 * k, face=None)
    g = "".join(head)
    uid = "wwaldo"
    a_head = (f'<clipPath id="{uid}"><circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}"/></clipPath>'
              f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="#fff1c2"/>'
              f'<g clip-path="url(#{uid})"><g transform="translate({cx:.2f},{1 + r + 190 * k - 50 * k:.2f})">{g}</g></g>'
              f'<circle cx="{cx:.2f}" cy="{1 + r:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    role = ART("ww_aldo_role", "neighbour")
    ty = 1 + 2 * r + 1.4 + 4.2 * 0.9
    txt = (f'<text x="{cx:.2f}" y="{ty:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.20" font-weight="700" fill="{INK}">Signor Aldo</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">{html.escape(role)}</text>')
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
    hh = max(float(vb.group(2)), ty + 4.2 * 1.12 + 1.2)
    t = re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="[\d.]+mm" height="[\d.]+mm"', f'viewBox="0 0 182.0 {hh:.1f}" width="182.0mm" height="{hh:.1f}mm"', t, 1)
    t = t.replace("</title>", f"; Signor Aldo, {html.escape(role)}</title>", 1)
    t = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{m.group(1)}; Signor Aldo, {html.escape(role)}"', t, 1)
    t = t.replace("</svg>", a_head + txt + "</svg>")
    open(F("whoswho.svg"), "w", encoding="utf-8").write(t)
    print(f"whoswho.svg: + Signor Aldo, {hh:.1f} mm high")


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="PL-1",
                   extra={"aldo": ["Aldo", "Signor Aldo"]})
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
