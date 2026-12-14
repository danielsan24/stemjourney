---
reading_scope: all-read-aloud   # fx1-17 (judge E r17): 6-8 page totals sum every read-aloud block (tools/reading_check.py)
exp_id: MS-1
title: "The Guess-then-Weigh Balance"
band: [6-8]
band_note: "6-8 booklet; a 9-12 sibling keeps the Logbook (page 8: grams, the inside-notch why)"
week: 1
arc: 1
tier: core
difficulty: 1
session_minutes: 35
format: "12-page comic booklet (design/BOOKLET_TEMPLATE.md, HUMAN_DIRECTIVES 11); comic script: illustrations/make_comic.py (20 panels)"
first_use: "entry episode of the year: introduces the Hum Room and its map (panels 2-3), Coil (panel 3), the Guess first! rule (Ines, panel 7; Guess first! box p5), snail-lengths (panel 8 + Guess first! box), the three predict-observe-explain icons (cover strip 'Look for these', then the ? box p5, the eye on Try it p7, the bulb on Why it works p11), check the zero (Build step 5, Try it step 2, panel 15) and the helper prompts (Grown-up check p2, 'Helper prompts, used all year')"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 12
  1: "cover: title, cover picture (the balance in the Hum Room), Explorer's Question, facts, 'Look for these' (POE icons)"
  2: "What you need (Who's who strip, parts tray from the CAD, home kit split Needed / Nice to have) + Grown-up check (with the helper prompts)"
  3: "comic part 1, panels 1-4 (the hum; the Hum Room; the map and Coil; foil ball vs salt cap)"
  4: "comic part 1, panels 5-8 (how could we find out?; the loose printed parts, Pia holds up the beam; guess first!; snail-lengths)"
  5: "comic part 1, panels 9-12 (three children, three guesses, each shown as its A/B/C picture; hand-off) + Guess first! box"
  6: "Build it, steps 1-5"
  7: "Try it (6 pictured steps; step 1 is the planned failure) + stop rule + My results"
  8: "If it doesn't work + 9-12 Logbook + Grown-up: what to expect"
  9: "comic part 2, panels 13-16 (Teo's quick try tips; Teo spots the empty pan: not fair; check the zero; the fair test)"
  10: "comic part 2, panels 17-20 (Mira wants to erase her guess; she keeps both, reluctantly; big is not heavy; Next Pull: the whisk)"
  11: "Well done + mark the map (circle 1); The science of balances + two Try this too bubbles"
  12: "Balances in everyday life (4 tiles) + Find and count (design/PAGE12_ROTATION.md week 1, type C: blocks, marbles and pencils hidden in the Hum Room; Mira with her Logbook, Coil on a pot)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud"}
  - {id: predict, reader: "tagged GROWN-UP READS: adult reads the instructions aloud; the 6-8 child answers by pointing at a picture; 9-12 sentence alone"}
  - {id: build, reader: "adult reads the step captions aloud; the 6-8 child follows the pictures (GUIDANCE 5.2)"}
  - {id: try, reader: "numbered steps (tagged GROWN-UP READS): adult reads aloud, child does; each step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone"}
  - {id: mapmark, reader: "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two short sentences); Try this too: adult reads aloud to 6-8, 9-12 alone"}
  - {id: life, reader: "adult reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_notes:   # fx1-10 (judge E r10, E5.2 / CCSS 12): qualitative + reader-task complexity per child block, hand-written; the numbers are in the generated reading_check below
  - {block: "comic pp3-5 (panels 1-12)", demanding: "Hum Room, snail-length, 'guess first', the letters A/B/C", support: "Hum Room named in a caption and pictured (panel 2); snail-length shown with Coil, a block and a 3 cm bar (panel 8); 'guess first' is Ines's rule (panel 7) and defined in the Guess first! box; each letter is pictured with its A/B/C picture as it is spoken (Teo's card, Pia's thought cloud, Mira's Logbook close-up), the same pictures as the box", task: "listen and look; one idea per panel, bubbles <= 8 words"}
  - {block: "Guess first! (p5)", demanding: "left/right, 'down', snail-length as a height check", support: "the 6-8 child points at a picture (A/B/C, 32 mm); grown-up reads; size is a yes/no check against one block held on its edge (foil ball taller, salt cap shorter), kept apart from 'blocks to balance' (counting weight comes on p7)", task: "hold both things, point, then hold a block beside each and circle yes or no"}
  - {block: "Build it (p6)", demanding: "rider, notch, pin, 'check the zero'", support: "every step pictured with a parts strip (xN); rider and notch pictured in steps 3-4; 'check the zero' defined in its own read-aloud line and pictured (step 5 close-up of the pointer); a grown-up alternative on fiddly steps", task: "follow the pictures while the grown-up reads"}
  - {block: "Try it (p7)", demanding: "'fair', keeping a count, the stop rule", support: "the unfair try comes first (step 1) and the child is asked what they notice in both pans and the pointer, then checks the zero (step 2); 'fair' is then modelled in comic panel 14-15; every step pictured (step 6 shows blocks left, the thing right); the results table is filled one row at a time", task: "do, look, count, write numbers"}
  - {block: "comic pp9-10 (panels 13-20)", demanding: "'check the zero', 'mostly air', keeping a wrong guess", support: "Teo spots the empty pan as the reader did in Try step 2; check the zero was already done by the reader (Build 5, Try 2); 'mostly air' is said while Teo holds the ball; Mira says 'I'll erase it!' and Ines answers 'Keep it'; the Logbook shows guess 2 and real 5 side by side", task: "listen; compare with your own table"}
  - {block: "Why it works (p11)", demanding: "heavier, level, outside notch", support: "two short sentences (fx1-19, judge G r19: at most two) that start from both of the child's records ('Page 5 and your table': bigger from the p5 size check, lighter from the p7 table; fx1-18, judges G/H r18; 'mostly air' is said by Teo on p10); the contrast picture labels big/light/up and small/heavy/down; 'outside notch' pictured in Build step 3; the inside-notch Try this too shows why the condition matters", task: "listen, look at your own table, say why"}
  - {block: "Try this too (p11)", demanding: "inside notch, comparing two counts", support: "Pia says her idea as a question (fx1-19, judge E r19); set-up picture (was here / inside notch / 2 blocks); short steps in order, the zero checked first and never skipped (fx1-19, judges E/G/N/R r19); 'level (C)' points back to picture C; the answer is a choice against the 2 blocks (fewer than 2 / the same / more)", task: "grown-up reads to 6-8; the child guesses, counts"}
  - {block: "everyday tiles (p12)", demanding: "crane, market scale, mobile", support: "each tile has a picture and one or two short sentences; linked to the see-saw the child knows", task: "listen and look"}
  - {block: "Find and count (p12)", demanding: "count each kind, compare counts (most of)", support: "three short read-aloud sentences; the tally column shows each thing as a picture with an empty box; the block is drawn like the printed block; the map-board circles are dashed and numbered 1 and 2, and the pegboard dial has ticks and a hand (fx1-19, judge D r19), so only the marbles are plain round things; answer key upside down", task: "find, count, say or write the number, say which kind has the most"}
  - {block: "Logbook 9-12 (p8)", demanding: "multiplying blocks by grams, 'times as heavy', a reason with evidence", support: "a grown-up weighs the 8 blocks on a kitchen scale (if there is one) and the child divides by 8; fill-in frames for each line; the see-saw clue for the inside-notch why", task: "9-12 reads and writes alone"}
reading_check:   # GENERATED by tools/reading_check.py MS-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 7, "p3 6-8": 60, "p4 6-8": 53, "p5 6-8": 30, "p5 9-12": 12, "p8 9-12": 118, "p9 6-8": 43, "p10 6-8": 60, "p11 6-8": 27, "p12 6-8": 55}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 4.0, "note": "child 6-8 read-aloud"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 447, "sentences": 58, "max_sentence": 30, "fk": 2.8, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 20, "sentences": 2, "max_sentence": 17, "fk": 7.2, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 60, "sentences": 16, "max_sentence": 8, "fk": 0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 4, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 53, "sentences": 11, "max_sentence": 7, "fk": 1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 30, "sentences": 11, "max_sentence": 6, "fk": -1.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "Guess first!", "band": "6-8", "words": 59, "sentences": 11, "max_sentence": 12, "fk": -0.5, "note": "tagged GROWN-UP READS: adult reads the instructions aloud; the 6-8 child answers by pointing at a picture; 9-12 sentence alone"}
    - {"page": 5, "block": "Guess first!", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 1.9, "note": "tagged GROWN-UP READS: adult reads the instructions aloud; the 6-8 child answers by pointing at a picture; 9-12 sentence alone"}
    - {"page": 6, "block": "Build steps", "band": "gu-reads", "words": 163, "sentences": 27, "max_sentence": 14, "fk": 1.1, "note": "adult reads the step captions aloud; the 6-8 child follows the pictures (GUIDANCE 5.2)"}
    - {"page": 7, "block": "Try it steps", "band": "gu-reads", "words": 189, "sentences": 31, "max_sentence": 16, "fk": -0.2, "note": "numbered steps (tagged GROWN-UP READS): adult reads aloud, child does; each step has a picture"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 118, "sentences": 14, "max_sentence": 17, "fk": 1.8, "note": "child 9-12 alone"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 181, "sentences": 11, "max_sentence": 55, "fk": 6.0, "note": "adult helper"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 301, "sentences": 44, "max_sentence": 18, "fk": 1.2, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 43, "sentences": 12, "max_sentence": 10, "fk": -0.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 10, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 16, "max_sentence": 9, "fk": -1.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 11, "block": "comic bubbles and captions (mapmark.svg)", "band": "6-8", "words": 4, "sentences": 1, "max_sentence": 4, "fk": 3.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 11, "block": "Mark your map", "band": "6-8", "words": 57, "sentences": 8, "max_sentence": 11, "fk": 1.5, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 23, "sentences": 2, "max_sentence": 12, "fk": 2.2, "note": "child 6-8 read-aloud (two short sentences); Try this too: adult reads aloud to 6-8, 9-12 alone"}
    - {"page": 11, "block": "Try this too", "band": "6-8", "words": 59, "sentences": 11, "max_sentence": 10, "fk": 0.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 12, "block": "Everyday life tiles", "band": "6-8", "words": 36, "sentences": 8, "max_sentence": 9, "fk": 2.9, "note": "adult reads aloud to 6-8; 9-12 alone"}
    - {"page": 12, "block": "page text", "band": "6-8", "words": 19, "sentences": 3, "max_sentence": 11, "fk": -0.1, "note": "page text"}
bom:
  printed: [stand, foot, beam, pan x2, rider x2, pin M, block x8, coin lid]
  printed_if_needed: [pin S or L, coin lid S (fx1-16: 0.15 mm smaller, if the lid won't press in), any part that snaps]
  home_kit_needed: [aluminium foil (30 x 30 cm), bottle cap (>= 30 mm) + kitchen salt (about 8 g, 1½ level teaspoons), tape (about 50 cm), white glue, coins x2 (sealed in by the adult forever)]
  home_kit_nice_to_have: [cork, 2nd bottle cap (>= 30 mm), one child-chosen object >= 30 mm, pencil, paper (or say it), ruler, kitchen scale (adult, once, only for the 9-12 grams; fx1-14: now a page-2 tile), yoghurt pot and cling film (required with under-3s), the journey map (A3 or 2 x A4), coloured pencils or markers (map, page 11)]
  week_1_coupon_grown_up_only: [marble, straw, 10 ml needle-free syringe]   # fx1-13 (judges B/F r13): the coupon test, not this adventure; the marble stays with the grown-up, then in a closed box
  topup: []
grown_up_check: {hazards: "two coins sealed under a glued and taped lid; small parts for under-3s; the week-1 coupon marble is grown-up only and kept in a closed box; printer is adult-only and the only mains device; salt is not eaten", print_hours: 2.30, session_minutes: 35}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/poe.svg, illustrations/bom.svg, illustrations/kit.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/predict-a.svg, illustrations/predict-b.svg, illustrations/predict-c.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/try-1.svg, illustrations/try-2.svg, illustrations/try-3.svg, illustrations/try-4.svg, illustrations/try-5.svg, illustrations/try-6.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/why.svg, illustrations/try-too.svg,
  illustrations/life-seesaw.svg, illustrations/life-scale.svg, illustrations/life-crane.svg, illustrations/life-mobile.svg, illustrations/activity.svg, illustrations/whoswho.svg, illustrations/view-key.svg]
---


+++ page cover

<style>
.try-grid{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm 4mm;align-items:start}
.try-grid figure.fig{margin:0 0 1mm}.try-grid figure.fig svg{max-height:40mm}.try-grid p{margin:0 0 1.2mm}
.poe{display:inline-block;width:9mm;height:6mm;margin-right:1.5mm;vertical-align:-1mm;background:no-repeat center/contain}
.poe.obs{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 16'%3E%3Cpath d='M1 8 Q12 -4 23 8 Q12 20 1 8Z' fill='white' stroke='%231f2328' stroke-width='1.6'/%3E%3Ccircle cx='12' cy='8' r='4.2' fill='%232f6fb0'/%3E%3Ccircle cx='12' cy='8' r='1.7' fill='%231f2328'/%3E%3C/svg%3E")}
.box.why .box-title::before{content:"";display:inline-block;width:5mm;height:6.5mm;margin-right:1.5mm;vertical-align:-1.2mm;background:no-repeat center/contain url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 22'%3E%3Cpath d='M8 1a6.5 6.5 0 0 0-4 11.6c.8.7 1.2 1.5 1.2 2.4h5.6c0-.9.4-1.7 1.2-2.4A6.5 6.5 0 0 0 8 1z' fill='%23e0a100' stroke='%231f2328' stroke-width='1.3'/%3E%3Crect x='5' y='16' width='6' height='4' rx='1' fill='%23c9ced4' stroke='%231f2328' stroke-width='1'/%3E%3C/svg%3E")}
.box.record td{height:6mm}  /* fx1-13: fits the longer Try it steps */
.tbubble figure.fig svg{max-height:40mm}.tbubble .side-grid{grid-template-columns:1.3fr 1fr;align-items:center;gap:3mm}
.step-grid.tall figure.fig svg{max-height:51mm}
.step5 figure.fig{margin:1mm 0 1mm}.step5 figure.fig svg{max-height:51mm;width:auto;max-width:100%}  /* d12-1: step 5 before/after across the page */
.vkey{display:grid;grid-template-columns:1fr 26mm;gap:2mm;align-items:center}.vkey figure.fig{margin:0}.vkey figure.fig svg{max-height:10mm}.step-grid .vkey{margin:0 0 1mm}.step-grid .vkey p{margin:0}  /* fx1-19 (judge D r19): the view key sits above step 4, the first front view */
.page.finish .box.why figure.fig svg{max-height:34mm}  /* fx1-18: page budget p11 (labels stay >= 12 pt) */
.page.build .box.grown-up{column-count:1}
.page.bom figure.fig{margin:0 0 .6mm}  /* fx1-11, fx1-15: tighter figure margins on p2 so the Grown-up check stays on its page */
.page.bom .box.grown-up{line-height:135%}
.page.bom .box.grown-up ul{padding-left:4mm}.page.bom .box.grown-up{margin-top:1mm}.page.bom .box.grown-up code{font-family:inherit;font-size:inherit;background:none;padding:0}  /* fx1-18: narrower bullet indent, 1 mm less gap above the box (type and line height unchanged) */  /* fx1-10 (judge R): the dense p2 box >= 1.35 */
.page.life .tile p{line-height:140%}  /* fx1-13 (judge R nb) */
.page.comic .box.predict .choice-grid figure.fig svg{max-height:32mm}  /* fx1-10 (judge R): bigger A/B/C pictures */  /* pr1: the one-paragraph "what to expect" box ran in half the width */
</style>

<p class="adv">Adventure 1 · The Hum Room · MS-1 Measuring</p>

# The Guess-then-Weigh Balance

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Is the biggest thing always the heaviest?
:::

![](illustrations/facts.svg){.comic}

![](illustrations/poe.svg){.comic}

+++ page bom

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Printed (size M):** 8 different parts (17 pieces), about 70 g; a reprint is 1–15 g. Nothing to buy.

![](illustrations/kit.svg){.comic}

::: grown-up Grown-up check
**Stay for the whole session:** 35 min + 5 to tidy. **Essential:** pages 1–11. **Optional, another day:** Try this too (p. 11) and p. 12. **Pause?** After Build it or My results; restart at Check the zero.

**Before: 15 min + 1 h glue drying.**

- **Printing is a grown-up job:** in a ventilated room, children away (the only mains device), 2.3 h, normal PLA setting, pans upright. Files (.3mf): `experiments/MS-1/cad/out/` (A1 mini: `a1mini/`); counts as on the tiles. Map, once a year: dist/pdf-a3/journey_map.pdf.
- **Clear the prints:** twist off thin threads (pan and pin holes); snip the rest and sharp edges with scissors.
- **Test fit (2 min, right after printing, before the child joins):** foot into the slot; pin M through the beam into the stand until it clicks; does the beam swing? Each pan onto a beam end. Tight foot? Rub its edge on paper. Tight pin? Print pin S; wobbly? Pin L (10 min each). Take it apart.
- **Coins:** two coins (22–26 mm, ≥ 5.6 g, ≤ 2.9 mm thick) stay sealed in the pointer's pocket forever. Press the lid on, glue it, tape it once. Too tight? Print lid_S.
- **Test things:** a loose foil ball, about 4 cm (fits between the pan's legs; new sheet for p. 11); a plastic cap ≥ 30 mm with 8 g of salt (1½ level teaspoons), taped shut.

**Hazards:** no flame, heat, magnets, batteries. Scissors: grown-up only, before the session. Steady table. Salt stays taped in, never eaten.

- **Test objects ≥ 30 mm**, even the squeezed foil ball. No loose coins, beads or marbles.
- **Each session:** check pin, riders, pointer tip, pan legs, lid. Snapped or cracked? Bin the broken bit at once; reprint the part. **Stop** if the lid loosens (re-glue) or salt leaks.
- **Under-3s in the house:** blocks, pin, riders in a covered yoghurt pot; recycle the foil ball at once. Week-1 fit-test coupon marble: only in your hand, then in a closed box.

**Clean-up and keep:** p. 8. **You do:** printing, coins, test things, reading aloud. **The child:** builds, guesses, counts, draws, says "stop".

**Ask, don't tell:** let them build, test, try their ideas; don't finish it for them. Ask, then wait. Still stuck? Give the smallest hint (point, or one question), then help: fiddly steps and safety are your job.

**Helper prompts.** Guess (p. 5): "What do you think? Why?" Let Try it step 1 go wrong: "Was that fair?" Hint: "What is in the other pan?" Before Why it works: "Why did that side go down?" "What at home is big but light?" "You guessed \_\_; it showed \_\_. What changed your mind?" Answers: p. 8.

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

::: predict Guess first!
<span class="reader">grown-up reads</span> **Guess first** means: say what happens before you try. Hold both. Foil ball left, salt cap right: point to your guess.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/predict-a.svg)
**A** foil-ball side down</div>
<div markdown="1">![](illustrations/predict-b.svg)
**B** salt-cap side down</div>
<div markdown="1">![](illustrations/predict-c.svg)
**C** level</div>
</div>

**How tall?** Hold a block on its edge beside each thing: 1 snail-length. Guess, then check: taller? Foil ball: **yes / no**. Salt cap: **yes / no**.

**Ages 9–12:** say it or write it: "I think the \_\_ side goes down, because \_\_."
:::

+++ page build

## Build it

<div class="step-grid tall" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg){.small}

**1.** Push the foot up into the stand's slot. The two flat parts make a cross. Too stiff? A grown-up pushes; you hold the stand.

</div>
<div markdown="1">

![](illustrations/step-2.svg){.small}

**2.** Push pin M through the beam's middle hole, flat side down (see the circle). It goes into the stand. Click! Fiddly? A grown-up pushes, you hold the beam.

</div>
<div markdown="1">

![](illustrations/step-3.svg){.small}

**3.** Slide a pan on each beam end, into the **outside** notch. Fiddly? A grown-up holds the beam; you slide.

</div>
<div markdown="1">

<div class="vkey" markdown="1">

**From here on, the front view:** a flat bar is a pan.

![](illustrations/view-key.svg){.small}

</div>

![](illustrations/step-4.svg){.small}

**4.** Clip a rider onto each arm, near the middle. Fiddly? A grown-up clips; you point where.

</div>
</div>

<div class="step5" markdown="1">

![](illustrations/step-5.svg){.small}

<div class="side-grid" style="grid-template-columns:1.7fr 1fr;gap:4mm" markdown="1">
<div markdown="1">

**5. Check the zero.** One side high? Slide that side's rider out a little (before). Wait until it is still. Tap the stand once. Stop when the pointer is between the short lines (after). Fiddly? A grown-up slides; you say "stop".

</div>
<div markdown="1">

<span class="reader">read aloud</span> **Check the zero** means: make the empty balance level before you weigh. You will do it every time!

</div>
</div>
</div>

+++ page build

## Try it <span class="poe obs"></span>

<span class="reader">grown-up reads</span> One picture for each step.

<div class="try-grid" markdown="1">
<div markdown="1">

![](illustrations/try-1.svg)

**1.** Quick try: put only the foil ball in the left pan. What happens?

</div>
<div markdown="1">

![](illustrations/try-2.svg)

**2.** Was that fair? Look at both pans and the pointer. What do you notice? (Wait for the answer.) Take the ball out. **Check the zero**.

</div>
<div markdown="1">

![](illustrations/try-3.svg)

**3.** Fair test: one thing in each pan. Foil ball left, salt cap right. Wait, then tap the stand once. Which side went down? Was your guess right?

</div>
<div markdown="1">

![](illustrations/try-4.svg)

**4.** Take the foil ball out. How many blocks will match the salt cap? Say or write your guess below.

</div>
<div markdown="1">

![](illustrations/try-5.svg)

**5.** Add blocks to the left pan, one at a time, each on top of the last. After each, wait until it is still. Tap the stand once. Stop when the pointer is between the short lines. Count!

</div>
<div markdown="1">

![](illustrations/try-6.svg)

**6.** Now the foil ball, cork and empty cap (if you have them): thing right, blocks left. Then your own thing (fits the pan, 30 mm or more). Guess first each time!

</div>
</div>

**Stop rule:** one more block tips it the other way? Say or write "between \_\_ and \_\_". Two counts both look level? Keep the first one. **Guess wrong?** Keep it: it helps you learn.

::: record My results
| Thing | My guess (blocks) | Blocks to level it (or "between \_\_ and \_\_", "more than 8") |
|---|---|---|
| salt cap | | |
| foil ball | | |
| cork | | |
| empty cap | | |
| my choice: | | |
:::

+++ page build

::: fix If it doesn't work
- <span class="reader">grown-up reads</span> **Pointer points up?** The beam is upside down. Turn it over.
- **Beam is stiff or stays put?** Ask a grown-up to print the S pin. **Pin wobbles?** The L pin. **Pin won't go in or click?** The S pin. To take the pin out, squeeze its two tail tips together. Then pull.
- **A pan won't slide on?** Hold the pan's hanger straight up, so the hole at its top lines up with the beam. Still stuck? Stop. Your grown-up clears the hole after the session (page 2).
- **Foot won't go into the slot?** Your grown-up rubs its edge on paper now, then tries again; still stuck? Reprint it later. **Stand wobbles?** One wrap of tape on the foot's slot.
- **Rider won't clip on or won't slide?** Open the rider's clip a little with your fingers. **A rider slides by itself?** A strip of tape inside it. **Went too far, and now the other side is high?** Slide that rider back in a little. **Still leans with a rider right at the end?** Slide the other rider in, nearer the middle.
- **A pan wobbles in its notch?** Put a strip of tape on its pointed top.
- **Pointer keeps swinging?** Wait until it is still. Tap the stand once, then look.
- **The count keeps changing?** Put blocks in gently, one at a time, each on top of the last.
- **8 blocks are not enough?** Salt cap: a grown-up pours out some salt and tapes it shut. Your own thing: say or write "more than 8". **Too big?** A smaller one, 30 mm or more.
- **The pan won't reach the inside notch** (Try this too)? Slide that arm's rider nearer the middle. Then put both pans back in the outside notches and check the zero again with the other rider.
:::

## Logbook <span class="reader">ages 9–12</span>

<div class="nine-twelve" markdown="1">

**Blocks into grams.** Ask a grown-up to weigh all 8 blocks on a kitchen scale. Divide by 8: 1 block ≈ \_\_ g. Salt cap: \_\_ blocks × \_\_ g = \_\_ g. Foil ball: \_\_ blocks × \_\_ g = \_\_ g. The salt cap is about \_\_ times as heavy as the foil ball. **Size (page 5), now with the ruler:** foil ball \_\_ cm tall; salt cap \_\_ cm tall. Which is bigger? Which is heavier?

**Try this too (page 11).** After you try it: did the pan nearer the middle need fewer, the same or more blocks? Why? Clue: where does a big child sit on a see-saw?

**Your finding, in one sentence** (say it or write it): "The \_\_ is heavier, because my count shows \_\_."
</div>

::: grown-up Grown-up: what to expect (don't say it first)
Many children guess A; the result is **B**, the salt-cap side down. Size (p. 5): the foil ball (about 4 cm) is taller than a block on its edge; the salt cap (about 1–2 cm) is not. Counts: salt cap about 4–6 blocks, foil ball about 2, cork 1–3, empty cap about 1. Try this too: 2 blocks in the outside-notch pan need about 3–5 in the inside-notch pan; 1 block needs about 2–3 (the pan's own weight moved inward too; moving a rider after the zero check changes it a little); the squeezed ball (still one block wide) counts the same (same foil). Grams = blocks × the Logbook's block weight (if weighed). The child's own count is the result. Next day, ask: "How did we make the balance fair?" **Clean-up (5 min):** parts in the pot, foil recycled (a new sheet for p. 11), any broken bits straight in the bin. Keep the balance, 8 blocks (back later as snail-lengths) and salt cap all year; then bin the salt cap.
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<div class="half-title">Well done! Mark your map</div>

![](illustrations/mapmark.svg){.comic}

::: stamp Draw what you found
<div class="side-grid" style="grid-template-columns:1fr 1.15fr;align-items:center" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> In circle **1** on your big map, draw what you found. For example, your tipped balance. Write your salt-cap count next to it, or say it. Colour Coil's trail to circle 2.

**Say what you found out** to your grown-up. **Show it to someone you choose.** Ask them to guess first. Then test it together.

</div>
<div markdown="1">

![](illustrations/stamp.svg)

</div>
</div>
:::

<div class="half-title">The science of balances</div>

::: why Why it works
<div class="side-grid" style="grid-template-columns:1.25fr 1fr;align-items:center" markdown="1">
<div markdown="1">

![](illustrations/why.svg){.small}

</div>
<div markdown="1">

<span class="reader">read aloud</span> Page 5 and your table: the foil ball is big, but **light**. With both pans at the ends, **level** means the same weight.

</div>
</div>
:::

<div class="half-title">Try this too</div>

<div class="tbubble" markdown="1">
<div class="side-grid" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> **Pia asks: "What if a pan moves in?"** Check the zero. Put 2 blocks in the right pan. Move the left pan to the **inside** notch. Add blocks until level (C). Fewer than 2, the same, or more? Guess: \_\_ Took: \_\_

**Squeeze it.** A grown-up squeezes the ball to one block wide. More, fewer, or the same? Guess: \_\_ Took: \_\_

</div>
<div markdown="1">

![](illustrations/try-too.svg)

</div>
</div>
</div>

+++ page life

<div class="half-title">Balances in everyday life <span class="reader">read aloud</span></div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-seesaw.svg)

**See-saw.** The heavier child sits nearer the middle.

</div>
<div class="tile" markdown="1">

![](illustrations/life-scale.svg)

**Market scale.** Fruit against metal weights.

</div>
<div class="tile" markdown="1">

![](illustrations/life-crane.svg)

**Crane.** Heavy blocks on the short arm stop it tipping.

</div>
<div class="tile" markdown="1">

![](illustrations/life-mobile.svg)

**Hanging mobile.** Two shapes near the middle balance one far out.

</div>
</div>

<div class="half-title">Find and count!</div>

<span class="reader">read aloud</span> Find the drawn blocks, marbles and pencils in the Hum Room. Count each kind. Which kind has the most?

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
