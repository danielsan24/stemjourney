#!/usr/bin/env python3
"""FL-2 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 9) no alt text states what the tube does with the cap at the top mark."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "bom.svg": "Every printed part in its own column, all at one scale, with its number under it: 1 tube with its scale (a short mark every 2 ml; the end numbers 140 and 180 beside it), 1 cap, 1 pod 1, 1 pod 2 (open purple pods) and 2 white lids.",
    "step-1.svg": "Step 1: the open tube seen a little from above, with a cut-away window: pod 1, its lid glued on and taped round, rests on the floor inside; an arrow points into the open top. New: pod 1, x1.",
    "step-2.svg": "Step 2: the open tube with a cut-away window: pod 2 now rests on top of pod 1 inside; an arrow points into the open top. New: pod 2, x1.",
    "step-3.svg": "Step 3: the cap above the tube, open end down; an arrow puts it on the tube. The tube shows its scale: a short mark every 2 ml and the numbers 140, 150, 160, 170 and 180. New: cap, x1. The pods are inside the tube.",
    "step-4.svg": "Step 4: an arrow pushes the cap down until it stops; its edge sits on the tick 142, named beside the cap.",
    "step-5.svg": "Step 5: one turn of tape over the cap edge, at 142; an arrow wraps it round. New: tape.",
    "step-6.svg": "Step 6, ages 9-12: a kitchen scale whose display shows 0 g; an arrow points at the display.",
    "step-7.svg": "Step 7, ages 9-12: the taped tube stands on the kitchen scale; the display shows 160 g.",
    "scale.svg": "A magnifier: the scale on the tube, drawn twice as big: a short mark every 2 ml, a long mark and a number every 10 ml (140, 150). The cap edge, cap pushed in, sits on the first short mark above 140: 142.",
    "try-8.svg": "Step 8: the tube out of the water, cap pushed in and taped; an arrow points at the cap edge; beside it the number of that tick, 142.",
    "try-9.svg": "Step 9: the tube, cap pushed in, upright under the water; the hand has opened and moved off it, and a short curved arrow shows it letting go.",
    "try-10.svg": "Step 10: the tube with the cap pushed in lies on the bottom of the bowl; count 1, 2 to 15.",
    "try-11.svg": "Step 11: the tube with the cap pushed in on the bottom of the bowl; say what it did.",
    "try-12.svg": "Step 12: a hand, its fingers round the tube, lifts the tube out of the deep bowl of water; an arrow points up.",
    "try-13.svg": "Step 13: all the tape is peeled off the cap edge; an arrow pulls the loose end away.",
    "try-14.svg": "Step 14 in four small pictures: 1, the cap is lifted off the tube (arrow up); 2, the open tube is tipped over the sink and drops fall out; 3, a sheet of paper dries the tube rim (arrow), the cap beside it; 4, the cap goes back on (arrow down).",
    "try-15.svg": "Step 15: a dashed line shows where the cap edge was (142); an arrow on the cap rim slides it up until its edge is on the long top mark; beside it the number 180. Out of the water.",
    "try-16.svg": "Step 16: a new turn of tape over the cap edge at the top mark, 180; an arrow wraps it round.",
    "try-17.svg": "Step 17: a hand holds the tube, cap at the top mark, just above the same deep bowl of water. A big question mark: what will it do?",
    "try-18.svg": "Step 18: the cap is still on at the top mark, taped; an arrow and a question mark point at a mark lower down: choose a mark. No number is named.",
    "try-19.svg": "Step 19: steps 12 to 14 again: out of the water, the tape peeled off.",
    "try-20.svg": "Step 20: a dashed outline shows where the cap was (the top mark); an arrow on the cap slides it down to the chosen mark; beside the cap edge a question mark: your mark.",
    "try-21.svg": "Step 21: a new turn of tape over the cap edge at the chosen mark, shown with a question mark.",
    "try-22.svg": "Step 22: steps 8 to 11 again: a hand holds the tube just above the same deep bowl of water, with a question mark.",
    "try-23.svg": "Step 23: two arrows from the cap edge at the chosen mark (a question mark), one up and one down: a higher mark or a lower one?",
    "guess-a.svg": "Card A: the tube in a bowl of water, at the top of the water.",
    "guess-b.svg": "Card B: the same tube in the same bowl, in the middle of the water.",
    "guess-c.svg": "Card C: the same tube in the same bowl, on the bottom.",
    "why.svg": "Two tubes with the same two pods, both all under the water. The short tube (cap pushed in) rests on the bottom; the long "
               "tube (cap at the top mark) is lifted off the bottom in the middle of the water, with short lines under it: it is rising. "
               "Beside each tube an orange down arrow, weight, 160 g, the same on both, and a blue up arrow, push up: 142 g on the short "
               "tube, shorter than its weight, and 180 g on the long tube, longer than its weight and the longest arrow.",
    "stamp.svg": "Map example: circle 8 with water and two little tubes: a short one on the bottom (cap in) and a long one at the top (top mark), and a small up-and-down arrow for a drift; an empty circle to practise in.",
    "life-ship.svg": "A big steel ship floats low in the sea; it is hollow inside.",
    "life-fish.svg": "A fish in the water; inside it, a small bag of air is drawn dashed.",
    "life-jacket.svg": "A child swims with a coral life jacket on; head and shoulders stay above the water.",
    "life-sub.svg": "A real submarine under the water; two tanks along its bottom are drawn dashed.",
    "cad-dev-in.svg": "The tube with the cap pushed in and taped.",
    "cad-dev-top.svg": "The tube with the cap at the top mark and taped.",
    "cad-dev-mid.svg": "The tube with the cap at a middle mark and taped.",
    "cad-dev-back.svg": "The tube and cap seen from the back.",
    "cad-parts.svg": "The printed tube, the cap and the two pods.",
}

OWN_TITLE = {"cover.svg", "facts.svg", "kit.svg", "mapmark.svg", "whoswho.svg", "activity.svg", "comic-1.svg", "comic-2.svg",
             "comic-3.svg", "comic-4.svg", "comic-5.svg"}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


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
        open(p, "w", encoding="utf-8").write(t)
    missing = sorted(f for f in os.listdir(folder) if f.endswith(".svg") and f not in ALT and f not in OWN_TITLE)
    if missing:
        print("WARN no alt text for", missing)


if __name__ == "__main__":
    apply()
