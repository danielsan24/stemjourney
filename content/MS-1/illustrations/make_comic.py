#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Original work, Apache-2.0 (The StemJourney contributors). Nothing adapted from outside sources.
"""MS-1 comic script (12-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md; pilot: MC-2).

20 panels: part 1 = panels 1-12 (booklet pages 3-5, before the instructions), part 2 = panels 13-20 (pages 9-10).
MS-1 is the year's entry episode, so the comic introduces, at first use: the Hum Room and its map, Coil, the
'Guess first!' rule (Ines, panel 7), snail-lengths (panel 8) and the three guesses (panels 9-11). Also the cover
picture, the facts and 'look for these' (POE icons) strips, the map panel, the stamp example, the home-kit strip, the
everyday-life tiles and the colouring page. Characters are <use>s of design/style/assets.svg (facing variants -l/-r,
never mirrored); the balance, foil ball, salt cap and blocks are CAD renders (make_comic_figs.py).

Run: .venv/bin/python content/MS-1/illustrations/make_comic.py
"""
import math
TEO14X, TEO14Y = 62, 102
P19 = (60, 52, 34, 112)
P12 = (27, 30, 38, 75)
COIL16X, COIL16B = 9, 76
COILC = (96, 75)
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from comic import ComicPage, ColourPage, INK, PAPER, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg, viewbox  # noqa: E402

F = lambda n: os.path.join(HERE, n)
GREY = "#8b939c"


def machine(p, name, x, y, h):
    """a CAD render standing on a surface (x = centre, y = surface under its feet)"""
    _, w, hh = nest_svg(F(name), 0, 0, h=h)
    return p.img(F(name), x - w / 2, y - hh, h=h)


def held(p, name, x, y, h, w=None):
    """a CAD prop centred at (x, y) (in a hand)"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    return p.img(F(name), x - ww / 2, y - hh / 2, h=h, w=w)


def zoom_circle(path, cx, cy, r, src_xy=None, k=0.8):
    m, w, h = nest_svg(path, 0, 0, w=2 * r * k)
    if h > 2 * r * k:
        m, w, h = nest_svg(path, 0, 0, h=2 * r * k)
    o = ""
    if src_xy:
        o += (f'<line x1="{src_xy[0]:.2f}" y1="{src_xy[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" '
              f'stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
    return (o + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
            f'<g transform="translate({cx - w / 2:.2f},{cy - h / 2:.2f})">{m}</g>')


def logbook_page(x, y, w=40, h=26, lines=(), rot=-4):
    o = [f'<g transform="translate({x},{y}) rotate({rot})">',
         f'<rect x="-2" y="-2" width="{w + 4}" height="{h + 4}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i, (t, col) in enumerate(lines):
        o.append(f'<text x="3" y="{8 + i * 8}" font-family="{FONT}" font-size="5" font-weight="700" fill="{col}">{t}</text>')
    o.append("</g>")
    return "".join(o)


def map_circles(circles, trail=None, fs=4):
    """circles: (cx, cy, r, label, state) with state 'done' | 'open' | 'empty'; trail: list of points (Coil's trail)"""
    o = ""
    if trail:
        o += (f'<path d="M{trail[0][0]},{trail[0][1]} ' + " ".join(f"L{x},{y}" for x, y in trail[1:]) +
              f'" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, r, lab, state in circles:
        fill = {"done": "#fff1c2", "open": "#ffffff", "empty": "#ffffff"}[state]
        dash = "none" if state == "done" else "1.6 1.1"
        o += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{dash}"/>'
              f'<text x="{cx - r - 1}" y="{cy - r + 1}" font-family="{FONT}" font-size="{fs}" font-weight="800" fill="{INK}">{lab}</text>')
    return o


def tipped_balance(cx, cy, s=1.0):
    """a child's drawing of a tipped balance (the stamp mark): right side down"""
    return (f'<g transform="translate({cx},{cy}) scale({s})" stroke="{INK}" stroke-width="0.9" fill="none" stroke-linecap="round">'
            f'<path d="M0,-8 L0,9 M-6,9 L6,9"/><path d="M-11,-11 L11,-5"/>'
            f'<path d="M-11,-11 L-14,-3 M-11,-11 L-8,-3 M11,-5 L8,3 M11,-5 L14,3"/>'
            f'<path d="M-15,-3 L-7,-3" stroke="{CORAL}"/><path d="M7,3 L15,3" stroke="{CORAL}"/>'
            f'<circle cx="-11" cy="-6" r="2.4" fill="{GREY}" stroke-width="0.5"/><rect x="9" y="-0.6" width="4" height="3" fill="#ffffff" stroke-width="0.5"/></g>')


def whisk(x, y, s=1.0):
    """Grandma's old hand whisk (rotary egg beater), side on. (x, y) = bottom of the beaters"""
    teeth = []
    for k in range(16):
        a0, a1 = k / 16 * 2 * math.pi, (k + 0.5) / 16 * 2 * math.pi
        for a, r in ((a0, 9.6), (a0, 11.4), (a1, 11.4), (a1, 9.6)):
            teeth.append(f"{7 + r * math.cos(a):.2f},{-31 + r * math.sin(a):.2f}")
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
            f'<rect x="-3.2" y="-53" width="6.4" height="11" rx="2.6" fill="{LEAF}"/>'
            f'<path d="M0,-42 L0,-16" fill="none" stroke="{GREY}" stroke-width="2.2"/>'
            f'<path d="M0,-42 L0,-16" fill="none" stroke="{INK}" stroke-width="0.5"/>'
            f'<polygon points="{" ".join(teeth)}" fill="{SUN}"/>'
            f'<circle cx="7" cy="-31" r="6" fill="#f3c64d"/><circle cx="7" cy="-31" r="1.4" fill="#ffffff"/>'
            f'<circle cx="0" cy="-22" r="2.4" fill="{SUN}"/>'
            f'<path d="M7,-31 L19,-38" fill="none" stroke-width="1.6" stroke-linecap="round"/>'
            f'<rect x="17.4" y="-45" width="4" height="8" rx="1.8" fill="{CORAL}"/>'
            f'<ellipse cx="-3" cy="-8" rx="4.2" ry="8" fill="none" stroke="{GREY}" stroke-width="1.3"/>'
            f'<ellipse cx="3" cy="-8" rx="4.2" ry="8" fill="none" stroke="{GREY}" stroke-width="1.3"/>'
            f'<ellipse cx="-3" cy="-8" rx="4.2" ry="8" fill="none" stroke-width="0.35"/>'
            f'<ellipse cx="3" cy="-8" rx="4.2" ry="8" fill="none" stroke-width="0.35"/></g>')


# fx1-10 (judge D r10): props held ON-MODEL. The symbol's own hand positions (design/style/build_assets.py
# arm_targets: build = (cx -/+ 11, shoulder + 20), write = (cx - 13, sl + 26) / (cx + 12, sr + 22)) are mapped into the
# panel, the prop is drawn over the body, then the same hand circles (skin, Ink outline) are drawn again on top, so the
# fingers grip the prop. Nothing is pasted over a hand.
SKIN = {"mira": "#b07a52", "teo": "#6f4a33", "pia": "#f3d2b3"}
HAND_R = {"mira": 5.8, "teo": 5.4, "pia": 5.8}
HANDS = {("teo", "build"): [(89, 141), (111, 141)], ("pia", "build"): [(89, 125), (111, 125)],
         ("mira", "write"): [(87, 127), (112, 123)],
         ("teo", "talk", "r"): [(131, 112)], ("pia", "talk", "r"): [(133, 96)], ("mira", "talk", "r"): [(134, 92)]}   # talk: the raised open hand (gaze side)


def sym_map(who, pose, face, x, base, h):
    """symbol units -> panel mm for a p.char(who, pose, face, x=, base=, h=) call"""
    vb = viewbox(f"{who}-{pose}" + (f"-{face}" if face else ""))
    k = h / vb[3]
    left, top = x - vb[2] * k / 2, base - 190 * k
    return (lambda px, py: (left + px * k, top + py * k)), k


def hands_on_top(who, pose, face, x, base, h, pencil=None):
    m, k = sym_map(who, pose, face, x, base, h)
    o = ""
    for i, (hx, hy) in enumerate(HANDS.get((who, pose, face)) or HANDS[(who, pose)]):
        cx, cy = m(hx, hy)
        if pencil is not None and i == 1:     # the writing hand keeps its pencil (drawn under the fingers)
            x1, y1 = m(hx + 4, hy - 9)
            x2, y2 = m(hx - 5, hy + 6)
            o += (f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{INK}" stroke-width="{(2.6 + 4.4) * k:.2f}" stroke-linecap="round"/>'
                  f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{pencil}" stroke-width="{2.6 * k:.2f}" stroke-linecap="round"/>')
        o += (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{HAND_R[who] * k:.2f}" fill="{SKIN[who]}" stroke="{INK}" '
              f'stroke-width="{2.2 * k:.2f}"/>')
    return o


def card_with(path, x0, y0, w, h, letter, extra="", rot=0.0, fill="#ffffff"):
    """a held card/page: the predict picture (A, B or C) with its big letter, drawn in panel mm"""
    m, pw, ph = nest_svg(F(path), 0, 0, h=h - 4)
    if pw > w - 13:
        m, pw, ph = nest_svg(F(path), 0, 0, w=w - 13)
    cx, cy = x0 + w / 2, y0 + h / 2
    return (f'<g transform="rotate({rot} {cx:.2f} {cy:.2f})"><rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" '
            f'fill="{fill}" stroke="{INK}" stroke-width="0.7"/>'
            f'<text x="{x0 + 5.5:.2f}" y="{y0 + 9.5:.2f}" text-anchor="middle" font-family="{FONT}" font-size="8" font-weight="800" fill="{PLUM}">{letter}</text>'
            f'<g transform="translate({x0 + 11 + (w - 13 - pw) / 2:.2f},{y0 + (h - ph) / 2:.2f})">{m}</g>{extra}</g>')


def thought(cx, cy, rx, ry, to):
    """a thought cloud (scalloped) with three small circles trailing to the thinker's head"""
    bumps = ""
    for i in range(14):
        a = 2 * math.pi * i / 14
        bumps += f'<circle cx="{cx + rx * math.cos(a):.2f}" cy="{cy + ry * math.sin(a):.2f}" r="{min(rx, ry) * 0.36:.2f}"/>'
    o = (f'<g fill="#ffffff" stroke="{INK}" stroke-width="0.9">{bumps}</g>'
         f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff"/>')
    for t, r in ((0.35, 1.8), (0.62, 1.3), (0.85, 0.9)):
        bx, by = cx + (to[0] - cx) * (0.55 + 0.45 * t), cy + (to[1] - cy) * (0.55 + 0.45 * t)
        o += f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
    return o


# ================================================================ PART 1 (pages 3-5)
# page 3: panels 1-4 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)
p = pg.panel(0).bg("street", pan=0.5).alt("Spindle Street, outside the building. Teo and Pia stop at the door: a hum comes from below.")
p.char("teo", "surprised", "r", x=20, base=126, h=70)
p.char("pia", "talk", "l", x=75, base=126, h=82)
p.fx("hmmmm...", 52, 121, size=5.5, rot=-4, colour=PLUM)   # d12-1 (judge D nb): off Teo's boot
p.caption("Spindle Street. Something hums below.")
p.say("teo", "What's that hum?", x=47, y=86, w=28)   # tp1: bubbles beside the faces, Teo's first (higher)
p.say("pia", "It's from downstairs!", x=52, y=106, w=38)   # fx1-18: 6-8 page total <= 60

p = pg.panel(1).bg("humroom", pan=1.0).alt("Down in the basement: the Hum Room, with a humming printer. Mira is amazed. Signora Ines welcomes them.")
p.char("mira", "talk", "r", x=18, base=124, h=92)   # fx1-19 (judge D r19, blocking): a pose with her sun-yellow Logbook in hand (STORY_BIBLE §3 fixed trait)
p.char("ines", "stand", "l", x=70, base=124, h=84)
p.caption("The Hum Room! The printer hums.")   # fx1-18 (judge E r18): says what hums
p.say("mira", "Signora Ines! A big map!", x=46, y=44, w=30)   # d12: names Ines by page 3   # tp1: beside the faces, Mira's first (higher)
p.say("ines", "Come down, Teo and Pia!", x=49, y=84, w=28)   # d12: names the three children; fx1-18 (judge D r18): Teo and Pia are still upstairs (panel 1), so the greeting matches who is drawn

p = pg.panel(2).bg("mapwall", pan=0.5, zoom=1.0).alt("The big map on the wall, with empty circles joined by a path. Signora Ines explains. Coil the snail sits by the first circle.")
p.raw(map_circles([(58, 86, 7, "1", "empty"), (74, 72, 7, "2", "empty"), (82, 96, 6, "3", "empty")],
                  trail=[(58, 86), (66, 74), (74, 72), (80, 86), (82, 96)], fs=4.3))
p.char("ines", "talk", "r", x=20, base=134, h=104)
p.coil("idle", x=60, base=106, h=8, face="l")
p.caption("This is Coil the snail.", y=112)
p.say("ines", "Each circle fills when you find something out.", x=58, y=50, w=40)   # tp1: beside her face

p = pg.panel(3).bg("humroom", pan=0.3, zoom=1.15).alt("Teo holds up a big ball of aluminium foil. Pia holds a small bottle cap full of salt, taped shut.")
p.char("teo", "build", "r", x=18, base=128, h=72)
held(p, "cad-foil.svg", 19, 114, 14)
p.char("pia", "talk", "l", x=77, base=128, h=80)
held(p, "cad-saltcap.svg", 70, 90, 7)
p.caption("Teo and Pia bring test things.")   # fx1-11 (judge E r11): the puzzle objects are found, not handed in
p.say("teo", "My foil ball is heavier. It's bigger!", x=48, y=91, w=32)   # tp1: beside the faces, Teo's first (higher)
p.say("pia", "Same weight as my salt cap?", x=56, y=114, w=36)   # fx1-13 (judge E r13): names the second test object
pg.save(F("comic-1.svg"))
PG1 = pg

# page 4: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5)
p = pg.panel(0).bg("humroom", pan=0.6, zoom=1.3).alt("Signora Ines asks a question. Mira thinks, holding her yellow Logbook.")
p.char("mira", "think", "r", x=19, base=130, h=96)
p.char("ines", "ask", "l", x=70, base=160, h=104)
p.say("mira", "Is the biggest always the heaviest?", x=53, y=53, w=44)   # tp1: beside the faces, Mira's first (higher)
p.say("ines", "Good question, Mira! How could we find out?", x=46, y=108, w=34)   # fx1-13 (judge E nb): Mira addressed by name

# fx1-10 (judge D r10): before the build the parts are LOOSE on the mat (as on the page-2 parts tray); Pia holds up the
# beam in both hands. The balance is first seen built after the reader's own build (page 9).
p = pg.panel(1).bg("bench").alt("Close-up on the workbench: the printed parts lie loose on the mat: the stand, the foot, two pans, two riders, the pin and eight green blocks. Pia holds up the yellow beam by one end; its pointer hangs from the middle. Coil looks at the parts.")
machine(p, "cad-parts-loose.svg", 62, 123, 27)
p.coil("question", x=83, base=90, h=8, face="l")
PIA6 = dict(x=20, base=124, h=88)
p.char("pia", "talk", "r", **PIA6)
_m6, _k6 = sym_map("pia", "talk", "r", **PIA6)
_hx, _hy = _m6(133, 96)                       # her raised open hand grips the beam's left end
_, _bw, _bh = nest_svg(F("cad-beam.svg"), 0, 0, w=38)
p.img(F("cad-beam.svg"), _hx - 3.5, _hy - _bh * 0.12, w=38)
p.raw(hands_on_top("pia", "talk", "r", **PIA6))
p.caption("Signora Ines printed the parts.")
p.say("pia", "A beam, two pans, a pointer!", x=60, y=48, w=36)   # beside her face

p = pg.panel(2).bg("humroom", pan=0.15).alt("Teo runs at the balance with his foil ball. Signora Ines stops him.")
p.char("teo", "build", "r", x=20, base=108, h=74)   # tp1: Teo jumps with excitement (feet off the floor)
held(p, "cad-foil.svg", 21, 94, 14)
p.motion([(10, 114, 16, 114), (22, 114, 28, 114), (14, 118, 24, 118)], INK)
p.char("ines", "ask", "l", x=70, base=142, h=94)
p.say("teo", "Let's test it now!", x=48, y=58, w=30)   # d12 plain English (no parts built yet)   # tp1: beside the faces, Teo's first (higher)
p.say("ines", "Wait! Our rule: guess first!", x=48, y=108, w=32)

p = pg.panel(3).bg("bench", zoom=1.4).alt("Close-up: Coil next to a green block and a ruler. One block is as wide as Coil: one snail-length, 3 cm. Pia points.")
p.coil("idle", x=66, base=92, h=22.5, face="l")   # pr1: Coil drawn as long as the 3 cm bar (one snail-length); tp1: group 0.75x, lower
held(p, "cad-block.svg", 66, 104, None, w=31.5)
p.raw(f'<path d="M50.25,115 L81.75,115 M50.25,112 L50.25,118 M81.75,112 L81.75,118" stroke="{INK}" stroke-width="0.8" fill="none"/>'
      f'<text x="66" y="123" text-anchor="middle" font-family="{FONT}" font-size="4.3" font-weight="800" fill="{INK}">3 cm</text>')
p.char("pia", "point", "r", x=18, base=128, h=78)
p.caption("Coil measures in snail-lengths. One snail-length is about 3 cm.", w=60)
p.say("pia", "One block is one snail-length too!", x=48, y=58, w=46)   # tp1: beside her face
pg.save(F("comic-2.svg"))
PG2 = pg

# page 5: panels 9-12 (the Guess first! box sits under them). fx1-10 (judge D r10): each guess is SHOWN with the same
# A / B / C picture as the Guess first! box, labelled with its letter, before the letter is spoken: Teo holds up his
# drawing (A), Pia thinks of C (thought cloud), Mira's open Logbook shows B and 2. Figures close up, heads fill the panels.
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9)
p = pg.panel(0).bg("humroom", pan=0.75, zoom=1.6).alt("Teo holds up his drawing beside his head, gripping its corner: picture A, the balance with the foil-ball side down.")
TEO9 = dict(x=22, base=94, h=104)
p.char("teo", "talk", "r", **TEO9)
_m, _k = sym_map("teo", "talk", "r", **TEO9)
(_x0, _y0), (_x1, _y1) = _m(124, 40), _m(218, 117)
p.raw(card_with("predict-a.svg", _x0, _y0, _x1 - _x0, _y1 - _y0, "A", rot=-4))
p.raw(hands_on_top("teo", "talk", "r", **TEO9))
p.say("teo", "A! My big foil ball goes down!", x=62, y=72, w=44)

p = pg.panel(1).bg("humroom", pan=0.1, zoom=1.6).alt("Pia thinks. In her thought cloud: picture C, the balance level.")
p.char("pia", "think", "l", x=66, base=100, h=100)
p.raw(thought(26, 22, 22, 17, (52, 30)))
p.raw(card_with("predict-c.svg", 6.5, 9, 39, 27, "C", fill="#ffffff").replace('stroke="#1f2328" stroke-width="0.7"/>', 'stroke="none"/>', 1))
p.say("pia", "What if it stays level? C!", x=26, y=60, w=34)

p = pg.panel(2).bg("humroom", pan=0.62, zoom=1.6).alt("Mira writes in her open Logbook. A close-up of the page: picture B, the salt-cap side down, and 2 blocks.")
MIRA11 = dict(x=22, base=104, h=100)
p.char("mira", "write", "r", **MIRA11)
_m, _k = sym_map("mira", "write", "r", **MIRA11)
_lx, _ly = _m(104, 128)                       # her open Logbook (the symbol's own book, in her hands)
_x0, _y0, _w, _h = 36.0, 4.0, 50.0, 40.0      # close-up of the page
_pw = _w * 0.72
p.raw(f'<path d="M{_lx:.2f},{_ly:.2f} L{_x0 + 6:.2f},{_y0 + _h:.2f}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
      f'<circle cx="{_lx:.2f}" cy="{_ly:.2f}" r="2.4" fill="none" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="{_x0 - 1.4:.2f}" y="{_y0 - 1.4:.2f}" width="{_w + 2.8:.2f}" height="{_h + 2.8:.2f}" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.7"/>'
      + card_with("predict-b.svg", _x0, _y0, _pw, _h, "B").replace('rx="1.2"', 'rx="0.3"')
      + f'<rect x="{_x0 + _pw:.2f}" y="{_y0:.2f}" width="{_w - _pw:.2f}" height="{_h:.2f}" rx="0.3" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
      f'<text x="{_x0 + _pw + (_w - _pw) / 2:.2f}" y="{_y0 + _h * 0.5:.2f}" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="800" fill="{PLUM}">2</text>'
      f'<text x="{_x0 + _pw + (_w - _pw) / 2:.2f}" y="{_y0 + _h * 0.5 + 6:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.3" font-weight="700" fill="{INK}">blocks</text>')
p.say("mira", "B! Salt cap down. It weighs 2 blocks!", x=64, y=66, w=40)   # fx1-17 (judge E r17): a weight count, not a size

p = pg.panel(3).tint("#efe7f7").alt("Pia and Mira turn to you, the reader.")
# fx1-11 (judge D nb): bubbles beside the faces (tails end at the mouths, not on the hair); Pia's first (higher)
p.char("mira", "talk", "r", x=18, base=92, h=60)   # Mira behind, left; Pia nearer, right (her first, higher bubble)
p.char("pia", "talk", "l", x=64, base=100, h=82)
p.say("pia", "Your turn! Hold both. Guess first!", x=P12[0], y=P12[1], w=34)
p.say("mira", "Then build it!", x=P12[2], y=P12[3], w=37)
pg.save(F("comic-3.svg"))
PG3 = pg

# ================================================================ PART 2 (pages 9-10)
# page 9: panels 13-16 ----------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13)
p = pg.panel(0).bg("humroom", pan=0.45).alt("Teo drops only his foil ball into the left pan. With the other pan empty, that side tips down. Teo cheers.")
machine(p, "cad-bal-oops.svg", 32, 84, 50)
p.char("teo", "cheer", "l", x=72, base=126, h=74)
p.fx("tip!", 22, 116, size=9)
p.caption("Teo tests it right away.")   # fx1-18 (judge R r17 nb): literal, no idiom
p.say("teo", "Foil ball down. I was right!", x=44, y=96, w=34)   # tp1: beside his face

# fx1-11 (judges D/E/C r11): Teo, the Looker, spots the empty pan after his own slip (STORY_BIBLE 3) and calls it
# not fair: one speaker, his bubble beside his face with a visible tail to his mouth. The reader met the same empty
# pan in Try it steps 1-2 (their balance was already zeroed in Build step 5).
p = pg.panel(1).bg("humroom", pan=0.6, zoom=1.15).alt("Teo looks through his Looker at the tipped balance: the foil-ball pan is down and the other pan is empty. He says it is not fair.")
machine(p, "cad-bal-oops.svg", 66, 88, 42)
p.char("teo", "look", "r", x=20, base=140, h=90)
p.say("teo", "Hey! The other pan is empty. Not fair!", x=TEO14X, y=TEO14Y, w=42)

p = pg.panel(2).bg("bench", zoom=1.0).alt("Everything is out. Pia slides a rider until the pointer of the empty balance is in the middle.")
machine(p, "cad-dev-balance.svg", 62, 118, 48)
p.char("pia", "build", "r", x=17, base=126, h=78)
p.caption("Fair: check the zero, then one thing in each pan.")   # fx1-13 (judge G nb): names the lesson; fx1-18 (judge G r18 nb): ties fair to the zero check drawn here
p.say("pia", "Check the zero first!", x=41, y=62, w=32)   # tp1: beside her face

p = pg.panel(3).bg("burst").alt("The fair test: the foil ball in the left pan goes up, the little salt cap in the right pan goes down. Teo is amazed.")
machine(p, "cad-bal-result.svg", 30, 76, 44)
p.char("teo", "surprised", "l", x=75, base=128, h=76)
p.fx("CLUNK!", 24, 114, size=9, rot=6)
p.coil("surprised", x=COIL16X, base=COIL16B, h=9, face="l")   # fx1-11 (judge E r11): Coil's antennae as punctuation
p.caption("The fair test.")
p.say("teo", "The little cap goes down?!", x=44, y=96, w=30)   # tp1: beside his face
pg.save(F("comic-4.svg"))
PG4 = pg

# page 10: panels 17-20 ---------------------------------------------------------
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17)
p = pg.panel(0).bg("humroom", pan=0.25, zoom=1.3).alt("Mira counts 5 blocks for the salt cap, says she will erase her guess of 2, and turns her pencil to erase it. Signora Ines asks a question.")
p.char("mira", "worry", "r", x=22, base=128, h=100)
p.char("ines", "ask", "l", x=72, base=148, h=104)
p.caption("Mira counts the blocks.")   # fx1-13 (judge E nb): the count is stated
p.say("mira", "5 blocks! I said 2. I'll erase it!", x=55, y=44, w=50)   # fx1-13 (judge R r13): no idiom   # tp1: beside the faces, Mira's first (higher)
p.say("ines", "Keep it. What did it teach you?", x=47, y=106, w=34)

p = pg.panel(1).bg("bench", zoom=1.0).alt("Mira's Logbook: guess 2 blocks, real 5 blocks. She keeps both numbers.")
p.raw(logbook_page(42, 86, 42, 30, [("guess: 2", MIST), ("real: 5", INK), ("keep both", PLUM)]))
# fx1-11 (judge E r11): Mira keeps both, but reluctantly (her full growth belongs to Arc 3, STORY_BIBLE 3)
p.char("mira", "write", "r", x=20, base=134, h=92)
p.say("mira", "Big can be light! Fine, I'll keep both.", x=58, y=56, w=40)   # fx1-13 (judge E nb); fx1-18 (judge E r18 nb): answers Ines, still reluctant ("Fine")

p = pg.panel(2).bg("mapwall", pan=0.5, zoom=1.0).alt("At the big map. Circle 1 now has a tipped balance drawn in it. Teo squeezes the foil ball: it is mostly air. Pia cheers.")
p.raw(map_circles([(62, 30, 8, "1", "done"), (80, 18, 6, "2", "open")], trail=[(62, 30), (72, 20), (80, 18)], fs=4.3))
p.raw(tipped_balance(62, 31, 0.45))
# tp1: Teo stands on a step stool by the map, so his face (and his bubble, the first) is higher than Pia's
p.raw(f'<rect x="7" y="107" width="28" height="24" rx="1.5" fill="#c98f4f" stroke="{INK}" stroke-width="0.7"/>'
      f'<path d="M7,113 L35,113" stroke="{INK}" stroke-width="0.5"/>')
p.char("teo", "build", "r", x=21, base=108, h=74)
held(p, "cad-foil.svg", 22, 94, 13)
p.char("pia", "cheer", "l", x=72, base=142, h=88)
p.caption("At the big map.")
# fx1-11 (judge D r11): both bubbles moved off the heads so each tail is visible and ends at its speaker's mouth
p.say("teo", "My foil ball is mostly air!", x=P19[0], y=P19[1], w=34)   # Teo's first (higher)
p.say("pia", "Big is not the same as heavy!", x=P19[2], y=P19[3], w=30)

p = pg.panel(3).bg("bench", zoom=1.2).alt("Next time: an old hand whisk from Pia's home, on the bench. Pia turns the handle once and the beaters spin many times. Coil looks up, puzzled.")
p.raw(whisk(62, 104, 1.2))
p.coil("question", x=82, base=110, h=9, face="l")
p.char("pia", "surprised", "r", x=20, base=126, h=78)
p.fx("whirr!", 72, 118, size=5.5, rot=-6, colour=PLUM)
p.caption("Next time: an old hand whisk from Pia's home.")   # fx1-13 (judge R nb); fx1-18 (judges E, H r18 nb): one possessive, ties to circle 2
p.say("pia", "One turn. Lots of spins! How?", x=40, y=62, w=32)   # tp1: beside her face
pg.save(F("comic-5.svg"))
PG5 = pg

# ================================================================ cover, map, stamp, strips, tiles, colouring
pg = ComicPage("Cover", h=160, rows=1, cols=1, first=0)
p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.05).alt("The Hum Room. On the workbench, the balance. Teo holds up a big foil ball, Pia a little salt cap, Mira writes her guess, Signora Ines watches and Coil waits.")
machine(p, "cad-dev-balance.svg", 96, 110, 92)
p.char("pia", "build", "r", x=28, base=170, h=108)
held(p, "cad-saltcap.svg", 29, 146, 10)
p.char("mira", "write", "r", x=71, base=172, h=112)   # fx1-11 (judge D nb): clear of Pia's hearing aid (her LEFT ear)
p.char("teo", "build", "l", x=136, base=172, h=96)
held(p, "cad-foil.svg", 135, 151, 18)
p.char("ines", "stand", "l", x=164, base=166, h=122)
p.coil("wait", x=100, base=108, h=10, face="l")
pg.save(F("cover.svg"))

pg = ComicPage("Mark the map", h=48, rows=1, cols=1, first=0)   # fx1-10: 60 -> 48 mm so page 11 keeps both Try this too bubbles
p = pg.panel(0).bg("mapwall", zoom=1.75).alt("The big map on the Hum Room wall: circle 1 shows a tipped balance; Coil leaves a trail to circle 2. Mira points at circle 1.")
# d12-1 (judge D nb): the trail runs from circle edge to circle edge (never through a circle or over a numeral)
p.raw(map_circles([(116, 30, 9, "1", "open"), (146, 16, 8, "2", "empty"), (166, 34, 7, "3", "empty")],
                  trail=[(124.2, 26.2), (138.8, 19.4)]))
p.raw(f'<path d="M153.5,18.7 Q165,17 169.5,27.9" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="2 2"/>')
p.raw(tipped_balance(116, 31, 0.5))
p.coil("trail", x=136, base=28, h=8)
p.char("mira", "point", "r", x=62, base=58, h=58)
p.char("pia", "cheer", "r", x=28, base=58, h=48)
p.say("mira", "Circle 1 is yours!", x=88, y=20, w=30)   # d12-1 (judge D nb): beside her mouth, short tail
pg.save(F("mapmark.svg"))

# stamp example (map box): worked example + practise circle
pg = ComicPage("Stamp example", w=96, h=36, rows=1, cols=1, first=0, frame=False)
p = pg.panel(0).tint("#ffffff").alt("Example: a circle with a child's drawing of a tipped balance, and Coil's trail going on. An empty dashed circle to practise in.")
p.raw(f'<circle cx="20" cy="16" r="13" fill="#fff8e0" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
p.raw(tipped_balance(20, 17, 0.75))
p.coil("trail", x=42, base=26, h=7)
p.raw(f'<circle cx="74" cy="16" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
p.raw(f'<text x="20" y="34.5" text-anchor="middle" font-family="{FONT}" font-size="4.2" font-weight="800" fill="{INK}">Example</text>'
      f'<text x="74" y="34.5" text-anchor="middle" font-family="{FONT}" font-size="4.2" font-weight="800" fill="{INK}">Practise here</text>')
pg.save(F("stamp.svg"))


def kit():
    """home-kit strip (page 2). d12-1 (HUMAN_DIRECTIVES 12): two groups, NEEDED (the experiment fails without it: the foil
    ball, the salt cap, tape and glue for the salt cap and the coin lid, the two coins in the pointer) and NICE TO HAVE
    (extra test things, recording, storage, the map and colouring). Recording is 'say it or write it'."""
    # fx1-13 (judges B/R r13): salt by teaspoon (the scale is only nice to have), tape length, map on A3 or 2 x A4;
    # three label lines, so the strip is 4 mm taller; labels kept clear of the box borders (judges D/R nb)
    pg = ComicPage("From home: needed and nice to have", h=31, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    # fx1-14 (judge B r14, blocking): the Nice to have box gets a kitchen-scale tile (spec.md §8, 9-12 Logbook p. 8)
    # and the coin tile says the coins are sealed in for good (spec.md §8 Consumed for good); colouring tile says
    # 'coloured pencils or markers' as spec.md §8 does. Ten tiles: each tile is as wide as its widest label line
    # (Avenir Next Demi Bold, 3.9 mm), with equal gaps, so both boxes are filled evenly. Up to four short label lines
    # and icons drawn at 72 % keep about 3 mm between neighbouring labels (strip 1 mm taller).
    # fx1-15 (judge B r15 nb): the cap tile shows the ≥ 30 mm size where families gather items
    need = [("foil,", "30×30", "cm", ""), ("bottle cap", "≥ 30 mm;", "salt: 1½", "teaspoons"), ("tape,", "50 cm;", "white", "glue"),
            ("2 coins,", "sealed in", "forever", "")]
    # fx1-16 (judge B r16, blocking): the adult's scissors (clearing the prints, p. 2) join the kitchen-scale tile, so every
    # tool used is in the kit; (judge R r16 nb) 'your pick' -> 'your own thing', as Try it step 6 says
    nice = [("cork,", "2nd cap,", "your own", "thing"), ("ruler,", "pencil,", "paper", ""), ("kitchen", "scale,", "scissors", "(adult)"),
            ("pot,", "cling", "film", ""), ("journey", "map: A3", "or 2 × A4", ""), ("coloured", "pencils", "or", "markers")]
    lw = [12.2, 19.6, 12.3, 16.2, 16.8, 12.0, 14.6, 9.0, 16.9, 16.1]   # widest label line per tile, mm
    g = (182 - 0.8 - 2.0 - sum(lw)) / 12                                  # 3 + 5 gaps between tiles, 4 box paddings
    xs, cur = [], 0.4 + g
    for i, w in enumerate(lw):
        if i == 4:
            cur += 2.0 + g                                                # close the Needed box, open Nice to have
        xs.append(cur + w / 2)
        cur += w + g
    gx = 0.4 + g + sum(lw[:4]) + 4 * g + 1.2                              # left edge of the Nice to have box + 0.8
    p.raw(f'<rect x="0.4" y="0.4" width="{gx - 1.6:.2f}" height="30.2" rx="2.5" fill="#fff8e0" stroke="{INK}" stroke-width="0.5"/>'
          f'<rect x="{gx + 0.8:.2f}" y="0.4" width="{182 - gx - 1.2:.2f}" height="30.2" rx="2.5" fill="#ffffff" stroke="{MIST}" '
          f'stroke-width="0.5" stroke-dasharray="1.6 1.1"/>'
          f'<text x="3" y="4.6" font-family="{FONT}" font-size="3.9" font-weight="800" fill="{INK}">Needed</text>'
          f'<text x="{gx + 3.4:.2f}" y="4.6" font-family="{FONT}" font-size="3.9" font-weight="800" fill="{INK}">Nice to have</text>')
    for i, lines in enumerate(need + nice):
        x = xs[i]
        y0 = 6.5                                   # icons drawn in y 6.5..17.5, then scaled to 72 % about (x, 6.5)
        p.raw(f'<g transform="translate({x:.2f},6.5) scale(0.72) translate({-x:.2f},-6.5)">')
        if i == 0:
            held(p, "cad-foil.svg", x, y0 + 5.5, 10)
        elif i == 1:
            held(p, "cad-saltcap.svg", x - 3, y0 + 4, 5.5)
            p.raw(f'<path d="M{x + 1},{y0 + 9} Q{x + 5},{y0 + 1} {x + 9},{y0 + 9} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  + "".join(f'<circle cx="{x + 2.6 + (k * 2.1) % 5:.1f}" cy="{y0 + 5 + (k * 1.3) % 3.4:.1f}" r="0.3" fill="{MIST}"/>' for k in range(7)))
        elif i == 2:
            p.prop("prop-tape", x - 9, y0 - 0.5, 11)
            p.raw(f'<rect x="{x + 2.5}" y="{y0 + 1}" width="5" height="9" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<path d="M{x + 3.5},{y0 + 1} L{x + 5},{y0 - 1.5} L{x + 6.5},{y0 + 1} Z" fill="{SKY}" stroke="{INK}" stroke-width="0.4"/>')
        elif i == 3:
            for k in (0, 1):
                cx = x - 3.2 + 6.4 * k
                p.raw(f'<circle cx="{cx:.2f}" cy="{y0 + 5.5}" r="4.2" fill="#e3c35a" stroke="{INK}" stroke-width="0.5"/>'
                      f'<circle cx="{cx:.2f}" cy="{y0 + 5.5}" r="2.6" fill="none" stroke="{INK}" stroke-width="0.35"/>')
        elif i == 4:
            p.raw(f'<rect x="{x - 8}" y="{y0 + 2}" width="9" height="6" rx="1.2" fill="#c8955a" stroke="{INK}" stroke-width="0.5"/>'
                  f'<ellipse cx="{x + 1}" cy="{y0 + 5}" rx="1.2" ry="3" fill="#dcb07a" stroke="{INK}" stroke-width="0.5"/>'
                  f'<ellipse cx="{x + 5.5}" cy="{y0 + 4}" rx="3.4" ry="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<path d="M{x + 2.1},{y0 + 4} L{x + 2.1},{y0 + 7} Q{x + 5.5},{y0 + 8.2} {x + 8.9},{y0 + 7} L{x + 8.9},{y0 + 4}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        elif i == 5:
            p.prop("prop-ruler", x - 7.5, y0 - 1, 11)
            p.prop("prop-pencil", x - 2.5, y0 + 1, 9)
        elif i == 6:                               # fx1-14: kitchen scale (adult, weighs the 8 blocks once)
            p.raw(f'<rect x="{x - 5}" y="{y0 + 3.5}" width="10" height="6.5" rx="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
                  f'<rect x="{x - 3}" y="{y0 + 5.2}" width="6" height="2.8" rx="0.6" fill="#cfe6f5" stroke="{INK}" stroke-width="0.4"/>'
                  f'<path d="M{x - 6},{y0 + 2.2} L{x + 6},{y0 + 2.2}" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>'
                  f'<path d="M{x},{y0 + 2.2} L{x},{y0 + 3.5}" stroke="{INK}" stroke-width="0.6"/>')
        elif i == 7:
            p.prop("prop-cup", x - 6, y0 - 1, 12)
            p.raw(f'<path d="M{x - 5},{y0 + 1.8} Q{x},{y0 - 0.3} {x + 5},{y0 + 1.8} L{x + 5.6},{y0 + 3.5} Q{x},{y0 + 1.5} {x - 5.6},{y0 + 3.5} Z" '
                  f'fill="#cfe6f5" fill-opacity="0.75" stroke="{INK}" stroke-width="0.4"/>')
        elif i == 8:
            p.prop("prop-map", x - 6.5, y0 - 1, 12.5)
        else:
            for k, col in enumerate((CORAL, LEAF, SKY)):
                mx = x - 4 + 4 * k
                p.raw(f'<path d="M{mx},{y0 + 8.6} L{mx},{y0 + 2.5}" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
                      f'<path d="M{mx},{y0 + 8.6} L{mx},{y0 + 3}" stroke="{col}" stroke-width="1.8" stroke-linecap="butt"/>'
                      f'<path d="M{mx - 1.3},{y0 + 3} L{mx},{y0 + 0.2} L{mx + 1.3},{y0 + 3} Z" fill="#f3d2b3" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>')
        p.raw('</g>')
        for k, line in enumerate(lines):
            if line:
                p.raw(f'<text x="{x:.2f}" y="{17.6 + 3.95 * k:.2f}" text-anchor="middle" font-family="{FONT}" font-size="3.9" '
                      f'font-weight="600" fill="{INK}">{line}</text>')
    pg.save(F("kit.svg"))


def facts():
    """cover facts strip: icons from the asset library + short facts (11 pt)"""
    cells = [(["icon-band-6-8"], "ages 6–8 (9–12: Logbook)"), (["icon-difficulty-1"], "easy"),
             (["icon-clock"], "about 35 minutes"), (["icon-print-hours"], "print: about 2.3 h, 70 g"),
             (["arc-1"], "adventure 1: start here"), (["icon-warning"], "grown-up: page 2 first")]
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


def poe():
    """'Look for these' strip (cover): the three predict-observe-explain icons used all year, introduced here.
    Same drawings as the booklet's box icons: plum '?' (Guess first!), eye (Try it), bulb (Why it works)."""
    pg = ComicPage("Look for these all year", h=20, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#f6f1fb")
    p.raw(f'<rect x="0.3" y="0.3" width="181.4" height="19.4" rx="3" fill="none" stroke="{PLUM}" stroke-width="0.6"/>'
          f'<text x="4" y="12" font-family="{FONT}" font-size="4.2" font-weight="800" fill="{INK}">Look for these:</text>')
    x0 = 42
    # 1 predict: plum question mark
    p.raw(f'<circle cx="{x0 + 4}" cy="10" r="5" fill="#ffffff" stroke="{PLUM}" stroke-width="0.8"/>'
          f'<text x="{x0 + 4}" y="12.6" text-anchor="middle" font-family="{FONT}" font-size="7" font-weight="800" fill="{PLUM}">?</text>'
          f'<text x="{x0 + 11}" y="9" font-family="{FONT}" font-size="4.0" font-weight="800" fill="{INK}">Guess first!</text>'
          f'<text x="{x0 + 11}" y="14.6" font-family="{FONT}" font-size="3.9" font-weight="600" fill="{INK}">say what will happen</text>')
    x1 = x0 + 48
    p.raw(f'<g transform="translate({x1 - 1},5) scale(0.42)"><path d="M1 8 Q12 -4 23 8 Q12 20 1 8Z" fill="white" stroke="{INK}" stroke-width="1.6"/>'
          f'<circle cx="12" cy="8" r="4.2" fill="{SKY}"/><circle cx="12" cy="8" r="1.7" fill="{INK}"/></g>'
          f'<text x="{x1 + 11}" y="9" font-family="{FONT}" font-size="4.0" font-weight="800" fill="{INK}">Try it</text>'
          f'<text x="{x1 + 11}" y="14.6" font-family="{FONT}" font-size="3.9" font-weight="600" fill="{INK}">look what happens</text>')
    x2 = x1 + 46
    p.raw(f'<g transform="translate({x2},3) scale(0.6)"><path d="M8 1a6.5 6.5 0 0 0-4 11.6c.8.7 1.2 1.5 1.2 2.4h5.6c0-.9.4-1.7 1.2-2.4A6.5 6.5 0 0 0 8 1z" '
          f'fill="{SUN}" stroke="{INK}" stroke-width="1.3"/><rect x="5" y="16" width="6" height="4" rx="1" fill="#c9ced4" stroke="{INK}" stroke-width="1"/></g>'
          f'<text x="{x2 + 11}" y="9" font-family="{FONT}" font-size="4.0" font-weight="800" fill="{INK}">Why it works</text>'
          f'<text x="{x2 + 11}" y="14.6" font-family="{FONT}" font-size="3.9" font-weight="600" fill="{INK}">say why</text>')
    pg.save(F("poe.svg"))


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def kid(x, y, s, col):
    """a simple round-headed child figure, sitting (x, y = seat)"""
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-13" r="4" fill="#e9c4a0"/>'
            f'<rect x="-3.5" y="-9" width="7" height="9" rx="2" fill="{col}"/>'
            f'<path d="M-2,0 L-3,6 M2,0 L3,6" stroke-width="1.4"/></g>')


def tiles():
    # 1 see-saw: big child near the middle, small child far out: level
    tile("life-seesaw.svg",
         f'<path d="M34,32 L40,22 L46,32 Z" fill="{MIST}"/><rect x="4" y="20" width="72" height="2.4" rx="1" fill="{SUN}"/>'
         + kid(26, 20, 1.15, CORAL) + kid(70, 20, 0.85, SKY)
         # fx1-18 (judges D, M r18 nb): each word sits under its own child, on a bracket from that child to the pivot (x 40)
         + f'<path d="M26,25.5 L26,28 L40,28 L40,25.5 M40,28 L70,28 L70,25.5" fill="none" stroke-width="0.5"/>'
           f'<text x="28.4" y="33.4" text-anchor="middle" font-family="{FONT}" font-size="3.9" '
           f'font-weight="700" fill="{INK}" stroke="none">near</text><text x="57" y="33.4" text-anchor="middle" font-family="{FONT}" font-size="3.9" '
           f'font-weight="700" fill="{INK}" stroke="none">far</text>',
         "A see-saw with a big child near the middle and a small child far out: level.")
    # 2 market balance: fruit against round weights, level
    body = (f'<path d="M40,32 L40,8 M30,32 L50,32" stroke-width="1.4"/><rect x="12" y="7" width="56" height="2" fill="{MIST}"/>'
            f'<path d="M16,9 L12,20 M16,9 L20,20 M64,9 L60,20 M64,9 L68,20" fill="none" stroke-width="0.5"/>'
            f'<path d="M8,20 Q16,26 24,20 Z" fill="#c9ced4"/><path d="M56,20 Q64,26 72,20 Z" fill="#c9ced4"/>'
            f'<circle cx="13" cy="17" r="3" fill="{CORAL}"/><circle cx="18" cy="17.5" r="2.6" fill="{LEAF}"/>'
            f'<rect x="60" y="15" width="4" height="5" fill="{MIST}"/><rect x="65" y="16.5" width="3" height="3.5" fill="{MIST}"/>'
            f'<path d="M38,4 L40,8 L42,4 Z" fill="{SUN}"/>')
    tile("life-scale.svg", body, "A market balance scale: fruit in one pan, metal weights in the other, level.")
    # 3 tower crane: load on the long arm, concrete blocks on the short back arm
    body = (f'<rect x="38" y="6" width="4" height="27" fill="{SUN}"/><path d="M38,10 L42,14 M42,18 L38,22 M38,26 L42,30" fill="none" stroke-width="0.4"/>'
            f'<rect x="10" y="4" width="66" height="2.6" fill="{SUN}"/><rect x="12" y="6.6" width="9" height="7" fill="#c9ced4"/>'
            f'<path d="M66,6.6 L66,20" fill="none" stroke-width="0.5"/><rect x="62" y="20" width="8" height="6" fill="{SKY}"/>'
            f'<path d="M36,33 L44,33" stroke-width="1.4"/>')
    tile("life-crane.svg", body, "A tower crane: a load hangs on its long arm; heavy blocks on the short back arm balance it.")
    # 4 hanging mobile. fx1-11 (judge M r11): drawn so its loads really balance. Three shapes of equal size (equal
    # area, so they read as equal weight). Top bar: pivot x 40; left: a sub-bar with TWO shapes hung 12 from the pivot
    # (2 x 12 = 24); right: ONE shape hung 24 out (1 x 24 = 24): level, and the heavier side sits nearer the middle,
    # as on the see-saw tile. Sub-bar: its two shapes hang 7 either side of its string: level.
    tri = 8.2
    body = (f'<path d="M40,0 L40,6" fill="none" stroke-width="0.5"/><path d="M16,6 L64,6" stroke-width="1"/>'
            f'<circle cx="40" cy="6" r="0.9" fill="{INK}"/>'
            f'<path d="M28,6 L28,13" fill="none" stroke-width="0.5"/><path d="M19,13 L37,13" stroke-width="1"/>'
            f'<circle cx="28" cy="13" r="0.8" fill="{INK}"/>'
            f'<path d="M21,13 L21,21 M35,13 L35,21" fill="none" stroke-width="0.5"/>'
            f'<rect x="18.3" y="21" width="5.4" height="5.4" fill="{LEAF}"/><circle cx="35" cy="24" r="3.05" fill="{SKY}"/>'
            f'<path d="M64,6 L64,21" fill="none" stroke-width="0.5"/>'
            f'<path d="M64,21 L{64 - tri / 2:.1f},{21 + tri * 0.866:.2f} L{64 + tri / 2:.1f},{21 + tri * 0.866:.2f} Z" fill="{SUN}"/>')
    tile("life-mobile.svg", body, "A hanging mobile, level: two equal shapes hang near the middle on the left, one equal shape hangs twice as far out on the right.")


def cad_line_art(name, x, base, h, face_w=0.2, outline_w=1.1, min_size=2.4, min_thick=1.0):
    """fx1-11 (judge D r11): the CAD render as CLOSED line art for the colouring page. Every face keeps its own Ink
    outline (so every region is a closed, colourable shape), the part silhouettes get the character outline weight,
    and specks smaller than min_size (tactile dots, letters) are dropped. x = centre, base = surface under the feet."""
    import re
    t = open(F(name), encoding="utf-8").read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    k = h / vb[3]

    def keep(sub):
        nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", sub)]
        xs, ys = nums[0::2], nums[1::2]
        if not xs:
            return False
        dx, dy = max(xs) - min(xs), max(ys) - min(ys)
        return max(dx, dy) >= min_size and min(dx, dy) >= min_thick

    out = []
    for m in re.finditer(r'<path d="([^"]*)" ([^>]*)/>', t):
        d, attrs = m.group(1), m.group(2)
        subs = [sp.strip() for sp in re.split(r"(?=M)", d) if sp.strip()]
        if 'fill="none"' in attrs:          # part silhouettes: the outline weight of the characters
            out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{outline_w / k:.2f}" stroke-linejoin="round"/>')
            continue
        subs = [sp for sp in subs if keep(sp)]
        if subs:
            out.append(f'<path d="{" ".join(subs)}" fill="#ffffff" stroke="{INK}" stroke-width="{face_w / k:.2f}" '
                       f'stroke-linejoin="round" fill-rule="evenodd"/>')
    # silhouettes last, on top, so no face fill breaks them
    faces = [o for o in out if 'fill="#ffffff"' in o]
    sil = [o for o in out if 'fill="none"' in o]
    w = vb[2] * k
    return (f'<g transform="translate({x - w / 2:.2f},{base - h:.2f}) scale({k:.4f}) translate({-vb[0]:g},{-vb[1]:g})">'
            + "".join(faces + sil) + "</g>")


def pencil_icon(cx, cy, s, rot=0.0):
    """a pencil as line art (find-and-count item): body, sharpened tip, lead, end band"""
    import activities as A
    body = ('<path d="M-4.8,-1.3 L2.4,-1.3 L4.9,0 L2.4,1.3 L-4.8,1.3 Z"/>'
            '<path d="M2.4,-1.3 L2.4,1.3 M-3.6,-1.3 L-3.6,1.3" fill="none"/><path d="M4.1,-0.45 L4.9,0 L4.1,0.45 Z"/>')
    return f'<g transform="translate({cx:.2f},{cy:.2f})">{A._ic(body, s, rot)}</g>'


def block_icon(cx, cy, s, rot=0.0):
    """a snail block as line art, drawn like the printed block (a round flat disc, 3 cm across): top face + rim"""
    import activities as A
    body = ('<path d="M-4.8,-0.6 L-4.8,1.2 A4.8,2.1 0 0 0 4.8,1.2 L4.8,-0.6"/><ellipse cx="0" cy="-0.6" rx="4.8" ry="2.1"/>'
            '<ellipse cx="0" cy="-0.6" rx="1.4" ry="0.6" fill="none"/>')
    return f'<g transform="translate({cx:.2f},{cy:.2f})">{A._ic(body, s, rot * 0.3)}</g>'


DIAL = (37.0, 25.1)   # fx1-19: centre of the pegboard dial in the find-and-count scene (measured from the rendered r19 activity.svg: outer ring r 6.3)


def activity():
    """d12-1 (HUMAN_DIRECTIVES 12, design/PAGE12_ROTATION.md week 1 = C, find and count): the busy Hum Room workshop,
    Mira with her Logbook and Coil on a pot, with blocks, marbles and pencils hidden on the shelves and the
    bench. The child counts each kind (equal units: the adventure's idea) and says which kind there is most of."""
    import activities as A

    def scene(p):
        p.bg("humroom", pan=0.55)
        p.char("mira", "think", "r", x=24, base=106, h=74)   # holds her Logbook; no pencil in hand (it would be a 5th pencil)
        p.char("teo", "look", "l", x=112, base=106, h=66)
        p.prop("prop-cup", 60, 78, 18)
        p.coil("idle", x=69, base=81.5, h=9, face="l")
        # fx1-13 (judges C/D/M r13): the two plain circles on the map board are redrawn as dashed map-station circles
        # (as on the map in the comic), so only the 5 marbles (with their shine) are round solid things to count
        # fx1-19 (judge D r19, blocking): they still read as marbles, so each map circle now carries its station
        # number inside (as on the map in the comic) and a dashed trail joins them; nothing plain and round is left
        p.raw(f'<path d="M101.6,38.9 Q106.5,37.5 107.6,33.6" fill="none" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.2 1"/>')
        for (cx, cy), num in zip(((99.09, 41.94), (109.16, 30.19)), "12"):
            p.raw(f'<circle cx="{cx}" cy="{cy}" r="3.9" fill="#ffffff" stroke="none"/>'
                  f'<circle cx="{cx}" cy="{cy}" r="3.35" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1 0.8"/>'
                  f'<text x="{cx}" y="{cy + 1.45:.2f}" font-family="{FONT}" font-size="4.0" font-weight="800" '
                  f'text-anchor="middle" fill="{INK}">{num}</text>')
        # fx1-19 (judge D r19, blocking): the round dial on the pegboard gets tick marks and a hand, so it reads as a
        # dial, not a marble (centre and radii measured on the humroom background at pan 0.55)
        DX, DY = DIAL
        ticks = "".join(f'M{DX + 4.5 * math.cos(math.radians(a)):.2f},{DY + 4.5 * math.sin(math.radians(a)):.2f} '
                        f'L{DX + 5.6 * math.cos(math.radians(a)):.2f},{DY + 5.6 * math.sin(math.radians(a)):.2f} '
                        for a in range(-90, 270, 30))
        p.raw(f'<circle cx="{DX}" cy="{DY}" r="6.9" fill="#ffffff" stroke="none"/><circle cx="{DX}" cy="{DY}" r="6.2" fill="#ffffff" stroke="{INK}" stroke-width="0.8"/>'
              f'<path d="{ticks}" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>'
              f'<path d="M{DX},{DY} L{DX + 2.6:.2f},{DY - 3.0:.2f}" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>'
              f'<circle cx="{DX}" cy="{DY}" r="0.8" fill="{INK}"/>')

    # fx1-16 (figure audit, judge D r16 nb): keep the hidden things off the hanging scissors, whose round finger rings
    # could be counted as marbles (avoid box (48, 5, 14, 35)); also off the ruler, hook, bottle, '?', lamp and the two dashed map circles (no overlaps)
    A.find_and_count(F("activity.svg"), scene,
                     [A.Item(block_icon, 7, "blocks", size=8), A.Item("marble", 5, "marbles", size=6.5),
                      A.Item(pencil_icon, 4, "pencils", size=9)],
                     h=104, seed=3, avoid=[(56, 74, 26, 34), (29, 17, 16, 16), (48, 5, 14, 35), (4, 12, 12, 33), (17, 10, 10, 26), (64, 12, 10, 28), (31, 38, 12, 16), (41, 50, 16, 10), (94, 37, 10, 10), (104, 25, 10, 10)], title="Find and count",
                     task="find the blocks, marbles and pencils hidden in the Hum Room and count each kind; which kind has the most")


facts()
poe()
kit()
tiles()
activity()

# d12-1 (HUMAN_DIRECTIVES 12): name lint over the five story pages, then the page-2 Who's who strip from the drawn cast
from comic import check_names  # noqa: E402
from whoswho import whoswho  # noqa: E402
CAST = check_names([(3, PG1), (4, PG2), (5, PG3), (9, PG4), (10, PG5)])
whoswho(CAST, F("whoswho.svg"))
print("comic pages written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
