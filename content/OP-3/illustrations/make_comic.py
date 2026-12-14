#!/usr/bin/env python3
"""OP-3 comic script (16-page booklet, design/BOOKLET_TEMPLATE.md; guide: design/COMIC_HOWTO.md).

Words: content/OP-3/script.md after the stage 2C fixes (every bubble, caption and sound word is the script's, unchanged).
20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 13-14). Also the cover picture, the facts
strip, the who's who strip, the map panel, the everyday-life tiles and the page-16 colouring page (type K).
The catcher in the story is the CAD render of make_comic_figs.py (run it first). Helpers (posed arms, bubbles whose tails
end at the mouth, the tail lint) are copied from content/OP-1/illustrations/make_comic.py.

Story rules (script.md, 'Held on every panel'): a grown-up within reach in every panel; the sun is never drawn; nobody
on the stairs; the tablet and the phone in a grown-up's hands (the phone lies face down in panel 9); the printer only on
page 5, the children away from it. Before page 13 no picture shows a band, a stripe or a colour seen through the catcher.
No words in the art except the map's 18 / 19 and the colouring page's stripe numbers (>= 12.8 pt).

Run: .venv/bin/python content/OP-3/illustrations/make_comic.py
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
    nid = f"op3-{who}-{face}-{int(x * 10)}-{int(base * 10)}-{p.page.first + p.i}"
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
    """the catcher (CAD render, side view, slit cap at the left, ▲ on top) with its right end (the rim) at x_right, centred on yc,
    hh mm tall; returns (markup, box, (rim_x, rim_y), lid point)"""
    m, w, h_ = nest_svg(F("cad-catcher.svg"), 0, 0, h=hh)
    x0, y0 = x_right - w, yc - hh * 0.5
    m, w, h_ = nest_svg(F("cad-catcher.svg"), x0, y0, h=hh)
    return m, (x0, y0, x0 + w, y0 + h_), (x_right, yc), (x0 + 0.1 * w, y0 + 0.62 * h_)


def look(p, who, x, base, h, lid=1, at_eye=True, cover=True, gap=0.0):
    """who looks into the catcher (face 'l': the slit points left, to the phone). at_eye: the rim rests round the
    viewer-left eye; gap: the catcher held that far in front of the face (a hand away)."""
    eL, eR = eyes(who, "l", x, base, h)
    k = h / 200.0
    hh = 26 * k
    xr = eL[0] + 4.5 * k - gap
    cm, box, rim, lidp = cam_img(lid, xr, eL[1], hh)
    hold = (box[0] + (box[2] - box[0]) * 0.55, box[3] - 2 * k)
    Rt = (eR[0] + 1 * k, eR[1]) if cover else None
    posed(p, who, "l", x, base, h, L=hold, R=Rt)
    p.raw(cm + hand(who, hold[0], hold[1], h))
    return box, lidp


def table(x, y, w, d=7.0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{d:.2f}" fill="#c99a62" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="{x + 3:.2f}" y="{y + d:.2f}" width="3" height="30" fill="#a87b48" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w - 6:.2f}" y="{y + d:.2f}" width="3" height="30" fill="#a87b48" stroke="{INK}" stroke-width="0.5"/>')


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






# ================================================================ OP-3 places and props
WINF = "#cfe6f5"


def landing(p, win=None, rail=None, chair=None, floor=0.8, rainbow=None):
    """the stairwell landing: wall, floor, the closed window (sun outside the picture), the top of the stairs behind a
    rail, Rosa's landing chair; rainbow=(x, y, w) a small rainbow on the wall (the hook, sunlight)"""
    w, h = p.w, p.h
    fy = h * floor
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{fy:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{fy:.2f}" width="{w:.2f}" height="{h - fy:.2f}" fill="{FLOOR}"/>',
         f'<path d="M0,{fy:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.5"/>']
    for i in range(1, 5):
        o.append(f'<path d="M0,{fy + (h - fy) * i / 5:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="0.4"/>')
    if win:
        x, y, ww, hh = win
        o.append(f'<rect x="{x - 2:.2f}" y="{y - 2:.2f}" width="{ww + 4:.2f}" height="{hh + 4:.2f}" fill="#f6f1e6" stroke="{INK}" stroke-width="0.6"/>'
                 f'<rect x="{x:.2f}" y="{y:.2f}" width="{ww:.2f}" height="{hh:.2f}" fill="{WINF}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{x + ww / 2:.2f},{y:.2f} V{y + hh:.2f} M{x:.2f},{y + hh * 0.5:.2f} H{x + ww:.2f}" stroke="#f6f1e6" stroke-width="1.6"/>'
                 f'<path d="M{x + ww * 0.15:.2f},{y + hh * 0.2:.2f} l{ww * 0.2:.2f},{-hh * 0.1:.2f}" stroke="#ffffff" stroke-width="0.8"/>'
                 f'<rect x="{x - 4:.2f}" y="{y + hh + 2:.2f}" width="{ww + 8:.2f}" height="2.6" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>')
        p.ledge = (x + ww / 2, y + hh + 2)
    if rainbow:
        x, y, ww = rainbow
        for i, c in enumerate(("#d63a2f", "#f08a24", "#f2d23a", "#2e9b4f", "#2f5fd0", "#7a4fa3")):
            r = ww / 2 - i * ww * 0.05
            o.append(f'<path d="M{x + ww / 2 - r:.2f},{y:.2f} A{r:.2f},{r:.2f} 0 0 1 {x + ww / 2 + r:.2f},{y:.2f}" fill="none" stroke="{c}" stroke-width="{ww * 0.05:.2f}" opacity="0.75"/>')
    if rail:
        tx = rail
        o.append(f'<path d="M{tx:.2f},{fy:.2f} L{w:.2f},{fy:.2f} L{w:.2f},{h:.2f} L{tx:.2f},{h:.2f} Z" fill="#7d5a3a"/>')
        for i in range(4):
            o.append(f'<path d="M{tx + 2 + i * 4:.2f},{fy + 5 + i * 6:.2f} H{w:.2f}" stroke="{INK}" stroke-width="0.6"/>')
        o.append(f'<path d="M{tx:.2f},{fy - 26:.2f} H{w:.2f}" stroke="{FLOOR_D}" stroke-width="2.4" stroke-linecap="round"/>')
        for i in range(int((w - tx) / 4) + 1):
            o.append(f'<path d="M{tx + i * 4:.2f},{fy - 26:.2f} V{fy:.2f}" stroke="{FLOOR_D}" stroke-width="1"/>')
    if chair:
        cx, cbase, ck = chair
        o.append(f'<g transform="translate({cx:.2f},{cbase:.2f}) scale({ck:.3f})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
                 f'<rect x="-11" y="-44" width="3" height="44" fill="{FLOOR_D}"/><rect x="8" y="-44" width="3" height="44" fill="{FLOOR_D}"/>'
                 f'<rect x="-11" y="-44" width="22" height="12" rx="1.5" fill="{FLOOR}"/>'
                 f'<rect x="-13" y="-22" width="26" height="4" rx="1" fill="{FLOOR}"/>'
                 f'<rect x="-12" y="-18" width="2.6" height="18" fill="{FLOOR_D}"/><rect x="9.4" y="-18" width="2.6" height="18" fill="{FLOOR_D}"/>'
                 f'<rect x="-10" y="-25" width="20" height="4" rx="2" fill="{PLUM}"/></g>')
    p.raw("".join(o))
    return fy


def tablet(cx, cy, w, screen="white", back=False, luca=False, call=False, rot=0):
    """Rosa's tablet: front (plain white screen; a small round call symbol) or back (grey)"""
    h = w * 0.72
    x, y = cx - w / 2, cy - h / 2
    o = f'<g transform="rotate({rot} {cx:.2f} {cy:.2f})">'
    if back:
        o += f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.07:.2f}" fill="#8d97a3" stroke="{INK}" stroke-width="0.6"/>'
        return o + "</g>"
    sc = {"white": "#ffffff", "bluish": "#eef3ff"}[screen]
    b = w * 0.06
    o += (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.07:.2f}" fill="#2b2f36" stroke="{INK}" stroke-width="0.6"/>'
          f'<rect x="{x + b:.2f}" y="{y + b:.2f}" width="{w - 2 * b:.2f}" height="{h - 2 * b:.2f}" rx="{b * 0.4:.2f}" fill="{sc}"/>')
    if call:
        o += f'<circle cx="{x + w - 2.2 * b:.2f}" cy="{y + 2.2 * b:.2f}" r="{b * 0.7:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>'
    if luca:
        fx, fy, r = cx, cy + h * 0.05, h * 0.26
        o += (f'<circle cx="{fx:.2f}" cy="{fy:.2f}" r="{r:.2f}" fill="#e8c09a" stroke="{INK}" stroke-width="0.4"/>'
              f'<path d="M{fx - r:.2f},{fy - r * 0.2:.2f} Q{fx:.2f},{fy - r * 1.5:.2f} {fx + r:.2f},{fy - r * 0.2:.2f} Z" fill="#5a3a22"/>'
              f'<circle cx="{fx - r * 0.35:.2f}" cy="{fy:.2f}" r="{r * 0.1:.2f}" fill="{INK}"/><circle cx="{fx + r * 0.35:.2f}" cy="{fy:.2f}" r="{r * 0.1:.2f}" fill="{INK}"/>'
              f'<path d="M{fx - r * 0.4:.2f},{fy + r * 0.35:.2f} Q{fx:.2f},{fy + r * 0.7:.2f} {fx + r * 0.4:.2f},{fy + r * 0.35:.2f}" fill="none" stroke="{INK}" stroke-width="0.4"/>')
    return o + "</g>"


def phone_up(cx, cy, h, pic="#ffffff", face_down=False):
    w = h * 0.5
    x, y = cx - w / 2, cy - h / 2
    if face_down:
        return f'<rect x="{cx - h / 2:.2f}" y="{cy - 1:.2f}" width="{h:.2f}" height="2" rx="0.8" fill="#2b2f36" stroke="{INK}" stroke-width="0.4"/>'
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.15:.2f}" fill="#2b2f36" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{x + w * 0.1:.2f}" y="{y + h * 0.08:.2f}" width="{w * 0.8:.2f}" height="{h * 0.84:.2f}" fill="{pic}"/>')


SHAPE_COL = {"red": "#d63a2f", "green": "#2e9b4f", "blue": "#2f5fd0"}


def shape(kind, cx, cy, r):
    c = SHAPE_COL[kind]
    if kind == "red":
        return f'<path d="M{cx - r:.2f},{cy + r * 0.85:.2f} L{cx + r:.2f},{cy + r * 0.85:.2f} L{cx:.2f},{cy - r:.2f} Z" fill="{c}" stroke="{INK}" stroke-width="0.3"/>'
    if kind == "green":
        return f'<rect x="{cx - r * 0.85:.2f}" y="{cy - r * 0.85:.2f}" width="{r * 1.7:.2f}" height="{r * 1.7:.2f}" fill="{c}" stroke="{INK}" stroke-width="0.3"/>'
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{c}" stroke="{INK}" stroke-width="0.3"/>'


def guess_card(cx, cy, w, marks):
    o = f'<rect x="{cx - w / 2:.2f}" y="{cy - w * 0.4:.2f}" width="{w:.2f}" height="{w * 0.8:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    xs = {1: [0], 3: [-0.28, 0, 0.28]}.get(len(marks), [])
    for k, f in zip(marks, xs):
        o += shape(k, cx + f * w, cy, w * 0.1)
    return o


def squares(x, y, s):
    """four paper squares in a row: white, red, green, blue (each colour with its shape)"""
    o = ""
    for i, k in enumerate(("white", "red", "green", "blue")):
        xx = x + i * s * 1.3
        o += f'<rect x="{xx:.2f}" y="{y:.2f}" width="{s:.2f}" height="{s:.2f}" fill="{SHAPE_COL.get(k, "#ffffff")}" stroke="{INK}" stroke-width="0.4"/>'
        if k != "white":
            o += shape(k, xx + s / 2, y + s / 2, s * 0.25).replace(f'fill="{SHAPE_COL[k]}"', 'fill="none"').replace(f'stroke="{INK}" stroke-width="0.3"', 'stroke="#ffffff" stroke-width="0.5"')
    return o


def cad(name, x, y, h=None, w=None):
    return nest_svg(F(name), x, y, h=h, w=w)[0]


def results_card(x, y, w, filled=False):
    """the results card: four rows (white, red, green, blue: each a colour square with its shape) x three places"""
    rh, h = w * 0.17, w * 0.17 * 4
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    lit = {"white": (0, 1, 2), "red": (2,), "green": (1,), "blue": (0,)}
    for i, k in enumerate(("white", "red", "green", "blue")):
        yy = y + i * rh
        if i:
            o += f'<path d="M{x:.2f},{yy:.2f} H{x + w:.2f}" stroke="{MIST}" stroke-width="0.3"/>'
        if k == "white":
            o += f'<rect x="{x + 1:.2f}" y="{yy + rh * 0.2:.2f}" width="{rh * 0.6:.2f}" height="{rh * 0.6:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
        else:
            o += shape(k, x + 1 + rh * 0.3, yy + rh / 2, rh * 0.3)
        for j in range(3):
            cx = x + w * (0.4 + 0.2 * j)
            if filled and j in lit[k]:
                o += f'<path d="M{cx - 1.2:.2f},{yy + rh / 2:.2f} l1,1.2 l2,-2.4" fill="none" stroke="{INK}" stroke-width="0.6"/>'
    for j in range(3):
        o += f'<path d="M{x + w * (0.3 + 0.2 * j):.2f},{y:.2f} V{y + h:.2f}" stroke="{MIST}" stroke-width="0.3"/>'
    return o


def view_inset(cx, cy, r, band=False, line=True, leader=None):
    """what is seen through the eye cap: the dark window (30 x 20 mm, long side across), the line in the middle;
    band=True: a band of colours on each side (blue nearest the line, green, red farthest) - page 13 on"""
    ev = G.ORC["evidence"]
    inner = f'<rect x="{-r:.2f}" y="{-r:.2f}" width="{2 * r:.2f}" height="{2 * r:.2f}" fill="#3d4452"/>'
    ww, hh = r * 1.7, r * 1.1
    inner += f'<rect x="{-ww / 2:.2f}" y="{-hh / 2:.2f}" width="{ww:.2f}" height="{hh:.2f}" fill="#0d0f13"/>'
    if band:
        for k in ("blue", "green", "red"):
            f = ev[f"place_{k}"]
            for sgn in (-1, 1):
                x = sgn * (0.06 + f * 0.36) * ww
                op = 0.45 if k == "blue" else 0.95
                inner += f'<rect x="{x - ww * 0.04:.2f}" y="{-hh * 0.4:.2f}" width="{ww * 0.08:.2f}" height="{hh * 0.8:.2f}" fill="{SHAPE_COL[k]}" opacity="{op}"/>'
    if line:
        inner += f'<rect x="{-ww * 0.008 - 0.3:.2f}" y="{-hh * 0.4:.2f}" width="{ww * 0.016 + 0.6:.2f}" height="{hh * 0.8:.2f}" fill="#ffffff"/>'
    return G.zoom(cx, cy, r, inner, *(leader or (None, None)))


def stars(x, y, n=1, r=2.2):
    o = ""
    for i in range(n):
        cx = x + i * r * 2.6
        pts = " ".join(f"{cx + (r if j % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + j * 36)):.2f},"
                       f"{y + (r if j % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + j * 36)):.2f}" for j in range(10))
        o += f'<polygon points="{pts}" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
    return o


def kid(x, base, h, shirt="#5aa6d6"):
    """a younger neighbour (not a named character: plain shapes, no symbol)"""
    k = h / 40
    return (f'<rect x="{x - 4 * k:.2f}" y="{base - 22 * k:.2f}" width="{8 * k:.2f}" height="{12 * k:.2f}" rx="{2 * k:.2f}" fill="{shirt}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x - 2.5 * k:.2f},{base - 10 * k:.2f} V{base:.2f} M{x + 2.5 * k:.2f},{base - 10 * k:.2f} V{base:.2f}" stroke="{INK}" stroke-width="{2.2 * k:.2f}" stroke-linecap="round"/>'
            f'<circle cx="{x:.2f}" cy="{base - 28 * k:.2f}" r="{6 * k:.2f}" fill="#e8c09a" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{x - 6 * k:.2f},{base - 29 * k:.2f} Q{x:.2f},{base - 38 * k:.2f} {x + 6 * k:.2f},{base - 29 * k:.2f} Z" fill="#c25b2a" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{x + 2.6 * k:.2f}" cy="{base - 28.5 * k:.2f}" r="{0.6 * k:.2f}" fill="{INK}"/>')


def S(x, base, h, u, v):
    """a point given in symbol units (200 x 200 box) of a character drawn at (x, base, h) -> panel mm"""
    return P_(x, base, h)(u, v)


# ================================================================ PART 1, page 4 (panels 1-4)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)

p = pg.panel(0).alt(
    "The stairwell landing in the morning. At the left the stairwell window is closed; sunlight comes in from outside the "
    "picture (the sun is not drawn) and puts a small rainbow on the wall beside the window. Signora Rosa sits on her "
    "landing chair with a new tablet in her lap, both hands on it, its screen turned towards her. Teo stands on the flat "
    "landing beside her, his back to the window, and points at the rainbow. At the right the top of the stairs is behind "
    "a rail; nobody is on them.")
fy = landing(p, win=(4, 14, 22, 34), rail=70, chair=(52, 104, 0.95), rainbow=(30, 40, 22))
p.char("rosa", "stand", "l", x=52, base=104, h=84)
p.raw(tablet(48, 82, 14, back=True))
posed(p, "teo", "l", 34, 120, 60, L=S(34, 120, 60, 40, 70))
p.caption("Morning sun puts a rainbow on the stairwell wall. Teo spots it.", w=56)
say(p, "teo", "Look, Signora Rosa! A rainbow!", x=60, y=40, w=30)

p = pg.panel(1).alt(
    "Signora Rosa, sitting in the shade away from the patch of sunlight, turns her tablet so Teo can see it; she holds "
    "it with both hands. The screen is plain white with one small round call symbol in a corner. Teo leans in, smiling.")
fy = landing(p, chair=(30, 104, 0.95))
posed(p, "rosa", "r", 30, 104, 84, L=(38, 78), R=(58, 78))
p.raw(tablet(48, 74, 26, call=True) + hand("rosa", 38, 78, 84) + hand("rosa", 58, 78, 84))
p.char("teo", "stand", "l", x=72, base=124, h=60)
say(p, "rosa", "My new tablet, from my grandson Luca!", x=30, y=18, w=40)

p = pg.panel(2).alt(
    "Close up, in the shade. Signora Rosa holds the tablet with both hands; its screen is white. Teo holds his Looker, "
    "a magnifier on a string, very close to the screen and peers through it. A round close-up shows what the Looker "
    "sees: rows of tiny red, green and blue dots on black, and no white dot. No catcher yet.")
p.tint(WALL)
RL, RR = S(22, 132, 100, 112, 118), S(22, 132, 100, 150, 118)
posed(p, "rosa", "r", 22, 132, 100, L=RL, R=RR)
p.raw(tablet((RL[0] + RR[0]) / 2, RL[1] - 6, 30) + hand("rosa", *RL, 100) + hand("rosa", *RR, 100))
TL = S(70, 140, 84, 60, 96)
posed(p, "teo", "l", 70, 140, 84, L=TL)
p.prop("prop-looker", TL[0] - 9, TL[1] - 10, 12)
inner = '<rect x="-20" y="-20" width="40" height="40" fill="#111"/>'
for row in range(-3, 4):
    for col in range(-4, 4):
        for j, k in enumerate(("red", "green", "blue")):
            cx = col * 5.0 + j * 1.5 - 1.5
            inner += f'<rect x="{cx - 0.5:.2f}" y="{row * 5.0 - 1.7:.2f}" width="1.0" height="3.4" rx="0.3" fill="{SHAPE_COL[k]}"/>'
p.raw(G.zoom(66, 30, 14, inner, TL[0] - 4, TL[1] - 6))
say(p, "teo", "Tiny red, green and blue dots!", x=30, y=12, w=34, avoid=[(52, 16, 80, 44)])
say(p, "teo", "But no white ones!", x=40, y=52, w=26, avoid=[(52, 16, 80, 44), (RL[0] - 4, RL[1] - 22, RR[0] + 4, RR[1] + 4)])

p = pg.panel(3).alt(
    "Signora Rosa hugs the tablet to her chest, worried, both hands on it; the screen is against her cardigan. Teo looks "
    "up at her with the Looker in his hand, thinking. They are on the flat landing.")
fy = landing(p, rail=74)
RL, RR = S(28, 124, 96, 88, 118), S(28, 124, 96, 116, 120)
posed(p, "rosa", "r", 28, 124, 96, L=RL, R=RR)
p.raw(tablet(34, RL[1] - 2, 16, back=True, rot=-10) + hand("rosa", *RL, 96) + hand("rosa", *RR, 96))
p.char("teo", "think", "l", x=62, base=124, h=60)
say(p, "rosa", "Oh no. My white is broken.", x=26, y=10, w=34)
say(p, "rosa", "It goes back to the shop on Monday.", x=30, y=33, w=38)
say(p, "teo", "Wait! Let's ask in the Hum Room.", x=64, y=56, w=30)
pg.save(F("comic-1.svg"))
pg1 = pg

# ================================================================ page 5 (panels 5-8)
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)

p = pg.panel(0).bg("humroom", pan=0.5, zoom=1.2).alt(
    "The Hum Room. Mira, a yellow Logbook under her arm, and Pia, a pencil in her pocket, look up from the table. "
    "Signora Ines stands by the table. Coil the snail sits in the plant pot, antennae up. Teo runs in; Signora Rosa comes "
    "in behind him, holding her tablet with both hands. The printer is in the far corner, off. No catcher yet.")
p.raw(table(30, 90, 40))
p.char("mira", "stand", "r", x=38, base=124, h=54)
p.char("pia", "stand", "r", x=52, base=124, h=52)
p.char("ines", "stand", "l", x=76, base=124, h=88)
p.char("rosa", "stand", "r", x=8, base=118, h=78)
p.raw(tablet(12, S(8, 118, 78, 100, 120)[1], 9, back=True))
p.char("teo", "talk", "r", x=20, base=124, h=58)
p.coil("surprised", x=80, base=30, h=7, face="l")
p.caption("In the Hum Room: Mira, Pia, Signora Ines and Coil the snail.", w=62)
say(p, "teo", "Is Rosa's white broken?", x=22, y=40, w=26)

p = pg.panel(1).bg("humroom", pan=0.3, zoom=1.3).alt(
    "The same table. Pia holds up the old square tube, open at both ends, and looks through it at Coil on the table, her "
    "back to the window. Mira opens her Logbook. Signora Ines leans on the table, listening. No caps on the "
    "tube.")
p.raw(table(4, 92, 80))
p.coil("idle", x=30, base=92, h=7)
posed(p, "pia", "l", 54, 128, 64, L=(44, 78), R=(52, 80))
p.raw(cad("cad-tube.svg", 38, 72, h=12) + hand("pia", 44, 80, 64))
p.char("mira", "write", "r", x=14, base=128, h=54)
p.char("ines", "stand", "l", x=78, base=124, h=86)
say(p, "pia", "This tube!", x=60, y=40)
p.caption("Our tube with the tiny hole showed light going in straight lines.", w=60, y=104)

p = pg.panel(2).bg("humroom", pan=0.7, zoom=1.2).alt(
    "The printer has stopped, far off in the corner; the children stand back at the table. Signora Ines brings over two "
    "new prints, a slit cap and an eye cap, each with a small triangle on its top; the eye cap is seen from outside, so "
    "the lens card taped inside does not show. Teo has reached for them with both hands, then stopped, hands up, and "
    "looks at Mira and Pia. Nothing is on the tube yet.")
p.prop("prop-printer", 64, 20, 22)
IL, IR = S(52, 126, 92, 40, 96), S(52, 126, 92, 162, 92)
posed(p, "ines", "l", 52, 126, 92, L=IL, R=IR)
p.raw(cad("cad-slit-cap.svg", IL[0] - 6, IL[1] - 12, h=12) + cad("cad-eye-cap.svg", IR[0] - 6, IR[1] - 13, h=13) + hand("ines", *IL, 92) + hand("ines", *IR, 92))
P_t = posed(p, "teo", "r", 16, 126, 58, R=(26, 80))
p.raw(palm("teo", 26, 80, 58))
p.char("mira", "stand", "l", x=78, base=128, h=50)
p.caption("Ines printed a slit cap and an eye cap.", w=44)
say(p, "ines", "The lens card is inside.", x=66, y=40, w=26)
say(p, "teo", "Wait! Guess first, then Go!", x=16, y=58, w=28, avoid=[(IL[0] - 8, IL[1] - 16, IR[0] + 8, IR[1] + 3)])

p = pg.panel(3).bg("humroom", pan=0.45, zoom=1.3).alt(
    "Signora Ines holds up her phone in one hand, its screen towards the children, showing a plain white picture. On the "
    "table four small paper squares lie in a row: white, red with a triangle, green with a square, blue with a circle. "
    "Mira points at the squares; Pia and Teo look. Signora Rosa watches with her tablet. The catcher lies on the table "
    "in parts; nobody looks through it.")
p.raw(table(4, 84, 82))
posed(p, "ines", "l", 72, 124, 86, R=(84, 46))
p.raw(phone_up(84, 40, 14) + hand("ines", 84, 46, 86))
p.raw(squares(12, 78, 5.5) + cad("cad-tube.svg", 46, 74, h=10))
posed(p, "mira", "r", 14, 128, 54, R=(24, 84))
p.char("pia", "stand", "r", x=34, base=128, h=50)
p.char("teo", "stand", "r", x=50, base=128, h=52)
p.char("rosa", "stand", "l", x=8, base=124, h=80)
p.caption("The phone can show white, red, green and blue pictures.", w=48)
pg.save(F("comic-2.svg"))
pg2 = pg

# ================================================================ page 6 (panels 9-12, shorter)
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=148, first=9, page=6)

p = pg.panel(0).bg("humroom", pan=0.4, zoom=1.4).alt(
    "The table. The phone lies face down by Signora Ines's hand; Ines stands at the table, hands in her pockets. Mira "
    "holds up her guess card: one white square, nothing on it. No view through the catcher.")
p.raw(table(40, 52, 46) + phone_up(60, 51, 10, face_down=True))
p.char("ines", "ask", "l", x=74, base=70, h=60)
posed(p, "mira", "r", 20, 72, 44, R=(32, 34))
p.raw(guess_card(32, 28, 11, []) + hand("mira", 32, 33, 44))
say(p, "ines", "Which pictures' light is in the white?", x=62, y=12, w=40)
say(p, "mira", "My guess: none. White is just white.", x=30, y=10, w=30)

p = pg.panel(1).bg("humroom", pan=0.6, zoom=1.4).alt(
    "Pia holds up her guess card: a white square with one blue circle. Signora Ines is at the table. Signora Rosa holds up "
    "her tablet towards Pia with both hands; its screen is plain white with a faint blue tint. No view through the catcher.")
p.raw(table(36, 52, 50))
posed(p, "pia", "r", 18, 72, 44, R=(30, 34))
p.raw(guess_card(30, 29, 11, ["blue"]) + hand("pia", 30, 34, 44))
posed(p, "rosa", "l", 72, 70, 60, L=(56, 40), R=(64, 42))
p.raw(tablet(60, 38, 16, screen="bluish") + hand("rosa", 56, 42, 60) + hand("rosa", 64, 42, 60))
p.char("ines", "stand", "l", x=84, base=70, h=58)
say(p, "pia", "My guess: only the blue.", x=20, y=8, w=28)
say(p, "pia", "Her white looks a bit blue.", x=44, y=14, w=26)

p = pg.panel(2).bg("humroom", pan=0.3, zoom=1.4).alt(
    "Teo holds up his own drawing: a white square with a red triangle, a green square and a blue circle, the Looker "
    "hanging on his chest. Mira and Pia look at it. Signora Ines is at the table. No view through the catcher.")
p.raw(table(4, 54, 40))
posed(p, "teo", "l", 54, 72, 46, R=(66, 32))
p.raw(guess_card(66, 26, 13, ["red", "green", "blue"]) + hand("teo", 66, 32, 46))
p.char("mira", "stand", "r", x=26, base=72, h=42)
p.char("pia", "stand", "r", x=38, base=72, h=40)
p.char("ines", "stand", "l", x=82, base=70, h=58)
say(p, "teo", "My guess: all three!", x=18, y=7, w=30)
say(p, "teo", "I saw all three dots.", x=24, y=20, w=34)

p = pg.panel(3).bg("humroom", pan=0.7, zoom=1.4).alt(
    "The three children tap fists above the table, their cards in their other hands. The catcher lies on the table in "
    "three parts: the tube and the two caps. Signora Ines and Signora Rosa stand by the table. Coil, antennae dotted. No "
    "result, no view through the catcher.")
p.raw(table(10, 56, 70) + cad("cad-tube.svg", 30, 48, h=8) + cad("cad-slit-cap.svg", 18, 49, h=7) + cad("cad-eye-cap.svg", 44, 49, h=7))
C = (44, 62)
p.char("ines", "stand", "l", x=88, base=78, h=66)
posed(p, "mira", "r", 20, 74, 42, L=(12, 36), R=(C[0] - 3, C[1] + 2))
posed(p, "pia", "l", 68, 74, 40, R=(76, 36), L=(C[0] + 3, C[1] + 2))
posed(p, "teo", "r", 44, 76, 44, L=(C[0], C[1] + 3))
p.raw(guess_card(12, 32, 7, []) + guess_card(76, 32, 7, ["blue"]))
p.raw(hand("mira", C[0] - 3, C[1] + 2, 42) + hand("pia", C[0] + 3, C[1] + 2, 40) + hand("teo", C[0], C[1] + 3, 44))
p.coil("wait", x=80, base=56, h=5, face="l")
p.fx("Tap!", 34, 12)
say(p, "teo", "Go!", x=60, y=10)
p.caption("Your turn!", w=24, x=2.5, y=58)
pg.save(F("comic-3.svg"))
pg3 = pg

# ================================================================ PART 2, page 13 (panels 13-16)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=13)


def dim(p, a=0.22):
    p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="{p.h:.2f}" fill="{NIGHT}" opacity="{a}"/>')


p = pg.panel(0).bg("humroom", pan=0.5, zoom=1.3).alt(
    "The Hum Room with the curtains shut: a dim room. Signora Ines holds the phone upright with the white picture, about "
    "5 cm in front of the slit. Teo holds the catcher level with both hands, his eye a hand away from the eye cap's rim, "
    "frowning. Pia, Mira and Signora Rosa look on. A round close-up shows what Teo sees: a dark window with one thin "
    "white line in the middle, no colours.")
dim(p)
p.raw(table(2, 96, 85))
posed(p, "ines", "r", 12, 124, 84, R=(24, 62))
p.raw(phone_up(26, 58, 11) + hand("ines", 24, 64, 84))
box13, _ = look(p, "teo", 56, 128, 66, gap=8.0, cover=False)
PH = (box13[0] - 4, (box13[1] + box13[3]) / 2)
posed(p, "ines", "r", 12, 124, 84, R=(PH[0], PH[1] + 4))
p.raw(phone_up(PH[0], PH[1], 11) + hand("ines", PH[0], PH[1] + 4, 84))
p.char("pia", "stand", "l", x=74, base=128, h=52)
p.char("mira", "think", "l", x=84, base=128, h=54)
p.raw(view_inset(66, 34, 11, band=False, leader=(box13[2] - 2, box13[1])))
p.caption("Teo looks in from a hand away.", w=36)
say(p, "teo", "Only a line. No colours!", x=30, y=36, w=26, avoid=[(54, 22, 78, 46)])
say(p, "mira", "So none? Was I right?", x=70, y=58, w=26, avoid=[(54, 22, 78, 46)])

p = pg.panel(1).bg("humroom", pan=0.4, zoom=1.5).alt(
    "Pia points at the eye cap's rim and then at her own eye. Signora Ines, still holding the phone, raises her eyebrows. "
    "Teo looks at the rim of the catcher in his hands.")
dim(p)
IR = S(14, 126, 90, 140, 118)
posed(p, "ines", "r", 14, 126, 90, R=IR)
p.raw(phone_up(IR[0], IR[1] - 5, 11) + hand("ines", *IR, 90))
TL = S(46, 128, 60, 70, 150)
posed(p, "teo", "l", 46, 128, 60, L=TL)
p.raw(cad("cad-catcher.svg", TL[0] - 9, TL[1] - 6, h=8) + hand("teo", *TL, 60))
posed(p, "pia", "l", 74, 128, 60, L=(TL[0] + 3, TL[1] - 3))
say(p, "ines", "Where could the colours be going?", x=30, y=12, w=36)
say(p, "pia", "Put your eye close!", x=70, y=36, w=24)

p = pg.panel(2).bg("humroom", pan=0.55, zoom=1.4).alt(
    "Teo rests the rim of the eye cap gently round one eye, the other eye shut. Signora Ines holds the phone 5 cm from the "
    "slit. A round close-up shows his view: the line in the middle and a band of colours on each side: a faint blue "
    "nearest the line, a bright green, then red farthest. Mira writes on the results card.")
dim(p)
box, _ = look(p, "teo", 54, 126, 72, cover=False)
PH = (box[0] - 4, (box[1] + box[3]) / 2)
posed(p, "ines", "r", 12, 126, 88, R=(PH[0], PH[1] + 4))
p.raw(phone_up(PH[0], PH[1], 11) + hand("ines", PH[0], PH[1] + 4, 88))
p.char("mira", "write", "l", x=78, base=128, h=52)
p.raw(view_inset(66, 30, 13, band=True, leader=(box[2], box[1])))
p.fx("Wow!", 36, 22)
say(p, "teo", "A band of colours on each side!", x=26, y=46, w=30, avoid=[(52, 16, 80, 44)])
p.caption("Then red, green and blue, one at a time.", w=46, y=104)

p = pg.panel(3).bg("humroom", pan=0.35, zoom=1.4).alt(
    "Mira holds the results card up: in the white row the near end, the middle and the far end are ticked; red is ticked "
    "at the far end, green at the middle, blue at the near end. With her other hand she holds her rubber just above her "
    "'none' card, not touching it yet. Teo and Pia point at the card. Signora Ines and Signora Rosa stand by.")
p.raw(table(2, 96, 85) + guess_card(9, 104, 10, []))
p.char("ines", "stand", "l", x=90, base=118, h=72)
MR, ML = (36, 86), (9, 100)
posed(p, "mira", "r", 16, 128, 62, R=MR, L=ML)
p.raw(results_card(MR[0] - 6, MR[1] - 22, 24, filled=True) + hand("mira", *MR, 62))
p.raw(f'<rect x="{ML[0] - 3:.2f}" y="{ML[1] - 4:.2f}" width="6" height="3" rx="0.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>' + hand("mira", *ML, 62))
posed(p, "pia", "l", 62, 128, 48, L=(55, 80))
p.raw(hand("pia", 55, 80, 48))
posed(p, "teo", "l", 80, 128, 58, L=(56, 70))
p.raw(hand("teo", 56, 70, 58))
AV = [(MR[0] - 7, MR[1] - 23, MR[0] + 19, MR[1] + 1)]
say(p, "teo", "Red at the far end!", x=70, y=24, w=24, avoid=AV)
say(p, "pia", "Each place lights up with white too!", x=44, y=100, w=30, avoid=AV)
pg.save(F("comic-4.svg"))
pg4 = pg

# ================================================================ page 14 (panels 17-20)
pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=14)
pg.panels[0].w = 66.0                     # panel 18 has four speakers: it gets the wider half of the row
pg.panels[1].x = pg.panels[0].x + 66.0 + 4.0
pg.panels[1].w = 182.0 - 66.0 - 4.0

p = pg.panel(0).bg("humroom", pan=0.2, zoom=1.4).alt(
    "Mira lowers the rubber and turns to the back of her Logbook, to her Best Wrong Guesses page with a star at the top. "
    "She writes 'none' there beside a small empty square. Signora Ines sits beside her. Coil watches from the table edge.")
p.raw(table(2, 92, 62))
p.char("mira", "write", "r", x=20, base=128, h=60)
p.raw(logbook_open(28, 80, 22, 12, stars(33, 83) + f'<rect x="41" y="84" width="4" height="4" fill="#fff" stroke="{INK}" stroke-width="0.3"/>' + wavy(30, 88, 7, n=1)))
p.char("ines", "talk", "l", x=52, base=126, h=80)
p.coil("idle", x=6, base=92, h=6)
say(p, "ines", "What did it teach you?", x=44, y=12, w=26)
say(p, "mira", "Into Best Wrong Guesses it goes!", x=20, y=30, w=30)

p = pg.panel(1).bg("humroom", pan=0.6, zoom=1.3).alt(
    "Signora Rosa holds her tablet with both hands. Teo shows her the catcher, held low, not at anyone's eye; Mira shows "
    "her the results card. Pia stands beside them. Signora Ines listens.")
p.char("pia", "stand", "l", x=74, base=124, h=44)
RL, RR = S(96, 132, 86, 70, 120), S(96, 132, 86, 104, 122)
posed(p, "rosa", "l", 96, 132, 86, L=RL, R=RR)
p.raw(tablet(RL[0] + 4, RL[1] - 3, 15, back=True) + hand("rosa", *RL, 86) + hand("rosa", *RR, 86))
MR = S(54, 122, 64, 150, 110)
ML = S(54, 122, 64, 158, 104)
posed(p, "mira", "l", 54, 122, 64, R=ML)
p.raw(results_card(ML[0] - 6, ML[1] - 13, 12, filled=True) + hand("mira", *ML, 64))
TR = S(22, 130, 80, 125, 125)
posed(p, "teo", "r", 22, 130, 80, R=TR)
p.raw(cad("cad-catcher.svg", TR[0] - 2, TR[1] - 6, h=10) + hand("teo", *TR, 80))
AV = [(ML[0] - 7, ML[1] - 14, ML[0] + 7, ML[1] + 1)]
say(p, "teo", "The catcher spreads the light out!", x=16, y=30, w=30, avoid=AV)
say(p, "mira", "Each colour goes off at its own angle.", x=52, y=14, w=30, avoid=AV)
say(p, "mira", "Your white is red, green and blue together.", x=52, y=40, w=32, avoid=AV)
say(p, "rosa", "So it's not broken! I'll keep it!", x=92, y=116, w=34, avoid=AV)

p = pg.panel(2).bg("humroom", pan=0.8, zoom=1.3).alt(
    "The Hum Room wall: six marks pinned in a row: the upside-down window, the mirror copies, the singing straws, the "
    "stretched note, the dancing pendulums and the rainbow catcher. Mira reads from her Logbook. Teo and Pia stand by the "
    "wall. In a corner Signora Rosa sits with her tablet on a call, Luca's smiling face on the screen. Signora Ines stands "
    "beside the children.")
marks = ""
for i in range(6):
    x = 6 + i * 13.5
    marks += f'<rect x="{x:.2f}" y="10" width="11" height="11" fill="#fffdf4" stroke="{INK}" stroke-width="0.4"/><circle cx="{x + 5.5:.2f}" cy="9.6" r="0.9" fill="{CORAL}"/>'
ic = [f'<path d="M8,18 L11,13 L14,18 Z" fill="none" stroke="{INK}" stroke-width="0.5" transform="rotate(180 11 15.5)"/>',
      f'<path d="M23,13 v6 M21,16 h4" stroke="{INK}" stroke-width="0.5"/>',
      f'<path d="M37,12 v8 M40,12 v8 M43,12 v8" stroke="{SUN}" stroke-width="0.9"/>',
      f'<path d="M49,16 q2,-4 4,0 q2,4 4,0" fill="none" stroke="{SKY}" stroke-width="0.6"/>',
      f'<path d="M64,11 L62,18 M64,11 L66,18" stroke="{INK}" stroke-width="0.4"/><circle cx="62" cy="18.5" r="1" fill="{PLUM}"/><circle cx="66" cy="18.5" r="1" fill="{PLUM}"/>',
      shape("blue", 74.5, 15.5, 1.3) + shape("green", 77.5, 15.5, 1.3) + shape("red", 80.5, 15.5, 1.3)]
p.raw(marks + "".join(ic))
MR = S(14, 128, 56, 150, 135)
posed(p, "mira", "r", 14, 128, 56, R=MR)
p.raw(logbook_open(MR[0] - 2, MR[1] - 6, 14, 8) + hand("mira", *MR, 56))
p.char("teo", "stand", "r", x=34, base=128, h=52)
p.char("pia", "stand", "r", x=46, base=128, h=48)
p.char("ines", "stand", "l", x=60, base=124, h=78)
RL = S(80, 128, 64, 80, 120)
posed(p, "rosa", "l", 80, 128, 64, L=RL)
p.raw(tablet(RL[0], RL[1] - 5, 12, luca=True) + hand("rosa", *RL, 64))
say(p, "mira", "Light and sound bounce and bend!", x=24, y=36, w=42)
say(p, "ines", "And never point it at the sun.", x=64, y=34, w=40)

p = pg.panel(3).alt(
    "Next Pull. The courtyard, on flat ground. Teo blows into a straw; a paper rocket with a rounded, soft "
    "nose flies over the empty flowerbed, away from everyone. Signora Ines stands beside the children. Coil stops at the "
    "edge of the flowerbed, looking at the landing spot, antennae up.")
p.tint("#dcefd8")
p.raw(f'<rect x="0" y="0" width="{p.w:.2f}" height="70" fill="#cfe6f5"/><rect x="0" y="96" width="{p.w:.2f}" height="33" fill="#c9b79a"/>'
      f'<rect x="40" y="88" width="46" height="12" rx="2" fill="#8a6438" stroke="{INK}" stroke-width="0.5"/>')
p.char("teo", "stand", "r", x=16, base=122, h=46)
p.raw(f'<path d="M20,92 L29,88" stroke="{INK}" stroke-width="1.0"/>')
p.raw(f'<g transform="translate(60,44) rotate(-30)"><rect x="-8" y="-1.6" width="13" height="3.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<path d="M5,-1.6 Q9,0 5,1.6 Z" fill="{CORAL}" stroke="{INK}" stroke-width="0.5"/></g>'
      f'<path d="M30,86 Q40,58 52,50" fill="none" stroke="{MIST}" stroke-width="0.5" stroke-dasharray="1.2 1"/>')
p.char("ines", "stand", "l", x=70, base=124, h=72)
p.coil("surprised", x=82, base=88.5, h=6, face="l")
p.caption("Teo: how far can a puff go?", w=34)
pg.save(F("comic-5.svg"))
pg5 = pg


# ================================================================ cover, facts, map, tiles, activity, who's who
import json  # noqa: E402

pg = ComicPage("Cover", h=150, rows=1, cols=1, first=0)
p = pg.panel(0).alt(
    "The stairwell landing in morning light. Signora Rosa sits on her landing chair holding her new tablet, its screen "
    "plain white and turned towards her. Beside her on the flat landing Teo holds the catcher, a square tube with a cap "
    "on each end, in both hands at his chest, the slit cap towards the tablet, not at his eye. Mira and Pia stand next to "
    "him. The closed window is at the top left, the sun outside the picture. Coil sits on the window ledge, antennae "
    "asking.")
fy = landing(p, win=(8, 8, 30, 40), rail=150, chair=(120, 120, 1.0))
p.coil("question", x=p.ledge[0], base=p.ledge[1] + 0.4, h=7)
p.char("rosa", "stand", "l", x=120, base=120, h=96)
p.raw(tablet(112, 98, 18, back=True))
CL, CR = S(84, 146, 70, 78, 142), S(84, 146, 70, 122, 142)
posed(p, "teo", "r", 84, 146, 70, L=CL, R=CR)
p.raw(cad("cad-catcher-iso.svg", CL[0] - 1, CL[1] - 11, h=14) + hand("teo", *CL, 70) + hand("teo", *CR, 70))
p.char("pia", "stand", "r", x=60, base=146, h=62)
p.char("mira", "stand", "r", x=40, base=146, h=66)
pg.save(F("cover.svg"))


def facts():
    O = json.load(open(os.path.join(ROOT, "experiments", "OP-3", "cad", "check_mesh.json")))["summary"]
    hrs, grams = float(O["total_hours"]), float(O["total_grams"])
    left = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12"), (["icon-clock"], "40 min (6–8) · 50 min (9–12)"),
            (["icon-difficulty-2"], "difficulty 2")]
    right = [(["icon-print-hours"], f"print about {hrs:.1f} h, {grams:.0f} g (model estimate)"),
             (["arc-3"], "builds on: light goes in straight lines"), (["icon-warning"], "grown-up: page 2 first")]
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
    pg = ComicPage("Mark the map", w=70, h=48, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", zoom=1.6, pan=0.5).alt(
        "The big map on the Hum Room wall: the earlier circles are marked and the trail between them is coloured. Circle 18 "
        "holds a small band with three stripes under it, place for place; the trail from circle 18 to circle 19 is coloured "
        "half way, and Coil, last as always, sits on it. Pia points at circle 18.")
    C = [(5, 42), (10, 36), (7, 29), (13, 23), (20, 27), (26, 21), (23, 14), (30, 9)]
    p.raw(f'<path d="M5,42 ' + " ".join(f"L{x},{y}" for x, y in C[1:]) + f' L36,20" fill="none" stroke="{LEAF}" stroke-width="1.6"/>')
    for cx, cy in C:
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="#fff1c2" stroke="{INK}" stroke-width="0.4"/>')
    c18, c19 = (40, 25), (60, 10)
    p.raw(f'<path d="M{c18[0]},{c18[1]} L{(c18[0] + c19[0]) / 2},{(c18[1] + c19[1]) / 2}" stroke="{LEAF}" stroke-width="1.6"/>'
          f'<path d="M{(c18[0] + c19[0]) / 2},{(c18[1] + c19[1]) / 2} L{c19[0]},{c19[1]}" stroke="{MIST}" stroke-width="1.0" stroke-dasharray="1.4 1.4"/>')
    p.raw(f'<circle cx="{c18[0]}" cy="{c18[1]}" r="8" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
          f'<circle cx="{c19[0]}" cy="{c19[1]}" r="5.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>')
    x0 = c18[0] - 6
    band = f'<rect x="{x0}" y="{c18[1] - 4}" width="12" height="3.2" fill="#20242b"/>'
    for k, f in (("blue", 0.1), ("green", 0.45), ("red", 0.8)):
        band += f'<rect x="{x0 + 12 * f - 1.2:.2f}" y="{c18[1] - 4}" width="2.4" height="3.2" fill="{SHAPE_COL[k]}"/>'
        band += shape(k, x0 + 12 * f, c18[1] + 2.6, 1.1)
    p.raw(band)
    p.raw(f'<text x="{c18[0] - 9}" y="{c18[1] + 11}" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">18</text>'
          f'<text x="{c19[0] - 7}" y="{c19[1] + 1.6}" text-anchor="end" font-family="{FONT}" font-size="4.6" font-weight="800" fill="{INK}">19</text>')
    p.coil("trail", x=52, base=18.5, h=4.6)
    posed(p, "pia", "l", 58, 50, 32, L=(c18[0] + 8.5, c18[1] + 2))
    pg.save(F("mapmark.svg"))


def tile(name, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 28" width="80mm" height="28mm" role="img" '
           f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" '
           f'stroke-linecap="round">{body}</g></svg>')
    open(F(name), "w").write(svg)


def tiles():
    dots = '<rect x="-12" y="-12" width="24" height="24" fill="#111" stroke="none"/>'
    for r_ in range(-2, 3):
        for c_ in range(-2, 2):
            for j, k in enumerate(("red", "green", "blue")):
                dots += f'<rect x="{c_ * 5 + j * 1.5 - 0.5:.2f}" y="{r_ * 5 - 1.6:.2f}" width="1" height="3.2" fill="{SHAPE_COL[k]}" stroke="none"/>'
    body = (f'<rect x="4" y="24" width="40" height="2" fill="#a87b48"/><rect x="8" y="4" width="32" height="19" rx="1" fill="#2b2f36"/>'
            f'<rect x="10" y="6" width="28" height="15" fill="#dfefff" stroke="none"/>' + G.zoom(62, 14, 11, dots, 36, 12))
    tile("life-screen.svg", body, "A TV on a shelf, with a round close-up of tiny red, green and blue dots.")
    body = (f'<rect x="0" y="22" width="80" height="6" fill="#c9b79a" stroke="none"/><path d="M10,2 H70" />'
            + "".join(f'<path d="M{x},2 l-3,5 h6 Z" fill="#59636e"/><path d="M{x - 2.4},7 L40,24 L{x + 2.4},7 Z" fill="{c}" opacity="0.35" stroke="none"/>'
                      for x, c in ((22, SHAPE_COL["red"]), (40, SHAPE_COL["green"]), (58, SHAPE_COL["blue"])))
            + '<ellipse cx="40" cy="24" rx="6" ry="1.6" fill="#ffffff"/>')
    tile("life-stage.svg", body, "Three lamps, red, green and blue, on a stage ceiling, shine on one spot on the floor; where they meet the spot is white. Nobody looks into the lamps.")
    body = (f'<rect x="0" y="0" width="80" height="28" fill="#dcecf8" stroke="none"/><rect x="0" y="21" width="80" height="7" fill="#b9d89a" stroke="none"/>'
            + "".join(f'<path d="M{16 + i * 1.6},21 A{24 - i * 1.6},{18 - i * 1.6} 0 0 1 {64 - i * 1.6},21" fill="none" stroke="{c}" stroke-width="1.5"/>'
                      for i, c in enumerate(("#d63a2f", "#f08a24", "#f2d23a", "#2e9b4f", "#2f5fd0", "#7a4fa3")))
            + f'<circle cx="40" cy="17" r="2" fill="#e8c09a"/><rect x="38" y="19" width="4" height="6" rx="1" fill="#5aa6d6"/>')
    tile("life-sky.svg", body, "A child seen from behind looks at a rainbow over a park; the sun is behind the child, outside the picture.")
    body = (f'<rect x="0" y="20" width="80" height="8" fill="#c99a62" stroke="none"/><ellipse cx="40" cy="17" rx="22" ry="7" fill="#d8dde3"/>'
            f'<ellipse cx="40" cy="17" rx="3" ry="1" fill="#ffffff"/>'
            f'<path d="M24,15 Q32,11 40,11" fill="none" stroke="#2f5fd0" stroke-width="1"/><path d="M44,22 Q52,22 57,18" fill="none" stroke="#d63a2f" stroke-width="1"/>'
            f'<path d="M23,18 Q28,21 34,22" fill="none" stroke="#2e9b4f" stroke-width="1"/>')
    tile("life-disc.svg", body, "An old music disc lies on a table, shiny side up, with a few colours on it.")


def activity():
    LINE["on"] = True
    pg = ColourPage("Colour the stairwell", h=88)
    p = pg.panel(0).tint("#ffffff").alt(
        "Colouring page, line art. The stairwell landing in the morning; the window is closed and the sun is outside the "
        "picture. Signora Rosa sits on her landing chair with her tablet, Luca's face on the screen. Mira, Teo and Pia stand "
        "on the flat landing with their backs to the window and look at a band of colours on the wall: six empty stripes "
        "numbered 1 to 6. Nobody is on the stairs. Coil is on the window ledge.")
    landing(p, win=(6, 8, 26, 32), rail=160, chair=(140, 84, 0.9))
    p.coil("idle", x=p.ledge[0], base=p.ledge[1] + 0.4, h=6)
    for i in range(6):
        x = 62 + i * 9
        p.raw(f'<rect x="{x}" y="10" width="9" height="28" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<text x="{x + 4.5}" y="28" text-anchor="middle" font-family="{FONT}" font-size="5.2" font-weight="800" fill="{INK}">{i + 1}</text>')
    p.char("rosa", "stand", "l", x=140, base=84, h=74)
    p.raw(tablet(132, 62, 12, luca=True))
    p.char("mira", "stand", "r", x=62, base=86, h=44)
    p.char("teo", "stand", "r", x=80, base=86, h=42)
    p.char("pia", "stand", "r", x=98, base=86, h=40)
    pg.save(F("activity.svg"))
    LINE["on"] = False


if __name__ == "__main__":
    from comic import check_names
    from whoswho import whoswho
    facts()
    mapmark()
    tiles()
    activity()
    cast = check_names([pg1, pg2, pg3, pg4, pg5], item="OP-3")
    whoswho(cast, F("whoswho.svg"))
    tail_lint()
    import alt_text  # noqa: E402
    alt_text.apply()
    print("comic pages written")
