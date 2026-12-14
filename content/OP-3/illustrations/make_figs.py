#!/usr/bin/env python3
"""OP-3 technical figures (pages 2, 6, 7, 8, 9, 10, 11, 12, 15): parts tray, guess cards, parts strip, build steps 1-6,
Try it steps 7-14, the tick-again cards, Rosa's tablet, the Try this too set-ups, the parts put away, the science
diagram (page 15, after the reveal on page 13).

Every printed part is the CAD solid of experiments/OP-3/cad/op_3.py posed by op_3.posed() (figlib.R); the ▲ and M marks
are drawn where features.json puts them; arrows end on features.json points (their tip gap is written to figures.json).
Labels are >= 11 pt at print size (1 unit = 1 printed mm, figures drawn at the width the page gives them) and each label
names its part whole, with room to spare for a longer translated word. Before page 13 no figure shows a band, a stripe
or a colour seen through the catcher: the view is a "?" (answer discipline, contract.answer). Colour never carries
meaning alone: red is a triangle, green a square, blue a circle, everywhere.

Run: .venv/bin/python content/OP-3/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import (INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, GREY, PLA, PLA_CAP, RED, GREEN, BLUE, LAB, text, arrow,  # noqa: E402
                    arc_arrow, hand, eye, head_side, no_sun, qmark, zoom, save, place, tri_mark, mark_centre, X, ORC)

MAN = []
CATCHER = G.CATCHER
COL = {"white": "#ffffff", "red": RED, "green": GREEN, "blue": BLUE, "yellow": "#f2d23a"}


def gap(p, q):
    return round(math.hypot(p[0] - q[0], p[1] - q[1]), 2)


def fig(file, page, kind, step=None, state=(), drawn=(), new=(), arrows=(), hides=None, omitted=(), min_pt=11.2, **kw):
    e = {"file": file, "page": page, "kind": kind}
    if step is not None:
        e["step"] = str(step)
    e.update({"parts_in_state": list(state), "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
              "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": False,
              "min_text_pt": min_pt})
    if hides:
        e["hides"] = hides
    e.update(kw)
    MAN.append(e)


# ---------------------------------------------------------------- small shapes
def shape_mark(kind, cx, cy, r, fill, stroke=INK, sw=0.4):
    """red = triangle, green = square, blue = circle (the same shapes on the cards, the results card and page 15)"""
    if kind == "red":
        return (f'<path d="M{cx - r:.2f},{cy + r * 0.85:.2f} L{cx + r:.2f},{cy + r * 0.85:.2f} L{cx:.2f},{cy - r:.2f} Z" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    if kind == "green":
        return (f'<rect x="{cx - r * 0.85:.2f}" y="{cy - r * 0.85:.2f}" width="{r * 1.7:.2f}" height="{r * 1.7:.2f}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def phone(x, y, w, h, pic="white", side=False, brightness=False):
    """a phone seen from the front (screen showing a picture: its colour and, for red/green/blue, its shape in white)
    or from the side (side=True: a thin upright slab, screen facing right)"""
    if side:
        return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.4:.2f}" fill="#2b2f36" stroke="{INK}" stroke-width="0.4"/>'
                f'<rect x="{x + w - 0.7:.2f}" y="{y + h * 0.06:.2f}" width="0.7" height="{h * 0.88:.2f}" fill="{COL[pic]}" stroke="{INK}" stroke-width="0.2"/>')
    b = min(w, h) * 0.07
    o = (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.14:.2f}" fill="#2b2f36" stroke="{INK}" stroke-width="0.45"/>'
         f'<rect x="{x + b:.2f}" y="{y + b * 1.8:.2f}" width="{w - 2 * b:.2f}" height="{h - 3.6 * b:.2f}" rx="{b * 0.6:.2f}" fill="{COL[pic]}" stroke="{INK}" stroke-width="0.25"/>')
    if pic in ("red", "green", "blue"):
        o += shape_mark(pic, x + w / 2, y + h / 2, min(w, h) * 0.18, "none", stroke="#ffffff", sw=0.6)
    if brightness:
        cx, cy, r = x + w / 2, y + h * 0.78, min(w, h) * 0.09
        o += sun_icon(cx, cy, r)
    return o


def sun_icon(cx, cy, r, col=SUN):
    """the brightness symbol (a small sun with rays): full brightness"""
    rays = "".join(f'<path d="M{cx + r * 1.3 * math.cos(a):.2f},{cy + r * 1.3 * math.sin(a):.2f} L{cx + r * 1.9 * math.cos(a):.2f},'
                   f'{cy + r * 1.9 * math.sin(a):.2f}" stroke="{col}" stroke-width="{r * 0.35:.2f}" stroke-linecap="round"/>'
                   for a in [i * math.pi / 4 for i in range(8)])
    return rays + f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{col}" stroke="{INK}" stroke-width="0.25"/>'


def ring(p, r=3.6):
    return f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="{r:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.8"/>'


def strip(items, x, y, w, h=10.6):
    """'parts for this step' row: [(markup_fn(cx, cy), label)], side by side; returns (markup, height)"""
    o = [f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.6" fill="#f2f4f7" stroke="{MIST}" stroke-width="0.35"/>']
    if not items:
        o.append(text(x + w / 2, y + h / 2, "no new part", weight=800, halo=False))
        return "".join(o), h
    rh = 9.4
    h = rh * len(items) + 1.2
    o[0] = (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.6" fill="#f2f4f7" stroke="{MIST}" '
            f'stroke-width="0.35"/>')
    for i, (draw, label) in enumerate(items):
        cy = y + 0.6 + rh * (i + 0.5)
        o.append(draw(x + 6.0, cy))
        o.append(text(x + 13.0, cy, label, anchor="start", weight=800, halo=False))
    return "".join(o), h


def ico_part(key, s=0.15):
    def d(cx, cy):
        r = place([(key, PLA if key == "tube" else PLA_CAP, 0)], "iso", s, cx, cy + 4.0)
        return r.svg()
    return d


def ico_phone(cx, cy):
    return phone(cx - 2.6, cy - 4.4, 5.2, 8.8)


# ================================================================ page 2: parts tray
def bom():
    W, H = 182.0, 26.0
    cw = W / 4
    o = []
    for i, key in enumerate(["tube", "slit_cap", "eye_cap"]):
        cx = cw * (i + 0.5)
        r = place([(key, PLA if key == "tube" else PLA_CAP, 0)], "iso", 0.21 if key == "tube" else 0.24, cx, 19.5)
        o.append(r.svg())
        if key != "tube":
            o.append(tri_mark(r, key, scale=1.0))
        o.append(text(cx, 23.4, f"×1 {G.NAME[key]}", size=4.0, weight=800, halo=False))
    # the lens card (bought: cut from the grating glasses): cardboard border, the film, the grown-up's arrow
    cx = cw * 3.5
    cwid, chei = 20.0, 15.0
    o.append(f'<rect x="{cx - cwid / 2:.2f}" y="{2.5:.2f}" width="{cwid:.2f}" height="{chei:.2f}" rx="0.8" fill="#e9dcc3" stroke="{INK}" stroke-width="0.45"/>'
             f'<rect x="{cx - cwid / 2 + 3.5:.2f}" y="{6.0:.2f}" width="{cwid - 7:.2f}" height="{chei - 7:.2f}" fill="#e8eef6" stroke="{INK}" stroke-width="0.35"/>'
             f'<path d="M{cx - 6:.2f},4.2 L{cx + 6:.2f},4.2" stroke="{INK}" stroke-width="0.4"/>'
             f'<path d="M{cx + 6:.2f},4.2 l-1.6,-0.9 v1.8 Z" fill="{INK}"/>')
    o.append(text(cx, 23.4, f"×1 {G.NAME['lens_card']}", size=4.0, weight=800, halo=False))
    for i in range(1, 4):
        o.append(f'<path d="M{cw * i:.2f},3 V24" stroke="{GREY}" stroke-width="0.35"/>')
    save("bom.svg", W, H, "".join(o))
    fig("bom.svg", 2, "bom", state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"],
        new=[("tube", 1), ("slit_cap", 1), ("eye_cap", 1)], min_pt=round(4.0 / G.PT, 1),
        note="plus x1 lens card (bought: cut from the grating glasses; its arrow along the way the colours spread)")


# ================================================================ page 6: guess cards (choice set: 0, 1 or 3 shapes)
def guess():
    W, H = 40.0, 26.0
    sets = {"guess-none.svg": [], "guess-blue.svg": ["blue"], "guess-three.svg": ["red", "green", "blue"]}
    for name, marks in sets.items():
        o = [f'<rect x="0.4" y="0.4" width="{W - 0.8:.2f}" height="{H - 0.8:.2f}" rx="1.6" fill="#eef1f5" stroke="{MIST}" stroke-width="0.35"/>',
             f'<rect x="8" y="2.5" width="24" height="21" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>']
        xs = {1: [20], 3: [13.5, 20, 26.5]}.get(len(marks), [])
        for k, x in zip(marks, xs):
            o.append(shape_mark(k, x, 13, 2.8, COL[k]))
        save(name, W, H, "".join(o))
        fig(name, 6, "guess", state=[], drawn=[], new=[], shows_answer=False, hides="a guess card only: no band, no stripe, no view through the catcher",
            note=f"a white square with {len(marks)} shape(s): {', '.join(marks) or 'none'} (red triangle, green square, blue circle)")


# ================================================================ page 7: parts strip
def parts_strip():
    W, H = 182.0, 22.0
    o = [f'<rect x="0.3" y="0.3" width="{W - 0.6:.2f}" height="{H - 0.6:.2f}" rx="2" fill="#f2f4f7" stroke="{MIST}" stroke-width="0.35"/>']
    xs = [3, 38, 76, 127]
    for key, x in zip(["tube", "slit_cap", "eye_cap"], xs):
        r = place([(key, PLA if key == "tube" else PLA_CAP, 0)], "iso", 0.18, x + 8, 18.0)
        o.append(r.svg())
        lab = f"×1 {G.NAME[key]}"
        if key == "eye_cap":
            o.append(text(x + 18.5, 8.6, lab, anchor="start", weight=800, halo=False))
            o.append(text(x + 18.5, 14.2, f"{G.NAME['lens_card']} inside", anchor="start", weight=600, halo=False))
        else:
            o.append(text(x + 18.5, 11.0, lab, anchor="start", weight=800, halo=False))
    x = xs[3]
    o.append(phone(x + 4, 3.5, 8.5, 15) + hand(x + 8.2, 17.0, -90, 0.9))
    o.append(text(x + 16.5, 8.6, "×1 phone", anchor="start", weight=800, halo=False))
    o.append(text(x + 16.5, 14.2, "a grown-up holds it", anchor="start", weight=600, halo=False, size=3.9))
    save("parts-strip.svg", W, H, "".join(o))
    fig("parts-strip.svg", 7, "bom", state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"],
        new=[("tube", 1), ("slit_cap", 1), ("eye_cap", 1)], note="plus the phone, held by a grown-up")


# ================================================================ page 7: build steps (56 x 50 mm each)
SW, SH = 56.0, 54.0


def then_arrow(x, y):
    return arrow((x - 3.2, y), (x + 3.2, y), w=0.9, head=3.0, hl=2.6, fill=MIST)


def step1():
    o = []
    m, h = strip([(ico_part("slit_cap", 0.13), "×1 slit cap"), (ico_part("eye_cap", 0.13), "×1 eye cap")], 0.3, 0.3, SW - 0.6)
    o.append(m)
    arrows_ = []
    for key, cx in (("slit_cap", 15.0), ("eye_cap", 41.0)):
        r = place([(key, PLA_CAP, 0)], "iso", 0.36, cx, SH - 2.0)
        o.append(r.svg() + tri_mark(r, key))
        x, y, z = mark_centre(key)
        c = r.posed_pt(x, y, z)
        o.append(ring(c, 4.0))
        arrows_.append({"target": f"{key}.triangle_mark (ring)", "tip_gap_mm": 0.0})
    save("step-1.svg", SW, SH, "".join(o))
    fig("step-1.svg", 7, "build", 1, state=["slit_cap", "eye_cap"], drawn=["slit_cap", "eye_cap"],
        new=[("slit_cap", 1), ("eye_cap", 1)], arrows=arrows_,
        note="both caps side by side, the ▲ on the top of each skirt ringed (features.json triangle_mark, +y), the M beside it")


def step_cap(n, key, pull):
    o = []
    new = [(ico_part(key, 0.13), f"×1 {G.NAME[key]}")]
    if n == 2:
        new = [(ico_part("tube", 0.11), "×1 tube")] + new
    m, h = strip(new, 0.3, 0.3, SW - 0.6)
    o.append(m)
    parts = [("tube", PLA, 0)] + ([("slit_cap", PLA_CAP, 0)] if n == 3 else []) + [(key, PLA_CAP, pull)]
    r = place(parts, "iso", 0.24, SW / 2 - 6, 44.0)
    o.append(r.svg() + tri_mark(r, key, dz=pull) + (tri_mark(r, "slit_cap") if n == 3 else ""))
    # arrow along the axis, beside the tube's top edge, from the cap towards the tube's end it goes over
    yy = X.TUBE_OUT / 2 + 7
    end_z = ZEND = G.ZZ["tube_front_end"] if n == 2 else G.ZZ["tube_back_end"]
    if n == 2:
        a_from, a_to = r.posed_pt(0, yy, pull + 2), r.posed_pt(0, yy, ZEND - 3.0)
    else:
        a_from, a_to = r.posed_pt(0, yy, G.Z_RIM + pull - 6), r.posed_pt(0, yy, ZEND + 3.0)
    tgt = r.posed_pt(0, yy, ZEND + (-3.0 if n == 2 else 3.0))
    o.append(arrow(a_from, a_to, w=1.2, head=4.0, hl=3.6))
    # end state, small
    end = [("tube", PLA, 0), ("slit_cap", PLA_CAP, 0)] + ([("eye_cap", PLA_CAP, 0)] if n == 3 else [])
    r2 = place(end, "iso", 0.16, SW - 9.0, SH - 1.0)
    o.append(r2.svg())
    o.append(then_arrow(SW - 21.5, SH - 7.5))
    save(f"step-{n}.svg", SW, SH, "".join(o))
    state = ["tube", "slit_cap"] + (["eye_cap"] if n == 3 else [])
    fig(f"step-{n}.svg", 7, "build", n, state=state, drawn=state, new=([("tube", 1)] if n == 2 else []) + [(key, 1)],
        arrows=[{"target": f"tube.{'front' if n == 2 else 'back'}_end (along the axis)", "tip_gap_mm": gap(a_to, tgt)}],
        note=f"the {G.NAME[key]}'s skirt goes over the tube's {'front' if n == 2 else 'back'} end, ▲ on top; small end state "
             "after the grey arrow")


def step4():
    o = []
    m, h = strip([], 0.3, 0.3, SW - 0.6)
    o.append(m)
    r = place(CATCHER, "top", 0.5, SW / 2 - 2, SH - 4.0)
    o.append(r.svg() + tri_mark(r, "slit_cap", scale=1.3) + tri_mark(r, "eye_cap", scale=1.3))
    for key in ("slit_cap", "eye_cap"):
        f = G.FEAT[("assembly", f"{key}_triangle")]["xyz"]
        o.append(ring(r.posed_pt(*f), 3.4))
    rim = r.posed_pt(0, X.TUBE_OUT / 2, G.Z_RIM)
    o.append(text(min(rim[0] + 2.0, SW - 6.5), 14.5, "rim", weight=800))
    o.append(f'<path d="M{rim[0]:.2f},{rim[1] - 0.5:.2f} L{min(rim[0] + 1.6, SW - 7.5):.2f},17.2" stroke="{INK}" stroke-width="0.4"/>')
    save("step-4.svg", SW, SH, "".join(o))
    fig("step-4.svg", 7, "build", 4, state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        no_new_parts_reason="a check: nothing is fitted",
        arrows=[{"target": "assembly.slit_cap_triangle (ring)", "tip_gap_mm": 0.0},
                {"target": "assembly.eye_cap_triangle (ring)", "tip_gap_mm": 0.0}],
        note="the catcher seen from above: both ▲ on the top face, side by side, apexes towards the rim; M beside each")


def step5():
    o = []
    m, h = strip([], 0.3, 0.3, SW - 0.6)
    o.append(m)
    # a window with the curtain drawn across it
    o.append(f'<rect x="4" y="15" width="22" height="28" fill="#cfe6f5" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M3,14 H27" stroke="{INK}" stroke-width="0.9"/>'
             f'<path d="M4,14.5 Q6,29 4.5,43 H15 Q13,29 15,14.5 Z M15,14.5 Q17,29 15,43 H26 Q24,29 26,14.5 Z" fill="{PLUM}" stroke="{INK}" stroke-width="0.45"/>')
    o.append(arrow((5, 47.5), (13.6, 47.5), w=0.9, head=3.2, hl=2.8) + arrow((25, 47.5), (16.4, 47.5), w=0.9, head=3.2, hl=2.8))
    # a ceiling lamp, off (dark bulb, a crossed-out ray)
    o.append(f'<path d="M42,11 V18" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M35,24 Q42,15 49,24 Z" fill="#c9ced4" stroke="{INK}" stroke-width="0.5"/>'
             f'<circle cx="42" cy="25.5" r="2.4" fill="#59636e" stroke="{INK}" stroke-width="0.4"/>'
             f'<circle cx="42" cy="34" r="5" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
             f'<path d="M42,30.4 V33.2 M39.2,31.4 a4,4 0 1 0 5.6,0" fill="none" stroke="{INK}" stroke-width="0.7" stroke-linecap="round"/>')
    save("step-5.svg", SW, SH, "".join(o))
    fig("step-5.svg", 7, "build", 5, state=[], drawn=[], new=[], no_new_parts_reason="the room is dimmed",
        arrows=[{"target": "the curtains' meeting edge (they close)", "tip_gap_mm": 0.0}],
        note="a window with the curtain drawn; a ceiling lamp with the off symbol")


def step6():
    o = []
    m, h = strip([], 0.3, 0.3, SW - 0.6)
    o.append(m)
    o.append(phone(19, 13, 18, 33, "white", brightness=True))
    o.append(hand(17.5, 36, 0, 1.4))
    o.append(text(46, 26, "full", weight=800))
    o.append(f'<path d="M40,30 h12" stroke="{GREY}" stroke-width="1.6" stroke-linecap="round"/><path d="M40,30 h12" stroke="{SUN}" stroke-width="1.0" stroke-linecap="round"/>')
    o.append(arrow((40, 35), (52, 35), w=0.9, head=3.2, hl=2.8))
    save("step-6.svg", SW, SH, "".join(o))
    fig("step-6.svg", 7, "build", 6, state=[], drawn=[], new=[], no_new_parts_reason="the grown-up shows the white picture",
        arrows=[{"target": "the brightness bar's full end", "tip_gap_mm": 0.0}],
        note="a grown-up's hand (cut at the wrist) holds the phone with the white picture; the brightness symbol at full")


# ================================================================ page 8: Try it 1 (56 x 40 mm)
TW, TH = 56.0, 40.0


def side_catcher(s, slit_x, axis_y):
    """the whole catcher from the side ('front' view: ▲ on top, slit cap at the left), the slit at (slit_x, axis_y)"""
    r = G.R(CATCHER, "front", s, G.lie_pt(0, 0, 0), slit_x, axis_y)
    return r


def try7():
    o = []
    s = 0.36
    ay = 16.0
    sx = 24.0
    r = side_catcher(s, sx, ay)
    o.append(r.svg())
    scr = r.posed_pt(0, 0, G.ZZ["screen"])
    ph_w, ph_h = 2.6, 26.0
    o.append(phone(scr[0] - ph_w, ay - ph_h / 2, ph_w, ph_h, "white", side=True))
    o.append(hand(scr[0] - 1.6, ay + ph_h / 2 - 1.5, -90, 1.0))
    # dimension: the screen's middle to the slit, about 5 cm
    slit = r.posed_pt(0, 0, 0)
    y = ay + 13.0
    o.append(f'<path d="M{scr[0]:.2f},{y:.2f} H{slit[0]:.2f} M{scr[0]:.2f},{y - 1.6:.2f} v3.2 M{slit[0]:.2f},{y - 1.6:.2f} v3.2" stroke="{INK}" stroke-width="0.4"/>'
             f'<path d="M{scr[0]:.2f},{ay:.2f} H{slit[0]:.2f}" stroke="{MIST}" stroke-width="0.35" stroke-dasharray="1 0.8"/>')
    o.append(text((scr[0] + slit[0]) / 2 + 1.0, y + 3.6, f"about {ORC['slit_to_screen']:g} cm", weight=800))
    save("try-7.svg", TW, TH, "".join(o))
    fig("try-7.svg", 8, "try", 7, state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        arrows=[{"target": "assembly.screen to assembly.slit (dimension)", "tip_gap_mm": gap(scr, r.posed_pt(0, 0, -50))}],
        hides="no view through the catcher", note="side view, the phone upright in a grown-up's hand, its middle on the axis")


def try8():
    o = []
    s = 0.19
    ay = 19.0
    r = side_catcher(s, 11.5, ay)
    o.append(r.svg())
    scr = r.posed_pt(0, 0, G.ZZ["screen"])
    o.append(phone(scr[0] - 1.8, ay - 8, 1.8, 16, "white", side=True))
    rim = r.posed_pt(0, 0, G.Z_RIM)
    ey = r.posed_pt(0, 0, G.ZZ["pupil_hand_away"])
    o.append(head_side(ey[0], ey[1], s=0.6, face="left"))
    o.append(f'<path d="M{rim[0] + 0.6:.2f},{ay:.2f} H{ey[0] - 2.4:.2f}" stroke="{CORAL}" stroke-width="0.5" stroke-dasharray="1.2 0.9"/>')
    # a hand laid flat in the gap: a hand away
    o.append(hand((rim[0] + ey[0]) / 2 - 1.0, ay + 10.0, 0, 1.6))
    o.append(f'<path d="M{rim[0]:.2f},{ay + 16:.2f} H{ey[0] - 2:.2f} M{rim[0]:.2f},{ay + 14.5:.2f} v3 M{ey[0] - 2:.2f},{ay + 14.5:.2f} v3" stroke="{INK}" stroke-width="0.4"/>')
    o.append(qmark(r.posed_pt(0, X.TUBE_OUT / 2, 66)[0], 5.0, size=7.0))
    save("try-8.svg", TW, TH, "".join(o))
    fig("try-8.svg", 8, "try", 8, state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        arrows=[{"target": "assembly.eye_hand_away (the eye)", "tip_gap_mm": 0.0}],
        hides="the view is a question mark: no line, no band", note="the eye a hand (oracle hand_away) behind the rim; a dashed sight line")


def try9():
    o = [f'<path d="M6,6 h22 a3,3 0 0 1 3,3 v12 a3,3 0 0 1 -3,3 h-12 l-5,5 v-5 h-5 a3,3 0 0 1 -3,-3 v-12 a3,3 0 0 1 3,-3 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>',
         qmark(17, 15, size=9.0)]
    # a pencil
    o.append(f'<g transform="translate(44,22) rotate(-35)"><rect x="-3" y="-14" width="6" height="22" fill="{SUN}" stroke="{INK}" stroke-width="0.45"/>'
             f'<path d="M-3,8 L0,14 L3,8 Z" fill="#f2d6a8" stroke="{INK}" stroke-width="0.45"/><path d="M-0.8,12.4 L0,14 L0.8,12.4 Z" fill="{INK}"/>'
             f'<rect x="-3" y="-17" width="6" height="3" fill="{CORAL}" stroke="{INK}" stroke-width="0.45"/></g>')
    save("try-9.svg", TW, TH, "".join(o))
    fig("try-9.svg", 8, "try", 9, state=[], drawn=[], new=[], hides="a speech bubble with a question mark: no result shown")


# ================================================================ page 9: Try it 2 (33.6 x 26 mm)
def try_pic(n, pic):
    W, H = 33.6, 26.0
    o = []
    s = 0.12
    ay = 15.0
    r = side_catcher(s, 11.5, ay)
    scr = r.posed_pt(0, 0, G.ZZ["screen"])
    o.append(phone(scr[0] - 3.4, ay - 7.5, 3.4, 15, pic))
    o.append(hand(scr[0] - 1.7, ay + 6.5, -90, 0.75))
    o.append(r.svg())
    ey = r.posed_pt(0, 0, G.ZZ["pupil"])
    o.append(head_side(ey[0] + 0.6, ey[1], s=0.5, face="left"))
    o.append(qmark(r.posed_pt(0, X.TUBE_OUT / 2, 50)[0], 4.0, size=6.0))
    save(f"try-{n}.svg", W, H, "".join(o))
    fig(f"try-{n}.svg", 9, "try", n, state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        hides="the view through the catcher is a question mark; the phone shows the picture (the variable), never a band",
        note=f"the {pic} picture on the phone in a grown-up's hand, the eye at the rim")


def try14():
    W, H = 33.6, 26.0
    o = [f'<rect x="2" y="3" width="24" height="20" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>']
    for i in range(4):
        o.append(f'<path d="M2,{3 + 5 * (i + 1):.2f} H26" stroke="{GREY}" stroke-width="0.3"/>')
    o.append(f'<path d="M18,3 V23" stroke="{GREY}" stroke-width="0.3"/>')
    o.append(text(22, 15.5, "yes", size=3.9, weight=700, halo=False))
    o.append(f'<ellipse cx="22" cy="15.5" rx="4.2" ry="2.6" fill="none" stroke="{CORAL}" stroke-width="0.6"/>')
    o.append(f'<g transform="translate(29,15) rotate(25)"><rect x="-1.6" y="-9" width="3.2" height="12" fill="{SUN}" stroke="{INK}" stroke-width="0.35"/>'
             f'<path d="M-1.6,3 L0,6.4 L1.6,3 Z" fill="#f2d6a8" stroke="{INK}" stroke-width="0.35"/></g>')
    save("try-14.svg", W, H, "".join(o))
    fig("try-14.svg", 9, "try", 14, state=[], drawn=[], new=[], hides="the card is empty: no tick in any place",
        note="a pencil circling yes on an empty card")


def tick_cards():
    W, H = 182.0, 18.0
    o = []
    sets = [("A", []), ("B", ["blue"]), ("C", ["red", "green", "blue"])]
    for i, (L, marks) in enumerate(sets):
        x = 14 + i * 58
        o.append(f'<rect x="{x:.2f}" y="4" width="8" height="8" rx="0.8" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        o.append(text(x + 13, 8, L, size=4.6, weight=900, halo=False))
        o.append(f'<rect x="{x + 18:.2f}" y="1.5" width="18" height="15" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        xs = {1: [x + 27], 3: [x + 22, x + 27, x + 32]}.get(len(marks), [])
        for k, xx in zip(marks, xs):
            o.append(shape_mark(k, xx, 9, 2.0, COL[k], sw=0.3))
    save("tick-cards.svg", W, H, "".join(o))
    fig("tick-cards.svg", 9, "guess", state=[], drawn=[], new=[], hides="the guess cards only: no band, no stripe", note="tick boxes A, B, C with the Guess first! cards; no band")


# ================================================================ page 10: Rosa's tablet (the set-up of panel 3)
def rosa_tablet():
    W, H = 182.0, 44.0
    o = [f'<rect x="38" y="4" width="54" height="36" rx="3" fill="#2b2f36" stroke="{INK}" stroke-width="0.6"/>',
         f'<rect x="41" y="7" width="48" height="30" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>']
    inner = f'<rect x="-20" y="-20" width="40" height="40" fill="#111"/>'
    for row in range(-3, 4):
        for col in range(-4, 4):
            for j, k in enumerate(("red", "green", "blue")):
                cx = col * 5.2 + j * 1.6 - 1.6 + (row % 2) * 0.0
                inner += f'<rect x="{cx - 0.55:.2f}" y="{row * 5.2 - 1.8:.2f}" width="1.1" height="3.6" rx="0.3" fill="{COL[k]}"/>'
    o.append(zoom(128, 22, 17, inner, 70, 22))
    save("rosa-tablet.svg", W, H, "".join(o))
    fig("rosa-tablet.svg", 10, "science", state=[], drawn=[], new=[], hides="the set-up only (panel 3): the dots, no band",
        note="Rosa's tablet with its plain white screen, and a round close-up of tiny red, green and blue dots, no white ones")


# ================================================================ page 11: Try this too, the two light set-ups
def light_setups():
    W, H = 182.0, 40.0
    o = []
    # torch: paper on the table, the phone torch shining down from the side, the catcher pointed at the paper
    o.append(f'<rect x="2" y="2" width="86" height="36" rx="2" fill="#f7f8fa" stroke="{MIST}" stroke-width="0.35"/>')
    o.append(f'<path d="M6,32 H84" stroke="{INK}" stroke-width="0.6"/><path d="M14,31.4 L40,31.4" stroke="{INK}" stroke-width="1.2"/>'
             f'<path d="M14,31 H40" stroke="#ffffff" stroke-width="0.6"/>')
    o.append(f'<path d="M10,12 L16,30.5 L36,30.5 Z" fill="#fff3b0" opacity="0.8"/>')
    o.append(f'<g transform="translate(6,6) rotate(-30)">' + phone(0, 0, 4, 9, "white", side=True) + '</g>')
    o.append(hand(7.5, 13.5, -120, 0.9))
    r = place(CATCHER, "front", 0.26, 62, 26.0)
    o.append(r.svg())
    sl = r.posed_pt(0, 0, 0)
    o.append(f'<path d="M{sl[0]:.2f},{sl[1]:.2f} L32,30.6" stroke="{CORAL}" stroke-width="0.45" stroke-dasharray="1.2 0.9"/>')
    o.append(text(62, 6.5, "torch", weight=800))
    # window: daylight on the paper held by a grown-up's hand beside the window (no patch of sun)
    o.append(f'<rect x="94" y="2" width="86" height="36" rx="2" fill="#f7f8fa" stroke="{MIST}" stroke-width="0.35"/>')
    o.append(f'<rect x="98" y="6" width="18" height="26" fill="#cfe6f5" stroke="{INK}" stroke-width="0.5"/><path d="M107,6 V32 M98,19 H116" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<rect x="124" y="10" width="14" height="18" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>' + hand(131, 29.5, -90, 1.0))
    r2 = place(CATCHER, "front", 0.26, 160, 26.0)
    o.append(r2.svg())
    sl2 = r2.posed_pt(0, 0, 0)
    o.append(f'<path d="M{sl2[0]:.2f},{sl2[1]:.2f} L138.4,{sl2[1]:.2f}" stroke="{CORAL}" stroke-width="0.45" stroke-dasharray="1.2 0.9"/>')
    o.append(text(160, 6.5, "daylight", weight=800))
    save("light-setups.svg", W, H, "".join(o))
    fig("light-setups.svg", 11, "try", state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        hides="no view through the catcher", note="left: the torch on white paper from the side; right: the paper held in daylight beside the window")


# ================================================================ page 12: the parts put away
def put_away():
    W, H = 182.0, 70.0
    o = []
    r = place([("slit_cap", PLA_CAP, -30), ("tube", PLA, 0), ("eye_cap", PLA_CAP, 30)], "iso", 0.42, 60, 56.0)
    o.append(r.svg())
    # a yoghurt pot
    px = 140
    o.append(f'<path d="M{px - 20},18 L{px - 16},62 H{px + 16} L{px + 20},18 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
             f'<ellipse cx="{px}" cy="18" rx="20" ry="4" fill="#eef1f5" stroke="{INK}" stroke-width="0.7"/>')
    o.append(arrow((100, 36), (116, 36), w=1.2, head=4.0, hl=3.6))
    o.append(f'<path d="M0,66 H182" stroke="{GREY}" stroke-width="0.5"/>')
    save("put-away.svg", W, H, "".join(o))
    fig("put-away.svg", 12, "device", state=["tube", "slit_cap", "eye_cap"], drawn=["tube", "slit_cap", "eye_cap"], new=[],
        hides="the catcher from outside only: no view through it",
        note="the caps off the tube (the lens card stays taped inside the eye cap), the parts go into a yoghurt pot")


# ================================================================ page 15: the science (after the reveal)
def why():
    W, H = 84.0, 60.0
    ev = ORC["evidence"]
    x0, x1 = 19.0, 82.0
    X_ = lambda f: x0 + (x1 - x0) * f
    o = []
    # the white picture's band, beside the line
    y = 10.0
    o.append(text(1.5, y, "white", size=4.7, anchor="start", weight=800))
    o.append(f'<path d="M{x0 - 1:.2f},{y - 5:.2f} V{y + 5:.2f}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="{X_(0.02):.2f}" y="{y - 4:.2f}" width="{(x1 - x0) * 0.96:.2f}" height="8" fill="#20242b" stroke="{INK}" stroke-width="0.35"/>')
    for k in ("blue", "green", "red"):
        f = ev[f"place_{k}"]
        o.append(f'<rect x="{X_(f) - 4.5:.2f}" y="{y - 4:.2f}" width="9" height="8" fill="{COL[k]}" stroke="{INK}" stroke-width="0.3"/>')
        o.append(shape_mark(k, X_(f), y, 1.9, "none", stroke="#ffffff", sw=0.5))
    for k, yy in (("blue", 24.0), ("green", 35.0), ("red", 46.0)):
        f = ev[f"place_{k}"]
        o.append(text(1.5, yy, k, size=4.7, anchor="start", weight=800))
        o.append(f'<path d="M{x0 - 1:.2f},{yy - 4:.2f} V{yy + 4:.2f}" stroke="{INK}" stroke-width="1.4"/>')
        o.append(f'<rect x="{X_(f) - 3.5:.2f}" y="{yy - 3.5:.2f}" width="7" height="7" fill="{COL[k]}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(shape_mark(k, X_(f), yy, 1.9, "none", stroke="#ffffff", sw=0.5))
        o.append(f'<path d="M{X_(f):.2f},{yy - 4:.2f} V{y + 4.5:.2f}" stroke="{MIST}" stroke-width="0.4" stroke-dasharray="1.2 0.9"/>')
    for lab, f in (("near end", 0.1), ("middle", 0.45), ("far end", 0.82)):
        o.append(text(X_(f), 56.0, lab, size=4.7, weight=700))
    save("why.svg", W, H, "".join(o))
    fig("why.svg", 15, "science", state=[], drawn=[], new=[], shows_answer=True,
        note="after the reveal (page 13): the white picture's band beside the line, and the red, green and blue stripes each "
             "under its own place (oracle evidence place_blue/green/red), dashed lines to the band")


def _band_cols(n):
    """blue near the line to red far (the screen's band: blue, cyan-green, green, yellow, red)"""
    stops = [(0.0, (47, 95, 208)), (0.3, (46, 155, 120)), (0.45, (46, 155, 79)), (0.65, (225, 200, 60)), (0.82, (214, 58, 47)), (1.0, (180, 40, 40))]
    out = []
    for i in range(n):
        t = i / (n - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                u = (t - a) / (b - a)
                c = tuple(int(ca[j] + (cb[j] - ca[j]) * u) for j in range(3))
                out.append("#%02x%02x%02x" % c)
                break
    return out


if __name__ == "__main__":
    bom()
    guess()
    parts_strip()
    step1()
    step_cap(2, "slit_cap", -26.0)
    step_cap(3, "eye_cap", 26.0)
    step4()
    step5()
    step6()
    try7()
    try8()
    try9()
    for n, pic in ((10, "white"), (11, "red"), (12, "green"), (13, "blue")):
        try_pic(n, pic)
    try14()
    tick_cards()
    rosa_tablet()
    light_setups()
    put_away()
    why()
    json.dump(MAN, open(G.F("figures.json"), "w"), indent=1, ensure_ascii=False)
    try:
        import alt_text
        alt_text.apply()
    except ImportError:
        pass
    print(f"{len(MAN)} figures written")
