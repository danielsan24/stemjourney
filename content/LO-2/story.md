---
exp_id: LO-2
title: "Counting Without Fingers"
band: [9-12]
adventure: 35      # the station ordinal (cover 'Adventure 35', map circle 35)
tier: core
difficulty: 2
session_minutes: {9-12: 55}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py LO-2); words from content/LO-2/script.md (after the stage 2C fixes, judges/logs/LO-2/script_review_fixes.md); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders of experiments/LO-2/cad/lo_2.py via cadfig.py, posed with lo_2.Counter); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/LO-2/cad/oracle.json)"
pages:
  1: "cover: adventure line, title, cover picture (the counter and Signora Rosa's locked tin on the roof-terrace table), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have; Grown-up check (plan, times, printing, clear the prints, test fit)"
  3: "Grown-up check, continued (get ready, supervision, turning, check, stop, under 3, every child, story hazard, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Rosa's box of old wheels; the locked tin; the tag; the Explorer's Question)"
  5: "comic part 1, panels 5-8 (the recall; the printed counter; 0 or 1; dark is 1)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses on cards) + Guess first! (four picture cards)"
  7: "Build the counter, steps 1-6 + Try it + If it doesn't work"
  8: "Count with the wheels, steps 7-10, guess again, table turns 0-8 with a plan of the base"
  9: "Keep counting: table turns 9-16, steps 11-13 (the tag), If it doesn't work"
  10: "What did you find? (guess-vs-saw table), each wheel on its own, Show someone, 9-12 Logbook (CER), What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (the wrong start; turn 0; all set to 0; twice as slow) + Why it works"
  12: "comic part 2, panels 17-20 (1 0 1 1 is turn 11; the tin opens; turn 16; Next Pull)"
  13: "Well done + mark the map (circle 35, trail to 36); The science of the counter (the plan with each wheel's worth)"
  14: "Counting in everyday life (4 tiles), Colour the wheels (activity D), Try this too with the turning and Stop lines"
reading_blocks:
  - {id: comic, reader: "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "9-12 alone"}
  - {id: predict, reader: "9-12 alone: picks a card, writes the sentence"}
  - {id: build, reader: "grown-up reads the steps aloud if asked; the child does the steps with the pictures"}
  - {id: try, reader: "the child reads the steps and does them; a younger child may turn and say one"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "9-12 alone"}
  - {id: science, reader: "9-12 alone"}
  - {id: life, reader: "9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r9-LO-2)
  - {block: "Explorer's Question p1", reader: "9-12 alone", new_words: "show 0 and 1 (the cover: the counter's wheels, the tag's dark and light circles)", prior: "counting, numbers to 20", task: "hold the question"}
  - {block: "comic p4-p6", reader: "9-12 alone", new_words: "dial (panel 2, the two number wheels on the tin's lid), tag (panel 3, the paper tag with four circles), counter (panel 6, the printed parts on the printer bed), cut marks 1 0 1 0 (panel 7, close-up of a wheel), dark is 1 (panel 8, Ines points at the circles), step (panel 11, the highest step at the back)", prior: "the lentil board: one of two ways at every pin (panel 5, Mira's Logbook drawing)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "9-12 alone", new_words: "turns (the card pictures: one, four and eight curved arrows)", prior: "the children's cards in panels 9-11", task: "pick a card or write a number; write the sentence with a reason"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud if asked; the child does", new_words: "base, steps 1 to 4, pin (step 1 picture, labelled), crank, knob, dot, arrow (step 2 picture), drops all the way down (step 3 picture, the arrow down), turn 0 (step 9 picture), one full turn (step 10 picture, the curved arrow back to the dot), ring (step 11: draw a ring round it)", prior: "the counter in the comic (panels 6-9)", task: "build, set to 0, turn and fill in the table, read the tag"}
  - {block: "What did you find? p10", reader: "9-12 alone", new_words: "not sure yet (said in full), only wheel 1 shows 1 (the table rows)", prior: "the guess cards (same words: 1 turn, 4 turns, 8 turns, my number)", task: "tick the guess again, tick what was seen, find four rows, show someone"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line)", prior: "the child's own table on p8 and p9", task: "copy turn numbers, write three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "9-12 alone", new_words: "a fair start (panel 14, the turn 0 row with a 1 in it), twice as slow (panel 16, rings in wheel 2's column), worth (Why it works, said with the numbers 1, 2, 4, 8)", prior: "the child's own table", task: "follow the pictures; compare with own table"}
  - {block: "Well done and science p13", reader: "9-12 alone", new_words: "circle 35 (the map picture and the worked example), worth (the diagram: 1, 2, 4, 8 beside the wheels), binary (said in full, in bold)", prior: "the child's own table and the tag", task: "draw four circles for your age; read the diagram"}
  - {block: "Everyday life, Colour the wheels and Try this too p14", reader: "9-12 alone", new_words: "distance counter (its tile picture), fifth wheel (Pia's bubble), paper wheel (Mira's bubble)", prior: "the child's own counter and table", task: "read the tiles; colour the wheels; plan a fifth wheel"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-1turn.svg, illustrations/guess-4turns.svg, illustrations/guess-8turns.svg, illustrations/guess-mine.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/try-it.svg, illustrations/cards.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg,
  illustrations/plan.svg, illustrations/tag-boxes.svg, illustrations/circles4.svg, illustrations/tag-small.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/science.svg, illustrations/life-fingers.svg, illustrations/life-photo.svg, illustrations/life-odometer.svg,
  illustrations/life-clock.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py LO-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 13, "p4 6-8": 57, "p5 6-8": 58, "p6 6-8": 28, "p6 9-12": 33, "p10 6-8": 4, "p10 9-12": 144, "p11 6-8": 16, "p11 9-12": 50, "p12 6-8": 47, "p13 6-8": 12, "p13 9-12": 159, "p14 6-8": 6, "p14 9-12": 147}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 3.7, "note": "9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 339, "sentences": 24, "max_sentence": 37, "fk": 5.7, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 84, "sentences": 5, "max_sentence": 38, "fk": 7.1, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 504, "sentences": 40, "max_sentence": 43, "fk": 4.1, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 57, "sentences": 10, "max_sentence": 11, "fk": 1.3, "note": "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 58, "sentences": 10, "max_sentence": 12, "fk": 2.7, "note": "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 28, "sentences": 4, "max_sentence": 10, "fk": 1.5, "note": "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 33, "sentences": 8, "max_sentence": 8, "fk": 1.0, "note": "9-12 alone: picks a card, writes the sentence"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 146, "sentences": 16, "max_sentence": 30, "fk": 1.6, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 170, "sentences": 20, "max_sentence": 21, "fk": 1.7, "note": "grown-up reads the steps aloud if asked; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 184, "sentences": 21, "max_sentence": 26, "fk": 2.7, "note": "the child reads the steps and does them; a younger child may turn and say one"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 229, "sentences": 26, "max_sentence": 30, "fk": 3.0, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 122, "sentences": 15, "max_sentence": 18, "fk": 3.0, "note": "the child reads the steps and does them; a younger child may turn and say one"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 4, "sentences": 1, "max_sentence": 4, "fk": -2.2, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 69, "sentences": 10, "max_sentence": 15, "fk": 3.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "page text", "band": "9-12", "words": 75, "sentences": 13, "max_sentence": 10, "fk": 1.3, "note": "page text"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 47, "sentences": 5, "max_sentence": 13, "fk": 5.7, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 16, "sentences": 5, "max_sentence": 4, "fk": 1.9, "note": "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 50, "sentences": 4, "max_sentence": 16, "fk": 5.3, "note": "9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 47, "sentences": 9, "max_sentence": 9, "fk": 1.8, "note": "child 9-12 alone (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 1.5, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 28, "sentences": 4, "max_sentence": 9, "fk": 2.7, "note": "9-12 alone"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 131, "sentences": 14, "max_sentence": 16, "fk": 3.8, "note": "9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 6, "sentences": 2, "max_sentence": 3, "fk": -2.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 57, "sentences": 8, "max_sentence": 17, "fk": 1.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "9-12", "words": 72, "sentences": 10, "max_sentence": 14, "fk": 2.3, "note": "9-12 alone"}
    - {"page": 14, "block": "page text", "band": "9-12", "words": 18, "sentences": 3, "max_sentence": 11, "fk": 2.5, "note": "page text"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 194, "sentences": 21, "max_sentence": 30, "fk": 2.4, "note": "adult helper"}
---
+++ page cover

<p class="adv">Adventure 35 · The Rooftop · LO-2 Logic and codes</p>

# Counting Without Fingers

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
How can wheels that only show 0 and 1 count?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

Base 122 × 100 × 30 mm · crank 39 × 30 × 33 mm · wheel 43 × 43 × 8 mm. One size only: no S, M or L.

**Needed:** pencils, 1 · paper, 1 A4 or Letter sheet. **Top-up:** none; nothing has to be bought.

**Nice to have:** coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 35) · markers (map and page 14) · a yoghurt pot (keep the parts) · tape, about 5 cm, only if a wheel wobbles.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, except Try this too, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 10: leave the counter on the table with every wheel at 0, out of reach of small children; after the pause, go on with step 11.

**Times:** print a day ahead, about 1.6 h, about 51 g (model estimates); the day before 7 min (clear the prints 2, test fit 5); get ready 3 min; session 55 min; clean-up 3 min. For 9–12; a younger child can turn the crank while the older one reads.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. No electricity is used in the session. Print files: `dist/print/LO-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate.

**Clear the prints (2 min):** peel off loose strings with your fingers only, never a blade. Run a finger round the five pins of the base and the slots of each wheel: they must feel smooth.

**Test fit (5 min), right after printing,** so a reprint is done before session day. Put the crank on its pin at the left, arrow at the dot. Put wheels 1, 2, 3 and 4 on their steps, digits up; turn each until it drops, 0 at the arrow on its pin. Turn the crank 16 full turns, extra slowly where all four wheels move at once: every wheel moves without a jam, and at the end all four show 0 again. Lift wheel 4, then 3, 2, 1 off and put them back. A wheel wobbles: one turn of tape round its pin. Stiff turning: rub pencil lead on the pin and the slots. Trace every 0 and 1 on each wheel with a soft pencil now, then check from the child's seat that you can read wheels 3 and 4 over the front row. **A new part is printed before the next session, never during it.**
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Get ready (3 min), on the day.** Clear a table indoors. Put out the base, the crank and the four wheels in a pile, a pencil and the paper. Do not tell the child how often the wheels change.

**Stay with your child for the whole session.** A grown-up stays with the child at every step. **You do:** print and test the counter, read the steps aloud if asked, ask questions, set a wheel that will not drop and put the counter away. **The child does:** guesses, puts the wheels on, turns the crank, fills in the table, finds the rule and reads the tag.

**Turning.** One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels. Before a wheel is lifted, the crank stops and no hand is on the knob. Each wheel holds down the one below: lift wheel 4 first, then 3, 2, 1. Twice in 16 turns every wheel moves at once: turn extra slowly there.

**Check before every session:** the base and its five pins, the crank and each wheel's slots. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.

**Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** a snapped pin, a cracked piece of the crank or a wheel, or used tape is a choking danger: bin it at once, and store the counter out of reach, in its pot, after the session. Every printed part is at least 30 mm across.

**It works for every child.** A child who cannot hold and turn at once turns the knob while you hold the base. A child who cannot write says each 0 and 1, and you write it.

**In the story,** the children work on the roof terrace with Signora Ines. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing.

**Clean-up (3 min):** turn until every wheel shows 0. Keep the counter in one piece in a pot, out of reach. Keep the paper with the table. Broken bits go in the bin.

**Ask, don't tell.** Let the child turn, read and write; do not take over. Before turning, ask: "After how many turns will wheel 4 first show 1? Why?" A surprise? Let it surprise; smallest hint: "What did every wheel show before turn 1?" Let the child explain first, before the science page. Link back: "How many ways down had the lentil board?" (16: two at every pin.) After the count, ask: "Which row of your table changed your mind, or proved your guess?" Next week, ask: "How would you count to 31 with wheels?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(4,1fr);gap:2mm}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">9–12 reads alone</span> **9–12:** When will wheel 4 first show 1? Pick a card, or write your own number. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-1turn.svg)
☐ 1 turn</div>
<div markdown="1">![](illustrations/guess-4turns.svg)
☐ 4 turns</div>
<div markdown="1">![](illustrations/guess-8turns.svg)
☐ 8 turns</div>
<div markdown="1">![](illustrations/guess-mine.svg)
☐ my number</div>
</div>

My guess: after ___ turns, because ___.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.2mm 7mm}.box.fix li{line-height:1.35}.g3 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.try2 figure.fig svg{max-height:none}.try2{display:grid;grid-template-columns:60mm 1fr;gap:4mm;align-items:center}.try2 figure.fig{margin:0}</style>

## Build the counter

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Lay the base flat. Numbers 1 and 2 are towards you. The crank pin is at your left.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Put the crank on the pin at the left, arrow on the dot.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Put a wheel on the pin of step 1, digits up, turning it gently until it drops all the way down.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** The same with a wheel on step 2, next to wheel 1.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** The same on step 3, behind wheel 2.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** The last wheel on step 4, behind wheel 1, the highest.

</div>
</div>

<div class="try2" markdown="1">
<div markdown="1">

![](illustrations/try-it.svg)

</div>
<div markdown="1">

**Try it,** a quick peek: the wheels are not set to 0 yet. Turn the crank 4 full turns, arrow back on the dot. Look at wheel 4. What does wheel 4 show? ___

</div>
</div>

Won't drop? Turn it a little until it drops. Never push hard. Hard to line up? Your grown-up sets it.

::: fix If it doesn't work
- **The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
- **A wheel rubs its neighbour?** Push each wheel all the way down on its own step.
- **A wheel wobbles?** The grown-up puts one turn of tape round its pin.
- **Stiff turning?** The grown-up rubs pencil lead on the pin and the slots.
- **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4.6mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg,.tp figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.s11{display:grid;grid-template-columns:42mm 1fr;gap:4.6mm;align-items:center;margin:0 0 1.5mm}.s11 figure.fig{margin:0}.s11 figure.fig svg{max-height:none}.tp{display:grid;grid-template-columns:1fr 52mm;gap:5mm;align-items:start}.tp figure.fig{margin:0}.tp table{margin:0;width:100%}</style>

## Try it: count with the wheels

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

![](illustrations/cards.svg){.strip}

Your guess: after 1, 4 or 8 turns, or your own number? Tick your card again.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Crank arrow not on the dot? Put the crank back on its pin, arrow on the dot.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Lift off the wheels in order 4, 3, 2, 1.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Put back the wheels in order 1, 2, 3, 4, each turned until 0 is at the arrow and it drops.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Check: all four wheels show 0. This is turn 0. Read the 0 or 1 nearest the arrow on each pin, from straight above: a 1 sits just left of the arrow, a 0 just right.

</div>
</div>

<div class="s11" markdown="1">
<div markdown="1">

![](illustrations/step-11.svg)

</div>
<div markdown="1">

**11.** Turn the crank one full turn, arrow back on the dot.

Say "one!" Feels stiff? Turn extra slowly. After each turn, write 0 or 1 for each wheel in the next row. Do step 11 again, up to turn 16. Lifting a wheel? Stop turning first. No hand on the knob.

</div>
</div>

<div class="tp" markdown="1">
<div markdown="1">

| turn | wheel 4 (step 4) | wheel 3 (step 3) | wheel 2 (step 2) | wheel 1 (step 1) |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |

</div>
<div markdown="1">

![](illustrations/plan.svg)

</div>
</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}.page.build figure.fig{margin:0.5mm 0 1mm;text-align:left}.page.build figure.tagw svg{width:120mm;max-height:none}.page.build figure.c4w svg{width:100mm;max-height:none}.sg{display:grid;grid-template-columns:1fr 100mm;gap:4mm;align-items:center}.sg figure.fig{margin:0}.tg{display:grid;grid-template-columns:120mm 1fr;gap:4mm;align-items:center}.tg figure.fig{margin:0}</style>

## Try it: keep counting

<span class="reader">grown-up reads</span> A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

| turn | wheel 4 (step 4) | wheel 3 (step 3) | wheel 2 (step 2) | wheel 1 (step 1) |
|---|---|---|---|---|
| 9 | | | | |
| 10 | | | | |
| 11 | | | | |
| 12 | | | | |
| 13 | | | | |
| 14 | | | | |
| 15 | | | | |
| 16 | | | | |

**12.** Ring each turn where a wheel changes. Wheel 1 changes every ___ turn. Wheel 2 every ___ turns. Wheel 3 every ___ turns. Wheel 4 first shows 1 at turn ___.

<div class="tg" markdown="1">
<div markdown="1">

![](illustrations/tag-boxes.svg){.tagw}

</div>
<div markdown="1">

**13.** Write the tag's circles in the boxes: a dark circle is 1, a light one is 0.

**14.** Find the same four in your table. At which turn? ___ That is the tin's number.

</div>
</div>

<div class="sg" markdown="1">
<div markdown="1">

**15.** Your own number (you choose): draw its four wheels here.

</div>
<div markdown="1">

![](illustrations/circles4.svg){.c4w}

</div>
</div>

::: fix If it doesn't work
- **Wheel 4 shows 1 after only a few turns?** Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops. Count again.
- **Can't tell 0 from 1?** Finish the turn. From above, read the 0 or 1 nearest the arrow: 1 just left, 0 just right. Still unclear? The grown-up traces each 0 and 1 with pencil.
- **All four wheels move at once and one jumps up or skips?** Stop. Push every wheel down on its own step. Set all to 0; count again, extra slowly there.
- **Lost count?** Turn on until all four wheels show 0 again. Count again from turn 0 on paper.
- **The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
- **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.page.build table{font-size:11.3pt}.ans{border-bottom:0.3mm solid #59636e;padding-bottom:5mm!important}.page.build .nine-twelve p{margin:0 0 1.6mm}.tg2{display:grid;grid-template-columns:52mm 1fr;gap:4mm;align-items:center}.tg2 figure.fig{margin:0}.tg2 figure.fig svg{max-height:none}</style>

## What did you find?

| Wheel 4 first showed 1 after… | 1 turn | 4 turns | 8 turns | my number ___ |
|---|---|---|---|---|
| **my guess (tick it again)** | ☐ | ☐ | ☐ | ☐ |
| **what I saw (tick)** | ☐ | ☐ | ☐ | ☐ |

**9–12:** My guess was ___ turns. What I saw: turn ___. Was your guess right?

"Not sure yet" is a real answer. Write what you are not sure about.

### Each wheel on its own

Find the turn where only wheel 1 shows 1: ___. Only wheel 2: ___. Only wheel 3: ___. Only wheel 4: ___.

<div class="tg2" markdown="1">
<div markdown="1">

![](illustrations/tag-small.svg)

</div>
<div markdown="1">

The tin's number (dark is 1, light is 0): ___. Which of these turns add up to it? ___

</div>
</div>

**Show someone** your table. Ask them to guess first when wheel 4 shows 1.

<div class="nine-twelve" markdown="1">

### 9–12 Logbook

<p class="ans"><b>Claim:</b> What did you see? Write it. ___</p>

<p class="ans"><b>Evidence:</b> Which rows of your table show it? Copy the turn numbers here: wheel 2 changed at ___, wheel 3 at ___, wheel 4 at ___.</p>

<p class="ans"><b>Reasoning:</b> Compare when wheel 2 changes with when wheel 1 changes. Then wheel 3 with wheel 2. What do you notice? ___</p>

<p class="ans"><b>Someone says:</b> "Four wheels can only count to 4." Which of your rows answer them? ___</p>

</div>

::: grown-up What to expect (grown-up only, upside down; read it after the count)
<div class="upside" markdown="1">

Wheel 4 first shows 1 at turn 8. 1 0 1 1 is turn 11. Turn 15 is 1 1 1 1. Turn 16 is 0 0 0 0, the same as the start. If wheel 4 showed 1 sooner, a wheel did not start at 0.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
<span class="reader">9–12 reads alone</span> **9–12:** Each wheel changes once for every two changes of the wheel before it.

So alone, wheel 1 is worth 1 turn. Wheel 2 is worth 2, wheel 3 is worth 4 and wheel 4 is worth 8.

Your table: did wheel 4 first show 1 at the turn you guessed?
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish .box.why{column-count:1}.page.finish .box.why .sci2 figure.fig svg{max-height:none}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:62mm 1fr 48mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.sci2{display:grid;grid-template-columns:96mm 1fr;gap:4mm;align-items:center}.sci2 figure.fig{margin:0}.sci2 figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">9–12 reads alone</span> **9–12:** Find circle 35 on your journey map. In it, draw four circles that show your age. Dark is 1, light is 0. Colour the trail to circle 36.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

**Show someone** your four circles. Ask them to guess the number first.

<div class="half-title">The science of the counter</div>

::: why
<div class="sci2" markdown="1">
<div markdown="1">

![](illustrations/science.svg)

</div>
<div markdown="1">

**9–12:** Each wheel changes once for every two changes of the wheel before it.

To read the wheels, add the worth of every wheel that shows 1. 1 0 1 1 is 8 + 2 + 1 = 11.

</div>
</div>

Counting with only 0 and 1 is called **binary**. Each wheel is worth **double** the one before it.

Each wheel has two ways, like a lentil at each lentil-board pin: left or right. 2 × 2 × 2 × 2 = 16 readings, 0 to 15. The lentil board had 16 ways too. On the secret wheel, a sign stood for a number. Here a row of 0s and 1s is the number. You counted crank turns, as with the first gears.

Look at your table. Find turn 15. Why can four wheels not show 16?
:::

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:14mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life .box.grown-up p{margin:0 0 0.6mm}.page.life .bubbles{margin-top:1mm}.act2{display:grid;grid-template-columns:1fr 118mm;gap:3mm;align-items:center}.act2 figure.comic,.act2 figure.fig{margin:0}.act2 figure.fig svg{max-height:none}</style>

<div class="half-title">Counting in everyday life</div>

<div class="tile" markdown="1">

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-fingers.svg)

**9–12:** **Your fingers.** Each finger up is 1, down is 0. One hand can count from 0 to 31.

</div>
<div markdown="1">

![](illustrations/life-photo.svg)

**A phone photo.** A phone keeps every photo as long rows of 0s and 1s.

</div>
<div markdown="1">

![](illustrations/life-odometer.svg)

**A car's distance counter.** Each wheel moves on one step when the wheel beside it passes 9. It counts in tens, not twos.

</div>
<div markdown="1">

![](illustrations/life-clock.svg)

**A clock.** The minute hand goes round 12 times while the hour hand goes round once.

</div>
</div>
</div>

<div class="half-title">Colour the wheels</div>

<div class="act2" markdown="1">
<div markdown="1">

**9–12:** Colour the wheels that show 1 for 5, 9 and 12. Guess first. Then check on your counter.

</div>
<div markdown="1">

![](illustrations/activity.svg)

</div>
</div>

::: grown-up Try this too, another day (grown-up reads aloud)
A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.** Lifting a wheel? Stop turning first. No hand on the knob.

**Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.

Set up: crank arrow on the dot. Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops. Won't drop? Turn it a little; never push hard.

**The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too, 9–12:** Pia: A fifth wheel would come after wheel 4. Draw it on paper. What is it worth?

</div>
<div class="tbubble" markdown="1">

**Try this too, 9–12:** Mira: Pick a number up to 31. Guess its five wheels first. Then count to it: at turn 16, move the fifth wheel you drew on paper to 1. Never change the printed parts. How far can five wheels count?

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
