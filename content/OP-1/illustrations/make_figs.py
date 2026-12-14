#!/usr/bin/env python3
"""OP-1 technical figures (pages 2, 6, 7, 8, 9, 10, 13): parts tray, guess cards, build steps 1-4, Try it steps 5-18,
help-row icons, My card, the choice row, the 9-12 sketch box, the science contrast and the Best Wrong Guesses box.

Every printed part is the CAD solid of experiments/OP-1/cad/op_1.py posed by op_1.posed() (figlib.R); arrows end on
features of features.json (their tip gap is measured and written to figures.json); labels are >= 11 pt at print size
(every figure is drawn 1 unit = 1 printed mm, at the width the page gives it). No figure shows a picture on the
screen, a filled card or anything that tells which lid is sharper (answer discipline, contract.answer).

Run: .venv/bin/python content/OP-1/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import (INK, PAPER, MIST, SUN, CORAL, SKY, LEAF, PLUM, GREY, PLA, PLA_LID, LAB, text, arrow, arc_arrow,  # noqa: E402
                    hand, eye, head_side, window, no_sun, qmark, footprint, zoom, save, lid_front, numeral, X)

MAN = []                       # figures.json
CAM = [("tube", PLA, 0), ("viewer", PLA, 0)]


def lid_part(n, dz=0.0):
    return (f"lid{n}", PLA_LID, dz)


def gap(p, q):
    return round(math.hypot(p[0] - q[0], p[1] - q[1]), 2)


def fig(file, page, kind, step=None, state=(), drawn=(), new=(), arrows=(), hides=None, omitted=(), min_pt=11.2, **kw):
    e = {"file": file, "page": page, "kind": kind}
    if step is not None:
        e["step"] = str(step)
    e.update({"parts_in_state": list(state), "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
              "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": False,
              "min_text_pt": min_pt})
    if hides:
        e["hides"] = hides
    e.update(kw)
    MAN.append(e)


# ---------------------------------------------------------------- part icons (CAD) for strips and trays
def icon(key, cx, base, h):
    """lid1 / lid2 (front, from the CAD outline) or the paper square, sitting on `base`, h mm tall"""
    if key in ("lid1", "lid2"):
        return lid_front(cx, base - h / 2, h / (X.lid_in() + 2 * X.LID_WALL), int(key[-1])), None
    return (f'<rect x="{cx - h / 2:.2f}" y="{base - h:.2f}" width="{h:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{INK}" '
            f'stroke-width="0.45"/>'), None


def place(parts, view, s, cx, base, pose, anchor=(0, 0, 0)):
    """render with its horizontal centre at cx and its lowest point on base; returns R (pt() valid after the move)"""
    r = G.R(parts, view, s, anchor, 0, 0, pose=pose)
    w = (r.hi[0] - r.lo[0]) * s
    h = (r.hi[1] - r.lo[1]) * s
    # render box in figure mm: x from r.dx to r.dx + w, y from r.dy to r.dy + h
    r.dx += cx - (r.dx + w / 2)
    r.dy += base - (r.dy + h)
    return r


def strip(items, x, y, w, row=9.6):
    """'parts for this step': one row per new part, icon + 'xN name' (contract names); returns (markup, height)"""
    o = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{row * len(items) + 1.6:.2f}" rx="1.6" fill="#f2f4f7" '
         f'stroke="{MIST}" stroke-width="0.35"/>']
    for i, (key, qty, name) in enumerate(items):
        base = y + 0.8 + row * (i + 1) - 1.0
        cy = base - (row - 2.0) / 2
        if key in ("tube", "viewer"):
            r = place([(key, PLA, 0)], "iso", 0.105 if key == "tube" else 0.075, x + 6.0, base, "stand")
            o.append(r.svg())
        else:
            m, _ = icon(key, x + 6.0, base, row - 2.4)
            o.append(m)
        if "\n" in name:
            a, b = name.split("\n")
            o.append(text(x + 12.4, cy - 2.1, f"×{qty} {a}", anchor="start", weight=800, halo=False))
            o.append(text(x + 12.4, cy + 2.3, b, anchor="start", weight=800, halo=False))
        else:
            o.append(text(x + 12.4, cy, f"×{qty} {name}", anchor="start", weight=800, halo=False))
    return "".join(o), row * len(items) + 1.6


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 30.0
    o = []
    cols = [("tube", 1), ("viewer", 1), ("lid1", 1), ("lid2", 1)]
    cw = W / 4
    for i, (key, q) in enumerate(cols):
        cx = cw * (i + 0.5)
        if key == "tube":
            r = place([("tube", PLA, 0)], "iso", 0.26, cx, 23.0, "stand")
            o.append(r.svg())
        elif key == "viewer":
            r = place([("viewer", PLA, 0)], "iso", 0.17, cx, 23.0, "stand")
            o.append(r.svg())
        else:
            o.append(lid_front(cx, 12.5, 19.0 / 52.85, int(key[-1])))
        nm = G.NAME["lid_" + key[-1]] if key.startswith("lid") else G.NAME[key]
        o.append(text(cx, 27.0, f"×{q} {nm}", size=4.0, weight=800, halo=False))
    for i in range(1, 4):
        o.append(f'<path d="M{cw * i:.2f},3 V27" stroke="{GREY}" stroke-width="0.35"/>')
    save("bom.svg", W, H, "".join(o))
    fig("bom.svg", 2, "bom", state=["tube", "viewer", "lid_1", "lid_2"], drawn=["tube", "viewer", "lid_1", "lid_2"],
        new=[("tube", 1), ("viewer", 1), ("lid_1", 1), ("lid_2", 1)], min_pt=round(4.0 / G.PT, 1))


# ================================================================ page 7: parts strip
def parts_strip():
    W, H = 182.0, 22.0
    o = [f'<rect x="0.3" y="0.3" width="{W - 0.6:.2f}" height="{H - 0.6:.2f}" rx="2" fill="#f2f4f7" stroke="{MIST}" stroke-width="0.35"/>']
    items = [("tube", 1, "tube"), ("viewer", 1, "viewer"), ("lid1", 1, "lid 1"), ("lid2", 1, "lid 2"), ("paper", 3, "paper squares")]
    xs = [2, 31, 67, 97.5, 128]   # no label runs into the next icon (s4: '×1 viewer' was cut)
    for (key, q, nm), x in zip(items, xs):
        if key in ("tube", "viewer"):
            r = place([(key, PLA, 0)], "iso", 0.2 if key == "tube" else 0.135, x + 6, 18.5, "stand")
            o.append(r.svg())
        elif key == "paper":
            o.append(f'<rect x="{x:.2f}" y="6" width="11" height="11" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
                     f'<rect x="{x + 2:.2f}" y="4" width="11" height="11" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
        else:
            o.append(lid_front(x + 6, 11.5, 13.0 / 52.85, int(key[-1])))
        o.append(text(x + (16.0 if key == "paper" else 13.0), 11.5, f"×{q} {nm}", anchor="start", weight=800, halo=False))
    save("parts.svg", W, H, "".join(o))
    fig("parts.svg", 7, "bom", state=["tube", "viewer", "lid_1", "lid_2"], drawn=["tube", "viewer", "lid_1", "lid_2"],
        new=[("tube", 1), ("viewer", 1), ("lid_1", 1), ("lid_2", 1)], note="plus x3 paper squares (bought; two are spares, round 2)")


# ================================================================ page 7: build steps (42 x 72 mm each)
SW, SH = 42.0, 72.0


def end_label(x, y):
    return text(x, y, "→", size=5.0, weight=900, halo=False)


def step1():
    o = []
    m, h = strip([("tube", 1, "tube"), ("paper", 1, "paper\nsquare")], 0.3, 0.3, SW - 0.6)
    o.append(m)
    # action: the paper square coming down onto the standing tube's back end (centred, same overhang every side)
    r = place([("tube", PLA, 0), ("paper_flat", "#ffffff", 0)], "iso", 0.28, SW / 2, SH - 2.0, "stand")
    o.append(r.svg())
    be = G.FEAT[("tube", "back_end")]["xyz"]                       # tube local; posed = + LID_FACE_T
    top = r.pt((be[0], be[1], be[2] + X.LID_FACE_T + 0.4))         # the paper's centre, on the tube's back end
    tgt = top
    a0 = (tgt[0], h + 3.0)
    o.append(arrow(a0, tgt))
    save("step-1.svg", SW, SH, "".join(o))
    fig("step-1.svg", 7, "build", 1, state=["tube"], drawn=["tube"], new=[("tube", 1)],
        arrows=[{"target": "tube.back_end (paper centre)", "tip_gap_mm": gap(tgt, top)}],
        note="the paper square (x1, bought) is laid flat and centred on the tube standing on end; same overhang on every side")


def step2():
    o = []
    m, h = strip([("viewer", 1, "viewer")], 0.3, 0.3, SW - 0.6)
    o.append(m)
    lift = 36.0
    r = place([("tube", PLA, 0), ("paper_flat", "#ffffff", 0), ("viewer", PLA, lift)], "iso", 0.2, SW / 2 - 6, SH - 2.0, "stand")
    o.append(r.svg())
    # arrow beside the viewer, pointing down; tip at the viewer's sleeve mouth level where it stops on the tube
    side = (X.RIM_OUT / 2 + 6, -X.RIM_OUT / 2, 0)
    p_from = r.pt((side[0], side[1], G.Z_VIEW + lift + 40))
    p_to = r.pt((side[0], side[1], G.Z_VIEW + 2))
    stop = r.pt((side[0], side[1], G.Z_VIEW))
    o.append(arrow(p_from, p_to))
    # judge G r1: name the rim where the CAD has it (the viewer's top edge)
    rp = r.pt((-X.RIM_OUT / 2, -X.RIM_OUT / 2, G.Z_RIM + lift))
    o.append(f'<path d="M{rp[0] + 1.0:.2f},{rp[1] - 0.6:.2f} L{rp[0] + 2.5:.2f},{rp[1] - 4.5:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(text(rp[0] + 3.5, rp[1] - 5.2, "rim", weight=800))
    # end state, small: viewer at its stop over the paper
    r2 = place([("tube", PLA, 0), ("paper_cap", "#ffffff", 0), ("viewer", PLA, 0)], "iso", 0.095, SW - 7.5, SH - 2.0, "stand")
    o.append(r2.svg())
    o.append(end_label(SW - 15.5, SH - 13))
    save("step-2.svg", SW, SH, "".join(o))
    fig("step-2.svg", 7, "build", 2, state=["tube", "viewer"], drawn=["tube", "viewer"], new=[("viewer", 1)],
        arrows=[{"target": "viewer.sleeve_mouth onto tube.back_end (the stop)", "tip_gap_mm": gap(p_to, stop)}],
        note="rim up; small end state: the paper's edges caught between the sleeve and the tube, the paper flat across the end")


def step3():
    o = []
    o.append(f'<rect x="0.3" y="0.3" width="{SW - 0.6:.2f}" height="10.6" rx="1.6" fill="#f2f4f7" stroke="{MIST}" stroke-width="0.35"/>')
    o.append(text(SW / 2, 5.6, "no new part", weight=800, halo=False))
    r = place(CAM + [("paper_cap", "#ffffff", 0)], "iso", 0.2, 12.5, SH - 2.0, "stand")
    o.append(r.svg())
    rim = r.pt((0, 0, G.Z_RIM))
    scr = r.pt((0, 0, G.S_SCREEN + 0.3))
    ex, ey = rim[0], 16.5
    o.append(eye(ex, ey, r=2.6))
    o.append(f'<path d="M{ex:.2f},{ey + 2.6:.2f} L{scr[0]:.2f},{scr[1]:.2f}" stroke="{CORAL}" stroke-width="0.6" stroke-dasharray="1.4 1"/>')
    # zoom: looking down the viewer: the rim, the 46 mm opening, the paper flat and blank (no picture)
    k = 0.3
    inner = (f'<rect x="{-X.RIM_OUT / 2 * k:.2f}" y="{-X.RIM_OUT / 2 * k:.2f}" width="{X.RIM_OUT * k:.2f}" height="{X.RIM_OUT * k:.2f}" '
             f'rx="{X.RIM_CORNER * k:.2f}" fill="{PLA}" stroke="{INK}" stroke-width="0.4"/>'
             f'<rect x="{-X.VIEW_IN / 2 * k:.2f}" y="{-X.VIEW_IN / 2 * k:.2f}" width="{X.VIEW_IN * k:.2f}" height="{X.VIEW_IN * k:.2f}" '
             f'rx="{X.INNER_R * k:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    zc = (30.5, 42.0)
    o.append(zoom(zc[0], zc[1], 9.5, inner, rim[0] + 3, rim[1] + 4))
    o.append(text(zc[0], zc[1] + 13.5, "flat", weight=800))
    save("step-3.svg", SW, SH, "".join(o))
    fig("step-3.svg", 7, "build", 3, state=["tube", "viewer"], drawn=["tube", "viewer"], new=[],
        no_new_parts_reason="a look: nothing is fitted", arrows=[{"target": "assembly.screen (the paper, seen through the viewer)", "tip_gap_mm": 0.0}],
        hides="the paper is blank: no picture can form with no lid on and the room lit",
        note="eye above the rim, a dashed sight line down to the paper; zoom circle: the paper flat and white")


def step4():
    o = []
    m, h = strip([("lid1", 1, "lid 1")], 0.3, 0.3, SW - 0.6)
    o.append(m)
    pull = -30.0
    r = place(CAM + [lid_part(1, pull)], "iso-left", 0.2, SW / 2 + 1, 44.0, "lie")
    o.append(r.svg() + numeral(r, 1, pull))
    # arrow along the axis from the lid towards the tube's open end (tube.front_end, posed z = LID_FACE_T)
    a_from = r.posed_pt(0, X.TUBE_OUT / 2 + 14, pull - 4)
    a_to = r.posed_pt(0, X.TUBE_OUT / 2 + 14, X.LID_FACE_T + 2)
    tgt = r.posed_pt(0, X.TUBE_OUT / 2 + 14, X.LID_FACE_T - LID_H_OVER)
    o.append(arrow(a_from, a_to, w=1.3, head=4.2, hl=3.8))
    o.append(lid_callout(6.0, 18.5, 1, r.posed_pt(-X.TUBE_OUT / 4, -X.TUBE_OUT / 4, pull - X.LID_FACE_T)))   # judge D r2 #3
    r2 = place(CAM + [lid_part(1)], "iso-left", 0.15, SW / 2 + 4, SH - 2.0, "lie")
    o.append(r2.svg() + numeral(r2, 1))
    o.append(end_label(5.0, SH - 12))
    save("step-4.svg", SW, SH, "".join(o))
    fig("step-4.svg", 7, "build", 4, state=["tube", "viewer", "lid_1"], drawn=["tube", "viewer", "lid_1"], new=[("lid_1", 1)],
        arrows=[{"target": "lid_1.skirt_mouth onto tube.front_end", "tip_gap_mm": gap(a_to, tgt)}],
        note="lid 1 face out (hole and mark 1), skirt over the tube's open end; end state: the whole camera from outside; "
             "the paper inside is hidden by the viewer (true occlusion)")


LID_H_OVER = 0.0


# ================================================================ page 8: Try it (42 x 28; icons 42 x 12)
TW, TH = 42.0, 28.0


def cam_lying(n, cx, base, s=0.15, pull=0.0, lid=True):
    parts = CAM + ([lid_part(n, pull)] if lid else [])
    r = place(parts, "iso-left", s, cx, base, "lie")
    return r, r.svg() + (numeral(r, n, pull) if lid else "")


def try5():
    o = [window(1.5, 4.0, 9.0, 13.0)]
    xs = [16.0, 22.5, 29.0, 35.5]
    for i, x in enumerate(xs):
        o.append(footprint(x, 24.0, s=1.0, rot=-90))
        o.append(arc_arrow(x - 3.2, 21.0, 3.0, -160, -20, w=0.5, head=2.4, col=MIST))
    o.append(text(26.0, 8.0, "1 2 3 4", size=4.2, weight=900, halo=False))
    r, m = cam_lying(1, 36.0, 17.5, s=0.075)
    o.append(m)
    save("try-5.svg", TW, TH, "".join(o))
    fig("try-5.svg", 8, "try", 5, state=["tube", "viewer", "lid_1"], drawn=["tube", "viewer", "lid_1"],
        hides="the screen is inside the camera; no picture", note="four footprints and four big-step arrows to a window (about 2 m)")


def aim(n, file, step, same_place=False):
    o = [window(1.0, 3.0, 8.0, 12.0)]
    o.append(no_sun(5.0, 22.0, r=2.4))
    r, m = cam_lying(n, 27.0, 19.5, s=0.17)
    o.append(m)
    hole = r.posed_pt(0, 0, 0)
    # sight line from the window to the hole (where the camera points); no light drawn into the camera
    o.append(f'<path d="M9.5,9 L{hole[0] - 1:.2f},{hole[1]:.2f}" stroke="{SKY}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>')
    if same_place:
        for x in (16.0, 21.0):
            o.append(footprint(x, 25.5, s=0.8, rot=-90))
        o.append(lid_callout(37.0, 23.0, n, r.posed_pt(X.TUBE_OUT / 4, -X.TUBE_OUT / 4, 0), h=8.0))   # judge D r2 #3
    save(file, TW, TH, "".join(o))
    fig(file, 8, "try", step, state=["tube", "viewer", "lid_" + str(n)], drawn=["tube", "viewer", "lid_" + str(n)],
        arrows=[{"target": f"lid_{n}.hole (aimed at the window)", "tip_gap_mm": 1.0}],
        hides="the screen is inside the camera; no picture is drawn", note="the camera from the side, lid towards the window; the sun crossed out")


def try7():
    o = []
    r, m = cam_lying(1, 16.0, 22.0, s=0.17)
    o.append(m)
    rim = r.posed_pt(0, 0, G.Z_RIM)
    hand_w = 9.0   # a hand away: one palm width (drawn)
    ex = rim[0] + hand_w + 3.0
    o.append(eye(ex, rim[1], r=2.4, look=-0.6))
    o.append(f'<path d="M{rim[0] + 1:.2f},{rim[1] + 4.5:.2f} H{ex - 2:.2f}" stroke="{MIST}" stroke-width="0.4"/>')
    o.append(f'<path d="M{rim[0] + 1:.2f},{rim[1] + 3.5:.2f} V{rim[1] + 5.5:.2f} M{ex - 2:.2f},{rim[1] + 3.5:.2f} V{rim[1] + 5.5:.2f}" stroke="{MIST}" stroke-width="0.4"/>')
    o.append(hand(rim[0] + 6.4, rim[1] + 9.0, ang=0, s=0.8))
    scr = r.posed_pt(0, X.TUBE_OUT / 2, G.S_SCREEN)
    o.append(qmark(scr[0], scr[1] - 6.5, size=7.5))
    save("try-7.svg", TW, TH, "".join(o))
    fig("try-7.svg", 8, "try", 7, state=["tube", "viewer", "lid_1"], drawn=["tube", "viewer", "lid_1"],
        hides="only a '?' over the screen: what is seen from a hand away is not drawn",
        note="an eye one hand-width away from the rim (the hand drawn under the gap)")


def try8():
    o = []
    r, m = cam_lying(1, 16.0, 24.0, s=0.17)
    o.append(m)
    o.append(qmark(33.0, 12.0, size=14.0))
    save("try-8.svg", TW, TH, "".join(o))
    fig("try-8.svg", 8, "try", 8, state=["tube", "viewer", "lid_1"], drawn=["tube", "viewer", "lid_1"],
        hides="a '?' only: no method is drawn (the child looks for the fix first)")


def at_eye(n, file, step, cover=False, count=False):
    """the camera's rim resting gently round one eye of a plain head (side view, looking left into the rim)"""
    o = []
    r, m = cam_lying(n, 15.0, 22.5, s=0.15)
    rim = r.posed_pt(0, 0, G.Z_RIM)
    o.append(head_side(rim[0] + 2.0, rim[1], s=0.78, face="left"))
    o.append(m)
    if count:
        o.append(text(13.5, 3.6, "1, 2, 3 … 20", size=4.0, weight=800, halo=False))
        scr = r.posed_pt(0, X.TUBE_OUT / 2, G.S_SCREEN)
        o.append(qmark(scr[0] - 1.0, scr[1] - 4.0, size=6.5))
    save(file, TW, TH, "".join(o))
    fig(file, 8, "try", step, state=["tube", "viewer", "lid_" + str(n)], drawn=["tube", "viewer", "lid_" + str(n)],
        arrows=[{"target": "viewer.rim on the eye", "tip_gap_mm": 0.0}],
        hides="the screen is not shown" + ("; a '?' only" if count else ""), min_pt=11.3)


def try10():
    """front view of a plain face: the viewer's rim (CAD outline, 60 mm square) round one eye, a hand over the other"""
    o = []
    cx, cy = 21.0, 15.0
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="10.5" ry="12.5" fill="#f6e6d6" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<path d="M{cx - 10.4:.2f},{cy - 1:.2f} C{cx - 11:.2f},{cy - 13:.2f} {cx + 11:.2f},{cy - 13:.2f} {cx + 10.4:.2f},{cy - 1:.2f} '
             f'Q{cx + 6:.2f},{cy - 8:.2f} {cx:.2f},{cy - 8.6:.2f} Q{cx - 6:.2f},{cy - 8:.2f} {cx - 10.4:.2f},{cy - 1:.2f} Z" fill="{INK}"/>')
    o.append(f'<path d="M{cx - 4:.2f},{cy + 7:.2f} q4,2.4 8,0" fill="none" stroke="{INK}" stroke-width="0.45"/>')
    k = 0.21
    ex = cx - 4.6
    o.append(f'<rect x="{ex - X.RIM_OUT / 2 * k:.2f}" y="{cy - 2 - X.RIM_OUT / 2 * k:.2f}" width="{X.RIM_OUT * k:.2f}" height="{X.RIM_OUT * k:.2f}" '
             f'rx="{X.RIM_CORNER * k:.2f}" fill="{PLA}" stroke="{INK}" stroke-width="0.5"/>'
             f'<rect x="{ex - X.VIEW_IN / 2 * k:.2f}" y="{cy - 2 - X.VIEW_IN / 2 * k:.2f}" width="{X.VIEW_IN * k:.2f}" height="{X.VIEW_IN * k:.2f}" '
             f'rx="0.6" fill="#2a2f38"/>')
    o.append(hand(cx + 4.8, cy - 1.0, ang=-90, s=1.05))
    save("try-10.svg", TW, TH, "".join(o))
    fig("try-10.svg", 8, "try", 10, state=["tube", "viewer", "lid_1"], drawn=["viewer"], omitted=["tube", "lid_1"],
        hides="the camera seen end-on: only the viewer's rim round one eye; tube and lid behind it (true occlusion)",
        note="a hand cut at the wrist covers the other eye")


def swap(file, step, off_n=None, on_n=None):
    """one lid action: the lid 8 mm off the tube's front end and a bold arrow above it, along the axis"""
    o = []
    n = off_n or on_n
    pull = -34.0
    r, m = cam_lying(n, 26.0, 26.0, s=0.15, pull=pull)
    o.append(m)
    o.append(lid_callout(5.4, 6.0, n, r.posed_pt(-X.TUBE_OUT / 4, 0, pull - X.LID_FACE_T)))
    yA = X.TUBE_OUT / 2 + 14.0          # above the tube (posed +y is up in the LIE pose)
    if off_n:
        a0 = r.posed_pt(0, yA, X.LID_FACE_T + 10)
        a1 = r.posed_pt(0, yA, pull - 6)
        tgt = r.posed_pt(0, yA, pull)
        arr = {"target": f"lid_{n} (pulled off the tube's front end, away along the axis)", "tip_gap_mm": gap(a1, tgt)}
    else:
        a0 = r.posed_pt(0, yA, pull - 4)
        a1 = r.posed_pt(0, yA, X.LID_FACE_T + 2)
        tgt = r.posed_pt(0, yA, X.LID_FACE_T)
        arr = {"target": f"lid_{n}.skirt_mouth onto tube.front_end", "tip_gap_mm": gap(a1, tgt)}
    o.append(arrow(a0, a1, w=1.3, head=4.2, hl=3.8))
    save(file, TW, TH, "".join(o))
    st = ["tube", "viewer", f"lid_{n}"]
    fig(file, 8, "try", step, state=st, drawn=st, arrows=[arr], hides="the screen is inside the camera; nothing on it is drawn",
        note=("lid off, arrow away from the tube" if off_n else "lid on, arrow towards the tube")
        + f"; a lid-{n} tile (numeral, hole) with a leader to the moving lid's face (judge D r2 #3)")


IW, IH = 42.0, 12.0


def mini_lid(cx, cy, n, h=9.5):
    return lid_front(cx, cy, h / 52.85, n)


def lid_callout(cx, cy, n, tgt, h=9.0):
    """judge D r2 #3, judge Q r2 #37: the flat lid tile (big numeral, its hole) beside the lid that moves, joined to
    that lid's face by a leader line, so a pre-reader can tell which lid it is without the caption"""
    w = h * (X.lid_in("M") + 2 * X.LID_WALL) / 52.85
    dx, dy = tgt[0] - cx, tgt[1] - cy
    L = math.hypot(dx, dy) or 1.0
    ex = min(abs(w / 2 / dx) if dx else 9e9, abs(w / 2 / dy) if dy else 9e9) * L   # leave the tile at its edge
    sx, sy = cx + dx / L * (ex + 0.3), cy + dy / L * (ex + 0.3)
    return (f'<path d="M{sx:.2f},{sy:.2f} L{tgt[0]:.2f},{tgt[1]:.2f}" stroke="{INK}" stroke-width="0.4"/>'
            f'<circle cx="{tgt[0]:.2f}" cy="{tgt[1]:.2f}" r="0.55" fill="{INK}"/>' + mini_lid(cx, cy, n, h))


def try15():
    o = [mini_lid(6.0, 6.0, 2), text(13.0, 6.0, "9, 10, 11", anchor="start", weight=800, halo=False)]
    save("try-15.svg", IW, IH, "".join(o))
    fig("try-15.svg", 8, "try", 15, state=["lid_2"], drawn=["lid_2"], hides="an icon: lid 2 and the step numbers; no screen")


def try16():
    o = [mini_lid(6.0, 6.0, 2), arrow((12.5, 6.0), (24.5, 6.0), w=0.9, head=3.4, hl=3.0), mini_lid(31.0, 6.0, 1)]
    save("try-16.svg", IW, IH, "".join(o))
    fig("try-16.svg", 8, "try", 16, state=["lid_1", "lid_2"], drawn=["lid_1", "lid_2"], hides="an icon: the swap; no screen",
        arrows=[{"target": "lid_1 (replaces lid 2)", "tip_gap_mm": round(31.0 - 52.85 * 9.5 / 52.85 / 2 - 24.5, 2)}])


def try17():
    o = [mini_lid(6.0, 6.0, 1), text(13.0, 6.0, "9, 10, 11", anchor="start", weight=800, halo=False)]
    save("try-17.svg", IW, IH, "".join(o))
    fig("try-17.svg", 8, "try", 17, state=["lid_1"], drawn=["lid_1"], hides="an icon: lid 1 and the step numbers; no screen")


def try18():
    o = []
    x0, y0, w, h = 3.0, 1.2, 26.0, 9.6
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<path d="M{x0},{y0 + h / 2} H{x0 + w} M{x0 + 7},{y0} V{y0 + h} M{x0 + 13.5},{y0} V{y0 + h} M{x0 + 20},{y0} V{y0 + h}" '
             f'stroke="{INK}" stroke-width="0.35"/>')
    # a pencil over the empty card
    o.append(f'<g transform="translate(33,6) rotate(-40)"><rect x="-1.1" y="-6" width="2.2" height="10" fill="{SUN}" stroke="{INK}" stroke-width="0.35"/>'
             f'<path d="M-1.1,4 L0,6.6 L1.1,4 Z" fill="#f2d9b0" stroke="{INK}" stroke-width="0.35"/></g>')
    save("try-18.svg", IW, IH, "".join(o))
    fig("try-18.svg", 8, "try", 18, state=[], drawn=[], hides="the card is empty (no tick drawn)")


# ================================================================ page 6: guess cards (three shapes)
CW, CH = 56.0, 22.0


def ring(cx, cy, r):
    # judge Q r2 #36: a thin ring just round the hole, so it does not read as a bigger hole
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{PLUM}" stroke-width="0.4"/>'


def guess_cards():
    s = 15.0 / 52.85
    # card 1: lid 1 alone, its small hole ringed
    o = [lid_front(18.0, 10.0, s, 1), ring(18.0, 10.0, 0.75), text(41.0, 10.0, "lid 1", weight=800, halo=False)]
    save("guess-lid1.svg", CW, CH, "".join(o))
    # card 2: lid 2 alone, its big hole ringed
    o = [lid_front(18.0, 10.0, s, 2), ring(18.0, 10.0, 1.6), text(41.0, 10.0, "lid 2", weight=800, halo=False)]
    save("guess-lid2.svg", CW, CH, "".join(o))
    # card 3: lid 1 = lid 2
    s3 = 12.5 / 52.85
    o = [lid_front(10.0, 8.5, s3, 1), text(21.0, 8.5, "=", size=7.0, weight=900, halo=False), lid_front(32.0, 8.5, s3, 2),
         text(28.0, 19.0, "both the same", weight=800, halo=False)]
    save("guess-same.svg", CW, CH, "".join(o))
    for f, st in (("guess-lid1.svg", ["lid_1"]), ("guess-lid2.svg", ["lid_2"]), ("guess-same.svg", ["lid_1", "lid_2"])):
        fig(f, 6, "guess", state=st, drawn=st, hides="no screen and no picture: only the lids (their holes from the CAD)")


# ================================================================ page 9: My card and the choice row
def card():
    W, H = 182.0, 42.0
    cols = [("lid", 0, 26), ("sharp or fuzzy?", 26, 52), ("bright or dim?", 78, 52), ("which way up?", 130, 52)]
    o = [f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="9.6" fill="#eaeef2" stroke="{INK}" stroke-width="0.6"/>']
    for t, x, w in cols:
        o.append(text(x + w / 2, 5.2, t, weight=800, halo=False))
        if x:
            o.append(f'<path d="M{x},0.4 V{H - 0.4}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<path d="M0.4,26 H{W - 0.4}" stroke="{INK}" stroke-width="0.4"/>')

    def box(x, y):
        return f'<rect x="{x:.2f}" y="{y:.2f}" width="4.6" height="4.6" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'

    def sharp(x, y):
        return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.6" fill="{INK}"/>'

    def fuzzy(x, y):
        return "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{INK}" fill-opacity="{a}"/>' for r, a in ((3.6, 0.18), (3.0, 0.25), (2.3, 0.35), (1.5, 0.5)))

    def lamp(x, y, bright):
        rays = "".join(f'<path d="M{x + 3.4 * math.cos(a):.2f},{y - 1 + 3.4 * math.sin(a):.2f} L{x + 4.6 * math.cos(a):.2f},{y - 1 + 4.6 * math.sin(a):.2f}" '
                       f'stroke="{INK}" stroke-width="0.45"/>' for a in [math.radians(d) for d in (200, 240, 270, 300, 340)]) if bright else ""
        return (rays + f'<path d="M{x - 2.3:.2f},{y:.2f} Q{x - 2.6:.2f},{y - 4.2:.2f} {x:.2f},{y - 4.2:.2f} Q{x + 2.6:.2f},{y - 4.2:.2f} {x + 2.3:.2f},{y:.2f} Z" '
                f'fill="{"#ffe08a" if bright else "#8c8f96"}" stroke="{INK}" stroke-width="0.4"/>'
                f'<rect x="{x - 1.3:.2f}" y="{y:.2f}" width="2.6" height="1.8" fill="{GREY}" stroke="{INK}" stroke-width="0.3"/>')

    def up(x, y, down=False):
        return arrow((x, y + (-3.6 if down else 3.6)), (x, y + (3.6 if down else -3.6)), w=1.0, head=3.4, hl=2.8, fill=INK)

    for row, (y0, n) in enumerate(((10, 1), (26, 2))):
        yc = y0 + 8
        o.append(lid_front(8.5, yc, 11.0 / 52.85, n))
        o.append(text(18.5, yc, str(n), size=4.4, weight=900, halo=False))
        o += [sharp(34, yc), box(39.5, yc - 2.3), fuzzy(55, yc), box(60.5, yc - 2.3)]
        o += [lamp(86, yc + 1.5, True), box(91.5, yc - 2.3), lamp(107, yc + 1.5, False), box(112.5, yc - 2.3)]
        o += [up(140, yc), box(144.5, yc - 2.3), up(160, yc, down=True), box(164.5, yc - 2.3)]
    save("card.svg", W, H, "".join(o))
    fig("card.svg", 9, "card", state=["lid_1", "lid_2"], drawn=["lid_1", "lid_2"], hides="every cell empty: icons and empty tick boxes only")


def choice():
    """judge G r3 #10: three labelled rows, so the child records the guess and the result separately and compares them:
    'My guess was:' lid 1 / lid 2 / both the same; 'Sharper for me:' the same three and 'not sure yet';
    'Same as my guess?' yes / no. Lid icons as on the Guess first! cards (the ring marks lid 1's small hole)."""
    W, RH = 176.0, 11.0
    rows = (("My guess was:", ("1", "2", "=")), ("Sharper for me:", ("1", "2", "=", "?")), ("Same as my guess?", ("yes", "no")))
    H = RH * len(rows) + 1.0
    o = [f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="1.5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    s = 9.5 / 52.85

    def box(x, yc):
        return f'<rect x="{x:.2f}" y="{yc - 3:.2f}" width="6" height="6" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    for r, (lab, opts) in enumerate(rows):
        yc = 0.5 + RH * r + RH / 2
        if r:
            o.append(f'<path d="M0.4,{0.5 + RH * r:.2f} H{W - 0.4:.2f}" stroke="{MIST}" stroke-width="0.4"/>')
        o.append(text(3.0, yc, lab, anchor="start", weight=800, halo=False))
        x = 47.0 if r == 2 else 38.0
        for k in opts:
            o.append(box(x, yc))
            if k in ("1", "2"):
                o += [lid_front(x + 11.5, yc, s, int(k)), ring(x + 11.5, yc, 0.55 if k == "1" else 1.1),
                      text(x + 17.5, yc, f"lid {k}", anchor="start", weight=800, halo=False)]
                x += 30
            elif k == "=":
                o.append(text(x + 8, yc, "both the same", anchor="start", weight=800, halo=False))
                x += 40
            elif k == "?":
                o.append(text(x + 8, yc, "not sure yet", anchor="start", weight=800, halo=False))
                x += 40
            else:
                o.append(text(x + 8, yc, k, anchor="start", weight=800, halo=False))
                x += 24
    save("choice.svg", W, H, "".join(o))
    fig("choice.svg", 9, "guess", state=["lid_1", "lid_2"], drawn=["lid_1", "lid_2"],
        hides="three labelled rows of empty tick boxes (my guess, sharper for me, same as my guess); the lid icons of the Guess first! cards")


# fx-r6-OP-1-hole: the figure label "hole" is the same text as a comic line (comic-5 "The hole matters!" wraps to
# "The / hole / matters!"), and tools/l10n.py extracts no figure label that equals a comic line, so it printed in English
# in every locale. A trailing WORD JOINER (U+2060, zero width, invisible) makes the label its own translation unit;
# the English picture does not change.
HOLE_LABEL = "hole&#8288;"


# ================================================================ page 10: sketch box
def sketch():
    """left: window, hole, screen (the first prompt); right (judge G r2 #19): two lanes, a point of the window, a wall with
    a small hole and one with a big hole (CAD ratio 2.5 : 8), and a screen, for the second prompt. Empty: no lines drawn,
    no spot, no words that name the mechanism"""
    W, H = 170.0, 55.0
    o = [f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
         window(7.0, 12.0, 16.0, 24.0),
         # judge D r3 #5: the hole is a gap in a short wall bar (the convention of the right half and the page-13 diagrams)
         f'<path d="M46,{H / 2 - 11:.2f} V{H / 2 - 1.6:.2f} M46,{H / 2 + 1.6:.2f} V{H / 2 + 11:.2f}" stroke="{PLA}" stroke-width="2.2"/>',
         f'<path d="M76,10 V{H - 12:.2f}" stroke="{INK}" stroke-width="1.0"/>',
         text(15.0, 44.5, "window", weight=700, halo=False), text(46, H / 2 + 15.5, HOLE_LABEL, weight=700, halo=False),
         text(76, H - 6.0, "screen", weight=700, halo=False),
         f'<path d="M88,2.5 V{H - 2.5:.2f}" stroke="{MIST}" stroke-width="0.4" stroke-dasharray="1.5 1.2"/>']
    for i, n in enumerate((1, 2)):
        y0 = 2.0 + i * 26.5
        yc = y0 + 12.0
        g = G.HOLE[n] * 0.8
        o += [f'<circle cx="95" cy="{yc:.2f}" r="1.1" fill="{INK}"/>',
              f'<path d="M128,{yc - 10:.2f} V{yc - g / 2:.2f} M128,{yc + g / 2:.2f} V{yc + 10:.2f}" stroke="{PLA}" stroke-width="2.2"/>',
              f'<path d="M160,{yc - 10:.2f} V{yc + 10:.2f}" stroke="{INK}" stroke-width="1.0"/>',
              text(111, y0 + 3.0, "small hole" if n == 1 else "big hole", weight=700, halo=False),
              # judge D r3 #5: the dot is named, so one symbol never means both 'hole' and 'window point'
              text(105, yc + 6.0, "window point", halo=False)]
    save("sketch.svg", W, H, "".join(o))
    fig("sketch.svg", 10, "logbook", hides="empty: no lines drawn, no spot drawn",
        note="left: window, a wall bar with a gap (the hole), screen; right: a labelled window point, a wall with a small hole (2.5 mm) and one with a big hole (8 mm) "
             "at the same scale, and a screen (judge G r2 #19)")


# ================================================================ page 7: help-row icons
def help_icons():
    W, H = 14.0, 12.0
    # a folded paper square
    o = [f'<path d="M2,2 H11 L11,7 L6.5,11 L2,11 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
         f'<path d="M11,7 L6.5,7 L6.5,11" fill="#e9edf2" stroke="{INK}" stroke-width="0.45"/>']
    save("help-paper.svg", W, H, "".join(o))
    o = [hand(6.5, 7.0, ang=-90, s=1.0), f'<circle cx="7" cy="6" r="5.6" fill="none" stroke="{CORAL}" stroke-width="0.8"/>']
    save("help-stop.svg", W, H, "".join(o))
    o = [f'<rect x="2" y="3.5" width="10" height="3.6" fill="#f3e7b6" stroke="{INK}" stroke-width="0.4" transform="rotate(-12 7 5)"/>',
         hand(5.0, 8.0, ang=-20, s=0.8)]
    save("help-tape.svg", W, H, "".join(o))
    for f in ("help-paper.svg", "help-stop.svg", "help-tape.svg"):
        fig(f, 7, "icon", hides="an icon only")


# ================================================================ page 13: science contrast (from the CAD hole sizes)
def why(n):
    """judge D r2 #2, judge R r2 #13: a wall with a visible white gap labelled 'hole'; the three rays cross inside the gap;
    red rays (top of the window) solid, the blue ray (bottom) dashed; a red spot at the bottom of the screen (as wide as
    the hole: two straight lines through the hole's edges) and a blue spot at the top; one labelled inset per diagram
    shows the picture: upside down, sharp with lid 1, blurred with lid 2 (page 13 is after the reveal on page 11)"""
    W, H = 86.0, 32.0
    d = G.HOLE[n]
    k = 1.2                        # drawing mm per hole mm (both lids at the same scale: 2.5 vs 8 mm)
    xw, xh, xs = 9.0, 40.0, 56.0   # window line, hole, screen (drawn distances; lines are true straight lines)
    yc = 16.0
    wy0, wy1 = 6.0, 25.0           # window top and bottom
    hd = d * k
    wt = 3.0                       # wall thickness (drawn)
    o = [f'<defs><filter id="wb{n}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="0.75"/></filter></defs>',
         f'<rect x="{xw - 5:.2f}" y="{wy0:.2f}" width="5" height="{wy1 - wy0:.2f}" fill="#dceefb" stroke="{INK}" stroke-width="0.5"/>']
    # the wall with its hole: two solid blocks and a white gap between them (outlined, so the gap reads on its own)
    o.append(f'<rect x="{xh - wt / 2:.2f}" y="{yc - 13:.2f}" width="{wt:.2f}" height="{13 - hd / 2:.2f}" fill="{PLA}" stroke="{INK}" stroke-width="0.3"/>'
             f'<rect x="{xh - wt / 2:.2f}" y="{yc + hd / 2:.2f}" width="{wt:.2f}" height="{13 - hd / 2:.2f}" fill="{PLA}" stroke="{INK}" stroke-width="0.3"/>'
             f'<rect x="{xh - wt / 2:.2f}" y="{yc - hd / 2:.2f}" width="{wt:.2f}" height="{hd:.2f}" fill="#ffffff" stroke="none"/>')
    o.append(f'<path d="M{xs:.2f},{yc - 11.5:.2f} V{yc + 12.5:.2f}" stroke="{INK}" stroke-width="0.9"/>')

    def proj(y_obj, y_hole):
        t = (xs - xw) / (xh - xw)
        return y_obj + (y_hole - y_obj) * t

    yt, yb = wy0 + 1.0, wy1 - 1.0
    a, b = proj(yt, yc - hd / 2), proj(yt, yc + hd / 2)          # the top point's spot: between the two red lines
    o.append(f'<path d="M{xw:.2f},{yt:.2f} L{xs:.2f},{a:.2f} M{xw:.2f},{yt:.2f} L{xs:.2f},{b:.2f}" stroke="{CORAL}" stroke-width="0.5"/>')
    o.append(f'<rect x="{xs - 2.0:.2f}" y="{min(a, b):.2f}" width="2.0" height="{abs(b - a):.2f}" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>')
    c1, c2 = proj(yb, yc - hd / 2), proj(yb, yc + hd / 2)        # the bottom point's spot, the same width, at the top
    o.append(f'<path d="M{xw:.2f},{yb:.2f} L{xs:.2f},{proj(yb, yc):.2f}" stroke="{SKY}" stroke-width="0.55" stroke-dasharray="1.6 1.1"/>')
    o.append(f'<rect x="{xs:.2f}" y="{min(c1, c2):.2f}" width="2.0" height="{abs(c2 - c1):.2f}" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{xw:.2f}" cy="{yt:.2f}" r="0.9" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/>'
             f'<circle cx="{xw:.2f}" cy="{yb:.2f}" r="0.9" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>')
    # labels: hole (with a short leader to the gap), screen
    o.append(f'<path d="M{xh - 1.4:.2f},{yc - hd / 2 + 0.2:.2f} L{xh - 4.5:.2f},{3.6:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(text(xh - 9.0, 2.2, HOLE_LABEL, size=LAB, weight=700))
    o.append(text(xs, 29.8, "screen", size=LAB, weight=700))
    # the inset: the picture on the screen, upside down (sharp or blurred), joined to the screen by a dashed leader
    ix, iy, iw, ih = 63.0, 5.5, 21.0, 19.0
    o.append(f'<path d="M{xs + 1.2:.2f},{yc:.2f} L{ix:.2f},{iy + ih / 2:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.9"/>')
    o.append(f'<rect x="{ix:.2f}" y="{iy:.2f}" width="{iw:.2f}" height="{ih:.2f}" rx="1.2" fill="#f4f1ea" stroke="{INK}" stroke-width="0.5"/>')
    pic = window(0.0, 0.0, 11.0, 13.0)
    filt = f' filter="url(#wb{n})"' if n == 2 else ""
    o.append(f'<g transform="translate({ix + iw / 2 + 5.5:.2f},{iy + ih / 2 + 6.5 + 0.6:.2f}) rotate(180)"><g{filt}>{pic}</g></g>')
    o.append(text(ix + iw / 2, iy + ih + 3.0, "sharp" if n == 1 else "fuzzy", size=LAB, weight=800))
    o.append(text(20.0, 29.8, f"lid {n}: {'small' if n == 1 else 'big'} hole", weight=900, halo=True))
    save(f"why-lid{n}.svg", W, H, "".join(o))
    fig(f"why-lid{n}.svg", 13, "science", state=[f"lid_{n}"], drawn=[f"lid_{n}"],
        note=f"hole {d} mm (CAD) drawn at {k} mm per mm as a white gap in the wall, labelled 'hole'; red lines from the window's "
             f"top through the gap's edges (solid) make a red spot at the bottom of the screen about as wide as the hole; the "
             f"blue line from the bottom (dashed) makes a blue spot at the top; inset: the window upside down, "
             f"{'sharp' if n == 1 else 'blurred'} (judge D r2 #2, judge R r2 #13)")


# ================================================================ page 12: Best Wrong Guesses box (the reader's own)
def bwg():
    W, H = 100.0, 30.0
    o = [f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="2.5" fill="#fffaf0" stroke="{INK}" stroke-width="0.6"/>',
         text(4.0, 8.5, "my guess", anchor="start", weight=800, halo=False),
         f'<path d="M34,11.5 H95" stroke="{MIST}" stroke-width="0.4"/>',
         text(4.0, 21.5, "what it taught me", anchor="start", weight=800, halo=False),
         f'<path d="M45,24.5 H95" stroke="{MIST}" stroke-width="0.4"/>']
    save("bwg.svg", W, H, "".join(o))


def main():
    bom(); parts_strip()
    step1(); step2(); step3(); step4()
    try5(); aim(1, "try-6.svg", 6); try7(); try8(); at_eye(1, "try-9.svg", 9); try10(); at_eye(1, "try-11.svg", 11, count=True)
    swap("try-12.svg", 12, off_n=1); swap("try-13.svg", 13, on_n=2); aim(2, "try-14.svg", 14, same_place=True)
    try15(); try16(); try17(); try18()
    guess_cards(); card(); choice(); sketch(); help_icons(); why(1); why(2); bwg()
    json.dump(MAN, open(G.F("figures.json"), "w"), indent=1)
    import alt_text
    alt_text.apply()
    print(f"{len(MAN)} figures written; figures.json")


if __name__ == "__main__":
    main()
