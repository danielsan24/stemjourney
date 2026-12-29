#!/usr/bin/env python3
"""The pictures of the card AC+2 "Two Sizes of Whistle", drawn from the CAD with tools/cadfig.py; also writes figures.json.

Run from the repository root:  .venv/bin/python content/AC+2/illustrations/make_figs.py [name ...]
World frame: the CAD's place(): x along the whistle (straw end at -x, closed end at +x), window up (+z), the reader at -y.
People are flat drawings to the same scale as the whistle beside them. Before page 6 only one whistle sounds in a picture, and no
picture shows which note is higher.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
import cadfig as C  # noqa: E402

VIEW = (24, -18)                          # the one viewpoint of every whistle
INK = C.INK
ONLY = set(sys.argv[1:])
man = C.Manifest(HERE)
P = C.Parts("AC+2")
M = P.cad("experiments/AC+2/cad/ac_plus_2.py")
STRAW, WOOD, AIR = "#f3a08f", "#ead9bd", "#9fd0ee"


def dims():
    o = {}
    for k, s in (("big", 1.0), ("small", M.SMALL)):
        d = M.Dim(s)
        o[k] = dict(X0=d.X0, X1=d.X1, Y=d.Y, Z=d.Z, W=d.W, L=d.L, D=d.D, H=d.H, y0=d.y0, y1=d.y1, yj=d.yj, xs=d.xs, xr=d.xr, Lw=d.Lw, zs=d.zs, ys=d.ys, h=d.h,
                    lips=d.X0 + M.straw_depth(6.0) - M.STRAW_L, dip=M.straw_depth(6.0), sock=M.SOCK_L)
    return o


N = P.num("dims", dims)

def air(k, s):
    """the air that swings: the tube and the open window"""
    n = N[k]
    z = ((n["Z"] - n["H"]) / 2, (n["Z"] + n["H"]) / 2)
    return M.place(M._box(0, n["L"], n["y0"], n["y1"], *z) + M._box(0, n["W"], n["y1"] - 0.01, n["Y"], *z), s)


for K, s, col in (("big", 1.0, C.SKY), ("small", 0.75, C.SUN)):
    P.add("whistle_" + K, lambda K=K, s=s: M.place(M.PARTS["whistle_" + K](), s), col, id="whistle_" + K, label=K + " whistle", marks=[("-y", -N[K]["Z"] / 2 + 0.6)])
    P.add("straw_" + K, lambda K=K, s=s: M.place(M.straw(6.0, s), s), STRAW, id=None, label="straw")
    P.add("air_" + K, lambda K=K, s=s: air(K, s), AIR, id=None, label="air")


def F(k, x, y, z):
    """a point of the CAD's printed frame -> the frame in use"""
    return (x, N[k]["Z"] / 2 - z, y)


def mid(k, x, front=False):
    return F(k, x, N[k]["Y"] / 2, N[k]["Z"] if front else N[k]["Z"] / 2)


def win(k):
    """the middle of the window: the dark opening between the slot and the edge"""
    n = N[k]
    return F(k, n["W"] / 2, n["Y"], n["Z"] / 2)


# ---------------------------------------------------------------- flat drawing
def path(pts, fill="none", w=0.4, stroke=INK, close=True):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts) + ("Z" if close else "")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def smooth(q, n=8):
    m, out = len(q), []
    for i in range(m):
        a, b, c, d = (q[(i + j) % m] for j in (-1, 0, 1, 2))
        for u in range(n):
            t = u / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out


def limb(pts, w, col, lw):
    d = "M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{v:.2f}" stroke-linecap="round" stroke-linejoin="round"/>' for c, v in ((INK, w + 2 * lw), (col, w)))


def elbow(a, b, l1, l2, side):
    d = math.dist(a, b)
    if d >= l1 + l2 - 1:
        return (a[0] + (b[0] - a[0]) * l1 / (l1 + l2), a[1] + (b[1] - a[1]) * l1 / (l1 + l2))
    u = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(l1 * l1 - u * u, 0))
    ex, ez = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    return a[0] + ex * u - ez * h * side, a[1] + ez * u + ex * h * side


KID = dict(skin=C.SKIN_CHILD, hair="#6b4326", shirt=C.CHILD, style="short")
KID2 = dict(skin="#b97a50", hair="#2b2220", shirt="#d8c3e8", style="bun")
BIG = dict(skin=C.SKIN, hair="#2b2220", shirt=C.GROWN, style="bun")
LIP = (20, -52)                           # the lips, from the eye (mm)
FRONT = [(4, 62), (12, 34), (12, 12), (6, 0), (15, -14), (28, -34), (25, -43), (14, -45), (20, -51), (20, -58), (13, -62), (11, -80), (6, -98)]


def child(lips, k, hand=None, cols=KID, face=1, lw=0.4, mouth="blow", low=-460, arm=(195, 215)):
    """a sitting child in profile (drawn to scale k, paper mm per mm) with the lips at the paper point `lips`; the arm goes to the paper point `hand`. Returns (body, arm)"""
    q = lambda dx, dz: (lips[0] + face * (dx - LIP[0]) * k, lips[1] - (dz - LIP[1]) * k)
    inv = lambda p: ((p[0] - lips[0]) / (face * k) + LIP[0], (lips[1] - p[1]) / k + LIP[1])
    o = []
    neck = [q(-108, -40), q(-110, -150), q(-70, -170), q(-28, -150), q(-30, -80)]
    o.append(path(neck, cols["skin"], lw))
    torso = smooth([(-100, -132), (-32, -136), (14, -185), (34, -310), (30, low), (-128, low), (-142, -310), (-136, -185)])
    o.append(path([q(*p) for p in torso], cols["shirt"], lw))
    if cols["style"] == "bun":
        b = q(-176, 74)
        o.append(f'<circle cx="{b[0]:.2f}" cy="{b[1]:.2f}" r="{40 * k:.2f}" fill="{cols["hair"]}" stroke="{INK}" stroke-width="{lw}"/>')
    head = FRONT + [(-22, -106), (-62, -90), (-92, -60), (-150, -20), (-172, 30), (-160, 84), (-110, 122), (-50, 122), (-12, 98)]
    o.append(path([q(*p) for p in smooth(head, 6)], cols["skin"], lw))
    hair = [(10, 66), (-14, 62), (-44, 54), (-56, 20), (-66, -4), (-92, -8), (-104, -52), (-140, -44), (-172, 0), (-184, 50), (-164, 102), (-112, 138), (-48, 136), (-6, 108)]
    o.append(path([q(*p) for p in smooth(hair, 6)], cols["hair"], lw))
    e = q(-80, -20)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{19 * k:.2f}" fill="{cols["skin"]}" stroke="{INK}" stroke-width="{lw}"/>')
    e = q(-10, 2)
    o.append(f'<circle cx="{e[0]:.2f}" cy="{e[1]:.2f}" r="{max(9 * k, 0.28):.2f}" fill="{INK}"/>')
    if k > 0.08:
        o.append(path([q(-24, 25), q(-11, 30), q(4, 26)], w=6 * k, close=False))
        if mouth == "blow":
            c = q(-22, -52)
            o.append(f'<ellipse cx="{c[0]:.2f}" cy="{c[1]:.2f}" rx="{15 * k:.2f}" ry="{13 * k:.2f}" fill="#e58f78" fill-opacity="0.55"/>')
    if mouth == "hum" or k <= 0.08:
        o.append(path([q(17, -55), q(4, -54), q(-8, -48)], w=max(0.3, 4.5 * k), close=False))
    arm_o = []
    if hand:
        sh, b = (-58, -196), inv(hand)
        el = elbow(sh, b, *arm, -1)
        arm_o.append(limb([q(*sh), q(*el), hand], 44 * k, cols["skin"], lw))
        t = 0.45
        arm_o.append(limb([q(*sh), q(*el), q(el[0] + (b[0] - el[0]) * t, el[1] + (b[1] - el[1]) * t)], 62 * k, cols["shirt"], lw))
    return "".join(o), "".join(arm_o)


def grip(pic, fr, k, x, skin, at=0, dx=11):
    """a hand round the whistle: the fingers come up behind it, the thumb lies on the front. k: big / small, x: along the whistle; pic.under[at:] is drawn over what lies before"""
    s = fr.s
    Yo = N[k]["Y"]
    it = pic.item
    c = fr.w(it.pt(mid(k, x)))
    back, over = [], []
    ln = lambda a, b, w: limb([a, b], w * s, skin, 0.36)
    for i in range(4):
        px = x - 26 + i * 15
        a, b = fr.w(it.pt(F(k, px, -14, 0))), fr.w(it.pt(F(k, px, Yo + 3, 0)))
        back.append(ln(a, b, 14))
    p0, p1 = fr.w(it.pt(F(k, x + 22, -22, 7))), fr.w(it.pt(F(k, x - 14, -20, 7)))
    back.append(ln(p0, p1, 40))
    a, b = fr.w(it.pt(F(k, x + 22, -16, N[k]["Z"] + 4))), fr.w(it.pt(F(k, x - 4, Yo * 0.45, N[k]["Z"])))
    over.append(ln(a, b, 16))
    return "".join(back), "".join(over), fr.w(it.pt(F(k, x + 14, -24, 7)))


def waves(x, y, n=3, r0=4.0, dr=2.7, a0=35, a1=125, w=0.75):
    """sound going out: arcs"""
    o = ""
    for i in range(n):
        r = r0 + i * dr
        p = [(x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))) for a in (a0, a1)]
        d = f"M{p[0][0]:.2f},{p[0][1]:.2f}A{r},{r} 0 0 0 {p[1][0]:.2f},{p[1][1]:.2f}"
        o += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w + 0.9}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{C.CORAL}" stroke-width="{w}" stroke-linecap="round"/>'
    return o


def note(x, y, s=1.0, col=INK):
    """a music note, its head at (x, y)"""
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M1.75,-0.4V-8.6q0.5,2.2 3.2,3.1" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/><ellipse rx="2.3" ry="1.7" transform="rotate(-20)" fill="{col}" stroke="#ffffff" stroke-width="0.5"/>'
            f'<path d="M1.75,-0.4V-8.6q0.5,2.2 3.2,3.1" fill="none" stroke="{col}" stroke-width="0.8" stroke-linecap="round" stroke-linejoin="round"/></g>')


def bubble(x, y, w, h, tail, body):
    """a rounded bubble with small thought dots towards `tail`"""
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w, h) * 0.4:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
    cx, cy = min(max(tail[0], x + 3), x + w - 3), y + h if tail[1] > y + h else y + h / 2
    for t, r in ((0.28, 1.35), (0.58, 1.0), (0.84, 0.7)):
        o += f'<circle cx="{cx + (tail[0] - cx) * t:.2f}" cy="{cy + (tail[1] - cy) * t:.2f}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
    return o + body


def table(w, h, y):
    return f'<rect x="-1" y="{y:.2f}" width="{w + 2}" height="{h - y + 1:.2f}" fill="{WOOD}" stroke="{INK}" stroke-width="0.45"/>'


def whole(pic, sc, lips_w, at, s, lw=0.38):
    """the scene at the fixed scale s (paper mm per mm), the world point lips_w at the paper point `at`"""
    cx, cy = C.Proj(sc, VIEW).p(lips_w)
    x0, y1 = cx - at[0] / s, cy + at[1] / s
    return pic.scene(sc, VIEW, box=(0, 0, pic.w, pic.h), region=(x0, y1 - pic.h / s, x0 + pic.w / s, y1), lw=lw)


def blower(pic, k, lips, s, tilt=14, hold=None, skin=C.SKIN_CHILD, cols=KID, desk=None, lw=0.38, low=-460):
    """a sitting child with the straw of whistle k in the mouth, one hand round the closed end. Returns (frame, item)"""
    sc = C.Scene(P)
    t = [("y", tilt)]
    it = sc.put("whistle_" + k, tilt=t)
    st = sc.put("straw_" + k, tilt=t)
    pic.item = it
    fr = whole(pic, sc, st.pt(mid(k, N[k]["lips"] + 7)), lips, s, lw)
    d = pic.under.pop()
    back, over, wrist = grip(pic, fr, k, hold or (74 if k == "big" else 50), skin)
    body, arm = child(lips, s, wrist, cols, lw=lw, low=low)
    pic.under += [table(pic.w, pic.h, desk) if desk else "", body, arm, back, d, over]
    return fr, it


S = (88.5, 52)
K1 = 0.137                                # scale of the child in the steps
BOTH = ["whistle_big", "whistle_small"]


# ---------------------------------------------------------------- page 1
def hero():
    pic = C.Picture("hero", "A child sits at a table and blows gently through a straw into the big whistle, marked 100. One hand holds its closed end; the window looks up. "
                    "The small whistle, marked 75, lies on the table with a question mark beside it.", size=(182, 92), page=1, kind="cover", state=BOTH, shows_answer=False,
                    hides="only the big whistle sounds; the small one has a question mark")
    fr, it = blower(pic, "big", (61, 51.6), 0.262, desk=71)
    w = fr.w(it.pt(win("big")))
    pic.add(waves(w[0], w[1] - 1.4, 3, 4.6, 3.2))
    s2 = C.Scene(P)
    b = s2.put("whistle_small")
    cx, cy = C.Proj(s2, VIEW).p(mid("small", 16))
    at, s = (161, 79), 0.262
    x0, y1 = cx - at[0] / s, cy + at[1] / s
    f2 = pic.scene(s2, VIEW, box=(0, 0, pic.w, pic.h), region=(x0, y1 - pic.h / s, x0 + pic.w / s, y1))
    pic.add(C.badge(162, 64, "?", r=4.4, size=6.6))
    pic.pointer(fr, 88, 34, "your own straw", pic_straw(it, 0.5))
    pic.pointer(fr, 128, 34, "window", it.pt(win("big")))
    pic.pointer(fr, 160, 44, "closed end", it.pt(mid("big", N["big"]["X1"] - 4, True)))
    pic.pointer(fr, 84, 66, "big whistle", it.pt(F("big", N["big"]["X0"] + 7, 2.6, N["big"]["Z"])))
    pic.pointer(f2, 164, 87, "small whistle", b.pt(F("small", 10, 2.6, N["small"]["Z"])))
    return pic


def pic_straw(it, t, k="big"):
    """a point on the front of the straw, t from the lips to the whistle"""
    x = N[k]["lips"] + (N[k]["X0"] - N[k]["lips"]) * t
    return it.pt((x, -2.6, N[k]["ys"] + 0.6))


def parts():
    sc = C.Scene(P)
    a = sc.put("whistle_big", at=(0, 0, 0))
    b = sc.put("whistle_small", at=(-5.05, 0, -44))
    st = sc.put("straw_big", at=(-N["big"]["lips"] - 49, 0, -92))
    pic = C.Picture("parts", "The two printed whistles, one above the other: the big one is marked 100, the small one 75. Below them one drinking straw, drawn to the same scale.", size=(98, 70), page=1, kind="bom",
                    state=BOTH, shows_answer=False, hides="nothing: only the parts")
    fr = pic.scene(sc, VIEW, room=(11, 1, 5, 1))
    pic.pointer(fr, 26, 7, "straw hole", a.pt(F("big", N["big"]["X0"], N["big"]["ys"], N["big"]["zs"])))
    pic.pointer(fr, 57, 7, "window", a.pt(win("big")))
    x, y = fr.w(a.pt(mid("big", 62, True)))
    pic.add(C.boxed(x, y + 9.6, "big whistle ×1"))
    x, y = fr.w(b.pt(mid("small", 44, True)))
    pic.add(C.boxed(x, y + 9.2, "small whistle ×1"))
    x, y = fr.w(st.pt((-100, -3, 8)))
    pic.add(C.text(x, y + 7.4, "your own straw"))
    return pic


# ---------------------------------------------------------------- pages 2 and 3: the grown-up
def adult_look():
    pic = C.Picture("adult-look", "Two close-ups. Left: a loose string of plastic lies in the window; the bent end of a straightened paper clip pulls it out on the slot's side, away from the edge, which is labelled. Right: the straw hole seen from the end, open and round.",
                    size=(82, 45), page=2, kind="inset", state=["whistle_big"], drawn=["whistle_big"], shows_answer=False, hides="nothing: one whistle")
    sc = C.Scene(P)
    a = sc.put("whistle_big")
    z = pic.zoom(None, a.pt(F("big", 5, N["big"]["Y"], 7.2)), 12.5, (22, 21), 17.6, sc=sc, view=(58, -18), ring=False)
    n = N["big"]
    x, y = z.w(a.pt(F("big", 0.9, n["yj"], 5.5)))              # the string hangs out of the slot; the clip pulls it from that side
    d = f"M{x - 0.6:.2f},{y + 2.2:.2f}q1.9,-1.6 0.5,-2.8t0.8,-3.0"
    pic.add("".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for c, w in ((INK, 1.5), (C.CORAL, 0.9))))
    d = f"M{x + 1.9:.2f},{y - 2.0:.2f}q-0.4,1.9 -2.0,0.9L{x - 9:.2f},{y - 11:.2f}"
    pic.add("".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for c, w in ((INK, 1.7), ("#c9d0d8", 0.9))))
    z2 = pic.zoom(None, a.pt(F("big", N["big"]["X0"], N["big"]["ys"], 7.2)), 11.5, (61, 21), 17.6, sc=sc, view=(8, -90), ring=False)
    pic.pointer(z, 32, 31, "edge", a.pt(F("big", n["W"], n["y1"] + 0.64, 9.4)))
    pic.add(C.text(22, 43, "window"), C.text(61, 43, "straw hole"))
    return pic


def adult_fit():
    sc = C.Scene(P)
    t = [("y", 74)]
    it, st = sc.put("whistle_big", tilt=t), sc.put("straw_big", tilt=t)
    pic = C.Picture("adult-fit", "A hand holds the straw and lifts. The big whistle hangs from the straw and does not fall off.", size=(82, 47), page=2, kind="inset", state=["whistle_big"], shows_answer=False, hides="nothing: no sound")
    fr = pic.scene(sc, VIEW, crop=(it.pt((-6, 0, 8)), 178))
    p = fr.w(it.pt((-92, 0, 8)))
    pic.add(C.hand(p[0], p[1], 1.05, 176, "pinch", cuff=C.GROWN))
    pic.arrow(fr, (p[0] + 12, p[1] + 11), (p[0] + 12, p[1] - 5), "straw (lift)", tip=(p[0] + 12, p[1] - 5), w=1.4, hs=4)
    pic.pointer(fr, 64, 24, "it holds", it.pt(F("big", N["big"]["X0"] + 1.5, 13, N["big"]["Z"])))
    return pic


def adult_apart():
    k = 0.043
    pic = C.Picture("adult-apart", "A child sits at a table and blows the big whistle. Another child stands to the side, at least 1 metre from the window of the whistle.", size=(82, 37), page=2, kind="inset",
                    state=["whistle_big"], shows_answer=False, hides="only one whistle sounds")
    fr, it = blower(pic, "big", (13, 18.5), k, desk=28, lw=0.28, low=-900)
    w = fr.w(it.pt(win("big")))
    pic.add(waves(w[0], w[1] - 0.6, 2, 1.8, 1.4, w=0.5))
    x1 = w[0] + 1000 * k
    pic.under.insert(1, child((x1 + 0.6, 16.6), k, None, KID2, face=-1, lw=0.28, low=-900)[0])
    pic.add(C.dim(w[0], 5.4, x1, 5.4, "at least 1 m"))
    for x, y in ((w[0], w[1] - 4.6), (x1, 14.4)):
        pic.add(f'<path d="M{x:.2f},3.4V{y:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.1 0.9"/>')
    return pic


def adult_straws():
    pic = C.Picture("adult-straws", "Two whole drinking straws, each about 20 cm long. Each has a bit of tape in the middle with a child's initial: A and B.", size=(82, 25), page=3, kind="inset", state=[], shows_answer=False, hides="nothing: only straws")
    k = 0.30
    for y, n in ((8, "A"), (17.5, "B")):
        pic.add(f'<rect x="6" y="{y - 3 * k:.2f}" width="{200 * k}" height="{6 * k:.2f}" rx="0.3" fill="{STRAW}" stroke="{INK}" stroke-width="0.4"/>')
        pic.add(f'<rect x="{6 + 100 * k - 3.6:.2f}" y="{y - 3:.2f}" width="7.2" height="6" rx="0.4" fill="#fff6d8" stroke="{INK}" stroke-width="0.4"/>', C.text(6 + 100 * k, y + 1.4, n, weight=800))
    pic.add(C.text(74, 11.4, "20 cm"), C.text(74, 16.2, "whole"))
    return pic


# ---------------------------------------------------------------- pages 4 and 5
def push(name, alt, step, page, k, new, extra=()):
    """the straw goes into the straw hole of whistle k; a cut close-up shows where it wedges"""
    sc = C.Scene(P)
    it = sc.put("whistle_" + k)
    back = 34
    st = sc.put("straw_" + k, at=(-back, 0, 0))
    pic = C.Picture(name, alt, size=S, page=page, kind="build", step=step, state=["whistle_" + k], new=new, shows_answer=False, hides="nothing: no sound yet")
    fr = whole(pic, sc, mid(k, N[k]["X0"]), (36, 20.5), 0.40)
    X0 = N[k]["X0"]
    p = fr.w(st.pt((X0 - 32, -3, N[k]["ys"])))
    pic.add(C.hand(p[0], p[1], 1.0, 214, "pinch"))
    q = fr.w(it.pt(mid(k, X0 + 84, True)))
    pic.add(C.hand(q[0], q[1] + 1.0, 1.0, -32, "pinch"))
    a = fr.w((X0 - 30, 0, N[k]["Y"] + 13))
    b = fr.w((X0 + 2, 0, N[k]["Y"] + 13))
    pic.arrow(fr, a, b, f"whistle_{k}.straw hole (the arrow runs above the straw)", w=1.4, hs=4)
    z = C.Scene(P)
    zi = z.put("whistle_" + k)
    zs = z.put("straw_" + k)
    z.cut((0, 0.8, 0), (0, -1, 0))
    c = (39, 39)
    zf = pic.zoom(None, (X0 + 13, 0.8, N[k]["ys"]), 18, c, 12.2, sc=z, view=(0, 0), ring=False)
    e = zf.w((X0 + N[k]["dip"] - 1.0, 0.8, N[k]["ys"] - 2.9))
    pic.add(C.leader(57, 46.4, *e), C.label(56.5, 47.6, "it holds here", anchor="start"), C.text(56.5, 40.6, "cut open", anchor="start"))
    return pic, fr, it


def step1():
    pic, fr, it = push("step-1", "Step 1: one hand holds the big whistle near its straw hole, the other pushes the straw in, held close to its end. A cut-open close-up shows that the hole gets narrower and the straw wedges in it.",
                       1, 4, "big", [("whistle_big", 1), ("straw_big", 1)])
    return pic


def step2():
    pic = C.Picture("step-2", "Step 2: a child sits at the table with the straw in the mouth and holds the big whistle by its closed end, window up. A close-up of the window, with a crossed-out finger: no finger on the window.",
                    size=S, page=4, kind="build", step=2, state=["whistle_big"], shows_answer=False, no_new_parts_reason="only the straw goes into the mouth", hides="nothing: no sound yet")
    fr, it = blower(pic, "big", (27, 28.5), K1, desk=46.5)
    c, r = (72, 14.2), 12.8
    z = pic.zoom(fr, it.pt(win("big")), 13, c, r, view=(50, -18))
    t = z.w(it.pt(F("big", 2.4, N["big"]["Y"] - 1.5, 6)))
    pic.add(C.hand(t[0], t[1], 0.66, 50, "point"), C.cross(t[0] + 6.5, t[1] + 7, 8))
    a, b = fr.w(pic_straw(it, 0.62)), fr.w(pic_straw(it, 0.08))
    pic.arrow(fr, (a[0], a[1] - 4.4), (b[0] + 1, b[1] - 4.4), "straw (into the mouth)", tip=(b[0] + 1, b[1] - 4.4), w=1.3, hs=3.6)
    pic.pointer(z, 44, 7, "window up", it.pt(F("big", 0.5, N["big"]["yj"] + 1.2, 10)))
    return pic


def step3():
    pic = C.Picture("step-3", "Step 3: the child blows gently through the straw for two slow counts. Sound comes out of the window of the big whistle.", size=S, page=4, kind="try", step=3, state=["whistle_big"], shows_answer=False,
                    hides="one whistle, one sound")
    fr, it = blower(pic, "big", (27, 28.5), K1, desk=46.5)
    w = fr.w(it.pt(win("big")))
    pic.add(waves(w[0], w[1] - 0.6, 3, 3.6, 2.6))
    a, b = pic_straw(it, 0.18), pic_straw(it, 0.8)
    a, b = fr.w(a), fr.w(b)
    pic.arrow(fr, (a[0], a[1] - 4.6), (b[0], b[1] - 4.6), "straw (the breath goes this way)", w=1.3, hs=3.6)
    pic.add(C.badge(68, 9, "1", r=4.4, size=6), C.badge(79, 9, "2", r=4.4, size=6), C.text(73.5, 19, "slow counts"))
    pic.add(C.text(44, 12, "gently"))
    return pic


def step4():
    pic = C.Picture("step-4", "Step 4: the straw is out of the mouth and the big whistle lies on the table. The child hums the note with closed lips and thinks of it.", size=S, page=4, kind="try", step=4, state=["whistle_big"], shows_answer=False,
                    hides="one note only")
    s = K1
    sc = C.Scene(P)
    it, st = sc.put("whistle_big"), sc.put("straw_big")
    fr = whole(pic, sc, mid("big", 0), (60, 45.4), s)
    d = pic.under.pop()
    pic.under += [child((27, 28.5), s, None, KID, lw=0.38, mouth="hum")[0], table(pic.w, pic.h, 40.5), d]
    pic.add(C.word(41, 31.4, "mmmm", size=6, tilt=0))
    pic.add(bubble(56, 5, 23, 17, (36, 13), note(66.5, 17, 1.15)))
    return pic


def step5():
    pic, fr, it = push("step-5", "Step 5: the straw, now out of the big whistle, goes into the straw hole of the small whistle. One hand holds the whistle near its straw hole. A cut-open close-up shows the straw wedged in the hole.",
                       5, 5, "small", [("whistle_small", 1)])
    return pic


def step6():
    pic = C.Picture("step-6", "Step 6: the child blows the small whistle just as gently, for two slow counts. A question mark stands over the window.", size=S, page=5, kind="try", step=6, state=["whistle_small"], shows_answer=False,
                    hides="the note is hidden behind a question mark")
    fr, it = blower(pic, "small", (27, 28.5), K1, desk=46.5)
    w = fr.w(it.pt(win("small")))
    pic.add(C.badge(w[0] + 1, w[1] - 7.2, "?", r=4.8, size=7))
    a, b = fr.w(pic_straw(it, 0.18, "small")), fr.w(pic_straw(it, 0.8, "small"))
    pic.arrow(fr, (a[0], a[1] - 4.6), (b[0], b[1] - 4.6), "straw (the breath goes this way)", w=1.3, hs=3.6)
    pic.add(C.text(44, 14, "just as")+C.text(44, 19, "gently"))
    pic.add(C.badge(68, 9, "1", r=4.4, size=6), C.badge(79, 9, "2", r=4.4, size=6), C.text(73.5, 19, "slow counts"))
    return pic


def ear(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-3.6,-1.2C-4.6,-6.8 -0.4,-9 2.8,-7.6C6.4,-6 6,-1.6 3.8,0.8C2.2,2.6 2.6,4.6 0.6,6C-1.6,7.4 -3.8,5.6 -3.4,3.2" fill="{C.SKIN_CHILD}" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/>'
            f'<path d="M-1.4,-1.8C-1.8,-5 0.6,-6.4 2.4,-5.2C4.2,-3.8 2.8,-1.4 1.2,-0.4C0,0.4 0.2,1.8 -0.8,2.2" fill="none" stroke="{INK}" stroke-width="0.5" stroke-linecap="round"/></g>')


def step7():
    sc = C.Scene(P)
    a = sc.put("whistle_big", at=(0, 0, 0))
    st = sc.put("straw_big")
    b = sc.put("whistle_small", at=(0, 0, -58))
    pic = C.Picture("step-7", "Step 7: the straw is in the big whistle. An arrow shows it moving over to the small whistle below. The order is one big, two small, three big, four small. In a separate small circle an ear, for listening, and a question mark.",
                    size=S, page=5, kind="try", step=7, state=BOTH, shows_answer=False, hides="which note is higher: only an ear and a question mark")
    fr = whole(pic, sc, mid("big", 0), (47, 17.5), 0.34)
    p, q = fr.w(st.pt((N["big"]["X0"] - 6, 0, 0))), fr.w(b.pt((N["small"]["X0"], 0, N["small"]["ys"])))
    pic.arrow(fr, (p[0] - 6, p[1] + 5), (q[0] - 1.6, q[1]), "whistle_small.straw hole", bend=-7, w=1.4, hs=4)
    y1, y2 = 6, 46
    for x, n in ((58, "1"), (70, "3")):
        pic.add(C.badge(x, y1, n, r=3.9, size=5.6))
    for x, n in ((58, "2"), (70, "4")):
        pic.add(C.badge(x, y2, n, r=3.9, size=5.6))
    pic.add(C.text(50, y1 + 1.4, "big", anchor="end"), C.text(50, y2 + 1.4, "small", anchor="end"))
    pic.add(f'<circle cx="11.5" cy="41.5" r="8.4" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>', ear(10.8, 42.2, 0.92), C.text(21.4, 47.4, "?", size=9, weight=900, colour=C.PLUM, anchor="start"))
    return pic


# ---------------------------------------------------------------- the guess: three stairs
def guess(name, n, alt):
    pic = C.Picture(name, alt, size=(56, 32), page=5, kind="guess", state=BOTH, shows_answer=False, hides="all three guesses are drawn alike")
    Y = (22.8, 16.8, 10.8)
    for y in Y:
        pic.add(f'<path d="M13.5,{y}H53" stroke="#aeb6c0" stroke-width="0.45"/>')
    for k, x in (("big", 14.0), ("small", 36.5)):
        sc = C.Scene(P)
        sc.put("whistle_" + k)
        whole(pic, sc, mid(k, N[k]["X0"]), (x, 29.2), 0.135, lw=0.26)
    pic.add(C.text(2.4, 9.2, "high", anchor="start"), C.text(2.4, 24.2, "low", anchor="start"))
    pic.add(note(22, Y[1], 1.0), note(41, Y[n], 1.0), C.text(47, Y[n] - 1.6, "?", size=6.4, weight=900, colour=C.PLUM, anchor="start"))
    return pic


# ---------------------------------------------------------------- page 6
def swings(x, y, w, n, amp, col):
    pts = [(x + w * i / 240, y - amp * math.sin(2 * math.pi * n * i / 240)) for i in range(241)]
    d = "M" + " ".join(f"{a:.2f},{b:.2f}" for a, b in pts)
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{col}" stroke-width="1.0" stroke-linejoin="round"/>'


def answer():
    pic = C.Picture("answer", "Both whistles cut open. A length mark in each tube: long air in the big whistle, short air in the small one. In the same short time the air in the big whistle swings 3 times, the lower note; "
                    "in the small whistle 4 times, the higher note.", size=(88, 55), page=6, kind="science", state=BOTH, shows_answer=True)
    for k, y, n, t in (("big", 14, 3, "big: lower note"), ("small", 39.7, 4, "small: higher note")):
        sc = C.Scene(P)
        d = N[k]
        sc.put("whistle_" + k)
        sc.put("air_" + k, cut=False)
        sc.cut((0, 0, 0), (0, -1, 0))
        cx, cy = C.Proj(sc, (0, 0)).p(mid(k, d["X0"]))
        s, at = 0.45, (4, y)
        x0, y1 = cx - at[0] / s, cy + at[1] / s
        fr = pic.scene(sc, (0, 0), box=(0, 0, pic.w, pic.h), region=(x0, y1 - pic.h / s, x0 + pic.w / s, y1), lw=0.3)
        # the length of the air: a line with end ticks, no arrow heads (it must not read as moving air)
        a, b = fr.w((1.5, 0, d["y0"] + d["D"] / 2)), fr.w((d["L"] - 1.5, 0, d["y0"] + d["D"] / 2))
        word, m = ("long air", "short air")[k == "small"], (a[0] + b[0]) / 2
        g = C.tw(word, C.LAB, 800) / 2 + 1.2
        pic.add(f'<path d="M{a[0]:.2f},{a[1] - 1.5:.2f}v3M{b[0]:.2f},{a[1] - 1.5:.2f}v3M{a[0]:.2f},{a[1]:.2f}H{m - g:.2f}M{m + g:.2f},{a[1]:.2f}H{b[0]:.2f}" stroke="{INK}" stroke-width="0.6" fill="none"/>',
                C.text(m, a[1] + 1.35, word, weight=800))
        pic.add(C.text(4, y - 6.6, t, anchor="start", weight=800), swings(4, y + 8.8, 46, n, 2.4, C.CORAL), C.text(56, y + (10.2 if n == 3 else 8.4), f"{n} swings" + ("" if n == 3 else " in"), anchor="start"))
    pic.add(f'<path d="M50,19V27M50,44.6V52.8" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.3 1"/>', C.text(56, 52.8, "the same time", anchor="start"))
    return pic


def phone():
    pic = C.Picture("phone", "The child blows a whistle. The phone lies on the table, an arm's length from the window. Its screen shows one tall peak and the letters Hz.", size=(78, 46), page=6, kind="science", state=["whistle_big"], shows_answer=False,
                    hides="no number on the screen")
    k = 0.065
    fr, it = blower(pic, "big", (15.5, 23), k, desk=35, lw=0.3)
    w = fr.w(it.pt(win("big")))
    pic.add(waves(w[0], w[1] - 0.6, 2, 2.2, 1.7, w=0.55))
    xc = w[0] + 560 * k
    x, y = xc - 8.4, 27
    pic.add(f'<path d="M{x - 1.4:.2f},{y + 15.4}Q{x - 1.8:.2f},{y + 16.6} {x - 0.4:.2f},{y + 16.6}H{x + 17.2:.2f}Q{x + 18.6:.2f},{y + 16.6} {x + 18.2:.2f},{y + 15.4}L{x + 16.6:.2f},{y}Q{x + 16.4:.2f},{y - 1.2} {x + 15.2:.2f},{y - 1.2}H{x + 1.6:.2f}Q{x + 0.4:.2f},{y - 1.2} {x + 0.2:.2f},{y}Z" fill="{INK}"/>',
            f'<path d="M{x + 0.2:.2f},{y + 14.8}L{x + 1.7:.2f},{y + 0.4}H{x + 15.1:.2f}L{x + 16.6:.2f},{y + 14.8}Z" fill="#ffffff"/>',
            f'<path d="M{x + 1.8:.2f},{y + 13.2}L{x + 3.6:.2f},{y + 12.7}L{x + 4.8:.2f},{y + 12}L{x + 5.9:.2f},{y + 2.6}L{x + 7:.2f},{y + 12}L{x + 9:.2f},{y + 12.8}L{x + 14.6:.2f},{y + 13.2}" fill="none" stroke="{C.CORAL}" stroke-width="0.9" stroke-linejoin="round"/>',
            C.text(x + 11.4, y + 7, "Hz"))
    pic.add(C.dim(w[0], 8, xc, 8, "an arm's length"))
    for a, b in ((w[0], w[1] - 5.4), (xc, y - 2.4)):
        pic.add(f'<path d="M{a:.2f},5.6V{b:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="1.1 0.9"/>')
    return pic


FIGS = [hero, parts, adult_look, adult_fit, adult_apart, adult_straws, step1, step2, step3, step4,
        lambda: guess("guess-a", 0, "Guess A: two notes on lines like stairs. The small whistle's note, with a question mark, stands lower than the big whistle's note."),
        lambda: guess("guess-b", 1, "Guess B: the small whistle's note, with a question mark, stands on the same line as the big whistle's note."),
        lambda: guess("guess-c", 2, "Guess C: the small whistle's note, with a question mark, stands higher than the big whistle's note."),
        step5, step6, step7, answer, phone]

if __name__ == "__main__":
    for f in FIGS:
        pic = f()
        if not ONLY or pic.name in ONLY:
            pic.save(man)
    man.write()
