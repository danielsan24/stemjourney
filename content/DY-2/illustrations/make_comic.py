#!/usr/bin/env python3
"""DY-2 comic script (14-page booklet: tools/booklet_format.py DY-2; guide design/COMIC_HOWTO.md; structure from
content/MS-2 and content/AC-1, never their content).

20 panels: part 1 = panels 1-12 (booklet pages 4-6, before the instructions), part 2 = panels 13-20 (pages 11-12).
Also the cover, the facts strip, the who's who strip (+ Signor Aldo, drawn here: he is not in the asset library), the
map-mark panel and its worked example (stamp), the everyday-life tiles and the page-14 design activity. Characters are
<use>s of design/style/assets.svg (facing variants -l/-r, never mirrored: Pia's hearing aid stays on her LEFT ear). The
tops are the CAD renders of make_comic_figs.py (run it first).

Held on every panel (script.md): every top spins only inside the cardboard box lid on the courtyard table, with Signora
Ines standing at the table within reach; heads stay above the table edge; a string is pulled sideways along the table.
Signor Aldo stays behind the railing of his first-floor balcony; the children stay in the courtyard. Before page 11
nothing spins and no picture favours one top.

Run: .venv/bin/python content/DY-2/illustrations/make_comic.py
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
SKYC = "#dcecf8"
CARD, CARD_D = "#d9b98c", "#b8935f"
SKIN, SKIN_L = "#e9b98f", "#f1c9a5"
PEG = "#d8b27a"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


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


def table(x, y, w, legs_to):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="3" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + 3:.2f}" width="2.4" height="{max(0.1, legs_to - y - 3):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 5.4:.2f}" y="{y + 3:.2f}" width="2.4" height="{max(0.1, legs_to - y - 3):.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>')


def table_front(x, y, w, legs_to=None):
    """the courtyard table seen from the front, its front board down to the panel's foot: the children stand behind it"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="3" rx="0.8" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 1.5:.2f}" y="{y + 3:.2f}" width="{w - 3:.2f}" height="40" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + 1.5:.2f},{y + 9:.2f} h{w - 3:.2f}" stroke="{WOOD}" stroke-width="0.6"/>')


def lid(x, y, w, d=None):
    """the cardboard box lid, open side up, on the table top at y (x = left end): floor and a low rim seen a little from above"""
    d = d or w * 0.22
    r = 2.4
    return (f'<path d="M{x:.2f},{y:.2f} L{x + w:.2f},{y:.2f} L{x + w - d * 0.25:.2f},{y - d:.2f} L{x + d * 0.25:.2f},{y - d:.2f} Z" fill="{CARD}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x + d * 0.25:.2f},{y - d:.2f} L{x + w - d * 0.25:.2f},{y - d:.2f} L{x + w - d * 0.25:.2f},{y - d - r:.2f} L{x + d * 0.25:.2f},{y - d - r:.2f} Z" fill="{CARD_D}" stroke="{INK}" stroke-width="0.4"/>')


def lid_front(x, y, w, r=2.6):
    """the lid's front rim, drawn over the tops' bases"""
    return f'<path d="M{x:.2f},{y:.2f} L{x + w:.2f},{y:.2f} L{x + w:.2f},{y - r:.2f} L{x:.2f},{y - r:.2f} Z" fill="{CARD}" stroke="{INK}" stroke-width="0.5"/>'


def img_at(p, name, cx, bottom, h=None, w=None):
    """a CAD render placed by its bottom middle; returns its box (x, y, w, h)"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, h=hh)
    return (cx - ww / 2, bottom - hh, ww, hh)


def spin_marks(x, y, r=5.0):
    """the same two short curved marks beside a spinning top (both tops the same: they favour neither)"""
    return (f'<path d="M{x - r:.2f},{y:.2f} q{r * 0.3:.2f},{-r * 0.35:.2f} {r * 0.8:.2f},{-r * 0.42:.2f}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>'
            f'<path d="M{x + r:.2f},{y - r * 0.2:.2f} q{-r * 0.3:.2f},{r * 0.35:.2f} {-r * 0.8:.2f},{r * 0.42:.2f}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>')


def windmill(cx, cy, r, pegs=None, pot=True, turning=False):
    """Signor Aldo's small paper windmill in a flowerpot; pegs: None, 'held', 'tips' (two pegs at the tips of two
    opposite blades). turning: curved motion arcs round it (the gust)"""
    o = []
    if pot:
        o.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy + r * 1.6:.2f}" stroke="{WOOD_D}" stroke-width="0.9"/>'
                 f'<path d="M{cx - r * 0.5:.2f},{cy + r * 1.6:.2f} L{cx + r * 0.5:.2f},{cy + r * 1.6:.2f} L{cx + r * 0.38:.2f},{cy + r * 2.2:.2f} L{cx - r * 0.38:.2f},{cy + r * 2.2:.2f} Z" fill="#c9774d" stroke="{INK}" stroke-width="0.5"/>')
    cols = [SKY, SUN, CORAL, LEAF]
    rot = 20 if turning else 0
    for i in range(4):
        a = math.radians(45 + 90 * i + rot)
        x1, y1 = cx + r * math.cos(a), cy - r * math.sin(a)
        a2 = a + math.radians(28)
        x2, y2 = cx + r * 0.85 * math.cos(a2), cy - r * 0.85 * math.sin(a2)
        o.append(f'<path d="M{cx:.2f},{cy:.2f} L{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} Z" fill="{cols[i]}" stroke="{INK}" stroke-width="0.45"/>')
        if pegs == "tips" and i in (0, 2):
            px, py = cx + r * 0.9 * math.cos(a + 0.15), cy - r * 0.9 * math.sin(a + 0.15)
            o.append(f'<g transform="translate({px:.2f},{py:.2f}) rotate({-math.degrees(a) + 90:.1f})"><rect x="-1.0" y="-2.8" width="2.0" height="5.6" rx="0.4" fill="{PEG}" stroke="{INK}" stroke-width="0.35"/></g>')
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.0" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    if turning:
        for k in (0, 1):
            a0 = 70 + 180 * k
            pts = [(cx + (r + 2.2) * math.cos(math.radians(a0 + t)), cy - (r + 2.2) * math.sin(math.radians(a0 + t))) for t in range(0, 70, 7)]
            o.append(f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>')
    return "".join(o)


def peg(x, y, ang=0, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="-1.1" y="-3.4" width="2.2" height="6.8" rx="0.5" fill="{PEG}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M-1.1,0 L1.1,0" stroke="{INK}" stroke-width="0.35"/><circle cx="0" cy="0" r="0.5" fill="#9aa3ad"/></g>')


def kitchen_scale(x, y, s=1.0, txt="14 g"):
    """kitchen scale on the table (x = middle, y = table top); its display shows txt (>= 4.6 mm)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">'
            f'<path d="M-11,0 L11,0 L10,-6 L-10,-6 Z" fill="#f2f2f2" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="-9" y="-7.4" width="18" height="1.4" rx="0.6" fill="#cfd5db" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="-6.4" y="-4.9" width="12.8" height="4.2" rx="0.5" fill="#dff0e3" stroke="{INK}" stroke-width="0.35"/></g>'
            + T(x, y - 1.2 * s, txt, size=TXT, weight=800))


def timer(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-3.2" y="-4.2" width="6.4" height="8.4" rx="1.2" fill="#3b3f46" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="-2.5" y="-3.3" width="5" height="4" rx="0.4" fill="#e8f1f8"/><circle cx="0" cy="2.4" r="0.9" fill="{CORAL}"/></g>')


def pot_of_parts(x, y, s=1.0):
    """the yoghurt pot that holds the parts"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-5,-10 L5,-10 L4,0 L-4,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-5.6,-10 L5.6,-10" stroke="{INK}" stroke-width="0.9"/><path d="M-2,-10 L-3,-15 M1,-10 L2.5,-14.5" stroke="{SUN}" stroke-width="1.1"/></g>')


def A(key, src):
    """words drawn into the art: translatable through tools/l10n.py (unit art.<key>); '|' is a line break.
    The English build has no hook and keeps src."""
    import comic as _c
    f = getattr(_c, "l10n_art", None)
    return f(key, src) if f else src


def AL(key, src):
    return [q.strip() for q in A(key, src).split("|")]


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


def card(x, y, w, kind, rot=0):
    """a guess card held up: a little top A from the side, '=', or a little top B (drawn, no words)"""
    h = w * 0.66
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>']
    cx, cy = w / 2, h * 0.62
    if kind == "A":
        o.append(f'<path d="M{w * 0.12:.2f},{cy:.2f} L{w * 0.88:.2f},{cy:.2f} L{w * 0.88:.2f},{cy - h * 0.06:.2f} L{w * 0.66:.2f},{cy - h * 0.06:.2f} '
                 f'L{w * 0.66:.2f},{cy - h * 0.4:.2f} L{w * 0.34:.2f},{cy - h * 0.4:.2f} L{w * 0.34:.2f},{cy - h * 0.06:.2f} L{w * 0.12:.2f},{cy - h * 0.06:.2f} Z" fill="{SKY}" stroke="{INK}" stroke-width="0.35"/>')
    elif kind == "B":
        o.append(f'<path d="M{w * 0.12:.2f},{cy:.2f} L{w * 0.88:.2f},{cy:.2f} L{w * 0.88:.2f},{cy - h * 0.24:.2f} L{w * 0.76:.2f},{cy - h * 0.24:.2f} '
                 f'L{w * 0.76:.2f},{cy - h * 0.08:.2f} L{w * 0.24:.2f},{cy - h * 0.08:.2f} L{w * 0.24:.2f},{cy - h * 0.24:.2f} L{w * 0.12:.2f},{cy - h * 0.24:.2f} Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.35"/>')
    else:
        o.append(f'<path d="M{w * 0.3:.2f},{cy - h * 0.25:.2f} h{w * 0.4:.2f} M{w * 0.3:.2f},{cy - h * 0.02:.2f} h{w * 0.4:.2f}" stroke="{PLUM}" stroke-width="{w * 0.07:.2f}"/>')
    o.append("</g>")
    return "".join(o), h


def rockets(x, y, s=1.0):
    """a little drawing of three straw rockets at three angles (Mira's Logbook)"""
    o = []
    for i, a in enumerate((25, 45, 65)):
        L = 7.0 * s
        x0, y0 = x + i * 4.2 * s, y
        x1, y1 = x0 + L * math.cos(math.radians(a)), y0 - L * math.sin(math.radians(a))
        o.append(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{CORAL}" stroke-width="{1.0 * s:.2f}" stroke-linecap="round"/>')
    return "".join(o)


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


INES_ALT = "Signora Ines stands at the courtyard table, within reach."

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The courtyard of Spindle Street on a windy afternoon. Up on his first-floor balcony, behind the railing, "
                    "Signor Aldo in his woollen cap smiles at a small paper windmill in a flowerpot; it turns fast in the gust. "
                    "Down in the courtyard Mira, Teo and Pia look up. No tops anywhere.")
BAL = (4.0, 64.0, 46.0)
courtyard(p, ground=96.0, balcony=BAL)
aldo(p, 18, BAL[1], 44, face="r")
railing(p, *BAL)
p.raw(windmill(40, 41, 7.0, turning=True))
p.char("mira", "stand", "l", x=40, base=130, h=50)
p.char("teo", "point", "l", x=60, base=132, h=52)
p.char("pia", "surprised", "l", x=79, base=130, h=48)
p.caption("A gust blows on Signor Aldo's balcony at Spindle Street.", x=51, y=2.5, w=36)
p.fx("Whoosh!", 66, 56, size=7, rot=-8, colour=SKY)

p = pg.panel(1).alt("The same courtyard. The gust is over: the windmill's blades stand still. Signor Aldo, behind his railing, "
                    "frowns at it. Mira, Teo and Pia stand in the courtyard below.")
courtyard(p, ground=96.0, balcony=(38.0, 64.0, 48.0))
aldo(p, 54, 64.0, 44, face="r", brows="frown")
railing(p, 38.0, 64.0, 48.0)
p.raw(windmill(76, 41, 7.0))
p.char("pia", "stand", "r", x=12, base=130, h=48)
p.char("teo", "talk", "r", x=31, base=132, h=52)
p.char("mira", "think", "r", x=52, base=130, h=50)
p.caption("His windmill stops as soon as the wind drops.", x=2.5, y=2.5, w=34)
say(p, "aldo", "Still again!")
say(p, "teo", "Every time?")

p = pg.panel(2).alt("Close on the balcony: Signor Aldo, still behind the railing, holds up two wooden clothes pegs, one in each "
                    "hand. The windmill stands still beside him in its pot. The children are below, out of the picture. "
                    "No pegs on the blades yet.")
courtyard(p, ground=140.0, balcony=(4.0, 114.0, 70.0), windows=False)
hp = aldo(p, 40, 114.0, 76, face="l", pose="hold")
p.raw(peg(hp["lh"][0], hp["lh"][1] - 2.6, ang=-12, s=1.3) + peg(hp["rh"][0], hp["rh"][1] - 2.6, ang=12, s=1.3))
railing(p, 4.0, 114.0, 70.0, rh=18.0)
p.raw(windmill(78, 86, 7.5))
say(p, "aldo", "I have two clothes pegs to clip on.")
say(p, "aldo", "Near the middle, or at the tips?")

p = pg.panel(3).alt("Down in the courtyard Mira, Teo and Pia look at one another, puzzled. Coil the snail sits on the courtyard "
                    "table, antennae in a question mark. No tops, no windmill with pegs.")
courtyard(p, ground=74.0)
p.raw(table(52, 104, 37, 129))
p.coil("question", x=72, base=104, h=10, face="l")
p.char("teo", "think", "r", x=12, base=130, h=52)
p.char("mira", "think", "r", x=31, base=128, h=50)
p.char("pia", "talk", "l", x=50, base=132, h=48)
p.caption("Mira, Teo and Pia wonder. Coil the snail wonders too.", w=54)   # s3-r6-DY-2: names by panel 8 (rule 6)
say(p, "pia", "We need to find out first!")
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The courtyard table. Signora Ines has come out of the Hum Room door with a yoghurt pot of parts; she sets "
                    "top A and top B on the table, letters up, beside a cardboard box lid. Teo and Pia gather round behind the "
                    "table. No spindle is in a top; nothing spins.")
courtyard(p, ground=58.0, door=(64, 18))
p.char("teo", "stand", "r", x=13, base=116, h=70)
p.char("pia", "build", "r", x=34, base=118, h=64)
p.char("ines", "talk", "l", x=74, base=130, h=100)
p.raw(table_front(2, 102, 74))
p.raw(lid(4, 101.6, 26, 5))
img_at(p, "cad-a-side.svg", 40, 101.7, w=13)
img_at(p, "cad-b-side.svg", 55, 101.7, w=13)
p.raw(pot_of_parts(68, 101.7, 0.9))
p.caption("Signora Ines printed two tops: top A and top B.", w=56)
say(p, "ines", "Same size. Look at them from the side.")

p = pg.panel(1).alt("Close-up on the table: top A and top B side by side, seen from the side, the same width. Top A is thick in "
                    "the middle and thin at the edge; top B is thin in the middle and thick at the edge. Teo, behind the table, "
                    "looks at them through the Looker. Nothing spins.")
courtyard(p, ground=40.0, windows=False)
p.char("teo", "look", "l", x=78, base=126, h=92)
p.raw(f'<rect x="0" y="98" width="89" height="31" fill="{WOOD}"/><path d="M0,98 H89" stroke="{INK}" stroke-width="0.6"/>')
img_at(p, "cad-a-side.svg", 19, 98.4, w=31)
img_at(p, "cad-b-side.svg", 53, 98.4, w=31)
p.raw(T(19, 112, "A", size=6.0, colour="#ffffff") + T(53, 112, "B", size=6.0, colour="#ffffff"))
p.caption("Top A is thick in the middle. Top B is thick at the edge.", w=50)

p = pg.panel(2).alt("Mira puts top A, then top B, on a kitchen scale on the table: two small round pictures show the scale "
                    "reading 14 g both times. Coil sits on the table beside the scale, antennae up in surprise. Pia laughs. "
                    "Signora Ines stands beside the table.")
courtyard(p, ground=58.0)
p.char("mira", "build", "r", x=15, base=114, h=72)
p.char("pia", "cheer", "l", x=56, base=118, h=62)
p.char("ines", "stand", "l", x=82, base=130, h=98)
p.raw(table_front(2, 102, 76))
p.raw(kitchen_scale(34, 102, 1.1))
img_at(p, "cad-a-side.svg", 34, 94.0, w=15)
for cx, nm in ((14, "cad-a-side.svg"), (42, "cad-b-side.svg")):
    p.raw(f'<circle cx="{cx}" cy="17" r="12" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>' + kitchen_scale(cx, 24, 0.85))
    img_at(p, nm, cx, 17.6, w=12)
p.coil("surprised", x=66, base=102, h=7, face="l")
say(p, "mira", "14 g each. The same!")
say(p, "pia", "Coil wants a turn too!")

p = pg.panel(3).alt("At the table, Mira opens her yellow Logbook at a page with a little drawing of three straw rockets at three "
                    "angles. Teo and Pia listen. Signora Ines stands beside the table, hands in her pockets. Nothing spins.")
courtyard(p, ground=58.0)
p.char("mira", "talk", "r", x=22, base=114, h=72)
p.char("ines", "stand", "l", x=80, base=130, h=98)
p.char("teo", "stand", "l", x=68, base=124, h=56)
p.char("pia", "stand", "l", x=82, base=126, h=52)
p.raw(table_front(2, 104, 78))
p.raw(logbook(30, 94, 24, 11, rot=-4, under=rockets(2.5, 9.0, 0.9) + rockets(14.0, 9.0, 0.9)))
# E r1/r2 (fix-r6-DY-2-r2): one speaker, whole sentences, no caption fragment
sa(p, "mira", "Remember the straw rockets?", "r", 30, dy=-52)
sa(p, "mira", "We changed only the angle.", "r", 30, dy=-28)
sa(p, "mira", "We kept the puff the same.", "r", 30, dy=-4, dx=-3)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
p = pg.panel(0).alt("The courtyard table. Teo had a spindle in his hand; he stops, puts it down on the table and holds out his "
                    "fist to the others. Pia and Mira look at him. Signora Ines stands beside the table. No top spins.")
courtyard(p, ground=30.0)
p.char("ines", "stand", "l", x=82, base=H6 - 2, h=66)
p.raw(table(2, H6 - 22, 76, H6))
img_at(p, "cad-spindle.svg", 28, H6 - 22.2, w=13)
img_at(p, "cad-a-side.svg", 46, H6 - 22.2, w=11)
img_at(p, "cad-b-side.svg", 60, H6 - 22.2, w=11)
p.char("teo", "point", "r", x=13, base=H6 + 12, h=56)
p.char("mira", "stand", "l", x=50, base=H6 + 14, h=46)
p.char("pia", "stand", "l", x=66, base=H6 + 16, h=42)
say(p, "teo", "Wait! Guess first, then Go!")

p = pg.panel(1).alt("Signora Ines holds up top A and top B. Teo reaches to tap top A with one finger, grinning. Nothing spins.")
courtyard(p, ground=30.0)
p.char("ines", "talk", "l", x=76, base=H6 + 14, h=84)
hx, hy = hand_at(76, H6 + 14, 84, "talk-l")
img_at(p, "cad-a-side.svg", hx - 1, hy + 1, w=13)
img_at(p, "cad-b-side.svg", hx + 12, hy + 9, w=13)   # D r1/r2: below Ines's chin, not over her face
p.char("teo", "point", "r", x=40, base=H6 + 8, h=56)
say(p, "ines", "Which top spins longer?")
say(p, "teo", "My guess: top A.", avoid=[(52, 30, 89, H6)])
say(p, "teo", "It's fat in the middle. Fat wins!")

p = pg.panel(2).alt("Mira writes 'the same, 20 s each' in her Logbook. Pia holds top B up in front of her, side on, and looks at "
                    "it like a little drum. Nothing spins.")
courtyard(p, ground=30.0)
p.char("mira", "write", "r", x=14, base=H6 + 4, h=60)
p.char("pia", "build", "l", x=68, base=H6 + 12, h=62)
p.raw(table(2, H6 - 16, 85, H6))
p.raw(logbook(2, H6 - 15, 30, 13, [(t, 1.0, 5.4 + 5.8 * i, INK) for i, t in enumerate(AL("same20", "the same,|20 s each")[:2])], rot=-1, size=TXT))
hx, hy = hand_at(68, H6 + 12, 62, "build")
img_at(p, "cad-b-side.svg", hx - 2, hy + 1, w=17)
sa(p, "mira", "My guess: the same. Same weight!", "r", 30, dy=-30)
sa(p, "pia", "My guess: top B.", "l", 24, dy=-14)
sa(p, "pia", "It looks like a little drum.", "l", 24, dy=12)

p = pg.panel(3).alt("The three children tap fists above the table, each holding a card: Teo a drawing of top A, Mira an equals "
                    "sign between the two tops, Pia a drawing of top B. Signora Ines stands beside the table. No result.")
courtyard(p, ground=30.0)
p.char("ines", "stand", "r", x=9, base=H6 - 2, h=66)
p.raw(table(16, H6 - 14, 73, H6))
for who, x, h, kind in (("teo", 32, 50, "A"), ("mira", 52, 48, "="), ("pia", 72, 44, "B")):
    p.char(who, "build", "l" if who == "pia" else "r", x=x, base=H6 + 8, h=h)
    hx, hy = hand_at(x, H6 + 8, h, "build")
    p.raw(card(hx - 6, hy - 3, 12, kind)[0])
p.fx("Go!", 54, 36, size=9, rot=-6)
p.caption("Your turn! Guess first, then turn the page.", x=24, y=2.5, w=62)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The courtyard table and the box lid. Teo has just flicked top A very hard; Pia has flicked top B gently. "
                    "Both tops spin in the lid. Mira holds a timer. Signora Ines stands at the table within reach. Heads stay "
                    "above the table edge.")
courtyard(p, ground=58.0)
p.char("teo", "cheer", "r", x=12, base=112, h=70)
p.char("mira", "build", "r", x=40, base=116, h=58)
hx, hy = hand_at(40, 116, 58, "build")
p.char("pia", "stand", "l", x=64, base=118, h=58)
p.char("ines", "stand", "l", x=84, base=128, h=96)
p.raw(table_front(2, 106, 80) + lid(14, 105.8, 50, 8))
p.raw(timer(hx - 9, hy - 4, 0.9))
img_at(p, "cad-a-spin.svg", 29, 104.4, h=16)
img_at(p, "cad-b-spin.svg", 49, 104.4, h=16)
p.raw(spin_marks(29, 92, 5) + spin_marks(49, 92, 5) + lid_front(14, 105.8, 50))
LID = [(18, 86, 60, 108)]
say(p, "teo", "Mine won! I won!", avoid=LID)
say(p, "pia", "Last time mine won!", avoid=LID)

p = pg.panel(1).alt("Mira holds up her Logbook: four flick times scribbled, all different: 6, 19, 11 and 8. Teo and Pia argue, "
                    "hands up. Signora Ines, at the table, only raises an eyebrow. The tops lie still in the lid.")
courtyard(p, ground=58.0)
p.char("mira", "talk", "r", x=12, base=116, h=70)
p.char("teo", "surprised", "r", x=50, base=120, h=60)
p.char("pia", "talk", "l", x=66, base=122, h=54)
p.char("ines", "ask", "l", x=80, base=128, h=96)
p.raw(table_front(2, 106, 76) + lid(46, 105.8, 28, 6))
p.raw(logbook(20, 62, 24, 16, [("6", 1.6, 6.6, INK), ("19", 13.6, 6.6, INK), ("11", 1.6, 13.8, INK), ("8", 13.6, 13.8, INK)], rot=-6))
BOOK = [(18, 58, 46, 82)]
say(p, "ines", "Was that a fair race?", avoid=BOOK)
say(p, "teo", "Oh. I flicked much harder.", avoid=BOOK)

p = pg.panel(2).alt("Pia pulls the printed starter and the string out of the yoghurt pot. Mira holds up one finger. Signora "
                    "Ines stands beside the table.")
courtyard(p, ground=58.0)
p.char("ines", "stand", "r", x=9, base=128, h=96)
p.char("mira", "point", "r", x=32, base=116, h=66)
p.char("pia", "build", "l", x=70, base=120, h=62)
hx, hy = hand_at(70, 120, 62, "build")
p.raw(table_front(14, 108, 75) + pot_of_parts(56, 108, 1.0))
img_at(p, "cad-starter.svg", hx - 4, hy + 2, w=20)
p.raw(f'<path d="M{hx - 10:.2f},{hy + 1:.2f} q-4,6 -2,12" fill="none" stroke="#8a6d4b" stroke-width="0.7"/>')
say(p, "mira", "Change only one thing: the top.")
say(p, "pia", "Same string, same line, one steady pull.")

p = pg.panel(3).alt("String races. Teo has pulled the string sideways along the table, away from everyone; Signora Ines lifts "
                    "the starter straight up. In the lid top B still spins upright while top A has wobbled and fallen. Mira, at "
                    "the timer, taps her Logbook with her pencil: two columns of bars, top B's bars longer in every row, no "
                    "numbers. Coil beside the lid, antennae up.")
courtyard(p, ground=58.0)
p.char("teo", "build", "r", x=10, base=118, h=62)
th = hand_at(10, 118, 62, "build")
p.char("mira", "write", "r", x=34, base=126, h=56)
p.char("pia", "point", "l", x=80, base=122, h=56)
p.char("ines", "talk", "l", x=62, base=120, h=86)
hx, hy = hand_at(62, 120, 86, "talk-l")
img_at(p, "cad-starter.svg", hx - 2, hy - 2, w=16)
p.raw(table_front(2, 108, 85) + lid(20, 107.8, 50, 8))
img_at(p, "cad-b-spin.svg", 54, 106.6, h=18)
img_at(p, "cad-a-fallen.svg", 34, 106.6, h=12)
p.raw(spin_marks(54, 92, 6) + lid_front(20, 107.8, 50))
p.coil("surprised", x=78, base=108, h=7, face="l")
p.raw(f'<path d="M{th[0] + 2:.2f},{th[1]:.2f} Q16,110 21,106" fill="none" stroke="#8a6d4b" stroke-width="0.7"/>')
bars = "".join(f'<rect x="1.5" y="{2.0 + 5.0 * i:.2f}" width="4.5" height="3.2" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
               f'<rect x="12.5" y="{2.0 + 5.0 * i:.2f}" width="{11.5 + (i % 2):.2f}" height="3.2" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>' for i in range(2))
p.raw(logbook(40, 113, 26, 11, rot=-2, under=bars))
p.caption("Race 1, race 2: top B spun longer, every race!", w=56)
say(p, "pia", "Top A fell first. Twice!", avoid=[(20, 84, 72, 108), (36, 108, 70, 126), (hx - 12, hy - 9, hx + 8, hy + 2)])
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("At the courtyard table, Mira's rubber hovers over 'the same, 20 s each' in her Logbook. She stops, turns to "
                    "the Best Wrong Guesses page at the back and copies it there, smiling. Teo and Pia watch.")
courtyard(p, ground=58.0)
p.char("mira", "write", "r", x=14, base=118, h=72)
p.char("teo", "stand", "l", x=68, base=110, h=66)
p.char("pia", "stand", "l", x=83, base=112, h=60)
p.raw(table_front(2, 108, 85))
p.raw(logbook(22, 104, 60, 22, ([(t, 1.6, 7.0 + 7.6 * i, INK) for i, t in enumerate(AL("same20", "the same,|20 s each")[:2])]
                                 + [(t, 31.6, 7.0 + 6.4 * i, PLUM) for i, t in enumerate(AL("bwg", "Best Wrong|Guesses:")[:2])]
                                 + [(A("same", "the same"), 31.6, 19.8, INK)]), rot=-1, size=TXT))
say(p, "mira", "Keep it. It is evidence.")

p = pg.panel(1).alt("Pia holds top B up, side on, and runs a finger round its thick edge. Teo holds top A. Signora Ines stands "
                    "beside the table.")
courtyard(p, ground=58.0)
p.char("pia", "build", "r", x=20, base=114, h=70)
hx, hy = hand_at(20, 114, 70, "build")
p.char("teo", "build", "l", x=60, base=118, h=64)
tx, ty = hand_at(60, 118, 64, "build")
p.char("ines", "stand", "l", x=84, base=128, h=96)
p.raw(table_front(2, 112, 76))
img_at(p, "cad-b-side.svg", hx + 4, hy + 2, w=22)
p.raw(f'<path d="M{hx - 6:.2f},{hy - 4:.2f} q13,-6 26,0" fill="none" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 1"/>')
img_at(p, "cad-a-side.svg", tx - 2, ty + 2, w=16)
HELD = [(hx - 8, hy - 6, hx + 16, hy + 4), (tx - 11, ty - 4, tx + 7, ty + 4)]
say(p, "pia", "Top B has its weight at the edge.", avoid=HELD)
say(p, "teo", "Weight far out keeps it turning longer!", avoid=HELD)

p = pg.panel(2).alt("The courtyard. Signor Aldo stands behind the railing of his first-floor balcony, both hands up in joy: the two clothes "
                    "pegs are clipped at the tips of two opposite blades of his windmill. The children call up from the courtyard; Mira holds "
                    "up top B. A gust comes, then drops: the windmill keeps turning. Signora Ines stands with the children.")
courtyard(p, ground=96.0, balcony=(40.0, 54.0, 46.0))
aldo(p, 52, 54.0, 40, face="r", pose="fix")
railing(p, 40.0, 54.0, 46.0)
p.raw(windmill(74, 32, 7.5, pegs="tips", turning=True))
p.char("ines", "stand", "r", x=8, base=128, h=72)
p.char("mira", "build", "r", x=26, base=134, h=52)
hx, hy = hand_at(26, 134, 52, "build")
img_at(p, "cad-b-side.svg", hx + 1, hy - 4, w=12)
p.char("pia", "cheer", "r", x=50, base=136, h=46)
p.char("teo", "point", "l", x=76, base=136, h=48)
p.caption("His windmill keeps turning after the gust.", x=2.5, y=2.5, w=36)
say(p, "mira", "Top B won: weight at the edge.")
say(p, "pia", "So clip the pegs at the tips!")

p = pg.panel(3).alt("Next time: going back in with the pot of parts, Teo stops at the bin-store door. Signora Rosa's bin-day note "
                    "hangs there under one round magnet, through a thick piece of card. Teo holds the card and the magnet "
                    "together; the magnet has just snapped back onto the door, holding the note. The magnet never leaves his "
                    "fingers or the door; nothing falls. Coil on the door frame below, antennae in a question mark.")
p.tint(WALL)
p.raw(f'<rect x="0" y="8" width="30" height="121" fill="#6d7c8a" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="0" y="4" width="34" height="4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="3" y="98" width="22" height="24" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      + "".join(f'<path d="M6,{106 + 4.5 * i} h16" stroke="{MIST}" stroke-width="0.6"/>' for i in range(3))
      + f'<rect x="7.5" y="92" width="13" height="10" fill="#c9a26b" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="14" cy="97" r="3.4" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>')
p.coil("question", x=34, base=128, h=8, face="l")
p.char("teo", "point", "l", x=42, base=122, h=66)
p.raw(pot_of_parts(70, 128, 1.0))
p.fx("Clack!", 18, 84, size=7, rot=-8)
# H r1/r2, E r1/r2 (fix-r6-DY-2-r2): the card under the magnet and the lift-away shown in a caption; no bare "it"
p.caption("Card under the magnet. A finger away: no pull. Back on: Clack!", x=36, y=2.5, w=50)
sa(p, "teo", "How can a magnet pull through card?", "r", 32, dy=-24)
sa(p, "teo", "Why is a magnet's pull so short?", "r", 32, dy=5)
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The courtyard of Spindle Street. On the courtyard table, a cardboard box lid, open side up; top A and top B "
                        "stand on their tips inside it, side by side, each drawn with the same two short curved marks. Mira, Teo "
                        "and Pia lean on their elbows at the table edge, heads above the table. Signora Ines stands at the table "
                        "beside them. Up on a first-floor balcony behind its railing, a small windmill in a pot. Coil sits on the "
                        "table beside the lid. No timer, no spiral, no top drawn falling.")
    courtyard(p, ground=66.0, balcony=(120.0, 40.0, 56.0))
    railing(p, 120.0, 40.0, 56.0)
    p.raw(windmill(150, 18, 8.0))
    p.char("ines", "stand", "l", x=164, base=146, h=118)
    p.raw(table(8, 100, 150, 150) + lid(30, 99.8, 92, 15))
    img_at(p, "cad-a-spin.svg", 62, 97.6, h=34)
    img_at(p, "cad-b-spin.svg", 92, 97.6, h=34)
    p.raw(spin_marks(62, 72, 8) + spin_marks(92, 72, 8) + lid_front(30, 99.8, 92, 3.4))
    p.coil("question", x=136, base=100, h=11, face="l")
    p.char("mira", "think", "r", x=26, base=150, h=74)
    p.char("teo", "look", "r", x=54, base=162, h=78)
    p.char("pia", "cheer", "l", x=118, base=160, h=66)
    pg.save(F("cover.svg"))


# ================================================================ map mark + its worked example
def top_b_from_above(cx, cy, r, dots=True):
    o = [f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>',
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.72:.2f}" fill="#e78a74" stroke="{INK}" stroke-width="0.35"/>',
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.14:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>']
    if dots:
        for i in range(12):
            a = math.radians(30 * i)
            o.append(f'<circle cx="{cx + r * 0.86 * math.cos(a):.2f}" cy="{cy + r * 0.86 * math.sin(a):.2f}" r="{max(0.35, r * 0.07):.2f}" fill="{INK}"/>')
    return "".join(o)


def spiral(cx, cy, r, turns=3.0):
    pts = []
    for i in range(int(turns * 36) + 1):
        a = math.radians(i * 10)
        rr = r * (i / (turns * 36))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{PLUM}" stroke-width="0.6"/>'


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: circle 19 is marked; Mira holds her "
                                                        "pencil at circle 20, where top B is drawn from above with dots round its "
                                                        "edge and a long spiral beside it; the dotted trail to circle 21 is half "
                                                        "coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, num, done in ((18, 30, "19", True), (38, 18, "20", False), (54, 30, "21", False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(top_b_from_above(36.2, 18, 3.8) + spiral(41.0, 19.0, 2.4, 2.2))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    """worked example for page 13: circle 20 with top B from above (dots round its edge) and a long spiral; the trail to 21"""
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + top_b_from_above(11.5, 15, 6.4) + spiral(22.0, 15.5, 4.2, 2.6)
            + T(4, 5.0, "20", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "21", size=TXT))
    t = ("Worked example for circle 20: a dashed circle with top B drawn from above, dots round its edge for the weight, "
         "and a long spiral beside it; the trail to circle 21 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    yoyo = (f'<path d="M20,1 L20,11" fill="none" stroke="#8a6d4b" stroke-width="0.6"/>'
            f'<ellipse cx="20" cy="19" rx="9" ry="9" fill="{SKY}"/><ellipse cx="20" cy="19" rx="5.2" ry="5.2" fill="#8fb3d6"/>'
            f'<circle cx="20" cy="19" r="1.2" fill="#ffffff"/>'
            + "".join(f'<circle cx="{20 + 7.2 * math.cos(math.radians(a)):.2f}" cy="{19 + 7.2 * math.sin(math.radians(a)):.2f}" r="0.6" fill="{INK}" stroke="none"/>' for a in range(0, 360, 45))
            + f'<path d="M7,14 q-3,5 0,10 M33,14 q3,5 0,10" fill="none" stroke-width="0.4"/>')
    tile("life-yoyo.svg", yoyo, "A yo-yo at the bottom of its string, still turning; its weight is out at its edge.")
    # M r1/r2 (fix-r6-DY-2-r2): the heavy part is the big kick wheel down by the feet, the small wheel on top holds the pot
    potter = (f'<path d="M5,24 L5,26.5 A15,3.2 0 0 0 35,26.5 L35,24" fill="#8f8f8f"/><ellipse cx="20" cy="24" rx="15" ry="3.2" fill="#a7a7a7"/>'
              f'<path d="M20,24 L20,13" stroke-width="1.2"/>'
              f'<ellipse cx="20" cy="12.5" rx="7.5" ry="1.8" fill="#b38b62"/><path d="M16,12.5 Q15,7 17.5,4 L22.5,4 Q25,7 24,12.5 Z" fill="#c9774d"/>'
              f'<path d="M36.5,27.5 q3.5,-1 3.5,-3.5 l-1.5,-0.8 q-2,2.2 -3.4,2.4 Z" fill="#5b4636"/>'
              f'<path d="M2,21 q-2,3 0,6 M38,18 q2,2 1,4" fill="none" stroke-width="0.4"/>')
    tile("life-potter.svg", potter, "A potter's turntable: the clay pot on a small wheel on top, and a big, heavy wheel down by the feet, turning; a foot kicks its edge.")
    skater = (f'<circle cx="20" cy="6" r="2.6" fill="{SKIN}"/><path d="M20,9 L20,19 M20,19 L18,27 M20,19 L23,26" fill="none" stroke-width="1"/>'
              f'<path d="M20,11 L9,12 M20,11 L31,12" fill="none" stroke-width="0.9"/><path d="M16,10 L24,10 L25,18 L15,18 Z" fill="{PLUM}"/>'
              f'<path d="M15,28 L22,28 M21,27 L26,27" stroke-width="0.6"/><path d="M5,22 q15,8 30,0" fill="none" stroke="{SKY}" stroke-width="0.4" stroke-dasharray="1 1"/>')
    tile("life-skater.svg", skater, "An ice skater turning with her arms out.")
    rnd = (f'<ellipse cx="20" cy="20" rx="16" ry="5" fill="{SUN}"/><path d="M20,20 L20,7" stroke-width="0.9"/>'
           f'<path d="M8,19 L8,11 M32,19 L32,11 M20,15 L20,8" stroke-width="0.6"/><path d="M8,11 L20,8 L32,11" fill="none" stroke-width="0.6"/>'
           f'<path d="M4,26 q16,6 32,0" fill="none" stroke-width="0.4"/>'
           f'<circle cx="12" cy="13" r="1.8" fill="{SKIN}"/><path d="M12,15 L12,19" stroke-width="1.6" stroke="{LEAF}"/>'
           f'<circle cx="27" cy="13" r="1.8" fill="{SKIN}"/><path d="M27,15 L27,19" stroke-width="1.6" stroke="{CORAL}"/>')
    tile("life-roundabout.svg", rnd, "A playground roundabout with two children sitting down and holding on while it turns.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-2"], "difficulty 2", 66, 1),
             (["icon-clock"], "40 min (6–8), 50 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.3 h, 41 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-4"], "indoors, at a table; builds on: a fair test changes one thing", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: design your own top (activity D)
def activity():
    """PAGE12_ROTATION row 20 (D): the Hum Room floor, the children round a big sheet of paper with four empty top outlines
    (each from above and from the side, all the same size); Signora Ines on a stool; the box lid on the table behind, top A
    and top B in it, still; a tick box for the guess. Line art to colour."""
    H = 74.0
    pg = ColourPage("Design your own top", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The Hum Room floor: Mira, Teo and Pia kneel round a big sheet of paper with four "
                        "empty top outlines, each drawn from above and from the side, all the same size; Pia has drawn dots for "
                        "weight in one. Signora Ines stands beside them (the asset library has no sitting pose for her). Behind them the box lid stands on the table "
                        "with top A and top B in it, still. Coil sits on the paper's corner. A box: My top spins longer or shorter, with two tick boxes.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/><path d="M0,24 L182,24" stroke="{INK}" stroke-width="0.5"/>'
          f'<rect x="136" y="8" width="44" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M140,11 L140,24 M176,11 L176,24" stroke="{INK}" stroke-width="0.8"/>' + lid(142, 7.8, 32, 4)
          + f'<ellipse cx="152" cy="6.6" rx="4.5" ry="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
          f'<ellipse cx="163" cy="6.6" rx="4.5" ry="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    p.raw(f'<path d="M46,28 L142,28 L150,72 L38,72 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>')
    for i in range(4):
        cx = 58 + i * 25
        p.raw(f'<circle cx="{cx}" cy="40" r="9" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<circle cx="{cx}" cy="40" r="1.1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
              f'<rect x="{cx - 10}" y="56" width="20" height="6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1"/>'
              f'<path d="M{cx},{52} L{cx},{68}" stroke="{INK}" stroke-width="0.6"/>')
    p.raw("".join(f'<circle cx="{83 + 7.6 * math.cos(math.radians(a)):.2f}" cy="{40 + 7.6 * math.sin(math.radians(a)):.2f}" r="0.6" fill="{INK}"/>' for a in range(0, 360, 45)))
    p.raw(f'<rect x="66" y="3" width="58" height="19" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
          + T(69, 9.6, "My top spins:", size=TXT, anchor="start", weight=700)
          + f'<rect x="69" y="13" width="6" height="6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          + T(77, 18.2, "longer", size=TXT, anchor="start", weight=600)
          + f'<rect x="95" y="13" width="6" height="6" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          + T(103, 18.2, "shorter", size=TXT, anchor="start", weight=600))
    p.coil("idle", x=145, base=72, h=7, face="l")
    p.char("ines", "stand", "r", x=14, base=62, h=46)
    p.char("mira", "think", "r", x=33, base=82, h=46)
    p.char("pia", "write", "l", x=160, base=80, h=44)
    p.char("teo", "point", "l", x=174, base=82, h=40)
    pg.save(F("activity.svg"))


def whos_who(cast):
    """who's who for page 2: the library characters through tools/whoswho.py's own layout code, plus Signor Aldo (drawn
    here), so the strip names everyone the comic draws (pattern of content/AC-1 for Luca)."""
    import whoswho as WW
    import re
    import html
    order = [c for c in ["mira", "teo", "pia", "coil", "ines"] if c in cast]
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


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="DY-2",
                   extra={"aldo": ["Aldo", "Signor Aldo"]})
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
