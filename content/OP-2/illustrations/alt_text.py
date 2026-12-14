#!/usr/bin/env python3
"""OP-2 alt text: writes a <title> (plus role="img" and aria-label) into each SVG, so every picture carries a text
description once it is inlined in the booklet HTML. Called at the end of make_comic.py; safe to re-run (it replaces any
earlier title). Same pattern as content/MC-1/illustrations/alt_text.py. Before page 11 no alt text states a count."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    # page 2
    "bom.svg": "What you need, printed parts: 1 stand with four slots, labelled A, 90, 60 and 45, and 2 flat mirrors, 9 by 8 cm.",
    # page 6 and 10: the guess cards (empty Vs, no arrow)
    "guess-90.svg": "Card A: one wide V of two mirror lines, marked 90. No arrow is drawn.",
    "guess-same.svg": "Card B: three Vs, wide, middle and narrow, with equals signs between them. No arrow is drawn.",
    "guess-45.svg": "Card C: one narrow V of two mirror lines, marked 45. No arrow is drawn.",
    "tick-cards.svg": "Tick it again: the three guess cards in a row, each with an empty tick box: A, a wide V marked 90; "
                      "B, three Vs with equals signs, all the same; C, a narrow V marked 45. No arrow is drawn.",
    # page 7
    "parts.svg": "Parts for the build: 1 stand seen from above with its slots A, 90, 60 and 45; 2 mirrors; 2 pieces of foil; "
                 "8 strips of tape; 1 sheet of paper; a dark marker.",
    "step-1.svg": "Step 1: a piece of foil lands flat on the table; a turned-up corner shows the shiny side underneath. Parts: 1 foil.",
    "step-2.svg": "Step 2: a mirror lands in the middle of the foil, its faint print lines on top. Parts: 1 mirror.",
    "step-3.svg": "Step 3: the back of the mirror with the foil edges folded over onto it; curved arrows show the folding.",
    "step-4.svg": "Step 4: four short strips of tape across the folded foil edges on the back. Parts: 4 tape.",
    "step-5.svg": "Step 5: a small curved arrow shows the mirror turned over; foil side up, plain grey, no tape on this side; two fingertips press the foil from the middle out.",
    "step-6.svg": "Step 6: the wrapped mirror, done, beside the second bare mirror, with a curved arrow and 1 to 5: do the same "
                  "again. Parts: 1 mirror, 1 foil, 4 tape.",
    "step-7.svg": "Step 7: the stand with a wrapped mirror going straight down into slot A, long 9 cm edge down, tape facing "
                  "out, to the corner. Parts: 1 stand, 1 mirror.",
    "step-8.svg": "Step 8: seen from above the open end of the V: mirror A stands in slot A; the second wrapped mirror goes straight "
                  "down into slot 45, long 9 cm edge down, to the corner, so the two foil faces meet at the corner at 45 degrees; "
                  "45 is ringed beside the slot. The foil faces are plain grey. Parts: 1 mirror.",
    "step-9.svg": "Step 9: a sheet of paper with one arrow, about 2 cm long, drawn across the middle with a dark marker. "
                  "Parts: 1 paper, marker.",
    "step-10.svg": "Step 10: the stand set down on the paper, seen from above: the arrow lies across the middle line of the V, "
                   "halfway out to the mirrors' far ends; a dimension line from the corner to the arrow is marked 6.5 cm.",
    # page 8
    "try-11.svg": "Step 11: the stand from the side with one eye just above the mirror tops, about 2 cm past their far ends, "
                  "looking in; labels say one eye shut or covered, about 1 cm above the mirror tops, about 2 cm past their far ends, each with its dimension mark. "
                  "A big question mark covers the space between the mirrors.",
    "try-12.svg": "Step 12: a speech bubble and a card with a pencil: say it or write it.",
    "try-13.svg": "Step 13: from above, a hand holds the stand still while the paper slides a little; a question mark sits "
                  "between the mirrors.",
    # page 9
    "try-14.svg": "Step 14: from above, a hand holds the stand; a curved arrow moves the mirror from slot 45 to slot 90; 90 is ringed.",
    "try-15.svg": "Step 15: from above, a hand holds the stand; the paper slides so the arrow sits in the middle of the V again.",
    "try-16.svg": "Step 16: the stand at slot 90 from the side, one eye just above the mirror tops at the open end; a "
                  "question mark covers the space between the mirrors.",
    "try-17.svg": "Step 17: from above, a hand holds the stand; a curved arrow moves the mirror from slot 90 to slot 60; 60 is ringed.",
    "try-18.svg": "Step 18: from above, a hand holds the stand; the paper slides so the arrow sits in the middle of the V again.",
    "try-19.svg": "Step 19: the stand at slot 60 from the side, one eye just above the mirror tops at the open end; a "
                  "question mark covers the space between the mirrors.",
    "try-20.svg": "Step 20: a card with 45 and a question mark, and a pencil: write your guess for slot 45.",
    "try-21.svg": "Step 21: from above, a hand holds the stand; a curved arrow moves the mirror from slot 60 to slot 45; 45 is ringed.",
    "try-22.svg": "Step 22: from above, a hand holds the stand; the paper slides so the arrow sits in the middle of the V again.",
    "try-23.svg": "Step 23: the stand at slot 45 from the side, one eye just above the mirror tops at the open end; a "
                  "question mark covers the space between the mirrors.",
    # page 10: Try it 3 (the chosen slot is the child's: a question mark, never a slot number)
    "try-25.svg": "Step 25: from above, a hand holds the stand; a curved arrow moves the mirror from slot 45 towards the slot "
                  "you chose; the other slots are dashed outlines and the new slot is a ringed question mark.",
    "try-26.svg": "Step 26: from above, the stand on the paper; a small candle is drawn next to the arrow with a pencil; the second "
                  "mirror's place is a question mark.",
    "try-27.svg": "Step 27: the stand from the side, one eye just above the mirror tops at the open end, a small candle by the "
                  "arrow; a question mark covers the space between the mirrors and the slot is a ringed question mark.",
    # page 13 (after the reveal)
    "why-90.svg": "The stand at slot 90 from above: the real arrow and its copies round the corner make a ring of 4; dashed "
                  "light paths go from the arrow to a mirror and into the eye, and from the arrow to one mirror, then the "
                  "other, and into the eye. The angle is labelled 90.",
    "why-45.svg": "The stand at slot 45 from above: the real arrow and its copies round the corner make a ring of 8; the same "
                  "two dashed light paths into the eye. The angle is labelled 45.",
    # page 14
    "life-room.svg": "An empty changing room: two tall mirrors joined at an angle, and a coat on a hook.",
    "life-kaleido.svg": "A kaleidoscope tube lying on a table, alone.",
    "life-reflector.svg": "A red bike reflector on a parked bike, close up: inside it, many tiny corners.",
    "life-snow.svg": "One snowflake on a dark mitten: six matching arms round its middle.",
    # CAD renders and insets nested in the comic pages (each comic page carries its own description)
    "cad-dev-flat.svg": "The printed stand, empty, with two plain mirrors lying flat beside it.",
    "cad-dev-back45.svg": "The stand with two foil mirrors in slots A and 45, seen from behind: the taped backs.",
    "cad-dev-back60.svg": "The stand with two foil mirrors in slots A and 60, seen from behind: the taped backs.",
    "cad-dev-open45.svg": "The stand with two foil mirrors in slots A and 45, seen from the open end; the foil is plain grey.",
    "cad-dev-open60.svg": "The stand with two foil mirrors in slots A and 60, seen from the open end; the foil is plain grey.",
    "cad-mirror-foil.svg": "One mirror wrapped in foil, foil side to the front.",
    "cad-mirror-iso.svg": "One printed mirror, a flat plate.",
    "cad-mirror-top.svg": "One printed mirror from above.",
    "cad-stand-iso.svg": "The printed stand with its four slots.",
    "cad-stand-top.svg": "The printed stand from above.",
    "cad-side-45.svg": "The stand at slot 45 from the side.",
    "cad-side-60.svg": "The stand at slot 60 from the side.",
    "cad-side-90.svg": "The stand at slot 90 from the side.",
    "cad-step-7.svg": "The stand with a mirror going down into slot A.",
    "cad-step-8.svg": "The stand with a mirror in slot A and a mirror going down into slot 45.",
    "stand-labels.svg": "The stand from above with its cut slot labels A, 90, 60 and 45.",
    # page 8, If it doesn't work
    "fix-rub.svg": "Fix it: a hand presses a mirror's foil flat, rubbing from the middle out; then the mirror goes back in "
                   "to its slot, long edge down, with an arrow labelled back in. The foil is plain grey.",
    "ring-45-wobbly.svg": "What Teo sees with crumpled foil: a few smeared, wobbly arrows, hard to tell apart.",
    "ring-45.svg": "What Teo sees with flat foil at slot 45: the real arrow and its copies, sharp, all round the corner.",
    "ring-60-candles.svg": "At slot 60: Rosa's candle and its copies make a ring of candles round the corner.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "comic-1.svg", "comic-2.svg",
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
    assert not missing, f"no alt text for {missing}"


if __name__ == "__main__":
    apply()
    print("alt text written")
