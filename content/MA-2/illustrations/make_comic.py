#!/usr/bin/env python3
"""MA-2 comic script (12-page booklet; words from content/MA-2/script.md; tool guide design/COMIC_HOWTO.md).

22 panels (contract.panels): part 1 = panels 1-12 (pages 3-5, 4 each), part 2 = panels 13-22 (pages 9-10, 5 each:
2 + 1 wide + 2). Also the cover, the facts strip, the who's who strip, the parts tray, the home-kit strip, the
map-mark panel, the everyday-life tiles and the page-12 activity (type F, finish the spinning pattern).
Characters are <use>s of design/style/assets.svg (facing variants, never mirrored). The ring and the wheels in the
story are the CAD parts' top views from the meshes (cadfig.py), laid on the table with a flat oblique squash.

Answer discipline before page 9: no pattern is drawn anywhere; the parts appear without paper or with an empty sheet,
or the pattern area is under a sheet with a '?'.

Run: .venv/bin/python content/MA-2/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, text_w, wrap, BUBBLE_MM  # noqa: E402
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
PAPERC = "#fbfaf6"


# ---------------------------------------------------------------- CAD parts in the story
def device(parts, x, y, w, squash=0.5, sheet=None, hide=None, pattern=None, pen=None, rot=0.0):
    """the CAD parts as one group, ring frame: (0, 0) = ring centre placed at (x, y), the ring's 158 mm = w.
    parts: list of (key, t) (t = ring teeth rolled; key 'ring' has no t) or (key, cx, cy, rot) loose parts.
    sheet: half-size of a paper sheet under it (world mm); hide: (w, h) of a '?' sheet over the middle (world mm);
    pattern: (key, hole) curve drawn on the paper; pen: key of the wheel holding a marker (outer hole)."""
    s = w / 158.0
    v = C.View(s, 0.0, 0.0)
    o = []
    if sheet:
        o.append(C.sheet(v, -sheet[0], -sheet[1], sheet[0], sheet[1], fill=PAPERC, lw=0.35))
    for prt in parts:
        if prt[0] == "ring":
            o.append(C.draw_part(v, "ring", lw=0.35))
    if pattern:
        pts = C.pattern(*pattern)
        d = "M" + " L".join(f"{v.pt(px, py)[0]:.2f},{v.pt(px, py)[1]:.2f}" for px, py in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{pattern[2] if len(pattern) > 2 else CORAL}" stroke-width="{max(0.35, 0.9 * s / 0.3):.2f}" stroke-linejoin="round"/>')
    for prt in parts:
        if prt[0] == "ring":
            continue
        if len(prt) == 2:
            o.append(C.draw_wheel_at(v, prt[0], prt[1], lw=0.35))
        else:
            o.append(C.draw_part(v, prt[0], prt[1], prt[2], prt[3], lw=0.35))
    if hide:
        o.append(C.hide_sheet(0, 0, hide[0] * s, hide[1] * s, rot=-4))
    inner = "".join(o)
    g = f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale(1,{squash})">{inner}</g>'
    if pen:
        hx, hy = C.hole_world(pen[0], pen[1])
        tip = (x + hx * s, y - hy * s * squash)
        g += C.marker(tip, L=w * 0.16, W=max(2.0, w * 0.045))
    return g


def loose(key, x, y, size, squash=1.0, rot=0.0):
    """one part drawn whole, size mm across, centred at (x, y)"""
    P = C.Part(key)
    b = P.base.bounds
    s = size / max(b[2] - b[0], b[3] - b[1])
    v = C.View(s, 0, 0)
    return f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale(1,{squash})">{C.draw_part(v, key, lw=0.35)}</g>'


def card(x, y, w, rot=-6, flower=True, neat=False):
    """Signora Rosa's folded card with her hand-drawn four-point flower (uneven: one point fat, one thin)"""
    h = w * 0.72
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#fff8ea" stroke="{INK}" stroke-width="0.5"/>',
         f'<path d="M0,{-h / 2:.2f} L0,{h / 2:.2f}" stroke="{MIST}" stroke-width="0.3" stroke-dasharray="1 0.8"/>']
    if flower:
        cx, cy, r = w * 0.25, 0, h * 0.34
        if neat:
            pts = C.pattern("wheel_18", "outer")
            s = r / 64.0
            d = "M" + " L".join(f"{cx + px * s:.2f},{cy - py * s:.2f}" for px, py in pts)
        else:
            # four uneven points, wobbly line (hand drawn)
            lob = [(0, 1.0, 0.55), (90, 0.75, 0.25), (180, 0.95, 0.42), (270, 0.62, 0.3)]
            pp = []
            for i in range(161):
                a = 2 * math.pi * i / 160
                rr = 0.35
                for ang, ln, wd in lob:
                    da = math.atan2(math.sin(a - math.radians(ang)), math.cos(a - math.radians(ang)))
                    rr = max(rr, ln * math.exp(-(da / wd) ** 2))
                rr *= 1 + 0.05 * math.sin(9 * a)
                pp.append((cx + r * rr * math.cos(a), cy + r * rr * math.sin(a)))
            d = "M" + " L".join(f"{px:.2f},{py:.2f}" for px, py in pp)
        o.append(f'<path d="{d}" fill="none" stroke="{PLUM}" stroke-width="0.6" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.9" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>')
        o.append(f'<path d="M{-w * 0.38:.2f},{-h * 0.2:.2f} l{w * 0.22:.2f},0 M{-w * 0.38:.2f},{-h * 0.05:.2f} l{w * 0.18:.2f},0 M{-w * 0.38:.2f},{h * 0.1:.2f} l{w * 0.2:.2f},0" stroke="{MIST}" stroke-width="0.35"/>')
    o.append("</g>")
    return "".join(o)


def logbook(x, y, w=26, lines=(), rot=-4, h=None):
    # mfx-MA-2 (localization master fix): words drawn in the art at 4.6 mm (13.0 pt; 10.1 pt at the lowest bilingual k = 0.78)
    h = w * 0.7 if h is None else h
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="{-w / 2 - 1.5:.2f}" y="{-h / 2 - 1.5:.2f}" width="{w + 3:.2f}" height="{h + 3:.2f}" rx="1.5" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>',
         f'<rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="{-w / 2 + 1.8:.2f}" y="{-h / 2 + 5.2 + i * 5.2:.2f}" font-family="{FONT}" font-size="4.6" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def sheet_rect(x, y, w, h, rot=0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="{-w / 2:.2f}" y="{-h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'fill="{PAPERC}" stroke="{MIST}" stroke-width="0.4"/></g>')


def table_top(x, y, w, h):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#c99a62" stroke="{INK}" stroke-width="0.5"/>'


# ---------------------------------------------------------------- bubble tails (MC-1 helper, copied: placement only)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9


def _rect_hits_circle(x0, y0, x1, y1, cx, cy, r):
    nx, ny = min(max(cx, x0), x1), min(max(cy, y0), y1)
    return math.hypot(nx - cx, ny - cy) < r


def _seg_hits_rect(ax, ay, bx, by, r):
    x0, y0, x1, y1 = r
    for i in range(21):
        t = i / 20
        x, y = ax + (bx - ax) * t, ay + (by - ay) * t
        if x0 < x < x1 and y0 < y < y1:
            return True
    return False


def _tip(p, c, x, y, gap=0.8, step=3):
    mx, my = c["mouth"]
    circles = c["faces"]
    allc = [f for ch in p.chars for f in ch["faces"]]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, step):
            ph = math.radians(i)
            tx, ty = fx + R * math.cos(ph), fy + R * math.sin(ph)
            if any(math.hypot(tx - gx, ty - gy) < gr + gap * 0.5 for gx, gy, gr in allc):
                continue
            if any(_seg_hits(x, y, tx, ty, gx, gy, gr) for gx, gy, gr in allc):
                continue
            d = math.hypot(tx - mx, ty - my)
            if best is None or d < best[0]:
                best = (d, tx, ty)
    if best is None:
        return None
    r = best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0
    return r, best[1], best[2]


def say(p, who, text, x, y, w=None, avoid=()):
    """speech bubble placed near (x, y): the nearest place inside the panel where it covers no face, no other bubble
    or caption, and from where its tail reaches the speaker's mouth (beside the face) without crossing a face or a box"""
    c = [c for c in p.chars if c["who"] == who][-1]
    p.say(who, text, x, y, w=w)
    b = p.bubbles.pop()
    bw, bh = b["w"], b["h"]
    boxes = [(q["cx"] - q["w"] / 2 - 1, q["cy"] - q["h"] / 2 - 1, q["cx"] + q["w"] / 2 + 1, q["cy"] + q["h"] / 2 + 1) for q in p.bubbles]
    boxes += [(q["x"] - 1, q["y"] - 1, q["x"] + q["w"] + 1, q["y"] + q["h"] + 1) for q in p.captions]
    boxes += list(avoid)
    allc = [f for ch in p.chars for f in ch["faces"]]
    prev_y = p.bubbles[-1]["cy"] if p.bubbles else None
    tails = [(q["cx"], q["cy"], q["tail_to"][0], q["tail_to"][1]) for q in p.bubbles if q.get("tail_to")]
    best = None
    yy = bh / 2 + 1.6
    while yy <= p.h - bh / 2 - 1.6:
        xx = bw / 2 + 1.6
        while xx <= p.w - bw / 2 - 1.6:
            r = (xx - bw / 2, yy - bh / 2, xx + bw / 2, yy + bh / 2)
            if not any(_rect_hits_circle(*r, fx, fy, fr * 1.02) for fx, fy, fr in allc) and \
               not any(r[0] < q[2] and q[0] < r[2] and r[1] < q[3] and q[1] < r[3] for q in boxes) and \
               not any(_seg_hits_rect(*tl, (r[0] - 1.5, r[1] - 1.5, r[2] + 1.5, r[3] + 1.5)) for tl in tails):
                pen = math.hypot(xx - x, yy - y) * 0.12
                if prev_y is not None and yy < prev_y - 1:
                    pen += 6
                if best is None or pen < best[0]:
                    t = _tip(p, c, xx, yy, step=6)
                    if t and t[0] <= 0.8 and not any(_seg_hits_rect(xx, yy, t[1], t[2], q) for q in boxes) and \
                       (best is None or pen + t[0] * 2 < best[0]):
                        best = (pen + t[0] * 2, xx, yy)
            xx += 1.5
        yy += 1.5
    if best is None:
        TAILS.append((PAGE[0], who, text, 99.0))
        return p.say(who, text, x, y, w=w)
    _, xx, yy = best
    t = _tip(p, c, xx, yy, step=1)
    TAILS.append((PAGE[0], who, text, t[0]))
    return p.say(who, text, xx, yy, w=w, tail_to=(t[1], t[2]))


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        if r > TAIL_MAX:
            print(f"  tail {pg_:<8} {who:<5} {r:4.2f} TOO FAR {text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


def five(title, first, page):
    """2 + 1 wide + 2 panels on a 262 mm page"""
    pg = ComicPage(title, h=262, rows=3, cols=2, row_h=[86.0, 82.0, 86.0], first=first, page=page)
    wide = pg.panels[2]
    wide.w = pg.w
    del pg.panels[3]
    for i, p in enumerate(pg.panels):
        p.i = i
    return pg


def held(x, y, key, size, rot=0):
    return loose(key, x, y, size, rot=rot)


# stage 4 (pr-MA-2): props held ON the symbol's own hands. The hand circles are read from design/style/assets.svg
# (skin-filled circles of the symbol), mapped into the panel like p.char() does; the prop is drawn over the body and
# the same hand circle is drawn again on top, so the fingers grip it (the MS-1 fx1-10 method).
_ASSETS = open(os.path.join(ROOT, "design", "style", "assets.svg")).read()
SKIN = {"mira": "#b07a52", "teo": "#6f4a33", "pia": "#f3d2b3"}


def hand_pts(who, pose, face, x, base, h):
    """[(x, y, r)] of the symbol's hands in panel mm, viewer's left first"""
    import re
    sid = f"{who}-{pose}" + (f"-{face}" if face else "")
    m = re.search(r'<symbol id="%s" viewBox="0 0 200 200".*?</symbol>' % sid, _ASSETS, re.S)
    k = h / 200.0
    left, top = x - 100 * k, base - 190 * k
    cs = re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="(5\.[2468])" fill="%s"' % SKIN[who], m.group(0))
    return sorted(((left + float(a) * k, top + float(b) * k, float(r) * k) for a, b, r in cs), key=lambda t: t[0])


def hand_svg(who, hx, hy, r):
    return (f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{r:.2f}" fill="{SKIN[who]}" stroke="{INK}" '
            f'stroke-width="{r * 2.2 / 5.6:.2f}"/>')


def grip(who, pose, face, x, base, h, key, size, hand=None, dy=0.0, squash=1.0, dx=0.0):
    """part `key` (CAD top view, `size` mm across) held in hand `hand` (0 = viewer's left, 1 = right) or, with hand=None,
    in both hands at chest height (covers the build pose's own chest gear); hands redrawn on top"""
    hs = hand_pts(who, pose, face, x, base, h)
    if hand is None:
        cx, cy = (hs[0][0] + hs[1][0]) / 2, (hs[0][1] + hs[1][1]) / 2 - 2.2 * h / 70 + dy
        on = hs
    else:
        cx, cy = hs[hand][0] + dx, hs[hand][1] + dy
        on = [hs[hand]]
    return loose(key, cx, cy, size, squash=squash) + "".join(hand_svg(who, *t) for t in on)


STORY = []
# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=3)
PAGE[0] = "p3"
p = pg.panel(0).bg("humroom", pan=0.62).alt("The Hum Room in the morning. Signora Rosa comes in holding a folded card. Signora Ines "
                                            "turns from the printer and waves. Mira, Teo and Pia look up from the big table. Coil sits "
                                            "in the plant pot. No machine parts yet.")
p.char("rosa", "talk", "r", x=15, base=125, h=74)
p.char("ines", "talk", "l", x=76, base=125, h=76)
p.char("pia", "stand", "l", x=34, base=112, h=38)
p.char("mira", "stand", "l", x=45, base=112, h=40)
p.char("teo", "stand", "l", x=56, base=112, h=38)
p.raw(card(24, 92, 10, rot=-10, flower=False))
p.caption("Signora Rosa brings a card.")
say(p, "ines", "Come in, Rosa!", x=69, y=22)
say(p, "rosa", "Hello, Ines! Hello, Mira, Teo and Pia!", x=26, y=44, w=40)

p = pg.panel(1).bg("humroom", pan=0.3, zoom=1.35).alt("At the table, Signora Rosa opens her card for the three children. On it is a hand-drawn "
                                                      "flower with four points; every point is a different size and the lines are shaky. Rosa points at it.")
p.raw(table_top(0, 96, 89, 40))
p.char("rosa", "talk", "r", x=18, base=140, h=100)
p.char("pia", "stand", "l", x=74, base=140, h=78)
p.raw(card(46, 104, 30, rot=-3))
say(p, "rosa", "This card is for my four grandchildren.", x=58, y=22, w=40)
say(p, "rosa", "I want a flower with four points.", x=56, y=52, w=36, avoid=[(28, 90, 64, 118)])

p = pg.panel(2).bg("bench").alt("Close-up: Teo looks at the flower through the Looker. Rosa's finger touches one point. "
                                "The four points are uneven: one fat, one thin.")
p.raw(card(42, 92, 62, rot=-2))
p.char("teo", "look", "r", x=16, base=150, h=104)
p.char("rosa", "talk", "l", x=86, base=160, h=104)
say(p, "rosa", "One for each grandchild.", x=56, y=14)
say(p, "teo", "This point is fat. That one is thin.", x=50, y=38, w=40)

p = pg.panel(3).bg("humroom", pan=0.05).alt("Signora Rosa sighs, the card in both hands. Pia leans forward with a pencil in her pocket. "
                                           "Coil watches from the plant pot by the window.")
p.char("rosa", "stand", "r", x=22, base=126, h=80)
p.char("pia", "think", "l", x=68, base=126, h=68)
p.raw(card(24, 92, 14, rot=4))
p.coil("idle", x=29, base=59, h=7, face="l")
p.caption("Coil the snail watches.")
say(p, "rosa", "I can't draw it neatly by hand.", x=42, y=24, w=34)
say(p, "pia", "What if we print something to help?", x=56, y=58, w=36)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=4)
PAGE[0] = "p4"
p = pg.panel(0).bg("humroom", pan=1.0).alt("Signora Ines at the printer, her hands on its door. The three children stand back behind a "
                                           "line on the floor. On the printer's bed: a flat ring and two small wheels, seen from the side.")
p.raw(f'<path d="M4,112 L60,112" stroke="{CORAL}" stroke-width="0.8" stroke-dasharray="2 1.5"/>')
p.char("ines", "stand", "r", x=58, base=126, h=80)
p.char("mira", "stand", "r", x=10, base=124, h=52)
p.char("teo", "stand", "r", x=22, base=124, h=52)
p.char("pia", "stand", "r", x=34, base=124, h=52)
p.fx("Hmmm", 72, 38, size=6, rot=-6, colour=MIST)
p.caption("Ines prints a ring and two wheels.")
say(p, "ines", "Stay back from the printer, please.", x=34, y=48, w=36)

p = pg.panel(1).bg("bench").alt("The printed parts on the table, seen from above: the ring with the number 72 and the start triangle, "
                                "wheel 24 and wheel 18 with their numbers, arrows and two holes each. Wheel 24 sits in the ring, and "
                                "gear 30 from the children's gear set sits in it too, on the right; the teeth of both sit between the "
                                "ring's teeth. Pia holds wheel 18 in both hands and says how meshing gears work; Mira points at the "
                                "ring. No paper, no marker, no line.")
# fx-MA-2-1 (judge H r1): the recall tied to the reused object: gear 30 from the gear set meshes with the ring while
# Pia says the one recall sentence (no number, no title)
p.raw(device([("ring",), ("wheel_24", 0.0), ("gear30", 54.0)], 30, 36, 40, squash=1.0))
p.caption("Gear 30 is from the gear set.", w=60)
p.char("mira", "point", "r", x=9, base=152, h=72)
p.char("pia", "build", "l", x=50, base=128, h=56)   # fx-MA-2-1: Teo leaves this panel; Pia speaks the recall
p.raw(grip("pia", "build", "l", 50, 128, 56, "wheel_18", 11))
_ring6 = [(8, 14, 52, 58)]   # keep the ring, wheel 24 and gear 30 readable
say(p, "mira", "The ring has 72 teeth inside.", x=22, y=72, w=30, avoid=[(44, 103, 56, 116)] + _ring6)
say(p, "pia", "When gears mesh, teeth pass one by one.", x=73, y=92, w=28, avoid=[(44, 103, 56, 116)] + _ring6)

p = pg.panel(2).bg("humroom", pan=0.4, zoom=1.3).alt("Teo lifts a marker in one hand and holds wheel 18 in the other, ready to draw on a blank "
                                                     "sheet. Mira holds up her open hand to him: wait. Her Logbook is under her other arm. The sheet is empty.")
p.raw(table_top(0, 100, 89, 40))
p.raw(sheet_rect(46, 108, 34, 10))
p.char("mira", "talk", "r", x=22, base=140, h=92)
p.char("teo", "talk", "l", x=66, base=140, h=92)
_th = hand_pts("teo", "talk", "l", 66, 140, 92)
p.raw(C.marker((_th[0][0] - 2.0, _th[0][1] - 9.0), lean=(-0.25, -0.95), L=12, W=2.6) + hand_svg("teo", *_th[0])
      + grip("teo", "talk", "l", 66, 140, 92, "wheel_18", 11, hand=1))
_keep = [(_th[0][0] - 6, _th[0][1] - 14, _th[0][0] + 6, _th[0][1] + 6), (_th[1][0] - 7, _th[1][1] - 7, _th[1][0] + 7, _th[1][1] + 7)]
say(p, "teo", "Let's draw right now!", x=62, y=14, avoid=_keep)
say(p, "mira", "Wait, Teo! Guess first.", x=24, y=30, avoid=_keep)

p = pg.panel(3).bg("humroom", pan=0.15, zoom=1.2).alt("Signora Ines sits down with the children, asking. Teo holds the Looker up. "
                                                      "Wheel 24 and wheel 18 lie side by side on the table. Coil on the table edge, "
                                                      "antennae like a question mark.")
p.raw(table_top(0, 102, 89, 40))
p.char("ines", "ask", "r", x=16, base=136, h=84)
p.char("teo", "look", "l", x=74, base=136, h=74)
p.raw(loose("wheel_24", 40, 106, 13, squash=0.5) + loose("wheel_18", 55, 106, 10, squash=0.5))
p.coil("question", x=34, base=101, h=7, face="l")
p.caption("Teo reads: What decides how many points a spinning pattern has?", w=80)
say(p, "ines", "Which wheel will draw four points?", x=50, y=44, w=36)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 5: panels 9-12 (shorter, the Guess first! box under them) ----------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=150, first=9, page=5)
PAGE[0] = "p5"
p = pg.panel(0).bg("humroom", pan=0.55, zoom=1.3).alt("Teo holds up wheel 18 in one hand, grinning. Signora Ines watches and asks. No paper.")
p.char("ines", "ask", "r", x=13, base=90, h=62)
p.char("teo", "cheer", "l", x=72, base=88, h=54)
p.raw(grip("teo", "cheer", "l", 72, 88, 54, "wheel_18", 9, hand=1, dy=-5.0, dx=2.5))
say(p, "ines", "What do you think will happen?", x=40, y=12, w=32)
say(p, "teo", "My guess: wheel 18. It's smaller!", x=44, y=40, w=30)

p = pg.panel(1).bg("humroom", pan=0.75, zoom=1.3).alt("Mira holds up wheel 24 in her raised hand, her Logbook under her other arm.")
p.char("mira", "talk", "l", x=66, base=92, h=66)
p.raw(grip("mira", "talk", "l", 66, 92, 66, "wheel_24", 11, hand=0, dy=-5.5, dx=-3.0))
say(p, "mira", "My guess: wheel 24. More teeth, more points.", x=26, y=30, w=34)

p = pg.panel(2).bg("humroom", pan=0.1, zoom=1.3).alt("Pia holds one wheel in each hand, side by side, and looks at their holes.")
p.char("pia", "build", "r", x=24, base=82, h=64)
p.raw(grip("pia", "build", "r", 24, 82, 64, "wheel_24", 11, hand=0, dy=-1.0, dx=-2.0) + grip("pia", "build", "r", 24, 82, 64, "wheel_18", 8.5, hand=1, dy=-1.0, dx=2.0))
say(p, "pia", "My guess: both the same.", x=62, y=14, w=30)
say(p, "pia", "What if the hole decides?", x=64, y=40, w=30)

p = pg.panel(3).bg("humroom", pan=0.35, zoom=1.15).alt("The three children tap fists over the table and shout together; the ring and the "
                                                       "wheels lie beside them with a blank sheet. Signora Ines points at the reader. Coil sits on the sheet's corner.")
p.raw(table_top(0, 56, 89, 30))
p.raw(sheet_rect(66, 60, 22, 7) + loose("ring", 50, 61, 18, squash=0.4) + loose("wheel_24", 61, 61, 5, squash=0.4) + loose("wheel_18", 66, 62, 4, squash=0.4))
p.char("mira", "cheer", "r", x=12, base=80, h=46)
p.char("teo", "cheer", "l", x=28, base=80, h=46)
p.char("pia", "cheer", "l", x=40, base=80, h=46)
p.char("ines", "talk", "l", x=79, base=80, h=56)
p.coil("idle", x=58, base=60, h=4.5, face="l")
p.fx("Tap!", 26, 20, size=7)
say(p, "mira", "Go!", x=8, y=10)
say(p, "ines", "Now you guess. The steps are next.", x=60, y=12, w=36)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 9-10): rows 86 / 82 / 86 mm
pg = five("Comic, part 2 (panels 13 to 17)", 13, 9)
PAGE[0] = "p9"
p = pg.panel(0).bg("bench").alt("Teo has pressed the marker down hard in wheel 24 and lets go in surprise; the wheel has jumped out of "
                                "the teeth and the line zig-zags and does not join. Pia and Mira lean in.")
p.raw(device([("ring",), ("wheel_24", 30.0)], 44, 34, 46, squash=0.62, sheet=(100, 100), pen=("wheel_24", 30.0)))
p.raw(f'<path d="M36,17 l3,3 l-2,2 l4,2 l-3,2 l4,2" fill="none" stroke="{CORAL}" stroke-width="0.8"/>')
p.char("teo", "surprised", "r", x=13, base=86, h=46)
p.char("pia", "surprised", "l", x=62, base=86, h=34)
p.char("mira", "surprised", "l", x=79, base=86, h=38)
p.fx("Clack!", 72, 12, size=8)
say(p, "teo", "It jumped! It's broken!", x=34, y=64)

p = pg.panel(1).bg("humroom", pan=0.48, zoom=1.0).alt("Wheel 24 in the taped ring on a fresh sheet, the marker standing in its hole. Signora Ines asks; "
                                                      "Teo answers with an open hand; Pia, holding wheel 18 for the next pattern, says to go gently.")
p.raw(table_top(0, 66, 89, 30))
p.raw(device([("ring",), ("wheel_24", 4.0)], 60, 72, 30, squash=0.42, sheet=(105, 105), pen=("wheel_24", 4.0)))
p.char("ines", "ask", "r", x=12, base=86, h=60)
p.char("teo", "talk", "r", x=34, base=86, h=44)   # fx-MA-2-2 (judge D r2): Teo beside Ines, Pia alone on the right, so her bubble has a clear tail
p.char("pia", "build", "l", x=82, base=86, h=40)   # fx-MA-2-2 (judge D r2): a gap between Teo and Pia for her tail
p.raw(grip("pia", "build", "l", 82, 86, 40, "wheel_18", 7))
say(p, "ines", "What were the teeth doing?", x=40, y=12, w=32)
say(p, "teo", "It jumped over a tooth.", x=52, y=30, w=26)
say(p, "pia", "Gently now.", x=66, y=44)   # fx-MA-2-1 (judge E r1): Pia leads the fix; each bubble has one owner

p = pg.panel(2).bg("bench").alt("Two finished patterns side by side on the table: wheel 24's with 3 points and wheel 18's with 4 points, "
                                "a pencil tick at each point; each wheel lies on its own sheet with its arrow back at the start "
                                "triangle. Teo points at the 4-point one; Mira holds her Logbook.")
p.raw(device([("ring",), ("wheel_24", 0.0)], 74, 46, 52, squash=0.7, sheet=(100, 100), pattern=("wheel_24", "outer")))
p.raw(device([("ring",), ("wheel_18", 0.0)], 132, 46, 52, squash=0.7, sheet=(100, 100), pattern=("wheel_18", "outer")))
p.char("mira", "write", "r", x=20, base=82, h=60)
p.char("teo", "point", "l", x=166, base=82, h=56)
say(p, "mira", "Wheel 24 made 3 points.", x=24, y=12)
say(p, "teo", "Wheel 18 made 4. My guess was right!", x=164, y=14, w=30)

p = pg.panel(3).bg("humroom", pan=0.7, zoom=1.3).alt("Mira's eraser is over 'wheel 24' in her Logbook. Signora Ines's hand rests near the page, "
                                                     "not touching it. Pia watches.")
p.char("mira", "worry", "r", x=22, base=88, h=64)
p.char("ines", "ask", "l", x=70, base=88, h=66)
p.char("pia", "stand", "l", x=48, base=88, h=34)
p.caption("Mira starts to erase her guess.")
# fx-MA-2-1 (judge D r1): the Logbook and the rubber are drawn, the rubber over the guess line
p.raw(logbook(31, 72, w=25, h=19 * 0.7, lines=[("guess: 24", MIST)], rot=-6)   # mfx-MA-2: 6 mm wider (same height, centre) so the 4.6 mm line fits
      + f'<g transform="translate(26,66.5) rotate(-20)"><rect x="-3.2" y="-1.8" width="6.4" height="3.6" rx="0.8" fill="#f4a6b5" stroke="{INK}" stroke-width="0.4"/></g>')
say(p, "ines", "What did it teach you?", x=40, y=26, w=28)

p = pg.panel(4).bg("bench").alt("Mira's Logbook shows both lines: her guess and the count. Teo has the Looker over wheel 18 in the ring, "
                                "counting its teeth along the ring with one finger. Pia holds both sheets.")
p.raw(logbook(36, 42, w=30, lines=[("guess: 24", MIST), ("18 made 4", PLUM)], rot=-3))   # fx-MA-2-1 (judge D r1): clear of Mira, text inside
p.raw(device([("ring",), ("wheel_18", 0.0)], 66, 60, 28, squash=0.7))
p.char("mira", "talk", "r", x=9, base=86, h=48)
p.char("teo", "look", "l", x=80, base=86, h=44)
say(p, "mira", "Wheel 24 drew fewer points. I'll keep both.", x=28, y=12, w=34, avoid=[(19, 30, 53, 54)])
say(p, "teo", "18 teeth fit round 72\u00a0teeth 4\u00a0times!", x=64, y=24, w=32, avoid=[(19, 30, 53, 54)])   # fx-MA-2-2 (judge R r2): the p11 words; fx-MA-2-3 (judge M r3): "fit round 72 teeth", not laps
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = five("Comic, part 2 (panels 18 to 22)", 18, 10)
PAGE[0] = "p10"
p = pg.panel(0).bg("humroom", pan=0.85, zoom=1.0).alt("Mira writes her guess in her Logbook; gear 30 from the gear set lies on the table by the ring. "
                                                      "A label in the corner says 9 to 12.")
p.raw(table_top(0, 66, 89, 30))
p.raw(device([("ring",)], 56, 72, 30, squash=0.42))
p.char("mira", "write", "r", x=20, base=86, h=62)
p.raw(loose("gear30", 36, 76, 13, squash=0.45))
p.raw(f'<rect x="70" y="3" width="16" height="7" rx="1.5" fill="{PLUM}"/><text x="78" y="8.2" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="#ffffff">9–12</text>')
say(p, "mira", "My guess: 2 points.", x=56, y=20)
say(p, "mira", "72 ÷ 30 = 2.4.", x=60, y=40)

p = pg.panel(1).bg("bench").alt("Gear 30 in the ring with the marker in its hole; Mira pushes it round and round; five small lap ticks "
                                "by the start triangle; the finished pattern has 12 points. Teo stares through the Looker.")
p.raw(device([("ring",), ("gear30", 0.0)], 46, 60, 38, squash=0.66, sheet=(100, 100), pattern=("gear30", "outer"), pen=("gear30", 0.0)))
p.raw("".join(f'<path d="M{50 + 2.0 * k:.2f},40 l0,3" stroke="{INK}" stroke-width="0.5"/>' for k in range(5)))
p.char("mira", "cheer", "r", x=9, base=86, h=42)
p.char("teo", "look", "l", x=82, base=86, h=40)
say(p, "mira", "Five laps! 12 points, not 2!", x=18, y=10, w=28, avoid=[(32, 48, 60, 74)])
say(p, "teo", "Bigger than wheel 24, but more points!", x=70, y=12, w=30, avoid=[(32, 48, 60, 74)])
say(p, "mira", "No erasing my guess!", x=40, y=28, w=26, avoid=[(32, 48, 60, 74)])   # fx-MA-2-3 (judge R r3): literal; "erase" as in the p9 caption

p = pg.panel(2).bg("humroom", pan=0.3, zoom=1.0).alt("Wheel 18 in the taped ring on the table, beside Signora Rosa's card. "
                                                     "Teo points at wheel 18 in the ring, Pia cheers, Mira reads her Logbook row. Rosa cheers: a neat "
                                                     "four-point flower is on the card.")
p.raw(table_top(0, 62, 182, 30))
p.raw(card(108, 70, 32, rot=0, neat=True))
p.raw(device([("ring",), ("wheel_18", 0.0)], 78, 68, 24, squash=0.42))
p.char("mira", "write", "r", x=20, base=82, h=56)
p.char("teo", "point", "r", x=56, base=82, h=50)
p.char("pia", "cheer", "l", x=138, base=82, h=50)
p.char("rosa", "cheer", "l", x=166, base=82, h=60)
say(p, "teo", "Wheel 18 made 4. We use it!", x=60, y=14, w=34)
say(p, "rosa", "Four points! One for each!", x=140, y=14, w=30)

p = pg.panel(3).bg("mapwall", pan=0.5, zoom=1.0).alt("The journey map on the workshop wall; the children's spare patterns, each on its own "
                                                     "sheet, are taped round the Hum Room region as a border. Mira reads the region label aloud; "
                                                     "Teo holds up a marker; Rosa holds her card.")
pats = ["wheel_24", "wheel_18", "gear30", "wheel_18", "wheel_24", "gear45"]
for k, key in enumerate(pats):
    x0, y0 = 14 + 12 * k, 10 if k % 2 == 0 else 12
    pts = C.pattern(key, "outer")
    sc = 4.6 / 64
    d = "M" + " L".join(f"{x0 + px * sc:.2f},{y0 - py * sc:.2f}" for px, py in pts)
    p.raw(sheet_rect(x0, y0, 10.5, 10.5) + f'<path d="{d}" fill="none" stroke="{[CORAL, PLUM, LEAF, SKY][k % 4]}" stroke-width="0.35"/>')
p.raw(f'<rect x="12" y="18" width="64" height="12" rx="3" fill="#fff1c2" stroke="{INK}" stroke-width="0.5"/>'
      f'<text x="44" y="26" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">Hum Room</text>')
p.char("mira", "talk", "r", x=10, base=86, h=36)
p.char("teo", "cheer", "l", x=56, base=86, h=34)
p.char("rosa", "stand", "l", x=80, base=86, h=38)
p.caption("Mira reads the map. Things we make can measure, lift and push for us.", x=2.5, y=32, w=60)
say(p, "teo", "And draw!", x=40, y=50)

p = pg.panel(4).bg("humroom", pan=0.0, zoom=1.0).alt("Next time: the Hum Room's little sink. Water drains in a swirl with a hollow hole in the "
                                                     "middle, and a whistle comes up from the plughole. Coil leans over it, antennae like an exclamation mark.")
p.raw(f'<rect x="10" y="46" width="70" height="38" rx="4" fill="#e7edf2" stroke="{INK}" stroke-width="0.7"/>'
      f'<ellipse cx="45" cy="56" rx="30" ry="9" fill="#bcd6ea" stroke="{INK}" stroke-width="0.6"/>'
      + "".join(f'<path d="M{45 + r * math.cos(a):.2f},{56 + r * 0.3 * math.sin(a):.2f} A{r:.2f},{r * 0.3:.2f} 0 0 1 {45 - r * math.cos(a):.2f},{56 - r * 0.3 * math.sin(a):.2f}" fill="none" stroke="{SKY}" stroke-width="0.6"/>'
                for r, a in ((24, 0.4), (17, 1.2), (11, 2.0), (6, 2.8)))
      + f'<ellipse cx="45" cy="56" rx="2.6" ry="1.1" fill="{INK}"/>'
      + "".join(f'<path d="M{45 + dx},{48 - k * 3} q2,-1.5 0,-3" fill="none" stroke="{MIST}" stroke-width="0.5"/>' for k, dx in enumerate((-3, 3, 0))))
p.coil("surprised", x=72, base=47, h=10, face="l")
p.caption("Water swirls down the plughole.")
p.fx("Wheee", 24, 64, size=7, colour=SKY)   # fx-MA-2-1 (judge D r1): beside the plughole swirl
pg.save(F("comic-5.svg"))
STORY.append(pg)

tail_lint()
cast = check_names(STORY)
print("cast", cast)
