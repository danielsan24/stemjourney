#!/usr/bin/env python3
"""MS-2: CAD renders of the water clock used INSIDE the story (comic pages and cover). Every part is the CAD solid,
posed by cadfig.py (experiments/MS-2/cad/ms_2.py build(), float/pointer by float_pose, stopper by stopper_in, the big
bottle lying ALONG the ribs). The scale's engraved marks do not show in a flat render: they are drawn on top at their
cad/features.json heights (lines, the Fill triangle, the T and L bars; numbers only on the close-up, at >= 12.8 pt).

Run: .venv/bin/python content/MS-2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import ms_2 as M    # noqa: E402  (cadfig puts experiments/MS-2/cad on the path)

F = lambda n: os.path.join(HERE, n)
VIEW = (18, -42)          # from the front-left: the two holes (towards -x, hole 1 on the reader's side), the bottle behind


def marks(Fr, numbers=False, size=4.6):
    """the scale's printed marks at their CAD heights (features.json), on the mast's front face (y = MAST_Y0)"""
    y = M.MAST_Y0 - 0.05
    o = []
    lw = max(0.25, Fr.s * M.LINE_W)
    for k in ("60", "80", "130", "150", "fill"):
        z = C.feat(f"line_{k}")[2]
        (x0, y0), (x1, y1) = Fr.w((M.MAST_X0 - 1, y, z)), Fr.w((M.MAST_X1 + 1, y, z))
        o.append(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{C.INK}" stroke-width="{lw:.2f}"/>')
        if numbers and k != "fill":
            nx, ny = Fr.w(tuple(C.feat(f"number_{k}")[:1]) + (y,) + (C.feat(f"number_{k}")[2],))
            o.append(C.text(nx + 1.3 * Fr.s, ny + size * 0.36, k, size=size, anchor="middle", weight=800))
    tx, tz = C.feat("fill_triangle")[0], C.feat("fill_triangle")[2]
    pts = [Fr.w((tx + 5.0 - 5.0, y, tz)), Fr.w((tx - 5.0 + 0.0, y, tz + 2.6)), Fr.w((tx - 5.0, y, tz - 2.6))]
    pts = [Fr.w((tx, y, tz)), Fr.w((tx - 5.0, y, tz + 2.6)), Fr.w((tx - 5.0, y, tz - 2.6))]
    o.append(f'<path d="M{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} Z" fill="{C.INK}"/>')
    xb = M.PTR_W / 2 + 1.7
    for k, (h0, h1) in (("T", ("150", "130")), ("L", ("80", "60"))):
        za, zb = C.feat(f"line_{h0}")[2], C.feat(f"line_{h1}")[2]
        (x0, y0), (x1, y1) = Fr.w((xb, y, za)), Fr.w((xb, y, zb))
        o.append(f'<path d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}" stroke="{C.INK}" stroke-width="{lw * 1.4:.2f}"/>')
        if numbers:
            lx, ly = Fr.w((C.feat(f"letter_{k}")[0], y, C.feat(f"letter_{k}")[2]))
            o.append(C.text(lx + 0.4, ly + size * 0.36, k, size=size, anchor="middle", weight=800))
    return "".join(o)


def dots(Fr):
    """1 dot on hole 1's boss, 2 dots on hole 2's boss (features.json dots_n)"""
    o = []
    r = max(0.35, Fr.s * 1.5)
    for n in (1, 2):
        x, y, z = C.feat(f"dots_{n}")
        for k in range(n):
            dz = 0 if n == 1 else (-2.2 + 4.4 * k)
            px, py = Fr.w((x, y, z + dz))
            o.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="{r:.2f}" fill="{C.INK}"/>')
    return "".join(o)


def device(name, h, level=None, stopper=2, jet=None, jet_len=45.0, view=VIEW, numbers=False, title="", land=None):
    """the clock in the sink, h mm tall; jet: hole number of the open hole (None: no water out)"""
    P = C.Proj(C.assembly(level=level, stopper=stopper), view)
    reg = C.auto_region(P, pad=0.02)
    x0, y0, x1, y1 = reg
    if jet:
        x0 -= max(jet_len, land or 0) * 0.9 + 4      # room for the jet (and the earlier landing mark) on the left
        y0 -= 6
    k = h / (y1 - y0)
    w = (x1 - x0) * k
    Fr = C.Frame(P, (x0, y0, x1, y1), (0, 0, w, h))
    body = Fr.draw(lw=0.3)
    if level is not None:
        pass                           # the tank is opaque: the water shows only by the pointer and the jet
    body += marks(Fr, numbers=numbers) + dots(Fr)
    if jet:
        if land:
            # where the jet landed earlier (full tank): a faint dotted line along the sink floor and a dotted ring
            p0 = C.feat(f"jet_window_{jet}")
            a, b = Fr.w((p0[0] - jet_len, p0[1], -6.0)), Fr.w((p0[0] - land, p0[1], -6.0))
            body += (f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.SKY}" stroke-width="0.7" '
                     f'stroke-dasharray="1.2 1.0" stroke-linecap="round"/>'
                     f'<ellipse cx="{b[0]:.2f}" cy="{b[1]:.2f}" rx="2.4" ry="0.8" fill="none" stroke="{C.SKY}" stroke-width="0.6" stroke-dasharray="0.9 0.7"/>')
        body += C.jet(Fr, jet, length=jet_len, drop=6.0, w=2.2)
    open(F(name), "w").write(C.svg(w, h, body, title=title))
    return w, h


def holes_close(name, h=40):
    """close-up of the tank's foot end from the front-left: the two open holes with their dots, no stopper yet
    (stage 4, s4-r5-MS-2: with the stopper in hole 2 the close-up showed one hole while Pia says "two holes")"""
    P = C.Proj(C.assembly(level=None, stopper=None, scale=False, bottle=False), (10, -86))
    reg = (P.p((-40, 0, -8))[0], P.p((0, 0, -8))[1] - 4, P.p((10, 0, 40))[0] + 30, P.p((0, 0, 40))[1])
    pts = [P.p(C.feat(k)) for k in ("hole_1", "hole_2", "dots_1", "dots_2", "jet_window_1", "jet_window_2")]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    # a square crop round the two holes, so the round close-up of panel 5 is filled and the holes are large
    # (stage 4, s4-r5-MS-2: the close-up was a thin strip inside its circle)
    half = (max(xs) - min(xs)) / 2 + 5.5
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2 + 0.12 * half
    reg = (cx - half, cy - half, cx + half, cy + half)
    k = h / (reg[3] - reg[1])
    w = (reg[2] - reg[0]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    holes = "".join(f'<ellipse cx="{Fr.w(C.feat(f"jet_window_{n}"))[0]:.2f}" cy="{Fr.w(C.feat(f"jet_window_{n}"))[1]:.2f}" '
                    f'rx="{Fr.s * (0.9 if n == 1 else 1.4):.2f}" ry="{Fr.s * (0.9 if n == 1 else 1.4):.2f}" fill="#1a1d22"/>' for n in (1, 2))
    # a ring round each hole (not part of the print), so the two holes read apart from the dots beside them
    rings = "".join(f'<circle cx="{Fr.w(C.feat(f"jet_window_{n}"))[0]:.2f}" cy="{Fr.w(C.feat(f"jet_window_{n}"))[1]:.2f}" r="2.9" '
                    f'fill="none" stroke="#ffffff" stroke-width="1.3"/>'
                    f'<circle cx="{Fr.w(C.feat(f"jet_window_{n}"))[0]:.2f}" cy="{Fr.w(C.feat(f"jet_window_{n}"))[1]:.2f}" r="2.9" '
                    f'fill="none" stroke="{C.SUN}" stroke-width="0.7"/>' for n in (1, 2))
    body = C.clip("hc", 0, 0, w, h, C.floor(Fr, x0=-120, x1=160, y0=-120, y1=120) + Fr.draw(lw=0.35) + holes + dots(Fr) + rings)
    open(F(name), "w").write(C.svg(w, h, body, title="Close-up of the tank's foot end: two small open holes, one with 1 dot, "
                                                     "one with 2 dots, a yellow ring round each hole. No stopper yet."))
    return w, h


def scale_close(name, h=96, size=5.0):
    """the scale straight from the front, large, with its printed lines, numbers, Fill triangle and T / L bars"""
    P = C.Proj(C.assembly(level=None, stopper=None, bottle=False), "front")
    zt = C.feat("mast_top")[2]
    x0 = P.p((M.MAST_X0 - 18, 0, 0))[0]
    x1 = P.p((M.MAST_X1 + 18, 0, 0))[0]
    reg = (x0, P.p((0, 0, 161))[1], x1, P.p((0, 0, zt + 2))[1])
    k = h / (reg[3] - reg[1])
    w = (reg[2] - reg[0]) * k
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = C.clip("sc", 0, 0, w, h, Fr.draw(lw=0.4) + marks(Fr, numbers=True, size=size))
    open(F(name), "w").write(C.svg(w, h, body, title="The scale from the front: the Fill triangle and the lines 150, 130, 80 "
                                                     "and 60; a bar beside 150 to 130 marked T and a bar beside 80 to 60 marked L, "
                                                     "the same length. The pointer's top shows above the slot."))
    return w, h


if __name__ == "__main__":
    E = "The water clock: the round tank on its foot, the big bottle lying along the two ribs, the scale on the rim, "
    print(device("cad-dev-empty.svg", 60, None, 2, title=E + "the stopper in hole 2. The tank is empty."))
    print(device("cad-dev-empty-s1.svg", 60, None, 1, title=E + "the stopper in hole 1. The tank is empty."))
    print(device("cad-dev-low1.svg", 60, 70.0, 2, jet=1, jet_len=40.0, land=62.0,
                 title=E + "the stopper in hole 2. The pointer's top is between 80 and 60; a short, low jet from hole 1; a faint dotted line further out shows where the jet landed when the tank was full."))
    print(device("cad-dev-full1.svg", 60, 148.0, 2, jet=1, jet_len=64.0,
                 title=E + "the stopper in hole 2. The pointer's top is near 150; a longer jet from hole 1."))
    print(device("cad-dev-fill1.svg", 60, 157.0, 2, jet=None,
                 title=E + "the stopper in hole 2. The pointer's top is at the Fill triangle."))
    print(device("cad-dev-empty-s0.svg", 60, None, None, title=E + "no stopper yet: both holes are open. The tank is empty."))
    print(holes_close("cad-dev-holes.svg", 40))
    print(scale_close("cad-dev-scale.svg", 80, size=4.7))
