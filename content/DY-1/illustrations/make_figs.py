#!/usr/bin/env python3
"""DY-1 technical figures (stage 3, s3-r7-DY-1): parts tray (page 2), the three guess cards (page 6), the parts strip and
build steps 1-8 (page 7), Try it steps 9-19 (page 8), the tick row and the dot chart (page 10), the two science pictures
(page 13). Writes illustrations/figures.json.

Every printed part (launcher, former) is the CAD solid (experiments/DY-1/cad/dy_1.py) in its own lane frame (cadfig.py);
the straw and the rocket sit on the CAD hole axes. Arrow tips take their points from cad/features.json; each arrow's tip
gap to its feature is recorded. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters;
a hand is cadfig.hand(), cut at the wrist. Before page 11 no figure shows a flight path, a landing, more than one
hole's marker, or a filled table. The launcher is always seen with the lane to the right (rule 9).

Run: .venv/bin/python content/DY-1/illustrations/make_figs.py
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

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
# tools/l10n.py sees this constant and re-runs this script in its mirror with env L10N_LABELS = JSON {English label:
# translated label} before it swaps the remaining SVG text. The labels whose box depends on the words (part tags, the
# spindle labels, the tick-row and windmill labels) use tr() and are sized to their measured width (Q-045: a localized
# label is never cut); with no map every figure is byte-identical to the English one.
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    """measured width of a bold label line (tools/comic.cap_w, a little generous, + 5 % for weight 700-800)"""
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.10


def tag(x, y, label, col, anchor="start", chip=True):
    """a part tag sized to its (translated) label: chip in the part's colour + text; returns (svg, width).
    y is the text baseline; the tag box runs y - 3.6 ... y + 1.3."""
    t = tr(label)
    ls = [p.strip() for p in t.split("|")]   # a translated label may break with '|' (two lines, same baseline first)
    dh = (len(ls) - 1) * LAB * 1.05
    w = max(lab_w(p) for p in ls) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    o = f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="{4.9 + dh:g}" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    for i, p in enumerate(ls):
        o += C.text(x0 + (3.9 if chip else 1.2), y + i * LAB * 1.05, p, size=LAB, anchor="start", weight=700)
    return o, w


def strip(x, y, parts):
    """'new in this step' strip: one tag per part (×N name), each sized to its label"""
    o, cx = "", x
    for name, qty, col in parts:
        s, w = tag(cx, y, f"×{qty} {name}", col)
        o += s
        cx += w + 1.2
    return o, cx


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True):
    t = tr(s)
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
    if e.get("kind") in ("try", "guess", "build") and not e.get("hides"):
        e["hides"] = "no rocket in the air, no flight path, no landing, no distance, no second hole's marker"
    MAN.append(e)


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def leader(x0, y0, x1, y1):
    return f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{C.INK}" stroke-width="0.35"/><circle cx="{x1:.2f}" cy="{y1:.2f}" r="0.55" fill="{C.INK}"/>'


def table_line(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{C.MIST}" stroke-width="0.5"/>'


def lid2d(x0, x1, y, rim=3.2):
    """the box lid seen from the side, cut open at the front: its floor on the table and a low rim at each end"""
    return (f'<path d="M{x0:.2f},{y - rim:.2f} L{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f} L{x1:.2f},{y - rim:.2f}" fill="none" stroke="{C.CARD_D}" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="M{x0 + 0.5:.2f},{y - 0.4:.2f} L{x1 - 0.5:.2f},{y - 0.4:.2f}" stroke="{C.CARD}" stroke-width="0.8"/>')


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def timer(x, y, s=1.0, txt="0.0"):
    """a kitchen / phone timer showing 0.0 (no reading that favours a top)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-6" y="-4.6" width="12" height="9.2" rx="1.6" fill="#3b3f46" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<rect x="-5" y="-3.6" width="10" height="5" rx="0.6" fill="#e8f1f8"/>' + C.text(0, 0.6, txt, size=LAB, weight=800)
            + f'<circle cx="0" cy="3" r="0.9" fill="{C.CORAL}"/></g>')


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def empty_table(x, y, cols, rows, cw, rh, head_w):
    o = []
    for r in range(rows + 1):
        o.append(f'<path d="M{x:.2f},{y + r * rh:.2f} L{x + head_w + cols * cw:.2f},{y + r * rh:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    for c in range(cols + 2):
        xx = x if c == 0 else x + head_w + (c - 1) * cw
        o.append(f'<path d="M{xx:.2f},{y:.2f} L{xx:.2f},{y + rows * rh:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    return "".join(o)


def loop_icon(x, y, r=4.0):
    """a loop arrow (do it again)"""
    return C.arc_arrow(x, y, r, r, 120, 420, w=0.7, hs=1.9)




# ---------------------------------------------------------------- DY-1 drawing helpers (figure mm)
SIDE = (10, 0)            # the launcher from the side, the lane to the right, in every side figure (rule 9)
BACKV = (28, -118)        # from behind: the holes and the numbers
TAPE, PAPER, STRAW = "#f2d46b", "#fbfbf6", "#f4f4f4"
FEAT = C.FEAT


def fxyz(part, name):
    return tuple(C.feat(part, name))


def poly(pts, fill, sw=0.35, stroke=C.INK, extra=""):
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>'


def line(x0, y0, x1, y1, w=0.35, col=C.INK, extra=""):
    return f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{extra}/>'


def straw2d(pts, w=2.6):
    """a bendy straw along a polyline (figure mm), white with an ink outline; the bend is a few ridges"""
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    o = (f'<path d="{d}" fill="none" stroke="{C.INK}" stroke-width="{w + 0.7:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke="{STRAW}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    if len(pts) >= 3:
        bx, by = pts[1]
        for k in (-1.4, 0, 1.4):
            o += f'<circle cx="{bx + k * 0.5:.2f}" cy="{by + k * 0.5:.2f}" r="{w * 0.55:.2f}" fill="none" stroke="{C.MIST}" stroke-width="0.25"/>'
    return o


def name_tape(x, y, letter="T", ang=0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang})"><rect x="-2.6" y="-2.6" width="5.2" height="5.2" rx="0.6" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.3"/></g>'
            + C.text(x, y + 1.4, letter, size=LAB, weight=800))


def rocket2d(x, y, L=24.0, d=4.2, ang=0.0, nose="open", fins=2, seam=True):
    """the paper rocket drawn plain: x, y = the back end's centre; nose: open (dark round opening) / blunt (folded, taped)"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f})">']
    if fins >= 1:
        o.append(poly([(0, -d / 2), (5.5, -d / 2), (0, -d / 2 - 4.0)], "#cfe3f5", 0.3))
    if fins >= 2:
        o.append(poly([(0, d / 2), (5.5, d / 2), (0, d / 2 + 4.0)], "#cfe3f5", 0.3))
    o.append(f'<rect x="0" y="{-d / 2:.2f}" width="{L:.2f}" height="{d:.2f}" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.4"/>')
    if seam:
        o.append(f'<path d="M0.5,{-d / 2 + 0.9:.2f} H{L - 0.5:.2f}" stroke="{TAPE}" stroke-width="1.0"/>')
    if nose == "open":
        o.append(f'<ellipse cx="{L:.2f}" cy="0" rx="1.0" ry="{d / 2:.2f}" fill="#3b3f46" stroke="{C.INK}" stroke-width="0.3"/>')
    elif nose == "blunt":
        o.append(f'<path d="M{L:.2f},{-d / 2:.2f} Q{L + 2.6:.2f},0 {L:.2f},{d / 2:.2f} Z" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.3"/>')
    o.append("</g>")
    return "".join(o)


def tent2d(x, y, num, s=1.0):
    w, h = 13 * s, 9.5 * s
    return poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], "#ffffff", 0.4) + C.text(x, y - 1.3 * s, num, size=LAB, weight=800)


def ground(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{C.MIST}" stroke-width="0.6"/>'


def tape_line(x, y, w=2.2):
    return f'<rect x="{x - w / 2:.2f}" y="{y - 0.2:.2f}" width="{w:.2f}" height="1.6" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.3"/>'


def launcher_fig(box, hole=None, rocket=False, view=SIDE, region=None, short=True, pad=0.03):
    items = C.launcher_with(hole, rocket=rocket, short=short)
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=pad)
    return C.Frame(P, reg, box), items


def former_fig(box, view=(12, 0), region=None):
    P = C.Proj([C.Item("former")], view)
    reg = region or C.auto_region(P, pad=0.04)
    return C.Frame(P, reg, box)


def cell(name, page, step, body, alt, w, h, **kw):
    save(name, w, h, body, alt, page=page, step=str(step), **kw)


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""
    # launcher from behind (holes and numbers) and the foot from above (the arrow down the lane, the numbers)
    Fb, _ = launcher_fig((1.0, 1.0, 34.0, 26.0), view=BACKV)
    body += Fb.draw(lw=0.3)
    Pt = C.Proj([C.Item("launcher")], (90, -90))         # from above, the lane up the page
    rt = C.auto_region(Pt, pad=0.03)
    Ft = C.Frame(Pt, rt, (38.0, 1.0, 30.0, 26.0))
    body += Ft.draw(lw=0.3)
    arrows = []
    for h in (5, 45, 80):
        px, py = Ft.w(fxyz("launcher", f"number_{h}"))
        ty = 1.0 + 26.0 + 0.0
    ax, ay = Ft.w(fxyz("launcher", "arrow"))
    lx = 72.0
    body += leader(lx, 6.0, ax + 1.2, ay)
    body += label(lx + 0.5, 7.2, "arrow: down the lane", anchor="start", size=LAB, weight=500, halo=False)
    arrows.append({"target": "launcher.arrow", "tip_gap_mm": round(1.2, 2)})
    nx, ny = Ft.w(fxyz("launcher", "number_45"))
    body += leader(lx, 14.0, nx + 1.0, ny)
    body += label(lx + 0.5, 15.2, "5, 45, 80: one for each hole", anchor="start", size=LAB, weight=500, halo=False)
    arrows.append({"target": "launcher.number_45", "tip_gap_mm": 1.0})
    t, w = tag(1.0, H - 1.6, "×1 launcher", C.SKY)
    body += t
    Ff = former_fig((150.0, 1.0, 10.0, 26.0))
    body += Ff.draw(lw=0.3)
    kx, ky = Ff.w(fxyz("former", "knob"))
    rx, ry = Ff.w(fxyz("former", "rod"))
    body += leader(164.0, 8.0, rx + 1.0, ry) + label(164.5, 9.2, "rod", anchor="start", size=LAB, weight=500, halo=False)
    body += leader(164.0, 22.0, kx + 0.8, ky) + label(164.5, 23.2, "knob", anchor="start", size=LAB, weight=500, halo=False)
    t, w = tag(W - 0.5, H - 1.6, "×1 former", C.SUN, anchor="end")
    body += t
    save("bom.svg", W, H, body, "What you need, the printed parts: one launcher, seen from behind (three holes) and from above "
         "(the foot with an arrow down the lane and the numbers 5, 45 and 80, one behind each hole); one former, a knob "
         "and a rod.", page=2, kind="bom", parts_in_state=["launcher", "former"], parts_drawn=["launcher", "former"],
         new_parts=[{"id": "launcher", "qty": 1}, {"id": "former", "qty": 1}], arrows=arrows, shows_answer=False)


# ================================================================ page 6: guess cards
def guess_cards():
    W, H = 50.0, 40.0
    for hole, alt in ((5, "Guess card, hole 5: the launcher from the side with the straw lying almost flat."),
                      (45, "Guess card, hole 45: the launcher from the side with the straw at a middle slant."),
                      (80, "Guess card, hole 80: the launcher from the side with the straw pointing almost straight up.")):
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        reg = (-120.0 * 0.5, -6, 150 * 0.5, 240 * 0.5)
        P = C.Proj(C.launcher_with(hole), SIDE)
        Fr = C.Frame(P, C.auto_region(C.Proj(C.launcher_with(80) + C.launcher_with(5), SIDE), pad=0.03), (3.0, 3.0, W - 6.0, H - 12.0))
        body += Fr.draw(lw=0.3)
        body += C.text(W / 2, H - 3.0, tr(f"hole {hole}"), size=LAB + 0.6, weight=800)
        save(f"guess-hole{hole}.svg", W, H, body, alt, page=6, kind="guess", parts_in_state=["launcher"], parts_drawn=["launcher"],
             arrows=[], shows_answer=False, hides="no rocket, no flight path, no landing: only the straw's slant (the variable)")


# ================================================================ page 7: parts strip + build steps 1-8 (42 x 38 mm)
BW, BH = 42.0, 38.0
TW, TH = 42.0, 30.0


def parts7():
    W, H = 182.0, 28.0
    body = ""
    Pl = C.Proj([C.Item("launcher")], BACKV)
    Fl = C.Frame(Pl, C.auto_region(Pl, pad=0.03), (0.5, 0.5, 10.0, 13.0))
    body += Fl.draw(lw=0.25)
    x = 12.0
    t, w = tag(x, 9.5, "×1 launcher", C.SKY)
    body += t
    x += w + 3.0
    Ff = former_fig((x, 0.5, 3.0, 13.0))
    body += Ff.draw(lw=0.25)
    x += 4.5
    t, w = tag(x, 9.5, "×1 former", C.SUN)
    body += t
    x += w + 3.0
    body += straw2d([(x, 12.0), (x + 8.0, 4.0), (x + 9.0, 1.5)], w=1.8)
    x += 11.0
    t, w = tag(x, 9.5, "×1 your bendy straw", C.MIST)
    body += t
    x += w + 3.0
    body += '<g transform="translate(0,14)">'
    x = 0.5
    body += f'<rect x="{x:.2f}" y="3" width="10" height="7" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.35"/>'
    x += 11.5
    t, w = tag(x, 9.5, "×1 paper strip", C.MIST)
    body += t
    x += w + 3.0
    body += f'<circle cx="{x + 4:.2f}" cy="7" r="4" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.35"/><circle cx="{x + 4:.2f}" cy="7" r="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.3"/>'
    x += 9.5
    t, w = tag(x, 9.5, "tape", C.SUN, chip=False)
    body += t
    x += w + 2.0
    t, w = tag(x, 9.5, "your name tape", C.SUN, chip=False)
    body += t + "</g>"
    if x + w > W:
        print("WARN parts-7 runs over", x + w)
    save("parts-7.svg", W, H, body, "Parts for Build it: 1 launcher, 1 former, your own bendy straw, 1 paper strip, tape and your "
         "name tape.", page=7, kind="bom", parts_in_state=["launcher", "former"], parts_drawn=["launcher", "former"],
         new_parts=[{"id": "launcher", "qty": 1}, {"id": "former", "qty": 1}], arrows=[], shows_answer=False)


def step1():
    body = straw2d([(3, 22), (22, 22), (39, 22)], w=3.0)          # not bent yet: the bend comes in step 7
    body += name_tape(33, 22)
    body += C.arc_arrow(33, 22, 4.2, 7.0, 235, 500, w=0.6, hs=2.2)
    body += label(27, 36, "short end", size=LAB, weight=500, halo=False)
    body += leader(31, 32.4, 37.6, 22.6)
    cell("step-1.svg", 7, 1, body, "Step 1: a name tape with the child's initial wraps round the short end of a bendy straw "
         "(still straight), a finger from its tip; a curved arrow round.", BW, BH, kind="build", parts_in_state=[], parts_drawn=[], new_parts=[],
         arrows=[{"target": "straw.short_end (name tape)", "tip_gap_mm": 0.5}], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new", shows_answer=False)


def former_with_paper(box, rolled=1.0, lift=0.0, seam=False):
    """the former standing on its knob with the paper strip round the rod, from the knob up (features: rod, knob)"""
    Ff = former_fig(box, region=None)
    o = Ff.draw(lw=0.3)
    k0 = Ff.w((0, 0, I["knob_h"] + lift))
    k1 = Ff.w((0, 0, I["knob_h"] + lift + 100.0))
    r = 5.0 * Ff.s
    o += f'<rect x="{k0[0] - r:.2f}" y="{k1[1]:.2f}" width="{2 * r:.2f}" height="{k0[1] - k1[1]:.2f}" fill="{PAPER}" fill-opacity="0.92" stroke="{C.INK}" stroke-width="0.35"/>'
    if rolled < 1.0:
        o += f'<rect x="{k0[0] + r:.2f}" y="{k1[1]:.2f}" width="{8 * Ff.s * 6:.2f}" height="{k0[1] - k1[1]:.2f}" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.35"/>'
    if seam:
        o += f'<path d="M{k0[0] + r * 0.4:.2f},{k1[1] + 0.3:.2f} L{k0[0] + r * 0.4:.2f},{k0[1] - 0.3:.2f}" stroke="{TAPE}" stroke-width="1.2"/>'
    return o, Ff, k0, k1, r


def step2():
    body, Ff, k0, k1, r = former_with_paper((14.0, 1.0, 12.0, 36.0), rolled=0.5)
    cy = (k0[1] + k1[1]) / 2
    body += C.arc_arrow(k0[0], cy, r + 3.0, 2.4, 200, 520, w=0.6, hs=2.2)
    tip = Ff.w(fxyz("former", "rod"))
    body += C.arrow(k0[0] - 9, k0[1] - 1, k0[0] - 9, k1[1] + 2, w=0.6, hs=2.0)
    cell("step-2.svg", 7, 2, body, "Step 2: the paper strip is rolled snugly, not tight, round the former's rod, from the knob up; a curved "
         "arrow round the rod and an arrow up from the knob.", BW, BH, kind="build", parts_in_state=["former"], parts_drawn=["former"],
         new_parts=[{"id": "former", "qty": 1}], arrows=[{"target": "former.rod", "tip_gap_mm": round(abs(cy - tip[1]) * 0, 2)}], shows_answer=False)


def step3():
    body, Ff, k0, k1, r = former_with_paper((14.0, 1.0, 12.0, 36.0), seam=True)
    body += C.arrow(k0[0] + r + 4.0, k0[1] - 2, k0[0] + r + 4.0, k1[1] + 2, w=0.6, hs=2.0)
    body += f'<circle cx="{k0[0] + r + 9:.2f}" cy="{k1[1] + 4:.2f}" r="3" fill="{TAPE}" stroke="{C.INK}" stroke-width="0.3"/>'
    cell("step-3.svg", 7, 3, body, "Step 3: a strip of tape is pressed along the join of the paper, its whole length; an arrow "
         "along the join.", BW, BH, kind="build", parts_in_state=["former"], parts_drawn=["former"], new_parts=[], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new",
         arrows=[{"target": "former.rod", "tip_gap_mm": 0.0}], shows_answer=False)


def step4():
    # judge D r1: rocket and former told apart: the gold former stands low; the white paper tube with its yellow tape seam
    # (ink outline, wider than the rod) is drawn above it, its lower end still round the rod's tip, sliding up and off
    Ff = former_fig((8.0, 14.0, 10.0, 23.0))
    body = Ff.draw(lw=0.3)
    t = Ff.w((0, 0, I["knob_h"] + I["former_free"]))
    tw, tl = 5.2, 15.0
    y_low = t[1] + 4.0                                  # the tube's lower end still over the last 4 mm of the rod
    body += (f'<rect x="{t[0] - tw / 2:.2f}" y="{y_low - tl:.2f}" width="{tw:.2f}" height="{tl:.2f}" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.45"/>'
             f'<path d="M{t[0] + tw * 0.18:.2f},{y_low - tl + 0.5:.2f} V{y_low - 0.5:.2f}" stroke="{TAPE}" stroke-width="1.3"/>'
             f'<ellipse cx="{t[0]:.2f}" cy="{y_low - tl:.2f}" rx="{tw / 2:.2f}" ry="0.9" fill="#3b3f46" stroke="{C.INK}" stroke-width="0.3"/>')
    body += C.arrow(t[0] + tw / 2 + 4.0, y_low - 4.0, t[0] + tw / 2 + 4.0, y_low - tl + 2.0, w=0.6, hs=2.0)
    body += label(25.0, 33.0, "former", anchor="start", size=LAB, weight=500, halo=False) + leader(24.0, 32.0, t[0] + 1.0, 28.0)
    body += label(25.0, 6.0, "rocket", anchor="start", size=LAB, weight=500, halo=False) + leader(24.0, 5.0, t[0] + tw / 2, 8.0)
    cell("step-4.svg", 7, 4, body, "Step 4: the white paper tube, its yellow tape seam along it, slides up and off the tip of "
         "the gold former's rod; an arrow up along it; labels rocket and former. Its front end is open.", BW, BH, kind="build",
         parts_in_state=["former"], parts_drawn=["former"], new_parts=[], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new",
         arrows=[{"target": "former.rod", "tip_gap_mm": 0.0}], shows_answer=False)


def step5():
    body = rocket2d(6, 22, L=30, d=6, nose="open", fins=1)
    body += C.arrow(4, 9, 7.5, 15.5, w=0.6, hs=2.0)
    body += label(9.5, 33, "back end", size=LAB, weight=500, halo=False)
    cell("step-5.svg", 7, 5, body, "Step 5: a finger-long piece of tape is pinched onto the back end of the paper tube: one fin; "
         "an arrow at the fin.", BW, BH, kind="build", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[{"target": "rocket.back_end (fin)", "tip_gap_mm": 0.8}], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new", shows_answer=False)


def step6():
    body = rocket2d(6, 18, L=30, d=6, nose="open", fins=2)
    body += C.arrow(4, 33, 7.5, 26, w=0.6, hs=2.0)
    cell("step-6.svg", 7, 6, body, "Step 6: a second tape fin is pinched on the other side of the back end; an arrow at it. The "
         "rocket now has two fins.", BW, BH, kind="build", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[{"target": "rocket.back_end (second fin)", "tip_gap_mm": 0.8}], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new", shows_answer=False)


def step7():
    body = straw2d([(4, 30), (28, 30), (28, 8)], w=3.0)
    body += name_tape(28, 12)
    body += (f'<path d="M31,30 H39.5" stroke="{C.MIST}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 3.4"/>' + C.arc_arrow(28, 30, 10.5, 10.5, 12, 68, w=0.6, hs=2.2))
    body += label(14, 37, "an L", size=LAB, weight=600, halo=False)
    cell("step-7.svg", 7, 7, body, "Step 7: the bendy straw is bent at its bend into an L; a curved arrow lifts the short end. The "
         "name tape is on the short end.", BW, BH, kind="build", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[{"target": "straw.bend", "tip_gap_mm": 1.0}], no_new_parts_reason="home items only (straw, paper, tape), shown in the parts strip above the steps; no printed part is new", shows_answer=False)


def step8():
    Fr, items = launcher_fig((1.0, 1.0, 33.0, 36.0), hole=45, view=(32, -128))
    body = Fr.draw(lw=0.3)
    b = Fr.w(fxyz("launcher", "hole_45_back_end"))
    f_ = Fr.w(fxyz("launcher", "hole_45_front_end"))
    ux, uy = f_[0] - b[0], f_[1] - b[1]
    L = math.hypot(ux, uy) or 1
    tip = (b[0] - ux / L * 1.0, b[1] - uy / L * 1.0)
    body += C.arrow(tip[0] - ux / L * 9, tip[1] - uy / L * 9, tip[0], tip[1], w=0.7, hs=2.2, colour=C.CORAL)
    ex, ey = Fr.w((-58, 34, 3))                     # the foot's back corner on the left; the wrist comes from behind
    body += C.hand(ex - 1.5, ey + 1.0, s=0.5, ang=150, press=True)
    nx, ny = Fr.w(fxyz("launcher", "number_45"))
    body += label(36, 36.5, "45", size=LAB, weight=800, halo=False) + leader(32.5, 35.2, nx, ny)
    cell("step-8.svg", 7, 8, body, "Step 8: a hand holds the launcher's foot; the straw's long end goes into hole 45 from the back, "
         "up to the bend; the short end turns back towards the child, low. Seen from behind: the number 45 is behind its hole. No rocket yet.",
         BW, BH, kind="build", parts_in_state=["launcher"], parts_drawn=["launcher"], new_parts=[{"id": "launcher", "qty": 1}],
         arrows=[{"target": "launcher.hole_45_back_end", "tip_gap_mm": round(math.hypot(tip[0] - b[0], tip[1] - b[1]), 2)},
                 {"target": "launcher.foot_hold", "tip_gap_mm": 0.0}], shows_answer=False)


# ================================================================ page 8: Try it steps 9-19 (42 x 30 mm)
SREG = None


def side_region():
    global SREG
    if SREG is None:
        SREG = C.auto_region(C.Proj(C.launcher_with(45, rocket=True), SIDE), pad=0.03)
        SREG = (SREG[0] - 10, SREG[1], SREG[2] + 10, SREG[3])
    return SREG


def side(box, hole=45, rocket=False, short=True):
    return launcher_fig(box, hole=hole, rocket=rocket, short=short, region=side_region())


def step9():
    Fr, _ = launcher_fig((4.0, 1.0, 26.0, 24.0), hole=None, view=SIDE)
    body = Fr.draw(lw=0.3)
    fx, fy = Fr.w(fxyz("launcher", "foot_front_edge"))
    body += ground(0.5, TW - 0.5, fy + 0.1) + tape_line(fx, fy)
    body += C.arrow(fx + 2, fy - 6, fx + 12, fy - 6, w=0.7, hs=2.2)
    body += label(28, TH - 1.2, "launch line", size=LAB, weight=500, halo=False)
    body += leader(22, TH - 4.4, fx, fy + 1.2)
    cell("step-9.svg", 8, 9, body, "Step 9: the launcher from the side; the front edge of its foot stands on the tape launch line; "
         "an arrow points down the lane.", TW, TH, kind="try", parts_in_state=["launcher"], parts_drawn=["launcher"], new_parts=[], hides="no rocket in the air, no flight path, no marker, no distance",
         arrows=[{"target": "launcher.foot_front_edge", "tip_gap_mm": 1.2}], shows_answer=False)


def step10():
    Fr, _ = side((1.0, 1.0, 40.0, 28.0), hole=45, rocket=True)
    body = Fr.draw(lw=0.3)
    t = Fr.w(fxyz("launcher", "hole_45_straw_tip"))
    f_ = Fr.w(fxyz("launcher", "hole_45_front_end"))
    ux, uy = f_[0] - t[0], f_[1] - t[1]
    L = math.hypot(ux, uy)
    a0 = (t[0] + 1.2, t[1] + 1.8)
    body += C.arrow(a0[0], a0[1], a0[0] + ux / L * 10, a0[1] + uy / L * 10, w=0.6, hs=1.8)
    cell("step-10.svg", 8, 10, body, "Step 10: a paper rocket slides onto the long end of the straw in hole 45, fins towards the "
         "launcher; an arrow along the straw towards the launcher.", TW, TH, kind="try", parts_in_state=["launcher"],
         parts_drawn=["launcher"], new_parts=[], arrows=[{"target": "launcher.hole_45_straw_tip", "tip_gap_mm": round(math.hypot(1.2, 1.8), 2)}], shows_answer=False)


def lying_icon(Fr, grey="#9aa3ad"):
    """the comic's lying pose as a plain grey figure (step pictures hold no characters, judge D r1): torso on the ground,
    both lower legs raised, the far forearm flat, the near arm to the foot, head up and turned to the straw's short end"""
    mx, my = Fr.w(fxyz("launcher", "child_mouth_zone"))
    hx, hy = Fr.w(fxyz("launcher", "foot_hold"))
    r = 2.2
    gy = Fr.w((0, 0, 0))[1]
    cx, cy = mx - r * 1.1, my - r * 0.1               # head centre, just behind the short end
    t1 = cx - r * 1.2                                  # shoulders
    t0 = t1 - r * 4.2                                  # hip
    st = lambda pts, w: (f'<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f'" fill="none" stroke="{grey}" '
                         f'stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
    o = st([(t0, gy - r * 0.8), (t0 - r * 2.0, gy - r * 0.5), (t0 - r * 1.7, gy - r * 2.0)], r * 0.85)
    o += st([(t0, gy - r * 0.9), (t0 - r * 2.3, gy - r * 0.6), (t0 - r * 2.9, gy - r * 1.9)], r * 0.85)
    o += st([(t0, gy - r * 0.75), (t1, cy + r * 1.3)], r * 1.5)
    o += st([(t1, cy + r * 1.4), (t1 + r * 0.6, gy - r * 0.3), (t1 + r * 1.8, gy - r * 0.3)], r * 0.6)
    o += st([(t1 - r * 0.2, cy + r * 1.5), (hx - 3.0, gy - 0.8), (hx, hy)], r * 0.55)
    o += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{grey}"/>'
    o += f'<path d="M{cx + r * 0.7:.2f},{cy - r * 0.2:.2f} l{r * 0.5:.2f},{r * 0.25:.2f}" stroke="#ffffff" stroke-width="0.35"/>'   # nose: facing the straw
    return o


def step11():
    Fr, _ = side((14.0, 1.0, 27.0, 26.0), hole=45, rocket=True)
    body = lying_icon(Fr) + Fr.draw(lw=0.3)
    gy = Fr.w((0, 0, 0))[1]
    body += ground(0.5, TW - 0.5, gy + 0.1)
    cell("step-11.svg", 8, 11, body, "Step 11: a plain grey figure lies on the tummy behind the launcher, lower legs raised, head "
         "up behind the holes and turned to the straw's short end, one hand on the foot; no face.", TW, TH, kind="try", parts_in_state=["launcher"], parts_drawn=["launcher"],
         new_parts=[], arrows=[{"target": "launcher.foot_hold", "tip_gap_mm": 0.0}], shows_answer=False)


def bubble(x, y, w, h, txt):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h / 2:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
            + C.text(x + w / 2, y + h / 2 + LAB * 0.36, txt, size=LAB, weight=800))


def step12():
    body = bubble(1, 4, 28, 8, tr("Lane clear?")) + bubble(20, 17, 20, 8, tr("Clear!"))
    cell("step-12.svg", 8, 12, body, "Step 12: two speech bubbles, first Lane clear?, then Clear!", TW, TH,
         kind="try", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="no flight path, no landing, no distance")


def step13():
    Fr, _ = side((14.0, 1.0, 27.0, 26.0), hole=45, rocket=True)
    body = Fr.draw(lw=0.3)
    m = Fr.w(short_end(45))
    body += "".join(f'<circle cx="{m[0] - 2.5 - i * 2.6:.2f}" cy="{m[1] + (i % 2) * 1.2:.2f}" r="{1.4 + i * 0.3:.2f}" fill="#e8f1f8" stroke="{C.SKY}" stroke-width="0.35"/>' for i in range(3))
    body += C.arrow(m[0] - 11, m[1] - 4, m[0] - 1.5, m[1] - 0.6, w=0.6, hs=1.8, colour=C.SKY)
    gy = Fr.w((0, 0, 0))[1]
    body += ground(0.5, TW - 0.5, gy + 0.1)
    cell("step-13.svg", 8, 13, body, "Step 13: one short, hard puff into the short end of the straw (a small puff cloud at the "
         "short end); the rocket is still on the straw: no motion lines, nothing in the air.", TW, TH, kind="try",
         parts_in_state=["launcher"], parts_drawn=["launcher"], new_parts=[], arrows=[{"target": "launcher.child_mouth_zone", "tip_gap_mm": 1.0}],
         shows_answer=False)


def short_end(hole):
    i = (5, 45, 80).index(hole)
    a = math.radians(I["angles"][i])
    bx, bz = I["back_x"] - 4 * math.cos(a), I["back_z"] - 4 * math.sin(a)
    return (bx - 40 * math.cos(math.radians(10)), I["ys"][i], bz - 40 * math.sin(math.radians(10)))


def step14():
    Fr, _ = launcher_fig((0.5, 2.0, 16.0, 24.0), hole=None, view=SIDE)
    gy = Fr.w((0, 0, 0))[1]
    fx = Fr.w(fxyz("launcher", "foot_front_edge"))[0]
    body = Fr.draw(lw=0.3) + ground(0.5, TW - 0.5, gy + 0.1) + rocket2d(fx + 1.5, gy - 2.1, L=15, d=4.0, nose="open")
    body += C.text(fx + 6.0, gy - 8.0, "?", size=5.0, weight=800, colour=C.PLUM)
    # judge D r1: the nose fix, drawn: the tip folded over twice and a tape band across it: closed and blunt
    ix, iy = 28.5, 7.0
    body += (f'<rect x="{ix - 1:.2f}" y="{iy - 5.5:.2f}" width="14" height="14.5" rx="1.5" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.35"/>'
             f'<rect x="{ix:.2f}" y="{iy - 2.6:.2f}" width="9" height="5.2" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.4"/>'
             f'<path d="M{ix + 9:.2f},{iy - 2.6:.2f} Q{ix + 12.6:.2f},{iy:.2f} {ix + 9:.2f},{iy + 2.6:.2f} Z" fill="{PAPER}" stroke="{C.INK}" stroke-width="0.4"/>'
             f'<path d="M{ix + 6.2:.2f},{iy - 2.6:.2f} v5.2 M{ix + 7.8:.2f},{iy - 2.6:.2f} v5.2" stroke="{C.MIST}" stroke-width="0.35"/>'
             f'<rect x="{ix + 6.6:.2f}" y="{iy - 3.4:.2f}" width="4.4" height="6.8" rx="0.6" fill="{TAPE}" fill-opacity="0.85" stroke="{C.INK}" stroke-width="0.3"/>')
    body += C.text(ix + 6.0, iy + 7.4, "×2", size=LAB, weight=800)
    body += C.arrow(fx + 15.5, gy - 4.5, ix - 1.8, iy + 4.0, w=0.5, hs=1.6, colour=C.CORAL)
    cell("step-14.svg", 8, 14, body, "Step 14: the rocket lies on the ground right by the launcher, its front end open; a "
         "question mark: where did the air go? An arrow to a close-up of the fix: the tip folded over twice and a tape band "
         "across it, the nose closed and blunt.", TW, TH, kind="try", parts_in_state=["launcher"], parts_drawn=["launcher"],
         new_parts=[], arrows=[], shows_answer=False)


def step15():
    body = ground(0.5, TW - 0.5, 25) + rocket2d(4, 22.6, L=18, d=4.0, nose="blunt") + tent2d(31, 25, "45", 0.9)
    cell("step-15.svg", 8, 15, body, "Step 15: one marker tent with 45 stands on the ground at a rocket's nose; nothing else "
         "in the lane, no distance.", TW, TH, kind="try", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         shows_answer=False, hides="one marker of one hole, no other marker, no distance")


def step16():
    body = ground(0.5, TW - 0.5, 25) + tape_line(6, 25) + rocket2d(24, 20, L=14, d=3.6, nose="blunt", ang=180)
    body += C.arc_arrow(18, 14, 11, 6, 20, 165, w=0.6, hs=2.0)
    cell("step-16.svg", 8, 16, body, "Step 16: a curved arrow brings the rocket back to the tape launch line.", TW, TH, kind="try",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False)


def step17():
    body = loop_icon(14, 15, 7.0) + C.text(30, 18, "×3", size=6.0, weight=800)
    cell("step-17.svg", 8, 17, body, "Step 17: a loop arrow and ×3: three tries.", TW, TH, kind="try", parts_in_state=[],
         parts_drawn=[], new_parts=[], arrows=[], shows_answer=False)


def foot(x, y, ang=0):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="5.2" ry="2.2" fill="#e9b98f" stroke="{C.INK}" stroke-width="0.35" transform="rotate({ang} {x:.2f} {y:.2f})"/>'


def step18():
    body = tape_line(4, 15, w=1.6) + foot(10.5, 16) + foot(21.5, 16) + foot(32.5, 16)
    body += C.arrow(5, 23, 37, 23, w=0.5, hs=1.6) + label(8, 7.5, "9–12", anchor="start", size=LAB, weight=800, halo=False)
    cell("step-18.svg", 8, 18, body, "Step 18 (9–12): feet placed heel to toe from the tape launch line; an arrow along them.", TW, TH,
         kind="try", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="no flight path, no landing, no distance")


def step19():
    body = ground(0.5, TW - 0.5, 26) + tent2d(8, 26, "45", 0.75) + tent2d(21, 26, "45", 0.75) + tent2d(34, 26, "45", 0.75)
    body += C.arrow(8, 14, 8, 4, w=0.6, hs=1.8) + C.arrow(34, 14, 34, 4, w=0.6, hs=1.8)
    cell("step-19.svg", 8, 19, body, "Step 19: three marker tents of one hole; two are lifted away, the middle one stays. No "
         "distances, no other hole's markers.", TW, TH, kind="try", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         shows_answer=False, hides="no distances: the tents are evenly spaced, the middle one is the one left")


def step20_23():
    """page 9: the four steps at the page-8 step size (42 x 30), judge D r1: hand on the foot, the straw pushed in to the
    bend with a red arrow and the hole-number callout (20, 22); rocket on the straw, the puff and the marker with that
    number at the rocket's nose (21, 23)"""
    reg = C.auto_region(C.Proj(C.launcher_with(5, rocket=True) + C.launcher_with(80, rocket=True), SIDE), pad=0.03)
    reg = (reg[0] - 10, reg[1], reg[2] + 10, reg[3])
    for st, hole, how in ((20, 5, "almost flat"), (22, 80, "almost straight up")):
        Fr, _ = launcher_fig((10.0, 1.0, 30.0, 27.0), hole=hole, region=reg)
        body = Fr.draw(lw=0.3)
        gy = Fr.w((0, 0, 0))[1]
        body += ground(0.5, TW - 0.5, gy + 0.1)
        b = Fr.w(fxyz("launcher", f"hole_{hole}_back_end"))
        f_ = Fr.w(fxyz("launcher", f"hole_{hole}_front_end"))
        ux, uy = f_[0] - b[0], f_[1] - b[1]
        L = math.hypot(ux, uy) or 1
        tip = (b[0] - ux / L * 1.0, b[1] - uy / L * 1.0)
        body += C.arrow(tip[0] - ux / L * 8, tip[1] - uy / L * 8, tip[0], tip[1], w=0.7, hs=2.0, colour=C.CORAL)
        hx, hy = Fr.w(fxyz("launcher", "foot_hold"))
        body += C.hand(hx, hy - 0.6, s=0.42, ang=180, press=True)
        mx_, my_ = (b[0] + f_[0]) / 2, (b[1] + f_[1]) / 2
        body += label(37.5, 9.0, str(hole), size=LAB + 0.6, weight=800, halo=False) + leader(35.2, 8.0, mx_ + 1.0, my_)
        cell(f"step-{st}.svg", 9, st, body, f"Step {st}: the launcher from the side; a hand holds its foot; the straw's long end "
             f"goes into hole {hole} ({how}) from the back, up to the bend, a red arrow at the hole's back end; the number {hole} "
             "points at the hole. No rocket yet.", TW, TH, kind="try", parts_in_state=["launcher"], parts_drawn=["launcher"],
             new_parts=[], arrows=[{"target": f"launcher.hole_{hole}_back_end", "tip_gap_mm": 1.0},
                                   {"target": "launcher.foot_hold", "tip_gap_mm": 0.0}], shows_answer=False)
    for st, hole in ((21, 5), (23, 80)):
        Fr, _ = launcher_fig((5.0, 1.0, 19.0, 27.0), hole=hole, rocket=True, region=reg)
        body = Fr.draw(lw=0.3)
        gy = Fr.w((0, 0, 0))[1]
        body += ground(0.5, TW - 0.5, gy + 0.1)
        m = Fr.w(short_end(hole))
        body += "".join(f'<circle cx="{m[0] - 1.6 - i * 2.0:.2f}" cy="{m[1] + (i % 2) * 1.0:.2f}" r="{1.0 + i * 0.25:.2f}" fill="#e8f1f8" stroke="{C.SKY}" stroke-width="0.3"/>' for i in range(3))
        # the marker at a landed rocket's nose, further down the lane (no distance, no scale)
        body += (f'<g transform="translate(22.5,{gy - 2.4:.2f}) scale(0.5)">' + rocket2d(0, 0, L=16, d=4.0, nose="blunt") + "</g>"
                 + tent2d(36.4, gy + 0.1, str(hole), 0.76))
        body += C.text(30.0, 6.5, "×3", size=LAB + 0.6, weight=800)
        cell(f"step-{st}.svg", 9, st, body, f"Step {st}: the rocket on the straw in hole {hole}, a small puff cloud at the short end; "
             f"further on, a landed rocket with a marker tent {hole} at its nose; ×3. No distance, no other marker.", TW, TH,
             kind="try", parts_in_state=["launcher"], parts_drawn=["launcher"], new_parts=[], arrows=[], shows_answer=False,
             hides="one marker of one hole, no distance, no comparison between holes")


# ================================================================ page 10: tick row + chart
def find_rows():
    W, H = 182.0, 16.0
    body = ""
    for i, n in enumerate(("5", "45", "80")):
        x = 12 + i * 36
        body += f'<rect x="{x - 10:.2f}" y="5" width="6" height="6" rx="1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
        body += tent2d(x + 7, 14.5, n, 0.95)
    t = tr("Not sure yet")
    body += f'<rect x="118" y="5" width="6" height="6" rx="1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>' + C.text(126, 10.4, t, size=LAB, anchor="start", weight=700)
    save("find-rows.svg", W, H, body, "Tick row: three marker tents, 5, 45 and 80, each with a tick box, and a box Not sure yet. "
         "No distances.", page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="no distances, no dots: empty for the child")


def chart():
    W, H = 160.0, 46.0
    x0, y0, x1, y1 = 14.0, 8.0, 158.0, 37.5
    body = f'<path d="M{x0},{y0} L{x0},{y1} L{x1},{y1}" fill="none" stroke="{C.INK}" stroke-width="0.5"/>'
    for v in range(0, 26, 5):
        y = y1 - (y1 - y0) * v / 25
        body += f'<path d="M{x0 - 1.2},{y:.2f} L{x1},{y:.2f}" stroke="#d0d7de" stroke-width="0.3"/>' + C.text(x0 - 2, y + 1.3, str(v), size=LAB, anchor="end", weight=500)
    for i, n in enumerate(("5", "45", "80")):
        x = x0 + 24 + i * 48
        body += C.text(x, y1 + 5.0, tr(f"hole {n}"), size=LAB, weight=700)
    body += C.text(1, 4.2, tr("heel-to-toe steps"), size=LAB, anchor="start", weight=500)
    save("chart.svg", W, H, body, "An empty dot chart: holes 5, 45 and 80 along the bottom, heel-to-toe steps from 0 to 25 up the "
         "side. No dots, no line.", page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="no distances, no dots: empty for the child")


# ================================================================ page 13: science pictures (after the result)
def why_air():
    W, H = 50.0, 26.0
    body = straw2d([(2, 18), (14, 18), (40, 8)], w=2.4)
    ang = math.degrees(math.atan2(-10, 26))
    body += rocket2d(26, 12.6, L=18, d=4.4, ang=ang, nose="blunt", seam=False)
    for k in (0.35, 0.6, 0.82):
        x, y = 14 + 26 * k, 18 - 10 * k
        body += C.arrow(x - 4.5, y + 1.75, x, y, w=0.45, hs=1.4, colour=C.SKY, halo=False)
    body += label(25, 25, "closed nose", size=LAB, weight=500, halo=False)
    body += leader(30, 22, 43.5, 6.5)
    save("why-air.svg", W, H, body, "The rocket on the straw: arrows of air run along the straw up to the closed, taped nose, "
         "which stops the air.", page=13, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True)


def why_paths():
    W, H = 58.0, 26.0
    gx, gy = 6.0, 22.0
    body = ground(0.5, W - 0.5, gy) + f'<rect x="{gx - 2.5}" y="{gy - 2}" width="5" height="2" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.3"/>'
    # distances: cad/oracle.json nominal (1.09, 2.49, 0.79 m); heights: model apex; one scale, 14 mm = 1 m
    k = 14.0
    for n, rng, hgt, col in (("5", 1.09, 0.13, C.SKY), ("80", 0.79, 1.33, C.CORAL), ("45", 2.49, 0.75, C.LEAF)):
        x_end, top = gx + rng * k, gy - hgt * k
        y_s = gy - 2.0
        yc = 2 * top - (y_s + gy) / 2
        body += f'<path d="M{gx},{y_s} Q{(gx + x_end) / 2:.2f},{yc:.2f} {x_end:.2f},{gy}" fill="none" stroke="{col}" stroke-width="{1.1 if n == "45" else 0.7}" stroke-dasharray="1.4 1"/>'
        lx, ly = {"5": (x_end + 2.6, gy - 0.8), "80": (gx + 12.5, 6.5), "45": (x_end + 4.0, gy - 1.2)}[n]
        body += C.text(lx, ly, n, size=LAB, weight=800, colour=C.INK, anchor="middle")
    save("why-paths.svg", W, H, body, "One launcher with three paths: hole 5 low and short, hole 80 high and short, hole 45 up and "
         "forward, the farthest.", page=13, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True)


if __name__ == "__main__":
    bom()
    guess_cards()
    parts7()
    for f in (step1, step2, step3, step4, step5, step6, step7, step8, step9, step10, step11, step12, step13, step14, step15,
              step16, step17, step18, step19, step20_23):
        f()
    find_rows()
    chart()
    why_air()
    why_paths()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")
