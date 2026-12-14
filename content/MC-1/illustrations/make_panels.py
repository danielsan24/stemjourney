#!/usr/bin/env python3
"""MC-1 story panels, composed from design/style/assets.svg (no characters redrawn). Props (the whisk with its
two gears, the paper flag) are simple shapes drawn here; the gear board in the oops panel is the CAD render from
make_figs.py (scratch/MC-1/fig_tmp/oops-board.svg), so run make_figs.py first."""
import math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from panel import Panel, windup_bird, INK  # noqa: E402
FONT = 'font-family="Avenir Next, Helvetica, Arial, sans-serif"'


def gear_shape(cx, cy, r, n, fill):
    """a flat cartoon gear: n teeth on radius r, a hub hole"""
    pts = []
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4)
        rr = r + (1.2 if (i % 4) in (1, 2) else 0.0)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.25:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')


def whisk(x, y, s=1.0, flag=False):
    """Grandma's hand whisk, side view: grip on top, a big gear (18 teeth) turned by a crank handle, meshing with a
    small gear (6 teeth: 3 to 1, like the 45 and 15 the child builds) that spins the two beaters. (x, y) = top of the grip."""
    g = [f'<g transform="translate({x},{y}) scale({s})" stroke-linejoin="round">',
         f'<rect x="-2.5" y="0" width="5" height="10" rx="2" fill="#2e8b57" stroke="{INK}" stroke-width="0.7"/>',
         f'<rect x="-1" y="9" width="2" height="30" fill="#c9ced4" stroke="{INK}" stroke-width="0.5"/>',
         gear_shape(-6.5, 17, 7.5, 18, "#e0a100"),
         f'<path d="M-6.5,17 L-16,17 L-16,12" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>',
         f'<rect x="-18" y="7" width="4" height="6" rx="1.5" fill="#7a4fa3" stroke="{INK}" stroke-width="0.6"/>',
         gear_shape(1.95, 25.1, 3.0, 6, "#d4553a"),
         f'<path d="M-3.5,38 q-4,9 0,13 q4,-4 0,-13 M3.5,38 q-4,9 0,13 q4,-4 0,-13" fill="#c9ced4" stroke="{INK}" stroke-width="0.6"/>']
    if flag:
        g.append(f'<rect x="3.6" y="41" width="7" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    g.append("</g>")
    return "".join(g)


def nest_file(path, x, y, w, h):
    t = open(path).read()
    vb = [float(v) for v in re.search(r'viewBox="([-\d. ]+)"', t).group(1).split()]
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    f = min(w / vb[2], h / vb[3]); pw, ph = vb[2] * f, vb[3] * f
    rel = os.path.relpath(os.path.join(ROOT, "design", "style", "assets.svg"), HERE)
    inner = re.sub(r'href="[^"]*assets\.svg', f'href="{rel}', inner)
    return (f'<svg x="{x + (w - pw) / 2:.2f}" y="{y + (h - ph) / 2:.2f}" width="{pw:.2f}" height="{ph:.2f}" '
            f'viewBox="0 0 {vb[2]:.2f} {vb[3]:.2f}">{inner}</svg>')


def prop_label(t, x, y, size=4.2):
    return (f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="700" fill="{INK}" text-anchor="middle" '
            f'stroke="#ffffff" stroke-width="1.2" paint-order="stroke">{t}</text>')


W = 182
# 12-page comic format (cv2): the hook, oops, return and next-pull panels are now comic panels (make_comic.py);
# only the stamp example is drawn here.
# Stamp (prints about 100 mm wide beside its text: labels >= 11 pt)
p = Panel(94, 49, "plain", floor=0)     # fx2-10: 104 -> 86 wide (same label size), so the map text column is wider
p.raw(f'<circle cx="22" cy="22" r="15" fill="#fff8e6" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>'
      f'<circle cx="17" cy="22" r="8" fill="#e0a100" stroke="{INK}" stroke-width="0.9"/>'
      f'<circle cx="29" cy="22" r="4" fill="#d4553a" stroke="{INK}" stroke-width="0.9"/>'
      f'<path d="M11,15.5 A10,10 0 0 1 21.5,12.2" fill="none" stroke="{INK}" stroke-width="1.1"/>'
      f'<path d="M24.2,13.6 L20.4,10.3 L20.6,14.4 Z" fill="{INK}" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>'
      f'<path d="M25.6,27.8 A6,6 0 0 0 33.2,27.4" fill="none" stroke="{INK}" stroke-width="1.1"/>'
      f'<path d="M35.0,24.9 L31.4,26.0 L34.2,28.9 Z" fill="{INK}" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round"/>')
# judge D r10 (fx2-10): the example shows every part of the instruction: one tick for each turn counted (3)
p.raw("".join(f'<path d="M{x},31.4 L{x},35.2" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/>' for x in (21.5, 24.3, 27.1)))
p.label("Example", 22, 42, size=5.0, anchor="middle")
p.use("coil-trail", x=37.5, y=23, h=10)
p.raw(f'<circle cx="70" cy="20" r="15" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2 1.4"/>')
p.label("Practise here,", 70, 40, size=5.0, anchor="middle")
p.label("then on the map", 70, 46.0, size=5.0, anchor="middle")
p.save(os.path.join(HERE, "stamp.svg"))

sys.path.insert(0, HERE)
import alt_text  # noqa: E402
alt_text.apply()
print("panels written")
