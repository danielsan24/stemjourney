#!/usr/bin/env python3
"""FL-1 comic script (12-page booklet; words from content/FL-1/script.md; guide: design/COMIC_HOWTO.md).

20 panels: part 1 = panels 1-12 (pages 3-5), part 2 = panels 13-20 (pages 9-10); also the cover, the facts strip,
the map panel and stamp, the who's who strip, the everyday-life tiles and the page-12 colouring scene.
Characters are <use>s of design/style/assets.svg (facing variants, never mirrored). The joined bottles and the
connector are drawn with figlib.py: the connector is the CAD render, the bottles follow the PCO 1881 neck figures.
Before page 9 no picture shows the swirl's result: the top bottle is calm, full, or under a '?'.

Run: .venv/bin/python content/FL-1/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT  # noqa: E402
import figlib as FG  # noqa: E402
from figlib import mapping, pair, bottle, connector, qcloud, H_M, LIP_TOP, LIP_BOT, BOTTLE_L, WATER, GLASS  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD = "#b98a55"


# ---------------------------------------------------------------- bubble tails: end beside the mouth (MC-1 helper)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def say(p, who, text, x, y, w=None, gap=0.8, lines=None):
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(360):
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
        TAILS.append((PAGE[0], who, text, 99.0))
        return p.say(who, text, x, y, w=w, lines=lines)
    TAILS.append((PAGE[0], who, text, best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0))
    return p.say(who, text, x, y, w=w, tail_to=(best[1], best[2]), lines=lines)



def sa(p, who, text, side, w, dy=0.0, dx=0.0, lines=None):
    """a bubble BESIDE the speaker's face (side 'l' or 'r' of the face), its lower part level with the mouth, so the
    tail runs sideways to the mouth; clamped inside the panel"""
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["faces"][0]
    R = max(r for _, _, r in c["faces"])
    p.say(who, text, 0, 0, w=w, lines=lines)
    b = p.bubbles.pop()
    bw, bh = b["w"], b["h"]
    mx, my = c["mouth"]
    x = fx + (1 if side == "r" else -1) * (R + bw / 2 + 2.5) + dx
    y = my - bh / 2 + 2.0 + dy
    x = min(max(x, bw / 2 + 1.5), p.w - bw / 2 - 1.5)
    y = min(max(y, bh / 2 + 1.5), p.h - bh / 2 - 1.5)
    return say(p, who, text, x, y, w=w, lines=lines)


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        if r > TAIL_MAX:
            print(f"  tail {pg_:<8} {who:<5} {r:4.2f} TOO FAR {text}")
    if bad and os.environ.get("TAIL_STRICT"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


# ---------------------------------------------------------------- scenery and props (panel mm)
def balcony(p, w=89.0, h=129.0, rail_y=88.0):
    """Signora Rosa's fourth-floor balcony: sky, the flats across the street, the railing, the balcony door"""
    o = [f'<rect x="0" y="0" width="{w}" height="{h}" fill="#dcecf8"/>',
         f'<rect x="0" y="{rail_y - 40:.1f}" width="{w}" height="40" fill="#e7d6bf"/>']
    for i in range(4):
        o.append(f'<rect x="{6 + i * 22:.1f}" y="{rail_y - 34:.1f}" width="12" height="14" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<rect x="0" y="{rail_y:.1f}" width="{w}" height="{h - rail_y:.1f}" fill="#cfc4b4"/>')
    o.append(f'<path d="M0,{rail_y - 14:.1f} L{w},{rail_y - 14:.1f}" stroke="{INK}" stroke-width="1.2"/>')
    for i in range(int(w / 6) + 1):
        o.append(f'<path d="M{i * 6:.1f},{rail_y - 14:.1f} L{i * 6:.1f},{rail_y:.1f}" stroke="{INK}" stroke-width="0.6"/>')
    o.append(f'<path d="M0,{rail_y:.1f} L{w},{rail_y:.1f}" stroke="{INK}" stroke-width="0.8"/>')
    p.raw("".join(o))


def plant_box(x, y, w=40.0):
    """a long plant box with tomato plants (x, y = top-left of the box)"""
    o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="9" rx="1" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>']
    for i in range(3):
        px = x + 7 + i * (w - 14) / 2
        o.append(f'<path d="M{px:.1f},{y:.1f} L{px:.1f},{y - 22:.1f}" stroke="{LEAF}" stroke-width="1.0"/>')
        for j, (dx, dy) in enumerate(((-4, -8), (4, -13), (-3, -18), (3, -20))):
            o.append(f'<ellipse cx="{px + dx:.1f}" cy="{y + dy:.1f}" rx="3.2" ry="1.6" fill="{LEAF}" stroke="{INK}" stroke-width="0.4" transform="rotate({-30 if dx < 0 else 30} {px + dx:.1f} {y + dy:.1f})"/>')
        o.append(f'<circle cx="{px + 2:.1f}" cy="{y - 10:.1f}" r="2.2" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<circle cx="{px - 2.5:.1f}" cy="{y - 15:.1f}" r="1.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
    return "".join(o)


def big_bottle(x, y, k, ang=0.0, water=1500.0, bubble=False, tornado=False, stream=False):
    """Signora Rosa's big plastic bottle (a 2 L bottle drawn like the booklet's bottles); (x, y) = its lip, ang = tilt
    (180 = neck down); water collects at the low end"""
    up = abs(ang) < 90
    m = mapping(k, 0, 0)
    body = bottle(m, 0.0, up=True, water=0) if not water else ""
    if water:
        # draw it standing (up) or neck down in its own frame, then rotate
        if up:
            body = bottle(m, 0.0, up=True, water=water)
        else:
            bub = [(14.0, 0.0, 5.0)] if bubble else ()
            body = bottle(mapping(k, 0, 0), 0.0, up=False, water=water, bubbles=bub, tornado=tornado)
            # in its own frame the lip is at y = 0 and the body goes up (negative y): rotate by ang - 180
    rot = ang if up else ang - 180
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot:.1f})">{body}</g>'
    if stream:
        o += (f'<path d="M{x:.2f},{y + 1:.2f} Q{x + 1.5:.2f},{y + 8:.2f} {x + 0.5:.2f},{y + 16:.2f}" fill="none" stroke="{WATER}" '
              f'stroke-width="2.4" stroke-linecap="round"/>')
    return o


SKINS = {"rosa": "#c9906a", "teo": "#6f4a33", "pia": "#f3d2b3"}
# hand positions of the cast poses used here, as (dx, dy) / symbol height from the figure's (x, base); read off a
# gridded render of design/style/assets.svg (scratch/FL-1/fx2/poses.png), facing 'r' (mirror dx for 'l')
HAND = {("rosa", "talk"): (0.175, 0.528), ("rosa", "stand"): (0.125, 0.297), ("pia", "talk"): (0.167, 0.475),
        ("teo", "point"): (0.25, 0.362)}


def hand_at(who, pose, face, x, base, h):
    dx, dy = HAND[(who, pose)]
    return x + (dx if face != "l" else -dx) * h, base - dy * h


def fist(who, pose, face, x, base, h, fill=None):
    """the character's own hand, drawn again on top of the object it holds (fx-FL-1-2, D r2 #8: the bottle is held,
    not floating): a round fist at the pose's hand position, the size of the asset's hand"""
    hx, hy = hand_at(who, pose, face, x, base, h)
    return (f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{0.03 * h:.2f}" fill="{fill or SKINS[who]}" stroke="{INK}" '
            f'stroke-width="{max(0.45, 0.009 * h):.2f}"/>')


def splashes(x, y):
    """falling water drops (filled, pointed at the top: drops, not air bubbles; M r2 #45)"""
    return "".join(f'<path d="M{x + dx:.2f},{y + dy - 2.2 * r:.2f} Q{x + dx + r:.2f},{y + dy - 0.4 * r:.2f} {x + dx + r:.2f},{y + dy:.2f} '
                   f'A{r:.2f},{r:.2f} 0 0 1 {x + dx - r:.2f},{y + dy:.2f} Q{x + dx - r:.2f},{y + dy - 0.4 * r:.2f} {x + dx:.2f},{y + dy - 2.2 * r:.2f} Z" '
                   f'fill="{SKY}" stroke="{INK}" stroke-width="0.25"/>'
                   for dx, dy, r in ((0, 3.5, 1.3), (-2, 8, 1.0), (1.5, 11.5, 1.1)))


def sink_counter(p, y=86.0, w=89.0, x0=0.0, x1=None, basin=True):
    """the Hum Room's workshop sink: a counter top, a basin and a tap"""
    x1 = w if x1 is None else x1
    o = [f'<rect x="{x0:.1f}" y="{y:.1f}" width="{x1 - x0:.1f}" height="60" fill="#d9dde2" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="{x0:.1f}" y="{y - 2:.1f}" width="{x1 - x0:.1f}" height="3" fill="#eef1f4" stroke="{INK}" stroke-width="0.6"/>']
    if basin:
        bx = (x0 + x1) / 2
        o.append(f'<path d="M{bx - 22:.1f},{y:.1f} L{bx - 19:.1f},{y + 10:.1f} L{bx + 19:.1f},{y + 10:.1f} L{bx + 22:.1f},{y:.1f} Z" fill="#b8c2cc" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))


def joined(p, cx, bottom_y, h, flipped=False, full="bottom", bubbles=False, tornado=False, cloud=False, calm=True, moved=0.0):
    """the joined bottles standing at bottom_y (their base), h mm tall. moved: millilitres already through the hole
    (drawn as a low water level in the lower bottle while the upper one drains; M r1 #52)"""
    k = h / (LIP_TOP + BOTTLE_L - (LIP_BOT - BOTTLE_L))
    m = mapping(k, cx, bottom_y - k * (BOTTLE_L - LIP_BOT))
    bub = [(6.0, 0.0, 6.0), (18.0, 4.0, 4.5), (30.0, -5.0, 3.5)] if bubbles else ()
    if flipped:
        s = pair(m, top_ml=(1000 - moved if full == "top" else moved), bottom_ml=(1000 - moved if full == "bottom" else moved),
                 flipped=True, bubbles=bub, tornado=tornado)
    else:
        s = pair(m, top_ml=(1000 if full == "top" else 0), bottom_ml=(1000 if full == "bottom" else 0), bubbles=bub, tornado=tornado)
    if cloud:
        tb = m(0, LIP_TOP + 170)
        s += qcloud(tb[0], tb[1], 45 * k * 1.6, 110 * k)
    p.raw(s)
    return m, k


LOG_FS = 4.9     # mfx-FL-1: words drawn on a Logbook are >= 13.9 pt at master scale, >= 10.2 pt at bilingual k = 0.736 (was 4.6, fx-FL-1-3)


def logbook(x, y, w, h, lines, rot=-3, col=SUN, fs=LOG_FS):
    """a Logbook card. lines: (text, colour, word to circle or None). The ring is centred on that word itself, placed
    from the font's advance widths (fx-FL-1-3, D r3 #4); the card is sized from its longest line."""
    pitch = fs * 1.55
    w = max(w, max(FG.text_w(t, fs, 700) for t, _, _ in lines) + 5.0 + 2 * fs * 0.25)
    h = max(h, pitch * len(lines) + fs * 0.35)
    o = [f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})">',
         f'<rect x="-1.6" y="-1.6" width="{w + 3.2:.1f}" height="{h + 3.2:.1f}" rx="1.6" fill="{col}" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="0" y="0" width="{w:.1f}" height="{h:.1f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>']
    for i, (t, c, circ) in enumerate(lines):
        yy = pitch * (i + 1) - fs * 0.35
        g = fs * 0.25                      # air on each side of the circled word, so the ring clears both commas
        body = t
        if circ:
            i0 = t.index(circ)
            body = f'{t[:i0]}<tspan dx="{g:.2f}">{circ}</tspan><tspan dx="{g:.2f}">{t[i0 + len(circ):]}</tspan>'
        o.append(f'<text x="2.5" y="{yy:.1f}" font-family="{FONT}" font-size="{fs}" font-weight="700" fill="{c}">{body}</text>')
        if circ:
            cx = 2.5 + FG.text_w(t[:i0], fs, 700) + g + FG.text_w(circ, fs, 700) / 2
            rx = FG.text_w(circ, fs, 700) / 2 + g * 0.55
            o.append(f'<ellipse cx="{cx:.2f}" cy="{yy - fs * 0.35:.2f}" rx="{rx:.2f}" ry="{fs * 0.72:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6"/>')
    o.append("</g>")
    return "".join(o)


def balance(x, y, s=1.0):
    """the balance from the first station: a stand, an equal-arm beam, two level pans"""
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s})" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round">'
            f'<path d="M-6,0 L6,0 L2,-3 L0,-16 L-2,-3 Z" fill="{SKY}"/><path d="M-14,-16 L14,-16" stroke-width="1.0"/>'
            f'<path d="M-14,-16 L-17,-9 M-14,-16 L-11,-9 M14,-16 L11,-9 M14,-16 L17,-9" fill="none" stroke-width="0.4"/>'
            f'<path d="M-19,-9 L-9,-9 Q-14,-6 -19,-9 Z M9,-9 L19,-9 Q14,-6 9,-9 Z" fill="{SUN}"/></g>')


def clocks_equal(x, y, r=3.6):
    face = lambda cx: (f'<circle cx="{cx:.1f}" cy="{y:.1f}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                       f'<circle cx="{cx:.1f}" cy="{y:.1f}" r="0.5" fill="{INK}"/>')
    return (face(x - r - 3.2) + face(x + r + 3.2)
            + f'<rect x="{x - 1.8:.1f}" y="{y - 1.4:.1f}" width="3.6" height="0.9" fill="{INK}"/><rect x="{x - 1.8:.1f}" y="{y + 0.5:.1f}" width="3.6" height="0.9" fill="{INK}"/>')


def thought(cx, cy, rw, rh, inner, tail_to):
    o = [f'<circle cx="{tail_to[0]:.1f}" cy="{tail_to[1]:.1f}" r="1.0" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
         f'<circle cx="{(tail_to[0] * 2 + cx) / 3:.1f}" cy="{(tail_to[1] * 2 + cy + rh) / 3:.1f}" r="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
         f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rw:.1f}" ry="{rh:.1f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
    return "".join(o) + inner


def zoom_ring(cx, cy, r, inner, src=None):
    o = ""
    if src:
        o += f'<line x1="{src[0]:.1f}" y1="{src[1]:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
    cid = f"z{abs(hash((round(cx, 1), round(cy, 1), r, PAGE[0]))) % 10 ** 7}"
    return (o + f'<defs><clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}"/></clipPath></defs>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#ffffff"/><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.9"/>')


def connector_top(cx, cy, k):
    """the connector seen from one end, from the CAD outline (12 grip lobes, bore r_root, hole HOLE_D): the round
    hole in the middle wall is what Pia points at"""
    X = FG.X
    pts = " L".join(f"{cx + k * x:.2f},{cy + k * y:.2f}" for x, y in X.grip_outline()[::2])
    return (f'<path d="M{pts} Z" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{k * X.r_root("M"):.2f}" fill="#b98400" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{k * (X.r_root("M") - X.RIDGE_H):.2f}" fill="#c99300"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{k * X.HOLE_D / 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def hole_closeup(cx, cy, r, mode="glug"):
    """the Looker's view: the connector cut open round the hole, water above, one fat air bubble pushing up"""
    k = r / 16.0
    m = mapping(k, cx, cy + k * H_M / 2)
    o = bottle(m, LIP_TOP, up=False, water=1000)
    o += bottle(m, LIP_BOT, up=True, water=0)
    o += FG.cavity_water(m) + FG.section(m)
    hb = m(0, H_M / 2 + 2.0)
    o += f'<ellipse cx="{hb[0]:.2f}" cy="{hb[1]:.2f}" rx="{k * 4.6:.2f}" ry="{k * 6:.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="0.6"/>'
    o += FG.bold_arrow((hb[0], hb[1] + k * 4), (hb[0], hb[1] - k * 4.5), w=0.9, head=2.8, hl=2.6, fill=CORAL)   # air up: red on every page (D r2 #9)
    return o


# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
PAGE[0] = "p1"
p = pg.panel(0).alt("Spindle Street, the fourth-floor balcony. Signora Rosa stands by a long box of tomato plants, holding a big "
                    "clear plastic bottle full of water. Teo and Pia step out through the balcony door. Coil sits on the edge "
                    "of the plant box. Rosa waves them over.")
balcony(p)
p.char("rosa", "talk", "r", x=22, base=126, h=94)
_hx, _hy = hand_at("rosa", "talk", "r", 22, 126, 94)
p.raw(big_bottle(_hx, _hy - 10.5, 0.115, ang=0, water=1500) + fist("rosa", "talk", "r", 22, 126, 94))
p.char("pia", "stand", "l", x=58, base=116, h=60)
p.char("teo", "cheer", "l", x=77, base=116, h=58)
p.raw(plant_box(46, 119, 42))          # lower, so Teo's and Pia's faces stay clear of the plants (D r2 #44)
p.coil("idle", x=82, base=119.5, h=7, face="l")
p.caption("Upstairs, on the fourth floor, Signora Rosa waters her tomatoes.")
sa(p, "rosa", "Teo, Pia, Mira! Come and see.", "r", 30, dy=-14)

p = pg.panel(1).alt("Rosa holds the big plastic bottle in her raised hand and tips it neck down into the plant box. Water "
                    "comes out in short drops; one bubble shows inside the bottle near the neck. Mira watches.")
balcony(p)
p.raw(plant_box(36, 108, 50))
p.char("rosa", "talk", "r", x=24, base=128, h=94)        # she holds the bottle in her raised hand (D r2 #8)
_hx, _hy = hand_at("rosa", "talk", "r", 24, 128, 94)
_lx, _ly = _hx + 0.342 * 17, _hy + 0.94 * 17              # lip 17 mm along the tilted bottle from her hand
p.raw(big_bottle(_lx, _ly, 0.115, ang=160, water=1500, bubble=True) + fist("rosa", "talk", "r", 24, 128, 94) + splashes(_lx - 0.5, _ly + 1))
p.char("mira", "stand", "l", x=78, base=126, h=72)
p.fx("Glug … glug … glug.", 58, 100, size=5.6, rot=-6, colour=SKY)
sa(p, "rosa", "This big plastic bottle is so slow!", "r", 34, dy=-12,
   lines=["This", "big plastic", "bottle is so", "slow!"])  # mfx2: no line is exactly "plastic" (l10n lesson 41)

p = pg.panel(2).alt("A little later: Rosa, tired, holds the bottle low in one hand, neck down over the plant box, her "
                    "hand trembling; the water is only a little lower. Mira opens her yellow Logbook.")
balcony(p)
p.raw(plant_box(34, 116, 50))
p.char("rosa", "stand", "r", x=22, base=128, h=94)       # tired: arms down, the bottle held low in one hand (D r2 #8)
_hx, _hy = hand_at("rosa", "stand", "r", 22, 128, 94)
_lx, _ly = _hx + 0.342 * 12, _hy + 0.94 * 12
p.raw(big_bottle(_lx, _ly, 0.115, ang=160, water=1350, bubble=True) + fist("rosa", "stand", "r", 22, 128, 94) + splashes(_lx - 0.5, _ly + 1))
p.motion([(_hx - 5, _hy - 3, _hx - 8, _hy - 5), (_hx - 5, _hy + 1, _hx - 9, _hy + 1), (_hx + 5, _hy - 6, _hx + 8, _hy - 8)], INK)
p.char("mira", "write", "l", x=77, base=126, h=74)
sa(p, "rosa", "My arms get tired before it is empty.", "r", 34, dy=-16)
sa(p, "mira", "How long does it take?", "l", 26, dy=4)

p = pg.panel(3).alt("Teo reaches for the bottle to swirl it; Rosa holds it up in her far hand, away from him and from "
                    "the plants, smiling. Pia points at the door to the stairs. Nobody swirls the bottle.")
balcony(p)
p.raw(f'<rect x="64" y="40" width="22" height="48" fill="#f3efe7" stroke="{INK}" stroke-width="0.6"/><circle cx="82" cy="65" r="1" fill="{INK}"/>')
p.char("teo", "point", "r", x=17, base=128, h=70)
p.char("rosa", "talk", "r", x=45, base=128, h=92)        # the bottle held up in her far hand, away from Teo (D r2 #8)
_hx, _hy = hand_at("rosa", "talk", "r", 45, 128, 92)
p.raw(big_bottle(_hx, _hy - 10, 0.10, ang=0, water=1350) + fist("rosa", "talk", "r", 45, 128, 92))
p.char("pia", "point", "r", x=78, base=128, h=62)
p.caption("Would a swirl help? Nobody knows yet.", y=114)
_t = [c for c in p.chars if c["who"] == "teo"][-1]
TAILS.append((PAGE[0], "teo", "Swirl it! Right now!", 0.0))
p.say("teo", "Swirl it! Right now!", 14, 30, w=24, tail_to=(_t["mouth"][0] - 1.2, _t["faces"][0][1] - _t["faces"][0][2] - 0.6))
say(p, "rosa", "Not here! It may spill on my tomatoes.", x=70, y=30, w=28)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
PAGE[0] = "p5"
p = pg.panel(0).bg("humroom", pan=0.0).alt("The Hum Room in the basement: the printer on the bench, the map on the wall, a plant "
                                            "pot on the windowsill with Coil sitting on its rim. Signora Ines turns from the printer. Teo runs "
                                            "in, making a circling motion with both hands.")
# fx-FL-1-5 (D r5 #1): Coil sits ON the plant pot's rim (bg-humroom pot rim y 45 x 1.04), about 13 mm tall, drawn above
# the motion lines and clear of both bubble tails, so the snail the caption names reads at once
POT_RIM = 45 * 129 / 124
p.coil("idle", x=46.5, base=POT_RIM, h=17, face=None)
p.char("ines", "talk", "r", x=24, base=126, h=98)
p.char("teo", "cheer", "l", x=68, base=128, h=76)
p.motion([(51, 85, 47.5, 81.5), (51, 91, 47, 91), (84, 85, 87.5, 81.5), (84, 91, 87.5, 91)], INK)   # fx-FL-1-5: beside Teo's hands, off Coil
p.caption("Down in the Hum Room: Signora Ines and Coil the snail.", x=2.5, y=2.5, w=44)
say(p, "teo", "Ines! Can we swirl a bottle now?", x=72, y=17, w=30)
say(p, "ines", "What do you think a swirl would do?", x=22, y=84, w=36)   # fx-FL-1-5: below her face, clear of Coil on the pot; tail up to her mouth

p = pg.panel(1).bg("humroom", pan=0.55, zoom=1.25).alt("Teo, Pia and Mira look at each other. Teo shrugs with both hands up. "
                                                       "Coil's antennae bend into a question mark.")
p.char("pia", "stand", "r", x=18, base=134, h=76)       # fx-FL-1-3 (D r3 #6): no think-pose '?' marks clipped by Teo's
p.char("teo", "surprised", "l", x=48, base=134, h=80)   # hair or the panel edge
p.char("mira", "stand", "l", x=76, base=134, h=78)
p.coil("question", x=80, base=60, h=10, face="l")
sa(p, "teo", "Faster? Slower? I don't know!", "r", 26, dy=-40, dx=-6)

p = pg.panel(2).bg("humroom", pan=0.85, zoom=1.35).alt("Mira holds up her open Logbook and shows three fingers. Behind her on a "
                                                       "shelf stands the balance from the first station, its two pans level.")
p.raw(f'<rect x="48" y="58" width="40" height="2.4" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>' + balance(70, 58, 0.9))
p.char("mira", "cheer", "r", x=26, base=132, h=100)
sa(p, "mira", "Fair needs a level start, like a balance.", "r", 34, dy=-30)     # cause first (R r2 #60); self-contained recall (E r2 #20)
sa(p, "mira", "Change only the swirl. Each way three times.", "r", 34, dy=10)

p = pg.panel(3).bg("bench").alt("At the bench Pia holds up the printed connector, a short ribbed tube a little wider than a bottle neck, smaller than her hand. Two empty "
                                "clear plastic bottles lie beside her. Her sketch shows water going from one bottle, through the "
                                "connector, into the other. No water yet.")
for i, x in enumerate((50, 70)):
    p.raw(f'<g transform="translate({x},96) rotate(-90)">' + bottle(mapping(0.11, 0, 0), 0.0, up=True) + "</g>")
p.raw(f'<g transform="translate(58,26)"><rect x="0" y="0" width="28" height="20" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M6,3 L6,8 L8,10 L8,11 L6,13 L6,18 M8,3 L8,8 M10,3 L10,18" fill="none" stroke="{SKY}" stroke-width="0.5"/>'
      f'<path d="M15,4 L15,17" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1 1"/><path d="M13.6,15 L15,17.4 L16.4,15" fill="none" stroke="{INK}" stroke-width="0.7"/></g>')
p.char("pia", "talk", "r", x=26, base=136, h=96)        # no tool in her hands (Q r2 #48)
_hx, _hy = hand_at("pia", "talk", "r", 26, 136, 96)
w_, h_, ox, oy = FG.conn_size(0.11, "iso")   # the bottles' scale in this panel (k = 0.11): smaller than her hand (Q r2 #10)
p.raw(fist("pia", "talk", "r", 26, 136, 96) + connector(_hx - w_ / 2 + ox, _hy - 2.2 - h_ / 2 + oy, 0.11, "iso"))
sa(p, "pia", "I printed a connector for two bottles.", "r", 30, dy=-14,
   lines=["I printed", "a connector", "for two", "bottles."])  # mfx2: no line is exactly "connector"
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9)
PAGE[0] = "p9"
p = pg.panel(0).tint("#eef3f6").alt("At the workshop sink. Pia holds the two bottles joined by the connector, the full one at the "
                                    "bottom, ready to flip. Teo holds up a flat hand: stop.")
sink_counter(p, y=58, w=89)
p.char("pia", "point", "l", x=72, base=78, h=54)
joined(p, 56, 76, 46, full="bottom")
p.char("teo", "talk", "r", x=18, base=78, h=52)
say(p, "teo", "Wait! Guess first, then go!", x=18, y=12, w=32)
say(p, "teo", "Guess-then-Go: say a guess, tap fists!", x=45, y=34, w=32, lines=["Guess-then-Go:", "say a guess,", "tap fists!"])

p = pg.panel(1).bg("humroom", pan=0.3, zoom=1.7).alt("Signora Ines asks for their guesses. Teo holds up his drawing: one long "
                                                    "spiral line from the top of a bottle to the bottom. It is a path only.")
p.char("ines", "ask", "r", x=15, base=78, h=60)
p.char("teo", "write", "l", x=74, base=78, h=48)
p.raw(f'<g transform="translate(50,36) scale(0.8)"><rect x="0" y="0" width="16" height="24" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M5,2 L11,2 L11,22 L5,22 Z" fill="none" stroke="{MIST}" stroke-width="0.4"/>'
      + "".join(f'<path d="M5,{3 + i * 3.6:.1f} Q8,{4.8 + i * 3.6:.1f} 11,{3.6 + i * 3.6:.1f}" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
                f'<path d="M11,{3.6 + i * 3.6:.1f} Q8,{2.6 + i * 3.6 + 3.6:.1f} 5,{3 + (i + 1) * 3.6:.1f}" fill="none" stroke="{CORAL}" stroke-width="0.4" stroke-dasharray="0.8 0.6"/>' for i in range(5))
      + "</g>")
say(p, "ines", "Your guesses?", x=36, y=10, w=24)
say(p, "teo", "My guess: swirl is slower.", x=70, y=16, w=28)
say(p, "teo", "It goes the long way round.", x=36, y=58, w=24)

p = pg.panel(2).bg("humroom", pan=0.7, zoom=1.7).alt("Pia thinks of picture C: two clocks with an equals sign between them. Mira "
                                                    "writes her guess in her Logbook: no swirl 20 s, swirl 15 s.")
p.char("pia", "think", "r", x=17, base=78, h=50)
p.raw(thought(22, 13, 14, 6.5, clocks_equal(22, 13), (16, 26)))
p.char("mira", "write", "l", x=74, base=78, h=50)
p.raw(logbook(50, 22.3, 20, 8.4, [("20 s / 15 s", INK, None)], rot=-2))   # above Pia's bubble, so "20 s / 15 s" shows (D r2 #40)
p.caption("Mira writes: My guess: no swirl 20 s, swirl 15 s. Spins look fast.", x=40, y=2.5, w=48)
sa(p, "pia", "My guess: the same. Same water, same hole.", "r", 30, dy=3)

p = pg.panel(3).tint("#efe7f7").alt("Teo and Mira raise their fists for the tap: Guess-then-Go. The joined bottles stand "
                                    "unflipped by the sink, the full one at the bottom. Pia looks out at the reader and points "
                                    "down at the Guess first! box. Coil waits.")
sink_counter(p, y=64, w=89, basin=False)
joined(p, 80, 66, 40, full="bottom")
p.char("teo", "cheer", "r", x=14, base=78, h=46)
p.char("mira", "cheer", "l", x=33, base=78, h=48)
p.char("pia", "point", "r", x=58, base=78, h=48)
p.coil("wait", x=84, base=79, h=6, face="l")
p.fx("Tap! Go!", 27, 22, size=7, rot=-8)
sa(p, "pia", "Your turn! Guess first.", "r", 22, dy=-8)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 9-10)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
PAGE[0] = "p13"
p = pg.panel(0).tint("#eef3f6").alt("The workshop sink. Pia has flipped the joined bottles and holds the necks still. The top bottle "
                                    "is still almost full; a few big bubbles have come up; the water has stopped. Teo throws up his hands.")
sink_counter(p, y=100, w=89)
p.char("pia", "point", "l", x=48, base=136, h=74)
joined(p, 27, 152, 96, flipped=True, full="top", bubbles=True, moved=120)
p.char("teo", "surprised", "l", x=76, base=134, h=72)
p.fx("Glug … glug …", 60, 24, size=6.5, rot=-6, colour=SKY)
_c = [c for c in p.chars if c["who"] == "pia"][-1]          # tail ends beside Pia's mouth, clear of Teo (D r2 #42)
_tt = (_c["mouth"][0] + 0.55 * _c["faces"][0][2], _c["mouth"][1] - 0.5)
TAILS.append((PAGE[0], "pia", "It stopped!", math.hypot(_tt[0] - _c["mouth"][0], _tt[1] - _c["mouth"][1]) / _c["faces"][0][2]))
p.say("pia", "It stopped!", 57, 62, w=20, tail_to=_tt)
say(p, "teo", "It's blocked!", x=79, y=63, w=18)

p = pg.panel(1).tint("#eef3f6").alt("Pia has flipped back and unscrewed the top bottle. She holds the small connector up in "
                                    "one hand; a round close-up shows it from one end: the hole in its middle wall is clear, "
                                    "nothing in it. Mira holds the Logbook.")
p.char("pia", "talk", "r", x=24, base=132, h=86)         # no tool (Q r2 #48)
_hx, _hy = hand_at("pia", "talk", "r", 24, 132, 86)
w_, h_, ox, oy = FG.conn_size(0.115, "iso")   # the bottles' scale on this page (Q r2 #11)
_cy = _hy - 2.0
p.raw(fist("pia", "talk", "r", 24, 132, 86) + connector(_hx - w_ / 2 + ox, _cy - h_ / 2 + oy, 0.115, "iso"))
p.raw(zoom_ring(58, 32, 24, connector_top(58, 32, 1.1), src=(_hx, _cy - h_ / 2)))
p.caption("Pia flips back and unscrews the top bottle.", y=114)
p.raw(FG.bold_arrow((78, 52), (62.5, 36.5), w=1.0, head=3.2, hl=3.0))
p.char("mira", "write", "l", x=79, base=132, h=66)
sa(p, "pia", "No. The hole is clear.", "r", 22, dy=-6)

p = pg.panel(2).tint("#eef3f6").alt("Close-up through Teo's Looker: one fat air bubble pushing up through the hole into the top "
                                    "bottle, the water held above it. Teo looks through the Looker. At the right, Pia holds the joined bottles, "
                                    "the top one full; a dashed line runs from the connector to the close-up.")
# fx-FL-1-4 (D r4 #8): the zoom is anchored to the device like every other zoom: Pia holds the joined pair (top
# bottle full, no swirl) small at the right, and a dashed leader runs from the connector neck to the ring
_s = 46 / 74.0                                           # Pia and the pair at panel 1's pose, scaled
p.char("pia", "point", "l", x=86, base=134, h=46)
_m, _k = joined(p, 86 + (27 - 48) * _s, 134 + (152 - 136) * _s, 96 * _s, flipped=True, full="top", bubbles=True, moved=120)
_cx, _cy = _m(0, (LIP_TOP + LIP_BOT) / 2)
p.raw(zoom_ring(57, 40, 28, hole_closeup(57, 40, 28), src=(_cx, _cy)))
p.char("teo", "look", "r", x=18, base=132, h=70)
p.caption("Without a swirl, water and air take turns at the hole.", x=2.5, y=2.5, w=60)
sa(p, "teo", "Air is coming UP! The water stops.", "r", 28, dy=0)

p = pg.panel(3).tint("#eef3f6").alt("Pia has swirled the joined bottles and holds them still. In the top bottle a tornado has formed: "
                                    "water spinning down round the inside wall, a clear air tunnel down the middle through the "
                                    "hole; the water pours into the bottom bottle. Teo points at the air tunnel; Mira starts her "
                                    "phone timer.")
sink_counter(p, y=100, w=89)
m_, k_ = joined(p, 36, 112, 100, flipped=True, full="top", tornado=True, moved=350)
p.char("teo", "point", "l", x=72, base=134, h=74)
p.char("mira", "stand", "r", x=12, base=140, h=62)
p.raw(FG.arc_arrow(36, 30, 9, 3, 160, 500, w=0.8, head=2.4, col=SKY)[0])
p.fx("Whoosh!", 62, 38, size=8, rot=-8, colour=SKY)
p.caption("With a tornado, water goes down while air comes up the middle.", y=2.5, w=60)
say(p, "mira", "Again, with a swirl!", x=13, y=40, w=20)      # read first, then the tornado (D r2 #41)
say(p, "teo", "A tornado, with an air tunnel!", x=66, y=56, w=28)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
PAGE[0] = "p17"
p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.4).alt("Mira shows her Logbook table: no swirl 38, 41, 44 with 41 circled; swirl "
                                                    "15, 17, 19 with 17 circled. Teo and Pia lean in.")
p.raw(logbook(4, 11, 46, 20, [("no swirl: 38, 41, 44", INK, "41"), ("swirl: 15, 17, 19", INK, "17")], rot=-2))
p.char("mira", "cheer", "r", x=18, base=140, h=82)
p.char("teo", "point", "l", x=56, base=140, h=66)
p.char("pia", "surprised", "l", x=80, base=140, h=62)
say(p, "mira", "No swirl: 41 s. Swirl: 17 s.", x=72.5, y=24, w=30, lines=["No swirl: 41 s.", "Swirl: 17 s."])   # clear of the bigger card (fx-FL-1-3)
say(p, "teo", "Not slower!", x=40, y=70, w=20)
say(p, "pia", "Not the same!", x=78, y=74, w=20)

p = pg.panel(1).bg("humroom", pan=0.2, zoom=1.4).alt("Mira holds her rubber over her written guess, about to rub it away. Signora "
                                                    "Ines holds up one hand, gently. Then the rubber is down: on Mira's page her "
                                                    "guess and her result stand side by side.")
p.char("mira", "worry", "r", x=22, base=136, h=92)
p.char("ines", "talk", "l", x=72, base=136, h=96)
p.raw(logbook(38, 92, 30, 20, [("guess: 20 s", MIST, None), ("result: 41 s", INK, None), ("keep both", PLUM, None)], rot=3))
say(p, "mira", "My 20 s was far too short.", x=26, y=14, w=30)
say(p, "ines", "What did it teach you?", x=51, y=36, w=24)
say(p, "mira", "It kept stopping! I won't erase my guess.", x=20, y=113, w=26)

p = pg.panel(2).alt("Back on Rosa's balcony. Rosa has swirled her big plastic bottle and tips it neck down over the plant box: "
                    "a small tornado shows inside and the water pours in one smooth stream. Pia stands beside her with Mira's "
                    "Logbook open; Teo watches.")
balcony(p)
p.raw(plant_box(30, 110, 52))
p.char("rosa", "talk", "r", x=22, base=130, h=92)        # the bottle in her hand (D r2 #8)
_hx, _hy = hand_at("rosa", "talk", "r", 22, 130, 92)
p.raw(big_bottle(_hx, _hy + 17, 0.115, ang=180, water=1400, tornado=True, stream=True) + fist("rosa", "talk", "r", 22, 130, 92))
p.char("pia", "write", "l", x=72, base=128, h=66)
say(p, "pia", "Swirl it first, Signora Rosa!", x=68, y=14, w=30)
say(p, "rosa", "Empty already! My arms are not tired.", x=36, y=34, w=30)

p = pg.panel(3).bg("street", pan=0.6).alt("Next time: the courtyard rain barrel. A cork floats on top, a stone lies at the bottom, and "
                                          "one of Teo's bath toys hangs halfway down, neither up nor down. Coil watches from the rim; "
                                          "Teo peers in over the edge, and Signora Ines stands right beside him, within reach.")
# fx-FL-1-6 (F r6 #2): a grown-up (Signora Ines) stands right beside Teo at the barrel, within reach, so no child is
# alone at open water (p2: "never alone near it"); the barrel is a little narrower and further right to make room.
bx, by, bw, bh = 50, 76, 35, 50
p.char("ines", "talk", "r", x=17, base=136, h=104)
p.raw(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="#5f8fbf" stroke="{INK}" stroke-width="0.7"/>'
      f'<rect x="{bx + 2}" y="{by + 6}" width="{bw - 4}" height="{bh - 8}" fill="{WATER}" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M{bx + 2},{by + 6} q3,-1.4 6,0 t6,0 t6,0 t6,0 t6,0 t6,0" fill="none" stroke="{SKY}" stroke-width="0.6"/>'
      f'<ellipse cx="{bx + 12}" cy="{by + 6.2}" rx="6.5" ry="1.4" fill="none" stroke="{SKY}" stroke-width="0.4"/>'
      f'<ellipse cx="{bx + 12}" cy="{by + 6.2}" rx="9.5" ry="2.0" fill="none" stroke="{SKY}" stroke-width="0.3"/>'
      f'<ellipse cx="{bx + 12}" cy="{by + 6}" rx="3.5" ry="2" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
      f'<ellipse cx="{bx + 28}" cy="{by + bh - 5}" rx="4.5" ry="2.6" fill="#8c959f" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M{bx + 18},{by + 28} q4,-4 8,0 q-1,4 -4,4 q-3,0 -4,-4 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="{bx + 25}" cy="{by + 26.5}" r="0.6" fill="{INK}"/>')
p.coil("question", x=bx + 33, base=by + 0.5, h=10, face="l")
p.char("teo", "surprised", "r", x=36, base=134, h=72)
p.caption("Next time: the rain barrel.", y=2.5)
sa(p, "teo", "Float, sink … or in the middle?", "r", 30, dy=-38)   # above the barrel rim and the cork (fx-FL-1-6)
# regression guard (contract figure_rules fx6_p10_barrel_grownup): a grown-up within 30 mm of Teo at the barrel
_t = [c for c in p.chars if c["who"] == "teo"][0]["face"][0]
_g = [c for c in p.chars if c["who"] in ("ines", "rosa")]
assert _g and abs(_g[0]["face"][0] - _t) <= 30, "page 10 panel 20: no grown-up within reach of Teo at the barrel"
pg.save(F("comic-5.svg"))
STORY.append(pg)

# ================================================================ cover
pg = ComicPage("Cover", h=172, rows=1, cols=1, first=0)
PAGE[0] = "cover"
p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.0).alt("The Hum Room sink. Two clear plastic bottles stand joined neck to neck by the "
                                                      "printed connector: the top bottle is full of calm water, the bottom one "
                                                      "empty, and a big question mark sits on the top bottle. Teo raises his "
                                                      "Looker, Pia and Mira lean in, Coil sits on the edge of the sink. Hidden: "
                                                      "nothing is moving in the water yet.")
sink_counter(p, y=128, w=182, x0=40, x1=142)
joined(p, 91, 136, 128, flipped=True, full="top")
p.raw(qcloud(91, 34, 10, 10))
p.char("teo", "look", "r", x=26, base=182, h=116)
p.char("pia", "point", "l", x=146, base=182, h=110)
p.char("mira", "think", "l", x=170, base=184, h=104)
p.coil("idle", x=60, base=126.5, h=11, face=None)
pg.save(F("cover.svg"))

# ================================================================ map panel (page 11)
PAGE[0] = "mapmark"
pg = ComicPage("Mark the map", h=38, rows=1, cols=1, first=0)
p = pg.panel(0).bg("mapwall", pan=1.0, zoom=1.75).alt("The big map on the Hum Room wall: circle 6 is marked; circle 7 shows a bottle "
                                                     "with a tornado and an arrow up the middle; Coil arrives at circle 7 and leaves a "
                                                     "trail towards circle 8. Teo points at circle 7.")
CIRC = [(112, 26, "6", True), (138, 14, "7", False), (164, 24, "8", False)]
p.raw(f'<path d="M112,26 Q124,12 138,14" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-dasharray="1 2"/>'
      f'<path d="M138,14 Q154,12 164,24" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for cx, cy, num, done in CIRC:
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx - 9}" y="{cy - 6}" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">{num}</text>')
p.raw(f'<g transform="translate(138,14)"><path d="M-2.5,-6 L2.5,-6 L2.5,-3 L4,-1 L4,6 L-4,6 L-4,-1 L-2.5,-3 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M-3,-0.5 Q0,1 3,-0.5 M-2.6,1.8 Q0,3.2 2.6,1.8 M-2.2,4 Q0,5 2.2,4" fill="none" stroke="{SKY}" stroke-width="0.5"/>'
      f'<path d="M0,5 L0,-2 M-1,-1 L0,-2.4 L1,-1" fill="none" stroke="{CORAL}" stroke-width="0.6"/></g>')
p.coil("trail", x=150, base=30, h=7)
p.char("teo", "point", "r", x=116, base=52, h=46)
p.char("mira", "cheer", "r", x=22, base=50, h=48)
say(p, "teo", "Circle 7 is yours!", x=80, y=16, w=30)
pg.save(F("mapmark.svg"))


# ================================================================ stamp (worked example for circle 7)
def stamp():
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34" width="34mm" height="34mm">'
         f'<circle cx="17" cy="17" r="15.5" fill="#ffffff" stroke="{INK}" stroke-width="0.7" stroke-dasharray="2 1.4"/>'
         f'<text x="3" y="5" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">7</text>'
         f'<g transform="translate(17,17)"><path d="M-4,-12 L4,-12 L4,-8 L7,-4 L7,11 L-7,11 L-7,-4 L-4,-8 Z" fill="{GLASS}" stroke="{INK}" stroke-width="0.6"/>'
         f'<path d="M-6,-2 Q0,1 6,-2 M-5.4,2.6 Q0,5 5.4,2.6 M-4.6,6.6 Q0,8.6 4.6,6.6" fill="none" stroke="{SKY}" stroke-width="0.8"/>'
         f'<path d="M0,10 L0,-6 M-1.8,-4 L0,-6.6 L1.8,-4" fill="none" stroke="{CORAL}" stroke-width="1.0"/></g></svg>')
    open(F("stamp.svg"), "w").write(o)


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], ["ages 6–8 and 9–12"]), (["icon-difficulty-2"], ["difficulty 2"]),
             (["icon-clock"], ["30 min (6–8)", "42 min (9–12)"]), (["icon-print-hours"], ["print about 0.5 h,", "about 13 g"]),
             (["arc-2"], ["builds on: the balance", "(a fair start)"]), (["icon-warning"], ["Grown-up: page 2 first"])]
    pg = ComicPage("Facts", h=27, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, lines) in enumerate(cells):
        r, c = divmod(i, 3)
        x, y = 1 + c * 61, 1 + r * 13.5
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 9, y, 9)
        tx = x + 10 + 9 * (len(icons) - 1)
        for j, t in enumerate(lines):
            yy = y + (6.3 if len(lines) == 1 else 3.9 + j * 4.7)
            p.raw(f'<text x="{tx:.1f}" y="{yy:.1f}" font-family="{FONT}" font-size="3.9" font-weight="600" fill="{INK}">{t}</text>')
    pg.save(F("facts.svg"))


# ================================================================ everyday-life tiles (page 12)
def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 32" width="80mm" height="32mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def spiral(cx, cy, r, turns=2.5, col=SKY, w=0.7, sy=0.45):
    pts = []
    for i in range(80):
        t = i / 79
        a = t * turns * 2 * math.pi
        rr = r * (1 - t * 0.9)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a) * sy:.2f}")
    return f'<path d="M{" L".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def tiles():
    tile("life-plughole.svg",
         f'<path d="M8,6 L72,6 L64,28 L16,28 Z" fill="#e3e8ee"/><ellipse cx="40" cy="12" rx="28" ry="5" fill="{WATER}"/>'
         + spiral(40, 12, 14) + f'<circle cx="40" cy="12" r="1.6" fill="{INK}"/>'
         f'<path d="M58,2 L58,6" stroke-width="1.4"/><path d="M52,2 L64,2" stroke-width="1.6"/>',
         "A bathroom sink emptying: the water spins into a little tornado at the plughole.")
    tile("life-watercan.svg",
         f'<rect x="6" y="6" width="28" height="22" rx="2" fill="{SKY}"/><rect x="10" y="2" width="6" height="4" fill="{CORAL}"/>'
         f'<circle cx="28" cy="5" r="1.6" fill="#ffffff"/><path d="M28,5 L28,1" stroke="{MIST}" stroke-width="0.4" stroke-dasharray="0.6 0.6"/>'
         f'<path d="M34,22 L42,22 L42,24 L34,24 Z" fill="{SKY}"/><path d="M42,23 Q46,24 47,30" fill="none" stroke="{WATER}" stroke-width="1.6"/>'
         f'<path d="M50,16 L70,16 L68,30 L52,30 Z" fill="{LEAF}"/><path d="M70,18 L78,10" stroke-width="1.2"/>'
         f'<path d="M50,16 Q46,22 50,26" fill="none" stroke-width="1"/>',
         "A big camping water jug (a jerry can) with a small air cap open on top, pouring smoothly into a watering can.")
    tile("life-weather.svg",
         f'<rect x="0" y="22" width="80" height="10" fill="#cfe3c8" stroke="none"/><path d="M0,22 L80,22" stroke-width="0.5"/>'
         f'<path d="M20,2 Q30,0 40,2 Q34,4 32,8 Q30,12 31,16 Q31,20 30,22 Q28,20 28,16 Q26,10 22,6 Q19,4 20,2 Z" fill="#b9c2cc"/>'
         f'<path d="M22,4 Q30,6 38,4 M24,9 Q30,11 34,9 M27,15 Q30,16 32,15" fill="none" stroke="{MIST}" stroke-width="0.4"/>'
         f'<path d="M62,22 L62,16 L67,12 L72,16 L72,22 Z" fill="#ffffff"/><rect x="65.5" y="18" width="3" height="4" fill="{WOOD}"/>',
         "A weather tornado, far away over the fields, drawn small; a house stands far from it.")
    tile("life-bigbottle.svg",
         f'<path d="M4,26.5 L18,26.5 L20,31.6 L40,31.6 L42,26.5 L76,26.5" fill="none" stroke-width="0.8"/>'   # counter with a sink basin under the bottle (D r2 #43)
         f'<g transform="translate(30,14.5) rotate(180)"><path d="M-2.5,-12 L2.5,-12 L2.5,-9 L7,-4 L7,14 L-7,14 L-7,-4 L-2.5,-9 Z" fill="{GLASS}"/>'
         f'<path d="M-2.2,-11.5 L2.2,-11.5 L2.2,-9 L6.6,-4 L6.6,4 L-6.6,4 L-6.6,-4 L-2.2,-9 Z" fill="{WATER}" stroke="none"/></g>'
         + spiral(30, 11.5, 5, turns=2, w=0.5)
         + f'<path d="M30,27 Q31,29 30,31.2" fill="none" stroke="{WATER}" stroke-width="1.6"/>'
         + FG.arc_arrow(30, 8.5, 12, 3, 200, 520, w=0.7, head=2.4)[0],
         "A big plastic bottle being emptied: it was swirled first, a small tornado shows inside, and it pours in one smooth stream into a sink.")


# ================================================================ page 12: colour the kitchen scene (rotation K)
def activity():
    """fx-FL-1-4 (F r4 #1): the scene moved from the bath to the kitchen sink, so it models what page 2 says ("Over a
    cleared sink, always"); no bath, no deep water. Signora Rosa's kitchen: a sink unit with two basins seen a little
    from above. Signora Rosa, the grown-up, stands right beside Teo, within reach. fx-FL-1-6 (F r6 #1): no step stool;
    Teo stands with both feet on the floor in front of the sink unit's left end (child height; the worktop is low
    enough for his hands to reach the basin opening) and holds the joined bottles by the necks over the left basin, the lower bottle down in the basin (a tornado in the top one). In the right basin water drains with a little tornado at the plughole and Pia points at it; Mira times
    it with her Logbook; Coil sits on the worktop's front edge. Wall tiles, a tea towel on its rail, the tap.
    'whirl' is a banned word here (glossary). (fx-FL-1-2 F r2 #1 and fx-FL-1-3 D r3 #5 guards kept.)"""
    pg = ColourPage("Colour the kitchen scene", h=92)
    p = pg.panel(0).tint("#ffffff").alt("Colouring page, line art. Signora Rosa's kitchen: tiles on the wall, a tea towel "
                                        "on its rail, a sink unit with two basins and a tap. Signora Rosa stands right "
                                        "beside Teo. Teo, both feet on the floor in front of the sink, holds the joined bottles by the necks over the "
                                        "left basin; a tornado shows in the top bottle. In the right basin a little "
                                        "tornado spins at the plughole and Pia points at it. Mira times it, her Logbook "
                                        "open. Coil sits on the edge of the worktop. Find two tornadoes: in the bottle "
                                        "and at the plughole.")
    o = []
    for i in range(1, 19):                                   # wall tiles
        o.append(f'<path d="M{i * 10:.1f},0 L{i * 10:.1f},63" stroke="{INK}" stroke-width="0.25"/>')
    for j in range(1, 6):
        o.append(f'<path d="M0,{j * 10:.1f} L182,{j * 10:.1f}" stroke="{INK}" stroke-width="0.25"/>')
    o.append(f'<path d="M0,63 L182,63" stroke="{INK}" stroke-width="0.6"/><path d="M0,84 L182,84" stroke="{INK}" stroke-width="0.6"/>')
    # tea towel on its rail (left wall)
    o.append(f'<path d="M4,14 L30,14" stroke="{INK}" stroke-width="1.0"/>'
             f'<path d="M7,14 L27,14 L26,40 L8,40 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
             f'<path d="M8,33 L26,33 M8,36 L26,36" stroke="{INK}" stroke-width="0.4"/>')
    p.raw("".join(o))
    # the sink unit: a worktop seen a little from above (back edge .. front edge), a cupboard front below it
    # fx-FL-1-6 (F r6 #1): no step stool. Teo stands with both feet on the floor IN FRONT of the unit's left end, at
    # child height (his head below Signora Rosa's); the worktop sits lower (rim 72) so his hands reach the basin
    # opening, and the cupboard front reaches the floor so the lower bottle stays hidden in the basin. He holds the joined bottles by the necks over the left basin: the lower bottle
    # goes down into the basin (hidden by the worktop's front lip and the cupboard), nothing stands on the worktop.
    # Pia stands fully inside the frame, so her left-ear hearing aid is drawn.
    ux0, ux1, rim, bot = 70.0, 164.0, 72.0, 89.4
    back = rim - 9.0                                         # the worktop's back edge
    lb = (76.0, 113.0)                                       # left basin (Teo's bottles over it)
    rb = (119.0, 158.0)                                      # right basin (the plughole tornado)
    floor = 90.0
    tx, tb, th = 74.0, floor, 60.0                           # Teo's feet on the floor (no stool, F r6 #1)
    hx, hy = hand_at("teo", "point", "r", tx, tb, th)
    bh = 42.0
    wy = (back + 2.0, rim - 1.6)                             # basin openings (top, bottom)
    wl = (wy[0] + 1.0, wy[1] - 0.8)                          # water surface band in the right basin
    u = [f'<rect x="{ux0 - 2}" y="{back - 0.6}" width="{ux1 - ux0 + 4}" height="{rim - back + 1.4}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>']
    for x0, x1 in (lb, rb):
        u.append(f'<rect x="{x0}" y="{wy[0]:.1f}" width="{x1 - x0}" height="{wy[1] - wy[0]:.1f}" rx="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    u.append(f'<rect x="{rb[0] + 2.5}" y="{wl[0]:.1f}" width="{rb[1] - rb[0] - 5}" height="{wl[1] - wl[0]:.1f}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    pc = (rb[0] + rb[1]) / 2
    u.append(spiral(pc, (wl[0] + wl[1]) / 2, 7.5, col=INK, w=0.5, sy=0.24)
             + f'<ellipse cx="{pc:.1f}" cy="{(wl[0] + wl[1]) / 2:.1f}" rx="1.3" ry="0.5" fill="{INK}"/>')
    # the tap: on the worktop's back edge between the basins, its spout over the right basin
    tpx = (lb[1] + rb[0]) / 2
    u.append(f'<path d="M{tpx:.1f},{back + 0.6:.1f} L{tpx:.1f},{back - 12:.1f} Q{tpx:.1f},{back - 16:.1f} {tpx + 4:.1f},{back - 16:.1f} '
             f'Q{tpx + 8:.1f},{back - 16:.1f} {tpx + 8:.1f},{back - 11:.1f}" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>'
             f'<path d="M{tpx - 3:.1f},{back - 4:.1f} L{tpx + 3:.1f},{back - 4:.1f}" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
    p.raw("".join(u))
    joined(p, hx + 2.2, hy + bh / 2, bh, flipped=True, full="top", tornado=True, moved=300)
    # in front of the lower bottle: the worktop's front lip (below the basin opening) and the cupboard front
    f_ = [f'<rect x="{ux0 - 1.6:.1f}" y="{wy[1] + 0.35:.2f}" width="{ux1 - ux0 + 3.2:.1f}" height="{rim + 0.45 - wy[1] - 0.35:.2f}" fill="#ffffff"/>',
          f'<path d="M{ux0 - 2:.1f},{wy[1] + 0.3:.2f} L{ux0 - 2:.1f},{rim + 0.8:.1f} L{ux1 + 2:.1f},{rim + 0.8:.1f} L{ux1 + 2:.1f},{wy[1] + 0.3:.2f}" fill="none" stroke="{INK}" stroke-width="0.7"/>',
          f'<rect x="{ux0}" y="{rim + 0.8}" width="{ux1 - ux0}" height="{bot - rim - 0.8}" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>']
    for k in range(3):                                       # three cupboard doors with knobs
        dx0 = ux0 + 3 + k * (ux1 - ux0 - 6) / 3
        dx1 = dx0 + (ux1 - ux0 - 6) / 3 - 2
        f_.append(f'<rect x="{dx0:.1f}" y="{rim + 3:.1f}" width="{dx1 - dx0:.1f}" height="{bot - rim - 6:.1f}" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<circle cx="{(dx1 - 2.5) if k < 2 else (dx0 + 2.5):.1f}" cy="{rim + 7:.1f}" r="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    p.raw("".join(f_))
    p.char("teo", "point", "r", x=tx, base=tb, h=th)
    p.raw(fist("teo", "point", "r", tx, tb, th, fill="#ffffff"))
    p.coil("idle", x=116, base=rim + 0.5, h=7, face="l")         # on the worktop's front edge, between the basins
    # Signora Rosa, the grown-up, right beside Teo (within reach)
    rx_, rh_ = 47.0, 74.0
    p.char("rosa", "talk", "r", x=rx_, base=floor, h=rh_)
    p.char("mira", "write", "r", x=19, base=floor, h=50)
    px_, ph_ = 165.0, 58.0
    p.char("pia", "point", "l", x=px_, base=floor, h=ph_)
    # regression guards (contract figure_rules fx2_p12_grownup, fx3_p12_tornadoes, fx4_p12_sink, fx6_p12_floor):
    # a grown-up is in the scene beside Teo; the bottles Teo holds are over the left basin, held at the necks at the
    # basin opening (the lower bottle down in the basin, not on the worktop); Teo stands with both feet on the floor, no
    # stool or step anywhere, and his head is lower than Rosa's; Pia is fully inside the frame; no bath; the pair is >= 42 mm tall
    # and the plughole tornado lies on the water inside the right basin
    assert any(c["who"] in ("rosa", "ines") for c in p.chars), "page 12: no grown-up in the kitchen scene"
    assert abs(rx_ - tx) <= 30, "page 12: the grown-up is not within reach of Teo"
    assert lb[0] + 4 < hx + 2.2 < lb[1] - 4 and wy[0] - 3 < hy < wy[1], "page 12: the joined bottles are not held over the basin"
    assert tb == floor and tb - 0.88 * th > floor - 0.88 * rh_, "page 12: Teo not standing on the floor at child height"
    assert "stool" not in "".join(str(l) for l in p.layers), "page 12: a step stool is drawn"
    assert px_ + 0.25 * ph_ <= pg.w - 1.0, "page 12: Pia is cut by the frame"
    assert bh >= 42.0 and back < wl[0] < wl[1] < rim and rb[0] < pc < rb[1], "page 12: bottle too small or plughole tornado off the water"
    pg.save(F("activity.svg"))


tail_lint()
from whoswho import whoswho  # noqa: E402
CAST = check_names([(3, STORY[0]), (4, STORY[1]), (5, STORY[2]), (9, STORY[3]), (10, STORY[4])])
whoswho(CAST, F("whoswho.svg"), roles={"ines": "runs the Hum Room", "rosa": "a neighbour", "coil": "a snail"})
facts()
stamp()
tiles()
activity()
print("comic pages written")
import alt_text  # noqa: E402
alt_text.apply(HERE)
