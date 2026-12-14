#!/usr/bin/env python3
"""DY-2 technical figures (stage 3, s3-r6-DY-2): parts tray (page 2), the three guess cards (page 6), the parts strip and
build steps 1-4 (page 7), the flick race steps 5-9 (page 8), the string starter steps 10-16 (page 9), the tick rows and
Signor Aldo's two windmills (page 10), the two science pictures (page 13). Writes illustrations/figures.json.

Every printed part is the CAD solid (experiments/DY-2/cad/dy_2.py), posed by the CAD's own posing (cadfig.py: posed(),
starter_posed()). Arrow tips take their points from cad/features.json; each arrow's tip gap to its feature is recorded.
Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. Before page 11 no figure shows motion lines, a spiral, a timer reading other than 0.0, or a filled table;
when both tops are drawn they are drawn the same way.

Run: .venv/bin/python content/DY-2/illustrations/make_figs.py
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
VIEW = (14, -25)          # the same view of a top on its spindle in every step figure (rule 9): the flat to the right
I = C.info()

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
# tools/l10n.py sees this constant and re-runs this script in its mirror with env L10N_LABELS = JSON {English label:
# translated label} before it swaps the remaining SVG text. The labels whose box depends on the words (part tags, the
# spindle labels, the tick-row and windmill labels) use tr() and are sized to their measured width (Q-045: a localized
# label is never cut); with no map every figure is byte-identical to the English one.
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    """measured width of a bold label line (tools/comic.cap_w, a little generous, + 5 % for weight 700-800)"""
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def tag(x, y, label, col, anchor="start", chip=True):
    """a part tag sized to its (translated) label: chip in the part's colour + text; returns (svg, width).
    y is the text baseline; the tag box runs y - 3.6 ... y + 1.3."""
    t = tr(label)
    ls = [p.strip() for p in t.split("|")]   # a translated label may break with '|' (two lines, same baseline first)
    dh = (len(ls) - 1) * LAB * 1.05
    w = max(lab_w(p) for p in ls) + (4.9 if chip else 2.4)
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    o = f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="{4.9 + dh:g}" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.6"/>'
    if chip:
        o += f'<rect x="{x0 + 0.9:.2f}" y="{y - 2.4:.2f}" width="2.4" height="2.4" rx="0.5" fill="{col}" stroke="{C.INK}" stroke-width="0.25"/>'
    for i, p in enumerate(ls):
        o += C.text(x0 + (3.9 if chip else 1.2), y + i * LAB * 1.05, p, size=LAB, anchor="start", weight=700)
    return o, w


def strip(x, y, parts):
    """'new in this step' strip: one tag per part (×N name), each sized to its label"""
    o, cx = "", x
    for name, qty, col in parts:
        s, w = tag(cx, y, f"×{qty} {name}", col)
        o += s
        cx += w + 1.2
    return o, cx


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True):
    t = tr(s)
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


def leader(x0, y0, x1, y1):
    return f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{C.INK}" stroke-width="0.35"/><circle cx="{x1:.2f}" cy="{y1:.2f}" r="0.55" fill="{C.INK}"/>'


def table_line(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{C.MIST}" stroke-width="0.5"/>'


def lid2d(x0, x1, y, rim=3.2):
    """the box lid seen from the side, cut open at the front: its floor on the table and a low rim at each end"""
    return (f'<path d="M{x0:.2f},{y - rim:.2f} L{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f} L{x1:.2f},{y - rim:.2f}" fill="none" stroke="{C.CARD_D}" stroke-width="1.1" stroke-linejoin="round"/>'
            f'<path d="M{x0 + 0.5:.2f},{y - 0.4:.2f} L{x1 - 0.5:.2f},{y - 0.4:.2f}" stroke="{C.CARD}" stroke-width="0.8"/>')


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def string_coils(Fr, it, z0, z1, turns, col="#8a6d4b"):
    """the wound string: one layer of coils round the spindle from z0 to z1 (front halves only, seen through the frame)"""
    r = I["r"] + 0.7
    o = []
    P = Fr.P
    for k in range(turns):
        z = z0 + (z1 - z0) * (k + 0.5) / turns
        pts = []
        for i in range(25):
            a = math.pi + math.pi * i / 24
            q = it.pt((r * math.cos(a + 0.35), r * math.sin(a + 0.35), z + 0.4 * math.sin(a)))
            pts.append(Fr.w(q))
        o.append(f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="{max(0.35, Fr.s * 1.1):.2f}" stroke-linecap="round"/>')
    return "".join(o)


def wind_arrow(Fr, it, z, col=C.INK):
    """the winding way (the arrow on the spindle's flat: anticlockwise seen from above) as a curved arrow round the spindle"""
    cx, cy = Fr.w(it.pt((0, 0, z)))
    rx = (I["r"] + 9.0) * Fr.s
    return C.arc_arrow(cx, cy, rx, rx * 0.34, 180, 330, w=0.9, hs=2.6, colour=col)


def device(which, box, view=VIEW, lift=0.0, region=None, extra=(), pad=0.04, dx=0.0, tilt=None):
    items = C.top_on_spindle(which, lift=lift, dx=dx)
    items += list(extra)
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=pad)
    return C.Frame(P, reg, box), items


def timer(x, y, s=1.0, txt="0.0"):
    """a kitchen / phone timer showing 0.0 (no reading that favours a top)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><rect x="-6" y="-4.6" width="12" height="9.2" rx="1.6" fill="#3b3f46" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<rect x="-5" y="-3.6" width="10" height="5" rx="0.6" fill="#e8f1f8"/>' + C.text(0, 0.6, txt, size=LAB, weight=800)
            + f'<circle cx="0" cy="3" r="0.9" fill="{C.CORAL}"/></g>')


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


def empty_table(x, y, cols, rows, cw, rh, head_w):
    o = []
    for r in range(rows + 1):
        o.append(f'<path d="M{x:.2f},{y + r * rh:.2f} L{x + head_w + cols * cw:.2f},{y + r * rh:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    for c in range(cols + 2):
        xx = x if c == 0 else x + head_w + (c - 1) * cw
        o.append(f'<path d="M{xx:.2f},{y:.2f} L{xx:.2f},{y + rows * rh:.2f}" stroke="{C.INK}" stroke-width="0.35"/>')
    return "".join(o)


def loop_icon(x, y, r=4.0):
    """a loop arrow (do it again)"""
    return C.arc_arrow(x, y, r, r, 120, 420, w=0.7, hs=1.9)


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 36.0
    body = ""
    # top A and top B: from the side and from above, the same scale for both (64 mm across)
    s = 0.27
    x = 0.5
    for which, col in (("A", C.SKY), ("B", C.CORAL)):
        k = which.lower()
        side = C.Proj([C.Item(f"top_{k}", mesh=f"top_{k}_flat", colour=col)], (8, 0))
        above = C.Proj([C.Item(f"top_{k}", mesh=f"top_{k}_flat", colour=col)], (90, 0))
        rs, ra = C.auto_region(side, pad=0.02), C.auto_region(above, pad=0.02)
        ws, hs = (rs[2] - rs[0]) * s, (rs[3] - rs[1]) * s
        wa, ha = (ra[2] - ra[0]) * s, (ra[3] - ra[1]) * s
        Fs = C.Frame(side, rs, (x, 24.5 - hs, ws, hs))
        Fa = C.Frame(above, ra, (x + ws + 1.5, 1.0, wa, ha))
        body += Fs.draw(lw=0.3) + Fa.draw(lw=0.3)
        body += label(x + ws / 2, 24.5 - hs - 2.0, "side", size=LAB, weight=500)
        t, w = tag(x + (ws + 1.5 + wa) / 2, H - 1.9, f"×1 top {which}", col, anchor="middle")
        body += t
        x += ws + 1.5 + wa + 3.0
    # spindle: lying along the tray, the flat facing up; its marks named at their CAD heights
    sp = C.Item("spindle", mesh="spindle", rot=[("z", 180), ("y", 90)])      # tip to the left, the flat (+x) up
    P = C.Proj([sp], (90, 0))
    reg = C.auto_region(P, pad=0.01)
    sx0, sw = x + 1.0, 52.0
    Fr = C.Frame(P, reg, (sx0, 15.0, sw, 6.0))
    body += Fr.draw(lw=0.3)
    yb = Fr.w(sp.pt((0, 0, 0)))[1]
    marks = [("tip", 0.0, "below"), ("groove", 8.0, "above"), ("T", 11.0, "below"), ("winding line", 38.0, "above"),
             ("arrow", 48.5, "below"), ("M", 54.5, "above")]
    tip_end = 0.0
    for nm, z, where in marks:
        px, py = Fr.w(sp.pt((I["flat_r"], 0, z)))
        if nm == "arrow":
            body += C.arrow(px - 1.6, py, px + 1.6, py, w=0.35, hs=1.0, halo=False)
        if nm in ("groove", "winding line"):
            a, b = Fr.w(sp.pt((-I["r"], 0, z - (0.6 if nm == "groove" else 0)))), Fr.w(sp.pt((I["r"], 0, z - (0.6 if nm == "groove" else 0))))
            body += f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.INK}" stroke-width="0.45"/>'
        ly = 9.0 if where == "above" else 29.2
        tx = px if nm != "tip" else px + 1.5
        if nm == "winding line":
            tx = px - 4.0
        if nm == "M":
            tx = px + 2.5
        if nm == "tip":
            tip_end = tx + lab_w(tr(nm))
        if nm == "T" and tx - lab_w(tr(nm)) / 2 < tip_end + 0.8:   # a long translated 'tip' would run into the T mark
            tx = tip_end + 0.8 + lab_w(tr(nm)) / 2
        body += leader(tx, ly + (1.2 if where == "above" else -3.6), px, py + (-1.6 if where == "above" else 1.6))
        body += label(tx, ly, nm, anchor="middle" if nm != "tip" else "start", size=LAB, weight=500, halo=False)
    t, w = tag(sx0 + sw / 2, H - 1.9, "×2 spindle", C.SUN, anchor="middle")
    body += t
    # starter, flat, from above
    st = C.Proj([C.Item("starter", mesh="starter_flat")], (90, 0))
    rs = C.auto_region(st, pad=0.02)
    x2 = sx0 + sw + 3.0
    Fs = C.Frame(st, rs, (x2, 6.0, W - x2 - 0.5, 20.0))
    body += Fs.draw(lw=0.3)
    t, w = tag(W - 0.5, H - 1.9, "×1 starter", C.LEAF, anchor="end")
    body += t
    save("bom.svg", W, H, body, "What you need: the printed parts, each drawn alone. Top A and top B, each from the side and "
         "from above, the same size: top A is thick in the middle, top B is thick at the edge, a letter on the top face. "
         "Two spindles: the round tip, the groove, the tape mark T, the winding line, the arrow and the letter M on the "
         "flat side. One starter with its two prongs.", page=2, kind="bom",
         parts_in_state=["top_a", "top_b", "spindle", "starter"], parts_drawn=["top_a", "top_b", "spindle", "starter"],
         new_parts=[{"id": "top_a", "qty": 1}, {"id": "top_b", "qty": 1}, {"id": "spindle", "qty": 2}, {"id": "starter", "qty": 1}],
         arrows=[], shows_answer=False)


# ================================================================ sections (step 1, guess cards, science)
def section(which, box, view=(0, 0), dots=False, col=None):
    """the top cut in half, seen square from the side: the back half pale, the cut face in the top's colour (its outline
    is the CAD profile: where the top is thick and where it is thin)"""
    k = which.lower()
    c = col or (C.SKY if which == "A" else C.CORAL)
    face = C.Item(f"top_{k}", mesh=f"top_{k}_cut", colour=c, cut="face", layer=1)
    P = C.Proj([face], view)
    reg = C.auto_region(P, pad=0.03)
    Fr = C.Frame(P, reg, box)
    o = Fr.draw(lw=0.3)
    if dots:
        # dots for weight where the top is thick: top A's hub (r < 15.6), top B's edge ring (24 < r < 32)
        rr = [-11, -5, 5, 11] if which == "A" else [-29.5, -26.5, 26.5, 29.5]
        zz = [3.0, 7.0, 10.0] if which == "A" else [1.6, 4.0]
        for r in rr:
            for z in zz:
                x, y = Fr.w((r, 0.0, z))
                o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(0.45, Fr.s * 1.2):.2f}" fill="{C.INK}"/>'
    return o, Fr


def guess_cards():
    """the three picture choices of page 6 (contract choice_sets): top A from the side; top B from the side; both with '='.
    Different in shape (the sections differ; the third holds both). No spiral, no motion lines, no timer."""
    W, H = 52.0, 30.0
    for name, kind, alt in (("guess-a.svg", "A", "Guess card: top A from the side, cut in half: thick in the middle, thin at the edge."),
                            ("guess-b.svg", "B", "Guess card: top B from the side, cut in half: thin in the middle, thick at the edge."),
                            ("guess-same.svg", "=", "Guess card: top A and top B side by side from the side, with an equals sign between them: the same.")):
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        if kind in "AB":
            o, Fr = section(kind, (5.0, 5.0, W - 10.0, 15.0))
            body += o + C.text(W / 2, H - 3.0, tr(f"top {kind}"), size=LAB + 0.6, weight=800)
        else:
            oa, _ = section("A", (2.5, 7.0, 21.0, 10.0))
            ob, _ = section("B", (W - 23.5, 7.0, 21.0, 10.0))
            body += oa + ob + C.text(W / 2, 15.8, "=", size=8.0, weight=800, colour=C.PLUM)
            body += C.text(13.0, H - 3.0, tr("top A"), size=LAB, weight=800) + C.text(W - 13.0, H - 3.0, tr("top B"), size=LAB, weight=800)
        save(name, W, H, body, alt, page=6, kind="guess", parts_in_state=["top_a", "top_b"] if kind == "=" else [f"top_{kind.lower()}"],
             parts_drawn=["top_a", "top_b"] if kind == "=" else [f"top_{kind.lower()}"], arrows=[], shows_answer=False,
             hides="no top spins, no spiral, no timer: only where each top is thick (the variable)")


# ================================================================ page 7: parts strip + build steps 1-4 (42 x 36 mm)
BW, BH = 42.0, 48.0


def parts7():
    W, H = 182.0, 16.0
    body = ""
    x = 1.0
    for nm, q, col, mesh, view in (("top A", 1, C.SKY, "top_a_flat", (25, 0)), ("top B", 1, C.CORAL, "top_b_flat", (25, 0)),
                                   ("spindle", 2, C.SUN, "spindle", (10, -60))):
        P = C.Proj([C.Item(mesh.split("_flat")[0], mesh=mesh, colour=col)], view)
        reg = C.auto_region(P, pad=0.03)
        hh = 9.0
        ww = hh * (reg[2] - reg[0]) / (reg[3] - reg[1])
        if mesh == "spindle":
            ww = 2.4
        Fr = C.Frame(P, reg, (x, 1.5, ww, hh))
        body += Fr.draw(lw=0.3)
        t, w = tag(x + ww + 1.5, 10.0, f"×{q} {nm}", col)
        body += t
        x += ww + w + 5.0
    # the box lid (not printed): a flat open box, drawn plain
    body += (f'<path d="M{x:.2f},6 L{x + 22:.2f},6 L{x + 26:.2f},2 L{x + 4:.2f},2 Z" fill="{C.CARD_D}" stroke="{C.INK}" stroke-width="0.35"/>'
             f'<path d="M{x:.2f},6 L{x + 22:.2f},6 L{x + 22:.2f},13 L{x:.2f},13 Z" fill="{C.CARD}" stroke="{C.INK}" stroke-width="0.35"/>'
             f'<path d="M{x + 22:.2f},6 L{x + 26:.2f},2 L{x + 26:.2f},9 L{x + 22:.2f},13 Z" fill="{C.CARD_D}" stroke="{C.INK}" stroke-width="0.35"/>')
    t, w = tag(x + 28.0, 10.0, "×1 box lid", C.CARD_D)
    if x + 28.0 + w > W - 0.3:   # a long translated label: under the lid, right-aligned to the figure edge
        t, w = tag(W - 0.3, 10.0, "×1 box lid", C.CARD_D, anchor="end")
    body += t
    save("parts-7.svg", W, H, body, "Parts for Build it: 1 top A, 1 top B, 2 spindles and 1 cardboard box lid.", page=7, kind="bom",
         parts_in_state=["top_a", "top_b", "spindle"], parts_drawn=["top_a", "top_b", "spindle"],
         new_parts=[{"id": "top_a", "qty": 1}, {"id": "top_b", "qty": 1}, {"id": "spindle", "qty": 2}], arrows=[], shows_answer=False)


def step1():
    body = ""
    tg, _ = tag(0.4, 4.4, "×1 top A", C.SKY)
    tg2, _ = tag(0.4, 10.2, "×1 top B", C.CORAL)
    oa, Fa = section("A", (1.0, 28.0, 19.0, 10.0))
    ob, Fb = section("B", (22.0, 28.0, 19.0, 10.0))
    body += oa + ob + table_line(0.5, BW - 0.5, 38.4)
    body += qmark(10.5, 20.6, size=7.0) + qmark(31.5, 20.6, size=7.0)
    body += label(10.5, 44.0, "top A", weight=600, halo=False) + label(31.5, 44.0, "top B", weight=600, halo=False)
    # look arrows from each '?' down to the cut face of each top
    ta = Fa.w((-6.0, 0.0, 9.0))
    tb = Fb.w((-28.0, 0.0, 5.0))
    body += C.arrow(10.5, 22.0, ta[0], ta[1] - 0.6, w=0.5, hs=1.5) + C.arrow(31.5, 22.0, tb[0], tb[1] - 0.6, w=0.5, hs=1.5)
    body += tg + tg2
    save("step-1.svg", BW, BH, body, "Step 1: top A and top B side by side, seen from the side and cut in half, the same width. "
         "Top A is thick in the middle, top B is thick at the edge. A question mark over each, with an arrow down to the cut side.",
         page=7, kind="build", step="1", parts_in_state=["top_a", "top_b"], parts_drawn=["top_a", "top_b"],
         new_parts=[{"id": "top_a", "qty": 1}, {"id": "top_b", "qty": 1}],
         arrows=[{"target": "top_a.thick_middle_hub", "tip_gap_mm": gap(Fa, (ta[0], ta[1] - 0.6), (-6.0, 0.0, 9.0))},
                 {"target": "top_b.thick_edge_ring", "tip_gap_mm": gap(Fb, (tb[0], tb[1] - 0.6), (-28.0, 0.0, 5.0))}],
         shows_answer=False, hides="nothing spins")


def flat_zoom(cx, cy, r, which, uid):
    """zoom: the bore seen from above with the spindle's D lined up, flat to flat (both flats towards +x)"""
    k = which.lower()
    it = [C.Item(f"top_{k}", mesh=f"top_{k}_flat", colour=C.SKY if which == "A" else C.CORAL), C.Item("spindle", mesh="spindle", dz=-60.0 + 30, layer=2)]
    P = C.Proj(it, (90, 0))
    Fr = C.Frame(P, (-6.5, -6.5, 6.5, 6.5), (cx - r, cy - r, 2 * r, 2 * r))
    inner = Fr.draw(lw=0.3)
    fx, fy = Fr.w((I["flat_r"], 0, 30))
    inner += C.arrow(fx + 3.4, fy, fx + 0.6, fy, w=0.45, hs=1.2)
    return C.zoom(cx, cy, r, inner, uid=uid)


def push_step(which, n, alt):
    col = C.SKY if which == "A" else C.CORAL
    lift = 26.0
    tg, x = strip(0.4, 4.4, [("spindle", 1, C.SUN)])
    Fr, items = device(which, (0.5, 7.0, 27.0, BH - 7.5), lift=lift, view=(22, -25))
    body = C.table_line if False else ""
    body += Fr.draw()
    # arrow down along the spindle, beside it, ending at the top's bore height
    bore = (0, 0, I["ztop_a"] if which == "A" else I["ztop_b"])
    bx, by = Fr.w(bore)
    sx, sy = Fr.w((0, 0, lift + I["L"] - 6))
    ax = bx - 4.2
    tip = (ax, by - 0.4)
    body += C.arrow(ax, sy, *tip, w=0.7, hs=2.0)
    body += leader(ax, by - 0.4, bx - 1.0, by)
    # the letter side up (D r1/r2, fix-r6-DY-2-r2): a letter badge where the CAD cuts the letter in the top face
    top_it = [i for i in items if i.name.startswith("top_")][0]
    fx_, fy_ = list(C.FEAT[(top_it.name, f"letter_{which}")]["xyz"])[:2]
    lx_, ly_ = Fr.w(top_it.pt((fx_ + 9.0, fy_ - 2.0, I["ztop_a"] if which == "A" else I["ztop_b"])))
    body += C.badge(lx_, ly_, which, r=2.5, fill="#ffffff")
    body += flat_zoom(35.0, 15.5, 6.6, which, f"z{n}")
    body += label(35.0, 26.0, "flat", weight=500, halo=False) + label(35.0, 30.4, "to flat", weight=500, halo=False)
    body += tg
    save(f"step-{n}.svg", BW, BH, body, alt, page=7, kind="build", step=str(n), parts_in_state=[f"top_{which.lower()}", "spindle"],
         parts_drawn=[f"top_{which.lower()}", "spindle"], new_parts=[{"id": "spindle", "qty": 1}],
         arrows=[{"target": f"top_{which.lower()}.bore", "tip_gap_mm": gap(Fr, (bx - 1.0, by), bore)}], shows_answer=False)


def step4():
    Fr, items = device("A", (0.5, 8.0, 21.0, BH - 12.0), view=(2, -25), pad=0.03)
    body = table_line(0.5, 22.0, Fr.w((0, 0, 0))[1] + 0.3) + Fr.draw()
    tipx, tipy = Fr.w((0, 0, 0))
    # zoom circle on the tip: the same render, 4 x bigger; dimension 8 mm from the top's underside to the tip
    zc, zr = (31.0, 22.0), 10.5
    P2 = C.Proj(items, (2, -25))
    Fz = C.Frame(P2, (-7.0, -2.5, 7.0, 11.5), (zc[0] - zr, zc[1] - zr, 2 * zr, 2 * zr))
    zx, zy = Fz.w((0, 0, 0))
    ux, uy = Fz.w((0, 0, I["tip_out"]))
    inner = Fz.draw() + table_line(zc[0] - zr, zc[0] + zr, zy + 0.3)
    dx = zx + 4.8
    inner += (f'<path d="M{zx + 1.0:.2f},{zy:.2f} L{dx + 1.0:.2f},{zy:.2f}" stroke="{C.MIST}" stroke-width="0.3"/>')
    inner += C.arrow(dx, (zy + uy) / 2, dx, uy + 0.2, w=0.4, hs=1.2, halo=False) + C.arrow(dx, (zy + uy) / 2, dx, zy - 0.2, w=0.4, hs=1.2, halo=False)
    body += C.zoom(zc[0], zc[1], zr, inner, src=(tipx + 0.8, tipy - 1.0), uid="z4")
    body += label(zc[0] + 1.0, zc[1] + zr + 4.4, "8 mm", anchor="middle")
    tip = (zx - 0.8, zy - 0.9)
    body += C.arrow(zx - 7.0, zy - 6.0, *tip, w=0.5, hs=1.5)
    save("step-4.svg", BW, BH, body, "Step 4: top A on its spindle, seen from the side; a zoom circle on the round tip, with a "
         "dimension line: the tip sticks out 8 mm under the top; an arrow points at the tip. Top B is checked the same way (not shown).",
         page=7, kind="build", step="4", parts_in_state=["top_a", "spindle"], parts_drawn=["top_a", "spindle"],
         no_new_parts_reason="a check: nothing new is fitted", new_parts=[],
         arrows=[{"target": "spindle.tip", "tip_gap_mm": round(math.hypot(tip[0] - zx, tip[1] - zy) / 4.0, 2)}],
         shows_answer=False)


# ================================================================ page 8: flick race (56 x 34; icons 42 x 12)
TW, TH = 56.0, 34.0


def lid_scene(which="A", box=(4.0, 3.0, 48.0, 28.0), view=(14, -25), tilt=False):
    items = C.top_on_spindle(which)
    if tilt:
        items = [C.Item(i.name, mesh=i.mesh, rot=[("y", 16)], dx=0, dz=i.dz + 0, layer=i.layer) for i in items]
    P = C.Proj(items, view)
    reg = C.auto_region(P, pad=0.06)
    x0, y0, x1, y1 = reg
    reg = (x0 - 40, y0 - 4, x1 + 40, y1 + 4)
    Fr = C.Frame(P, reg, box)
    return Fr, items


def step5():
    Fr, items = lid_scene("A")
    tx, ty = Fr.w((0, 0, 0))
    body = lid2d(2.0, TW - 2.0, ty + 0.4) + Fr.draw()
    hx, hy = Fr.w((0, 0, I["L"] - 2.0))
    body += C.hand(hx + 0.6, hy + 0.2, s=0.62, ang=-20)
    body += C.arc_arrow(hx, hy + 2.5, 6.0, 1.8, 200, 340, w=0.6, hs=1.8)
    body += label(TW / 2, TH - 0.8, "middle of the lid", weight=500, halo=False)
    save("step-5.svg", TW, TH, body, "Step 5: top A stands on its tip in the middle of the box lid; finger and thumb hold the top "
         "end of the spindle, and a curved arrow shows the twist. No motion lines.", page=8, kind="try", step="5",
         parts_in_state=["top_a", "spindle"], parts_drawn=["top_a", "spindle"], arrows=[{"target": "spindle.handle_end", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="no spin time, no motion lines")


def step6():
    Fr, items = lid_scene("A", tilt=True, box=(16.0, 4.0, 38.0, 26.0))
    # the edge that touches the lid: the lowest point of the tilted top's edge
    import numpy as np
    it = items[1]
    pts = [it.pt((32 * math.cos(a), 32 * math.sin(a), I["tip_out"])) for a in np.linspace(0, 2 * math.pi, 73)]
    low = min(pts, key=lambda q: q[2])
    ex, ey = Fr.w(low)
    tx, ty = Fr.w(items[0].pt((0, 0, 0)))
    floor_y = max(ey, ty) + 0.3
    body = lid2d(14.0, TW - 1.0, floor_y) + Fr.draw()
    body += timer(7.0, 12.0, 1.0)
    tip = (ex + 0.6, ey - 1.4)
    body += C.arrow(ex + 7.0, ey - 9.0, *tip, w=0.6, hs=1.8)
    body += label(TW / 2 + 6, TH - 0.8, "edge touches the lid", weight=500, halo=False)
    save("step-6.svg", TW, TH, body, "Step 6: a timer showing 0.0, and top A leaning over until its edge touches the floor of the "
         "lid; an arrow points at the edge where it touches.", page=8, kind="try", step="6", parts_in_state=["top_a", "spindle"],
         parts_drawn=["top_a", "spindle"], arrows=[{"target": "top_a.edge", "tip_gap_mm": round(math.hypot(1.4, 0.6), 2)}],
         shows_answer=False, hides="the timer shows 0.0 only")


def step7():
    body = empty_table(4.0, 4.0, 2, 3, 13.0, 7.0, 18.0)
    body += C.text(13.0, 8.8, tr("flick"), size=LAB, weight=700) + C.text(28.5, 8.8, "1st", size=LAB, weight=700) + C.text(41.5, 8.8, "2nd", size=LAB, weight=700)
    body += C.text(13.0, 15.8, tr("top A"), size=LAB, weight=700) + C.text(13.0, 22.8, tr("top B"), size=LAB, weight=700)
    tip = (29.0, 30.0)
    body += pencil(tip[0], tip[1], 1.0, ang=-25)
    save("step-7.svg", TW, TH, body, "Step 7: a pencil over the flick table; every cell is still empty.", page=8, kind="try", step="7",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="the table is empty")


def icon_step(name, n, mark, alt):
    W, H = 42.0, 12.0
    body = loop_icon(7.0, 6.2, 4.0)
    if mark == "B":
        P = C.Proj(C.top_on_spindle("B"), VIEW)
        Fr = C.Frame(P, C.auto_region(P, pad=0.04), (15.0, 0.5, 12.0, 11.0))
        t = tr("top B")
        if lab_w(t) <= W - 29.0 - 0.3 or " " not in t.strip():
            body += Fr.draw(lw=0.25) + label(29.0, 7.6, "top B", anchor="start", halo=False)
        else:   # a translated label longer than the 13 mm free: wrap at the last space (two lines, centred on 7.6)
            a, b = t.strip().rsplit(" ", 1)
            lx = max(27.3, min(29.0, W - 0.3 - max(lab_w(a), lab_w(b))))   # may start left of 29, never on the frame (ends 27)
            body += Fr.draw(lw=0.25) + "".join(C.text(lx, y, q, size=LAB, anchor="start", weight=700)
                                               for q, y in ((a, 7.6 - LAB * 0.55), (b, 7.6 + LAB * 0.55)))
    else:
        body += C.text(18.0, 8.0, "×2", size=6.0, weight=800, colour=C.PLUM)
    save(name, W, H, body, alt, page=8, kind="try", step=str(n), parts_in_state=["top_b", "spindle"] if mark == "B" else [],
         parts_drawn=["top_b", "spindle"] if mark == "B" else [], arrows=[], shows_answer=False,
         hides="no spin, no timer reading: a loop arrow only")


# ================================================================ page 9: string starter (42 x 16)
SW_, SH_ = 42.0, 16.0


def string_frame(which="A", starter=False, lift_starter=0.0, region=None, box=(0.5, 0.5, 41.0, 15.0), view=(10, -25)):
    items = C.top_on_spindle(which)
    if starter:
        items.append(C.Item("starter", dz=lift_starter, layer=3))
    P = C.Proj(items, view)
    reg = region or C.auto_region(P, pad=0.04)
    return C.Frame(P, reg, box), items


def s_region(P_items, z0, z1, x0=-34, x1=34, view=(10, -25)):
    P = C.Proj(P_items, view)
    pts = [P.p((x, 0, z)) for x in (x0, x1) for z in (z0, z1)]
    xs, ys = [a for a, b in pts], [b for a, b in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def step10():
    items = C.top_on_spindle("A")
    reg = s_region(items, -1, 44)
    Fr = C.Frame(C.Proj(items, (10, -25)), reg, (0.5, 0.5, 41.0, 15.0))
    body = Fr.draw()
    z = I["ztop_a"] + 1.2
    px, py = Fr.w((I["r"] + 0.6, 0, z))
    body += f'<path d="M{px:.2f},{py:.2f} C{px + 6:.2f},{py + 1:.2f} {px + 10:.2f},{py - 3:.2f} {px + 16:.2f},{py - 1:.2f}" fill="none" stroke="#8a6d4b" stroke-width="0.7"/>'
    body += C.hand(px + 2.0, py - 0.4, s=0.56, ang=10, press=True)
    tip = (px - 0.2, py - 2.4)
    body += C.arrow(px - 6.0, py - 6.5, *tip, w=0.5, hs=1.4)
    save("step-10.svg", SW_, SH_, body, "Step 10: a thumb holds the string's end against top A's spindle, just above the top.", page=9,
         kind="try", step="10", hides="the top is not spinning: no motion lines, no timer reading", parts_in_state=["top_a", "spindle"], parts_drawn=["top_a", "spindle"],
         arrows=[{"target": "spindle (just above top A)", "tip_gap_mm": 2.4}], shows_answer=False)


def step11():
    items = C.top_on_spindle("A")
    reg = s_region(items, -1, 50)
    Fr = C.Frame(C.Proj(items, (10, -25)), reg, (0.5, 0.5, 24.0, 15.0))
    body = Fr.draw()
    it = items[2]
    body += string_coils(Fr, it, I["ztop_a"] + 0.6, I["wind_z"] - 0.3, 9)
    wx, wy = Fr.w((I["r"], 0, I["wind_z"]))
    body += wind_arrow(Fr, it, (I["ztop_a"] + I["wind_z"]) / 2)
    ex, ey = Fr.w((I["r"] + 0.7, 0, I["ztop_a"] + 2))
    body += f'<path d="M{ex:.2f},{ey:.2f} C{ex + 5:.2f},{ey + 1:.2f} {ex + 8:.2f},{ey + 2.5:.2f} {ex + 14:.2f},{ey + 2.5:.2f}" fill="none" stroke="#8a6d4b" stroke-width="0.7"/>'
    body += C.hand(ex + 15.5, ey + 2.5, s=0.5, ang=0)   # the hand that winds, holding the free end (D r1/r2)
    lx = wx + 4.5
    body += leader(lx - 0.4, wy, wx + 0.3, wy) + label(lx, wy + 1.3, "winding line", anchor="start", weight=500, halo=False)
    save("step-11.svg", SW_, SH_, body, "Step 11: the string wound round top A's spindle in one layer, the way the big curved arrow "
         "shows, up to the winding line; a hand holds the free end and winds.", page=9, kind="try", step="11", hides="the top is not spinning: no motion lines, no timer reading",
         parts_in_state=["top_a", "spindle"], parts_drawn=["top_a", "spindle"], arrows=[{"target": "spindle.winding_line", "tip_gap_mm": 0.4}],
         shows_answer=False)


def starter_frame(lift=0.0, slide=0.0, box=(0.5, 0.5, 41.0, 15.0)):
    items = C.top_on_spindle("A") + [C.Item("starter", dz=lift, dx=slide, layer=3)]
    reg = s_region(items, -1, 50, x0=-70, x1=40)
    return C.Frame(C.Proj(items, (10, -25)), reg, box), items


def step12():
    Fr, items = starter_frame(slide=-14.0)
    body = Fr.draw()
    body += string_coils(Fr, items[2], I["ztop_a"] + 0.6, I["wind_z"] - 0.3, 9)
    fz = I["fork_z"] + I["st_t"] / 2
    a = Fr.w((-14.0 - 22, 0, fz + 9))
    b = Fr.w((-6.0, 0, fz + 9))
    body += C.arrow(a[0], a[1], b[0], b[1], w=0.6, hs=1.7)
    save("step-12.svg", SW_, SH_, body, "Step 12: the starter, handle flat, slides in so its two prongs go round the spindle just "
         "above the winding line, over the wound string; an arrow shows the slide.", page=9, kind="try", step="12", hides="the top is not spinning: no motion lines, no timer reading",
         parts_in_state=["top_a", "spindle", "starter"], parts_drawn=["top_a", "spindle", "starter"],
         arrows=[{"target": "starter.fork_slot", "tip_gap_mm": 1.5}], shows_answer=False)


def step13():
    Fr, items = starter_frame()
    tx, ty = Fr.w((0, 0, 0))
    body = lid2d(1.0, SW_ - 1.0, ty + 0.3, rim=2.4) + Fr.draw()
    body += string_coils(Fr, items[2], I["ztop_a"] + 0.6, I["wind_z"] - 0.3, 9)
    tip = (tx + 1.0, ty - 1.0)
    body += C.arrow(tx + 7.0, ty - 5.0, *tip, w=0.5, hs=1.4)
    save("step-13.svg", SW_, SH_, body, "Step 13: the round tip stands on the floor in the middle of the box lid; the spindle is "
         "upright in the starter's prongs.", page=9, kind="try", step="13", hides="the top is not spinning: no motion lines, no timer reading", parts_in_state=["top_a", "spindle", "starter"],
         parts_drawn=["top_a", "spindle", "starter"], arrows=[{"target": "spindle.tip", "tip_gap_mm": round(math.hypot(1.0, 1.0), 2)}], shows_answer=False)


def loop_and_fingers(x, y):
    """the fixed loop at the string's end with two fingers through it (cut at the hand)"""
    s_ = 0.6
    hx = x + 4.6                      # the hand to the right; its flat fingers point left, into the loop
    back = f'<path d="M{x:.2f},{y - 2.6:.2f} A1.5,2.6 0 0 0 {x:.2f},{y + 2.6:.2f}" fill="none" stroke="#8a6d4b" stroke-width="0.8"/>'
    front = f'<path d="M{x:.2f},{y - 2.6:.2f} A1.5,2.6 0 0 1 {x:.2f},{y + 2.6:.2f}" fill="none" stroke="#8a6d4b" stroke-width="0.8"/>'
    return back + C.hand(hx, y, s=s_, ang=0, press=True) + front


def step14():
    Fr, items = starter_frame()
    tx, ty = Fr.w((0, 0, 0))
    body = lid2d(1.0, 30.0, ty + 0.3, rim=2.4) + Fr.draw()
    body += string_coils(Fr, items[2], I["ztop_a"] + 0.6, I["wind_z"] - 0.3, 9)
    ex, ey = Fr.w((I["r"] + 0.7, 0, I["ztop_a"] + 2))
    lx, ly = 33.0, ey - 1.0
    lx = 30.0
    body += f'<path d="M{ex:.2f},{ey:.2f} L{lx - 1.5:.2f},{ly:.2f}" fill="none" stroke="#8a6d4b" stroke-width="0.7"/>'
    body += loop_and_fingers(lx, ly)
    save("step-14.svg", SW_, SH_, body, "Step 14: two fingers through the open fixed loop at the string's end; the loop goes round them and does not tighten.",
         page=9, kind="try", step="14", hides="the top is not spinning: no motion lines, no timer reading", parts_in_state=["top_a", "spindle", "starter"], parts_drawn=["top_a", "spindle", "starter"],
         arrows=[], shows_answer=False)


def face_icon(x, y, r=2.2):
    """a small face above the table edge (no character): a plain circle with two dots and a smile"""
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#f3e2cf" stroke="{C.INK}" stroke-width="0.35"/>'
            f'<circle cx="{x - 0.7:.2f}" cy="{y - 0.3:.2f}" r="0.25" fill="{C.INK}"/><circle cx="{x + 0.7:.2f}" cy="{y - 0.3:.2f}" r="0.25" fill="{C.INK}"/>'
            f'<path d="M{x - 0.8:.2f},{y + 0.6:.2f} q0.8,0.6 1.6,0" fill="none" stroke="{C.INK}" stroke-width="0.25"/>')


def step15():
    Fr, items = starter_frame(box=(0.5, 2.5, 30.0, 13.0))
    tx, ty = Fr.w((0, 0, 0))
    body = lid2d(1.0, 30.0, ty + 0.3, rim=2.4) + Fr.draw()
    body += string_coils(Fr, items[2], I["ztop_a"] + 0.6, I["wind_z"] - 0.3, 5)
    ex, ey = Fr.w((I["r"] + 0.7, 0, I["ztop_a"] + 2))
    body += f'<path d="M{ex:.2f},{ey:.2f} L{ex + 6:.2f},{ey:.2f}" stroke="#8a6d4b" stroke-width="0.7"/>'
    body += C.hand(ex + 9.0, ey, s=0.55, ang=0)   # the hand that pulls (D r1/r2: no floating face)
    body += C.arrow(ex + 14.5, ey, SW_ - 1.0, ey, w=0.8, hs=2.2)
    body += table_line(0.5, SW_ - 0.5, ty + 0.6)
    save("step-15.svg", SW_, SH_, body, "Step 15: a hand pulls the string sideways, flat along the table; the arrow points the same way.", page=9, kind="try", step="15", parts_in_state=["top_a", "spindle", "starter"],
         parts_drawn=["top_a", "spindle", "starter"], arrows=[], shows_answer=False, hides="no spin shown")


def step16():
    Fr, items = starter_frame(lift=10.0)
    tx, ty = Fr.w((0, 0, 0))
    body = lid2d(1.0, SW_ - 1.0, ty + 0.3, rim=2.4) + Fr.draw()
    hx, hy = Fr.w((22.0, 0, I["fork_z"] + 10 + I["st_t"]))
    body += C.arrow(hx, hy + 5.0, hx, max(0.6, hy - 3.0), w=0.7, hs=1.9)
    save("step-16.svg", SW_, SH_, body, "Step 16: the starter lifted straight up off the spindle; an arrow points up. The top stands "
         "on its tip in the lid; no motion lines.", page=9, kind="try", step="16", parts_in_state=["top_a", "spindle", "starter"],
         parts_drawn=["top_a", "spindle", "starter"], arrows=[{"target": "starter.handle_window", "tip_gap_mm": 1.0}],
         shows_answer=False, hides="no spin shown")


def step17():
    """the race card, empty, and a pencil (D r1/r2: as page 8 step 7)"""
    body = empty_table(1.0, 1.0, 2, 2, 6.5, 6.8, 9.0)
    body += C.text(5.5, 6.4, "A", size=LAB, weight=800) + C.text(5.5, 13.2, "B", size=LAB, weight=800)
    body += pencil(26.0, 10.0, 0.9, ang=-25)
    save("step-17.svg", SW_, SH_, body, "Step 17: a pencil over the race card; every cell is still empty.", page=9, kind="try",
         step="17", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="the card is empty")


# ================================================================ page 10: tick rows + windmills
def tickbox(x, y, s=5.0):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{s}" height="{s}" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.5"/>'


def side_small(which, box):
    """the same section drawing as the guess cards (page 6), small"""
    return section(which, box)[0]


def tick_rows():
    W = 182.0
    body = ""
    y = 1.0
    # row 1: my guess (the three cards, same drawings as page 6, small)
    body += label(0.5, y + 5.2, "My guess:", anchor="start", halo=False)
    x = lab_w(tr("My guess:")) + 3.0
    for kind in ("A", "B", "="):
        if kind in "AB":
            body += side_small(kind, (x, y, 18.0, 6.0)) + C.text(x + 9.0, y + 11.0, tr(f"top {kind}"), size=LAB, weight=700)
        else:
            body += side_small("A", (x, y + 1, 8.0, 4.0)) + C.text(x + 10.0, y + 5.4, "=", size=5.0, weight=800, colour=C.PLUM) + side_small("B", (x + 12.0, y + 1, 8.0, 4.0))
            body += C.text(x + 10.0, y + 11.0, tr("the same"), size=LAB, weight=700)
        body += tickbox(x + 21.0, y + 1.5)
        x += 31.0
    y = 15.0
    races = ("race 1", "race 2", "race 3 (9–12)")
    xs = [0.5]
    ws = [max(lab_w(tr(rc)), 1.0) for rc in races]
    gap = 41.0
    if 0.5 + sum(ws) + 2 * gap + 39.0 > W - 0.3:   # long translated race labels: close up the rows, never clip race 3
        gap = (W - 0.8 - sum(ws) - 39.0) / 2
    for w in ws:
        xs.append(xs[-1] + w + gap)
    for i, rc in enumerate(races):
        x = xs[i]
        body += label(x, y + 6.4, rc, anchor="start", halo=False)
        x += lab_w(tr(rc)) + 2.0
        for which in ("A", "B"):
            body += side_small(which, (x, y + 1.5, 12.0, 4.0)) + tickbox(x + 13.0, y + 1.0)
            body += C.text(x + 6.0, y + 11.2, tr(f"top {which}"), size=LAB, weight=600)
            x += 19.0
    nsx = min(W - lab_w(tr("not sure yet")) - 8.0, xs[-1])
    body += tickbox(nsx, 1.5) + label(nsx + 6.5, 5.6, "not sure yet", anchor="start", halo=False)
    H = 28.0
    save("find-rows.svg", W, H, body, "Tick rows: My guess, with the three guess cards (top A from the side, top B from the side, "
         "the two the same) and a tick box under each; then race 1, race 2 and race 3 (9–12), each with top A and top B from the "
         "side and a tick box; a box for not sure yet. No top is drawn bigger, nearer or spinning.", page=10, kind="guess",
         parts_in_state=["top_a", "top_b"], parts_drawn=["top_a", "top_b"], arrows=[], shows_answer=False,
         hides="both tops the same size, side on; nothing spins")


def windmill(cx, cy, r, pegs):
    """Signor Aldo's paper windmill: four blades on a stick; pegs 'middle' (two pegs near the middle of two opposite
    blades) or 'tips' (at the blade ends). Both drawings are the same windmill."""
    o = [f'<path d="M{cx:.2f},{cy:.2f} L{cx:.2f},{cy + r * 1.2:.2f}" stroke="{C.INK}" stroke-width="0.8"/>',
         f'<path d="M{cx - 3:.2f},{cy + r * 1.2:.2f} L{cx + 3:.2f},{cy + r * 1.2:.2f} L{cx + 2.3:.2f},{cy + r * 1.2 + 3:.2f} L{cx - 2.3:.2f},{cy + r * 1.2 + 3:.2f} Z" fill="#c9774d" stroke="{C.INK}" stroke-width="0.4"/>']
    cols = [C.SKY, C.SUN, C.CORAL, C.LEAF]
    for i in range(4):
        a = math.radians(45 + 90 * i)
        x1, y1 = cx + r * math.cos(a), cy - r * math.sin(a)
        a2 = a + math.radians(28)
        x2, y2 = cx + r * 0.85 * math.cos(a2), cy - r * 0.85 * math.sin(a2)
        o.append(f'<path d="M{cx:.2f},{cy:.2f} L{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} Z" fill="{cols[i]}" stroke="{C.INK}" stroke-width="0.4"/>')
    o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.9" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>')
    for i in (0, 2):
        a = math.radians(45 + 90 * i)
        f = 0.38 if pegs == "middle" else 0.9
        px, py = cx + r * f * math.cos(a + 0.15), cy - r * f * math.sin(a + 0.15)
        o.append(f'<g transform="translate({px:.2f},{py:.2f}) rotate({-math.degrees(a) + 90:.1f})"><rect x="-0.9" y="-2.6" width="1.8" height="5.2" rx="0.4" fill="#d8b27a" stroke="{C.INK}" stroke-width="0.35"/>'
                 f'<path d="M-0.9,-0.2 L0.9,-0.2" stroke="{C.INK}" stroke-width="0.3"/></g>')
    return "".join(o)


def windmills():
    W, H = 182.0, 24.0
    body = ""
    for i, (pegs, lab) in enumerate((("middle", "near the middle"), ("tips", "at the tips"))):
        cx = 14.0 + i * 92.0
        body += windmill(cx, 9.6, 8.0, pegs)
        lx = cx + 12.0
        body += label(lx, 11.0, lab, anchor="start", halo=False) + tickbox(lx, 14.0)
    save("pegs.svg", W, H, body, "Signor Aldo's windmill, drawn twice, the same windmill: once with two clothes pegs clipped near "
         "the middle of two blades, once with the two pegs at the blade tips; a tick box beside each.", page=10, kind="guess",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="no windmill is drawn turning")


# ================================================================ page 13: the science of spin
def why_weight():
    W, H = 58.0, 30.0
    oa, _ = section("A", (1.0, 3.0, 26.0, 13.0), dots=True)
    ob, _ = section("B", (31.0, 3.0, 26.0, 13.0), dots=True)
    body = oa + ob
    body += C.text(14.0, 22.5, tr("top A"), size=LAB, weight=800) + C.text(44.0, 22.5, tr("top B"), size=LAB, weight=800)
    body += C.text(14.0, 28.0, "14 g", size=LAB, weight=600) + C.text(44.0, 28.0, "14 g", size=LAB, weight=600)
    save("why-weight.svg", W, H, body, "Top A and top B from the side, cut in half, the same width. Dots for weight: in top A in "
         "the middle, in top B out at the edge. 14 g under each.", page=13, kind="science", parts_in_state=["top_a", "top_b"],
         parts_drawn=["top_a", "top_b"], arrows=[], shows_answer=True)


def why_bars():
    W, H = 66.0, 30.0
    body = ""
    ratio = 26.9 / 9.5          # oracle.json B_over_A_nominal (2.84): the bars carry no numbers
    full = 40.0
    for i, (which, col) in enumerate((("A", C.SKY), ("B", C.CORAL))):
        y = 0.5 + i * 12.0
        body += C.text(1.0, y + 2.4, tr(f"top {which}"), size=LAB, weight=800, anchor="start")
        body += C.arrow(1.0, y + 6.0, 13.0, y + 6.0, w=0.7, hs=1.8)
        bw = full if which == "B" else full / ratio
        body += f'<rect x="16.0" y="{y + 3.6:.2f}" width="{bw:.2f}" height="4.8" rx="1.2" fill="{col}" stroke="{C.INK}" stroke-width="0.4"/>'
    body += label(33.0, H - 1.2, "the same pull, then the spin time", weight=500, halo=False, size=LAB)
    save("why-bars.svg", W, H, body, "For each top the same string pull (two arrows of the same length), then a spin-time bar: "
         "top A's bar is short, top B's bar is about three times as long. No numbers.", page=13, kind="science",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True)


def main():
    bom()
    guess_cards()
    parts7()
    step1()
    push_step("A", 2, "Step 2: top A, letter side up; a spindle above its middle hole, M end up and round tip down; the arrow "
              "points down along the spindle to the hole. Zoom from above: the flat of the spindle lined up with the flat of the hole.")
    push_step("B", 3, "Step 3: top B, letter side up; the other spindle above its middle hole, round tip down; the arrow points "
              "down to the hole. Zoom from above: flat to flat. Top A, already done, is not shown.")
    step4()
    step5()
    step6()
    step7()
    icon_step("step-8.svg", 8, "B", "Step 8: a loop arrow and top B on its spindle: do it again with top B.")
    icon_step("step-9.svg", 9, "x2", "Step 9: a loop arrow and ×2: do the flicks once more.")
    step10()
    step11()
    step12()
    step13()
    step14()
    step15()
    step16()
    step17()
    tick_rows()
    windmills()
    why_weight()
    why_bars()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
