#!/usr/bin/env python3
"""PL-2 technical figures (stage 3, s3-r9-PL-2): the parts tray (page 2), the three clock-face guess cards (page 6) and
their strip (page 8), build steps 1-6 (page 7), dot steps 7-10 (page 8), steps 11-13 (page 9), the contrast picture
(page 11, the reveal page) and the science diagram (page 13). Writes figures.json.

Every printed part is the CAD solid of experiments/PL-2/cad/pl_2.py in its use pose (cadfig.py: pl_2.posed()); the stick
is the posed skewer cylinder of the CAD (a bought wooden skewer). A part that moves is the same projection shifted along
z (orthographic: a z shift is a fixed 2D offset). The paper, the tape, the pencil line, the dots and the shadows are
drawn in the same projection on the paper plane z = 0: the sunny long edge is -y (towards the viewer), the stand 2 cm in
from its middle, so shadows fall away from the viewer (+y). Cells are drawn at print size (1 unit = 1 mm), labels
3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at the wrist.

Answer discipline (contract answer.instruction_pages_may_show): before page 11 a figure shows at most one round shadow
(step 7) and one dot at a time; never the full row of dots, never a ringed shortest dot, never a clock beside a short
shadow. Steps 11-13 cover the dot row with a question-mark card (named in the alt text and figures.json 'hides').

Localization: every label goes through tr() (L10N_LABELS hook of tools/l10n.py); one label is one whole phrase.

Run: .venv/bin/python content/PL-2/illustrations/make_figs.py
"""
import json
import math
import os
import sys

from shapely.geometry import Polygon as SPoly

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
VIEW = (34, -18)          # every sun-clock figure: from the sunny side (-y), a little above and from the left (rule 9)
PAPERC = "#ffffff"
TAPEC = "#f6edc8"
QC = "#fff1c2"
SHADOW = "#8d949c"
PARTS = {p["id"]: p for p in json.load(open(os.path.join(C.CAD, "parts.json")))["parts"]}
SW, SH = 56.0, 38.0       # page 7 cells
SH9 = 62.0                # page 9 cells (taller: the page has room)
TW, TH = 42.0, 32.0       # page 8 cells
Y0 = -(I["FOOT_D"] / 2 + 20.0)    # the sunny edge of the sheet: the foot's edge 2 cm in from it
PAPER = (-148.5, Y0, 148.5, Y0 + 210.0)   # A4, long edge towards the sun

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


def tag(x, y, s, anchor="start", col=C.MIST):
    """a new-part tag: ×N and the page-2 name, in a box sized from the (translated) label"""
    t = tr(s)
    w = lab_w(t) + 2.4
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.5"/>'
            + C.text(x0 + 1.2, y, t, size=LAB, anchor="start", weight=700))


def save(name, w, h, body, alt, **man):
    body = f'<defs><clipPath id="cell-{name[:-4]}"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}"/></clipPath></defs><g clip-path="url(#cell-{name[:-4]})">{body}</g>'
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None, extra=""):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}{extra}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


# ---------------------------------------------------------------- the sun clock (CAD), one projection per set of parts
_P = {}


def proj(skewer=True, cap=True, strip=False, strip_rot=0.0, view=VIEW):
    key = (skewer, cap, strip, strip_rot, view)
    if key not in _P:
        _P[key] = C.Proj(C.items(skewer=skewer, cap=cap, strip=strip, strip_rot=strip_rot), view)
    return _P[key]


def fr(box, region_pts, skewer=True, cap=True, strip=False, strip_rot=0.0, pad=0.04):
    """a frame whose region holds the given world points (the paper corners, the lifted parts ...)"""
    P = proj(skewer, cap, strip, strip_rot)
    xs, ys = zip(*[P.p(q) for q in region_pts])
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    dx, dy = (x1 - x0) * pad, (y1 - y0) * pad
    return C.Frame(P, (x0 - dx, y0 - dy, x1 + dx, y1 + dy), box)


def off(Fr, dz):
    a, b = Fr.w((0, 0, 0)), Fr.w((0, 0, dz))
    return b[0] - a[0], b[1] - a[1]


def draw(Fr, names, dz=0.0, lw=0.25):
    g = Fr.paint(names, lw)
    if dz:
        ox, oy = off(Fr, dz)
        g = f'<g transform="translate({ox:.2f},{oy:.2f})">{g}</g>'
    return g


def ground(Fr, pts, **kw):
    return poly([Fr.w((x, y, 0.0)) for x, y in pts], **kw)


def paper(Fr, tape=True):
    x0, y0, x1, y1 = PAPER
    o = ground(Fr, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col=C.INK, w=0.3, fill=PAPERC, close=True)
    if tape:
        for cx, cy in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
            sx, sy = (1 if cx < 0 else -1), (1 if cy < 0 else -1)
            pts = [(cx - sx * 6, cy + sy * 12), (cx + sx * 12, cy - sy * 6), (cx + sx * 20, cy + sy * 2), (cx + sx * 2, cy + sy * 20)]
            o += ground(Fr, pts, col=C.INK, w=0.2, fill=TAPEC, close=True)
    return o


def foot_line(Fr, r=None, w=0.35):
    """the pencil line round the stand's foot"""
    r = r or I["FOOT_D"] / 2 + 0.8
    return ground(Fr, [(r * math.cos(a / 36 * math.pi), r * math.sin(a / 36 * math.pi)) for a in range(73)], col="#5a5f66", w=w)


def foot_tapes(Fr):
    """two short pieces of tape across the foot's edge on the sunny side (features.json 'stand foot edge, tape here')"""
    o = ""
    for nm in ("foot edge, tape here (sunny side)", "foot edge, tape here (sunny side, second piece)"):
        p = C.feat("stand", nm)
        a = math.atan2(p[1], p[0])
        ux, uy = math.cos(a), math.sin(a)
        vx, vy = -uy, ux
        L0, L1, hw = I["FOOT_D"] / 2 - 8, I["FOOT_D"] / 2 + 12, 5.5
        pts = [(ux * L0 + vx * hw, uy * L0 + vy * hw), (ux * L1 + vx * hw, uy * L1 + vy * hw),
               (ux * L1 - vx * hw, uy * L1 - vy * hw), (ux * L0 - vx * hw, uy * L0 - vy * hw)]
        z = lambda q: (q[0], q[1], I["FOOT_T"] + 0.1 if math.hypot(*q) < I["FOOT_D"] / 2 else 0.05)
        o += poly([Fr.w(z(q)) for q in pts], C.INK, 0.2, fill=TAPEC, close=True, extra=' fill-opacity="0.92"')
    return o


def shadow(Fr, sx, sy):
    """the stick's shadow from its foot to the round shadow of the cap (a horizontal disc casts a circle of its own size)"""
    r = I["CAP_D"] / 2
    L = math.hypot(sx, sy)
    ux, uy = sx / L, sy / L
    w = 1.75
    o = ground(Fr, [(-uy * w, ux * w), (sx - uy * w, sy + ux * w), (sx + uy * w, sy - ux * w), (uy * w, -ux * w)],
               col=SHADOW, w=0.1, fill=SHADOW, close=True, extra=' fill-opacity="0.75"')
    o += ground(Fr, [(sx + r * math.cos(a / 24 * math.pi), sy + r * math.sin(a / 24 * math.pi)) for a in range(49)],
                col=SHADOW, w=0.1, fill=SHADOW, close=True, extra=' fill-opacity="0.75"')
    return o


def dot(Fr, x, y, r=0.75):
    cx, cy = Fr.w((x, y, 0))
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{C.INK}"/>'


def pencil(x, y, s=1.0, ang=35):
    """a pencil, its point at (x, y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="3.4" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M3.4,-1.2 L0,0 L3.4,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M0,0 L1.1,-0.4 L1.1,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="19.4" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def qcard(x, y, w, h):
    sz = max(LAB, min(w, h) * 0.55)
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.18:.2f}" fill="{QC}" '
            f'stroke="{C.INK}" stroke-width="0.45"/>' + C.text(x + w / 2, y + h / 2 + sz * 0.36, "?", size=sz, weight=800))


def sun_edge(Fr, lab=True):
    """the sunny edge: a small sun drawn beside the sheet's near edge (never looked at: it marks a side of the sheet)"""
    x, y = Fr.w((PAPER[0] + 30, PAPER[1] - 10, 0))
    o = "".join(f'<path d="M{x + 2.2 * math.cos(a):.2f},{y + 2.2 * math.sin(a):.2f} L{x + 3.4 * math.cos(a):.2f},{y + 3.4 * math.sin(a):.2f}" stroke="{C.SUN}" stroke-width="0.5" stroke-linecap="round"/>'
                for a in [k * math.pi / 4 for k in range(8)])
    o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.6" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.25"/>'
    if lab:
        o += label(x + 4.5, y + 1.4, "sunny edge", anchor="start")
    return o


# the whole sheet and the stand close-up: the world points each region must hold
SHEET = [(PAPER[0], PAPER[1], 0), (PAPER[2], PAPER[1], 0), (PAPER[2], PAPER[3], 0), (PAPER[0], PAPER[3], 0), (0, 0, I["H"] + 2)]
CLOSE = [(-60, Y0 - 4, 0), (60, Y0 - 4, 0), (-60, 60, 0), (60, 60, 0)]


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 30.0
    body = ""

    def cell(mesh, box, view):
        P = C.Proj([C.Item(mesh.split(":")[0], mesh=mesh)], view)
        Fr = C.Frame(P, C.auto_region(P, pad=0.03), box)
        return Fr.paint(None, 0.25)

    body += cell("stand", (4.0, 1.0, 44.0, 20.0), (35, -20))
    body += tag(26.0, H - 1.2, f"×{PARTS['stand']['qty']} stand", anchor="middle")
    body += cell("cap_print", (58.0, 4.0, 30.0, 16.0), (40, -20))
    body += tag(73.0, H - 1.2, f"×{PARTS['cap']['qty']} cap", anchor="middle")
    body += cell("strip_flat", (100.0, 1.0, 80.0, 20.0), (60, -8))
    body += tag(140.0, H - 1.2, f"×{PARTS['scale_strip']['qty']} scale strip", anchor="middle")
    save("bom.svg", W, H, body, "What you need, the printed parts: the stand, a round foot with a short tube in the middle and a hole "
         "on top (×1); the cap, a round disc with a short tube under it (×1, shown as printed); the scale strip, a flat strip with "
         "a round notch at one end, ticks and numbers (×1).",
         page=2, kind="bom", parts_in_state=["stand", "cap", "scale_strip"], parts_drawn=["stand", "cap", "scale_strip"],
         new_parts=[{"id": k, "qty": PARTS[k]["qty"]} for k in ("stand", "cap", "scale_strip")],
         arrows=[], shows_answer=False, hides="no skewer, no shadow, no dot")


# ================================================================ page 6 / 8: guess cards (clock faces)
HOUR = {"a": 12, "b": 1, "c": 2}
WORD = {"a": "12 o'clock", "b": "1 o'clock", "c": "2 o'clock"}


def card_art(x, y, kind, s=1.0):
    """a clock face; the short hand points to 12, 1 or 2 (the long hand always up): three different shapes"""
    r = 9.0 * s
    o = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="{0.6 * s:.2f}"/>'
    for k in range(12):
        a = math.radians(k * 30 - 90)
        L = 1.8 if k % 3 == 0 else 1.0
        o += f'<path d="M{x + (r - L * s) * math.cos(a):.2f},{y + (r - L * s) * math.sin(a):.2f} L{x + (r - 0.3 * s) * math.cos(a):.2f},{y + (r - 0.3 * s) * math.sin(a):.2f}" stroke="{C.INK}" stroke-width="{0.45 * s:.2f}"/>'
    a = math.radians(HOUR[kind] * 30 - 90)
    o += f'<path d="M{x:.2f},{y:.2f} L{x:.2f},{y - r * 0.78:.2f}" stroke="{C.SKY}" stroke-width="{0.7 * s:.2f}" stroke-linecap="round"/>'
    o += f'<path d="M{x:.2f},{y:.2f} L{x + r * 0.5 * math.cos(a):.2f},{y + r * 0.5 * math.sin(a):.2f}" stroke="{C.CORAL}" stroke-width="{1.3 * s:.2f}" stroke-linecap="round"/>'
    o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{0.9 * s:.2f}" fill="{C.INK}"/>'
    return o


def guess_cards():
    for k in "abc":
        W, H = 40.0, 30.0
        body = card_art(W / 2, 12.0, k, 1.15) + C.text(W / 2, H - 1.5, tr(WORD[k]), size=LAB, weight=800)
        save(f"card-clock-{k}.svg", W, H, body, f"Guess card {k.upper()}: a clock face, the long hand up and the short hand on "
             f"{HOUR[k]}: {WORD[k]}.", page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
             hides="a guess option only: no shadow, no dot")
    W, H = 182.0, 21.0
    body = ""
    for i, k in enumerate("abc"):
        x = 30 + i * 61
        body += (f'<rect x="{x - 26:.2f}" y="0.6" width="52" height="{H - 1.2:.2f}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.4"/>'
                 + card_art(x - 14, H / 2, k, 0.95) + C.text(x + 11, H / 2 + 1.4, "☐ " + tr(WORD[k]), size=LAB, weight=800))
    save("cards.svg", W, H, body, "The three guess cards again, in a row, each with a tick box: a clock face with the short hand on "
         "12 (12 o'clock), on 1 (1 o'clock) and on 2 (2 o'clock).", page=8, kind="guess", parts_in_state=[], parts_drawn=[],
         arrows=[], shows_answer=False, hides="guess options only: no shadow, no dot")


# ================================================================ page 7: build steps 1-6
def step1():
    Fr = fr((0, 0, SW, SH), SHEET[:4] + [(PAPER[0], PAPER[1] - 22, 0)], skewer=False, cap=False)
    body = paper(Fr) + sun_edge(Fr)
    arrows = []
    for cx, cy in ((PAPER[0], PAPER[3]), (PAPER[2], PAPER[3]), (PAPER[2], PAPER[1])):
        sx, sy = (1 if cx < 0 else -1), (1 if cy < 0 else -1)
        tgt = (cx + sx * 7, cy + sy * 7, 0)
        tip = Fr.w(tgt)
        src = (tip[0] - sx * 0 + (-4 if sx > 0 else 4), tip[1] + (6 if sy < 0 else -6))
        body += C.arrow(*src, *tip, w=0.55, hs=1.6, colour=C.CORAL)
        arrows.append({"target": "paper corner tape", "tip_gap_mm": tipgap(Fr, tip, tgt)})
    body += tag(1.0, 4.6, "4 × tape")
    save("step-1.svg", SW, SH, body, "Step 1: a sheet of paper lying flat, one long edge marked sunny edge, a short piece of tape "
         "across each of its four corners; red arrows point at the tapes.",
         page=7, kind="build", step="1", parts_in_state=[], parts_drawn=[], new_parts=[], no_new_parts_reason="household items only: paper and 4 pieces of tape",
         arrows=arrows, shows_answer=False, hides="no stand yet")


def step2():
    dz = 34.0
    Fr = fr((0, 0, SW, SH), CLOSE + [(0, 0, I["STAND_H"] + dz + 2)], skewer=False, cap=False)
    body = paper(Fr, tape=False) + sun_edge(Fr, lab=False) + draw(Fr, ["stand"], dz=dz)
    ghost = foot_line(Fr, w=0.3).replace('stroke="#5a5f66"', f'stroke="{C.SKY}" stroke-dasharray="1 0.8"')
    body = paper(Fr, tape=False) + sun_edge(Fr, lab=False) + ghost + draw(Fr, ["stand"], dz=dz)
    tgt = (I["FOOT_D"] / 2 + 1.0, 0, 0)
    tip = Fr.w(tgt)
    src = Fr.w((tgt[0], 0, dz - 4))
    body += C.arrow(*src, *tip, w=0.6, hs=1.8, colour=C.CORAL)
    p0, p1 = Fr.w((0, Y0, 0)), Fr.w((0, -I["FOOT_D"] / 2 - 0.8, 0))
    body += poly([p0, p1], C.SKY, 0.5) + "".join(poly([(q[0] - 1.2, q[1]), (q[0] + 1.2, q[1])], C.SKY, 0.5) for q in (p0, p1))
    body += label(p0[0] - 7.0, (p0[1] + p1[1]) / 2 + 3.0, "2 cm", anchor="end")
    body += tag(1.0, 4.6, f"×{PARTS['stand']['qty']} stand")
    save("step-2.svg", SW, SH, body, "Step 2: the stand, round foot down and hole up, coming down onto the paper (red arrow) in the "
         "middle of the sunny long edge; a blue dashed circle shows where it lands, 2 cm in from the edge.",
         page=7, kind="build", step="2", parts_in_state=["stand"], parts_drawn=["stand"], new_parts=[{"id": "stand", "qty": 1}],
         arrows=[{"target": "stand foot edge on the paper (blue dashed circle)", "tip_gap_mm": tipgap(Fr, tip, (I["FOOT_D"] / 2, 0, 0))}],
         shows_answer=False, hides="no stick, no shadow")


def step3():
    Fr = fr((0, 0, SW, SH), CLOSE + [(0, 0, I["STAND_H"] + 2)], skewer=False, cap=False)
    body = paper(Fr, tape=False) + foot_line(Fr) + draw(Fr, ["stand"])
    a0 = -60
    r = I["FOOT_D"] / 2 + 0.8
    pt = (r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0)), 0)
    tip = Fr.w(pt)
    body += pencil(*tip, s=0.9, ang=-35)
    # a curved arrow along the line, ahead of the pencil
    arc = [Fr.w(((r + 9) * math.cos(math.radians(a)), (r + 9) * math.sin(math.radians(a)), 0)) for a in range(-110, -15, 5)]
    body += poly(arc[:-1], C.CORAL, 0.6) + C.arrow(*arc[-2], *arc[-1], w=0.6, hs=1.8, colour=C.CORAL, halo=False)
    tgt = (r * math.cos(math.radians(-20)), r * math.sin(math.radians(-20)), 0)
    body += tag(1.0, 4.6, "pencil")
    save("step-3.svg", SW, SH, body, "Step 3: the stand on the paper; a pencil draws a line round the stand's foot (grey line), a red "
         "curved arrow shows the way round.",
         page=7, kind="build", step="3", parts_in_state=["stand"], parts_drawn=["stand"], new_parts=[],
         no_new_parts_reason="no part: a pencil line round the foot",
         arrows=[{"target": "stand foot edge (pencil line)", "tip_gap_mm": tipgap(Fr, arc[-1], ((r + 9) * math.cos(math.radians(-15)), (r + 9) * math.sin(math.radians(-15)), 0))}],
         shows_answer=False, hides="no stick, no shadow")


def step4():
    Fr = fr((0, 0, SW, SH), CLOSE + [(0, 0, I["STAND_H"] + 2)], skewer=False, cap=False)
    body = paper(Fr, tape=False) + foot_line(Fr) + draw(Fr, ["stand"]) + foot_tapes(Fr)
    arrows = []
    for nm in ("foot edge, tape here (sunny side)", "foot edge, tape here (sunny side, second piece)"):
        p = C.feat("stand", nm)
        q = (p[0] * (I["FOOT_D"] / 2 + 4) / math.hypot(p[0], p[1]), p[1] * (I["FOOT_D"] / 2 + 4) / math.hypot(p[0], p[1]), 0)
        tip = Fr.w(q)
        src = (tip[0] + (7 if p[0] > 1 else -2), tip[1] + 7)
        body += C.arrow(*src, *tip, w=0.6, hs=1.8, colour=C.CORAL)
        arrows.append({"target": "stand." + nm, "tip_gap_mm": tipgap(Fr, tip, (p[0], p[1], 0))})
    body += tag(1.0, 4.6, "2 × tape")
    save("step-4.svg", SW, SH, body, "Step 4: two short pieces of tape go across the edge of the stand's foot on the sunny side, "
         "from the foot onto the paper; red arrows point at them.",
         page=7, kind="build", step="4", parts_in_state=["stand"], parts_drawn=["stand"], new_parts=[],
         no_new_parts_reason="household items only: 2 pieces of tape", arrows=arrows, shows_answer=False, hides="no stick, no shadow")


def step5():
    dz = 40.0
    Fr = fr((0, 0, SW, SH), CLOSE[:2] + [(-60, 30, 0), (60, 30, 0), (0, 0, I["SKEWER_TOP"] + dz + 8)], cap=False)
    body = paper(Fr, tape=False) + foot_line(Fr) + draw(Fr, ["stand"]) + foot_tapes(Fr) + draw(Fr, ["skewer"], dz=dz)
    top = C.feat("stand", "socket collet top (push the skewer in here)")
    tip = Fr.w(top + [6, 0, 1.0])
    src = Fr.w(top + [6, 0, dz])
    body += C.arrow(*src, *tip, w=0.6, hs=1.8, colour=C.CORAL)
    hx, hy = Fr.w((I["FOOT_D"] / 2 - 4, -8, I["FOOT_T"]))
    body += C.hand(hx + 2.0, hy, s=0.42, ang=15, press=True)
    body += tag(1.0, 4.6, "×1 stick (skewer)")
    save("step-5.svg", SW, SH, body, "Step 5: the stick (the cut skewer), cut end down, above the stand's hole, with a red arrow down "
         "into the hole; a grown-up's hand, cut at the wrist, holds the stand's foot flat.",
         page=7, kind="build", step="5", parts_in_state=["stand"], parts_drawn=["stand"], new_parts=[{"id": "skewer", "qty": 1}],
         arrows=[{"target": "stand.socket collet top", "tip_gap_mm": tipgap(Fr, tip, top)}],
         shows_answer=False, hides="no cap yet, no shadow")


def step6():
    dz = 30.0
    Fr = fr((0, 0, SW, SH), CLOSE[:2] + [(-60, 30, 0), (60, 30, 0), (0, 0, I["H"] + dz + 6)])
    body = paper(Fr, tape=False) + foot_line(Fr) + draw(Fr, ["stand", "skewer"]) + foot_tapes(Fr)
    ox, oy = off(Fr, dz)
    capg = Fr.paint(["cap"], 0.25)
    body += f'<g transform="translate({ox:.2f},{oy:.2f})">{capg}</g>'
    top = (0, 0, I["SKEWER_TOP"])
    tip = Fr.w((7, 0, I["SKEWER_TOP"] + 1))
    src = Fr.w((7, 0, I["SKEWER_TOP"] + dz - 6))
    body += C.arrow(*src, *tip, w=0.6, hs=1.8, colour=C.CORAL)
    body += tag(1.0, 4.6, f"×{PARTS['cap']['qty']} cap")
    save("step-6.svg", SW, SH, body, "Step 6: the cap, open end down, above the top of the stick, with a red arrow down onto it; "
         "the stick stands in the taped stand.",
         page=7, kind="build", step="6", parts_in_state=["stand", "cap"], parts_drawn=["stand", "cap"], new_parts=[{"id": "cap", "qty": 1}],
         arrows=[{"target": "skewer top (cap collet)", "tip_gap_mm": tipgap(Fr, tip, top)}], shows_answer=False, hides="no shadow")


# ================================================================ page 8: steps 7-10 (one round shadow, one dot)
S7 = (-58.0, 112.0)        # the one shadow shown: a late-morning shadow, falling away from the sunny edge


def sheet_frame(box, strip=False, strip_rot=0.0, skewer=True, cap=True, extra=(), xr=88.5):
    pts = [(-xr, PAPER[1], 0), (xr, PAPER[1], 0), (-xr, PAPER[3], 0), (xr, PAPER[3], 0)]
    if skewer:
        pts.append((0, 0, I["H"] + 3))
    return fr(box, pts + list(extra), skewer=skewer, cap=cap, strip=strip, strip_rot=strip_rot, pad=0.02)


def clock_sclock(Fr, strip=False):
    o = paper(Fr, tape=False) + foot_line(Fr) + draw(Fr, ["stand"]) + foot_tapes(Fr)
    if strip:
        o += draw(Fr, ["strip"])
    return o


def step7():
    Fr = sheet_frame((0, 0, TW, TH))
    body = paper(Fr, tape=False) + foot_line(Fr) + shadow(Fr, *S7) + draw(Fr, ["stand"]) + foot_tapes(Fr) + draw(Fr, ["skewer", "cap"]) + dot(Fr, *S7)
    tip = Fr.w((S7[0], S7[1], 0))
    body += pencil(tip[0] + 0.3, tip[1] - 0.3, s=0.7, ang=-60)
    body += label(1.0, 4.6, "11:00", anchor="start")
    save("step-7.svg", TW, TH, body, "Step 7, at 11:00: the sun clock on its taped sheet; the stick's shadow and the cap's round "
         "shadow lie on the paper, away from the sunny edge; a pencil makes one dot in the middle of the round shadow.",
         page=8, kind="try", step="7", parts_in_state=["stand", "cap"], parts_drawn=["stand", "cap"], arrows=[], shows_answer=False,
         hides="one shadow and one dot only; no other times, no row of dots")


def step8():
    Fr = sheet_frame((0, 0, TW, TH))
    body = clock_sclock(Fr) + draw(Fr, ["skewer", "cap"]) + dot(Fr, *S7)
    tip = Fr.w((S7[0], S7[1], 0))
    body += C.text(tip[0] + 1.6, tip[1] + 4.2, "11:00", size=LAB, anchor="start", weight=600, colour="#3b4046")
    body += pencil(tip[0] + 12.0, tip[1] + 4.6, s=0.7, ang=-60)
    save("step-8.svg", TW, TH, body, "Step 8: the one dot on the paper, with the time 11:00 written beside it in pencil.",
         page=8, kind="try", step="8", parts_in_state=["stand", "cap"], parts_drawn=["stand", "cap"], arrows=[], shows_answer=False,
         hides="one dot only; no shadow, no other dots")


def step9():
    rot = math.degrees(math.atan2(S7[1], S7[0]))
    Fr = sheet_frame((0, 0, TW, TH), strip=True, strip_rot=rot - 90)
    body = clock_sclock(Fr, strip=False) + draw(Fr, ["strip"]) + draw(Fr, ["skewer", "cap"])
    tip = Fr.w((S7[0], S7[1], I["FOOT_T"] + I["STRIP_T"]))
    body += f'<circle cx="{tip[0]:.2f}" cy="{tip[1]:.2f}" r="2.4" fill="none" stroke="{C.CORAL}" stroke-width="0.5"/>'
    # look straight down: an eye above the dot and an arrow down to it
    ex, ey = tip[0] + 9, 4.0
    body += (f'<path d="M{ex - 3:.2f},{ey:.2f} Q{ex:.2f},{ey - 2.6:.2f} {ex + 3:.2f},{ey:.2f} Q{ex:.2f},{ey + 2.6:.2f} {ex - 3:.2f},{ey:.2f} Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
             f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="1.0" fill="{C.INK}"/>')
    body += C.arrow(ex, ey + 2.4, tip[0] + 1.5, tip[1] - 2.6, w=0.5, hs=1.5, colour=C.SKY)
    save("step-9.svg", TW, TH, body, "Step 9 (9-12): the scale strip lies on the paper, its notch round the stand's middle and its "
         "edge across the one dot (a red ring); an eye above with a blue arrow straight down to the dot.",
         page=8, kind="try", step="9", parts_in_state=["stand", "cap", "scale_strip"], parts_drawn=["stand", "cap", "scale_strip"],
         arrows=[{"target": "dot under the scale strip", "tip_gap_mm": round(math.hypot(1.5, 2.6), 2)}], shows_answer=False,
         hides="one dot only, its number not readable; no shadow, no other dots")


def step10():
    Fr = sheet_frame((0, 0, TW * 0.55, TH))
    body = clock_sclock(Fr) + draw(Fr, ["skewer", "cap"]) + dot(Fr, *S7)
    # the shade: a grey patch with an awning edge, and a clock face with +30 min
    x0 = TW * 0.58
    body += (f'<rect x="{x0:.2f}" y="9" width="{TW - x0 - 0.6:.2f}" height="{TH - 10:.2f}" rx="1.5" fill="#d7dce1"/>'
             f'<path d="M{x0 - 1:.2f},9 L{TW - 0.3:.2f},9 L{TW - 0.3:.2f},6 L{x0 - 1:.2f},6 Z" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.3"/>')
    cx, cy = x0 + (TW - x0) / 2, 18.5
    body += (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="5" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
             f'<path d="M{cx:.2f},{cy - 5:.2f} A5,5 0 0 1 {cx:.2f},{cy + 5:.2f} L{cx:.2f},{cy:.2f} Z" fill="{C.SUN}" fill-opacity="0.55"/>')
    body += C.text(cx, cy + 10.2, "30 min", size=LAB, weight=800)
    body += label(cx, 4.4, "shade", halo=False)
    a = Fr.w((80, 40, 0))
    body += C.arrow(TW * 0.47, TH * 0.55, x0 + 1.5, TH * 0.55, w=0.6, hs=1.8, colour=C.CORAL)
    save("step-10.svg", TW, TH, body, "Step 10: the sun clock with its one dot; a red arrow goes to a grey patch of shade under an "
         "awning edge, where a clock face shows 30 minutes to wait.",
         page=8, kind="try", step="10", parts_in_state=["stand", "cap"], parts_drawn=["stand", "cap"], arrows=[], shows_answer=False,
         hides="one dot only; no shadow")


# ================================================================ page 9: steps 11-13 (the dot row drawn; no times written)
def dot_row():
    """the ten dots, 11:00 to 15:30, from experiments/PL-2/model.py at its central inputs (a model, not a measurement);
    no time is written beside them in these pictures, so the answer stays the child's"""
    import importlib.util
    ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
    sp = importlib.util.spec_from_file_location("pl2model", os.path.join(ROOT, "experiments", "PL-2", "model.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    p = {k: v["value"] for k, v in m.ASSUMPTIONS.items()}; p["H"] = I["H"] if "H" in I else m.INPUTS["H"]["value"]
    dec, _ = m.sun(p)
    la = math.radians(p["lat"])
    out = []
    for t in m.INPUTS["dot_times"]["value"]:
        h = math.radians((60 + t - m.noon_min(p)) / 4.0)
        alt = math.asin(math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(h))
        L = p["H"] / math.tan(alt)
        az = math.atan2(math.sin(h), math.cos(h) * math.sin(la) - math.tan(dec) * math.cos(la))  # from south, west positive
        out.append((L * math.sin(az), L * math.cos(az)))
    return out


def dots_all(Fr, pts):
    return "".join(dot(Fr, x, y) for x, y in pts)


def step11():
    dz = 45.0
    pts = dot_row()
    Fr = sheet_frame((0, 0, SW, SH9), extra=[(0, 0, I["H"] + dz + 4)], xr=92)
    body = clock_sclock(Fr) + dots_all(Fr, pts) + draw(Fr, ["skewer", "cap"], dz=dz)
    lo = Fr.w((8, 0, I["SKEWER_TOP"] + 4))
    tip = Fr.w((8, 0, I["SKEWER_TOP"] + dz - 4))
    body += C.arrow(*lo, *tip, w=0.6, hs=1.8, colour=C.CORAL)
    save("step-11.svg", SW, SH9, body, "Step 11: after the last dot, the stick with its cap still on top is lifted up out of the stand "
         "(red arrow up). The row of ten dots lies on the paper, with no times written.",
         page=9, kind="try", step="11", parts_in_state=["stand", "cap"], parts_drawn=["stand", "cap"],
         arrows=[{"target": "stick lifted out (cap on)", "tip_gap_mm": tipgap(Fr, (tip[0], tip[1]), (8, 0, I["SKEWER_TOP"] + dz - 4))}], shows_answer=False,
         hides="no time is written beside any dot")


def step12():
    pts = dot_row()
    Fr = sheet_frame((0, 0, SW, SH9), skewer=False, cap=False, xr=92)
    body = clock_sclock(Fr)
    line = [Fr.w((x, y, 0)) for x, y in pts]
    body += poly(line, "#3b4046", 0.45) + dots_all(Fr, pts)
    hx, hy = line[-1]
    body += C.hand(hx + 1.5, hy - 2.5, s=0.55, ang=60, press=False) + pencil(hx, hy, s=0.8, ang=-60)
    save("step-12.svg", SW, SH9, body, "Step 12: the stand without its stick; the ten dots joined by a pencil line in time order, "
         "a hand with a pencil at the last dot. No times written.",
         page=9, kind="try", step="12", parts_in_state=["stand"], parts_drawn=["stand"], arrows=[], shows_answer=False,
         hides="no time is written beside any dot; none ringed")


def step13():
    pts = dot_row()
    Fr = sheet_frame((0, 0, SW, SH9), skewer=False, cap=False, xr=92)
    body = clock_sclock(Fr)
    line = [Fr.w((x, y, 0)) for x, y in pts]
    body += poly(line, "#3b4046", 0.45) + dots_all(Fr, pts)
    k = min(range(len(pts)), key=lambda i: math.hypot(*pts[i]))
    cx, cy = line[k]
    body += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="2.3" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    body += C.hand(cx + 6.5, cy - 2.5, s=0.55, ang=60, press=False) + pencil(cx + 2.4, cy - 1.2, s=0.8, ang=-60)
    save("step-13.svg", SW, SH9, body, "Step 13: the stand without its stick; the joined row of dots, the dot nearest the stand "
         "ringed in red, a hand with a pencil finishing the ring. No times written.",
         page=9, kind="try", step="13", parts_in_state=["stand"], parts_drawn=["stand"], arrows=[], shows_answer=False,
         hides="no time is written beside any dot, so which clock time is shortest stays the child's to read")


# ================================================================ page 11 / 13: science (after the reveal)
def stickfig(x, base, h, sun_el, label_txt, sun_x_side=1):
    """a stick with its cap on the ground and its shadow, the Sun drawn high or low in the same frame"""
    o = f'<path d="M{x - 26:.2f},{base:.2f} H{x + 50:.2f}" stroke="{C.INK}" stroke-width="0.5"/>'
    o += f'<path d="M{x:.2f},{base:.2f} V{base - h:.2f}" stroke="#a9845a" stroke-width="1.4" stroke-linecap="round"/>'
    o += f'<rect x="{x - 3:.2f}" y="{base - h - 1.2:.2f}" width="6" height="1.6" rx="0.4" fill="#f6e7c4" stroke="{C.INK}" stroke-width="0.3"/>'
    L = h / math.tan(math.radians(sun_el))
    o += f'<path d="M{x:.2f},{base + 0.6:.2f} L{x + L:.2f},{base + 0.6:.2f}" stroke="{SHADOW}" stroke-width="2.4" stroke-linecap="round"/>'
    R = 26.0
    sx, sy = x - R * math.cos(math.radians(sun_el)), base - R * math.sin(math.radians(sun_el))
    o += "".join(f'<path d="M{sx + 2.8 * math.cos(a):.2f},{sy + 2.8 * math.sin(a):.2f} L{sx + 4.2 * math.cos(a):.2f},{sy + 4.2 * math.sin(a):.2f}" stroke="{C.SUN}" stroke-width="0.6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
    o += f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="2.2" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
    o += f'<path d="M{sx:.2f},{sy:.2f} L{x + L:.2f},{base:.2f}" stroke="{C.SUN}" stroke-width="0.35" stroke-dasharray="1.2 0.9"/>'
    return o


def science():
    W, H = 168.0, 44.0
    body = stickfig(40, 34, 22, 68, "") + label(40, 42.4, "Sun highest: shortest shadow", halo=False)
    body += stickfig(104, 34, 22, 26, "") + label(126, 42.4, "Sun low: long shadow", halo=False)
    save("why-sun.svg", W, H, body, "Contrast picture: left, the Sun high in the sky and a stick with a short shadow, labelled Sun "
         "highest: shortest shadow; right, the Sun low and the same stick with a long shadow, labelled Sun low: long shadow.",
         page=11, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True)
    W, H = 120.0, 68.0
    base, h = 62.0, 14.0
    arc = lambda t_: (8 + 104 * t_, (1 - t_) ** 2 * 52 + 2 * (1 - t_) * t_ * -22 + t_ ** 2 * 52)
    body = f'<path d="M8,52 Q60,-22 112,52" fill="none" stroke="{C.SUN}" stroke-width="0.6" stroke-dasharray="1.6 1.2"/>'
    for t_, lab, sx_off in ((0.1, "morning", 0), (0.5, "sun noon", 0), (0.9, "afternoon", 0)):
        sx, sy = arc(t_)
        x = sx
        body += f'<path d="M{x - 17:.2f},{base:.2f} H{x + 17:.2f}" stroke="{C.INK}" stroke-width="0.45"/>'
        body += f'<path d="M{x:.2f},{base:.2f} V{base - h:.2f}" stroke="#a9845a" stroke-width="1.3" stroke-linecap="round"/>'
        L = {0.1: 17.0, 0.5: 3.5, 0.9: -17.0}[t_]
        body += f'<path d="M{x:.2f},{base + 0.6:.2f} l{L:.2f},0" stroke="{SHADOW}" stroke-width="2.0" stroke-linecap="round"/>'
        body += f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="2.6" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
        body += label(sx, sy - 4.0, lab, halo=True)
    k = 1.0
    body = f'<g transform="scale({k})">{body}</g>'
    W, H = W * k, H * k
    save("science-arc.svg", W, H, body, "The Sun's path as a dashed arc across the sky, at three times, with a stick under each: in "
         "the morning the Sun is low on one side and the stick's shadow is long on the other side; at sun noon the Sun is highest "
         "and the shadow is shortest; in the afternoon the Sun is low on the other side and the shadow is long again.",
         page=13, kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True)


def main():
    bom()
    guess_cards()
    step1(); step2(); step3(); step4(); step5(); step6()
    step7(); step8(); step9(); step10()
    step11(); step12(); step13()
    science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
