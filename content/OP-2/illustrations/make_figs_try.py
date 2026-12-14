#!/usr/bin/env python3
"""OP-2 Try-it figures (pages 8-9), the guess cards (pages 6 and 10) and the science diagrams (page 13); called by
make_figs.py. Side views are figure.py renders of the CAD (stand + op_2.mirror_posed), turned so the V's middle line runs
to the right; the eye is features.json eye_<slot>; the arrow spots are features.json drawing_spot_<slot>."""
import math

import numpy as np

import figlib as L
from figlib import (INK, MIST, SUN, SKY, CORAL, PLUM, LEAF, FOIL, FOIL_D, TABLE, LAB, X, ORC, FEAT, Plan, arrow, motion,
                    curved, label, ring_label, qmark, hand, eye, pencil, stand_plan, mirror_plan, real_arrow, spot)
from figure import Item

OUT = []


def gap(a, b):
    return round(math.hypot(a[0] - b[0], a[1] - b[1]), 2)


def rotz(deg):
    r = math.radians(deg)
    R = np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1.0]])
    return R


def side_sprite(k):
    """the stand with mirror A and the mirror in slot k, seen from the side (the V's middle line to the right)"""
    a = L.ANG[k]
    R = rotz(-a / 2)
    w = lambda V, R=R: np.asarray(V, float) @ R.T
    items = [Item(L.stand(), w, "sun")]
    for m in (X.mirror_posed(0.0), X.mirror_posed(a)):
        items.append(Item(m, w, FOIL_D))
    sp = L.render(f"cad-side-{k}.svg", items, "front", 100.0, 1.0)
    return sp, R


def side_view(k, w, h, y0=0.0, ringed=True, dims=False, s_max=None):
    """the side view at page size: paper line, the CAD side render, the open eye at features eye_<k>, a dashed sight
    line into the V and a '?' over the V. Returns (svg, info)"""
    (body, sw_, sh_, tx), R = side_sprite(k)
    ex, ey, ez = FEAT[("stand", f"eye_{k}")]
    e = np.array([ex, ey, ez]) @ R.T                    # the eye in the turned frame: on the middle line
    # world x range shown: stand back to past the eye; z: paper to above the eye
    x_lo, x_hi, z_hi = -16.0, e[0] + 10.0, e[2] + 8.0
    s = min((w - 2) / (x_hi - x_lo), (h - 3) / z_hi)
    if s_max:
        s = min(s, s_max)
    ox = 1.0 - s * x_lo
    oy = y0 + h - 2.0
    P = lambda x, z: (ox + s * x, oy - s * z)
    # the sprite: tx maps world (turned) -> sprite mm; sprite mm -> page via k = s / sprite scale
    p0 = tx(np.array([0.0, 0.0, 0.0]))
    p1 = tx(np.array([50.0, 0.0, 0.0]))
    ks = s * 50.0 / (p1[0] - p0[0])
    gx, gy = P(0, 0)
    o = [f'<path d="M{P(x_lo, 0)[0]:.2f},{gy:.2f} H{P(x_hi, 0)[0]:.2f}" stroke="{MIST}" stroke-width="0.5"/>',
         f'<rect x="{P(x_lo, 0)[0]:.2f}" y="{gy:.2f}" width="{s * (x_hi - x_lo):.2f}" height="1.4" fill="{TABLE}"/>',
         f'<g transform="translate({gx - ks * p0[0]:.3f},{gy - ks * p0[1]:.3f}) scale({ks:.4f})">{body}</g>']
    ep = P(e[0], e[2])
    sp_ = FEAT[("stand", f"drawing_spot_{k}")]
    ap = P(math.hypot(sp_[0], sp_[1]), 0.0)
    o.append(f'<path d="M{ep[0]:.2f},{ep[1]:.2f} L{ap[0]:.2f},{ap[1] - 0.6:.2f}" stroke="{SKY}" stroke-width="0.4" stroke-dasharray="1.2 0.8"/>')
    o.append(f'<path d="M{ap[0] - s * 10:.2f},{ap[1] - 0.4:.2f} h{s * 20:.2f}" stroke="{INK}" stroke-width="0.7"/>')
    o.append(eye(ep[0] + 0.6, ep[1], max(0.75, s * 4.2), -1))
    mid = P(X.MIRROR_L * 0.55, X.MIRROR_H * 0.55)
    o.append(qmark(mid[0], mid[1] + 3.0, max(6.0, s * 30)))
    info = {"eye": ep, "s": s, "P": P, "top": P(X.MIRROR_L, X.SLOT_FLOOR + X.MIRROR_H)}
    if ringed:
        o.append(ring_label(P(-8, 0)[0] + 3.0, oy - 2.2 - s * 14 - 1.5, k))
    if dims:
        tp = P(X.MIRROR_L, X.SLOT_FLOOR + X.MIRROR_H)
        # 1 cm above the tops, 2 cm past the ends (oracle eye_above_tops_cm, eye_past_ends_cm)
        o.append(f'<path d="M{tp[0]:.2f},{tp[1]:.2f} V{ep[1]:.2f} H{ep[0] - 1.5:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.35" stroke-dasharray="0.8 0.6"/>')
        o.append(label(ep[0] + 4.0, (tp[1] + ep[1]) / 2 + 3.6, f"{ORC['eye_above_tops_cm']:g} cm above the tops", LAB, "start", INK, 700))
        o.append(label(ep[0] + 4.0, ep[1] - 3.0, f"{ORC['eye_past_ends_cm']:g} cm past the ends", LAB, "start", INK, 700))
        o.append(label(ep[0] + 4.0, tp[1] + 11.0, "one eye shut", LAB, "start", MIST, 700))
    return "".join(o), info


def top_frame(w, h, y0, angles, paper=True, x_lo=-16.0, x_hi=96.0, y_lo=-16.0, y_hi=96.0, pad=0.8):
    s = min((w - 2 * pad) / (x_hi - x_lo), (h - 2 * pad) / (y_hi - y_lo))
    ox = (w - s * (x_hi - x_lo)) / 2 - s * x_lo
    oy = y0 + (h - s * (y_hi - y_lo)) / 2 + s * y_hi
    return Plan(s, ox, oy)


def paper_rect(pl, dx=0.0, dy=0.0, ghost=False):
    x0, y1 = pl(-12 + dx, 100 + dy)
    w_, h_ = pl.s * 118, pl.s * 116
    if ghost:
        return (f'<rect x="{x0:.2f}" y="{y1:.2f}" width="{w_:.2f}" height="{h_:.2f}" fill="none" stroke="{MIST}" stroke-width="0.3" '
                f'stroke-dasharray="1 0.7"/>')
    return f'<rect x="{x0:.2f}" y="{y1:.2f}" width="{w_:.2f}" height="{h_:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'


def arrow_dir(k):
    """the real arrow points across the V (at right angles to its middle line)"""
    return L.ANG[k] / 2 + 90.0


def candle_mark(cx, cy, s):
    """a candle drawn on paper (body and a drawn flame), s mm tall, upright, centred at (cx, cy)"""
    w = s * 0.32
    by = cy + s / 2
    return (f'<rect x="{cx - w / 2:.2f}" y="{by - s * 0.62:.2f}" width="{w:.2f}" height="{s * 0.62:.2f}" fill="#ffffff" stroke="{CORAL}" stroke-width="0.4"/>'
            f'<path d="M{cx:.2f},{by - s:.2f} Q{cx + w * 0.6:.2f},{by - s * 0.75:.2f} {cx:.2f},{by - s * 0.64:.2f} Q{cx - w * 0.6:.2f},{by - s * 0.75:.2f} {cx:.2f},{by - s:.2f} Z" '
            f'fill="#f3c34a" stroke="{CORAL}" stroke-width="0.35"/>')


def hold_hand(pl):
    """a flat hand on the stand's back corner (behind the mirrors), wrist off to the lower left"""
    c = pl(-7.0, -7.0)
    return hand(c[0], c[1], max(0.55, pl.s * 2.6), -1, False, -40)


def try_figs(save):
    # ---- step 11: the first look, side view at slot 45 with the eye position spelled out
    w, h = 92.0, 38.0
    b, info = side_view("45", 46.0, h, 0.0, ringed=True, dims=False)
    tp = info["top"]
    ep = info["eye"]
    o = [b]
    # two dimension marks (D35, round 1): the vertical one (about 1 cm above the tops) and the horizontal one (about 2 cm
    # past the far ends), each with end ticks, from the mirror top corner (features: mirror top, eye_45)
    dimc = f'stroke="{CORAL}" stroke-width="0.4"'
    o.append(f'<path d="M{tp[0]:.2f},{tp[1]:.2f} V{ep[1]:.2f}" {dimc} stroke-dasharray="0.8 0.6"/>')
    o.append(f'<path d="M{tp[0] - 1.0:.2f},{tp[1]:.2f} h2 M{tp[0] - 1.0:.2f},{ep[1]:.2f} h2" {dimc}/>')
    hy = tp[1] + 1.6
    o.append(f'<path d="M{tp[0]:.2f},{hy:.2f} H{ep[0]:.2f}" {dimc} stroke-dasharray="0.8 0.6"/>')
    o.append(f'<path d="M{ep[0]:.2f},{hy - 1.0:.2f} v2" {dimc}/>')
    lx = 49.0
    o.append(label(lx, 6.0, "one eye shut", LAB, "start", INK, 700, False))
    o.append(label(lx, 11.1, "or covered", LAB, "start", INK, 700, False))
    o.append(label(lx, 17.6, f"about {ORC['eye_above_tops_cm']:g} cm above", LAB, "start", INK, 700, False))
    o.append(label(lx, 22.7, "the mirror tops", LAB, "start", INK, 700, False))
    o.append(label(lx, 29.2, f"about {ORC['eye_past_ends_cm']:g} cm past", LAB, "start", INK, 700, False))
    o.append(label(lx, 34.3, "their far ends", LAB, "start", INK, 700, False))
    o.append(f'<path d="M{lx - 1.0:.2f},{7.0:.2f} L{ep[0] + 2.5:.2f},{ep[1]:.2f}" stroke="{MIST}" stroke-width="0.3"/>')
    o.append(f'<path d="M{lx - 1.0:.2f},{19.0:.2f} L{tp[0] + 1.2:.2f},{(tp[1] + ep[1]) / 2:.2f}" stroke="{MIST}" stroke-width="0.3"/>')
    o.append(f'<path d="M{lx - 1.0:.2f},{30.6:.2f} L{(tp[0] + ep[0]) / 2:.2f},{hy + 0.6:.2f}" stroke="{MIST}" stroke-width="0.3"/>')
    save("try-11.svg", w, h, "".join(o), {"page": 8, "kind": "try", "step": "11", "parts_in_state": ["stand", "mirror", "mirror"],
                                          "parts_drawn": ["stand", "mirror", "mirror"],
                                          "arrows": [{"target": "stand.eye_45 (the open eye, 95 mm up, 110 mm from the corner)", "tip_gap_mm": 0.0}],
                                          "hides": "the space between the mirrors is covered by a '?': no copy and no count"})

    # ---- step 12: say it or write it
    w, h = 41.0, 38.0
    o = []
    o.append(f'<path d="M3,4 h20 a3,3 0 0 1 3,3 v9 a3,3 0 0 1 -3,3 h-12 l-4,4 l0.6,-4 h-1.6 a3,3 0 0 1 -3,-3 v-9 a3,3 0 0 1 3,-3 Z" '
             f'fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    for i, xx in enumerate((8.5, 13, 17.5)):
        o.append(f'<circle cx="{xx}" cy="11.5" r="1.2" fill="{INK}"/>')
    o.append(f'<rect x="16" y="21" width="20" height="14" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<path d="M18.5,26 q2,-1.6 4,0 t4,0 t4,0 M18.5,30.5 h11" fill="none" stroke="{SKY}" stroke-width="0.5"/>')
    o.append(pencil(31.5, 30.0, 0.8, -40))
    save("try-12.svg", w, h, "".join(o), {"page": 8, "kind": "try", "step": "12", "parts_in_state": ["stand", "mirror", "mirror"],
                                          "parts_drawn": [], "omitted_named_in_caption": ["stand", "mirror"],
                                          "hides": "a speech bubble and a card only: nothing seen is drawn"})

    # ---- step 13: hold the stand, slide the paper a little
    pl = top_frame(w, h, 0.0, None, x_lo=-26, x_hi=104, y_lo=-22, y_hi=104)
    dx = -9.0
    o = [paper_rect(pl, 0, 0, ghost=True), paper_rect(pl, dx, 0)]
    sx, sy = spot("45")
    o.append(real_arrow(pl, sx + dx, sy, arrow_dir("45")))
    o.append(stand_plan(pl, marks=False) + L.mirror_plan(pl, 0.0) + L.mirror_plan(pl, 45.0))
    e0 = pl(60, -10)
    o.append(motion(e0[0] + 2, e0[1] + 1.0, e0[0] + 2 + pl.s * dx * 1.6, e0[1] + 1.0, 0.7, 2.6))
    o.append(hold_hand(pl))
    q = pl(62, 40)
    o.append(qmark(q[0], q[1], 8.0))
    save("try-13.svg", w, h, "".join(o), {"page": 8, "kind": "try", "step": "13", "parts_in_state": ["stand", "mirror", "mirror"],
                                          "parts_drawn": ["stand", "mirror", "mirror"],
                                          "arrows": [{"target": "the paper's edge (slides a little; the hand holds stand.foot)", "tip_gap_mm": 0.4}],
                                          "hides": "from above only the real arrow shows; a '?' sits between the mirrors"})

    # ---- steps 14-23
    W9, H9 = 33.6, 22.0
    seq = [("14", "move", "45", "90"), ("15", "slide", "45", "90"), ("16", "count", None, "90"),
           ("17", "move", "90", "60"), ("18", "slide", "90", "60"), ("19", "count", None, "60"),
           ("20", "guess", None, "45"),
           ("21", "move", "60", "45"), ("22", "slide", "60", "45"), ("23", "count", None, "45")]
    for n, kind, old, new in seq:
        o = []
        entry = {"page": 9, "kind": "try", "step": n, "parts_in_state": ["stand", "mirror", "mirror"],
                 "parts_drawn": ["stand", "mirror", "mirror"]}
        if kind == "move":
            pl = top_frame(W9, H9, 0.0, None, x_lo=-24, x_hi=100, y_lo=-20, y_hi=96)
            a0, a1 = L.ANG[old], L.ANG[new]
            o.append(paper_rect(pl))
            o.append(stand_plan(pl, marks=False))
            o.append(L.mirror_plan(pl, 0.0) + L.mirror_plan(pl, a0, ghost=True) + L.mirror_plan(pl, a1))
            # curved arrow round O from the old mirror to the new one, ending at the new slot's mouth (features.json)
            mouth = FEAT[("stand", f"slot_{new}_mouth")]
            rr = math.hypot(mouth[0], mouth[1]) + 30.0
            c = pl(0, 0)
            o.append(curved(c[0], c[1], pl.s * rr, -a0, -a1, 0.7, 4.0))
            tipw = (rr * math.cos(math.radians(a1)), rr * math.sin(math.radians(a1)))
            o.append(hold_hand(pl))
            lp = pl(96 * math.cos(math.radians(a1)) + (6 if new != "90" else 9), 96 * math.sin(math.radians(a1)) - (4 if new != "90" else 6))
            o.append(ring_label(min(lp[0], W9 - 5), max(lp[1], 5.0), new))
            entry["arrows"] = [{"target": f"the mirror in slot {new} (mirror.bottom_edge in stand.slot_{new}; arrow on the moving mirror, 30 mm out from the slot mouth)",
                                "tip_gap_mm": 0.0}]
            entry["hides"] = "top view: only the real arrow could show; the paper under the V is left empty here"
        elif kind == "slide":
            pl = top_frame(W9, H9, 0.0, None, x_lo=-24, x_hi=100, y_lo=-20, y_hi=96)
            s0, s1 = np.array(spot(old)), np.array(spot(new))
            d = s1 - s0
            o.append(paper_rect(pl, 0, 0, ghost=True) + paper_rect(pl, d[0], d[1]))
            o.append(real_arrow(pl, s0[0], s0[1], arrow_dir(old), col="#b8bec5"))
            o.append(real_arrow(pl, s1[0], s1[1], arrow_dir(new)))
            o.append(stand_plan(pl, marks=False) + L.mirror_plan(pl, 0.0) + L.mirror_plan(pl, L.ANG[new]))
            p0, p1 = pl(*s0), pl(*s1)
            u = (p1[0] - p0[0], p1[1] - p0[1])
            ln = math.hypot(*u)
            t1 = (p1[0] - u[0] / ln * 1.2, p1[1] - u[1] / ln * 1.2)
            o.append(motion(p0[0], p0[1], t1[0], t1[1], 0.6, 2.2))
            o.append(hold_hand(pl))
            entry["arrows"] = [{"target": f"stand.drawing_spot_{new} (the paper slides; the arrow's middle ends here)", "tip_gap_mm": gap(t1, p1)}]
            entry["hides"] = "from above only the real arrow shows (oracle seen_from_30cm_above_paper)"
        elif kind == "count":
            b, info = side_view(new, W9, H9, 0.0, ringed=True)
            o.append(b)
            entry["arrows"] = [{"target": f"stand.eye_{new} (the open eye)", "tip_gap_mm": 0.0}]
            entry["hides"] = "the space between the mirrors is covered by a '?': no copy and no count"
        else:
            o.append(f'<rect x="4" y="3" width="17" height="15" rx="1.2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
            o.append(label(12.5, 9.5, "45", LAB, "middle", INK, 800, False))
            o.append(qmark(12.5, 17.0, 7.0))
            o.append(pencil(20.5, 15.0, 0.75, -40))
            entry.update({"parts_drawn": [], "omitted_named_in_caption": ["stand", "mirror"],
                          "hides": "a card with 45 and a '?': the child's own guess"})
        save(f"try-{n}.svg", W9, H9, "".join(o), entry)

    # ---- steps 25-27 (page 10, Try it 3: test the slot you chose with a drawn candle; C23, round 1). The chosen slot is
    # the child's: no picture names one (the new slot is a '?' ring), and no copy is drawn (page 10 is before the reveal)
    W10, H10 = 20.0, 18.0
    pl = top_frame(W10, H10, 0.0, None, x_lo=-24, x_hi=100, y_lo=-20, y_hi=96)
    o = [paper_rect(pl), stand_plan(pl, marks=False), L.mirror_plan(pl, 0.0), L.mirror_plan(pl, 45.0, ghost=True)]
    for k in ("60", "90"):
        o.append(L.mirror_plan(pl, L.ANG[k], ghost=True))
    c = pl(0, 0)
    rr = math.hypot(*FEAT[("stand", "slot_90_mouth")][:2]) + 30.0
    o.append(curved(c[0], c[1], pl.s * rr, -45.0, -88.0, 0.7, 4.0))
    o.append(hold_hand(pl))
    q = pl(70, 70)
    o.append(ring_label(q[0] + 4.0, q[1] + 2.0, "?"))
    save("try-25.svg", W10, H10, "".join(o), {"page": 10, "kind": "try", "step": "25", "parts_in_state": ["stand", "mirror", "mirror"],
                                             "parts_drawn": ["stand", "mirror", "mirror"],
                                             "arrows": [{"target": "the moving mirror, from slot 45 towards the slot the child chose (ghosts in 60 and 90)", "tip_gap_mm": 0.0}],
                                             "hides": "the chosen slot is the child's: a '?' ring, no slot named; top view, no copy"})
    # Q r2 (fx-r5-OP-2-2): the state after step 25: mirror A solid, the second mirror drawn as the try-25 dashed set
    # (45, 60, 90: the child's slot is not named, page 10 is before the reveal), the arrow and the candle on the middle
    # line inside every one of those Vs, the candle a clear gap from every mirror line
    o = [paper_rect(pl), stand_plan(pl, marks=False), L.mirror_plan(pl, 0.0)]
    for k in ("45", "60", "90"):
        o.append(L.mirror_plan(pl, L.ANG[k], ghost=True))
    sx, sy = spot("45")
    o.append(real_arrow(pl, sx, sy, arrow_dir("45")))
    cr, ca = 84.0, math.radians(22.5)
    cp = pl(cr * math.cos(ca), cr * math.sin(ca))
    o.append(candle_mark(cp[0], cp[1], 4.2))
    o.append(pencil(cp[0] + 1.6, cp[1] + 0.6, 0.6, -40))
    q = pl(70, 70)
    o.append(ring_label(q[0] + 4.0, q[1] + 2.0, "?"))
    save("try-26.svg", W10, H10, "".join(o), {"page": 10, "kind": "try", "step": "26", "parts_in_state": ["stand", "mirror", "mirror"],
                                             "parts_drawn": ["stand", "mirror", "mirror"],
                                             "arrows": [{"target": "the candle drawn next to the real arrow (the pencil tip)", "tip_gap_mm": 0.3}],
                                             "hides": "the second mirror is in the child's chosen slot: only a '?'; no copy"})
    b, info = side_view("45", W10, H10, 0.0, ringed=False)
    o = [b]
    sp_ = FEAT[("stand", "drawing_spot_45")]
    ap = info["P"](math.hypot(sp_[0], sp_[1]) + 8.0, 0.0)
    o.append(candle_mark(ap[0], ap[1] - 2.2, 4.0))
    o.append(ring_label(info["P"](-8, 0)[0] + 3.0, 5.5, "?"))
    save("try-27.svg", W10, H10, "".join(o), {"page": 10, "kind": "try", "step": "27", "parts_in_state": ["stand", "mirror", "mirror"],
                                             "parts_drawn": ["stand", "mirror", "mirror"],
                                             "arrows": [{"target": "the open eye (features eye_*)", "tip_gap_mm": 0.0}],
                                             "hides": "the space between the mirrors is covered by a '?': no copy and no count; the slot is a '?' ring"})


# ---------------------------------------------------------------- guess cards (pages 6 and 10): empty Vs, differ by shape
def vee(cx, cy, ang, r, sw=1.1, arc=True, lab=None, size=LAB):
    """two mirror lines from the corner (cx, cy), opening upwards round the vertical, angle ang"""
    a0, a1 = math.radians(90 + ang / 2), math.radians(90 - ang / 2)
    p0 = (cx + r * math.cos(a0), cy - r * math.sin(a0))
    p1 = (cx + r * math.cos(a1), cy - r * math.sin(a1))
    o = (f'<path d="M{p0[0]:.2f},{p0[1]:.2f} L{cx:.2f},{cy:.2f} L{p1[0]:.2f},{p1[1]:.2f}" fill="none" stroke="{MIST}" '
         f'stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
    if arc:
        ra = r * 0.32
        q0 = (cx + ra * math.cos(a0), cy - ra * math.sin(a0))
        q1 = (cx + ra * math.cos(a1), cy - ra * math.sin(a1))
        o += f'<path d="M{q0[0]:.2f},{q0[1]:.2f} A{ra:.2f},{ra:.2f} 0 0 1 {q1[0]:.2f},{q1[1]:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
    if lab:
        o += label(cx, cy - r * 0.62, lab, size, "middle", INK, 800)
    return o


def guess_cards(save):
    w, h = 48.0, 26.0
    frame = f'<rect x="0.3" y="0.3" width="{w - 0.6}" height="{h - 0.6}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
    save("guess-90.svg", w, h, frame + vee(w / 2, h - 3, 90, 19, 1.3, True, "90"),
         {"page": 6, "kind": "guess", "parts_in_state": [], "parts_drawn": [], "hides": "an empty wide V: no arrow and no copy"})
    o = [frame]
    for i, a in enumerate((90, 60, 45)):
        cx = 9.0 + i * 15.0
        o.append(vee(cx, h - 4, a, 10.0, 1.0, False))
        if i < 2:
            o.append(label(cx + 7.4 + 0.6 * i, h - 3.5, "=", 5.0, "middle", INK, 800))
    save("guess-same.svg", w, h, "".join(o),
         {"page": 6, "kind": "guess", "parts_in_state": [], "parts_drawn": [], "hides": "three empty Vs with '=': no arrow and no copy"})
    save("guess-45.svg", w, h, frame + vee(w / 2, h - 3, 45, 21, 1.3, True, "45"),
         {"page": 6, "kind": "guess", "parts_in_state": [], "parts_drawn": [], "hides": "an empty narrow V: no arrow and no copy"})
    # page 10: the same three cards to tick again, each with its tick box and label, and the write-in spaces for the
    # three counts (form labels drawn in the figure, 11.3 pt)
    import re as _re
    W, Hc = 182.0, 25.0
    o = []
    for i, (kind, lab) in enumerate((("90", "A  90"), ("same", "B  all the same"), ("45", "C  45"))):
        x0 = i * 62.0 + 6.0
        cw, ch = 44.0, 18.0
        o.append(f'<rect x="{x0 + 0.3:.2f}" y="0.3" width="{cw - 0.6}" height="{ch - 0.6}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
        if kind == "same":
            for j, (a, cxo, eq) in enumerate(((90, 9.0, 17.0), (60, 23.5, 31.0), (45, 37.0, None))):
                o.append(vee(x0 + cxo, ch - 3, a, 10.0, 1.0, False))
                if eq:
                    o.append(label(x0 + eq, ch / 2 + 3.0, "=", 5.0, "middle", INK, 800))
        else:
            o.append(vee(x0 + cw / 2 - 5, ch - 2, float(kind), 15.0 if kind == "45" else 13.0, 1.2, True, None))
            o.append(label(x0 + cw - 9, ch / 2 + 2.5, kind, LAB, "middle", INK, 800))
        o.append(f'<rect x="{x0 + 1:.2f}" y="19.6" width="4.6" height="4.6" rx="0.6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>')
        o.append(label(x0 + 7.5, 23.6, lab, LAB, "start", INK, 700, False))
    save("tick-cards.svg", W, Hc, "".join(o),
         {"page": 10, "kind": "guess", "parts_in_state": [], "parts_drawn": [],
          "hides": "the three empty guess cards again, each with an empty tick box: no arrow and no copy"})
    # count-spaces.svg (page 10's second copy of the counts) was dropped in round 1 (C67): the counts are written on the
    # page 9 card, and the 9-12 child copies them once into the Logbook (step 24)


# ---------------------------------------------------------------- science (page 13, after the reveal)
def reflect(p, ang):
    a = math.radians(2 * ang)
    c, s = math.cos(a), math.sin(a)
    return np.array([c * p[0] + s * p[1], s * p[0] - c * p[1]])


def images(theta, P, D):
    """the real arrow (middle P, head direction D) and every copy two mirrors on the rays 0 and theta make"""
    seen = [(P, D)]
    todo = [(P, D)]
    while todo:
        p, d = todo.pop()
        for ln in (0.0, theta):
            q = reflect(p, ln)
            e = reflect(p + d, ln) - q
            if all(np.linalg.norm(q - r) > 1.0 for r, _ in seen):
                seen.append((q, e))
                todo.append((q, e))
    return seen


def hit(a, b, ang):
    """where the segment a-b crosses the line through O at angle ang"""
    n = np.array([-math.sin(math.radians(ang)), math.cos(math.radians(ang))])
    da, db = a @ n, b @ n
    t = da / (da - db)
    return a + t * (b - a)


def why(save, k):
    theta = L.ANG[k]
    w, h = 44.0, 44.0
    R = 116.0                       # the ring of copies (65 mm) and the eye (110 mm from the corner) both inside
    pl = Plan(min((w - 2) / (2 * R), (h - 2) / (2 * R)), w / 2, h / 2)
    o = [f'<circle cx="{w / 2}" cy="{h / 2}" r="{pl.s * 65:.2f}" fill="none" stroke="#d5dae0" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>']
    sx, sy = spot(k)
    P = np.array([sx, sy])
    D = np.array([math.cos(math.radians(theta / 2 + 90)), math.sin(math.radians(theta / 2 + 90))]) * 10.0
    imgs = images(theta, P, D)
    for q, d in imgs[1:]:
        o.append(real_arrow(pl, q[0], q[1], math.degrees(math.atan2(d[1], d[0])), col=SKY, w=0.45))
    o.append(stand_plan(pl, marks=False) + L.mirror_plan(pl, 0.0) + L.mirror_plan(pl, theta))
    o.append(real_arrow(pl, sx, sy, theta / 2 + 90, w=0.55))
    # light paths to the eye (features eye_k, in plan): one bounce off mirror A, two bounces (mirror theta, then mirror A)
    ex, ey, _ = FEAT[("stand", f"eye_{k}")]
    E = np.array([ex, ey])
    if k == "90":
        # M41 (round 1): with the eye exactly on the middle line, the two-bounce path at 90 runs through the corner and
        # reads as light coming out of it; the eye is drawn 12 mm to one side (inside the spec's +-15 mm window), so the
        # arrow -> mirror -> mirror -> eye legs show
        bis = math.radians(theta / 2)
        E = E + 12.0 * np.array([-math.sin(bis), math.cos(bis)])
    P1 = reflect(P, 0.0)
    Q = hit(E, P1, 0.0)
    P2 = reflect(reflect(P, theta), 0.0)
    Q1 = hit(E, P2, 0.0)
    Q2 = hit(Q1, reflect(P, theta), theta)
    for path, col in (([P, Q, E], CORAL), ([P, Q2, Q1, E], PLUM)):
        pts = [pl(*p) for p in path]
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.45" stroke-dasharray="1.1 0.7"/>')
        for a, b in zip(pts, pts[1:]):      # an arrowhead on every leg: arrow -> mirror (-> mirror) -> eye (M41, round 1)
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            u = (b[0] - a[0], b[1] - a[1])
            ln = math.hypot(*u)
            if ln < 1.2:
                continue
            hl = min(1.5, ln * 0.3)
            o.append(arrow(m[0] - u[0] / ln * hl, m[1] - u[1] / ln * hl, m[0] + u[0] / ln * hl, m[1] + u[1] / ln * hl, 0.45, 1.6, col))
    ep = pl(*E)
    o.append(eye(ep[0], ep[1], 0.75, -1))
    c = pl(0, 0)
    o.append(label(c[0] + 6.5, c[1] - 1.2, k, LAB, "middle", INK, 800))
    save(f"why-{k}.svg", w, h, "".join(o), {"page": 13, "kind": "science", "parts_in_state": ["stand", "mirror", "mirror"],
                                            "parts_drawn": ["stand", "mirror", "mirror"], "shows_answer": True,
                                            "hides": "nothing: page 13 is after the reveal (page 11)"})
    return len(imgs)


def run(save):
    try_figs(save)
    guess_cards(save)
    n90, n45 = why(save, "90"), why(save, "45")
    assert (n90, n45) == (ORC["count_90"], ORC["count_45"]), (n90, n45)
    return []
