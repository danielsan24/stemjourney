#!/usr/bin/env python3
"""Compose story panels from the asset library (bible §7: panels are <use> + transform, never redrawn).

    from panel import Panel
    p = Panel(170, 70, bg="room")                 # mm; bg: room | kitchen | outdoor | sky | plain
    p.use("teo-point", x=10, y=8, h=60)           # symbol id, top-left, height in mm (width from viewBox)
    p.use("coil-question", x=120, y=48, h=18, flip=True)
    p.bubble("Mine's heavier!", x=40, y=4, w=46, tail=(30, 22))
    p.raw('<circle .../>')                        # simple props drawn inline (shapes only)
    p.save("content/MS-1/illustrations/hook.svg")
Speech bubbles: white, Ink outline, Ink tail; text 4.2 mm cap (≈ 12 pt at print size).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stable_id import stable_id  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "design", "style", "assets.svg")
INK, PAPER, MIST = "#1f2328", "#ffffff", "#59636e"
BG = {"room": ("#f4efe6", "#e6dccb"), "kitchen": ("#eef5ef", "#d8e8db"), "outdoor": ("#e9f2fb", "#cfe3c8"),
      "sky": ("#e3ecf8", "#c9d9ef"), "plain": ("#ffffff", "#ffffff"), "stair": ("#efeaf5", "#ddd3ea")}
_vb = None


def viewboxes():
    global _vb
    if _vb is None:
        txt = open(ASSETS, encoding="utf-8").read()
        _vb = {m.group(1): tuple(float(v) for v in m.group(2).split())
               for m in re.finditer(r'<symbol id="([^"]+)" viewBox="([^"]+)"', txt)}
    return _vb


class Panel:
    def __init__(self, w, h, bg="room", radius=3.0, floor=0.22):
        self.w, self.h, self.items, self.bg, self.r, self.floor = w, h, [], bg, radius, floor

    def use(self, sid, x, y, h, flip=False):
        vb = viewboxes()[sid]
        w = h * vb[2] / vb[3]
        self.items.append(("use", sid, x, y, w, h, flip))
        return w

    def raw(self, svg):
        self.items.append(("raw", svg))

    def bubble(self, text, x, y, w, tail, size=4.2, lines=None):
        words, lines_ = text.split(), []
        cur = ""
        maxc = max(8, int(w / (size * 0.52)))
        for wd in words:
            if len(cur) + len(wd) + 1 > maxc and cur:
                lines_.append(cur); cur = wd
            else:
                cur = (cur + " " + wd).strip()
        lines_.append(cur)
        lines_ = lines or lines_
        h = len(lines_) * size * 1.25 + size * 0.9
        self.items.append(("bubble", lines_, x, y, w, h, tail, size))

    def label(self, text, x, y, size=4.0, weight=700, color=INK, anchor="start"):
        self.items.append(("raw", f'<text x="{x}" y="{y}" font-family="Avenir Next, Helvetica, Arial, sans-serif" '
                                  f'font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">'
                                  f'{html.escape(text)}</text>'))

    def save(self, out):
        rel = os.path.relpath(ASSETS, os.path.dirname(os.path.abspath(out))).replace(os.sep, "/")
        # unique clip id per panel file: booklets inline many panels into one HTML page
        cid = stable_id("pc-", out, 10)
        wall, floor = BG[self.bg]
        b = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}mm" height="{self.h}mm">',
             f'<defs><clipPath id="{cid}"><rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="{self.r}"/></clipPath></defs>',
             f'<g clip-path="url(#{cid})"><rect x="0" y="0" width="{self.w}" height="{self.h}" fill="{wall}"/>',
             f'<rect x="0" y="{self.h * (1 - self.floor):.2f}" width="{self.w}" height="{self.h * self.floor:.2f}" fill="{floor}"/>']
        for it in self.items:
            if it[0] == "use":
                _, sid, x, y, w, h, flip = it
                tf = f' transform="translate({2 * x + w:.2f},0) scale(-1,1)"' if flip else ""
                b.append(f'<use href="{rel}#{sid}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}"{tf}/>')
            elif it[0] == "raw":
                b.append(it[1])
            else:
                _, lines, x, y, w, h, (tx, ty), size = it
                cx = x + w / 2
                bx = min(max(tx, x + 4), x + w - 4)
                below = ty > y + h / 2
                by = y + h if below else y
                # always give the tail a visible length, pointing away from the bubble
                ty = max(ty, y + h + 4) if below else min(ty, y - 4)
                b.append(f'<path d="M{bx - 3:.2f},{by:.2f} L{tx:.2f},{ty:.2f} L{bx + 3:.2f},{by:.2f} Z" fill="{PAPER}" '
                         f'stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>')
                b.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{min(h / 2, 5):.2f}" '
                         f'fill="{PAPER}" stroke="{INK}" stroke-width="0.6"/>')
                b.append(f'<path d="M{bx - 2.6:.2f},{by:.2f} L{bx + 2.6:.2f},{by:.2f}" stroke="{PAPER}" stroke-width="1.2"/>')
                for i, ln in enumerate(lines):
                    b.append(f'<text x="{cx:.2f}" y="{y + size * 1.1 + i * size * 1.25:.2f}" text-anchor="middle" '
                             f'font-family="Avenir Next, Helvetica, Arial, sans-serif" font-size="{size}" '
                             f'font-weight="600" fill="{INK}">{html.escape(ln)}</text>')
        b.append(f'</g><rect x="0.5" y="0.5" width="{self.w - 1}" height="{self.h - 1}" rx="{self.r}" fill="none" '
                 f'stroke="{INK}" stroke-width="0.6"/></svg>')
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        open(out, "w", encoding="utf-8").write("".join(b))
        return out


def foil_ball(cx, cy, r):
    """A crumpled foil ball drawn from simple shapes (no asset needed)."""
    import math
    pts = []
    for i in range(14):
        a = i / 14 * 2 * math.pi
        rr = r * (0.88 + 0.12 * ((i * 7) % 3) / 2)
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    creases = "".join(f'<path d="M{cx + r * 0.2 * k:.2f},{cy - r * 0.5:.2f} l{r * 0.25:.2f},{r * 0.35:.2f} l{-r * 0.15:.2f},{r * 0.3:.2f}" '
                      f'fill="none" stroke="{MIST}" stroke-width="0.4"/>' for k in (-2, 0, 2))
    return (f'<polygon points="{" ".join(pts)}" fill="#d9dde2" stroke="{INK}" stroke-width="0.6" stroke-linejoin="round"/>'
            + creases + f'<circle cx="{cx - r * 0.35:.2f}" cy="{cy - r * 0.35:.2f}" r="{r * 0.15:.2f}" fill="#ffffff"/>')


def teaspoon(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="4" ry="5.5" fill="#c9ced4" stroke="{INK}" stroke-width="0.6"/>'
            f'<rect x="-0.9" y="5" width="1.8" height="15" rx="0.9" fill="#c9ced4" stroke="{INK}" stroke-width="0.6"/></g>')


def hand_whisk(wx, wy, s=1.0):
    """Grandma's hand whisk (handle, big gear wheel, crank, two beaters): simple shapes, reused across episodes."""
    return (f'<g transform="translate({wx},{wy}) scale({s})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
            f'<rect x="-2.5" y="0" width="5" height="11" rx="2" fill="#2e8b57"/>'
            f'<circle cx="0" cy="18" r="7" fill="#e0a100"/><circle cx="0" cy="18" r="1.6" fill="#ffffff"/>'
            + "".join(f'<circle cx="{7.6 * __import__("math").cos(a / 10 * 6.283):.2f}" cy="{18 + 7.6 * __import__("math").sin(a / 10 * 6.283):.2f}" r="0.9" fill="#e0a100"/>' for a in range(10))
            + f'<path d="M7,18 l6,0 l0,-4" fill="none" stroke-width="1.2"/>'
            f'<path d="M-3,25 q-3,8 0,11 q3,-3 0,-11 M3,25 q-3,8 0,11 q3,-3 0,-11" fill="#c9ced4"/></g>')


def windup_bird(x, y, s=1.0):
    """The neighbour's wind-up nodding bird with an egg-shaped wheel (cam) visible in its base."""
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{INK}" stroke-width="0.7" stroke-linejoin="round">'
            f'<rect x="-12" y="14" width="24" height="10" rx="2" fill="#b98a55"/>'
            f'<ellipse cx="0" cy="19" rx="4" ry="2.6" fill="#ffffff"/>'
            f'<ellipse cx="0" cy="6" rx="9" ry="6" fill="#7a4fa3"/><circle cx="8" cy="0" r="4" fill="#7a4fa3"/>'
            f'<path d="M11.5,0 l4,1 l-4,1.2 Z" fill="#e0a100"/><circle cx="9" cy="-1" r="0.8" fill="{INK}"/>'
            f'<path d="M-9,4 l-6,-3" fill="none" stroke-width="1.2"/></g>')
