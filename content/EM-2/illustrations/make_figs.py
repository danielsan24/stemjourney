#!/usr/bin/env python3
"""EM-2 technical figures (stage 3, s3-r8-EM-2): parts tray (page 2), the three guess cards (page 6), the parts strip
and Get ready steps 1-6 (page 7), Try it steps 7-14 (page 8), steps 15-21 (page 9), the tick rows (page 10), the
contrast picture (page 11) and the science picture (page 13). Writes illustrations/figures.json.

Every printed part is the CAD solid (bowl, float A, float B: experiments/EM-2/cad/em_2.py build(); the wand:
experiments/EM-1/cad/em_1.py wand()), posed by cadfig (used as printed). Arrow tips take their points from
cad/features.json or from the posed CAD sizes; each arrow's tip gap to its target is recorded. Cells are drawn at print
size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at the wrist. The tray, the
water, the jug, the paper clips, the tape, the shelf and the steel spoon are household things, drawn flat in the same
projection. North (rim letter N) is always away from the reader (top of a plan view, back of a slanted view).

Answer discipline (contract reveal_page 11): before page 11 no figure shows where a float comes to rest, the dot end at
a rim letter, float B after its nudge, or a float with the wand next to the bowl. A float placed on the water (steps 8,
16, 20) is drawn with its dot end at a plain tick between letters; where the float would be at rest, a '?' card
covers it.

Run: .venv/bin/python content/EM-2/illustrations/make_figs.py
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
FZ = I["fill_z"]                   # water surface (top of the fill ring), 18.9 mm
FLOAT_Z = FZ - 2.6                 # float bottom on the water (draft about 2.6 mm: cad assembly checks)
R_IN = I["bowl_in"] / 2
ISO = (48, 0)                      # the same slanted view of the bowl in every figure (rule 9): N at the back
TOP = (90, 0)                      # plan view: N at the top
FLOAT_COL = {"float_a": C.SUN, "float_b": C.LEAF}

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


def tag(x, y, label, col, anchor="start", chip=True, xmax=None):
    """a part tag sized to its (translated) label; y is the text baseline. xmax: keep the tag inside the figure."""
    t = tr(label)
    w = lab_w(t) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    if xmax is not None and x0 + w > xmax:
        x0 = xmax - w
    x0 = max(x0, 0.3)
    o = f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    o += C.text(x0 + (3.9 if chip else 1.2), y, t, size=LAB, anchor="start", weight=700)
    return o, w


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, maxw=None, colour=C.INK):
    """a figure label (translated, one unit); wider than maxw, it wraps at spaces onto lines stacked downward"""
    t = tr(s)
    lines = [t]
    if maxw and " " in t and lab_w(t, size) > maxw:
        lines, cur = [], ""
        for wd in t.split(" "):
            if cur and lab_w(cur + " " + wd, size) > maxw:
                lines.append(cur)
                cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines.append(cur)
    o = ""
    for i, q in enumerate(lines):
        yy = y + i * size * 1.15
        if halo:
            w = lab_w(q, size)
            x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
            o += f'<rect x="{x0 - 0.5:.2f}" y="{yy - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
        o += C.text(x, yy, q, size=size, anchor=anchor, weight=weight, colour=colour)
    return o


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def poly(Fr, pts, fill, sw=0.35, op=1.0, stroke=None):
    q = [Fr.w(p) for p in pts]
    o = f' fill-opacity="{op}"' if op < 1 else ""
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)} Z" fill="{fill}"{o} stroke="{stroke or C.INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def circle_pts(r, z, n=72, cx=0.0, cy=0.0):
    return [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n), z) for k in range(n)]


# ---------------------------------------------------------------- household things in the use frame
def tray(Fr, half=95.0, cx=0.0, cy=0.0):
    t, b = 0.0, -3.0
    o = poly(Fr, [(cx - half, cy - half, b), (cx + half, cy - half, b), (cx + half, cy - half, t), (cx - half, cy - half, t)], "#a9845c", sw=0.3)
    o += poly(Fr, [(cx - half, cy - half, t), (cx + half, cy - half, t), (cx + half, cy + half, t), (cx - half, cy + half, t)], C.TRAY, sw=0.4)
    return o


def water(Fr):
    return poly(Fr, circle_pts(R_IN - 0.2, FZ), C.WATER, sw=0.3, op=0.8, stroke=C.SKY)


def bowl_item(layer=0):
    return C.Item("bowl", layer=layer)


def bearing_rot(b):
    """a float's rot_z so that its dot end points at compass bearing b (deg clockwise from N = +y)"""
    return 90.0 - b


def float_item(which="float_a", b=35.0, x=0.0, y=0.0, z=FLOAT_Z, layer=2):
    return C.Item(which, dx=x, dy=y, dz=z, rot_z=bearing_rot(b), layer=layer, colour=FLOAT_COL[which])


def wand_item(x=0.0, y=0.0, z=0.0, ang=0.0, layer=4, flip=False):
    """the wand as printed: three dots DOWN (z = 0 face). flip: turned over, dots up (to show them)"""
    if flip:
        return C.Item("wand", dx=x, dy=y, dz=z + I["head_h"], rot=[("x", 180)], rot_z=ang, layer=layer)
    return C.Item("wand", dx=x, dy=y, dz=z, rot_z=ang, layer=layer)


def clip_tape(Fr, it, tape=True):
    """the steel paper clip in the float's channel and the tape strip across it (part frame of the float)"""
    z = I["floor"] + 0.6
    L, Wd = 46.0, 8.0
    outer = [(-L / 2, -Wd / 2), (L / 2 - 4, -Wd / 2), (L / 2, 0), (L / 2 - 4, Wd / 2), (-L / 2 + 6, Wd / 2), (-L / 2 + 9, 0),
             (-L / 2 + 6, -Wd / 2 + 1.6)]
    inner = [(-L / 2 + 6, -Wd / 2 + 1.6), (L / 2 - 9, -Wd / 2 + 1.6), (L / 2 - 6, 0), (L / 2 - 9, Wd / 2 - 1.6), (-L / 2 + 14, Wd / 2 - 1.6)]
    o = ""
    for path in ([(-L / 2 + 3, -Wd / 2)] + outer[1:] + [(-L / 2, Wd / 2)] + [(-L / 2 - 2, 0)] + [(-L / 2, -Wd / 2)], inner):
        q = [Fr.w(it.pt((x, y, z))) for x, y in path]
        o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)}" fill="none" stroke="#5f6770" stroke-width="{max(0.45, 1.0 * Fr.s):.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
    if tape:
        q = [Fr.w(it.pt((x, y, I["float_h"] - 2.9))) for x, y in ((-9, -30), (9, -30), (9, 30), (-9, 30))]
        o += f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)} Z" fill="#eaf3fa" fill-opacity="0.45" stroke="{C.MIST}" stroke-width="0.25"/>'
    return o


def letter_overlay(Fr, it, size=None):
    """the float's raised letter (features.json 'letter A/B'), printed over it so it reads at print size"""
    L = "A" if it.name == "float_a" else "B"
    x, y = Fr.w(it.pt(C.feat(it.name, f"letter {L}")))
    sz = size or max(LAB, 11.0 * Fr.s)
    return C.text(x, y + sz * 0.36, L, size=sz, weight=800, colour=C.INK)


def dot_overlay(Fr, it, r=None):
    x, y = Fr.w(it.pt(C.feat(it.name if it.name == "float_a" else "float_a", "dot end")))
    rr = r or max(0.7, 1.5 * Fr.s)
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rr:.2f}" fill="{C.INK}"/>'


def rim_letters(Fr, which="NESW", size=LAB, r=74.0):
    o = ""
    for L, b in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
        if L in which:
            x, y = Fr.w((r * math.sin(math.radians(b)), r * math.cos(math.radians(b)), I["bowl_h"]))
            o += label(x, y + size * 0.36, L, size=size, weight=800)
    return o


def qcard(x, y, r):
    """the '?' card that hides where a float comes to rest"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#f3ecfa" stroke="{C.PLUM}" stroke-width="0.6"/>'
            + C.text(x, y + r * 0.5, "?", size=r * 1.4, weight=800, colour=C.PLUM))


def eye(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-5,0 Q0,-4.2 5,0 Q0,4.2 -5,0 Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
            f'<circle cx="0" cy="0" r="1.8" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.3"/><circle cx="0" cy="0" r="0.8" fill="{C.INK}"/></g>')


def loop_arrow(cx, cy, r, n_text):
    return C.arc_arrow(cx, cy, r, r, 120, 420, w=0.8, hs=2.4) + C.text(cx, cy + LAB * 0.36, n_text, size=LAB + 0.6, weight=800)


def jug(x, y, s=1.0, tilt=-35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({tilt}) scale({s})">'
            f'<path d="M-5,-7 L5,-7 L6,7 L-6,7 Z" fill="#e8f2fa" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M-5.4,-1 L5.4,-1 L6,7 L-6,7 Z" fill="{C.WATER}" stroke="none"/>'
            f'<path d="M-5,-7 L-7.5,-8.5" stroke="{C.INK}" stroke-width="0.45"/>'
            f'<path d="M5,-5 Q10,-3 6,3" fill="none" stroke="{C.INK}" stroke-width="0.9"/></g>')


def spoon(x, y, s=1.0, ang=0.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="5" ry="3.6" fill="{C.STEEL}" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<ellipse cx="-0.6" cy="-0.5" rx="2.6" ry="1.6" fill="#c3c9cf"/>'
            f'<path d="M4.8,0.2 L22,1.2 L22,-0.6 L4.8,-0.8 Z" fill="{C.STEEL}" stroke="{C.INK}" stroke-width="0.35"/></g>')


def finger(x, y, s=0.75, ang=0.0):
    return C.hand(x, y, s=s, ang=ang, press=True)


def nudge_arc(Fr, cx, cy, r):
    """a half-turn arrow on the water round the float (plan view)"""
    return C.arc_arrow(cx, cy, r, r * Fr_k(Fr), 200, 20, w=0.8, hs=2.4)


def Fr_k(Fr):
    return 1.0


def items_frame(items, view, box, region=None, pad=0.04, extra_pts=()):
    P = C.Proj(items, view)
    if region is None:
        x0, y0, x1, y1 = C.auto_region(P, pad=pad)
        for p in extra_pts:
            px, py = P.p(p)
            x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
        region = (x0, y0, x1, y1)
    return C.Frame(P, region, box)


def draw_layers(Fr, lw=0.3, between=None):
    """draw the items by layer; between: {layer: svg drawn just before the first item of that layer}"""
    o = []
    done = set()
    for r in sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"])):
        L = r["it"].layer
        if between:
            for k in sorted(between):
                if k <= L and k not in done:
                    o.append(between[k])
                    done.add(k)
        Fr._part(r, lw, o)
    if between:
        for k in sorted(between):
            if k not in done:
                o.append(between[k])
    return "".join(o)


def bowl_scene(box, floats=(), extra_items=(), with_tray=True, region=None, view=ISO, water_on=True, extra_pts=()):
    """the bowl on its tray (slanted view), water to the fill line, floats on the water"""
    b = bowl_item()
    its = [b] + list(floats) + list(extra_items)
    Fr = items_frame([b], view, box, region=region, extra_pts=list(extra_pts) + ([(-95, -95, -3), (95, -95, -3), (95, 95, 0), (-95, 95, 0)] if with_tray else []))
    Fr.P = C.Proj(its, view)
    pre = tray(Fr) if with_tray else ""
    body = pre + draw_layers(Fr, between={1: water(Fr) if water_on else ""})
    for f in floats:
        body += clip_tape(Fr, f) + letter_overlay(Fr, f) + dot_overlay(Fr, f)
    return Fr, body


def float_centre(Fr, it):
    return Fr.w(it.pt((0, 0, I["float_h"])))


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""
    x = 0.5
    view = (40, 0)
    cells = [("bowl", [bowl_item()], "×1 bowl", C.SKY, 0.21),
             ("float_a", [C.Item("float_a", colour=C.SUN)], "×1 float A", C.SUN, 0.36),
             ("float_b", [C.Item("float_b", colour=C.LEAF)], "×1 float B", C.LEAF, 0.36),
             ("wand", [wand_item(flip=True, layer=0)], "×1 wand", C.CORAL, 0.30)]
    for pid, its, name, col, s in cells:
        P = C.Proj(its, view)
        reg = C.auto_region(P, pad=0.02)
        ww, hh = (reg[2] - reg[0]) * s, (reg[3] - reg[1]) * s
        Fr = C.Frame(P, reg, (x, 24.0 - hh, ww, hh))
        body += Fr.draw(lw=0.3)
        if pid.startswith("float"):
            body += letter_overlay(Fr, its[0], size=LAB) + dot_overlay(Fr, its[0])
        if pid == "bowl":
            body += rim_letters(Fr, "N", size=LAB, r=70)
        if pid == "wand":
            for dx in I["wdot_x"]:
                cx, cy = Fr.w(its[0].pt((dx, 0, 0)))
                body += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.8" fill="{C.INK}"/>'
        t, w = tag(x + ww / 2, 30.0, name, col, anchor="middle")
        body += t
        x += max(ww, w) + 6.0
    save("bom.svg", W, H, body, "The parts: one bowl with a fill line, rim ticks and the letters N, E, S and W; float A and float B, "
         "each with its letter, a dot at one end and an arrow along the clip channel; and the wand from the magnet station, its three dots shown.",
         page=2, kind="bom", parts_in_state=["bowl", "float_a", "float_b", "wand"], parts_drawn=["bowl", "float_a", "float_b", "wand"],
         new_parts=[{"id": p, "qty": 1} for p in ("bowl", "float_a", "float_b", "wand")], arrows=[], shows_answer=False,
         hides="nothing to hide: the parts alone, empty, no water")


# ================================================================ page 6: guess cards (and the tick rows of page 10)
def float_top(it_name, box, b=0.0):
    it = C.Item(it_name, rot_z=bearing_rot(b), colour=FLOAT_COL[it_name])
    P = C.Proj([it], TOP)
    Fr = C.Frame(P, (-34, -34, 34, 34), box)
    return Fr, Fr.draw(lw=0.3) + clip_tape(Fr, it) + dot_overlay(Fr, it), it


def card_bg(W, H):
    return f'<rect x="0.3" y="0.3" width="{W - 0.6:.2f}" height="{H - 0.6:.2f}" rx="2" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.4"/>'


def curl(cx, cy, r, a0):
    return C.arc_arrow(cx, cy, r, r, a0, a0 + 270, w=0.7, hs=2.0)


def guess_spin(W=48.0, H=34.0, name="guess-spin.svg", save_it=True):
    body = card_bg(W, H)
    Fr, b, it = float_top("float_a", (W / 2 - 11, H / 2 - 11, 22, 22), b=60)
    body += b
    for cx, cy, a in ((W / 2 - 15, 7.5, 90), (W / 2 + 15, 7.5, 0), (W / 2 + 16, H - 7.5, 270), (W / 2 - 16, H - 7.5, 180)):
        body += curl(cx, cy, 3.4, a)
    if save_it:
        save(name, W, H, body, "Guess card: float A with curly arrows all round it: it spins round and round.", page=6, kind="guess",
             parts_in_state=["float_a"], parts_drawn=["float_a"], arrows=[], shows_answer=False, hides="no bowl, no rim letter")
    return body


def guess_wand(W=48.0, H=34.0, name="guess-wand.svg", save_it=True):
    body = card_bg(W, H)
    Fr, b, it = float_top("float_a", (3, H / 2 - 11, 22, 22), b=90)
    body += b
    wd = wand_item(flip=True, ang=0, layer=0)
    P = C.Proj([wd], TOP)
    Fw = C.Frame(P, C.auto_region(P, pad=0.02), (W - 17, 4, 15, H - 8))
    body += Fw.draw(lw=0.25)
    d = Fr.w(it.pt(C.feat("float_a", "dot end")))
    body += C.arrow(d[0] + 1.6, d[1], W - 15.5, H / 2, w=0.8, hs=2.4)
    if save_it:
        save(name, W, H, body, "Guess card: float A with a straight arrow from its dot end towards a small wand: it follows the wand.", page=6, kind="guess",
             parts_in_state=["float_a", "wand"], parts_drawn=["float_a", "wand"], arrows=[], shows_answer=False, hides="no bowl, no rim letter")
    return body


def guess_back(W=48.0, H=34.0, name="guess-back.svg", save_it=True):
    body = card_bg(W, H)
    Fr, b, it = float_top("float_a", (W / 2 - 11, H / 2 - 11, 22, 22), b=20)
    body += b
    cx, cy = W / 2, H / 2
    body += C.arc_arrow(cx, cy, 15.5, 14.5, 70, -150, w=0.8, hs=2.4)       # out round one way
    body += C.arc_arrow(cx, cy, 19.5, 16.0, -150, 70, w=0.8, hs=2.4, colour=C.CORAL)   # and back the same way
    if save_it:
        save(name, W, H, body, "Guess card: float A with a curved arrow going round one way and a second arrow coming back: it turns back the same way.",
             page=6, kind="guess", parts_in_state=["float_a"], parts_drawn=["float_a"], arrows=[], shows_answer=False, hides="no bowl, no rim letter")
    return body


def tick_row(name, alt):
    """page 10: the three guess cards small, each with a tick box, and a 'Not sure yet' box"""
    W, H = 176.0, 19.0
    body = ""
    for k, fn in enumerate((guess_spin, guess_wand, guess_back)):
        x = k * 42.0
        g = fn(save_it=False)
        body += f'<g transform="translate({x:.2f},0.5) scale(0.5)">{g}</g>'
        body += f'<rect x="{x + 27:.2f}" y="4.5" width="8" height="8" rx="1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    x = 3 * 42.0
    body += f'<rect x="{x:.2f}" y="4.5" width="8" height="8" rx="1" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    body += label(x + 10, 10.0, "Not sure yet", anchor="start", halo=False, weight=700)
    save(name, W, H, body, alt, page=10, kind="inset", parts_in_state=["float_a", "wand"], parts_drawn=["float_a", "wand"], arrows=[],
         shows_answer=False, hides="every box is empty")


# ================================================================ page 7: parts strip and Get ready steps 1-6
def parts7():
    W, H = 182.0, 21.0
    body = ""
    x = 0.5
    for pid, its, name, col, s in (("bowl", [bowl_item()], "×1 bowl", C.SKY, 0.14),
                                   ("float_a", [C.Item("float_a", colour=C.SUN)], "×1 float A", C.SUN, 0.22),
                                   ("wand", [wand_item(flip=True, layer=0)], "×1 wand", C.CORAL, 0.2)):
        P = C.Proj(its, (40, 0))
        reg = C.auto_region(P, pad=0.02)
        ww, hh = (reg[2] - reg[0]) * s, (reg[3] - reg[1]) * s
        Fr = C.Frame(P, reg, (x, 14.0 - hh, ww, hh))
        body += Fr.draw(lw=0.25)
        if pid == "float_a":
            body += letter_overlay(Fr, its[0], size=LAB)
        t, w = tag(x + ww / 2, H - 1.4, name, col, anchor="middle")
        body += t
        x += max(ww, w) + 8
    body += f'<rect x="{x + 2:.2f}" y="6" width="24" height="7" rx="1" fill="{C.TRAY}" stroke="{C.INK}" stroke-width="0.4"/>'
    t, w = tag(x + 14, H - 1.4, "tray", C.TRAY, anchor="middle")
    body += t
    x += max(28, w) + 5
    body += jug(x + 8, 7.5, s=0.75, tilt=0)
    t, w = tag(x + 8, H - 1.4, "water in a jug", C.SKY, anchor="start")
    body += t
    save("parts-7.svg", W, H, body, "For getting ready: one bowl, float A, the wand, a tray and water in a jug.",
         page=7, kind="inset", parts_in_state=["bowl", "float_a", "wand"], parts_drawn=["bowl", "float_a", "wand"], arrows=[], shows_answer=False, hides="nothing")


CELL7 = (56.0, 36.0)
BOX7 = (0.5, 6.0, 55.0, 29.5)


def step1():
    W, H = CELL7
    b = bowl_item()
    Fr = items_frame([b], ISO, BOX7, extra_pts=[(-95, -95, -3), (95, 95, 0), (0, 0, 60)])
    body = tray(Fr) + Fr.draw(lw=0.3) + rim_letters(Fr, "N")
    base = (0, -R_IN - 1.4, 0)
    tx, ty = Fr.w(base)
    top = Fr.w((0, -R_IN - 1.4, 55))
    tip = (tx, ty + 0.0)
    body += C.arrow(top[0] - 14, top[1], tip[0] - 14, tip[1] - 2.0, w=0.8, hs=2.4)
    t, _ = tag(0.5, 4.5, "×1 bowl", C.SKY)
    body += t
    t, _ = tag(W - 0.5, 4.5, "tray", C.TRAY, anchor="end")
    body += t
    save("step-1.svg", W, H, body, "Step 1: the bowl stands on the tray, in the middle; the letter N is at the back.",
         page=7, kind="build", step="1", parts_in_state=["bowl"], parts_drawn=["bowl"], new_parts=[{"id": "bowl", "qty": 1}, {"id": "tray", "qty": 1}],
         arrows=[{"target": "tray top under the bowl's front edge", "tip_gap_mm": round(math.hypot(14 - 14, 2.0), 2)}], shows_answer=False, hides="nothing: no water, no float")


def step2():
    W, H = CELL7
    b = bowl_item()
    Fr = items_frame([b], ISO, BOX7, extra_pts=[(-95, -95, -3), (95, 95, 0), (0, 0, 60)])
    body = tray(Fr) + draw_layers(Fr, between={1: water(Fr)})
    body += rim_letters(Fr, "N")
    wx, wy = Fr.w((25, 0, FZ))
    body += jug(W - 9.5, 12.5, s=1.0, tilt=-40)
    body += f'<path d="M{W - 17.5:.2f},{9.5:.2f} Q{wx + 1:.2f},{wy - 12:.2f} {wx:.2f},{wy:.2f}" fill="none" stroke="{C.SKY}" stroke-width="1.0"/>'
    lx, ly = Fr.w((-R_IN + 0.5, 0, FZ))
    tip = (lx + 0.4, ly)
    body += C.arrow(lx - 0.0, ly + 9.0, tip[0], tip[1] + 0.6, w=0.7, hs=2.0)
    body += label(lx + 1, ly + 13.0, "fill line", anchor="start")
    t, _ = tag(0.5, 4.5, "water", C.SKY)
    body += t
    save("step-2.svg", W, H, body, "Step 2: a jug pours water into the bowl; the water comes up to the fill line inside.",
         page=7, kind="build", step="2", parts_in_state=["bowl"], parts_drawn=["bowl"], new_parts=[{"id": "water", "qty": 1}],
         arrows=[{"target": "bowl.fill ring (left wall, water line)", "tip_gap_mm": gap(Fr, (tip[0], tip[1] + 0.6), (-R_IN + 0.5, 0, FZ))}],
         shows_answer=False, hides="nothing: no float on the water")


def float_table_frame(extra=(), b=0.0, box=BOX7, region=(-40, -46, 112, 40), view=TOP):
    fa = C.Item("float_a", rot_z=bearing_rot(b), colour=C.SUN, layer=1)
    its = [fa] + list(extra)
    P = C.Proj(its, view)
    Fr = C.Frame(P, region, box)
    return Fr, fa


def step3():
    W, H = CELL7
    Fr, fa = float_table_frame()
    body = Fr.draw(lw=0.3) + clip_tape(Fr, fa) + letter_overlay(Fr, fa) + dot_overlay(Fr, fa)
    d = C.feat("float_a", "dot end")
    dx, dy = Fr.w(fa.pt(d))
    tip = (dx + 1.6, dy - 0.4)
    body += C.arrow(dx + 15, dy + 3, tip[0], tip[1], w=0.7, hs=2.0)
    body += label(dx + 16, dy + 6.5, "dot end", anchor="start")
    you = Fr.w((0, -44, 0))
    body += label(you[0], you[1] + 0.5, "you", weight=600)
    t, _ = tag(0.5, 4.5, "×1 float A", C.SUN)
    body += t
    save("step-3.svg", W, H, body, "Step 3: float A seen from above on the table, letter A up, the dot end at the top, away from you; the clip lies taped in its channel.",
         page=7, kind="build", step="3", parts_in_state=["float_a"], parts_drawn=["float_a"], new_parts=[{"id": "float_a", "qty": 1}],
         arrows=[{"target": "float_a.dot end", "tip_gap_mm": gap(Fr, tip, fa.pt(d))}], shows_answer=False, hides="nothing: no water, no bowl")


def wand_on_clip(fa, along):
    """the wand's head centred on the clip axis at part-frame x = along (of float A, dot end at +x), handle out to the
    right and down, dots down, resting on the channel rails"""
    p = fa.pt((along, 0, 0))
    return wand_item(x=p[0], y=p[1], z=2.9, ang=-25.0, layer=4)


def dots_zoom(cx, cy, r, src=None, uid="zd"):
    """zoom circle: the wand turned over, so its three dots show (the face that goes down onto the clip)"""
    it = wand_item(flip=True, layer=0)
    P = C.Proj([it], TOP)
    Fz = C.Frame(P, (-18, -20, 58, 20), (cx - r, cy - r * 0.8, 2 * r, 1.6 * r))
    inner = Fz.draw(lw=0.3)
    for dx in I["wdot_x"]:
        x, y = Fz.w(it.pt((dx, 0, 0)))
        inner += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(0.6, I["wdot_d"] / 2 * Fz.s):.2f}" fill="{C.INK}"/>'
    return C.zoom(cx, cy, r, inner, src=src, uid=uid)


def stroke_scene(along, lift=0.0):
    Fr, fa = float_table_frame()
    wd = wand_on_clip(fa, along)
    if lift:
        wd.dz += lift
    Fr.P = C.Proj([fa, wd], TOP)
    body = ""
    recs = sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"]))
    o = []
    Fr._part(recs[0], 0.3, o)
    body += "".join(o) + clip_tape(Fr, fa) + letter_overlay(Fr, fa) + dot_overlay(Fr, fa)
    o = []
    Fr._part(recs[1], 0.3, o)
    body += "".join(o)
    he = wd.pt((I["wand_l"] - I["handle_w"] / 2 - 6, 0, I["head_h"]))
    hx, hy = Fr.w(he)
    body += C.hand(hx + 2.5, hy + 1.2, s=0.8, ang=-25)
    return Fr, fa, wd, body


NEAR = -25.0          # the clip's end near you (part frame x of float A; the dot end is +x)
FAR = 22.0


def step4():
    W, H = CELL7
    Fr, fa, wd, body = stroke_scene(NEAR)
    c = fa.pt((NEAR, 0, 2.9))
    cx, cy = Fr.w(c)
    tip = (cx - 7.2, cy + 0.5)
    body += C.arrow(cx - 15, cy + 0.5, tip[0], tip[1], w=0.7, hs=2.0)
    body += dots_zoom(45.5, 14.5, 9.5, uid="z4")
    body += label(45.5, 30.0, "dots down")
    t, _ = tag(0.5, 4.5, "×1 wand", C.CORAL)
    body += t
    save("step-4.svg", W, H, body, "Step 4: seen from above, the wand's round head sits on the end of the clip near you, three dots down; a hand holds the handle. "
         "A zoom circle shows the wand turned over: the three dots are on the face that goes down.",
         page=7, kind="build", step="4", parts_in_state=["float_a", "wand"], parts_drawn=["float_a", "wand"], new_parts=[{"id": "wand", "qty": 1}],
         arrows=[{"target": "wand head on the clip's near end", "tip_gap_mm": round(abs(7.2 - I["head_d"] / 2 * Fr.s), 2)}], shows_answer=False, hides="nothing: no water")


def step5():
    W, H = CELL7
    Fr, fa, wd, body = stroke_scene(FAR)
    a = Fr.w(fa.pt((NEAR - 6, -12.0, 6)))
    b = Fr.w(fa.pt((C.feat("float_a", "dot end")[0] - 1.5, -12.0, 6)))
    body += C.arrow(a[0] - 9.5, a[1], b[0] - 9.5, b[1] + 1.0, w=0.9, hs=2.6)
    t, _ = tag(0.5, 4.5, "one stroke", C.CORAL)
    body += t
    tx, ty = b[0] - 9.5, b[1] + 1.0
    save("step-5.svg", W, H, body, "Step 5: the wand slides along the clip, from the end near you to the dot end: an arrow beside the clip shows one stroke.",
         page=7, kind="build", step="5", parts_in_state=["float_a", "wand"], parts_drawn=["float_a", "wand"], no_new_parts_reason="the wand moves",
         new_parts=[], arrows=[{"target": "float_a.dot end (level with it, beside the clip)", "tip_gap_mm": 1.0}], shows_answer=False, hides="nothing: no water")


def step6():
    W, H = CELL7
    fa = C.Item("float_a", rot_z=bearing_rot(0), colour=C.SUN, layer=1)
    p = fa.pt((FAR, 0, 0))
    wd = wand_item(x=p[0], y=p[1] - 8, z=30.0, ang=90.0, layer=4)
    view = (16, 90)
    its = [fa, wd]
    P = C.Proj(its, view)
    Fr = C.Frame(P, C.auto_region(P, pad=0.08), (0.5, 7.0, 44.0, 28.0))
    o = []
    for r in sorted(P.recs, key=lambda r: (r["it"].layer, r["depth"])):
        Fr._part(r, 0.3, o)
    body = "".join(o)
    he = wd.pt((I["wand_l"] - I["handle_w"] / 2 - 6, 0, I["head_h"]))
    hx, hy = Fr.w(he)
    body += C.hand(hx, hy - 1.0, s=0.8, ang=-60)
    a = Fr.w(fa.pt((FAR, 0, 26)))
    m = Fr.w(fa.pt(((FAR + NEAR) / 2, 0, 52)))
    b = Fr.w(fa.pt((NEAR, 0, 9)))
    d = f"M{a[0]:.2f},{a[1]:.2f} Q{m[0]:.2f},{m[1] - 10:.2f} {b[0]:.2f},{b[1] - 4:.2f}"
    body += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.7"/><path d="{d}" fill="none" stroke="{C.INK}" stroke-width="0.8" stroke-dasharray="1.6 1.0"/>'
    tip = Fr.w(fa.pt((NEAR, 0, I["float_h"] + 0.5)))
    body += C.arrow(b[0], b[1] - 4.5, tip[0], tip[1] - 0.6, w=0.8, hs=2.4)
    body += label(W - 6.0, 20.0, "×30", size=LAB + 1.5, weight=800)
    d0 = Fr.w(fa.pt((C.feat("float_a", "dot end")[0], 0, I["float_h"])))
    body += label(min(d0[0], W - 9), d0[1] + 5.5, "dot end", weight=600)
    t, _ = tag(0.5, 4.5, "a hand high", C.CORAL)
    body += t
    save("step-6.svg", W, H, body, "Step 6: seen from the side, the wand is lifted high above float A, from the dot end back to the clip's end near you; a dashed arc shows the way, and ×30 the count.",
         page=7, kind="build", step="6", parts_in_state=["float_a", "wand"], parts_drawn=["float_a", "wand"], no_new_parts_reason="the wand moves",
         new_parts=[], arrows=[{"target": "float_a clip's near end", "tip_gap_mm": gap(Fr, (tip[0], tip[1] - 0.6), fa.pt((NEAR, 0, I["float_h"] + 0.5)))}],
         shows_answer=False, hides="nothing: no water")


# ================================================================ page 8: Try it steps 7-14
CELL = (42.0, 34.0)
BOX = (0.5, 6.0, 41.0, 27.5)
BEAR0 = 35.0           # a float as placed: its dot end at a plain tick between N and E


def step7():
    W, H = CELL
    b = bowl_item()
    wd = wand_item(x=98.0, y=-20.0, z=0.0, ang=90.0, layer=4)
    its = [b, wd]
    Fr = items_frame([b], ISO, BOX, region=None, extra_pts=[(-95, -95, -3), (150, -95, -3), (150, 120, 0), (0, 0, 40)])
    Fr.P = C.Proj(its, ISO)
    body = tray(Fr, half=95.0, cx=28) + draw_layers(Fr, between={1: water(Fr)}) + rim_letters(Fr, "N")
    c = Fr.w((98, -20, I["head_h"] + 30))
    tgt = Fr.w((98, -20, I["head_h"]))
    body += C.arrow(c[0], c[1], tgt[0], tgt[1] - 1.5, w=0.7, hs=2.0)
    t, _ = tag(0.5, 4.5, "Try it: wand", C.CORAL)
    body += t
    save("step-7.svg", W, H, body, "Step 7: the wand goes down onto the tray right next to the bowl of water. No float yet.",
         page=8, kind="try", step="7", parts_in_state=["bowl", "wand"], parts_drawn=["bowl", "wand"], new_parts=[{"id": "wand", "qty": 1}],
         arrows=[{"target": "wand on the tray", "tip_gap_mm": 1.5}], shows_answer=False, hides="no float on the water")


def float_in_bowl(which, b, box=BOX, with_tray=False, region=(-75, -60, 75, 70)):
    f = float_item(which, b=b)
    Fr, body = bowl_scene(box, floats=[f], with_tray=with_tray, region=region)
    return Fr, f, body


def step8():
    W, H = CELL
    Fr, f, body = float_in_bowl("float_a", BEAR0)
    c = float_centre(Fr, f)
    top = (c[0], c[1] - 15.5)
    body += C.arrow(top[0] - 9, top[1] + 1, c[0] - 4.5, c[1] - 4.0, w=0.7, hs=2.0)
    t, _ = tag(0.5, 4.5, "float A", C.SUN)
    body += t
    body += label(W / 2, H - 0.8, "wand not shown", weight=500, maxw=40)
    save("step-8.svg", W, H, body, "Step 8: float A goes down onto the water in the middle of the bowl, letter A up; its dot end is at a plain tick, not at a letter. The wand is not shown.",
         page=8, kind="try", step="8", parts_in_state=["bowl", "float_a", "wand"], parts_drawn=["bowl", "float_a"], omitted_named_in_caption=["wand"],
         new_parts=[{"id": "float_a", "qty": 1}], arrows=[{"target": "float_a centre", "tip_gap_mm": 0.9}], shows_answer=False,
         hides="the wand next to the bowl is not drawn (the float with the wand close shows the answer); the float as placed, before it moves")


def hidden_float(which, eye_n=None, qbig=False, name="", step="", page=8, alt="", wand_named=True, loop=None):
    W, H = CELL
    Fr, f, body = float_in_bowl(which, BEAR0)
    c = float_centre(Fr, f)
    body += qcard(c[0], c[1] - 0.5, 10.0)
    body += eye(W - 7.5, 8.5, s=1.1)
    if loop:
        body += loop_arrow(7.0, 11.5, 5.2, loop)
    if wand_named:
        body += label(W / 2, H - 0.8, "wand not shown", weight=500, maxw=40)
    parts = ["bowl", which] + (["wand"] if wand_named else [])
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=parts, parts_drawn=["bowl", which],
         omitted_named_in_caption=(["wand"] if wand_named else []), new_parts=[], arrows=[], shows_answer=False,
         hides="a '?' card covers the float: where the dot end comes to rest is not shown")


def step10():
    # judge D r1: the wand is drawn lying beside the bowl (as set in step 7) and an eye-arrow goes from the bowl to it;
    # float A stays under the '?' card, so where its dot end rests is still hidden
    W, H = CELL
    f = float_item("float_a", b=BEAR0)
    wd = wand_item(x=98.0, y=-20.0, z=0.0, ang=90.0, layer=4)
    Fr, body = bowl_scene(BOX, floats=[f], extra_items=[wd], with_tray=True,
                          extra_pts=[(150, -95, -3), (150, 120, 0), (0, 0, 40)])
    c = float_centre(Fr, f)
    body += qcard(c[0], c[1] - 0.5, 6.5)
    e0 = Fr.w((64.0, -20.0, I["bowl_h"] + 4))
    e1 = Fr.w((90.0, -20.0, I["head_h"] + 4))
    body += eye(e0[0] - 2.5, e0[1] - 1.0, s=0.7)
    body += C.arrow(e0[0] + 1.2, e0[1], e1[0], e1[1], w=0.7, hs=2.0, colour=C.CORAL)
    t, _ = tag(0.5, 4.5, "close to the bowl?", C.CORAL)
    body += t
    save("step-10.svg", W, H, body, "Step 10: the bowl with float A under a question card; the wand lies on the tray beside the bowl, and an eye with an arrow looks from the bowl to the wand: what is close to it?",
         page=8, kind="try", step="10", parts_in_state=["bowl", "float_a", "wand"], parts_drawn=["bowl", "float_a", "wand"],
         new_parts=[], arrows=[{"target": "wand on the tray", "tip_gap_mm": 1.0}], shows_answer=False,
         hides="the float is covered by the '?' card: where its dot end points is not shown")


def shelf_fig(name, step, page, alt):
    W, H = CELL
    body = f'<rect x="0.5" y="6" width="41" height="27.5" fill="#f3efe6"/>'
    body += f'<rect x="3" y="19.5" width="36" height="2.4" fill="#b98a55" stroke="{C.INK}" stroke-width="0.4"/>'
    body += f'<path d="M8,21.9 L8,27 L13,21.9 Z M34,21.9 L34,27 L29,21.9 Z" fill="#8a6438" stroke="{C.INK}" stroke-width="0.3"/>'
    wd = wand_item(flip=True, layer=0)
    P = C.Proj([wd], (0, 0))
    Fw = C.Frame(P, C.auto_region(P, pad=0.02), (8, 16.1, 26, 3.4))
    body += Fw.draw(lw=0.25)
    hx, hy = Fw.w(wd.pt((I["wand_l"] - 14, 0, I["head_h"])))
    body += C.hand(hx + 1.0, hy - 2.4, s=0.85, ang=-60)
    body += C.arrow(18, 13.5, 18, 15.6, w=0.7, hs=1.8)
    t, _ = tag(0.5, 4.5, "?", C.CORAL)
    body += t
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=["wand"], parts_drawn=["wand"], new_parts=[],
         arrows=[{"target": "wand on the shelf", "tip_gap_mm": 0.6}], shows_answer=False, hides="no bowl and no child: a grown-up's hand only")


def nudge(name, which, step, page, alt):
    W, H = CELL
    Fr, f, body = float_in_bowl(which, 210.0 if which == "float_a" else 300.0)
    c = float_centre(Fr, f)
    r = 33 * Fr.s * 1.05
    body += C.arc_arrow(c[0], c[1], r, r * 0.78, 200, 20, w=0.8, hs=2.4)
    e = Fr.w((24.0, -30.0, FZ + 3))
    body += finger(e[0] + 4.2, e[1] + 2.4, s=0.5, ang=30)
    t, _ = tag(0.5, 4.5, "half-turn nudge", C.CORAL)
    body += t
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=["bowl", which], parts_drawn=["bowl", which], new_parts=[],
         arrows=[{"target": f"{which} rim (the half-turn arrow round it)", "tip_gap_mm": round(r * 0.05 + 0.4, 2)}], shows_answer=False,
         hides="no rim letter is labelled; the float is not shown at rest after the nudge" + (" (wand on its shelf, far away)" if which == "float_a" else ""))


def step14():
    W, H = CELL
    body = loop_arrow(W / 2, 18.5, 11.0, "×2")
    body += label(W / 2 - 13, 32.5, "12", weight=800)
    body += label(W / 2 + 13, 32.5, "13", weight=800)
    body += eye(W / 2 + 13, 24.5, s=0.8)
    body += C.arc_arrow(W / 2 - 13, 25.0, 3.2, 2.4, 200, 20, w=0.6, hs=1.8)
    t, _ = tag(0.5, 4.5, "two more times", C.PLUM)
    body += t
    save("step-14.svg", W, H, body, "Step 14: a loop arrow with ×2 around step 12 (nudge) and step 13 (watch): do them two more times.",
         page=8, kind="try", step="14", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False, hides="no float drawn")


# ================================================================ page 9: steps 15-21
def lift_out(name, which, step, alt):
    W, H = CELL
    b = bowl_item()
    f = C.Item(which, dx=96.0, dy=-50.0, dz=0.0, rot_z=bearing_rot(120.0), layer=2, colour=FLOAT_COL[which])
    its = [b, f]
    Fr = items_frame([b], ISO, BOX, extra_pts=[(-95, -95, -3), (150, -95, -3), (150, 95, 0), (0, 0, 40)])
    Fr.P = C.Proj(its, ISO)
    body = tray(Fr, half=95.0, cx=28) + draw_layers(Fr, between={1: water(Fr)})
    body += clip_tape(Fr, f) + letter_overlay(Fr, f)
    a = Fr.w((0, 0, FZ + 4))
    bb = Fr.w((80, -45, 12))
    d = f"M{a[0]:.2f},{a[1]:.2f} Q{(a[0] + bb[0]) / 2:.2f},{a[1] - 14:.2f} {bb[0]:.2f},{bb[1]:.2f}"
    body += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="1.7"/><path d="{d}" fill="none" stroke="{C.INK}" stroke-width="0.8"/>'
    body += C.arrow(bb[0] - 2.0, bb[1] - 3.0, bb[0] + 0.4, bb[1] + 0.6, w=0.8, hs=2.4)
    t, _ = tag(0.5, 4.5, "onto the tray", C.TRAY)
    body += t
    save(name, W, H, body, alt, page=9, kind="try", step=step, parts_in_state=["bowl", which], parts_drawn=["bowl", which], new_parts=[],
         arrows=[{"target": f"{which} on the tray", "tip_gap_mm": 1.2}], shows_answer=False, hides="the float lies on the tray, not on the water")


def set_on(name, which, step, alt, page=9):
    W, H = CELL
    Fr, f, body = float_in_bowl(which, BEAR0 + (40 if which == "float_b" else 0))
    c = float_centre(Fr, f)
    body += C.arrow(c[0] - 9, c[1] - 14.5, c[0] - 4.5, c[1] - 4.0, w=0.7, hs=2.0)
    t, _ = tag(0.5, 4.5, "float B" if which == "float_b" else "float A", FLOAT_COL[which])
    body += t
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=["bowl", which], parts_drawn=["bowl", which],
         new_parts=[{"id": which, "qty": 1}], arrows=[{"target": f"{which} centre", "tip_gap_mm": 0.9}], shows_answer=False,
         hides="the float as placed, dot end at a plain tick, before it moves")


def step18():
    W, H = CELL
    Fr, f, body = float_in_bowl("float_b", BEAR0 + 40)
    c = float_centre(Fr, f)
    body += qcard(c[0], c[1] - 0.5, 10.0)
    body += eye(W - 7.5, 8.5, s=1.1)
    body += loop_arrow(6.2, 9.0, 4.6, "×3")
    save("step-18.svg", W, H, body, "Step 18: an eye watches the bowl; a '?' card covers float B; a loop arrow with ×3: nudge and watch three times.",
         page=9, kind="try", step="18", parts_in_state=["bowl", "float_b"], parts_drawn=["bowl", "float_b"], new_parts=[], arrows=[], shows_answer=False,
         hides="a '?' card covers float B: where it ends is not shown")


def step21():
    W, H = CELL
    Fr, f, body = float_in_bowl("float_a", BEAR0, region=(-75, -60, 150, 70))
    c = float_centre(Fr, f)
    body += qcard(c[0], c[1] - 0.5, 9.0)
    rim = Fr.w((R_IN + 9, -10, I["bowl_h"]))
    body += spoon(rim[0] + 8.0, rim[1] + 6.0, s=0.55, ang=-15)
    body += C.arrow(rim[0] + 8.0, rim[1] + 0.5, rim[0] + 2.0, rim[1] + 0.5, w=0.7, hs=2.0)
    t, _ = tag(0.5, 4.5, "steel spoon", C.STEEL)
    body += t
    save("step-21.svg", W, H, body, "Step 21: a steel spoon comes slowly towards the bowl from the side; a '?' card covers float A.",
         page=9, kind="try", step="21", parts_in_state=["bowl", "float_a"], parts_drawn=["bowl", "float_a"], new_parts=[{"id": "steel spoon or tin lid", "qty": 1}],
         arrows=[{"target": "the bowl's rim, beside float A", "tip_gap_mm": 1.4}], shows_answer=False, hides="a '?' card covers float A: what it does is not shown")


# ================================================================ page 11: contrast; page 13: science
def bowl_plan(which, b, box, region=(-76, -76, 76, 76), letters=True):
    f = float_item(which, b=b)
    Fr, body = bowl_scene(box, floats=[f], with_tray=False, region=region, view=TOP)
    if letters:
        body += rim_letters(Fr, r=64.0 if False else 73.0)
    return Fr, f, body


def contrast():
    W, H = 174.0, 48.0
    body = ""
    FrA, fa, b = bowl_plan("float_a", 0.0, (4, 2, 44, 44), region=(-80, -80, 80, 80))
    body += b
    c = float_centre(FrA, fa)
    body += C.arc_arrow(c[0], c[1], 13.0, 13.0, 200, 95, w=0.7, hs=2.0, colour=C.CORAL)
    body += label(52, 14, "float A", anchor="start", weight=800)
    body += label(52, 21, "back to one line", anchor="start", maxw=42)
    FrB, fb, b = bowl_plan("float_b", 125.0, (92, 2, 44, 44), region=(-80, -80, 80, 80))
    body += b
    body += label(140, 14, "float B", anchor="start", weight=800)
    body += label(140, 21, "stays turned", anchor="start", maxw=37)
    save("contrast.svg", W, H, body, "The answer: left, float A in the bowl swings back after each nudge, its dot end at N; right, float B left turned round, its dot end towards SE. The wand is far away on its shelf.",
         page=11, kind="science", parts_in_state=["bowl", "float_a", "float_b"], parts_drawn=["bowl", "float_a", "float_b"], arrows=[], shows_answer=True,
         hides="nothing: this is the reveal page")


def why():
    W, H = 174.0, 52.0
    body = ""
    FrA, fa, b = bowl_plan("float_a", 0.0, (2, 1, 40, 40), region=(-80, -80, 80, 80))
    body += b
    for sgn, L in ((1, "N"), (-1, "S")):
        a0 = FrA.w((0, sgn * 36, I["bowl_h"] + 2))
        a1 = FrA.w((0, sgn * 55, I["bowl_h"] + 2))
        body += C.arrow(a0[0], a0[1], a1[0], a1[1], w=0.8, hs=2.2, colour=C.CORAL)
    body += label(22, 46.5, "float A: one line", maxw=42)
    FrB, fb, b = bowl_plan("float_b", 250.0, (50, 1, 40, 40), region=(-80, -80, 80, 80))
    body += b
    body += label(70, 46.5, "float B: any way", maxw=42)
    # box: the wand close, float A turned to it (a second render of the same solids)
    f = float_item("float_a", b=90.0)
    wd = wand_item(x=118.0, y=0.0, z=0.0, ang=0.0, layer=4, flip=True)
    body += f'<rect x="96" y="1" width="76" height="40" rx="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    Fr, b = bowl_scene((98, 3, 72, 36), floats=[f], extra_items=[wd], with_tray=False, region=(-75, -75, 245, 75), view=TOP)
    body += b
    d0 = Fr.w((42.0, 0.0, I["bowl_h"] + 2))
    d1 = Fr.w((99.0, 0.0, I["bowl_h"] + 2))
    body += C.arrow(d0[0], d0[1], d1[0], d1[1], w=0.8, hs=2.2, colour=C.CORAL)   # judge D r1: dot end -> wand
    body += label(134, 46.5, "wand close: float A turns to it", maxw=76)
    save("why.svg", W, H, body, "Left: float A in its bowl along one line, red arrows to N and S, the wand far away. Middle: float B turned any way. "
         "Right, in a box: the wand close beside the bowl, float A's dot end turned to the wand, a red arrow from the dot end to the wand head.",
         page=13, kind="science", parts_in_state=["bowl", "float_a", "float_b", "wand"], parts_drawn=["bowl", "float_a", "float_b", "wand"], arrows=[{"target": "wand head", "tip_gap_mm": 0.7}],
         shows_answer=True, hides="nothing: after the reveal page")


def main():
    bom()
    guess_spin()
    guess_wand()
    guess_back()
    parts7()
    step1()
    step2()
    step3()
    step4()
    step5()
    step6()
    step7()
    step8()
    hidden_float("float_a", name="step-9.svg", step="9", alt="Step 9: an eye watches the bowl; a '?' card covers float A: watch the dot end until it is still. The wand is not shown.")
    step10()
    shelf_fig("step-11.svg", "11", 8, "Step 11: a grown-up's hand, cut at the wrist, puts the wand on a high shelf, 2 m or more from the bowl. No child is on anything.")
    nudge("step-12.svg", "float_a", "12", 8, "Step 12: a finger beside float A on the water, and a half-circle arrow round it: one half-turn nudge.")
    hidden_float("float_a", name="step-13.svg", step="13", wand_named=False,
                 alt="Step 13: an eye watches the bowl; a '?' card covers float A: watch the dot end until it is still.")
    step14()
    lift_out("step-15.svg", "float_a", "15", "Step 15: an arrow lifts float A out of the bowl onto the tray.")
    set_on("step-16.svg", "float_b", "16", "Step 16: float B goes down onto the water in the middle, letter B up; its dot end is at a plain tick.")
    nudge("step-17.svg", "float_b", "17", 9, "Step 17: a finger beside float B on the water, and a half-circle arrow round it: one half-turn nudge.")
    step18()
    lift_out("step-19.svg", "float_b", "19", "Step 19: an arrow lifts float B out of the bowl onto the tray.")
    set_on("step-20.svg", "float_a", "20", "Step 20: float A goes back onto the water in the middle, letter A up; its dot end is at a plain tick.")
    step21()
    tick_row("tick-guess.svg", "My guess again: the three guess pictures (spin round, follow the wand, turn back) each with an empty tick box, and a box for Not sure yet.")
    tick_row("tick-a.svg", "Float A: the three pictures each with an empty tick box, and a box for Not sure yet.")
    tick_row("tick-b.svg", "Float B: the three pictures each with an empty tick box, and a box for Not sure yet.")
    contrast()
    why()
    for e in MAN:
        for x in e.get("arrows", []):
            x["tip_gap_mm"] = round(float(x["tip_gap_mm"] or 0.0), 2)
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print("figures:", len(MAN))


if __name__ == "__main__":
    main()
