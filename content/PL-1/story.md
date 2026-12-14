---
exp_id: PL-1
title: "Draw the Shake"
band: [6-8, 9-12]
adventure: 32      # the station ordinal (cover 'Adventure 32', map circle 32)
tier: core
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py PL-1); words from content/PL-1/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders of experiments/PL-1/cad/pl_1.py via cadfig.py); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/PL-1/cad/oracle.json)"
pages:
  1: "cover: adventure line, title, cover picture (the shake-drawer on a low table on the roof terrace, blank strip), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have; Grown-up check (plan, printing, clear the prints, test fit, hang the bob)"
  3: "Grown-up check, continued (load the bob, cut the strips, get ready, check, supervision, shaking, stop, under 3, another way in, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Rosa's pots at the shelf edge; wind or fan box; Ines brings the shake-drawer; the Explorer's Question)"
  5: "comic part 1, panels 5-8 (the recall; the roof strip with a zigzag; wind or fan?; the plan: same 2 cm, fast once, slow once)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses on cards) + Guess first! (three picture cards)"
  7: "Build the shake-drawer, steps 1-6 + If it doesn't work (build rows)"
  8: "Shake A: the fast shake, steps 7-10; guess repeated; 9-12 three tries and table"
  9: "Shake B: the slow push, steps 11-15, your own shake (16), table, 9-12 extra, If it doesn't work (run rows, stop row)"
  10: "What did you find? (guess-vs-saw table), Show someone, 9-12 Logbook (CER), What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (strip B almost straight; the tip touches; strip A zigzag, the bob hardly moved; Mira's 8 mm kept) + Why it works (9-12)"
  12: "comic part 2, panels 17-20 (the fan box drew it; a cloth under the fan box; the next strip is almost straight; Next Pull)"
  13: "Well done + mark the map (circle 32, trail to 33); The science of the shake-drawer (two diagrams)"
  14: "Shakes in everyday life (4 tiles), safety box for this page, Design your own shake (activity D), Try this too"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (three sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r8-PL-1)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "hanging pen (the cover: the marker hangs in the bob over a blank strip)", prior: "felt-tip pens", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "shake-drawer (panel 3, carried in by Signora Ines), fan box (panel 2, pointed at, hum lines), bob (panel 5, the hanging cup), strip, zigzag (panel 6, the roof strip held up), tape marks, grips (panel 8, drawn on the table and under Pia's hands)", prior: "every bob has its own swing (panel 5 recall caption and the two lamps)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points at a card", new_words: "fast shake, the same, slow push (the three card pictures: many short arrows, two equal arrows, one long arrow and a clock)", prior: "the children's cards in panels 10-12", task: "point at one picture; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "arch, base, feet (step 1), hang lines (step 2 zoom), paper guides (step 3), collar, rubber band (step 4), tip (step 5 zoom), grips, tape marks (step 8), the old strip (step 11), one-and-two (step 14 clock)", prior: "the shake-drawer in the comic (panels 3, 8)", task: "build, set the tip, shake, push"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "side by side (said in the first line), not sure yet (said in full)", prior: "the guess cards (same words: fast shake, the same, slow push)", task: "tick the guess again, tick what was seen, show someone"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "middle width (explained on p8 with an example), own swings (p9 extra), claim, evidence, reasoning (each its own line)", prior: "the tables of p8 and p9", task: "copy numbers, divide by 10, write three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "almost straight (panel 13, strip B drawn), the bob hardly moved (panel 15, motion lines on the base only), cloth (panel 18, held up)", prior: "the child's own strips A and B", task: "follow the pictures; compare with own strips"}
  - {block: "Well done and science p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 32 (the map picture and the worked example), heavy, goes along with it (the two science diagrams: bob still over a fast base; bob moving with a slow base)", prior: "the child's own strips", task: "draw in circle 32; listen and point at the two diagrams"}
  - {block: "Everyday life, Design your own shake and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "seismometers, camera steadier, lorry (their tile pictures), small shake, big shake (the two empty strip frames)", prior: "the child's strips A and B", task: "listen and talk; draw two lines, then test them"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-fast.svg, illustrations/card-same.svg, illustrations/card-slow.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/cards.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg,
  illustrations/find-table.svg, illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/why-fast.svg, illustrations/why-slow.svg, illustrations/life-quake.svg, illustrations/life-washer.svg,
  illustrations/life-camera.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py PL-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 17, "p4 6-8": 44, "p5 6-8": 56, "p6 6-8": 33, "p6 9-12": 10, "p8 9-12": 158, "p9 9-12": 84, "p10 6-8": 59, "p10 9-12": 80, "p11 6-8": 57, "p11 9-12": 81, "p12 6-8": 60, "p13 6-8": 56, "p13 9-12": 38, "p14 6-8": 60, "p14 9-12": 80}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 14, "sentences": 2, "max_sentence": 7, "fk": -0.2, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 317, "sentences": 27, "max_sentence": 43, "fk": 4.5, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 158, "sentences": 3, "max_sentence": 114, "fk": 20.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 728, "sentences": 60, "max_sentence": 48, "fk": 3.6, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 44, "sentences": 6, "max_sentence": 10, "fk": 2.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 56, "sentences": 10, "max_sentence": 11, "fk": 1.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 33, "sentences": 8, "max_sentence": 8, "fk": -0.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 21, "sentences": 6, "max_sentence": 6, "fk": -1.3, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 3.7, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 110, "sentences": 12, "max_sentence": 26, "fk": 2.1, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 142, "sentences": 18, "max_sentence": 14, "fk": 1.6, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 84, "sentences": 9, "max_sentence": 13, "fk": 2.9, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 8, "block": "Try it steps", "band": "9-12", "words": 74, "sentences": 8, "max_sentence": 16, "fk": 1.7, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 39, "sentences": 5, "max_sentence": 12, "fk": 1.1, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 84, "sentences": 9, "max_sentence": 17, "fk": 2.1, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 176, "sentences": 20, "max_sentence": 29, "fk": 1.8, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 166, "sentences": 18, "max_sentence": 15, "fk": 2.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 59, "sentences": 11, "max_sentence": 9, "fk": 0.1, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 80, "sentences": 12, "max_sentence": 14, "fk": 3.2, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 75, "sentences": 8, "max_sentence": 13, "fk": 4.1, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 57, "sentences": 11, "max_sentence": 8, "fk": 1.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 81, "sentences": 6, "max_sentence": 17, "fk": 4.2, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 11, "max_sentence": 12, "fk": 0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 27, "sentences": 4, "max_sentence": 8, "fk": 1.5, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 44, "sentences": 5, "max_sentence": 12, "fk": 2.1, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": -0.5, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 38, "sentences": 4, "max_sentence": 16, "fk": 3.3, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 33, "sentences": 6, "max_sentence": 11, "fk": 0.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 51, "sentences": 10, "max_sentence": 10, "fk": 2.8, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 27, "sentences": 4, "max_sentence": 10, "fk": -0.3, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 80, "sentences": 8, "max_sentence": 18, "fk": 2.8, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 160, "sentences": 11, "max_sentence": 47, "fk": 3.7, "note": "adult helper"}
---
+++ page cover

<p class="adv">Adventure 32 · The Rooftop · PL-1 Earth and sky</p>

# Draw the Shake

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Which shake can the hanging pen draw? A fast one or a slow one?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** a felt-tip marker, 13 to 15 mm wide, at most 14.5 cm long with its cap off, with its cap (too thick? use another marker) · coins, about 50 g (for example 10 coins of about 5 g), sealed in the bob by you (yours back after) · string, 50 cm · a rubber band · tape, a few short pieces (lid joint, two tape marks, arch feet if loose) · paper, 2 A4 or Letter sheets, cut into 8 strips 50 mm wide (a retry or page 14: cut more from a third sheet) · a pencil · scissors, for the grown-up · 9–12: a ruler with mm, and a clock or timer that shows seconds. **Top-up:** none; nothing has to be bought.

**Nice to have:** a kitchen scale (to weigh the coins) · coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 32) · markers (map and page 14) · a yoghurt pot (keep the parts).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 6: cap the marker; the shake-drawer stays standing on the table, out of small children's reach; after the pause, repeat steps 5–6. **Times:** print a day ahead, about 2.1 h, about 63 g (model estimates); the day before 10 min (load 5, cut 3, hang 2); get ready 5 min; session 35 min (6–8) or 45 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/PL-1/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 2 plates.

**Clear the prints:** peel off loose strings with your fingers only, never a blade; the edges of the paper guides must feel smooth.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Push the arch into the base: it stands straight and does not wobble. Too loose: one turn of tape round each arch foot. Push the marker down through the bob and close the rubber band round the collar: the marker stays when you tip the bob. Thinner marker? Tape it until snug, then shake the base fast: if it moves, use another. Click the lid on and off once. Slide a strip through the paper guides: it runs straight. **A new part is printed before the next session, never during it.**

**Hang the bob, the day before.** Cut 50 cm of string. Tie one end through each ear of the bob. Thread the string up through one hole in the arch's beam, along the back, and down through the other. Tie it so the lid's top hangs level with the hang lines on the arch legs. The bob stays tied to the arch from now on.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Load the bob (5 min), the day before.** Coins are small parts: you handle them, the child does not. Stand about 50 g of coins on edge round the tube, under the top line inside the bob. Push the lid on until it clicks, then put one turn of tape round the joint. Shake it gently: nothing rattles out. Put the spare coins away.

**Cut the strips, the day before.** You cut 8 paper strips, 50 mm wide, with scissors; the child does not cut them. A 9–12 child may cut with child-safe scissors, with you there. Keep the strips' edges straight.

**Get ready (5 min), on the day.** Clear a table indoors. Stand the base on the table. Put one short piece of tape against one grip end, and one 2 cm beyond the other grip end: the base slides 2 cm between the tape marks. Keep drinks off the table. The marker's cap comes off only while drawing.

**Check before every session:** the base, its grips and paper guides, the arch feet, the bob, its ears and its lid, the string (not frayed) and the rubber band. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.

**Stay with your child for the whole session;** a grown-up is with the child at every step. **You do:** load and hang the bob, cut the strips, pull each paper strip, say "Go" and "Stop", and put the coins and scissors away. **The child does:** builds the shake-drawer, sets the marker, shakes and pushes the base, measures (9–12) and compares the lines.

**Shaking.** The child holds the base by its two end grips and moves it on the table, between the tape marks. Never lift it. Fingers stay out from under the arch while the bob swings. The string never goes round a neck. If it tips, let it fall; you stand it up.

**Stop if** the base, the arch, the bob or its lid cracks, the lid opens, the string frays or a knot slips: hold the bob, lift the arch out of the base with the bob still tied on, put the bob away closed and count the coins back. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** coins and broken bits are a choking danger; keep them out of their reach. The bob stays closed with its lid taped. A cracked piece of a part, the spare coins, the string, the marker's cap and the rubber band are kept out of their reach: on the table during the session, then away. Bin any broken bit straight away. Every printed part is at least 30 mm across.

**Another way in.** A child who cannot shake with both hands pushes one grip while you hold the other. A child who cannot pull the strip says "Go" and "Stop". A child who cannot write points at a picture, or says it. Fiddly marker? You push it; the child says when the tip touches. Strip won't go under the guides? You slide it in.

**In the story,** the children work on the roof terrace. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing. In the story, only Signora Ines touches the fan box, and only when it is switched off: at home, children leave fans and their plugs alone.

**Clean-up (3 min):** cap the marker. Roll up the strips and keep them. Keep the bob closed with the coins inside, tied to the arch, and the base and arch in a pot out of reach. Broken bits go in the bin.

**Ask, don't tell.** Let the child build and shake. Ask: "Which shake will draw the wider line, and why?" A surprise? Ask "What did the pen do?"; smallest hint: "Is the tip touching?" Let the child explain before the science page. Don't build or fix it for them to get a neat line, and don't explain the answer before both shakes. Do step in for safety and give the smallest hint first. Ask: "What did you see that changed your mind?" Link back: "What did the long and the short bob do?" Next week, ask: "Which shake did the pen draw?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Which shake draws the wider line? Point at a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-fast.svg)
☐ fast shake</div>
<div markdown="1">![](illustrations/card-same.svg)
☐ the same</div>
<div markdown="1">![](illustrations/card-slow.svg)
☐ slow push</div>
</div>

**9–12:** "My guess: ___ draws the wider line, about ___ mm wide, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g5{display:grid;grid-template-columns:repeat(5,34mm);gap:1.5mm 3mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig,.g5 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg,.g5 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}</style>

## Build the shake-drawer

<span class="reader">grown-up reads</span> **A grown-up stays with you. The coins stay inside the bob; the lid stays on. The string never goes round a neck.**

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** The grown-up holds the bob from below. Push both arch feet into the base, hang lines facing you.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** The grown-up lets go. The bob hangs on its two strings, lid top level with the hang lines.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** From your side, slide a strip under the four paper guides.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Push the marker, cap off, tip down, through the bob. The grown-up closes the rubber band round the collar.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Slide the marker down until its tip just touches the strip.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Wait 3 seconds until the bob hangs still.

</div>
</div>

Stiff push? Ask a grown-up. Fiddly marker? The grown-up pushes it; you say "stop" when it touches. Strip won't go under the guides? The grown-up slides it in.

::: fix If it doesn't work
- **No line?** The tip does not reach: slide the marker down a little.
- **The paper tears or the line is thick?** The tip presses: slide the marker up a little.
- **The bob tilts or spins?** The grown-up checks: one end through each ear; both strings hang straight.
- **The arch wobbles or tips?** The grown-up puts one turn of tape round each foot.
- **The marker slips down?** The grown-up closes the rubber band round the collar. Only a thinner marker at hand? The grown-up wraps tape round it until it fits snugly, then tips the bob and shakes the base: if the marker moves, use another marker.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g5{display:grid;grid-template-columns:repeat(5,34mm);gap:1.5mm 3mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig,.g5 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg,.g5 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}</style>

## Try it A: the fast shake

<span class="reader">grown-up reads</span> **Hold the base by its two grips. Move it on the table, between the tape marks; never lift it. Fingers stay out from under the arch.**

![](illustrations/cards.svg){.strip}

<span class="reader">grown-up reads</span> Your guess: fast shake, the same, or slow push? Point at it again. **9–12:** My guess for Shake A: ___ mm.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Write A in pencil on the end of the strip.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Shake fast between the marks: there and back is one shake, about 3 times a second.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Keep shaking while the grown-up pulls the strip slowly. It goes about a hand's width, as you count to 5.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Stop when the grown-up says "Stop!"

</div>
</div>

Hard to hold both grips? Push one grip; the grown-up holds the other.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12: three tries.** Do Shake A three times, on strips A1, A2 and A3. Use a new strip each try, with A1, A2 or A3 on it. Set the tip so it just touches. Wait 3 seconds for the bob to hang still.

Measure each line's width, edge to edge, in mm.

Put the three in order and take the middle one. Example: 7, 4, 9 mm → 4, 7, 9 → the middle is 7 mm.

| Shake A | try 1 | try 2 | try 3 | middle width |
|---|---|---|---|---|
| **width (mm)** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g5{display:grid;grid-template-columns:repeat(5,34mm);gap:1.5mm 3mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig,.g5 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg,.g5 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}</style>

## Try it B: the slow push, and your own shake

<span class="reader">grown-up reads</span> **Hold the base by its two grips. Move it on the table, between the tape marks; never lift it. Fingers stay out from under the arch. The coins stay inside the bob.**

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-11.svg)

**11.** The grown-up pulls out the old strip. Slide a new strip under the paper guides; the tip just touches.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Write B in pencil on its end. Or the grown-up writes it.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Wait 3 seconds until the bob hangs still.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Push slowly between the marks, 2 seconds each way: "one-and-two".

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Keep pushing slowly while the grown-up pulls the strip slowly. It goes about a hand's width, as you count to 5.

</div>
</div>

**16. Your own shake.** Choose one: tiny and fast, a slow wobble, or a shake in the middle. Guess its line first: wide or thin? Slide in new strip C, tip just touches, wait 3 seconds. Do your shake while the grown-up pulls the strip as you count to 5.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12:** do Shake B three times, on strips B1, B2 and B3. Measure each width and take the middle one. **9–12 extra: count the bob's own swings.** First the grown-up slides the marker up, tip off the table. Then pulls the bob 1 cm aside by its string, lets go and takes the hand out. One swing is out and back to where it started. Count its swings for 10 seconds on the clock. No clock? The grown-up counts ten slow seconds.

</div>

| | Shake A, fast | Shake B, slow | my shake C |
|---|---|---|---|
| **line: wide or thin (6–8)** | &nbsp; | &nbsp; | &nbsp; |
| **middle width in mm (9–12)** | &nbsp; | &nbsp; | &nbsp; |
| **own swings in 10 s (9–12)** | ___ | | |

::: fix If it doesn't work
- **The pen runs off the strip?** Let the bob hang still 3 seconds first. Shake a little faster and stay between the marks.
- **Line B zigzags too?** Push smoothly; do not stop with a jerk. **Line A thin too?** Watch the bob: if it moves along with the base, the tip presses too hard. Slide the marker up until the tip only just touches. Then shake faster, 3 times a second, on a new strip.
- **The base slides away?** Hold both grips; shake on the table, not on a cloth.
- **The strip jams?** Pull it straight and flat. The grown-up cuts a new strip with a straight edge.
- **The shake-drawer tips over?** The grown-up stands it up; check the arch feet are pushed in.
- **The lid opens or a part cracks?** Stop. The grown-up holds the bob, lifts the arch out of the base with the bob still tied on, puts the bob away closed and counts the coins back. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.page.build table{font-size:11.3pt}.ans{border-bottom:0.3mm solid #59636e;padding-bottom:5mm!important}.page.build .nine-twelve p{margin:0 0 1.6mm}</style>

## What did you find?

<span class="reader">grown-up reads</span> Lay strips A, B and C side by side.

![](illustrations/find-table.svg){.strip}

<span class="reader">grown-up reads</span> You guessed ___. What happened? Which strip shows it? Was your guess right? And for strip C?

::: grown-up Grown-up reads aloud
**Hold the base by its two grips. Move it on the table, between the tape marks; never lift it. Fingers stay out from under the arch. The coins stay inside the bob.**
:::

"Not sure yet" is a real answer. Do both shakes again on new strips.

**Show someone.** Choose one: show a person strips A and B. Or let them guess first, then do both shakes.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12 Logbook.** My guess for Shake A: ___ mm. Middle width A: ___ mm. Middle width B: ___ mm. Own swings in 10 s: ___.

Shakes in 1 second: A about 3, B under 1. Own swings in 1 second: your number ÷ 10 = ___.

<p class="ans"><b>Claim:</b> What did you see? Which shake drew the wider line?</p>

<p class="ans"><b>Evidence:</b> Compare the two middle widths, A and B.</p>

<p class="ans"><b>Reasoning:</b> Compare the shakes in 1 second with the own swings in 1 second. What did the bob do?</p>

</div>

::: grown-up What to expect (grown-up only, upside down; read it after the shakes)
<div class="upside" markdown="1">

Shake A often draws a zigzag about 10 to 30 mm wide. Shake B often draws an almost straight line, under about 3 mm wide. The bob swings about 14 times in 10 seconds on its own. These are model estimates, not measured.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
<span class="reader">9–12 reads alone</span> **9–12:** A hanging bob needs part of one of its own swings to start following a move. Shaken about twice as fast as its own swing, it has no time to follow. So the pen stays nearly still and draws the base's move.

Pushed much slower than its own swing, the bob moves along with the base. So the pen draws an almost straight line.

Your numbers: the fast shake was about 3 a second; the bob's own swing about ___ a second.
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:84mm 1fr 56mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.why2{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.why2 figure.fig{margin:0 0 1mm}.why2 figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Find circle 32 on your journey map. In it, draw strip A and strip B. Say which shake made which line. Colour the trail to circle 33.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> **Show someone** your strips A and B. Ask them to guess first.

<div class="half-title">The science of the shake-drawer</div>

::: why
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-fast.svg)

</div>
<div markdown="1">

![](illustrations/why-slow.svg)

</div>
</div>

<span class="reader">grown-up reads</span> The bob hangs on a string and has its own swing. When the base shakes fast, the bob has no time to follow. It stays almost still. The paper moves under the pen. When the base moves slowly, the bob goes along with it.

**9–12:** Real shake-drawers that record earthquakes use the same idea. A heavy mass stays almost still when the ground shakes faster than the mass's own swing. Look at your Claim. Do your two middle widths agree with it?
:::

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:14mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life .box.grown-up p{margin:0 0 0.6mm}.page.life .bubbles{margin-top:1mm}.act2{display:grid;grid-template-columns:1fr 122mm;gap:3mm;align-items:center}.act2 figure.comic{margin:0}</style>

<div class="half-title">Shakes in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-quake.svg)

**Quake station.** A heavy mass hangs over the ground. A seismometer draws the shake.

</div>
<div markdown="1">

![](illustrations/life-washer.svg)

**Washer.** A washer spins and shakes the floor fast. A shake-drawer on that floor would draw a zigzag. Its rubber feet stop it sliding.

</div>
<div markdown="1">

![](illustrations/life-camera.svg)

**Camera holder.** Some have a heavy mass below. The picture shakes less.

</div>
</div>
</div>

::: grown-up Another day: the safety box for this page (grown-up reads aloud)
A grown-up stays with you. The coins stay inside the bob; the lid stays on. The string never goes round a neck. **Hold the base by its two grips. Move it on the table, between the tape marks; never lift it. Fingers stay out from under the arch.** Stiff push? Ask a grown-up.

Stop if the lid opens or a part cracks: the grown-up holds the bob, lifts the arch out of the base with the bob still tied on, puts the bob away closed and counts the coins back. The grown-up cuts new strips (a 9–12 child may use child-safe scissors, with the grown-up there).

Set up: the grown-up holds the bob while you push the arch into the base, hang lines facing you; slide in a new strip; the grown-up pushes the marker in and closes the rubber band; set the tip so it just touches; wait 3 seconds.
:::

<div class="half-title">Design your own shake</div>

<div class="act2" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Draw the line the pen makes for a small shake. Draw it for a big shake. Do each shake on a new strip. Was your drawing right?

</div>
<div markdown="1">

![](illustrations/activity.svg){.comic}

</div>
</div>

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> The grown-up moves one tape mark: now 1 cm apart. Shake fast between them. Guess first: a wider or a thinner zigzag than strip A? Look.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the tape-mark gap (1 to 3 cm) or the shakes in 1 second (count them). Never change the coins. Keep everything else the same. Do three tries, take the middle width, and compare it with Shake A. **Along the strip:** so far you shook across the strip. Now shake along the strip instead of across it, on a new strip. Guess first: which line will the pen draw?

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
