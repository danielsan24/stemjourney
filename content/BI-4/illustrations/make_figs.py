#!/usr/bin/env python3
"""BI-4 technical figures (stage 3, s3-r7b-BI-4): the parts tray (page 2), the three guess cards (page 6) and their
strip (page 8), build and try steps 1-6 (page 7), steps 7-11 (page 8), the move picture (page 9), the empty graph
(page 10), the science contrast (page 13, after the reveal) and the maze (page 14). Writes figures.json.

Every printed part is the CAD solid (experiments/BI-4/cad: heart_cup(), ear_cup(), exported meshes) drawn by
cadfig.py with a ray-tested hidden-surface pass. Arrows end on points of cad/features.json (socket_mouth, rim, side),
projected through the same camera, and each arrow records its tip gap. The tube, the jumper, the T-shirt, the ear, the
chair, the clock and the foot are household things, drawn flat. No characters; a hand is cadfig.hand(), cut at the
wrist. Before page 11 no picture shows beat marks, a count, a filled table or a moving body. The ear is drawn from
above, its outer flap only: nothing is drawn at or near the ear canal; the ear cup's rim rests on the outside of the
ear. Cups are told apart by a word (heart cup, ear cup) and by size and the ring groove, never by colour alone.

Run: .venv/bin/python content/BI-4/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
O = C.ORACLE
JUMPER, JUMPER_D = "#c9a7d8", "#9b78ad"
SHIRT, SHIRT_D = "#b9a0d0", "#8f74aa"       # Teo's plum T-shirt, lighter
CARDC = "#fff8e1"
WOOD, WOOD_D = "#d7b48a", "#9c7244"
BACK = (34, -28)          # a cup lying hollow side down: from above, a little from the front left
SIDE = (14, -20)          # a cup on its side

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, colour=C.INK):
    """a label; '|' in the text (or its translation) is a line break, lines go down from y"""
    o = ""
    for i, t in enumerate(tr(s).split("|")):
        t = t.strip()
        yy = y + i * size * 1.18
        if halo:
            w = lab_w(t, size)
            x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
            o += f'<rect x="{x0 - 0.5:.2f}" y="{yy - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
        o += C.text(x, yy, t, size=size, anchor=anchor, weight=weight, colour=colour)
    return o


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}/>'


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


def curved(x0, y0, x1, y1, bend=0.4, w=0.7, hs=2.0, colour=C.INK):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    cx, cy = mx - (y1 - y0) * bend, my + (x1 - x0) * bend
    L = math.hypot(x1 - cx, y1 - cy) or 1.0
    ux, uy = (x1 - cx) / L, (y1 - cy) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs:.2f},{by + ux * hs:.2f} L{bx + uy * hs:.2f},{by - ux * hs:.2f} Z"
    return (f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}" stroke="#ffffff" stroke-width="0.3"/>')


def qmark(x, y, size=6.0):
    return (f'<circle cx="{x:.2f}" cy="{y - size * 0.35:.2f}" r="{size * 0.62:.2f}" fill="#ffffff" stroke="{C.PLUM}" stroke-width="0.5"/>'
            + C.text(x, y, "?", size=size, weight=900, colour=C.PLUM))


# ---------------------------------------------------------------- household things, drawn flat
def knit(x, y, w, h):
    """a patch of thick knitted jumper"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{JUMPER}" stroke="{C.INK}" stroke-width="0.4"/>'
    for j in range(int(h / 2.6)):
        yy = y + 1.4 + j * 2.6
        for i in range(int(w / 2.4)):
            xx = x + 1.2 + i * 2.4
            o += f'<path d="M{xx:.2f},{yy:.2f} l0.6,1.2 l0.6,-1.2" fill="none" stroke="{JUMPER_D}" stroke-width="0.3"/>'
    return o


def shirt(x, y, w, h):
    """a patch of plain T-shirt"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{SHIRT}" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<path d="M{x + 2:.2f},{y + h * 0.3:.2f} q{w * 0.2:.2f},-1 {w * 0.4:.2f},0.4" fill="none" stroke="{SHIRT_D}" stroke-width="0.3"/>')


def chair(x, base, s=1.0, col=WOOD):
    """a steady kitchen chair seen from the side, its seat front at x"""
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s:.3f})" stroke="{C.INK}" stroke-width="{0.45 / s:.3f}" stroke-linejoin="round">'
            f'<rect x="0" y="-9" width="10" height="1.6" fill="{col}"/><rect x="8.6" y="-20" width="1.6" height="12" fill="{col}"/>'
            f'<rect x="0.4" y="-7.4" width="1.4" height="7.4" fill="{col}"/><rect x="8.6" y="-7.4" width="1.4" height="7.4" fill="{col}"/></g>')


def clock(cx, cy, r, sweep_s=None, hand_s=0, ticks=12):
    """a clock or timer face; sweep_s shades the part of the dial from 0 to that many seconds (one turn = 60 s)"""
    o = f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    if sweep_s:
        a = math.radians(sweep_s * 6 - 90)
        x1, y1 = cx + r * 0.92 * math.cos(a), cy + r * 0.92 * math.sin(a)
        o += f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy - r * 0.92:.2f} A{r * 0.92:.2f},{r * 0.92:.2f} 0 {1 if sweep_s > 30 else 0},1 {x1:.2f},{y1:.2f} Z" fill="#ffe08a" stroke="none"/>'
    for i in range(ticks):
        a = math.radians(i * 360 / ticks)
        o += f'<path d="M{cx + r * 0.8 * math.sin(a):.2f},{cy - r * 0.8 * math.cos(a):.2f} L{cx + r * 0.95 * math.sin(a):.2f},{cy - r * 0.95 * math.cos(a):.2f}" stroke="{C.INK}" stroke-width="0.3"/>'
    a = math.radians(hand_s * 6)
    o += f'<path d="M{cx:.2f},{cy:.2f} L{cx + r * 0.75 * math.sin(a):.2f},{cy - r * 0.75 * math.cos(a):.2f}" stroke="{C.CORAL}" stroke-width="0.6" stroke-linecap="round"/>'
    o += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.6" fill="{C.INK}"/>'
    return o


def foot(x, y, s=1.0):
    """a bare foot seen from the side, toes to the right, the heel at (x, y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.3f})" stroke="{C.INK}" stroke-width="{0.4 / s:.3f}" stroke-linejoin="round">'
            f'<path d="M0,0 L0,-9 Q1,-11 3,-11 L4,-11 L4.5,-5 Q9,-4 12.5,-2.6 Q14,-1.6 13.4,0 Z" fill="{C.SKIN}"/>'
            f'<path d="M0,0 H14" stroke-width="{0.6 / s:.3f}"/></g>')


# ---------------------------------------------------------------- cups (CAD)
def cup_back(name, at=(0, 0, 0), spin=0.0):
    """a cup lying hollow side down, its flat back with the socket up (part z -> world -z)"""
    return C.Item(name, rots=[("x", 180), ("z", spin)], at=at)


def cup_up(name, at=(0, 0, 0)):
    """a cup with its hollow side up, as printed"""
    return C.Item(name, at=at)


def cup_side(name, facing="+x", at=(0, 0, 0)):
    """a cup on its side, its hollow side facing +x or -x (world)"""
    return C.Item(name, rots=[("y", 90 if facing == "+x" else -90)], at=at)


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 17.0
    body = ""
    x = 0.5
    for name, word, size, mark in (("heart_cup", "heart cup", O["heart_cup_across_mm"], "bigger, ring groove"),
                                   ("ear_cup", "ear cup", O["ear_cup_across_mm"], "smaller, plain side")):
        s0 = None
        for it, view in ((cup_up(name), (52, -28)), (cup_back(name), BACK)):
            bw = 22.0 if name == "heart_cup" else 18.0
            Fr = C.frame([it], view, (x, 0.6, bw, 15.8 * (1.0 if name == "heart_cup" else 0.8) + (0 if name == "heart_cup" else 3.2)), pad=0.02)
            body += Fr.draw(lw=0.28)
            if view != BACK:      # the hollow's edge: the rim's inner rounding has no crease line
                body += C.ring(Fr, it, size / 2 - 5.0 + 1.2, 23.8)
            x += bw + 1.0
        body += label(x + 0.5, 5.0, f"×1 {word}", anchor="start", halo=False, weight=800)
        body += label(x + 0.5, 9.8, f"{size:.0f} mm across", anchor="start", halo=False, weight=600)
        body += label(x + 0.5, 14.6, mark, anchor="start", halo=False, weight=600)
        x += 48.0
    save("bom.svg", W, H, body, "What you need: the two printed parts from the CAD, each drawn twice, hollow side up and flat "
         "back with the tube hole up. The heart cup: 50 mm across, bigger, with one ring groove round its side. The ear cup: "
         "40 mm across, smaller, with a plain side. Each is named in words beside it.", page=2, kind="bom",
         parts_in_state=["heart_cup", "ear_cup"], parts_drawn=["heart_cup", "ear_cup"],
         new_parts=[{"id": "heart_cup", "qty": 1}, {"id": "ear_cup", "qty": 1}], arrows=[], shows_answer=False,
         hides="no person, no beat marks")


# ================================================================ guess cards (page 6) and their strip (page 8)
CW, CH = 56.0, 28.0
KIND = {"slower": (C.CORAL, "down"), "same": (C.LEAF, "eq"), "faster": (C.SKY, "up")}
WORD = {"slower": "slower", "same": "the same", "faster": "faster"}


def symbol(kind, cx, cy, s):
    col, shape = KIND[kind]
    if shape == "up":
        return C.arrow(cx, cy + 8 * s, cx, cy - 8 * s, w=2.4 * s, hs=6.0 * s, colour=col, halo=False)
    if shape == "down":
        return C.arrow(cx, cy - 8 * s, cx, cy + 8 * s, w=2.4 * s, hs=6.0 * s, colour=col, halo=False)
    return (f'<rect x="{cx - 9 * s:.2f}" y="{cy - 4.4 * s:.2f}" width="{18 * s:.2f}" height="{2.8 * s:.2f}" rx="{0.6 * s:.2f}" fill="{col}"/>'
            f'<rect x="{cx - 9 * s:.2f}" y="{cy + 1.6 * s:.2f}" width="{18 * s:.2f}" height="{2.8 * s:.2f}" rx="{0.6 * s:.2f}" fill="{col}"/>')


def card_body(kind, w=CW, h=CH):
    o = f'<rect x="0.4" y="0.4" width="{w - 0.8:.2f}" height="{h - 0.8:.2f}" rx="2.4" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.5"/>'
    o += symbol(kind, w / 2, (h - 6.0) / 2 + 0.6, h / 30.0)
    return o + label(w / 2, h - 2.6, WORD[kind], halo=False, weight=800)


def cards():
    for kind, alt in (("slower", "Guess card slower: an arrow pointing down and the word slower."),
                      ("same", "Guess card the same: an equals sign and the words the same."),
                      ("faster", "Guess card faster: an arrow pointing up and the word faster.")):
        save(f"card-{kind}.svg", CW, CH, card_body(kind), alt + " No heart and no beat marks.", page=6, kind="guess",
             parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="one option of three; no heart, no beat marks")


def card_strip():
    W, H = 182.0, 16.0
    body = ""
    for i, kind in enumerate(("slower", "same", "faster")):
        x0 = 12.0 + i * 56.0
        body += f'<rect x="{x0:.2f}" y="0.5" width="46" height="15" rx="2.0" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.5"/>'
        body += symbol(kind, x0 + 9.0, 8.0, 0.58)
        body += label(x0 + 18.0, 9.4, WORD[kind], anchor="start", halo=False, weight=800)
    save("cards-strip.svg", W, H, body, "Your three guess cards again, small: slower (an arrow down), the same (an equals sign) and "
         "faster (an arrow up), each with its word.", page=8, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="the three options only; no heart, no beat marks")


# ================================================================ page 7: build the listener (56 x 24 each)
SW, SH = 56.0, 24.0


def tube_into(Fr, it, part, length=16.0, bend=(1, -1), od=None, at_mouth=False):
    """the tube's end, straight along the socket axis above the mouth (at_mouth: pushed in until it stops: the band
    ends at the mouth), bending away; returns (svg, tip point, mouth point)"""
    od = od or O["tube_out_hi"]
    mouth = Fr.w(it.pt(C.feat(part, "socket_mouth")))
    ax = it.dir([0, 0, -1])                     # out of the socket
    away = Fr.w(it.pt(C.feat(part, "socket_mouth") + [0, 0, -length]))
    gap0 = 0.0 if at_mouth else 4.0
    L = math.hypot(away[0] - mouth[0], away[1] - mouth[1]) or 1.0
    ux, uy = (away[0] - mouth[0]) / L, (away[1] - mouth[1]) / L
    end = (mouth[0] + ux * gap0, mouth[1] + uy * gap0)
    pts = [end, (end[0] + ux * L * 0.5, end[1] + uy * L * 0.5), (end[0] + ux * L + bend[0] * 6, end[1] + uy * L + bend[1] * 2),
           (end[0] + ux * L + bend[0] * 16, end[1] + uy * L + bend[1] * 1)]
    return C.tube_path(pts, od * Fr.s), end, mouth, (ux, uy)


def step1():
    it = cup_back("heart_cup")
    Fr = C.frame([it], BACK, (1.0, 6.0, 30.0, 17.5), pad=0.02)
    mouth = Fr.w(it.pt(C.feat("heart_cup", "socket_mouth")))
    od = O["tube_out_hi"] * Fr.s
    end = (mouth[0], mouth[1] - 4.2)
    body = Fr.draw(lw=0.3) + C.tube_path([end, (end[0], end[1] - 3.0), (end[0] + 6.0, end[1] - 6.0), (54.0, end[1] - 6.5)], od)
    tip = (mouth[0] + od * 0.5 + 1.6, mouth[1] - 0.2)
    body += C.arrow(tip[0], tip[1] - 7.0, tip[0], tip[1], w=0.7, hs=2.2)
    body += label(55.0, 15.6, "×1 heart cup", anchor="end", halo=False, weight=800)
    body += label(55.0, 21.2, "until it stops", anchor="end", halo=False, weight=600)
    save("step-1.svg", SW, SH, body, "Step 1: the heart cup (CAD, bigger, with its ring groove) lies hollow side down, its flat "
         "back up. One end of the tube points down into the small hole in the middle of the back; an arrow shows it going in, "
         "until it stops.", page=7, kind="build", step="1", parts_in_state=["heart_cup"], parts_drawn=["heart_cup"],
         new_parts=[{"id": "heart_cup", "qty": 1}, {"id": "tube", "qty": 1}],
         arrows=[{"target": "heart_cup.socket_mouth", "tip_gap_mm": gap(tip, mouth)}],
         shows_answer=False, hides="no person, no sound")


def step2():
    h = cup_back("heart_cup")
    e = cup_back("ear_cup", at=(85, 0, 0))
    Fr = C.frame([h, e], BACK, (0.5, 7.0, 55.0, 16.5), pad=0.02)
    hm = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    em = Fr.w(e.pt(C.feat("ear_cup", "socket_mouth")))
    od = O["tube_out_hi"] * Fr.s
    end = (em[0], em[1] - 4.0)
    body = Fr.draw(lw=0.3)
    body += C.tube_path([hm, (hm[0], hm[1] - 4.0), (hm[0] + 6.0, 2.6), (end[0] - 6.0, 2.6), (end[0], end[1] - 2.5), end], od)
    tip = (em[0] - od * 0.5 - 1.6, em[1] - 0.2)
    body += C.arrow(tip[0], tip[1] - 7.0, tip[0], tip[1], w=0.7, hs=2.2)
    body += label(55.0, 23.2, "×1 ear cup", anchor="end", halo=True, weight=800)
    body += label(1.0, 23.2, "heart cup", anchor="start", halo=True, weight=600)
    save("step-2.svg", SW, SH, body, "Step 2: the heart cup (CAD) on the left, the tube already pushed into its back. The other "
         "end of the tube points down into the small hole in the back of the ear cup (CAD, smaller, plain side); an arrow "
         "shows it going in.", page=7, kind="build", step="2", parts_in_state=["heart_cup", "ear_cup"],
         parts_drawn=["heart_cup", "ear_cup"], new_parts=[{"id": "ear_cup", "qty": 1}],
         arrows=[{"target": "ear_cup.socket_mouth", "tip_gap_mm": gap(tip, em)}],
         shows_answer=False, hides="no person, no sound")


def step3():
    h = cup_side("heart_cup", "-x", at=(-30, 0, 0))
    e = cup_side("ear_cup", "+x", at=(30, 0, 0))
    Fr = C.frame([h, e], SIDE, (6.0, 1.5, 44.0, 17.0), pad=0.02)
    hm = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    em = Fr.w(e.pt(C.feat("ear_cup", "socket_mouth")))
    body = C.tube_path([hm, ((hm[0] + em[0]) / 2, hm[1] + 3.5), em], O["tube_out_hi"] * Fr.s, cap=False) + Fr.draw(lw=0.3)
    hl = Fr.w(h.pt(C.feat("heart_cup", "rim")))
    el = Fr.w(e.pt(C.feat("ear_cup", "rim")))
    hx = min(Fr.w(h.pt([0, 0, 24]))[0], hl[0])
    ex = max(Fr.w(e.pt([0, 0, 24]))[0], el[0])
    ya = Fr.w(h.pt([0, 0, 12]))[1]
    body += C.arrow(hx - 0.2, ya, hx - 5.2, ya, w=0.7, hs=2.0) + C.arrow(ex + 0.2, ya, ex + 5.2, ya, w=0.7, hs=2.0)
    body += label(28.0, 22.8, "they stay on", halo=True, weight=600)
    hs_ = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    save("step-3.svg", SW, SH, body, "Step 3: the heart cup and the ear cup (CAD) on the two ends of the tube, seen from the side. "
         "Two small arrows pull gently outwards, one on each cup: they stay on.", page=7, kind="build", step="3",
         parts_in_state=["heart_cup", "ear_cup"], parts_drawn=["heart_cup", "ear_cup"], new_parts=[],
         no_new_parts_reason="a check: tug the parts already fitted",
         arrows=[{"target": "heart_cup.rim", "tip_gap_mm": 0.2}, {"target": "ear_cup.rim", "tip_gap_mm": 0.2}],
         shows_answer=False, hides="no person, no sound")


def ear(x, y, s=1.0):
    """the side of a head seen from above (a skin band) with the outer ear standing out of it to the right; the band
    runs up and down at x; nothing is drawn of the ear canal"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.3f})" stroke="{C.INK}" stroke-width="{0.45 / s:.3f}" stroke-linejoin="round">'
            f'<path d="M-14,-12 Q-2,-12 0,-6 L0,10 Q-2,13 -14,13 Z" fill="{C.SKIN}"/>'
            f'<path d="M0,-4 Q5,-5 7,-1 Q8,3 4,6 Q2,7 0,6 Z" fill="{C.SKIN}"/>'
            f'<path d="M1.6,-2 Q4.6,-2 5,1 Q4.4,3.6 2,4" fill="none" stroke="{C.SKIN_D}" stroke-width="{0.5 / s:.3f}"/></g>')


def step4():
    e = cup_side("ear_cup", "-x")
    Fr = C.frame([e], (88, -90), (24.0, 1.0, 24.0, 18.0), pad=0.02)     # from above: the cup's axis left-right
    rim = Fr.w(e.pt(C.feat("ear_cup", "rim")))
    rx = min(Fr.w(e.pt([0, 20, 24]))[0], Fr.w(e.pt([0, -20, 24]))[0], rim[0])
    cy = Fr.w(e.pt([0, 0, 12]))[1]
    body = ear(rx - 7.2, cy, 1.0)
    body += Fr.draw(lw=0.3)
    m = Fr.w(e.pt(C.feat("ear_cup", "socket_mouth")))
    body += C.tube_path([m, (m[0] + 4, m[1]), (m[0] + 7, m[1] + 5), (m[0] + 7.5, 21.0)], O["tube_out_hi"] * Fr.s)
    body += label(1.0, 4.0, "outside the ear", anchor="start", halo=True, weight=700)
    body += label(36.0, 23.0, "ear cup", halo=True, weight=600)
    save("step-4.svg", SW, SH, body, "Step 4, seen from above: the side of a head with the outer ear standing out of it. The ear "
         "cup (CAD), hollow side towards the ear, rests against the outside of the ear; the tube hangs down from its back. "
         "Nothing goes into the ear.", page=7, kind="try", step="4", parts_in_state=["heart_cup", "ear_cup"],
         parts_drawn=["ear_cup"], omitted_named_in_caption=["heart_cup"], arrows=[], shows_answer=False,
         hides="no person, no sound; the heart cup is off the picture (the caption names the ear cup only)")


def step5():
    h = cup_side("heart_cup", "-x")
    Fr = C.frame([h], (10, -90), (14.0, 2.0, 24.0, 20.0), pad=0.02)
    rx = Fr.w(h.pt([0, 0, 24]))[0]
    body = knit(1.0, 1.0, rx - 0.6, 22.0)
    body += Fr.draw(lw=0.3)
    m = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    body += C.tube_path([m, (m[0] + 5, m[1]), (m[0] + 9, m[1] - 3), (55.0, m[1] - 8)], O["tube_out_hi"] * Fr.s)
    body += C.hand(m[0] + 2.0, m[1] + 6.5, s=0.8, ang=10)
    body += label(7.6, 22.6, "jumper", halo=True, weight=700) + qmark(48.0, 20.5, 6.0)
    save("step-5.svg", SW, SH, body, "Step 5, Try it: a hand holds the heart cup (CAD) on its side, hollow side against a thick "
         "knitted jumper; the tube leaves its back. A question mark: what do you hear?", page=7, kind="try", step="5",
         parts_in_state=["heart_cup", "ear_cup"], parts_drawn=["heart_cup"], omitted_named_in_caption=["ear_cup"],
         arrows=[], shows_answer=False, hides="no sound marks: the question mark only")


def step6():
    h = cup_back("heart_cup")
    Fr = C.frame([h], (60, -20), (14.0, 3.0, 26.0, 18.0), pad=0.02)
    body = shirt(1.0, 1.0, 54.0, 22.0) + Fr.draw(lw=0.3)
    m = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    body += C.tube_path([m, (m[0] + 1, m[1] - 4), (m[0] + 6, m[1] - 8), (m[0] + 12, m[1] - 9.5)], O["tube_out_hi"] * Fr.s)
    cx, cy = Fr.w(h.pt([0, 0, 12]))
    R = 15.5
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        body += C.arrow(cx + dx * (R - 4.0), cy + dy * (R * 0.62 - 3.0), cx + dx * R, cy + dy * R * 0.62, w=0.7, hs=2.0)
    body += label(48.0, 21.6, "T-shirt", halo=True, weight=700) + qmark(48.0, 10.5, 6.0)
    save("step-6.svg", SW, SH, body, "Step 6: the heart cup (CAD), seen from its back, lies flat on a T-shirt; four small arrows: "
         "up, down, left, right, and a question mark. It does not show where the best spot is.", page=7, kind="try",
         step="6", parts_in_state=["heart_cup", "ear_cup"], parts_drawn=["heart_cup"], omitted_named_in_caption=["ear_cup"],
         arrows=[], shows_answer=False, hides="the best spot is not marked: four arrows and a question mark")


# ================================================================ page 8: count sitting still (33 x 20 each)
TW, TH = 33.0, 20.0


def step7():
    body = chair(4.0, 17.0, 1.05) + clock(25.0, 8.5, 6.4, sweep_s=None, hand_s=0)
    body += label(25.0, 19.0, "2 min", halo=False, weight=800)
    save("step-7.svg", TW, TH, body, "Step 7: an empty steady chair and a clock: sit still for 2 minutes.", page=8, kind="try",
         step="7", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="no person, no count")


def step8():
    h = cup_back("heart_cup")
    Fr = C.frame([h], (60, -20), (6.0, 1.5, 20.0, 15.0), pad=0.02)
    body = shirt(0.8, 0.8, 31.4, 18.4) + Fr.draw(lw=0.28)
    m = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    body += C.tube_path([m, (m[0] + 1, m[1] - 3), (m[0] + 5, m[1] - 6), (32.0, m[1] - 7.5)], O["tube_out_hi"] * Fr.s)
    body += label(16.5, 18.6, "your best spot", halo=True, weight=600)
    save("step-8.svg", TW, TH, body, "Step 8: the heart cup (CAD) flat on a T-shirt, on your best spot, the tube leaving its back.",
         page=8, kind="try", step="8", parts_in_state=["heart_cup", "ear_cup"], parts_drawn=["heart_cup"],
         omitted_named_in_caption=["ear_cup"], arrows=[], shows_answer=False, hides="no sound marks, no count")


def step9():
    body = foot(9.0, 16.0, 1.15)
    body += C.arrow(20.5, 2.0, 20.5, 7.6, w=0.7, hs=2.0)
    body += f'<path d="M2,16.4 H31" stroke="{C.INK}" stroke-width="0.5"/>'
    body += label(16.5, 19.6, "one tap", halo=False, weight=700)
    body += label(31.5, 5.4, "Go!", anchor="end", halo=False, weight=800)
    save("step-9.svg", TW, TH, body, "Step 9: a bare foot on the floor, its toes tapping once: an arrow down over the toes. Go!",
         page=8, kind="try", step="9", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="one tap only: no row of taps, no count")


def step10():
    body = clock(10.0, 9.0, 7.6, sweep_s=15, hand_s=15)
    body += label(19.5, 7.0, "15 s", anchor="start", halo=False, weight=800)
    body += label(19.5, 12.6, "Stop!", anchor="start", halo=False, weight=800)
    save("step-10.svg", TW, TH, body, "Step 10: a clock face; the hand has gone a quarter of the way round, the first 15 seconds "
         "shaded. Stop!", page=8, kind="try", step="10", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the time only, no count")


def step11():
    body = ""
    for i in range(3):
        cx = 6.0 + i * 10.5
        body += clock(cx, 7.0, 4.2, sweep_s=15, hand_s=15, ticks=4)
        body += C.text(cx, 16.0, str(i + 1), size=LAB, weight=800)
    body += label(16.5, 19.8, "3 counts", halo=False, weight=700)
    save("step-11.svg", TW, TH, body, "Step 11: three small clock faces, each with its first 15 seconds shaded, numbered 1, 2, 3: "
         "three counts.", page=8, kind="try", step="11", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the three counts are not written")


# ================================================================ page 9: the move picture (89 x 14)
def move():
    W, H = 89.0, 14.0
    body = ""
    # dance: two feet stepping
    body += foot(1.0, 9.6, 0.42) + foot(7.6, 8.0, 0.42)
    body += label(6.5, 13.4, "dance", halo=False, weight=700, size=LAB)
    # march: a knee up (a leg from the side)
    lx = 25.0
    leg = f"M{lx:.2f},0.8 L{lx:.2f},9.4 M{lx:.2f},0.8 L{lx + 4.2:.2f},3.6 L{lx + 4.2:.2f},7.2"
    body += (f'<path d="{leg}" fill="none" stroke="{C.INK}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="{leg}" fill="none" stroke="{C.SKIN}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>')
    body += label(lx + 2.0, 13.4, "march", halo=False, weight=700)
    # arm dance: a steady chair with two arms up beside it
    ax = 40.5
    body += chair(ax, 9.6, 0.62)
    arms = f"M{ax + 10.5:.2f},6 L{ax + 12.5:.2f},0.8 M{ax + 13.5:.2f},6 L{ax + 15.5:.2f},0.8"
    body += (f'<path d="{arms}" stroke="{C.INK}" stroke-width="1.7" stroke-linecap="round"/><path d="{arms}" stroke="{C.SKIN}" stroke-width="0.9" stroke-linecap="round"/>')
    body += label(ax + 7.0, 13.4, "arm dance", halo=False, weight=700)
    # the grown-up holds the listener ready, the chair empty; then a chair and a 3-minute clock
    body += f'<path d="M60.5,0.5 V13.5" stroke="{C.MIST}" stroke-width="0.3" stroke-dasharray="1 0.8"/>'
    body += chair(63.0, 10.0, 0.6) + clock(80.5, 5.4, 4.6, sweep_s=None, hand_s=0)
    body += label(75.0, 13.4, "sit 3 min", halo=False, weight=700)
    save("move.svg", W, H, body, "The move: two bare feet stepping (dance), a leg with its knee up (march), a steady chair with "
         "two arms up beside it (arm dance). Then an empty chair and a clock: sit still for 3 minutes. No person, no beat "
         "marks.", page=9, kind="try", step="12", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="no body moving fast, no beat marks, no count")


# ================================================================ page 9: one small picture beside every step (fix-r8-BI-4-r1, D r1 #2)
SI_W, SI_H = 16.0, 9.6       # printed size (16 mm column); drawn on a 30 x 18 grid and scaled (labels added at full size after)


def _si_move(q=False):
    o = foot(2.0, 15.0, 0.36) + foot(7.4, 13.6, 0.36)
    lx = 17.0
    leg = f"M{lx:.2f},7.0 L{lx:.2f},15.0 M{lx:.2f},7.0 L{lx + 3.6:.2f},9.4 L{lx + 3.6:.2f},12.6"
    o += (f'<path d="{leg}" fill="none" stroke="{C.INK}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="{leg}" fill="none" stroke="{C.SKIN}" stroke-width="1.0" stroke-linecap="round" stroke-linejoin="round"/>')
    o += chair(22.0, 15.0, 0.5)
    arms = "M27.6,11.6 L28.8,7.4 M29.4,11.6 L30.0,7.4"
    o += (f'<path d="{arms}" stroke="{C.INK}" stroke-width="1.5" stroke-linecap="round"/><path d="{arms}" stroke="{C.SKIN}" stroke-width="0.8" stroke-linecap="round"/>')
    if q:
        o += qmark(15.0, 5.0, 5.0)
    return o


def _si_cups():
    h = cup_back("heart_cup")
    Fr = C.frame([h], (60, -20), (1.0, 3.0, 13.0, 11.0), pad=0.02)
    o = shirt(0.4, 2.0, 15.0, 14.0) + Fr.draw(lw=0.3)
    m = Fr.w(h.pt(C.feat("heart_cup", "socket_mouth")))
    e = cup_side("ear_cup", "-x")
    Fe = C.frame([e], (88, -90), (22.0, 4.5, 7.0, 9.0), pad=0.02)
    rim = Fe.w(e.pt(C.feat("ear_cup", "rim")))
    cy = Fe.w(e.pt([0, 0, 12]))[1]
    o += ear(min(rim[0], 22.0) - 3.6, cy, 0.55) + Fe.draw(lw=0.3)
    me = Fe.w(e.pt(C.feat("ear_cup", "socket_mouth")))
    o += C.tube_path([m, (m[0] + 3, m[1] - 2), (me[0] - 1, me[1] + 4), me], O["tube_out_hi"] * Fr.s)
    return o


def _si_hold(handover=False):
    o = chair(2.0, 17.0, 1.0)
    hx, hy = 21.0, 8.0
    hc = cup_back("heart_cup")
    Fh = C.frame([hc], (60, -20), (hx - 5.0, hy - 3.5, 8.0, 6.5), pad=0.02)
    o += Fh.draw(lw=0.3)
    mh = Fh.w(hc.pt(C.feat("heart_cup", "socket_mouth")))
    o += C.tube_path([mh, (mh[0] + 3, mh[1] + 3), (hx + 6, hy + 5), (hx + 8, hy - 1)], O["tube_out_hi"] * Fh.s)
    o += C.hand(hx, hy + 5.0, s=0.7, ang=0)
    if handover:
        o += curved(hx - 6.0, hy + 7.0, 12.5, 7.0, bend=0.3, w=0.8, hs=2.0)
    return o


def _si_tap():
    return (foot(4.0, 16.0, 0.95) + C.arrow(16.5, 3.0, 16.5, 8.6, w=0.8, hs=2.0)
            + f'<path d="M1,16.4 H29" stroke="{C.INK}" stroke-width="0.5"/>')


def step_icons():
    lab = lambda x, y, t: label(x, y, t, anchor="start", halo=True, weight=800)
    icons = {
        12: (_si_move(), "?", "Step 12: two bare feet stepping, a leg with its knee up, a steady chair with two arms up, and a question mark: choose your move."),
        13: (_si_cups(), "", "Step 13: the heart cup (CAD) flat on a T-shirt, the tube running to the ear cup (CAD), which rests on the outside of an ear: both cups on, fast."),
        14: (_si_hold(), "", "Step 14: an empty steady chair; a grown-up's hand holds the listener ready beside it."),
        15: (_si_move() + clock(25.0, 4.6, 3.6, sweep_s=None, hand_s=0), "", "Step 15: two bare feet stepping, a leg with its knee up, a chair with two arms up, and a clock: move for 1 minute."),
        16: (_si_hold(handover=True), "", "Step 16: the grown-up's hand holds the listener; an arrow goes to the chair: sit down, take the listener."),
        17: (_si_cups(), "", "Step 17: the heart cup (CAD) on the T-shirt, the ear cup (CAD) outside the ear, as in step 13: both cups on again, fast."),
        18: (_si_tap(), "Go!", "Step 18: a bare foot, an arrow down over the toes: Go!, tap once for each beat."),
        19: (clock(15.0, 9.0, 8.4, sweep_s=15, hand_s=15), "", "Step 19: a clock, the first 15 seconds shaded: Stop!, say your count."),
        20: (chair(3.0, 17.0, 1.0) + clock(22.0, 9.0, 7.0, sweep_s=None, hand_s=0), "", "Step 20: an empty steady chair and a clock: sit still for 3 minutes."),
        21: (_si_tap() + clock(25.0, 4.6, 3.6, sweep_s=15, hand_s=15), "", "Step 21: a bare foot tapping and a clock with its first 15 seconds shaded: tap from Go! to Stop!"),
    }
    for n, (art, word, alt) in icons.items():
        body = f'<g transform="scale({SI_W / 30.0:.4f})">{art}</g>'
        if word:
            body += lab(SI_W - lab_w(word) - 0.3, 3.9 if word == "?" else 7.6, word)
        parts = ["heart_cup", "ear_cup"] if n in (13, 17) else (["heart_cup"] if n in (14, 16) else [])
        save(f"move-{n}.svg", SI_W, SI_H, body, alt + " No person, no beat marks, no count.", page=9, kind="try", step=str(n),
             parts_in_state=["heart_cup", "ear_cup"] if parts else [], parts_drawn=parts,
             omitted_named_in_caption=(["ear_cup"] if n in (14, 16) else []), arrows=[], shows_answer=False,
             hides="no body moving fast, no beat marks, no count")


# ================================================================ page 10: the empty graph (90 x 56)
def graph():
    W, H = 90.0, 56.0
    x0, y0, x1, y1 = 9.0, 6.5, 89.0, 26.0
    body = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    for k in range(0, 11):
        y = y1 - (y1 - y0) * k / 10
        body += poly([(x0, y), (x1, y)], "#8d959f" if k % 2 == 0 else "#d4d8dd", 0.3)
        if k % 2 == 0:
            body += C.text(x0 - 1.2, y + 1.3, str(k * 5), size=LAB, anchor="end", weight=600)
    cols = ["sitting still", "just after", "after 1 minute|of sitting", "after 2 minutes|of sitting", "after 3 minutes|of sitting"]
    for i, c in enumerate(cols):
        x = x0 + (x1 - x0) * (i + 0.5) / 5
        body += poly([(x, y0), (x, y1)], "#aab1ba", 0.3)
    # the column words below, turned (read from the bottom up), two lines each, so they never touch
    for i, c in enumerate(cols):
        x = x0 + (x1 - x0) * (i + 0.5) / 5
        lines = [s.strip() for s in tr(c).split("|")]
        g = ""
        for j, ln in enumerate(lines):
            g += C.text(0, (j - (len(lines) - 1) / 2) * LAB * 1.1 + LAB * 0.35, ln, size=LAB, anchor="end", weight=600)
        body += f'<g transform="translate({x:.2f},{y1 + 1.2:.2f}) rotate(-90)">{g}</g>'
    body += label(0.5, 3.6, "beats in 15 seconds", anchor="start", halo=False, weight=700)
    save("graph.svg", W, H, body, "An empty graph: beats in 15 seconds up the side, 0 to 50 with a line every 5; along the bottom "
         "sitting still, just after, after 1 minute of sitting, after 2 minutes of sitting, after 3 minutes of sitting. "
         "No dot drawn.", page=10, kind="logbook", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="empty")


# ================================================================ page 13: the science contrast (after the reveal)
def body_outline(x, base, h, pose):
    """a plain body outline (not a story character): pose 'sit' on a chair or 'dance' with arms and a knee up; the heart
    near the middle of the chest, a little to the body's own left (the reader's right, the body faces us)"""
    k = h / 60.0
    o = [f'<g transform="translate({x:.2f},{base:.2f}) scale({k:.3f})" fill="#ffffff" stroke="{C.INK}" stroke-width="{0.5 / k:.3f}" stroke-linejoin="round" stroke-linecap="round">']
    o.append('<circle cx="0" cy="-52" r="6.5"/>')
    o.append('<path d="M-8,-44 Q0,-46 8,-44 L7,-22 L-7,-22 Z"/>')
    if pose == "sit":
        o.append(f'<path d="M-6,-22 L-6,-14 L-6,0 M6,-22 L6,-14 L6,0" fill="none" stroke-width="{2.6 / k:.3f}"/>')
        o.append(f'<path d="M-8,-42 L-11,-26 M8,-42 L11,-26" fill="none" stroke-width="{2.4 / k:.3f}"/>')
        o.append(f'<rect x="-12" y="-22" width="24" height="3" fill="{WOOD}"/><path d="M-11,-19 V0 M11,-19 V0" stroke-width="{1.2 / k:.3f}"/>')
    else:
        o.append(f'<path d="M-6,-22 L-7,-10 L-8,0 M6,-22 L13,-14 L10,-6" fill="none" stroke-width="{2.6 / k:.3f}"/>')
        o.append(f'<path d="M-8,-42 L-16,-56 M8,-42 L16,-56" fill="none" stroke-width="{2.4 / k:.3f}"/>')
    o.append(f'<path d="M1.2,-36.5 c0,-2.6 3.6,-2.6 3.6,0 c0,-2.6 3.6,-2.6 3.6,0 c0,2.4 -3.6,4.4 -3.6,5.6 c0,-1.2 -3.6,-3.2 -3.6,-5.6 Z" '
             f'transform="translate(-3.2,0)" fill="{C.CORAL}" stroke-width="{0.35 / k:.3f}"/>')
    o.append("</g>")
    return "".join(o)


def beat_marks(x, y, n, w):
    """a row of n short beat marks (pairs: lub-dub) in w mm"""
    o = ""
    for i in range(n):
        xx = x + (i + 0.5) * w / n
        o += f'<path d="M{xx - 0.7:.2f},{y:.2f} v-3.2 M{xx + 0.7:.2f},{y:.2f} v-2.2" stroke="{C.CORAL}" stroke-width="0.6" stroke-linecap="round"/>'
    return o


def contrast():
    W, H = 168.0, 42.0
    body = body_outline(28.0, 40.0, 36.0, "sit") + body_outline(112.0, 40.0, 36.0, "dance")
    body += beat_marks(44.0, 16.0, 4, 30.0) + beat_marks(128.0, 16.0, 9, 38.0)
    body += label(59.0, 24.0, "sitting still", halo=False) + label(147.0, 24.0, "just after a dance", halo=False)
    body += label(59.0, 30.0, "fewer beats", halo=False, weight=600) + label(147.0, 30.0, "more beats", halo=False, weight=600)
    hx = 28.0 + (1.2 + 1.8 - 3.2) * 36 / 60
    body += poly([(hx + 1.0, 18.6), (hx + 9.0, 36.0)], C.INK, 0.35) + label(hx + 10.0, 39.6, "heart", anchor="start", halo=False, weight=600)
    save("contrast-hearts.svg", W, H, body, "Two plain body outlines with the heart drawn near the middle of the chest, a little to "
         "the body's own left. Left: sitting still on a chair, a short row of few beat marks, words sitting still, fewer beats. "
         "Right: dancing, arms up, a long row of many beat marks, words just after a dance, more beats.", page=13,
         kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True, hides="after the reveal page")


# ================================================================ page 14: follow the tube (maze)
def activity():
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import activities as A
    import comic
    hfile, efile = F("cad-heart.svg"), F("cad-ear.svg")

    def img(path):
        def f(cx, cy, s, rot=0.0):
            m, w_, h_ = comic.nest_svg(path, 0, 0, w=s)
            return f'<g transform="translate({cx - w_ / 2:.2f},{cy - h_ / 2:.2f})">{m}</g>'
        return f
    cell = min((182.0 - 2 * (12.0 + 8) - 2) / 13, (27.0 - 4) / 3)
    gx1 = (182.0 + 13 * cell) / 2          # right edge of the maze grid (same sums as tools/activities.maze)
    hw = cell * 0.27

    def ear_end(cx, cy, s, rot=0.0):        # fix-r8-BI-4-r1 (D r1 #1): the exit tube runs on into the ear cup
        x1 = cx - s / 2 + 2.0
        tube = (f'<rect x="{gx1 - 0.6:.2f}" y="{cy - hw + 0.45:.2f}" width="{x1 - gx1 + 0.6:.2f}" height="{2 * hw - 0.9:.2f}" '
                f'fill="{C.PAPER}"/><path d="M{gx1 - 0.6:.2f},{cy - hw:.2f} H{x1:.2f} M{gx1 - 0.6:.2f},{cy + hw:.2f} H{x1:.2f}" '
                f'stroke="{C.INK}" stroke-width="0.9" fill="none"/>')
        return tube + img(efile)(cx, cy, s, rot)
    A.maze(F("activity.svg"), cols=13, rows=3, seed=30, w=182.0, h=27.0, theme="pipes", start_icon=img(hfile),
           end_icon=ear_end, key=False, start_label=tr("heart cup"), end_label=tr("ear cup"), title="Follow the tube",
           task="follow the tube from the heart cup to the ear cup", icon_size=12.0)


ALL = ["bom", "cards", "card_strip", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9",
       "step10", "step11", "step_icons", "graph", "contrast"]


def main():
    only = sys.argv[1:]
    for n in ALL:
        if not only or n in only:
            globals()[n]()
    if only and os.path.exists(F("figures.json")):
        old = [e for e in json.load(open(F("figures.json"))) if e["file"] not in {m["file"] for m in MAN}]
        man = sorted(old + MAN, key=lambda e: e.get("page") or 0)
    else:
        man = MAN
    json.dump(man, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
