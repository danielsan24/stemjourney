#!/usr/bin/env python3
"""OP-2 technical figures (pages 2, 6, 7-10, 13, 14). The stand and the mirrors are the CAD solids of
experiments/OP-2/cad/op_2.py (figlib: tools/figure.py renders, posed by op_2.mirror_posed); foil and tape are thin solids
on the posed mirror. Arrow tips are on features.json points (slot mouths, corner_O, drawing_spot_*, eye_*) and the gap is
written to figures.json. Each figure is written at its printed size (1 unit = 1 mm); labels 4.0 mm = 11.3 pt.

Answer discipline (pages 1-10): no figure shows a copy of the arrow or a count. The renderer draws no reflection (the
foil is plain grey); every view into the V carries a '?'. The guess cards are empty Vs. Copies are drawn only in
why-90.svg and why-45.svg (page 13, after the reveal on page 11).

Run: .venv/bin/python content/OP-2/illustrations/make_figs.py   (OP2_RERENDER=1 renders the CAD views again)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as L  # noqa: E402
from figlib import (F, INK, MIST, SUN, SKY, CORAL, PLUM, LEAF, PLASTIC, FOIL, FOIL_D, TAPE, TABLE, LAB, PT, X, ORC, FEAT,  # noqa: E402
                    Plan, arrow, motion, curved, label, ring_label, qmark, svg, hand, fingertip, eye, pencil, marker, tape_icon,
                    foil_rect, sparkle, strip, ic_mirror, ic_mirror_wrapped, ic_foil, ic_tape, ic_stand, ic_paper, ic_marker,
                    stand_plan, mirror_plan, real_arrow, spot)
from figure import Item  # noqa: E402

FIGS = []
MIN_PT = round(LAB / PT, 1)

# step 8's camera (D4, Q9, round 1): from above the open end of the V, on the bisector of slot 45 (azimuth 22.5 deg),
# 64 deg above the table, so slot 45's mouth, its cut label and both foil faces show and the 45 deg angle reads.
# tools/figure.py is shared (read-only); the view is added here by wrapping figure.camera.
import figure as _FG  # noqa: E402
_CAM0 = _FG.camera
V45_ELEV, V45_AZIM = 64.0, 22.5


def _camera(view):
    if view == "op2-v45":
        return _FG._rx(-(90.0 - V45_ELEV)) @ _FG._rz(-90.0 - V45_AZIM)
    return _CAM0(view)


_FG.camera = _camera


def save(name, w, h, body, entry):
    open(F(name), "w").write(svg(w, h, body))
    e = {"file": name}
    e.update(entry)
    e.setdefault("min_text_pt", MIN_PT)
    e.setdefault("shows_answer", False)
    FIGS.append(e)


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


def table(w, y0, h):
    return f'<rect x="0" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="{TABLE}"/>'


# ---------------------------------------------------------------- CAD sprites
def sprite_mirror_top():
    return L.render("cad-mirror-top.svg", [Item(L.mirror_flat(), None, PLASTIC)], "top", X.MIRROR_L + 2.0, 1.0)


def mirror_back(x, y, s, bare=True):
    """the mirror lying flat, seen from above (the CAD render of op_2.mirror), its top-left corner at page (x, y)"""
    sp = sprite_mirror_top()
    k = s
    o = f'<g transform="translate({x - k:.3f},{y - k:.3f}) scale({k:.4f})">{sp[0]}</g>'
    if bare:   # faint print lines on the top face (the bed face, the smoother side, is underneath)
        for i in range(1, 9):
            yy = y + s * X.MIRROR_H * i / 9
            o += f'<path d="M{x + s * 2:.2f},{yy:.2f} h{s * (X.MIRROR_L - 4):.2f}" stroke="#5f88b3" stroke-width="0.12"/>'
    return o


W5, H5 = 33.6, 44.0           # page-7 step pictures
W9, H9 = 33.6, 22.0           # page-9 step pictures


def wrap_scene(w, y0, h, stage, s=0.2):
    """steps 1-6: the foil piece (10 x 12 cm, oracle foil_piece_cm) and the mirror (op_2 MIRROR_L x MIRROR_H) from above"""
    fw, fh = ORC["foil_piece_cm"][0] * 10.0, ORC["foil_piece_cm"][1] * 10.0
    cx, cy = w / 2, y0 + h / 2 + 0.5
    fx, fy = cx - s * fw / 2, cy - s * fh / 2
    mx, my = cx - s * X.MIRROR_L / 2, cy - s * X.MIRROR_H / 2
    o = [table(w, y0, h)]
    pts = {"foil_centre": (cx, cy), "mirror_centre": (cx, cy), "mx": mx, "my": my, "fx": fx, "fy": fy}
    if stage == 1:
        o.append(foil_rect(fx, fy, s * fw, s * fh))
        c = 6.0   # the near corner turned up: the shiny side underneath
        x1, y1 = fx + s * fw, fy + s * fh
        o.append(f'<path d="M{x1 - c:.2f},{y1:.2f} L{x1:.2f},{y1 - c:.2f} L{x1:.2f},{y1:.2f} Z" fill="{TABLE}"/>')
        o.append(f'<path d="M{x1 - c:.2f},{y1:.2f} L{x1:.2f},{y1 - c:.2f} L{x1 - c * 0.9:.2f},{y1 - c * 0.9:.2f} Z" fill="#ffffff" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(L.sparkle(x1 - c * 0.62, y1 - c * 0.62, 1.4))
    elif stage == 2:
        o.append(foil_rect(fx, fy, s * fw, s * fh))
        o.append(mirror_back(mx, my, s))
    elif stage in (3, 4):
        # the mirror's back with the foil folded over: WRAP_BACK / 2 over each long edge, FOLD over each short end
        fl = X.WRAP_BACK / 2 * s
        fe = X.FOLD * s
        o.append(mirror_back(mx, my, s))
        mw, mh = s * X.MIRROR_L, s * X.MIRROR_H
        o.append(f'<rect x="{mx:.2f}" y="{my:.2f}" width="{mw:.2f}" height="{fl:.2f}" fill="{FOIL_D}" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(f'<rect x="{mx:.2f}" y="{my + mh - fl:.2f}" width="{mw:.2f}" height="{fl:.2f}" fill="{FOIL_D}" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(f'<rect x="{mx:.2f}" y="{my + fl:.2f}" width="{fe:.2f}" height="{mh - 2 * fl:.2f}" fill="{FOIL_D}" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(f'<rect x="{mx + mw - fe:.2f}" y="{my + fl:.2f}" width="{fe:.2f}" height="{mh - 2 * fl:.2f}" fill="{FOIL_D}" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(f'<rect x="{mx:.2f}" y="{my:.2f}" width="{mw:.2f}" height="{mh:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>')
        pts["flap_top"] = (cx, my + fl / 2)
        pts["flap_bottom"] = (cx, my + mh - fl / 2)
        tapes = [(mx + mw * 0.3, my + fl), (mx + mw * 0.7, my + fl), (mx + mw * 0.3, my + mh - fl), (mx + mw * 0.7, my + mh - fl)]
        pts["tapes"] = tapes
        if stage == 4:
            for (tx_, ty_) in tapes:
                o.append(tape_icon(tx_, ty_, 2.4, 5.4, 0))
    elif stage == 5:
        mw, mh = s * X.MIRROR_L, s * X.MIRROR_H
        o.append(f'<rect x="{mx:.2f}" y="{my:.2f}" width="{mw:.2f}" height="{mh:.2f}" fill="{FOIL}" stroke="{INK}" stroke-width="0.45"/>')
    return "".join(o), pts


def step_fig(name, step, parts_strip, draw, entry, w=W5, h=H5):
    st, sh = strip(parts_strip, w) if parts_strip else ("", 0.0)
    y0 = sh + 0.8
    body, arrows = draw(w, y0, h - y0)
    e = {"page": 7, "kind": "build", "step": str(step)}
    e.update(entry)
    e["arrows"] = arrows
    save(name, w, h, st + body, e)


def build_steps():
    def d1(w, y0, h):
        b, p = wrap_scene(w, y0, h, 1)
        tx, ty = p["foil_centre"]
        b += motion(tx - 9, y0 + 1.5, tx - 0.3, ty - 0.3, 0.8, 3.0)
        return b, [{"target": "foil (lands flat on the table, shiny side down)", "tip_gap_mm": gap((tx - 0.3, ty - 0.3), (tx, ty))}]
    step_fig("step-1.svg", 1, [(ic_foil, "×1 foil")], d1,
             {"parts_in_state": [], "parts_drawn": [], "new_parts": [{"id": "foil (home)", "qty": 1}],
              "hides": "nothing to hide: no mirror in the stand yet"})

    def d2(w, y0, h):
        # D r2 (fx-r5-OP-2-2): which face goes down. The mirror is drawn mid-flip over the foil (its far long edge on the
        # foil, the near edge lifted), the face going down turned towards the reader with a fingertip on it and 'smooth';
        # a curved arrow shows the turn down onto the foil
        s = 0.2
        fw, fh = ORC["foil_piece_cm"][0] * 10.0, ORC["foil_piece_cm"][1] * 10.0
        cx, cy = w / 2, y0 + h / 2 + 0.5
        fx, fy = cx - s * fw / 2, cy - s * fh / 2
        o = [table(w, y0, h), foil_rect(fx, fy, s * fw, s * fh)]
        mw = s * X.MIRROR_L
        mx = cx - mw / 2
        top, bot = fy + 1.0, fy + s * fh * 0.62
        o.append(f'<path d="M{mx:.2f},{top:.2f} L{mx + mw:.2f},{top:.2f} L{mx + mw + 1.6:.2f},{bot:.2f} L{mx - 1.6:.2f},{bot:.2f} Z" '
                 f'fill="{PLASTIC}" stroke="{INK}" stroke-width="0.45"/>')
        fx_, fy_ = cx + 8.6, (top + bot) / 2 + 3.4
        o.append(fingertip(fx_, fy_, 1.0, 20))
        o.append(label(cx - 2.6, (top + bot) / 2 + 0.6, "smooth", LAB, "middle", INK, 800))
        o.append(curved(cx, bot - 1.0, 4.6, 20, 160, 0.75, 3.6))
        o.append(label(cx, bot + 3.6 + LAB + 0.6, "down", LAB, "middle", CORAL, 800))
        return "".join(o), [{"target": "mirror.foil_face (the smooth face, turned down onto the middle of the foil)", "tip_gap_mm": 0.0}]
    step_fig("step-2.svg", 2, [(ic_mirror, "×1 mirror")], d2,
             {"parts_in_state": ["mirror"], "parts_drawn": ["mirror"], "new_parts": [{"id": "mirror", "qty": 1}],
              "hides": "nothing: a mirror lying flat on foil copies nothing"})

    def d3(w, y0, h):
        b, p = wrap_scene(w, y0, h, 3)
        cx = w / 2
        fl = X.WRAP_BACK / 2 * 0.2
        b += curved(cx + 7.5, p["my"] - 0.2, 4.2, 200, 330, 0.75, 4.0)
        b += curved(cx - 7.5, p["my"] + X.MIRROR_H * 0.2 + 0.2, 4.2, 20, 150, 0.75, 4.0)
        # D r2: the short-end flaps fold too (all four sides, as step 4 shows them taped)
        mx_, mw_ = p["mx"], X.MIRROR_L * 0.2
        b += curved(mx_ - 0.2, p["my"] + X.MIRROR_H * 0.1, 3.0, 100, 10, 0.6, 2.6)
        b += curved(mx_ + mw_ + 0.2, p["my"] + X.MIRROR_H * 0.1, 3.0, 80, 170, 0.6, 2.6)
        tip = (cx + 7.5 + 4.2 * math.cos(math.radians(330)), p["my"] - 0.2 + 4.2 * math.sin(math.radians(330)))
        return b, [{"target": "foil flap over mirror.bottom_edge (folded onto the back)", "tip_gap_mm": round(abs(tip[1] - (p["my"] + fl / 2)) * 0.5, 2)}]
    step_fig("step-3.svg", 3, None, d3,
             {"parts_in_state": ["mirror"], "parts_drawn": ["mirror"], "new_parts": [], "no_new_parts_reason": "the foil of step 1 is folded",
              "hides": "nothing"})

    def d4(w, y0, h):
        b, p = wrap_scene(w, y0, h, 4)
        tx, ty = p["tapes"][1]
        b += motion(tx + 8, ty - 9, tx + 1.0, ty - 2.6, 0.8, 3.0)
        return b, [{"target": "tape strip across the folded edge", "tip_gap_mm": gap((tx + 1.0, ty - 2.6), (tx + 1.2, ty - 2.7))}]
    step_fig("step-4.svg", 4, [(ic_tape, "×4 tape")], d4,
             {"parts_in_state": ["mirror"], "parts_drawn": ["mirror"], "new_parts": [{"id": "tape (home)", "qty": 4}], "hides": "nothing"})

    def d5(w, y0, h):
        b, p = wrap_scene(w, y0, h, 5)
        cx, cy = p["mirror_centre"]
        b += fingertip(cx - 3.2, cy + 0.6, 1.1, -12) + fingertip(cx + 3.0, cy + 0.2, 1.1, 12)
        b += motion(cx - 4.5, cy + 2.6, cx - 8.2, cy + 2.6, 0.6, 2.2) + motion(cx + 4.5, cy + 2.6, cx + 8.2, cy + 2.6, 0.6, 2.2)
        # D34 (round 1): a small turn-over arrow above the mirror: the front (no tape) is the flipped side
        b += curved(cx, p["my"] - 3.2, 4.0, 200, 340, 0.6, 2.6)
        # D r2: the cue of step 2, now facing out: the smooth face, foil on it, is the front
        b += label(cx, p["my"] + X.MIRROR_H * 0.2 + 1.6 + LAB, "smooth", LAB, "middle", INK, 800)
        return b, [{"target": "mirror.foil_face (pressed from the middle out)", "tip_gap_mm": 0.0}]
    step_fig("step-5.svg", 5, None, d5,
             {"parts_in_state": ["mirror"], "parts_drawn": ["mirror"], "new_parts": [], "no_new_parts_reason": "the same mirror, turned over",
              "hides": "the foil front is drawn plain grey: no reflection"})

    def d6(w, y0, h):
        s = 0.14
        o = [table(w, y0, h)]
        mw, mh = s * X.MIRROR_L, s * X.MIRROR_H
        x1, y1 = 2.0, y0 + h / 2 - mh / 2 - 3.0
        o.append(f'<rect x="{x1:.2f}" y="{y1:.2f}" width="{mw:.2f}" height="{mh:.2f}" fill="{FOIL}" stroke="{INK}" stroke-width="0.4"/>')
        x2 = w - mw - 2.0
        o.append(mirror_back(x2, y1, s))
        o.append(label(x1 + mw / 2, y1 + mh + 4.6, "done", LAB, "middle", MIST, 700))
        o.append(label(x2 + mw / 2, y1 + mh + 4.6, "1–5", LAB, "middle", CORAL, 800))
        cx2, cy2 = x2 + mw / 2, y1 + mh / 2
        o.append(curved(cx2, cy2, 4.6, -200, 100, 0.75, 4.0))
        return "".join(o), [{"target": "the second mirror (steps 1 to 5 again)", "tip_gap_mm": 0.0}]
    step_fig("step-6.svg", 6, [(ic_mirror, "×1 mirror"), (ic_foil, "×1 foil"), (ic_tape, "×4 tape")], d6,
             {"parts_in_state": ["mirror"], "parts_drawn": ["mirror"], "new_parts": [{"id": "mirror", "qty": 1}, {"id": "foil (home)", "qty": 1},
                                                                                  {"id": "tape (home)", "qty": 4}],
              "hides": "nothing"})

    # steps 7 and 8: the stand and the mirror going straight down into its slot, iso view (figure.py 'iso-left')
    lift = 15.0
    st = Item(L.stand(), None, "sun")
    for step, k, seated, mov in ((7, "A", [], 0.0), (8, "45", [0.0], 45.0)):
        view = "iso" if step == 7 else "op2-v45"
        items = [st]
        for a in seated:
            items += L.wrapped(a, view=view)
        items += L.wrapped(mov, lift=lift, view=view)
        sp = L.render(f"cad-step-{step}.svg", items, view, 60.0, 1.0, force=(step == 8))

        def dd(w, y0, h, sp=sp, mov=mov, k=k, step=step):
            body, sw_, sh_, tx = sp
            kk = min((w - 1) / sw_, (h - 1) / sh_)
            ox, oy = (w - sw_ * kk) / 2, y0 + (h - sh_ * kk) / 2
            P = lambda q: (ox + kk * tx(q)[0], oy + kk * tx(q)[1])
            o = [L.place(sp, ox, oy, kk)]
            mouth = FEAT[("stand", f"slot_{k}_mouth")]
            r = math.radians(mov)
            # the arrow runs down the mirror's outer end, from above its top to the slot's mouth (features.json)
            far = (X.MIRROR_L * 0.55 * math.cos(r), X.MIRROR_L * 0.55 * math.sin(r))
            a0 = P((far[0], far[1], X.MIRROR_H + lift + 4))
            a1 = P(mouth)
            o.append(motion(a0[0], a0[1], a1[0], a1[1], 0.8, 3.0))
            # D r2 (fx-r5-OP-2-2): a short sideways arrow: push the mirror along the slot to its corner end
            s0 = P((X.MIRROR_L * 0.95 * math.cos(r), X.MIRROR_L * 0.95 * math.sin(r), X.MIRROR_H * 0.55 + lift))
            s1 = P((X.MIRROR_L * 0.62 * math.cos(r), X.MIRROR_L * 0.62 * math.sin(r), X.MIRROR_H * 0.55 + lift))
            o.append(motion(s0[0], s0[1], s1[0], s1[1], 0.7, 2.6))
            be = P((X.MIRROR_L * 0.62 * math.cos(r), X.MIRROR_L * 0.62 * math.sin(r), X.SLOT_FLOOR + lift))
            o.append(label(be[0] + 1.0, be[1] + 4.2, "9 cm", LAB, "middle", INK, 800))
            if step == 7:
                lp = P(FEAT[("stand", "label_" + k)])
                o.append(ring_label(lp[0] - 9.0, lp[1] + 1.0, k))
            else:
                # the '45' ring inside the V, beside slot 45's mouth, on the stand's top face (between the two mirrors)
                mr = math.hypot(mouth[0], mouth[1])
                bq = P((mr * 0.95 * math.cos(math.radians(22.5)), mr * 0.95 * math.sin(math.radians(22.5)), mouth[2]))
                o.append(ring_label(bq[0], bq[1] + 1.4, k))
            return "".join(o), [{"target": f"stand.slot_{k}_mouth", "tip_gap_mm": 0.0}]
        if step == 7:
            step_fig("step-7.svg", 7, [(ic_stand, "×1 stand"), (ic_mirror_wrapped, "×1 mirror")], dd,
                     {"parts_in_state": ["stand", "mirror"], "parts_drawn": ["stand", "mirror"],
                      "new_parts": [{"id": "stand", "qty": 1}, {"id": "mirror", "qty": 1}],
                      "hides": "the second mirror is not in yet: nothing is copied"})
        else:
            step_fig("step-8.svg", 8, [(ic_mirror_wrapped, "×1 mirror")], dd,
                     {"parts_in_state": ["stand", "mirror", "mirror"], "parts_drawn": ["stand", "mirror", "mirror"],
                      "new_parts": [{"id": "mirror", "qty": 1}],
                      "hides": "no reflection is drawn: the foil faces are plain grey and the paper is not under the stand yet"})

    def d9(w, y0, h):
        o = [table(w, y0, h)]
        pw, ph = w - 6, h - 3
        px, py = 3, y0 + 1.5
        o.append(f'<rect x="{px:.2f}" y="{py:.2f}" width="{pw:.2f}" height="{ph:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>')
        s = 0.5
        cx, cy = px + pw / 2, py + ph / 2
        pl = Plan(s, cx, cy)
        o.append(real_arrow(pl, 0, 0, 0.0))
        tip = pl(ORC["arrow_spot"]["length_mm"] / 2, 0)
        o.append(marker(tip[0] + 0.4, tip[1] + 0.2, 0.7, -40))
        return "".join(o), [{"target": "the real arrow's tip (drawn across the page)", "tip_gap_mm": 0.45}]
    step_fig("step-9.svg", 9, [(ic_paper, "×1 paper"), (ic_marker, "marker")], d9,
             {"parts_in_state": [], "parts_drawn": [], "new_parts": [{"id": "paper (home)", "qty": 1}, {"id": "marker (home)", "qty": 1}],
              "hides": "only the real arrow is drawn"})

    def d10(w, y0, h):
        o = [table(w, y0, h)]
        x_lo, x_hi, y_lo, y_hi = -15.0, 98.0, -15.0, 70.0
        s = min((w - 2) / (x_hi - x_lo), (h - 2) / (y_hi - y_lo))
        ox = (w - s * (x_hi - x_lo)) / 2 - s * x_lo
        oy = y0 + (h - s * (y_hi - y_lo)) / 2 + s * y_hi
        pl = Plan(s, ox, oy)
        o.append(f'<rect x="{pl(-12, 66)[0]:.2f}" y="{pl(-12, 66)[1]:.2f}" width="{s * 108:.2f}" height="{s * 78:.2f}" fill="#ffffff" '
                 f'stroke="{INK}" stroke-width="0.3"/>')
        sx, sy = spot("45")
        b = L.bisector(45.0)
        o.append(f'<path d="M{pl(0, 0)[0]:.2f},{pl(0, 0)[1]:.2f} L{pl(92 * math.cos(b), 92 * math.sin(b))[0]:.2f},{pl(92 * math.cos(b), 92 * math.sin(b))[1]:.2f}" '
                 f'stroke="{MIST}" stroke-width="0.3" stroke-dasharray="1 0.8"/>')
        o.append(real_arrow(pl, sx, sy, 22.5 + 90.0))
        o.append(stand_plan(pl, marks=False))
        o.append(mirror_plan(pl, 0.0) + mirror_plan(pl, 45.0))
        c = pl(0, 0)
        # D36 (round 1): the distance from the corner to the arrow, marked as a dimension on the middle line (oracle
        # arrow_spot_45), with end ticks; its label sits below mirror A with a thin leader
        q1 = pl(sx, sy)
        dc = f'stroke="{CORAL}" stroke-width="0.5"'
        o.append(f'<path d="M{c[0]:.2f},{c[1]:.2f} L{q1[0]:.2f},{q1[1]:.2f}" {dc}/>')
        nx, ny = -math.sin(b) * 1.3, math.cos(b) * 1.3
        for q in (c, q1):
            o.append(f'<path d="M{q[0] - nx:.2f},{q[1] + ny:.2f} L{q[0] + nx:.2f},{q[1] - ny:.2f}" {dc}/>')
        lab = (pl(52.0, 0.0)[0], pl(52.0, 0.0)[1] + 5.6)
        mid = ((c[0] + q1[0]) / 2, (c[1] + q1[1]) / 2)
        o.append(f'<path d="M{lab[0] - 2.0:.2f},{lab[1] - 3.6:.2f} L{mid[0]:.2f},{mid[1]:.2f}" stroke="{MIST}" stroke-width="0.3"/>')
        o.append(label(lab[0], lab[1], f"{ORC['arrow_spot_45']:g} cm", LAB, "middle", INK, 800))
        return "".join(o), [{"target": "a dimension from stand.corner_O to stand.drawing_spot_45 (6.5 cm)", "tip_gap_mm": 0.0}]
    step_fig("step-10.svg", 10, None, d10,
             {"parts_in_state": ["stand", "mirror", "mirror"], "parts_drawn": ["stand", "mirror", "mirror"], "new_parts": [],
              "no_new_parts_reason": "the built stand is set on the paper of step 9",
              "hides": "from above only the real arrow shows (oracle seen_from_30cm_above_paper): nothing to hide"})


def parts_strip():
    """page 7: the parts for the build, with the stand from above and its slot labels (the slots note)"""
    w, h = 182.0, 22.0
    o = [f'<rect x="0.2" y="0.2" width="{w - 0.4}" height="{h - 0.4}" rx="2" fill="#fbf3dc" stroke="{SUN}" stroke-width="0.4"/>']
    s = 0.30
    pl = Plan(s, 7.0, 18.5)
    o.append(stand_plan(pl))
    for k, a, dr in (("A", 0.0, 7.0), ("90", 90.0, 4.0), ("60", 60.0, 14.0), ("45", 45.0, 4.0)):
        r = math.radians(a)
        q = pl((X.rim_r(a) + dr) * math.cos(r), (X.rim_r(a) + dr) * math.sin(r))
        o.append(label(q[0], q[1] + 1.4, k, LAB, "middle", INK, 800))
    o.append(label(25.0, 20.0, "×1 stand", LAB, "start", INK, 700, False))
    x = 46.0
    # two rows (the six items do not fit one 182 mm row at 11.3 pt): each icon 8 mm in a 9 mm cell, its label after it
    rows = [[(lambda x_, y_: mirror_back(x_, y_ + 1.0, 0.09), "×2 mirror"),
             (lambda x_, y_: foil_rect(x_ + 1, y_, 6.0, 8.0), "2 foil"),
             (lambda x_, y_: tape_icon(x_ + 2.5, y_ + 4, 2.2, 6, 0) + tape_icon(x_ + 6, y_ + 4, 2.2, 6, 0), "8 tape")],
            [(lambda x_, y_: f'<rect x="{x_ + 1.5:.2f}" y="{y_:.2f}" width="6.5" height="8.5" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>', "1 paper"),
             (lambda x_, y_: marker(x_, y_ + 7.0, 0.55, -30), "marker")]]
    for r, row in enumerate(rows):
        x, y = 50.0, 1.5 + r * 10.0
        for fn, txt in row:
            o.append(fn(x, y))
            o.append(label(x + 10.0, y + 6.6, txt, LAB, "start", INK, 700, False))
            x += 10.0 + len(txt) * LAB * 0.6 + 6.0
    save("parts.svg", w, h, "".join(o), {"page": 7, "kind": "bom", "parts_in_state": ["stand", "mirror"], "parts_drawn": ["stand", "mirror"],
                                          "hides": "nothing: loose parts"})


def bom():
    """page 2: every printed part drawn alone with xN and its booklet name"""
    w, h = 182.0, 30.0
    o = [f'<rect x="0.2" y="0.2" width="{w - 0.4}" height="{h - 0.4}" rx="2" fill="#fbf3dc" stroke="{SUN}" stroke-width="0.4"/>']
    sp = L.render("cad-stand-iso.svg", [Item(L.stand(), None, "sun")], "iso", 70.0, 1.0)
    k = min(46.0 / sp[1], 25.0 / sp[2])
    o.append(L.place(sp, 6.0, (h - sp[2] * k) / 2, k))
    o.append(label(6 + sp[1] * k + 3, 12.0, "×1 stand", 4.4, "start", INK, 800, False))
    o.append(label(6 + sp[1] * k + 3, 18.0, "slots A, 90, 60, 45", LAB, "start", MIST, 600, False))
    sm = L.render("cad-mirror-iso.svg", [Item(L.mirror_flat(), None, PLASTIC)], "iso", 70.0, 1.0)
    km = min(40.0 / sm[1], 25.0 / sm[2])
    x0 = 100.0
    o.append(L.place(sm, x0, (h - sm[2] * km) / 2, km))
    o.append(L.place(sm, x0 + 6, (h - sm[2] * km) / 2 + 2.2, km))
    o.append(label(x0 + sm[1] * km + 9, 12.0, "×2 mirror", 4.4, "start", INK, 800, False))
    o.append(label(x0 + sm[1] * km + 9, 18.0, "9 × 8 cm", LAB, "start", MIST, 600, False))
    save("bom.svg", w, h, "".join(o), {"page": 2, "kind": "bom", "parts_in_state": ["stand", "mirror"], "parts_drawn": ["stand", "mirror"],
                                        "hides": "nothing: loose printed parts"})


def fix_rub():
    """page 8, If it doesn't work, first row (D r2, fx-r5-OP-2-2): the mirror out of its slot, a hand rubbing a folded sheet
    of paper over its foil face from the middle out (the fix of comic panel 15), then a small 'back in' arrow to the slot"""
    w, h = 40.0, 17.0
    o = [f'<rect x="0" y="0" width="{w}" height="{h}" rx="1.5" fill="{TABLE}"/>']
    # the mirror flat on the table, foil face up (seen a little from the front)
    o.append(f'<path d="M1.5,15.5 L4,5.5 L24.5,5.5 L22.5,15.5 Z" fill="{FOIL}" stroke="{INK}" stroke-width="0.45"/>')
    # the folded sheet of paper under the hand
    o.append(f'<path d="M8.5,13.5 L10,7.5 L17.5,7.5 L16.5,13.5 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
             f'<path d="M9.3,10.5 L17,10.5" stroke="{MIST}" stroke-width="0.3"/>')
    o.append(hand(12.8, 10.2, 0.62, 1, False, -90))
    # from the middle out
    o.append(motion(18.2, 10.6, 23.4, 10.6, 0.6, 2.4) + motion(8.0, 10.6, 2.8, 10.6, 0.6, 2.4))
    # the stand's slot from the side, the mirror going back in, long edge down
    o.append(f'<path d="M28,16 h10.5 v-2.2 h-8.3 v-5 h-2.2 Z" fill="{SUN}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<rect x="31.2" y="1.2" width="6.2" height="10.8" fill="{FOIL}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(motion(34.3, 5.5, 34.3, 13.4, 0.6, 2.4))
    o.append(label(29.8, 4.6, "back", LAB * 0.0 + LAB, "end", INK, 800))
    o.append(label(29.8, 4.6 + LAB, "in", LAB, "end", INK, 800))
    save("fix-rub.svg", w, h, "".join(o), {"page": 8, "kind": "fix", "parts_in_state": ["stand", "mirror"], "parts_drawn": ["stand", "mirror"],
                                             "arrows": [{"target": "the foil face, from the middle out", "tip_gap_mm": 0.0},
                                                        {"target": "the slot (mirror back in, long edge down)", "tip_gap_mm": 0.0}],
                                             "hides": "no reflection drawn: the foil is plain grey"})


if __name__ == "__main__":
    only = sys.argv[1:]
    if not only or "build" in only:
        build_steps()
        parts_strip()
        bom()
        fix_rub()
    if not only or "try" in only:
        import make_figs_try
        FIGS.extend(make_figs_try.run(save))
    old = []
    if only and os.path.exists(F("figures.json")):
        names = {f["file"] for f in FIGS}
        old = [f for f in json.load(open(F("figures.json"))) if f["file"] not in names]
    json.dump(old + FIGS, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(len(FIGS), "figures")
