#!/usr/bin/env python3
"""MA-2 page furniture: cover, facts strip, who's who, parts tray (bom.svg, from parts.json and the meshes), home-kit
strip (kit.svg, from contract.home), map-mark panel, the four everyday-life tiles and the page-12 activity (type F:
finish the spinning pattern; the 12-point pattern is gear 30's, computed by the CAD's procedure).

Run after make_figs.py: .venv/bin/python content/MA-2/illustrations/make_comic_figs.py
"""
import html
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from comic import ComicPage, ColourPage, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT  # noqa: E402
from whoswho import whoswho  # noqa: E402
import cadfig as C  # noqa: E402
from make_comic import device, loose, card  # noqa: E402  (re-runs the comic script; cheap)

F = lambda n: os.path.join(HERE, n)
K = json.load(open(os.path.join(ROOT, "experiments", "MA-2", "contract.json")))
PARTS = json.load(open(os.path.join(ROOT, "experiments", "MA-2", "cad", "parts.json")))
MESH = json.load(open(os.path.join(ROOT, "experiments", "MA-2", "cad", "check_mesh.json")))["summary"]
T = C.text


def save(name, w, h, body, title):
    open(F(name), "w").write(C.svg(w, h, body, title))


# ---------------------------------------------------------------- cover
def cover():
    pg = ComicPage("Cover", h=128, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("humroom", pan=0.45, zoom=1.0).alt(
        "The Hum Room table. A toothed ring is taped on a sheet of paper; wheel 24 sits inside it with its arrow at the "
        "start triangle and a marker standing in its outer hole. The paper is still empty: nothing is drawn yet. "
        "Teo and Pia look on; Coil sits on the table edge.")
    p.raw(f'<rect x="0" y="86" width="182" height="42" fill="#c99a62" stroke="{INK}" stroke-width="0.5"/>')
    p.raw(device([("ring",), ("wheel_24", 0.0)], 91, 100, 92, squash=0.42, sheet=(105, 100), pen=("wheel_24", 0.0)))
    # fx-MA-2-1 (judge D r1, brief rule §3.2): no '?' card on the cover: no drawing exists yet, so the paper shows empty
    p.char("teo", "look", "r", x=22, base=126, h=74)
    p.char("pia", "think", "l", x=160, base=126, h=70)
    p.coil("question", x=142, base=88, h=9, face="l")
    pg.save(F("cover.svg"))


def facts():
    W, H = 182.0, 37.0
    items = [("Ages", "6–8 and 9–12"), ("Difficulty", "2"), ("Session", "35 min (6–8), 50 min (9–12)"),
             ("Print", f"about {round(MESH['total_hours'], 1)} h, about {round(MESH['total_grams'])} g (model estimates)"),
             ("Builds on", "gears that mesh, shapes that roll"), ("From the gear set", "gear 30 (9–12; a 6–8 choice) and gear 45 (9–12)")]
    rows = [[items[0], items[1]], [items[2], items[4]], [items[3]], [items[5]]]
    o = [f'<rect x="0.3" y="0.3" width="{W - 0.6}" height="{H - 0.6}" rx="2.5" fill="#fffaf0" stroke="{INK}" stroke-width="0.5"/>']
    for r, row in enumerate(rows):
        for c, (k, v) in enumerate(row):
            x, y = (3, 92)[c], 7.6 + r * 8.4
            o.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="3.9" fill="{INK}"><tspan font-weight="800">{html.escape(k)}:</tspan> '
                     f'<tspan font-weight="500">{html.escape(v)}</tspan></text>')
    o.append(T(W - 3, H - 2.2, "", size=3.9))
    save("facts.svg", W, H, "".join(o), "Facts: " + "; ".join(f"{k}: {v}" for k, v in items))


# ---------------------------------------------------------------- page 2
def bom():
    """parts tray; fx-MA-2-1 (page-2 budget, template §5 (c)): 30 -> 24.5 mm high, labels kept at 3.9-4.0 mm (11 pt)"""
    W, H = 182.0, 24.5
    o = []
    printed = [p for p in PARTS if not p.get("variant")]
    xs = [18, 56, 88]
    from make_figs import icon
    for p, x in zip(printed, xs):
        sz = {"ring": 19.5, "wheel_24": 14.0, "wheel_18": 11.0}[p["id"]]
        o.append(icon(p["id"], x, 10.3, sz))
        o.append(T(x, 23.6, f"{p['name']} ×{p['qty']}", size=4.0, weight=800))
    o.append(f'<rect x="104" y="0.5" width="77.5" height="23.5" rx="2.5" fill="#f3f0fa" stroke="{MIST}" stroke-width="0.4" stroke-dasharray="1.4 1"/>')
    o.append(T(142.75, 4.6, "from the gear set, not printed here", size=3.9, weight=800, colour=PLUM))
    o.append(T(142.75, 8.9, "9–12; gear 30 is also a 6–8 choice", size=3.9, weight=600, colour=PLUM))
    for key, x in (("gear30", 126), ("gear45", 160)):
        o.append(icon(key, x, 14.4, 7.6 if key == "gear30" else 9.4))
        o.append(T(x, 22.9, f"{C.NAME[key]} ×1", size=3.9, weight=800))
    save("bom.svg", W, H, "".join(o), "Printed parts: ring x1, wheel 24 x1, wheel 18 x1. From the gear set (already printed, "
         "not printed here; 9-12, and gear 30 is also a 6-8 choice): gear 30 x1, gear 45 x1.")


def kit():
    W, H = 182.0, 27.0   # fx-MA-2-1: 30.5 -> 27 mm (page-2 budget, template §5 (c)); labels stay 3.9 mm
    need = K["home"]["needed"]
    nice = K["home"]["nice"]
    o = [f'<rect x="0.3" y="0.3" width="82" height="{H - 0.6}" rx="2.5" fill="#eef7f1" stroke="{INK}" stroke-width="0.5"/>',
         T(3, 5.6, "Needed", size=4.2, anchor="start", weight=800, colour=LEAF),
         f'<rect x="85" y="0.3" width="96.7" height="{H - 0.6}" rx="2.5" fill="#fffaf0" stroke="{INK}" stroke-width="0.5"/>',
         T(88, 5.6, "Nice to have", size=4.2, anchor="start", weight=800, colour=SUN)]
    # needed (fx-MA-2-1, judge B r1): paper x5 (6-8) / x7 (9-12), tape 4 strips per sheet, one marker (or a sharp pencil)
    o.append(f'<rect x="10" y="8.5" width="8" height="9.5" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/><rect x="12" y="7.5" width="8" height="9.5" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>')
    o.append(T(15, 20.9, "paper ×5 / ×7", size=3.9))
    o.append(T(15, 25.3, "6–8 / 9–12", size=3.9, weight=500))
    o.append(f'<use href="../../../design/style/assets.svg#prop-tape" x="36.5" y="6.5" width="11" height="11"/>')
    o.append(T(42, 20.9, "tape", size=3.9))
    o.append(T(42, 25.3, "4 strips/sheet", size=3.9, weight=500))
    o.append(C.marker((67, 17.6), lean=(0.3, 0.9), L=6.8, W=2.6, colour=CORAL))
    o.append(T(68.5, 20.9, "marker ×1", size=3.9))
    o.append(T(68.5, 25.3, "thin felt-tip", size=3.9, weight=500))
    labels = [("pencil", "prop-pencil"), ("journey map", "prop-map"), ("second colour", None), ("pot", "prop-cup"), ("cardboard", None)]
    xs = [96, 114, 133, 152, 170]
    for (lab, sid), x in zip(labels, xs):
        if sid:
            o.append(f'<use href="../../../design/style/assets.svg#{sid}" x="{x - 5.5}" y="6.5" width="11" height="11"/>')
        elif lab == "cardboard":
            o.append(f'<rect x="{x - 7}" y="8.5" width="13" height="8" fill="#c9a06a" stroke="{INK}" stroke-width="0.4"/>')
        else:
            for j, col in enumerate((CORAL, LEAF, SKY)):
                o.append(f'<rect x="{x - 5 + 3.5 * j}" y="7" width="2.4" height="10.5" fill="{col}" stroke="{INK}" stroke-width="0.3"/>')
        for j, ln in enumerate(lab.split(" ")):
            o.append(T(x, 20.9 + 4.4 * j, ln, size=3.9))
    title = ("Needed from home: " + "; ".join(f"{i['item']} ({i['qty']})" for i in need) + ". Nice to have: " +
             "; ".join(f"{i['item']} ({i['why']})" for i in nice) + ".")
    save("kit.svg", W, H, "".join(o), title)


# ---------------------------------------------------------------- page 11: map mark
def mapmark():
    pg = ComicPage("Mark the map", w=80, h=40, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.4, zoom=1.0).alt(
        "The big map's Hum Room region: circle 6 holds a tiny four-point pattern with the number 4 beside it (a worked "
        "example); the trail is coloured on to circle 7; Coil arrives at circle 6 last, slowly.")
    circ = [(13, 27, "5", True), (40, 19, "6", True), (66, 27, "7", False)]
    p.raw(f'<path d="M13,27 Q26,15 40,19 Q53,23 66,27" fill="none" stroke="{LEAF}" stroke-width="1.4" stroke-linecap="round"/>')
    for cx, cy, n, done in circ:
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="{"none" if done else "1.6 1.1"}"/>'
              + T(cx - 8, cy - 8.6, n, size=4.0, weight=800))
    pts = C.pattern("wheel_18", "outer")
    sc = 5.2 / 64
    d = "M" + " L".join(f"{40 + x * sc - 1.5:.2f},{19 - y * sc:.2f}" for x, y in pts)
    p.raw(f'<path d="{d}" fill="none" stroke="{CORAL}" stroke-width="0.5"/>' + T(45.0, 21.4, "4", size=4.0, weight=800, colour=PLUM))
    p.raw(T(42, 37.5, "Hum Room", size=4.0, weight=800))
    p.coil("trail", x=26, base=35, h=6)
    pg.save(F("mapmark.svg"))


# ---------------------------------------------------------------- page 12 tiles (simple original drawings, no brands)
def tile(name, body, title, W=80.0, H=24.0):
    save(name, W, H, f'<g stroke="{INK}" stroke-width="0.6" stroke-linejoin="round" stroke-linecap="round">{body}</g>', title)


def gearpath(cx, cy, r, n, fill):
    pts = []
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4)
        rr = r + (r * 0.14 + 0.3 if i % 4 in (1, 2) else 0)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.2:.2f}" fill="#ffffff"/>'


def tiles():
    tile("life-gears.svg", gearpath(30, 12, 9.0, 25, SUN) + gearpath(49.6, 12, 8.6, 24, SKY) +
         f'<circle cx="{30 + 9}" cy="12" r="1" fill="{CORAL}"/>',
         "Two machine gears side by side, one with 25 teeth and one with 24; a dot marks one tooth.")
    o = f'<circle cx="40" cy="12" r="11" fill="#ffffff" stroke-width="0.9"/>'
    o += "".join(f'<path d="M{40 + 9 * math.cos(math.radians(a)):.2f},{12 + 9 * math.sin(math.radians(a)):.2f} L{40 + 10.3 * math.cos(math.radians(a)):.2f},{12 + 10.3 * math.sin(math.radians(a)):.2f}"/>' for a in range(0, 360, 30))
    o += f'<path d="M40,12 L40,3.5" stroke-width="1.2"/><path d="M40,12 L40,5.5" stroke-width="1.8"/><circle cx="40" cy="12" r="0.9" fill="{INK}"/>'
    tile("life-clock.svg", o, "A clock at 12 o'clock: the two hands are together.")
    o = f'<circle cx="40" cy="12" r="11" fill="none" stroke-width="1.6"/><circle cx="40" cy="12" r="1.6" fill="{MIST}"/>'
    o += "".join(f'<path d="M40,12 L{40 + 10.4 * math.cos(math.radians(a)):.2f},{12 + 10.4 * math.sin(math.radians(a)):.2f}" stroke-width="0.35"/>' for a in range(0, 360, 20))
    tile("life-bike.svg", o, "A bicycle wheel: the spokes go round the middle in a repeating pattern.")
    pts = []
    for i in range(10):
        a = math.radians(-90 + 36 * i)
        r = 11 if i % 2 == 0 else 4.4
        pts.append(f"{40 + r * math.cos(a):.2f},{13 + r * math.sin(a):.2f}")
    tile("life-starfish.svg", f'<polygon points="{" ".join(pts)}" fill="#f0a070"/>', "A starfish with 5 arms round a middle.")


# ---------------------------------------------------------------- page 12 activity: finish the 12-point pattern
ANSWER_XY = (160.0, 6.0)


def activity():
    W, H = 182.0, 92.0
    pg = ColourPage("Finish the spinning pattern", w=W, h=H)
    p = pg.panel(0).alt("Finish the spinning pattern: at the Hum Room table, a pattern round a marked centre has half of its "
                        "points drawn; the other half is a dashed guide to draw over. Teo and Pia lean in; the ring and the "
                        "gear set lie on the table; Coil sits on the table edge. Answer: 12 points.")
    p.raw(f'<rect x="0" y="71" width="{W:.2f}" height="15" fill="#c99a62" stroke="{INK}" stroke-width="0.5"/>')   # the table (stage 4)
    p.char("teo", "point", "r", x=18, base=90, h=70)
    p.char("pia", "think", "l", x=158, base=90, h=66)
    p.raw(loose("ring", 150, 82, 22, squash=0.4) + loose("gear30", 34, 84, 12, squash=0.4) + loose("gear45", 50, 84, 15, squash=0.4))
    p.coil("idle", x=138, base=90, h=7, face="l")
    pts = C.pattern("gear30", "outer")
    cx, cy, sc = 91.0, 45.0, 80.0 / 124.0
    n = len(pts)
    half = n // 2
    def seg(a, b):
        return "M" + " L".join(f"{cx + x * sc:.2f},{cy - y * sc:.2f}" for x, y in pts[a:b])
    # the pattern's first half (every point it reaches) solid, the rest dashed: the child draws over the dashes
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="{63 * sc + 1.5:.2f}" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
          f'<path d="{seg(0, half + 1)}" fill="none" stroke="{INK}" stroke-width="0.7"/>'
          f'<path d="{seg(half, n)}" fill="none" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.6 1.4"/>'
          f'<circle cx="{cx}" cy="{cy}" r="1.2" fill="{INK}"/>')
    ax, ay = ANSWER_XY   # fx-MA-2-1 (judges D, R r1): the upside-down answer clear of the circle and the line art
    p.raw(f'<g transform="rotate(180 {ax} {ay - 1.3})"><text x="{ax}" y="{ay}" text-anchor="middle" font-family="{FONT}" font-size="3.9" fill="{INK}">Answer: 12 points</text></g>')
    pg.save(F("activity.svg"))


if __name__ == "__main__":
    cover()
    facts()
    whoswho(["mira", "teo", "pia", "ines", "rosa", "coil"], F("whoswho.svg"),
            roles={"ines": "runs the printer", "rosa": "neighbour", "coil": "snail"})
    bom()
    kit()
    mapmark()
    tiles()
    activity()
    print("ok")
