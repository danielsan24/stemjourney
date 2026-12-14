#!/usr/bin/env python3
"""BI-1 comic script (14-page booklet: tools/booklet_format.py BI-1; guide design/COMIC_HOWTO.md; bubble helpers from
content/CH-1/illustrations/make_comic.py, never its content).

20 panels: part 1 = panels 1-12 (pages 4-6), part 2 = panels 13-20 (pages 11-12). Also the cover, facts strip, who's
who, map-mark panel and worked example (stamp), the four everyday-life tiles and the page-14 find-and-count picture.
Characters are <use>s of design/style/assets.svg (facing variants, never mirrored). The drop stick and the stage on the
phone are CAD renders (make_comic_figs.py). No English words are drawn in the art: every word is in a bubble, caption or
fx (L10N); the jars carry the digits 1 and 2 only, the drop stick carries dots, guess cards carry drawings and "=".

Held on every panel (script.md): the phone lies flat, screen up, on kitchen paper on the Kitchen Lab table; one drop at
a time, only on the camera dot; nobody tastes; Signora Ines stands at the table, within reach, in every scene with water
or the phone; only Signora Rosa holds her glass jars. Before page 11 no screen shows a magnified picture: dark, turned
away, or the blurry designed failure.

Run: .venv/bin/python content/BI-1/illustrations/make_comic.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from comic import ComicPage, ColourPage, check_names, INK, MIST, SUN, CORAL, SKY, LEAF, PLUM, FONT, nest_svg  # noqa: E402

F = lambda n: os.path.join(HERE, n)
WALL, TILE = "#eef0e4", "#d9dcc6"
TABLE, TABLE_D = "#c99a63", "#9c7244"
PAPERC = "#f7f4ec"
WATERC = "#cfe6f7"
TXT = 4.6


def T(x, y, s, size=TXT, anchor="middle", weight=800, colour=INK):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{weight}" fill="{colour}">{s}</text>')


def kitchen(p, table=100.0, window=True, wx=None):
    """the Kitchen Lab: wall with a tile band, a bright window with its inside sill (Coil's place)"""
    w = p.w
    p.tint(WALL)
    o = [f'<rect x="0" y="{table - 20:.2f}" width="{w:.2f}" height="20" fill="{TILE}"/>']
    for i in range(int(w / 6) + 1):
        o.append(f'<path d="M{i * 6:.2f},{table - 20:.2f} v20" stroke="#c3c7ad" stroke-width="0.3"/>')
    x0 = None
    if window:
        x0 = (w - 34) if wx is None else wx
        o.append(f'<rect x="{x0:.2f}" y="8" width="28" height="30" fill="#e3f2fb" stroke="{INK}" stroke-width="0.6"/>'
                 f'<path d="M{x0 + 14:.2f},8 v30 M{x0:.2f},23 h28" stroke="{INK}" stroke-width="0.5"/>'
                 f'<rect x="{x0 - 2:.2f}" y="38" width="32" height="2.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    p.raw("".join(o))
    return (x0 + 6) if window else None


def table_top(p, y):
    p.raw(f'<rect x="0" y="{y:.2f}" width="{p.w:.2f}" height="{p.h - y + 2:.2f}" fill="{TABLE}" stroke="{INK}" stroke-width="0.6"/>'
          f'<path d="M0,{y + 4:.2f} H{p.w:.2f}" stroke="{TABLE_D}" stroke-width="0.8"/>')


def jar(x, base, n, s=1.0, open_=False):
    """a glass kitchen jar of white grains, a digit sticker (no words)"""
    o = (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})">'
         f'<rect x="-6" y="-16" width="12" height="16" rx="2" fill="#eef6fb" stroke="{INK}" stroke-width="0.5"/>'
         f'<rect x="-5.4" y="-9" width="10.8" height="8.6" rx="1.4" fill="#ffffff"/>')
    o += "".join(f'<circle cx="{-4 + (i % 5) * 2:.2f}" cy="{-7.5 + (i // 5) * 2.2:.2f}" r="0.35" fill="#c9ced5"/>' for i in range(15))
    if not open_:
        o += f'<rect x="-6.6" y="-19" width="13.2" height="3.4" rx="0.8" fill="#b9c2cc" stroke="{INK}" stroke-width="0.5"/>'
    o += f'<rect x="-3.4" y="-15.2" width="6.8" height="5.6" rx="0.8" fill="#fff3c4" stroke="{INK}" stroke-width="0.3"/></g>'
    return o + T(x, base - 10.7 * s, str(n), size=TXT)


def phone_flat(x, y, w, screen="#2b3138"):
    """the phone lying flat, screen up, on a sheet of kitchen paper, seen at a slant; returns svg and the camera dot"""
    h = w * 0.42
    o = (f'<path d="M{x - w * 0.62:.2f},{y + h * 0.62:.2f} L{x + w * 0.62:.2f},{y + h * 0.62:.2f} L{x + w * 0.5:.2f},{y - h * 0.62:.2f} '
         f'L{x - w * 0.5:.2f},{y - h * 0.62:.2f} Z" fill="{PAPERC}" stroke="#bdb5a0" stroke-width="0.4"/>')
    o += (f'<path d="M{x - w / 2:.2f},{y + h / 2:.2f} L{x + w / 2:.2f},{y + h / 2:.2f} L{x + w * 0.4:.2f},{y - h / 2:.2f} '
          f'L{x - w * 0.4:.2f},{y - h / 2:.2f} Z" fill="#3a4048" stroke="{INK}" stroke-width="0.5"/>')
    o += (f'<path d="M{x - w * 0.43:.2f},{y + h * 0.4:.2f} L{x + w * 0.3:.2f},{y + h * 0.4:.2f} L{x + w * 0.25:.2f},{y - h * 0.4:.2f} '
          f'L{x - w * 0.35:.2f},{y - h * 0.4:.2f} Z" fill="{screen}"/>')
    cam = (x + w * 0.37, y)
    o += f'<circle cx="{cam[0]:.2f}" cy="{cam[1]:.2f}" r="{max(0.6, w * 0.022):.2f}" fill="#111418" stroke="#8a939e" stroke-width="0.25"/>'
    return o, cam


def drop(x, y, r):
    return (f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{r:.2f}" ry="{r * 0.7:.2f}" fill="{WATERC}" stroke="{INK}" stroke-width="0.35"/>'
            f'<circle cx="{x - r * 0.3:.2f}" cy="{y - r * 0.25:.2f}" r="{r * 0.2:.2f}" fill="#ffffff"/>')


def pot(x, base, s=1.0):
    return (f'<g transform="translate({x:.2f},{base:.2f}) scale({s})"><path d="M-3.6,-7 L3.6,-7 L2.8,0 L-2.8,0 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M-3.3,-4.4 L3.3,-4.4 L2.8,0 L-2.8,0 Z" fill="{WATERC}"/><path d="M-3.6,-7 L3.6,-7 L2.8,0 L-2.8,0 Z" fill="none" stroke="{INK}" stroke-width="0.45"/></g>')


def looker(x, y, s=1.0):
    return (f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><circle r="3" fill="#e8f4fb" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M2.1,2.1 L5.5,5.5" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/></g>')


def gcard(x, y, w, kind, rot=0):
    """a guess card held up, drawings only: 'end1' a wide drop and one dot, 'end2' a small drop and two dots, 'same' two
    drops with '=' between"""
    h = w * 0.7
    o = (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot})"><rect x="0" y="0" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.08:.2f}" '
         f'fill="#fff8e1" stroke="{INK}" stroke-width="0.45"/><path d="M{w * 0.1:.2f},{h * 0.72:.2f} H{w * 0.9:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    if kind == "end1":
        o += f'<path d="M{w * 0.25:.2f},{h * 0.72:.2f} Q{w * 0.5:.2f},{h * 0.36:.2f} {w * 0.75:.2f},{h * 0.72:.2f} Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.35"/>'
        o += f'<circle cx="{w * 0.8:.2f}" cy="{h * 0.2:.2f}" r="{w * 0.06:.2f}" fill="{INK}"/>'
    elif kind == "end2":
        o += f'<path d="M{w * 0.42:.2f},{h * 0.72:.2f} Q{w * 0.5:.2f},{h * 0.42:.2f} {w * 0.58:.2f},{h * 0.72:.2f} Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.35"/>'
        o += f'<circle cx="{w * 0.72:.2f}" cy="{h * 0.2:.2f}" r="{w * 0.06:.2f}" fill="{INK}"/><circle cx="{w * 0.86:.2f}" cy="{h * 0.2:.2f}" r="{w * 0.06:.2f}" fill="{INK}"/>'
    else:
        o += f'<path d="M{w * 0.12:.2f},{h * 0.72:.2f} Q{w * 0.26:.2f},{h * 0.42:.2f} {w * 0.4:.2f},{h * 0.72:.2f} Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.35"/>'
        o += f'<path d="M{w * 0.66:.2f},{h * 0.72:.2f} Q{w * 0.74:.2f},{h * 0.46:.2f} {w * 0.82:.2f},{h * 0.72:.2f} Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.35"/>'
        o += f'<path d="M{w * 0.46:.2f},{h * 0.5:.2f} h{w * 0.12:.2f} M{w * 0.46:.2f},{h * 0.6:.2f} h{w * 0.12:.2f}" stroke="{INK}" stroke-width="0.6"/>'
    return o + "</g>"


def img_at(p, name, cx, bottom, w):
    _, ww, hh = nest_svg(F(name), 0, 0, w=w)
    p.img(F(name), cx - ww / 2, bottom - hh, w=ww)
    return (cx - ww / 2, bottom - hh, ww, hh)


def stick_at(p, cx, cy, w):
    _, ww, hh = nest_svg(F("cad-stick.svg"), 0, 0, w=w)
    p.img(F("cad-stick.svg"), cx - ww / 2, cy - hh / 2, w=ww)


def hand_at(x, base, h, pose):
    return {"build": (x, base - 0.33 * h), "point-r": (x + 0.42 * h, base - 0.37 * h),
            "point-l": (x - 0.42 * h, base - 0.37 * h), "talk-r": (x + 0.2 * h, base - 0.5 * h),
            "talk-l": (x - 0.2 * h, base - 0.5 * h), "write": (x, base - 0.36 * h)}[pose]


# ---------------------------------------------------------------- bubble tails (CH-1's say / tail_lint, unchanged)
def _seg_hits(x0, y0, x1, y1, cx, cy, r):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1.0
    t = max(0.0, min(1.0, ((cx - x0) * dx + (cy - y0) * dy) / L2))
    return math.hypot(x0 + t * dx - cx, y0 + t * dy - cy) < r


def _tip(c, x, y, gap=0.8):
    mx, my = c["mouth"]
    circles = c["faces"]
    best = None
    for fx, fy, fr in circles:
        R = fr + gap
        for i in range(0, 360, 6):
            ph = math.radians(i)
            tx, ty = fx + R * math.cos(ph), fy + R * math.sin(ph)
            if any(math.hypot(tx - gx, ty - gy) < gr + gap * 0.5 for gx, gy, gr in circles):
                continue
            if any(_seg_hits(x, y, tx, ty, gx, gy, gr) for gx, gy, gr in circles):
                continue
            d = math.hypot(tx - mx, ty - my)
            if best is None or d < best[0]:
                best = (d, tx, ty)
    if best is None:
        return None, 99.0
    r = best[0] / circles[0][2] if best[2] >= my - 0.3 * circles[0][2] else 9.0
    return (best[1], best[2]), r


def _seg_rect(x0, y0, x1, y1, r, pad=0.6):
    for i in range(21):
        t = i / 20
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        if r[0] - pad < x < r[2] + pad and r[1] - pad < y < r[3] + pad:
            return True
    return False


def say(p, who, text, x=None, y=None, w=None, gap=0.8, avoid=(), widths=(22, 26, 30, 34, 38, 42), below=None, low=4.0):
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    mx, my = c["mouth"]
    taken = [(b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["cx"] + b["w"] / 2, b["cy"] + b["h"] / 2) for b in p.bubbles]
    taken += [(q["x"], q["y"], q["x"] + q["w"], q["y"] + q["h"]) for q in p.captions]
    prev_cy = max([b["cy"] for b in p.bubbles], default=-1e9) if below is None else below
    faces = [f for ch in p.chars for f in ch["faces"]]
    if x is not None:
        tip, r = _tip(c, x, y, gap)
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, x, y, w=w, tail_to=tip) if tip else p.say(who, text, x, y, w=w)
    cands = []
    for ww in ((w,) if w else widths):
        lines = wrap(text, ww - 5, BUBBLE_MM)
        if len(lines) > 4:
            continue
        hh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
        for cx in [ww / 2 + 1.2 + 2.0 * i for i in range(int((p.w - ww - 2.4) / 2.0) + 1)]:
            for cy in [hh / 2 + 1.2 + 2.0 * j for j in range(int((p.h - hh - 2.4) / 2.0) + 1)]:
                if cy > my + low:
                    continue
                if p.bubbles and cy < prev_cy + 2.0 and cx - ww / 2 < p.bubbles[-1]["cx"] + p.bubbles[-1]["w"] / 2 + 1.0:
                    continue
                R = (cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2)
                if any(R[0] < t[2] + 1 and t[0] < R[2] + 1 and R[1] < t[3] + 1 and t[1] < R[3] + 1 for t in taken):
                    continue
                if any(R[0] < t[2] and t[0] < R[2] and R[1] < t[3] and t[1] < R[3] for t in avoid):
                    continue
                bad = False
                for fx, fy, fr in faces:
                    nx, ny = min(max(fx, R[0]), R[2]), min(max(fy, R[1]), R[3])
                    if math.hypot(nx - fx, ny - fy) < fr * 1.02:
                        bad = True
                        break
                if bad:
                    continue
                d = math.hypot(cx - mx, cy - my) - 0.5 * min(ww, hh)
                over = 14.0 if abs(cx - mx) < ww / 2 + 2 else 0.0
                cands.append((d + 0.08 * ww + over, cx, cy, ww))
    cands.sort()
    why = {"tail": 0, "cross": 0}
    for sc, cx, cy, ww in cands[:4000]:
        tip, r = _tip(c, cx, cy, gap)
        if tip is None or r > TAIL_MAX - 0.05:
            why["tail"] += 1
            continue
        if any(_seg_rect(cx, cy, tip[0], tip[1], t) for t in taken):
            why["cross"] += 1
            continue
        TAILS.append((PAGE[0], who, text, r))
        return p.say(who, text, cx, cy, w=ww, tail_to=tip)
    if low < 16.0:
        return say(p, who, text, avoid=avoid, widths=widths, below=below, low=low + 6.0)
    print(f"  NO PLACE for {who}: {text!r} cands={len(cands)} {why} mouth=({mx:.1f},{my:.1f})")
    TAILS.append((PAGE[0], who, text, 99.0))
    return p.say(who, text, p.w / 2, 10, w=30)


def beside(p, who, text, side, w, dy=0.0, dx=0.0):
    """(x, y) of a bubble BESIDE the speaker's face (side 'l' or 'r'), its lower part level with the mouth (CH-1's sa());
    used as say(p, who, text, *beside(...), w=w) so that tools/reading_check.py counts the bubble"""
    from comic import wrap, BUBBLE_MM
    c = [c for c in p.chars if c["who"] == who][-1]
    fx, fy, fr = c["faces"][0]
    Rr = max(r for _, _, r in c["faces"])
    lines = wrap(text, w - 5, BUBBLE_MM)
    bh = len(lines) * BUBBLE_MM * 1.22 + BUBBLE_MM * 1.0
    mx, my = c["mouth"]
    x = fx + (1 if side == "r" else -1) * (Rr + w / 2 + 2.0) + dx
    y = my - bh / 2 + 2.0 + dy
    x = min(max(x, w / 2 + 1.2), p.w - w / 2 - 1.2)
    y = min(max(y, bh / 2 + 1.2), p.h - bh / 2 - 1.2)
    return x, y


TAILS, PAGE, TAIL_MAX = [], ["?"], 0.9
STORY = []


def tail_lint():
    bad = [t for t in TAILS if t[3] > TAIL_MAX]
    for pg_, who, text, r in TAILS:
        print(f"  tail {pg_:<8} {who:<5} {r:4.2f} {'TOO FAR ' if r > TAIL_MAX else ''}{text}")
    if bad and not os.environ.get("COMIC_LAX"):
        sys.exit(f"{len(bad)} bubble tails do not reach the mouth (> {TAIL_MAX} face radii); move those bubbles beside the face")


TY = 100.0


def scene(p, chars, table=TY, coil=None, window=True):
    sill = kitchen(p, table=table, window=window)
    for who, pose, face, x, h in chars:
        p.char(who, pose, face, x=x, base=table + h * 0.2, h=h)
    if coil and sill is not None:
        p.coil(coil, x=sill + 4, base=38.0, h=8, face="l")
    table_top(p, table)


INES = "Signora Ines stands at the table, within reach."

# ================================================================ PART 1 (pages 4-6)
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1, page=4)
PAGE[0] = "p1"
p = pg.panel(0).alt("The Kitchen Lab on a bright morning. Signora Rosa comes in holding two glass jars of white grains, one in "
                    "each hand; each jar has only a digit sticker, 1 and 2. Mira and Teo look up from the table. " + INES +
                    " Both jars look the same.")
scene(p, [("rosa", "stand", "r", 18, 82), ("mira", "stand", "l", 56, 54), ("ines", "stand", "l", 78, 66)])
hx, hy = hand_at(18, TY + 82 * 0.2, 82, "build")
p.raw(jar(hx - 9, hy + 10, 1, 0.9) + jar(hx + 9, hy + 10, 2, 0.9))
p.caption("Signora Rosa brings two jars to Signora Ines in the Kitchen Lab.", w=54, x=2, y=2.5)
say(p, "rosa", "The labels came off! Salt or sugar?", avoid=[(hx - 16, hy - 12, hx + 16, hy + 12)])

p = pg.panel(1).alt("Signora Rosa has set the two jars down on the table; the lid of jar 1 is open. Mira reaches a finger "
                    "towards it; Signora Ines gently raises her hand. Teo watches.")
scene(p, [("mira", "point", "r", 16, 56), ("teo", "stand", "r", 36, 58), ("ines", "talk", "l", 76, 68)])
p.raw(jar(50, TY + 5, 1, 1.0, open_=True) + jar(62, TY + 5, 2, 1.0))
say(p, "ines", "Nobody tastes things in the Kitchen Lab.")
say(p, "teo", "Then we look very closely!", avoid=[(42, TY - 16, 70, TY + 8)])

p = pg.panel(2).alt("Signora Ines has tipped a pinch from each jar onto a black saucer: two small white heaps, drawn the same. "
                    "Teo bends over them with his Looker; Signora Rosa peers through her reading glasses.")
scene(p, [("teo", "look", "r", 18, 56), ("rosa", "talk", "l", 72, 78)])
p.raw(f'<ellipse cx="46" cy="{TY + 8:.2f}" rx="14" ry="3.6" fill="#2b3138" stroke="{INK}" stroke-width="0.5"/>'
      + "".join(f'<circle cx="{x:.2f}" cy="{TY + 7.4 + (i % 2) * 0.6:.2f}" r="0.6" fill="#ffffff"/>' for i, x in enumerate((39, 40.4, 41.6, 50, 51.4, 52.6)))
      + looker(36, TY - 6, 1.0))
say(p, "teo", "Just white dots.", widths=(22, 26))
say(p, "rosa", "With my glasses too. Just white dots!", *beside(p, "rosa", "With my glasses too. Just white dots!", "l", 30), w=30)

p = pg.panel(3).alt("Mira holds up a phone, its front facing the reader, and points to the tiny camera dot at the top. The "
                    "screen is dark. Teo leans in. Signora Ines at the table.")
scene(p, [("mira", "build", "r", 22, 62), ("teo", "look", "l", 60, 56), ("ines", "stand", "l", 80, 64)])
hx, hy = hand_at(22, TY + 62 * 0.2, 62, "build")
hx += 10
p.raw(f'<rect x="{hx - 4:.2f}" y="{hy - 16:.2f}" width="10" height="17" rx="2" fill="#3a4048" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="{hx - 3:.2f}" y="{hy - 13.5:.2f}" width="8" height="13" rx="1" fill="#2b3138"/>'
      f'<circle cx="{hx + 1:.2f}" cy="{hy - 14.8:.2f}" r="0.7" fill="#111418" stroke="#8a939e" stroke-width="0.25"/>'
      f'<circle cx="{hx + 1:.2f}" cy="{hy - 14.8:.2f}" r="2.2" fill="none" stroke="{CORAL}" stroke-width="0.5"/>')
AV = [(hx - 6, hy - 18, hx + 8, hy + 2)]
say(p, "mira", "This camera dot is a little eye.", avoid=AV)
say(p, "teo", "Can we make it see closer?", avoid=AV)
pg.save(F("comic-1.svg"))
STORY.append(pg)

# page 5 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 5 to 8)", h=262, first=5, page=5)
PAGE[0] = "p5"
p = pg.panel(0).alt("Signora Ines at the table holds up a hand-drawn card: on one side a little cube, on the other a broken, "
                    "uneven chunk; drawings only, no words. Pia and Mira listen. Signora Rosa's jars stand on the table.")
scene(p, [("ines", "talk", "r", 20, 70), ("pia", "stand", "l", 66, 50), ("mira", "stand", "l", 82, 52)])
hx, hy = hand_at(20, TY + 70 * 0.2, 70, "talk-r")
cx0, cy0 = hx + 2, hy - 14
p.raw(f'<rect x="{cx0:.2f}" y="{cy0:.2f}" width="22" height="13" rx="1.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>'
      f'<rect x="{cx0 + 3:.2f}" y="{cy0 + 4:.2f}" width="5" height="5" fill="#eef4f8" stroke="{INK}" stroke-width="0.45"/>'
      f'<path d="M{cx0 + 3:.2f},{cy0 + 4:.2f} l1.6,-1.6 h5 l-1.6,1.6 M{cx0 + 8:.2f},{cy0 + 4:.2f} l1.6,-1.6 v5 l-1.6,1.6" fill="none" stroke="{INK}" stroke-width="0.45"/>'
      f'<path d="M{cx0 + 13:.2f},{cy0 + 9:.2f} l2,-5 l3,1 l2,3 l-2,3 Z" fill="#eef4f8" stroke="{INK}" stroke-width="0.45"/>'
      + jar(50, TY + 12, 1, 0.8) + jar(62, TY + 12, 2, 0.8))
AV = [(cx0 - 1, cy0 - 3, cx0 + 23, cy0 + 14)]
say(p, "ines", "Salt grains are little boxes.", avoid=AV)
say(p, "ines", "Sugar grains are not.", avoid=AV)

p = pg.panel(1).alt("Close-up of jar 1's clear plastic lid seen from above. One round drop of water sits on it right over the "
                    "digit sticker 1, and under the drop the digit looks much larger. Teo's finger points at it. Only one drop.")
p.tint("#e9e2d3")
p.raw(f'<circle cx="{p.w / 2:.2f}" cy="72" r="40" fill="#b9c2cc" stroke="{INK}" stroke-width="0.7"/>'
      f'<circle cx="{p.w / 2:.2f}" cy="72" r="34" fill="#e8eef3" stroke="{INK}" stroke-width="0.4"/>'
      f'<rect x="{p.w / 2 - 14:.2f}" y="58" width="28" height="28" rx="2" fill="#fff3c4" stroke="{INK}" stroke-width="0.4"/>'
      f'<circle cx="{p.w / 2 + 6:.2f}" cy="72" r="13" fill="{WATERC}" fill-opacity="0.55" stroke="{INK}" stroke-width="0.5"/>'
      + T(p.w / 2 - 8, 77, "1", size=7.0) + T(p.w / 2 + 6, 80, "1", size=19.0)
      + f'<circle cx="{p.w / 2 + 1:.2f}" cy="65" r="2.2" fill="#ffffff"/>')
p.char("teo", "point", "r", x=14, base=p.h + 18, h=60)
p.caption("The drop sits on jar 1's plastic lid.", w=50, x=2, y=2.5)
say(p, "teo", "The drop makes the number huge!")

p = pg.panel(2).alt("Teo holds the Looker up to the window light; Pia recalls the pinhole camera. Signora Ines at the table.")
scene(p, [("teo", "build", "r", 22, 60), ("pia", "stand", "l", 58, 52), ("ines", "stand", "l", 80, 64)])
hx, hy = hand_at(22, TY + 60 * 0.2, 60, "build")
p.raw(looker(hx + 6, hy - 6, 1.3))
say(p, "pia", "Pinhole camera: light goes in straight lines.")
say(p, "teo", "Grating glasses: light changed direction!")

p = pg.panel(3).alt("Pia holds up the printed drop stick (CAD render), one end towards each friend: end 1 with one dot and a "
                    "wide round tip, end 2 with two dots and a thin tip. The yoghurt pot of water stands on the table, and Coil "
                    "the snail sits beside it. Mira and Teo look. Signora Ines stands at the table, within reach.")
scene(p, [("mira", "stand", "r", 12, 52), ("pia", "build", "r", 40, 58), ("ines", "stand", "l", 80, 66)])
hx, hy = hand_at(40, TY + 58 * 0.2, 58, "build")
stick_at(p, hx + 6, hy - 2, 40)
p.raw(pot(62, TY + 12, 1.4))
p.coil("idle", x=52, base=TY + 13, h=8, face="l")
p.caption("Mira, Teo, Pia and Coil the snail get ready.", w=46, x=2, y=2.5)
AV = [(hx - 15, hy - 5, hx + 27, hy + 2)]
say(p, "pia", "End 1, one dot. End 2, two dots.", avoid=AV)
say(p, "pia", "Each end lifts one drop.", avoid=AV)
pg.save(F("comic-2.svg"))
STORY.append(pg)

# page 6 -----------------------------------------------------------------------------------------------
pg = ComicPage("Comic, part 1 (panels 9 to 12)", h=168, first=9, page=6)
PAGE[0] = "p9"
H6 = pg.panels[0].h
T6 = H6 - 18
p = pg.panel(0).alt("Teo grabs the drop stick and leans towards the water pot, eager. Mira points: stop, guesses first. Signora Ines "
                    "stands at the table, within reach. No drop on the phone yet; the phone lies dark on kitchen paper.")
scene(p, [("teo", "build", "r", 18, 54), ("mira", "point", "l", 56, 52), ("ines", "stand", "l", 80, 58)], table=T6, window=False)
hx, hy = hand_at(18, T6 + 54 * 0.2, 54, "build")
stick_at(p, hx + 8, hy - 1, 30)
p.raw(pot(36, T6 + 10, 1.3) + phone_flat(56, T6 + 11, 20)[0])
AV = [(hx - 8, hy - 4, hx + 24, hy + 2)]
say(p, "teo", "Let's just try it!", avoid=AV)
say(p, "mira", "Wait! Guesses first!", avoid=AV)

p = pg.panel(1).alt("The children's fists together over the table: Teo's and Mira's. Signora Ines stands beside them, hands "
                    "in her apron pockets, asking. The phone lies dark on kitchen paper.")
scene(p, [("teo", "talk", "r", 16, 54), ("mira", "stand", "r", 36, 50), ("ines", "ask", "l", 76, 60)], table=T6, window=False)
p.raw(phone_flat(46, T6 + 11, 20)[0])
say(p, "ines", "Which end makes the grains look bigger?")
say(p, "teo", "My guess: end 1. Big drop, big picture!")

p = pg.panel(2).alt("Mira taps her Logbook, where she has drawn two equal drops with an equals sign. Pia holds the drop stick "
                    "up beside Teo's magnifier, the Looker. Signora Ines listens at the table. No screen picture.")
scene(p, [("mira", "write", "r", 14, 52), ("pia", "build", "l", 50, 52), ("ines", "stand", "l", 86, 44)], table=T6, window=False)
mx_, my_ = hand_at(14, T6 + 52 * 0.2, 52, "write")
p.raw(f'<rect x="{mx_ - 6:.2f}" y="{my_ - 4:.2f}" width="12" height="9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<ellipse cx="{mx_ - 3:.2f}" cy="{my_ + 1:.2f}" rx="1.8" ry="1.2" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>'
      f'<ellipse cx="{mx_ + 3:.2f}" cy="{my_ + 1:.2f}" rx="1.8" ry="1.2" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M{mx_ - 0.8:.2f},{my_ + 0.4:.2f} h1.6 M{mx_ - 0.8:.2f},{my_ + 1.6:.2f} h1.6" stroke="{INK}" stroke-width="0.35"/>')
hx, hy = hand_at(50, T6 + 52 * 0.2, 52, "build")
stick_at(p, hx, hy - 1, 24)
p.raw(looker(hx + 14, hy - 4, 1.0))
AV = [(mx_ - 7, my_ - 5, mx_ + 7, my_ + 6), (hx - 13, hy - 8, hx + 20, hy + 2)]
say(p, "mira", "My guess: the same. Same water, both.", 33.0, 17.0, w=30)
say(p, "pia", "My guess: end 2. Like Teo's magnifier!", 70.0, 21.0, w=36)

p = pg.panel(3).alt("The three children each hold up a different guess card: Teo the card with a wide drop and one dot, Mira "
                    "the card with two drops and an equals sign, Pia the card with a small drop and two dots. The phone lies dark "
                    "on the kitchen paper. Signora Ines beside them.")
scene(p, [("teo", "build", "r", 12, 50), ("mira", "build", "r", 34, 48), ("pia", "build", "l", 56, 46), ("ines", "stand", "l", 80, 56)],
      table=T6, window=False)
AV = []
for who, x, hgt, kind in (("teo", 12, 50, "end1"), ("mira", 34, 48, "same"), ("pia", 56, 46, "end2")):
    cx, cy = hand_at(x, T6 + hgt * 0.2, hgt, "build")
    p.raw(gcard(cx - 6, cy - 10, 12, kind))
    AV.append((cx - 7, cy - 11, cx + 7, cy - 1))
p.caption("Your turn! Guess first, then turn the page.", w=58, x=2, y=2.5)
say(p, "pia", "Guess, then look!", avoid=AV)
pg.save(F("comic-3.svg"))
STORY.append(pg)

# ================================================================ PART 2 (pages 11-12)
pg = ComicPage("Comic, part 2 (panels 13 to 16)", h=262, first=13, page=11)
PAGE[0] = "p13"
p = pg.panel(0).alt("The Kitchen Lab table: the phone flat on kitchen paper with one drop from end 1 on the camera dot, the "
                    "stage on top with frame 1 in it, the focus slider pushed all the way in. The screen is a grey blur. Teo stares "
                    "at it. Signora Ines at the table, within reach; Signora Rosa behind.")
scene(p, [("teo", "surprised", "r", 18, 58), ("rosa", "stand", "l", 60, 66), ("ines", "stand", "l", 80, 66)])
img_at(p, "cad-scope-blur.svg", 46, p.h - 4, 40)
p.fx("Huh?", 30, 40, size=7.0, rot=-6)
say(p, "teo", "It's broken! It's all blurry!", avoid=[(26, 80, 66, 129)])

p = pg.panel(1).alt("Mira puts a calm hand on the table beside Teo. Teo has pulled the focus slider out a long way. On the screen "
                    "the salt grains have just turned sharp, but they are still small. Signora Ines at the table.")
scene(p, [("mira", "talk", "r", 12, 54), ("teo", "build", "l", 60, 54), ("ines", "stand", "l", 82, 62)])
img_at(p, "cad-scope-small.svg", 40, p.h - 4, 40)
say(p, "mira", "Slowly. A little at a time.", *beside(p, "mira", "Slowly. A little at a time.", "r", 28, dy=-20), w=28)
say(p, "teo", "Sharp! But the grains are still small.")

p = pg.panel(2).alt("Signora Ines has wiped the first drop away. Pia touched one drop from end 2 onto the camera dot; the stage is "
                    "back on, the slider pulled further out. On the screen a few clear little boxes, several times bigger than "
                    "before; the screen is far from full. Signora Ines at the table, within reach.")
scene(p, [("pia", "cheer", "r", 14, 54), ("ines", "stand", "l", 80, 66)])
img_at(p, "cad-scope-big.svg", 46, p.h - 4, 42)
p.caption("With end 2, the grains look much bigger.", w=44, x=2, y=2.5)
say(p, "pia", "Whoa! Look how big they are!", avoid=[(24, 80, 68, 129)])

p = pg.panel(3).alt("Pia, who has just seen it, holds the drop stick up, its thin end 2 beside its wide end 1. Mira reads the "
                    "stripe gaps from her Logbook. The parts are put away; no water on the table.")
scene(p, [("pia", "build", "r", 14, 74), ("mira", "write", "l", 80, 46)])
hx, hy = hand_at(14, TY + 74 * 0.2, 74, "build")
stick_at(p, hx + 10, hy - 1, 28)
mx_, my_ = hand_at(80, TY + 46 * 0.2, 46, "write")
p.raw(f'<rect x="{mx_ - 6:.2f}" y="{my_ - 4:.2f}" width="12" height="9" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      + "".join(f'<path d="M{mx_ - 4:.2f},{my_ - 2 + i * 2.2:.2f} h8" stroke="{MIST}" stroke-width="0.4"/>' for i in range(3)))
say(p, "pia", "The small drop is rounder.", *beside(p, "pia", "The small drop is rounder.", "r", 30, dy=-18), w=30)
say(p, "pia", "Rounder bends the light more!", *beside(p, "pia", "Rounder bends the light more!", "r", 30, dy=2, dx=4), w=30)
say(p, "mira", "End 2's stripe gap is much bigger.", *beside(p, "mira", "End 2's stripe gap is much bigger.", "l", 32, dy=24, dx=3), w=32)
pg.save(F("comic-4.svg"))
STORY.append(pg)

pg = ComicPage("Comic, part 2 (panels 17 to 20)", h=262, first=17, page=12)
PAGE[0] = "p17"
p = pg.panel(0).alt("Mira's Logbook shows her guess, two drops with an equals sign. Her rubber hovers over it; she stops. Signora "
                    "Ines stands beside her, asking.")
scene(p, [("mira", "write", "r", 22, 58), ("ines", "ask", "l", 74, 66)])
mx_, my_ = hand_at(22, TY + 58 * 0.2, 58, "write")
p.raw(f'<rect x="{mx_ - 8:.2f}" y="{my_ - 5:.2f}" width="16" height="11" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<ellipse cx="{mx_ - 4:.2f}" cy="{my_ + 1:.2f}" rx="2" ry="1.3" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>'
      f'<ellipse cx="{mx_ + 4:.2f}" cy="{my_ + 1:.2f}" rx="2" ry="1.3" fill="{WATERC}" stroke="{INK}" stroke-width="0.3"/>'
      f'<path d="M{mx_ - 1:.2f},{my_ + 0.4:.2f} h2 M{mx_ - 1:.2f},{my_ + 1.6:.2f} h2" stroke="{INK}" stroke-width="0.35"/>'
      f'<rect x="{mx_ + 4:.2f}" y="{my_ - 11:.2f}" width="6" height="3.4" rx="0.8" fill="#f2a6a6" stroke="{INK}" stroke-width="0.35"/>')
AV = [(mx_ - 9, my_ - 12, mx_ + 11, my_ + 7)]
say(p, "ines", "What did that guess teach you?", avoid=AV)
say(p, "mira", "A smaller drop is not the same.", avoid=AV)

p = pg.panel(1).alt("Mira draws an arrow from her guess to her Best Wrong Guesses page and keeps both. Teo and Pia beside her.")
scene(p, [("mira", "write", "r", 16, 56), ("teo", "talk", "l", 56, 54), ("pia", "stand", "l", 78, 50)], window=False)
mx_, my_ = hand_at(16, TY + 56 * 0.2, 56, "write")
p.raw(f'<rect x="{mx_ - 8:.2f}" y="{my_ - 5:.2f}" width="22" height="11" fill="#ffffff" stroke="{INK}" stroke-width="0.4"/>'
      f'<path d="M{mx_ + 3:.2f},{my_ - 5:.2f} v11" stroke="{INK}" stroke-width="0.35"/>'
      f'<path d="M{mx_ - 4:.2f},{my_ + 1:.2f} C{mx_:.2f},{my_ - 4:.2f} {mx_ + 6:.2f},{my_ - 4:.2f} {mx_ + 9:.2f},{my_ + 1:.2f}" fill="none" stroke="{CORAL}" stroke-width="0.6"/>'
      f'<path d="M{mx_ + 9:.2f},{my_ + 1:.2f} l-2,-0.4 l1,-1.6 Z" fill="{CORAL}"/>')
AV = [(mx_ - 9, my_ - 6, mx_ + 15, my_ + 7)]
say(p, "mira", "Wrong! I keep it: a Best Wrong Guess.", avoid=AV)
say(p, "teo", "Me too. Big drop, flatter top.", avoid=AV)

p = pg.panel(2).alt("The stage on the phone with the drop from end 2: the screen shows jar 1's grains as clear little boxes; beside "
                    "it, a sketch of jar 2's grains as broken chunks. Signora Rosa smiles and draws a little box shape on the new "
                    "label of jar 1, a drawing with no words. Signora Ines at the table.")
scene(p, [("rosa", "cheer", "r", 16, 76), ("ines", "stand", "l", 80, 66)])
img_at(p, "cad-scope-big.svg", 48, p.h - 4, 36)
p.raw(jar(30, TY + 14, 1, 1.0) + f'<rect x="25" y="{TY + 2:.2f}" width="10" height="5" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>'
      f'<rect x="28.4" y="{TY + 3:.2f}" width="3" height="3" fill="#eef4f8" stroke="{INK}" stroke-width="0.3"/>'
      + jar(72, TY + 14, 2, 1.0)
      + f'<path d="M69,{TY - 4:.2f} l2,-3 l3,1 l1,3 l-2,2 Z M74,{TY - 6:.2f} l2,-2 l2,1 l0,2 l-2,1 Z" fill="#eef4f8" stroke="{INK}" stroke-width="0.35"/>')
p.caption("With end 2, jar 1's grains are little boxes. Jar 1 is salt!", w=50, x=2, y=2.5)
say(p, "rosa", "And jar 2 is my sugar!", avoid=[(26, 86, 70, 129), (66, TY - 10, 80, TY)])

p = pg.panel(3).alt("Later, at the table. Mira's black felt-tip pen has touched a wet sheet of kitchen paper. The black spot "
                    "spreads, with a blue ring and a yellow ring at its edge. Coil stops beside it, antennae in an exclamation "
                    "mark. Signora Ines at the table.")
scene(p, [("mira", "surprised", "r", 18, 58), ("ines", "stand", "l", 80, 66)], coil=None)
p.raw(f'<path d="M30,{TY + 6:.2f} L70,{TY + 6:.2f} L74,{TY + 22:.2f} L26,{TY + 22:.2f} Z" fill="{PAPERC}" stroke="#bdb5a0" stroke-width="0.4"/>'
      f'<ellipse cx="50" cy="{TY + 14:.2f}" rx="10" ry="4.6" fill="#f2d64b"/><ellipse cx="50" cy="{TY + 14:.2f}" rx="7.6" ry="3.5" fill="#4a7fd0"/>'
      f'<ellipse cx="50" cy="{TY + 14:.2f}" rx="5" ry="2.3" fill="#1f2328"/>'
      f'<path d="M36,{TY + 2:.2f} L47,{TY + 12:.2f}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
p.coil("surprised", x=66, base=TY + 6, h=8, face="l")
p.caption("Mira's black pen touches wet kitchen paper.", w=46, x=2, y=2.5)
say(p, "mira", "Blue? Yellow? Is black really one colour?", avoid=[(26, TY, 74, TY + 24)])
pg.save(F("comic-5.svg"))
STORY.append(pg)


# ================================================================ cover
def cover():
    pg = ComicPage("Cover", h=130, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("The Kitchen Lab table by a bright window. A phone lies flat, screen up and dark, on kitchen paper; one "
                        "round drop of water sits on its camera dot. Teo holds his Looker over it; Mira and Pia lean in. Signora "
                        "Rosa's two jars, with the digits 1 and 2, stand behind. Coil sits on the window sill.")
    sill = kitchen(p, table=92.0)
    for who, pose, face, x, h in (("mira", "stand", "r", 22, 62), ("teo", "look", "r", 50, 64), ("pia", "cheer", "l", 158, 58)):
        p.char(who, pose, face, x=x, base=92 + h * 0.42, h=h)
    p.coil("question", x=sill + 4, base=38.0, h=9, face="l")
    table_top(p, 92.0)
    o, cam = phone_flat(96, 112, 60)
    p.raw(o + drop(cam[0], cam[1] - 0.5, 2.0))
    p.raw(jar(122, 104, 1, 1.2) + jar(136, 104, 2, 1.2))
    pg.save(F("cover.svg"))


# ================================================================ map mark + worked example
def drop_mark(cx, cy, s=1.0):
    """a small round drop on a line (the phone) with a big salt box above it"""
    return (f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})"><path d="M-6,4 H6" stroke="{INK}" stroke-width="0.6"/>'
            f'<path d="M-1.6,4 Q0,0.6 1.6,4 Z" fill="{WATERC}" stroke="{INK}" stroke-width="0.4"/>'
            f'<rect x="-3.4" y="-7" width="6" height="6" fill="#ffffff" stroke="{INK}" stroke-width="0.45"/>'
            f'<path d="M-3.4,-7 l1.4,-1.4 h6 l-1.4,1.4 M2.6,-7 l1.4,-1.4 v6 l-1.4,1.4" fill="none" stroke="{INK}" stroke-width="0.45"/></g>')


def mapmark():
    PAGE[0] = "mapmark"
    pg = ComicPage("Mark the map", h=46, w=60, rows=1, cols=1, first=0)
    p = pg.panel(0).bg("mapwall", pan=0.9, zoom=1.6).alt("The journey map on the wall: circle 25 is marked; Mira holds her pencil "
                                                        "at circle 26, where a small round drop is drawn on a line with a big salt "
                                                        "box above it; the dotted trail to circle 27 is half coloured. Coil, last "
                                                        "as always, on the trail.")
    p.raw(f'<path d="M18,30 Q26,16 38,18" fill="none" stroke="{CORAL}" stroke-width="1.4" stroke-dasharray="1 1.4"/>'
          f'<path d="M38,18 Q48,18 54,28" fill="none" stroke="{MIST}" stroke-width="0.9" stroke-dasharray="1.6 1.6"/>')
    for cx, cy, done in ((18, 30, True), (38, 18, False), (54, 30, False)):
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{"#fff1c2" if done else "#ffffff"}" stroke="{INK}" stroke-width="0.6" '
              f'stroke-dasharray="{"none" if done else "1.6 1.1"}"/>')
    p.raw(drop_mark(38, 19, 0.7))
    p.coil("trail", x=46, base=24, h=5)
    p.char("mira", "point", "r", x=10, base=52, h=36)
    pg.save(F("mapmark.svg"))


def stamp():
    w, h = 46.0, 30.0
    body = (f'<circle cx="15" cy="15" r="13" fill="#ffffff" stroke="{INK}" stroke-width="0.6" stroke-dasharray="1.6 1.1"/>'
            + drop_mark(15, 16, 1.2) + T(4, 5.0, "26", size=TXT)
            + f'<path d="M28,15 Q34,8 40,15" fill="none" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="1.2 1"/>'
            f'<circle cx="41.5" cy="17.5" r="3.4" fill="#ffffff" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1 0.8"/>'
            + T(41.5, 27.0, "27", size=TXT))
    t = ("Worked example for circle 26: a dashed circle with a small round drop on a line and a big salt box above it; the "
         "trail to circle 27 is coloured in.")
    open(F("stamp.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" '
                                    f'role="img" aria-label="{t}"><title>{t}</title>{body}</svg>')


# ================================================================ everyday-life tiles (page 14)
def tile(name, body, title):
    open(F(name), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 30" width="40mm" height="30mm" role="img" '
        f'aria-label="{title}"><title>{title}</title><g stroke="{INK}" stroke-width="0.5" stroke-linejoin="round" '
        f'stroke-linecap="round">{body}</g></svg>')


def tiles():
    tile("life-glasses.svg", f'<circle cx="13" cy="15" r="7" fill="#e8f4fb"/><circle cx="27" cy="15" r="7" fill="#e8f4fb"/>'
         f'<path d="M20,14 q0,-2 0,0 M6,14 L2,11 M34,14 L38,11" fill="none"/><path d="M18.5,13.5 q1.5,-1.5 3,0" fill="none"/>'
         f'<path d="M8,24 h24" stroke="{MIST}" stroke-width="0.8"/>', "A pair of reading glasses with round lenses.")
    tile("life-rain.svg", f'<rect x="6" y="3" width="28" height="24" fill="#e3f2fb"/><path d="M20,3 v24 M6,15 h28" fill="none"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#cfe6f7"/>' for x, y, r in ((11, 8, 1.6), (26, 10, 2.2), (14, 21, 2.0), (29, 22, 1.4))),
         "A window with round raindrops on the glass.")
    tile("life-cup.svg", f'<path d="M12,5 L28,5 L26,27 L14,27 Z" fill="#ffffff"/><path d="M12.6,11 L27.4,11 L26,27 L14,27 Z" fill="#cfe6f7"/>'
         f'<path d="M24,2 L21,11" stroke="#8a939e" stroke-width="1.2"/><path d="M21,11 L18,22" stroke="#8a939e" stroke-width="1.6"/>'
         f'<ellipse cx="17.6" cy="23" rx="2" ry="1.2" fill="#8a939e"/>', "A clear cup of water with a spoon in it; the spoon looks bent at the water.")
    tile("life-otoscope.svg", f'<path d="M8,20 L22,14" stroke-width="3.2"/><path d="M8,20 L22,14" stroke="#9aa3ad" stroke-width="2.2"/>'
         f'<path d="M22,12 L30,9 L31,12 L23,17 Z" fill="#ffffff"/><circle cx="23" cy="14.6" r="2.6" fill="#e8f4fb"/>'
         f'<path d="M30.5,10.5 L35,9" stroke-width="1.2"/>', "An otoscope: a doctor's handle with a small lens and a pointed tip.")


# ================================================================ facts strip (cover)
def facts():
    cells = [(["icon-band-6-8", "icon-band-9-12"], "ages 6–8 and 9–12", 3, 1),
             (["icon-difficulty-1"], "difficulty 1", 66, 1),
             (["icon-clock"], "35 min (6–8), 50 min (9–12)", 108, 1),
             (["icon-print-hours"], "print a day ahead, about 1.3 h, about 41 g (model estimates)", 3, 9),
             (["icon-warning"], "grown-up: page 2 first", 120, 9),
             (["arc-5"], "a phone with a front camera; builds on: light can change direction", 3, 17)]
    pg = ComicPage("Facts", h=25, rows=1, cols=1, first=0, frame=False)
    p = pg.panel(0).tint("#ffffff")
    for icons, t, x, y in cells:
        for j, sid in enumerate(icons):
            p.prop(sid, x + j * 7.5, y, 7)
        p.raw(T(x + 8.5 + 7.5 * (len(icons) - 1), y + 5.0, t, size=3.9, anchor="start", weight=600))
    pg.save(F("facts.svg"))


# ================================================================ page 14: find and count (activity C)
def activity():
    H = 76.0
    K = 1.12  # D r2: the windowsill scene fills the panel; ants, seeds and letters drawn about twice as big
    pg = ColourPage("Find and count", h=H, rows=1, cols=1, first=0)
    p = pg.panel(0).alt("Line art to colour. The Kitchen Lab windowsill with three pots of herbs. Teo looks with the "
                        "Looker, touching nothing. Hidden in the drawing, each very small: 3 ants "
                        "on a leaf, 5 seeds on the soil, and 4 tiny letter shapes on a seed packet. Coil sits on a pot.")
    p.raw(f'<rect x="0" y="0" width="182" height="{H}" fill="#ffffff"/>')
    p.raw(f'<g transform="translate(2,-4) scale({K})">')
    p.raw(f'<rect x="4" y="6" width="104" height="44" fill="#ffffff" stroke="{INK}" stroke-width="0.7"/>'
          f'<path d="M56,6 v44 M4,28 h104" stroke="{INK}" stroke-width="0.5"/><rect x="0" y="50" width="112" height="4" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>')
    for i, x in enumerate((20, 52, 86)):
        p.raw(f'<path d="M{x - 9},50 L{x + 9},50 L{x + 7},66 L{x - 7},66 Z" fill="#ffffff" stroke="{INK}" stroke-width="0.6"/>'
              f'<path d="M{x - 8},51.5 H{x + 8}" stroke="{INK}" stroke-width="0.4"/>')
        for k in range(4):
            a = -60 + k * 40
            ex, ey = x + 11 * math.sin(math.radians(a)), 46 - 11 * math.cos(math.radians(a))
            p.raw(f'<path d="M{x},50 Q{(x + ex) / 2 - 2:.2f},{(50 + ey) / 2:.2f} {ex:.2f},{ey:.2f}" fill="none" stroke="{INK}" stroke-width="0.5"/>'
                  f'<ellipse cx="{ex:.2f}" cy="{ey:.2f}" rx="3.4" ry="1.8" transform="rotate({a} {ex:.2f} {ey:.2f})" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    # D r1: 3 ants drawn as ants (head, thorax, abdomen, 6 legs, 2 antennae) and 5 seeds drawn as seeds, spread out
    def ant(ax, ay, rot, s=1.0):
        o = f'<g transform="translate({ax:.2f},{ay:.2f}) rotate({rot}) scale({s})">'
        for dx in (-1.0, 0.0, 1.0):
            o += f'<path d="M{dx:.2f},0 l{dx * 0.6 - 0.4:.2f},-2.4 M{dx:.2f},0 l{dx * 0.6 - 0.4:.2f},2.4" fill="none" stroke="{INK}" stroke-width="0.35"/>'
        o += (f'<ellipse cx="-2.9" cy="0" rx="1.9" ry="1.25" fill="{INK}"/><ellipse cx="0" cy="0" rx="1.1" ry="0.7" fill="{INK}"/>'
              f'<circle cx="2.1" cy="0" r="0.95" fill="{INK}"/>'
              f'<path d="M2.8,-0.4 q1,-1 1.8,-0.6 M2.8,0.4 q1,1 1.8,0.6" fill="none" stroke="{INK}" stroke-width="0.3"/></g>')
        return o

    def seed(sx, sy, rot):
        return (f'<path d="M{sx:.2f},{sy - 2.2:.2f} C{sx + 1.9:.2f},{sy - 1:.2f} {sx + 1.6:.2f},{sy + 2:.2f} {sx:.2f},{sy + 2.4:.2f} '
                f'C{sx - 1.6:.2f},{sy + 2:.2f} {sx - 1.9:.2f},{sy - 1:.2f} {sx:.2f},{sy - 2.2:.2f} Z" transform="rotate({rot} {sx:.2f} {sy:.2f})" '
                f'fill="#ffffff" stroke="{INK}" stroke-width="0.5"/><path d="M{sx:.2f},{sy - 1.2:.2f} v2.6" transform="rotate({rot} {sx:.2f} {sy:.2f})" stroke="{INK}" stroke-width="0.3"/>')
    for ax, ay, rot in ((28.0, 37.0, -20), (60.0, 40.0, 15), (70.0, 52.0, 0)):
        p.raw(ant(ax, ay, rot, 1.25))
    for sx, sy, rot in ((14.0, 57.0, 30), (24.0, 58.5, -25), (48.0, 57.5, 70), (82.0, 58.0, -40), (40.0, 52.5, 10)):
        p.raw(seed(sx, sy, rot))
    # a seed packet with 4 tiny letter shapes
    p.raw(f'<rect x="92" y="54" width="14" height="10" fill="#ffffff" stroke="{INK}" stroke-width="0.5"/>')
    for k in range(4):
        lx = 93.0 + k * 3.2
        p.raw(f'<path d="M{lx:.2f},62 l1.2,-4 l1.2,4 M{lx + 0.5:.2f},60.4 h1.4" fill="none" stroke="{INK}" stroke-width="0.6"/>')
    p.raw("</g>")
    p.char("teo", "look", "l", x=160, base=75, h=62)
    p.coil("idle", x=2 + 86 * K, base=-4 + 50 * K, h=7, face="l")
    # R r2: the upside-down answer strip is dropped; the answers are in the grown-up box below the picture
    pg.save(F("activity.svg"))


def whos_who(cast):
    import whoswho as WW
    order = [c for c in ["mira", "teo", "pia", "coil", "ines", "rosa"] if c in cast]
    WW.whoswho(order, F("whoswho.svg"), roles={"ines": "Kitchen Lab keeper", "rosa": "neighbour"})


tail_lint()
CAST = check_names([(4, STORY[0]), (5, STORY[1]), (6, STORY[2]), (11, STORY[3]), (12, STORY[4])], item="BI-1")
whos_who(CAST)
cover()
mapmark()
stamp()
tiles()
facts()
activity()
print("comic pages written")
