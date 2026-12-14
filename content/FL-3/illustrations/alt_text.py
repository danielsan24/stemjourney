#!/usr/bin/env python3
"""FL-3 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 9) no alt text says which diver dives first or why."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "bom.svg": "The three printed divers drawn alone: diver 1 with 1 dot, diver 2 with 2 dots, diver 3 with 3 dots; each has a round body and a stem with 5 rings. One of each.",
    "ready.svg": "What you need for the steps: diver 1, diver 2 and diver 3 (one of each), the plastic bottle with its cap, the jug, the syringe and paper.",
    "step-1.svg": "Step 1: water is poured into the open bottle; the water line is just below where the bottle starts to narrow.",
    "step-2.svg": "Step 2: water is poured into the jug until it is 10 cm deep.",
    "rings.svg": "How to count rings: the stem of a diver drawn big; the rings are numbered 1 to 5, starting with 1 at the tip.",
    "step-3.svg": "Step 3: a hand holds a diver hole up under the water in the jug and gives it a little shake; bubbles rise from its hole.",
    "step-4.svg": "Step 4: the syringe, out of the water; the plunger is pulled out to 3 ml; an arrow shows the pull.",
    "step-5.svg": "Step 5: a hand holds the diver upright under the water, hole down; the syringe tip is under the hole and the plunger is pushed in: about 2 ml of air goes in.",
    "try-6.svg": "Step 6: a hand holds diver 1 hole up under the water and shakes it a little until no bubbles rise: it fills with water.",
    "try-7.svg": "Step 7: the hand opens and lets go of diver 1 in the jug. A big question mark: what will it do?",
    "try-8.svg": "Step 8: the syringe, plunger pulled out to 5 ml.",
    "try-9.svg": "Step 9: a hand holds diver 2 under the water, hole down; the syringe pushes all 5 ml in; bubbles come out of the hole.",
    "try-10.svg": "Step 10: the hand opens and lets go of diver 2. A big question mark: what does it do?",
    "try-11.svg": "Step 11: diver 1 lies on the bottom of the open bottle; a hand puts diver 2 into the neck; an arrow points down.",
    "try-12.svg": "Step 12: water is poured into the open bottle up to where it narrows; diver 1 lies on the bottom, diver 2 floats; the cap waits beside the neck with a curved arrow for the turn.",
    "try-13.svg": "Step 13: two hands squeeze the capped bottle; diver 1 lies on the bottom, diver 2 floats at the top. A big question mark: what happens?",
    "try-14.svg": "Step 14: the hands let go of the bottle. A big question mark: what happens now?",
    "try-15.svg": "Step 15: over the sink, a hand tips the open bottle neck down; the water and diver 1 and diver 2 fall out into the sink.",
    "try-16.svg": "Step 16: steps 3, 4 and 5 again with diver 1: the syringe pushes air into it from below, under the water.",
    "try-17.svg": "Step 17: the hand lets go of diver 1 in the jug. A question mark.",
    "try-18.svg": "Step 18: diver 1 floats in the jug with rings above the water; a round close-up of the stem at the water line and a question mark: count the rings.",
    "try-19.svg": "Step 19: one small push more: the syringe under the hole, an arrow pushes the plunger in a little.",
    "try-20.svg": "Step 20: under the water, a hand lays the diver down, past flat, with the hole end a little up; one bubble comes out of the hole.",
    "try-21.svg": "Step 21: steps 16 to 20 again: diver 2 and diver 3 float in the jug, set to 2 rings and 1 ring.",
    "try-22.svg": "Step 22: water is poured into the empty open bottle again, as in step 1; no diver inside yet.",
    "try-23.svg": "Step 23: two divers float apart at the top of the open bottle; a hand puts the third diver into the neck.",
    "try-24.svg": "Step 24: water is poured into the open bottle up to where it narrows; the three divers float apart at the top; the cap waits beside the neck with a curved arrow for the turn.",
    "try-25.svg": "Step 25: two hands squeeze the bottle with three divers inside, all drawn apart at the top. A big question mark: which will dive first?",
    "try-26.svg": "Step 26: the hands let go; the three divers drawn apart at the top and a question mark: what do they do now?",
    "try-27.svg": "Step 27: the three guess cards A, B and C from page 5 and a question mark: what did you guess, what happened?",
    "guess-a.svg": "Card A: two hands squeeze the bottle; diver 1 is at the bottom (a close-up shows its 1 dot); diver 2 and diver 3 are at the top.",
    "guess-b.svg": "Card B: two hands squeeze the bottle; all three divers are at the bottom.",
    "guess-c.svg": "Card C: two hands squeeze the bottle; diver 3 is at the bottom (a close-up shows its 3 dots); diver 1 and diver 2 are at the top.",
    "why-loose.svg": "A diver cut open in a loose bottle: a big air bubble fills the top of the inside, water below it; the diver floats with its stem out of the water.",
    "why-squeezed.svg": "The same diver in a squeezed bottle, two hands and arrows pressing in: the air bubble is smaller (a dashed line shows where it ended before), more water is inside, and the diver goes down.",
    "stamp.svg": "Map example: circle 9 with a bottle: a diver with a big bubble at the top, one with a small bubble at the bottom, and two squeezing hands; an empty circle to practise in.",
    "life-fish.svg": "A fish deep in the water; inside it, a small bag of air is drawn dashed; an arrow points deeper down.",
    "life-sub.svg": "A real submarine under the water; its two tanks, drawn dashed, are filling with water.",
    "life-divers.svg": "A deep-sea diver under the water; small arrows show the water pushing on the air near the ear.",
    "life-sponge.svg": "Two shut plastic bottles squeezed the same way by two hands each: the empty one, full of air, is dented in; the one full of water keeps its shape.",
    "cad-diver-1.svg": "Diver 1: a round body with 1 dot and a stem with 5 rings.",
    "cad-diver-2.svg": "Diver 2: a round body with 2 dots and a stem with 5 rings.",
    "cad-diver-3.svg": "Diver 3: a round body with 3 dots and a stem with 5 rings.",
    "cad-diver-section.svg": "Diver 1 cut through its middle: the solid bottom with its hole, the hollow inside, the stem.",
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
