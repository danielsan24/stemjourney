#!/usr/bin/env python3
"""DY-3 technical figures (stage 3, s3-r7-DY-3): parts tray (page 2), the three guess cards (page 6), the parts strip and
build steps 1-8 (page 7), Try it 1 steps 9-11 (page 8), Try it 2 steps 12, 14, 15, 16 (page 9), the tick row and the empty
bar chart (page 10), the science contrast (page 13) and the big-wheel swap strip (page 14). Writes figures.json.

Every printed part is the CAD solid (experiments/DY-3/cad/dy_3.py), posed by the CAD's own posing (cadfig.py:
dy_3.posed("M")). Arrow tips take their points from cad/features.json; each arrow's tip gap to its feature is recorded.
Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. The rubber bands are bought items, drawn as lines between CAD points (front peg, hook post, tyre groove).
Before page 11 no figure shows motion lines, a run length, a stop point, tyres on the racer or a filled card.

Run: .venv/bin/python content/DY-3/illustrations/make_figs.py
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
VIEW = (24, -32)          # build steps: the racer from the front-left corner, the front (peg) to the right (rule 9)
SIDE = (8, -6)            # Try it steps: from the left side, the front to the right
TOP = (90, 0)             # from above, the front to the right
ZC = I["zc"]
RX = -I["axle_x"]         # rear axle x
WR = I["wheel_r"]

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


def tag(x, y, label, col, anchor="start", chip=True):
    """a part tag sized to its (translated) label; y is the text baseline; box y - 3.6 ... y + 1.3"""
    ls = [q.strip() for q in tr(label).split("|")]   # a translation's '|' is a line break; the pill grows upward
    up = (len(ls) - 1) * LAB * 1.15
    w = max(lab_w(q) for q in ls) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    o = f'<rect x="{x0:.2f}" y="{y - 3.6 - up:.2f}" width="{w:.2f}" height="{4.9 + up:.2f}" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>' if up else \
        f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    for i, q in enumerate(ls):
        o += C.text(x0 + (3.9 if chip else 1.2), y - up + i * LAB * 1.15, q, size=LAB, anchor="start", weight=700)
    return o, w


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
    MAN.append(e)


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def poly(pts, col, w, dash=None, fill="none", close=False):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"{da}/>'


def band3d(Fr, pts, w=None):
    """a rubber band as a line through 3D points (bought item; ends at CAD features)"""
    q = [Fr.w(p) for p in pts]
    ww = w or max(0.55, Fr.s * 1.6)
    return poly(q, "#ffffff", ww + 0.5) + poly(q, C.BANDC, ww)


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def tickbox(x, y, s=5.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def eye(x, y, r=2.4):
    return (f'<path d="M{x - r * 1.6:.2f},{y:.2f} Q{x:.2f},{y - r * 1.3:.2f} {x + r * 1.6:.2f},{y:.2f} Q{x:.2f},{y + r * 1.3:.2f} {x - r * 1.6:.2f},{y:.2f} Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.55:.2f}" fill="{C.INK}"/>')


def frame_of(items, view, box, region=None, pad=0.04):
    P = C.Proj(items, view)
    return C.Frame(P, region or C.auto_region(P, pad=pad), box)


def floor_y(Fr, z):
    """figure y of the floor (world z) under the racer, from the projection of a point at that height"""
    return Fr.w((0.0, 0.0, z))[1]


def tape_line(Fr, x, z, half=40.0):
    """the start line: a strip of tape across the floor at world x, seen from the side"""
    a, b = Fr.w((x, -half, z)), Fr.w((x, half, z))
    return poly([a, b], "#9fb6cc", max(1.2, Fr.s * 6.0))


def tyre(Fr, it, x, yface, r=WR - 1.0, outward=-1):
    """a rubber-band tyre in the groove of a wheel (wheel axis along y; groove at the rim's mid width, 3 mm from the face)"""
    y = yface + outward * 3.0
    pts = [Fr.w(it.pt((x + r * math.cos(a), y, ZC + r * math.sin(a)))) for a in np.linspace(0, 2 * math.pi, 49)]
    return poly(pts, C.INK, max(0.6, Fr.s * 2.2))


def lifted(dx=0.0, lift=15.0, parts="all", big=False):
    """the racer held over the start line, its back wheels lifted `lift` mm (turned about the front wheels' contact)"""
    a = math.degrees(math.atan2(lift, 2 * I["axle_x"]))
    items = C.racer(parts, big=big, rot=[("y", a)])
    # keep the front wheel's lowest point on the floor (z = ZC - WR before turning)
    fw = items[0].pt((I["axle_x"], 0, ZC - WR))
    dz = (ZC - WR) - fw[2]
    for it in items:
        it.dz = dz
        it.dx = dx
    return items, a


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 30.0
    body = ""
    wv = (55, 0)
    ch = [C.Item("chassis", colour=C.SKY)] + [C.Item(n, mesh=n, colour=C.STRAWC) for n in ("straw_front_1", "straw_front_-1", "straw_rear_1", "straw_rear_-1")]
    cells = [("×1 chassis", C.SKY, ch, TOP, 56.0, 21.0), ("×4 wheel", C.SUN, [C.Item("wheel", mesh="wheel_flat", colour=C.SUN)], wv, 24.0, 20.0),
             ("×1 hook collar", C.CORAL, [C.Item("collar", mesh="collar_flat", colour=C.CORAL)], (60, 20), 20.0, 17.0),
             ("×1 gauge", C.LEAF, [C.Item("gauge", mesh="gauge_flat", colour=C.LEAF)], TOP, 40.0, 16.0),
             ("×2 big wheel", C.PLUM, [C.Item("wheel_big", mesh="wheel_big_flat", colour=C.PLUM)], wv, 24.0, 20.0)]
    cw = [max(dw, max(lab_w(q.strip()) for q in tr(nm).split("|")) + 4.9) for nm, _, _, _, dw, _ in cells]
    g = (W - 1.0 - sum(cw)) / (len(cells) - 1)
    x = 0.5
    for (nm, col, items, view, dw, dh), w in zip(cells, cw):
        cx = x + w / 2
        P = C.Proj(items, view)
        reg = C.auto_region(P, pad=0.03)
        Fr = C.Frame(P, reg, (cx - dw / 2, 1.0, dw, dh + 2.0))
        body += Fr.draw(lw=0.3)
        if nm == "×1 chassis":
            px, py = Fr.w(C.feat("chassis", "front_peg"))
            body += label(px - 2.0, py - 4.0, "peg", size=LAB, weight=500)
            qx, qy = Fr.w(C.feat("chassis", "clip_rear_left"))
            body += label(qx + 9.0, qy + 1.5, "clip", size=LAB, weight=500)
        if nm == "×4 wheel":
            gx, gy = Fr.w(C.feat("wheel", "tyre_groove"))
            body += label(gx - 1.0, gy + 4.6, "groove", anchor="end", size=LAB, weight=500)
            d = Fr.w((-14.0, -24.5, 6.0))
            body += f'<circle cx="{d[0]:.2f}" cy="{d[1]:.2f}" r="1.1" fill="{C.INK}"/>'
        if nm == "×1 hook collar":
            hx, hy = Fr.w(C.feat("hook_collar", "hook_post"))
            body += label(hx + 4.0, hy - 3.2, "post", anchor="start", size=LAB, weight=500)
            gx, gy = Fr.w(C.feat("hook_collar", "ring_gap"))
            body += label(gx - 6.0, gy + 2.0, "gap", anchor="end", size=LAB, weight=500)
        t, _ = tag(cx, H - 1.0, nm, col, anchor="middle")
        body += t
        x += w + g
    save("bom.svg", W, H, body, "What you need: the printed parts, each drawn alone. The chassis from above with a straw piece "
         "already in each of its four clips and the front peg; a wheel with the groove round its edge and a dot drawn on its side; "
         "the hook collar with its hub, its post and the gap in its ring; the gauge with its two marks; two big wheels for Try this too.",
         page=2, kind="bom", parts_in_state=["chassis", "wheel", "hook_collar", "gauge", "wheel_big"],
         parts_drawn=["chassis", "wheel", "hook_collar", "gauge", "wheel_big"],
         new_parts=[{"id": "chassis", "qty": 1}, {"id": "wheel", "qty": 4}, {"id": "hook_collar", "qty": 1}, {"id": "gauge", "qty": 1},
                    {"id": "wheel_big", "qty": 2}], arrows=[], shows_answer=False)


# ================================================================ page 6: guess cards (and the tick row on page 10)
def racer_side_small(box, tyres=False):
    items = C.racer()
    Fr = frame_of(items, SIDE, box, pad=0.02)
    o = Fr.draw(lw=0.25)
    return o, Fr


def guess_art(W, H, n_marks, tiny=False):
    """the racer at the left of a floor line with marks; an arrow above the floor as long as n_marks of 6"""
    o = ""
    rw = 14.0 if not tiny else 9.0
    ro, Fr = racer_side_small((1.0, H * 0.18, rw, H * 0.45))
    fy = floor_y(Fr, ZC - WR)
    x0, x1 = 1.0, W - 1.5
    o += poly([(x0, fy), (x1, fy)], C.MIST, 0.5) + ro
    step = (x1 - (1.0 + rw)) / 6.0
    for i in range(1, 7):
        xx = 1.0 + rw + step * i - step * 0.15
        o += f'<circle cx="{xx:.2f}" cy="{fy:.2f}" r="{0.9 if not tiny else 0.7}" fill="{C.INK}"/>'
    ax0 = 1.0 + rw + 0.8
    ax1 = 1.0 + rw + step * n_marks - step * 0.15
    o += C.arrow(ax0, fy - H * 0.14, ax1, fy - H * 0.14, w=0.8 if not tiny else 0.6, hs=2.4 if not tiny else 1.8, colour=C.PLUM)
    return o


GUESS = [("guess-short.svg", 1, "short"), ("guess-middle.svg", 3, "middle"), ("guess-long.svg", 6, "long")]


def guess_cards():
    W, H = 56.0, 24.0
    for name, n, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += guess_art(W, H - 5.0, n) + C.text(W / 2, H - 2.2, tr(f"a {word} run"), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: the racer at the start of a floor with six marks; an arrow {n} mark{'s' if n > 1 else ''} long: a {word} run.",
             page=6, kind="guess", parts_in_state=["racer"], parts_drawn=["chassis", "wheel", "hook_collar"], arrows=[],
             shows_answer=False, hides="no chalk line, no number of winds, no tyres, no motion lines: only the length of the arrow")


def tick_row():
    W, H = 182.0, 21.0
    body = label(0.5, 5.6, "My guess:", anchor="start", halo=False)
    x = lab_w(tr("My guess:")) + 3.0
    cw = 40.0
    for name, n, word in GUESS:
        body += f'<rect x="{x:.2f}" y="0.5" width="{cw}" height="{H - 1}" rx="1.8" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.4"/>'
        body += f'<g transform="translate({x + 0.5:.2f},1)">{guess_art(cw - 7.0, H - 8.0, n, tiny=True)}</g>'
        body += C.text(x + (cw - 7) / 2, H - 2.0, tr(f"a {word} run"), size=LAB, weight=700)
        body += tickbox(x + cw - 6.2, 2.0)
        x += cw + 2.5
    body += tickbox(x + 1.0, 2.0) + label(x + 7.5, 6.2, "not sure yet", anchor="start", halo=False)
    save("find-rows.svg", W, H, body, "Tick row: My guess, with the three guess cards again (a short, a middle and a long arrow from "
         "the racer along a floor with six marks), a tick box on each, and a box for not sure yet.", page=10, kind="guess",
         parts_in_state=["racer"], parts_drawn=["chassis", "wheel", "hook_collar"], arrows=[], shows_answer=False,
         hides="the same three drawings as the guess cards; no line, no count")


# ================================================================ page 7: parts strip + build steps 1-8 (42 x 32 mm)
BW, BH = 42.0, 32.0


def parts7():
    W, H = 182.0, 17.0
    body = ""
    entries = [("×1 chassis", C.SKY, [C.Item("chassis", mesh="chassis_flat", colour=C.SKY)], TOP, 24.0),
               ("×2 skewer", C.WOODC, [C.Item("skewer_front", colour=C.WOODC, rot=[("z", 90)])], TOP, 20.0),
               ("×1 hook collar", C.CORAL, [C.Item("collar", mesh="collar_flat", colour=C.CORAL)], (60, 20), 10.0),
               ("×4 wheel", C.SUN, [C.Item("wheel", mesh="wheel_flat", colour=C.SUN)], (55, 0), 10.0),
               ("×1 gauge", C.LEAF, [C.Item("gauge", mesh="gauge_flat", colour=C.LEAF)], TOP, 22.0),
               ("×2 band", C.BANDC, None, None, 12.0)]
    tw = [max(ww, max(lab_w(q.strip()) for q in tr(nm).split("|")) + 4.9) for nm, _, _, _, ww in entries]
    gapx = (W - 1.0 - sum(tw)) / (len(entries) - 1)
    x = 0.5
    for (nm, col, items, view, ww), cw in zip(entries, tw):
        cx = x + cw / 2
        if items:
            P = C.Proj(items, view)
            reg = C.auto_region(P, pad=0.03)
            Fr = C.Frame(P, reg, (cx - ww / 2, 0.5, ww, 10.0))
            body += Fr.draw(lw=0.3)
        else:
            body += (f'<ellipse cx="{cx - 2:.2f}" cy="5.0" rx="4.2" ry="2.6" fill="none" stroke="{C.BANDC}" stroke-width="0.8"/>'
                     f'<ellipse cx="{cx + 2:.2f}" cy="6.4" rx="4.2" ry="2.6" fill="none" stroke="{C.BANDC}" stroke-width="0.8"/>')
        t, w = tag(cx, H - 1.6, nm, col, anchor="middle")
        body += t
        x += cw + gapx
    save("parts-7.svg", W, H, body, "Parts for Build it: 1 chassis with its straw pieces in, 2 skewers, 1 hook collar, 4 wheels, "
         "1 gauge and 2 rubber bands.", page=7, kind="bom", parts_in_state=["chassis", "skewer", "hook_collar", "wheel", "gauge"],
         parts_drawn=["chassis", "skewer", "hook_collar", "wheel", "gauge"],
         new_parts=[{"id": "chassis", "qty": 1}, {"id": "skewer", "qty": 2}, {"id": "hook_collar", "qty": 1}, {"id": "wheel", "qty": 4},
                    {"id": "gauge", "qty": 1}], arrows=[], shows_answer=False)


STRAWS = ["straw_front_1", "straw_front_-1", "straw_rear_1", "straw_rear_-1"]


def build_items(names, shift=None, collar="collar"):
    out = []
    for n in names:
        mesh = collar if n == "collar" else n
        it = C.Item(n, mesh=mesh, colour=C.col_of(n))
        if shift and n in shift:
            it.dx, it.dy, it.dz = shift[n]
        out.append(it)
    return out


def step_frame(items, view=VIEW, box=(0.5, 6.0, BW - 1.0, BH - 6.5), region=None):
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.03)
    return C.Frame(P, reg, box)


FULL_REGION = None


_FR = {}


def full_region(view=VIEW):
    """one region for every build step: the whole racer, so the chassis is the same size in steps 1 to 8"""
    if view not in _FR:
        _FR[view] = C.auto_region(C.Proj(C.racer(), view), pad=0.03)
    return _FR[view]


def step1():
    names = ["chassis"] + STRAWS + ["skewer_front"]
    it = build_items(names, shift={"skewer_front": (0, -48.0, 0)})
    Fr = step_frame(it)
    body = Fr.draw(lw=0.28)
    a = Fr.w((I["axle_x"], -80.0, ZC))
    tip = Fr.w((I["axle_x"], -32.0, ZC))
    body += C.arrow(a[0], a[1], tip[0], tip[1], w=0.7, hs=2.0)
    t, _ = tag(0.4, 4.2, "×1 skewer", C.WOODC)
    body += t
    save("step-1.svg", BW, BH, body, "Step 1: the chassis with its four straw pieces; a skewer is half way into the two front straw "
         "pieces; an arrow along it shows the push.", page=7, kind="build", step="1",
         parts_in_state=["chassis", "skewer"], parts_drawn=["chassis", "skewer"], new_parts=[{"id": "skewer", "qty": 1}],
         arrows=[{"target": "chassis.front_axle", "tip_gap_mm": gap(Fr, tip, (I["axle_x"], -32.0, ZC))}], shows_answer=False)


def step2():
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar"]
    it = build_items(names, shift={"skewer_rear": (0, -40.0, 0)})
    Fr = step_frame(it, box=(0.5, 11.0, BW - 1.0, BH - 11.5))
    body = Fr.draw(lw=0.28)
    a = Fr.w((RX, -88.0, ZC))
    tip = Fr.w((RX, -36.0, ZC))
    body += C.arrow(a[0], a[1], tip[0], tip[1], w=0.7, hs=2.0)
    t, w = tag(0.4, 4.2, "×1 skewer", C.WOODC)
    t2, _ = tag(0.4, 9.8, "×1 hook collar", C.CORAL)
    body += t + t2
    save("step-2.svg", BW, BH, body, "Step 2: the second skewer goes into a back straw piece, through the hole of the hook collar "
         "held between the back clips in the middle, towards the other back straw piece; an arrow along it.", page=7, kind="build",
         step="2", parts_in_state=["chassis", "skewer", "hook_collar"], parts_drawn=["chassis", "skewer", "hook_collar"],
         new_parts=[{"id": "skewer", "qty": 1}, {"id": "hook_collar", "qty": 1}],
         arrows=[{"target": "chassis.rear_axle", "tip_gap_mm": gap(Fr, tip, (RX, -36.0, ZC))}], shows_answer=False)


def dim_arrow(x0, y0, x1, y1, col=C.PLUM):
    return C.arrow((x0 + x1) / 2, (y0 + y1) / 2, x0, y0, w=0.5, hs=1.4, colour=col, halo=False) + C.arrow((x0 + x1) / 2, (y0 + y1) / 2, x1, y1, w=0.5, hs=1.4, colour=col, halo=False)


def step3():
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar"]
    it = build_items(names)
    P = C.Proj(it, TOP)
    reg = C.auto_region(P, pad=0.03)
    reg = (reg[0], reg[1] - 6, reg[2], reg[3] + 6)
    Fr = C.Frame(P, reg, (0.5, 1.0, BW - 1.0, BH - 2.0))
    body = Fr.draw(lw=0.28)
    L = I["skewer_len"] / 2
    for x in (RX, I["axle_x"]):
        a1, b1 = Fr.w((x - 7, L, ZC)), Fr.w((x - 7, I["rail_y"] + 2, ZC))
        a2, b2 = Fr.w((x - 7, -L, ZC)), Fr.w((x - 7, -I["rail_y"] - 2, ZC))
        body += dim_arrow(*a1, *b1) + dim_arrow(*a2, *b2)
    cx, cy = Fr.w((RX, 0, ZC))
    body += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="3.4" fill="none" stroke="{C.PLUM}" stroke-width="0.5" stroke-dasharray="1 0.7"/>'
    save("step-3.svg", BW, BH, body, "Step 3: the chassis from above with both skewers in; at each skewer two equal purple arrows "
         "show the same length sticking out on each side; a dashed circle round the hook collar in the middle.", page=7, kind="build",
         step="3", parts_in_state=["chassis", "skewer", "hook_collar"], parts_drawn=["chassis", "skewer", "hook_collar"], new_parts=[],
         arrows=[{"target": "chassis.rear_axle", "tip_gap_mm": 0.0}], shows_answer=False, hides="nothing new; a look step", no_new_parts_reason="a look: nothing new is fitted")


def step4():
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar", "wheel_front_L", "wheel_front_R", "wheel_rear_L", "wheel_rear_R"]
    it = build_items(names, shift={"wheel_front_R": (0, -16.0, 0)})
    Fr = step_frame(it, region=full_region())
    body = Fr.draw(lw=0.28)
    a = Fr.w((I["axle_x"], -I["wheel_y0"] - 36.0, ZC + 4))
    tip = Fr.w((I["axle_x"], -I["wheel_y0"] - 22.0, ZC + 4))
    body += C.arrow(a[0], a[1], tip[0], tip[1], w=0.7, hs=2.0)
    t, _ = tag(0.4, 4.2, "×4 wheel", C.SUN)
    body += t
    save("step-4.svg", BW, BH, body, "Step 4: a wheel on each skewer end, hub side out; the last wheel is being pushed on, an arrow "
         "towards the chassis; each wheel almost touches the chassis, a thin gap left.", page=7, kind="build", step="4",
         parts_in_state=["chassis", "skewer", "hook_collar", "wheel"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"],
         new_parts=[{"id": "wheel", "qty": 4}], arrows=[{"target": "wheel.hub", "tip_gap_mm": 0.0}], shows_answer=False)


def step5():
    """the gauge laid on the chassis from above: its short arm along the back skewer, its long arm along the rail"""
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar", "wheel_front_L", "wheel_front_R", "wheel_rear_L", "wheel_rear_R"]
    it = build_items(names)
    gw = I["g_w"]
    # gauge print frame: long arm along +x, short arm along +y, inner corner at (8, 8). Laid with the long arm on the -y rail
    # (towards the front) and the short arm beside the back skewer (towards the middle), the inner corner at the rail and skewer.
    g = C.Item("gauge", mesh="gauge_flat", colour=C.LEAF, dx=RX + 1.8 - gw, dy=-I["rail_y"] + 2.0 - gw, dz=ZC + 6.0, layer=3)
    it.append(g)
    P = C.Proj(it, TOP)
    reg = C.auto_region(P, pad=0.03)
    Fr = C.Frame(P, reg, (0.5, 6.0, BW - 1.0, BH - 6.5))
    body = Fr.draw(lw=0.28)
    body += tag(0.4, 4.2, "×1 gauge", C.LEAF)[0]
    cx, cy = Fr.w(g.pt(C.feat("gauge", "square_corner")))
    body += (f'<circle cx="{cx + 4.0:.2f}" cy="{cy - 4.0:.2f}" r="2.6" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.35"/>'
             f'<path d="M{cx + 2.8:.2f},{cy - 4.0:.2f} l0.9,1.0 l1.7,-2.0" fill="none" stroke="#ffffff" stroke-width="0.6"/>')
    save("step-5.svg", BW, BH, body, "Step 5: the racer from above; the green gauge laid on it, its corner against the side of the "
         "chassis and the back skewer, a green tick: the skewer sits square.", page=7, kind="build", step="5",
         parts_in_state=["chassis", "skewer", "hook_collar", "wheel", "gauge"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel", "gauge"],
         new_parts=[{"id": "gauge", "qty": 1}], arrows=[{"target": "gauge.square_corner", "tip_gap_mm": 0.0}], shows_answer=False)


def step6():
    body = ""
    # two rubber bands, linked: one loop through the other (drawn; bought items)
    cy = 17.0
    body += (f'<ellipse cx="13" cy="{cy}" rx="10" ry="4.6" fill="none" stroke="{C.BANDC}" stroke-width="1.0"/>'
             f'<ellipse cx="28" cy="{cy}" rx="10" ry="4.6" fill="none" stroke="#e07a5f" stroke-width="1.0"/>')
    # the over-under at the link: the second band passes over the first at the top
    body += f'<path d="M19.5,{cy - 3.6} Q21.5,{cy - 4.6} 23.0,{cy - 3.4}" stroke="#ffffff" stroke-width="1.8" fill="none"/>'
    body += f'<path d="M18.4,{cy - 4.1} Q20.5,{cy - 5.0} 23.4,{cy - 3.1}" stroke="#e07a5f" stroke-width="1.0" fill="none"/>'
    body += C.arrow(6, cy + 9.0, 14.5, cy + 2.0, w=0.6, hs=1.7) + C.arrow(35, cy + 9.0, 26.5, cy + 2.0, w=0.6, hs=1.7)
    t, _ = tag(0.4, 4.2, "×2 band", C.BANDC)
    body += t + label(BW / 2, BH - 1.5, "= long band", size=LAB, weight=600, halo=False)
    save("step-6.svg", BW, BH, body, "Step 6: two rubber bands, one looped through the other, pulled into one long band.",
         page=7, kind="build", step="6", parts_in_state=["band"], parts_drawn=[], new_parts=[{"id": "band", "qty": 2}],
         arrows=[{"target": "band.loop", "tip_gap_mm": 0.0}, {"target": "band.loop", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="bought items only")


def band_points(onto="peg"):
    """the long band: a loop round the front peg's stem (under its head) to the hook post of the collar (gap to the front)"""
    pg = C.feat("chassis", "front_peg")
    z = pg[2] - 5.5
    peg_pts = [(pg[0] + 4.4 * math.cos(a), 4.4 * math.sin(a), z) for a in np.linspace(math.pi * 0.5, math.pi * 1.5, 7)]
    post = (RX, 0.0, ZC + I["hook_x"])
    return peg_pts, post


def step7():
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar", "wheel_front_L", "wheel_front_R", "wheel_rear_L", "wheel_rear_R"]
    it = build_items(names, collar="collar_gapfront")
    Fr = step_frame(it, region=full_region())
    body = Fr.draw(lw=0.28)
    peg_pts, post = band_points()
    pg = C.feat("chassis", "front_peg")
    loose_end = (pg[0] - 40.0, 0.0, ZC + 2.0)
    body += band3d(Fr, [loose_end, (pg[0] - 4.4, -4.0, pg[2] - 5.5)] + peg_pts[::-1][:1] + peg_pts + [(pg[0] - 4.4, 4.0, pg[2] - 5.5), loose_end])
    body += tag(0.4, 4.2, "×1 long band", C.BANDC)[0]
    tip = Fr.w((pg[0], 0, pg[2] + 1.5))
    a = Fr.w((pg[0] + 4, 0, pg[2] + 26))
    body += C.arrow(a[0], a[1], tip[0], tip[1] - 0.6, w=0.7, hs=2.0)
    save("step-7.svg", BW, BH, body, "Step 7: one end of the long band looped over the front peg, under its head; the other end "
         "lies loose along the chassis. An arrow points down at the peg.", page=7, kind="build", step="7",
         parts_in_state=["chassis", "skewer", "hook_collar", "wheel", "band"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"],
         new_parts=[{"id": "band", "qty": 1}], arrows=[{"target": "chassis.front_peg", "tip_gap_mm": gap(Fr, (tip[0], tip[1] - 0.6), (pg[0], 0, pg[2] + 1.5))}],
         shows_answer=False)


def step8():
    names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar", "wheel_front_L", "wheel_front_R", "wheel_rear_L", "wheel_rear_R"]
    it = build_items(names, collar="collar_gapfront")
    Fr = step_frame(it, region=full_region())
    body = Fr.draw(lw=0.28)
    peg_pts, post = band_points()
    pg = C.feat("chassis", "front_peg")
    body += band3d(Fr, [(post[0], -1.6, post[2]), (pg[0] - 4.4, -4.0, pg[2] - 5.5)] + peg_pts + [(pg[0] - 4.4, 4.0, pg[2] - 5.5), (post[0], 1.6, post[2])])
    tx, ty = Fr.w(post)
    body += C.arrow(tx - 4.0, ty - 9.0, tx, ty - 1.4, w=0.7, hs=2.0)
    body += tag(0.4, 4.2, "×1 long band", C.BANDC)[0]
    # zoom: the hook collar from the side, gap to the front, the band through the gap and over the post
    zc = [C.Item("collar", mesh="collar_gapfront", colour=C.CORAL)]
    Pz = C.Proj(zc, (0, 0))
    rz = (RX - 19, ZC - 19, RX + 19, ZC + 19)
    zx, zy, zr = BW - 8.8, BH - 9.0, 8.4
    Fz = C.Frame(Pz, (rz[0], rz[1], rz[2], rz[3]), (zx - zr, zy - zr, 2 * zr, 2 * zr))
    inner = Fz.draw(lw=0.3)
    pz = Fz.w((post[0], 0, post[2]))
    ent = Fz.w((RX + 20, 0, post[2]))
    inner += poly([ent, (pz[0], pz[1] - 0.8)], C.BANDC, 1.0) + poly([(ent[0], ent[1] + 1.6), (pz[0], pz[1] + 0.8)], C.BANDC, 1.0)
    body += C.zoom(zx, zy, zr, inner, src=(tx, ty), uid="s8z")
    save("step-8.svg", BW, BH, body, "Step 8: the other end of the long band goes through the gap in the ring of the hook collar and "
         "over its post; the long band runs straight along the chassis, not wound. A zoom shows the collar from the side, the band "
         "through the gap and over the post.", page=7, kind="build", step="8",
         parts_in_state=["chassis", "skewer", "hook_collar", "wheel", "band"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"],
         new_parts=[{"id": "band", "qty": 1}], arrows=[{"target": "hook_collar.hook_post", "tip_gap_mm": gap(Fr, (tx, ty - 1.4), post)}], shows_answer=False)


# ================================================================ Try it: side views, the racer held over the start line
def held_racer(box, lift=15.0, tyres=False, hands=True, wind=True, release=False, count=None, region=None):
    items, a = lifted(lift=lift)
    P = C.Proj(items, SIDE)
    reg = region or C.auto_region(P, pad=0.05)
    reg = (reg[0] - 6, reg[1] - 14, reg[2] + 4, reg[3] + 8)
    Fr = C.Frame(P, reg, box)
    fz = ZC - WR
    o = poly([(box[0], floor_y(Fr, fz)), (box[0] + box[2], floor_y(Fr, fz))], C.MIST, 0.5)
    o += tape_line(Fr, RX, fz, half=20.0)
    o += Fr.draw(lw=0.28)
    rw = [i for i in items if i.name == "wheel_rear_R"][0]
    if tyres:
        o += tyre(Fr, rw, RX, -I["wheel_y0"])
    # the grown-up's dot on the outer face of the back wheel (left side, facing the reader)
    dot = Fr.w(rw.pt((RX + 18.0, -I["wheel_y0"] - 6.2, ZC + 20.0)))
    o += f'<circle cx="{dot[0]:.2f}" cy="{dot[1]:.2f}" r="{max(0.7, Fr.s * 2.2):.2f}" fill="{C.INK}"/>'
    wc = Fr.w(rw.pt((RX, -I["wheel_y0"] - 6.0, ZC)))
    rr = WR * Fr.s
    if hands:
        ch = Fr.w(items[0].pt((10.0, -I["rail_y"], 8.0)))
        if release:
            o += C.hand(ch[0], ch[1] - 9.0, s=Fr.s * 2.4, ang=-80)
        else:
            o += C.hand(ch[0], ch[1] - 2.0, s=Fr.s * 2.4, ang=-75, press=True)
    if wind:
        # fingers on the top edge of the dotted wheel; the curved arrow: its top towards the back (anticlockwise here)
        # fingertips on the rim at its top-back, wrist up and back, so the dot (upper front of the face) stays in view
        o += C.hand(wc[0] - rr * 0.42, wc[1] - rr * 0.92, s=Fr.s * 2.2, ang=-115)
        o += C.arc_arrow(wc[0], wc[1], rr * 1.18, rr * 1.18, 30, 150, w=0.8, hs=2.6, colour=C.PLUM)
        o += f'<circle cx="{dot[0]:.2f}" cy="{dot[1]:.2f}" r="{max(0.7, Fr.s * 2.2):.2f}" fill="{C.INK}" stroke="#ffffff" stroke-width="0.3"/>'
    if count:
        o += label(box[0] + box[2] - 1.0, box[1] + 4.6, count, anchor="end", size=LAB, weight=800)
    return o, Fr, items, rw


def step9():
    W, H = 56.0, 40.0
    body, Fr, items, rw = held_racer((0.5, 0.5, W - 1.0, H - 1.0), count="×10")
    tip = Fr.w(rw.pt((RX, -I["wheel_y0"] - 6.0, ZC + WR * 1.18)))
    save("step-9.svg", W, H, body, "Step 9: the racer from the side over the start line (a strip of tape), its back wheels a "
         "finger's width above the floor. One hand holds the chassis; the fingers of the other hand turn the back wheel with the "
         "dot by its edge, a curved arrow: the top of the wheel turns towards the back. ×10. Bare wheels, no motion lines.",
         page=8, kind="try", step="9", parts_in_state=["racer"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"], new_parts=[],
         arrows=[{"target": "wheel.tyre_groove", "tip_gap_mm": 1.0}], shows_answer=False,
         hides="the long band is behind the back wheel; no run is shown")


def set_down(box, tyres=False, eye_icon=True):
    items = C.racer()
    P = C.Proj(items, SIDE)
    reg = C.auto_region(P, pad=0.05)
    reg = (reg[0] - 6, reg[1] - 6, reg[2] + 4, reg[3] + 16)
    Fr = C.Frame(P, reg, box)
    fz = ZC - WR
    o = poly([(box[0], floor_y(Fr, fz)), (box[0] + box[2], floor_y(Fr, fz))], C.MIST, 0.5)
    o += tape_line(Fr, RX, fz, half=20.0) + Fr.draw(lw=0.28)
    rw = [i for i in items if i.name == "wheel_rear_R"][0]
    if tyres:
        o += tyre(Fr, rw, RX, -I["wheel_y0"])
    dot = Fr.w(rw.pt((RX + 18.0, -I["wheel_y0"] - 6.2, ZC + 20.0)))
    o += f'<circle cx="{dot[0]:.2f}" cy="{dot[1]:.2f}" r="{max(0.7, Fr.s * 2.2):.2f}" fill="{C.INK}"/>'
    ch = Fr.w((10.0, -I["rail_y"], 8.0))
    o += C.hand(ch[0], ch[1] - 13.0 * Fr.s * 2.0, s=Fr.s * 2.4, ang=-80)
    o += C.arrow(ch[0] + 5, ch[1] - 6.0 * Fr.s * 2.0, ch[0] + 5, ch[1] - 14.0 * Fr.s * 2.0, w=0.5, hs=1.4)
    if eye_icon:
        wc = Fr.w((RX, -I["wheel_y0"], ZC))
        o += eye(wc[0] - 2.0, wc[1] - WR * Fr.s - 5.0)
    return o, Fr


def step10():
    W, H = 56.0, 40.0
    body, Fr = set_down((0.5, 0.5, W - 1.0, H - 1.0))
    save("step-10.svg", W, H, body, "Step 10: the racer from the side, all four wheels on the floor, the back wheels on the start "
         "line; the hand opens and lifts away; an eye over the back wheels: watch them. No motion lines.", page=8, kind="try",
         step="10", parts_in_state=["racer"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"], new_parts=[],
         arrows=[{"target": "chassis.top", "tip_gap_mm": 1.0}], shows_answer=False, hides="no motion, no run, no stop point")


def string_marks(x0, x1, y, n=6, start=True):
    o = poly([(x0, y), (x1, y)], "#8a6d4b", 0.6)
    step = (x1 - x0) / n
    for i in range(1, n + 1):
        xx = x0 + step * i
        o += f'<path d="M{xx:.2f},{y - 1.6:.2f} L{xx:.2f},{y + 1.6:.2f}" stroke="{C.INK}" stroke-width="0.7"/>'
    if start:
        o += f'<rect x="{x0 - 1.0:.2f}" y="{y - 3.0:.2f}" width="2.0" height="6.0" fill="#9fb6cc" stroke="{C.INK}" stroke-width="0.3"/>'
    return o


def step11():
    W, H = 56.0, 40.0
    body = string_marks(4.0, W - 3.0, 30.0)
    body += label(4.0, 37.6, "start", anchor="middle", size=LAB, weight=500, halo=False)
    body += label(W - 3.0, 37.6, "50 cm each", anchor="end", size=LAB, weight=500, halo=False)
    for i in (2, 3, 4):
        xx = 4.0 + (W - 7.0) / 6 * i
        body += qmark(xx, 24.0, size=6.0)
    body += pencil(16.0, 12.0, 1.0, ang=-12)
    save("step-11.svg", W, H, body, "Step 11: the string on the floor from the start line, a mark every 50 cm; question marks over "
         "the marks and a pencil ready: which mark is next to the back wheels? No racer, no stop point.", page=8, kind="try",
         step="11", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="no racer and no stop point: only the marks and a question")


# ================================================================ page 9 (42 x 32 mm)
def step12():
    body = ""
    Pw = C.Proj([C.Item("wheel", mesh="wheel_flat", colour=C.SUN)], (90, 0))
    reg = C.auto_region(Pw, pad=0.12)
    Fr = C.Frame(Pw, reg, (8.0, 5.5, 26.0, 26.0))
    body += Fr.draw(lw=0.3)
    cx, cy = Fr.w((0, 0, 3.0))
    r = 29.0 * Fr.s
    # the band: in the groove most of the way round, stretched out at the top-right where the fingers pull it on
    pts = [(cx + r * math.cos(a), cy - r * math.sin(a)) for a in np.linspace(math.radians(-200), math.radians(20), 40)]
    body += poly(pts, C.INK, 1.1)
    pull = (cx + r * 1.25, cy - r * 1.05)
    body += poly([pts[-1], pull, pts[0]], C.INK, 1.1)
    body += C.hand(pull[0] + 2.0, pull[1] - 1.0, s=0.5, ang=-40)
    body += C.arc_arrow(cx, cy, r * 1.22, r * 1.22, 200, 120, w=0.6, hs=1.8, colour=C.PLUM)
    t, _ = tag(0.4, 4.2, "×2 band", C.BANDC)
    body += t + label(3.0, BH - 2.0, "tyre", anchor="start", size=LAB, weight=600, halo=False)
    save("step-12.svg", BW, BH, body, "Step 12: a back wheel seen from its side; a rubber band is stretched into the groove round its "
         "edge, the fingers pull the last part on; a curved arrow round the groove. ×2: one on each back wheel.", page=9, kind="try",
         step="12", parts_in_state=["wheel", "band"], parts_drawn=["wheel"], new_parts=[], arrows=[{"target": "wheel.tyre_groove", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="the wheel alone; no racer runs")


def step14():
    body, Fr, items, rw = held_racer((0.5, 0.5, BW - 1.0, BH - 1.0), tyres=True, count="winds?")
    save("step-14.svg", BW, BH, body, "Step 14: as step 9, with tyres on: the racer over the start line, back wheels a finger's width "
         "up, one hand on the chassis, the fingers turning the dotted back wheel by its edge, a curved arrow; winds? No run shown.",
         page=9, kind="try", step="14", parts_in_state=["racer"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"], new_parts=[],
         arrows=[{"target": "wheel.tyre_groove", "tip_gap_mm": 1.0}], shows_answer=False, hides="no run is shown")


def step15():
    body, Fr = set_down((0.5, 0.5, BW - 1.0, BH - 1.0), tyres=True, eye_icon=False)
    save("step-15.svg", BW, BH, body, "Step 15: the racer with tyres, all four wheels on the floor, the back wheels on the start "
         "line; the hand opens and lifts away. No motion lines.", page=9, kind="try", step="15", parts_in_state=["racer"],
         parts_drawn=["chassis", "skewer", "hook_collar", "wheel"], new_parts=[], arrows=[{"target": "chassis.top", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="no motion, no run, no stop point")


def step13():
    body = ""
    cw, ch, g = 8.6, 11.0, 1.6
    x0 = (BW - (4 * cw + 3 * g)) / 2
    for i, n in enumerate(("5", "10", "15", "20")):
        x = x0 + i * (cw + g)
        y = 9.0 + (1.2 if i % 2 else 0.0)
        body += f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{ch:.2f}" rx="0.8" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
        body += C.text(x + cw / 2, y + ch * 0.68, n, size=LAB * 1.25, anchor="middle", weight=800)
    body += C.hand(x0 + 3 * (cw + g) + cw / 2 + 1.0, 9.0 + ch + 6.0, s=0.5, ang=-20)
    save("step-13.svg", BW, BH, body, "Step 13: four number cards, 5, 10, 15 and 20 winds; a hand picks a card.",
         page=9, kind="try", step="13", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="only the counts; no run")


def step16():
    body = ""
    x0, y0, cw, rh, hw = 1.0, 9.0, 6.4, 7.0, 14.0
    rows = [tr("winds"), tr("m")]
    for r in range(3):
        body += poly([(x0, y0 + r * rh), (x0 + hw + 4 * cw, y0 + r * rh)], C.INK, 0.35)
    for c in range(6):
        xx = x0 if c == 0 else x0 + hw + (c - 1) * cw
        body += poly([(xx, y0), (xx, y0 + 2 * rh)], C.INK, 0.35)
    body += C.text(x0 + 1.0, y0 + rh - 2.0, rows[0], size=LAB, anchor="start", weight=700)
    body += C.text(x0 + 1.0, y0 + 2 * rh - 2.0, rows[1], size=LAB, anchor="start", weight=700)
    body += pencil(x0 + hw + 4 * cw - 4.0, y0 + 2 * rh + 6.0, 0.9, ang=-30)
    body += label(BW / 2, 4.8, "my results card", size=LAB, weight=600, halo=False)
    save("step-16.svg", BW, BH, body, "Step 16: an empty results card with a row for winds and a row for metres, and a pencil.",
         page=9, kind="try", step="16", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the card is empty")


# ================================================================ page 10: the empty bar chart
def bars():
    W, H = 86.0, 40.0
    x0, y0, x1, y1 = 11.0, 2.5, W - 1.0, H - 10.0
    body = ""
    for i in range(11):
        m = i * 0.5
        y = y1 - (y1 - y0) * m / 5.0
        whole = i % 2 == 0
        body += poly([(x0, y), (x1, y)], "#c8d0d8" if not whole else "#9aa5b1", 0.25 if not whole else 0.35)
        if whole:
            body += C.text(x0 - 1.2, y + 1.3, f"{int(m)}", size=LAB, anchor="end", weight=600)
    body += poly([(x0, y0), (x0, y1), (x1, y1)], C.INK, 0.5)
    body += C.text(1.0, y0 + 3.6, "m", size=LAB, anchor="start", weight=700)
    for j, n in enumerate((5, 10, 15, 20)):
        cx = x0 + (x1 - x0) * (j + 0.5) / 4
        body += f'<rect x="{cx - 5:.2f}" y="{y1 - 0.01:.2f}" width="10" height="0.01" fill="none"/>'
        body += C.text(cx, y1 + 4.6, f"{n}", size=LAB, weight=700)
    body += C.text((x0 + x1) / 2, H - 0.8, tr("winds"), size=LAB, weight=700)
    save("bars.svg", W, H, body, "An empty bar chart: metres up the side from 0 to 5 in half-metre lines, four empty places for "
         "bars along the bottom: 5, 10, 15 and 20 winds.", page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="every bar empty")


# ================================================================ page 13: science contrast (after the reveal)
def contrast():
    W, H = 170.0, 30.0
    body = ""
    cells = [("few winds", 2, 0.25, True), ("many winds", 6, 0.75, True), ("bare wheels", 6, 0.03, False)]
    cw = W / 3
    for k, (word, turns, frac, tyres) in enumerate(cells):
        x = k * cw
        items = C.racer()
        P = C.Proj(items, SIDE)
        reg = C.auto_region(P, pad=0.03)
        Fr = C.Frame(P, reg, (x + 1.0, 4.0, 20.0, 14.0))
        fy = floor_y(Fr, ZC - WR)
        body += poly([(x + 1.0, fy), (x + cw - 2.0, fy)], C.MIST, 0.5) + Fr.draw(lw=0.25)
        rw = [i for i in items if i.name == "wheel_rear_R"][0]
        if tyres:
            body += tyre(Fr, rw, RX, -I["wheel_y0"])
            fw = [i for i in items if i.name == "wheel_front_R"][0]
        wc = Fr.w((RX, -I["wheel_y0"], ZC + WR + 10))
        # a spiral over the back axle: one turn of the drawing for each 'wind' in the picture
        pts = []
        for i in range(turns * 24 + 1):
            a = math.radians(i * 15)
            rr = 0.4 + 2.6 * i / (turns * 24)
            pts.append((wc[0] + rr * math.cos(a), wc[1] - 1.5 + rr * math.sin(a) * 0.8))
        body += poly(pts, C.PLUM, 0.45)
        if tyres:
            ax0 = x + 23.0
            body += C.arrow(ax0, fy - 6.0, ax0 + (cw - 27.0) * frac + 3.0, fy - 6.0, w=0.8, hs=2.2, colour=C.CORAL)
        else:
            body += C.arrow(x + 23.0, fy - 6.0, x + 26.0, fy - 6.0, w=0.8, hs=2.0, colour=C.CORAL)
            wl = Fr.w((RX, -I["wheel_y0"], ZC))
            for s in (-1, 1):
                body += C.arc_arrow(wl[0], wl[1], WR * Fr.s * 1.15, WR * Fr.s * 1.15, 120 + s * 0, 200, w=0.4, hs=1.2)
                break
        body += C.text(x + cw / 2, H - 1.0, tr(word), size=LAB, weight=700)
    save("contrast-arrows.svg", W, H, body, "Three racers from the side. Few winds (a small spiral over the back axle), tyres on: a "
         "short arrow. Many winds (a big spiral), tyres on: a long arrow. Bare wheels: the wheels spin, almost no arrow.",
         page=13, kind="science", parts_in_state=["racer"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel"], arrows=[],
         shows_answer=True, hides="after the reveal page")


# ================================================================ page 14: the big-wheel swap (Try this too), one frame per action
def swap_strip():
    W, H = 182.0, 15.0
    fw = W / 5
    body = ""
    frames = [("1", "unhook"), ("2", "wheels off"), ("3", "big wheels on"), ("4", "tyres"), ("5", "hook on")]
    for k, (n, word) in enumerate(frames):
        x = k * fw
        big = k >= 2
        rear_on = k != 1
        names = ["chassis"] + STRAWS + ["skewer_front", "skewer_rear", "collar_gapfront", "wheel_front_L", "wheel_front_R"]
        it = []
        for nm in names:
            if nm == "collar_gapfront":
                it.append(C.Item("collar", mesh="collar_gapfront", colour=C.CORAL))
            else:
                it.append(C.Item(nm, mesh=nm, colour=C.col_of(nm)))
        rear = ("wheel_big_rear_L", "wheel_big_rear_R") if big else ("wheel_rear_L", "wheel_rear_R")
        if rear_on:
            for nm in rear:
                it.append(C.Item(nm, mesh=nm, colour=C.col_of(nm)))
        else:
            for nm, s in (("wheel_rear_L", 1), ("wheel_rear_R", -1)):
                it.append(C.Item(nm, mesh=nm, colour=C.col_of(nm), dy=s * 22.0))
        P = C.Proj(it, VIEW)
        reg = full_region()
        reg = (reg[0] - 8, reg[1] - 8, reg[2] + 4, reg[3] + 4)
        Fr = C.Frame(P, reg, (x + 1.0, 1.0, fw - 2.0, H - 7.0))
        body += Fr.draw(lw=0.22)
        peg_pts, post = band_points()
        pg = C.feat("chassis", "front_peg")
        if k in (0, 1, 2, 3):
            body += band3d(Fr, [(post[0] + 14, 0, ZC + 14), (pg[0] - 4.4, -4.0, pg[2] - 5.5)] + peg_pts + [(pg[0] - 4.4, 4.0, pg[2] - 5.5), (post[0] + 14, 2, ZC + 14)], w=0.5)
        else:
            body += band3d(Fr, [(post[0], -1.6, post[2]), (pg[0] - 4.4, -4.0, pg[2] - 5.5)] + peg_pts + [(pg[0] - 4.4, 4.0, pg[2] - 5.5), (post[0], 1.6, post[2])], w=0.5)
        if k == 0:
            a, b = Fr.w((post[0], 0, post[2])), Fr.w((post[0] + 14, 0, ZC + 14))
            body += C.arrow(a[0], a[1], b[0], b[1] - 1.0, w=0.5, hs=1.4)
        if k == 1:
            a, b = Fr.w((RX, -I["wheel_y0"] - 8, ZC)), Fr.w((RX, -I["wheel_y0"] - 34, ZC))
            body += C.arrow(a[0], a[1], b[0], b[1], w=0.5, hs=1.4)
        if k == 2:
            a, b = Fr.w((RX, -I["wheel_y0"] - 30, ZC)), Fr.w((RX, -I["wheel_y0"] - 10, ZC))
            body += C.arrow(a[0], a[1], b[0], b[1], w=0.5, hs=1.4)
        if k >= 3:
            rw = [i for i in it if i.name == "wheel_big_rear_R"][0]
            body += tyre(Fr, rw, RX, -I["wheel_y0"], r=I["big_r"] - 1.0)
            rl = [i for i in it if i.name == "wheel_big_rear_L"][0]
            body += tyre(Fr, rl, RX, I["wheel_y0"], r=I["big_r"] - 1.0, outward=1)
        if k == 4:
            a, b = Fr.w((post[0] + 14, 0, ZC + 14)), Fr.w((post[0], 0, post[2]))
            body += C.arrow(a[0], a[1], b[0], b[1] - 0.6, w=0.5, hs=1.4)
        body += f'<circle cx="{x + 3.6:.2f}" cy="{H - 3.4:.2f}" r="2.7" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.35"/>' + C.text(x + 3.6, H - 2.0, n, size=LAB, weight=800)
        body += C.text(x + 7.5, H - 2.0, tr(word), size=LAB, anchor="start", weight=600)
        if k < 4:
            body += C.arrow(x + fw - 2.6, H / 2 - 2, x + fw + 0.6, H / 2 - 2, w=0.5, hs=1.3, colour=C.MIST, halo=False)
    save("swap.svg", W, H, body, "The big-wheel swap in five pictures: 1, the long band lifted off the post of the hook collar; "
         "2, both back wheels pulled off; 3, a big wheel pushed onto each back skewer end; 4, a tyre in each groove; 5, the long "
         "band looped back over the post.", page=14, kind="try", step="big wheels 1-5",
         parts_in_state=["chassis", "skewer", "hook_collar", "wheel", "wheel_big"], parts_drawn=["chassis", "skewer", "hook_collar", "wheel", "wheel_big"],
         new_parts=[{"id": "wheel_big", "qty": 2}], arrows=[{"target": "hook_collar.hook_post", "tip_gap_mm": 0.6}], shows_answer=True,
         hides="after the reveal page")


ALL = ["bom", "guess_cards", "parts7", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9",
       "step10", "step11", "step12", "step13", "step14", "step15", "tick_row", "bars", "contrast", "swap_strip"]


def main():
    """all figures; with names on the command line only those (figures.json keeps the other entries)"""
    only = sys.argv[1:]
    for n in ALL:
        if not only or n in only:
            globals()[n]()
    if only and os.path.exists(F("figures.json")):
        old = [e for e in json.load(open(F("figures.json"))) if e["file"] not in {m["file"] for m in MAN}]
        man = old + MAN
        man.sort(key=lambda e: [m for m in ["bom.svg"]].count(e["file"]) * 0 + (e.get("page") or 0))
    else:
        man = MAN
    for e in man:      # manifest ids: the contract's printed parts only ("racer" = its printed parts; skewers and bands are bought)
        for k in ("parts_in_state", "parts_drawn"):
            if k in e:
                v = []
                for x in e[k]:
                    v += ["chassis", "hook_collar", "wheel"] if x == "racer" else ([] if x in ("skewer", "band") else [x])
                e[k] = list(dict.fromkeys(v))
    json.dump(man, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
