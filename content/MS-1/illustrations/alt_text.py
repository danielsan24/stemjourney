#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Original work, Apache-2.0 (The StemJourney contributors). Nothing adapted from outside sources.
"""MS-1 alt text: writes a <title> (plus role="img" and aria-label) into each SVG, so every picture carries a
text description once it is inlined in the booklet HTML (judge R). Called at the end of make_figs.py and
make_panels.py; safe to re-run (it replaces any earlier title). Pattern from content/MC-2/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "predict-a.svg": "Choice A: the balance with the foil ball in the left pan and the taped salt cap in the right pan; "
                     "the left, foil-ball side is down.",
    "predict-b.svg": "Choice B: the same balance; the right, salt-cap side is down.",
    "predict-c.svg": "Choice C: the same balance; the beam is level.",
    "parts.svg": "The printed parts laid out: the stand, the beam with its round lid already glued on, the foot, 2 pans, "
                 "2 riders, the pin and 8 round blocks.",
    "step-1.svg": "Step 1: the foot, held below the stand, with an arrow up into the slot at the bottom of the stand. "
                  "Parts for this step: stand x1, foot x1.",
    "step-2.svg": "Step 2: the beam in front of the stand; the pin, with an arrow pushing it through the beam's middle "
                  "hole into the stand. Click! A close-up circle shows the pin's head end on: round at the top, flat at "
                  "the bottom (flat side down), with an arrow along the pin into the beam. Parts for this step: beam x1, "
                  "pin x1.",
    "step-3.svg": "Step 3: one pan hangs in the outside notch at the left end of the beam. The other pan's window is "
                  "over the right end of the beam: arrow 1 slides it in along the beam, arrow 2 drops it into the outside "
                  "notch. Parts for this step: pan x2.",
    "step-4.svg": "Step 4: front view of the balance; two riders above the beam, one over each arm near the middle, "
                  "with arrows down onto the beam. Parts for this step: rider x2.",
    "step-5.svg": "Step 5, check the zero, before and after, front view. Before: the right end of the beam is high; a "
                  "close-up shows the pointer outside the short lines; a hand pushes the right rider outwards (arrow). "
                  "After: that rider is further out, the beam is level, and the close-up shows the pointer between the "
                  "short lines: stop.",
    "view-key.svg": "Picture key: a pan seen from the side and above equals the red bar with two strings in the front-view "
                    "pictures.",
    "try-1.svg": "Try it, step 1: the foil ball goes into the left pan; the right pan is empty. A question mark by the "
                 "pointer: what will happen?",
    "try-2.svg": "Try it, step 2: the empty balance. A dashed line joins the pointer tip to a close-up of the pointer "
                 "between the two short lines, labelled check the zero.",
    "try-3.svg": "Try it, step 3: the foil ball goes into the left pan and the taped salt cap into the right pan, with "
                 "arrows; an arrow marked tap points at the stand's foot; a question mark by the pointer.",
    "try-4.svg": "Try it, step 4: the left pan drawn from the front (a red bar with its string), joined by a dashed line to "
                 "a zoom circle: the same pan seen from the side, the foil ball lifted up out of it, with an arrow up; "
                 "a card that says my guess: blanks blocks, and a pencil.",
    "try-5.svg": "Try it, step 5: the salt cap in the right pan; in the left pan two blocks and one more coming down, "
                 "marked one at a time. A dashed line joins the pointer to a close-up: the pointer between the two "
                 "short lines, marked stop here.",
    "try-6.svg": "Try it, step 6: the balance with three green blocks in the left pan and a dashed circle with a "
                 "question mark in the empty right pan. Arrows go into the right pan from the four things to test: the "
                 "foil ball, a cork, an open empty bottle cap, and a dashed circle with a question mark for your own thing.",
    "why.svg": "Why it works: the balance with the big foil ball in the left pan, up, with an arrow up, labelled big, but "
               "light: goes up; and the small taped salt cap in the right pan, down, with an arrow down, labelled small, "
               "but heavy: goes down.",
    "try-too.svg": "Try this too: the left pan has moved from the outside notch (a white outline, labelled was here) to "
                   "the inside notch, nearer the middle, with an arrow; it is still empty. The right pan on the outside "
                   "notch has 2 blocks.",
}


# 12-page comic booklet (cv1, 2026-10-27): comic pages, cover, strips, map panel and colouring page carry their own
# <title> from tools/comic.py (panel descriptions + every bubble).
OWN_TITLE = {"cover.svg", "facts.svg", "poe.svg", "kit.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "stamp.svg", "comic-1.svg",
             "comic-2.svg", "comic-3.svg", "comic-4.svg", "comic-5.svg"}
ALT.update({
    "bom.svg": "What you need: every printed part drawn alone with its number: 1 stand, 1 foot, 1 beam with its glued "
               "lid, 2 pans, 2 riders, 1 pin (size M), 8 blocks, 1 coin lid.",
    "cad-dev-balance.svg": "The finished balance: stand and foot, the beam on its pin, two pans in the outside notches, "
                           "two riders, and the pointer hanging down.",
    "cad-bal-oops.svg": "The balance with only the foil ball in the left pan: the left side is down, the right pan empty.",
    "cad-bal-result.svg": "The balance with the foil ball in the left pan, up, and the taped salt cap in the right pan, down.",
    "cad-bal-level.svg": "The balance with the salt cap in the right pan and five blocks in the left pan: level.",
    "cad-foil.svg": "A ball of aluminium foil.",
    "cad-saltcap.svg": "A bottle cap full of salt, taped shut.",
    "cad-block.svg": "A round green block.",
    "cad-beam.svg": "The yellow beam on its own, with the pointer hanging from its middle and the glued purple lid.",
    "cad-parts-loose.svg": "The printed parts lying loose on the mat before the build: the blue stand and foot, two "
                           "coral pans on their sides, two purple riders, the purple pin and eight green blocks.",
    "life-seesaw.svg": "A see-saw with a big child near the middle and a small child far out: level.",
    "life-scale.svg": "A market balance scale: fruit in one pan, round weights in the other, level.",
    "life-crane.svg": "A tower crane: a load hangs on one arm, heavy blocks on the short back arm balance it.",
    "life-mobile.svg": "A hanging mobile, level: two equal shapes hang near the middle on the left, one equal shape hangs twice as far out on the right.",
})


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
    assert not missing, f"no alt text for {missing}"


if __name__ == "__main__":
    apply()
    print("alt text written")
