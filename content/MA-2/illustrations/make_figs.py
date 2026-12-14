#!/usr/bin/env python3
"""MA-2 technical figures (pages 5-8 and 11) from the as-built meshes (cadfig.py), and the figure manifest
figures.json (stage-3 brief, rules for technical figures). Every printed part is the mesh's top view, posed by the
CAD's posing rule; every arrow, zoom and label is placed on a point from cad/features.json or computed from the pose.

Answer discipline (contract.answer.instruction_pages_may_show): before page 9 no figure shows a pattern; the paper's
middle is empty or under a sheet with a '?'; the try-it-first figure shows only a short broken line near the start
triangle; zooms show at most the first millimetres of line.

Run: .venv/bin/python content/MA-2/illustrations/make_figs.py
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cadfig import *  # noqa: F401,F403,E402
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
MANIFEST = []
PX = 25.4 / 72


def save(name, w, h, body, title):
    s = svg(w, h, body, title)
    pre = re.sub(r"\W", "", name.replace(".svg", ""))
    s = re.sub(r'id="z(\d+)"', lambda m: f'id="{pre}z{m.group(1)}"', s)
    s = re.sub(r'url\(#z(\d+)\)', lambda m: f'url(#{pre}z{m.group(1)})', s)
    open(F(name), "w").write(s)


def man(file, page, kind, step=None, state=(), drawn=(), omitted=(), new=(), arrows=(), shows_answer=False, hides=None,
        min_pt=LAB / PX, **kw):
    e = {"file": file, "page": page, "kind": kind}
    if step is not None:
        e["step"] = str(step)
    e.update({"parts_in_state": list(state), "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
              "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": shows_answer,
              "min_text_pt": round(min_pt, 1)})
    if hides:
        e["hides"] = hides
    e.update(kw)
    MANIFEST.append(e)


def gap(tip, target):
    return round(math.hypot(tip[0] - target[0], tip[1] - target[1]), 2)


# ---------------------------------------------------------------- parts strip ("parts for this step")
def icon(key, cx, cy, size):
    """a printed part drawn whole, fitted into a size x size box centred at (cx, cy)"""
    P = C.Part(key)
    b = P.base.bounds
    s = size / max(b[2] - b[0], b[3] - b[1])
    v = View(s, cx - s * (b[0] + b[2]) / 2, cy + s * (b[1] + b[3]) / 2)
    return draw_part(v, key, lw=0.4)


def icon_paper(cx, cy, size):
    w, h = size * 0.62, size * 0.86
    return (f'<rect x="{cx - w / 2 + 1:.2f}" y="{cy - h / 2 + 1:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{MIST}" opacity="0.25"/>'
            f'<rect x="{cx - w / 2:.2f}" y="{cy - h / 2:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{SHEET}" stroke="{INK}" stroke-width="0.4"/>')


def icon_marker(cx, cy, size):
    return marker((cx - size * 0.18, cy + size * 0.42), lean=(0.42, 0.9), L=size * 0.72, W=size * 0.2)


def icon_tape(cx, cy, size):
    o = (f'<circle cx="{cx - size * 0.12:.2f}" cy="{cy:.2f}" r="{size * 0.3:.2f}" fill="#f3e6b0" stroke="{INK}" stroke-width="0.4"/>'
         f'<circle cx="{cx - size * 0.12:.2f}" cy="{cy:.2f}" r="{size * 0.16:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
         f'<path d="M{cx - size * 0.12:.2f},{cy + size * 0.3:.2f} L{cx + size * 0.42:.2f},{cy + size * 0.3:.2f} L{cx + size * 0.42:.2f},{cy + size * 0.12:.2f} '
         f'L{cx + size * 0.08:.2f},{cy + size * 0.12:.2f}" fill="#f3e6b0" stroke="{INK}" stroke-width="0.4"/>')
    return o


ICONS = {"paper": icon_paper, "marker": icon_marker, "tape": icon_tape}


def strip(x0, w, h, items):
    """vertical 'parts for this step' strip at x0 (figure mm): [(key, label, qty)]"""
    o = [f'<rect x="{x0:.2f}" y="0.4" width="{w:.2f}" height="{h - 0.8:.2f}" rx="2" fill="#fff6dc" stroke="{INK}" stroke-width="0.4"/>',
         text(x0 + w / 2, 5.0, "new", size=LAB, weight=800, colour=MIST)]
    n = len(items)
    slot = (h - 7.0) / n
    for i, (key, label, qty) in enumerate(items):
        cy = 7.0 + slot * i + slot * 0.38
        sz = min(slot * 0.55, w * 0.8)
        o.append(ICONS[key](x0 + w / 2, cy, sz) if key in ICONS else icon(key, x0 + w / 2, cy, sz))
        o.append(text(x0 + w / 2, cy + sz / 2 + 4.6, f"{label} ×{qty}", size=LAB))
    return "".join(o)


SW, SH = 88.0, 46.0          # step figure, print mm (step-grid cell)
PICW = 58.0                  # picture part of a step figure; the strip takes the rest
STRIP_X = PICW + 1.5


def ring_view(scale, cx, cy):
    return View(scale, cx, cy)


def paper_ring(v, wheel=None, t=0.0, tape=False, ring=True, paper=True, sheet_box=(-105, -148, 105, 148)):
    o = ""
    if paper:
        o += sheet(v, *sheet_box)
    if ring:
        o += draw_part(v, "ring")
    if tape:
        for (x, y) in TABS:
            o += tape_strip(v, x * 1.05, y * 1.05, math.degrees(math.atan2(y, x)) + 90, L=26, W=19)
    if wheel:
        o += draw_wheel_at(v, wheel, t)
    return o


def clip(w, h, body, cid):
    return (f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="2"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{body}</g><rect x="0.2" y="0.2" width="{w - 0.4:.2f}" height="{h - 0.4:.2f}" rx="2" fill="none" stroke="{MIST}" stroke-width="0.35"/>')


def table_bg(w, h):
    return f'<rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" fill="#e8dcc6"/>'


# ================================================================ page 5: guess pictures (no pattern in any)
def guesses():
    H = 22.0
    s = (H - 2) / 51.2                     # one scale for both wheels: their real sizes compare
    for key, name in (("wheel_24", "guess-w24.svg"), ("wheel_18", "guess-w18.svg")):
        W = 30.0
        v = View(s, W / 2, H / 2)
        save(name, W, H, draw_part(v, key), f"{NAME[key]} alone, seen from above (no pattern drawn)")
        man(name, 5, "guess", drawn=[key], state=[key], hides="no pattern is drawn; only the wheel")
    W = 46.0
    b = draw_part(View(s, 12.0, H / 2), "wheel_24") + text(26.5, H / 2 + 3.2, "=", size=9, weight=800) + draw_part(View(s, 37.0, H / 2), "wheel_18")
    save("guess-both.svg", W, H, b, "wheel 24 and wheel 18 side by side with an equals sign (no pattern drawn)")
    man("guess-both.svg", 5, "guess", drawn=["wheel_24", "wheel_18"], state=["wheel_24", "wheel_18"], hides="no pattern is drawn; only the two wheels")


# ================================================================ page 6: parts strip and build steps
def parts6():
    W, H = 182.0, 25.0
    items = [("ring", "ring", "×1"), ("wheel_24", "wheel 24", "×1"), ("marker", "marker", "×1"), ("tape", "tape", "×4 strips"), ("paper", "paper", "×1 sheet")]
    o = [text(0.5, 4.2, "Parts for the build:", size=LAB, anchor="start", weight=800)]
    xs = [17, 52, 89, 120, 154]
    for (key, lab, q), x in zip(items, xs):
        sz = 15.0
        o.append(ICONS[key](x - 9, 15.5, sz) if key in ICONS else icon(key, x - 9, 15.5, sz))
        o.append(text(x, 14.6, lab, size=LAB, anchor="start"))
        o.append(text(x, 19.6, q, size=LAB, anchor="start", weight=800))
    save("parts6.svg", W, H, "".join(o), "Parts for the build: ring x1, wheel 24 x1, marker x1, tape x4 strips, paper x1 sheet")
    man("parts6.svg", 6, "bom", state=["ring", "wheel_24"], drawn=["ring", "wheel_24"], household=["marker", "tape", "paper"],
        hides="parts only, no pattern")


def step_canvas(name, pic, strip_items, title):
    body = clip(PICW, SH, pic, name.replace(".svg", "").replace("-", "") + "c") + strip(STRIP_X, SW - STRIP_X - 0.4, SH, strip_items)
    save(name, SW, SH, body, title)


def steps():
    # ---- step 1: one sheet of paper laid flat on the table (whole sheet visible)
    s1 = 0.135
    v = View(s1, PICW / 2, SH / 2 + 1.5)
    pic = table_bg(PICW, SH) + f'<rect x="{PICW / 2 - 105 * s1 + 1.2:.2f}" y="{SH / 2 + 1.5 - 148 * s1 + 1.2:.2f}" width="{210 * s1:.2f}" height="{297 * s1:.2f}" fill="{MIST}" opacity="0.3"/>' + sheet(v, -105, -148, 105, 148, lw=0.5)
    tip = v.pt(-105, 60)
    pic += arrow(tip[0] - 14, tip[1] - 6, tip[0] - 0.6, tip[1] - 0.2, w=1.0, hs=3.0)
    step_canvas("step-1.svg", pic, [("paper", "paper", 1)], "Step 1: one sheet of paper lies flat on the table.")
    man("step-1.svg", 6, "build", 1, state=["paper"], drawn=["paper"], new=[("paper", 1)],
        arrows=[{"target": "paper.edge", "tip_gap_mm": gap((tip[0] - 0.6, tip[1] - 0.2), tip)}], hides="nothing drawn on the paper")

    # ---- the ring views (pictures 2-5): the paper fills the picture, the ring centred
    s = 0.255
    cx, cy = PICW / 2, SH / 2 + 2.5
    v = View(s, cx, cy)
    # step 2: ring on the paper, triangle at the top; arrow down onto the ring from outside; label the triangle
    pic = table_bg(PICW, SH) + paper_ring(v)
    t = v.pt(*TRI_C)
    tip2 = v.pt(-79 * 0.72, -79 * 0.72)
    pic += arrow(3.0, SH - 2.5, tip2[0] - 0.4, tip2[1] + 0.4, w=1.0, hs=3.0)
    zc = (PICW - 10.5, 9.8)
    zv = View(1.0, zc[0] - TRI_C[0] * 1.0, zc[1] + TRI_C[1] * 1.0 + 1.5)
    pic += zoom(zc[0], zc[1], 8.6, sheet(zv, -40, 60, 40, 100) + draw_part(zv, "ring", lw=0.5), src=(t[0] + 1.2, t[1]))
    step_canvas("step-2.svg", pic, [("ring", "ring", 1)], "Step 2: the ring lies on the paper with its start triangle at the top (close-up of the triangle).")
    man("step-2.svg", 6, "build", 2, state=["paper", "ring"], drawn=["paper", "ring"], new=[("ring", 1)],
        arrows=[{"target": "ring.outer wall (lower left)", "tip_gap_mm": gap((tip2[0] - 0.4, tip2[1] + 0.4), tip2)}],
        hides="the paper's middle is empty", zoom="start triangle")

    # step 3: tape strips over the four tabs; arrow on the top-right tab
    pic = table_bg(PICW, SH) + paper_ring(v, tape=True)
    tab = v.pt(TABS[0][0] * 1.05, TABS[0][1] * 1.05)
    pic += hand(tab[0] + 3.2, tab[1] + 1.2, s=0.62, ang=-35, press=True)
    pic += arrow(tab[0] - 9.5, tab[1] - 7.0, tab[0] - 1.6, tab[1] - 0.6, w=1.0, hs=3.0)
    step_canvas("step-3.svg", pic, [("tape", "tape", 4)], "Step 3: one strip of tape over each of the four tabs; a hand presses the last strip down.")
    man("step-3.svg", 6, "build", 3, state=["paper", "ring", "tape"], drawn=["paper", "ring", "tape"], new=[("tape", 4)],
        arrows=[{"target": "ring.tape tab 1", "tip_gap_mm": gap((tab[0] - 1.6, tab[1] - 0.6), tab)}], hides="the paper's middle is empty")

    # step 4: wheel 24 in the ring at the start pose, its arrow at the triangle (close-up)
    pic = table_bg(PICW, SH) + paper_ring(v, wheel="wheel_24", tape=True)
    wc = v.pt(*pose("wheel_24")[:2])
    pic += arrow(wc[0] - 16, wc[1] + 17, wc[0] - 4.6, wc[1] + 4.6, w=1.0, hs=3.0)
    zv = View(1.05, zc[0] - TRI_TIP[0] * 1.05, zc[1] + (TRI_TIP[1] - 3) * 1.05)
    pic += zoom(zc[0], zc[1], 8.6, sheet(zv, -40, 30, 40, 100) + draw_part(zv, "ring", lw=0.5) + draw_wheel_at(zv, "wheel_24", lw=0.5), src=(v.pt(*TRI_TIP)[0] + 1.2, v.pt(*TRI_TIP)[1]))
    step_canvas("step-4.svg", pic, [("wheel_24", "wheel 24", 1)], "Step 4: wheel 24 sits in the ring; close-up: its arrow points at the start triangle.")
    man("step-4.svg", 6, "build", 4, state=["paper", "ring", "tape", "wheel_24"], drawn=["paper", "ring", "tape", "wheel_24"], new=[("wheel_24", 1)],
        arrows=[{"target": "wheel_24.centre", "tip_gap_mm": round(4.6 * math.sqrt(2) - 51.2 * s / 2, 2) if 4.6 * math.sqrt(2) > 51.2 * s / 2 else 0.0}],
        hides="the paper's middle is empty", zoom="arrow at the start triangle")

    # step 5: the marker in the outer hole, tip on the paper; no line
    pic = table_bg(PICW, SH) + paper_ring(v, wheel="wheel_24", tape=True)
    h = v.pt(*hole_world("wheel_24", 0, "outer"))
    pic += marker(h, L=11, W=3.8)
    top = marker_grip(h, L=11, W=3.8, at=1.05)
    pic += arrow(top[0] + 5.5, top[1] - 6.5, top[0] + 1.6, top[1] - 1.6, w=1.0, hs=3.0)
    zc5 = (12.0, 11.0)
    zv = View(1.2, zc5[0] - hole_world("wheel_24")[0] * 1.2, zc5[1] + hole_world("wheel_24")[1] * 1.2)
    zin = sheet(zv, -60, 0, 60, 100) + draw_part(zv, "ring", lw=0.5) + draw_wheel_at(zv, "wheel_24", lw=0.5)
    zin += f'<circle cx="{zc5[0]:.2f}" cy="{zc5[1]:.2f}" r="1.6" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    pic += zoom(zc5[0], zc5[1], 8.6, zin, src=(h[0] - 1.2, h[1] - 0.6))
    step_canvas("step-5.svg", pic, [("marker", "marker", 1)], "Step 5: the marker stands in the wheel's outer hole (close-up of the hole), tip on the paper. No line is drawn.")
    man("step-5.svg", 6, "build", 5, state=["paper", "ring", "tape", "wheel_24", "marker"], drawn=["paper", "ring", "tape", "wheel_24", "marker"],
        new=[("marker", 1)], arrows=[{"target": "marker (pushed down into the outer hole)", "tip_gap_mm": gap((top[0] + 1.6, top[1] - 1.6), top)}],
        hides="no line: the marker has not moved", zoom="outer hole")

    # ready: the whole set-up, no line drawn
    pic = table_bg(PICW, SH) + paper_ring(v, wheel="wheel_24", tape=True) + marker(h, L=11, W=3.8)
    body = clip(PICW, SH, pic, "readyc") + (f'<rect x="{STRIP_X:.2f}" y="0.4" width="{SW - STRIP_X - 0.4:.2f}" height="{SH - 0.8:.2f}" rx="2" fill="#eef7f1" stroke="{INK}" stroke-width="0.4"/>'
                                            + text(STRIP_X + (SW - STRIP_X) / 2, SH / 2 - 1, "Ready!", size=5.2, weight=800, colour=LEAF)
                                            + text(STRIP_X + (SW - STRIP_X) / 2, SH / 2 + 5.5, "no line yet", size=LAB, weight=600))
    save("ready.svg", SW, SH, body, "Ready: paper, ring taped down, wheel 24 with its arrow at the start triangle, marker in the outer hole. No line yet.")
    man("ready.svg", 6, "device", state=["paper", "ring", "tape", "wheel_24", "marker"], drawn=["paper", "ring", "tape", "wheel_24", "marker"],
        hides="no line: the set-up before drawing")


# ================================================================ page 7: try it first, draw steps 1-8
TW, TH = 42.0, 25.0         # try-step picture, print mm (4 x 2 grid)


def slip_pose(key, t, pull=0.0):
    """the wheel's pose after t ring teeth, its centre pulled `pull` mm towards the ring centre (pressing hard)"""
    cx, cy, psi = pose(key, t)
    r = math.hypot(cx, cy)
    return cx * (r - pull) / r, cy * (r - pull) / r, psi


def slip_line(key="wheel_24", t_end=7.0, jump_at=4.0, pull=3.5):
    """the try-it-first slip (fx-MA-2-1, judge Q r1): the first teeth drawn in mesh; at the jump, pressing hard pulls
    the wheel about `pull` mm towards the ring centre (print_notes: a slip needs 3.1-3.9 mm), it skips one ring tooth
    and meshes again one tooth on, so the line jerks inwards and goes on beside the path it left (a broken, doubled
    line, offset by one tooth). Every point is the marker hole of a posed wheel: the line ends at the marker tip of the
    wheel drawn at slip_end_pose(). World xy."""
    n = 24
    a = [hole_world(key, i / n, "outer") for i in range(int(jump_at * n) + 1)]
    jump = []
    for k in range(n + 1):           # the jump itself: pulled in and one tooth on, then back into the teeth
        f = k / n
        cx, cy, psi = slip_pose(key, jump_at + f, pull * math.sin(math.pi * f))
        jump.append(local_to_world(HOLE[key]["outer"], cx, cy, psi))
    b = [hole_world(key, i / n + 1.0, "outer") for i in range(int(jump_at * n), int(t_end * n) + 1)]
    return a, jump, b


def slip_end_pose(key="wheel_24", t_end=7.0):
    return pose(key, t_end + 1.0)


def poly(v, pts, colour=CORAL, w=0.55, dash=None):
    d = "M" + " L".join(f"{v.pt(x, y)[0]:.2f},{v.pt(x, y)[1]:.2f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da}/>'


JUMP_LABEL = []


def try_first():
    W, H = 78.0, 38.0
    s = 0.215
    v = View(s, 24.0, H / 2 + 0.5)
    t_now = 15.0
    o = table_bg(W, H) + paper_ring(v, tape=True)
    a, jmp, b = slip_line(t_end=t_now, jump_at=7.0)
    o += poly(v, a, w=0.75) + poly(v, jmp, w=0.55)
    # the wheel where the slip left it: meshed again, one tooth on; the marker tip is the last point of the line
    cx2, cy2, psi = slip_end_pose(t_end=t_now)
    o += draw_part(v, "wheel_24", cx2, cy2, psi)
    hx, hy = local_to_world(HOLE["wheel_24"]["outer"], cx2, cy2, psi)
    tip = v.pt(hx, hy)
    # fx-MA-2-2 (judge D r2): the line after the jump is drawn OVER the wheel, so the reader sees it reach the marker
    # tip (the coral hole); the assert tests the drawn line's visible end against the marker tip, and its layer order
    line_b = poly(v, b, w=0.75)
    o += line_b
    assert gap(tip, v.pt(*b[-1])) < 0.01, "the line must end at the marker tip"
    assert o.index(line_b) > o.rindex(draw_part(v, "wheel_24", cx2, cy2, psi)), "the line's end is drawn on top of the wheel"
    o += hide_sheet(25.0, H / 2 + 8.5, 24, 15, rot=-4)
    LE = (-0.55, 0.85)
    o += marker(tip, lean=LE, L=13, W=3.4)
    g = marker_grip(tip, lean=LE, L=13, W=3.4, at=0.7)
    o += hand(g[0], g[1], s=0.7, ang=150)
    # press-hard arrows on the hand; the jump mark and its label where the line kinks (judge D r2; 'jump?' asks, as the text does: judge M r2)
    o += arrow(g[0] + 7.0, g[1] - 3.0, g[0] + 2.4, g[1] - 0.8, w=0.9, hs=2.6)
    o += text(52, 9.0, "press hard,", size=LAB, anchor="start", weight=800)
    o += text(52, 14.0, "all the", size=LAB, anchor="start", weight=600)   # mfx-MA-2: no lone-word line ("round" alone is a story
    o += text(52, 19.0, "way round", size=LAB, anchor="start", weight=600)  # line, so the extractor skipped it); same words, same 3 lines
    j = v.pt(*jmp[len(jmp) // 2])
    o += (f'<path d="M{j[0] - 3:.2f},{j[1] - 3.5:.2f} l1.2,1.6 M{j[0] - 0.3:.2f},{j[1] - 4.2:.2f} l0.2,1.9 M{j[0] + 2.4:.2f},{j[1] - 3.4:.2f} l-0.9,1.7" '
          f'stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>')
    lx, ly = j[0] + 3.0, j[1] + 3.2
    o += f'<path d="M{lx - 0.3:.2f},{ly - 2.4:.2f} L{j[0] + 0.7:.2f},{j[1] + 0.5:.2f}" stroke="{INK}" stroke-width="0.35"/>'
    o += text(lx, ly, "jump?", size=LAB, anchor="start", weight=800, colour=CORAL)
    JUMP_LABEL[:] = [round(j[0], 2), round(j[1], 2), round(lx, 2), round(ly, 2)]
    assert lx + 12 < 50 and ly + 1.0 < H / 2 + 8.5 - 7.5 - 0.6, "the jump label sits on the paper, beside the marks, above the hiding sheet"
    o = clip(W, H, o, "tryfirstc")
    save("try-first.svg", W, H, o, "Try it first: a hand presses the marker hard and pushes wheel 24; the wheel jumps a tooth and the "
         "short line from the start triangle breaks where spark marks and the label 'jump?' are, jerks inwards and goes on one tooth further on, over the wheel, ending at the marker tip. "
         "The rest of the paper is under a sheet with a question mark.")
    man("try-first.svg", 7, "try", "first", state=["ring", "wheel_24"], drawn=["ring", "wheel_24"], household=["paper", "tape", "marker"],
        arrows=[{"target": "hand on the marker (press)", "tip_gap_mm": round(max(0.0, gap((g[0] + 2.4, g[1] - 0.8), g) - 2.0), 2)}],
        hides="the pattern area is under a sheet with '?'; only a short broken line near the start triangle (the slip) shows",
        line_ends_at_marker_tip=True)


def try_canvas(name, body, title):
    save(name, TW, TH, clip(TW, TH, body, name.replace(".svg", "").replace("-", "") + "c"), title)


def try_steps():
    s = 0.15
    v = View(s, TW / 2 - 4.0, TH / 2 + 1.2)
    # 1 lift the wheel out of the ring (it moves out of the ring, arrow outwards)
    o = table_bg(TW, TH) + paper_ring(v, tape=True)
    o += hide_sheet(TW / 2 - 4.0, TH / 2 + 2.2, 11, 9, rot=-4)
    cx, cy, psi = pose("wheel_24", 0)
    o += draw_part(v, "wheel_24", cx + 74, cy - 40, psi)
    p0 = v.pt(cx, cy); p1 = v.pt(cx + 74 - 22, cy - 40 + 10)
    o += arrow(p0[0] + 1.5, p0[1] + 0.5, p1[0], p1[1], w=0.9, hs=2.6)
    try_canvas("try-1.svg", o, "Draw step 1: wheel 24 is lifted out of the ring (arrow). The sheet stays under a sheet with a question mark.")
    man("try-1.svg", 7, "try", 1, state=["ring", "wheel_24"], drawn=["ring", "wheel_24"], household=["paper", "tape", "marker (in the wheel, not drawn)"],
        arrows=[{"target": "wheel_24 (moved out)", "tip_gap_mm": 0.0}], hides="the first sheet is under a sheet with '?'", omitted=[])
    # 2 peel the tape off the four tabs (one tab shown being peeled, hand at the wrist)
    v2 = View(0.15, TW / 2 - 4.0, TH / 2 + 1.2)
    o = table_bg(TW, TH) + sheet(v2, -105, -148, 105, 148) + draw_part(v2, "ring")
    for (x, y) in TABS[1:]:
        o += tape_strip(v2, x * 1.05, y * 1.05, math.degrees(math.atan2(y, x)) + 90)
    tx, ty = TABS[0]
    t0 = v2.pt(tx * 1.05, ty * 1.05)
    o += hide_sheet(TW / 2 - 4.0, TH / 2 + 2.2, 11, 9, rot=-4)
    o += tape_strip(v2, tx * 1.05 + 22, ty * 1.05 + 30, math.degrees(math.atan2(ty, tx)) + 60)
    o += hand(t0[0] + 7.0, t0[1] - 3.5, s=0.6, ang=-20)
    o += arc_arrow(t0[0] + 2.0, t0[1] + 2.0, 6, 250, 340, w=0.8, hs=2.4)[0]
    o = o
    try_canvas("try-2.svg", o, "Draw step 2: a hand peels a strip of tape off a tab of the ring.")
    man("try-2.svg", 7, "try", 2, state=["ring"], drawn=["ring"], household=["paper", "tape"],
        arrows=[{"target": "ring.tape tab 1 (tape peeled)", "tip_gap_mm": 1.5}], hides="the paper's middle is empty")
    # 3 back to page 6: a small page with steps 1-5 and a new sheet
    o = (f'<rect x="0" y="0" width="{TW}" height="{TH}" fill="#f6f2ea"/>'
         f'<rect x="4" y="1.5" width="17" height="22" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
         + "".join(f'<rect x="{6 + 7.2 * (k % 2):.2f}" y="{3 + 4.6 * (k // 2):.2f}" width="6" height="3.6" fill="#e8dcc6" stroke="{MIST}" stroke-width="0.3"/>' for k in range(6))
         + text(12.5, 21.8, "page 6", size=LAB, weight=800)
         + arrow(22.5, 12, 27.0, 12, w=0.9, hs=2.6)
         + text(34.5, 7.4, "steps", size=LAB, weight=700) + text(34.5, 13.0, "1–5", size=5.0, weight=800)
         + f'<rect x="28.5" y="15.5" width="12" height="7.5" fill="{SHEET}" stroke="{INK}" stroke-width="0.4"/>'
         + text(34.5, 21.2, "new", size=LAB, weight=700, colour=MIST))
    try_canvas("try-3.svg", o, "Draw step 3: back to page 6: build steps 1 to 5 again, on a new sheet.")
    man("try-3.svg", 7, "try", 3, state=[], drawn=[], hides="icon only: page 6, steps 1-5, a new sheet")
    # 4 push the wheel along the teeth with the marker; first millimetres of line; the rest under a '?' sheet
    v4 = View(0.17, TW / 2 - 3, TH / 2 + 4.5)
    t4 = 2.5
    o = table_bg(TW, TH) + sheet(v4, -105, -148, 105, 148) + draw_part(v4, "ring")
    for (x, y) in TABS:
        o += tape_strip(v4, x * 1.05, y * 1.05, math.degrees(math.atan2(y, x)) + 90)
    o += poly(v4, pattern("wheel_24", "outer", t_end=t4), w=0.6)
    o += hide_sheet(TW / 2 - 3, TH / 2 + 7.0, 13, 9, rot=-5)
    o += draw_wheel_at(v4, "wheel_24", t4)
    hp = v4.pt(*hole_world("wheel_24", t4))
    o += marker(hp, L=10, W=2.8)
    gg = marker_grip(hp, L=10, W=2.8, at=0.62)
    o += hand(gg[0], gg[1], s=0.55, ang=40)
    c0 = v4.pt(0, 0)
    arr, tipA = arc_arrow(c0[0], c0[1], 72 * 0.17 + 3.4, 112, 150, w=0.8, hs=2.4)
    o += arr
    try_canvas("try-4.svg", o, "Draw step 4: a hand holds the marker and pushes wheel 24 along the ring's teeth (curved arrow). "
               "Only the first millimetres of line show; the rest of the paper is under a sheet with a question mark.")
    man("try-4.svg", 7, "try", 4, state=["ring", "wheel_24"], drawn=["ring", "wheel_24"], household=["paper", "tape", "marker"],
        arrows=[{"target": "wheel_24 teeth (along the ring)", "tip_gap_mm": round(abs(math.hypot(tipA[0] - c0[0], tipA[1] - c0[1]) - 72 * 0.17), 2) - 2.0 if abs(math.hypot(tipA[0] - c0[0], tipA[1] - c0[1]) - 72 * 0.17) > 2.0 else 0.0}],
        hides="first millimetres of line only; the pattern area under a sheet with '?'")
    # 5 stop when the arrow points at the start triangle again: zoom on triangle + arrow; pattern under the sheet
    v5 = View(0.15, 12.0, TH / 2 + 1.5)
    o = table_bg(TW, TH) + paper_ring(v5, wheel="wheel_24", tape=True)
    o += hide_sheet(12.0, TH / 2 + 3.0, 10, 8, rot=-4)
    zc = (TW - 12.0, TH / 2)
    zv = View(1.0, zc[0] - TRI_TIP[0], zc[1] + (TRI_TIP[1] - 4))
    zin = sheet(zv, -40, 30, 40, 100) + draw_part(zv, "ring", lw=0.5) + draw_wheel_at(zv, "wheel_24", lw=0.5)
    o += zoom(zc[0], zc[1], 11.0, zin, src=v5.pt(*TRI_TIP))
    try_canvas("try-5.svg", o, "Draw step 5: close-up: the wheel's arrow points at the start triangle again: stop. The pattern is under a sheet with a question mark.")
    man("try-5.svg", 7, "try", 5, state=["ring", "wheel_24"], drawn=["ring", "wheel_24"], household=["paper", "tape", "marker (not drawn)"],
        arrows=[], hides="the pattern is under a sheet with '?'; the zoom shows only the arrow and the triangle", zoom="arrow at the start triangle")
    # 6 a tick by one point (fx-MA-2-1, judge D r1): a zoom on part of the finished line with one clear outer point
    # (its tip near the ring's teeth), the pencil making a tick just beside that tip, an arrow from the tick to the tip
    zc = (TW / 2, TH / 2)
    pts = pattern("wheel_24", "outer")
    rr = [math.hypot(*q) for q in pts]
    k = next(i for i in range(1, len(pts) - 1) if rr[i] >= rr[i - 1] and rr[i] >= rr[i + 1])
    px, py = pts[k]
    ux, uy = px / math.hypot(px, py), py / math.hypot(px, py)
    tx_, ty_ = -uy, ux                                    # along the ring at the tip
    zs = 0.62
    zv = View(zs, zc[0] - (px - ux * 6.0) * zs, zc[1] + (py - uy * 6.0) * zs)
    near = [q for q in pts[max(0, k - 200):k + 200] if math.hypot(q[0] - px, q[1] - py) < 24]
    o = f'<rect x="0" y="0" width="{TW}" height="{TH}" fill="#f6f2ea"/>'
    zin = sheet(zv, px - 30, py - 30, px + 30, py + 30) + draw_part(zv, "ring", lw=0.45) + poly(zv, near, w=0.9)
    tk = zv.pt(px - ux * 7.0 + tx_ * 9.0, py - uy * 7.0 + ty_ * 9.0)      # the tick, beside the tip
    zin += f'<path d="M{tk[0] - 1.6:.2f},{tk[1] - 0.2:.2f} l1.1,1.5 l2.6,-3.4" fill="none" stroke="{INK}" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/>'
    tipf = zv.pt(px, py)
    zin += f'<circle cx="{tipf[0]:.2f}" cy="{tipf[1]:.2f}" r="0.8" fill="{CORAL}"/>'
    zin += arrow(tk[0] + (tipf[0] - tk[0]) * 0.25, tk[1] + (tipf[1] - tk[1]) * 0.25, tipf[0] + (tk[0] - tipf[0]) * 0.22, tipf[1] + (tk[1] - tipf[1]) * 0.22, w=0.6, hs=1.8, colour=PLUM)
    pen = (tk[0] + 2.0, tk[1] + 1.4)
    zin += (f'<path d="M{pen[0] - 1.0:.2f},{pen[1] - 0.6:.2f} L{pen[0] + 7.5:.2f},{pen[1] + 6.5:.2f} L{pen[0] + 6.0:.2f},{pen[1] + 8.2:.2f} L{pen[0] - 1.8:.2f},{pen[1] + 0.6:.2f} Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M{pen[0] - 1.0:.2f},{pen[1] - 0.6:.2f} L{pen[0] - 1.8:.2f},{pen[1] + 0.6:.2f} L{pen[0] - 2.2:.2f},{pen[1] - 1.0:.2f} Z" fill="{INK}"/>')
    o += zoom(zc[0], zc[1], 12.0, zin)
    try_canvas("try-6.svg", o, "Draw step 6: close-up of part of the line: one point whose tip is near the ring's teeth; a pencil makes a "
               "tick just beside the tip, and an arrow goes from the tick to the tip.")
    man("try-6.svg", 7, "try", 6, state=["ring"], drawn=["ring"], household=["paper", "pencil"],
        arrows=[{"target": "the point's tip (from the tick)", "tip_gap_mm": round(gap(tipf, (tipf[0] + (tk[0] - tipf[0]) * 0.18, tipf[1] + (tk[1] - tipf[1]) * 0.18)), 2)}],
        hides="a zoom on one point only: no count and no whole pattern")
    # 7 count the ticks out loud: ticks with 1, 2, ... (no total)
    o = f'<rect x="0" y="0" width="{TW}" height="{TH}" fill="#f6f2ea"/>'
    for i, (x, lab) in enumerate([(9, "1"), (21, "2"), (33, "…")]):
        o += f'<path d="M{x - 3:.2f},12 l2,2.6 l4.4,-6" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>'
        o += text(x, 22.5, lab, size=5.2, weight=800, colour=PLUM)
    try_canvas("try-7.svg", o, "Draw step 7: count the ticks out loud: one, two, and so on.")
    man("try-7.svg", 7, "try", 7, state=[], drawn=[], hides="icon only: ticks numbered 1, 2, … (no total)")
    # 8 next wheel (fx-MA-2-1, judge C r1): page 8 decides it (6-8 choose, 9-12 one Logbook row at a time); steps 1-7 again
    o = (f'<rect x="0" y="0" width="{TW}" height="{TH}" fill="#f6f2ea"/>'
         f'<rect x="4" y="1.5" width="17" height="22" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
         + "".join(f'<rect x="6.5" y="{3.2 + 3.4 * k:.2f}" width="12" height="2.4" fill="#e8eaf2" stroke="{MIST}" stroke-width="0.25"/>' for k in range(4))
         + text(12.5, 21.8, "page 8", size=LAB, weight=800))
    o += arc_arrow(32, TH / 2 - 0.5, 7.5, 140, 470, w=0.8, hs=2.4)[0]
    o += text(32, TH / 2 + 1.8, "1–7", size=5.0, weight=800)
    try_canvas("try-8.svg", o, "Draw step 8: the next wheel comes from page 8; then steps 1 to 7 again.")
    man("try-8.svg", 7, "try", 8, state=[], drawn=[], hides="icon only: page 8 and steps 1-7")


# ================================================================ page 8: the 6-8 choice icons
def icon_view(key, cx, cy, size):
    P = C.Part(key)
    b = P.base.bounds
    s = size / max(b[2] - b[0], b[3] - b[1])
    return View(s, cx - s * (b[0] + b[2]) / 2, cy + s * (b[1] + b[3]) / 2)


def choice8():
    """the 6-8 choice (fx-MA-2-1, judges C and K r1): the two wheels not yet drawn, wheel 18 and gear 30, each with a
    marker standing in the hole it goes in (wheel 18: the outer hole, nearer the teeth; gear 30: the crank knob's hole,
    MC-1 CRANK_HOLE at r = 20, from features.json) and a coral ring round that hole"""
    W, H = 66.0, 32.0
    o = ""
    k = 24.0 / 63.2
    for key, x in (("wheel_18", 14), ("gear30", 46)):
        sz = {"wheel_18": 39.2, "gear30": 63.2}[key] * k
        v = icon_view(key, x, 13.5, sz)
        o += draw_part(v, key, lw=0.4)
        hx, hy = v.pt(*HOLE[key]["outer"])
        o += f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{max(1.6, 4.2 * v.s):.2f}" fill="none" stroke="{CORAL}" stroke-width="0.7"/>'
        o += marker((hx, hy), lean=(0.42, 0.9), L=8, W=2.2)
        o += text(x, 30.6, NAME[key], size=LAB)
    save("choice8.svg", W, H, o, "Your choice: wheel 18 or gear 30 (no pattern drawn); a marker stands in the hole each one uses: "
         "wheel 18's outer hole, nearer the teeth, and gear 30's crank knob hole")
    man("choice8.svg", 8, "guess", state=["wheel_18", "gear30"], drawn=["wheel_18", "gear30"], household=["marker"],
        hides="no pattern drawn; two wheels with the marker hole marked", marker_holes={"wheel_18": "outer pen hole r = 10", "gear30": "crank hole r = 20 (MC-1 CRANK_HOLE)"})


# ================================================================ page 11: the two contrast diagrams (after the result)
def why():
    """fx-MA-2-2 (judges D, R r2): each wheel position drawn in the wheel's own colour with its number on it (no white
    disc hiding the small wheel 18), and the wheel's name under its ring, so each picture is identified without the caption"""
    for key, name in (("wheel_18", "why-w18.svg"), ("wheel_24", "why-w24.svg")):
        z = TEETH[key]
        W, H = 52.0, 33.0
        s = 0.16
        v = View(s, 13.5, 14.0)
        o = sheet(v, -82, -86, 82, 86) + draw_part(v, "ring", lw=0.35)
        n = X.Z_RING // z
        for k in range(n):
            o += draw_wheel_at(v, key, t=k * z, lw=0.3)   # every position solid, in the wheel's own colour
            c = v.pt(*pose(key, k * z)[:2])
            o += (f'<text x="{c[0]:.2f}" y="{c[1] + 1.35:.2f}" text-anchor="middle" font-family="{FONT}" font-size="4.1" font-weight="800" '
                  f'fill="{INK}" stroke="#ffffff" stroke-width="0.7" paint-order="stroke">{k + 1}</text>')
        o += text(13.5, H - 1.0, NAME[key], size=LAB, weight=800)
        v2 = View(s, 40.0, 13.0)
        o += poly(v2, pattern(key, "outer"), w=0.5)
        o += text(40.0, H - 1.0, f"{ORACLE['points_' + ('w18' if key == 'wheel_18' else 'w24')]} points", size=LAB, weight=800)
        save(name, W, H, o, f"{NAME[key]} drawn {n} times round the ring (numbered 1 to {n}), labelled '{NAME[key]}', beside its pattern with {n} points.")
        man(name, 11, "science", state=["ring", key], drawn=["ring", key], shows_answer=True)


if __name__ == "__main__":
    guesses()
    parts6()
    steps()
    try_first()
    try_steps()
    choice8()
    why()
    known = {"ring", "wheel_24", "wheel_18", "gear30", "gear45"}
    for e in MANIFEST:
        for k in ("parts_in_state", "parts_drawn"):
            hh = [p for p in e[k] if p not in known]
            e[k] = [p for p in e[k] if p in known]
            if hh:
                e.setdefault("household", [])
                e["household"] = sorted(set(e["household"]) | set(hh))
        e["new_parts"] = [n for n in e["new_parts"] if n["id"] in known] or e["new_parts"]
    json.dump(MANIFEST, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(len(MANIFEST), "figures")
