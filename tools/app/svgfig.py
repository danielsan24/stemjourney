"""Figures for the app: one judged SVG -> a small picture without words (img/<hash>.svg, shared by every language that
draws the same picture) plus the words as SVG text (kept in the episode's data, drawn over the picture by the reader).

Nothing is redrawn: paths lose only points that lie closer together than half a screen pixel on the reference tablet.
"""
import copy
import hashlib
import json
import math
import os
import re
import sys

from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import render  # noqa: E402

SVG = "http://www.w3.org/2000/svg"
XL = "http://www.w3.org/1999/xlink"
NUM = re.compile(r"-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?")
INHERIT = ("fill", "stroke", "stroke-width", "font-size", "font-weight", "font-style", "text-anchor", "opacity",
           "letter-spacing", "stroke-linejoin", "paint-order", "fill-opacity", "font-family")
APP_FONT = "Avenir Next, Avenir, Helvetica Neue, Helvetica, Arial, sans-serif"


def tag(el):
    return el.tag.rsplit("}", 1)[-1] if isinstance(el.tag, str) else ""


def num(v, d=2):
    s = f"{v:.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s.replace("-0.", "-.", 1) if s.startswith("-0.") else s[1:] if s.startswith("0.") else s


def mul(a, b):
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3],
            a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5])


ID = (1, 0, 0, 1, 0, 0)


def parse_tf(s):
    m = ID
    for f, args in re.findall(r"(\w+)\s*\(([^)]*)\)", s or ""):
        a = [float(x) for x in NUM.findall(args)]
        if f == "translate":
            t = (1, 0, 0, 1, a[0], a[1] if len(a) > 1 else 0)
        elif f == "scale":
            t = (a[0], 0, 0, a[1] if len(a) > 1 else a[0], 0, 0)
        elif f == "matrix":
            t = tuple(a)
        elif f == "rotate":
            c, s_ = math.cos(math.radians(a[0])), math.sin(math.radians(a[0]))
            t = (c, s_, -s_, c, 0, 0)
            if len(a) > 2:
                t = mul(mul((1, 0, 0, 1, a[1], a[2]), t), (1, 0, 0, 1, -a[1], -a[2]))
        else:
            raise ValueError(f"transform {f}")
        m = mul(m, t)
    return m


def fl(v, default=0.0):
    m = NUM.match((v or "").strip())
    return float(m.group(0)) if m else default


def nested_tf(el):
    """the transform of a nested <svg x y width height viewBox>"""
    x, y, w, h = (fl(el.get(k)) for k in ("x", "y", "width", "height"))
    vb = [float(v) for v in NUM.findall(el.get("viewBox") or "")]
    if len(vb) != 4 or not w or not h:
        return (1, 0, 0, 1, x, y)
    sx, sy = w / vb[2], h / vb[3]
    par = el.get("preserveAspectRatio") or "xMidYMid meet"
    dx = dy = 0
    if "none" not in par:
        s = min(sx, sy)
        fx = {"xMin": 0, "xMid": .5, "xMax": 1}[par[:4]]
        fy = {"YMin": 0, "YMid": .5, "YMax": 1}[par[4:8]]
        dx, dy = (w - vb[2] * s) * fx, (h - vb[3] * s) * fy
        sx = sy = s
    return (sx, 0, 0, sy, x + dx - vb[0] * sx, y + dy - vb[1] * sy)


LETTERS = os.path.join(ROOT, "site-src", "app", "js", "letters.js")
_letters = {}


def letters():
    """the width of every letter in the booklets' type (thousandths of its size, by weight), measured by build_app.py:
    {"600": {"a": 547, ...}}. The reader uses the same table to keep words to their printed width on another device."""
    if not _letters and os.path.exists(LETTERS):
        t = open(LETTERS, encoding="utf-8").read()
        _letters.update(json.loads(t[t.index("export default ") + 15:].rstrip().rstrip(";")))
    return _letters


def words_width(words, size, weight="400"):
    w = {"normal": "400", "bold": "700"}.get(str(weight), str(weight))
    t = letters().get(w) or letters().get("600") or {}
    return sum(t.get(c, 560) for c in words) * size / 1000


def scale_of(m):
    return math.sqrt(abs(m[0] * m[3] - m[1] * m[2]))


def tf_str(m):
    if m == ID:
        return ""
    if m[1] == m[2] == 0 and m[0] == m[3] == 1:
        return f"translate({num(m[4])} {num(m[5])})"
    return "matrix(" + " ".join(num(v, 4) for v in m[:4]) + " " + num(m[4]) + " " + num(m[5]) + ")"


def near_colour(a, b):
    a, b = a or "", b or ""
    return len(a) == len(b) == 7 and all(abs(int(a[i:i + 2], 16) - int(b[i:i + 2], 16)) <= 10 for i in (1, 3, 5))


def slim_path(d, q, slivers=False):
    """fewer points: a straight-line path is snapped to the grid q and repeated or collinear points go"""
    if not re.fullmatch(r"[MLZ\d\s,.\-]*", d):
        return d
    dec = max(0, min(4, math.ceil(-math.log10(q) - 1e-9))) if q < 1 else 0
    q = next(s * 10 ** -dec for s in (5, 2, 1) if s * 10 ** -dec <= q * 1.0001)   # a decimal step: no rounding drift
    out = []
    for sub in d.split("M")[1:]:
        z = "Z" in sub
        n = [float(x) for x in NUM.findall(sub)]
        pts = []
        for x, y in zip(n[::2], n[1::2]):
            p = (round(x / q), round(y / q))
            if pts and pts[-1] == p:
                continue
            while len(pts) >= 2:
                a, b = pts[-2], pts[-1]
                if ((b[0] - a[0]) * (p[1] - a[1]) == (b[1] - a[1]) * (p[0] - a[0])
                        and (b[0] - a[0]) * (p[0] - b[0]) >= 0 and (b[1] - a[1]) * (p[1] - b[1]) >= 0):
                    pts.pop()
                else:
                    break
            pts.append(p)
        if z and len(pts) > 1 and pts[0] == pts[-1]:
            pts.pop()
        if len(pts) < (3 if z else 2):
            continue
        if slivers and z and len(pts) < 8 and max(max(c) - min(c) for c in zip(*pts)) <= 2:
            continue          # a sliver under two grid steps (about a screen pixel): its neighbours' outlines cover it
        s = f"M{num(pts[0][0] * q, dec)}{'' if pts[0][1] < 0 else ' '}{num(pts[0][1] * q, dec)}l"
        (px, py), first = pts[0], True
        for x, y in pts[1:]:
            a, b = num((x - px) * q, dec), num((y - py) * q, dec)
            s += ("" if first or a[0] == "-" else " ") + a + ("" if b[0] == "-" else " ") + b
            first, px, py = False, x, y
        out.append(s + ("z" if z else ""))
    return "".join(out)


CMD = re.compile(r"([MmLlHhVvCcSsQqTtAaZz])|(-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?)")
ARGS = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7, Z=0)


def rings(d):
    """a path as lists of points (curves in eight pieces, an arc through its bulge): good enough to see what it covers"""
    out, cur, x, y, sx, sy, cmd, nums, last = [], [], 0.0, 0.0, 0.0, 0.0, None, [], None
    toks = [(a, b) for a, b in CMD.findall(d)] + [("Z0", "")]

    def run(c, n):
        nonlocal cur, x, y, sx, sy, last
        rel, k = c.islower(), c.upper()
        ox, oy = (x, y) if rel else (0.0, 0.0)
        if k == "Z":
            if cur:
                cur.append((sx, sy))
            x, y = sx, sy
        elif k == "M":
            if len(cur) > 1:
                out.append(cur)
            x, y = ox + n[0], oy + n[1]
            sx, sy, cur = x, y, [(x, y)]
        elif k in "LT":
            x, y = ox + n[0], oy + n[1]
            cur.append((x, y))
        elif k == "H":
            x = ox + n[0]
            cur.append((x, y))
        elif k == "V":
            y = oy + n[0]
            cur.append((x, y))
        elif k in "CSQ":
            p = [(ox + n[i], oy + n[i + 1]) for i in range(0, len(n), 2)]
            if k == "S":
                p = [(2 * x - last[0], 2 * y - last[1]) if last else (x, y)] + p
            q = [(x, y)] + p
            for i in range(1, 9):
                t, r = i / 8, q
                while len(r) > 1:
                    r = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(r, r[1:])]
                cur.append(r[0])
            last = p[-2]
            x, y = p[-1]
            return
        elif k == "A":
            ex, ey = ox + n[5], oy + n[6]
            r, dx, dy = max(n[0], n[1]), ex - x, ey - y
            c2 = math.hypot(dx, dy) / 2
            r = max(r, c2)
            if c2 > 1e-6:
                h = r + (1 if n[3] else -1) * math.sqrt(max(0, r * r - c2 * c2))
                sgn = 1 if n[4] else -1
                cur.append(((x + ex) / 2 + sgn * dy / (2 * c2) * h, (y + ey) / 2 - sgn * dx / (2 * c2) * h))
            x, y = ex, ey
            cur.append((x, y))
        last = None
    for a, b in toks:
        if b:
            nums.append(float(b))
        if a or (cmd and ARGS.get(cmd.upper(), 0) and len(nums) == ARGS[cmd.upper()]):
            if cmd and (cmd.upper() == "Z" or len(nums) == ARGS[cmd.upper()]) and (nums or cmd.upper() == "Z"):
                run(cmd, nums)
                nums = []
                cmd = {"M": "L", "m": "l"}.get(cmd, None if cmd in "Zz" else cmd)
            if a:
                cmd, nums = (None if a == "Z0" else a), []
    if len(cur) > 1:
        out.append(cur)
    return out


def shapes(el, m, inh, symbols, depth=0):
    """what el paints: [(rings, fill?, half stroke width)] in the picture's own units"""
    t = tag(el)
    if t in ("", "title", "desc", "defs", "symbol", "clipPath", "text", "style"):
        return
    look = {**inh, **{a: el.get(a) for a in ("fill", "stroke", "stroke-width", "opacity", "fill-opacity") if el.get(a)}}
    if el.get("visibility") == "hidden" or float(look.get("opacity") or 1) < .5 or float(look.get("fill-opacity") or 1) < .5:
        return
    if t in ("g", "a", "svg"):
        k = mul(m, nested_tf(el)) if t == "svg" else mul(m, parse_tf(el.get("transform")))
        for c in el:
            yield from shapes(c, k, look, symbols, depth)
        return
    m = mul(m, parse_tf(el.get("transform")))
    if t == "use":
        ref = next((v[1:] for a, v in el.attrib.items() if a.endswith("href")), "")
        if ref in symbols and depth < 4:
            sy = symbols[ref]
            box = etree.Element("svg", {k: el.get(k, "0") for k in ("x", "y", "width", "height")}, viewBox=sy.get("viewBox") or "")
            k = mul(m, nested_tf(box))
            for c in sy:
                yield from shapes(c, k, look, symbols, depth + 1)
        return
    f = lambda a: fl(el.get(a))
    if t == "rect":
        x, y, w, h = f("x"), f("y"), f("width"), f("height")
        rs = [[(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]]
    elif t in ("circle", "ellipse"):
        rx, ry = (f("r"), f("r")) if t == "circle" else (f("rx"), f("ry"))
        rs = [[(f("cx") + rx * math.cos(i * math.pi / 12), f("cy") + ry * math.sin(i * math.pi / 12)) for i in range(25)]]
    elif t == "line":
        rs = [[(f("x1"), f("y1")), (f("x2"), f("y2"))]]
    elif t in ("polygon", "polyline"):
        n = [float(v) for v in NUM.findall(el.get("points") or "")]
        rs = [list(zip(n[::2], n[1::2]))]
    elif t == "path":
        rs = rings(el.get("d") or "")
    else:
        return
    fill = t != "line" and (look.get("fill") or "#000") != "none"
    sw = fl(look.get("stroke-width"), 1.0) * scale_of(m) / 2 if (look.get("stroke") or "none") != "none" else 0
    if fill or sw:
        yield [[(m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]) for x, y in r] for r in rs], fill, sw


def covers(shape, pts):
    """does this shape paint over one of the points?"""
    rs, fill, sw = shape
    xs = [x for r in rs for x, _ in r]
    ys = [y for r in rs for _, y in r]
    if not xs:
        return False
    x0, x1, y0, y1 = min(xs) - sw, max(xs) + sw, min(ys) - sw, max(ys) + sw
    for x, y in pts:
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            continue
        inside = False
        for r in rs:
            for (ax, ay), (bx, by) in zip(r, r[1:] + r[:1] if fill else r[1:]):
                if fill and (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
                    inside = not inside
                if sw:
                    dx, dy = bx - ax, by - ay
                    q = dx * dx + dy * dy
                    t = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / q)) if q else 0
                    if math.hypot(ax + t * dx - x, ay + t * dy - y) <= sw:
                        return True
        if inside:
            return True
    return False


def text_points(el, m, inh):
    """points over the words of a <text>: where the letters are, roughly"""
    m = mul(m, parse_tf(el.get("transform")))
    out, lines = [], []
    size = fl(el.get("font-size") or inh.get("font-size"), 4.0)
    anchor = el.get("text-anchor") or inh.get("text-anchor") or "start"
    x, y = fl(el.get("x")), fl(el.get("y"))
    lines.append((x, y, el.text or ""))
    for sp in el.iter(f"{{{SVG}}}tspan"):
        if sp.get("x") or sp.get("y") or sp.get("dy"):
            x, y = fl(sp.get("x"), x), fl(sp.get("y"), y) + fl(sp.get("dy"))
            lines.append((x, y, "".join(sp.itertext())))
        else:
            lines[-1] = (*lines[-1][:2], lines[-1][2] + "".join(sp.itertext()))
    for x, y, words in lines:
        words = words.strip()
        if not words:
            continue
        w = len(words) * size * .55
        x -= {"middle": w / 2, "end": w}.get(anchor, 0)
        n = max(3, min(12, len(words) * 2))
        out += [(x + w * (i + .5) / n, y - size * k) for i in range(n) for k in (.12, .36, .6)]
    return [(m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]) for x, y in out]


_syms = {}


def symbol_tree():
    if not _syms:
        for k, v in render.symbols().items():
            if k != "__defs__":
                _syms[k] = etree.fromstring(f'<x xmlns="{SVG}" xmlns:xlink="{XL}">{v}</x>')[0]
    return _syms


def hidden_words(root):
    """the <text> elements that something drawn later covers in part: they stay in the drawing, in their place in the
    order of drawing (a sound word behind a speech bubble, a question mark behind an arrow)"""
    todo, stay = [], set()

    def go(el, m, inh):
        for ch in el:
            t = tag(ch)
            if t in ("", "defs", "symbol", "clipPath", "title", "desc"):
                continue
            if t == "text":
                todo.append((ch, text_points(ch, m, inh)))
                continue
            if t in ("g", "svg", "a") and next(ch.iter(f"{{{SVG}}}text"), None) is not None:
                look = {**inh, **{a: ch.get(a) for a in INHERIT + ("opacity",) if ch.get(a)}}
                go(ch, mul(m, nested_tf(ch)) if t == "svg" else mul(m, parse_tf(ch.get("transform"))), look)
                continue
            if any(e not in stay for e, _ in todo):
                for sh in shapes(ch, m, inh, symbol_tree()):
                    for e, pts in todo:
                        if e not in stay and covers(sh, pts):
                            stay.add(e)
    go(root, ID, {a: root.get(a) for a in INHERIT if root.get(a)})
    return stay


def _boxes(t, m):
    """[(left, right)] of the lines of a text that runs level, in the picture's units; else []"""
    if abs(m[1]) > 1e-3 or m[0] <= 0 or next(t.iter(f"{{{SVG}}}textPath"), None) is not None:
        return []
    size, weight, anchor = fl(t.get("font-size"), 4.0), t.get("font-weight") or "400", t.get("text-anchor") or "start"
    lines = [[fl(t.get("x")), words_width((t.text or "").strip("\n"), size, weight)]]
    for sp in t.iter(f"{{{SVG}}}tspan"):
        w = words_width("".join(sp.itertext()), fl(sp.get("font-size"), size), sp.get("font-weight") or weight)
        if sp.get("x"):
            lines.append([fl(sp.get("x")), w])
        else:
            lines[-1][1] += w
    out = []
    for x, w in lines:
        if w:
            x0 = x - {"middle": w / 2, "end": w}.get(anchor, 0)
            out.append((m[0] * x0 + m[4], m[0] * (x0 + w) + m[4]))
    return out


def overshoot(fig):
    """(left, right): how far the words of a picture reach over its sides, with a little air. In the booklet the frame of
    a drawing is wider than the drawing and such words are whole; words above or below the edge are cut there as well"""
    x0, x1, left, right = fig.vb[0], fig.vb[0] + fig.vb[2], 0.0, 0.0
    for t in fig.every:
        for a, b in t["boxes"]:
            if b > x1 - .05 and a < x1:
                right = max(right, b - x1 + .06 * (b - a) + .3)
            if a < x0 - .05 and b > x0:
                left = max(left, x0 - a + .06 * (b - a) + .3)
    return left, right


def phrases(texts):
    """labels set in two or three lines become one phrase: same column, one line under the other"""
    out, last = [], None
    for t in texts:
        if last and t["a"] == last["a"] and abs(t["x"] - last["x"]) < .7 and .5 * t["mm"] < t["y"] - last["y"] <= 1.45 * max(t["mm"], last["mm"]):
            w = out[-1]
            out[-1] = w[:-1] + t["s"] if w.endswith("-") and t["s"][:1].islower() else w + " " + t["s"]
        else:
            out.append(t["s"])
        last = t
    return out


def _text_markup(el, m, inh, texts):
    """one <text> as compact markup under its full transform"""
    refs, home = [], el.getroottree()
    t = copy.deepcopy(el)
    t.tail = None
    own = parse_tf(t.attrib.pop("transform", ""))
    m = mul(m, own)
    for k, v in inh.items():
        if t.get(k) is None:
            t.set(k, v)
    size = fl(t.get("font-size"), 4.0)
    sizes = [size]
    for e in t.iter():
        if (e.get("font-family") or "").startswith("Avenir Next"):
            del e.attrib["font-family"]
        for a, v in list(e.attrib.items()):
            if a.endswith("href") and v.startswith("#"):      # a text on a path: its path comes with it
                refs.append(v[1:])
        if e is not t and e.get("font-size"):
            sizes.append(fl(e.get("font-size")))
        for k in ("x", "y", "font-size"):
            if e.get(k) and re.fullmatch(r"[\d.\-]+", e.get(k)):
                e.set(k, num(float(e.get(k))))
    k = scale_of(m)
    words = (t.text or "") + "".join((" " if e.get("x") else "") + "".join(e.itertext()) + (e.tail or "") for e in t)      # a new line is a new word
    if words.strip():
        texts.append(dict(s=re.sub(r"\s+", " ", words).strip(), mm=min(sizes) * k, a=t.get("text-anchor") or "start", boxes=_boxes(t, m), turned=m[0] < 0 and m[3] < 0,
                          x=m[0] * fl(t.get("x")) + m[2] * fl(t.get("y")) + m[4],
                          y=m[1] * fl(t.get("x")) + m[3] * fl(t.get("y")) + m[5]))
    tf = tf_str(m)
    if tf:
        t.set("transform", tf)
    s = etree.tostring(t, encoding="unicode")
    for r in refs:
        p = home.xpath("//*[@id=$i]", i=r)[0]
        s = f'<path id="{r}" d="{p.get("d")}" fill="none"' + (f' transform="{tf}"' if tf else "") + "/>" + s
    return re.sub(r'\sxmlns(:\w+)?="[^"]*"', "", s)


class Figure:
    """split(path) of one SVG file, or of one comic panel (box=(x, y, w, h))"""

    def __init__(self, root, vb, title):
        self.root, self.vb, self.title = root, vb, title
        self.overlay, self.texts, self.ticks = [], [], []
        self.every = []                            # all words in the order of drawing
        self.stay, self.inside = set(), []         # words covered in part by the drawing: they stay in it

    @property
    def min_mm(self):
        return min((t["mm"] for t in self.texts), default=0)


_cache = {}
TAG = re.compile(r"""<\w(?:[^"'<>]|"[^"]*"|'[^']*')*>""")
BARE = re.compile(r"""((?:"[^"]*"|'[^']*'|[^"'])*?\s[\w:-]+=)([^\s"'<>=]+)""")      # name=value without quotes, never inside a quoted value


def load(path):
    if path not in _cache:
        if len(_cache) > 40:
            _cache.clear()
        used = set()
        txt = render.inline_svg(path, used)
        parse = lambda s: etree.fromstring(s.encode("utf-8"), etree.XMLParser(huge_tree=True, remove_comments=True))
        try:
            _cache[path] = (parse(txt), used)
        except etree.XMLSyntaxError:         # a judged picture may hold an attribute without quotes: right in the booklet's HTML, not in XML
            _cache[path] = (parse(TAG.sub(lambda m: BARE.sub(r'\1"\2"', m.group(0)), txt)), used)
    root, used = _cache[path]
    return copy.deepcopy(root), used


def _walk(el, m, inh, fig, q, top_scale=1.0):
    prev = None
    for ch in list(el):
        t = tag(ch)
        if t in ("title", "desc", ""):
            el.remove(ch)
            continue
        if t in ("defs", "symbol"):
            continue
        if t == "text" and fl(ch.get("font-size") or inh.get("font-size"), 4.0) * scale_of(mul(m, parse_tf(ch.get("transform")))) < 1.2:
            continue          # a word inside a miniature (a picture within a round portrait): part of the drawing
        if t == "text" and ch in fig.stay:
            had = len(fig.texts)
            _text_markup(ch, m, inh, fig.texts)       # its words count, its picture stays where it is
            if len(fig.texts) > had:
                fig.inside.append(fig.texts.pop())
                fig.every.append(fig.inside[-1])
            for a, v in inh.items():
                if a == "font-family" and not ch.get(a):
                    ch.set(a, v)
            continue
        if t == "text":
            had = len(fig.texts)
            fig.overlay.append(_text_markup(ch, m, inh, fig.texts))
            fig.every += fig.texts[had:]
            tail = ch.tail
            el.remove(ch)
            continue
        cm = mul(m, nested_tf(ch)) if t == "svg" else mul(m, parse_tf(ch.get("transform")))
        k = scale_of(cm)
        if t == "path" and ch.get("d"):
            c = ch.get("fill")
            beside = c == ch.get("stroke") and any(n is not None and tag(n) == "path" and near_colour(c, n.get("fill")) for n in (prev, ch.getnext()))
            prev = ch
            d = slim_path(ch.get("d"), q / max(k, 1e-6), beside)
            if not d:
                el.remove(ch)
                continue
            ch.set("d", d)
        if t == "rect" and abs(cm[1]) < 1e-6:
            w, h = fl(ch.get("width")) * k, fl(ch.get("height")) * k
            if (3.2 <= w <= 9.5 and abs(w - h) < 0.05 and ch.get("stroke") not in (None, "none")
                    and (ch.get("fill") or "").lower() in ("#ffffff", "#fff", "none", "white") and fl(ch.get("rx")) <= 1.6):
                fig.ticks.append([round(cm[4] + cm[0] * fl(ch.get("x")), 2), round(cm[5] + cm[3] * fl(ch.get("y")), 2),
                                  round(w, 2), round(h, 2)])
        if t in ("g", "svg", "a"):
            ni = dict(inh)
            ni.update({a: ch.get(a) for a in INHERIT if ch.get(a)})
            _walk(ch, cm, ni, fig, q)
            if len(ch) == 0:
                el.remove(ch)
    return fig


RUN = ("fill", "stroke", "stroke-width", "stroke-linejoin", "stroke-linecap", "fill-rule")


def _one_ring(d):
    """a path that is one closed straight-line ring, wound clockwise; else None"""
    m = re.fullmatch(r"M(-?[\d.]+) ?(-?[\d.]+)l([-\d. ]+)z", d or "")
    if not m:
        return None
    n = [float(v) for v in NUM.findall(m.group(3))]
    x, y = float(m.group(1)), float(m.group(2))
    pts = [(x, y)]
    for dx, dy in zip(n[::2], n[1::2]):
        x, y = x + dx, y + dy
        pts.append((x, y))
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
    if area >= 0:
        return d
    pts = [pts[0]] + pts[:0:-1]
    s = f"M{num(pts[0][0], 4)} {num(pts[0][1], 4)}l"
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        dx, dy = num(b[0] - a[0], 4), num(b[1] - a[1], 4)
        s += ("" if i == 0 or dx[0] == "-" else " ") + dx + ("" if dy[0] == "-" else " ") + dy
    return s + "z"


DEFAULTS = {"fill": "#000", "stroke": "none", "stroke-width": "1", "stroke-linejoin": "miter", "stroke-linecap": "butt", "fill-rule": "nonzero"}


def _group_runs(el, inherited=frozenset()):
    """the attributes that a run of sibling paths shares move to one <g> round them (same drawing, fewer bytes)"""
    for ch in list(el):
        if tag(ch) in ("g", "svg", "a"):
            _group_runs(ch, inherited | {a for a in RUN if ch.get(a)})
    kids, i = list(el), 0
    while i < len(kids):
        if tag(kids[i]) != "path":
            i += 1
            continue
        j = i
        while j < len(kids) and tag(kids[j]) == "path":
            j += 1
        run = kids[i:j]
        i = j
        if len(run) < 6:
            continue
        for p in run:
            f = p.get("fill")
            if f and f == p.get("stroke") and re.fullmatch(r"#[0-9a-fA-F]{6}", f):     # the shades of a CAD face: steps
                c = "#" + "".join(f"{min(255, round(int(f[n:n + 2], 16) / 3) * 3):02x}" for n in (1, 3, 5))   # of 3 in 255
                p.set("fill", c)
                p.set("stroke", c)
        g = etree.Element(f"{{{SVG}}}g")
        for a in RUN:
            vals = [p.get(a) for p in run]
            best = max(sorted({v for v in vals if v is not None}, key=str), key=vals.count, default=None)
            if best is None or vals.count(best) < 4 or (vals.count(None) and a in inherited):
                continue
            g.set(a, best)
            for p in run:
                if p.get(a) == best:
                    del p.attrib[a]
                elif p.get(a) is None:
                    p.set(a, DEFAULTS[a])
        el.insert(el.index(run[0]), g)
        for p in run:
            g.append(p)
        # fill and stroke of one shaded face are the same colour: runs of the same colour share a group
        k = 0
        while k < len(run):
            m = k
            key = (run[k].get("fill"), run[k].get("stroke"))
            while m < len(run) and (run[m].get("fill"), run[m].get("stroke")) == key:
                m += 1
            if m - k >= 2 and all(key):
                h = etree.Element(f"{{{SVG}}}g")
                g.insert(g.index(run[k]), h)
                for a, v in zip(("fill", "stroke"), key):
                    if v:
                        h.set(a, v)
                last = None
                for p in run[k:m]:
                    for a in ("fill", "stroke"):
                        p.attrib.pop(a, None)
                    one = _one_ring(p.get("d")) if set(p.attrib) == {"d"} and key[0] == key[1] else None
                    if one and last is not None:       # single faces of one colour: one path, all wound the same way
                        last.set("d", last.get("d") + one)
                        g.remove(p)
                        continue
                    h.append(p)
                    last = p if one else None
                    if one:
                        p.set("d", one)
                        p.set("fill-rule", "nonzero")
            k = m


def _symbol(s):
    """a cast or room symbol without its title and without the outlines that only the colouring pages show"""
    s = re.sub(r"<title>.*?</title>", "", s, flags=re.S)
    s = re.sub(r'<(\w+) visibility="hidden" data-lineart="show"[^>]*/>', "", s)
    d = etree.fromstring(f'<x xmlns="{SVG}" xmlns:xlink="{XL}">{s}</x>')
    _group_runs(d[0])
    for g in d.iter(f"{{{SVG}}}g"):
        _lines(g)
    return re.sub(r'\sxmlns(:\w+)?="[^"]*"', "", etree.tostring(d[0], encoding="unicode"))


def _lines(g):
    """a run of <line> elements of one look becomes one path (tiles and boards of the room pictures)"""
    kids, i = list(g), 0
    while i < len(kids):
        look = lambda e: tuple(sorted((k, v) for k, v in e.attrib.items() if k not in ("x1", "y1", "x2", "y2")))
        j = i
        while j < len(kids) and tag(kids[j]) == "line" and look(kids[j]) == look(kids[i]):
            j += 1
        if j - i >= 3 and not any(k == "opacity" or k == "transform" for k, _ in look(kids[i])):
            p = etree.Element(f"{{{SVG}}}path", dict(look(kids[i])))
            p.set("d", "".join(f"M{e.get('x1')} {e.get('y1')}L{e.get('x2')} {e.get('y2')}" for e in kids[i:j]))
            g.insert(g.index(kids[i]), p)
            for e in kids[i:j]:
                g.remove(e)
        i = max(j, i + 1)


LOOK = re.compile(r'((?: (?:fill|stroke|stroke-width|stroke-linejoin|stroke-linecap|fill-rule)="[^"()]*")+)(?=[ />])')


def _classes(s):
    """a look (fill, stroke ...) that many elements share is written once, as a class of the file's own <style>.
    The attributes of one element move together, so nothing can win over them that did not before."""
    if " class=" in s or " style=" in s or "<style" in s:
        return s
    n = {}
    head, body = s.split(">", 1)
    for m in LOOK.finditer(body):
        n[m.group(1)] = n.get(m.group(1), 0) + 1
    names, css = {}, []
    for look, k in sorted(n.items(), key=lambda t: (-t[1] * len(t[0]), t[0])):
        c = ""
        i = len(names)
        while True:
            c = "abcdefghijklmnopqrstuvwxyz"[i % 26] + c
            i = i // 26 - 1
            if i < 0:
                break
        cost = len(look) + len(c) + 4
        if k * (len(look) - len(c) - 9) <= cost:
            continue
        names[look] = c
        css.append(f".{c}{{" + ";".join(f"{a}:{v}" for a, v in re.findall(r'([\w-]+)="([^"]*)"', look)) + "}")
    if not names:
        return s

    def put(m):
        c = names.get(m.group(1))
        return f' class="{c}"' if c else m.group(1)
    # an element whose looks stand apart in the tag (another attribute between them) would get two classes: leave the second
    body = re.sub(r"<[^>]+>", lambda t: LOOK.sub(put, t.group(0), count=1), body)
    return head + "><style>" + "".join(css) + "</style>" + body


def _finish(fig, root, used, vb):
    _group_runs(root)
    symbols = [s for s in used]
    fig.vb = vb
    if used:
        body = etree.tostring(root, encoding="unicode")
        need = {s for s in symbols if f'"#{s}"' in body}
        seen, queue, parts = set(), sorted(need), []
        syms = render.symbols()
        while queue:
            s = queue.pop(0)
            if s in seen or s not in syms:
                continue
            seen.add(s)
            parts.append(_symbol(syms[s]))
            queue += re.findall(r'href="#([^"]+)"', syms[s])
        if parts:
            d = etree.fromstring(f'<defs xmlns="{SVG}" xmlns:xlink="{XL}">{"".join(parts)}</defs>')
            root.insert(0, d)
    new = etree.Element(f"{{{SVG}}}svg", nsmap={None: SVG, "xlink": XL})
    new.set("viewBox", " ".join(num(v) for v in vb))
    new.set("width", num(vb[2] * 10))      # intrinsic size for <img> and for a canvas: 10 px per mm
    new.set("height", num(vb[3] * 10))
    for c in list(root):
        new.append(c)
    s = etree.tostring(new, encoding="unicode")
    s = re.sub(r'\s+aria-label="[^"]*"|\s+role="img"', "", s)
    s = re.sub(r"(?<=[\"\s,(\-])0\.(?=\d)", ".", s) if False else s
    s = re.sub(r'(\d+\.\d*?)0+(?=[" ,])', lambda m: m.group(1).rstrip("."), s)
    if "xlink:" not in s.split(">", 1)[1]:
        s = s.replace(f' xmlns:xlink="{XL}"', "", 1)
    s = _classes(s)
    lost = set(re.findall(r"(?:url\(#|href=\"#)([^)\"]+)", s)) - set(re.findall(r'\bid="([^"]+)"', s))
    if lost:
        raise ValueError(f"a drawing refers to {sorted(lost)}, which it does not hold")
    # clip ids are unique per file already; the picture is an <img>, so no id leaves it
    fig.base = s
    fig.name = hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]
    return fig


def figure(path, width_px=1500, margin=(0, 0)):
    """margin: (left, right) in the picture's units, the same in every language (build_app.py margins.json)"""
    root, used = load(path)
    vb = [float(v) for v in NUM.findall(root.get("viewBox"))]
    title = root.findtext(f"{{{SVG}}}title") or root.get("aria-label") or ""
    fig = Figure(root, vb, title.strip())
    q = vb[2] / width_px
    inh = {a: root.get(a) for a in INHERIT if root.get(a)}
    fig.stay = hidden_words(root)
    _walk(root, ID, inh, fig, q)
    if any(margin):
        vb = [round(vb[0] - margin[0], 2), vb[1], round(vb[2] + margin[0] + margin[1], 2), vb[3]]
    return _finish(fig, root, used, vb)


def panels(path, width_px=1400):
    """the panels of a comic story page, in reading order: [(Figure, description)]"""
    root, used = load(path)
    title = (root.findtext(f"{{{SVG}}}title") or "").strip()
    desc = {int(n): t.strip() for n, t in re.findall(r"Panel (\d+)\.\s(.*?)(?=\nPanel \d+\.|\Z)", title, re.S)}
    out = []
    for g in [c for c in root if tag(c) == "g"]:
        r = g[0][0] if len(g) and tag(g[0]) == "clipPath" else None
        if r is None:
            return []
        x, y = parse_tf(g.get("transform"))[4:]
        w, h = fl(r.get("width")), fl(r.get("height"))
        sub = etree.Element(f"{{{SVG}}}svg", nsmap={None: SVG, "xlink": XL})
        g.set("transform", "translate(0 0)")
        del g.attrib["transform"]
        inside = set(g.iter(f"{{{SVG}}}defs"))
        for df in root.iter(f"{{{SVG}}}defs"):
            if df not in inside:                       # patterns that the page defines once, in whichever panel
                sub.append(copy.deepcopy(df))
        sub.append(copy.deepcopy(g))
        fig = Figure(sub, None, "")
        fig.stay = hidden_words(sub)
        _walk(sub, ID, {}, fig, w / width_px)
        _finish(fig, sub, used, [-0.6, -0.6, w + 1.2, h + 1.2])
        out.append((y, x, fig))
    nums = sorted(desc)
    out.sort(key=lambda t: (round(t[0]), t[1]))
    if len(nums) != len(out):
        raise ValueError(f"{path}: {len(out)} panels drawn, {len(nums)} described")
    return [(n, f, desc[n]) for n, (_, _, f) in zip(nums, out)]
