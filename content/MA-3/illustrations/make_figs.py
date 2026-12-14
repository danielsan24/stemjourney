#!/usr/bin/env python3
"""MA-3 technical figures (stage 3, s3-r9-MA-3): the parts tray (page 2), the three guess cards (page 6) and their strip
(page 8), steps 1-6 (page 7), steps 7-11 (page 8), the colouring grid (page 9), the find table and the eight pots
(page 10) and the two science diagrams (page 13, after the reveal). Writes figures.json.

Every printed part is the CAD solid of experiments/MA-3/cad/ma_3.py, posed by its own functions (cadfig.meshes()). A tipped
board (the book under one foot) is the same solids turned about the bottom corner of the other foot; the pointer then
hangs straight down from the moved peg (it swings on the peg). The book, the folded paper, the table rows and the pencil
are household items, drawn flat. Cells are drawn at print size (1 unit = 1 mm), labels 3.9 mm = 11.06 pt. No characters;
a hand is cadfig.hand(), cut at the wrist. Before page 11 no lentil is drawn in a bin: in the run pictures the bins are
covered by a question-mark card (named in the alt text and in figures.json).

Localization: every label goes through tr() (L10N_LABELS hook of tools/l10n.py); one label is one whole phrase in one <text>.

Run: .venv/bin/python content/MA-3/illustrations/make_figs.py
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
VIEW = (8, -14)           # every board figure: from the child's side (-y), a little above and from the left (rule 9)
QC = "#fff1c2"
BOOKC = "#7a9cc6"
LENTC = "#c9772f"
PARTS = {p["id"]: p for p in json.load(open(os.path.join(C.CAD, "parts.json")))}
HALF_W = I["BOARD_W"] / 2
PIVOT_X = HALF_W + 0.3 + 2.0          # outer face of a foot's end wall (ma_3.foot_use)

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
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.92"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight, colour=colour)


def tag(x, y, s, anchor="middle", col=C.MIST):
    """a new-part tag: ×N and the page-2 name, in a box sized from the (translated) label"""
    t = tr(s)
    w = lab_w(t) + 2.4
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.5"/>'
            + C.text(x0 + 1.2, y, t, size=LAB, anchor="start", weight=700))


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None, extra=""):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}{extra}/>'


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def clip(uid, x, y, w, h, inner):
    return (f'<defs><clipPath id="{uid}"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid})">{inner}</g>')


# ---------------------------------------------------------------- poses
def _ry(a):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def tilt_deg(book=20.0):
    """the board turned about the outer bottom corner of the left foot, the right foot on a book `book` mm thick"""
    return -math.degrees(math.asin(book / (2 * PIVOT_X)))


def tilted(p, a):
    """a world point of the level board, after the tilt a (deg, about the left foot's outer bottom corner)"""
    piv = np.array([-PIVOT_X, 0.0, 0.0])
    return _ry(a) @ (np.array(p, float) - piv) + piv


def assembly(guard=True, feet=True, pointer=True, tilt=0.0, pointer_dz=0.0, flip=False, lift=0.0):
    """the board in its use pose. tilt: the book under the right foot (deg, negative = right side up). flip: upside down,
    turned end over end top towards the child (about the board's middle, held `lift` mm up)."""
    names = ["board"] + (["guard"] if guard else []) + (["foot_l", "foot_r"] if feet else []) + (["pointer"] if pointer else [])
    out = []
    zc = 5.0 + I["BOARD_L"] / 2
    for n in names:
        col = C.COLOUR["foot"] if n.startswith("foot") else None
        if flip:
            out.append(C.Item(n, colour=col, rot=[("x", 180.0)], dy=0.0, dz=2 * zc + lift))
        elif tilt:
            if n == "pointer":     # the pointer hangs straight down from the moved peg
                peg = C.bw((I["PEG_X"], I["PEG_Y"], 0))
                d = tilted(peg, tilt) - peg
                out.append(C.Item(n, dx=d[0], dz=d[2] + pointer_dz))
            else:
                piv = np.array([-PIVOT_X, 0.0, 0.0])
                off = piv - _ry(tilt) @ piv
                out.append(C.Item(n, colour=col, rot=[("y", tilt)], dx=off[0], dz=off[2]))
        else:
            out.append(C.Item(n, colour=col, dz=pointer_dz if n == "pointer" else 0.0))
    return out


_P = {}


def proj(view=VIEW, **kw):
    key = (view, tuple(sorted(kw.items())))
    if key not in _P:
        _P[key] = C.Proj(assembly(**kw), view)
    return _P[key]


def fr(box, view=VIEW, region=None, pad=0.03, extra=(), **kw):
    P = proj(view, **kw)
    if region is None:
        x0, y0, x1, y1 = C.auto_region(P, pad=0.0)
        for xyz in extra:
            px, py = P.p(xyz)
            x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
        dx, dy = (x1 - x0) * pad, (y1 - y0) * pad
        region = (x0 - dx, y0 - dy, x1 + dx, y1 + dy)
    return C.Frame(P, region, box)


def wregion(P, x0, z0, x1, z1, y=-11.5):
    """a projected region round the world box x0..x1, z0..z1 on the face plane"""
    pts = [P.p((x, y, z)) for x in (x0, x1) for z in (z0, z1)]
    return (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))


def table_line(Fr, x0, x1, z=0.0):
    a, b = Fr.w((x0, 0, z)), Fr.w((x1, 0, z))
    return poly([a, b], C.MIST, 0.5)


def book(Fr, x0, x1, t, a=None, dx=0.0):
    """a closed book lying on the table, under the right foot: world x0..x1 along the board, t mm thick"""
    pts = [Fr.w((x0 + dx, -34, 0)), Fr.w((x1 + dx, -34, 0)), Fr.w((x1 + dx, -34, t)), Fr.w((x0 + dx, -34, t))]
    top = [Fr.w((x0 + dx, -34, t)), Fr.w((x1 + dx, -34, t)), Fr.w((x1 + dx, 34, t)), Fr.w((x0 + dx, 34, t))]
    return (poly(top, C.INK, 0.3, fill="#a9c0dd", close=True) + poly(pts, C.INK, 0.3, fill=BOOKC, close=True)
            + poly([Fr.w((x0 + dx + 1.5, -34.2, t * 0.5)), Fr.w((x1 + dx - 1.5, -34.2, t * 0.5))], "#ffffff", 0.3))


def qcard(Fr, a=0.0, uid="q"):
    """the question-mark card over the bins (where the lentils land is the child's result)"""
    corners = [(x, -12.0, z) for x in (-HALF_W - 1, HALF_W + 1) for z in (5.0 + I["BOT_H"] - 1, 5.0 + I["Y_DIV_TOP"] + 3)]
    if a:
        corners = [tilted(c, a) for c in corners]
    pts = [Fr.w(c) for c in corners]
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    w, h = x1 - x0, y1 - y0
    sz = max(LAB, min(w, h) * 0.75)
    return (f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.18:.2f}" fill="{QC}" '
            f'stroke="{C.INK}" stroke-width="0.4"/>' + C.text((x0 + x1) / 2, (y0 + y1) / 2 + sz * 0.36, "?", size=sz, weight=800))


def eye(x, y, s=1.0, right=True):
    k = 1 if right else -1
    return (f'<path d="M{x - 3 * s:.2f},{y:.2f} Q{x:.2f},{y - 2.6 * s:.2f} {x + 3 * s:.2f},{y:.2f} Q{x:.2f},{y + 2.6 * s:.2f} {x - 3 * s:.2f},{y:.2f} Z" '
            f'fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/><circle cx="{x + k * 0.8 * s:.2f}" cy="{y:.2f}" r="{1.05 * s:.2f}" fill="{C.INK}"/>')


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def mini_table(x, y, w, rows, head=True):
    """an empty table: a header row of bins 1-8 and `rows` empty rows"""
    cw = w / 8
    o = ""
    rh = 4.6
    for r in range(rows + (1 if head else 0)):
        for k in range(8):
            fill = "#f2f4f6" if (head and r == 0) else "#ffffff"
            o += f'<rect x="{x + k * cw:.2f}" y="{y + r * rh:.2f}" width="{cw:.2f}" height="{rh:.2f}" fill="{fill}" stroke="{C.INK}" stroke-width="0.3"/>'
            if head and r == 0:
                o += C.text(x + (k + 0.5) * cw, y + 3.8, str(k + 1), size=LAB, weight=700)
    return o


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""

    def cell(names, box, view=(6, -14)):
        P = C.Proj([C.Item(n, colour=C.COLOUR["foot"] if n.startswith("foot") else None) for n in names], view)
        Fr = C.Frame(P, C.auto_region(P, pad=0.02), box)
        return Fr, Fr.paint(None, 0.22)

    Fr, g = cell(["board"], (2.0, 0.6, 40.0, 26.0))
    body += g + tag(22.0, H - 1.6, f"×{PARTS['board']['qty']} board")
    pk = Fr.w(C.feat("board", "peg"))
    body += label(pk[0] + 9.0, pk[1] + 3.0, "peg", anchor="start", halo=False) + C.arrow(pk[0] + 8.6, pk[1] + 1.8, pk[0] + 1.4, pk[1] + 0.4, w=0.4, hs=1.3)
    Fr, g = cell(["guard"], (52.0, 0.6, 40.0, 26.0))
    body += g + tag(72.0, H - 1.6, f"×{PARTS['guard']['qty']} guard")
    Fr, g = cell(["foot_r"], (102.0, 6.0, 30.0, 18.0), view=(30, -30))
    body += g + tag(117.0, H - 1.6, f"×{PARTS['foot']['qty']} foot")
    P = C.Proj([C.Item("pointer")], (6, -14))
    Fr = C.Frame(P, C.auto_region(P, pad=0.02), (142.0, 0.6, 36.0, 26.0))
    body += Fr.paint(None, 0.22) + tag(160.0, H - 1.6, f"×{PARTS['pointer']['qty']} pointer")
    save("bom.svg", W, H, body, "What you need, the printed parts (CAD renders): the board with rows of pins, bins 1 to 8, the hopper "
         "at the top and the pointer's peg in the top right corner (×1); the guard, an open grid with the middle mark and an up arrow "
         "(×1); the foot (×2); the pointer with its big hole at the top (×1).",
         page=2, kind="bom", parts_in_state=["board", "guard", "foot", "pointer"], parts_drawn=["board", "guard", "foot", "pointer"],
         new_parts=[{"id": k, "qty": PARTS[k]["qty"]} for k in ("board", "guard", "foot", "pointer")],
         arrows=[{"target": "board.peg", "tip_gap_mm": 1.4}], shows_answer=False, hides="no lentils, no clear cover")


# ================================================================ page 6 / 8: guess cards (bars, never the board)
SHAPES = {"tall": [0.08, 0.1, 0.12, 1.0, 1.0, 0.12, 0.1, 0.08], "flat": [0.5] * 8,
          "hill": [0.1, 0.28, 0.6, 0.95, 0.95, 0.6, 0.28, 0.1]}
SHAPES["tall"] = [0.0] * 8
CARDC = {"tall": C.CORAL, "flat": C.LEAF, "hill": C.SKY}
GUESS = [("card-tall.svg", "tall", "one tall pile"), ("card-flat.svg", "flat", "flat"), ("card-hill.svg", "hill", "a hill")]
GALT = {"tall": "one tall bar in the middle of eight places, the others empty", "flat": "eight bars all the same height",
        "hill": "eight bars, low at both ends and tall in the middle"}


def bars(x, y, w, h, kind):
    o = poly([(x, y + h), (x + w, y + h)], C.INK, 0.45)
    bw = w / 8
    for k, v in enumerate(SHAPES[kind]):
        if v > 0:
            o += f'<rect x="{x + k * bw + 0.5:.2f}" y="{y + h - v * h:.2f}" width="{bw - 1.0:.2f}" height="{v * h:.2f}" fill="{CARDC[kind]}" stroke="{C.INK}" stroke-width="0.3"/>'
        else:
            o += f'<rect x="{x + k * bw + 0.5:.2f}" y="{y + h - 0.6:.2f}" width="{bw - 1.0:.2f}" height="0.6" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.25"/>'
    if kind == "tall":
        o += f'<rect x="{x + 3.5 * bw + 0.5:.2f}" y="{y:.2f}" width="{bw - 1.0:.2f}" height="{h:.2f}" fill="{CARDC[kind]}" stroke="{C.INK}" stroke-width="0.3"/>'
    return o


def guess_cards():
    W, H = 56.0, 30.0
    for name, kind, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += bars(8.0, 3.0, 40.0, 18.0, kind) + C.text(W / 2, H - 3.0, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: {GALT[kind]}; the words '{word}' under it. Bars only, no board, no lentils.", page=6,
             kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
             hides="one option of three, all offered; drawn as bars, never as lentils in the board's bins")
    W, H = 182.0, 19.0
    body = ""
    for i, (name, kind, word) in enumerate(GUESS):
        x0 = 4.0 + i * 60.0
        body += f'<rect x="{x0:.2f}" y="0.4" width="54" height="{H - 0.8}" rx="2.0" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
        body += f'<rect x="{x0 + 3:.2f}" y="{H - 7.6:.2f}" width="5" height="5" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
        body += bars(x0 + 12.0, 1.8, 30.0, 9.0, kind) + C.text(x0 + 31.0, H - 2.6, tr(word), size=LAB, weight=800)
    save("cards.svg", W, H, body, "The three guess cards again, in a row, each with an empty tick box: one tall pile (one tall bar in "
         "the middle), flat (eight equal bars), a hill (low at both ends, tall in the middle).", page=8, kind="guess",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="all three options offered, none marked")


# ================================================================ page 7: steps 1-6 (56 x 22 mm)
SW, SH = 56.0, 22.0
ALL = ["board", "guard", "foot", "pointer"]


def step1():
    low = 12.0
    P = proj(pointer=False)
    reg = wregion(P, -PIVOT_X - 4, -low - 2, PIVOT_X + 4, 40.0)
    Fr = C.Frame(P, reg, (1.0, 1.0, SW - 2.0, SH - 2.0))
    inner = Fr.paint(["board", "guard"], 0.25)
    ox, oy = Fr.w((0, 0, -low))[0] - Fr.w((0, 0, 0))[0], Fr.w((0, 0, -low))[1] - Fr.w((0, 0, 0))[1]
    inner += f'<g transform="translate({ox:.2f},{oy:.2f})">{Fr.paint(["foot_l", "foot_r"], 0.25)}</g>'
    body = clip("s1", 0, 0, SW, SH, inner)
    arrows = []
    for n in ("left", "right"):
        f = C.feat("foot", "foot_" + n)
        tx, ty = Fr.w(f)
        body += C.arrow(tx, ty + oy + 1.5, tx, ty + 0.6, w=0.6, hs=1.7, colour=C.CORAL)
        arrows.append({"target": "foot.foot_" + n, "tip_gap_mm": round(gap(Fr, (tx, ty + 0.6), f), 2)})
    body += tag(SW / 2, SH - 1.2, f"×{PARTS['foot']['qty']} foot")
    save("step-1.svg", SW, SH, body, "Step 1: the bottom end of the board, guard towards the reader; a foot below each bottom corner, slot "
         "up, and an arrow pushing each foot up onto its corner. Top of the board not shown.",
         page=7, kind="build", step="1", parts_in_state=["board", "guard", "foot"], parts_drawn=["board", "guard", "foot"],
         omitted_named_in_caption=[], new_parts=[{"id": "foot", "qty": 2}], arrows=arrows, shows_answer=False,
         hides="the top of the board is cut off by the frame (named in the alt text); no lentils drawn")


def step2():
    P = proj(pointer=False)
    reg = C.auto_region(P, pad=0.03)
    Fr = C.Frame(P, reg, (16.0, 1.0, 24.0, SH - 2.0))
    body = table_line(Fr, -80, 80) + Fr.paint(None, 0.22)
    g = C.feat("guard", "up_arrow")
    gx, gy = Fr.w(g)
    body += label(1.0, 13.0, "guard", anchor="start", halo=False) + C.arrow(2.5, 9.2, gx - 0.4, gy + 0.6, w=0.45, hs=1.4)
    body += eye(48.0, 12.0, 1.0, right=False) + label(SW - 0.5, 19.5, "you", anchor="end", halo=False)
    save("step-2.svg", SW, SH, body, "Step 2: the board standing on the table in its two feet, the guard facing the reader; a label "
         "'guard' with an arrow to it, and an eye marked 'you' in front.", page=7, kind="build", step="2",
         parts_in_state=["board", "guard", "foot"], parts_drawn=["board", "guard", "foot"], new_parts=[],
         no_new_parts_reason="the board is stood up: nothing new is fitted",
         arrows=[{"target": "guard.up_arrow", "tip_gap_mm": 0.7}], shows_answer=False, hides="no lentils drawn")


def step3():
    lift = 7.3     # the big hole over the peg's head (ma_3 KEY_L - (PTR_SLOT - NECK_D) / 2)
    P = proj(pointer=True)
    peg = C.feat("board", "peg")
    reg = wregion(P, peg[0] - 22, peg[2] - 26, peg[0] + 14, peg[2] + 16)
    Fr = C.Frame(P, reg, (20.0, 0.5, 35.0, SH - 1.0))
    ox, oy = Fr.w((0, 0, lift))[0] - Fr.w((0, 0, 0))[0], Fr.w((0, 0, lift))[1] - Fr.w((0, 0, 0))[1]
    inner = Fr.paint(["board", "guard"], 0.3) + f'<g transform="translate({ox:.2f},{oy:.2f})">{Fr.paint(["pointer"], 0.3)}</g>'
    body = clip("s3", 18.0, 0, SW - 18.0, SH, inner)
    kx, ky = Fr.w(C.feat("pointer", "keyhole") + [0, 0, 0])
    px, py = Fr.w(peg)
    body += C.arrow(px - 7.0, py - 4.0, px - 7.0, py + 4.0, w=0.6, hs=1.6, colour=C.CORAL)
    body += label(1.0, 12.0, "peg", anchor="start", halo=False) + C.arrow(3.5, 13.6, px - 1.6, py + 0.2, w=0.4, hs=1.3)
    body += tag(1.0, 5.0, f"×{PARTS['pointer']['qty']} pointer", anchor="start")
    save("step-3.svg", SW, SH, body, "Step 3: close-up of the top right corner of the board: the pointer held just above, its big hole over "
         "the peg's head, and an arrow down; the label 'peg'. The rest of the board and the pointer's tip are outside the frame.",
         page=7, kind="build", step="3", parts_in_state=["board", "guard", "foot", "pointer"], parts_drawn=["board", "guard", "pointer"],
         omitted_named_in_caption=["foot"], new_parts=[{"id": "pointer", "qty": 1}],
         arrows=[{"target": "board.peg", "tip_gap_mm": round(math.hypot(px - 1.6 - px, 0.2), 2)}], shows_answer=False,
         hides="close-up: feet and lower board outside the frame (named in the alt text)")


def tilted_board(box, book_t=20.0, hands=True, book_dx=0.0, card=False):
    a = tilt_deg(book_t)
    P = proj(tilt=a)
    reg = C.auto_region(P, pad=0.03)
    reg = (reg[0] - 4, reg[1] - 2, reg[2] + 22, reg[1] + 95)
    Fr = C.Frame(P, reg, box)
    bx0, bx1 = PIVOT_X - 30, PIVOT_X + 6
    o = table_line(Fr, -90, 110) + book(Fr, bx0, bx1, book_t, dx=book_dx) + Fr.paint(None, 0.2)
    o = clip("tb%d" % int(box[2]), box[0], box[1], box[2], box[3], o)
    if card:
        o += qcard(Fr, a)
    return Fr, a, o


def step4():
    Fr, a, body = tilted_board((8.0, 1.0, 36.0, SH - 2.0), book_dx=10.0)
    top_l = Fr.w(tilted(C.bw((-HALF_W, 70.0, 0)), a))
    body += C.hand(top_l[0] - 3.0, top_l[1], s=0.32, ang=180, press=True)
    bk = Fr.w((PIVOT_X - 12 + 10.0, -34, 10.0))
    body += C.hand(bk[0] + 9.0, bk[1] + 1.0, s=0.32, ang=0, press=True) + C.arrow(bk[0] + 6.0, bk[1] - 2.5, bk[0] - 2.0, bk[1] - 2.5, w=0.55, hs=1.6, colour=C.CORAL)
    body += tag(SW - 0.5, 5.0, "book", anchor="end")
    save("step-4.svg", SW, SH, body, "Step 4: the board tipped a little; a grown-up's hand (cut at the wrist) holds its top left side; a "
         "second hand slides a book under the right foot, with an arrow. The bins are empty: no lentils are drawn.", page=7, kind="try",
         step="4", parts_in_state=ALL, parts_drawn=ALL, new_parts=[], no_new_parts_reason="household book only (Needed list)",
         arrows=[], shows_answer=False, hides="no lentils drawn in the bins; the run has not happened")


def mini(box, flip=False, pointer=True, pointer_dz=0.0):
    P = proj(pointer=pointer, flip=flip, pointer_dz=pointer_dz)
    reg = C.auto_region(P, pad=0.03)
    if pointer_dz:
        reg = (reg[0], reg[1], reg[2], reg[3])
    Fr = C.Frame(P, reg, box)
    return Fr, Fr.paint(None, 0.18)


def no_icon(x, y, r, inner):
    """a small icon with a Coral ring and slash over it (do not do this)"""
    return (inner + f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{C.CORAL}" stroke-width="0.5"/>'
            f'<path d="M{x - r * 0.7:.2f},{y - r * 0.7:.2f} L{x + r * 0.7:.2f},{y + r * 0.7:.2f}" stroke="{C.CORAL}" stroke-width="0.5"/>')


def step5():
    """fix-r9-MA-3-r1 (D r1 #7): four numbered mini-frames (a) pointer off, (b) turn end over end, top towards you, two
    hands on the sides, not like a wheel, (c) upside down, count of 5, (d) back in its feet, hands off, pointer back on"""
    body = ""
    FW, Y0 = 12.2, 5.4
    xs = [0.6, 14.6, 28.6, 42.6]
    for i, x in enumerate(xs):
        body += C.badge(x + 2.4, 2.8, "abcd"[i], r=2.6, size=LAB)
        if i < 3:
            body += C.arrow(x + FW + 0.2, SH / 2 + 2, x + FW + 1.6, SH / 2 + 2, w=0.4, hs=1.0, colour=C.MIST, halo=False)
    # (a) the pointer lifted off the peg
    Fr, g = mini((xs[0], Y0, FW, SH - Y0 - 0.5), pointer_dz=14.0)
    body += g
    kx, ky = Fr.w(C.feat("pointer", "keyhole") + [0, 0, 14.0])
    body += C.arrow(kx + 1.6, ky + 1.0, kx + 1.6, ky - 2.6, w=0.45, hs=1.2, colour=C.CORAL)
    # (b) two hands on the sides; the top comes towards you, end over end (arc in side view); no wheel turn
    Fr, g = mini((xs[1] + 1.2, Y0 + 1.0, FW - 2.4, SH - Y0 - 1.5), pointer=False)
    body += g
    lx, ly = Fr.w((-HALF_W, -10, 60.0))
    rx, ry = Fr.w((HALF_W, -10, 60.0))
    body += C.hand(lx - 0.8, ly, s=0.2, ang=180, press=True) + C.hand(rx + 0.8, ry, s=0.2, ang=0, press=True)
    cx = (lx + rx) / 2
    body += C.arc_arrow(cx, ly - 2.0, 2.4, 6.5, 95, -60, w=0.45, hs=1.1, colour=C.CORAL)
    wx, wy = xs[1] + FW - 1.2, 3.0
    body += no_icon(wx, wy, 2.2, C.arc_arrow(wx, wy, 1.3, 1.3, 120, -150, w=0.3, hs=0.7, colour=C.INK))
    # (c) upside down, count of 5
    Fr, g = mini((xs[2] + 1.0, Y0, FW - 3.0, SH - Y0 - 0.5), flip=True, pointer=False)
    body += g
    body += C.text(xs[2] + FW - 0.6, SH - 1.2, "5", size=LAB, weight=800)
    # (d) back in its feet, the pointer hung back on, hands off
    Fr, g = mini((xs[3], Y0, FW, SH - Y0 - 0.5))
    body += g
    body += no_icon(xs[3] + FW - 1.2, 3.0, 2.2, C.hand(xs[3] + FW - 1.0, 3.0, s=0.13, ang=-90, press=True))
    save("step-5.svg", SW, SH, body, "Step 5, one run, four small pictures a, b, c, d with arrows between them: (a) the pointer lifted "
         "off the peg (arrow up); (b) two hands (cut at the wrist) hold the board by its sides and a curved arrow shows the top "
         "coming towards you, end over end; a small wheel-turn sign is crossed out; (c) the board upside down and the number 5; "
         "(d) the board standing in its feet again, the pointer hanging back on its peg, a crossed-out hand: hands off. The bins "
         "are not shown filled: no lentils are drawn.", page=7, kind="try", step="5", parts_in_state=ALL, parts_drawn=ALL,
         new_parts=[], no_new_parts_reason="a run: nothing is fitted", arrows=[{"target": "pointer.keyhole", "tip_gap_mm": 2.6}],
         shows_answer=False, hides="no lentils drawn; where they land is the child's result")


def step6():
    body = mini_table(3.0, 4.0, 46.0, 1)
    body += pencil(42.0, 16.5, s=0.8, ang=-30)
    body += label(3.0, SH - 0.8, "book run", anchor="start", halo=False)
    save("step-6.svg", SW, SH, body, "Step 6: an empty table row under the bin numbers 1 to 8, labelled 'book run', and a pencil.",
         page=7, kind="try", step="6", parts_in_state=[], parts_drawn=[], new_parts=[], no_new_parts_reason="writing only",
         arrows=[], shows_answer=False, hides="the row is empty")


# ================================================================ page 8: steps 7-11 (33 x 20 mm)
TW, TH = 33.0, 20.0


def step7():
    Fr, a, body = tilted_board((4.0, 1.0, 28.0, TH - 2.0), book_dx=0.0)
    top_l = Fr.w(tilted(C.bw((-HALF_W, 70.0, 0)), a))
    body += C.hand(top_l[0] - 2.2, top_l[1], s=0.24, ang=180, press=True)
    bk = Fr.w((PIVOT_X - 12, -34, 10.0))
    body += C.arrow(bk[0] - 2.0, bk[1] - 3.5, bk[0] + 6.0, bk[1] - 3.5, w=0.5, hs=1.4, colour=C.CORAL)
    save("step-7.svg", TW, TH, body, "Step 7: the board tipped on the book; a grown-up's hand (cut at the wrist) holds its left side; an "
         "arrow pulls the book away to the right. No lentils are drawn.", page=8, kind="try", step="7", parts_in_state=ALL,
         parts_drawn=ALL, new_parts=[], no_new_parts_reason="the book is taken away", arrows=[], shows_answer=False,
         hides="no lentils drawn")


def step8():
    P = proj()
    tip = C.feat("pointer", "tip")
    reg = wregion(P, tip[0] - 12, tip[2] - 11, tip[0] + 12, tip[2] + 9, y=-14)
    Fr = C.Frame(P, reg, (6.0, 0.5, 26.0, TH - 1.0))
    body = clip("s8", 5.0, 0, TW - 5.0, TH, Fr.paint(["board", "guard", "pointer"], 0.35))
    tx, ty = Fr.w(tip)
    mm = C.feat("guard", "middle_mark")
    mx, my = Fr.w(mm)
    body += eye(2.8, ty, 0.8, right=True) + poly([(5.0, ty), (tx - 1.0, ty)], C.MIST, 0.35, dash="0.9 0.7")
    # fix-r9-MA-3-r1 (D r1 #8): the middle mark drawn longer and Coral, labelled, the tip on it with a tick
    body += poly([(mx, my - 3.2), (mx, my + 1.2)], C.CORAL, 0.9)
    body += label(mx + 1.2, TH - 1.0, "middle mark", anchor="middle", size=LAB, colour=C.CORAL)
    body += poly([(mx + 3.0, my - 4.4), (mx + 4.0, my - 3.2), (mx + 6.0, my - 6.2)], C.INK, 0.6)
    save("step-8.svg", TW, TH, body, "Step 8: close-up at eye level: the pointer's tip on the middle mark (drawn long and Coral, labelled middle mark, a tick beside it), a side line to "
         "the left and to the right; an eye on the left looks level with the tip (dashed line).", page=8, kind="try", step="8",
         parts_in_state=ALL, parts_drawn=["board", "guard", "pointer"], omitted_named_in_caption=["foot"], new_parts=[],
         no_new_parts_reason="a check", arrows=[], shows_answer=False,
         hides="close-up: the tip on the mark is the set-up check, not a result; no lentils drawn")


def step9():
    P = proj(pointer=False)
    reg = wregion(P, 8.0, 5.0 + 5.0, 42.0, 5.0 + 26.0)
    Fr = C.Frame(P, reg, (0.5, 0.5, TW - 1.0, 17.0))
    body = clip("s9", 0, 0, TW, TH, Fr.paint(["board", "guard"], 0.25))
    n6 = C.feat("board", "number_6")
    x6, y6 = Fr.w(n6)
    body += C.hand(x6 + 0.3, y6 + 6.0, s=0.36, ang=90, press=True)
    # fix-r9-MA-3-cc (D r2 #5): the chosen bin ringed with a star, and the 'my bin' cell holding the same number
    body += f'<circle cx="{x6:.2f}" cy="{y6:.2f}" r="2.3" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    body += (f'<rect x="0.6" y="0.6" width="19.0" height="5.4" fill="#fff" stroke="{C.INK}" stroke-width="0.35"/>'
             f'<line x1="14.0" y1="0.6" x2="14.0" y2="6.0" stroke="{C.INK}" stroke-width="0.35"/>')
    body += label(7.3, 4.6, "my bin", halo=False) + label(16.8, 4.6, "6", size=LAB, colour=C.CORAL, halo=False)
    save("step-9.svg", TW, TH, body, "Step 9: close-up of the bottom strip of the board with the bin numbers 1 to 8 cut in it; a finger "
         "(hand cut at the wrist) points at number 6, which is ringed in Coral; a small table cell 'my bin' at the top left holds the same number 6. The bins above are outside the frame.", page=8, kind="try", step="9",
         parts_in_state=ALL, parts_drawn=["board", "guard"], omitted_named_in_caption=["foot", "pointer"], new_parts=[],
         no_new_parts_reason="a choice", arrows=[{"target": "board.number_6", "tip_gap_mm": 1.2}], shows_answer=False,
         hides="the bins are outside the frame")


def step10():
    P = proj()
    Fr = C.Frame(P, C.auto_region(P, pad=0.03), (10.0, 0.5, 14.0, TH - 1.0))
    # fix-r9-MA-3-r1 (D r1 #8): the first lentil landing in one bin, a star on it (as on page 11), no pile drawn
    body = Fr.paint(None, 0.18) + lentils_in_bins(Fr, [0, 0, 1, 0, 0, 0, 0, 0], r=2.6)
    xb = float(C.FEAT[("board", "bin_3")]["xyz"][0])
    cx, cy = Fr.w((xb, -9.0, 5.0 + I["BOT_H"] + 17.0))
    r = 1.5
    pts = [(cx + (r if k % 2 == 0 else r * 0.45) * math.sin(math.pi * k / 5), cy - (r if k % 2 == 0 else r * 0.45) * math.cos(math.pi * k / 5)) for k in range(10)]
    body += '<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f' Z" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
    body += eye(28.0, 13.0, 0.9, right=False) + C.text(4.0, 8.0, "5", size=LAB, weight=800)
    save("step-10.svg", TW, TH, body, "Step 10: the board standing during a run; the first lentil has landed in one bin, a star on it; "
         "an eye watches; the number 5 for the count. No other lentil is drawn.", page=8, kind="try", step="10", parts_in_state=ALL, parts_drawn=ALL, new_parts=[],
         no_new_parts_reason="a run", arrows=[], shows_answer=False, hides="only the first lentil is drawn; the pile is the child's result")


def step11():
    body = mini_table(1.0, 3.0, 31.0, 1)
    body += pencil(25.0, 15.5, s=0.6, ang=-30)
    save("step-11.svg", TW, TH, body, "Step 11: an empty table row under the bin numbers 1 to 8, and a pencil.", page=8, kind="try",
         step="11", parts_in_state=[], parts_drawn=[], new_parts=[], no_new_parts_reason="writing only", arrows=[],
         shows_answer=False, hides="the row is empty")


# ================================================================ page 9: the colouring grid
def grid():
    W = 182.0
    n, sq = 25, 3.0
    cw = 16.0
    x0 = (W - 8 * cw) / 2
    y0 = 2.0
    body = ""
    for k in range(8):
        for j in range(n):
            body += f'<rect x="{x0 + k * cw + (cw - 9) / 2:.2f}" y="{y0 + j * sq:.2f}" width="9" height="{sq:.2f}" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.25"/>'
        body += C.text(x0 + k * cw + cw / 2, y0 + n * sq + 5.0, str(k + 1), size=LAB, weight=800)
    body += poly([(x0, y0 + n * sq), (x0 + 8 * cw, y0 + n * sq)], C.INK, 0.5)
    body += label(x0 - 2.0, y0 + n * sq - 1.0, "run 1", anchor="end", halo=False)
    body += label(x0 - 2.0, y0 + n * sq + 5.0, "bin", anchor="end", halo=False)
    for v in (5, 10, 15, 20, 25):
        body += C.text(x0 + 8 * cw + 2.0, y0 + (n - v) * sq + 3.0, str(v), size=LAB, anchor="start", weight=600, colour=C.MIST)
    H = y0 + n * sq + 7.0
    save("grid.svg", W, H, body, "An empty colouring grid: 8 columns of 25 squares, numbered 1 to 8 along the bottom (bins), 5 to 25 up "
         "the right side, labelled 'run 1'.", page=9, kind="try", step="12", parts_in_state=[], parts_drawn=[], new_parts=[],
         no_new_parts_reason="colouring only", arrows=[], shows_answer=False, hides="every square empty")


# ================================================================ page 10: find table and pots
def find_table():
    W = 182.0
    cols = [("80 lentils made…", 50.0), ("one tall pile", 44.0), ("flat", 44.0), ("a hill", 44.0)]
    rows = [("my guess (tick)", 8.0), ("what I saw (tick)", 8.0)]
    body = ""
    x = 0.0
    xs = []
    hh = 13.0
    for i, (name, w) in enumerate(cols):
        xs.append((x, w))
        body += f'<rect x="{x:.2f}" y="0.5" width="{w:.2f}" height="{hh:.2f}" fill="#f2f4f6" stroke="{C.INK}" stroke-width="0.35"/>'
        if i == 0:
            body += label(x + 1.6, 8.6, name, anchor="start", halo=False)
        else:
            kind = GUESS[i - 1][1]
            body += bars(x + 3.0, 2.0, 12.0, 9.0, kind) + label(x + 17.0, 8.6, name, anchor="start", halo=False)
        x += w
    y = hh + 0.5
    for name, h in rows:
        for i, (x0, w) in enumerate(xs):
            body += f'<rect x="{x0:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
            if i == 0:
                body += label(x0 + 1.6, y + 5.8, name, anchor="start", halo=False)
            else:
                body += f'<rect x="{x0 + w / 2 - 2.5:.2f}" y="{y + 1.5:.2f}" width="5" height="5" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
        y += h
    save("find-table.svg", W, y + 0.5, body, "A table to tick: 80 lentils made… one tall pile, flat or a hill (each with its card's bars). "
         "Rows: my guess (tick) and what I saw (tick); every box empty.", page=10, kind="guess", parts_in_state=[], parts_drawn=[],
         arrows=[], shows_answer=False, hides="all boxes empty")


def pots():
    W, H = 182.0, 22.0
    body = ""
    for k in range(8):
        cx = 11.5 + k * 22.7
        body += (f'<path d="M{cx - 8:.2f},3 L{cx + 8:.2f},3 L{cx + 6.2:.2f},{H - 1.0:.2f} L{cx - 6.2:.2f},{H - 1.0:.2f} Z" fill="#ffffff" '
                 f'stroke="{C.INK}" stroke-width="0.45"/><rect x="{cx - 8.8:.2f}" y="1.6" width="17.6" height="2.4" rx="1" fill="#eef1f4" stroke="{C.INK}" stroke-width="0.4"/>')
        body += C.text(cx, 9.4, str(k + 1), size=LAB, weight=800)
        body += f'<rect x="{cx - 5:.2f}" y="11.4" width="10" height="7" rx="0.8" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.35" stroke-dasharray="0.8 0.6"/>'
    save("pots.svg", W, H, body, "Eight yoghurt pots in a row, numbered 1 to 8, each with an empty space to write how many stickers.",
         page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="every space empty")


# ================================================================ page 13: the science (after the reveal)
LEVEL = [1, 5, 13, 21, 20, 13, 6, 1]


def lentils_in_bins(Fr, counts, a=0.0, rng=None, r=1.6):
    """small lentils lying in the bins (after the reveal only): 3 across a bin, stacked from the bin floor"""
    rng = rng or np.random.default_rng(34)
    o = ""
    for k, n in enumerate(counts):
        xc = float(C.FEAT[("board", f"bin_{k + 1}")]["xyz"][0])
        for i in range(n):
            row, col = divmod(i, 3)
            x = xc + (col - 1) * 3.6 + rng.uniform(-0.5, 0.5)
            z = 5.0 + I["BOT_H"] + 1.8 + row * 2.6 + rng.uniform(-0.3, 0.3)
            p = (x, -9.0, z)
            if a:
                p = tilted(p, a)
            px, py = Fr.w(p)
            rr = r * Fr.s * 1.0
            o += f'<ellipse cx="{px:.2f}" cy="{py:.2f}" rx="{rr:.2f}" ry="{rr * 0.8:.2f}" fill="{LENTC}" stroke="#7a4417" stroke-width="0.15"/>'
    return o


def science():
    W, H = 56.0, 50.0
    P = C.Proj([C.Item("board")], (0, 0))
    reg = wregion(P, -HALF_W - 1, 5.0 + 9.0, HALF_W + 1, 5.0 + I["Y_GATE"] + 6, y=-9.2)
    box = (1.0, 1.0, 54.0, 40.0)
    Fr = C.Frame(P, reg, box)
    base = clip("why", 0, 0, W, 42.0, Fr.paint(None, 0.22))
    # one lentil's zigzag: from the gate, left or right at every row
    path = [(0.0, I["Y_GATE"])]
    x = 0.0
    for j, s in zip(range(1, I["ROWS"] + 1), (1, -1, 1, 1, -1, -1, 1)):
        y = I["Y_ROW"][j]
        path.append((x, y + 3.5))
        x += s * I["P"] / 2
        path.append((x, y - 3.5))
    path.append((x, I["Y_DIV_TOP"] + 2.0))
    pts = [Fr.w(C.bw((px, py, 9.0))) for px, py in path]
    one = base + poly(pts, C.CORAL, 0.7)
    gx, gy = pts[0]
    one += f'<ellipse cx="{gx:.2f}" cy="{gy - 1.4:.2f}" rx="1.8" ry="1.4" fill="{LENTC}" stroke="#7a4417" stroke-width="0.2"/>'
    qx, qy = Fr.w(C.bw((-26.0, I["BOT_H"] + 12, 9.0)))
    one += C.text(qx, qy + 5, "?", size=12.0, weight=800, colour=C.CORAL)
    one += label(W / 2, H - 2.0, "one lentil", halo=False)
    save("why-one.svg", W, H, one, "Science diagram 1 (after the reveal): the board's pins seen from the front; one lentil's zigzag path "
         "from the gate, left or right at every row of pins; a big question mark over the bins. Label: one lentil.", page=13,
         kind="science", parts_in_state=["board"], parts_drawn=["board"], omitted_named_in_caption=["guard", "foot", "pointer"],
         arrows=[], shows_answer=True, hides="after the reveal (page 13); guard, feet and pointer left out (the label says one lentil)")
    reg2 = wregion(P, -HALF_W - 1, 5.0 + 9.0, HALF_W + 1, 5.0 + 78.0, y=-9.2)
    Fr = C.Frame(P, reg2, (1.0, 1.0, 54.0, 34.0))
    many = clip("why2", 0, 0, W, 36.0, Fr.paint(None, 0.22)) + lentils_in_bins(Fr, LEVEL, r=1.5)
    for k, wd in enumerate(json.load(open(os.path.join(C.CAD, "oracle.json")))["ways_down"]):
        cx, cy = Fr.w(C.bw((C.FEAT[("board", f"bin_{k + 1}")]["xyz"][0], 8.0, 9.0)))
        many += C.text(cx, 41.0, str(wd), size=LAB, weight=800, colour=C.SKY)
    many += label(2.0, H - 1.0, "80 lentils", anchor="start", halo=False) + label(W - 2.0, H - 1.0, "ways down", anchor="end", halo=False, colour=C.SKY)
    save("why-many.svg", W, H, many, "Science diagram 2 (after the reveal): the same board with 80 lentils in bins 1 to 8 making a hill, "
         "tall in the middle and low at the edges; under the bins the number of ways down: 1, 7, 21, 35, 35, 21, 7, 1. Labels: 80 "
         "lentils, ways down.", page=13, kind="science", parts_in_state=["board"], parts_drawn=["board"],
         omitted_named_in_caption=["guard", "foot", "pointer"], arrows=[], shows_answer=True, hides="after the reveal (page 13)")


def main():
    bom()
    guess_cards()
    step1()
    step2()
    step3()
    step4()
    step5()
    step6()
    step7()
    step8()
    step9()
    step10()
    step11()
    grid()
    find_table()
    pots()
    science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
