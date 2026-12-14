#!/usr/bin/env python3
"""MC-1 alt text: writes a <title> (plus role="img" and aria-label) into each SVG, so every picture carries a
text description once it is inlined in the booklet HTML. Called at the end of make_figs.py and make_panels.py;
safe to re-run (it replaces any earlier title). Same pattern as content/MC-2/illustrations/alt_text.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {

    "predict-same.svg": "Picture A: the big gear and the small gear, each with a curved arrow. Both arrows go round "
                        "anticlockwise, each with two arrowheads: the same way.",
    "predict-opposite.svg": "Picture B: the big gear and the small gear, each with a curved arrow. The big gear's arrow "
                            "goes anticlockwise, the small gear's clockwise, each with two arrowheads: opposite ways.",
    "parts.svg": "All the printed parts in a row: the board, gear 45, gear 30, gear 15, three pins and the crank knob.",
    "step-1.svg": "Step 1: a pin held above the big gear, with an arrow down into the gear's middle hole. The number 45 "
                  "on the gear's spoke is drawn dark; a boxed 45 with a line to just beside it says '45 on top'; a second line points at the cut-out arrow. "
                  "Parts for this step: gear 45 x1, pin x1.",
    "step-2.svg": 'Step 2: the board seen from above. The big gear on its pin from step 1 sits in the hole by triangle 45, its cut-out arrow pointing at the triangle; a bold arrow pushes on the pin. The small numbers cut into the board (45, 15, T30, T15) are where they are on the real board; a white box with a line names 45, the hole used now. Parts for this step: the gear 45 on its pin from step 1 x1, board x1.',
    "step-3.svg": "Step 3: a pin held above the small gear, with an arrow down into the gear's middle hole. "
                  "Parts for this step: gear 15 x1, pin x1.",
    "step-4.svg": 'Step 4: the board from above with the big gear in place. The small gear, on its pin, waits below hole 15, its white arrow pointing at the hole; a bold arrow shows it going in, and a dashed line runs on to triangle 15. A round magnified close-up shows the small gear seated in hole 15, its white arrow pointing at triangle 15. A white box with a line names 15, the number cut into the board beside the triangle. Parts for this step: the small gear on its pin, from step 3, x1.',
    "step-5.svg": "Step 5: the finished pair from above: big gear in hole 45, small gear in hole 15, both "
                  "arrows on their triangles, and the knob standing in the big gear's small hole, with a push arrow. "
                  "Parts for this step: knob x1.",

    "try-it.svg": "Try it: the pair from above with the knob in the big gear and a curved arrow round the big gear "
                  "(one slow turn, anticlockwise). The small gear's white arrow is drawn large. Labels with lines: 'start and stop here' points at triangle 45; "
                  "'count this arrow' points at the small gear's arrow.",
    "train.svg": 'Try it step 5, picture 5c, and 9-12 Row 3: the three-gear train from above: gear 45 in hole 45 with the knob, gear 30 in hole T30 in the middle, gear 15 in hole T15; every arrow points at its triangle. Bold arrows push on the T30 and T15 pins; white boxes with lines name T30 and T15, the numbers cut into the board. No turning arrows are drawn.',
    "row2.svg": 'Row 2 from above: gear 30 in hole T30 with the knob in its small hole, and gear 15 in hole T15; both arrows on their triangles. White boxes with lines name T30 and T15, the numbers cut into the board. Hole 45 is empty.',
    "remove-pin.svg": "Try it step 5, picture 5a: taking a pin out. The board is cut away through hole 15, seen from the front, so the pin's split tail shows under the board. Two arrows press the two tail tips together, labelled squeeze; an arrow beside the pin points up, labelled pull.",
    "gear30-pin.svg": "Try it step 5, picture 5b: a pin held above the 30 gear, with an arrow down into the gear's middle hole. Parts: gear 30 x1, pin x1.",
    "why.svg": "Why it works: the big gear with a curved arrow going anticlockwise, labelled 1 turn, and the small gear "
               "with a curved arrow going clockwise, labelled 3 turns.",
    "why-train.svg": "Why it works, the contrast picture: the three-gear train from above. The big gear turns anticlockwise, "
                     "labelled 1 turn; the middle 30 gear turns clockwise; the small gear turns anticlockwise, the same way "
                     "as the big gear, labelled still 3 turns.",

    "stamp.svg": "Stamp example: a big circle with a clockwise arrow over its top and a small circle with an anticlockwise "
                 "arrow under it (opposite ways) and three tick marks below them (one for each turn counted), in a dashed circle; "
                 "Coil's silver trail; an empty circle to practise in.",

}
# 12-page comic booklet (cv2): new non-comic pictures. Comic pages, cover, strips and colouring page carry their own
# <title> from tools/comic.py, so they are listed in OWN_TITLE and not overwritten here.
ALT.update({
    "bom.svg": "What you need: every printed part drawn alone with its number: 1 board, 1 gear 45, 1 gear 30, 1 gear 15, "
               "3 pins (size M), 1 crank knob.",
    "cad-dev-pair.svg": "The built pair: the big gear and the small gear on their pins in the board, "
                        "and the knob in the big gear.",
    "cad-dev-train.svg": "The three-gear train: the big gear with the knob, the middle 30 gear and the small gear, in a row on the board.",
    "cad-g15-top.svg": "The small gear from above, with its white arrow.",
    "life-whisk.svg": "A hand whisk: a big gear on the handle turns two small gears that spin the beaters.",
    "life-bike.svg": "A bicycle: a chain joins the big gear at the pedals to a small gear on the back wheel.",
    "life-clock.svg": "A clock face, and a close-up of the gears inside: a small gear turns a middle gear, which turns a big gear. The small and the big gear have clockwise arrows, the same way, like the clock's two hands; the middle gear turns the other way.",
    "choice-knob45.svg": "Try this too, choice 1: the three-gear train from above with the knob in the big 45 gear, ringed in red.",
    "choice-knob30.svg": "Try this too, choice 2: the three-gear train from above with the knob in the middle 30 gear, ringed in red.",
    "life-spinner.svg": "A salad spinner: turning the handle on the lid turns gears that spin the basket fast.",
})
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
