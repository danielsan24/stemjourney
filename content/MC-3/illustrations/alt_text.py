#!/usr/bin/env python3
"""MC-3 alt text (judge R): writes a <title> (plus role="img" and aria-label) into each SVG, so every picture
carries a text description once it is inlined in the booklet HTML. Called at the end of make_figs.py,
make_comic_figs.py and make_comic.py; safe to re-run (it replaces any earlier title). Asserts that every SVG in the folder has one."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "predict-harder.svg": "The stretch gauge held upright, string end up, with marks 0, half and 1 from the bottom; the big pointer is past 1: harder.",
    "predict-same.svg": "The stretch gauge held upright, string end up, with marks 0, half and 1 from the bottom; the big pointer is on 1: the same.",
    "predict-easier.svg": "The stretch gauge held upright, string end up, with marks 0, half and 1 from the bottom; the big pointer is before 1: easier.",
    "parts.svg": "Every printed part, labelled: 2 blocks, 2 wheels, 3 pins (two for the wheels, one for the gauge), the bottle hook, the string hook, and the "
                 "stretch gauge with its pin, slider and string already fitted by a grown-up.",
    "step-1.svg": "Step 1: a wheel sits between the two sides of a block; an arrow pushes a pin through both. "
                  "A zoom circle, seen from the side, shows the wheel sitting between the block's two sides with the pin through all three. "
                  "Parts for this step: block x2, wheel x2, pin x2 (make two).",
    "step-2.svg": "Step 2: the bottle hook slides onto the bottle's neck, under the ring, along the arrow. Beside it, the finished "
                  "state: the hook seated under the bottle's ring, labelled click! "
                  "Parts for this step: bottle hook x1, bottle x1.",
    "step-3.svg": "Step 3: a child's hand holds the gauge low down, string end up (arrow); nobody pulls the string. The pointer "
                  "sits on the 0 line, with 1/2 and 1 above it. "
                  "Parts for this step: stretch gauge x1.",
    "step-4.svg": "Step 4: a grown-up hangs one block, hook end up, on a string loop round a door handle (labelled); an arrow "
                  "shows the block going up onto the loop. Parts for this step: block with its wheel x1.",
    "step-5.svg": "Step 5: the string lies over the hung block's wheel, laid from the open side (the side facing you): the labelled "
                  "arrow points at the top of the wheel, beside the block, where the string drops between the block's sides into "
                  "the groove. Both ends hang down, the string hook on one end and the gauge's string end on the other. "
                  "Parts for this step: the gauge with its string and string hook tied on, x1, from your grown-up.",
    "step-6.svg": "Step 6, ages 9-12: the bottle with its hook stands on a kitchen scale whose display reads 300 g; an arrow "
                  "leads to the same bottle hanging from the gauge (string end down, a hand holding the gauge). A zoom circle on "
                  "the pointer shows a hand with a pencil writing 300 g on the paper scale beside the pointer, at the 1 line. "
                  "Parts for this step: kitchen scale x1, bottle with hook x1, pencil x1.",
    "setup-a.svg": "Lift A, straight up: the gauge lifts the bottle by the string hook and the bottle hook. The gauge hangs pin end up "
                   "(labelled hold here) and string end down, the other way up from the Guess first! pictures and step 3, so its marks "
                   "read 0, half and 1 from the top, each on its own line with a short leader. An arrow points up.",
    "setup-b.svg": "Lift B, one wheel at the top: the string goes over the top wheel, which hangs from a string loop on a door handle; "
                   "the bottle hangs on one side and the gauge is pulled out to the side on the other, in line with the string. "
                   "A tape flag, labelled flag (9-12), sits on the gauge-side string just below the wheel: it is for the 9-12 Logbook.",
    "setup-c.svg": "Set-up C, large, before and after. Before: the bottle stands on the floor beside a paper mark taped "
                   "on the door 2 snail-lengths up, on top of a snail strip (a paper strip with a line every 3 cm) standing on "
                   "the floor; the tape flag (labelled flag) is at the first line of the snail strip held from the top wheel down. Numbers trace "
                   "the string: 1 the string hook on the top block's ring, 2 down and under the moving wheel, 3 up and "
                   "over the top wheel, 4 down to the gauge. After: the bottle's bottom has reached the mark and the flag "
                   "has gone further down beside the full snail strip, with a question mark: count the lines and take away the 1. An arrow beside the gauge "
                   "points down: pull down.",
    "why.svg": "Left: one string holds the whole bottle, one long arrow up, labelled 1. Right: the bottle hangs on a wheel and two "
               "strings hold it, an arrow up on each, each exactly half as long and labelled one half: they share it.",
    "mapstamp.svg": "Stamp example: a bottle held by two strings with a little wheel, drawn in a circle; an empty circle to practise in.",
    "bom.svg": "What you need: every printed part drawn alone with its number: 2 wheels, 2 blocks, 3 M pins, 1 bottle hook, "
               "1 string hook, 1 gauge tube and 1 gauge slider.",
    "cad-pulleys.svg": "Two pulleys: a block with a wheel on a pin, hook end up, and another one hook end down.",
    "cad-b.svg": "Set-up B: the bottle hangs from one wheel at the top, and the gauge pulls the string down at the side.",
    "cad-c.svg": "Set-up C: the bottle hangs on a moving wheel, held by two strings; the string goes over the top wheel to the gauge.",
    "cad-c-story.svg": "Set-up C: the bottle hangs on a moving wheel, held by two strings; the string goes over the top wheel and down to the gauge, out to the right.",
    "cad-c-pull.svg": "Set-up C while pulling: the bottle hangs on a moving wheel, held by two strings; the string goes over the top wheel and down to the gauge, low and out to the right.",
    "life-flag.svg": "A flagpole: the rope runs up to a small wheel at the top and back down; pulling one side down sends the flag up the other.",
    "life-crane.svg": "A building crane: the cable runs over wheels in the trolley and round wheels in the hook block; four strands share the crate's weight and lift it.",
    "life-well.svg": "An old well: a bucket hangs on a rope over a wheel under a little roof; pulling the other end of the rope down lifts the bucket.",
    "life-line.svg": "A washing line looped round two wheels between two windows: pulling the top strand one way moves the washing on the bottom strand the other way.",
}

# comic pages, cover, strips and colouring page carry their own <title> from tools/comic.py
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
    assert not missing, f"no alt text for {missing}"


if __name__ == "__main__":
    apply()
    print("alt text written")
