#!/usr/bin/env python3
"""PL-1 technical figures (stage 3, s3-r8-PL-1): the parts tray (page 2), the three guess cards (page 6) and their strip
(page 8), steps 1-6 (page 7), steps 7-10 (page 8), steps 11-15 (page 9) and the two science diagrams (page 13, after the
reveal). Writes figures.json.

Every printed part is the CAD solid of experiments/PL-1/cad/pl_1.py in its use pose (cadfig.py: base(), arch_use(),
bob_use(), lid_use()); the marker is pl_1.marker_use(), the CAD stand-in of the bought felt-tip. A part that moves is the
same projection shifted along z (orthographic: a z shift is a fixed 2D offset). The paper strip, the two strings, the
rubber band, the tape marks and the pencil are household items, drawn in the same projection (strings from
features.json ear_hole_* to string_hole_*; the strip on the deck, under the paper guides, along y).
Cells are drawn at print size (1 unit = 1 mm), labels 3.9 mm = 11.06 pt. No characters; a hand is cadfig.hand(), cut at
the wrist. Before page 11 every strip is blank, and no picture shows the bob over a base that moves: in the shake steps the
bob and the pen point are covered by a question-mark card (named in the alt text and in figures.json).

Localization: every label goes through tr() (L10N_LABELS hook of tools/l10n.py); one label is one whole phrase in one
<text>; no parts-tray label uses '|'.

Run: .venv/bin/python content/PL-1/illustrations/make_figs.py
"""
import json
import math
import os
import sys

from shapely.geometry import MultiPoint, Polygon as SPoly
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
VIEW = (18, -28)          # every drawer figure: from the child's side (-y), a little above and from the left (rule 9)
PAPERC = "#ffffff"
STRINGC = "#8a6d3b"
BANDC = "#c0392b"
TAPEC = "#f6edc8"
QC = "#fff1c2"
PARTS = {p["id"]: p for p in json.load(open(os.path.join(C.CAD, "parts.json")))}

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


def tag(x, y, s, anchor="middle", col=C.MIST):
    """a new-part tag: ×N and the page-2 name, in a box sized from the (translated) label"""
    t = tr(s)
    w = lab_w(t) + 2.4
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    return (f'<rect x="{x0:.2f}" y="{y - 3.6:.2f}" width="{w:.2f}" height="4.9" rx="1.2" fill="#ffffff" stroke="{col}" stroke-width="0.5"/>'
            + C.text(x0 + 1.2, y, t, size=LAB, anchor="start", weight=700))


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None, extra=""):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}{extra}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


# ---------------------------------------------------------------- the drawer (CAD), one projection per set of parts
_P = {}


def proj(marker=False, bob=True, view=VIEW, marker_dz=0.0):
    key = (marker, bob, view, marker_dz)
    if key not in _P:
        _P[key] = C.Proj(C.items(marker=marker, bob=bob, lid=bob, marker_dz=marker_dz), view)
    return _P[key]


def fr(box, only=None, marker=False, bob=True, pad=0.03, extra=(), view=VIEW, region=None, marker_dz=0.0):
    P = proj(marker, bob, view, marker_dz)
    if region is None:
        x0, y0, x1, y1 = C.auto_region(P, pad=0.0, only=only)
        for xyz in extra:
            px, py = P.p(xyz)
            x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
        dx, dy = (x1 - x0) * pad, (y1 - y0) * pad
        region = (x0 - dx, y0 - dy, x1 + dx, y1 + dy)
    return C.Frame(P, region, box)


def off(Fr, dz):
    a, b = Fr.w((0, 0, 0)), Fr.w((0, 0, dz))
    return b[0] - a[0], b[1] - a[1]


def draw(Fr, names, dz=0.0, lw=0.25):
    g = Fr.paint(names, lw)
    if dz:
        ox, oy = off(Fr, dz)
        g = f'<g transform="translate({ox:.2f},{oy:.2f})">{g}</g>'
    return g


def guide_hides(Fr):
    """the four paper guides (wall + lip), projected: they lie over the strip's edges"""
    out = []
    for s in (-1, 1):
        for t in (-1, 1):
            x0, x1 = s * (I["STRIP_W"] / 2 - 2.6), s * (I["STRIP_W"] / 2 + 0.5 + 4.0)
            y0, y1 = t * I["GUIDE_Y"] - I["GUIDE_L"] / 2, t * I["GUIDE_Y"] + I["GUIDE_L"] / 2
            out.append(MultiPoint([Fr.P.p((x, y, z)) for x in (x0, x1) for y in (y0, y1)
                                   for z in (I["DECK_T"], I["DECK_T"] + I["GUIDE_H"])]).convex_hull)
    return unary_union(out)


def strip3d(Fr, y0=-70.0, y1=70.0, letter=None, dz=0.0, hide=True, fill=PAPERC):
    """a blank paper strip lying on the deck, 50 mm wide, from y0 to y1 (the child's end is y0); letter: pencil letter at y0"""
    hw = I["STRIP_W"] / 2
    z = I["Z_PAPER"] + 0.1 + dz
    sp = SPoly([Fr.P.p((x, y, z)) for x, y in ((-hw, y0), (hw, y0), (hw, y1), (-hw, y1))])
    if hide and not dz:
        sp = sp.difference(guide_hides(Fr))
    o = f'<path d="{Fr.d(sp)}" fill="{fill}" stroke="{C.INK}" stroke-width="0.25" stroke-linejoin="round"/>'
    if letter:
        cx, cy = Fr.w((0, y0 + 9.0, z))
        o += C.text(cx, cy + 1.4, letter, size=LAB, weight=800, colour="#3b4046")
    return o


def strings(Fr, dz=0.0, lw=0.45):
    """the two strings: from each ear hole of the bob up to its beam hole (bob lifted by dz: the strings are slack, drawn shorter)"""
    o = ""
    for s, n in ((-1, "left"), (1, "right")):
        a = C.feat("bob", "ear_hole_" + n) + [0, 0, dz]
        b = C.feat("arch", "string_hole_" + n) - [0, 0, 1.6]
        if dz:      # slack: a gentle bow outwards
            m = (a + b) / 2 + [s * 6.0, 0, 0]
            pts = [Fr.w(a), Fr.w(m), Fr.w(b)]
            o += f'<path d="M{pts[0][0]:.2f},{pts[0][1]:.2f} Q{pts[1][0]:.2f},{pts[1][1]:.2f} {pts[2][0]:.2f},{pts[2][1]:.2f}" fill="none" stroke="{STRINGC}" stroke-width="{lw}" stroke-linecap="round"/>'
        else:
            o += poly([Fr.w(a), Fr.w(b)], STRINGC, lw)
    return o


def band(Fr, dz=0.0):
    """the rubber band round the collar, just under the ridge"""
    z = I["Z_CUP0"] + I["RIDGE_Z"] - 2.2 + dz
    r = I["TUBE_OD"] / 2 + 0.3
    pts = [Fr.w((r * math.cos(a / 24 * math.pi), r * math.sin(a / 24 * math.pi), z)) for a in range(49)]
    front = [p for i, p in enumerate(pts) if math.sin(i / 24 * math.pi) <= 0.05]
    return poly(front, BANDC, 0.9)


def drawer(Fr, marker=False, strip=None, letter=None, band_on=False, bob=True):
    """the whole shake-drawer, bob hanging at rest; strip: (y0, y1) or None"""
    o = draw(Fr, ["base", "arch"])
    if strip:
        o += strip3d(Fr, *strip, letter=letter)
    if bob:
        o += strings(Fr)
        o += draw(Fr, ["bob", "lid"] + (["marker"] if marker else []))
        if band_on:
            o += band(Fr)
    return o


def tape_marks(Fr, gap=20.0):
    """the two tape marks on the table: one against the left grip end, one 2 cm beyond the right grip end"""
    o = ""
    for x in (-I["BASE_L"] / 2 - 2.0, I["BASE_L"] / 2 + gap + 2.0):
        pts = [Fr.w((x + dx, y, 0)) for dx, y in ((-2, -14), (2, -14), (2, 14), (-2, 14))]
        o += poly(pts, C.INK, 0.25, fill=TAPEC, close=True)
    return o


def qcard(Fr, z0=None, z1=None):
    """the question-mark card over the bob and the pen point (what they do is the child's result)"""
    z0 = I["Z_PAPER"] if z0 is None else z0
    z1 = I["Z_HANG"] + 6.0 if z1 is None else z1
    r = I["CUP_R"] + 5.0
    pts = [Fr.P.p((x, 0, z)) for x in (-r, r) for z in (z0, z1)] + [Fr.P.p((x, y, z0)) for x in (-r * 0.6, r * 0.6) for y in (-16, 16)]
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts); y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    a, b = Fr.f(x0, y1), Fr.f(x1, y0)
    w, h = b[0] - a[0], b[1] - a[1]
    cx, cy = a[0] + w / 2, a[1] + h / 2
    sz = max(LAB, min(w, h) * 0.6)
    return (f'<rect x="{a[0]:.2f}" y="{a[1]:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(w, h) * 0.18:.2f}" fill="{QC}" '
            f'stroke="{C.INK}" stroke-width="0.45"/>' + C.text(cx, cy + sz * 0.36, "?", size=sz, weight=800))


def grip_hands(Fr, s=0.5):
    """the child's two hands on the two grips (cut at the wrist), wrists outwards"""
    o = ""
    for side, n in ((-1, "left"), (1, "right")):
        x, y = Fr.w(C.feat("base", "grip_" + n) + [0, -12.0, 0])
        o += C.hand(x, y, s=s, ang=180 if side < 0 else 0, press=True)
    return o


def darrow(a, b, w, hs, colour):
    """a double arrow: one halo under both heads, then the ink"""
    return (C.arrow(*a, *b, w=w, hs=hs, colour="#ffffff", halo=True) + C.arrow(*b, *a, w=w, hs=hs, colour="#ffffff", halo=True)
            + C.arrow(*a, *b, w=w, hs=hs, colour=colour, halo=False) + C.arrow(*b, *a, w=w, hs=hs, colour=colour, halo=False))


def shake_arrows(Fr, fast=True):
    """the shake: short double arrows (fast) or one long double arrow (slow), along x under the base front"""
    o = ""
    y = -I["BASE_W"] / 2 - 26.0
    if fast:
        for x in (-45, 45):
            a, b = Fr.w((x - 26, y, 0)), Fr.w((x + 26, y, 0))
            o += darrow(a, b, 0.5, 1.3, C.CORAL)
    else:
        a, b = Fr.w((-60, y, 0)), Fr.w((60, y, 0))
        o += darrow(a, b, 0.6, 1.9, C.SKY)
    return o


def pull(Fr, y_end=70.0, s=0.45):
    """the grown-up's hand pulls the strip's far end along +y (away from the child), slowly"""
    a = Fr.w((30, y_end - 30.0, I["Z_PAPER"]))
    b = Fr.w((30, y_end + 10.0, I["Z_PAPER"]))
    hx, hy = Fr.w((0, y_end, I["Z_PAPER"]))
    return C.hand(hx, hy, s=s, ang=-70, press=True) + C.arrow(*a, *b, w=0.55, hs=1.7, colour=C.SKY)


def clock(x, y, r, secs):
    """a small clock face with a filled wedge and the seconds under it ('3 s')"""
    o = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
    o += f'<path d="M{x:.2f},{y - r:.2f} A{r:.2f},{r:.2f} 0 0 1 {x + r * 0.87:.2f},{y + r * 0.5:.2f} L{x:.2f},{y:.2f} Z" fill="{C.SUN}" fill-opacity="0.55"/>'
    o += f'<path d="M{x:.2f},{y:.2f} L{x:.2f},{y - r * 0.75:.2f}" stroke="{C.INK}" stroke-width="0.45" stroke-linecap="round"/>'
    return o + C.text(x, y + r + 4.2, secs, size=LAB, weight=800)


def pencil(x, y, s=1.0, ang=35):
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({ang}) scale({s})"><rect x="0" y="-1.2" width="16" height="2.4" fill="{C.SUN}" stroke="{C.INK}" stroke-width="0.3"/>'
            f'<path d="M0,-1.2 L-3.4,0 L0,1.2 Z" fill="#f3dcb5" stroke="{C.INK}" stroke-width="0.3"/><path d="M-3.4,0 L-2.3,-0.4 L-2.3,0.4 Z" fill="{C.INK}"/>'
            f'<rect x="16" y="-1.2" width="2.6" height="2.4" fill="{C.CORAL}" stroke="{C.INK}" stroke-width="0.3"/></g>')


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 34.0
    body = ""
    arrows = []
    cells = []

    def cell(names, box, tagtxt, size_txt, x_lab, extra_items=None, view=VIEW):
        P = C.Proj([C.Item(n) for n in names], view)
        Fr = C.Frame(P, C.auto_region(P, pad=0.02), box)
        return Fr, Fr.paint(None, 0.25)

    # base (top-front view)
    Fr, g = cell(["base"], (1.0, 1.0, 54.0, 21.0), None, None, None, view=(40, -20))
    body += g
    for n in ("left", "right"):
        p = C.feat("base", "grip_" + n)
    body += tag(28.0, H - 6.4, f"×{PARTS['base']['qty']} base") + C.text(28.0, H - 0.6, tr("168 × 76 mm"), size=LAB, weight=600)
    # arch (front)
    Fr, g = cell(["arch"], (60.0, 0.5, 36.0, 21.0), None, None, None, view="front")
    body += g
    body += tag(78.0, H - 6.4 + 0.0, f"×{PARTS['arch']['qty']} arch") + C.text(78.0, H - 0.6, tr("168 mm tall"), size=LAB, weight=600)
    # bob (iso-ish) and lid
    Fr, g = cell(["bob"], (104.0, 2.0, 26.0, 20.0), None, None, None, view=(25, -28))
    body += g
    body += tag(117.0, H - 6.4, f"×{PARTS['bob']['qty']} bob") + C.text(117.0, H - 0.6, tr("64 × 45 mm"), size=LAB, weight=600)
    Fr, g = cell(["lid"], (140.0, 6.0, 26.0, 13.0), None, None, None, view=(25, -28))
    body += g
    body += tag(153.0, H - 6.4, f"×{PARTS['bob_lid']['qty']} lid") + C.text(153.0, H - 0.6, tr("49 × 54 mm"), size=LAB, weight=600)
    save("bom.svg", W, H, body, "What you need, the printed parts: the base with four paper guides and a grip at each end (×1, 168 × 76 mm); "
         "the arch with two beam holes and a hang line on each leg (×1, 168 mm tall); the bob, a cup with a collar and two ears "
         "(×1, 64 × 45 mm); the push-on lid (×1, 49 × 54 mm).",
         page=2, kind="bom", parts_in_state=["base", "arch", "bob", "bob_lid"], parts_drawn=["base", "arch", "bob", "bob_lid"],
         new_parts=[{"id": k, "qty": PARTS[k]["qty"]} for k in ("base", "arch", "bob", "bob_lid")],
         arrows=arrows, shows_answer=False, hides="no strip, no marker")


# ================================================================ page 6 / 8: guess cards
def card_art(x, y, kind, s=1.0):
    """symbols only, differing by shape: fast = a hand with many short double arrows; same = two equal arrows with an
    equals sign; slow = one long single arrow and a clock. No line drawn on any strip."""
    o = ""
    if kind == "fast":
        o += C.hand(x - 12 * s, y + 7 * s, s=0.55 * s, ang=180, press=True)
        for i, (dx, dy) in enumerate(((-2, 1), (6, -2), (6, 5), (14, 1.5))):
            a, b = (x + (dx - 3) * s, y + (dy + 2) * s), (x + (dx + 3) * s, y + (dy + 2) * s)
            o += C.arrow(*a, *b, w=0.5, hs=1.3, colour=C.CORAL, halo=False) + C.arrow(*b, *a, w=0.5, hs=1.3, colour=C.CORAL, halo=False)
    elif kind == "same":
        for dy in (-2.5, 7.5):
            a, b = (x - 14 * s, y + dy * s), (x + 4 * s, y + dy * s)
            o += C.arrow(*a, *b, w=0.7, hs=1.8, colour=C.LEAF, halo=False)
        o += (f'<rect x="{x + 8 * s:.2f}" y="{y + 0.6 * s:.2f}" width="{7 * s:.2f}" height="{1.2 * s:.2f}" fill="{C.INK}"/>'
              f'<rect x="{x + 8 * s:.2f}" y="{y + 3.6 * s:.2f}" width="{7 * s:.2f}" height="{1.2 * s:.2f}" fill="{C.INK}"/>')
    else:
        a, b = (x - 16 * s, y + 2.5 * s), (x + 6 * s, y + 2.5 * s)
        o += C.arrow(*a, *b, w=0.8, hs=2.0, colour=C.SKY, halo=False)
        o += clock(x + 13 * s, y + 2.5 * s, 3.6 * s, "")
    return o


GUESS = [("card-fast.svg", "fast", "fast shake"), ("card-same.svg", "same", "the same"), ("card-slow.svg", "slow", "slow push")]
GALT = {"fast": "a hand with many short double arrows", "same": "two equal arrows and an equals sign",
        "slow": "one long single arrow and a clock"}


def guess_cards():
    W, H = 56.0, 30.0
    for name, kind, word in GUESS:
        body = f'<rect x="0.4" y="0.4" width="{W - 0.8}" height="{H - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
        body += card_art(W / 2, 9.0, kind, s=1.15) + C.text(W / 2, H - 3.0, tr(word), size=LAB, weight=800)
        save(name, W, H, body, f"Guess card: {GALT[kind]}; the words '{word}' under it. No line is drawn.", page=6, kind="guess",
             parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="one option of three, all offered; no strip, no line")
    # page 8: the same three cards in one row, smaller
    W, H = 182.0, 24.0
    body = ""
    for i, (name, kind, word) in enumerate(GUESS):
        x0 = 4.0 + i * 60.0
        body += f'<rect x="{x0:.2f}" y="0.4" width="54" height="{H - 0.8}" rx="2.0" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
        body += card_art(x0 + 27.0, 5.6, kind, s=0.95) + C.text(x0 + 27.0, H - 2.6, tr(word), size=LAB, weight=800)
    save("cards.svg", W, H, body, "The three guess cards again, in a row: fast shake (a hand with many short double arrows), the same "
         "(two equal arrows and an equals sign), slow push (one long arrow and a clock). No line is drawn.", page=8, kind="guess",
         parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False, hides="all three options offered, none marked")


# ================================================================ page 7: steps 1-6 (56 x 40 mm)
SW, SH = 56.0, 44.0
FULL_EXTRA = [(0, 45, 0), (0, -45, 0)]


def step1():
    lift = 26.0
    Fr = fr((1.0, 6.0, SW - 2.0, SH - 7.0), marker=False, pad=0.02, extra=[(0, 0, I["Z_BEAM_TOP"] + lift)] + FULL_EXTRA)
    body = draw(Fr, ["base"])
    ox, oy = off(Fr, lift)
    body += f'<g transform="translate({ox:.2f},{oy:.2f})">{draw(Fr, ["arch"])}{strings(Fr)}{draw(Fr, ["bob", "lid"])}</g>'
    arrows = []
    for n in ("left", "right"):
        sk = C.feat("base", "socket_" + n)
        tx, ty = Fr.w(sk)
        body += C.arrow(tx + 2.0, ty - 6.5, tx + 2.0, ty - 0.8, w=0.6, hs=1.8, colour=C.CORAL)
        arrows.append({"target": "base.socket_" + n, "tip_gap_mm": round(abs(tipgap(Fr, (tx + 2.0, ty - 0.8), sk)), 2)})
    bx, by = Fr.w((0, -10, I["Z_CUP0"] - 2.0))
    body += C.hand(bx, by + oy, s=0.42, ang=90, press=True)
    hl = Fr.w(C.feat("arch", "hang_line_left"))
    body += C.arrow(hl[0] - 6.0, hl[1] + oy - 5.0, hl[0] - 0.6, hl[1] + oy - 0.4, w=0.45, hs=1.4)
    arrows.append({"target": "arch.hang_line_left", "tip_gap_mm": 0.6})
    body += label(1.0, 4.2, "hang lines facing you", anchor="start", halo=False)
    body += tag(SW - 1.0, SH - 1.6, "×1 base", anchor="end") + tag(1.0, SH - 1.6, "×1 arch", anchor="start")
    save("step-1.svg", SW, SH, body, "Step 1: the base on the table; the arch, with the bob tied on, is held just above it, hang lines facing "
         "the reader; an arrow points down into each socket; a grown-up's hand (cut at the wrist) holds the bob from below.",
         page=7, kind="build", step="1", parts_in_state=["base", "arch", "bob", "bob_lid"], parts_drawn=["base", "arch", "bob", "bob_lid"],
         new_parts=[{"id": "base", "qty": 1}, {"id": "arch", "qty": 1}], arrows=arrows, shows_answer=False, hides="no strip, no marker")


def step2():
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 2.0), pad=0.02, extra=FULL_EXTRA)
    body = drawer(Fr)
    # the hand going away, down and out
    bx, by = Fr.w((0, -10, I["Z_CUP0"] - 2.0))
    body += C.hand(bx + 14.0, by + 2.0, s=0.42, ang=60, press=True) + C.arrow(bx + 4.0, by - 2.0, bx + 10.0, by + 1.0, w=0.5, hs=1.4)
    # level line: lid top to the hang line, with a zoom circle
    lt = Fr.w(C.feat("bob_lid", "lid_top") + [0, -I["LID_R_OUT"], 0])
    hl = Fr.w(C.feat("arch", "hang_line_left"))
    body += poly([hl, lt], C.CORAL, 0.4, dash="1 0.7")
    zx, zy, zr, k = 9.5, 9.0, 8.2, 3.0
    wx, wy = Fr.P.p(C.feat("arch", "hang_line_left"))
    h = zr / (k * Fr.s)
    Z = C.Frame(Fr.P, (wx - h * 0.5, wy - h, wx + h * 1.5, wy + h), (zx - zr, zy - zr, 2 * zr, 2 * zr))
    zin = Z.paint(["arch", "bob", "lid"], 0.5) + poly([Z.w(C.feat("arch", "hang_line_left")), Z.w(C.feat("bob_lid", "lid_top") + [0, -I["LID_R_OUT"], 0])], C.CORAL, 0.6, dash="1.2 0.8")
    body += C.zoom(zx, zy, zr, zin, src=hl, uid="z2")
    body += label(SW - 1.0, 4.2, "level", anchor="end", halo=True)
    save("step-2.svg", SW, SH, body, "Step 2: the whole shake-drawer, no strip: the arch stands in the base and the bob hangs on its two "
         "strings from the beam; the grown-up's hand moves away; a dashed line joins the top of the lid to the hang line on the "
         "arch leg, and a zoom circle shows them level.", page=7, kind="build", step="2",
         parts_in_state=["base", "arch", "bob", "bob_lid"], parts_drawn=["base", "arch", "bob", "bob_lid"], new_parts=[],
         no_new_parts_reason="the grown-up lets go: nothing new is fitted",
         arrows=[{"target": "arch.hang_line_left", "tip_gap_mm": 0.0}], shows_answer=False, hides="no strip, no marker")


def step3():
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 2.0), pad=0.02, extra=FULL_EXTRA)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -70, 20)
    body += strings(Fr) + draw(Fr, ["bob", "lid"])
    a, b = Fr.w((0, -66, I["Z_PAPER"])), Fr.w((0, -40, I["Z_PAPER"]))
    body += C.arrow(*a, *b, w=0.7, hs=2.0, colour=C.CORAL)
    g = C.feat("base", "paper_guide_right_near")
    gx, gy = Fr.w(g)
    body += C.arrow(gx + 8.0, 19.0, gx + 0.5, gy - 0.6, w=0.45, hs=1.4) + label(SW - 0.6, 17.0, "paper guide", anchor="end")
    body += tag(1.0, SH - 1.6, "×1 strip", anchor="start")
    save("step-3.svg", SW, SH, body, "Step 3: the shake-drawer as in step 2; a blank paper strip slides in from the front, under the paper "
         "guides and under the bob (an arrow along it); a callout names one paper guide.", page=7, kind="build", step="3",
         parts_in_state=["base", "arch", "bob", "bob_lid"], parts_drawn=["base", "arch", "bob", "bob_lid"], new_parts=[{"id": "strip", "qty": 1}],
         arrows=[{"target": "base.paper_guide_right_near", "tip_gap_mm": tipgap(Fr, (gx + 0.5, gy - 0.6), g)}], shows_answer=False, hides="blank strip")


def step4():
    lift = 68.0
    Fr = fr((1.0, 1.0, SW - 2.0, SH - 2.0), marker=True, pad=0.02, extra=FULL_EXTRA, marker_dz=lift)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -70, 70) + strings(Fr)
    body += draw(Fr, ["bob", "lid", "marker"])
    top = Fr.w((0, -8, I["Z_CUP0"] + I["COLLAR_TOP"] + lift + 30))
    tip = Fr.w((0, -8, I["Z_CUP0"] + I["COLLAR_TOP"] + lift - 6))
    body += C.arrow(top[0] + 9.0, top[1], tip[0] + 9.0, tip[1], w=0.6, hs=1.8, colour=C.CORAL)
    body += band(Fr)
    cx, cy = Fr.w(C.feat("bob", "collar") + [0, 0, -2.2])
    body += C.arrow(cx - 12.0, cy - 4.0, cx - 5.2, cy - 0.2, w=0.45, hs=1.4) + label(1.0, cy - 5.4, "rubber band", anchor="start")
    body += tag(SW - 1.0, SH - 1.6, "×1 marker", anchor="end") + tag(1.0, SH - 1.6, "×1 rubber band", anchor="start")
    save("step-4.svg", SW, SH, body, "Step 4: the marker, cap off, tip down, going into the bob's collar from above, with an arrow down; a red "
         "rubber band round the collar, named by a callout. The strip lies blank under the bob.", page=7, kind="build", step="4",
         parts_in_state=["base", "arch", "bob", "bob_lid", "marker"], parts_drawn=["base", "arch", "bob", "bob_lid", "marker"],
         new_parts=[{"id": "marker", "qty": 1}, {"id": "rubber_band", "qty": 1}],
         arrows=[{"target": "bob.collar", "tip_gap_mm": 1.0}], shows_answer=False, hides="blank strip; marker above the paper")


def step5():
    Fr = fr((19.0, 1.0, SW - 20.0, SH - 2.0), marker=True, pad=0.02, extra=FULL_EXTRA)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -70, 70) + strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    tp = C.feat("bob", "marker_tip")
    tx, ty = Fr.w(tp)
    zx, zy, zr, k = 10.0, SH - 11.5, 9.0, 3.0
    wx, wy = Fr.P.p(tp)
    h = zr / (k * Fr.s)
    Z = C.Frame(Fr.P, (wx - h, wy - h * 0.6, wx + h, wy + h * 1.4), (zx - zr, zy - zr, 2 * zr, 2 * zr))
    zin = Z.paint(["base"], 0.5) + strip3d(Z, -70, 70) + Z.paint(["marker"], 0.5)
    zt = Z.w(tp)
    zin += C.arrow(zt[0] - 6.0, zt[1] - 5.0, zt[0] - 1.0, zt[1] - 0.4, w=0.5, hs=1.5)
    body += C.zoom(zx, zy, zr, zin, src=(tx, ty), uid="z5")
    mt = Fr.w((0, 0, I["Z_CUP0"] + I["COLLAR_TOP"] + 60))
    body += C.arrow(mt[0] + 5.0, mt[1] - 2.0, mt[0] + 5.0, mt[1] + 7.0, w=0.6, hs=1.8, colour=C.CORAL)
    body += label(1.0, 4.2, "tip just touches", anchor="start", halo=True)
    save("step-5.svg", SW, SH, body, "Step 5: the marker slid down through the bob until its tip just touches the blank strip; a zoom circle "
         "shows the tip on the paper.", page=7, kind="build", step="5",
         parts_in_state=["base", "arch", "bob", "bob_lid", "marker"], parts_drawn=["base", "arch", "bob", "bob_lid", "marker"], new_parts=[],
         no_new_parts_reason="the marker of step 4 slides down: nothing new is fitted",
         arrows=[{"target": "bob.marker_tip", "tip_gap_mm": 0.6}], shows_answer=False, hides="blank strip: nothing drawn yet")


def step6():
    Fr = fr((1.0, 1.0, SW - 14.0, SH - 2.0), marker=True, pad=0.02, extra=FULL_EXTRA)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -70, 70) + strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    body += clock(SW - 7.0, 12.0, 4.6, "3 s")
    cb = C.feat("bob", "ear_hole_right") + [0, -10, -12]
    bx, by = Fr.w(cb)
    body += C.arrow(SW - 7.0, 26.0, bx + 0.8, by, w=0.45, hs=1.4) + label(SW - 1.0, 31.0, "still", anchor="end")
    save("step-6.svg", SW, SH, body, "Step 6: the whole shake-drawer standing still, the bob hanging still on its two strings over the blank "
         "strip; a clock beside it shows 3 seconds.", page=7, kind="build", step="6",
         parts_in_state=["base", "arch", "bob", "bob_lid", "marker"], parts_drawn=["base", "arch", "bob", "bob_lid", "marker"], new_parts=[],
         no_new_parts_reason="waiting: nothing new is fitted",
         arrows=[{"target": "bob.ear_hole_right", "tip_gap_mm": 2.0}], shows_answer=False, hides="nothing moves; blank strip")


# ================================================================ pages 8-9: the shakes
def letter_step(name, letter, page, step, W, H, alt):
    """the strip's near end (in front of the base) with a pencil writing the letter on it"""
    Fr = fr((1.0, 1.0, W - 2.0, H - 2.0), marker=True, pad=0.04, extra=[(0, -100, 0)] + FULL_EXTRA)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -90, 70, letter=letter) + strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    cx, cy = Fr.w((0, -81, I["Z_PAPER"]))
    body += pencil(cx + 7.0, cy - 1.0, s=0.8, ang=-35)
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=["base", "arch", "bob", "bob_lid", "marker"],
         parts_drawn=["base", "arch", "bob", "bob_lid", "marker"], new_parts=[], arrows=[], shows_answer=False,
         hides="blank strip, only the pencil letter")


SHAKE_VIEW = (34, -24)


def shake_step(name, page, step, W, H, fast, pull_on, alt, stop=False):
    Fr = fr((1.0, 1.0, W - 2.0, H - 2.0), marker=True, pad=0.02, extra=[(0, 118, 0), (0, -58, 0), (-90, 0, 0), (108, 0, 0)],
            view=SHAKE_VIEW)
    body = tape_marks(Fr) + draw(Fr, ["base", "arch"]) + strip3d(Fr, -60, 112) + strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    if not stop:
        body += qcard(Fr)
        body += shake_arrows(Fr, fast)
    body += grip_hands(Fr, s=0.36 if W < 40 else 0.42)
    if pull_on:
        body += pull(Fr, y_end=112.0, s=0.32 if W < 40 else 0.38)
    if stop:
        x, y = W - 7.0, 7.0
        body += (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.2" fill="#ffffff" stroke="{C.CORAL}" stroke-width="0.8"/>'
                 + C.hand(x, y + 0.6, s=0.42, ang=-90, press=True))
    arrows = [{"target": "base.grip_left", "tip_gap_mm": 0.0}, {"target": "base.grip_right", "tip_gap_mm": 0.0}]
    hides = "no shake shown" if stop else "the bob and the pen point are covered by a question-mark card: what they do is the child's result"
    save(name, W, H, body, alt, page=page, kind="try", step=step, parts_in_state=["base", "arch", "bob", "bob_lid", "marker"],
         parts_drawn=["base", "arch", "bob", "bob_lid", "marker"], new_parts=[], arrows=arrows, shows_answer=False, hides=hides)


def page8():
    W, H = 42.0, 40.0
    letter_step("step-7.svg", "A", 8, "7", W, H, "Step 7: the shake-drawer with a blank strip under the pen; a pencil writes A on the "
                "strip's near end.")
    shake_step("step-8.svg", 8, "8", W, H, True, False, "Step 8: the child's two hands on the two grips of the base, between the two tape "
               "marks on the table; three short red double arrows: shake fast. The bob and the pen point are covered by a question-mark card.")
    shake_step("step-9.svg", 8, "9", W, H, True, True, "Step 9: as step 8, the hands shake the base fast; a grown-up's hand pulls the "
               "strip's far end slowly away (blue arrow). The bob and the pen point are covered by a question-mark card.")
    shake_step("step-10.svg", 8, "10", W, H, True, False, "Step 10: the hands rest on the grips, nothing moves; a stop sign (a raised "
               "hand in a circle).", stop=True)


def strip_swap():
    """step 11: the old strip leaves at the far end (the grown-up pulls it), a new one comes in from the near end"""
    W, H = 34.0, 27.0
    Fr = fr((1.0, 1.0, W - 2.0, H - 2.0), marker=True, pad=0.02, view=SHAKE_VIEW, extra=[(0, 150, 0), (0, -100, 0), (-90, 0, 0), (90, 0, 0)])
    body = strip3d(Fr, 46, 140, hide=False) + draw(Fr, ["base", "arch"])
    body += strip3d(Fr, -100, -46, hide=False)
    body += strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    a, b = Fr.w((-34, 80, I["Z_PAPER"])), Fr.w((-34, 140, I["Z_PAPER"]))
    body += C.arrow(*a, *b, w=0.55, hs=1.6, colour=C.MIST)
    a, b = Fr.w((34, -95, I["Z_PAPER"])), Fr.w((34, -50, I["Z_PAPER"]))
    body += C.arrow(*a, *b, w=0.55, hs=1.6, colour=C.CORAL)
    hx, hy = Fr.w((0, 136, I["Z_PAPER"]))
    body += C.hand(hx, hy, s=0.3, ang=-70, press=True)
    save("step-11.svg", W, H, body, "Step 11: a grown-up's hand pulls the old strip out at the far end (grey arrow); a new blank strip "
         "slides in from the near end, towards the paper guides (red arrow).", page=9, kind="try", step="11",
         parts_in_state=["base", "arch", "bob", "bob_lid", "marker"], parts_drawn=["base", "arch", "bob", "bob_lid", "marker"],
         new_parts=[{"id": "strip", "qty": 1}], arrows=[], shows_answer=False, hides="the old strip's far end is drawn blank: its line is not shown")


def page9():
    W, H = 34.0, 27.0
    strip_swap()
    letter_step("step-12.svg", "B", 9, "12", W, H, "Step 12: the shake-drawer with a new blank strip; a pencil writes B on its near end.")
    Fr = fr((1.0, 1.0, W - 12.0, H - 2.0), marker=True, pad=0.02, extra=FULL_EXTRA)
    body = draw(Fr, ["base", "arch"]) + strip3d(Fr, -70, 70) + strings(Fr) + draw(Fr, ["bob", "lid", "marker"]) + band(Fr)
    body += clock(W - 6.0, 10.0, 4.2, "3 s")
    save("step-13.svg", W, H, body, "Step 13: the whole shake-drawer standing still, the bob hanging still; a clock shows 3 seconds.",
         page=9, kind="try", step="13", parts_in_state=["base", "arch", "bob", "bob_lid", "marker"],
         parts_drawn=["base", "arch", "bob", "bob_lid", "marker"], new_parts=[], arrows=[], shows_answer=False, hides="nothing moves; blank strip")
    shake_step("step-14.svg", 9, "14", W, H, False, False, "Step 14: the child's two hands on the grips, between the tape marks; one long "
               "blue double arrow: push slowly, 2 seconds each way. The bob and the pen point are covered by a question-mark card.")
    shake_step("step-15.svg", 9, "15", W, H, False, True, "Step 15: as step 14, the hands push slowly; a grown-up's hand pulls the strip's "
               "far end slowly away (blue arrow). The bob and the pen point are covered by a question-mark card.")
    # the 2 s clock on step 14: added to the saved file
    p = F("step-14.svg")
    t = open(p).read()
    t = t.replace("</svg>", f'<rect x="{W - 10.6:.2f}" y="0" width="10.6" height="14.6" rx="1.2" fill="#ffffff" fill-opacity="0.92"/>' + clock(W - 5.3, 4.6, 3.4, "2 s") + "</svg>")
    open(p, "w").write(t)


# ================================================================ page 10: guess against what I saw
def find_table():
    W, H = 182.0, 27.0
    cols = [("which drew the wider line?", 66.0), ("Shake A, fast", 38.0), ("Shake B, slow", 38.0), ("the same", 38.0)]
    rows = [("my guess (tick again)", 9.0), ("what I saw (tick)", 9.0)]
    body = ""
    x = 0.5
    xs = []
    for name, w in cols:
        xs.append((x, w))
        body += f'<rect x="{x:.2f}" y="0.5" width="{w:.2f}" height="8" fill="#f2f4f6" stroke="{C.INK}" stroke-width="0.35"/>'
        body += label(x + 1.6, 6.0, name, anchor="start", halo=False)
        x += w
    y = 8.5
    for name, h in rows:
        for i, (x0, w) in enumerate(xs):
            body += f'<rect x="{x0:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
            if i == 0:
                body += label(x0 + 1.6, y + 6.3, name, anchor="start", halo=False)
            else:
                body += f'<rect x="{x0 + w / 2 - 2.6:.2f}" y="{y + 1.9:.2f}" width="5.2" height="5.2" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
        y += h
    # strip C: the child's own shake, guess against what was seen (fix-r9-PL-1-r1, judge C)
    y += 1.5
    body += f'<rect x="0.5" y="{y:.2f}" width="66" height="9" fill="#f2f4f6" stroke="{C.INK}" stroke-width="0.35"/>'
    body += label(2.1, y + 6.3, "my shake C (tick)", anchor="start", halo=False)
    for k, nm in enumerate(("my guess", "what I saw")):
        x0 = 66.5 + k * 57.0
        body += f'<rect x="{x0:.2f}" y="{y:.2f}" width="57" height="9" fill="#ffffff" stroke="{C.INK}" stroke-width="0.35"/>'
        body += label(x0 + 1.6, y + 6.3, nm + ":", anchor="start", halo=False)
        for j, wd in enumerate(("wide", "thin")):
            bx = x0 + (22.0 if k == 0 else 25.0) + j * 17.0
            body += f'<rect x="{bx:.2f}" y="{y + 1.9:.2f}" width="5.2" height="5.2" rx="0.8" fill="#ffffff" stroke="{C.INK}" stroke-width="0.45"/>'
            body += label(bx + 6.4, y + 6.3, wd, anchor="start", halo=False)
    y += 9.0
    H = y + 0.5
    save("find-table.svg", W, H, body, "A table to tick: which drew the wider line? Columns Shake A, fast; Shake B, slow; the same. Rows: "
         "my guess (tick again) and what I saw (tick). Below, a row for my shake C: my guess wide or thin, what I saw wide or thin; every box empty.", page=10, kind="guess", parts_in_state=[], parts_drawn=[],
         arrows=[], shows_answer=False, hides="all boxes empty")


# ================================================================ page 13: the science (after the reveal)
def science():
    W, H = 86.0, 80.0

    def scene(fast):
        o = ""
        bx = 34.0
        o += f'<rect x="{bx - 26:.2f}" y="2" width="52" height="4" rx="1" fill="{C.COLOUR["arch"]}" stroke="{C.INK}" stroke-width="0.4"/>'
        bob_x = bx if fast else bx + 10.0
        yb = 48.0
        o += poly([(bx - 7, 6), (bob_x - 7, yb + 2)], STRINGC, 0.45) + poly([(bx + 7, 6), (bob_x + 7, yb + 2)], STRINGC, 0.45)
        o += f'<rect x="{bob_x - 10:.2f}" y="{yb:.2f}" width="20" height="13" rx="2" fill="{C.COLOUR["bob"]}" stroke="{C.INK}" stroke-width="0.45"/>'
        o += f'<rect x="{bob_x - 1.8:.2f}" y="{yb + 13:.2f}" width="3.6" height="7" fill="{C.COLOUR["marker"]}" stroke="{C.INK}" stroke-width="0.3"/>'
        o += f'<rect x="{bx - 30:.2f}" y="{yb + 20:.2f}" width="60" height="4" rx="0.8" fill="{C.COLOUR["base"]}" stroke="{C.INK}" stroke-width="0.45"/>'
        if fast:
            for x in (bx - 18, bx + 18):
                o += darrow((x - 8, yb + 28.5), (x + 8, yb + 28.5), 0.5, 1.4, C.CORAL)
            o += C.text(5.0, 16, "A", size=8.0, weight=800)
        else:
            o += C.arrow(bx - 16, yb + 28.5, bx + 16, yb + 28.5, w=0.6, hs=1.7, colour=C.SKY)
            o += C.arrow(bob_x - 22, yb + 6.5, bob_x - 12, yb + 6.5, w=0.55, hs=1.5, colour=C.SKY)
            o += C.text(5.0, 16, "B", size=8.0, weight=800)
        sx = 70.0
        o += f'<rect x="{sx:.2f}" y="4" width="13" height="72" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
        if fast:
            pts = [(sx + 6.5 + (4.6 if i % 2 else -4.6), 6 + i * 2.5) for i in range(28)]
        else:
            pts = [(sx + 6.5 + 0.3 * math.sin(i), 6 + i * 2.5) for i in range(28)]
        o += poly(pts, "#2b2f33", 0.5)
        return o

    save("why-fast.svg", W, H, scene(True), "Diagram A: the base shakes fast left and right (short red double arrows); the bob on its two "
         "strings stays almost still above it; beside it, strip A with a wide zigzag.", page=13, kind="science", parts_in_state=[],
         parts_drawn=[], arrows=[], shows_answer=True, hides="after the reveal (page 13)")
    save("why-slow.svg", W, H, scene(False), "Diagram B: the base moves slowly to one side (one long blue arrow); the bob on its two "
         "strings goes along with it (a blue arrow at the bob); beside it, strip B with an almost straight line.", page=13,
         kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True, hides="after the reveal (page 13)")


def main():
    bom()
    guess_cards()
    step1()
    step2()
    step3()
    step4()
    step5()
    step6()
    page8()
    page9()
    find_table()
    science()
    json.dump(MAN, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
