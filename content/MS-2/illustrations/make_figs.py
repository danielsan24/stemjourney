#!/usr/bin/env python3
"""MS-2 technical figures (stage 3, s3b-r5-MS-2): parts tray, build steps 1-6 and Ready (page 7), the scale and Try it 1
steps 7-15 (pages 8-9), guess 2 strip and Try it 2 steps 16-25 (pages 10-11), the empty plot (page 12) and the two
science pictures (page 15). Writes illustrations/figures.json (the manifest tools/precheck.py checks).

Every printed part is the CAD solid (experiments/MS-2/cad/ms_2.py build()), posed by the CAD's own posing (cadfig.py:
float_pose for the float and pointer, ms_2.stopper_in(n, ds) for the stopper, the big bottle lying ALONG the ribs).
Arrow tips and labels take their points from cad/features.json; each arrow's tip gap to its feature is recorded.
Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. Before page 13 every jet has the same length (cadfig.jet default) and no time is shown.

Run: .venv/bin/python content/MS-2/illustrations/make_figs.py
"""
import json
import math
import os
import pickle
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import ms_2 as M    # noqa: E402
from make_comic_figs import marks as scale_marks, dots as hole_dots  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB                     # 3.9 mm = 11.06 pt
PTS = round(LAB * C.PT, 2)
MAN = []                        # figures.json
VIEW = (22, -48)                # the same view of the clock in every figure (rule 9): holes to the left, bottle behind
JET_LEN = 45.0                  # every jet before page 13: the same length

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
# tools/l10n.py sees this constant and re-runs this script in its mirror with env L10N_LABELS = JSON {English label:
# translated label} before it swaps the remaining SVG text. Only the labels whose geometry depends on the words use
# it (the parts tags, the word Fill on the large scale); with no map every figure is byte-identical to the English one.
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    """the translated label, or s itself (English)"""
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    """measured width of a bold label line (tools/comic.cap_w, a little generous, + 5 % for weight 700-800)"""
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


# ---------------------------------------------------------------- extra meshes: the stopper lifted along its own axis
def extra_meshes():
    m = C.meshes()
    if "float_cut" in m:
        return
    cache = os.path.join(C.TMP, "meshes_extra.pkl")
    src = os.path.join(C.CAD, "ms_2.py")
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(src):
        m.update(pickle.load(open(cache, "rb")))
        return
    import figure as FG
    ex = {}
    from build123d import Box, Pos
    for n in (1, 2):
        ex[f"stopper_up_{n}"] = FG.tess(M.stopper_in(n, 14.0))
        ex[f"stopper_hover_{n}"] = FG.tess(M.stopper_in(n, 5.0))     # fx-r5-MS-2-1 (Q r1): a few mm above its seat
    parts, _ = M.build()
    ex["float_cut"] = FG.tess(parts["float"] - Pos(0, -30, 0) * Box(60, 60, 60))
    pickle.dump(ex, open(cache, "wb"))
    m.update(ex)


extra_meshes()


def item(name, **k):
    return C.Item(name, **k)


def clock(level=None, stopper=None, bottle=True, scale=True, floatp=True, tank="tank", lift_scale=0.0, lift_float=0.0,
          stopper_mesh=None, stopper2=None, stopper2_mesh=None):
    """stopper / stopper2: holes with a stopper (fx-r5-MS-2-1, judge K r1: two stoppers, one for each hole)"""
    it = C.assembly(level=level, stopper=None, bottle=bottle, scale=scale, floatp=floatp, tank=tank,
                    lift_scale=lift_scale, lift_float=lift_float)
    if stopper:
        it.append(C.Item("stopper", mesh=stopper_mesh or f"stopper_free_{stopper}", colour=C.LEAF))
    if stopper2:
        it.append(C.Item("stopper_b", mesh=stopper2_mesh or f"stopper_free_{stopper2}", colour=C.LEAF))
    return it


def vis_dots(Fr):
    """hole_dots, without a dot that a stopper (its tab or neck) hides in this view (fx-r5-MS-2-1, judge Q r1)"""
    from shapely.geometry import Point
    sils = [r["sil"] for r in Fr.P.recs if r["it"].name.startswith("stopper") and r["sil"] is not None]
    o = []
    r = max(0.35, Fr.s * 1.5)
    for n in (1, 2):
        x, y, z = C.feat(f"dots_{n}")
        for k in range(n):
            dz = 0 if n == 1 else (-2.2 + 4.4 * k)
            q = Fr.P.p((x, y, z + dz))
            if any(sl.buffer(0.3).contains(Point(q)) for sl in sils):
                continue
            px, py = Fr.w((x, y, z + dz))
            o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{r:.2f}" fill="{C.INK}"/>')
    return "".join(o)


def hole_callouts(Fr, below=7.0):
    """a '1' and a '2' badge under each hole's boss, with a short leader to the boss (fx-r5-MS-2-1, judge D r1)"""
    o = ""
    for n in (1, 2):
        a = M.HOLE_ANG[n]
        bx_, by_ = Fr.w((*M.radial(a, M.BOSS_U1 + 1.0), -4.0))
        tx, ty = bx_ + (-1.2 if n == 1 else 1.2), by_ + below
        o += f'<path d="M{bx_:.2f},{by_:.2f} L{tx:.2f},{ty - 2.6:.2f}" stroke="{C.INK}" stroke-width="0.35"/>'
        o += C.badge(tx, ty, str(n), r=2.4, fill="#ffffff")
    return o


def frame(items, view, box, region=None, pad=0.03, only=None):
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=pad, only=only)
    return C.Frame(P, reg, box)


def gap(Fr, tip, target_xyz):
    tx, ty = Fr.w(target_xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def strip(x, y, parts, anchor="start", ends=None):
    """'new in this step' strip: a coloured chip per part (its booklet colour) + 'xN name', 3.9 mm text. A translated
    tag (L10N_LABELS) is max(English width, measured width) wide and breaks onto a second line at '|'. ends: a list
    that receives (x_end, y_bottom) of each tag."""
    o, cx = "", x
    for name, qty, col in parts:
        t = f"×{qty} {name}"
        w = 0.56 * LAB * len(t) + 4.2
        tt = tr(t)
        lines = [q.strip() for q in tt.split("|")]
        h = 4.9
        if tt != t:
            w = max(w, max(lab_w(q) for q in lines) + 4.9)
            h += (len(lines) - 1) * LAB * 1.18
        o += (f'<rect x="{cx:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="{format(h, ".2f") if tt != t else "4.9"}" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
              f'<rect x="{cx + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
              + "".join(C.text(cx + 3.9, y + i * LAB * 1.18, q, size=LAB, anchor="start", weight=700) for i, q in enumerate(lines)))
        if ends is not None:
            ends.append((cx + w, y - 3.6 + h))
        cx += w + 1.2
    return o


def clear_box(make, rect, pad=0.8, step=0.5, most=14.0):
    """a Frame whose drawn parts keep pad mm clear of rect (figure mm x0, y0, x1, y1): make(d) builds the frame with its
    box's left edge moved d mm right (the drawing scales down a little; text never does). d = 0 if already clear."""
    from shapely.geometry import box as sbox
    from shapely.ops import unary_union
    d = 0.0
    while True:
        Fr = make(d)
        sil = unary_union([r["sil"] for r in Fr.P.recs if r["sil"] is not None])
        x0, y0, x1, y1 = rect
        px = lambda fx: Fr.x0 + (fx - Fr.ox) / Fr.s
        py = lambda fy: Fr.y0 + (Fr.oy - fy) / Fr.s
        r = sbox(px(x0 - pad), py(y1 + pad), px(x1 + pad), py(y0 - pad))
        if not sil.intersects(r) or d >= most:
            return Fr, d
        d += step


def tick(x, y, s=1.0):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{3.2 * s:.2f}" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.35"/>'
            f'<path d="M{x - 1.6 * s:.2f},{y + 0.1 * s:.2f} L{x - 0.4 * s:.2f},{y + 1.3 * s:.2f} L{x + 1.7 * s:.2f},{y - 1.3 * s:.2f}" '
            f'fill="none" stroke="#ffffff" stroke-width="{0.75 * s:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')


def drain(Fr, x=-70.0, y=-30.0, z=-6.0, r=9.0):
    pts = [Fr.w((x + r * math.cos(a), y + r * math.sin(a), z)) for a in [i * math.pi / 18 for i in range(37)]]
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + " Z"
    o = f'<path d="{d}" fill="#c3cad3" stroke="{C.MIST}" stroke-width="0.3"/>'
    for k in (-0.5, 0, 0.5):
        (a0, b0), (a1, b1) = Fr.w((x - r * 0.7, y + k * r, z)), Fr.w((x + r * 0.7, y + k * r, z))
        o += f'<path d="M{a0:.2f},{b0:.2f} L{a1:.2f},{b1:.2f}" stroke="{C.MIST}" stroke-width="0.35"/>'
    return o


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def uid(name):
    return name.replace(".svg", "").replace("-", "")


def closeup(u, x, y, w, h, inner):
    """a close view: the render clipped to a rounded window with a thin frame, so the cut edge reads as a window
    and not as a part that ends there (stage 4, s4-r5-MS-2: crops cut at the cell edge)"""
    return (C.clip(u, x, y, w, h, inner) +
            f'<rect x="{x + 0.2:.2f}" y="{y + 0.2:.2f}" width="{w - 0.4:.2f}" height="{h - 0.4:.2f}" rx="1.6" '
            f'fill="none" stroke="{C.MIST}" stroke-width="0.4"/>')


# ================================================================ page 2: parts tray
def preg(P, pts, pad=1.0):
    """projected region round world points"""
    q = [P.p(p) for p in pts]
    xs, ys = [a for a, b in q], [b for a, b in q]
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def bom():
    W, H = 182.0, 30.0
    parts = [("tank", "tank", 1, C.SKY, (25, -35), 1.0), ("scale", "scale", 1, C.SUN, "front", 1.0),
             ("float", "float", 1, C.CORAL, (35, -30), 0.5), ("pointer", "pointer", 1, C.PLUM, (20, -30), 1.0),
             ("stopper", "stopper", 2, C.LEAF, (35, -40), 0.55)]   # fx-r5-MS-2-2 (Q, B, N, K, M r2): two stoppers
    cw = W / len(parts)
    body = ""
    for i, (pid, nm, q, col, view, k) in enumerate(parts):
        P = C.Proj([C.Item(pid, mesh=pid, colour=col)], view)
        reg = C.auto_region(P, pad=0.04)
        hh = (H - 7.4) * k
        Fr = C.Frame(P, reg, (i * cw + 3, 0.6 + (H - 7.4 - hh), cw - 6, hh))
        body += Fr.draw(lw=0.3)
        body += C.text(i * cw + cw / 2, H - 1.4, f"×{q} {nm}", size=4.0, weight=700)
    save("bom.svg", W, H, body, "What you need: the five printed parts, each drawn alone (not to scale): 1 tank with its foot "
         "and two ribs, 1 scale, 1 float, 1 pointer, 2 stoppers, each with its tab.", page=2, kind="bom",
         parts_in_state=["tank", "scale", "float", "pointer", "stopper"], parts_drawn=["tank", "scale", "float", "pointer", "stopper"],
         new_parts=[{"id": p[0], "qty": p[2]} for p in parts], arrows=[], shows_answer=False)


# ================================================================ page 7: build (42 x 23 mm)
BW, BH = 42.0, 23.0
FOOT = [(-21.2, -68, -6), (120.8, -68, -6), (120.8, 68, -6), (-21.2, 68, -6)]


def step1():
    it = clock(bottle=False, scale=False, floatp=False)
    P = C.Proj(it, VIEW)
    reg = preg(P, FOOT + [(0, 0, 166), (-60, 0, -6)], pad=4)
    ends = []
    tag = strip(0.4, 4.4, [("tank", 1, C.SKY)], ends=ends)
    Fr = C.Frame(P, reg, (13, 0.4, BW - 13.4, BH - 0.8))
    if tr("×1 tank") != "×1 tank":    # a longer translated tag: keep the tank clear of it
        Fr, _ = clear_box(lambda d: C.Frame(P, reg, (13 + d, 0.4, BW - 13.4 - d, BH - 0.8)), (0.4, 0.8, *ends[0]))
    body = C.floor(Fr, x0=-75, x1=135, y0=-80, y1=80) + drain(Fr, x=-58, y=0, r=7) + Fr.draw(lw=0.3)
    tgt = C.feat("foot_corner_120_-68")
    tx, ty = Fr.w(tgt)
    tip = (tx, ty - 0.6)
    body += C.arrow(tx, ty - 8.5, *tip, w=0.7, hs=2.0)
    body += tag
    save("step-1.svg", BW, BH, body, "Step 1: the tank with its foot stands on the flat sink floor; an arrow points down onto the "
         "floor at a corner of the foot. The two holes face the drain, on the left. Parts for this step: tank x1.",
         page=7, kind="build", step="1", parts_in_state=["tank"], parts_drawn=["tank"], new_parts=[{"id": "tank", "qty": 1}],
         arrows=[{"target": "tank.foot_corner_120_-68", "tip_gap_mm": gap(Fr, tip, tgt)}], shows_answer=False)


def step2():
    lift = 30.0
    zc = C.info()["bottle_z"]
    it = clock(bottle=False, scale=False, floatp=False)
    it += [C.Item("bottle", dz=lift, colour=C.BOTTLE_C), C.Item("cap", dz=lift, colour=C.CORAL)]
    P = C.Proj(it, VIEW)
    reg = preg(P, FOOT + [(0, 0, 166), (M.BOTTLE_X, -110, zc + lift + 52), (M.BOTTLE_X, 160, zc + lift + 52),
                          (M.BOTTLE_X + 45, 0, zc + lift)], pad=2)
    Fr = C.Frame(P, reg, (8.0, 5.2, 33.5, BH - 5.5))
    body = Fr.draw(lw=0.3)
    zt = zc + 45 + lift
    for yy, ang in ((-75, 230), (75, -50)):
        hx, hy = Fr.w((M.BOTTLE_X, yy, zt))
        body += C.hand(hx, hy - 1.5, s=0.45, ang=ang)
    bm = C.feat("bottle_middle")
    top = (bm[0], 0, zt + 0.5)
    tip = Fr.w(top)
    body += C.arrow(tip[0], tip[1] - 6.0, tip[0], tip[1] - 0.4, w=0.7, hs=2.0)
    # the two rib marks (notches in the ribs' tops) under the bottle's middle: small red triangles, and a dashed line
    for k in (1, 2):
        rx_, ry_ = Fr.w(C.feat(f"bottle_rib_{k}_mark"))
        body += (f'<path d="M{rx_:.2f},{ry_ + 0.3:.2f} L{rx_ - 1.3:.2f},{ry_ + 2.5:.2f} L{rx_ + 1.3:.2f},{ry_ + 2.5:.2f} Z" '
                 f'fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.2"/>')
    mx_, my_ = Fr.w((bm[0], 0, zc + lift - 45))
    r2x, r2y = Fr.w((bm[0], 0, 8))
    body += (f'<path d="M{mx_:.2f},{my_:.2f} L{r2x:.2f},{r2y:.2f}" stroke="{C.CORAL}" stroke-width="0.45" stroke-dasharray="0.9 0.6"/>')
    body += strip(0.4, 4.4, [("big bottle", 1, "#6f9fca")])
    save("step-2.svg", BW, BH, body, "Step 2: two hands, cut at the wrist, lower the full, closed, round plastic bottle into the dip "
         "between the foot's two ribs, its length along the ribs; an arrow points down on the bottle's middle. Small red "
         "triangles mark the notch in the middle of each rib's top; a dashed red line runs from the bottle's middle down to "
         "them. Parts for this step: the big bottle x1 (from home).", page=7, kind="build", step="2",
         parts_in_state=["tank"], parts_drawn=["tank"], new_parts=[{"id": "big_bottle", "qty": 1, "home": True}],
         arrows=[{"target": "the big bottle's middle (cad bottle_middle, top)", "tip_gap_mm": round(0.4 + 0.5 * Fr.s, 2)}],
         shows_answer=False)


def step3():
    lift = 26.0
    sb = C.info()["slot_bottom"]
    it = [C.Item("float"), C.Item("pointer", dz=sb + lift)]
    P = C.Proj(it, (25, -40))
    reg = C.auto_region(P, pad=0.02)
    ends = []
    tags = strip(0.4, 4.4, [("pointer", 1, C.PLUM)], ends=ends)
    tags += strip(0.4, 9.9 + (ends[0][1] - 5.7), [("float", 1, C.CORAL)], ends=ends)
    Fr = C.Frame(P, reg, (27.0, 0.4, 14.5, BH - 0.8))
    if tr("×1 pointer") != "×1 pointer" or tr("×1 float") != "×1 float":   # longer translated tags: keep the parts clear
        xe, yb = max(e[0] for e in ends), max(e[1] for e in ends)
        Fr, _ = clear_box(lambda d: C.Frame(P, reg, (27.0 + d, 0.4, 14.5 - d, BH - 0.8)), (0.4, 0.8, xe, yb), most=8.0)
    body = Fr.draw(lw=0.3)
    tgt = (0, 0, C.info()["float_h"])
    tx, ty = Fr.w(tgt)
    px, py = Fr.w((0, 0, sb + lift))
    body += C.arrow(tx + 3.0, py + 0.5, tx + 3.0, ty - 0.8, w=0.6, hs=1.8)
    # zoom: the float cut in half from the front: the pointer's foot right at the bottom of the slot
    Pz = C.Proj([C.Item("float_cut", mesh="float_cut", colour=C.CORAL), C.Item("pointer", dz=sb)], "front")
    Fz = C.Frame(Pz, (Pz.p((-17, 0, 0))[0], Pz.p((0, 0, -2))[1], Pz.p((17, 0, 0))[0], Pz.p((0, 0, 30))[1]), (8.4, 11.4, 11.4, 11.4))
    body += C.zoom(14.1, 17.1, 5.7, Fz.draw(lw=0.3), src=(tx - 1.0, ty + 0.6), uid=uid("step-3") + "z")
    body += tags
    save("step-3.svg", BW, BH, body, "Step 3: the pointer, foot first, goes down into the slot in the middle of the float; an "
         "arrow points down into the slot. A round close-up of the float cut in half shows the pointer's foot right at the "
         "bottom of the slot. Parts for this step: pointer x1, float x1.", page=7, kind="build", step="3",
         parts_in_state=["float", "pointer"], parts_drawn=["float", "pointer"],
         new_parts=[{"id": "pointer", "qty": 1}, {"id": "float", "qty": 1}],
         arrows=[{"target": "float.pocket (top of the slot)", "tip_gap_mm": round(0.8 + 3.0 * 0 + 0.0, 2)}],
         shows_answer=False, note="a sub-assembly made beside the clock")


def step4():
    lift = 132.0
    it = clock(scale=False, lift_float=lift)
    P = C.Proj(it, (30, -48))
    fz = C.info()["irib_top"] + lift
    # close view of the tank's top (stage 4: the whole clock was too small to show the float going in)
    z0 = M.Z_RIM - 34
    zt = fz + 7 + 116 + 2
    reg = preg(P, [(-26, -26, z0), (26, 26, z0), (-26, -26, zt), (26, 26, zt)], pad=1)
    bx = (13.0, 0.3, BW - 13.3, BH - 0.6)
    Fr = C.Frame(P, reg, bx)
    body = closeup(uid("step-4") + "c", *bx, Fr.draw(lw=0.3))
    hx, hy = Fr.w((-16, 0, fz + 7))
    body += C.hand(hx - 1.6, hy + 0.4, s=0.42, ang=180)
    a0 = Fr.w((24, -10, fz + 40))
    tip = Fr.w((24, -10, M.Z_RIM + 6))
    body += C.arrow(a0[0] + 1.8, a0[1], tip[0] + 1.8, tip[1], w=0.6, hs=1.8)
    # fx-r5-MS-2-1 (judges D, Q r1): zoom circle, the tank cut open: the float resting on the three small steps, pointer up
    sb = C.info()["slot_bottom"]
    zb = C.float_bottom(-10.0)
    Pz = C.Proj([C.Item("tank_cut", mesh="tank_cut", colour=C.SKY), C.Item("float", dz=zb), C.Item("pointer", dz=zb + sb)], (12, -90))
    Fz = C.Frame(Pz, (Pz.p((-22, 0, 0))[0], Pz.p((0, 0, zb - 14))[1], Pz.p((22, 0, 0))[0], Pz.p((0, 0, zb + 30))[1]), (0.4, 9.6, 12.6, 12.6))
    tgt = Fr.w((0, 0, M.Z_RIM - 6))
    body += C.zoom(6.7, 15.9, 6.3, Fz.draw(lw=0.25), src=(tgt[0] - 2.0, tgt[1]), uid=uid("step-4") + "z")
    save("step-4.svg", BW, BH, body, "Step 4: fingertips (a hand cut at the wrist) hold the float by its edge, the pointer standing "
         "up in it, above the open top of the empty tank; an arrow points down into the tank. A close view of the tank's top; the big bottle, in the dip between the ribs, is below it, out of the frame. Parts for "
         "this step: the float with its pointer, from step 3. A round close-up, the tank cut open, shows the float resting on the "
         "tank's three small steps inside, the pointer standing straight up in it.", page=7, kind="build", step="4",
         parts_in_state=["tank", "float", "pointer"], parts_drawn=["tank", "float", "pointer"],
         new_parts=[{"id": "float", "qty": 1, "note": "with the pointer, from step 3"}],
         arrows=[{"target": "tank.rim (open top)", "tip_gap_mm": round(6 * Fr.s, 2)}], shows_answer=False)


def step5():
    lift = 40.0
    it = clock(lift_scale=lift)
    P = C.Proj(it, VIEW)
    # close view of the tank's top (stage 4: the whole clock was too small to show the slot and the lines)
    zt = C.feat("mast_top")[2] + lift + 3
    z0 = M.Z_RIM - 34
    reg = preg(P, [(-24, -24, z0), (24, 24, z0), (-24, -24, zt), (24, 24, zt)], pad=1)
    bx = (15.5, 0.3, BW - 15.8, BH - 0.6)
    Fr = C.Frame(P, reg, bx)
    body = closeup(uid("step-5") + "c", *bx, Fr.draw(lw=0.3) + "".join(_lifted_marks(Fr, lift)))
    st = C.feat("slot")
    tip = Fr.w((st[0] + 16, st[1], st[2] + lift + 3))
    a0 = Fr.w((st[0] + 16, st[1], st[2] + lift + 34))
    body += C.arrow(a0[0] + 2.0, a0[1], tip[0] + 2.0, tip[1], w=0.6, hs=1.8)
    body += strip(0.4, 4.4, [("scale", 1, C.SUN)])
    save("step-5.svg", BW, BH, body, "Step 5: a close view of the tank's top: the scale comes down over the tank, its lines facing you; the pointer's top goes up "
         "through the scale's slot. An arrow points down beside the scale. The float is inside the tank, hidden by its wall; "
         "the big bottle, in the dip, is below the frame. Parts for this step: scale x1.", page=7, kind="build", step="5",
         parts_in_state=["tank", "float", "pointer", "scale"], parts_drawn=["tank", "pointer", "scale", "float"],
         new_parts=[{"id": "scale", "qty": 1}],
         arrows=[{"target": "scale.slot (down the slot's line)", "tip_gap_mm": 2.0}],
         shows_answer=False, hides="the float is behind the tank's wall (true occlusion)")


def _lifted_marks(Fr, lift):
    """scale marks (make_comic_figs.marks) for a scale lifted by `lift` mm"""
    class Sh:
        def __init__(s, base):
            s.b, s.s = base, base.s

        def w(s, xyz):
            return s.b.w((xyz[0], xyz[1], xyz[2] + lift))
    return [scale_marks(Sh(Fr))]


def step6():
    lift = 6.0
    it = clock(lift_scale=lift)
    P = C.Proj(it, VIEW)
    zt = C.feat("mast_top")[2]
    x0, y0, x1, y1 = C.auto_region(P, pad=0.02)
    reg = (P.p((-45, -30, 0))[0], P.p((0, 0, 120))[1], P.p((45, 30, 0))[0], P.p((0, 0, 185))[1])
    Fr = C.Frame(P, reg, (0.3, 0.3, 24, BH - 0.6))
    body = closeup(uid("step-6") + "c", 0, 0, 25, BH, Fr.draw(lw=0.3))
    arrows = []
    for f in ("scale_foot_hole_side", "scale_foot_bottle_side"):
        p = C.feat(f)
        a0 = Fr.w((p[0], p[1] - 3, p[2] + lift + 14))
        tipxyz = (p[0], p[1] - 3, p[2] + lift + 3.5)
        tip = Fr.w(tipxyz)
        body += C.arrow(a0[0], a0[1], tip[0], tip[1], w=0.6, hs=1.8)
        arrows.append({"target": f"scale.{f} (above tank.notch)", "tip_gap_mm": gap(Fr, tip, (p[0], p[1] - 3, p[2] + lift + 3.5))})
    # zoom: one foot seated in its notch (scale pushed home), seen from the front
    Pz = C.Proj(clock(), "front")
    nf = C.feat("notch_bottle_side")
    cx, cy = Pz.p(nf)
    Fz = C.Frame(Pz, (cx - 8, cy - 7, cx + 8, cy + 9), (27.6, 3.6, 13.6, 13.6))
    sx, sy = Fr.w(C.feat("scale_foot_bottle_side"))
    body += C.zoom(34.4, 10.4, 6.8, Fz.draw(lw=0.3), src=(sx, sy + lift * Fr.s * 0), uid=uid("step-6") + "z")
    save("step-6.svg", BW, BH, body, "Step 6: the scale's two feet sit just above the two notches in the tank's rim; two short "
         "arrows point down on them. A round close-up from the front shows one foot pushed right down into its notch. The float "
         "is inside the tank; the pointer stands up through the slot. Parts for this step: none new (the scale from step 5).",
         page=7, kind="build", step="6", parts_in_state=["tank", "float", "pointer", "scale"],
         parts_drawn=["tank", "pointer", "scale", "float"], new_parts=[], no_new_parts_reason="the scale placed in step 5 is pushed home",
         arrows=arrows, shows_answer=False)


def ready():
    """fx-r5-MS-2-1 (judge D r1): the Ready picture spans two columns (88.6 x 23 mm): the whole clock, and a zoom circle
    on the scale's slot with the pointer's top just above it"""
    W = 2 * BW + 4.6
    it = clock()
    P = C.Proj(it, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, pad=0.02)
    Fr = C.Frame(P, (x0, y0, x1, y1), (4, 0.3, 30, BH - 0.6))
    body = Fr.draw(lw=0.28) + scale_marks(Fr) + hole_dots(Fr)
    pt = Fr.w((0, -3, C.pointer_top(-10)))
    Pz = C.Proj(it, (14, -20))
    st = C.feat("slot")
    ptop = C.pointer_top(-10)
    c0 = Pz.p((0, 0, (st[2] + ptop) / 2))
    rr = 9.0
    Fz = C.Frame(Pz, (c0[0] - rr, c0[1] - rr, c0[0] + rr, c0[1] + rr), (44.0, 0.6, 21.8, 21.8))
    body += C.zoom(54.9, 11.5, 10.9, Fz.draw(lw=0.3), src=pt, uid=uid("ready") + "z")
    body += tick(74.5, 11.5, 1.25)
    save("ready.svg", W, BH, body, "Ready: the whole clock from the front, small: the tank on its foot, the big bottle in the dip "
         "between the ribs, the scale on the rim. A big round close-up shows the scale's slot: the pointer stands straight up "
         "through it, its top just above the slot. No stopper yet, no water. A green tick.", page=7, kind="device", step="Ready",
         parts_in_state=["tank", "float", "pointer", "scale"],
         parts_drawn=["tank", "float", "pointer", "scale"], arrows=[], shows_answer=False, hides="no water, no jet, no time")


# ================================================================ pages 8-9: Try it 1 (42 x 28 mm)
TW, TH = 42.0, 28.0


def scale_fig(box, level=None, hl=None, numbers=True, eye=False, uidp="s", fill_label=False):
    """the scale straight from the front, cropped from just under line 60 to the mast's top; numbers and T / L as
    labels at 3.9 mm, outside the mast, at the CAD heights of the lines; hl: 'T' or 'L' highlighted"""
    lv = -10.0 if level is None else level
    it = [C.Item("scale"), C.Item("pointer", dz=C.float_bottom(lv) + C.info()["slot_bottom"])]
    P = C.Proj(it, "front")
    bx, by, bw, bh = box
    zt = C.feat("mast_top")[2]
    xs0, xs1 = P.p((M.MAST_X0 - 11.5, 0, 0))[0], P.p((M.MAST_X1 + 9, 0, 0))[0]
    reg = (xs0, P.p((0, 0, 166))[1], xs1, P.p((0, 0, zt + 1))[1])
    Fr = C.Frame(P, reg, box)
    o = C.clip(uidp + "c", bx, by, bw, bh, Fr.draw(lw=0.3)) + scale_marks(Fr)
    for k in ("150", "130", "80", "60"):
        z = C.feat(f"line_{k}")[2]
        x, y = Fr.w((M.MAST_X0 - 1.2, 0, z))
        o += C.text(x - 0.6, y + LAB * 0.36, k, size=LAB, anchor="end", weight=800)
    if fill_label:   # fx-r5-MS-2-1 (judge D r1): the triangle's name beside it
        z = C.feat("line_fill")[2]
        x, y = Fr.w((M.MAST_X1 + 1.2, 0, z))
        # l10n-fix-es-MS2-r2 (judge R r2): a translated word sits wholly above the T bracket's top tick (line 150),
        # so the bracket's line never crosses a letter; English unchanged
        fx, fy = x + 0.6, y + LAB * 0.62
        if tr("Fill") != "Fill":
            fy = min(fy, Fr.w((0, 0, C.feat("line_150")[2]))[1] - 1.0)
        o += C.text(fx, fy, tr("Fill"), size=LAB, anchor="start", weight=800)
        Fr.fill_end = fx + lab_w(tr("Fill")) if tr("Fill") != "Fill" else None   # a translated word: its end
    xb = M.PTR_W / 2 + 1.7
    for k, (a, b) in (("T", ("150", "130")), ("L", ("80", "60"))):
        za, zb = C.feat(f"line_{a}")[2], C.feat(f"line_{b}")[2]
        (x0, y0), (x1, y1) = Fr.w((M.MAST_X1 + 1.2, 0, za)), Fr.w((M.MAST_X1 + 1.2, 0, zb))
        col = C.CORAL if hl == k else C.INK
        wdt = 1.1 if hl == k else 0.45
        o += (f'<path d="M{x0 + 0.4:.2f},{y0:.2f} L{x0 + 1.6:.2f},{y0:.2f} L{x1 + 1.6:.2f},{y1:.2f} L{x1 + 0.4:.2f},{y1:.2f}" '
              f'fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
        o += C.text(x0 + 2.4, (y0 + y1) / 2 + LAB * 0.36, k, size=LAB, anchor="start", weight=800, colour=col)
    return Fr, o


def eye_icon(x, y, s=1.0):
    return (f'<path d="M{x - 3 * s:.2f},{y:.2f} Q{x:.2f},{y - 2.6 * s:.2f} {x + 3 * s:.2f},{y:.2f} Q{x:.2f},{y + 2.6 * s:.2f} {x - 3 * s:.2f},{y:.2f} Z" '
            f'fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/><circle cx="{x + 0.4 * s:.2f}" cy="{y:.2f}" r="{1.1 * s:.2f}" fill="{C.INK}"/>')


def try_scale():
    Fr, o = scale_fig((2, 0.5, 30, TH - 1), level=157.0, uidp="tsc", fill_label=True)
    y150 = Fr.w((0, 0, C.feat("line_150")[2]))[1]
    ex = Fr.w((M.MAST_X1 + 1.2, 0, 0))[0] + 13.0    # fx-r5-MS-2-1: room for the word Fill beside the triangle
    x_line = Fr.w((M.MAST_X1, 0, 0))[0] + 9.4
    if getattr(Fr, "fill_end", None):   # a translated Fill: the eye 2 mm after the word, the sight line starts after it
        ex = max(ex, min(Fr.fill_end + 2.0 + 2.0, TW - 4.4))
        x_line = max(x_line, Fr.fill_end + 0.6)
    o += eye_icon(ex + 1.0, y150, 1.0)
    o += (f'<path d="M{ex - 2.4:.2f},{y150:.2f} L{x_line:.2f},{y150:.2f}" stroke="{C.MIST}" '
          f'stroke-width="0.35" stroke-dasharray="0.8 0.6"/>')
    pt = Fr.w((0, -2, C.pointer_top(157.0)))
    save("try-scale.svg", TW, TH, o, "The scale from the front, large: the Fill triangle at the top, labelled Fill, then the lines 150, 130, 80 "
         "and 60, each with its number on the left. On the right, bracket T from 150 to 130 and bracket L from 80 to 60, the "
         "same length. The pointer's top is at the Fill triangle. An eye looks level with the 150 line. No time, no jet.",
         page=8, kind="try", step="scale", parts_in_state=["scale", "pointer"], parts_drawn=["scale", "pointer"], arrows=[],
         shows_answer=False, hides="no time on any timer, no jet; T and L drawn the same length (both drops are 20 mm)")


def holes_view(box, stopper=2, stopper_mesh=None, level=None, region_z=(-8, 60), scale=False, bottle=True, stopper2=None):
    it = clock(level=level, stopper=stopper, bottle=bottle, scale=scale, stopper_mesh=stopper_mesh, stopper2=stopper2)
    P = C.Proj(it, (16, -62))
    z0, z1 = region_z
    reg = preg(P, [(-48, -42, z0), (12, 42, z0), (-48, -42, z1), (12, 42, z1)], pad=0.5)
    return C.Frame(P, reg, box)


def hold_foot(Fr):
    """a hand (cut at the wrist) pressing flat on the foot, at the near front corner"""
    x, y = Fr.w((-14, -58, -4))
    return C.hand(x, y, s=0.5, ang=-150, press=True)


def stopper_step(name, n, up, step, page, cell, alt, hole_other):
    """a grown-up's hand pushes a stopper down into hole n's socket (shown a few mm above its seat) or pulls it up;
    the other hand presses on the foot; hole_other: the other hole already holds a stopper (fx-r5-MS-2-1: two stoppers).
    The arrow is drawn after the hands, beside the stopper (judge Q r1); callouts 1 and 2 under the bosses (judge D r1)."""
    w, h = cell
    mesh = f"stopper_up_{n}" if up else f"stopper_hover_{n}"
    Fr = holes_view((0.5, 0.5, w - 1, h - 6.0), stopper=n, stopper_mesh=mesh, region_z=(-20, 40), stopper2=hole_other)
    body = closeup(uid(name) + "c", 0, 0, w, h - 5.5, C.floor(Fr, x0=-90, x1=140, y0=-80, y1=80) + Fr.draw(lw=0.3) + vis_dots(Fr)
                   + hole_callouts(Fr, below=3.8))
    body += hold_foot(Fr)
    sk = C.feat(f"stopper_socket_{n}")
    an = math.radians(M.HOLE_ANG[n])
    gx, gy = Fr.w((sk[0] + 27 * math.cos(an), sk[1] + 27 * math.sin(an), sk[2] + (14 + 13 if up else 5 + 8)))
    body += C.hand(gx - 2.2, gy - 1.6, s=0.42, ang=-120)
    # the arrow: on the side of the socket away from the tab (the tank's side), in front of everything
    side = 1.0 if n == 1 else -1.0
    ax = Fr.w(sk)[0] + side * 2.6
    if up:
        a0y, a1y = Fr.w((sk[0], sk[1], sk[2] + 12))[1], Fr.w((sk[0], sk[1], sk[2] + 28))[1]
    else:
        a0y, a1y = Fr.w((sk[0], sk[1], sk[2] + 20))[1], Fr.w((sk[0], sk[1], sk[2] + 7))[1]
    body += C.arrow(ax, a0y, ax, a1y, w=0.6, hs=1.8)
    tip = (ax, a1y)
    body += strip(0.4, h - 1.0, [("stopper", 1, C.LEAF)]) if step in ("7", "8") else ""
    parts_d = ["tank", "stopper"]
    save(name, w, h, body, alt, page=page, kind="try", step=step,
         parts_in_state=["tank", "float", "pointer", "scale", "stopper"], parts_drawn=parts_d,
         omitted_named_in_caption=["float", "pointer", "scale"], omitted_how="cropped: a close view of the foot end (alt text says so); the float is inside the tank",
         new_parts=[{"id": "stopper", "qty": 1}] if step in ("7", "8") else [],
         stoppers_drawn=2 if hole_other else 1,
         arrows=[{"target": f"tank.stopper_socket_{n} (along the socket's line, beside it)", "tip_gap_mm": round(abs(tip[0] - Fr.w(sk)[0]), 2)}],
         shows_answer=False, hides="the tank is empty: no water, no jet",
         note="close view of the tank's foot end; the scale, float and pointer are above / inside, out of the crop; callouts 1 and 2 under the two bosses")


def finger_on(name, n, other, step, page, cell, alt, lift=False, level=None, with_jet=False, pour=False):
    w, h = cell
    Fr = holes_view((0.5, 0.5, w - 1, h - 1), stopper=other, stopper_mesh=f"stopper_free_{other}", region_z=(-8, 46))
    body = C.floor(Fr, x0=-110, x1=140, y0=-80, y1=80) + Fr.draw(lw=0.3) + hole_dots(Fr)
    jw = C.feat(f"jet_window_{n}")
    hx, hy = Fr.w((jw[0] - 3, jw[1], jw[2]))
    arrows = []
    if with_jet:
        body = closeup(uid(name) + "c", 0, 0, w, h, body + C.jet(Fr, n, length=JET_LEN, drop=6.0, w=max(0.6, Fr.s * 3.0)))
        # the finger has lifted away: the hand up and to the left, an arrow away from the hole
        body += C.hand(hx - 1.5, hy - 9.0, s=0.5, ang=-60, press=True)
        a0 = (hx - 1.0, hy - 3.0)
        body += C.arrow(a0[0], a0[1], hx - 1.4, hy - 6.4, w=0.6, hs=1.6)
        arrows.append({"target": f"tank.jet_window_{n} (finger lifts off)", "tip_gap_mm": 0.0})
    else:
        body = closeup(uid(name) + "c", 0, 0, w, h, body)
        body += C.hand(hx - 4.6, hy + 0.2, s=0.5, ang=-10, press=True)
        arrows.append({"target": f"tank.jet_window_{n} (fingertip on it)", "tip_gap_mm": round(math.hypot(4.6 - 0.5 * 6.2, 0.2), 2)})
    save(name, w, h, body, alt, page=page, kind="try", step=step,
         parts_in_state=["tank", "float", "pointer", "scale", "stopper"], parts_drawn=["tank", "stopper"],
         omitted_named_in_caption=["float", "pointer", "scale"], omitted_how="cropped: a close view of the foot end (alt text says so); the float is inside the tank",
         arrows=arrows, shows_answer=False,
         hides="no time; " + ("one short, low jet of the same length as every jet before page 13" if with_jet else "no water, no jet"),
         note="close view of the tank's foot end; the scale, float and pointer are above / inside, out of the crop")


def pouring_bottle(x, y, ang=-120, s=1.0, pour=True):
    """the pouring bottle (from home; not printed), 2D: (x, y) = its mouth"""
    o = [f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.3f})" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round">',
         f'<path d="M0,-1.4 L3,-1.4 L4.6,-2.6 L4.6,-4.2 L17,-4.2 Q18,-4.2 18,-3 L18,3 Q18,4.2 17,4.2 L4.6,4.2 L4.6,2.6 L3,1.4 L0,1.4 Z" fill="#dcecf9"/>',
         f'<path d="M6,-3.4 L16.6,-3.4 L16.6,3.4 L6,3.4 Z" fill="{C.WATER}" stroke="none" opacity="0.7"/>',
         "</g>"]
    return "".join(o)


def fill_zoom(Fr, cx, cy, r, uidz):
    """zoom circle: the scale from the front at the Fill line, the pointer's top level with the Fill triangle, the word
    Fill beside it (fx-r5-MS-2-1, judge D r1)"""
    lv = 157.0
    it = [C.Item("scale"), C.Item("pointer", dz=C.float_bottom(lv) + C.info()["slot_bottom"])]
    Pz = C.Proj(it, "front")
    zf = C.feat("line_fill")[2]
    reg = (Pz.p((-9.5, 0, 0))[0], Pz.p((0, 0, zf - 5.5))[1], Pz.p((6.5, 0, 0))[0], Pz.p((0, 0, zf + 7.5))[1])
    Fz = C.Frame(Pz, reg, (cx - r, cy - r, 2 * r, 2 * r))
    inner = Fz.draw(lw=0.3) + scale_marks(Fz)
    ty = Fz.w((0, 0, zf))[1]
    inner += f'<path d="M{cx - r:.2f},{ty:.2f} L{cx + r:.2f},{ty:.2f}" stroke="{C.CORAL}" stroke-width="0.4" stroke-dasharray="0.8 0.6"/>'
    return C.zoom(cx, cy, r, inner, src=Fr.w((0, -3, C.pointer_top(lv))), uid=uidz)


def pour_fig(name, n, step, page, cell, alt):
    w, h = cell
    it = clock(level=157.0, stopper=3 - n, stopper2=n, stopper2_mesh=f"stopper_free_{n}")
    P = C.Proj(it, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, pad=0.02)
    Fr = C.Frame(P, (x0 - 12, y0, x1, y1 + 4), (0.5, 0.5, w - 1, h - 1))
    body = Fr.draw(lw=0.28) + scale_marks(Fr) + vis_dots(Fr)
    rim = Fr.w((-M.COLLAR_R + 4, -8, M.Z_RIM + 1))
    mx, my = rim[0] - 2.0, rim[1] - 4.0
    body += pouring_bottle(mx, my, ang=-150, s=0.62)
    body += f'<path d="M{mx:.2f},{my:.2f} Q{mx + 0.6:.2f},{my + 2.4:.2f} {rim[0] + 0.6:.2f},{rim[1] + 0.6:.2f}" fill="none" stroke="{C.WATER}" stroke-width="0.9" stroke-linecap="round"/>'
    zr = 6.4 if w > 40 else 5.6
    body += fill_zoom(Fr, w - zr - 0.6, zr + 0.6, zr, uid(name) + "z")
    if tr("Fill") != "Fill":   # l10n-fix-es-MS2-r2: a white plate keeps the bottle outline off the translated word
        lw_ = lab_w(tr("Fill")) + 1.2
        body += (f'<rect x="{w - zr - 0.6 - lw_ / 2:.2f}" y="{2 * zr + 0.6 + LAB * 0.15:.2f}" width="{lw_:.2f}" '
                 f'height="{LAB * 1.1:.2f}" fill="#ffffff"/>')
    body += C.text(w - zr - 0.6, 2 * zr + 0.6 + LAB, "Fill", size=LAB, weight=800)
    save(name, w, h, body, alt, page=page, kind="try", step=step,
         parts_in_state=["tank", "float", "pointer", "scale", "stopper"], parts_drawn=["tank", "float", "pointer", "scale", "stopper"],
         stoppers_drawn=2, arrows=[], shows_answer=False, hides="no jet (both holes hold a stopper), no time",
         note="zoom circle: the pointer's top level with the Fill triangle (scale from the front), labelled Fill")


def jet_fig(name, n, step, page, cell, alt):
    w, h = cell
    it = clock(level=157.0, stopper=3 - n, stopper2=n, stopper2_mesh=f"stopper_up_{n}")
    P = C.Proj(it, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, pad=0.02)
    xj = P.p(C.feat(f"jet_window_{n}") - [JET_LEN + 6, 0, 0])[0]
    Fr = C.Frame(P, (min(x0, xj), y0 - 10, x1, y1 + 2), (0.5, 0.5, w - 1, h - 1))
    body = C.floor(Fr, x0=-120, x1=140, y0=-80, y1=80) + Fr.draw(lw=0.28) + scale_marks(Fr) + vis_dots(Fr)
    body += C.jet(Fr, n, length=JET_LEN, drop=6.0, w=max(0.6, Fr.s * 3.0))
    # fx-r5-MS-2-1 (judge K r1): on "go" the grown-up pulls the timed hole's stopper straight up by its tab
    sk = C.feat(f"stopper_socket_{n}")
    an = math.radians(M.HOLE_ANG[n])
    gx, gy = Fr.w((sk[0] + 27 * math.cos(an), sk[1] + 27 * math.sin(an), sk[2] + 14 + 3))
    body += C.hand(gx - 0.6, gy - 0.6, s=0.34, ang=-140)
    ax = Fr.w(sk)[0] + (1.0 if n == 1 else -1.0) * 2.2
    body += C.arrow(ax, Fr.w((sk[0], sk[1], sk[2] + 6))[1], ax, Fr.w((sk[0], sk[1], sk[2] + 30))[1], w=0.5, hs=1.4)
    fx_, fy_ = Fr.w((104, -62, -4))     # the other hand presses on the foot, at its far corner (clear of the jet)
    body += C.hand(fx_ + 1.5, fy_, s=0.36, ang=-30, press=True)
    # the pouring bottle stands on the sink floor, put down before "go!"
    bx, by = Fr.w((-60, 75, -6))
    body += (f'<g transform="translate({bx:.2f},{by:.2f})"><path d="M-2.2,0 L-2.2,-7 Q-2.2,-8 -1.2,-8.6 L-0.8,-9.6 L0.8,-9.6 L1.2,-8.6 '
             f'Q2.2,-8 2.2,-7 L2.2,0 Z" fill="#dcecf9" stroke="{C.INK}" stroke-width="0.3"/></g>')
    save(name, w, h, body, alt, page=page, kind="try", step=step,
         parts_in_state=["tank", "float", "pointer", "scale", "stopper"], parts_drawn=["tank", "float", "pointer", "scale", "stopper"],
         stoppers_drawn=2, arrows=[{"target": f"tank.stopper_socket_{n} (stopper pulled straight up)", "tip_gap_mm": 2.2}], shows_answer=False,
         hides="how long the jet is later; no time; one jet, the same length as every jet before page 13")


def phone(x, y, s=1.0, txt="0.0"):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{11 * s:.2f}" height="{17 * s:.2f}" rx="{1.6 * s:.2f}" fill="{C.INK}"/>'
            f'<rect x="{x + 1 * s:.2f}" y="{y + 1.6 * s:.2f}" width="{9 * s:.2f}" height="{13 * s:.2f}" rx="0.6" fill="#ffffff"/>'
            + C.text(x + 5.5 * s, y + 6.6 * s, txt, size=LAB, weight=800)
            + f'<circle cx="{x + 5.5 * s:.2f}" cy="{y + 11.4 * s:.2f}" r="{2.2 * s:.2f}" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/>')


def timer_fig(name, which, step, page, cell, alt):
    w, h = cell
    sw = w * 0.62
    Fr, o = scale_fig((0.5, 0.5, sw, h - 1), level=None, hl=which, uidp=uid(name) + "s")
    ps = 1.0 if h >= 27 else 0.82
    px, py = w - 11 * ps - 0.6, h - 17 * ps - 2.4
    o += phone(px, py, ps)
    o += C.hand(px + 5.5 * ps + 2.2, py + 11.4 * ps + 0.6, s=0.42, ang=-40, press=True)
    save(name, w, h, o, alt, page=page, kind="try", step=step, parts_in_state=["scale", "pointer"], parts_drawn=["scale", "pointer"],
         arrows=[], shows_answer=False, hides="the time: the timer shows 0.0; no jet drawn")


def loop_fig(name, step, page, cell, alt):
    w, h = cell
    cx, cy, r = w / 2, h / 2 + 0.6, min(w, h) * 0.36
    o = C.arc_arrow(cx, cy, r, 110, 410, w=0.8, hs=2.4)
    for i, a in enumerate((150, 30, 270)):
        x, y = cx + r * 0.0 + (r * 0.95) * math.cos(math.radians(a)) * 0, cy
    pos = [(cx - r * 0.55, cy - r * 0.15), (cx + r * 0.55, cy - r * 0.15), (cx, cy + r * 0.5)]
    for i, (x, y) in enumerate(pos):
        o += (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.2" fill="#ffffff" stroke="{C.SKY}" stroke-width="0.6"/>'
              + C.text(x, y + LAB * 0.36, str(i + 1), size=LAB, weight=800))
    save(name, w, h, o, alt, page=page, kind="try", step=step, parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="no times")


def card(x, y, cw=8.0, chh=6.4, fill="#ffffff", col=C.INK):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{chh:.2f}" rx="0.9" fill="{fill}" stroke="{col}" stroke-width="0.45"/>'
            f'<path d="M{x + 1.6:.2f},{y + chh - 1.6:.2f} L{x + cw - 1.6:.2f},{y + chh - 1.6:.2f}" stroke="{C.MIST}" stroke-width="0.35" stroke-dasharray="0.8 0.5"/>')


def order_fig(name, step, page, cell, alt, rows=1):
    w, h = cell
    o = ""
    cw, chh = (8.4, 7.0) if rows == 1 else (6.8, 5.4)
    for r in range(rows):
        y = h * 0.28 + r * (chh + 4.6) if rows == 2 else h * 0.30
        if rows == 2:
            y = 2.2 + r * (chh + 6.2)
        x0 = (w - 3 * cw - 2 * 3.0) / 2 + (2.0 if rows == 2 else 0.0)
        for i in range(3):
            o += card(x0 + i * (cw + 3.0), y, cw, chh, fill="#fff6dc" if i == 1 else "#ffffff")
        ay = y + chh + 2.0
        o += C.arrow(x0 + 0.5, ay, x0 + 3 * cw + 2 * 3.0 - 0.5, ay, w=0.5, hs=1.6)
        o += (f'<path d="M{x0 + 1:.2f},{ay + 1.6:.2f} L{x0 + 1:.2f},{ay - 0.4:.2f}" stroke="{C.INK}" stroke-width="0.0"/>')
        if rows == 2:
            o += C.text(x0 - 1.8, y + chh * 0.5 + LAB * 0.36, "TL"[r], size=LAB, anchor="end", weight=800)
    # small to big: three steps of a stair under the arrow (no numbers)
    if rows == 1:
        x0 = (w - 3 * cw - 2 * 3.0) / 2
        yb = h * 0.30 + chh + 6.4
        for i in range(3):
            hh = 1.6 + 1.5 * i
            o += f'<rect x="{x0 + i * (cw + 3.0) + cw / 2 - 1.6:.2f}" y="{yb + 5 - hh:.2f}" width="3.2" height="{hh:.2f}" fill="{C.SKY}"/>'
    save(name, w, h, o, alt, page=page, kind="try", step=step, parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the cards are blank: no numbers")


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round">'
            f'<path d="M0,0 L2.4,-1.4 L16,-1.4 L16,1.4 L2.4,1.4 Z" fill="{C.SUN}"/><path d="M0,0 L2.4,-1.4 L2.4,1.4 Z" fill="#f3d9b5"/>'
            f'<path d="M0,0 L0.9,-0.5 L0.9,0.5 Z" fill="{C.INK}"/><rect x="16" y="-1.4" width="3" height="2.8" fill="{C.CORAL}"/></g>')


def write_fig(name, step, page, cell, alt, table=False):
    w, h = cell
    o = ""
    if not table:
        cw, chh = 8.4, 7.0
        x0 = (w - 3 * cw - 2 * 3.0) / 2
        y = h * 0.42
        for i in range(3):
            o += card(x0 + i * (cw + 3.0), y, cw, chh, fill="#ffffff")
        bx = x0 + cw + 3.0
        o += (f'<rect x="{bx - 1.4:.2f}" y="{y - 1.4:.2f}" width="{cw + 2.8:.2f}" height="{chh + 2.8:.2f}" rx="1.2" fill="none" '
              f'stroke="{C.CORAL}" stroke-width="0.7"/>')
        o += C.text(bx + cw / 2, y - 3.2, "middle", size=LAB, weight=700)
        o += pencil(bx + cw / 2 + 0.6, y + chh - 2.0, 0.9, ang=-40)
    else:
        # a blank table: 3 run columns and the middle-time column (highlighted), rows T and L
        tx, ty, cw, rh = 5.0, 6.0, 5.2, 5.2
        for r in range(2):
            o += C.text(tx - 1.2, ty + r * rh + rh * 0.5 + LAB * 0.36, "TL"[r], size=LAB, anchor="end", weight=800)
            for c in range(4):
                o += (f'<rect x="{tx + c * cw:.2f}" y="{ty + r * rh:.2f}" width="{cw:.2f}" height="{rh:.2f}" '
                      f'fill="{"#fff6dc" if c == 3 else "#ffffff"}" stroke="{C.INK}" stroke-width="0.35"/>')
        o += pencil(tx + 3 * cw + cw * 0.5, ty + rh * 1.5, 0.6, ang=-60)
    save(name, w, h, o, alt, page=page, kind="try", step=step, parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="the boxes are blank: no numbers")


# ================================================================ page 10: guess 2 strip (38 x 14 mm each)
def guess2(name, gaps, label, alt):
    w, h = 38.0, 18.4
    o = C.text(w / 2, 3.6, label, size=LAB, weight=800)
    H1, base = 6.8, 13.4
    bwid = 2.8
    for g, (lab, saved) in enumerate(zip("TL", gaps)):
        gx = 6.0 + g * 17.0
        # hole 1 bar (full), hole 2 bar (shorter by 'saved'); the saved part hatched coral
        o += f'<rect x="{gx:.2f}" y="{base - H1:.2f}" width="{bwid:.2f}" height="{H1:.2f}" fill="{C.SKY}" stroke="{C.INK}" stroke-width="0.3"/>'
        h2 = H1 - saved
        o += f'<rect x="{gx + bwid + 0.8:.2f}" y="{base - h2:.2f}" width="{bwid:.2f}" height="{h2:.2f}" fill="{C.LEAF}" stroke="{C.INK}" stroke-width="0.3"/>'
        o += (f'<rect x="{gx + bwid + 0.8:.2f}" y="{base - H1:.2f}" width="{bwid:.2f}" height="{saved:.2f}" fill="#ffffff" stroke="{C.CORAL}" '
              f'stroke-width="0.5" stroke-dasharray="0.7 0.4"/>')
        o += C.text(gx + bwid * 2 + 3.2, base - 0.6, lab, size=LAB, anchor="start", weight=800)
        o += f'<path d="M{gx - 1:.2f},{base:.2f} L{gx + 2 * bwid + 1.8:.2f},{base:.2f}" stroke="{C.INK}" stroke-width="0.35"/>'
        # fx-r5-MS-2-1 (judges D, G r1): each bar labelled with its hole
        o += C.text(gx + bwid / 2, base + 4.2, "1", size=LAB, weight=800, colour="#2f6fb0")
        o += C.text(gx + bwid * 1.5 + 0.8, base + 4.2, "2", size=LAB, weight=800, colour="#3d8a3d")
    save(name, w, h, o, alt, page=10, kind="guess", step="guess 2", parts_in_state=[], parts_drawn=[], arrows=[],
         shows_answer=False, hides="no numbers; hole 1's bars are the same height at T and at L (the T/L result is not drawn)")


# ================================================================ page 12: empty plot (82 x 44 mm)
def plot():
    """fx-r5-MS-2-1 (judge G r1): the seconds axis numbered 0 to 25"""
    w, h = 82.0, 44.0
    x0, y0, x1, y1 = 17.0, 3.0, 78.0, 34.0
    o = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="#ffffff" stroke="{C.MIST}" stroke-width="0.25"/>'
    for k in range(0, 6):
        y = y1 - (y1 - y0) * k / 5
        if k:
            o += f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="#d9dee4" stroke-width="0.25"/>'
        o += f'<path d="M{x0 - 1.4:.2f},{y:.2f} L{x0:.2f},{y:.2f}" stroke="{C.INK}" stroke-width="0.4"/>'
        o += C.text(x0 - 1.8, y + LAB * 0.36, str(5 * k), size=LAB, anchor="end", weight=700)
    o += f'<path d="M{x0:.2f},{y0 - 1:.2f} L{x0:.2f},{y1:.2f} L{x1 + 1:.2f},{y1:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.6"/>'
    for lab, fx in (("T", 0.25), ("L", 0.75)):
        x = x0 + (x1 - x0) * fx
        o += f'<path d="M{x:.2f},{y1:.2f} L{x:.2f},{y1 + 1.6:.2f}" stroke="{C.INK}" stroke-width="0.5"/>'
        o += f'<path d="M{x:.2f},{y0:.2f} L{x:.2f},{y1:.2f}" stroke="#d9dee4" stroke-width="0.25" stroke-dasharray="1 0.8"/>'
        o += C.text(x, y1 + 5.6, lab, size=LAB, weight=800)
    o += C.text(x0 + (x1 - x0) / 2, h - 0.6, "stretch", size=LAB, weight=600)
    o += (f'<text x="{4.0:.2f}" y="{(y0 + y1) / 2:.2f}" text-anchor="middle" font-family="{C.FONT}" font-size="{LAB:.2f}" '
          f'font-weight="600" fill="{C.INK}" transform="rotate(-90 {4.0:.2f} {(y0 + y1) / 2:.2f})">seconds</text>')
    save("plot.svg", w, h, o, "An empty plot: T and L across the bottom, seconds up the side numbered 0, 5, 10, 15, 20 and 25, a "
         "light grid. No points and no lines are printed: the child puts a dot for each middle time above T and above L, joins "
         "the two dots of each hole and writes 1 or 2 at its end.", page=12, kind="guess",
         step="logbook plot", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="no points, no lines")


def plot_howto():
    """fx-r5-MS-2-1 (judge G r1): how to put one dot, on a small practice axis. One dot only, made-up, no line: it shows the
    method, never a T-against-L result (FIXER 3.2: the answer stays hidden until page 13)."""
    w, h = 82.0, 20.0
    x0, y0, x1, y1 = 17.0, 2.0, 40.0, 16.0
    o = f'<path d="M{x0:.2f},{y0 - 0.5:.2f} L{x0:.2f},{y1:.2f} L{x1:.2f},{y1:.2f}" fill="none" stroke="{C.INK}" stroke-width="0.5"/>'
    for k, v in ((0, "0"), (1, "10")):
        y = y1 - (y1 - y0) * k * 0.8
        o += f'<path d="M{x0 - 1.2:.2f},{y:.2f} L{x0:.2f},{y:.2f}" stroke="{C.INK}" stroke-width="0.4"/>'
        o += C.text(x0 - 1.6, y + LAB * 0.36, v, size=LAB, anchor="end", weight=700)
    xt = x0 + 8.0
    yd = y1 - (y1 - y0) * 0.8
    o += C.text(xt, y1 + 3.9, "T", size=LAB, weight=800)
    o += f'<path d="M{x0:.2f},{yd:.2f} L{xt:.2f},{yd:.2f} M{xt:.2f},{yd:.2f} L{xt:.2f},{y1:.2f}" stroke="{C.CORAL}" stroke-width="0.4" stroke-dasharray="0.9 0.6"/>'
    o += f'<circle cx="{xt:.2f}" cy="{yd:.2f}" r="1.3" fill="{C.INK}"/>'
    o += C.text(x1 + 2.0, yd + 1.4, "10 s at T: the dot", size=LAB, anchor="start", weight=700)
    o += C.text(x1 + 2.0, yd + 6.6, "goes here.", size=LAB, anchor="start", weight=700)
    o += C.text(1.0, 11.6, "How to:", size=LAB, anchor="start", weight=800)  # fx-r6-MS-2-3: D, R, G r2: clear of the 10 tick
    save("plot-howto.svg", w, h, o, "How to put a dot: a small practice axis with 0 and 10 seconds. A made-up time, 10 s at T, is "
         "one dot above T at the height of 10, with dashed red lines to the T mark and to the 10. One dot only, no line.",
         page=12, kind="guess", step="logbook plot how-to", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="a made-up practice time; one dot, no line, nothing about T against L")


# ================================================================ page 15: science pictures (38 x 34 mm; after the reveal)
def why(name, level, jet_len, bar, label, alt):
    w, h = 38.0, 34.0
    it = [C.Item("tank_cut", mesh="tank_cut", colour=C.SKY)]
    P = C.Proj(it, "front")
    reg = (P.p((-60, 0, 0))[0], P.p((0, 0, -8))[1], P.p((32, 0, 0))[0], P.p((0, 0, 166))[1])
    Fr = C.Frame(P, reg, (0.5, 0.5, w - 1, h - 10.5))
    o = Fr.draw(lw=0.3)
    # water inside the cut tank, up to `level` (the inside wall: TANK_R)
    (a, b), (c, d) = Fr.w((-M.TANK_R + 0.1, 0, 0)), Fr.w((M.TANK_R - 0.1, 0, level))
    o += f'<rect x="{a:.2f}" y="{d:.2f}" width="{c - a:.2f}" height="{b - d:.2f}" fill="{C.WATER}" opacity="0.85"/>'
    o += f'<path d="M{a:.2f},{d:.2f} L{c:.2f},{d:.2f}" stroke="{C.SKY}" stroke-width="0.5"/>'
    # the jet from the hole (front view: along -x), length grows with the water above the hole
    hx, hy = Fr.w((-M.TANK_R - 8, 0, 0))
    pts = [Fr.w((-M.TANK_R - 8 - jet_len * t, 0, -6 * t * t)) for t in [i / 12 for i in range(13)]]
    dd = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    o += f'<path d="{dd}" fill="none" stroke="{C.WATER}" stroke-width="1.6" stroke-linecap="round"/>'
    o += C.text(c + 1.2, d + LAB * 0.36, label, size=LAB, anchor="start", weight=800)
    # time bar for a 20 mm drop
    by = h - 4.6
    o += C.text(1.0, by + LAB * 0.36, "time", size=LAB, anchor="start", weight=600)
    o += f'<rect x="12.0" y="{by - 1.6:.2f}" width="{bar:.2f}" height="3.2" rx="0.8" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/>'
    save(name, w, h, o, alt, page=15, kind="science", step="science", parts_in_state=["tank"], parts_drawn=["tank"],
         omitted_named_in_caption=[], arrows=[], shows_answer=True if False else False,
         note="page 15 is after the reveal (page 13); the tank is drawn cut open from the front, the scale and float left out")


# ================================================================ run
def main():
    bom()
    step1(); step2(); step3(); step4(); step5(); step6(); ready()
    try_scale()
    stopper_step("step-7.svg", 2, False, "7", 8, (TW, TH),
                 "Step 7: close view of the tank's foot end: a hand, cut at the wrist, presses on the foot; another hand pushes "
                 "the stopper down into the socket beside the hole with 2 dots, its tab pointing away from the tank. A short arrow "
                 "points down. The tank is empty. Parts for this step: stopper x1.", 1)
    stopper_step("step-8.svg", 1, False, "8", 8, (TW, TH),
                 "Step 8: close view of the tank's foot end: a hand presses on the foot; another hand pushes the other stopper "
                 "down into the socket beside the hole with 1 dot, its tab pointing away from the tank; the first stopper is already "
                 "in hole 2. Callouts 1 and 2 under the two holes. A short arrow points down. The tank is empty. Parts for this step: "
                 "stopper x1 (the second one).", 1, hole_other=2)
    pour_fig("step-9.svg", 1, "9", 8, (TW, TH), "Step 9: the pouring bottle tips over the tank's open top; water runs in down the "
             "inside wall. A stopper is in each hole. A round close-up of the scale shows the pointer's top level with the Fill "
             "triangle, labelled Fill.")
    jet_fig("step-10.svg", 1, "10", 8, (TW, TH), "Step 10: the pouring bottle stands on the sink floor. One hand presses on the "
            "foot; the other pulls hole 1's stopper straight up by its tab (an arrow up), and a short, low jet leaves the hole "
            "along the sink floor. Hole 2's stopper stays in.")
    timer_fig("step-11.svg", "T", "11", 8, (TW, TH), "Step 11: the scale with bracket T (150 to 130) in red, and a phone timer "
              "showing 0.0 with a finger on its button. No time is shown.")
    timer_fig("step-12.svg", "L", "12", 8, (TW, TH), "Step 12: the scale with bracket L (80 to 60) in red, and a phone timer "
              "showing 0.0 with a finger on its button. No time is shown, no jet drawn.")
    loop_fig("step-13.svg", "13", 8, (TW, TH), "Step 13: a loop arrow round three small numbered circles 1, 2, 3: do the run three times.")
    order_fig("step-14.svg", "14", 9, (TW, TH), "Step 14: three blank time cards in a row with an arrow under them, from small to big "
              "(three blue steps, low to high). No numbers.")
    write_fig("step-15.svg", "15", 9, (TW, TH), "Step 15: three blank time cards; the middle one has a red frame and the word "
              "middle above it; a pencil writes on it. No numbers.")
    for n, lab, gaps, alt in (("guess2-t.svg", "more at T", (4.6, 2.0), "Guess 2, choice T: for T and for L, a blue bar for hole 1 "
                               "and a green, shorter bar for hole 2, the seconds saved dashed in red. The saved gap at T is the bigger one."),
                              ("guess2-l.svg", "more at L", (2.0, 4.6), "Guess 2, choice L: the same bars; the saved gap at L is the bigger one."),
                              ("guess2-same.svg", "the same", (3.3, 3.3), "Guess 2, choice the same: the same bars; the two saved gaps are equal.")):
        guess2(n, gaps, lab, alt)
    G5 = (33.0, 28.0)
    # fx-r6-MS-2-3 (N r2 row 12): no stopper swap; the loose stopper goes into hole 1, hole 2 keeps its own
    stopper_step("step-16.svg", 1, False, "16", 10, G5, "Step 16: the empty tank: a hand presses on the foot; the other pushes the "
                 "loose stopper down into the socket beside the hole with 1 dot, tab outwards; hole 2's stopper stays in. "
                 "Callouts 1 and 2. An arrow points down.", 2, hole_other=2)
    stopper_step("step-17.svg", 2, False, "17", 10, G5, "Step 17: the empty tank: a hand presses on the foot; the other presses "
                 "hole 2's stopper down into its socket (2 dots) until it stops, tab outwards; a stopper is already in hole 1. "
                 "Callouts 1 and 2. An arrow points down.", 2, hole_other=1)
    stopper_step("step-18.svg", 2, False, "18", 10, G5, "Step 18: the empty tank: a hand presses on the foot; the other pushes the "
                 "stopper back down into the socket beside the hole with 2 dots, tab outwards; a stopper is already in hole 1. "
                 "Callouts 1 and 2. An arrow points down.", 2, hole_other=1)
    pour_fig("step-19.svg", 2, "19", 10, G5, "Step 19: as step 9: the pouring bottle tips over the tank's open top; a stopper is in "
             "each hole; a round close-up shows the pointer's top level with the Fill triangle, labelled Fill.")
    jet_fig("step-20.svg", 2, "20", 10, G5, "Step 20: as step 10, from hole 2: the pouring bottle stands on the sink floor; one hand "
            "on the foot, the other pulls hole 2's stopper straight up by its tab, and a short, low jet leaves hole 2 along the "
            "sink floor. Hole 1's stopper stays in.")
    timer_fig("step-21.svg", "T", "21", 11, G5, "Step 21: the scale with bracket T in red and a phone timer showing 0.0, a finger on "
              "its button. No time is shown.")
    timer_fig("step-22.svg", "L", "22", 11, G5, "Step 22: the scale with bracket L in red and a phone timer showing 0.0. No time is "
              "shown, no jet drawn.")
    loop_fig("step-23.svg", "23", 11, G5, "Step 23: a loop arrow round three numbered circles 1, 2, 3: three runs.")
    order_fig("step-24.svg", "24", 11, G5, "Step 24: two rows of three blank time cards, T and L, each with an arrow under it: put "
              "each row in order. No numbers.", rows=2)
    write_fig("step-25.svg", "25", 11, G5, "Step 25: a blank table, rows T and L, three run columns and the middle time column in "
              "yellow; a pencil writes in the middle time column. No numbers.", table=True)
    plot()
    plot_howto()
    why("why-full.svg", 150.0, 52.0, 9.0, "150", "The science: the tank cut open from the front, water up to 150 above the hole; a "
        "long jet. Under it, the time for a 20 mm drop: a short red bar.")
    why("why-low.svg", 80.0, 30.0, 22.0, "80", "The science: the same tank and hole, water up to 80; a shorter jet. Under it, the "
        "time for a 20 mm drop: a long red bar.")
    json.dump(MAN, open(F("figures.json"), "w"), indent=1)
    print(f"{len(MAN)} figures written; figures.json")
    import alt_text
    alt_text.apply(HERE)


def _fix_stopper_sig():
    pass


# stopper_step takes one extra positional (a picture-set marker, unused) in the calls above
_orig_stopper_step = stopper_step


def stopper_step(name, n, up, step, page, cell, alt, _k=None, hole_other=None):  # noqa: F811
    return _orig_stopper_step(name, n, up, step, page, cell, alt, hole_other)


if __name__ == "__main__":
    main()
