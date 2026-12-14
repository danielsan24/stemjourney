#!/usr/bin/env python3
"""AC-2 technical figures (stage 3; brief: experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md).

Every printed part drawn is the CAD mesh (cad/out/board.stl, bridge.stl) put back in the assembly frame by the inverse of
ac_2.py's to_print() (figlib.mesh); the bridge stands in its slot at assembly_poses in_slot_<n>.ridge_x; the band is
hooked round the post necks at the seat (oracle band_seat_foot_mm) and lies in the bridge's groove (CREST). Every
arrow, ring and zoom takes its target from cad/features.json (figlib.FEAT). The board is always seen from the child's
side (-y), the start post on the LEFT (rule 9): RV for the board pictures, RSIDE (a low view) for steps 7 and 8.
Every post shows its root rib (in the board mesh, features post_*_rib), on the bridge side, between the band's strands.

Answer discipline (pages 6-10): no note sign, no wiggle line, no circled card cell; a '?' by an ear on pluck steps.

Writes: bom.svg, parts-strip.svg, step-1..5.svg, try-6..20.svg, guess-higher/same/lower.svg, tick-cards.svg, why.svg,
cad-*.svg (comic renders) + cad-points.json, figures.json.
Run: .venv/bin/python content/AC-2/illustrations/make_figs.py
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import (FEAT, INK, SUN, CORAL, SKY, LEAF, PLUM, MIST, ORANGE, FONT, LAB, SKIN, BAND,  # noqa: E402
                    text, arrow, curved_arrow, hand, zoom, qcloud, save)

RV = G.cam("custom", az=-8, el=34)
RSIDE = G.cam("custom", az=-4, el=9)
RCOMIC = G.cam("custom", az=172, el=30)     # the comic: seen from the far side, the children behind the board on its number side
MAN = []
BOARD, BRIDGE, BANDP, BOXP = "board", "bridge", "rubber_band", "empty_box"
WJ = "⁠"
# tools/l10n.py sees this constant and re-runs this script in its mirror with env L10N_LABELS = JSON {English label:
# translated label} before it swaps the SVG text. Only geometry that depends on the words reads it (tick-card and why
# label placement, the activity tick row and answer label); with no map every figure is byte-identical to the English.
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    """the translated label, or s itself (English)"""
    t = _TR.get(s)
    return t if t and t != s else s


def two_lines(s):
    """True when the translation of s breaks onto two lines ('|'); tools/l10n.swap_labels centres them on y, lh = 1.18 size"""
    return "|" in tr(s)


def man(file, page, kind, step, state, drawn, new=(), arrows=(), omitted=(), hides="nothing", answer=False, pt=11.2, why_none=None):
    e = {"file": file, "page": page, "kind": kind, "step": step, "parts_in_state": list(state),
         "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
         "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": answer,
         "min_text_pt": pt, "hides": hides}
    if why_none:
        e["no_new_parts_reason"] = why_none
    MAN.append(e)


def gap(tip, target):
    return round(float(math.hypot(tip[0] - target[0], tip[1] - target[1])), 2)


def badge(x, y, s, col=INK, w=None, h=5.4, fill="#ffffff", sw=0.45):
    w = w or max(7.0, len(s) * 2.6 + 2.4)
    return (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
            + text(x, y + LAB * 0.36, s, halo=False, fill=col))


def strip_label(items, x=0.8, y=4.2):
    """the parts-for-this-step strip: '×N name' at the top-left of a step picture"""
    return text(x, y, "  ".join(f"×{n} {nm}" for n, nm in items), anchor="start")


def grownup_mark(x, y):
    x = max(x, 3.6)
    """the grown-up mark: a sun triangle with '!' and the word grown-up"""
    return (f'<path d="M{x:.2f},{y - 4.4:.2f} l3.0,5.2 h-6.0 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4" stroke-linejoin="round"/>'
            f'<path d="M{x:.2f},{y - 2.9:.2f} v2.0" stroke="{INK}" stroke-width="0.55" stroke-linecap="round"/>'
            f'<circle cx="{x:.2f}" cy="{y + 0.1:.2f}" r="0.32" fill="{INK}"/>' + text(x + 4, y + 0.6, "grown-up", anchor="start"))


def finger(x, y, k=1.0, ang=0.0):
    """a hand cut at the wrist with its index fingertip at (x, y); ang = direction the finger points (deg, 0 = left)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({k:.3f})">'
            f'<path d="M7.6,-2.6 h7.4 v6.4 h-7.4 Z" fill="{SKIN}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>'
            f'<rect x="3.6" y="-3.2" width="6.4" height="7.2" rx="2.2" fill="{SKIN}" stroke="{INK}" stroke-width="0.32"/>'
            f'<rect x="0" y="-2.9" width="5.2" height="1.7" rx="0.85" fill="{SKIN}" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M4.2,-0.8 q-0.8,1.2 0,2.4 M4.4,1.4 q-0.8,1.1 0,2.2" fill="none" stroke="{INK}" stroke-width="0.28"/></g>')


def ear(x, y, k=1.0):
    """an ear (listening) with a question cloud: what is heard is not shown"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({k:.2f})"><path d="M0,-3.4 q3.2,-0.6 3.4,2.4 q0.1,1.8 -1.4,2.6 '
            f'q-1.1,0.6 -0.9,2.0 q0.1,1.2 -1.3,1.2 q-1.4,0 -1.6,-1.4" fill="#f2c9a0" stroke="{INK}" stroke-width="0.4" stroke-linecap="round"/>'
            f'<path d="M0.6,-1.4 q1.5,0 1.4,1.4" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')


def side_arrow(x, y, L=3.2, col=CORAL):
    """a small two-way sideways arrow (a small sideways pull)"""
    return arrow(x, y, x + L, y + L * 0.35, w=0.55, head=1.6, col=col)


def pencil(x, y, s=1.0, rot=-35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s:.2f})">'
            f'<rect x="0" y="-1" width="11" height="2" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1 L-2.4,0 L0,1 Z" fill="#f2d7b0" stroke="{INK}" stroke-width="0.25"/>'
            f'<path d="M-2.4,0 l0.8,-0.33 v0.66 Z" fill="{INK}"/><rect x="11" y="-1" width="1.8" height="2" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/></g>')


def sign(kind, x, y, s=1.0, col=INK):
    """the three guess signs: 'up' arrow, 'same' (=), 'down' arrow; they differ by shape"""
    if kind == "same":
        return (f'<path d="M{x - 3 * s:.2f},{y - 1.3 * s:.2f} h{6 * s:.2f} M{x - 3 * s:.2f},{y + 1.3 * s:.2f} h{6 * s:.2f}" '
                f'stroke="{col}" stroke-width="{1.0 * s:.2f}" stroke-linecap="round"/>')
    d = -1 if kind == "up" else 1
    return (f'<path d="M{x:.2f},{y - d * 4 * s:.2f} V{y + d * 1.6 * s:.2f}" stroke="{col}" stroke-width="{1.0 * s:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x - 2.6 * s:.2f},{y + d * 1.0 * s:.2f} L{x:.2f},{y + d * 4.2 * s:.2f} L{x + 2.6 * s:.2f},{y + d * 1.0 * s:.2f} Z" fill="{col}"/>')


def plucked_ring(s, slot, ox=0.0, oy=0.0):
    """shade and ring the plucked part: from the start post to the bridge's top edge (features pluck_point_<slot>)"""
    a = s.p(np.array([0, 0, G.SEAT + 3.0]))
    b = s.p(np.array([G.SLOT[slot], 0, G.CREST]))
    a, b = (a[0] + ox, a[1] + oy), (b[0] + ox, b[1] + oy)
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    L = math.hypot(b[0] - a[0], b[1] - a[1]) / 2 + 1.2
    ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{L:.2f}" ry="2.0" transform="rotate({ang:.1f} {cx:.2f} {cy:.2f})" '
            f'fill="{SKY}" fill-opacity="0.22" stroke="{SKY}" stroke-width="0.6" stroke-dasharray="1.2 0.7"/>')


# ====================================================================== parts (page 2 tray, page 7 strip)
def band_loop(x, y, w, h):
    """a rubber band lying flat, not stretched (a household thing): a closed loop"""
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h / 2:.2f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{h / 2:.2f}" fill="none" stroke="{BAND}" stroke-width="0.9"/>')


def bom():
    w, h = 182.0, 32.0
    s = G.Shot(G.board(), RV, 104, h - 6, margin=0.8)
    b = G.Shot(G.bridge("90"), G.cam("custom", az=-60, el=22), 40, h - 6, margin=0.8)
    o = [text(1, h / 2, "×1", size=4.6, anchor="start"), s.image(10, 0), text(62, h - 1.0, "board"),
         text(124, h / 2, "×1", size=4.6, anchor="start"), b.image(134, 0), text(154, h - 1.0, "bridge")]
    save("bom.svg", w, h, "".join(o))
    man("bom.svg", 2, "bom", "parts", [BOARD, BRIDGE], [BOARD, BRIDGE], hides="nothing: the two printed parts on their own")


def parts_strip():
    w, h = 182.0, 24.0
    cw = w / 4
    o = []
    bx = G.Shot(G.box(), RV, cw - 12, h - 9, margin=0.6)
    bd = G.Shot(G.board(), RV, cw - 10, h - 9, margin=0.6)
    br = G.Shot(G.bridge("90"), G.cam("custom", az=-60, el=22), cw - 18, h - 9, margin=0.6)
    for i, (img, lab, lab2) in enumerate(((bd, "board", None), (br, "bridge", None), (None, "rubber band" + WJ, "(checked)"), (bx, "empty box", None))):
        x0 = i * cw
        o.append(text(x0 + 1, 8, "×1", size=4.6, anchor="start"))
        if img is not None:
            o.append(img.image(x0 + 9, 0.5))
        else:
            o.append(band_loop(x0 + 14, 5, 24, 6.5))
        if lab2:
            o.append(text(x0 + cw / 2 + 4, h - 5.2, lab) + text(x0 + cw / 2 + 4, h - 0.8, lab2))
        else:
            o.append(text(x0 + cw / 2 + 4, h - 1.6, lab))
    save("parts-strip.svg", w, h, "".join(o))
    man("parts-strip.svg", 7, "bom", "parts", [BOARD, BRIDGE, BANDP, BOXP], [BOARD, BRIDGE, BANDP, BOXP],
        hides="nothing: the parts for the build on their own")


# ====================================================================== build steps 1-5 (page 7)
SW, SH = 56.0, 36.0


def step_frame(items, fit=None, top=6.0, margin=0.8, w=SW):
    s = G.Shot(items, RV, w, SH - top, margin=margin, fit=fit)
    return s, (lambda xyz: (s.p(xyz)[0], s.p(xyz)[1] + top))


FIT_ALL = None


def fit_all():
    return np.vstack([it[0] for it in G.box() + G.board() + G.bridge("90")])


def step1():
    lift = 16.0
    items = [(V + np.array([0, 0, lift]), Fc, c, k) for V, Fc, c, k in G.box()]
    s, P = step_frame(items, fit=fit_all())
    o = [s.image(0, 6), strip_label([(1, "empty box")])]
    # the table line under the box
    t0, t1 = P(np.array([G.BOX[0] - 14, G.BOX[2], G.BOX[4]])), P(np.array([G.BOX[1] + 14, G.BOX[2], G.BOX[4]]))
    o.insert(0, f'<path d="M1,{t1[1] + 0.8:.2f} H{SW - 1:.2f}" stroke="{MIST}" stroke-width="0.6"/>')
    bot = P(np.array([(G.BOX[0] + G.BOX[1]) / 2, G.BOX[2], G.BOX[4] + lift]))
    tgt = P(np.array([(G.BOX[0] + G.BOX[1]) / 2, G.BOX[2], G.BOX[4]]))
    rb = P(np.array([G.BOX[1], G.BOX[2], G.BOX[4] + lift]))
    rt = P(np.array([G.BOX[1], G.BOX[2], G.BOX[4]]))
    o.append(arrow(min(rb[0] + 2.5, SW - 2), rb[1] - 6, min(rt[0] + 2.5, SW - 2), rt[1] - 0.2))
    save("step-1.svg", SW, SH, "".join(o))
    man("step-1.svg", 7, "build", "1", [BOXP], [BOXP], new=[(BOXP, 1)],
        arrows=[{"target": "empty_box.bottom -> table", "tip_gap_mm": 0.2}],
        hides="nothing: the empty box comes down onto the table on its biggest side")


def step2():
    lift = 14.0
    items = G.box() + [(V + np.array([0, 0, lift]), Fc, c, k) for V, Fc, c, k in G.board()]
    s, P = step_frame(items, fit=np.vstack([fit_all(), items[1][0]]))
    o = [s.image(0, 6), strip_label([(1, "board")])]
    a = P(FEAT["corner_far_child"] + np.array([0, 0, lift - 5]))
    b = P(FEAT["corner_far_child"] + np.array([0, 0, 0]))
    o.append(arrow(a[0] + 1.5, a[1] + 1, b[0] + 1.5, b[1] - 0.3))
    # 'you' on the number side
    n0 = P(FEAT["number_60"] + np.array([0, 0, lift]))
    o.append(arrow(SW / 2 - 6, SH - 0.6, SW / 2 - 6, SH - 4.6, col=SKY, w=0.6, head=1.8) + text(SW / 2 - 3.5, SH - 0.9, "you", anchor="start"))
    save("step-2.svg", SW, SH, "".join(o))
    man("step-2.svg", 7, "build", "2", [BOXP, BOARD], [BOXP, BOARD], new=[(BOARD, 1)],
        arrows=[{"target": "board.corner_far_child -> empty_box top", "tip_gap_mm": 0.3}],
        hides="nothing: the board comes down onto the box, posts up, the cut numbers on your side, the start post on the left")


def zoom_post(items, post, centre_off, zc, r, s_main, P, scale=1.7, cid="z"):
    c = np.array([*G.POST[post], 4.5]) + np.array(centre_off)
    C = c @ RV.T
    zs = G.Shot(items, RV, 2 * r, 2 * r, scale=scale, centre=C[:2])
    inner = zs.image(zc[0] - r, zc[1] - r)
    foot = P(np.array([*G.POST[post], 1.0]))
    zf = zs.p(np.array([*G.POST[post], 1.0]))
    zf = (zf[0] + zc[0] - r, zf[1] + zc[1] - r)
    return zoom(zc[0], zc[1], r, inner, foot[0], foot[1], cid=cid), zf, foot


def step3():
    items = G.box() + G.board() + G.band(flat_free=True)
    s, P = step_frame(items, fit=fit_all(), w=36)
    o = [s.image(0, 6), strip_label([(1, "rubber band")])]
    z, zf, foot = zoom_post(items, "start", (0, 0, 0), (SW - 10.5, 24.0), 10.0, s, P, scale=1.25, cid="z3")
    o.append(z)
    o.append(arrow(zf[0] - 6.5, zf[1] + 6.0, zf[0] - 1.6, zf[1] + 1.2, w=0.6, head=1.8))
    save("step-3.svg", SW, SH, "".join(o))
    man("step-3.svg", 7, "build", "3", [BOXP, BOARD, BANDP], [BOXP, BOARD, BANDP], new=[(BANDP, 1)],
        arrows=[{"target": "board.start_post_foot (zoom)", "tip_gap_mm": round(math.hypot(1.6, 1.2), 2)}],
        hides="nothing: the slack band loops round the start post at its foot, under the wide top (zoom); the root rib is on the front, between the band's two sides")


def step4():
    fe = (82.0, 7.0)
    items = G.box() + G.board() + G.band(free_end=fe)
    s, P = step_frame(items, fit=fit_all())
    o = [s.image(0, 6)]
    e = P(np.array([fe[0], fe[1], G.SEAT + 2]))
    pa = P(np.array([*G.POST["A"], 1.0]))
    o.append(hand(e[0] + 0.6, e[1] + 0.2, k=0.5, side=1, grip=True))
    o.append(arrow(e[0] + 2, e[1] - 6.5, pa[0] - 1.5, pa[1] - 1.5, w=0.6, head=1.8))
    hb = P(np.array([20.0, -22.0, 0.0]))
    o.append(hand(hb[0], hb[1], k=0.5, side=-1, grip=False))
    o.append(grownup_mark(2.5, 4.6))
    save("step-4.svg", SW, SH, "".join(o))
    man("step-4.svg", 7, "build", "4", [BOXP, BOARD, BANDP], [BOXP, BOARD, BANDP],
        arrows=[{"target": "rubber_band end -> post_A (pull along the board)", "tip_gap_mm": round(math.hypot(1.5, 1.5), 2)}],
        hides="nothing: a grown-up's hand (cut at the wrist) pulls the band end along the board towards post A, the other hand flat on the board",
        why_none="no new part: the band hooked on the start post in step 3 is stretched")


def step5():
    items = G.box() + G.board() + G.band("A")
    s, P = step_frame(items, fit=fit_all(), w=36)
    o = [s.image(0, 6)]
    z, zf, foot = zoom_post(items, "A", (0, 0, 0), (SW - 10.5, 24.0), 10.0, s, P, scale=1.25, cid="z5")
    o.append(z)
    o.append(arrow(zf[0] - 6.5, zf[1] + 6.0, zf[0] - 1.8, zf[1] + 1.2, w=0.6, head=1.8))
    o.append(grownup_mark(2.5, 4.6))
    save("step-5.svg", SW, SH, "".join(o))
    man("step-5.svg", 7, "build", "5", [BOXP, BOARD, BANDP], [BOXP, BOARD, BANDP],
        arrows=[{"target": "board.post_A_foot (zoom)", "tip_gap_mm": round(math.hypot(1.8, 1.2), 2)}],
        hides="the band is drawn still (no wiggle, no note sign); it sits at post A's foot, under the wide top (zoom), the root rib between its two sides",
        why_none="no new part: the stretched band is hooked round post A")


# ====================================================================== Try it 1 (page 8): 42 x 22
TW, TH = 42.0, 22.0


def try6():
    items = G.box() + G.board() + G.band("A")
    s = G.Shot(items, RV, TW - 8, TH - 1, margin=0.5, fit=fit_all())
    o = [s.image(0, 1)]
    P = lambda xyz: (s.p(xyz)[0], s.p(xyz)[1] + 1)
    m = P(np.array([60.0, 4.0, G.SEAT]))
    o.append(finger(m[0] + 0.3, m[1] + 0.3, k=0.42, ang=-110))
    o.append(side_arrow(m[0] - 4.2, m[1] + 1.2))
    hb = P(np.array([128.0, -24.0, 0.0]))
    o.append(hand(hb[0], hb[1], k=0.4, side=1, grip=False))
    o.append(ear(TW - 5.0, 6.0, 0.9) + qcloud(TW - 3.6, 14.4, r=3.2))
    save("try-6.svg", TW, TH, "".join(o))
    man("try-6.svg", 8, "try", "6", [BOXP, BOARD, BANDP], [BOXP, BOARD, BANDP],
        arrows=[{"target": "rubber_band middle (x 60, no bridge)", "tip_gap_mm": 0.4}],
        hides="what is heard: an ear with a question cloud; the band is drawn still, lying on the board",
        why_none="no new part: the first pluck, before the bridge is in")


def try7():
    items = G.box() + G.board() + G.band("A", lift_at=(90.0, G.CREST + 6))
    s = G.Shot(items, RSIDE, TW, TH - 1, margin=0.5, fit=fit_all())
    o = [s.image(0, 1)]
    P = lambda xyz: (s.p(xyz)[0], s.p(xyz)[1] + 1)
    lp = P(np.array([90.0, -4.0, G.CREST + 6]))
    o.append(finger(lp[0] + 0.2, lp[1] + 0.9, k=0.42, ang=-70))
    a = P(np.array([90.0, -6.0, G.CREST - 6]))
    o.append(arrow(lp[0] - 3.5, a[1] + 2, lp[0] - 3.5, lp[1] + 0.5, w=0.55, head=1.7))
    n90 = P(np.array([90.0, -29.0, -1.0]))
    o.append(badge(n90[0], TH - 2.8, "90"))
    save("try-7.svg", TW, TH, "".join(o))
    man("try-7.svg", 8, "try", "7", [BOXP, BOARD, BANDP], [BOXP, BOARD, BANDP],
        arrows=[{"target": "rubber_band at slot_90 (lifted higher than the bridge's top edge)", "tip_gap_mm": 0.5}],
        hides="nothing is heard here: a fingertip lifts the band near slot 90, higher than the bridge will stand",
        why_none="no new part: the band is lifted near slot 90")


def try8():
    lift = 9.0
    items = G.box() + G.board() + G.band("A", lift_at=(90.0, G.CREST + 6)) + G.bridge("90", lift=lift)
    s = G.Shot(items, RSIDE, TW, TH - 5, margin=0.5, fit=fit_all())
    o = [s.image(0, 5), strip_label([(1, "bridge")], y=4.0)]
    P = lambda xyz: (s.p(xyz)[0], s.p(xyz)[1] + 5)
    top = P(np.array([90.0, -22.0, G.CREST + lift]))
    slot = P(np.array([90.0, -22.0, 0.0]))
    o.append(arrow(top[0] - 2.2, top[1] - 1, top[0] - 2.2, slot[1] - 0.4, w=0.55, head=1.7))
    save("try-8.svg", TW, TH, "".join(o))
    man("try-8.svg", 8, "try", "8", [BOXP, BOARD, BANDP, BRIDGE], [BOXP, BOARD, BANDP, BRIDGE], new=[(BRIDGE, 1)],
        arrows=[{"target": "board.slot_90", "tip_gap_mm": 0.4}],
        hides="nothing is heard: the bridge goes straight down into slot 90 under the lifted band, foot down, groove up, across the board")


def pluck_tile(slot, w, h, ear_on=True, top=0.0):
    items = G.box() + G.board() + G.bridge(slot) + G.band("A", slot)
    s = G.Shot(items, RV, w - (7 if ear_on else 0), h - top, margin=0.4, fit=fit_all())
    o = [s.image(0, top), plucked_ring(s, slot, 0, top)]
    pp = s.p(G.pluck_point(slot) + np.array([0, -4.5, 0]))
    pp = (pp[0], pp[1] + top)
    o.append(finger(pp[0] + 0.2, pp[1] + 0.4, k=0.36, ang=-110))
    o.append(side_arrow(pp[0] - 3.8, pp[1] + 0.8, 2.6))
    hb = s.p(np.array([132.0, -24.0, 0.0]))
    o.append(hand(hb[0], hb[1] + top, k=0.34, side=1, grip=False))
    if ear_on:
        o.append(ear(w - 4.6, 5.0 + top, 0.8) + qcloud(w - 3.4, 12.6 + top, r=2.9))
    return o, s, pp


def try9():
    o, s, pp = pluck_tile("90", TW, TH)
    # the bridge standing in slot 90, the band in its groove: ringed and labelled so step 9 differs from step 6
    bt = s.p(np.array([G.SLOT["90"], 0, G.CREST]))
    bf = s.p(np.array([G.SLOT["90"], 0, 0.0]))
    cx, cy = (bt[0] + bf[0]) / 2, (bt[1] + bf[1]) / 2 + 1
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="4.2" ry="4.6" fill="none" stroke="{CORAL}" stroke-width="0.7"/>')
    o.append(f'<path d="M{cx:.2f},{cy + 4.6:.2f} V{TH - 4.6:.2f}" stroke="{CORAL}" stroke-width="0.5"/>')
    o.append(badge(cx, TH - 2.8, "bridge in 90", col=INK))
    save("try-9.svg", TW, TH, "".join(o))
    man("try-9.svg", 8, "try", "9", [BOXP, BOARD, BANDP, BRIDGE], [BOXP, BOARD, BANDP, BRIDGE],
        arrows=[{"target": "board.pluck_point_90", "tip_gap_mm": 0.4}],
        hides="what is heard: an ear with a question cloud; the plucked part (start post to bridge) is shaded and ringed; the band is drawn still",
        why_none="no new part: the first pluck with the bridge in slot 90")


# ====================================================================== Try it 2 (page 9): 27.5 x 22
UW, UH = 27.5, 22.0
DEV = [BOXP, BOARD, BANDP, BRIDGE]


def try_pluck(n, slot):
    o, s, pp = pluck_tile(slot, UW, UH - 5.5, ear_on=False, top=5.5)
    o.append(badge(4.6, 3.0, slot) + ear(UW - 9.6, 2.4, 0.62) + qcloud(UW - 3.6, 2.9, r=2.5))
    save(f"try-{n}.svg", UW, UH, "".join(o))
    man(f"try-{n}.svg", 9, "try", str(n), DEV, DEV, arrows=[{"target": f"board.pluck_point_{slot}", "tip_gap_mm": 0.4}],
        hides=f"what is heard: an ear with a question cloud; the plucked part with the bridge in slot {slot} is shaded and ringed",
        why_none=f"no new part: pluck with the bridge in slot {slot}")


def try_move(n, a, b):
    """the bridge lifted just out of slot a and slid along to slot b, the band riding in its groove; a hand on the board"""
    xm = (G.SLOT[a] + G.SLOT[b]) / 2
    items = G.box() + G.board() + G.bridge(at=xm, lift=4.0) + G.band("A", None, lift_at=(xm, G.CREST + 4.0 + G.R_BAND))
    top = 5.5
    s = G.Shot(items, RV, UW, UH - top, margin=0.4, fit=fit_all())
    P = lambda xyz: (s.p(xyz)[0], s.p(xyz)[1] + top)
    o = [s.image(0, top)]
    pa, pb = P(np.array([G.SLOT[a], -24.0, 0.0])), P(np.array([G.SLOT[b], -24.0, 0.0]))
    o.append(arrow(pa[0], pa[1] + 0.6, pb[0] + 0.3, pb[1] + 0.6, w=0.55, head=1.6))
    hb = P(np.array([132.0, -24.0, 0.0]))
    o.append(hand(hb[0], hb[1], k=0.34, side=1, grip=False))
    o.append(badge(5.0, 3.0, a) + text(11.6, 4.4, "→", halo=False) + badge(18.2, 3.0, b, sw=0.8))
    save(f"try-{n}.svg", UW, UH, "".join(o))
    man(f"try-{n}.svg", 9, "try", str(n), DEV, DEV, arrows=[{"target": f"board.slot_{b} (slide along the board)", "tip_gap_mm": 0.3}],
        hides=f"nothing is heard: the bridge, just out of slot {a}, slides along to slot {b} with the band riding in its groove; a hand flat on the board",
        why_none=f"no new part: the bridge moves from slot {a} to slot {b}")


def loop_pair(x0, x1, y):
    return (curved_arrow((x0 + x1) / 2, y, (x1 - x0) / 2, 3.0, 200, 340, w=0.55, head=1.6)
            + curved_arrow((x0 + x1) / 2, y, (x1 - x0) / 2, 3.0, 20, 160, w=0.55, head=1.6))


def try_pair(n, a, b):
    o = [badge(5.0, 10.0, a), badge(22.5, 10.0, b, sw=1.0),
         curved_arrow(13.75, 10.0, 8.0, 5.6, 205, 335, w=0.55, head=1.6), curved_arrow(13.75, 10.0, 8.0, 5.6, 25, 155, w=0.55, head=1.6),
         text(UW / 2, 21.0, "×2")]
    save(f"try-{n}.svg", UW, UH, "".join(o))
    man(f"try-{n}.svg", 9, "try", str(n), [], [], hides=f"no note is drawn: slots {a} and {b} with a loop between them, two more times; the last slot ({b}) boxed",
        why_none="no new part: the pair is played again")


def card_cell(x, y, w, h, slot, signs=True):
    o = (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
         + text(x + 4.6, y + h / 2 + 1.4, slot, halo=False))
    if signs:
        for i, k in enumerate(("up", "same", "down")):
            o += sign(k, x + 11.5 + i * 5.2, y + h / 2, 0.55)
    return o


def try_mark(n, slot):
    o = [card_cell(1.0, 2.0, UW - 2, 9.0, slot), pencil(8.0, 16.5, 0.85, rot=-25)]
    save(f"try-{n}.svg", UW, UH, "".join(o))
    man(f"try-{n}.svg", 9, "try", str(n), [], [], hides=f"the card's slot {slot} cell with its three signs, none circled")


def try15():
    o = [f'<rect x="3" y="4" width="13" height="9" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>',
         text(9.5, 10.2, "30", halo=False), qcloud(21.5, 8.5, r=3.4), pencil(12.5, 17.5, 0.85, rot=-30)]
    save("try-15.svg", UW, UH, "".join(o))
    man("try-15.svg", 9, "try", "15", [], [], hides="the 9-12 guess for slot 30: a question cloud, nothing written")


def try20():
    o = [badge(5.0, 6.0, "90"), badge(13.75, 6.0, "60"), badge(22.5, 6.0, "30")]
    for i in range(3):
        o.append(f'<circle cx="{5.0 + i * 8.75:.2f}" cy="14.0" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45" stroke-dasharray="0.9 0.6"/>')
    o.append(pencil(20.0, 19.4, 0.8, rot=-20))
    save("try-20.svg", UW, UH, "".join(o))
    man("try-20.svg", 9, "try", "20", [], [], hides="the three slots with an empty circle under each: the child chooses the order")


# ====================================================================== guess cards (page 6) and tick cards (page 10)
GW, GH = 56.0, 34.0


def guesses():
    items = G.board() + G.bridge("90")
    s = G.Shot(items, RV, GW - 4, 20, margin=0.5)
    a = s.p(np.array([90.0, -27.0, 0.0]))
    b = s.p(np.array([30.0, -27.0, 0.0]))
    base = (s.image(2, 1) + f'<path d="M{a[0] + 2:.2f},{a[1] + 1:.2f} L{b[0] + 4:.2f},{b[1] + 1:.2f}" stroke="{CORAL}" stroke-width="0.7" stroke-dasharray="1.6 1"/>'
            + arrow(b[0] + 7, b[1] + 1, b[0] + 2.2, b[1] + 1, w=0.7, head=2.0))
    for k, nm in (("up", "higher"), ("same", "same"), ("down", "lower")):
        save(f"guess-{nm}.svg", GW, GH, base + sign(k, GW / 2, 27.5, 1.25, col=PLUM))
        man(f"guess-{nm}.svg", 6, "guess", f"guess {nm}", [BOARD, BRIDGE], [BOARD, BRIDGE],
            hides=f"no note sign, no wiggle: the board with the bridge moving from slot 90 to slot 30 (dashed arrow) above one sign ({k})")
    W, H = 182.0, 22.0
    o = []
    for i, (nm, letter, lab) in enumerate((("higher", "A", "higher"), ("same", "B", "the same"), ("lower", "C", "lower"))):
        x = 1 + i * 60.6
        o.append(f'<rect x="{x:.2f}" y="0.5" width="58" height="{H - 1:.2f}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        o.append(f'<svg x="{x + 0.5:.2f}" y="1" width="32" height="{H - 2:.2f}" viewBox="0 0 {GW} {GH}">'
                 + open(G.F(f"guess-{nm}.svg")).read().split(">", 1)[1].rsplit("</svg>", 1)[0] + "</svg>")
        o.append(f'<rect x="{x + 36:.2f}" y="3.5" width="6" height="6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        o.append(text(x + 47.5, 8.6, letter, size=5.2, halo=False))
        lab = lab + (WJ if nm in ("same", "higher") else "")
        # a two-line translation: centre raised half a line so the second line sits where the English line sits
        o.append(text(x + 45, H - 3.2 - (LAB * 1.18 / 2 if two_lines(lab) else 0), lab, halo=False))
    save("tick-cards.svg", W, H, "".join(o))
    man("tick-cards.svg", 10, "guess", "tick it again", [BOARD, BRIDGE], [BOARD, BRIDGE],
        hides="the three guess cards again with an empty tick box each; no note sign, no answer marked")


# ====================================================================== science (page 13): two side views, same scale
def why():
    lh = 4.2 * 1.18
    extra = lh if two_lines("start post") else 0.0   # a two-line start label: one line more room at the top
    w, h = 62.0, 46.0 + extra
    start_end = 0.0
    if _TR:   # localized only: the end of the widest start-label line (tools/comic.cap_w + 5 % for bold 700)
        sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
        from comic import cap_w
        start_end = 1 + max(1.05 * cap_w(q.strip(), 4.2) for q in tr("start post").split("|"))
    o = []
    Rw = G.cam("custom", az=0, el=0)
    for i, (slot, n, mark) in enumerate((("90", 1, "slow"), ("30", 3, "fast"))):
        items = G.board() + G.bridge(slot) + G.band("A", slot)
        y0 = 5.5 + extra + i * 23
        s = G.Shot(items, Rw, 62, 12, scale=0.36, centre=(np.array([75.0, 0, 6.0]) @ Rw.T)[:2])
        o.append(s.image(0, y0))
        a = s.p(np.array([0, 0, G.SEAT + 4]))
        b = s.p(np.array([G.SLOT[slot], 0, G.CREST]))
        a, b = (a[0], a[1] + y0), (b[0], b[1] + y0)
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        for j in range(n):
            amp = 2.6
            for sgn in (1, -1):
                o.append(f'<path d="M{a[0]:.2f},{a[1]:.2f} Q{mx:.2f},{my - sgn * 2 * amp:.2f} {b[0]:.2f},{b[1]:.2f}" fill="none" '
                         f'stroke="{SKY}" stroke-width="0.45" stroke-dasharray="1 0.6" opacity="{0.95 - 0.25 * j:.2f}"/>')
        o.append(f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{SKY}" stroke-width="2.2" opacity="0.35"/>')
        # two lines: the second line where the English line is, the first one above it (inside the added room)
        o.append(text(1, y0 - 1.6 - extra / 2, "start post", size=4.2, anchor="start"))
        bx = max(b[0] + 3, 34, start_end + 3.5)   # a long translated start label: the bridge label after it
        o.append(text(bx, y0 - 1.6, "bridge", size=4.2, anchor="start"))
        o.append(f'<path d="M{bx - 0.5:.2f},{y0 - 2.6:.2f} L{b[0]:.2f},{b[1] - 1:.2f}" stroke="{INK}" stroke-width="0.3"/>')
        o.append(text(61, y0 + 16.0, mark, size=4.2, fill=PLUM, anchor="end"))
    save("why.svg", w, h, "".join(o))
    man("why.svg", 13, "science", "why", [BOARD, BRIDGE, BANDP], [BOARD, BRIDGE, BANDP], answer=True,
        hides="after the reveal (page 13): the bridge in slot 90 (long plucked part, one ghost line, slow) and in slot 30 (short part, three ghost lines, fast), the same swing size")


# ====================================================================== CAD renders for the comic, cover and activity
def comic_renders():
    pts = {}

    def keep(name, items, w=80, h=40, R=RCOMIC, fit=None):
        s = G.Shot(items, R, w, h, margin=0.4, fit=fit)
        save(name, w, h, s.image())
        d = {"w": w, "h": h}
        for key, xyz in ((("start_top", np.array([0, 0, 12.7])), ("A_top", np.array([*G.POST["A"], 12.7])),
                         ("B_top", np.array([*G.POST["B"], 12.7])), ("start", np.array([0, 0, 1.0])),
                         ("pA", np.array([*G.POST["A"], 1.0])), ("near_l", np.array([G.BOX[0], G.BOX[3], G.BOX[4]])),
                         ("near_r", np.array([G.BOX[1], G.BOX[3], G.BOX[4]])), ("near_l_top", np.array([G.BOX[0], G.BOX[3], 0.0])),
                         ("near_r_top", np.array([G.BOX[1], G.BOX[3], 0.0])), ("mid", np.array([60.0, 0, 6.0])),
                         ("far_l", np.array([G.BOX[0], G.BOX[2], 0.0])), ("far_r", np.array([G.BOX[1], G.BOX[2], 0.0])))
                        + tuple((f"pluck{k}", G.pluck_point(k)) for k in ("90", "60", "30"))
                        + tuple((f"slot{k}", np.array([G.SLOT[k], 0, 0])) for k in ("90", "60", "30"))):
            d[key] = list(map(float, s.p(xyz)))
        pts[name] = d
    fb = np.vstack([it[0] for it in G.box() + G.board() + G.bridge("90")])
    keep("cad-dev-bare.svg", G.box() + G.board(), fit=fb)
    keep("cad-dev-free.svg", G.box() + G.board() + G.band("A"), fit=fb)
    for k in ("90", "60", "30"):
        keep(f"cad-dev-{k}.svg", G.box() + G.board() + G.bridge(k) + G.band("A", k), fit=fb)
    keep("cad-dev-60B.svg", G.box() + G.board() + G.bridge("60") + G.band("B", "60"), fit=fb)
    keep("cad-dev-30B.svg", G.box() + G.board() + G.bridge("30") + G.band("B", "30"), fit=fb)
    fbo = np.vstack([it[0] for it in G.board() + G.bridge("90")])
    keep("cad-board.svg", G.board(), fit=fbo)
    s = G.Shot(G.bridge("90"), G.cam("custom", az=-60, el=22), 16, 12, margin=0.3)
    save("cad-bridge.svg", 16, 12, s.image())
    s = G.Shot(G.bridge_flat(0, 0), G.cam("custom", az=-20, el=40), 18, 10, margin=0.3)
    save("cad-bridge-flat.svg", 18, 10, s.image())
    json.dump(pts, open(G.F("cad-points.json"), "w"), indent=1)


def activity_l10n():
    """localized mode only: activity.svg (tools/activities.spot_differences via make_comic.py) is placed for the English
    'Found:' and 'Answers'. Move the tick circles right by the extra width of the translated found-label, and turn the
    upside-down answer label about the centre of the translated word so it stays left of its anchor (clear of the key)."""
    import re
    sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
    from comic import cap_w
    TXT = 3.9    # tools/activities.TXT
    p = G.F("activity.svg")
    if not _TR or not os.path.exists(p):
        return
    svg = open(p, encoding="utf-8").read()
    d = max(0.0, 1.1 * cap_w(tr("Found:"), TXT) - cap_w("Found:", TXT))   # cap_w runs ~7 % short on bold 700
    if d:
        svg = re.sub(r'<circle cx="([\d.]+)"( cy="[\d.]+" r="3" fill="none" stroke="[^"]+" stroke-width="0.6"/>)',
                     lambda m: f'<circle cx="{float(m.group(1)) + d:.2f}"{m.group(2)}', svg)

    def key(m):
        x, y = float(m.group(2)), float(m.group(4))
        cx = x - 1.05 * cap_w(tr("Answers"), TXT) / 2
        return m.group(0).replace(m.group(5), f'rotate(180 {cx:.2f} {y - TXT * 0.35:.2f})')
    svg = re.sub(r'<text x="(([\d.]+))" y="(([\d.]+))"[^>]*transform="(rotate\(180 [\d.]+ [\d.]+\))"[^>]*>Answers</text>', key, svg)
    open(p, "w", encoding="utf-8").write(svg)


if __name__ == "__main__":
    only = sys.argv[1:] or ["parts", "steps", "try1", "try2", "guess", "why", "comic"]
    if "parts" in only:
        bom(); parts_strip()
    if "steps" in only:
        step1(); step2(); step3(); step4(); step5()
    if "try1" in only:
        try6(); try7(); try8(); try9()
    if "try2" in only:
        try_pluck(10, "90"); try_move(11, "90", "60"); try_pluck(12, "60"); try_pair(13, "90", "60"); try_mark(14, "60")
        try15(); try_move(16, "60", "30"); try_pluck(17, "30"); try_pair(18, "60", "30"); try_mark(19, "30"); try20()
    if "guess" in only:
        guesses()
    if "why" in only:
        why()
    if "comic" in only:
        comic_renders()
    if _TR:
        activity_l10n()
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
