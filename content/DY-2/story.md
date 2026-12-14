---
exp_id: DY-2
title: "The Longest Spin"
band: [6-8, 9-12]
adventure: 20      # the station ordinal (cover 'Adventure 20', map circle 20)
tier: core
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py DY-2); words from content/DY-2/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the courtyard table, the box lid with top A and top B standing, the same marks; Signor Aldo's windmill on the balcony), Explorer's Question, facts"
  2: "What you need: who's who, the parts tray from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the prints, test fit, the string, weigh the tops)"
  3: "Grown-up check, continued (set-up, who does what, spinning tops, check and Stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the gust, the windmill stops, two pegs: near the middle or at the tips?, find out first)"
  5: "comic part 1, panels 5-8 (Ines's two tops, thick in the middle / at the edge, 14 g each, the straw-rocket recall)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses, Go!) + Guess first! (three picture cards)"
  7: "Build it, steps 1-4 + If it doesn't work (loose, tight, cracked)"
  8: "Try it 1: a flick race, steps 5-9, flick table, Was that a fair race? + If it doesn't work"
  9: "Try it 2: the string starter, steps 10-19, race card + If it doesn't work"
  10: "What did you find? (tick rows) + Signor Aldo's pegs + 9-12 Logbook + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (the flick argument, Was that a fair race?, one thing changed, the string races)"
  12: "comic part 2, panels 17-20 (keep the wrong guess, weight at the edge, the pegs at the tips, Next Pull: the magnet through card)"
  13: "Well done + mark the map (circle 20, trail to 21); The science of spin; Try this too (two bubbles and its safety block); Show someone"
  14: "Spin in everyday life (3 tiles; the optional skater tile cut) + Design your own top (activity D) with the race safety lines"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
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
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r6-DY-2)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "top, spins (the cover: top A and top B standing in the box lid)", prior: "spinning a coin or a toy top", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "windmill, gust (panel 1, drawn turning), clothes pegs (panel 3, Aldo holds two up), tips / middle (panel 3, the blades), top A / top B, thick (panel 6, the two tops side on), 14 g (panel 7, the scale), the same (panel 11, Mira's Logbook)", prior: "the straw rockets (panel 8, the Logbook drawing)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "longer, the same (the three cards: top A side on, top B side on, A = B)", prior: "the children's cards in panel 12", task: "tick one picture; say why"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "spindle, round tip, groove, flat (parts tray p2 and step 2's zoom), starter, prongs, winding line, fixed loop (steps 11, 12 and 14 pictures; the parts tray p2), flick (step 5 picture), race card (page 9 table)", prior: "timing with a phone timer", task: "build, flick, wind, pull, write times"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), pegs near the middle / at the tips (the two windmill pictures)", prior: "the guess cards (same drawings), the race card on page 9", task: "tick the guess, the winner of each race, the windmill"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "middle value (defined on page 9 beside the race card), mass (said as 'both weigh about 14 g: the same mass'), claim, evidence, reasoning (each its own line)", prior: "the race card", task: "write two middle values and three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "fair race (panel 14, Ines asks; panel 15, Mira's one finger), evidence (panel 17, the Best Wrong Guesses page), weight at the edge (panel 18, Pia's finger round top B's edge)", prior: "the string races the child just ran", task: "follow the pictures; compare with own results"}
  - {block: "Well done, science, Try this too p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 20 (the map picture and the worked example), weight far from the middle (the two cut-open tops with dots)", prior: "the child's own races", task: "draw in circle 20; listen; choose a Try this too"}
  - {block: "Everyday life and design p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "yo-yo, potter's turntable, roundabout (each with its tile picture)", prior: "top A and top B", task: "listen and talk; draw dots for weight; guess; race the printed top most like it"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-a.svg, illustrations/guess-b.svg, illustrations/guess-same.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg,
  illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg,
  illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg,
  illustrations/step-15.svg, illustrations/step-16.svg, illustrations/find-rows.svg, illustrations/pegs.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/why-weight.svg, illustrations/why-bars.svg,
  illustrations/life-yoyo.svg, illustrations/life-potter.svg, illustrations/life-roundabout.svg,
  illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py DY-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 12, "p4 6-8": 55, "p5 6-8": 42, "p6 6-8": 29, "p6 9-12": 18, "p9 9-12": 35, "p10 6-8": 42, "p10 9-12": 50, "p11 6-8": 46, "p12 6-8": 54, "p13 6-8": 34, "p13 9-12": 125, "p14 6-8": 38}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 2, "max_sentence": 5, "fk": -0.7, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 392, "sentences": 28, "max_sentence": 38, "fk": 5.1, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 101, "sentences": 3, "max_sentence": 47, "fk": 13.3, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 590, "sentences": 39, "max_sentence": 50, "fk": 5.0, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 55, "sentences": 10, "max_sentence": 10, "fk": 1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 42, "sentences": 8, "max_sentence": 10, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 29, "sentences": 9, "max_sentence": 6, "fk": -1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 23, "sentences": 7, "max_sentence": 5, "fk": -1.5, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 18, "sentences": 2, "max_sentence": 11, "fk": 1.0, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 69, "sentences": 9, "max_sentence": 18, "fk": 1.1, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 117, "sentences": 11, "max_sentence": 24, "fk": 2.1, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 1.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 118, "sentences": 14, "max_sentence": 18, "fk": 1.4, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 145, "sentences": 17, "max_sentence": 15, "fk": 1.6, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "6-8", "words": 19, "sentences": 2, "max_sentence": 10, "fk": 1.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 35, "sentences": 5, "max_sentence": 11, "fk": 1.6, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 132, "sentences": 16, "max_sentence": 14, "fk": 1.3, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 246, "sentences": 24, "max_sentence": 20, "fk": 3.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "count", "band": "6-8", "words": 29, "sentences": 4, "max_sentence": 10, "fk": 1.1, "note": ""}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 42, "sentences": 8, "max_sentence": 10, "fk": 1.3, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 50, "sentences": 8, "max_sentence": 9, "fk": 2.7, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 112, "sentences": 6, "max_sentence": 45, "fk": 6.9, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 46, "sentences": 11, "max_sentence": 10, "fk": 0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 54, "sentences": 11, "max_sentence": 8, "fk": 0.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 26, "sentences": 4, "max_sentence": 12, "fk": 1.5, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 20, "sentences": 2, "max_sentence": 10, "fk": 1.9, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 30, "sentences": 6, "max_sentence": 9, "fk": 0.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 14, "sentences": 3, "max_sentence": 7, "fk": 0.6, "note": "page text"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 87, "sentences": 10, "max_sentence": 16, "fk": 2.5, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 38, "sentences": 4, "max_sentence": 16, "fk": 3.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 185, "sentences": 13, "max_sentence": 37, "fk": 4.6, "note": "adult helper"}
    - {"page": 14, "block": "count", "band": "6-8", "words": 22, "sentences": 3, "max_sentence": 11, "fk": 2.3, "note": ""}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 37, "sentences": 5, "max_sentence": 12, "fk": 1.6, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 38, "sentences": 6, "max_sentence": 10, "fk": 0.5, "note": "page text"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 198, "sentences": 14, "max_sentence": 37, "fk": 4.6, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 20 · The Courtyard · DY-2 Motion</p>

# The Longest Spin

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Two tops weigh the same. Which one spins longer?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** string, about 60 cm, thin and smooth (kitchen or parcel string) · a clock or timer (a phone timer works) · a cardboard box lid, at least 30 cm across, with a rim (card/cardboard; the tops spin only inside it).

**Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 20) · coloured pencils or markers (map and page 14) · kitchen scale (9–12: weigh the two tops) · tape (a loose spindle) · yoghurt pots (keep the parts) · paper (Try this too).

**Sizes:** the spindles carry M; the test fit says when to print spindle S.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, without Try this too (optional, 10 min). Another day: page 14. Pause? After step 9 (keep the parts in the pot). Spin the tops indoors, at a flat table. **Times:** print a day ahead, about 1.3 h, 41 g (model estimates); test fit 2 min; string 2 min; set-up 2 min; session 40 min (6–8) or 50 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-2/`. **Set top A and top B to 100 % infill (solid), so they weigh the same:** about 41 g, 1.3 h in all, one plate (model estimate). Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`.

**Clear the prints:** peel off any brim or loose strings with your fingers only, never a blade, and never sand them; they go in the bin. Look into the middle hole of each top: no string of plastic inside. The round tip of each spindle must be smooth; if it is rough or chipped, print that spindle again.

**Test fit (2 min), right after printing,** so a reprint is done before session day. Push a spindle into each top, round tip first, from the letter side, flat side to the flat of the hole, until the groove on the spindle meets the top. It must go in with a firm push and must not turn in the top when you twist it. Loose: wrap one turn of tape round the spindle at the tape mark (the letter T). Tight: never force, cut or sand it; print spindle S from `fit_variants.3mf` (S near its top end). **A new part is printed before the next session, never during it.**

**The string (2 min), the day before.** Cut 60 cm of string (you cut, never the child). Tie a fixed loop at one end (a knot that does not slide), big enough for two fingers. Never tie the other end to the spindle: it must slip off when the pull ends.

**9–12, weigh the tops (1 min):** top A and top B each weigh about 14 g on the kitchen scale. If they differ by more than 1 g, check that no brim or string of plastic is left on one of them.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Session day, set-up (2 min).** Lay the box lid on a smooth table, rim up. Check the table is flat: a round pencil laid on it should not roll. Put out the two tops with their spindles, the starter, the string, a timer and a pencil.

**While you test: stay with your child for the whole session.** **You do:** print, test the fit, cut the string, set up the lid, run the timer when your child asks, hold the starter and lift it for a 6–8 child (a 9–12 child holds it in one hand and pulls with the other), and stay within reach. **The child does:** guesses, pushes in the spindles, flicks, winds, pulls, says "Go!" and "Stop!", records and explains. A stiff push? You push the spindle in while the child holds the top.

**Spinning tops.** A grown-up stays with the child. The tops spin only inside the box lid. Pull the string sideways, along the table, never up towards a face, and never towards a person. Faces stay above the table edge, not over a spinning top. Hands off a spinning top until its edge touches the lid. A top that jumps out: let it stop on its own, then pick it up. The string is never put round a neck or a finger it can tighten on.

**Check before every session:** the tip of each spindle (round, not chipped), the edges of both tops, and the starter's two prongs. A broken bit: bin it straight away. **Stop if** a top, a spindle or the starter cracks, a spindle tip breaks, the string frays or the box lid tears: stop spinning, put the parts away, and print a new part before the next session.

**Younger children in the house (under 3):** bin any broken bit at once, such as a snapped spindle tip or a starter prong, and keep the string and the pot of parts out of their reach. Every whole part is bigger than 30 mm; the spindle is 60 mm long.

**In the story,** the children spin the tops in a box lid on the courtyard table with Signora Ines beside them, and Signor Aldo's windmill stands on his balcony: at home, spin only in the box lid on a table, and nobody climbs, stands on or leans over a balcony. In the last picture a round magnet holds a note on a door: it stays there, out of reach of small children.

**Clean-up (3 min), straight after the session:** wind the string round the starter's handle. Pull the spindles out of the tops. Keep the tops, spindles and starter for later episodes, in a pot; broken bits go in the bin.

**Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" After the flicks, ask only: "Was that a fair race?" Let the times surprise them; if they are stuck, start with the smallest hint: "Was every flick the same?" After the string races, ask: "Did the races change your guess? What made you change it?" If top A wins a race, don't correct it: ask what was different, and race again. Step in only for safety, a stiff push or a pull that will not start; then hand it back. Before you read the science page, let the child explain first. Link back: "With the straw rockets, what did we keep the same?" Next day, ask: "Where else does something keep turning after the push stops?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which top spins longer? Tick a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
☐ **A** top A</div>
<div markdown="1">![](illustrations/guess-b.svg)
☐ **B** top B</div>
<div markdown="1">![](illustrations/guess-same.svg)
☐ **C** the same</div>
</div>

**9–12:** "I think top ___ will spin longer, because ___." Guess a time for each: top A ___ s, top B ___ s.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}.upside{transform:rotate(180deg)}</style>

## Build it

<span class="reader">grown-up reads</span> **A grown-up stays with you. The tops spin only inside the box lid.** A stiff push, or hard for small hands? A grown-up pushes the spindle in while you hold the top.

![](illustrations/parts-7.svg){.strip}

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Look at top A and top B from the side: where is each thick?

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Push a spindle, round tip first, into top A from the letter side, flat side to the flat of the hole, to its groove.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Push the other spindle into top B the same way.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Check: the round tip sticks out 8 mm under each top.

</div>
</div>

**Check:** twist each spindle gently. The top must turn with it. Each top stands on its tip for a moment when you let go.

::: fix If it doesn't work
- **The top slips round the spindle?** A grown-up wraps one turn of tape round the spindle at the tape mark (the letter T).
- **A spindle will not go in?** Never force it. Ask a grown-up to print spindle S before the next session.
- **A part cracks or a tip breaks?** Stop. Put the parts away. A grown-up will print a new part before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g2i{display:grid;grid-template-columns:repeat(2,89mm);gap:1.5mm 4mm}.g3 figure.fig,.g4 figure.fig,.g2i figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg,.g2i figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Try it 1: a flick race

<span class="reader">grown-up reads</span> **A grown-up stays with you. Spin only inside the box lid.** Faces stay above the table edge, not over a spinning top. Hands off a spinning top until its edge touches the lid. A top that jumps out: let it stop on its own, then pick it up.

**Flick:** twist the spindle fast between finger and thumb, and let go. (6–8: you say "Go!" and "Stop!"; the grown-up may press the timer.) Flicking hard for small fingers? The grown-up flicks; you say "Go!" and "Stop!" and write the time.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Try it: flick top A in the middle of the lid.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Time it, from letting go until its edge touches the lid.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Write the time in the flick table.

</div>
</div>

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Do steps 5 to 7 with top B.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Do steps 5 to 8 once more.

</div>
</div>

| flick | 1st | 2nd |
|---|---|---|
| **top A (s)** | &nbsp; | &nbsp; |
| **top B (s)** | &nbsp; | &nbsp; |

Look at your four times. Did the same top get the same time twice? Was that a fair race?

::: fix If it doesn't work
- **The top falls over at once?** Push the spindle in until its groove meets the top: only the round tip sticks out.
- **The top runs to the edge of the lid?** Check the table with a round pencil: it should not roll. Spin nearer the middle of the lid.
- **The top slips round the spindle?** A grown-up wraps one turn of tape round the spindle at the tape mark (the letter T).
- **A spindle will not go in?** Never force it. Ask a grown-up to print spindle S before the next session.
- **A part cracks or a tip breaks?** Stop. Put the parts away. A grown-up will print a new part before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11pt}</style>

## Try it 2: the string starter

<span class="reader">grown-up reads</span> **A grown-up stays with you. Spin only inside the box lid.** Pull the string sideways, along the table, never up towards a face or towards a person. Faces stay above the table edge, not over a spinning top. Hands off a spinning top until its edge touches the lid. A top that jumps out: let it stop on its own, then pick it up. Never put the string round a neck or a finger it can tighten on. (6–8: the grown-up holds and lifts the starter; you pull.) (9–12: hold the starter in one hand and pull with the other.) Winding hard for small fingers? The grown-up winds.

**Fair race:** the same string, wound to the same line, one steady pull, the same place in the lid. Change only the top. **Timer:** start as the string leaves the spindle; stop when the top's edge touches the lid. (6–8: you say "Go!" and "Stop!"; the grown-up presses.) (9–12: you time it.)

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Hold the string's end against top A's spindle, just above the top.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Wind the way the arrow shows: about 18 turns, up to the winding line.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Slide the starter's prongs on, above the winding line, handle flat.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Stand the tip in the middle of the lid.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Two fingers in the fixed loop; it must not tighten.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Pull sideways along the table in one long, steady pull.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Lift the starter straight up.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Write the time on the race card.

</div>
</div>

**18.** Do steps 10 to 17 with top B: race 1 is done.

**19.** Do steps 10 to 18 again: race 2. (9–12: race 3 too.)

| string start | race 1 (s) | race 2 (s) | race 3 (s), 9–12 | middle value (s), 9–12 |
|---|---|---|---|---|
| **top A** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **top B** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

9–12: the middle value is the middle one of your three times. Put them in order and circle it.

::: fix If it doesn't work
- **The top is thrown, or the string snags?** Wind loosely, the way the arrow shows. Never knot the string.
- **Only a short spin, or a failed start?** Pull all the way out in one steady pull; do not jerk. A failed start does not count: race again.
- **String race times jump around?** Wind to the same line every time, and pull the same way.
- **The top falls over at once, or runs to the edge of the lid?** Push the spindle in to its groove. Check the table with a round pencil: it should not roll. Stand the tip in the middle of the lid.
- **A part cracks, a tip breaks or the string frays?** Stop. Put the parts away. A grown-up will print a new part before the next session.
:::

+++ page build

<style>.page.build .box.count{margin:0.8mm 0;padding:0.6mm 3mm;background:#fff;border:none}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}.upside{transform:rotate(180deg)}.page.build .wl{border-bottom:0.3mm solid #8c959f;height:6.5mm;margin:0 0 1mm}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess: top A, top B or the same? Tick it again. What happened? Which top spun longer in each string race? Tick it. Every time, or not always? Not sure yet? That is a real answer: race them again another day.

![](illustrations/find-rows.svg){.strip}

::: count Signor Aldo's pegs
<span class="reader">grown-up reads</span> Signor Aldo's windmill stops as soon as the wind drops. He has two pegs. Where should he clip them? Tick a windmill: near the middle, or at the tips?
:::

![](illustrations/pegs.svg){.strip}

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Fill it in now, straight after your races. Both tops weigh about 14 g: the same mass.

**My middle values** (s): top A ___ · top B ___.

**Claim:** Which top spins longer? ___

<div class="wl"></div>

**Evidence:** What did you see? Compare your two middle values. ___

<div class="wl"></div>

**Reasoning:** Why, when both weigh the same? ___

<div class="wl"></div>

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Flick times jump around, often by half or more between two flicks of the same top. With the string, top B (weight out at the edge) spins longer than top A every race, about two to three times as long: top A often 5 to 20 s, top B often 15 to 50 s, depending on the pull and the table. Look at which top spins longer, not at exact numbers. If top B does not spin longer: check both tops were printed solid, the string is wound to the same line and the pull is steady; then race again.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.6mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish .box.grown-up{column-count:1;margin:1.2mm 0;font-size:11pt;line-height:1.36}.why2{display:grid;grid-template-columns:58mm 66mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.why2 figure.fig svg{max-height:none}.page.finish .bubbles{margin-top:1mm}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 20 on your map. Draw top B inside it, with dots for weight round its edge. Colour Coil's trail to circle 21.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of spin
<div class="why2" markdown="1">
<div markdown="1">![](illustrations/why-weight.svg)</div>
<div markdown="1">![](illustrations/why-bars.svg)</div>
<div markdown="1">

In **top B** the weight is out at the **edge**. **Weight far from the middle** keeps a top turning **longer**.

</div>
</div>

**9–12: Claim, Evidence, Reasoning.** Does your reasoning say the same? What would you add? Weight far from the middle makes a top harder to start turning and harder to stop. With the same pull it carries more spin. The small rubbing at the tip takes longer to stop it. Nothing keeps pushing a top once you let go. Rubbing at the tip and the air slow it down until it falls. A flick is not the same every time. That is why the flick race was not fair.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> You choose one top. Lay a sheet of paper flat in the lid. Guess: longer or shorter on the paper? Race it three times.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** <span class="reader">grown-up reads</span> Choose one thing to change, and name it yourself. Change only the surface in the lid or how far you wind; never knot the string. Keep everything else the same. Do three races and compare the middle values.

</div>
</div>

::: grown-up Try this too
**For both:** set up as before: the box lid on a flat table, the two tops with their spindles, the starter, the string and a timer. **A grown-up stays with you. Spin only inside the box lid.** Pull the string sideways, along the table, never up towards a face or towards a person. Faces stay above the table edge, not over a spinning top. Hands off a spinning top until its edge touches the lid. A top that jumps out: let it stop on its own, then pick it up. Never put the string round a neck or a finger it can tighten on; use the fixed loop. 6–8: the grown-up holds the starter and lifts it. 9–12: hold the starter in one hand and pull with the other. A stiff push? A grown-up pushes the spindle in while you hold the top. **Stop if** a top, a spindle or the starter cracks, a spindle tip breaks, the string frays or the box lid tears: stop spinning, put the parts away, and print a new part before the next session.
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone your two tops. Ask them to guess which spins longer.

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(2,1fr);gap:2.5mm}.rnd{display:grid;grid-template-columns:40mm 1fr;gap:3mm;align-items:center}.rnd figure.fig{margin:0}.page.life .box.count{margin:1mm 0;padding:1mm 3mm}.page.life .tile{padding:1.5mm 2mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig svg{max-height:16mm}.page.life p{margin:0 0 1mm;line-height:1.35}.page.life .half-title{margin-top:1mm}.page.life .box.grown-up{column-count:1;margin:1.2mm 0;font-size:11pt;line-height:1.36}</style>

<div class="half-title">Spin in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-yoyo.svg)

<span class="reader">grown-up reads</span> **A yo-yo**. Its weight is out at its edge. At the bottom of its string, it keeps turning a long time.

</div>
<div class="tile" markdown="1">

![](illustrations/life-potter.svg)

<span class="reader">grown-up reads</span> **A potter's turntable**. Its heavy wheel down by the feet keeps it turning between kicks.

</div>

</div>

::: count
<div class="rnd" markdown="1">
<div markdown="1">![](illustrations/life-roundabout.svg)</div>
<div markdown="1">

<span class="reader">grown-up reads</span> **A playground roundabout**. A full roundabout is hard to start and hard to stop. Sit down and hold on while it turns.

</div>
</div>
:::

<div class="half-title">Design your own top</div>

<span class="reader">grown-up reads</span> Where would you put the weight? Draw dots in each top outline. Guess: will it spin longer or shorter than top A? Tick one. Then find the printed top most like it. Race it against the other one.

![](illustrations/activity.svg){.comic}

::: grown-up For the race
**For the race:** race them with the string starter, the same way as your string races: wind about 18 turns to the winding line, one steady pull, three races each, a timer. The box lid on a flat table. **A grown-up stays with you. Spin only inside the box lid.** Pull the string sideways, along the table, never up towards a face or towards a person. Faces stay above the table edge, not over a spinning top. Hands off a spinning top until its edge touches the lid. A top that jumps out: let it stop on its own, then pick it up. Never put the string round a neck or a finger it can tighten on; use the fixed loop. 6–8: the grown-up holds the starter and lifts it. 9–12: hold the starter in one hand and pull with the other. A stiff push? A grown-up pushes the spindle in while you hold the top. **Stop if** a top, a spindle or the starter cracks, a spindle tip breaks, the string frays or the box lid tears: stop spinning, put the parts away, and print a new part before the next session.
:::

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
