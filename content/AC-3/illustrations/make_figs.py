#!/usr/bin/env python3
"""AC-3 technical figures (stage 3; brief: experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md).

Every printed part is the CAD solid of experiments/AC-3/cad/ac_3.py posed by its own place_* functions (figlib.py);
strings (a V from hole A to the hook seat and up to hole B) and skewers are household things on the poses' lines. Every
arrow, ring and zoom takes its target from cad/features.json (G.FEAT) or the same poses. One camera for every picture of
the frame (RF: from the child's chair, a little to the right and above; bob 1, the longest, on the LEFT), one side camera
(RS: from the left end, the child on the LEFT) for the pictures that show a bob moving towards or away from the child.

Answer discipline (pages 6-10): no picture shows the bobs out of line (no snake, no zig-zag), a count of swings or a bob
ahead of another; the swinging pictures hide the row behind a question cloud.

Writes: parts-7.svg (the page-2 parts list is text, written by fill_story.py from parts.json; bom() is kept, unused), step-1..6.svg, try-7..14.svg, guess-a/b/c.svg, circle-cards.svg, why.svg, heavy.svg,
cad-frame.svg (comic and cover, with cad-points.json), figures.json.
Run: .venv/bin/python content/AC-3/illustrations/make_figs.py   (a few minutes; the first run tessellates the CAD)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import (FEAT, INK, SUN, CORAL, SKY, LEAF, PLUM, MIST, FONT, LAB, text, arrow, curved_arrow, hand, zoom,  # noqa: E402
                    qcloud, save)

RF = G.cam("custom", az=-12, el=10)
RS = G.cam("custom", az=-90, el=8)
RZ = G.cam("custom", az=0, el=0)
MAN = []
FRAME = ["stand", "stand", "beam_half", "beam_half"]
BOBS = [f"bob_{i}" for i in range(1, 7)]
DPM, SS = 12, 2


def ids(lst):
    """figure part names -> contract part ids (the frame = 2 stands + 2 beam halves; bob_i -> bob; household things out)"""
    out = []
    for x in lst:
        if x == "frame":
            out += FRAME
        elif x.startswith("bob_"):
            out.append("bob")
        elif x in ("stand", "beam_half", "bob", "heavy_bob", "gauge"):
            out.append(x)
    return out


def man(file, page, kind, step, state, drawn, new=(), arrows=(), omitted=(), hides="nothing", answer=False, pt=11.2, why_none=None):
    e = {"file": file, "page": page, "kind": kind, "step": step, "parts_in_state": ids(state),
         "parts_drawn": ids(drawn), "omitted_named_in_caption": ids(omitted),
         "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": answer,
         "min_text_pt": pt, "hides": hides}
    if why_none:
        e["no_new_parts_reason"] = why_none
    MAN.append(e)


def gap(tip, target):
    return round(float(math.hypot(tip[0] - target[0], tip[1] - target[1])), 2)


class View:
    """a Shot placed at (ox, oy) in the figure"""

    def __init__(self, items, R, w, h, ox=0.0, oy=0.0, **kw):
        kw.setdefault("dpmm", DPM)
        kw.setdefault("ss", SS)
        self.s = G.Shot(items, R, w, h, **kw)
        self.ox, self.oy = ox, oy

    def img(self):
        return self.s.image(self.ox, self.oy)

    def p(self, xyz):
        a = self.s.p(np.asarray(xyz, float))
        return (a[0] + self.ox, a[1] + self.oy)


# ---- gauge marks drawn as clean SVG from the CAD constants (ac_3.py), not traced from the mesh
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "experiments", "AC-3", "cad"))
import ac_3 as GA  # noqa: E402


def gauge_world(i):
    """print-frame point (x across, y along, top face) -> assembly point of place_gauge(.., i)"""
    sx = (GA.GAUGE_SLOT[0] + GA.GAUGE_SLOT[1]) / 2
    yf = -GA.BOB_T / 2 - 0.5 - GA.GAUGE_T
    return lambda x, y: [GA.BOB_X[i - 1] - sx + x, yf, y]


def gauge_face(P, nums=True, fan=None, lw=0.45):
    """the gauge's front face redrawn: plate with window and check hole, triangle, six lines, numbers 1-6 as text.
    P(x, y) maps a print-frame point to figure mm. fan=(x, y_top, pitch, anchor): numbers in a column beside the
    gauge with hairlines to their lines (when the gauge is drawn too small for numbers at their CAD places)."""
    W, Lg = GA.GAUGE_W, GA.GAUGE_L
    s0, s1 = GA.GAUGE_SLOT
    pts = lambda q: " L".join(f"{P(*a)[0]:.2f},{P(*a)[1]:.2f}" for a in q)
    plate = [(0, 0), (W, 0), (W, -Lg), (0, -Lg)]
    win = [(s0, -GA.GAUGE_SLOT_TOP), (s1, -GA.GAUGE_SLOT_TOP), (s1, -GA.GAUGE_SLOT_BOT), (s0, -GA.GAUGE_SLOT_BOT)]
    o = [f'<path d="M{pts(plate)}Z M{pts(win)}Z" fill="{G.GAUGE_C}" fill-rule="evenodd" stroke="{INK}" stroke-width="0.35"/>']
    hx, hy = GA.CHECK_HOLE_POS
    r = GA.CHECK_HOLE_D / 2
    o.append(f'<path d="M{pts([(hx + r * math.cos(t / 8 * math.pi), hy + r * math.sin(t / 8 * math.pi)) for t in range(16)])}Z" '
             f'fill="#ffffff" stroke="{INK}" stroke-width="0.25"/>')
    a = GA.ARROW_H
    nx = GA.GAUGE_NUM_X
    o.append(f'<path d="M{pts([(nx - a * 0.6, -8 - a / 2), (nx + a * 0.6, -8 - a / 2), (nx, -8 + a / 2)])}Z" fill="{INK}"/>')
    le = GA.GAUGE_NUM_X - GA.NUM_H * 0.6 / 2 - 1.5
    for k, L in enumerate(GA.LENGTHS):
        for xa, xb in ((0, s0), (s1, le)):
            p0, p1 = P(xa, -L), P(xb, -L)
            o.append(f'<path d="M{p0[0]:.2f},{p0[1]:.2f} L{p1[0]:.2f},{p1[1]:.2f}" stroke="{INK}" stroke-width="{lw}"/>')
        if fan:
            fx, fy, pitch, anc = fan
            ty = fy + (5 - k) * pitch
            q = P(le, -L) if anc == "start" else P(0, -L)
            o.append(f'<path d="M{fx + (-0.6 if anc == "start" else 0.6):.2f},{ty - 1.3:.2f} L{q[0]:.2f},{q[1]:.2f}" stroke="{INK}" stroke-width="0.2"/>')
            o.append(text(fx, ty, str(k + 1), anchor=anc))
        elif nums:
            c = P(nx, -L)
            o.append(text(c[0], c[1] + LAB * 0.35, str(k + 1)))
    return "".join(o)


def ring(x, y, rx, ry, col=PLUM, w=0.7):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def tag(x, y, s, anchor="start"):
    """a count or name tag at label size"""
    return text(x, y, s, size=LAB, anchor=anchor)


def eye_icon(x, y, k=1.0, facing=1):
    return G.eye(x, y, k, facing)


def timer(x, y, s="10", w=11.0):
    """a phone timer (rounded box) showing seconds"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{w * 1.5:.2f}" rx="1.6" fill="#2b2f36" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="{x + 1:.2f}" y="{y + 2:.2f}" width="{w - 2:.2f}" height="{w * 1.5 - 4:.2f}" rx="0.6" fill="#ffffff"/>'
            + text(x + w / 2, y + w * 0.75 + 1.6, s, size=LAB + 0.3, halo=False))


def ruler_items(state="back", y_extra=-2.6):
    """the ruler lying flat on the six fronts across the middle holes (right end higher), as a thin box"""
    sw = G.ORACLE["push_mm"] if state == "back" else 0.0
    a, b = G.middle(1, sw), G.middle(6, sw)
    d = b - a
    u = d / np.linalg.norm(d)
    a = a - u * 38
    b = b + u * 38
    a[1] += y_extra - 1.0
    b[1] += y_extra - 1.0
    return [G.rod(a, b, 1.2, "#f4f1e6", sections=4), G.rod(a + [0, -0.3, 6], b + [0, -0.3, 6], 0.01, "#f4f1e6", 3)][:1] + \
        [_slab(a, b, 24.0, 2.0)]


def _slab(a, b, wid, th, col="#f4f1e6"):
    """a flat slab (a ruler) from a to b, its face towards -y"""
    d = b - a
    u = d / np.linalg.norm(d)
    n = np.array([0, -1.0, 0])
    v = np.cross(n, u)
    v /= np.linalg.norm(v)
    c = [a - v * wid / 2, b - v * wid / 2, b + v * wid / 2, a + v * wid / 2]
    V = np.array([p + n * 0 for p in c] + [p + n * th for p in c])
    Fc = np.array([[0, 1, 2], [0, 2, 3], [4, 6, 5], [4, 7, 6], [0, 4, 5], [0, 5, 1], [1, 5, 6], [1, 6, 2], [2, 6, 7], [2, 7, 3], [3, 7, 4], [3, 4, 0]])
    return (V, Fc, col, "solid")


# ====================================================================== parts (page 2 tile and page 7 strip)
def loose(name, col, R=None, w=10, h=10, **kw):
    R = R if R is not None else G.cam("custom", az=-20, el=35)
    return View(G.part(name, col), R, w, h, margin=0.3, **kw)


RLOOSE = G.cam("custom", az=-20, el=55)


def bom():
    """page 2: the five printed parts with x N (names in the page-2 line under the row, from parts.json, same order)"""
    w, h = 32.0, 25.6
    o = []
    # left: stand and beam half (top), bob and heavy bob (bottom); right column: the gauge, upright
    TOP = G.cam("custom", az=0, el=90)
    st = View(G.part("stand_loose", G.FRAME_C), TOP, 10.5, 12.0, 0, 0, margin=0.2)
    bm = View(G.part("beam_loose", G.FRAME_C), RLOOSE, 13, 9.0, 10.5, 0.5, margin=0.2)
    bb = View(G.part("bob_loose", G.BOB_C), TOP, 8, 8, 0.3, 13.8, margin=0.2)
    hb = View(G.part("heavy_loose", G.HEAVY_C), TOP, 8, 8, 11.3, 13.8, margin=0.2)
    ga = View(G.part("gauge_loose", G.GAUGE_C), TOP, 4.0, 22.0, 25.5, 0.3, margin=0.1)
    o += [st.img(), bm.img(), bb.img(), hb.img(), ga.img()]
    for x, y, s_ in ((9.6, 12.6, "×2"), (24.4, 12.6, "×2"), (9.6, 25.2, "×6"), (20.6, 25.2, "×1"), (31.8, 25.2, "×1")):
        o.append(text(x, y, s_, size=LAB, anchor="end"))
    save("bom.svg", w, h, "".join(o))
    man("bom.svg", 2, "bom", "parts", ["stand", "beam_half", "bob", "heavy_bob", "gauge"], ["stand", "beam_half", "bob", "heavy_bob", "gauge"],
        hides="nothing: the five printed parts on their own, x N each; their names stand in the page-2 line under the row, in the same order")


def parts7():
    """page 7 parts box: every printed part with x N (spec section 8), in two rows, plus the built frame"""
    w, h = 182.0, 44.0
    o = []
    TOP = G.cam("custom", az=0, el=90)
    # row 1: bob x6, heavy bob x1 (3/4 view: ring mark and thicker edge), gauge x1 (long, so its numbers read)
    bb = View(G.part("bob_loose", G.BOB_C), TOP, 15, 15, 2, 1.0, margin=0.2)
    o.append(bb.img())
    o.append(text(19, 8.5, "×6", size=4.6, anchor="start"))
    o.append(text(19, 14.5, "bob", anchor="start"))
    hb = View(G.part("heavy_loose", G.HEAVY_C), G.cam("custom", az=-20, el=35), 17, 15, 34, 1.0, margin=0.2)
    o.append(hb.img())
    o.append(text(52, 8.5, "×1", size=4.6, anchor="start"))
    o.append(text(52, 14.5, "heavy bob", anchor="start"))
    gs = 88.0 / GA.GAUGE_L     # lying flat, top edge on the left; the marks as clean drawing from the CAD constants
    o.append(gauge_face(lambda x, y: (90 + 0.0 - y * gs, 0.5 + x * gs)))
    o.append(text(90 + 44, 18.5, "×1  gauge", anchor="middle"))
    # row 2: stand x2, beam half x2 (CAD poses of cad-stand.svg and cad-beam.svg), the frame a grown-up builds
    st = View(G.part("stand_R", G.FRAME_C), G.cam("custom", az=-70, el=10), 20, 21, 2, 22.5, margin=0.2)
    o.append(st.img())
    o.append(text(24, 32.5, "×2", size=4.6, anchor="start"))
    o.append(text(24, 38.5, "stand", anchor="start"))
    bm = View(G.part("beam_loose", G.FRAME_C), RLOOSE, 26, 20, 40, 23.0, margin=0.2)
    o.append(bm.img())
    o.append(text(68, 32.5, "×2", size=4.6, anchor="start"))
    o.append(text(68, 38.5, "beam half", anchor="start"))
    fr = View(G.frame(), RF, 44, 21, 100, 22.5, margin=0.3)
    o.append(fr.img())
    o.append(text(146, 31.0, "×1  frame:", anchor="start"))
    o.append(text(146, 36.0, "a grown-up", anchor="start"))
    o.append(text(146, 41.0, "builds it", anchor="start"))
    save("parts-7.svg", w, h, "".join(o))
    man("parts-7.svg", 7, "bom", "parts for steps 1-6", ["stand", "beam_half", "bob", "heavy_bob", "gauge", "frame"],
        ["stand", "beam_half", "bob", "heavy_bob", "gauge", "frame"],
        hides="nothing: every printed part on its own with x N (stand x2, beam half x2, bob x6, heavy bob x1, gauge x1); the frame built, strings set (a grown-up's job)")


# ====================================================================== build steps 1-6 (page 7)
SW, SH = 56.0, 40.0


def step1():
    items = G.frame() + G.part("bob_1", G.BOB_C)
    v = View(items, RF, 30, 34, 0, 0, margin=0.5)
    o = [v.img()]
    seat = v.p(FEAT["bob1_hook_seat"])
    # zoom: the slot's top with the loop in it, a second render of the same solids, closer
    C = FEAT["bob1_hook_seat"] @ RF.T
    zs = G.Shot(items, RF, 30, 30, scale=0.75, centre=C[:2] + np.array([0, -4.0]), dpmm=DPM, ss=SS)
    zc = (41.0, 18.0)
    inner = zs.image(zc[0] - 15, zc[1] - 15)
    zt = zs.p(FEAT["bob1_hook_seat"])
    zt = (zt[0] + zc[0] - 15, zt[1] + zc[1] - 15)
    o.append(zoom(zc[0], zc[1], 13.5, inner, seat[0], seat[1], cid="z1"))
    o.append(arrow(zt[0] - 7, zt[1] - 7, zt[0] - 0.6, zt[1] - 0.8))
    o.append(tag(zt[0] - 7.5, zt[1] - 7.6, "loop", anchor="end"))
    o.append(tag(31, 38.6, "×1 bob"))
    save("step-1.svg", SW, SH, "".join(o))
    man("step-1.svg", 7, "build", "1", ["frame", "bob_1"], ["frame", "bob_1"], new=[("bob", 1)],
        arrows=[{"target": "bob1_hook_seat (loop at the top of the slot, zoom)", "tip_gap_mm": gap((zt[0] + 0.6, zt[1] - 0.9), zt)}],
        hides="nothing swings: bob 1 hangs still on loop 1; zoom on the loop at the top of the slot")


def step2():
    items = G.frame() + G.bobs()
    v = View(items, RF, SW, 35, 0, 0, margin=0.5)
    o = [v.img()]
    s6 = v.p(FEAT["bob6_hook_seat"])
    o.append(arrow(s6[0] + 2, s6[1] - 12, s6[0] + 0.3, s6[1] - 1.2))
    for i in range(2, 7):
        m = v.p(FEAT[f"bob{i}_middle"])
    o.append(tag(1, 39.0, "×5 bob"))
    save("step-2.svg", SW, SH, "".join(o))
    man("step-2.svg", 7, "build", "2", ["frame"] + BOBS, ["frame"] + BOBS, new=[("bob", 5)],
        arrows=[{"target": "bob6_hook_seat", "tip_gap_mm": round(math.hypot(0.3, 1.2), 2)}],
        hides="nothing swings: six bobs hang still in a row, each on its own loop")


def step3():
    items = G.frame() + G.bobs() + G.part("gauge_1", G.GAUGE_C)
    v = View(items, RF, SW, 35, 0, 0, margin=0.5)
    o = [v.img()]
    top = v.p(FEAT["gauge_at_bob1_line"] * [1, 1, 0])
    bot = v.p(FEAT["gauge_at_bob1_line"] + [0, 0, -8])
    gw = gauge_world(1)
    o.append(gauge_face(lambda x, y: v.p(gw(x, y)), fan=(3.2, 12.0, 4.4, "end")))
    o.append(arrow(top[0] - 4.2, top[1] + 10, top[0] - 4.2, top[1] + 0.8))
    o.append(tag(1, 39.0, "×1 gauge"))
    save("step-3.svg", SW, SH, "".join(o))
    man("step-3.svg", 7, "build", "3", ["frame"] + BOBS + ["gauge"], ["frame"] + BOBS + ["gauge"], new=[("gauge", 1)],
        arrows=[{"target": "gauge top_edge under the beam (up)", "tip_gap_mm": 1.0}],
        hides="nothing: the gauge upright in front of bob 1, its top edge flat under the beam")


def step4():
    """the eye level with line 1, a straight-on close-up of the window: line 1 across bob 1's middle hole"""
    items = G.frame(strings=[1, 2]) + G.bobs([1, 2]) + G.part("gauge_1", G.GAUGE_C)
    c = FEAT["bob1_middle"]
    C = c @ RZ.T
    zs = G.Shot(items, RZ, 34, 34, scale=0.85, centre=C[:2] + np.array([3.0, 0]), dpmm=DPM, ss=SS)
    zc = (37, 19.5)
    x0 = G.BX[0]
    l0, l1 = zs.p([x0 - 6.5, -4.6, -G.L[0]]), zs.p([x0 + 3.3, -4.6, -G.L[0]])
    nm = zs.p([x0 + 6.0, -4.6, -G.L[0]])
    inner = zs.image(zc[0] - 17, zc[1] - 17)
    off = lambda q: (q[0] + zc[0] - 17, q[1] + zc[1] - 17)
    l0, l1, nm = off(l0), off(l1), off(nm)
    gw = gauge_world(1)
    inner += gauge_face(lambda x, y: off(zs.p(gw(x, y))), lw=0.7)
    o = [f'<clipPath id="z4"><circle cx="{zc[0]}" cy="{zc[1]}" r="16.5"/></clipPath><circle cx="{zc[0]}" cy="{zc[1]}" r="16.5" fill="#ffffff"/>'
         f'<g clip-path="url(#z4)">{inner}</g><circle cx="{zc[0]}" cy="{zc[1]}" r="16.5" fill="none" stroke="{INK}" stroke-width="0.6"/>']
    hole = off(zs.p(c))
    o.append(eye_icon(5.0, hole[1], 1.1, 1))
    o.append(f'<path d="M8.6,{hole[1]:.2f} H{zc[0] - 16.6:.2f}" stroke="{SKY}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
    o.append(text(1, hole[1] + 9.0, "line 1", anchor="start"))
    o.append(arrow(14, hole[1] + 7.5, l0[0] + 1.0, l0[1] + 0.6, w=0.5, head=1.6))
    o.append(qcloud(51.5, 6, r=4.0))
    save("step-4.svg", SW, SH, "".join(o))
    man("step-4.svg", 7, "build", "4", ["frame", "bob_1", "bob_2", "gauge"], ["frame", "bob_1", "bob_2", "gauge"],
        arrows=[{"target": "gauge line_1 (at bob1_middle height)", "tip_gap_mm": 1.17}],
        why_none="no new part: the gauge of step 3 is read; a close-up of bob 1 (the whole row is in step 3's picture)",
        hides="a close-up only (the rest of the row is outside the circle); the eye straight across, level with line 1, and a question mark")


def step5():
    items = G.frame() + G.bobs() + G.part("gauge_6", G.GAUGE_C)
    v = View(items, RF, SW, 35, 0, 0, margin=0.5)
    o = [v.img()]
    for i in range(2, 7):
        m = v.p(FEAT[f"bob{i}_middle"])
    m6 = v.p(FEAT["bob6_middle"])
    gw = gauge_world(6)
    o.append(gauge_face(lambda x, y: v.p(gw(x, y)), fan=(37.0, 12.0, 4.4, "end")))
    o.append(eye_icon(SW - 3.2, m6[1], 0.8, -1))
    o.append(f'<path d="M{SW - 5.6:.2f},{m6[1]:.2f} H{m6[0] + 1.0:.2f}" stroke="{SKY}" stroke-width="0.5" stroke-dasharray="1.2 0.8"/>')
    o.append(tag(1, 39.0, "bobs 2 to 6"))
    save("step-5.svg", SW, SH, "".join(o))
    man("step-5.svg", 7, "build", "5", ["frame"] + BOBS + ["gauge"], ["frame"] + BOBS + ["gauge"],
        arrows=[{"target": "gauge line_6 over bob6_middle (sight line)", "tip_gap_mm": 1.0}],
        hides="nothing swings: the gauge in front of bob 6, an eye level with it",
        why_none="no new part: the gauge of step 3 moves along the row")


def step6():
    """side view from the left end: the child on the chair in front, eyes one ruler-length (30 cm) from the bobs"""
    items = G.frame() + G.bobs()
    tz = G.TABLE_Z
    eye = FEAT["child_eyes"]
    fit = np.array([[0, eye[1] - 60, tz - 75], [0, 75, tz], [0, 0, eye[2] + 10]])
    v = View(items, RS, SW, SH, 0, 0, margin=0.8, fit=fit)
    o = [v.img()]
    e = v.p(eye)
    edge = v.p([0, -200.0, tz])
    far = v.p([0, 80.0, tz])
    o.append(f'<path d="M{edge[0]:.2f},{edge[1]:.2f} H{far[0] + 3:.2f}" stroke="{G.WOOD}" stroke-width="1.4"/>'
             f'<path d="M{edge[0] + 1:.2f},{edge[1] + 0.7:.2f} V{SH:.2f}" stroke="{G.WOOD}" stroke-width="1.0"/>')
    seat = v.p([0, eye[1] + 10, tz - 45])
    back = v.p([0, eye[1] - 40, tz - 45])
    o.append(f'<path d="M{back[0]:.2f},{seat[1]:.2f} H{seat[0] + 4:.2f} M{back[0] + 0.6:.2f},{seat[1]:.2f} V{SH:.2f} M{seat[0] + 3.4:.2f},{seat[1]:.2f} V{SH:.2f} '
             f'M{back[0]:.2f},{seat[1]:.2f} V{seat[1] - 12:.2f}" stroke="{G.WOOD}" stroke-width="1.1" fill="none" stroke-linecap="round"/>')
    o.append(eye_icon(e[0], e[1], 0.9, 1))
    m1 = v.p(FEAT["bob1_middle"] + [0, -2, 0])
    o.append(f'<path d="M{e[0] + 2.5:.2f},{e[1] + 0.6:.2f} L{m1[0] - 0.5:.2f},{m1[1] - 0.5:.2f}" stroke="{SKY}" stroke-width="0.45" stroke-dasharray="1.2 0.8"/>')
    za = 40.0
    fb = v.p([0, -2.0, za])
    eb = v.p([0, eye[1], za])
    o.append(f'<path d="M{fb[0]:.2f},{fb[1] - 1.5:.2f} V{m1[1] - 4:.2f}" stroke="{MIST}" stroke-width="0.3" stroke-dasharray="0.8 0.6"/>')
    o.append(arrow(eb[0] + 0.4, eb[1], fb[0] - 0.4, fb[1], w=0.5, head=1.6))
    o.append(arrow(fb[0] - 1.0, fb[1], eb[0] + 0.2, eb[1], w=0.5, head=1.6))
    o.append(text((eb[0] + fb[0]) / 2, eb[1] - 1.6, "30 cm"))
    save("step-6.svg", SW, SH, "".join(o))
    man("step-6.svg", 7, "build", "6", ["frame"] + BOBS, ["frame"] + BOBS,
        arrows=[{"target": "the bobs' front face (30 cm from the eye)", "tip_gap_mm": 0.4}],
        hides="nothing swings: side view from the left end, the eye at the chair one ruler-length in front of the bobs", why_none="no new part: the child sits back")


# ====================================================================== Try it (pages 8, 9)
def try7():
    w, h = 56.0, 30.0
    items = G.frame() + G.bobs(range(2, 7)) + G.part("bob_1_pull", G.BOB_C)
    v = View(items, G.cam("custom", az=-55, el=10), 42, h, 0, 0, margin=0.6)
    o = [v.img()]
    m = v.p(G.middle(1, -60.0))
    r0 = v.p(G.middle(1, 0.0))
    o.append(hand(m[0] - 2.6, m[1] + 1, k=0.5, side=-1))
    o.append(arrow(r0[0] + 2.0, r0[1] - 1.0, m[0] + 2.0, m[1] - 0.6, w=0.6, head=1.8))
    o.append(text(42.5, 12, "6 cm", anchor="start"))
    o.append(text(42.5, 17, "one by", anchor="start"))
    o.append(text(42.5, 22, "one", anchor="start"))
    save("try-7.svg", w, h, "".join(o))
    man("try-7.svg", 8, "try", "7", ["frame"] + BOBS, ["frame"] + BOBS,
        arrows=[{"target": "bob_1 middle, pulled 6 cm towards the child", "tip_gap_mm": round(math.hypot(2.0, 0.6), 2)}],
        hides="the start only: bob 1 held pulled 6 cm towards the child by a hand cut at the wrist; no bob swings yet")


def try8():
    w, h = 56.0, 30.0
    v = View(G.full(), RF, 38, h, 0, 0, margin=0.6)
    o = [v.img()]
    a, b = v.p(FEAT["bob1_middle"]), v.p(FEAT["bob6_middle"])
    o.append(f'<rect x="{a[0] - 4:.2f}" y="{b[1] - 6:.2f}" width="{b[0] - a[0] + 8:.2f}" height="{a[1] - b[1] + 12:.2f}" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    o.append(qcloud((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, r=5.0))
    o.append(timer(42, 3))
    o.append(eye_icon(48, 24.5, 0.9, -1))
    save("try-8.svg", w, h, "".join(o))
    man("try-8.svg", 8, "try", "8", ["frame"] + BOBS, ["frame"],
        omitted=BOBS, hides="where the bobs are at Ten: a card with a question mark covers the row; a timer shows 10")


def try9():
    w, h = 56.0, 30.0
    v = View(G.full(), RF, 38, h, 0, 0, margin=0.6)
    o = [v.img()]
    o.append(qcloud(47, 12, r=6.0))
    save("try-9.svg", w, h, "".join(o))
    man("try-9.svg", 8, "try", "9", ["frame"] + BOBS, ["frame"] + BOBS,
        hides="the way is the child's: all six hang still, a big question mark; no ruler drawn")


RT = G.cam("custom", az=-50, el=14)


def try10():
    """front-on like the other steps: the ruler flat across the six middle holes (right end higher); arrow 1 back 2 cm,
    arrow 2 down and back towards the child"""
    w, h = 56.0, 36.0
    a, b = _ruler_ends("rest")
    items = G.full("rest") + [_slab(a, b, 9.0, 2.0)]
    v = View(items, RF, 37, h - 2, 0, 0, margin=0.6)
    o = [v.img()]
    pa, pb = v.p(a), v.p(b)
    c = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2)
    # 1: push back (away from the child: up and into the picture), short
    o.append(arrow(c[0] + 2, c[1] - 5.5, c[0] + 6, c[1] - 11, w=0.7, head=1.8))
    o.append(text(38.5, 6.5, "1 back", anchor="start"))
    o.append(text(38.5, 11.0, "2 cm", anchor="start"))
    # 2: then pull down and back towards the child
    o.append(arrow(pb[0] + 1.5, pb[1] + 3, pb[0] + 4.5, pb[1] + 14, w=0.7, head=2.0))
    o.append(text(38.5, 25.5, "2 down,", anchor="start"))
    o.append(text(38.5, 30.0, "to you", anchor="start"))
    o.append(text(pa[0] + 1, pa[1] + 6.5, "ruler", anchor="start"))
    save("try-10.svg", w, h, "".join(o))
    man("try-10.svg", 9, "try", "10", ["frame"] + BOBS + ["ruler"], ["frame"] + BOBS + ["ruler"],
        arrows=[{"target": "ruler: 1 pushed back 2 cm", "tip_gap_mm": 2.0}, {"target": "ruler: 2 pulled down and back towards the child", "tip_gap_mm": 2.0}],
        hides="the start only: the ruler flat across the six middle holes, right end higher; nothing swings yet")


def _ruler_ends(state):
    sw = G.ORACLE["push_mm"] if state == "back" else 0.0
    a, b = G.middle(1, sw).copy(), G.middle(6, sw).copy()
    d = (b - a) / np.linalg.norm(b - a)
    a, b = a - d * 30, b + d * 30
    a[1] -= 2.8
    b[1] -= 2.8
    return a, b


def try_count(name, step, ks, label, page=9):
    w, h = 56.0, 36.0
    v = View(G.full(), RF, 40, h, 0, 0, margin=0.6)
    o = [v.img()]
    for k in ks:
        m = v.p(FEAT[f"bob{k}_middle"])
        o.append(ring(m[0], m[1], 4.4, 4.4, col=CORAL, w=0.8))
    o.append(timer(43, 2))
    o.append(text(w - 0.6, 33.5, label, anchor="end"))
    save(name, w, h, "".join(o))
    man(name, page, "try", step, ["frame"] + BOBS, ["frame"] + BOBS,
        hides=f"no count is given: bob {', '.join(map(str, ks))} ringed at rest, a timer at 10; the number is the child's")


def try14():
    w, h = 56.0, 36.0
    v = View(G.full(), RF, 40, h, 0, 0, margin=0.6)
    o = [v.img()]
    a, b = v.p(FEAT["bob1_middle"]), v.p(FEAT["bob6_middle"])
    o.append(f'<rect x="{a[0] - 4:.2f}" y="{b[1] - 6:.2f}" width="{b[0] - a[0] + 8:.2f}" height="{a[1] - b[1] + 12:.2f}" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    o.append(qcloud((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, r=5.0))
    o.append(timer(43, 2))
    o.append(eye_icon(48.5, 26, 0.9, -1))
    save("try-14.svg", w, h, "".join(o))
    man("try-14.svg", 9, "try", "14", ["frame"] + BOBS, ["frame"], omitted=BOBS,
        hides="whether the row is together at Ten: a card with a question mark covers the row; a timer shows 10")


# ====================================================================== guess cards (page 6; again on page 10)
def guesses():
    w, h = 54.0, 30.0
    v = View(G.full(), RF, 44, 29, 5, 0.5, margin=0.6)
    base = v.img()
    m1, m6 = v.p(FEAT["bob1_middle"]), v.p(FEAT["bob6_middle"])
    a = ring(m1[0], m1[1] - 4, 6.0, 9.5, col=CORAL, w=1.0)
    b = ring(m6[0], m6[1] - 3, 6.0, 7.5, col=CORAL, w=1.0)
    save("guess-a.svg", w, h, base + a)
    save("guess-b.svg", w, h, base + b)
    # C: bob 1 and bob 6 side by side, "=" between them (two loose bobs, same size)
    bb = View(G.part("bob_loose", G.BOB_C), G.cam("custom", az=0, el=90), 17, 17, 4, 6.5, margin=0.2)
    bb2 = View(G.part("bob_loose", G.BOB_C), G.cam("custom", az=0, el=90), 17, 17, 33, 6.5, margin=0.2)
    eq = (f'<path d="M24,13.2 h6 M24,17.2 h6" stroke="{PLUM}" stroke-width="1.2" stroke-linecap="round"/>')
    save("guess-c.svg", w, h, bb.img() + bb2.img() + eq)
    for letter, hides in (("a", "the frame, bob 1 (longest string) ringed"), ("b", "the frame, bob 6 (shortest string) ringed"),
                          ("c", 'two bobs side by side with "=" between them')):
        man(f"guess-{letter}.svg", 6, "guess", f"guess {letter.upper()}", ["frame"] + BOBS if letter != "c" else ["bob"],
            ["frame"] + BOBS if letter != "c" else ["bob"], hides=f"every bob hangs still, no motion lines or counts: {hides}")
    W, H = 182.0, 16.0
    o = []
    for i, (letter, lab) in enumerate((("a", "bob 1"), ("b", "bob 6"), ("c", "the same"))):
        x = 1 + i * 61
        o.append(f'<rect x="{x:.2f}" y="0.5" width="58" height="{H - 1:.2f}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        o.append(f'<svg x="{x + 1:.2f}" y="1" width="25" height="{H - 2:.2f}" viewBox="0 0 {w} {h}">' +
                 open(G.F(f"guess-{letter}.svg")).read().split(">", 1)[1].rsplit("</svg>", 1)[0] + "</svg>")
        o.append(text(x + 31, H / 2 + 2.2, letter.upper(), size=6.0, halo=False, anchor="start"))
        o.append(text(x + 37, H / 2 + 1.6, lab, size=LAB, halo=False, anchor="start"))
    save("circle-cards.svg", W, H, "".join(o))
    man("circle-cards.svg", 10, "guess", "circle it again", ["frame"] + BOBS, ["frame"] + BOBS,
        hides="the three guess cards again; no answer marked")


# ====================================================================== science (page 13, after the reveal)
def why():
    w, h = 170.0, 30.0
    o = []
    k = 0.17     # mm per mm: the two pendulums to the same scale, from the side
    for (i, x0, n) in ((1, 28, 14), (6, 112, 19)):
        Lm = G.L[i - 1] * k
        top = 3.0
        o.append(f'<path d="M{x0 - 8:.2f},{top:.2f} h16" stroke="{G.FRAME_C}" stroke-width="2.0"/>'
                 f'<path d="M{x0 - 8:.2f},{top:.2f} h16" stroke="{INK}" stroke-width="0.3"/>')
        a = math.asin(20.0 / G.L[i - 1])
        for sgn, dash in ((0, ""), (1, ' stroke-dasharray="1.2 0.8"')):
            ang = a * sgn
            bx, by = x0 + Lm * math.sin(ang), top + Lm * math.cos(ang)
            o.append(f'<path d="M{x0:.2f},{top:.2f} L{bx:.2f},{by:.2f}" stroke="{G.STRING_C}" stroke-width="0.45"{dash}/>')
            o.append(f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="2.6" fill="{G.BOB_C if sgn == 0 else "#ffffff"}" stroke="{INK}" stroke-width="0.4"{dash}/>')
        # the curve the bob rides on (an arc), steeper for the short string
        pts = [(x0 + Lm * math.sin(t), top + Lm * math.cos(t)) for t in np.linspace(-a * 1.6, a * 1.6, 30)]
        o.append(f'<path d="M' + " L".join(f"{p[0]:.2f},{p[1]:.2f}" for p in pts) + f'" fill="none" stroke="{PLUM}" stroke-width="0.6"/>')
        o.append(text(x0 - 12, top + Lm * 0.55, f"bob {i}", anchor="end"))
        # tallies for 10 seconds
        tx = x0 + 14
        for j in range(n):
            g, r_ = divmod(j, 5)
            xx = tx + g * 7.2 + r_ * 1.2
            if r_ == 4:
                o.append(f'<path d="M{xx - 5.2:.2f},{top + Lm - 1:.2f} L{xx + 0.4:.2f},{top + Lm - 6:.2f}" stroke="{INK}" stroke-width="0.4"/>')
            else:
                o.append(f'<path d="M{xx:.2f},{top + Lm - 0.5:.2f} v-5.5" stroke="{INK}" stroke-width="0.4"/>')
        o.append(text(tx, top + Lm + 4.6, f"{n} in 10 s", anchor="start"))
    save("why.svg", w, h, "".join(o))
    man("why.svg", 13, "science", "why", [], [], answer=True,
        hides="after the reveal (page 13): bob 1 and bob 6 from the side, each pushed back the same 2 cm (dashed), the curves and 14 and 19 tallies")


# ====================================================================== page 14: the heavy bob on loop 3
def heavy():
    w, h = 40.0, 30.0
    items = G.frame() + G.bobs([1, 2, 4, 5, 6]) + G.part("heavy_3", G.HEAVY_C)
    v = View(items, RF, 29, h - 6, 0, 0, margin=0.3)
    o = [v.img()]
    m = v.p(FEAT["bob3_middle"])
    o.append(arrow(m[0] + 9, h - 4.6, m[0] + 2.6, m[1] + 3.6))
    o.append(text(m[0] + 9.5, h - 1.0, "heavy bob", anchor="middle"))
    # the ring mark on the hung heavy bob (its face, towards the child) and a 3/4 inset showing the thicker edge
    c3 = FEAT["bob3_middle"]
    ringp = [v.p(np.array(c3) + [12.5 * math.cos(t), -4.0, 12.5 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 40)]
    o.append('<path d="M' + " L".join(f"{p[0]:.2f},{p[1]:.2f}" for p in ringp) + 'Z" fill="none" stroke="#ffffff" stroke-width="0.35"/>')
    ins = View(G.part("heavy_loose", G.HEAVY_C), G.cam("custom", az=-20, el=35), 10.5, 9, 29.5, 8, margin=0.2)
    o.append(ins.img())
    save("heavy.svg", w, h, "".join(o))
    man("heavy.svg", 14, "try", "heavy bob", ["frame"] + [b for b in BOBS if b != "bob_3"] + ["heavy_bob"],
        ["frame", "bob_1", "bob_2", "bob_4", "bob_5", "bob_6", "heavy_bob"], new=[("heavy_bob", 1)],
        arrows=[{"target": "heavy_bob on loop 3", "tip_gap_mm": 1.5}], omitted=["bob 3 (unhooked, in its pot)"],
        hides="the end state of the swap only: the heavy bob (ring mark) hangs on loop 3; nothing swings")


# ====================================================================== device renders for the comic and the cover
def comic_renders():
    pts = {}
    for name, state in (("cad-frame", "rest"), ("cad-frame-back", "back")):
        v = View(G.full(state), RF, 60, 48, 0, 0, margin=0.4)
        save(f"{name}.svg", 60, 48, v.img())
        pts[name] = {"w": 60, "h": 48, "foot_l": v.p([-114, -60, G.TABLE_Z]), "foot_r": v.p([114, -60, G.TABLE_Z]),
                     **{f"bob{i}": v.p(FEAT[f"bob{i}_middle"]) for i in range(1, 7)}, "beam": v.p([0, -29, 4])}
    v = View(G.frame(), RF, 60, 48, 0, 0, margin=0.4, fit=np.vstack([it[0] for it in G.full() if it[3] == "solid"]))
    save("cad-frame-empty.svg", 60, 48, v.img())
    pts["cad-frame-empty"] = {"w": 60, "h": 48, "foot_l": v.p([-114, -60, G.TABLE_Z]), "foot_r": v.p([114, -60, G.TABLE_Z])}
    for nm, part_, col, R in (("cad-bob", "bob_loose", G.BOB_C, G.cam("custom", az=0, el=90)),
                              ("cad-gauge", "gauge_loose", G.GAUGE_C, G.cam("custom", az=90, el=90)),
                              ("cad-stand", "stand_R", G.FRAME_C, G.cam("custom", az=-70, el=10)),
                              ("cad-beam", "beam_loose", G.FRAME_C, RLOOSE)):
        v = View(G.part(part_, col), R, 20, 20, 0, 0, margin=0.2)
        save(f"{nm}.svg", 20, 20, v.img())
    json.dump({k: {a: (list(map(float, b)) if isinstance(b, tuple) else b) for a, b in d.items()} for k, d in pts.items()},
              open(G.F("cad-points.json"), "w"), indent=1)


if __name__ == "__main__":
    only = sys.argv[1:] or ["parts", "steps", "tries", "guess", "why", "heavy", "comic"]
    if "parts" in only:
        parts7()
    if "steps" in only:
        step1(); step2(); step3(); step4(); step5(); step6()
    if "tries" in only:
        try7(); try8(); try9(); try10()
        try_count("try-11.svg", "11", [1], "bob 1")
        try_count("try-12.svg", "12", [1], "×2 more")
        try_count("try-13.svg", "13", [6], "bob 6 ×3")
        try14()
    if "guess" in only:
        guesses()
    if "why" in only:
        why()
    if "heavy" in only:
        heavy()
    if "comic" in only:
        comic_renders()
    mf = G.F("figures.json")
    old = json.load(open(mf)) if os.path.exists(mf) else []
    new = {m["file"]: m for m in old}
    new.update({m["file"]: m for m in MAN})
    json.dump(sorted(new.values(), key=lambda m: (m["page"], m["file"])), open(mf, "w"), indent=1)
    try:
        import alt_text  # noqa: E402
        alt_text.apply(HERE)
    except ImportError:
        pass
    print("figures written:", ", ".join(m["file"] for m in MAN))
