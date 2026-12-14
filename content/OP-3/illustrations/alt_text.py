#!/usr/bin/env python3
"""OP-3 alt text: writes a <title> (plus role="img" and aria-label) into each technical SVG and prefixes ids per file
(COMIC_HOWTO 7.4). Called at the end of make_figs.py and make_comic.py; safe to re-run. Before the reveal page (13) no
alt text names a band, a stripe or where a colour goes. Structure copied from content/OP-1/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "bom.svg": "The parts, drawn from the CAD: tube x1 (a square tube open at both ends), slit cap x1 (a cap with a thin "
               "upright slit and a small triangle and M on top), eye cap x1 (a cap with a window and a rounded rim, a "
               "triangle and M on top), lens card x1 (a card with a film in the middle and an arrow along one side).",
    "parts-strip.svg": "Parts for the build: tube x1, slit cap x1, eye cap x1 with the lens card inside, and a phone that a grown-up holds.",
    "guess-none.svg": "Card A: a white square, empty.",
    "guess-blue.svg": "Card B: a white square with one blue circle.",
    "guess-three.svg": "Card C: a white square with a red triangle, a green square and a blue circle.",
    "tick-cards.svg": "Three tick boxes, A, B and C, each beside its card: A an empty white square, B one blue circle, C a red triangle, a green square and a blue circle.",
    "step-1.svg": "Step 1: parts for this step: slit cap x1, eye cap x1. The two caps side by side; the small triangle on the top of each is ringed.",
    "step-2.svg": "Step 2: parts for this step: tube x1, slit cap x1. The slit cap, triangle on top, moves along the arrow onto one end of the tube. Small picture after the grey arrow: the slit cap on the tube.",
    "step-3.svg": "Step 3: part for this step: eye cap x1. The eye cap, rim outwards and triangle on top, moves along the arrow onto the other end of the tube. Small picture: both caps on.",
    "step-4.svg": "Step 4: no new part. The catcher seen from above: both triangles on the top, side by side, both pointing to the eye cap's rim; the rim is labelled.",
    "step-5.svg": "Step 5: no new part. A window with the curtains shut and a ceiling lamp with the off symbol.",
    "step-6.svg": "Step 6: no new part. A grown-up's hand holds the phone showing a plain white picture; the brightness is at full.",
    "try-7.svg": "Step 7: side view. A grown-up's hand holds the phone upright; the catcher's slit is about 5 cm from the middle of the screen.",
    "try-8.svg": "Step 8: side view. An eye a hand away behind the eye cap's rim, a hand drawn in the gap, a dashed line of sight along the tube; a question mark above the catcher.",
    "try-9.svg": "Step 9: a speech bubble with a question mark, and a pencil.",
    "try-10.svg": "Step 10: the phone with the white picture in a grown-up's hand, the catcher, the eye at the rim; a question mark above.",
    "try-11.svg": "Step 11: the phone with the red picture (a triangle) in a grown-up's hand, the catcher, the eye at the rim; a question mark above.",
    "try-12.svg": "Step 12: the phone with the green picture (a square) in a grown-up's hand, the catcher, the eye at the rim; a question mark above.",
    "try-13.svg": "Step 13: the phone with the blue picture (a circle) in a grown-up's hand, the catcher, the eye at the rim; a question mark above.",
    "try-14.svg": "Step 14: a pencil circles yes on an empty card.",
    "rosa-tablet.svg": "Rosa's tablet with a plain white screen, and a round close-up of its tiny red, green and blue dots; no white dots.",
    "light-setups.svg": "Two set-ups. Torch: white paper on the table, a grown-up's hand shines the phone torch down onto it from the side, the catcher points at the paper. Daylight: a grown-up's hand holds the white paper beside a window, the catcher points at the paper.",
    "put-away.svg": "The parts put away: the two caps off the tube, an arrow to a yoghurt pot.",
    "why.svg": "The white picture's band beside the line: blue at the near end, green in the middle, red at the far end. Under it the blue, green and red pictures' stripes, each under its own place, with dashed lines up to the band.",
    "cad-catcher.svg": "The catcher, drawn from the CAD, from the side: the slit cap, the tube and the eye cap.",
    "cad-catcher-iso.svg": "The catcher, drawn from the CAD: a square tube with the slit cap on one end and the eye cap on the other, both triangles on top.",
    "cad-tube.svg": "The tube, drawn from the CAD: a square tube open at both ends.",
    "cad-slit-cap.svg": "The slit cap, drawn from the CAD, its triangle and M on top.",
    "cad-eye-cap.svg": "The eye cap, drawn from the CAD from outside, its triangle and M on top.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "comic-1.svg", "comic-2.svg", "comic-3.svg",
             "comic-4.svg", "comic-5.svg", "life-screen.svg", "life-stage.svg", "life-sky.svg", "life-disc.svg"}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def prefix_ids(t, name):
    """clip-path ids unique per file (several figures are inlined into one page)"""
    pre = re.sub(r"\W", "", name.replace(".svg", "")) + "-"
    ids = set(re.findall(r'\bid="([^"]+)"', t))
    for i in ids:
        if i.startswith(pre):
            continue
        t = t.replace(f'id="{i}"', f'id="{pre}{i}"').replace(f"url(#{i})", f"url(#{pre}{i})")
    return t


def apply(folder=HERE):
    for name, alt in ALT.items():
        p = os.path.join(folder, name)
        if not os.path.exists(p):
            continue
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"<title>.*?</title>", "", t, flags=re.S)
        m = re.search(r"<svg\b[^>]*>", t)
        tag = re.sub(r'\s(role|aria-label)="[^"]*"', "", m.group(0))
        tag = tag[:-1] + f' role="img" aria-label="{esc(alt)}">'
        t = t[:m.start()] + tag + f"<title>{esc(alt)}</title>" + t[m.end():]
        t = prefix_ids(t, name)
        open(p, "w", encoding="utf-8").write(t)
    missing = sorted(f for f in os.listdir(folder) if f.endswith(".svg") and f not in ALT and f not in OWN_TITLE)
    assert not missing, f"no alt text for {missing}"


if __name__ == "__main__":
    apply()
    print("alt text written")
