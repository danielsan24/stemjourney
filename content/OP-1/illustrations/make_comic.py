#!/usr/bin/env python3
"""OP-1 comic script (14-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/OP-1/script.md after the stage 2C fixes (every bubble, caption and sound word is the script's, unchanged).
22 panels: part 1 = panels 1-12 (booklet pages 4-6, four a page), part 2 = panels 13-22 (pages 11-12, five a page:
2 + 1 wide + 2). Also the cover picture, the facts strip, the who's who strip, the map panel, the everyday-life tiles and
the page-14 colouring page (type K).
The camera in the story is the CAD render of make_comic_figs.py (run it first): cad-cam-1.svg (lid 1 on), cad-cam-2.svg.

Story rules (script.md, 'Held on every panel'): on the landing the children stand on the landing floor, away from the top
step, with a grown-up beside them; nobody looks through anything on the landing; the camera is used only in the Hum Room,
standing still, with Ines within reach; the printer runs with the children away from it; no sun drawn anywhere. Before
page 11 no picture shows what is on the camera's screen; the only street picture is the fuzzy wall picture from the coin
hole in the shutter (the given). No words in the art except the marks 1 and 2 on the lids and 13 / 14 on the map.

Run: .venv/bin/python content/OP-1/illustrations/make_comic.py
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402
import figlib as G  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WALL, WALL_D, FLOOR, FLOOR_D = "#efe2cc", "#d9c7a8", "#b98a55", "#8a6438"
SHUT, SHUT_D = "#8b5a33", "#5e3b20"
NIGHT = "#1b2a4a"
_ASSETS = open(os.path.join(ROOT, "design", "style", "assets.svg"), encoding="utf-8").read()

# ---------------------------------------------------------------- characters with re-posed arms
# symbol units (200 x 200 viewBox): shoulders, hanging hands, skin, sleeve, stroke widths (read from assets.svg)
ARM = {
    "teo": dict(sh={"L": (86, 121), "R": (114, 121)}, hd={"L": (79, 154), "R": (121, 154)}, skin="#6f4a33",
                sleeve="#7a4fa3", short=True, w=(12.9, 8.5), head=(100, 86, 26)),
    "pia": dict(sh={"L": (84, 105), "R": (116, 105)}, hd={"L": (77, 142), "R": (123, 142)}, skin="#f3d2b3",
                sleeve="#e0a100", short=True, w=(13.4, 9.0), head=(100, 66, 28)),
    "mira": dict(sh={"L": (83, 101), "R": (117, 101)}, hd={"L": (76, 140), "R": (124, 140)}, skin="#b07a52",
                 sleeve="#ffffff", stripe="#2f6fb0", short=False, w=(13.9, 9.5), head=(100, 60, 27)),
    "ines": dict(sh={"L": (80, 84), "R": (120, 84)}, hd={"L": (74, 128), "R": (126, 128)}, elbow={"L": "71.1,105.2", "R": "128.9,105.2"},
                 skin="#dcae8a", sleeve="#2f6fb0", short=False, w=(15.4, 11.0), head=(100, 48, 22)),
    "rosa": dict(sh={"L": (82, 94), "R": (118, 94)}, hd={"L": (75, 131), "R": (125, 131)}, skin="#c9906a",
                 sleeve="#7a4fa3", short=False, w=(13.9, 9.5), head=(100, 54, 23)),
}
LINE = {"on": False}       # the colouring page: inline symbols get the --line suffix its href rewrite expects


def _fmt(v):
    return f"{v:g}"


def posed(p, who, face, x, base, h, L=None, R=None, pose="stand"):
    """p.char(who, pose, face) with the arm on side 'L' (viewer's left) and/or 'R' re-drawn so its hand ends at the
    panel point L / R (x, y); the hanging arm is removed from the symbol. The hand stays attached to its own shoulder."""
    p.char(who, pose, face, x=x, base=base, h=h)
    sid = f"{who}-{pose}-{face}" if face else f"{who}-{pose}"
    i = _ASSETS.index(f'id="{sid}"')
    j = _ASSETS.index("</symbol>", i)
    sym = _ASSETS[i:j]
    body = sym[sym.index(">", sym.index("<g")) + 1:]
    body = body[:body.rindex("</g>")] if body.rstrip().endswith("</g>") else body
    a = ARM[who]
    k = h / 200.0
    left, top = x - 100 * k, base - 190 * k
    U = lambda px, py: ((px - left) / k, (py - top) / k)
    arms = ""
    for side, tgt in (("L", L), ("R", R)):
        if tgt is None:
            continue
        sx, sy = a["sh"][side]
        hx, hy = a["hd"][side]
        body = re.sub(r'<path d="M%s,%s[^"]*"[^>]*/>' % (_fmt(sx), _fmt(sy)), "", body)
        if "elbow" in a:
            body = re.sub(r'<path d="M%s[^"]*"[^>]*/>' % re.escape(a["elbow"][side]), "", body)
        body = re.sub(r'<circle cx="%s" cy="%s"[^>]*/>' % (_fmt(hx), _fmt(hy)), "", body)
        tx, ty = U(*tgt)
        out = -1 if side == "L" else 1
        mx, my = (sx + tx) / 2, (sy + ty) / 2
        L_ = math.hypot(tx - sx, ty - sy) or 1
        nx, ny = -(ty - sy) / L_, (tx - sx) / L_
        if nx * out < 0:
            nx, ny = -nx, -ny
        bend = min(14.0, 0.22 * L_)
        cx, cy = mx + nx * bend, my + ny * bend
        d = f"M{sx},{sy} Q{cx:.1f},{cy:.1f} {tx:.1f},{ty:.1f}"
        wo, wi = a["w"]
        arms += f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{wo}" stroke-linecap="round"/>'
        if a["short"]:
            arms += f'<path d="{d}" fill="none" stroke="{a["skin"]}" stroke-width="{wi}" stroke-linecap="round"/>'
            ux, uy = (cx - sx), (cy - sy)
            ul = math.hypot(ux, uy) or 1
            ex, ey = sx + ux / ul * 8.0, sy + uy / ul * 8.0
            arms += (f'<path d="M{sx},{sy} L{ex:.1f},{ey:.1f}" stroke="{INK}" stroke-width="{wo + 2.5}" stroke-linecap="round"/>'
                     f'<path d="M{sx},{sy} L{ex:.1f},{ey:.1f}" stroke="{a["sleeve"]}" stroke-width="{wi + 2.0}" stroke-linecap="round"/>')
        else:
            arms += f'<path d="{d}" fill="none" stroke="{a["sleeve"]}" stroke-width="{wi}" stroke-linecap="round"/>'
            if "stripe" in a:
                arms += (f'<path d="{d}" fill="none" stroke="{a["stripe"]}" stroke-width="{wi}" stroke-dasharray="3.6 3.6" '
                         f'stroke-linecap="butt"/>')
        arms += f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="5.8" fill="{a["skin"]}" stroke="{INK}" stroke-width="2.2"/>'
    nid = f"op1-{who}-{face}-{int(x * 10)}-{int(base * 10)}-{p.page.first + p.i}"
    sym_id = nid + ("--line" if LINE["on"] else "")
    p.layers[-1] = ("raw", f'<defs><symbol id="{sym_id}" viewBox="0 0 200 200"><g stroke-linecap="round" stroke-linejoin="round">'
                           f'{body}{arms}</g></symbol></defs>'
                           f'<use href="#{nid}" x="{left:.2f}" y="{top:.2f}" width="{200 * k:.2f}" height="{h:.2f}"/>')
    return P_(x, base, h)


class P_:
    """symbol units -> panel mm for a character drawn at (x, base, h)"""

    def __init__(self, x, base, h):
        self.k = h / 200.0
        self.left, self.top = x - 100 * self.k, base - 190 * self.k

    def __call__(self, u, v):
        return self.left + u * self.k, self.top + v * self.k


def eyes(who, face, x, base, h):
    """the two eyes (viewer's left, right) in panel mm"""
    hx, hy, hr = ARM[who]["head"]
    g = {"l": -1, "r": 1}.get(face, 0)
    c = hx + g * 5.0
    P = P_(x, base, h)
    return P(c - 9.8, hy + 0.5), P(c + 9.8, hy + 0.5)


def hand(who, x, y, h):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{5.8 * h / 200:.2f}" fill="{ARM[who]["skin"]}" stroke="{INK}" stroke-width="{2.2 * h / 200:.2f}"/>'


def palm(who, x, y, h):
    """an open hand held up, fingers up (a stop sign), centred on the hand point (x, y)"""
    k = h / 200.0
    sk, o = ARM[who]["skin"], ""
    for dx in (-3.6, -1.2, 1.2, 3.6):
        a, b = (x + dx * k, y - 2.0 * k), (x + dx * 1.1 * k, y - 9.5 * k)
        o += (f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{INK}" stroke-width="{4.4 * k:.2f}" stroke-linecap="round"/>'
              f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{sk}" stroke-width="{2.2 * k:.2f}" stroke-linecap="round"/>')
    return o + hand(who, x, y, h)


def cam_img(lid, x_right, yc, hh):
    """the camera (CAD render, lying, lid at the left) with its right end (the rim) at x_right, centred on yc,
    hh mm tall; returns (markup, box, (rim_x, rim_y), lid point)"""
    m, w, h_ = nest_svg(F(f"cad-cam-{lid}.svg"), 0, 0, h=hh)
    x0, y0 = x_right - w, yc - hh * 0.55
    m, w, h_ = nest_svg(F(f"cad-cam-{lid}.svg"), x0, y0, h=hh)
    return m, (x0, y0, x0 + w, y0 + h_), (x_right, yc), (x0 + 0.1 * w, y0 + 0.62 * h_)


def look(p, who, x, base, h, lid=1, at_eye=True, cover=True, gap=0.0):
    """who looks into the camera (face 'l': the camera points left, to the window). at_eye: the rim rests round the
    viewer-left eye and the other hand covers the other eye; at_eye False: the camera a hand away from the face."""
    eL, eR = eyes(who, "l", x, base, h)
    k = h / 200.0
    hh = 40 * k
    xr = eL[0] + 4.5 * k - gap
    cm, box, rim, lidp = cam_img(lid, xr, eL[1], hh)
    hold = (box[0] + (box[2] - box[0]) * 0.55, box[3] - 2 * k)
    Rt = (eR[0] + 1 * k, eR[1]) if cover else None
    posed(p, who, "l", x, base, h, L=hold, R=Rt)
    p.raw(cm + hand(who, hold[0], hold[1], h))
    return box, lidp


# ---------------------------------------------------------------- the street picture (wall, screen, window)
def street(w, h, bus=True, people=False):
    """Spindle Street, upright, in a w x h box from (0, 0): sky, three houses, a tree, a lamp post, the red bus 9"""
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#bfe0f5"/>',
         f'<rect x="0" y="{h * 0.8:.2f}" width="{w:.2f}" height="{h * 0.2:.2f}" fill="#9aa3ad"/>']
    hs = [(0.02, 0.34, 0.36, "#e8b48a"), (0.36, 0.30, 0.46, "#d98c6a"), (0.66, 0.32, 0.30, "#e8cf8a")]
    for x0, ww, top, col in hs:
        X0, W, T = x0 * w, ww * w, top * h
        o.append(f'<rect x="{X0:.2f}" y="{T:.2f}" width="{W:.2f}" height="{h * 0.8 - T:.2f}" fill="{col}" stroke="{INK}" stroke-width="{w * 0.006:.2f}"/>')
        o.append(f'<path d="M{X0 - w * 0.01:.2f},{T:.2f} L{X0 + W / 2:.2f},{T - h * 0.12:.2f} L{X0 + W + w * 0.01:.2f},{T:.2f} Z" fill="#8c4b3a" stroke="{INK}" stroke-width="{w * 0.006:.2f}"/>')
        for r_ in range(2):
            for c_ in range(2):
                o.append(f'<rect x="{X0 + W * (0.18 + 0.42 * c_):.2f}" y="{T + (h * 0.8 - T) * (0.12 + 0.4 * r_):.2f}" '
                         f'width="{W * 0.22:.2f}" height="{(h * 0.8 - T) * 0.22:.2f}" fill="#fdf6d8" stroke="{INK}" stroke-width="{w * 0.004:.2f}"/>')
    # tree and lamp post
    o.append(f'<rect x="{w * 0.33:.2f}" y="{h * 0.55:.2f}" width="{w * 0.025:.2f}" height="{h * 0.26:.2f}" fill="#7a5230"/>'
             f'<circle cx="{w * 0.343:.2f}" cy="{h * 0.5:.2f}" r="{w * 0.075:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="{w * 0.005:.2f}"/>')
    o.append(f'<rect x="{w * 0.9:.2f}" y="{h * 0.42:.2f}" width="{w * 0.012:.2f}" height="{h * 0.4:.2f}" fill="{INK}"/>'
             f'<circle cx="{w * 0.906:.2f}" cy="{h * 0.41:.2f}" r="{w * 0.022:.2f}" fill="{SUN}" stroke="{INK}" stroke-width="{w * 0.004:.2f}"/>')
    if bus:
        bx, by, bw, bh = w * 0.48, h * 0.62, w * 0.34, h * 0.2
        o.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}" rx="{bh * 0.15:.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="{w * 0.006:.2f}"/>')
        for i in range(4):
            o.append(f'<rect x="{bx + bw * (0.06 + 0.23 * i):.2f}" y="{by + bh * 0.15:.2f}" width="{bw * 0.17:.2f}" height="{bh * 0.35:.2f}" fill="#dceefb"/>')
        for t in (0.22, 0.8):
            o.append(f'<circle cx="{bx + bw * t:.2f}" cy="{by + bh:.2f}" r="{bh * 0.2:.2f}" fill="{INK}"/>')
    return "".join(o)


_FID = [0]


def picture(x, y, w, h, turn="flip", blur=0.0, dim=0.0, frame=None, bus=True, window_bars=False):
    """the street picture in a box: turn 'flip' (top to bottom only: the landing wall seen facing it), 'half' (turned
    round by half a turn: the camera's screen seen from behind), None (upright); blur in mm; dim 0..1 (dark veil)"""
    _FID[0] += 1
    fid = f"op1pic{_FID[0]}"
    tr = {"flip": f"translate(0,{h:.2f}) scale(1,-1)", "half": f"rotate(180 {w / 2:.2f} {h / 2:.2f})", None: ""}[turn]
    filt = (f'<filter id="{fid}b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{blur:.2f}"/></filter>'
            if blur else "")
    inner = street(w, h, bus=bus)
    if window_bars:
        inner += (f'<path d="M{w / 2:.2f},0 V{h:.2f} M0,{h * 0.45:.2f} H{w:.2f}" stroke="#f2f2f2" stroke-width="{w * 0.05:.2f}"/>'
                  f'<rect x="{w * 0.025:.2f}" y="{h * 0.025:.2f}" width="{w * 0.95:.2f}" height="{h * 0.95:.2f}" fill="none" stroke="#f2f2f2" stroke-width="{w * 0.05:.2f}"/>'
                  f'<path d="M{w * 0.08:.2f},{h * 0.95:.2f} h{w * 0.14:.2f} l-{w * 0.02:.2f},-{h * 0.1:.2f} h-{w * 0.1:.2f} Z" fill="{CORAL}"/>'
                  f'<path d="M{w * 0.15:.2f},{h * 0.85:.2f} q-{w * 0.06:.2f},-{h * 0.1:.2f} -{w * 0.03:.2f},-{h * 0.2:.2f} M{w * 0.15:.2f},{h * 0.85:.2f} q{w * 0.04:.2f},-{h * 0.12:.2f} {w * 0.07:.2f},-{h * 0.16:.2f}" '
                  f'stroke="{LEAF}" stroke-width="{w * 0.025:.2f}" fill="none"/>')
    o = [f'<clipPath id="{fid}c"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.04:.2f}"/></clipPath>{filt}',
         f'<g transform="translate({x:.2f},{y:.2f})"><g clip-path="url(#{fid}c)"><g {"filter=" + chr(34) + "url(#" + fid + "b)" + chr(34) if blur else ""}>'
         f'<g transform="{tr}">{inner}</g></g>']
    if dim:
        o.append(f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#000" opacity="{dim:.2f}"/>')
    o.append("</g>")
    if frame:
        o.append(f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.04:.2f}" fill="none" stroke="{frame}" stroke-width="0.8"/>')
    o.append("</g>")
    return "".join(o)


def screen_inset(x, y, s, content, leader=None):
    """the camera's paper screen seen down the viewer: the CAD opening (VIEW_IN, square, INNER_R corners) inside the rim
    (RIM_OUT), s mm per world mm; content(x, y, w, h) draws into the opening"""
    X = G.X
    R_, V = X.RIM_OUT * s, X.VIEW_IN * s
    o = ""
    if leader:
        o += f'<path d="M{leader[0]:.2f},{leader[1]:.2f} L{x + R_ / 2:.2f},{y + R_ / 2:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>'
    o += (f'<rect x="{x:.2f}" y="{y:.2f}" width="{R_:.2f}" height="{R_:.2f}" rx="{X.RIM_CORNER * s:.2f}" fill="{G.PLA}" stroke="{INK}" stroke-width="0.7"/>')
    vx, vy = x + (R_ - V) / 2, y + (R_ - V) / 2
    o += content(vx, vy, V, V)
    o += f'<rect x="{vx:.2f}" y="{vy:.2f}" width="{V:.2f}" height="{V:.2f}" rx="{X.INNER_R * s:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
    return o


def grey_screen(x, y, w, h):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#9a9ea4"/>'


def window_on_screen(blur, dim, sharp_bars=True):
    """the Hum Room window on the screen: the whole frame inside, about 39/46 of the opening tall (oracle img_max at 2 m),
    turned round by half a turn (the plant on the sill now at the top right)"""
    frac = G.ORC["img_max"] / G.X.VIEW_IN

    def c(x, y, w, h):
        ww = w * frac * 0.82
        hh = h * frac
        return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#f4f1ea"/>'
                + f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#000" opacity="{0.55 * dim:.2f}"/>'
                + picture(x + (w - ww) / 2, y + (h - hh) / 2, ww, hh, turn="half", blur=blur, dim=0.6 * dim, window_bars=True))
    return c


def street_on_screen(blur=0.0, dim=0.3):
    def c(x, y, w, h):
        return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#f4f1ea"/>'
                + picture(x + w * 0.04, y + h * 0.1, w * 0.92, h * 0.8, turn="half", blur=blur, dim=dim))
    return c


# ---------------------------------------------------------------- places
def landing(p, shutter_x=None, wall_pic=None, stairs=None, chair=None, lift=None, floor=0.8):
    """the third-floor landing, drawn in panel mm: wall, floorboards, the closed wooden shutter with its coin hole,
    the top of the stairs with its banister, Rosa's chair, the lift doors"""
    w, h = p.w, p.h
    fy = h * floor
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{fy:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{fy - 4:.2f}" width="{w:.2f}" height="4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>',
         f'<rect x="0" y="{fy:.2f}" width="{w:.2f}" height="{h - fy:.2f}" fill="{FLOOR}"/>']
    for i in range(1, 7):
        o.append(f'<path d="M0,{fy + (h - fy) * i / 7:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.4"/>')
    if lift is not None:
        lx, lw = lift
        o.append(f'<rect x="{lx:.2f}" y="{fy - 72:.2f}" width="{lw:.2f}" height="72" fill="#c6ccd3" stroke="{INK}" stroke-width="0.6"/>'
                 f'<rect x="{lx + 3:.2f}" y="{fy - 69:.2f}" width="{lw - 6:.2f}" height="69" fill="#8d97a3" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{lx + 3:.2f}" y="{fy - 69:.2f}" width="{(lw - 6) * 0.18:.2f}" height="69" fill="#dfe3e8" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{lx + 3 + (lw - 6) * 0.82:.2f}" y="{fy - 69:.2f}" width="{(lw - 6) * 0.18:.2f}" height="69" fill="#dfe3e8" stroke="{INK}" stroke-width="0.5"/>')
    if shutter_x is not None:
        sx, sw, sy, sh = shutter_x
        o.append(f'<rect x="{sx - 4:.2f}" y="{sy - 4:.2f}" width="{sw + 8:.2f}" height="{sh + 8:.2f}" fill="#f6f1e6" stroke="{INK}" stroke-width="0.6"/>')
        for i in range(2):
            o.append(f'<rect x="{sx + sw * i / 2:.2f}" y="{sy:.2f}" width="{sw / 2:.2f}" height="{sh:.2f}" fill="{SHUT}" stroke="{INK}" stroke-width="0.5"/>')
        n = max(5, int(sh / 3.2))
        for i in range(1, n):
            yy = sy + sh * i / n
            o.append(f'<path d="M{sx + 1.2:.2f},{yy:.2f} H{sx + sw / 2 - 1.2:.2f} M{sx + sw / 2 + 1.2:.2f},{yy:.2f} H{sx + sw - 1.2:.2f}" stroke="{SHUT_D}" stroke-width="0.7"/>')
        o.append(f'<rect x="{sx - 4:.2f}" y="{sy + sh + 2:.2f}" width="{sw + 8:.2f}" height="2.4" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
        hx, hy = sx + sw * 0.7, sy + sh * 0.46
        o.append(f'<ellipse cx="{hx:.2f}" cy="{hy:.2f}" rx="1.9" ry="1.6" fill="{SHUT_D}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="1.05" fill="#fff6c8" stroke="#f0c24a" stroke-width="0.35"/>')
        p.hole = (hx, hy)
    if stairs is not None:
        tx, side = stairs              # the top step's edge at x; the stairs go down to the right (+1) or left (-1)
        x1 = w if side > 0 else 0
        o.append(f'<path d="M{tx:.2f},{fy:.2f} L{x1:.2f},{fy:.2f} L{x1:.2f},{h:.2f} L{tx:.2f},{h:.2f} Z" fill="#7d5a3a"/>')
        for i in range(4):
            yy = fy + 5 + i * 7
            o.append(f'<path d="M{tx + side * (2 + i * 5):.2f},{yy:.2f} H{x1:.2f}" stroke="{INK}" stroke-width="0.6"/>')
        o.append(f'<path d="M{tx:.2f},{fy - 30:.2f} L{x1:.2f},{fy - 30 + 24:.2f}" stroke="{FLOOR_D}" stroke-width="2.6" stroke-linecap="round"/>')
        for i in range(6):
            bx = tx + side * (2 + i * 4.2)
            if (x1 - bx) * side < 0:
                break
            yt = fy - 30 + 24 * (bx - tx) / (x1 - tx)
            o.append(f'<path d="M{bx:.2f},{yt:.2f} V{fy + i * 2:.2f}" stroke="{FLOOR_D}" stroke-width="1.1"/>')
        o.append(f'<rect x="{tx - side * 1.5 - 1.5:.2f}" y="{fy - 33:.2f}" width="3" height="34" fill="{FLOOR_D}" stroke="{INK}" stroke-width="0.4"/>')
    if chair is not None:
        cx, cbase, ck = chair
        o.append(f'<g transform="translate({cx:.2f},{cbase:.2f}) scale({ck:.3f})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
                 f'<rect x="-11" y="-44" width="3" height="44" fill="{FLOOR_D}"/><rect x="8" y="-44" width="3" height="44" fill="{FLOOR_D}"/>'
                 f'<rect x="-11" y="-44" width="22" height="12" rx="1.5" fill="{FLOOR}"/>'
                 f'<rect x="-13" y="-22" width="26" height="4" rx="1" fill="{FLOOR}"/>'
                 f'<rect x="-12" y="-18" width="2.6" height="18" fill="{FLOOR_D}"/><rect x="9.4" y="-18" width="2.6" height="18" fill="{FLOOR_D}"/>'
                 f'<rect x="-10" y="-25" width="20" height="4" rx="2" fill="{PLUM}"/></g>')
    if wall_pic is not None:
        x, y, ww, hh = wall_pic
        o.append(picture(x, y, ww, hh, turn="flip", blur=0.9, dim=0.18))
    p.raw("".join(o))
    return fy


WALL_S = "#e2d0b2"      # the side wall, in shade


def wall_picture(x, y, w, h):
    """the shutter's picture on the landing wall: upside down (top to bottom), faint and low in contrast (judge M,
    round 1: the coin hole's blur is about 20 mm on a wall 2.5 m away, smaller in angle than lid 1's; what the dark
    viewer fixes is faintness), so washed out by the landing's own light. Judge M r4 (fx-r6-OP-1-5): faint, but no
    blurrier than the lid-1 inset on page 11 (spec section 12: wall 0.009 rad vs lid 1 0.038 rad)"""
    return (picture(x, y, w, h, turn="flip", blur=0.08, dim=0.1)
            + f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.04:.2f}" fill="{WALL}" opacity="0.62"/>')


def side_wall(p, side, xe, fy, sh_u=(0.3, 0.72), sh_v=(0.16, 0.5), ledge=True):
    """a side wall of the landing drawn in perspective (judge D, round 1: the picture is on the wall FACING the hole),
    from the panel edge (near) to x = xe (the corner with the back wall); side 'l' or 'r'. The closed shutter with its
    coin hole sits on it. Returns the hole point and the ledge point."""
    w, h = p.w, p.h
    x_near = 0.0 if side == "l" else w

    def X(u):
        return x_near + (xe - x_near) * u

    def Y(u, v):
        top, bot = -14.0 + 14.0 * u, (h + 4.0) + (fy - h - 4.0) * u
        return top + (bot - top) * v

    def q(u0, u1, v0, v1):
        return f"M{X(u0):.2f},{Y(u0, v0):.2f} L{X(u1):.2f},{Y(u1, v0):.2f} L{X(u1):.2f},{Y(u1, v1):.2f} L{X(u0):.2f},{Y(u0, v1):.2f} Z"
    o = [f'<path d="{q(0, 1, 0, 1)}" fill="{WALL_S}" stroke="{INK}" stroke-width="0.5"/>',
         f'<path d="{q(0, 1, 0.965, 1)}" fill="{WALL_D}" stroke="{INK}" stroke-width="0.4"/>']
    u0, u1 = sh_u
    v0, v1 = sh_v
    o.append(f'<path d="{q(u0 - 0.05, u1 + 0.04, v0 - 0.05, v1 + 0.05)}" fill="#f6f1e6" stroke="{INK}" stroke-width="0.6"/>')
    um = (u0 + u1) / 2
    for a, b in ((u0, um), (um, u1)):
        o.append(f'<path d="{q(a, b, v0, v1)}" fill="{SHUT}" stroke="{INK}" stroke-width="0.5"/>')
        for i in range(1, 8):
            v = v0 + (v1 - v0) * i / 8
            o.append(f'<path d="M{X(a + 0.01):.2f},{Y(a + 0.01, v):.2f} L{X(b - 0.01):.2f},{Y(b - 0.01, v):.2f}" stroke="{SHUT_D}" stroke-width="0.6"/>')
    if ledge:
        o.append(f'<path d="{q(u0 - 0.07, u1 + 0.06, v1 + 0.06, v1 + 0.085)}" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
    hu, hv = u0 + (u1 - u0) * 0.72, v0 + (v1 - v0) * 0.46
    hx, hy = X(hu), Y(hu, hv)
    o.append(f'<ellipse cx="{hx:.2f}" cy="{hy:.2f}" rx="1.3" ry="1.7" fill="{SHUT_D}" stroke="{INK}" stroke-width="0.4"/>'
             f'<ellipse cx="{hx:.2f}" cy="{hy:.2f}" rx="0.75" ry="1.05" fill="#fff6c8" stroke="#f0c24a" stroke-width="0.35"/>')
    p.raw("".join(o))
    p.hole = (hx, hy)
    return (hx, hy), (X((u0 + u1) / 2), Y((u0 + u1) / 2, v1 + 0.06))


def beam(p, a, b, span=None):
    """the daylight from the hole, straight, ending on the wall picture; with span (y_top, y_bottom) a faint cone from
    the hole to the picture's top and bottom edges at x = b[0] (judge M r2 #34: the light fills the whole picture)"""
    if span:
        y0, y1 = span
        p.raw(f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{y0:.2f} L{b[0]:.2f},{y1:.2f} Z" fill="#fff3b0" opacity="0.28"/>'
              f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{y0:.2f} M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{y1:.2f}" stroke="#f0c24a" '
              f'stroke-width="0.3" opacity="0.8"/>')
        return
    p.raw(f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="#fff3b0" stroke-width="1.6" opacity="0.85" stroke-linecap="round"/>'
          f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="#f0c24a" stroke-width="0.35" opacity="0.9"/>')


def lights_off(p, a=0.32):
    p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="{NIGHT}" opacity="{a}"/>')


def hum_window(x, y, w, h):
    """the Hum Room's workshop window, showing Spindle Street in daylight (no sun drawn), a plant on its sill (left)"""
    return (f'<rect x="{x - 2:.2f}" y="{y - 2:.2f}" width="{w + 4:.2f}" height="{h + 4:.2f}" fill="#f2f2f2" stroke="{INK}" stroke-width="0.6"/>'
            + picture(x, y, w, h, turn=None, window_bars=True)
            + f'<rect x="{x - 4:.2f}" y="{y + h + 2:.2f}" width="{w + 8:.2f}" height="2.4" fill="#e6dccb" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x - 2:.2f}" y="{y - 2:.2f}" width="{w + 4:.2f}" height="{h + 4:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')


def table(x, y, w, d=7.0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{d:.2f}" fill="#c99a62" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + d:.2f}" width="3" height="30" fill="#a87b48" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 6:.2f}" y="{y + d:.2f}" width="3" height="30" fill="#a87b48" stroke="{INK}" stroke-width="0.5"/>')


def lid_on(x, y, n, size):
    """a lid seen at its outer face (the CAD outline: hole, numeral), size mm across"""
    return G.lid_front(x, y, size / 52.85, n)


def logbook_open(x, y, w, h, inner=""):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 1:.2f}" y="{y + 1:.2f}" width="{w / 2 - 1.2:.2f}" height="{h - 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="{x + w / 2 + 0.2:.2f}" y="{y + 1:.2f}" width="{w / 2 - 1.2:.2f}" height="{h - 2:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            + inner)


def wavy(x, y, w, n=3, dy=2.6, col=MIST):
    o = ""
    for i in range(n):
        yy = y + i * dy
        d = f"M{x:.2f},{yy:.2f} " + " ".join(f"q{w / 12:.2f},-0.8 {w / 6:.2f},0" for _ in range(6))
        o += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.45"/>'
    return o
# ---------------------------------------------------------------- bubbles: tails that end at the mouth (MC-3 helper)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


TAILS, TAIL_MAX, GOAL = [], 0.9, 0.88   # 0.9 face radii, as in every episode; the fix is always placement


def _tip(p, c, x, y, gap=0.8):
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, 2):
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
        return None, 99.0
    r = best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0
    for ch in p.chars:
        if ch is not c and any(_seg_hits(x, y, best[1], best[2], hx, hy, hr - 0.3) for hx, hy, hr in ch["faces"]):
            r = 9.0
    return (best[1], best[2]), r


def say(p, who, text, x, y, w=None, lines=None, avoid=(), auto=True, goal=None):
    """Bubble near (x, y) whose tail ends at the mouth; with auto=True the nearest grid position that gives a good
    tail is used, off faces, Pia's hearing aid, earlier bubbles, captions and `avoid` boxes (x0, y0, x1, y1)."""
    GOAL_ = goal or GOAL
    c = [c for c in p.chars if c["who"] == who][-1]
    p.say(who, text, x, y, w=w, lines=lines)
    bw, bh = p.bubbles[-1]["w"], p.bubbles[-1]["h"]
    p.bubbles.pop()
    boxes = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    boxes += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions]
    ears = [(fx + fr * 0.95, fy + 1.0, 3.2) for ch in p.chars if ch["who"] == "pia" for fx, fy, fr in ch["faces"][:1]]
    prev = p.bubbles[-1] if p.bubbles else None
    tails = [((b["cx"], b["cy"]), b["tail_to"]) for b in p.bubbles if b.get("tail_to")]

    def seg_box(a, b, box):
        for i in range(41):
            q = i / 40
            px, py = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
            if box[0] - 0.5 < px < box[2] + 0.5 and box[1] - 0.5 < py < box[3] + 0.5:
                return True
        return False

    def ok(cx, cy):
        x0, y0, x1, y1 = cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2
        if x0 < 1.5 or y0 < 1.5 or x1 > p.w - 1.5 or y1 > p.h - 1.5:
            return False
        for ch in p.chars:
            for fx, fy, fr in ch["faces"]:
                if math.hypot(min(max(fx, x0), x1) - fx, min(max(fy, y0), y1) - fy) < fr + 0.6:
                    return False
        for ex, ey, er in ears:
            if math.hypot(min(max(ex, x0), x1) - ex, min(max(ey, y0), y1) - ey) < er:
                return False
        for a0, b0, a1, b1 in list(boxes) + list(avoid):
            if x0 < a1 + 0.8 and a0 < x1 + 0.8 and y0 < b1 + 0.8 and b0 < y1 + 0.8:
                return False
        if prev is not None and not (cy >= prev["cy"] - 1.0 or cx > prev["cx"] + 4.0):
            return False
        for (a, t) in tails:
            if seg_box(a, t, (x0, y0, x1, y1)) and not (x0 <= a[0] <= x1 and y0 <= a[1] <= y1):
                return False
        return True

    def cross(a, b, c_, d):
        f = lambda p_, q, r_: (q[0] - p_[0]) * (r_[1] - p_[1]) - (q[1] - p_[1]) * (r_[0] - p_[0])
        return f(a, b, c_) * f(a, b, d) < 0 and f(c_, d, a) * f(c_, d, b) < 0

    def tail_clear(cx, cy, t):
        return (not any(seg_box((cx, cy), t, bx) for bx in list(boxes) + list(avoid))
                and not any(cross((cx, cy), t, a, b) for a, b in tails))

    tip, r = _tip(p, c, x, y)
    if auto and not (r <= GOAL_ and ok(x, y) and tip and tail_clear(x, y, tip)):
        best = None
        for gx in range(2, int(p.w) - 1):
            for gy in range(2, int(p.h) - 1):
                d = math.hypot(gx - x, gy - y)
                if best is not None and d >= best[0]:
                    continue
                if not ok(gx, gy):
                    continue
                t2, r2 = _tip(p, c, gx, gy)
                if r2 <= GOAL_ and t2 and tail_clear(gx, gy, t2):
                    best = (d, gx, gy, t2, r2)
        if best is not None:
            _, x, y, tip, r = best
        else:
            print(f"NO PLACE panel {p.page.first + p.i}: {text!r} faces={[(round(a),round(b),round(r)) for a,b,r in c['faces']]} mouth={tuple(round(v) for v in c['mouth'])} bw={bw:.0f} bh={bh:.0f}")
    TAILS.append((f"p{p.page.first + p.i}", who, f"{text}  @({x},{y})", r))
    if tip is None:
        return p.say(who, text, x, y, w=w, lines=lines)
    return p.say(who, text, x, y, w=w, lines=lines, tail_to=tip)


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<5} {who:<5} {r:5.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")




# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)

# ---- panel 1: the landing; Rosa beside her chair waves; the children have just reached the landing
p = pg.panel(0).alt(
    "The Stairwell, third-floor landing. The old wooden shutter on the wall is closed; a coin-sized hole in it glows with "
    "daylight. Signora Rosa stands beside her landing chair and waves. Mira, Teo and Pia have just come up and stand on "
    "the landing floor, well away from the top step of the stairs behind them, close to Rosa. No camera, no lid; the "
    "wall picture is out of view.")
fy = landing(p, shutter_x=(52, 26, 6, 22), stairs=(8, -1), chair=(80, 124, 0.95))
p.char("rosa", "talk", "l", x=72, base=125, h=94)
p.char("pia", "stand", "r", x=48, base=128, h=54)
p.char("teo", "stand", "r", x=32, base=127, h=56)
p.char("mira", "stand", "r", x=16, base=128, h=58)
p.caption("The Stairwell, third floor.", w=40)
say(p, "rosa", "Mira, Teo, Pia! Come and see!", x=30, y=34, w=30)

# ---- panel 2: the faint upside-down street on the wall facing the shutter (judge D r1: the shutter on the side wall)
p = pg.panel(1).alt(
    "The same landing, seen along it: the old shutter is on the side wall at the left, its coin-sized hole glowing; a "
    "thin line of daylight crosses the landing from the hole to the wall facing it. On that wall, a big, faint "
    "picture of Spindle Street, upside down: the houses hang down, the sky is at the bottom, the red bus is upside down. "
    "Teo stares at it; Pia points up at it. Signora Rosa stands beside her chair next to them. Everyone stands still on "
    "the landing floor. No camera, no lid, no sharp picture.")
fy = landing(p, chair=(80, 124, 0.9))
PIC2 = (30, 7, 56, 44)
PIC2B = (PIC2[0], PIC2[1], PIC2[0] + PIC2[2], PIC2[1] + PIC2[3])
hole2, _ = side_wall(p, "l", 24, fy)
beam(p, hole2, (PIC2[0] + 4, PIC2[1] + PIC2[3] * 0.55), span=(PIC2[1] + 1, PIC2[1] + PIC2[3] - 1))
p.raw(wall_picture(*PIC2))
p.char("teo", "surprised", "r", x=24, base=126, h=66)
posed(p, "pia", "r", 46, 127, 64, R=(56, 66))   # raised arm, aimed at the picture
p.char("rosa", "stand", "l", x=74, base=126, h=88)
say(p, "teo", "The street is upside down!", x=18, y=66, w=30, avoid=[PIC2B])
say(p, "pia", "And so faint.", x=64, y=70, w=22, avoid=[PIC2B])

# ---- panel 3: close on the shutter's knot hole
p = pg.panel(2).alt(
    "Close on the closed wooden shutter. Mira points at the coin-sized hole where a knot fell out; a thin line of daylight "
    "comes in through it. Her yellow Logbook is under her arm. Signora Rosa's hand rests on the arm of her chair beside "
    "her. No lid; no lines of light across the landing.")
landing(p, shutter_x=(10, 46, 16, 72))
hx, hy = p.hole
p.raw(f'<path d="M{hx:.2f},{hy:.2f} L{hx + 22:.2f},{hy + 9:.2f}" stroke="#fff3b0" stroke-width="1.4" opacity="0.9"/>'
      f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="3.2" fill="none" stroke="{SUN}" stroke-width="0.6"/>')
posed(p, "mira", "l", 66, 150, 112, L=(hx + 6, hy + 4))
posed(p, "rosa", "l", 98, 170, 130, L=(80, 110))
p.raw(f'<rect x="74" y="111" width="20" height="4" rx="1.5" fill="{FLOOR}" stroke="{INK}" stroke-width="0.6"/><rect x="76" y="115" width="3" height="16" fill="{FLOOR_D}" stroke="{INK}" stroke-width="0.5"/>' + hand("rosa", 80, 110, 130))
p.caption("A knot fell out of the old shutter. It left a hole like a coin.", w=60, y=96)

# ---- panel 4: Rosa's wish (judge D r1: the shutter on the side wall at the right, the picture on the wall facing it)
p = pg.panel(3).alt(
    "Signora Rosa stands beside her landing chair and looks at the faint, upside-down street picture on the wall, a "
    "little sad. The shutter is on the side wall at the right, facing the picture; a thin line of daylight goes "
    "from its hole to the picture. Mira, Teo and Pia stand beside her on the landing floor. Coil the snail sits on the "
    "shutter's ledge, antennae dotted: waiting. No camera, no lid.")
fy = landing(p, chair=(50, 124, 0.9))
PIC4 = (3, 22, 52, 34)
hole4, ledge4 = side_wall(p, "r", 68, fy, sh_u=(0.22, 0.62), sh_v=(0.2, 0.46))
beam(p, hole4, (PIC4[0] + PIC4[2] - 4, PIC4[1] + PIC4[3] * 0.5), span=(PIC4[1] + 1, PIC4[1] + PIC4[3] - 1))
p.raw(wall_picture(*PIC4))
p.coil("wait", x=ledge4[0], base=ledge4[1] + 0.4, h=6, face="l")
p.char("rosa", "stand", "l", x=40, base=125, h=94)
p.char("pia", "stand", "l", x=70, base=127, h=56)
p.char("teo", "stand", "l", x=84, base=128, h=58)
p.char("mira", "stand", "l", x=12, base=128, h=60)
p.caption("Signora Rosa sits here every day.", w=36, x=2.5, y=3)
say(p, "rosa", "I'd love to watch the street.", x=66, y=60, w=26, avoid=[(3, 22, 55, 56)])
say(p, "rosa", "So faint! I can hardly see it.", x=20, y=84, w=27, avoid=[(3, 22, 55, 56)])   # judge E r2 #16
pg.save(F("comic-1.svg"))
pg1 = pg

# ================================================================ page 5
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)

# ---- panel 5: Can we help Rosa?
p = pg.panel(0).alt(
    "The landing. Pia holds up both hands with her fingers in a small circle, the size of the shutter hole, and looks at "
    "Signora Rosa. Teo looks at her. Rosa stands beside her chair; Mira writes in her Logbook. Everyone stands on the "
    "landing floor, away from the top step. No lid, no camera.")
landing(p, stairs=(80, 1), chair=(14, 124, 0.9))
p.char("rosa", "stand", "r", x=18, base=124, h=92)
P = posed(p, "pia", "l", 46, 127, 70, L=(40.5, 92), R=(46.5, 92))
p.raw(f'<circle cx="43.5" cy="92" r="2.4" fill="none" stroke="{INK}" stroke-width="0.9"/>')
p.char("teo", "stand", "l", x=64, base=127, h=60)
p.char("mira", "write", "l", x=76, base=128, h=52)
say(p, "pia", "Can we help Rosa?", x=50, y=26)

# ---- panel 6: Ines out of the lift
p = pg.panel(1).alt(
    "Signora Ines has come out of the lift onto the landing, a pencil in her bun, and stands beside the children, within "
    "reach. She holds up one finger. Signora Rosa stands by her chair at the side. No lid, no camera.")
landing(p, lift=(2, 30), chair=(84, 124, 0.8))
p.char("ines", "ask", "r", x=24, base=126, h=94)
p.char("mira", "stand", "l", x=50, base=127, h=52)
p.char("teo", "stand", "l", x=62, base=128, h=54)
p.char("pia", "stand", "l", x=74, base=128, h=52)
p.char("rosa", "stand", "l", x=88, base=124, h=84)
p.caption("Ines runs the Hum Room printer.", w=40)
p.caption("Rosa's camera gets one lid tonight.", w=38, x=2.5, y=21)
# judge E r3 #1 and the orchestrator's decision r3 (1)(a): the dark box answers "faint", the hole answers "the little things"
say(p, "ines", "I'll print Rosa a dark camera. Not faint!", x=60, y=30, w=28)
say(p, "ines", "But which hole makes it sharp?", x=62, y=56, w=28)

# ---- panel 7: Ines alone at the printer; the children wait at the far door
p = pg.panel(2).bg("humroom", pan=0.55, zoom=1.15).alt(
    "The Hum Room. Signora Ines, alone at the printer, watches it finish a black tube. The three children wait at the open "
    "door on the far side of the room, away from the printer. Coil the snail sits in the plant pot by the window, antennae "
    "dotted. The parts are not together; no picture anywhere.")
p.raw(f'<rect x="2" y="44" width="24" height="64" fill="#5d4a36" stroke="{INK}" stroke-width="0.6"/>'
      f'<rect x="4" y="46" width="20" height="62" fill="#efe2cc"/>')
p.char("mira", "stand", "r", x=9, base=108, h=34)
p.char("teo", "stand", "r", x=15, base=108.5, h=33)
p.char("pia", "stand", "r", x=21, base=108.5, h=31)
p.raw(table(40, 82, 48))
p.prop("prop-printer", 50, 42, 40)
m, w_, h_ = nest_svg(F("cad-tube.svg"), 63, 62, h=13)
p.raw(m)
p.char("ines", "stand", "l", x=46, base=126, h=88)
p.raw(f'<path d="M30,36 h12 l-1.5,7 h-9 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M36,36 q-4,-6 -2,-11 M36,36 q2,-7 6,-9" fill="none" stroke="{LEAF}" stroke-width="1.2"/>')
p.coil("wait", x=37, base=36, h=6, face="l")
p.caption("Ines prints a test camera. The children stay away from the printer.", w=60)
p.caption("Coil the snail watches.", w=26, x=2.5, y=22)

# ---- panel 8: the four parts in a row
p = pg.panel(3).bg("humroom", pan=0.45, zoom=1.3).alt(
    "The Hum Room table; the printer is off and out of the picture. The four printed parts lie apart in a row: the tube, "
    "the viewer with its rounded rim up, lid 1 with its small hole and the mark 1, lid 2 with its big hole and the mark 2. "
    "Pia points along the row. Mira holds up one finger, her Logbook open. Signora Ines stands at the table. No paper in "
    "the tube; nobody looks through anything.")
p.char("ines", "stand", "l", x=76, base=100, h=84)
p.raw(table(2, 64, 85))
for f_, x_, hh_ in (("cad-tube.svg", 8, 15), ("cad-viewer.svg", 26, 21)):
    m, w_, h_ = nest_svg(F(f_), x_, 64 - hh_ + 0.6, h=hh_)
    p.raw(m)
p.raw(lid_on(51, 56, 1, 14) + lid_on(68, 56, 2, 14))
posed(p, "pia", "r", 14, 134, 58, R=(30, 70))
posed(p, "mira", "l", 74, 136, 54, R=(86, 82))
p.raw(logbook_open(52, 104, 16, 10, wavy(54, 107, 5, n=2) + wavy(61, 107, 5, n=2)))
say(p, "pia", "Tube, viewer, lid 1, lid 2.", x=20, y=16, w=34, avoid=[(2, 40, 87, 71)])
say(p, "mira", "Fair test: change one thing each time.", x=44, y=96, w=30, avoid=[(2, 40, 87, 71)])
pg.save(F("comic-2.svg"))
pg2 = pg

# ================================================================ page 6 (shorter panels) + Guess first!
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=204, first=9, page=6, rows=3, row_h=[96.0, 50.0, 50.0])
pg.panels[2].w = pg.panels[4].w = pg.w
del pg.panels[5]
del pg.panels[3]
for _i, _p in enumerate(pg.panels):
    _p.i = _i


# ---- panel 9: Teo stops himself
p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.25).alt(
    "The Hum Room table. Teo has picked up the tube and lifts it towards his eye; then he stops, his other hand up like "
    "a stop sign. Pia and Mira look at him. Signora Ines stands beside the table, hands in her pockets. Lid 1 and lid 2 "
    "lie on the table. The tube has no viewer on it; no picture anywhere.")
p.char("ines", "stand", "l", x=86, base=96, h=74)
p.raw(table(40, 66, 50))
p.raw(lid_on(58, 61, 1, 9) + lid_on(71, 61, 2, 9))
p.char("mira", "stand", "r", x=10, base=100, h=52)
p.char("pia", "stand", "l", x=62, base=104, h=46)
tb = (22, 70)
posed(p, "teo", "r", 36, 104, 64, L=(tb[0] + 4, tb[1] + 4), R=(50, 81), pose="talk")
p.raw(palm("teo", 50, 81, 64))   # open hand up: stop
m, w_, h_ = nest_svg(F("cad-tube-lie.svg"), tb[0] - 6, tb[1] - 4, h=11)
p.raw(m + hand("teo", tb[0] + 4, tb[1] + 4, 64))
say(p, "teo", "Wait! Guess first, then go!", x=60, y=34, w=30, avoid=[(46, 74, 54, 85)])

# ---- panel 10: Ines asks; Pia holds lid 2 high
p = pg.panel(1).bg("humroom", pan=0.62, zoom=1.25).alt(
    "Signora Ines at the table with lid 1 and lid 2 in front of her, side by side, holes up. Pia has picked up lid 2 and "
    "holds it high: its big hole and the mark 2 show. No picture on any screen.")
p.char("ines", "ask", "r", x=18, base=100, h=84)
p.raw(table(2, 66, 52))
p.raw(lid_on(30, 61, 1, 10))
L2 = (74, 36)
posed(p, "pia", "l", 70, 112, 62, R=(L2[0] + 4, L2[1] + 6))
p.raw(lid_on(L2[0] + 4, L2[1], 2, 12) + hand("pia", L2[0] + 4, L2[1] + 6, 62))
say(p, "ines", "Which lid makes the sharper picture?", x=44, y=11, w=36, avoid=[(66, 28, 86, 45)])
say(p, "pia", "My guess: the big hole.", x=50, y=54, w=26, avoid=[(66, 28, 86, 45)])
say(p, "pia", "Big hole, big picture!", x=44, y=80, w=26, avoid=[(66, 28, 86, 45)])

# ---- panel 11 (wide): Mira's equals sign; Teo holds lid 1
p = pg.panel(2).bg("humroom", pan=0.3, zoom=2.0).alt(
    "Wide picture. Mira writes in her open yellow Logbook: a small circle, an equals sign and a big circle, no words. "
    "Teo holds up lid 1: its small hole and the mark 1 show. Coil sits on the table edge, antennae up: surprised. "
    "Signora Ines is at the table between them. No picture on any screen.")
p.raw(table(60, 40, 70))
p.char("ines", "stand", "r", x=95, base=70, h=64)
p.coil("surprised", x=118, base=40.4, h=7, face="l")
posed(p, "mira", "r", 30, 76, 70, L=(22, 46), R=(42, 46))
eq = (f'<circle cx="26" cy="42" r="1.1" fill="none" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M29.5,41.3 h2.6 M29.5,42.7 h2.6" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="37.5" cy="42" r="2.8" fill="none" stroke="{INK}" stroke-width="0.5"/>')
p.raw(logbook_open(19, 36, 27, 11, eq) + hand("mira", 21, 46, 70) + hand("mira", 43, 46, 70))
posed(p, "teo", "l", 158, 66, 70, R=(178, 24))
p.raw(lid_on(177, 17, 1, 11) + hand("teo", 178, 24, 70))
say(p, "mira", "My guess: both the same.", x=62, y=10, w=38, avoid=[(170, 9, 186, 26)], auto=False)
say(p, "mira", "It's the same street.", x=62, y=31, w=38, avoid=[(170, 9, 186, 26), (17, 34, 48, 49)], auto=False)
say(p, "teo", "My guess: the small hole.", x=122, y=10, w=36, avoid=[(170, 9, 186, 26)], auto=False)
say(p, "teo", "Coil is small, and Coil is great!", x=122, y=31, w=38, avoid=[(170, 9, 186, 26)], auto=False)

# ---- panel 12 (wide): three fists, three choices
p = pg.panel(3).bg("humroom", pan=0.7, zoom=2.0).alt(
    "Wide picture. The three children tap fists above the table, each holding their own choice: Pia lid 2, Teo lid 1, "
    "Mira her Logbook. The tube and the viewer lie apart on the table. Signora Ines stands beside the table. No picture, "
    "no result.")
p.raw(table(2, 40, 44))
for f_, x_, hh_ in (("cad-tube.svg", 8, 9), ("cad-viewer.svg", 28, 12)):
    m, w_, h_ = nest_svg(F(f_), x_, 40 - hh_ + 0.5, h=hh_)
    p.raw(m)
p.char("ines", "stand", "l", x=166, base=73, h=66)
C = (91, 16)
posed(p, "mira", "r", 91, 72, 50, L=(C[0] - 1, C[1] + 5))
posed(p, "pia", "r", 66, 68, 64, R=(C[0] - 4, C[1]), L=(52, 40))
posed(p, "teo", "l", 116, 64, 64, L=(C[0] + 4, C[1] + 1), R=(132, 40))
p.raw(lid_on(52, 34, 2, 11) + hand("pia", 52, 40, 64) + lid_on(132, 34, 1, 11) + hand("teo", 132, 40, 64))
p.raw(hand("mira", C[0] - 1, C[1] + 5, 50) + hand("pia", C[0] - 4, C[1], 64) + hand("teo", C[0] + 4, C[1] + 1, 64))
p.raw(f'<path d="M84,10 l-3,-3 M91,8 v-4 M98,10 l3,-3" stroke="{CORAL}" stroke-width="0.8" stroke-linecap="round"/>')
say(p, "teo", "Go!", x=140, y=12)
p.caption("Your turn! The steps are on the next page.", w=44, x=2.5, y=3)
pg.save(F("comic-3.svg"))
pg3 = pg


# ================================================================ PART 2 (pages 11-12): five panels a page
def five(title, first, page, h, rows):
    """2 + 1 wide + 2 panels"""
    pg = ComicPage(title, h=h, rows=3, cols=2, row_h=rows, first=first, page=page)
    wide = pg.panels[2]
    wide.w = pg.w
    del pg.panels[3]
    for i, p in enumerate(pg.panels):
        p.i = i
    return pg


def switch(x, y):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="4" height="6" rx="0.6" fill="#f6f6f6" stroke="{INK}" stroke-width="0.45"/>'
            f'<rect x="{x + 1.3:.2f}" y="{y + 1.6:.2f}" width="1.4" height="2.8" rx="0.4" fill="{MIST}"/>')


WIN = (4, 10, 26, 34)       # the workshop window in panels 13-17 and 21 (x, y, w, h)

pg = five("Comic, part 2 (panels 13 to 17)", 13, 11, 262, [86.0, 82.0, 86.0])

# ---- panel 13: just grey
p = pg.panel(0).bg("humroom", pan=0.15, zoom=1.2).alt(
    "The Hum Room with the room lights off; daylight comes in through the workshop window, which shows Spindle Street; "
    "no sun in view. Signora Ines stands by the light switch, within reach. Teo stands still and holds the camera, lid 1 on, "
    "a hand away from his face, looking at the rim. Pia and Mira stand beside him. The floor is clear. A small square "
    "inset shows the screen: plain grey, no picture.")
lights_off(p)
p.raw(hum_window(3, 30, 18, 24) + switch(56, 40))
p.char("ines", "stand", "l", x=68, base=97, h=80)
p.char("mira", "stand", "l", x=84, base=95, h=54)
box, lidp = look(p, "teo", 48, 86, 66, lid=1, at_eye=False, cover=False, gap=14.0)
p.char("pia", "stand", "l", x=21, base=98, h=42)
_ins = (3.0, 4.0)
p.raw(screen_inset(_ins[0], _ins[1], 0.3, grey_screen, leader=(box[2] - 0.6, box[1] + 1.0)))
p.caption("In the Hum Room, Ines turns off the lights.", w=40, x=46, y=2.5)
say(p, "teo", "It's broken! Just grey.", x=61, y=74, w=28, avoid=[box, (_ins[0] - 1, 2, _ins[0] + 19, 23), (0, 26, 24, 58)])

# ---- panel 14: the clue
p = pg.panel(1).bg("humroom", pan=0.35, zoom=1.2).alt(
    "Same place, lights off. Pia points behind Teo's head, at the bright room behind him. Mira looks over her shoulder at "
    "the room. Signora Ines, by the switch, raises an eyebrow and says nothing. The screen is not shown.")
lights_off(p)
p.raw(switch(15, 34))
p.char("ines", "stand", "r", x=4, base=96, h=74)
box, lidp = look(p, "teo", 52, 88, 66, lid=1, at_eye=False, cover=False, gap=12.0)
p.char("mira", "think", "r", x=24, base=98, h=54)
posed(p, "pia", "l", 80, 97, 52, L=(73.5, 50))   # judge D r2 #4: the hand points up at the light lines, clear of Teo
p.raw(f'<path d="M66,38 l4,-2 M67,42 h4.5 M66,46 l4,2" stroke="#fff3b0" stroke-width="0.9" stroke-linecap="round"/>')
say(p, "pia", "What's behind your head, Teo?", x=30, y=12, w=34, avoid=[box, (62, 32, 74, 52)])

# ---- panel 15 (wide): rim, cover, count; the upside-down window appears
p = pg.panel(2).bg("humroom", pan=0.1, zoom=1.0).alt(
    "Wide picture, lights off. Mira, at the left, has the answer to Pia's question. Teo stands still, the viewer's rim resting gently round one eye, his other hand over his "
    "other eye. Pia counts on her fingers. Signora Ines stands beside him, within reach. A square inset shows the screen: "
    "the window, the whole frame inside the screen, upside down and turned round by half a turn (the plant from the "
    "left of the sill is now at the top right). Lid 2 lies on the table.")
lights_off(p)
p.raw(hum_window(6, 8, 28, 36))
p.char("ines", "stand", "l", x=46, base=82, h=72)   # judge D r2 #4: behind Teo, within reach, off the inset's leader
p.raw(table(110, 58, 40) + lid_on(130, 54, 2, 8))
box, lidp = look(p, "teo", 72, 74, 64, lid=1)
posed(p, "pia", "l", 118, 76, 50, R=(112, 52), L=(106, 54))
p.char("mira", "stand", "r", x=40, base=84, h=50)   # judge E r1: Mira's answer follows Pia's question (panel 14)
INS15 = (112, 3, 145, 36)
say(p, "mira", "Light from the room!", x=22, y=56, w=26, avoid=[box, INS15, (4, 6, 36, 46)])
p.raw(screen_inset(INS15[0], INS15[1], 0.55, window_on_screen(blur=0.35, dim=0.35), leader=(box[2] - 1, box[1] + 4)))
p.fx("… 18, 19, 20!", 140, 76, size=6.0, rot=-4)
say(p, "teo", "The window! Upside down!", x=94, y=16, w=28, avoid=[box, INS15, (120, 68, 160, 84)])

# ---- panel 16: lid 1: sharper, dim
p = pg.panel(3).bg("humroom", pan=0.3, zoom=1.25).alt(
    "Close inset of the screen with lid 1: a dim, sharper upside-down window, turned round by half a turn, its bars thin "
    "and clear-edged. Teo, the rim at his eye, grins. Mira writes in her Logbook. Signora Ines is beside them.")
lights_off(p)
p.char("ines", "stand", "l", x=80, base=93, h=80)
box, lidp = look(p, "teo", 54, 90, 70, lid=1)
p.char("mira", "write", "r", x=14, base=93, h=56)
p.raw(screen_inset(3, 4, 0.62, window_on_screen(blur=0.12, dim=0.6), leader=(box[0] + 6, box[1])))
say(p, "teo", "Lid 1 is sharper. But dim.", x=64, y=12, w=28, avoid=[box, (2, 2, 42, 42)])

# ---- panel 17: lid 2: bright, fuzzy, same size
p = pg.panel(4).bg("humroom", pan=0.5, zoom=1.25).alt(
    "Pia, at Teo's spot, has looked with lid 1 too; now she holds the camera with lid 2 on, the rim gently at her eye, her "
    "other eye covered, standing still. Lid 1 lies on the table. Inset: the same upside-down window, turned by half a "
    "turn, the same size, much brighter, with soft, fuzzy edges. Signora Ines is beside her.")
lights_off(p)
p.char("ines", "stand", "r", x=12, base=93, h=80)
p.raw(table(2, 70, 34) + lid_on(24, 66, 1, 8))
box, lidp = look(p, "pia", 60, 95, 66, lid=2)
p.raw(screen_inset(48, 4, 0.62, window_on_screen(blur=1.3, dim=0.0), leader=(box[0] + 10, box[1])))
say(p, "pia", "Lid 2 is bright, but fuzzy!", x=24, y=12, w=36, avoid=[box, (46, 2, 88, 42)])
say(p, "pia", "Same size! Just fuzzier.", x=30, y=34, w=30, avoid=[box, (46, 2, 88, 42)])
pg.save(F("comic-4.svg"))
pg4 = pg

# ================================================================ page 12
pg = five("Comic, part 2 (panels 18 to 22)", 18, 12, 222, [72.0, 62.0, 80.0])

# ---- panel 18: Mira's rubber
p = pg.panel(0).bg("humroom", pan=0.55, zoom=1.3).alt(
    "The Hum Room table, lights back on. Mira holds her rubber over the words 'both the same' in her open Logbook, about "
    "to rub them out. Pia puts a hand up to stop her. Teo watches. Signora Ines is at the table.")
p.char("ines", "stand", "l", x=82, base=73, h=66)
p.raw(table(30, 54, 58))
p.char("mira", "worry", "r", x=22, base=76, h=56)
posed(p, "pia", "l", 52, 74, 50, L=(36, 52))
p.char("teo", "stand", "l", x=70, base=68, h=44)
say(p, "pia", "What did your guess teach you?", x=56, y=12, w=30)   # judges R, E r1: 'it' is named

# ---- panel 19: Best Wrong Guesses
p = pg.panel(1).bg("bench", zoom=1.25).alt(
    "Close up at the table. Mira, smiling, writes at the back of her open Logbook: a new heading drawn as a wavy line of "
    "writing, with her guess under it as the first entry, kept. Coil sits on the table, antennae up: surprised.")
book = logbook_open(42, 44, 38, 19, wavy(63, 48, 14, n=1, col=PLUM) + wavy(63, 53, 13, n=2) + wavy(45, 48, 13, n=4))
posed(p, "mira", "r", 18, 92, 80, R=(68, 59))
p.raw(book + hand("mira", 68, 59, 80))
p.raw(f'<g transform="translate(68,59) rotate(30)"><rect x="-0.9" y="-9" width="1.8" height="9" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/></g>')
p.coil("surprised", x=83, base=63, h=7, face="l")
say(p, "mira", "The hole matters!", x=38, y=10, w=22, avoid=[(40, 42, 89, 66)])
say(p, "mira", "I'll start a Best Wrong Guesses page!", x=66, y=24, w=40, avoid=[(40, 42, 89, 66)])   # judge E r2 #18

# ---- panel 20 (wide): Teo's why
p = pg.panel(2).bg("humroom", pan=0.6, zoom=1.0).alt(
    "Wide picture. Teo taps a sheet on the table on which he has drawn a window, a dot for the hole and a screen: one line "
    "from the top of the window through the hole to the bottom of the screen, and one from the bottom to the top. Pia and "
    "Mira look; Mira says what lid Rosa's camera gets.")
p.raw(table(70, 44, 90))
sx, sy, sw, sh = 80, 25, 46, 18
p.raw(f'<g transform="rotate(-4 {sx + sw / 2} {sy + sh / 2})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="{sx + 3}" y="{sy + 3}" width="7" height="12" fill="#dceefb" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="{sx + 24}" cy="{sy + 9}" r="0.9" fill="{INK}"/>'
      f'<path d="M{sx + 41},{sy + 3} V{sy + 15}" stroke="{INK}" stroke-width="0.8"/>'
      f'<path d="M{sx + 10},{sy + 3.5} L{sx + 41},{sy + 14.5} M{sx + 10},{sy + 14.5} L{sx + 41},{sy + 3.5}" stroke="{CORAL}" stroke-width="0.5"/></g>')
p.char("teo", "point", "r", x=60, base=70, h=66)   # judge D r2 #5: the normal point pose; the card is beside his hand
p.char("pia", "think", "l", x=148, base=70, h=52)
p.char("mira", "stand", "l", x=168, base=72, h=52)
say(p, "teo", "Light goes in straight lines.", x=24, y=14, w=34, avoid=[(76, 21, 130, 47)])
say(p, "teo", "A small hole lets a thin bit through.", x=28, y=40, w=36, avoid=[(76, 21, 130, 47)])
# judges E, C r1: a child gives the choice, from the result just explained
say(p, "mira", "Rosa's lid gets the small hole!", x=150, y=20, w=34, avoid=[(76, 21, 130, 47)])

# ---- panel 21: next morning, the Hum Room (fx-r6-OP-1-4, orchestrator r6 fix 1: the round-2 ending restored, because
# experiments/OP-1/expected.md "The story's own set-up" finds a shutter-lid wall picture invisible on every landing).
# A child looks (judge M r1: a grown-up cannot focus 78 mm from the eye): Teo, standing still, rim at his eye, says what
# he sees; judge E r3 #2 met another way: Mira has drawn the camera picture for Rosa, and Rosa looks at the drawing
# with her own eyes. Judge D r2 #6: Ines is out of the line from the camera to the window, Rosa beside her chair.
p = pg.panel(3).bg("humroom", pan=0.15, zoom=1.2).alt(
    "Next morning, the Hum Room, room lights off; daylight comes in through the workshop window at the left, which shows "
    "Spindle Street, no sun in view. Teo stands still and holds Signora Rosa's new black camera, its lid with a small hole "
    "like lid 1; the rim rests gently round one eye, his other hand covers the other eye. Nobody stands between the "
    "camera and the window. Signora Rosa stands beside her chair next to him, smiling, and holds a sheet from Mira's "
    "Logbook: Mira's drawing of what the camera shows, the houses, their windows and the red bus. Signora Ines stands "
    "just behind them at the right, within reach. The floor is clear. Inset: the screen: Spindle Street, sharp and dim, "
    "turned round by half a turn; the red bus rolls along upside down.")
lights_off(p)
p.raw(hum_window(4, 30, 18, 24))
p.raw(f'<g transform="translate(72,84) scale(0.62)" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
      f'<rect x="-11" y="-44" width="3" height="44" fill="{FLOOR_D}"/><rect x="8" y="-44" width="3" height="44" fill="{FLOOR_D}"/>'
      f'<rect x="-11" y="-44" width="22" height="12" rx="1.5" fill="{FLOOR}"/>'
      f'<rect x="-13" y="-22" width="26" height="4" rx="1" fill="{FLOOR}"/>'
      f'<rect x="-10" y="-25" width="20" height="4" rx="2" fill="{PLUM}"/></g>')
p.char("ines", "stand", "l", x=86, base=84, h=52)
box, lidp = look(p, "teo", 40, 86, 56, lid=1)
p.char("rosa", "talk", "l", x=60, base=86, h=50)
# Mira's drawing in Rosa's hands: houses with windows and the red bus, drawn the right way up
SH = (49, 61, 17, 12)
p.raw(f'<g stroke="{INK}" stroke-width="0.35"><rect x="{SH[0]}" y="{SH[1]}" width="{SH[2]}" height="{SH[3]}" fill="#fffdf2" stroke-width="0.45"/>'
      f'<rect x="{SH[0]+1.5}" y="{SH[1]+2}" width="4" height="5.5" fill="#e9d3b0"/><rect x="{SH[0]+6.5}" y="{SH[1]+1}" width="4.5" height="6.5" fill="#cfd9e6"/>'
      f'<rect x="{SH[0]+2.3}" y="{SH[1]+3}" width="1" height="1" fill="#555"/><rect x="{SH[0]+7.5}" y="{SH[1]+2.2}" width="1" height="1" fill="#555"/>'
      f'<rect x="{SH[0]+9.3}" y="{SH[1]+2.2}" width="1" height="1" fill="#555"/>'
      f'<rect x="{SH[0]+3}" y="{SH[1]+7.2}" width="9" height="2.6" rx="0.6" fill="#d8402f"/>'
      f'<circle cx="{SH[0]+5}" cy="{SH[1]+10}" r="0.6" fill="{INK}"/><circle cx="{SH[0]+10}" cy="{SH[1]+10}" r="0.6" fill="{INK}"/></g>')
p.raw(screen_inset(30, 1, 0.36, street_on_screen(blur=0.1, dim=0.35), leader=(box[2] - 1, box[1] + 1)))
p.caption("Mira drew Teo's street for Rosa.", w=26, x=2.5, y=2)
# Teo's "A bus! Upside down!" is cut: the inset shows the bus, and Rosa's sheet needs the room (judge E r3 #2)
say(p, "rosa", "Now I see the street!", x=66, y=36, w=22, avoid=[box, (28, 0, 52, 24), (SH[0], SH[1], SH[0]+SH[2], SH[1]+SH[3])])

# ---- panel 22: Next Pull: the lift's mirrors (judge M r2 #8, option a: two mirror walls meet in a 90-degree corner, so
# Teo sees three more Teos, about full size, fanned round the corner line: one in each wall and one in the corner)
p = pg.panel(4).tint("#c6ccd3").alt(
    "Next Pull. The building's lift, doors open; Signora Ines holds the door. Inside, two mirror walls meet in a corner. "
    "Teo stands in front of them and sees three more Teos in red boots, almost as big as he is: one in the left mirror, one "
    "in the right mirror and one in the corner. Coil sits on the edge of the lift floor, antennae asking.")
cx_ = 44
p.raw(f'<path d="M6,6 L{cx_},16 L{cx_},66 L6,74 Z" fill="#cfe3ee" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M{cx_},16 L84,6 L84,74 L{cx_},66 Z" fill="#dbeaf2" stroke="{INK}" stroke-width="0.6"/>'
      f'<path d="M0,74 L6,74 L{cx_},66 L84,74 L89,74 L89,74 L0,74 Z" fill="#8d97a3"/>'
      f'<path d="M12,20 l8,-4 M16,30 l10,-5 M60,16 l10,-4" stroke="#ffffff" stroke-width="1" opacity="0.8"/>')
for x_, h_, f_ in ((22, 46, "l"), (cx_ + 1, 42, "r"), (68, 46, "r")):
    k_ = h_ / 200.0
    p.layers += [("raw", '<g opacity="0.78">'),
                 ("use", f"teo-surprised-{f_}", x_ - 100 * k_, 70 - 190 * k_, 200 * k_, h_), ("raw", "</g>")]
p.char("teo", "surprised", "r", x=34, base=80, h=56)
p.raw(f'<rect x="80" y="0" width="9" height="74" fill="#c6ccd3" stroke="{INK}" stroke-width="0.6"/>')
p.char("ines", "stand", "l", x=88, base=80, h=66)
p.coil("question", x=10, base=73, h=7)
say(p, "teo", "So many Teos in the lift!", x=60, y=6, w=26)
pg.save(F("comic-5.svg"))
pg5 = pg


# ================================================================ cover, facts, map, tiles, activity, who's who
import json  # noqa: E402

pg = ComicPage("Cover", h=128, rows=1, cols=1, first=0)
p = pg.panel(0).alt(
    "The Stairwell, the third-floor landing, in the morning. The old wooden shutter on the side wall at the left is "
    "closed; daylight comes through a coin-sized hole where a knot fell out, and a thin line of light crosses "
    "the landing to the wall facing it. On that wall, a big, faint, upside-down picture of Spindle Street: the houses "
    "hang down, the sky is at the bottom, the red bus is upside down. Signora Rosa stands by her landing chair beside "
    "the children. Mira, Teo and Pia stand on the landing floor, away from the top step, and look up at the picture; "
    "Pia points at it. Coil sits on the shutter's ledge, antennae asking. No camera, no lid, no sharp picture anywhere.")
fy = landing(p, chair=(166, 124, 0.9), floor=0.8)
PICC = (60, 8, 104, 58)
holec, ledgec = side_wall(p, "l", 44, fy, sh_u=(0.25, 0.7), sh_v=(0.14, 0.46))
beam(p, holec, (PICC[0] + 4, PICC[1] + PICC[3] * 0.55), span=(PICC[1] + 1, PICC[1] + PICC[3] - 1))
p.raw(wall_picture(*PICC))
p.coil("question", x=ledgec[0], base=ledgec[1] + 0.4, h=7)
p.char("mira", "stand", "r", x=64, base=126, h=56)
p.char("teo", "surprised", "r", x=86, base=126, h=56)
posed(p, "pia", "r", 108, 127, 52, R=(119, 80))
p.char("rosa", "stand", "l", x=150, base=124, h=96)
pg.save(F("cover.svg"))


def facts():
    O = json.load(open(os.path.join(ROOT, "experiments", "OP-1", "cad", "check_mesh.json")))["summary"]
    hrs, grams = float(O["total_hours"]), float(O["total_grams"])
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "43 min (6–8) · 53 min (9–12)"),
            (["icon-difficulty-1"], "difficulty 1")]
    right = [(["icon-print-hours"], f"print about {hrs:.1f} h, {grams:.0f} g (model estimate)"),
             (["arc-3"], "builds on: a fair test, change one thing"), (["icon-warning"], "grown-up: page 2 first")]
    pg = ComicPage("Facts", h=44, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for col, cells in ((3, left), (78, right)):
        for r, (icons, t) in enumerate(cells):
            x, y = col, 1 + r * 11.0
            for j, sid in enumerate(icons):
                p.prop(sid, x + j * 9, y, 9)
            p.raw(f'<text x="{x + 10 + 9 * (len(icons) - 1):.1f}" y="{y + 6.3:.1f}" font-family="{FONT}" font-size="4.1" '
                  f'font-weight="600" fill="{INK}">{t}</text>')
    p.raw(f'<text x="91" y="41" text-anchor="middle" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">'
          f'Guess · Watch · Explain</text>')
    pg.save(F("facts.svg"))


def mapmark():
    pg = ComicPage("Mark the map", w=84, h=48, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.6, pan=0.5).alt(
        "The big map on the Hum Room wall: circles 1 to 12 are marked and the trail between them is coloured; the new region's label, The Stairwell, sits by circles 13 and 14; circle 13 holds "
        "a small drawing of the street turned upside down, as seen on the screen; the trail from 13 to circle 14 is half coloured, and Coil, last as always, sits on it. Mira points at "
        "circle 13; Signora Ines stands beside her.")
    C = [(6, 40), (12, 34), (8, 27), (14, 21), (22, 25), (28, 19), (24, 13), (31, 8), (39, 12), (45, 7), (52, 11), (51, 19)]
    p.raw(f'<path d="M6,40 ' + " ".join(f"L{x},{y}" for x, y in C[1:]) + f' L48,26" fill="none" stroke="{LEAF}" stroke-width="1.6"/>')   # judge H r2 #53: the earlier trail is coloured
    for i, (cx, cy) in enumerate(C):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="2.4" fill="#fff1c2" stroke="{INK}" stroke-width="0.4"/>')
    c13, c14 = (47, 31), (68, 13.5)
    p.raw(f'<path d="M{c13[0]},{c13[1]} L{(c13[0] + c14[0]) / 2},{(c13[1] + c14[1]) / 2}" stroke="{LEAF}" stroke-width="1.6"/>'
          f'<path d="M{(c13[0] + c14[0]) / 2},{(c13[1] + c14[1]) / 2} L{c14[0]},{c14[1]}" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.4 1.4"/>')
    p.raw(f'<circle cx="{c13[0]}" cy="{c13[1]}" r="8" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<circle cx="{c14[0]}" cy="{c14[1]}" r="6" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
    # inside circle 13: what the child saw on the screen (judge H r1): the street turned round by half a turn
    wx, wy = c13
    p.raw(f'<clipPath id="op1c13"><circle cx="{wx}" cy="{wy}" r="7.6"/></clipPath><g clip-path="url(#op1c13)">'
          + picture(wx - 7.6, wy - 6.0, 15.2, 12.0, turn="half") + '</g>'
          f'<circle cx="{wx}" cy="{wy}" r="8" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    p.raw(f'<text x="82" y="4.9" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{PLUM}">The Stairwell</text>')   # judge H r2 #53: by circles 13-14
    p.raw(f'<text x="{c13[0] - 9.5}" y="{c13[1] + 9.5}" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">13</text>'
          f'<text x="{c14[0] + 7}" y="{c14[1] + 1.6}" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">14</text>')
    p.coil("trail", x=60, base=22.5, h=4.6)
    posed(p, "mira", "l", 66, 54, 34, L=(c13[0] + 9.5, c13[1] + 1))
    p.char("ines", "stand", "l", x=79, base=54, h=40)
    pg.save(F("mapmark.svg"))


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 34" width="80mm" height="34mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    body = (f'<path d="M6,17 Q40,-4 74,17 Q40,38 6,17 Z" fill="#ffffff"/><circle cx="40" cy="17" r="11" fill="#7aa86a"/>'
            f'<circle cx="40" cy="17" r="4.6" fill="{INK}"/><circle cx="42.4" cy="14.6" r="1.3" fill="#ffffff" stroke="none"/>')
    tile("life-eye.svg", body, "An eye seen from the front: the dark circle in the middle, the pupil, is a hole.")
    body = (f'<rect x="2" y="3" width="76" height="28" fill="#3c4250"/>'
            f'<rect x="4" y="12" width="6" height="10" fill="#bfe0f5"/><circle cx="12" cy="17" r="0.9" fill="#fff6c8" stroke="none"/>'
            + picture(46, 7, 28, 20, turn="flip", blur=0.4, dim=0.25)
            + f'<path d="M12,17 L46,8 M12,17 L46,27" stroke="#fff3b0" stroke-width="0.4" stroke-dasharray="1 1"/>')
    tile("life-darkroom.svg", body, "A dark room long ago: light from a small hole in one wall makes an upside-down street "
         "on the other wall.")
    body = (f'<rect x="0" y="24" width="80" height="10" fill="#b9d89a" stroke="none"/>'
            f'<rect x="36" y="8" width="7" height="18" fill="#8a6438"/><ellipse cx="40" cy="8" rx="30" ry="7" fill="{LEAF}"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="2.2" ry="1" fill="#fff1a8" stroke="none"/>' for x, y in
                      ((14, 28), (22, 31), (28, 27), (52, 29), (60, 32), (66, 27))))
    tile("life-tree.svg", body, "Round spots of light on the ground under a tree.")
    # judge M r2 #7: the sun higher than the roof's peak; one straight dashed line from the sun past the peak ends on the
    # ground exactly at the far tip of the shadow, which lies on the ground from the house's base to that point
    sx_, sy_, px_, py_, gy_ = 6.0, 4.0, 29.0, 12.0, 29.0
    tip_ = px_ + (gy_ - py_) * (px_ - sx_) / (py_ - sy_)
    body = (f'<rect x="0" y="0" width="80" height="34" fill="#fff8e6" stroke="none"/>'
            f'<rect x="0" y="{gy_}" width="80" height="{34 - gy_}" fill="#e6dcc4" stroke="none"/>'
            f'<circle cx="{sx_}" cy="{sy_}" r="3.4" fill="{SUN}"/>'
            f'<path d="M34,{gy_} L{tip_:.2f},{gy_} L{tip_ - 1.5:.2f},{gy_ + 2.6} L34,{gy_ + 2.6} Z" fill="#6f747c" stroke="none" opacity="0.8"/>'
            f'<path d="M24,{gy_} L24,19 L{px_},{py_} L34,19 L34,{gy_} Z" fill="{CORAL}"/>'
            f'<path d="M{sx_ + 2.6:.2f},{sy_ + 0.9:.2f} L{tip_:.2f},{gy_}" stroke="{SUN}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>'
            f'<path d="M0,{gy_} H80" stroke-width="0.6"/>')
    tile("life-shadow.svg", body, "The sun, high above a little house; a dashed straight line from the sun passes just over the "
         "roof's peak and ends on the ground at the far tip of the house's shadow.")


def activity():
    LINE["on"] = True
    pg = ColourPage("Colour the street", h=92)
    # judge D r3 #6: Teo in profile aims the camera at the window (lid end towards it, rim at his eye, as in the step 9
    # picture); nobody stands between the camera and the window; the dashed line runs from the camera to the inset
    p = pg.panel(0).tint("#ffffff").alt(
        "Colouring page, line art. Spindle Street seen through the lobby window at the left: houses, a tree, the bus, a lamp "
        "post; no sun in the sky. Teo stands still inside, in profile, and aims the camera at the window: the lid end "
        "towards the window, the rim at his eye. Mira and Pia stand behind Teo at the right, and Signora Ines "
        "stands just behind them; nobody stands between the camera and the window. A big inset shows the camera's paper "
        "screen with the same street turned round by half a turn: upside down, and the left side of the street is on the right.")
    p.raw(f'<rect x="4" y="4" width="50" height="66" fill="#ffffff" stroke="{INK}" stroke-width="1.2"/>'
          + picture(6, 6, 46, 62, turn=None)
          + f'<path d="M29,4 V70" stroke="{INK}" stroke-width="1.2"/>'
          + f'<rect x="0" y="70" width="58" height="3" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    box, lidp = look(p, "teo", 74, 92, 50, lid=1)
    p.char("mira", "stand", "l", x=88, base=92, h=34)
    p.char("pia", "stand", "l", x=99, base=92, h=31)
    p.char("ines", "stand", "l", x=111, base=90, h=44)   # a step further back: the leader to the inset passes above her
    p.raw(screen_inset(120, 4, 1.0, lambda x, y, w, h: f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff"/>'
                       + picture(x + w * 0.03, y + h * 0.08, w * 0.94, h * 0.84, turn="half"), leader=(box[2] - 2, box[1] + 1)))
    pg.save(F("activity.svg"))
    LINE["on"] = False


if __name__ == "__main__":
    from comic import check_names
    from whoswho import whoswho
    facts()
    mapmark()
    tiles()
    activity()
    cast = check_names([pg1, pg2, pg3, pg4, pg5], item="OP-1")
    whoswho(cast, F("whoswho.svg"))
    tail_lint()
    import alt_text  # noqa: E402
    alt_text.apply()
    print("comic pages written")
