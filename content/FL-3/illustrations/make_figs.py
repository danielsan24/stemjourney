#!/usr/bin/env python3
"""FL-3 technical figures (pages 2, 5-8, 11): the divers are the CAD solids (figlib.render_divers: tools/figure.py renders
of fl_3.diver(n), dots turned to the reader, rings and dots darkened as after the grown-up's marker), placed by the CAD's
posing numbers: a floating diver sits with fl_3.waterline_rings(n) on the water surface, the air bubble in a cut-away
diver ends at fl_3.bubble_low(air) for the oracle's air volumes, the 5-ml diver floats with oracle big_bubble_body_out_mm
of body out. Arrow tips are placed on features.json points (bottom_hole, stem rings) and the gap is written to
figures.json. Each figure is written at its PRINTED size (1 unit = 1 mm), labels 3.95 mm = 11.2 pt.

Answer discipline (pages 2-8): no picture shows the race result or a state equal to a guess option. The race pictures
(steps 25-26) draw all three divers at the top with a '?'; 'let go' pictures draw the diver at the release point with a
'?'. The contrast trial (Try it 1) is drawn as what the child does; where it goes is left to the child.

Run: .venv/bin/python content/FL-3/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as L  # noqa: E402
from figlib import (F, INK, PLUM, LAB, FONT, WATER, WATER_EDGE, diver, bottle, jug, syringe, arrow, curved_arrow, qmark,  # noqa: E402
                    label, bubbles, hand, squeeze_marks, svg, zoom, float_z, bubble_z, water_z, X, ORC, FEAT)

FIGS = []
DL, DR = L.DL, L.DR
ALL = ["diver_1", "diver_2", "diver_3"]


def save(name, w, h, body, entry):
    open(F(name), "w").write(svg(w, h, body))
    e = {"file": name}
    e.update(entry)
    e.setdefault("min_text_pt", round(LAB / (25.4 / 72), 1))
    e.setdefault("shows_answer", False)
    FIGS.append(e)


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


class V:
    """world (x, z) mm -> page mm: x_p = ox + s x, y_p = oy - s z"""
    def __init__(self, s, ox, oy):
        self.s, self.ox, self.oy = s, ox, oy

    def __call__(self, x, z):
        return self.ox + self.s * x, self.oy - self.s * z


def feat_page(v, base_x, base_z, name, tilt=0.0, part="diver_1"):
    """page point of a diver feature (features.json, CAD frame: x radial towards the dots, z up) for a diver standing
    with its bottom centre at world (base_x, base_z), tilted by tilt degrees"""
    fx, _, fz = FEAT[(part, name)]
    fx = 0.0 if name in ("bottom_hole", "stem_tip", "air_space") else fx
    t = math.radians(tilt)
    wx = base_x + fx * math.cos(t) + fz * math.sin(t)
    wz = base_z - fx * math.sin(t) + fz * math.cos(t)
    return v(wx, wz)


def hole_mark(x, y, s, tilt=0.0, lab=None):
    """fx-FL-3-2 (judge D r2 #4): the Ø6 hole drawn as a dark opening at the body end (page point (x, y) = bottom centre),
    separate from the dots; lab = (lx, ly) puts a 'hole' label there with a leader line to the opening"""
    rx, ry = max(X.HOLE_D / 2 * s, 0.9), max(0.9 * s, 0.45)
    o = (f'<ellipse cx="{x:.2f}" cy="{y - ry * 0.7:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#141414" stroke="#ffffff" '
         f'stroke-width="0.25" transform="rotate({tilt:.1f} {x:.2f} {y:.2f})"/>')
    if lab:
        lx, ly = lab
        ex = lx + (9.6 if lx < x else -0.6)
        # fx-FL-3-4 (judge D r4 #4): the leader comes in from outside the body end and ends in an arrowhead inside the
        # opening, so 'hole' has exactly one referent (not the number dots just above it)
        o += arrow(ex, ly - 1.3, x, y - ry * 0.7, 0.4, 1.3)
        o += label(lx, ly, "hole")
    return o


def put(n, v, bx, bz, tilt=0.0, section=None):
    x, y = v(bx, bz)
    return diver(n, x, y, v.s, tilt=tilt, section=section)


# ---------------------------------------------------------------- parts tray (page 2) and Get-ready strip (page 6)
def bom():
    s = 0.21                       # fx-FL-3-2: 0.27 -> 0.21 (p2 room for the K/B/N lines; labels stay 11.9 pt; ready.svg uses 0.22)
    W, H = 132.0, 17.0
    o = []
    for i, n in enumerate((1, 2, 3)):
        cx = 8 + i * 44
        o.append(diver(n, cx, H - 1.0, s))
        o.append(label(cx + 5.0, H - 6.0, f"×1 diver {n}", size=4.2))
    save("bom.svg", W, H, "".join(o), {"page": 2, "kind": "bom", "parts_in_state": ALL, "parts_drawn": ALL, "arrows": [],
                                       "new_parts": [{"id": d, "qty": 1} for d in ALL], "min_text_pt": 11.9,
                                       "hides": "parts only, out of the water; dots 1, 2, 3 and the 5 rings darkened"})


def ready():
    """the Get-ready parts strip: x1 diver 1, 2, 3 and the household things, each labelled under its picture"""
    W, H = 182.0, 25.0
    yb = 18.0                                   # foot line of the pictures; labels under it
    o = []
    cols = [12, 38, 64, 96, 124, 150, 172]
    for i, n in enumerate((1, 2, 3)):
        o.append(diver(n, cols[i], yb, 0.22))
        o.append(label(cols[i], yb + 5.6, f"×1 diver {n}", anchor="middle"))
    o.append(bottle(cols[3], yb, 0.05, water=False))
    o.append(label(cols[3], yb + 5.6, "bottle, cap", anchor="middle"))
    o.append(jug(cols[4] + 1.5, yb, 0.1, water=False))
    o.append(label(cols[4], yb + 5.6, "jug", anchor="middle"))
    o.append(syringe(cols[5] + 7.0, yb - 6.0, 0.13, ml=0, ang=90))
    o.append(label(cols[5], yb + 5.6, "syringe 5 ml", anchor="middle"))   # fx-FL-3-2 (K r2 #2, B #11)
    o.append(f'<rect x="{cols[6] - 4.5}" y="{yb - 12:.1f}" width="9" height="12" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
             f'<path d="M{cols[6] - 3},{yb - 9:.1f} h6 M{cols[6] - 3},{yb - 6.6:.1f} h6" stroke="#c9ced4" stroke-width="0.4"/>')
    o.append(label(cols[6], yb + 5.6, "paper", anchor="middle"))
    save("ready.svg", W, H, "".join(o), {"page": 6, "kind": "bom", "parts_in_state": ALL, "parts_drawn": ALL, "arrows": [],
                                         "new_parts": [{"id": d, "qty": 1} for d in ALL],
                                         "hides": "parts strip only (no water, no floating diver)"})


# ---------------------------------------------------------------- page 6: Get ready (56 x 50 mm figures)
W6, H6 = 56.0, 62.0


def step1():
    v = V(0.16, 24.0, H6 - 1.5)
    wz = water_z()
    o = [bottle(v.ox, v.oy, v.s, cap=False)]
    # fx-FL-3-4 (judge K r4 #2): no fixed '2 cm' mark; the fill rule is what the grown-up sees with the divers in
    # (step 1 text: nearly full, then add or pour out until the divers float side by side, not touching)
    # pouring: a stream into the open neck, the arrow down into the neck
    top = v(0, L.B_H)
    o.append(f'<path d="M{top[0] - 0.6:.2f},0.6 V{top[1] + 3:.2f}" stroke="{WATER_EDGE}" stroke-width="1.0" stroke-linecap="round"/>')
    o.append(arrow(top[0] - 4.5, 0.8, top[0] - 4.5, top[1] + 1.0, 0.6, 2.0))
    save("step-1.svg", W6, H6, "".join(o), {"page": 6, "kind": "build", "step": "1", "parts_in_state": [], "parts_drawn": [],
                                            "new_parts": [{"id": "bottle", "qty": 1}, {"id": "water", "qty": 1}],
                                            "arrows": [{"target": "bottle.neck", "tip_gap_mm": 0.0}],
                                            "hides": "no diver: the bottle filled nearly full"})


def step2():
    v = V(0.33, 30.0, H6 - 2.0)
    o = [jug(v.ox, v.oy, v.s)]
    x = v(L.J_W / 2 - 10, 0)[0]
    y0, y1 = v(0, 0)[1], v(0, L.J_WATER)[1]
    o.append(arrow(x, (y0 + y1) / 2, x, y1, 0.45, 1.4) + arrow(x, (y0 + y1) / 2, x, y0, 0.45, 1.4))
    o.append(f'<path d="M{v(L.J_W / 2 + 3, 0)[0]:.2f},{y1:.2f} H{x + 1.5:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1 0.7"/>')
    o.append(label(x - 1.4, (y0 + y1) / 2 + 1.4, "10 cm", anchor="end"))
    top = v(10, L.J_H + 20)
    o.append(f'<path d="M{top[0]:.2f},{top[1] - 2:.2f} q2,4 1,10" fill="none" stroke="{WATER_EDGE}" stroke-width="1.2" stroke-linecap="round"/>')
    o.append(arrow(top[0] + 3.5, top[1] - 2, top[0] + 3.5, v(0, L.J_WATER + 4)[1], 0.7, 2.4))
    save("step-2.svg", W6, H6, "".join(o), {"page": 6, "kind": "build", "step": "2", "parts_in_state": [], "parts_drawn": [],
                                            "new_parts": [{"id": "jug", "qty": 1}, {"id": "water", "qty": 1}],
                                            "arrows": [{"target": "jug.water", "tip_gap_mm": 0.0}], "hides": "no diver"})


def rings_fig():
    """fx-FL-3-4 (judge D r4 #4): the legend for the whole diver. Left: diver 3 whole (k 0.74), its open bottom end drawn
    as seen a little from below (a gold ring round the dark hole) with a 'hole' arrow into the opening, and its dots
    labelled 'dots = diver number'. Right: the stem close-up (k 2.0), rings numbered 1-5 from the tip, linked to the
    whole diver's stem by a dashed box and line."""
    W, H = W6, H6
    o = []
    # --- whole diver, bottom centre at (wx, wy)
    kw, wx, wy = 0.74, 9.0, H - 4.2
    o.append(diver(3, wx, wy, kw))
    # the open bottom end: gold rim (body) round the dark hole, an ellipse seen a little from below
    rb, rh = L.DR * kw, X.HOLE_D / 2 * kw
    o.append(f'<ellipse cx="{wx:.2f}" cy="{wy:.2f}" rx="{rb:.2f}" ry="2.0" fill="#d79c18" stroke="{INK}" stroke-width="0.4"/>'
             f'<ellipse cx="{wx:.2f}" cy="{wy:.2f}" rx="{rh + 0.4:.2f}" ry="1.0" fill="#141414" stroke="#ffffff" stroke-width="0.2"/>')
    o.append(arrow(23.0, wy + 1.2, wx + 0.6, wy + 0.1, 0.4, 1.5))
    o.append(label(24.0, wy + 2.6, "hole"))
    # the dots: leader to the middle dot of diver 3
    dz = wy - X.DOT_Z * kw
    o.append(arrow(23.0, dz - 4.6, wx + 1.2, dz - 0.2, 0.4, 1.5))
    o.append(label(24.0, dz - 7.6, "dots ="))
    o.append(label(24.0, dz - 3.2, "diver number"))
    # --- stem close-up, linked to the whole diver's stem
    k = 2.0
    bx, tip_y = 29.0, 3.0
    by = tip_y + L.DL * k
    clip_y = tip_y + (L.DL - 56.0) * k - 1.0       # just below the stem base
    cid = "ringclip"
    o.append(f'<clipPath id="{cid}"><rect x="19.5" y="0" width="{W - 19.5:.2f}" height="{clip_y:.2f}"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})">{diver(3, bx, by, k, mark=True)}</g>')
    o.append(f'<path d="M{bx - 9},{clip_y:.2f} q3,-1 6,0 t6,0 t6,0" fill="none" stroke="{INK}" stroke-width="0.35"/>')
    st_top, st_bot = wy - L.DL * kw, wy - 56.0 * kw
    sw = X.STEM_D / 2 * kw + 0.8
    o.append(f'<rect x="{wx - sw:.2f}" y="{st_top - 0.8:.2f}" width="{2 * sw:.2f}" height="{st_bot - st_top + 1.6:.2f}" fill="none" '
             f'stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.8 0.6"/>'
             f'<path d="M{wx + sw:.2f},{(st_top + st_bot) / 2:.2f} L{bx - X.STEM_D / 2 * k - 1.0:.2f},{(st_top + st_bot) / 2:.2f}" '
             f'stroke="{INK}" stroke-width="0.3" stroke-dasharray="0.8 0.6"/>')
    tips = []
    xr = bx + X.STEM_D / 2 * k
    for i, z in enumerate(L.RINGS_Z, 1):
        y = by - z * k
        o.append(f'<path d="M{xr + 1.0:.2f},{y:.2f} H{xr + 5:.2f}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(label(xr + 6.0, y + 1.4, str(i)))
        tips.append({"target": f"diver_3.ring_{i}", "tip_gap_mm": 1.0})
    # mfx-FL-3: "tip" on its own line just above the "1" (was right of it, 9.8 mm to the edge): ~15.8 mm of room
    o.append(label(xr + 6.0, by - L.RINGS_Z[0] * k - 3.2, "tip", weight=600))
    tips += [{"target": "diver_3.bottom_hole", "tip_gap_mm": 0.0}, {"target": "diver_3.dot_2", "tip_gap_mm": 0.0}]
    save("rings.svg", W, H, "".join(o), {"page": 6, "kind": "inset", "parts_in_state": ["diver_3"], "parts_drawn": ["diver_3"],
                                         "arrows": tips, "omitted_note": "diver 3 whole (0.74 x) and its stem drawn 2 times bigger",
                                         "hides": "out of the water: the parts of a diver and how to count rings only"})


def jug_view(W, H, s, cx=None):
    cx = cx if cx is not None else (W / 2 + 1.5 if s < 0.3 else W - (L.J_W / 2 + 6) * s - 1.0)
    return V(s, cx, H - 1.6)


def step3(name="step-3.svg", n=1, page=6, W=W6, H=H6, s=0.36, step="3", kind="build"):
    """fx-FL-3-1 (judge K r1): a diver held hole up under the water and shaken a little (shake marks); bubbles rise
    from the hole (the air leaving), so no air stays trapped above the hole"""
    v = jug_view(W, H, s)
    bx, bz = -6.0, 84.0
    d = put(n, v, bx, bz, tilt=180.0)
    hx, hy = v(bx + 12.0, bz - 34.0)
    front = d + hand(hx - 0.5, hy, k=s / 0.27 * 0.9, side=1)
    for side in (-1, 1):                                   # shake marks beside the body
        sx, sy = v(bx + side * 16.0, bz - 14.0)
        front += (f'<path d="M{sx:.2f},{sy - 2.2 * s / 0.27:.2f} q{side * 1.4 * s / 0.27:.2f},{2.2 * s / 0.27:.2f} 0,{4.4 * s / 0.27:.2f}" '
                  f'fill="none" stroke="{INK}" stroke-width="0.45" stroke-linecap="round"/>')
    hole = v(bx, bz)
    front = d + hole_mark(hole[0], hole[1], s, tilt=180.0, lab=((hole[0] - 17.0, hole[1] - 1.0) if kind == "build" else None)) + front[len(d):]
    front += bubbles([(hole[0] + 1.0, hole[1] - 4.0, 0.9 * s / 0.27), (hole[0] + 2.4, hole[1] - 8.0, 0.7 * s / 0.27),
                      (hole[0] + 1.2, hole[1] - 11.5, 0.55 * s / 0.27)])
    o = [jug(v.ox, v.oy, v.s, front=front)]
    e = {"page": page, "kind": kind, "step": step, "parts_in_state": [f"diver_{n}"], "parts_drawn": [f"diver_{n}"],
         "arrows": [{"target": f"diver_{n}.bottom_hole", "tip_gap_mm": 0.0}], "hides": "the diver is held under the water; nothing floats"}
    if kind == "build":
        e["new_parts"] = [{"id": f"diver_{n}", "qty": 1}]
    o.append(arrow(hole[0] + 3.5, hole[1] - 3.0, hole[0] + 3.5, hole[1] - 13.0, 0.5, 1.6))
    save(name, W, H, "".join(o), e)


def syr_fig(name, ml, page, W, H, s, step, kind="build"):
    """the syringe pulled out to `ml` of air; the arrow on the thumb rest; the ml label at the plunger seal"""
    tipx, tipy = W * 0.32, 4.0
    o = [syringe(tipx, tipy, s, ml=ml, ang=0, plunger_arrow=+1)]
    yseal = tipy + s * (10 + ml * 8.0)
    o.append(f'<path d="M{tipx + s * 9:.2f},{yseal:.2f} h{4:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(label(tipx + s * 9 + 4.6, yseal + 1.4, f"{ml} ml"))
    e = {"page": page, "kind": kind, "step": step, "parts_in_state": [], "parts_drawn": [],
         "arrows": [{"target": "syringe.plunger", "tip_gap_mm": 0.0}], "hides": "syringe only, out of the water"}
    if kind == "build":
        e["new_parts"] = [{"id": "syringe", "qty": 1}]
    save(name, W, H, "".join(o), e)


def push_hand(x, y, s, ml, ang, k):
    """fx-FL-3-3 (D r3 #8): a second hand on the syringe's thumb rest, wrist off along the barrel, so the push is drawn"""
    ly = 10 + ml * L.SYR_L / 10.0 + L.SYR_L + 18.0
    a = math.radians(ang)
    px, py = x + s * (-ly * math.sin(a)), y + s * (ly * math.cos(a))
    return hand(px, py, k=k, side=1, ang=ang + 90.0)


def push_fig(name, n, ml_in, page, W, H, s, step, kind="build", spill=False, label_ml=None, hole_lab=False):
    """diver n held upright under the water, hole down; the syringe tip under the hole pushes air up into it"""
    v = jug_view(W, H, s)
    bx, bz = 31.0, 54.0
    d = put(n, v, bx, bz, section=None)
    hole = v(bx, bz)
    hh = v(bx + DR, bz + 52)
    ml_left = max(0.0, 3.0 - ml_in) if not spill else 0.0
    sy = syringe(hole[0], hole[1] + 0.6, s, ml=ml_left, ang=63, plunger_arrow=-1)
    front = d + hand(hh[0] - 0.3, hh[1], k=s / 0.27 * 0.9, side=1) + sy + push_hand(hole[0], hole[1] + 0.6, s, ml_left, 63, s / 0.27 * 0.9)
    front += hole_mark(hole[0], hole[1], s, lab=(hole[0] - 15.0, hole[1] - 0.6) if hole_lab else None)
    if spill:
        k = s / 0.27
        front += bubbles([(hole[0] + 3.4 * k + 1.0, hole[1] - 3.0 * k, 0.8 * k + 0.1), (hole[0] + 3.0 * k + 1.2, hole[1] - 8.0 * k, 0.7 * k + 0.1),
                          (hole[0] + 3.6 * k + 1.0, hole[1] - 13.0 * k, 0.6 * k + 0.1)])
    o = [jug(v.ox, v.oy, v.s, front=front)]
    tip = (hole[0], hole[1] + 0.6)
    if label_ml:
        # fx-FL-3-1 (D r1): the ml label beside the syringe barrel with a short leader, as in steps 4 and 8
        k = s / 0.36
        lx, ly = hole[0] - 31.0 * k, hole[1] - 2.0 * k
        o.append(f'<path d="M{lx + 9.5:.2f},{ly + 0.8:.2f} L{hole[0] - 16.0 * k:.2f},{hole[1] + 8.0 * k:.2f}" stroke="{INK}" stroke-width="0.4"/>')
        o.append(label(lx, ly, label_ml))
    e = {"page": page, "kind": kind, "step": step, "parts_in_state": [f"diver_{n}"], "parts_drawn": [f"diver_{n}"],
         "arrows": [{"target": "syringe.plunger", "tip_gap_mm": 0.0}, {"target": f"diver_{n}.bottom_hole", "tip_gap_mm": gap(tip, hole)}],
         "hides": "the diver is held under the water by the hand: where it goes when let go is not drawn"}
    if kind == "build":
        e["no_new_parts_reason"] = "the diver and the syringe are already in use (steps 3 and 4)"
    save(name, W, H, "".join(o), e)


def step5_fig():
    """fx-FL-3-6 (judge D r6 #4): step 5. The grown-up holds the diver hole down, its bottom under the water; the syringe
    tip points up into the hole on the diver's bottom face (40 deg from upright: a 5 ml syringe and the diver do not fit
    upright one above the other in 10 cm of water). No '2 ml' leader on the barrel any more: the amount is the arrow
    label 'push about 2 ml' beside the barrel (the plunger goes in by about 2 ml, from 3 ml to about 1 ml), so it cannot be
    read as 'push to the 2 ml line'. A round close-up shows the result: the air pocket at the top of the diver."""
    W, H, s = W6, H6, 0.36
    v = jug_view(W, H, s)
    bx, bz = 31.0, 82.0                  # the hole 18 mm under the water; the pushing hand as high as in r6 (63 deg, bz 54)
    ang = 40.0
    d = put(1, v, bx, bz)
    hole = v(bx, bz)
    hh = v(bx + DR, bz + 50)
    ml_left = 1.0
    tip = (hole[0], hole[1] + 0.5)
    sy = syringe(tip[0], tip[1], s, ml=ml_left, ml_max=10.0, ang=ang, plunger_arrow=-1)
    front = d + hand(hh[0] - 0.3, hh[1], k=s / 0.27 * 0.9, side=1) + sy + push_hand(tip[0], tip[1], s, ml_left, ang, s / 0.27 * 0.9)
    front += hole_mark(hole[0], hole[1], s)
    o = [jug(v.ox, v.oy, v.s, front=front)]
    # the amount: an arrow along the barrel (towards the tip) and its label in the water, left of the barrel
    a = math.radians(ang)
    ux, uy = math.sin(a), -math.cos(a)                  # unit vector from the thumb rest towards the tip (page)
    nx, ny = -math.cos(a), -math.sin(a)                 # perpendicular, to the upper left of the barrel
    mx, my = tip[0] - 15.0 * ux + 4.2 * nx, tip[1] - 15.0 * uy + 4.2 * ny
    o.append(arrow(mx - 3.5 * ux, my - 3.5 * uy, mx + 3.5 * ux, my + 3.5 * uy, 0.55, 1.7))
    o.append(label(10.8, 35.0, "push about"))
    o.append(label(10.8, 39.6, "2 ml"))
    # the result close-up: diver 1 cut through its axis, the air pocket (dotted) at the top of the air space
    zb = bubble_z(air_ml=2.0)
    kz = 0.30
    cx, cy, r = 12.6, 13.2, 11.6
    by_ = cy + 0.20 * 74 * kz + 9.0                     # the diver's bottom in the close-up
    yw_ = by_ - (L.J_WATER - bz) * kz                    # the jug's waterline at the same scale (as in the main picture)
    inner = (f'<rect x="{cx - r:.2f}" y="{yw_:.2f}" width="{2 * r:.2f}" height="{2 * r:.2f}" fill="{WATER}"/>'
             f'<path d="M{cx - r:.2f},{yw_:.2f} h{2 * r:.2f}" stroke="{WATER_EDGE}" stroke-width="0.5"/>'
             + diver(1, cx + 2.5, by_, kz, section=zb))
    tz = v(bx, bz + 40)
    o.append(L.zoom(cx, cy, r, inner, tz[0], tz[1]))
    ya = cy + 0.20 * 74 * kz + 9.0 - (zb + 3.0) * kz
    o.append(f'<path d="M{cx - 4.4:.2f},{ya + 0.2:.2f} L{cx + 1.0:.2f},{ya:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(label(cx - 10.6, ya + 1.5, "air"))
    save("step-5.svg", W, H, "".join(o), {"page": 6, "kind": "build", "step": "5", "parts_in_state": ["diver_1"], "parts_drawn": ["diver_1"],
         "arrows": [{"target": "syringe.plunger", "tip_gap_mm": 0.0}, {"target": "diver_1.bottom_hole", "tip_gap_mm": gap(tip, hole)}],
         "labels": ["push about 2 ml", "air"], "syringe_angle_deg": ang,
         "no_new_parts_reason": "the diver and the syringe are already in use (steps 3 and 4)",
         "hides": "step 5 is practice for the syringe push: the close-up shows the air pocket it makes; nothing about the race"})


# ---------------------------------------------------------------- page 7 and 8 (33 x 34 and 27.6 x 30 mm)
W7, H7 = 33.0, 34.0
W8, H8 = 27.6, 30.0


def letgo_fig(name, n, page, W, H, s, step, z_at=None):
    """the hand opens and moves off the diver at the water surface; a big '?' in the water (where it goes is left to the child)"""
    v = jug_view(W, H, s, cx=W / 2 + 0.5)
    wz = L.J_WATER
    bz = (z_at if z_at is not None else wz - 52.0)
    bx = -18.0
    d = put(n, v, bx, bz)
    hh = v(bx + DR + 3, bz + 46)
    front = d + hand(hh[0], hh[1], k=s / 0.27 * 0.9, side=1, grip=False)
    o = [jug(v.ox, v.oy, v.s, front=front)]
    q = v(26, 30)
    o.append(qmark(q[0], q[1], size=10))
    save(name, W, H, "".join(o), {"page": page, "kind": "try", "step": step, "parts_in_state": [f"diver_{n}"],
                                  "parts_drawn": [f"diver_{n}"], "arrows": [],
                                  "hides": "the diver is drawn where the hand lets it go; what it does next is a '?'"})


def bottle_scene(W, H, s, divers, hands_mode=None, cap=True, q=False, cap_lift=0.0, extra_front="", tip=None, n_in=None, room=0.0):
    """the bottle with `divers` = [(n, x_world, z_bottom_world, tilt)], hands_mode None | 'hold' | 'squeeze' | 'open';
    room = free mm above the cap (for a hand, a diver going in, the cap going on)"""
    if room:
        s = (H - 1.2 - room) / (L.B_H + 16.0)
    v = V(s, W / 2, H - 1.2)
    front = "".join(put(d[0], v, d[1], d[2], tilt=(d[3] if len(d) > 3 else 0.0)) for d in divers) + extra_front
    o = [bottle(v.ox, v.oy, v.s, cap=cap, cap_lift=cap_lift, squeeze=0.05 if hands_mode == "squeeze" else 0.0, front=front)]
    if hands_mode:
        zh = 120.0
        k = s / 0.1 * 0.62
        for side in (-1, 1):
            x, y = v(side * (L.B_R - (2.2 if hands_mode == "squeeze" else 0.0)), zh)
            if hands_mode == "open":
                o.append(hand(x + side * 3.0, y, k=k, side=side, grip=False))
            else:
                o.append(hand(x, y, k=k, side=side))
                if hands_mode == "squeeze":
                    o.append(squeeze_marks(x + side * 7.2 * k, y + 6.5 * k, side, k=0.8))
    if q:
        o.append(qmark(v(0, 0)[0] + W * 0.33, v(0, 200)[1], size=10))
    return v, "".join(o)


def top_divers(ns=(1, 2, 3), rings=None):
    """divers floating at the top of the bottle's water (set: diver 1, 2, 3 at 3, 2, 1 rings): posed by waterline_rings"""
    wz = water_z()
    rings = rings or {1: 3, 2: 2, 3: 1}
    # fx-FL-3-5 (D r5 #6): floating apart, a visible gap (29 mm centres: 11 mm between the 18 mm bodies, 5 mm inside the 88 mm wall)
    xs = {1: -29.0, 2: 0.0, 3: 29.0} if len(ns) == 3 else {ns[0]: -16.0, ns[-1]: 16.0}
    return [(n, xs[n], wz - float_z(rings[n])) for n in ns]


def bottle_fig(name, page, W, H, s, step, divers, hands_mode, cap=True, q=False, hides="", arrows=(), parts=None, extra="", cap_lift=0.0, after="", room=0.0):
    v, body = bottle_scene(W, H, s, divers, hands_mode, cap=cap, q=q, cap_lift=cap_lift, extra_front=extra, room=room)
    parts = parts if parts is not None else [f"diver_{d[0]}" for d in divers]
    save(name, W, H, body + after(v) if callable(after) else body + after,
         {"page": page, "kind": "try", "step": step, "parts_in_state": parts, "parts_drawn": parts, "arrows": list(arrows), "hides": hides})


def finger_hole(x, y, s, clip_ext=1.0):
    """fx-FL-3-6 (judge Q r6 #7): the grown-up's hand holds the diver from below, hole down and stem up: the fingertip
    covers the hole in the diver's bottom face (bottom centre at page point (x, y), s printed mm per world mm), the
    finger runs off down and to the right to the palm, the thumb rests on the body's side (never on the stem); the hand
    is cut at the wrist. Sizes in world mm: fingertip 6.6 wide over the 6 mm hole."""
    sk, w = L.SKIN, lambda v: f"{v * s:.3f}"
    P = lambda u, v: f"{x + u * s:.2f},{y + v * s:.2f}"
    o = []
    for path, wo, wi in ((f"M{P(0, 2.6)} L{P(20, 15)}", 9.0, 6.6), (f"M{P(19, 12)} L{P(11.5, -14)}", 7.6, 5.4),
                         (f"M{P(26, 19)} L{P(26 + 30 * clip_ext, 19 + 20 * clip_ext)}", 15.0, 12.6)):
        o.append(f'<path d="{path}" stroke="{INK}" stroke-width="{w(wo)}" stroke-linecap="round" fill="none"/>')
        o.append(f'<path d="{path}" stroke="{sk}" stroke-width="{w(wi)}" stroke-linecap="round" fill="none"/>')
    o.append(f'<circle cx="{x + 24 * s:.2f}" cy="{y + 18 * s:.2f}" r="{w(9.5)}" fill="{sk}" stroke="{INK}" stroke-width="{w(1.2)}"/>')
    # the fingertip pad over the hole, drawn last so it reads as covering it
    o.append(f'<ellipse cx="{x:.2f}" cy="{y + 2.4 * s:.2f}" rx="{w(4.4)}" ry="{w(3.3)}" fill="{sk}" stroke="{INK}" stroke-width="{w(1.0)}"/>')
    return "".join(o)


def drop_fig(name, page, W, H, s, step, ns_in, n_drop):
    """fx-FL-3-6 (judge Q r6 #7): the grown-up's hand holds the next diver from below, just above the open neck, hole
    down and stem up, a fingertip covering the bottom hole (as the caption 'hole down, finger on the hole' and spec
    section 13 say); an arrow down into the neck; a round close-up beside the bottle shows the fingertip on the hole"""
    wz = water_z()

    def after(v):
        top = v(0, L.B_H)
        x, yb = top[0], top[1] - 1.5
        o = diver(n_drop, x, yb, v.s, tilt=0)
        o += finger_hole(x, yb, v.s)
        o += arrow(x - 3.2, yb - 5.0, x - 3.2, top[1] + 2.5, 0.5, 1.6)
        # the close-up: the diver's bottom end, hole down, the fingertip over the hole
        kz = 0.34
        r = 5.2 if W > 30 else 4.6
        cx, cy = r + 0.6, H * 0.6
        inner = (diver(n_drop, cx - 0.8, cy + 1.6, kz, tilt=0) + finger_hole(cx - 0.8, cy + 1.6, kz, clip_ext=0.6))
        o += L.zoom(cx, cy, r, inner, x + 0.2 * v.s, yb + 0.6)
        return o
    divs = drop_state(ns_in)
    bottle_fig(name, page, W, H, s, step, divs, None, cap=False, after=after, room=7.5,
               parts=sorted({f"diver_{n}" for n in list(ns_in) + [n_drop]}),
               arrows=[{"target": "bottle.neck", "tip_gap_mm": 0.6}, {"target": f"diver_{n_drop}.bottom_hole", "tip_gap_mm": 0.0, "what": "fingertip over the hole (zoom)"}],
               hides="divers floating as set (rings showing), before any squeeze; the new diver held from below, fingertip on its hole")


def cap_fig(name, page, W, H, s, step, divs):
    def after(v):
        c = v(0, L.B_H + 16)
        return (curved_arrow(c[0], c[1] - 0.5, 3.6, 200, 340, 0.5, 1.5)
                + hand(c[0] + v.s * (L.B_NECK_R + 2), c[1] + 1.2, k=v.s / 0.1 * 0.45, side=1))
    bottle_fig(name, page, W, H, s, step, divs, None, cap=True, cap_lift=8.0, after=after, room=7.0,
               arrows=[{"target": "bottle.cap", "tip_gap_mm": 1.0}], hides="divers as they float before the squeeze")


def fill_cap_fig(name, page, W, H, s, step, divs):
    """fx-FL-3-5 (D r5 #7, K r5 #5): with the divers in, a stream of water from above tops the bottle up to where it
    starts to narrow (the divers float apart); the cap waits beside the neck with its turn arrow (then cap tight)"""
    def after(v):
        top = v(0, L.B_H)
        o = (f'<path d="M{top[0] - 0.3:.2f},0.4 V{top[1] + 2:.2f}" stroke="{WATER_EDGE}" stroke-width="0.9" stroke-linecap="round"/>'
             + arrow(top[0] - 3.4, 0.6, top[0] - 3.4, top[1] + 0.8, 0.5, 1.6))
        cw, ch = v.s * (2 * L.B_NECK_R + 4), v.s * 16
        cx, cy = top[0] + v.s * L.B_NECK_R + 2.6, top[1] - ch - 1.2
        o += (f'<rect x="{cx:.2f}" y="{cy:.2f}" width="{cw:.2f}" height="{ch:.2f}" rx="{v.s * 2:.2f}" fill="{L.SKY}" '
              f'stroke="{INK}" stroke-width="0.4"/>' + curved_arrow(cx + cw / 2, cy - 0.4, 2.4, 200, 340, 0.45, 1.3))
        return o
    bottle_fig(name, page, W, H, s, step, divs, None, cap=False, after=after, room=7.5,
               arrows=[{"target": "bottle.neck", "tip_gap_mm": 0.0}],
               hides="divers as they float before the squeeze (apart, rings showing); water topped up to where the bottle narrows")


def try7_bottle_divers():
    """Try it 2 before the squeeze: diver 1 (filled with water) lies on the bottle's bottom, diver 2 (5 ml) floats with
    about 4 mm of body out (oracle big_bubble_body_out_mm): the Try it 1 contrast, already seen in the jug"""
    wz = water_z()
    return [(1, -37.0, DR + 1.0, 90.0), (2, 14.0, wz - L.BIG_BUBBLE_Z)]


def drop_state(ns_in):
    """what is already in the bottle when the next diver goes in"""
    if tuple(ns_in) == (1,):
        return [(1, -37.0, DR + 1.0, 90.0)]
    return top_divers(ns_in) if ns_in else []


# ---------------------------------------------------------------- choice cards (page 5) and the science (page 11)
def guess_card(name, letter, down):
    """the same capped bottle, the same three divers, two hands squeezing: `down` = the divers at the bottom.
    A zoom circle shows the dots of a diver at the bottom (A: 1 dot, C: 3 dots)."""
    W, H = 34.0, 44.0
    s = 0.12
    wz = water_z()
    rings = {1: 3, 2: 2, 3: 1}
    xs = {1: -19.0, 2: 0.0, 3: 19.0}
    divs = [(n, xs[n], 3.0 if n in down else wz - float_z(rings[n])) for n in (1, 2, 3)]
    v, body = bottle_scene(W, H, s, divs, "squeeze", q=False)
    o = [body]
    # fx-FL-3-7 (D r7 #2): the card is 4 mm taller (all three alike) and the zoom circle sits under the right-hand
    # arrows, beside the bottle base, so A, B and C all show both hands and both pairs of inward arrows
    if len(down) == 1:
        n = down[0]
        tx, ty = v(xs[n], 3.0 + X.DOT_Z)
        cx, cy, r, k = 28.6, 42.7, 5.0, 0.55
        inner = diver(n, cx, cy + X.DOT_Z * k, k)
        o.append(zoom(cx, cy, r, inner, tx, ty))
    save(name, W, H + 4.0, "".join(o), {"page": 5, "kind": "guess", "parts_in_state": ALL, "parts_drawn": ALL, "arrows": [],
                                  "shows_answer": False, "option": letter,
                                  "hides": "one of three options drawn alike (contract choice_set_rule); the set is shown together"})


def why_fig(name, squeezed):
    """cut-away diver 1 (set to 3 rings) in the top part of the bottle (break line below). Loose: it floats with
    fl_3.waterline_rings(3) on the surface, the bubble ends at bubble_low(air at 3 rings). Squeezed: the same air at
    p0 / (p0 + dp) with dp = oracle dp_sink_kpa['3'] + 1 kPa (just enough to dive), so a smaller bubble; it is drawn
    lower, on its way down; a dashed line marks where the loose bubble ended"""
    W, H = 44.0, 45.0              # fx-FL-3-2: printed at 44 mm (labels 11.2 pt), 45 mm high for the page-11 room
    s = 0.40
    air0 = ORC["air_ml_at_rings"]["3"]
    air = air0 * X.P0 / (X.P0 + ORC["dp_sink_kpa"]["3"] + 1.0) if squeezed else air0
    zb, zb0 = bubble_z(air_ml=air), bubble_z(air_ml=air0)
    wy = 6.0
    xL, xR = 3.0, W - 3.0
    if squeezed:
        xL, xR = xL + 1.4, xR - 1.4
    o = [f'<rect x="{xL:.2f}" y="{wy:.2f}" width="{xR - xL:.2f}" height="{H - wy - 1.2:.2f}" fill="{WATER}"/>',
         f'<path d="M{xL:.2f},{wy:.2f} H{xR:.2f}" stroke="{WATER_EDGE}" stroke-width="0.6"/>',
         f'<path d="M{xL:.2f},0.5 V{H - 1.2:.2f} M{xR:.2f},0.5 V{H - 1.2:.2f}" stroke="{INK}" stroke-width="0.7"/>',
         f'<path d="M{xL - 1:.2f},{H - 0.6:.2f} l3,-1.6 l3,1.6 l3,-1.6 M{xR - 8:.2f},{H - 0.6:.2f} l3,-1.6 l3,1.6 l3,-1.6" '
         f'fill="none" stroke="{INK}" stroke-width="0.4"/>']
    cx = W / 2
    if squeezed:
        by = H - 2.5
        o.append(diver(1, cx, by, s, section=zb))
        yl = by - zb0 * s
        o.append(f'<path d="M{cx - X.CAV_D / 2 * s - 1.2:.2f},{yl:.2f} h{X.CAV_D * s + 2.4:.2f}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="0.9 0.6"/>')
        o.append(arrow(cx + DR * s + 3.0, by - 26.8, cx + DR * s + 3.0, by - 18.3, 0.6, 1.8))
        # fx-FL-3-7 (D r7 #1): the bubble's true size is kept (86 %: p0 / (p0 + dp)); the change is made visible by a
        # round close-up (1.1 x) of the bubble's lower edge: the dashed line where the loose bubble ended, the water
        # risen above it (up arrow) to the smaller bubble's edge, and the label 'smaller'
        kz, zcx, zcy, zr = 1.1, 33.2, 8.6, 5.4
        zmid = (zb + zb0) / 2
        yb_z, yb0_z = zcy - (zb - zmid) * kz, zcy - (zb0 - zmid) * kz
        inner = (f'<rect x="{zcx - zr:.2f}" y="{zcy - zr:.2f}" width="{2 * zr:.2f}" height="{2 * zr:.2f}" fill="{WATER}"/>'
                 + diver(1, zcx, zcy + zmid * kz, kz, section=zb)
                 + f'<path d="M{zcx - X.CAV_D / 2 * kz - 1.5:.2f},{yb0_z:.2f} h{X.CAV_D * kz + 3.0:.2f}" stroke="{INK}" '
                   f'stroke-width="0.5" stroke-dasharray="1.1 0.7"/>'
                 + arrow(zcx, yb0_z + 0.2, zcx, yb_z + 0.3, 0.5, 1.2))
        o.append(zoom(zcx, zcy, zr, inner, cx, by - zmid * s))
        o.append(label(zcx - zr - 1.0, 5.2, "smaller", anchor="end"))
        for side in (-1, 1):
            x = xL if side < 0 else xR
            o.append(hand(x + side * 0.3, 33.0, k=0.95, side=side))
            o.append(arrow(x + side * 13.5, 22.0, x + side * 1.2, 22.0, 0.6, 1.8))
    else:
        by = wy + float_z(3) * s
        o.append(diver(1, cx, by, s, section=zb))
    # fx-FL-3-2 (judge D r2 #5): 'air' on the dotted region, 'water' on the plain water in the diver's hole, with leaders
    ya = by - (zb + 3.0) * s
    yw = by - X.BOTTOM_H * 0.5 * s
    if squeezed:
        la, lw = (6.2, 15.0), (3.6, H - 2.4)                # above the left hand and below it; fx-FL-3-3 (D r3 #6): inside the wall
    else:
        la, lw = (5.0, ya + 1.3), (W - 15.0, yw + 1.3)      # fx-FL-3-3 (D r3 #6): 'air' clear of the tank wall
    o.append(f'<path d="M{la[0] + 6.4:.2f},{la[1] - 1.3:.2f} L{cx - 0.8:.2f},{ya:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(label(la[0], la[1], "air"))
    ex = lw[0] - 0.6 if lw[0] > cx else lw[0] + 11.0
    o.append(f'<path d="M{ex:.2f},{lw[1] - 1.3:.2f} L{cx:.2f},{yw:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(label(lw[0], lw[1], "water"))
    save(name, W, H, "".join(o), {"page": 11, "kind": "science", "parts_in_state": ["diver_1"], "parts_drawn": ["diver_1"],
                                  "arrows": [], "bubble_low_z": round(zb, 2), "air_ml": round(air, 3),
                                  "hides": "after the reveal (page 11): diver 1 cut through its axis to show the air bubble"})


# ---------------------------------------------------------------- all figures
def main():
    L.render_divers(force="--force" in sys.argv)
    bom()
    ready()
    step1()
    step2()
    rings_fig()
    step3()
    syr_fig("step-4.svg", 3, 6, W6, H6, 0.4, "4")
    step5_fig()     # fx-FL-3-6 (D r6 #4)
    # page 7: Try it 1 and 2
    s7 = 0.172
    step3("try-6.svg", 1, 7, W7, H7, s7, "6", kind="try")
    letgo_fig("try-7.svg", 1, 7, W7, H7, s7, "7")
    syr_fig("try-8.svg", 5, 7, W7, H7, 0.205, "8", kind="try")
    push_fig("try-9.svg", 2, 5, 7, W7, H7, s7, "9", kind="try", spill=True, label_ml="5 ml")
    letgo_fig("try-10.svg", 2, 7, W7, H7, s7, "10")
    sb = 0.094
    drop_fig("try-11.svg", 7, W7, H7, sb, "11", (1,), 2)
    fill_cap_fig("try-12.svg", 7, W7, H7, sb, "12", try7_bottle_divers())
    bottle_fig("try-13.svg", 7, W7, H7, sb, "13", try7_bottle_divers(), "squeeze", q=True,
               hides="diver 1 (full) on the bottom and diver 2 (5 ml) at the top before the squeeze: the Try it 1 contrast; what the squeeze does is a '?'")
    bottle_fig("try-14.svg", 7, W7, H7, sb, "14", try7_bottle_divers(), "open", q=True, hides="hands off; what happens is a '?'")
    pour_fig()
    # page 8: Try it 3 and 4
    s8 = 0.15
    # 16: steps 3, 4, 5 again with diver 1 (pr-FL-3: steps renumbered after the new step 15, the bottle emptied)
    push_fig("try-16.svg", 1, 2, 8, W8, H8, s8, "16", kind="try")
    letgo_fig("try-17.svg", 1, 8, W8, H8, s8, "17", z_at=L.J_WATER - 60.0)
    ring_count_fig()
    small_push_fig()
    tip_fig()
    repeat_fig()
    sb8 = 0.08
    refill_fig()
    drop_fig("try-23.svg", 8, W8, H8, sb8, "23", (1, 2), 3)
    fill_cap_fig("try-24.svg", 8, W8, H8, sb8, "24", top_divers())
    bottle_fig("try-25.svg", 8, W8, H8, sb8, "25", top_divers(), "squeeze", q=True,
               hides="all three divers drawn at the top with a '?': the race order is not shown")
    bottle_fig("try-26.svg", 8, W8, H8, sb8, "26", top_divers(), "open", q=True, hides="hands off, all three at the top, '?'")
    guess_back_fig()
    guess_card("guess-a.svg", "A", [1])
    guess_card("guess-b.svg", "B", [1, 2, 3])
    guess_card("guess-c.svg", "C", [3])
    why_fig("why-loose.svg", False)
    why_fig("why-squeezed.svg", True)
    json.dump(FIGS, open(F("figures.json"), "w"), indent=1)
    print(len(FIGS), "figures")


def ring_count_fig():
    """step 18: diver 1 floating in the jug with rings above the water (the set-up state, 3 rings); a zoom on the stem
    with a '?' over the count"""
    W, H, s = W8, H8, 0.15
    v = jug_view(W, H, s, cx=W / 2 - 1.0)
    bz = L.J_WATER - float_z(3)
    d = put(1, v, -20.0, bz)
    o = [jug(v.ox, v.oy, v.s, front=d)]
    tx, ty = v(-20.0, L.J_WATER + 6)
    inner = diver(1, 20.5 + 0.0, 9.5 + (DL - L.J_WATER + bz) * 0 + 0.0, 0.0001)
    # the close-up: the stem at 0.9x, waterline drawn across
    k = 0.85
    cx, cy, r = 19.0, 8.2, 7.6
    zb = cy + (float_z(3) - 0.0) * k - 0.0     # page y of the diver bottom in the zoom, waterline at cy + 1.8
    inner = (diver(1, cx, cy + 1.8 + float_z(3) * k, k)
             + f'<rect x="{cx - 9:.2f}" y="{cy + 1.8:.2f}" width="18" height="9" fill="{WATER}" opacity="0.75"/>'
             f'<path d="M{cx - 9:.2f},{cy + 1.8:.2f} h18" stroke="{WATER_EDGE}" stroke-width="0.5"/>')
    o.append(zoom(cx, cy, r, inner, tx, ty))
    o.append(qmark(cx + 6.4, cy + 1.6, size=7.5))
    save("try-18.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "18", "parts_in_state": ["diver_1"], "parts_drawn": ["diver_1"],
                                          "arrows": [], "hides": "the set-up only (rings showing in the jug); the count is a '?'"})


def small_push_fig():
    """step 19: one small push more: the syringe under the hole (from the lower left), the arrow on the thumb rest"""
    W, H, s = W8, H8, 0.15
    v = jug_view(W, H, s, cx=W / 2 + 1.0)
    bx, bz = 31.0, 54.0
    hole = v(bx, bz)
    hh = v(bx + DR, bz + 52)
    front = put(1, v, bx, bz) + hole_mark(hole[0], hole[1], s) + hand(hh[0] - 0.3, hh[1], k=0.5, side=1) + syringe(hole[0], hole[1] + 0.5, s, ml=0.6, ang=63, plunger_arrow=-1) + push_hand(hole[0], hole[1] + 0.5, s, 0.6, 63, 0.5)
    o = [jug(v.ox, v.oy, v.s, front=front)]
    o.append(label(1.0, 5.0, "+½ line", size=LAB))      # fx-FL-3-1 (K r1); fx-FL-3-2 (K r2 #1): half a line, as step 19 says
    save("try-19.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "19", "parts_in_state": ["diver_1"], "parts_drawn": ["diver_1"],
                                          "arrows": [{"target": "syringe.plunger", "tip_gap_mm": 0.0}, {"target": "diver_1.bottom_hole", "tip_gap_mm": 0.5}],
                                          "hides": "the diver held under the water during a small push"})


def tip_fig():
    """step 20: under the water, the diver tipped slowly from hole down towards lying flat; one bubble leaves the hole
    fx-FL-3-4 (judge K r4 #1): drawn part-way, the hole end coming up towards level (70 deg, not flat, not past flat); the curved arrow shows
    the slow tip, the bubble is the moment to turn it back
    fx-FL-3-9 (judge Q r9): air can only leave the Ø6 channel at or past flat (CAD), so the diver is drawn just past flat
    (100 deg): the hole end a little above the stem end, the bubble leaving the hole, as the figure's title says"""
    W, H, s = W8, H8, 0.15
    v = jug_view(W, H, s, cx=W / 2 + 1.0)
    tilt = 100.0
    bx, bz = -34.0, 52.0
    d = put(1, v, bx, bz, tilt=tilt)
    hole = v(bx, bz)
    hh = feat_page(v, bx, bz, "shoulder", tilt=tilt)
    front = d + hole_mark(hole[0], hole[1], s, tilt=tilt) + hand(hh[0] + 0.4, hh[1], k=0.5, side=1, ang=28) + bubbles([(hole[0] + 0.2, hole[1] - 2.4, 0.9)])
    o = [jug(v.ox, v.oy, v.s, front=front)]
    c = v(bx + 30, bz + 22)
    o.append(curved_arrow(c[0], c[1], 5.5, 250, 320, 0.5, 1.6))
    o.append(label(hole[0] - 1.2, hole[1] - 5.2, "1", size=4.2))
    save("try-20.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "20", "parts_in_state": ["diver_1"], "parts_drawn": ["diver_1"],
                                          "arrows": [{"target": "diver_1.body", "tip_gap_mm": 1.2}],
                                          "hides": "the diver tipped just past flat under the water (hole end a little up), one bubble out"})


def repeat_fig():
    """step 21: diver 2 and diver 3 floating as set (2 and 1 rings, the set-up already in panel 8) and a repeat badge"""
    W, H, s = W8, H8, 0.13
    v = jug_view(W, H, s, cx=W / 2 + 0.5)
    front = put(2, v, -26.0, L.J_WATER - float_z(2)) + put(3, v, 18.0, L.J_WATER - float_z(1))
    o = [jug(v.ox, v.oy, v.s, front=front)]
    o.append(f'<circle cx="{W - 6.2:.2f}" cy="5.4" r="5.0" fill="#ffffff" stroke="{PLUM}" stroke-width="0.6"/>')
    o.append(curved_arrow(W - 6.2, 5.4, 3.6, -120, 170, 0.55, 1.5).replace(INK, PLUM))
    o.append(label(1.0, 5.0, "16–20", size=LAB, col=PLUM))
    save("try-21.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "21", "parts_in_state": ["diver_2", "diver_3"],
                                          "parts_drawn": ["diver_2", "diver_3"], "arrows": [],
                                          "hides": "the set-up only: diver 2 at 2 rings, diver 3 at 1 ring, in the jug (as panel 8)"})


def guess_back_fig():
    """step 27: the three guess cards of page 5, small, and a hand pointing at them; '5' = page 5"""
    W, H = W8, H8
    o = []
    for i, (ch, dn) in enumerate((("A", [1]), ("B", [1, 2, 3]), ("C", [3]))):
        x = 1.0 + i * 8.9
        o.append(f'<rect x="{x:.2f}" y="6" width="8.0" height="13" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
        o.append(label(x + 4.0, 15.2, ch, size=LAB, anchor="middle", col=PLUM))
    o.append(f'<rect x="1" y="21.5" width="10.4" height="7" rx="1" fill="#fff8e6" stroke="{INK}" stroke-width="0.4"/>')
    o.append(label(6.2, 26.6, "p 5", size=LAB, anchor="middle"))
    o.append(qmark(20.0, 28.4, size=9))
    save("try-27.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "27", "parts_in_state": [], "parts_drawn": [], "arrows": [],
                                          "hides": "the guess cards only, no result"})


def pour_fig():
    """step 15 (pr-FL-3): over the sink, a hand tips the open bottle neck-down; the water and both divers fall out into the
    sink (the state step 16 needs: diver 1 and diver 2 out of the bottle)"""
    W, H, s = W7, H7, 0.075
    o = []
    # the sink basin: a shallow tub at the foot of the frame
    o.append(f'<path d="M1.2,{H - 10.0:.2f} V{H - 3.2:.2f} Q1.2,{H - 1.0:.2f} 3.6,{H - 1.0:.2f} H{W - 3.6:.2f} Q{W - 1.2:.2f},{H - 1.0:.2f} '
             f'{W - 1.2:.2f},{H - 3.2:.2f} V{H - 10.0:.2f}" fill="#eef1f4" stroke="{INK}" stroke-width="0.55"/>')
    # the bottle, open, tipped neck-down to the left; its foot up at the right
    fx, fy = W - 6.0, 9.0                  # page point of the bottle's foot centre
    ang = -125.0                           # rotate about the foot: the neck swings down to the left
    o.append(f'<g transform="rotate({ang:.1f},{fx:.2f},{fy:.2f})">' + bottle(fx, fy, s, cap=False, water=False) + '</g>')
    a = math.radians(ang)
    ln = L.B_H * s
    nx, ny = fx + ln * math.sin(a), fy - ln * math.cos(a)      # the neck mouth after the turn
    o.append(f'<path d="M{nx:.2f},{ny + 0.4:.2f} Q{nx - 1.0:.2f},{(ny + H - 2.0) / 2:.2f} {nx - 0.4:.2f},{H - 2.0:.2f}" fill="none" '
             f'stroke="{WATER_EDGE}" stroke-width="1.1" stroke-linecap="round"/>')
    o.append(diver(1, nx + 3.6, H - 1.8, s, tilt=-70.0))
    o.append(diver(2, nx + 2.8, ny + 2.0 + DL * s, s, tilt=20.0))
    o.append(arrow(nx - 3.2, ny + 1.0, nx - 3.2, H - 6.0, 0.5, 1.6))
    o.append(hand(fx + 0.6, fy - 0.4, k=0.42, side=1))
    save("try-15.svg", W, H, "".join(o), {"page": 7, "kind": "try", "step": "15", "parts_in_state": ["diver_1", "diver_2"],
                                          "parts_drawn": ["diver_1", "diver_2"], "arrows": [{"target": "sink", "tip_gap_mm": 1.0}],
                                          "hides": "the bottle emptied into the sink; no squeeze, no result"})


def refill_fig():
    """step 22 (pr-FL-3): the emptied bottle filled again as in step 1: a stream into the open neck, the water line just
    below where the bottle narrows (fx-FL-3-5); no diver inside yet (they wait in the jug)"""
    W, H, s = W8, H8, 0.08
    v = V(s, W / 2 - 2.0, H - 1.2)
    o = [bottle(v.ox, v.oy, v.s, cap=False)]
    top = v(0, L.B_H)
    o.append(f'<path d="M{top[0] - 0.3:.2f},0.4 V{top[1] + 2:.2f}" stroke="{WATER_EDGE}" stroke-width="0.9" stroke-linecap="round"/>')
    o.append(arrow(top[0] - 3.6, 0.6, top[0] - 3.6, top[1] + 0.8, 0.5, 1.6))
    save("try-22.svg", W, H, "".join(o), {"page": 8, "kind": "try", "step": "22", "parts_in_state": [], "parts_drawn": [],
                                          "arrows": [{"target": "bottle.neck", "tip_gap_mm": 0.0}],
                                          "hides": "no diver: the bottle filled again as in step 1"})


if __name__ == "__main__":
    main()
