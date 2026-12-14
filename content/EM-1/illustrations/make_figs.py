#!/usr/bin/env python3
"""EM-1 technical figures (stage 3, s3-r7-EM-1): parts tray (page 2), the three guess cards (page 6), the parts strip,
build steps 1-4 and the check (page 7), Try it steps 5-8 (page 8), steps 9-12 (page 9), the small guess-card copies
(page 10) and the gap-contrast science picture (page 13). Writes illustrations/figures.json.

Every printed part is the CAD solid (experiments/EM-1/cad/em_1.py build()), turned to its use pose by cadfig.posed
(the print notes' orientation, turned over). Arrow tips take their points from cad/features.json or from the posed
CAD sizes; each arrow's tip gap to its target is recorded. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm =
11.06 pt. No characters; a hand is cadfig.hand(), cut at the wrist. The card, the card walls, the tape and the pencil
are household things, drawn flat in the same projection.

The wand's three dots are on its magnet face (cad: the skin face). In use that face is UP, against the card: every
figure draws the wand dots-up, and the zoom circle shows the dots on the top face.

Before page 11 no figure shows a capsule or the runner following or staying behind: a "?" sits over it.

Run: .venv/bin/python content/EM-1/illustrations/make_figs.py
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
FH = I["frame_h"]                  # rim top (card underside), 28 mm
CZ = FH + C.CARD_T                 # card top
ISO = (28, -24)                    # the same view of the maze in every iso figure (rule 9)
SIDE = (0, 0)                      # side views: straight from the front (the card is a thin strip, the wand below it)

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
    """a part tag sized to its (translated) label; y is the text baseline. A translated label may break with '|'
    (lines stacked down, the first on baseline y). xmax: keep the tag's right edge inside the figure."""
    t = tr(label)
    ls = [p.strip() for p in t.split("|")]
    dh = (len(ls) - 1) * LAB * 1.05
    w = max(lab_w(p) for p in ls) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    if xmax is not None and x0 + w > xmax:
        x0 = xmax - w
    o = f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="{4.9 + dh:g}" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    for i, p in enumerate(ls):
        o += C.text(x0 + (3.9 if chip else 1.2), y + i * LAB * 1.05, p, size=LAB, anchor="start", weight=700)
    return o, w


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, maxw=None):
    t = tr(s)
    if maxw and t != s and "|" not in t and " " in t and lab_w(t, size) > max(maxw, lab_w(s, size) + 0.3):   # a longer translation wraps
        t = t[:t.rindex(" ")] + "|" + t[t.rindex(" ") + 1:]
    if "|" in t:   # a translated label may break with '|': lines stacked downward, the first on baseline y
        ls = [q.strip() for q in t.split("|")]
        return "".join(label(x, y + i * size * 1.12, q, anchor, size, weight, halo) for i, q in enumerate(ls))
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight)


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def poly(Fr, pts, fill, sw=0.35, op=1.0, stroke=None):
    q = [Fr.w(p) for p in pts]
    o = f' fill-opacity="{op}"' if op < 1 else ""
    return f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)} Z" fill="{fill}"{o} stroke="{stroke or C.INK}" stroke-width="{sw}" stroke-linejoin="round"/>'


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


# ---------------------------------------------------------------- household things in the use frame
HALF = I["card_w"] / 2
CAPS = [f"capsule_{L}" for L in "RPCFK"]
# the maze: six card walls (80 mm, each an L with its foot on the card) and the path between them (card coordinates)
WALLS = [((-28, -70), (-28, 10)), ((28, -10), (28, 70)), ((-68, 30), (12, 30)), ((-5, -70), (-5, 10)),
         ((-10, -62), (70, -62)), ((62, -40), (62, 40))]
PATH = [(-48, -58), (-48, 18), (12, 18), (12, -50), (45, -50), (45, 58)]
WALL_H = 10.0


def card(Fr, z=FH, half=HALF, op=1.0):
    """the card square lying on the rim: top face and the two front edges"""
    t = z + C.CARD_T
    o = poly(Fr, [(-half, -half, z), (half, -half, z), (half, -half, t), (-half, -half, t)], C.CARD_D, op=op)
    o += poly(Fr, [(half, -half, z), (half, half, z), (half, half, t), (half, -half, t)], C.CARD_D, op=op)
    o += poly(Fr, [(-half, -half, t), (half, -half, t), (half, half, t), (-half, half, t)], C.CARD, op=op)
    return o


def tape(Fr, cx, cy, ang, z=CZ, L=22.0, W=7.0):
    a = math.radians(ang)
    ux, uy, vx, vy = math.cos(a) * L / 2, math.sin(a) * L / 2, -math.sin(a) * W / 2, math.cos(a) * W / 2
    pts = [(cx - ux - vx, cy - uy - vy, z + 0.05), (cx + ux - vx, cy + uy - vy, z + 0.05), (cx + ux + vx, cy + uy + vy, z + 0.05), (cx - ux + vx, cy - uy + vy, z + 0.05)]
    return poly(Fr, pts, "#cfe6f5", sw=0.3, op=0.85, stroke=C.MIST)


def corner_tapes(Fr):
    return tape(Fr, -HALF + 4, -HALF + 4, 45) + tape(Fr, HALF - 4, HALF - 4, 45)


def wall(Fr, a, b, z=CZ, side=1, taped=True):
    """one L card wall standing on the card along a-b; its foot (10 mm) lies flat on one side"""
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L * side, (x1 - x0) / L * side
    o = poly(Fr, [(x0, y0, z), (x1, y1, z), (x1 + nx * 9, y1 + ny * 9, z), (x0 + nx * 9, y0 + ny * 9, z)], C.CARD_D, sw=0.3)
    if taped:
        cx, cy = (x0 + x1) / 2 + nx * 4.5, (y0 + y1) / 2 + ny * 4.5
        o += tape(Fr, cx, cy, math.degrees(math.atan2(y1 - y0, x1 - x0)), z=z + 0.1, L=L * 0.95, W=6.0)
    o += poly(Fr, [(x0, y0, z), (x1, y1, z), (x1, y1, z + WALL_H), (x0, y0, z + WALL_H)], "#e8cfa6", sw=0.35)
    return o


def wall_order(Fr, ks):
    return sorted(ks, key=lambda k: Fr.P.depth(((WALLS[k][0][0] + WALLS[k][1][0]) / 2, (WALLS[k][0][1] + WALLS[k][1][1]) / 2, CZ)))


def walls(Fr, n=6):
    return "".join(wall(Fr, *WALLS[k]) for k in wall_order(Fr, range(n)))


def letters(Fr, its, size=4.0):
    """the raised letter on each capsule's top (features.json 'letter X'), printed over it so it reads at print size"""
    o = ""
    for it in its:
        if not it.name.startswith("capsule"):
            continue
        L = it.name[-1]
        x, y = Fr.w(it.pt(C.feat(it.name, f"letter {L}")))
        o += C.text(x, y + size * 0.36, L, size=size, weight=800, colour=C.INK)
    return o


def path_line(Fr, pts=PATH, z=CZ, col=C.MIST, w=0.7, dash=True):
    q = [Fr.w((x, y, z + 0.05)) for x, y in pts]
    d = ' stroke-dasharray="1.6 1.0"' if dash else ""
    o = f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in q)}" fill="none" stroke="{col}" stroke-width="{w}"{d} stroke-linecap="round"/>'
    sx, sy = q[0]
    ex, ey = q[-1]
    o += f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="1.4" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.3"/>'
    o += (f'<path d="M{ex:.2f},{ey:.2f} L{ex:.2f},{ey - 6:.2f}" stroke="{C.INK}" stroke-width="0.4"/>'
          f'<path d="M{ex:.2f},{ey - 6:.2f} L{ex + 3.6:.2f},{ey - 5:.2f} L{ex:.2f},{ey - 4:.2f} Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.25"/>')
    return o


def items_frame(items, view, box, region=None, pad=0.04, extra_pts=()):
    P = C.Proj(items, view)
    if region is None:
        x0, y0, x1, y1 = C.auto_region(P, pad=pad)
        for p in extra_pts:
            px, py = P.p(p)
            x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
        region = (x0, y0, x1, y1)
    return C.Frame(P, region, box)


def frame_item(ghost=False):
    return C.Item("rim_frame", ghost=ghost, layer=0)


def capsule_item(L, x=0.0, y=0.0, z=CZ):
    return C.Item(f"capsule_{L}", mesh=f"capsule_{L}", colour=C.SUN, dx=x, dy=y, dz=z, layer=3)


def tile_item(k, x=0.0, y=0.0, z=CZ):
    return C.Item("tile", mesh="tile", dx=x, dy=y, dz=z + k * I["tile_h"], layer=2)


def wand_item(x=0.0, y=0.0, z=None, layer=1):
    z = FH - I["head_h"] if z is None else z          # top face (dots up) touching the card underside
    return C.Item("wand", mesh="wand", dx=x, dy=y, dz=z, layer=layer)


def dots_2d(Fr, it, r=None):
    """the three dots on the wand's top (magnet) face, at their CAD places"""
    o = ""
    for dx in I["dot_x"]:
        cx, cy = Fr.w(it.pt((dx, 0, I["head_h"])))
        rr = r or max(0.6, I["dot_d"] / 2 * Fr.s)
        o += f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rr:.2f}" fill="{C.INK}"/>'
    return o


def dots_zoom(cx, cy, r, src=None, uid="zd"):
    """zoom circle: the wand's head and handle seen from above, magnet face up, three dots"""
    it = C.Item("wand", mesh="wand")
    P = C.Proj([it], (90, 0))
    reg = (-18, -20, 58, 20)
    Fz = C.Frame(P, reg, (cx - r, cy - r * 0.8, 2 * r, 1.6 * r))
    inner = Fz.draw(lw=0.3) + dots_2d(Fz, it)
    return C.zoom(cx, cy, r, inner, src=src, uid=uid)


def slide_arrow(x0, y, x1, w=0.9):
    return C.arrow(x0, y, x1, y, w=w, hs=2.6)


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 31.0
    body = ""
    s = 0.16
    x = 0.5
    view = (30, -20)
    cells = [("rim_frame", [frame_item()], "×1 rim frame", C.SKY, 1.0),
             ("tile", [C.Item("tile", mesh="tile")], "×4 tile", C.LEAF, 1.5),
             ("wand", [C.Item("wand", mesh="wand")], "×1 wand", C.CORAL, 1.25)]
    for pid, its, name, col, k in cells:
        P = C.Proj(its, view)
        reg = C.auto_region(P, pad=0.02)
        ww, hh = (reg[2] - reg[0]) * s * k, (reg[3] - reg[1]) * s * k
        Fr = C.Frame(P, reg, (x, 19.0 - hh, ww, hh))
        body += Fr.draw(lw=0.3)
        if pid == "wand":
            body += dots_2d(Fr, its[0])
        t, w = tag(x + ww / 2, 24.0, name, col, anchor="middle")
        body += t
        left_end = x + ww / 2 + w / 2
        x += max(ww, w) + 3.0
    # five capsules, the same scale, letters up; each with its own name (one CAD file each)
    # a longer translation widens the tags on the left: close the gap first, then the capsule pitch (English: 9.0 / 15.5)
    over = x + 9.0 + 5 * 15.5 - 0.5 - W
    gap0 = 9.0 - min(max(over, 0.0), 7.5)
    pitch = 15.5 - max(over - 7.5, 0.0) / 5 if over > 7.5 else 15.5
    x += gap0
    caps, cap_svg, tag_svg = [], [], {}
    for k, L in enumerate("RPCFK"):
        it = C.Item(f"capsule_{L}", mesh=f"capsule_{L}", colour=C.SUN)
        P = C.Proj([it], view)
        Fr = C.Frame(P, (-21, -14, 21, 22), (x, 1.0, pitch - 0.5, 17.0 * (pitch - 0.5) / 15.0))
        cap_svg.append(Fr.draw(lw=0.3) + letters(Fr, [it], size=3.9))
        caps.append((x + (pitch - 0.5) / 2, k % 2, f"×1 capsule {L}"))
        x += pitch
    # tags on two rows (R C K / P F): centred under each capsule unless a longer translation would overlap its row
    # neighbour or run off the right edge; then that row is packed left to right and shifted back inside
    need0 = sum(tag(0, 0, caps[k][2], C.SUN)[1] + 0.8 for k in (0, 2, 4))
    swap = need0 > W - 0.5 - (left_end + 0.8)   # R C K do not fit beside the wand tag: they take the lower line
    for line in (0, 1):   # line 0: y 24, beside the wand tag; line 1: y 30
        ks = [k for k, (_, r, _) in enumerate(caps) if (r == line) != swap]
        tl = [(caps[k][0], caps[k][2]) for k in ks]
        ws = [tag(0, 0, lab, C.SUN)[1] for _, lab in tl]
        x0s = [cx - w / 2 for (cx, _), w in zip(tl, ws)]
        if line == 0 and x0s[0] < left_end + 0.8:   # clear of the wand tag on the same line
            x0s[0] = left_end + 0.8
        for i in range(1, len(x0s)):
            if x0s[i] < x0s[i - 1] + ws[i - 1]:   # overlap: pack with a small gap
                x0s[i] = x0s[i - 1] + ws[i - 1] + 0.8
        sh = max(0.0, x0s[-1] + ws[-1] - (W - 0.5))
        for k, (cx, lab), w, x0 in zip(ks, tl, ws, x0s):
            tag_svg[k] = tag(cx if x0 - sh == cx - w / 2 else x0 - sh + w / 2, 24.0 if line == 0 else 30.0, lab, C.SUN, anchor="middle")[0]
    body += "".join(cap_svg[k] + tag_svg[k] for k in range(5))
    save("bom.svg", W, H, body, "The parts: one rim frame, four tiles, one wand with three dots, and five round capsules: capsule R, capsule P, capsule C, capsule F and capsule K, each with its letter on top.",
         page=2, kind="bom", parts_in_state=["rim_frame", "tile", "wand"] + CAPS, parts_drawn=["rim_frame", "tile", "wand"] + CAPS,
         new_parts=[{"id": "rim_frame", "qty": 1}, {"id": "tile", "qty": 4}, {"id": "wand", "qty": 1}] + [{"id": c, "qty": 1} for c in CAPS],
         arrows=[], shows_answer=False, hides="nothing to hide: the parts alone")


# ================================================================ page 7: parts strip
def parts7():
    W, H = 182.0, 20.0
    body = ""
    it = frame_item()
    P = C.Proj([it], ISO)
    Fr = C.Frame(P, C.auto_region(P, pad=0.02), (1, 1, 26, 13))
    body += Fr.draw(lw=0.25)
    t, w = tag(1, H - 1.2, "×1 rim frame", C.SKY)
    body += t
    x = 4 + max(26, w)
    # card square
    body += f'<path d="M{x + 2:.2f},11 L{x + 16:.2f},11 L{x + 22:.2f},3 L{x + 8:.2f},3 Z" fill="{C.CARD}" stroke="{C.INK}" stroke-width="0.35"/>'
    t, w = tag(x, H - 1.2, "×1 card square", C.CARD_D)
    body += t
    x += w + 3
    # card walls: one L
    body += (f'<path d="M{x + 4:.2f},12 L{x + 22:.2f},12 L{x + 25:.2f},9 L{x + 7:.2f},9 Z" fill="{C.CARD_D}" stroke="{C.INK}" stroke-width="0.3"/>'
             f'<path d="M{x + 4:.2f},12 L{x + 22:.2f},12 L{x + 22:.2f},5 L{x + 4:.2f},5 Z" fill="#e8cfa6" stroke="{C.INK}" stroke-width="0.35"/>')
    t, w = tag(x, H - 1.2, "×6 card walls", C.CARD_D)
    body += t
    x += w + 3
    # tape
    body += f'<rect x="{x + 3:.2f}" y="5" width="14" height="5" rx="0.6" fill="#cfe6f5" stroke="{C.MIST}" stroke-width="0.3"/>'
    t, w = tag(x, H - 1.2, "tape", "#8fb8d6")
    body += t
    x += max(w, 20) + 3
    body += pencil(x + 6, 8.0, s=0.9, ang=-15)
    t, w = tag(x, H - 1.2, "a pencil", C.SUN)
    body += t
    save("parts-7.svg", W, H, body, "For building: one rim frame, one card square, six card walls folded into an L, tape and a pencil.",
         page=7, kind="inset", parts_in_state=["rim_frame"], parts_drawn=["rim_frame"], arrows=[], shows_answer=False, hides="nothing")


# ================================================================ build steps (page 7)
CELL = (42.0, 36.0)


def step_frame(items, extra_pts=(), box=(0.5, 6.5, 41.0, 28.5), view=ISO):
    return items_frame(items, view, box, extra_pts=extra_pts)


def step1():
    W, H = CELL
    it = frame_item()
    Fr = step_frame([it], extra_pts=[(0, 0, FH + 22)])
    body = Fr.draw(lw=0.3)
    # arrow: the frame goes down onto the table, legs down (tip at a leg end, features.json "leg")
    leg = C.posed_pt("rim_frame", C.feat("rim_frame", "leg"))
    lx, ly = Fr.w((leg[0] + 7, leg[1], leg[2]))
    tip = (lx, ly - 0.3)
    body += C.arrow(lx, ly - 14, tip[0], tip[1], w=0.8, hs=2.4)
    a, b = Fr.w((-90, -66, 0)), Fr.w((90, -66, 0))
    body = f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.MIST}" stroke-width="0.6"/>' + body
    s, _ = tag(0.5, 4.5, "×1 rim frame", C.SKY)
    body += s
    save("step-1.svg", W, H, body, "Step 1: the rim frame stands on the table on its four legs, the open square on top.",
         page=7, kind="build", step="1", parts_in_state=["rim_frame"], parts_drawn=["rim_frame"], new_parts=[{"id": "rim_frame", "qty": 1}],
         arrows=[{"target": "rim_frame.leg", "tip_gap_mm": gap(Fr, tip, leg)}], shows_answer=False, hides="nothing: no capsule, no wand")


def step2():
    W, H = CELL
    it = frame_item()
    Fr = step_frame([it], extra_pts=[(0, 0, FH + 26)])
    body = Fr.draw(lw=0.3)
    lift = 18.0
    body += card(Fr, z=FH + lift, op=0.55)
    body += card(Fr)
    body += corner_tapes(Fr)
    rim = C.posed_pt("rim_frame", C.feat("rim_frame", "rim top (card rests here, taped at two corners)"))
    target = (rim[0], rim[1], CZ)
    tx, ty = Fr.w((0, -HALF + 2, FH + lift))
    ex, ey = Fr.w((0, -HALF + 2, CZ))
    body += C.arrow(tx, ty + 1.2, ex, ey - 0.4, w=0.8, hs=2.4)
    s, _ = tag(0.5, 4.5, "×1 card square", C.CARD_D)
    body += s
    save("step-2.svg", W, H, body, "Step 2: the card square goes down onto the frame and rests on the rim on all four sides; tape holds two corners.",
         page=7, kind="build", step="2", parts_in_state=["rim_frame"], parts_drawn=["rim_frame"], new_parts=[{"id": "card square", "qty": 1}],
         arrows=[{"target": "rim_frame.rim top (card edge on the rim, front side)", "tip_gap_mm": round(gap(Fr, (ex, ey - 0.4), (0, -HALF + 2, CZ)), 2)}],
         shows_answer=False, hides="nothing: no capsule, no wand")


def step3():
    W, H = CELL
    it = frame_item()
    Fr = step_frame([it])
    body = Fr.draw(lw=0.3) + card(Fr) + corner_tapes(Fr) + path_line(Fr)
    # the pencil at the end of the line, the arrow along the last stretch of the path
    a = Fr.w((45, 10, CZ))
    b = Fr.w((45, 50, CZ))
    body += C.arrow(a[0] + 3.0, a[1], b[0] + 3.0, b[1], w=0.7, hs=2.2)
    body += pencil(b[0] + 0.5, b[1] + 0.5, s=0.8, ang=-60)
    s, _ = tag(0.5, 4.5, "a pencil", C.SUN)
    body += s
    save("step-3.svg", W, H, body, "Step 3: a pencil line winds over the card from a green start dot to a red finish flag.",
         page=7, kind="build", step="3", parts_in_state=["rim_frame"], parts_drawn=["rim_frame"], new_parts=[{"id": "pencil", "qty": 1}],
         arrows=[{"target": "the path line on the card", "tip_gap_mm": 0.5}], shows_answer=False, hides="nothing")


def step4():
    W, H = CELL
    it = frame_item()
    Fr = step_frame([it], extra_pts=[(0, 0, CZ + 26)])
    body = Fr.draw(lw=0.3) + card(Fr) + corner_tapes(Fr) + path_line(Fr)
    # five walls done, the sixth (front right) coming down onto the line
    last = 4
    order = wall_order(Fr, range(6))                             # the front wall along y = -62
    for k in order:
        if k != last:
            body += wall(Fr, *WALLS[k])
    body += wall(Fr, *WALLS[last], z=CZ + 14, taped=False)
    (x0, y0), (x1, y1) = WALLS[last]
    m = ((x0 + x1) / 2, (y0 + y1) / 2)
    a = Fr.w((m[0], m[1], CZ + 14))
    b = Fr.w((m[0], m[1], CZ + 0.3))
    body += C.arrow(a[0], a[1] + 2, b[0], b[1] - 0.3, w=0.8, hs=2.2)
    s, _ = tag(0.5, 4.5, "×6 card walls · tape", C.CARD_D)
    body += s
    save("step-4.svg", W, H, body, "Step 4: card walls stand along the pencil line, each foot flat on the card under a strip of tape; the last wall comes down.",
         page=7, kind="build", step="4", parts_in_state=["rim_frame"], parts_drawn=["rim_frame"], new_parts=[{"id": "card walls", "qty": 6}],
         arrows=[{"target": "the line on the card (wall foot)", "tip_gap_mm": 0.3}], shows_answer=False, hides="nothing: no capsule, no wand")


def side_scene(box, extra=(), wand_x=0.0, region=None, frame_ghost=True):
    """front view: the rim frame (see-through, so the wand under the card shows), the card, the wand under it, dots up"""
    fr = frame_item(ghost=frame_ghost)
    wd = wand_item(x=wand_x)
    its = [fr, wd] + list(extra)
    Fr = items_frame(its, SIDE, box, region=region)
    return Fr, fr, wd, its


def check():
    W, H = 182.0, 36.0
    reg = (-80, -2, 112, 40)
    Fr, fr, wd, its = side_scene((2, 7, 118, 27), wand_x=-30.0, region=reg)
    body = ""
    recs = sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"]))
    lw = 0.3
    o = []
    Fr._part(recs[0], lw, o)                         # the frame (see-through)
    body += "".join(o)
    body += card(Fr)
    o = []
    for r in recs[1:]:
        Fr._part(r, lw, o)
    body += "".join(o)
    # the hand on the handle end, cut at the wrist
    he = wd.pt(C.feat("wand", "handle end"))
    hx, hy = Fr.w((he[0], he[1], he[2]))
    body += C.hand(hx + 3, hy + 1.5, s=0.85, ang=0)
    # slide arrow under the card, along the wand
    y = Fr.w((0, 0, FH - I["head_h"] - 4))[1]
    a0 = Fr.w((-55, 0, 0))[0]
    a1 = Fr.w((40, 0, 0))[0]
    body += slide_arrow(a1, y + 2.5, a0, w=0.9)
    # the card's underside, where the dots touch
    tipx, tipy = Fr.w(wd.pt((I["dot_x"][1], 0, I["head_h"])))
    body += dots_zoom(156, 16.0, 14.5, src=(tipx, tipy), uid="zchk")
    body += label(156, 35.0, "three dots up", size=LAB)
    body += label(60, 4.2, "rim frame drawn see-through", size=LAB, weight=500)
    body += label(118, 5.5, "card", anchor="end", size=LAB, weight=600, halo=False) if False else ""
    save("check.svg", W, H, body, "Check: from the front, the wand lies flat under the card between the legs, three dots up against the card; a hand slides it along. The front of the rim frame is drawn see-through.",
         page=7, kind="inset", parts_in_state=["rim_frame", "wand"], parts_drawn=["rim_frame", "wand"], omitted_named_in_caption=[],
         arrows=[{"target": "wand.orientation mark (three dots, top face)", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="no capsule and no tile on the card")


# ================================================================ Try it 1 (page 8)
TCELL = (42.0, 40.0)


def iso_card_scene(extra, box=(0.5, 6.5, 41.0, 32.5), with_walls=True):
    fr = frame_item()
    its = [fr] + list(extra)
    Fr = items_frame([fr], ISO, box, extra_pts=[(0, 0, CZ + 30)])
    Fr.P = C.Proj(its, ISO)
    recs = sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"]))
    o = []
    Fr._part(recs[0], 0.3, o)
    body = "".join(o) + card(Fr) + corner_tapes(Fr) + (path_line(Fr) + walls(Fr) if with_walls else "")
    o = []
    for r in recs[1:]:
        Fr._part(r, 0.3, o)
    body += "".join(o) + letters(Fr, extra)
    return Fr, body


def step5():
    W, H = TCELL
    c = capsule_item("C", x=-48, y=-58, z=CZ + 16)
    Fr, body = iso_card_scene([c])
    a = Fr.w((-48, -58, CZ + 14))
    b = Fr.w((-48, -58, CZ + 0.3))
    body += C.arrow(a[0] + 9, a[1] + 1, b[0] + 6.5, b[1] - 1.0, w=0.8, hs=2.2)
    s, _ = tag(0.5, 4.5, "capsule C", C.SUN)
    body += s
    save("step-5.svg", W, H, body, "Step 5: capsule C, letter C on top, goes down onto the card at the start of the path.",
         page=8, kind="try", step="5", parts_in_state=["rim_frame", "capsule"], parts_drawn=["rim_frame", "capsule"], new_parts=[{"id": "capsule", "qty": 1}],
         arrows=[{"target": "card at the path start", "tip_gap_mm": 1.0}], shows_answer=False, hides="the capsule is not shown moving or staying")


def wand_side(name, step, L, page, stack=0, alt="", hides="", qx=None):
    """a front view: the wand under the card (dots up), the capsule / runner above it, a '?' over it, a slide arrow"""
    W, H = TCELL
    extra = [tile_item(k, x=0.0, y=0.0) for k in range(stack)]
    zc = CZ + stack * I["tile_h"]
    cx = -I["tile_w"] / 2 + I["cap_d"] / 2 if stack else 0.0
    extra.append(capsule_item(L, x=cx, z=zc))
    reg = (-78, -2, 104, 56)
    Fr, fr, wd, its = side_scene((0.5, 6.0, 41.0, 33.5), extra=extra, wand_x=cx - 4.0, region=reg)
    recs = sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"]))
    o = []
    Fr._part(recs[0], 0.25, o)
    body = "".join(o) + card(Fr)
    o = []
    for r in recs[1:]:
        Fr._part(r, 0.25, o)
    body += "".join(o)
    # slide arrow under the wand
    y = Fr.w((0, 0, FH - I["head_h"] - 2.5))[1] + 2.0
    x0 = Fr.w((cx - 10, 0, 0))[0]
    x1 = Fr.w((cx + (I["tile_w"] if stack else 50), 0, 0))[0]
    body += slide_arrow(x0, y, x1, w=0.8)
    top = Fr.w((cx, 0, zc + I["cap_h"][L] + 2))
    body += qmark(top[0], top[1] - 1.0, size=7.0)
    s, _ = tag(0.5, 4.5, "dots up", C.CORAL)
    body += s
    body += label(21.0, 38.8, "see-through frame", size=LAB, weight=500)
    save(name, W, H, body, alt + " The rim frame is drawn see-through.", page=page, kind="try", step=step,
         parts_in_state=["rim_frame", "wand", "capsule"] + (["tile"] if stack else []),
         parts_drawn=["rim_frame", "wand", "capsule"] + (["tile"] if stack else []),
         new_parts=[{"id": "wand", "qty": 1}], arrows=[{"target": "wand (slide along under the card)", "tip_gap_mm": 2.5}],
         shows_answer=False, hides=hides, note="front of the rim frame drawn see-through")


def step7():
    W, H = TCELL
    body = ""
    # a tick box row: one box per capsule, the capsule from above beside it (letters only)
    for k, L in enumerate("CPFKR"):
        x = 0.6 + k * 8.2
        it = C.Item(f"capsule_{L}", mesh=f"capsule_{L}", colour=C.SUN)
        P = C.Proj([it], (90, 0))
        Fr = C.Frame(P, (-19, -19, 19, 19), (x, 8.6, 7.8, 7.8))
        body += Fr.draw(lw=0.25) + letters(Fr, [it], size=4.4)
        body += f'<rect x="{x + 0.8:.2f}" y="22" width="6.2" height="6.2" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
        body += f'<rect x="{x + 0.8:.2f}" y="31" width="6.2" height="6.2" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    s, _ = tag(0.5, 4.5, "my guess", C.PLUM)
    body += s
    save("step-7.svg", W, H, body, "Step 7: capsules C, P, F, K and R seen from above, each with two empty boxes to tick: your guess, and later what happened.",
         page=8, kind="try", step="7", parts_in_state=["capsule"], parts_drawn=["capsule"], new_parts=[{"id": "capsule", "qty": 5}],
         arrows=[], shows_answer=False, hides="every box is empty")


def step8():
    W, H = TCELL
    spots = [(-48, -52), (-48, 8), (12, -32), (45, 12)]
    caps = [capsule_item(L, x=x, y=y) for (x, y), L in zip(spots, "PFKR")]
    Fr, body = iso_card_scene(caps)
    for k, ((x, y), L) in enumerate(zip(spots, "PFKR")):
        q = Fr.w((x, y, CZ + I["cap_h"][L] + 7))
        body += qmark(q[0], q[1], size=4.6)
        body += label(q[0] + 4.6, q[1] + 0.6, str(k + 1), size=LAB, weight=800)
    s, _ = tag(0.5, 4.5, "one at a time", C.SUN)
    body += s
    save("step-8.svg", W, H, body, "Step 8: capsules P, F, K and R lie on the card along the maze path, numbered 1 to 4 for the order of testing, a question mark over each.",
         page=8, kind="try", step="8", parts_in_state=["rim_frame", "capsule"], parts_drawn=["rim_frame", "capsule"], new_parts=[{"id": "capsule", "qty": 4}],
         arrows=[], shows_answer=False, hides="no capsule is shown moving or left behind")


# ================================================================ Try it 2 (page 9)
def stack_icon(x, y, n, w=12.0, h_tile=2.2, mark=None):
    """a stack of n tiles from the front (flat icon of the CAD tile 60 x 6 mm, scaled), with a tick or cross under it"""
    o = ""
    for k in range(n):
        o += f'<rect x="{x - w / 2:.2f}" y="{y - (k + 1) * h_tile:.2f}" width="{w:.2f}" height="{h_tile:.2f}" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.35"/>'
    o += f'<path d="M{x - w / 2 - 2:.2f},{y:.2f} L{x + w / 2 + 2:.2f},{y:.2f}" stroke="{C.CARD_D}" stroke-width="0.9"/>'
    if mark == "tick":
        o += (f'<circle cx="{x:.2f}" cy="{y + 5.2:.2f}" r="3.6" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.4"/>'
              f'<path d="M{x - 1.8:.2f},{y + 5.2:.2f} L{x - 0.4:.2f},{y + 6.7:.2f} L{x + 2.0:.2f},{y + 3.6:.2f}" fill="none" stroke="#ffffff" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>')
    elif mark == "cross":
        o += (f'<rect x="{x - 3.4:.2f}" y="{y + 1.8:.2f}" width="6.8" height="6.8" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.4"/>'
              f'<path d="M{x - 1.8:.2f},{y + 3.4:.2f} L{x + 1.8:.2f},{y + 7.0:.2f} M{x + 1.8:.2f},{y + 3.4:.2f} L{x - 1.8:.2f},{y + 7.0:.2f}" stroke="#ffffff" stroke-width="0.9" stroke-linecap="round"/>')
    elif mark == "box":
        o += f'<rect x="{x - 3.4:.2f}" y="{y + 1.8:.2f}" width="6.8" height="6.8" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
    return o


def stacks_cad(box, marks, uid, wrap=True):
    """three stacks (1, 2 and 4 tiles) side by side: CAD tiles, the same view"""
    its = []
    for k, n in enumerate((1, 2, 4)):
        for j in range(n):
            its.append(C.Item("tile", mesh="tile", dx=(k - 1) * 75.0, dz=j * I["tile_h"], layer=j))
    P = C.Proj(its, (22, -10))
    reg = C.auto_region(P, pad=0.03)
    Fr = C.Frame(P, reg, box)
    body = Fr.draw(lw=0.3)
    colw = Fr.w((75.0, 0, 0))[0] - Fr.w((0, 0, 0))[0]   # room per stack label
    for k, m in enumerate(marks):
        x, y = Fr.w(((k - 1) * 75.0, -I["tile_w"] / 2, 0))
        y += 2.5
        if m == "tick":
            body += (f'<circle cx="{x:.2f}" cy="{y + 4.5:.2f}" r="4.0" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.4"/>'
                     f'<path d="M{x - 2.0:.2f},{y + 4.5:.2f} L{x - 0.4:.2f},{y + 6.2:.2f} L{x + 2.2:.2f},{y + 2.7:.2f}" fill="none" stroke="#ffffff" stroke-width="1.0" stroke-linecap="round" stroke-linejoin="round"/>')
        elif m == "cross":
            body += (f'<rect x="{x - 3.7:.2f}" y="{y + 0.8:.2f}" width="7.4" height="7.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.4"/>'
                     f'<path d="M{x - 2.0:.2f},{y + 2.5:.2f} L{x + 2.0:.2f},{y + 6.5:.2f} M{x + 2.0:.2f},{y + 2.5:.2f} L{x - 2.0:.2f},{y + 6.5:.2f}" stroke="#ffffff" stroke-width="1.0" stroke-linecap="round"/>')
        else:
            body += f'<rect x="{x - 3.7:.2f}" y="{y + 0.8:.2f}" width="7.4" height="7.4" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
        en = ["1 tile", "2 tiles", "4 tiles"][k]
        t = tr(en)
        too_wide = t != en and lab_w(t) > max(colw - 1.0, lab_w(en) + 0.3)
        if too_wide and (not wrap or max(lab_w(q) for q in t.split()) > colw - 1.0):   # no room for a 2nd line, or a word
            # alone is wider than its column: the count only (the tag and the table name the tiles)
            en = t.split()[0]
        body += label(x, y + 13.6, en, size=LAB, weight=600, halo=False, maxw=colw - 1.0)
    return body


def guess_cards():
    W, H = 56.0, 38.0
    sets = {"guess-a.svg": ("tick", "tick", "tick"), "guess-b.svg": ("tick", "tick", "cross"), "guess-c.svg": ("tick", "cross", "cross")}
    alts = {"guess-a.svg": "Guess A: the three stacks of 1, 2 and 4 tiles, each with a green round tick.",
            "guess-b.svg": "Guess B: a green round tick on the 1-tile and 2-tile stacks, a red square cross on the 4-tile stack.",
            "guess-c.svg": "Guess C: a green round tick on the 1-tile stack, red square crosses on the 2-tile and 4-tile stacks."}
    for name, marks in sets.items():
        body = stacks_cad((2, 1, 52, 18), marks, name)
        save(name, W, H, body, alts[name], page=6, kind="guess", parts_in_state=["tile"], parts_drawn=["tile"], arrows=[],
             shows_answer=False, hides="no runner and no wand: the options only")


def tick_cards():
    W, H = 132.0, 24.0
    body = ""
    for k, (name, marks) in enumerate([("A", ("tick",) * 3), ("B", ("tick", "tick", "cross")), ("C", ("tick", "cross", "cross"))]):
        x0 = k * 44.0
        body += f'<rect x="{x0 + 0.5:.2f}" y="0.5" width="42" height="23" rx="2" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.4"/>'
        body += f'<rect x="{x0 + 2.5:.2f}" y="3" width="6.5" height="6.5" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'
        body += C.text(x0 + 5.75, 16.5, name, size=4.6, weight=800)
        for j, n in enumerate((1, 2, 4)):
            body += stack_icon(x0 + 17 + j * 10.0, 13.0, n, w=8.0, h_tile=2.0, mark=None)
            m = marks[j]
            xx, yy = x0 + 17 + j * 10.0, 18.6
            if m == "tick":
                body += (f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="2.6" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.3"/>'
                         f'<path d="M{xx - 1.3:.2f},{yy:.2f} L{xx - 0.3:.2f},{yy + 1.1:.2f} L{xx + 1.4:.2f},{yy - 1.2:.2f}" fill="none" stroke="#ffffff" stroke-width="0.7" stroke-linecap="round"/>')
            else:
                body += (f'<rect x="{xx - 2.4:.2f}" y="{yy - 2.4:.2f}" width="4.8" height="4.8" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/>'
                         f'<path d="M{xx - 1.2:.2f},{yy - 1.2:.2f} L{xx + 1.2:.2f},{yy + 1.2:.2f} M{xx + 1.2:.2f},{yy - 1.2:.2f} L{xx - 1.2:.2f},{yy + 1.2:.2f}" stroke="#ffffff" stroke-width="0.7"/>')
    save("tick-cards.svg", W, H, body, "Small copies of guess cards A, B and C, each with an empty box to tick.",
         page=10, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="the cards only, no result")


def step9():
    W, H = TCELL
    body = stacks_cad((1, 7, 40, 20), ("box", "box", "box"), "s9", wrap=False)
    s, _ = tag(0.5, 4.5, "my guess", C.PLUM)
    body += s
    save("step-9.svg", W, H, body, "Step 9: the three stacks of 1, 2 and 4 tiles, an empty box under each for your guess.",
         page=9, kind="try", step="9", parts_in_state=["tile"], parts_drawn=["tile"], new_parts=[{"id": "tile", "qty": 4}], arrows=[],
         shows_answer=False, hides="every box is empty")


def step10():
    W, H = TCELL
    t = C.Item("tile", mesh="tile", dx=-20, dy=-20, dz=CZ + 16, layer=2)
    Fr, body = iso_card_scene([t])
    a = Fr.w((-20, -20 - I["tile_w"] / 2, CZ + 15))
    b = Fr.w((-20, -20 - I["tile_w"] / 2, CZ + 0.4))
    body += C.arrow(a[0], a[1] + 2, b[0], b[1] - 0.3, w=0.8, hs=2.2)
    s, _ = tag(0.5, 4.5, "×1 tile", C.LEAF)
    body += s
    save("step-10.svg", W, H, body, "Step 10: one tile, open side down, goes onto an open part of the card, clear of the walls.",
         page=9, kind="try", step="10", parts_in_state=["rim_frame", "tile"], parts_drawn=["rim_frame", "tile"], new_parts=[{"id": "tile", "qty": 1}],
         arrows=[{"target": "card (open part)", "tip_gap_mm": 0.3}], shows_answer=False, hides="no runner yet")


def step11():
    W, H = TCELL
    t = C.Item("tile", mesh="tile", dx=-20, dy=-20, dz=CZ, layer=2)
    cx = -20 - I["tile_w"] / 2 + I["cap_d"] / 2
    c = capsule_item("R", x=cx, y=-20, z=CZ + I["tile_h"] + 14)
    Fr, body = iso_card_scene([t, c])
    a = Fr.w((cx, -20, CZ + I["tile_h"] + 13))
    b = Fr.w((cx, -20, CZ + I["tile_h"] + 0.3))
    body += C.arrow(a[0] + 7, a[1], b[0] + 5, b[1] - 1.0, w=0.8, hs=2.2)
    s, _ = tag(0.5, 4.5, "runner R", C.SUN)
    body += s
    save("step-11.svg", W, H, body, "Step 11: capsule R goes onto one edge of the tile top.",
         page=9, kind="try", step="11", parts_in_state=["rim_frame", "tile", "capsule"], parts_drawn=["rim_frame", "tile", "capsule"],
         new_parts=[{"id": "capsule", "qty": 1}], arrows=[{"target": "tile.top (one edge)", "tip_gap_mm": 1.0}], shows_answer=False,
         hides="R is not shown moving")


def step_stack(n, step, add_txt):
    W, H = 42.0, 34.0
    tl = [C.Item("tile", mesh="tile", dx=-20, dy=-20, dz=CZ + k * I["tile_h"], layer=2) for k in range(n)]
    cx = -20 - I["tile_w"] / 2 + I["cap_d"] / 2
    c = capsule_item("R", x=cx, y=-20, z=CZ + n * I["tile_h"])
    Fr, body = iso_card_scene(tl + [c], box=(0.5, 6.5, 41.0, 27.0))
    q = Fr.w((cx, -20, CZ + n * I["tile_h"] + I["cap_h"]["R"] + 7))
    body += qmark(q[0], q[1], size=5.0)
    s, _ = tag(0.5, 4.5, add_txt, C.LEAF)
    body += s
    save(f"step-{step}.svg", W, H, body, f"Step {step}: a stack of {n} tiles on the card, capsule R at one edge of the top tile, a question mark over R.",
         page=9, kind="try", step=str(step), parts_in_state=["rim_frame", "tile", "capsule"], parts_drawn=["rim_frame", "tile", "capsule"],
         new_parts=[{"id": "tile", "qty": 1 if n == 2 else 2}], arrows=[], shows_answer=False, hides="whether R crosses: a question mark")


# ================================================================ science (page 13): the gap contrast
def why():
    W, H = 92.0, 44.0
    body = ""
    for k, n in enumerate((0, 4)):
        x0 = k * 47.0
        extra = [tile_item(j, x=0.0) for j in range(n)]
        zc = CZ + n * I["tile_h"]
        extra.append(capsule_item("R", x=0.0, z=zc))
        reg = (-36, FH - I["head_h"] - 8, 36, CZ + 4 * I["tile_h"] + I["cap_h"]["R"] + 3)
        wd = wand_item(x=-2.0 if n == 0 else 30.0)
        its = [wd] + extra
        Fr = items_frame(its, SIDE, (x0 + 1, 1, 44, 33), region=reg)
        body += f'<defs><clipPath id="why{k}"><rect x="{x0 + 1:.2f}" y="1" width="44" height="33"/></clipPath></defs><g clip-path="url(#why{k})">'
        body += card(Fr, half=40)
        o = []
        for r in sorted(Fr.P.recs, key=lambda r: (r["it"].layer, r["depth"])):
            Fr._part(r, 0.3, o)
        body += "".join(o)
        gx = Fr.w((-22, 0, 0))[0]
        y0 = Fr.w((0, 0, FH))[1]
        y1 = Fr.w((0, 0, zc))[1]
        body += (f'<path d="M{gx:.2f},{y0:.2f} L{gx:.2f},{y1:.2f}" stroke="{C.PLUM}" stroke-width="0.8"/>'
                 f'<path d="M{gx - 1.5:.2f},{y0 - 1.8:.2f} L{gx:.2f},{y0:.2f} L{gx + 1.5:.2f},{y0 - 1.8:.2f}" fill="none" stroke="{C.PLUM}" stroke-width="0.8"/>'
                 f'<path d="M{gx - 1.5:.2f},{y1 + 1.8:.2f} L{gx:.2f},{y1:.2f} L{gx + 1.5:.2f},{y1 + 1.8:.2f}" fill="none" stroke="{C.PLUM}" stroke-width="0.8"/>')
        ya = Fr.w((0, 0, FH - I["head_h"] - 4))[1]
        if n == 0:
            cx, cy = Fr.w((-I["cap_d"] / 2, 0, zc + I["cap_h"]["R"] / 2))
            body += "".join(f'<path d="M{cx - 1.5:.2f},{cy - 2.5 + j * 2.5:.2f} h-5" stroke="{C.INK}" stroke-width="0.5" stroke-linecap="round"/>' for j in range(3))
            body += slide_arrow(Fr.w((-4, 0, 0))[0], ya, Fr.w((26, 0, 0))[0], w=0.8)
        else:
            body += slide_arrow(Fr.w((6, 0, 0))[0], ya, Fr.w((32, 0, 0))[0], w=0.8)
        body += "</g>"
        body += C.text(x0 + 23, 41.5, "short gap: it follows" if n == 0 else "long gap: it stays", size=LAB, weight=700)
    save("why.svg", W, H, body, "Left: the runner on the card, a short gap to the wand under it: it moves along with the wand. Right: the runner on four tiles, a long gap: the wand slides away and the runner stays.",
         page=13, kind="science", parts_in_state=["wand", "capsule", "tile"], parts_drawn=["wand", "capsule", "tile"],
         arrows=[{"target": "gap: wand top to runner floor", "tip_gap_mm": 0.0}], shows_answer=True, hides="after the reveal page: it shows the result")


def main():
    bom()
    parts7()
    step1()
    step2()
    step3()
    step4()
    check()
    step5()
    wand_side("step-6.svg", "6", "C", 8, alt="Step 6: from the front, the wand lies flat under the card, three dots up, below capsule C; the arrow shows the slow slide; a question mark sits over C.",
              hides="whether C follows: a question mark")
    step7()
    step8()
    guess_cards()
    tick_cards()
    step9()
    step10()
    step11()
    wand_side("step-12.svg", "12", "R", 9, stack=1, alt="Step 12: from the front, the wand under the card, three dots up, below the 1-tile stack with R at one edge; the arrow shows the slide to the other edge; a question mark sits over R.",
              hides="whether R crosses: a question mark")
    step_stack(2, 13, "2 tiles")
    step_stack(4, 14, "4 tiles")
    why()
    who = {"step-5.svg": ["capsule_C"], "step-6.svg": ["capsule_C"], "step-7.svg": ["capsule_C", "capsule_P", "capsule_F", "capsule_K", "capsule_R"],
           "step-8.svg": ["capsule_P", "capsule_F", "capsule_K", "capsule_R"], "step-11.svg": ["capsule_R"], "step-12.svg": ["capsule_R"], "step-13.svg": ["capsule_R"], "step-14.svg": ["capsule_R"], "why.svg": ["capsule_R"]}
    for e in MAN:
        for key in ("parts_in_state", "parts_drawn"):
            if "capsule" in e.get(key, []):
                e[key] = [x for x in e[key] if x != "capsule"] + who.get(e["file"], [])
        if e.get("new_parts"):
            np_ = []
            for q in e["new_parts"]:
                if q["id"] == "capsule":
                    np_ += [{"id": c, "qty": 1} for c in who.get(e["file"], [])]
                else:
                    np_.append(q)
            e["new_parts"] = np_
        a = e.get("arrows", [])
        for x in a:
            x["tip_gap_mm"] = round(float(x["tip_gap_mm"] or 0.0), 2)
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print("figures:", len(MAN))


if __name__ == "__main__":
    main()
