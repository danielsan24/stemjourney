#!/usr/bin/env python3
"""BI-3 technical figures (stage 3, s3-r7b-BI-3): the part tile (page 2), the three guess cards (page 6), build steps 1-12
(page 7) and 13-20 (page 8), the counting picture (page 9), the empty bar chart (page 10) and the science contrast
(page 13, after the reveal). Writes figures.json.

The bridge is the CAD solid of experiments/BI-3/cad/bi_3.py, posed as features.json says (scene3d.py): leg up as printed
on a yeast pot's film lid, leg down (turned half round y) on a water pot; every bar turned 27 degrees, all the same way.
The yeast pot stands behind its water pot and touches it. Pots, water, film, collar, tube, band and tape are meshes built
from the CAD's sizes. Every film lid has its hole with the taped collar and the open tube through it. Arrows end on
projected features.json points (their gap is recorded). Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm =
11.06 pt. No characters; a hand is cut at the wrist. Before page 11 no picture shows a swollen lid, foam, or more bubbles
at one pot than another: pots carry no letter where bubbles are drawn, and the counting picture hides the bubbles.

Run: .venv/bin/python content/BI-3/illustrations/make_figs.py
"""
import html
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scene3d as S  # noqa: E402

F = lambda n: os.path.join(HERE, n)
INK, MIST = "#1f2328", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
SKIN = "#e9b98f"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
LAB = 3.9
PT = 72 / 25.4
PTS = round(LAB * PT, 2)
MAN = []
POTCOL = {"A": SKY, "B": SUN, "C": PLUM}
H = S.POT_H
VIEW = (30, -32)
SW, SH = 42.0, 22.0

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(S.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def text(x, y, s, size=LAB, anchor="middle", weight=700, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{html.escape(s)}</text>')


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, colour=INK):
    """a label; '|' is a line break (each line its own <text>)"""
    lines = tr(s).split("|")
    o = ""
    for i, t in enumerate(lines):
        yy = y + i * size * 1.15
        if halo:
            w = lab_w(t, size)
            x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
            o += f'<rect x="{x0 - 0.5:.2f}" y="{yy - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
        o += text(x, yy, t, size=size, anchor=anchor, weight=weight, colour=colour)
    return o


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w:.2f} {h:.2f}" '
                             f'width="{w:.2f}mm" height="{h:.2f}mm"><title>{html.escape(alt)}</title>{body}</svg>')
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}/>'


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


def arrow(x0, y0, x1, y1, w=0.7, hs=2.0, colour=INK):
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs * 0.7:.2f},{by + ux * hs * 0.7:.2f} L{bx + uy * hs * 0.7:.2f},{by - ux * hs * 0.7:.2f} Z"
    return (f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="#ffffff" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} L{bx:.2f},{by:.2f}" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}"/>')


def curved(x0, y0, x1, y1, bend=0.4, w=0.7, hs=2.0, colour=INK):
    """a curved arrow, its head 4 mm wide (rule 6)"""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    cx, cy = mx - (y1 - y0) * bend, my + (x1 - x0) * bend
    L = math.hypot(x1 - cx, y1 - cy) or 1.0
    ux, uy = (x1 - cx) / L, (y1 - cy) / L
    bx, by = x1 - ux * hs, y1 - uy * hs
    head = f"M{x1:.2f},{y1:.2f} L{bx - uy * hs:.2f},{by + ux * hs:.2f} L{bx + uy * hs:.2f},{by - ux * hs:.2f} Z"
    return (f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9:.2f}" stroke-linecap="round"/>'
            f'<path d="M{x0:.2f},{y0:.2f} Q{cx:.2f},{cy:.2f} {bx:.2f},{by:.2f}" fill="none" stroke="{colour}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
            f'<path d="{head}" fill="{colour}" stroke="#ffffff" stroke-width="0.3"/>')


def hand(cx, cy, s=1.0, ang=0.0, press=False):
    """the hand helper: seen from above, cut at the wrist, centred on its grip point; wrist along ang"""
    o = [f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.42 / s:.3f}" stroke-linejoin="round">']
    o.append(f'<path d="M3.5,-3.4 L10.5,-3.0 L10.5,3.0 L3.5,3.4 Z" fill="{SKIN}"/>')
    o.append(f'<path d="M10.5,-3.0 L10.5,3.0" stroke-width="{0.7 / s:.3f}"/>')
    o.append(f'<ellipse cx="2.2" cy="0" rx="4.6" ry="4.3" fill="{SKIN}"/>')
    if press:
        for dy, L in [(-3.2, 5.4), (-1.1, 6.2), (1.1, 6.0), (3.1, 5.0)]:
            o.append(f'<rect x="{-2.0 - L:.2f}" y="{dy - 0.95:.2f}" width="{L + 1.2:.2f}" height="1.9" rx="0.95" fill="{SKIN}"/>')
    else:
        o.append(f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M-0.6,-2.6 Q-3.8,-3.4 -2.6,-0.9" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
        o.append(f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{INK}" stroke-width="{2.2 / s:.3f}" stroke-linecap="round"/>'
                 f'<path d="M0.4,2.9 Q-3.0,3.6 -2.4,1.0" fill="none" stroke="{SKIN}" stroke-width="{1.4 / s:.3f}" stroke-linecap="round"/>')
    o.append("</g>")
    return "".join(o)


def finger(x, y, s=1.0, ang=90.0):
    """one finger pressing, its tip at (x, y), the hand along ang (deg, svg clockwise from +x), cut at the wrist"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{INK}" stroke-width="{0.4 / s:.3f}" stroke-linejoin="round">'
            f'<rect x="0" y="-1.0" width="7" height="2.0" rx="1.0" fill="{SKIN}"/>'
            f'<path d="M6,-3.6 L14,-3.6 L14,3.0 L6,3.0 Z" fill="{SKIN}"/><path d="M14,-3.6 L14,3.0" stroke-width="{0.7 / s:.3f}"/></g>')


def zoom(cx, cy, r, inner, src=None, uid="z"):
    o = ""
    if src:
        o += f'<line x1="{src[0]:.2f}" y1="{src[1]:.2f}" x2="{cx:.2f}" y2="{cy:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.2 0.8"/>'
    return (o + f'<defs><clipPath id="{uid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath></defs>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="#ffffff"/><g clip-path="url(#{uid})">{inner}</g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>')


# ---------------------------------------------------------------- small household icons (figure mm, centred)
def ic_dish(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0.6" rx="3.2" ry="1.1" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<ellipse cx="0" cy="0.3" rx="2.0" ry="0.55" fill="#eef0f2" stroke="{INK}" stroke-width="0.25"/></g>')


def ic_cube(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round">'
            f'<path d="M-2,-0.6 L0,-1.6 L2,-0.6 L0,0.4 Z" fill="#ffffff"/><path d="M-2,-0.6 L0,0.4 L0,2.6 L-2,1.6 Z" fill="#eceff3"/>'
            f'<path d="M2,-0.6 L0,0.4 L0,2.6 L2,1.6 Z" fill="#d9dee5"/></g>')


def ic_shaker(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3">'
            f'<path d="M-1.6,2.6 L-1.3,-0.8 L1.3,-0.8 L1.6,2.6 Z" fill="#ffffff"/><path d="M-1.3,-0.8 Q0,-2.8 1.3,-0.8 Z" fill="#c9ced6"/>'
            f'<circle cx="-0.4" cy="-1.5" r="0.2" fill="{INK}" stroke="none"/><circle cx="0.4" cy="-1.5" r="0.2" fill="{INK}" stroke="none"/></g>')


ICON = {"A": ic_dish, "B": ic_cube, "C": ic_shaker}


def tag(x, y, letter, s=1.0, icon=True):
    """the letter on a pot (a strip of tape with the letter, its colour, and its drawing: A empty dish, B sugar cube, C salt shaker)"""
    w = 5.2 if not icon else 9.6
    o = (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="{-w / 2:.2f}" y="-2.6" width="{w:.2f}" height="5.2" rx="0.8" fill="#fffbe9" '
         f'stroke="{POTCOL[letter]}" stroke-width="0.7"/>' + text(-w / 2 + 2.6, 1.4, letter, size=LAB, weight=800, colour=INK))
    if icon:
        o += ICON[letter](2.3, 0.1, 0.75)
    return o + "</g>"


def ic_tube(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-3,2 C-3,-3 3,-3 3,0 C3,2.4 -1,2.4 -1,0.2" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<path d="M-3,2 C-3,-3 3,-3 3,0 C3,2.4 -1,2.4 -1,0.2" fill="none" stroke="#ececE4" stroke-width="0.9" stroke-linecap="round"/></g>')


def ic_tape(x, y, s=1.0):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-3" y="-1.2" width="6" height="2.4" rx="0.4" fill="#f4e2a0" stroke="{INK}" stroke-width="0.3"/></g>'


def ic_pot(x, y, s=1.0):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-2.4,-2.8 L2.4,-2.8 L1.9,2.8 L-1.9,2.8 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/></g>'


def ic_drop(x, y, s=1.0, col="#96c8ee"):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M0,-2.8 C1.6,-0.6 2.2,0.4 2.2,1.2 A2.2,2.2 0 0 1 -2.2,1.2 C-2.2,0.4 -1.6,-0.6 0,-2.8 Z" fill="{col}" stroke="{INK}" stroke-width="0.3"/></g>'


def ic_cap(x, y, s=1.0):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-2.6" y="-1.3" width="5.2" height="2.6" rx="0.5" fill="#e45c4a" stroke="{INK}" stroke-width="0.3"/></g>'


def ic_packet(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-2.2,-2.8 L2.2,-2.8 L2.2,2.8 L-2.2,2.8 Z" fill="#f6efd6" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M-2.2,-1.8 L2.2,-1.8" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.5 0.4"/><circle cx="0" cy="0.8" r="1.0" fill="#d9bf8c" stroke="{INK}" stroke-width="0.2"/></g>')


def ic_jug(x, y, s=1.0, fill=None):
    f = f'<path d="M-2.3,0 L2.3,0 L2.1,2.8 L-2.1,2.8 Z" fill="{fill}"/>' if fill else ""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})">{f}<path d="M-2.6,-2.8 L2.6,-2.8 L2.1,2.8 L-2.1,2.8 Z M-2.6,-2.8 L-3.4,-3.4" fill="none" stroke="{INK}" stroke-width="0.35" stroke-linejoin="round"/>'
            f'<path d="M2.4,-1.6 q2,0.2 1.6,2 q-0.3,1 -1.8,1" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')


def ic_timer(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle cx="0" cy="0.4" r="2.6" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>'
            f'<rect x="-0.6" y="-3.2" width="1.2" height="0.9" fill="{INK}"/><path d="M0,0.4 V-1.4" stroke="{CORAL}" stroke-width="0.4"/></g>')


def ic_straw(x, y, s=1.0):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-2.4,2.6 L2.4,-2.6" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/><path d="M-2.4,2.6 L2.4,-2.6" stroke="#7fc4e8" stroke-width="0.7" stroke-linecap="round"/></g>'


def ic_syringe(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3"><rect x="-3.2" y="-0.9" width="5" height="1.8" fill="#ffffff"/>'
            f'<path d="M1.8,0 h1.4 M-3.2,0 h-0.8 M-4,-1.1 v2.2"/></g>')


def ic_film(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-3" y="-2.2" width="6" height="4.4" fill="#cde8f8" stroke="#5a8fb0" stroke-width="0.3"/>'
            f'<rect x="-0.8" y="-1.2" width="1.6" height="2.0" fill="#f4e2a0" stroke="{INK}" stroke-width="0.25"/></g>')


def ic_band(x, y, s=1.0):
    return f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><ellipse cx="0" cy="0" rx="2.8" ry="1.6" fill="none" stroke="#c45c96" stroke-width="0.7"/></g>'


def ic_bridge(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})" stroke="{INK}" stroke-width="0.3" stroke-linejoin="round">'
            f'<path d="M-3.4,1.6 L3.4,1.6 L3.4,2.6 L-3.4,2.6 Z" fill="#eca828"/><path d="M-0.8,1.6 L-0.8,-2.8 L0.8,-2.8 L0.8,1.6 Z" fill="#eca828"/></g>')


def ring(x, y, r=3.2):
    """the coral focus ring: where this step's action happens (page 8 step pictures)"""
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6" stroke-dasharray="1.2 0.7"/>'


def strip0(reason):
    """an empty parts box says none: no new parts in this step"""
    return strip([]) + text(5.8, SH / 2 + 1.35, "none", size=LAB, weight=700)


def strip(items, x=0.2, y=0.4, h=None):
    h = SH - 0.8 if h is None else h
    """the 'parts for this step' strip: icon and xN, stacked down the left edge"""
    n = len(items)
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="11.2" height="{h:.2f}" rx="1" fill="#f6f6f2" stroke="#c9cdd2" stroke-width="0.3"/>'
    step = h / max(n, 1)
    for i, (ic, q) in enumerate(items):
        cy = y + step * (i + 0.5)
        o += ic(x + 3.4, cy, 0.85) + text(x + 7.0, cy + 1.35, f"×{q}", size=LAB, weight=700, anchor="start")
    return o


# ---------------------------------------------------------------- the rig: one pair (yeast pot behind its water pot)
YC = np.array([0.0, 0.0])
WC = np.array([0.0, -S.PITCH])
Y_TURN = 180.0 + S.TURN      # leg up: open side towards the front (towards the water pot), bar turned 27 degrees
W_TURN = S.TURN              # leg down: open side towards the back (towards the yeast pot)
TOP_Y = H + 0.6 + S.Z_TIP    # yeast-pot leg tip
END_W = H + S.BAR_T - S.Z_TIP - S.INFO["TUBE_PEEK"]   # tube end in the water pot, 5 mm past the tip
LINE_W = H + S.BAR_T - S.Z_LINE                       # the water line on the leg-down leg


def tube_path(off=(0, 0), pressed=True, rise=34.0, z_start=None):
    ox, oy = off
    yc, wc = YC + off, WC + off
    pts = [(yc[0], yc[1], H - S.INFO["TUBE_IN_POT"] + 0.5)]
    if pressed:
        pts += [(yc[0], yc[1], z) for z in np.linspace(H - 18, TOP_Y + 2, 12)]
        z0 = TOP_Y + 2
    else:   # loose: out of the collar, bent towards the front, not yet in the leg
        z0 = H + 0.5 + S.COLLAR_H
        pts += [(yc[0], yc[1], z) for z in np.linspace(H - 18, z0, 8)]
        pts += [(yc[0], yc[1] - 4, z0 + 12), (yc[0], yc[1] - 10, z0 + 24)]
        z0 = z0 + 24
        yc = yc + np.array([0, -10.0])
    z1 = H + S.BAR_T + 6
    for th in np.linspace(0, math.pi, 50)[1:]:
        y = (yc[1] + wc[1]) / 2 + (yc[1] - wc[1]) / 2 * math.cos(th)
        z = z0 + (z1 - z0) * th / math.pi + rise * math.sin(th)
        pts.append((wc[0], y, z))
    pts += [(wc[0], wc[1], z) for z in np.linspace(z1, END_W, 12)]
    return pts


def pair(off=(0, 0), water=True, w_tape=True, mix=True, film=True, band=True, y_bridge="on", y_tape=True, pressed=True,
         y_bridge_pose=None, tube=True, wpot=True, ypot=True, w_bridge=True):
    off = np.asarray(off, float)
    objs = []
    yc, wc = YC + off, WC + off
    if ypot:
        objs += S.pot_meshes(tuple(yc), mix=mix)
    if wpot:
        objs += S.pot_meshes(tuple(wc), water=(LINE_W if water else None))
    if film:
        objs += S.film_meshes(tuple(yc), band=band) + S.collar_meshes(tuple(yc))
    poses = {}
    if w_bridge:
        pw = S.bridge_down(tuple(wc), W_TURN)
        objs.append(S.bridge_obj(*pw))
        poses["w"] = pw
        if w_tape:
            objs += S.tape_on_bar_ends(pw, H + S.BAR_T)
    if y_bridge:
        py = y_bridge_pose or S.bridge_up(tuple(yc), Y_TURN)
        objs.append(S.bridge_obj(*py))
        poses["y"] = py
        if y_tape:
            objs += S.tape_on_bar_ends(py, H + 0.6 + S.BAR_T)
    if tube:
        objs.append(S.tube_mesh(tube_path(tuple(off), pressed=pressed)))
    return objs, poses


def tags_for(sc, letter, off=(0, 0), which="both", icon=True, s=1.0):
    """letters on the front of the pots, placed at projected points of the pot walls"""
    off = np.asarray(off, float)
    o = ""
    for c, z in (((WC + off), H * 0.45),) + ((((YC + off), H * 0.62),) if which == "both" else ()):
        x, y = sc.p((c[0] - S.POT_R1 * 0.55, c[1] - S.POT_R1 * 0.75, z))
        o += tag(x, y, letter, s=s, icon=icon)
    return o


def fig(objs, w, h, view=VIEW, box=None, region=None):
    """render objs into the box (x, y, w, h) of a w x h figure; returns (svg body, scene)"""
    bx, by, bw, bh = box or (0, 0, w, h)
    sc = S.Scene(objs, view).fit(bw, bh, pad=0.6, region=region)
    img = sc.image()
    sc.ox += bx
    sc.oy += by
    return f'<g transform="translate({bx:.2f},{by:.2f})">{img}</g>', sc


PICT = (11.8, 0.0, 30.2, SH)


# ================================================================ page 2: the part tile
def bom():
    w, h = 48.0, 18.0
    body, sc = fig([S.bridge_obj(np.eye(3), (0, 0, 0))], w, h, view=(24, -30), box=(0.0, 1.0, 22, 16.5))
    pd = (S.rz(0) @ S.LEG_DOWN, np.zeros(3))
    b2, sc2 = fig([S.bridge_obj(*pd)], w, h, view=(24, -30), box=(21.0, 0.5, 18, 13.0))
    body += b2
    lx, ly = sc2.p(S.bpt(pd, (-6.15, 0, 38.0)))
    body += poly([(lx - 0.6, ly), (lx - 3.0, ly + 2.6)], INK, 0.3) + label(lx - 3.0, ly + 6.2, "line", anchor="end", halo=True)
    body += text(47.6, 16.8, "×6", size=LAB, anchor="end", weight=800)
    save("bom.svg", w, h, body, "The printed part (CAD render): the bridge, a flat bar with one hollow leg, open along one side; drawn "
         "leg up and leg down; a water line ridge near the leg's tip. Times 6.", page=2, kind="bom", parts_in_state=["bridge"],
         parts_drawn=["bridge"], arrows=[], shows_answer=False, hides="nothing: the bare part")


# ================================================================ page 6: guess cards
def card(name, letter, words=None):
    w, h = 50.0, 27.0
    o = f'<rect x="0.4" y="0.4" width="{w - 0.8:.2f}" height="{h - 0.8:.2f}" rx="2.2" fill="#fff8e1" stroke="{INK}" stroke-width="0.5"/>'
    if letter == "same":
        o += tag(13, 10, "A", s=1.5) + text(25, 12.0, "=", size=7.0, weight=800) + tag(37, 10, "B", s=1.5)
        o += label(25, 23.0, "the same", halo=False, weight=800)
        alt = "Guess card 'the same': the tag of pot A (letter A, an empty dish), an equals sign, the tag of pot B (letter B, a sugar cube)."
    else:
        o += tag(25, 11, letter, s=2.2)
        o += (ic_dish(25, 22.5, 2.0) if letter == "A" else ic_cube(25, 21.5, 1.8))
        alt = (f"Guess card {letter}: the letter {letter} on its tag, "
               + ("and an empty dish: pot A gets nothing." if letter == "A" else "and a sugar cube: pot B gets sugar."))
    save(name, w, h, o, alt, page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="no bubbles, no pot drawn: only the letter and what goes in the pot")


def cards():
    card("guess-a.svg", "A")
    card("guess-b.svg", "B")
    card("guess-same.svg", "same")


# ================================================================ page 7: steps 1-12
def step1():
    """press the free end into the leg from the open side; it peeks out 5 mm past the tip. The bridge is held leg up."""
    pose = (S.rz(-60), np.array([0, 0, 0.0]))
    tip = S.bpt(pose, (0, 0, S.Z_TIP + S.INFO["TUBE_PEEK"]))
    L0 = np.array([-62.0, -6.0, -26.0])         # the film lid, lying flat, its collar up
    c0, c1, c2 = L0 + (0, 0, 14), np.array([-12.0, -1.0, -40.0]), np.array([0.0, 0.0, -10.0])
    bez = [tuple((1 - u) ** 2 * c0 + 2 * u * (1 - u) * c1 + u * u * c2) for u in np.linspace(0, 1, 24)]
    pts = [tuple(L0 + (0, 0, -14))] + bez + [S.bpt(pose, (0, 0, z)) for z in np.linspace(-4, S.Z_TIP + S.INFO["TUBE_PEEK"], 14)]
    sq = np.array([(-16, -16, 0), (16, -16, 0), (16, 16, 0), (-16, 16, 0), (0, 0, 0.6)])
    film = S.Obj(S.place(sq, S.rz(18), L0), np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]), S.FILMC, alpha=0.6, oid="film")
    cV, cF = S.surf_rev([(S.TUBE_R, 14), (S.COLLAR_R, 14), (S.COLLAR_R, 0.5)], n=32)
    collar = S.Obj(S.place(cV, np.eye(3), L0), cF, S.TAPEC, oid="collar")
    objs = [S.bridge_obj(*pose), S.tube_mesh(pts), film, collar]
    body, sc = fig(objs, SW, SH, view=(22, -20), box=(11.8, 3.2, 30.0, SH - 3.2))
    m = sc.p(S.bpt(pose, (0, 5.0, 31.5)))
    body += arrow(m[0] + 6.0, m[1] + 3.0, m[0] + 0.6, m[1] + 0.2, w=0.6, hs=1.8)
    te = sc.p(tip)
    body += label(te[0] - 1.4, te[1] + 0.6, "free end", anchor="end")
    body += label(te[0] + 1.6, te[1] + 1.4, "5 mm", anchor="start")
    fl = sc.p(tuple(L0))
    body += label(fl[0] + 1.0, SH - 0.5, "film lid", anchor="start")
    body = strip([(ic_bridge, 1), (ic_tube, 1)]) + body
    save("step-1.svg", SW, SH, body, "Step 1 (CAD render): a bridge held leg up; the tube's free end is pressed into the leg from its open "
         "side (arrow) and peeks out 5 mm past the tip; the tube's other end has the film lid. Parts: bridge x1, tube x1.",
         page=7, kind="build", step="1", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "bridge", "qty": 1}, {"id": "tube", "qty": 1}],
         arrows=[{"target": "bridge.mouth_grip", "tip_gap_mm": gap((m[0] + 0.6, m[1]), m)}], shows_answer=False, hides="no yeast yet")


def water_pot_scene(stage):
    """steps 2-4: one water pot; stage 2 bridge above the pot, 3 taped, 4 water in"""
    objs = S.pot_meshes(tuple(WC), water=(LINE_W if stage >= 4 else None))
    pw = S.bridge_down(tuple(WC), W_TURN)
    lift = 26.0 if stage == 2 else 0.0
    R, t = pw
    pw2 = (R, t + np.array([0, 0, lift]))
    objs.append(S.bridge_obj(*pw2))
    if stage >= 3:
        objs += S.tape_on_bar_ends(pw2, H + S.BAR_T)
    top = H + S.BAR_T + lift
    pts = [(WC[0], WC[1] + 60, top + 40), (WC[0], WC[1] + 30, top + 32), (WC[0], WC[1] + 6, top + 14)] + \
          [(WC[0], WC[1], z) for z in np.linspace(top + 6, END_W + lift, 14)]
    objs.append(S.tube_mesh(pts))
    return objs, pw2


def step2():
    objs, pw = water_pot_scene(2)
    body, sc = fig(objs, SW, SH, view=(38, -28), box=PICT)
    a = sc.p(S.bpt(pw, (-40, -2, 0)))
    b = sc.p((WC[0] - 33, WC[1], H + 2))
    tgt = sc.p(S.bpt(S.bridge_down(tuple(WC), W_TURN), (-40, -2, 0)))
    body += arrow(a[0], a[1] - 0.5, tgt[0], tgt[1], w=0.6, hs=1.8)
    body += label(PICT[0] + PICT[2] - 0.5, 4.0, "27°–45°", anchor="end")
    body = strip([(ic_pot, 1)]) + body
    save("step-2.svg", SW, SH, body, "Step 2 (CAD render): the bridge with its tube is laid leg down across an empty pot (arrow down), its bar "
         "turned slantwise, 27 to 45 degrees (about 45 with 9 cm pots). This is a water pot. Parts: pot x1.", page=7, kind="build", step="2",
         parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "pot", "qty": 1}],
         arrows=[{"target": "bridge.bar_end_left", "tip_gap_mm": 0.0}], shows_answer=False, hides="no yeast yet")


def step3():
    objs, pw = water_pot_scene(3)
    body, sc = fig(objs, SW, SH, view=(38, -28), box=PICT)
    e1 = sc.p(S.bpt(pw, (-51, -2, -S.BAR_T)))
    e2 = sc.p(S.bpt(pw, (51, -2, -S.BAR_T)))
    body += arrow(e1[0] - 1.0, e1[1] - 5.0, e1[0], e1[1] - 0.6, w=0.55, hs=1.6) + arrow(e2[0] + 1.0, e2[1] - 5.0, e2[0], e2[1] - 0.6, w=0.55, hs=1.6)
    c = sc.p(S.bpt(pw, (14, -2, -S.BAR_T)))
    body += hand(c[0] + 0.6, c[1] + 0.3, 0.3, ang=-60, press=True)
    body = strip([(ic_tape, 2)]) + body
    save("step-3.svg", SW, SH, body, "Step 3 (CAD render): a hand holds the bar still; a strip of tape goes over each bar end onto the pot "
         "(two arrows). The pot is still empty. Parts: tape x2.", page=7, kind="build", step="3", parts_in_state=["bridge"],
         parts_drawn=["bridge"], new_parts=[{"id": "tape", "qty": 2}],
         arrows=[{"target": "bridge.bar_end_left", "tip_gap_mm": 0.6}, {"target": "bridge.bar_end_right", "tip_gap_mm": 0.6}],
         shows_answer=False, hides="no yeast yet")


def step4():
    objs, pw = water_pot_scene(4)
    body, sc = fig(objs, SW, SH, view=(58, -28), box=(11.8, 0, 19.0, SH))
    ln = sc.p(S.bpt(pw, (6.15, 0, S.Z_LINE)))
    # zoom: the leg's open side seen from above, the water at the ridge
    z = (f'<rect x="31" y="0" width="12" height="18" fill="#ffffff"/>'
         f'<rect x="33.2" y="2" width="5.6" height="15" fill="#eca828" stroke="{INK}" stroke-width="0.35"/>'
         f'<rect x="34.8" y="2" width="2.4" height="15" fill="#f6f6f2" stroke="{INK}" stroke-width="0.25"/>'
         f'<rect x="32.2" y="9.2" width="7.6" height="1.2" fill="#d38f12" stroke="{INK}" stroke-width="0.25"/>'
         f'<rect x="31" y="9.8" width="11" height="8" fill="#96c8ee" fill-opacity="0.6"/>')
    body += zoom(36.2, 8.4, 5.4, z, src=ln, uid="z4")
    body += label(36.2, 17.4, "line", halo=True)
    j = sc.p((WC[0] + 30, WC[1] - 10, H + 30))
    body += ic_jug(j[0] - 1, j[1] - 3.5, 0.9, fill="#96c8ee") + arrow(j[0] + 1.5, j[1] - 1.0, ln[0] + 1.2, ln[1] - 0.9, w=0.5, hs=1.5)
    body = strip([(ic_drop, 1)]) + body
    save("step-4.svg", SW, SH, body, "Step 4 (CAD render, from above): cold water is poured into the water pot up to the ridge on the leg; a "
         "round close-up shows the leg's open side from above with the water at the line. Parts: cold water.", page=7, kind="build",
         step="4", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "cold water", "qty": 1}],
         arrows=[{"target": "bridge.water_line_right", "tip_gap_mm": gap((ln[0] + 1.2, ln[1] - 0.9), ln)}], shows_answer=False, hides="no yeast yet")


def step5():
    objs, _ = pair(mix=False, film=False, y_bridge=None, tube=True, pressed=False)
    objs = [o for o in objs if o.oid != "tube"]
    objs.append(S.tube_mesh([(WC[0], WC[1] + 30, H + 40), (WC[0], WC[1] + 8, H + 20)] + [(WC[0], WC[1], z) for z in np.linspace(H + 9, END_W, 12)]))
    body, sc = fig(objs, SW, SH, view=VIEW, box=PICT)
    body += tags_for(sc, "A", s=1.0)
    tx, ty = sc.p((YC[0] - S.POT_R1 * 0.55, YC[1] - S.POT_R1 * 0.75, H * 0.62))
    body += arrow(tx - 9.0, ty - 5.0, tx - 4.4, ty - 1.4, w=0.5, hs=1.4)
    body = strip([(lambda x, y, s: tag(x, y, "A", s=1.0, icon=False), 2)]) + body
    save("step-5.svg", SW, SH, body, "Step 5 (CAD render): a pair of pots that touch: the water pot with its bridge in front, the empty "
         "yeast pot behind. Both carry the same tag: letter A and an empty dish. Parts: letter tags x2.", page=7, kind="build", step="5",
         parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "letter tag", "qty": 2}],
         no_arrow_reason="the tags are the change; each sits on its pot", arrows=[{"target": "pot A, front", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="no yeast yet")


def yeast_pots(letters=("A", "B"), mix=False):
    objs = []
    for i, L in enumerate(letters):
        objs += S.pot_meshes((i * (S.PITCH + 4), 0.0), mix=mix)
    return objs


def ytags(sc, letters, z=H * 0.5, icon=True, s=1.0):
    o = ""
    for i, L in enumerate(letters):
        x, y = sc.p((i * (S.PITCH + 4) - S.POT_R1 * 0.45, -S.POT_R1 * 0.85, z))
        o += tag(x, y, L, s=s, icon=icon)
    return o


def step6():
    body, sc = fig(yeast_pots(), SW, SH, view=(30, -20), box=(11.8, 4.0, 30.2, SH - 4.0))
    body += ytags(sc, ("A", "B"))
    tb = sc.p((S.PITCH + 4, 0, H + 6))
    body += (f'<g transform="translate({tb[0] + 4.0:.2f},{tb[1] - 4.6:.2f}) rotate(35)">{ic_cap(0, 0, 0.9)}</g>'
             + arrow(tb[0] + 2.0, tb[1] - 3.6, tb[0] + 0.3, tb[1] - 0.6, w=0.55, hs=1.5))
    body += f'<path d="M{tb[0] + 0.6:.2f},{tb[1] - 4.4:.2f} l-0.5,1.4 m0.9,-0.6 l-0.3,1.2" stroke="{INK}" stroke-width="0.3"/>'
    body = strip([(ic_cap, 1), (ic_cube, 1)]) + body
    save("step-6.svg", SW, SH, body, "Step 6: two yeast pots with their tags (A with an empty dish, B with a sugar cube); one level bottle cap "
         "of sugar is tipped into pot B (arrow). Pot A stays empty. Parts: bottle cap x1, sugar.", page=7, kind="build", step="6",
         parts_in_state=[], parts_drawn=[], new_parts=[{"id": "bottle cap", "qty": 1}, {"id": "sugar", "qty": 1}],
         arrows=[{"target": "yeast pot B", "tip_gap_mm": 0.6}], shows_answer=False, hides="no yeast yet")


def jug(x, y, s=1.0, fill=None, level=0.45):
    """the measuring jug, x, y = bottom centre"""
    w, h = 12 * s, 13 * s
    f = (f'<path d="M{x - w / 2 + 0.6 * s:.2f},{y - h * level:.2f} L{x + w / 2 - 0.6 * s:.2f},{y - h * level:.2f} L{x + w / 2 - 0.8 * s:.2f},{y:.2f} L{x - w / 2 + 0.8 * s:.2f},{y:.2f} Z" '
         f'fill="{fill}" fill-opacity="0.85"/>') if fill else ""
    return (f + f'<path d="M{x - w / 2:.2f},{y - h:.2f} L{x + w / 2:.2f},{y - h:.2f} L{x + w / 2 - 0.8 * s:.2f},{y:.2f} L{x - w / 2 + 0.8 * s:.2f},{y:.2f} Z" '
            f'fill="none" stroke="{INK}" stroke-width="0.4"/><path d="M{x - w / 2:.2f},{y - h:.2f} l-1.4,-1" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{x + w / 2:.2f},{y - h * 0.8:.2f} q3.4,0.6 2.6,4.2 q-0.6,2 -3.2,2" fill="none" stroke="{INK}" stroke-width="0.45"/>'
            + "".join(f'<path d="M{x - w / 2 + 1.2 * s:.2f},{y - h * k / 4:.2f} h{2.2 * s:.2f}" stroke="{MIST}" stroke-width="0.3"/>' for k in (1, 2, 3)))


def step7():
    body0 = strip([(ic_packet, 1), (ic_jug, 1), (ic_drop, 1)])
    body = ''
    body += jug(27, 17.2, 1.0, fill="#cfe2ef", level=0.5)
    body += (f'<g transform="translate(21.5,5.2) rotate(-40)">{ic_packet(0, 0, 1.1)}</g>'
             + "".join(f'<circle cx="{23.6 + i * 0.6:.2f}" cy="{7.6 + i * 1.0:.2f}" r="0.35" fill="#a98a5a"/>' for i in range(3))
             + arrow(24.0, 7.2, 26.0, 9.6, w=0.5, hs=1.4))
    body += hand(18.2, 3.2, 0.3, ang=200)
    body += ic_drop(38.0, 3.6, 0.95, col="#f3b8a8") + arrow(36.4, 5.6, 32.6, 8.6, w=0.5, hs=1.4)
    body += label(41.6, 11.4, "100 ml", anchor="end", halo=True)
    body = body0 + f'<g transform="translate(0,2.2)">{body}</g>'
    save("step-7.svg", SW, SH, body, "Step 7: a grown-up's hand tips the opened yeast packet into the empty measuring jug, and 100 ml of warm "
         "tap water goes in (arrows). Parts: yeast packet x1, jug x1, warm water.", page=7, kind="build", step="7",
         parts_in_state=[], parts_drawn=[], new_parts=[{"id": "yeast", "qty": 1}, {"id": "jug", "qty": 1}, {"id": "warm water", "qty": 1}],
         arrows=[{"target": "jug", "tip_gap_mm": 0.8}], shows_answer=False, hides="nothing happens yet")


def step8():
    body0 = strip([(ic_timer, 1)])
    body = ''
    body += (f'<g transform="translate(27,10)"><circle cx="0" cy="0.6" r="6.6" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             f'<rect x="-1.6" y="-7.8" width="3.2" height="2" fill="{INK}"/>'
             + "".join(f'<path d="M{5.4 * math.sin(math.radians(a)):.2f},{0.6 - 5.4 * math.cos(math.radians(a)):.2f} L{6.2 * math.sin(math.radians(a)):.2f},{0.6 - 6.2 * math.cos(math.radians(a)):.2f}" stroke="{INK}" stroke-width="0.35"/>' for a in range(0, 360, 30))
             + f'<path d="M0,0.6 V-4.2" stroke="{CORAL}" stroke-width="0.6"/>' + text(0, 3.9, "0", size=LAB, weight=800) + "</g>")
    body += finger(27.0, 3.0, 0.32, ang=-62)
    body += curved(35.2, 4.0, 35.8, 14.0, bend=-0.4, w=0.6, hs=1.8)
    body = body0 + f'<g transform="translate(0,2.2)">{body}</g>'
    save("step-8.svg", SW, SH, body, "Step 8: a finger presses the start button on top of the timer, which shows 0; a curved arrow shows it "
         "starts to count. Parts: timer x1.", page=7, kind="build", step="8", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "timer", "qty": 1}], arrows=[{"target": "timer button", "tip_gap_mm": 0.3}], shows_answer=False,
         hides="nothing happens yet")


def step9():
    body0 = strip([(ic_straw, 1)])
    body = ''
    body += jug(27, 17.2, 1.0, fill="#d9c49c", level=0.5)
    body += f'<path d="M29,12.8 L35,1.4" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/><path d="M29,12.8 L35,1.4" stroke="#7fc4e8" stroke-width="0.9" stroke-linecap="round"/>'
    body += curved(21.5, 11.0, 31.5, 11.6, bend=0.35, w=0.6, hs=1.8)
    body += hand(36.4, 2.6, 0.36, ang=-30)
    body = body0 + f'<g transform="translate(0,2.2)">{body}</g>'
    save("step-9.svg", SW, SH, body, "Step 9: a straw stirs the yeast and warm water in the jug round and round (curved arrow) until no lumps "
         "are left: the yeast mix. Parts: straw x1.", page=7, kind="build", step="9", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "straw", "qty": 1}], arrows=[{"target": "jug", "tip_gap_mm": 0.5}], shows_answer=False, hides="nothing happens yet")


def syringe(x, y, ang=0.0, s=1.0, fill=0.0, line=True):
    """a 10 ml syringe, x, y = its tip; along ang (deg, svg); fill = part filled with yeast mix (0..1)"""
    o = f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s})" stroke="{INK}" stroke-width="0.3">'
    o += '<path d="M0,0 h1.6" stroke-width="0.6"/>'
    o += f'<rect x="1.6" y="-1.6" width="12" height="3.2" fill="#ffffff"/>'
    if fill:
        o += f'<rect x="1.6" y="-1.6" width="{12 * fill:.2f}" height="3.2" fill="#d9c49c" stroke="none"/>'
    o += f'<rect x="1.6" y="-1.6" width="12" height="3.2" fill="none"/>'
    o += "".join(f'<path d="M{1.6 + 1.2 * k:.2f},-1.6 v{0.8 if k % 5 else 1.4}"/>' for k in range(1, 10))
    if line:
        o += f'<path d="M13.6,-1.6 v3.2" stroke="{CORAL}" stroke-width="0.6"/>'
    o += f'<path d="M{1.6 + 12 * max(fill, 0.08):.2f},0 H17.4 M17.4,-1.8 v3.6 M13.6,-2.4 v4.8" stroke-width="0.5"/></g>'
    return o


def step10():
    body0 = strip([(ic_syringe, 1)])
    body = ''
    body += jug(22, 17.2, 1.0, fill="#d9c49c", level=0.5)
    body += syringe(23.0, 13.0, ang=-65, s=0.95, fill=1.0)
    body += arrow(31.0, 4.0, 34.0, -0.4 + 1.2, w=0.6, hs=1.8)
    tip = (23.0 + math.cos(math.radians(-65)) * 13.6 * 0.95, 13.0 + math.sin(math.radians(-65)) * 13.6 * 0.95)
    body += label(36.0, 9.0, "10", halo=False) + poly([(34.4, 8.0), (tip[0] + 0.8, tip[1] + 0.4)], INK, 0.3)
    body = body0 + f'<g transform="translate(0,2.2)">{body}</g>'
    save("step-10.svg", SW, SH, body, "Step 10: the syringe's tip in the yeast mix in the jug; the plunger is pulled up (arrow) until the "
         "mix reaches the 10 line. One fill. Parts: syringe x1.", page=7, kind="build", step="10", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "syringe", "qty": 1}], arrows=[{"target": "plunger", "tip_gap_mm": 0.4}], shows_answer=False, hides="nothing happens yet")


def step11():
    body, sc = fig(yeast_pots(), SW, SH, view=(30, -20), box=(11.8, 4.0, 30.2, SH - 4.0))
    body += ytags(sc, ("A", "B"))
    t = sc.p((0, 0, H + 4))
    body += syringe(t[0], t[1] - 0.6, ang=-90, s=0.8, fill=1.0, line=False)
    body += arrow(t[0] + 3.0, t[1] - 10.0, t[0] + 3.0, t[1] - 5.0, w=0.5, hs=1.5)
    body += label(t[0] - 2.0, 6.0, "×3", anchor="end", halo=True)
    tb = sc.p((S.PITCH + 4, 0, H + 4))
    body += label(tb[0], tb[1] - 1.6, "×3", halo=True)
    body = strip([(ic_jug, 1)], ) + body
    save("step-11.svg", SW, SH, body, "Step 11: the syringe gives yeast pot A 3 fills of yeast mix (arrow down); pot B gets 3 fills too. "
         "No other new parts: the yeast mix from the jug.", page=7, kind="build", step="11", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "yeast mix", "qty": 3}], arrows=[{"target": "yeast pot A", "tip_gap_mm": 0.6}], shows_answer=False,
         hides="the mix lies flat in both pots: no foam")


def step12():
    body, sc = fig(yeast_pots(mix=True), SW, SH, view=(40, -20), box=(11.8, 3.0, 30.2, SH - 3.0))
    body += ytags(sc, ("A", "B"), z=H * 0.45)
    t = sc.p((0, 0, 8))
    top = sc.p((10, 8, H + 30))
    body += f'<path d="M{t[0]:.2f},{t[1]:.2f} L{top[0]:.2f},{top[1]:.2f}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/><path d="M{t[0]:.2f},{t[1]:.2f} L{top[0]:.2f},{top[1]:.2f}" stroke="#7fc4e8" stroke-width="0.8" stroke-linecap="round"/>'
    c = sc.p((0, 0, H))
    body += curved(c[0] - 4.0, c[1] + 0.4, c[0] + 4.0, c[1] + 0.6, bend=0.35, w=0.55, hs=1.6)
    body += label(top[0] - 1.6, top[1] + 4.0, "×10", anchor="end", halo=True)
    body = strip([(ic_straw, 2)]) + body
    save("step-12.svg", SW, SH, body, "Step 12: a straw stirs the yeast mix in yeast pot A 10 times (curved arrow), then it comes out; pot B "
         "has its own straw. The mix lies flat. Parts: one straw for each pot.", page=7, kind="build", step="12", parts_in_state=[],
         parts_drawn=[], new_parts=[{"id": "straw", "qty": 2}], arrows=[{"target": "yeast pot A", "tip_gap_mm": 0.4}], shows_answer=False,
         hides="the mix lies flat: no foam")


# ================================================================ page 8: steps 13-20 (one pair, pot A)
def ystate(stage):
    """yeast pot A behind its finished water pot; stage 13 lid lowered, 14 band, 15 bridge from the side, 16 turned,
    17 taped, 18 tube pressed in"""
    film = stage >= 13
    objs = S.pot_meshes(tuple(YC), mix=True) + S.pot_meshes(tuple(WC), water=LINE_W)
    pw = S.bridge_down(tuple(WC), W_TURN)
    objs.append(S.bridge_obj(*pw))
    objs += S.tape_on_bar_ends(pw, H + S.BAR_T)
    lift = 22.0 if stage == 13 else 0.0
    fl = S.film_meshes(tuple(YC), band=stage >= 14) + S.collar_meshes(tuple(YC))
    for o in fl:
        o.V = o.V + np.array([0, 0, lift])
    objs += fl
    py = None
    if stage >= 15:
        if stage == 15:
            R, t = S.bridge_up(tuple(YC), 180.0)
            py = (R, t + np.array([0, 30.0, 0]))
        elif stage == 16:
            py = S.bridge_up(tuple(YC), Y_TURN)
        else:
            py = S.bridge_up(tuple(YC), Y_TURN)
        objs.append(S.bridge_obj(*py))
        if stage >= 17:
            objs += S.tape_on_bar_ends(py, H + 0.6 + S.BAR_T)
    pts = tube_path(pressed=stage >= 18)
    if lift:
        pts = [(x, y, z + lift * min(1.0, max(0.0, (y - (YC[1] - 30.0)) / 20.0))) for x, y, z in pts]
    objs.append(S.tube_mesh(pts))
    return objs, py


def tagA(sc):
    o = ""
    for c in (WC, YC):
        x, y = sc.p((c[0] - S.POT_R0 * 0.9, c[1], H * 0.32))
        o += tag(x, y, "A", s=1.0, icon=False)
    return o


V8 = (34, -40)


def step13():
    objs, _ = ystate(13)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    a = sc.p((YC[0] - S.POT_R1 - 3, YC[1], H + 24))
    b = sc.p((YC[0] - S.POT_R1 - 3, YC[1], H + 2))
    body += arrow(a[0], a[1], b[0], b[1], w=0.7, hs=1.8)
    lr = sc.p((YC[0], YC[1], H + 22))
    body += ring(lr[0], lr[1], 4.2)
    body = strip([(ic_film, 1)]) + body
    save("step-13.svg", SW, SH, body, "Step 13 (CAD render): the film lid is lowered onto yeast pot A (arrow down); the tube's short open end "
         "goes down inside the pot, the taped collar stays above the film; the tube runs on to the water pot A in front. Parts: film lid x1.",
         page=8, kind="build", step="13", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "film lid", "qty": 1}],
         arrows=[{"target": "pot A rim", "tip_gap_mm": 0.0}], shows_answer=False, hides="film lid flat, no foam, no bubbles")


def step14():
    objs, _ = ystate(14)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    l = sc.p((YC[0] - S.POT_R1 - 3, YC[1], H - 10))
    r = sc.p((YC[0] + S.POT_R1 + 3, YC[1], H - 10))
    body += hand(l[0] - 1.0, l[1] + 0.5, 0.36, ang=180) + hand(r[0] + 1.0, r[1] + 0.5, 0.36, ang=0)
    body += arrow(l[0] + 1.6, l[1] - 3.2, l[0] + 0.2, l[1] - 0.6, w=0.5, hs=1.4) + arrow(r[0] - 1.6, r[1] - 3.2, r[0] - 0.2, r[1] - 0.6, w=0.5, hs=1.4)
    bc = sc.p((YC[0], YC[1], H - 10))
    body += curved(l[0] + 1.0, l[1] + 2.4, r[0] - 1.0, r[1] + 2.4, bend=-0.25, w=0.6, hs=1.6, colour=CORAL)
    body = strip([(ic_band, 1)]) + body
    save("step-14.svg", SW, SH, body, "Step 14 (CAD render): a grown-up's two hands slip a stretched rubber band round the film on the pot's "
         "side (arrows). Parts: rubber band x1.", page=8, kind="build", step="14", parts_in_state=["bridge"], parts_drawn=["bridge"],
         new_parts=[{"id": "rubber band", "qty": 1}], arrows=[{"target": "film lid skirt", "tip_gap_mm": 0.6}], shows_answer=False,
         hides="film lid flat, no foam, no bubbles")


def step15():
    objs, py = ystate(15)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    a = sc.p(S.bpt(py, (0, -22, 12)))
    m = sc.p(S.bpt(py, (0, 5.0, 11.5)))
    tgt = sc.p((YC[0], YC[1] + 6, H + 12))
    body += arrow(a[0], a[1], tgt[0], tgt[1], w=0.7, hs=1.8)
    body += ring(tgt[0], tgt[1], 3.6)
    body = strip([(ic_bridge, 1)]) + body
    save("step-15.svg", SW, SH, body, "Step 15 (CAD render): a bridge, leg up, slides in from the back towards the tube (arrow), its leg's "
         "open side facing the tube; the wide lower part of the leg goes round the taped collar. Parts: bridge x1.", page=8, kind="build",
         step="15", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "bridge", "qty": 1}],
         arrows=[{"target": "collar on pot A", "tip_gap_mm": gap(tgt, sc.p((YC[0], YC[1] + 5.5, H + 12)))}], shows_answer=False,
         hides="film lid flat, no foam, no bubbles")


def step16():
    objs, py = ystate(16)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    e0 = sc.p(S.bpt(S.bridge_up(tuple(YC), 180.0), (-50, -2, 4)))
    e1 = sc.p(S.bpt(py, (-50, -2, 4)))
    body += curved(e0[0], e0[1] - 1.5, e1[0], e1[1] - 0.6, bend=0.3, w=0.55, hs=1.6)
    body += ring(e1[0], e1[1], 3.4)
    body += label(PICT[0] + PICT[2] - 0.5, 4.0, "27°–45°", anchor="end")
    body = strip0("turn") + body
    save("step-16.svg", SW, SH, body, "Step 16 (CAD render): the bar is turned a little (curved arrow) so it lies slantwise like the water "
         "pot's bar, flat on the film and across the rim at both ends. No new parts.", page=8, kind="build", step="16",
         parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[], no_new_parts_reason="the bar is only turned",
         arrows=[{"target": "bridge.bar_end_left", "tip_gap_mm": 0.6}], shows_answer=False, hides="film lid flat, no foam, no bubbles")


def step17():
    objs, py = ystate(17)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    e1 = sc.p(S.bpt(py, (-51, -2, S.BAR_T)))
    e2 = sc.p(S.bpt(py, (51, -2, S.BAR_T)))
    body += arrow(e1[0] - 0.5, e1[1] - 4.5, e1[0], e1[1] - 0.6, w=0.5, hs=1.5) + arrow(e2[0] + 0.5, e2[1] - 4.5, e2[0], e2[1] - 0.6, w=0.5, hs=1.5)
    body += ring(e1[0], e1[1], 2.4) + ring(e2[0], e2[1], 2.4)
    body = strip([(ic_tape, 2)]) + body
    save("step-17.svg", SW, SH, body, "Step 17 (CAD render): both ends of the yeast pot's bar are taped to the pot (two arrows). Parts: tape x2.",
         page=8, kind="build", step="17", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[{"id": "tape", "qty": 2}],
         arrows=[{"target": "bridge.bar_end_left", "tip_gap_mm": 0.6}, {"target": "bridge.bar_end_right", "tip_gap_mm": 0.6}],
         shows_answer=False, hides="film lid flat, no foam, no bubbles")


def step18():
    objs, py = ystate(18)
    body, sc = fig(objs, SW, SH, view=V8, box=PICT)
    body += tagA(sc)
    m = sc.p(S.bpt(py, (0, 5.0, 31.5)))
    o_ = sc.p(S.bpt(py, (0, 18.0, 31.5)))
    body += arrow(o_[0] - 3.5, o_[1] + 1.0, m[0] - 0.5, m[1] + 0.2, w=0.55, hs=1.6)
    bk = sc.p(S.bpt(py, (0, -14.0, 30.0)))
    body += hand(bk[0] - 1.6, bk[1] - 0.4, 0.24, ang=200)
    pt = sc.p((YC[0] - S.POT_R1 - 1, YC[1], H * 0.45))
    body += hand(pt[0] - 0.6, pt[1], 0.26, ang=180)
    body += ring(m[0], m[1], 3.0)
    body = strip0("press") + body
    save("step-18.svg", SW, SH, body, "Step 18 (CAD render): a grown-up's hand holds the pot; another hand is behind the leg; the tube is pressed "
         "into the leg from its open side (arrow). The tube now runs up the leg, over and down into the water pot. No new parts.",
         page=8, kind="build", step="18", parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[], no_new_parts_reason="the tube is pressed in",
         arrows=[{"target": "bridge.mouth_grip", "tip_gap_mm": gap((m[0] - 0.5, m[1] + 0.2), m)}], shows_answer=False,
         hides="film lid flat, no foam, no bubbles")


def step19():
    objs = []
    for i in range(2):
        o, _ = pair(off=(i * (S.PITCH + 6), 0))
        objs += o
    body, sc = fig(objs, SW, SH, view=(30, -30), box=(11.8, 2.0, 30.2, SH - 2.0))
    body += tags_for(sc, "A", off=(0, 0), s=1.0, icon=False) + tags_for(sc, "B", off=(S.PITCH + 6, 0), s=1.0, icon=False)
    a = sc.p((S.PITCH + 6, 0, TOP_Y + 30))
    b = sc.p((S.PITCH + 6, 0, TOP_Y + 6))
    body += arrow(a[0], max(a[1], 1.0), b[0], b[1], w=0.5, hs=1.5)
    body = strip([(ic_film, 1), (ic_band, 1), (ic_bridge, 1)]) + body
    save("step-19.svg", SW, SH, body, "Step 19 (CAD render): pairs A and B, each yeast pot touching its water pot, each with a film lid, rubber "
         "band, bridge and tube; every bar lies slantwise, all the same way. 9-12 adds pair C. Parts for each more yeast pot: film lid, "
         "rubber band, bridge.", page=8, kind="build", step="19", parts_in_state=["bridge"], parts_drawn=["bridge"],
         new_parts=[{"id": "film lid", "qty": 1}, {"id": "rubber band", "qty": 1}, {"id": "bridge", "qty": 1}],
         arrows=[{"target": "pot B leg", "tip_gap_mm": 0.5}], shows_answer=False, hides="film lids flat, no bubbles drawn")


def bubbles(x, y, n=3, s=1.0):
    return "".join(f'<circle cx="{x + (0.9 if k % 2 else -0.8) * s:.2f}" cy="{y - (1.4 + 1.8 * k) * s:.2f}" r="{(0.75 - 0.08 * k) * s:.2f}" '
                   f'fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>' for k in range(n))


def step20():
    objs, py = pair()
    body, sc = fig(objs, SW, SH, view=V8, box=(11.8, 0, 22.0, SH))
    f = sc.p((YC[0] - 20, YC[1] + 10, H + 0.6))
    body += finger(f[0], f[1], 0.26, ang=-120)
    e = sc.p((WC[0], WC[1], END_W))
    inner = (f'<rect x="30" y="0" width="14" height="18" fill="#cfe6f7"/>'
             f'<rect x="35.3" y="0" width="2.4" height="9.6" fill="#ececE4" stroke="{INK}" stroke-width="0.3"/>'
             f'<ellipse cx="36.5" cy="9.6" rx="1.2" ry="0.4" fill="#59636e"/>' + bubbles(36.5, 8.6, 3, 1.0).replace("cy=\"", "cy=\"") )
    # bubbles rise from the tube's end: drawn above the end inside the zoom
    inner = (f'<rect x="30" y="0" width="14" height="18" fill="#cfe6f7"/>'
             f'<rect x="35.3" y="0" width="2.4" height="11.0" fill="#ececE4" stroke="{INK}" stroke-width="0.3"/>'
             f'<ellipse cx="36.5" cy="11.0" rx="1.2" ry="0.4" fill="#59636e"/>'
             f'<circle cx="38.6" cy="8.0" r="0.8" fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>'
             f'<circle cx="39.6" cy="5.0" r="0.7" fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>'
             f'<circle cx="38.8" cy="2.4" r="0.6" fill="#ffffff" stroke="{SKY}" stroke-width="0.3"/>')
    body += zoom(36.4, 9.0, 5.4, inner, src=e, uid="z20")
    body = strip0("check") + body
    save("step-20.svg", SW, SH, body, "Step 20 (CAD render): one finger presses the film lid gently; a round close-up at the tube's end in "
         "the water pot shows a few bubbles coming out. The same picture for every pot: no letter.", page=8, kind="build", step="20",
         parts_in_state=["bridge"], parts_drawn=["bridge"], new_parts=[], no_new_parts_reason="a check: press and look",
         arrows=[{"target": "film lid", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="no letter on the pots; the few bubbles are the press check, the same for every pot")


# ================================================================ page 9: counting (bubbles hidden)
def count():
    w, h = 24.0, 28.0
    objs = S.pot_meshes(tuple(WC), water=LINE_W)
    pw = S.bridge_down(tuple(WC), W_TURN)
    objs.append(S.bridge_obj(*pw))
    objs += S.tape_on_bar_ends(pw, H + S.BAR_T)
    objs.append(S.tube_mesh([(WC[0], WC[1] + 40, H + 30), (WC[0], WC[1] + 8, H + 14)] + [(WC[0], WC[1], z) for z in np.linspace(H + 8, END_W, 12)]))
    body, sc = fig(objs, w, h, view=(62, -28), box=(0, 9.0, 24.0, 19.0))
    e = sc.p((WC[0], WC[1], END_W))
    body += (f'<g transform="translate({e[0]:.2f},{e[1] - 3.0:.2f})"><rect x="-3.2" y="-3.4" width="6.4" height="6.4" rx="1" fill="#fff8e1" stroke="{INK}" stroke-width="0.4"/>'
             + text(0, 1.6, "?", size=5.0, weight=800) + "</g>")
    body += (f'<g transform="translate(6,4.6)"><path d="M-4.6,0 Q0,-3.6 4.6,0 Q0,3.6 -4.6,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
             f'<circle cx="0" cy="0" r="1.6" fill="{SKY}"/><circle cx="0" cy="0" r="0.7" fill="{INK}"/></g>')
    body += poly([(6, 7.6), (e[0] - 1.0, e[1] - 6.6)], INK, 0.3, dash="1 0.8")
    body += (f'<g transform="translate(18.6,4.6)"><circle cx="0" cy="0.3" r="3.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
             f'<rect x="-0.8" y="-4.4" width="1.6" height="0.9" fill="{INK}"/><path d="M0,0.3 L2.0,-1.8" stroke="{CORAL}" stroke-width="0.5"/></g>')
    save("count.svg", w, h, body, "Counting (CAD render, from above): an eye looks down at the end of the tube in a water pot; a timer runs "
         "beside it. The bubbles are hidden under a question mark; no letter on the pot.", page=9, kind="try", step="21",
         parts_in_state=["bridge"], parts_drawn=["bridge"], arrows=[], shows_answer=False,
         hides="the bubbles are covered by a question mark; the pot has no letter")


# ================================================================ page 9: steps 21-25 (small pictures, bubbles never shown)
TW, TH = 29.0, 12.0      # fits the narrowest of the five step columns on page 9


def p9_eye(x, y):
    return (f'<g transform="translate({x:.2f},{y:.2f})"><path d="M-3.4,0 Q0,-2.6 3.4,0 Q0,2.6 -3.4,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<circle cx="0" cy="0" r="1.2" fill="{SKY}"/><circle cx="0" cy="0" r="0.5" fill="{INK}"/></g>')


def p9_timer(x, y, txt):
    return (f'<g transform="translate({x:.2f},{y:.2f})"><circle cx="0" cy="0" r="4.3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="-0.8" y="-5.3" width="1.6" height="0.9" fill="{INK}"/></g>' + text(x, y + 1.4, txt, size=LAB, weight=800))


def p9_pot(x, y, film=True):
    o = f'<path d="M{x - 3.6:.2f},{y - 3.6:.2f} L{x - 2.9:.2f},{y + 3.6:.2f} H{x + 2.9:.2f} L{x + 3.6:.2f},{y - 3.6:.2f} Z" fill="#eef0f2" stroke="{INK}" stroke-width="0.45"/>'
    if film:
        o += f'<path d="M{x - 4.0:.2f},{y - 3.6:.2f} H{x + 4.0:.2f}" stroke="{SKY}" stroke-width="0.7"/>'
    return o


def p9_wpot(x, y, bubble=None):
    """a water pot from the side: water, the tube coming in from above, its end under water; one bubble leaving it, numbered"""
    tube = f'M{x + 4.6:.2f},{y - 6.4:.2f} Q{x + 0.4:.2f},{y - 6.6:.2f} {x + 0.4:.2f},{y - 3.0:.2f} L{x + 0.4:.2f},{y + 1.6:.2f}'
    o = (f'<path d="M{x - 3.6:.2f},{y - 3.6:.2f} L{x - 2.9:.2f},{y + 4.4:.2f} H{x + 2.9:.2f} L{x + 3.6:.2f},{y - 3.6:.2f} Z" fill="#eef0f2" stroke="{INK}" stroke-width="0.45"/>'
         f'<path d="M{x - 3.35:.2f},{y - 1.4:.2f} L{x - 2.9:.2f},{y + 4.4:.2f} H{x + 2.9:.2f} L{x + 3.35:.2f},{y - 1.4:.2f} Z" fill="#cfe2ef"/>'
         f'<path d="{tube}" fill="none" stroke="{INK}" stroke-width="1.1"/><path d="{tube}" fill="none" stroke="#f3eedb" stroke-width="0.55"/>')
    if bubble:
        o += (f'<circle cx="{x + 1.5:.2f}" cy="{y + 0.4:.2f}" r="0.8" fill="#ffffff" stroke="{SKY}" stroke-width="0.4"/>'
              + text(x + 4.6, y + 1.6, bubble, size=LAB, weight=800, colour=CORAL))
    return o


def p9(name, step, body, alt):
    save(name, TW, TH, body, alt, page=9, kind="try", step=str(step), parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="one bubble drawn as the counting rule; no pot letters, no result")


def steps9():
    eye_down = lambda x, y, tx, ty: p9_eye(x, y) + poly([(x + 2.0, y + 1.6), (tx, ty)], INK, 0.3, dash="1 0.8")
    p9("step-21.svg", 21, eye_down(3.8, 3.0, 9.6, 7.0) + p9_wpot(11.0, 7.5, "1") + p9_timer(24.2, 7.0, "1"),
       "Step 21: an eye looks down at a water pot; the tube's end is under water and one bubble leaves it, marked 1. A timer shows 1 (one minute).")
    p9("step-22.svg", 22, p9_wpot(5.0, 7.5) + p9_wpot(14.0, 7.5) + p9_timer(24.4, 7.0, "20"),
       "Step 22: two water pots with their tube ends under water, and a timer at 20 minutes: wait.")
    p9("step-23.svg", 23, eye_down(3.6, 3.0, 8.6, 7.0) + p9_wpot(9.6, 7.5, "1") + p9_wpot(16.2, 7.5)
       + curved(10.4, 1.6, 16.6, 1.6, bend=-0.3, w=0.45, hs=1.2) + p9_timer(25.4, 7.0, "1"),
       "Step 23: an eye looks down at the water pots one after the other (arrow); one bubble leaves a tube's end, marked 1; a timer at 1 (one minute each).")
    p9("step-24.svg", 24, p9_wpot(4.4, 7.5, "1") + p9_timer(15.4, 7.0, "25") + p9_timer(24.6, 7.0, "30"),
       "Step 24: a water pot with one bubble leaving the tube's end, marked 1, and two timers, at 25 minutes and (9-12) at 30 minutes.")
    p9("step-25.svg", 25, p9_pot(12, 7.6) + f'<path d="M15.6,4.0 Q19,1.8 21.0,2.6" fill="none" stroke="{SKY}" stroke-width="0.7"/>'
       + finger(21.0, 2.6, 0.24, ang=-20) + curved(17.0, 6.0, 21.5, 5.6, bend=0.4, w=0.45, hs=1.2, colour=CORAL),
       "Step 25: a grown-up's fingers lift one edge of the film lid away from the pot (curved arrow); hands and faces away.")


# ================================================================ page 10: the empty bar chart (9-12)
def graph():
    W, Hh = 84.0, 58.0
    x0, y0, x1, y1 = 15.0, 4.0, 68.0, 46.0
    body = poly([(x0, y0), (x0, y1), (x1, y1)], INK, 0.45)
    for k in range(0, 17):
        y = y1 - (y1 - y0) * k / 16
        if k % 2 == 0:
            body += poly([(x0, y), (x1, y)], "#8d959f", 0.3)
            body += text(x0 - 1.5, y + 1.3, str(k * 5), size=LAB, anchor="end", weight=600)
        else:
            body += poly([(x0 - 1.2, y), (x0, y)], INK, 0.3)
    for i, L in enumerate(("A", "B", "C")):
        x = x0 + (x1 - x0) * (i + 0.5) / 3
        body += tag(x, y1 + 5.2, L, s=1.0)
    ex = 76.5
    body += poly([(ex - 3.5, y1), (ex + 3.5, y1)], INK, 0.4)
    body += f'<rect x="{ex - 3:.2f}" y="{y1 - (y1 - y0) / 16:.2f}" width="6" height="{(y1 - y0) / 16:.2f}" fill="#c9ced6" stroke="{INK}" stroke-width="0.3"/>'
    body += label(83.5, y1 - 4.0, "example", anchor="end", halo=False, size=LAB)
    body += f'<g transform="translate(3.6,{(y0 + y1) / 2:.2f}) rotate(-90)">' + label(0, 0, "bubbles in one minute", halo=False) + "</g>"
    save("graph.svg", W, Hh, body, "An empty bar chart: tags A, B and C along the bottom; up the side 'bubbles in one minute', 0 to 80 in "
         "tens with small lines at every 5; beside it an example bar coloured up to 5.", page=10, kind="logbook",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="empty chart; the example bar is 5, not a result")


# ================================================================ page 13: the science contrast (after the reveal)
def contrast():
    W, Hh = 170.0, 42.0
    objs = []
    for i in range(2):
        o, _ = pair(off=(i * 150.0, 0))
        objs += o
    body, sc = fig(objs, W, Hh, view=(24, -12), box=(22, 0, 126, 42))
    body += tags_for(sc, "A", off=(0, 0), s=1.0) + tags_for(sc, "B", off=(150.0, 0), s=1.0)
    ea = sc.p((WC[0], WC[1], END_W))
    eb = sc.p((WC[0] + 150.0, WC[1], END_W))
    inner_a = (f'<rect x="0" y="0" width="200" height="60" fill="#cfe6f7"/>')
    body += zoom(12.0, 21.0, 10.0, f'<rect x="0" y="0" width="30" height="42" fill="#cfe6f7"/>'
                 f'<rect x="10.6" y="8" width="2.8" height="16" fill="#ececE4" stroke="{INK}" stroke-width="0.3"/><ellipse cx="12" cy="24" rx="1.4" ry="0.5" fill="#59636e"/>',
                 src=ea, uid="za")
    bub = "".join(f'<circle cx="{158 + (1.2 if k % 2 else -1.0):.2f}" cy="{22.0 - 2.6 * k:.2f}" r="{0.9 - 0.05 * k:.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="0.35"/>' for k in range(6))
    body += zoom(158.0, 21.0, 10.0, f'<rect x="146" y="0" width="30" height="42" fill="#cfe6f7"/>'
                 f'<rect x="156.6" y="22" width="2.8" height="16" fill="#ececE4" stroke="{INK}" stroke-width="0.3"/><ellipse cx="158" cy="22" rx="1.4" ry="0.5" fill="#59636e"/>' + bub,
                 src=eb, uid="zb")
    body += label(12.0, 38.6, "no sugar", halo=True) + label(158.0, 38.6, "sugar", halo=True)
    save("contrast-pots.svg", W, Hh, body, "After the test (CAD render): pair A (tag A, empty dish) and pair B (tag B, sugar cube). A close-up "
         "of tube A's end in its water pot: still, no bubbles, labelled 'no sugar'. A close-up of tube B's end: a stream of bubbles, "
         "labelled 'sugar'.", page=13, kind="science", parts_in_state=["bridge"], parts_drawn=["bridge"], arrows=[], shows_answer=True,
         hides="after the reveal page")


ALL = ["bom", "cards", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9", "step10", "step11", "step12",
       "step13", "step14", "step15", "step16", "step17", "step18", "step19", "step20", "steps9", "graph", "contrast"]


def main():
    only = sys.argv[1:]
    global SH, PICT
    for n in ALL:
        if n == "step13":       # page 8 has less room: its step pictures are 4 mm lower
            SH, PICT = 16.5, (11.8, 0.0, 30.2, 16.5)
        if not only or n in only:
            globals()[n]()
    if only and os.path.exists(F("figures.json")):
        old = [e for e in json.load(open(F("figures.json"))) if e["file"] not in {m["file"] for m in MAN}]
        man = sorted(old + MAN, key=lambda e: e.get("page") or 0)
    else:
        man = MAN
    json.dump(man, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
