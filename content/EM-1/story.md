---
exp_id: EM-1
title: "The Invisible Pull Maze"
band: [6-8, 9-12]
adventure: 21      # the station ordinal (cover 'Adventure 21', map circle 21)
week: 26
tier: core
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py EM-1); words from content/EM-1/script.md after the stage 2C fixes (judges/logs/EM-1/script_review_fixes.md); comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (cadfig.py: the CAD solids of experiments/EM-1/cad/em_1.py, turned to their use pose)."
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the maze on the Hum Room table, R at the start, the wand under the card; no tiles, no result), Explorer's Question, facts, Guess · Watch · Explain"
  2: "What you need: who's who, parts tray from the CAD, Needed / Top-up / Nice to have; Grown-up check (plan, printing, test the coin, cork and foil, sealing at the print pause)"
  3: "Grown-up check, continued (clear the prints, test fit, card, set-up, supervision, magnet, check before every session, under 3, story hazards, what to expect, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Rosa's rota slides down the steel door; the thick holder; to the Hum Room)"
  5: "comic part 1, panels 5-8 (the Hum Room, everyone named; the wand; the maze; Guess first; Mira's sketch)"
  6: "comic part 1, panels 9-12 (three stacks; three guesses on cards; Go!) + Guess first!"
  7: "Build it, steps 1-4 + check"
  8: "Try it 1: the capsules, steps 5-8, the capsule table + If it doesn't work"
  9: "Try it 2: the stacks, steps 9-14, the stack table; 9-12 steps 15-20"
  10: "What did you find? (my pull card, Rosa's rota) + 9-12 Logbook + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (C won't move; the sort; R follows; 4 tiles: it stays)"
  12: "comic part 2, panels 17-20 (Best Wrong Guesses; recall; thin sheet alone holds; Next Pull)"
  13: "Well done + map (circle 21, trail to 22); the science of the pull (gap contrast); Try this too; Show someone"
  14: "Magnets in everyday life (4 tiles) + the maze puzzle (type M)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 line; the child points at A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written; not generated)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "magnet, pull (the cover: the wand under the card, a capsule on top)", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "rota (panel 1, the sheet on the steel door), thick holder (panels 1-3, drawn in Rosa's hand beside the thin sheet), wand (panel 6, Ines holds it up), maze, capsule (panel 7, the row of five), stack, runner (panel 9: three stacks and capsule R beside them)", task: "follow the story; choose a guess (p6)"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points at a card", new_words: "cross (cards A, B and C: a green round tick or a red square cross under each stack)", task: "point to a card, say or write it"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "rim frame, card walls (the parts strip and steps 1-4), three dots (the check picture's zoom circle), tile, edge (steps 10-12)", task: "one action per step, each pictured; tick the tables"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", task: "tick a card, circle capsules, tick stacks; circle thin sheet or thick holder"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line with a space)", task: "three short answers and the stack numbers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "millimetres (panel 16, Mira's ruler beside the stack), Best Wrong Guesses (panel 18, Mira's star page), gap (panel 19)", task: "follow the result in the children's words"}
  - {block: "Well done, science, Try this too, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 21 (the map picture beside it), gap (the two-part picture: short gap, long gap), steel (the science line)", task: "draw; listen; choose one change; show someone"}
  - {block: "Everyday life and maze p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "cupboard, recycling (each with its tile picture), harbour (the maze's end picture)", task: "listen and talk; draw the boat's path"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg, illustrations/comic-1.svg ... comic-5.svg, illustrations/guess-a.svg, guess-b.svg, guess-c.svg, illustrations/parts-7.svg, step-1.svg ... step-14.svg, check.svg, tick-cards.svg, mapmark.svg, stamp.svg, why.svg, life-fridge.svg, life-cupboard.svg, life-recycling.svg, life-pencilcase.svg, activity-scene.svg, activity.svg]
reading_check:   # GENERATED by tools/reading_check.py EM-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 12, "p4 6-8": 39, "p5 6-8": 52, "p6 6-8": 41, "p6 9-12": 13, "p10 6-8": 60, "p10 9-12": 96, "p11 6-8": 43, "p12 6-8": 56, "p13 6-8": 60, "p13 9-12": 131, "p14 6-8": 25}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 1.0, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 343, "sentences": 24, "max_sentence": 50, "fk": 5.6, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 182, "sentences": 5, "max_sentence": 118, "fk": 15.3, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 783, "sentences": 53, "max_sentence": 43, "fk": 5.4, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 39, "sentences": 9, "max_sentence": 9, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 52, "sentences": 10, "max_sentence": 12, "fk": 1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 41, "sentences": 11, "max_sentence": 6, "fk": 1.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 22, "sentences": 7, "max_sentence": 6, "fk": -2.0, "note": "grown-up reads the 6-8 line; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 13, "sentences": 2, "max_sentence": 8, "fk": -0.3, "note": "grown-up reads the 6-8 line; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 132, "sentences": 16, "max_sentence": 19, "fk": 1.8, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 125, "sentences": 21, "max_sentence": 13, "fk": 1.7, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 126, "sentences": 18, "max_sentence": 19, "fk": 3.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 286, "sentences": 46, "max_sentence": 19, "fk": 1.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "count", "band": "6-8", "words": 19, "sentences": 3, "max_sentence": 10, "fk": 1.8, "note": ""}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 60, "sentences": 12, "max_sentence": 9, "fk": 1.9, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 96, "sentences": 12, "max_sentence": 15, "fk": 2.6, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 52, "sentences": 5, "max_sentence": 20, "fk": 5.9, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 43, "sentences": 10, "max_sentence": 8, "fk": 1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 56, "sentences": 11, "max_sentence": 11, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 17, "sentences": 3, "max_sentence": 7, "fk": 3.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 32, "sentences": 4, "max_sentence": 11, "fk": 1.9, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 13, "block": "show", "band": "6-8", "words": 11, "sentences": 2, "max_sentence": 8, "fk": 2.6, "note": ""}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 28, "sentences": 6, "max_sentence": 8, "fk": 0.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 5, "sentences": 1, "max_sentence": 5, "fk": -1.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 31, "sentences": 3, "max_sentence": 13, "fk": 3.7, "note": "grown-up reads aloud to 6-8 (two short sentences); 9-12 alone"}
    - {"page": 13, "block": "show", "band": "9-12", "words": 21, "sentences": 2, "max_sentence": 14, "fk": 5.4, "note": ""}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 74, "sentences": 9, "max_sentence": 16, "fk": 2.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 65, "sentences": 9, "max_sentence": 19, "fk": 3.7, "note": "adult helper"}
    - {"page": 14, "block": "comic bubbles and captions (activity-scene.svg)", "band": "6-8", "words": 6, "sentences": 1, "max_sentence": 6, "fk": -1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 0}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 60, "sentences": 12, "max_sentence": 9, "fk": 1.9, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 19, "sentences": 2, "max_sentence": 10, "fk": 2.4, "note": "page text"}
---

+++ page cover

<p class="adv">Adventure 21 · The Courtyard · EM-1 Magnets</p>

# The Invisible Pull Maze

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
How far can a magnet's pull reach through card?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

**Needed:** card/cardboard, 1 to 2 mm thick (cereal box): two 140 × 140 mm squares (one spare), six 20 × 80 mm strips and six 60 × 60 mm squares · scissors (grown-up only) · tape: about 1 m · coins: one 1, 2 or 5 cent coin (the runner; or a steel washer at most 21 mm wide and 5 mm thick, tested on the magnet) and one 10 cent coin (capsule C) · paper clips: 1, at most 32 mm (capsule P) · aluminium foil: a flat disc, at most 24 mm across, 5 mm thick (capsule F) · card pad: 17 mm squares taped, at most 5 mm thick (capsule K) · a ruler (9–12 only: measure the stack).

**Top-up:** 1 disc magnet, Ø 25 × 5 mm, about 3.02 EUR. It stays sealed in the wand and is kept for later episodes. Every part has one size: no S, M or L.

**Nice to have:** pencils (write, or say it) · journey map, A3 or 2 × A4 (mark circle 21) · markers (map and page 14) · yoghurt pots (keep the parts).

::: grown-up Grown-up check

**Plan.** Essential: up to page 13, except Try this too. Another day: Try this too and page 14. Pause? After step 8: wand and capsules in their closed box, out of reach of small children; go on at step 9. **Times:** print a day ahead, about 2.79 h, 88.9 g (model estimates); card pad, foil and sealing at the print pause 10 min; test fit 2 min; card 10 min; set-up 5 min; session 40 min (6–8) or 50 min (9–12); clean-up 3 min. Try this too is not in these times.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/EM-1/`: `bed_220mm/` (2 plates) for a bed of 220 mm or more, `bed_180mm/` (3 plates) for an A1 mini.

**Test the runner coin first,** before you print: hold it near the magnet: it must jump to it. If not, try another coin or a steel washer.

**Before you print (5 min):** cut 17 mm card squares and tape them into a pad at most 5 mm thick. Press foil into a flat disc, at most 24 mm across and 5 mm thick.

**Seal the magnet and the capsules at the print pause (you only).** In the slicer preview of the plate with the wand and capsules, move the layer slider to 6.2 mm, right-click and choose Add pause. Paused, nozzle parked: lay each item flat in its capsule: tested coin R, clip P, 10 cent coin C, foil F, card pad K. Last, the magnet goes in the wand's pocket. Keep it away from the capsules (it pulls coin R and the clip) and from the printer's steel parts, and your fingers out of its way: it can pinch. Nothing may stick up above the pocket rim. The nozzle and bed stay hot: touch only the parts. Resume: the printer closes the pockets. Children never handle the magnet, the coins or the clip loose. The magnet stays inside the wand from then on.

:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued

**Clear the prints:** peel off any brim or loose strings with your fingers only, no blade. The wand holds to a steel print sheet: flex the sheet to free it; never pry at its head.

**Test fit (2 min), right after printing,** so a reprint is done before session day. Lay any 140 × 140 mm piece of card (or the card square, if cut) on the rim frame: it must rest flat on the rim on all four sides. Shake each capsule: nothing rattles out and no pocket is open. Slide the wand under the card, three dots up: it must pass under the frame's sides. Set capsule R on the card above the wand: it must follow. If not, the pause was missed or the coin is not steel: print a new R and wand. A new part is printed before the next session, never during it.

**The card (10 min), the day before.** You cut, never the child (9–12 may use child-safe scissors with you present). Cut the two big squares, the six strips and the six small squares. Fold each strip along its length into an L: that is a card wall with a foot. Bin the offcuts.

**Session day, set-up (5 min).** Put the rim frame on a clear table, away from the printer, phones and bank cards. Lay out the card, the card walls, the card squares, the tape, the four tiles, the five capsules, the wand and a pencil; for 9–12 also a ruler. Tear ten 5 cm tape strips.

**While you test: stay with your child for the whole session.** **You do:** print, test the coin, seal, cut the card and the card pad, tear the tape, test the fit, set up, and stay with the child. **The child does:** builds the maze and presses the tape down, guesses, steers, tests the capsules and the stacks, records and explains (or says it while you write).

**The magnet.** One magnet only, Ø 25 mm, sealed inside the wand. No other magnet is out during the session. It can pinch skin against steel: no finger between the wand and any steel. Keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant.

**Check before every session:** look over each capsule's lid, the wand's head and the rim frame's legs for cracks. A broken bit: bin it straight away. **Stop if** a capsule or the wand cracks or opens, or a leg of the rim frame snaps: put everything away, and keep loose coins, the clip and the magnet from the child. A capsule that opens is never used again; print a new one before the next session.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped leg or a cracked lid, and keep the capsules and the wand in a closed box out of reach; the capsules hold coins, a paper clip and foil. Every whole part is bigger than 30 mm; the coins, the clip, the foil and the card pad stay sealed inside the capsules. Capsules never go in a mouth.

**In the story,** Signora Rosa hangs her rota on a steel door with her own magnet, and the printer runs with the children away from it. At home, the magnet stays in the wand, and the children stay away from the running printer.

**What to expect (only for you).** Capsules P and R follow the wand; C, F and K never move. On the card and on 1 tile, runner R follows; on 4 tiles it stays put. The pull lets go at a stack of about 11 to 16 mm (model estimate); the 2-tile stack is near that edge and can go either way. Step 5: if the child picks capsule C, it does not move: let it surprise.

**Clean-up (3 min), straight after the session:** count the five capsules back into the box. Keep the wand, the tiles and the capsules for later episodes, in a closed box away from phones and out of reach of children under 3. Broken bits go in the bin. The card goes in the recycling.

**Ask, don't tell.** Let the child steer and test; don't take over. At the guess, ask: "Which stacks will it cross? Why do you think so?" When capsule C does not move, let it surprise, then give the smallest hint: "Is the wand still pulling? Try another capsule." Let the child explain first, before you read page 13 together. Link back: "When we weighed things, how did we make it fair?" Next day, ask: "Where else does a magnet hold something?"

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which stacks can the runner cross? Point to A, B or C. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
☐ **A**</div>
<div markdown="1">![](illustrations/guess-b.svg)
☐ **B**</div>
<div markdown="1">![](illustrations/guess-c.svg)
☐ **C**</div>
</div>

**9–12:** "My guess: R lets go at ___ mm, because ___." Say it or write it.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.upside{transform:rotate(180deg)}.wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## Build it

<span class="reader">grown-up reads</span> A grown-up stays with you. The magnet stays inside the wand. Keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant. The capsules stay shut: never open one. No finger between the wand and any steel.

![](illustrations/parts-7.svg){.strip}

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Stand the rim frame on the table, legs down.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Lay the card square on the frame, resting on the rim all round. Tape two corners.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Draw your maze path on the card. Use a pencil or a marker.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Tape the six card walls along your path. Their feet lie flat on the card. A grown-up tears the tape; you press it down.

</div>
</div>

![](illustrations/check.svg){.strip}

**Check:** the card lies flat. Hold the wand three dots up, touching the card. It slides under, from one side to the other.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.upside{transform:rotate(180deg)}.wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## Try it 1: the capsules

<span class="reader">grown-up reads</span> A grown-up stays with you. The magnet stays inside the wand. Keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant. The capsules stay shut: never open one. No finger between the wand and any steel.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-5.svg)

**5. Try it:** pick a capsule to try first. Pia picked C. Set yours on the card.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Hold the wand three dots up, flat on the card. Slide it slowly under your capsule. Does it follow?

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Guess for every capsule: capsule C, capsule P, capsule F, capsule K, capsule R. Pulled or not? Tick.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Test the others, one at a time, the same way.

</div>
</div>

| capsule | C | P | F | K | R |
|---|---|---|---|---|---|
| **my guess** |  |  |  |  |  |
| **pulled?** |  |  |  |  |  |


Circle the capsule you tried first. Tick it, or say it and a grown-up writes.

::: fix If it doesn't work
- **A capsule never follows?** Try every capsule. Use one that follows as your runner.
- **The runner follows, then stops at a wall?** Tape the wall's feet flat along their whole length.
- **The runner sticks, then jumps?** The card sags. Add a second card layer, resting on the rim.
- **The wand drags the card along?** Hold the wand lightly, flat under the card.
- **Answers change each time?** Keep the wand flat and touching the card, three dots up. Try three times.
- **Hard to reach under?** A grown-up holds the frame. Use either hand.
- **A capsule or the wand cracks or opens?** Stop. Put everything away. A grown-up keeps the loose bits. Ask a grown-up to print a new one before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.upside{transform:rotate(180deg)}.wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## Try it 2: the stacks

<style>.g13{display:grid;grid-template-columns:42mm 42mm 1fr;gap:1.5mm 4.6mm;align-items:start}.g13 figure.fig{margin:0 0 .6mm}.g13 figure.fig svg{max-height:none}.g13 table{margin:0}</style>

<span class="reader">grown-up reads</span> A grown-up stays with you. The magnet stays inside the wand. Keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant. The capsules stay shut: never open one. No finger between the wand and any steel.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Guess first: which stacks will runner R cross? Tick your guess in the table.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Put 1 tile on your path where you want a hill. Open side down, away from the walls.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Set R at one edge of the tile top.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Hold the wand three dots up. Slide it under the stack, from R's edge to the other edge. R reaches the other edge? It crossed. Three tries.

</div>
</div>

<div class="g13" markdown="1">
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Take R off. Add 1 more tile: 2 tiles. Do steps 11 and 12 again.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Take R off. Add 2 more tiles: 4 tiles. Do steps 11 and 12 again.

</div>
<div markdown="1">

| stack | 1 tile | 2 tiles | 4 tiles |
|---|---|---|---|
| **my guess** |  |  |  |
| **crossed: how many of 3?** |  |  |  |

</div>
</div>


### 9–12: where does it let go?

**Fair test:** the same runner, the wand flat on the card, the same slow slide, three tries.

**15.** Guess first: at how many mm will R let go? Write it in the Logbook on the next page.

**16.** Take R and 2 tiles off. 2 tiles are left.

**17.** Lay 1 card square on top.

**18.** Do steps 11 and 12 again.

**19.** R crosses? Do steps 17 and 18 again.

**20.** R stays? Measure the stack, from the card to the top, in mm. Write it in the Logbook on the next page.

R stayed on 2 tiles in step 13? Your stack is the 2 tiles: measure them. All six squares on and R still crosses? Measure that stack and write "more than". Do it three times.

Hard to read the ruler? A grown-up holds it; you read together.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.upside{transform:rotate(180deg)}.wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## What did you find?

### My pull card

<span class="reader">grown-up reads</span> Tick the guess card you picked.

![](illustrations/tick-cards.svg)

<span class="reader">grown-up reads</span> Which capsules were pulled? Circle them: C · P · F · K · R.

<span class="reader">grown-up reads</span> Which stacks did R cross 2 or 3 times? Tick them: 1 tile · 2 tiles · 4 tiles. Only once? Write "sometimes".

<span class="reader">grown-up reads</span> Was your guess right? Or "not sure yet"? That is a real answer.

<span class="reader">grown-up asks</span> What did you see? Did it change your mind?

::: count Signora Rosa's rota
<span class="reader">grown-up reads</span> Her magnet must hold the rota on the steel door. Thin sheet alone, or the thick holder? Circle one.
:::

<div class="nine-twelve" markdown="1">

### 9–12 Logbook

Your guess (step 15): R lets go at ___ mm.

Your three stacks (step 20): ___ mm, ___ mm, ___ mm. The middle one: ___ mm.

**Claim:** What did you see happen as the stack grew? ___

**Evidence:** Compare your middle stack with your guess. ___

**Reasoning:** Why did R let go on the taller stack? Use the gap and your middle stack in mm. ___

Mira's example, from a ramp test: "Claim: the car went farther on the steep ramp. Evidence: 3 of 3 tries. Reasoning: steeper ramp, more speed."

Write it, or say it and a grown-up writes.

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only, printed upside down).** Model estimates. R and P follow; C, F and K never move. R crosses 1 tile almost every time and never 4 tiles. The stack where R lets go is about 11 to 16 mm; the 2-tile stack can go either way.

</div>
:::
+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.8mm 0;padding:1mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish .box.grown-up{column-count:1;margin:1.2mm 0}.why2{display:grid;grid-template-columns:92mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.why2 figure.fig svg{max-height:none}.page.finish .bubbles{margin-top:1mm}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done, explorer! In circle 21, draw what you found. Then colour Coil's trail to circle 22. **9–12:** add "lets go at __ mm".
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the pull
<span class="reader">grown-up asks first</span> Why did R stay on 4 tiles?

<div class="why2" markdown="1">
<div markdown="1">![](illustrations/why.svg)</div>
<div markdown="1">

<span class="reader">grown-up reads</span> The magnet pulls the **steel** coin through the card. It does **not touch** it. A few more **millimetres of gap** make the pull **much weaker**.

</div>
</div>

**9–12:** The magnet pulls iron and steel. It does not pull the gold-coloured 10 cent coin, foil or card. Say your stacks and your capsules out loud: they are your evidence.
:::

::: grown-up Try this too (another day)
Another day, with a grown-up. The magnet stays inside the wand. Keep the wand at least 10 cm from phones, bank cards and anyone with a pacemaker or other implant. The capsules stay shut: never open one. No finger between the wand and any steel. A capsule or the wand cracks or opens? Stop. Put everything away. A grown-up keeps the loose bits.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Make a stack: 1 tile and card squares. You choose how many! Guess: will R cross? Find the tallest stack R crosses.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Change one thing in the stack test. 2 tiles on the card, R on top at one edge. Add one card square at a time; slide the wand under, three dots up, three tries. R stays? Measure the stack in mm. Change only one thing you name, such as the slide speed. Never another magnet; never open a capsule. Write your three new stacks here: ___ ___ ___. Was the middle one bigger or smaller than before?

</div>
</div>

::: show Show someone
<span class="reader">grown-up reads</span> Ask someone to guess which capsules are pulled. Then show them. **9–12:** Explain to someone why a brown 1, 2 or 5 cent coin is pulled. It is steel inside, with copper outside.
:::

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(2,1fr);gap:2.5mm}.page.life .tile{padding:1.5mm 2mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig svg{max-height:16mm}.page.life p{margin:0 0 1mm;line-height:1.35}.page.life .half-title{margin-top:1mm}.page.life figure.comic svg{max-height:none}</style>

<div class="half-title">Magnets in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-fridge.svg)

<span class="reader">grown-up reads</span> **Fridge door.** A magnet holds a drawing on the fridge. One sheet holds; a thick pile slides down.

</div>
<div class="tile" markdown="1">

![](illustrations/life-cupboard.svg)

<span class="reader">grown-up reads</span> **Cupboard door.** Some cupboard doors shut with a magnet. A steel plate sits on the door.

</div>
<div class="tile" markdown="1">

![](illustrations/life-recycling.svg)

<span class="reader">grown-up reads</span> **Recycling.** A big magnet lifts steel cans from the rubbish. Aluminium cans stay.

</div>
<div class="tile" markdown="1">

![](illustrations/life-pencilcase.svg)

<span class="reader">grown-up reads</span> **Pencil case.** Some pencil cases close with magnets inside. They pull through cloth.

</div>
</div>

<div class="half-title">The maze puzzle</div>

![](illustrations/activity-scene.svg){.comic}

<span class="reader">grown-up reads</span> Help Teo steer the paper-clip boat to the harbour. Draw its path with your finger or a pencil.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
