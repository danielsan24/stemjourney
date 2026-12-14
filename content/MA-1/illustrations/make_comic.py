#!/usr/bin/env python3
"""MA-1 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

20 panels: part 1 = panels 1-12 (booklet pages 3-5, before the instructions), part 2 = panels 13-20 (pages 9-10).
Also the cover picture, the congratulations/map panel, the facts and home-kit strips, the everyday-life tiles and the
page-12 activity. Characters are <use>s of design/style/assets.svg (facing variants -l/-r, never mirrored); the rollers,
the gate and the pencil wheel are drawn from the CAD (run make_figs.py, then make_comic_figs.py, then this).

Run: .venv/bin/python content/MA-1/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD = "#b98a55"
PUSH_X, PUSH_BASE = 1.0, 116.5   # d12-4: Pia's point-r hand meets the CAD forearm in panel 13 (tuned by eye)
BENCH13 = 62.0   # bench top in a humroom panel at zoom 1.3 (checked by eye)


# ---------------------------------------------------------------- episode props (simple shapes, panel mm)
def reuleaux(cx, cy, r, rot=0.0, fill=SUN, sw=0.7, hub=True):
    """rounded triangle (Reuleaux), centre (cx, cy), centre-to-corner r"""
    a = r * math.sqrt(3)
    V = [(cx + r * math.cos(math.radians(rot - 90 + 120 * k)), cy + r * math.sin(math.radians(rot - 90 + 120 * k))) for k in range(3)]
    d = f"M{V[0][0]:.2f},{V[0][1]:.2f} " + " ".join(f"A{a:.2f},{a:.2f} 0 0 1 {V[k][0]:.2f},{V[k][1]:.2f}" for k in (1, 2, 0)) + " Z"
    s = f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if hub:
        s += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.22:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="{sw * 0.8}"/>'
    return s


def wheel(cx, cy, r, fill=MIST):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.3:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def trolley(x, y, s=1.0, flip=False, note=False):
    """the delivery trolley: a box on a frame, one round wheel and one lumpy rounded-triangle wheel.
    (x, y) = top-left of the drawing (40 x 38 units at s = 1); flip puts the handle on the left."""
    sx = -s if flip else s
    tx = x + (40 * s if flip else 0)
    o = (f'<g transform="translate({tx:.2f},{y:.2f}) scale({sx},{s})" stroke-linejoin="round">'
         f'<rect x="0" y="4" width="30" height="20" rx="1.5" fill="{WOOD}" stroke="{INK}" stroke-width="0.7"/>'
         f'<path d="M3,10 h24 M3,16 h24" stroke="#8a6438" stroke-width="0.6"/>'
         f'<path d="M30,24 L36,-6 L40,-6" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-linecap="round"/>'
         f'<rect x="-1" y="24" width="33" height="2.4" fill="{MIST}" stroke="{INK}" stroke-width="0.5"/>'
         + wheel(6, 31, 5.5) + reuleaux(26, 31.5, 6.4, rot=20, fill=MIST))
    if note:
        o += f'<rect x="3" y="6" width="24" height="15" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    o += "</g>"
    if note:   # the note's words, drawn unmirrored
        nx = x + (40 * s - 15 * s if flip else 15 * s)
        o += (f'<text x="{nx:.2f}" y="{y + 12.6 * s:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.3" '
              f'font-weight="800" fill="{INK}"><tspan x="{nx:.2f}">GOOD ROLLER,</tspan>'
              f'<tspan x="{nx:.2f}" dy="4.8">BAD WHEEL</tspan></text>')
    return o


def bus_book(x, y, w=34, h=8):
    """Ines's heavy book of bus notes, lying flat (x, y = bottom-left)"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="1" fill="{SKY}" stroke="{INK}" stroke-width="0.7"/>'
            f'<path d="M{x + 2},{y - h + 2} h{w - 4}" stroke="#ffffff" stroke-width="0.5"/>'
            f'<text x="{x + w / 2}" y="{y - 2.2}" text-anchor="middle" font-family="{FONT}" font-size="4.3" font-weight="800" '
            f'fill="#ffffff">NOTES</text>')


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


def logbook_page(x, y, w=40, h=26, lines=()):
    o = [f'<g transform="translate({x},{y}) rotate(-4)">',
         f'<rect x="-2" y="-2" width="{w + 4}" height="{h + 4}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="3" y="{8 + i * 8}" font-family="{FONT}" font-size="4.6" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def machine(p, name, x, y, h):
    """a CAD render standing on the bench (x = centre, y = bench top under it)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    return p.img(F(name), x - w / 2, y - hh, h=h)


def img_at_marker(p, name, mark, px, py, h):
    """fx4-11: place a CAD render (height h) so that its invisible marker circle id=mark lands on panel point (px, py)"""
    import re as _re
    t = open(F(name)).read()
    vb = [float(v) for v in _re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    m = _re.search(r'<circle id="%s" cx="([-\d.]+)" cy="([-\d.]+)"' % mark, t)
    k = h / vb[3]
    x0 = px - (float(m.group(1)) - vb[0]) * k
    y0 = py - (float(m.group(2)) - vb[1]) * k
    return p.img(F(name), x0, y0, h=h), (x0, y0)


def pia_holding(p, ground, h, wheel_h):
    """Pia (pia-point-l) holding the pencil wheel by the pencil end.
    fx4-13 (judge D r13): the wheel stands on the bench: its near contact point (marker 'ground' in wheel-hold.svg,
    on the paper strip) is put at the panel point `ground`; Pia is then placed so that her hand meets the pencil end.
    Her round hand becomes a two-fingertip pinch (a small palm and two fingertips either side of the pencil, in her
    own skin and outline), as steps 7 and 11 instruct, instead of a fist round the pencil."""
    import re as _re
    from comic import symbols
    t = open(F("wheel-hold.svg")).read()
    vb = [float(v) for v in _re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    mk = {n: (float(a), float(b)) for n, a, b in _re.findall(r'<circle id="(tips|tipdir|ground)" cx="([-\d.]+)" cy="([-\d.]+)"', t)}
    kw = wheel_h / vb[3]
    hx = ground[0] + (mk["tips"][0] - mk["ground"][0]) * kw     # where the pencil end lands in the panel
    hy = ground[1] + (mk["tips"][1] - mk["ground"][1]) * kw
    k = h / 200.0
    p.char("pia", "point", "l", x=hx - 47 * k + 100 * k, base=hy - 102 * k + 190 * k, h=h)   # registers her for the lints
    _, sid, left, top, w, hh = p.layers.pop()
    dx, dy = mk["tipdir"][0] - mk["tips"][0], mk["tipdir"][1] - mk["tips"][1]
    L = math.hypot(dx, dy)
    dx, dy = dx / L, dy / L
    nx, ny = -dy, dx
    img_at_marker(p, "wheel-hold.svg", "ground", ground[0], ground[1], wheel_h)
    body = _re.sub(r'^<symbol[^>]*>|</symbol>$', "", symbols()[sid])
    for col, sw in (("#1f2328", "8"), ("#f3d2b3", "3.6")):      # no pointing finger
        old = f'<path d="M47,102 L38,102" fill="none" stroke="{col}" stroke-width="{sw}"/>'
        assert old in body
        body = body.replace(old, "")
    hand = '<circle cx="47" cy="102" r="5.6" fill="#f3d2b3" stroke="#1f2328" stroke-width="2.2"/>'
    assert hand in body
    tips = "".join(f'<circle cx="{47 + 6.2 * dx + sg * 4.4 * nx:.2f}" cy="{102 + 6.2 * dy + sg * 4.4 * ny:.2f}" r="3.0" '
                   f'fill="#f3d2b3" stroke="#1f2328" stroke-width="2.0"/>' for sg in (1, -1))
    body = body.replace(hand, '<circle cx="47" cy="102" r="4.6" fill="#f3d2b3" stroke="#1f2328" stroke-width="2.2"/>' + tips)
    p.raw(f'<g transform="translate({left:.2f},{top:.2f}) scale({k:.4f})">{body}</g>')


def scrap_bin(x, y, w=30, h=22):
    """the Hum Room scrap bin (x, y = bottom-left) with three rounded-triangle prints sticking out"""
    o = ""
    for k in range(3):   # the real roller, end-on (CAD render), tipped at different angles
        m, w_, h_ = nest_svg(F("cad-tri-end.svg"), 0, 0, h=13)
        cx, cy = x + 7 + 8 * k, y - h - 6 + (k % 2) * 2.5
        o += f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({25 * k - 20}) translate({-w_ / 2:.2f},{-h_ / 2:.2f})">{m}</g>'
    o += (f'<path d="M{x},{y - h} h{w} l-2,{h} h{-(w - 4)} Z" fill="#9aa5b1" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
          f'<path d="M{x + 4},{y - h + 5} h{w - 8}" stroke="{INK}" stroke-width="0.4"/>'
          f'<text x="{x + w / 2}" y="{y - 6}" text-anchor="middle" font-family="{FONT}" font-size="4.3" font-weight="800" fill="#ffffff">SCRAPS</text>')
    return o


# ---------------------------------------------------------------- bubble tails (d12-4: copied from MC-2, fx3-0)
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


PAGES = []   # d12-4: (booklet page, ComicPage) for the name lint and the who's who strip
# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("lobby", pan=0.18).alt("The lobby. The delivery trolley rolls in with one lumpy wheel: bump, bump, bump. Teo turns, surprised.")
p.raw(trolley(48, 82, 1.0))
p.char("teo", "surprised", "r", x=18, base=124, h=72)
p.coil("question", x=80, base=124, h=8, face="l")
p.fx("bump!", 58, 70, size=7, rot=-10)
p.fx("bump!", 74, 58, size=7, rot=8)
p.caption("The lobby on Spindle Street. Teo hears the delivery trolley.")
say(p, "teo", "What's that noise?", x=43, y=86, w=28)   # beside his face: the tail meets his mouth, not his hair

p = pg.panel(1).bg("lobby", pan=0.6, zoom=2.0).alt("Close-up: Teo looks at the trolley's wheels with the Looker. One wheel is round; the other is a lumpy rounded triangle.")
p.raw(trolley(-2, 12, 2.3, flip=True))
p.char("teo", "look", "l", x=70, base=160, h=124)
say(p, "teo", "That wheel isn't round!", x=22, y=112)

p = pg.panel(2).bg("humroom", pan=0.72).alt("Down in the Hum Room, Teo finds three more rounded triangles in the scrap bin.")
p.raw(scrap_bin(10, 120))
p.char("teo", "point", "l", x=70, base=124, h=74)
p.coil("idle", x=44, base=124, h=7)
p.caption("Down in the Hum Room. Coil the snail watches.")
say(p, "teo", "Three more wheels! They are not round. Useless!", x=33, y=73, w=44)

p = pg.panel(3).bg("humroom", pan=0.3).alt("Signora Ines stands by her heavy book of bus notes on the workbench. She asks a question.")
p.raw(bus_book(50, 77, 36, 10))
p.char("ines", "ask", "r", x=20, base=124, h=100)
p.caption("Signora Ines looks after the Hum Room.")
say(p, "ines", "My heavy book must go along the bench.", x=60, y=34, w=48)
say(p, "ines", "It's too heavy to lift. Can you help?", x=60, y=55, w=44)
pg.save(F("comic-1.svg"))
PAGES.append((3, pg))

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.55).alt("Pia holds up a rounded triangle with a big idea. Mira is not sure.")
p.raw("".join(reuleaux(38 + 7.5 * k, 73.5, 3.6, rot=20 * k, fill=SUN) for k in range(3)))
p.char("pia", "cheer", "r", x=19, base=124, h=84)
p.char("mira", "think", "l", x=77, base=124, h=88)
say(p, "pia", "Mira, what if we roll it on these?", x=47.5, y=56, w=26)   # beside the faces, Pia's first (higher)
say(p, "mira", "Rollers, Pia? They are not round!", x=46, y=91, w=30)

p = pg.panel(1).bg("bench").alt("Close-up on the workbench: three triangle rollers, three round rollers and the width gate. Signora Ines talks.")
for k in range(3):
    p.img(F("cad-tri-end.svg"), 40 + 15 * k, 66, h=13)
    p.img(F("cad-round-end.svg"), 40 + 15 * k, 82, h=13)
p.img(F("cad-gate-top.svg"), 44, 98, h=16)
p.coil("surprised", x=78, base=125, h=9, face="l")
p.char("ines", "talk", "r", x=16, base=162, h=110)
p.caption("A width gate checks how wide a roller is.")
say(p, "ines", "I printed round ones too, and a gate.", x=56, y=38, w=46)

p = pg.panel(2).bg("humroom", pan=0.9).alt("Teo grabs the rollers to push the book straight away. Mira stops him.")
p.char("teo", "cheer", "r", x=19, base=106, h=74)   # Teo jumps with excitement (feet off the floor)
p.motion([(10, 112, 16, 112), (22, 112, 28, 112), (14, 116, 24, 116)], INK)
p.char("mira", "point", "l", x=76, base=124, h=88)
say(p, "teo", "Let's try the rollers now!", x=46, y=56, w=28)   # bubbles beside the faces, Teo's first (higher)
say(p, "mira", "Wait, Teo! Guess first!", x=46, y=80, w=28)

p = pg.panel(3).bg("humroom", pan=0.12).alt("Signora Ines asks. Mira, Pia and Teo think. Coil waits.")
p.char("ines", "ask", "r", x=15, base=124, h=94)
p.char("mira", "think", "l", x=40, base=126, h=64)
p.char("pia", "think", "l", x=59, base=126, h=59)
p.char("teo", "think", "l", x=77, base=126, h=54)
p.coil("wait", x=28, base=125, h=8)
say(p, "ines", "What do you think will happen?", x=52, y=50, w=40)
pg.save(F("comic-2.svg"))
PAGES.append((4, pg))

# page 5: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9)
p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.6).alt("Mira writes her guess in her Logbook: bumpy.")
p.char("mira", "write", "r", x=22, base=78, h=68)
say(p, "mira", "Bumpy! Up and down, bump-bump.", x=62, y=19, w=40)   # fx4-10 (C/G r10): no number, so the 9-12 mm guess below is not anchored

p = pg.panel(1).bg("humroom", pan=0.1, zoom=1.6).alt("Pia guesses smooth, because the rollers look the same size.")
p.char("pia", "think", "l", x=66, base=78, h=66)
say(p, "pia", "Smooth! They all look the same size.", x=27, y=19, w=42)

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.6).alt("Teo draws his guess: a boat bobbing up and down.")
p.char("teo", "write", "r", x=22, base=78, h=60)
p.raw(f'<g transform="translate(0,-14)"><rect x="44" y="30" width="38" height="30" fill="#ffffff" stroke="{INK}" stroke-width="0.6" transform="rotate(4 63 45)"/>'
      f'<path d="M74,36 v14 M72,38 l2,-2.4 l2,2.4 M72,48 l2,2.4 l2,-2.4" fill="none" stroke="{SKY}" stroke-width="0.9"/>'
      f'<path d="M56,44 h12 l-2,4 h-8 Z M62,44 v-8 l5,6 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/></g>')
say(p, "teo", "Up and down, like a boat!", x=58, y=56, w=40)

p = pg.panel(3).tint("#efe7f7").alt("Pia and Mira turn to you, the reader.")
p.char("pia", "point", "l", x=50, base=78, h=60)
p.char("mira", "cheer", "l", x=74, base=78, h=66)
say(p, "pia", "Your turn! Guess first, then build it!", x=22, y=33, w=38)
pg.save(F("comic-3.svg"))
PAGES.append((5, pg))

# ================================================================ PART 2 (pages 9-10)
# page 9: panels 13-16 ----------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("bench").alt("Ride 2 on the workbench: Pia reaches in from the left; her flat hand pushes the brown cardboard by its back edge, and it rides flat on the three triangle rollers standing on the bench. Teo cheers: not a boat after all.")
# fx4-11 (judge D r11): ground line under the rollers, the cardboard on top, a child's flat hand pushing (from the left edge)
# d12-4 (D r12, non-blocking): the pushing arm has an owner: Pia, at the left edge, reaches in; her own arm runs
# into the CAD forearm (drawn after her, so it covers her round hand), and Teo cheers on the right
p.char("pia", "point", "r", x=PUSH_X, base=PUSH_BASE, h=72)
_w, _h = nest_svg(F("cad-ride-push.svg"), 0, 0, w=71)[1:]
p.img(F("cad-ride-push.svg"), 17, 106 - _h, w=71)
p.motion([(64, 78, 74, 78), (66, 74, 78, 74)], INK)
p.char("teo", "cheer", "l", x=76, base=147, h=62)
p.fx("whoosh!", 60, 60, size=7, rot=-6, colour=PLUM)
p.caption("Ride 2: the triangle rollers.")
say(p, "teo", "Not a boat! It rides flat!", x=34, y=117, w=44)   # fx4-10 (E r10): closes his boat guess

p = pg.panel(1).bg("humroom", pan=0.25, zoom=1.3).alt("Mira looks at 'bumpy' in her Logbook: her guess was wrong. Signora Ines asks a question.")
p.char("mira", "worry", "r", x=20, base=126, h=86)
p.char("ines", "ask", "l", x=77, base=128, h=92)
say(p, "mira", "Not bumpy! My guess was wrong.", x=49, y=52, w=28)   # beside the faces, Mira's first (higher)
say(p, "ines", "Wait! Now try it as a wheel.", x=47, y=80, w=26)

p = pg.panel(2).bg("bench").alt("Pia has pushed a pencil through a triangle roller to make a wheel. The wheel stands on a paper strip on the bench; Pia holds the pencil's end in two fingertips and rolls it along: bump, bump at the bench!")
# d12-4 (judge D r12): no pasted fingertip shapes. Pia's own hand (her round hand from pia-point-l, at character
# scale) closes round the pencil end, and her pointing finger lies along the pencil towards the wheel
# fx4-13 (judge D r13): the wheel stands on the paper strip on the bench, a motion line behind it and the bump marks
# at the contact point; Pia holds the pencil end in two fingertips (steps 7 and 11)
G9 = (30.0, 104.0)
pia_holding(p, ground=G9, h=86, wheel_h=44)
p.motion([(G9[0] - 24, G9[1] - 9, G9[0] - 15, G9[1] - 9), (G9[0] - 26, G9[1] - 5, G9[0] - 14, G9[1] - 5)], INK)
p.fx("bump!", G9[0] - 12, G9[1] + 13, size=7, rot=-8)
p.fx("bump!", G9[0] - 14, G9[1] - 33, size=7, rot=-6)
say(p, "pia", "A wheel for the trolley! Oh... bumpy!", x=30, y=46, w=44)   # beside her face

p = pg.panel(3).bg("bench", zoom=1.1).alt("Teo rolls the pencil wheel along an upright card. The pencil tip draws a wave.")
p.img(F("trace-tri.svg"), 26, 62, w=62)
p.char("teo", "point", "r", x=14, base=140, h=80)
p.coil("question", x=80, base=124, h=8, face="l")
say(p, "teo", "The pencil draws where the middle goes!", x=53, y=97, w=44)
pg.save(F("comic-4.svg"))
PAGES.append((9, pg))

# page 10: panels 17-20 ---------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("bench").alt("Mira's Logbook: roller smooth, wheel bumpy, keep both. She keeps her guess.")
p.raw(logbook_page(44, 72, 40, 30, [("roller: smooth", INK), ("wheel: bumpy!", INK), ("keep both!", PLUM)]))
p.char("mira", "cheer", "r", x=20, base=134, h=92)
say(p, "mira", "Wrong for the roller. Right for the wheel!", x=60, y=50, w=44)

p = pg.panel(1).bg("humroom", pan=0.1, zoom=1.3).alt("Ines's book rides flat along the bench on the three triangle rollers. Teo says the corners are further from the middle; Pia says they are the same width every way.")
machine(p, "cad-ride-book.svg", 47, BENCH13, 15)   # fx4-11 (judge D r11): bubbles above, clear of the book, rollers and bench
p.char("teo", "point", "r", x=13, base=136, h=64)
p.char("pia", "talk", "l", x=79, base=136, h=66)
p.caption("Ines's book rides flat along the bench.")
say(p, "teo", "The corners are further from the middle!", x=44, y=80, w=40)   # d12-4: restated, no back-reference
say(p, "pia", "Same width every way, like I said!", x=48, y=108, w=36)

p = pg.panel(2).bg("lobby", pan=0.3).alt("Back in the lobby, the children have taped a note to the trolley: good roller, bad wheel. Mira reads it out.")
p.raw(trolley(36, 66, 1.5, note=True))
p.char("mira", "talk", "r", x=18, base=124, h=86)
p.coil("idle", x=80, base=124, h=7, face="l")
p.caption("Back in the lobby.")
say(p, "mira", "Good roller, bad wheel! Fit a round one!", x=53, y=50, w=46)

p = pg.panel(3).bg("street", pan=0.5).alt("Next time: in the courtyard, a basket of washing goes up to a balcony on a rope over a little wheel. Coil rides in the basket. Mira wonders how.")
p.raw(f'<rect x="40" y="16" width="49" height="12" fill="#e6dccb" stroke="{INK}" stroke-width="0.6"/>'
      + "".join(f'<path d="M{43 + 6 * k},16 v12" stroke="{MIST}" stroke-width="0.8"/>' for k in range(8))
      + f'<path d="M56,28 v4" stroke="{INK}" stroke-width="0.8"/>' + wheel(56, 36, 4.2)
      + f'<path d="M51.8,36 V66 M60.2,36 V110" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M41,66 h22 l-3,10 h-16 Z" fill="#c8a165" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
      f'<path d="M44,70 h16 M45,73 h14" stroke="#8a6438" stroke-width="0.5"/>')
p.coil("surprised", x=52, base=67, h=8)
p.char("mira", "surprised", "r", x=20, base=126, h=78)
p.caption("Next time, in the courtyard...")
say(p, "mira", "How can a little wheel help?", x=64, y=98, w=36)
pg.save(F("comic-5.svg"))
PAGES.append((10, pg))

# ================================================================ cover, congratulations, kit, tiles, page-12 activity
pg = ComicPage("Cover", h=168, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.05).alt("The Hum Room. On the workbench, Ines's book rides on three triangle rollers. Pia pushes, Mira writes, Teo points, Ines watches, Coil waits.")
machine(p, "cad-ride-book.svg", 98, 113, 25)
p.char("pia", "cheer", "r", x=18, base=176, h=112)
p.char("mira", "write", "r", x=60, base=178, h=110)   # fx4-11 (D r11): clear of Pia's hearing aid
p.char("teo", "point", "l", x=143, base=178, h=96)
p.char("ines", "stand", "l", x=165, base=172, h=124)   # fx4-10 (D r10): Ines fully inside the frame
p.coil("idle", x=116, base=89.5, h=10, face="l")
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=52, rows=1, cols=1, first=0)   # fx4-13: 52 high (was 60) so page 11 fits
p = pg.panel(0).bg("mapwall", zoom=1.75).alt("The big map on the Hum Room wall: circles 1 to 3 are marked; circle 4 shows a rounded triangle with a straight line above it and a wave beside it; Coil leaves a trail to circle 5. Mira points at circle 4.")
# fx4-11 (judge D r11): Mira's pointing arm is level at about y 42, so circle 4 sits on that line and circles 1-3
# sit above it: nothing lies between her hand and circle 4
CIRC = [(103, 23, "1", True), (119, 13, "2", True), (139, 27, "3", True), (152, 43, "4", False), (170, 30, "5", False)]
_c = {n: (cx, cy) for cx, cy, n, _ in CIRC}
p.raw(f'<path d="M103,23 Q110,12 119,13 Q132,14 139,27 Q143,38 152,43" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-dasharray="1 2"/>'
      f'<path d="M152,43 Q166,42 170,30" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
for cx, cy, num, done in CIRC:
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
          f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
          f'<text x="{cx - 9 if num != "4" else cx - 1.5}" y="{cy - 7 if num != "4" else cy - 9.5}" font-family="{FONT}" font-size="4" font-weight="800" fill="{INK}">{num}</text>')
# fx4-10 (D r10): small earlier marks in circles 1-3, as a child drew them (a snail-length, a gear, a cam)
(_x1, _y1), (_x2, _y2), (_x3, _y3), (_x4, _y4) = _c["1"], _c["2"], _c["3"], _c["4"]
p.raw(f'<path d="M{_x1 - 4},{_y1 + 1} h8 M{_x1 - 4},{_y1 - 0.5} v3 M{_x1 + 4},{_y1 - 0.5} v3" stroke="{INK}" stroke-width="0.6" fill="none"/>'
      f'<circle cx="{_x2}" cy="{_y2}" r="3.2" fill="none" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1 0.7"/><circle cx="{_x2}" cy="{_y2}" r="0.8" fill="{INK}"/>'
      f'<path d="M{_x3 - 3},{_y3 + 1} q3,-6 6,0 q-3,3 -6,0 Z" fill="none" stroke="{INK}" stroke-width="0.6"/>')
p.raw(reuleaux(_x4 - 1.5, _y4 + 2.5, 3.6, fill=SUN) + f'<path d="M{_x4 - 6},{_y4 - 3.6} h9" stroke="{INK}" stroke-width="0.7" stroke-linecap="round"/>'
      f'<path d="M{_x4 + 3.5},{_y4 + 2} q0.9,-1.6 1.8,0 q0.9,1.6 1.8,0" fill="none" stroke="{INK}" stroke-width="0.6"/>')
p.coil("trail", x=163, base=50, h=7)
p.char("mira", "point", "r", x=80, base=72, h=66)
p.char("teo", "cheer", "r", x=24, base=72, h=54)
say(p, "mira", "Circle 4 is yours!", x=52, y=12)
pg.save(F("mapmark.svg"))


# home-kit strip (page 2): props from the asset library, named as in the kit list
def kit():
    """d12-4 (HUMAN_DIRECTIVES 12): two rows, 'Needed' (the experiment fails without it) and 'Nice to have'"""
    rows = [("Needed", [("cardboard", "cardboard"), ("prop-scissors-safe", "scissors"), ("prop-pencil", "sharp pencil"),
                        ("card", "A5 card"), ("prop-bottle", "plastic bottle"), ("prop-ruler", "ruler 9–12")]),
            ("Nice to have", [("sharpener", "sharpener"), ("prop-tape", "tape"), ("strip", "paper strip"),
                              ("potfilm", "pot, cover"), ("prop-map", "A3 map"), ("markers", "markers")])]
    # l10n (2026-11-25): room for a two-line label under each icon, so translations keep the full safety names
    # ("matita|appuntita", "bottiglia|di plastica"). Icons drawn at IS of their size; a '|' label is centred on LY.
    RH, IS, LY = 20.6, 0.7, 16.1
    pg = ComicPage("From home", h=2 * RH, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for r, (head, items) in enumerate(rows):
        y0 = r * RH
        p.raw(f'<rect x="0.3" y="{y0 + 0.6:.1f}" width="181.4" height="{RH - 1.2:.1f}" rx="2" fill="none" stroke="{INK}" '
              f'stroke-width="0.4" stroke-dasharray="{"none" if r == 0 else "1.6 1.1"}"/>'
              + "".join(f'<text x="2.6" y="{y0 + 7.6 + 4.6 * j:.1f}" font-family="{FONT}" font-size="4.25" font-weight="800" '
                        f'fill="{INK}">{wd}</text>' for j, wd in enumerate(head.split(" ", 1))))
        for i, (sid, name) in enumerate(items):
            x = 34.5 + i * 26.9   # l10n: ~2 mm clear of a long row header and of the right border
            p.raw(f'<g transform="translate({x:.2f} {y0 + 0.6:.2f}) scale({IS}) translate({-x:.2f} {-y0:.2f})">')
            if sid == "cardboard":   # 30 x 8 cm strip, drawn in perspective
                p.raw(f'<path d="M{x - 11},{y0 + 10.4} L{x + 7},{y0 + 3.4} L{x + 11},{y0 + 5.9} L{x - 7},{y0 + 12.9} Z" fill="#c8a165" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
            elif sid == "strip":     # a long paper strip, in perspective
                p.raw(f'<path d="M{x - 13},{y0 + 10.9} L{x + 10},{y0 + 4.4} L{x + 13},{y0 + 5.8} L{x - 10},{y0 + 12.3} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
            elif sid == "prop-pencil":   # fx4-10 (D r10): the pencil is green, as in Try it and the comic
                p.raw(f'<g transform="rotate(-25 {x} {y0 + 8})"><rect x="{x - 9}" y="{y0 + 6.4}" width="15" height="3.2" fill="{LEAF}" stroke="{INK}" stroke-width="0.5"/>'
                      f'<path d="M{x + 6},{y0 + 6.4} l4,1.6 l-4,1.6 Z" fill="#e8c99a" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
                      f'<path d="M{x + 8.9},{y0 + 7.55} l1.1,0.45 l-1.1,0.45 Z" fill="{INK}"/></g>')
            elif sid == "card":
                p.raw(f'<rect x="{x - 7}" y="{y0 + 2.4}" width="14" height="9.6" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
            elif sid == "sharpener":  # d12-4 (D r12): a block with a pencil hole (a cone inside) and a blade screwed on top
                p.raw(f'<rect x="{x - 3}" y="{y0 + 3.5}" width="10" height="9" rx="1.2" fill="{SKY}" stroke="{INK}" stroke-width="0.6"/>'
                      f'<rect x="{x - 3.6}" y="{y0 + 2.2}" width="11.2" height="2.6" rx="0.4" fill="#c9ced4" stroke="{INK}" stroke-width="0.5"/>'
                      f'<circle cx="{x + 4.6}" cy="{y0 + 3.5}" r="0.7" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
                      f'<circle cx="{x + 1}" cy="{y0 + 8.6}" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                      f'<path d="M{x - 1.4},{y0 + 7.4} L{x + 1},{y0 + 8.6} L{x - 1.4},{y0 + 9.8}" fill="none" stroke="{INK}" stroke-width="0.4"/>'
                      f'<rect x="{x - 9.5}" y="{y0 + 7.4}" width="6.5" height="2.4" fill="{LEAF}" stroke="{INK}" stroke-width="0.5"/>'
                      f'<path d="M{x - 3},{y0 + 7.4} L{x - 0.6},{y0 + 8.6} L{x - 3},{y0 + 9.8} Z" fill="#e8c99a" stroke="{INK}" stroke-width="0.4"/>')
            elif sid == "potfilm":    # the yoghurt pot with cling film stretched over the top
                p.prop("prop-cup", x - 7, y0 + 0.5, 14)
                p.raw(f'<path d="M{x - 4.2},{y0 + 3.0} Q{x},{y0 + 1.0} {x + 4.2},{y0 + 3.0} L{x + 4.8},{y0 + 4.8} Q{x},{y0 + 2.8} {x - 4.8},{y0 + 4.8} Z" '
                      f'fill="#cfe6f5" fill-opacity="0.75" stroke="{INK}" stroke-width="0.4"/>')
            elif sid == "markers":    # three markers, caps on
                for k, col in enumerate((CORAL, LEAF, SKY)):
                    mx = x - 6 + 6 * k
                    p.raw(f'<rect x="{mx - 1.8}" y="{y0 + 4.5}" width="3.6" height="8" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                          f'<rect x="{mx - 1.8}" y="{y0 + 1.2}" width="3.6" height="4.2" rx="0.8" fill="{col}" stroke="{INK}" stroke-width="0.5"/>')
            else:
                p.prop(sid, x - 6.5, y0 + 0.3, 13)
            p.raw('</g>')
            p.raw(f'<text x="{x}" y="{y0 + LY:.1f}" text-anchor="middle" font-family="{FONT}" font-size="4.25" font-weight="600" fill="{INK}">{name}</text>')
    pg.save(F("kit.svg"))


# everyday-life tiles (page 12): simple original drawings, 80 x 34 mm each
def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def heptagon(cx, cy, r, fill="#c9ced4"):
    """a seven-sided curve of constant width (Reuleaux heptagon), centre-to-corner r"""
    n = 7
    a = 2 * r * math.cos(math.pi / (2 * n))   # width = arc radius
    V = [(cx + r * math.cos(math.radians(-90 + 360 * k / n)), cy + r * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
    d = f"M{V[0][0]:.2f},{V[0][1]:.2f} " + " ".join(f"A{a:.2f},{a:.2f} 0 0 1 {V[(k + 1) % n][0]:.2f},{V[(k + 1) % n][1]:.2f}" for k in range(n)) + " Z"
    return f'<path d="{d}" fill="{fill}"/>', a


def arrow2(x1, y1, x2, y2):
    return (f'<path d="M{x1},{y1} L{x2},{y2}" stroke-width="0.6"/>'
            f'<circle cx="{x1}" cy="{y1}" r="0.8" fill="{INK}"/><circle cx="{x2}" cy="{y2}" r="0.8" fill="{INK}"/>')


def tiles():
    # 1 a coin with seven curved sides: the same width measured two ways
    hp, wd = heptagon(28, 17, 14)
    body = hp + f'<circle cx="28" cy="17" r="8" fill="none" stroke="{MIST}" stroke-width="0.4"/>'
    body += (f'<path d="M58,4 v26 M70,4 v26" stroke-width="0.7"/>' + heptagon(64, 17, 6.6)[0]
             + f'<path d="M50,17 h4 M74,17 h4" stroke-width="0.5"/>')
    body += arrow2(28 - wd / 2 + 0.6, 17 + 0.0, 28 + wd / 2 - 0.6, 17)
    tile("life-coin.svg", body, "A coin with seven curved sides, measured across: the same width every way, so it fits a slot of one size.")
    # 2 a round cover over a hole in the street: it cannot fall in
    # left: cut-away side view, the cover tipped into the hole is caught by the far wall (it is wider than the hole
    # in every direction); right: seen from above, the cover over its hole
    # fx4-10 (judge D r10): two cut-aways side by side. Left: a square cover turned on edge drops through its
    # hole along the diagonal (the hole's diagonal is longer than the side) - cross. Right: a round cover tipped
    # in its round hole is caught by the far wall - tick. 2-3 word labels under each.
    # fx4-11 (judge D r11): top views. Left: a square hole (side 14) and its square cover (dashed, side 16, bigger
    # than the hole); turned on edge, the cover (a thin bar, 16 long) lies along the hole's diagonal (19.8 long)
    # and drops through - cross. Right: a round hole (14 across) and its round cover (dashed, 16 across); turned on
    # edge (a bar 16 long) it is longer than the hole in every direction, so its ends rest on the rim - tick.
    sq, cv = 13.0, 15.0     # hole 13 across, cover 15 across (the square hole's diagonal is 18.4)
    cx1, cy = 20.0, 15.5
    body = (f'<rect x="1" y="2" width="38" height="25" rx="1" fill="#c9ced4" stroke="none"/>'
            f'<rect x="{cx1 - sq / 2}" y="{cy - sq / 2}" width="{sq}" height="{sq}" fill="{INK}"/>'
            f'<rect x="{cx1 - cv / 2}" y="{cy - cv / 2}" width="{cv}" height="{cv}" fill="none" stroke-dasharray="1.4 1" stroke-width="0.5"/>'
            f'<g transform="rotate(45 {cx1} {cy})"><rect x="{cx1 - cv / 2}" y="{cy - 1.3}" width="{cv}" height="2.6" rx="0.5" fill="{SUN}"/></g>'
            f'<path d="M3,3.5 l4,4 M7,3.5 l-4,4" stroke="{CORAL}" stroke-width="1.2"/>'
            f'<text x="{cx1}" y="32.4" text-anchor="middle" font-family="{FONT}" font-size="4.2" font-weight="700" fill="{INK}" stroke="none">square: falls in</text>')
    cx2 = 60.0
    body += (f'<rect x="41" y="2" width="38" height="25" rx="1" fill="#c9ced4" stroke="none"/>'
             f'<circle cx="{cx2}" cy="{cy}" r="{sq / 2 - 1.5}" fill="{INK}"/>'
             f'<circle cx="{cx2}" cy="{cy}" r="{cv / 2 + 1}" fill="none" stroke-dasharray="1.4 1" stroke-width="0.5"/>'
             f'<g transform="rotate(45 {cx2} {cy})"><rect x="{cx2 - cv / 2 - 1}" y="{cy - 1.3}" width="{cv + 2}" height="2.6" rx="0.5" fill="{SUN}"/></g>'
             f'<path d="M43,5 l2,2.4 l4,-5" stroke="{LEAF}" stroke-width="1.2" fill="none"/>'
             f'<text x="{cx2}" y="32.4" text-anchor="middle" font-family="{FONT}" font-size="4.2" font-weight="700" fill="{INK}" stroke="none">round: can\'t</text>')
    tile("life-cover.svg", body, "Two holes seen from above. Left, crossed: a square cover, dashed, is bigger than its square hole, but turned on edge along the hole's longer diagonal it drops through ('square: falls in'). Right, ticked: a round cover, dashed, is wider than its round hole every way; turned on edge it still rests on both sides ('round: can't').")
    # 3 a heavy stone block on log rollers; the back roller is carried to the front
    body = f'<rect x="2" y="30" width="76" height="3" fill="#c9ced4"/><rect x="14" y="6" width="40" height="18" fill="#d9c7a3"/>'
    body += "".join(f'<circle cx="{x}" cy="27" r="3" fill="{WOOD}"/><circle cx="{x}" cy="27" r="1" fill="#8a6438" stroke="none"/>' for x in (20, 34, 48))
    body += (f'<circle cx="68" cy="14" r="3" fill="{WOOD}"/><path d="M60,8 q8,-6 12,2" fill="none"/>'
             f'<path d="M71.5,7.8 l0.6,2.6 l-2.4,-0.8 Z" fill="{INK}"/><path d="M4,15 h8 M10,13 l2,2 l-2,2" fill="none"/>')
    tile("life-rollers.svg", body, "A heavy stone block moved on round log rollers; the back roller is carried round to the front.")
    # 4 parcels gliding on a row of round rollers
    body = f'<rect x="2" y="24" width="76" height="2.4" fill="{MIST}"/>'
    body += "".join(f'<circle cx="{6 + 7.5 * k}" cy="21" r="3" fill="#c9ced4"/>' for k in range(10))
    body += (f'<rect x="10" y="6" width="18" height="12" fill="#c49a64"/><path d="M19,6 v12" stroke="#8a6438"/>'
             f'<rect x="44" y="9" width="14" height="9" fill="#c49a64"/><path d="M30,10 h8 M36,8 l2,2 l-2,2" fill="none"/>')
    tile("life-conveyor.svg", body, "Parcels gliding along a row of round rollers.")


# page 12 activity (d12-4, HUMAN_DIRECTIVES 12, design/PAGE12_ROTATION.md week 4 = J "join the dots"): on the Spindle
# Street pavement a parcel from the delivery trolley rides on one roller; join the dots to find that it is not round
# (a rounded triangle, a Reuleaux triangle). Line art, text >= 11 pt, answer key upside down in small print.
def activity():
    import activities as A
    W_, CX, TOP = 52.0, 100.0, 36.0          # roller width (= its height, any way up), centre x, top under the parcel
    r = W_ / math.sqrt(3)                    # centre-to-corner of the rounded triangle
    a = W_                                   # each side is an arc of radius = width, centred on the opposite corner
    cy = TOP + W_ - r                        # one corner down on the pavement, the top side under the parcel
    V = [(CX + r * math.cos(math.radians(90 + 120 * k)), cy + r * math.sin(math.radians(90 + 120 * k))) for k in range(3)]
    d = f"M{V[0][0]:.3f},{V[0][1]:.3f} " + " ".join(f"A{a},{a} 0 0 1 {V[k][0]:.3f},{V[k][1]:.3f}" for k in (1, 2, 0)) + " Z"
    hub = (f'<circle cx="{CX:.2f}" cy="{cy:.2f}" r="{r * 0.22:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
           + "".join(f'<path d="M{CX + r * 0.22 * math.cos(math.radians(t)):.2f},{cy + r * 0.22 * math.sin(math.radians(t)):.2f} '
                     f'L{CX + r * 0.55 * math.cos(math.radians(t)):.2f},{cy + r * 0.55 * math.sin(math.radians(t)):.2f}" '
                     f'stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>' for t in (90, 210, 330)))   # fx4-13 (D/Q r13): spokes to the corners, as on the rollers
    key = A.key_text(180, 103, "Answer: a rounded triangle roller")
    GROUND = TOP + W_                                     # where the roller's lowest corner stands

    def scene(p):
        # Spindle Street, drawn light so the dots stay easy to see: two house fronts, the street sign, the pavement.
        # The pavement is a band seen from a little above: its back edge (left out behind the roller and its numbers)
        # and the kerb in front; the roller stands on the band, so no line runs through the numbers
        BK = GROUND - 5
        p.raw(f'<path d="M0,{BK:.1f} H{CX - 31:.1f} M{CX + 31:.1f},{BK:.1f} H182 M0,{GROUND + 8:.1f} H182" stroke="{INK}" stroke-width="0.7"/>'
              f'<path d="M2,{BK:.1f} V8 H58 V{BK:.1f}" fill="none" stroke="{INK}" stroke-width="0.6"/>'
              f'<rect x="10" y="16" width="16" height="18" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<rect x="34" y="16" width="16" height="18" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<path d="M18,16 V34 M42,16 V34" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M146,{BK:.1f} V8 H180 V{BK:.1f}" fill="none" stroke="{INK}" stroke-width="0.6"/>'
              f'<rect x="20" y="38" width="24" height="10" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<text x="32" y="42.4" text-anchor="middle" font-family="{FONT}" font-size="3.9" font-weight="800" fill="{INK}">SPINDLE</text>'
              f'<text x="32" y="46.6" text-anchor="middle" font-family="{FONT}" font-size="3.9" font-weight="800" fill="{INK}">STREET</text>')
        p.raw(trolley(10, GROUND - 37.5, 1.0))                 # the delivery trolley, parked on the pavement
        # the parcel rests on the roller; its face is plain, so the numbers of the top side read on it
        p.raw(f'<rect x="{CX - 27:.2f}" y="{TOP - 31:.2f}" width="54" height="31" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
              f'<path d="M{CX - 27:.2f},{TOP - 26:.2f} h54 M{CX:.2f},{TOP - 31:.2f} v5" stroke="{INK}" stroke-width="0.5"/>'
              f'<text x="{CX:.2f}" y="{TOP - 17:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.9" '
              f'font-weight="800" fill="{INK}">PARCEL</text>')
        p.char("teo", "point", "l", x=160, base=GROUND + 2, h=66)
        p.coil("question", x=136, base=GROUND, h=8, face="l")

    A.join_dots(F("activity.svg"), path=d, n=24, start_corner="left", h=105, box=(CX - W_ / 2, TOP, W_, W_), scene=scene,
                extra=hub + key, title="Join the dots", label="the roller under the parcel: a rounded triangle, not round")


# cover facts strip: icons from the asset library + short facts (11 pt)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-difficulty-1"], "easy"),
             (["icon-clock"], "6–8: 30 min; 9–12: 45 min; +10 prep"), (["icon-print-hours"], "print: about 2.1 h, 70 g"),
             (["arc-1"], "builds on adventure 3 (the cam)"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=36, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for i, (icons, t) in enumerate(cells):
        r, c = divmod(i, 2)
        x, y = 3 + c * 92, 2 + r * 11.5
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 9, y, 9)
        p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="3.9" '
              f'font-weight="600" fill="{INK}">{t}</text>')
    pg.save(F("facts.svg"))


def mapstamp():
    """map page: a worked example (a rounded triangle, a flat line above it, a wave beside it) and a practise circle
    (fx4-11: smaller circles, so the Mark-your-map text gets a wider column and the page fits)"""
    body = (f'<circle cx="15" cy="13" r="11.5" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            + reuleaux(12.5, 15.5, 4.6, fill=SUN)
            + f'<path d="M6,8 h13" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>'
            f'<path d="M18.6,16 q1.2,-2.4 2.4,0 q1.2,2.4 2.4,0" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>'
            f'<circle cx="49" cy="13" r="11.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
            f'<text x="15" y="30.5" text-anchor="middle" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">Example</text>'
            f'<text x="49" y="30.5" text-anchor="middle" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">Practise here</text>')
    t = "Stamp example: a rounded triangle with a straight line above it and a wavy line beside it; an empty circle to practise in."
    open(F("mapstamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 66 32" width="66mm" height="32mm" '
                                       f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


def yourturn():
    """fx4-10 (judge D/C/G r10): step 8 'Your turn' has its own picture: a numbered, empty dashed box to draw an idea"""
    t = "Step 8: an empty dashed box to draw your own idea."
    body = (f'<rect x="1" y="1" width="168" height="36" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2.4 1.6"/>'
            f'<circle cx="10" cy="10" r="6.4" fill="{SUN}" stroke="{INK}" stroke-width="0.8"/>'
            f'<text x="10" y="13.1" text-anchor="middle" font-family="{FONT}" font-size="8" font-weight="800" fill="{INK}">8</text>'
            f'<text x="20" y="11.5" font-family="{FONT}" font-size="4.4" font-weight="600" fill="#59636e">Draw your idea here.</text>'
            f'<text x="166" y="34.5" text-anchor="end" font-family="{FONT}" font-size="4.4" font-weight="800" fill="{INK}">Then turn the page \u2192</text>')
    open(F("yourturn.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 38" width="170mm" height="38mm" '
                                       f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


def predict_cd():
    """fx4-13 (judge C r13): Guess first! options C and D. A side view of a triangle wheel on a pencil axle rolling
    on the floor, its middle marked with a dot: C, the middle's path drawn as a straight dotted line; D, as a dotted
    line that goes up and down. No card, tape or bottle: the card-trace method is first shown on page 8.
    The D path is the true path of the middle of a rounded triangle rolled one turn (support function of the shape)."""
    W, FLOOR, X1 = 17.0, 25.0, 64.0          # width, floor line, the wheel's middle at the end (one full turn)
    r = W / math.sqrt(3)                      # centre-to-corner of the sharp shape
    V = [(r * math.cos(math.radians(-90 + 120 * k)), r * math.sin(math.radians(-90 + 120 * k))) for k in range(3)]
    pts = []
    for k in range(3):                        # each side: an arc of radius W centred on the opposite corner
        cx, cy = V[k]
        a0 = math.atan2(V[(k + 1) % 3][1] - cy, V[(k + 1) % 3][0] - cx)
        a1 = math.atan2(V[(k + 2) % 3][1] - cy, V[(k + 2) % 3][0] - cx)
        if a1 < a0:
            a1 += 2 * math.pi
        pts += [(cx + W * math.cos(a0 + (a1 - a0) * i / 40), cy + W * math.sin(a0 + (a1 - a0) * i / 40)) for i in range(41)]

    def low(ph):                              # height of the middle above the floor at turn angle ph
        c, s_ = math.cos(ph), math.sin(ph)
        return max(x * s_ + y * c for x, y in pts)

    n = 240
    path = [(X1 - (2 * math.pi - 2 * math.pi * i / n) * W / 2, FLOOR - low(2 * math.pi * i / n)) for i in range(n + 1)]
    ylev = FLOOR - low(0.0)
    for name, wavy, alt in (("predict-straight.svg", False, "C"), ("predict-wavy.svg", True, "D")):
        line = path if wavy else [(x, ylev) for x, _ in path]
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in line)
        body = (f'<path d="M1,{FLOOR} H79" stroke="{INK}" stroke-width="0.8"/>'
                + "".join(f'<path d="M{3 + 6 * i},{FLOOR + 0.4} l-2,2.2" stroke="{INK}" stroke-width="0.4"/>' for i in range(13))
                + f'<path d="{d}" fill="none" stroke="#7a4fa3" stroke-width="0.9" stroke-dasharray="0.1 1.6" stroke-linecap="round"/>'
                + reuleaux(X1, ylev, r, fill=SUN, sw=0.7, hub=False)
                + f'<circle cx="{X1}" cy="{ylev:.2f}" r="2.2" fill="{LEAF}" stroke="{INK}" stroke-width="0.45"/>'   # the pencil, end-on
                + f'<circle cx="{X1}" cy="{ylev:.2f}" r="0.95" fill="#7a4fa3"/>'                                     # the dot: its middle
                + f'<path d="M{X1 - 22},3.2 h12" stroke="{INK}" stroke-width="0.7"/><path d="M{X1 - 10},1.6 l2.6,1.6 l-2.6,1.6 Z" fill="{INK}"/>')
        t = ("Guess C: a triangle wheel on a pencil rolls on the floor; a dot marks its middle, and the dotted path of the middle is a straight, level line."
             if not wavy else "Guess D: a triangle wheel on a pencil rolls on the floor; a dot marks its middle, and the dotted path of the middle goes up and down.")
        open(F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 29" width="80mm" height="29mm" '
                                 f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


predict_cd()
yourturn()
facts()
mapstamp()
kit()
tiles()
activity()


def whos_who():
    """page 2 (HUMAN_DIRECTIVES 12): one face + name + role for every character drawn in the comic story"""
    from comic import check_names
    from whoswho import whoswho
    cast = check_names(PAGES)
    whoswho(cast, F("whoswho.svg"))


whos_who()
print("comic pages written")
tail_lint()

import alt_text  # noqa: E402
alt_text.apply(HERE)
