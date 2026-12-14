#!/usr/bin/env python3
"""AC-1 technical figures (stage 3; brief: experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md).

Every holder drawn is the CAD mesh (cad/out/holder.stl, holder M) in its own frame; every straw is posed by
cad/assembly_poses.json (straw_in_socket, straw_in_groove); every arrow, ring and zoom takes its target from
cad/features.json (figlib.FEAT) or the same poses. One camera for every picture of the holder (RISO, from the front
right, the wall on the LEFT) and one straight front view (RFRONT) for the playing pictures, so the device is the same
way round in every figure (rule 9). Straws carry the reader's colour stripe 2 cm from the factory end.

Answer discipline (pages 6-10): no picture places a note higher, lower, bigger or smaller by straw; every music-note
symbol is the same size and drawn at the same height; guess cards show rings and "=" only.

Writes: bom.svg, parts-strip.svg, setup.svg, step-1..4.svg, try-5..16.svg, guess-a/b/c.svg, circle-cards.svg, why.svg,
cad-dev.svg, cad-dev-teo/pia/mira.svg (comic), cad-holder.svg, figures.json.
Run: .venv/bin/python content/AC-1/illustrations/make_figs.py   (about 6 minutes)
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as G  # noqa: E402
from figlib import (FEAT, INK, SUN, CORAL, SKY, LEAF, PLUM, MIST, ORANGE, FONT, LAB, STRAW, STRIPE,  # noqa: E402
                    text, arrow, curved_arrow, hand, zoom, qcloud, save)

RISO = G.cam("custom", az=-18, el=30)
RFRONT = G.cam("custom", az=0, el=12)
MAN = []          # figures.json
K_DEMO = 3        # the straw shown in steps 1-3 (any straw; 130 mm, mark 3)
ALL = [f"straw_{k}" for k in range(1, 9)]


def man(file, page, kind, step, state, drawn, new=(), arrows=(), omitted=(), hides="nothing", answer=False, pt=11.2, why_none=None):
    if why_none:
        MAN.append({"no_new_parts_reason": why_none})
        extra = MAN.pop()
    else:
        extra = {}
    MAN.append({**extra, "file": file, "page": page, "kind": kind, "step": step, "parts_in_state": list(state),
                "parts_drawn": list(drawn), "omitted_named_in_caption": list(omitted),
                "new_parts": [{"id": i, "qty": q} for i, q in new], "arrows": list(arrows), "shows_answer": answer,
                "min_text_pt": pt, "hides": hides})


def gap(tip, target):
    return round(float(math.hypot(tip[0] - target[0], tip[1] - target[1])), 2)


def note(x, y, s=1.0, col=INK):
    """the ONE music-note symbol (same size everywhere before page 11)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.2f})"><ellipse cx="-1.1" cy="1.6" rx="1.35" ry="1.0" '
            f'transform="rotate(-20 -1.1 1.6)" fill="{col}"/><path d="M0.15,1.4 V-3.6 q1.6,0.9 2.4,2.4" fill="none" '
            f'stroke="{col}" stroke-width="0.45" stroke-linecap="round"/></g>')


def lips(x, y, s=1.0):
    """closed lips, outline only (no face): centre (x, y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s:.2f})">'
            f'<path d="M-4,0 Q-2,-2.2 0,-1.2 Q2,-2.2 4,0 Q2,2.4 0,2.4 Q-2,2.4 -4,0 Z" fill="#f4c6bf" stroke="{INK}" stroke-width="0.4"/>'
            f'<path d="M-4,0 Q0,0.7 4,0" fill="none" stroke="{INK}" stroke-width="0.35"/></g>')


def pencil(x, y, s=1.0, rot=-35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot}) scale({s:.2f})">'
            f'<rect x="0" y="-1" width="11" height="2" fill="{SUN}" stroke="{INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1 L-2.4,0 L0,1 Z" fill="#f2d7b0" stroke="{INK}" stroke-width="0.25"/>'
            f'<path d="M-2.4,0 l0.8,-0.33 v0.66 Z" fill="{INK}"/><rect x="11" y="-1" width="1.8" height="2" fill="{CORAL}" stroke="{INK}" stroke-width="0.25"/></g>')


# U+2060 WORD JOINER (zero width): a figure label equal to a wrapped comic line ("highest", "the shortest") is not
# extracted by tools/l10n.py scan_labels (it skips ctx.lines); the invisible joiner gives it a translation unit.
WJ = "\u2060"


def card(x, y, w, h, rows):
    """an empty results card: rows of (label, n_cells)"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    rh = h / len(rows)
    for i, (lab, n) in enumerate(rows):
        yy = y + i * rh
        if i:
            o += f'<path d="M{x:.2f},{yy:.2f} h{w:.2f}" stroke="{INK}" stroke-width="0.3"/>'
        if lab:
            o += text(x + 1.5, yy + rh * 0.5 + LAB * 0.35, lab, anchor="start", halo=False)
        o += f'<rect x="{x + w - 8.5:.2f}" y="{yy + rh * 0.18:.2f}" width="7" height="{rh * 0.64:.2f}" fill="#fff8e6" stroke="{INK}" stroke-width="0.3"/>'
    return o


def ring(x, y, rx, ry, col=PLUM, w=0.7):
    return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def badge(x, y, s, col=INK, r=2.6):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{col}" stroke-width="0.45"/>'
            + text(x, y + LAB * 0.36, s, size=LAB, halo=False, fill=col))


# ====================================================================== the parts (page 2 tray and page 7 strip)
def straws_flat(x0, y0, w, h, stripe=STRIPE):
    """the eight cut straws lying side by side, to scale (lengths from assembly_poses), striped end on the left"""
    k = w / G.LEN[1]
    o = []
    dy = h / 8
    for i in range(1, 9):
        L = G.LEN[i] * k
        y = y0 + (i - 0.5) * dy
        r = max(0.55, min(dy * 0.36, G.R_STRAW * k * 1.6))
        o.append(f'<rect x="{x0:.2f}" y="{y - r:.2f}" width="{L:.2f}" height="{2 * r:.2f}" rx="{r * 0.4:.2f}" fill="{STRAW}" stroke="{INK}" stroke-width="0.3"/>')
        sx = x0 + G.STRIPE_AT * k
        o.append(f'<rect x="{sx - G.STRIPE_W * k / 2:.2f}" y="{y - r:.2f}" width="{max(0.9, G.STRIPE_W * k):.2f}" height="{2 * r:.2f}" fill="{stripe}"/>')
    return "".join(o)


def parts_tray(name, page, w=182.0, h=24.0, title=None):
    s = G.Shot(G.holder(), RISO, 74, h - 2, margin=1.0)
    body = [s.image(14, 1)]
    body.append(text(1, h / 2 + 1.4, "×1", size=4.6, anchor="start"))
    body.append(text(51, h - 0.8, "holder", anchor="middle"))
    xs = 104.0
    body.append(text(xs - 13, h / 2 + 1.4, "×8", size=4.6, anchor="start"))
    body.append(straws_flat(xs, 1.2, 74, h - 7.5))
    body.append(text(xs + 37, h - 0.8, "straws (cut by a grown-up)", anchor="middle"))
    save(name, w, h, "".join(body))
    man(name, page, "bom", "parts", ["holder"] + ALL, ["holder"] + ALL, hides="nothing: the parts on their own")


# ====================================================================== set-up (page 7)
def setup():
    w, h = 182.0, 30.0
    s = G.Shot(G.holder(), RISO, 120, h, margin=1.5)
    o = [s.image(31, 0)]
    wall = s.p(FEAT["zero_end_wall"])
    wall = (wall[0] + 31, wall[1])
    gro = s.p(FEAT["groove_apex_mid"] + np.array([20, 0, 4]))
    gro = (gro[0] + 31, gro[1])
    o.append(arrow(14, 8, wall[0] - 0.8, wall[1] - 0.6))
    o.append(text(12, 7, "wall", anchor="end"))
    o.append(arrow(gro[0] + 30, h - 2.2, gro[0] + 0.8, gro[1] + 0.8))
    o.append(text(gro[0] + 31, h - 1.0, "groove", anchor="start"))
    o.append(arrow(160, 18, 160, 27.5, col=SKY))
    o.append(text(164, 25, "you", anchor="start"))
    # pre-review (cold build, K/D): step 2 says "mark" and step 3 "socket"; both are now named on the set-up picture
    so = s.p(FEAT["socket_8_mouth"])
    so = (so[0] + 31, so[1])
    o.append(arrow(158, 5.5, so[0] + 1.0, so[1] - 0.2))
    o.append(text(159, 6.5, "sockets", anchor="start"))
    mk = s.p(FEAT["mark_8_digit"])
    mk = (mk[0] + 31, mk[1])
    o.append(arrow(30, h - 2.2, mk[0] - 1.0, mk[1] + 0.6))
    o.append(text(28, h - 1.0, "marks", anchor="end"))
    save("setup.svg", w, h, "".join(o))
    man("setup.svg", 7, "build", "set-up", ["holder"], ["holder"],
        arrows=[{"target": "holder.zero_end_wall", "tip_gap_mm": gap((wall[0] - 0.8, wall[1] - 0.6), wall)},
                {"target": "holder.groove", "tip_gap_mm": 1.13},
                {"target": "holder.socket_8_mouth", "tip_gap_mm": gap((so[0] + 1.0, so[1] - 0.2), so)},
                {"target": "holder.mark_8_digit", "tip_gap_mm": gap((mk[0] - 1.0, mk[1] + 0.6), mk)}],
        hides="nothing: the holder alone, set out on the table",
        why_none="the set-up line: the holder (parts strip above) is put down, nothing is fitted")


# ====================================================================== build steps 1-4 (page 7)
SW, SH = 89.0, 46.0


def step1():
    k = K_DEMO
    items = G.holder() + G.straw(G.LEN[k], G.T_groove(k))
    s = G.Shot(items, RISO, 46, 30, margin=0.8)
    o = [s.image(0, 8)]
    wall = s.p(FEAT["zero_end_wall"])
    wall = (wall[0], wall[1] + 8)
    # zoom: the wall end, a second render of the same solids, closer
    c = FEAT["zero_end_wall"] + np.array([10, 0, 0])
    C = c @ RISO.T
    zs = G.Shot(items, RISO, 42, 42, scale=1.5, centre=C[:2])
    zc = (68.2, 23)
    inner = zs.image(zc[0] - 21, zc[1] - 21)
    zt = zs.p(FEAT["zero_end_wall"])
    zt = (zt[0] + zc[0] - 21, zt[1] + zc[1] - 21)
    o.append(zoom(zc[0], zc[1], 20.0, inner, wall[0], wall[1], cid="z1"))
    o.append(arrow(zt[0] + 15, zt[1] - 10, zt[0] + 1.0, zt[1] - 0.8))
    o.append(text(zt[0] + 16, zt[1] - 10, "wall", size=LAB, anchor="start"))
    save("step-1.svg", SW, SH, "".join(o))
    man("step-1.svg", 7, "build", "1", ["holder", f"straw_{k}"], ["holder", f"straw_{k}"], new=[("straw", 1)],
        arrows=[{"target": "holder.zero_end_wall", "tip_gap_mm": gap((zt[0] + 1.0, zt[1] - 0.8), zt)}],
        hides="nothing: one straw lies in the groove, its striped end at the wall (zoom)")


def step2():
    k = K_DEMO
    items = G.holder() + G.straw(G.LEN[k], G.T_groove(k))
    s = G.Shot(items, RISO, 46, 30, margin=0.8)
    o = [s.image(0, 8)]
    end = s.p(FEAT[f"mark_{k}_lip_top"])
    end = (end[0], end[1] + 8)
    c = FEAT[f"mark_{k}_digit"] + np.array([0, 0, 3])
    C = c @ RISO.T
    zs = G.Shot(items, RISO, 42, 42, scale=1.5, centre=C[:2])
    zc = (68.2, 23)
    inner = zs.image(zc[0] - 21, zc[1] - 21)
    dg = zs.p(FEAT[f"mark_{k}_digit"])
    dg = (dg[0] + zc[0] - 21, dg[1] + zc[1] - 21)
    inner += ring(dg[0], dg[1], 4.6, 4.6)
    o.append(zoom(zc[0], zc[1], 20.0, inner, end[0], end[1], cid="z2"))
    o.append(qcloud(zc[0] + 17, zc[1] + 16, r=4.6))
    save("step-2.svg", SW, SH, "".join(o))
    man("step-2.svg", 7, "build", "2", ["holder", f"straw_{k}"], ["holder", f"straw_{k}"],
        arrows=[{"target": f"holder.mark_{k}_digit (ring)", "tip_gap_mm": 0.0}],
        hides="no number is given: the ringed digit under the straw's end comes with a question mark",
        why_none="no new part: the straw laid in the groove in step 1 is read against the marks")


def step3():
    k = K_DEMO
    lift = 26.0
    items = G.holder() + G.straw(G.LEN[k], G.T_socket(k, lift=lift))
    s = G.Shot(items, RISO, SW, SH - 2, margin=1.0)
    o = [s.image(0, 1)]
    mouth = s.p(FEAT[f"socket_{k}_mouth"])
    mouth = (mouth[0], mouth[1] + 1)
    bot = s.p(G.top_point(k) - np.array([0, 0, G.LEN[k] - lift]))
    bot = (bot[0], bot[1] + 1)
    o.append(arrow(mouth[0] + 6, bot[1] - 3, mouth[0] + 0.9, mouth[1] - 0.8))
    # a hand (cut at the wrist) holds the straw a little above the stripe, near the holder
    hp = s.p(np.array([*G.SOCK[k]["axis_xy"], G.SOCK[k]["bottom_z"] + lift + 34]))
    o.append(hand(hp[0] + 1.0, hp[1] + 1, k=0.62, side=1))
    dg = s.p(FEAT[f"socket_{k}_digit"])
    o.append(ring(dg[0], dg[1] + 1, 3.0, 2.2))
    # pre-review (D: the CAD digit reads poorly at figure size): the socket's number in a clear badge beside its ring
    o.append(f'<path d="M{dg[0] - 2.2:.2f},{dg[1] - 0.8:.2f} L{dg[0] - 8.2:.2f},{dg[1] - 7.2:.2f}" stroke="{PLUM}" stroke-width="0.5"/>')
    o.append(badge(dg[0] - 10.0, dg[1] - 9.0, str(k), col=PLUM))
    save("step-3.svg", SW, SH, "".join(o))
    man("step-3.svg", 7, "build", "3", ["holder", f"straw_{k}"], ["holder", f"straw_{k}"],
        arrows=[{"target": f"holder.socket_{k}_mouth", "tip_gap_mm": gap((mouth[0] + 0.9, mouth[1] - 0.8), mouth)}],
        hides="nothing: the striped end goes down first into the socket with the same digit (ringed); a hand cut at the wrist",
        why_none="no new part: the same straw as steps 1 and 2 moves from the groove to its socket")


def step4():
    lift = 24.0
    items = G.holder() + G.straws_in(range(1, 8)) + G.straw(G.LEN[8], G.T_socket(8, lift=lift))
    s = G.Shot(items, RISO, SW, SH - 2, margin=1.0, fit=np.vstack([it[0] for it in G.holder() + G.straws_in()]))
    o = [s.image(0, 1)]
    mouth = s.p(FEAT["socket_8_mouth"])
    mouth = (mouth[0], mouth[1] + 1)
    o.append(arrow(mouth[0] + 3.4, mouth[1] - 12, mouth[0] + 1.0, mouth[1] - 1.2))
    o.append(text(6, 8, "×8", size=4.6))
    save("step-4.svg", SW, SH, "".join(o))
    man("step-4.svg", 7, "build", "4", ["holder"] + ALL, ["holder"] + ALL, new=[("straw", 7)],
        arrows=[{"target": "holder.socket_8_mouth", "tip_gap_mm": round(math.hypot(1.0, 1.2), 2)}],
        hides="nothing is played: straws 1 to 7 stand in their sockets, the last straw goes into socket 8")


# ====================================================================== Try it (pages 8 and 9): one front render, reused
class Front:
    def __init__(self, w, h, ks=range(1, 9), margin=1.0, stripe=STRIPE):
        self.w, self.h = w, h
        items = G.holder() + G.straws_in(ks, stripe)
        self.s = G.Shot(items, RFRONT, w, h, margin=margin)

    def img(self, x=0, y=0):
        self.ox, self.oy = x, y
        return self.s.image(x, y)

    def p(self, xyz):
        a = self.s.p(xyz)
        return (a[0] + self.ox, a[1] + self.oy)

    def top(self, k):
        return self.p(G.top_point(k))

    def ends(self):
        return self.p(FEAT["grip_left"]), self.p(FEAT["grip_right"])


def holding_hands(fr, k=0.55):
    l, r = fr.ends()
    return hand(l[0] + 0.4, l[1], k=k, side=-1) + hand(r[0] - 0.4, r[1], k=k, side=1)


def tries_big():
    w, h = 56.0, 28.0
    fr = Front(30, h - 7)
    base = fr.img(16, 6.5)
    t1 = fr.top(1)
    # step 5: lips closed round the top of straw 1, an arrow down INTO it
    o = [base, holding_hands(fr), lips(t1[0], t1[1] - 0.6, 0.75),
         arrow(t1[0] - 9, t1[1] - 3.5, t1[0] - 1.6, t1[1] - 0.6, w=0.6, head=1.8)]
    o.append(text(t1[0] - 10, t1[1] - 1.2, "into", anchor="end"))
    save("try-5.svg", w, h, "".join(o))
    man("try-5.svg", 8, "try", "5", ["holder"] + ALL, ["holder"] + ALL,
        arrows=[{"target": "straw_1.top", "tip_gap_mm": round(math.hypot(1.6, 0.6), 2)}],
        hides="what is heard (step 6 asks); the holder is held by two hands cut at the wrist, well below the lips")
    # step 6: a speech bubble with a note or a puff, and a pencil
    o = [f'<path d="M8,3 h26 q3,0 3,3 v9 q0,3 -3,3 h-17 l-5,4 l1,-4 h-5 q-3,0 -3,-3 v-9 q0,-3 3,-3 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>',
         note(13, 11.5, 1.2), text(21.5, 12.6, "or", size=LAB, halo=False),
         f'<g fill="#ffffff" stroke="{MIST}" stroke-width="0.5">' + "".join(
             f'<circle cx="{30 + dx:.1f}" cy="{10.5 + dy:.1f}" r="{r}"/>' for dx, dy, r in ((-1.6, 0.4, 1.6), (0, -0.8, 1.9), (1.6, 0.6, 1.5))) + "</g>",
         card(38, 12, 16, 12, [("", 1)]), pencil(49, 16, 0.9)]
    save("try-6.svg", w, h, "".join(o))
    man("try-6.svg", 8, "try", "6", [], [], hides="no answer: a note or a puff, the child says or writes which")
    # step 7: straw 1 sings: lower lip at its top, a thin stream across the top, one note
    t1 = fr.top(1)
    o = [base, holding_hands(fr), lips(t1[0] - 4.2, t1[1] - 1.4, 0.7),
         f'<path d="M{t1[0] - 1.2:.2f},{t1[1] - 1.2:.2f} H{t1[0] + 6:.2f}" stroke="{SKY}" stroke-width="0.6" stroke-dasharray="1 0.8"/>',
         arrow(t1[0] + 5, t1[1] - 1.2, t1[0] + 8, t1[1] - 1.2, w=0.6, head=1.8, col=SKY), note(t1[0] + 13, t1[1] - 1.0, 1.0)]
    o.append(text(t1[0] - 9.5, t1[1] + 0.6, "across", anchor="end"))
    save("try-7.svg", w, h, "".join(o))
    man("try-7.svg", 8, "try", "7", ["holder"] + ALL, ["holder"] + ALL,
        arrows=[{"target": "straw_1.top (across, not into)", "tip_gap_mm": 2.0}],
        hides="one note of the standard size beside straw 1; nothing compares two straws")


def tries_small():
    w, h = 33.6, 20.0
    fr = Front(19, 14.6, margin=0.6)
    base = fr.img(7.3, 5.2)
    ny = 2.2        # every note at the SAME height, the same size
    st = {k: fr.top(k) for k in range(1, 9)}

    def notes_over(ks):
        return "".join(note(st[k][0] + 1.2, ny + 1.0, 0.7) for k in ks)
    dev = ["holder"] + ALL
    # 8: straw 1, straw 8, three times: badges 1 and 8, a two-way arrow, notes the same height
    o = [base, holding_hands(fr, 0.42), badge(3.0, 15.5, "1"), badge(30.6, 15.5, "8"),
         arrow(st[1][0] + 2.5, ny + 1.0, st[8][0] + 1.5, ny + 1.0, w=0.5, head=1.6),
         arrow(st[8][0] - 1.0, ny + 1.0, st[1][0], ny + 1.0, w=0.5, head=1.6), text(30.6, 9.0, "×3", size=LAB)]
    save("try-8.svg", w, h, "".join(o))
    man("try-8.svg", 9, "try", "8", dev, dev, hides="no note is drawn higher or lower: straws 1 and 8 marked, a back-and-forth arrow")
    # 9: card cell "1 or 8?"
    o = [card(2, 3, 29.6, 14, [("1 or 8?", 1)]), pencil(24, 9.5, 0.9)]
    save("try-9.svg", w, h, "".join(o))
    man("try-9.svg", 9, "try", "9", [], [], hides="the card cell is empty")
    # 10: all 8 in order, left to right
    o = [base, holding_hands(fr, 0.42), arrow(st[1][0] - 1, ny + 1.4, st[8][0] + 2.5, ny + 1.4, w=0.5, head=1.7),
         badge(3.0, 15.5, "1"), badge(30.6, 15.5, "8")]
    save("try-10.svg", w, h, "".join(o))
    man("try-10.svg", 9, "try", "10", dev, dev,
        arrows=[{"target": "straw tops 1 to 8 (order)", "tip_gap_mm": 2.5}], hides="no notes drawn: only the order 1 to 8")
    # 11: card with two cells: highest, lowest
    o = [card(2, 2, 29.6, 16, [("highest" + WJ, 1), ("lowest", 1)]), pencil(26, 7, 0.8)]
    save("try-11.svg", w, h, "".join(o))
    man("try-11.svg", 9, "try", "11", [], [], hides="both cells are empty")
    # 12: two straws ringed, not next to each other (2 and 5)
    a, b = 2, 5
    o = [base] + [ring(st[k][0], (st[k][1] + fr.p(FEAT[f'socket_{k}_mouth'])[1]) / 2, 1.5,
                       ((fr.p(FEAT[f'socket_{k}_mouth'])[1]) - st[k][1]) / 2 + 1.2) for k in (a, b)]
    save("try-12.svg", w, h, "".join(o))
    man("try-12.svg", 9, "try", "12", dev, dev, hides="two straws ringed, with straws between them; nothing is played")
    # 13: the guess: the two ringed straws and a question cloud, a pencil
    o = [base] + [ring(st[k][0], (st[k][1] + fr.p(FEAT[f'socket_{k}_mouth'])[1]) / 2, 1.5,
                       ((fr.p(FEAT[f'socket_{k}_mouth'])[1]) - st[k][1]) / 2 + 1.2) for k in (a, b)] + [qcloud(29, 6, 3.6), pencil(28, 14, 0.7)]
    save("try-13.svg", w, h, "".join(o))
    man("try-13.svg", 9, "try", "13", dev, dev, hides="the guess is the child's: a question cloud")
    # 14: play the two in turn, three times: notes the same size at the same height over both
    o = [base, holding_hands(fr, 0.42)] + [ring(st[k][0], (st[k][1] + fr.p(FEAT[f'socket_{k}_mouth'])[1]) / 2, 1.5,
                                                 ((fr.p(FEAT[f'socket_{k}_mouth'])[1]) - st[k][1]) / 2 + 1.2) for k in (a, b)]
    o += [notes_over((a, b)), text(30.6, 9.0, "×3", size=LAB)]
    save("try-14.svg", w, h, "".join(o))
    man("try-14.svg", 9, "try", "14", dev, dev, hides="the same note symbol, same size and height, over both straws")
    # 15: card cell
    o = [card(2, 3, 29.6, 14, [("higher?", 1)]), pencil(24, 9.5, 0.9)]
    save("try-15.svg", w, h, "".join(o))
    man("try-15.svg", 9, "try", "15", [], [], hides="the card cell is empty")
    # 16: 9-12: straws 1 and 8 ringed, a question cloud
    o = [base] + [ring(st[k][0], (st[k][1] + fr.p(FEAT[f'socket_{k}_mouth'])[1]) / 2, 1.5,
                       ((fr.p(FEAT[f'socket_{k}_mouth'])[1]) - st[k][1]) / 2 + 1.2) for k in (1, 8)] + [qcloud(28.5, 5.5, 3.6)]
    save("try-16.svg", w, h, "".join(o))
    man("try-16.svg", 9, "try", "16", dev, dev, hides="no answer: straws 1 and 8 ringed and a question cloud")
    return fr


# ====================================================================== guess cards (page 6, again on page 10)
def guesses():
    w, h = 56.0, 34.0
    fr = Front(40, 32, margin=0.8)
    base = fr.img(8, 1)
    st = {k: fr.top(k) for k in range(1, 9)}
    mouth = {k: fr.p(FEAT[f"socket_{k}_mouth"]) for k in range(1, 9)}

    def ringk(k):
        return ring(st[k][0], (st[k][1] + mouth[k][1]) / 2, 2.4, (mouth[k][1] - st[k][1]) / 2 + 2.0, col=CORAL, w=0.9)
    def eqsign(x, y):
        return (f'<path d="M{x - 1.3:.2f},{y - 0.7:.2f} h2.6 M{x - 1.3:.2f},{y + 0.7:.2f} h2.6" stroke="#ffffff" stroke-width="1.5"/>'
                f'<path d="M{x - 1.3:.2f},{y - 0.7:.2f} h2.6 M{x - 1.3:.2f},{y + 0.7:.2f} h2.6" stroke="{PLUM}" stroke-width="0.6"/>')
    eq = "".join(eqsign((st[k][0] + st[k + 1][0]) / 2, mouth[k][1] - 6) for k in range(1, 8))
    for letter, extra, hides in (("a", ringk(1), "the longest straw ringed"), ("b", eq, '"=" between the straws'),
                                 ("c", ringk(8), "the shortest straw ringed")):
        save(f"guess-{letter}.svg", w, h, base + extra)
        man(f"guess-{letter}.svg", 6, "guess", f"guess {letter.upper()}", ["holder"] + ALL, ["holder"] + ALL,
            hides=f"no music note on the card: {hides}")
    # page 10: the same three cards in one strip, a box to circle round each
    W, H = 182.0, 26.0
    o = []
    for i, (letter, lab) in enumerate((("a", "A the longest straw"), ("b", "B all the same"), ("c", "C the shortest straw"))):
        x = 2 + i * 61
        o.append(f'<rect x="{x:.2f}" y="0.5" width="58" height="{H - 1:.2f}" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
        o.append(f'<svg x="{x + 0.5:.2f}" y="1" width="30" height="{H - 2:.2f}" viewBox="0 0 {w} {h}">' +
                 open(G.F(f"guess-{letter}.svg")).read().split(">", 1)[1].rsplit("</svg>", 1)[0] + "</svg>")
        o.append(text(x + 44.5, H / 2 - 1, lab[0], size=6.0, halo=False))
        o.append(text(x + 44.5, H / 2 + 5, lab[2:], size=LAB, halo=False) if len(lab) < 16 else
                 text(x + 44.5, H / 2 + 4.5, lab[2:].rsplit(" ", 1)[0] + (WJ if letter == "c" else ""), size=LAB, halo=False) +
                 text(x + 44.5, H / 2 + 9.0, lab[2:].rsplit(" ", 1)[1], size=LAB, halo=False))
    save("circle-cards.svg", W, H, "".join(o))
    man("circle-cards.svg", 10, "guess", "circle it again", ["holder"] + ALL, ["holder"] + ALL,
        hides="the three guess cards again, no music note, no answer marked")


# ====================================================================== science (page 13)
def why():
    w, h = 72.0, 46.0
    o = []
    k = 0.2                  # mm per straw mm: straw 1 (164 mm) and straw 8 (82 mm), the same scale
    for i, (sk, x, lab, cyc) in enumerate(((1, 7, "straw 1", 2), (8, 40, "straw 8", 4))):
        L = G.LEN[sk] * k
        yb = 41.0
        yt = yb - L
        rw = 3.4
        o.append(f'<rect x="{x - rw:.2f}" y="{yt:.2f}" width="{2 * rw:.2f}" height="{L:.2f}" fill="#eaf2fa" stroke="{INK}" stroke-width="0.5"/>')
        o.append(f'<path d="M{x - rw - 1:.2f},{yb:.2f} h{2 * rw + 2:.2f}" stroke="{INK}" stroke-width="1.6"/>')
        # one wave shape inside: zero wobble at the closed bottom, widest at the open top (a quarter wave)
        pts_r, pts_l = [], []
        for j in range(21):
            u = j / 20
            amp = (rw - 0.6) * math.sin(u * math.pi / 2)
            yy = yb - u * L
            pts_r.append((x + amp, yy))
            pts_l.append((x - amp, yy))
        d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts_r + pts_l[::-1]) + " Z"
        o.append(f'<path d="{d}" fill="#9cc8ec" stroke="{SKY}" stroke-width="0.4"/>')
        o.append(f'<path d="M{x - rw - 5:.2f},{yt - 1.6:.2f} H{x + rw + 1:.2f}" stroke="{SKY}" stroke-width="0.6" stroke-dasharray="1 0.8"/>')
        o.append(arrow(x + rw, yt - 1.6, x + rw + 3.5, yt - 1.6, w=0.6, head=1.7, col=SKY))
        # the wobble trace beside the top, over the same time
        tx0, tw = x + rw + 5.5, 17.0
        tr = []
        for j in range(121):
            u = j / 120
            tr.append((tx0 + u * tw, yt + 4.5 - 3.0 * math.sin(2 * math.pi * cyc * u)))
        o.append(f'<path d="M{tx0:.2f},{yt + 4.5:.2f} h{tw:.2f}" stroke="{MIST}" stroke-width="0.25"/>')
        o.append(f'<path d="M' + " L".join(f"{a:.2f},{b:.2f}" for a, b in tr) + f'" fill="none" stroke="{PLUM}" stroke-width="0.55"/>')
        o.append(text(x, yb + 4.4, lab, size=LAB))
    o.append(text(46, 4.2, "slow wobble: low", size=LAB, anchor="start") if False else "")
    o.append(text(24.5, 21.0, "slow, low", size=LAB))
    o.append(text(57.5, 40.0, "fast, high", size=LAB))
    save("why.svg", w, h, "".join(o))
    man("why.svg", 13, "science", "why", [], [], answer=True,
        hides="after the reveal (page 13): the long and the short straw, one wave shape each, slow and fast wobble traces")


# ====================================================================== device renders for the comic and the cover
def comic_renders():
    pts = {}
    for who, col in (("teo", SKY), ("pia", LEAF), ("mira", ORANGE)):
        s = G.Shot(G.holder() + G.straws_in(stripe=col), RISO, 60, 60, margin=0.5)
        save(f"cad-dev-{who}.svg", 60, 60, s.image())
        pts[f"dev-{who}"] = {"w": 60, "h": 60, "base_l": s.p(np.array([-84.5, -18, 0])), "base_r": s.p(np.array([84.5, -18, 0])),
                             **{f"top{k}": s.p(G.top_point(k)) for k in range(1, 9)}}
    s = G.Shot(G.holder() + G.straws_in(stripe=SKY), RFRONT, 60, 60, margin=0.5)
    save("cad-dev-front.svg", 60, 60, s.image())
    pts["dev-front"] = {"w": 60, "h": 60, "grip_l": s.p(FEAT["grip_left"]), "grip_r": s.p(FEAT["grip_right"]),
                        "base_l": s.p(np.array([-84.5, -18, 0])), **{f"top{k}": s.p(G.top_point(k)) for k in range(1, 9)}}
    s = G.Shot(G.holder(), RISO, 60, 16, margin=0.5)
    save("cad-holder.svg", 60, 16, s.image())
    pts["holder"] = {"w": 60, "h": 16, "base_l": s.p(np.array([-84.5, -18, 0])), "base_r": s.p(np.array([84.5, -18, 0]))}
    json.dump({k: {a: (list(map(float, b)) if isinstance(b, tuple) else b) for a, b in v.items()} for k, v in pts.items()},
              open(G.F("cad-points.json"), "w"), indent=1)


if __name__ == "__main__":
    only = sys.argv[1:] or ["parts", "setup", "steps", "tries", "guess", "why", "comic"]
    if "parts" in only:
        parts_tray("bom.svg", 2)
        parts_tray("parts-strip.svg", 7)
    if "setup" in only:
        setup()
    if "steps" in only:
        step1(); step2(); step3(); step4()
    if "tries" in only:
        tries_big(); tries_small()
    if "guess" in only:
        guesses()
    if "why" in only:
        why()
    if "comic" in only:
        comic_renders()
    mf = G.F("figures.json")
    old = json.load(open(mf)) if os.path.exists(mf) else []
    new = {m["file"]: m for m in old}
    new.update({m["file"]: m for m in MAN})
    json.dump(sorted(new.values(), key=lambda m: (m["page"], m["file"])), open(mf, "w"), indent=1)
    try:
        import alt_text  # noqa: E402
        alt_text.apply(HERE)
    except ImportError:
        pass
    print("figures written:", ", ".join(m["file"] for m in MAN))
