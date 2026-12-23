#!/usr/bin/env python3
"""MC+2 comic script (14-page booklet: tools/booklet_format.py MC+2; guide design/COMIC_HOWTO.md).

20 panels: part 1 = panels 1-12 (booklet pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, the facts strip,
the who's who strip, the map picture, the four everyday tiles and the page-14 activity (type F, finish the drawing).
The device, the gears, the bar and the handle are the CAD renders of make_comic_figs.py (run it first).

Characters: library symbols (p.char), or person(): the same drawing code of design/style/build_assets.py with the arms aimed at
a point of the picture (a hand that really lies on the knob, the board's back edge, a page). Never mirrored; Pia's hearing
aid stays on her LEFT ear.

Held in every panel (script.md): the board's pointer is nearest the reader; at 0 the bar sticks out to the right; when a knob
turns, Signora Ines holds the board flat at its back edge; the children's fingers stay outside the cupboard's cover. Before
page 11 no gear is in a hole, the small gear and the bar are never meshed, and no reading other than 0 can be seen.

Run: .venv/bin/python content/MC+2/illustrations/make_comic.py
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path[:0] = [os.path.join(ROOT, "tools"), os.path.join(ROOT, "design", "style")]
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg, cap_w  # noqa: E402
import build_assets as BA  # noqa: E402  (drawing functions only; nothing is written)

F = lambda n: os.path.join(HERE, n)
REL = "../../../design/style/assets.svg"
WOOD, WOOD_D, WOOD_L = "#c99a5e", "#a97b46", "#dcb67f"
CUP, CUP_D, CUP_L = "#9a6b43", "#7c5333", "#b07f55"       # the old tool cupboard
BRASS, BRASS_D = "#d9b04c", "#a9822b"
IRON, IRON_D = "#8b959f", "#5d6670"
PAPERC = "#fffdf6"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)
ANCH = json.load(open(F("cad-anchors.json")))


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


# ---------------------------------------------------------------- characters with aimed arms
_OFF = [False]


def _mute(name):
    f = getattr(BA, name)

    def g(*a, **k):
        return "" if _OFF[0] else f(*a, **k)
    return f, g


LIMB, BA.limb = _mute("limb")
HAND, BA.hand = _mute("hand")
IK, _paths = BA.ik, BA.arm_paths


def _ik_ines(*a):           # Signora Ines's arms start with ik(): from there on her own arms are left out
    _OFF[0] = True
    return IK(*a)


def _paths_off(*a):         # the children's arms start with arm_paths()
    _OFF[0] = True
    return [(100, 120)] * 3, [(100, 120)] * 3


for _m, _src in (("smile", "stand"), ("open", "talk"), ("hmm", "think"), ("cheer", "cheer"), ("O", "surprised"), ("grin", "build"), ("focus", "write")):
    BA.MOODS["x-" + _m] = _m
WHO = {"mira": dict(sl=(83, 101), sr=(117, 101), L=40, skin=BA.SKIN_MIRA, r=5.8), "teo": dict(sl=(86, 121), sr=(114, 121), L=34, skin=BA.SKIN_TEO, r=5.4),
       "pia": dict(sl=(84, 105), sr=(116, 105), L=38, skin=BA.SKIN_PIA, r=5.8), "ines": dict(sl=(80, 84), sr=(120, 84), L=46, skin=BA.SKIN_INES, r=5.8)}
HEAD = {"mira": ((100, 60, 30), (100, 73), 5.0), "teo": ((100, 84, 30), (100, 100.5), 5.0), "pia": ((100, 64, 31), (100, 79.4), 5.0), "ines": ((100, 46, 25), (100, 61), 4.0)}


class Person:
    """a character of the library without arms; arm() draws each arm to a point of the panel, so a table or a device can be drawn between
    the body and the hands"""

    def __init__(self, p, who, x, base, h, mood="smile", face=None, brow=None, looker=True):
        self.p, self.who, self.k, self.x0, self.y0 = p, who, h / 200.0, x - h / 2.0, base - 190 * h / 200.0
        g = {"l": -1, "r": 1}.get(face, 0)
        BA.ik, BA.arm_paths = (_ik_ines, _paths) if who == "ines" else (IK, _paths_off)
        mg = BA.magnifier_on_string
        if not looker:                  # Teo has the Looker in his hand
            BA.magnifier_on_string = lambda *a, **k: ""
        try:
            pose = ("talk" if mood in ("open", "cheer") else "stand") if who == "ines" else "x-" + mood
            s = BA.with_gaze(g, getattr(BA, who), pose)
        finally:
            _OFF[0] = False
            BA.ik, BA.arm_paths, BA.magnifier_on_string = IK, _paths, mg
        if who == "ines" and brow:      # one eyebrow up
            fx = 100 + g * 4
            s += f'<path d="M{fx - 12},43 q4,-2 7,0 M{fx + 5},39 q4,-4 8,-1" fill="none" stroke="{INK}" stroke-width="2"/>'
        self.g = f'<g transform="translate({self.x0:.2f},{self.y0:.2f}) scale({self.k:.4f})" stroke-linecap="round" stroke-linejoin="round">'
        p.raw(self.g + s + "</g>")
        (hx, hy, hr), (mx, my), gd = HEAD[who]
        q = lambda a, b: (self.x0 + a * self.k, self.y0 + b * self.k)
        faces = [(*q(hx + g * gd * 0.6, hy), hr * self.k)]
        if who == "teo":
            faces.append((*q(100, 58), 42 * self.k))
        self.mouth = q(mx + g * gd, my)
        p.chars.append(dict(who=who, sid=who, mouth=self.mouth, face=faces[0], faces=faces))

    def at(self, a, b):
        return self.x0 + a * self.k, self.y0 + b * self.k

    def arm(self, side, to=None, elbow=None, point=None, raw=False):
        """side 'l' / 'r' (the viewer's); to: the hand's place in panel mm (None: hanging down); point: (dx, dy) one finger out"""
        w = WHO[self.who]
        s = w["sl"] if side == "l" else w["sr"]
        sg = -1 if side == "l" else 1
        if to is None:
            h = (s[0] + sg * 7, s[1] + w["L"] - 1)
            pf = lambda q: sg * q[0]
        else:
            h = ((to[0] - self.x0) / self.k, (to[1] - self.y0) / self.k)
            pf = {"down": lambda q: q[1], "out": lambda q: sg * q[0], "up": lambda q: -q[1], None: lambda q: q[1] + 0.6 * sg * q[0]}[elbow]
        d = math.hypot(h[0] - s[0], h[1] - s[1])
        e = IK(s, h, max(w["L"] / 2, d / 2 * 1.04), pf)
        dx, dy = e[0] - s[0], e[1] - s[1]
        dd = math.hypot(dx, dy) or 1
        if self.who == "mira":
            o = LIMB([s, e, h], 9.5, BA.PAPER, "3.6 3.6", SKY) + BA.LA(BA.stripe_ticks([s, e, h], 9.5, 3.6))
        elif self.who == "ines":
            fx, fy = h[0] - e[0], h[1] - e[1]
            ff = math.hypot(fx, fy) or 1
            o = LIMB([s, e], 11, SKY) + LIMB([e, h], 8, w["skin"]) + LIMB([e, (e[0] + fx / ff * 2.5, e[1] + fy / ff * 2.5)], 11, SKY)
        else:
            t, c, r = ((8.5, PLUM, 11), None, 8) if self.who == "teo" else ((9, SUN, 10.5), None, 6)
            o = LIMB([s, e, h], t[0], w["skin"]) + LIMB([s, (s[0] + dx / dd * r, s[1] + dy / dd * r)], t[2], t[1])
        if point:
            n = math.hypot(*point)
            o += LIMB([h, (h[0] + point[0] / n * 9, h[1] + point[1] / n * 9)], 3.6, w["skin"])
        o += HAND(*h, w["skin"], w["r"])
        o = self.g + o + "</g>"
        if raw:
            return o
        self.p.raw(o)
        return self

    def hands(self, *pts):
        """only the hands (over a page whose holder's arms are behind it)"""
        k, w = self.k, WHO[self.who]
        self.p.raw(self.g + "".join(HAND((a - self.x0) / k, (b - self.y0) / k, w["skin"], w["r"]) for a, b in pts) + "</g>")
        return self

    def arms(self, l=None, r=None, **k):
        self.arm("l", l, **k)
        self.arm("r", r, **k)
        return self


def book(x, y, w, h, under="", rot=-3, fold=True):
    """Mira's sun-yellow Logbook, open; `under`: what is drawn on its pages (0..w, 0..h)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="-1.5" y="-1.5" width="{w + 3:.2f}" height="{h + 3:.2f}" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="{PAPERC}" stroke="{INK}" stroke-width="0.4"/>'
            + (f'<path d="M{w / 2:.2f},0 V{h:.2f}" stroke="{MIST}" stroke-width="0.35"/>' if fold else "") + under + "</g>")


# ---------------------------------------------------------------- scenery (panel mm)
_ROOM = BA.bg_humroom()
_ROOM = _ROOM[:_ROOM.index('<rect x="46" y="74"')].replace('href="#prop-printer"', f'href="{REL}#prop-printer"')


def room(p, x0, scale, floor):
    """the Hum Room's wall and floor (the library background without its bench): x0 = the room's x at the panel's left edge, floor = y"""
    p.tint("#f3ead9")
    p.raw(f'<g transform="translate({-x0 * scale:.2f},{floor - 96 * scale:.2f}) scale({scale})" stroke-linecap="round" stroke-linejoin="round">{_ROOM}</g>'
          f'<rect x="0" y="{floor + 27 * scale:.2f}" width="{p.w}" height="{p.h}" fill="#e2d3b8"/>')


def bench(p, y, depth, x0=-2.0, x1=None, front=True):
    """the workbench from the front and a little above: its top from y to y + depth, then its front"""
    x1 = p.w + 2 if x1 is None else x1
    o = f'<path d="M{x0 + 2:.2f},{y:.2f} L{x1 - 2:.2f},{y:.2f} L{x1:.2f},{y + depth:.2f} L{x0:.2f},{y + depth:.2f} Z" fill="{WOOD_L}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
    o += "".join(f'<path d="M{x0 + 3:.2f},{y + depth * f:.2f} H{x1 - 3:.2f}" stroke="{WOOD}" stroke-width="0.45"/>' for f in (0.3, 0.62))
    o += f'<rect x="{x0:.2f}" y="{y + depth:.2f}" width="{x1 - x0:.2f}" height="3.4" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/>'
    if front:
        o += f'<rect x="{x0 + 1:.2f}" y="{y + depth + 3.4:.2f}" width="{x1 - x0 - 2:.2f}" height="60" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>'
    p.raw(o)


def put(p, name, x, y, w=None, h=None):
    """a CAD render with its bottom middle at (x, y); returns at(anchor) in panel mm"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), x - ww / 2, y - hh, h=hh)
    a = ANCH[name]
    k = ww / a["_size"][0]
    return lambda n: (x - ww / 2 + a[n][0] * k, y - hh + a[n][1] * k)


def lens(p, cx, cy, r, name=None, w=None, body="", looker=False, fill="#ffffff", handle_to=45):
    """a round picture (a CAD render centred in it, or body); looker: with the rim and handle of Teo's magnifier"""
    i = f"ln{len(p.layers)}x{int(cx * 10)}"
    o = ""
    if looker:
        a = math.radians(handle_to)
        q = [(cx + (r + d) * math.cos(a), cy + (r + d) * math.sin(a)) for d in (0.5, r * 0.62)]
        o += "".join(f'<path d="M{q[0][0]:.2f},{q[0][1]:.2f} L{q[1][0]:.2f},{q[1][1]:.2f}" stroke="{c}" stroke-width="{ww}" stroke-linecap="round"/>' for c, ww in ((INK, 5.4), (MIST, 4.2)))
    if name:
        m, ww, hh = nest_svg(F(name), cx - (w or 2 * r) / 2, 0, w=w or 2 * r)
        body = re.sub(r'y="0\.00"', f'y="{cy - hh / 2:.2f}"', m, count=1) + body
    c = f'cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"'
    o += f'<clipPath id="{i}"><circle {c}/></clipPath><circle {c} fill="{fill}"/><g clip-path="url(#{i})">{body}</g>'
    o += (f'<circle {c} fill="none" stroke="{INK}" stroke-width="2.6"/><circle {c} fill="none" stroke="#c9d3dc" stroke-width="1.5"/>' if looker else
          f'<circle {c} fill="none" stroke="{INK}" stroke-width="0.7"/>')
    p.raw(o)


def arrow(x0, y0, x1, y1, w=1.2, hs=4.0, col=INK, op=1):
    L = math.hypot(x1 - x0, y1 - y0) or 1
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    hd = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs * .55:.2f},{by + ux * hs * .55:.2f} L{bx + uy * hs * .55:.2f},{by - ux * hs * .55:.2f} Z"
    return (f'<g opacity="{op}"><path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 1.2}" stroke-linecap="round"/><path d="{hd}" fill="#ffffff" stroke="#ffffff" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{col}" stroke-width="{w}"/><path d="{hd}" fill="{col}"/></g>')


def arc(cx, cy, rx, ry, a0, a1, w=1.1, hs=3.6, col=INK, op=1):
    """a curved arrow along an ellipse, angles in degrees (90 = up), head at a1"""
    pt = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), cy - ry * math.sin(math.radians(a0 + (a1 - a0) * i / 40))) for i in range(41)]
    x1, y1 = pt[-1]
    j = next((i for i in range(39, -1, -1) if math.hypot(pt[i][0] - x1, pt[i][1] - y1) >= hs * .9), 0)
    L = math.hypot(x1 - pt[j][0], y1 - pt[j][1]) or 1
    ux, uy = (x1 - pt[j][0]) / L, (y1 - pt[j][1]) / L
    hd = f"M{x1:.2f},{y1:.2f} L{x1 - ux * hs - uy * hs * .55:.2f},{y1 - uy * hs + ux * hs * .55:.2f} L{x1 - ux * hs + uy * hs * .55:.2f},{y1 - uy * hs - ux * hs * .55:.2f} Z"
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pt[:j + 1])
    return (f'<g opacity="{op}" fill="none"><path d="{d}" stroke="#ffffff" stroke-width="{w + 1.2}" stroke-linecap="round"/><path d="{hd}" fill="#ffffff" stroke="#ffffff" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}"/><path d="{hd}" fill="{col}"/></g>')


def thin_arc(cx, cy, rx, ry, a0, a1, w=0.7, col=INK, op=0.55):
    """a faint curved motion arrow without a halo"""
    s = arc(cx, cy, rx, ry, a0, a1, w=w, hs=2.6, col=col, op=op)
    return re.sub(r'<path [^>]*stroke="#ffffff"[^>]*/>', "", s)


def brass_knob(cx, cy, r):
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{BRASS}" stroke="{INK}" stroke-width="0.6"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.62:.2f}" fill="none" stroke="{BRASS_D}" stroke-width="0.5"/>'
            + "".join(f'<path d="M{cx + r * .72 * math.cos(math.radians(a)):.2f},{cy + r * .72 * math.sin(math.radians(a)):.2f} L{cx + r * .95 * math.cos(math.radians(a)):.2f},{cy + r * .95 * math.sin(math.radians(a)):.2f}" stroke="{BRASS_D}" stroke-width="0.4"/>' for a in range(0, 360, 30))
            + f'<path d="M{cx - r * .45:.2f},{cy - r * .3:.2f} q{r * .15:.2f},{-r * .35:.2f} {r * .5:.2f},{-r * .32:.2f}" fill="none" stroke="#fff3c8" stroke-width="0.7" stroke-linecap="round"/>')


def planks(x, y, w, h, n=3, fill=CUP):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{INK}" stroke-width="0.6"/>'
    o += "".join(f'<path d="M{x + w * i / n:.2f},{y:.2f} v{h:.2f}" stroke="{CUP_D}" stroke-width="0.5"/>' for i in range(1, n))
    o += "".join(f'<path d="M{x + w * a:.2f},{y + h * b:.2f} q{w * .02:.2f},{h * .06:.2f} 0,{h * .13:.2f}" fill="none" stroke="{CUP_D}" stroke-width="0.35"/>' for a, b in ((.12, .2), (.45, .62), (.8, .3), (.62, .1), (.2, .75)))
    return o


def cupboard(x, y, w, h, knob=None, door=True, kr=None):
    """the old wooden tool cupboard, shut. Returns (svg, knob centre). The small round-cornered plate round the knob is its cover."""
    o = f'<rect x="{x - 2:.2f}" y="{y - 3.6:.2f}" width="{w + 4:.2f}" height="3.8" rx="0.8" fill="{CUP_L}" stroke="{INK}" stroke-width="0.6"/>'
    o += f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{CUP_D}" stroke="{INK}" stroke-width="0.7"/>'
    o += "".join(f'<rect x="{x + d:.2f}" y="{y + h:.2f}" width="4" height="3" fill="{CUP_D}" stroke="{INK}" stroke-width="0.5"/>' for d in (1.5, w - 5.5))
    kx, ky = x + w * 0.76, y + h * 0.47
    if door:
        o += planks(x + 2.4, y + 2.4, w - 4.8, h - 4.8)
        o += "".join(f'<rect x="{x + 2.4:.2f}" y="{yy:.2f}" width="{w * .3:.2f}" height="2.4" rx="1" fill="{IRON}" stroke="{INK}" stroke-width="0.4"/>' for yy in (y + h * .14, y + h * .8))
        r = kr or w * 0.085
        o += f'<rect x="{kx - r * 1.75:.2f}" y="{ky - r * 1.75:.2f}" width="{r * 3.5:.2f}" height="{r * 3.5:.2f}" rx="{r * .4:.2f}" fill="{IRON}" stroke="{INK}" stroke-width="0.5"/>'
        o += "".join(f'<circle cx="{kx + a * r * 1.4:.2f}" cy="{ky + b * r * 1.4:.2f}" r="0.45" fill="{IRON_D}"/>' for a in (-1, 1) for b in (-1, 1))
        o += brass_knob(kx, ky, r)
    return o, (kx, ky)


def rack_path(x0, x1, y, pitch, th, body):
    """a straight iron bar with teeth on its upper edge (the cupboard's bolt): y = the teeth's foot, body = its height below"""
    d = [f"M{x0:.2f},{y + body:.2f} L{x0:.2f},{y:.2f}"]
    n = int((x1 - x0) / pitch)
    for i in range(n):
        a = x0 + pitch * i
        d.append(f"L{a + pitch * .22:.2f},{y:.2f} L{a + pitch * .36:.2f},{y - th:.2f} L{a + pitch * .64:.2f},{y - th:.2f} L{a + pitch * .78:.2f},{y:.2f}")
    d.append(f"L{x1:.2f},{y:.2f} L{x1:.2f},{y + body:.2f} Z")
    return " ".join(d)


def hatch(x, y, w, h, bolt=True, holes=True):
    """behind the cover: the iron plate with two holes for the rod, one near the bolt and one twice as far away, and the bolt's teeth.
    Returns (svg, near hole, far hole, hole radius)"""
    by = y + h * 0.80                      # the teeth's pitch line
    u = h * 0.0195                         # 1 mm of the bolt's world
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.4" fill="#4a5058" stroke="{INK}" stroke-width="0.8"/>'
    o += f'<rect x="{x + 1.6:.2f}" y="{y + 1.6:.2f}" width="{w - 3.2:.2f}" height="{h - 3.2:.2f}" rx="0.8" fill="{IRON}" stroke="{INK}" stroke-width="0.4"/>'
    n, f = (x + w / 2, by - 15 * u), (x + w / 2, by - 30 * u)
    if holes:
        o += "".join(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="{4.4 * u:.2f}" fill="#23272c" stroke="{INK}" stroke-width="0.5"/>' for a, b in (n, f))
    if bolt:
        o += f'<path d="{rack_path(x + 1.6, x + w - 1.6, by + 2 * u, 6.28 * u, 3.8 * u, h * .13)}" fill="#c3cad1" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>'
    return o, n, f, u


def worn_gear(cx, cy, r, rod=True):
    """the cupboard's old gear: worn smooth all round, no teeth left, on the knob's rod"""
    o = f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#a8a39a" stroke="{INK}" stroke-width="0.6"/>'
    o += "".join(f'<path d="M{cx + r * .86 * math.cos(math.radians(a)):.2f},{cy + r * .86 * math.sin(math.radians(a)):.2f} L{cx + r * .97 * math.cos(math.radians(a)):.2f},{cy + r * .97 * math.sin(math.radians(a)):.2f}" stroke="#6f6a61" stroke-width="0.4"/>' for a in range(0, 360, 24))
    o += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * .62:.2f}" fill="none" stroke="#7d776d" stroke-width="0.5"/>'
    return o + f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * .24:.2f}" fill="{BRASS if rod else "#ffffff"}" stroke="{INK}" stroke-width="0.6"/>'


def plant_pot(x, y, s=1.0):
    """Coil's plant pot; (x, y) = middle of its foot"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="-4" cy="-19" rx="7" ry="3" fill="{LEAF}" stroke="{INK}" stroke-width="0.5" transform="rotate(35 -4 -19)"/>'
            f'<ellipse cx="4.5" cy="-20" rx="7" ry="3" fill="{LEAF}" stroke="{INK}" stroke-width="0.5" transform="rotate(-38 4.5 -20)"/><ellipse cx="0" cy="-22" rx="2.8" ry="7" fill="{LEAF}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M-7.6,-13 L7.6,-13 L5.6,0 L-5.6,0 Z" fill="#c9714e" stroke="{INK}" stroke-width="0.6"/><rect x="-8.6" y="-15" width="17.2" height="3.4" rx="0.8" fill="#d98260" stroke="{INK}" stroke-width="0.6"/></g>')


def biscuits(x, y, s=1.0, n=5):
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0" rx="9" ry="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    for a, b in ((-4.4, -1.2), (4.2, -1.2), (0, -1.6), (-2.2, -3.4), (2.4, -3.5))[:n]:
        o += f'<ellipse cx="{a}" cy="{b}" rx="3" ry="1.7" fill="#d9a052" stroke="{INK}" stroke-width="0.4"/><circle cx="{a - .9}" cy="{b - .2}" r="0.35" fill="{CUP_D}"/><circle cx="{a + .9}" cy="{b + .1}" r="0.35" fill="{CUP_D}"/>'
    return o + "</g>"


def biscuit(x, y, r=2.4):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#d9a052" stroke="{INK}" stroke-width="0.45"/>'
            + "".join(f'<circle cx="{x + a * r:.2f}" cy="{y + b * r:.2f}" r="0.35" fill="{CUP_D}"/>' for a, b in ((-.4, -.3), (.35, .1), (-.1, .5))))


def microscope(x, y, s=1.0, up=0.0):
    """an old brass microscope stand without its lens; (x, y) = middle of its foot; up: the tube's height above its lowest place.
    Returns (svg, little knob, top of the tube)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round">'
    o += f'<path d="M-13,0 L13,0 L10,-4 L-10,-4 Z" fill="{BRASS_D}"/>'                                     # foot
    o += f'<path d="M6,-4 Q15,-20 8,-38 L2.6,-38 Q8.6,-20 1,-4 Z" fill="{BRASS}"/>'                          # arm
    o += f'<rect x="-11" y="-15" width="16" height="2.4" rx="0.6" fill="{BRASS_D}"/>'                        # stage
    ty = -22 - up
    o += f'<rect x="-6.4" y="{ty - 25:.2f}" width="7.6" height="25" rx="0.8" fill="{BRASS}"/><path d="M-4.6,{ty - 23:.2f} v21" stroke="#fff3c8" stroke-width="0.9"/>'
    o += f'<rect x="-7.4" y="{ty - 28:.2f}" width="9.6" height="3.4" rx="0.8" fill="{BRASS_D}"/><rect x="-5" y="{ty:.2f}" width="4.8" height="2.6" fill="#4a5058"/>'
    o += f'<rect x="1.2" y="-39" width="4.4" height="9" fill="{BRASS_D}"/>'
    o += "</g>" + brass_knob(x + 7.4 * s, y - 34.5 * s, 3.4 * s)
    return o, (x + 7.4 * s, y - 34.5 * s), (x - 2.6 * s, y + (ty - 28) * s)


def snails(x, y, w, n):
    """a row of n little Coils, each w mm long"""
    W = w * 120 / 106
    return "".join(f'<use href="{REL}#coil-idle" x="{x + w * i - W * 10 / 120:.2f}" y="{y - W * 72 / 120:.2f}" width="{W:.2f}" height="{W * 80 / 120:.2f}"/>' for i in range(n))


def magnifier_box(x, y, w, h):
    """the Explorer's Question frame round a caption"""
    return (f'<g transform="translate({x + w:.2f},{y + h * .5:.2f}) rotate(18)"><rect x="-1" y="-2.2" width="9" height="4.4" rx="1.4" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/></g>'
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(h / 2, 8):.2f}" fill="#ffffff" stroke="{INK}" stroke-width="2.2"/>'
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(h / 2, 8):.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="1.2"/>')


# ---------------------------------------------------------------- bubble tails
# The lint is the one of content/DY-2 (a tail ends beside the mouth, <= TAIL_MAX face radii from it). The tail itself is a curve: it comes
# down beside the head and turns in to the mouth, so it never lies over hair, a face, Pia's hearing aid, a caption or another bubble.
import comic as _CM  # noqa: E402

def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


def _bez(P0, P1, P2, n=30):
    return [((1 - u) ** 2 * P0[0] + 2 * (1 - u) * u * P1[0] + u * u * P2[0], (1 - u) ** 2 * P0[1] + 2 * (1 - u) * u * P1[1] + u * u * P2[1]) for u in (i / n for i in range(n + 1))]


_old_bubble = _CM.Panel._bubble_svg


def _bubble_curved(self, b):
    if not b.get("curve"):
        return _old_bubble(self, b)
    pts = b["curve"]
    n = len(pts) - 1
    L, R_ = [], []
    for i, (x, y) in enumerate(pts):
        a, c = pts[max(0, i - 1)], pts[min(n, i + 1)]
        d = math.hypot(c[0] - a[0], c[1] - a[1]) or 1
        w = 2.5 * (1 - i / n) ** 0.8
        nx, ny = -(c[1] - a[1]) / d * w, (c[0] - a[0]) / d * w
        L.append((x + nx, y + ny))
        R_.append((x - nx, y - ny))
    tail = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in L + R_[::-1]) + " Z"
    keep = b.pop("curve")
    s = _old_bubble(self, b)
    b["curve"] = keep
    i = s.index("<rect")                       # the shared drawing: tail (Ink), box (Ink), tail (Paper), box (Paper), text
    j = s.index("<path", i)
    k = s.index("<rect", j)
    return (f'<path d="{tail}" fill="{INK}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>' + s[i:j] + f'<path d="{tail}" fill="#ffffff"/>' + s[k:])


_CM.Panel._bubble_svg = _bubble_curved


def say(p, who, text, x, y, w=None, side=None, avoid=()):
    """a bubble with its middle at (x, y); side: 'l' / 'r' (the viewer's), where the tail comes to the mouth (None: the better one)"""
    p.say(who, text, x, y, w=w, tail_to=(x, y))
    b = p.bubbles[-1]
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["face"]
    mx, my = c["mouth"]
    Rm = max(abs(q[0] - fx) + q[2] for q in c["faces"])
    boxes = [(q["cx"] - q["w"] / 2, q["cy"] - q["h"] / 2, q["cx"] + q["w"] / 2, q["cy"] + q["h"] / 2) for q in p.bubbles[:-1]] + [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions] + list(avoid)
    circ = [f for ch in p.chars for f in ch["faces"]]
    circ += [(ch["face"][0] + ch["face"][2] * 1.24, ch["face"][1], ch["face"][2] * 0.26) for ch in p.chars if ch["who"] == "pia"]
    older = [q["curve"] for q in p.bubbles[:-1] if q.get("curve")]
    x0, x1, y0, y1 = x - b["w"] / 2, x + b["w"] / 2, y - b["h"] / 2, y + b["h"] / 2
    best = None
    for sd in ((-1, 1) if side is None else ((-1,) if side == "l" else (1,))):
        for ang in range(0, 100, 6):
            a = math.radians(ang)
            tip = (fx + sd * (fr + 0.9) * math.cos(a), fy + (fr + 0.9) * math.sin(a))
            r = math.hypot(tip[0] - mx, tip[1] - my) / fr
            if r > TAIL_MAX - 0.02 or any(math.hypot(tip[0] - q[0], tip[1] - q[1]) < q[2] + 0.4 for q in circ):
                continue
            for sx in [x0 + 4 + (x1 - x0 - 8) * i / 6 for i in range(7)]:
                for ox in (0, 1.5, 3, 5, 8, 12, 17, 23, 30):
                    for oy in (-16, -9, -3, 2, 6, 11):
                        ct = (fx + sd * (Rm + ox), tip[1] + oy)
                        cv = _bez((sx, y), ct, tip)
                        out = [q for q in cv if not (x0 < q[0] < x1 and y0 < q[1] < y1)]
                        if len(out) < 4 or any(not (1 < q[0] < p.w - 1 and 1 < q[1] < p.h - 1) for q in out):
                            continue
                        hit = sum(1 for i, q in enumerate(out) for f in circ if math.hypot(q[0] - f[0], q[1] - f[1]) < f[2] + 1.2 * (1 - i / len(out)) + 0.3)
                        hit += sum(1 for q in out for t in boxes if t[0] - 1 < q[0] < t[2] + 1 and t[1] - 1 < q[1] < t[3] + 1)
                        hit += sum(1 for o in older for q in out[:-1] for v in o[::2] if math.hypot(q[0] - v[0], q[1] - v[1]) < 2.2) + sum(1 for o in older if math.hypot(tip[0] - o[-1][0], tip[1] - o[-1][1]) < 2.6)
                        ln = sum(math.hypot(u[0] - v[0], u[1] - v[1]) for u, v in zip(out, out[1:]))
                        bend = math.hypot((sx + tip[0]) / 2 - ct[0], (y + tip[1]) / 2 - ct[1])
                        sc = 100 * hit + ln + 0.5 * bend + 4 * r + 0.15 * abs(sx - x)
                        if best is None or sc < best[0]:
                            best = (sc, cv, r, hit)
    if best is None or best[3]:
        print(f"  NO CLEAN TAIL on {PAGE[0]} for {who}: {text!r}" + (f" ({best[3]} hits)" if best else ""))
    if best:
        b["curve"], r = best[1], best[2]
        b["tail_to"] = best[1][-1]
    TAILS.append((PAGE[0], who, text, r if best else 99.0))
    return p


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p4"
p = pg.panel(0).alt("The Hum Room. An old wooden tool cupboard stands shut, a round brass knob on its door. Teo stands in front of it, hopeful, rubbing his tummy. "
                    "Pia points at the door. Signora Ines stands beside them, one eyebrow up. Mira watches from the bench behind.")
room(p, 58, 1.05, 92)
mira = Person(p, "mira", 81, 103, 52, "smile", "l")
p.raw(f'<rect x="58" y="82" width="36" height="4" fill="{WOOD}" stroke="{INK}" stroke-width="0.6"/><rect x="60" y="86" width="34" height="17" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.5"/>')
mira.arm("l", (75, 82)).arm("r", (87, 82))
c, kn = cupboard(24, 42, 34, 66, kr=3.4)
p.raw(c)
ines = Person(p, "ines", 12, 125, 100, "smile", "r", brow=True).arms()
teo = Person(p, "teo", 41, 127, 58, "cheer", "l")
teo.arm("l", teo.at(97, 146)).arm("r", teo.at(110, 137))
p.raw("".join(f'<path d="M{teo.at(a, 150)[0]:.2f},{teo.at(a, 140)[1]:.2f} q{s * 1.6},2 0,4" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>' for a, s in ((78, -1), (122, 1))))
pia = Person(p, "pia", 73, 128, 62, "open", "l")
pia.arm("r").arm("l", pia.at(60, 92), point=(-1, -0.6))
p.caption("The cupboard won't open.")
say(p, "pia", "What's inside, Signora Ines?", 66, 25, w=38)
say(p, "ines", "What do you hope?", 35, 41, w=26)
say(p, "teo", "Biscuits!", 57, 122, w=24)

p = pg.panel(1).alt("Signora Ines has opened the small cover round the knob. Teo stands in front, the Looker in one hand; with the other he points at his own mouth and grins: a milk "
                    "tooth is missing. A round picture shows what he saw: the gear on the knob's rod is worn smooth all round, it has no teeth.")
p.tint(CUP)
p.raw(planks(-2, -2, 93, 135, n=4))
h_, n_, f_, u = hatch(8, 58, 34, 40, bolt=False, holes=False)
p.raw(f'<path d="M8,58 L-6,52 L-6,104 L8,98 Z" fill="{IRON}" stroke="{INK}" stroke-width="0.6"/>' + h_ + f'<rect x="9.6" y="59.6" width="30.8" height="36.8" fill="#2d3238"/>' + worn_gear(25, 78, 9))
lens(p, 26, 38, 20, body=f'<rect x="0" y="10" width="60" height="60" fill="#4a5058"/><rect x="22.6" y="38" width="6.8" height="40" fill="{BRASS}" stroke="{INK}" stroke-width="0.6"/>' + worn_gear(26, 38, 14.5))
p.raw(f'<path d="M25.6,58 L25,67" stroke="#ffffff" stroke-width="0.6" stroke-dasharray="1.4 1"/>')
teo = Person(p, "teo", 62, 140, 100, "grin", "l", looker=False)
mx, my = teo.mouth
p.raw(f'<rect x="{mx - 0.2:.2f}" y="{my - 1.2:.2f}" width="1.7" height="2.2" fill="{INK}"/>')
teo.arm("r", (mx + 11, my + 6), point=(-1, -0.45))
teo.arm("l", teo.at(66, 142))
lx, ly = teo.at(66, 142)
nk = teo.at(94, 114)
p.raw(f'<path d="M{nk[0]:.2f},{nk[1]:.2f} Q{nk[0] - 6:.2f},{ly + 6:.2f} {lx:.2f},{ly:.2f}" fill="none" stroke="{MIST}" stroke-width="0.9"/>')
p.raw(f'<path d="M{lx:.2f},{ly:.2f} l-3.4,-5" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><path d="M{lx:.2f},{ly:.2f} l-3.4,-5" stroke="{MIST}" stroke-width="1.6" stroke-linecap="round"/>'
      f'<circle cx="{lx - 6:.2f}" cy="{ly - 9:.2f}" r="5" fill="#ffffff" fill-opacity="0.85" stroke="{INK}" stroke-width="1.1"/>')
p.caption("The knob turns only once. Then it stops.")
say(p, "teo", "The gear lost its teeth. Like me!", 68, 32, w=36)

p = pg.panel(2).alt("The open cover, closer. Behind it runs the edge of the hidden bolt: a straight iron bar with teeth. The plate has two round holes for the knob's rod, one near the bolt "
                    "and one farther away; both are empty. Signora Ines, holding the knob with its rod and worn gear, points at the bolt from outside. In front, Mira's Logbook: "
                    "she has drawn the bar with teeth, and under it a row of four little snails.")
p.tint(CUP)
p.raw(planks(-2, -2, 93, 135, n=4))
h_, near_, far_, u = hatch(5, 26, 44, 54)
p.raw(f'<path d="M5,26 L-6,20 L-6,86 L5,80 Z" fill="{IRON}" stroke="{INK}" stroke-width="0.6"/>' + h_)
ines = Person(p, "ines", 72, 142, 128, "smile", "l")
ines.arm("l", (50, 77), point=(-1, -0.25))
hx, hy = 78, 98
p.raw(f'<path d="M{hx},{hy + 2} L{hx},{hy + 11}" stroke="{INK}" stroke-width="4.2"/><path d="M{hx},{hy + 2} L{hx},{hy + 11}" stroke="{BRASS}" stroke-width="3"/><g transform="translate({hx},{hy + 12}) scale(1,0.45)">' + worn_gear(0, 0, 8.4) + "</g>" + brass_knob(hx, hy - 3.5, 4.6))
ines.arm("r", (hx + 3, hy + 2.5))
mira = Person(p, "mira", 14, 146, 74, "focus", "r")
pic = f'<path d="{rack_path(4, 34, 6.4, 4.6, 2.4, 2.6)}" fill="#dfe4e9" stroke="{INK}" stroke-width="0.5"/>' + snails(3, 16.6, 8.0, 4)
p.raw(book(20, 104, 38, 22, pic, rot=-3, fold=False))
mira.arm("r", (52, 124), elbow="down")
p.raw(f'<path d="M53,124 L55.6,114.6" stroke="{INK}" stroke-width="1.9" stroke-linecap="round"/><path d="M53,124 L55.3,115.8" stroke="{PLUM}" stroke-width="1.1" stroke-linecap="round"/>')
p.caption("A bolt must slide more than 2, less than 4 snail-lengths.", w=80)
say(p, "ines", "Too far? It jams.", 43, 93, w=25)

p = pg.panel(3).alt("At the bench Pia holds up the two gears from the gear station, a small one in one hand and a big one in the other, both with teeth. Teo and Mira look from one to the "
                    "other. Signora Ines smiles behind them. Mira's Logbook shows a straight bar with teeth and two holes, one near it and one farther away. A magnifier-shaped frame asks the "
                    "Explorer's Question.")
room(p, 0, 1.12, 96)
ines = Person(p, "ines", 79, 130, 104, "smile", "l")
ines.arm("l", ines.at(112, 108)).arm("r", ines.at(90, 112))
teo = Person(p, "teo", 13, 122, 72, "smile", "r")
mira = Person(p, "mira", 79, 122, 68, "smile", "l")
pia = Person(p, "pia", 42, 123, 78, "open", None)
bench(p, 104, 15)
teo.arm("l", (6, 108)).arm("r", (20, 108))
put(p, "cad-g15.svg", 25.5, 86, w=12)
put(p, "cad-g30.svg", 62.5, 101, w=19)
pia.arm("l", (27, 86)).arm("r", (59.5, 101))
pic = (f'<path d="{rack_path(2, 20, 11.4, 3.4, 1.8, 2)}" fill="#dfe4e9" stroke="{INK}" stroke-width="0.4"/><circle cx="11" cy="6.8" r="1.4" fill="none" stroke="{INK}" stroke-width="0.5"/><circle cx="11" cy="2.6" r="1.4" fill="none" stroke="{INK}" stroke-width="0.5"/>')
p.raw(book(63, 104, 22, 14.4, pic, rot=2, fold=False))
mira.arm("l", (61.5, 112)).arm("r", (87, 113))
p.raw(magnifier_box(5, 5, 68, 15.5))
p.caption("How far does the bar slide when the gear turns once?", x=9, y=6.4, w=60)
say(p, "pia", "Both gears fit! Which one?", 30, 34, w=34)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5: panels 5-8 ------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("The bench by the window. Coil the snail sits at the foot of the plant pot, antennae making three dots. Mira holds a ruler beside Coil: from tail to head Coil is 3 cm long. "
                    "Teo leans in with the Looker at his eye.")
room(p, 3, 1.2, 82)
p.char("teo", "look", "l", x=71, base=112, h=84)
mira = Person(p, "mira", 19, 112, 82, "open", "r").arm("r")
bench(p, 86, 30)
p.raw(plant_pot(80, 103, 1.0))
cm = 12.5
x0, yb = 24, 104
p.coil("wait", x=x0 + 3 * cm / 2 * 120 / 106 - cm * 3 * 10 / 106 + 0.2, base=yb + 0.2, h=3 * cm / 106 * 80)
rl = f'<rect x="{x0 - 5}" y="{yb + 1.6}" width="{3 * cm + 13}" height="10" rx="0.8" fill="#fff1c2" stroke="{INK}" stroke-width="0.6"/>'
for i in range(0, 31):
    if x0 + i * cm / 10 < x0 + 3 * cm + 0.1:
        rl += f'<path d="M{x0 + i * cm / 10:.2f},{yb + 1.6} v{3.4 if i % 10 == 0 else 2.2 if i % 5 == 0 else 1.4}" stroke="{INK}" stroke-width="{0.6 if i % 10 == 0 else 0.35}"/>'
rl += "".join(T(x0 + i * cm, yb + 9.8, str(i), size=5) for i in range(4))
p.raw(rl)
mira.arm("l", (17.5, yb + 7), elbow="out")
p.caption("One snail-length is 3 cm: one Coil.")
say(p, "mira", "Hold still, Coil!", 25, 24, w=24)
say(p, "teo", "Mira, Coil is holding still.", 62, 31, w=28)

p = pg.panel(1).alt("Signora Ines has set a tray on the bench. On it lie the board and the handle, each apart. Pia picks up the bar; its numbers face away from us. The small gear and the big "
                    "gear lie beside the tray. No machine is running.")
room(p, 66, 1.12, 84)
ines = Person(p, "ines", 66, 116, 98, "smile", "l")
pia = Person(p, "pia", 24, 114, 74, "cheer", "r")
bench(p, 86, 30)
p.raw(f'<path d="M35,92 L85,92 L88,112 L32,112 Z" fill="#dfe6ec" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/><path d="M37.6,94 L82.6,94 L85,110 L35,110 Z" fill="#f4f7f9" stroke="{MIST}" stroke-width="0.4"/>')
put(p, "cad-board.svg", 56, 110, w=34)
put(p, "cad-handle.svg", 79, 106, w=10)
ines.arm("l", (39, 93), elbow="out").arm("r", (84.5, 95), elbow="out")
put(p, "cad-g30-flat.svg", 18, 114, w=18)
put(p, "cad-g15-flat.svg", 6.5, 104, w=9.6)
put(p, "cad-bar-back.svg", 32, 84.5, w=50)
pia.arm("l", (14, 80.5)).arm("r", (36, 80.5))
p.caption("Signora Ines printed a bar with teeth, like the bolt.", w=60)
say(p, "pia", "Bar, board, handle. And our gears!", 17.4, 34, w=32)

p = pg.panel(2).alt("On the bench lie the big gear and the small gear, teeth touching. Mira turns the big one by its spokes, fingers off the teeth; two curved arrows show that the gears turn opposite ways. Beside them Pia "
                    "holds the straight bar and looks puzzled. The bar does not touch the gears.")
room(p, 118, 1.2, 80)
mira = Person(p, "mira", 24, 110, 80, "smile", "r")
pia = Person(p, "pia", 66, 112, 76, "hmm", "l")
bench(p, 84, 32)
at = put(p, "cad-pair.svg", 33, 113, w=50)
c30, c15 = at("c30"), at("c15")
p.raw(arc(c30[0], c30[1], 19.6, 14.2, 215, 325, w=1.3, hs=4.2) + arc(c15[0], c15[1], 11.6, 8.6, 325, 215, w=1.3, hs=4.2))
mira.arm("l", (3, 85), elbow="down").arm("r", (c30[0] + 1, c30[1] - 4.5), point=(-0.4, 1))
put(p, "cad-bar-back.svg", 66, 85, w=44)
pia.arm("l", (52, 81)).arm("r", (80, 81))
p.caption("At the gear station, two gears that touch turned opposite ways.", w=72)
say(p, "pia", "But a gear and a bar?", 34, 32, w=26)

p = pg.panel(3).alt("The bar lies on its board on two pins; no gear is on the board. Teo, in front of the bench, has pushed the bar with one finger and it has shot out far past the board. "
                    "Mira throws up her hands, Pia reaches for the bar to push it home, Signora Ines hides a smile behind her hand. The pointer and the marks beside it are behind Teo.")
room(p, 30, 1.2, 78)
ines = Person(p, "ines", 46, 108, 88, "smile", "r")
ines.arm("l").arm("r", (ines.mouth[0] + 1.6, ines.mouth[1] + 0.8), elbow="down")
mira = Person(p, "mira", 74, 108, 74, "O", "l")
mira.arm("l", (60, 58), elbow="out").arm("r", (87, 58), elbow="out")
pia = Person(p, "pia", 15, 108, 70, "O", "r").arm("l")
bench(p, 82, 30)
at = put(p, "cad-dev-pushed.svg", 48, 108, w=67)
bl = at("bar_l")
pia.arm("r", (bl[0] + 0.8, bl[1] - 0.6))
teo = Person(p, "teo", 52, 143, 66, "cheer", "l")
teo.arm("l", (bl[0] + 21, at("bar_mid")[1] + 4.6), point=(-1, -0.35)).arm("r")
p.raw("".join(f'<path d="M{bl[0] - 3.6:.2f},{bl[1] + d:.2f} h-{n}" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>' for d, n in ((-1.5, 6), (1, 8), (3.4, 5))))
p.fx("Whoosh!", 20, 122, size=7.5, rot=-8, colour=SKY)
say(p, "mira", "Teo! We haven't guessed yet!", 48, 15, w=36)
say(p, "teo", "Oops. Back to 0, Pia!", 74.5, 118, w=26)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6: panels 9-12 (shorter: the Guess first! box sits under them) ---------------------------
H6 = 172.0
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=H6, first=9, page=6)
PAGE[0] = "p6"
p = pg.panel(0).alt("Signora Ines leans on the bench, chin in her hand. Teo holds up a drawing: a very short arrow beside a tiny gear.")
room(p, 40, 0.95, 60)
ines = Person(p, "ines", 17, 100, 84, "open", "r")
teo = Person(p, "teo", 47, 90, 66, "cheer", "l")
bench(p, 64, 22)
ines.arm("l", (6, 69)).arm("r", (ines.mouth[0] + 1.5, ines.mouth[1] + 7.6), elbow="down")
gx, gy = 7.2, 7.0
teeth = "M" + " L".join(f"{gx + (4.2 if (i % 4) in (1, 2) else 3.1) * math.cos(math.radians(i * 9)):.2f},{gy + (4.2 if (i % 4) in (1, 2) else 3.1) * math.sin(math.radians(i * 9)):.2f}" for i in range(40)) + " Z"
teo.arm("l", (29.5, 74), elbow="out").arm("r", (55, 73), elbow="out")
p.raw(f'<g transform="translate(30,67.5) rotate(-3)"><rect width="25" height="14" rx="0.8" fill="{PAPERC}" stroke="{INK}" stroke-width="0.6"/><path d="{teeth}" fill="none" stroke="{CORAL}" stroke-width="0.8" stroke-linejoin="round"/>'
      f'<circle cx="{gx}" cy="{gy}" r="1.1" fill="none" stroke="{CORAL}" stroke-width="0.7"/>' + arrow(14.6, 7, 20.6, 7, w=1.3, hs=3, col=PLUM) + "</g>")
teo.hands((30, 74), (55.2, 73))
say(p, "ines", "What do you think will happen?", 27, 8.5, w=44)
say(p, "teo", "My guess: a little bit.", 70, 9.5, w=32)
say(p, "teo", "The gear is so small.", 72.8, 74, w=30)

p = pg.panel(1).alt("Mira shows her Logbook page: a gear with a dotted circle where its teeth meet, one arrow across it to the right and one arrow back to the left. Under it she has written 60 mm.")
room(p, 90, 0.95, 60)
mira = Person(p, "mira", 66, 104, 84, "open", "l")
cx, cy = 21, 14.5
teeth = "M" + " L".join(f"{cx + (10.6 if (i % 4) in (1, 2) else 8.2) * math.cos(math.radians(i * 6)):.2f},{cy + (10.6 if (i % 4) in (1, 2) else 8.2) * math.sin(math.radians(i * 6)):.2f}" for i in range(60)) + " Z"
pic = (f'<path d="{teeth}" fill="#fbe9e4" stroke="{CORAL}" stroke-width="0.8" stroke-linejoin="round"/><circle cx="{cx}" cy="{cy}" r="9.4" fill="none" stroke="{INK}" stroke-width="0.6" stroke-dasharray="0.4 1.4" stroke-linecap="round"/>'
       + arrow(cx - 9.4, cy - 2.6, cx + 9.4, cy - 2.6, w=1.0, hs=3.2, col=PLUM) + arrow(cx + 9.4, cy + 2.6, cx - 9.4, cy + 2.6, w=1.0, hs=3.2, col=PLUM) + T(cx, 34.4, "60 mm", size=6.4))
mira.arm("l", (47, 66))
p.raw(book(5, 41, 42, 37, pic, rot=-2, fold=False))
mira.hands((47.6, 66)); mira.arm("r", mira.at(122, 140))
say(p, "mira", "My guess: 60\u00a0mm.", 18, 12, w=28)
say(p, "mira", "The gear is about 30\u00a0mm wide.", 62, 10, w=48)
say(p, "mira", "Over and back makes 60.", 69.5, 75, w=36)

p = pg.panel(2).alt("Pia holds the long bar with both arms stretched as wide as they go; its numbers face away from us. Teo ducks under its end.")
room(p, 150, 0.95, 62)
pia = Person(p, "pia", 50, 92, 84, "cheer", "l")
teo = Person(p, "teo", 75, 99, 48, "O", "l")
teo.arm("l", teo.at(62, 66), elbow="out").arm("r", teo.at(138, 66), elbow="out")
put(p, "cad-bar-back.svg", 48, 65.5, w=80)
pia.arm("l", (24, 59.5), elbow="down").arm("r", (74, 59.5), elbow="down")
say(p, "pia", "My guess? What if it goes really far?", 23, 11.5, w=43)
say(p, "pia", "The bar is so long!", 15, 37, w=26)

p = pg.panel(3).alt("Teo turns to the reader and holds out the small gear on his open hand. Behind him Mira holds up her page with the gear and the two arrows, and Pia holds the long bar. "
                    "Signora Ines stands at the bench. On the bench the board lies ready, the bar at 0, no gear on it. Coil has left the pot and sits on the bench, antennae straight up.")
room(p, 8, 0.95, 50)
ines = Person(p, "ines", 77, 84, 74, "smile", "l").arms()
mira = Person(p, "mira", 13, 78, 58, "smile", "r")
pia = Person(p, "pia", 58, 78, 58, "cheer", "l")
bench(p, 53, 24)
at = put(p, "cad-dev-0.svg", 64, 77, w=46)
p.coil("surprised", x=9, base=74.5, h=7.4)
mira.arm("l", (6, 57)).arm("r", (20.5, 56))
p.raw(book(5.6, 48.6, 15, 12, f'<circle cx="7.5" cy="6" r="3.6" fill="none" stroke="{CORAL}" stroke-width="0.8"/>' + arrow(2.4, 4.8, 12.6, 4.8, w=0.7, hs=2, col=PLUM) + arrow(12.6, 7.4, 2.4, 7.4, w=0.7, hs=2, col=PLUM), rot=-3, fold=False))
mira.hands((5, 56), (21.5, 55))
teo = Person(p, "teo", 34, 94, 62, "open", None)
teo.arm("l", teo.at(72, 150), elbow="out")
hx, hy = teo.at(140, 140)
teo.arm("r", (hx, hy), elbow="out")
put(p, "cad-g15.svg", hx + 1.0, hy - 1.2, w=11.5)
p.caption("Now you build it.")
say(p, "teo", "Your turn. Guess first!", 45, 21, w=32)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
H11 = 212.0
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=H11, first=13, page=11)
PAGE[0] = "p11"
p = pg.panel(0).alt("The bench. The small gear sits in hole 30 with the handle and the knob on it. Pia turns the knob slowly, only her fingers on the knob; three faint curved arrows show the turns. The bar has not "
                    "moved: the pointer shows 0. Teo and Mira stare at the bar. Signora Ines holds the board flat at its back edge.")
room(p, 60, 1.05, 68)
ines = Person(p, "ines", 13, 96, 88, "smile", "r")
pia = Person(p, "pia", 38, 94, 72, "focus", "l")
teo = Person(p, "teo", 65.5, 86, 54, "O", "l")
mira = Person(p, "mira", 83.5, 89, 60, "O", "l")
bench(p, 70, 28)
at = put(p, "cad-dev-h30.svg", 41.5, 97, w=70)
ax = at("axis")
p.raw("".join(thin_arc(ax[0], ax[1] - 1, 9.4 + 2.8 * i, 6.0 + 1.7 * i, 215 - 8 * i, -35 + 8 * i) for i in range(3)))
bl = at("back_l")
ines.arm("l", (bl[0] + 1, bl[1] + 0.5), elbow="out").arm("r", (bl[0] + 9, bl[1] + 0.5), elbow="out")
kn = at("knob")
pia.arm("l", (kn[0] + 1.4, kn[1] + 1.6), elbow="out").arm("r", (52, 74), elbow="out")
teo.arm("l", (59, 73.5)).arm("r", (71.5, 73.5))
lens(p, 9.6, 91, 8.4, "cad-read-0.svg", w=20)
rd = at("read")
p.raw(f'<path d="M18,90 L{rd[0] - 1:.2f},{rd[1] + .4:.2f}" stroke="#ffffff" stroke-width="1.1"/><path d="M18,90 L{rd[0] - 1:.2f},{rd[1] + .4:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.3 0.9"/>')
p.caption("Pia picks hole 30. The bar stays still.", w=52)
p.fx("Swish…", 73, 27, size=7, rot=-6, colour=MIST)
say(p, "pia", "Slide, bar! Slide!", 40, 26, w=30)

p = pg.panel(1).alt("Close up through Teo's Looker: the tips of the small gear's teeth and the tips of the bar's teeth do not meet; the gap between them is about as wide as a finger. Teo waves at the "
                    "bar with one hand and giggles. Pia has let go of the knob.")
room(p, 128, 1.05, 72)
pia = Person(p, "pia", 73.5, 118, 68, "O", "l")
pia.arm("l", pia.at(56, 88), elbow="down").arm("r", pia.at(140, 92), elbow="down")
teo = Person(p, "teo", 43.5, 124, 78, "cheer", "l", looker=False)
at_ = lambda n: (24 + (ANCH["cad-gap.svg"][n][0] / ANCH["cad-gap.svg"]["_size"][0] - .5) * 42, 38 + (ANCH["cad-gap.svg"][n][1] / ANCH["cad-gap.svg"]["_size"][1] - .5) * 42)
g, b_ = at_("gear_tip"), at_("bar_tip")
lens(p, 24, 38, 21.5, "cad-gap.svg", w=43, looker=True, handle_to=68,
     body=arrow(g[0] + 9, (g[1] + b_[1]) / 2, g[0] + 9, g[1] + .3, w=1.1, hs=3.2, col=CORAL) + arrow(g[0] + 9, (g[1] + b_[1]) / 2, g[0] + 9, b_[1] - .3, w=1.1, hs=3.2, col=CORAL))
teo.arm("l", (32.4, 66)).arm("r", teo.at(146, 108), elbow="down")
hx, hy = teo.at(146, 108)
p.raw(f'<path d="M{hx + 4.2:.2f},{hy - 4:.2f} q2.4,3.4 0.4,7 M{hx + 6.6:.2f},{hy - 5:.2f} q3,4.4 0.6,9" fill="none" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>')
say(p, "teo", "They don't touch!", 66, 14, w=32)
say(p, "teo", "The gear is only waving!", 15.4, 93.4, w=27)

p = pg.panel(2).alt("The small gear is in hole 15 now, its teeth between the bar's teeth. The handle's point is back at its triangle. The bar has slid to the left, far out past the board. A round picture shows "
                    "the pointer a little past mark 3. Mira reads it; Teo's Looker shows where the teeth meet. Signora Ines holds the board flat at its back edge. A curved arrow on the gear, a straight one on the bar.")
room(p, 20, 1.05, 66)
ines = Person(p, "ines", 77, 96, 88, "smile", "l")
mira = Person(p, "mira", 47, 92, 68, "cheer", "l")
teo = Person(p, "teo", 13, 85, 54, "cheer", "r", looker=False)
bench(p, 68, 30)
at = put(p, "cad-dev-h15.svg", 52, 96, w=64)
br = at("back_r")
ines.arm("l", (br[0] - 9, br[1] + .6), elbow="out").arm("r", (br[0] + .5, br[1] + .6), elbow="out")
ax, bm = at("axis"), at("bar_l")
p.raw(arc(ax[0], ax[1] - 1, 11, 7, 215, -25, w=1.1, hs=3.6))
p.raw(arrow(bm[0] + 24, bm[1] + .8, bm[0] + 3, bm[1] + .8, w=1.6, hs=4.6, col=CORAL))
lens(p, 11.5, 88.6, 9.6, "cad-mesh.svg", w=20.5, looker=True, handle_to=-75)
teo.arm("l", (3, 70)).arm("r", (15.4, 73.6))
lens(p, 78, 90, 11, "cad-read-94.svg", w=23)
rd = at("read")
p.raw(f'<path d="M67.4,88 L{rd[0] + 1:.2f},{rd[1]:.2f}" stroke="#ffffff" stroke-width="1.1"/><path d="M67.4,88 L{rd[0] + 1:.2f},{rd[1]:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.3 0.9"/>')
p.caption("Hole 15, one turn.")
say(p, "mira", "About 94 mm! Just past mark 3.", 64.5, 11, w=46)
say(p, "teo", "Each gear tooth pushes one bar tooth!", 18, 24.6, w=33)

p = pg.panel(3).alt("Two pictures. Left: Mira's Logbook, open at her 60; she holds a rubber over it, ears pink; Pia has laid a hand flat on the page. Right: the rubber lies on the bench, 60 and 94 stand side by "
                    "side on the page, and Mira, smiling, has drawn an arrow once round a gear. Coil is halfway along the bench, antennae straight up.")
room(p, 70, 1.05, 64)
MIDX = 44.5
p.raw(f'<rect x="{MIDX}" y="-2" width="60" height="120" fill="#fbf3e2"/>')
m1 = Person(p, "mira", 9.5, 92, 60, "hmm", "r")
p.raw("".join(f'<ellipse cx="{m1.at(a, 66)[0]:.2f}" cy="{m1.at(a, 66)[1]:.2f}" rx="1.7" ry="2.1" fill="{CORAL}" fill-opacity="0.55"/>' for a in (71, 129)))
pia = Person(p, "pia", 32, 92, 57, "open", "l")
m2 = Person(p, "mira", 62, 93, 66, "cheer", "r")
bench(p, 70, 30)
p.raw(book(9, 77, 25, 17, T(12.5, 11.8, "60", size=8.5), rot=-2, fold=False))
rx, ry = 13.5, 79.5
p.raw(f'<g transform="translate({rx},{ry}) rotate(35)"><rect x="-1.8" y="-3" width="3.8" height="7" rx="0.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/><rect x="-1.8" y="-3" width="3.8" height="2.6" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/></g>')
m1.arm("l", (4, 76)).arm("r", (rx + .6, ry - 1.4), elbow="up")
pia.arm("l", (28, 84), elbow="out").arm("r", (41, 75))
gx, gy, gr = 30.2, 8.8, 4.8
teeth = "M" + " L".join(f"{gx + (gr if (i % 4) in (1, 2) else gr * .76) * math.cos(math.radians(i * 7.5)):.2f},{gy + (gr if (i % 4) in (1, 2) else gr * .76) * math.sin(math.radians(i * 7.5)):.2f}" for i in range(48)) + " Z"
p.raw(book(48, 76.5, 38, 18, T(6.0, 9, "60", size=6.0) + T(16.4, 9, "94", size=6.0) + f'<path d="{teeth}" fill="#fbe9e4" stroke="{CORAL}" stroke-width="0.6"/>' + arc(gx, gy, 6.8, 6.8, 105, -215, w=0.9, hs=2.8, col=PLUM)
           + T(6.0, 14.6, "mm", size=4.7, weight=700) + T(16.4, 14.6, "mm", size=4.7, weight=700), rot=1.5, fold=False))
p.raw(f'<g transform="translate(51,99.2)"><rect x="-3.6" y="-1.6" width="7.2" height="3.4" rx="0.8" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/><rect x="0.8" y="-1.6" width="2.8" height="3.4" fill="{SKY}" stroke="{INK}" stroke-width="0.5"/></g>')
m2.arm("l", (49, 79), elbow="out").arm("r", (84.5, 90), elbow="out")
p.raw(f'<path d="M84.5,90 L82.4,84.6" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/><path d="M84.5,90 L82.7,85.4" stroke="{PLUM}" stroke-width="1" stroke-linecap="round"/>')
p.coil("surprised", x=73, base=101, h=6.4)
p.raw(f'<path d="M{MIDX},-2 V120" stroke="{INK}" stroke-width="1.6"/><path d="M{MIDX},-2 V120" stroke="#ffffff" stroke-width="0.8"/>')
p.caption("Mira wants to hide her 60.", w=38)
say(p, "pia", "Keep it! What did it teach you?", 21, 28, w=38, side="l")
say(p, "mira", "Not over and back. All the way round!", 66.5, 18, w=38)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p12"
p = pg.panel(0).alt("The bench. The big gear is in hole 30, the knob in it. The bar is at its end: the pointer shows 4, and the gear's arrow has not come back to its triangle. Pia has let go of the knob, her hand open in surprise. "
                    "Mira points at the 4. Signora Ines holds the board flat at its back edge.")
room(p, 40, 1.2, 80)
ines = Person(p, "ines", 72, 118, 100, "smile", "l")
pia = Person(p, "pia", 41, 112, 76, "O", None)
mira = Person(p, "mira", 13, 112, 74, "O", "r")
bench(p, 84, 32)
at = put(p, "cad-dev-big.svg", 49, 114, w=74)
br = at("back_r")
ines.arm("l", (br[0] - 9, br[1] + .6), elbow="out").arm("r", (br[0] + 1, br[1] + .6), elbow="out")
kn = at("knob")
pia.arm("r", (kn[0] - 1, kn[1] - 9), elbow="out").arm("l", (28, 88))
p.raw("".join(f'<path d="M{kn[0] - 1 + 4.0 * math.cos(math.radians(a)):.2f},{kn[1] - 9 - 4.0 * math.sin(math.radians(a)):.2f} l{2.0 * math.cos(math.radians(a)):.2f},{-2.0 * math.sin(math.radians(a)):.2f}" stroke="{INK}" stroke-width="0.6" stroke-linecap="round"/>' for a in (30, 65, 100, 135)))
lens(p, 17, 111, 13.5, "cad-read-120.svg", w=28)
rd = at("read")
p.raw(f'<path d="M30.4,111 L{rd[0] - 1:.2f},{rd[1] + .6:.2f}" stroke="#ffffff" stroke-width="1.1"/><path d="M30.4,111 L{rd[0] - 1:.2f},{rd[1] + .6:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.3 0.9"/>')
mira.arm("l", (4, 90), elbow="out").arm("r", (23.5, 93), elbow="out", point=(-0.35, 1))
p.fx("Clack!", 74, 21, size=8, rot=-8)
say(p, "pia", "The big gear goes too far!", 41, 12, w=33, side="l", avoid=[(1, 27, 30, 46)])
say(p, "mira", "At 4 the bolt jams!", 15.4, 37, w=28, side="r")

p = pg.panel(1).alt("The cupboard. Its cover is closed again. A round picture shows what Signora Ines has put behind it: the small gear on the knob's rod, in the hole near the bolt. She stands within arm's reach. Teo turns "
                    "the brass knob from outside, one curved arrow round it. The door has swung open a hand's width; light falls out. Pia and Mira hold their breath. No fingers are near the door's edge or the bolt.")
room(p, 150, 1.2, 90)
CX, CY, CW, CH = 4, 42, 43, 78
p.raw(f'<rect x="{CX - 2}" y="{CY - 4}" width="{CW + 4}" height="4.2" rx="0.8" fill="{CUP_L}" stroke="{INK}" stroke-width="0.6"/><rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" fill="{CUP_D}" stroke="{INK}" stroke-width="0.7"/>'
      f'<rect x="{CX + 2.4}" y="{CY + 2.4}" width="{CW - 4.8}" height="{CH - 4.8}" fill="#fff1b8" stroke="{INK}" stroke-width="0.5"/>')
p.raw(f'<path d="M{CX + CW - 2.4},{CY + 3} L{CX + CW + 26},{CY - 12} L{CX + CW + 32},{CY + CH + 14} L{CX + CW - 2.4},{CY + CH - 3} Z" fill="#fff1b8" fill-opacity="0.75"/>')
dw = CW - 12
p.raw(planks(CX + 2.4, CY + 2.4, dw, CH - 4.8) + f'<path d="M{CX + 2.4 + dw},{CY + 2.4} l2.6,-1.6 v{CH - 1.6} l-2.6,-1.6 Z" fill="{CUP_L}" stroke="{INK}" stroke-width="0.6"/>'
      + "".join(f'<rect x="{CX + 2.4}" y="{yy}" width="11" height="2.6" rx="1" fill="{IRON}" stroke="{INK}" stroke-width="0.4"/>' for yy in (CY + 6, CY + 66)))
kx, ky, kr = CX + 23, CY + 47, 4.8
p.raw(f'<rect x="{kx - 9.2}" y="{ky - 9.2}" width="18.4" height="18.4" rx="2" fill="{IRON}" stroke="{INK}" stroke-width="0.6"/>' + "".join(f'<circle cx="{kx + a * 7.6}" cy="{ky + b * 7.6}" r="0.6" fill="{IRON_D}"/>' for a in (-1, 1) for b in (-1, 1)) + brass_knob(kx, ky, kr))
ines = Person(p, "ines", 79, 127, 92, "smile", "l").arms()
mira = Person(p, "mira", 57, 127, 62, "O", "l").arms()
pia = Person(p, "pia", 78, 131, 58, "O", "l").arms()
teo = Person(p, "teo", 14, 134, 68, "cheer", "r")
p.raw(arc(kx, ky, 8.2, 8.2, 200, -75, w=1.2, hs=4.0))
teo.arm("l").arm("r", (kx + 0.6, ky + 3.0), elbow="down")
h_, nh, fh, u = hatch(0, 0, 25, 25)
g15 = nest_svg(F("cad-g15.svg"), 0, 0, w=33 * u)
lens(p, 28, 61, 12, body=f'<g transform="translate(15.5,48.5)">{h_}<g transform="translate({nh[0] - g15[1] / 2:.2f},{nh[1] - g15[2] / 2:.2f})">{g15[0]}</g><circle cx="{nh[0]:.2f}" cy="{nh[1]:.2f}" r="{4 * u:.2f}" fill="{BRASS}" stroke="{INK}" stroke-width="0.5"/></g>')
p.raw(f'<path d="M27.7,73 L{kx + .3},{ky - 5.4}" stroke="#ffffff" stroke-width="1.2"/><path d="M27.7,73 L{kx + .3},{ky - 5.4}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.3 0.9"/>')
p.fx("Click!", 66, 29, size=9, rot=-8)
p.caption("The small gear goes into the cupboard. One turn…", w=62)
say(p, "mira", "More than 2. Less than 4!", 54, 51, w=25)

p = pg.panel(2).alt("The open cupboard. On its shelf stands an old brass microscope stand with no lens. Teo turns the little knob on its side and the tube slides straight up. A round picture shows a small gear and a straight bar "
                    "with teeth behind the knob. Pia and Mira lean in, delighted. Behind her back, where only the reader sees it, Signora Ines holds a plate of biscuits.")
p.tint("#f3ead9")
p.raw(f'<rect x="6" y="16" width="77" height="120" fill="{CUP_D}" stroke="{INK}" stroke-width="0.8"/><rect x="10" y="20" width="69" height="120" fill="#fff1b8" stroke="{INK}" stroke-width="0.6"/><rect x="3" y="12" width="83" height="5" rx="1" fill="{CUP_L}" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="8" y="112" width="73" height="4" fill="{CUP_L}" stroke="{INK}" stroke-width="0.6"/><rect x="10" y="116" width="69" height="16" fill="#e5c98a" stroke="{INK}" stroke-width="0.5"/>')
ms, mk, mt = microscope(25, 112, 1.05, up=8)
ines = Person(p, "ines", 75, 122, 98, "smile", "l")
p.raw(ms + arrow(mt[0] - 8.6, 82, mt[0] - 8.6, 62, w=1.5, hs=4.8, col=CORAL) + arc(mk[0], mk[1], 6.0, 6.0, 170, 20, w=1.0, hs=3.2))
mira = Person(p, "mira", 9.5, 138, 72, "cheer", "r").arms()
p.raw(biscuits(79, 111, 1.05))
ines.arm("r", (87, 111.5), elbow="out")
teo = Person(p, "teo", 44.5, 138, 74, "cheer", "r")
teo.arm("r").arm("l", (mk[0] + 1.4, mk[1] + 1.8), elbow="out")
pia = Person(p, "pia", 22, 150, 62, "cheer", "r").arms()
body = f'<rect x="0" y="0" width="60" height="60" fill="#f4efe2"/><path d="{rack_path(-15, 15, 0, 4.2, 2.6, 6)}" transform="translate(16.9,36) rotate(90)" fill="{BRASS}" stroke="{INK}" stroke-width="0.6"/>'
gx, gy = 26.9, 36
teeth = "M" + " L".join(f"{gx + (6.6 if (i % 4) in (1, 2) else 4.2) * math.cos(math.radians(i * 9 + 9)):.2f},{gy + (6.6 if (i % 4) in (1, 2) else 4.2) * math.sin(math.radians(i * 9 + 9)):.2f}" for i in range(40)) + " Z"
body += f'<path d="{teeth}" fill="{BRASS_D}" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/><circle cx="{gx}" cy="{gy}" r="1.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' + arrow(14.3, 41, 14.3, 31, w=1.0, hs=3.2, col=CORAL)
p.raw(f'<path d="M27.4,43.4 L{mk[0] - .6:.2f},{mk[1] - 5:.2f}" stroke="#ffffff" stroke-width="1.2"/><path d="M27.4,43.4 L{mk[0] - .6:.2f},{mk[1] - 5:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.3 0.9"/>')
lens(p, 24, 33, 11, body=f'<g transform="translate(1,-3)">{body}</g>')
p.caption("An old microscope stand!", y=1.6)
say(p, "teo", "No biscuits. But look! Gear and bar!", 54, 29.5, w=36, side="r")

p = pg.panel(3).alt("Coil has arrived at last, on top of the microscope's tube, antennae in a question mark. Teo turns the little knob to and fro: two short curved arrows, one each way; an arrow up and down beside Coil. The children "
                    "share the biscuits. Signora Ines looks up at the ceiling, very innocent.")
room(p, 100, 1.2, 80)
ines = Person(p, "ines", 46, 114, 104, "smile", None).arms()
ex, ey = ines.at(100, 50)
# eyes to the ceiling, lips pursed (she whistles): drawn over her smiling face
k_ = ines.k
p.raw(ines.g + f'<ellipse cx="100" cy="53" rx="15" ry="13.4" fill="{BA.SKIN_INES}"/><ellipse cx="87" cy="59" rx="3.5" ry="2.2" fill="{CORAL}" fill-opacity="0.3"/><ellipse cx="113" cy="59" rx="3.5" ry="2.2" fill="{CORAL}" fill-opacity="0.3"/>'
      + "".join(f'<circle cx="{x}" cy="49" r="4.2" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/><circle cx="{x + .8}" cy="46.8" r="2" fill="{INK}"/><path d="M{x - 4.5},41 q4.5,-4 9,0" fill="none" stroke="{INK}" stroke-width="1.8"/>' for x in (92, 108))
      + f'<ellipse cx="101" cy="60.5" rx="2.4" ry="2.8" fill="{INK}"/></g>')
mira = Person(p, "mira", 11, 108, 62, "cheer", "r")
teo = Person(p, "teo", 50.5, 106, 62, "cheer", "l")
pia = Person(p, "pia", 76, 107, 57, "hmm", "l")
bench(p, 86, 28)
ms, mk, mt = microscope(30, 109, 1.0, up=5)
p.raw(ms)
p.coil("question", x=mt[0] + .6, base=mt[1] + .3, h=11, face="l")
p.raw(arc(mk[0], mk[1], 6.6, 6.6, 100, 25, w=1.0, hs=3.0) + arc(mk[0], mk[1], 6.6, 6.6, 125, 200, w=1.0, hs=3.0))
p.raw(arrow(12.5, 45, 12.5, 36, w=1.4, hs=4.4, col=CORAL) + arrow(12.5, 43, 12.5, 53, w=1.4, hs=4.4, col=CORAL))
mira.arm("r", (16, 92)).arm("l", (4.6, 80), elbow="down")
p.raw(biscuit(5.6, 77.4))
teo.arm("l", (mk[0] + 1.6, mk[1] + 1.6), elbow="down").arm("r", (57.5, 91))
p.raw(biscuit(59.4, 89.6))
pia.arm("l", (70, 92)).arm("r", (84, 84), elbow="down")
p.raw(biscuit(84.6, 81.6))
p.raw(biscuits(63, 107, 1.15, n=4))
p.caption("Knob to and fro: Coil goes up and down.", w=50)
say(p, "pia", "Can turning only one way do that?", 72, 33, w=31, side="l")
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    PAGE[0] = "cover"
    pg = ComicPage("Cover", h=158, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Hum Room. The old wooden tool cupboard is shut, a round brass knob on its door. Teo peers at the knob through the Looker, his other hand behind his back. On the bench in front lie the bar on its board "
                        "and, beside it, the small gear. Mira holds her open Logbook, which hides the pointer and the marks beside it. Pia holds up the handle. Signora Ines stands behind them. Coil sleeps in the plant pot by the window.")
    room(p, 2, 1.32, 104)
    p.coil("idle", x=(47.5 - 2) * 1.32, base=104 - (96 - 45) * 1.32 + 0.6, h=9, face="l")
    c, kn = cupboard(103, 42, 50, 94, kr=5.4)
    p.raw(c)
    ines = Person(p, "ines", 88, 150, 118, "smile", "r").arms()
    pia = Person(p, "pia", 62, 138, 88, "cheer", "r")
    mira = Person(p, "mira", 26, 138, 92, "open", "r")
    # Teo beside the cupboard, the Looker held to the knob
    teo = Person(p, "teo", 162.5, 152, 92, "smile", "l", looker=False)
    lx, ly = kn[0] - 0.5, kn[1]
    hx, hy = lx + 8.6, ly + 11.5
    a_ = math.degrees(math.atan2(hy - ly, hx - lx))
    lens(p, lx, ly, 10, body=f'<rect x="{lx - 20}" y="{ly - 20}" width="40" height="40" fill="{IRON}"/>' + brass_knob(lx, ly, 7.4), looker=True, handle_to=a_)
    teo.arm("r").arm("l", (hx, hy), elbow="down")
    bench(p, 112, 32, x0=-4, x1=121)
    put(p, "cad-dev-0.svg", 57, 141, w=78)
    put(p, "cad-g15-flat.svg", 107, 140, w=15)
    pic = (f'<path d="{rack_path(3, 27, 8.6, 4, 2.2, 2.6)}" fill="#dfe4e9" stroke="{INK}" stroke-width="0.5"/>' + snails(3, 18.4, 6.2, 4))
    mira.arm("l", (24, 128)).arm("r", (56, 127), elbow="out")
    p.raw(book(25, 117.5, 31, 21, pic, rot=-2, fold=False))
    mira.hands((25, 129), (56, 127))
    pia.arm("l", (62, 115), elbow="out")
    put(p, "cad-handle.svg", 82, 95.6, w=16)
    pia.arm("r", (77, 95), elbow="down")
    pg.save(F("cover.svg"))


# ================================================================ map picture (page 13)
def mapmark():
    """the map's real places (content/map/stations.yaml, build_map.py): the small dashed dot MC+2 above station 2; no circle to draw in, no trail"""
    pg = ComicPage("Mark the map", h=32, w=62, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Pia points at the journey map. Above the circle of station 2 there is a small dot, MC+2. In a round zoom picture, drawn large, is the worked example: in the dot a tiny gear with a curly arrow over it and a straight arrow under it, pointing left.")
    p.tint("#f3ead9")
    p.raw(f'<path d="M13,2 L61,1.4 L61,31 L12,30.6 Z" fill="#ffffff" stroke="{MIST}" stroke-width="0.6"/><circle cx="15" cy="3.6" r="0.8" fill="{CORAL}"/><path d="M20,25 L25,10" fill="none" stroke="{MIST}" stroke-width="0.6" stroke-dasharray="1 0.8"/>')
    p.raw(f'<circle cx="27.4" cy="25" r="4.6" fill="#fff1c2" stroke="{INK}" stroke-width="0.7"/>' + T(27.4, 26.9, "2", size=5.4))
    dx, dy = 25.6, 13.4
    p.raw(f'<circle cx="{dx}" cy="{dy}" r="2.2" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="0.9 0.6"/>' + T(24.4, 8.8, "MC+2", size=4.5))
    zx, zy, zr = 46.4, 16, 12.6
    gx, gy, r = zx, zy - 0.2, 3.7
    teeth = "M" + " L".join(f"{gx + (r if (i % 4) in (1, 2) else r * .72) * math.cos(math.radians(i * 9)):.2f},{gy + (r if (i % 4) in (1, 2) else r * .72) * math.sin(math.radians(i * 9)):.2f}" for i in range(40)) + " Z"
    p.raw(f'<path d="M{dx + 2},{dy - .8} L{zx - zr + 1},{zy + 4}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1 0.7"/><circle cx="{zx}" cy="{zy}" r="{zr}" fill="#ffffff" stroke="{INK}" stroke-width="0.9" stroke-dasharray="2.4 1.4"/>'
          f'<path d="{teeth}" fill="#f6c9bf" stroke="{CORAL}" stroke-width="0.8" stroke-linejoin="round"/><circle cx="{gx}" cy="{gy}" r="1" fill="#ffffff" stroke="{CORAL}" stroke-width="0.6"/>'
          + arc(gx, gy, 6.2, 6.2, 160, 25, w=1.0, hs=2.9, col=PLUM) + arrow(gx + 5.4, gy + 7.0, gx - 5.4, gy + 7.0, w=1.2, hs=3.2, col=CORAL))
    pia = Person(p, "pia", 9, 40, 36, "cheer", "r")
    pia.arm("l").arm("r", (20.6, 16.6), elbow="down", point=(1, -0.6))
    pg.save(F("mapmark.svg"))


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title, w=56, h=26):
    open(F(name), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><clipPath id="{name[:-4]}-c"><rect x="0" y="0" width="{w}" height="{h}" rx="2"/></clipPath><g clip-path="url(#{name[:-4]}-c)" stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>')


def cog(cx, cy, r, n, fill, sw=0.5, rot=0.0, hub=0.28):
    d = "M" + " L".join(f"{cx + (r if (i % 4) in (1, 2) else r * .8) * math.cos(math.radians(rot + i * 90 / n)):.2f},{cy + (r if (i % 4) in (1, 2) else r * .8) * math.sin(math.radians(rot + i * 90 / n)):.2f}" for i in range(4 * n)) + " Z"
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/><circle cx="{cx}" cy="{cy}" r="{r * hub:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="{sw}"/>'


def tiles():
    I5 = f'stroke="{INK}" stroke-width="0.5"'
    # a car's steering from above: wheel, gear, bar, two front wheels
    car = (f'<path d="M6,12 L50,12" stroke="{INK}" stroke-width="1.2"/>'
           f'<rect x="3" y="5" width="5" height="14" rx="1.6" fill="#3b3f46" {I5} transform="rotate(14 5.5 12)"/><rect x="48" y="5" width="5" height="14" rx="1.6" fill="#3b3f46" {I5} transform="rotate(14 50.5 12)"/>'
           f'<path d="{rack_path(16, 40, 11, 2.0, 1.4, 3)}" fill="{SUN}" {I5}/>' + cog(28, 6.6, 4.0, 10, CORAL, rot=4)
           + f'<path d="M28,6.6 L36,21" stroke="{INK}" stroke-width="2"/><path d="M28,6.6 L36,21" stroke="{IRON}" stroke-width="1.2"/><ellipse cx="37" cy="21" rx="7" ry="3.6" fill="none" stroke="{INK}" stroke-width="2.2"/><ellipse cx="37" cy="21" rx="7" ry="3.6" fill="none" stroke="{SKY}" stroke-width="1.2"/>'
           + arc(28, 6.6, 5.6, 5.6, 150, 30, w=0.8, hs=2.2) + arrow(16, 17.6, 8.5, 17.6, w=0.9, hs=2.6))
    tile("life-car.svg", car, "A car's steering seen from above: the steering wheel turns a gear, the gear slides a bar with teeth, and the bar turns the two front wheels.")
    a = -17
    train = (f'<path d="M0,27 L0,26.4 L56,9.6 L56,27 Z" fill="#8fb48c" {I5}/><g transform="translate(28,17.2) rotate({a}) scale(0.86)"><path d="{rack_path(-40, 40, 1.6, 2.2, 1.5, 1.8)}" fill="{IRON}" {I5}/>'
             + cog(0, -3.0, 3.9, 10, SUN, rot=9)
             + f'<path d="M-15,-4.4 L15,-4.4 L15,-14 Q15,-16 13,-16 L-13,-16 Q-15,-16 -15,-14 Z" fill="{CORAL}" {I5}/>' + "".join(f'<rect x="{x}" y="-13.4" width="5.4" height="4.6" rx="0.6" fill="#dcebf7" {I5}/>' for x in (-12.6, -5.8, 1, 7.8))
             + cog(0, -3.0, 3.9, 10, SUN, rot=9) + f'<circle cx="-10" cy="-2.6" r="2.6" fill="#3b3f46" {I5}/><circle cx="10" cy="-2.6" r="2.6" fill="#3b3f46" {I5}/>' + arrow(18, -9, 26, -9, w=1.0, hs=2.8) + "</g>")
    tile("life-train.svg", f'<rect x="0" y="0" width="56" height="26" fill="#e8f1f8"/>' + train, "A mountain train climbs a steep track. A gear under the train turns in the teeth of the track.")
    ms, mk, mt = microscope(22, 25.6, 0.42, up=3)
    mic = ms + arc(mk[0], mk[1], 3.4, 3.4, 60, -200, w=0.7, hs=2.0) + arrow(12.4, 10.5, 12.4, 5, w=0.9, hs=2.6) + arrow(12.4, 9.6, 12.4, 15, w=0.9, hs=2.6)
    mic += f'<path d="{rack_path(-9, 9, 0, 2.6, 1.7, 2.6)}" transform="translate(40,13) rotate(90)" fill="{BRASS}" {I5}/>' + cog(45.6, 13, 4.6, 10, CORAL, rot=9) + arc(45.6, 13, 6.4, 6.4, 60, -60, w=0.7, hs=2.0) + arrow(34.6, 15.6, 34.6, 9.6, w=0.9, hs=2.6)
    tile("life-microscope.svg", mic, "A microscope with a knob on its side; beside it the gear and the straight bar with teeth behind the knob. The knob turns, the tube moves up or down.")
    # left: the greenhouse with its roof window open; right, larger: handle, gear, bar and window
    gh = (f'<path d="M2,25 L2,14 L13,6 L24,14 L24,25 Z" fill="#e6f3ee" {I5}/><path d="M2,14 H24 M9.3,25 V14 M16.7,25 V14" stroke="{INK}" stroke-width="0.4"/>'
          f'<path d="M13,6 L24.6,5.4" stroke="{INK}" stroke-width="1.6"/><path d="M13,6 L24.6,5.4" stroke="#bfe0ef" stroke-width="0.8"/><path d="M20.4,14 V5.8" stroke="{INK}" stroke-width="1.4"/><path d="M20.4,14 V5.8" stroke="{SUN}" stroke-width="0.7"/>'
          + "".join(f'<path d="M{x},25 V{y}" stroke="{LEAF}" stroke-width="0.9"/><ellipse cx="{x - 1.5}" cy="{y + 1}" rx="1.8" ry="0.9" fill="{LEAF}"/><ellipse cx="{x + 1.5}" cy="{y + .2}" rx="1.8" ry="0.9" fill="{LEAF}"/><circle cx="{x}" cy="{y + 3}" r="1" fill="{CORAL}"/>' for x, y in ((5.7, 18.4), (13, 17.6)))
          + f'<path d="M30,5.6 L54,3.4" stroke="{INK}" stroke-width="2"/><path d="M30,5.6 L54,3.4" stroke="#bfe0ef" stroke-width="1.1"/><circle cx="30" cy="5.6" r="1.1" fill="#ffffff" {I5}/>'
          + f'<path d="{rack_path(-9, 11, 0, 2.6, 1.7, 2.6)}" transform="matrix(0 1 1 0 47 14)" fill="{SUN}" {I5}/>' + cog(41.4, 15, 4.6, 10, CORAL, rot=9)
          + f'<path d="M41.4,15 L33.8,21.4" stroke="{INK}" stroke-width="1.6"/><circle cx="33.8" cy="21.4" r="1.7" fill="{IRON}" {I5}/>'
          # the gear stands left of the bar: turned anticlockwise, it pushes the bar up
          + arc(41.4, 15, 6.7, 6.7, 95, 200, w=0.8, hs=2.2) + arrow(53, 15.5, 53, 8.5, w=0.9, hs=2.6))
    tile("life-greenhouse.svg", gh, "A greenhouse with its roof window open; beside it, larger: a handle turns a gear, and the gear pushes a bar with teeth up against the window.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-2"], "difficulty 2", 66, 1),
             (["icon-clock"], "35 min (6–8), 45 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.8 h, about 40 g (slicer estimate)", 3, 9),
             (["icon-warning"], "grown-up: start with the Grown-up check", 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    p.raw(cog(6.5, 20.5, 3.3, 11, CORAL) + T(11.5, 22.0, "from home: nothing · uses the gears, pins and knob of the gear station (station 2)", size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: finish the gate (activity F)
def activity():
    """type F, finish the drawing: the drawn teeth and the gap of six come from one pitch"""
    H = 92.0
    pg = ColourPage("Finish the gate", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour and finish. The courtyard gate, a wide sliding gate with a straight bar of teeth along its bottom edge. A gear stands under the bar; Signora Ines turns it with a big handle. In the middle of "
                        "the bar the teeth are missing: there is only a dotted line. Teo and Pia wait well back behind a painted line, Coil on a flowerpot beside them.")
    ln = lambda d, w=0.6, x="": f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
    bx = lambda x, y, w, h, s=0.6, r=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#ffffff" stroke="{INK}" stroke-width="{s}"/>'
    GY = 78.0
    o = ln(f"M0,{GY} H182", 0.6)
    # wall and posts
    o += bx(0, 14, 14, GY - 14, 0.7) + "".join(ln(f"M0,{y} H14", 0.4) for y in range(22, 78, 8)) + "".join(ln(f"M{x},{y} v8", 0.4) for i, y in enumerate(range(14, 74, 8)) for x in ((5, 10) if i % 2 else (2.5, 7.5)))
    o += bx(-1, 10, 17, 4.4, 0.7) + bx(134, 14, 9, GY - 14, 0.7) + bx(132.6, 10, 11.8, 4.4, 0.7)
    # the gate
    G0, G1, GT, GB = 26.0, 131.0, 20.0, 50.0
    o += bx(G0, GT, G1 - G0, GB - GT, 0.8) + bx(G0 + 3, GT + 3, G1 - G0 - 6, GB - GT - 6, 0.5)
    o += "".join(ln(f"M{x},{GT + 3} V{GB - 3}", 0.5) for x in range(int(G0) + 9, int(G1) - 3, 8))
    # the toothed bar under it: one pitch for the drawn and the missing teeth
    PT, TH, BB = 6.4, 4.4, 54.6
    X0 = G0 + 2.0
    N = int((G1 - G0 - 4) / PT)
    gap0 = 5
    def teeth(i0, i1):
        d = ""
        for i in range(i0, i1):
            a = X0 + PT * i
            d += f" L{a + PT * .18:.2f},{BB} L{a + PT * .34:.2f},{BB + TH} L{a + PT * .66:.2f},{BB + TH} L{a + PT * .82:.2f},{BB}"
        return d
    xa, xb, xe = X0 + PT * gap0, X0 + PT * (gap0 + 6), X0 + PT * N
    o += ln(f"M{X0},{GB} L{X0},{BB}" + teeth(0, gap0) + f" L{xa:.2f},{BB}", 0.8)
    o += ln(f"M{xb:.2f},{BB}" + teeth(gap0 + 6, N) + f" L{xe:.2f},{BB} L{xe:.2f},{GB}", 0.8)
    o += ln(f"M{xa + .8:.2f},{BB} H{xb - .4:.2f}", 0.8, ' stroke-dasharray="0.1 2.1"')
    # the gear under the bar, just left of the gap: same pitch round its edge
    n = 14
    R = PT * n / 2 / math.pi
    gx, gy = X0 + PT * (gap0 - 2), BB + TH / 2 + R
    pts = []
    for i in range(n):
        c = 360.0 / n
        b0 = -90 + c * i
        for f, r in ((-.34, R - TH / 2 - .3), (-.17, R + TH / 2 - .7), (.17, R + TH / 2 - .7), (.34, R - TH / 2 - .3)):
            t = math.radians(b0 + c * f)
            pts.append((gx + r * math.cos(t), gy + r * math.sin(t)))
    o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.8" stroke-linejoin="round"/>' + f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
    p.raw(o)
    act_people(p, gx, gy, GY, ln, bx, T)
    pg.save(F("activity.svg"))


def act_people(p, gx, gy, GY, ln, bx, T):
    # Signora Ines turns the gear with a big handle
    hx, hy = gx - 13, gy - 5
    ines = Person(p, "ines", 17.5, 88, 58, "smile", "r")
    d = math.hypot(hx - gx, hy - gy)
    ux, uy = (hx - gx) / d * 1.5, (hy - gy) / d * 1.5
    p.raw(f'<path d="M{gx - uy - ux:.2f},{gy + ux - uy:.2f} L{hx - uy + ux:.2f},{hy + ux + uy:.2f} L{hx + uy + ux:.2f},{hy - ux + uy:.2f} L{gx + uy - ux:.2f},{gy - ux - uy:.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round"/>'
          + f'<circle cx="{gx:.2f}" cy="{gy:.2f}" r="0.9" fill="{INK}"/>' + bx(hx - 1.6, hy - 6.2, 3.2, 6.6, 0.6, 1))
    ines.arm("l").arm("r", (hx, hy - 3), elbow="down")
    # the painted line, the children well behind it, Coil on a flowerpot
    p.raw(ln(f"M146,{GY} L141,91.4", 1.4, ' stroke-dasharray="3 1.6"'))
    teo = Person(p, "teo", 153, 90, 44, "cheer", "l").arms()
    pia = Person(p, "pia", 167.5, 90, 45, "open", "l").arms()
    p.raw(f'<path d="M174,83 L181,83 L180,90 L175,90 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    p.coil("idle", x=177.4, base=83, h=5, face="l")
    p.raw(f'<g transform="rotate(180 160 7)">' + T(160, 8.6, "Answer: 6 teeth.", size=3.95, weight=600) + "</g>")


def whos_who(cast):
    import whoswho as WW
    WW.whoswho([c for c in ["mira", "teo", "pia", "coil", "ines"] if c in cast], F("whoswho.svg"))


tail_lint()
CAST = check_names(list(zip((4, 5, 6, 11, 12), STORY)), item="MC+2")
whos_who(CAST)
cover()
mapmark()
tiles()
facts()
activity()
print("comic pages written")
