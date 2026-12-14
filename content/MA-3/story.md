---
exp_id: MA-3
title: "Where Will the Lentils Fall?"
band: [6-8, 9-12]
adventure: 34      # the station ordinal (cover 'Adventure 34', map circle 34)
tier: core
difficulty: 2
session_minutes: {6-8: 35, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py MA-3); words from content/MA-3/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders of experiments/MA-3/cad/ma_3.py via cadfig.py); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/MA-3/cad/oracle.json)"
pages:
  1: "cover: adventure line, title, cover picture (the board on the courtyard party table, every lentil in the hopper, 8 empty pots), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have; Grown-up check (plan, printing, clear the prints, test fit, bottle check)"
  3: "Grown-up check, continued (seal the lentils in, get ready, check, supervision, turning, stop, under 3, food, another way in, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Rosa's jar and old board; 100 stickers, 8 pots; no pot runs out; the Explorer's Question)"
  5: "comic part 1, panels 5-8 (the recall: check the zero first; Ines prints a board; Ines seals the lentils in; Teo looks at the pins)"
  6: "comic part 1, panels 9-12 (three guesses on cards) + Guess first! (three picture cards)"
  7: "Set up the board, steps 1-6 + book-run row + If it doesn't work (set-up rows)"
  8: "Three level runs, steps 7-11; guess repeated; table (guess, run 1-3, total, first lentil)"
  9: "Colour your pile, step 12, grid; 9-12 add the runs; If it doesn't work (run rows, Stop row)"
  10: "What did you find? (guess-vs-saw table), a note for Signora Rosa (8 pots), Show someone, 9-12 Logbook (CER), What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (the book run leans; the pointer off the mark; three level runs; why) + Why it works (9-12)"
  12: "comic part 2, panels 17-20 (pots filled by the counts; the party; wrong guesses help us learn; Next Pull)"
  13: "Well done + mark the map (circle 34, trail to 35); The science of the lentil board (two diagrams, ways down)"
  14: "Many falls make a pattern in everyday life (4 tiles), Find and count (activity C), Try this too"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r9-MA-3)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "lentil (the cover: the lentils together at the top of the board, the jar in panel 1)", prior: "counting to 80", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "stickers, pots (panel 2, held up and pointed at), pins (panel 1, Rosa's old board; panel 8, Teo at the pins), bins 1 to 8 and pointer (panel 6, the new board held up), clear cover (panel 7, taped on), middle mark (panel 5 recall picture)", prior: "check the zero first (panel 5 recall caption and the balance)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points at a card", new_words: "one tall pile, flat, a hill (the three card pictures: one tall bar, eight equal bars, low-tall-low bars)", prior: "the children's cards in panels 9-11", task: "point at one picture; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "foot, slot (step 1), guard (step 2), peg, big hole (step 3 zoom), book under one foot (step 4), one run, upside down (step 5), side lines (step 8 zoom), colour one square (step 12 grid)", prior: "the board in the comic (panels 6, 8, 12)", task: "set up, run, count, colour"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "a note for Signora Rosa (the eight pot pictures), not sure yet (said in full)", prior: "the guess cards (same words: one tall pile, flat, a hill)", task: "tick the guess again, tick what was seen, fill the pots, show someone"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line), total of 3 runs (the total row of the page 8 table)", prior: "the tables of p8 and p9", task: "copy numbers, write short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "leaning (panel 13, the book under one foot), every bounce (panel 16, the two paths drawn), wrong guess (panel 19, the Logbook open with the tall-pile card)", prior: "the child's own runs and pile", task: "follow the pictures; compare with own pile"}
  - {block: "Well done and science p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 34 (the map picture and the worked example), hill (the science diagram of 80 lentils), ways down (the numbers under the bins)", prior: "the child's own coloured pile", task: "draw in circle 34; listen and point at the two diagrams"}
  - {block: "Everyday life, Find and count and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "dice, coin toss, heights (their tile pictures), lucky bin (Pia's bubble)", prior: "the child's own pile", task: "listen and talk; count the drawn lentils; another day, more runs"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-tall.svg, illustrations/card-flat.svg, illustrations/card-hill.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/cards.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg,
  illustrations/grid.svg, illustrations/find-table.svg, illustrations/pots.svg, illustrations/comic-4.svg, illustrations/comic-5.svg,
  illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/why-one.svg, illustrations/why-many.svg,
  illustrations/life-dice.svg, illustrations/life-coin.svg, illustrations/life-heights.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py MA-3 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 15, "p4 6-8": 55, "p5 6-8": 54, "p6 6-8": 4, "p6 9-12": 3, "p7 9-12": 106, "p8 9-12": 36, "p9 9-12": 18, "p10 6-8": 53, "p10 9-12": 85, "p11 6-8": 49, "p11 9-12": 65, "p12 6-8": 57, "p13 6-8": 36, "p13 9-12": 55, "p14 6-8": 31, "p14 9-12": 27}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 1.5, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 365, "sentences": 27, "max_sentence": 49, "fk": 4.9, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 95, "sentences": 3, "max_sentence": 58, "fk": 12.8, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 750, "sentences": 59, "max_sentence": 50, "fk": 4.2, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 55, "sentences": 9, "max_sentence": 8, "fk": 2.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 54, "sentences": 9, "max_sentence": 12, "fk": 2.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 4, "sentences": 2, "max_sentence": 2, "fk": -3.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 24, "sentences": 7, "max_sentence": 5, "fk": -1.0, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "9-12", "words": 106, "sentences": 14, "max_sentence": 15, "fk": 1.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 7, "block": "Grown-up check", "band": "adult", "words": 102, "sentences": 9, "max_sentence": 42, "fk": 3.4, "note": "adult helper"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 112, "sentences": 12, "max_sentence": 17, "fk": 2.0, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 76, "sentences": 5, "max_sentence": 22, "fk": 4.5, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "9-12", "words": 36, "sentences": 3, "max_sentence": 18, "fk": 6.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 102, "sentences": 9, "max_sentence": 42, "fk": 3.4, "note": "adult helper"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 227, "sentences": 26, "max_sentence": 24, "fk": 1.7, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 18, "sentences": 2, "max_sentence": 9, "fk": 3.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Grown-up check", "band": "adult", "words": 102, "sentences": 9, "max_sentence": 42, "fk": 3.4, "note": "adult helper"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 228, "sentences": 21, "max_sentence": 42, "fk": 3.0, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 24, "sentences": 3, "max_sentence": 12, "fk": 2.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 53, "sentences": 13, "max_sentence": 8, "fk": 1.8, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 85, "sentences": 16, "max_sentence": 11, "fk": 3.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 155, "sentences": 17, "max_sentence": 27, "fk": 3.0, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 49, "sentences": 11, "max_sentence": 8, "fk": 2.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 65, "sentences": 7, "max_sentence": 17, "fk": 3.3, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 57, "sentences": 10, "max_sentence": 11, "fk": 2.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 29, "sentences": 4, "max_sentence": 12, "fk": 2.7, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 27, "sentences": 4, "max_sentence": 11, "fk": 2.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 9, "sentences": 2, "max_sentence": 5, "fk": 0.6, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 55, "sentences": 5, "max_sentence": 17, "fk": 3.1, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 21, "sentences": 5, "max_sentence": 8, "fk": 0.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 60, "sentences": 10, "max_sentence": 10, "fk": 1.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 10, "sentences": 2, "max_sentence": 6, "fk": 0.5, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 27, "sentences": 4, "max_sentence": 15, "fk": 1.5, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 206, "sentences": 22, "max_sentence": 42, "fk": 2.2, "note": "adult helper"}
---
+++ page cover

<p class="adv">Adventure 34 · The Rooftop · MA-3 Shapes and chance</p>

# Where Will the Lentils Fall?

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
We can't guess one lentil. Can we guess where 80 lentils go?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** dried lentils, 80 (you count them) · a clear, smooth plastic bottle, 1.5 or 2 litres, for the clear cover · scissors for the grown-up (to cut the bottle panel) · tape, about 1 m · a pencil (or say it) · paper, 2 A4 or Letter sheets (one for notes, one for folded strips) · a book about 2 cm thick, for the first run (or two folded tea towels). **Top-up:** none; nothing has to be bought.

**Nice to have:** coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 34) · markers (map and page 14) · a yoghurt pot (keep the pointer).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 8: leave the board standing in its feet, out of reach of small children; after the pause, go on with step 9. **Times:** print a day ahead, about 2.5 h, about 78 g (model estimates); the day before 20 min (clear the prints 2, test fit 3, seal 15; bottle check included); get ready 2 min; session 35 min (6–8) or 50 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/MA-3/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 2 plates.

**Clear the prints (2 min):** peel off loose strings with your fingers; a blob on a pin or in the gate (the gap under the hopper, the box at the top where the lentils start): the grown-up reprints that part. Never a blade near a child. Run a finger down each row of pins: every pin must feel smooth, and the gate must be open.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Push a foot onto each bottom corner of the board, open side up, until the board's side touches the foot's end wall. Snap the guard on and off once, up arrow at the top. Put the pointer's big hole over the peg's head and let it drop: it swings freely. Foot loose: one turn of tape round the board's end. Foot will not go on: print foot L. Guard will not snap: press each clip in turn; still not: print guard L. Pointer sticks: print pointer L, which hangs free on its peg. Files: `single_parts/` or `bed_220mm/fit_variants.3mf`. **A new part is printed before the next session, never during it.**

**Check the bottle first:** lay it across the board's face. Its smooth straight part must reach from one side wall to the other (11 cm); the clear cover you will cut from it (p3) has its long side running round the bottle. If it does not, use a bigger bottle.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Seal the lentils in (15 min), the day before, with no child present.** You alone: lay the guard on the bottle's straight part, draw round it (not the tabs) and cut it out: about 110 × 156 mm, with a small notch at the top right for the peg; scissors stay with you. Count 80 dried lentils into the hopper at the top, board lying flat. Lay the panel on the side walls. Snap the guard on over it, up arrow at the top, notch round the peg, pressing each clip in turn. Then tape all round the edges with one strip that covers every cut edge. Turn the board over twice: no lentil may get out. Stand it in its feet: the lentils run down into the bins. Put the spare lentils back in their jar, shut it, and store it out of reach. **The lentils stay sealed in: the board is never opened in a session.**

**Get ready (2 min), on the day.** Clear a flat table indoors. Put out the board, the two feet, the pointer, the book, a pencil and the paper. Do not tell the child where the lentils will go.

**Check before every session:** the board, its pins, the clear cover, its tape, the guard, the two feet and the pointer. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.

**Stay with your child for the whole session;** a grown-up stays with the child at every step. **You do:** print, seal the lentils in, read the steps aloud (6–8), hold the board while the book or paper goes under a foot or comes away, ask questions and put the board away. **The child does:** guesses, fits the feet, hangs the pointer, turns the board, counts the lentils and colours the pile.

**Turning the board over.** Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel. Lift the pointer off first. 6–8: you turn it together, two hands each. Nobody touches the board while the lentils run.

**Stop if** the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: you pick up every lentil and put the board away out of reach. Re-seal it with new tape before it is used again. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** dried lentils, a snapped pin, the pointer's peg or a cracked tab of the guard are a choking danger; keep the board, the jar of lentils and any broken bit out of their reach, and store them out of reach after the session. Only you open the board. Every printed part is at least 60 mm long; the lentils are smaller, so they stay sealed in.

**Food.** The lentils are not eaten afterwards. When the board is no longer used, bin them.

**Another way in.** A child who cannot count far puts a finger on each lentil while you count together. A child who cannot write says each number, and you write it. A child who cannot hold the board turns it with you. A child who cannot see the small lentils puts a finger on each bin while you point.

**In the story,** the children work on the roof terrace with Signora Ines. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing.

**Clean-up (3 min):** stand the board in its feet, lentils sealed in. Keep it, the pointer and the feet together in a pot, out of reach, with the jar of lentils. Keep the paper. The rest of the bottle goes in the recycling; broken bits go in the bin.

**Ask, don't tell.** Let the child turn and count; do not take over. Before the run, ask: "Where will this one lentil land? And all 80?" A surprise? Let it surprise; smallest hint: "Where is the pointer's tip?" After the runs: "What changed your guess, or kept it?" Let the child explain first, before the science page. Link back (if you did the balance adventure): "What did a balance need before it was fair?" If not: "Why must the pointer sit on the middle mark?" Next week, ask: "Can you guess one coin toss? And 100 tosses?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> 80 lentils run down. What shape in the bins? Point at a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-tall.svg)
☐ one tall pile</div>
<div markdown="1">![](illustrations/card-flat.svg)
☐ flat</div>
<div markdown="1">![](illustrations/card-hill.svg)
☐ a hill</div>
</div>

**9–12:** "My guess: ___, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.2mm 3.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g5 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g5 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.page.build .box{margin:1.2mm 0;padding:1.6mm 3mm}.page.build td,.page.build th{padding:0.5mm 1.4mm}</style>

## Build: set up the board

::: grown-up Grown-up reads aloud
A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.
:::

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Push a foot onto each bottom corner of the board, open side up, until the board's side touches the foot's end wall.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Stand the board on the table, guard towards you. The lentils run down: that is not a run yet.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Hang the pointer on the peg: big hole over the peg's head, tip down.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Try it first: slide the book under one foot while the grown-up tips the board a little with one hand. 9–12: you choose the foot.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Do one run.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Write the count of each bin in the book-run row.

</div>
</div>

**One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you. Never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.

**Counting:** one hand holds the board's side. A finger of the other points at each lentil through the cover.

| bin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | the book was under the ___ foot |
|---|---|---|---|---|---|---|---|---|---|
| **book run** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

::: fix If it doesn't work
- **Foot loose or falls off?** Push it back on; the grown-up puts one turn of tape round the board's end. Stiff: the grown-up pushes it on; still stuck, foot L is printed before the next session.
- **Pointer fiddly or sticks?** The grown-up hangs it; you check it swings. Still stuck: pointer L, which hangs free on its peg, is printed before the next session.
- **Lentils stuck at the top?** The grown-up holds the board's side; you tap it gently with one finger.
- **Lentils stay in the bins, or come down the sides?** Lift the pointer off. Turn it end over end, top towards you. Count to 5 slowly.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.2mm 3.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g5 figure.fig{margin:0 0 .5mm}.g3 figure.fig svg,.g5 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.page.build .box{margin:1.2mm 0;padding:1.6mm 3mm}.page.build td,.page.build th{padding:0.5mm 1.4mm}</style>

## Try it: three runs

::: grown-up Grown-up reads aloud
A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.
:::

![](illustrations/cards.svg){.strip}

<span class="reader">grown-up reads</span> Look at your book-run row. Which side got more lentils? Why? Say it or write it. Your guess: one tall pile, flat or a hill? Tick your card again.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Take the book away while the grown-up holds the board.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Check the zero first, eyes at the height of the tip: the pointer's tip sits on the middle mark, between the two side lines.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Choose a bin for the first lentil: "my bin" in the table.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Do one run, eyes on the first lentil to land.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Write the count of each bin in the row for this run.

</div>
</div>

Do steps 9, 10 and 11 again for run 2 and run 3.

**One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you. Never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.

Tip not on the middle mark? The grown-up tips the board a little with one hand. You slide a folded strip of paper under the low foot. Look again; fold it a few times thicker if the tip does not move.

**Counting:** one hand holds the board's side. A finger of the other points at each lentil through the cover.

**9–12:** before run 1, write a number for each bin in the "my guess" row. Together they make 80.

| bin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | first lentil: my bin | first lentil: it landed in |
|---|---|---|---|---|---|---|---|---|---|---|
| **my guess (9–12)** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | | |
| **run 1** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **run 2** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **run 3** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **total (9–12)** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | | |

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.box.fix li{line-height:1.35}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.page.build .box{margin:1.2mm 0;padding:1.6mm 3mm}.page.build td,.page.build th{padding:0.5mm 1.4mm}</style>

## Try it: colour your pile

::: grown-up Grown-up reads aloud
A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.
:::

**12.** Colour one square for each lentil of run 1, bin by bin.

![](illustrations/grid.svg){.strip}

More than 25 in a bin? Draw the extra ones on top. **9–12:** add runs 1, 2 and 3 for each bin. Write it in the total row of your table.

::: fix If it doesn't work
- **The pile leans to one side every run?** Take away anything under a foot. The grown-up tips the board; you slide paper under the low foot until the pointer sits on the middle mark.
- **A lentil stuck on a pin?** Turn the board over again. Still stuck: after the session, with no child present, the grown-up opens the board, lifts the lentil off and seals it again with new tape. It sticks on the same pin again: the grown-up reprints the board.
- **Lentils cling to the clear cover?** The grown-up wipes the outside of the cover with a damp cloth and lets it dry. Then tap the board's side gently with one finger.
- **Lentils stay in the bins, or come down the sides?** Do one run: lift the pointer off. The feet stay on. Turn the board end over end, top towards you. Never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.
- **Lost count?** Count each bin twice: one hand holds the board's side. A finger of the other points at each lentil through the cover.
- **Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out:** hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.
:::

+++ page build

<style>.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.page.build table{font-size:11.3pt}.ans{border-bottom:0.3mm solid #59636e;padding-bottom:3mm!important}.page.build .nine-twelve p{margin:0 0 1.4mm}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.page.build .box{margin:1.2mm 0;padding:1.6mm 3mm}.page.build td,.page.build th{padding:0.5mm 1.4mm}</style>

## What did you find?

![](illustrations/find-table.svg){.strip}

<span class="reader">grown-up reads</span> You guessed ___. What happened? Was your card right? What showed you? The first lentil: my bin ___. It landed in ___, ___, ___.

::: grown-up Grown-up reads aloud before a run
**Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. **One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you. Never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.
:::

### A note for Signora Rosa

<span class="reader">grown-up reads</span> 100 stickers, 8 pots. Use your counts, plus spares. How many per pot?

![](illustrations/pots.svg){.strip}

**Show someone.** Choose one: ask a person to guess first. Then do one run together. Or show them your coloured pile.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12 Logbook.** Bins 4 and 5, total of 3 runs: ___ and ___. Bins 1 and 8: ___ and ___. First lentil, runs 1 to 3: ___, ___, ___.

<p class="ans"><b>Claim:</b> What did you see? Write it.</p>

<p class="ans"><b>Evidence:</b> Which numbers show it? Copy them here. Book run: bins 1–4 ___, 5–8 ___. Why different?</p>

<p class="ans"><b>Reasoning:</b> Compare bins 4 and 5 with bins 1 and 8. Then compare the three first lentils. What does each tell you?</p>

<p class="ans"><b>Someone says:</b> "It is all luck. You can't guess anything." Which of your numbers answer them?</p>

</div>

::: grown-up What to expect (grown-up only, upside down; read it after the runs)
<div class="upside" markdown="1">

With the book under one foot, most lentils land on the low side. With nothing under a foot, each middle bin (4 and 5) holds about 15 to 25 lentils, each edge bin (1 and 8) about 0 to 5. The first lentil usually lands in a different bin each run; the same bin twice can happen. One run can be a few more or fewer.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
<span class="reader">9–12 reads alone</span> **9–12:** When the board leans, every bounce is a little more likely to go to the low side. So the whole hill moves that way.

One run is a little different every time; adding three runs makes the hill smoother.

Your numbers: did your three first lentils land in the same bin? Did your three piles make the same shape? Why a hill? See page 13.
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:84mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.why2{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.why2 figure.fig{margin:0 0 1mm}.why2 figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Find circle 34 on your journey map. In it, draw your own pile of lentils, as you saw it. Add pins above it. Colour the trail to circle 35.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> **Show someone** your pile. Ask them to guess first.

<div class="half-title">The science of the lentil board</div>

::: why
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-one.svg)

</div>
<div markdown="1">

![](illustrations/why-many.svg)

</div>
</div>

<span class="reader">grown-up reads</span> **One lentil** can land anywhere. Look at your coloured pile. **Lots of lentils** make a **hill**. It is tall in the middle and low at the edges.

**9–12:** To reach an edge bin, a lentil must bounce the same way at all 7 rows. There is only one way down. A middle bin can be reached by many different mixes of lefts and rights: 35 ways each. Look at your total row. Are your bins tallest where there are the most ways down?
:::

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:14mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life .box.grown-up p{margin:0 0 0.6mm}.page.life .bubbles{margin-top:1mm}.act2{display:grid;grid-template-columns:1fr 122mm;gap:3mm;align-items:center}.act2 figure.comic{margin:0}</style>

<div class="half-title">Many falls make a pattern in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-dice.svg)

**Two dice.** Add the two numbers. You can't say what one throw gives. But 7 comes up more often than 2 or 12.

</div>
<div markdown="1">

![](illustrations/life-coin.svg)

**A coin.** One toss is heads or tails. Toss it 100 times, and about half are heads.

</div>
<div markdown="1">

![](illustrations/life-heights.svg)

**Heights in a class.** Most children are near the middle height. Only a few are very tall or very small.

</div>
</div>
</div>

<div class="half-title">Find and count</div>

<div class="act2" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Count the lentils in each bin. Ring the fullest bin.

</div>
<div markdown="1">

![](illustrations/activity.svg){.comic}

</div>
</div>

::: grown-up Try this too, another day (grown-up reads aloud)
A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together.

Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.

Set up: board in its feet, the pointer's tip on the middle mark. **One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you. Never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg. Stiff foot? The grown-up pushes it on. Paper under a foot: the grown-up tips the board with one hand; you slide the paper. A coin is a small part: keep it away from under-3s.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Pick your lucky bin. Do 5 runs. How often does the first lentil land there?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change: the number of runs, or the paper under one foot. Never open the board. Guess first, then count each bin. What changed?

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
