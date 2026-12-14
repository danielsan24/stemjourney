#!/usr/bin/env python3
"""MC-1 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md; pilot: MC-2).

20 panels: part 1 = panels 1-12 (booklet pages 3-5, before the instructions), part 2 = panels 13-20 (pages 9-10).
Also the cover picture, the congratulations/map panel, the home-kit strip, the facts strip, the everyday-life tiles
and the colouring page. Characters are <use>s of design/style/assets.svg (facing variants -l/-r, never mirrored:
Pia's hearing aid stays on her LEFT ear, judge D r8); the gear board is drawn from the CAD (make_comic_figs.py renders:
run make_figs.py, then make_comic_figs.py, then this).

Run: .venv/bin/python content/MC-1/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
ICON = lambda k: os.path.join(ROOT, "scratch", "MC-1", "fig_tmp", f"icon-{k}.svg")   # CAD part icons (make_figs.py)
WOOD = "#b98a55"
STEEL = "#c9ced4"


# ---------------------------------------------------------------- episode props (simple shapes, panel mm)
def gear_shape(cx, cy, r, n, fill, rot=0.0):
    """a flat cartoon gear: n teeth on radius r, a hub hole"""
    pts = []
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4) + math.radians(rot)
        rr = r + (r * 0.16 + 0.4 if (i % 4) in (1, 2) else 0.0)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.25:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def whisk(x, y, s=1.0, flag=False):
    """Grandma's hand whisk, side view: grip on top, a big gear (18 teeth) turned by a crank handle, meshing with a
    small gear (6 teeth: 3 to 1, like the 45 and 15 the child builds) that spins the two beaters.
    (x, y) = top of the grip; about 51 x s tall."""
    g = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke-linejoin="round">',
         f'<rect x="-2.5" y="0" width="5" height="10" rx="2" fill="{LEAF}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="-1" y="9" width="2" height="30" fill="{STEEL}" stroke="{INK}" stroke-width="0.5"/>',
         gear_shape(-6.5, 17, 7.0, 18, SUN),
         f'<path d="M-6.5,17 L-16,17 L-16,12" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>',
         f'<rect x="-18" y="7" width="4" height="6" rx="1.5" fill="{PLUM}" stroke="{INK}" stroke-width="0.6"/>',
         gear_shape(2.2, 25.1, 2.4, 6, CORAL),
         f'<path d="M-3.5,38 q-4,9 0,13 q4,-4 0,-13 M3.5,38 q-4,9 0,13 q4,-4 0,-13" fill="{STEEL}" stroke="{INK}" stroke-width="0.6"/>']
    if flag:
        g.append(f'<rect x="3.6" y="41" width="7" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    g.append("</g>")
    return "".join(g)


def windup_bird(x, y, s=1.0, wheel=None, nod=0.0):
    """Signora Rosa's wind-up bird (the same prop as MC-2's comic, where its wheel has slid off).
    (x, y) = centre of the base's bottom edge. wheel 'slid': the egg-shaped wheel has slid along its stick."""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">',
         f'<rect x="-12" y="-10" width="24" height="10" rx="2" fill="{WOOD}"/>',
         f'<ellipse cx="0" cy="-5" rx="5.6" ry="3.4" fill="#3b3040"/>']
    if wheel == "slid":
        o.append(f'<g transform="translate(-3.1,-4.6) scale(0.62)"><path d="M-3.4,0.4 C-3.4,-2 -1.6,-3 0.4,-3 C2.6,-3 3.8,-1.8 '
                 f'3.4,0 C3,2 0.6,2.4 -1,2.3 C-2.6,2.2 -3.4,1.6 -3.4,0.4 Z" fill="{SUN}" stroke-width="0.7"/></g>')
    o.append(f'<path d="M0.6,-10.5 L0.6,-3.2" stroke="{CORAL}" stroke-width="1.3" stroke-linecap="round"/>')
    o.append(f'<g transform="rotate({nod} 4 -14)">'
             f'<ellipse cx="0" cy="-18" rx="9" ry="6" fill="{PLUM}"/><circle cx="8" cy="-24" r="4" fill="{PLUM}"/>'
             f'<path d="M11.5,-24 l4,1 l-4,1.2 Z" fill="{SUN}"/><circle cx="9" cy="-25" r="0.8" fill="{INK}" stroke="none"/>'
             f'<path d="M-9,-20 l-6,-3" fill="none" stroke-width="1.2"/></g></g>')
    return "".join(o)


def zoom_circle(path, cx, cy, r, src_xy=None, fill="#ffffff", k=0.84):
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


def logbook_page(x, y, w=40, h=26, lines=()):
    o = [f'<g transform="translate({x},{y}) rotate(-4)">',
         f'<rect x="-2" y="-2" width="{w + 4}" height="{h + 4}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="3" y="{8 + i * 8}" font-family="{FONT}" font-size="5" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def machine(p, name, x, y, h):
    """the CAD-rendered gear board standing on the bench (x = centre, y = bench top under its feet)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    return p.img(F(name), x - w / 2, y - hh, h=h)


def turn_arrow(cx, cy, r, ccw=True, a0=200, a1=500, w=0.9, hs=2.4, halo=False):
    """a curved turning arrow (panel mm) round (cx, cy); halo: a white edge so it reads over the gears"""
    s = 1 if ccw else -1
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 30)), cy - s * r * math.sin(math.radians(a0 + (a1 - a0) * i / 30)))
           for i in range(31)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs, y2 + uy * hs)
    head = (f'M{tip[0]:.2f},{tip[1]:.2f} L{x2 - uy * hs * 0.6:.2f},{y2 + ux * hs * 0.6:.2f} '
            f'L{x2 + uy * hs * 0.6:.2f},{y2 - ux * hs * 0.6:.2f} Z')
    o = (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.0}" stroke-linecap="round"/>'
         f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>') if halo else ""
    return (o + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{INK}"/>')


def tooth_tag(x, y, n):
    """a small white tag with a tooth count (panel mm), 11 pt bold"""
    return (f'<rect x="{x - 5:.2f}" y="{y - 3.6:.2f}" width="10" height="5.6" rx="1.2" fill="#ffffff" stroke="{INK}" '
            f'stroke-width="0.5"/><text x="{x:.2f}" y="{y + 0.9:.2f}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="4.3" font-weight="800" fill="{INK}">{n}</text>')


# d12-2: where the whisk sits in Pia's hands (panel 1 and panel 19; top of the grip)
WX1, WY1 = 31, 80
WX19, WY19 = 70, 84


# ---------------------------------------------------------------- bubble tails (pre-review pr2)
# tools/comic.py ends a tail where the straight line bubble-centre -> mouth leaves the head, so a bubble above a head
# gets a tail that stops on the top of the hair. Here the tip is the point just outside the head outline (face circle,
# and Teo's hair circle) that is nearest to the mouth AND can be reached from the bubble centre without crossing the
# head: the tail meets the face beside the mouth whenever the bubble is placed to the side. Placement only; the shared
# tools/comic.py is unchanged.
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


def say(p, who, text, x, y, w=None, gap=0.8):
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
        return p.say(who, text, x, y, w=w)
    # a tip clearly above the mouth (on the side of the eyes or the hair) counts as 'too far' too
    TAILS.append((PAGE[0], who, text, best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0))
    if os.environ.get("TAIL_DEBUG"):
        print(f"    {who} bubble=({x},{y}) mouth=({mx:.1f},{my:.1f}) faces={[(round(a, 1), round(b, 1), round(r, 1)) for a, b, r in circles]} tip=({best[1]:.1f},{best[2]:.1f})")
    return p.say(who, text, x, y, w=w, tail_to=(best[1], best[2]))


# judge D r10 (fx2-10): every tail must END AT THE MOUTH, not on the top of the hair. The tip is the reachable point
# nearest the mouth (above); its distance to the mouth, in face radii, is recorded here and the script fails when a
# bubble sits so that its tail can only reach the top or back of the head (> TAIL_MAX face radii from the mouth).
# The fix is always placement: put the bubble beside the speaker's face, level with or below the eyes.
TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []    # the five comic pages, for the name lint (d12-2)


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


# ================================================================ PART 1 (pages 3-5)
# fx2-10 (judge D r10): every bubble sits BESIDE its speaker's face, level with the mouth or a little above it but far
# enough to the side, so its tail ends at the mouth (tail_lint below). In a two-speaker panel the first speaker's bubble
# is the higher one.
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
PAGE[0] = "p1"
p = pg.panel(0).bg("humroom", pan=0.3).alt("The Hum Room. Pia brings her grandma's old hand whisk and puts it on the bench. "
                                           "Inside it, a big gear meets a small one. Coil watches from the bench.")
p.char("pia", "build", "r", x=26, base=124, h=86)
p.raw(whisk(WX1, WY1, 0.62))          # d12-2 (polish D): the whisk is in Pia's hands
p.coil("idle", x=80, base=79, h=7, face="l")
p.caption("Pia brings her grandma's whisk. Coil the snail watches.")
say(p, "pia", "Grandma's riddle: how many spins for one turn?", x=66, y=56, w=40)

p = pg.panel(1).bg("burst").alt("Teo has whizzed the whisk's handle round before anyone has guessed; it is still spinning. He cheers.")
p.raw(whisk(68, 14, 1.3))
p.motion([(38, 22, 44, 19), (37, 30, 44, 29), (39, 38, 45, 40)], INK)
p.char("teo", "cheer", "r", x=24, base=130, h=82)
p.fx("WHIZZ!", 26, 30, size=9, rot=-8)
p.caption("Teo turns the handle fast.")
say(p, "teo", "Wheee! Look at it go!", x=63, y=97, w=36)

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.5).alt("Mira is surprised: the beaters spin too fast to count. "
                                                      "Close-up: Teo looks with the Looker; a big gear bites a small one.")
p.char("mira", "surprised", "r", x=27, base=150, h=108)
p.raw(f'<circle cx="67" cy="30" r="17" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
      + gear_shape(60, 26, 9.5, 18, SUN) + gear_shape(73.2, 36.0, 3.3, 6, CORAL))
p.char("teo", "look", "l", x=81, base=142, h=70)
say(p, "mira", "Too fast to count!", x=53, y=80, w=26)
say(p, "teo", "Mira, a big gear bites a small one!", x=47, y=112, w=36)

p = pg.panel(3).bg("humroom", pan=0.12).alt("Signora Ines asks how they could slow it down. Pia has an idea: big gears with marks.")
p.char("ines", "ask", "r", x=20, base=124, h=100)
p.char("pia", "cheer", "l", x=70, base=134, h=78)
p.caption("What do you think?")      # d12-2 (polish C): a beat for the reader
say(p, "ines", "How could we make it slow enough?", x=56, y=36, w=34)
say(p, "pia", "Big gears, Signora Ines! With marks to count!", x=37, y=96, w=40)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
PAGE[0] = "p5"
p = pg.panel(0).bg("humroom", pan=1.0).alt("Signora Ines stands by the humming printer: the gears are printed. "
                                           "Pia counts the parts: eight, just what they need.")
p.char("ines", "talk", "r", x=24, base=124, h=100)
p.char("pia", "stand", "r", x=52, base=124, h=78)
p.fx("hmmm", 72, 16, size=6, rot=-6, colour=MIST)
say(p, "ines", "Your gears are printed. Look at the teeth!", x=54, y=34, w=34)
say(p, "pia", "Eight parts. Just what we need!", x=76, y=78, w=22)

p = pg.panel(1).bg("bench").alt("Close-up on the workbench: the printed gears 45, 30 and 15 and the pins. Teo points and "
                                "wants to spin them straight away; Coil stares.")
p.img(ICON("g45"), 36, 40, h=30)
p.img(ICON("g30"), 64, 34, h=21)
p.img(ICON("g15"), 70, 62, h=12)
p.raw(tooth_tag(51, 74, "45") + tooth_tag(74.5, 59, "30") + tooth_tag(76, 78, "15"))   # d12-2 (polish D): the counts
p.coil("surprised", x=84, base=124, h=9, face="l")
p.char("teo", "point", "r", x=17, base=156, h=100)
p.caption("The numbers are the teeth.")
say(p, "teo", "Big 45, middle 30, small 15! Spin time!", x=55, y=112, w=40)

p = pg.panel(2).bg("humroom", pan=0.55).alt("Teo reaches to spin the gears straight away. Mira stops him: "
                                            "Signora Ines's rule is: guess first.")
p.char("teo", "cheer", "r", x=20, base=128, h=66)
p.motion([(8, 66, 12, 61), (31, 61, 35, 66)], INK)
p.char("mira", "point", "l", x=69, base=124, h=92)
say(p, "mira", "Wait, Teo! Signora Ines says: guess first!", x=31, y=48, w=40)

p = pg.panel(3).bg("humroom", pan=0.2).alt("Signora Ines asks the question. Mira, Pia and Teo think. Coil waits.")
p.char("ines", "ask", "r", x=15, base=124, h=94)
p.char("mira", "think", "l", x=40, base=126, h=64)
p.char("pia", "think", "l", x=59, base=126, h=59)
p.char("teo", "think", "l", x=77, base=126, h=54)
p.coil("wait", x=28, base=125, h=8)
say(p, "ines", "The big one turns once. The small one?", x=55, y=16, w=46)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9)
PAGE[0] = "p9"
p = pg.panel(0).bg("humroom", pan=0.62, zoom=1.6).alt("Teo draws his guess: both gears turning the same way, like bike wheels.")
p.char("teo", "write", "r", x=22, base=78, h=60)
say(p, "teo", "Same way round, like bike wheels!", x=62, y=19, w=44)

p = pg.panel(1).bg("humroom", pan=0.75, zoom=1.6).alt("Mira writes a secret number in her Logbook and adds a guess: a middle gear will make it faster.")
p.char("mira", "write", "l", x=68, base=78, h=68)
say(p, "mira", "My number's a secret. A middle gear: faster!", x=27, y=19, w=44)

p = pg.panel(2).bg("humroom", pan=0.1, zoom=1.6).alt("Pia's guess: the big gear has more teeth, so the small gear spins more times.")
p.char("pia", "think", "r", x=22, base=78, h=66)
say(p, "pia", "Big gear, more teeth. Small gear spins more!", x=62, y=19, w=40)

p = pg.panel(3).tint("#efe7f7").alt("Pia and Teo turn to you, the reader.")
p.char("pia", "point", "l", x=50, base=78, h=60)
p.char("teo", "cheer", "l", x=75, base=78, h=54)
say(p, "pia", "Your turn! Guess first, then build it!", x=21, y=17, w=36)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 9-10)
# page 9: panels 13-16 ----------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
PAGE[0] = "p13"
p = pg.panel(0).bg("humroom", pan=0.45).alt("The gear board on the bench. Teo has spun the knob very fast and let go: nobody can count.")
machine(p, "cad-dev-pair.svg", 36, 84, 34)
p.char("teo", "surprised", "l", x=72, base=126, h=74)    # d12-2 (polish D): he has let go; the caption says so
p.fx("WHIRR!", 44, 34, size=9)
p.motion([(14, 52, 20, 46), (18, 56, 25, 54), (50, 50, 56, 46)], INK)
p.caption("Teo spun the knob fast.")
say(p, "teo", "Wheee! How many was that?", x=33, y=97, w=32)

p = pg.panel(1).bg("humroom", pan=0.6).alt("Pia points at the small gear's white arrow (close-up, from the board on the bench). "
                                           "Mira says to check the zero first: both arrows on their triangles.")
p.char("pia", "point", "r", x=20, base=124, h=82)
p.char("mira", "point", "l", x=70, base=124, h=90)
machine(p, "cad-dev-pair.svg", 47, 62, 18)        # d12-2 (polish D): the zoom circle's source, with a leader
p.raw(zoom_circle(F("cad-g15-top.svg"), 77, 20, 10.5, src_xy=(51.5, 55.5)))
say(p, "pia", "Slowly! Watch the small arrow.", x=46, y=24, w=34)
say(p, "mira", "Zero first: both arrows on their triangles!", x=40, y=104, w=36)

p = pg.panel(2).bg("bench").alt("Both arrows on their triangles, Teo turns the knob slowly, once. The big gear turns one way; "
                                "the small gear turns the other way, one, two, three times. Pia explains: each big tooth "
                                "pushes one small tooth.")
machine(p, "cad-dev-pair.svg", 40, 86, 42)
# judge D r10: both turning arrows fully visible (Teo stands clear of the small gear): big gear one way, small gear the other
p.raw(turn_arrow(27.3, 57.7, 9.0, ccw=True, w=1.0, hs=3.0, halo=True) + turn_arrow(44.5, 66.0, 6.2, ccw=False, a0=150, a1=450, w=1.0, hs=3.0, halo=True))
p.char("teo", "cheer", "l", x=80, base=140, h=76)
p.char("pia", "talk", "r", x=14, base=150, h=66)
p.fx("1... 2... 3!", 30, 22, size=6.5, rot=-6, colour=PLUM)
say(p, "teo", "Three turns, the other way!", x=47, y=99, w=30)
say(p, "pia", "Each big tooth pushes one small tooth.", x=48, y=118, w=42)

p = pg.panel(3).bg("humroom", pan=0.3).alt("The middle 30 gear is in: a train of three gears. Mira is surprised: still 3. "
                                           "Pia: a middle gear only changes the way the small gear turns.")
machine(p, "cad-dev-train.svg", 56, 76, 29)
p.char("mira", "surprised", "r", x=18, base=126, h=80)
p.char("pia", "talk", "l", x=74, base=126, h=72)
say(p, "mira", "My middle gear... still 3!", x=40, y=88, w=30)
say(p, "pia", "A middle gear only changes the way!", x=45, y=110, w=38)
pg.save(F("comic-4.svg"))
STORY.append(pg)

# page 10: panels 17-20 ---------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
PAGE[0] = "p17"
p = pg.panel(0).bg("humroom", pan=0.25, zoom=1.3).alt("Mira starts to rub out her middle-gear guess. Signora Ines asks what it taught her.")
p.char("mira", "worry", "r", x=26, base=126, h=100)
p.char("ines", "ask", "l", x=72, base=128, h=104)
say(p, "mira", "Faster was wrong. I'll rub it out.", x=60, y=20, w=40)
say(p, "ines", "Wait. What did it teach you?", x=48, y=86, w=28)

p = pg.panel(1).bg("bench", zoom=1.0).alt("Mira's Logbook: guess faster, real still 3. She keeps both, and writes what it taught her.")
p.raw(logbook_page(42, 66, 42, 30, [("guess: faster", MIST), ("real: still 3", INK), ("keep both!", PLUM)]))
p.char("mira", "cheer", "r", x=20, base=134, h=92)
say(p, "mira", "Keeping both. A middle gear changes the way!", x=56, y=20, w=44)

p = pg.panel(2).bg("humroom", pan=0.85).alt("Back with Pia's grandma's whisk, in her hands, one hand on the handle. Your count said 3. Pia "
                                            "has counted its teeth, 18 and 6: that makes 3, like the 45 and 15. She turns it slowly, once "
                                            "(an arrow round the big gear), and Teo checks through his Looker: the small gear goes round three times.")
p.char("teo", "look", "r", x=18, base=126, h=74)
p.char("pia", "build", "l", x=74, base=126, h=76)
p.raw(whisk(WX19, WY19, 0.7) + turn_arrow(WX19 - 6.5 * 0.7, WY19 + 17 * 0.7, 7.0, ccw=True, a0=100, a1=330, w=0.9, hs=2.6, halo=True))
p.caption("Your count said 3. Now the whisk, slowly.")
say(p, "pia", "18 and 6. Like 45 and 15: 3!", x=50, y=50, w=32)
say(p, "teo", "One, two, three! Riddle solved!", x=46, y=104, w=24)

p = pg.panel(3).bg("lobby", pan=0.47).alt("Next time: in the lobby, Signora Rosa's wind-up bird sits still on its shelf. "
                                          "Teo wonders why it stopped nodding. Coil's antennae make a question mark.")
p.raw(windup_bird(68, 66.6, 1.25, wheel="slid"))
p.char("teo", "surprised", "r", x=22, base=126, h=80)
p.coil("question", x=86, base=123, h=12, face="l")       # d12-2 (polish D/E): Coil faces the bird
p.caption("Next time...")
say(p, "teo", "Why did Signora Rosa's bird stop nodding?", x=56, y=30, w=42)
pg.save(F("comic-5.svg"))
STORY.append(pg)

# ================================================================ cover, congratulations, kit, tiles, colouring
pg = ComicPage("Cover", h=168, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.05).alt("The Hum Room. On the workbench, the gear board with its big and small "
                                                       "gears and Grandma's whisk. Teo points, Pia cheers, Mira writes, Ines "
                                                       "watches, Coil sits on the bench.")
machine(p, "cad-dev-pair.svg", 92, 113, 50)
p.raw(whisk(128, 52, 0.92))
p.char("pia", "point", "r", x=24, base=176, h=112)     # judge D r10: arms down, her coral hearing aid shows
p.char("mira", "write", "r", x=62, base=178, h=114)
p.char("teo", "point", "l", x=136, base=178, h=98)
p.char("ines", "stand", "l", x=164, base=172, h=124)
p.coil("idle", x=112, base=113, h=12, face="l")
pg.save(F("cover.svg"))

PAGE[0] = "mapmark"
pg = ComicPage("Mark the map", h=38, rows=1, cols=1, first=0)     # fx2-10: 60 -> 50 mm so page 11 fits the new map lines
p = pg.panel(0).bg("mapwall", pan=1.0, zoom=1.75).alt("The big map on the Hum Room wall: circle 1 is marked; circle 2 shows two "
                                             "gears with opposite arrows and three ticks; Coil leaves a trail to circle 3. Teo points at circle 2.")
DY = -18
CIRC = [(118, 46 + DY, "1", True), (142, 30 + DY, "2", False), (166, 42 + DY, "3", False)]
p.raw(f'<g transform="translate(0,{DY})"><path d="M118,46 Q128,30 142,30" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-dasharray="1 2"/>'
      f'<path d="M142,30 Q156,30 166,42" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/></g>')
for cx, cy, num, done in CIRC:
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx - 9}" y="{cy - 7}" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">{num}</text>')
p.raw(f'<g transform="translate(0,{DY})"><circle cx="139.6" cy="30.5" r="3.4" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="145" cy="30.5" r="1.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>'
      + turn_arrow(139.6, 30.5, 5.0, ccw=True, a0=60, a1=170, w=0.5)
      + turn_arrow(145, 30.5, 3.2, ccw=False, a0=-80, a1=40, w=0.5)
      + "".join(f'<path d="M{x},35.4 L{x},37.4" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>' for x in (140.6, 142, 143.4))
      + "</g>")
p.coil("trail", x=156, base=40 + DY, h=8)
p.char("teo", "point", "r", x=60, base=52, h=46)
p.char("mira", "cheer", "r", x=26, base=52, h=48)
say(p, "teo", "Circle 2 is yours!", x=94, y=19)
pg.save(F("mapmark.svg"))


# home-kit strip (page 2). d12-2 (HUMAN_DIRECTIVES 12): nothing from home is Needed (the printed parts are enough: the
# gears' own arrows are the counting marks, no paper flag, no tape step); this strip shows only the Nice to have items.
def kit():
    items = [("prop-pencil", "pencil", ""), ("prop-tape", "tape", ""), ("prop-cup", "yoghurt pot", ""),
             ("markers", "markers", ""), ("prop-map", "big map", "")]
    sub = {}
    cw = lambda t: 0.56 * 4.0 * len(t)                       # label width estimate, mm
    ws = [max(cw(l1), cw(l2), 18.0) for _, l1, l2 in items]
    gap = (182.0 - sum(ws)) / len(ws)
    pg = ComicPage("Nice to have, from home", h=22.5, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff").alt("Nice to have, from home: a pencil to write, tape if the knob falls out, a yoghurt pot "
                                         "and cling film for the parts, markers or coloured pencils, and your big map (the A3 journey map)")
    x0 = gap / 2
    for (sid, l1, l2), w in zip(items, ws):
        x = x0 + w / 2; x0 += w + gap
        if sid == "markers":    # three markers, caps on, and a coloured pencil
            for k, col in enumerate((CORAL, LEAF, SKY)):
                mx = x - 7 + 4.6 * k
                p.raw(f'<rect x="{mx - 1.8}" y="5" width="3.6" height="10" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                      f'<rect x="{mx - 1.8}" y="1.5" width="3.6" height="4.6" rx="0.8" fill="{col}" stroke="{INK}" stroke-width="0.5"/>')
            p.raw(f'<path d="M{x + 7.2},15 l0,-10 l1.4,-3 l1.4,3 l0,10 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')
        else:
            p.prop(sid, x - 8, 0.5, 16)
        for j, ln in enumerate((l1, l2, sub.get(sid, ""))):
            if ln:
                p.raw(f'<text x="{x:.2f}" y="{20.6 + j * 4.5:.1f}" text-anchor="middle" font-family="{FONT}" font-size="4.0" '
                      f'font-weight="600" fill="{INK}">{ln}</text>')
    pg.save(F("kit.svg"))


# everyday-life tiles (page 12): simple original drawings, 80 x 34 mm each, no brands
def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    # 1 hand whisk, with a close-up of the big gear driving the small one
    tile("life-whisk.svg", whisk(20, 0.5, 0.64) +
         f'<circle cx="60" cy="17" r="15.5" fill="#ffffff"/>' + gear_shape(55, 17, 8.5, 18, SUN) + gear_shape(66.6, 17, 2.8, 6, CORAL)
         + turn_arrow(55, 17, 11.5, ccw=True, a0=110, a1=200, w=0.6) + turn_arrow(66.6, 17, 5.8, ccw=False, a0=20, a1=110, w=0.6),
         "A hand whisk: a big gear on the handle turns two small gears that spin the beaters.")
    # 2 bicycle: chain from the big pedal gear to the small back-wheel gear
    body = (f'<circle cx="16" cy="22" r="10" fill="none" stroke-width="1.2"/><circle cx="62" cy="22" r="10" fill="none" stroke-width="1.2"/>'
            f'<path d="M16,22 L30,10 L52,10 L62,22 M36,23 L30,10 M36,23 L52,10 M36,23 L62,22" fill="none" stroke="{SKY}" stroke-width="1.4"/>'
            f'<path d="M30,10 L28,6 L33,6 M52,10 L54,5 L58,5" fill="none" stroke-width="1"/>'
            + gear_shape(36, 23, 4.2, 14, SUN) + gear_shape(62, 22, 2.0, 8, CORAL) +
            f'<path d="M36,18.4 L62,19.6 M36,27.6 L62,24.4" fill="none" stroke="{MIST}" stroke-width="0.6" stroke-dasharray="0.8 0.5"/>'
            f'<path d="M36,23 L40,29 M38.5,29 L41.5,29" fill="none" stroke-width="0.9"/>')
    tile("life-bike.svg", body, "A bicycle: a chain joins the big gear at the pedals to a small gear on the back wheel.")
    # 3 clock (judge M r10, fx2-10): both hands turn the same way (clockwise), so the close-up is a three-gear train:
    # small -> middle -> big; the small and the big gear turn the same way (clockwise arrows), the middle one the other way
    body = (f'<circle cx="18" cy="17" r="15" fill="#ffffff" stroke-width="1"/>'
            + "".join(f'<path d="M{18 + 12.5 * math.cos(math.radians(a)):.2f},{17 + 12.5 * math.sin(math.radians(a)):.2f} '
                      f'L{18 + 14 * math.cos(math.radians(a)):.2f},{17 + 14 * math.sin(math.radians(a)):.2f}"/>' for a in range(0, 360, 30))
            + f'<path d="M18,17 L18,5.5" stroke-width="1.0"/><path d="M18,17 L25,20" stroke-width="1.6"/><circle cx="18" cy="17" r="1" fill="{INK}"/>'
            f'<circle cx="60" cy="17" r="15.5" fill="#ffffff"/>'
            + gear_shape(49.6, 19.4, 2.6, 8, CORAL) + gear_shape(55.6, 13.9, 4.6, 14, LEAF) + gear_shape(66.4, 19.8, 6.6, 20, SUN)
            + turn_arrow(49.6, 19.4, 4.6, ccw=False, a0=60, a1=215, w=0.6, hs=1.8)
            + turn_arrow(55.6, 13.9, 7.4, ccw=True, a0=35, a1=150, w=0.6, hs=1.8)
            + turn_arrow(66.4, 19.8, 8.6, ccw=False, a0=-45, a1=110, w=0.6, hs=1.8))
    tile("life-clock.svg", body, "A clock face, and a close-up of the gears inside: a small gear turns a middle gear, which turns a "
                                 "big gear. The small and the big gear turn the same way, like the clock's two hands.")
    # 4 salad spinner: a bowl with a handle on the lid; inside the lid, a big gear turns a small one
    body = (f'<path d="M4,12 L40,12 L36,31 L8,31 Z" fill="#dfeffa"/><path d="M8,12 L36,12 L33,29 L11,29 Z" fill="#ffffff" stroke-dasharray="1 0.8"/>'
            f'<rect x="2" y="8" width="40" height="4.4" rx="2" fill="{LEAF}"/><path d="M22,8 L22,4 L32,4" fill="none" stroke-width="1.2"/>'
            f'<rect x="30" y="1" width="3.2" height="5" rx="1.2" fill="{PLUM}"/>'
            f'<path d="M14,22 q4,-3 8,0 q4,3 8,0" fill="none" stroke="{LEAF}" stroke-width="0.9"/>'
            f'<circle cx="62" cy="17" r="15.5" fill="#ffffff"/>' + gear_shape(57, 17, 8.0, 24, SUN) + gear_shape(68.2, 17, 2.6, 8, CORAL)
            + turn_arrow(57, 17, 11.2, ccw=True, a0=110, a1=210, w=0.6)
            + turn_arrow(68.2, 17, 5.6, ccw=False, a0=10, a1=150, w=0.6))
    tile("life-spinner.svg", body, "A salad spinner: turning the handle on the lid turns gears that spin the basket fast.")


# page 12 activity (d12-2, HUMAN_DIRECTIVES 12; design/PAGE12_ROTATION.md week 2 = M, maze, theme "gears"): at the
# lobby clock wall, Teo stands at the start with the crank; the child follows the gear chain to the clock. Only
# gears that touch pass the turn on: a wall between two gears stops it. Built with tools/activities.py (maze), the
# scene as line art (activities.scene_markup); answer key small and upside down (the maze's own key).
def activity():
    import re as _re
    import activities as A
    H, MX, MW, COLS, ROWS, ICON_S, SR, ER = 92.0, 28.0, 128.0, 9, 7, 12.0, 4, 2
    seeds = sorted((len(A.maze_grid(COLS, ROWS, sd, (0, SR), (COLS - 1, ER))[1]), sd) for sd in range(1, 60))
    seed = max(q for q in seeds if q[0] <= 36)[1]           # a path that wanders, not too long for a 6-year-old
    tmp = os.path.join(ROOT, "scratch", "MC-1", "fig_tmp", "maze-core.svg")
    A.maze(tmp, cols=COLS, rows=ROWS, seed=seed, w=MW, h=H, theme="gears", start_icon="crank", end_icon=None,
           start_label="Crank", end_label=" ", start_row=SR, end_row=ER, icon_size=ICON_S)
    side = ICON_S + 8
    cell = min((MW - 2 * side - 2) / COLS, (H - 4) / ROWS)
    gw, gh = COLS * cell, ROWS * cell
    x0, y0 = (MW - gw) / 2, (H - gh) / 2
    ex, ey = MX + x0 + gw, y0 + (ER + 0.5) * cell
    cx, cr = (ex + 182.0) / 2 + 1.0, 13.0                   # the lobby clock, right of the exit

    def scene(p):
        # the lobby wall: skirting and floor line, the post boxes above Teo (as in the lobby background)
        p.raw(f'<path d="M0,{H - 7:.2f} L{MX + 6:.2f},{H - 7:.2f} M0,{H - 9:.2f} L{MX + 6:.2f},{H - 9:.2f} M{MX + MW + 2:.2f},{H - 7:.2f} L182,{H - 7:.2f} M{MX + MW + 2:.2f},{H - 9:.2f} L182,{H - 9:.2f}" '
              f'stroke="{INK}" stroke-width="0.5" fill="none"/>'
              + "".join(f'<rect x="{3 + 8.4 * (k % 3):.2f}" y="{5 + 6.4 * (k // 3):.2f}" width="7.4" height="5.4" rx="0.8" fill="#ffffff" '
                        f'stroke="{INK}" stroke-width="0.5"/><path d="M{4.6 + 8.4 * (k % 3):.2f},{6.8 + 6.4 * (k // 3):.2f} l4,0" '
                        f'stroke="{INK}" stroke-width="0.4"/>' for k in range(6)))
        p.char("teo", "point", "r", x=14, base=H - 2, h=56)
        # the lobby clock on the wall: face, 12 hour marks, two hands, and the exit gear chain leading into it
        o = [f'<circle cx="{cx:.2f}" cy="{ey:.2f}" r="{cr + 1.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.9"/>',
             f'<circle cx="{cx:.2f}" cy="{ey:.2f}" r="{cr:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
        for k in range(12):
            an = math.radians(k * 30)
            o.append(f'<path d="M{cx + (cr - 2.2) * math.sin(an):.2f},{ey - (cr - 2.2) * math.cos(an):.2f} '
                     f'L{cx + (cr - 0.6) * math.sin(an):.2f},{ey - (cr - 0.6) * math.cos(an):.2f}" stroke="{INK}" stroke-width="0.6"/>')
        o.append(f'<path d="M{cx:.2f},{ey:.2f} L{cx:.2f},{ey - cr + 3:.2f}" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>'
                 f'<path d="M{cx:.2f},{ey:.2f} L{cx + 6:.2f},{ey + 3.4:.2f}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
                 f'<circle cx="{cx:.2f}" cy="{ey:.2f}" r="1" fill="{INK}"/>'
                 f'<path d="M{ex + 1:.2f},{ey:.2f} L{cx - cr - 2.4:.2f},{ey:.2f} m-1.8,-1.8 l1.8,1.8 l-1.8,1.8" fill="none" '
                 f'stroke="{INK}" stroke-width="0.7" stroke-linecap="round"/>'
                 f'<path d="M{cx - 5:.2f},{ey - cr - 1.2:.2f} L{cx:.2f},{ey - cr - 6:.2f} L{cx + 5:.2f},{ey - cr - 1.2:.2f}" '
                 f'fill="none" stroke="{INK}" stroke-width="0.6"/><circle cx="{cx:.2f}" cy="{ey - cr - 6.4:.2f}" r="1" fill="{INK}"/>')
        p.raw("".join(o))
        p.coil("question", x=cx + 9, base=H - 8.6, h=9, face="l")

    defs, body, _ = A.scene_markup(scene, F("activity.svg"), 182.0, H, "mz")
    m = open(tmp, encoding="utf-8").read()
    mdefs = _re.search(r"<defs>(.*?)</defs>", m, _re.S).group(1)
    mbody = m[m.index("</defs>") + 7:m.rindex("</svg>")]
    lab = (f'<text x="{cx:.2f}" y="{ey + cr + 6.2:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.9" '
           f'font-weight="700" fill="{INK}">Clock</text>')
    A._write(F("activity.svg"), 182.0, H,
             "Maze in the lobby: Teo stands at the start with the crank. Follow the gear chain from the crank to the lobby "
             "clock: gears pass the turn on only where they touch; a wall between two gears stops the turn. The answer is "
             "printed small and upside down in the corner.",
             body + f'<g transform="translate({MX:.2f},0)">{mbody}</g>' + lab, A._merge_defs(defs, mdefs))


# cover facts strip: icons from the asset library + short facts (11 pt)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-difficulty-1"], "easy"),
             (["icon-clock"], "6–8: 40 · 9–12: 50 min"), (["icon-print-hours"], "print: about 2.2 h, 67 g"),
             (["arc-1"], "builds on adventure 1"), (["icon-warning"], "grown-up: page 2 first")]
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


tail_lint()
# d12-2 (HUMAN_DIRECTIVES 12): every drawn character is named in a bubble or caption by page 4; who's who strip, page 2
from whoswho import whoswho  # noqa: E402
CAST = check_names([(3, STORY[0]), (4, STORY[1]), (5, STORY[2]), (9, STORY[3]), (10, STORY[4])])
whoswho(CAST, F("whoswho.svg"))
facts()
kit()
tiles()
activity()
print("comic pages written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
