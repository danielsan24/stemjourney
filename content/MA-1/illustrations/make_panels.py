#!/usr/bin/env python3
"""MA-1 story panels, composed from design/style/assets.svg (no characters redrawn).
Simple props (the delivery trolley, rounded triangles, the book of bus manuals, the washing basket) are drawn
inline with basic shapes in palette colours. Speech bubbles sit above the heads; tails point to the side of
the speaker's head, never across a face."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from panel import Panel as _Panel, INK  # noqa: E402


class Panel(_Panel):
    """panel.Panel with a clip-path id unique to the file: the booklet inlines every SVG into one HTML page,
    so the shared id "pc" made later panels use the first panel's clip rectangle (and lose their bottom)."""
    def save(self, out):
        r = super().save(out)
        tag = "pc-" + os.path.splitext(os.path.basename(out))[0]
        s = open(out, encoding="utf-8").read().replace('id="pc"', f'id="{tag}"').replace("url(#pc)", f"url(#{tag})")
        open(out, "w", encoding="utf-8").write(s)
        return r

W = 182
SKY, LEAF, SUN, CORAL, PLUM, MIST = "#2f6fb0", "#2e8b57", "#e0a100", "#d4553a", "#7a4fa3", "#59636e"


def reuleaux(cx, cy, r, rot=0.0, fill=SUN, sw=0.7, hub=True, spokes=False):
    """sharp Reuleaux triangle, centre (cx, cy), centre-to-corner r (constant width r * sqrt 3)."""
    a = r * math.sqrt(3)
    V = [(cx + r * math.cos(math.radians(rot - 90 + 120 * k)), cy + r * math.sin(math.radians(rot - 90 + 120 * k))) for k in range(3)]
    d = f"M{V[0][0]:.2f},{V[0][1]:.2f} " + " ".join(f"A{a:.2f},{a:.2f} 0 0 1 {V[k][0]:.2f},{V[k][1]:.2f}" for k in (1, 2, 0)) + " Z"
    s = f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if spokes:   # end-on view of the printed roller: a thin rim, a hollow tube with three spokes to the hub
        ri = 0.74 * r
        Vi = [(cx + ri * math.cos(math.radians(rot - 90 + 120 * k)), cy + ri * math.sin(math.radians(rot - 90 + 120 * k))) for k in range(3)]
        di = f"M{Vi[0][0]:.2f},{Vi[0][1]:.2f} " + " ".join(f"A{ri * math.sqrt(3):.2f},{ri * math.sqrt(3):.2f} 0 0 1 {Vi[k][0]:.2f},{Vi[k][1]:.2f}" for k in (1, 2, 0)) + " Z"
        s += f'<path d="{di}" fill="#fbf3dc" stroke="{INK}" stroke-width="{sw * 0.6}" stroke-linejoin="round"/>'
        s += "".join(f'<path d="M{cx:.2f},{cy:.2f} L{x:.2f},{y:.2f}" stroke="{fill}" stroke-width="{r * 0.2:.2f}" stroke-linecap="round"/>' for x, y in Vi)
    if hub:
        s += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.22:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="{sw * 0.8}"/>'
    return s


def wheel(cx, cy, r, fill=CORAL):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.3:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def trolley(x, y, s=1.0, tilt=-4):
    """delivery trolley: a box on a frame, one round wheel and one lumpy rounded-triangle wheel."""
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({tilt},20,20)" stroke-linejoin="round">'
            f'<rect x="0" y="4" width="30" height="20" rx="1.5" fill="#b98a55" stroke="{INK}" stroke-width="0.7"/>'
            f'<path d="M3,10 h24 M3,16 h24" stroke="#8a6438" stroke-width="0.6"/>'
            f'<path d="M30,24 L36,-6 L40,-6" fill="none" stroke="{MIST}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<rect x="-1" y="24" width="33" height="2.4" fill="{MIST}" stroke="{INK}" stroke-width="0.5"/>'
            + wheel(6, 31, 5.5, MIST) + reuleaux(26, 31.5, 6.4, rot=20, fill=MIST) + "</g>")


def bump_marks(x, y):
    return (f'<path d="M{x},{y} q2,-3 4,0 q2,3 4,0 M{x},{y + 4} q2,-3 4,0 q2,3 4,0" fill="none" stroke="{INK}" '
            f'stroke-width="0.6" stroke-linecap="round"/>')


def bump_ticks(x, y):
    """r7 (judge C): plain up-down motion marks (short vertical ticks), no drawn wave, so the C/D guess stays open"""
    return "".join(f'<path d="M{x + 3.2 * k:.1f},{y - h:.1f} v{2 * h:.1f}" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>'
                   for k, h in enumerate((1.6, 2.6, 1.6)))


def book_stack(x, y, w=34, h=9, fill=LEAF, label=True, fs=3.4):
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>'
         f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{h - 4}" rx="0.6" fill="#f6f1e4" stroke="{INK}" stroke-width="0.4"/>')
    if label:
        s += (f'<text x="{x + w / 2}" y="{y + h / 2 + 1.3}" text-anchor="middle" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
              f'font-size="{fs}" font-weight="700" fill="{INK}">BUS</text>'
              + f'<path d="M{x + 1},{y + h} h{w - 2}" stroke="{INK}" stroke-width="0.3"/>')
    return s


# 1 Hook: the bumping trolley; the scrap-bin triangles; Ines's question
p = Panel(W, 62, "room")
p.raw(trolley(6, 27, 0.95))
p.raw(bump_ticks(-0.5, 56) + bump_ticks(35, 55))
p.use("teo-point", x=48, y=16, h=44)
for k, (cx, rot) in enumerate(((103, 0), (111, 30), (119, 12))):
    p.raw(reuleaux(cx, 56, 4.6, rot, sw=0.5, spokes=True))   # the printed rollers: spoked tubes, end-on
p.use("ines-ask", x=128, y=16, h=44)
p.raw(book_stack(133, 38, w=22, h=11, fs=4.0))   # a thick, heavy book of bus notes
p.use("coil-question", x=95, y=40, h=10)
p.bubble("Useless. They're not round!", x=50, y=1, w=46, tail=(64, 19))
p.bubble("Will they roll?", x=134, y=3, w=40, tail=(146, 18))
p.label("bump! bump!", 4, 24, size=4.0, color=INK)
p.save(os.path.join(HERE, "hook.svg"))

# 2 The expected failure: Pia's pencil wheel goes bump-bump-bump
p = Panel(W, 70, "room")
p.use("pia-build", x=4, y=16, h=52)
p.raw(f'<path d="M36,60 L68,58" stroke="{LEAF}" stroke-width="2.2" stroke-linecap="round"/>' + reuleaux(60, 58, 6.5, rot=8, fill=SUN))
p.raw(bump_marks(70, 64) + bump_marks(80, 60))
p.use("teo-surprised", x=88, y=16, h=52)
p.use("ines-ask", x=130, y=16, h=52)
p.bubble("A wheel for the trolley!", x=2, y=2, w=50, tail=(20, 20))
p.bubble("Where is its middle when a corner points up?", x=110, y=2, w=70, tail=(150, 20))
p.save(os.path.join(HERE, "oops.svg"))

# 3 Story Return: a note for the delivery rider
p = Panel(W, 52, "room")
p.use("mira-write", x=2, y=13, h=38)
p.raw(f'<g transform="translate(55,21)"><rect x="0" y="0" width="48" height="26" rx="1.5" fill="#fffdf6" stroke="{INK}" stroke-width="0.6"/>'
      + reuleaux(8, 10.5, 4.2, fill=SUN, hub=False)
      + f'<path d="M3,3.5 h10" stroke="{INK}" stroke-width="0.8"/>'
      f'<text x="16" y="12" font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="4.2" font-weight="700" fill="{INK}">good roller</text>'
      f'<path d="M3,20 q2,-3 4,0 q2,3 4,0 q2,-3 4,0" fill="none" stroke="{INK}" stroke-width="0.7"/>'
      f'<text x="17" y="21.5" font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="4.2" font-weight="700" fill="{INK}">bad wheel</text></g>')
p.use("teo-cheer", x=106, y=13, h=38)
p.use("pia-stand", x=144, y=13, h=38)
p.bubble("Good roller, bad wheel!", x=2, y=2, w=58, tail=(22, 15))
p.bubble("The middle goes up and down!", x=94, y=2, w=60, tail=(124, 15))
p.save(os.path.join(HERE, "return.svg"))

# 4 Stamp: worked example + practice circle
p = Panel(W, 46, "plain", floor=0)
p.raw(f'<circle cx="30" cy="21" r="15.5" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
      + reuleaux(25, 24, 6.0, fill=SUN, hub=True)
      + f'<path d="M16,13 h19" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>'
      f'<path d="M36,26 q1.5,-3 3,0 q1.5,3 3,0" fill="none" stroke="{INK}" stroke-width="1.0" stroke-linecap="round"/>')
p.label("Example", 30, 43, size=5.0, anchor="middle")
p.use("coil-trail", x=50, y=14, h=18)
p.raw(f'<circle cx="112" cy="21" r="15.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>')
p.label("Practise here, then draw on the map", 112, 43, size=5.0, anchor="middle")
p.use("teo-cheer", x=146, y=3, h=42)
p.save(os.path.join(HERE, "stamp.svg"))

# 5 Next Pull: a basket of washing goes up on a rope over a little wheel, with Coil inside
p = Panel(W, 43, "outdoor")
p.raw(f'<rect x="96" y="0" width="86" height="12" fill="#e6dccb" stroke="{INK}" stroke-width="0.6"/>'      # balcony
      f'<path d="M96,12 h86" stroke="{INK}" stroke-width="0.8"/>'
      + "".join(f'<path d="M{100 + 8 * k},0 v12" stroke="{MIST}" stroke-width="0.8"/>' for k in range(11))
      + f'<path d="M118,12 v4" stroke="{INK}" stroke-width="0.8"/>'
      + wheel(118, 20, 4.2, MIST)
      + f'<path d="M113.8,20 V34 M122.2,20 V43" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M103,34 h22 l-3,9 h-16 Z" fill="#c8a165" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
      f'<path d="M106,37.5 h16 M107,40.5 h14" stroke="#8a6438" stroke-width="0.5"/>'
      f'<path d="M106,34 q2,-5 6,-3 q3,-4 7,0" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
p.use("coil-surprised", x=110, y=23, h=9)
p.use("pia-surprised", x=2, y=9, h=33)
p.use("mira-think", x=44, y=9, h=33)
p.bubble("How can a little wheel help?", x=77, y=3, w=35, tail=(70, 20))
p.save(os.path.join(HERE, "nextpull.svg"))
print("panels written")
