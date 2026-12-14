#!/usr/bin/env python3
"""EM-1 comic script (14-page booklet: tools/booklet_format.py EM-1; guide design/COMIC_HOWTO.md; helper code from
content/DY-2/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, the facts
strip, the who's who strip, the map-mark panel and its worked example (stamp), the everyday-life tiles and the page-14
maze (PAGE12_ROTATION row 26, type M, theme "walls"). Characters are <use>s of design/style/assets.svg (facing variants
-l/-r, never mirrored: Pia's hearing aid stays on her LEFT ear). The maze, the wand, the capsules and the tiles are the
CAD renders of make_comic_figs.py (run it first).

Held on every panel (script.md): a grown-up (Signora Ines or Signora Rosa) is within reach of the children. The magnet
is never drawn loose in the Hum Room: it is inside the wand. Rosa's round magnet is only in Rosa's hand or on the steel
door. No phone or bank card near the wand. The printer is drawn only on page 5, stopped, with the children away from
it. Before page 11 no picture shows a capsule or the runner following or staying behind, and no stack with a result.

Run: .venv/bin/python content/EM-1/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WALL, WALL_D = "#eadcc4", "#d6c3a2"
GROUND, GROUND_D = "#cfc7b8", "#b9b0a0"
CARD, CARD_D = "#d9b98c", "#b8935f"
STEEL, STEEL_D = "#9aa3ad", "#6f7882"
SKIN, SKIN_L = "#e9b98f", "#f1c9a5"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


# ---------------------------------------------------------------- scenery (panel mm)
def courtyard(p, ground=96.0, balcony=None, door=None, windows=True, steel=False):
    """the courtyard of Spindle Street: the building's wall, its windows, the paved ground. balcony = (x, y, w): the
    first-floor balcony's floor slab at y (Signor Aldo stands on it, behind the railing drawn by railing())."""
    w, h = p.w, p.h
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{ground:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{ground:.2f}" width="{w:.2f}" height="{h - ground:.2f}" fill="{GROUND}"/>',
         f'<path d="M0,{ground:.2f} L{w:.2f},{ground:.2f}" stroke="{INK}" stroke-width="0.5"/>']
    for i in range(1, 6):
        yy = ground + (h - ground) * i / 6
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{GROUND_D}" stroke-width="0.4"/>')
    if windows:
        for wx in range(6, int(w), 30):
            if balcony and balcony[0] - 6 < wx + 10 and wx < balcony[0] + balcony[2] + 4 and balcony[1] < ground:
                continue
            for wy in (8.0,):
                if wy < ground - 20:
                    o.append(f'<rect x="{wx:.2f}" y="{wy:.2f}" width="12" height="16" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>'
                             f'<path d="M{wx + 6:.2f},{wy:.2f} v16" stroke="{WALL_D}" stroke-width="0.6"/>')
    if door:
        dx, dw = door
        o.append(f'<rect x="{dx - 1.5:.2f}" y="{ground - 46:.2f}" width="{dw + 3:.2f}" height="46" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{dx:.2f}" y="{ground - 44:.2f}" width="{dw:.2f}" height="44" fill="{STEEL if steel else "#3b3f46"}" stroke="{INK}" stroke-width="0.4"/>')
        if steel:
            o.append("".join(f'<path d="M{dx + 1.5:.2f},{ground - 44 + k * 8.8:.2f} h{dw - 3:.2f}" stroke="{STEEL_D}" stroke-width="0.4"/>' for k in range(1, 5)))
    if balcony:
        bx, by, bw = balcony
        o.append(f'<rect x="{bx + 4:.2f}" y="{by - 34:.2f}" width="{bw - 8:.2f}" height="34" fill="#8a6d57" stroke="{INK}" stroke-width="0.5"/>')  # balcony door
    p.raw("".join(o))


def railing(p, bx, by, bw, rh=12.0):
    """the balcony's slab and railing, drawn AFTER Signor Aldo so he stands behind it"""
    o = [f'<rect x="{bx - 2:.2f}" y="{by:.2f}" width="{bw + 4:.2f}" height="3.2" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>',
         f'<path d="M{bx:.2f},{by - rh:.2f} L{bx + bw:.2f},{by - rh:.2f}" stroke="{INK}" stroke-width="1.4"/>']
    n = int(bw / 4.5)
    for i in range(n + 1):
        xx = bx + i * bw / n
        o.append(f'<path d="M{xx:.2f},{by - rh:.2f} L{xx:.2f},{by:.2f}" stroke="{INK}" stroke-width="0.6"/>')
    p.raw("".join(o))


def table(x, y, w, legs_to):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="3" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + 3:.2f}" width="2.4" height="{max(0.1, legs_to - y - 3):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 5.4:.2f}" y="{y + 3:.2f}" width="2.4" height="{max(0.1, legs_to - y - 3):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>')


def table_front(x, y, w, legs_to=None):
    """the courtyard table seen from the front, its front board down to the panel's foot: the children stand behind it"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="3" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 1.5:.2f}" y="{y + 3:.2f}" width="{w - 3:.2f}" height="40" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 1.5:.2f},{y + 9:.2f} h{w - 3:.2f}" stroke="{WOOD}" stroke-width="0.6"/>')


def img_at(p, name, cx, bottom, h=None, w=None):
    """a CAD render placed by its bottom middle; returns its box (x, y, w, h)"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, h=hh)
    return (cx - ww / 2, bottom - hh, ww, hh)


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


INES_ALT = "Signora Ines stands at the courtyard table, within reach."

# ================================================================ PART 1 (pages 4-6)


# ---------------------------------------------------------------- EM-1 props (drawn; no words on them)
def holder(x, y, s=1.0, rot=0):
    """Rosa's thick card holder: a folded card (thick edge) with the calendar behind the rota sheet"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})">'
            f'<rect x="-7" y="-9" width="14" height="18" rx="0.8" fill="{CARD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="-6" y="-8" width="12" height="16" fill="#f4e7cf" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="-5" y="-6" width="10" height="12" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
            + "".join(f'<path d="M-4,{-4 + 2.6 * k:.1f} h8" stroke="{MIST}" stroke-width="0.35"/>' for k in range(4))
            + f'<rect x="-7" y="-9" width="2" height="18" fill="{CARD_D}" stroke="{INK}" stroke-width="0.4"/></g>')


def sheet(x, y, s=1.0, rot=0):
    """the thin rota sheet alone"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})">'
            f'<rect x="-5" y="-6.5" width="10" height="13" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            + "".join(f'<path d="M-3.8,{-4.2 + 2.6 * k:.1f} h7.6" stroke="{MIST}" stroke-width="0.35"/>' for k in range(4)) + "</g>")


def magnet(x, y, r=2.0):
    """Rosa's own round magnet (grey disc)"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#5a616b" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{x - r * 0.3:.2f}" cy="{y - r * 0.3:.2f}" r="{r * 0.35:.2f}" fill="#8b939c"/>')


def gcard(x, y, w, marks, rot=0):
    """a guess card held up: three stacks (1, 2, 4 tiles) with a green round tick or a red square cross under each"""
    h = w * 0.62
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.05:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>']
    for j, n in enumerate((1, 2, 4)):
        cx = w * (0.2 + 0.3 * j)
        th = h * 0.09
        for k in range(n):
            o.append(f'<rect x="{cx - w * 0.11:.2f}" y="{h * 0.52 - (k + 1) * th:.2f}" width="{w * 0.22:.2f}" height="{th:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="0.25"/>')
        my, r = h * 0.75, w * 0.07
        if marks[j] == "t":
            o.append(f'<circle cx="{cx:.2f}" cy="{my:.2f}" r="{r:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>'
                     f'<path d="M{cx - r * 0.5:.2f},{my:.2f} L{cx - r * 0.1:.2f},{my + r * 0.4:.2f} L{cx + r * 0.55:.2f},{my - r * 0.45:.2f}" fill="none" stroke="#ffffff" stroke-width="0.5"/>')
        else:
            o.append(f'<rect x="{cx - r:.2f}" y="{my - r:.2f}" width="{2 * r:.2f}" height="{2 * r:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
                     f'<path d="M{cx - r * 0.5:.2f},{my - r * 0.5:.2f} L{cx + r * 0.5:.2f},{my + r * 0.5:.2f} M{cx + r * 0.5:.2f},{my - r * 0.5:.2f} L{cx - r * 0.5:.2f},{my + r * 0.5:.2f}" stroke="#ffffff" stroke-width="0.5"/>')
    o.append("</g>")
    return "".join(o)


def tickcard(x, y, w, ok=True):
    h = w * 0.45
    col = LEAF if ok else CORAL
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#ffffff" stroke="{col}" stroke-width="0.8"/>'
            + (f'<circle cx="{x + w - 4:.2f}" cy="{y + h / 2:.2f}" r="2.4" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>' if ok else
               f'<rect x="{x + w - 6.4:.2f}" y="{y + h / 2 - 2.4:.2f}" width="4.8" height="4.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'))


def box(x, y, w, h, lid_open=True):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#c9a27a" stroke="{INK}" stroke-width="0.5"/>'
    if lid_open:
        o += f'<path d="M{x:.2f},{y:.2f} L{x + w * 0.15:.2f},{y - h * 0.8:.2f} L{x + w * 1.05:.2f},{y - h * 0.8:.2f} L{x + w:.2f},{y:.2f} Z" fill="#dcb88f" stroke="{INK}" stroke-width="0.5"/>'
    return o


def ruler(x, y, L, ang=-90):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><rect x="0" y="-1.6" width="{L:.2f}" height="3.2" fill="#f6e7a8" stroke="{INK}" stroke-width="0.35"/>'
            + "".join(f'<path d="M{k * L / 10:.2f},-1.6 v1.3" stroke="{INK}" stroke-width="0.25"/>' for k in range(1, 10)) + "</g>")


def rubber_band_reel(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-2.5" y="-3" width="5" height="6" fill="#e8d6b0" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="-3.4" y="-3.6" width="6.8" height="1.2" fill="#c9a27a" stroke="{INK}" stroke-width="0.3"/><rect x="-3.4" y="2.4" width="6.8" height="1.2" fill="#c9a27a" stroke="{INK}" stroke-width="0.3"/>'
            f'<ellipse cx="7" cy="0" rx="3" ry="1.8" fill="none" stroke="{CORAL}" stroke-width="0.6"/></g>')


def wall_card(p, x, y, w, h):
    """a white wall area behind a table (Hum Room close-ups)"""
    p.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f3efe6"/>')


def maze_on_table(p, cx, table_y, w=46, name="cad-maze.svg"):
    return img_at(p, name, cx, table_y + 0.2, w=w)


def wand_under(p, bx, by, w, wand_x, wand_w=None):
    """the wand edge-on under the maze's card: (bx, by, w) is the maze picture box; the wand sits just under the card"""
    ww = wand_w or w * 0.82
    _, iw, ih = nest_svg(F("cad-wand-side.svg"), 0, 0, w=ww)
    p.img(F("cad-wand-side.svg"), wand_x - ww * 0.13, by, w=ww)
    return (wand_x - ww * 0.13, by, ww, ih)


INES_ALT = " Signora Ines stands at the table, within reach."

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The courtyard of Spindle Street, morning. The grey steel door of the bin store. A thick card holder slides "
                    "down the door, motion lines above it; one round magnet sits on its top corner. Signora Rosa stands beside "
                    "the door, hands up in surprise. Teo, in his coral-red boots, runs up from the left.")
courtyard(p, ground=96.0, door=(46, 30), steel=True)
p.raw(holder(58, 80, s=1.15, rot=10) + magnet(53.5, 70.5, 2.2))
p.motion([(53, 56, 53, 64), (59, 54, 59, 62), (65, 56, 65, 64)])
p.char("rosa", "talk", "l", x=80, base=130, h=88)
p.char("teo", "surprised", "r", x=14, base=130, h=54)
p.caption("Signora Rosa's bin-day rota slides down the door. Again!", x=2.5, y=2.5, w=46)
p.fx("Shhhh… flap!", 44, 40, size=6.5, rot=-6, colour=CORAL)

p = pg.panel(1).alt("By the steel door: Teo holds the thick holder in both hands, picked up off the ground. Signora Rosa holds "
                    "her round magnet in her open palm and looks at it.")
courtyard(p, ground=88.0, door=(2, 26), steel=True)
p.char("teo", "build", "r", x=26, base=132, h=64)
hx, hy = hand_at(26, 132, 64, "build")
p.raw(holder(hx + 1, hy + 4, s=1.0))
p.char("rosa", "talk", "l", x=68, base=134, h=96)
rx, ry = hand_at(68, 134, 96, "talk-l")
p.raw(magnet(rx, ry - 2.5, 2.3))
say(p, "rosa", "It held before. Now it falls.")
say(p, "teo", "Is your magnet broken?")

p = pg.panel(2).alt("Close on Signora Rosa: in one hand the thick card holder with the calendar inside, in the other the thin "
                    "rota sheet alone. Teo looks from one to the other.")
courtyard(p, ground=140.0, windows=False)
p.char("rosa", "talk", None, x=50, base=170, h=124)
p.raw(holder(16, 108, s=1.5, rot=-6) + sheet(74, 64, s=1.5, rot=6))
p.char("teo", "think", "l", x=76, base=127, h=48)
sa(p, "rosa", "I put it in a thick holder.", "l", 28, dy=-24)
say(p, "teo", "Thick holder, or just the thin sheet?")

p = pg.panel(3).alt("Teo stands ahead in the flat courtyard and points the way to the door to the basement. Signora Rosa follows "
                    "with the holder, the sheet and her magnet in her hands.")
courtyard(p, ground=96.0, door=(70, 16))
p.char("teo", "point", "r", x=46, base=130, h=56)
p.char("rosa", "stand", "r", x=18, base=128, h=86)
p.raw(holder(25, 86, s=0.8, rot=4))
p.caption("Teo points the way.", x=2.5, y=2.5, w=30)
say(p, "teo", "Let's ask in the Hum Room!")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).bg("humroom", pan=0.15).alt("The Hum Room. Signora Ines stands at the table with a small box, open. The printer in "
                                             "the far corner has stopped; the children are at the table, away from it. Mira, her "
                                             "Logbook under her arm, and Pia lean in. Coil the snail slides across the box lid. "
                                             "The inside of the box is not shown.")
p.prop("prop-printer", 52, 26, 16)
p.raw(table_front(2, 100, 85))
p.raw(box(40, 92, 16, 8))
p.coil("question", x=48, base=85.6, h=6, face="l")
p.char("mira", "stand", "r", x=12, base=124, h=58)
p.char("pia", "build", "r", x=30, base=126, h=54)
p.char("ines", "talk", "l", x=74, base=132, h=98)
p.caption("In the Hum Room: Mira, Pia, Signora Ines and Coil the snail.", x=2.5, y=2.5, w=48)
say(p, "ines", "One magnet. The only one all year.")

p = pg.panel(1).bg("humroom", pan=0.55, zoom=1.4).alt("Signora Ines holds up the printed wand by its handle; the magnet is "
                                                      "sealed inside its round head and is not seen. Pia looks at it, a pencil in her hand.")
p.char("ines", "talk", "l", x=66, base=150, h=128)
hx, hy = hand_at(66, 150, 128, "talk-l")
img_at(p, "cad-wand.svg", hx - 8, hy + 6, w=30)
p.char("pia", "think", "r", x=18, base=140, h=64)
say(p, "ines", "It is sealed inside this wand.")
say(p, "pia", "What if we build a maze?")

p = pg.panel(2).bg("humroom", pan=0.85).alt("The finished maze on the table: the rim frame, the card on top, card walls along a "
                                            "winding path; four tiles in a pile beside it; five capsules in a row with letters R, "
                                            "P, C, F and K. Signora Ines holds the wand flat under the card, still. Pia reaches "
                                            "for the wand; Teo holds his hand up between them, palm out. No capsule is on the "
                                            "card; nothing moves.")
p.char("ines", "stand", "l", x=84, base=122, h=86)
p.char("pia", "point", "r", x=12, base=112, h=46)
p.char("teo", "point", "l", x=63, base=114, h=58)
p.raw(table_front(2, 100, 85))
bx = img_at(p, "cad-maze.svg", 42, 100.2, w=44)
wand_under(p, bx[0], bx[1] + bx[3] * 0.62, bx[2], 44, wand_w=30)
img_at(p, "cad-tiles4.svg", 76, 100.2, w=11)
img_at(p, "cad-caps.svg", 44, 125, w=30)
say(p, "ines", "A capsule on top. The wand under.")
say(p, "teo", "Wait! Guess first!")

p = pg.panel(3).bg("humroom", pan=0.35, zoom=1.2).alt("Mira opens her Logbook on the table and draws a quick sketch: the "
                                                      "steel door, the round magnet and the thick holder between them. Signora "
                                                      "Rosa points at it. Signora Ines listens, hands in her coverall pockets. The "
                                                      "maze stands untouched; no result.")
p.raw(table_front(2, 102, 85))
p.char("ines", "stand", "l", x=80, base=134, h=98)
p.char("rosa", "talk", "l", x=58, base=128, h=86)
p.char("mira", "write", "r", x=16, base=124, h=62)
sk = (f'<rect x="3" y="2" width="5" height="9" fill="{STEEL}" stroke="{INK}" stroke-width="0.3"/>'
      + holder(10.5, 6.5, s=0.36) + magnet(14.3, 4.2, 1.1))
p.raw(logbook(24, 90, 22, 11, rot=-3, under=sk))
p.caption("Rosa's magnet sits on a steel door, through a thick holder.", x=2.5, y=2.5, w=50)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
p = pg.panel(0).bg("humroom", pan=0.7).alt("Beside the maze, Signora Ines lays the four tiles out in three stacks: 1 tile, 2 "
                                           "tiles and 4 tiles, each open side down. Capsule R sits beside the stacks, not on one. "
                                           "The wand lies on the table, not under the card.")
p.raw(table_front(2, H6 - 20, 85))
img_at(p, "cad-stacks.svg", 30, H6 - 19.8, w=40)
img_at(p, "cad-cap-R.svg", 56, H6 - 19.8, w=8)
img_at(p, "cad-wand-side.svg", 30, H6 - 19.8 + 0.1, w=26)
p.char("ines", "ask", "l", x=76, base=H6 + 4, h=74)
say(p, "ines", "Which stacks can the runner cross?")

p = pg.panel(1).bg("humroom", pan=0.05).alt("Teo holds up his guess drawing: the three stacks, each with a green round tick. Pia, "
                                            "beside him, points at the 4-tile stack on it. No result.")
p.char("teo", "build", "r", x=20, base=H6 + 2, h=46)
hx, hy = hand_at(20, H6 + 2, 46, "build")
p.raw(gcard(hx - 9, hy - 2, 18, "ttt"))
p.char("pia", "point", "l", x=72, base=H6 + 2, h=42)
say(p, "teo", "My guess: all three.", 44, 11, w=30)
say(p, "teo", "Magnets are super strong.", 50, 30, w=30)

p = pg.panel(2).bg("humroom", pan=0.45).alt("Mira holds up her Logbook page: ticks on the 1-tile and 2-tile stacks, a cross on "
                                            "the 4-tile one, and 20 mm in a corner. Pia, beside her, holds her own card. No result.")
p.char("mira", "build", "r", x=20, base=H6 + 2, h=46)
hx, hy = hand_at(20, H6 + 2, 46, "build")
p.raw(logbook(hx - 11, hy - 3, 24, 12, rows=[("20 mm", 12.6, 4.9, INK)], rot=-2, under=gcard(0.6, 3.6, 12, "ttc")))
p.char("pia", "stand", "l", x=76, base=H6 + 2, h=40)
hx, hy = hand_at(76, H6 + 2, 40, "build")
p.raw(gcard(hx - 7, hy - 2, 14, "tcc", rot=3))
say(p, "mira", "My guess: 1 and 2 tiles.", 44, 11, w=30)
say(p, "mira", "Up to 20 mm. The tiles are thin.", 48, 36, w=30)

p = pg.panel(3).bg("humroom", pan=0.9).alt("Pia holds up her own card: one tick on the 1-tile stack, crosses on the others. The "
                                           "three children tap fists above the table. Signora Ines and Signora Rosa stand by the "
                                           "table. The wand lies on the table; no capsule is on the card.")
p.char("ines", "stand", "r", x=8, base=H6 + 2, h=52)
p.char("rosa", "stand", "l", x=82, base=H6 + 2, h=50)
for who, x, h in (("teo", 30, 32), ("mira", 46, 32), ("pia", 62, 30)):
    p.char(who, "cheer", "l" if who == "pia" else "r", x=x, base=H6 + 2, h=h)
hx, hy = hand_at(62, H6 + 2, 30, "build")
p.raw(gcard(hx + 1, hy - 4, 12, "tcc", rot=3))
p.raw(table_front(2, H6 - 6, 85))
p.fx("Tap!", 52, 34, size=6.0, rot=-6)
p.caption("Your turn!", x=2.5, y=2.5, w=22)
say(p, "pia", "My guess: only 1 tile.", 42, 11, w=30)
say(p, "pia", "The tall stack wobbles.", widths=(20, 22, 24))
say(p, "teo", "Go!", widths=(12, 14))
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
def wand_out(p, bx, frac_x=0.62, frac_y=0.66, w=26):
    """the wand edge-on, its head under the card of the maze picture bx, its handle out to the right"""
    _, iw, ih = nest_svg(F("cad-wand-side.svg"), 0, 0, w=w)
    x = bx[0] + bx[2] * frac_x - w * 0.12
    y = bx[1] + bx[3] * frac_y
    p.img(F("cad-wand-side.svg"), x, y, w=w)
    return (x, y, w, ih)


pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).bg("humroom", pan=0.6).alt("The maze on the table. Pia has set capsule C at the start. Teo holds the wand flat "
                                           "under the card and slides it along; the wand's head is already past C, and C has "
                                           "not moved." + INES_ALT)
p.char("pia", "point", "r", x=14, base=128, h=62)
p.char("ines", "stand", "l", x=50, base=104, h=66)
p.char("teo", "build", "l", x=76, base=124, h=62)
p.raw(table_front(2, 112, 85))
bx = img_at(p, "cad-maze.svg", 40, 112.2, w=52)
img_at(p, "cad-cap-C.svg", bx[0] + bx[2] * 0.3, bx[1] + bx[3] * 0.72, w=6)
wand_out(p, bx, frac_x=0.74)
p.fx("…", 26, 84, size=9, rot=0, colour=INK)
say(p, "pia", "C has the gold coin. Best runner!", avoid=R(bx))
say(p, "teo", "It won't move!", avoid=R(bx))

p = pg.panel(1).bg("humroom", pan=0.2).alt("Mira holds capsule P on the card; Teo slides the wand under it and P follows along "
                                           "the path, motion lines behind it. Capsules C, F and K sit in a row on the table on a "
                                           "red-cross card; P's place is a green-tick card." + INES_ALT)
p.char("mira", "talk", "r", x=12, base=118, h=64)
p.char("ines", "stand", "l", x=52, base=102, h=62)
p.char("teo", "build", "l", x=78, base=130, h=60)
p.raw(table_front(2, 112, 85))
bx = img_at(p, "cad-maze.svg", 44, 112.2, w=52)
img_at(p, "cad-cap-P.svg", bx[0] + bx[2] * 0.52, bx[1] + bx[3] * 0.62, w=6)
p.motion([(bx[0] + bx[2] * 0.36, bx[1] + bx[3] * 0.58, bx[0] + bx[2] * 0.44, bx[1] + bx[3] * 0.58),
          (bx[0] + bx[2] * 0.34, bx[1] + bx[3] * 0.64, bx[0] + bx[2] * 0.42, bx[1] + bx[3] * 0.64)])
wand_out(p, bx, frac_x=0.6)
p.raw(tickcard(3, 116, 26, ok=False) + tickcard(66, 116, 16, ok=True))
for k, L in enumerate("CFK"):
    img_at(p, f"cad-cap-{L}.svg", 7 + 7 * k, 121.5, w=6)
say(p, "mira", "The wand still pulls P.", avoid=R(bx))
say(p, "mira", "C, F and K stay. Not every metal!", avoid=R(bx))

p = pg.panel(2).bg("humroom", pan=0.5).alt("Teo steers capsule R round a bend of the card walls with the wand under the card; R "
                                           "follows round the bend. In a round close-up: R set at one edge of the 1-tile stack "
                                           "slides across its top to the other edge. Pia and Mira cheer." + INES_ALT)
p.char("pia", "cheer", "r", x=12, base=128, h=56)
p.char("ines", "stand", "r", x=34, base=102, h=60)
p.char("teo", "build", "l", x=83, base=126, h=60)
p.char("mira", "cheer", "l", x=58, base=106, h=54)
p.raw(table_front(2, 112, 85))
bx = img_at(p, "cad-maze.svg", 42, 112.2, w=52)
img_at(p, "cad-cap-R.svg", bx[0] + bx[2] * 0.3, bx[1] + bx[3] * 0.42, w=6)
p.motion([(bx[0] + bx[2] * 0.2, bx[1] + bx[3] * 0.54, bx[0] + bx[2] * 0.26, bx[1] + bx[3] * 0.48)])
wand_out(p, bx, frac_x=0.5, frac_y=0.6)
p.raw(f'<circle cx="70" cy="24" r="15" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
img_at(p, "cad-stack1-r.svg", 72, 30, w=22)
p.motion([(59, 18, 64, 18), (59, 21, 63, 21)])
p.raw(f'<path d="M66,13 L80,13" stroke="{INK}" stroke-width="0.6"/><path d="M80,13 l-2.2,-1.3 v2.6 Z" fill="{INK}"/>')
say(p, "teo", "R follows! Even over 1 tile!", avoid=[(55, 9, 85, 39)] + R(bx))

p = pg.panel(3).bg("humroom", pan=0.75).alt("The 4-tile stack on the card, capsule R on top of it. Teo has slid the wand away "
                                            "under the card; its head is past the stack and R has not moved. Mira holds her ruler "
                                            "beside the stack. Coil the snail looks up, surprised." + INES_ALT)
p.char("teo", "surprised", "r", x=14, base=130, h=62)
p.char("ines", "stand", "l", x=50, base=116, h=60)
p.char("mira", "talk", "l", x=76, base=130, h=62)
p.raw(table_front(2, 112, 85))
p.raw(f'<rect x="10" y="107" width="66" height="2.4" fill="{CARD}" stroke="{INK}" stroke-width="0.4"/>')
sbx = img_at(p, "cad-stack4-r.svg", 32, 107.2, w=26)
p.img(F("cad-wand-side.svg"), 52, 109.6, w=26)
p.raw(ruler(48, 107, 24))
p.coil("surprised", x=66, base=112, h=6, face="l")
say(p, "teo", "On 4 tiles it stays put!", avoid=R(sbx))
say(p, "mira", "A few more millimetres: the pull lets go.", avoid=R(sbx))
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).bg("humroom", pan=0.3, zoom=1.4).alt("Mira's Logbook lies open on the table at her guess page: a card with "
                                                     "ticks on 1 and 2 tiles, and 20 mm. Mira holds a rubber over the 20 mm. "
                                                     "Pia touches Mira's arm. Signora Ines is at the table behind them, within reach.")
p.char("ines", "stand", "l", x=46, base=116, h=60)
p.char("mira", "worry", "r", x=18, base=120, h=66)
p.char("pia", "talk", "l", x=72, base=120, h=62)
p.raw(table_front(2, 112, 85))
p.raw(logbook(28, 96, 30, 14, rows=[("20 mm", 15.5, 7, INK)], rot=-2, under=gcard(1, 2, 13, "ttc")))
say(p, "pia", "Wait! What did your wrong guess teach you?")
say(p, "mira", "That a few millimetres matter.")

p = pg.panel(1).bg("humroom", pan=0.65).alt("Mira writes 20 mm again, neatly, on a page with a star at the top: her Best Wrong "
                                            "Guesses page. Teo and Pia look over her shoulder. Signora Ines is at the table, within reach.")
p.char("ines", "stand", "l", x=82, base=118, h=60)
p.char("teo", "stand", "l", x=54, base=126, h=54)
p.char("pia", "stand", "l", x=70, base=130, h=50)
p.char("mira", "write", "r", x=18, base=124, h=64)
p.raw(table_front(2, 112, 85))
star = f'<path d="M4,2 l1,2.2 2.4,0.2 -1.8,1.6 0.6,2.4 -2.2,-1.3 -2.2,1.3 0.6,-2.4 -1.8,-1.6 2.4,-0.2 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
p.raw(logbook(57, 104, 28, 12, rows=[("20 mm", 11.0, 9, INK)], rot=-1, under=star))
say(p, "mira", "My guess was wrong. Wrong guesses help too!")
say(p, "teo", "We tested it. Now we know.")

p = pg.panel(2).alt("The courtyard at the steel door of the bin store. Signora Rosa puts the thin rota sheet alone on the door, "
                    "her round magnet on its top corner; the sheet stays flat on the door. The thick holder is folded under her "
                    "arm. Teo stands beside her; Signora Ines is behind them.")
courtyard(p, ground=96.0, door=(4, 30), steel=True)
p.raw(sheet(19, 62, s=1.2) + magnet(15.5, 55.5, 2.0))
p.char("ines", "stand", "l", x=82, base=110, h=72)
p.char("rosa", "talk", "l", x=50, base=132, h=86)
p.raw(holder(56, 96, s=0.9, rot=80))
p.char("teo", "talk", "l", x=74, base=134, h=50)
say(p, "teo", "Your holder made the gap too big.")
sa(p, "rosa", "Thin sheet alone, and it holds!", "l", 26, dy=-30, dx=8)

p = pg.panel(3).bg("humroom", pan=0.0).alt("Back in the Hum Room; rain runs down the window. Signora Ines puts the wand's box "
                                           "on a shelf at her eye level, standing on the floor. Signora Rosa at the door holds a "
                                           "folded note. Pia pulls a rubber band and an old cotton reel out of her pocket. Coil "
                                           "heads for the door.")
p.raw(f'<rect x="58" y="30" width="26" height="20" fill="#cfe3f3" stroke="{INK}" stroke-width="0.6"/>'
      + "".join(f'<path d="M{62 + 5 * k},{32 + (k % 2) * 3} l-1,6" stroke="{SKY}" stroke-width="0.5"/>' for k in range(5))
      + f'<rect x="58" y="58" width="28" height="2" fill="{WOOD}" stroke="{INK}" stroke-width="0.4"/>' + box(66, 52, 10, 6, lid_open=False))
p.char("ines", "stand", "l", x=82, base=134, h=80)
p.char("rosa", "stand", "r", x=10, base=130, h=74)
p.char("pia", "talk", "r", x=44, base=132, h=58)
hx, hy = hand_at(44, 132, 58, "build")
p.raw(rubber_band_reel(hx + 2, hy, s=1.0))
p.raw(sheet(9, 104, s=0.8, rot=-10))
p.coil("trail", x=28, base=128, h=6, face="l")
p.caption("Next time: Rosa needs her note carried down the long hall.", x=2.5, y=2.5, w=48)
say(p, "pia", "What if a rubber band…", avoid=[(46, 0, 89, 129)])
say(p, "pia", "…could make something roll by itself?", avoid=[(0, 0, 44, 129)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("humroom", pan=0.4).alt("The Hum Room table. The rim frame stands on it with the card on top and card walls "
                                               "taped along a winding path; capsule R sits at the maze start. The wand lies "
                                               "flat under the card, below R, between the frame's legs. Teo crouches to look under the card through the "
                                               "Looker; Mira watches with her Logbook. Signora Ines stands at the table. Coil sits on "
                                               "the rim frame's corner. No tiles on the card; R is at the start, not moved.")
    p.raw(table_front(20, 104, 140))
    bx = img_at(p, "cad-maze-r.svg", 90, 104.2, w=76)
    wand_under(p, bx[0], bx[1] + bx[3] * 0.80, bx[2], 70, wand_w=52)
    p.coil("question", x=bx[0] + 6, base=bx[1] + bx[3] * 0.42, h=9, face="r")
    p.char("ines", "stand", "l", x=164, base=146, h=118)
    p.char("pia", "build", "r", x=34, base=150, h=74)
    p.char("teo", "look", "l", x=136, base=166, h=70)
    p.char("mira", "write", "r", x=12, base=140, h=70)
    pg.save(F("cover.svg"))


# ================================================================ map mark + its worked example
def wand_mark(cx, cy, s=1.0):
    """the worked-example drawing: a runner on a line, the wand under the line (three dots)"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})">'
            f'<circle cx="0" cy="-3.2" r="2.4" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M-7,-0.6 L7,-0.6" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="-6" y="0.4" width="12" height="2.6" rx="1.3" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>'
            + "".join(f'<circle cx="{1 + 1.8 * k:.1f}" cy="1.7" r="0.4" fill="{INK}"/>' for k in range(3)) + "</g>")


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: circle 20 is marked; Mira points at "
                                                        "circle 21, where a runner sits on a line with the wand drawn under it; the "
                                                        "dotted trail to circle 22 is half coloured. Coil on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(wand_mark(38, 19, 0.75))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + wand_mark(9.5, 17, 1.0)
            + "".join(f'<rect x="16.5" y="{17.6 - 2.2 * k:.1f}" width="8" height="2.2" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>' for k in range(4))
            + f'<path d="M14,19.8 L27,19.8" stroke="{INK}" stroke-width="0.5"/><circle cx="18.6" cy="9.4" r="1.9" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            + f'<rect x="21" y="20.6" width="7" height="2" rx="1" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
            + T(4, 5.0, "21", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "22", size=TXT))
    t = ("Worked example for circle 21, drawn by a child: on the left the runner on a line with the wand under it; on the right "
         "a tall stack with the runner left on top and the wand slid away; the trail to circle 22 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    fridge = (f'<rect x="8" y="1" width="24" height="28" rx="1.5" fill="#f2f4f6"/><path d="M8,11 L32,11" stroke-width="0.4"/>'
              f'<rect x="28.5" y="4" width="1.2" height="5" fill="{MIST}"/><rect x="28.5" y="14" width="1.2" height="8" fill="{MIST}"/>'
              f'<rect x="13" y="13" width="10" height="12" fill="#ffffff" stroke-width="0.4"/><path d="M15,22 q3,-6 6,0" fill="none" stroke="{SKY}" stroke-width="0.6"/>'
              f'<circle cx="18" cy="13.4" r="1.4" fill="{CORAL}"/>')
    tile("life-fridge.svg", fridge, "A child's drawing held on a fridge door by one small round magnet.")
    cup = (f'<rect x="5" y="3" width="30" height="24" fill="#d9b98c"/><path d="M20,3 L20,27" stroke-width="0.5"/>'
           f'<rect x="17.5" y="12" width="2" height="5" fill="{MIST}"/><rect x="20.5" y="12" width="2" height="5" fill="#5a616b"/>'
           f'<circle cx="16" cy="15" r="0.8" fill="{INK}"/><circle cx="24" cy="15" r="0.8" fill="{INK}"/>')
    tile("life-cupboard.svg", cup, "Two cupboard doors closed; a small magnet on the frame meets a steel plate on the door.")
    rec = (f'<path d="M6,29 L10,18 L30,18 L34,29 Z" fill="#9aa3ad"/><path d="M20,1 L20,8" stroke-width="0.8"/>'
           f'<rect x="12" y="8" width="16" height="4" rx="1" fill="#5a616b"/>'
           f'<rect x="15" y="13" width="4" height="5" fill="#c9ced4"/><rect x="21" y="13.5" width="4" height="4.5" fill="#c9ced4"/>'
           f'<rect x="12" y="22" width="4" height="5" fill="#e2e6ea"/><rect x="24" y="22" width="4" height="5" fill="#e2e6ea"/>')
    tile("life-recycling.svg", rec, "A big magnet over a pile of rubbish lifts steel cans; aluminium cans stay behind in the pile.")
    pen = (f'<path d="M4,10 L36,10 L36,22 Q20,26 4,22 Z" fill="{PLUM}"/><path d="M4,10 Q20,6 36,10" fill="#8f6bb3"/>'
           f'<circle cx="20" cy="10" r="1.2" fill="#5a616b"/><circle cx="20" cy="12.2" r="1.2" fill="#5a616b"/>'
           f'<path d="M8,16 L32,16" stroke-width="0.3" stroke-dasharray="1 1"/>')
    tile("life-pencilcase.svg", pen, "A cloth pencil case that closes with two magnets sewn inside its flap.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "40 min (6–8), 50 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 2.79 h, 88.9 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-4"], "top-up: one disc magnet; builds on: measure and compare", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: the maze puzzle (type M, walls)
def clip_boat(cx, cy, s=1.0):
    """a paper-clip boat: a little hull with a paper clip as its sail (line art)"""
    k = s / 16.0
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({k * 16 / 10:.3f})" fill="none" stroke="{INK}" stroke-width="0.6">'
            f'<path d="M-5,2 L5,2 L3.5,4.5 L-3.5,4.5 Z" fill="#ffffff"/>'
            f'<path d="M0,2 L0,-5.5 Q2.2,-5.5 2.2,-3.5 L2.2,0.5 Q2.2,1.6 1.1,1.6 Q0,1.6 0,0.5"/>'
            f'<path d="M-2.6,-4.5 L-2.6,0.8 Q-2.6,1.8 -1.6,1.8"/></g>')


def harbour(cx, cy, s=1.0):
    k = s / 16.0 * 1.6
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({k:.3f})" fill="#ffffff" stroke="{INK}" stroke-width="0.6">'
            f'<path d="M-5,5 L-5,-1 L5,-1 L5,5"/><path d="M-5,-1 L-5,-5 L-2,-5 L-2,-1"/><path d="M-6,5 L6,5"/>'
            f'<path d="M-4,2.5 q1.5,-1 3,0 q1.5,1 3,0 q1.5,-1 3,0" fill="none"/></g>')


def activity():
    import activities as A
    A.maze(F("activity.svg"), cols=10, rows=6, seed=7, h=78, theme="walls", start_icon=clip_boat, end_icon=harbour,
           start_label="Boat", end_label="Harbour", title="The maze puzzle",
           task="Help Teo steer the paper-clip boat to the harbour: draw its path")
    pg = ComicPage("Maze puzzle story", h=48, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("humroom", pan=0.25, zoom=2.0).alt("At a table, Teo and Pia lean over a paper maze that Pia drew; Signora "
                                                          "Ines stands at the table with them.")
    p.char("teo", "think", "r", x=62, base=50, h=46)
    p.char("pia", "point", "l", x=122, base=50, h=44)
    p.char("ines", "stand", "l", x=164, base=56, h=58)
    p.raw(table_front(20, 43, 140))
    p.raw(f'<path d="M72,43 L112,43 L108,38.5 L76,38.5 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.caption("Pia drew a maze for Teo.", x=3, y=3, w=46)
    pg.save(F("activity-scene.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"))


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="EM-1")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
