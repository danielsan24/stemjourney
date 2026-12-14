#!/usr/bin/env python3
"""AC-2 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 11) no alt text says which slot sounds higher, and no picture shows a note sign or a wiggle;
a figure that hides something says what it hides. The comic pages, cover, strips, map panel and activity carry their own
<title> from tools/comic.py (OWN_TITLE). Structure copied from content/FL-5/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    'bom.svg': 'The parts: one printed board (a start post on the left, three slots, post A and post B on the right, each post with a small root rib on its front, towards the slots; numbers cut along the near edge) and one printed bridge, a thin fin with a groove along its top and the letter M.',
    'parts-strip.svg': 'Parts for the build: one board, one bridge, one checked rubber band and one empty box.',
    'step-1.svg': 'Step 1: the empty box comes down onto the table on its biggest side.',
    'step-2.svg': 'Step 2: the board comes down onto the box, posts up, the cut numbers on your side, the start post on the left.',
    'step-3.svg': "Step 3: the slack rubber band is hooked round the start post; the close-up shows it at the post's foot, under the wide top, with the root rib between its two sides.",
    'step-4.svg': "Step 4, grown-up: one hand flat on the board, the other hand, cut at the wrist, pulls the band's end along the board towards post A.",
    'step-5.svg': "Step 5, grown-up: the band is hooked round post A; the close-up shows it at the post's foot, under the wide top, the root rib between its two sides. The band is drawn still.",
    'try-6.svg': 'Step 6: a fingertip pulls the band a little sideways in the middle; the other hand rests on the board. An ear with a question cloud: what you hear is not shown.',
    'try-7.svg': 'Step 7, seen from the side: one fingertip lifts the band near slot 90, higher than the bridge will stand; an arrow points up.',
    'try-8.svg': 'Step 8: the bridge goes straight down into slot 90 under the lifted band, foot down, groove up, across the board.',
    'try-9.svg': 'Step 9: the bridge stands in slot 90 with the band in its groove; the part between the start post and the bridge is shaded and ringed; a fingertip plucks in its middle, the other hand on the board. An ear with a question cloud.',
    'try-10.svg': 'Step 10: the bridge in slot 90; the part between the start post and the bridge is ringed; a fingertip plucks its middle. An ear with a question cloud.',
    'try-11.svg': 'Step 11: one hand flat on the board; the bridge, just out of slot 90, slides along to slot 60 with the band riding in its groove.',
    'try-12.svg': 'Step 12: the bridge in slot 60; the shorter part between the start post and the bridge is ringed; a fingertip plucks its middle. An ear with a question cloud.',
    'try-13.svg': 'Step 13: slot 90 and slot 60 with looping arrows between them, two more times; slot 60 is boxed.',
    'try-14.svg': "Step 14: a pencil under the card's slot 60 cell with its three signs, up, equals and down, none circled.",
    'try-15.svg': 'Step 15, 9 to 12: a box with 30, a question cloud and a pencil: write your guess.',
    'try-16.svg': 'Step 16: one hand flat on the board; the bridge slides from slot 60 to slot 30, the band riding in its groove.',
    'try-17.svg': 'Step 17: the bridge in slot 30; the short part between the start post and the bridge is ringed; a fingertip plucks its middle. An ear with a question cloud.',
    'try-18.svg': 'Step 18: slot 60 and slot 30 with looping arrows between them, two more times; slot 30 is boxed.',
    'try-19.svg': "Step 19: a pencil under the card's slot 30 cell with its three signs, none circled.",
    'try-20.svg': 'Step 20: the slots 90, 60 and 30 with an empty circle under each and a pencil: choose your own order.',
    'guess-higher.svg': 'Card A: the board, the bridge moving from slot 90 to slot 30 (dashed arrow), and an arrow pointing up.',
    'guess-same.svg': 'Card B: the board, the bridge moving from slot 90 to slot 30 (dashed arrow), and an equals sign.',
    'guess-lower.svg': 'Card C: the board, the bridge moving from slot 90 to slot 30 (dashed arrow), and an arrow pointing down.',
    'tick-cards.svg': 'The three guess cards again, A arrow up (higher), B equals (the same), C arrow down (lower), each with an empty tick box.',
    'why.svg': 'Two side views at the same scale. Left: the bridge in slot 90, a long plucked part with one ghost line, marked slow. Right: the bridge in slot 30, a short plucked part with three ghost lines of the same size, marked fast. The start post and the bridge are labelled.',
    'life-harp.svg': 'A harp standing in a room, nobody playing: strings of many lengths.',
    'life-violin.svg': 'A violin lying in its open case.',
    'life-piano.svg': 'The inside of an open piano, seen from above: wires of many lengths over a row of keys.',
    'life-voice.svg': 'A child humming, two fingers resting gently on the front of the throat.',
    'cad-dev-bare.svg': 'The board on its box, seen from the far side.',
    'cad-dev-free.svg': 'The board on its box, seen from the far side.',
    'cad-dev-90.svg': 'The board on its box, seen from the far side.',
    'cad-dev-60.svg': 'The board on its box, seen from the far side.',
    'cad-dev-30.svg': 'The board on its box, seen from the far side.',
    'cad-dev-60B.svg': 'The board on its box, seen from the far side.',
    'cad-dev-30B.svg': 'The board on its box, seen from the far side.',
    'cad-board.svg': 'The printed board.',
    'cad-bridge.svg': 'The printed bridge, standing.',
    'cad-bridge-flat.svg': 'The printed bridge, lying flat.',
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
