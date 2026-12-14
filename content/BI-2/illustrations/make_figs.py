#!/usr/bin/env python3
"""BI-2 technical figures (stage 3, s3-r7-BI-2): the parts tray (page 2), the three guess cards (pages 6 and 8), day-1
steps 1-7 and how a bean lies (page 7), steps 8-11 (page 8), steps 12-15 (page 9), the empty growth graph (page 10) and
the science contrast (page 13, after the reveal). Writes figures.json.

Every printed part is the CAD solid (experiments/BI-2/cad/bi_2.py) posed by the CAD's own functions (cadfig.py):
frame_viewer(), back_plate_seated("M"), clip(n) on the right flange, stand(); a frame in the stand is posed as in
assembly_checks (bottom edge in the slot, or turned with its left edge in the slot). Arrows take their points from
cad/features.json, and each arrow records its tip gap. The beans, the kitchen roll, the cling film, the tape, the pencil
and the table are household items, drawn flat. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt.
No characters; a hand is cadfig.hand(), cut at the wrist. Before page 11 no picture shows a root with its direction:
every bean is drawn before any root (day 1) or the root is hidden by a "?" card; the only root drawn is the short
one of the usual-way bean in the root-length diagram (step 11), read on the left grid; the upside-down bean's never is.

Run: .venv/bin/python content/BI-2/illustrations/make_figs.py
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
I = C.info()
WIN, OUT, DEPTH = I["WIN"], I["OUT"], I["DEPTH"]
YB = WIN / 2 - I["BEAN_LINE"]       # bean line, viewer y
VIEW = (22, 24)                      # a frame standing in the stand: from the front, a little above and from the right (rule 9)
FLAT = (58, 14)                      # a frame lying on the table: from above, the reader at the near edge
PAPERC = "#ffffff"
FILMC = "#dff0fa"
TAPEC = "#f4e7b2"
BEANC = "#e8d3a6"
BEAND = "#a77b48"
TABLEC = "#f3ece0"
CARDC = "#fff8e1"
MARK = "#1d6b3a"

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
    t = tr(s)
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight, colour=colour)


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None, op=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    o_ = f' fill-opacity="{op}"' if op is not None else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}{o_}/>'


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


def curved(x0, y0, x1, y1, bend=0.4, w=0.7, hs=2.0, colour=C.INK):
    """a curved arrow from (x0, y0) to (x1, y1), its head >= 4 mm wide (rule 6)"""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0) * bend, (x1 - x0) * bend
    cx, cy = mx + nx, my + ny
    L = math.hypot(x1 - cx, y1 - cy) or 1.0
    ux, uy = (x1 - cx) / L, (y1 - cy) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs:.2f},{by + ux * hs:.2f} L{bx + uy * hs:.2f},{by - ux * hs:.2f} Z"
    return (f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}" stroke="#ffffff" stroke-width="0.3"/>')


# ---------------------------------------------------------------- household items, drawn flat
def bean(x, y, L, rot=0.0, scar=True, colour=BEANC, wrinkle=False):
    """a bean seen from above, lying flat, long axis along rot; its scar (on the inner curve) points to local +y, so
    rot 0 = scar towards the bottom of the picture (the usual way), 180 = upside down, +-90 = on its side"""
    W = L * 0.64
    d = (f"M{-L / 2:.2f},0 C{-L / 2:.2f},{-W * 0.62:.2f} {L / 2:.2f},{-W * 0.62:.2f} {L / 2:.2f},0 "
         f"C{L / 2:.2f},{W * 0.46:.2f} {L * 0.16:.2f},{W * 0.5:.2f} 0,{W * 0.3:.2f} "
         f"C{-L * 0.16:.2f},{W * 0.5:.2f} {-L / 2:.2f},{W * 0.46:.2f} {-L / 2:.2f},0 Z")
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot:.1f})"><path d="{d}" fill="{colour}" stroke="{C.INK}" stroke-width="{max(0.25, L * 0.03):.2f}"/>'
    if wrinkle:
        o += f'<path d="M{-L * 0.3:.2f},{-W * 0.1:.2f} q{L * 0.15:.2f},{-W * 0.15:.2f} {L * 0.3:.2f},0 M{-L * 0.1:.2f},{W * 0.05:.2f} q{L * 0.15:.2f},{-W * 0.12:.2f} {L * 0.3:.2f},0" fill="none" stroke="{BEAND}" stroke-width="{L * 0.025:.2f}"/>'
    if scar:
        o += (f'<ellipse cx="0" cy="{W * 0.2:.2f}" rx="{L * 0.13:.2f}" ry="{W * 0.09:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="{max(0.2, L * 0.022):.2f}"/>'
              f'<ellipse cx="0" cy="{W * 0.2:.2f}" rx="{L * 0.06:.2f}" ry="{W * 0.035:.2f}" fill="{BEAND}"/>')
    return o + "</g>"


def scar_xy(x, y, L, rot):
    W = L * 0.64
    a = math.radians(rot)
    return x - math.sin(a) * W * 0.2, y + math.cos(a) * W * 0.2


def paper(x, y, w, h, top=True):
    """the folded kitchen roll, its pencil-marked top edge drawn as a dashed grey line"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{PAPERC}" stroke="#b9b2a0" stroke-width="0.4"/>'
    for i in range(1, 4):
        o += f'<path d="M{x + 1:.2f},{y + h * i / 4:.2f} h{w - 2:.2f}" stroke="#ece6d8" stroke-width="0.3"/>'
    if top:
        o += f'<path d="M{x + 1:.2f},{y + 1.0:.2f} h{w - 2:.2f}" stroke="#6b6f76" stroke-width="0.55" stroke-dasharray="1.6 0.8"/>'
    return o


def pencil(x, y, L=16.0, ang=35.0):
    """a pencil, its tip at (x, y), the body along ang (deg, measured from +x, clockwise in svg)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang - 180:.1f})">'
            f'<path d="M0,0 L-3,-1.2 L-3,1.2 Z" fill="#e9c98f" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,0 L-1,-0.4 L-1,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="{-L:.2f}" y="-1.2" width="{L - 3:.2f}" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<rect x="{-L - 1.6:.2f}" y="-1.2" width="1.6" height="2.4" fill="#f2a6a6" stroke="{C.INK}" stroke-width="0.3"/></g>')


def qcard(x, y, w=10.0, h=9.0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.45"/>'
            + C.text(x + w / 2, y + h * 0.78, "?", size=max(LAB, h * 0.8), weight=800, colour=C.PLUM))


def eye(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-5,0 Q0,-4.2 5,0 Q0,4.2 -5,0 Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
            f'<circle r="1.8" fill="{C.SKY}"/><circle r="0.8" fill="{C.INK}"/></g>')


def tape(cx, cy, w, h, rot=0):
    return (f'<rect x="{cx - w / 2:.2f}" y="{cy - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{TAPEC}" fill-opacity="0.9" '
            f'stroke="#b8a46a" stroke-width="0.3" transform="rotate({rot} {cx:.2f} {cy:.2f})"/>')


DAY1 = [(-30.0, 0.0), (-10.0, 180.0), (10.0, 90.0), (30.0, 0.0)]   # x on the window (viewer mm), rot: usual, upside down, on its side, usual
BEAN_MM = 16.0                                                    # a large soaked bean, as drawn on the frame


def root_svg(pts, w=0.9, colour="#f6f1e7"):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    return (f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="{w + 0.5:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')


def smooth(pts, n=6):
    """a Catmull-Rom curve through the points (viewer mm)"""
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in range(2)))
    out.append(pts[-1])
    return out


def window_content(Fr, item, roots=None, hide=None, shoots=None):
    """the pouch seen through the window (drawn on the window opening): white kitchen roll, four beans on the bean line,
    day 1 (no root); hide = viewer rect to cover with a '?' card"""
    w = lambda x, y: Fr.w(item.pt((x, y, 0.0)))
    q = [w(-WIN / 2, WIN / 2), w(WIN / 2, WIN / 2), w(WIN / 2, -WIN / 2), w(-WIN / 2, -WIN / 2)]
    o = poly(q, "none", 0.1, fill=PAPERC, close=True)
    sx = math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) / WIN
    for pts in (roots or []):
        o += root_svg([w(a, b) for a, b in smooth(pts)], w=max(0.5, 3.0 * sx))
    for pts in (shoots or []):
        o += root_svg([w(a, b) for a, b in smooth(pts)], w=max(0.5, 2.4 * sx), colour=C.LEAF)
        tx, ty = w(*pts[-1])
        o += f'<ellipse cx="{tx + 1.2:.2f}" cy="{ty:.2f}" rx="{max(1.0, 5 * sx):.2f}" ry="{max(0.5, 2.2 * sx):.2f}" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.2"/>'
    for x, r in DAY1:
        px, py = w(x, YB)
        o += bean(px, py, BEAN_MM * sx, r)
    o += poly(q, C.INK, 0.25, close=True)
    if hide:
        x0, y0, x1, y1 = hide
        a, b = w(x0, y1), w(x1, y0)
        o += qcard(min(a[0], b[0]), min(a[1], b[1]), abs(b[0] - a[0]), abs(b[1] - a[1]))
    return o


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""
    cells = [([C.frame_v()], "top", 40.0, "×1 window frame"),
             ([C.Item("back_plate", rot=[("x", 180)])], "top", 32.0, "×1 back plate"),
             ([C.stand()], (40, 20), 36.0, "×1 stand")]
    x = 0.5
    for its, view, cw, tag in cells:
        Fr = C.frame(its, view, (x, 0.5, cw, 26.0), pad=0.03)
        body += Fr.draw(lw=0.3)
        body += label(x + cw / 2, 31.5, tag, halo=False)
        x += cw + 3.0
    # the seven day-marker clips from above, as printed (U flat, raised digit up), the digit upright, its number beside it
    cx0 = x + 1.0
    for n in range(1, 8):
        col, row = (0, n - 1) if n <= 4 else (1, n - 5)
        X, Y = cx0 + col * 32.0, 0.4 + row * 6.7
        Fr = C.frame([C.Item(f"clip_{n}", rot=[("z", 180)])], "top", (X + 5.0, Y, 24.0, 6.4), pad=0.01)
        body += Fr.draw(lw=0.25)
        body += C.text(X + 3.0, Y + 4.6, str(n), size=LAB, weight=800)
    body += label(cx0 + 33.0, 31.5, "×7 day-marker clips", halo=False)
    save("bom.svg", W, H, body, "What you need: the printed parts from the CAD. The window frame (green: a square window with a "
         "millimetre grid up the left side and along the bottom, an up arrow at the top and a flange on the right), the back "
         "plate (yellow: a lattice of nine windows), the stand (white: a slot between two walls on two feet) and the seven "
         "day-marker clips (blue), each with a raised digit 1 to 7.", page=2, kind="bom",
         parts_in_state=["frame", "back_plate", "stand", "clip"], parts_drawn=["frame", "back_plate", "stand", "clip"],
         new_parts=[{"id": "frame", "qty": 1}, {"id": "back_plate", "qty": 1}, {"id": "stand", "qty": 1}, {"id": "clip", "qty": 7}],
         arrows=[], shows_answer=False, hides="no bean, no pouch")


# ================================================================ page 6 (and 8): guess cards
CW, CH = 56.0, 30.0


def card_body(kind, w=CW, h=CH, word=True, side=False):
    if side:
        return card_side(kind, w, h)
    o = f'<rect x="0.4" y="0.4" width="{w - 0.8:.2f}" height="{h - 0.8:.2f}" rx="2.4" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.5"/>'
    s = h / CH
    cx, cy = w / 2, (h - (6.0 * s if word else 0)) / 2 + 0.6
    if kind == "up":
        o += C.arrow(cx, cy + 9 * s, cx, cy - 9 * s, w=2.2 * s, hs=6.0 * s, colour=C.SKY, halo=False)
    elif kind == "down":
        o += C.arrow(cx, cy - 9 * s, cx, cy + 9 * s, w=2.2 * s, hs=6.0 * s, colour=C.CORAL, halo=False)
    else:
        o += C.arrow(cx - 14 * s, cy, cx + 14 * s, cy, w=2.2 * s, hs=6.0 * s, colour=C.LEAF, halo=False)
        o += f'<path d="M{cx - 14 * s:.2f},{cy - 3 * s:.2f} v{6 * s:.2f}" stroke="{C.LEAF}" stroke-width="{1.2 * s:.2f}"/>'
    if word:
        o += C.text(w / 2, h - 2.6, tr(kind), size=LAB, weight=800)
    return o


def card_side(kind, w, h):
    """the small card of the page-8 strip: the arrow on the left, the word on the right"""
    o = f'<rect x="0.4" y="0.4" width="{w - 0.8:.2f}" height="{h - 0.8:.2f}" rx="2.0" fill="{CARDC}" stroke="{C.INK}" stroke-width="0.5"/>'
    cx, cy = 10.0, h / 2
    if kind == "up":
        o += C.arrow(cx, cy + 5.0, cx, cy - 5.0, w=1.6, hs=4.0, colour=C.SKY, halo=False)
    elif kind == "down":
        o += C.arrow(cx, cy - 5.0, cx, cy + 5.0, w=1.6, hs=4.0, colour=C.CORAL, halo=False)
    else:
        o += C.arrow(cx - 7.0, cy, cx + 7.0, cy, w=1.6, hs=4.0, colour=C.LEAF, halo=False)
        o += f'<path d="M{cx - 7.0:.2f},{cy - 2.2:.2f} v4.4" stroke="{C.LEAF}" stroke-width="0.9"/>'
    return o + C.text(20.0, cy + 1.4, tr(kind), size=LAB, weight=800, anchor="start")


def cards():
    for kind, alt in (("up", "Guess card up: an arrow pointing up and the word up."),
                      ("sideways", "Guess card sideways: an arrow pointing to the side, with a bar at its tail, and the word sideways."),
                      ("down", "Guess card down: an arrow pointing down and the word down.")):
        save(f"card-{kind}.svg", CW, CH, card_body(kind), alt + " No bean and no root drawn.", page=6, kind="guess",
             parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="one option of three; no bean and no root")


def card_strip():
    W, H = 182.0, 13.6
    body = ""
    for i, kind in enumerate(("up", "sideways", "down")):
        body += f'<g transform="translate({14 + i * 54:.2f},0.3)">{card_body(kind, w=46.0, h=13.0, side=True)}</g>'
    save("cards-strip.svg", W, H, body, "Your three guess cards again, small: up (an arrow up), sideways (an arrow to the side) and "
         "down (an arrow down), each with its word.", page=8, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="the three options only; no bean and no root")


# ================================================================ page 7: day 1
SW, SH = 42.0, 32.0


def pointer(x, y, ang=0.0, s=1.0):
    """a hand with one finger out, its fingertip exactly at (x, y); ang 0 = pointing up, clockwise"""
    k = C.INK
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{k}" stroke-width="0.4" stroke-linejoin="round">'
            f'<path d="M-2.2,12.5 L-2.2,17.5 L3.4,17.5 L3.4,12.5 Z" fill="{C.SKIN}"/>'
            f'<rect x="-2.9" y="6.2" width="7.2" height="7.2" rx="2.4" fill="{C.SKIN}"/>'
            f'<rect x="-1.0" y="0" width="2.0" height="8.6" rx="1.0" fill="{C.SKIN}"/>'
            f'<path d="M1.4,6.4 v3.2 M2.9,6.6 v2.8" stroke-width="0.35" stroke-linecap="round"/>'
            f'<path d="M-2.6,10.2 q2.2,-1.6 3.6,0.4" fill="none" stroke-width="0.4" stroke-linecap="round"/></g>')


def step1():
    body = paper(1.0, 2.0, 40.0, 28.0)
    xs = [7.5, 17.0, 26.5, 36.0]
    for x in xs:
        body += bean(x, 12.0, 8.0, 0)
    sx, sy = scar_xy(xs[1], 12.0, 8.0, 0)
    inner = f'<rect x="0" y="0" width="60" height="60" fill="#ffffff"/>' + bean(sx, sy - 1.0 * 3, 8.0 * 3, 0)
    body += C.zoom(30.0, 23.0, 7.0, f'<g transform="translate({30 - sx * 3:.2f},{23 - sy * 3:.2f}) scale(3)">{bean(sx, sy - 1.0, 8.0, 0)}</g>',
                   src=(sx, sy), uid="z1")
    body += label(12.0, 27.5, "scar", halo=True)
    body += poly([(16.5, 26.4), (23.2, 24.6)], C.INK, 0.35)
    save("step-1.svg", SW, SH, body, "Step 1: four soaked beans on white kitchen roll; the little scar on the inner curve of one "
         "bean is shown big in a zoom circle, labelled scar. No hand touches the beans; no root.", page=7, kind="try", step="1",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="day 1: no root on any bean")


def step2():
    body = paper(1.0, 1.0, 40.0, 30.5)
    xs = [6.0, 15.5, 25.0, 34.5]
    for x, r in zip(xs, (0, 180, None, 0)):
        if r is None:
            body += (f'<ellipse cx="{x}" cy="7.6" rx="4.0" ry="3.0" fill="#ffffff" stroke="{C.PLUM}" stroke-width="0.5" stroke-dasharray="1.1 0.8"/>'
                     + C.text(x, 9.3, "?", size=4.8, weight=800, colour=C.PLUM))
        else:
            body += bean(x, 7.6, 7.2, r)
    # the three ways the third bean may lie (the child points at one)
    body += f'<rect x="10.2" y="13.4" width="29.6" height="8.2" rx="1.6" fill="{CARDC}" stroke="{C.PLUM}" stroke-width="0.4"/>'
    body += poly([(25.0, 11.2), (25.0, 13.4)], C.PLUM, 0.4, dash="0.8 0.6")
    for x, r in ((15.4, 180), (25.0, 90), (34.6, -90)):
        body += bean(x, 17.5, 6.4, r)
    body += pointer(25.0, 21.6, ang=-14, s=0.6)
    save("step-2.svg", SW, SH, body, "Step 2: four places on the kitchen roll: a bean the usual way, a bean upside down, an empty "
         "place with a question mark, and a bean the usual way. Below the question mark, three ways to lie: upside down, on its "
         "side with the scar to the left, on its side with the scar to the right. A child's finger points up at one of them, not "
         "touching it. No root.", page=7, kind="try",
         step="2", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="day 1: no root")


def step3():
    body = f'<rect x="0.5" y="0.5" width="41" height="31" fill="{FILMC}" fill-opacity="0.6" stroke="#9cc3da" stroke-width="0.3"/>'
    body += paper(2.0, 4.0, 22.0, 24.0)
    by = 4.0 + 6.4
    body += poly([(2.0, by), (24.0, by)], C.MIST, 0.3, dash="1 0.8")
    for x, r in ((5.0, 0), (10.0, 180), (15.0, 90), (20.0, 0)):
        body += bean(x, by, 4.2, r)
    # the 2.5 cm from the marked top edge
    body += poly([(26.0, 5.0), (26.0, by)], C.INK, 0.35) + poly([(25.0, 5.0), (27.0, 5.0)], C.INK, 0.35) + poly([(25.0, by), (27.0, by)], C.INK, 0.35)
    body += label(28.0, 9.3, "2.5 cm", anchor="start", halo=False)
    body += label(28.0, 4.6, "top", anchor="start", halo=False, weight=600)
    body += C.hand(21.2, by + 3.4, s=0.48, ang=62, press=False)     # the grip on the last bean's lower edge
    body += label(34.0, 28.0, "film", halo=False, weight=600)
    save("step-3.svg", SW, SH, body, "Step 3: the folded kitchen roll on one half of the cling film, its top edge marked with a dashed "
         "pencil line; four beans in a row 2.5 cm below it, one the usual way, one upside down, one on its side and one the "
         "usual way; the grown-up's hand sets down the last bean. No root.", page=7, kind="try", step="3", parts_in_state=[],
         parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="day 1: no root")


def step4():
    """two states: the free half of the film coming over (the fold), then the four strips of tape"""
    by = 8.6
    g = f'<rect x="0.8" y="3.4" width="17.4" height="18.6" fill="{FILMC}" fill-opacity="0.7" stroke="#7fb0cc" stroke-width="0.4"/>'
    g += paper(2.0, 4.4, 15.0, 16.6)
    for x, r in ((4.2, 0), (7.8, 180), (11.4, 90), (14.8, 0)):
        g += bean(x, by, 3.2, r)
    # the free half, lifted at the fold (the right edge) and half over the beans
    g += f'<path d="M18.2,3.4 L9.6,0.8 L9.6,17.6 L18.2,22.0 Z" fill="{FILMC}" fill-opacity="0.78" stroke="#4f8fb3" stroke-width="0.5" stroke-linejoin="round"/>'
    g += poly([(18.2, 3.0), (18.2, 22.4)], "#4f8fb3", 0.8)
    g += curved(20.6, 25.6, 5.6, 22.8, bend=-0.22, w=0.6, hs=1.8)
    b = f'<g transform="translate(24.2,0)">'
    b += f'<rect x="0.8" y="3.4" width="15.4" height="18.6" fill="{FILMC}" stroke="#7fb0cc" stroke-width="0.4"/>' + paper(1.8, 4.4, 13.4, 16.6)
    for x, r in ((3.8, 0), (7.0, 180), (10.2, 90), (13.4, 0)):
        b += bean(x, by, 3.0, r)
    b += f'<rect x="0.8" y="3.4" width="15.4" height="18.6" fill="{FILMC}" fill-opacity="0.5" stroke="#7fb0cc" stroke-width="0.4"/>'
    b += tape(8.5, 3.4, 13.4, 1.9) + tape(8.5, 22.0, 13.4, 1.9) + tape(0.8, 12.7, 1.9, 16.6) + tape(16.2, 12.7, 1.9, 16.6) + "</g>"
    body = g + b
    body += poly([(25.0, 25.4), (40.4, 25.4)], C.INK, 0.4) + poly([(25.0, 24.4), (25.0, 26.4)], C.INK, 0.4) + poly([(40.4, 24.4), (40.4, 26.4)], C.INK, 0.4)
    body += label(32.7, 30.4, "≤ 10 cm", halo=False)
    body += C.text(21.4, 14.0, "→", size=LAB, weight=800)
    save("step-4.svg", SW, SH, body, "Step 4, two pictures. Left: the free half of the cling film is lifted at the fold and comes over "
         "the paper and the four beans; a curved arrow runs from the free half to the bean half. Right: the film lies over them, "
         "tape on all four edges: the sealed pouch, at most 10 cm across. No root.", page=7, kind="try", step="4",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="day 1: no root")


FACE_DOWN = [("y", 180)]       # the frame lying face down, arrow end away from the reader (the flange on the left)


def _flat_frame(extra_items, box, lift=None):
    f = C.frame_v(rot=FACE_DOWN)
    its = [f] + extra_items
    P = C.Proj(its, FLAT)
    reg = C.auto_region(P, only={"frame"}, pad=0.04)
    if lift:
        reg = (reg[0], reg[1], reg[2], reg[3] + lift)
    return f, C.Frame(P, reg, box)


def pocket_quad(Fr, f, z):
    h = I["POCKET"] / 2 - 2.0
    return [Fr.w(f.pt((x, y, z))) for x, y in ((-h, -h), (h, -h), (h, h), (-h, h))]


def step5():
    z_lift = -DEPTH - 62.0          # viewer z behind the frame = above it when face down
    f = C.frame_v(rot=FACE_DOWN)
    P = C.Proj([f], FLAT)
    reg = C.auto_region(P, only={"frame"}, pad=0.03)
    h = I["POCKET"] / 2 - 2.0
    top = max(P.p(f.pt((x, h, z_lift)))[1] for x in (-h, h))
    Fr = C.Frame(P, (reg[0], reg[1], reg[2], max(reg[3], top + 3.0)), (0.5, 0.5, 27.5, SH - 1.0))
    q_up = pocket_quad(Fr, f, z_lift)
    body = Fr.draw(lw=0.28)
    # the pouch above the pocket, paper side up: the four beans underneath show faintly, its marked edge at the arrow end
    body += poly(q_up, C.INK, 0.35, fill=PAPERC, close=True)
    up = lambda x, y: Fr.w(f.pt((x, y, z_lift)))
    s_ = math.hypot(up(10, 0)[0] - up(0, 0)[0], up(10, 0)[1] - up(0, 0)[1]) / 10
    g = ""
    for x, r in DAY1:
        g += bean(*up(x, YB), BEAN_MM * s_, 0, scar=False, colour="#efe6d2")
    body += f'<g opacity="0.5" stroke-dasharray="0.7 0.5">{g}</g>'
    body += poly([q_up[3], q_up[2]], "#6b6f76", 0.8, dash="1.2 0.7")
    body += poly(q_up, "#7fb0cc", 0.3, fill=FILMC, close=True, op=0.3)
    near = ((q_up[0][0] + q_up[1][0]) / 2, (q_up[0][1] + q_up[1][1]) / 2)
    pq = pocket_quad(Fr, f, -I["PLATE_T"] - 2.0)
    tgt = ((pq[0][0] + pq[1][0]) / 2, (pq[0][1] + pq[1][1]) / 2 - 1.5)      # the pocket's floor, near edge
    tip = (near[0], tgt[1] - 0.6)
    body += C.arrow(near[0], near[1] - 4.0, tip[0], tip[1], w=0.9, hs=2.6)
    # right: the frame's arrow end, and the beans-down cue (side view: film and beans under the paper)
    far = max((Fr.w(f.pt((x, OUT / 2, -DEPTH))) for x in (-OUT / 2, OUT / 2)), key=lambda t: t[0])
    body += C.arrow(35.4, 6.4, 35.4, 0.8, w=1.3, hs=3.2, colour=MARK, halo=False)
    body += label(35.4, 10.2, "arrow", halo=False, weight=600) + label(35.4, 14.2, "end", halo=False, weight=600)
    body += poly([(31.4, 12.8), (far[0] + 0.3, far[1] + 0.4)], C.INK, 0.35)
    body += f'<rect x="29.4" y="17.4" width="11.8" height="1.6" fill="{PAPERC}" stroke="#8d8674" stroke-width="0.4"/>'
    for i in range(4):
        body += f'<ellipse cx="{31.0 + i * 2.9:.2f}" cy="20.3" rx="1.2" ry="1.1" fill="{BEANC}" stroke="{C.INK}" stroke-width="0.3"/>'
    body += C.arrow(35.3, 22.6, 35.3, 27.4, w=0.7, hs=2.0, halo=False)
    body += label(35.3, 31.2, "beans", halo=False, weight=600)
    save("step-5.svg", SW, SH, body, "Step 5: the window frame (CAD) lies face down on the table, its arrow end away from you (a big "
         "arrow marks that end), the pocket open on top. The sealed pouch comes down into the pocket with the beans underneath: they "
         "show faintly through the paper, and a small side view shows paper on top, beans below, an arrow down. The "
         "pencil-marked edge is at the arrow end.", page=7, kind="build", step="5",
         parts_in_state=["frame"], parts_drawn=["frame"], new_parts=[{"id": "frame", "qty": 1}],
         arrows=[{"target": "frame.pocket", "tip_gap_mm": round(abs(tip[1] - tgt[1]), 2)}], shows_answer=False,
         hides="day 1: no root; the beans face down")


def step6():
    lift = 56.0
    f = C.frame_v(rot=FACE_DOWN)
    b = C.back_v(rot=FACE_DOWN, layer=1)
    b.dz = lift                     # world: lifted above the frame (face down: viewer back = up)
    its = [f, b]
    P = C.Proj(its, FLAT)
    reg = C.auto_region(P, only={"frame", "back_plate"}, pad=0.04)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 7.0, SH - 1.0))

    def ex(n):
        if n != "frame":
            return ""
        q = pocket_quad(Fr, f, -I["PLATE_T"] - 6.0)
        return poly(q, "#4f8fb3", 0.5, fill=PAPERC, close=True) + poly(q, "none", 0.1, fill=FILMC, close=True) + poly([q[3], q[2]], "#6b6f76", 0.7, dash="1.2 0.7")
    body = Fr.draw(lw=0.28, extra=ex)
    lt = Fr.w(b.pt(tuple(C.feat("back_plate", "letter"))))
    body += poly([(lt[0] + 0.9, lt[1]), (SW - 5.0, lt[1] + 1.6)], C.INK, 0.4) + label(SW - 4.6, lt[1] + 3.0, "M", anchor="start", halo=False, weight=800)
    gr = C.feat("frame", "snap_grooves")
    tgt = Fr.w(f.pt(tuple(gr)))
    src = Fr.w(b.pt(tuple(gr)))
    tip = (tgt[0], tgt[1] - 0.8)
    body += C.arrow(src[0], src[1] + 1.0, tip[0], tip[1], w=0.9, hs=2.6)
    src2, tgt2 = (Fr.w(o_.pt((-gr[0], gr[1], gr[2]))) for o_ in (b, f))
    body += C.arrow(src2[0], src2[1] + 1.0, tgt2[0], tgt2[1] - 0.8, w=0.9, hs=2.6)
    body += C.hand(*Fr.w(b.pt((16.0, 45.0, -DEPTH))), s=0.46, ang=-84, press=True)
    save("step-6.svg", SW, SH, body, "Step 6: the back plate (CAD, letter M up, facing you) comes down into the pocket of the face-down "
         "window frame, over the pouch's white paper; a hand presses on the plate's edge, off the pouch; an arrow down to the "
         "snap grooves at the sides.", page=7, kind="build", step="6", parts_in_state=["frame", "back_plate"],
         parts_drawn=["frame", "back_plate"], new_parts=[{"id": "back_plate", "qty": 1}],
         arrows=[{"target": "frame.snap_grooves", "tip_gap_mm": gap(tip, tgt)}], shows_answer=False,
         hides="the beans face down; only white paper and the back plate show")


def standing(turned=False, lift=0.0, clips=(), back=True, view=VIEW):
    f = C.in_stand(C.frame_v(), turned=turned)
    its = [f]
    if back:
        its.append(C.in_stand(C.back_v(layer=-2), turned=turned))
    for n, y in clips:
        its.append(C.in_stand(C.clip_on(n, y, layer=1), turned=turned))
    for it in its:
        it.dz += lift
    its.append(C.Item("stand_back", mesh="stand_back", layer=-3))
    its.append(C.Item("stand_front", mesh="stand_front", layer=2))
    return f, its


def step7():
    lift = 30.0
    f, its = standing(lift=lift)
    P = C.Proj(its, VIEW)
    reg = C.auto_region(P, pad=0.04)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = Fr.draw(lw=0.25, extra=lambda n: window_content(Fr, f) if n == "frame" else "")
    slot = C.feat("stand", "slot")
    tgt = Fr.w(slot)
    src = Fr.w(f.pt((0, -OUT / 2, -DEPTH / 2)))
    tip = (tgt[0], tgt[1] - 0.6)
    body += C.arrow(src[0] + 9.0, src[1] - 1.0, tip[0] + 9.0, tip[1], w=0.7, hs=2.2)
    ar = {"target": "stand.slot", "tip_gap_mm": gap(tip, tgt)}   # the arrow runs 9 mm right of the slot's centre, along the slot
    save("step-7.svg", SW, SH, body, "Step 7: the window frame (CAD), arrow up, back plate in, comes down with its bottom edge into the "
         "stand's slot; an arrow down to the slot. Through the window, the pouch with four beans on the bean line, no root.",
         page=7, kind="build", step="7", parts_in_state=["frame", "back_plate", "stand"], parts_drawn=["frame", "back_plate", "stand"],
         new_parts=[{"id": "stand", "qty": 1}], arrows=[ar], shows_answer=False, hides="day 1: no root")


def lie():
    """how a bean lies: three beans on the paper, scar marked, the pencil-marked top edge at the top"""
    body = paper(1.0, 1.0, 40.0, 30.0)
    body += label(21.0, 6.2, "top edge", halo=False, weight=600)
    for x, r, l1, l2 in ((7.5, 0, "usual", "way"), (21.0, 180, "upside", "down"), (34.5, 90, "on its", "side")):
        body += bean(x, 14.0, 9.0, r)
        sx, sy = scar_xy(x, 14.0, 9.0, r)
        dx, dy = sx - x, sy - 14.0
        L = math.hypot(dx, dy) or 1
        body += C.arrow(sx + dx / L * 0.8, sy + dy / L * 0.8, sx + dx / L * 5.0, sy + dy / L * 5.0, w=0.45, hs=1.4, colour=C.CORAL)
        body += label(x, 25.0, l1, halo=False, weight=700) + label(x, 29.4, l2, halo=False, weight=700)
    save("lie.svg", SW, SH, body, "How a bean lies, on the paper with its pencil-marked top edge at the top. Three beans, each with "
         "a small arrow from its scar: the usual way (scar towards the bottom edge), upside down (scar towards the top edge), "
         "on its side (scar towards a side edge). No root.", page=7, kind="try", step="lie", parts_in_state=[], parts_drawn=[],
         new_parts=[], arrows=[], shows_answer=False, hides="day 1: no root")


# ================================================================ page 8: every day
def scene_front(box, clips=(), hide=None, only=None, region=None, pad=0.04, turned=False):
    f, its = standing(clips=clips, turned=turned)
    P = C.Proj(its, VIEW)
    reg = region(P, f) if region else C.auto_region(P, pad=pad, only=only)
    Fr = C.Frame(P, reg, box)
    body = Fr.draw(lw=0.25, extra=lambda n: window_content(Fr, f, hide=hide) if n == "frame" else "")
    return f, Fr, body


def step8():
    f, Fr, body = scene_front((4.0, 5.0, 34.0, 26.5))
    body += eye(36.0, 5.0, 0.9) + C.text(6.0, 7.0, "?", size=6.5, weight=800, colour=C.PLUM)
    save("step-8.svg", SW, SH, body, "Step 8: the window frame standing in the stand (CAD), the pouch inside with four beans on the "
         "bean line, as on day 1, no root; an eye looks at it and a question mark asks: what changed?", page=8, kind="try",
         step="8", parts_in_state=["frame", "back_plate", "stand"], parts_drawn=["frame", "back_plate", "stand"], new_parts=[],
         arrows=[], shows_answer=False, hides="drawn as on day 1: no root")


V9 = (36, 26)                        # step 9: a little more from above, so the clip's top is seen
Y9 = YB - 17.0                       # the hidden root tip of the example


def clip_top_zoom(n, cx, cy, r, src):
    """a round close-up of the clip's grip tab from above (CAD), its raised digit upright"""
    it = C.Item(f"clip_{n}", rot=[("z", 180)])
    P = C.Proj([it], "top")
    x0, y0, x1, y1 = C.auto_region(P, pad=0.0)
    k = 14.0                          # mm of the clip across the circle; the tab is at the right end (print -x)
    tc = (x1 - 5.0, (y0 + y1) / 2)
    Fr = C.Frame(P, (tc[0] - k / 2, tc[1] - k / 2, tc[0] + k / 2, tc[1] + k / 2), (cx - r, cy - r, 2 * r, 2 * r))
    return C.zoom(cx, cy, r, Fr.draw(lw=0.4), src=src, uid="z9")


def step9():
    """the standing frame from the front, above and the right, close on the flange: the hand slides clip 2 down the flange
    until its pointer is level with the hidden root tip (under a ? card); the digit faces up (CAD: clip_posed)"""
    f, its = standing(clips=[(2, Y9)], view=V9)
    P = C.Proj(its, V9)
    c = P.p(f.pt((WIN / 2, Y9, 0.0)))
    w_ = 84.0
    h_ = w_ * (SH - 1) / (SW - 1)
    reg = (c[0] - w_ * 0.47, c[1] - h_ * 0.36, c[0] + w_ * 0.53, c[1] + h_ * 0.64)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = f'<clipPath id="c9"><rect x="0.5" y="0.5" width="{SW - 1:.2f}" height="{SH - 1:.2f}"/></clipPath><g clip-path="url(#c9)">'
    body += Fr.draw(lw=0.3, extra=lambda n: window_content(Fr, f) if n == "frame" else "")
    a, b = Fr.w(f.pt((23.0, YB - 5.0, 0.0))), Fr.w(f.pt((37.0, Y9 - 4.0, 0.0)))
    body += qcard(a[0], a[1], b[0] - a[0], b[1] - a[1])
    l0, l1 = Fr.w(f.pt((31.0, Y9, 0.0))), Fr.w(f.pt((WIN / 2 + 1.0, Y9, 0.0)))
    body += poly([l0, l1], C.CORAL, 0.6, dash="1.2 0.8")
    tab = (OUT / 2 + I["FLANGE_W"] + 8.3, -1.0)
    gx, gy = Fr.w(f.pt((tab[0], Y9 + 22.0, tab[1])))
    tx, ty = Fr.w(f.pt((tab[0], Y9 + 4.0, tab[1])))
    body += C.arrow(gx, gy, tx, ty - 2.2, w=0.8, hs=2.4)
    hx, hy = Fr.w(f.pt((tab[0] + 3.0, Y9 - 3.0, tab[1] + 4.0)))
    body += C.hand(hx + 2.2, hy + 2.6, s=0.5, ang=55, press=False) + "</g>"
    body += clip_top_zoom(2, 35.4, 6.4, 5.8, src=(tx + 0.6, ty + 1.2))
    ar = {"target": "clip.digit", "tip_gap_mm": 2.2}
    save("step-9.svg", SW, SH, body, "Step 9: the standing window frame (CAD) seen from the front, a little above, close to its right "
         "edge. A hand slides day-marker clip 2 down the right flange (an arrow down), its pointer in front, until the pointer is "
         "level with the tip of a root that a question-mark card hides (a dashed line). A round close-up shows the clip's top with "
         "the raised digit 2, facing up. The stand is below, out of the picture: stand not shown.",
         page=8, kind="try", step="9", parts_in_state=["frame", "back_plate", "stand", "clip"], parts_drawn=["frame", "back_plate", "clip"],
         omitted_named_in_caption=["stand"], new_parts=[{"id": "clip", "qty": 1}], arrows=[ar], shows_answer=False,
         hides="the root is under a ? card")


def step10():
    body = ""
    x0, y0, cw, ch = 2.0, 5.0, 5.0, 9.0
    for i in range(8):
        w_ = 8.0 if i == 0 else cw
        x = x0 if i == 0 else x0 + 8.0 + (i - 1) * cw
        body += f'<rect x="{x:.2f}" y="{y0:.2f}" width="{w_:.2f}" height="{ch:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
        body += f'<rect x="{x:.2f}" y="{y0 + ch:.2f}" width="{w_:.2f}" height="5" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
    body += f'<rect x="{x0 + 8.0:.2f}" y="{y0:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="#fff8e1" stroke="{C.CORAL}" stroke-width="0.6"/>'
    body += label(x0 + 4.0, y0 - 1.0, "day", halo=False, weight=600)
    body += pencil(x0 + 10.5, y0 + 5.5, L=13.0, ang=-35)
    save("step-10.svg", SW, SH, body, "Step 10: the day table, empty; a pencil draws in today's box (outlined); nothing is drawn yet.",
         page=8, kind="try", step="10", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the table is empty")


def step11():
    """root length: the left grid of the window frame (CAD, front view) beside one bean that lies the usual way, its short
    root hanging from the scar side; coat edge and root tip read on the left grid, and the subtraction"""
    f = C.frame_v()
    P = C.Proj([f], "top")
    g = lambda k: WIN / 2 - k                        # left grid number -> viewer y
    reg = (-WIN / 2 - 9.0, g(50.6), -WIN / 2 + 34.5, g(17.6))
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = f'<clipPath id="c11"><rect x="0.5" y="0.5" width="{SW - 1:.2f}" height="{SH - 1:.2f}"/></clipPath><g clip-path="url(#c11)">'
    body += Fr.draw(lw=0.3)
    q = [Fr.w((-WIN / 2, g(5))), Fr.w((-WIN / 2 + 60, g(5))), Fr.w((-WIN / 2 + 60, g(70))), Fr.w((-WIN / 2, g(70)))]
    body += poly(q, "none", 0.1, fill=PAPERC, close=True) + "</g>"
    xb, COAT, TIP = -WIN / 2 + 14.0, 30.0, 42.0
    body += root_svg([Fr.w((xb, g(COAT - 3.0))), Fr.w((xb, g(TIP - 1.0)))], w=1.5)
    L = 16.0
    bx = Fr.w((xb, g(COAT - 0.29 * L)))
    body += bean(bx[0], bx[1], L * Fr.s, 0)
    for k in (COAT, TIP):
        body += poly([Fr.w((-WIN / 2, g(k))), Fr.w((xb + 11.0, g(k)))], C.CORAL, 0.45, dash="1 0.7")
    xa = Fr.w((xb + 8.0, 0))[0]
    y0, y1 = Fr.w((0, g(COAT)))[1], Fr.w((0, g(TIP)))[1]
    body += C.arrow(xa, y0 + 2.0, xa, y1, w=0.45, hs=1.5, halo=False) + C.arrow(xa, y1 - 2.0, xa, y0, w=0.45, hs=1.5, halo=False)
    xl = Fr.w((xb + 12.0, 0))[0]
    body += label(xl, y0 + 1.3, "30", anchor="start", halo=False) + label(xl, y1 + 1.3, "42", anchor="start", halo=False)
    body += label(41.8, 30.6, "42 − 30 = 12 mm", anchor="end", halo=False)
    save("step-11.svg", SW, SH, body, "Step 11, root length: the left grid of the window frame (CAD, front view), a line every 2 mm, beside "
         "one bean that lies the usual way, its short root hanging from the scar side. Two level dashed lines run to the grid: one "
         "from the coat's edge, at 30, one from the root tip, at 42; a double arrow between them, and the sum: 42 − 30 = 12 mm.",
         page=8, kind="try", step="11", parts_in_state=["frame", "back_plate", "stand"], parts_drawn=["frame"],
         omitted_named_in_caption=["back_plate", "stand"], new_parts=[], arrows=[], shows_answer=False,
         hides="only the usual-way bean, whose root starts on the lower side; never the upside-down or on-its-side bean")


# ================================================================ page 9: turn the window
def step12():
    f = C.frame_v()
    P = C.Proj([f], "top")
    reg = (-WIN / 2 - 10.5, YB - 29.0, -WIN / 2 + 35.0, YB + 8.0)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = f'<clipPath id="c12"><rect x="0.5" y="0.5" width="{SW - 1:.2f}" height="{SH - 1:.2f}"/></clipPath><g clip-path="url(#c12)">'
    body += Fr.draw(lw=0.3)
    q = [Fr.w((-WIN / 2, YB + 10)), Fr.w((-WIN / 2 + 40, YB + 10)), Fr.w((-WIN / 2 + 40, YB - 40)), Fr.w((-WIN / 2, YB - 40))]
    body += poly(q, "none", 0.1, fill=PAPERC, close=True)
    bx = Fr.w((-WIN / 2 + 27.0, YB))
    body += bean(bx[0], bx[1], 14.0 * Fr.s, 0)
    y0, y1 = YB - 4.0, YB - 24.0                      # from the coat's lower edge, 20 mm on the grid
    a, b = Fr.w((-WIN / 2 + 21.0, YB - 2.5)), Fr.w((-WIN / 2 + 33.5, YB - 26.0))
    body += qcard(a[0], a[1], b[0] - a[0], b[1] - a[1]) + "</g>"
    xb = -WIN / 2 + 2.2
    t0, t1 = Fr.w((xb, y0)), Fr.w((xb, y1))
    body += poly([t0, t1], C.CORAL, 0.6) + poly([(t0[0] - 1.2, t0[1]), (t0[0] + 1.2, t0[1])], C.CORAL, 0.6) + poly([(t1[0] - 1.2, t1[1]), (t1[0] + 1.2, t1[1])], C.CORAL, 0.6)
    body += label(t0[0] + 1.2, (t0[1] + t1[1]) / 2 + 1.3, "20 mm", anchor="start", halo=False)
    save("step-12.svg", SW, SH, body, "Step 12: the left grid of the window frame (CAD, front view) by one bean on the bean line; a red "
         "bar beside the grid marks 20 mm. The root is hidden by a question-mark card.", page=9, kind="try", step="12",
         parts_in_state=["frame", "back_plate", "stand"], parts_drawn=["frame"], omitted_named_in_caption=["back_plate", "stand"],
         new_parts=[], arrows=[], shows_answer=False, hides="the root is under a ? card")


def step13():
    f, Fr, body = scene_front((5.0, 1.0, 32.0, 30.0), hide=(-WIN / 2 + 2, -WIN / 2 + 2, WIN / 2 - 2, YB - 8))
    save("step-13.svg", SW, SH, body, "Step 13: the window frame standing in the stand (CAD); the beans are on the bean line and "
         "everything below them is covered by a question-mark card: guess first.", page=9, kind="try", step="13",
         parts_in_state=["frame", "back_plate", "stand"], parts_drawn=["frame", "back_plate", "stand"], new_parts=[], arrows=[],
         shows_answer=False, hides="the roots are under a ? card")


def step14():
    lift = 44.0
    f, its = standing(turned=True, lift=lift)
    P = C.Proj(its, VIEW)
    reg = C.auto_region(P, pad=0.03)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = Fr.draw(lw=0.25, extra=lambda n: window_content(Fr, f, hide=(-WIN / 2 + 1, -WIN / 2 + 1, WIN / 2 - 1, WIN / 2 - 1)) if n == "frame" else "")
    slot = C.feat("stand", "slot")
    tgt = Fr.w(slot)
    src = Fr.w(f.pt((-OUT / 2, 0, -DEPTH / 2)))
    tip = (tgt[0], tgt[1] - 0.6)
    body += C.arrow(src[0] - 6.0, src[1] - 2.0, tip[0] - 6.0, tip[1], w=0.9, hs=2.4)
    cs = [Fr.w(f.pt((x, y, 0.0))) for x in (-OUT / 2, OUT / 2) for y in (-OUT / 2, OUT / 2)]
    xl, yt = min(c[0] for c in cs), min(c[1] for c in cs)
    yb_ = max(c[1] for c in cs)
    body += curved(xl - 1.2, yt + 1.5, xl - 1.2, yb_ - 4.0, bend=0.55, w=0.9, hs=2.6)      # left edge down: counter-clockwise
    ga = Fr.w(f.pt((-OUT / 2 + 5.0, -32.0, 0)))
    xr = max(c[0] for c in cs)
    body += poly([(xr + 2.0, ga[1] - 1.2), ga], C.INK, 0.4) + label(xr + 2.6, ga[1], "grid", anchor="start", halo=False, weight=600)
    ar = {"target": "stand.slot", "tip_gap_mm": gap((tip[0] - 6.0, tip[1]), (tgt[0] - 6.0, tgt[1]))}
    save("step-14.svg", SW, SH, body, "Step 14: the window frame (CAD) turned a quarter turn (a curved arrow): its left edge, the grid "
         "side, now at the bottom, comes down into the stand's slot (an arrow down). The window is covered by a question-mark "
         "card.", page=9, kind="build", step="14", parts_in_state=["frame", "back_plate", "stand"],
         parts_drawn=["frame", "back_plate", "stand"], new_parts=[], no_new_parts_reason="the same parts, turned",
         arrows=[ar], shows_answer=False, hides="the window is covered by a ? card")


def step15():
    """the box the child draws in, on this page: empty but for its title"""
    body = f'<rect x="0.6" y="0.8" width="33.0" height="30.4" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    body += label(17.1, 5.4, "after the turn", halo=False, weight=600)
    body += pencil(34.6, 24.0, L=14.0, ang=-62)
    save("step-15.svg", SW, SH, body, "Step 15: an empty box, titled after the turn, to draw the root tip in; a pencil beside it.",
         page=9, kind="try", step="15", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the box is empty")


# ================================================================ page 10: the empty growth graph
def graph():
    W, H = 168.0, 42.0
    x0, y0, x1, y1 = 22.0, 3.0, 166.0, 34.0
    body = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    for k in range(0, 8):
        y = y1 - (y1 - y0) * k / 7
        body += poly([(x0, y), (x1, y)], "#8d959f", 0.3)
        body += C.text(x0 - 1.5, y + 1.3, str(k * 10), size=LAB, anchor="end", weight=600)
    for d in range(1, 8):
        x = x0 + (x1 - x0) * (d - 0.5) / 7
        body += poly([(x, y0), (x, y1)], "#aab1ba", 0.3)
        body += C.text(x, y1 + 4.2, str(d), size=LAB, weight=600)
    body += label(8.0, y1 + 4.2, "day", halo=False, weight=700)
    body += label(1.0, y0 + 3.6, "mm", anchor="start", halo=False, weight=700)
    save("graph.svg", W, H, body, "An empty growth graph: days 1 to 7 along the bottom, root length 0 to 70 mm up the side.",
         page=10, kind="logbook", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="empty")


# ================================================================ page 13: the science contrast (after the reveal)
def root_path(x, y, pts, w=0.9):
    d = f"M{x:.2f},{y:.2f} " + " ".join(f"Q{a:.2f},{b:.2f} {c:.2f},{e:.2f}" for a, b, c, e in pts)
    return (f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="{w + 0.6:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#f6f1e7" stroke-width="{w:.2f}" stroke-linecap="round"/>')


def contrast():
    W, H = 170.0, 40.0
    body = bean(22.0, 22.0, 11.0, 0, colour="#d9bf8c", wrinkle=True)
    body += label(22.0, 37.0, "dry", halo=False)
    body += C.text(48.0, 23.0, "→", size=LAB * 1.4, weight=800)
    body += bean(74.0, 21.0, 16.0, 0) + label(74.0, 37.0, "soaked", halo=False)
    body += C.text(100.0, 23.0, "→", size=LAB * 1.4, weight=800)
    bx, by = 130.0, 17.0
    body += root_path(bx, by + 3.0, [(bx, by + 9.0, bx - 1.0, by + 18.0)])
    body += bean(bx, by, 16.0, 0)
    # the shoot leaves the bean near the scar too, then curves up beside it
    body += f'<path d="M{bx + 1.6:.2f},{by + 3.6:.2f} C{bx + 5:.2f},{by + 9:.2f} {bx + 11.5:.2f},{by + 6:.2f} {bx + 10.6:.2f},{by - 11:.2f}" fill="none" stroke="{C.LEAF}" stroke-width="1.1" stroke-linecap="round"/>'
    body += f'<ellipse cx="{bx + 12.8:.2f}" cy="{by - 11.8:.2f}" rx="2.6" ry="1.2" fill="{C.LEAF}" transform="rotate(-20 {bx + 12.8:.2f} {by - 11.8:.2f})"/>'
    body += label(bx + 25.0, by - 6.0, "shoot ↑", halo=False) + label(bx + 15.0, by + 15.0, "root ↓", halo=False)
    save("contrast-beans.svg", W, H, body, "Three beans in a row: a small wrinkled dry bean, a bigger smooth soaked bean, and a bean with "
         "a root growing down and a small green shoot with one leaf growing up; each is labelled with a word: dry, soaked, "
         "root, shoot.", page=13, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True,
         hides="after the reveal page")


ALL = ["bom", "cards", "card_strip", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "lie", "step8", "step9",
       "step10", "step11", "step12", "step13", "step14", "step15", "graph", "contrast"]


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
