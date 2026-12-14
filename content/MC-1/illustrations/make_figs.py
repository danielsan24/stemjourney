#!/usr/bin/env python3
"""MC-1 step figures from the real CAD parts (mc_1.py). Gear rotations come from mc_1.ROT, the same
phases the board's start triangles are cut from, so every picture shows the arrows on their marks."""
import math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "experiments", "MC-1", "cad"))
import mc_1 as X  # noqa
import figure  # noqa
from figure import Item, render_svg  # noqa
_cam = figure.camera
figure.camera = lambda v: (figure._rx(-48) @ figure._rz(-28)) if v == "iso-high" else _cam(v)   # 42 deg above the table
from build123d import Box, Align, Pos  # noqa

TOP = X.FOOT_H + X.BOARD_T
GZ = TOP + X.GEAR_WASHER / 2          # gear bottom face in the pictures


def M(fn): return lambda V: np.array([fn(*v) for v in V])


def at(h, rot=0.0, z=GZ):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return M(lambda x, y, zz: (h[0] + x * c - y * s, h[1] + x * s + y * c, z + zz))


def pin_on(h, z=GZ):
    """pin modelled lying along +x (head at x = 0) with its D-flat down; stand it up, head on top of the gear"""
    return M(lambda x, y, zz: (h[0] - y, h[1] + (zz - X.PIN_FLAT), z + X.GEAR_T + X.PIN_HEAD_T - x))   # a true rotation (no mirror): the size letter reads


P = {"board": X.board(), "g15": X.gear(15), "g30": X.gear(30, 20), "g45": X.gear(45, 30), "pin": X.pin("M"), "crank": X.crank()}
# a SEATED pin shows only its 3 mm head above the gear: the shank is inside the gear and the board, so it is
# clipped off (true occlusion, judge Q r2) instead of being drawn on top of the gear with a draw-order bias
P["pin_head"] = P["pin"] & Box(X.PIN_HEAD_T, 40, 40, align=(Align.MIN, Align.CENTER, Align.CENTER))
out = lambda n: os.path.join(HERE, n)
R = X.ROT
FLAG_W, FLAG_H, FLAG_IN = 7.0, 30.0, 4.0    # the real thin paper flag, 7 mm x 3 cm (judge K r4: fits the 8 mm slot); its end goes FLAG_IN mm in
FLAG = Box(0.4, FLAG_W, FLAG_H, align=(Align.CENTER, Align.CENTER, Align.MIN))   # paper flag (visual only)
board_i = Item(P["board"], None, "sky")
# board-label font sizes (figure mm), so they print >= 11 pt at the size the booklet shows each figure
# (step grid: 46 mm tall; side grid: 62 mm tall); checked on the rendered PDF
LAB_STEP, LAB_STEP3, LAB_TRAIN = 8.2, 9.8, 10.6   # LAB_TRAIN: train/row2 print about 52 x 44 mm (pr2f)


def gear_i(key, z=GZ, colour=None):
    h, zt, _ = X.HOLES[key]
    nm = {45: "g45", 30: "g30", 15: "g15"}[zt]
    col = colour or {45: "sun", 30: "leaf", 15: "coral"}[zt]
    return Item(P[nm], at(h, R[key], z), col, bias=200)


def pin_i(key, z=GZ, h=None):
    """seated pin: only the head, which sits on the gear's top face (nothing of the shank is visible)"""
    return Item(P["pin_head"], pin_on(h or X.HOLES[key][0], z), "plum", bias=300)


def flag_i(key, z=GZ):
    h = X.HOLES[key][0]
    c, s_ = math.cos(math.radians(R[key])), math.sin(math.radians(R[key]))
    x0 = -15.0 * 0.62
    return Item(FLAG, M(lambda x, y, zz: (h[0] + (x + x0) * c - y * s_, h[1] + (x + x0) * s_ + y * c, z + X.GEAR_T - FLAG_IN + zz)), "paper", bias=400)


def crank_i(key, r, z=GZ):
    h = X.HOLES[key][0]
    c, s_ = math.cos(math.radians(R[key])), math.sin(math.radians(R[key]))
    px, py = r * s_, -r * c          # local (0, -r) rotated
    return Item(P["crank"], M(lambda x, y, zz: (h[0] + px + x, h[1] + py - y, z + X.GEAR_T + X.CRANK_BODY_L - zz)), "plum", bias=400)   # turned over (no mirror)


# ---- board hole labels (judges D/Q r7, root cause): the REAL debossed text from the CAD (mc_1.label_pos, the
# same stroke font and cap height the board is cut with, unrotated as in mc_1.board()), drawn as part of the board,
# so every board picture shows each label exactly where it is on the printed board. A gear drawn over it hides it, as
# on the real board. Never moved. Where a step needs the hole name in print size, a separate boxed TAG sits outside
# the board with a leader to the real label (tags(), below): it is a callout, not a label.
from cadlib import stroke_text  # noqa: E402
from build123d import extrude  # noqa: E402
_DEB = {k: extrude(stroke_text(X.HOLES[k][2], height=X.LABEL_H), amount=0.2) for k in X.HOLES}


def deboss_i(k):
    lx, ly = X.label_pos(k)
    return Item(_DEB[k], M(lambda x, y, z: (lx + x, ly + y, TOP - 0.1 + z)), DEB_COL, bias=150)


DEB_COL = "#0a0b0c"     # sentinel fill: strip_deb() turns it into ink and drops the item's silhouette outline, so the
                        # letters keep the CAD stroke width (0.14 x cap height) instead of being thickened by the outline


def strip_deb(path):
    t = open(path).read()
    pat = re.compile(r'(<path d="[^"]*" fill=")#0[0-9a-c]0[0-9a-c]0[0-9a-c](" stroke=")#0[0-9a-c]0[0-9a-c]0[0-9a-c]("[^>]*/>)'
                     r'(<path d="[^"]*" fill="none" stroke="#1f2328" stroke-width="0.7"[^>]*/>)?')
    t = pat.sub(lambda m: m.group(1) + "#1f2328" + m.group(2) + "#1f2328" + m.group(3), t)
    open(path, "w").write(t)


BOARD = [board_i] + [deboss_i(k) for k in X.HOLES]
TAG_SIDE = {"A": "top", "D": "top", "B": "right", "C": "right"}


def tag_probes(keys):
    pr = {"o": (0.0, 0.0, TOP), "ox": (10.0, 0.0, TOP)}
    for k in keys:
        lx, ly = X.label_pos(k)
        pr["c" + k] = (lx, ly, TOP)
        pr["e" + k] = (lx, X.BOARD_D / 2, TOP) if TAG_SIDE[k] == "top" else (X.BOARD_W / 2, ly, TOP)
    return pr


def grow(name, l=0.0, t=0.0, r=0.0, b=0.0):
    """enlarge the figure's canvas (contents shifted by l, t); returns the new (W, H)"""
    p = out(name); s_ = open(p).read(); _, _, W, H = vb_of(s_)
    i0 = s_.index(">", s_.index("<svg")) + 1; i1 = s_.rindex("</svg>")
    s_ = s_[:i0] + f'<g transform="translate({l:.2f},{t:.2f})">' + s_[i0:i1] + "</g>" + s_[i1:]
    s_ = set_vb(s_, W + l + r, H + t + b)
    open(p, "w").write(s_)
    return W + l + r, H + t + b


def tags(name, keys, pos, fit_h, fit_w, extra=None):
    """boxed print-size tags for the holes in use, outside the board edge (top or right), each with a leader to the
    real debossed label. fit_h, fit_w: the printed box the figure is fitted into (mm), so the tag text prints at
    LAB_MM (>= 11 pt). extra(W, H, s): optional extra width units (e.g. none). Returns the final (W, H, s)."""
    _, _, W0, H0 = vb_of(open(out(name)).read())
    k = (pos["ox"][0] - pos["o"][0]) / 10.0
    dims = {}
    f = LAB_MM / min(fit_h / H0, fit_w / W0)
    for _ in range(8):
        tw = {kk: 0.64 * f * len(X.HOLES[kk][2]) + 0.8 * f for kk in keys}; th = 1.4 * f; gap = 0.45 * f
        top = max([0.0] + [-(pos["e" + kk][1] - gap - th) + 0.6 for kk in keys if TAG_SIDE[kk] == "top"])
        right = max([0.0] + [pos["e" + kk][0] + gap + tw[kk] + 0.6 - W0 for kk in keys if TAG_SIDE[kk] == "right"])
        W, H = W0 + right, H0 + top
        s = min(fit_h / H, fit_w / W)
        f = LAB_MM / s
    W, H = grow(name, 0.0, top, right, 0.0)
    o = []
    for kk in keys:
        cx, cy = pos["c" + kk][0], pos["c" + kk][1] + top
        ex, ey = pos["e" + kk][0], pos["e" + kk][1] + top
        _, _, lw, lh = X.label_box(kk)
        if TAG_SIDE[kk] == "top":
            bx, by = cx, ey - gap - th / 2
            p0, p1 = (bx, by + th / 2), (cx, cy - (lh / 2 + 1.0) * k)
        else:
            bx, by = ex + gap + tw[kk] / 2, cy
            p0, p1 = (bx - tw[kk] / 2, by), (cx + (lw / 2 + 1.0) * k, cy)
        o.append(f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>'
                 f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="{INK}" stroke-width="0.8" stroke-linecap="round"/>'
                 f'<circle cx="{p1[0]:.2f}" cy="{p1[1]:.2f}" r="0.9" fill="{INK}" stroke="#ffffff" stroke-width="0.4"/>')
        o.append(f'<rect x="{bx - tw[kk] / 2:.2f}" y="{by - th / 2:.2f}" width="{tw[kk]:.2f}" height="{th:.2f}" rx="{0.25 * f:.2f}" '
                 f'fill="#ffffff" stroke="{INK}" stroke-width="{0.09 * f:.2f}"/>' + text(bx, by, X.HOLES[kk][2], f, weight=800, halo=False))
    append_svg(name, "".join(o))
    return W, H, s


def polish(path, size=5.2):
    """labels: centred, larger, with a white halo so they read on the blue board and in greyscale.
    Board labels: active ones in a white rounded box with an ink outline, inactive ones ('~' prefix) in grey."""
    s = open(path).read()
    pat = re.compile(r'<text x="([-\d.]+)" y="([-\d.]+)" font-family="([^"]+)" font-size="4.2" font-weight="700" fill="#1f2328">([^<]*)</text>')

    def sub(m):
        x, y, fam, t = float(m.group(1)), float(m.group(2)), m.group(3), m.group(4)
        inactive = t.startswith("~")
        t = t.lstrip("~")
        out = ""
        if not inactive and re.fullmatch(r"T?\d+", t):
            w, h = 0.66 * size * len(t) + 0.5 * size, 1.25 * size
            out = (f'<rect x="{x - w / 2:.2f}" y="{y - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{0.25 * size:.2f}" '
                   f'fill="#ffffff" stroke="#1f2328" stroke-width="{0.09 * size:.2f}"/>')
        fill, wt = ("#1f2328", "500") if inactive else ("#1f2328", "800")
        return out + (f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{size}" font-weight="{wt}" fill="{fill}" '
                      'text-anchor="middle" dominant-baseline="central" stroke="#ffffff" stroke-width="1.4" paint-order="stroke">'
                      f'{t}</text>')
    s = pat.sub(sub, s)
    open(path, "w").write(s)
    strip_deb(path)


def render(items, view, name, labels=(), size=5.2, **kw):
    p = render_svg(items, view, out(name), labels=labels, **kw)
    polish(p, size)


# ---- parts tray: every printed part at its real count (board, 3 gears, 3 pins, knob)
def tray():
    items, x = [], 0.0
    for nm, colr in (("board", "sky"), ("g45", "sun"), ("g30", "leaf"), ("g15", "coral"), ("pin", "plum"), ("pin", "plum"), ("pin", "plum"), ("crank", "plum")):
        bb = P[nm].bounding_box(); dx = x - bb.min.X
        items.append(Item(P[nm], M(lambda a, b, c, dx=dx, by=bb.min.Y: (a + dx, b - by, c)), colr))
        x += bb.size.X + 12
    return items



# ---- helpers kept from the round-4 figures
def flag_at(h, rot, z=GZ):
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    x0 = -15.0 * 0.62
    return Item(FLAG, M(lambda x, y, zz: (h[0] + (x + x0) * c - y * s_, h[1] + (x + x0) * s_ + y * c, z + X.GEAR_T - FLAG_IN + zz)), "paper", bias=400)
def aim_step3(path, a0, a1, tri_tip):
    """step 3 at A4 size: a bolder move arrow, and a dashed aim line from hole 15 to the tip of triangle 15, so the
    chain gear arrow -> hole -> triangle 15 reads at a glance. The world -> figure mapping is recovered from the
    move arrow that render_svg drew (top view: figure x = x * s + c, figure y = -y * s + c)."""
    s_ = open(path).read()
    m = re.search(r'(<use href="[^"]*#arrow" x="0" y=")([-\d.]+)(" width=")([\d.]+)(" height=")([\d.]+)("[^>]*translate\()([-\d.]+),([-\d.]+)', s_)
    ln, x0, y0 = float(m.group(4)), float(m.group(8)), float(m.group(9))
    sc = ln / math.hypot(a1[0] - a0[0], a1[1] - a0[1])
    f = lambda q: (x0 + (q[0] - a0[0]) * sc, y0 - (q[1] - a0[1]) * sc)
    # replace the thin symbol arrow (a <use> scales its symbol uniformly, by its length) with a bold drawn one
    q0, q1 = f(a0), f(a1)
    dx, dy = q1[0] - q0[0], q1[1] - q0[1]; L = math.hypot(dx, dy); ux_, uy_ = dx / L, dy / L
    hl, hw = 4.2, 2.6
    b = (q1[0] - ux_ * hl, q1[1] - uy_ * hl)
    bold = (f'<line x1="{q0[0]:.2f}" y1="{q0[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="#1f2328" stroke-width="1.5" stroke-linecap="round"/>'
            f'<path d="M{q1[0]:.2f},{q1[1]:.2f} L{b[0] - uy_ * hw:.2f},{b[1] + ux_ * hw:.2f} L{b[0] + uy_ * hw:.2f},{b[1] - ux_ * hw:.2f} Z" '
            'fill="#1f2328" stroke="#1f2328" stroke-width="0.4" stroke-linejoin="round"/>')
    e = s_.index('>', m.start()) + 1
    s_ = s_[:m.start()] + bold + s_[e:]
    p0 = f((X.D[0] + 5.5 * u[0], X.D[1] + 5.5 * u[1])); p1 = f(tri_tip)
    line = (f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="#1f2328" stroke-width="1.6" stroke-linecap="round"/>'
            f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="#ffffff" stroke-width="0.8" stroke-dasharray="1.6 1.2"/>')
    i = s_.index(bold)                  # under the move arrow, callout and labels, over the parts
    s_ = s_[:i] + line + s_[i:]
    open(path, "w").write(s_)


INSET_ROT = 165.0          # gear turn so the flag's taped face looks at the iso camera
def inset_items():
    g = Item(P["g15"], at((0, 0), INSET_ROT, 0), "coral")
    ph = Item(P["pin_head"], pin_on((0, 0), 0), "plum", bias=300)
    c, s_ = math.cos(math.radians(INSET_ROT)), math.sin(math.radians(INSET_ROT))
    x0 = -15.0 * 0.62       # the slot centre (mc_1.gear: -rp * 0.62)
    loc = lambda dx: M(lambda x, y, zz: ((x + x0 + dx) * c - y * s_, (x + x0 + dx) * s_ + y * c, zz))
    flag = Item(Box(0.4, FLAG_W, FLAG_H, align=(Align.CENTER, Align.CENTER, Align.MIN)),
                M(lambda x, y, zz: ((x + x0) * c - y * s_, (x + x0) * s_ + y * c, X.GEAR_T - FLAG_IN + zz)), "paper", bias=400)
    # judge D r10 (fx2-10): the tape sits on the camera side of the flag, across the flag's foot (12 mm wide over the
    # 7 mm flag), and folds flat onto the gear's top face towards the teeth, so 'tape on top' has a visible referent
    tape_up = Item(Box(0.3, 12.0, 6.0, align=(Align.MAX, Align.CENTER, Align.MIN)),
                   M(lambda x, y, zz: ((x + x0 - 0.2) * c - y * s_, (x + x0 - 0.2) * s_ + y * c, X.GEAR_T + zz)), "pale", bias=450)
    tape_flat = Item(Box(3.0, 12.0, 0.3, align=(Align.MAX, Align.CENTER, Align.MIN)),
                     M(lambda x, y, zz: ((x + x0 - 0.2) * c - y * s_, (x + x0 - 0.2) * s_ + y * c, X.GEAR_T + zz)), "pale", bias=440)
    return [g, ph, flag, tape_up, tape_flat], (x0 * c, x0 * s_)




# =====================================================================================================================
# pre-review pr2f (full panel): six one-change Build steps, each with a 'parts for this step' column (×N, names);
# one arrow style everywhere (bold ink push arrows, bold ink turning arcs); a Try it picture; a row-2 picture;
# turning arrows that look the way the gears turn (A same / B opposite); labels never over the artwork.
# =====================================================================================================================
INK = "#1f2328"
FONT = 'font-family="Avenir Next, Helvetica, Arial, sans-serif"'
ASSET = "../../../design/style/assets.svg"
TMP = os.path.join(ROOT, "scratch", "MC-1", "fig_tmp")      # same depth below ROOT as this folder: asset hrefs stay valid
os.makedirs(TMP, exist_ok=True)
tmp = lambda n: os.path.join(TMP, n)
STEP_H_MM, COL_MM, GRID_W_MM = 46.0, 23.0, 88.0                  # .step-grid figure max-height; parts column; grid column
LAB_MM = 4.1                                                     # printed label size: 4.1 mm = 11.6 pt (>= 11 pt)


def vb_of(t):
    return [float(v) for v in re.search(r'viewBox="([-\d. ]+)"', t).group(1).split()]


def set_vb(t, w, h):
    t = re.sub(r'viewBox="[-\d. ]+"', f'viewBox="0 0 {w:.1f} {h:.1f}"', t, count=1)
    t = re.sub(r'width="[\d.]+mm"', f'width="{w:.1f}mm"', t, count=1)
    return re.sub(r'height="[\d.]+mm"', f'height="{h:.1f}mm"', t, count=1)


def text(x, y, s, size, anchor="middle", weight=700, halo=True):
    h = ' stroke="#ffffff" stroke-width="{:.2f}" stroke-linejoin="round" paint-order="stroke"'.format(size * 0.28) if halo else ""
    return (f'<text x="{x:.2f}" y="{y:.2f}" {FONT} font-size="{size:.2f}" font-weight="{weight}" fill="{INK}"{h} '
            f'text-anchor="{anchor}" dominant-baseline="central">{s}</text>')


def bold_arrow(p0, p1, w=1.5, head=5.0, hl=4.6):
    """THE straight arrow of this booklet: filled ink, fixed line width, white edge (push / move arrows)"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    q = lambda u, v: (p0[0] + u * ux + v * nx, p0[1] + u * uy + v * ny)
    pts = [q(0, -w / 2), q(L - hl, -w / 2), q(L - hl, -head / 2), q(L, 0), q(L - hl, head / 2), q(L - hl, w / 2), q(0, w / 2)]
    return ('<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f' Z" fill="{INK}" stroke="#ffffff" '
            'stroke-width="0.5" stroke-linejoin="round" paint-order="stroke"/>')


def boldify(path, w=1.5, head=5.0, hl=4.6):
    """replace every thin asset arrow (<use #arrow>) that render_svg drew with the bold arrow above"""
    t = open(path).read()
    pat = re.compile(r'<use href="[^"]*#arrow" x="0" y="[-\d.]+" width="([\d.]+)" height="[\d.]+" preserveAspectRatio="none" '
                     r'transform="translate\(([-\d.]+),([-\d.]+)\) rotate\(([-\d.]+)\)"/>')

    def sub(m):
        ln, x0, y0, a = float(m.group(1)), float(m.group(2)), float(m.group(3)), math.radians(float(m.group(4)))
        return bold_arrow((x0, y0), (x0 + ln * math.cos(a), y0 + ln * math.sin(a)), w, head, hl)
    open(path, "w").write(pat.sub(sub, t))


def turn_arc(cx, cy, r, ccw, gap_deg, w=1.3, head=4.2, end=312):
    """THE turning arrow of this booklet: a bold ink arc of 300 degrees round (cx, cy), radius r (figure units),
    anticlockwise on the page if ccw; the open gap faces gap_deg (page angle, y up), e.g. where two gears meet"""
    s = 1 if ccw else -1
    a0, a1 = gap_deg + s * 32, gap_deg + s * end
    pts = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 60)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * i / 60)))
           for i in range(61)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    e = math.radians(a1); tx_, ty_ = -s * math.sin(e), -s * math.cos(e)       # page tangent at the end (y down)
    b = pts[-1]; tip = (b[0] + tx_ * head * 1.3, b[1] + ty_ * head * 1.3); nx, ny = -ty_, tx_
    return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 1.0:.2f}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="M{tip[0]:.2f},{tip[1]:.2f} L{b[0] + nx * head * 0.5:.2f},{b[1] + ny * head * 0.5:.2f} '
            f'L{b[0] - nx * head * 0.5:.2f},{b[1] - ny * head * 0.5:.2f} Z" fill="{INK}" stroke="#ffffff" stroke-width="0.4" '
            'paint-order="stroke"/>')


def leader(x0, y0, x1, y1):
    return (f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="#ffffff" stroke-width="1.6"/>'
            f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{INK}" stroke-width="0.7"/>'
            f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="1.2" fill="{INK}" stroke="#ffffff" stroke-width="0.4"/>')


def take_probes(path):
    t = open(path).read()
    pos = {}
    for m in list(re.finditer(r'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>@@([A-Za-z0-9_]+)</text>', t)):
        pos[m.group(3)] = (float(m.group(1)), float(m.group(2)))
        t = t.replace(m.group(0), "")
    open(path, "w").write(t)
    return pos


def render_p(items, view, name, probes=None, labels=(), size=5.2, **kw):
    """render_svg + probe points ({tag: world xyz} -> figure xy), then the label polish; returns the probe map"""
    pl = list(labels) + [(*xyz, "@@" + k) for k, xyz in (probes or {}).items()]
    p = render_svg(items, view, out(name), labels=pl, **kw)
    pos = take_probes(p)
    polish(p, size)
    boldify(p)
    return pos


def append_svg(name, extra):
    p = out(name); t = open(p).read()
    open(p, "w").write(t[:t.rindex("</svg>")] + extra + "</svg>")


# ---- judge D r8 (open fix, cv2): the 15- and 30-gear direction arrows are redrawn over the CAD cut-through as a white
# arrow with an Ink outline (the big gear's look), long enough to print >= 3 mm at A4. The 15 gear's real cut is only
# about 5 mm long (2 mm in print), so its drawn arrow runs from the pin head's rim to the tooth tips, along the real cut.
ARROW_SPAN = {15: (6.3, 17.0), 30: (9.0, 25.5)}          # world mm from the gear centre (pin head r = 6)
MIN_ARROW_MM = 3.0
_ARROW_LOG = []


def arrow_probes(tag, centre, rot, z, zface=None, span=None):
    zf = (GZ + X.GEAR_T) if zface is None else zface
    a = math.radians(rot); r0, r1 = span or ARROW_SPAN[z]           # span: (r0, r1) for gears drawn without a pin
    return {f"{tag}_t": (centre[0] + r0 * math.cos(a), centre[1] + r0 * math.sin(a), zf),
            f"{tag}_h": (centre[0] + r1 * math.cos(a), centre[1] + r1 * math.sin(a), zf)}


def gear_arrow(p0, p1):
    """white arrow, Ink outline, figure units; p0 tail, p1 tip"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    hw, sw, hl = 0.34 * L, 0.14 * L, 0.42 * L
    q = lambda u, v: (p0[0] + u * ux + v * nx, p0[1] + u * uy + v * ny)
    pts = [q(0, -sw), q(L - hl, -sw), q(L - hl, -hw), q(L, 0), q(L - hl, hw), q(L - hl, sw), q(0, sw)]
    return ('<path d="M' + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + f' Z" fill="#ffffff" stroke="{INK}" '
            f'stroke-width="{max(0.35, 0.07 * L):.2f}" stroke-linejoin="round"/>')


def draw_gear_arrows(name, pos, tags_):
    """append the white arrows for the probe pairs tags_ (call BEFORE tags()/grow so they move with the art)"""
    o = ""
    for tg in tags_:
        o += gear_arrow(pos[tg + "_t"], pos[tg + "_h"])
        _ARROW_LOG.append((name, tg, math.hypot(pos[tg + "_h"][0] - pos[tg + "_t"][0], pos[tg + "_h"][1] - pos[tg + "_t"][1])))
    append_svg(name, o)


def nest(path, x, y, w, h):
    t = open(path).read()
    vb = vb_of(t)
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    f = min(w / vb[2], h / vb[3]); pw, ph = vb[2] * f, vb[3] * f
    return (f'<svg x="{x + (w - pw) / 2:.2f}" y="{y + (h - ph) / 2:.2f}" width="{pw:.2f}" height="{ph:.2f}" '
            f'viewBox="{vb[0]:.2f} {vb[1]:.2f} {vb[2]:.2f} {vb[3]:.2f}" overflow="visible">{inner}</svg>')


# ---- part icons for the 'parts for this step' column, drawn from the CAD parts
def flag_icon(x, y, w, h):
    """the 7 mm x 3 cm paper flag, drawn to scale inside the box"""
    k = min(w / 7.0, h / 30.0); fw, fh = 7.0 * k, 30.0 * k
    return (f'<rect x="{x + (w - fw) / 2:.2f}" y="{y + (h - fh) / 2:.2f}" width="{fw:.2f}" height="{fh:.2f}" fill="#ffffff" '
            f'stroke="{INK}" stroke-width="0.6"/>')


def tape_icon(x, y, w, h):
    tw, th = min(w, h * 2.4), min(h, w / 2.4)
    cx, cy = x + w / 2, y + h / 2
    return (f'<rect x="{cx - tw / 2:.2f}" y="{cy - th / 2:.2f}" width="{tw:.2f}" height="{th:.2f}" rx="0.8" '
            f'transform="rotate(-10 {cx:.2f} {cy:.2f})" fill="#f2e3b3" stroke="{INK}" stroke-width="0.6"/>')


def flag_tape(h, rot, z0):
    """the flag standing in the small gear's slot, taped on its outer face (as step 3). Only the part above the gear's
    top face is drawn: the 4 mm inside the slot is hidden by the gear (judge Q r10: never drawn over the gear's front)."""
    c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot)); x0 = -15.0 * 0.62
    tr = lambda dx, zb: M(lambda x, y, zz: (h[0] + (x + x0 + dx) * c - y * s_, h[1] + (x + x0 + dx) * s_ + y * c, z0 + zb + zz))
    fl = Item(Box(0.4, FLAG_W, FLAG_H - FLAG_IN, align=(Align.CENTER, Align.CENTER, Align.MIN)), tr(0.0, X.GEAR_T), "paper", bias=400)
    tu = Item(Box(0.3, 12.0, 6.0, align=(Align.MAX, Align.CENTER, Align.MIN)), tr(-0.2, X.GEAR_T), "pale", bias=450)
    tp = Item(Box(3.0, 12.0, 0.3, align=(Align.MAX, Align.CENTER, Align.MIN)), tr(-0.2, X.GEAR_T), "pale", bias=440)
    return [fl, tu, tp]


_ICON = {}


def icon(key):
    if key in _ICON:
        return _ICON[key]
    from build123d import Rot as _Rot
    shapes = {"g45": ([Item(P["g45"], None, "sun")], "top"), "g15": ([Item(P["g15"], None, "coral")], "top"),
              "g30": ([Item(P["g30"], None, "leaf")], "top"), "board": ([Item(P["board"], None, "sky")], "iso"),
              "pin": ([Item(P["pin"], None, "plum")], "iso"),
              "g45set": ([Item(P["g45"], at((0, 0), R["A"], 0), "sun"), Item(P["pin"], pin_on((0, 0), 0), "plum", bias=1)], "iso"),
              "g15set": ([Item(P["g15"], at((0, 0), R["D"], 0), "coral"), Item(P["pin"], pin_on((0, 0), 0), "plum", bias=1)], "iso"), "knob": ([Item(_Rot(0, 90, 0) * P["crank"], None, "plum")], "iso")}
    its, view = shapes[key]
    p = tmp(f"icon-{key}.svg")
    render_svg(its, view, p, width_mm=60, margin=1.5)
    _ICON[key] = p
    return p


def add_parts(name, entries, callout=None, fit_h=STEP_H_MM, grid_w=GRID_W_MM, col_mm=COL_MM, lab_k=1.0):
    """append a 'parts for this step' column (entries = [(icon key, count, name)]) to the right of a step figure.
    Sizes are set from the figure's printed scale in the step grid, so every name and ×N prints at >= 11 pt."""
    p = out(name); t = open(p).read()
    _, _, W, H = vb_of(t)
    s = min(fit_h / H, (grid_w - col_mm) / W)                    # printed mm per figure unit
    cw, f = col_mm / s, LAB_MM * lab_k / s
    x0 = W + 1.5 / s
    o = [f'<rect x="{x0:.2f}" y="0.5" width="{cw - 2.0 / s:.2f}" height="{H - 1:.2f}" rx="{2.0 / s:.2f}" fill="#f4f1ea" '
         f'stroke="#b9b2a3" stroke-width="0.5"/>']
    n = len(entries); slot = (H - 2) / n
    for i, (k, cnt, nm) in enumerate(entries):
        y = 1 + i * slot
        ih = slot - f * (1.6 + 1.05 * nm.count("\n"))
        ix, iw = x0 + f * 2.0, cw - f * 2.0 - 3.0 / s
        if k == "flag":
            o.append(flag_icon(ix, y + 0.6, iw, ih - 0.6))
        elif k == "tape":
            o.append(tape_icon(ix, y + 0.6, iw, ih - 0.6))
        else:
            o.append(nest(icon(k), ix, y + 0.6, iw, ih - 0.6))
        o.append(text(x0 + f * 1.0, y + ih / 2, f"×{cnt}", f, weight=800, halo=False))
        for j, ln_ in enumerate(nm.split("\n")):
            o.append(text(x0 + (cw - 2.0 / s) / 2, y + ih + f * 0.75 + j * f * 1.05, ln_, f * 0.95, weight=700, halo=False))
    if callout:
        cs = 7.5 / s
        o.append(f'<use href="{ASSET}#callout-{callout}" x="0.5" y="0.5" width="{cs:.2f}" height="{cs:.2f}"/>')
    t = set_vb(t, W + cw, H)
    open(p, "w").write(t[:t.rindex("</svg>")] + "".join(o) + "</svg>")


render(tray(), "iso", "parts.svg", width_mm=170)
boldify(out("parts.svg"))

# ---- 1  the big gear onto a pin, number 45 on top (pin above, push arrow down)
# judge D r6: which way up is readable from the picture: a boxed "45" callout led to the debossed 45 on the top face,
# and an "arrow" callout led to the cut-through arrow
# Q r9: the loose gear in the hand is turned so its '45' reads level (28 deg = straight across in the camera), seen from 42 deg
R1 = 28.0
_rp = X.MODULE * 45 / 2; _ca, _sa = math.cos(math.radians(R1)), math.sin(math.radians(R1))
_lab = (-_rp * 0.58 * _ca, -_rp * 0.58 * _sa, X.GEAR_T); _r1 = X.arrow_dims(45)[1] * 0.8
_tip = (_r1 * _ca, _r1 * _sa, X.GEAR_T)
# judge Q r9 (fx2-9): the debossed '45' (the CAD's own stroke text, mc_1.gear: 3.6 mm cap at r = 0.58 rp) is drawn
# filled in ink on the spoke, so it reads at print size; the callout's end dot sits just beside the digits (radially
# outside them, on the same spoke), never on them. The push arrow stands on the pin axis.
_G45LAB = Pos(-_rp * 0.58, 0, 0) * extrude(stroke_text("45", height=3.6), amount=0.2)
_lw = _G45LAB.bounding_box().size.X / 2 + 2.2
_lab = (-(_rp * 0.58 + _lw) * _ca, -(_rp * 0.58 + _lw) * _sa, X.GEAR_T)
pos = render_p([Item(P["g45"], at((0, 0), R1, 0), "sun"), Item(_G45LAB, at((0, 0), R1, X.GEAR_T - 0.1), DEB_COL, bias=150),
                Item(P["pin"], pin_on((0, 0), 26), "plum", bias=1)],
               "iso-high", "step-1.svg", width_mm=110, arrows=[((0, 0, 62), (0, 0, X.GEAR_T + 26 + X.PIN_HEAD_T + 1.5))],
               probes={"lab": _lab, "tip": _tip})
t = open(out("step-1.svg")).read(); _, _, W1, H1 = vb_of(t)
s1 = min(STEP_H_MM / H1, (GRID_W_MM - COL_MM) / W1); f1 = LAB_MM / s1 * 1.12
ext1 = f1 * 1.9
t = set_vb(t, W1, H1 + ext1); open(out("step-1.svg"), "w").write(t)
bx, by = W1 * 0.30, H1 + ext1 * 0.45
bw, bh = f1 * 2.2, f1 * 1.35
box = (f'<rect x="{bx - bw / 2:.2f}" y="{by - bh / 2:.2f}" width="{bw:.2f}" height="{bh:.2f}" rx="{f1 * 0.25:.2f}" fill="#ffffff" '
       f'stroke="{INK}" stroke-width="{f1 * 0.09:.2f}"/>')
append_svg("step-1.svg", leader(bx, by - bh / 2, pos["lab"][0], pos["lab"][1]) + box + text(bx, by, "45", f1, weight=800)
           + text(bx + bw / 2 + f1 * 0.4, by, "on top", f1, anchor="start")
           + leader(W1 * 0.86, by - f1 * 0.7, pos["tip"][0], pos["tip"][1]) + text(W1 * 0.86, by, "arrow", f1, anchor="middle"))
add_parts("step-1.svg", [("g45", 1, "gear 45"), ("pin", 1, "pin")], callout=1)

# ---- 2  the gear-on-pin from step 1 pushed into the hole by triangle 45 (top view). judge D r7: a push arrow into
# the pin (the same bold arrow as step 6) and a 'from step 1' tile; the hole name as a tag led to the real deboss
pos = render_p(BOARD + [gear_i("A"), pin_i("A")], "top", "step-2.svg", width_mm=120,
               probes={**tag_probes(["A"]), "pin": (*X.A, TOP), "far": (X.A[0] + 30, X.A[1] - 30, TOP)})
tags("step-2.svg", ["A"], pos, STEP_H_MM, GRID_W_MM - COL_MM)
_t = open(out("step-2.svg")).read(); _top = float(re.search(r'<g transform="translate\(0.00,([\d.]+)\)">', _t).group(1))
_d = (pos["pin"][0] - pos["far"][0], pos["pin"][1] - pos["far"][1]); _L = math.hypot(*_d)
append_svg("step-2.svg", bold_arrow((pos["far"][0], pos["far"][1] + _top), (pos["pin"][0] - _d[0] / _L * 6, pos["pin"][1] - _d[1] / _L * 6 + _top)))
add_parts("step-2.svg", [("g45set", 1, "from\nstep 1"), ("board", 1, "board")], callout=2)

# ---- 3  the small gear onto a pin (d12-2, HUMAN_DIRECTIVES 12: no paper flag and no tape any more; the gear's own
# cut-through arrow is the counting mark)
render([Item(P["g15"], at((0, 0), R["D"], 0), "coral"), Item(P["pin"], pin_on((0, 0), 26), "plum", bias=1)],
       "iso", "step-3.svg", width_mm=70, margin=5, arrows=[((0, 0, 62), (0, 0, X.GEAR_T + 26 + X.PIN_HEAD_T + 1.5))])   # on the pin axis (Q r9)
boldify(out("step-3.svg"))
t = open(out("step-3.svg")).read(); t = re.sub(r'"#([0-9a-f]{2})\1\1"', '"#fdfdfd"', t); open(out("step-3.svg"), "w").write(t)
add_parts("step-3.svg", [("g15", 1, "gear 15"), ("pin", 1, "pin")], callout=3)

# ---- 4  arrow aimed at triangle 15, then the pin into hole 15 (top view; the small gear waits below hole 15)
a = math.radians(R["D"])
HOLD = (X.D[0] - 44 * math.cos(a), X.D[1] - 44 * math.sin(a))
u = (math.cos(a), math.sin(a))
_p = render_svg(BOARD + [gear_i("A"), pin_i("A"), Item(P["g15"], at(HOLD, R["D"]), "coral", bias=200), pin_i("D", h=HOLD)], "top", out("step-4.svg"), width_mm=120,
                labels=[(*xyz, "@@" + kk) for kk, xyz in {**tag_probes(["D"]), **arrow_probes("a15", HOLD, R["D"], 15), "brc": (X.BOARD_W / 2, -X.BOARD_D / 2, TOP), "tri": (*X.mark_tri("D")[0], TOP)}.items()],
                arrows=[((HOLD[0] + 21 * u[0], HOLD[1] + 21 * u[1], TOP), (X.D[0] - 6 * u[0], X.D[1] - 6 * u[1], TOP))])
pos = take_probes(_p); strip_deb(_p)
aim_step3(out("step-4.svg"), (HOLD[0] + 21 * u[0], HOLD[1] + 21 * u[1]), (X.D[0] - 6 * u[0], X.D[1] - 6 * u[1]), X.mark_tri("D")[0])
draw_gear_arrows("step-4.svg", pos, ["a15"])
_W5, _H5, _s5 = tags("step-4.svg", ["D"], pos, STEP_H_MM, GRID_W_MM - COL_MM)
# judge D r8 (open fix, cv2): a magnified round inset (bottom right, over the unused T15 corner of the board) shows the
# small gear seated in hole 15 with its arrow pointing at triangle 15, so the zeroing can be read without the caption
_ti = float(re.search(r'<g transform="translate\(0.00,([\d.]+)\)">', open(out("step-4.svg")).read()).group(1))
grow("step-4.svg", 0.0, 0.0, 13.0, 0.0); _W5 += 13.0       # free width: the step's print scale is set by its height
_ip = tmp("inset15.svg")
_pi = render_svg(BOARD + [gear_i("A"), gear_i("D"), pin_i("A"), pin_i("D")], "top", _ip, width_mm=120,
                 labels=[(*xyz, "@@" + kk) for kk, xyz in {"c": (X.D[0] + 13 * u[0], X.D[1] + 13 * u[1], TOP),
                                                            "cx": (X.D[0] + 13 * u[0] + 10, X.D[1] + 13 * u[1], TOP),
                                                            **arrow_probes("a15", X.D, R["D"], 15)}.items()])
_ppos = take_probes(_pi); strip_deb(_pi)
_it = open(_ip).read()
_it = _it[:_it.rindex("</svg>")] + gear_arrow(_ppos["a15_t"], _ppos["a15_h"]) + "</svg>"
_kk = (_ppos["cx"][0] - _ppos["c"][0]) / 10.0                    # inset figure units per world mm
_rw = 15.0 * _kk                                                 # 15 mm of board round the arrow and triangle
_inner = re.sub(r"<title>.*?</title>", "", _it[_it.index(">", _it.index("<svg")) + 1:_it.rindex("</svg>")], flags=re.S)
_rI = 19.5                                                       # inset radius, step-5 figure units
_icx = _W5 - _rI - 1.2; _icy = _H5 - _rI - 1.2
_lead = (pos["tri"][0], pos["tri"][1] + _ti)
append_svg("step-4.svg",
           f'<defs><clipPath id="ins15"><circle cx="{_icx:.2f}" cy="{_icy:.2f}" r="{_rI:.2f}"/></clipPath></defs>'
           f'<line x1="{_lead[0]:.2f}" y1="{_lead[1]:.2f}" x2="{_icx - _rI * 0.55:.2f}" y2="{_icy - _rI * 0.83:.2f}" stroke="#ffffff" stroke-width="1.8"/>'
           f'<line x1="{_lead[0]:.2f}" y1="{_lead[1]:.2f}" x2="{_icx - _rI * 0.55:.2f}" y2="{_icy - _rI * 0.83:.2f}" stroke="{INK}" stroke-width="0.7" stroke-dasharray="1.6 1.1"/>'
           f'<circle cx="{_icx:.2f}" cy="{_icy:.2f}" r="{_rI + 0.9:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="1.0"/>'
           f'<g clip-path="url(#ins15)"><svg x="{_icx - _rI:.2f}" y="{_icy - _rI:.2f}" width="{2 * _rI:.2f}" height="{2 * _rI:.2f}" '
           f'viewBox="{_ppos["c"][0] - _rw:.2f} {_ppos["c"][1] - _rw:.2f} {2 * _rw:.2f} {2 * _rw:.2f}">{_inner}</svg></g>'
           f'<circle cx="{_icx:.2f}" cy="{_icy:.2f}" r="{_rI:.2f}" fill="none" stroke="{INK}" stroke-width="1.0"/>')
_ARROW_LOG.append(("step-4.svg", "inset a15", math.hypot(_ppos["a15_h"][0] - _ppos["a15_t"][0], _ppos["a15_h"][1] - _ppos["a15_t"][1]) * _rI / _rw))
add_parts("step-4.svg", [("g15set", 1, "from\nstep 3")], callout=4)

# ---- 5  the knob into the big gear's small hole (end state: knob in)
pair = BOARD + [gear_i("A"), gear_i("D"), pin_i("A"), pin_i("D")]
_ck = X.HOLES["A"][0]; _cr = math.radians(R["A"]); _kx, _ky = _ck[0] + 30 * math.sin(_cr), _ck[1] - 30 * math.cos(_cr)
pos = render_p(pair + [crank_i("A", 30)], "top", "step-5.svg", width_mm=120, probes={"knob": (_kx, _ky, TOP), "far": (_kx - 22, _ky - 22, TOP), **arrow_probes("a15", X.D, R["D"], 15)})
draw_gear_arrows("step-5.svg", pos, ["a15"])
# judge D r6: the same bold push arrow as steps 1, 3, 4 and 5, pointing at the knob
_d = (pos["knob"][0] - pos["far"][0], pos["knob"][1] - pos["far"][1]); _L = math.hypot(*_d)
append_svg("step-5.svg", bold_arrow(pos["far"], (pos["knob"][0] - _d[0] / _L * 7, pos["knob"][1] - _d[1] / _L * 7)))
add_parts("step-5.svg", [("knob", 1, "knob")], callout=5)

# ---- Try it (6-8 steps 1-4): zero = both arrows on their triangles; one slow turn of the knob; count the small arrow.
tA, tD = X.mark_tri("A")[0], X.mark_tri("D")[0]
r1D = X.arrow_dims(15)[1]
tipD = (X.D[0] + r1D * math.cos(math.radians(R["D"])), X.D[1] + r1D * math.sin(math.radians(R["D"])))
LAB_TRY = 10.4
pos = render_p(pair + [crank_i("A", 30)], "top", "try-it.svg", width_mm=120,
               probes={"A": (*X.A, TOP), "Ax": (X.A[0] + 10, X.A[1], TOP), "D": (*X.D, TOP), "tA": (*tA, TOP), "tipD": (*tipD, TOP),
                       **arrow_probes("a15", X.D, R["D"], 15)})
draw_gear_arrows("try-it.svg", pos, ["a15"])
pos["tipD"] = (pos["a15_t"][0] * 0.68 + pos["a15_h"][0] * 0.32, pos["a15_t"][1] * 0.68 + pos["a15_h"][1] * 0.32)   # pr2: dot on the shaft, head left clear
k = (pos["Ax"][0] - pos["A"][0]) / 10.0
gap = math.degrees(math.atan2(-(pos["D"][1] - pos["A"][1]), pos["D"][0] - pos["A"][0]))
t = open(out("try-it.svg")).read(); _, _, Wt, Ht = vb_of(t)
st = min(45.0 / Ht, 64.0 / (Wt + 46)); ft = LAB_MM / st * 1.07   # r7: x1.07, the column is a little narrower              # side-grid .small: 45 mm tall, about 66 mm wide (r6 column)
extra = turn_arc(pos["A"][0], pos["A"][1], k * 20, True, 0.0, w=1.6, head=4.4)
cx = Wt + 2
extra += leader(cx, Ht * 0.22, pos["tA"][0] + 1.5, pos["tA"][1]) + text(cx + 1, Ht * 0.22 - ft * 0.62, "start and", ft, anchor="start") \
    + text(cx + 1, Ht * 0.22 + ft * 0.62, "stop here", ft, anchor="start")
extra += leader(cx, Ht * 0.80, pos["tipD"][0], pos["tipD"][1]) + text(cx + 1, Ht * 0.80 - ft * 0.62, "count this", ft, anchor="start") \
    + text(cx + 1, Ht * 0.80 + ft * 0.62, "arrow", ft, anchor="start")
t = set_vb(t, Wt + 2 + ft * 6.2, Ht)
open(out("try-it.svg"), "w").write(t[:t.rindex("</svg>")] + extra + "</svg>")

# ---- 6-8 predictions: turning arrows round each gear, gaps where the gears meet. A: both anticlockwise; B: opposite.
gears_only = [gear_i("A"), gear_i("D")]
for tag, same in (("same", True), ("opposite", False)):
    pos = render_p(gears_only, "top", f"predict-{tag}.svg", width_mm=80, margin=9,
                   probes={"A": (*X.A, TOP), "Ax": (X.A[0] + 10, X.A[1], TOP), "D": (*X.D, TOP), **arrow_probes("a15", X.D, R["D"], 15, span=(2.0, 17.0))})
    draw_gear_arrows(f"predict-{tag}.svg", pos, ["a15"])
    k = (pos["Ax"][0] - pos["A"][0]) / 10.0
    g = math.degrees(math.atan2(-(pos["D"][1] - pos["A"][1]), pos["D"][0] - pos["A"][0]))
    append_svg(f"predict-{tag}.svg", turn_arc(pos["A"][0], pos["A"][1], k * (X.RA(45) + 4), True, g, w=1.6, head=5.6, end=250)
               + turn_arc(pos["D"][0], pos["D"][1], k * (X.RA(15) + 8), same, g + 180, w=1.8, head=6.0, end=215)
               # judge D r10 (non-blocking): a second arrowhead mid-arc on each gear, so A/B read at a glance
               + turn_arc(pos["A"][0], pos["A"][1], k * (X.RA(45) + 4), True, g, w=1.6, head=5.6, end=135)
               + turn_arc(pos["D"][0], pos["D"][1], k * (X.RA(15) + 8), same, g + 180, w=1.8, head=6.0, end=110))

# ---- 6-8 why it works: big gear 1 turn (anticlockwise), small gear 3 turns (clockwise); labels outside the gears
pos = render_p(gears_only, "top", "why.svg", width_mm=80, margin=10,
               probes={"A": (*X.A, TOP), "Ax": (X.A[0] + 10, X.A[1], TOP), "D": (*X.D, TOP), **arrow_probes("a15", X.D, R["D"], 15, span=(2.0, 17.0))})
draw_gear_arrows("why.svg", pos, ["a15"])
k = (pos["Ax"][0] - pos["A"][0]) / 10.0
g = math.degrees(math.atan2(-(pos["D"][1] - pos["A"][1]), pos["D"][0] - pos["A"][0]))
t = open(out("why.svg")).read(); _, _, Ww, Hw = vb_of(t)
sw_ = min(45.0 / (Hw + 14), 64.0 / Ww); fw_ = LAB_MM / sw_
ex = turn_arc(pos["A"][0], pos["A"][1], k * (X.RA(45) + 4), True, g, w=1.6, head=5.0, end=250) \
    + turn_arc(pos["D"][0], pos["D"][1], k * (X.RA(15) + 6), False, g + 180, w=1.6, head=5.0, end=215)
ex = f'<g transform="translate(0,{fw_ * 1.4:.2f})">' + ex
t = t.replace(t[t.index(">", t.index("<svg")) + 1:t.rindex("</svg>")],
              f'<g transform="translate(0,{fw_ * 1.4:.2f})">' + t[t.index(">", t.index("<svg")) + 1:t.rindex("</svg>")] + "</g>")
rA, rD = k * (X.RA(45) + 4), k * (X.RA(15) + 4); ty0 = fw_ * 1.4
lab = text(max(fw_ * 1.7, pos["A"][0] - rA * 0.95), ty0 + pos["A"][1] - rA * 0.95 - fw_ * 0.35, "1 turn", fw_, weight=800) \
    + text(pos["D"][0], ty0 + pos["D"][1] + rD + fw_ * 0.9, "3 turns", fw_, weight=800)
t = set_vb(t, Ww, max(Hw + ty0, ty0 + pos["D"][1] + rD + fw_ * 1.7))
open(out("why.svg"), "w").write(t[:t.rindex("</svg>")] + ex + "</g>" + lab + "</svg>")

# ---- 6-8 why it works, the contrast picture beside it (pre-review pr2): the train 45 -> 30 -> 15. The middle gear
# turns the other way, so the small gear now turns the SAME way as the big one, and still 3 times.
pos = render_p([gear_i("A"), gear_i("B"), gear_i("C")], "top", "why-train.svg", width_mm=80, margin=10,
               probes={"A": (*X.A, TOP), "Ax": (X.A[0] + 10, X.A[1], TOP), "B": (*X.B, TOP), "C": (*X.C, TOP),
                       **arrow_probes("a15", X.C, R["C"], 15, span=(2.0, 17.0))})
draw_gear_arrows("why-train.svg", pos, ["a15"])
k = (pos["Ax"][0] - pos["A"][0]) / 10.0
_ang = lambda p, q: math.degrees(math.atan2(-(pos[q][1] - pos[p][1]), pos[q][0] - pos[p][0]))
t = open(out("why-train.svg")).read(); _, _, Ww, Hw = vb_of(t)
_body = t[t.index(">", t.index("<svg")) + 1:t.rindex("</svg>")]
ex = turn_arc(pos["A"][0], pos["A"][1], k * (X.RA(45) + 4), True, _ang("A", "B"), w=1.6, head=5.0, end=250) \
    + turn_arc(pos["B"][0], pos["B"][1], k * (X.RA(30) + 4), False, _ang("B", "A"), w=1.4, head=4.4, end=200) \
    + turn_arc(pos["C"][0], pos["C"][1], k * (X.RA(15) + 6), True, _ang("C", "B"), w=1.6, head=5.0, end=215)
rA, rC = k * (X.RA(45) + 4), k * (X.RA(15) + 6)
lab = text(max(fw_ * 1.7, pos["A"][0] - rA * 0.95), ty0 + pos["A"][1] - rA * 0.95 - fw_ * 0.35, "1 turn", fw_, weight=800) \
    + text(pos["C"][0] + rC + fw_ * 0.4, ty0 + pos["C"][1] - fw_ * 0.15, "still", fw_, anchor="start", weight=800) \
    + text(pos["C"][0] + rC + fw_ * 0.4, ty0 + pos["C"][1] + fw_ * 1.05, "3 turns", fw_, anchor="start", weight=800)
t = t.replace(_body, f'<g transform="translate(0,{ty0:.2f})">' + _body + ex + "</g>" + lab)
t = set_vb(t, max(Ww, pos["C"][0] + rC + fw_ * 4.6), Hw + ty0)
open(out("why-train.svg"), "w").write(t)

# ---- Try it step 5 (6-8) in three pictures, one action each (judges D/Q r7), printed in a row of three
# (.five-grid: FIVE_H tall, FIVE_W wide each): 5a squeeze the tail tips and pull the small gear's pin out;
# 5b the 30 gear onto the third pin (parts: x1 gear 30, x1 pin); 5c the pins pushed into T30 and T15, every arrow on its
# triangle. 5c (train.svg) is also the 9-12 Row 3 picture.
FIVE_H, FIVE_W = 36.0, 55.0
# 5a: cutaway (the board's front half removed through hole 15), seen from the front, a little above: the pin's split
# tail shows under the board. Two inward arrows on the tail tips (squeeze), one outward arrow on the pin (pull).
_D = X.D
_cut = P["board"] & Pos(24.0, _D[1] - 17.0, 10.0) * Box(40.0, 34.0, 40.0)     # the board's front half round hole 15


def _turn(it):
    """seen from behind the board (the whole scene turned 180 deg about hole 15), so the flag stands behind the pin"""
    f0 = it.world
    return Item(it.shape, lambda V: (lambda W: np.column_stack([2 * _D[0] - W[:, 0], 2 * _D[1] - W[:, 1], W[:, 2]]))(np.asarray(f0(V))),
                it.colour, bias=it.bias)


# the pin as it is seen: its head above the gear and the part below the board's top (the shank inside the gear is hidden)
_pin_full = [Item(P["pin_head"], pin_on(_D), "plum", bias=300),
             Item(P["pin"] & Box(30.0, 40, 40, align=(Align.MIN, Align.CENTER, Align.CENTER)).moved(Pos(GZ + X.GEAR_T + X.PIN_HEAD_T - TOP, 0, 0)),
                  pin_on(_D), "plum", bias=150)]
_zt = GZ + X.GEAR_T + X.PIN_HEAD_T - X.PIN_LEN + 3.0          # 3 mm above the tail end
_zh = GZ + X.GEAR_T + X.PIN_HEAD_T
pos = render_p([_turn(i) for i in [Item(_cut, None, "sky"), gear_i("D")] + _pin_full], "front-high", "remove-pin.svg",
               width_mm=70, margin=4,
               arrows=[((_D[0] - 16, _D[1], _zt), (_D[0] - 4.6, _D[1], _zt)), ((_D[0] + 16, _D[1], _zt), (_D[0] + 4.6, _D[1], _zt)),
                       ((_D[0] - 9.5, _D[1], _zh - 1), (_D[0] - 9.5, _D[1], _zh + 17))],
               probes={"sq": (_D[0], _D[1], _zt - 4.0), "pu": (_D[0] - 12.5, _D[1], _zh + 10), "pe": (_D[0] - 9.5, _D[1], _zh + 19)})
_, _, Wr, Hr = vb_of(open(out("remove-pin.svg")).read())
fr = LAB_MM / min(FIVE_H / Hr, FIVE_W / Wr) * 0.8
for _ in range(6):
    _bot = max(0.0, pos["sq"][1] + fr * 1.3 - Hr); _rt = 0.0; _lt = max(0.0, fr * 2.6 - pos["pu"][0])
    _tp = max(0.0, 1.0 - min(pos["pu"][1] - fr * 0.9, pos["pe"][1]))   # d12-2: no flag above the gear, so the pull arrow sets the top
    fr = LAB_MM / min(FIVE_H / (Hr + _bot + _tp), FIVE_W / (Wr + _lt)) * 1.1   # d12-2: x1.1 (prints smaller without the flag)
grow("remove-pin.svg", _lt, _tp, 0.0, _bot)
append_svg("remove-pin.svg", text(pos["sq"][0] + _lt, pos["sq"][1] + _tp + fr * 0.75, "squeeze", fr, weight=800)
           + text(pos["pu"][0] + _lt, pos["pu"][1] + _tp, "pull", fr, anchor="end", weight=800))

# 5b: the 30 gear onto the third pin (pin above, push arrow down), parts x1 gear 30, x1 pin
render_p([Item(P["g30"], at((0, 0), R["B"], 0), "leaf"), Item(P["pin"], pin_on((0, 0), 26), "plum", bias=1)],
         "iso", "gear30-pin.svg", width_mm=90, arrows=[((0, 0, 54), (0, 0, X.GEAR_T + 26 + X.PIN_HEAD_T + 1.5))])   # on the pin axis (Q r9)
# judge R r10 (fx2-10): the five-grid column prints this figure smaller than fit_h/grid_w assume (names were 10.3 pt):
# labels x1.16 so every name and xN prints at >= 11 pt
add_parts("gear30-pin.svg", [("g30", 1, "gear 30"), ("pin", 1, "pin")], fit_h=FIVE_H, grid_w=48.0, col_mm=19.0, lab_k=1.16)

# 5c (and 9-12 Row 3): the three-gear train on holes 45, T30, T15, knob in the 45; push arrows into the T30 and T15
# pins; tags T30 and T15 led to the real debossed labels (no turning arrows: the child finds them)
pos = render_p(BOARD + [gear_i("A"), gear_i("B"), gear_i("C"), pin_i("A"), pin_i("B"), pin_i("C"), crank_i("A", 30)], "top",
               "train.svg", width_mm=120,
               probes={**tag_probes(["B", "C"]), "pB": (*X.B, TOP), "fB": (X.B[0] - 20, X.B[1] + 17, TOP),
                       "pC": (*X.C, TOP), "fC": (X.C[0] - 20, X.C[1] - 20, TOP),
                       **arrow_probes("a15", X.C, R["C"], 15), **arrow_probes("a30", X.B, R["B"], 30)})
draw_gear_arrows("train.svg", pos, ["a15", "a30"])
for kk in "BC":
    _d = (pos["p" + kk][0] - pos["f" + kk][0], pos["p" + kk][1] - pos["f" + kk][1]); _L = math.hypot(*_d)
    append_svg("train.svg", bold_arrow(pos["f" + kk], (pos["p" + kk][0] - _d[0] / _L * 5.5, pos["p" + kk][1] - _d[1] / _L * 5.5)))
tags("train.svg", ["B", "C"], pos, FIVE_H, FIVE_W)
# ---- 9-12 row 2 and 6-8 Try this too: the 30 gear turning the 15 gear (holes T30, T15), knob in the 30 gear
pos = render_p(BOARD + [gear_i("B"), gear_i("C"), pin_i("B"), pin_i("C"), crank_i("B", 20)], "top", "row2.svg", width_mm=120,
               probes={**tag_probes(["B", "C"]), **arrow_probes("a15", X.C, R["C"], 15), **arrow_probes("a30", X.B, R["B"], 30)})
draw_gear_arrows("row2.svg", pos, ["a15", "a30"])
tags("row2.svg", ["B", "C"], pos, 34.0, 52.0)


# ---- for the story panels (make_panels.py): the built pair with the knob, seen at an angle (oops panel)
strip_deb(render_svg(pair + [crank_i("A", 30)], "iso", tmp("oops-board.svg"), width_mm=80, margin=1))

# alt text on every figure (titles + aria-label)
sys.path.insert(0, HERE)
import alt_text  # noqa: E402
alt_text.apply()
for _n, _tg, _L in _ARROW_LOG:
    print("arrow", _n, _tg, f"{_L:.1f} fig units")
print("ok")
