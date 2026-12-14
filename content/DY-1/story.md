---
exp_id: DY-1
title: "Straw Rocket Range"
band: [6-8, 9-12]
adventure: 19      # the station ordinal (cover 'Adventure 19', map circle 19)
tier: core
difficulty: 1
session_minutes: {6-8: 35, 9-12: 48}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py DY-1); words from content/DY-1/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (22 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:
  1: "cover: adventure line, title, cover picture (the courtyard lane, the launcher on the tape line with empty holes, a straw and a rocket in the children's hands, three chalk circles), Explorer's Question, facts"
  2: "What you need: who's who, the parts tray from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the prints, test fit, paper)"
  3: "Grown-up check, continued (set-up, launching, eyes, abilities, straws, who does what, check and Stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Rosa's three chalk circles, the landing game, what if we had a launcher?)"
  5: "comic part 1, panels 5-8 (Ines's launcher and former, own straws with name tapes, name your hole first, the recall)"
  6: "comic part 1, panels 9-12 (guess first, three guesses, Go!) + Guess first! (three picture cards)"
  7: "Build it, steps 1-8 + fair test + help rows"
  8: "Try it, steps 9-19 with every launch safety line"
  9: "The three holes, steps 20-23, the 9-12 table, If it doesn't work"
  10: "What did you find? (tick row) + my choice + 9-12 Logbook with dot chart + What to expect (upside down)"
  11: "comic part 2, panels 13-17 (open nose flop, Where did the air go?, fold it, three tries in each hole, the shed roof)"
  12: "comic part 2, panels 18-22 (the markers, keep the wrong guess, up and forward, Saturday, Next Pull: the windmill)"
  13: "Well done + mark the map (circle 19, trail to 20); The science of the straw rocket; Try this too (two bubbles and its safety block); Show someone"
  14: "Everyday life (4 tiles) + Spot the differences (activity S)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-DY-1)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "paper rocket, hole (the cover: the launcher with a straw in a hole and a rocket on it)", prior: "blowing through a drinking straw", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "chalk circles, near / middle / far (panels 1-2, drawn on the paving), landing game, launcher, former (panel 5, Ines holds them), name tape (panel 6, M, T, P on the straws)", prior: "a syringe push through water (panel 8, the thought bubble)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "hole 5, 45, 80 (the three cards: the straw almost flat, slanted, almost straight up)", prior: "the children's cards in panels 10-12", task: "tick one picture; say why"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "short end / long end (step 1 and 7 pictures), fin (step 5), launch line (step 9), puff (step 13), marker (step 15), heel-to-toe step (step 18), middle value (page 9 table)", prior: "rolling paper round a pencil", task: "build, launch, place markers"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), farthest (the tick row of three tents)", prior: "the markers still in the lane", task: "tick the farthest; name a hole for the landing game"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "dot chart (the empty chart), claim, evidence, reasoning (each its own line)", prior: "the page 9 table", task: "count, draw three dots, write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "open nose (panel 14, the dark opening), blunt (panel 15, the taped tip), up and forward (panel 20, the three arcs)", prior: "the child's own tries", task: "follow the pictures; compare with own results"}
  - {block: "Well done, science, Try this too p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 19 (the map picture), closed nose (the science picture), shares the push (the three paths)", prior: "the child's own markers", task: "draw in circle 19; listen; choose a Try this too"}
  - {block: "Everyday life and spot the differences p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "long jump, sprinkler, paper plane (each with its tile picture)", prior: "the launches", task: "listen and talk; find 8 differences"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-hole5.svg, illustrations/guess-hole45.svg, illustrations/guess-hole80.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg,
  illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg,
  illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg,
  illustrations/step-15.svg, illustrations/step-16.svg, illustrations/step-17.svg, illustrations/step-18.svg, illustrations/step-19.svg, illustrations/step-20.svg, illustrations/step-21.svg, illustrations/step-22.svg, illustrations/step-23.svg,
  illustrations/find-rows.svg, illustrations/chart.svg, illustrations/comic-4.svg, illustrations/comic-5.svg,
  illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/why-air.svg, illustrations/why-paths.svg,
  illustrations/life-ball.svg, illustrations/life-jump.svg, illustrations/life-sprinkler.svg, illustrations/life-plane.svg,
  illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py DY-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 14, "p4 6-8": 43, "p5 6-8": 49, "p6 6-8": 46, "p6 9-12": 4, "p8 9-12": 25, "p9 9-12": 34, "p10 6-8": 52, "p10 9-12": 68, "p11 6-8": 55, "p12 6-8": 59, "p13 6-8": 53, "p13 9-12": 152, "p14 6-8": 17}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 8.0, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 376, "sentences": 25, "max_sentence": 42, "fk": 5.5, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 181, "sentences": 5, "max_sentence": 94, "fk": 14.2, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 785, "sentences": 60, "max_sentence": 38, "fk": 4.5, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 43, "sentences": 8, "max_sentence": 7, "fk": 2.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 49, "sentences": 8, "max_sentence": 9, "fk": 2.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels", "bubbles": 5}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 46, "sentences": 12, "max_sentence": 7, "fk": 0.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels", "bubbles": 8}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 20, "sentences": 7, "max_sentence": 5, "fk": 2.6, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 4, "sentences": 1, "max_sentence": 4, "fk": 3.7, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 257, "sentences": 31, "max_sentence": 20, "fk": 1.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "9-12", "words": 25, "sentences": 3, "max_sentence": 13, "fk": 1.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 255, "sentences": 33, "max_sentence": 16, "fk": 2.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 34, "sentences": 4, "max_sentence": 18, "fk": 2.6, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 172, "sentences": 22, "max_sentence": 18, "fk": 1.9, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 187, "sentences": 29, "max_sentence": 13, "fk": 2.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 52, "sentences": 10, "max_sentence": 9, "fk": 0.7, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 68, "sentences": 9, "max_sentence": 14, "fk": 3.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 149, "sentences": 12, "max_sentence": 24, "fk": 6.1, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 55, "sentences": 14, "max_sentence": 10, "fk": -0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 59, "sentences": 12, "max_sentence": 7, "fk": 2.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 22 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 35, "sentences": 7, "max_sentence": 8, "fk": 2.2, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 14, "sentences": 2, "max_sentence": 8, "fk": 2.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 39, "sentences": 8, "max_sentence": 8, "fk": 1.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 108, "sentences": 9, "max_sentence": 18, "fk": 5.4, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 44, "sentences": 4, "max_sentence": 17, "fk": 3.2, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 298, "sentences": 25, "max_sentence": 80, "fk": 4.2, "note": "adult helper"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 52, "sentences": 10, "max_sentence": 8, "fk": 1.2, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 17, "sentences": 4, "max_sentence": 7, "fk": 5.5, "note": "page text"}
---

+++ page cover

<p class="adv">Adventure 19 · The Courtyard · DY-1 Motion</p>

# Straw Rocket Range

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Which hole sends the paper rocket farthest: 5, 45 or 80?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult
<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** straws: a new, clean bendy drinking straw for each child who blows, their own, never shared, plus one spare; thin, 5 to 7 mm across, plastic or PLA, not paper; none at home? Buy a pack of bendy straws (5 to 7 mm, plastic or PLA, about EUR 3): a straight straw does not work · paper: 3 strips of printer paper, 100 × 60 mm (1 rocket, 2 spares; 9–12 Try this too: one more), and 5 sheets for 9 markers (one half spare) · tape, 12 to 25 mm wide, about 2 m (rocket seam, fins and nose, a name tape for each straw, the launch line) · pencil (the numbers on the markers, the initial on each name tape) · scissors and a ruler (grown-up only).

**Nice to have:** journey map, A3 or 2 × A4 (mark circle 19) · coloured pencils or felt pens (map and page 14) · a yoghurt pot (keep the parts).

**Sizes:** one launcher and one former, no sizes to choose. A loose straw gets tape; a straw too fat gets swapped (the test fit below).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, except Try this too. Another day: Try this too (page 13, about 10 min) and page 14. Pause? After step 8 (keep the rocket in the pot; each straw in its own cup, with its name tape). Do it outdoors, on a dry day with little wind. Wet or windy this week? Do the next adventure now and this one in a buffer week, on a dry, calm day. **Times:** print a day ahead, about 1.6 h, 53 g (model estimates); test fit 3 min; paper 3 min; set-up 5 min; session 35 min (6–8) or 48 min (9–12), without Try this too; clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-1/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate. **Clear the prints:** peel off any brim or thin edge with your fingers only, never a blade, never sanding; it goes in the bin. The inside of each hole must be smooth.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Hold the launcher's foot; bend a straw like an L and push its long end into each hole from the back, up to the bend: it must slide in and stay at the angle by itself. Cut one strip of printer paper, 100 × 60 mm, roll it round the former from the knob up, and slide it onto the straw: it must slide on and off freely; keep it as a spare. Straw loose in a hole: wrap one layer of tape round the straw where it sits in the hole; add one layer at a time until it is snug. Straw too fat for the holes: use a thinner straw; never force, cut or sand the launcher. **A new part is printed before the next session, never during it.**

**Paper (3 min), the day before:** cut 2 more strips (3 in all) of printer paper, 100 × 60 mm. Cut 5 sheets in half and fold 9 of the halves into tents that stand up: the markers. The scissors stay with you, never with the child.
:::


+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Session day, set-up (5 min).** Outdoors, on a dry day with little wind: a yard or a quiet paved path, away from roads. No yard? A park, with you; passers-by and dogs stay out of the lane too. No outdoor space? A large indoor hall (a gym or community hall) with a ceiling at least 3 m high over the whole lane, the same 10 m lane, nothing breakable, no lamp, window or picture within reach of a rocket. Hole 80 rises up to about 2.4 m (model). Find a flat lane about 10 m long and 3 m wide, with nobody in it; outdoors, no roof, tree or wall beside it. Tape a line across the ground: the launch line. The child writes 5, 45 or 80 on three markers each, and their initial on a tape: their name tape.

**Launching.** **Anything that spins or flies is guarded and never aimed at a person.** The straw points down the empty lane, never at anyone. **One launcher at a time:** the child blows, and you kneel beside them, behind the launch line. Before every puff the child asks "Lane clear?" and blows only after you say "Clear!". Everyone else stays behind the launch line, to one side, a big step from the launcher. Nobody goes into the lane until the child's mouth is off the straw. The child lies behind the launcher, face behind the holes, one hand on its foot (it tips easily), and never looks down the front of a straw. Blow out, never suck in. The first try has an open nose on purpose: let it drop. From the second try on, the nose is folded and taped blunt: never add a point, a pin, clay or coins.

**Eyes.** Nobody stands or sits in front of the launcher or along the flight line. Launch only down the empty lane, never towards a person, a window or a pet. The child's eyes stay behind the launcher. From the second try on, you check the nose is folded soft and taped blunt. With hole 80 the rocket falls close: everyone watches it and turns their face away.

**Can't lie down?** The child kneels behind the launcher, face behind the holes. **Can't blow hard?** A grown-up or older child blows through their own straw; the child asks "Lane clear?" and places the markers.

**Straws: one for each child, never shared.** Each child blows only through their own straw, marked with their name tape. Nobody puts the launcher, the former or a rocket in their mouth. A child who feels dizzy stops and breathes normally; a few calm breaths between puffs.

**Stay with the child for the whole session.** **You do:** print, cut the paper, test the fits, choose the lane and call "Clear!". **The child does:** guesses, builds the rocket, moves the straw, asks "Lane clear?", blows, places the markers and says what they find.

**Check before every session:** the launcher's three holes and thin walls, and the former. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the launcher or the former cracks, a straw splits, a child feels dizzy, or anyone walks into the lane: stop and wait until the lane is clear or the child is well again. A broken part: put the parts away; a new one is printed before the next session.

**Younger children in the house (under 3):** bin any broken bit at once; store the parts, the straws and the tape out of reach. Every printed part, rocket and marker is bigger than 30 mm.

**In the story,** the children fetch a rocket only after the blower's mouth is off the straw, and one stays on a low shed roof. At home too: never climb for a rocket; roll a new one. Nobody stands on a bench or a wall to watch. As with the story's printer, children stay away from a running printer.

**Clean-up (3 min), straight after the session:** pick up everything; recycle paper, bin broken bits. Each child's straw goes in the bin or is washed and kept for that child only. Wipe the parts. Keep the parts together in a pot.

**Ask, don't tell.** At the guess, ask: "Why do you think so?" If the first rocket drops, let it fail, then ask: "Where did the air go?" Don't roll, tape or launch for the child, or say which hole wins before the markers are down. Before the science page, let the child explain first. Link back: "A push went through water in a tube. What does it go through here?" Next day, ask: "Which hole lands closest?"
:::


+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which hole goes farthest? Tick a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-hole5.svg)
☐ **hole 5**</div>
<div markdown="1">![](illustrations/guess-hole45.svg)
☐ **hole 45**</div>
<div markdown="1">![](illustrations/guess-hole80.svg)
☐ **hole 80**</div>
</div>

**9–12:** My guess: hole ___, because ___.
:::

+++ page build

<style>figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Build it

<span class="reader">grown-up reads</span> **Never point a straw at anyone. Your straw is only yours: never share it.** A grown-up stays with you. Fiddly rolling or taping? A grown-up holds the paper and tears the tape pieces. You press them on.

![](illustrations/parts-7.svg){.strip}

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Wrap your name tape round the short end of your straw. Put it a finger from the tip.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Roll a paper strip round the former, snugly, not tight, from the knob up.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Tape the join of the paper along its whole length.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Slide your rocket off the former.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Pinch a finger-long piece of tape onto one end, the back: a fin.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Pinch a second fin on the other side of the back end.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Bend your straw at its bend. The short end points back.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Hand on the foot, push the long end into hole 45 from behind. It goes in up to the bend. The short end points back at you, low.

</div>
</div>

**Fair test:** the same rocket, the same person blowing, one short, hard puff, the same launch line, all nine tries. Change only the hole. Choose together who blows all nine tries; the others place the markers and wait with their own straws. Each child launches their own rocket afterwards.

**Straw loose in its hole?** Wrap tape round the straw where it sits in the hole, turn after turn, until it is snug. **Straw won't go in?** Stop; never force it. Ask a grown-up for a thinner straw.

**A part cracks?** Stop. Put the parts away. A new part is printed before the next session.


+++ page build

<style>.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Try it

<span class="reader">grown-up reads</span> **Anything that spins or flies is guarded and never aimed at a person.** The straw points down the empty lane, never at anyone. One launcher at a time. Ask "Lane clear?" and blow only after the grown-up says "Clear!". Everyone else stays behind the launch line. Lie behind the launcher, face behind the holes; never look down the front of a straw. Blow out, never suck in. Only your own straw. Dizzy? Stop and breathe normally. Nobody goes into the lane until your mouth is off the straw.

**Eyes:** Nobody is in front of the launcher or along the flight line. Launch only down the empty lane. Keep your eyes behind the launcher. After the first try, a grown-up checks the nose is folded soft. Watch every rocket until it lands. If it falls near you, turn your face away.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Stand the foot's front edge on the launch line, arrow down the lane.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Slide the rocket onto your straw's long end. Its fins point to the launcher.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Lie behind the launcher, face behind the holes, a hand on its foot. Can't lie down? Kneel.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Ask "Lane clear?" Wait for "Clear!"

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Try it: one short, hard puff into the short end. Mouth off the straw.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Rocket dropped by the launcher? Where did the air go? See the first help row, then steps 10 to 13.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Now stand a marker with your hole's number at the rocket's nose.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Bring the rocket back behind the launch line.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Do steps 10 to 16 until three markers stand.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** 9–12: heels on the launch line, count heel-to-toe steps to each marker.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** Pick up the nearest and the farthest marker. Leave the middle one.

</div>
</div>



+++ page build

<style>.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Try it: the three holes

<span class="reader">grown-up reads</span> **Every puff:** "Lane clear?" "Clear!" One launcher at a time. Everyone else stays behind the launch line. Lie behind the launcher, face behind the holes. One hand on its foot. The straw points down the empty lane, never at anyone. Blow out, never suck in. Only your own straw. Dizzy? Stop and breathe normally. Nobody goes into the lane until your mouth is off the straw.

**Eyes:** Nobody in front of the launcher or along the flight line. Launch only down the empty lane. Keep your eyes behind the launcher. After the first try, a grown-up checks the nose is folded soft. Watch every rocket until it lands. If it falls near you, turn your face away.

**Fair test:** same rocket, same person blowing, one short, hard puff. Same launch line for all nine tries. Change only the hole.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Hand on the foot. Straw into hole 5, up to the bend.

</div>
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Three tries, as in steps 10 to 16. Keep the middle 5 marker.

</div>
<div markdown="1">

![](illustrations/step-22.svg)

**22.** Hand on the foot. Straw into hole 80, up to the bend.

</div>
<div markdown="1">

![](illustrations/step-23.svg)

**23.** Three tries, the same way. Keep the middle 80 marker.

</div>
</div>

<div class="nine-twelve" markdown="1">

**9–12:** before you pick up a marker, count heel-to-toe steps from the launch line to each one. Write them here. Circle the middle value.

| hole | try 1 | try 2 | try 3 | middle value |
|---|---|---|---|---|
| **45** |  |  |  |  |
| **5** |  |  |  |  |
| **80** |  |  |  |  |

</div>

::: fix If it doesn't work
- **Rocket drops by the launcher?** Where did the air go? Take it off the straw. Fold the tip over twice and tape it closed: blunt. Never add a point, a pin, clay or coins.
- **Straw slips in its hole, or the rocket goes off crooked?** Wrap tape round the straw where it sits in the hole, turn after turn, until it is snug.
- **Rocket won't slide onto the straw?** Roll a new one round the former, a little looser.
- **Rocket tumbles or flies off sideways?** Press the fins flat, one on each side, straight along the rocket.
- **Markers far apart for one hole?** The same person blows, the same way each time: one short, hard puff. Keep the middle marker.
- **Rocket lands on a roof or in a tree?** Leave it there; never climb. Roll a new rocket from a spare strip.
- **Feel dizzy?** Stop, sit up and breathe normally. Take a few calm breaths between puffs.
- **Not sure yet which is farthest?** Do three more tries with the two closest holes.
:::


+++ page build

<style>.page.build .box.grown-up{column-count:1}.page.build .wline{height:7mm;border-bottom:0.3mm solid #8c959f;margin:0 0 1.2mm}figure.strip{margin:0.5mm 0 1mm}figure.strip svg{max-height:none}.upside{transform:rotate(180deg)}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

### What did you find?

Look at the three middle markers. Which one is farthest?

![](illustrations/find-rows.svg){.strip}

Not sure yet? That is a real answer. Do three more tries with the two closest holes.

Why do you think that hole went farthest? Say it.

**My choice for the landing game:** hole ___.

Your guess was hole ___. Was it the same?

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Count heel-to-toe steps to the three middle markers still in the lane.

hole 5: ___ steps · hole 45: ___ steps · hole 80: ___ steps

Draw a dot for each hole on the chart. Which dot is highest?

![](illustrations/chart.svg){.strip}

**Claim:** Which hole will you name for the landing game?

<div class="wline"></div>

**Evidence:** What did you see? Write the three middle values.

<div class="wline"></div>

**Reasoning:** Why does that hole send the rocket farthest?

<div class="wline"></div>

</div>

::: grown-up Grown-up check
When the three middle markers are down, ask: "Was your guess right? Which marker changed your mind?" A wrong guess is a good result: it is what the markers are for. **9–12:** Claim = which hole went farthest; Evidence = the three middle values; Reasoning = why, in the child's own words. Accept any reason that uses the markers.

<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Hole 45 lands farthest: about 1.5 to 4.5 m from the launch line, often about three times as far as hole 80. Hole 5 and hole 80 both land shorter, about 0.4 to 2 m. With the nose open the rocket drops within about half a metre of the launcher. The three tries of one hole can differ by about a metre; the middle marker settles it. Look at which hole is farthest, not at exact numbers.

</div>
:::


+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.6mm;line-height:1.35}.mm2{display:grid;grid-template-columns:44mm 1fr 32mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.page.finish .box.grown-up{column-count:1;margin:1.2mm 0;font-size:11pt;line-height:1.36}.why2{display:grid;grid-template-columns:50mm 58mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.page.finish .bubbles{margin-top:1mm;gap:3mm;grid-template-columns:2fr 3fr}.page.finish .tbubble{padding:1.2mm 3mm;line-height:1.35}</style>

<div class="mm2" markdown="1">
<div markdown="1">

![](illustrations/mapmark.svg){.comic}

</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 19 on your map. Draw three paths from one launcher. Circle the farthest. Colour Coil's trail to circle 20. **Show someone** your launcher. Ask them to guess the farthest hole first.
:::

</div>
<div markdown="1">

![](illustrations/stamp.svg)

</div>
</div>

::: why The science of the straw rocket
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-air.svg)

</div>
<div markdown="1">

![](illustrations/why-paths.svg)

</div>
<div markdown="1">

Hole 45 sends the rocket **up and forward**. It **stays up** and keeps going.

</div>
</div>

**9–12:** Blowing pushes air along the straw. The closed nose stops it, so the air pushes the rocket off. The puff is the same for every hole; only the direction changes. A push can travel through water in a tube; here a breath's push travels through air. Hole 5 sends the rocket mostly forward, but it starts low and falls to the ground very soon. Hole 80 sends it mostly up. It stays up for a long time but moves forward slowly. Hole 45 shares the push between up and forward, so it goes farthest of the three. **Claim, Evidence, Reasoning:** does this match your markers and your reasoning?
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Choose a puff to test: soft or hard. Farther or closer than usual? Guess! Three usual puffs in hole 45. Then three of yours, marked S or H. Which middle marker is farther?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Name one thing to change: the puff or the rocket's length, never the straw or the nose. A new length: a grown-up cuts one more strip. Three tries with your usual rocket in hole 45, then three changed. Which middle marker is farther?

</div>
</div>

::: grown-up Try this too
**Set-up:** the launcher's foot on the launch line, arrow down an empty lane about 10 m long and 3 m wide, on paving, away from roads, outdoors with no roof, tree or wall beside it, on a dry day with little wind, or in a large hall with a ceiling at least 3 m high over the whole lane and nothing breakable (no lamp, window or picture) within reach; your own straw in hole 45, up to the bend. Rocket on, nose closed, fins towards the launcher. **Anything that spins or flies is guarded and never aimed at a person.** A grown-up kneels beside you, behind the launch line. One launcher at a time. Ask "Lane clear?" and blow only after the grown-up says "Clear!". Everyone else stays behind the launch line. Lie behind the launcher, face behind the holes, one hand on its foot; never look down the front of a straw. Can't lie down? Kneel behind the launcher, face behind the holes. Can't blow hard? A grown-up or older child blows through their own straw. Blow out, never suck in. Only your own straw, never shared. **Eyes:** Nobody is in front of the launcher or along the flight line. Launch only down the empty lane. Keep your eyes behind the launcher. A grown-up checks the rocket's nose is folded soft first. Hole 80 falls close: watch it, turn your face away. Nose folded and taped blunt; never add a point, a pin, clay or coins. Nobody goes into the lane until your mouth is off the straw. Dizzy? Stop and breathe normally. A rocket on a roof stays there; never climb. **Stop if** the launcher or the former cracks, a straw splits, you feel dizzy, or anyone walks into the lane.
:::


+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(2,1fr);gap:2.5mm}.page.life .tile{padding:1.5mm 2mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig svg{max-height:22mm}.page.life p{margin:0 0 1mm;line-height:1.35}.page.life .half-title{margin-top:1mm}</style>

<div class="half-title">Up and forward in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-ball.svg)

<span class="reader">grown-up reads</span> **A ball.** Throw it up and forward to reach far.

</div>
<div class="tile" markdown="1">

![](illustrations/life-jump.svg)

<span class="reader">grown-up reads</span> **A long jump.** Jumpers leap up and forward to land far.

</div>
<div class="tile" markdown="1">

![](illustrations/life-sprinkler.svg)

<span class="reader">grown-up reads</span> **A garden sprinkler.** Its water goes up and forward. It wets the lawn far away.

</div>
<div class="tile" markdown="1">

![](illustrations/life-plane.svg)

<span class="reader">grown-up reads</span> **A paper plane.** Throw it forward and a little up. Never throw it at a person.

</div>
</div>

<div class="half-title">Spot the differences</div>

<span class="reader">grown-up reads</span> Find 8 differences between the two launches. Circle them. Which picture shows the farthest hole? Colour it.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
