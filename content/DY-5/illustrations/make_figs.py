#!/usr/bin/env python3
"""DY-5 technical figures (stage 3, s3-r7-DY-5): parts tray + card gauge (page 2), the three picture cards (pages 6, 8,
10: card-dive / card-glide / card-swoop) and the cap icons, the parts strip and steps 1-8 (page 7), steps 9-14 (page 8),
steps 15-18 (page 9), the science contrast (page 13). Writes illustrations/figures.json. Helper code from content/DY-4
(cadfig.py, make_figs.py), never its content.

Every printed part is the CAD solid (experiments/DY-5/cad/dy_5.py) placed in the CAD flight frame by cadfig.pose() (nose
to the left in every figure, rule 9). Arrow tips take their points from cad/features.json (or the posed part's own
corner when the feature list has none: recorded as such); each arrow's tip gap is recorded. Cells are drawn at print size
(1 unit = 1 mm), text 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at the wrist. Before page 11 no
figure draws a flight path, a cap landing or a tip on the fingertips: the three path shapes appear only as the three
equal picture cards.

Card gauge (page 2, 1:1): the family lays it along the bare skewer, so its "nose end" is the skewer's front end. The CAD
marks are measured from the cap's nose tip (oracle clamp_front_from_nose_tip_mm 101.2 / 113.6), and the cap's tip sits
CAP_L - CAP_SOCK = 12 mm in front of the skewer end: the gauge marks sit at 101.2 - 12 = 89.2 mm (LW-PLA set) and
113.6 - 12 = 101.6 mm (PLA set) from the skewer end (judgement call, s3). The skewer cut mark is SKEWER_LEN = 240 mm.

Run: .venv/bin/python content/DY-5/illustrations/make_figs.py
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
ISO = (22, -28)           # 3/4 view from the front-left, a little above: nose to the left (every build figure)
SIDE = (0, 0)             # from the left side: nose to the left
TOP = (90, 0)
CAPV = (62, 0)            # a cap from the side and well above: its dots (on top) show
GLIDER = ["skewer", "clamp", "joiner", "wing_l", "wing_r", "tail_holder", "tail", "fin"]
K = C.K()
CAP_TIP_TO_SKEWER = K["CAP_L"] - 20.0      # CAP_SOCK = 20 (dy_5.py): the cap's tip is 12 mm ahead of the skewer end
MARK_LW = C.ORACLE["clamp_front_from_nose_tip_mm"]["lw"] - CAP_TIP_TO_SKEWER
MARK_PLA = C.ORACLE["clamp_front_from_nose_tip_mm"]["pla"] - CAP_TIP_TO_SKEWER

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


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def qmark(x, y, size=6.0):
    return C.text(x, y, "?", size=size, weight=800, colour=C.PLUM)


def ring(x, y, r, col=C.PLUM):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="none" stroke="{col}" stroke-width="0.7"/>'


def render(items, view, box, pad=0.03, region=None, lw=0.3):
    P = C.Proj(items, view)
    Fr = C.Frame(P, region or C.auto_region(P, pad=pad), box)
    return Fr.draw(lw=lw), Fr


def dots(Fr, it, n, rmin=0.75):
    """the cap's embossed dots, marked where the CAD puts them (dy_5.cap: a ring at DOT_Z = 9 mm above the back face,
    radius CAP_R, DOT_STEP = 26 deg apart, centred on +x of the print frame = up in flight), drawn at least rmin mm"""
    o = ""
    R, z = 14.0 + 0.4, 9.0
    for i in range(n):
        a = math.radians(-26.0 * (n - 1) / 2 + 26.0 * i)
        x, y = Fr.w(it.pt((R * math.cos(a), R * math.sin(a), z)))
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{max(rmin, 1.5 * Fr.s):.2f}" fill="{C.INK}"/>'
    return o


def gap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def ground(x0, x1, y):
    return f'<path d="M{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f}" stroke="{C.LEAF}" stroke-width="0.8"/>'


# ================================================================ page 2: parts tray + card gauge
def tray_cell(items, view, x, h, lab, y0=1.0, w=None, pad=0.04, min_w=0.0):
    """a part image (max height h, max width = its label's width or w) with its label under it; returns (svg, cell w, Frame)"""
    P = C.Proj(items, view)
    reg = C.auto_region(P, pad=pad)
    ls = [q.strip() for q in tr(lab).split("|")]   # a translation's '|' is a line break; the label grows upward
    up = (len(ls) - 1) * LAB * 1.15
    h -= up
    lw = max(cell_w(lab), min_w)
    cw = lw if w is None else w
    s = min(h / (reg[3] - reg[1]), cw / (reg[2] - reg[0]))
    ww, hh = (reg[2] - reg[0]) * s, (reg[3] - reg[1]) * s
    Fr = C.Frame(P, reg, (x + (cw - ww) / 2, y0 + (h - hh), ww, hh))
    if up:
        return Fr.draw(lw=0.25) + "".join(label(x + cw / 2, y0 + h + 4.2 + i * LAB * 1.15, q, halo=False) for i, q in enumerate(ls)), cw, Fr
    return Fr.draw(lw=0.25) + label(x + cw / 2, y0 + h + 4.2, lab, halo=False), cw, Fr


def cell_w(lab):
    return max(lab_w(q.strip()) for q in tr(lab).split("|"))


def gauge_piece(x0, y0, a, b, h=7.0):
    """the card gauge from a to b mm (1:1), its left edge at x0"""
    L = b - a
    o = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{L:.2f}" height="{h:.2f}" fill="#fffdf4" stroke="{C.INK}" stroke-width="0.35" stroke-dasharray="1.6 0.9"/>'
    for mm in range(int(math.ceil(a / 10.0)) * 10, int(b) + 1, 10):
        xx = x0 + mm - a
        o += f'<path d="M{xx:.2f},{y0 + h:.2f} v-1.6" stroke="{C.MIST}" stroke-width="0.25"/>'
    return o


def bom():
    W = 182.0
    body = ""
    x = 0.5
    h = 11.0
    cells = [
        ([C.Item("wing_l", own=True, rot_z=90), C.Item("wing_r", own=True, rot_z=90, dy=110.0)], TOP, "×2 wing panel", None),
        ([C.Item("joiner")], (10, -90), "×1 joiner", None),
        ([C.Item("clamp")], SIDE, "×1 clamp", None),
        ([C.Item("cap_1")], CAPV, "×1 cap 1", None),
        ([C.Item("cap_2")], CAPV, "×1 cap 2", None),
        ([C.Item("cap_3")], CAPV, "×1 cap 3", None),
        ([C.Item("tail")], TOP, "×1 tail", None),
        ([C.Item("fin")], SIDE, "×1 fin", None),
        ([C.Item("tail_holder")], SIDE, "×1 tail holder", None),
    ]
    widths = [max(cell_w(lab), 0) for items, view, lab, w in cells]
    gapx = (W - 1.0 - sum(widths)) / (len(cells) - 1)
    assert gapx > 0.8, gapx
    for (items, view, lab, w), cw in zip(cells, widths):
        t, cw, Fr = tray_cell(items, view, x, h, lab, w=w)
        body += t
        if lab.startswith("×1 cap"):
            body += dots(Fr, items[0], int(lab[-1]))
        if lab.startswith("×2 wing"):
            for it, ch in zip(items, ("L", "R")):
                px, py = Fr.w(it.pt((K["CHORD"] / 2, 100.0 if ch == "L" else 65.0, 0)))
                body += label(px, py + 1.4, ch, weight=800, halo=False)
        x += cw + gapx
    # the card gauge, 1:1, in two pieces
    y1, y2, gh = 17.5, 26.0, 7.0
    body += gauge_piece(0.5, y1, 0.0, 120.0, gh)
    for mm, col, lab in ((MARK_LW, C.CORAL, "clamp, LW-PLA set"), (MARK_PLA, C.SKY, "clamp, PLA set")):
        xx = 0.5 + mm
        body += f'<path d="M{xx:.2f},{y1 - 0.6:.2f} v{gh + 1.2:.2f}" stroke="{col}" stroke-width="0.7"/>'
    body += label(0.5 + MARK_LW - 1.0, y1 + 5.0, "clamp, LW-PLA set ▸", anchor="end", halo=False, colour=C.CORAL)
    body += label(121.5, y1 + 5.0, "◂ clamp, PLA set", anchor="start", halo=False, colour=C.SKY)
    body += label(1.6, y1 + 5.0, "✂ nose end", anchor="start", halo=False)
    body += gauge_piece(0.5, y2, 120.0, 240.0, gh)
    body += label(1.6, y2 + 5.0, "join here", anchor="start", halo=False, weight=500)
    body += label(119.4, y2 + 5.0, "cut here ✂", anchor="end", halo=False)
    body += label(60.5, y2 + 5.0, "card gauge · print at 100 %", halo=False, weight=500)
    P = C.Proj([C.Item("flow_strip")], (25, -30))
    Fr = C.Frame(P, C.auto_region(P, pad=0.04), (124.0, y2 - 1.0, 16.0, 6.0))
    body += Fr.draw(lw=0.25) + label(142.0, y2 + 2.2, "×1 test strip", anchor="start", halo=False) + label(142.0, y2 + 6.6, "(grown-up)", anchor="start", halo=False, weight=500)
    H = y2 + gh + 1.0
    save("bom.svg", W, H, body, "What you need: the printed parts, each with its count: two wing panels (L and R), the joiner, "
         "the clamp, cap 1, cap 2 and cap 3 (the same round shape and size, with one, two and three dots), the tail, the fin, "
         "the tail holder and the grown-up's test strip. Below them the card gauge at full size, in two pieces to join: it "
         "starts at the nose end, carries two clamp marks (LW-PLA set, PLA set) and ends with cut here at 24 cm.",
         page=2, kind="bom", parts_in_state=["wing_l", "wing_r", "joiner", "clamp", "cap_1", "cap_2", "cap_3", "tail", "fin", "tail_holder", "flow_strip"],
         parts_drawn=["wing_l", "wing_r", "joiner", "clamp", "cap_1", "cap_2", "cap_3", "tail", "fin", "tail_holder", "flow_strip"],
         new_parts=[{"id": "wing_l", "qty": 1}, {"id": "wing_r", "qty": 1}, {"id": "joiner", "qty": 1}, {"id": "clamp", "qty": 1},
                    {"id": "cap_1", "qty": 1}, {"id": "cap_2", "qty": 1}, {"id": "cap_3", "qty": 1}, {"id": "tail", "qty": 1},
                    {"id": "fin", "qty": 1}, {"id": "tail_holder", "qty": 1}, {"id": "flow_strip", "qty": 1}],
         arrows=[], shows_answer=False, hides="the caps are drawn the same, dots only",
         gauge_mm={"lw_from_skewer_end": round(MARK_LW, 1), "pla_from_skewer_end": round(MARK_PLA, 1), "cut": 240.0,
                   "note": "CAD marks 101.2 / 113.6 mm from the cap's nose tip, minus the 12 mm the cap's tip sits ahead of the skewer end"})


# ================================================================ picture cards (pages 6, 8, 10)
def path_pts(kind, x0, y0, L, D=8.5):
    """the path from the launch point (x0, y0) to the ground; y down. dive: steep, short; glide: long, gentle;
    swoop: up, then down, short"""
    if kind == "dive":
        return [(x0 + L * 0.22 * t, y0 + D * t ** 1.4) for t in (i / 12 for i in range(13))]
    if kind == "glide":
        return [(x0 + L * t, y0 + D * (0.25 * math.sin(math.pi * min(t / 0.25, 1.0)) * 0 + (0.18 * min(t / 0.15, 1.0) + 0.82 * max(0.0, (t - 0.15) / 0.85)))) for t in (i / 24 for i in range(25))]
    pts = []
    for i in range(21):
        t = i / 20
        x = x0 + L * 0.45 * t
        y = y0 - 0.5 * D * math.sin(math.pi * min(t / 0.55, 1.0)) * (1 if t < 0.55 else 0) + (D * ((t - 0.55) / 0.45) ** 1.5 if t > 0.55 else 0)
        pts.append((x, y))
    return pts


def glider_icon(x, y, s=1.0, ang=0.0):
    """a small side view of the glider (no cap dots: the same on every card), nose at (x, y), pointing along ang (deg)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang:.1f}) scale({s:.2f})" stroke="{C.INK}" stroke-width="0.35" stroke-linejoin="round">'
            f'<circle cx="-1.6" cy="0" r="1.6" fill="#d9d4c4"/><path d="M0,0 L14,0" stroke-width="0.6"/>'
            f'<path d="M4,-0.4 L9,-0.4 L9,-1.4 L4,-1.4 Z" fill="{C.LWPLA}"/><path d="M12,0 L14.5,-4 L15,-4 L15,0 Z" fill="{C.LWPLA}"/></g>')


def card(kind, W=40.0, H=26.0, tick=False):
    """one picture card: the launch line on the left, a dashed path, the ground; no cap shown"""
    gy = H - 7.4
    o = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
    o += ground(2.0, W - 2.0, gy) + f'<path d="M4.5,{gy - 3:.2f} v4.5" stroke="{C.CORAL}" stroke-width="0.8"/>'
    x0, y0 = 5.5, gy - 8.5
    pts = path_pts(kind, x0 + 2.0, y0, W - 12.0)
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    o += f'<path d="{d}" fill="none" stroke="{C.PLUM}" stroke-width="0.8" stroke-dasharray="1.6 1.0" stroke-linecap="round"/>'
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    o += f'<path d="M{xb - 1.2:.2f},{yb - 1.2:.2f} l2.4,2.4 M{xb - 1.2:.2f},{yb + 1.2:.2f} l2.4,-2.4" stroke="{C.INK}" stroke-width="0.5"/>'
    o += glider_icon(x0 - 0.5, y0, 0.55, 0.0)
    o += label(W / 2, H - 2.4, kind, weight=800, halo=False)
    return o


def cards():
    for kind, alt in (("dive", "Picture card dive: from the launch line a dashed path drops steeply into the ground, close to the line."),
                      ("glide", "Picture card glide: from the launch line a long, gentle dashed path slopes down far along the ground."),
                      ("swoop", "Picture card swoop: from the launch line a dashed path goes up, then drops to the ground, close to the line.")):
        save(f"card-{kind}.svg", 34.0, 22.0, card(kind, 34.0, 22.0), alt, page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[],
             shows_answer=False, hides="a path shape only, no cap: one of three equal options, the same size")
    # page 8: the three cards side by side to cut out
    W, H = 182.0, 30.0
    body = ""
    for i, kind in enumerate(("dive", "glide", "swoop")):
        x = 6.0 + i * 59.0
        body += f'<g transform="translate({x:.2f},2)">{card(kind)}</g>'
        body += f'<rect x="{x - 2:.2f}" y="0.3" width="44" height="29.4" fill="none" stroke="{C.MIST}" stroke-width="0.3" stroke-dasharray="1.4 1"/>'
    body += label(176.0, 17.0, "✂", halo=False)
    save("cards.svg", W, H, body, "The three picture cards to cut out, side by side and the same size: dive, a steep short path; "
         "glide, a long gentle path; swoop, a path up then down.", page=8, kind="try", step="cards", parts_in_state=[],
         parts_drawn=[], arrows=[], shows_answer=False, hides="three equal options, no cap")


def cap_icons():
    P = C.Proj([C.Item("cap_3")], CAPV)
    reg = C.auto_region(P, pad=0.04)
    for n in (1, 2, 3):
        t, Fr = render([C.Item(f"cap_{n}")], CAPV, (0.5, 0.5, 12.0, 9.0), region=reg)
        t += dots(Fr, C.Item(f"cap_{n}"), n, 0.6)
        save(f"cap-{n}.svg", 13.0, 10.0, t, f"Cap {n}: the round nose cap with {n} dot{'s' if n > 1 else ''} on top.", page=6,
             kind="device", parts_in_state=[f"cap_{n}"], parts_drawn=[f"cap_{n}"], arrows=[], shows_answer=False,
             hides="the three caps drawn the same: dots only")


# ================================================================ page 7: parts strip + steps 1-8 (42 x 32 mm)
SW, SH = 42.0, 32.0
SH7 = 38.0   # s4: the build steps 1-8 on p7 (were 32, steps 1-4 read small); p7 has the room, p9 does not


def parts7():
    W, H = 182.0, 17.0
    body = ""
    x = 0.5
    cells = [([C.Item("wing_l", own=True, rot_z=90), C.Item("wing_r", own=True, rot_z=90, dy=110.0)], TOP, "×2 wing panel"),
             ([C.Item("joiner")], (10, -90), "×1 joiner"), ([C.Item("clamp")], SIDE, "×1 clamp"),
             ([C.Item("skewer")], SIDE, "×1 cut skewer"), ([C.Item("tail_holder")], SIDE, "×1 tail holder"),
             ([C.Item("tail")], TOP, "×1 tail"), ([C.Item("fin")], SIDE, "×1 fin")]
    ws = [cell_w(lab) for items, view, lab in cells]
    band_w = lab_w(tr("×1 rubber band")) + 0.5
    g = (W - 1.0 - sum(ws) - band_w) / len(cells)
    assert g > 0.8, g
    for (items, view, lab), cw in zip(cells, ws):
        t, cw, Fr = tray_cell(items, view, x, 9.0, lab)
        body += t
        x += cw + g
    body += (f'<ellipse cx="{x + band_w / 2:.2f}" cy="5.5" rx="7" ry="3" fill="none" stroke="{C.CORAL}" stroke-width="0.9"/>'
             + label(x + band_w / 2, 14.2, "×1 rubber band", halo=False))
    save("parts-7.svg", W, H, body, "Parts for steps 1 to 8: 2 wing panels (L and R), 1 joiner, 1 clamp, 1 cut skewer with blunt "
         "ends, 1 tail holder, 1 tail, 1 fin and 1 rubber band. No cap.", page=7, kind="bom",
         parts_in_state=["wing_l", "wing_r", "joiner", "clamp", "tail_holder", "tail", "fin"],
         parts_drawn=["wing_l", "wing_r", "joiner", "clamp", "tail_holder", "tail", "fin"],
         new_parts=[{"id": p, "qty": 1} for p in ("wing_l", "wing_r", "joiner", "clamp", "tail_holder", "tail", "fin")],
         arrows=[], shows_answer=False)


def step_fig(name, step, items, view, alt, arrows_fn, new, state, drawn, page=7, w=SW, h=None, box=None, extra="", omitted=None,
             region_items=None, hides="no cap, no flight", grow_left=0.0):
    h = h or (SH7 if page == 7 else SH)
    box = box or (1.0, 1.0, w - 2.0, h - 2.0)
    P = C.Proj(items, view)
    regP = C.Proj(region_items, view) if region_items else P
    reg = list(C.auto_region(regP, pad=0.05))
    reg[0] -= grow_left
    Fr = C.Frame(P, tuple(reg), box)
    body = Fr.draw(lw=0.25)
    ab, arrows = arrows_fn(Fr) if arrows_fn else ("", [])
    body += ab + extra
    man = dict(page=page, kind="build" if page == 7 else "try", step=str(step), parts_in_state=state, parts_drawn=drawn,
               arrows=arrows, shows_answer=False, hides=hides)
    if new:
        man["new_parts"] = new
    else:
        man["no_new_parts_reason"] = "the parts of the earlier steps"
    if omitted:
        man["omitted_named_in_caption"] = omitted
    save(name, w, h, body, alt, **man)
    return Fr


def arrow_between(Fr, it_from, it_to, xyz, name, w=0.7, hs=2.0, shorten=0.0):
    """an arrow from where a feature is on the moved item to where it ends on the placed item; gap to the target"""
    a = Fr.w(it_from.pt(xyz))
    b = Fr.w(it_to.pt(xyz))
    L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    tip = (b[0] - (b[0] - a[0]) / L * shorten, b[1] - (b[1] - a[1]) / L * shorten)
    return C.arrow(a[0], a[1], tip[0], tip[1], w=w, hs=hs), {"target": name, "tip_gap_mm": round(math.hypot(tip[0] - b[0], tip[1] - b[1]), 2)}


SOCK = tuple(C.feat("wing_l", "socket_mouth"))


def steps_build():
    # 1: wing panel L onto the joiner
    jw = C.Item("joiner")
    wl0 = C.Item("wing_l", dy=34.0)
    wl1 = C.Item("wing_l")

    def a1(Fr):
        a, g = arrow_between(Fr, wl0, wl1, SOCK, "wing_l.socket_mouth", shorten=1.0)
        px, py = Fr.w(wl0.pt((K["CHORD"] / 2, 100.0, 0)))  # r1 D: the L mark, as on the page-2 parts row
        return a + label(px, py + 1.4, "L", weight=800, halo=True), [g]
    step_fig("step-1.svg", 1, [jw, wl0], (30, -60), "Step 1: the joiner, and wing panel L moved along an arrow onto the "
             "joiner's tongue, root first; the cut corner at the back edge, on top. No cap.", a1,
             [{"id": "joiner", "qty": 1}, {"id": "wing_l", "qty": 1}], ["joiner", "wing_l"], ["joiner", "wing_l"],
             region_items=[jw, wl0, wl1])
    # 2: wing panel R
    wr0 = C.Item("wing_r", dy=-34.0)
    wr1 = C.Item("wing_r")
    sockR = (SOCK[0], K["PANEL_SPAN"], SOCK[2])

    def a2(Fr):
        a, g = arrow_between(Fr, wr0, wr1, sockR, "wing_r.socket_mouth", shorten=1.0)
        o = ""
        for it, ch, yy in ((wl1, "L", 100.0), (wr0, "R", 65.0)):  # r1 D: L and R marks, as on the page-2 parts row
            px, py = Fr.w(it.pt((K["CHORD"] / 2, yy, 0)))
            o += label(px, py + 1.4, ch, weight=800, halo=True)
        return a + o, [g]
    step_fig("step-2.svg", 2, [jw, wl1, wr0], (30, -60), "Step 2: the joiner with wing panel L on, and wing panel R moved along "
             "an arrow onto the other tongue, up to the shoulder. No cap.", a2, [{"id": "wing_r", "qty": 1}],
             ["joiner", "wing_l", "wing_r"], ["joiner", "wing_l", "wing_r"], region_items=[jw, wl1, wr0, wr1])
    # 3: clamp onto the skewer, to the mark (side view, the gauge under the skewer)
    sk = C.Item("skewer")
    cl0 = C.Item("clamp", dx=-70.0)
    cl1 = C.Item("clamp")
    ff = tuple(C.feat("clamp", "front_face"))

    def a3(Fr):
        a, g = arrow_between(Fr, cl0, cl1, (0, 0, -8.0), "clamp.front_face", shorten=0.5)
        # gauge under the skewer: skewer front end = gauge nose end
        gx0, gy = Fr.w((K["SKEWER_X0"], 0, -14.0))
        gx1, _ = Fr.w((K["SKEWER_X0"] + 240.0, 0, -14.0))
        mlw, _ = Fr.w((K["SKEWER_X0"] + MARK_LW, 0, 0))
        mpla, _ = Fr.w((K["SKEWER_X0"] + MARK_PLA, 0, 0))
        fx, fy = Fr.w(cl1.pt(ff))
        o = (f'<rect x="{gx0:.2f}" y="{gy:.2f}" width="{gx1 - gx0:.2f}" height="2.6" fill="#fffdf4" stroke="{C.INK}" stroke-width="0.3"/>'
             f'<path d="M{mlw:.2f},{gy - 0.6:.2f} v3.8" stroke="{C.CORAL}" stroke-width="0.6"/>'
             f'<path d="M{mpla:.2f},{gy - 0.6:.2f} v3.8" stroke="{C.SKY}" stroke-width="0.6"/>'
             f'<path d="M{fx:.2f},{fy:.2f} V{gy:.2f}" stroke="{C.CORAL}" stroke-width="0.35" stroke-dasharray="0.8 0.6"/>')
        o += label(gx0, gy + 7.6, "nose end", anchor="start", halo=False, weight=600)
        return a + o, [g, {"target": "clamp.front_face (gauge mark, LW-PLA set)", "tip_gap_mm": round(abs(fx - mlw), 2)}]
    step_fig("step-3.svg", 3, [sk, cl0], SIDE, "Step 3: the bare skewer from the side, the card gauge under it, its nose end "
             "at the skewer's front end. The clamp, hooks down, slides along an arrow until its front face meets the mark for "
             "your set (two marks: LW-PLA set, PLA set). No cap.", a3, [{"id": "clamp", "qty": 1}, {"id": "skewer", "qty": 1}],
             ["skewer", "clamp"], ["skewer", "clamp"], region_items=[sk, cl0, cl1], box=(1.0, 3.0, SW - 2.0, 14.0))
    # 4: joiner (with wings) into the clamp
    up = 26.0
    jw0, wl0, wr0 = C.Item("joiner", dz=up), C.Item("wing_l", dz=up), C.Item("wing_r", dz=up)

    def a4(Fr):
        core = (6.0, 0.0, 0.0)   # joiner frame: the middle block's lowest front point (a, b, c): span 0, height -3.5
        a, g = arrow_between(Fr, jw0, C.Item("joiner"), (0.0, -3.5, 6.0), "clamp.saddle", shorten=0.6)
        return a + label(Fr.w(jw0.pt((0, 3.5, 6)))[0], 4.6, "V up", halo=True, weight=700), [g]
    step_fig("step-4.svg", 4, [sk, C.Item("clamp"), jw0, wl0, wr0], (18, -40), "Step 4: the skewer with the clamp on; the joiner "
             "with both wing panels lowered along an arrow into the clamp, its middle block into the saddle, the V of the wings "
             "pointing up. No cap.", a4, None, ["skewer", "clamp", "joiner", "wing_l", "wing_r"],
             ["skewer", "clamp", "joiner", "wing_l", "wing_r"], region_items=[sk, C.Item("clamp"), jw0, wl0, wr0])
    # 5: rubber band over both hooks (close side view of the clamp)
    cl, jo = C.Item("clamp"), C.Item("joiner")

    def a5(Fr):
        fh = Fr.w(C.Item("clamp").pt(tuple(C.feat("clamp", "front_hook"))))
        bh = Fr.w(C.Item("clamp").pt(tuple(C.feat("clamp", "back_hook"))))
        top = Fr.w((C.XC, 0, 11.0))[1]
        o = (f'<path d="M{fh[0]:.2f},{fh[1]:.2f} Q{fh[0] + 2:.2f},{top - 2:.2f} {(fh[0] + bh[0]) / 2:.2f},{top - 1.5:.2f} '
             f'Q{bh[0] - 2:.2f},{top - 2:.2f} {bh[0]:.2f},{bh[1]:.2f}" fill="none" stroke="{C.CORAL}" stroke-width="0.9"/>')
        o += C.arrow(fh[0], fh[1] - 9, fh[0], fh[1] - 0.8, w=0.6, hs=1.7) + C.arrow(bh[0], bh[1] - 9, bh[0], bh[1] - 0.8, w=0.6, hs=1.7)
        return o, [{"target": "clamp.front_hook", "tip_gap_mm": 0.8}, {"target": "clamp.back_hook", "tip_gap_mm": 0.8}]
    reg5 = [C.Item("clamp"), C.Item("joiner"), C.Item("skewer", dx=0)]
    P5 = C.Proj(reg5, SIDE)
    x0 = C.XC - 40
    step_fig("step-5.svg", 5, [C.Item("skewer"), cl, jo], SIDE, "Step 5: close-up from the side of the clamp on the skewer with "
             "the joiner's middle block in it. One rubber band runs over the block from the front hook to the back hook, an "
             "arrow down onto each hook. Wing panels not shown (close-up).", a5, [{"id": "band", "qty": 1}],
             ["skewer", "clamp", "joiner", "wing_l", "wing_r", "band"], ["skewer", "clamp", "joiner", "band"], omitted=["wing_l", "wing_r"],
             region_items=[C.Item("clamp"), C.Item("joiner")], box=(3.0, 3.0, SW - 6.0, SH7 - 8.0))
    # 6: tail holder onto the back end
    th0 = C.Item("tail_holder", dx=26.0)
    th1 = C.Item("tail_holder")

    def a6(Fr):
        a, g = arrow_between(Fr, th0, th1, (0, 0, -4.5), "tail_holder.skewer_socket", shorten=0.6)
        return a + label(SW / 2, SH7 - 2.0, "flat side down", halo=False, weight=600), [g]
    step_fig("step-6.svg", 6, [C.Item("skewer"), th0], SIDE, "Step 6: the back end of the skewer from the side; the tail holder, "
             "flat side down, pushed along an arrow onto the skewer's end, as far as it goes. Wing panels and clamp not shown "
             "(close-up of the back end).", a6, [{"id": "tail_holder", "qty": 1}],
             ["skewer", "clamp", "joiner", "wing_l", "wing_r", "tail_holder"], ["skewer", "tail_holder"],
             omitted=["clamp", "joiner", "wing_l", "wing_r"], region_items=[th0, th1], grow_left=30.0,
             box=(1.0, 1.0, SW - 2.0, SH7 - 8.0))
    # 7: tail into the slot with the pencil dot (the trimmed slot; drawn: the middle slot)
    t0 = C.Item("tail", dx=34.0)
    t1 = C.Item("tail")

    def a7(Fr):
        tab = (K["TAIL_CHORD"] / 2 - 9.0, 0, 1.0)
        a, g = arrow_between(Fr, t0, t1, tab, "tail_holder.tail_slot_middle", shorten=0.5)
        sx, sy = Fr.w(C.Item("tail_holder").pt(tuple(C.feat("tail_holder", "tail_slot_middle"))))
        dot = f'<circle cx="{sx - 4.0:.2f}" cy="{sy:.2f}" r="0.9" fill="{C.INK}"/>' + ring(sx - 4.0, sy, 2.2)
        return a + dot, [g]
    step_fig("step-7.svg", 7, [C.Item("skewer"), C.Item("tail_holder"), t0], (14, -35), "Step 7: the tail holder on the skewer's "
             "back end, a pencil dot circled beside one tail slot; the tail slides tab first along an arrow into that slot. "
             "Wing panels and clamp not shown (close-up of the back end).", a7, [{"id": "tail", "qty": 1}],
             ["skewer", "clamp", "joiner", "wing_l", "wing_r", "tail_holder", "tail"], ["skewer", "tail_holder", "tail"],
             omitted=["clamp", "joiner", "wing_l", "wing_r"],
             region_items=[C.Item("tail_holder"), t0, t1], box=(1.0, 1.0, SW - 2.0, SH7 - 2.0))
    # 8: fin into the top slot
    f0 = C.Item("fin", dz=24.0)

    def a8(Fr):
        a, g = arrow_between(Fr, f0, C.Item("fin"), (K["FIN_L"] / 2, 0, 0), "tail_holder.fin_slot", shorten=0.5)
        return a, [g]
    step_fig("step-8.svg", 8, [C.Item("skewer"), C.Item("tail_holder"), C.Item("tail"), f0], (14, -35), "Step 8: the tail holder "
             "with the tail in its slot; the fin pushed tab first along an arrow down into the top slot, standing straight up. "
             "Wing panels and clamp not shown (close-up of the back end).", a8, [{"id": "fin", "qty": 1}],
             ["skewer", "clamp", "joiner", "wing_l", "wing_r", "tail_holder", "tail", "fin"], ["skewer", "tail_holder", "tail", "fin"],
             omitted=["clamp", "joiner", "wing_l", "wing_r"], region_items=[C.Item("tail_holder"), C.Item("tail"), f0, C.Item("fin")])


# ================================================================ page 8: steps 9-14 (56 x 40 mm)
TW, TH = 56.0, 40.0
ALL = GLIDER


def glider_items(cap=None, **kw):
    its = [C.Item(n, **kw) for n in ALL]
    if cap:
        its.append(C.Item(f"cap_{cap}", **kw))
    return its


def tape_bands(Fr, n=2):
    o = ""
    for i in range(n):
        x = 9.0 + i * 9.0
        a = Fr.w((x, 0, 14.6))
        b = Fr.w((x, 0, -14.6))
        o += f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="#c9ced4" stroke-width="{2.2 * Fr.s * 3:.2f}" stroke-opacity="0.85"/>'
    return o


def steps_try1():
    # 9: cap 3 pushed onto the nose
    cap0 = C.Item("cap_3", dx=-48.0)  # r1 D: farther out, so the arrow runs from the cap's back face, not across its dots

    def a9(Fr):
        a, g = arrow_between(Fr, cap0, C.Item("cap_3"), (0, 0, -2.0), "skewer.front_end", shorten=0.5)
        cx, cy = Fr.w(cap0.pt((0, 0, 16.0)))
        o = "".join(f'<circle cx="{cx - 2.4 + 2.4 * i:.2f}" cy="{cy - 6.2:.2f}" r="0.75" fill="{C.INK}"/>' for i in range(3))
        return a + dots(Fr, cap0, 3, 0.4) + o, [g]  # r1 D: cap 3 shows its three dots (CAD marks + a legible row above, as on the cap labels)
    reg = [C.Item(n) for n in ("skewer", "clamp", "joiner")] + [cap0]
    step_fig("step-9.svg", 9, [C.Item(n) for n in ALL] + [cap0], (22, -28), "Step 9: the built glider from the front left; cap 3 "
             "(three dots on top) pushed along an arrow onto the front end of the skewer.", a9, [{"id": "cap_3", "qty": 1}],
             ALL + ["cap_3"], ALL + ["cap_3"], page=8, w=TW, h=TH, hides="nothing flies")
    # 10: two strips of tape round cap 3 (close-up)

    def a10(Fr):
        return tape_bands(Fr) + label(TW / 2, TH - 2.0, "×2 tape", halo=False, weight=700), [{"target": "cap_3", "tip_gap_mm": 0.0}]
    step_fig("step-10.svg", 10, [C.Item("cap_3"), C.Item("skewer", dx=0)], SIDE, "Step 10: close-up of cap 3 on the nose of the "
             "skewer from the side, two strips of tape wrapped round it. The rest of the glider not shown (close-up).", a10,
             [{"id": "tape", "qty": 2}], ALL + ["cap_3"], ["cap_3", "skewer"], page=8, w=TW, h=TH,
             omitted=["clamp", "joiner", "wing_l", "wing_r", "tail_holder", "tail", "fin"], region_items=[C.Item("cap_3"), C.Item("clamp", dx=-C.XC + 36.0)],
             box=(2.0, 3.0, TW - 4.0, TH - 10.0), hides="nothing flies")
    # 11: fingertips under the small arrows: nose view, a ? (no tip shown)
    its = glider_items(3)

    def a11(Fr):
        o = ""
        arr = []
        for hand, sg in (("wing_l", 1), ("wing_r", -1)):
            it = C.Item(hand)
            # the arrow is cut into the TOP of the root block (features.json balance_arrow_tip, y 22.5, z 7.1):
            # drawn above the wing, pointing down; the fingertip goes under the wing on the same line
            y = 22.5 if hand == "wing_l" else K["PANEL_SPAN"] - 22.5
            tx, ty = Fr.w(it.pt((K["ARROW_X"] * K["CHORD"], y, 7.1)))
            px, py = Fr.w(it.pt((K["ARROW_X"] * K["CHORD"], y, 0)))
            o += f'<path d="M{tx - 1.6:.2f},{ty - 3.4:.2f} L{tx:.2f},{ty - 0.6:.2f} L{tx + 1.6:.2f},{ty - 3.4:.2f} Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.25"/>'
            o += C.hand(px, py + 8.5, s=0.55, ang=90, press=True)
            arr.append({"target": f"{hand}.balance_arrow_tip (chord line {K['ARROW_X']})", "tip_gap_mm": 0.6})
        return o + qmark(TW - 5.0, 9.0, size=8.0), arr
    step_fig("step-11.svg", 11, its, (12, -90), "Step 11: the glider seen from the front, nose towards you; a fingertip (hand cut at "
             "the wrist) under each wing, right below the small arrow on top of the wing beside the joiner. A big question mark: which way does it tip? The "
             "glider is drawn level; no tip is shown.", a11, None, ALL + ["cap_3"], ALL + ["cap_3"], page=8, w=TW, h=TH,
             box=(1.0, 6.0, TW - 2.0, 22.0), hides="drawn level: which way it tips is not shown")
    # 12: launch: hand at the shoulder behind the line, level push, empty lane, others behind
    o = ground(1.0, TW - 1.0, 33.0) + f'<path d="M14,{33 - 4} v6" stroke="{C.CORAL}" stroke-width="1.2"/>'
    t, Fr = render(glider_items(3), (8, -12), (14.0, 9.0, 24.0, 10.0))
    o += t + C.hand(36.0, 15.5, s=0.62, ang=0) + C.arrow(40.0, 7.0, 50.0, 7.0, w=0.7, hs=2.0)
    o += label(TW - 1.0, 29.5, "empty lane", anchor="end", halo=False, weight=600) + label(14.0, 38.5, "line", halo=False, weight=600)
    for i in range(2):
        o += f'<circle cx="{4 + i * 5:.2f}" cy="{14 + i:.2f}" r="1.7" fill="#d9dde3" stroke="{C.INK}" stroke-width="0.3"/><path d="M{4 + i * 5:.2f},{15.7 + i:.2f} v9" stroke="#8c959f" stroke-width="2.2" stroke-linecap="round"/>'
    save("step-12.svg", TW, TH, o, "Step 12: behind the launch line, a hand (cut at the wrist) holds the glider level at shoulder "
         "height, nose down the empty lane; a short straight arrow forward: a gentle, level push. Two people wait behind the "
         "line. No path drawn.", page=8, kind="try", step="12", parts_in_state=ALL + ["cap_3"], parts_drawn=ALL + ["cap_3"],
         no_new_parts_reason="the glider of steps 9-10", arrows=[{"target": "the glider's nose (level push)", "tip_gap_mm": 0.0}],
         shows_answer=False, hides="no flight path, no landing")
    # 13: paper marker on the grass
    o = f'<rect x="0" y="22" width="{TW}" height="{TH - 22}" fill="#dcebd0"/>' + ground(0, TW, 22.0)
    o += f'<path d="M20,30 L34,27 L38,33 L24,36 Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/><path d="M27,28.5 L31,34.5" stroke="{C.MIST}" stroke-width="0.3"/>'
    o += C.hand(36.0, 18.0, s=0.6, ang=-60) + C.arrow(30.0, 14.0, 29.0, 25.5, w=0.6, hs=1.7) + label(TW / 2, 8.0, "Clear!", halo=False)
    save("step-13.svg", TW, TH, o, "Step 13: after Clear!, a hand (cut at the wrist) puts a folded paper marker on the grass, an "
         "arrow down. No glider drawn.", page=8, kind="try", step="13", parts_in_state=[], parts_drawn=[],
         new_parts=[{"id": "paper_marker", "qty": 1}], arrows=[{"target": "paper marker", "tip_gap_mm": 0.6}], shows_answer=False,
         hides="the landing is not drawn")
    # 14: count steps heel to toe from the line to the marker
    o = f'<rect x="0" y="12" width="{TW}" height="{TH - 12}" fill="#dcebd0"/>' + f'<path d="M5,14 v22" stroke="{C.CORAL}" stroke-width="1.2"/>'
    for i in range(5):
        x = 8.0 + i * 8.0
        o += (f'<path d="M{x:.2f},{25 + (i % 2) * 2.6:.2f} q0,-2 3.5,-2 h3 q1.6,0 1.6,1.3 q0,1.3 -1.6,1.3 h-3 q-3.5,0 -3.5,-0.6 Z" '
              f'fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>' + C.text(x + 3.5, 20.5 + (i % 2) * 2.6, str(i + 1), size=LAB, weight=800))
    o += f'<path d="M48,29 L54,27.5 L55,31 L49,32.5 Z" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    o += label(5.0, 8.0, "line", anchor="start", halo=False, weight=600) + label(TW - 1.0, 8.0, "marker", anchor="end", halo=False, weight=600)
    save("step-14.svg", TW, TH, o, "Step 14: from the launch line to the paper marker, footprints heel to toe, numbered 1, 2, 3, 4, "
         "5: count the steps.", page=8, kind="try", step="14", parts_in_state=[], parts_drawn=[], no_new_parts_reason="counting only",
         arrows=[], shows_answer=False, hides="no glider, no number of steps for any cap")


# ================================================================ page 9: steps 15-18 (42 x 32 mm)
def steps_try2():
    # 15: tape off cap 3
    def a15(Fr):
        tb = tape_bands(Fr, 1)
        x, y = Fr.w((9.0, 0, 14.6))
        return tb + C.arrow(x, y - 1.0, x + 8.0, y - 9.0, w=0.6, hs=1.7), [{"target": "tape on cap_3", "tip_gap_mm": 1.0}]
    step_fig("step-15.svg", 15, [C.Item("cap_3"), C.Item("skewer")], SIDE, "Step 15: close-up of cap 3 on the nose from the side; "
             "a strip of tape peels off along an arrow. The rest of the glider not shown (close-up).", a15, None,
             ALL + ["cap_3"], ["cap_3", "skewer"], page=9, omitted=["clamp", "joiner", "wing_l", "wing_r", "tail_holder", "tail", "fin"],
             region_items=[C.Item("cap_3"), C.Item("clamp", dx=-C.XC + 36.0)], box=(2.0, 4.0, SW - 4.0, SH - 8.0))
    # 16: choose a cap: three caps the same, dots only, a hand above
    P = C.Proj([C.Item("cap_3")], CAPV)
    reg = C.auto_region(P, pad=0.04)
    o = ""
    for i, n in enumerate((1, 2, 3)):
        t, Fr = render([C.Item(f"cap_{n}")], CAPV, (1.5 + i * 13.5, 16.0, 12.0, 10.0), region=reg)
        o += t + dots(Fr, C.Item(f"cap_{n}"), n)
    o += C.hand(21.0, 9.0, s=0.6, ang=-90) + qmark(38.0, 9.0, size=6.0)
    save("step-16.svg", SW, SH, o, "Step 16: cap 1, cap 2 and cap 3 side by side, the same round shape and size, with one, two and "
         "three dots; a hand (cut at the wrist) above them, choosing.", page=9, kind="try", step="16",
         parts_in_state=["cap_1", "cap_2", "cap_3"], parts_drawn=["cap_1", "cap_2", "cap_3"],
         new_parts=[{"id": "cap_1", "qty": 1}, {"id": "cap_2", "qty": 1}], arrows=[], shows_answer=False,
         hides="the caps differ only by their dots")
    # 17: a card held up: a blank card (which card is the child's guess) with a hand
    o = (f'<rect x="10" y="3" width="22" height="15" rx="1.6" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
         + qmark(21.0, 14.5, size=8.0) + C.hand(21.0, 23.0, s=0.7, ang=90))
    save("step-17.svg", SW, SH, o, "Step 17: a hand (cut at the wrist) holds up a picture card; the card shows a question mark: "
         "your own guess for this cap.", page=9, kind="try", step="17", parts_in_state=[], parts_drawn=[],
         no_new_parts_reason="the picture cards of page 8", arrows=[], shows_answer=False, hides="which card is not shown")
    # 18: launch three times
    o = ground(1.0, SW - 1.0, 26.0) + f'<path d="M9,22 v6" stroke="{C.CORAL}" stroke-width="1.1"/>'
    t, Fr = render(glider_items(2), (8, -12), (8.0, 6.0, 20.0, 9.0))
    o += t + C.arrow(30.0, 9.0, 38.0, 9.0, w=0.7, hs=2.0) + C.text(22.0, 31.0, "×3", size=LAB + 1.0, weight=800)
    save("step-18.svg", SW, SH, o, "Step 18: the glider held level behind the launch line, a short arrow forward, and ×3: three "
         "launches with this cap. No path drawn.", page=9, kind="try", step="18", parts_in_state=ALL + ["cap_2"],
         parts_drawn=ALL + ["cap_2"], no_new_parts_reason="the glider with the chosen cap",
         arrows=[{"target": "the glider's nose (level push)", "tip_gap_mm": 0.0}], shows_answer=False,
         hides="the cap's dots are not readable at this size; no path")


# ================================================================ page 13: science contrast (after the reveal)
def why_contrast():
    W, H = 86.0, 48.0
    body = ""
    rows = ((3, "dive", "cap 3", -1), (2, "glide", "cap 2", 0), (1, "swoop", "cap 1", 1))
    for i, (n, kind, lab, tip) in enumerate(rows):
        y0 = 1.0 + i * 15.6
        # the glider resting on a fingertip under the arrow, tipped as it does with this cap
        tilt = {-1: -8.0, 0: 0.0, 1: 8.0}[tip]
        its = [C.Item(m, rot=(("y", tilt),)) for m in ALL] + [C.Item(f"cap_{n}", rot=(("y", tilt),))]
        t, Fr = render(its, SIDE, (1.0, y0 + 1.0, 30.0, 10.0), region=C.auto_region(C.Proj(glider_items(3), SIDE), pad=0.06))
        body += t
        ax, ay = Fr.w((C.XC - 6 + K["ARROW_X"] * K["CHORD"] - K["SPAR_X"] * K["CHORD"], 0, 4.0))
        body += f'<path d="M{ax - 1.3:.2f},{y0 + 13.0:.2f} L{ax:.2f},{y0 + 11.2:.2f} L{ax + 1.3:.2f},{y0 + 13.0:.2f} Z" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.25"/>'
        # the path
        gx = 36.0
        gy = y0 + 13.5
        pts = path_pts(kind, gx + 2.0, gy - 8.0, 44.0, D=8.0)
        d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts)
        body += ground(gx, W - 1.0, gy) + f'<path d="{d}" fill="none" stroke="{C.PLUM}" stroke-width="0.8" stroke-dasharray="1.6 1.0"/>'
        body += label(W - 1.0, y0 + 4.0, f"{lab}: {kind}", anchor="end", halo=True)
    save("why-contrast.svg", W, H, body, "Three rows. Cap 3: the glider tips nose down in front of the small arrow, and its path "
         "dives steeply into the ground. Cap 2: it rests level near the small arrow, and its path is long and gentle: it glides. "
         "Cap 1: it tips tail down behind the arrow, and its path goes up, then drops: it swoops.", page=13, kind="science",
         parts_in_state=ALL + ["cap_1", "cap_2", "cap_3"], parts_drawn=ALL + ["cap_1", "cap_2", "cap_3"], arrows=[],
         shows_answer=True)


def main():
    bom()
    cards()
    cap_icons()
    parts7()
    steps_build()
    steps_try1()
    steps_try2()
    why_contrast()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
