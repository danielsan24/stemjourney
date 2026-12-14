#!/usr/bin/env python3
"""FL-5 alt text (judge R): writes a <title> (role="img", aria-label) into each non-comic SVG; safe to re-run.
Before the result page (page 13) no alt text says which tilt fills the cup in fewer turns or where the spout is beside flag H;
a figure that hides something says what it hides. The comic pages, cover, strips, map panel and activity carry their own
<title> from tools/comic.py (OWN_TITLE)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    'card-a-held.svg': 'Card A: the low tray and the high tray, each with a gentle screw beside it. (as held in the story)',
    'card-b-held.svg': 'Card B: the low tray and the high tray, each with a steep screw beside it. (as held in the story)',
    'card-c-held.svg': 'Card C: a gentle screw by the low tray and a steep screw by the high tray. (as held in the story)',
    'bom.svg': 'The printed parts: one screw, one stand, one crank and one cup.',
    'cad-dev25.svg': 'The stand in the bowl with the screw at 25 and the cup slid in; the full jug on the rails.',
    'cad-dev45.svg': 'The stand in the bowl with the screw at 45 and the cup slid in; the full jug on the rails.',
    'cad-level-table.svg': "Seen at table height: the cup's rim is as high as the low tray's edge, the top of flag H as high as the high tray's edge.",
    'cad-level25.svg': "Seen at table height, the screw at 25: the spout's height beside the two trays' edges.",
    'cad-level45.svg': "Seen at table height, the screw at 45: the spout's height beside the two trays' edges.",
    'cad-pockets25.svg': 'The screw at 25 cut open along its length: water lies in pockets between the turns of the spiral, outlined and hatched.',
    'cad-screw-end.svg': "Looking into the still screw's open top end: the turns of the spiral inside the tube.",
    'cad-screw-held.svg': 'The printed screw with its crank, held out of the water.',
    'cad-table-lying.svg': 'The table: the screw with its crank lies on the table, out of its seats; the stand in the bowl with the full jug; the two trays.',
    'cad-table.svg': 'The courtyard table: the washing-up bowl with water, the stand with the full jug on its rails, the low seed tray and the high tray on its plank.',
    'guess-a.svg': 'Card A: the low tray and the high tray, each with a gentle screw marked 25 beside it. No water is drawn.',
    'guess-b.svg': 'Card B: the low tray and the high tray, each with a steep screw marked 45 beside it. No water is drawn.',
    'guess-c.svg': 'Card C: a gentle screw marked 25 by the low tray and a steep screw marked 45 by the high tray. No water is drawn.',
    'life-farm.svg': 'Long ago: a big wooden screw at a riverbank, turned by a farmer (a plain filled figure) who stands on the dry bank; water goes up to a field.',
    'life-grain.svg': 'On a farm: a long closed tube with a screw inside lifts grain from a heap up into a tall bin; nobody is near the machine.',
    'life-choc.svg': 'A chocolate fountain on a table: its centre tube is drawn cut open, with a screw inside that lifts the chocolate to the top; the chocolate runs down over three tiers. No people.',
    'life-works.svg': 'Two giant screws lie side by side in a long concrete channel at a water works; a motor house stands at the top.',
    'parts-strip.svg': 'Parts for the build: one screw, one stand, one crank and one cup; from home: the jug, a yoghurt pot, water and paper.',
    'step-1.svg': "Step 1: the stand goes down onto the bottom of the empty sink or bowl. The cup's place is drawn as a green ghost cup at the front; a green arrow labelled 'you' points to it from the child's side.",
    'step-2.svg': 'Step 2: the jug pours tap water into the bowl, beside the stand; the close-up shows the water just under the fill line.',
    'step-3.svg': 'Step 3: the jug under the tap, filled with water up to its 1 litre mark.',
    'step-4.svg': "Step 4: the full jug comes down onto the stand's two long side rails, behind the kerb, handle to the back.",
    'step-5.svg': 'Step 5: a yoghurt pot tops up the water, away from the jug; the close-up shows the water level with the fill line.',
    'step-6.svg': "Step 6: the crank goes onto the end of the screw's shaft, its arrows facing out (the arrow numbers 1 and 2 in badges beside the crank's outer face), until it clicks. The screw lies on paper, out of the water.",
    'step-7.svg': "Step 7: a grown-up's two hands slide the screw down through the window until its mouth sits on the two pins for 25. A round close-up, marked 25, shows the mouth on the two pins, which are ringed. Flag H is out of the picture.",
    'step-8.svg': "Step 8: the cup slides in from the front, tab towards you, onto its plates under the screw's top end, until it stops. Flag H is out of the picture.",
    'try-10.svg': 'Step 10: an eye looks into the cup; what is in the cup is hidden by a question mark.',
    'try-11.svg': "Step 11: the crank turns the way arrow 2 points, until a drop falls from the screw's top end into the cup.",
    'try-12.svg': 'Step 12: the screw has stopped (pause sign); a hand tips the cup over the water inside the bowl and empties it.',
    'try-13.svg': 'Step 13: the empty cup slides in from the front until it stops. Flag H is out of the picture.',
    'try-14.svg': "Step 14: an eye looks from straight in front along a dashed line to the top edge of flag H (tagged H). The screw's top end, with its spout and the crank, is hidden by a question mark.",
    'try-15.svg': 'Step 15: the crank turns the way arrow 2 points while the child counts 1, 2, 3, until the cup is full to its rim and a drop runs over its edge. No number is shown.',
    'try-16.svg': 'Step 16: a pencil over the empty results card, rows 25 and 45.',
    'try-17.svg': "Step 17: a grown-up's two hands slide the screw up along its length, out of the window. The cup is out; its plates are empty.",
    'try-18.svg': "Step 18: the screw's mouth rests against the two pins for 45 (round close-up, marked 45, the pins ringed); the tube is above the top seat, not yet in it.",
    'try-19.svg': "Step 19: a grown-up presses the screw down into the top seat's two horns until it clicks; the hands cover the top of the screw.",
    'try-20.svg': 'Step 20: the water is brought level with the fill line (close-up); the yoghurt pot stands beside the bowl.',
    'try-21.svg': 'Step 21: the empty cup slides in from the front until it stops. Flag H is out of the picture.',
    'try-22.svg': "Step 22: an eye looks from straight in front along a dashed line to the top edge of flag H (tagged H). The screw's top end, with its spout and the crank, is hidden by a question mark.",
    'try-23.svg': 'Step 23: the crank turns the way arrow 2 points while the child counts 1, 2, 3, until the cup is full to its rim and a drop runs over its edge. No number is shown.',
    'try-24.svg': 'Step 24: a pencil over the empty results card, rows 25 and 45.',
    'try-9.svg': "Step 9: a hand turns the crank's knob 10 times the way arrow 1 points. The cup is seen from the side, so its inside does not show.",
    'why.svg': 'The screw cut open, turning the way arrow 2 points; the water in the pockets is outlined and hatched. At 25: big pockets of water; the spout is below the top of flag H (tagged H). At 45: small pockets; the spout is above the top of flag H.',
}

OWN_TITLE = ['activity.svg', 'comic-1.svg', 'comic-2.svg', 'comic-3.svg', 'comic-4.svg', 'comic-5.svg', 'cover.svg', 'facts.svg', 'kit.svg', 'mapmark.svg', 'whoswho.svg']


def esc(t):
    return t.replace("&amp;", "&").replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def apply(folder=HERE):
    for name, alt in ALT.items():
        p = os.path.join(folder, name)
        if not os.path.exists(p) or not alt:
            continue
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"<title>.*?</title>", "", t, flags=re.S)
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
