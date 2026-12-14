#!/usr/bin/env python3
"""AC-1 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 11) no alt text says which straw sings highest, and no picture places a note by straw;
a figure that hides something says what it hides. The comic pages, cover, strips, map panel and activity carry their own
<title> from tools/comic.py (OWN_TITLE). Structure copied from content/FL-5/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    'bom.svg': 'The parts: one printed holder (a bar with a groove at the front, marks 1 to 8, and sockets 1 to 8 behind it), and eight straws cut by a grown-up, each a different length, each with a colour stripe near one end.',
    'parts-strip.svg': 'Parts for the build: one holder and eight straws cut by a grown-up, each with a colour stripe near one end.',
    'setup.svg': 'The holder lies flat on the table: its groove at the front, towards you, and its wall at the left end of the groove.',
    'step-1.svg': 'Step 1: one straw lies in the groove; the close-up shows its striped end touching the wall at the left.',
    'step-2.svg': "Step 2: the straw's other end reaches a mark line; the close-up rings the digit under that mark, with a question mark: you say the number.",
    'step-3.svg': 'Step 3: a hand, cut at the wrist, holds the straw above the socket with the same digit (ringed), the striped end down; an arrow points into the socket.',
    'step-4.svg': 'Step 4: all eight straws stand in sockets 1 to 8, their tops stepping down from left to right. Nothing is played.',
    'try-5.svg': 'Step 5: two hands, cut at the wrist, hold the holder by its ends; closed lips round the top of straw 1, an arrow blowing into it. What you hear is not shown.',
    'try-6.svg': 'Step 6: a speech bubble with a note or a puff cloud, and a pencil over an empty card: say or write which.',
    'try-7.svg': 'Step 7: the lower lip rests at the top of straw 1 and a dashed arrow blows across its top; one note symbol beside it.',
    'try-8.svg': 'Step 8: straws 1 and 8 are marked, with arrows back and forth between them, three times. No note is drawn higher or lower.',
    'try-9.svg': 'Step 9: a pencil over an empty card cell: 1 or 8?',
    'try-10.svg': 'Step 10: an arrow runs along the tops from straw 1 to straw 8: play them in order.',
    'try-11.svg': 'Step 11: a pencil over an empty card with two cells: highest and lowest.',
    'try-12.svg': 'Step 12: two straws are ringed, with straws between them.',
    'try-13.svg': 'Step 13: the two ringed straws, a question cloud and a pencil: write your guess.',
    'try-14.svg': 'Step 14: the two ringed straws are played three times each; one note symbol of the same size at the same height over each.',
    'try-15.svg': 'Step 15: a pencil over an empty card cell: higher?',
    'try-16.svg': 'Step 16, 9 to 12: straws 1 and 8 are ringed, with a question cloud.',
    'guess-a.svg': 'Card A: the holder with its eight straws; the longest straw is ringed. No music note.',
    'guess-b.svg': 'Card B: the holder with its eight straws, with equals signs between the straws. No music note.',
    'guess-c.svg': 'Card C: the holder with its eight straws; the shortest straw is ringed. No music note.',
    'circle-cards.svg': 'The three guess cards again, A the longest straw ringed, B equals signs, C the shortest straw ringed, each in a box to circle.',
    'why.svg': 'Straw 1 and straw 8 at the same scale, each closed at the bottom, with one wave shape inside from the closed bottom to the open top; a dashed arrow blows across each top. Beside straw 1 a slow, wide wobble trace (slow, low); beside straw 8, half as long, a fast, tight trace over the same time (fast, high).',
    'cad-dev-teo.svg': 'The holder with eight straws standing in it, blue stripes.',
    'cad-dev-pia.svg': 'The holder with eight straws standing in it, green stripes.',
    'cad-dev-mira.svg': 'The holder with eight straws standing in it, orange stripes.',
    'cad-dev-front.svg': 'The holder with eight straws, seen from the front.',
    'cad-holder.svg': 'The empty printed holder.',
    'life-bottle.svg': 'A plastic bottle with some water in it stands on a table; a dashed arrow passes across its open top; one music note. No person.',
    'life-recorder.svg': 'A recorder held by two hands, cut at the wrist; two fingers near its bottom end are lifted off their holes.',
    'life-chimes.svg': 'Wind chimes under a porch roof: six metal rods of different lengths hang from a bar; wind lines beside them.',
    'life-xylophone.svg': 'A xylophone: seven wooden bars of different lengths in a row on a frame, a beater resting on it.',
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
