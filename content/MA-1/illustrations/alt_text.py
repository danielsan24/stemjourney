#!/usr/bin/env python3
"""MA-1 alt text: writes a <title> (plus role="img" and aria-label) into each SVG, so every picture carries a
text description once it is inlined in the booklet HTML. Called at the end of make_comic_figs.py and make_comic.py;
safe to re-run (it replaces any earlier title). The comic pages, cover, strips and colouring page get their <title>
from tools/comic.py (panel descriptions + every bubble), so they are listed in OWN_TITLE."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "parts.svg": "All the printed parts as they come off the printer: the width gate, 3 triangle rollers, inserts S, M "
                 "and L, and 3 round rollers; a pointer marks the start notch on a round roller's rim, with a round close-up of the notch cut in the rim.",
    "step-1.svg": "Step 1: a triangle roller stands in window A of the width gate, with a turning arrow; the label A points to window A. Window B is "
                  "next to it. Parts for this step: width gate x1, triangle roller x1.",
    "step-2.svg": "Step 2: three round rollers lie on their sides on the table in a row. A curved arrow from the upright roller icon to the third roller says 'lay it down'. Dimension "
                  "lines show a 3 cm gap between them. Parts for this step: round roller x3.",
    "step-3.svg": 'Step 3: the brown cardboard strip lies on the round rollers. A flat hand rests on its back edge; a push arrow points along the cardboard to the front. Under the table, back on the left, front on the right. One roller has come out at the back; a dashed curved arrow lifts it over the cardboard to its new place at the front, drawn dashed. Parts for this step: cardboard x1.',
    "step-4.svg": 'Step 4: the M insert, prongs first, with an arrow from its prongs into the hub of a triangle roller. A round close-up shows the insert seated, its flat disc flush with the hub: click! Parts for this step: insert M x1, triangle roller x1.',
    "ride.svg": 'Steps 5 and 6. Ride 1: a hand rests flat on the cardboard and pushes it along on three round rollers. Ride 2: the three triangle rollers swapped in, a push arrow and a question mark (no cardboard drawn: try it to see).',
    "wheel.svg": "The pencil wheel: a pencil pushed through the insert in the middle of a triangle roller.",
    "try-it.svg": "The triangle wheel rolled along an upright card; the pencil tip has drawn a wave.",
    "trace-1.svg": 'Step 9: an A5 card taped upright along its bottom edge, with a full plastic bottle behind it and a paper strip laid on the table along the card; the card, plastic bottle, tape and paper strip are labelled.',
    "trace-2.svg": "Step 10: the pencil wheel by the card; an arrow pushes the pencil in until its tip touches the card (labelled 'tip touches').",
    "trace-3.svg": "Step 11: a child's hand holds the pencil end, the thumb and first finger pinching it (labelled '2 fingertips'), the other fingers curled; one arrow, labelled 'push gently to the card', points at the card; another, labelled 'roll this way', points along it. The card is still blank.",
    "trace-4.svg": 'Step 12: arrows move the insert out of the triangle roller and into a round roller; both rollers are labelled. A small card picture has two blank lines to compare, line 1 (triangle) and line 2 (round).',
    "wheel-step.svg": "Step 7: the pencil wheel stands on a paper strip on the table. A child's hand holds the pencil's long end, thumb and first finger pinching it (labelled 'fingertips'), the pencil pointing away from the body; an arrow along the strip, across the pencil, shows the wheel rolling.",
    "wheel-hold.svg": "The pencil wheel standing on the paper strip, the pencil pointing down to the right (the comic adds Pia's fingertips on its end).",
    "cad-ride-push.svg": "Ride 2: a flat hand pushes the brown cardboard along on three triangle rollers standing on the table.",
    "why-wheel.svg": "The triangle wheel's pencil has drawn a wave; a dashed level line runs through it and an up-and-down arrow, labelled 'middle', shows the middle going up and down.",
    "yourturn.svg": "Step 8: an empty dashed box to draw your own idea.",
    "trace-tri.svg": "Close-up: the triangle wheel's pencil has drawn a wave on the card.",
    "trace-round.svg": "The round wheel's pencil has drawn a straight line on the card.",
    "trace-round-close.svg": "Close-up: the round wheel's pencil has drawn a straight line on the card.",
    "predict-bumpy.svg": "Guess A: the cardboard tilts and rides bumpy on three triangle rollers.",
    "predict-smooth.svg": "Guess B: the cardboard rides flat on three triangle rollers.",
    "predict-straight.svg": "Guess C: a triangle wheel on a pencil rolls on the floor; a dot marks its middle, and the dotted path of the middle is a straight, level line.",
    "predict-wavy.svg": "Guess D: a triangle wheel on a pencil rolls on the floor; a dot marks its middle, and the dotted path of the middle goes up and down.",
    "why.svg": "Three triangle rollers turned different ways under the cardboard: two equal purple double arrows, labelled 'same width', show the same width with a flat side down and with a corner down; the purple dots in their middles are at different heights.",
    "gate-top.svg": "From above: a triangle roller in window A of the width gate touches both sides.",
    "stamp.svg": "Stamp example: a rounded triangle with a straight line above it and a wavy line beside it, Coil, "
                 "and an empty circle to practise in.",
    "hook.svg": "Old story panel (not used in the 12-page booklet): the trolley with a lumpy wheel in the lobby.",
    "oops.svg": "Old story panel (not used in the 12-page booklet): Pia's pencil wheel goes bump.",
    "return.svg": "Old story panel (not used in the 12-page booklet): Ines's book rides flat on the rollers.",
    "nextpull.svg": "Old story panel (not used in the 12-page booklet): a basket goes up on a rope over a little wheel.",
    "mapstamp.svg": "Stamp example: a rounded triangle with a straight line above it and a wavy line beside it; an "
                    "empty circle to practise in.",
    "bom.svg": "What you need: every printed part drawn alone with its number: 1 width gate, 3 triangle rollers, "
               "3 round rollers, and one each of the pencil inserts S, M and L.",
    "cad-ride-tri.svg": "The cardboard strip lying on three triangle rollers.",
    "cad-ride-round.svg": "The cardboard strip lying on three round rollers.",
    "cad-ride-book.svg": "Ines's big blue book riding on three triangle rollers.",
    "cad-tri-end.svg": "A triangle roller seen end-on: a rounded triangle with three spokes and a hub.",
    "cad-round-end.svg": "A round roller seen end-on: a ring with three spokes and a hub.",
    "cad-gate-top.svg": "The width gate seen from above: two windows, A and B.",
    "life-coin.svg": "A coin with seven curved sides, measured across in two directions: the same width both ways.",
    "life-cover.svg": "Two holes seen from above. Left, crossed: a square cover, dashed, is bigger than its square hole, but turned on edge along the hole's longer diagonal it drops through ('square: falls in'). Right, ticked: a round cover, dashed, is wider than its round hole every way; turned on edge it still rests on both sides ('round: can't').",
    "life-rollers.svg": "A heavy stone block moved on round rollers; the back roller is carried to the front.",
    "life-conveyor.svg": "Parcels gliding along a row of round rollers.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "kit.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "comic-1.svg", "comic-2.svg",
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
