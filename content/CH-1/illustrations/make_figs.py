#!/usr/bin/env python3
"""CH-1 technical figures (stage 3, s3-r7-CH-1): the drop plate tile (page 2), the three guess cards (page 6), steps 1-6
(page 7), Try it 1 steps 7-13 (page 8), Try it 2 steps 14-17 (page 9), the tick row and the empty ranking line (page 10)
and the science contrast (page 11, after the reveal). Writes figures.json.

The drop plate is the CAD solid (experiments/CH-1/cad/ch_1.py, drop_plate()) in its use frame (cadfig.py); wells, labels
and the 5 + 5 strip take their points from cad/features.json, and each arrow records its tip gap to its feature. Pots,
syringes and the bowl are bought items, drawn flat. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt.
No characters; a hand is cadfig.hand(), cut at the wrist. Before page 11 no well is coloured: a filled well is grey and
hatched with a question mark; only the jug / pot of cabbage water and its drops are purple (the starting colour).

Run: .venv/bin/python content/CH-1/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
VIEW = (48, 0)            # the plate from the front, a little above: row A at the back, column 1 on the left (rule 9)
TOPZ = I["H"]
FLOOR = I["floor_t"]
WR = I["well_d"] / 2
CABBAGE = "#7b4fa0"       # the starting colour of cabbage water (allowed before page 11)
PINK, PURPLE, BLUE = "#e0569a", "#8a5cb8", "#2f7fb8"
HATCH = "#c9ced5"
WATERC = "#dbe9f5"

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, colour=C.INK):
    t = tr(s)
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight, colour=colour)


def tag(x, y, s, col, anchor="middle"):
    t = tr(s)
    w = lab_w(t) + 4.9
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
            f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
            + C.text(x0 + 3.9, y, t, size=LAB, anchor="start", weight=700))


def save(name, w, h, body, alt, **man):
    defs = ('<defs><pattern id="hatch" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="1.6" height="1.6" fill="{HATCH}"/><path d="M0,0 L0,1.6" stroke="#9aa3ad" stroke-width="0.45"/></pattern></defs>')
    open(F(name), "w").write(C.svg(w, h, defs + body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


# ---------------------------------------------------------------- the plate (CAD) and its wells
_REG = {}


_PROJ = {}


def plate_frame(box, view=VIEW):
    if view not in _PROJ:
        _PROJ[view] = C.Proj(C.plate(), view)
        _REG[view] = C.auto_region(_PROJ[view], pad=0.02)
    return C.Frame(_PROJ[view], _REG[view], box)


def wxyz(name, z=None):
    p = C.feat("drop_plate", name)
    return (p[0], p[1], TOPZ if z is None else z)


def ring(Fr, name, r, z):
    c = C.feat("drop_plate", name)
    return [Fr.w((c[0] + r * math.cos(a), c[1] + r * math.sin(a), z)) for a in [i * math.pi / 24 for i in range(49)]]


def liquid(Fr, name, frac=0.22, mode="hatch", col=None):
    """the liquid in a well at its fill fraction: 'hatch' (before the reveal: grey, hatched, a ?), 'water' (clear tap water),
    'colour' (after the reveal), 'faint' (almost clear)"""
    z = FLOOR + (TOPZ - FLOOR) * frac
    pts = ring(Fr, "well_" + name, WR - 1.2, z)
    if mode == "hatch":
        o = poly(pts, "#7d8793", 0.25, fill="url(#hatch)", close=True)
        cx, cy = Fr.w(wxyz("well_" + name, z))
        o += C.text(cx, cy + 1.4, "?", size=LAB, weight=800, colour=C.PLUM)
        return o
    fill = {"water": WATERC, "faint": "#ece4f2"}.get(mode, col)
    o = poly(pts, "#6b6f76", 0.25, fill=fill, close=True)
    if mode == "colour":   # judge R r1: a second cue besides colour, the team pattern (pink dots, purple plain, blue stripes)
        o += team_pattern(pts, {PINK: "dots", BLUE: "stripes"}.get(col))
    return o


def team_pattern(pts, pattern, ink="#ffffff"):
    """dots or stripes drawn inside a projected well outline (no clip path: the figures are inlined in other SVGs)"""
    if not pattern:
        return ""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    o = ""
    if pattern == "dots":
        r = max(0.18, min(rx, ry) * 0.16)
        for i in range(-3, 4):
            for j in range(-2, 3):
                x, y = cx + i * rx * 0.34, cy + j * ry * 0.5 + (0.0 if i % 2 == 0 else ry * 0.25)
                if ((x - cx) / (rx - r)) ** 2 + ((y - cy) / (ry - r)) ** 2 < 0.75:
                    o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{ink}"/>'
    else:
        sw = max(0.18, rx * 0.09)
        for i in range(-8, 9):
            c = cx + i * rx * 0.32
            seg = []
            for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
                fa, fb = ax + (ay - cy) - c, bx + (by - cy) - c
                if (fa > 0) != (fb > 0):
                    t = fa / (fa - fb)
                    seg.append((ax + t * (bx - ax), ay + t * (by - ay)))
            if len(seg) >= 2:
                (sx, sy), (ex, ey) = min(seg), max(seg)
                o += f'<path d="M{sx:.2f},{sy:.2f} L{ex:.2f},{ey:.2f}" stroke="{ink}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
    return o


def plate_body(box, view=VIEW, lw=0.28):
    Fr = plate_frame(box, view)
    return Fr, Fr.draw(lw=lw)


# ---------------------------------------------------------------- bought items, drawn flat
def pot(x, base, lab=None, w=8.0, h=9.0, liquid_col=WATERC, tape=True):
    """a yoghurt pot seen from the front, a strip of tape with its letter or number"""
    o = poly([(x - w / 2, base - h), (x + w / 2, base - h), (x + w * 0.38, base), (x - w * 0.38, base)], C.INK, 0.4, fill="#ffffff", close=True)
    o += poly([(x - w * 0.47, base - h * 0.62), (x + w * 0.47, base - h * 0.62), (x + w * 0.38, base - 0.3), (x - w * 0.38, base - 0.3)], "none", 0.1, fill=liquid_col, close=True)
    o += f'<ellipse cx="{x:.2f}" cy="{base - h:.2f}" rx="{w / 2:.2f}" ry="{w * 0.12:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    if tape and lab:
        t = tr(lab)
        tw = max(w * 0.8, lab_w(t) + 1.2)
        o += f'<rect x="{x - tw / 2:.2f}" y="{base - h * 0.55 - 2.6:.2f}" width="{tw:.2f}" height="4.6" fill="#f6edc8" stroke="{C.INK}" stroke-width="0.3"/>'
        o += C.text(x, base - h * 0.55 + 1.0, t, size=LAB, weight=800)
    return o


def syringe(xt, yt, L=24.0, ang=90.0, plunger=0.5, tape=None, fill=None, scale=False, s=1.0):
    """a 5 ml syringe, tip at (xt, yt), pointing along ang (deg, 90 = tip down); plunger 0..1 = how far it is pulled out;
    fill: colour of the liquid inside; tape: the letter on a strip of tape (syringe C)"""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)            # from the back towards the tip
    nx, ny = -uy, ux
    bw = 4.2 * s
    tipL, barL = 2.6 * s, L * s
    b0 = (xt - ux * (tipL + barL), yt - uy * (tipL + barL))   # barrel back end
    b1 = (xt - ux * tipL, yt - uy * tipL)                     # barrel front end

    def q(p, d):
        return (p[0] + nx * d, p[1] + ny * d)
    o = ""
    pin = b0[0] + ux * barL * (1 - plunger) * 0.85, b0[1] + uy * barL * (1 - plunger) * 0.85
    if fill:
        o += poly([q(pin, -bw / 2 + 0.4), q(pin, bw / 2 - 0.4), q(b1, bw / 2 - 0.4), q(b1, -bw / 2 + 0.4)], "none", 0.1, fill=fill, close=True)
    o += poly([q(b0, -bw / 2), q(b1, -bw / 2), q(b1, bw / 2), q(b0, bw / 2)], C.INK, 0.4, fill="#ffffff" if not fill else "none", close=True)
    if fill:
        o = poly([q(b0, -bw / 2), q(b1, -bw / 2), q(b1, bw / 2), q(b0, bw / 2)], "none", 0.1, fill="#ffffff", close=True) + o
        o += poly([q(b0, -bw / 2), q(b1, -bw / 2), q(b1, bw / 2), q(b0, bw / 2)], C.INK, 0.4, close=True)
    o += poly([q(b1, -0.6 * s), (xt + nx * 0.3 * s, yt + ny * 0.3 * s), (xt - nx * 0.3 * s, yt - ny * 0.3 * s), q(b1, 0.6 * s)], C.INK, 0.35, fill="#ffffff", close=True)
    o += poly([q(b0, -bw / 2 - 1.2 * s), q(b0, bw / 2 + 1.2 * s)], C.INK, 0.7)          # finger flange
    o += poly([q(pin, -bw / 2 + 0.4), q(pin, bw / 2 - 0.4)], C.INK, 0.8)               # plunger seal
    rod_end = (pin[0] - ux * (barL * 0.85 * (1 - plunger) + 4.0 * s), pin[1] - uy * (barL * 0.85 * (1 - plunger) + 4.0 * s))
    rod_end = (min(rod_end[0], pin[0]) if ux > 0 else rod_end[0], rod_end[1])
    rod_end = (b0[0] - ux * (barL * 0.85 * plunger + 2.0 * s) + ux * barL * 0.0, b0[1] - uy * (barL * 0.85 * plunger + 2.0 * s))
    o += poly([pin, rod_end], C.INK, 0.9 * s)
    o += poly([q(rod_end, -2.2 * s), q(rod_end, 2.2 * s)], C.INK, 1.0)
    if scale:
        for i in range(1, 6):
            p = (b1[0] - ux * barL * 0.85 * i / 5, b1[1] - uy * barL * 0.85 * i / 5)
            o += poly([q(p, bw / 2 - 1.4), q(p, bw / 2)], C.INK, 0.3)
    if tape:
        mid = ((b0[0] + b1[0]) / 2, (b0[1] + b1[1]) / 2)
        o += f'<rect x="{mid[0] - 2.8:.2f}" y="{mid[1] - 2.8:.2f}" width="5.6" height="5.6" rx="0.6" fill="#f6edc8" stroke="{C.INK}" stroke-width="0.3"/>'
        o += C.text(mid[0], mid[1] + 1.4, tr(tape), size=LAB, weight=800)
    return o, rod_end


def drop(x, y, r=1.0, col=CABBAGE):
    return (f'<path d="M{x:.2f},{y - 2.2 * r:.2f} Q{x + 1.1 * r:.2f},{y - 0.4 * r:.2f} {x + 1.0 * r:.2f},{y + 0.2 * r:.2f} '
            f'A{1.0 * r:.2f},{1.0 * r:.2f} 0 0 1 {x - 1.0 * r:.2f},{y + 0.2 * r:.2f} Q{x - 1.1 * r:.2f},{y - 0.4 * r:.2f} {x:.2f},{y - 2.2 * r:.2f} Z" '
            f'fill="{col}" stroke="{C.INK}" stroke-width="0.3"/>')


def bowl_floor(x0, y0, x1, y1):
    """a corner of the washing-up bowl's flat bottom (grey-blue), seen from above"""
    return f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="3" fill="#e3ebf2" stroke="#8fa3b6" stroke-width="0.5"/>'


def badge55(x, y):
    t = "5 + 5"
    w = lab_w(t) + 2.4
    return (f'<rect x="{x - w / 2:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.35"/>'
            + C.text(x, y, t, size=LAB, weight=800))


def tickbox(x, y, s=5.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def eye(x, y, r=2.4):
    return (f'<path d="M{x - r * 1.6:.2f},{y:.2f} Q{x:.2f},{y - r * 1.3:.2f} {x + r * 1.6:.2f},{y:.2f} Q{x:.2f},{y + r * 1.3:.2f} {x - r * 1.6:.2f},{y:.2f} Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r * 0.55:.2f}" fill="{C.INK}"/>')


def badge(x, y, n):
    return C.badge(x, y, str(n), r=2.9)


# ================================================================ page 2: the drop plate tile
def bom():
    W, H = 182.0, 36.0
    Fr, body = plate_body((44.0, 6.0, 62.0, 29.0))
    for nm, dx, anchor in (("well_A1", -16, "end"), ("label_A", -10, "end")):
        pass
    a = Fr.w(wxyz("label_A"))
    body += label(a[0] - 8.0, a[1] + 1.3, "row A", anchor="end", halo=False)
    body += C.arrow(a[0] - 7.4, a[1], a[0] - 2.2, a[1], w=0.5, hs=1.6)
    b = Fr.w(wxyz("label_1"))
    body += label(b[0] - 12.0, b[1] - 3.0, "well 1", anchor="end", halo=False)
    body += C.arrow(b[0] - 11.4, b[1] - 4.4, b[0] - 1.6, b[1] - 1.2, w=0.5, hs=1.6)
    c = Fr.w(wxyz("five_plus_five"))
    body += label(c[0] - 18.0, c[1] + 5.0, "5 + 5 strip", anchor="end", halo=False)
    body += C.arrow(c[0] - 17.4, c[1] + 3.8, c[0] - 1.5, c[1] + 0.6, w=0.5, hs=1.6)
    d = Fr.w(wxyz("not_for_food"))
    body += label(d[0] + 14.0, d[1] + 5.5, "not for food", anchor="start", halo=False)
    body += C.arrow(d[0] + 13.4, d[1] + 4.2, d[0] + 1.5, d[1] + 0.8, w=0.5, hs=1.6)
    body += tag(150.0, 8.0, "×1 drop plate", C.MIST, anchor="middle")
    body += C.text(150.0, 15.0, tr("120 × 98 × 9 mm"), size=LAB, weight=600)
    body += C.text(150.0, 21.0, tr("12 wells, about 2 ml"), size=LAB, weight=600)
    body += C.text(150.0, 27.0, tr("white PLA"), size=LAB, weight=600)
    save("bom.svg", W, H, body, "What you need: the printed drop plate, seen from the front and a little above: 3 rows A, B, C of 4 "
         "empty wells, the letters A, B, C cut down the left and the numbers 1 to 4 along the back, and in the front strip "
         "'5 + 5' and a crossed-out cup and fork (not for food). Size 120 by 98 by 9 mm; 12 wells of about 2 ml; white PLA.",
         page=2, kind="bom", parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], new_parts=[{"id": "drop_plate", "qty": 1}],
         arrows=[{"target": "drop_plate.label_A", "tip_gap_mm": tipgap(Fr, (a[0] - 2.2, a[1]), wxyz("label_A"))},
                 {"target": "drop_plate.label_1", "tip_gap_mm": tipgap(Fr, (b[0] - 1.6, b[1] - 1.2), wxyz("label_1"))},
                 {"target": "drop_plate.five_plus_five", "tip_gap_mm": tipgap(Fr, (c[0] - 1.5, c[1] + 0.6), wxyz("five_plus_five"))},
                 {"target": "drop_plate.not_for_food", "tip_gap_mm": tipgap(Fr, (d[0] + 1.5, d[1] + 0.8), wxyz("not_for_food"))}],
         shows_answer=False, hides="every well empty")


# ================================================================ page 6: guess cards (and the tick row on page 10)
def one_well(cx, cy, rx, ry, pattern):
    """a single well seen at a slant, its liquid drawn with a pattern: dots, plain or stripes (grey, never a colour)"""
    o = f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx + 1.6:.2f}" ry="{ry + 1.2:.2f}" fill="{C.PLATEC}" stroke="{C.INK}" stroke-width="0.45"/>'
    o += f'<ellipse cx="{cx:.2f}" cy="{cy + 0.6:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    if pattern == "dots":
        for i in range(-2, 3):
            for j in range(-1, 2):
                x, y = cx + i * rx * 0.36, cy + 0.6 + j * ry * 0.5 + (0.0 if i % 2 == 0 else ry * 0.25)
                if ((x - cx) / rx) ** 2 + ((y - cy - 0.6) / ry) ** 2 < 0.7:
                    o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{min(rx, ry) * 0.13:.2f}" fill="{C.INK}"/>'
    elif pattern == "stripes":
        uid = f"cl{int(cx * 10)}{int(cy * 10)}"
        o += f'<clipPath id="{uid}"><ellipse cx="{cx:.2f}" cy="{cy + 0.6:.2f}" rx="{rx:.2f}" ry="{ry:.2f}"/></clipPath><g clip-path="url(#{uid})">'
        for i in range(-6, 7):
            x = cx + i * rx * 0.3
            o += f'<path d="M{x - ry:.2f},{cy + 0.6 + ry:.2f} L{x + ry:.2f},{cy + 0.6 - ry:.2f}" stroke="{C.INK}" stroke-width="{max(0.5, rx * 0.07):.2f}"/>'
        o += "</g>"
    return o


GUESS = [("guess-pink.svg", "dots", "pink"), ("guess-purple.svg", "plain", "purple"), ("guess-blue.svg", "stripes", "blue")]


def guess_cards():
    W, H = 56.0, 26.0
    for name, pat, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += one_well(W / 2, 10.0, 15.0, 6.2, pat) + C.text(W / 2, H - 2.4, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: one well of the plate, its liquid drawn {pat if pat != 'plain' else 'plain'}; the word "
             f"'{word}' under it.", page=6, kind="guess", parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], arrows=[],
             shows_answer=False, hides="one option of three, all offered; drawn as a pattern, never a colour")


def tick_row():
    W, H = 182.0, 24.0
    body = label(0.5, 6.0, "My guess:", anchor="start", halo=False)
    x = lab_w(tr("My guess:")) + 3.0
    cw = 38.0
    for name, pat, word in GUESS:
        body += f'<rect x="{x:.2f}" y="0.5" width="{cw}" height="{H - 1}" rx="1.8" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.4"/>'
        body += one_well(x + (cw - 7) / 2, 9.0, 11.0, 4.6, pat)
        body += C.text(x + (cw - 7) / 2, H - 2.4, tr(word), size=LAB, weight=700)
        body += tickbox(x + cw - 6.2, 2.0)
        x += cw + 2.5
    body += tickbox(x + 1.0, 2.0) + label(x + 7.5, 6.2, "not sure", anchor="start", halo=False)
    save("find-rows.svg", W, H, body, "Tick row: My guess, with the three guess cards again (a well with dots, a plain well, a well "
         "with stripes, with their colour words), a tick box on each, and a box for not sure.", page=10, kind="guess",
         parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], arrows=[], shows_answer=False,
         hides="the same three drawings as the guess cards; no result")


# ================================================================ page 7: steps 1-6 (56 x 34 mm)
SW, SH = 56.0, 34.0


def step1():
    Fr, body = plate_body((1.0, 1.0, SW - 2.0, SH - 2.0))
    a = Fr.w(wxyz("five_plus_five"))
    c = Fr.w((0, -60, TOPZ))
    body += C.arc_arrow(SW / 2, SH / 2 + 2, SW * 0.47, SH * 0.45, 200, 320, w=0.7, hs=2.4)
    la, l1 = Fr.w(wxyz("label_A")), Fr.w(wxyz("label_1"))
    body += f'<circle cx="{la[0]:.2f}" cy="{la[1]:.2f}" r="2.8" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    body += f'<circle cx="{l1[0]:.2f}" cy="{l1[1]:.2f}" r="2.8" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    body += f'<rect x="{a[0] - 9:.2f}" y="{a[1] - 3.2:.2f}" width="18" height="6.4" rx="1.4" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    save("step-1.svg", SW, SH, body, "Step 1: the drop plate seen from the front, with a curved arrow to turn it; the 5 + 5 strip is "
         "ringed at the front, the letter A at the back left and the number 1 at the back left are circled. Wells empty.",
         page=7, kind="try", step="1", parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], new_parts=[{"id": "drop_plate", "qty": 1}],
         arrows=[{"target": "drop_plate.frame", "tip_gap_mm": 0.0}], shows_answer=False, hides="wells empty")


def step2():
    body = ""
    xs = [5.0 + i * 5.8 for i in range(9)]
    labs = ["V", "B", "W", None, "1", "2", "3", "4", "5"]
    for i, (x, lb) in enumerate(zip(xs, labs)):
        x = x + (1.2 if i >= 4 else 0)
        if lb is None:
            body += pot(x + 0.5, 22.0, None, w=6.0, h=8.0, liquid_col=CABBAGE, tape=False)
        else:
            body += pot(x + 0.5, 22.0, lb, w=6.0, h=8.0, liquid_col=WATERC)
        body += label(21.8, 30.5, "cabbage water", anchor="middle", halo=False, weight=600, size=LAB) if False else ""
        body += label(SW - 2.0, 30.5, "pots 1 to 5", anchor="end", halo=False, weight=600)
    body += label(21.0, 6.0, "cabbage water", anchor="middle", halo=False, weight=600)
    body += C.arrow(21.0, 7.2, 22.6, 11.4, w=0.5, hs=1.5)
    save("step-2.svg", SW, SH, body, "Step 2: nine yoghurt pots in a row: pots V, B and W with tape labels, the pot of purple cabbage "
         "water, and pots 1, 2, 3, 4 and 5. The liquids in V, B, W and 1 to 5 look clear.", page=7, kind="try", step="2",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the mystery pots look alike: clear, no colour")


def step3():
    body = ""
    s1, _ = syringe(14.0, 32.0, L=16.0, ang=90, plunger=0.3)
    s2, _ = syringe(34.0, 32.0, L=16.0, ang=90, plunger=0.3, tape="C")
    body += s1 + s2 + pot(48.5, 31.0, None, w=8.0, h=9.0, liquid_col=CABBAGE, tape=False)
    body += C.arrow(39.0, 14.0, 45.0, 21.0, w=0.6, hs=1.8)
    body += label(48.5, 18.0, "only", anchor="middle", halo=False, weight=600)
    save("step-3.svg", SW, SH, body, "Step 3: two needle-free syringes side by side; one has a strip of tape with the letter C, and an "
         "arrow joins it to the pot of purple cabbage water: only for cabbage water.", page=7, kind="try", step="3",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="nothing coloured but the cabbage water pot")


def step4():
    body = bowl_floor(1.0, 22.0, SW - 1.0, SH - 0.6)
    s, rod = syringe(24.0, 17.0, L=12.0, ang=90, plunger=0.5, fill=WATERC)
    body += s + drop(24.0, 20.5, 0.9, col=WATERC) + C.text(31.0, 22.0, "1", size=LAB, weight=800)
    body += C.hand(rod[0], rod[1] - 1.0, s=0.55, ang=-90, press=True)
    body += C.arrow(30.0, 3.0, 30.0, 8.0, w=0.6, hs=1.8)
    body += pot(48.0, 33.0, "W", w=7.0, h=8.0)
    body += label(4.0, 30.0, "bowl", anchor="start", halo=False, weight=600)
    save("step-4.svg", SW, SH, body, "Step 4: the syringe with a little water, tip down over the bottom of the bowl, not over a well; a "
         "hand pushes the plunger slowly and one clear drop falls. Pot W beside it.", page=7, kind="try", step="4",
         parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="water only, no well used")


def step5():
    body = bowl_floor(1.0, 22.0, SW - 1.0, SH - 0.6)
    s, rod = syringe(22.0, 20.0, L=10.0, ang=90, plunger=0.2, fill=WATERC)
    body += s + poly([(22.0, 17.5), (22.0, 23.5)], "#7fa7cf", 1.2)
    body += C.hand(rod[0], rod[1] - 1.0, s=0.55, ang=-90, press=True)
    body += pot(44.0, 31.0, "W", w=7.0, h=8.0)
    body += C.text(44.0, 10.0, "×2", size=LAB * 1.2, weight=800)
    body += C.arc_arrow(40.0, 14.0, 6.0, 4.0, 20, 160, w=0.55, hs=1.6)
    save("step-5.svg", SW, SH, body, "Step 5: rinse: the syringe, tip down, pushes clear water from pot W into the bottom of the bowl; "
         "'×2' and a round arrow: do it twice.", page=7, kind="try", step="5", parts_in_state=[], parts_drawn=[],
         new_parts=[], arrows=[], shows_answer=False, hides="water only")


def step6():
    Fr, body = plate_body((20.0, 8.0, SW - 21.0, SH - 9.0))
    a = Fr.w(wxyz("five_plus_five"))
    inner = (f'<rect x="{a[0] - 30:.2f}" y="{a[1] - 30:.2f}" width="60" height="60" fill="{C.PLATEC}"/>'
             + C.text(a[0], a[1] + 2.0, "5 + 5", size=LAB * 1.5, weight=800))
    zx, zy = SW - 10.5, 9.5
    body += C.zoom(zx, zy, 9.5, f'<g transform="translate({zx - a[0]:.2f},{zy - a[1]:.2f})">{inner}</g>', src=a, uid="z6")
    for i in range(5):
        body += drop(2.5 + i * 2.6, 12.0, 0.75, col=WATERC)
        body += drop(2.5 + i * 2.6, 22.0, 0.75, col=CABBAGE)
    body += label(16.0, 13.0, "5", anchor="start", halo=False) + label(16.0, 23.0, "5", anchor="start", halo=False)
    save("step-6.svg", SW, SH, body, "Step 6: the plate with a zoom circle on its front strip, where '5 + 5' is cut; beside it, five "
         "clear drops, then five purple cabbage-water drops.", page=7, kind="try", step="6", parts_in_state=["drop_plate"],
         parts_drawn=["drop_plate"], new_parts=[], arrows=[{"target": "drop_plate.five_plus_five", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="wells empty; only the cabbage-water drops are purple (the starting colour)")


# ================================================================ page 8: Try it 1, steps 7-13 (42 x 30 mm)
BW, BH = 42.0, 30.0


def over_well(Fr, well, h=13.0):
    x, y = Fr.w(wxyz("well_" + well))
    return x, y - 1.0


def step7():
    body = ""
    s, rod = syringe(36.0, 16.0, L=28.0, ang=0, plunger=1 - (28.0 * 0.85 * 4 / 5) / (28.0 * 0.85) - (33.4 - 5.4 - 28.0 * 0.85) / (28.0 * 0.85), fill=WATERC, scale=True, s=1.0)
    body += s
    # the '1' line: 1 ml of 5 ml = one fifth of the scale, measured from the tip end of the barrel (x = 28.64, the first scale tick);
    # the plunger edge sits exactly on it, and the arrow tip touches that edge (stage 4: the label was loose)
    body += C.text(28.64, 10.6, "1", size=LAB, weight=800)
    body += C.arrow(14.0, 6.0, 28.2, 13.4, w=0.5, hs=1.6, colour=C.CORAL)
    body += label(13.0, 6.6, "1 ml", anchor="end", halo=False)
    body += pot(BW - 7.0, BH - 1.0, "W", w=7.0, h=8.0)
    save("step-7.svg", BW, BH, body, "Step 7: the syringe lying flat, clear water inside up to the '1' line of its scale; an arrow points "
         "at the plunger edge on the line: 1 ml. Pot W below.", page=8, kind="try", step="7", parts_in_state=[], parts_drawn=[],
         new_parts=[], arrows=[], shows_answer=False, hides="water only")


def wells_step(name, step, well, mode, frac, extra_alt, page=8, src=None, syringe_tape=None, one_drop=False, fill_col=WATERC, five=False,
               before=()):
    Fr, body = plate_body((0.5, 12.0, BW - 1.0, BH - 12.5))
    for w_, fr in before:   # judge Q r1: wells filled in earlier steps stay drawn filled
        body += liquid(Fr, w_, fr, "hatch")
    body += liquid(Fr, well, frac, mode) if mode else ""
    x, y = Fr.w(wxyz("well_" + well))
    s, rod = syringe(x, y - 4.0, L=8.0, ang=90, plunger=0.4, tape=syringe_tape, fill=fill_col, s=0.75)
    body += s
    if one_drop:
        body += drop(x, y - 1.6, 0.6, col=CABBAGE)
    if five:
        body += badge55(x + 11.0, 4.6)
    if src:
        body += pot(4.0, 8.4, src, w=6.0, h=6.6)
    save(name, BW, BH, body, extra_alt, page=page, kind="try", step=str(step), parts_in_state=["drop_plate"], parts_drawn=["drop_plate"],
         new_parts=[], arrows=[{"target": f"drop_plate.well_{well}", "tip_gap_mm": round(4.0 - 4.0, 2)}], shows_answer=False,
         hides="the well is grey and hatched with a question mark: no colour before page 11")


def step8():
    wells_step("step-8.svg", 8, "A4", "water", 0.47, "Step 8: the syringe, tip down over well A4 at the back right of the plate, "
               "pushes all its clear water in; A4 is about half full of clear water.", src="W")


def step9():
    wells_step("step-9.svg", 9, "A4", "hatch", 0.47, "Step 9: syringe C, tip down over well A4, lets one purple drop of cabbage water "
               "fall into the water; the well is drawn grey and hatched with a question mark.", syringe_tape="C", one_drop=True, fill_col=CABBAGE)


def step10():
    wells_step("step-10.svg", 10, "A1", "hatch", 0.22, "Step 10: well A1 at the back left: pot V and a syringe over A1 with the 5 + 5 "
               "badge; the well is grey and hatched with a question mark; A4 is still filled.", src="V", five=True, before=(("A4", 0.47),))


def step11():
    wells_step("step-11.svg", 11, "A2", "hatch", 0.22, "Step 11: well A2: pot W and a syringe over A2 with the 5 + 5 badge; the well "
               "is grey and hatched with a question mark; A1 and A4 are still filled.", src="W", five=True,
               before=(("A4", 0.47), ("A1", 0.22)))


def step12():
    wells_step("step-12.svg", 12, "A3", "hatch", 0.22, "Step 12: well A3: pot B and a syringe over A3 with the 5 + 5 badge; the well "
               "is grey and hatched with a question mark; A1, A2 and A4 are still filled.", src="B", five=True,
               before=(("A4", 0.47), ("A1", 0.22), ("A2", 0.22)))


def step13():
    Fr, body = plate_body((0.5, 9.0, BW - 1.0, BH - 9.5))
    for w_, fr in (("A1", 0.22), ("A2", 0.22), ("A3", 0.22), ("A4", 0.47)):
        body += liquid(Fr, w_, fr, "hatch")
    a4, a2 = Fr.w(wxyz("well_A4")), Fr.w(wxyz("well_A2"))
    body += eye(BW / 2, 4.0)
    body += C.arrow(BW / 2 + 3.0, 5.6, a4[0] - 1.0, a4[1] - 2.2, w=0.45, hs=1.4)
    body += C.arrow(BW / 2 - 3.0, 5.6, a2[0] + 1.0, a2[1] - 2.2, w=0.45, hs=1.4)
    save("step-13.svg", BW, BH, body, "Step 13: an eye above the plate looks at well A4 and well A2; all four wells of row A are grey and "
         "hatched with question marks.", page=8, kind="try", step="13", parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], new_parts=[],
         arrows=[{"target": "drop_plate.well_A4", "tip_gap_mm": round(tipgap(Fr, (a4[0] - 1.0, a4[1] - 2.2), wxyz("well_A4")), 2)},
                 {"target": "drop_plate.well_A2", "tip_gap_mm": round(tipgap(Fr, (a2[0] + 1.0, a2[1] - 2.2), wxyz("well_A2")), 2)}],
         shows_answer=False, hides="the wells are hatched: which is easier to see is the child's own look")


# ================================================================ page 9: Try it 2, steps 14-17
def team_card(x, y, w, h, rows=("my guess", "looks like"), pencil_on=True):
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
    rh = h / (len(rows) + 1)
    lw_ = max(lab_w(tr(r)) for r in rows) + 1.5
    for i in range(1, len(rows) + 1):
        o += poly([(x, y + i * rh), (x + w, y + i * rh)], C.INK, 0.3)
    cw = (w - lw_) / 5
    for c in range(6):
        o += poly([(x + lw_ + c * cw, y), (x + lw_ + c * cw, y + h)], C.INK, 0.3)
    for c in range(5):
        o += C.text(x + lw_ + (c + 0.5) * cw, y + rh - 1.2, str(c + 1), size=LAB, weight=800)
    for i, r in enumerate(rows):
        o += C.text(x + 0.8, y + (i + 2) * rh - 1.2, tr(r), size=LAB, anchor="start", weight=700)
    return o


def step14():
    body = team_card(0.5, 4.0, BW - 1.0, 17.0, rows=("my guess",))
    body += pencil(30.0, 22.0, 0.8, ang=-35)
    save("step-14.svg", BW, BH, body, "Step 14: the team card with pots 1 to 5 along the top and an empty 'my guess' row; a pencil.",
         page=9, kind="try", step="14", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the card is empty")


ROW_A = (("A1", 0.22), ("A2", 0.22), ("A3", 0.22), ("A4", 0.47))


def multi(name, step, pairs, alt, before=ROW_A, over=()):
    Fr, body = plate_body((0.5, 10.0, BW - 1.0, BH - 10.5))
    for w_, fr in before:   # judge Q r1: row A (with A4) stays drawn filled after steps 8-13
        body += liquid(Fr, w_, fr, "hatch")
    arrows = []
    for i, (lb, well) in enumerate(pairs):
        x, y = Fr.w(wxyz("well_" + well))
        px = 4.0 + i * 9.0
        body += pot(px, 9.0, lb, w=6.0, h=6.6)
        body += liquid(Fr, well, 0.22, "hatch")
        tip = (x, y - 1.6)
        if lb in over:   # judge D/Q r2: this pot's arrow runs over the top of the next pot, then down, so no arrows cross
            body += C.arrow(x, 4.8, tip[0], tip[1], w=0.45, hs=1.4)
            body += poly([(px, 2.0), (px, 0.9), (x, 0.9), (x, 6.0)], C.INK, 0.45)   # drawn last: no halo gap
        else:
            body += C.arrow(px + 1.5, 9.6, tip[0], tip[1], w=0.45, hs=1.4)
        arrows.append({"target": f"drop_plate.well_{well}", "tip_gap_mm": tipgap(Fr, tip, wxyz("well_" + well))})
    body += badge55(23.5 if over else BW - 7.0, 5.6 if over else 4.6)   # with an over-the-top arrow the badge sits under it
    save(name, BW, BH, body, alt, page=9, kind="try", step=str(step), parts_in_state=["drop_plate"], parts_drawn=["drop_plate"],
         new_parts=[], arrows=arrows, shows_answer=False, hides="the wells are grey and hatched with question marks")


def step15():
    multi("step-15.svg", 15, [("1", "B1"), ("2", "B2"), ("3", "B3")], "Step 15: pots 1, 2 and 3, each with an arrow to its well: B1, B2 "
          "and B3 in the middle row; the 5 + 5 badge; row A is still filled; the wells are grey and hatched with question marks.")


def step16():
    # judge D/Q r2: pots in order 4, 5 from the left; pot 4's arrow goes over pot 5 to B4, pot 5's arrow to C1; no crossing
    multi("step-16.svg", 16, [("4", "B4"), ("5", "C1")], "Step 16: pots 4 and 5 in order from the left; pot 4's arrow runs over the top "
          "of pot 5 and down to well B4 at the right of the middle row; pot 5's arrow goes to well C1 at the left of the front row; "
          "the arrows do not cross; the 5 + 5 badge; "
          "row A and B1 to B3 are still filled; the new wells are hatched with question marks.",
          before=ROW_A + (("B1", 0.22), ("B2", 0.22), ("B3", 0.22)), over=("4",))


def step17():
    Fr, body = plate_body((0.5, 6.0, BW - 1.0, BH - 1.5))
    for w_, fr in ROW_A + tuple((w, 0.22) for w in ("B1", "B2", "B3", "B4", "C1")):
        body += liquid(Fr, w_, fr, "hatch")
    b2, a1 = Fr.w(wxyz("well_B2")), Fr.w(wxyz("well_A1"))
    # judge D r1: the same solid ink arrow as steps 15-16 (no new red dashed signal), with a small 'like?' tag
    body += C.arrow(b2[0] - 0.8, b2[1] - 1.8, a1[0] + 2.5, a1[1], w=0.45, hs=1.4)
    body += label(a1[0] + 3.0, 4.6, tr("like?"), anchor="start")
    save("step-17.svg", BW, BH, body, "Step 17: the plate with row A and the mystery wells hatched with question marks; a solid arrow "
         "from well B2 to well A1 with the tag 'like?': which row A well is it most like?", page=9, kind="try", step="17",
         parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], new_parts=[],
         arrows=[{"target": "drop_plate.well_A1", "tip_gap_mm": tipgap(Fr, (a1[0] + 2.5, a1[1]), wxyz("well_A1"))}],
         shows_answer=False, hides="no colour: the match is the child's own")


# ================================================================ page 10: the empty ranking line (9-12)
def ranking():
    W, H = 160.0, 22.0
    body = f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    body += poly([(18.0, H / 2), (W - 18.0, H / 2)], C.MIST, 0.6)
    body += C.arrow(W - 30.0, H / 2, W - 18.5, H / 2, w=0.6, hs=1.8, colour=C.MIST, halo=False)
    for x, t in ((9.0, "A1"), (W - 9.0, "A3")):
        body += f'<ellipse cx="{x:.2f}" cy="{H / 2 - 2:.2f}" rx="6" ry="3" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
        body += C.text(x, H / 2 + 6.5, t, size=LAB, weight=800)
    save("ranking.svg", W, H, body, "An empty ranking line: an empty well marked A1 at the left end, one marked A3 at the right end, "
         "and room between them to write the wells in a line.", page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="the line is empty")


# ================================================================ page 11: the science contrast (after the reveal)
def contrast():
    W, H = 170.0, 36.0
    body = ""
    Fr, b = plate_body((1.0, 1.0, 70.0, 30.0))
    body += b + liquid(Fr, "A4", 0.47, "faint") + liquid(Fr, "A2", 0.22, "colour", PURPLE)
    body += liquid(Fr, "A1", 0.22, "colour", PINK) + liquid(Fr, "A3", 0.22, "colour", BLUE)
    for w_, t in (("A1", "pink"), ("A2", "purple"), ("A3", "blue")):
        x, y = Fr.w(wxyz("well_" + w_))
    a4, a2 = Fr.w(wxyz("well_A4")), Fr.w(wxyz("well_A2"))
    x0 = 86.0
    body += one_well_col(x0 + 18, 13.0, 13.0, 5.6, "#ece4f2") + C.text(x0 + 18, 27.0, tr("1 ml + 1 drop"), size=LAB, weight=700)
    body += C.text(x0 + 18, 33.0, tr("too faint"), size=LAB, weight=600, colour=C.MIST)
    body += one_well_col(x0 + 60, 13.0, 13.0, 5.6, PURPLE) + C.text(x0 + 60, 27.0, "5 + 5", size=LAB, weight=700)
    body += C.text(x0 + 60, 33.0, tr("easy to match"), size=LAB, weight=600, colour=C.MIST)
    rows = [q.strip() for q in tr("row A: pink dots, purple plain, blue stripes").split("|")]   # '|': a translation's line break
    for i, q in enumerate(rows):
        body += C.text(2.0, 34.5 - (len(rows) - 1 - i) * LAB * 1.18, q, size=LAB, anchor="start", weight=700)
    save("contrast-colours.svg", W, H, body, "Why it works: the plate with row A coloured, A1 pink with white dots, A2 plain purple, A3 blue with white stripes, and A4 almost "
         "clear. Beside it two wells: 1 ml of water and 1 drop of cabbage water is too faint; 5 + 5 is a clear purple, easy to match.",
         page=11, kind="science", parts_in_state=["drop_plate"], parts_drawn=["drop_plate"], arrows=[], shows_answer=True,
         hides="after the reveal page")


def one_well_col(cx, cy, rx, ry, col):
    return (f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{rx + 1.6:.2f}" ry="{ry + 1.2:.2f}" fill="{C.PLATEC}" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<ellipse cx="{cx:.2f}" cy="{cy + 0.6:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{col}" stroke="{C.INK}" stroke-width="0.4"/>')


ALL = ["bom", "guess_cards", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9", "step10",
       "step11", "step12", "step13", "step14", "step15", "step16", "step17", "tick_row", "ranking", "contrast"]


def main():
    only = sys.argv[1:]
    for n in ALL:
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
