#!/usr/bin/env python3
"""AC-3 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 11) no alt text says which bob makes more swings or whether the row is together at 10 s;
a figure that hides something says what it hides. The comic pages, cover, strips, map panel and activity carry their own
<title> from tools/comic.py (OWN_TITLE). Structure copied from content/AC-1/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    'bom.svg': 'The printed parts, each with its count: two stands, two beam halves, six bobs (round discs with a hook slot and a middle hole), one heavy bob with a ring mark, and one gauge, a long strip with lines.',
    'parts-7.svg': 'Parts for steps 1 to 6: six bobs, one gauge, and the frame, built and set by a grown-up, with its six empty string loops.',
    'step-1.svg': 'Step 1: one bob hangs on loop 1, under the beam; the close-up shows the string loop sitting at the top of the bob\'s slot.',
    'step-2.svg': 'Step 2: six bobs hang still in a row, each on its own loop; an arrow points at the loop of the last bob on the right.',
    'step-3.svg': 'Step 3: the gauge is held upright in front of bob 1, its top edge pressed up flat under the beam; an arrow points up.',
    'step-4.svg': 'Step 4: an eye level with line 1 looks straight through the gauge\'s window, along a dashed line; the close-up shows line 1 and bob 1\'s middle hole behind the window, with a question mark: does it cross?',
    'step-5.svg': 'Step 5: the gauge in front of bob 6, an eye level with it looking straight across. Check bobs 2 to 6 the same way.',
    'step-6.svg': 'Step 6: seen from the side, a chair in front of the table; the eye at the chair is one ruler-length, 30 cm, from the bobs.',
    'try-7.svg': 'Step 7: a hand, cut at the wrist, holds bob 1 pulled 6 cm towards you; an arrow shows the pull. One by one. No bob swings yet.',
    'try-8.svg': 'Step 8: a card with a question mark covers the row of bobs; a timer shows 10; an eye watches. What you see is not shown.',
    'try-9.svg': 'Step 9: the six bobs hang still and a big question mark asks how to let them all go at once.',
    'try-10.svg': 'Step 10: a ruler lies flat against the fronts of all six bobs, pushing them back a little in one line; an arrow shows it pulled down and back towards you.',
    'try-11.svg': 'Step 11: bob 1 is ringed and a timer shows 10: count its swings. No number is given.',
    'try-12.svg': 'Step 12: bob 1 is ringed again, two more times, with the timer at 10.',
    'try-13.svg': 'Step 13: bob 6 is ringed, three times, with the timer at 10.',
    'try-14.svg': 'Step 14: a card with a question mark covers the row; the timer shows 10; an eye watches: are they together?',
    'guess-a.svg': 'Card A: the frame with six bobs hanging still; bob 1, on the longest string, is ringed.',
    'guess-b.svg': 'Card B: the frame with six bobs hanging still; bob 6, on the shortest string, is ringed.',
    'guess-c.svg': 'Card C: two bobs side by side with an equals sign between them: the same.',
    'circle-cards.svg': 'The three guess cards again: A bob 1 ringed, B bob 6 ringed, C two bobs with an equals sign, each in a box to circle.',
    'why.svg': 'Bob 1 on a long string and bob 6 on a short string, from the side, at the same scale, each pushed back the same 2 cm (dashed). The short string\'s curve is steeper. Under bob 1, 14 tally marks for 10 seconds; under bob 6, 19.',
    'heavy.svg': 'The frame with the heavy bob, with its ring mark, hanging on loop 3 in place of bob 3; nothing swings.',
    'cad-frame.svg': 'The printed frame with six bobs hanging still.',
    'cad-frame-back.svg': 'The printed frame with the six bobs pushed back a little, in one line.',
    'cad-frame-empty.svg': 'The printed frame with its six empty string loops.',
    'cad-bob.svg': 'One printed bob.',
    'cad-gauge.svg': 'The printed gauge.',
    'cad-stand.svg': 'One printed stand.',
    'cad-beam.svg': 'One printed beam half.',
}

OWN_TITLE = ['activity.svg', 'comic-1.svg', 'comic-2.svg', 'comic-3.svg', 'comic-4.svg', 'comic-5.svg', 'cover.svg', 'facts.svg',
             'mapmark.svg', 'whoswho.svg']


def esc(t):
    return t.replace("&amp;", "&").replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def apply(folder=HERE):
    for name, alt in ALT.items():
        p = os.path.join(folder, name)
        if not os.path.exists(p) or not alt:
            continue
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"<title>.*?</title>", "", t, count=1, flags=re.S)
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
