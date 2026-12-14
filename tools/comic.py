#!/usr/bin/env python3
"""Comic pages for the booklet (design/BOOKLET_TEMPLATE.md, HUMAN_DIRECTIVES 11; how-to: design/COMIC_HOWTO.md).

A comic page is one SVG drawn 1 unit = 1 mm at print size (A4 content width 182 mm), holding 4 panels (2 x 2,
rounded rectangles, white gutters). Every character is a <use> of a symbol in design/style/assets.svg (bible §7:
never redrawn, never mirrored with a negative scale: facing comes from the -l / -r symbol variants).

    from comic import ComicPage
    pg = ComicPage("MC-2 comic page 1", h=265)          # 2 x 2 panels filling the page
    p = pg.panel(0)                                        # 0 1 / 2 3, reading order
    p.bg("lobby", pan=0.45)                                # bg-<name> symbol; pan 0..1 across the room, zoom >= 1
    p.caption("Monday, in the lobby.")
    p.char("rosa", "talk", "r", x=22, base=118, h=82)      # centre x, feet line, symbol height (mm); face l | r | None
    p.char("teo", "point", "l", x=68, base=118, h=66)
    p.coil("question", x=40, base=121, h=10)
    p.raw(svg_markup)                                      # episode props in panel mm coordinates
    p.img("path/to/cad_render.svg", x=30, y=50, h=40)      # nest a CAD render (make_figs.py output)
    p.say("rosa", "My bird used to nod hello.", x=24, y=14) # bubble centre; tail ends at Rosa's mouth
    p.fx("CLUNK!", x=40, y=60)
    pg.save("content/MC-2/illustrations/comic-1.svg")   # lints, writes the SVG + a <title> transcript

Lint (raised as errors): > 8 words in a bubble, bubble text < 10 pt, bubble or caption outside its panel, two bubbles
overlapping, a bubble covering any character's face, a speaker that is not in the panel, caption text < 11 pt or italic.
Warnings: caption > 15 words.
`pg.words()` returns the story words on the page (bubbles + captions + sound words) for the 6-8 word cap (<= 60).

Colouring page: ColourPage(...) has the same API; every symbol and nested image is converted to line art (fills
removed, Ink outlines kept) so the page prints as a colouring sheet.

Name lint (HUMAN_DIRECTIVES 12): call it once, after the last story page is built, with the story pages in reading
order and the booklet page each one is printed on:

    check_names(pages, item="FL-4")                 # pages: the story pages in order, plain list; the booklet pages
                                                    # come from tools/booklet_format.py (12 or 14 pages)
    check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])   # 12-page booklets may name the pages
    check_names(pages, extra={"the bird": ["bird", "birdie"]})          # named subjects drawn as props (optional)

It FAILS (SystemExit; COMIC_LAX=1 prints instead) when a character drawn in any panel (p.char / p.coil) is never named
in a bubble or caption of the comic, and WARNS when the first naming comes after panel 8 (booklet page 4; page 5 in a 14-page booklet). Names accepted per
character are in NAMES (e.g. Ines: "Ines", "Signora Ines"; Coil: "Coil"). The who's who strip for page 2 is
tools/whoswho.py (roles in ROLES below).
"""
import html
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stable_id import stable_id  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "design", "style", "assets.svg")
INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
SUN, CORAL, SKY, LEAF, PLUM = "#e0a100", "#d4553a", "#2f6fb0", "#2e8b57", "#7a4fa3"
FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"
PT = 25.4 / 72            # mm per point
MIN_BUBBLE_PT = 10.0
BUBBLE_MM = 4.0           # default bubble text: 4.0 mm = 11.3 pt
MIN_CAPTION_PT = 11.0    # captions: upright (never italic), >= 11 pt at A4 (judge R, accessibility)
CAPTION_MM = 3.9          # 11.06 pt
CHAR_W = 0.56             # average glyph width / font size (Avenir Next demi-bold)

# Character geometry in symbol units (viewBox 0 0 200 200, feet at y 190): head centre, head radius, mouth,
# and the face-feature shift of the -l / -r variants (design/style/build_assets.py GAZE * GD).
HEADS = {
    "mira": dict(head=(100, 60, 30), mouth=(100, 73), gd=5.0),
    "teo": dict(head=(100, 84, 30), mouth=(100, 100.5), gd=5.0, hair=(100, 58, 42)),
    "pia": dict(head=(100, 64, 31), mouth=(100, 79.4), gd=5.0),
    "ines": dict(head=(100, 46, 25), mouth=(100, 61), gd=4.0),
    "rosa": dict(head=(100, 52, 27), mouth=(100, 68), gd=5.0),
}
_syms = None

# Names that count as "named aloud" (word match, case-insensitive) and the who's who roles (STORY_BIBLE §3).
NAMES = {"mira": ["Mira"], "teo": ["Teo"], "pia": ["Pia"], "ines": ["Ines", "Signora Ines"],
         "rosa": ["Rosa", "Signora Rosa"], "coil": ["Coil"]}
DISPLAY = {"mira": "Mira", "teo": "Teo", "pia": "Pia", "ines": "Signora Ines", "rosa": "Signora Rosa", "coil": "Coil"}
ROLES = {"mira": "measures", "teo": "notices", "pia": "builds", "ines": "workshop keeper", "rosa": "neighbour",
         "coil": "the snail"}
NAME_BY_PAGE = 4          # every drawn character is first named by this page (12 pages; check_names asks booklet_format)


def symbols():
    global _syms
    if _syms is None:
        txt = open(ASSETS, encoding="utf-8").read()
        _syms = {m.group(2): m.group(1) for m in re.finditer(r'(<symbol\b[^>]*\bid="([^"]+)"[^>]*>.*?</symbol>)', txt, re.S)}
    return _syms


def viewbox(sid):
    s = symbols()
    if sid not in s:
        raise KeyError(f"symbol {sid!r} not in design/style/assets.svg (add it in build_assets.py)")
    return [float(v) for v in re.search(r'viewBox="([^"]+)"', s[sid]).group(1).split()]


def wrap(text, width_mm, size):
    maxc = max(4, int(width_mm / (size * CHAR_W)))
    lines, cur = [], ""
    for wd in text.split(" "):          # split on plain spaces only: a no-break space keeps '30\u00a0mm' together
        if not wd:
            continue
        if cur and len(cur) + 1 + len(wd) > maxc:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    return lines


def text_w(s, size):
    return len(s) * size * CHAR_W


def cap_w(s, size):
    """Caption line width per glyph class (Avenir Next demi-bold, a little generous), so the box hugs the text."""
    em = 0.0
    for ch in s:
        if ch in " .,:;'!|ijlrtf()":
            em += 0.34
        elif ch in "mwMW":
            em += 0.82
        elif ch.isupper():
            em += 0.72
        else:
            em += 0.57
    return em * size


def cap_wrap(text, width_mm, size):
    """Greedy wrap measured with cap_w (plain spaces only, like wrap)."""
    lines, cur = [], ""
    for wd in text.split(" "):
        if not wd:
            continue
        if cur and cap_w(cur + " " + wd, size) > width_mm:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    return lines


def nest_svg(path, x, y, h=None, w=None):
    """An external SVG file placed at (x, y) with height h (or width w); returns (markup, w, h)."""
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<\?xml[^>]*\?>", "", t)
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', t).group(1).replace(",", " ").split()]
    if h is None:
        h = w * vb[3] / vb[2]
    if w is None:
        w = h * vb[2] / vb[3]
    inner = t[t.index(">", t.index("<svg")) + 1: t.rindex("</svg>")]
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S)
    return (f'<svg x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="{" ".join(f"{v:g}" for v in vb)}" '
            f'overflow="visible">{inner}</svg>'), w, h


# ---------------------------------------------------------------- line art (colouring page)
_TAG = re.compile(r"<(path|circle|ellipse|rect|line|polygon|polyline|text)\b([^>]*?)(/?)>")


def lineart(svg):
    """Fills -> white (Ink fills kept: pupils, hair), shading strokes -> white, thin coloured lines -> Ink."""
    def attr(a, k):
        m = re.search(rf'\b{k}="([^"]*)"', a)
        return m.group(1) if m else None

    def setattr_(a, k, v):
        if re.search(rf'\b{k}="', a):
            return re.sub(rf'\b{k}="[^"]*"', f'{k}="{v}"', a)
        return a + f' {k}="{v}"'

    def fix(m):
        tag, a, close = m.group(1), m.group(2), m.group(3)
        if 'data-lineart="show"' in a:     # line-art-only trait detail (build_assets.LA): reveal it
            return f"<{tag}{re.sub(r' visibility=\"hidden\"', '', a)}{close}>"
        fill, stroke = attr(a, "fill"), attr(a, "stroke")
        sw = float(attr(a, "stroke-width") or 1)
        ink = lambda c: c is not None and c.lower() in (INK, "#000", "#000000", "black")
        if fill and fill != "none" and not ink(fill):
            a = setattr_(a, "fill", PAPER)
        if stroke and stroke != "none" and not ink(stroke):
            if stroke == fill or attr(a, "stroke-dasharray") or sw > 3.2 or "opacity" in a:
                a = setattr_(a, "stroke", PAPER)
            elif 'stroke-linecap="butt"' in a:
                a = setattr_(a, "stroke", INK)
                a = setattr_(a, "stroke-width", "1")
            else:
                a = setattr_(a, "stroke", INK)
                a = setattr_(a, "stroke-width", f"{min(sw, 2.2):g}")
        a = re.sub(r'\b(fill-opacity|opacity|stroke-opacity)="[^"]*"', "", a)
        return f"<{tag}{a}{close}>"
    return _TAG.sub(fix, svg)


def lineart_defs(markup):
    """line-art copies (<symbol id="<sid>--line">) of every symbol that markup references as href="#<sid>--line",
    nested symbols included (a background's printer prop, for example)."""
    syms, done, parts = symbols(), set(), []
    todo = sorted(set(re.findall(r'href="#([^"]+)--line"', markup)))
    while todo:
        sid = todo.pop(0)
        if sid in done or sid not in syms:
            continue
        done.add(sid)
        s = syms[sid].replace(f'id="{sid}"', f'id="{sid}--line"', 1)
        s = re.sub(r'href="[^"#]*#([^"]+)"', lambda m: f'href="#{m.group(1)}--line"', s)
        todo += [t for t in re.findall(r'href="#([^"]+)--line"', s) if t not in done]
        parts.append(lineart(s))
    return "".join(parts)


# ---------------------------------------------------------------- panel
class Panel:
    def __init__(self, page, i, x, y, w, h):
        self.page, self.i, self.x, self.y, self.w, self.h = page, i, x, y, w, h
        self.layers, self.chars, self.bubbles, self.captions, self.fxs, self.alt_ = [], [], [], [], [], ""
        self.bg_ = ("tint", "#f6f2ea")

    # -- scene
    def bg(self, name, pan=0.0, zoom=1.0, dy=0.0):
        """bg-<name> symbol, scaled to the panel height x zoom, anchored at the bottom; pan 0..1 slides across it."""
        self.bg_ = ("sym", name, pan, zoom, dy)
        return self

    def tint(self, colour):
        self.bg_ = ("tint", colour)
        return self

    def alt(self, text):
        self.alt_ = text
        return self

    def char(self, who, pose="stand", face=None, x=40, base=None, h=70):
        sid = f"{who}-{pose}" + (f"-{face}" if face else "")
        vb = viewbox(sid)
        base = self.h - 4 if base is None else base
        k = h / vb[3]
        left, top = x - vb[2] * k / 2, base - 190 * k
        self.layers.append(("use", sid, left, top, vb[2] * k, h))
        if who in HEADS:
            g = HEADS[who]
            gaze = {"l": -1, "r": 1}.get(face, 0)
            mx, my = g["mouth"]
            mx += gaze * g["gd"]
            hx, hy, hr = g["head"]

            def tf(px, py):
                if pose == "cheer":
                    py -= 5
                if pose == "surprised":
                    a = math.radians(-7)
                    dx, dy = px - 100, py - 190
                    px, py = 100 + dx * math.cos(a) - dy * math.sin(a), 190 + dx * math.sin(a) + dy * math.cos(a)
                return left + px * k, top + py * k
            faces = [(*tf(hx + gaze * g["gd"] * 0.6, hy), hr * k)]
            if "hair" in g:
                faces.append((*tf(g["hair"][0], g["hair"][1]), g["hair"][2] * k))
            self.chars.append(dict(who=who, sid=sid, mouth=tf(mx, my), face=faces[0], faces=faces))
        return self

    def coil(self, kind="idle", x=40, base=None, h=10, face=None):
        sid = f"coil-{kind}" + ("-l" if face == "l" else "")
        vb = viewbox(sid)
        base = self.h - 3 if base is None else base
        w = h * vb[2] / vb[3]
        self.layers.append(("use", sid, x - w / 2, base - h * 76 / 80, w, h))
        self.coils = getattr(self, "coils", 0) + 1
        return self

    def drawn(self):
        """characters drawn in this panel (for the name lint): who names, Coil included"""
        out = [c["who"] for c in self.chars]
        if getattr(self, "coils", 0):
            out.append("coil")
        return out

    def prop(self, sid, x, y, h):
        vb = viewbox(sid)
        self.layers.append(("use", sid, x, y, h * vb[2] / vb[3], h))
        return self

    def img(self, path, x, y, h=None, w=None):
        m, w_, h_ = nest_svg(path, x, y, h, w)
        self.layers.append(("raw", m))
        return w_, h_

    def raw(self, svg):
        self.layers.append(("raw", svg))
        return self

    def fx(self, text, x, y, size=8.0, rot=-8, colour=CORAL):
        self.fxs.append((text, x, y, size, rot, colour))
        return self

    def motion(self, pts, colour=INK, w=0.6):
        """short motion lines: pts = [(x1, y1, x2, y2), ...]"""
        for x1, y1, x2, y2 in pts:
            self.layers.append(("raw", f'<path d="M{x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f}" stroke="{colour}" '
                                       f'stroke-width="{w}" stroke-linecap="round"/>'))
        return self

    def caption(self, text, x=None, y=None, w=None, size=CAPTION_MM):
        """Sun-tinted caption box, upright >= 11 pt. Lines are balanced (no one-word last line) and the box hugs them."""
        w = w or min(self.w - 6, cap_w(text, size) + 5)
        lines = cap_wrap(text, w - 5, size)
        ww = w - 5
        while len(lines) > 1 and ww > 10:      # narrowest width that keeps the same number of lines
            if len(cap_wrap(text, ww - 0.5, size)) > len(lines):
                break
            ww -= 0.5
        lines = cap_wrap(text, ww, size)
        w = max(cap_w(l, size) for l in lines) + 5
        h = len(lines) * size * 1.25 + size * 0.75
        x = 2.5 if x is None else x
        y = 2.5 if y is None else y
        self.captions.append(dict(text=text, lines=lines, x=x, y=y, w=w, h=h, size=size))
        return self

    def say(self, who, text, x, y, w=None, size=BUBBLE_MM, lines=None, tail_to=None):
        """Speech bubble centred at (x, y); the tail ends at the speaker's mouth (or at tail_to=(x, y) for an off-panel
        voice). Bubble width is chosen from the text unless w is given."""
        if lines is None:
            nw = len(text.split())
            target = 1 if nw <= 3 else 2 if nw <= 6 else 3
            lines = wrap(text, w - 5 if w else 999, size)
            if w is None:
                lo = max(text_w(wd, size) for wd in text.split(" ") if wd)
                for ww in [lo + i * 1.0 for i in range(0, 200)]:
                    lines = wrap(text, ww, size)
                    if len(lines) <= target:
                        break
        bw = (w if w else max(text_w(l, size) for l in lines) + 6.5)
        bh = len(lines) * size * 1.22 + size * 1.0
        spk = None
        if tail_to is None:
            cand = [c for c in self.chars if c["who"] == who]
            if not cand:
                raise ValueError(f"panel {self.i + 1}: speaker {who!r} is not in the panel (add p.char first)")
            spk = cand[-1]
        self.bubbles.append(dict(who=who, text=text, lines=lines, cx=x, cy=y, w=bw, h=bh, size=size, spk=spk,
                                 tail_to=tail_to))
        return self

    # -- drawing
    def _tail(self, b):
        cx, cy = b["cx"], b["cy"]
        if b["tail_to"]:
            tx, ty = b["tail_to"]
        else:
            mx, my = b["spk"]["mouth"]
            # tip: on the line bubble-centre -> mouth, just outside the head (face circle and hair), pointing at the mouth
            dx, dy = mx - cx, my - cy
            d = math.hypot(dx, dy) or 1
            ux, uy = dx / d, dy / d
            back = 0.0
            while back < d and any(math.hypot(mx - ux * back - fx_, my - uy * back - fy_) < fr
                                   for fx_, fy_, fr in b["spk"]["faces"]):
                back += 0.25
            back += 0.8
            tx, ty = mx - ux * back, my - uy * back
        return tx, ty

    def _bubble_svg(self, b):
        x0, y0, w, h = b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2, b["w"], b["h"]
        tx, ty = self._tail(b)
        b["tip"] = (tx, ty)
        # tail base: two points on the bubble, either side of the line to the tip
        cx, cy = b["cx"], b["cy"]
        dx, dy = tx - cx, ty - cy
        d = math.hypot(dx, dy) or 1
        ux, uy = dx / d, dy / d
        nx, ny = -uy, ux
        bw = min(5.0, w * 0.3)
        p1 = (cx + nx * bw / 2, cy + ny * bw / 2)
        p2 = (cx - nx * bw / 2, cy - ny * bw / 2)
        # slightly curved tail
        mx_, my_ = (cx + tx) / 2 + nx * 1.5, (cy + ty) / 2 + ny * 1.5
        tail = (f"M{p1[0]:.2f},{p1[1]:.2f} Q{mx_ + nx * bw * 0.3:.2f},{my_ + ny * bw * 0.3:.2f} {tx:.2f},{ty:.2f} "
                f"Q{mx_ - nx * bw * 0.3:.2f},{my_ - ny * bw * 0.3:.2f} {p2[0]:.2f},{p2[1]:.2f} Z")
        rx = min(h / 2, 6.0)
        rect = f'x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx:.2f}"'
        o = [f'<path d="{tail}" fill="{INK}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>',
             f'<rect {rect} fill="{INK}" stroke="{INK}" stroke-width="1.3"/>',
             f'<path d="{tail}" fill="{PAPER}"/>', f'<rect {rect} fill="{PAPER}"/>']
        s = b["size"]
        top = cy - len(b["lines"]) * s * 1.22 / 2 + s * 0.86
        for i, ln in enumerate(b["lines"]):
            o.append(f'<text x="{cx:.2f}" y="{top + i * s * 1.22:.2f}" text-anchor="middle" font-family="{FONT}" '
                     f'font-size="{s:.2f}" font-weight="600" fill="{INK}">{html.escape(ln)}</text>')
        return "".join(o)

    def _caption_svg(self, c):
        o = [f'<rect x="{c["x"]:.2f}" y="{c["y"]:.2f}" width="{c["w"]:.2f}" height="{c["h"]:.2f}" rx="1.2" fill="#fff1c2" '
             f'stroke="{INK}" stroke-width="0.5"/>']
        s = c["size"]
        for i, ln in enumerate(c["lines"]):
            o.append(f'<text x="{c["x"] + 2.5:.2f}" y="{c["y"] + s * 1.05 + i * s * 1.25:.2f}" font-family="{FONT}" '
                     f'font-size="{s:.2f}" font-weight="600" fill="{INK}">{html.escape(ln)}</text>')
        return "".join(o)

    def _fx_svg(self, f):
        t, x, y, s, rot, col = f
        return (f'<text x="{x:.2f}" y="{y:.2f}" transform="rotate({rot} {x:.2f} {y:.2f})" text-anchor="middle" '
                f'font-family="{FONT}" font-size="{s:.2f}" font-weight="900" fill="{col}" stroke="{PAPER}" '
                f'stroke-width="{s * 0.16:.2f}" paint-order="stroke" stroke-linejoin="round">{html.escape(t)}</text>')

    def svg(self, rel, uid):
        cid = f"{uid}-c{self.i}"
        o = [f'<g transform="translate({self.x:.2f},{self.y:.2f})">',
             f'<clipPath id="{cid}"><rect x="0" y="0" width="{self.w:.2f}" height="{self.h:.2f}" rx="3"/></clipPath>',
             f'<g clip-path="url(#{cid})">']
        if self.bg_[0] == "tint":
            o.append(f'<rect x="0" y="0" width="{self.w:.2f}" height="{self.h:.2f}" fill="{self.bg_[1]}"/>')
        else:
            _, name, pan, zoom, dy = self.bg_
            vb = viewbox(f"bg-{name}")
            k = self.h / vb[3] * zoom
            bw, bh = vb[2] * k, vb[3] * k
            bx = -(bw - self.w) * pan
            o.append(f'<use href="{rel}#bg-{name}" x="{bx:.2f}" y="{self.h - bh + dy:.2f}" width="{bw:.2f}" height="{bh:.2f}"/>')
        for ly in self.layers:
            if ly[0] == "use":
                _, sid, x, y, w, h = ly
                o.append(f'<use href="{rel}#{sid}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"/>')
            else:
                o.append(ly[1])
        o += [self._fx_svg(f) for f in self.fxs]
        o += [self._bubble_svg(b) for b in self.bubbles]
        o += [self._caption_svg(c) for c in self.captions]
        o.append("</g>")
        if self.page.frame:
            o.append(f'<rect x="0.3" y="0.3" width="{self.w - 0.6:.2f}" height="{self.h - 0.6:.2f}" rx="3" fill="none" '
                     f'stroke="{INK}" stroke-width="0.6"/>')
        o.append("</g>")
        return "".join(o)

    # -- lint
    def lint(self):
        err, warn = [], []
        tag = f"panel {self.page.first + self.i}"
        boxes = []
        for b in self.bubbles:
            nw = len(b["text"].split())
            if nw > 8:
                err.append(f"{tag}: bubble has {nw} words (max 8): {b['text']!r}")
            if b["size"] / PT < MIN_BUBBLE_PT - 0.05:
                err.append(f"{tag}: bubble text {b['size'] / PT:.1f} pt < 10 pt")
            x0, y0 = b["cx"] - b["w"] / 2, b["cy"] - b["h"] / 2
            if x0 < 1 or y0 < 1 or x0 + b["w"] > self.w - 1 or y0 + b["h"] > self.h - 1:
                err.append(f"{tag}: bubble outside the panel: {b['text']!r}")
            for c in self.chars:
                for fx_, fy_, fr in c["faces"]:
                    nx = min(max(fx_, x0), x0 + b["w"])
                    ny = min(max(fy_, y0), y0 + b["h"])
                    if math.hypot(nx - fx_, ny - fy_) < fr * 0.80:
                        err.append(f"{tag}: bubble {b['text']!r} covers {c['who']}'s face")
            boxes.append((x0, y0, x0 + b["w"], y0 + b["h"], b["text"]))
            if b["spk"] is not None:
                tx, ty = self._tail(b)
                tl = math.hypot(tx - b["cx"], ty - b["cy"]) - b["h"] / 2
                if tl < 1.0:
                    warn.append(f"{tag}: very short tail for {b['text']!r}")
        for c in self.captions:
            if c["size"] / PT < MIN_CAPTION_PT - 0.05:
                err.append(f"{tag}: caption text {c['size'] / PT:.1f} pt < {MIN_CAPTION_PT:g} pt: {c['text']!r}")
            if "italic" in self._caption_svg(c) or "oblique" in self._caption_svg(c):
                err.append(f"{tag}: italic caption (captions are upright): {c['text']!r}")
            if len(c["text"].split()) > 15:
                warn.append(f"{tag}: caption over 15 words")
            if c["x"] + c["w"] > self.w - 1 or c["y"] + c["h"] > self.h - 1:
                err.append(f"{tag}: caption outside the panel")
            boxes.append((c["x"], c["y"], c["x"] + c["w"], c["y"] + c["h"], c["text"]))
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[0] < b[2] - 0.5 and b[0] < a[2] - 0.5 and a[1] < b[3] - 0.5 and b[1] < a[3] - 0.5:
                    err.append(f"{tag}: {a[4]!r} overlaps {b[4]!r}")
        return err, warn

    def transcript(self):
        t = [c["text"] for c in self.captions]
        t += [f"{b['who'].title()}: {b['text']}" for b in self.bubbles]
        t += [f[0] for f in self.fxs]
        return t


class ComicPage:
    """A page of panels. layout: rows of panels; default 2 x 2 filling w x h with a 4 mm gutter.
    row_h: list of row heights (mm) when rows differ; first: the number of the first panel (for lint messages);
    frame=False drops the panel border (picture strips such as a home-kit row)."""
    lineart = False

    def __init__(self, title, w=182.0, h=265.0, rows=2, cols=2, gutter=4.0, row_h=None, first=1, frame=True, page=None):
        self.title, self.w, self.h, self.first, self.frame = title, w, h, first, frame
        self.booklet_page = page  # booklet page number (optional; used by check_names)
        row_h = row_h or [(h - gutter * (rows - 1)) / rows] * rows
        self.panels = []
        y = 0.0
        for r, rh in enumerate(row_h):
            pw = (w - gutter * (cols - 1)) / cols
            for c in range(cols):
                self.panels.append(Panel(self, len(self.panels), c * (pw + gutter), y, pw, rh))
            y += rh + gutter
        self.h = y - gutter

    def panel(self, i):
        return self.panels[i]

    def words(self):
        n = 0
        for p in self.panels:
            for s in p.transcript():
                n += len(re.sub(r"^\w+: ", "", s).split())
        return n

    def lint(self):
        err, warn = [], []
        for p in self.panels:
            e, w = p.lint()
            err += e
            warn += w
        return err, warn

    def transcript(self):
        out = []
        for p in self.panels:
            out.append(f"Panel {self.first + p.i}. " + (p.alt_ + " " if p.alt_ else "") + " ".join(p.transcript()))
        return "\n".join(out)

    def body(self, out, uid=None):
        """(defs, body) markup of the panels for an SVG written at path out (asset hrefs are relative to it);
        line-art pages get their used symbols as --line copies in defs."""
        rel = os.path.relpath(ASSETS, os.path.dirname(os.path.abspath(out))).replace(os.sep, "/")
        uid = uid or stable_id("cm", out, 8)
        body = "".join(p.svg(rel, uid) for p in self.panels)
        defs = ""
        if self.lineart:
            body = re.sub(r'href="[^"#]*#([^"]+)"', r'href="#\1--line"', body)
            body = lineart(body)
            defs = "<defs>" + lineart_defs(body) + "</defs>"
        return defs, body

    def render(self, out):
        """the page as an SVG string (no lint, nothing written)"""
        defs, body = self.body(out)
        title = html.escape(self.title + ". " + self.transcript())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.1f} {self.h:.1f}" width="{self.w:.1f}mm" '
                f'height="{self.h:.1f}mm" role="img" aria-label="{title}"><title>{title}</title>{defs}{body}</svg>')

    def save(self, out, strict=None):
        if strict is None:
            strict = not os.environ.get("COMIC_LAX")
        err, warn = self.lint()
        for w in warn:
            print("WARN", w)
        if err:
            msg = "\n".join(err)
            if strict:
                raise SystemExit(f"comic lint failed for {out}:\n{msg}")
            print("LINT", msg)
        svg = self.render(out)
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        open(out, "w", encoding="utf-8").write(svg)
        print(f"{os.path.relpath(out, ROOT)}: {len(self.panels)} panels, {self.words()} story words"
              + (f", {len(err)} lint errors" if err else ""))
        return out


class ColourPage(ComicPage):
    """Same API as ComicPage; saved as line art for colouring (one panel by default)."""
    lineart = True

    def __init__(self, title, w=182.0, h=100.0, rows=1, cols=1, **kw):
        super().__init__(title, w, h, rows, cols, **kw)
        for p in self.panels:
            p.tint(PAPER)


# ---------------------------------------------------------------- name lint (HUMAN_DIRECTIVES 12)
def _named(text, who):
    return any(re.search(r"(?<![A-Za-z])" + re.escape(n) + r"(?![A-Za-z])", text, re.I) for n in NAMES.get(who, [who]))


def name_report(pages, extra=None, by_page=NAME_BY_PAGE, story_pages=(3, 4, 5, 9, 10)):
    """pages: the comic STORY pages in reading order, as ComicPage objects (with page=) or (booklet_page, ComicPage).
    extra: {label: [words]} named subjects (props) that must also be named. Returns (errors, warnings, first) where
    first = {who: (booklet_page, panel_number) of the first naming or None}."""
    seq = []
    for i, it in enumerate(pages):
        bp, pg = it if isinstance(it, tuple) else (getattr(it, "booklet_page", None), it)
        seq.append((bp if bp is not None else story_pages[i] if i < len(story_pages) else story_pages[-1] + i, pg))
    drawn, first = {}, {}
    for bp, pg in seq:
        for p in pg.panels:
            texts = [c["text"] for c in p.captions] + [b["text"] for b in p.bubbles]
            for who in p.drawn():
                drawn.setdefault(who, (bp, pg.first + p.i))
            for who in list(NAMES) + list(extra or {}):
                if who not in first and any(
                        (_named(t, who) if who in NAMES else
                         any(re.search(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])", t, re.I) for w in extra[who]))
                        for t in texts):
                    first[who] = (bp, pg.first + p.i)
    err, warn = [], []
    for who, (bp, pn) in drawn.items():
        nm = DISPLAY.get(who, who)
        if who not in first:
            err.append(f"name lint: {nm} is drawn (first in panel {pn}, page {bp}) but never named in a bubble or caption")
        elif first[who][0] > by_page:
            warn.append(f"name lint: {nm} is first named on page {first[who][0]} (panel {first[who][1]}); name them by page {by_page}")
    for lab in extra or {}:
        if lab not in first:
            err.append(f"name lint: named subject {lab!r} is never named in a bubble or caption")
        elif first[lab][0] > by_page:
            warn.append(f"name lint: {lab!r} is first named on page {first[lab][0]}; name it by page {by_page}")
    return err, warn, {w: first.get(w) for w in list(drawn) + list(extra or {})}


def check_names(pages, extra=None, strict=None, by_page=None, item=None):
    """Run the name lint and stop the build on an error (COMIC_LAX=1: print only). Returns the drawn cast in order of
    first appearance (handy for the who's who strip)."""
    if strict is None:
        strict = not os.environ.get("COMIC_LAX")
    if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import booklet_format as BF
    item = item or BF.item_from_path(sys._getframe(1).f_globals.get("__file__") or "")   # content/<id>/illustrations/
    if item:
        if by_page is None:
            by_page = BF.name_by_page(item)
        story_pages = BF.pages(item, "comic1") + BF.pages(item, "comic2")
    else:
        story_pages = (3, 4, 5, 9, 10)
    err, warn, first = name_report(pages, extra, NAME_BY_PAGE if by_page is None else by_page, story_pages)
    for w in warn:
        print("WARN", w)
    if err:
        msg = "\n".join(err)
        if strict:
            raise SystemExit("name lint failed:\n" + msg)
        print("LINT", msg)
    named = ", ".join(f"{DISPLAY.get(w, w)} p{v[0]}" for w, v in first.items() if v)
    print(f"name lint: {len(first)} drawn/named, first namings: {named}" + (f", {len(err)} errors" if err else ""))
    return [w for w in first if w in NAMES]
