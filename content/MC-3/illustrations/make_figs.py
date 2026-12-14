#!/usr/bin/env python3
"""MC-3 step and set-up figures, drawn from the real CAD parts (experiments/MC-3/cad/mc_3.py) and
the reused MC-1 axle pin. Household objects (drinks bottle, string, door handle) are modelled simply here.
Run: .venv/bin/python content/MC-3/illustrations/make_figs.py

World frame (figure.py): X right, Y away from the viewer, Z up. The pulley wheels turn in the X-Z plane, so the
front view shows their faces; every pulley block is shown with its open side towards the viewer.
String lengths are shortened to fit the page (real set-up: the top block hook hangs about 60 cm above the floor, set with set-up C).
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "experiments", "MC-3", "cad"))
import mc_3 as X  # noqa: E402
import mc_1 as X2  # noqa: E402  (the reused axle pin)
from figure import Item, render_svg  # noqa: E402
from build123d import Align, Box, Cylinder, Polygon, Plane, Axis, Pos, revolve  # noqa: E402

out = lambda n: os.path.join(HERE, n)


def drop_specks(path, tol=0.4):
    """Remove the drawn outline/fill of the invisible frame specks (see dot())."""
    import re
    t = open(path).read()

    def keep(m):
        xy = [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+),(-?[\d.]+)", m.group(1))]
        if not xy:
            return m.group(0)
        xs, ys = [a for a, _ in xy], [b for _, b in xy]
        return "" if (max(xs) - min(xs) < tol and max(ys) - min(ys) < tol) else m.group(0)
    t = re.sub(r'<path d="([^"]*)"[^>]*/>', keep, t)
    open(path, "w").write(t)


def relabel(path, size, anchor="start"):
    """Labels at a size that prints >= 11 pt once the figure is scaled onto the page, with a white halo."""
    t = open(path).read()
    t = t.replace('font-size="4.2" font-weight="700"',
                  f'font-size="{size}" font-weight="700" text-anchor="{anchor}" stroke="#ffffff" '
                  f'stroke-width="{size * 0.22:.2f}" paint-order="stroke"')
    open(path, "w").write(t)
C3 = (Align.CENTER, Align.CENTER, Align.MIN)
STEP_H = 35.0      # printed max-height of the Build step figures (story.md style; 5 steps since round 6)
STEP_LAB = 7.0 * 46.0 / STEP_H     # step-4/5 label size (figure units)

# one arrow convention for the whole booklet (round-5 judge D): a filled-head Ink arrow that PRINTS at the same
# size in every figure, whatever the figure's scale on the page. k = printed mm per figure unit.
ARROW_SHAFT, ARROW_HEAD_L, ARROW_HEAD_W = 0.85, 3.0, 2.8     # printed mm


def ink_arrows(path, k, head=None):
    """Restyle every arrow; each keeps its own drawn length ln (only shaft width and head size are normalised)."""
    import re
    t = open(path).read()
    hL, hW = head or (ARROW_HEAD_L, ARROW_HEAD_W)

    def rep(m):
        ln, x, y, a = float(m.group(1)), float(m.group(3)), float(m.group(4)), float(m.group(5))
        sw, hl, hw = ARROW_SHAFT / k, hL / k, hW / k
        hl = min(hl, 0.6 * ln)
        return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({a:.1f})" class="ink-arrow">'
                f'<path d="M{sw / 2:.2f},0 L{ln - hl * 0.8:.2f},0" stroke="#1f2328" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
                f'<path d="M{ln - hl:.2f},{-hw / 2:.2f} L{ln:.2f},0 L{ln - hl:.2f},{hw / 2:.2f} Z" fill="#1f2328" stroke="#1f2328" '
                f'stroke-width="{sw * 0.4:.2f}" stroke-linejoin="round"/></g>')
    t = re.sub(r'<use href="[^"]*#arrow" x="0" y="[-\d.]+" width="([\d.]+)" height="([\d.]+)" preserveAspectRatio="none" '
               r'transform="translate\(([-\d.]+),([-\d.]+)\) rotate\(([-\d.]+)\)"/>', rep, t)
    open(path, "w").write(t)


def viewbox(path):
    import re
    return [float(v) for v in re.search(r'viewBox="([^"]+)"', open(path).read()).group(1).split()]


def T(R, t=(0, 0, 0)):
    R, t = np.array(R, float), np.array(t, float)
    return lambda V: V @ R.T + t


# ---------------- parts
P = {"wheel": X.wheel(), "block": X.block(), "bh": X.bottle_hook("M"), "sh": X.string_hook(),
     "gb": X.gauge_body(), "gs": X.gauge_slider("M"), "pin": X2.pin("M")}
PF = X2.PIN_FLAT
RS = X.WHEEL_D / 2 - X.GROOVE_DEPTH + 0.75 * math.sqrt(2)   # string centre radius in the groove (~23.9)
HOOK_CUP = X.HOOK_C + X.HOOK_RI       # inner arc of the block hook, from the pin (54.75)
RING_C = -(X.WHEEL_D / 2 + X.WHEEL_CLEAR) - X.CROSS_T - X.RING_R_OUT + 1.5   # ring centre along the block (-36.5)
EYE_APEX = X.EYE_C + X.EYE_HALF * X.ROOF_K                                    # bottle-hook eye top, above the bed
SH_CUP_BOTTOM = X.SH_RO - X.SH_RI        # string hook: inner arc bottom, above its own y = 0 (print)
SH_CX = X.SH_W / 2 + X.SH_RI             # string hook: curl centre x (print)
SH_TIE_Y = X.SH_RO + X.SH_LEN - 4.0      # string hook: tie hole y (print)


def block_fixed(o):     # hook end UP, open side to the viewer
    return T([[0, 0, 1], [0, -1, 0], [1, 0, 0]], (o[0] - X.PIN_Z, o[1], o[2]))


def block_moving(o):    # hook end DOWN, open side to the viewer
    return T([[0, 0, -1], [0, -1, 0], [-1, 0, 0]], (o[0] + X.PIN_Z, o[1], o[2]))


def wheel_at(o):
    return T([[1, 0, 0], [0, 0, -1], [0, 1, 0]], (o[0], o[1] + X.WHEEL_T / 2, o[2]))


def pin_at(o, moving=False, out_=0.0):
    """MC-1 pin, head on the open (front) side; its D-flat faces the hole's flat."""
    y0 = o[1] - X.PIN_STACK / 2 - X2.PIN_HEAD_T - out_
    if not moving:
        return T([[0, 0, -1], [1, 0, 0], [0, -1, 0]], (o[0] + PF, y0, o[2]))
    return T([[0, 0, 1], [1, 0, 0], [0, 1, 0]], (o[0] - PF, y0, o[2]))


_cut = Box(400, 400, 400, align=(Align.CENTER, Align.MIN, Align.CENTER))
BLOCK_FRONT = P["block"] & Pos(0, 3.5, 0) * _cut          # open-side cheek (print +Y) -> towards the viewer
BLOCK_BACK = P["block"] - Pos(0, 3.5, 0) * _cut


def block_items(o, moving=False, colour="sky"):
    f = (block_moving if moving else block_fixed)(o)
    return [Item(BLOCK_BACK, f, colour, bias=-30), Item(BLOCK_FRONT, f, colour, bias=30)]


def pulley(o, moving=False, colour_block="sky"):
    return block_items(o, moving, colour_block) + [Item(P["wheel"], wheel_at(o), "sun"),
                                                   Item(P["pin"], pin_at(o, moving), "plum", bias=60)]


def bottle_shape():
    """Small (330 ml) drinks bottle with a 28 mm cap (neck under the ring 25, ring 33): z = 0 at the ring's underside."""
    sec = Polygon((0, -120), (32, -120), (32, -42), (12.5, -12), (12.5, 0), (16.5, 0), (16.5, 1.5), (13.7, 1.5),
                  (13.7, 3.0), (15.0, 3.0), (15.0, 20.5), (0, 20.5), align=None)
    return revolve(Plane.XZ * sec, Axis.Z, 360)


BOTTLE = bottle_shape()
WATER_LINE = -60.0


def bottle_items(neck):
    """Bottle hung from the bottle hook; neck = world point of the ring's underside on the bottle axis."""
    b = Item(BOTTLE, T(np.eye(3), neck), "grey")
    return [b]


def bottle_hook_at(neck):
    # ring underside sits in the seat floor: seat floor z = COLLAR_T - SEAT_DEPTH in the hook's print frame
    z0 = neck[2] - (X.COLLAR_T - X.SEAT_DEPTH)
    return T(np.eye(3), (neck[0], neck[1], z0))


def hung_bottle(eye_apex_world, colour="coral"):
    """Bottle hook + bottle hanging so that the eye's top sits at eye_apex_world."""
    ex, ey, ez = eye_apex_world
    neck = (ex, ey, ez - EYE_APEX + (X.COLLAR_T - X.SEAT_DEPTH))
    return [Item(P["bh"], bottle_hook_at(neck), colour, bias=30)] + bottle_items(neck), neck


def rod(p0, p1, r=0.8, colour="mist", bias=60.0):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = float(np.linalg.norm(d))
    u = d / L
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    xv = np.cross(a, u); xv /= np.linalg.norm(xv)
    yv = np.cross(u, xv)
    R = np.column_stack([xv, yv, u])
    return Item(Cylinder(radius=r, height=L, align=C3), T(R, p0), colour, bias=bias)


def polyline(pts, **kw):
    return [rod(pts[i], pts[i + 1], **kw) for i in range(len(pts) - 1)]


def arc(c, r, a0, a1, n=10, y=0.0):
    return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y,
             c[2] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def string_hook_at(cup_contact, down=False, plane="xz"):
    """String hook placed so its cup touches cup_contact. down=False: J (cup up, tie up, a load hangs in it);
    down=True: '?' (tie down, it hangs from a bar). plane: the world plane the hook lies in."""
    cx, cy, cz = cup_contact
    if plane == "xz":
        R = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)     # print y -> world z, print z -> world -y
    else:
        R = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)      # print x -> world y, print y -> world z
    if down:
        R = R @ np.diag([-1, -1, 1])                                 # 180 degrees about the print z axis
    local = np.array([SH_CX, SH_CUP_BOTTOM, X.SH_T / 2])
    t = np.array(cup_contact) - R @ local
    f = T(R, t)
    tie = R @ np.array([0.0, SH_TIE_Y, X.SH_T / 2]) + t
    return Item(P["sh"], f, "plum", bias=50), tie


# gauge: body print frame X along (0 = peg end, G_LEN = string end), roof on the bed (z = 0) -> faces the viewer
REST_X = 60.0                     # slider band end at rest (body frame)
PTR = 16.0                        # pointer tab centre on the slider
B_STRETCH = 30.0                  # pointer travel for the full bottle (straight lift), drawn
LINES = {"0": 0.0, "½": 15.0, "1": B_STRETCH}   # 1 = one whole (full) bottle; renamed from "B" (round 1, judge K: B was also set-up B)


def gauge_items(base, up=True, slider_dx=0.0, labels=True, clip=None):
    """Gauge standing upright (string end up) or upside down (string end down), roof towards the viewer."""
    if up:
        R = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)       # (x,y,z)p -> (y, z, x)
    else:
        R = np.array([[0, -1, 0], [0, 0, 1], [-1, 0, 0]], float)
    t = np.array(base, float)
    gb = P["gb"] if clip is None else P["gb"] & Pos(clip[0], -60, -60) * Box(clip[1] - clip[0], 120, 120, align=(Align.MIN, Align.MIN, Align.MIN))
    body = Item(gb, T(R, t), "leaf")
    S = np.diag([1.0, -1.0, -1.0])
    st = np.array([REST_X + slider_dx, 0.0, X.G_ROOF + X.CAV_H - X.SLIDE_CLEAR["M"]])
    # the slider is hidden inside the tube; only its pointer tab shows in the roof slot
    tab_p = Box(X.FIN_L, X.FIN_W, 1.6, align=(Align.CENTER, Align.CENTER, Align.MAX))
    slider = Item(tab_p, T(R, R @ np.array([REST_X + slider_dx + PTR, 0.0, 0.0]) + t), "coral", bias=20)
    peg_o = R @ np.array([X.G_PEG_X, 0.0, X.G_ROOF + X.CAV_H / 2]) + t
    # the peg is an MC-1 pin across the tube (axis = body Y -> world x); head on the wing-free side
    if up:   # pin axis along world +x, D-flat facing the hole's flat (body z+ = world +y)
        Rp, head = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float), np.array([-X.G_W / 2 - X2.PIN_HEAD_T, 0, 0])
    else:
        Rp, head = np.array([[-1, 0, 0], [0, 0, -1], [0, -1, 0]], float), np.array([X.G_W / 2 + X2.PIN_HEAD_T, 0, 0])
    tp = peg_o + head - Rp @ np.array([0, 0, PF])
    peg = Item(P["pin"], T(Rp, tp), "plum", bias=10)
    x0, x1 = 20.0, X.G_LEN - X.G_END - 3
    paper_p = Box(x1 - x0, X.G_W / 2 + X.G_WING - 2.0 - X.G_SLOT / 2 - 0.4, 0.3, align=(Align.MIN, Align.MIN, Align.MAX))
    paper = Item(paper_p, T(R, R @ np.array([x0, X.G_SLOT / 2 + 0.4, -0.05]) + t), "paper", bias=5)
    if clip is not None:
        x0, x1 = max(x0, clip[0] + 1), min(x1, clip[1] - 1)
        paper_p = Box(x1 - x0, X.G_W / 2 + X.G_WING - 2.0 - X.G_SLOT / 2 - 0.4, 0.3, align=(Align.MIN, Align.MIN, Align.MAX))
        paper = Item(paper_p, T(R, R @ np.array([x0, X.G_SLOT / 2 + 0.4, -0.05]) + t), "paper", bias=5)
    items = [body, slider, paper] + ([peg] if clip is None else [])
    labs = []
    for k, d in LINES.items():
        lx = REST_X + PTR + d
        ln = Box(0.9, X.G_W / 2 + X.G_WING - 2.0 - X.G_SLOT / 2 - 0.4, 0.2, align=(Align.CENTER, Align.MIN, Align.MAX))
        items.append(Item(ln, T(R, R @ np.array([lx, X.G_SLOT / 2 + 0.4, -0.36]) + t), "mist", bias=8))
        if labels:
            p = R @ np.array([lx + 1.6, X.G_W / 2 + X.G_WING - 6.0, -0.5]) + t
            labs.append((p[0], p[1], p[2], k))
    string_end = R @ np.array([X.G_LEN, 0.0, X.G_ROOF + X.CAV_H / 2]) + t
    grip = R @ np.array([30.0, 0.0, X.G_H / 2]) + t
    return items, labs, string_end, grip


# ---------------- figures
def tray_items():
    """Every printed part except the gauge at its real quantity, in two compact rows (the bottle hook lies on its side
    so the figure stays low); labels on plain background with short leaders (R5.3)."""
    items, labs, leads = [], [], []

    def put(nm, colr, x, y, z=0.0, R=np.eye(3)):
        bb = P[nm].bounding_box()
        import itertools
        V = np.array(list(itertools.product((bb.min.X, bb.max.X), (bb.min.Y, bb.max.Y), (bb.min.Z, bb.max.Z)))) @ np.array(R, float).T
        lo = V.min(0)
        items.append(Item(P[nm], T(R, (x - lo[0], y - lo[1], z - lo[2])), colr))

    put("block", "sky", 0.0, 0.0); put("block", "sky", 0.0, 46.0)   # cv5 (r8 judge D): two blocks drawn apart, not one shape
    put("wheel", "sun", 112.0, -6.0); put("wheel", "sun", 166.0, -6.0)
    put("pin", "plum", 222.0, 28.0); put("pin", "plum", 222.0, -4.0); put("pin", "plum", 222.0, 60.0)   # 3 M pins: 2 axles + 1 in the gauge (round-6 Q/F)
    put("bh", "coral", 260.0, 0.0)
    put("sh", "plum", 318.0, 0.0, R=np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float))   # fx5-9 (Q r9): stood up, true 44 mm height
    for cx, txt, y, ly in ((52.0, "2 blocks", -46.0, -2.0), (237.0, "3 pins", -46.0, -6.0), (330.0, "string hook", -46.0, -2.0)):
        labs.append((cx, y, 0.0, txt))
        leads.append(((cx, ly), (cx, y + 27.0)))      # post-cycle (fx5h): stops above the label, not in it
    labs.append((139.0, 0.0, 36.0, "2 wheels"))
    items += polyline([(139.0, 0.0, 16.0), (139.0, 0.0, 26.0)], r=0.45, colour="mist", bias=-50)
    labs.append((212.0, 0.0, 66.0, "bottle hook"))     # post-cycle (fx5h): short level leader from the label's end
    items += polyline([(255.0, 0.0, 71.0), (268.0, 0.0, 71.0)], r=0.45, colour="mist", bias=-50)
    items.append(dot((372.0, 0.0, 0.0)))
    for a, b in leads:
        items += polyline([(a[0], a[1], 0.5), (b[0], b[1], 0.5)], r=0.45, colour="mist", bias=-50)
    return items, labs


def gauge_cutaway():
    """Inside the gauge, roof taken away (round-5 judge N): which end each part goes to. Seen from the roof side,
    open end (peg) on the left, closed end (string slot) on the right; the paper scale wing below."""
    F = np.diag([1.0, -1.0, -1.0])          # body frame -> roof side up
    body = X.gauge_body() - Pos(-1, 0, -0.1) * Box(X.G_LEN - X.G_END + 1, X.CAV_W, X.G_ROOF + 0.2, align=(Align.MIN, Align.CENTER, Align.MIN))
    items = [Item(body, T(F), "leaf", bias=-40)]
    S = np.diag([1.0, -1.0, -1.0])
    st = np.array([REST_X, 0.0, X.G_ROOF + X.CAV_H - X.SLIDE_CLEAR["M"]])
    items.append(Item(P["gs"], (lambda V: (V @ S + st) @ F), "coral", bias=20))
    Rp = np.array([[0, 1, 0], [1, 0, 0], [0, 0, -1]], float)
    items.append(Item(P["pin"], T(Rp, (X.G_PEG_X, -X.G_W / 2 - X2.PIN_HEAD_T, -(X.G_ROOF + X.CAV_H / 2) + PF)), "plum", bias=10))
    zb = -4.0
    post = REST_X + 4.0
    for s in (1, -1):
        items.append(rod((X.G_PEG_X + 3.0, s * 1.0, zb), (post, s * 2.3, zb), r=0.75, colour="sun", bias=60))
    sp = REST_X + X.S_LEN - 4.0
    items += polyline([(sp, 0, zb), (X.G_LEN + 4.0, 0, zb), (X.G_LEN + 34.0, 0, zb)], r=0.7, bias=60)
    items.append(Item(Box(4.5, 4.5, 4.5, align=C3), T(np.eye(3), (X.G_LEN + 3.0, 0, zb - 2.2)), "mist", bias=70))
    # paper strip on the wing with the 0 line at the pointer
    wy0, wy1 = -(X.G_W / 2 + X.G_WING - 2.0), -(X.G_SLOT / 2 + 0.4 + 4.0)
    items.append(Item(Box(X.G_LEN - X.G_END - 28.0, wy1 - wy0, 0.3, align=(Align.MIN, Align.MIN, Align.MIN)), T(np.eye(3), (26.0, wy0, 0.05)), "paper", bias=30))
    items.append(Item(Box(1.2, wy1 - wy0, 0.3, align=(Align.CENTER, Align.MIN, Align.MIN)), T(np.eye(3), (REST_X + PTR, wy0, 0.4)), "ink", bias=80))
    # post-cycle (fx5h, judge D): every leader stops at the edge of its label, none runs into the text; the long
    # diagonal to "string tied on" is gone: that label moves to the top row with a short leader to the string where it
    # leaves the slider, and "knot outside" moves below, straight under the knot
    labs = [(-4.0, -27.5, 0, "pin + band"), (41.0, 11.5, 0, "slider + pointer"), (150.0, -27.5, 0, "knot outside"),
            (16.0, 11.5, 0, "band"), (46.0, -27.5, 0, "0 at the pointer"), (108.5, 11.5, 0, "string tied on")]
    leads = [((X.G_PEG_X, -9.5), (X.G_PEG_X, -20.0)), ((REST_X + 14.0, 4.5), (REST_X + 14.0, 8.5)),
             ((X.G_LEN + 3.0, -3.0), (X.G_LEN + 3.0, -20.0)), ((26.0, 1.5), (25.0, 8.5)),
             ((REST_X + PTR, wy0 - 1.5), (REST_X + PTR, -20.0)), ((REST_X + X.S_LEN + 6.0, 1.2), (110.5, 8.5))]
    for a, b in leads:
        items += polyline([(a[0], a[1], 3.0), (b[0], b[1], 3.0)], r=0.35, colour="mist", bias=200)
    return items, labs


def tray():
    """parts.svg: the parts tray (iso) above, the inside of the grown-up-built gauge (cutaway, from the roof side)
    below, composed into one figure; every label on plain background (R5.3)."""
    import re
    ti, tl = tray_items()
    render_svg(ti, "front-high", out("parts-a.svg"), width_mm=170, margin=3, labels=tl)
    relabel(out("parts-a.svg"), PARTS_FONT, "middle")
    drop_specks(out("parts-a.svg"))
    gi, gl = gauge_cutaway()
    gi += [dot((-6.0, 22.0, 0.0)), dot((X.G_LEN + 40.0, -30.0, 0.0))]
    render_svg(gi, "top", out("parts-b.svg"), width_mm=170, margin=2, labels=gl)
    relabel(out("parts-b.svg"), PARTS_FONT)
    drop_specks(out("parts-b.svg"))
    a, b = open(out("parts-a.svg")).read(), open(out("parts-b.svg")).read()
    va, vb_ = viewbox(out("parts-a.svg")), viewbox(out("parts-b.svg"))
    os.remove(out("parts-a.svg")); os.remove(out("parts-b.svg"))
    sa = 1.0                                     # tray drawn at 80 % so the cutaway gets the width
    wa, ha = va[2] * sa, va[3] * sa
    wb = 170.0
    hb = vb_[3] * wb / vb_[2]
    title_h = 11.0      # post-cycle (fx5h): room under the lowered tray labels
    H = ha + title_h + hb
    def inner(s, x, y, w, h, v):
        body = re.sub(r'<svg [^>]*>', '', re.sub(r'<\?xml[^>]*>', '', s), count=1)
        body = body[:body.rindex("</svg>")]
        return f'<g transform="translate({x:.2f},{y:.2f}) scale({w / v[2]:.5f})">{body}</g>'
    sv = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 {H:.1f}" width="170mm" height="{H:.1f}mm">'
          + inner(a, (170 - wa) / 2, 0, wa, ha, va)
          + f'<text x="85" y="{ha + title_h - 1.2:.2f}" text-anchor="middle" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
            f'font-size="{PARTS_FONT}" font-weight="700" fill="#59636e">Inside the stretch gauge (a grown-up puts it together):</text>'
          + inner(b, 0, ha + title_h, wb, hb, vb_) + "</svg>")
    open(out("parts.svg"), "w").write(sv)


PARTS_FONT = 6.3     # parts.svg prints at about 1:1 (62 mm max-height) -> >= 12 pt


def dot(p):
    """Invisible 0.05 mm speck: extends a figure's frame so an arrow drawn beyond the parts stays inside it."""
    return Item(Box(0.05, 0.05, 0.05), T(np.eye(3), p), "paper", bias=-500)


def step1():
    o = (0.0, 0.0, 0.0)
    items = block_items(o) + [Item(P["wheel"], wheel_at(o), "sun"),
                              Item(P["pin"], pin_at(o, out_=45.0), "plum", bias=60), dot((PF, -105.0, 0.0))]
    render_svg(items, "iso", out("step-1.svg"), width_mm=110,
               arrows=[((PF, -100.0, 0.0), (PF, -60.0, 0.0))], callouts=[(-30, 0, 50, 1)])
    drop_specks(out("step-1.svg"))
    # fx5-11 (judge D r11): a zoom circle, seen from the side: the wheel sits between the block's two sides and the
    # pin goes through all three (left of the picture, joined to the wheel's centre by a thin line)
    zoom_side(out("step-1.svg"), pulley(o), cx=-40.0, cy=72.0, r=36.0, to=(70.0, 84.0))


def zoom_side(path, items, cx, cy, r, to):
    """Add a side-view close-up of `items` (axle at the world origin) in a circle centred (cx, cy) of the figure's
    own units, widening the figure's viewBox to the left so it fits; a thin leader runs to `to`."""
    import re
    fd, tmp = tempfile.mkstemp(suffix=".svg", dir=HERE)
    os.close(fd)
    render_svg(items + [dot((0, -40, -90)), dot((0, 40, 90))], "side", tmp, width_mm=60, margin=0)
    drop_specks(tmp)
    s = open(tmp).read()
    os.remove(tmp)
    body = re.sub(r'<svg [^>]*>', '', re.sub(r'<\?xml[^>]*>', '', s), count=1)
    body = body[:body.rindex("</svg>")]
    k = r / 22.0                                  # 22 side-view units around the axle fill the circle
    sv = open(path).read()
    x0, y0, W, H = [float(v) for v in re.search(r'viewBox="([^"]+)"', sv).group(1).split()]
    nx0 = min(x0, cx - r - 2.0)
    g = (f'<defs><clipPath id="zoom1clip"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
         f'<path d="M{cx + r * 0.94:.2f},{cy + r * 0.34:.2f} L{to[0]},{to[1]}" stroke="#59636e" stroke-width="0.9" stroke-dasharray="2.4 1.6"/>'
         f'<circle cx="{to[0]}" cy="{to[1]}" r="2.2" fill="none" stroke="#59636e" stroke-width="0.9"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
         f'<g clip-path="url(#zoom1clip)"><g transform="translate({cx - 30.0 * k:.2f},{cy - 67.5 * k:.2f}) scale({k:.4f})">{body}</g></g>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1f2328" stroke-width="1.2"/>')
    sv = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                f'viewBox="{nx0:.1f} {y0:.1f} {x0 + W - nx0:.1f} {H:.1f}" width="{x0 + W - nx0:.1f}mm" height="{H:.1f}mm"', sv, count=1)
    sv = sv.rstrip()[:-len("</svg>")] + g + "</svg>"
    open(path, "w").write(sv)


def step2():
    neck = (0.0, 0.0, 0.0)
    R90 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float)   # slot opens towards -x
    z0 = -(X.COLLAR_T - X.SEAT_DEPTH)
    items = [Item(P["bh"], T(R90, (40.0, 0, z0)), "coral")] + bottle_items(neck) + [dot((112.0, 0.0, 0.0))]
    # fx5-10 (judge D r10): the finished state beside it: a second bottle with the hook seated under the ring, 'click!'
    D = np.array([150.0, 0.531 * 150.0, 0.0])        # screen-horizontal offset in the iso view
    done = [Item(P["bh"], T(R90, tuple(D + (0.0, 0.0, z0))), "coral", bias=30)] + bottle_items(tuple(D))
    items += done
    render_svg(items, "iso", out("step-2.svg"), width_mm=110,
               arrows=[((108, 0, 0.0), (68, 0, 0.0))], callouts=[(-30, 0, 50, 2)],
               labels=[(D[0] - 22.0, D[1], -48.0, "click!")])
    relabel(out("step-2.svg"), STEP_LAB * 1.18)
    drop_specks(out("step-2.svg"))


def step3():
    """Close-up of the scale, string end up; labels beside the scale lines; an arrow says where the string end is."""
    lo, hi = REST_X + PTR - 30, REST_X + PTR + B_STRETCH + 22
    gi, labs, sEnd, _ = gauge_items((0, 0, 0), clip=(lo, hi), labels=False)
    xr = X.G_W / 2 + X.G_WING + 3.0           # right of the paper wing
    labs = [(xr, 0.0, REST_X + PTR + d - 2.0, k) for k, d in LINES.items()]
    labs.append((-4.0, 0.0, hi + 9.0, "string end"))
    # fx5-11 (judge D r11): the child's hand holds the gauge below the 0 mark, string end up; nobody pulls the string
    gi += hand_items((X.G_W / 2 + 1.0, -14.0, lo + 13.0), (X.G_W / 2 + 46.0, -14.0, lo + 2.0), r=10.0)
    gi += [dot((xr + 16.0, 0.0, lo)), dot((-6.0, 0.0, hi + 14.0))]
    render_svg(gi, "front", out("step-3.svg"), width_mm=50, labels=labs, callouts=[(-24, 0, lo + 30, 3)],
               arrows=[((-11.0, 0.0, hi - 6.0), (-11.0, 0.0, hi + 12.0))])
    relabel(out("step-3.svg"), 5.0 * 46.0 / STEP_H)
    drop_specks(out("step-3.svg"))


def anchor(top):
    """The anchor as what it is (round-5 judge D): a lever door handle (round rose on the door, lever pointing left)
    with the grown-up's string loop round the lever and down to the block hook. Returns items; anchor.label is a
    point right of the rose for a 'door handle' label."""
    hx, hz = top[0], top[2]
    lz = hz + 26.0
    lever = Item(Cylinder(radius=6, height=95, align=C3), T([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], (hx - 55, 0, lz)), "grey")
    rose = Item(Cylinder(radius=17, height=6, align=C3), T([[1, 0, 0], [0, 0, 1], [0, -1, 0]], (hx + 40, 6.0, lz)), "grey", bias=-20)
    neck = Item(Cylinder(radius=8, height=10, align=C3), T([[1, 0, 0], [0, 0, 1], [0, -1, 0]], (hx + 40, 0.0, lz)), "grey", bias=-10)
    ring = arc((hx - 2, 0, lz), 7.6, 215, -35, n=14)
    loop = polyline([(hx - 2, 0, hz)] + [ring[0]]) + polyline(ring) + polyline([ring[-1], (hx - 2, 0, hz)])
    anchor.label = (hx + 60.0, 0.0, lz - 3.0)
    return [rose, neck, lever] + loop


def step4():
    """Step 4 (round-6 judge D: one change per step): the grown-up hangs one block on the door-handle loop, hook end
    up. No string yet; the arrow shows the block going up onto the loop."""
    o = (0.0, 0.0, 0.0)
    items = pulley(o) + anchor((0, 0, HOOK_CUP))
    lab = anchor.label
    items += [dot((lab[0] + 70.0, 0, lab[2])), dot((-RS, 0, -60.0))]
    render_svg(items, "front", out("step-4.svg"), width_mm=90, labels=[(lab[0], 0, lab[2] - 4, "door handle")],
               arrows=[((RS + 16, 0, -52), (RS + 16, 0, -4))], callouts=[(-45, 0, -20, 4)])
    relabel(out("step-4.svg"), STEP_LAB)
    drop_specks(out("step-4.svg"))


def step5():
    """Step 5: the child lays the string over the hung block's wheel, from the open side; both ends hang."""
    o = (0.0, 0.0, 0.0)
    items = pulley(o) + anchor((0, 0, HOOK_CUP))
    s = arc((0, 0, 0), RS, 180, 0)
    E = -48.0                                   # where the two hanging ends are drawn
    items += polyline([(-RS, 0, E)] + s + [(RS, 0, E)])
    # round 7 (judge D): the end state - the string hook hangs on one end, the gauge on the other
    sh0, tie0 = string_hook_at((0, 0, 0), down=False, plane="xz")
    sh, _ = string_hook_at(tuple(np.array([-RS, 0, E]) - np.array(tie0)), down=False, plane="xz")
    gi, _, sEnd, _ = gauge_items((0, 0, 0), up=True, labels=False, clip=(X.G_LEN - 34.0, X.G_LEN))
    gi = [g for g in gi if g.colour not in ("mist", "coral")]      # only the tube's string end shows
    shifted(gi, np.array([RS, 0, E]) - np.array(sEnd))
    items += [sh] + gi
    # fx5-13 (judge D r13): the child's hand lays the string into the top wheel's groove: it holds the gauge-side
    # string just right of the wheel, the forearm coming from the lower right
    items += hand_items((RS + 4.0, -14.0, RS - 12.0), (RS + 60.0, -14.0, RS - 40.0), r=8.0)
    lab = anchor.label
    items += [dot((-RS - 142.0, 0, RS + 27.0)), dot((RS + 68.0, 0, -E))]   # fx5-13: a tight frame, so the picture prints larger
    render_svg(items, "front", out("step-5.svg"), width_mm=90,
               labels=[(-RS - 30, 0, RS + 27, "Eopen side")],   # fx5-11: the door handle is named in step 4
               # fx5-13 (judge D r13): the arrow ends in the opening between the block's sides, on the wheel's
               # groove left of the block's spine, where the string drops in (not on the block body)
               arrows=[((-RS - 24, 0, RS + 24), (-RS * 0.62, 0, RS * 0.78 + 2.0))], callouts=[(-45, 0, -20, 5)])
    relabel(out("step-5.svg"), 8.0)       # fx5-11: still >= 11.5 pt at the figure's printed width
    import re as _r
    sv = open(out("step-5.svg")).read()
    sv = _r.sub(r'text-anchor="start"([^>]*>)E([^<]*</text>)', r'text-anchor="end"\1\2', sv)
    open(out("step-5.svg"), "w").write(sv)
    drop_specks(out("step-5.svg"))


def shifted(items, d):
    d = np.array(d, float)
    for it in items:
        it.world = (lambda f: (lambda V: f(V) + d))(it.world)
    return items


def tape_flag(p, side=1.0):
    """The child's tape flag: a small tab folded round the gauge-side strand, sticking out sideways (away from the
    block), a finger below the top wheel. Returns the items and a label point beside it."""
    p = np.array(p, float)
    tab = Item(Box(17.0, 1.2, 11.0, align=C3), T(np.eye(3), p + np.array([side * 9.0, -3.0, -5.5])), "coral", bias=70)
    return [tab], (p[0] + side * 21.0, 0.0, p[2] - 4.0)


def setup_straight():
    gi, labs, sEnd, grip = gauge_items((0, 0, 200), up=False, slider_dx=B_STRETCH)
    hook_cup = (sEnd[0], 0.0, sEnd[2] - 30)
    sh, tie = string_hook_at(hook_cup, down=False, plane="yz")
    items = gi + [sh] + [rod(sEnd, tie)]
    bi, neck = hung_bottle(hook_cup)
    items += bi
    # round 7 (judge D): in A the gauge hangs pin end up, string end down (the other way up from p. 1 and step 3);
    # remember where its marks and ends are, so setups() can label them: hold here, 0, ½, 1, string end
    R = np.array([[0, -1, 0], [0, 0, 1], [-1, 0, 0]], float)
    setup_straight.marks = {k: R @ np.array([REST_X + PTR + d, X.G_W / 2 + X.G_WING - 2.0, 0.0]) + np.array([0, 0, 200.0])
                            for k, d in LINES.items()}
    setup_straight.top = (0.0, 0.0, 200.0)
    setup_straight.send = tuple(sEnd)
    top = np.array([sEnd[0] + 30, 0, 150.0])
    return items, [(tuple(top), tuple(top + np.array([0, 0, 40.0])))]


def setup_fixed():
    """B: string over the top wheel; the gauge is pulled out to the side (with the 70 cm gauge string it hangs too
    low to pull straight down: setup_geometry() in mc_3.py)."""
    o = (0.0, 0.0, 0.0)
    items = pulley(o) + anchor((0, 0, HOOK_CUP))
    hook_cup = (-RS, 0.0, -70.0)
    sh, tie = string_hook_at(hook_cup, down=False, plane="yz")
    a = math.radians(30.0)                                   # pull direction, from straight down towards the right
    u = np.array([math.sin(a), 0.0, -math.cos(a)])
    tp = np.array([RS * math.cos(a), 0.0, RS * math.sin(a)])   # where the string leaves the wheel
    s_end = tp + 60.0 * u
    gi, labs, sEnd, grip = gauge_items((0, 0, 0), up=True, slider_dx=B_STRETCH + 3)
    Ry = np.array([[math.cos(-a), 0, math.sin(-a)], [0, 1, 0], [-math.sin(-a), 0, math.cos(-a)]])
    for it in gi:
        it.world = (lambda f: (lambda V: (f(V) - sEnd) @ Ry.T + s_end))(it.world)
    items += [sh] + polyline([tie] + arc((0, 0, 0), RS, 180, math.degrees(a)) + [tuple(s_end)]) + gi
    bi, neck = hung_bottle(hook_cup)
    items += bi
    fl, flab = tape_flag(tp + 34.0 * u)                      # gauge side, a finger below the wheel
    items += fl
    setup_fixed.flag = flab
    a0 = s_end + 70.0 * u + 38.0 * np.array([math.cos(a), 0.0, math.sin(a)])   # beside the gauge, along the pull
    return items, [(tuple(a0), tuple(a0 + 40.0 * u)), ((-RS - 42, 0, -245), (-RS - 42, 0, -200))]


def setup_moving():
    o = (0.0, 0.0, 0.0)
    # the moving block hangs in the string loop, a little left of the top block, so the string from the ring
    # (right) and the string from the top wheel (left) are both visible as separate strands
    m = (-14.0, 0.0, -140.0)
    items = pulley(o) + anchor((0, 0, HOOK_CUP)) + pulley(m, moving=True)
    # string hook hangs from the fixed block's ring ('?' way up); string down to the moving wheel's right side,
    # under it, up the left side to the top wheel, over it, and down to the gauge on the right
    ring_contact = (-4.0, 0.0, RING_C - X.RING_R_IN)
    sh, tie = string_hook_at(ring_contact, down=True, plane="xz")
    gi, labs, sEnd, grip = gauge_items((0, 0, -235), up=True, slider_dx=0.6 * B_STRETCH)
    gshift = np.array([RS + 22 - sEnd[0], 0, 0])
    shifted(gi, gshift)
    sEnd = sEnd + gshift
    labs = [(a + gshift[0], b, c, d) for (a, b, c, d) in labs]
    under = arc(m, RS, 0, -180)                       # from the right side, under, to the left side
    over = arc(o, RS, 180, 0)                          # from the left side, over, to the right side
    items += [sh] + polyline([tie, under[0]]) + polyline(under) + polyline([under[-1], over[0]]) + polyline(over) \
        + polyline([over[-1], tuple(sEnd)]) + gi
    bi, neck = hung_bottle((m[0] - 2.0, 0.0, m[2] - HOOK_CUP))
    items += bi
    g0, g1 = np.array(over[-1]), np.array(sEnd)             # gauge-side strand, top wheel -> gauge
    fl, flab = tape_flag(g0 + (g1 - g0) * (34.0 / np.linalg.norm(g1 - g0)))
    items += fl
    setup_moving.flag = flab
    return items, [((RS + 48, 0, -200), (RS + 48, 0, -245)), ((-64, 0, -325), (-64, 0, -280))]


def setups():
    """Overview of lifts A and B (set-up C has its own large before/after picture, setup-c.svg: round-5 judge D)."""
    allit, allar = [], []
    for fn, dx, dz in ((setup_straight, -190.0, -55.0), (setup_fixed, 0.0, 0.0)):
        it, ar = fn()
        shifted(it, (dx, 0, dz))
        allit += it
        allar += [((a[0] + dx, a[1], a[2] + dz), (b[0] + dx, b[1], b[2] + dz)) for a, b in ar]
    # post-cycle fix (fx5h, judge D): A and B are big bold letters like "C", top-left of each sub-figure ("Z" marker);
    # "A" is off the pull arrow
    labs = [(-445.0, 0, 182.0, "ZA"), (-85.0, 0, 182.0, "ZB")]
    f = setup_fixed.flag
    labs.append((f[0], 0, f[2], "flag"))
    # A: gauge ends and marks, labelled in one right-aligned column with short leaders (round-7 judge D; post-cycle:
    # more room, one row each so hold here, 0, ½, 1 and string end each sit clear): in A the gauge hangs pin end up
    # ("hold here") and string end down, the other way up from p. 1 and step 3
    dx, dz = -190.0, -55.0
    tx, tz = setup_straight.top[0] + dx, setup_straight.top[2] + dz
    lx = dx - 72.0
    rows = [("hold", 175.0, (tx - 6.0, tz + 2.0)), ("here", 131.0, None)]
    for (k_, zl) in (("0", 79.0), ("½", 27.0), ("1", -25.0)):
        mp = setup_straight.marks[k_]
        rows.append((k_, zl, (mp[0] + dx - 1.0, mp[2] + dz)))
    se = setup_straight.send
    rows += [("string", -77.0, (se[0] + dx - 4.0, se[2] + dz)), ("end", -121.0, None)]
    for txt, zl, tgt in rows:
        labs.append((lx, 0, zl, "E" + txt))
        if tgt:
            allit += polyline([(lx + 4.0, 0, zl + 14.0), (tgt[0], 0, tgt[1])], r=0.55, colour="mist", bias=40)
    allit += [dot((-450.0, 0, 235.0))]
    render_svg(allit, "front", out("setups.svg"), width_mm=110, margin=4, arrows=allar, labels=labs)
    k = SETUPS_PRINT_H / viewbox(out("setups.svg"))[3]          # printed mm per figure unit
    relabel(out("setups.svg"), 4.3 / k)                          # labels print at 12 pt
    import re as _r
    sv = open(out("setups.svg")).read()
    sv = _r.sub(r'text-anchor="start"([^>]*>)E([^<]*</text>)', r'text-anchor="end"\1\2', sv)   # left-hand labels end at the leader
    sv = _r.sub(r'font-size="[\d.]+" font-weight="700"([^>]*>)Z([ABC]</text>)',
                lambda m: f'font-size="{6.0 / k:.2f}" font-weight="800"' + m.group(1) + m.group(2), sv)   # big letters, as C
    open(out("setups.svg"), "w").write(sv)
    ink_arrows(out("setups.svg"), k)
    drop_specks(out("setups.svg"))


AB_PRINT_H = 56.0   # cv5 (12-page booklet): A and B are now two separate figures, each 56 mm tall on page 7


def setups_split():
    """cv5 (round-8 judge D): set-ups A and B as two separate figures (setup-a.svg, setup-b.svg), each with its own big
    bold letter top-left (as C) and room around it; A's gauge labels one per row (hold here, 0, ½, 1, string end)."""
    import re as _r
    for letter, fn, dx, dz in (("A", setup_straight, -190.0, -55.0), ("B", setup_fixed, 0.0, 0.0)):
        it, ar = fn()
        shifted(it, (dx, 0, dz))
        arr = [((a[0] + dx, a[1], a[2] + dz), (b[0] + dx, b[1], b[2] + dz)) for a, b in ar]
        labs = []
        if letter == "A":
            tx, tz = setup_straight.top[0] + dx, setup_straight.top[2] + dz
            lx = dx - 72.0
            rows = [("hold", 175.0, (tx - 6.0, tz + 2.0)), ("here", 131.0, None)]
            for (k_, zl) in (("0", 79.0), ("½", 27.0), ("1", -25.0)):
                mp = setup_straight.marks[k_]
                rows.append((k_, zl, (mp[0] + dx - 1.0, mp[2] + dz)))
            se = setup_straight.send
            rows += [("string", -77.0, (se[0] + dx - 4.0, se[2] + dz)), ("end", -121.0, None)]
            for txt, zl, tgt in rows:
                labs.append((lx, 0, zl, "E" + txt))
                if tgt:
                    it += polyline([(lx + 4.0, 0, zl + 14.0), (tgt[0], 0, tgt[1])], r=0.55, colour="mist", bias=40)
            labs.append((lx - 150.0, 0, 250.0, "ZA"))
            it += [dot((lx - 165.0, 0, 300.0)), dot((dx + 60.0, 0, -255.0))]
        else:
            f = setup_fixed.flag
            labs += [(f[0], 0, f[2], "flag"), (f[0], 0, f[2] + 32.0, "(9–12)"), (-100.0, 0, 110.0, "ZB")]   # fx5-9: B's flag is for the 9-12 Logbook
            it += [dot((-105.0, 0, 160.0))]
        out_ = out(f"setup-{letter.lower()}.svg")
        render_svg(it, "front", out_, width_mm=80, margin=4, arrows=arr, labels=labs)
        k = AB_PRINT_H / viewbox(out_)[3]
        relabel(out_, 4.3 / k)
        sv = open(out_).read()
        sv = _r.sub(r'text-anchor="start"([^>]*>)E([^<]*</text>)', r'text-anchor="end"\1\2', sv)
        sv = _r.sub(r'font-size="[\d.]+" font-weight="700"([^>]*>)Z([ABC]</text>)',
                    lambda m: f'font-size="{6.0 / k:.2f}" font-weight="800"' + m.group(1) + m.group(2), sv)
        open(out_, "w").write(sv)
        ink_arrows(out_, k)
        drop_specks(out_)



SETUPS_PRINT_H = 46.0     # printed height of setups.svg on page 3 (story.md style figure.ab: 46 mm)
C_PRINT_H = 78.0          # printed height of setup-c.svg on page 3 (mm; round 7: 78 so the 9-12 table stays on p. 3)
C_W = 120.0               # figure units


def snail_strip(x, z_top, n):
    """The snail strip (fx5-9, judge K r9): a paper strip the grown-up marks every snail-length (3 cm); drawn hanging
    from z_top with n snail-lengths and an ink tick at each mark."""
    w = 9.0
    its = [Item(Box(w, 0.6, n * SNAIL + 6.0, align=(Align.CENTER, Align.CENTER, Align.MAX)),
                T(np.eye(3), (x, 30.0, z_top + 3.0)), "pale", bias=-120)]
    for i in range(0, n + 1):
        its += polyline([(x - w / 2, 0, z_top - i * SNAIL), (x + w / 2, 0, z_top - i * SNAIL)], r=0.55, colour="ink", bias=45)
    return its


def setup_c_scene(rise, m0=-160.0, g0=-80.0, flag_start=30.0):
    """Set-up C at a given bottle rise (world mm). The anchor-to-floor height is shortened to fit the page; the rise,
    the string pulled (2 x rise) and the flag are drawn true. Returns items, key points."""
    o = (0.0, 0.0, 0.0)
    m = (-14.0, 0.0, m0 + rise)
    items = pulley(o) + anchor((0, 0, HOOK_CUP)) + pulley(m, moving=True)
    ring_contact = (-4.0, 0.0, RING_C - X.RING_R_IN)
    sh, tie = string_hook_at(ring_contact, down=True, plane="xz")
    g_end = g0 - 2.0 * rise
    gx = RS + 2.0
    gi, _, sEnd, _ = gauge_items((gx, 0, g_end - X.G_LEN), up=True, slider_dx=(0.6 * B_STRETCH if rise > 0 else 0.0), labels=False)
    under = arc(m, RS, 0, -180)
    over = arc(o, RS, 180, 0)
    sr = dict(r=1.15)
    items += [sh] + polyline([tie, under[0]], **sr) + polyline(under, **sr) + polyline([under[-1], over[0]], **sr) \
        + polyline(over, **sr) + polyline([over[-1], tuple(sEnd)], **sr) + gi
    bi, neck = hung_bottle((m[0] - 2.0, 0.0, m[2] - HOOK_CUP))
    items += bi
    bottom = neck[2] - 120.0 - rise          # the floor: where the bottle stood before the lift
    fl, flab = tape_flag((over[-1][0], 0, -flag_start - 2.0 * rise))
    items += fl
    # floor (a board edge) and the grown-up's paper mark on the door, 2 snail-lengths up, beside the bottle
    items.append(Item(Box(150.0, 20.0, 4.0, align=(Align.CENTER, Align.CENTER, Align.MAX)), T(np.eye(3), (-12.0, 30.0, bottom)), "mist", bias=-200))
    mark_z = bottom + 2 * SNAIL
    items.append(Item(Box(22.0, 0.6, 9.0, align=C3), T(np.eye(3), (m[0] - 2.0 - 32.0 - 16.0, 25.0, mark_z - 4.5)), "paper", bias=-150))
    return items, dict(m=m, tie=tie, sEnd=sEnd, bottom=bottom, mark=(m[0] - 2.0 - 32.0 - 16.0, mark_z), flag=flab,
                       over=over, under=under, neck=neck)


def setup_c():
    """Large set-up C (round-5 judges D and K): BEFORE, the bottle stands on the floor beside the grown-up's paper mark
    (2 snail-lengths up) and the flag is 1 snail-length below the top wheel; numbered callouts trace the string:
    1 string hook on the top block's ring, 2 under the moving wheel, 3 over the top wheel, 4 down to the gauge.
    AFTER: the bottle's bottom is at the mark; the flag has gone down (count again, take away the 1)."""
    allit, labs, call = [], [], []
    leaders = []
    DX = 215.0
    for dx, rise, tag in ((0.0, 0.0, "before"), (DX, 2 * SNAIL, "after")):
        it, k = setup_c_scene(rise)
        shifted(it, (dx, 0, 0))
        allit += it
        labs.append((dx - 60.0, 0, HOOK_CUP + 62.0, tag))
        mx, mz = k["mark"]
        labs.append((dx + mx - 14.0, 0, mz - 6.0, "mark"))
        # fx5-9 (judge K r9): the snail strip (paper, a tick every 3 cm) held from the wheel down past the flag;
        # before: the flag is at tick 1; after: count the ticks to the flag ('?'; the count is the child's to find)
        bx = dx + RS + 24.0                       # just right of the gauge-side string; it passes behind the gauge
        fz = -30.0 - 2 * rise
        allit += snail_strip(bx, 0.0, 6 if rise else 2)    # before: only its top end shows above the gauge
        if rise == 0:
            # fx5-10 (judge D r10): no plain '1' beside the strip (it read like threading callout 1): the flag is named
            labs.append((bx + 7.0, 0, -SNAIL - 5.0, "flag"))
        else:
            labs.append((bx + 7.0, 0, -2.0 * SNAIL - 5.0, "?"))
        if rise == 0:
            # step 1: the door mark is 2 snail-lengths up, measured with the same strip standing on the floor
            mx, mz = k["mark"]
            allit += snail_strip(mx, k["bottom"] + 2 * SNAIL, 2)
        if rise == 0:
            m = k["m"]
            call = [(-92.0, 0, -45.0, 1), (-92.0, 0, m[2] - RS - 6.0, 2), (-62.0, 0, 34.0, 3), (86.0, 0, -112.0, 4)]
            leaders = [((-80.0, -45.0), (-12.0, -45.0)),
                       ((-80.0, m[2] - RS - 6.0), (m[0] - 4.0, m[2] - RS - 3.0)),
                       ((-50.0, 26.0), (-RS * 0.62, RS * 0.62)),
                       ((74.0, -112.0), (RS + 10.0, -100.0))]
            for (a, b) in leaders:
                allit += polyline([(a[0], 0, a[1]), (b[0], 0, b[1])], r=0.55, colour="mist", bias=40)
        else:
            labs.append((bx + 7.0, 0, fz - 5.0, "flag"))
    allit += [dot((-150.0, 0, -360.0)), dot((DX + 128.0, 0, HOOK_CUP + 75.0)), dot((118.0, 0, -20.0))]
    pull = [((RS + 34.0, 0, -150.0), (RS + 34.0, 0, -195.0))]          # pull down, beside the gauge (before)
    render_svg(allit, "front", out("setup-c.svg"), width_mm=C_W, margin=3, labels=labs, callouts=call, arrows=pull)
    vb = viewbox(out("setup-c.svg"))
    kp = C_PRINT_H / vb[3]                       # printed mm per figure unit
    relabel(out("setup-c.svg"), 4.3 / kp)        # labels print at 12 pt
    ink_arrows(out("setup-c.svg"), kp)
    resize_callouts(out("setup-c.svg"), (7.6 / kp) / max(9.0, max(vb[2], vb[3]) * 0.12))   # callouts print 7.6 mm (digits >= 11 pt)
    big = '<text x="2" y="{:.2f}" font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="{:.2f}" font-weight="800" fill="#1f2328">C</text>'
    sv = open(out("setup-c.svg")).read().replace('text-anchor="start" stroke="#ffffff"', 'text-anchor="START" stroke="#ffffff"')
    import re as _r
    sv = _r.sub(r'text-anchor="START"([^>]*>mark</text>)', r'text-anchor="end"\1', sv).replace('"START"', '"start"')
    sv = sv[:sv.rindex("</svg>")] + big.format(6.0 / kp, 6.0 / kp) + "</svg>"
    open(out("setup-c.svg"), "w").write(sv)
    drop_specks(out("setup-c.svg"))


def side_pointer(path, coral="#c54f36"):
    """A big pointer triangle LEFT of the upright gauge, its tip on the pointer tab (found by its coral fill)."""
    import re
    t = open(path).read()
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)" width="([\d.]+)mm" height="([\d.]+)mm">', t)
    x0, y0, w, h = map(float, m.group(1, 2, 3, 4))
    tab = re.search(rf'<path d="([^"]+)" fill="{coral}"', t)
    xy = [(float(a), float(b)) for a, b in re.findall(r"([-\d.]+),([-\d.]+)", tab.group(1))]
    tx, cy = min(a for a, _ in xy), (min(b for _, b in xy) + max(b for _, b in xy)) / 2
    L, Hh = 11.0, 5.5
    ext = max(0.0, (x0 + 1.0) - (tx - L))
    t = t[:m.start()] + (f'viewBox="{x0 - ext:.2f} {y0:.2f} {w + ext:.2f} {h:.2f}" width="{w + ext:.2f}mm" height="{h:.2f}mm">') + t[m.end():]
    tri = (f'<path d="M{tx - L:.2f},{cy - Hh:.2f} L{tx - L:.2f},{cy + Hh:.2f} L{tx + 0.6:.2f},{cy:.2f} Z" fill="{coral}" '
           f'stroke="#1f2328" stroke-width="0.7" stroke-linejoin="round"/>')
    t = t[:t.rindex("</svg>")] + tri + "</svg>"
    open(path, "w").write(t)


def predictions_closeup():
    """The three choices drawn as the gauge is held in every other picture: upright, string end up, 0 at the bottom
    (round-5 judge D). A big pointer triangle beside each tab: past 1, on 1, before 1."""
    lo, hi = REST_X + PTR - 12, REST_X + PTR + B_STRETCH + 24
    for tag, d in (("harder", B_STRETCH + 14), ("same", B_STRETCH), ("easier", 0.6 * B_STRETCH)):
        gi, _, _, _ = gauge_items((0, 0, 0), slider_dx=d, clip=(lo, hi), labels=False)
        xr = X.G_W / 2 + X.G_WING + 2.0
        labs = [(xr, 0.0, REST_X + PTR + dd - 2.6, k) for k, dd in LINES.items()]
        labs.append((-12.0, 0.0, hi + 7.0, "string end"))
        gi += [dot((xr + 12.0, 0.0, lo)), dot((-14.0, 0.0, hi + 12.0))]
        render_svg(gi, "front", out(f"predict-{tag}.svg"), width_mm=50, margin=2, labels=labs,
                   arrows=[((-9.0, 0.0, hi - 9.0), (-9.0, 0.0, hi + 3.0))])
        relabel(out(f"predict-{tag}.svg"), PREDICT_FONT)
        side_pointer(out(f"predict-{tag}.svg"))
        vb = viewbox(out(f"predict-{tag}.svg"))
        ink_arrows(out(f"predict-{tag}.svg"), PREDICT_PRINT_H / vb[3])
        drop_specks(out(f"predict-{tag}.svg"))


PREDICT_PRINT_H = 40.0   # printed height on page 1 (story.md style: choice-grid max-height 40 mm)
PREDICT_FONT = 8.6


def predictions():
    for tag, d in (("harder", B_STRETCH + 16), ("same", B_STRETCH), ("easier", 0.6 * B_STRETCH)):
        gi, labs, _, _ = gauge_items((0, 0, 0), slider_dx=d)
        render_svg(gi, "front", out(f"predict-{tag}.svg"), width_mm=40, margin=4, labels=labs)


def why():
    # left: one string holds the whole bottle; right: two strings share the bottle (moving pulley).
    # Round 7 (judge M): long strings and long arrows, so each right arrow is visibly HALF the left one; labelled 1 and ½.
    # ink_arrows() keeps each arrow's own length (from the <use> width); heads are made smaller here so the short
    # arrows are not all head.
    TOP = 185.0
    a = (-110.0, 0.0, 0.0)
    sh, tie = string_hook_at(a, down=False, plane="yz")
    items = [sh, rod(tie, (a[0], 0, TOP))]
    bi, _ = hung_bottle(a)
    items += bi
    m = (50.0, 0.0, 55.0)
    items += pulley(m, moving=True)
    items += polyline([(m[0] - RS, 0, TOP)] + arc(m, RS, 180, 360) + [(m[0] + RS, 0, TOP)])
    bi2, _ = hung_bottle((m[0] - 2.0, 0.0, m[2] - HOOK_CUP))
    items += bi2
    L, z0 = 110.0, 65.0
    xl, xr1, xr2 = a[0] + 18, m[0] - RS - 13, m[0] + RS + 13
    items += [dot((a[0] - 40, 0, TOP + 4)), dot((m[0] + RS + 40, 0, TOP + 4))]
    labs = [(xl + 7, 0, z0 + L / 2 - 8, "1"), (xr1 - 46, 0, z0 + L / 4 - 8, "½"), (xr2 + 7, 0, z0 + L / 4 - 8, "½")]
    render_svg(items, "front", out("why.svg"), width_mm=110, labels=labs,
               arrows=[((xl, 0, z0), (xl, 0, z0 + L)), ((xr1, 0, z0), (xr1, 0, z0 + L / 2)),
                       ((xr2, 0, z0), (xr2, 0, z0 + L / 2))])
    vb = viewbox(out("why.svg"))
    k = min(WHY_COL_W / vb[2], WHY_H / vb[3])          # printed mm per figure unit
    relabel(out("why.svg"), 4.3 / k)                   # labels print at 12 pt
    ink_arrows(out("why.svg"), k, head=(2.2, 2.4))
    drop_specks(out("why.svg"))


WHY_H = 48.0         # story.md style .side-grid.whyg figure max-height (mm)
WHY_COL_W = 52.0     # Why-it-works side-grid figure column (mm) on the A4 page


# ---------------- rework cycle (fx5d): parts-for-this-step strips, the C string-measuring figure
import re as _re  # noqa: E402
import tempfile  # noqa: E402

INK = "#1f2328"
FONT = 'font-family="Avenir Next, Helvetica, Arial, sans-serif" font-weight="700"'
COL_W, STEP_MAXH = 88.5, STEP_H   # step-grid column width and .small figure max-height on the A4 page (templates/booklet-base.css)
MIN_TEXT_MM = 4.25              # 12 pt


def icon(items, view="iso"):
    """render items to an SVG string; return (svg text, w, h) in figure mm"""
    fd, tmp = tempfile.mkstemp(suffix=".svg", dir=HERE)
    os.close(fd)
    render_svg(items, view, tmp, width_mm=40, margin=1.5)
    t = open(tmp).read()
    os.remove(tmp)
    vb = [float(v) for v in _re.search(r'viewBox="([^"]+)"', t).group(1).split()]
    return t, vb[2], vb[3]


def strip(entries, icon_w=14.0, gap=2.5, pt=5.0, note=None, max_h=16.0):
    """entries: [(items, 'x2', view), ...] stacked top to bottom; the xN label sits right of each icon.
    note: optional lines printed under the last icon (same size as the xN labels)."""
    body, y = [], 0.0
    for items, lab, view in entries:
        t, w, h = icon(items, view)
        ih = min(icon_w * h / w, max_h)
        iw = ih * w / h
        inner = _re.sub(r'<svg [^>]*>', f'<svg x="{(icon_w - iw) / 2:.2f}" y="{y:.2f}" width="{iw:.2f}" height="{ih:.2f}" viewBox="0 0 {w:.1f} {h:.1f}">', t, count=1)
        inner = _re.sub(r'<\?xml[^>]*>', '', inner)
        body.append(inner)
        body.append(f'<text x="{icon_w + 1.0:.2f}" y="{y + ih / 2 + pt * 0.36:.2f}" {FONT} font-size="{pt}" fill="{INK}">{lab}</text>')
        y += ih + gap
    for line in (note or ()):
        y += pt * 0.25
        body.append(f'<text x="{(icon_w + 1.0 + pt * 2.0) / 2:.2f}" y="{y + pt * 0.75:.2f}" text-anchor="middle" {FONT} font-size="{pt}" fill="{INK}">{line}</text>')
        y += pt * 1.0
    if note:
        y += gap
    return "".join(body), icon_w + 1.0 + pt * 2.0, y - gap


def add_parts(path, entries, where="right", valign="middle", **kw):
    """parts for this step (GUIDANCE 3.1 beat 4): the xN strip beside the step picture, scaled so the xN labels
    print at >= 12 pt on the A4 page."""
    sv = open(path).read()
    x0, y0, W, H = [float(v) for v in _re.search(r'viewBox="([^"]+)"', sv).group(1).split()]
    body, sw, sh = strip(entries, **kw)
    ext, k = 0.0, 1.0
    for _ in range(8):
        Hn = max(H, (sh + 3.2) * k)
        scale = min(COL_W / (W + ext), STEP_MAXH / Hn)
        k = MIN_TEXT_MM / (5.0 * scale)
        ext = sw * k + 4 + 3 * k
    Hn = max(H, (sh + 3.2) * k)       # fx5-11: room for the strip's frame when the strip is the tallest thing
    if where == "right":
        px, nx0 = x0 + W + 4, x0
    else:
        px, nx0 = x0 - ext, x0 - ext
    py = y0 + ((Hn - sh * k) / 2 if valign == "middle" else Hn - (sh + 1.6) * k)
    g = (f'<g transform="translate({px:.2f},{py:.2f}) scale({k:.4f})">'
         f'<rect x="-1.5" y="-1.5" width="{sw + 3:.2f}" height="{sh + 3:.2f}" rx="2" fill="#f4f4f1" stroke="{INK}" stroke-width="0.35"/>{body}</g>')
    sv = _re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"',
                 f'viewBox="{nx0:.1f} {y0:.1f} {W + ext:.1f} {Hn:.1f}" width="{W + ext:.1f}mm" height="{Hn:.1f}mm"', sv, count=1)
    sv = sv.rstrip()[:-len("</svg>")] + g + "</svg>"
    open(path, "w").write(sv)


STEP5_H = 52.0     # printed max-height of the step-5 figure (story.md: .step-grid > div:nth-child(5))


def string_icon():
    """a little bundle of string: three loops"""
    pts = []
    for i in range(61):
        t = 2 * math.pi * 3 * i / 60
        pts.append((14 * math.cos(t) + i * 0.25, 0.0, 9 * math.sin(t)))
    return polyline(pts, r=0.9)


def resize_callouts(path, k):
    """scale every callout circle about its centre, kept inside the viewBox (judge R: the digits print >= 11 pt)"""
    t = open(path).read()
    vx, vy, vw, vh = [float(v) for v in _re.search(r'viewBox="([^"]+)"', t).group(1).split()]

    def f(m):
        x, y, w, h = map(float, m.group(2, 3, 4, 5))
        cx, cy = x + w / 2, y + h / 2
        nw, nh = w * k, h * k
        nx = min(max(cx - nw / 2, vx + 0.3), vx + vw - nw - 0.3)
        ny = min(max(cy - nh / 2, vy + 0.3), vy + vh - nh - 0.3)
        return f'{m.group(1)} x="{nx:.2f}" y="{ny:.2f}" width="{nw:.2f}" height="{nh:.2f}"'
    t = _re.sub(r'(<use href="[^"]*#callout-\d")\s+x="([-\d.]+)" y="([-\d.]+)" width="([-\d.]+)" height="([-\d.]+)"', f, t)
    open(path, "w").write(t)


def parts_strips():
    o = (0.0, 0.0, 0.0)
    for n, k in (("step-1", 1.85), ("step-2", 1.85), ("step-3", 1.45), ("step-4", 1.65), ("step-5", 1.65), ("step-6", 1.5)):
        resize_callouts(out(n + ".svg"), k)
    add_parts(out("step-1.svg"), [([Item(P["block"], None, "sky")], "×2", "iso"),
                                  ([Item(P["wheel"], None, "sun")], "×2", "iso"),
                                  ([Item(P["pin"], None, "plum")], "×2", "iso")])
    add_parts(out("step-2.svg"), [([Item(P["bh"], None, "coral")], "×1", "iso"),
                                  ([Item(BOTTLE, None, "grey")], "×1", "front")])
    add_parts(out("step-3.svg"), [([Item(P["gb"], None, "leaf")], "×1", "iso")])
    add_parts(out("step-4.svg"), [(pulley(o), "×1", "front")])
    # fx5-11 (judge D r11): step 5 uses the gauge-string set the grown-up made (gauge + string + string hook), as
    # drawn in the step picture, not a loose coil of string
    # fx5-13 (judge D r13): step 5's picture prints larger (tight frame, narrower strip, its own max-height in story.md)
    add_parts(out("step-5.svg"), [(gauge_set_icon(), "×1", "front")], icon_w=22.0, note=("from your", "grown-up"), valign="bottom")
    # fx5-11 (judge D r11): step 6 (ages 9-12) has its own picture and parts strip
    add_parts(out("step-6.svg"), [(scale_items((0, 0, 0)), "×1", "front"), (bottle_and_hook(), "×1", "front"),
                                  (pencil_items((0, 0, 0), (0.8, 0.0, 0.6)), "×1", "front")])
    # the '300 g' readings print at 12 pt at the figure's final size on the page (strip included)
    sv = open(out("step-6.svg")).read()
    vb = viewbox(out("step-6.svg"))
    pk = min(COL_W / vb[2], STEP_H / vb[3])
    sv = _re.sub(r'font-size="[\d.]+"([^>]*>300 g<)', lambda m: f'font-size="{4.3 / pk:.2f}"' + m.group(1), sv)
    open(out("step-6.svg"), "w").write(sv)
    for n in ("step-1", "step-2", "step-3", "step-4", "step-5", "step-6"):
        vb = viewbox(out(n + ".svg"))
        ink_arrows(out(n + ".svg"), min(COL_W / vb[2], (STEP5_H if n == "step-5" else STEP_H) / vb[3]))   # step-grid figure max-height (story.md style)


SNAIL = 30.0   # one snail-length, mm (adventure 1)


def measure():
    """Set-up C, the top wheel and the gauge-side string: BEFORE, the flag is taped 1 snail-length (3 cm) below
    where the string leaves the wheel; AFTER the lift it is further down: count again, take away the 1.
    Drawn at real scale (the strand is cut short below the flag)."""
    allit, ar, labs = [], [], []
    for dx, flag_z, tag in ((0.0, -SNAIL, "before"), (175.0, -SNAIL - 70.0, "after")):
        o = (dx, 0.0, 0.0)
        it = pulley(o) + anchor((dx, 0, HOOK_CUP))
        x = dx + RS
        bottom = flag_z - 14.0
        it += polyline(arc(o, RS, 180, 0) + [(x, 0, bottom)])
        it += polyline([(dx - RS, 0, 0), (dx - RS, 0, bottom)])
        fl, flab = tape_flag((x, 0, flag_z))
        it += fl
        # measuring line: from where the string leaves the wheel down to the flag, with end ticks
        mx = x + 30.0
        it += polyline([(mx, 0, 0), (mx, 0, flag_z)], r=0.5, colour="mist")
        it += polyline([(mx - 4, 0, 0), (mx + 4, 0, 0)], r=0.5, colour="mist")
        it += polyline([(mx - 4, 0, flag_z), (mx + 4, 0, flag_z)], r=0.5, colour="mist")
        it += [dot((mx + 30.0, 0, flag_z)), dot((dx - 72.0, 0, bottom - 2)), dot((dx, 0, HOOK_CUP + 60.0))]
        allit += it
        labs.append((dx - 70.0, 0, HOOK_CUP + 46.0, tag))
        if tag == "before":
            labs.append((mx + 6.0, 0, flag_z / 2 - 6.0, "1"))
        else:
            labs.append((mx + 6.0, 0, flag_z / 2 - 6.0, "?"))
            ar.append(((x + 12.0, 0, -18.0), (x + 12.0, 0, -58.0)))
    render_svg(allit, "front", out("measure.svg"), width_mm=90, margin=4, arrows=ar, labels=labs)
    relabel(out("measure.svg"), 7.0)
    drop_specks(out("measure.svg"))


# ---------------- fx5-11 (judge D r11): hands, the kitchen scale, the pencil, the gauge-string set, step 6
SKIN = "#b07a52"     # a child's hand, drawn as the comic draws hands (design/style/build_assets.py hand(): a round
                     # hand at the end of a forearm, Ink outline) - never a symbol or a glyph


def along(u, p0):
    """frame whose local +z runs along u, origin p0"""
    u = np.array(u, float); u /= np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    xv = np.cross(a, u); xv /= np.linalg.norm(xv)
    return T(np.column_stack([xv, np.cross(u, xv), u]), p0)


def hand_items(c, elbow, r=10.0, bias=400.0, sleeve="sky"):
    """the child's hand (a round hand facing the viewer) at c; the forearm runs towards `elbow` into a sleeve"""
    c, e = np.array(c, float), np.array(elbow, float)
    mid = c + 0.5 * (e - c)
    palm = Item(Cylinder(radius=r, height=3.0, align=C3), along((0, -1, 0), c), SKIN, bias=bias)
    return [rod(tuple(mid), tuple(e), r=0.62 * r, colour=sleeve, bias=bias - 2.0),
            rod(tuple(c), tuple(mid + 0.1 * (e - c)), r=0.42 * r, colour=SKIN, bias=bias - 1.0), palm]


def scale_items(top_c, w=210.0, d=90.0, h=66.0, disp=(176.0, 50.0)):
    """a kitchen scale: body, the weighing plate on top and a big display on the front (top_c = top centre); the
    display is drawn large so its reading prints at >= 11 pt"""
    x, y, z = top_c
    return [Item(Box(w, d, h, align=(Align.CENTER, Align.CENTER, Align.MAX)), T(np.eye(3), (x, y, z - 4.0)), "grey"),
            Item(Box(w - 16.0, d - 14.0, 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN)), T(np.eye(3), (x, y, z - 4.0)), "paper", bias=5),
            Item(Box(disp[0], 1.0, disp[1], align=C3), T(np.eye(3), (x, y - d / 2 - 0.6, z - 4.0 - h / 2 - disp[1] / 2)), "paper", bias=20)]   # C3: z = its bottom


def bottle_and_hook(neck=(0.0, 0.0, 0.0)):
    return [Item(P["bh"], bottle_hook_at(neck), "coral", bias=30)] + bottle_items(neck)


def pencil_items(tip, u, L=80.0, r=4.5):
    """a pencil: tip at `tip`, body along u (away from the tip)"""
    from build123d import Cone
    u = np.array(u, float); u /= np.linalg.norm(u)
    tip = np.array(tip, float)
    b0 = tip + 14.0 * u
    return [Item(Cone(r * 0.25, r, 14.0, align=C3), along(u, tuple(tip)), "pale", bias=300),
            Item(Cylinder(radius=r, height=L, align=C3), along(u, tuple(b0)), "sun", bias=300)]


def gauge_set_icon():
    """the gauge-string set the grown-up makes before the session: the gauge, its string and the string hook tied on"""
    gb = Item(P["gb"], None, "leaf")
    z = X.G_ROOF + X.CAV_H / 2
    e = (X.G_LEN, 0.0, z)
    sh, tie = string_hook_at((X.G_LEN - 10.0, 0.0, -62.0), down=False, plane="xz")
    pts = [e, (X.G_LEN + 22.0, 0, z - 6.0), (X.G_LEN + 30.0, 0, z - 26.0), (X.G_LEN + 18.0, 0, z - 40.0),
           (X.G_LEN - 30.0, 0, z - 34.0), (X.G_LEN - 40.0, 0, z - 22.0), (X.G_LEN - 22.0, 0, z - 14.0), tuple(tie)]
    return [gb, sh] + polyline(pts, r=1.3, colour="ink")


def step6():
    """Step 6 (ages 9-12): the bottle and hook on the kitchen scale ('300 g' on its display), an arrow to the same
    bottle hanging on the gauge (string end down, as in picture A; a hand holds the gauge), and a zoom circle on the
    pointer: a hand with a pencil writes '300 g' on the paper scale beside the pointer, on the 1 line."""
    import re as _r
    base = np.array([0.0, 0.0, 200.0])
    R = np.array([[0, -1, 0], [0, 0, 1], [-1, 0, 0]], float)
    W = lambda bx, by=X.G_W / 2 + X.G_WING - 2.0: R @ np.array([bx, by, 0.0]) + base      # gauge body -> world
    m1 = W(REST_X + PTR + B_STRETCH)                  # the 1 line, where the pointer stops with the full bottle
    # --- the zoom circle's content: the paper scale round the pointer, the pencil and the writing hand
    zi, _, _, _ = gauge_items(tuple(base), up=False, slider_dx=B_STRETCH, labels=False,
                              clip=(REST_X + PTR - 12.0, REST_X + PTR + B_STRETCH + 22.0))
    tip = np.array([m1[0] + 2.5, -8.0, m1[2]])
    u = np.array([-0.62, 0.0, 0.78])
    zi += pencil_items(tuple(tip), u, L=60.0, r=3.2)
    hc = tip + 30.0 * u + np.array([0.0, -10.0, 0.0])
    zi += hand_items(tuple(hc), tuple(hc + np.array([-34.0, 0.0, 30.0])), r=7.0)
    zc, zr = (m1[0] - 8.0, m1[2] + 4.0), 36.0      # world centre and radius shown in the circle
    # --- the main picture
    lo = REST_X + PTR - 26.0
    gi, _, sEnd, _ = gauge_items(tuple(base), up=False, slider_dx=B_STRETCH, labels=False, clip=(lo, X.G_LEN))
    hook_cup = (sEnd[0], 0.0, sEnd[2] - 30.0)
    sh, tie = string_hook_at(hook_cup, down=False, plane="yz")
    items = gi + [sh, rod(sEnd, tie)]
    bi, neck = hung_bottle(hook_cup)
    items += bi
    floor = neck[2] - 120.0                           # the hanging bottle's bottom
    gtop = base[2] - lo
    xL, sz = -310.0, floor + 66.0 + 4.0               # the scale stands on the same table line as the hanging bottle
    items += scale_items((xL, 0.0, sz)) + bottle_and_hook((xL, 0.0, sz + 120.0))
    items += hand_items((0.0, -16.0, gtop - 9.0), (70.0, -16.0, gtop + 10.0), r=12.0)          # holds the gauge
    ZR = (gtop + 22.0 - floor) / 2.0 - 30.0           # zoom circle radius (world units of the main picture)
    ZX = 30.0 + ZR                                    # its centre x: just right of the hanging gauge
    ZZ = (gtop + 22.0 + floor) / 2.0
    XL0 = xL - 112.0                                  # left edge of the frame
    items += [dot((XL0, 0, floor - 2.0)), dot((ZX + ZR + 3.0, 0, gtop + 22.0))]
    disp_z = sz - 4.0 - 33.0                          # centre of the scale's display
    render_svg(items, "front", out("step-6.svg"), width_mm=110, margin=1.5,
               arrows=[((xL + 50.0, 0, floor + 150.0), (-48.0, 0, floor + 150.0))],
               callouts=[(xL - 62.0, 0, gtop - 14.0, 6)])
    sv = open(out("step-6.svg")).read()
    vx, vy, vw, vh = viewbox(out("step-6.svg"))
    s = (110.0 - 3.0) / ((ZX + ZR + 3.0) - XL0)       # figure mm per world unit (render_svg's frame)
    fx = lambda x: 1.5 + (x - XL0) * s
    fz = lambda z: 1.5 + ((gtop + 22.0) - z) * s
    pk = STEP_H / vh                                  # printed mm per figure mm (the figure is height-bound)
    font = 4.4 / pk
    # zoom circle: render its content with a known frame, clip it into the circle, leader to the pointer
    fd, tmp = tempfile.mkstemp(suffix=".svg", dir=HERE)
    os.close(fd)
    F0, F1 = (zc[0] - 60.0, zc[1] - 60.0), (zc[0] + 60.0, zc[1] + 60.0)
    render_svg(zi + [dot((F0[0], 0, F0[1])), dot((F1[0], 0, F1[1]))], "front", tmp, width_mm=120, margin=0)
    drop_specks(tmp)
    sub = open(tmp).read()
    os.remove(tmp)
    sub = _r.sub(r'<svg [^>]*>', '', _r.sub(r'<\?xml[^>]*>', '', sub), count=1)
    sub = sub[:sub.rindex("</svg>")]
    cx, cy, rr = fx(ZX), fz(ZZ), ZR * s
    kk = rr / zr                                      # figure mm per sub-render mm (sub: 1 mm = 1 world unit)
    tx_, ty_ = cx - (zc[0] - F0[0]) * kk, cy - (F1[1] - zc[1]) * kk
    wx = lambda x: tx_ + (x - F0[0]) * kk
    wz = lambda z: ty_ + (F1[1] - z) * kk
    px, pz = fx(m1[0] + 6.0), fz(m1[2])               # the pointer on the main picture
    g = (f'<defs><clipPath id="zoom6clip"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}"/></clipPath></defs>'
         f'<path d="M{cx - rr * 0.97:.2f},{cy - rr * 0.2:.2f} L{px:.2f},{pz:.2f}" stroke="#59636e" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>'
         f'<circle cx="{px:.2f}" cy="{pz:.2f}" r="1.0" fill="none" stroke="#59636e" stroke-width="0.35"/>'
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" fill="#ffffff"/>'
         f'<g clip-path="url(#zoom6clip)"><g transform="translate({tx_:.2f},{ty_:.2f}) scale({kk:.4f})">{sub}</g>'
         f'<text x="{wx(tip[0] - 5.0):.2f}" y="{wz(tip[2] - 13.0):.2f}" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
         f'font-size="{font:.2f}" font-weight="800" fill="#7a4fa3" text-anchor="end" stroke="#ffffff" stroke-width="{font * 0.2:.2f}" '
         f'paint-order="stroke">300 g</text></g>'
         f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" fill="none" stroke="#1f2328" stroke-width="0.5"/>'
         f'<text x="{fx(xL):.2f}" y="{fz(disp_z) + font * 0.36:.2f}" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
         f'font-size="{font:.2f}" font-weight="800" fill="#1f2328" text-anchor="middle">300 g</text>')
    sv = sv.rstrip()[:-len("</svg>")] + g + "</svg>"
    open(out("step-6.svg"), "w").write(sv)
    drop_specks(out("step-6.svg"))


if __name__ == "__main__":
    tray(); step1(); step2(); step3(); step4(); step5(); step6()
    setups_split(); predictions_closeup(); why()   # cv5: setups.svg (A+B together) replaced by setup-a.svg and setup-b.svg
    parts_strips(); setup_c()
    import alt_text
    alt_text.apply(HERE)
    print("figures written")
