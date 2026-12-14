#!/usr/bin/env python3
"""MC-2 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

20 panels: part 1 = panels 1-12 (booklet pages 3-5, before the instructions), part 2 = panels 13-20 (pages 9-10).
Also the cover picture, the congratulations/map panel, the home-kit strip, the everyday-life tiles and the colouring
page. Characters are <use>s of design/style/assets.svg (facing variants -l/-r, never mirrored); the machine is drawn
from the CAD (make_comic_figs.py renders: run make_figs.py, then make_comic_figs.py, then this).

Run: .venv/bin/python content/MC-2/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, ColourPage, INK, PAPER, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD = "#b98a55"


# ---------------------------------------------------------------- episode props (simple shapes, panel mm)
# fx3-16 (judge D r16, blocking): the bird's wheel IS the egg cam, drawn from the CAD profile (mc_2.egg_pts, the
# 8.20 square hole, the arrow through-cut), turning on a grey square shaft. Broken, it splits in two along a straight
# crack through the square hole (each piece keeps half the square); the shaft stub stays in the base.
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "experiments", "MC-2", "cad"))
import mc_2 as X3  # noqa: E402
from shapely.geometry import Polygon as _SP, box as _box  # noqa: E402
from shapely import affinity as _aff  # noqa: E402

SHAFT_GREY = "#8a929b"
EGG_K = 0.25          # bird units per CAD mm (egg cam 45 x 30 mm -> 11.25 x 7.5 bird units)
SHAFT_C = (0.0, -4.4)  # shaft centre in the bird's base (bird units)


def _egg_geom():
    """the egg cam's face in CAD mm, SVG axes (y down, top-view chirality kept): profile minus the square hole and
    the arrow cut; nose along +x"""
    g = _SP([(x, -y) for x, y in X3.egg_pts()])
    h = (X3.SHAFT_NOM + X3.KEY_LOC) / 2
    g = g.difference(_box(-h, -h, h, h))
    g = g.difference(_SP([(x, -y) for x, y in X3._arrow_cut(10.5, 180, as_pts=True)]))
    return g


EGG = _egg_geom()


def _geom_path(g, sw, fill=SUN):
    polys = list(g.geoms) if hasattr(g, "geoms") else [g]
    d = ""
    for pl in polys:
        for ring in [pl.exterior] + list(pl.interiors):
            d += "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in ring.coords[:-1]) + " Z "
    return (f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{INK}" stroke-width="{sw:.3f}" '
            f'stroke-linejoin="round"/>')


def shaft_end(cx, cy, k, sw):
    """the square shaft (8.00 mm) seen end-on in the square hole, with a short stub coming out towards the reader
    (offset up-right, away from the cam's arrow cut): the grey side faces, then the light end face"""
    a, dx, dy = 4.0 * k, 2.0 * k, -2.0 * k
    back = _box(cx - a, cy - a, cx + a, cy + a)
    hull = back.union(_aff.translate(back, dx, dy)).convex_hull
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in hull.exterior.coords[:-1]) + " Z"
    return (f'<path d="{d}" fill="{SHAFT_GREY}" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>'
            f'<rect x="{cx - a + dx:.2f}" y="{cy - a + dy:.2f}" width="{2 * a:.2f}" height="{2 * a:.2f}" fill="#b5bcc4" '
            f'stroke="{INK}" stroke-width="{sw:.2f}"/>')


def egg_cam(cx, cy, k, rot, sw=0.35):
    """the CAD egg cam face at (cx, cy), k units per CAD mm, nose turned rot deg (SVG, clockwise), on its shaft"""
    g = _aff.scale(_aff.rotate(EGG, rot, origin=(0, 0)), k, k, origin=(0, 0))
    g = _aff.translate(g, cx, cy)
    return _geom_path(g, sw) + shaft_end(cx, cy, k * 0.98, sw * 0.8)


def windup_bird(x, y, s=1.0, wheel=None, nod=0.0):
    """Signora Rosa's wind-up bird. (x, y) = centre of the base's bottom edge.
    fx3-17 (judge E r17 E5.1, keeping judge D r16): the wheel turns INSIDE the wooden box, behind its front wall, so its
    outline is never seen. A small window in the wall shows only the hub: the square shaft end-on in the wheel's square
    hole (CAD: mc_2 egg cam clipped to the window, which lies inside its smallest radius, 15 mm). wheel: 'hidden' (the
    wheel turns in the box; the rod stands on it, up through a slot in the box top: the bird nods) or None (the wheel
    is gone: the window shows the shaft stub on a dark, empty box, and the rod has dropped). nod: head tilt (deg)."""
    cx, cy = SHAFT_C
    wx, wy = 11.0 * EGG_K, 8.0 * EGG_K          # window half-size (bird units) = 11 x 8 CAD mm: corner 13.6 mm < 15 mm
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.7" '
         f'stroke-linejoin="round">',
         f'<rect x="-12" y="-10" width="24" height="10" rx="2" fill="{WOOD}"/>',
         f'<path d="M-10,-2.2 L10,-2.2" stroke="#8a6338" stroke-width="0.35"/>',
         f'<rect x="-1.4" y="-10.35" width="3.6" height="0.9" rx="0.3" fill="#3b3040" stroke-width="0.3"/>',
         f'<rect x="{cx - wx:.2f}" y="{cy - wy:.2f}" width="{2 * wx:.2f}" height="{2 * wy:.2f}" rx="0.5" fill="#3b3040"/>']
    if wheel in ("hidden", "egg"):
        g = _aff.translate(_aff.scale(_aff.rotate(EGG, -90, origin=(0, 0)), EGG_K, EGG_K, origin=(0, 0)), cx, cy)   # arrow cut off-window
        g = g.intersection(_box(cx - wx + 0.25, cy - wy + 0.25, cx + wx - 0.25, cy + wy - 0.25))
        o.append(_geom_path(g, 0.25))
        o.append(shaft_end(cx, cy, EGG_K * 0.98, 0.28))
        o.append(f'<path d="M0.4,-9.9 L0.4,-14.6" stroke="{CORAL}" stroke-width="1.3" stroke-linecap="butt"/>')
    else:
        o.append(shaft_end(cx, cy, EGG_K * 0.98, 0.28))
        o.append(f'<path d="M0.4,-9.9 L0.4,-13.0" stroke="{CORAL}" stroke-width="1.3" stroke-linecap="butt"/>')
    o.append(f'<g transform="translate(0,-2.6) rotate({nod} 4 -14)">'
             f'<ellipse cx="0" cy="-18" rx="9" ry="6" fill="{PLUM}"/><circle cx="8" cy="-24" r="4" fill="{PLUM}"/>'
             f'<path d="M11.5,-24 l4,1 l-4,1.2 Z" fill="{SUN}"/><circle cx="9" cy="-25" r="0.8" fill="{INK}" stroke="none"/>'
             f'<path d="M-9,-20 l-6,-3" fill="none" stroke-width="1.2"/></g></g>')
    return "".join(o)


def broken_wheel(x, y, k):
    """fx3-17 (judge E r17 E5.1, keeping judge D r16): what falls out of the box is the wheel's HUB, broken in two by a
    straight crack through its square hole (each piece keeps half of the square), plus a few small bits. Every outer
    edge is a jagged break line drawn inside the cam's smallest radius (<= 12.5 of 15 mm), so the wheel's outline cannot
    be read. (x, y) = the middle of the gap, at the bottom of the pieces; k = units per CAD mm"""
    radii = [12.0, 11.6, 10.2, 9.0, 9.6, 11.4, 12.3, 11.0, 8.6, 8.2, 9.8, 11.8, 12.4, 10.6, 9.2, 10.8]
    n = len(radii)
    jag = _SP([(r * math.cos(2 * math.pi * i / n + 0.2), r * math.sin(2 * math.pi * i / n + 0.2))
               for i, r in enumerate(radii)])
    g = _aff.scale(_aff.rotate(EGG, 90, origin=(0, 0)).intersection(jag), k, k, origin=(0, 0))
    nose = _aff.rotate(g.intersection(_box(0, -100, 100, 100)), 5, origin=(0, 12 * k))
    back = _aff.rotate(g.intersection(_box(-100, -100, 0, 100)), -4, origin=(0, 12 * k))
    nose = _aff.translate(nose, 0.8, 0)
    back = _aff.translate(back, -0.8, 0)
    big = lambda q: _SP() if q.is_empty else (max(q.geoms, key=lambda t: t.area) if hasattr(q, 'geoms') else q)
    nose, back = big(nose), big(back)          # drop slivers (the arrow-cut corners), keep each main piece
    bot = max(nose.bounds[3], back.bounds[3])
    nose, back = _aff.translate(nose, x, y - bot), _aff.translate(back, x, y - bot)
    bits = ""
    for bx, by, pts in ((-15.5, -1.2, [(0, 0), (2.6, -1.4), (3.4, 0.6), (1.2, 1.5)]),
                        (9.5, -0.8, [(0, 0), (2.0, -1.8), (3.0, 0.2), (0.8, 1.0)]),
                        (13.5, -2.6, [(0, 0), (1.6, -1.0), (1.9, 0.7)])):
        q = " L".join(f"{x + bx + u:.2f},{y + by + v:.2f}" for u, v in pts)
        bits += f'<path d="M{q} Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
    return _geom_path(nose, 0.6) + _geom_path(back, 0.6) + bits


def trolley(x, y, s=1.0):
    """the delivery trolley with one lumpy, rounded-triangle wheel (next adventure). (x, y) = ground under the front wheel"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">',
         f'<rect x="-6" y="-38" width="30" height="24" fill="#c49a64" stroke="{INK}" stroke-width="0.7"/>'
         f'<path d="M-6,-26 L24,-26" stroke="{INK}" stroke-width="0.5"/>'
         f'<path d="M-10,-14 L28,-14 L28,-11 L-10,-11 Z" fill="{MIST}" stroke="{INK}" stroke-width="0.6"/>'
         f'<path d="M28,-14 L34,-42" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
         f'<circle cx="22" cy="-5" r="5" fill="{INK}"/><circle cx="22" cy="-5" r="1.4" fill="#ffffff"/>']
    cx, cy, R = -4.0, -5.6, 5.6
    pts = []
    for k in range(3):
        a0 = math.radians(90 + 120 * k)
        for j in range(9):
            a = a0 - math.radians(30) + math.radians(60) * j / 8
            ox, oy = cx - R * 0.58 * math.cos(a0), cy + R * 0.58 * math.sin(a0)
            pts.append(f"{ox + R * 1.15 * math.cos(a):.2f},{oy - R * 1.15 * math.sin(a):.2f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="1.4" fill="#ffffff"/></g>')
    return "".join(o)


def zoom_circle(path, cx, cy, r, src_xy=None, fill="#ffffff", k=0.8):
    """a round close-up inset of an svg file, with an optional dashed leader to the point it magnifies"""
    m, w, h = nest_svg(path, 0, 0, w=2 * r * k)
    if h > 2 * r * k:
        m, w, h = nest_svg(path, 0, 0, h=2 * r * k)
    o = ""
    if src_xy:
        o += (f'<line x1="{src_xy[0]:.2f}" y1="{src_xy[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" '
              f'stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
    return (o + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="0.8"/>'
            f'<g transform="translate({cx - w / 2:.2f},{cy - h / 2:.2f})">{m}</g>')


def turn_arrow(cx, cy, rx, ry, a0, a1, w=1.1, col=INK, head=3.2):
    """fx3-10 (judge D r10): a curved Ink rotation arrow on an ellipse round (cx, cy), from a0 to a1 degrees (y up;
    a1 < a0 = clockwise on the page = forward for the crank and the cams, seen from the crank side)"""
    n = 26
    pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
           for i in range(n + 1)]
    (x0, y0), (x1, y1) = pts[-3], pts[-1]
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * head, y1 - uy * head
    hd = (f'<path d="M{x1:.2f},{y1:.2f} L{bx - uy * head * 0.62:.2f},{by + ux * head * 0.62:.2f} '
          f'L{bx + uy * head * 0.62:.2f},{by - ux * head * 0.62:.2f} Z" fill="{col}" stroke="#ffffff" stroke-width="0.35" '
          f'paint-order="stroke"/>')
    line = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts[:-2] + [(bx, by)])
    return (f'<path d="{line}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="{line}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>' + hd)


def badge(x, y, ok, r=2.6):
    """a tick in a leaf circle (the right way) or a cross in a coral circle (the wrong way), drawn, not typed"""
    if ok:
        m = (f'<path d="M{x - r * 0.5:.2f},{y:.2f} L{x - r * 0.1:.2f},{y + r * 0.42:.2f} L{x + r * 0.55:.2f},{y - r * 0.45:.2f}" '
             f'fill="none" stroke="#ffffff" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        d = r * 0.42
        m = (f'<path d="M{x - d:.2f},{y - d:.2f} L{x + d:.2f},{y + d:.2f} M{x + d:.2f},{y - d:.2f} L{x - d:.2f},{y + d:.2f}" '
             f'stroke="#ffffff" stroke-width="0.8" stroke-linecap="round"/>')
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LEAF if ok else CORAL}" stroke="{INK}" stroke-width="0.45"/>' + m


TEO_SKIN = "#6f4a33"


def teo_crank(p, hx, hy, h, ang=0.0, pose="point"):
    """fx3-11 (judge D r11): Teo's hand ON the crank. Teo in his on-model 'point' pose facing left (design/style
    assets, never mirrored) is placed so his hand (symbol point 53,118) lands at (hx, hy) on the crank disc's rim; the
    pointing finger is covered by a drawn, gripping hand in his skin colour and line weight (Ink, 2.2 symbol units):
    a fist with its curled fingers over the disc's edge and the thumb on top. Returns Teo's x and base."""
    k = h / 200.0
    # hand centre in the symbol: point-l (53, 118); surprised-l (58, 127) turned -7 deg about (100, 190) = (50.6, 132.6)
    hxs, hys = {"point": (53.0, 118.0), "surprised": (50.6, 132.6)}[pose]
    x, base = hx + (100 - hxs) * k, hy + (190 - hys) * k
    p.char("teo", pose, "l", x=x, base=base, h=h)
    r, sw = 7.0 * k, 2.2 * k
    cx, cy = hx - 2.6 * k, hy
    o = [f'<g transform="rotate({ang:.1f} {cx:.2f} {cy:.2f})">',
         f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{r:.2f}" ry="{r * 1.08:.2f}" fill="{TEO_SKIN}" stroke="{INK}" stroke-width="{sw:.2f}"/>']
    for i in (-1, 0, 1):   # three curled fingers wrapping the rim (finger creases on the disc side)
        yy = cy + i * r * 0.55
        o.append(f'<path d="M{cx - r * 0.95:.2f},{yy:.2f} q{r * 0.45:.2f},{-r * 0.12:.2f} {r * 0.7:.2f},0" fill="none" '
                 f'stroke="{INK}" stroke-width="{sw * 0.6:.2f}" stroke-linecap="round"/>')
    o.append(f'<path d="M{cx - r * 0.1:.2f},{cy - r * 1.0:.2f} q{-r * 0.75:.2f},{-r * 0.15:.2f} {-r * 0.95:.2f},{r * 0.45:.2f}" '
             f'fill="{TEO_SKIN}" stroke="{INK}" stroke-width="{sw * 0.8:.2f}" stroke-linecap="round"/>')   # thumb on top
    o.append("</g>")
    p.raw("".join(o))
    return x, base


def logbook_page(x, y, w=40, h=26, lines=(), fs=5):
    o = [f'<g transform="translate({x},{y}) rotate(-4)">',
         f'<rect x="-2" y="-2" width="{w + 4}" height="{h + 4}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="3" y="{8 + i * 8}" font-family="{FONT}" font-size="{fs}" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def machine(p, name, x, y, h):
    """the CAD-rendered machine standing on the bench (x = centre, y = bench top under its feet)"""
    from comic import nest_svg as ns
    _, w, hh = ns(F(name), 0, 0, h=h)
    return p.img(F(name), x - w / 2, y - hh, h=h)


# ---------------------------------------------------------------- bubble tails (fx3-0, as MC-1/MC-3)
# tools/comic.py ends a tail where the straight line bubble-centre -> mouth leaves the head, so a bubble above a head
# gets a tail that stops on the top of the hair. Here the tip is the point just outside the head outline (face circle,
# and Teo's hair circle) that is nearest to the mouth AND can be reached from the bubble centre without crossing the
# head. Judge D r10: every tail must END AT THE MOUTH; tail_lint() fails the script when a bubble sits so that its tail
# can only reach the top or back of the head (> TAIL_MAX face radii from the mouth). The fix is always placement.
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX = [], 0.9


def say(p, who, text, x, y, w=None, gap=0.8):
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx_, fy_, fr in circles:
        R = fr + gap
        for i in range(360):
            ph = math.radians(i)
            tx, ty = fx_ + R * math.cos(ph), fy_ + R * math.sin(ph)
            if any(math.hypot(tx - gx, ty - gy) < gr + gap * 0.5 for gx, gy, gr in circles):
                continue
            if any(_seg_hits(x, y, tx, ty, gx, gy, gr) for gx, gy, gr in circles):
                continue
            d = math.hypot(tx - mx, ty - my)
            if best is None or d < best[0]:
                best = (d, tx, ty)
    if best is None:
        TAILS.append((who, text, 99.0))
        return p.say(who, text, x, y, w=w)
    # a tip clearly above the mouth (on the side of the eyes or the hair) counts as 'too far' too
    TAILS.append((who, text, best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0))
    return p.say(who, text, x, y, w=w, tail_to=(best[1], best[2]))


def tail_lint():
    bad = [t for t in TAILS if t[2] > TAIL_MAX]
    for who, text, r in TAILS:
        print(f"  tail {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
# d12-3 (HUMAN_DIRECTIVES 12, plain English): each panel states plainly what happens. P1 shows the bird nodding with its
# wheel turning in the box (fx3-17, judge E r17: only the hub shows in a window, so the wheel's shape stays unknown and
# the children must find the cam by testing), P2 shows that wheel breaking and falling out as hub pieces and bits.
# Every drawn character is named by page 4 (check_names at the end): Rosa, Teo, Coil (P1), Pia, Mira (P3), Ines (P4).
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("lobby", pan=0.42).alt("Signora Rosa's flat. Signora Rosa shows Teo her wind-up bird on the shelf. A wheel turns inside the bird's wooden box; a small window in the box shows only its middle: the square shaft in the wheel's square hole. A little rod stands on the wheel and the bird nods. Coil the snail watches from the floor.")
p.raw(windup_bird(66, 66.6, 1.25, wheel="hidden", nod=12))
p.raw(turn_arrow(66, 61.1, 7.4, 5.6, -12, -168, w=0.9, head=2.6))   # fx3-16 (judge D r16): the wheel turns   # fx3-17 (judge E r17): round the window only
p.motion([(73, 27, 75, 23), (78, 26, 79, 22)], INK)
p.char("rosa", "talk", "r", x=22, base=124, h=96)
p.char("teo", "look", "l", x=78, base=126, h=56)
p.coil("idle", x=52, base=124, h=9)
p.caption("Signora Rosa's bird nods. Teo and Coil the snail watch.")
say(p, "rosa", "It waits, then nods hello!", x=50, y=86, w=28)

p = pg.panel(1).bg("lobby", pan=0.47, zoom=2.2).alt("Close-up: with a clack, the hidden wheel breaks and falls out of the box. On the shelf lie its middle, cracked in two straight through the square hole, and a few small bits. The window now shows only the shaft's end in an empty box; the little rod has dropped and the bird stops. Teo looks with the Looker.")
p.raw(windup_bird(32, 88, 2.1, wheel=None))
p.raw(broken_wheel(20, 103.5, 0.6))   # fx3-17: hub pieces in the clear floor space left of Teo
p.fx("CLACK!", 40, 22, size=8, rot=-6)
p.char("teo", "look", "l", x=66, base=176, h=124)
p.caption("The hidden wheel breaks.")   # fx3-16 (judges D, E r16)   # fx3-17 (judges E, G r17): the shape is not named
say(p, "teo", "Now it can't nod!", x=26, y=117, w=22)

p = pg.panel(2).bg("lobby", pan=0.95).alt("Pia and Mira come to look. Pia waves her arms: she wants to build a whole new bird. Mira holds her Logbook and thinks.")
p.char("pia", "cheer", "r", x=20, base=124, h=86)
p.char("mira", "think", "l", x=68, base=124, h=92)
p.caption("Pia and Mira come to help.")
say(p, "pia", "Let's build a new bird!", x=52, y=43, w=34)
say(p, "mira", "Wait. What made it nod?", x=46, y=96, w=26)

p = pg.panel(3).bg("humroom", pan=0.34).alt("Down in the Hum Room, Signora Ines looks at the bird on the workbench, its wheel gone. She asks what makes the rod go up; Teo answers that a wheel only goes round.")
p.raw(windup_bird(16, 77, 1.1, wheel=None))
p.char("teo", "point", "l", x=38, base=124, h=70)
p.char("ines", "stand", "l", x=71, base=124, h=100)
p.caption("In the Hum Room, with Signora Ines.")
say(p, "ines", "What makes the rod go up?", x=38, y=36, w=30)
say(p, "teo", "A wheel only goes round!", x=15, y=101, w=27)
pg1 = pg
pg.save(F("comic-1.svg"))

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=1.0).alt("Signora Ines stands by the printer, which is switched off and finished. Three new parts lie in its tray. The caption says: a crank turns a wheel round; can a wheel's shape push a rod up?")
p.char("ines", "talk", "r", x=20, base=124, h=100)
p.char("pia", "surprised", "r", x=72, base=124, h=78)
# fx3-13 (judge F r13): no 'hmmm' sound: the printer is finished and off while the children are near it
# fx3-13 (judge H r13, HUMAN_DIRECTIVES 12): the crank-turns-a-wheel idea restated in one sentence, then extended
p.caption("A crank turns a wheel round. Can a wheel's shape push a rod up?")
say(p, "ines", "I printed three cams for you.", x=42, y=70, w=30)   # tp1: beside her face

p = pg.panel(1).bg("bench").alt("Close-up on the workbench: a round cam, an egg cam and a snail cam. Coil stares at the snail cam.")
for key, cx in (("round", 47), ("egg", 63), ("snail", 79)):
    p.img(F(f"cad-cam-{key}-top.svg"), cx - 7, 74, h=14)
p.coil("surprised", x=80, base=123, h=12, face="l")
p.char("teo", "point", "r", x=17, base=156, h=100)
say(p, "teo", "A round one, an egg, a snail!", x=52, y=105, w=40)   # tp1: beside his face
p.caption("Cams: turning parts whose edge is near the middle, then far.")   # d12-3 (judge M polish): no "funny shape"

p = pg.panel(2).bg("humroom", pan=0.55).alt("Teo grabs the parts to try them straight away. Mira stops him.")
p.char("teo", "cheer", "r", x=20, base=104, h=74)   # tp1: Teo jumps (feet off the floor), so his bubble is the higher one
p.motion([(10, 110, 16, 110), (22, 110, 28, 110), (14, 114, 24, 114)], INK)
p.char("mira", "point", "l", x=74, base=140, h=92)
say(p, "teo", "Let's try them all, now!", x=48, y=56, w=30)
say(p, "mira", "Wait, Teo! Guess first!", x=46, y=82, w=28)

p = pg.panel(3).bg("humroom", pan=0.2).alt("Signora Ines asks. Mira, Pia and Teo think. Coil waits.")
p.char("ines", "ask", "r", x=15, base=124, h=94)
p.char("mira", "think", "l", x=40, base=126, h=64)
p.char("pia", "think", "l", x=55, base=126, h=59)   # fx3-13 (judge D r13): her hearing aid clear of Teo's hair
p.char("teo", "think", "l", x=78.5, base=126, h=54)
p.coil("wait", x=28, base=125, h=8)
say(p, "ines", "What will each cam do?", x=44, y=40, w=34)   # tp1: beside her face
pg2 = pg
pg.save(F("comic-2.svg"))

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9)
# fx3-16 (judge D r16, blocking): each guess is in the picture. The cam each child guesses about lies on the bench
# (CAD render, the same view as the Guess first pictures below, >= 25 mm wide) and the guess is drawn: Mira's 30 mm
# arrow on her Logbook page, Pia's thought cloud (flat, then a hump: wait, then lift), Teo's card enlarged (the round
# cam and a bump-bump zigzag)
def dashed(x0, y0, x1, y1):
    return (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{INK}" stroke-width="0.6" '
            f'stroke-dasharray="1.6 1.1"/>')


def guess_card(x, y, w, h, rot, body):
    return (f'<g transform="rotate({rot} {x + w / 2:.2f} {y + h / 2:.2f})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
            f'{body}</g>')


def cam_on_bench(p, name, x, y, w):
    m, _, h = nest_svg(F(name), x, y, w=w)
    p.raw(f'<ellipse cx="{x + w / 2:.2f}" cy="{y + h - 1.2:.2f}" rx="{w * 0.42:.2f}" ry="1.4" fill="#000000" opacity="0.12"/>' + m)


p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.6).alt("Mira holds her Logbook. Beside her on the bench lies the snail cam. Close-up of her Logbook page: she has drawn an up arrow 30 mm tall: her guess for how high the snail cam lifts the dancer.")
p.char("mira", "write", "r", x=22, base=78, h=68)
cam_on_bench(p, "cad-cam-snail-side.svg", 59.5, 45.5, 28.5)
p.raw(dashed(29, 58, 39, 55))
p.raw(guess_card(39, 44, 19, 25, -4,
                 f'<path d="M45,66 L45,49" stroke="{CORAL}" stroke-width="1.3"/>'
                 f'<path d="M45,46.4 L47.4,50.6 L42.6,50.6 Z" fill="{CORAL}"/>'
                 f'<path d="M42.4,66 L47.6,66" stroke="{INK}" stroke-width="0.7"/>'
                 f'<text x="48.6" y="58.6" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{INK}">30</text>'
                 f'<text x="48.6" y="63.4" font-family="{FONT}" font-size="4.3" font-weight="600" fill="{INK}">mm</text>'))
say(p, "mira", "Snail cam: 30\u00a0mm up. I'm sure!", x=60, y=33, w=44)

p = pg.panel(1).bg("humroom", pan=0.1, zoom=1.6).alt("Pia looks at the snail cam on the bench and thinks. Her thought cloud shows a flat line, then a hump: the dancer waits, then goes up.")
p.char("pia", "think", "l", x=66, base=78, h=66)
cam_on_bench(p, "cad-cam-snail-side.svg", 2.5, 45.5, 28.5)
_bumps = "".join(f'<circle cx="{46.5 + 13.2 * math.cos(math.radians(a)):.2f}" cy="{57 + 10.4 * math.sin(math.radians(a)):.2f}" '
                 f'r="4.2" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>' for a in range(0, 360, 36))
p.raw(_bumps + f'<ellipse cx="46.5" cy="57" rx="13.6" ry="10.8" fill="#ffffff"/>'
      f'<circle cx="60.6" cy="47.6" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
      f'<circle cx="62.6" cy="44.8" r="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M35.5,63 L44,63 C47,63 47.6,50 51,50 C54.4,50 55,63 58,63" fill="none" stroke="{CORAL}" stroke-width="1.4" '
      f'stroke-linecap="round" stroke-linejoin="round"/>'
      f'<path d="M34.5,66 L59,66" stroke="{INK}" stroke-width="0.5"/>')
say(p, "pia", "What if the snail cam makes it wait?", x=30, y=34, w=44)   # fx3-16 (judge E r16): "the snail" alone could be Coil

p = pg.panel(2).bg("humroom", pan=0.3, zoom=2.0).alt("Teo holds his guess card. Close-up of the card: the round cam, and beside it a sharp zigzag line: bump, bump.")
p.char("teo", "write", "r", x=22, base=78, h=60)
p.raw(dashed(28, 64, 41.5, 37.5))
_card = nest_svg(F("cad-cam-round-side.svg"), 41.5, 6, w=27)[0]
p.raw(guess_card(40, 3.5, 47, 33, -2,
                 _card + f'<path d="M69.5,26 L72.2,14 L74.9,26 L77.6,14 L80.3,26 L83,14 L85.6,26" fill="none" stroke="{CORAL}" '
                 f'stroke-width="1.3" stroke-linejoin="miter" stroke-linecap="round"/>'
                 f'<path d="M69,29.5 L86,29.5" stroke="{INK}" stroke-width="0.5"/>'))
say(p, "teo", "Round cam: it jumps! Bump, bump!", x=64, y=47, w=42)

p = pg.panel(3).tint("#efe7f7").alt("Pia and Mira turn to you, the reader.")
p.char("pia", "talk", "r", x=24, base=78, h=66)   # tp1: Pia left and nearer (first, higher bubble), Mira behind
p.char("mira", "talk", "l", x=72, base=78, h=56)
say(p, "pia", "Your turn! Guess first!", x=52, y=24, w=34)
say(p, "mira", "Then build it!", x=48, y=52, w=26)
pg3 = pg
pg.save(F("comic-3.svg"))

# ================================================================ PART 2 (pages 9-10)
# page 9: panels 13-16 ----------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.45).alt("The cam machine on the bench, with the snail cam. Teo, surprised, grips the crank disc's edge; a curved arrow on the disc shows him turning it backwards, against the arrow on the cam. Close-up: the snail cam, with the same backwards arrow and a red cross. It jams: CLUNK.")
# fx3-10 (judge D r10, judge Q r9): Teo's (on-model) pointing hand rests on the crank disc's edge; a curved Ink arrow on
# the disc turns BACKWARDS (anticlockwise seen from the crank side), and a close-up of the snail cam (same view as the
# Guess first picture, so it reads as the snail) shows the same backwards arrow against the cam's own cut arrow
MX, MB, MH = 30, 84, 70
machine(p, "cad-dev-snail-low.svg", MX, MB, MH)
DX, DY = MX + 0.157 * MH, MB - 0.343 * MH
p.raw(turn_arrow(DX, DY, 0.13 * MH, 0.25 * MH, -165, -15))
teo_crank(p, DX + 0.115 * MH, DY - 0.02 * MH, 86, pose="surprised")   # fx3-11b: surprised face for "It's stuck!"   # fx3-11 (judge D r11): his hand grips the disc's rim
p.raw(zoom_circle(F("cad-cam-snail-side.svg"), 19, 104, 14, fill="#ffffff", k=0.62) + turn_arrow(19, 104, 11.6, 11.6, 60, 200) + badge(30, 93, False))
p.fx("CLUNK!", 50, 121, size=8)
say(p, "teo", "It's stuck!", x=34, y=20, w=26)
p.caption("Teo cranks the snail cam backwards.")

p = pg.panel(1).bg("humroom", pan=0.6).alt("Pia wants a bigger handle to force it. Mira points at the little arrow cut in the snail cam (close-up).")
p.char("pia", "point", "r", x=17, base=124, h=82)
p.char("mira", "point", "l", x=77, base=124, h=90)
p.raw(zoom_circle(F("cad-cam-snail-top.svg"), 45, 98, 12.5))
say(p, "pia", "A bigger handle! Force it!", x=42, y=51, w=32)   # tp1: beside the faces, Pia's first (higher)
say(p, "mira", "Stop! Look, an arrow!", x=50, y=72, w=28)

p = pg.panel(2).bg("burst").alt("Teo cranks the right way, his hand on the crank disc's rim; a curved arrow on the disc and on the snail cam close-up turns forward, with a tick. The dancer goes slowly up, up, up, then flops down.")
QX, QB, QH = 22, 116, 58
machine(p, "cad-dev-snail-high.svg", QX, QB, QH)   # fx3-0: just before the drop (follower high)
# fx3-10 (judge D r10): the same curved arrow, now FORWARD (clockwise, with the cam's arrow), on the disc and round the
# snail cam in the close-up, with a tick
QDX, QDY = QX + 0.157 * QH, QB - 0.343 * QH
p.raw(turn_arrow(QDX, QDY, 0.13 * QH, 0.25 * QH, -15, -165))
p.raw(zoom_circle(F("cad-cam-snail-side.svg"), 72, 24, 12, fill="#ffffff", k=0.62) + turn_arrow(72, 24, 9.9, 9.9, 200, 60) + badge(81.5, 14.5, True))
teo_crank(p, QDX + 0.115 * QH, QDY + 0.02 * QH, 66)   # fx3-11 (judge D r11): his hand grips the rim, cranking forward
p.fx("up... up...", 26, 20, size=6, rot=-10, colour=PLUM)
p.fx("FLOP!", 22, 40, size=9, rot=6)
say(p, "teo", "This way round, it works!", x=77.5, y=87, w=20)   # fx3-11: right of his face, tail to his mouth

p = pg.panel(3).bg("humroom", pan=0.25, zoom=1.3).alt("Mira reads a lift of about 15 mm on the follower and wants to erase her guess of 30. Signora Ines asks her to keep both numbers.")
p.char("mira", "worry", "r", x=22, base=126, h=100)
p.char("ines", "ask", "l", x=72, base=146, h=104)
say(p, "mira", "Only about 15\u00a0mm. I'll erase 30.", x=55, y=44, w=46)   # d12-3 (judge M polish): about 15   # tp1: beside the faces, Mira's first (higher)
say(p, "ines", "Wait. Why not keep both numbers?", x=47, y=106, w=34)   # d12-3: plain English
pg4 = pg
pg.save(F("comic-4.svg"))

# page 10: panels 17-20 ---------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("bench", zoom=1.0).alt("Mira's Logbook: guess 30 mm, real about 15 mm. She keeps both numbers.")
p.raw(logbook_page(36.5, 88, 49, 30, [("guess: 30 mm", MIST), ("real: about 15 mm", INK), ("keep both!", PLUM)], fs=4.6))
p.char("mira", "cheer", "r", x=20, base=134, h=92)
say(p, "mira", "Guess 30, real about 15. I keep both!", x=58, y=62, w=46)   # tp1: beside her face

p = pg.panel(1).bg("bench").alt("The machine with the egg cam and Pia's paper bird: it waits, then nods. By testing, Pia finds that the egg cam makes it wait, then nod: the dance Rosa's bird did. Teo explains: at the far edge it goes up; at the near edge it drops.")
# tp1: Pia's bubble high and left (read first), Teo's low beside him (short tails, clear order)
machine(p, "cad-dev-egg-bird.svg", 44, 108, 56)
p.char("pia", "cheer", "r", x=13, base=128, h=100)
p.char("teo", "talk", "l", x=78, base=128, h=74)
say(p, "pia", "The egg cam makes it wait!", x=43, y=41, w=30)   # d12-3 (judge E polish): the agent stays on the dancer   # fx3-10 (judge E r10): the choice comes from the test
say(p, "teo", "Far edge: up! Near edge: it drops!", x=50, y=116, w=36)   # fx3-14b (judge E r14): Teo states the result in his own words   # d12-3 (judge G polish): the child explains first   # (judge M r10): it falls by its own weight

p = pg.panel(2).bg("lobby", pan=0.47).alt("Back at Signora Rosa's flat, Pia has fitted an egg cam inside the bird's box, under its rod (the window shows its middle on the shaft), because the egg cam waits, then lifts. The bird waits, then nods hello. Signora Rosa cheers. Pia asks the reader: did you pick this cam too?")
p.raw(windup_bird(62, 66.6, 1.25, wheel="hidden", nod=12))
p.motion([(76, 30, 80, 26), (78, 35, 83, 34)], INK)
p.char("rosa", "cheer", "r", x=22, base=124, h=96)
p.char("pia", "cheer", "l", x=74, base=126, h=60)   # d12-3 (judge D polish): Pia, the builder, fits the new wheel
p.caption("Back at Rosa's flat. Pia fits an egg cam: it waits, then lifts.")   # fx3-13 (judges D, E r13): the place named
say(p, "pia", "Did you pick this cam too?", x=49, y=103, w=24)   # fx3-14b (judge R r14): "yours" made clear   # fx3-13 (judge C r13): confirms the reader's T5b choice
say(p, "rosa", "It waits, then nods hello!", x=49, y=80, w=28)   # tp1: beside her face

p = pg.panel(3).bg("street", pan=0.42).alt("Next time: outside the building, a delivery trolley with a lumpy, rounded-triangle wheel goes bump, bump. Mira wonders why. Coil's antennae make a question mark.")
p.raw(trolley(48, 118, 1.0))
p.char("mira", "surprised", "r", x=18, base=126, h=78)
p.coil("question", x=76, base=121, h=10, face="l")
p.fx("bump! bump!", 64, 40, size=6.5, rot=-6)
say(p, "mira", "Why does that wheel go bump?", x=42, y=60, w=34)   # tp1: beside her face
p.caption("Next time...")
pg5 = pg
pg.save(F("comic-5.svg"))

# ================================================================ cover, congratulations, kit, tiles, colouring
pg = ComicPage("Cover", h=168, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.62, zoom=1.05).alt("The Hum Room. On the workbench, the cam machine with a paper dancer. Teo cranks, Pia cheers, Mira writes, Coil watches.")
machine(p, "cad-dev-round.svg", 96, 113, 104)   # fx3-17 (judges E, C r17): no cam-with-bird answer on the cover
p.char("pia", "cheer", "r", x=22, base=176, h=112)   # fx3-13 (judge D r13): her hearing aid clear of Mira
p.char("mira", "write", "r", x=61, base=178, h=114)
p.char("teo", "point", "l", x=136, base=178, h=98)
p.char("ines", "stand", "l", x=162, base=172, h=124)
p.coil("idle", x=126, base=113, h=13, face="l")
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=60, rows=1, cols=1, first=0)
p = pg.panel(0).bg("mapwall", zoom=1.75).alt("The big map on the Hum Room wall: circles 1 and 2 are marked; circle 3 shows a cam with an up-and-down arrow; Coil leaves a trail to circle 4. Mira points at circle 3: her fingertip touches it. Teo says he guessed the round cam would bump, but it was smooth.")
MIRA_X = 109
TEO_BX, TEO_BY = 72, 47   # fx3-14b: Teo's bubble right of his face, under Mira's bubble and left of Mira
# tp1: Mira's arm points level at about y 41; circle 3 now sits at the end of that line, and circles 1 and 2 are above it,
# so the pointing line passes no other circle
# fx3-0 (judge R r10/r11: the pointing hand must END AT circle 3): Mira stands further right, so the tip of her level
# pointing hand touches circle 3; circles 1 and 2 sit above her arm line, so it passes no other circle
C3 = (139, 41)
CIRC = [(122, 12, "1", True), (148, 11, "2", True), (C3[0], C3[1], "3", False), (168, 36, "4", False)]
p.raw(f'<path d="M122,12 Q135,4 148,11 Q150,30 {C3[0]},{C3[1]}" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-dasharray="1 2"/>'
      f'<path d="M{C3[0]},{C3[1]} Q150,54 168,36" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for cx, cy, num, done in CIRC:
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx - 9}" y="{cy - 7}" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">{num}</text>')
cx3, cy3 = C3
p.raw(f'<circle cx="{cx3}" cy="{cy3 + 2}" r="3.4" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M{cx3},{cy3 - 8} L{cx3},{cy3 - 2.5} M{cx3 - 1.6},{cy3 - 6.4} L{cx3},{cy3 - 8} L{cx3 + 1.6},{cy3 - 6.4} '
      f'M{cx3 - 1.6},{cy3 - 4.1} L{cx3},{cy3 - 2.5} L{cx3 + 1.6},{cy3 - 4.1}" stroke="{INK}" stroke-width="0.6" fill="none"/>')
p.coil("trail", x=158, base=53, h=8)
p.char("mira", "point", "r", x=MIRA_X, base=70, h=66)
p.char("teo", "cheer", "r", x=38, base=72, h=54)
say(p, "mira", "Circle 3 is yours!", x=MIRA_X - 30, y=22, w=28)
# fx3-14b (judge E r14): Teo compares his page-5 guess ('Round cam: it jumps! Bump, bump!') with what happened
say(p, "teo", "I guessed bump, bump. It was smooth!", x=TEO_BX, y=TEO_BY, w=40)
pg.save(F("mapmark.svg"))


# home-kit strip (page 2): props from the asset library, named as in the kit list
def kit():
    """r9: + the A3 journey map (pages 11-12); d12-3: Nice-to-have items only"""
    # d12-3 (HUMAN_DIRECTIVES 12): everything from home is Nice to have; the experiment works with the printed parts
    items = [("prop-paper", "paper", "(dancer)"), ("prop-tape", "tape", "(dancer)"), ("prop-scissors-safe", "safe scissors", "(grown-up)"),
             ("markers", "markers,", "pencil"), ("prop-cup", "yoghurt pot", "+ lid or film"), ("prop-ruler", "ruler", "(9–12)"),
             ("prop-map", "A3 journey", "map")]
    pg = ComicPage("From home, nice to have", h=25.5, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (sid, l1, l2) in enumerate(items):
        x = 13 + i * 26.0
        if sid == "prop-paper":
            p.raw(f'<rect x="{x - 5}" y="1" width="10" height="13.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
                  f'<path d="M{x - 2.5},5.5 l5,0 M{x - 2.5},8.5 l5,0 M{x - 2.5},11.5 l3.5,0" stroke="{MIST}" stroke-width="0.5"/>')
        elif sid == "markers":    # three markers, caps on, and the pencil
            for k, col in enumerate((CORAL, LEAF, SKY)):
                mx = x - 8 + 4.6 * k
                p.raw(f'<rect x="{mx - 1.8}" y="5" width="3.6" height="10" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                      f'<rect x="{mx - 1.8}" y="1.5" width="3.6" height="4.6" rx="0.8" fill="{col}" stroke="{INK}" stroke-width="0.5"/>')
            p.prop("prop-pencil", x + 1, 3, 12)
        else:
            p.prop(sid, x - 7, 0.5, 14)
        for k, line in enumerate((l1, l2)):
            p.raw(f'<text x="{x}" y="{19.6 + 4.5 * k}" text-anchor="middle" font-family="{FONT}" font-size="4.0" font-weight="600" fill="{INK}">{line}</text>')
    pg.save(F("kit.svg"))


# everyday-life tiles (page 12): simple original drawings, 80 x 34 mm each
def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def egg(cx, cy, s, rot=0, fill=SUN):
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})"><path d="M-5,0 C-5,-4.4 -2.6,-6 0,-6 '
            f'C3.6,-6 9,-3.4 9,0 C9,3.4 3.6,6 0,6 C-2.6,6 -5,4.4 -5,0 Z" fill="{fill}"/><circle cx="0" cy="0" r="1.3" fill="#ffffff"/></g>')


def tiles():
    # 1 sewing machine: zigzag stitch; inset: a cam pushing the needle bar side to side
    # fx3-0 (judge N/Q: each tile shows the mechanism working): the close-up shows the cam pushing the NEEDLE BAR (with its
    # needle) side to side; a dashed ring and leader tie it to the machine's needle
    tile("life-sewing.svg",
         f'<line x1="13" y1="17" x2="47" y2="17" stroke-dasharray="1 1"/><circle cx="9.5" cy="19" r="4.5" fill="none" stroke-dasharray="1 1"/>'
         f'<path d="M4,30 L44,30 L44,26 L38,26 L38,8 Q38,4 34,4 L10,4 Q6,4 6,8 L6,14 L14,14 L14,10 L32,10 L32,26 L4,26 Z" fill="{SKY}"/>'
         f'<rect x="8" y="14" width="3" height="6" fill="{MIST}"/><path d="M9.5,20 L9.5,25" stroke-width="0.8"/>'
         f'<path d="M2,32 L6,29 L10,32 L14,29 L18,32 L22,29" fill="none" stroke="{CORAL}" stroke-width="0.9"/>'
         f'<circle cx="62" cy="17" r="15" fill="#ffffff"/>' + egg(57, 17, 1.0, 0) +
         f'<rect x="66.2" y="5" width="3" height="18" fill="{MIST}"/><path d="M67.7,23 L67.7,29" stroke-width="0.8"/>'
         f'<path d="M71,26 L77,26 M72.4,24.6 L71,26 L72.4,27.4 M75.6,24.6 L77,26 L75.6,27.4" fill="none" stroke-width="0.6"/>',
         "A sewing machine sewing a zigzag stitch. Close-up of its needle: an egg-shaped cam pushes the needle bar, with the needle, side to side.")
    # 2 engine: a camshaft with pointed lobes; each valve rod rests on its lobe; the lobe pointing UP pushes its valve open
    def lobe(cx, cy, rot):   # base circle r 4.6 + a nose 8.6 from the shaft centre, nose at angle rot (0 = up)
        return (f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="M-4.6,0 A4.6,4.6 0 1 0 4.6,0 '
                f'L2.2,-6.6 Q0,-8.6 -2.2,-6.6 Z" fill="{SUN}"/><circle cx="0" cy="0" r="1.3" fill="#ffffff"/></g>')
    body = f'<rect x="4" y="23.6" width="70" height="3.4" rx="1.7" fill="{MIST}"/>'
    for vx, rot in ((18, 180), (44, 0), (66, 110)):   # nose down, UP (valve pushed open), sideways
        top = 25.3 - (8.6 if rot == 0 else 4.6)        # the rod's foot sits on the lobe's top
        body += lobe(vx, 25.3, rot)
        body += (f'<rect x="{vx - 1.2}" y="{top - 13}" width="2.4" height="13" fill="{CORAL}"/>'
                 f'<path d="M{vx - 4},{top - 3} L{vx + 4},{top - 3}" stroke-width="1.2"/>'
                 f'<path d="M{vx - 3},{top - 11} l6,1.3 l-6,1.3 l6,1.3 l-6,1.3 l6,1.3 l-6,1.3" fill="none" stroke="{LEAF}" stroke-width="0.7"/>')
    tile("life-engine.svg", body + f'<path d="M48.5,6 L48.5,1.2 M47.1,2.6 L48.5,1.2 L49.9,2.6" fill="none"/>',
         "Part of an engine: a turning shaft with pointed bumps (cams). The bump pointing up pushes its rod, a valve, open; springs push the valves back.")
    # 3 music box: a drum with pins lifting the teeth of a metal comb
    body = (f'<rect x="4" y="6" width="38" height="24" rx="3" fill="#c49a64"/>'
            f'<rect x="8" y="10" width="20" height="16" rx="8" fill="{SUN}"/>')
    for k in range(9):
        body += f'<circle cx="{11 + (k * 7) % 15}" cy="{12 + (k * 5) % 12}" r="0.8" fill="{INK}" stroke="none"/>'
    for k in range(6):
        body += f'<rect x="29" y="{10 + k * 2.6}" width="{10 - k}" height="1.7" fill="#c9ced4" stroke-width="0.4"/>'
    body += (f'<circle cx="62" cy="17" r="15" fill="#ffffff"/><circle cx="58" cy="22" r="9" fill="{SUN}"/>'
             f'<circle cx="58" cy="13" r="1.4" fill="{INK}"/><rect x="58" y="9.2" width="18" height="2.2" fill="#c9ced4" transform="rotate(-10 58 10)"/>'
             f'<text x="30" y="4.2" font-family="{FONT}" font-size="4.2" font-weight="800" fill="{PLUM}" stroke="none">ping!</text>')
    tile("life-musicbox.svg", body, "A music box. Close-up: a pin on the turning drum lifts a metal tooth, then lets it go: ping!")
    # 4 a pull-along pecking-bird toy: an egg cam on the back wheel's axle pushes a rod up under the bird's tail;
    #   the bird rocks on a peg, so its beak pecks down
    body = (f'<rect x="8" y="20" width="44" height="6" rx="1.5" fill="{WOOD}"/><circle cx="21" cy="28" r="4" fill="{LEAF}"/>'
            f'<circle cx="46" cy="28" r="4" fill="{LEAF}"/><path d="M52,23 L74,16" fill="none" stroke-width="0.8"/>'
            f'<path d="M30,20 L28,15 L32,15 Z" fill="{MIST}"/>'
            f'<path d="M21,24 L21,10.6" stroke="{INK}" stroke-width="1.1"/>'
            f'<g transform="rotate(14 30 14)"><ellipse cx="29" cy="11" rx="11" ry="5.5" fill="{CORAL}"/>'
            f'<circle cx="40" cy="7" r="4" fill="{CORAL}"/><path d="M43.5,7 l4,1 l-4,1.2 Z" fill="{SUN}"/>'
            f'<circle cx="41" cy="6" r="0.8" fill="{INK}" stroke="none"/></g>'
            + egg(21, 28, 0.5, -90) +
            f'<path d="M45,1.5 q2,1.5 1,3.5 M49,3 q1.5,1.5 0,3.2" fill="none" stroke="{MIST}"/>')
    tile("life-toy.svg", body, "A pull-along wooden bird toy: an egg-shaped cam on the back wheel's axle pushes a rod up under the bird's tail, so the bird tips forward and pecks.")


# page 12 activity (d12-3, HUMAN_DIRECTIVES 12, design/PAGE12_ROTATION.md week 3 = D "design your own"): draw your own
# cam round the shaft, under the bird's rod, and tick what it will do; the scene beside it is Signora Rosa's flat (the
# wind-up bird on the sill, its wheel window empty) with Pia pointing at the frame. Line art, text >= 11 pt.
def wait_icon(top):
    """fx3-16 (judge D r16, blocking): 'waits' and 'waits at the top' differ by shape: a small upright frame (how high
    the rod is) with a flat, filled bar at its bottom (waits low) or at its top (waits at the top)"""
    by = -4.6 if top else 3.0
    def draw(cx, cy, s, rot=0.0):
        k = s / 10.0
        return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({k:.4f})" stroke="{INK}" stroke-linejoin="round">'
                f'<rect x="-3.4" y="-5.4" width="6.8" height="10.8" rx="0.8" fill="#ffffff" stroke-width="0.6"/>'
                f'<rect x="-5.2" y="{by:.1f}" width="10.4" height="1.6" fill="{INK}" stroke-width="0.3"/></g>')
    return draw


def activity():
    import activities as A
    FX, FY = 36.0, 70.0            # the shaft in the drawing frame (frame 0..70 wide, 0..100 high)
    rod = (f'<rect x="{FX - 1.6:.2f}" y="15" width="3.2" height="{FY - 15 - 17:.2f}" fill="#ffffff" stroke="{INK}" '
           f'stroke-width="0.7"/><path d="M{FX - 4:.2f},{FY - 17:.2f} L{FX + 4:.2f},{FY - 17:.2f}" stroke="{INK}" '
           f'stroke-width="1.1" stroke-linecap="round"/>'
           f'<text x="{FX + 4:.2f}" y="24" font-family="{FONT}" font-size="3.9" font-weight="500" fill="{INK}">rod</text>')   # fx3-14b (judge R r14): Ink
    tmp_frame, tmp_scene = F("_act_frame.tmp.svg"), F("_act_scene.tmp.svg")
    A.design_frame(tmp_frame, starter=rod + A.shaft_starter(FX, FY, label_fill=INK), hint="Draw your cam round the shaft.", hint_fill=INK,
                   choices=[("goes up", "up"), ("waits", wait_icon(False)), ("waits at the top", wait_icon(True)), ("drops", "down")], ask="The bird's rod...",
                   after="Say it or write it:", w=132, h=112, lines=2, title="Design your own cam")
    # fx3-16 (judge C r16): the paper design is compared with the three printed cams
    t = open(tmp_frame, encoding="utf-8").read()
    lines = ["Which printed cam", "comes closest? Crank", "it and compare."]
    extra = "".join(A.t(132 - 58 + 3, 80 + i * 5.2, ln, A.TXT, 600) for i, ln in enumerate(lines))
    open(tmp_frame, "w", encoding="utf-8").write(t.replace("</svg>", extra + "</svg>", 1) if t.count("</svg>") == 1 else
                                                 t[:t.rindex("</svg>")] + extra + "</svg>")
    pg = ColourPage("Signora Rosa's flat: the wind-up bird on the windowsill, its wheel window empty. Pia points at the "
                    "drawing frame.", w=46, h=112)
    p = pg.panel(0)
    p.raw(f'<rect x="6" y="14" width="36" height="32" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
          f'<path d="M24,14 L24,46 M6,30 L42,30" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M3,12 Q8,30 4,50 M45,12 Q40,30 44,50" fill="none" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M30,20 q3,-3 6,0" fill="none" stroke="{INK}" stroke-width="0.5"/>'
          f'<rect x="2" y="46" width="44" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<path d="M34,46 L36,40 L42,40 L44,46 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M39,40 q-3,-6 -1,-9 M39,40 q2,-6 5,-7" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    p.raw(windup_bird(17, 46, 0.9, wheel=None))
    p.char("pia", "point", "r", x=19, base=111, h=64)
    p.caption("Rosa's flat")
    pg.save(tmp_scene)
    # one 182 mm figure (scene 46 mm + gap + frame 132 mm) at full size, so every label stays at 11 pt
    import re as _re

    def inner(path):
        t = open(path, encoding="utf-8").read()
        os.remove(path)
        t = _re.sub(r"<title>.*?</title>", "", t, flags=_re.S)
        return _re.sub(r"^<svg\b[^>]*>", "", t.strip())[:-len("</svg>")]
    title = ("Design your own cam. Left: Signora Rosa's flat, line art to colour: the wind-up bird on the windowsill, "
             "its wheel window empty, and Pia pointing at the frame. Right: a dotted drawing frame with the bird's rod "
             "coming down and the shaft below it: draw your cam round the shaft. Beside it: The bird's rod... goes up, "
             "waits (a flat bar at the bottom of a small frame), waits at the top (a flat bar at the top), drops (tick one or "
             "more), then say it or write it, and say which printed cam comes closest, crank it and compare.")
    open(F("activity.svg"), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 182 112" width="182mm" height="112mm" role="img" '
        f'aria-label="{title.replace(chr(39), "&#x27;")}"><title>{title}</title>'
        f'<svg x="0" y="0" width="46" height="112" viewBox="0 0 46 112">{inner(tmp_scene)}</svg>'
        f'<svg x="50" y="0" width="132" height="112" viewBox="0 0 132 112">{inner(tmp_frame)}</svg></svg>')


def whos_who():
    """page 2 (HUMAN_DIRECTIVES 12): one face + name + role for every character drawn in the comic story"""
    from comic import check_names
    from whoswho import whoswho
    cast = check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])
    whoswho(cast, F("whoswho.svg"))


# cover facts strip: icons from the asset library + short facts (11 pt)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-difficulty-1"], "easy"),
             (["icon-clock"], "45 min (6–8), 55 (9–12)"), (["icon-print-hours"], "print: about 2.2 h, 69 g"),
             (["arc-1"], "builds on the crank"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, t) in enumerate(cells):
        r, c = divmod(i, 3)
        x, y = 3 + c * 60, 2 + r * 11.5
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 9, y, 9)
        p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="3.9" '
              f'font-weight="600" fill="{INK}">{t}</text>')
    pg.save(F("facts.svg"))


facts()

kit()
tiles()
activity()
whos_who()
print("comic pages written")
tail_lint()

import alt_text  # noqa: E402
alt_text.apply(HERE)
