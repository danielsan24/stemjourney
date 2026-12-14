#!/usr/bin/env python3
"""Build design/style/assets.svg (the StemJourney symbol library) and the contact sheet.

Run:  .venv/bin/python design/style/build_assets.py
Outputs (next to this script):
  assets.svg          - one <symbol> per asset id (see ILLUSTRATOR_BRIEF.md)
  contact_sheet.svg   - every symbol inlined into a labelled grid (local #id refs)
  contact_sheet_grey.html - greyscale wrapper of the contact sheet
All drawings are original. Palette = STORY_BIBLE §7; skin tones and Coil's body are
named tokens declared in the <defs> comment of assets.svg.
"""
import math
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- palette (bible §7) ----
INK, SKY, LEAF, SUN = "#1f2328", "#2f6fb0", "#2e8b57", "#e0a100"
CORAL, PLUM, MIST, PAPER = "#d4553a", "#7a4fa3", "#59636e", "#ffffff"
# ---- extra named tokens (skin tones allowed by the brief; Coil's pale grey-green body) ----
SKIN_MIRA = "#b07a52"   # skin-mira: medium warm brown
SKIN_TEO = "#6f4a33"     # skin-teo: deep brown
SKIN_PIA = "#f3d2b3"     # skin-pia: light peach
SKIN_INES = "#dcae8a"    # skin-ines: light-medium olive
COIL_BODY = "#d5e8de"    # coil-body = Leaf at 22% over Paper (pale grey-green, bible §3 Coil trait 2)

OW, DW = 2.2, 1.2  # outline / detail line weights
# Facing (comic template, 2026-10-27): GAZE -1 = the character looks/turns to the viewer's LEFT, +1 = to the RIGHT,
# 0 = front. Face features shift by GD and gesturing arms swap sides; the body is NEVER mirrored, so every fixed trait
# keeps its side (Pia's coral hearing aid stays on her LEFT ear = the viewer's right in every view).
GAZE = 0
GD = 5.0
SKIN_ROSA = "#c9906a"    # skin-rosa: light-medium tan (Signora Rosa, the neighbour)
HAIR_SILVER = "#e3e6ea"  # silver hair tint (Signora Rosa)


def side():
    return -1 if GAZE < 0 else 1


def n(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def P(d, fill="none", stroke=INK, sw=OW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ' stroke="none"'
    return f'<path d="{d}" fill="{fill}"{st}{extra}/>'


def tint(d, color, op, sw=OW):
    """Flat light tint of a named colour: Paper underlay + colour at reduced opacity, Ink outline."""
    return P(d, PAPER, None, 0) + P(d, color, None, 0, f' fill-opacity="{op}"') + P(d, "none", INK, sw)


def C(cx, cy, r, fill=PAPER, stroke=INK, sw=OW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ' stroke="none"'
    return f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{fill}"{st}{extra}/>'


def E(cx, cy, rx, ry, fill=PAPER, stroke=INK, sw=OW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ' stroke="none"'
    return f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}" fill="{fill}"{st}{extra}/>'


def R(x, y, w, h, rx=0, fill=PAPER, stroke=INK, sw=OW, extra=""):
    st = f' stroke="{stroke}" stroke-width="{n(sw)}"' if stroke else ' stroke="none"'
    return (f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(rx)}" '
            f'fill="{fill}"{st}{extra}/>')


def L(x1, y1, x2, y2, stroke=INK, sw=DW, extra=""):
    return (f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{stroke}" '
            f'stroke-width="{n(sw)}"{extra}/>')


def LA(markup):
    """Line-art-only detail: hidden in the full-colour symbol, shown by tools/comic.py lineart() (colouring pages).
    Use it for a fixed trait whose colour fill or thick colour stroke would vanish as line art (Mira's stripes)."""
    return re.sub(r"<(path|circle|ellipse|rect|line)\b", r'<\1 visibility="hidden" data-lineart="show"', markup)


def G(content, tf=None):
    t = f' transform="{tf}"' if tf else ""
    return f"<g{t}>{''.join(content) if isinstance(content, list) else content}</g>"


def curve(pts):
    (ax, ay) = pts[0]
    if len(pts) == 2:
        (bx, by) = pts[1]
        return f"M{n(ax)},{n(ay)} L{n(bx)},{n(by)}"
    (ex, ey), (cx, cy) = pts[1], pts[2]
    qx, qy = 2 * ex - (ax + cx) / 2, 2 * ey - (ay + cy) / 2
    return f"M{n(ax)},{n(ay)} Q{n(qx)},{n(qy)} {n(cx)},{n(cy)}"


def stripe_ticks(pts, w, step):
    """Line art for a dashed (striped) sleeve: an Ink tick across the tube at every dash edge."""
    (ax, ay) = pts[0]
    if len(pts) == 2:
        qx, qy, (cx, cy) = (ax + pts[1][0]) / 2, (ay + pts[1][1]) / 2, pts[1]
    else:
        (ex, ey), (cx, cy) = pts[1], pts[2]
        qx, qy = 2 * ex - (ax + cx) / 2, 2 * ey - (ay + cy) / 2
    bez = lambda t: ((1 - t) ** 2 * ax + 2 * (1 - t) * t * qx + t * t * cx, (1 - t) ** 2 * ay + 2 * (1 - t) * t * qy + t * t * cy)
    smp = [bez(i / 400) for i in range(401)]
    o, acc, nxt = [], 0.0, step
    for (x0, y0), (x1, y1) in zip(smp, smp[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        acc += seg
        if acc >= nxt and seg:
            nxt += step
            ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
            hw = w / 2
            o.append(L(x1 - uy * hw, y1 + ux * hw, x1 + uy * hw, y1 - ux * hw, INK, 0.9))
    return "".join(o)


def limb(pts, w, color, dash=None, dash_color=None):
    """Outlined tube: Ink stroke w+2*OW under a colour stroke w."""
    d = curve(pts)
    s = P(d, "none", INK, w + 2 * OW) + P(d, "none", color, w)
    if dash:
        s += P(d, "none", dash_color, w, f' stroke-dasharray="{dash}" stroke-linecap="butt"')
    return s


def ik(s, h, u, prefer):
    """Elbow for a two-bone arm (both bones length u) from shoulder s to hand h."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    dist = math.hypot(dx, dy) or 1
    mx, my = (s[0] + h[0]) / 2, (s[1] + h[1]) / 2
    if dist >= 2 * u:
        return (mx, my)
    k = math.sqrt(u * u - (dist / 2) ** 2)
    nx, ny = -dy / dist, dx / dist
    c1, c2 = (mx + nx * k, my + ny * k), (mx - nx * k, my - ny * k)
    return max([c1, c2], key=prefer)


def shadow(cx=100, cy=190, rx=36, ry=5):
    return E(cx, cy, rx, ry, MIST, None, 0, ' opacity="0.22"')


def qmark(x, y, s=1.0, color=PLUM):
    """A '?' drawn as shape (not text). (x,y) = top-left-ish anchor."""
    d = (f"M{n(x)},{n(y+6*s)} C{n(x)},{n(y-2*s)} {n(x+14*s)},{n(y-2*s)} {n(x+14*s)},{n(y+6*s)} "
         f"C{n(x+14*s)},{n(y+12*s)} {n(x+7*s)},{n(y+12*s)} {n(x+7*s)},{n(y+19*s)}")
    return (P(d, "none", INK, 6.4 * s + 2 * OW) + P(d, "none", color, 6.4 * s)
            + C(x + 7 * s, y + 28 * s, 3.6 * s + OW / 2, color, INK, OW))


# ------------------------------------------------------------------ faces
def face(cx, hy, r, mood, skin):
    cx = cx + GAZE * GD
    out = []
    ex, ey = r * 0.36, hy + r * 0.06
    my = hy + r * 0.48
    # blush
    for sx in (-1, 1):
        out.append(E(cx + sx * r * 0.58, my - 4, 4.2, 2.6, CORAL, None, 0, ' opacity="0.35"'))
    # eyes
    for sx in (-1, 1):
        x = cx + sx * ex
        if mood == "cheer":
            out.append(P(f"M{n(x-4)},{n(ey+1.5)} Q{n(x)},{n(ey-5)} {n(x+4)},{n(ey+1.5)}", "none", INK, 2.4))
        elif mood == "O":
            out.append(E(x, ey, 3.4, 4.4, INK, None))
            out.append(C(x + 1.1, ey - 1.6, 1.2, PAPER, None))
        else:
            out.append(E(x, ey, 2.8, 3.6, INK, None))
            out.append(C(x + 1, ey - 1.3, 1.0, PAPER, None))
    # brows
    by = ey - r * 0.3
    if mood == "O":
        for sx in (-1, 1):
            x = cx + sx * ex
            out.append(P(f"M{n(x-4)},{n(by-2)} Q{n(x)},{n(by-6)} {n(x+4)},{n(by-2)}", "none", INK, 1.8))
    elif mood == "hmm":
        out.append(P(f"M{n(cx-ex-4)},{n(by+1)} L{n(cx-ex+4)},{n(by)}", "none", INK, 1.8))
        out.append(P(f"M{n(cx+ex-4)},{n(by-2)} Q{n(cx+ex)},{n(by-5)} {n(cx+ex+4)},{n(by-2)}", "none", INK, 1.8))
    elif mood == "focus":
        out.append(P(f"M{n(cx-ex-4)},{n(by)} L{n(cx-ex+4)},{n(by+1.5)}", "none", INK, 1.8))
        out.append(P(f"M{n(cx+ex-4)},{n(by+1.5)} L{n(cx+ex+4)},{n(by)}", "none", INK, 1.8))
    # mouth
    if mood == "smile":
        out.append(P(f"M{n(cx-6)},{n(my)} Q{n(cx)},{n(my+5.5)} {n(cx+6)},{n(my)}", "none", INK, 2.0))
    elif mood == "open":
        out.append(P(f"M{n(cx-6.5)},{n(my-1)} Q{n(cx)},{n(my+10)} {n(cx+6.5)},{n(my-1)} Z", INK, INK, 1.6))
        out.append(E(cx, my + 3.8, 3, 1.6, CORAL, None))
    elif mood == "cheer":
        out.append(P(f"M{n(cx-8.5)},{n(my-2)} Q{n(cx)},{n(my+13)} {n(cx+8.5)},{n(my-2)} Z", INK, INK, 1.6))
        out.append(E(cx, my + 5, 4, 2.2, CORAL, None))
    elif mood == "O":
        out.append(E(cx, my + 2.5, 4.2, 5.6, INK, None))
        out.append(E(cx, my + 5, 2.5, 1.6, CORAL, None))
    elif mood == "hmm":
        out.append(P(f"M{n(cx-3)},{n(my+2)} Q{n(cx+2)},{n(my-0.5)} {n(cx+6)},{n(my+1.5)}", "none", INK, 2.0))
    elif mood == "focus":
        out.append(P(f"M{n(cx-5)},{n(my+1)} Q{n(cx)},{n(my+3.5)} {n(cx+5)},{n(my+1)}", "none", INK, 2.0))
        out.append(P(f"M{n(cx+2.5)},{n(my+2)} q2,4 4.5,0.5", CORAL, INK, 1.2))
    elif mood == "grin":
        out.append(P(f"M{n(cx-8)},{n(my-1)} Q{n(cx)},{n(my+9)} {n(cx+8)},{n(my-1)} Z", PAPER, INK, 1.8))
    return "".join(out)


MOODS = {"stand": "smile", "point": "open", "think": "hmm", "write": "focus",
         "cheer": "cheer", "surprised": "O", "build": "grin", "talk": "open", "look": "focus", "worry": "hmm"}


def hand(x, y, skin, r=5.8):
    return C(x, y, r, skin, INK, OW)


def point_hand(x, y, skin, dx, dy, r=5.6):
    fx, fy = x + dx * 9, y + dy * 9
    return limb([(x, y), (fx, fy)], 3.6, skin) + hand(x, y, skin, r)


def arm_targets(pose, sl, sr, Lr, chin, cx):
    """Return (hand_left, prefer_left, hand_right, prefer_right) (viewer's left/right).
    Gesturing poses (point, talk, look) use the arm on the GAZE side; nothing is mirrored."""
    out_l = lambda p: -p[0]
    out_r = lambda p: p[0]
    down = lambda p: p[1]
    rest_l = ((sl[0] - 7, sl[1] + Lr - 1), out_l)
    rest_r = ((sr[0] + 7, sr[1] + Lr - 1), out_r)
    sd = side()
    if pose == "stand":
        return (*rest_l, *rest_r)
    if pose == "point":
        if sd > 0:
            return (*rest_l, (sr[0] + Lr - 1, sr[1] - 3), down)
        return ((sl[0] - Lr + 1, sl[1] - 3), down, *rest_r)
    if pose == "talk":     # open hand raised to the side, about shoulder height
        if sd > 0:
            return (*rest_l, (sr[0] + 17, sr[1] - 9), down)
        return ((sl[0] - 17, sl[1] - 9), down, *rest_r)
    if pose == "look":     # the hand lifts the Looker to the eye on the gaze side
        if sd > 0:
            return (*rest_l, (cx + 17, chin[1] + 4), down)
        return ((cx - 17, chin[1] + 4), down, *rest_r)
    if pose == "think":
        return (chin[0] - 5, chin[1] + 3), down, (sr[0] + 7, sr[1] + Lr - 1), out_r
    if pose in ("write", "worry"):
        return (cx - 13, sl[1] + 26), down, (cx + 12, sr[1] + 22), down
    if pose == "cheer":
        return (sl[0] - 16, sl[1] - Lr + 6), out_l, (sr[0] + 16, sr[1] - Lr + 6), out_r
    if pose == "surprised":
        return (sl[0] - Lr + 6, sl[1] + 6), down, (sr[0] + Lr - 6, sr[1] + 6), down
    if pose == "build":
        return (cx - 11, sl[1] + 20), down, (cx + 11, sr[1] + 20), down
    raise ValueError(pose)


def arm_paths(pose, sl, sr, Lr, chin, cx):
    hl, pl, hr, pr = arm_targets(pose, sl, sr, Lr, chin, cx)
    el = ik(sl, hl, Lr / 2, pl)
    er = ik(sr, hr, Lr / 2, pr)
    return [sl, el, hl], [sr, er, hr]


# ------------------------------------------------------------------ props held in hands
def logbook_closed(x, y, rot=0, s=1.0):
    w, h = 17 * s, 23 * s
    return G([R(-w / 2, -h / 2, w, h, 2, SUN, INK, OW),
              L(-w / 2 + 3.2 * s, -h / 2, -w / 2 + 3.2 * s, h / 2, INK, DW),
              R(-w / 2 + 6 * s, -h / 2 + 4 * s, w - 9 * s, 5 * s, 1, PAPER, INK, DW),
              L(w / 2 - 2.5 * s, -h / 2 + 2, w / 2 - 2.5 * s, h / 2 - 2, INK, DW)],
             f"translate({n(x)},{n(y)}) rotate({n(rot)})")


def logbook_open(x, y, rot=0):
    parts = [P("M-24,-12 L0,-9 L24,-12 L24,10 L0,13 L-24,10 Z", SUN, INK, OW),
             P("M-21,-11 L0,-8 L21,-11 L21,8 L0,11 L-21,8 Z", PAPER, INK, DW),
             L(0, -8, 0, 11, INK, DW)]
    for i in range(3):
        yy = -4 + i * 5
        parts.append(L(-17, yy, -4, yy + 1, MIST, DW))
    parts.append(P("M5,-1 l3,4 l3,-3 l3,4 l3,-3", "none", PLUM, DW))  # a tiny chart
    return G(parts, f"translate({n(x)},{n(y)}) rotate({n(rot)})")


def pencil(x1, y1, x2, y2, color=SUN):
    a = math.atan2(y2 - y1, x2 - x1)
    tx, ty = x2 + math.cos(a) * 5, y2 + math.sin(a) * 5
    tip = P(f"M{n(x2 + math.sin(a)*2.4)},{n(y2 - math.cos(a)*2.4)} L{n(tx)},{n(ty)} "
            f"L{n(x2 - math.sin(a)*2.4)},{n(y2 + math.cos(a)*2.4)} Z", SKIN_PIA, INK, DW)
    return limb([(x1, y1), (x2, y2)], 3.4, color) + tip


def gear_path(cx, cy, ro, ri, teeth, rh=0):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        r = ro if (i % 4) in (1, 2) else ri
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = "M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z"
    return d


# ------------------------------------------------------------------ Mira
def mira(pose):
    cx, hy, r = 100, 60, 27
    skin = SKIN_MIRA
    sl, sr = (83, 101), (117, 101)
    Lr = 40
    chin = (cx, hy + r - 1)
    mood = MOODS[pose]
    o = []
    # back hair: long, straight, to the shoulders
    o.append(P("M70,58 C68,24 132,24 130,58 L134,104 Q126,110 117,104 L83,104 Q74,110 66,104 Z", INK, INK))
    # legs (Mist leggings) + shoes
    o.append(limb([(92, 146), (91, 183)], 10, MIST))
    o.append(limb([(108, 146), (109, 183)], 10, MIST))
    o.append(P("M80,190 Q80,181 90,181 Q97,181 97,190 Z", INK, INK))
    o.append(P("M103,190 Q103,181 110,181 Q120,181 120,190 Z", INK, INK))
    # neck
    o.append(R(94, 82, 12, 16, 3, skin, INK))
    # long striped top (tunic): trapezoid, stripes computed per row
    y0, y1 = 98, 152
    o.append(P(f"M82,{y0} Q100,92 118,{y0} L125,{y1} Q100,157 75,{y1} Z", PAPER, None, 0))
    for yy in range(y0 + 5, y1 + 1, 8):
        t = (yy - y0) / (y1 - y0)
        xl, xr = 82 - 7 * t + 0.8, 118 + 7 * t - 0.8
        bow = 4.5 if yy > y1 - 4 else 0
        o.append(P(f"M{n(xl)},{n(yy)} Q100,{n(yy + bow)} {n(xr)},{n(yy)}", "none", SKY, 4.2,
                   ' stroke-linecap="butt"'))
        # line art: the stripe's two edges, so the colouring page keeps Mira's stripes
        o.append(LA("".join(P(f"M{n(xl - 0.3 * e)},{n(yy + e)} Q100,{n(yy + bow + e)} {n(xr + 0.3 * e)},{n(yy + e)}",
                              "none", INK, 1.0) for e in (-2.1, 2.1))))
    o.append(P(f"M82,{y0} Q100,92 118,{y0} L125,{y1} Q100,157 75,{y1} Z", "none", INK))
    o.append(P("M93,96 Q100,103 107,96", "none", INK, DW))  # neckline
    # Logbook under the arm in build pose (behind the arm)
    if pose == "build":
        o.append(logbook_closed(sl[0] - 3, sl[1] + 22, 8))
    # head
    o.append(C(cx - r, hy + 3, 5, skin, INK))
    o.append(C(cx + r, hy + 3, 5, skin, INK))
    o.append(C(cx, hy, r, skin, INK))
    # fringe with a centre part
    o.append(P("M72,64 C66,28 134,28 128,64 Q122,46 102,40 Q100,39 98,40 Q78,46 72,64 Z", INK, INK))
    o.append(P("M100,32 Q100,36 100,40", "none", MIST, DW))
    o.append(face(cx, hy, r, mood, skin))
    # sky-blue round glasses
    ex, ey = r * 0.36, hy + r * 0.06
    gx = cx + GAZE * GD
    for sx in (-1, 1):
        o.append(C(gx + sx * ex, ey, 8, "none", SKY, 3.0))
    o.append(P(f"M{n(gx-ex+8)},{n(ey-1)} Q{n(gx)},{n(ey-4)} {n(gx+ex-8)},{n(ey-1)}", "none", SKY, 2.4))
    o.append(L(gx - ex - 8, ey - 1, cx - r + 1, ey - 3, SKY, 2.4))
    o.append(L(gx + ex + 8, ey - 1, cx + r - 1, ey - 3, SKY, 2.4))
    # arms: long striped sleeves
    al, ar = arm_paths(pose, sl, sr, Lr, chin, cx)
    for a in (al, ar):
        o.append(limb(a, 9.5, PAPER, "3.6 3.6", SKY))
        o.append(LA(stripe_ticks(a, 9.5, 3.6)))
    hl, hr = al[-1], ar[-1]
    # hand-held things
    if pose in ("stand", "point", "talk"):
        sd = side()
        book, free = (hl, hr) if (pose == "stand" or sd > 0) else (hr, hl)
        o.append(logbook_closed(book[0] - 1 if book is hl else book[0] + 1, book[1] + 5, 6 if book is hl else -6))
        o.append(hand(*book, skin))
        if pose == "point":
            o.append(point_hand(*free, skin, sd, 0))
        else:
            o.append(hand(*free, skin))
    elif pose == "worry":
        # about to rub out a guess: Logbook open, pencil turned round, coral rubber end on the page
        o.append(logbook_open(cx - 4, 132, -4))
        o.append(hand(*hl, skin))
        o.append(pencil(hr[0] - 5, hr[1] + 6, hr[0] + 4, hr[1] - 9, PLUM))
        o.append(R(hr[0] - 8.5, hr[1] + 5, 6, 5, 1.5, CORAL, INK, DW))
        o.append(hand(*hr, skin))
    elif pose == "think":
        o.append(logbook_closed(hr[0] + 1, hr[1] + 5, -6))
        o.append(hand(*hr, skin))
        o.append(hand(*hl, skin))
        o.append(qmark(128, 14, 1.0))
    elif pose == "write":
        o.append(logbook_open(cx - 4, 132, -4))
        o.append(hand(*hl, skin))
        o.append(pencil(hr[0] + 4, hr[1] - 9, hr[0] - 5, hr[1] + 6, PLUM))
        o.append(hand(*hr, skin))
    elif pose == "cheer":
        o.append(logbook_closed(hl[0], hl[1] - 9, -14))
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    elif pose == "surprised":
        o.append(logbook_closed(hr[0] + 3, hr[1] + 6, 24))
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    elif pose == "build":
        # holding a printed gear at chest height
        o.append(P(gear_path(cx, sl[1] + 14, 13, 10, 8), PLUM, INK))
        o.append(C(cx, sl[1] + 14, 4, PAPER, INK, DW + 0.4))
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    return wrap(pose, o)


# ------------------------------------------------------------------ Teo
def teo_hair_cloud():
    blobs = [(100, 48, 21), (79, 54, 17), (121, 54, 17), (66, 68, 14), (134, 68, 14),
             (88, 38, 14), (112, 38, 14), (100, 32, 12), (62, 83, 10), (138, 83, 10),
             (72, 46, 11), (128, 46, 11)]
    o = [C(x, y, r, INK, INK, OW * 2) for x, y, r in blobs]
    o += [C(x, y, r, INK, None) for x, y, r in blobs]
    # little curl highlights (detail lines)
    for x, y in [(84, 44), (104, 34), (122, 50), (70, 64), (130, 70), (96, 52), (112, 60), (66, 80)]:
        o.append(P(f"M{x-3},{y+1} q3,-5 6,0", "none", MIST, DW))
    return "".join(o)


def magnifier_on_string(x, y, swing=0):
    lx, ly = x + swing, y
    return (P(f"M93,112 Q{n(lx-2)},{n(ly-12)} {n(lx)},{n(ly-8)} M107,112 Q{n(lx+2)},{n(ly-12)} {n(lx)},{n(ly-8)}",
              "none", MIST, DW + 0.3)
            + limb([(lx + 5, ly + 5), (lx + 10, ly + 10)], 3.2, MIST)
            + C(lx, ly, 7.5, PAPER, INK, OW)
            + P(f"M{n(lx-4)},{n(ly-1)} Q{n(lx-3.5)},{n(ly-4)} {n(lx-0.5)},{n(ly-4.5)}", "none", SKY, 1.6))


def teo(pose):
    cx, hy, r = 100, 86, 26
    skin = SKIN_TEO
    sl, sr = (86, 121), (114, 121)
    Lr = 34
    chin = (cx, hy + r - 1)
    mood = MOODS[pose]
    o = []
    o.append(teo_hair_cloud())
    # legs + oversized coral boots
    o.append(limb([(93, 154), (93, 166)], 8.5, skin))
    o.append(limb([(107, 154), (107, 166)], 8.5, skin))
    for sx in (-1, 1):
        def X(v):
            return n(100 + sx * v)
        boot = (f"M{X(2)},161 L{X(17)},161 L{X(17)},178 Q{X(26)},180 {X(27)},186 L{X(27)},190 "
                f"L{X(2)},190 Z")
        o.append(P(boot, CORAL, INK))
        o.append(P(f"M{X(1.5)},166 L{X(17.5)},166", "none", INK, DW))
        o.append(P(f"M{X(3)},186 L{X(26)},186", "none", INK, DW))
    # shorts (Mist)
    o.append(P("M82,146 L118,146 L120,160 L102,160 L100,154 L98,160 L80,160 Z", MIST, INK))
    # neck + sweater (Plum)
    o.append(R(95, 106, 10, 12, 3, skin, INK))
    o.append(P("M86,118 Q100,112 114,118 L118,150 Q100,154 82,150 Z", PLUM, INK))
    o.append(P("M94,116 Q100,121 106,116", "none", INK, DW))
    for x in (90, 110):
        o.append(L(x, 144, x, 149, INK, DW))
    # head + ears
    o.append(C(cx - r, hy + 3, 5, skin, INK))
    o.append(C(cx + r, hy + 3, 5, skin, INK))
    o.append(C(cx, hy, r, skin, INK))
    # curly fringe
    o.append("".join(C(x, y, rr, INK, None) for x, y, rr in
                     [(80, 70, 8), (90, 64, 8.5), (101, 62, 8.5), (112, 64, 8.5), (121, 70, 8)]))
    o.append(P("M73,74 Q75,62 80,62 M127,74 Q125,62 120,62", "none", INK, OW))
    o.append(face(cx, hy + 2, r, mood, skin))
    # the Looker
    if pose not in ("build", "write", "look"):
        o.append(magnifier_on_string(100, 133))
    al, ar = arm_paths(pose, sl, sr, Lr, chin, cx)
    for a in (al, ar):
        o.append(limb(a, 8.5, skin))
        # short sleeve cap
        s, e = a[0], a[1]
        dx, dy = e[0] - s[0], e[1] - s[1]
        dd = math.hypot(dx, dy) or 1
        o.append(limb([s, (s[0] + dx / dd * 8, s[1] + dy / dd * 8)], 11, PLUM))
    if pose in ("build", "write"):
        # the Looker hangs in front of the folded forearms so it stays visible
        o.append(magnifier_on_string(100, 128))
    hl, hr = al[-1], ar[-1]
    if pose == "point":
        sd = side()
        rest, pt = (hl, hr) if sd > 0 else (hr, hl)
        o.append(hand(*rest, skin, 5.4))
        o.append(point_hand(*pt, skin, sd, 0, 5.2))
    elif pose == "look":
        # the Looker held up to the eye on the gaze side (the string still round his neck)
        sd = side()
        h = hr if sd > 0 else hl
        lx, ly = cx + GAZE * GD + sd * r * 0.36, hy + 2 + r * 0.06
        o.append(P(f"M95,117 Q{n(lx - sd * 4)},{n(ly + 18)} {n(h[0])},{n(h[1])}", "none", MIST, DW + 0.3))
        o.append(limb([(h[0], h[1]), (lx + sd * 4, ly + 7)], 3.2, MIST))
        o.append(C(lx, ly, 9.5, "none", INK, 3.6))
        o.append(C(lx, ly, 9.5, "none", PAPER, 1.4))
        o.append(P(f"M{n(lx-5)},{n(ly-2)} Q{n(lx-4)},{n(ly-6)} {n(lx)},{n(ly-6.5)}", "none", SKY, 1.6))
        o.append(hand(*hl, skin, 5.4))
        o.append(hand(*hr, skin, 5.4))
    elif pose == "think":
        o.append(hand(*hl, skin, 5.4))
        o.append(hand(*hr, skin, 5.4))
        o.append(qmark(150, 6, 0.95))
    elif pose == "write":
        # a sheet with a spiral drawing + a crayon
        o.append(G([R(-15, -11, 30, 22, 1.5, PAPER, INK, OW),
                    C(-3, 0, 6, SUN, INK, DW), P("M-3,0 m-2,0 a2,2 0 1,1 2,2", "none", INK, DW), P("M3,4 L10,4 L11,1", "none", MIST, DW),
                    L(-12, 8, 12, 8, MIST, DW)], f"translate({n(cx+1)},{n(sl[1]+33)}) rotate(-6)"))
        o.append(hand(*hl, skin, 5.4))
        o.append(pencil(hr[0] + 3, hr[1] - 6, hr[0] - 3, hr[1] + 8, CORAL))
        o.append(hand(*hr, skin, 5.4))
    elif pose == "build":
        # holding a small printed car
        y = sl[1] + 26
        o.append(P(f"M{cx-15},{y+4} L{cx-15},{y-3} Q{cx-12},{y-6} {cx-6},{y-6} L{cx-2},{y-12} L{cx+8},{y-12} "
                   f"L{cx+12},{y-6} Q{cx+16},{y-5} {cx+16},{y} L{cx+16},{y+4} Z", SKY, INK))
        o.append(C(cx - 8, y + 5, 4, INK, INK, DW))
        o.append(C(cx + 9, y + 5, 4, INK, INK, DW))
        o.append(hand(*hl, skin, 5.4))
        o.append(hand(*hr, skin, 5.4))
    else:
        o.append(hand(*hl, skin, 5.4))
        o.append(hand(*hr, skin, 5.4))
    return wrap(pose, o)


# ------------------------------------------------------------------ Pia
def pia(pose):
    cx, hy, r = 100, 66, 28
    skin = SKIN_PIA
    sl, sr = (84, 105), (116, 105)
    Lr = 38
    chin = (cx, hy + r - 1)
    mood = MOODS[pose]
    o = []
    # clip tuft (silhouette) + back bob
    o.append(P("M70,66 C66,30 134,30 130,66 L131,84 Q138,92 132,96 Q124,96 120,89 L80,89 "
               "Q76,96 68,96 Q62,92 69,84 Z", INK, INK))
    # legs (dungaree trousers) + sneakers
    o.append(limb([(92, 150), (91, 180)], 13, LEAF))
    o.append(limb([(108, 150), (109, 180)], 13, LEAF))
    o.append(P("M77,190 Q77,180 88,180 Q97,180 97,190 Z", PAPER, INK))
    o.append(P("M103,190 Q103,180 112,180 Q123,180 123,190 Z", PAPER, INK))
    o.append(L(78, 187, 96, 187, MIST, DW))
    o.append(L(104, 187, 122, 187, MIST, DW))
    # neck + T-shirt (Paper)
    o.append(R(94, 88, 12, 14, 3, skin, INK))
    o.append(P("M84,104 Q100,97 116,104 L120,132 L80,132 Z", SUN, INK))
    # dungarees: trousers top + bib + straps
    o.append(P("M79,128 L121,128 L124,158 L76,158 Z", LEAF, INK))
    o.append(P("M86,113 L114,113 L116,130 L84,130 Z", LEAF, INK))
    o.append(L(86, 115, 85, 104, INK, 6.6) + L(86, 115, 85, 104, LEAF, 4.2))
    o.append(L(114, 115, 115, 104, INK, 6.6) + L(114, 115, 115, 104, LEAF, 4.2))
    o.append(C(88, 116, 2.3, SUN, INK, DW))
    o.append(C(112, 116, 2.3, SUN, INK, DW))
    # too many pockets (detail lines)
    o.append(pencil(97, 124, 96, 112, SUN) if pose != "write" else "")
    o.append(P("M93,119 L107,119 L107,127 Q100,129 93,127 Z", LEAF, INK, DW))
    o.append(P("M81,133 Q86,140 93,135", "none", INK, DW))
    o.append(P("M119,133 Q114,140 107,135", "none", INK, DW))
    o.append(R(80, 145, 9, 9, 1.5, LEAF, INK, DW))
    o.append(R(111, 145, 9, 9, 1.5, LEAF, INK, DW))
    o.append(R(113, 141, 2.4, 6, 0.5, SUN, INK, 0.9))  # ruler end peeking from a pocket
    # head, ears, hearing aid (Pia's left ear = viewer's right)
    o.append(C(cx - r, hy + 4, 5, skin, INK))
    # style-test attempt 1: bigger bean so it reads at 25 mm
    aid = (f"M{cx+r-3},{hy-8} Q{cx+r+13},{hy-12} {cx+r+11},{hy+6} Q{cx+r+10},{hy+13} {cx+r+4},{hy+11} "
           f"Q{cx+r+6},{hy-1} {cx+r-3},{hy-1} Z")
    o.append(P(aid, CORAL, INK))
    o.append(C(cx + r, hy + 4, 5, skin, INK))
    # hearing-aid tube over the ear into the ear canal + the microphone dot: Ink details, so the aid still reads
    # as a hearing aid (not a second ear) on the colouring page, where its coral fill turns white
    o.append(P(f"M{cx+r+3},{hy-7} Q{cx+r+8},{hy-1} {cx+r+1},{hy+4}", "none", INK, 1.6))
    o.append(C(cx + r + 7, hy - 5, 1.7, INK, None))
    o.append(C(cx, hy, r, skin, INK))
    # fringe with leaf-green streak
    o.append(P("M71,70 C64,32 136,32 129,68 Q118,52 100,49 Q82,54 71,70 Z", INK, INK))
    # leaf-green streak: one tapered lock through the fringe
    o.append(P("M99,36 Q107,36 105,42 Q97,50 89,62 Q85,65 85,60 Q90,46 99,36 Z", LEAF, INK, DW + 0.4))
    # one big hair clip (Sun), sticking out of the silhouette on the right side
    o.append(G([R(-13, -5.5, 26, 11, 5.5, SUN, INK, OW), L(-7, 0, 7, 0, INK, DW)],
               f"translate(122,44) rotate(-38)"))
    o.append(face(cx, hy, r, mood, skin))
    al, ar = arm_paths(pose, sl, sr, Lr, chin, cx)
    for a in (al, ar):
        o.append(limb(a, 9, skin))
        s, e = a[0], a[1]
        dx, dy = e[0] - s[0], e[1] - s[1]
        dd = math.hypot(dx, dy) or 1
        o.append(limb([s, (s[0] + dx / dd * 6, s[1] + dy / dd * 6)], 10.5, SUN))
    hl, hr = al[-1], ar[-1]
    if pose == "point":
        sd = side()
        rest, pt = (hl, hr) if sd > 0 else (hr, hl)
        o.append(hand(*rest, skin))
        o.append(point_hand(*pt, skin, sd, 0))
    elif pose == "think":
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
        o.append(qmark(148, 8, 0.9))
    elif pose == "write":
        # sketching on a piece of card
        o.append(G([R(-16, -11, 32, 22, 2, "#ffffff", INK, OW),
                    R(-11, -5, 12, 9, 0, "none", SKY, 1.4), L(1, -5, 10, -9, SKY, 1.4),
                    L(1, 4, 10, 0, SKY, 1.4), L(10, -9, 10, 0, SKY, 1.4)],
                   f"translate({n(cx)},{n(sl[1]+30)}) rotate(5)"))
        o.append(hand(*hl, skin))
        o.append(pencil(hr[0] + 4, hr[1] - 8, hr[0] - 4, hr[1] + 7, SUN))
        o.append(hand(*hr, skin))
    elif pose == "build":
        # a printed part + a screwdriver
        y = sl[1] + 20
        o.append(P(f"M{cx-14},{y-8} L{cx-2},{y-8} L{cx-2},{y+8} L{cx-14},{y+8} Z", SKY, INK))
        o.append(C(cx - 8, y, 2.6, PAPER, INK, DW))
        o.append(limb([(cx + 3, y - 2), (cx + 18, y - 16)], 2.6, MIST))
        o.append(limb([(cx + 10, y + 6), (cx + 15, y + 1)], 6, SUN))
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    else:
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    # colouring page (line art): the hearing aid redrawn on top with a white halo, so it never merges with the hair
    # outline or hides behind a raised arm (judge R). Hidden in the full-colour symbol.
    o.append(LA(P(aid, PAPER, PAPER, 5.0) + P(aid, PAPER, INK, 2.2) + C(cx + r, hy + 4, 5, PAPER, INK)
                + P(f"M{cx+r+3},{hy-7} Q{cx+r+8},{hy-1} {cx+r+1},{hy+4}", "none", INK, 1.6)
                + C(cx + r + 7, hy - 5, 1.9, INK, None)))
    return wrap(pose, o)


def wrap(pose, o):
    body = "".join(o)
    if pose == "surprised":
        return shadow() + G(body, "rotate(-7 100 190)")
    if pose == "cheer":
        return shadow(rx=30) + G(body, "translate(0,-5)")
    return shadow() + body


# ------------------------------------------------------------------ Ines
def ines(pose):
    cx, hy, r = 100, 48, 22
    skin = SKIN_INES
    sl, sr = (80, 84), (120, 84)
    Lr = 46
    o = [shadow()]
    # pencil through the grey bun
    o.append(limb([(80, 12), (118, 26)], 3.4, SUN))
    o.append(C(118, 26, 1.6, INK, None))
    o.append(tint("M89,22 a11,11 0 1,0 22,0 a11,11 0 1,0 -22,0 Z", MIST, 0.38))
    o.append(P("M93,20 q7,-6 14,0 M95,26 q5,3 10,0", "none", MIST, DW))
    # legs (coverall) + work shoes
    o.append(limb([(91, 140), (90, 181)], 14, SKY))
    o.append(limb([(109, 140), (110, 181)], 14, SKY))
    o.append(P("M77,190 Q77,181 89,181 Q97,181 97,190 Z", INK, INK))
    o.append(P("M103,190 Q103,181 111,181 Q123,181 123,190 Z", INK, INK))
    # neck + coverall torso
    o.append(R(94, 66, 12, 16, 3, skin, INK))
    o.append(P("M80,82 Q100,74 120,82 L125,146 L75,146 Z", SKY, INK))
    o.append(P("M92,79 L100,94 L108,79 Z", PAPER, INK, DW))  # collar V
    o.append(L(100, 94, 100, 146, INK, DW))  # zip
    o.append(L(76, 120, 124, 120, INK, DW))  # waist seam
    o.append(R(105, 96, 11, 10, 1.5, SKY, INK, DW))  # chest pocket
    o.append(L(108, 92, 108, 98, SUN, 2.0))
    # reading glasses on a chain
    o.append(P("M91,78 Q88,96 94,104 M109,78 Q112,96 106,104", "none", MIST, DW))
    o.append(P("M88,104 a5,4 0 0,0 10,0 Z M102,104 a5,4 0 0,0 10,0 Z", PAPER, INK, 1.6))
    o.append(L(98, 104, 102, 104, INK, 1.6))
    # head
    o.append(C(cx - r, hy + 3, 4.5, skin, INK))
    o.append(C(cx + r, hy + 3, 4.5, skin, INK))
    o.append(C(cx, hy, r, skin, INK))
    o.append(tint("M79,52 C74,22 126,22 121,52 Q118,38 108,35 Q100,40 92,35 Q82,38 79,52 Z", MIST, 0.38))
    o.append(P("M86,38 q5,-4 10,-2 M104,36 q6,-1 10,3", "none", MIST, DW))
    # face: kind arcs, smile lines
    ey = hy + 2
    fx = cx + GAZE * GD * 0.8
    for sx in (-1, 1):
        x = fx + sx * 8
        o.append(P(f"M{x-3.5},{ey+0.5} Q{x},{ey-3.5} {x+3.5},{ey+0.5}", "none", INK, 2.2))
        o.append(P(f"M{x+sx*6},{ey-1} l{sx*3},-1 M{x+sx*6},{ey+2} l{sx*3},1", "none", MIST, DW))
        o.append(E(fx + sx * 13, hy + 9, 3.5, 2.2, CORAL, None, 0, ' opacity="0.3"'))
    if pose == "talk":
        o.append(P(f"M{fx-5.5},{hy+10} Q{fx},{hy+19} {fx+5.5},{hy+10} Z", INK, INK, 1.4))
    else:
        o.append(P(f"M{fx-6},{hy+11} Q{fx},{hy+16} {fx+6},{hy+11}", "none", INK, 2.0))
    if pose == "ask":
        o.append(P(f"M{fx-12},{ey-7} q4,-3 7,-1 M{fx+5},{ey-9} q4,-3 7,0", "none", INK, 1.8))
    # arms with rolled sleeves
    if pose == "stand":
        hl, hr = (sl[0] - 6, sl[1] + Lr - 2), (sr[0] + 6, sr[1] + Lr - 2)
        el, er = ik(sl, hl, Lr / 2, lambda p: -p[0]), ik(sr, hr, Lr / 2, lambda p: p[0])
    else:
        sd = side()
        up = (20, -22) if pose == "ask" else (22, -4)
        hl, hr = (sl[0] - 6, sl[1] + Lr - 2), (sr[0] + 6, sr[1] + Lr - 2)
        if sd > 0:
            hr = (sr[0] + up[0], sr[1] + up[1])
        else:
            hl = (sl[0] - up[0], sl[1] + up[1])
        el = ik(sl, hl, Lr / 2, (lambda p: p[1]) if sd < 0 else (lambda p: -p[0]))
        er = ik(sr, hr, Lr / 2, (lambda p: p[1]) if sd > 0 else (lambda p: p[0]))
    for s, e, h in ((sl, el, hl), (sr, er, hr)):
        o.append(limb([s, e], 11, SKY))
        o.append(limb([e, h], 8, skin))
        dx, dy = h[0] - e[0], h[1] - e[1]
        dd = math.hypot(dx, dy) or 1
        o.append(limb([e, (e[0] + dx / dd * 2.5, e[1] + dy / dd * 2.5)], 11, SKY))
    if pose == "ask":
        g, f = (hr, hl) if side() > 0 else (hl, hr)
        o.append(hand(*f, skin))
        o.append(point_hand(*g, skin, 0, -1))
    else:
        o.append(hand(*hl, skin))
        o.append(hand(*hr, skin))
    return "".join(o)


# ------------------------------------------------------------------ Coil (viewBox 0 0 120 80)
def coil_shell(cx, cy, R0):
    o = [C(cx, cy, R0, SUN, INK)]
    # ruler ticks on the outer ring
    for i in range(24):
        a = math.radians(-90 + i * 15)
        ln = 5 if i % 3 == 0 else 2.8
        o.append(L(cx + (R0 - 1) * math.cos(a), cy + (R0 - 1) * math.sin(a),
                   cx + (R0 - 1 - ln) * math.cos(a), cy + (R0 - 1 - ln) * math.sin(a), INK, DW))
    # spiral
    pts = []
    turns = 2.4
    for i in range(0, 121):
        t = i / 120
        th = t * turns * 2 * math.pi
        rr = 1.5 + (R0 - 7.5) * t
        pts.append((cx + rr * math.cos(th + math.pi), cy + rr * math.sin(th + math.pi)))
    o.append(P("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), "none", INK, 1.8))
    return "".join(o)


def coil(kind, dx=0, dy=0, sc=1.0):
    o = []
    # antennae (eye stalks) from the head
    base1, base2 = (101, 42), (108, 42)
    ant = []
    if kind in ("idle", "trail"):
        ant = [[base1, (98, 32), (95, 22)], [base2, (110, 32), (113, 22)]]
        eyes = [(95, 22), (113, 22)]
        o_extra = ""
    elif kind == "question":
        ant = [[base2, (112, 33), (117, 26)]]
        eyes = [(117, 26)]
        o_extra = ""
    elif kind == "surprised":
        ant = [[base1, (100, 30), (99, 18)], [base2, (109, 30), (110, 18)]]
        eyes = [(99, 11), (110, 11)]
        o_extra = ""
    else:  # wait: drooping antennae + an ellipsis of dots
        ant = [[base1, (96, 36), (90, 38)], [base2, (113, 36), (118, 39)]]
        eyes = [(90, 38), (118, 39)]
        o_extra = "".join(C(92 + i * 9, 24, 2.6, MIST, None) for i in range(3))
    stalks = ""
    if kind == "question":
        # each stalk is a '?' hook ending in the eye
        # the front stalk is a big '?' (stem up from the head, hook over the top, eye at the tip)
        bx, by = base1
        d = (f"M{bx},{by} L{bx+1},{by-12} C{bx+1},{by-17} {bx+10},{by-19} {bx+10},{by-27} "
             f"C{bx+10},{by-36} {bx-4},{by-37} {bx-5},{by-28}")
        stalks += P(d, "none", INK, 3.0 + 2 * OW) + P(d, "none", COIL_BODY, 3.0)
        stalks += C(bx - 5, by - 28, 2.6, INK, None)
        for a in ant:
            stalks += limb(a, 3.0, COIL_BODY)
        stalks += "".join(C(x, y, 2.6, INK, None) for x, y in eyes)
    else:
        for a in ant:
            stalks += limb(a, 3.0, COIL_BODY)
        stalks += "".join(C(x, y, 2.6 if kind != "surprised" else 2.8, INK, None) for x, y in eyes)
    # body (foot + head)
    body = tint("M10,70 Q10,62 22,62 L84,62 Q93,61 96,52 Q99,40 107,40 Q116,41 116,52 "
                "L114,64 Q112,72 102,72 L16,72 Q10,72 10,70 Z", LEAF, 0.22)
    mouth = {"surprised": E(110, 56, 2, 2.6, INK, None),
             "question": P("M106,56 q3,-1.5 6,0.5", "none", INK, 1.6),
             "wait": P("M106,56 L112,56", "none", INK, 1.6)}.get(kind, P("M105,55 q4,3 8,0", "none", INK, 1.6))
    foot = P("M24,67 L84,67", "none", MIST, DW)
    o += [stalks, body, foot, mouth, coil_shell(52, 38, 25), o_extra]
    g = "".join(o)
    if dx or dy or sc != 1.0:
        g = G(g, f"translate({n(dx)},{n(dy)}) scale({sc})")
    return g


def coil_symbol(kind):
    if kind == "trail":
        td = "M2,72 Q14,64 26,70 Q36,75 50,70"
        trail = (P(td, "none", MIST, 7, ' stroke-opacity="0.35"')
                 + P(td, "none", MIST, DW, ' stroke-opacity="0.8"')
                 + P(td, "none", PAPER, 2.2, ' stroke-dasharray="1 7"'))
        return E(80, 76, 36, 3, MIST, None, 0, ' opacity="0.22"') + trail + coil("idle", 36, 22, 0.7)
    return E(60, 75, 50, 4, MIST, None, 0, ' opacity="0.22"') + coil(kind)


# ------------------------------------------------------------------ props (viewBox 0 0 100 100)
def prop(name):
    o = []
    if name == "syringe":  # needle-free oral syringe
        o += [R(26, 40, 46, 20, 3, PAPER, INK), R(27.5, 41.5, 22, 17, 1, SKY, None),
              R(72, 30, 5, 40, 2, MIST, INK), limb([(77, 50), (90, 50)], 6, PAPER),
              R(89, 36, 6, 28, 3, PAPER, INK), P("M26,45 L16,47 Q12,50 16,53 L26,55 Z", PAPER, INK)]
        o += [L(32 + i * 7, 40, 32 + i * 7, 46 if i % 2 else 49, INK, DW) for i in range(6)]
    elif name == "marble":
        o += [C(50, 54, 26, SKY, INK), P("M30,60 Q44,46 58,56 Q66,62 74,54", "none", PAPER, 4),
              P("M34,70 Q50,62 66,72", "none", SUN, 3), P("M38,40 Q44,34 52,34", "none", PAPER, 3.4)]
    elif name == "straw":
        d = [(30, 92), (36, 40), (44, 28), (74, 14)]
        o.append(limb(d[:2], 9, PAPER, "4 4", CORAL))
        o.append(limb([d[1], (37, 32), d[2]], 9, PAPER))
        o += [P("M34,40 l4,-6 M36,42 l5,-7 M38,40 l4,-5", "none", INK, DW)]
        o.append(limb(d[2:], 9, PAPER, "4 4", CORAL))
    elif name == "bottle":
        o += [R(42, 6, 16, 10, 2, SKY, INK),
              P("M40,16 L60,16 L60,22 Q72,30 72,42 L72,88 Q72,94 66,94 L34,94 Q28,94 28,88 L28,42 Q28,30 40,22 Z", PAPER, INK),
              P("M30,60 L70,60 L70,88 Q70,92 66,92 L34,92 Q30,92 30,88 Z", SKY, None),
              R(28, 46, 44, 10, 0, MIST, INK, DW),
              P("M28,42 Q28,30 40,22 L40,16 L60,16 L60,22 Q72,30 72,42 L72,88 Q72,94 66,94 L34,94 Q28,94 28,88 Z", "none", INK)]
    elif name == "ruler":
        g = [R(-44, -10, 88, 20, 2, SUN, INK)]
        g += [L(-40 + i * 4, -10, -40 + i * 4, -4 if i % 5 else 1, INK, DW) for i in range(21)]
        o.append(G(g, "translate(50,50) rotate(-30)"))
    elif name == "printer":
        o += [R(14, 12, 72, 80, 4, PAPER, INK), R(20, 18, 60, 68, 2, PAPER, INK, DW),
              L(20, 34, 80, 34, MIST, 3.4), R(40, 28, 16, 14, 2, MIST, INK),
              P("M45,42 L51,42 L48,48 Z", INK, INK, DW), R(26, 72, 48, 6, 1, MIST, INK),
              P("M38,72 L40,60 L56,60 L58,72 Z", SUN, INK), L(41, 66, 55, 66, INK, DW),
              C(86, 30, 9, PLUM, INK), C(86, 30, 3, PAPER, INK, DW),
              P("M86,39 Q82,44 56,34", "none", PLUM, 1.6), R(22, 88, 12, 4, 1, INK, INK), R(66, 88, 12, 4, 1, INK, INK)]
    elif name == "map":
        o += [P("M10,22 L36,14 L64,22 L90,14 L90,82 L64,90 L36,82 L10,90 Z", PAPER, INK),
              L(36, 14, 36, 82, MIST, DW), L(64, 22, 64, 90, MIST, DW),
              P("M22,70 Q30,50 48,56 Q66,62 76,38", "none", MIST, 2.2, ' stroke-dasharray="1 4"'),
              C(22, 70, 7, SUN, INK), C(48, 56, 7, PAPER, INK, OW, ' stroke-dasharray="3 2.4"'),
              C(76, 38, 7, PAPER, INK, OW, ' stroke-dasharray="3 2.4"')]
    elif name == "logbook":
        o.append(G(logbook_closed(0, 0, 0, 2.9), "translate(50,50) rotate(-6)"))
        o.append(G(R(-1.6, -35, 3.2, 70, 0, PLUM, INK, DW), "translate(66,48) rotate(-6)"))
    elif name == "looker":
        o += [P("M44,8 Q20,20 30,40 M44,8 Q60,16 48,30", "none", MIST, 1.6),
              limb([(58, 62), (80, 86)], 8, MIST), C(46, 50, 22, PAPER, INK, 3.0),
              C(46, 50, 16, "none", SKY, 1.6), P("M34,44 Q36,36 44,34", "none", SKY, 2.4)]
    elif name == "jug":
        o += [P("M68,34 Q90,36 88,58 Q86,74 70,76", "none", INK, 9.4),
              P("M68,34 Q90,36 88,58 Q86,74 70,76", "none", PAPER, 5),
              P("M22,18 L72,18 L68,90 Q68,94 64,94 L30,94 Q26,94 26,90 Z", PAPER, INK),
              P("M24.6,50 L69.8,50 L68,90 Q68,92 64,92 L30,92 Q28,92 28,90 Z", SKY, None),
              P("M22,18 L72,18 L68,90 Q68,94 64,94 L30,94 Q26,94 26,90 Z", "none", INK),
              P("M22,18 L14,12", "none", INK, OW)]
        o += [L(58, 30 + i * 12, 68, 30 + i * 12, INK, DW) for i in range(5)]
    elif name == "phone-torch":
        o += [P("M42,40 L8,6 L92,6 L58,40 Z", SUN, None, 0, ' opacity="0.55"'),
              P("M42,40 L8,6 M58,40 L92,6", "none", SUN, DW),
              R(34, 38, 32, 56, 6, INK, INK), R(38, 46, 24, 40, 2, MIST, None),
              C(50, 42, 2.4, SUN, None), R(45, 89, 10, 2.4, 1.2, MIST, None)]
    elif name == "scissors-safe":
        o += [P("M48,50 L88,30 Q94,28 92,36 L52,56 Z", MIST, INK),
              P("M48,50 L88,70 Q94,72 92,64 L52,44 Z", MIST, INK),
              C(30, 36, 13, PAPER, INK, 8.4), C(30, 36, 13, "none", LEAF, 4),
              C(30, 64, 13, PAPER, INK, 8.4), C(30, 64, 13, "none", LEAF, 4),
              L(40, 42, 50, 48, INK, 4), L(40, 58, 50, 52, INK, 4), C(50, 50, 3, PAPER, INK, DW)]
    elif name == "tape":
        o += [P("M50,72 L88,78 L86,88 L48,80 Z", PAPER, INK, DW + 0.4),
              C(48, 48, 32, PAPER, INK), C(48, 48, 26, "none", MIST, DW), C(48, 48, 17, MIST, INK)]
    elif name == "rubber-band":
        d = "M20,50 Q18,26 48,24 Q80,22 82,46 Q84,74 52,76 Q22,78 20,50 Z"
        o += [P(d, "none", INK, 8.4), P(d, "none", CORAL, 4)]
    elif name == "pencil":   # a blunt drawing pencil / crayon (child-safe drawing tool)
        o += [pencil(18, 82, 70, 30, color=SUN), C(16, 84, 4.2, fill=CORAL, stroke=INK, sw=DW)]
    elif name == "skewer":
        o += [limb([(14, 88), (80, 22)], 4.6, SUN), P("M80,22 L90,10 L83,24 Z", SUN, INK, DW + 0.4)]
    elif name == "cup":
        o += [P("M24,20 L76,20 L68,90 L32,90 Z", PAPER, INK), P("M27,40 L73,40 L71,56 L29,56 Z", SKY, INK, DW),
              E(50, 20, 26, 5, PAPER, INK)]
    return "".join(o)


PROPS = ["syringe", "marble", "straw", "bottle", "ruler", "printer", "map", "logbook", "looker",
         "jug", "phone-torch", "scissors-safe", "tape", "rubber-band", "skewer", "cup", "pencil"]


# ------------------------------------------------------------------ frames + icons
def frame_question():
    return (R(6, 8, 316, 104, 46, PAPER, INK, 4.4) + R(14, 16, 300, 88, 39, "none", SKY, 2.2)
            + P("M40,30 Q30,40 30,56", "none", SKY, 4)
            + limb([(322, 60), (338, 60)], 16, MIST)
            + R(336, 42, 58, 36, 18, SUN, INK, 2.6) + L(352, 50, 352, 70, INK, DW) + L(362, 50, 362, 70, INK, DW))


def icon(name):
    if name == "warning":
        return (P("M50,8 L94,88 Q96,92 92,92 L8,92 Q4,92 6,88 Z", CORAL, INK, 3.2)
                + R(45, 32, 10, 34, 5, PAPER, None) + C(50, 78, 5.6, PAPER, None))
    if name == "stamp-circle":
        return C(50, 50, 46, "none", INK, 2.2, ' stroke-dasharray="7 5"')
    if name == "clock":
        o = [C(50, 50, 40, PAPER, INK, 3.4)]
        o += [L(50 + 33 * math.cos(math.radians(a)), 50 + 33 * math.sin(math.radians(a)),
                50 + 37 * math.cos(math.radians(a)), 50 + 37 * math.sin(math.radians(a)), INK, 2.6)
              for a in range(0, 360, 30)]
        o += [L(50, 50, 50, 24, INK, 4), L(50, 50, 68, 58, INK, 4), C(50, 50, 4, SUN, INK, DW)]
        return "".join(o)
    if name == "print-hours":
        o = [R(10, 16, 58, 64, 4, PAPER, INK, 3), L(16, 30, 62, 30, MIST, 3), R(31, 26, 14, 10, 2, MIST, INK, DW),
             P("M24,72 L28,58 L48,58 L52,72 Z", SUN, INK), R(18, 72, 42, 4, 1, MIST, INK, DW)]
        o += [C(72, 70, 22, PAPER, INK, 3), L(72, 70, 72, 56, INK, 3.4), L(72, 70, 82, 76, INK, 3.4),
              C(72, 70, 2.6, INK, None)]
        return "".join(o)
    if name == "band-6-8":  # one seed (seed-brown fill + heavy outline so it holds in greyscale)
        return (L(14, 80, 86, 80, MIST, 3) + P("M50,26 C82,26 82,76 50,76 C18,76 18,26 50,26 Z", SKIN_MIRA, INK, 5)
                + P("M50,36 Q36,51 50,66", "none", INK, 3.6))
    if name == "band-9-12":  # one sprout
        return (L(14, 78, 86, 78, MIST, 3) + P("M50,78 L50,40", "none", INK, 7) + P("M50,78 L50,40", "none", LEAF, 3)
                + P("M50,48 C36,50 22,40 22,26 C36,24 48,32 50,48 Z", LEAF, INK, 3)
                + P("M50,40 C62,40 76,30 78,16 C64,14 52,24 50,40 Z", LEAF, INK, 3))
    m = re.match(r"difficulty-(\d)", name)
    if m:
        k = int(m.group(1))
        return "".join(C(22 + i * 28, 50, 11, INK if i < k else PAPER, INK, 3.2) for i in range(3))
    raise ValueError(name)


def arc(i):
    ring = C(50, 50, 45, PAPER, PLUM, 4.4)
    if i == 1:  # gear
        m = P(gear_path(50, 50, 28, 21, 9), SUN, INK, 2.6) + C(50, 50, 8, PAPER, INK, 2.6)
    elif i == 2:  # drop
        m = (P("M50,16 C62,34 72,46 72,60 C72,74 62,82 50,82 C38,82 28,74 28,60 C28,46 38,34 50,16 Z", SKY, INK, 2.6)
             + P("M38,60 Q38,70 46,74", "none", PAPER, 3.4))
    elif i == 3:  # light ray + sound wave
        m = (P("M22,72 L54,24 L62,30 L30,78 Z", SUN, INK, 2.4)
             + P("M58,52 Q66,60 58,68 M66,44 Q80,60 66,76 M74,36 Q94,60 74,84", "none", SKY, 3.4))
    elif i == 4:  # glider
        m = (P("M16,56 L84,30 L52,60 L58,78 L44,62 Z", PAPER, INK, 2.6) + P("M84,30 L44,62", "none", INK, 1.6)
             + P("M14,72 Q24,66 34,72", "none", MIST, 2.2))
    elif i == 5:  # kitchen jar: screw lid, glass jar, green liquid with bubbles (not a plant)
        body = "M32,30 L68,30 Q74,36 74,46 L74,74 Q74,84 64,84 L36,84 Q26,84 26,74 L26,46 Q26,36 32,30 Z"
        liquid = "M27,56 Q38,50 50,56 T73,56 L73,74 Q73,83 64,83 L36,83 Q27,83 27,74 Z"
        m = (P(body, PAPER, None) + P(liquid, LEAF, None)
             + C(40, 70, 4.2, PAPER, INK, 1.8) + C(56, 64, 3, PAPER, INK, 1.6) + C(61, 45, 2.6, PAPER, INK, 1.6)
             + P(body, "none", INK, 3) + R(30, 16, 40, 12, 3, SUN, INK, 3)
             + L(36, 19, 36, 25, INK, 1.8) + L(44, 19, 44, 25, INK, 1.8) + L(56, 19, 56, 25, INK, 1.8)
             + L(64, 19, 64, 25, INK, 1.8) + P("M33,40 Q32,46 32,52", "none", MIST, 2.4))
    else:  # star + cloud
        pts = []
        for k in range(10):
            a = math.radians(-90 + k * 36)
            rr = 17 if k % 2 == 0 else 7.5
            pts.append((38 + rr * math.cos(a), 38 + rr * math.sin(a)))
        star = P("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts) + " Z", SUN, INK, 2.4)
        cloud = P("M40,78 Q28,78 30,68 Q32,58 44,60 Q48,48 62,50 Q76,50 76,62 Q86,64 82,74 Q80,78 72,78 Z",
                  PAPER, INK, 2.6)
        m = star + cloud
    return ring + m


# ------------------------------------------------------------------ Signora Rosa (the neighbour; comic template 2026-10-27)
def rosa(pose):
    """Signora Rosa, the third-floor neighbour: short silver curls, plum cardigan over a white blouse, a string of sun
    beads, a coral flower brooch, a mist-grey skirt. Poses: stand, talk, cheer (talk/point arm on the GAZE side)."""
    cx, hy, r = 100, 56, 23
    skin = SKIN_ROSA
    sl, sr = (82, 94), (118, 94)
    Lr = 38
    chin = (cx, hy + r - 1)
    o = []
    # legs + shoes
    o.append(limb([(93, 150), (93, 182)], 8.5, skin))
    o.append(limb([(107, 150), (107, 182)], 8.5, skin))
    o.append(P("M80,190 Q80,182 90,182 Q97,182 97,190 Z", INK, INK))
    o.append(P("M103,190 Q103,182 110,182 Q120,182 120,190 Z", INK, INK))
    # skirt (Mist tint), A-line
    o.append(tint("M80,126 L120,126 L130,160 Q100,166 70,160 Z", MIST, 0.4))
    o.append(P("M92,132 L88,160 M108,132 L112,160", "none", MIST, DW))
    # neck, blouse, open cardigan
    o.append(R(94, 74, 12, 14, 3, skin, INK))
    o.append(P("M82,92 Q100,84 118,92 L123,134 Q100,139 77,134 Z", PLUM, INK))
    o.append(P("M94,88 L100,98 L106,88 L104,135 L96,135 Z", PAPER, INK, DW))
    o.append(L(100, 100, 100, 134, INK, DW))
    for yy in (106, 116, 126):
        o.append(C(100, yy, 1.6, MIST, INK, 0.8))
    # string of sun beads
    for i in range(9):
        a = math.radians(200 + i * 17.5)
        o.append(C(100 + 11 * math.cos(a) * -1, 86 - 9 * math.sin(a) * -1 + 4, 2.0, SUN, INK, 0.9))
    # coral flower brooch on the cardigan (viewer's right)
    for k in range(5):
        a = math.radians(k * 72 - 90)
        o.append(C(113 + 3.2 * math.cos(a), 104 + 3.2 * math.sin(a), 2.4, CORAL, INK, 0.9))
    o.append(C(113, 104, 1.6, SUN, INK, 0.8))
    # head, ears
    o.append(C(cx - r, hy + 3, 4.5, skin, INK))
    o.append(C(cx + r, hy + 3, 4.5, skin, INK))
    o.append(C(cx, hy, r, skin, INK))
    # short silver curls (a cloud on top of the head)
    blobs = [(100, 34, 11), (87, 37, 9), (113, 37, 9), (79, 46, 7.5), (121, 46, 7.5), (93, 30, 7), (107, 30, 7)]
    o += [C(x, y, rr, HAIR_SILVER, INK, OW * 2) for x, y, rr in blobs]
    o += [C(x, y, rr, HAIR_SILVER, None) for x, y, rr in blobs]
    for x, y in [(90, 34), (104, 30), (114, 40), (82, 46), (118, 48), (98, 40)]:
        o.append(P(f"M{x-3},{y+1} q3,-4 6,0", "none", MIST, DW))
    mood = {"stand": "smile", "talk": "open", "cheer": "cheer"}[pose]
    o.append(face(cx, hy + 1, r, mood, skin))
    fx = cx + GAZE * GD
    for sx in (-1, 1):   # smile lines
        o.append(P(f"M{n(fx + sx * 15)},{n(hy - 1)} l{sx * 3},-1 M{n(fx + sx * 15)},{n(hy + 2)} l{sx * 3},1", "none", MIST, DW))
    al, ar = arm_paths(pose, sl, sr, Lr, chin, cx)
    for a in (al, ar):
        o.append(limb(a, 9.5, PLUM))
    o.append(hand(*al[-1], skin))
    o.append(hand(*ar[-1], skin))
    return wrap(pose, o)


# ------------------------------------------------------------------ comic backgrounds (comic template 2026-10-27)
# viewBox units are millimetres at print size (comic panels are drawn 1 unit = 1 mm). Rooms are 300 wide so a panel
# (about 89 mm) shows a slice of the room: tools/comic.py pans (pan=) and zooms (zoom=) across it for variety.
# Floor line at y = 96. Thin Mist lines keep the scene behind the Ink-outlined characters.
BG_LINE = 0.45


def _dots(x0, y0, x1, y1, step=6, r=0.45):
    return "".join(C(x, y, r, MIST, None) for x in range(int(x0) + 3, int(x1) - 1, step)
                   for y in range(int(y0) + 3, int(y1) - 1, step))


def bg_humroom():
    o = [R(0, 0, 300, 96, 0, "#f3ead9", None), R(0, 96, 300, 28, 0, "#e2d3b8", None),
         R(0, 93.5, 300, 2.5, 0, "#cdb894", None)]
    # floorboards
    o += [L(x, 96, x - 14, 124, "#cdb894", 0.4) for x in range(10, 320, 22)]
    # window + Coil's plant pot on the sill
    o += [R(12, 12, 50, 44, 1, "#dcebf7", MIST, 0.8), L(37, 12, 37, 56, MIST, 0.8), L(12, 34, 62, 34, MIST, 0.8),
          P("M16,30 Q24,18 34,16", "none", PAPER, 1.6), R(9, 56, 56, 3, 0.8, "#cdb894", MIST, BG_LINE),
          P("M42,56 L45,45 L57,45 L60,56 Z", "#c9714e", MIST, BG_LINE),
          E(47, 41, 5, 2.4, LEAF, None, 0, ' transform="rotate(-30 47 41)"'),
          E(55, 40, 5, 2.4, LEAF, None, 0, ' transform="rotate(35 55 40)"'), E(51, 37, 2.4, 5, LEAF, None)]
    # pegboard with tools
    o += [R(76, 10, 92, 50, 1.5, "#ead8b6", MIST, BG_LINE), _dots(76, 10, 168, 60)]
    o += [G([R(-3, -18, 6, 36, 0.6, SUN, MIST, BG_LINE)] + [L(-3, -15 + i * 4, -1, -15 + i * 4, MIST, 0.3) for i in range(8)],
            "translate(86,34) rotate(8)"),
          P("M100,18 l0,22 M97,18 a3,3 0 1,1 6,0", "none", MIST, 2.2),
          C(118, 30, 7, PAPER, MIST, 1.2), C(118, 30, 3.5, "#e7e9ec", MIST, 0.6),
          C(136, 22, 3.2, "none", LEAF, 1.4), C(136, 30, 3.2, "none", LEAF, 1.4), L(138, 25, 146, 46, MIST, 1.2),
          L(138, 27, 146, 8, MIST, 1.2), R(152, 16, 8, 30, 3, CORAL, MIST, BG_LINE), R(154.5, 46, 3, 8, 1, MIST, None)]
    # the big journey map pinned to the wall: circles, a silver trail, the first ones marked
    o += [P("M182,10 L252,8 L254,60 L184,62 Z", PAPER, MIST, 0.6), C(186, 13, 1.2, CORAL, None), C(249, 11, 1.2, CORAL, None)]
    pts = [(192, 50), (204, 36), (220, 44), (232, 28), (244, 40), (240, 20)]
    o.append(P("M" + " L".join(f"{x},{y}" for x, y in pts), "none", MIST, 0.9, ' stroke-dasharray="1.2 1.6"'))
    for i, (x, y) in enumerate(pts):
        o.append(C(x, y, 4, SUN if i < 2 else PAPER, MIST, 0.6, '' if i < 2 else ' stroke-dasharray="1 0.8"'))
    # shelf with the shared printer (the hum)
    o += [R(256, 62, 42, 2.5, 0.5, "#b98a55", MIST, BG_LINE), L(262, 64.5, 266, 70, MIST, 1), L(292, 64.5, 288, 70, MIST, 1),
          f'<use href="#prop-printer" x="259" y="27" width="36" height="36"/>',
          P("M262,22 q2,-2 4,0 q2,2 4,0 M276,19 q2,-2 4,0 q2,2 4,0", "none", MIST, 0.6)]
    # hanging lamp
    o += [L(132, 0, 132, 62, MIST, 0.5), P("M124,70 L127,62 L137,62 L140,70 Z", SUN, MIST, BG_LINE)]
    # long workbench (devices stand on its top, y = 74)
    o += [R(46, 74, 214, 5, 1, "#c99a5e", MIST, BG_LINE), R(48, 79, 210, 5, 0, "#b5864d", None),
          R(54, 84, 5, 16, 0, "#b5864d", MIST, BG_LINE), R(247, 84, 5, 16, 0, "#b5864d", MIST, BG_LINE)]
    return "".join(o)


def bg_lobby():
    o = [R(0, 0, 300, 96, 0, "#ece6f1", None)]
    for i in range(0, 38):
        for j in range(4):
            o.append(R(i * 8, 96 + j * 7, 8, 7, 0, "#ddd3ea" if (i + j) % 2 else "#f4f0f8", None))
    o.append(R(0, 93.5, 300, 2.5, 0, "#cfc3df", None))
    # mailboxes
    for i in range(3):
        for j in range(3):
            x, y = 12 + i * 17, 28 + j * 12
            o += [R(x, y, 15, 10, 0.8, "#c4d7ec", MIST, BG_LINE), L(x + 4, y + 3, x + 11, y + 3, MIST, 0.6),
                  C(x + 12, y + 7, 0.8, SUN, None)]
    # the front door
    o += [R(74, 18, 44, 78, 1, "#8fb1d9", MIST, 0.6), R(80, 24, 32, 30, 1, "#e3eef9", MIST, BG_LINE),
          L(96, 24, 96, 54, MIST, BG_LINE), R(80, 60, 32, 30, 1, "none", MIST, BG_LINE), C(112, 62, 1.6, SUN, MIST, 0.4),
          R(70, 14, 52, 4, 0.8, "#cfc3df", MIST, BG_LINE)]
    # ceiling lamp
    o += [L(160, 0, 160, 6, MIST, 0.5), E(160, 9, 8, 3.5, PAPER, MIST, BG_LINE)]
    # the lobby shelf (things on it are drawn by the episode)
    o += [R(136, 64, 52, 3, 0.6, "#b98a55", MIST, BG_LINE), P("M142,67 l0,6 l4,-6 M182,67 l0,6 l-4,-6", "none", MIST, 0.8)]
    # a tall plant
    o += [P("M196,96 L199,82 L211,82 L214,96 Z", "#c9714e", MIST, BG_LINE)]
    for a, ln in ((-30, 16), (-10, 20), (12, 18), (30, 14), (-45, 11)):
        o.append(G(E(0, -ln / 2, 2.6, ln / 2, LEAF, None), f"translate(205,82) rotate({a})"))
    # staircase going up to the right, with a banister
    for k in range(10):
        x, y = 222 + k * 8, 96 - k * 7
        o.append(P(f"M{x},{y} L{x},{y - 7} L{x + 8},{y - 7} L{x + 8},96 Z", "#ddd3ea" if k % 2 else "#e6dff0", MIST, BG_LINE))
    o += [L(224, 74, 302, 6, MIST, 1.2)] + [L(226 + k * 8, 89 - k * 7, 226 + k * 8, 72 - k * 7, MIST, 0.6) for k in range(10)]
    return "".join(o)


def bg_street():
    o = [R(0, 0, 300, 96, 0, "#e3ecf8", None), R(0, 4, 300, 92, 0, "#ecd9c4", None)]
    for y in range(10, 92, 6):
        off = 0 if (y // 6) % 2 else 6
        o += [L(0, y, 300, y, "#dcc4aa", 0.3)] + [L(x + off, y, x + off, y + 6, "#dcc4aa", 0.3) for x in range(0, 300, 12)]
    for x in (14, 54, 204, 244):
        for y in (10, 50):
            o += [R(x, y, 26, 26, 0.8, "#dcebf7", MIST, 0.6), L(x + 13, y, x + 13, y + 26, MIST, BG_LINE),
                  R(x - 2, y + 26, 30, 2.2, 0.5, "#cdb894", MIST, BG_LINE)]
    # the entrance
    o += [R(118, 34, 54, 62, 1, "#c7b39c", MIST, 0.6), R(126, 40, 38, 56, 1, "#8a6440", MIST, 0.6),
          R(130, 44, 13, 22, 1, "#e3eef9", MIST, BG_LINE), R(147, 44, 13, 22, 1, "#e3eef9", MIST, BG_LINE),
          C(143, 74, 1.4, SUN, MIST, 0.4), C(147, 74, 1.4, SUN, MIST, 0.4), R(114, 92, 62, 4, 0.5, "#bfc5cc", MIST, BG_LINE)]
    # pavement and kerb
    o += [R(0, 96, 300, 22, 0, "#d5d8dc", None), R(0, 118, 300, 6, 0, "#aab1b9", None)]
    o += [L(x, 96, x - 6, 118, "#bfc5cc", 0.4) for x in range(20, 320, 30)]
    # a small tree in a planter
    o += [R(222, 84, 18, 12, 1, "#b98a55", MIST, BG_LINE), L(231, 84, 231, 66, "#8a6440", 2), C(231, 60, 10, LEAF, None),
          C(224, 64, 6, LEAF, None), C(238, 64, 6, LEAF, None)]
    return "".join(o)


def bg_bench():
    """close-up of the Hum Room workbench: pegboard above, wooden top with a green cutting mat (device stands on y 74+)"""
    o = [R(0, 0, 200, 124, 0, "#f3ead9", None), R(8, 4, 184, 48, 1.5, "#ead8b6", MIST, BG_LINE), _dots(8, 4, 192, 52),
         R(0, 58, 200, 66, 0, "#d6ac72", None), R(0, 58, 200, 3, 0, "#c99a5e", None)]
    o += [P(f"M0,{y} Q60,{y - 1.5} 120,{y + 0.5} T200,{y}", "none", "#c4955c", 0.5) for y in range(66, 124, 9)]
    o += [R(26, 70, 148, 50, 2, "#cfe3c8", MIST, BG_LINE)]
    o += [L(x, 70, x, 120, "#b5d3ad", 0.3) for x in range(36, 174, 10)]
    o += [L(26, y, 174, y, "#b5d3ad", 0.3) for y in range(80, 120, 10)]
    return "".join(o)


def bg_burst():
    o = [R(0, 0, 120, 124, 0, "#fff4cf", None)]
    for k in range(18):
        a0, a1 = math.radians(k * 20), math.radians(k * 20 + 9)
        o.append(P(f"M60,62 L{n(60 + 140 * math.cos(a0))},{n(62 + 140 * math.sin(a0))} "
                   f"L{n(60 + 140 * math.cos(a1))},{n(62 + 140 * math.sin(a1))} Z", "#ffe39a", None))
    return "".join(o)


def bg_mapwall():
    """close-up of the big map on the Hum Room wall (generic: circles, trail; the episode adds numbers/marks)"""
    o = [R(0, 0, 200, 124, 0, "#f3ead9", None), P("M8,8 L192,5 L194,118 L6,120 Z", PAPER, MIST, 0.7),
         C(12, 11, 1.6, CORAL, None), C(188, 9, 1.6, CORAL, None)]
    o += [P("M14,90 Q60,70 100,96 T190,60", "none", "#e3e8ee", 6), P("M30,20 Q70,40 120,30 T186,30", "none", "#e3e8ee", 4)]
    return "".join(o)


BACKGROUNDS = {"humroom": ("0 0 300 124", bg_humroom), "lobby": ("0 0 300 124", bg_lobby),
               "street": ("0 0 300 124", bg_street), "bench": ("0 0 200 124", bg_bench),
               "burst": ("0 0 120 124", bg_burst), "mapwall": ("0 0 200 124", bg_mapwall)}


def with_gaze(g, fn, *a):
    global GAZE
    old, GAZE = GAZE, g
    try:
        return fn(*a)
    finally:
        GAZE = old


# ------------------------------------------------------------------ assemble
def symbol(sid, vb, body, title):
    return (f'<symbol id="{sid}" viewBox="{vb}"><title>{title}</title>'
            f'<g stroke-linecap="round" stroke-linejoin="round">{body}</g></symbol>')


POSES = ["stand", "point", "think", "write", "cheer", "surprised", "build"]


def all_symbols():
    syms = []
    for nm, fn in (("mira", mira), ("teo", teo), ("pia", pia)):
        for p in POSES:
            syms.append((f"{nm}-{p}", "0 0 200 200", fn(p), f"{nm.title()}, {p}"))
    # comic template: facing variants -l / -r (looks or gestures to the viewer's left / right; body never mirrored)
    for nm, fn, extra in (("mira", mira, ["talk", "worry"]), ("teo", teo, ["talk", "look"]), ("pia", pia, ["talk"])):
        for p in POSES + extra:
            if p in extra:
                syms.append((f"{nm}-{p}", "0 0 200 200", fn(p), f"{nm.title()}, {p}"))
            for g, sfx, word in ((-1, "l", "left"), (1, "r", "right")):
                syms.append((f"{nm}-{p}-{sfx}", "0 0 200 200", with_gaze(g, fn, p), f"{nm.title()}, {p}, facing {word}"))
    for p in ("stand", "ask"):
        syms.append((f"ines-{p}", "0 0 200 200", ines(p), f"Signora Ines, {p}"))
    syms.append(("ines-talk", "0 0 200 200", ines("talk"), "Signora Ines, talk"))
    for p in ("stand", "ask", "talk"):
        for g, sfx, word in ((-1, "l", "left"), (1, "r", "right")):
            syms.append((f"ines-{p}-{sfx}", "0 0 200 200", with_gaze(g, ines, p), f"Signora Ines, {p}, facing {word}"))
    for p in ("stand", "talk", "cheer"):
        syms.append((f"rosa-{p}", "0 0 200 200", rosa(p), f"Signora Rosa, {p}"))
        for g, sfx, word in ((-1, "l", "left"), (1, "r", "right")):
            syms.append((f"rosa-{p}-{sfx}", "0 0 200 200", with_gaze(g, rosa, p), f"Signora Rosa, {p}, facing {word}"))
    for k in ("idle", "question", "surprised", "wait", "trail"):
        syms.append((f"coil-{k}", "0 0 120 80", coil_symbol(k), f"Coil the snail, {k}"))
        # Coil facing left: the snail drawn from its other side (Coil has no one-sided trait)
        syms.append((f"coil-{k}-l", "0 0 120 80", G(coil_symbol(k), "matrix(-1 0 0 1 120 0)"), f"Coil the snail, {k}, facing left"))
    for b, (vb, fn) in BACKGROUNDS.items():
        syms.append((f"bg-{b}", vb, fn(), f"background: {b}"))
    for p in PROPS:
        syms.append((f"prop-{p}", "0 0 100 100", prop(p), p.replace("-", " ")))
    syms.append(("frame-question", "0 0 400 120", frame_question(), "Explorer's Question frame"))
    for ic in ("warning", "stamp-circle", "clock", "print-hours", "band-6-8", "band-9-12",
               "difficulty-1", "difficulty-2", "difficulty-3"):
        syms.append((f"icon-{ic}", "0 0 100 100", icon(ic), ic.replace("-", " ")))
    for i in range(1, 7):
        syms.append((f"arc-{i}", "0 0 100 100", arc(i), f"arc {i}"))
    # step-figure grammar (bible §7): numbered Sun callouts and Ink arrows (added by orchestrator, M4)
    for i in range(1, 10):
        syms.append((f"callout-{i}", "0 0 40 40",
                     C(20, 20, 17, fill=SUN, stroke=INK, sw=OW) +
                     f'<text x="20" y="27.5" text-anchor="middle" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
                     f'font-weight="800" font-size="21" fill="{INK}" stroke="none">{i}</text>', f"callout {i}"))
    syms.append(("arrow", "0 0 100 24", L(4, 12, 80, 12, stroke=INK, sw=4) +
                 P("M78 2 L98 12 L78 22 Z", fill=INK, stroke=INK, sw=2), "arrow pointing right"))
    syms.append(("arrow-turn", "0 0 100 100", P("M20 80 A45 45 0 1 1 80 70", stroke=INK, sw=4) +
                 P("M66 62 L86 74 L72 90 Z", fill=INK, stroke=INK, sw=2), "turning arrow"))
    return syms


DEFS_COMMENT = f"""<!-- Named colour tokens (STORY_BIBLE §7): Ink {INK}, Sky {SKY}, Leaf {LEAF}, Sun {SUN},
     Coral {CORAL}, Plum {PLUM}, Mist {MIST}, Paper {PAPER}.
     Extra named tokens (allowed by ILLUSTRATOR_BRIEF): skin-mira {SKIN_MIRA}, skin-teo {SKIN_TEO},
     skin-pia {SKIN_PIA}, skin-ines {SKIN_INES}; coil-body {COIL_BODY} (Coil's pale grey-green body).
     Line weights: outline 2.2, detail 1.2, round caps/joins, flat fills, no gradients/filters.
     Generated by design/style/build_assets.py - edit the script, not this file. -->"""


def main():
    syms = all_symbols()
    body = "\n".join(symbol(*s) for s in syms)
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">\n'
           f"<defs>{DEFS_COMMENT}</defs>\n{body}\n</svg>\n")
    open(os.path.join(HERE, "assets.svg"), "w", encoding="utf-8").write(svg)

    # contact sheet: symbols inlined, local refs
    W = 1600
    cells, y = [], 20
    def label(x, yy, t, size=14):
        return f'<text x="{x}" y="{yy}" font-family="Helvetica,Arial,sans-serif" font-size="{size}" fill="{INK}" text-anchor="middle">{t}</text>'
    def head(t):
        nonlocal y
        cells.append(f'<text x="20" y="{y+22}" font-family="Helvetica,Arial,sans-serif" font-size="22" font-weight="bold" fill="{INK}">{t}</text>')
        y += 34
    head("Characters (200x200)")
    for nm in ("mira", "teo", "pia"):
        for i, p in enumerate(POSES):
            x = 20 + i * 220
            cells.append(f'<rect x="{x}" y="{y}" width="200" height="200" fill="none" stroke="#dddddd"/>')
            cells.append(f'<use href="#{nm}-{p}" x="{x}" y="{y}" width="200" height="200"/>')
            cells.append(label(x + 100, y + 216, f"{nm}-{p}"))
        y += 228
    for i, p in enumerate(("stand", "ask")):
        x = 20 + i * 220
        cells.append(f'<rect x="{x}" y="{y}" width="200" height="200" fill="none" stroke="#dddddd"/>')
        cells.append(f'<use href="#ines-{p}" x="{x}" y="{y}" width="200" height="200"/>')
        cells.append(label(x + 100, y + 216, f"ines-{p}"))
    # 25 mm test (approx 95 px at 96 dpi) and line-up
    x0 = 480
    cells.append(label(x0 + 200, y + 14, "line-up at 25 mm (~95 px)", 14))
    for i, s in enumerate(("mira-stand", "teo-stand", "pia-stand", "ines-stand")):
        cells.append(f'<use href="#{s}" x="{x0 + i*95}" y="{y+30}" width="95" height="95"/>')
    cells.append(f'<use href="#coil-idle" x="{x0+380}" y="{y+95}" width="45" height="30"/>')
    x1 = 960
    cells.append(label(x1 + 280, y + 14, "line-up at 200 px", 14))
    for i, s in enumerate(("mira-stand", "teo-stand", "pia-stand", "ines-stand")):
        cells.append(f'<use href="#{s}" x="{x1 + i*120 - 40}" y="{y+20}" width="200" height="200"/>')
    y += 236
    head("Coil (120x80)")
    for i, k in enumerate(("idle", "question", "surprised", "wait", "trail")):
        x = 20 + i * 260
        cells.append(f'<rect x="{x}" y="{y}" width="240" height="160" fill="none" stroke="#dddddd"/>')
        cells.append(f'<use href="#coil-{k}" x="{x}" y="{y}" width="240" height="160"/>')
        cells.append(label(x + 120, y + 176, f"coil-{k}"))
    y += 190
    head("Props (100x100)")
    for i, p in enumerate(PROPS):
        x = 20 + (i % 8) * 190
        yy = y + (i // 8) * 150
        cells.append(f'<rect x="{x}" y="{yy}" width="120" height="120" fill="none" stroke="#dddddd"/>')
        cells.append(f'<use href="#prop-{p}" x="{x}" y="{yy}" width="120" height="120"/>')
        cells.append(label(x + 60, yy + 136, f"prop-{p}", 12))
    y += 300
    head("Frames and icons")
    cells.append(f'<use href="#frame-question" x="20" y="{y}" width="400" height="120"/>')
    cells.append(label(220, y + 136, "frame-question", 12))
    ics = ["icon-warning", "icon-stamp-circle", "icon-clock", "icon-print-hours", "icon-band-6-8",
           "icon-band-9-12", "icon-difficulty-1", "icon-difficulty-2", "icon-difficulty-3"]
    for i, s in enumerate(ics):
        x = 450 + (i % 9) * 125
        cells.append(f'<use href="#{s}" x="{x}" y="{y}" width="100" height="100"/>')
        cells.append(label(x + 50, y + 118, s, 11))
    y += 150
    for i in range(1, 7):
        x = 20 + (i - 1) * 150
        cells.append(f'<use href="#arc-{i}" x="{x}" y="{y}" width="110" height="110"/>')
        cells.append(label(x + 55, y + 128, f"arc-{i}", 12))
    # small-size arcs and icons (map scale ~ 12 mm)
    for i in range(1, 7):
        cells.append(f'<use href="#arc-{i}" x="{960 + (i-1)*50}" y="{y+30}" width="45" height="45"/>')
    y += 150
    H = y + 10
    sheet = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
             f'<rect width="{W}" height="{H}" fill="#ffffff"/><defs>{body}</defs>' + "".join(cells) + "</svg>")
    open(os.path.join(HERE, "contact_sheet.svg"), "w", encoding="utf-8").write(sheet)
    open(os.path.join(HERE, "contact_sheet_grey.html"), "w", encoding="utf-8").write(
        '<!doctype html><html><body style="margin:0;background:#fff">'
        '<img src="contact_sheet.svg" style="filter:grayscale(1);display:block"></body></html>')
    # comic template sheet: facing variants, extra poses, Signora Rosa, Coil facing left, backgrounds
    ids = [sid for sid, *_ in syms if re.search(r"-(l|r)$", sid) or sid.startswith(("rosa-", "bg-"))
           or sid in ("mira-talk", "mira-worry", "teo-talk", "teo-look", "pia-talk", "ines-talk")]
    cells, x, y, rowh = [], 10, 10, 0
    vbs = {sid: [float(v) for v in vb.split()] for sid, vb, *_ in syms}
    for sid in ids:
        vb = vbs[sid]
        h = 260 if sid.startswith("bg-") else 160
        w = h * vb[2] / vb[3]
        if x + w > W - 10:
            x, y, rowh = 10, y + rowh + 28, 0
        cells.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" fill="none" stroke="#dddddd"/>'
                     f'<use href="#{sid}" x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}"/>'
                     + label(x + w / 2, y + h + 16, sid, 12))
        x, rowh = x + w + 10, max(rowh, h)
    # line-art row: what the colouring page (tools/comic.py lineart) keeps of every fixed trait
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))
    from comic import lineart
    la_ids = ["mira-stand", "mira-cheer-r", "teo-stand", "teo-look-r", "pia-stand", "pia-cheer-r", "ines-stand",
              "rosa-stand", "coil-idle"]
    la_defs = ""
    for sid, vb, *_ in syms:
        if sid in la_ids:
            sym = re.search(rf'<symbol id="{sid}".*?</symbol>', body, re.S).group(0)
            la_defs += lineart(sym.replace(f'id="{sid}"', f'id="{sid}--line"', 1))
    x, y, rowh = 10, y + rowh + 40, 0
    cells.append(label(W / 2, y + 6, "colouring page (line art): every fixed trait must survive", 14))
    y += 16
    for sid in la_ids:
        vb = vbs[sid]
        h = 70 if sid.startswith("coil") else 160
        w = h * vb[2] / vb[3]
        if x + w > W - 10:
            x, y, rowh = 10, y + rowh + 28, 0
        cells.append(f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" fill="none" stroke="#dddddd"/>'
                     f'<use href="#{sid}--line" x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}"/>'
                     + label(x + w / 2, y + h + 16, sid + " (line)", 12))
        x, rowh = x + w + 10, max(rowh, h)
    H2 = y + rowh + 30
    open(os.path.join(HERE, "contact_sheet_comic.svg"), "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H2}" viewBox="0 0 {W} {H2}">'
        f'<rect width="{W}" height="{H2}" fill="#ffffff"/><defs>{body}{la_defs}</defs>' + "".join(cells) + "</svg>")
    print(f"{len(syms)} symbols; sheet {W}x{H}; comic sheet {W}x{H2} ({len(ids)} symbols)")


if __name__ == "__main__":
    main()
