---
exp_id: PL-2
title: "Telling Time with the Sun"
band: [6-8, 9-12]
adventure: 36      # the station ordinal (cover 'Adventure 36', map circle 36)
tier: core
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py PL-2); words from content/PL-2/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders of experiments/PL-2/cad/pl_2.py via cadfig.py); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/PL-2/cad/oracle.json)"
pages:
  1: "cover: adventure line, title, cover picture (the roof terrace, the noon line, the sun clock with no dots), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have; Grown-up check (plan, times, printing, clear the prints, cut the skewer, test fit)"
  3: "Grown-up check, continued (check the day, choose the spot, the sun, supervision, the stick, check, stop, under 3, every child, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the noon line; Rosa's watch said ten past one; Teo's railing dots and Coil; the Explorer's Question)"
  5: "comic part 1, panels 5-8 (the recall; Pia rubs out the extra parts; the kitchen clock moved in March; the plan)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses on clock cards) + Guess first! (three clock cards)"
  7: "Build the sun clock, steps 1-6, Try it + If it doesn't work (build rows)"
  8: "Dot the shadow, steps 7-10; guess repeated; the table of ten times"
  9: "Find the shortest dot, steps 11-13; If it doesn't work (dot rows, stop row)"
  10: "What did you find? (guess-vs-saw table), Show someone, 9-12 Logbook (CER), What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (12:30 is nearer; It's broken!; clocks went forward; keep it, evidence) + Why it works"
  12: "comic part 2, panels 17-20 (the shadow touches the noon line at ten past one; Rosa keeps it; Best Wrong Guesses; Next Pull)"
  13: "Well done + mark the map (circle 36, trail to a side-quest dot); The science of the shadow"
  14: "The sun and the clock in everyday life (4 tiles), Spot the differences (activity S), Try this too with its safety box"
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-clock-a.svg, illustrations/card-clock-b.svg, illustrations/card-clock-c.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/cards.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg,
  illustrations/comic-4.svg, illustrations/why-sun.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/science-arc.svg, illustrations/life-sundial.svg, illustrations/life-floorline.svg, illustrations/life-ownshadow.svg,
  illustrations/activity.svg]
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r9-PL-2)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "stick, shadow (the cover: the sun clock's stick and the chimney pot's round shadow)", prior: "shadows on the ground", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "noon line (panel 1, the white line on the tiles), chimney pot (panel 1, the clay pot on the brick stack), dot (panel 3, Teo's scraps), sketch (panel 6, Pia's pad), clock cards (panels 9-12, held up)", prior: "light goes in straight lines (panel 5 caption and the pencil's sharp shadow)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child points at a card", new_words: "12, 1 and 2 o'clock (the three clock faces, each with its words)", prior: "the children's cards in panels 9-12", task: "point at one card; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "sunny edge (step 1 label), stand, foot (step 2), stick (step 5), cap (step 6), round shadow (step 7), scale strip, notch (step 9), shade (step 10), ring (step 13)", prior: "the sun clock in the comic (panels 6, 9)", task: "build, dot every 30 minutes, join, ring"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", prior: "the guess cards (same words: 12, 1, 2 o'clock)", task: "tick the guess again, tick what was seen, show someone"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line)", prior: "the table of p8", task: "copy numbers, write three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "sun noon (Why it works and the contrast picture), clocks ahead (panel 15 and Why it works)", prior: "the child's own dots", task: "follow the pictures; compare with own dots"}
  - {block: "Well done and science p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 36 (the map picture and the worked example), side-quest dot (the trail in the picture), Sun highest (the science diagram)", prior: "the child's own dotted paper", task: "draw in circle 36; listen and point at the diagram"}
  - {block: "Everyday life, Spot the differences and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "sundial, light lines, region (their tile pictures), morning, afternoon (the two pictures)", prior: "the child's dotted paper", task: "listen and talk; find five differences; dot again another day"}
reading_check:   # GENERATED by tools/reading_check.py PL-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 15, "p4 6-8": 55, "p5 6-8": 59, "p6 6-8": 40, "p6 9-12": 4, "p8 9-12": 15, "p9 9-12": 14, "p10 6-8": 50, "p10 9-12": 81, "p11 6-8": 57, "p11 9-12": 79, "p12 6-8": 58, "p13 6-8": 39, "p13 9-12": 49, "p14 6-8": 46, "p14 9-12": 90}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 1.9, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 310, "sentences": 22, "max_sentence": 49, "fk": 6.0, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 125, "sentences": 3, "max_sentence": 75, "fk": 16.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 618, "sentences": 45, "max_sentence": 35, "fk": 4.7, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 55, "sentences": 7, "max_sentence": 12, "fk": 1.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 59, "sentences": 11, "max_sentence": 10, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 40, "sentences": 10, "max_sentence": 7, "fk": 0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 23, "sentences": 6, "max_sentence": 9, "fk": 1.8, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 4, "sentences": 1, "max_sentence": 4, "fk": 3.7, "note": "grown-up reads the 6-8 lines; the child points at a card; 9-12 sentence alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 107, "sentences": 9, "max_sentence": 25, "fk": 2.9, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 175, "sentences": 18, "max_sentence": 19, "fk": 2.3, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "6-8", "words": 5, "sentences": 1, "max_sentence": 5, "fk": 0.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 8, "block": "Try it steps", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 2.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 230, "sentences": 22, "max_sentence": 26, "fk": 5.6, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 14, "sentences": 1, "max_sentence": 14, "fk": 4.2, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 157, "sentences": 22, "max_sentence": 28, "fk": 0.9, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 97, "sentences": 10, "max_sentence": 15, "fk": 3.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 50, "sentences": 11, "max_sentence": 7, "fk": 0.3, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 81, "sentences": 12, "max_sentence": 18, "fk": 2.9, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 121, "sentences": 7, "max_sentence": 29, "fk": 7.2, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 18, "sentences": 5, "max_sentence": 6, "fk": 1.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 39, "sentences": 5, "max_sentence": 12, "fk": 2.9, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 79, "sentences": 6, "max_sentence": 18, "fk": 4.6, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 58, "sentences": 11, "max_sentence": 12, "fk": 0.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 26, "sentences": 5, "max_sentence": 10, "fk": 0.1, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 24, "sentences": 3, "max_sentence": 12, "fk": 1.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 15, "sentences": 2, "max_sentence": 10, "fk": 0.7, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 26, "sentences": 3, "max_sentence": 12, "fk": 4.6, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 23, "sentences": 3, "max_sentence": 10, "fk": 3.3, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 27, "sentences": 5, "max_sentence": 9, "fk": 0.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 37, "sentences": 5, "max_sentence": 9, "fk": 1.3, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 19, "sentences": 3, "max_sentence": 10, "fk": 5.5, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 53, "sentences": 5, "max_sentence": 18, "fk": 2.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "9-12", "words": 37, "sentences": 6, "max_sentence": 9, "fk": 1.8, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 168, "sentences": 14, "max_sentence": 28, "fk": 3.9, "note": "adult helper"}
---
+++ page cover

<p class="adv">Adventure 36 · The Rooftop · PL-2 Earth and sky</p>

# Telling Time with the Sun

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can a stick and its shadow tell us what time it is?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

**Needed:** a wooden skewer, 3 to 4 mm thick and at least 13 cm long (the grown-up cuts it) · strong kitchen scissors (grown-up only) · paper, 1 A4 or Letter sheet · tape, about 10 short pieces (you tear them) · a pencil · a clock or timer that shows the time (a phone clock is fine) · a sunny day between late April and late August, with sun on the spot from 11:00 to 15:30.

**Nice to have:** coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 36) · markers (map and page 14) · a yoghurt pot (keep the parts) · Try this too: 1 more sheet, about 6 more pieces of tape; 9–12: a phone compass app. **Top-up:** none.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, on one sunny day. Another day: page 14 with Try this too (never essential). Set-up 15 min (6–8) or 20 min (9–12), then <span style="white-space:nowrap">a 2-minute visit</span> every 30 minutes from 11:00 to 15:30, then 10 min (6–8) or 20 min (9–12) to compare.

**Times:** print a day ahead, about 0.8 h, about 23 g (model estimates); prep 10 min (cut the skewer 2, test fit 3, choose the spot 5); session 45 min (6–8) or 60 min (9–12), spread over four and a half hours; clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/PL-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate.

**Clear the prints (2 min):** peel off loose strings with your fingers only, never a blade. The edges of the scale strip and the stand's foot must feel smooth.

**Cut the skewer (sharp tools stay with you).** Cut one wooden skewer to 13 cm and snip the point off, so both ends are blunt: measure from the blunt end and use strong kitchen scissors. The child does not cut it. Put the cut-off point straight in the bin. Rub the cut end on paper: no splinters.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Push the skewer's cut end into the stand's hole, all the way: the stick stands upright and does not wobble. Push the cap onto the top: it stays on when you tip the stand. Too loose, or thinner than 3 mm: cut a new 3 to 4 mm skewer and try again before the child starts. **A new part is printed before the next session, never during it.**

:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Check the day.** You need sun on the spot from 11:00 to 15:30 by the clock, late April to late August. No sun, no dots: choose another day.

**Choose the spot (5 min), on the day.** Flat ground or a garden table outdoors, in full sun from 11:00 to 15:30, out of the wind. Never a roof edge, a balcony ledge or a window sill. No outdoor spot? A park with a grown-up, or a window spot only if a sunny patch covers the whole sheet from 11:00 to 15:30 (check it the day before); otherwise choose another day. Lay the paper flat, one long edge towards where the sun will be at lunchtime (south), so shadows fall across it. The child tapes the stand's foot down with two pieces of tape across the foot's edge: untaped, a light breeze tips it.

**The sun.** Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper. Wear a sun hat, drink water, and wait in the shade between the dots. On a very hot day, keep each visit short.

**Stay with your child for the whole session;** a grown-up stays with the child at every step. **You do:** cut the skewer, check the spot, keep time and call "Dot time!" every 30 minutes, write the time beside each dot (6–8), read the steps aloud. **The child does:** chooses a sunny spot you have checked, builds the sun clock, guesses, dots the middle of the cap's shadow, measures (9–12) and compares the dots.

**The stick.** The cap stays on the top of the stick. Bend down beside the stick, never over it, to make a dot.

**Check before every session:** the stand, its hole and the cap. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.

**Stop if** the stand or the cap cracks, or the skewer splits: stop, put the parts away out of reach, and use no other stick in their place. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** a cracked piece of a part, the skewer and its cut-off point are a danger (small parts and sharp bits), so keep them out of their reach. Bin broken bits at once, and keep the parts and the skewer out of their reach, in a pot. Every printed part is at least 30 mm across.

**It works for every child.** A child who cannot dot holds the pencil with you, or points while you dot. A child who cannot read the scale strip says the number nearest the dot.

**In the story,** the children work on a roof terrace with Signora Ines. At home: flat ground, a garden or a courtyard; on a roof or balcony, only with a grown-up and away from the railing.

**Clean-up (3 min):** peel off the tape and lift out the stick with its cap on. Keep the dotted paper, the stand, the cap and the scale strip in a pot. Bring everything indoors; do not leave the parts in a hot car or in the sun for days.

**Ask, don't tell.** Let the child dot, read and write; do not take over. Before the first dot, ask: "When will the shadow be shortest, by the clock? Why?" A surprise? Let it surprise; smallest hint: "Which one is wrong, the dots or the clock?" Let the child explain first, before the science page. Link back: "Why is the shadow sharp?" Next week, ask: "When was the shadow shortest?"

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> When is the cap's shadow shortest, by the clock? Show a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-clock-a.svg)
☐ 12 o'clock</div>
<div markdown="1">![](illustrations/card-clock-b.svg)
☐ 1 o'clock</div>
<div markdown="1">![](illustrations/card-clock-c.svg)
☐ 2 o'clock</div>
</div>

**9–12:** My guess: ___ o'clock, because ___.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.25mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}</style>

## Build the sun clock

<span class="reader">grown-up reads</span> A grown-up stays with you. **Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper.** Wear a sun hat, drink water, and wait in the shade between the dots. On a very hot day, keep each visit short.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** In the sun, tape the paper flat at all four corners.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Choose a place along the sunny long edge. Put the stand there, its foot 2 cm from the edge, round foot down, hole up.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Draw round the stand's foot with the pencil.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Tape the foot down with two pieces of tape across its edge.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Push the stick all the way into the stand's hole, with a grown-up's hand flat on the stand.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Push the cap onto the top of the stick, its open end down.

</div>
</div>

Stiff push? Ask a grown-up to push it. **Try it.** Find the cap's round shadow on the paper.

**The cap stays on the top of the stick. Bend down beside the stick, never over it.**

::: fix If it doesn't work
- **The stick leans or wobbles?** Stand the scale strip on its square end beside it: the stick runs along its groove. If not, push it all the way down. Still loose: the grown-up swaps in a new 3 to 4 mm skewer, cut and blunted the same way, and checks it stands upright.
- **The cap falls off?** Push it all the way down. Still loose: the grown-up swaps in a new 3 to 4 mm skewer, cut and blunted the same way.
- **The shadow falls off the paper?** Before the first dot, move the stand nearer the sunny edge, and draw round its foot again.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.25mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}</style>

## Try it: dot the shadow

<span class="reader">grown-up reads</span> **Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper.** Wear a sun hat, drink water, and wait in the shade between the dots. On a very hot day, keep each visit short. The cap stays on the top of the stick. Bend down beside the stick, never over it.

![](illustrations/cards.svg){.strip}

<span class="reader">grown-up reads</span> Your guess: 12, 1 or 2 o'clock? Tick your card again.

<div class="nine-twelve" markdown="1">

**9–12:** My guess: ___ o'clock.

</div>

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7.** 11:00: "Dot time!" Dot the middle of the cap's shadow.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Write the time beside the dot. (6–8: the grown-up writes it.)

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** (9–12) Measure the dot with the scale strip, notch round the stand's middle bump, edge across the dot. Look straight down at the number; it goes in your table.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Go into the shade until the next dot time.

</div>
</div>

<span class="reader">grown-up reads</span> Can't dot? Hold the pencil together, or show the place while the grown-up dots. Come back every 30 minutes: 11:30, 12:00, 12:30, 13:00, 13:30, 14:00, 14:30, 15:00, 15:30. Do steps 7 to 10 each time. (13:00 is 1 pm, 14:00 is 2 pm, 15:00 is 3 pm.)

Before each dot, guess: nearer the stick, or further away? Say it, then dot.

| time | 11:00 | 11:30 | 12:00 | 12:30 | 13:00 | 13:30 | 14:00 | 14:30 | 15:00 | 15:30 |
|---|---|---|---|---|---|---|---|---|---|---|
| **nearer / further (6–8)** | – |  |  |  |  |  |  |  |  |  |
| **length in mm (9–12)** |  |  |  |  |  |  |  |  |  |  |

9–12: before each dot, write the mm you expect, small, in its box.

9–12: have the dots stopped getting shorter? Choose one extra dot time between the two shortest, like 12:45. Extra time: ______ Length: ______ mm

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.25mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}</style>

## Try it: find the shortest dot

<span class="reader">grown-up reads</span> **Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper.** Wear a sun hat, drink water, and wait in the shade between the dots. On a very hot day, keep each visit short. **The cap stays on the top of the stick. Bend down beside the stick, never over it.**

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-11.svg)

**11.** After the last dot, lift the stick out of the stand.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Join the dots with a pencil line, in time order.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Ring the dot nearest the stick.

</div>
</div>

What time is beside your ringed dot? ___

<div class="nine-twelve" markdown="1">

**9–12:** Check with your length row: is your ringed dot the lowest number? ___ mm, at ___.

</div>

::: fix If it doesn't work
- **The stand moved?** Put it back inside the line you drew round its foot. Dot again at the next time.
- **A cloud at dot time?** Wait for the sun, then dot. Write the real time beside the dot.
- **A dot falls off the paper?** Write "off" for that time. Dot the rest.
- **Part of the shadow is on the stand?** Dot the middle of the round as best you can.
- **A dot is further than the scale strip?** Write "more than 165".
- **Two dots look the same?** Ring both. The shortest is between them.
- **The 12:00 dot is not the shortest? "It's broken!"** Nothing is broken. Ask: which one is wrong, the dots or the clock?
- **Stop if** the stand or the cap cracks, or the skewer splits: stop, put the parts away out of reach, and use no other stick in their place. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.ans{border-bottom:0.3mm solid #59636e;padding-bottom:7mm!important}.page.build figure.strip{margin:0.5mm 0 1mm}.page.build figure.strip svg{max-height:none}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.25mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}</style>

## What did you find?

![](illustrations/cards.svg){.strip}

| the dot I ringed | 12 o'clock | 1 o'clock | 2 o'clock | another time ___ |
|---|---|---|---|---|
| **my guess** |  |  |  |  |
| **what I saw** |  |  |  |  |

My guess was ___. What I saw: ___. Was your card right?

"Not sure yet" is a real answer. Dot again on another sunny day.

**Show someone.** Choose one. Show a person your dotted paper. Let them guess the shortest dot first. Or tell them which dot it was.

<div class="nine-twelve" markdown="1">

**9–12 Logbook.**

My guess: ___ o'clock. The shortest dot: ___ mm, at ___. The 12:00 dot: ___ mm.

<p class="ans"><b>Claim:</b> What did you see? Write it. ___</p>

<p class="ans"><b>Evidence:</b> Lay the scale strip on your paper again: the 12:00 dot ___ mm, your ringed dot ___ mm.</p>

<p class="ans"><b>Reasoning:</b> Compare the time of the shortest dot with 12:00. Which is wrong, the dots or the clock? Why do you think so? ___</p>

<p class="ans"><b>Someone says:</b> "The shadow is always shortest at 12 o'clock." Which of your dots answer them? ___</p>

</div>

::: grown-up What to expect (grown-up only, upside down; read it after the dots)
<div class="upside" markdown="1">

In summer the shadow is shortest around the middle of the day, often between half past twelve and half past two by the clock, depending on where you live. It is almost never the 12:00 dot. Near the east edge of a time zone the 12:00 and 12:30 dots can look the same: ring both. Near the west edge the shortest can be the 15:00 dot. The 12:00 dot is often about 2.9 to 61.8 mm longer than the shortest. Dots are about 30 to 208 mm from the stick; an 11:00 or 15:30 dot may run past the scale strip or off the paper. These are model estimates, not bench-tested.

</div>
:::
+++ page comic

![](illustrations/comic-4.svg){.comic}

<style>.page.comic .box.why p{margin:0 0 1mm;line-height:1.35}.page.comic .box.why figure.fig{margin:0 0 1mm}.page.comic .box.why figure.fig svg{max-height:none}</style>

::: why Why it works
![](illustrations/why-sun.svg)

<span class="reader">grown-up reads</span> The Earth turns. So the Sun seems to climb across the sky, then go down. When the **Sun is highest**, the **shadow is shortest**. In summer, clocks are an hour ahead. So the shortest shadow comes after 12 o'clock.

**9–12:** Sun noon is the moment the Sun is highest and the shadow shortest. In summer, clocks are moved one hour ahead, so sun noon comes after 12:00 by the clock. Your town's place in the time zone moves it too. It comes earlier in the east of the zone, later in the west: 4 minutes for each degree. In the far west of a zone that adds an hour or more. The date moves it a few minutes.
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:78mm 1fr 56mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish .why figure.fig{margin:0 0 1mm}.page.finish .box.why figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> **Well done!** Find circle 36 on your journey map. In it, draw the stick with its row of dots. Ring the shortest. Add a small Sun.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> It is the last circle. Colour Coil's trail to a side-quest dot you choose.

**9–12:** Write the time of your ringed dot beside circle 36.

<span class="reader">grown-up reads</span> **Show someone** your dotted paper. Ask them to guess the shortest dot first.

<div class="half-title">The science of the shadow</div>

::: why
![](illustrations/science-arc.svg)

<span class="reader">grown-up reads</span> The Earth turns. So the Sun seems to climb across the sky, then go down. When the **Sun is highest**, the **shadow is shortest**.

**9–12:** **Claim:** my shadow was shortest at ___. **Evidence:** the \_\_\_ dot, \_\_\_ mm (read it on your paper with the strip). **Reasoning:** sun noon came after 12:00 because ___.
:::

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(3,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:11mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life .box.grown-up p{margin:0 0 0.6mm}.page.life .bubbles{margin-top:1mm}.page.life figure.comic{margin:0}</style>

<div class="half-title">The sun and the clock in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-sundial.svg)

**Old sun clocks.** A sundial on an old wall tells sun time. In summer, sun time is behind clock time. In some places the gap is under an hour. In others, the gap is over two hours.

</div>
<div markdown="1">

![](illustrations/life-floorline.svg)

**9–12: Light lines.** Some old buildings have a line on the floor. A spot of sunlight crosses it at sun noon.

</div>
<div markdown="1">

![](illustrations/life-ownshadow.svg)

**Your own shadow.** At midday in summer it is short. In the evening it is very long.

</div>
</div>
</div>

<span class="reader">grown-up reads</span> **Spot the differences.** Find five differences between the morning and the afternoon roof. Which way does the shadow go?

![](illustrations/activity.svg){.comic}

::: grown-up Try this too, another sunny day (never essential): grown-up reads aloud
A grown-up stays with you. **Never look at the sun, directly or through anything: the Looker, glasses, the phone camera. Look only at the shadow on the paper.** Wear a sun hat, drink water, and wait in the shade between the dots. On a very hot day, keep each visit short.

The cap stays on the top of the stick. Bend down beside the stick, never over it. **Stop if** the stand or the cap cracks, or the skewer splits: stop, put the parts away out of reach, and use no other stick in their place. A new part is printed before the next session, never during it.

Set up: a new sheet taped flat in the sun, the stand inside a line drawn round its foot, taped down, the stick and cap on. Stiff push? Ask a grown-up. From 11:00, every 30 minutes until 15:30: dot the middle of the cap's shadow and write the time. Then ring the dot nearest the stick.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Dot again on another sunny day. You choose: a week later, or a month later? Guess first: same time, or not?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the day or the spot; never the stick or the cap. With a compass app (set to true north if it can), lay the phone flat on the paper. Which way is your shortest dot from the stick? Keep the camera off.

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
