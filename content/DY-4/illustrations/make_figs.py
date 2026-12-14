#!/usr/bin/env python3
"""DY-4 technical figures (stage 3, s3-r7-DY-4): parts tray (page 2), the three guess cards (pages 6 and 10), the parts
strip and steps 1-6 (page 7), the arrow strip and steps 7-9 (page 8), steps 10-14 (page 9), the science contrast
(page 13). Writes illustrations/figures.json. Helper code from content/DY-2 (cadfig.py), never its content.

Every printed part is the CAD solid (experiments/DY-4/cad/dy_4.py), posed by the CAD's own posing (dy_4.spinner_use:
belly on the table, deck up). Rings and arrow tips take their points from cad/features.json; each arrow's tip gap to its
feature is recorded. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is
cadfig.hand(), cut at the wrist. Before page 11 no figure shows motion lines, a hooked (turn back) arrow other than on
the guess card that holds it as one of three options, or a filled box; when both spinners are drawn spinning they carry
the same plain arrow. Seen from above, "to the right" = like a clock (clockwise on the paper), "to the left" = the
other way.

Run: .venv/bin/python content/DY-4/illustrations/make_figs.py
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
TOP = (90, 0)             # seen from straight above (the same in every figure, rule 9: the number reads upright)
SIDE = (0, 0)             # seen from the side, the long way
COL = {1: C.SKY, 2: C.CORAL}

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
# tools/l10n.py sees this constant and re-runs this script in its mirror with env L10N_LABELS = JSON {English label:
# translated label} before it swaps the remaining SVG text. Labels whose box depends on the words use tr() and are sized
# to their measured width (Q-045); with no map every figure is byte-identical to the English one.
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def tag(x, y, label, col, anchor="start", chip=True):
    """a part tag sized to its (translated) label; y is the text baseline"""
    t = tr(label)
    w = lab_w(t) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    o = f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    o += C.text(x0 + (3.9 if chip else 1.2), y, t, size=LAB, anchor="start", weight=700)
    return o, w


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True):
    t = tr(s)
    if "|" in t:   # a translated label may break with '|': lines stacked upward, the last on baseline y
        ls = [q.strip() for q in t.split("|")]
        return "".join(label(x, y - (len(ls) - 1 - i) * size * 1.12, q, anchor, size, weight, halo) for i, q in enumerate(ls))
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight)


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def table_line(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{C.MIST}" stroke-width="0.6"/>'


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def ring(x, y, r, col=C.PLUM):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{col}" stroke-width="0.7"/>'


def spinner(which, box, view=TOP, pad=0.03):
    it = C.Item(f"spinner_{which}", colour=COL[which])
    P = C.Proj([it], view)
    Fr = C.Frame(P, C.auto_region(P, pad=pad), box)
    return Fr.draw(lw=0.3), Fr, it


def spin_arrow(Fr, way, w=0.8, hs=2.4, k=1.0):
    """the plain spin arrow round a spinner seen from above: 'right' = like a clock (clockwise on the paper), 'left' =
    the other way. The same arc for every spinner; returns (svg, the arrow's tip in figure mm)"""
    cx, cy = Fr.w((0, 0, 11.0))
    rx, ry = 47.0 * Fr.s * k, 27.0 * Fr.s * k
    a0, a1 = (110, 20) if way == "right" else (70, 160)
    return C.arc_arrow(cx, cy, rx, ry, a0, a1, w=w, hs=hs)


def hook_arrow(cx, cy, r, w=0.8, hs=2.2, col=C.INK):
    """a hooked arrow: goes round to the left (anticlockwise on the paper) over the top, then makes a U-turn and comes
    back the other way on a smaller arc, head at its end (the 'turns back' card and the science picture)"""
    out = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for a in range(10, 171, 8)]
    ri = r * 0.62
    (ox, oy) = out[-1]
    ix, iy = cx + ri * math.cos(math.radians(170)), cy - ri * math.sin(math.radians(170))
    turn = [(ox + (ix - ox) * t - 0.35 * r * math.sin(math.pi * t), oy + (iy - oy) * t + 0.15 * r * math.sin(math.pi * t)) for t in (0.33, 0.66)]
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in out + turn + [(ix, iy)])
    o = (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    return o + C.arc_arrow(cx, cy, ri, ri, 170, 70, w=w, hs=hs, colour=col)


def stop_dot(x, y, r=2.2):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.4"/>'


def pencil_side(x, y, L=30.0):
    """a round pencil lying flat on the table (seen from the side), its left end the sharpened point"""
    r = 1.6
    return (f'<rect x="{x:.2f}" y="{y - 2 * r:.2f}" width="{L:.2f}" height="{2 * r:.2f}" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.35"/>'
            f'<path d="M{x:.2f},{y - 2 * r:.2f} L{x - 5:.2f},{y - r:.2f} L{x:.2f},{y:.2f} Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.35"/>'
            f'<path d="M{x - 5:.2f},{y - r:.2f} L{x - 3.4:.2f},{y - r - 0.55:.2f} L{x - 3.4:.2f},{y - r + 0.55:.2f} Z" fill="{C.INK}"/>'
            f'<rect x="{x + L:.2f}" y="{y - 2 * r:.2f}" width="3.4" height="{2 * r:.2f}" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.35"/>')


def times4(x, y):
    return C.text(x, y, "×4", size=LAB + 0.6, weight=800, anchor="start")


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""
    x = 1.0
    for w in (1, 2):
        ta, Fa, _ = spinner(w, (x, 1.0, 50.0, 22.0))
        ts, Fs, _ = spinner(w, (x + 52.0, 13.0, 34.0, 7.0), view=SIDE, pad=0.02)
        body += ta + ts + table_line(x + 52.0, x + 86.0, 20.3)
        body += label(x + 69.0, 10.0, "side", weight=500, halo=False)
        t, _ = tag(x + 43.0, H - 1.9, f"×1 spinner {w}", COL[w], anchor="middle")
        body += t
        x += 92.0
    save("bom.svg", W, H, body, "What you need: the two printed spinners, each from above and from the side, the same size and "
         "the same long curved shape with a flat deck. The number 1 or 2 is cut into the deck. Each has two round bumps "
         "level with the deck, sticking out at the sides: spinner 1 straight across the middle, spinner 2 at two opposite "
         "corners. No arrows.", page=2, kind="bom", parts_in_state=["spinner_1", "spinner_2"],
         parts_drawn=["spinner_1", "spinner_2"], new_parts=[{"id": "spinner_1", "qty": 1}, {"id": "spinner_2", "qty": 1}],
         arrows=[], shows_answer=False, hides="nothing spins; no arrow on either spinner")


# ================================================================ guess cards (pages 6 and 10)
def neutral_spinner(cx, cy, s=0.36):
    """a plain spinner outline from above (no number, no bumps: the card is the same for spinner 1 and spinner 2)"""
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{42.5 * s:.2f}" ry="{12 * s:.2f}" fill="#e7d9f2" stroke="{C.INK}" stroke-width="0.45"/>')


def guess_cards():
    W, H = 40.0, 26.0
    cx, cy = W / 2, 11.5
    extra = max(tr(s).count("|") for s in ("stops", "keeps spinning", "turns back")) * LAB * 1.12
    H += extra   # a translated two-line label: every card grows the same (English: 0, unchanged)
    for name, kind, lab, alt in (
            ("guess-stops.svg", "stops", "stops", "Guess card: a spinner from above with a red stop dot: it stops."),
            ("guess-keeps.svg", "keeps", "keeps spinning", "Guess card: a spinner from above with a long arrow going round and round: it keeps spinning."),
            ("guess-back.svg", "back", "turns back", "Guess card: a spinner from above with a hooked arrow that goes round, then bends back: it turns back.")):
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += neutral_spinner(cx, cy)
        if kind == "stops":
            body += stop_dot(cx + 12.5, cy - 6.0)
        elif kind == "keeps":
            body += C.arc_arrow(cx, cy, 17.5, 8.0, 110, 400, w=0.7, hs=2.0)
            body += C.arc_arrow(cx, cy, 14.0, 6.2, 290, 560, w=0.5, hs=1.6)
        else:
            body += hook_arrow(cx, cy + 0.5, 15.0 * 0.6, w=0.7, hs=2.0)
        body += label(W / 2, H - 2.6, lab, weight=800, halo=False)
        save(name, W, H, body, alt, page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
             hides="a plain spinner outline, the same on all three cards and for both spinners; one of three options, no result")


# ================================================================ page 7: parts strip + steps 1-6 (56 x 40 mm)
SW, SH = 56.0, 40.0


def parts7():
    W, H = 182.0, 13.0
    body = ""
    x = 1.0
    for w in (1, 2):
        t, Fr, _ = spinner(w, (x, 0.5, 24.0, 12.0))
        body += t
        tg, tw = tag(x + 25.5, 8.6, f"×1 spinner {w}", COL[w])
        body += tg
        x += 25.5 + tw + 6.0
    body += pencil_side(x + 5.0, 8.8, 20.0)
    tg, _ = tag(x + 31.0, 8.6, "×1 pencil", C.SUN)
    body += tg
    save("parts-7.svg", W, H, body, "Parts for steps 1 to 14: 1 spinner 1, 1 spinner 2 and 1 round pencil.", page=7, kind="bom",
         parts_in_state=["spinner_1", "spinner_2"], parts_drawn=["spinner_1", "spinner_2"],
         new_parts=[{"id": "spinner_1", "qty": 1}, {"id": "spinner_2", "qty": 1}], arrows=[], shows_answer=False)


def two_from_above(box_w=SW, y0=1.0, h=17.0):
    o, frs = "", []
    for i, w in enumerate((1, 2)):
        t, Fr, it = spinner(w, (1.0, y0 + i * (h + 1.5), box_w - 2.0, h))
        o += t
        frs.append(Fr)
    return o, frs


def step1():
    body, (F1, F2) = two_from_above()
    arrows = []
    for w, Fr in ((1, F1), (2, F2)):
        nx, ny = Fr.w(C.feat(f"spinner_{w}", "number"))
        body += ring(nx, ny, 4.2)
        ax, ay = nx + 14.0, ny - 3.5
        tip = (nx + 4.6, ny - 0.8)
        body += C.arrow(ax, ay, tip[0], tip[1], w=0.5, hs=1.5)
        arrows.append({"target": f"spinner_{w}.number", "tip_gap_mm": round(math.hypot(tip[0] - nx, tip[1] - ny) - 4.2, 2)})
    save("step-1.svg", SW, SH, body, "Step 1: spinner 1 and spinner 2 seen from above; the number cut into each flat deck, 1 and "
         "2, is circled, with a short arrow pointing at it.", page=7, kind="build", step="1",
         parts_in_state=["spinner_1", "spinner_2"], parts_drawn=["spinner_1", "spinner_2"],
         new_parts=[{"id": "spinner_1", "qty": 1}, {"id": "spinner_2", "qty": 1}], arrows=arrows, shows_answer=False,
         hides="nothing spins")


def step2():
    body = ""
    arrows = []
    for i, w in enumerate((1, 2)):
        x0 = 1.0 + i * 28.0
        t, Fr, it = spinner(w, (x0, 16.0, 26.0, 10.0), view=SIDE, pad=0.02)
        body += t
        nx, ny = Fr.w(C.feat(f"spinner_{w}", "number"))
        tip = (nx, ny - 1.0)
        body += C.arrow(nx, ny - 11.0, tip[0], tip[1], w=0.7, hs=2.0)
        body += C.text(nx + 5.0, ny - 7.0, str(w), size=LAB + 1, weight=800, colour=COL[w], anchor="start")
        arrows.append({"target": f"spinner_{w}.number", "tip_gap_mm": 1.0})
    body += table_line(0.5, SW - 0.5, 26.3)
    body += label(SW / 2, 35.5, "number up", weight=600, halo=False)
    save("step-2.svg", SW, SH, body, "Step 2: both spinners seen from the side, lying on the bare table on their curved bellies, "
         "flat deck and number up; an arrow over each points down onto it.", page=7, kind="build", step="2",
         parts_in_state=["spinner_1", "spinner_2"], parts_drawn=["spinner_1", "spinner_2"],
         no_new_parts_reason="the same two spinners as step 1", arrows=arrows, shows_answer=False, hides="nothing spins")


def step3():
    body = ""
    arrows = []
    for i, w in enumerate((1, 2)):
        x0 = 3.0 + i * 26.0
        t, Fr, it = spinner(w, (x0, 6.0 + i * 4.0, 24.0, 12.0))
        body += t
        end = "end_minus_x" if i == 0 else "end_plus_x"
        ex, ey = Fr.w(C.feat(f"spinner_{w}", end))
        body += C.hand(ex + (1.5 if i == 0 else -1.5), ey + 3.5, s=0.62, ang=120 if i == 0 else 60)
        arrows.append({"target": f"spinner_{w}.{end}", "tip_gap_mm": 0.0})
    body += qmark(SW / 2, 34.0, size=8.0)
    save("step-3.svg", SW, SH, body, "Step 3: one spinner in each hand (hands cut at the wrist), each held flat by one end; a "
         "question mark under them: is one heavier?", page=7, kind="build", step="3", parts_in_state=["spinner_1", "spinner_2"],
         parts_drawn=["spinner_1", "spinner_2"], no_new_parts_reason="the same two spinners", arrows=arrows,
         shows_answer=False, hides="no scale, no number for the weight")


def press_side(which, box, hand_s=0.7):
    """spinner `which` from the side on the table, a fingertip (hand cut at the wrist) on its +x end, a short arrow down"""
    t, Fr, it = spinner(which, box, view=SIDE, pad=0.04)
    ex, ey = Fr.w(C.feat(f"spinner_{which}", "end_plus_x"))
    ex -= 2.0
    o = t + C.hand(ex + 1.0, ey - 5.5, s=hand_s, ang=-60, press=True)
    tip = (ex - 4.5, ey - 0.6)
    o += C.arrow(ex - 4.5, ey - 8.5, tip[0], tip[1], w=0.6, hs=1.6)
    g = round(math.hypot(tip[0] - (ex - 4.5), tip[1] - ey), 2)
    return o, Fr, g


def step4():
    o, Fr, g = press_side(1, (2.0, 16.0, 46.0, 9.0))
    body = o + table_line(0.5, SW - 0.5, 25.4) + C.text(8.0, 12.0, "1", size=LAB + 1, weight=800, colour=COL[1])
    body += qmark(25.0, 36.0, size=7.0)
    save("step-4.svg", SW, SH, body, "Step 4: spinner 1 from the side on the table; a fingertip (hand cut at the wrist) presses "
         "one end down, with a short arrow down. A question mark: what does it do? No motion lines.", page=7, kind="build",
         step="4", parts_in_state=["spinner_1"], parts_drawn=["spinner_1"], no_new_parts_reason="spinner 1 from step 1",
         arrows=[{"target": "spinner_1.end_plus_x", "tip_gap_mm": g}], shows_answer=False, hides="what it does is not drawn")


def step5():
    body, (F1, F2) = two_from_above()
    arrows = []
    for w, Fr in ((1, F1), (2, F2)):
        for b in ("bump_1", "bump_2"):
            bx, by = Fr.w(C.feat(f"spinner_{w}", b))
            body += ring(bx, by, 10.0 * Fr.s + 1.2)
        arrows.append({"target": f"spinner_{w}.bump_1", "tip_gap_mm": 0.0})
    body += qmark(SW - 5.0, 21.0, size=7.0)
    save("step-5.svg", SW, SH, body, "Step 5: spinner 1 and spinner 2 from above, the two bumps of each circled: spinner 1's "
         "straight across the middle, spinner 2's at two opposite corners. A question mark: where are they?", page=7,
         kind="build", step="5", parts_in_state=["spinner_1", "spinner_2"], parts_drawn=["spinner_1", "spinner_2"],
         no_new_parts_reason="the same two spinners", arrows=arrows, shows_answer=False,
         hides="only where the bumps sit (the variable); nothing spins")


def step6():
    body = table_line(0.5, SW - 0.5, 24.0) + pencil_side(12.0, 24.0, 30.0)
    body += C.arrow(27.0, 8.0, 27.0, 18.4, w=0.7, hs=2.0)
    body += qmark(48.0, 16.0, size=7.0)
    save("step-6.svg", SW, SH, body, "Step 6: a round pencil lying flat on the bare table, seen from the side; an arrow down "
         "onto it. A question mark: does it stay still?", page=7, kind="build", step="6", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "pencil", "qty": 1}], arrows=[{"target": "pencil", "tip_gap_mm": 0.4}], shows_answer=False,
         hides="nothing spins")


# ================================================================ page 8: arrow strip, steps 7-9
def arrow_strip():
    W, H = 182.0, 22.0
    body = ""
    for i, way in enumerate(("right", "left")):
        x0 = 4.0 + i * 92.0
        cx, cy = x0 + 18.0, 11.0
        body += f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="12" ry="3.6" fill="#e7d9f2" stroke="{C.INK}" stroke-width="0.45"/>'
        a0, a1 = (110, 20) if way == "right" else (70, 160)
        body += C.arc_arrow(cx, cy, 16.0, 8.0, a0, a1, w=0.8, hs=2.4)
        l1, l2 = ("to the right", "like a clock") if way == "right" else ("to the left", "the other way")
        body += label(x0 + 37.0, 9.6, l1, anchor="start", weight=800, halo=False)
        body += label(x0 + 37.0, 15.6, l2, anchor="start", weight=500, halo=False)
    save("arrows.svg", W, H, body, "Two arrows over a spinner seen from above: to the right goes round like a clock; to the left "
         "goes the other way.", page=8, kind="try", step="arrows", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="the same plain spinner outline for both ways; no result")


def spin_step(which, way, name, step, page, box_w, box_h, alt, x4=False):
    t, Fr, it = spinner(which, (box_w * 0.16, box_h * 0.2, box_w * 0.68, box_h * 0.5))
    body = t
    ex, ey = Fr.w(C.feat(f"spinner_{which}", "end_plus_x"))
    body += C.hand(ex + 2.0, ey + 1.5, s=0.55 * box_w / 56.0 + 0.2, ang=20)
    body += spin_arrow(Fr, way, w=0.8, hs=2.2, k=1.12)
    if x4:
        body += times4(1.0, box_h - 2.0)
    save(name, box_w, box_h, body, alt, page=page, kind="try", step=str(step), parts_in_state=[f"spinner_{which}"],
         parts_drawn=[f"spinner_{which}"], arrows=[{"target": f"spinner_{which}.number", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="the same plain arrow and drawing for both spinners; no motion lines, no hooked arrow")


def step9():
    W, H = SW, SH
    body = ""
    for i, w in enumerate((1, 2)):
        x0 = 1.0 + i * 28.0
        body += f'<rect x="{x0:.2f}" y="2" width="26" height="26" rx="1.4" fill="#ffffff" stroke="{C.INK}" stroke-width="0.6"/>'
        body += label(x0 + 13.0, 34.0, f"spinner {w}", weight=800, halo=False)
    save("step-9.svg", W, H, body, "Step 9: two empty boxes, labelled spinner 1 and spinner 2, to draw an arrow in.", page=8,
         kind="try", step="9", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="both boxes empty")


# ================================================================ page 9: steps 10-14 (34 x 26 mm)
TW, TH = 34.0, 27.0


def step14():
    body = ""
    gs = []
    for i, w in enumerate((1, 2)):
        y0 = 2.0 + i * 12.5
        o, Fr, g = press_side(w, (5.0, y0 + 4.0, 21.0, 4.6), hand_s=0.42)
        body += o + C.text(1.0, y0 + 8.6, str(w), size=LAB, weight=800, colour=COL[w], anchor="start")
        body += table_line(4.0, 30.0, y0 + 8.9)
        gs.append({"target": f"spinner_{w}.end_plus_x", "tip_gap_mm": g})
    body += qmark(TW - 2.5, TH - 2.0, size=5.5)
    save("step-14.svg", TW, TH, body, "Step 14: spinner 1 and spinner 2 from the side, one above the other; a fingertip (hand cut "
         "at the wrist) presses one end of each down, a short arrow down; a question mark. No arrow round either spinner.",
         page=9, kind="try", step="14", parts_in_state=["spinner_1", "spinner_2"], parts_drawn=["spinner_1", "spinner_2"],
         arrows=gs, shows_answer=False, hides="what happens after the press is not drawn")


# ================================================================ page 13: science contrast (after the reveal)
def why_contrast():
    W, H = 86.0, 40.0
    body = ""
    for i, w in enumerate((1, 2)):
        x0 = 1.0 + i * 44.0
        t, Fr, it = spinner(w, (x0, 3.0, 26.0, 14.0))
        body += t + spin_arrow(Fr, "left", w=0.6, hs=1.8, k=1.1)
        if w == 1:
            body += C.arrow(x0 + 28.0, 10.0, x0 + 33.5, 10.0, w=0.5, hs=1.4) + stop_dot(x0 + 37.5, 10.0, 2.0)
        else:
            for ex in ("end_plus_x", "end_minus_x"):
                px, py = Fr.w(C.feat("spinner_2", ex))
                body += (f'<path d="M{px - 1.5:.2f},{py + 5.0:.2f} q1.5,-2 0,-4 M{px + 1.5:.2f},{py + 5.0:.2f} q-1.5,-2 0,-4" '
                         f'fill="none" stroke="{C.INK}" stroke-width="0.4"/>')
            body += C.arrow(x0 + 28.0, 10.0, x0 + 31.0, 10.0, w=0.5, hs=1.4) + hook_arrow(x0 + 36.5, 9.0, 4.2, w=0.6, hs=1.7)
        body += label(x0 + 19.0, 27.5, f"spinner {w}", weight=800, halo=False)
        body += label(x0 + 19.0, 33.5, "spun to the left", weight=500, halo=False)
    save("why-contrast.svg", W, H, body, "Left: spinner 1 from above, its bumps straight across, spun to the left, then a stop "
         "dot. Right: spinner 2 from above, its bumps at opposite corners, spun to the left, small rocking marks at its ends, "
         "then a hooked arrow coming back the other way.", page=13, kind="science", parts_in_state=["spinner_1", "spinner_2"],
         parts_drawn=["spinner_1", "spinner_2"], arrows=[], shows_answer=True)


def main():
    bom()
    guess_cards()
    parts7()
    step1()
    step2()
    step3()
    step4()
    step5()
    step6()
    arrow_strip()
    a7 = ("Step {n}: spinner {w} from above on the table, finger and thumb (hand cut at the wrist) at one end, and the plain "
          "arrow to the right, round like a clock. The same drawing and arrow as for the other spinner.")
    spin_step(1, "right", "step-7.svg", 7, 8, SW, SH, a7.format(n=7, w=1))
    spin_step(2, "right", "step-8.svg", 8, 8, SW, SH, a7.format(n=8, w=2))
    step9()
    a10 = ("Step {n}: spinner {w} from above, finger and thumb (hand cut at the wrist) at one end, the plain arrow {way}, and "
           "×4. The same drawing for both spinners.")
    for n, w, way in ((10, 1, "right"), (11, 1, "left"), (12, 2, "right"), (13, 2, "left")):
        spin_step(w, way, f"step-{n}.svg", n, 9, TW, TH, a10.format(n=n, w=w, way="to the right, like a clock" if way == "right" else "to the left, the other way"), x4=True)
    step14()
    why_contrast()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
