#!/usr/bin/env python3
"""DY-5 comic script (14 pages, tools/booklet_format.py DY-5; guide design/COMIC_HOWTO.md). Helper code (bubble placement and
tail lint, the Logbook, build pose) copied from content/DY-4/illustrations/make_comic.py, never its content.

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12); also the cover, facts strip, who's who,
map-mark panel and its worked example, the four everyday-life tiles and the page-14 activity (design your own glider).
The glider and caps are CAD renders from make_comic_figs.py (run it first). Every word is a bubble, a caption, an fx or
an art unit through A() (tools/l10n.py); no English word is drawn into the art otherwise.

Held on every panel (script.md): every launch is a gentle, level push from the shoulder along the empty lane; everyone
else stands behind the tape launch line; Signora Ines stands beside the line, within reach, in every lane scene; no
glider points at a face; one glider in the air at a time; the printer is never running with a child near it. Before page
11 no picture shows which cap glides: no flight with cap 1 or cap 2, the caps differ only by their dots, the picture cards
are three equal options.

Run: .venv/bin/python content/DY-5/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WALL, WALL_D = "#e4ddd0", "#cdbfa6"
FLOOR = "#b9aa92"
GROUND, GROUND_D = "#cfc7b8", "#b9b0a0"
GLASS = "#cfe3f3"
CARD, CARD_D = "#d9b98c", "#b8935f"
SKIN, SKIN_L = "#e9b98f", "#f1c9a5"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


def A(key, src):
    """words drawn into the art: translatable through tools/l10n.py (unit art.<key>); '|' is a line break.
    The English build has no hook and keeps src."""
    import comic as _c
    f = getattr(_c, "l10n_art", None)
    return f(key, src) if f else src


def AL(key, src):
    return [q.strip() for q in A(key, src).split("|")]


def wfit(w, lines, src, pad):
    """a card holding translated words grows to them (the English card keeps its drawn width)"""
    from comic import text_w
    return w if lines == src else max(w, max(text_w(q, TXT) for q in lines) + pad)


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


# ---------------------------------------------------------------- scenery (panel mm)
def courtyard(p, ground=96.0, balcony=None, door=None, windows=True):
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
                 f'<rect x="{dx:.2f}" y="{ground - 44:.2f}" width="{dw:.2f}" height="44" fill="#3b3f46" stroke="{INK}" stroke-width="0.4"/>')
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




# s4 prereview: the build pose of the asset library holds a prop (Mira a purple gear, Pia a blue block and a
# screwdriver, Teo a toy car and a spanner). In DY-5 the hands hold spinners or a card, and the prop showed half-hidden
# under them (p5, p6, p11, p12). build() draws the same symbol inline with the prop elements removed; traits (Teo's
# Looker, Pia's hearing aid, Mira's glasses) are untouched.
BUILD_PROPS = {
    "mira": [r'<path d="M110,115 L112\.8,117\.5[^"]*"[^>]*/>', r'<circle cx="100" cy="115" r="4"[^>]*/>'],
    "pia": [r'<path d="M86,117 L98,117 L98,133 L86,133 Z"[^>]*/>', r'<circle cx="92" cy="125" r="2\.6"[^>]*/>',
            r'<path d="M103,123 L118,109"[^>]*/>', r'<path d="M110,131 L115,126"[^>]*/>'],
    "teo": [r'<path d="M105,133 L110,138"[^>]*/>', r'<path d="M85,151 L85,144[^"]*"[^>]*/>',
            r'<circle cx="(92|109)" cy="152" r="4"[^>]*/>'],
}


def build(p, who, face, x, base, h):
    """a child in the build pose, hands empty for what the panel puts in them (see BUILD_PROPS)"""
    import re
    from comic import symbols
    p.char(who, "build", face, x=x, base=base, h=h)
    _, sid, lx, ty, w, hh = p.layers.pop()
    sym = symbols()[sid]
    inner = re.sub(r'^<symbol[^>]*>(<title>.*?</title>)?|</symbol>$', "", sym, flags=re.S)
    for pat in BUILD_PROPS[who]:
        inner, n = re.subn(pat, "", inner)
        assert n, (sid, pat)
    vb = re.search(r'viewBox="([^"]+)"', sym).group(1)
    p.raw(f'<svg x="{lx:.2f}" y="{ty:.2f}" width="{w:.2f}" height="{hh:.2f}" viewBox="{vb}">{inner}</svg>')


def hand_at(x, base, h, pose):
    """where a character's hand is in the asset symbol (measured on the contact sheet, as in FL-3 / MS-2), panel mm"""
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


# ---------------------------------------------------------------- Signor Aldo (drawn here; not in the asset library)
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
    if pose in ("hold", "fix"):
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




def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    _, h = WW.whoswho(order, F("whoswho.svg"), w=182.0)
    print(f"whoswho.svg: {h:.1f} mm high")


# ---------------------------------------------------------------- the Hum Room (panel mm)
def humroom(p, floor=None, window=(None, None, None), rain=True, printer=None, shelf=None):
    """the basement workshop: a plain wall, a high window (x, y, w) with rain streaks, the floor from `floor` down;
    printer = x of the switched-off printer on a low cupboard (drawn small, no light on)"""
    w, h = p.w, p.h
    floor = floor if floor is not None else h * 0.72
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{floor:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{floor:.2f}" width="{w:.2f}" height="{h - floor:.2f}" fill="{FLOOR}"/>',
         f'<path d="M0,{floor:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.5"/>']
    wx, wy, ww = window
    if wx is not None:
        wh = ww * 0.45
        o.append(f'<rect x="{wx:.2f}" y="{wy:.2f}" width="{ww:.2f}" height="{wh:.2f}" fill="{GLASS}" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{wx + ww / 2:.2f},{wy:.2f} v{wh:.2f}" stroke="{WALL_D}" stroke-width="0.9"/>')
        if rain:
            for i in range(int(ww / 3)):
                x0 = wx + 1.5 + i * 3.0
                y0 = wy + 1.5 + (i * 7) % max(1, int(wh - 6))
                o.append(f'<path d="M{x0:.2f},{y0:.2f} l-1.2,4" stroke="#7aa6cf" stroke-width="0.45" stroke-linecap="round"/>')
    if printer is not None:
        px = printer
        o.append(f'<rect x="{px - 9:.2f}" y="{floor - 14:.2f}" width="18" height="14" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<rect x="{px - 7:.2f}" y="{floor - 27:.2f}" width="14" height="13" fill="#d7dbe0" stroke="{INK}" stroke-width="0.45"/>'
                 f'<rect x="{px - 5:.2f}" y="{floor - 25:.2f}" width="10" height="8" fill="#eef1f4" stroke="{INK}" stroke-width="0.3"/>'
                 f'<circle cx="{px + 5:.2f}" cy="{floor - 15.6:.2f}" r="0.7" fill="#8c959f"/>')
    if shelf:
        sx, sy, sw = shelf
        o.append(f'<rect x="{sx:.2f}" y="{sy:.2f}" width="{sw:.2f}" height="2.2" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))
    return floor


def bench(x, y, w):
    """the Hum Room workbench seen from the front (its top at y), down to the panel foot"""
    return table_front(x, y, w)


def looker(x, y, s=1.0):
    """Teo's Looker (a magnifier)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle cx="0" cy="0" r="3.6" fill="#e8f3fb" stroke="{INK}" stroke-width="0.8"/>'
            f'<path d="M2.6,2.6 L6.4,6.4" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def arc(cx, cy, rx, ry, a0, a1, w=0.6, hs=1.8, colour=INK):
    import cadfig as CF
    return CF.arc_arrow(cx, cy, rx, ry, a0, a1, w=w, hs=hs, colour=colour)




# ================================================================ DY-5 scenery and props (panel mm)
GRASS, GRASS_D, POT = "#a9cf8a", "#86b46a", "#c8734a"


def lane(p, horizon=50.0, bench=None, pots=True, tape=None):
    """the Spindle Street courtyard lane: wall at the back, the long lane of grass running away between flowerpots,
    the old bench far away (bench = x), the tape launch line across the grass at y = tape"""
    w, h = p.w, p.h
    p.tint(GRASS)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{horizon:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{horizon:.2f}" width="{w:.2f}" height="{h - horizon:.2f}" fill="{GRASS}"/>',
         f'<path d="M0,{horizon:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.5"/>']
    for wx in range(8, int(w), 28):
        o.append(f'<rect x="{wx}" y="{max(3, horizon - 34):.2f}" width="10" height="13" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>')
    for i in range(1, 5):
        yy = horizon + (h - horizon) * i / 5
        o.append(f'<path d="M{3 + i * 7},{yy:.2f} q2,-2 4,0 M{w - 12 - i * 5},{yy - 3:.2f} q2,-2 4,0" fill="none" stroke="{GRASS_D}" stroke-width="0.5"/>')
    if pots:
        for x, y, s in ((4, horizon + 4, 0.6), (w - 8, horizon + 4, 0.6), (2, horizon + 26, 1.0)):
            o.append(f'<path d="M{x - 4 * s:.2f},{y - 6 * s:.2f} h{8 * s:.2f} l-1.2,{6 * s:.2f} h{-5.6 * s:.2f} Z" fill="{POT}" stroke="{INK}" stroke-width="0.4"/>'
                     f'<circle cx="{x:.2f}" cy="{y - 8 * s:.2f}" r="{3 * s:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>')
    if bench is not None:
        o.append(old_bench(bench, horizon + 1.5, 0.6))
    if tape is not None:
        o.append(f'<path d="M0,{tape:.2f} L{w:.2f},{tape - 3:.2f}" stroke="#f2f2f2" stroke-width="2.2"/>'
                 f'<path d="M0,{tape:.2f} L{w:.2f},{tape - 3:.2f}" stroke="{INK}" stroke-width="0.25" stroke-dasharray="3 2"/>')
    p.raw("".join(o))


def old_bench(x, y, s=1.0):
    """the old wooden bench at the far end of the lane (feet at y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="{0.5 / s:.2f}">'
            f'<rect x="-10" y="-9" width="20" height="2.4" fill="{WOOD}"/><rect x="-10" y="-14" width="20" height="2.2" fill="{WOOD}"/>'
            f'<path d="M-8,-6.6 v6.6 M8,-6.6 v6.6 M-8,-12 v3 M8,-12 v3" stroke="{WOOD_D}" stroke-width="{1.2 / s:.2f}"/></g>')


def pcard(x, y, w, kind, rot=0):
    """a small hand-drawn picture card held up: dive, glide or swoop (no words), the same size for all three"""
    h = w * 0.62
    gy = h * 0.78
    if kind == "dive":
        d = f"M{w * 0.15:.2f},{h * 0.25:.2f} Q{w * 0.3:.2f},{h * 0.3:.2f} {w * 0.38:.2f},{gy:.2f}"
    elif kind == "glide":
        d = f"M{w * 0.15:.2f},{h * 0.25:.2f} Q{w * 0.3:.2f},{h * 0.45:.2f} {w * 0.88:.2f},{gy:.2f}"
    else:
        d = f"M{w * 0.15:.2f},{h * 0.35:.2f} Q{w * 0.3:.2f},{-h * 0.15:.2f} {w * 0.42:.2f},{gy:.2f}"
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" '
            f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/><path d="M{w * 0.06:.2f},{gy:.2f} H{w * 0.94:.2f}" stroke="{LEAF}" stroke-width="0.6"/>'
            f'<path d="{d}" fill="none" stroke="{PLUM}" stroke-width="0.6" stroke-dasharray="1.2 0.8"/></g>')


def paper_plane(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s})"><path d="M0,0 L12,3 L0,5 L2,3 Z" fill="#ffffff" '
            f'stroke="{INK}" stroke-width="{0.45 / s:.2f}" stroke-linejoin="round"/><path d="M2,3 L12,3" stroke="{INK}" stroke-width="{0.3 / s:.2f}"/></g>')


def note(x, y, w, h, body="", rot=0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" '
            f'stroke="{INK}" stroke-width="0.45"/><circle cx="{w / 2:.2f}" cy="1.6" r="0.9" fill="{CORAL}"/>{body}</g>')


def caps_row(p, cx, bottom, w=12.0, gap=2.0):
    for i, n in enumerate((1, 2, 3)):
        img_at(p, f"cad-cap-{n}.svg", cx + (i - 1) * (w + gap), bottom, w=w)


def hold_glider(p, who, face, x, base, h, name="cad-glider-cap3tape.svg", gw=None, dy=0.0):
    """a child in the build pose holding the glider level at the shoulder, nose to the right (face 'r') of the panel"""
    build(p, who, face, x, base, h)
    hx, hy = hand_at(x, base, h, "build")
    gw = gw or h * 0.9
    return img_at(p, name, hx + gw * 0.25, hy + 2 + dy, w=gw)


PAGES = []

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The Spindle Street courtyard on a calm sunny afternoon. A paper aeroplane drifts down the long lane of "
                    "grass between the flowerpots towards the old bench at the far end. Mira, Teo and Pia stand on the "
                    "courtyard ground watching it; Signora Ines stands beside them. No printed glider yet.")
lane(p, horizon=58.0, bench=70.0)
p.raw(f'<path d="M14,40 Q44,30 66,52" fill="none" stroke="{MIST}" stroke-width="0.5" stroke-dasharray="1.2 1.2"/>' + paper_plane(64, 50, 0.8, 30))
p.char("mira", "stand", "r", x=12, base=130, h=50)
p.char("teo", "surprised", "r", x=32, base=132, h=54)
p.char("pia", "point", "r", x=52, base=130, h=48)
p.char("ines", "stand", "l", x=78, base=130, h=74)
p.caption("A paper aeroplane drifts all the way to the old bench.", x=2.5, y=2.5, w=44)
say(p, "teo", "Whoa! That is about 25 steps!")

p = pg.panel(1).alt("The courtyard notice board by the gate. Signora Rosa pins up a note with a drawing of a glider. Mira, "
                    "Teo and Pia crowd round it.")
courtyard(p, ground=96.0, windows=False)
p.raw(f'<rect x="20" y="22" width="56" height="40" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
      + note(34, 28, 26, 26, f'<path d="M5,16 L21,16 M12,16 l-2,-6 h5 Z M18,16 l2,-5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             + paper_plane(4, 7, 1.4, 0), rot=-3)
      + f'<path d="M30,62 v34 M66,62 v34" stroke="{WOOD_D}" stroke-width="1.6"/>')
p.char("rosa", "talk", "r", x=14, base=130, h=88)
p.char("pia", "cheer", "l", x=58, base=132, h=46)
p.char("mira", "stand", "l", x=76, base=130, h=48)
p.caption("Signora Rosa pins up a note.", x=48, y=2.5, w=38)
say(p, "rosa", "A glide contest, down the lane!", avoid=[(20, 22, 76, 62)])
say(p, "pia", "I will build a real glider!", avoid=[(20, 22, 76, 62)])

p = pg.panel(2).alt("The Hum Room. The printer stands switched off and cool on its cupboard. Signora Ines lifts two light, "
                    "printed wing panels off the plate. The children wait by the door, away from the printer.")
fl = humroom(p, floor=96.0, window=(30.0, 8.0, 26.0), rain=False, printer=80.0)
p.raw(f'<rect x="2" y="{fl - 50}" width="22" height="50" fill="#8a6d57" stroke="{INK}" stroke-width="0.5"/>')
p.char("teo", "stand", "r", x=8, base=130, h=40)
p.char("mira", "stand", "r", x=20, base=130, h=42)
p.char("ines", "talk", "l", x=54, base=130, h=90)
hx, hy = hand_at(54, 130, 90, "talk-l")
p.raw(f'<g transform="translate({hx - 16:.2f},{hy - 6:.2f}) rotate(-8)"><rect x="0" y="0" width="20" height="5" fill="#f3efe2" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="0" y="6" width="20" height="5" fill="#f3efe2" stroke="{INK}" stroke-width="0.5"/></g>')
p.caption("Signora Ines prints the wing panels.", x=2.5, y=2.5, w=40)
say(p, "ines", "This filament prints hot. My job.", 22, 40, w=34)
say(p, "ines", "Now they are cool. Here you go!", 75, 66, w=25)

p = pg.panel(3).alt("The workbench. Pia proudly holds up her glider: the wing panels on the skewer, cap 3 with three dots on "
                    "the nose, wrapped in thick tape, and two spare fins taped on. Coil on the bench, antennae dotted. Signora "
                    "Ines at the bench. Nothing flies.")
fl = humroom(p, floor=84.0, rain=False)
p.raw(bench(2, 110, 84))
b = hold_glider(p, "pia", "r", 22, 128, 74, gw=56)
p.raw(f'<path d="M{b[0] + b[2] * 0.62:.2f},{b[1] + 3:.2f} l3,-6 h4 l-1,6 Z M{b[0] + b[2] * 0.42:.2f},{b[1] + 4:.2f} l3,-6 h4 l-1,6 Z" '
      f'fill="#f3efe2" stroke="{INK}" stroke-width="0.4"/>')
p.coil("wait", x=60, base=110, h=9, face="l")
p.char("ines", "stand", "l", x=80, base=130, h=96)
sa(p, "pia", "Cap 3 and extra tape. Just in case!", "r", 30, dy=-36)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 ------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The lane. Signora Rosa points at her note: two small drawings, a glider landing flat on its belly with a "
                    "tick, and a glider stuck nose-first in the grass with a cross. Teo and Mira listen.")
lane(p, horizon=40.0, bench=70.0)
nb = (f'<path d="M3,12 H23" stroke="{LEAF}" stroke-width="0.6"/>' + paper_plane(5, 8, 1.1, 0)
      + f'<path d="M25,6 l2,3 l4,-6" fill="none" stroke="{LEAF}" stroke-width="1"/>'
      + f'<path d="M3,26 H23" stroke="{LEAF}" stroke-width="0.6"/>' + paper_plane(10, 16, 1.0, 60)
      + f'<path d="M25,18 l5,5 M30,18 l-5,5" stroke="{CORAL}" stroke-width="1"/>')
p.raw(note(46, 44, 34, 30, nb, rot=2))
p.char("rosa", "talk", "r", x=24, base=132, h=90)
hx, hy = hand_at(24, 132, 90, "talk-r")
p.char("teo", "stand", "l", x=66, base=134, h=46)
p.char("mira", "stand", "l", x=82, base=132, h=48)
p.caption("The rule: reach the old bench and land on its belly.", x=2.5, y=2.5, w=56)
say(p, "rosa", "Never nose-first!", avoid=[(46, 44, 82, 76)])

p = pg.panel(1).alt("The workbench. Three printed caps stand in a row: the same round shape and size, with one, two and three "
                    "dots. Mira counts the dots with her pencil. Signora Ines at the bench.")
fl = humroom(p, floor=84.0, rain=False)
p.raw(bench(2, 108, 84))
caps_row(p, 44, 108.3, w=14, gap=3)
p.char("mira", "point", "r", x=14, base=124, h=70)
p.char("ines", "stand", "l", x=80, base=130, h=96)
sa(p, "mira", "Cap 1, cap 2, cap 3.", "r", 26, dy=-38)
sa(p, "mira", "Same outside. Different dots.", "r", 26, dy=-14)

p = pg.panel(2).alt("Teo shows three picture cards he drew, all the same size: a path that drops steeply, a long gentle "
                    "path, a path that goes up then drops. Coil sits beside the cards; Mira and Pia look.")
fl = humroom(p, floor=80.0, rain=False)
p.raw(bench(2, 106, 84))
for i, k in enumerate(("dive", "glide", "swoop")):
    p.raw(pcard(30 + i * 19, 92, 17, k, rot=-3 + 3 * i))
p.coil("idle", x=88 - 6, base=106, h=8, face="l")
p.char("teo", "talk", "r", x=14, base=126, h=74)
p.char("mira", "stand", "l", x=58, base=88, h=30)
p.char("pia", "stand", "l", x=76, base=88, h=28)
p.caption("Teo, Mira, Pia and Coil the snail get ready.", x=2.5, y=2.5, w=48)
say(p, "teo", "I made picture cards. Dive, glide, swoop.", avoid=[(28, 88, 88, 106)])

p = pg.panel(3).alt("Mira opens her sun-yellow Logbook at a small drawing of a long beam on a ridge, tipped down on the end with the red weight. Teo and "
                    "Pia listen. Signora Ines at the bench. No glider in the Logbook.")
fl = humroom(p, floor=92.0, rain=False)
p.char("mira", "talk", "r", x=20, base=116, h=70)
p.char("teo", "stand", "l", x=58, base=124, h=54)
p.char("ines", "stand", "l", x=80, base=128, h=96)
p.raw(bench(2, 104, 80))
beam = (f'<path d="M12,10 l2,-3 l2,3 Z" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.3"/>'
        f'<path d="M3,5 L25,9" stroke="{WOOD}" stroke-width="1.4"/><rect x="21" y="5.2" width="4" height="3" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>')  # r1 D: tipped down on the weighted side
p.raw(logbook(18, 95, 28, 11, rot=-4, under=beam))
sa(p, "mira", "A long beam tips to its heavy side.", "r", 34, dy=-46)
sa(p, "mira", "Balance it, and both sides sit level.", "r", 30, dy=-16)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=166, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
p = pg.panel(0).alt("The lane, a strip of tape on the grass as the launch line. Pia stands behind it holding her taped glider "
                    "level at her shoulder, nose down the empty lane. Teo, behind the line, holds up both hands. Signora Ines "
                    "beside the line, within reach. Nothing flies.")
lane(p, horizon=22.0, bench=70.0, pots=False, tape=H6 - 8)
p.char("teo", "surprised", "r", x=12, base=H6 + 4, h=50)
hold_glider(p, "pia", "r", 40, H6 + 4, 54, gw=40)
p.char("ines", "stand", "l", x=80, base=H6 + 2, h=66)
say(p, "teo", "Wait! Guess first, then go!")

p = pg.panel(1).alt("Signora Ines beside the line, hands in her pockets, asking. Pia has lowered the glider and taps the "
                    "taped cap 3.")
lane(p, horizon=22.0, pots=False, tape=H6 - 6)
p.char("ines", "ask", "l", x=74, base=H6 + 8, h=80)
b = hold_glider(p, "pia", "r", 18, H6 + 8, 56, gw=36, dy=8)
say(p, "ines", "Which cap flies long and smooth?")
say(p, "pia", "My guess: cap 3, heavy like a stone.")

p = pg.panel(2).alt("Teo holds cap 1 up on one finger, a leaf drawn in the air beside it. Mira writes in her Logbook, pointing "
                    "at cap 2. Signora Ines beside them. No paths drawn.")
lane(p, horizon=22.0, pots=False)
p.char("ines", "stand", "r", x=8, base=H6 + 2, h=60)
p.char("teo", "point", "r", x=30, base=H6 + 6, h=52)
hx, hy = hand_at(30, H6 + 6, 52, "point-r")
img_at(p, "cad-cap-1.svg", hx + 2, hy - 1, w=9)
p.raw(f'<path d="M{hx + 8:.2f},{hy - 12:.2f} q5,-5 10,0 q-5,5 -10,0 Z M{hx + 8:.2f},{hy - 12:.2f} l10,0" fill="{LEAF}" stroke="{INK}" stroke-width="0.35"/>')
p.char("mira", "write", "l", x=70, base=H6 + 6, h=52)
img_at(p, "cad-cap-2.svg", 58, H6 - 2, w=9)  # s4: was at 82, under the bubble
say(p, "teo", "My guess: cap 1, light like a leaf.")
say(p, "mira", "My guess: cap 2, the middle one.", x=77.4, y=30.0, w=21)  # s4: right of Teo's bubble, so caps 1 and 2 stay visible

p = pg.panel(3).alt("The three children behind the tape line, each holding up a different picture card: Pia the steep path, "
                    "Teo the up-then-down path, Mira the long gentle path. Teo holds the box of caps under his arm. Signora "
                    "Ines beside the line. No flight, no path on the grass.")
lane(p, horizon=22.0, pots=False, tape=H6 - 4)
p.char("ines", "stand", "r", x=9, base=H6 - 2, h=64)
for who, x, h, kind in (("pia", 34, 46, "dive"), ("teo", 54, 50, "swoop"), ("mira", 74, 48, "glide")):
    build(p, who, "l" if who == "mira" else "r", x, H6 + 6, h)
    hx, hy = hand_at(x, H6 + 6, h, "build")
    p.raw(pcard(hx - 7, hy - 1, 14, kind))
p.caption("Your turn! Guess first, then turn the page.", x=24, y=2.5, w=62)
say(p, "teo", "Guess, then go!")
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The lane. Pia, behind the tape line, has just launched her taped cap-3 glider with a gentle, level push. "
                    "Well short of the old bench it hits the grass nose-first. Teo and Mira behind the line; Signora Ines "
                    "beside the line, within reach.")
lane(p, horizon=40.0, bench=76.0, tape=118.0)
p.raw(f'<path d="M30,70 Q40,72 46,90" fill="none" stroke="{MIST}" stroke-width="0.5" stroke-dasharray="1.2 1.2"/>'
      f'<g transform="rotate(38 46 96)">')
g = img_at(p, "cad-glider-cap3tape.svg", 46 + 12, 100, w=38)  # s4: was 28, too small
p.raw('</g>')
p.char("pia", "point", "r", x=16, base=132, h=58)
p.char("teo", "worry" if False else "surprised", "r", x=4, base=136, h=40)
p.char("ines", "stand", "l", x=82, base=132, h=74)
p.fx("Thud!", 62, 84, size=7, rot=-8)
p.caption("Nose-first. Again. And again.", x=2.5, y=2.5, w=40)
say(p, "pia", "More tape!", avoid=[(36, 72, 76, 104)])

p = pg.panel(1).alt("Pia stops, the tape roll in her hand. Mira rests the glider on two fingertips: it tips forward, nose "
                    "down, far in front of the small arrow on the wing. Teo crouches behind the line. Signora Ines beside "
                    "them.")
lane(p, horizon=40.0, pots=False, tape=124.0)
build(p, "mira", "r", 30, 128, 74)
hx, hy = hand_at(30, 128, 74, "build")
p.raw(f'<g transform="rotate(12 {hx + 10:.2f} {hy + 6:.2f})">')
img_at(p, "cad-glider-cap3tape.svg", hx + 12, hy + 8, w=44)
p.raw('</g>')
p.char("pia", "think", "l", x=70, base=130, h=52)
p.raw(f'<circle cx="62" cy="96" r="3" fill="#c9ced4" stroke="{INK}" stroke-width="0.4"/><circle cx="62" cy="96" r="1.2" fill="#ffffff"/>')
p.char("ines", "stand", "l", x=86, base=128, h=74)
say(p, "mira", "Like the beam, the heavy nose tips down.")
say(p, "pia", "The nose always lands first.") if False else None
p.char("teo", "think", "r", x=8, base=134, h=34)
say(p, "teo", "The nose always lands first.", avoid=[(hx, hy - 4, hx + 30, hy + 8)])

p = pg.panel(2).alt("Pia peels the tape off, pulls off the spare fins, takes cap 3 off and pushes on cap 2 with two dots. The "
                    "tape, the fins and cap 3 lie on the grass behind the line. Signora Ines watches.")
lane(p, horizon=40.0, pots=False)
b = hold_glider(p, "pia", "r", 24, 130, 76, name="cad-glider-cap2.svg", gw=56)
img_at(p, "cad-cap-3.svg", 60, 124, w=11)
p.raw(f'<circle cx="46" cy="122" r="3.4" fill="#c9ced4" stroke="{INK}" stroke-width="0.4"/><circle cx="46" cy="122" r="1.4" fill="#ffffff"/>'
      f'<path d="M66,124 l3,-6 h4 l-1,6 Z M73,126 l3,-6 h4 l-1,6 Z" fill="#f3efe2" stroke="{INK}" stroke-width="0.4"/>')
p.char("ines", "stand", "l", x=82, base=116, h=70)
say(p, "pia", "This time, I take things off.")

p = pg.panel(3).alt("Pia launches the cap-2 glider from behind the line with a gentle, level push. It dips, then glides long "
                    "and smooth down the empty lane. Teo holds up his glide card. Mira writes in her Logbook. Signora Ines "
                    "beside the line.")
lane(p, horizon=40.0, bench=78.0, tape=120.0)
p.raw(f'<path d="M20,80 Q30,86 44,82 T84,58" fill="none" stroke="{MIST}" stroke-width="0.5" stroke-dasharray="1.2 1.2"/>')
img_at(p, "cad-glider-cap2.svg", 74, 64, w=20)
p.char("pia", "cheer", "r", x=8, base=132, h=44)
build(p, "teo", "r", 26, 134, 48)
hx, hy = hand_at(26, 134, 48, "build")
p.raw(pcard(hx - 7, hy - 1, 14, "glide"))
p.char("mira", "write", "l", x=68, base=134, h=44)
p.char("ines", "stand", "l", x=86, base=132, h=70)
p.fx("Whoosh...", 46, 50, size=6, rot=-6)
say(p, "mira", "Cap 2 glides!", 52, 82, w=22)
say(p, "teo", "Cap 1 swooped up, then dropped.", 48, 108, w=24)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("Behind the line. Mira's Logbook shows three crosses for the taped flights. Her rubber hovers over them; "
                    "she stops. Pia points at the crosses.")
lane(p, horizon=40.0, pots=False)
p.char("mira", "write", "r", x=18, base=128, h=78)
p.char("pia", "point", "l", x=74, base=130, h=60)
crosses = "".join(f'<path d="M{3 + i * 7},4 l4,4 M{7 + i * 7},4 l-4,4" stroke="{CORAL}" stroke-width="0.8"/>' for i in range(3))
p.raw(logbook(28, 100, 34, 14, rot=-2, under=crosses + f'<rect x="20" y="9" width="7" height="3.2" rx="0.8" fill="#f2b8c6" stroke="{INK}" stroke-width="0.3"/>'))
say(p, "mira", "Erase the bad flights?", avoid=[(26, 96, 64, 118)])
say(p, "pia", "Keep it. It is evidence.", 58, 60, w=26)

p = pg.panel(1).alt("Saturday, the contest. Pia launches from behind the line with a gentle, level push; neighbours stand "
                    "behind her; Signora Ines beside the line. The cap-2 glider has glided past the old bench and lands flat on "
                    "its belly beside Coil. Signora Rosa stands beside the old bench, off the lane, and raises a flag.")
lane(p, horizon=44.0, bench=56.0, tape=124.0)
img_at(p, "cad-glider-cap2.svg", 74, 56, w=16)
p.coil("surprised", x=64, base=56, h=6, face="l")
p.char("rosa", "cheer", "l", x=84, base=70, h=40)
p.raw(f'<path d="M90,36 v-14" stroke="{INK}" stroke-width="0.6"/><path d="M90,22 l8,3 l-8,3 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>')
p.char("pia", "cheer", "r", x=22, base=134, h=56)
p.char("ines", "stand", "r", x=6, base=134, h=60)
p.char("teo", "cheer", "r", x=42, base=136, h=40)
p.caption("Saturday. Cap 2 glides past the old bench and lands on its belly.", x=2.5, y=2.5, w=60)
say(p, "rosa", "On its belly! It counts!", avoid=[(56, 40, 96, 60)])

p = pg.panel(2).alt("The Hum Room. The three children stand at the journey map; small drawings along the Courtyard trail: a "
                    "straw rocket, a spinning top, a magnet maze, a racer, a spinner, a glider. Mira reads from the Best Wrong "
                    "Guesses page. Signora Ines beside them.")
fl = humroom(p, floor=100.0, rain=False)
p.raw(f'<rect x="6" y="20" width="78" height="40" fill="#fff1c2" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M12,50 Q30,30 44,44 T78,32" fill="none" stroke="{CORAL}" stroke-width="1" stroke-dasharray="1.4 1.2"/>'
      + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' for x, y in ((12, 50), (24, 38), (36, 40), (48, 46), (62, 38), (76, 32)))
      + paper_plane(72, 30, 0.6, 0))
p.char("mira", "talk", "r", x=16, base=130, h=62)
p.char("pia", "stand", "l", x=50, base=132, h=50)
p.char("teo", "stand", "l", x=66, base=132, h=52)
p.char("ines", "stand", "l", x=84, base=130, h=70)
p.caption("The courtyard trail is done. Six builds!", x=2.5, y=2.5, w=50)
say(p, "mira", "Best wrong guess: Pia's stone.", avoid=[(6, 20, 84, 60)])
say(p, "pia", "A stone has no wings to glide!", avoid=[(6, 20, 84, 60)])

p = pg.panel(3).alt("Upstairs in Pia's kitchen. Pia's mother has put an old jug of cold purple red-cabbage water on the "
                    "table; a drop of lemon juice falls from a spoon she holds, and where it lands the purple turns pink. The "
                    "children look on from the table; Pia's mother's arm reaches in from the right holding the spoon. Coil on the window sill. No knife, no hot pan in view.")
p.tint("#f6efe2")
p.raw(f'<rect x="0" y="0" width="89" height="129" fill="#f6efe2"/><rect x="54" y="10" width="28" height="26" fill="{GLASS}" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="52" y="36" width="32" height="2.4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>'
      f'<rect x="2" y="96" width="85" height="4" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/><rect x="4" y="100" width="81" height="29" fill="{WOOD_D}"/>'
      f'<path d="M30,96 v-16 q0,-4 4,-4 h12 q4,0 4,4 v16 Z" fill="#8b5fb3" stroke="{INK}" stroke-width="0.5"/>'
      f'<ellipse cx="40" cy="80" rx="8" ry="2" fill="#e88bb0" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M40,62 q-1,3 0,4 q1,-1 0,-4 Z" fill="#f5e05a" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M34,56 l12,0 l3,-2" fill="none" stroke="#8c959f" stroke-width="1.2" stroke-linecap="round"/>'
      f'<path d="M89,40 Q66,44 52,54" fill="none" stroke="{INK}" stroke-width="7.4" stroke-linecap="round"/>'
      f'<path d="M89,40 Q66,44 52,54" fill="none" stroke="{SKY}" stroke-width="6" stroke-linecap="round"/>'
      f'<circle cx="49.5" cy="55" r="3.2" fill="{SKIN}" stroke="{INK}" stroke-width="0.5"/>')
p.coil("question", x=70, base=36, h=7, face="l")
p.char("teo", "surprised", "r", x=12, base=134, h=60)
p.char("pia", "stand", "l", x=72, base=136, h=52)
p.caption("A drop of lemon turns the purple water pink.", x=2.5, y=2.5, w=48)
say(p, "teo", "Pink? How?", avoid=[(28, 54, 52, 98)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=166, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Spindle Street courtyard on a calm sunny day; the long lane of grass between the flowerpots runs "
                        "away to the old bench at the far end. Pia holds the printed glider level at her shoulder behind a strip "
                        "of tape on the grass, nose pointing down the empty lane; Mira and Teo stand behind her; Signora Ines "
                        "beside the tape line. Coil on the old bench. The glider is not flying; no cap dots are readable.")
    lane(p, horizon=70.0, bench=120.0, tape=150.0)
    p.coil("idle", x=120, base=62, h=6, face="l")
    p.char("mira", "stand", "r", x=16, base=168, h=74)
    p.char("teo", "look", "r", x=36, base=170, h=78)
    build(p, "pia", "r", 70, 172, 96)
    hx, hy = hand_at(70, 172, 96, "build")
    img_at(p, "cad-glider-side.svg", hx + 22, hy + 2, w=64)
    p.char("ines", "stand", "l", x=164, base=168, h=118)
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def three_paths(x, y, s=1.0, circle=True):
    o = (f'<path d="M{x},{y} Q{x + 3 * s},{y} {x + 5 * s},{y + 8 * s}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
         f'<path d="M{x},{y} Q{x + 6 * s},{y + 2 * s} {x + 16 * s},{y + 8 * s}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
         f'<path d="M{x},{y} Q{x + 4 * s},{y - 7 * s} {x + 8 * s},{y + 8 * s}" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    if circle:
        o += f'<ellipse cx="{x + 11 * s:.2f}" cy="{y + 5 * s:.2f}" rx="{6 * s:.2f}" ry="{3.4 * s:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    return o


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: circle 23 is marked; Mira holds "
                                                        "her pencil at circle 24, where three paths start from one point, the "
                                                        "long gentle one circled; the dotted trail to circle 25 is half "
                                                        "coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(three_paths(33, 16, 0.55))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + three_paths(6, 12, 1.0) + T(4, 5.0, "24", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "25", size=TXT))
    t = ("Worked example for circle 24: a dashed circle with three paths drawn from one launch point, one dropping steeply, "
         "one long and gentle, one up then down; the long gentle one is circled. The trail to circle 25 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    gull = (f'<path d="M4,14 Q12,6 20,14 Q28,6 36,14 Q28,10 20,16 Q12,10 4,14 Z" fill="#ffffff"/>'
            f'<path d="M6,24 q4,-2 8,0 t8,0 t8,0" fill="none" stroke="{SKY}" stroke-width="0.6"/>')
    tile("life-gull.svg", gull, "A gull gliding on still, outstretched wings over the water.")
    plane = paper_plane(8, 10, 2.0, 0) + f'<path d="M8,10 l5,1.4 l0,2" fill="none" stroke-width="0.4"/>'
    tile("life-plane.svg", plane, "A paper aeroplane with extra paper folded at its nose.")
    kite = (f'<path d="M20,2 L28,10 L20,20 L12,10 Z" fill="{CORAL}"/><path d="M20,2 V20 M12,10 H28" stroke-width="0.3"/>'
            f'<path d="M20,20 q-3,3 0,5 q3,2 0,4" fill="none" stroke-width="0.5"/>'
            + "".join(f'<path d="M{18 + (i % 2) * 2},{22 + i * 2} l2,1 l-2,1 Z" fill="{SUN}" stroke-width="0.3"/>' for i in range(3)))
    tile("life-kite.svg", kite, "A kite with a long tail of bows at its back.")
    barrow = (f'<circle cx="10" cy="22" r="5" fill="#ffffff"/><circle cx="10" cy="22" r="1" fill="{INK}"/>'
              f'<path d="M6,14 L28,14 L24,20 L10,20 Z" fill="{SKY}"/><path d="M24,20 L36,24 M28,20 v6" stroke-width="0.8"/>'
              f'<rect x="10" y="9" width="7" height="5" fill="{WOOD}"/>')
    tile("life-barrow.svg", barrow, "A wheelbarrow with its load near the wheel.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-3"], "difficulty 3", 66, 1),
             (["icon-clock"], "40 min (6–8), 60 min (9–12)", 108, 1),
             (["icon-print-hours"], "print a day ahead: about 2.7 h, 64 g (LW-PLA set) (model)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 132, 9),
             (["arc-4"], "a clear lane 12 m long, outdoors or indoors (page 3); builds on: a beam balances level", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: design your own glider (activity D)
def activity():
    H = 48.0
    pg = ColourPage("Design your own glider", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The Hum Room workbench: Signora Ines stands beside the children; Mira, Teo and "
                        "Pia draw gliders for next year's contest on big sheets of paper propped on the bench. Each drawing "
                        "shows a glider from above and from the side, with a small arrow on its wing. Coil sits on the bench.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/>')
    p.char("ines", "stand", "r", x=10, base=52, h=46)
    p.char("mira", "write", "r", x=64, base=52, h=34)
    p.char("teo", "write", "r", x=110, base=52, h=36)
    p.char("pia", "write", "l", x=156, base=52, h=32)
    p.raw(f'<rect x="22" y="38" width="158" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    for i, x in enumerate((42, 88, 134)):
        p.raw(f'<rect x="{x - 16}" y="14" width="32" height="24" fill="#ffffff" stroke="{INK}" stroke-width="0.5" transform="rotate({-3 + 3 * i} {x} 26)"/>'
              f'<path d="M{x - 12},{22} h22 M{x - 5},{18} v8 h6 v-8 Z M{x + 8},{22} l2,-3" fill="none" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M{x - 12},{32} h22 M{x - 5},{31} h7 M{x + 8},{32} l2,-3" fill="none" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M{x - 3},{35.5} l1.2,-2 l1.2,2 Z" fill="none" stroke="{INK}" stroke-width="0.35"/>')
    p.coil("idle", x=174, base=38, h=6, face="l")
    pg.save(F("activity.svg"))


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="DY-5", extra={})
whos_who(sorted(set(CAST) | {"rosa", "coil", "ines"}))
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
