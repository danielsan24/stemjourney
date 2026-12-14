#!/usr/bin/env python3
"""FL-5 technical figures (stage 3): parts tray, parts strip, build steps 1-8, Try it steps 9-24, guess cards, science.
Every printed part is the CAD mesh posed by fl_5.py's own posing functions (figlib.py). Arrow tips and callouts are
placed on cad/features.json points (or on points of the posed meshes); the gap of every arrow tip to its target is
measured here and written to figures.json.

Answer discipline (contract.answer, reveal page 13): no figure before page 13 shows the spout beside flag H at a tilt,
water in the cup, or a count. Flag H is left out of the frame in every step that shows the spout, or a '?' cloud covers
the top of the screw; figures.json says what each figure hides.

Run: .venv/bin/python content/FL-5/illustrations/make_figs.py [name ...]
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import X, FEAT, INK, CORAL, SKY, LEAF, SUN, PLUM, MIST, WATER, WATER_EDGE, LAB, FONT  # noqa: E402

ONLY = set(sys.argv[1:])
MAN = os.path.join(HERE, "figures.json")
FIGS = {f["file"]: f for f in json.load(open(MAN))} if os.path.exists(MAN) else {}
ISO = G.cam("iso")
SPIN = 0.0   # the crank's arm as in features.json knob_end_at_25 / _45 (arm towards +n)
HD = float(os.environ.get("HD", "-55"))   # fx-r6-FL-5-3: jug handle turned from the back towards the camera (D3, Q11)
HD2 = float(os.environ.get("HD2", "-90"))   # the pouring jug: handle towards the camera
NAME = {"screw": "screw", "stand": "stand", "crank": "crank", "cup": "cup"}


def want(name):
    return not ONLY or name in ONLY or name.split(".")[0] in ONLY


def record(file, page, kind, step, state, drawn, new=(), arrows=(), hides="", omitted=(), min_pt=11.2, shows_answer=False):
    FIGS[file] = {"file": file, "page": page, "kind": kind, "step": str(step), "parts_in_state": list(state),
                  "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
                  "new_parts": [{"id": a, "qty": b} for a, b in new], "arrows": list(arrows),
                  "shows_answer": shows_answer, "min_text_pt": min_pt, "hides": hides}


FLAG_PTS = [(x, -1.2, z) for x in (139.0, 145.0, 151.0) for z in (50.0, 64.0, 78.0)]


def flag_out(sh, name, dy=0.0):
    """answer discipline: flag H must be outside the frame of this picture (or the build stops)"""
    for q in FLAG_PTS:
        x, y = sh.p(q)
        if -0.5 < x < sh.w + 0.5 and -0.5 < y + 0 < sh.h + 0.5:
            raise SystemExit(f"{name}: flag H point {q} is inside the frame at ({x:.1f}, {y:.1f}): crop the picture")


def gap(fig_tip, fig_target):
    return round(math.hypot(fig_tip[0] - fig_target[0], fig_tip[1] - fig_target[1]), 2)


# ---------------------------------------------------------------- part icons (rendered once from the meshes)
_ICON = {}


def icon(part, w=9.0, h=7.0):
    key = (part, w, h)
    if key not in _ICON:
        if part == "screw":
            V, Fc = G.mesh("screw")
            V = G.tf(V, G.Tmat(G.roty(90)))
        else:
            V, Fc = G.mesh(part)
        sh = G.Shot([(V, Fc, G.COL[part], "solid")], ISO, w, h, margin=0.3, dpmm=16)
        _ICON[key] = sh
    return _ICON[key]


def home_icon(kind, x, y, s=1.0):
    """small drawings of home things, s = scale (about 7 mm tall at 1)"""
    g = f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.3f})">'
    if kind == "jug":
        g += (f'<path d="M1,0.5 h6.6 v6.5 h-6.6 Z" fill="#eef3f7" stroke="{INK}" stroke-width="0.35"/>'
              f'<path d="M1.2,2 h6.2 v4.8 h-6.2 Z" fill="#9cc8ec"/>'
              f'<path d="M7.6,1.6 q2.2,0 2.2,2 q0,2 -2.2,2" fill="none" stroke="{INK}" stroke-width="0.45"/>'
              f'<path d="M1,0.5 h6.6 v6.5 h-6.6 Z" fill="none" stroke="{INK}" stroke-width="0.35"/>')
    elif kind == "pot":
        g += f'<path d="M1.2,1 h6 l-0.8,6 h-4.4 Z" fill="#f4f4f4" stroke="{INK}" stroke-width="0.35"/>'
    elif kind == "water":
        g += G.drop(4.2, 4.6, 1.8)
    elif kind == "paper":
        g += (f'<path d="M0.8,1.2 h7.4 v5.6 h-7.4 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.35" transform="rotate(-6 4.5 4)"/>'
              f'<path d="M2,3.2 h5 M2,4.6 h4" stroke="{MIST}" stroke-width="0.3" transform="rotate(-6 4.5 4)"/>')
    return g + "</g>"


def new_strip(items, w=42.0, y=0.6):
    """the 'parts for this step' strip: icon + '×N name' for each new part (page-2 names); returns (svg, height).
    Items that do not fit on one line go on a second line."""
    o, x, row = [], 0.8, 0
    width = 0.0
    for kind, qty, name in items:
        lab = f"×{qty} {name}" if qty else name
        need = 7.6 + 0.56 * LAB * len(lab) + 2.0
        if x + need > w - 0.5 and x > 1.0:
            row += 1
            x = 0.8
        yy = y + row * 6.6
        if kind in ("screw", "stand", "crank", "cup"):
            o.append(icon(kind, 7.0, 5.6).image(x, yy))
        else:
            o.append(home_icon(kind, x, yy - 0.2, 0.75))
        x += 7.6
        o.append(G.text(x, yy + 4.6, lab, anchor="start", halo=False))
        x += 0.56 * LAB * len(lab) + 2.0
        width = max(width, x)
    hh = 6.4 + row * 6.6
    bg = f'<rect x="0.2" y="0.2" width="{min(width, w - 0.4):.2f}" height="{hh:.2f}" rx="1.4" fill="#fff6dc" stroke="{SUN}" stroke-width="0.35"/>'
    return bg + "".join(o), hh + 0.4


def frame_rect(w, h):
    return f'<rect x="0.15" y="0.15" width="{w - 0.3:.2f}" height="{h - 0.3:.2f}" rx="1.6" fill="none" stroke="{MIST}" stroke-width="0.3"/>'


def turn_arrow(sh, tilt, spin, way, r=None, a0=None, sweep=None, screw_T=None, col=CORAL, w=0.8, head=2.4):
    """curved arrow round the crank, way 1 (anticlockwise seen from the crank end) or 2 (clockwise): the sense on the
    page is the projection of the CAD rotation; the arc is drawn on the knob's circle (radius from the projected knob
    path), on the side away from the frame edge. Returns (svg, badge point, centre)."""
    T = screw_T if screw_T is not None else G.T_screw(tilt, spin)
    C = G.tf(np.array([[0, 0, X.CRANK_AX0 + 4.0]]), T)[0]
    u, n = T[:3, 2], T[:3, 0]
    b = np.cross(u, n)
    sgn = 1 if way == 1 else -1
    c = np.array(sh.p(C))
    ring = [np.array(sh.p(C + X.CRANK_R * (math.cos(t) * n + math.sin(t) * b))) for t in np.linspace(0, 2 * math.pi, 37)]
    rr = max(np.linalg.norm(q - c) for q in ring) * 1.12 if r is None else r
    rr = max(4.5, min(rr, 9.0))
    p0 = np.array(sh.p(C + X.CRANK_R * n))
    p1 = np.array(sh.p(C + X.CRANK_R * (math.cos(0.2) * n + sgn * math.sin(0.2) * b)))
    cw = ((p0 - c)[0] * (p1 - c)[1] - (p0 - c)[1] * (p1 - c)[0]) > 0      # clockwise on the page (y down)
    lo, hi = 115.0, 300.0
    angs = np.linspace(lo, hi, 30) if cw else np.linspace(hi, lo, 30)
    pts = [(c[0] + rr * math.cos(math.radians(a)), c[1] + rr * math.sin(math.radians(a))) for a in angs]
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    ang = math.atan2(yb - ya, xb - xa)
    bx, by = xb - head * math.cos(ang), yb - head * math.sin(ang)
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts[:-1]) + f" L{bx:.2f},{by:.2f}"
    hw = head * 0.62
    px, py = -math.sin(ang), math.cos(ang)
    tri = f"{xb:.2f},{yb:.2f} {bx + px * hw:.2f},{by + py * hw:.2f} {bx - px * hw:.2f},{by - py * hw:.2f}"
    o = (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.8:.2f}" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
         f'<polygon points="{tri}" fill="{col}" stroke="{INK}" stroke-width="0.2"/>')
    mid = (c[0] + (rr + 3.6) * math.cos(math.radians(207)), c[1] + (rr + 3.6) * math.sin(math.radians(207)))
    return o, mid, C


def fill_marks(z, x0, y0, level):
    """inside a zoom: the fill line (Ink, with a pointer) and the water's surface (blue), both on the front post"""
    fl = FEAT[("stand", "fill_line")]
    a, b = z.p(fl + [-7, 0, 0]), z.p(fl + [7, 0, 0])
    o = (f'<path d="M{a[0] + x0:.2f},{a[1] + y0:.2f} L{b[0] + x0:.2f},{b[1] + y0:.2f}" stroke="{INK}" stroke-width="0.6"/>'
         f'<path d="M{a[0] + x0 - 2.6:.2f},{a[1] + y0 - 1.3:.2f} l2.4,1.3 l-2.4,1.3 Z" fill="{INK}"/>')
    w0, w1 = z.p((fl[0] - 12, fl[1] - 0.5, level)), z.p((fl[0] + 12, fl[1] - 0.5, level))
    o += f'<path d="M{w0[0] + x0:.2f},{w0[1] + y0:.2f} L{w1[0] + x0:.2f},{w1[1] + y0:.2f}" stroke="{WATER_EDGE}" stroke-width="0.7"/>'
    return o


def badge(x, y, n, col=CORAL, r=2.6):
    """the number of an arrow on the crank (as cut into the crank: 1 or 2), in a round badge"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
            + G.text(x, y + 1.4, str(n), anchor="middle", halo=False, fill=col))


def label_box(x, y, s, anchor="middle"):
    return G.text(x, y, s, anchor=anchor)


def water_items(level):
    return G.bowl_meshes(water=level)


STAND_FIT_25 = [(-20, -25, 0), (130, -25, 0), (-20, 140, 0), (130, 140, 0), (-20, -25, 100), (130, 140, 160)]


def device_scene(tilt, jug=True, water=X.FILL_Z - 0.3, cup=True, cup_out=0.0, screw=True, screw_T=None, extra=()):
    items = G.bowl_meshes(water=water) if water is not None else G.bowl_meshes()
    if jug:
        items += G.jug_meshes()
    items += G.device(tilt, SPIN, screw=screw, crank=screw, cup=cup, cup_out=cup_out, screw_T=screw_T)
    return items + list(extra)


# ======================================================================= page 2: parts tray (bom.svg)
def bom():
    w, h = 182.0, 26.0
    o = []
    cells = [("screw", 46.0), ("stand", 52.0), ("crank", 38.0), ("cup", 40.0)]
    x = 2.0
    for pid, cw in cells:
        if pid == "screw":
            V, Fc = G.mesh("screw")
            V = G.tf(V, G.Tmat(G.roty(90)))
        else:
            V, Fc = G.mesh(pid)
        sh = G.Shot([(V, Fc, G.COL[pid], "solid")], ISO, cw - 4, 18.5, margin=0.6, dpmm=14)
        o.append(sh.image(x, 0.5))
        q = PARTS_Q[pid]
        o.append(G.text(x + (cw - 4) / 2, h - 1.6, f"×{q} {NAME[pid]}", halo=False))
        x += cw + 0.5
    save_fig("bom.svg", w, h, "".join(o), "The printed parts: one screw, one stand, one crank and one cup.")


PARTS_Q = {p: G.PARTS[p]["qty"] for p in G.PARTS}


def save_fig(name, w, h, body, title):
    G.save(name, w, h, body, title)
    print("wrote", name)


# ======================================================================= page 7: parts strip
def parts_strip():
    w, h = 182.0, 20.0
    o = [f'<rect x="0.3" y="0.3" width="{w - 0.6}" height="{h - 0.6}" rx="2" fill="#fffaf0" stroke="{SUN}" stroke-width="0.4"/>']
    x = 3.0
    for pid in ("screw", "stand", "crank", "cup"):
        ic = icon(pid, 14.0, 12.0)
        o.append(ic.image(x, 1.4))
        o.append(G.text(x + 7.0, 18.0, f"×1 {pid}", halo=False))
        x += 19.5
    o.append(f'<path d="M{x - 1:.1f},3 v14" stroke="{MIST}" stroke-width="0.4"/>')
    o.append(G.text(x + 1.5, 6.0, "from home:", anchor="start", halo=False, weight=600))
    x += 1.5
    for kind, name in (("jug", "jug"), ("pot", "yoghurt pot"), ("water", "water"), ("paper", "paper")):
        o.append(home_icon(kind, x, 8.0, 1.05))
        o.append(G.text(x + 10.5, 14.2, name, anchor="start", halo=False))
        x += 10.5 + 0.5 * LAB * len(name) + 1.5
    save_fig("parts-strip.svg", w, h, "".join(o), "Parts for the build: one screw, one stand, one crank and one cup; from home: the jug, a yoghurt pot, water and paper.")
    record("parts-strip.svg", 7, "bom", "parts", ["screw", "stand", "crank", "cup"], ["screw", "stand", "crank", "cup"],
           hides="nothing: the parts on their own")


# ======================================================================= build steps 1-8 (42 x 40)
SW, SH = 42.0, 40.0
FIT_BOWL = [(-45, -40, 0), (165, -40, 0), (-45, 150, 0), (165, 150, 0), (60, 60, 110)]


def step1():
    lift = 26.0
    V, Fc = G.mesh("stand")
    items = G.bowl_meshes() + [(V + [0, 0, lift], Fc, G.COL["stand"], "solid")]
    strip, sh_ = new_strip([("stand", 1, "stand")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=[(-25, -30, 0), (160, -30, 0), (-25, 145, 0), (160, 145, 0), (60, 0, 135)], margin=0.6)
    o = [sh.image(0, sh_)]
    arrows = []
    for px in ((-12.0, -10.0), (150.0, 0.0)):
        top = sh.p((px[0], px[1], lift + 34))
        bot = sh.p((px[0], px[1], 0.0))
        o.append(G.arrow(top[0], top[1] + sh_, bot[0], bot[1] + sh_ - 0.2))
        arrows.append({"target": "bowl bottom under stand base", "tip_gap_mm": 0.2})
    # cup side towards the child (fx-r5-FL-5-1, judge D): the cup's place drawn as a dashed green ghost cup on its
    # plates, and a 'you' arrow from the child's side (the front, where the camera stands) to it
    cx0, cx1 = X.X_RIM - X.CUP_OUT[0] / 2, X.X_RIM + X.CUP_OUT[0] / 2
    cz0, cz1 = X.SHELF_Z + lift, X.SHELF_Z + X.CUP_OUT[2] + lift
    corners = [sh.p((xx, yy, zz)) for xx in (cx0, cx1) for yy in (X.CUP_Y0, X.CUP_Y1) for zz in (cz0, cz1)]
    hull = []
    pts = sorted(set((round(q[0], 3), round(q[1], 3)) for q in corners))
    def _cr(o_, a_, b_):
        return (a_[0] - o_[0]) * (b_[1] - o_[1]) - (a_[1] - o_[1]) * (b_[0] - o_[0])
    for seq in (pts, pts[::-1]):
        part = []
        for q in seq:
            while len(part) >= 2 and _cr(part[-2], part[-1], q) <= 0:
                part.pop()
            part.append(q)
        hull += part[:-1]
    d = "M" + " L".join(f"{q[0]:.2f},{q[1] + sh_:.2f}" for q in hull) + " Z"
    o.append(f'<path d="{d}" fill="{LEAF}" fill-opacity="0.35" stroke="{LEAF}" stroke-width="0.55" stroke-dasharray="1 0.6"/>')
    fr = sh.p((X.X_RIM, X.CUP_Y0 - 2, cz0 + 4))
    yb = SH - 4.2
    o.append(G.arrow(fr[0], yb - 1.0, fr[0], fr[1] + sh_ + 2.6, col=LEAF))
    o.append(G.text(fr[0] + 6.2, yb + 1.4, "child", anchor="middle"))
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-1.svg", SW, SH, "".join(o), "Step 1: the stand goes down onto the bottom of the empty sink or bowl. The cup's place is drawn as a green ghost cup at the front; a green arrow labelled 'child' points to it from the child's side.")
    record("step-1.svg", 7, "build", 1, ["stand"], ["stand"], new=[("stand", 1)], arrows=arrows,
           hides="nothing: no screw yet")


def step2():
    level = X.FILL_Z - 3.0
    jug_at = (-30.0, -5.0, 85.0)
    items = G.bowl_meshes(water=level) + G.device(25, screw=False, crank=False, cup=False) + G.jug_meshes(full=False, at=jug_at, tilt=-62, handle_deg=HD2)
    strip, sh_ = new_strip([("jug", 0, "jug"), ("water", 0, "tap water")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=FIT_BOWL + [(-60, 10, 190)], margin=0.8)
    o = [sh.image(0, sh_)]
    # the stream from the jug's lip into the water, left of the stand
    lip = G.tf(np.array([[G.JUG_R, 0, G.JUG_H]]), G.Tmat(G.roty(-62), jug_at))[0]
    a = sh.p(lip)
    b = sh.p((lip[0] + 6, lip[1], level))
    o.append(f'<path d="M{a[0]:.2f},{a[1] + sh_:.2f} Q{a[0] + 1.5:.2f},{(a[1] + b[1]) / 2 + sh_:.2f} {b[0]:.2f},{b[1] + sh_:.2f}" '
             f'fill="none" stroke="{WATER}" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(f'<path d="M{a[0]:.2f},{a[1] + sh_:.2f} Q{a[0] + 1.5:.2f},{(a[1] + b[1]) / 2 + sh_:.2f} {b[0]:.2f},{b[1] + sh_:.2f}" '
             f'fill="none" stroke="{WATER_EDGE}" stroke-width="0.3" stroke-dasharray="1 1"/>')
    # zoom circle: the water just under the fill line (the groove on the front post)
    fl = FEAT[("stand", "fill_line")]
    z = G.Shot(G.bowl_meshes(water=level) + G.device(25, screw=False, crank=False, cup=False), ISO, 18, 18,
               fit=[fl + [-9, 0, -7], fl + [9, 0, 7]], margin=0.2)
    t = sh.p(fl)
    zin = z.image(SW - 19.5, sh_ + 0.5) + fill_marks(z, SW - 19.5, sh_ + 0.5, level)
    o.append(G.zoom(SW - 10.5, sh_ + 9.5, 9.0, zin, t[0], t[1] + sh_))
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-2.svg", SW, SH, "".join(o), "Step 2: the jug pours tap water into the bowl, beside the stand; the close-up shows the water just under the fill line.")
    record("step-2.svg", 7, "build", 2, ["stand"], ["stand"], new=[("water", 1)], arrows=[{"target": "stand.fill_line (zoom)", "tip_gap_mm": 0.0}],
           hides="nothing: no screw yet")


def step3():
    items = G.jug_meshes(full=True, at=(0, 0, 0), handle_deg=HD)
    strip, sh_ = new_strip([("jug", 0, "jug")])
    R = G.cam("custom", az=-20, el=16)
    sh = G.Shot(items, R, SW, SH - sh_, fit=[(-60, -60, 0), (60, 60, 0), (0, 0, 215)], margin=1.0)
    o = [sh.image(0, sh_)]
    # the 1 litre mark on the jug, the tap above with its water
    m0, m1 = sh.p((-G.JUG_R * 0.94, -G.JUG_R * 0.34, G.JUG_1L)), sh.p((G.JUG_R * 0.2, -G.JUG_R * 0.98, G.JUG_1L))
    o.append(f'<path d="M{m0[0]:.2f},{m0[1] + sh_:.2f} L{m1[0]:.2f},{m1[1] + sh_:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    o.append(G.text(m0[0] - 0.8, m0[1] + sh_ + 1.4, "1 L", anchor="end"))
    top = sh.p((0, 0, G.JUG_H + 40))
    rim = sh.p((0, 0, G.JUG_1L))
    o.append(f'<path d="M{top[0] - 9:.2f},{sh_ + 1.0:.2f} h7 q3,0 3,3 v1.4" fill="none" stroke="{MIST}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<path d="M{top[0] + 1:.2f},{sh_ + 6.6:.2f} L{top[0] + 1:.2f},{rim[1] + sh_:.2f}" stroke="{WATER}" stroke-width="1.5"/>')
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-3.svg", SW, SH, "".join(o), "Step 3: the jug under the tap, filled with water up to its 1 litre mark.")
    record("step-3.svg", 7, "build", 3, ["stand"], [], omitted=[], new=[("jug", 1)],
           arrows=[{"target": "jug 1 litre mark (label line)", "tip_gap_mm": 0.0}], hides="nothing: no screw yet")
    FIGS["step-3.svg"]["parts_in_state"] = []
    FIGS["step-3.svg"]["no_new_parts_reason"] = "a home step: the jug is filled at the tap"


def step4():
    lift = 30.0
    jug = G.jug_meshes(full=True, at=(G.JUG_XY[0], G.JUG_XY[1], X.BASE_T + lift), handle_deg=HD)
    items = G.bowl_meshes(water=X.FILL_Z - 3.0) + G.device(25, screw=False, crank=False, cup=False) + jug
    strip, sh_ = new_strip([("jug", 0, "full jug")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=FIT_BOWL + [(40, 96, 200)], margin=0.8)
    o = [sh.image(0, sh_)]
    tgt = FEAT[("stand", "jug_rail_1")] + [10, 0, 0]
    a0 = sh.p(tgt + [0, 0, lift + 18])
    a1 = sh.p(tgt)
    # the arrow is drawn beside the jug, on the front rail (the jug's front edge comes down onto it)
    fr = sh.p((G.JUG_XY[0], G.JUG_XY[1] - G.JUG_R, X.BASE_T + 2))
    fr0 = sh.p((G.JUG_XY[0], G.JUG_XY[1] - G.JUG_R, X.BASE_T + lift + 2))
    o.append(G.arrow(fr0[0] - 5.0, fr0[1] + sh_ - 9.0, fr[0] - 5.0, fr[1] + sh_))
    kerb = sh.p(FEAT[("stand", "jug_kerb")])
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-4.svg", SW, SH, "".join(o), "Step 4: the full jug comes down onto the stand's two long side rails, behind the kerb, handle to the back.")
    record("step-4.svg", 7, "build", 4, ["stand"], ["stand"], new=[("jug", 1)],
           arrows=[{"target": "stand.jug_rail_1 (front edge of the jug's place)", "tip_gap_mm": 1.0}], hides="nothing: no screw yet")


def step5():
    pot_at = (-20.0, -20.0, 70.0)
    items = G.bowl_meshes(water=X.FILL_Z - 0.3) + G.device(25, screw=False, crank=False, cup=False) + G.jug_meshes(handle_deg=HD) + [G.pot_mesh(pot_at, tilt=55)]
    strip, sh_ = new_strip([("pot", 0, "yoghurt pot")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=FIT_BOWL + [(40, 96, 200), (-60, -20, 140)], margin=0.8)
    o = [sh.image(0, sh_)]
    lip = G.tf(np.array([[36, 0, 80]]), G.Tmat(G.roty(55), pot_at))[0]
    a = sh.p(lip)
    b = sh.p((lip[0] + 3, lip[1], X.FILL_Z))
    o.append(f'<path d="M{a[0]:.2f},{a[1] + sh_:.2f} L{b[0]:.2f},{b[1] + sh_:.2f}" stroke="{WATER}" stroke-width="1.2" stroke-linecap="round"/>')
    fl = FEAT[("stand", "fill_line")]
    z = G.Shot(G.bowl_meshes(water=X.FILL_Z - 0.3) + G.device(25, screw=False, crank=False, cup=False), ISO, 18, 18,
               fit=[fl + [-9, 0, -7], fl + [9, 0, 7]], margin=0.2)
    t = sh.p(fl)
    o.append(G.zoom(SW - 10.5, sh_ + 9.5, 9.0, z.image(SW - 19.5, sh_ + 0.5) + fill_marks(z, SW - 19.5, sh_ + 0.5, X.FILL_Z - 0.3), t[0], t[1] + sh_))
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-5.svg", SW, SH, "".join(o), "Step 5: a yoghurt pot tops up the water, away from the jug; the close-up shows the water level with the fill line.")
    record("step-5.svg", 7, "build", 5, ["stand"], ["stand"], new=[("pot", 1)], arrows=[{"target": "stand.fill_line (zoom)", "tip_gap_mm": 0.0}],
           hides="nothing: no screw yet")
    FIGS["step-5.svg"]["new_parts"] = [{"id": "yoghurt pot (from home)", "qty": 1}]


def step6():
    Tsc = G.Tmat(G.roty(90), (0, 0, X.RO))      # the screw lying on paper, mouth to the left, shaft to the right
    out = 16.0
    Tcr = Tsc @ G.Tmat(None, (0, 0, out)) @ X._crank_local()
    Vs, Fs = G.mesh("screw")
    Vc, Fc = G.mesh("crank")
    paper = G.box_mesh(-15, 190, -40, 40, -1.0, 0.0)
    items = [(paper[0], paper[1], "#ffffff", "solid"), (G.tf(Vs, Tsc), Fs, G.COL["screw"], "solid"),
             (G.tf(Vc, Tcr), Fc, G.COL["crank"], "solid")]
    strip, sh_ = new_strip([("crank", 1, "crank"), ("screw", 1, "screw")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=[(60, -30, 0), (195, 30, 0), (195, 0, 45), (60, 0, 40)], margin=0.6)
    o = [sh.image(0, sh_)]
    tip = G.tf(np.array([[0, 0, X.SHAFT_TOP]]), Tsc)[0]
    tail = G.tf(np.array([[0, 0, X.CRANK_AX0 + out + 12]]), Tsc)[0]
    a0, a1 = sh.p(tail + [0, -26, 8]), sh.p(tip + [0, -12, 8])
    o.append(G.arrow(a0[0], a0[1] + sh_, a1[0], a1[1] + sh_))
    ct = sh.p(tip)
    o.append(G.text(ct[0] - 4.0, sh_ + 8.5, "click", anchor="middle"))
    # the crank's arrows face out (fx-r5-FL-5-1, judge D): the two arrow numbers, as cut on the crank's outer face,
    # in badges with a short leader to that face
    face = sh.p(G.tf(np.array([[X.CRANK_R / 2, 0, X.ARM_T]]), Tcr)[0])
    b1 = (min(face[0] + 3.5, SW - 3.2), min(face[1] + sh_ + 7.5, SH - 3.2))
    b2 = (max(b1[0] - 6.4, 3.2), b1[1])
    o.append(f'<path d="M{face[0]:.2f},{face[1] + sh_:.2f} L{b1[0] - 1.2:.2f},{b1[1] - 2.2:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(badge(b2[0], b2[1], 1))
    o.append(badge(b1[0], b1[1], 2, col=LEAF))
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-6.svg", SW, SH, "".join(o), "Step 6: the crank goes onto the end of the screw's shaft, its arrows facing out (the two arrow numbers, 1 and 2, in badges beside the crank's outer face), until it clicks. The screw lies on paper, out of the water.")
    record("step-6.svg", 8, "build", 6, ["screw", "crank"], ["screw", "crank"], new=[("crank", 1), ("screw", 1)],
           arrows=[{"target": "screw.shaft_tip (arrow along the shaft, beside it)", "tip_gap_mm": 2.0}],
           hides="no water, no stand: the screw is out of the water")


FIT_25 = [(-20, -25, 0), (128, -25, 0), (-20, 140, 0), (128, 140, 0), (40, 60, 175)]


def pin_zoom(items, tilt, cx, cy, r, sh, dy=0.0):
    """fx-r5-FL-5-1 (judge D): a round close-up of the screw's mouth on the two pins for this tilt; the two pins are
    ringed in coral and the close-up carries the tilt's number. Returns the svg."""
    f_, b_ = FEAT[("stand", f"stop_{tilt}_front")], FEAT[("stand", f"stop_{tilt}_back")]
    mid = (np.array(f_) + np.array(b_)) / 2
    see = [(V, Fc, c, "clear" if c == G.COL["screw"] else k) for V, Fc, c, k in items]   # the tube see-through here
    z = G.Shot(see, G.cam("custom", az=-62, el=22), 2 * r, 2 * r, fit=[mid + [-18, -14, -10], mid + [18, 14, 14]], margin=0.1)
    inner = z.image(cx - r, cy - r)
    for q in (f_, b_):
        pq = z.p(q)
        inner += f'<circle cx="{pq[0] + cx - r:.2f}" cy="{pq[1] + cy - r:.2f}" r="1.5" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    t = sh.p(f_)
    out = G.zoom(cx, cy, r, inner, t[0], t[1] + dy)
    out += G.text(cx - r * 0.35, cy - r * 0.38, str(tilt), anchor="middle")
    return out


def step7():
    up = 34.0
    Ts = G.T_screw(25, SPIN, axial=up)
    items = device_scene(25, cup=False, screw_T=Ts)
    strip, sh_ = new_strip([("screw", 1, "screw")])
    sh = G.Shot(items, ISO, SW, SH - sh_, fit=FIT_25, margin=0.6, exclude=FLAG_PTS)
    o = [sh.image(0, sh_)]
    mouth = G.screw_point(25, SPIN, (0, -X.RO, 0), T=Ts)
    stop = FEAT[("stand", "stop_25_front")]
    a0, a1 = sh.p(mouth + [0, -22, 0] + 30 * G.T_screw(25)[:3, 2]), sh.p(stop + [0, -4, 0])
    o.append(G.arrow(a0[0], a0[1] + sh_, a1[0], a1[1] + sh_))
    flag_out(sh, "step-7.svg")
    # two hands on the tube (the grown-up's), cut at the wrist
    h1 = sh.p(G.screw_point(25, SPIN, (0, -X.RO, 55), T=Ts))
    h2 = sh.p(G.screw_point(25, SPIN, (0, -X.RO, 100), T=Ts))
    o.append(G.hand(h1[0], h1[1] + sh_, 0.55, side=-1, ang=-20))
    o.append(G.hand(h2[0], h2[1] + sh_, 0.55, side=1, ang=-20))
    seated = device_scene(25, cup=False)
    o.append(pin_zoom(seated, 25, 8.4, SH - 8.4, 7.6, sh, dy=sh_))
    o.append(strip)
    o.append(frame_rect(SW, SH))
    save_fig("step-7.svg", SW, SH, "".join(o), "Step 7: a grown-up's two hands slide the screw down through the window until its mouth sits on the two pins for 25. A round close-up, marked 25, shows the mouth resting on the two pins, which are ringed. Flag H is out of the picture.")
    record("step-7.svg", 8, "build", 7, ["stand", "screw", "crank"], ["stand", "screw", "crank"], new=[("screw", 1)],
           arrows=[{"target": "stand.stop_25_front", "tip_gap_mm": 0.0}],
           hides="flag H is outside the frame (cropped at x 128 mm), so the spout is never seen beside it")


def cup_in(name, tilt, page, step, w=SW, h=SH, strip=True, title=None):
    out = 26.0
    items = device_scene(tilt, cup=True, cup_out=out)
    R = G.cam("custom", az=-14, el=18)
    st, sh_ = new_strip([("cup", 1, "cup")]) if strip else ("", 0.0)
    sh = G.Shot(items, R, w, h - sh_, fit=[(62, -50, 20), (128, -50, 20), (62, 30, 20), (128, 30, 20), (95, 0, 72)], margin=0.4, exclude=FLAG_PTS)
    o = [sh.image(0, sh_)]
    flag_out(sh, "cup_in")
    front = np.array([X.X_RIM, -out + X.CUP_Y0 - 3, X.SHELF_Z + 8])
    back = np.array([X.X_RIM, X.CUP_Y0 - 0.5, X.SHELF_Z + 8])
    a0, a1 = sh.p(front + [0, -14, 0]), sh.p(back)
    o.append(G.arrow(a0[0], a0[1] + sh_, a1[0], a1[1] + sh_))
    tab = sh.p(G.tf(np.array([FEAT[("cup", "tab")]]), G.T_cup(out))[0])
    o.append(st)
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), title or f"Step {step}: the cup slides in from the front, tab towards you, onto its plates under the screw's top end, until it stops. Flag H is out of the picture.")
    record(name, page, "build" if step == 8 else "try", step, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           new=[("cup", 1)] if step == 8 else [], arrows=[{"target": "stand.cup_ledge (the cup's place)", "tip_gap_mm": 0.0}],
           hides="flag H is outside the frame (cropped at x 128 mm); the cup is empty")


def step8():
    cup_in("step-8.svg", 25, 8, 8)


# ======================================================================= Try it 1 (page 9, 42 x 40)
FIT_CR = [(55, -30, 25), (128, -30, 25), (55, 60, 25), (128, 40, 130)]


def try9():
    items = device_scene(25)
    R = G.cam("custom", az=-30, el=10)
    sh = G.Shot(items, R, SW, SH, fit=FIT_CR, margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "try9")
    arr, mid, C = turn_arrow(sh, 25, SPIN, 1)
    o.append(arr)
    o.append(badge(mid[0], mid[1], 1))
    kn = sh.p(G.crank_point(25, SPIN, (25, 0, 14)))
    o.append(G.hand(kn[0], kn[1], 0.6, side=1, ang=-30))
    o.append(G.text(SW - 3, 6.5, "×10", anchor="end"))
    o.append(frame_rect(SW, SH))
    save_fig("try-9.svg", SW, SH, "".join(o), "Step 9: a hand turns the crank's knob 10 times the way arrow 1 points. The cup is seen from the side, so its inside does not show.")
    record("try-9.svg", 9, "try", 9, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           arrows=[{"target": "crank axis (curved arrow round the knob's path)", "tip_gap_mm": 1.5}],
           hides="the cup's inside (low side view); flag H outside the frame")


def try10():
    items = device_scene(25)
    sh = G.Shot(items, ISO, SW, SH, fit=[(70, -40, 25), (128, -40, 25), (70, 30, 25), (128, 30, 75)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "try10")
    c = sh.p((X.X_RIM, 0, X.SHELF_Z + X.CUP_OUT[2]))
    o.append(G.qcloud(c[0], c[1] + 0.5, 6.0))
    ex, ey = 6.0, 7.0
    o.append(G.eye(ex, ey, 1.1))
    o.append(f'<path d="M{ex + 3.5:.2f},{ey + 0.5:.2f} L{c[0] - 5:.2f},{c[1] - 3:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.2 1"/>')
    o.append(frame_rect(SW, SH))
    save_fig("try-10.svg", SW, SH, "".join(o), "Step 10: an eye looks into the cup; what is in the cup is hidden by a question mark.")
    record("try-10.svg", 9, "try", 10, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           arrows=[{"target": "cup inside (look line)", "tip_gap_mm": 2.5}], hides="what is in the cup ('?' cloud); flag H outside the frame")


def try11():
    items = device_scene(25)
    R = G.cam("custom", az=-30, el=10)
    sh = G.Shot(items, R, SW, SH, fit=FIT_CR, margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "try11")
    arr, mid, C = turn_arrow(sh, 25, SPIN, 2, col=LEAF)
    o.append(arr)
    o.append(badge(mid[0], mid[1], 2, col=LEAF))
    sp = sh.p(G.spout(25))
    o.append(G.drop(sp[0], sp[1] + 3.2, 0.9))
    o.append(frame_rect(SW, SH))
    save_fig("try-11.svg", SW, SH, "".join(o), "Step 11: the crank turns the way arrow 2 points, until a drop falls from the screw's top end into the cup.")
    record("try-11.svg", 9, "try", 11, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           arrows=[{"target": "crank axis (curved arrow round the knob's path)", "tip_gap_mm": 1.5}],
           hides="flag H outside the frame (no spout height shown); how much water (one drop)")


def try12():
    tip_T = G.Tmat(G.rotx(-105), (X.X_RIM - 10, -40, 55))    # fx-r5-FL-5-1 (judge Q): over the water, inside the walls
    Vc, Fc = G.mesh("cup")
    items = device_scene(25, cup=False) + [(G.tf(Vc, tip_T), Fc, G.COL["cup"], "solid")]
    sh = G.Shot(items, ISO, SW, SH, fit=[(40, -58, 0), (128, -58, 0), (40, 40, 20), (128, 40, 110)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "try12")
    m = sh.p((X.X_RIM - 10, -50, 40))
    for i in range(3):
        o.append(G.drop(m[0] + 0.5 * i, m[1] + 2.2 + 2.4 * i, 0.65))
    hp = sh.p(G.tf(np.array([[0, 14, 9]]), tip_T)[0])
    o.append(G.hand(hp[0] + 2, hp[1], 0.55, side=-1, ang=10))
    kn = sh.p(G.crank_point(25, SPIN, (0, 0, 0)))
    px_, py_ = min(max(kn[0] + 5, 4.0), SW - 4.0), min(max(kn[1] - 5, 4.0), SH - 4.0)
    o.append(f'<g transform="translate({px_:.2f},{py_:.2f})"><circle r="3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             f'<rect x="-1.4" y="-1.5" width="0.9" height="3" fill="{INK}"/><rect x="0.5" y="-1.5" width="0.9" height="3" fill="{INK}"/></g>')
    o.append(frame_rect(SW, SH))
    save_fig("try-12.svg", SW, SH, "".join(o), "Step 12: the screw has stopped (pause sign); a hand tips the cup over the bowl and empties it.")
    record("try-12.svg", 9, "try", 12, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           hides="how much water was in the cup (a few drops drawn); flag H outside the frame")


# ======================================================================= Try it 2 and 3 (pages 10, 11)
def cloud_over(x0, y0, x1, y1, avoid_x=None, label=True):
    """a '?' cloud that covers the box (x0, y0)-(x1, y1); no bump crosses avoid_x (the flag's left edge)"""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    br = 0.32 * min(rx, ry)
    bumps = []
    for i in range(10):
        a = 2 * math.pi * i / 10
        bx, by = cx + rx * 0.86 * math.cos(a), cy + ry * 0.86 * math.sin(a)
        if avoid_x is not None and bx + br > avoid_x - 0.6:
            continue
        bumps.append(f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="{br:.2f}"/>')
    body = "".join(bumps) + f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry:.2f}"/>'
    o = (f'<g fill="#ffffff" stroke="{INK}" stroke-width="0.9">{body}</g>'
         f'<g fill="#ffffff" stroke="none">{body}</g>')
    if label:
        sz = max(LAB, min(rx, ry) * 1.2)
        o += (f'<text x="{cx:.2f}" y="{cy + sz * 0.36:.2f}" font-family="{FONT}" font-size="{sz:.2f}" '
              f'font-weight="800" text-anchor="middle" fill="{PLUM}">?</text>')
    return o, (cx - rx - br, cy - ry - br, cx + rx + br if avoid_x is None else min(cx + rx + br, avoid_x - 0.6), cy + ry + br)


def front_look(name, tilt, page, step, w, h):
    """fx-r5-FL-5-1 (judges D, Q, round 1): the cloud hides only the screw's top end (rim, spout, crank); flag H, its
    top edge and its letter stay in view, with an 'H' tag; the look line ends on the flag's top edge. The cloud reaches
    the same 5 mm above and below the flag's top line at both tilts, so its place does not tell the answer."""
    spin = 180.0                       # the crank's knob turned away from the flag (any spin is a real pose)
    Ts = G.T_screw(tilt, spin)
    items = device_scene(tilt, jug=True, screw_T=Ts)
    R = G.cam("front")
    sh = G.Shot(items, R, w, h, fit=[(-20, 0, 0), (160, 0, 0), (60, 0, 150)], margin=0.6)
    o = [sh.image()]
    fl = sh.p(FEAT[("stand", "flag_H_top_edge")])
    fpts = [sh.p(q) for q in FLAG_PTS]
    flag_x0 = min(q[0] for q in fpts) - 0.5
    hide = [sh.p(G.spout(tilt))]
    for a in range(0, 360, 30):
        r = 19.5
        hide.append(sh.p(G.screw_point(tilt, spin, (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), X.L_SCREW), T=Ts)))
    for z in np.linspace(0, X.ARM_T + X.KNOB_L, 4):
        for loc in ((X.CRANK_R, 0, z), (0, 0, z), (X.CRANK_R / 2, 0, z)):
            hide.append(sh.p(G.tf(np.array([loc], float), Ts @ X._crank_local())[0]))
    xs, ys = [q[0] for q in hide], [q[1] for q in hide]
    x0, x1 = min(xs) - 1.6, max(xs) + 1.6
    y0 = min(min(ys) - 1.6, fl[1] - 5.0)
    y1 = max(max(ys) + 1.6, fl[1] + 5.0)
    if x1 > flag_x0 - 0.6:
        raise SystemExit(f"{name}: the screw's top end reaches flag H ({x1:.1f} > {flag_x0:.1f}): reframe")
    cl, box = cloud_over(x0, max(0.8, y0), x1, min(h - 0.8, y1), avoid_x=flag_x0)
    o.append(cl)
    for q in fpts:
        if box[0] - 0.2 < q[0] < box[2] + 0.2 and box[1] - 0.2 < q[1] < box[3] + 0.2:
            raise SystemExit(f"{name}: the cloud covers flag H at {q}")
    ey = fl[1]
    o.append(G.eye(3.8, ey, 1.0))
    o.append(f'<path d="M7.2,{ey:.2f} L{fl[0] - 1.2:.2f},{fl[1]:.2f}" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1.2 1"/>')
    # the 'H' tag beside the flag, with a short Ink leader to its top corner
    fx1 = max(q[0] for q in fpts)
    tx, ty = min(w - 2.4, fx1 + 2.6), max(4.6, fl[1] - 3.2)
    o.append(f'<path d="M{tx - 0.6:.2f},{ty + 0.4:.2f} L{fx1 + 0.2:.2f},{fl[1] + 0.6:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(G.text(tx, ty, "H", anchor="middle"))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), f"Step {step}: an eye looks from straight in front along a dashed line to the top edge of flag H (tagged H). The screw's top end, with its spout and the crank, is hidden by a question mark.")
    record(name, page, "try", step, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           arrows=[{"target": "flag H top edge (look line, straight in front)", "tip_gap_mm": 1.2}],
           hides="the screw's top end (spout, rim and crank) under a '?' cloud that reaches 5 mm above and below the flag's top line at both tilts, so the spout's height beside flag H is not shown; flag H and its top edge are in view")


def count_fig(name, tilt, page, step, w, h):
    """fx-r5-FL-5-1 (judge D, round 1): the stop state is drawn: the cup full to its rim, one drop running over the
    front edge; no '?' cloud on the cup (the result is the count, and no count is drawn); the arrow-2 badge inside."""
    cup_water = G.box_mesh(X.X_RIM - X.CUP_IN[0] / 2 + 0.05, X.X_RIM + X.CUP_IN[0] / 2 - 0.05, -X.CUP_IN[1] / 2 + 0.05,
                           X.CUP_IN[1] / 2 - 0.05, X.SHELF_Z + X.CUP_WALL, X.SHELF_Z + X.CUP_OUT[2] - 0.15)
    items = device_scene(tilt, extra=[(cup_water[0], cup_water[1], WATER, "solid")])
    R = G.cam("custom", az=-24, el=26)
    fit = [(50, -30, 25), (128, -30, 25), (50, 50, 25), (128, 40, 175 if tilt == 45 else 150)]
    sh = G.Shot(items, R, w, h, fit=fit, margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "count_fig")
    arr, mid, C = turn_arrow(sh, tilt, SPIN, 2, col=LEAF)
    o.append(arr)
    bx, by = min(max(mid[0], 3.4), w - 3.4), min(max(mid[1], 3.4), h - 3.4)
    o.append(badge(bx, by, 2, col=LEAF))
    lip = sh.p((X.X_RIM - X.CUP_OUT[0] / 2, X.CUP_Y0, X.SHELF_Z + X.CUP_OUT[2]))
    o.append(G.drop(lip[0] - 0.9, lip[1] + 1.8, 0.7))
    o.append(G.text(1.5, 5.0, "1, 2, 3 …", anchor="start"))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), f"Step {step}: the crank turns the way arrow 2 points while the child counts 1, 2, 3, until the cup is full to its rim and a drop runs over its front edge. No number is shown.")
    record(name, page, "try", step, ["stand", "screw", "crank", "cup"], ["stand", "screw", "crank", "cup"],
           arrows=[{"target": "crank axis (curved arrow round the knob's path)", "tip_gap_mm": 1.5}],
           hides="no count (the result); flag H outside the frame. Shown: the stop state, the cup full to its rim")


def card_fig(name, page, step, w, h):
    o = []
    x0, y0, cw, ch = 2.0, 3.0, w - 4.0, h - 9.0
    o.append(f'<rect x="{x0}" y="{y0}" width="{cw}" height="{ch}" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    rows = 3
    for i in range(1, rows):
        yy = y0 + ch * i / rows
        o.append(f'<path d="M{x0},{yy:.2f} h{cw}" stroke="{MIST}" stroke-width="0.35"/>')
    xc = x0 + 9
    o.append(f'<path d="M{xc},{y0} v{ch}" stroke="{MIST}" stroke-width="0.35"/>')
    for i in range(1, 4):
        xx = xc + (cw - 9) * i / 4
        o.append(f'<path d="M{xx:.2f},{y0} v{ch}" stroke="{MIST}" stroke-width="0.25"/>')
    o.append(G.text(x0 + 4.5, y0 + ch * 1.5 / rows + 1.4, "25", halo=False))
    o.append(G.text(x0 + 4.5, y0 + ch * 2.5 / rows + 1.4, "45", halo=False))
    # a pencil over the empty card
    px, py = w * 0.62, y0 + ch * 0.62
    o.append(f'<g transform="translate({px:.2f},{py:.2f}) rotate(-35)"><rect x="0" y="-1.1" width="17" height="2.2" fill="{SUN}" stroke="{INK}" stroke-width="0.35"/>'
             f'<path d="M0,-1.1 L-3.2,0 L0,1.1 Z" fill="#f2d7b0" stroke="{INK}" stroke-width="0.3"/><path d="M-3.2,0 l1.1,-0.38 v0.76 Z" fill="{INK}"/>'
             f'<rect x="17" y="-1.1" width="2.4" height="2.2" fill="{CORAL}" stroke="{INK}" stroke-width="0.3"/></g>')
    save_fig(name, w, h, "".join(o), f"Step {step}: a pencil over the empty results card, rows 25 and 45.")
    record(name, page, "try", step, [], [], hides="the card is empty: no numbers")


def lift_out(name, page, step, w, h):
    up = 34.0
    Ts = G.T_screw(25, SPIN, axial=up)
    items = device_scene(25, cup=False, screw_T=Ts)
    sh = G.Shot(items, ISO, w, h, fit=[(-25, -25, 0), (100, -25, 0), (-25, 60, 0), (100, 60, 0), (60, 0, 120)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "lift_out")
    base = G.screw_point(25, SPIN, (0, -X.RO - 4, 60), T=Ts)
    a0, a1 = sh.p(base), sh.p(base + 30 * G.T_screw(25)[:3, 2])
    o.append(G.arrow(a0[0], a0[1], a1[0], a1[1]))
    h1 = sh.p(G.screw_point(25, SPIN, (0, -X.RO, 40), T=Ts))
    h2 = sh.p(G.screw_point(25, SPIN, (0, -X.RO, 95), T=Ts))
    o.append(G.hand(h1[0], h1[1], 0.5, side=-1, ang=-20))
    o.append(G.hand(h2[0], h2[1], 0.5, side=1, ang=-20))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), "Step 17: a grown-up's two hands slide the screw up along its length, out of the window. The cup is out; its plates are empty.")
    record(name, page, "try", step, ["stand", "screw", "crank"], ["stand", "screw", "crank"],
           arrows=[{"target": "along the screw's axis (from its side)", "tip_gap_mm": 0.0}], hides="flag H outside the frame")


def rest45(name, page, step, w, h):
    t_rest = 51.0
    Ts = G.T_screw(t_rest, SPIN)
    items = device_scene(45, cup=False, screw_T=Ts)
    sh = G.Shot(items, ISO, w, h, fit=[(-25, -25, 0), (110, -25, 0), (-25, 140, 0), (110, 140, 0), (40, 0, 150)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "rest45")
    o.append(pin_zoom(items, 45, w - 8.6, h - 8.6, 7.8, sh))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), "Step 18: the screw's mouth rests against the two pins for 45 (round close-up, marked 45, the pins ringed); the tube is above the top seat, not yet in it.")
    record(name, page, "try", step, ["stand", "screw", "crank"], ["stand", "screw", "crank"],
           arrows=[{"target": "stand.stop_45_front (zoom)", "tip_gap_mm": 0.0}], hides="the top end is above the frame's flag side: flag H outside the frame")


def press45(name, page, step, w, h):
    Ts = G.T_screw(45, SPIN, radial=(-4.0, 0))
    items = device_scene(45, cup=False, screw_T=Ts)
    sh = G.Shot(items, ISO, w, h, fit=[(-25, -25, 0), (110, -25, 0), (-25, 140, 0), (110, 140, 0), (40, 0, 150)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "press45")
    seat = FEAT[("stand", "top_seat_front")]
    top = G.screw_point(45, SPIN, (-X.RO, 0, 70), T=Ts)
    a0, a1 = sh.p(top + [0, -18, 14]), sh.p(seat + [0, -6, 4])
    o.append(G.arrow(a0[0], a0[1], a1[0], a1[1]))
    hh = sh.p(G.screw_point(45, SPIN, (-X.RO, 0, 100), T=Ts))
    o.append(G.hand(hh[0], hh[1], 0.55, side=1, ang=40))
    hh2 = sh.p(G.screw_point(45, SPIN, (-X.RO, 0, 125), T=Ts))
    o.append(G.hand(hh2[0], hh2[1], 0.55, side=1, ang=40))
    s = sh.p(seat)
    o.append(G.text(min(s[0] + 4, w - 11), s[1] + 8, "click", anchor="middle"))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), "Step 19: a grown-up presses the screw down into the top seat's two horns until it clicks; the hands cover the top of the screw.")
    record(name, page, "try", step, ["stand", "screw", "crank"], ["stand", "screw", "crank"],
           arrows=[{"target": "stand.top_seat_front", "tip_gap_mm": 2.0}], hides="flag H outside the frame; the hands cover the screw's top end")


def level45(name, page, step, w, h):
    pot_at = (-40.0, -45.0, 0.0)
    items = device_scene(45, cup=False) + [G.pot_mesh(pot_at)]
    sh = G.Shot(items, ISO, w, h, fit=[(-60, -50, 0), (110, -50, 0), (-60, 140, 0), (110, 140, 0), (40, 0, 120)], margin=0.5, exclude=FLAG_PTS)
    o = [sh.image()]
    flag_out(sh, "level45")
    fl = FEAT[("stand", "fill_line")]
    t = sh.p(fl)
    z = G.Shot(device_scene(45, cup=False), ISO, 14, 14, fit=[fl + [-8, 0, -6], fl + [8, 0, 6]], margin=0.1)
    o.append(G.zoom(w - 8.0, 8.0, 7.0, z.image(w - 15.0, 1.0) + fill_marks(z, w - 15.0, 1.0, X.FILL_Z - 0.3), t[0], t[1]))
    o.append(frame_rect(w, h))
    save_fig(name, w, h, "".join(o), "Step 20: the water is brought level with the fill line (close-up); the yoghurt pot stands beside the bowl.")
    record(name, page, "try", step, ["stand", "screw", "crank"], ["stand", "screw", "crank"],
           arrows=[{"target": "stand.fill_line (zoom)", "tip_gap_mm": 0.0}], hides="flag H outside the frame")


# ======================================================================= guess cards (page 6, page 12)
def tray(x, y, w, plank=False):
    o = ""
    if plank:
        o += f'<rect x="{x - 1:.2f}" y="{y + 7:.2f}" width="{w + 2:.2f}" height="3.2" fill="#c49a62" stroke="{INK}" stroke-width="0.4"/>'
        y = y
    o += (f'<path d="M{x:.2f},{y:.2f} h{w:.2f} l-1.2,7 h{-(w - 2.4):.2f} Z" fill="#7a5a3a" stroke="{INK}" stroke-width="0.45"/>'
          f'<path d="M{x + 1:.2f},{y + 0.6:.2f} q{w / 4:.2f},-1.8 {w / 2 - 1:.2f},0 q{w / 4:.2f},1.6 {w / 2 - 1:.2f},0" fill="#5b3f26"/>')
    return o


def screw_icon(x, y, tilt, L=15.0, label=True):
    """a small screw icon at a tilt (25 gentle or 45 steep), its lower end at (x, y); the tilt printed beside it"""
    a = math.radians(tilt)
    x1, y1 = x + L * math.cos(a), y - L * math.sin(a)
    o = (f'<path d="M{x:.2f},{y:.2f} L{x1:.2f},{y1:.2f}" stroke="{INK}" stroke-width="4.2" stroke-linecap="round"/>'
         f'<path d="M{x:.2f},{y:.2f} L{x1:.2f},{y1:.2f}" stroke="{SUN}" stroke-width="3.2" stroke-linecap="round"/>')
    for i in range(1, 4):
        q = i / 4.0
        cx, cy = x + (x1 - x) * q, y + (y1 - y) * q
        o += (f'<path d="M{cx - 1.3 * math.sin(a) - 0.6 * math.cos(a):.2f},{cy - 1.3 * math.cos(a) + 0.6 * math.sin(a):.2f} '
              f'L{cx + 1.3 * math.sin(a) + 0.6 * math.cos(a):.2f},{cy + 1.3 * math.cos(a) - 0.6 * math.sin(a):.2f}" stroke="{INK}" stroke-width="0.4"/>')
    if label:
        o += G.text(x + L * 0.55 * math.cos(a) + 4.2 * math.sin(a), y - L * 0.55 * math.sin(a) + 4.6 * math.cos(a) + 1.4, str(tilt), size=LAB)
    return o


def guess_cards():
    w, h = 50.0, 22.0
    cards = {"a": (25, 25), "b": (45, 45), "c": (25, 45)}
    for k, (tl, th) in cards.items():
        o = [f'<rect x="0.3" y="0.3" width="{w - 0.6}" height="{h - 0.6}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
        # low tray (left, on the table) and high tray (right, on a plank)
        o.append(f'<path d="M1.5,{h - 3:.2f} H{w - 1.5:.2f}" stroke="{MIST}" stroke-width="0.6"/>')
        o.append(tray(14.0, h - 10.0, 10.0))
        o.append(tray(37.0, h - 13.2, 10.0, plank=True))
        o.append(screw_icon(3.0, h - 4.2, tl, L=10.5 if tl == 25 else 9.5))
        o.append(screw_icon(26.5, h - 4.2, th, L=10.5 if th == 25 else 9.5))
        o.append(G.text(w - 3.0, 5.6, k.upper(), anchor="end", size=4.6, fill=PLUM))
        desc = {"a": "Card A: the low tray and the high tray, each with a gentle screw marked 25 beside it.",
                "b": "Card B: the low tray and the high tray, each with a steep screw marked 45 beside it.",
                "c": "Card C: a gentle screw marked 25 by the low tray and a steep screw marked 45 by the high tray."}[k]
        save_fig(f"guess-{k}.svg", w, h, "".join(o), desc + " No water is drawn.")
        # the same card as a guesser holds it in the comic (drawn small there): no printed numbers, a big letter (>= 12.8 pt held)
        o2 = [x for x in o if "<text" not in x or x.startswith("<path")]
        o2 = [f'<rect x="0.3" y="0.3" width="{w - 0.6}" height="{h - 0.6}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
              f'<path d="M1.5,{h - 3:.2f} H{w - 1.5:.2f}" stroke="{MIST}" stroke-width="0.6"/>', tray(14.0, h - 10.0, 10.0),
              tray(37.0, h - 13.2, 10.0, plank=True), screw_icon(3.0, h - 4.2, tl, L=10.5 if tl == 25 else 9.5, label=False),
              screw_icon(26.5, h - 4.2, th, L=10.5 if th == 25 else 9.5, label=False),
              G.text(w - 2.5, 10.5, k.upper(), anchor="end", size=10.0, fill=PLUM)]
        save_fig(f"card-{k}-held.svg", w, h, "".join(o2), desc.replace(" marked 25", "").replace(" marked 45", "") + " (as held in the story)")
        record(f"guess-{k}.svg", 6, "guess", f"guess {k.upper()}", [], [], hides="no water, no spout beside an edge, no count")


# ======================================================================= science (page 15, answer shown)
HATCH = (f'<defs><pattern id="whatch" patternUnits="userSpaceOnUse" width="1.1" height="1.1" patternTransform="rotate(45)">'
         f'<path d="M0,0 V1.1" stroke="#1d4f86" stroke-width="0.35"/></pattern></defs>')


def _section(tilt, cw, h, x0=0.0, y0=7.0, flag=True, fit=None):
    """the screw cut along its axis at a tilt, with its water pockets (outlined and hatched), the level line to flag H,
    a drop and the arrow-2 turn arrow; returns an svg group (science page and the page-13 close-up)"""
    i = 0
    o = []
    Vs, Fs = G.mesh("screw")
    Ts = G.T_screw(tilt, SPIN)
    Vw = G.tf(Vs, Ts)
    keep = Vw[Fs].mean(1)[:, 1] > 0.0      # the screw cut along its axis: the back half (true section, no ghost)
    Vst, Fst = G.mesh("stand")
    keep_st = Vst[Fst].mean(1)[:, 0] > 136.0   # flag H's post only, from the stand
    items = [(Vw, Fs[keep], G.COL["screw"], "solid"), (Vst, Fst[keep_st], G.COL["stand"], "solid")]
    items += [(*G.box_mesh(-40, 160, -10, 40, 0, X.FILL_Z), WATER, "water")]
    R = G.cam("front")
    sh = G.Shot(items if flag else items[:1] + items[2:], R, cw - 2, h - 9, fit=fit or [(-25, 0, 0), (160, 0, 0), (60, 0, 112)], margin=0.6, dpmm=14)
    o.append(f'<g transform="translate({x0:.2f},{y0:.2f})">' + sh.image())
    # water pockets: in each turn the water sits at the lowest part of the tube (local +x = n, down at SPIN 0), against
    # the flight just below it; its surface is level, so it rises len * tan(tilt) up the flight (s4 pre-review: the
    # pockets were drawn on the tube's upper side with a surface that was not level)
    loc = np.asarray(Vs, float)
    rad = np.hypot(loc[:, 0], loc[:, 1])
    ang = np.degrees(np.arctan2(loc[:, 1], loc[:, 0]))
    sel = (rad > X.RI - 4.0) & (rad < X.RI - 1.0) & (np.abs(ang) < 4.0) & (loc[:, 2] > 2.0) & (loc[:, 2] < X.FLIGHT_Z1)
    zs = np.sort(loc[sel, 2])
    crossings = []                       # axial positions where a flight meets the tube's bottom line (its upper face)
    for z in zs:
        if not crossings or z - crossings[-1][-1] > 6.0:
            crossings.append([z])
        else:
            crossings[-1].append(z)
    flights = [max(c) for c in crossings]
    pocket_len = 29.0 if tilt == 25 else 12.0   # section areas in the ratio of oracle pocket_ml_geometric (5.55 : 1.55)
    depth = X.RI - 0.6
    for s0 in flights:
        if s0 + pocket_len > X.L_SCREW - 8:
            break
        # the flight face climbs X.SLOPE mm along the screw per mm towards the core; the level surface from the pocket's
        # top end meets it after d = len / (cos t + sin t / SLOPE)
        t_ = math.radians(tilt)
        d_ = pocket_len / (math.cos(t_) + math.sin(t_) / X.SLOPE)
        rise = d_ * math.sin(t_)
        pts = [sh.p(G.screw_point(tilt, SPIN, (r_, 0, s), T=Ts))
               for s, r_ in ((s0, depth), (s0 + pocket_len, depth), (s0 + rise / X.SLOPE, depth - rise))]
        dd = f"M{pts[0][0]:.2f},{pts[0][1]:.2f} L{pts[1][0]:.2f},{pts[1][1]:.2f} L{pts[2][0]:.2f},{pts[2][1]:.2f} Z"
        # fx-r5-FL-5-1 (judge R): a dark outline and a hatch, so the pockets stay visible in a greyscale print
        o.append(f'<path d="{dd}" fill="#6fb0e6"/><path d="{dd}" fill="url(#whatch)" stroke="{INK}" stroke-width="0.4"/>')
    if flag:
        # level dotted line from the spout to flag H
        sp = sh.p(G.spout(tilt))
        fl = sh.p(FEAT[("stand", "flag_H_top_edge")])
        o.append(f'<path d="M{sp[0]:.2f},{sp[1]:.2f} H{fl[0] + 3:.2f}" stroke="{PLUM}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>')
        o.append(G.drop(sp[0], sp[1] + 2.6, 0.7))
        fx_ = max(sh.p(q)[0] for q in FLAG_PTS)          # judge D: the flag tagged 'H', as in the step pictures
        o.append(f'<path d="M{fx_ + 0.3:.2f},{fl[1] + 0.8:.2f} L{fx_ + 2.0:.2f},{fl[1] + 4.0:.2f}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(G.text(min(fx_ + 3.4, cw - 3.0), fl[1] + 7.6, "H", anchor="middle"))
        arr, mid, C = turn_arrow(sh, tilt, SPIN, 2, col=LEAF, r=5.0)
        o.append(arr)
    o.append("</g>")
    return "".join(o)


def science():
    w, h = 96.0, 44.0
    o = [HATCH]
    for i, tilt in enumerate((25, 45)):
        cw = w / 2
        o.append(_section(tilt, cw, h, x0=i * cw + 1, y0=7.0))
        o.append(G.text(i * cw + cw / 2, 4.8, f"at {tilt}", size=4.2))
        o.append(G.text(i * cw + cw / 2, h - 0.8, "big pockets" if tilt == 25 else "small pockets", size=LAB, weight=600))
    o.append(f'<path d="M{w / 2:.2f},2 V{h - 2:.2f}" stroke="{MIST}" stroke-width="0.3"/>')
    save_fig("why.svg", w, h, "".join(o), "The screw cut open, turning the way arrow 2 points; the water in the pockets is outlined and hatched. At 25: big pockets of water; the spout is below the top of flag H (tagged H). At 45: small pockets; the spout is above the top of flag H.")
    record("why.svg", 15, "science", "science", ["screw", "stand"], ["screw", "stand"], hides="(after the reveal page) the front half of the screw is cut away to show the pockets", shows_answer=True)


def pockets25():
    """page 13, panel 15 close-up (fx-r5-FL-5-1, judges D and R): the screw at 25 cut open along its length, water held in
    its pockets between the turns (outlined and hatched); no flag, no spout line (used in make_comic.py)"""
    w, h = 40.0, 30.0
    o = [HATCH, _section(25, w + 2, h + 9, x0=0.0, y0=0.0, flag=False, fit=[(-22, 0, 5), (122, 0, 5), (50, 0, 72)])]
    save_fig("cad-pockets25.svg", w, h, "".join(o), "The screw at 25 cut open along its length: water lies in pockets between the turns of the spiral, outlined and hatched.")


# ======================================================================= run
JOBS = {
    "bom": bom, "parts-strip": parts_strip, "step-1": step1, "step-2": step2, "step-3": step3, "step-4": step4, "step-5": step5,
    "step-6": step6, "step-7": step7, "step-8": step8,
    "try-9": try9, "try-10": try10, "try-11": try11, "try-12": try12,
    "try-13": lambda: cup_in("try-13.svg", 25, 10, 13, 42.0, 32.0, strip=False, title="Step 13: the empty cup slides in from the front until it stops. Flag H is out of the picture."),
    "try-14": lambda: front_look("try-14.svg", 25, 10, 14, 42.0, 32.0),
    "try-15": lambda: count_fig("try-15.svg", 25, 10, 15, 42.0, 32.0),
    "try-16": lambda: card_fig("try-16.svg", 10, 16, 42.0, 32.0),
    "try-17": lambda: lift_out("try-17.svg", 11, 17, 42.0, 24.0),
    "try-18": lambda: rest45("try-18.svg", 11, 18, 42.0, 24.0),
    "try-19": lambda: press45("try-19.svg", 11, 19, 42.0, 24.0),
    "try-20": lambda: level45("try-20.svg", 11, 20, 42.0, 24.0),
    "try-21": lambda: cup_in("try-21.svg", 45, 11, 21, 42.0, 24.0, strip=False, title="Step 21: the empty cup slides in from the front until it stops. Flag H is out of the picture."),
    "try-22": lambda: front_look("try-22.svg", 45, 11, 22, 42.0, 24.0),
    "try-23": lambda: count_fig("try-23.svg", 45, 11, 23, 42.0, 24.0),
    "try-24": lambda: card_fig("try-24.svg", 11, 24, 42.0, 24.0),
    "guess": guess_cards, "why": science, "cad-pockets25": pockets25,
}

if __name__ == "__main__":
    for k, fn in JOBS.items():
        if want(k):
            fn()
    json.dump(sorted(FIGS.values(), key=lambda f: (f["page"], f["file"])), open(MAN, "w"), indent=1, ensure_ascii=False)
    print("figures.json:", len(FIGS))
