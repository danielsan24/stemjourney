#!/usr/bin/env python3
"""OP-1 alt text: writes a <title> (plus role="img" and aria-label) into each technical SVG, so every picture carries a
text description once it is inlined, and prefixes clip-path ids per file (COMIC_HOWTO 7.4). Called at the end of
make_figs.py and make_comic.py; safe to re-run. Before the result page (11) no alt text says what the screen shows,
which lid is sharper, or how the picture is made."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "bom.svg": "The printed parts, drawn from the CAD: tube x1 (a square tube open at both ends), viewer x1 (a square sleeve "
               "with a rounded rim), lid 1 x1 (a square lid with a small hole and the mark 1), lid 2 x1 (a square lid with a "
               "big hole and the mark 2).",
    "parts.svg": "Parts for the build: tube x1, viewer x1, lid 1 x1, lid 2 x1, paper squares x2.",
    "step-1.svg": "Step 1: parts for this step: tube x1, paper square x1. The tube stands on end; a white paper square lies "
                  "flat on its top end, centred, with the same overhang on every side. An arrow points down at the middle "
                  "of the paper.",
    "step-2.svg": "Step 2: part for this step: viewer x1. The viewer, rounded rim up, comes down over the paper on the "
                  "tube; an arrow beside it points down. Small picture after the arrow: the viewer pushed on until it "
                  "stops, the paper's edges caught between the viewer and the tube.",
    "step-3.svg": "Step 3: no new part. An eye above the viewer's rim looks down inside. A round close-up shows the "
                  "view down the viewer: the white paper, flat, with no folds and nothing on it.",
    "step-4.svg": "Step 4: part for this step: lid 1 x1. The camera lies on its side; lid 1, its small hole and the "
                  "mark 1 facing out, comes onto the open end of the tube; an arrow points along the tube. Small picture "
                  "after the arrow: the whole camera with lid 1 on.",
    "try-5.svg": "Step 5: a window on the left; four footprints with four step arrows lead away from it; numbers 1 2 3 4; "
                 "the camera with lid 1 at the end.",
    "try-6.svg": "Step 6: the camera from the side, lid 1 towards the window; a dashed line from the window to the hole. A "
                 "sun crossed out: never aim at the sun.",
    "try-7.svg": "Step 7: the camera from the side; an eye one hand-width away from the rim, the hand drawn under the gap; "
                 "a question mark over the camera.",
    "try-8.svg": "Step 8: the camera and a big question mark.",
    "try-9.svg": "Step 9: the viewer's rim rests round one eye of a head seen from the side; no gaps at the edges.",
    "try-10.svg": "Step 10: a face from the front: the viewer's rim round one eye, a hand covering the other eye.",
    "try-11.svg": "Step 11: the rim at the eye, the count 1, 2, 3 up to 20, and a question mark over the camera.",
    "try-12.svg": "Step 12: lid 1 pulled off the tube; an arrow points away from the tube.",
    "try-13.svg": "Step 13: lid 2, its big hole and the mark 2 facing out, pushed onto the tube; an arrow points at the tube.",
    "try-14.svg": "Step 14: the camera from the side, lid 2 towards the same window, from the same footprints; a sun "
                  "crossed out.",
    "try-15.svg": "Step 15: lid 2 and the step numbers 9, 10, 11.",
    "try-16.svg": "Step 16: lid 2, an arrow, lid 1: swap lid 2 for lid 1.",
    "try-17.svg": "Step 17: lid 1 and the step numbers 9, 10, 11.",
    "try-18.svg": "Step 18: a pencil over an empty card.",
    "guess-lid1.svg": "Card: lid 1, its small hole ringed.",
    "guess-lid2.svg": "Card: lid 2, its big hole ringed.",
    "guess-same.svg": "Card: lid 1, an equals sign, lid 2: both the same.",
    "card.svg": "My card, empty: a row for lid 1 and a row for lid 2. Columns: sharp or fuzzy (a sharp dot or a soft dot), "
                "bright or dim (a lit lamp or a dark lamp), which way up (an arrow up or an arrow down); every tick box empty.",
    "choice.svg": "Three tick boxes: lid 1 (small hole ringed), lid 2 (big hole ringed), both the same (lid 1 equals lid 2).",
    "sketch.svg": "An empty sketch box: a small window on the left, a dot for the hole in the middle, an upright line for "
                  "the screen on the right. No lines drawn.",
    "help-paper.svg": "Icon: a paper square with a folded corner.",
    "help-stop.svg": "Icon: a hand held up: stop.",
    "help-tape.svg": "Icon: a strip of tape in a hand.",
    "why-lid1.svg": "Lid 1 (small hole): window on the left, the lid's hole in the middle, the screen on the right. Two "
                    "straight lines from the top of the window go through the edges of the small hole and make a small spot "
                    "at the bottom of the screen; the spots of two points next to it do not overlap. A line from the bottom "
                    "of the window lands at the top.",
    "why-lid2.svg": "Lid 2 (big hole): the same drawing with the big hole. The two lines from the top point make a big spot "
                    "at the bottom of the screen; the spots of the two points next to it overlap.",
    "cad-cam-1.svg": "The camera, drawn from the CAD: the tube with the viewer on one end and lid 1 (mark 1) on the other.",
    "cad-cam-2.svg": "The camera, drawn from the CAD: the tube with the viewer on one end and lid 2 (mark 2) on the other.",
    "cad-tube.svg": "The tube, drawn from the CAD: a square tube open at both ends, standing on end.",
    "cad-tube-lie.svg": "The tube, drawn from the CAD, lying on its side.",
    "cad-viewer.svg": "The viewer, drawn from the CAD: a square sleeve with a rounded rim, rim up.",
    "bwg.svg": "Best Wrong Guesses box to copy: my guess, with an empty line; what it taught me, with an empty line.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "comic-1.svg", "comic-2.svg", "comic-3.svg",
             "comic-4.svg", "comic-5.svg", "life-eye.svg", "life-darkroom.svg", "life-tree.svg", "life-shadow.svg"}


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
