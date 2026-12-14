---
exp_id: LO-1
title: "The Secret Wheel"
band: [6-8, 9-12]
adventure: 33      # the station ordinal (cover 'Adventure 33', map circle 33)
tier: core
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py LO-1); words from content/LO-1/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders of experiments/LO-1/cad/lo_1.py via cadfig.py); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/LO-1/cad/oracle.json)"
pages:
  1: "cover: adventure line, title, cover picture (the wheel and the bench note on the roof-terrace bench), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have; Grown-up check (plan, printing, clear the prints, test fit)"
  3: "Grown-up check, continued (get ready, check, supervision, turning, stop, under 3, another way in, secrets, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the bench note; upside down; Coil on the note; the Explorer's Question)"
  5: "comic part 1, panels 5-8 (the recall; the printed wheel, 26 clicks; Pia codes PIA as SLD; Mira must read it)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses on cards) + Guess first! (three picture cards)"
  7: "Build the secret wheel, steps 1-6 + If it doesn't work (build rows)"
  8: "Code your name, steps 7-10, table"
  9: "Read Pia's code, steps 11-14, table, step 15 the rooftop note, 9-12 crack it, If it doesn't work"
  10: "What did you find? (guess-vs-saw table), your reply, Show someone, 9-12 Logbook (CER), What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (star way again: VOG; ring way: PIA; the contrast wheel; every guess written down) + Why it works (9-12)"
  12: "comic part 2, panels 17-20 (the note read: TEA AT FOUR; Signora Rosa at four; the reply; Next Pull)"
  13: "Well done + mark the map (circle 33, trail to 34); The science of the secret wheel (two diagrams)"
  14: "Codes in everyday life (4 tiles), The secret path (activity M), Try this too with the turning and Stop lines"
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
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r9-LO-1)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "coded (the cover: the note in strange letters beside the wheel)", prior: "names, letters A to Z", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "note (panel 1, held up), wheel (panel 6, the printed wheel on the table), click (panel 6, fx and click marks), key 3, star way (panel 7, the finger hole moves towards the star), ring way (panel 11, the ring card)", prior: "a full turn brings a wheel back (panel 5, the two gears)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points at a card", new_words: "star way, ring way, either way (the three card pictures: a star, a ring, both with a two-way arrow)", prior: "the children's cards in panels 9-11", task: "point at one picture; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "outer disc (step 1), inner disc, hub (step 2), pin, knob (step 3), raised dots, start (step 4 zoom), finger hole (step 5), the rule (p8, said in full), table (p8, p9)", prior: "the wheel in the comic (panels 6-8)", task: "build, count, code a name, read SLD both ways"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), reply (the heading), scrap (said: a small scrap of paper)", prior: "the guess cards (same words: star way, ring way, either way)", task: "tick the guess again, tick what was seen, code a reply, show someone"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line)", prior: "the tables of p8 and p9", task: "copy the words and numbers, write three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "sneeze (panel 13, Pia holds her nose), past Z comes A (panel 15, the inset X Y Z A B C), shift code (Why it works, explained in the same sentence)", prior: "the child's own table on p9", task: "follow the pictures; compare with own table"}
  - {block: "Well done and science p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 33 (the map picture and the worked example), moves back (the two science diagrams: P to S the star way, S back to P the ring way)", prior: "the child's own SLD words", task: "draw in circle 33; listen and point at the two diagrams"}
  - {block: "Everyday life, The secret path and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "Julius Caesar, lock dial, clock face, days of the week (their tile pictures), path (the maze), commonest letter (said: the letter you count most)", prior: "the child's own wheel and keys", task: "listen and talk; find the path; code CAT"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-star.svg, illustrations/card-ring.svg, illustrations/card-either.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/cards.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/why-star.svg, illustrations/why-ring.svg, illustrations/life-caesar.svg, illustrations/life-lock.svg,
  illustrations/life-clock.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py LO-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 21, "p4 6-8": 59, "p5 6-8": 50, "p6 6-8": 37, "p6 9-12": 4, "p9 9-12": 47, "p10 6-8": 50, "p10 9-12": 58, "p11 6-8": 60, "p11 9-12": 71, "p12 6-8": 58, "p13 6-8": 50, "p13 9-12": 66, "p14 6-8": 50, "p14 9-12": 59}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 18, "sentences": 2, "max_sentence": 11, "fk": 0.4, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 363, "sentences": 26, "max_sentence": 54, "fk": 5.2, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 77, "sentences": 3, "max_sentence": 39, "fk": 9.6, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 552, "sentences": 40, "max_sentence": 51, "fk": 4.4, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 59, "sentences": 14, "max_sentence": 8, "fk": 0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 50, "sentences": 9, "max_sentence": 11, "fk": 0.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 37, "sentences": 10, "max_sentence": 8, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 26, "sentences": 6, "max_sentence": 11, "fk": -1.2, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 4, "sentences": 1, "max_sentence": 4, "fk": 0.7, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 139, "sentences": 17, "max_sentence": 24, "fk": 1.2, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 225, "sentences": 20, "max_sentence": 35, "fk": 2.8, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 215, "sentences": 24, "max_sentence": 35, "fk": 2.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 47, "sentences": 9, "max_sentence": 9, "fk": -0.5, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 74, "sentences": 12, "max_sentence": 14, "fk": 0.7, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 191, "sentences": 19, "max_sentence": 35, "fk": 2.7, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 50, "sentences": 10, "max_sentence": 8, "fk": 0.0, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 58, "sentences": 12, "max_sentence": 15, "fk": 0.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 182, "sentences": 16, "max_sentence": 35, "fk": 3.0, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 60, "sentences": 14, "max_sentence": 7, "fk": 0.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 71, "sentences": 6, "max_sentence": 18, "fk": 5.1, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 58, "sentences": 10, "max_sentence": 9, "fk": 1.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 36, "sentences": 5, "max_sentence": 9, "fk": 2.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 37, "sentences": 6, "max_sentence": 9, "fk": 2.8, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 13, "sentences": 2, "max_sentence": 9, "fk": -0.3, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 66, "sentences": 8, "max_sentence": 11, "fk": 0.7, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 29, "sentences": 6, "max_sentence": 9, "fk": -1.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 51, "sentences": 9, "max_sentence": 9, "fk": 2.8, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 21, "sentences": 3, "max_sentence": 11, "fk": 1.7, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 59, "sentences": 7, "max_sentence": 13, "fk": 2.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 107, "sentences": 8, "max_sentence": 35, "fk": 4.1, "note": "adult helper"}
---
+++ page cover

<p class="adv">Adventure 33 · The Rooftop · LO-1 Logic and codes</p>

# The Secret Wheel

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
The note is coded with a wheel. Which way do we turn a wheel to read a code?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** a pencil · paper, 1 A4 or Letter sheet, for the codes, the reply and a small folded scrap for the key (you tear the scrap off; no scissors needed). **Top-up:** none; nothing has to be bought.

**Nice to have:** tape, one short piece (only if the pin falls out) · coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 33) · markers (map and page 14) · a yoghurt pot (keep the parts).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 8: leave the wheel on the table as it is, out of reach of small children; after the pause, go on with step 9. **Times:** print a day ahead, about 1.6 h, about 52 g; a reprint: inner disc about 16 g / 0.5 h, pin about 6 g / 0.2 h (model estimates); the day before 5 min; get ready 2 min; session 30 min (6–8) or 45 min (9–12); clean-up 2 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/LO-1/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 2 plates. One colour only? Print the inner disc in another colour, or run a marker over the two start dots, the star and the ring.

**Clear the prints (2 min):** peel off loose strings with your fingers only, never a blade. The letters must feel smooth, and the two spring arms of the inner disc move freely in their slots.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Lay the inner disc on the hub of the outer disc, letters up. Knob up, push the pin through both centres until it clicks. Turn the inner disc: it clicks 26 times in one full turn and stays put between clicks. Slips past clicks or turns with no click: print the inner disc L (L cut in its top) before the session. Then pull the knob straight up; the pin comes out, and the child lays the discs on the day. Will not turn, or clicks too hard for your child's finger: print the inner disc S (S cut in its top). Pin will not go in: print pin S. Pin falls out: one turn of tape round the pin's shaft, or print pin L (letter on the knob). **A new part is printed before the next session, never during it.** A reprinted S or L part gets this same test fit before the session.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Get ready (2 min), on the day.** Clear a table indoors. Put out the three parts, a pencil and the paper. Do not tell the child which way to turn.

**Check before every session:** the outer disc, the inner disc, its two spring arms and the pin with its split shaft. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.

**Stay with your child for the whole session;** a grown-up stays with the child at every step. **You do:** print the parts, push the pin in, read the steps aloud (6–8), ask questions and put the wheel away. **The child does:** lays the discs, sets the start, counts the clicks, codes and reads the words, and writes the reply.

**Turning.** One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet. Keep the child's fingers away from the centre while you push the pin.

**Stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** a snapped spring arm or a cracked piece of the pin's split shaft is a choking danger: bin it at once, and keep the wheel and any broken bit out of their reach, on the table during the session, then away in a pot. Only you take the pin out. Every printed part is at least 30 mm across.

**Another way in.** A child who cannot hold and turn at once turns while you hold the outer disc. A child who cannot write says each letter, and you write it. A child who loses count says each click out loud with you.

**Secrets are for fun.** Coded notes go between friends and family; no child keeps a secret from their grown-ups.

**In the story,** the children work on the roof terrace with Signora Ines. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing. In the story, Signora Rosa brings tea: hot drinks stay with a grown-up, away from the table where children work. Lentils and other small food bits stay closed in their plastic jar (never glass), with a grown-up, away from children under 3.

**Clean-up (2 min):** turn the inner disc back to the start, with the two dots together, and keep the wheel in one piece, with the pin in, in a pot out of reach. Next time, start at step 4; only you take the pin out. Keep the coded notes. Broken bits go in the bin.

**Ask, don't tell.** Let the child turn and read; do not take over. Before the test, ask: "Which way will read it, and why?" A surprise? Let it surprise; smallest hint: "Did you start at the dots?" Let the child explain first, before the science page. Link back: "What did a full turn of the gears do?" Next week, ask: "How would you read a code someone sends you?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> To read SLD, which way do you turn the 3 clicks? Point at a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-star.svg)
☐ star way</div>
<div markdown="1">![](illustrations/card-ring.svg)
☐ ring way</div>
<div markdown="1">![](illustrations/card-either.svg)
☐ either way</div>
</div>

**9–12:** "My guess: ___ way, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}</style>

## Build the secret wheel

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet.**

**Grown-up: stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Lay the outer disc flat on the table, letters up.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Drop the inner disc over the round hub in the middle, letters up.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** The grown-up pushes the pin, knob up, through the hub until it clicks under the outer disc. Hands away.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Turn the inner disc until the two raised dots meet: A next to A. This is the start.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Turn the inner disc one click: you hear and feel it.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Count the clicks for one full turn, back to the dots: ___ clicks.

</div>
</div>

**Two ways to turn.** **Star way:** push the finger hole towards the star. **Ring way:** push it towards the ring.

Clicks too hard for your finger? Ask a grown-up; before the next session the grown-up prints the inner disc S. Hard to hold and turn at once? The grown-up holds the outer disc; you turn.

::: fix If it doesn't work
- **Letters sit between two others?** Turn on to the next click; letters line up only at a click.
- **The pin falls out?** The grown-up pulls the knob straight up, puts one turn of tape round the pin's shaft and pushes it back in, knob up. Hands away. Or: pin L, printed before the next session.
- **The wheel will not turn?** The grown-up turns the inner disc a few full turns by hand. Still stiff? Stop for today. Before the next session the grown-up prints the inner disc S (S cut in its top).
- **No click, or the wheel slips on by itself?** Stop. Before the next session the grown-up prints the inner disc L (L cut in its top).
- **Lost count?** Go back to the start: the two dots meet. Count every click out loud.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.box.fix li{line-height:1.35}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build table td{height:9mm}</style>

## Try it: code your name

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet.**

<span class="reader">grown-up reads</span> **Grown-up: stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

<span class="reader">grown-up reads</span> **The rule, every time:** find the letter on the outer disc. Write the inner letter next to it.

<span class="reader">grown-up reads</span> **Choose your key: 1 to 25 clicks.** Write it in the table.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Start: turn until the two raised dots meet.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Turn your key the star way.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Find the first letter of your name on the outer disc.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Write the inner letter in the table, under your name letter.

</div>
</div>

| my key: ___ clicks, star way | | | | | | | | |
|---|---|---|---|---|---|---|---|---|
| **my name** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **my code** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

<span class="reader">grown-up reads</span> Each next letter: steps 9 and 10 again, on this page. Tick each letter you have done.

<span class="reader">grown-up reads</span> Does your code look like a real word? Say it out loud.

<span class="reader">grown-up reads</span> Pia coded her name the same way: key 3, star way. She got **SLD**. Now Mira must read it.

<span class="reader">grown-up reads</span> Lost count? Go back to the start: the two dots meet. Count every click out loud.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.box.fix li{line-height:1.35}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}</style>

## Try it: read Pia's code

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet.**

<span class="reader">grown-up reads</span> **Grown-up: stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

<span class="reader">grown-up reads</span> **The rule, every time:** find the letter on the outer disc. Write the inner letter next to it.

![](illustrations/cards.svg){.strip}

<span class="reader">grown-up reads</span> Your guess: star way, ring way or either way? Point at your card again.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-11.svg)

**11.** From the dots, turn 3 clicks the star way.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Write what the rule gives for S, L and D in the table.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** From the dots again, turn 3 clicks the ring way.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Write what the rule gives for S, L and D in the table.

</div>
</div>

| SLD | star way, 3 clicks | ring way, 3 clicks |
|---|---|---|
| **I got** | &nbsp; | &nbsp; |

<span class="reader">grown-up reads</span> **15.** Read the rooftop note: 3 clicks the way that read SLD. It was coded with key 3, star way. Front: **KHOOR IURP WKH URRI**. Back: **WHD DW IRXU**.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12: crack it.** A second note has no key: **GWNSL F UJSHNQ**. Start at the dots. Turn 1 click the way that read SLD. Read the first word. Turn 1 more click and read it again. Count your clicks. Which key gives a real word? Read the rest.

</div>

::: fix If it doesn't work
- **Nonsense?** Does each click hold the letters still? No: stop; the grown-up prints the inner disc L before the next session. Yes: did you start at the dots? Did you count every click out loud? Then try the other cards too.
- **One letter wrong?** Read one letter, write it, tick it.
- **Letters sit between two others?** Turn on to the next click.
- **Lost count?** Go back to the start: the two dots meet.
:::

+++ page build

<style>.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.page.build table{font-size:11.3pt}.ans{border-bottom:0.3mm solid #59636e;padding-bottom:5mm!important}.page.build .nine-twelve p{margin:0 0 1.6mm}</style>

## What did you find?

| to read SLD, I turn… | star way | ring way | either way |
|---|---|---|---|
| **my guess (tick it again)** | ☐ | ☐ | ☐ |
| **what I saw (tick)** | ☐ | ☐ | ☐ |

<span class="reader">grown-up reads</span> You guessed ___. What happened? Was your card right?

<span class="reader">grown-up reads</span> "Not sure yet" is a real answer. Try both ways again with a new word.

### Your reply

::: grown-up Grown-up reads aloud
A grown-up stays with you. **One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet.**

**Grown-up: stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

Choose a new key and a short message. Write your message on your paper. Start at the dots. Turn your key the star way.

**The rule, every time:** find the letter on the outer disc. Write the inner letter next to it.

Write the key on a small scrap of paper and fold it.
:::

**Show someone.** Choose one: send a person your coded name. Show them how to read it. Or let them guess the way first.

<div class="nine-twelve" markdown="1">

<span class="reader">9–12 reads alone</span> **9–12 Logbook.** Full turn: ___ clicks. SLD, star way: ___. SLD, ring way: ___. Rooftop note, front: ___. Back: ___. Second note, key: ___ clicks.

<p class="ans"><b>Claim:</b> What did you see? To read a code, I turn ___</p>

<p class="ans"><b>Evidence:</b> Look at your two SLD words. Which one is a name? ___</p>

<p class="ans"><b>Reasoning:</b> Compare the key Pia used with the clicks that read it, and the way. ___</p>

</div>

::: grown-up What to expect (grown-up only, upside down; read it after the tries)
<div class="upside" markdown="1">

One full turn is 26 clicks. Star way again gives VOG; ring way gives PIA. The rooftop note reads HELLO FROM THE ROOF on the front and TEA AT FOUR on the back. For the second note, the key is 5 clicks: BRING A PENCIL.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
<span class="reader">9–12 reads alone</span> **9–12:** A shift code moves every letter the same number of places round 26 letters; after Z comes A. Turning the other way by the same key moves each letter back to where it was. Turning the same way again moves the letters further on: 3 and 3 more. So the word gets a new nonsense spelling.

Your numbers: Pia's key was 3 clicks. How many clicks, and which way, read it?
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish .box.why{column-count:1}.page.finish .box.why .why2 figure.fig svg{max-height:none}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:62mm 1fr 48mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.why2{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.why2 figure.fig{margin:0 0 1mm}.why2 figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Find circle 33 on your journey map. In it, draw two circles, one inside the other. Add a turn arrow and your own key. My key: ___ clicks (write it again). Colour the trail to circle 34.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> **Show someone** your wheel. Code a word for a grown-up to crack.

<div class="half-title">The science of the secret wheel</div>

::: why
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-star.svg)

</div>
<div markdown="1">

![](illustrations/why-ring.svg)

</div>
</div>

<span class="reader">grown-up reads</span> Every click moves each inner letter one place along. Turn the same number of clicks the other way. Every letter moves back, and the word comes back. Look: P shows S. Then S shows P. Try it.

<div class="nine-twelve" markdown="1">

**9–12:** Each click is one notch, like one gear tooth. So 26 clicks bring every letter back to the start. There are only 25 keys to try. So a shift code is easy to crack. That is why it is a game, not a safe. With SLD, the star way gave ___ and the ring way gave ___. Which one reads a code? Does that match what you saw?

</div>
:::

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:14mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life .box.grown-up p{margin:0 0 0.6mm}.page.life .bubbles{margin-top:1mm}.act2{display:grid;grid-template-columns:1fr 118mm;gap:3mm;align-items:center}.act2 figure.comic,.act2 figure.fig{margin:0}.act2 figure.fig svg{max-height:none}</style>

<div class="half-title">Codes in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-caesar.svg)

**Roman code.** Julius Caesar, a Roman, moved each letter 3 places. It is the same code as yours.

</div>
<div markdown="1">

![](illustrations/life-lock.svg)

**Lock dial.** A lock dial clicks round from 0 to 9. After 9 comes 0 again.

</div>
<div markdown="1">

![](illustrations/life-clock.svg)

**Clock face.** The short hand goes round from 1 to 12. Then it comes back to 1.

</div>
</div>
</div>

<div class="half-title">The secret path</div>

<div class="act2" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Find the path from the letter to Signora Rosa's post box. The right path spells a secret word. What is it?

</div>
<div markdown="1">

![](illustrations/activity.svg)

</div>
</div>

::: grown-up Try this too, another day (grown-up reads aloud)
A grown-up stays with you. **One hand holds the outer disc flat on the table; the other turns the inner disc by its finger hole. Fingers stay off the edge where the two discs meet.**

**Grown-up: stop if** the outer disc, the inner disc, a spring arm or the pin cracks, or the pin comes loose: take the wheel off the table and put it away out of reach. A new part is printed before the next session, never during it.

Set up: start at the dots. **The rule, every time:** find the letter on the outer disc. Write the inner letter next to it.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Pick a key: 1 click or 25 clicks. Code CAT the star way. Guess first: will your code look close to CAT? Look.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the key (1 to 25) or the message. Never change the wheel. A long note: **TLLA TL IF AOL WVZA IVELZ DOLU AOL ILSS YPUNZ**. Count each letter. The commonest letter in English is often E. Which key, turned the way that read SLD, turns it into E?

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
