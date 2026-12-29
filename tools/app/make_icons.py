#!/usr/bin/env python3
"""Draws the icons of the app: Coil the snail (our own character, design/style) in a stamp circle.

    .venv/bin/python tools/app/make_icons.py            site-src/app/icons/: icon.svg, icon-192/512.png, maskable-192/512.png
    .venv/bin/python tools/app/make_icons.py --shots    also the two pictures for Chrome's install window (needs a built site/app)

The SVG is written by this script; the PNG files are screenshots of it (headless Chrome). Nothing from outside is used.
"""
import base64
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from chrome import Chrome  # noqa: E402

OUT = os.path.join(ROOT, "site-src", "app", "icons")
INK, SKY, SUN, LEAF, PAPER = "#1f2328", "#2f6fb0", "#e0a100", "#d5e8de", "#fbfaf6"


def spiral(cx, cy, r0, r1, turns, steps=60):
    pts = []
    for i in range(steps + 1):
        a = -math.pi / 2 + i / steps * turns * 2 * math.pi
        r = r0 + (r1 - r0) * i / steps
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M" + " L".join(pts)


def coil():
    """Coil in a 512 box, with few, thick lines so that it reads at 48 px"""
    body = "M104,372 Q104,340 146,340 L330,340 Q362,338 370,300 Q378,252 408,252 Q440,254 440,298 L434,350 Q426,384 388,384 L126,384 Q104,384 104,372 Z"
    horn = ''.join(f'<path d="{d}" stroke="{INK}" stroke-width="26"/><path d="{d}" stroke="{LEAF}" stroke-width="8"/>' for d in ("M392,262 Q382,226 372,196", "M420,262 Q426,226 438,196"))
    ticks = "".join(f'M{238 + 92 * math.cos(a):.1f},{252 + 92 * math.sin(a):.1f} L{238 + 78 * math.cos(a):.1f},{252 + 78 * math.sin(a):.1f} ' for a in (math.radians(15 + 30 * k) for k in range(12)))
    return (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{horn}<circle cx="371" cy="192" r="11" fill="{INK}"/><circle cx="439" cy="192" r="11" fill="{INK}"/>'
            f'<path d="{body}" fill="{LEAF}" stroke="{INK}" stroke-width="13"/><path d="M400,322 q14,10 26,-2" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="238" cy="252" r="106" fill="{SUN}" stroke="{INK}" stroke-width="13"/><path d="{ticks}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="{spiral(238, 252, 5, 64, 2.25)}" stroke="{INK}" stroke-width="12"/></g>')


def icon(maskable=False):
    # maskable: the ground fills the square and the drawing stays inside the middle 80 % circle
    ground = f'<rect width="512" height="512" {"" if maskable else "rx=\"112\" "}fill="{SKY}"/>'
    k = 0.82 if maskable else 1
    move = f'translate({256 * (1 - k):.1f},{256 * (1 - k):.1f}) scale({k})'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">{ground}<g transform="{move}">'
            f'<circle cx="256" cy="256" r="222" fill="{PAPER}"/><circle cx="256" cy="256" r="205" fill="none" stroke="{SKY}" stroke-width="7" stroke-linecap="round" stroke-dasharray="22 17.3"/>'
            f'<g transform="translate(5.8,-9) scale(.92)">{coil()}</g></g></svg>\n')


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "icon.svg"), "w", encoding="utf-8") as f:
        f.write(icon())
    with Chrome("tab") as c:
        frame = c.cdp("Page.getFrameTree")["frameTree"]["frame"]["id"]
        c.cdp("Emulation.setDefaultBackgroundColorOverride", color=dict(r=0, g=0, b=0, a=0))
        for name, svg in (("icon", icon()), ("maskable", icon(True))):
            for n in (192, 512):
                c.cdp("Emulation.setDeviceMetricsOverride", width=n, height=n, deviceScaleFactor=1, mobile=False)
                c.cdp("Page.setDocumentContent", frameId=frame, html=f'<style>body{{margin:0}}svg{{display:block;width:{n}px;height:{n}px}}</style>{svg}')
                png = c.cdp("Page.captureScreenshot", format="png")["data"]
                with open(os.path.join(OUT, f"{name}-{n}.png"), "wb") as f:
                    f.write(base64.b64decode(png))
    if "--shots" in sys.argv:
        shots()
    for f in sorted(os.listdir(OUT)):
        print(f, os.path.getsize(os.path.join(OUT, f)))


def shots():
    for name, device, w, h, where in (("wide", "tab", 1280, 800, "#/en/map"), ("narrow", "phone", 412, 915, "#/en/DY-1")):
        with Chrome(device) as c:
            c.cdp("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=1, mobile=True)
            c.goto(where)
            c.js("document.querySelectorAll('.toast').forEach(e=>e.remove())")
            c.settle()
            with open(os.path.join(OUT, f"shot-{name}.webp"), "wb") as f:
                f.write(base64.b64decode(c.cdp("Page.captureScreenshot", format="webp", quality=80)["data"]))


if __name__ == "__main__":
    main()
