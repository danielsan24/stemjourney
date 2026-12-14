#!/usr/bin/env python3
"""MC-2 alt text: writes a <title> (plus role="img" and aria-label) into each SVG, so every picture carries a
text description once it is inlined in the booklet HTML. Called at the end of make_figs.py and make_panels.py;
safe to re-run (it replaces any earlier title)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "hook.svg": "In the lobby, Teo looks at a still toy bird. Inside its base: a funny-shaped wheel that has slid along its "
                "stick, so the little rod above it rests on nothing. "
                "Pia plans a new bird; Ines asks what makes the rod go up.",
    "cam-round.svg": "The round cam: a circle with its square hole off-centre, and a turning arrow.",
    "cam-egg.svg": "The egg cam: an egg shape with its square hole nearer one end, and a turning arrow.",
    "cam-snail.svg": "The snail cam: a spiral edge with one sudden step, and a turning arrow.",
    "dance-a.svg": "Dance A: eight bars that grow taller one by one, then drop back to short. A paper dancer stands on the first bar.",
    "dance-b.svg": "Dance B: bars that rise smoothly to the tallest and fall smoothly back. A paper dancer stands on the first bar.",
    "dance-c.svg": "Dance C: short bars that stay level, then rise to one tallest bar and fall back. A paper dancer stands on the first bar.",
    "step-1.svg": "Step 1: the two side plates, held above the base, each with an arrow down into its slot. "
                  "Parts for this step: base x1, side plate x2.",
    "step-2.svg": "Step 2: the bridge, held above the two plates, with an arrow down onto their tops. "
                  "Parts for this step: bridge x1.",
    "step-3.svg": "Step 3: a bushing pushes into each plate's hole. Close-up: the wide rim sits on the outside of the "
                  "plate. Parts for this step: bushing x2.",
    "step-4.svg": "Step 4: the round cam sits between the plates, in the middle, its square hole on a dashed line "
                  "through both bushings. A see-through copy in front and an arrow show it sliding in. "
                  "Parts for this step: round cam x1.",
    "step-5.svg": "Step 5: the shaft goes in from the left, tab on the left, with a twist. Close-up: the bushing's plain outer face and the square shaft "
                  "end turning to fit its square hole. Parts for this step: shaft x1.",
    "step-6.svg": "Step 6: the crank disc pushes onto the right end of the shaft; a see-through crank knob (optional), "
                  "with an arrow, slides into the small hole (a loose slip fit). Inset: the disc's numbers 1 to 8, its arrow, the knob boss "
                  "by number 5, and the little tooth on the plate above number 1. The tooth is also labelled, with a coral ring, on the side plate in the main picture. Parts for this step: crank disc x1, "
                  "and a crank knob if you have one.",
    "step-7.svg": "Step 7: before, the paper with a drawn dancer above the follower's head, an arrow down into the "
                  "slit, and a strip of tape; after, the paper standing in the slit with the tape over the join. The head is drawn a little from above, so the slit shows as a dark line across its top. "
                  "Parts for this step: follower x1, paper 3 x 4 cm x1, tape x1.",
    "step-8.svg": "Step 8: the follower with the taped dancer held above the bridge, numbers facing you, and an arrow "
                  "down into the bridge. Inset: the follower's numbers 10 to 30 facing you.",
    "oops.svg": "Teo cranks the snail cam the wrong way and it jams with a clunk. Pia wants a bigger handle. "
                "Mira points at the little arrow.",
    "try-it.svg": "Try it T1 and T4: the round cam seen from the crank side (near plate, its bushing and the disc left out). The "
                  "follower rests on its edge; a big curved arrow with a green tick turns the same way as the arrow "
                  "cut in the cam: the way to crank. 'Read here' marks the top of the bridge. A purple T1 tag sits on the crank arrow's head; a T4 tag has a line to the cam's arrow. A small eye: seen from the disc side.",
    "try-back.svg": "Try it T6: the snail cam seen from the crank side (near plate, its bushing and the disc left out), with a big curved arrow, a blue question mark and the "
                    "word 'gently', turning the opposite way to the arrow cut in the cam: crank it backwards, gently. A purple T6 tag sits on the arrow's head.",
    "try-still.svg": "Try it T7, the no-dance test: the crank disc sits in the middle of the shaft in place of a "
                     "cam, the follower resting on its edge, the knob off; a curved arrow turns the shaft by its tab "
                     "(the near plate and its bushing drawn see-through, with dashed outlines). A purple T7 tag has a line to the disc in the middle.",
    "swap.svg": "Try it T2 and T3, swapping a cam (purple tags on the arrows): the follower lifts up and out, the disc pulls off to the right, and the shaft pulls out "
                "to the left by its tab, leaving the cam free in the middle.",
    "graph.svg": "A graph grid: reading in mm (10 to 30) up the side, crank numbers 1 to 8 along the bottom. A worked example with made-up numbers: number 1 read 18, number 2 read 20, two dots joined by a line.",
    "why.svg": "Left: the still disc, turning round its middle: dashed lines show its edge is the same distance from "
               "the shaft all round, so the follower resting on it stays still. Middle: the round cam turned so its far "
               "edge is under the follower's tip: a long dashed line from the shaft to the tip, labelled far, and the "
               "follower up. Right: the same cam with its near edge under the tip: a short dashed line, labelled near, "
               "and the follower down.",
    "return.svg": "Back in the Hum Room: the cam machine with the egg cam, and Pia's one-wing paper bird taped to "
                  "the follower, nodding up and down. Teo and Pia cheer; Mira writes in her notebook.",
    "stamp.svg": "Stamp example: a snail cam drawn in a circle with an up-and-down arrow above it, and an empty circle "
                 "to practise in.",
    "nextpull.svg": "Mira watches a delivery trolley with one lumpy wheel go bump!",
}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")

# 12-page comic booklet (2026-10-27): pictures made by make_comic_figs.py and make_comic.py. The comic pages, the
# cover, the map panel, the strips and the colouring page get their <title> (panel descriptions + every bubble) from
# tools/comic.py itself, so they are listed in OWN_TITLE and not overwritten here.
ALT.update({
    "bom.svg": "What you need: every printed part drawn alone with its number: 1 base, 2 side plates, 1 bridge, 2 bushings "
               "(size M), 1 shaft (size M), 1 crank disc, 1 follower (size M), 1 round cam, 1 egg cam, 1 snail cam.",
    "cad-dev-round.svg": "The finished cam machine with the round cam and a paper dancer in the follower.",
    "cad-dev-snail.svg": "The finished cam machine with the snail cam and a paper dancer in the follower.",
    "cad-dev-egg-bird.svg": "The cam machine with the egg cam and Pia's paper bird; an up-and-down arrow.",
    "cad-dev-snail-high.svg": "The cam machine with the snail cam turned to just before its drop: the follower and dancer at their highest.",
    "cad-dev-snail-low.svg": "The cam machine with the snail cam turned to just after its drop: the follower at its lowest, at the foot of the step.",
    "cad-cam-round-top.svg": "The round cam seen from above.",
    "cad-cam-egg-top.svg": "The egg cam seen from above.",
    "cad-cam-snail-top.svg": "The snail cam seen from above, with its arrow cut through it.",
    "cad-cam-round-side.svg": "The round cam seen from the crank side, with its square hole off the middle and its arrow cut through it.",
    "cad-cam-snail-side.svg": "The snail cam seen from the crank side, with its arrow cut through it.",
    "life-sewing.svg": "A sewing machine sewing a zigzag stitch. Close-up of its needle: an egg-shaped cam pushes the needle bar, with the needle, side to side.",
    "life-engine.svg": "Part of an engine: a turning shaft with pointed bumps (cams). The bump pointing up pushes its rod, a valve, open; springs push the valves back.",
    "life-musicbox.svg": "A music box. Close-up: a pin on the turning drum lifts a metal tooth, then lets it go: ping!",
    "life-toy.svg": "A pull-along wooden bird toy: an egg-shaped cam on the back wheel's axle pushes a rod up under the bird's tail, so the bird tips forward and pecks.",
})
OWN_TITLE = {"cover.svg", "facts.svg", "kit.svg", "mapmark.svg", "colour.svg", "comic-1.svg", "comic-2.svg",
             "comic-3.svg", "comic-4.svg", "comic-5.svg", "whoswho.svg", "activity.svg"}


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
