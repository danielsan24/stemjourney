#!/usr/bin/env python3
"""FL-4 figure library. The printed parts (stand, box) are the CAD renders of cadview.py, placed by the CAD's own
posing numbers (fl_4.box_bottom, SHELF_Z, X_AX, features.json). The bought things (the three syringes, the tube, the
jug) are drawn simply here, in world mm, on the same map: page x = ox + s * c0, page y = oy - s * c1.

Front view: c0 = x (along the rails; the jug at -x, the tower at +x), c1 = z. Side view (from +x): c0 = y (the front of
the stand on the left), c1 = z. The lift syringe's lines face the front.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadview as CV  # noqa: E402

X = CV.X
ROOT = CV.ROOT
CAD = os.path.join(ROOT, "experiments", "FL-4", "cad")
ORC = json.load(open(os.path.join(CAD, "oracle.json")))
FEAT = {(f["part"], f["feature"]): f["xyz"] for f in json.load(open(os.path.join(CAD, "features.json")))}
F = lambda n: os.path.join(HERE, n)

FONT = "Avenir Next, Helvetica, Arial, sans-serif"
INK = "#1f2328"
WATER = "#bcdcf3"
WATER_EDGE = "#4a86bf"
SKIN = "#d9a47a"
SKIN2 = "#a8714d"
PLUM = "#7a4fa3"
CORAL = "#d4553a"
SKY = "#2f6fb0"
SUN = "#e0a100"
MIST = "#59636e"
BARREL = "#f4f7fa"
SEAL = "#3b4148"
ROD = "#dfe3e8"
LAB = 3.95            # 11.2 pt

# ---------------------------------------------------------------- posing (CAD numbers)
THUMB = X.THUMB_H[1]                     # thumb rest top above the wings' underside, plunger right in (nominal)
B10 = X.BORE10[1]
MPM_LIFT = X.mm_per_ml(B10)              # mm of lift barrel per ml
TIP_END = X.SHELF_Z - sum(X.L_BELOW) / 2  # 23: end of the lift syringe's tip (middle barrel length)
LINE0 = TIP_END + X.TIP_TO_LINE0          # 35 = features lift_line_0_nominal
assert abs(LINE0 - FEAT[("stand", "lift_line_0_nominal")][2]) < 0.05


def box_z(ml):
    return X.box_bottom(ml, THUMB, B10)


# bought syringes (not printed; model.py and the oracle give the hand syringes' mm per ml)
SYR = {
    "lift": dict(D=16.9, mpm=MPM_LIFT, n=10, big=5, l0=X.TIP_TO_LINE0, wing=30.0, nozzle=9.0, thumb=22.0),
    "thin": dict(D=12.6, mpm=ORC["model_nominal"]["travel_thin"] / 5, n=6, big=1, l0=11.0, wing=24.0, nozzle=8.0, thumb=17.0),
    "wide": dict(D=22.6, mpm=ORC["model_nominal"]["travel_wide"] / 5, n=20, big=5, l0=13.0, wing=38.0, nozzle=9.0, thumb=26.0),
}
for k, d in SYR.items():
    d["bar"] = d["l0"] + d["n"] * d["mpm"] + 6.0          # tip end to the wings
SYR["lift"]["bar"] = X.SHELF_Z - TIP_END                   # 75: the wings rest on the holder's top


def thumb_dist(kind, ml):
    d = SYR[kind]
    return d["bar"] + THUMB + ml * d["mpm"]


class View:
    def __init__(self, s, ox, oy):
        self.s, self.ox, self.oy = s, ox, oy

    def p(self, c0, c1):
        return self.ox + self.s * c0, self.oy - self.s * c1

    def place(self, name, dx=0.0, dz=0.0, opacity=None):
        return CV.place(name, self.s, self.ox, self.oy, dx, dz, opacity)


# ---------------------------------------------------------------- primitives
def svg(w, h, body, title=None):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" width="{w:.2f}mm" height="{h:.2f}mm">'
            f'{t}{body}</svg>')


def arrow(x0, y0, x1, y1, w=0.7, head=2.6, col=INK, dash=None):
    a = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(a), math.sin(a)
    bx, by = x1 - ux * head, y1 - uy * head
    hw = head * 0.6
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx + ux * head * 0.2:.2f},{by + uy * head * 0.2:.2f}" stroke="{col}" stroke-width="{w:.2f}" '
            f'stroke-linecap="round" fill="none"{da}/><path d="M{x1:.2f},{y1:.2f} L{bx - uy * hw:.2f},{by + ux * hw:.2f} '
            f'L{bx + uy * hw:.2f},{by - ux * hw:.2f} Z" fill="{col}" stroke="{col}" stroke-width="{w * 0.4:.2f}" stroke-linejoin="round"/>')


def label(x, y, t, size=LAB, anchor="start", col=INK, weight=800):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" font-weight="{weight}" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.22:.2f}" paint-order="stroke">{t}</text>')


def qmark(x, y, size=6.0, col=PLUM):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-family="{FONT}" font-size="{size:.2f}" font-weight="900" '
            f'fill="{col}" stroke="#ffffff" stroke-width="{size * 0.12:.2f}" paint-order="stroke">?</text>')


def cloud(cx, cy, w, h, q=True):
    """a '?' cloud that hides what is behind it (the lift's lines before the result page)"""
    rx, ry = w / 2, h / 2
    pts = []
    n = 10
    for i in range(n):
        a = 2 * math.pi * i / n
        pts.append((cx + rx * 0.82 * math.cos(a), cy + ry * 0.78 * math.sin(a)))
    o = "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{min(rx, ry) * 0.42:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>' for x, y in pts)
    o += "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{min(rx, ry) * 0.42 - 0.25:.2f}" fill="#ffffff"/>' for x, y in pts)
    o += f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx * 0.82:.2f}" ry="{ry * 0.78:.2f}" fill="#ffffff"/>'
    if q:
        o += qmark(cx, cy + min(w, h) * 0.3, size=min(w, h) * 0.85)
    return o


def zoom(cx, cy, r, inner, tx, ty, ink=INK):
    """a round close-up at (cx, cy) with a dashed line to its target (tx, ty); inner is clipped by the circle"""
    cid = f"zc{int(cx * 10)}{int(cy * 10)}{int(r * 10)}{abs(hash(inner)) % 9999}"
    ang = math.atan2(ty - cy, tx - cx)
    ex, ey = cx + r * math.cos(ang), cy + r * math.sin(ang)
    return (f'<path d="M{ex:.2f},{ey:.2f} L{tx:.2f},{ty:.2f}" stroke="{ink}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>'
            f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="1.2" fill="none" stroke="{ink}" stroke-width="0.4"/>'
            f'<clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{ink}" stroke-width="0.6"/>')


def hand(x, y, k=1.0, side=1, ang=0.0, skin=SKIN, palm=False):
    """the hand helper, cut at the wrist: fingers wrapped round a thing whose edge is at (x, y); side +1: the wrist goes
    off to the right; palm=True: a flat palm pushing at (x, y) (the wrist below-right)"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({side * k:.3f},{k:.3f})">']
    if palm:
        o.append(f'<path d="M-4.6,0.4 q0,-1.6 1.6,-1.6 h6.2 q1.6,0 1.6,1.6 v3.4 h-9.4 Z" fill="{skin}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>'
                 f'<path d="M-3.4,3.8 h7.4 l0.6,7 h-8.6 Z" fill="{skin}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>'
                 + "".join(f'<path d="M{-2.6 + 2.0 * j:.2f},-1.0 v2.2" stroke="{INK}" stroke-width="0.22"/>' for j in range(4)))
    else:
        o.append(f'<path d="M3.0,-2.8 h7.5 l0.8,5.8 h-8.3 Z" fill="{skin}" stroke="{INK}" stroke-width="0.32" stroke-linejoin="round"/>')
        o.append(f'<rect x="-1.2" y="-4.0" width="5.8" height="7.8" rx="2.3" fill="{skin}" stroke="{INK}" stroke-width="0.32"/>')
        for j in range(4):
            fy = -3.5 + j * 1.8
            ln = 6.4 - (0.7 if j in (0, 3) else 0.0)
            o.append(f'<rect x="{2.2 - ln:.2f}" y="{fy:.2f}" width="{ln:.2f}" height="1.65" rx="0.82" fill="{skin}" stroke="{INK}" stroke-width="0.28"/>')
        o.append(f'<path d="M0.6,-4.0 q-2.6,-0.3 -3.6,-1.9 q-0.3,-0.9 0.6,-1.0 q1.5,0.4 3.6,1.2 Z" fill="{skin}" stroke="{INK}" '
                 f'stroke-width="0.28" stroke-linejoin="round"/>')
    o.append("</g>")
    return "".join(o)


def eye(x, y, k=1.0):
    """an eye (not a character): the reader's eye level with a mark"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({k:.3f})"><path d="M-4,0 Q0,-3.2 4,0 Q0,3.2 -4,0 Z" fill="#ffffff" '
            f'stroke="{INK}" stroke-width="0.45"/><circle cx="0.9" cy="0" r="1.45" fill="{SKY}" stroke="{INK}" stroke-width="0.3"/>'
            f'<circle cx="1.1" cy="0" r="0.6" fill="{INK}"/></g>')


def drops(pts, s=1.0):
    return "".join(f'<path d="M{x:.2f},{y - 1.2 * s:.2f} q{0.9 * s:.2f},{1.3 * s:.2f} {0.9 * s:.2f},{1.9 * s:.2f} a{0.9 * s:.2f},{0.9 * s:.2f} 0 0 1 '
                   f'{-1.8 * s:.2f},0 q0,{-0.6 * s:.2f} {0.9 * s:.2f},{-1.9 * s:.2f} Z" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="0.25"/>'
                   for x, y in pts)


def bubbles(pts):
    return "".join(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{WATER_EDGE}" stroke-width="0.3"/>' for x, y, r in pts)


# ---------------------------------------------------------------- the bought syringes
def syringe(kind, x, y, s, ml=0.0, ang=0.0, water=False, lines=True, nums=(), sw=0.35, seal_mark=False, mirror=False, wing=None, full=False):
    """a needle-free syringe; (x, y) = page point of the END of its tip; ang = where the tip points (deg, 0 = up,
    180 = down, 90 = right); ml = where the seal's edge nearest the tip is (the line it is on); water: water between
    the tip and the seal. nums: lines to number (11 pt, only in close-ups). Returns svg."""
    d = dict(SYR[kind])
    if wing is not None:
        d["wing"] = wing
    r, mpm, l0, bar = d["D"] / 2, d["mpm"], d["l0"], d["bar"]
    w = sw / s
    mx = -1 if mirror else 1
    o = [f'<g transform="translate({x:.3f},{y:.3f}) rotate({ang:.2f}) scale({s * mx:.5f},{s:.5f})">']
    # local: tip end at (0, 0), the barrel goes along -y? we draw with the tip at the top: barrel along +y (down)
    o.append(f'<path d="M-1.9,0 h3.8 v{d["nozzle"]:.2f} h-3.8 Z" fill="{WATER if water else BARREL}" stroke="{INK}" stroke-width="{w:.3f}"/>')
    o.append(f'<path d="M-1.9,{d["nozzle"]:.2f} L{-r:.2f},{l0 - 0.5:.2f} V{bar:.2f} H{r:.2f} V{l0 - 0.5:.2f} L1.9,{d["nozzle"]:.2f} Z" '
             f'fill="{BARREL}" stroke="{INK}" stroke-width="{w * 1.2:.3f}" stroke-linejoin="round"/>')
    ys = l0 + ml * mpm
    if full:
        ys_w = ys
    if water and ys > l0 - 0.4:
        o.append(f'<path d="M-1.6,{d["nozzle"]:.2f} L{-r + 0.8:.2f},{l0 - 0.3:.2f} V{ys:.2f} H{r - 0.8:.2f} V{l0 - 0.3:.2f} L1.6,{d["nozzle"]:.2f} Z" fill="{WATER}"/>')
    if lines:
        for k in range(0, d["n"] + 1):
            yy = l0 + k * mpm
            big = (k % d["big"] == 0)
            ln = r * (0.85 if big else 0.5)
            o.append(f'<path d="M{-r + 0.3:.2f},{yy:.2f} h{ln:.2f}" stroke="{INK}" stroke-width="{w * (0.9 if big else 0.6):.3f}"/>')
    # seal, rod, thumb rest, wings
    st = 5.0
    o.append(f'<rect x="{-r + 0.5:.2f}" y="{ys:.2f}" width="{2 * r - 1:.2f}" height="{st:.2f}" rx="0.6" fill="{SEAL}" stroke="{INK}" stroke-width="{w:.3f}"/>')
    if seal_mark:
        o.append(f'<path d="M{-r - 3:.2f},{ys:.2f} H{-r + 0.5:.2f}" stroke="{CORAL}" stroke-width="{0.5 / s:.3f}"/>')
    td = thumb_dist(kind, ml)
    rw = r * 0.62
    o.append(f'<rect x="{-rw:.2f}" y="{ys + st:.2f}" width="{2 * rw:.2f}" height="{td - ys - st - 2.4:.2f}" fill="{ROD}" stroke="{INK}" stroke-width="{w:.3f}"/>')
    o.append(f'<rect x="{-d["thumb"] / 2:.2f}" y="{td - 2.4:.2f}" width="{d["thumb"]:.2f}" height="2.4" rx="1" fill="{ROD}" stroke="{INK}" stroke-width="{w:.3f}"/>')
    o.append(f'<rect x="{-d["wing"] / 2:.2f}" y="{bar:.2f}" width="{d["wing"]:.2f}" height="2.6" rx="1.2" fill="{BARREL}" stroke="{INK}" stroke-width="{w * 1.2:.3f}"/>')
    for k in nums:   # numbers beside the barrel (outside it), upright, 11.2 pt
        yy = l0 + k * mpm
        nx = -r - 3.2 / s
        o.append(f'<text x="{nx:.2f}" y="{yy:.2f}" text-anchor="middle" dominant-baseline="central" font-family="{FONT}" font-size="{LAB / s:.3f}" '
                 f'font-weight="800" fill="{INK}" transform="rotate({-ang:.2f} {nx:.2f} {yy:.2f})" '
                 f'stroke="#ffffff" stroke-width="{LAB * 0.2 / s:.3f}" paint-order="stroke">{k}</text>')
        o.append(f'<path d="M{-r - 1.2 / s:.2f},{yy:.2f} H{-r:.2f}" stroke="{INK}" stroke-width="{w:.3f}"/>')
    o.append("</g>")
    return "".join(o)


def syr_point(kind, x, y, s, ang, dist):
    """page point `dist` world mm from the tip end along the syringe's axis (towards the plunger)"""
    a = math.radians(ang)
    return x - math.sin(a) * dist * s, y + math.cos(a) * dist * s


def line_dist(kind, ml):
    d = SYR[kind]
    return d["l0"] + ml * d["mpm"]


def tube(pts, s, water=True, od=5.5):
    """the soft clear tube along page points (smooth through them)"""
    if len(pts) < 2:
        return ""
    d = f"M{pts[0][0]:.2f},{pts[0][1]:.2f}"
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        d += f" Q{pts[i][0]:.2f},{pts[i][1]:.2f} {mx:.2f},{my:.2f}"
    d += f" L{pts[-1][0]:.2f},{pts[-1][1]:.2f}"
    w = max(0.9, od * s)
    inner = WATER if water else "#ffffff"
    o = (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w:.2f}" stroke-linecap="butt" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke="{inner}" stroke-width="{w - 0.5:.2f}" stroke-linecap="butt" stroke-linejoin="round"/>')
    if water:   # a wave hatch so a full tube reads in grey
        o += f'<path d="{d}" fill="none" stroke="{WATER_EDGE}" stroke-width="{max(0.25, w * 0.18):.2f}" stroke-dasharray="{w * 0.5:.2f} {w * 0.6:.2f}"/>'
    return o


# ---------------------------------------------------------------- the jug (plastic, 1 litre, 500 ml line)
J_FOOT, J_TOP, J_H, J_500 = 100.0, 112.0, 122.0, 62.0
J_X = FEAT[("stand", "jug_place_centre")][0]
J_Z = FEAT[("stand", "jug_place_centre")][2]


def jug(V, cx=J_X, z0=J_Z, water=True, front="", side=False):
    """the jug standing on the rails (foot at z0); `front` = things in the water (drawn in it); side: seen from +x"""
    P = V.p
    a, b = J_FOOT / 2, J_TOP / 2
    o = [f'<path d="M{P(cx - a, z0)[0]:.2f},{P(cx - a, z0)[1]:.2f} L{P(cx + a, z0)[0]:.2f},{P(cx + a, z0)[1]:.2f} '
         f'L{P(cx + b, z0 + J_H)[0]:.2f},{P(cx + b, z0 + J_H)[1]:.2f} L{P(cx - b, z0 + J_H)[0]:.2f},{P(cx - b, z0 + J_H)[1]:.2f} Z" fill="#f7fbfe"/>']
    if water:
        wz = z0 + J_500
        t = J_500 / J_H
        wa = a + (b - a) * t
        o.append(f'<path d="M{P(cx - a + 1, z0 + 1)[0]:.2f},{P(cx - a + 1, z0 + 1)[1]:.2f} L{P(cx + a - 1, z0 + 1)[0]:.2f},{P(cx + a - 1, z0 + 1)[1]:.2f} '
                 f'L{P(cx + wa - 1, wz)[0]:.2f},{P(cx + wa - 1, wz)[1]:.2f} L{P(cx - wa + 1, wz)[0]:.2f},{P(cx - wa + 1, wz)[1]:.2f} Z" fill="{WATER}"/>'
                 f'<path d="M{P(cx - wa + 1, wz)[0]:.2f},{P(cx - wa + 1, wz)[1]:.2f} L{P(cx + wa - 1, wz)[0]:.2f},{P(cx + wa - 1, wz)[1]:.2f}" '
                 f'stroke="{WATER_EDGE}" stroke-width="{max(0.3, V.s * 2.2):.2f}"/>')
    o.append(front)
    sw = max(0.4, V.s * 2.6)
    o.append(f'<path d="M{P(cx - b, z0 + J_H)[0]:.2f},{P(cx - b, z0 + J_H)[1]:.2f} L{P(cx - a, z0)[0]:.2f},{P(cx - a, z0)[1]:.2f} '
             f'L{P(cx + a, z0)[0]:.2f},{P(cx + a, z0)[1]:.2f} L{P(cx + b, z0 + J_H)[0]:.2f},{P(cx + b, z0 + J_H)[1]:.2f}" fill="none" '
             f'stroke="{INK}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
    # spout on the side away from the tower, 500 ml mark, rim
    sx = cx - b if not side else cx + b
    o.append(f'<path d="M{P(cx - b, z0 + J_H)[0]:.2f},{P(cx - b, z0 + J_H)[1]:.2f} l{-V.s * 7:.2f},{-V.s * 4:.2f}" stroke="{INK}" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    for zz in (J_500 * 0.5, J_500, J_500 * 1.5):
        t = zz / J_H
        xr = cx + a + (b - a) * t
        L = 14 if zz == J_500 else 8
        o.append(f'<path d="M{P(xr - L, z0 + zz)[0]:.2f},{P(xr - L, z0 + zz)[1]:.2f} H{P(xr - 1, z0 + zz)[0]:.2f}" stroke="{INK}" stroke-width="{sw * 0.7:.2f}"/>')
    return "".join(o)


def jug_water_z():
    return J_Z + J_500


# ---------------------------------------------------------------- the rig, front view
def lift(V, ml=0.0, water=True, nums=(), seal_mark=False):
    """the lift syringe in the holder, tip down, lines to the front; its seal's tip-side edge on line `ml`"""
    x, y = V.p(X.X_AX, TIP_END)
    return syringe("lift", x, y, V.s, ml=ml, ang=180, water=water and ml > 0, nums=nums, sw=max(0.18, 0.35 * min(1, V.s / 0.25)), seal_mark=seal_mark)


def box_front(V, ml=0.0):
    return V.place("box-front", dx=X.X_AX, dz=box_z(ml))


def clip_xy(V):
    c = FEAT[("stand", "tube_clip")]
    return V.p(c[0], c[2])


def rig(V, ml=0.0, box=True, lift_in=True, tube_to=None, tube_water=True, jug_front="", lift_water=None, under="", over="",
        box_ml=None):
    """the whole water lift, front view: jug on the rails, stand, lift syringe in the holder (seal on line ml), box on
    its plunger; the tube from the lift's tip down into the clip, then on through page points tube_to (a list)."""
    o = [jug(V, front=jug_front), V.place("stand-front-back"), under]
    if lift_in:
        o.append(lift(V, ml, water=tube_water if lift_water is None else lift_water))
    if box:
        o.append(box_front(V, ml if box_ml is None else box_ml))
    tip = V.p(X.X_AX, TIP_END)
    cx, cy = clip_xy(V)
    if lift_in:
        o.append(tube([tip, (tip[0], (tip[1] + cy) / 2), (cx, cy)], V.s, water=tube_water))
    o.append(V.place("stand-front-front"))
    if lift_in and tube_to:
        o.append(tube([(cx, cy), (cx - 3 * V.s, cy + 2.0 * V.s)] + list(tube_to), V.s, water=tube_water))
    o.append(over)
    return "".join(o)


def lift_line_xy(V, ml):
    return V.p(X.X_AX, LINE0 + ml * MPM_LIFT)


def local_to_page(x, y, s, ang, lx, ly):
    a = math.radians(ang)
    return x + s * (lx * math.cos(a) - ly * math.sin(a)), y + s * (lx * math.sin(a) + ly * math.cos(a))


def rod_arrow(kind, x, y, s, ang, ml, pull, side=1, w=0.75, head=2.4):
    """an arrow beside the plunger rod, between the wings and the thumb rest: pull (towards the thumb rest) or push;
    returns (svg, tip point, thumb rest point)"""
    d = SYR[kind]
    r = d["D"] / 2
    t0 = d["bar"] + 3
    t1 = thumb_dist(kind, ml) - 1
    if t1 - t0 < 9:
        t0 = t1 - 9
    off = side * (r + 1.6 / s)
    p0 = local_to_page(x, y, s, ang, off, t0)
    p1 = local_to_page(x, y, s, ang, off, t1)
    th = local_to_page(x, y, s, ang, 0, thumb_dist(kind, ml))
    if pull:
        return arrow(*p0, *p1, w, head), p1, th
    return arrow(*p1, *p0, w, head), p0, th
