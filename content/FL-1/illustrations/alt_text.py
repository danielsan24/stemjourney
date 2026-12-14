#!/usr/bin/env python3
"""FL-1 alt text: writes a <title> (plus role="img" and aria-label) into each technical SVG, so every picture carries
a text description once it is inlined. Called at the end of make_figs.py and make_comic.py; safe to re-run.
Before the result page (9) no alt text names the swirl's result or how it works."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "kit.svg": "What you need: the printed connector x1 (with the letter M); from home: plastic bottle x2, water (about 1 litre, "
               "a jug), tape (about 30 cm), a timer for ages 9 to 12.",
    "step-1.svg": "Step 1: a jug held by a hand pours water into one plastic bottle standing in the sink; a mark shows the level of "
                  "about 1 litre. Parts for this step: plastic bottle x1, water about 1 litre.",
    "step-2.svg": "Step 2: a small full bottle and a round close-up of its neck. The tape is one wide band round the neck, its top "
                  "edge just below the rim; the top of the bottle stays clear. Two curved arrows go round the neck, clockwise "
                  "seen from above: 2 turns. Parts for this step: tape, 2 turns.",
    "step-3.svg": "Step 3: the connector, letter M at the front, held by a hand above the taped neck of the full bottle; an arrow "
                  "shows it going down onto the neck and a curved arrow shows it turning clockwise seen from above. "
                  "Parts for this step: connector x1.",
    "step-4.svg": "Step 4: a small empty bottle and a round close-up of its neck. The tape is one wide band round the neck, its "
                  "top edge just below the rim; the top of the bottle stays clear. Two curved arrows go round the neck, "
                  "clockwise seen from above: 2 turns. Parts for this step: plastic bottle x1, tape.",
    "step-5.svg": "Step 5: the empty bottle, neck down, held by a hand above the connector, which is screwed on the full bottle "
                  "below; an arrow shows it going down into the connector and a curved arrow shows it turning. Parts for this "
                  "step: the empty bottle from step 4.",
    "ready.svg": "Ready: the two bottles joined by the connector stand in the sink, the full bottle at the bottom. A round "
                 "close-up shows the connector between the two necks.",
    "try-1.svg": "Try it step 1: the joined bottles in the sink, full bottle at the bottom, with two curved arrows round the "
                 "middle: flip them over.",
    "try-2.svg": "Try it step 2: the joined bottles after the flip, the full bottle now on top; two hands hold the joined necks. A "
                 "round close-up of the connector shows a few big bubbles at the hole. Nothing else is shown.",
    "try-3.svg": "Try it step 3: the same, hands on the joined necks, and the count: 1, 2, 3 and so on. The top bottle is drawn "
                 "full; no time or level is shown.",
    "try-4.svg": "Try it step 4: three pictures of the joined bottles, full on top, numbered 1, 2 and 3: try 2 and try 3.",
    "try-5.svg": "Try it step 5: the joined bottles in the sink, full bottle at the bottom, with two curved arrows: flip them again.",
    "try-6.svg": "Try it step 6: hands hold the joined necks; a circular arrow goes round the top bottle and a 5 in a sun circle: "
                 "swirl 5 smooth circles. The top bottle is hidden under a question-mark cloud.",
    "try-7.svg": "Try it step 7: hands hold the joined necks still; start counting: 1. The top bottle is hidden under a "
                 "question-mark cloud.",
    "try-8.svg": "Try it step 8: count 1, 2, 3 and so on until the top bottle is empty. The top bottle is hidden under a "
                 "question-mark cloud.",
    "try-9.svg": "Try it step 9: three pictures of the joined bottles, numbered 1, 2 and 3, each top bottle under a question-mark "
                 "cloud: try 2 and try 3 with a swirl.",
    "guess-a.svg": "Picture A: the joined bottles, full on top, with the swirl sign (a flat circular arrow round the top), a clock "
                   "with no hands, and a hare: swirl, quicker.",
    "guess-b.svg": "Picture B: the joined bottles, full on top, with the swirl sign (a flat circular arrow round the top), a clock "
                   "with no hands, and a snail: swirl, slower.",
    "guess-c.svg": "Picture C: the joined bottles without the swirl sign, an equals sign, and the joined bottles with the swirl "
                   "sign: the same.",
    "mira-log.svg": "Mira's Logbook page: no swirl: 41 s, 38 s, 44 s; in order: 38, 41, 44, with 41 circled. Her swirl row is "
                    "covered by her hand in a striped sleeve, labelled next!",
    "why-glug.svg": "No swirl, glug, glug: the connector cut open between the two bottles. Water waits above the hole while one "
                    "big air bubble goes up through it; an arrow points up.",
    "why-tornado.svg": "Swirl: the connector cut open between the two bottles. In the top bottle the water spins down round the "
                       "inside wall (blue arrows) and a clear air tunnel runs down the middle, with a red arrow pointing up.",
    "stamp.svg": "Worked example for circle 7: a bottle with a tornado inside and an arrow up the middle.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "mapmark.svg", "activity.svg", "whoswho.svg", "comic-1.svg", "comic-2.svg", "comic-3.svg",
             "comic-4.svg", "comic-5.svg", "life-plughole.svg", "life-watercan.svg", "life-weather.svg", "life-bigbottle.svg"}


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
