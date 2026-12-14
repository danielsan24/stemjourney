#!/usr/bin/env python3
"""MC-2 story panels, composed from design/style/assets.svg (no characters redrawn).
Simple props (cams, the paper bird, the noticeboard, the trolley) are basic shapes in palette colours."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from panel import Panel, windup_bird, INK  # noqa: E402

W = 182
SUN, CORAL, SKY, LEAF, PLUM, MIST = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3", "#59636e"


def snail_cam(cx, cy, s=1.0, rot=0):
    pts = []
    for k in range(61):
        th = 2 * math.pi * k / 60 * 0.995
        r = (14 + 16 * th / (2 * math.pi)) * s * 0.42
        pts.append(f"{cx + r * math.cos(th + math.radians(rot)):.2f},{cy - r * math.sin(th + math.radians(rot)):.2f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{SUN}" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
            f'<rect x="{cx - 1.6 * s:.2f}" y="{cy - 1.6 * s:.2f}" width="{3.2 * s:.2f}" height="{3.2 * s:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def snail_arrow(cx, cy, s=1.0, rot=0, k=1.0):
    """the snail cam's through-cut arrow (mc_2.cam_snail: _arrow_cut(r 19, 300 deg, 13 x 2.6, head 6), clockwise in the
    cam's top view = forward seen from the crank side). CAD angles are measured from the CAD step (22.5 deg); here the step
    is at rot, so the arrow sits at rot + 277.5 deg. k enlarges the arrow about its own centre (k=1: true CAD size)."""
    m = 0.42 * s
    a = math.radians(rot + 300 - 22.5)
    acx, acy = 19.0 * math.cos(a), 19.0 * math.sin(a)
    tx, ty = math.sin(a), -math.cos(a)          # clockwise tangent (y up)
    nx, ny = -ty, tx
    L, w, hd = 13.0 * k, 2.6 * k, 6.0 * k
    hl = hd * 0.8
    pts = [(acx + u * tx + v * nx, acy + u * ty + v * ny) for (u, v) in
           ((-L / 2, -w / 2), (L / 2 - hl, -w / 2), (L / 2 - hl, -hd / 2), (L / 2, 0), (L / 2 - hl, hd / 2), (L / 2 - hl, w / 2), (-L / 2, w / 2))]
    d = " ".join(f"{cx + m * x:.2f},{cy - m * y:.2f}" for x, y in pts)
    return f'<polygon points="{d}" fill="#ffffff" stroke="{INK}" stroke-width="0.35" stroke-linejoin="round"/>'


def follower(x, y_tip, h):
    return (f'<rect x="{x - 2:.2f}" y="{y_tip - h:.2f}" width="4" height="{h:.2f}" rx="2" fill="{CORAL}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x - 4:.2f}" y="{y_tip - h - 3:.2f}" width="8" height="4" fill="{CORAL}" stroke="{INK}" stroke-width="0.6"/>')


def paper_bird(x, y, s=1.0, wings=1):
    w = "".join(f'<path d="M{x - 2 + 3 * i:.2f},{y - 1:.2f} l-6,-7 l8,4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' for i in range(wings))
    return (f'<g transform="translate(0,0)"><ellipse cx="{x}" cy="{y}" rx="{7 * s}" ry="{4.5 * s}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="{x + 7 * s}" cy="{y - 3 * s}" r="{3 * s}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M{x + 9.8 * s},{y - 3 * s} l3,0.8 l-3,0.9 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{x + 7.6 * s}" cy="{y - 3.6 * s}" r="0.6" fill="{INK}"/>' + w + "</g>")


# 1 Hook: the wind-up bird in the lobby has stopped nodding: the funny wheel in its base is GONE (the window is empty and
# the little rod hangs down on nothing). The children find out which cam makes 'wait, then nod' and fix it in the return.
p = Panel(W, 72, "stair")
p.raw(f'<rect x="58" y="52" width="40" height="4" fill="#b98a55" stroke="{INK}" stroke-width="0.6"/>')   # lobby shelf
p.raw(windup_bird(78, 28, 1.0))
p.raw(f'<ellipse cx="78" cy="47" rx="6.2" ry="3.9" fill="#3b3040" stroke="{INK}" stroke-width="0.6"/>'    # empty window
      f'<path d="M78,42.2 L78,49.6" stroke="{CORAL}" stroke-width="1.4" stroke-linecap="round"/>')
p.use("teo-point", x=2, y=16, h=56)
p.use("pia-build", x=94, y=16, h=56)
p.use("ines-ask", x=132, y=16, h=56)
p.use("coil-question", x=60, y=58, h=12)
p.bubble("Which wheel made it nod?", x=1, y=2, w=54, tail=(26, 22), size=4.6)
p.bubble("Five wings! And a hat, just in case!", x=58, y=1, w=58, tail=(116, 24), size=4.6)
p.bubble("It only goes round. What makes the rod go up?", x=119, y=1, w=62, tail=(150, 24), size=4.6)
p.save(os.path.join(HERE, "hook.svg"))

# 2 Oops: Teo cranks the snail the wrong way and it jams
p = Panel(W, 76, "room")      # printed beside its text, about 0.58 x: bubbles at 7.4 units = about 4.3 mm (12 pt)
p.use("teo-surprised", x=2, y=27, h=48)
p.raw(f'<rect x="56" y="43" width="34" height="3" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/>')
p.raw(follower(73, 56, 13))
p.raw(snail_cam(73, 64, 0.8, rot=80))
p.raw(snail_arrow(73, 64, 0.8, rot=80, k=1.4))   # its cut-out arrow: forward is clockwise, opposite to Teo's cranking
p.raw(f'<text x="36" y="72" font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="7" font-weight="800" fill="{CORAL}">CLUNK!</text>')
p.use("pia-point", x=88, y=27, h=48)
p.use("mira-point", x=130, y=27, h=48)
p.bubble("It's stuck!", x=1, y=1, w=44, tail=(22, 30), size=7.4)
p.bubble("A bigger handle, to force it!", x=48, y=1, w=63, tail=(104, 33), size=7.4, lines=["A bigger handle,", "to force it!"])
p.bubble("Look, a little arrow! Turn it the other way.", x=114, y=1, w=66, tail=(150, 33), size=7.4, lines=["Look, a little", "arrow! Turn it", "the other way."])
p.save(os.path.join(HERE, "oops.svg"))

# 3 Story return (printed beside the return text, about 0.55 x: bubbles at 7.2 units = about 11 pt): the cam machine with
# the EGG cam and Pia's one-wing paper bird taped to the follower (a CAD render from make_figs.py: run that first), nodding
FIG_TMP = os.path.join(HERE, "..", "..", "..", "scratch", "MC-2", "fig_tmp")


def nest(path, x, y, h):
    import re
    t = open(path).read()
    vb = [float(v) for v in re.search(r'viewBox="([-0-9. ]+)"', t).group(1).split()]
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    w = h * vb[2] / vb[3]
    return f'<svg x="{x}" y="{y}" width="{w:.2f}" height="{h}" viewBox="{" ".join(str(v) for v in vb)}">{inner}</svg>', w


p = Panel(W, 68, "stair")
m, mw = nest(os.path.join(FIG_TMP, "return_machine.svg"), 58, 3, 62)
p.raw(m)
# the egg cam close-up (seen from the crank side: the cam is nearly edge-on in the machine view), leader to the cam
import re as _re
_t = open(os.path.join(FIG_TMP, "return_machine.svg")).read()
_vb = [float(v) for v in _re.search(r'viewBox="([-0-9. ]+)"', _t).group(1).split()]
_ex, _ey = [float(v) for v in _re.search(r"<!--EGG ([-0-9.]+) ([-0-9.]+)-->", _t).groups()]
_k = 62 / _vb[3]
EX, EY = 58 + (_ex - _vb[0]) * _k, 3 + (_ey - _vb[1]) * _k
CX, CY, CR = 116.0, 46.0, 10.5
e, ew = nest(os.path.join(FIG_TMP, "return_egg.svg"), 0, 0, 2 * CR * 0.82)
p.raw(f'<line x1="{EX:.2f}" y1="{EY:.2f}" x2="{CX - CR:.2f}" y2="{CY:.2f}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
      f'<circle cx="{CX}" cy="{CY}" r="{CR}" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
      f'<g transform="translate({CX - ew / 2:.2f},{CY - CR * 0.82:.2f})">{e}</g>')
p.raw(f'<rect x="138" y="24" width="42" height="3" fill="#b98a55" stroke="{INK}" stroke-width="0.6"/>')     # lobby shelf
p.raw(windup_bird(160, 5.5, 0.75))
p.raw(f'<path transform="translate(160,19.75) scale(0.62)" d="M-5.2,1.6 C-5.2,-1.4 -2.8,-2.6 0,-2.6 C3,-2.6 4.8,-1.2 4.4,0.9 '
      f'C4,3.2 0.6,3.6 -1.6,3.5 C-3.8,3.4 -5.2,2.8 -5.2,1.6 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>')   # its new egg wheel
p.raw(f'<path d="M175,4 L175,14" stroke="{INK}" stroke-width="0.9"/><path d="M173,6 L175,3 L177,6 Z M173,12 L175,15 L177,12 Z" fill="{INK}"/>')
p.use("mira-write", x=0, y=26, h=41)
p.use("pia-build", x=27, y=26, h=41)
p.use("teo-cheer", x=134, y=27, h=40)
p.bubble("One wing is enough!", x=1, y=1, w=54, tail=(40, 27), size=7.2)
p.save(os.path.join(HERE, "return.svg"))

# 4 Stamp: worked example and practice circle
p = Panel(132, 50, "plain", floor=0)      # printed beside the stamp text, about 75 mm wide: labels 7 units = about 4 mm
p.raw(f'<circle cx="30" cy="22" r="16" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>')
p.raw(snail_cam(30, 27, 0.8, rot=0))
p.raw(f'<path d="M30,6 L30,16" stroke="{INK}" stroke-width="0.9"/><path d="M28,8 L30,5 L32,8 Z M28,14 L30,17 L32,14 Z" fill="{INK}"/>')
p.label("Example", 30, 46.5, size=7, anchor="middle")
p.use("coil-trail", x=50, y=16, h=16)
p.raw(f'<circle cx="104" cy="22" r="16" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>')
p.label("Practise here", 104, 46.5, size=7, anchor="middle")
p.save(os.path.join(HERE, "stamp.svg"))

# 5 Next pull: the delivery trolley with a lumpy rounded-triangle wheel
p = Panel(W, 56, "outdoor")
p.raw(f'<rect x="84" y="14" width="30" height="24" fill="#b98a55" stroke="{INK}" stroke-width="0.7"/>'
      f'<path d="M84,26 L114,26" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M80,38 L118,38 L118,41 L80,41 Z" fill="{MIST}" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M80,38 L74,12" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
      f'<circle cx="112" cy="46" r="5" fill="{INK}"/><circle cx="112" cy="46" r="1.4" fill="#ffffff"/>')
cx, cy, R = 88.0, 46.0, 5.6   # Reuleaux-like lumpy wheel
pts = []
for k in range(3):
    a0 = math.radians(90 + 120 * k)
    for j in range(9):
        a = a0 - math.radians(30) + math.radians(60) * j / 8
        ox, oy = cx - R * 0.58 * math.cos(a0), cy + R * 0.58 * math.sin(a0)
        pts.append(f"{ox + R * 1.15 * math.cos(a):.2f},{oy - R * 1.15 * math.sin(a):.2f}")
p.raw(f'<polygon points="{" ".join(pts)}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="1.4" fill="#ffffff"/>')
p.raw(f'<text x="122" y="11" font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="8" font-weight="800" fill="{CORAL}">bump!</text>')
p.use("coil-question", x=124, y=40, h=12)
p.use("mira-surprised", x=10, y=6, h=48)
p.bubble("Why does that wheel go bump?", x=36, y=1, w=52, tail=(33, 21), size=6.2)
p.save(os.path.join(HERE, "nextpull.svg"))
print("panels written")

import alt_text  # noqa: E402
alt_text.apply(HERE)
