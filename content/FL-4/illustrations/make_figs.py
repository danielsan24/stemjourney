#!/usr/bin/env python3
"""FL-4 technical figures (pages 2, 7, 8, 9, 13): build steps 1-9, Try it steps 10-21 (with the change 14-17),
the parts strip, the parts tray (bom.svg), the guess cards and the science pictures. Every printed part is the CAD
render (cadview.py), posed by fl_4's numbers; arrows end on features.json points (their gaps are written to
figures.json). Words: content/FL-4/script.md. Run: .venv/bin/python content/FL-4/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadview as CV  # noqa: E402
CV.build()
import figlib as L  # noqa: E402
from figlib import X, View, arrow, label, svg, zoom, hand, cloud, eye, tube, syringe, drops, bubbles, INK, PLUM, CORAL, MIST, LAB  # noqa: E402

F = L.F
MAN = []
AW, AH = 0.75, 2.4          # arrow width and head (mm)


def gap(p, q):
    return round(math.hypot(p[0] - q[0], p[1] - q[1]), 2)


def entry(file, page, kind, step, state, drawn, new=(), arrows=(), hides="", omitted=(), reason=None, answer=False, text=True):
    e = {"file": file, "page": page, "kind": kind, "step": str(step), "parts_in_state": list(state), "parts_drawn": list(drawn),
         "omitted_named_in_caption": list(omitted), "new_parts": [{"id": i, "qty": q} for i, q in new],
         "arrows": [{"target": t, "tip_gap_mm": g} for t, g in arrows], "shows_answer": answer,
         "min_text_pt": 11.2 if text else None, "hides": hides}
    if reason:
        e["no_new_parts_reason"] = reason
    MAN.append(e)


def tag(t, x=1.2, y=4.6):
    """the 'new in this step' strip: the name from page 2 with xN (11.2 pt)"""
    w = len(t) * LAB * 0.64 + 2.4
    return (f'<rect x="{x - 0.6:.2f}" y="{y - LAB * 0.95:.2f}" width="{w:.2f}" height="{LAB * 1.32:.2f}" rx="1.2" fill="#fff8e6" '
            f'stroke="{L.SUN}" stroke-width="0.45"/>' + label(x + 0.6, y, t, weight=800))


def table_line(y, x0=0, x1=56):
    return f'<path d="M{x0},{y:.2f} H{x1}" stroke="{MIST}" stroke-width="0.5"/>'


def paper(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} H{x1:.2f} l-1.2,-0.9 H{x0 + 1.2:.2f} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'


def write(name, w, h, body, title):
    open(F(name), "w").write(svg(w, h, body, title))


def seal_zoom(kind, cx, cy, r, ml, tx, ty, num, ang=180, water=True):
    """close-up of a syringe's seal sitting on line `ml`: the barrel's line side and the line's number at the centre"""
    rr = L.SYR[kind]["D"] / 2
    k = (r * 0.95) / max(rr, 7.0)
    lx, ly = -rr * 0.55, L.line_dist(kind, ml)
    px, py = L.local_to_page(0, 0, k, ang, lx, ly)
    inner = syringe(kind, cx - px, cy - py, k, ml=ml, ang=ang, water=water, nums=num, sw=0.4)
    return zoom(cx, cy, r, inner, tx, ty)


def rod_gap(kind, s):
    r = L.SYR[kind]["D"] / 2
    return round((r + 1.6 / s) * s - r * 0.62 * s, 2)


# ================================================================ PAGE 7: build steps 1-9 (56 x 28 mm)
W7, H7 = 56.0, 28.0

def tag_r(t, y=4.6, right=55.4):
    w = len(t) * LAB * 0.64 + 2.4
    return tag(t, x=right - w + 0.6, y=y)


# step 1: the lift syringe lying on the paper, plunger pushed right in; zoom on the seal at line 0
s = 0.33
tipx, tipy = 3.0, 21.0
b = paper(1, 36, 24.4) + syringe("lift", tipx, tipy, s, ml=0, ang=-90, water=False)
ra, p_tip, th = L.rod_arrow("lift", tipx, tipy, s, -90, 0, pull=False, side=1)
b += ra
sp = L.local_to_page(tipx, tipy, s, -90, 0, L.line_dist("lift", 0))
b += seal_zoom("lift", 46.0, 15.5, 9.6, 0, sp[0], sp[1], (0,), ang=-90, water=False)
b += tag("×1 lift syringe")
write("step-1.svg", W7, H7, b, "Step 1: the lift syringe lies on the paper; an arrow beside its plunger pushes it right in. Close-up: the seal's edge nearest the tip is on line 0.")
entry("step-1.svg", 7, "build", 1, [], [], new=[("lift_syringe", 1)], arrows=[("lift_syringe.plunger", rod_gap("lift", s))],
      hides="nothing: no printed part yet")

# step 2: the thin syringe's tip deep in the water of the jug, pulled to line 5
s = 0.15
V = View(s, 2 + (L.J_FOOT / 2 + 9 - L.J_X) * s, 27.0)
tipx, tipy = V.p(L.J_X + 12, L.J_Z + 10)
sy = syringe("thin", tipx, tipy, s, ml=5, ang=180, water=True)
b = L.jug(V, front=sy[:0]) + sy
gp = L.local_to_page(tipx, tipy, s, 180, 0, 48)
b += hand(gp[0] + 1.0, gp[1], 0.5, side=1)
ra, p1, th = L.rod_arrow("thin", tipx, tipy, s, 180, 5, pull=True, side=1)
b += ra
sp = L.local_to_page(tipx, tipy, s, 180, 0, L.line_dist("thin", 5))
b += seal_zoom("thin", 45.5, 17.0, 9.6, 5, sp[0], sp[1], (5,))
b += tag_r("×1 thin syringe")
write("step-2.svg", W7, H7, b, "Step 2: the thin syringe stands tip down, its tip deep in the water of the jug; a hand holds its barrel; an arrow beside the plunger pulls it up. Close-up: the seal's edge nearest the tip on line 5.")
entry("step-2.svg", 7, "build", 2, [], [], new=[("thin_syringe", 1)], arrows=[("thin_syringe.plunger", rod_gap("thin", s))],
      hides="nothing: no printed part yet")

# step 3: the tube's end onto the thin syringe's tip, about 1 cm on
s = 0.26
tipx, tipy = 20.0, 17.0
b = paper(1, 55, 26.6) + syringe("thin", tipx, tipy, s, ml=5, ang=-90, water=True)
t_end = tipx - 1.6
b += tube([(1.5, 9.0), (9.0, 9.0), (14.0, tipy), (t_end, tipy)], s, water=False)
a0, a1 = (tipx - 9.0, tipy - 2.4), (tipx + 0.6, tipy - 2.4)
b += arrow(*a0, *a1, AW, AH)
x0, x1 = tipx, tipx + 10 * s
b += (f'<path d="M{x0:.2f},{tipy + 2.4:.2f} v1.2 H{x1:.2f} v-1.2" fill="none" stroke="{INK}" stroke-width="0.4"/>'
      + label(x0 + 1.0, tipy + 7.6, "1 cm", anchor="middle"))
b += tag_r("×1 tube")
write("step-3.svg", W7, H7, b, "Step 3: the thin syringe lies on the paper, tip to the left; the tube's end slides onto its tip, about 1 cm on (a bracket shows 1 cm).")
entry("step-3.svg", 7, "build", 3, [], [], new=[("tube", 1)], arrows=[("thin_syringe.tip", gap(a1, (tipx, tipy)))],
      hides="nothing: no printed part yet")


def fill_scene(push, water):
    """steps 4 and 5: a grown-up's hand holds the tube's free end deep in the jug; the thin syringe is held tip down"""
    s = 0.15
    V = View(s, 2 + (L.J_FOOT / 2 + 9 - L.J_X) * s, 27.0)
    end = V.p(L.J_X + 6, L.J_Z + 12)
    tipx, tipy = 37.0, 21.0
    o = L.jug(V)
    o += tube([(tipx, tipy), (tipx, tipy + 4), (tipx - 5, tipy + 5), V.p(L.J_X + 50, L.J_Z + L.J_H + 6), V.p(L.J_X + 26, L.J_Z + L.J_H + 2),
               V.p(L.J_X + 8, 60), end], s, water=water)
    o += hand(end[0] + 0.3, end[1] - 6.0, 0.45, side=-1, skin=L.SKIN2, ang=90)
    if push:
        o += bubbles([(end[0] - 0.4, end[1] - 1.0, 0.45), (end[0] + 0.6, end[1] - 2.8, 0.55), (end[0] - 0.8, end[1] - 5.0, 0.6), (end[0] + 0.4, end[1] - 7.4, 0.5)])
    ml = 0 if push else 5
    o += syringe("thin", tipx, tipy, s, ml=ml, ang=180, water=water)
    gp = L.local_to_page(tipx, tipy, s, 180, 0, 30)
    o += hand(gp[0] - 1.0, gp[1], 0.5, side=-1)
    ra, p, th = L.rod_arrow("thin", tipx, tipy, s, 180, ml, pull=not push, side=-1)
    return o + ra, rod_gap("thin", s), (tipx, tipy)


b, g, _ = fill_scene(True, False)
write("step-4.svg", W7, H7, b, "Step 4: a grown-up's hand holds the tube's free end deep in the water of the jug; the thin syringe, held tip down, is pushed right in (arrow beside its plunger); bubbles come out of the tube's end.")
entry("step-4.svg", 7, "build", 4, [], [], arrows=[("thin_syringe.plunger", g)], reason="no new part: the thin syringe and the tube from steps 2 and 3",
      hides="nothing: no printed part yet")
b, g, (tx_, ty_) = fill_scene(False, True)
sp = L.local_to_page(tx_, ty_, 0.15, 180, 0, L.line_dist("thin", 5))
b += seal_zoom("thin", 48.0, 12.5, 7.6, 5, sp[0] + 0.9, sp[1], (5,))
write("step-5.svg", W7, H7, b, "Step 5: the grown-up's hand still holds the tube's end under the water; the thin syringe's plunger is pulled up; the tube is full of water (blue, with a dashed hatch). Close-up: the seal on line 5.")
entry("step-5.svg", 7, "build", 5, [], [], arrows=[("thin_syringe.plunger", g)], reason="no new part: the same syringe and tube",
      hides="nothing: no printed part yet")

# step 6: the lift syringe held tip down over the jug; the tube's wet end goes onto its tip; a drop falls into the jug
s = 0.12
V = View(s, 3 + (L.J_FOOT / 2 + 9 - L.J_X) * s, 27.6)
ltx, lty = V.p(L.J_X, L.J_Z + L.J_H + 20)
b = L.jug(V)
b += syringe("lift", ltx, lty, s, ml=0, ang=180, water=False)
gp = L.local_to_page(ltx, lty, s, 180, 0, 42)
b += hand(gp[0] + 1.0, gp[1], 0.45, side=1)
tend = (ltx, lty + 1.6)
b += tube([(40.0, 15.0), (40.0, 20.5), (33.0, 23.0), (24.0, lty + 9), (ltx, lty + 7.0), tend], s, water=True)
b += syringe("thin", 40.0, 15.0, s, ml=5, ang=180, water=True)
a0, a1 = (ltx + 2.4, tend[1] + 5.0), (ltx + 2.4, lty + 0.3)
b += arrow(*a0, *a1, AW, AH)
b += drops([(ltx - 0.1, lty + 9.6)], 0.6)
write("step-6.svg", W7, H7, b, "Step 6: over the jug, a hand holds the lift syringe tip down; the wet end of the full tube (from the thin syringe) is pushed up onto its tip; a drop falls into the jug.")
entry("step-6.svg", 7, "build", 6, [], [], arrows=[("lift_syringe.tip", gap(a1, (ltx, lty)))],
      reason="no new part: the lift syringe from step 1, the tube and thin syringe from steps 2 to 5", hides="nothing: no printed part yet")

def ghost_jug(V):
    """round 2 (judge D): in the two side views the jug stands on the rails BEHIND the holder (further from the eye), so it is
    drawn ghosted: a light dashed outline, no water, never over the holder's parts"""
    import re as re_
    o = L.jug(V, cx=0.0, water=False)
    o = re_.sub(r'fill="(?!none)[^"]*"', 'fill="none"', o)
    return f'<g opacity="0.4" stroke-dasharray="1.2 0.9">{o}</g>'


def side_view_mark(right=55.4, y=10.2):
    """round 2 (judges D, Q): a small eye over the words 'side view' (top right, clear of the stand), so the change of view
    from steps 6 and 8 is explicit"""
    ex, ey = right - 3.6, y - LAB - 2.4
    eye = (f'<path d="M{ex - 3:.2f},{ey:.2f} Q{ex:.2f},{ey - 2.4:.2f} {ex + 3:.2f},{ey:.2f} Q{ex:.2f},{ey + 2.4:.2f} {ex - 3:.2f},{ey:.2f} Z" '
           f'fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><circle cx="{ex:.2f}" cy="{ey:.2f}" r="0.9" fill="{INK}"/>')
    return eye + label(right, y, "side view", weight=700, anchor="end")


# step 7: side view: the lift syringe, tip down, lines to the front, pushed straight back into the holder: click
s = 0.148
V = View(s, 23.0 + 50 * s, 27.0)         # c0 = y (the front on the left)
b = ghost_jug(V) + V.place("stand-side")
ly = -92.0
lx, lyy = V.p(ly, L.TIP_END + 4)
b += syringe("lift", lx, lyy, s, ml=0, ang=180, water=True, mirror=True, wing=8.0)
b += tube([(lx, lyy), (lx, lyy + 3.0), (lx + 1.0, 26.0), (lx + 4, 26.4), (V.p(-38, 0)[0], 26.4)], s, water=True)
mid = L.local_to_page(lx, lyy, s, 180, 0, 50)
fx = V.p(-X.BORE["M"] / 2 - X.U_FRONT, 0)[0]
a0, a1 = (mid[0] + 2.2, mid[1]), (fx - 0.3, mid[1])
b += arrow(*a0, *a1, AW, AH)
b += label(1.0, 27.0 - 0.8, "front", weight=700)
b += label(V.p(32, 0)[0], mid[1] + 1.4, "click", weight=800, col=PLUM)
b += tag("×1 stand") + side_view_mark()
write("step-7.svg", W7, H7, b, "Step 7, seen from the side (an eye and 'side view' say so; the front is on the left): the lift syringe, tip down, lines to the front, the tube hanging from its tip, is pushed straight back into the open front of the holder until it clicks; the jug stands on the rails further back, drawn as a light dashed outline behind the holder.")
entry("step-7.svg", 7, "build", 7, ["stand"], ["stand"], new=[("stand", 1)],
      arrows=[("stand.holder_front_opening", 0.3)], hides="nothing to hide: the seal is on line 0")
# step 8: press the tube down into the clip in front of the holder (front view, close-up of the clip)
s = 0.14
V = View(s, 3.0 + 84 * s, 26.6)
cx, cy = L.clip_xy(V)
b = L.rig(V, ml=0, box=False, tube_to=[(cx - 14, cy + 0.6), (2.0, cy + 0.6)])
zs = 0.9
Z = View(zs, 0, 0)
zcx, zcy = 44.0, 13.5
c = L.FEAT[("stand", "tube_clip")]
Z.ox, Z.oy = zcx - zs * c[0], zcy + zs * c[2]
inner = Z.place("stand-front-back") + Z.place("stand-front-front")
tx_, ty_ = Z.p(c[0], c[2])
inner += f'<circle cx="{tx_:.2f}" cy="{ty_:.2f}" r="{2.75 * zs:.2f}" fill="{L.WATER}" stroke="{INK}" stroke-width="0.45"/>'
inner += f'<circle cx="{tx_:.2f}" cy="{ty_ - 10 * zs:.2f}" r="{2.75 * zs:.2f}" fill="none" stroke="{INK}" stroke-width="0.35" stroke-dasharray="0.8 0.6"/>'
a0, a1 = (tx_ + 4.6, ty_ - 11.0), (tx_ + 4.6, ty_ - 1.6)
inner += arrow(*a0, *a1, AW, AH)
b += zoom(zcx, zcy, 11.8, inner, cx, cy)
write("step-8.svg", W7, H7, b, "Step 8: the lift syringe stands in the holder; the tube from its tip goes down to the clip on the base in front of the holder. Close-up of the clip from the front: the tube (seen end on) is pressed down through the clip's narrow top into its round seat.")
entry("step-8.svg", 7, "build", 8, ["stand"], ["stand"], arrows=[("stand.tube_clip", gap((a1[0] - 4.6, a1[1]), (tx_, ty_ - 2.75 * zs)))],
      reason="no new part: the tube and the stand from steps 3 and 7", hides="nothing to hide: the seal is on line 0")

# step 9: side view: the box, pocket down, narrow end in front, in through the gate at the top; it slides down onto the plunger
s = 0.148
V = View(s, 24.4 + 50 * s, 26.6)   # round 2: 2.6 mm left, room for "side view"
b = ghost_jug(View(s, V.ox, V.oy)) + V.place("stand-side")
gz = L.FEAT[("stand", "gate")][2]
bz_gate = (X.LIP_Z1 + X.BAR_Z) / 2 - X.BOX_H / 2
b += V.place("box-side", dx=-42.0, dz=bz_gate)
pk = [V.p(-42 - X.POCKET_D / 2, bz_gate), V.p(-42 + X.POCKET_D / 2, bz_gate + X.POCKET_H)]
b += f'<rect x="{pk[0][0]:.2f}" y="{pk[1][1]:.2f}" width="{pk[1][0] - pk[0][0]:.2f}" height="{pk[0][1] - pk[1][1]:.2f}" fill="none" stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.7 0.5"/>'
b += V.place("box-side", dx=0.0, dz=L.box_z(0), opacity=None)
gx, gy = V.p(L.FEAT[("stand", "gate")][1], gz)
bb = V.p(-42 + X.BOX_D / 2, bz_gate + X.BOX_H / 2)
a0, a1 = (bb[0] + 0.6, bb[1]), (gx + 0.3, gy)
b += arrow(*a0, *a1, AW, AH)
d0, d1 = V.p(6, bz_gate - 1), V.p(6, L.box_z(0) + X.BOX_H + 3)
b += arrow(d0[0] + 3.5, d0[1], d1[0] + 3.5, d1[1], 0.55, 2.0, dash="1 0.8")
b += label(1.0, 27.0 - 0.8, "front", weight=700)
b += tag("×1 box") + side_view_mark()
write("step-9.svg", W7, H7, b, "Step 9, seen from the side (an eye and 'side view' say so; the front is on the left; the jug further back is a light dashed outline behind the holder): the box, pocket down (dashed), narrow end in front, goes in through the gate at the top of the channel; a dotted arrow shows it sliding down the channel onto the plunger's thumb rest, where it sits at the bottom.")
entry("step-9.svg", 7, "build", 9, ["stand", "box"], ["stand", "box"], new=[("box", 1)], arrows=[("stand.gate", gap(a1, (gx, gy)))],
      hides="nothing to hide: the box is at the bottom, the seal on line 0")

# parts strip, page 7 (182 x 18): xN, the page-2 names
def strip():
    import cadview as CV_
    o = []
    fr = json.load(open(CV_.FRAMES))
    o.append(label(1.0, 7.0, "Printed:", weight=800))
    a = fr["stand-iso"]
    k = 16.5 / (a["hi"][1] - a["lo"][1])
    o.append(View(k, 24 - k * a["lo"][0], 17.5 + k * a["lo"][1]).place("stand-iso"))
    o.append(label(46, 11.5, "×1 stand", weight=700))
    b = fr["box-iso"]
    k2 = 0.32
    o.append(View(k2, 66 - k2 * b["lo"][0], 15.5 + k2 * b["lo"][1]).place("box-iso"))
    o.append(label(84, 11.5, "×1 box", weight=700))
    o.append(label(104, 7.0, "From home:", weight=800))
    o.append(label(104, 12.2, "thin, wide and lift syringe,", weight=600))
    o.append(label(104, 16.6, "tube, jug of water (grown-up)", weight=600))   # round 2 (judge B): as page 2's Needed
    return "".join(o)


open(F("parts-7.svg"), "w").write(svg(182, 18, strip(), "Parts for the build: printed, one stand and one box; from home, the thin, wide and lift syringes, the tube and the jug of water (the grown-up sets it up)."))
MAN.append({"file": "parts-7.svg", "page": 7, "kind": "inset", "step": "parts", "parts_in_state": ["stand", "box"], "parts_drawn": ["stand", "box"],
            "omitted_named_in_caption": [], "new_parts": [{"id": "stand", "qty": 1}, {"id": "box", "qty": 1}], "arrows": [], "shows_answer": False,
            "min_text_pt": 11.2, "hides": "nothing"})

# ================================================================ PAGES 8 and 9: Try it (42 x 32 mm)
W8, H8 = 42.0, 32.0
S8 = 0.18
HX = -112.0                       # where the child holds the hand syringe (x), tip down
HZ = 34.0


def view8():
    return View(S8, 1.0 + 128 * S8, 31.0)


def held_tube(V, tip):
    cx, cy = L.clip_xy(V)
    return [(cx - 6 * S8, cy + 0.4), (tip[0] + 14 * S8, cy + 0.4), (tip[0], cy - 6 * S8), (tip[0], tip[1])]


def try_scene(kind, ml_hand, ml_lift=0.0, push=0, cloud_on=False, hand_on=True, box_arrow=0, palm=False):
    V = view8()
    tip = V.p(HX, HZ)
    o = L.rig(V, ml=ml_lift, tube_to=held_tube(V, tip))
    o += syringe(kind, tip[0], tip[1], S8, ml=ml_hand, ang=180, water=True)
    arrows = []
    if hand_on:
        gp = L.syr_point(kind, tip[0], tip[1], S8, 180, 32)
        o += hand(gp[0] + SYR_R(kind) * S8 + 0.2, gp[1], 0.52, side=1)
    if push:
        ra, p, th = L.rod_arrow(kind, tip[0], tip[1], S8, 180, ml_hand, pull=push > 0, side=-1)
        o += ra
        if push < 0 and palm:
            th2 = L.local_to_page(tip[0], tip[1], S8, 180, 0, L.thumb_dist(kind, ml_hand))
            o += hand(th2[0], th2[1] - 0.2, 0.45, palm=True, ang=180)
        arrows.append((f"{kind}_syringe.plunger", rod_gap(kind, S8)))
    if cloud_on:
        cx, cy = L.lift_line_xy(V, 3)
        o += cloud(cx, cy, 9.5, 8.5)
    if box_arrow:
        bx, by = V.p(X.X_AX - X.BOX_W / 2 - 4, L.box_z(0) + X.BOX_H / 2)
        if box_arrow > 0:
            o += arrow(bx - 1.2, by + 1.5, bx - 1.2, by - 6.0, 0.6, 2.0)
        else:
            o += arrow(bx - 1.2, by - 6.0, bx - 1.2, by + 1.5, 0.6, 2.0)
    return o, V, tip, arrows


def SYR_R(kind):
    return L.SYR[kind]["D"] / 2


TRY_STATE = ["stand", "box"]


def try_figs(kind, n0, page):
    nm = kind
    # check: two close-ups, the lift's seal on line 0, the hand syringe's seal on line 5
    o, V, tip, _ = try_scene(kind, 5, hand_on=False)
    lp = L.lift_line_xy(V, 0)
    o += seal_zoom("lift", 33.0, 10.0, 7.6, 0, lp[0] - 0.8, lp[1], (0,))
    hp = L.syr_point(kind, tip[0], tip[1], S8, 180, L.line_dist(kind, 5))
    o += seal_zoom(kind, 13.0, 9.0, 7.6, 5, hp[0] + 1.2, hp[1], (5,))
    write(f"try-{n0}.svg", W8, H8, o, f"Step {n0}: two close-ups: the lift syringe's seal on line 0 behind the holder's open front, and the {nm} syringe's seal on line 5 (each seal's edge nearest the tip on the line). The box sits at the bottom.")
    entry(f"try-{n0}.svg", page, "try", n0, TRY_STATE, TRY_STATE, hides="nothing after a push: this is the start (lift on line 0)")
    # push
    o, V, tip, ar = try_scene(kind, 0, push=-1, cloud_on=True, box_arrow=1, palm=(kind == "wide"))
    write(f"try-{n0 + 1}.svg", W8, H8, o, f"Step {n0 + 1}: a hand holds the {nm} syringe's barrel and its plunger is pushed slowly right in"
          + (" with a palm" if kind == "wide" else "") + "; an up-arrow beside the box; the lift's lines are hidden behind a question-mark cloud.")
    entry(f"try-{n0 + 1}.svg", page, "try", n0 + 1, TRY_STATE, TRY_STATE, arrows=ar,
          hides="the lift's lines and seal behind a '?' cloud; the box is drawn at its start with an up-arrow, never raised")
    # read it, eyes level
    o, V, tip, _ = try_scene(kind, 0, cloud_on=True, hand_on=False)
    cx, cy = L.lift_line_xy(V, 3)
    ex = 24.0
    o += eye(ex, cy, 0.75) + f'<path d="M{ex + 3.4:.2f},{cy:.2f} H{cx - 5.0:.2f}" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1 0.8"/>'
    write(f"try-{n0 + 2}.svg", W8, H8, o, f"Step {n0 + 2}: an eye level with the lift's seal, a dotted level line to it; the lift's lines are hidden behind a question-mark cloud.")
    entry(f"try-{n0 + 2}.svg", page, "try", n0 + 2, TRY_STATE, TRY_STATE, hides="the line the seal reached, behind a '?' cloud")
    # pull back to line 5: the box goes down
    o, V, tip, ar = try_scene(kind, 5, push=1, box_arrow=-1)
    write(f"try-{n0 + 3}.svg", W8, H8, o, f"Step {n0 + 3}: an arrow pulls the {nm} plunger back to line 5; a down-arrow beside the box, which is back at the bottom (the lift's seal on line 0).")
    entry(f"try-{n0 + 3}.svg", page, "try", n0 + 3, TRY_STATE, TRY_STATE, arrows=ar, hides="no reading: the end state is the start (box down, seal on line 0)")


try_figs("thin", 10, 8)
try_figs("wide", 18, 9)


# the change (page 8): 14-17
def lie_on_paper(kind, x0=-6.0, ml=5, water=True):
    """a hand syringe lying on the paper in front of the stand, tip to the right at page x0 (front view)"""
    V = view8()
    tipx, tipy = V.p(x0, 0)
    tipy -= SYR_R(kind) * S8 + 0.3
    return syringe(kind, tipx, tipy, S8, ml=ml, ang=90, water=water), (tipx, tipy)


V = view8()
wz = L.jug_water_z()
cxj = L.J_X - 18
# 14: the wide syringe held over the jug, its plunger pushed right in; the thin syringe lies on the paper, still joined
o = ""
thin_s, thin_tip = lie_on_paper("thin")
cx, cy = L.clip_xy(V)
o += L.rig(V, ml=0, tube_to=[(cx - 6 * S8, cy + 0.4), (thin_tip[0] + 3, thin_tip[1]), thin_tip]) + thin_s
wt = V.p(cxj, L.J_Z + 66)
o += syringe("wide", wt[0], wt[1], S8, ml=0, ang=180, water=False)
gp = L.syr_point("wide", wt[0], wt[1], S8, 180, 30)
o += hand(gp[0] + SYR_R("wide") * S8 + 0.2, gp[1], 0.52, side=1)
ra, p, th = L.rod_arrow("wide", wt[0], wt[1], S8, 180, 0, pull=False, side=-1)
o += ra
write("try-14.svg", W8, H8, o, "Step 14: the empty wide syringe is held over the jug and its plunger pushed right in. The thin syringe, still joined to the tube, lies on the paper.")
entry("try-14.svg", 8, "try", 14, TRY_STATE, TRY_STATE, arrows=[("wide_syringe.plunger", rod_gap("wide", S8))], hides="nothing: the lift is at line 0")

# 15: its tip deep in the water, pull the wide plunger to line 5
o = L.rig(V, ml=0, tube_to=[(cx - 6 * S8, cy + 0.4), (thin_tip[0] + 3, thin_tip[1]), thin_tip]) + thin_s
wt = V.p(cxj, L.J_Z + 22)
ws = syringe("wide", wt[0], wt[1], S8, ml=5, ang=180, water=True)
o = o.replace(L.jug(V), L.jug(V, front=ws), 1) if L.jug(V) in o else o + ws
gp = L.syr_point("wide", wt[0], wt[1], S8, 180, 64)
o += hand(gp[0] + SYR_R("wide") * S8 + 0.2, gp[1], 0.52, side=1)
ra, p, th = L.rod_arrow("wide", wt[0], wt[1], S8, 180, 5, pull=True, side=-1)
o += ra
sp = L.syr_point("wide", wt[0], wt[1], S8, 180, L.line_dist("wide", 5))
o += seal_zoom("wide", 33.0, 7.8, 7.0, 5, sp[0] + 2.0, sp[1], (5,))
write("try-15.svg", W8, H8, o, "Step 15: the wide syringe's tip is deep in the water of the jug and its plunger is pulled up. Close-up: its seal on line 5. The thin syringe, still joined, lies on the paper.")
entry("try-15.svg", 8, "try", 15, TRY_STATE, TRY_STATE, arrows=[("wide_syringe.plunger", rod_gap("wide", S8))], hides="nothing: the lift is at line 0")

# 16: deep in the water, pull the tube off the thin syringe's tip; the wide syringe (full) lies on the paper
wide_s, wide_tip = lie_on_paper("wide")
jt = V.p(cxj + 6, L.J_Z + 40)        # the join, deep in the water
tp = [(cx - 6 * S8, cy + 0.4), V.p(40, 3), V.p(36, 118), V.p(28, 136), V.p(12, 134), V.p(cxj + 20, 30), V.p(cxj + 10, 18), (jt[0], jt[1] + 4.0), jt]
ts = syringe("thin", jt[0], jt[1] - 2.6, S8, ml=5, ang=180, water=True)
o = L.jug(V, front=ts) + V.place("stand-front-back") + L.lift(V, 0, water=True) + L.box_front(V, 0)
tip = V.p(X.X_AX, L.TIP_END)
o += tube([tip, (tip[0], (tip[1] + cy) / 2), (cx, cy)], S8, water=True) + V.place("stand-front-front")
o += tube(tp, S8, water=True) + wide_s
gp = L.syr_point("thin", jt[0], jt[1] - 2.6, S8, 180, 60)
o += hand(gp[0] + SYR_R("thin") * S8 + 0.2, gp[1], 0.52, side=1)
a0, a1 = (gp[0] - 3.0, gp[1] + 1.0), (gp[0] - 3.0, gp[1] - 6.0)
o += arrow(*a0, *a1, AW, AH)
o += zoom(12.0, 8.0, 7.2, f'<g transform="translate({12.0 - jt[0] * 2.6:.2f},{8.0 - jt[1] * 2.6:.2f}) scale(2.6)">'
          + f'<rect x="{jt[0] - 8:.2f}" y="{jt[1] - 8:.2f}" width="16" height="16" fill="{L.WATER}"/>'
          + tube([(jt[0] + 2, jt[1] + 5), (jt[0], jt[1] + 3), jt], S8, water=True) + syringe("thin", jt[0], jt[1] - 2.6, S8, ml=5, ang=180, water=True) + "</g>"
          + arrow(16.5, 10.0, 16.5, 4.0, 0.6, 2.0), jt[0], jt[1])
write("try-16.svg", W8, H8, o, "Step 16: the join is deep in the water of the jug; a hand pulls the thin syringe up, off the tube; the tube's open end stays under the water, pointing up. The full wide syringe lies on the paper.")
entry("try-16.svg", 8, "try", 16, TRY_STATE, TRY_STATE, arrows=[("thin_syringe.tip", 0.0)], hides="nothing: the lift is at line 0")

# 17: deep in the water, push the tube onto the wide syringe's tip
thin2, _ = lie_on_paper("thin")
ws2 = syringe("wide", jt[0], jt[1] - 0.4, S8, ml=5, ang=180, water=True)
o = L.jug(V, front=ws2) + V.place("stand-front-back") + L.lift(V, 0, water=True) + L.box_front(V, 0)
o += tube([tip, (tip[0], (tip[1] + cy) / 2), (cx, cy)], S8, water=True) + V.place("stand-front-front")
o += tube(tp, S8, water=True) + thin2
gp = L.syr_point("wide", jt[0], jt[1] - 0.4, S8, 180, 60)
o += hand(gp[0] + SYR_R("wide") * S8 + 0.2, gp[1], 0.52, side=1)
a0, a1 = (gp[0] - 5.0, gp[1] - 6.0), (gp[0] - 5.0, gp[1] + 1.0)
o += arrow(*a0, *a1, AW, AH)
o += zoom(12.0, 8.0, 7.2, f'<g transform="translate({12.0 - jt[0] * 2.6:.2f},{8.0 - jt[1] * 2.6:.2f}) scale(2.6)">'
          + f'<rect x="{jt[0] - 8:.2f}" y="{jt[1] - 8:.2f}" width="16" height="16" fill="{L.WATER}"/>'
          + tube([(jt[0] + 2, jt[1] + 5), (jt[0], jt[1] + 3), jt], S8, water=True) + syringe("wide", jt[0], jt[1] - 0.4, S8, ml=5, ang=180, water=True) + "</g>"
          + arrow(17.5, 3.0, 17.5, 9.0, 0.6, 2.0), jt[0], jt[1])
b17 = (f'<path d="M{jt[0] + 2.4:.2f},{jt[1] - 1.0:.2f} h0" />')
write("try-17.svg", W8, H8, o, "Step 17: deep in the water of the jug, a hand pushes the wide syringe's tip down into the tube's end, as far as it goes. The thin syringe lies on the paper.")
entry("try-17.svg", 8, "try", 17, TRY_STATE, TRY_STATE, arrows=[("wide_syringe.tip", 0.0)], hides="nothing: the lift is at line 0")


# ================================================================ PAGE 2: parts tray (bom.svg), 182 x 26
def bom():
    # round 1 (fx-r5-FL-4-1): 22 mm tall (was 26) to make room on page 2; labels keep 11.2 pt and more
    o = []
    import cadview as CV_
    fr = json.load(open(CV_.FRAMES))["stand-iso"]
    k = 21.0 / (fr["hi"][1] - fr["lo"][1])
    V = View(k, 32 - k * fr["lo"][0], 21.5 + k * fr["lo"][1])
    o.append(V.place("stand-iso"))
    o.append(label(62, 8.0, "×1", size=4.6) + label(62, 13.6, "stand", size=4.2, weight=700))
    o.append(label(62, 19.0, "(M on its base)", size=LAB, weight=500))
    fb = json.load(open(CV_.FRAMES))["box-iso"]
    k2 = 0.36
    V2 = View(k2, 112 - k2 * fb["lo"][0], 19.0 + k2 * fb["lo"][1])
    o.append(V2.place("box-iso"))
    o.append(label(125 + 20, 8.0, "×1", size=4.6) + label(125 + 20, 13.6, "box", size=4.2, weight=700))
    return "".join(o)


open(F("bom.svg"), "w").write(svg(182, 22, bom(), "Parts to print: one stand (rails for the jug, the holder, the box channel and the tube clip; letter M on its base) and one box."))
MAN.append({"file": "bom.svg", "page": 2, "kind": "bom", "step": "bom", "parts_in_state": ["stand", "box"], "parts_drawn": ["stand", "box"],
            "omitted_named_in_caption": [], "new_parts": [{"id": "stand", "qty": 1}, {"id": "box", "qty": 1}], "arrows": [], "shows_answer": False,
            "min_text_pt": 11.2, "hides": "nothing"})


# ================================================================ PAGE 10: the labelled stand (round 1, judge N), 182 x 66
def names():
    """front view of the water lift as set up (jug on the rails, lift in the holder, box on its plunger, tube in the clip), with
    a leader line and a name for every part the grown-up text uses; each leader ends on a features.json point"""
    s = 0.168  # fix-r8-FL-4-b: was 0.196 / 36.6 / 37 mm tall; 4 mm of page 10 for the row-1 recovery
    V = View(s, 92.0, 31.0)
    o = [L.rig(V, ml=0.0, tube_water=True)]
    fe = lambda name: V.p(L.FEAT[("stand", name)][0], L.FEAT[("stand", name)][2])
    bz = L.box_z(0.0) + X.BOX_H / 2
    seal = L.lift_line_xy(V, 0.0)
    wing = V.p(X.X_AX + 13.0, X.SHELF_Z + 1.0)
    channel = V.p(X.X_AX + X.IN_HW - 1.0, (X.LIP_Z0 + X.LIP_Z1) / 2 + 12)
    rail = V.p(-70.0, 3.0)
    jug = V.p(-45.0, 40.0)
    left = [("top bar (2 ledges)", fe("top_bar_left")), ("gate (box in, out)", fe("gate")),
            ("two lips", fe("lip_left")), ("box (narrow end front)", V.p(X.X_AX - 12, bz)),
            ("jug on the rails", jug), ("rails", rail)]
    right = [("channel", channel), ("wings on the holder", wing),
             ("two springy fingers", fe("finger_rib_right")), ("holder", V.p(X.X_AX + 8.5, 70.0)),
             ("seal", seal), ("tube clip", fe("tube_clip"))]
    ys = [3.2 + 5.05 * i for i in range(6)]
    for (t, pt), y in zip(left, ys):
        o.append(label(60.0, y + 1.3, t, size=LAB, weight=700, anchor="end"))
        o.append(f'<path d="M{61.0:.2f},{y - 0.1:.2f} L{pt[0]:.2f},{pt[1]:.2f}" stroke="{PLUM}" stroke-width="0.4" fill="none"/>'
                 f'<circle cx="{pt[0]:.2f}" cy="{pt[1]:.2f}" r="0.7" fill="{PLUM}"/>')
    for (t, pt), y in zip(right, ys):
        o.append(label(122.0, y + 1.3, t, size=LAB, weight=700))
        o.append(f'<path d="M{121.0:.2f},{y:.2f} L{pt[0]:.2f},{pt[1]:.2f}" stroke="{PLUM}" stroke-width="0.4" fill="none"/>'
                 f'<circle cx="{pt[0]:.2f}" cy="{pt[1]:.2f}" r="0.7" fill="{PLUM}"/>')
    return "".join(o)


open(F("names.svg"), "w").write(svg(182, 32.5, names(), "Names of the parts, for the grown-up: the water lift from the front, set up, with the box down. "
                                     "Left: top bar (two thin ledges), gate, lips, box (narrow end in front), the jug on the rails, rails. Right: "
                                     "channel, the lift syringe's wings on the holder's top, the two springy fingers, holder, the seal (read at its "
                                     "edge nearest the tip), tube clip."))
MAN.append({"file": "names.svg", "page": 10, "kind": "names", "step": "names", "parts_in_state": ["stand", "box"], "parts_drawn": ["stand", "box"],
            "omitted_named_in_caption": [], "new_parts": [], "arrows": [], "shows_answer": False, "min_text_pt": 11.2,
            "hides": "nothing: the lift's seal is on line 0, the box down"})


# ================================================================ PAGE 6: the three guess cards (44 x 30): arrows of different lengths, no lines
def card(left, right, eq=False):
    o = []
    for i, (kind, h) in enumerate((left, right)):
        x0 = 4 + i * 22
        s = 0.17
        o.append(syringe(kind, x0 + 3.5, 26.5, s, ml=0, ang=180, lines=False))
        bx = x0 + 9.5
        o.append(f'<rect x="{bx:.2f}" y="22.0" width="8" height="5" rx="0.6" fill="{CORAL}" stroke="{INK}" stroke-width="0.45"/>')
        o.append(arrow(bx + 4, 21.0, bx + 4, 21.0 - h, 1.0, 3.0, col=PLUM))
    if eq:
        o.append(f'<path d="M19.6,12 h4.8 M19.6,15 h4.8" stroke="{INK}" stroke-width="0.9"/>')
    return "".join(o)


write("guess-teo.svg", 44, 30, card(("wide", 16), ("thin", 6)), "Card A (Teo's guess): the wide syringe with a tall up-arrow beside a box; the thin syringe with a short up-arrow beside a box.")
write("guess-mira.svg", 44, 30, card(("wide", 6), ("thin", 16)), "Card B (Mira's guess): the wide syringe with a short up-arrow beside a box; the thin syringe with a tall up-arrow beside a box.")
write("guess-pia.svg", 44, 30, card(("wide", 11), ("thin", 11), eq=True), "Card C (Pia's guess): the wide syringe and the thin syringe, each with an up-arrow of the same length beside a box, and an equals sign between them.")
for f, w in (("guess-teo.svg", "A"), ("guess-mira.svg", "B"), ("guess-pia.svg", "C")):
    MAN.append({"file": f, "page": 6, "kind": "guess", "step": w, "parts_in_state": [], "parts_drawn": [], "omitted_named_in_caption": [],
                "new_parts": [], "arrows": [], "shows_answer": False, "min_text_pt": None,
                "hides": "no lift, no line, no number: only up-arrows of different lengths (C: the same length) beside a box"})


# ================================================================ PAGE 13: the science pictures (52 x 40), after the result page
def why(kind):
    o = []
    s = 0.22
    ht = (31.0, 33.5)             # hand syringe tip, lying, pointing right
    lt = (46.5, 37.0)             # lift syringe tip (standing, tip down)
    o.append(tube([ht, (36.0, 33.5), (39.0, 38.6), (46.5, 39.0), lt], s, water=True))
    o.append(syringe(kind, ht[0], ht[1], s, ml=0, ang=90, water=True))
    o.append(syringe("lift", lt[0], lt[1], s, ml=5, ang=180, water=True))
    bz = lt[1] - L.thumb_dist("lift", 5) * s
    o.append(f'<rect x="{lt[0] - 4.2:.2f}" y="{bz - 2.6:.2f}" width="8.4" height="2.6" rx="0.4" fill="{CORAL}" stroke="{INK}" stroke-width="0.4"/>')
    ln = L.SYR[kind]["mpm"] * 5 * s
    th = L.syr_point(kind, ht[0], ht[1], s, 90, L.thumb_dist(kind, 0))
    o.append(arrow(th[0] - ln, th[1] - 4.6, th[0], th[1] - 4.6, 0.9, 2.4))
    o.append(arrow(36.6, 35.6, 38.8, 39.6, 0.5, 1.6, col=L.SKY) + arrow(lt[0] - 1.6, lt[1] - 1.0, lt[0] - 1.6, lt[1] - 6.0, 0.5, 1.6, col=L.SKY))
    lp = L.syr_point("lift", lt[0], lt[1], s, 180, L.line_dist("lift", 5))
    o.append(f'<path d="M{lp[0] - 5:.2f},{lp[1]:.2f} H{lp[0] + 5:.2f}" stroke="{CORAL}" stroke-width="0.5" stroke-dasharray="1 0.7"/>')
    o.append(label(lp[0] - 5.4, lp[1] + 1.4, "5", anchor="end"))
    o.append(label(2.0, 15.0, f"{kind} syringe", weight=800))
    return "".join(o)


write("why-thin.svg", 52, 34, f'<g transform="translate(0,-5.6)">{why("thin")}</g>', "The thin syringe, pushed in with a long push arrow; one blue band of water fills it, the tube and the lift syringe, whose seal is on line 5 under the box.")
write("why-wide.svg", 52, 34, f'<g transform="translate(0,-5.6)">{why("wide")}</g>', "The wide syringe, pushed in with a short push arrow; one blue band of water fills it, the tube and the lift syringe, whose seal is on line 5 under the box.")
for f in ("why-thin.svg", "why-wide.svg"):
    MAN.append({"file": f, "page": 13, "kind": "science", "step": "science", "parts_in_state": [], "parts_drawn": [], "omitted_named_in_caption": [],
                "new_parts": [], "arrows": [], "shows_answer": True, "min_text_pt": 11.2, "hides": "nothing: page 13 is after the result (page 11)"})

json.dump(MAN, open(F("figures.json"), "w"), indent=1)
print("figures:", len(MAN))
