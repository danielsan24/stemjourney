#!/usr/bin/env python3
"""LO-1 technical figures (stage 3, s3-r9-LO-1): the parts tray (page 2), the three guess cards (page 6) and their strip
(page 9), steps 1-6 (page 7), steps 7-10 (page 8), steps 11-14 (page 9) and the two science diagrams (page 13, after the
reveal). Writes figures.json.

Every printed part is the CAD solid of experiments/LO-1/cad/lo_1.py posed by lo_1.posed(0) (cadfig.meshes); a turned
inner disc is the same solid turned about the pin axis by clicks * lo_1.STEP (counter-clockwise from above = star way, as
lo_1.posed(rot_clicks)); a part that is fitted in a step is the same solid lifted along z. Steps 1-3 are seen from the
child's side a little above (SLANT); steps 4-14 and the science straight from above (TOP); the letter A is at the top in
every figure (rule 9).

Answer discipline: before page 11 no figure shows the inner letters next to the outer letters of a turned wheel. In every
turned state (steps 5, 8, 9, 11-14) the inner letter ring is covered by a question-mark band (named in the alt text and
in figures.json). Steps 4, 6, 7 show the start (the two dots together, A next to A), which reads no word.

Cells are drawn at print size (1 unit = 1 mm), labels 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. Localization: every label goes through tr() (L10N_LABELS hook of tools/l10n.py).

Run: .venv/bin/python content/LO-1/illustrations/make_figs.py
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
TOP = (90, 0)
SLANT = (38, 0)
QC = "#fff1c2"
PARTS = {p["id"]: p for p in json.load(open(os.path.join(C.CAD, "parts.json")))}
NAME = {"outer": "outer_disc", "inner": "inner_disc", "pin": "pin"}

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
    """a new-part tag: ×N and the page-2 name"""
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


def poly(pts, col, w, fill="none", close=False, dash=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


# ---------------------------------------------------------------- the wheel (CAD), one projection per pose
_P = {}


def proj(view=TOP, clicks=0, inner=True, pin=True, pin_dz=0.0, inner_dz=0.0):
    key = (view, clicks, inner, pin, pin_dz, inner_dz)
    if key not in _P:
        _P[key] = C.Proj(C.items(inner=inner, pin=pin, clicks=clicks, pin_dz=pin_dz, inner_dz=inner_dz), view)
    return _P[key]


def fr(box, pad=0.02, **kw):
    P = proj(**kw)
    return C.Frame(P, C.auto_region(P, pad=pad), box)


def inner_feat(name, clicks):
    """a feature of the inner disc, turned with the disc (lo_1.posed: Rot about z by clicks * STEP)"""
    return C.Item("inner", rot_z=clicks * I["STEP"]).pt(C.feat("inner_disc", name))


def outer_feat(name):
    return tuple(C.feat("outer_disc", name))


def circle_pts(Fr, r, z, n=96):
    return [Fr.w((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z)) for k in range(n + 1)]


def qband(Fr):
    """the question-mark band over the inner letter ring (r 33.5 to 46.5 mm, the letters and the inner start dot):
    which inner letter sits next to which outer letter is the child's result"""
    z = I["BASE_T"] + I["INNER_T"] + I["RAISE"]
    a, b = circle_pts(Fr, 46.5, z), circle_pts(Fr, 33.5, z)
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in a) + " Z M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in reversed(b)) + " Z"
    o = f'<path d="{d}" fill="{QC}" fill-opacity="0.96" stroke="{C.INK}" stroke-width="0.35" fill-rule="evenodd"/>'
    sz = max(LAB, 9.0 * Fr.s)
    for k in range(8):
        ang = math.radians(90 + k * 45 + 22.5)
        x, y = Fr.w((40 * math.cos(ang), 40 * math.sin(ang), z))
        o += C.text(x, y + sz * 0.36, "?", size=sz, weight=800, colour=C.MIST)
    return o


def turn_arrow(Fr, way, span=34.0, r=None, colour=None):
    """the curved turning arrow on the inner disc, beside the finger hole: star way = counter-clockwise from above
    (towards the star), ring way = clockwise (towards the ring); head >= 4 mm"""
    r = r or (I["FINGER_R"] + I["FINGER_D"] / 2 + 2.5)
    z = I["BASE_T"] + I["INNER_T"] + I["RAISE"]
    a0 = I["FINGER_ANG"] + (-span / 2 if way == "star" else span / 2)
    a1 = I["FINGER_ANG"] + (span / 2 if way == "star" else -span / 2)
    n = 30
    pts = [Fr.w((r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), z)) for k in range(n + 1)]
    colour = colour or (C.SUN if way == "star" else C.SKY)
    hs = 4.2
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs * 0.6, y2 + uy * hs * 0.6)
    bx, by = tip[0] - ux * hs, tip[1] - uy * hs
    head = f"M{tip[0]:.2f},{tip[1]:.2f} L{bx - uy * hs * 0.55:.2f},{by + ux * hs * 0.55:.2f} L{bx + uy * hs * 0.55:.2f},{by - ux * hs * 0.55:.2f} Z"
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="0.9" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}" stroke="{C.INK}" stroke-width="0.35"/>')


def full_turn(Fr):
    """a full-circle arrow round the wheel, outside the outer disc"""
    cx, cy = Fr.w((0, 0, 0))
    r = (I["OUTER_D"] / 2 + 3.5) * Fr.s
    return C.arc_arrow(cx, cy, r, r, 100, 430, w=0.8, hs=3.0, colour=C.CORAL)


def finger(Fr, clicks=0, s=None):
    """the child's hand, one finger in the finger hole (cut at the wrist, wrist down)"""
    x, y = Fr.w(inner_feat("finger_hole", clicks))
    s = s or max(0.75, Fr.s * 4.2)
    return C.hand(x + 0.2 * s, y + 4.2 * s, s=s, ang=90)


def hold(Fr, s=None):
    """the other hand flat on the outer disc rim (left side), wrist to the left"""
    x, y = Fr.w((-(I["OUTER_D"] / 2 - 3.0), -12.0, I["BASE_T"]))
    s = s or max(0.75, Fr.s * 4.2)
    return C.hand(x - 2.0 * s, y, s=s, ang=180, press=True)


def wheel(Fr, names=None):
    return Fr.paint(names, 0.25)


def mark_ring(x, y, r, colour=C.CORAL, w=0.7):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{colour}" stroke-width="{w}"/>'


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 38.0
    body = ""
    P = proj(TOP, inner=False, pin=False)
    Fr = C.Frame(P, C.auto_region(P, pad=0.01), (6.0, 0.5, 46.0, 28.0))
    body += wheel(Fr)
    body += tag(29.0, H - 4.6, f"×{PARTS['outer_disc']['qty']} outer disc")
    P = C.Proj([C.Item("inner")], TOP)
    Fr = C.Frame(P, C.auto_region(P, pad=0.01), (66.0, 0.5, 46.0, 28.0))
    body += wheel(Fr)
    body += tag(89.0, H - 4.6, f"×{PARTS['inner_disc']['qty']} inner disc")
    P = C.Proj([C.Item("pin")], (12, 0))
    Fr = C.Frame(P, C.auto_region(P, pad=0.02), (128.0, 1.0, 40.0, 27.0))
    body += wheel(Fr)
    body += tag(148.0, H - 4.6, f"×{PARTS['pin']['qty']} pin")
    body += label(53.0, 12.0, "120 mm", anchor="start", halo=False, weight=600)
    body += label(113.0, 12.0, "92 mm", anchor="start", halo=False, weight=600)
    body += label(168.0, 8.0, "knob", anchor="start", halo=False, weight=600) + label(168.0, 13.0, "36 mm", anchor="start", halo=False, weight=600)
    save("bom.svg", W, H, body, "What you need, the printed parts: the outer disc, A to Z round its edge, a hub in the middle and a "
         "raised start dot next to A (×1, 120 mm across); the inner disc, A to Z, two spring arms by its hole, a finger hole with a "
         "raised star on one side and a raised ring on the other, a raised start dot next to A (×1, 92 mm across); the pin, a round "
         "knob on a split shaft (×1, knob 36 mm across).",
         page=2, kind="bom", parts_in_state=["outer_disc", "inner_disc", "pin"], parts_drawn=["outer_disc", "inner_disc", "pin"],
         new_parts=[{"id": k, "qty": PARTS[k]["qty"]} for k in ("outer_disc", "inner_disc", "pin")], arrows=[], shows_answer=False,
         hides="parts apart: no letter is next to another")


# ================================================================ page 6 / 9: guess cards
def star_path(x, y, R):
    pts = [(x + (R if k % 2 == 0 else R * 0.42) * math.sin(math.pi * k / 5), y - (R if k % 2 == 0 else R * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
    return "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + " Z"


def card_art(x, y, kind, s=1.0):
    """symbols only, differing by shape: star way = a big star with a straight arrow pointing at it; ring way = a big ring
    with a straight arrow pointing at it (no curved arrow: a card never shows a turn sense); either way = a small star and a small ring with a two-way arrow between them. No letters."""
    o = ""
    if kind == "star":
        o += f'<path d="{star_path(x + 6 * s, y, 8.0 * s)}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.5"/>'
        o += C.arrow(x - 16 * s, y, x - 3.5 * s, y, w=0.8, hs=2.6, colour=C.INK, halo=False)   # straight: points at the star, no turn sense
    elif kind == "ring":
        o += f'<circle cx="{x - 6 * s:.2f}" cy="{y:.2f}" r="{7.0 * s:.2f}" fill="none" stroke="{C.INK}" stroke-width="{3.4 * s:.2f}"/>'
        o += f'<circle cx="{x - 6 * s:.2f}" cy="{y:.2f}" r="{7.0 * s:.2f}" fill="none" stroke="{C.SKY}" stroke-width="{2.4 * s:.2f}"/>'
        o += C.arrow(x + 16 * s, y, x + 3.5 * s, y, w=0.8, hs=2.6, colour=C.INK, halo=False)   # straight: points at the ring, no turn sense
    else:
        o += f'<path d="{star_path(x - 13 * s, y, 5.6 * s)}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.45"/>'
        o += f'<circle cx="{x + 13 * s:.2f}" cy="{y:.2f}" r="{4.8 * s:.2f}" fill="none" stroke="{C.INK}" stroke-width="{2.6 * s:.2f}"/>'
        o += f'<circle cx="{x + 13 * s:.2f}" cy="{y:.2f}" r="{4.8 * s:.2f}" fill="none" stroke="{C.SKY}" stroke-width="{1.7 * s:.2f}"/>'
        a, b = (x - 5.5 * s, y), (x + 5.5 * s, y)
        o += C.arrow(*a, *b, w=0.7, hs=2.0, colour=C.INK, halo=False) + C.arrow(*b, *a, w=0.7, hs=2.0, colour=C.INK, halo=False)
    return o


GUESS = [("card-star.svg", "star", "star way"), ("card-ring.svg", "ring", "ring way"), ("card-either.svg", "either", "either way")]
GALT = {"star": "a big star with a straight arrow pointing at it", "ring": "a big ring with a straight arrow pointing at it",
        "either": "a small star and a small ring with a two-way arrow between them"}


def guess_cards():
    W, H = 56.0, 30.0
    for name, kind, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += card_art(W / 2, 12.0, kind, s=1.0) + C.text(W / 2, H - 3.0, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: {GALT[kind]}; the words '{word}' under it. No letters.", page=6, kind="guess",
             parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="one option of three, all offered; no wheel, no letters")
    W, H = 182.0, 22.0
    body = ""
    for i, (name, kind, word) in enumerate(GUESS):
        x0 = 4.0 + i * 60.0
        body += f'<rect x="{x0:.2f}" y="0.4" width="54" height="{H - 0.8}" rx="2.0" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
        body += card_art(x0 + 27.0, 8.0, kind, s=0.72) + C.text(x0 + 27.0, H - 2.4, tr(word), size=LAB, weight=800)
    save("cards.svg", W, H, body, "The three guess cards again, in a row: star way (a big star with a straight arrow pointing at it), ring way (a big "
         "ring with a straight arrow pointing at it), either way (a star and a ring with a two-way arrow). No letters.", page=9, kind="guess",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="all three options offered, none marked")


# ================================================================ page 7: steps 1-6 (56 x 40 mm)
SW, SH = 56.0, 40.0
ALL3 = ["outer_disc", "inner_disc", "pin"]


def step1():
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 8.0), view=SLANT, inner=False, pin=False)
    body = wheel(Fr)
    c = Fr.w((0, 0, 0))
    body += C.arrow(c[0] - 21.0, 2.0, c[0] - 21.0, 9.5, w=0.7, hs=2.2, colour=C.CORAL) + C.arrow(c[0] + 21.0, 2.0, c[0] + 21.0, 9.5, w=0.7, hs=2.2, colour=C.CORAL)
    body += label(SW - 1.0, 4.4, "letters up", anchor="end")
    body += tag(1.0, SH - 1.6, "×1 outer disc", anchor="start")
    save("step-1.svg", SW, SH, body, "Step 1: two arrows down: the outer disc is laid flat on the table, letters up, A at the back; the hub stands in the "
         "middle.", page=7, kind="build", step="1", parts_in_state=["outer_disc"], parts_drawn=["outer_disc"],
         new_parts=[{"id": "outer_disc", "qty": 1}], arrows=[{"target": "outer_disc.frame", "tip_gap_mm": 1.0}], shows_answer=False, hides="one disc only: no letter next to another")


def step2():
    lift = 22.0
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 8.0), view=SLANT, pin=False, inner_dz=lift)
    body = wheel(Fr)
    hub = outer_feat("hub_notches")
    hb = Fr.w((0, 0, I["BASE_T"] + I["BOSS_H"]))
    top = Fr.w((0, 0, I["BASE_T"] + I["BOSS_H"] + lift - 2.0))
    body += C.arrow(hb[0] + 22.0, top[1] - 3.0, hb[0] + 22.0, hb[1] - 1.0, w=0.7, hs=2.2, colour=C.CORAL)
    body += C.arrow(hb[0] - 22.0, top[1] - 3.0, hb[0] - 22.0, hb[1] - 1.0, w=0.7, hs=2.2, colour=C.CORAL)
    body += tag(1.0, SH - 1.6, "×1 inner disc", anchor="start") + label(SW - 1.0, SH - 1.8, "over the hub", anchor="end")
    save("step-2.svg", SW, SH, body, "Step 2: the inner disc, letters up, is lowered over the round hub of the outer disc (two arrows "
         "down).", page=7, kind="build", step="2", parts_in_state=["outer_disc", "inner_disc"], parts_drawn=["outer_disc", "inner_disc"],
         new_parts=[{"id": "inner_disc", "qty": 1}], arrows=[{"target": "outer_disc.hub_notches", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="the start state (both A's together): no word can be read")


def step3():
    lift = 16.0
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 8.0), view=SLANT, pin_dz=lift)
    body = wheel(Fr)
    kt = Fr.w((0, 0, I["BASE_T"] + I["BOSS_H"] + I["knob_h"] + lift))
    body += C.hand(kt[0] + 1.0, kt[1] - 4.4, s=0.9, ang=-90, press=True)
    kb = Fr.w((0, 0, I["BASE_T"] + I["BOSS_H"] + I["knob_h"]))
    body += C.arrow(kt[0] + 14.0, kt[1] - 2.0, kt[0] + 14.0, kb[1] + 1.0, w=0.7, hs=2.2, colour=C.CORAL)
    body += tag(1.0, SH - 1.6, "×1 pin", anchor="start") + label(SW - 1.0, SH - 1.8, "grown-up", anchor="end")
    save("step-3.svg", SW, SH, body, "Step 3: the grown-up's hand (cut at the wrist) pushes the pin, knob up, down into the hub (an "
         "arrow down); no child's hand near the centre.", page=7, kind="build", step="3", parts_in_state=ALL3, parts_drawn=ALL3,
         new_parts=[{"id": "pin", "qty": 1}], arrows=[{"target": "outer_disc.pin_hole", "tip_gap_mm": 1.0}], shows_answer=False,
         hides="the start state (both A's together): no word can be read")


def step4():
    Fr = fr((14.0, 1.0, SW - 15.0, SH - 2.0))
    body = wheel(Fr)
    od, idt = outer_feat("start_dot"), inner_feat("start_dot", 0)
    a, b = Fr.w(od), Fr.w(idt)
    zx, zy, zr, k = 7.5, 15.0, 7.0, 2.3
    wx, wy = Fr.P.p(((od[0] + idt[0]) / 2, (od[1] + idt[1]) / 2, 0))
    h = zr / (k * Fr.s)
    Z = C.Frame(Fr.P, (wx - h, wy - h, wx + h, wy + h), (zx - zr, zy - zr, 2 * zr, 2 * zr))
    zin = Z.paint(None, 0.4)
    za, zb = Z.w(od), Z.w(idt)
    zin += mark_ring(za[0], za[1], 1.5) + mark_ring(zb[0], zb[1], 1.5)
    body += C.zoom(zx, zy, zr, zin, src=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), uid="z4")
    body += label(7.5, SH - 8.0, "start", halo=False)
    save("step-4.svg", SW, SH, body, "Step 4: the wheel from above at the start: the raised dot of the inner disc meets the raised dot "
         "of the outer disc, A next to A; a zoom circle shows the two dots together.", page=7, kind="build", step="4",
         parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[], no_new_parts_reason="the inner disc turns to the start: nothing new is fitted",
         arrows=[{"target": "outer_disc.start_dot", "tip_gap_mm": 0.0}, {"target": "inner_disc.start_dot", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="the start state: every letter is next to the same letter, no word can be read")


def step5():
    Fr = fr((1.0, 1.0, SW - 14.0, SH - 2.0), clicks=1)
    body = wheel(Fr) + qband(Fr) + hold(Fr) + finger(Fr, 1) + turn_arrow(Fr, "star", span=40)
    body += label(SW - 1.0, 9.0, "click", anchor="end", halo=False, weight=800)
    body += label(SW - 1.0, SH - 3.0, "? = a letter you read", anchor="end", halo=True)
    save("step-5.svg", SW, SH, body, "Step 5: the wheel from above; one hand flat on the outer disc, one finger in the finger hole turns "
         "the inner disc one click (a short curved arrow); the word 'click'; a key '? = a letter you read'. The inner letters are covered by a question-mark band.",
         page=7, kind="build", step="5", parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[],
         no_new_parts_reason="one click: nothing new is fitted",
         arrows=[{"target": "inner_disc.finger_hole", "tip_gap_mm": 2.5}], shows_answer=False,
         hides="the inner letter ring is covered by a question-mark band: which letter sits next to which is the child's result")


def step6():
    Fr = fr((5.0, 4.0, SW - 18.0, SH - 8.0))
    body = full_turn(Fr) + wheel(Fr) + hold(Fr) + finger(Fr, 0)
    od, idt = Fr.w(outer_feat("start_dot")), Fr.w(inner_feat("start_dot", 0))
    body += mark_ring((od[0] + idt[0]) / 2, (od[1] + idt[1]) / 2, 3.2)
    save("step-6.svg", SW, SH, body, "Step 6: the wheel from above, back at the start (the two dots together, ringed); a big arrow goes "
         "once all round; the number of clicks is written in the caption.", page=7, kind="build", step="6", parts_in_state=ALL3, parts_drawn=ALL3,
         new_parts=[], no_new_parts_reason="a full turn: nothing new is fitted",
         arrows=[{"target": "outer_disc.start_dot", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="the number of clicks is not printed (the child counts it); the end state is the start")


# ================================================================ pages 8-9: code and read (42 x 38 mm)
TW, TH = 42.0, 38.0


def start_step(name, page, step, alt):
    Fr = fr((1.0, 1.0, TW - 2.0, TH - 2.0))
    body = wheel(Fr)
    od, idt = Fr.w(outer_feat("start_dot")), Fr.w(inner_feat("start_dot", 0))
    body += mark_ring((od[0] + idt[0]) / 2, (od[1] + idt[1]) / 2, 3.0)
    body += label(TW - 0.5, 4.4, "start", anchor="end")
    save(name, TW, TH, body, alt, page=page, kind="try", step=step, parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[],
         arrows=[{"target": "outer_disc.start_dot", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="the start state: every letter is next to the same letter, no word can be read")


def turn_step(name, page, step, way, count, alt):
    clicks = count if way == "star" else -count
    Fr = fr((1.0, 1.0, TW - 2.0, TH - 2.0), clicks=clicks)
    body = wheel(Fr) + qband(Fr) + hold(Fr, s=0.75) + finger(Fr, clicks, s=0.75) + turn_arrow(Fr, way, span=48)
    body += label(TW - 0.5, 4.4, "× " + (str(count) if count else "___"), anchor="end")
    body += way_icon(5.0, 5.0, way)
    save(name, TW, TH, body, alt, page=page, kind="try", step=step, parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[],
         arrows=[{"target": "inner_disc.finger_hole", "tip_gap_mm": 2.5}], shows_answer=False,
         hides="the inner letter ring is covered by a question-mark band: which letter sits next to which is the child's result")


def find_step(name, page, step, letter, alt, clicks=3, way=None):
    Fr = fr((1.0, 1.0, TW - 2.0, TH - 2.0), clicks=clicks)
    body = wheel(Fr) + qband(Fr)
    # D r2: name the ringed letter and the way turned, so 12 and 14 differ in the picture; '?' = the letter the child reads
    body += label(1.5, 6.0, f"{letter} → ?", anchor="start", halo=True, weight=800)
    if way:
        body += label(TW - 1.0, TH - 1.5, f"{way} way", anchor="end", halo=True, weight=800)
    p = outer_feat("letter_" + letter)
    x, y = Fr.w(p)
    body += mark_ring(x, y, 2.6)
    ang = math.atan2(p[1], p[0])
    tx, ty = x + math.cos(ang) * 3.0, y - math.sin(ang) * 3.0
    body += C.arrow(tx + math.cos(ang) * 6.0, ty - math.sin(ang) * 6.0, tx, ty, w=0.6, hs=1.8, colour=C.CORAL)
    k = I["IN_LET_R"] / I["OUT_LET_R"]     # the inner letter beside it: same angle, inner letter radius (covered by the band)
    xi, yi = Fr.w((p[0] * k, p[1] * k, I["BASE_T"] + I["INNER_T"] + I["RAISE"]))
    body += mark_ring(xi, yi, 2.6, w=0.9) + C.arrow(x, y, xi + (x - xi) * 0.45, yi + (y - yi) * 0.45, w=0.5, hs=1.4, colour=C.CORAL, halo=False)
    save(name, TW, TH, body, alt, page=page, kind="try", step=step, parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[],
         arrows=[{"target": f"outer_disc.letter_{letter}", "tip_gap_mm": 3.0}], shows_answer=False,
         hides="the inner letter ring is covered by a question-mark band: the inner letter is the child's result")


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def table_step(name, page, step, heads, alt, tick=True):
    """a small table (row heads, empty boxes), a pencil writing in the first empty box, a tick"""
    W, H = TW, TH
    body = f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="1.5" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.3"/>'
    cw, ch = 8.4, 9.0
    x0, y0 = 2.0, 7.0
    for r, hd in enumerate(heads):
        for c in range(4):
            x, y = x0 + c * cw, y0 + r * ch
            body += f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
            if r == 0 and hd:
                body += C.text(x + cw / 2, y + 6.4, hd[c] if c < len(hd) else "", size=LAB, weight=800)
    if tick:
        body += f'<path d="M{x0 + cw * 0.3:.2f},{y0 + ch * 1.55:.2f} l1.8,2 l3.6,-4.4" fill="none" stroke="{C.LEAF}" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>'
    body += pencil(x0 + cw * 1.6, y0 + ch * 1.55, s=0.95, ang=-38)
    body += label(2.0, 4.6, "my table", anchor="start", halo=False, weight=700)
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         no_parts_reason="writing in the table: the wheel lies on the table as in the step before", shows_answer=False,
         hides="the boxes are empty: no letter is written")


def way_icon(x, y, way, r=3.4):
    """the card symbol for the way (star or ring), as on the guess cards, beside the turning arrow"""
    if way == "star":
        return f'<path d="{star_path(x, y, r)}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.4"/>'
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.8:.2f}" fill="none" stroke="{C.INK}" stroke-width="1.6"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.8:.2f}" fill="none" stroke="{C.SKY}" stroke-width="1.0"/>')


def two_ways():
    """page 7, 'Two ways to turn': one wheel from above, the finger hole with the yellow star-way arrow (towards the star) and
    the blue ring-way arrow (towards the ring), each with its card symbol"""
    W, H = 56.0, 34.0
    Fr = fr((1.0, 1.0, W - 14.0, H - 2.0))
    body = wheel(Fr) + finger(Fr, 0, s=0.7) + turn_arrow(Fr, "star", span=48) + turn_arrow(Fr, "ring", span=48)
    body += way_icon(W - 9.0, 8.0, "star") + label(W - 4.0, 14.5, tr("star"), size=LAB) 
    body += way_icon(W - 9.0, 22.0, "ring") + label(W - 4.0, 28.5, tr("ring"), size=LAB)
    save("ways.svg", W, H, body, "Two ways to turn: the wheel from above, a finger in the finger hole; a yellow arrow pushes it "
         "towards the star (star way) and a blue arrow towards the ring (ring way); a star and a ring symbol at the side.",
         page=7, kind="build", step="ways", parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[],
         no_new_parts_reason="the two turning directions: nothing new is fitted",
         arrows=[{"target": "inner_disc.finger_hole", "tip_gap_mm": 2.5}], shows_answer=False,
         hides="the wheel at the start: no word can be read")


def page8():
    start_step("step-7.svg", 8, "7", "Step 7: the wheel from above at the start: the two raised dots together, ringed; the word 'start'.")
    turn_step("step-8.svg", 8, "8", "star", 0, "Step 8: the wheel from above; one hand flat on the outer disc, one finger pushes the finger "
              "hole towards the star (a yellow curved arrow); '× ___' for the child's own key. The inner letters are covered by a "
              "question-mark band.")
    find_step("step-9.svg", 8, "9", "E", "Step 9: the wheel from above; an arrow and a ring point at E on the outer disc; the label 'E → ?'. The "
              "inner letters are covered by a question-mark band.")
    table_step("step-10.svg", 8, "10", [None, None], "Step 10: a small table with empty boxes; a pencil writes in the first box of "
               "the lower row and a tick sits in the box above.")


def page9():
    turn_step("step-11.svg", 9, "11", "star", 3, "Step 11: the wheel from above; one hand flat on the outer disc, one finger pushes the "
              "finger hole towards the star (a yellow curved arrow); '× 3'. The inner letters are covered by a question-mark band.")
    find_step("step-12.svg", 9, "12", "S", "Step 12: the wheel from above, turned 3 clicks the star way; an arrow and a ring point at "
              "S on the outer disc; the label 'S → ?' and 'star way'. The inner letters are covered by a question-mark band.", clicks=3, way="star")
    turn_step("step-13.svg", 9, "13", "ring", 3, "Step 13: the wheel from above; one hand flat on the outer disc, one finger pushes the "
              "finger hole towards the ring (a blue curved arrow); '× 3'. The inner letters are covered by a question-mark band.")
    find_step("step-14.svg", 9, "14", "S", "Step 14: the wheel from above, turned 3 clicks the ring way; an arrow and a ring point at "
              "S on the outer disc; the label 'S → ?' and 'ring way'. The inner letters are covered by a question-mark band.", clicks=-3, way="ring")


# ================================================================ page 13: the science (after the reveal)
def science():
    W, H = 86.0, 80.0
    for name, clicks, way, outer_l, inner_l, alt in (
            ("why-star.svg", 3, "star", "P", "S", "Diagram 1, star way: the wheel from above, the inner disc turned 3 clicks the star way "
             "(a yellow arrow). Next to P on the outer disc sits S on the inner disc (both ringed): 'P shows S'."),
            ("why-ring.svg", -3, "ring", "S", "P", "Diagram 2, ring way: the wheel from above, the inner disc turned 3 clicks the ring way "
             "(a blue arrow). Next to S on the outer disc sits P on the inner disc (both ringed): 'S shows P'. The word comes back.")):
        Fr = fr((4.0, 9.0, W - 8.0, H - 11.0), clicks=clicks)
        body = wheel(Fr) + turn_arrow(Fr, way, span=44)
        o = Fr.w(outer_feat("letter_" + outer_l))
        i = Fr.w(inner_feat("letter_" + inner_l, clicks))
        body += mark_ring(o[0], o[1], 3.4, colour=C.CORAL, w=0.9) + mark_ring(i[0], i[1], 3.0, colour=C.CORAL, w=0.9)
        body += label(W / 2, 5.0, f"{way} way, 3 clicks", weight=800)
        body += label(W / 2, H - 1.6, f"{outer_l} shows {inner_l}", weight=800)
        save(name, W, H, body, alt, page=13, kind="science", parts_in_state=ALL3, parts_drawn=ALL3, new_parts=[], arrows=[
            {"target": f"outer_disc.letter_{outer_l}", "tip_gap_mm": 0.0}, {"target": f"inner_disc.letter_{inner_l}", "tip_gap_mm": 0.0}],
            shows_answer=True, hides="after the reveal (page 13)")


def main():
    bom()
    guess_cards()
    step1()
    step2()
    step3()
    step4()
    step5()
    step6()
    page8()
    page9()
    science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
