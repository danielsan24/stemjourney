#!/usr/bin/env python3
"""DY-1 comic script (14-page booklet: tools/booklet_format.py DY-1; guide design/COMIC_HOWTO.md; helper code from
content/DY-2/illustrations/make_comic.py, never its content).

22 panels: part 1 = panels 1-12 (pages 4-6, before the instructions), part 2 = panels 13-22 (pages 11-12, five each).
Also the cover, the facts strip, the who's who strip, the map-mark panel and its worked example (stamp), the
everyday-life tiles and the page-14 spot-the-differences activity. Characters are <use>s of design/style/assets.svg;
the lying child is drawn here (the asset library has no lying pose), with the character's fixed traits. The launcher,
the straw and the rocket are the CAD renders of make_comic_figs.py (run it first); the lying child's lips are put on the
straw's short end and the hand on the foot from anchors.json.

Held on every panel (script.md): launching only outdoors in the courtyard on a dry day; the child who blows lies behind
the launcher, face behind the holes, blowing through their OWN straw (name tape); no squeezed bottle anywhere; nobody in
the lane or in front of the launcher; Signora Ines beside the launching child, behind the launch line, within reach;
everyone else behind the launch line. Before page 11 nothing flies, no path, no marker, no landing.

Run: .venv/bin/python content/DY-1/illustrations/make_comic.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WOOD, WOOD_D = "#b98a55", "#8a6438"
WALL, WALL_D = "#eadcc4", "#d6c3a2"
GROUND, GROUND_D = "#cfc7b8", "#b9b0a0"
SKYC = "#dcecf8"
CARD, CARD_D = "#d9b98c", "#b8935f"
SKIN, SKIN_L = "#e9b98f", "#f1c9a5"
PEG = "#d8b27a"
TXT = 4.6            # in-art text: >= 4.52 mm (12.8 pt at master scale, BUILDER 1.6)


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


# ---------------------------------------------------------------- scenery (panel mm)

def img_at(p, name, cx, bottom, h=None, w=None):
    """a CAD render placed by its bottom middle; returns its box (x, y, w, h)"""
    _, ww, hh = nest_svg(F(name), 0, 0, h=h, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, h=hh)
    return (cx - ww / 2, bottom - hh, ww, hh)



def logbook(x, y, w, h, rows=(), rot=-3, size=TXT, under=None):
    """Mira's yellow Logbook, open, with big words / numbers (>= 4.52 mm). rows: [(text, x_off, y_off, colour)]"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="-1.6" y="-1.6" width="{w + 3.2:.2f}" height="{h + 3.2:.2f}" rx="1.6" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>',
         f'<path d="M{w / 2:.2f},0 L{w / 2:.2f},{h:.2f}" stroke="{MIST}" stroke-width="0.4"/>']
    for t, dx, dy, col in rows:
        o.append(T(dx, dy, t, size=size, anchor="start", colour=col))
    if under:
        o.append(under)
    o.append("</g>")
    return "".join(o)


def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


def _tip(c, x, y, gap=0.8):
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, 6):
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
    return (best[1], best[2]), r


def _seg_rect(x0, y0, x1, y1, r, pad=0.6):
    for i in range(21):
        t = i / 20
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if r[0] - pad < x < r[2] + pad and r[1] - pad < y < r[3] + pad:
            return True
    return False


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(22, 26, 30, 34, 38, 42), below=None, low=4.0):
    """a bubble beside the speaker's face: if x / y are not given, the position (and width) is searched so that the
    bubble is inside the panel, covers no face, overlaps no bubble, caption or `avoid` rect (x0, y0, x1, y1), sits
    below the panel's earlier bubbles (reading order) and its tail ends at the mouth (<= TAIL_MAX face radii) without
    passing under another bubble."""
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    taken = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    taken += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions]
    prev_cy = max([b["cy"] for b in p.bubbles], default=-1e9) if below is None else below
    faces = [f for ch in p.chars for f in ch["faces"]]
    if x is not None:
        tip, r = _tip(c, x, y, gap)
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, x, y, w=w, tail_to=tip) if tip else p.say(who, text, x, y, w=w)
    cands = []
    for ww in ((w,) if w else widths):
        lines = wrap(text, ww - 5, BUBBLE_MM)
        if len(lines) > 4:
            continue
        hh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
        for cx in [ww / 2 + 1.2 + 2.0 * i for i in range(int((p.w - ww - 2.4) / 2.0) + 1)]:
            for cy in [hh / 2 + 1.2 + 2.0 * j for j in range(int((p.h - hh - 2.4) / 2.0) + 1)]:
                if cy > my + low:
                    continue
                if p.bubbles and cy < prev_cy + 2.0 and cx - ww / 2 < p.bubbles[-1]["cx"] + p.bubbles[-1]["w"] / 2 + 1.0:
                    continue
                R = (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)
                if any(R[0] < t[2] + 1 and t[0] < R[2] + 1 and R[1] < t[3] + 1 and t[1] < R[3] + 1 for t in taken):
                    continue
                if any(R[0] < t[2] and t[0] < R[2] and R[1] < t[3] and t[1] < R[3] for t in avoid):
                    continue
                bad = False
                for fx, fy, fr in faces:
                    nx, ny = min(max(fx, R[0]), R[2]), min(max(fy, R[1]), R[3])
                    if math.hypot(nx - fx, ny - fy) < fr * 1.02:
                        bad = True
                        break
                if bad:
                    continue
                d = math.hypot(cx - mx, cy - my) - 0.5 * min(ww, hh)
                over = 14.0 if abs(cx - mx) < ww / 2 + 2 else 0.0      # straight above the head: the tail lands on the hair
                cands.append((d + 0.08 * ww + over, cx, cy, ww))
    cands.sort()
    why = {"tail": 0, "cross": 0}
    for sc, cx, cy, ww in cands[:4000]:
        tip, r = _tip(c, cx, cy, gap)
        if tip is None or r > TAIL_MAX - 0.05:
            why["tail"] += 1
            continue
        if any(_seg_rect(cx, cy, tip[0], tip[1], t) for t in taken):
            why["cross"] += 1
            continue
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, cx, cy, w=ww, tail_to=tip)
    if low < 16.0:      # second pass: a bubble may sit beside the face a little below the mouth (the tail lint is unchanged)
        return say(p, who, text, avoid=avoid, widths=widths, below=below, low=low + 6.0)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


def sa(p, who, text, side, w, dy=0.0, dx=0.0):
    """a bubble BESIDE the speaker's face (side 'l' or 'r'), its lower part level with the mouth, so the tail runs
    sideways to the mouth (pattern of content/FL-1); clamped inside the panel"""
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["faces"][0]
    Rr = max(r for _, _, r in c["faces"])
    lines = wrap(text, w - 5, BUBBLE_MM)
    bh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
    mx, my = c["mouth"]
    x = fx + (1 if side == "r" else -1) * (Rr + w / 2 + 2.0) + dx
    y = my - bh / 2 + 2.0 + dy
    x = min(max(x, w / 2 + 1.2), p.w - w / 2 - 1.2)
    y = min(max(y, bh / 2 + 1.2), p.h - bh / 2 - 1.2)
    return say(p, who, text, x, y, w=w)


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


def R(b):
    return [(b[0], b[1], b[0] + b[2], b[1] + b[3])]


INES_ALT = "Signora Ines is right beside the launching child, behind the launch line, within reach."
ANCH = json.load(open(F("anchors.json")))
CHALK = "#fbfbf6"
TAPE = "#f2d46b"
PAPER_C = "#fbfbf6"
SHED, SHED_D = "#9c6b4a", "#6f4a33"


# ---------------------------------------------------------------- scenery (panel mm)
def yard(p, ground=80.0, door=None, windows=True, shed=None, bench=None):
    """the Spindle Street courtyard on a dry, bright day: the house wall, the paving. shed = (x, w, h): the low shed;
    bench = (x, w): the bench with Signora Rosa's flowerpot (returns the pot rim's (x, y))"""
    w, h = p.w, p.h
    p.tint(WALL)
    o = [f'<rect x="0" y="0" width="{w:.2f}" height="{ground:.2f}" fill="{WALL}"/>',
         f'<rect x="0" y="{ground:.2f}" width="{w:.2f}" height="{h - ground:.2f}" fill="{GROUND}"/>',
         f'<path d="M0,{ground:.2f} L{w:.2f},{ground:.2f}" stroke="{INK}" stroke-width="0.5"/>']
    for i in range(1, 5):
        yy = ground + (h - ground) * i / 5
        o.append(f'<path d="M0,{yy:.2f} H{w:.2f}" stroke="{GROUND_D}" stroke-width="0.4"/>')
    if windows:
        for wx in range(8, int(w) - 10, 34):
            if ground > 40 and not (door and ground - 46 < 25 and door[0] - 4 < wx + 13 and wx < door[0] + door[1] + 4):
                o.append(f'<rect x="{wx:.2f}" y="8" width="13" height="17" fill="#f4faff" stroke="{INK}" stroke-width="0.4"/>'
                         f'<path d="M{wx + 6.5:.2f},8 v17" stroke="{WALL_D}" stroke-width="0.6"/>')
    if door:
        dx, dw = door
        o.append(f'<rect x="{dx - 1.5:.2f}" y="{ground - 46:.2f}" width="{dw + 3:.2f}" height="46" fill="{WALL_D}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{dx:.2f}" y="{ground - 44:.2f}" width="{dw:.2f}" height="44" fill="#8a6d57" stroke="{INK}" stroke-width="0.4"/>')
    if shed:
        sx, sw, sh = shed
        o.append(f'<rect x="{sx:.2f}" y="{ground - sh:.2f}" width="{sw:.2f}" height="{sh:.2f}" fill="{SHED}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{sx - 2:.2f},{ground - sh:.2f} L{sx + sw + 2:.2f},{ground - sh - 3:.2f} L{sx + sw + 2:.2f},{ground - sh - 0.5:.2f} L{sx - 2:.2f},{ground - sh + 2.5:.2f} Z" fill="{SHED_D}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{sx + sw * 0.3:.2f}" y="{ground - sh * 0.7:.2f}" width="{sw * 0.3:.2f}" height="{sh * 0.7:.2f}" fill="{SHED_D}" stroke="{INK}" stroke-width="0.4"/>')
    pot = None
    if bench:
        bx, bw = bench
        by = ground - 9
        o.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="2.4" rx="0.6" fill="{WOOD}" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{bx + 2:.2f}" y="{by + 2.4:.2f}" width="1.8" height="{ground - by - 2.4 + 1:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>'
                 f'<rect x="{bx + bw - 3.8:.2f}" y="{by + 2.4:.2f}" width="1.8" height="{ground - by - 2.4 + 1:.2f}" fill="{WOOD_D}" stroke="{INK}" stroke-width="0.4"/>')
        px = bx + bw * 0.5
        o.append(f'<path d="M{px - 5:.2f},{by - 7:.2f} L{px + 5:.2f},{by - 7:.2f} L{px + 3.6:.2f},{by:.2f} L{px - 3.6:.2f},{by:.2f} Z" fill="#c9774d" stroke="{INK}" stroke-width="0.5"/>'
                 f'<path d="M{px - 3:.2f},{by - 7:.2f} q1,-5 3,-6 q2,1 3,6" fill="{LEAF}" stroke="{INK}" stroke-width="0.4"/>')
        pot = (px, by - 7)
    p.raw("".join(o))
    return pot


def tape_line(x, y, w=3.0, l=14.0):
    """the tape launch line across the paving at x (seen from the side: a flat yellow strip)"""
    return f'<path d="M{x - w / 2:.2f},{y + 0.2:.2f} h{w:.2f} l{2.4:.2f},{1.6:.2f} h{-w:.2f} Z" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>'


def tape_across(x0, x1, y):
    return f'<rect x="{x0:.2f}" y="{y - 0.9:.2f}" width="{x1 - x0:.2f}" height="1.8" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>'


def tape_over(x, y0, y1, w=2.4, slant=0.35):
    """the tape launch line seen from the side of the lane: a strip ACROSS the lane (the lane runs to the right), from the
    far side (y0) to the near side (y1)"""
    d = (y1 - y0) * slant
    return (f'<path d="M{x + d:.2f},{y0:.2f} h{w:.2f} L{x + w:.2f},{y1:.2f} h{-w:.2f} Z" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>')


def grip(x, y, who, r=1.7):
    """fingers closed over a held object"""
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r * 0.75:.2f}" fill="{LOOK[who]["skin"]}" stroke="{INK}" stroke-width="0.4"/>'


def chalk(cx, cy, rx, ry=None):
    ry = ry or rx * 0.28
    return f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{CHALK}" stroke-width="1.1"/>'


def tent(x, y, num, s=1.0):
    """a paper marker tent standing on the paving at (x, y) with its number (>= 4.6 mm)"""
    w, h = 14 * s, 9.5 * s
    return (f'<path d="M{x - w / 2:.2f},{y:.2f} L{x:.2f},{y - h:.2f} L{x + w / 2:.2f},{y:.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            + T(x, y - 1.3 * s, num, size=max(TXT, 4.6 * s)))


def rocket(x, y, ang=0.0, s=1.0, nose="blunt"):
    """a paper rocket lying or held: tube 22 x 3.4 (s=1), two tape fins at the back; nose open / blunt (folded, taped)"""
    L, d = 22 * s, 3.4 * s
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f})">',
         f'<path d="M{-L / 2:.2f},{-d / 2 - 2.6 * s:.2f} l{5 * s:.2f},{2.6 * s:.2f} h{-5 * s:.2f} Z M{-L / 2:.2f},{d / 2 + 2.6 * s:.2f} l{5 * s:.2f},{-2.6 * s:.2f} h{-5 * s:.2f} Z" fill="{SKYC}" stroke="{INK}" stroke-width="0.35"/>',
         f'<rect x="{-L / 2:.2f}" y="{-d / 2:.2f}" width="{L:.2f}" height="{d:.2f}" fill="{PAPER_C}" stroke="{INK}" stroke-width="0.4"/>']
    if nose == "open":
        o.append(f'<ellipse cx="{L / 2:.2f}" cy="0" rx="{0.9 * s:.2f}" ry="{d / 2:.2f}" fill="#3b3f46" stroke="{INK}" stroke-width="0.35"/>')
    else:
        o.append(f'<path d="M{L / 2:.2f},{-d / 2:.2f} q{2.2 * s:.2f},{d / 2:.2f} 0,{d:.2f} Z" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>')
    o.append("</g>")
    return "".join(o)


def straw_held(x, y, ang=-70, s=1.0, letter="T", bend=True):
    """a bendy straw held up, its name tape with the letter (>= 4.6 mm) on the short end"""
    a = math.radians(ang)
    L = 26 * s
    x1, y1 = x + L * math.cos(a), y + L * math.sin(a)
    o = f'<path d="M{x:.2f},{y:.2f} L{x1:.2f},{y1:.2f}" stroke="{INK}" stroke-width="{2.8 * s:.2f}" stroke-linecap="round"/><path d="M{x:.2f},{y:.2f} L{x1:.2f},{y1:.2f}" stroke="#f4f4f4" stroke-width="{2.0 * s:.2f}" stroke-linecap="round"/>'
    if bend:
        b = math.radians(ang + 70)
        x2, y2 = x1 + 9 * s * math.cos(b), y1 + 9 * s * math.sin(b)
        o += f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{INK}" stroke-width="{2.8 * s:.2f}" stroke-linecap="round"/><path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="#f4f4f4" stroke-width="{2.0 * s:.2f}" stroke-linecap="round"/>'
        tx, ty = x1 + 5 * s * math.cos(b), y1 + 5 * s * math.sin(b)
    else:
        tx, ty = x + (L - 5) * math.cos(a), y + (L - 5) * math.sin(a)
    o += f'<rect x="{tx - 3.4:.2f}" y="{ty - 3.4:.2f}" width="6.8" height="6.8" rx="1" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>' + T(tx, ty + 1.65, letter, size=TXT)
    return o


def windmill(cx, cy, r, turning=False):
    o = [f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy + r * 1.6:.2f}" stroke="{WOOD_D}" stroke-width="0.9"/>']
    cols = [SKY, SUN, CORAL, LEAF]
    rot = 20 if turning else 0
    for i in range(4):
        a = math.radians(45 + 90 * i + rot)
        x1, y1 = cx + r * math.cos(a), cy - r * math.sin(a)
        a2 = a + math.radians(28)
        x2, y2 = cx + r * 0.85 * math.cos(a2), cy - r * 0.85 * math.sin(a2)
        o.append(f'<path d="M{cx:.2f},{cy:.2f} L{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} Z" fill="{cols[i]}" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.9" fill="{INK}"/>')
    if turning:
        o.append(f'<path d="M{cx - r - 2:.2f},{cy - 2:.2f} q-1,4 1,7 M{cx + r + 2:.2f},{cy + 2:.2f} q1,-4 -1,-7" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    return "".join(o)


LOOK = {"teo": dict(hair="#1f2328", shirt=PLUM, legs="#3b3f46", feet=CORAL, skin="#8d5a3b", afro=True),
        "pia": dict(hair="#1f2328", shirt=SUN, legs=LEAF, feet="#3b3f46", skin="#f1c9a5", streak=LEAF),
        "mira": dict(hair="#1f2328", shirt="stripes", legs="#3b3f46", feet="#3b3f46", skin="#b5784f", glasses=True)}


def lying(p, who, mouth, ground, hold, r=5.2, colour_only=False, art=None):
    """a child lying on the tummy on the paving behind the launcher, facing right (down the lane), propped on the
    elbows, lips on the straw's short end at `mouth`, one hand on the launcher's foot at `hold`. Drawn here: the asset
    library has no lying pose. Fixed traits: Teo's black curly hair, purple top, coral boots; Pia's dungarees and green
    streak (her left ear, with the hearing aid, is on the far side in this right-facing view); Mira's glasses and stripes."""
    L = dict(LOOK[who], skin=art) if art else LOOK[who]
    mx, my = mouth
    hx, hy = mx - r * 0.75, my - r * 0.55
    la = ' opacity="1"' if art else ""            # tools/comic.lineart keeps such a stroke paper-white
    o = []
    tx0, tx1 = hx - r * 4.2, hx - r * 0.9          # a shorter torso (judge D r1: the slab read as no body)
    ty = ground - r * 1.35
    lg = L["legs"]
    # two legs from the hip: the far one straight along the ground, the near one bent at the knee, foot up (a lying pose)
    hipx, hipy = tx0 + r * 0.4, ground - r * 0.85
    def limb(pts, colour, wd):
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{wd + 0.8:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{wd:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    fknee = (hipx - r * 2.0, ground - r * 0.45)
    far_foot = (fknee[0] + r * 0.2, fknee[1] - r * 1.5)
    knee = (hipx - r * 2.3, ground - r * 0.5)
    near_foot = (knee[0] - r * 0.5, knee[1] - r * 1.4)
    o.append(limb([(hipx, hipy), fknee, far_foot], lg, r * 0.9))
    o.append(f'<ellipse cx="{far_foot[0]:.2f}" cy="{far_foot[1] - r * 0.3:.2f}" rx="{r * 0.5:.2f}" ry="{r * 0.62:.2f}" fill="{L["feet"]}" stroke="{INK}" stroke-width="0.45" transform="rotate(20 {far_foot[0]:.2f} {far_foot[1] - r * 0.3:.2f})"/>')
    o.append(limb([(hipx, hipy - r * 0.1), knee, near_foot], lg, r * 0.95))
    o.append(f'<ellipse cx="{near_foot[0]:.2f}" cy="{near_foot[1] - r * 0.3:.2f}" rx="{r * 0.5:.2f}" ry="{r * 0.62:.2f}" fill="{L["feet"]}" stroke="{INK}" stroke-width="0.45" transform="rotate(-25 {near_foot[0]:.2f} {near_foot[1] - r * 0.3:.2f})"/>')
    fill = L["shirt"]
    # torso: rounded, wider at the shoulders, rising towards the chest
    o.append(f'<path d="M{tx0:.2f},{ground - r * 0.25:.2f} L{tx0:.2f},{ty + r * 0.05:.2f} Q{(tx0 + tx1) / 2:.2f},{ty - r * 0.55:.2f} {tx1:.2f},{ty - r * 0.45:.2f} '
             f'L{tx1 + r * 0.2:.2f},{ground - r * 0.3:.2f} Z" fill="{"#ffffff" if fill == "stripes" else fill}" stroke="{INK}" stroke-width="0.5" stroke-linejoin="round"/>')
    if fill == "stripes":
        for k in range(1, 6):
            xx = tx0 + (tx1 - tx0) * k / 6
            o.append(f'<path d="M{xx:.2f},{ty - r * 0.1:.2f} V{ground - r * 0.35:.2f}" stroke="{SKY}" stroke-width="{r * 0.28:.2f}"/>')
    if who == "pia":
        o.append(f'<rect x="{tx0 + 0.5:.2f}" y="{ty + r * 0.5:.2f}" width="{tx1 - tx0 - 1:.2f}" height="{r * 0.8:.2f}" rx="{r * 0.3:.2f}" fill="{LEAF}" stroke="{INK}" stroke-width="0.4"/>')
    # the far arm: forearm flat on the ground under the chest (both arms show)
    o.append(limb([(tx1 - r * 0.6, ty + r * 0.4), (tx1 + r * 0.2, ground - r * 0.25), (tx1 + r * 1.6, ground - r * 0.3)], L["skin"], r * 0.55))
    # chest propped up on the elbows, neck: the head joins the body
    cx0, cy0, cx1, cy1 = tx1 - r * 0.75, ty + r * 0.45, hx - r * 0.75, hy + r * 1.45
    skin = L["skin"]
    chest = "#ffffff" if fill == "stripes" else fill
    o.append(f'<path d="M{cx1:.2f},{cy1:.2f} L{hx - r * 0.35:.2f},{hy + r * 0.6:.2f}" stroke="{INK}" stroke-width="{r * 0.8 + 0.9:.2f}" stroke-linecap="round"/>'
             f'<path d="M{cx0:.2f},{cy0:.2f} L{cx1:.2f},{cy1:.2f}" stroke="{INK}" stroke-width="{r * 1.3 + 0.9:.2f}" stroke-linecap="round"/>'
             f'<path d="M{cx1:.2f},{cy1:.2f} L{hx - r * 0.35:.2f},{hy + r * 0.6:.2f}" stroke="{skin}"{la} stroke-width="{r * 0.8:.2f}" stroke-linecap="round"/>'
             f'<path d="M{cx0:.2f},{cy0:.2f} L{cx1:.2f},{cy1:.2f}" stroke="{chest}" stroke-width="{r * 1.3:.2f}" stroke-linecap="round"/>')
    # forearm on the ground to the hand on the foot
    ex, ey = hx - r * 0.6, ground - r * 0.2
    o.append(f'<path d="M{hx - r * 1.6:.2f},{ty + r * 0.3:.2f} L{ex:.2f},{ey:.2f} L{hold[0]:.2f},{hold[1]:.2f}" fill="none" stroke="{INK}" stroke-width="{r * 0.62 + 0.8:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{hx - r * 1.6:.2f},{ty + r * 0.3:.2f} L{ex:.2f},{ey:.2f} L{hold[0]:.2f},{hold[1]:.2f}" fill="none" stroke="{L["skin"]}"{la} stroke-width="{r * 0.62:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    # head
    if L.get("afro"):
        for a in range(0, 360, 40):
            o.append(f'<circle cx="{hx - r * 0.25 + r * 0.95 * math.cos(math.radians(a)):.2f}" cy="{hy - r * 0.35 + r * 0.95 * math.sin(math.radians(a)):.2f}" r="{r * 0.55:.2f}" fill="{L["hair"]}" stroke="{INK}" stroke-width="0.3"/>')
    else:
        o.append(f'<path d="M{hx - r * 1.15:.2f},{hy + r * 0.9:.2f} Q{hx - r * 1.4:.2f},{hy - r * 1.25:.2f} {hx + r * 0.2:.2f},{hy - r * 1.1:.2f} L{hx - r * 0.4:.2f},{hy + r * 0.4:.2f} Z" fill="{L["hair"]}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{r:.2f}" fill="{L["skin"]}" stroke="{INK}" stroke-width="0.5"/>')
    if L.get("afro"):
        o.append(f'<path d="M{hx - r * 1.0:.2f},{hy - r * 0.2:.2f} Q{hx - r * 0.6:.2f},{hy - r * 1.6:.2f} {hx + r * 0.7:.2f},{hy - r * 0.8:.2f}" fill="{L["hair"]}" stroke="{INK}" stroke-width="0.4"/>')
    else:
        o.append(f'<path d="M{hx - r * 1.0:.2f},{hy - r * 0.1:.2f} Q{hx - r * 0.7:.2f},{hy - r * 1.3:.2f} {hx + r * 0.75:.2f},{hy - r * 0.75:.2f} L{hx - r * 0.2:.2f},{hy - r * 0.55:.2f} Z" fill="{L["hair"]}" stroke="{INK}" stroke-width="0.4"/>')
    if L.get("streak"):
        o.append(f'<path d="M{hx - r * 0.5:.2f},{hy - r * 0.95:.2f} q{r * 0.6:.2f},{-r * 0.2:.2f} {r * 1.1:.2f},{r * 0.2:.2f}" fill="none" stroke="{LEAF}" stroke-width="{r * 0.25:.2f}"/>')
    o.append(f'<circle cx="{hx + r * 0.45:.2f}" cy="{hy - r * 0.05:.2f}" r="{r * 0.13:.2f}" fill="{INK}"/>')
    if L.get("glasses"):
        o.append(f'<circle cx="{hx + r * 0.45:.2f}" cy="{hy - r * 0.05:.2f}" r="{r * 0.32:.2f}" fill="none" stroke="{SKY}" stroke-width="0.45"/>')
    o.append(f'<path d="M{hx + r * 0.55:.2f},{my:.2f} L{mx:.2f},{my:.2f}" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>')
    p.raw("".join(o))
    if not colour_only:
        p.chars.append(dict(who=who, sid=who + "-lying", mouth=(hx + r * 0.7, my), face=(hx, hy, r), faces=[(hx, hy, r * 1.25)]))


def launcher_at(p, name, front_x, ground, sc=0.42):
    """a CAD render of the launcher placed so its foot's front edge is at (front_x, ground), sc panel mm per render mm
    (the same sc for every hole, so the launcher is the same size); returns the anchors in panel mm"""
    a = ANCH[name]
    x0, y0 = front_x - a["front"][0] * sc, ground - a["front"][1] * sc
    p.img(F(name), x0, y0, h=a["h"] * sc)
    out = {k: (x0 + a[k][0] * sc, y0 + a[k][1] * sc) for k in ("mouth", "hold", "tip", "front") if k in a}
    return out


def card(x, y, w, ang, rot=0, label=None):
    """a guess card held up: a launcher drawn with a straw at that slant (no path, no landing)"""
    h = w * 0.72
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})">',
         f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.06:.2f}" fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/>']
    gx, gy = w * 0.3, h * 0.86
    o.append(f'<path d="M{w * 0.08:.2f},{gy:.2f} h{w * 0.84:.2f}" stroke="{MIST}" stroke-width="0.5"/>'
             f'<rect x="{gx - w * 0.1:.2f}" y="{gy - h * 0.06:.2f}" width="{w * 0.2:.2f}" height="{h * 0.06:.2f}" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
             f'<rect x="{gx - w * 0.03:.2f}" y="{gy - h * 0.36:.2f}" width="{w * 0.06:.2f}" height="{h * 0.3:.2f}" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>')
    a = math.radians(ang)
    L = w * 0.5
    sx, sy = gx, gy - h * 0.36
    o.append(f'<path d="M{sx:.2f},{sy:.2f} L{sx + L * math.cos(a):.2f},{sy - L * math.sin(a):.2f}" stroke="{INK}" stroke-width="{w * 0.07:.2f}" stroke-linecap="round"/>'
             f'<path d="M{sx:.2f},{sy:.2f} L{sx + L * math.cos(a):.2f},{sy - L * math.sin(a):.2f}" stroke="#f4f4f4" stroke-width="{w * 0.045:.2f}" stroke-linecap="round"/>')
    if label:
        o.append(T(w * 0.78, h * 0.32, label, size=TXT))
    o.append("</g>")
    return "".join(o), h


def hand_at(x, base, h, pose):
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h), "cheer": (x, base - 0.95 * h)}[pose]


def launch_scene(p, who, name, ground=64.0, front_x=62.0, sc=0.42, ines=True, others=(), markers=(), circles=True, r=6.0, ines_dx=-22, ines_h=60, art=None):
    """the launch set-up from the side, close: the tape launch line, the launcher on it (CAD render), the child lying
    behind it with lips on their own straw's short end and a hand on the foot; Ines right beside the child (drawn just
    behind the child's shoulders), behind the line; the others further back, behind the line; the lane to the right
    is empty of people."""
    a = ANCH[name]
    mx = front_x - (a["front"][0] - a["mouth"][0]) * sc
    if ines:
        p.char("ines", "stand", "r", x=mx + ines_dx, base=ground + 3, h=ines_h)
    if circles:
        p.raw(chalk(front_x + 12, ground + 6, 6, 1.8) + chalk(front_x + 24, ground + 6, 5, 1.6))
    for x_, num in markers:
        p.raw(tent(x_, ground + 7.0, num, s=0.9))
    p.raw(tape_across(front_x - 1.0, front_x + 1.0, ground + 2.0))
    A = launcher_at(p, name, front_x, ground + 2.0, sc)
    lying(p, who, A["mouth"], ground + 2.0, A["hold"], r=r, art=art)
    for x, pose, face, hh, wh in others:            # drawn after the lying child, so raised feet never cover a face
        p.char(wh, pose, face, x=x, base=ground + 4, h=hh)
    return A


TAILS_PAGE = PAGE

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The Spindle Street courtyard on a dry, bright morning; the paving is dry. Signora Rosa, "
                    "silver curls and plum cardigan, has chalked three circles in a row on the paving and holds her stick of chalk up. Mira, Teo and Pia "
                    "come out of the Hum Room door. The bench with a flowerpot stands at the side. No launcher, no rocket.")
yard(p, ground=88.0, door=(6, 20), bench=(62, 24))
p.raw(chalk(12, 120, 9.5, 3.0) + chalk(34, 120, 9.5, 3.0) + chalk(56, 120, 9.5, 3.0))
p.char("mira", "stand", "r", x=10, base=108, h=42)
p.char("teo", "surprised", "r", x=28, base=108, h=42)
p.char("pia", "stand", "r", x=46, base=108, h=40)
p.char("rosa", "talk", "l", x=74, base=126, h=54)
p.raw(f'<path d="M64.6,99 l-2.2,-5" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/><path d="M64.6,99 l-2.2,-5" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>')
p.caption("Signora Rosa chalks circles in the courtyard.", x=2.5, y=2.5, w=40)
say(p, "rosa", "Near, middle and far!")

p = pg.panel(1).alt("Wide view down the courtyard: three chalk circles in a row on the paving, near, middle and far, about 1 m, "
                    "1.7 m and 2.5 m from a tape line at the near end. The low shed stands right beside the near end of the lane, "
                    "its roof above head height. Signora Rosa raises a hand towards the far circle; the children stand beside "
                    "her, behind the tape line, on the ground.")
yard(p, ground=70.0, shed=(2, 26, 34))
p.raw(tape_over(38, 117, 126) + chalk(51, 121, 5.5, 1.9) + chalk(64, 121, 5.5, 1.9) + chalk(80, 121, 6, 2.0))
p.char("mira", "stand", "r", x=6, base=128, h=36)
p.char("teo", "stand", "r", x=17, base=130, h=36)
p.char("pia", "stand", "r", x=28, base=130, h=34)
p.char("rosa", "talk", "r", x=38, base=115, h=46)
say(p, "rosa", "On Saturday I have a landing game.", avoid=[(46, 0, 89, 129)])
sa(p, "rosa", "Land a rocket in the far circle!", "r", 34)

p = pg.panel(2).alt("Teo jumps up in his coral-red boots; Mira opens her yellow Logbook; Pia pulls a ruler out of a dungaree "
                    "pocket. All three look down the lane, to the right, at the far circle.")
yard(p, ground=78.0, windows=True)
p.raw(chalk(76, 116, 10, 3.0))
p.char("teo", "cheer", "r", x=16, base=124, h=50)
p.char("mira", "write", "r", x=38, base=126, h=48)
p.char("pia", "build", "r", x=60, base=128, h=44)
say(p, "teo", "A rocket? Can we make one?")
say(p, "mira", "How far is the far circle?")

p = pg.panel(3).alt("Pia stands behind the tape line and points down the empty lane. Coil the snail sits on the rim of the "
                    "flowerpot on the bench, beside the lane, antennae in a question mark. No launcher yet.")
pot = yard(p, ground=74.0, bench=(62, 24))
p.raw(tape_over(40, 110, 126) + chalk(58, 118, 7, 2.3) + chalk(78, 118, 7, 2.3))
p.char("pia", "point", "r", x=22, base=122, h=48)
p.coil("question", x=pot[0], base=pot[1] + 0.5, h=9, face="l")
p.caption("Coil the snail watches from the flowerpot.", x=46, y=2.5, w=40)
say(p, "pia", "What if we had a launcher?", x=42, y=63, w=32)
pg.save(F("comic-1.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p2"
p = pg.panel(0).alt("Signora Ines comes out of the Hum Room door with the printed launcher in one hand and the former in the "
                    "other; the children gather round her. The launcher is seen from behind: three holes, the numbers 5, 45 and 80 "
                    "in the foot. No straw in a hole, no rocket.")
yard(p, ground=84.0, door=(8, 20))
p.char("ines", "stand", None, x=40, base=126, h=66)
img_at(p, "cad-launcher-back.svg", 56, 118, h=24)
img_at(p, "cad-former.svg", 31, 121, h=22)
p.char("teo", "stand", "r", x=14, base=129, h=36)
p.char("mira", "stand", "l", x=82, base=128, h=40)
p.char("pia", "stand", "l", x=70, base=130, h=36)
p.caption("Signora Ines brings a launcher and a former.", x=2.5, y=2.5, w=44)
say(p, "ines", "It has three holes: 5, 45 and 80.")

p = pg.panel(1).alt("Three children side by side, each holding up their own bendy straw with a name tape on the short end: M, T "
                    "and P. Teo bends his like an L. No rocket.")
yard(p, ground=78.0, windows=False)
for who, x, let, fc in (("mira", 10, "M", "r"), ("teo", 43, "T", "r"), ("pia", 71, "P", "r")):
    teo = who == "teo"                 # Teo's straw is in his other hand, so his bubble's tail reaches his mouth
    p.char(who, "stand" if teo else "talk", fc, x=x, base=124, h=58)
    hx_, hy_ = (x - 6.6, 109.0) if teo else (x + 10.2, 94.5)
    p.raw(straw_held(hx_ + (0.8 if teo else 0), hy_ + 3 + (0 if teo else 2), -106 if teo else -82, 1.15, let, bend=teo) + grip(hx_, hy_, who))
p.caption("Mira, Teo and Pia each have their own straw.", x=2.5, y=2.5, w=48)
say(p, "teo", "Mine has my T on it!", avoid=[(0, 55, 36, 110), (76, 55, 89, 110)])

p = pg.panel(2).alt("Signora Rosa stands at the tape line, one finger up, smiling. The children listen; Signora Ines holds the "
                    "launcher.")
yard(p, ground=84.0)
p.raw(tape_over(38, 106, 126))
p.char("rosa", "talk", "r", x=22, base=126, h=56)
p.char("pia", "stand", "l", x=50, base=130, h=38)
p.char("ines", "stand", "l", x=74, base=124, h=62)
img_at(p, "cad-launcher-back.svg", 66, 110, h=18)
say(p, "rosa", "Name your hole first. No swapping!")

p = pg.panel(3).alt("Teo holds his own straw and remembers: a thought bubble shows a syringe pushing water along a tube under a "
                    "box, the box lifted. Mira and Pia listen. Nothing is launched.")
yard(p, ground=94.0)
p.char("teo", "think", "r", x=22, base=126, h=62)
p.char("mira", "stand", "l", x=64, base=128, h=52)
p.char("pia", "stand", "l", x=80, base=130, h=48)
tb = (f'<ellipse cx="62" cy="27" rx="24" ry="14" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<circle cx="39" cy="44" r="2.0" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><circle cx="33" cy="52" r="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M55,29.5 Q63,38 71.5,32" fill="none" stroke="{SKY}" stroke-width="1.6"/>'
      f'<rect x="66" y="17" width="11" height="9" fill="{CARD}" stroke="{INK}" stroke-width="0.4"/><path d="M69.5,26 v6 h4 v-6" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>')
p.raw(tb)
p.raw(f'<rect x="46" y="27" width="9" height="5" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><rect x="49" y="27.4" width="5.6" height="4.2" fill="{SKY}"/>'
      f'<path d="M49,27.2 v4.6 M49,29.5 h-6 M43,27 v5" stroke="{INK}" stroke-width="0.9" stroke-linecap="round"/>')
say(p, "teo", "A push on a syringe went through water", avoid=[(30, 0, 89, 46)])
say(p, "teo", "and lifted a box!", avoid=[(30, 0, 89, 46)])
pg.save(F("comic-2.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=176, first=9, page=6)
PAGE[0] = "p3"
p = pg.panel(0).alt("Pia holds a paper strip at the former, about to roll it; Teo holds out his hand: wait. Signora Ines beside "
                    "them. No rocket on a straw; nobody lies at the launcher.")
yard(p, ground=54.0, windows=False)
p.char("ines", "stand", "l", x=80, base=84, h=50)
p.char("pia", "build", "r", x=16, base=86, h=42)
img_at(p, "cad-former.svg", 23, 84, h=17)
p.raw(f'<rect x="22.4" y="69" width="10" height="10" fill="{PAPER_C}" stroke="{INK}" stroke-width="0.4"/>')
p.char("teo", "point", "l", x=56, base=86, h=44)
say(p, "teo", "Wait! Guess first, then Go!")

p = pg.panel(1).alt("Signora Ines asks; Mira stands beside her and holds up her card: a launcher drawn with a straw "
                    "lying almost flat. No flight path on the card or in the courtyard.")
yard(p, ground=54.0, windows=False)
p.char("ines", "ask", "r", x=12, base=84, h=50)
p.char("mira", "talk", "r", x=56, base=86, h=42)
c, ch = card(64, 50, 22, 6, rot=-3)
p.raw(c + grip(63.6, 64.6, "mira", 1.5))
say(p, "ines", "Which hole goes farthest?", x=31, y=12, w=32)
say(p, "mira", "My guess: hole 5.", x=69, y=25, w=30)
say(p, "mira", "It points right at the far circle.", x=34, y=52, w=26)

p = pg.panel(2).alt("Teo holds up his card: a launcher with a straw pointing almost straight up. Coil on the flowerpot, antennae "
                    "in an exclamation mark. No flight path.")
pot = yard(p, ground=58.0, windows=False, bench=(67, 20))
p.char("teo", "talk", "r", x=16, base=86, h=52)
c, ch = card(27, 54, 24, 80, rot=4)
p.raw(c + grip(26, 61, "teo"))
p.coil("surprised", x=pot[0], base=pot[1] + 0.5, h=8, face="l")
say(p, "teo", "My guess: hole 80.", x=42, y=12, w=30)
say(p, "teo", "Real rockets point at the sky!", x=52, y=33, w=34)

p = pg.panel(3).alt("Pia holds up her card: a launcher with a straw at a middle slant. Mira and Teo stand with her; the three "
                    "children say Go! together beside the launcher. Signora Ines beside them. No result; nothing flies.")
yard(p, ground=56.0, windows=False)
p.char("ines", "stand", "r", x=8, base=84, h=46)
p.char("pia", "talk", "r", x=30, base=86, h=40)
c, ch = card(38.5, 58, 17, 45, rot=-3)
p.raw(c + grip(38, 66, "pia", 1.5))
img_at(p, "cad-launcher-back.svg", 49, 85, h=12)
p.char("mira", "cheer", "l", x=64, base=86, h=36)
p.char("teo", "cheer", "l", x=78, base=86, h=36)
p.caption("Your turn! Guess first.", x=2.5, y=2.5, w=30)
say(p, "pia", "My guess: hole 45.", x=50, y=12, w=30)
say(p, "pia", "It's the middle one of the three.", x=63, y=31, w=40)
p.fx("Go!", 76, 47, size=7, rot=-6, colour=CORAL)
pg.save(F("comic-3.svg"))
STORY.append(pg)


def five(title, first, page):
    """five panels: 2 + 2 + one full-width panel"""
    pg = ComicPage(title, h=262, rows=3, cols=2, first=first, page=page)
    pg.panels[4].w = 182.0
    pg.panels.pop(5)
    return pg


# ================================================================ PART 2 (pages 11-12)
pg = five("Comic, part 2 (panels 13 to 17)", 13, 11)
PAGE[0] = "p4"
p = pg.panel(0).alt("The courtyard lane, empty. The launcher stands on the tape launch line, Teo's own straw with his name tape in "
                    "hole 45, the first rocket on it; its front end is open. Teo lies behind the launcher, face behind the holes, "
                    "one hand on its foot, lips on the short end of his own straw. " + INES_ALT + " Mira stands further back, "
                    "behind the launch line.")
yard(p, ground=40.0, windows=False)
A = launch_scene(p, "teo", "cad-launch-45-rocket.svg", others=[(6, "stand", "r", 38, "mira")])
say(p, "teo", "Lane clear?", x=66, y=9, w=36)
sa(p, "ines", "Clear!", "r", 18, dy=3)
p.fx("Pfft!", 77, 50, size=6, rot=-4, colour=SKY)

p = pg.panel(1).alt("The rocket has dropped on the paving a hand's width in front of the launcher. Teo, mouth off his straw, has "
                    "fetched it and holds it up, off the straw, its open nose showing. Signora "
                    "Ines stands beside him.")
yard(p, ground=40.0, windows=False)
A = launcher_at(p, "cad-launch-45.svg", 78, 79, 0.26)
p.char("ines", "ask", "r", x=12, base=82, h=54)
p.char("teo", "talk", "r", x=42, base=84, h=44)
p.raw(rocket(60, 59, ang=-18, s=0.9, nose="open") + grip(51.5, 62, "teo"))
p.caption("The rocket drops right by the launcher.", x=48, y=2.5, w=38)
say(p, "ines", "Where did the air go?")
say(p, "teo", "Out the front! The nose is open.", x=67, y=33, w=40)

p = pg.panel(2).alt("Behind the launch line, Pia folds the rocket's tip over twice and presses tape round it; the nose is blunt. "
                    "Mira stands beside her, a marker tent marked 45 on the paving. Teo watches.")
yard(p, ground=40.0, windows=False)
p.char("pia", "build", "r", x=20, base=84, h=50)
p.raw(rocket(30, 68, ang=0, s=1.0, nose="blunt") + grip(24, 68.6, "pia"))
p.char("mira", "stand", "l", x=52, base=84, h=42)
p.raw(tent(66, 84, "45", 0.8))
p.char("teo", "stand", "l", x=79, base=84, h=38)
say(p, "pia", "Fold it twice. Tape it closed.")

p = pg.panel(3).alt("The same launcher; Teo lies behind it again, face behind the holes, his own straw now in hole 5, seen from "
                    "the side. " + INES_ALT + " Mira stands further back, writing. Down the lane, the middle 45 marker "
                    "still stands on the paving. The lane is empty of people.")
yard(p, ground=40.0, windows=False)
A = launch_scene(p, "teo", "cad-launch-5-rocket.svg", front_x=56, others=[(6, "write", "r", 38, "mira")],
                 markers=[(78, "45")], circles=False)
p.caption("Three tries in each hole.", x=32, y=2.5, w=54)
say(p, "teo", "Lane clear?", x=66, y=18, w=36)
sa(p, "ines", "Clear!", "r", 18, dy=6)

p = pg.panel(4).alt("A paper rocket lies on the low shed roof beside the near end of the lane. Signora Ines stands at the foot "
                    "of the shed, one hand raised, palm out; the children stand on the ground beside her, looking up. Nobody "
                    "touches the shed. Pia holds a fresh paper strip and the former.")
yard(p, ground=58.0, windows=True, shed=(30, 40, 30))
p.raw(rocket(48, 26.5, ang=-4, s=1.0))
p.char("ines", "ask", "l", x=82, base=82, h=56)
p.char("mira", "surprised", "l", x=104, base=84, h=40)
p.char("teo", "think", "l", x=120, base=84, h=40)
p.char("pia", "build", "l", x=164, base=84, h=40)
img_at(p, "cad-former.svg", 158, 79, h=16)
p.raw(f'<rect x="147.5" y="65" width="10" height="10" fill="{PAPER_C}" stroke="{INK}" stroke-width="0.4"/>')
p.caption("A rocket from hole 80 lands on the shed roof.", x=2.5, y=2.5, w=26)
say(p, "ines", "Leave it. We never climb.")
say(p, "pia", "I'll roll a new one.", avoid=[(160, 0, 182, 84), (126, 40, 136, 60)])
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = five("Comic, part 2 (panels 18 to 22)", 18, 12)
PAGE[0] = "p5"
p = pg.panel(0).alt("The lane seen from behind the launch line: three middle marker tents on the paving, 80 by the near circle, "
                    "5 short of the middle circle, 45 farthest, at the far circle. Mira and Teo stand behind the launch "
                    "line, looking; Signora Ines beside them.")
yard(p, ground=36.0, windows=False)
p.raw(tape_over(35, 72, 82) + chalk(49, 76, 6, 2) + chalk(64, 76, 6, 2) + chalk(80, 76, 6, 2))
p.raw(tent(47, 77, "80", 0.8) + tent(59, 77, "5", 0.8) + tent(80, 77, "45", 0.8))
p.char("ines", "stand", "r", x=6, base=82, h=46)
p.char("teo", "stand", "r", x=18, base=84, h=38)
p.char("mira", "point", "r", x=30, base=86, h=38)
say(p, "mira", "Hole 45's marker is the farthest!", avoid=[(34, 56, 89, 84)])

p = pg.panel(1).alt("Mira's rubber hovers over hole 5 in her Logbook. Signora Ines stands beside her. Mira stops, smiles, and "
                    "writes it on the Best Wrong Guesses page instead.")
yard(p, ground=40.0, windows=False)
p.char("ines", "ask", "r", x=14, base=82, h=54)
p.char("mira", "worry", "l", x=44, base=84, h=46)
p.raw(logbook(54.5, 60, 32, 15, rows=[("hole 5", 0.7, 8.5, INK)], rot=-3, size=4.55))
p.caption("Mira writes it under Best Wrong Guesses.", x=48, y=2.5, w=38)
say(p, "ines", "What did it teach you?")
say(p, "mira", "I guessed hole 5. I keep it!", x=70, y=40, w=32)

p = pg.panel(2).alt("Teo draws three arcs in the air with his finger: a low one, a steep one, a middle one. Pia nods; Coil on "
                    "the flowerpot, antennae in an exclamation mark.")
pot = yard(p, ground=52.0, windows=False, bench=(68, 18))
p.char("teo", "point", "r", x=16, base=84, h=46)
p.raw(f'<path d="M38,65 Q45,60 51,67" fill="none" stroke="{SKY}" stroke-width="0.9" stroke-dasharray="1.4 1"/>'
      f'<path d="M38,65 Q43,27 47,67" fill="none" stroke="{CORAL}" stroke-width="0.9" stroke-dasharray="1.4 1"/>'
      f'<path d="M38,65 Q52,34 66,67" fill="none" stroke="{LEAF}" stroke-width="1.4" stroke-dasharray="1.4 1"/>')
p.char("pia", "cheer", "l", x=77, base=86, h=32)
p.coil("surprised", x=pot[0], base=pot[1] + 0.5, h=7, face="l")
say(p, "teo", "Hole 45 sends it up and forward.", x=42, y=11, w=40)
say(p, "teo", "It stays up and keeps going.", x=54, y=30, w=32)

p = pg.panel(3).alt("Saturday. Signora Rosa stands behind the launch line, cheering. Teo lies behind the launcher, face "
                    "behind the holes, his own straw in hole 45. " + INES_ALT + " The lane is empty. A rocket with a blunt taped "
                    "nose lies inside the far circle.")
yard(p, ground=40.0, windows=False)
A = launch_scene(p, "teo", "cad-launch-45.svg", front_x=58, circles=False, sc=0.36, others=[(10, "cheer", "r", 42, "rosa")],
                 ines_dx=-15, ines_h=52)
p.raw(chalk(78, 72, 8, 2.4) + rocket(78, 71.5, ang=0, s=0.55))
p.caption("Saturday: Teo names hole 45. His rocket lands in the far circle!", x=46, y=2.5, w=40)
say(p, "rosa", "Bravo, Teo!")

p = pg.panel(4).alt("Packing up: Pia puts the launcher and the former in the pot; Mira holds her Logbook. On the bench, a toy "
                    "windmill stuck in Signora Rosa's flowerpot spins in the breeze, slows and stops. Coil beside it, antennae "
                    "with three dots. Teo points at it. Nobody stands on the bench.")
pot = yard(p, ground=58.0, windows=True, bench=(100, 34))
p.raw(windmill(pot[0], pot[1] - 14, 7.0, turning=True))
p.coil("wait", x=pot[0] + 12, base=pot[1] + 7.5, h=7, face="l")
p.char("pia", "build", "r", x=30, base=84, h=46)
img_at(p, "cad-launcher-back.svg", 48, 77, h=17)
p.raw(f'<path d="M42,70 L54,70 L52.5,83 L43.5,83 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>')
p.char("mira", "write", "r", x=68, base=84, h=46)
p.char("teo", "point", "r", x=90, base=84, h=46)
say(p, "teo", "A windmill! How could it spin longer?", avoid=[(94, 20, 182, 84)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    PAGE[0] = "cover"
    pg = ComicPage("Cover", h=120, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Spindle Street courtyard on a dry, bright day. Three chalk circles on the paving, near, middle and far, "
                        "in a row down an empty lane. At the near end a tape launch line; the printed launcher stands on it, seen "
                        "from the side, its holes empty. Teo holds up his own bendy straw with a name tape; Pia holds up a paper rocket "
                        "with tape fins. Mira, Teo and Pia stand behind the launch line, behind the launcher, not in the lane; "
                        "Signora Ines stands beside them. Coil sits on the flowerpot on the bench beside the lane. No rocket flies; "
                        "no flight path, no rocket in any circle, no markers.")
    pot = yard(p, ground=62.0, door=(150, 22), bench=(120, 26))
    p.raw(chalk(127, 106, 9, 2.8) + chalk(148, 106, 9, 2.8) + chalk(170, 106, 9, 2.8))
    p.char("ines", "stand", "r", x=14, base=112, h=74)
    p.char("mira", "stand", "r", x=35, base=116, h=54)
    p.char("teo", "talk", "r", x=56, base=118, h=54)
    p.raw(straw_held(65.5, 96, -80, 0.8, "T", bend=True) + grip(65.5, 91, "teo", 1.9))
    p.char("pia", "talk", "l", x=88, base=116, h=48)
    p.raw(rocket(79.4, 84, ang=-92, s=0.85) + grip(79.6, 90.8, "pia", 1.8))
    p.raw(tape_over(111, 102, 112))
    launcher_at(p, "cad-launch-none.svg", 114, 108, 0.42)
    p.coil("idle", x=pot[0], base=pot[1] + 0.5, h=9, face="l")
    pg.save(F("cover.svg"))


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "35 min (6–8), 48 min (9–12)", 108, 1),
             (["icon-print-hours"], "print about 1.6 h, 53 g (model estimate)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 108, 9),
             (["arc-1"], "outdoors, or a large hall; a dry day, little wind; each child brings their own bendy straw", 3, 17),
             (["arc-2"], "builds on: a push can travel through water", 3, 25)]
    pg = ComicPage("Facts", h=33, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ map mark + worked example
def three_paths(x, y, s=1.0, ring=True, col=INK):
    """one little launcher with three paths (low, steep, middle); the middle one circled (after the result)"""
    o = [f'<rect x="{x - 2 * s:.2f}" y="{y - 1 * s:.2f}" width="{4 * s:.2f}" height="{1 * s:.2f}" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>',
         f'<path d="M{x:.2f},{y - 1 * s:.2f} Q{x + 5 * s:.2f},{y - 3 * s:.2f} {x + 9 * s:.2f},{y:.2f}" fill="none" stroke="{SKY}" stroke-width="0.6" stroke-dasharray="1 0.7"/>',
         f'<path d="M{x:.2f},{y - 1 * s:.2f} Q{x + 3 * s:.2f},{y - 18 * s:.2f} {x + 6 * s:.2f},{y:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6" stroke-dasharray="1 0.7"/>',
         f'<path d="M{x:.2f},{y - 1 * s:.2f} Q{x + 10 * s:.2f},{y - 14 * s:.2f} {x + 20 * s:.2f},{y:.2f}" fill="none" stroke="{LEAF}" stroke-width="0.9" stroke-dasharray="1 0.7"/>']
    if ring:
        o.append(f'<ellipse cx="{x + 10 * s:.2f}" cy="{y - 7 * s:.2f}" rx="{5 * s:.2f}" ry="{3.2 * s:.2f}" fill="none" stroke="{PLUM}" stroke-width="0.6"/>')
    return "".join(o)


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=30, w=44, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the Hum Room wall: Mira holds her pencil at circle 19, "
                                                        "where one launcher is drawn with three paths, the middle one circled; the "
                                                        "dotted trail to circle 20 is half coloured. Coil, last as always, on the trail.")
    p.raw(f'<path d="M24,13 Q32,8 38,15" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>'
          f'<path d="M24,13 Q28,10 31,10" fill="none" stroke="{CORAL}" stroke-width="1.3" stroke-dasharray="1 1.2"/>')
    p.raw(f'<circle cx="22" cy="15" r="8" fill="#fff1c2" stroke="{INK}" stroke-width="0.6"/>'
          f'<circle cx="38" cy="18" r="5" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>')
    p.raw(three_paths(17, 19, 0.5))
    p.coil("trail", x=33, base=12, h=4)
    p.char("mira", "point", "r", x=7, base=34, h=26)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 32.0, 28.0
    body = (f'<circle cx="16" cy="15" r="10.5" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + three_paths(9.5, 20, 0.62) + T(3.6, 5.0, "19", size=TXT)
            + f'<path d="M27,13 Q30,9 30.4,17" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1.2 1"/>'
            + T(28.6, 26.0, "20", size=TXT))
    t = ("Worked example for circle 19: a dashed circle with one launcher and three paths, low, steep and middle; the middle, "
         "farthest one is circled. The trail to circle 20 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    arc = lambda x0, y0, cx, cy, x1, y1, c=SKY: f'<path d="M{x0},{y0} Q{cx},{cy} {x1},{y1}" fill="none" stroke="{c}" stroke-width="0.6" stroke-dasharray="1.2 1"/>'
    ball = (f'<path d="M0,27 H40" stroke="{MIST}"/>' + arc(10, 12, 22, -6, 36, 25)
            + f'<circle cx="3.6" cy="13.6" r="2" fill="{SKIN}"/><path d="M3.6,15.6 L3.6,21.6 M3.6,21.6 L2,26.8 M3.6,21.6 L5.4,26.8 M3.6,17.4 L8,14.6 M3.6,17.4 L1.4,20" stroke-width="1"/><circle cx="9" cy="13.4" r="1.7" fill="{CORAL}"/><circle cx="36" cy="25" r="1.6" fill="#ffffff" stroke-dasharray="0.8 0.6"/>')
    tile("life-ball.svg", ball, "A child throws a ball up and forward: along a curved path it lands far away.")
    jump = (f'<rect x="24" y="24" width="16" height="3" fill="{CARD}" stroke="none"/><path d="M0,27 H40" stroke="{MIST}"/>' + arc(6, 24, 18, 4, 32, 24, LEAF)
            + f'<circle cx="18" cy="9" r="2.2" fill="{SKIN}"/><path d="M18,11 L17,16 M17,16 L13,19 M17,16 L21,18 M18,12 L14,10 M18,12 L22,11" stroke-width="1"/>')
    tile("life-jump.svg", jump, "A long jumper leaps up and forward over the sand pit.")
    spr = (f'<rect x="0" y="22" width="40" height="8" fill="#9fcf8f" stroke="none"/><rect x="5" y="19" width="4" height="4" fill="{SUN}"/>'
           + arc(7, 19, 14, 4, 22, 22) + arc(7, 19, 20, 2, 34, 22) + arc(7, 19, 10, 10, 14, 22))
    tile("life-sprinkler.svg", spr, "A garden sprinkler throws water up and forward; the water lands far across the lawn.")
    plane = (f'<path d="M0,27 H40" stroke="{MIST}"/>' + arc(4, 20, 18, 8, 34, 16)
             + f'<path d="M24,10 L36,13 L24,15 L27,13 Z" fill="#ffffff"/><path d="M27,13 L36,13" stroke-width="0.4"/>')
    tile("life-plane.svg", plane, "A paper plane gliding forward and a little up across an empty lawn.")


# ================================================================ page 14: spot the differences (activity S)
def activity():
    """PAGE12_ROTATION row 19 (S): two pictures of the same launch at the courtyard launch line, line art to colour.
    Both keep every launch rule: the lane empty, the launching child lying behind the launcher with their own straw,
    Signora Ines right beside them behind the line. 8 differences (answer key in the alt text)."""
    PAGE[0] = "activity"
    H = 88.0
    pg = ColourPage("Spot the differences", h=H, rows=1, cols=2, first=0)
    for k, (who, name, num, mx, log, coil, wind) in enumerate(
            [("teo", "cad-launch-45-rocket.svg", "45", 76, True, "question", False),
             ("pia", "cad-launch-80-rocket.svg", "80", 66, False, "surprised", True)]):
        p = pg.panel(k)
        pot = yard(p, ground=42.0, windows=False, bench=(56, 26))
        p.raw(windmill(pot[0], pot[1] - 10, 5.0, turning=wind))
        p.coil(coil, x=pot[0] + 9, base=pot[1] + 6.5, h=5, face="l")
        p.char("mira", "write" if log else "stand", "r", x=9, base=58, h=34)
        A = launch_scene(p, who, name, ground=66.0, front_x=52, sc=0.30, circles=False, markers=[(mx, num)], r=4.6,
                         ines_dx=-11, ines_h=56, art="#ffffff")
        lx, ly = A["mouth"]
        p.raw(f'<rect x="{lx - 2.4:.2f}" y="{ly + 1.0:.2f}" width="4.8" height="5.2" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
              + T(lx, ly + 5.3, "T" if who == "teo" else "P", size=TXT))
    pg.panels[0].alt("Line art to colour, left picture: Teo lies behind the launcher, his own straw with his T name tape in hole 45; "
                     "Signora Ines stands right beside him behind the launch line; Mira writes in her open Logbook; a marker "
                     "marked 45 stands far down the empty lane; Coil's antennae make a question mark; the windmill in the "
                     "flowerpot stands still.")
    pg.panels[1].alt("Right picture: Pia lies behind the launcher, her own straw with her P name tape in hole 80 (her left ear with "
                     "the hearing aid is on the far side); Signora Ines stands right beside her; Mira stands with her Logbook "
                     "closed; a marker marked 80 stands near the launcher; Coil's antennae make an exclamation mark; the windmill "
                     "turns. The 8 differences: the hole (45 or 80), the marker's number, the marker's place, the child "
                     "at the launcher, the name tape's letter, Mira's Logbook, Coil's antennae, the windmill.")
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"rosa": "neighbour on the ground floor"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="DY-1")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
