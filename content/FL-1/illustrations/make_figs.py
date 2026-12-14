#!/usr/bin/env python3
"""FL-1 technical figures (stage 3, s3-FL-1): build steps, Try it steps, guess pictures, the home-kit strip, Mira's
Logbook example and the two science diagrams. Composed at print size with figlib.py (connector from the CAD,
bottles from the PCO 1881 neck figures in fl_1.py). Writes illustrations/figures.json (the manifest precheck reads).

Run: .venv/bin/python content/FL-1/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from figlib import (X, F, FEAT, H_M, LIP_BOT, LIP_TOP, R_OUT, THREAD_R, NECK_R, BOTTLE_L, INK, SUN, CORAL, SKY, LEAF,  # noqa
                    PLUM, MIST, WATER, GLASS, SKIN, TAPE, TXT, FONT, mapping, bottle, pair, connector, conn_size, text,
                    bold_arrow, arc_arrow, hand, section, qcloud, sun_num, sink, tape_wrap, jug, save, r_at, level, _poly,
                    text_w, TAPE_W as FG_TAPE_W)

MAN = []          # figures.json
PARTS_COL = 25.0  # 'parts for this step' column width (print mm)
CONN = "connector_M"


def gap(tip, target):
    return round(math.hypot(tip[0] - target[0], tip[1] - target[1]), 2)


def arrow_to(p_from, target, stop=1.2, **kw):
    """bold arrow whose tip stops `stop` mm short of the target point; returns (svg, tip, gap)"""
    dx, dy = target[0] - p_from[0], target[1] - p_from[1]
    L = math.hypot(dx, dy)
    tip = (target[0] - dx / L * stop, target[1] - dy / L * stop)
    return bold_arrow(p_from, tip, **kw), tip, gap(tip, target)


# ------------------------------------------------------------------ part icons (for the parts column and the kit strip)
def icon_connector(cx, cy, h, max_w=None):
    w, hh, ox, oy = conn_size(1.0, "iso")
    k = h / hh if max_w is None else min(h / hh, max_w / w)
    return connector(cx - w * k / 2 + ox * k, cy - hh * k / 2 + oy * k, k, "iso")


def icon_bottle(cx, cy, h, water=0.0):
    k = h / BOTTLE_L
    m = mapping(k, cx, cy - h / 2)
    return bottle(m, 0.0, up=True, water=water)


def icon_tape(cx, cy, h):
    r = h * 0.42
    return (f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{TAPE}" stroke="{INK}" stroke-width="0.5"/>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.55:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{cx + r * 0.2:.2f},{cy + r * 0.98:.2f} L{cx + r * 1.25:.2f},{cy + r * 1.05:.2f} L{cx + r * 1.2:.2f},{cy + r * 0.72:.2f} '
            f'L{cx + r * 0.75:.2f},{cy + r * 0.72:.2f}" fill="{TAPE}" stroke="{INK}" stroke-width="0.5"/>'
            f'<path d="M{cx - r * 0.78:.2f},{cy - r * 0.1:.2f} A{r * 0.78:.2f},{r * 0.78:.2f} 0 0 1 {cx - r * 0.1:.2f},{cy - r * 0.78:.2f}" '
            f'fill="none" stroke="#ffffff" stroke-width="{r * 0.14:.2f}" stroke-linecap="round" opacity="0.85"/>')   # gloss: plastic, not paper


def icon_water(cx, cy, h):
    s = h / 26.0
    return jug(cx - 10 * s, cy - 12 * s, s, tilt=0)


def icon_timer(cx, cy, h):
    w = h * 0.55
    return (f'<rect x="{cx - w / 2:.2f}" y="{cy - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.15:.2f}" fill="#3b4048" stroke="{INK}" stroke-width="0.5"/>'
            f'<rect x="{cx - w * 0.38:.2f}" y="{cy - h * 0.40:.2f}" width="{w * 0.76:.2f}" height="{h * 0.72:.2f}" fill="#ffffff"/>'
            f'<circle cx="{cx:.2f}" cy="{cy - h * 0.06:.2f}" r="{w * 0.30:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M{cx:.2f},{cy - h * 0.06:.2f} L{cx:.2f},{cy - h * 0.06 - w * 0.22:.2f}" stroke="{INK}" stroke-width="0.5"/>')


ICONS = {"connector": icon_connector, "bottle": icon_bottle, "tape": icon_tape, "water": icon_water, "timer": icon_timer}


def parts_col(x0, H, entries):
    """the 'parts for this step' column: [(icon, count text, name lines)]"""
    o = [f'<rect x="{x0:.2f}" y="0.4" width="{PARTS_COL - 0.8:.2f}" height="{H - 0.8:.2f}" rx="2.2" fill="#f4f1ea" stroke="#b9b2a3" stroke-width="0.5"/>']
    n = len(entries)
    slot = (H - 1.0) / n
    for i, (ic, cnt, name) in enumerate(entries):
        y = 0.5 + i * slot
        lines = name.split("\n")
        ih = slot - TXT * (1.25 * len(lines) + 0.4) - 1.0
        cx = x0 + PARTS_COL / 2 + 3.0
        if ic == "connector":   # sits fully inside the tile, right of the xN badge (Q r1 #57)
            o.append(icon_connector(x0 + 8.0 + (PARTS_COL - 0.8 - 9.6) / 2, y + 1.0 + ih / 2, ih, max_w=PARTS_COL - 0.8 - 10.6))
        else:
            o.append(ICONS[ic](cx, y + 1.0 + ih / 2, min(ih, 13.0) if ic == "tape" else ih))
        o.append(text(x0 + 3.6, y + 1.0 + ih / 2, cnt, TXT, anchor="middle", weight=800, halo=True))
        for j, ln in enumerate(lines):
            o.append(text(x0 + (PARTS_COL - 0.8) / 2, y + 1.0 + ih + TXT * (0.75 + 1.2 * j), ln, TXT, weight=700, halo=False))
    return "".join(o)


def callout(x, y, n, shape="circle"):
    """every step number on pages 6 and 7: a numbered Sun circle (STORY_BIBLE 7 'numbered callouts in Sun circles';
    fx-FL-1-1, judge D round 1 #13: the Try it page used Sky squares before). `shape` is kept for old calls only."""
    return sun_num(x, y, n, r=3.6)


def mini_bottle(x, y, h, full):
    """a small whole bottle (standing) with its water: the 'full' / 'empty' key beside a cropped bottle (D r1 #11)"""
    return icon_bottle(x, y, h, water=1000 if full else 0.0)


KEY_H = 11.0      # the mini bottle's height in the 'full' key
L10N_ROOM = 1.9   # room for a translated label, times its English width (mfx3-FL-1)


def full_key(bx, by, ty):
    """the 'full' key: the mini bottle (centre bx, by), then the word to its right at baseline-centre ty. The word
    starts 1.5 mm clear of the bottle and has room for L10N_ROOM x its English width before the parts column."""
    bw = 2 * 45.0 * KEY_H / BOTTLE_L
    x0 = bx + bw / 2 + 1.5
    assert x0 + L10N_ROOM * text_w("full") <= AW - 1.0, "no room for a translated 'full'"
    return mini_bottle(bx, by, KEY_H, True) + text(x0, ty, "full", TXT, anchor="start")


def two_turns(cx, cy, rx, ry):
    """the tape's turn sign: two curved arrows round the thread, one above the other, and the words '2 turns'
    (never 'x2', which means a number of parts in this booklet; D r1 #12, Q r1 #56, R r1 #67)"""
    a1, t1 = arc_arrow(cx, cy - 1.6, rx, ry, -15, 200, w=1.0, head=3.0)
    a2, t2 = arc_arrow(cx, cy + 1.9, rx, ry, -15, 200, w=1.0, head=3.0)
    return a1 + a2, t2


# ================================================================== BUILD (page 6): 89 x 48 each
SW, SH = 85.0, 48.0
AW = SW - PARTS_COL     # art width


def step1():
    k = 0.122
    bx = AW * 0.42
    m = mapping(k, bx, 4.0 + 0.2)     # lip at y = 4 + ...
    top = 9.0
    m = mapping(k, bx, top)          # lip of the bottle at print y = top
    o = [sink(bx - 14, bx + 14, top + k * BOTTLE_L + 1.0, 3.0), bottle(m, 0.0, up=True, water=1000)]
    # jug pouring into the mouth, held by a hand cut at the wrist
    spout = (bx + 2.0, top - 3.4)
    o.append(jug(spout[0], spout[1], 0.62, tilt=-48))
    o.append(f'<path d="M{spout[0] - 0.6:.2f},{spout[1] + 0.4:.2f} Q{bx - 0.4:.2f},{top - 1.5:.2f} {bx:.2f},{top + 2.5:.2f}" '
             f'fill="none" stroke="{WATER}" stroke-width="1.4" stroke-linecap="round"/>')
    o.append(hand(spout[0] + 15.0, spout[1] - 3.5, ang=150, s=0.75))
    mouth = m(0, 0)
    a, tip, g = arrow_to((bx - 13.0, top - 4.0), (mouth[0] - 1.2, mouth[1] + 1.5), stop=1.0, w=1.0, head=3.2, hl=3.0)
    o.append(a)
    lvl = m(0, -level(1000, "base"))
    o.append(f'<path d="M{bx - 8:.2f},{lvl[1]:.2f} l-3,0" stroke="{INK}" stroke-width="0.5"/>' + text(bx - 12.5, lvl[1], "1 L", TXT, anchor="end"))
    o.append(callout(4.2, 4.2, 1))
    o.append(parts_col(AW, SH, [("bottle", "×1", "plastic\nbottle"), ("water", "", "water\nabout 1 L")]))
    save("step-1.svg", SW, SH, "".join(o))
    MAN.append({"file": "step-1.svg", "page": 6, "kind": "build", "step": "1", "parts_in_state": [], "parts_drawn": [],
                "omitted_named_in_caption": [], "new_parts": [], "no_new_parts_reason": "home items only: plastic bottle x1 and about 1 litre of water (strip shows them)",
                "home_items": [{"item": "plastic bottle", "qty": 1}, {"item": "water", "qty": "about 1 litre"}],
                "arrows": [{"target": "bottle.mouth", "tip_gap_mm": g}], "shows_answer": False, "min_text_pt": 11.3,
                "hides": "nothing to hide: no swirl, no flow between bottles"})


def neck_closeup(name, step, water_label, new_parts, full):
    """fx-FL-1-1 (D r1 #11, #12): a small whole bottle on the left (full: water as in step 1; empty: no water), a
    dashed line from its neck to a zoom circle with the neck close-up, the tape wrap and the '2 turns' sign."""
    # the small whole bottle
    kb = 0.115
    bx, btop = 10.5, 9.5
    mb = mapping(kb, bx, btop)
    o = [bottle(mb, 0.0, up=True, water=1000 if full else 0.0)]
    nk = mb(0, -6.0)
    # the zoom circle
    zx, zy, zr = 37.5, 21.0, 18.5
    k = 0.78
    lip_y = 10.5
    m = mapping(k, zx, lip_y)
    # fx-FL-1-3 (K r3 #1): the tape is one band the roll's width (19 mm), top edge just below the rim; the free end
    # runs off to the right, as wide as the band, behind it
    t0, t1 = m(THREAD_R, -0.4), m(THREAD_R, -0.4 - FG_TAPE_W)
    bw_ = t1[1] - t0[1]
    inner = (bottle(m, 0.0, up=True, crop=40.0)
             + f'<path d="M{t0[0]:.2f},{t0[1]:.2f} L{t0[0] + 12:.2f},{t0[1] + 5:.2f} L{t0[0] + 12:.2f},{t0[1] + 5 + bw_:.2f} L{t0[0]:.2f},{t1[1]:.2f} Z" fill="{TAPE}" stroke="{INK}" stroke-width="0.35"/>'
             + tape_wrap(m, 0.0, up=True)
             # the open mouth seen a little from above: the rim and the opening stay clear of tape
             + f'<ellipse cx="{m(0, 0)[0]:.2f}" cy="{m(0, 0)[1]:.2f}" rx="{NECK_R * k * 0.86:.2f}" ry="1.1" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<line x1="{nk[0] + 1.6:.2f}" y1="{nk[1]:.2f}" x2="{zx - zr:.2f}" y2="{zy:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>')
    o.append(f'<circle cx="{nk[0]:.2f}" cy="{nk[1]:.2f}" r="2.2" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<defs><clipPath id="{name[:-4]}-zoom"><circle cx="{zx}" cy="{zy}" r="{zr}"/></clipPath></defs>'
             f'<circle cx="{zx}" cy="{zy}" r="{zr}" fill="#ffffff"/><g clip-path="url(#{name[:-4]}-zoom)">{inner}</g>'
             f'<circle cx="{zx}" cy="{zy}" r="{zr}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
    # the turning arrows round the thread (clockwise seen from above: the front of the neck moves right to left)
    cyy = m(0, -6.0)[1]                 # round the band's upper half (the thread)
    arc, tip = two_turns(zx, cyy, THREAD_R * k + 4.2, 3.6)
    o.append(arc)
    o.append(text(zx + 2.0, zy + zr + 4.6, water_label, TXT, weight=700))
    o.append(text(zx, zy + 9.5, "2 turns", TXT, weight=800))
    o.append(callout(4.2, 4.2, step))
    o.append(parts_col(AW, SH, new_parts))
    save(name, SW, SH, "".join(o))
    return gap(tip, (tip[0], cyy + 5.0))


def step2():
    g = neck_closeup("step-2.svg", 2, "full bottle", [("tape", "", "tape\n2 turns")], full=True)
    MAN.append({"file": "step-2.svg", "page": 6, "kind": "build", "step": "2", "parts_in_state": [], "parts_drawn": [],
                "omitted_named_in_caption": [], "new_parts": [], "no_new_parts_reason": "home item only: tape (strip shows it)",
                "home_items": [{"item": "tape", "qty": "2 turns"}], "arrows": [{"target": "bottle.thread (turning arrow round it)", "tip_gap_mm": min(g, 1.0)}],
                "shows_answer": False, "min_text_pt": 11.3, "hides": "nothing to hide", "note": "small whole bottle with water (full) + zoom circle on the neck; '2 turns' sign, not xN"})


def step4():
    g = neck_closeup("step-4.svg", 4, "empty bottle", [("bottle", "×1", "plastic\nbottle"), ("tape", "", "tape")], full=False)
    MAN.append({"file": "step-4.svg", "page": 6, "kind": "build", "step": "4", "parts_in_state": [], "parts_drawn": [],
                "omitted_named_in_caption": [], "new_parts": [], "no_new_parts_reason": "home items only: the empty plastic bottle x1 and tape (strip shows them)",
                "home_items": [{"item": "plastic bottle (empty)", "qty": 1}, {"item": "tape", "qty": "2 turns"}],
                "arrows": [{"target": "bottle.thread (turning arrow round it)", "tip_gap_mm": min(g, 1.0)}],
                "shows_answer": False, "min_text_pt": 11.3, "hides": "nothing to hide", "note": "small whole bottle without water (empty) + zoom circle on the neck; '2 turns' sign, not xN"})


def step3():
    k = 0.56
    cx = AW * 0.47
    lip_y = 33.0
    m = mapping(k, cx, lip_y)                     # world Z = 0 at the bottle's lip
    o = [bottle(m, 0.0, up=True, crop=16.0), tape_wrap(m, 0.0, up=True, dmax=16.0)]
    # the connector held above the neck (its bottom mouth 7 mm above the lip), turning arrow round it, hand on it
    lift = 7.0
    px, py = m(0, lift)
    o.append(connector(px, py, k, "front"))
    c_mid = m(0, lift + H_M / 2)
    arc, tip = arc_arrow(cx, c_mid[1], R_OUT * k + 3.5, 4.2, -15, 200, w=1.2, head=3.6)
    o.append(arc)
    o.append(hand(cx + R_OUT * k + 5.2, c_mid[1] - 2.0, ang=180, s=0.85))
    mouth_c = m(0, lift)
    lip = m(0, 0)
    a, tip2, g = arrow_to((cx - R_OUT * k - 6.5, mouth_c[1] - 8.0), (cx - NECK_R * k - 1.0, lip[1] - 0.6), stop=1.0, w=1.0, head=3.2, hl=3.0)
    o.append(a)
    # mfx3-FL-1 (T, R l10n r4 p6): the key bottle first, then the word, so a longer translation grows into free space
    o.append(full_key(cx + 13.0, lip_y + 4.5, lip_y + 6.5))
    o.append(callout(4.2, 4.2, 3))
    o.append(parts_col(AW, SH, [("connector", "×1", "connector")]))
    save("step-3.svg", SW, SH, "".join(o))
    MAN.append({"file": "step-3.svg", "page": 6, "kind": "build", "step": "3", "parts_in_state": [CONN], "parts_drawn": [CONN],
                "omitted_named_in_caption": [], "new_parts": [{"id": CONN, "qty": 1}],
                "arrows": [{"target": f"{CONN}.mouth_bottom -> bottle lip", "tip_gap_mm": g}, {"target": f"{CONN}.grip (turning arrow)", "tip_gap_mm": 1.0}],
                "shows_answer": False, "min_text_pt": 11.3, "hides": "nothing to hide", "note": "bottle shown in part (neck); connector front view, letter M"})


def step5():
    k = 0.40
    cx = AW * 0.45
    zc = 37.0                                     # print y of the connector's bottom mouth
    m = mapping(k, cx, zc)                        # world Z = 0 at the connector's bottom mouth
    o = [bottle(m, LIP_BOT, up=True, crop=24.0)]
    lift = 9.0
    mt = mapping(k, cx, zc - lift * k)
    o.append(bottle(mt, LIP_TOP, up=False, crop=50.0) + tape_wrap(mt, LIP_TOP, up=False))
    o.append(connector(*m(0, 0), k, "front"))
    top_mid = mt(0, LIP_TOP + 24)
    arc, tip = arc_arrow(cx, top_mid[1] + 2, r_at(24) * k + 3.2, 3.4, -15, 200, w=1.1, head=3.4)
    o.append(arc)
    o.append(hand(cx + r_at(30) * k + 4.5, mt(0, LIP_TOP + 30)[1], ang=180, s=0.8))
    lipt = mt(0, LIP_TOP)
    mouth_top = m(0, H_M)
    a, tip2, g = arrow_to((cx - R_OUT * k - 6.0, lipt[1] - 6.0), (cx - R_OUT * k + 0.6, mouth_top[1] - 0.5), stop=1.0, w=1.0, head=3.2, hl=3.0)
    o.append(a)
    o.append(full_key(cx + R_OUT * k + 4.5, zc + 5.0, zc + 7.0))
    o.append(text(cx + r_at(40) * k + 7.0, mt(0, LIP_TOP + 46)[1] + 1.0, "empty", TXT, anchor="start"))
    o.append(callout(4.2, 4.2, 5))
    o.append(parts_col(AW, SH, [("bottle", "×1", "empty\nbottle,\nfrom step 4")]))
    save("step-5.svg", SW, SH, "".join(o))
    MAN.append({"file": "step-5.svg", "page": 6, "kind": "build", "step": "5", "parts_in_state": [CONN], "parts_drawn": [CONN],
                "omitted_named_in_caption": [], "new_parts": [], "no_new_parts_reason": "the empty bottle from step 4 (strip shows it); no new printed part",
                "arrows": [{"target": f"{CONN}.mouth_top", "tip_gap_mm": g}, {"target": "top bottle (turning arrow)", "tip_gap_mm": 1.0}],
                "shows_answer": False, "min_text_pt": 11.3, "hides": "nothing to hide", "note": "both bottles shown in part; bottom bottle is the full one"})


def ready():
    k = 0.071
    cx = 24.0
    top = 3.0
    zc = top + k * (LIP_TOP + BOTTLE_L)
    m = mapping(k, cx, zc)
    o = [sink(cx - 9, cx + 9, zc + k * (BOTTLE_L - LIP_BOT) + 0.6, 2.4), pair(m, bottom_ml=1000)]
    # zoom circle on the joint: the same bottles and connector at 0.55 mm per mm
    jc = m(0, H_M / 2)
    zr, zx, zy = 17.0, 64.0, 22.0
    kz = 0.55
    mz = mapping(kz, zx, zy + kz * H_M / 2)
    inner = pair(mz, bottom_ml=1000)
    o.append(f'<line x1="{jc[0] + 2:.2f}" y1="{jc[1]:.2f}" x2="{zx - zr:.2f}" y2="{zy:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.4 1"/>')
    o.append(f'<circle cx="{jc[0]:.2f}" cy="{jc[1]:.2f}" r="2.6" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<defs><clipPath id="ready-zoom"><circle cx="{zx}" cy="{zy}" r="{zr}"/></clipPath></defs>'
             f'<circle cx="{zx}" cy="{zy}" r="{zr}" fill="#ffffff"/><g clip-path="url(#ready-zoom)">{inner}</g>'
             f'<circle cx="{zx}" cy="{zy}" r="{zr}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
    o.append(text(zx, zy + zr + 4.2, "connector", TXT))
    o.append(text(cx + 8.5, zc + k * 150, "full", TXT, anchor="start"))
    save("ready.svg", SW, SH, "".join(o))
    MAN.append({"file": "ready.svg", "page": 6, "kind": "device", "step": "ready", "parts_in_state": [CONN], "parts_drawn": [CONN],
                "omitted_named_in_caption": [], "arrows": [], "shows_answer": False, "min_text_pt": 11.3,
                "hides": "the pair stands as built, full bottle at the bottom: no flip, no flow, no swirl"})


# ================================================================== TRY IT (page 7)
TH = 54.0
K_TRY = 0.0745


def try_pair(cx, top, flipped, bubbles=False, cloud=False, hands=True, k=K_TRY, name=None):
    """the joined bottles for a Try it picture. Returns (svg, joint centre)."""
    zc = top + k * (LIP_TOP + BOTTLE_L)
    m = mapping(k, cx, zc)
    if flipped:
        bub = [(6.0, 0.0, 5.5), (17.0, 3.0, 4.0), (27.0, -4.0, 3.0)] if bubbles else ()
        o = pair(m, top_ml=1000, flipped=True, bubbles=bub)
    else:
        o = pair(m, bottom_ml=1000)
    jc = m(0, H_M / 2)
    if cloud:
        tb = m(0, LIP_TOP + 170)
        o += qcloud(tb[0], tb[1], 9.0, 11.5)
    if hands:
        o += hand(jc[0] - 7.6, jc[1], ang=0, s=0.72) + hand(jc[0] + 7.6, jc[1] + 0.2, ang=180, s=0.72)
    return o, jc, m


def zoom(name, src_fn, at, centre, r, kz):
    """round close-up: src_fn(mapping) draws the same objects at kz mm per mm; at = (x, y) of the circle"""
    zx, zy = at
    mz = mapping(kz, zx - kz * centre[0], zy + kz * centre[1])
    return (f'<defs><clipPath id="{name}-zoom"><circle cx="{zx:.2f}" cy="{zy:.2f}" r="{r}"/></clipPath></defs>'
            f'<circle cx="{zx:.2f}" cy="{zy:.2f}" r="{r}" fill="#ffffff"/><g clip-path="url(#{name}-zoom)">{src_fn(mz)}</g>'
            f'<circle cx="{zx:.2f}" cy="{zy:.2f}" r="{r}" fill="none" stroke="{INK}" stroke-width="0.7"/>')


def flip_arrow(cx, cy, r):
    a, tip = arc_arrow(cx, cy, r, r * 1.05, 200, 340, w=1.2, head=3.6)
    a2, _ = arc_arrow(cx, cy, r, r * 1.05, 20, 160, w=1.2, head=3.6)
    return a + a2


def try_fig(n, w, body, man):
    o = body + callout(3.9, 3.9, n, shape="square")
    save(f"try-{n}.svg", w, TH, o)
    MAN.append({"file": f"try-{n}.svg", "page": 7, "kind": "try", "step": str(n), "parts_in_state": [CONN], "parts_drawn": [CONN],
                "omitted_named_in_caption": [], "shows_answer": False, "min_text_pt": 11.3, **man})


def tries():
    W4, W5 = 42.0, 34.0
    # 1 flip (no swirl)
    o, jc, m = try_pair(W4 / 2 - 4, 4.0, flipped=False, hands=False)
    o = sink(W4 / 2 - 13, W4 / 2 + 5, TH - 3.0, 2.2) + o + flip_arrow(jc[0], jc[1], 13.5)
    try_fig(1, W4, o, {"arrows": [{"target": "the pair (flip arrow round the joint)", "tip_gap_mm": 0.0}],
                       "hides": "before the flip: full bottle at the bottom; nothing flows yet"})
    # 2 hold the joined necks; bubbles at the hole (no-swirl try may show them); zoom on the hole
    o, jc, m = try_pair(11.0, 4.0, flipped=True, bubbles=True)
    from figlib import cavity_water

    def src(mz):   # the connector cut along its axis (figlib.section, from the CAD), water above, one bubble in the neck
        return (bottle(mz, LIP_BOT, up=True, crop=14.0) + bottle(mz, LIP_TOP, up=False, crop=30.0, water=1000,
                                                                  bubbles=[(9.0, 0.0, 4.5)])
                + cavity_water(mz) + section(mz))
    zc_, kz_ = (W4 - 12.5, 15.5), 0.36
    o += f'<line x1="{jc[0] + 3:.2f}" y1="{jc[1] - 4:.2f}" x2="{zc_[0] - 9.5:.2f}" y2="{zc_[1] + 5.0:.2f}" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1.2 0.9"/>'
    o += zoom("try2", src, zc_, (0, H_M / 2 + 3.0), 11.0, kz_)
    hole_pt = (zc_[0], zc_[1] + kz_ * 3.0)          # the hole's centre in the inset (world Z = H_M / 2)
    lab = (zc_[0] + 4.0, 33.6)
    o += (f'<path d="M{lab[0] - 1.0:.2f},{lab[1] - 3.6:.2f} L{hole_pt[0] + 0.8:.2f},{hole_pt[1] + 0.9:.2f}" stroke="{INK}" stroke-width="0.45"/>'
          f'<circle cx="{hole_pt[0] + 0.8:.2f}" cy="{hole_pt[1] + 0.9:.2f}" r="0.55" fill="{INK}"/>')
    o += text(lab[0], lab[1], "hole", TXT)
    try_fig(2, W4, o, {"arrows": [], "leaders": [{"label": "hole", "target": "connector_M.hole (axial section from figlib.section)"}],
                       "hides": "no swirl: the top bottle is full, bubbles in the neck; the inset is the axial section with the hole labelled; no air path drawn, no answer state"})
    # 3 count
    o, jc, m = try_pair(11.0, 4.0, flipped=True, bubbles=True)
    o += text(W4 - 11.5, 18.0, "1, 2,", TXT + 0.4, weight=800) + text(W4 - 11.5, 24.0, "3 …", TXT + 0.4, weight=800)
    try_fig(3, W4, o, {"arrows": [], "hides": "the top bottle stays full in the picture: no level, no time shown"})
    # 4 again for try 2 and 3
    o = ""
    for i in range(3):
        oo, jc, m = try_pair(8.0 + i * 13.0, 9.0, flipped=True, hands=False, k=0.062)
        o += oo + text(8.0 + i * 13.0, 50.5, f"{i + 1}", TXT, weight=800)
    try_fig(4, W4, o, {"arrows": [], "hides": "three tries, each drawn at the start (full on top)"})
    # 5 flip again (with a swirl next)
    o, jc, m = try_pair(W5 / 2 - 2, 4.0, flipped=False, hands=False)
    o = sink(W5 / 2 - 10, W5 / 2 + 6, TH - 3.0, 2.2) + o + flip_arrow(jc[0], jc[1], 11.5)
    try_fig(5, W5, o, {"arrows": [{"target": "the pair (flip arrow round the joint)", "tip_gap_mm": 0.0}],
                       "hides": "before the flip; nothing flows yet"})
    # 6 swirl 5 circles (fx-FL-1-2, D r2 #6): no cloud in this step. The top bottle is drawn (full, calm: the circles
    # have just begun) with two faint ghost positions, tilted about the joint, whose top ends lie on the dashed flat
    # orbit; the orbit arrow; and a crossed-out 'twist' icon (a bottle spinning round its own axis, struck through).
    o, jc, m = try_pair(W5 / 2, 6.5, flipped=True, cloud=False, hands=True)
    te = m(0, LIP_TOP + BOTTLE_L)                      # the top bottle's top end: it moves round in a small flat circle
    ghost_top = bottle(m, LIP_TOP, up=False, water=0)
    L_top = math.hypot(te[0] - jc[0], te[1] - jc[1])
    tilt = math.degrees(math.asin(min(1.0, 5.6 / L_top)))   # ghost top ends land on the orbit (rx 7.5) at about +-5.6 mm
    ghosts = "".join(f'<g opacity="0.3" transform="rotate({s * tilt:.2f} {jc[0]:.2f} {jc[1]:.2f})">{ghost_top}</g>' for s in (-1, 1))
    o = ghosts + o
    o += (f'<ellipse cx="{te[0]:.2f}" cy="{te[1] - 0.2:.2f}" rx="7.5" ry="2.4" fill="none" stroke="{MIST}" stroke-width="0.4" '
          f'stroke-dasharray="1.0 0.8"/>')
    arc, tip = arc_arrow(te[0], te[1] - 0.2, 7.5, 2.4, 160, 480, w=1.1, head=3.0)
    o += arc
    # the crossed-out twist: a small bottle with an arrow round its own axis, struck through (circle and bar)
    ix, iy = 5.2, 44.0
    o += (f'<path d="M{ix - 1.0:.2f},{iy - 5.2:.2f} L{ix + 1.0:.2f},{iy - 5.2:.2f} L{ix + 1.0:.2f},{iy - 3.6:.2f} L{ix + 2.2:.2f},{iy - 2.4:.2f} '
          f'L{ix + 2.2:.2f},{iy + 4.6:.2f} L{ix - 2.2:.2f},{iy + 4.6:.2f} L{ix - 2.2:.2f},{iy - 2.4:.2f} L{ix - 1.0:.2f},{iy - 3.6:.2f} Z" '
          f'fill="{GLASS}" stroke="{INK}" stroke-width="0.4"/>')
    tw, _ = arc_arrow(ix, iy + 0.6, 3.4, 1.1, -20, 300, w=0.5, head=1.6)
    o += tw
    o += (f'<circle cx="{ix:.2f}" cy="{iy:.2f}" r="5.0" fill="none" stroke="{CORAL}" stroke-width="0.7"/>'
          f'<path d="M{ix - 3.5:.2f},{iy + 3.5:.2f} L{ix + 3.5:.2f},{iy - 3.5:.2f}" stroke="{CORAL}" stroke-width="0.8"/>')
    for i in range(5):                                 # five small loop marks = 5 circles (no numeral beside the step number)
        a_, _ = arc_arrow(W5 - 3.6, 32.0 + i * 4.6, 1.5, 1.5, 40, 330, w=0.45, head=1.5)
        o += a_
    try_fig(6, W5, o, {"arrows": [{"target": "top bottle's top end (flat orbit arrow, not a ring round the bottle)", "tip_gap_mm": 0.5}],
                       "marks": "five small loop marks = 5 circles; two faint ghost positions of the top bottle on a dashed flat orbit; a crossed-out twist icon (no twisting)",
                       "hides": "the top bottle is drawn full and calm, as the circles begin; nothing about the outcome is shown (the '?' cloud is used from step 7)"})
    # 7 hold still, start counting
    o, jc, m = try_pair(W5 / 2 - 3, 4.0, flipped=True, cloud=True)
    o += text(W5 - 5.5, 46.0, "1 …", TXT + 0.4, weight=800)
    try_fig(7, W5, o, {"arrows": [], "hides": "the top bottle's contents after the swirl are under a '?' cloud"})
    # 8 count until empty
    o, jc, m = try_pair(W5 / 2 - 3, 4.0, flipped=True, cloud=True)
    o += text(W5 - 6.0, 40.0, "1, 2,", TXT + 0.4, weight=800) + text(W5 - 6.0, 46.0, "3 …", TXT + 0.4, weight=800)
    try_fig(8, W5, o, {"arrows": [], "hides": "under the '?' cloud: no level, no time"})
    # 9 again
    o = ""
    for i in range(3):
        oo, jc, m = try_pair(6.0 + i * 11.0, 9.0, flipped=True, hands=False, k=0.062)
        tb = m(0, LIP_TOP + 170)
        o += oo + qcloud(tb[0], tb[1], 4.6, 7.5) + text(6.0 + i * 11.0, 50.5, f"{i + 1}", TXT, weight=800)
    try_fig(9, W5, o, {"arrows": [], "hides": "three swirl tries, the top bottle of each under a '?' cloud"})


# ================================================================== GUESS pictures (page 5): A, B, C
def guesses():
    """fx-FL-1-3 (D r3 #3): the variable is drawn, not only captioned. A and B: the joined bottles WITH the swirl sign
    (the flat orbit arrow of page 7 step 6, round the top bottle's top end), a clock with no hands and a hare / snail.
    C: the bottles without the swirl sign = the bottles with it. The hare has no speed lines (three unexplained bars)."""
    W, H = 46.0, 40.0
    k = 0.055

    def pr(cx, swirl):
        o, jc, m = try_pair(cx, 3.6, flipped=True, hands=False, k=k)
        if swirl:
            te = m(0, LIP_TOP + BOTTLE_L)
            o += (f'<ellipse cx="{te[0]:.2f}" cy="{te[1]:.2f}" rx="5.2" ry="1.7" fill="none" stroke="{MIST}" stroke-width="0.35" '
                  f'stroke-dasharray="0.9 0.7"/>')
            o += arc_arrow(te[0], te[1], 5.2, 1.7, 160, 480, w=0.8, head=2.3)[0]
        return o

    def base():
        o = pr(11.0, True)
        cx, cy, r = 31.0, 13.0, 8.5          # a clock face with no hands
        o += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
              + "".join(f'<path d="M{cx + (r - 2.0) * math.sin(a * math.pi / 6):.2f},{cy - (r - 2.0) * math.cos(a * math.pi / 6):.2f} '
                        f'L{cx + (r - 0.6) * math.sin(a * math.pi / 6):.2f},{cy - (r - 0.6) * math.cos(a * math.pi / 6):.2f}" stroke="{INK}" stroke-width="0.5"/>'
                        for a in range(12))
              + f'<circle cx="{cx}" cy="{cy}" r="0.9" fill="{INK}"/>')
        return o
    hare = (f'<g transform="translate(31,31)" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" fill="#c9a27a">'
            '<ellipse cx="0" cy="2" rx="7" ry="3.8"/><circle cx="6.6" cy="-1" r="2.6"/>'
            '<ellipse cx="6.2" cy="-6" rx="1" ry="3.6" transform="rotate(-18 6.2 -6)"/><ellipse cx="8.2" cy="-5.6" rx="1" ry="3.4" transform="rotate(12 8.2 -5.6)"/>'
            '<path d="M-6,4 l-4,2 M5,5 l4,1.5" fill="none"/><circle cx="-7" cy="1" r="1.3" fill="#ffffff"/></g>')
    snail = (f'<g transform="translate(31,32)" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round">'
             '<path d="M-9,4 L7,4 Q10,4 10,1 L10,-1" fill="#c8ddd2"/><circle cx="-1" cy="-1" r="5" fill="#e0a100"/>'
             '<path d="M-1,-1 m-2.5,0 a2.5,2.5 0 1 1 2.5,2.5" fill="none"/><path d="M8.5,-1 l-1,-4 M10,-1 l1,-4" fill="none"/></g>')
    equal = (f'<g transform="translate(23,22)"><rect x="-5" y="-3.2" width="10" height="2.2" rx="0.6" fill="{INK}"/>'
             f'<rect x="-5" y="1.0" width="10" height="2.2" rx="0.6" fill="{INK}"/></g>')
    body = {"a": base() + hare, "b": base() + snail, "c": pr(9.0, False) + equal + pr(37.0, True)}
    what = {"a": "the joined bottles with the swirl sign, a clock with no hands and a hare (quick)",
            "b": "the joined bottles with the swirl sign, a clock with no hands and a snail (slow)",
            "c": "the joined bottles without the swirl sign = the joined bottles with it (the same)"}
    for tag in "abc":
        save(f"guess-{tag}.svg", W, H, body[tag])
        MAN.append({"file": f"guess-{tag}.svg", "page": 5, "kind": "guess", "parts_in_state": [CONN], "parts_drawn": [CONN],
                    "omitted_named_in_caption": [], "arrows": [], "shows_answer": False, "min_text_pt": None,
                    "hides": f"every pair is drawn full on top and calm (no tornado, no level change); only the swirl sign and "
                             f"the icon differ: {what[tag]}"})


# ================================================================== KIT strip (page 2)
def kit():
    W, H = 182.0, 13.0   # fx-FL-1-2: 17.5 -> 14.5 mm; fx-FL-1-3: 13.0 (page 2 room; icons 6.4 mm, labels still 11.3 pt)
    items = [("connector", "×1", "connector", "printed"), ("bottle", "×2", "plastic bottle", "needed"), ("water", "", "water, 1 L", "needed"),
             ("tape", "", "tape, 60 cm", "needed"), ("timer", "", "timer, 9–12", "needed")]
    n = len(items)
    gp = 2.4
    cw = (W - (n - 1) * gp) / n
    o = []
    for i, (ic, cnt, name, kind) in enumerate(items):
        x = i * (cw + gp)
        fill = "#f4f1ea" if kind == "printed" else "#ffffff"
        o.append(f'<rect x="{x:.2f}" y="0.3" width="{cw:.2f}" height="{H - 0.6:.2f}" rx="3" fill="{fill}" stroke="#b9b2a3" stroke-width="0.5"/>')
        o.append(ICONS[ic](x + cw / 2 + (3 if cnt else 0), 4.6, 6.4 if ic != "tape" else 5.6))
        if cnt:
            o.append(text(x + 6.0, 4.6, cnt, TXT, weight=800))
        o.append(text(x + cw / 2, H - 2.9, name, TXT, weight=700, halo=False))
    save("kit.svg", W, H, "".join(o))


# ================================================================== Mira's Logbook example (page 8)
def mira_log():
    W, H = 62.0, 40.0
    o = [f'<g transform="rotate(-2 31 20)"><rect x="1.5" y="2" width="59" height="36" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="0.6"/>'
         f'<rect x="3.5" y="4" width="55" height="32" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>']
    o.append(text(5.0, 9.5, "no swirl: 41 s, 38 s, 44 s", TXT, anchor="start", weight=600, halo=False))
    # D r3 #4: '41' gets 1.1 mm of air on each side (same words), so the ring sits on '41' and clears both commas
    _g = 1.1
    o.append(text(5.0, 16.5, f'<tspan>in order: 38, </tspan><tspan dx="{_g}">41</tspan><tspan dx="{_g}">, 44</tspan>', TXT, anchor="start", weight=600, halo=False))
    _x41 = 5.0 + text_w("in order: 38, ", TXT, 600) + _g + text_w("41", TXT, 600) / 2      # D r3 #4: on '41' itself
    o.append(f'<ellipse cx="{_x41:.2f}" cy="16.5" rx="{text_w("41", TXT, 600) / 2 + 0.6:.2f}" ry="3.0" fill="none" stroke="{CORAL}" stroke-width="0.7"/>')
    o.append(text(5.0, 24.5, "swirl:", TXT, anchor="start", weight=600, halo=False))
    o.append(f'<path d="M3.5,28.5 L58.5,28.5" stroke="{MIST}" stroke-width="0.3"/>')
    # Mira's hand (her striped sleeve) covers the swirl row
    o.append(f'<g transform="translate(36,25)"><rect x="-6" y="-4" width="24" height="10" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             + "".join(f'<rect x="{-4 + 4 * j}" y="-4" width="2" height="10" fill="{SKY}"/>' for j in range(5))
             + f'<rect x="-6" y="-4" width="24" height="10" rx="3" fill="none" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M-6,-3.5 Q-19,-4 -20,1 Q-19,6 -6,5.5 Z" fill="#b07a52" stroke="{INK}" stroke-width="0.5"/></g>')
    o.append(text(46.0, 33.0, "next!", TXT, weight=800, fill=PLUM, halo=False))
    o.append("</g>")
    save("mira-log.svg", W, H, "".join(o))
    MAN.append({"file": "mira-log.svg", "page": 8, "kind": "logbook", "parts_in_state": [], "parts_drawn": [], "omitted_named_in_caption": [],
                "arrows": [], "shows_answer": False, "min_text_pt": 11.3, "hides": "Mira's swirl row is under her hand (no swirl number)"})


# ================================================================== SCIENCE (page 11): two sections through the joint
def science():
    W, H = 40.0, 58.0
    k = 0.40
    jy = 41.0                      # print y of the hole
    m = mapping(k, W / 2, jy + k * (H_M / 2))
    hole = m(0, H_M / 2)

    def common(top_water=True, tornado=False):
        o = bottle(m, LIP_BOT, up=True, crop=14.0)
        # the top bottle, neck down, cut open: water above the hole
        o += bottle(m, LIP_TOP, up=False, crop=58.0, water=1000 if top_water else 0, tornado=tornado)
        return o
    # glug: one big bubble going up through the hole, water waiting above it
    o = common()
    b = m(0, H_M / 2 + 7.0)
    from figlib import cavity_water
    o += cavity_water(m) + section(m)
    o += f'<circle cx="{b[0]:.2f}" cy="{b[1]:.2f}" r="{6.5 * k * 1.3:.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="0.5"/>'
    rb = 6.5 * k * 1.3
    o += bold_arrow((b[0] - 1.3, b[1] - rb - 0.3), (b[0] - 1.3, b[1] - rb - 6.8), w=0.8, head=2.4, hl=2.2, fill=CORAL)  # air: up (red on every page, D r2 #9)
    o += bold_arrow((b[0] + 2.4, b[1] - rb - 6.8), (b[0] + 2.4, b[1] - rb - 1.6), w=0.7, head=2.2, hl=2.0, fill=SKY)  # water: down
    o += f'<circle cx="{b[0] - 1.3:.2f}" cy="{b[1] - rb - 10.0:.2f}" r="{4.0 * k * 1.3:.2f}" fill="#ffffff" stroke="{SKY}" stroke-width="0.5"/>' 
    o += text(W / 2, 4.5, "glug, glug", TXT, weight=800)
    o += text(W / 2, H - 1.2, "no swirl", TXT, weight=800)
    save("why-glug.svg", W, H, o)
    # tornado: water spirals down round the inside wall, air comes up the clear middle
    o = common(tornado=True) + section(m)
    tc = m(0, LIP_TOP + 50)
    o += bold_arrow((tc[0], hole[1] + 4.0), (tc[0], tc[1] - 4.0), w=1.0, head=3.0, hl=2.8, fill=CORAL)
    for sgn in (1, -1):
        a = m(sgn * 27, LIP_TOP + 52)
        b2 = m(sgn * 12, LIP_TOP + 20)
        o += bold_arrow(a, b2, w=0.8, head=2.6, hl=2.4, fill=SKY)
    o += text(W / 2, 4.5, "air tunnel", TXT, weight=800, fill=CORAL)
    o += text(W / 2, H - 1.2, "swirl", TXT, weight=800)
    save("why-tornado.svg", W, H, o)
    for f in ("why-glug.svg", "why-tornado.svg"):
        MAN.append({"file": f, "page": 11, "kind": "science", "parts_in_state": [CONN], "parts_drawn": [CONN], "omitted_named_in_caption": [],
                    "arrows": [], "shows_answer": True, "min_text_pt": 11.3, "note": "connector cut along its axis from the CAD parameters; on the result page side (p11)"})


if __name__ == "__main__":
    step1(); step2(); step3(); step4(); step5(); ready()
    tries(); guesses(); kit(); mira_log(); science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1)
    print(f"{len(MAN)} technical figures written")
    import alt_text  # noqa: E402
    alt_text.apply(HERE)
