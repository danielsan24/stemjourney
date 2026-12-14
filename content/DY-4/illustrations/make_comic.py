#!/usr/bin/env python3
"""DY-4 comic script (14-page booklet: tools/booklet_format.py DY-4; guide design/COMIC_HOWTO.md). Helper code (bubble
placement and tail lint, the Logbook, Signor Aldo, the who's-who extension) copied from content/DY-2/illustrations/
make_comic.py, never its content.

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, the facts strip, the
who's who strip (+ Signor Aldo: he is not in design/style/assets.svg, so DY-2's drawing of him is reused unchanged), the
map-mark panel and its worked example (stamp), the four everyday-life tiles and the page-14 courtyard hunt (activity C).
Characters are <use>s of design/style/assets.svg (facing variants -l/-r, never mirrored). The spinners are the CAD
renders of make_comic_figs.py (run it first).

Held on every panel (script.md): every spin happens flat on the Hum Room workbench, with a finger and thumb, with
Signora Ines at the bench within reach; nobody throws a spinner or holds one up to a face; the printer stands switched
off. Before page 11 no picture shows a spinner turning back, a hooked arrow (except on Teo's / Mira's / Pia's guess
cards, which show their guesses), motion lines that differ between the spinners, or a filled tick card.

Run: .venv/bin/python content/DY-4/illustrations/make_comic.py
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
# screwdriver, Teo a toy car and a spanner). In DY-4 the hands hold spinners or a card, and the prop showed half-hidden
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
    """who's who for page 2: the library characters through tools/whoswho.py's own layout code, plus Signor Aldo (drawn
    here), so the strip names everyone the comic draws (pattern of content/AC-1 for Luca)."""
    import whoswho as WW
    import re
    import html
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    base, h = WW.whoswho(order, F(".whoswho-base.svg"), w=150.0)
    t = re.sub(r"(<text\b[^>]*>)([^<]*)(</text>)", lambda m: m.group(1) + "<![CDATA[" + html.unescape(m.group(2)) + "]]>" + m.group(3),
               open(base, encoding="utf-8").read())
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
    ty = 1 + 2 * r + 1.4 + 4.2 * 0.9
    txt = (f'<text x="{cx:.2f}" y="{ty:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.20" font-weight="700" fill="{INK}">Signor Aldo</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">neighbour on</text>'
           f'<text x="{cx:.2f}" y="{ty + 4.2 * 1.12 + 3.9 * 1.18:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.90" font-weight="500" fill="{INK}">the first floor</text>')
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t)
    hh = max(float(vb.group(2)), ty + 4.2 * 1.12 + 3.9 * 1.18 + 1.2)
    t = re.sub(r'viewBox="0 0 [\d.]+ [\d.]+" width="[\d.]+mm" height="[\d.]+mm"', f'viewBox="0 0 182.0 {hh:.1f}" width="182.0mm" height="{hh:.1f}mm"', t, 1)
    t = t.replace("</title>", "; Signor Aldo, neighbour on the first floor</title>", 1)
    t = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{m.group(1)}; Signor Aldo, neighbour on the first floor"', t, 1)
    t = t.replace("</svg>", a_head + txt + "</svg>")
    open(F("whoswho.svg"), "w", encoding="utf-8").write(t)
    print(f"whoswho.svg: + Signor Aldo, {hh:.1f} mm high")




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


def spinners_on(p, cx, top, w=16.0, gap=4.0, tag="bench"):
    """spinner 1 and spinner 2 lying side by side on a surface at `top`, the same render size"""
    b1 = img_at(p, f"cad-1-{tag}.svg", cx - (w + gap) / 2, top + 0.3, w=w)
    b2 = img_at(p, f"cad-2-{tag}.svg", cx + (w + gap) / 2, top + 0.3, w=w)
    return b1, b2


def card(x, y, w, kind, rot=0):
    """a guess card held up (drawn; words >= 4.6 mm): 'stop' two spinners with a stop dot under each; 'hard' two
    spinners with a '?' each and the word hard; 'two' spinner 2 circled"""
    h = w * 0.62
    hard = " ".join(AL("hard", "hard?"))
    if kind == "hard":
        x, w = x - (wfit(w, [hard], ["hard?"], 2.0) - w) / 2, wfit(w, [hard], ["hard?"], 2.0)
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>']
    def sp(cx, cy, col, s=1.0):
        return f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{w * 0.17 * s:.2f}" ry="{w * 0.06 * s:.2f}" fill="{col}" stroke="{INK}" stroke-width="0.3"/>'
    if kind == "stop":
        for i, col in enumerate((SKY, CORAL)):
            cx = w * (0.28 + 0.44 * i)
            o.append(sp(cx, h * 0.32, col) + f'<circle cx="{cx:.2f}" cy="{h * 0.7:.2f}" r="{w * 0.065:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>')
    elif kind == "hard":
        for i, col in enumerate((SKY, CORAL)):
            cx = w * (0.28 + 0.44 * i)
            o.append(sp(cx, h * 0.22, col, 0.9))
        o.append(T(w * 0.5, h * 0.92, hard, size=TXT))
    else:
        o.append(sp(w * 0.5, h * 0.5, CORAL, 1.5) + f'<ellipse cx="{w * 0.5:.2f}" cy="{h * 0.5:.2f}" rx="{w * 0.36:.2f}" ry="{h * 0.36:.2f}" fill="none" stroke="{PLUM}" stroke-width="0.6"/>')
    o.append("</g>")
    return "".join(o), h


SHELF_EN = {("Spinner ___.", "Spin it to", "the _____."): None, ("1 ☐☐", "2 ☐☐"): None,
            ("Spinner 2. Spin it", "gently to the left."): None}   # the English cards keep their drawn width


def shelf_card(x, y, lines, w=46.0, rot=0):
    """the mystery-shelf card (words >= 4.6 mm)"""
    h = 2.5 + len(lines) * 6.0
    if tuple(lines) not in SHELF_EN:
        w = wfit(w, lines, None, 4.0)
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, t in enumerate(lines):
        o.append(T(2.0, 6.4 + i * 6.0, t, size=TXT, anchor="start", weight=700))
    o.append("</g>")
    return "".join(o), h


def looker(x, y, s=1.0):
    """Teo's Looker (a magnifier)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle cx="0" cy="0" r="3.6" fill="#e8f3fb" stroke="{INK}" stroke-width="0.8"/>'
            f'<path d="M2.6,2.6 L6.4,6.4" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/></g>')


def arc(cx, cy, rx, ry, a0, a1, w=0.6, hs=1.8, colour=INK):
    import cadfig as CF
    return CF.arc_arrow(cx, cy, rx, ry, a0, a1, w=w, hs=hs, colour=colour)


def hook(cx, cy, r, w=0.6, hs=1.7):
    import make_figs as MF
    return MF.hook_arrow(cx, cy, r, w=w, hs=hs)


def shelf_objects(x, y):
    """odd objects on the mystery shelf (top at y): a jar of marbles, a shell, a small bell, each with a small card"""
    return (f'<rect x="{x:.2f}" y="{y - 9:.2f}" width="7" height="9" rx="1" fill="#e8f3fb" stroke="{INK}" stroke-width="0.4"/>'
            + "".join(f'<circle cx="{x + 2 + 1.6 * (i % 3):.2f}" cy="{y - 2 - 2 * (i // 3):.2f}" r="0.8" fill="{c}"/>' for i, c in enumerate((CORAL, SKY, LEAF, SUN, PLUM)))
            + f'<path d="M{x + 12:.2f},{y:.2f} q4,-9 9,0 Z" fill="#f2d6c2" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + 27:.2f},{y:.2f} q0,-8 4,-8 q4,0 4,8 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            + "".join(f'<rect x="{x + dx:.2f}" y="{y + 2.5:.2f}" width="6" height="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>' for dx in (0.5, 13.5, 28)))




INES_ALT = "Signora Ines stands at the workbench, within reach."

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The Hum Room, the basement workshop of Spindle Street. Rain streams down the high window. Mira, Teo and "
                    "Pia hang their wet coats on hooks by the door; Teo's red boots drip on the mat. The printer stands "
                    "switched off on a cupboard in the corner. No spinners yet.")
fl = humroom(p, floor=100.0, window=(40.0, 10.0, 44.0), printer=76.0)
p.raw("".join(f'<circle cx="{x}" cy="40" r="1.1" fill="{INK}"/><path d="M{x - 4},{41} h8 l-1,22 h-6 Z" fill="{c}" stroke="{INK}" stroke-width="0.4"/>'
              for x, c in ((8, SKY), (20, SUN), (32, CORAL))))
p.raw(f'<rect x="4" y="{fl + 6}" width="40" height="6" rx="1" fill="#8a6d57" stroke="{INK}" stroke-width="0.4"/>')
p.char("mira", "stand", "r", x=14, base=124, h=56)
p.char("teo", "talk", "r", x=36, base=126, h=58)
p.char("pia", "stand", "l", x=60, base=124, h=52)
p.caption("Rain again. Teo, Mira and Pia meet in the Hum Room.", x=2.5, y=2.5, w=36)   # s3: names by page 5 (rule 6); fx cut (optional, priority 2)
say(p, "teo", "No courtyard today!")

p = pg.panel(1).alt("Signora Ines stands by a wall shelf with a hand-painted question-mark sign: her mystery shelf. On it, odd "
                    "objects each with a small card: a jar of marbles, a shell, a little bell. One space on the shelf is empty, "
                    "with a blank card. Mira and Pia turn to look.")
fl = humroom(p, floor=104.0, shelf=(30.0, 76.0, 56.0))
p.raw(f'<rect x="62" y="3" width="24" height="16" rx="2" fill="#fff1c2" stroke="{INK}" stroke-width="0.5"/>'
      + T(74, 16, "?", size=12, colour=PLUM) + shelf_objects(32, 76)
      + f'<rect x="73" y="78.5" width="8" height="4.4" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>')
p.char("ines", "talk", "r", x=16, base=128, h=92)
p.char("mira", "stand", "l", x=58, base=128, h=44)
p.char("pia", "think", "l", x=78, base=128, h=40)
SH = [(30, 60, 89, 86), (60, 2, 88, 20)]
sa(p, "ines", "My mystery shelf needs one more surprise.", "r", 36, dy=-34)
sa(p, "ines", "Signora Rosa visits on Saturday!", "r", 36, dy=-8)

p = pg.panel(2).alt("At the workbench Signora Ines sets two printed spinners, long and curved, side by side, numbers up. She "
                    "stands at the bench. Teo and Pia lean in, heads well above the bench. Nothing spins; no arrows.")
fl = humroom(p, floor=92.0)
p.char("teo", "look", "r", x=12, base=130, h=80)
p.char("pia", "stand", "r", x=34, base=130, h=70)
p.char("ines", "talk", "l", x=76, base=128, h=90)
p.raw(bench(2, 112, 66))
spinners_on(p, 40, 112, w=20, gap=4)
p.caption("Two printed spinners. They look the same.", x=2.5, y=2.5, w=36)
sa(p, "ines", "One of them is stubborn.", "l", 32, dy=-30)
sa(p, "ines", "Spin it the wrong way. It turns back!", "l", 32, dy=-6)

p = pg.panel(3).alt("Close on the workbench: Coil the snail beside the two still spinners, antennae in an exclamation mark. Teo "
                    "grins, both hands up in surprise. Signora Ines stands beside the bench.")
fl = humroom(p, floor=80.0)
p.char("teo", "surprised", "r", x=18, base=130, h=86)
p.char("ines", "stand", "l", x=78, base=128, h=96)
p.raw(bench(2, 108, 68))
spinners_on(p, 48, 108, w=18, gap=3)
p.coil("surprised", x=26, base=108, h=9, face=None)
p.caption("Coil the snail is surprised too.", x=36, y=2.5, w=40)
say(p, "teo", "A stubborn spinner? Let me see!", avoid=[(30, 92, 70, 108)])
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Close-up from above on the workbench: spinner 1 and spinner 2 side by side, numbers 1 and 2 on their flat "
                    "decks. Spinner 1 has its two bumps straight across its middle; spinner 2 has its two bumps at two opposite "
                    "corners. Teo looks through his Looker. Nothing spins; no arrows, no motion lines.")
p.tint(WOOD)
p.raw(f'<rect x="0" y="0" width="89" height="129" fill="{WOOD}"/>' + "".join(f'<path d="M0,{y} H89" stroke="{WOOD_D}" stroke-width="0.4"/>' for y in range(14, 129, 22)))
img_at(p, "cad-1-top.svg", 30, 66, w=42)
img_at(p, "cad-2-top.svg", 38, 104, w=42)
p.char("teo", "look", "l", x=76, base=134, h=74)
p.caption("Spinner 1 and spinner 2: same size, same shape.", w=52)
say(p, "teo", "Each one has two bumps sticking out.", avoid=[(8, 40, 60, 108)])

p = pg.panel(1).alt("Mira holds one spinner in each hand, weighing them. Signora Ines stands at the bench, hands in her coverall "
                    "pockets. Nothing spins.")
fl = humroom(p, floor=92.0)
build(p, "mira", "r", 20, 130, 90)
hx, hy = hand_at(20, 130, 90, "build")
img_at(p, "cad-1-bench.svg", hx - 7, hy + 4, w=21)
img_at(p, "cad-2-bench.svg", hx + 8, hy + 6, w=21)
p.char("ines", "ask", "l", x=76, base=130, h=96)
sa(p, "mira", "They feel the same in my hands.", "r", 28, dy=-12)
sa(p, "ines", "Which spinner, and which way?", "l", 28, dy=24)
sa(p, "ines", "Right, like a clock? Or left?", "l", 28, dy=50)

p = pg.panel(2).alt("Pia holds up the blank card for the mystery shelf. On it: Spinner, a gap; Spin it to the, a gap. Both gaps "
                    "are empty. Signora Ines stands beside her.")
fl = humroom(p, floor=92.0)
build(p, "pia", "r", 22, 126, 66)
hx, hy = hand_at(22, 126, 66, "build")
cd, ch = shelf_card(hx - 10, hy - 3, AL("shelf", "Spinner ___.|Spin it to|the _____."), w=36)
p.raw(cd)
p.char("ines", "stand", "l", x=76, base=128, h=98)
p.caption("Signora Ines gave Pia the card.", x=46, y=2.5, w=40)   # s3: names by page 5 (rule 6)
say(p, "pia", "The card is still empty!", avoid=[(hx - 11, hy - 4, hx + 27, hy + 19)])

p = pg.panel(3).alt("At the bench, Mira opens her yellow Logbook at a small drawing of two tops, one thick in the middle and one "
                    "thick at the edge. Teo and Pia listen. Signora Ines stands at the bench. Nothing spins.")
fl = humroom(p, floor=92.0)
p.char("mira", "talk", "r", x=20, base=116, h=70)
p.char("teo", "stand", "l", x=58, base=124, h=54)
p.char("ines", "stand", "l", x=80, base=128, h=96)
p.raw(bench(2, 104, 80))
tops = (f'<path d="M2,9 h9 v-1 h-2.5 v-4 h-4 v4 h-2.5 Z" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
        f'<path d="M14,9 h9 v-3 h-1.5 v1.5 h-6 v-1.5 h-1.5 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>')
p.raw(logbook(18, 95, 26, 11, rot=-4, under=tops))
sa(p, "mira", "Last time, our two tops weighed the same.", "r", 44, dy=-60)
sa(p, "mira", "Same weight in a different place...", "r", 32, dy=-32)
sa(p, "mira", "...changed the spin!", "r", 32, dy=-6, dx=-3)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
p = pg.panel(0).alt("The workbench. Teo's hand had reached for a spinner; he stops, pulls it back and holds out his fist "
                    "instead. Pia and Mira look at him. Signora Ines stands at the bench. No spinner spins.")
humroom(p, floor=30.0)
p.char("ines", "stand", "l", x=82, base=H6 - 2, h=66)
p.raw(table_front(2, H6 - 20, 76))
spinners_on(p, 30, H6 - 20, w=14, gap=3)
p.char("teo", "point", "r", x=13, base=H6 + 10, h=66)
p.char("mira", "stand", "l", x=52, base=H6 + 4, h=60)
p.char("pia", "stand", "l", x=68, base=H6 + 4, h=54)
say(p, "teo", "Wait! Guess first, then Go!")

p = pg.panel(1).alt("Signora Ines holds one spinner in each hand. Teo shrugs, holding his card: two spinners side by side, a red "
                    "stop dot under each. Nothing spins.")
humroom(p, floor=30.0)
p.char("ines", "talk", "l", x=76, base=H6 + 14, h=84)
hx, hy = hand_at(76, H6 + 14, 84, "talk-l")
img_at(p, "cad-1-bench.svg", hx - 2, hy + 2, w=13)
img_at(p, "cad-2-bench.svg", hx + 12, hy + 10, w=13)
build(p, "teo", "r", 16, H6 + 10, 56)
tx, ty = hand_at(16, H6 + 10, 56, "build")
cd, chh = card(tx - 8, ty - 7, 16, "stop")
p.raw(cd)
say(p, "ines", "What do you think will happen?", 40, 11, w=40)
sa(p, "teo", "My guess: neither, the same size.", "r", 28, dy=-14)
sa(p, "teo", "They'll both just stop.", "r", 28, dy=8)

p = pg.panel(2).alt("Mira writes 'both turn back, if hard' in her Logbook. Pia points at spinner 2's bumps with her pencil, head "
                    "on one side. Nothing spins.")
humroom(p, floor=30.0)
p.char("mira", "write", "r", x=14, base=H6 + 4, h=60)
p.char("pia", "point", "l", x=72, base=H6 + 12, h=60)
p.raw(table_front(2, H6 - 16, 85))
p.raw(logbook(2, H6 - 17, 34, 14, [(t, 1.0, 5.6 + 6.0 * i, INK) for i, t in enumerate(AL("both", "both turn|back, if hard"))], rot=-1, size=TXT))
img_at(p, "cad-2-bench.svg", 50, H6 - 15.7, w=17)
sa(p, "mira", "My guess: both, if you spin hard.", "r", 30, dy=-30)
sa(p, "pia", "My guess: spinner 2, its bumps look crooked.", "l", 30, dy=-8)

p = pg.panel(3).alt("The three children tap fists above the bench, each holding a card: Teo two spinners with stop dots, Mira two "
                    "spinners and the word hard with a question mark, Pia spinner 2 circled. Signora Ines stands beside the bench. "
                    "No result, no arrows.")
humroom(p, floor=30.0)
p.char("ines", "stand", "r", x=9, base=H6 - 2, h=66)
p.raw(table_front(16, H6 - 14, 73))
for who, x, h, kind in (("teo", 32, 50, "stop"), ("mira", 52, 48, "hard"), ("pia", 72, 44, "two")):
    build(p, who, "l" if who == "pia" else "r", x, H6 + 8, h)
    hx, hy = hand_at(x, H6 + 8, h, "build")
    p.raw(card(hx - 7, min(hy + 1, H6 - 2.5 - 14 * 0.62), 14, kind)[0])   # s4: whole card inside the panel
p.fx("Go!", 54, 34, size=9, rot=-6)
p.caption("Your turn! Guess first, then turn the page.", x=24, y=2.5, w=62)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The workbench, Signora Ines standing at it within reach. Teo has spun spinner 1 and Pia spinner 2, both "
                    "to the right, like a clock: the same plain arrow over each. Both have slowed and lie still. Mira holds an "
                    "empty tick card.")
humroom(p, floor=70.0)
p.char("teo", "cheer", "r", x=12, base=112, h=66)
p.char("pia", "stand", "r", x=34, base=116, h=56)
build(p, "mira", "l", 58, 116, 58)
hx, hy = hand_at(58, 116, 58, "build")
p.raw(shelf_card(hx - 7, hy - 11, ["1 ☐☐", "2 ☐☐"], w=18)[0])   # s4: held up, above the spinners
p.char("ines", "stand", "l", x=82, base=128, h=96)
p.raw(bench(2, 106, 80))
b1, b2 = spinners_on(p, 34, 106, w=18, gap=6)
for b in (b1, b2):
    p.raw(arc(b[0] + b[2] / 2, b[1] + 1, 10, 3.6, 150, 30, w=0.6, hs=1.8))
SB = [(18, 94, 56, 106)]
say(p, "teo", "Both just stopped. Told you!", 19, 30, w=30)   # s4: top-left, clear of Mira's tail
say(p, "mira", "No ticks at all.", 56, 52, w=24)   # s4: above Mira, clear of her card   # s4: keep Mira's card clear

p = pg.panel(1).alt("At the bench Signora Ines only raises an eyebrow. Pia turns spinner 2 in her fingers, thinking. Coil on the "
                    "bench, antennae in a question mark.")
humroom(p, floor=80.0)
build(p, "pia", "r", 22, 120, 70)
hx, hy = hand_at(22, 120, 70, "build")
img_at(p, "cad-2-bench.svg", hx + 1, hy + 2, w=18)
p.char("ines", "ask", "l", x=74, base=128, h=100)
p.raw(bench(36, 108, 50))
p.coil("question", x=50, base=108, h=9, face="l")
say(p, "ines", "What else could you change?")
say(p, "pia", "What if we spin them the other way?")

p = pg.panel(2).alt("Pia spins spinner 2 gently to the left with finger and thumb, flat on the bench. Three small drawings in a "
                    "row show what it does: it spins to the left; it rocks end to end; it turns back the other way (a hooked "
                    "arrow). Teo watches, mouth open. Signora Ines stands at the bench.")
humroom(p, floor=80.0)
build(p, "pia", "r", 14, 122, 62)
p.char("teo", "surprised", "l", x=60, base=118, h=56)
p.char("ines", "stand", "l", x=82, base=130, h=88)
p.raw(bench(2, 108, 84))
img_at(p, "cad-2-bench.svg", 22, 108.0, w=18)
for i in range(3):
    cx, cy = 15 + 26 * i, 40
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    img_at(p, "cad-2-top.svg", cx, cy + 4, w=15)
    if i == 0:
        p.raw(arc(cx, cy, 9.5, 6.0, 60, 150, w=0.6, hs=1.7))
    elif i == 1:
        p.raw(f'<path d="M{cx - 9},{cy + 6} q1.5,-2.5 0,-5 M{cx + 9},{cy + 6} q-1.5,-2.5 0,-5" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    else:
        p.raw(hook(cx, cy - 1, 7.5, w=0.6, hs=1.7))
p.fx("Rock... rock... whirr!", 40, 62, size=5.6, rot=-4)
p.caption("Spun to the left, spinner 2 rocks. Then it turns back!", x=2.5, y=2.5, w=62)
say(p, "teo", "It turned back all by itself!", avoid=[(2, 26, 80, 66), (10, 96, 34, 108)])

p = pg.panel(3).alt("Mira fills in the tick card on the bench: spinner 2, left, three ticks of four; spinner 1, no ticks either "
                    "way. Teo has spun spinner 1 to the left; it slowed and stopped. Signora Ines stands beside the bench.")
humroom(p, floor=70.0)
p.char("mira", "write", "r", x=16, base=120, h=66)
p.char("teo", "stand", "l", x=46, base=116, h=58)
p.char("ines", "stand", "l", x=81, base=128, h=104)
p.raw(bench(2, 108, 85))
TC = [A("left1", "1 left: 0"), A("left2", "2 left: ✓✓✓")]
TCW = wfit(34, TC, ["1 left: 0", "2 left: ✓✓✓"], 3.0)
tc = (f'<g transform="translate(6,97) rotate(-2)"><rect x="0" y="0" width="{TCW:g}" height="13" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
      + T(1.5, 5.2, TC[0], size=TXT, anchor="start", weight=700) + T(1.5, 11.0, TC[1], size=TXT, anchor="start", weight=700) + "</g>")
p.raw(tc)
img_at(p, "cad-1-bench.svg", 56, 108.0, w=12)
say(p, "mira", "Spinner 2, to the left: three ticks!", avoid=[(4, 94, 42, 112)])
sa(p, "teo", "Spinner 1 never turned back.", "r", 22, dy=6)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("At the workbench Mira has spun spinner 2 to the left a little too fast, flat on the bench; it whirled on and "
                    "stopped without turning back. Her rubber hovers over 'both turn back, if hard' in her Logbook; she copies "
                    "it onto the Best Wrong Guesses page, smiling. Signora Ines stands at the bench.")
humroom(p, floor=70.0)
p.char("mira", "write", "r", x=16, base=124, h=82)
p.char("ines", "stand", "l", x=82, base=128, h=96)
p.raw(bench(2, 110, 82))
p.raw(logbook(3, 106, 62, 18, ([(t, 1.6, 6.4 + 6.2 * i, INK) for i, t in enumerate(AL("both", "both turn|back, if hard"))]
                               + [(t, 32.6, 6.4 + 5.6 * i, PLUM) for i, t in enumerate(AL("bestwrong", "Best Wrong|Guesses:"))]
                               + [(A("ifhard", "if hard"), 32.6, 17.4, INK)]), rot=-1, size=TXT))
img_at(p, "cad-2-bench.svg", 74, 110.0, w=12)
BK = [(2, 102, 58, 128), (56, 100, 76, 110)]
sa(p, "mira", "Spun fast, it did not turn back.", "r", 30, dy=-24)
sa(p, "mira", "Keep it. It is evidence.", "r", 30, dy=2)

p = pg.panel(1).alt("Teo looks at spinner 2's bumps through his Looker. Pia presses one end of spinner 2 so it rocks on the bench. "
                    "Signora Ines stands at the bench.")
humroom(p, floor=70.0)
p.char("teo", "look", "r", x=14, base=128, h=92)
build(p, "pia", "l", 50, 122, 60)
p.char("ines", "stand", "l", x=82, base=128, h=96)
p.raw(bench(2, 110, 80))
b = img_at(p, "cad-2-bench.svg", 38, 110.0, w=24)
p.raw(f'<path d="M{b[0] - 1:.2f},{b[1] + 2:.2f} q-2,2 0,4 M{b[0] + b[2] + 1:.2f},{b[1] + 2:.2f} q2,2 0,4" fill="none" stroke="{INK}" stroke-width="0.5"/>')
SB = [(b[0] - 3, b[1] - 2, b[0] + b[2] + 3, 110)]
sa(p, "teo", "Its bumps sit crosswise!", "r", 26, dy=-22)
sa(p, "pia", "It rocks. The table pushes it back.", "r", 26, dy=2)

p = pg.panel(2).alt("Saturday. The mystery shelf; in front of spinner 2 a card reads: Spinner 2. Spin it gently to the left. "
                    "Signora Rosa, at the shelf's low table, has just spun spinner 2 flat on it; a hooked arrow shows it turning "
                    "back. She jumps, hands up, laughing. The children and Signora Ines stand beside her.")
humroom(p, floor=86.0, shelf=(4.0, 40.0, 50.0), window=(None, None, None))
p.raw(shelf_objects(8, 40))
p.char("pia", "stand", "r", x=10, base=130, h=74)
p.char("teo", "cheer", "r", x=34, base=132, h=76)
p.raw(bench(2, 106, 52))
b = img_at(p, "cad-2-bench.svg", 24, 106.0, w=16)
p.raw(hook(24, b[1] - 3, 6.0, w=0.6, hs=1.7))
p.raw(shelf_card(4, 110, AL("shelf2", "Spinner 2. Spin it|gently to the left."), w=46)[0])
p.char("rosa", "cheer", "l", x=64, base=128, h=92)
p.char("ines", "stand", "l", x=82, base=128, h=96)
p.caption("The card says: spinner 2, spin it gently to the left.", x=2.5, y=2.5, w=56)
say(p, "rosa", "Oh! It turned back!", avoid=[(2, 30, 56, 128)])

p = pg.panel(3).alt("The rain has stopped. Through the closed Hum Room window: across the courtyard a gust lifts a paper "
                    "aeroplane off an empty first-floor balcony; it glides the length of the courtyard and lands beside Coil on "
                    "the outside window sill. Inside, Pia presses her nose to the glass. Nobody is on the balcony.")
p.tint(WALL)
p.raw(f'<rect x="0" y="0" width="89" height="129" fill="{WALL}"/><g transform="translate(0,12) scale(1,0.88)">'
      f'<rect x="10" y="8" width="76" height="80" fill="#dcecf8" stroke="{INK}" stroke-width="0.8"/>'
      f'<rect x="12" y="10" width="72" height="44" fill="#eadcc4"/>'
      f'<rect x="20" y="14" width="10" height="13" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>'
      f'<rect x="60" y="14" width="10" height="13" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>'
      f'<rect x="36" y="24" width="18" height="14" fill="#8a6d57" stroke="{INK}" stroke-width="0.4"/>'
      f'<rect x="33" y="38" width="24" height="2.4" fill="#d6c3a2" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M33,32 H57" stroke="{INK}" stroke-width="1"/>'
      + "".join(f'<path d="M{x},32 V38" stroke="{INK}" stroke-width="0.5"/>' for x in range(33, 58, 4))
      + f'<rect x="12" y="54" width="72" height="32" fill="#cfc7b8"/>'
      f'<path d="M46,30 Q60,48 70,78" fill="none" stroke="{MIST}" stroke-width="0.5" stroke-dasharray="1.2 1.2"/>'
      f'<path d="M66,74 L76,78 L66,80 L68,78 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
      f'<path d="M48,8 V88 M10,48 H86" stroke="{WALL_D}" stroke-width="1.2"/>'
      f'<rect x="6" y="88" width="84" height="4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/></g>')
p.coil("surprised", x=80, base=89.4, h=7, face="l")
p.char("pia", "surprised", "r", x=22, base=150, h=70)
p.caption("The rain stops. A paper aeroplane glides across the courtyard.", x=2.5, y=1.5, w=84)
say(p, "pia", "What if we built a real glider?", 62, 112, w=40)
pg.save(F("comic-5.svg"))
STORY.append(pg)




# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=166, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Hum Room workbench, rain on the high window behind. Spinner 1 and spinner 2 lie side by side on "
                        "their curved bellies, numbers up, still. Mira, Teo and Pia lean on the bench, heads well above it; "
                        "Signora Ines stands at the bench beside them. Coil sits on the bench, antennae in a question mark. "
                        "Nothing spins; no arrows.")
    humroom(p, floor=118.0, window=(40.0, 8.0, 70.0), printer=None)
    p.char("ines", "stand", "l", x=164, base=164, h=124)
    p.raw(bench(6, 112, 140))
    spinners_on(p, 74, 112, w=40, gap=10)
    p.coil("question", x=120, base=112, h=11, face="l")
    p.char("mira", "think", "r", x=18, base=166, h=78)
    p.char("pia", "cheer", "r", x=40, base=176, h=66)
    p.char("teo", "look", "l", x=136, base=176, h=80)
    pg.save(F("cover.svg"))


# ================================================================ map mark + its worked example
def sp2_top(cx, cy, s):
    """spinner 2 from above, a simple outline (hull and two corner bumps) for the map drawings"""
    return (f'<circle cx="{cx + 26 * s:.2f}" cy="{cy + 16 * s:.2f}" r="{9 * s:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{cx - 26 * s:.2f}" cy="{cy - 16 * s:.2f}" r="{9 * s:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{42.5 * s:.2f}" ry="{12 * s:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: circle 22 is marked; Mira holds her "
                                                        "pencil at circle 23, where spinner 2 is drawn from above with an arrow "
                                                        "going left and a second arrow coming back; the dotted trail to circle 24 "
                                                        "is half coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(sp2_top(38, 19, 0.1) + hook(38, 17.5, 4.0, w=0.45, hs=1.2))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + sp2_top(15, 17, 0.2) + hook(15, 13.5, 8.0, w=0.6, hs=1.7)
            + T(4, 5.0, "23", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "24", size=TXT))
    t = ("Worked example for circle 23: a dashed circle with spinner 2 drawn from above, an arrow going round to the left "
         "and a second arrow coming back; the trail to circle 24 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    chair = (f'<path d="M4,26 Q20,31 36,26" fill="none" stroke="{WOOD_D}" stroke-width="1.4"/>'
             f'<path d="M12,27.5 L14,16 L28,16 L28,27.5" fill="none" stroke="{WOOD_D}" stroke-width="1.0"/>'
             f'<path d="M12,16 L28,16 L29,13 L13,13 Z" fill="{WOOD}"/><path d="M27,13 L30,2 L33,2 L30,14" fill="{WOOD}"/>'
             f'<path d="M2,22 q-1.5,2 0,4 M38,22 q1.5,2 0,4" fill="none" stroke-width="0.4"/>')
    tile("life-chair.svg", chair, "A wooden rocking chair on its two curved runners.")
    boat = (f'<path d="M2,24 q5,-3 9,0 t9,0 t9,0 t9,0" fill="none" stroke="{SKY}" stroke-width="0.8"/>'
            f'<path d="M4,18 Q20,26 36,16 Q20,20 4,18 Z" fill="{CORAL}"/><path d="M22,6 L16,24" stroke="{WOOD_D}" stroke-width="0.9"/>'
            f'<path d="M15.2,22 l-1.4,4 l2.4,0.6 Z" fill="{WOOD}"/><path d="M4,12 q-2,3 0,6 M36,10 q2,3 0,6" fill="none" stroke-width="0.4"/>')
    tile("life-canoe.svg", boat, "A canoe on a wave, rocking from end to end.")
    wheel = (f'<circle cx="20" cy="15" r="12.5" fill="#3b3f46"/><circle cx="20" cy="15" r="8" fill="#c9ced4"/>'
             f'<circle cx="20" cy="15" r="2" fill="#8c959f"/>'
             + "".join(f'<path d="M20,15 L{20 + 7.5 * math.cos(math.radians(a)):.2f},{15 + 7.5 * math.sin(math.radians(a)):.2f}" stroke-width="0.6"/>' for a in range(0, 360, 72))
             + f'<rect x="18.4" y="6.4" width="3.2" height="1.6" fill="{SUN}" stroke-width="0.3"/><rect x="18.4" y="22.0" width="3.2" height="1.6" fill="{SUN}" stroke-width="0.3"/>')
    tile("life-wheel.svg", wheel, "A car wheel with two small metal pieces clipped to its rim.")
    wash = (f'<rect x="8" y="2" width="24" height="26" rx="2" fill="#f2f2f2"/><circle cx="20" cy="16" r="8" fill="#cfe3f3"/>'
            f'<circle cx="20" cy="16" r="5.6" fill="none" stroke-width="0.4"/><rect x="11" y="4" width="8" height="3" rx="0.6" fill="#c9ced4" stroke-width="0.3"/>')
    wash += arc(20, 16, 10.5, 10.5, 120, 60, w=0.5, hs=1.4) + arc(20, 16, 10.5, 10.5, 240, 300, w=0.5, hs=1.4)
    tile("life-wash.svg", wash, "A washing machine: its drum turns one way, then back the other way.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "30 min (6–8), 45 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.12 h, 34.7 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-4"], "indoors, at a bare table; builds on: where the weight sits changes a spin", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: the courtyard hunt (activity C)
def pinwheel(cx, cy, r, way):
    """a paper pinwheel on a stick (line art) with one curly arrow: 'right' like a clock, 'left' the other way"""
    o = [f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy + r * 1.8:.2f}" stroke="{INK}" stroke-width="0.6"/>']
    for i in range(4):
        a = math.radians(45 + 90 * i)
        a2 = a + math.radians(30 if way == "left" else -30)
        o.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx + r * math.cos(a):.2f},{cy - r * math.sin(a):.2f} '
                 f'L{cx + r * 0.8 * math.cos(a2):.2f},{cy - r * 0.8 * math.sin(a2):.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
    o.append(arc(cx, cy, r + 2.6, r + 2.6, 100, 10, w=0.55, hs=1.6) if way == "right" else arc(cx, cy, r + 2.6, r + 2.6, 80, 170, w=0.55, hs=1.6))
    return "".join(o)


def activity():
    H = 58.0
    pg = ColourPage("The courtyard hunt", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The Spindle Street courtyard on a windy day. In flowerpots and on railings stand six "
                        "paper pinwheels, each with one curly arrow, some going round like a clock, some the other way. Up on his "
                        "first-floor balcony, behind the railing, Signor Aldo stands beside his paper windmill, which has its "
                        "own curly arrow. A washing line flaps. Mira, Teo and Pia stand on the courtyard ground with Signora "
                        "Ines beside them. Coil sits on the courtyard wall, antennae in a question mark.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/><path d="M0,46 L182,46" stroke="{INK}" stroke-width="0.5"/>')
    BAL = (124.0, 28.0, 40.0)
    p.raw(f'<rect x="{BAL[0] + 6}" y="{BAL[1] - 24}" width="{BAL[2] - 12}" height="24" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    aldo(p, 136, BAL[1], 26, face="r")
    railing(p, *BAL, rh=9.0)
    p.raw(pinwheel(154, 14, 4.6, "left"))
    p.raw(f'<path d="M4,6 Q40,13 80,6" fill="none" stroke="{INK}" stroke-width="0.4"/>'
          + "".join(f'<rect x="{x}" y="{8 + (x % 7) / 3:.1f}" width="5" height="7" fill="#ffffff" stroke="{INK}" stroke-width="0.4" transform="rotate(8 {x} 8)"/>' for x in (14, 34, 56)))
    for (x, y, way) in ((10, 31, "right"), (30, 28, "left"), (54, 33, "right"), (96, 30, "left"), (174, 32, "right"), (112, 18, "left")):
        p.raw(pinwheel(x, y, 4.2, way) + f'<path d="M{x - 3},{y + 7.6} h6 l-1,3.6 h-4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
    p.raw(f'<rect x="150" y="40" width="32" height="6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.coil("question", x=162, base=40, h=6, face="l")
    p.char("ines", "stand", "r", x=72, base=62, h=38)
    p.char("mira", "point", "r", x=90, base=65, h=30)
    p.char("teo", "look", "r", x=106, base=65, h=32)
    p.char("pia", "point", "l", x=128, base=65, h=28)
    pg.save(F("activity.svg"))


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="DY-4",
                   extra={})
whos_who(sorted(set(CAST) | {"rosa", "coil"}))
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
