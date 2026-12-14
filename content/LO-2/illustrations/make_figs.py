#!/usr/bin/env python3
"""LO-2 technical figures (stage 3, s3-r9-LO-2): the parts tray (page 2), the four guess cards (page 6) and their strip
(page 8), steps 1-6 and the Try-it picture (page 7), steps 7-10 and the plan of the base (page 8), the tag with its
boxes and the four empty circles (page 9), the small tag (page 10) and the science diagram (page 13, after the reveal).
Writes figures.json.

Every printed part is the CAD solid of experiments/LO-2/cad/lo_2.py (cadfig.meshes) posed as lo_2.posed_layers() poses
it, with the angles of lo_2.Counter (cadfig.counter): the rest state is 0 0 0 0, the crank arrow at the dot. A part
fitted in a step is the same solid lifted along z above its pin. Every figure is seen from the child's side (crank at
the left, numbers 1 and 2 in front; rule 9): SLANT from the front a little above, TOP straight from above.

Answer discipline: before page 11 no figure shows a reading past turn 0. The build steps show the wheels at rest (the
CAD pose 0 0 0 0, digits not legible at print size); step 8 and step 9 show 0 at the arrow (turn 0, allowed); in the
Try-it picture wheel 4's reading is under an eye icon. The guess cards show curved arrows only.

Cells are drawn at print size (1 unit = 1 mm), labels 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. Localization: every label goes through tr() (L10N_LABELS hook of tools/l10n.py).

Run: .venv/bin/python content/LO-2/illustrations/make_figs.py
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
SLANT = (34, -25)
QC = "#fff1c2"
DARK, LIGHT = "#3b4450", "#ffffff"
PARTS = {p["id"]: p for p in json.load(open(os.path.join(C.CAD, "parts.json")))}
FEAT = C.FEAT
W4 = ["w1", "w2", "w3", "w4"]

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


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def feat(part, name):
    return tuple(FEAT[(part, name)]["xyz"])


# ---------------------------------------------------------------- the counter (CAD), one projection per pose
_P = {}
REST = {"crank": 0.0, "w1": 0.0, "w2": 0.0, "w3": 0.0, "w4": 0.0}


def proj(view=SLANT, crank=True, wheels=tuple(W4), lift=(), state=None):
    key = (view, crank, tuple(wheels), tuple(lift), tuple(sorted((state or REST).items())))
    if key not in _P:
        _P[key] = C.Proj(C.items(state=state or REST, crank=crank, wheels=wheels, lift=dict(lift)), view)
    return _P[key]


def fr(box, pad=0.02, **kw):
    P = proj(**kw)
    return C.Frame(P, C.auto_region(P, pad=pad), box)


def axle_top(w):
    return feat("base", f"step_{w[1]}_read_arrow")


def axle_shoulder(w):
    return feat("base", f"step_{w[1]}_axle_pin")


def read_pt(w, digit):
    """where a 1 (digit '1') or a 0 shows on wheel w, at its arrow (features.json reading_digit)"""
    a, b = FEAT[(f"wheel {w[1]}", "reading_digit")]["xyz"]
    return tuple(a if digit == "1" else b)


def down_arrow(Fr, xyz, lift, dx=0.0, colour=C.CORAL):
    """a straight arrow down from a part lifted by `lift` to its seat: tip 1 mm above the seat point"""
    x0, y0 = Fr.w((xyz[0], xyz[1], xyz[2] + lift))
    x1, y1 = Fr.w(xyz)
    return C.arrow(x0 + dx, y0 - 2.0, x1 + dx, y1 - 1.0, w=0.7, hs=2.2, colour=colour), (x1 + dx, y1 - 1.0)


def turn_arc(Fr, centre, r, a0, a1, colour=C.CORAL, hs=4.0):
    """a curved turning arrow drawn round a vertical axis in the use frame (centre = (x, y, z)), head >= 4 mm"""
    n = 30
    pts = [Fr.w((centre[0] + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), centre[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / n)), centre[2])) for k in range(n + 1)]
    (x1, y1), (x2, y2) = pts[-3], pts[-1]
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    tip = (x2 + ux * hs * 0.6, y2 + uy * hs * 0.6)
    bx, by = tip[0] - ux * hs, tip[1] - uy * hs
    head = f"M{tip[0]:.2f},{tip[1]:.2f} L{bx - uy * hs * 0.55:.2f},{by + ux * hs * 0.55:.2f} L{bx + uy * hs * 0.55:.2f},{by - ux * hs * 0.55:.2f} Z"
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="2.0" stroke-linecap="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="1.0" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="0.8" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}" stroke="{C.INK}" stroke-width="0.35"/>')


def ring(x, y, r, colour=C.CORAL, w=0.7):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{colour}" stroke-width="{w}"/>'


def eye(x, y, s=1.0):
    """an eye icon (looking): covers what it looks at"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.3f})"><path d="M-6,0 Q0,-5 6,0 Q0,5 -6,0 Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>'
            f'<circle cx="0" cy="0" r="2.3" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.4"/><circle cx="0" cy="0" r="1.0" fill="{C.INK}"/></g>')


def knob_hand(Fr, s=0.62):
    """the child's hand on the knob (cut at the wrist, wrist to the left-down)"""
    x, y = Fr.w(feat("crank", "knob_side"))
    return C.hand(x + 1.0, y - 1.0, s=s, ang=200)


def hold_hand(Fr, s=0.62):
    """the other hand flat on the base rim at the front right, wrist down"""
    x, y = Fr.w((I["BASE_X1"] - 6.0, I["BASE_Y0"] + 4.0, I["BASE_T"]))
    return C.hand(x, y + 1.0, s=s, ang=60, press=True)


def zoom_read(Fr, w, digit, zx, zy, zr, uid, state=None, k=3.2):
    """a zoom circle on wheel w's arrow: a second render of the same solids from the same view, the arrow and the
    digit next to it ringed"""
    P = Fr.P
    cx, cy, cz = axle_top(w)
    mid = ((cx + read_pt(w, digit)[0]) / 2, (cy + read_pt(w, digit)[1]) / 2, cz)
    wx, wy = P.p(mid)
    h = zr / (k * Fr.s)
    Z = C.Frame(P, (wx - h, wy - h, wx + h, wy + h), (zx - zr, zy - zr, 2 * zr, 2 * zr))
    zin = Z.paint(None, 0.35)
    ax, ay = Z.w(axle_top(w))
    dx, dy = Z.w(read_pt(w, digit))
    zin += ring(dx, dy, 2.6, w=0.6)
    src = Fr.w(mid)
    return C.zoom(zx, zy, zr, zin, src=src, uid=uid), (ax, ay)


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 30.0
    body = ""
    P = C.Proj([C.Item("base")], TOP)
    Fr = C.Frame(P, C.auto_region(P, pad=0.01), (4.0, 0.5, 46.0, 23.0))
    body += Fr.paint(None, 0.25)
    body += tag(56.0, H - 2.0, f"×{PARTS['base']['qty']} base", anchor="start")
    body += label(56.0, 6.0, "steps 1 to 4", anchor="start", halo=False, weight=600)
    body += label(56.0, 11.0, "5 pins", anchor="start", halo=False, weight=600)
    P = C.Proj([C.Item("crank")], (30, 0))
    Fr = C.Frame(P, C.auto_region(P, pad=0.02), (98.0, 0.5, 26.0, 23.0))
    body += Fr.paint(None, 0.25)
    body += tag(111.0, H - 2.0, f"×{PARTS['crank']['qty']} crank")
    P = C.Proj([C.Item("wheel")], TOP)
    Fr = C.Frame(P, C.auto_region(P, pad=0.01), (138.0, 0.5, 23.0, 23.0))
    body += Fr.paint(None, 0.25)
    body += tag(149.5, H - 2.0, f"×{PARTS['wheel']['qty']} wheel")
    body += label(163.0, 10.0, "all the", anchor="start", halo=False, weight=600) + label(163.0, 15.0, "same", anchor="start", halo=False, weight=600)
    save("bom.svg", W, H, body, "What you need, the printed parts: the base seen from above, an open frame with five pins, four "
         "numbered steps 1 to 4 and a dot at the front left (×1); the crank, a round knob with an arrow on its top over a small "
         "plate with one pin (×1); the wheel, a round plate with four slots, two pins on top and 1 0 1 0 cut round it (×4, all "
         "the same).", page=2, kind="bom", parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"],
         new_parts=[{"id": k, "qty": PARTS[k]["qty"]} for k in ("base", "crank", "wheel")], arrows=[], shows_answer=False,
         hides="parts apart: no reading")


# ================================================================ page 6 / 8: guess cards
def turn_icon(x, y, r=2.6, colour=C.CORAL):
    """one curved arrow (one turn of the crank): nearly a full circle with a head"""
    return C.arc_arrow(x, y, r, r, 110, 400, w=0.6, hs=1.6, colour=colour)


def card_art(x, y, kind, s=1.0):
    """symbols only, differing by shape and number: 1 turn = one big curved arrow; 4 turns = four curved arrows in a row;
    8 turns = eight in two rows of four; my number = a big question mark in an empty circle"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.3f})">'
    if kind == "1":
        o += C.arc_arrow(0, 0, 6.0, 6.0, 110, 400, w=0.9, hs=2.6, colour=C.CORAL)
    elif kind == "4":
        for i in range(4):
            o += turn_icon(-12.0 + i * 8.0, 0, 2.8)
    elif kind == "8":
        for j in range(2):
            for i in range(4):
                o += turn_icon(-12.0 + i * 8.0, -4.0 + j * 8.0, 2.8, colour=C.SKY)
    else:
        o += f'<circle cx="0" cy="0" r="6.6" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>' + C.text(0, 2.6, "?", size=7.0, weight=800, colour=C.MIST)
    return o + "</g>"


GUESS = [("guess-1turn.svg", "1", "1 turn"), ("guess-4turns.svg", "4", "4 turns"), ("guess-8turns.svg", "8", "8 turns"), ("guess-mine.svg", "mine", "my number")]
GALT = {"1": "one big curved arrow (one turn)", "4": "four curved arrows in a row (four turns)",
        "8": "eight curved arrows in two rows of four (eight turns)", "mine": "an empty dashed circle with a question mark"}


def guess_cards():
    W, H = 42.0, 26.0
    for name, kind, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += card_art(W / 2, 10.5, kind, s=1.0) + C.text(W / 2, H - 2.6, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: {GALT[kind]}; the words '{word}' under it.", page=6, kind="guess",
             parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="one option of four, all offered; no counter, no reading")
    W, H = 182.0, 24.0
    body = ""
    for i, (name, kind, word) in enumerate(GUESS):
        x0 = 2.0 + i * 45.0
        body += f'<rect x="{x0:.2f}" y="0.4" width="42" height="{H - 0.8}" rx="2.0" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
        body += card_art(x0 + 21.0, 9.5, kind, s=0.85) + C.text(x0 + 21.0, H - 2.4, tr(word), size=LAB, weight=800)
    save("cards.svg", W, H, body, "The four guess cards again, in a row: 1 turn (one curved arrow), 4 turns (four curved arrows), "
         "8 turns (eight curved arrows in two rows), my number (a dashed circle with a question mark).", page=8, kind="guess",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="all four options offered, none marked")


# ================================================================ page 7: steps 1-6 (56 x 36 mm)
SW, SH = 56.0, 36.0
BOX = (1.0, 1.0, SW - 2.0, SH - 7.5)


LIFT = 30.0
NEWC = "#4f8fcf"


def step_frame(box, **kw):
    """one region for steps 1-6 (the whole counter with wheel 4 lifted), so every step is drawn at the same scale"""
    P0 = proj(view=SLANT, lift=(("w4", LIFT),))
    reg = C.auto_region(P0, pad=0.02)
    return C.Frame(proj(view=SLANT, **kw), reg, box)


def step1():
    Fr = step_frame(BOX, crank=False, wheels=())
    body = Fr.paint(None, 0.25)
    tip = Fr.w(feat("base", "crank_axle"))
    ax, ay = Fr.w((0.0, 0.0, I["ZB"]["crank"] + 9.5))
    body += C.arrow(ax - 9.0, ay - 9.0, tip[0] - 1.6, tip[1] - 1.0, w=0.6, hs=2.0, colour=C.CORAL)
    body += label(ax - 10.0, ay - 9.6, "crank pin", anchor="start")
    body += tag(1.0, SH - 1.6, "×1 base", anchor="start") + label(SW - 1.0, SH - 1.8, "1, 2 in front", anchor="end")
    save("step-1.svg", SW, SH, body, "Step 1: the base lies flat, seen from the child's side a little above: the numbers 1 and 2 on "
         "the front rim, 3 and 4 at the back, the five pins standing up, the crank pin at the left with an arrow and the label "
         "'crank pin'.", page=7, kind="build", step="1", parts_in_state=["base"], parts_drawn=["base"],
         new_parts=[{"id": "base", "qty": 1}], arrows=[{"target": "base.crank_axle", "tip_gap_mm": round(math.hypot(1.6, 1.0), 2)}],
         shows_answer=False, hides="no wheel yet: no reading")


class _Col(dict):
    pass


def lifted_step(name, step, new, done_wheels, crank, alt, lab=None):
    wheels = tuple(done_wheels) + ((new,) if new != "crank" else ())
    has_crank = crank or new == "crank"
    key = (SLANT, has_crank, wheels, ((new, LIFT),), tuple(sorted(REST.items())), "hi")
    if key not in _P:
        _P[key] = C.Proj(C.items(state=REST, crank=has_crank, wheels=wheels, lift={new: LIFT},
                                 colour={new: NEWC} if new != "crank" else {}), SLANT)
    P0 = proj(view=SLANT, lift=(("w4", LIFT),))
    Fr = C.Frame(_P[key], C.auto_region(P0, pad=0.02), BOX)
    body = Fr.paint(None, 0.25)
    if new == "crank":
        x0, y0 = Fr.w((-7.0, 0.0, I["ZB"]["crank"] + LIFT - 1.0))
        x1, y1 = Fr.w((-7.0, 0.0, I["ZB"]["crank"] + 0.6))
        tipw = feat("base", "crank_axle")
        body += C.arrow(x0, y0, x1, y1, w=0.7, hs=2.2, colour=C.CORAL)
        dot = Fr.w(feat("base", "crank_dot"))
        body += ring(dot[0], dot[1], 2.0)
        body += label(dot[0] + 3.5, dot[1] + 1.2, "dot", anchor="start")
        gap = round(math.hypot(x1 - Fr.w(tipw)[0], y1 - Fr.w(tipw)[1]), 2)
        target = "base.crank_axle"
    else:
        seat = axle_shoulder(new)
        top = axle_top(new)
        x0, y0 = Fr.w((seat[0], seat[1], seat[2] + LIFT - 0.5))
        x1, y1 = Fr.w((top[0], top[1], top[2] + 0.8))
        body += C.arrow(x0, y0, x1, y1, w=0.7, hs=2.0, colour=C.CORAL)
        seat = top
        body += turn_arc(Fr, (seat[0], seat[1], seat[2] + LIFT + 7.6), I["R_SLOT"] + 1.5, 280, 350, colour=C.SKY, hs=3.6)
        gap = round(math.hypot(x1 - Fr.w(seat)[0], y1 - Fr.w(seat)[1]), 2)
        target = f"base.step_{new[1]}_read_arrow"
    body += tag(1.0, SH - 1.6, "×1 " + ("crank" if new == "crank" else "wheel"), anchor="start")
    if lab:
        body += label(SW - 1.0, SH - 1.8, lab, anchor="end")
    drawn = ["base"] + (["crank"] if has_crank else []) + (["wheel"] if wheels else [])
    save(name, SW, SH, body, alt, page=7, kind="build", step=step, parts_in_state=drawn, parts_drawn=drawn,
         new_parts=[{"id": "crank" if new == "crank" else "wheel", "qty": 1}], arrows=[{"target": target, "tip_gap_mm": gap}],
         shows_answer=False, hides="every wheel at rest, its digits too small to read at print size: no reading past turn 0")


def steps_1_6():
    step1()
    lifted_step("step-2.svg", "2", "crank", [], False, "Step 2: the crank, knob up, comes down onto the pin at the left of the "
                "base (an arrow down); the arrow on its knob points at the dot on the front rim, ringed and labelled 'dot'.",
                lab="arrow on the dot")
    lifted_step("step-3.svg", "3", "w1", [], True, "Step 3: a wheel, digits up, comes down onto the pin of step 1, next to the "
                "crank (an arrow down); a blue curved arrow shows it is turned gently until it drops.", lab="step 1")
    lifted_step("step-4.svg", "4", "w2", ["w1"], True, "Step 4: a second wheel comes down onto the pin of step 2, in front at the "
                "right, next to wheel 1 (an arrow down, a blue curved arrow: turn until it drops).", lab="step 2")
    lifted_step("step-5.svg", "5", "w3", ["w1", "w2"], True, "Step 5: a third wheel comes down onto the pin of step 3, behind "
                "wheel 2 (an arrow down, a blue curved arrow: turn until it drops).", lab="step 3")
    lifted_step("step-6.svg", "6", "w4", ["w1", "w2", "w3"], True, "Step 6: the last wheel comes down onto the pin of step 4, "
                "behind wheel 1, the highest (an arrow down, a blue curved arrow: turn until it drops).", lab="step 4")


def try_it():
    W, H = 60.0, 22.0
    Fr = fr((1.0, 0.5, 38.0, 21.0))
    body = Fr.paint(None, 0.2) + knob_hand(Fr, s=0.5) + hold_hand(Fr, s=0.5)
    kx, ky = Fr.w((0.0, 0.0, I["crank_top"]))
    body += C.arc_arrow(kx, ky - 1.0, 6.0, 2.4, 200, 520, w=0.7, hs=2.2, colour=C.CORAL)
    body += label(kx, 4.4, "× 4", weight=800)
    ex, ey = Fr.w(read_pt("w4", "1"))
    body += eye(ex + 1.5, ey, s=0.62)
    body += C.arrow(44.0, 8.0, ex + 6.0, ey - 0.5, w=0.6, hs=2.0, colour=C.INK)
    body += label(44.5, 9.6, "wheel 4", anchor="start", halo=False) + label(44.5, 15.0, "shows?", anchor="start", halo=False)
    save("try-it.svg", W, H, body, "Try it: the built counter, one hand flat on the base, the other on the knob; a curved arrow "
         "round the knob and '× 4'; an eye looks at wheel 4, at the back left, and covers its reading; the words 'wheel 4 shows?'.",
         page=7, kind="try", step="Try it", parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"],
         new_parts=[], no_new_parts_reason="turning only: nothing new is fitted",
         arrows=[{"target": "wheel 4.reading_digit", "tip_gap_mm": 2.0}], shows_answer=False,
         hides="the eye icon covers wheel 4's reading; the other wheels are at rest and too small to read")


# ================================================================ page 8: steps 7-10 (42 x 26 mm)
TW, TH = 42.0, 26.0


def step7():
    lift = 14.0
    Fr = fr((1.0, 1.0, TW - 2.0, TH - 2.0), lift=(("crank", lift),))
    body = Fr.paint(None, 0.2)
    x0, y0 = Fr.w((-17.0, 0.0, I["ZB"]["crank"] + 18.0))
    x1, y1 = Fr.w((-17.0, 0.0, I["ZB"]["crank"] + 18.0 + lift))
    body += C.arrow(x0 - 1.5, y0, x1 - 1.5, y1, w=0.6, hs=1.8, colour=C.CORAL) + C.arrow(x1 + 1.5, y1, x0 + 1.5, y0, w=0.6, hs=1.8, colour=C.CORAL)
    dot = Fr.w(feat("base", "crank_dot"))
    body += ring(dot[0], dot[1], 1.8)
    body += label(TW - 1.0, 4.4, "lift, put back", anchor="end")
    save("step-7.svg", TW, TH, body, "Step 7: the crank is lifted off its pin and put back (an arrow up and an arrow down beside "
         "it); the dot on the front rim is ringed: the knob arrow goes back on the dot.", page=8, kind="try", step="7",
         parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], new_parts=[],
         no_new_parts_reason="the crank is lifted and put back: nothing new", arrows=[{"target": "base.crank_dot", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="every wheel at rest (turn 0)")


def step8():
    lift = 12.0
    Fr = fr((1.0, 4.0, TW - 2.0, TH - 5.0), lift=(("w4", lift),))
    body = Fr.paint(None, 0.2)
    c = axle_top("w4")
    x0, y0 = Fr.w((c[0], c[1], c[2] + 1.0))
    x1, y1 = Fr.w((c[0], c[1], c[2] + lift - 2.0))
    body += C.arrow(x0, y0, x1, y1, w=0.6, hs=1.8, colour=C.CORAL)
    body += label(TW - 1.0, 4.4, "4, 3, 2, 1", anchor="end")
    save("step-8.svg", TW, TH, body, "Step 8: wheel 4, at the back left, is lifted off its pin first (an arrow up); '4, 3, 2, 1': the "
         "order the wheels come off.", page=8, kind="try", step="8",
         parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], new_parts=[],
         no_new_parts_reason="the wheels are lifted off: nothing new", arrows=[{"target": "base.step_4_read_arrow", "tip_gap_mm": 0.5}],
         shows_answer=False, hides="every wheel at rest (turn 0)")


def step9():
    lift = 10.0
    Fr = fr((1.0, 1.0, 27.0, TH - 2.0), wheels=("w1",), lift=(("w1", lift),))
    body = Fr.paint(None, 0.2)
    top = axle_top("w1")
    x0, y0 = Fr.w((top[0], top[1], top[2] + lift - 1.0))
    x1, y1 = Fr.w((top[0], top[1], top[2] + 0.8))
    body += C.arrow(x0, y0, x1, y1, w=0.6, hs=1.8, colour=C.CORAL)
    body += label(2.0, 4.4, "1 first", anchor="start")
    Fz = fr((1.0, 1.0, 27.0, TH - 2.0), wheels=("w1",))
    z, a = zoom_read(Fz, "w1", "0", 34.0, 13.0, 7.2, "z9", k=3.4)
    body += z + label(34.0, 24.6, "0", weight=800)
    save("step-9.svg", TW, TH, body, "Step 9: wheel 1 goes back first, down onto its pin (an arrow down, '1 first'); the other wheels "
         "are off. A zoom circle shows the arrow on its pin with 0 next to it, ringed: each wheel is turned until 0 is at the arrow "
         "and it drops. Wheels 2, 3 and 4 not shown (they go back the same way).", page=8, kind="try", step="9",
         parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], omitted_named_in_caption=["wheel"],
         new_parts=[], no_new_parts_reason="the wheels are put back: nothing new",
         arrows=[{"target": "base.step_1_read_arrow", "tip_gap_mm": 0.5}, {"target": "wheel 1.reading_digit", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="shows 0 only (turn 0, the set-up)")


def step10():
    Fr = fr((1.0, 1.0, 30.0, TH - 2.0), view=TOP)
    body = Fr.paint(None, 0.2)
    for w in W4:
        x, y = Fr.w(read_pt(w, "0"))
        body += ring(x, y, 1.8, w=0.6)
    body += label(TW - 0.5, 8.0, "0 0", anchor="end", weight=800) + label(TW - 0.5, 13.0, "0 0", anchor="end", weight=800)
    body += label(TW - 0.5, 20.0, "turn 0", anchor="end", halo=False)
    save("step-10.svg", TW, TH, body, "Step 10: the counter from above; at each wheel's arrow the digit 0 is ringed; beside it '0 0 / "
         "0 0' as the wheels sit (back row 4 and 3, front row 1 and 2) and 'turn 0'.", page=8, kind="try", step="10",
         parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], new_parts=[],
         no_new_parts_reason="a check: nothing new", arrows=[{"target": "wheel 1.reading_digit", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="turn 0 only: every wheel shows 0")


def step11():
    Fr = fr((1.0, 4.0, TW - 2.0, TH - 5.0))
    body = Fr.paint(None, 0.2) + knob_hand(Fr, s=0.5) + hold_hand(Fr, s=0.5)
    kx, ky = Fr.w((0.0, 0.0, I["crank_top"]))
    body += C.arc_arrow(kx, ky - 0.5, 6.4, 2.6, 200, 530, w=0.7, hs=2.2, colour=C.CORAL)
    dot = Fr.w(feat("base", "crank_dot"))
    body += ring(dot[0], dot[1], 1.6)
    body += label(TW - 1.0, 4.4, "“one!”", anchor="end", weight=800)
    save("step-11.svg", TW, TH, body, "Step 11: one hand flat on the base, the other turns the knob; a curved arrow goes once round "
         "the knob, back to the dot (ringed); 'one!'.", page=8, kind="try", step="11",
         parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], new_parts=[],
         no_new_parts_reason="one turn: nothing new", arrows=[{"target": "crank.knob_top_arrow", "tip_gap_mm": 0.5}],
         shows_answer=False, hides="the wheels are drawn at rest and too small to read: no reading after the turn")


def plan():
    W, H = 52.0, 40.0
    Fr = fr((2.0, 1.0, W - 4.0, H - 8.0), view=TOP)
    body = Fr.paint(None, 0.2)
    for w in W4:
        x, y = Fr.w(I["POS"][w] + (I["ZB"][w] + 9.0,))
        body += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.6" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>' + C.text(x, y + 1.4, w[1], size=LAB, weight=800)
    x, y = Fr.w((0.0, 0.0, I["crank_top"]))
    body += label(x + 2.0, y - 4.6, "crank", size=LAB)
    body += C.arrow(W / 2, H - 5.0, W / 2, H - 1.0, w=0.6, hs=1.8) + label(W / 2 + 3.0, H - 1.6, "you", anchor="start", halo=False)
    save("plan.svg", W, H, body, "A plan of the counter from above, as it sits: the crank at the left; wheels 1 and 2 in front, "
         "numbered in white circles; wheel 4 behind wheel 1 and wheel 3 behind wheel 2; an arrow at the bottom: 'you'.",
         page=8, kind="device", parts_in_state=["base", "crank", "wheel"], parts_drawn=["base", "crank", "wheel"], new_parts=[],
         arrows=[], shows_answer=False, hides="the wheel numbers cover the wheel centres; the readings are at rest and too small to read")


# ================================================================ pages 9-10: the tag and the circles
def tag_circles(x0, y, r, gap, states, labels=None, boxes=False, bw=None):
    o = ""
    for i, s in enumerate(states):
        cx = x0 + i * gap
        o += f'<circle cx="{cx:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{DARK if s else LIGHT}" stroke="{C.INK}" stroke-width="0.5"/>'
        if boxes:
            o += f'<rect x="{cx - bw / 2:.2f}" y="{y + r + 2.0:.2f}" width="{bw:.2f}" height="{bw * 0.8:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
    return o


def paper_tag(x, y, w, h):
    return (f'<path d="M{x + 5:.2f},{y:.2f} H{x + w:.2f} V{y + h:.2f} H{x + 5:.2f} L{x:.2f},{y + h / 2:.2f} Z" fill="#f7efd8" stroke="{C.INK}" stroke-width="0.5"/>'
            f'<circle cx="{x + 4.2:.2f}" cy="{y + h / 2:.2f}" r="0.9" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>')


TAG = [1, 0, 1, 1]


def tag_boxes():
    W, H = 120.0, 26.0
    body = paper_tag(0.5, 0.5, 70.0, 25.0)
    gap = 14.0
    x0 = 16.0
    for i, w in enumerate(("wheel 4", "wheel 3", "wheel 2", "wheel 1")):
        body += C.text(x0 + i * gap, 5.0, tr(w.split()[1]), size=LAB, weight=800)
    body += tag_circles(x0, 10.5, 3.6, gap, TAG, boxes=True, bw=8.0)
    body += label(74.0, 9.0, "wheel 4 · 3 · 2 · 1", anchor="start", halo=False)
    body += label(74.0, 15.0, "dark = 1", anchor="start", halo=False) + label(74.0, 21.0, "light = 0", anchor="start", halo=False)
    save("tag-boxes.svg", W, H, body, "The tin's tag: four circles in a row, dark, light, dark, dark, numbered 4, 3, 2, 1 above them "
         "(wheel 4 to wheel 1); an empty box under each circle; beside it 'wheel 4 · 3 · 2 · 1', 'dark = 1', 'light = 0'.",
         page=9, kind="try", step="13", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         no_parts_reason="the paper tag of the story: no printed part", shows_answer=False, hides="the boxes are empty; no turn number")


def circles4():
    W, H = 100.0, 22.0
    body = label(1.0, 6.0, "my number: ___", anchor="start", halo=False, weight=800)
    gap = 17.0
    x0 = 42.0
    for i, w in enumerate(("4", "3", "2", "1")):
        body += C.text(x0 + i * gap, 5.0, tr("wheel " + w), size=LAB, weight=700)
        body += f'<circle cx="{x0 + i * gap:.2f}" cy="{14.0:.2f}" r="5.2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    save("circles4.svg", W, H, body, "Four empty circles in a row, labelled wheel 4, wheel 3, wheel 2, wheel 1, and 'my number: ___'.",
         page=9, kind="try", step="14", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         no_parts_reason="the child draws the four wheels: no printed part", shows_answer=False, hides="the circles are empty")


def tag_small():
    W, H = 50.0, 14.0
    body = paper_tag(0.5, 0.5, 49.0, 13.0)
    body += tag_circles(15.0, 7.0, 3.2, 9.5, TAG)
    save("tag-small.svg", W, H, body, "The tin's tag again, small: four circles, dark, light, dark, dark.", page=10, kind="try",
         step="tag", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], no_parts_reason="the paper tag of the story",
         shows_answer=False, hides="circles only; no number")


# ================================================================ page 13: the science (after the reveal)
def science():
    W, H = 96.0, 62.0
    st, _ = C.counter("0000", 11)
    Fr = C.Frame(proj(view=TOP, state=st), C.auto_region(proj(view=TOP, state=st), pad=0.02), (2.0, 1.0, 60.0, H - 10.0))
    body = Fr.paint(None, 0.22)
    worth = {"w1": "1", "w2": "2", "w3": "4", "w4": "8"}
    for w in W4:
        x, y = Fr.w(I["POS"][w] + (I["ZB"][w] + 9.0,))
        body += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.0" fill="{SUNL}" stroke="{C.INK}" stroke-width="0.5"/>' + C.text(x, y + 1.4, worth[w], size=LAB, weight=800)
    lx = 64.0
    body += C.text(lx, 6.0, tr("worth"), size=LAB, anchor="start", weight=800)
    for i, w in enumerate(("w4", "w3", "w2", "w1")):
        y = 14.0 + i * 8.5
        body += C.text(lx, y, tr(f"wheel {w[1]}"), size=LAB, anchor="start", weight=700)
        body += C.text(lx + 27.0, y, worth[w], size=LAB, anchor="end", weight=800)
    body += label(W / 2, H - 2.0, "read: wheel 4, 3, 2, 1", weight=800)
    save("science.svg", W, H, body, "The science: the counter from above, as it sits (crank at the left, wheels 1 and 2 in front, "
         "wheel 4 behind wheel 1, wheel 3 behind wheel 2); in a yellow circle on each wheel its worth: wheel 1 worth 1, wheel 2 "
         "worth 2, wheel 3 worth 4, wheel 4 worth 8; beside it the list wheel 4, 3, 2, 1 with their worth; under it 'read: wheel "
         "4, 3, 2, 1'. The counter is at turn 11 (1 0 1 1).", page=13, kind="science", parts_in_state=["base", "crank", "wheel"],
         parts_drawn=["base", "crank", "wheel"], new_parts=[], arrows=[], shows_answer=True, hides="after the reveal (page 13)")


SUNL = "#fff1c2"


def main():
    bom()
    guess_cards()
    steps_1_6()
    try_it()
    step7()
    step8()
    step9()
    step10()
    step11()
    plan()
    tag_boxes()
    circles4()
    tag_small()
    science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
