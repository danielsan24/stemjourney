#!/usr/bin/env python3
"""OP-2 CAD renders used inside the story, on the cover and on page 14 (design/COMIC_HOWTO.md §1.2).

The stand and the mirrors are the CAD solids of experiments/OP-2/cad/op_2.py, posed by op_2.mirror_posed (figlib.wrapped
lays the foil and the tape on the posed mirror); the whole assembly is turned about the corner of the V so the story can
look at it from behind (taped backs to the reader) or from the open end. No reflection is ever rendered: the foil is
plain grey. The ring insets (ring-*.svg) are top views of the stand with the real arrow and the copies placed by the
same mirror geometry as the page-13 science diagrams (make_figs_try.images); they are used only on pages 11-12, after
the reveal, and on page 13.

Writes: cad-dev-flat.svg (stand, two bare mirrors lying beside it), cad-dev-back45.svg (slots A and 45, from behind),
cad-dev-open45.svg / cad-dev-open60.svg (from the open end), cad-mirror-foil.svg (one wrapped mirror, foil side),
ring-45-wobbly.svg, ring-45.svg, ring-60-candles.svg, ring-45-free.svg (page 14 helper).

Run: .venv/bin/python content/OP-2/illustrations/make_comic_figs.py   (OP2_RERENDER=1 renders the CAD again)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import figlib as L  # noqa: E402
from figlib import INK, MIST, SKY, CORAL, PLASTIC, FOIL, X, ORC, Plan, real_arrow, stand_plan, mirror_plan, spot  # noqa: E402
from figure import Item  # noqa: E402
import make_figs_try as T  # noqa: E402


def rotz(deg):
    r = math.radians(deg)
    return np.array([[math.cos(r), -math.sin(r), 0], [math.sin(r), math.cos(r), 0], [0, 0, 1.0]])


def turned(items, deg):
    R = rotz(deg)
    return [Item(it.shape, (lambda V, f=it.world, R=R: np.asarray(f(V), float) @ R.T), it.colour, bias=it.bias) for it in items]


def wrapped_turned(a, view, deg):
    """figlib.wrapped for a mirror whose assembly is then turned by deg: the near-side test (foil or tape drawn last)
    is made with the turned camera"""
    import figure
    orig = figure.camera
    figure.camera = lambda v, R=rotz(deg): orig(v) @ R
    try:
        return L.wrapped(a, view=view)
    finally:
        figure.camera = orig


def assembly(k, view_deg, backs=True):
    """stand + mirror A + mirror in slot k, wrapped; the assembly turned by view_deg about the corner. backs=False: the
    taped backs face away and are hidden (true occlusion), so only the plate and its foil front are drawn"""
    a = L.ANG[k]
    n = None if backs else 2
    it = [Item(L.stand(), None, "sun")] + wrapped_turned(0.0, "iso", view_deg)[:n] + wrapped_turned(a, "iso", view_deg)[:n]
    return turned(it, view_deg)


def flat():
    """the stand and two bare mirrors lying flat beside it (panels 7-12: nothing in the slots)"""
    st = Item(L.stand(), None, "sun")
    m = L.mirror_flat()
    items = [st,
             Item(m, lambda V: np.asarray(V, float) + [70.0, -20.0, 0.0], PLASTIC),
             Item(m, lambda V: np.asarray(V, float) @ rotz(8).T + [74.0, 70.0, 0.0], PLASTIC)]
    return L.render("cad-dev-flat.svg", items, "iso", 90.0, 1.0)


MIRROR_TURN = 32.0


def renders():
    flat()
    a = 22.5          # bisector of slot 45
    # from behind: the V opens away from the reader (iso camera looks along +y): bisector turned to +y (90 deg)
    # D7 (round 1): turned MIRROR_TURN further than the plain back view, so each 90 x 80 mm mirror (long edge down) reads
    # wider than tall, as on page 7, instead of edge-on and tall
    L.render("cad-dev-back45.svg", assembly("45", 90.0 - a + 28.0 + MIRROR_TURN), "iso", 70.0, 1.0, force=True)
    # from the open end: the V opens towards the reader (bisector turned to -y)
    L.render("cad-dev-back60.svg", assembly("60", 90.0 - 30.0 + 28.0 + MIRROR_TURN), "iso", 70.0, 1.0, force=True)
    L.render("cad-dev-open45.svg", assembly("45", -90.0 - a + 28.0, backs=False), "iso", 70.0, 1.0)
    L.render("cad-dev-open60.svg", assembly("60", -90.0 - 30.0 + 28.0, backs=False), "iso", 70.0, 1.0)
    # one wrapped mirror, upright, foil side to the reader (panel 14: Teo holds it)
    L.render("cad-mirror-foil.svg", turned(wrapped_turned(0.0, "front", 180.0), 180.0), "front", 60.0, 1.0)


def candle(cx, cy, ang, s, col=CORAL):
    """a small candle drawn on paper (Rosa's drawing): body along ang, flame at the head end; s = length (mm)"""
    r = math.radians(ang)
    ux, uy = math.cos(r), -math.sin(r)
    nx, ny = -uy, ux
    h, w = s * 0.62, s * 0.2
    b0 = (cx - ux * s / 2, cy - uy * s / 2)
    p = [(b0[0] + nx * w, b0[1] + ny * w), (b0[0] - nx * w, b0[1] - ny * w),
         (b0[0] - nx * w + ux * h, b0[1] - ny * w + uy * h), (b0[0] + nx * w + ux * h, b0[1] + ny * w + uy * h)]
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in p) + " Z"
    f0 = (b0[0] + ux * h, b0[1] + uy * h)
    tip = (b0[0] + ux * s, b0[1] + uy * s)
    fl = (f'M{f0[0] + nx * w * 0.8:.2f},{f0[1] + ny * w * 0.8:.2f} Q{tip[0] + nx * w:.2f},{tip[1] + ny * w:.2f} {tip[0]:.2f},{tip[1]:.2f} '
          f'Q{tip[0] - nx * w:.2f},{tip[1] - ny * w:.2f} {f0[0] - nx * w * 0.8:.2f},{f0[1] - ny * w * 0.8:.2f} Z')
    return (f'<path d="{d}" fill="#ffffff" stroke="{col}" stroke-width="{s * 0.07:.2f}" stroke-linejoin="round"/>'
            f'<path d="{fl}" fill="#f3c34a" stroke="{col}" stroke-width="{s * 0.06:.2f}"/>')


def ring(name, k, mode, size=40.0, title=""):
    """a round inset: the stand from above at slot k with the real drawing and its copies (mirror geometry)."""
    theta = L.ANG[k]
    R = 78.0
    pl = Plan(size / 2 / R, size / 2, size / 2)
    sx, sy = spot(k)
    P = np.array([sx, sy])
    D = np.array([math.cos(math.radians(theta / 2 + 90)), math.sin(math.radians(theta / 2 + 90))]) * 10.0
    imgs = T.images(theta, P, D)
    o = [f'<defs><clipPath id="{name[:-4]}-c"><circle cx="{size / 2}" cy="{size / 2}" r="{size / 2 - 0.4}"/></clipPath></defs>',
         f'<circle cx="{size / 2}" cy="{size / 2}" r="{size / 2 - 0.4}" fill="#ffffff"/>',
         f'<g clip-path="url(#{name[:-4]}-c)">']
    if mode == "wobbly":
        # about four smeared copies close to the real arrow, hard to tell apart (Teo's crumpled foil); no clean count
        rng = np.random.default_rng(3)
        for q, d in imgs[1:4]:
            for j in range(4):
                off = rng.normal(0, 3.2, 2)
                o.append(f'<g opacity="0.35">' + real_arrow(pl, q[0] + off[0], q[1] + off[1],
                                                           math.degrees(math.atan2(d[1], d[0])) + rng.normal(0, 14), col=SKY, w=0.9) + "</g>")
    else:
        for q, d in imgs[1:]:
            ang = math.degrees(math.atan2(d[1], d[0]))
            if mode == "candles":
                c = pl(q[0], q[1])
                o.append(candle(c[0], c[1], ang, 20 * pl.s * 1.25, col=CORAL))
            else:
                o.append(real_arrow(pl, q[0], q[1], ang, col=SKY, w=0.75))
    o.append(stand_plan(pl, marks=False) + mirror_plan(pl, 0.0) + mirror_plan(pl, theta))
    if mode == "candles":
        c = pl(sx, sy)
        o.append(candle(c[0], c[1], theta / 2 + 90, 20 * pl.s * 1.25, col=INK))
    else:
        o.append(real_arrow(pl, sx, sy, theta / 2 + 90, w=0.85))
    o.append("</g>")
    o.append(f'<circle cx="{size / 2}" cy="{size / 2}" r="{size / 2 - 0.4}" fill="none" stroke="{INK}" stroke-width="0.8"/>')
    t = f"<title>{title}</title>" if title else ""
    open(L.F(name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}mm" '
                               f'height="{size}mm">{t}{"".join(o)}</svg>')
    return len(imgs)


def stand_labels(size=40.0):
    """the stand from above with its cut slot labels A, 90, 60, 45 (CAD render + op_2 label geometry), for a round inset"""
    k = size / 76.0                       # the stand (about -14..48 mm each way) fills the circle
    pl = Plan(k, size / 2 - 17.0 * k, size / 2 + 17.0 * k)
    o = f'<circle cx="{size / 2}" cy="{size / 2}" r="{size / 2 - 0.4}" fill="#ffffff"/>' + stand_plan(pl, marks=True)
    open(L.F("stand-labels.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
                                             f'width="{size}mm" height="{size}mm">{o}</svg>')


if __name__ == "__main__":
    renders()
    stand_labels()
    ring("ring-45-wobbly.svg", "45", "wobbly")
    n45 = ring("ring-45.svg", "45", "arrows")
    n60 = ring("ring-60-candles.svg", "60", "candles")
    assert (n45, n60) == (ORC["count_45"], ORC["count_60"]), (n45, n60)
    print("comic figs written; ring counts", n45, n60)
