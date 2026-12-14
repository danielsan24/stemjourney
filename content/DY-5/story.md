---
exp_id: DY-5
title: "The Courtyard Glider"
band: [6-8, 9-12]
adventure: 24      # the station ordinal (cover 'Adventure 24', map circle 24)
tier: core
difficulty: 3
session_minutes: {6-8: 40, 9-12: 60}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py DY-5); words from content/DY-5/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:
  1: "cover: adventure line, title, cover picture (Pia holds the glider behind the tape line), Explorer's Question, facts"
  2: "What you need: who's who, parts tray and card gauge from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the prints, test fit)"
  3: "Grown-up check, continued (skewer, weigh and trim, lane, who does what, launching, band, check and Stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4"
  5: "comic part 1, panels 5-8"
  6: "comic part 1, panels 9-12 + Guess first!"
  7: "Build it, steps 1-8"
  8: "Try it 1: Pia's glider, steps 9-14 + picture cards"
  9: "Try it 2: three caps, steps 15-19, flight table, If it doesn't work"
  10: "What did you find? + 9-12 Logbook + What to expect (upside down)"
  11: "comic part 2, panels 13-16"
  12: "comic part 2, panels 17-20"
  13: "Well done + mark the map; The science of the glider; Show someone"
  14: "Balance and gliding in everyday life + design your own glider + Try this too"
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
reading_qualitative:   # per child block: new words and where each is first shown (s3-r7-DY-5)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "nose cap, glider (the cover: Pia holds the glider)", prior: "paper aeroplanes", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "glide contest (panel 2, the note), filament (panel 3, the printer), cap 1 / cap 2 / cap 3 (panel 6, the dots), dive / glide / swoop (panel 7, the cards), belly (panel 5, the note)", prior: "the long beam that tipped (panel 8, Mira's Logbook drawing)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "dive, glide, swoop (the three cards)", prior: "Teo's cards in panel 7", task: "tick one card for each cap; say why"}
  - {block: "Steps and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "joiner, clamp, tail holder, fin, tail slot (parts tray p2, step pictures), small arrow on the wing (step 11 picture), step (step 14 picture: footprints heel to toe), launch line (step 12 picture)", prior: "the picture cards", task: "build, balance, launch, count, record"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", prior: "the guess cards (same drawings), the flight table", task: "tick the guess again"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line)", prior: "the flight table", task: "draw three paths; write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "evidence (panel 17, the Logbook crosses), best wrong guess (panel 19)", prior: "the child's own flights", task: "follow the pictures; compare with own table"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 24 (the map picture and the worked example), balances (the contrast picture: three gliders on fingertips)", prior: "the child's own flight table", task: "draw in circle 24; listen; show someone"}
  - {block: "Everyday life, design, Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "gull, kite, wheelbarrow (each with its tile picture)", prior: "cap 2's glide", task: "listen and talk; draw a glider; another day: change one thing"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-dive.svg, illustrations/card-glide.svg, illustrations/card-swoop.svg, illustrations/cap-1.svg, illustrations/cap-2.svg, illustrations/cap-3.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg,
  illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg,
  illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg,
  illustrations/cards.svg, illustrations/step-15.svg, illustrations/step-16.svg, illustrations/step-17.svg, illustrations/step-18.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/why-contrast.svg, illustrations/life-gull.svg, illustrations/life-plane.svg, illustrations/life-kite.svg,
  illustrations/life-barrow.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py DY-5 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 13, "p4 6-8": 54, "p5 6-8": 30, "p6 6-8": 45, "p6 9-12": 15, "p10 6-8": 57, "p10 9-12": 103, "p11 6-8": 42, "p12 6-8": 57, "p13 6-8": 22, "p13 9-12": 113, "p14 6-8": 34, "p14 9-12": 41}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 378, "sentences": 29, "max_sentence": 37, "fk": 5.2, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 170, "sentences": 4, "max_sentence": 97, "fk": 16.5, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 737, "sentences": 51, "max_sentence": 37, "fk": 5.2, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 54, "sentences": 11, "max_sentence": 11, "fk": 1.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 30, "sentences": 5, "max_sentence": 11, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 45, "sentences": 9, "max_sentence": 8, "fk": -0.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 20, "sentences": 6, "max_sentence": 7, "fk": -0.1, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 15, "sentences": 2, "max_sentence": 9, "fk": 1.5, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 256, "sentences": 30, "max_sentence": 22, "fk": 2.0, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 187, "sentences": 19, "max_sentence": 21, "fk": 3.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 265, "sentences": 31, "max_sentence": 25, "fk": 2.3, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 171, "sentences": 19, "max_sentence": 17, "fk": 2.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 57, "sentences": 13, "max_sentence": 10, "fk": -0.2, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 103, "sentences": 13, "max_sentence": 16, "fk": 2.6, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 98, "sentences": 7, "max_sentence": 26, "fk": 5.9, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 42, "sentences": 12, "max_sentence": 8, "fk": 0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 57, "sentences": 14, "max_sentence": 12, "fk": 0.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 34, "sentences": 5, "max_sentence": 12, "fk": 1.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 22, "sentences": 3, "max_sentence": 8, "fk": 2.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "count", "band": "6-8", "words": 16, "sentences": 2, "max_sentence": 10, "fk": 0.1, "note": ""}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 1.0, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 96, "sentences": 9, "max_sentence": 18, "fk": 4.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "count", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": 5.2, "note": ""}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 62, "sentences": 7, "max_sentence": 11, "fk": 3.7, "note": "adult helper"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 26, "sentences": 6, "max_sentence": 12, "fk": 0.2, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 45, "sentences": 8, "max_sentence": 10, "fk": 1.6, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 34, "sentences": 6, "max_sentence": 7, "fk": 0.2, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 41, "sentences": 5, "max_sentence": 16, "fk": 2.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 227, "sentences": 18, "max_sentence": 34, "fk": 4.0, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 24 · The Courtyard · DY-5 Motion</p>

# The Courtyard Glider

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Which nose cap makes our glider fly long and smooth?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** 1 wooden skewer, 3 to 4 mm thick, at least 25 cm long (a grown-up cuts it) · filament: about 71 g PLA, or 64 g LW-PLA if you own it (model estimates) · 2 small rubber bands, 4 to 6 cm long laid flat (1 + 1 spare) · tape · 3 sheets of paper, each folded in four (landing markers) · a pencil (your slot dot) · scissors (a grown-up cuts out the card gauge and the picture cards) · a clear lane: 12 m on grass on a calm day, or at least 8 m indoors (page 3).

**Nice to have:** a pencil for the child (write, or say it) · journey map, A3 or 2 × A4 (mark circle 24) · coloured pencils or markers (map and page 14) · yoghurt pot (keep the caps) · a kitchen scale that reads 1 g (the weigh check; no scale: page 3).

**Sizes:** the joiner comes in S, M and L. Print M first; the test fit below tells you if you need S or L.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13. Another day: page 14 and Try this too (never essential). Pause? After step 8 (the built glider on a high shelf, the caps in the pot). **Times:** print a day ahead (model estimate); skewer 5 min; test fit 3 min; weigh and trim 10 min; session 40 min (6–8) or 60 min (9–12); clean-up 3 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Lightweight foaming filament (LW-PLA) prints hotter and is handled by the adult only. Files: `dist/print/DY-5/`, 2 plates (`bed_220mm/`; A1 mini: `bed_180mm/`). The plates mix LW-PLA and PLA parts: print each filament as its own job from `single_parts/`. The PLA set is the default: nothing to buy. Own LW-PLA? Its set is better: cap 2 glides more often. Print its flow-test strip first; in the slicer, change "flow" until its wall is about 0.45 mm (4 sheets of paper). Cannot tell? Print the PLA set; its cap 2 may dive in some homes (model estimates).

**You clear the prints, not the child:** peel off loose strings with your fingers only, never a blade. Bin LW-PLA crumbs straight away.

**Skewer (5 min): you cut, never the child.** Cut the skewer to 24 cm on the card gauge, then snip off both points so the ends are blunt: for each cut, roll the skewer under the scissors blade to score a ring, then snap it. **Bin the points and offcuts straight away.** On the card gauge, from "nose end", pencil a line at your set's clamp mark: the clamp stops there.

**Test fit (3 min), right after printing,** so a reprint is done before session day. Push each wing panel onto the joiner, the tongue's cut corner back and on top (one way only): it slides in to the shoulder and stays. Too tight: print the next smaller tongue size; loose, the next larger (`fit_variants.3mf`). Push each cap onto the skewer. Tape the skewer where each cap, the clamp and the tail holder sit, until each pushes on firmly: about 1 turn (4 mm skewer), 5 (3.5 mm), 10 (3 mm). **A new part is printed before the next session, never during it.**

:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued

**Weigh and trim (10 min), the day before, without your child,** so the flights stay a surprise. Build the glider with cap 2 (steps 1–8). On the scale it must weigh 38 g or less (LW-PLA set) or 47 g or less (PLA set) (model estimates). Heavier: take off any extra tape. Still heavier: PLA set, reprint any part that came out solid; LW-PLA set, a wing panel over 7 g, lower the flow and reprint both (model estimates). No scale? No extra tape; the launches below decide. Launch on the empty lane, the nose cap on, nobody in front. Then 3 gentle, level launches with the tail in each slot in turn: middle, lower, upper. Keep the slot where it flew farthest and smoothest; mark it with a pencil dot. Light enough, yet less than 3 steps in every slot? This week, fly the Card-Plate Glider instead: the journey's gentler, optional card glider. The tail stays in that slot for the whole session. Then take off the cap, tail and wings for your child's build (6–8: leave it built with the tail and fin out; on page 7 your child checks each step and does steps 7 and 8).

**Session day: the lane (2 min).** At least 12 m long and empty: no road, window or pet at the far end. Grass on a calm day, or a long hall. No 12 m? Indoors, at least 8 m (a corridor, two rooms with the doors open): cap 2 glides about 3 to 7 m (model estimate). Lay a strip of tape as the launch line (in a hall), or a string held down with two stones (on grass).

**While you test: stay with your child for the whole session.** A grown-up stays with the child at every launch. **You do:** print, cut the skewer, weigh and trim, clear the lane, and launch (6–8: every launch). **The child does:** 6–8: chooses each cap, pushes it on, holds up a picture card, and puts the paper marker down after "Clear!". 9–12: builds, balances, guesses, launches, counts steps and records.

**Launching.** **Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!".** A gentle, level push from the shoulder, never a throw. One glider in the air at a time. A child who cannot launch, push a cap on or walk the lane: you do that part while the child says what to do and makes the guess.

**Rubber band:** faces away from the band while it is stretched; let it go only once it sits on both hooks.

**Check before every session:** the wing panels, the joiner, the clamp, the tail, the fin, the tail holder and the caps. **Stop if** a wing panel, the joiner, the clamp, the tail or a cap cracks, the skewer splits, or the rubber band is nicked, sticky or snaps: stop flying and put the parts away. A new part is printed before the next session, never during it; fit the spare band only after this check. LW-PLA breaks into crumbly bits: pick them up and bin them.

**Younger children in the house (under 3):** bin any broken bit, such as a crumbled wing edge, and the skewer points straight away; keep the caps and the rubber bands out of their reach. Every printed part is at least 30 mm long.

**In the story,** the children launch down an empty lane and wait behind the tape line, with Signora Ines beside them: at home too, nobody walks into the lane until "Clear!". On page 12 Pia's mother has put out lemon juice and cold red-cabbage water in the kitchen: at home, a grown-up cuts and pours.

**Clean-up (3 min):** collect every part and any bits, the paper markers and the tape line or string. Keep the glider on a high shelf, the caps in the pot.

**Ask, don't tell.** Let the child choose and guess. At the guess: "Why do you think so?" Nose-first? Let it surprise them, then ask "What could we take off?"; smallest hint first. After the flights the child explains first; then ask "Which flight made you sure?" Link back once: "What did the long beam do?" Next day: "Where did the glider balance?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .gq{display:grid;grid-template-columns:30mm repeat(3,34mm);gap:0.6mm 4mm;align-items:center}.page.comic .box.predict .gq figure.fig{margin:0}.page.comic .box.predict .gq figure.fig svg{max-height:none}.page.comic .box.predict p{margin:0 0 0.8mm;line-height:1.35}.gq .tk{text-align:center}.gq .tk .tb{display:inline-block;width:7mm;height:7mm;border:0.5mm solid #1f2328;border-radius:1mm;background:#fff;vertical-align:middle}.gq .cp{display:flex;align-items:center;gap:1.5mm}.gq .cp p{margin:0;display:flex;align-items:center;gap:1.5mm}.gq .cp figure.fig{width:10mm;margin:0}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! For each cap, tick a picture card. Say it or write it.

<div class="gq" markdown="1">
<div markdown="1"></div>
<div markdown="1">![](illustrations/card-dive.svg)</div>
<div markdown="1">![](illustrations/card-glide.svg)</div>
<div markdown="1">![](illustrations/card-swoop.svg)</div>
<div class="cp" markdown="1">![](illustrations/cap-1.svg) **cap 1**</div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="cp" markdown="1">![](illustrations/cap-2.svg) **cap 2**</div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="cp" markdown="1">![](illustrations/cap-3.svg) **cap 3**</div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
</div>

**9–12:** "I think cap ___ will fly longest and smoothest, because ___." Draw a path for each cap.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.g4 figure.fig,.g3 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg,.g3 figure.fig svg{max-height:none}figure.strip{margin:.5mm 0 1mm}figure.strip svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Build it

<span class="reader">grown-up reads</span> **A grown-up stays with you. The skewer ends are blunt.** 9–12 builds alone. With 6–8, the glider is already built: the child checks each step with its picture and does steps 7 and 8. A push that is stiff? Ask a grown-up. A step you cannot do? The grown-up does it while you say what to do.

![](illustrations/parts-7.svg){.strip}

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Push wing panel L onto the joiner, up to the shoulder. The slanted corner goes at the back, on top.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Push wing panel R onto the joiner, up to the shoulder. The slanted corner goes at the back, on top.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Slide the clamp onto the skewer, hooks down. Stop at the mark for your set.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Sit the joiner's middle block in the clamp. The V of the wings points up.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Put one rubber band over both hooks of the clamp. Faces away from the band while it is stretched. Let it go only once it sits on both hooks.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Push the tail holder onto the back end of the skewer, as far as it goes. Flat side down.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Slide the tail, tab first, into the slot with the pencil dot.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Push the fin, tab first, into the top slot. It stands straight up.

</div>
</div>

**Check:** from the front, the wings make a shallow V and the tail sits level. Nothing wobbles when you lift the glider by the skewer.

**A part cracks, the skewer splits or the band snaps?** Stop. Put the parts away. A grown-up prints a new part before the next session.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.g4 figure.fig,.g3 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg,.g3 figure.fig svg{max-height:none}figure.strip{margin:.5mm 0 1mm}figure.strip svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Try it 1: Pia's glider

<span class="reader">grown-up reads</span> **Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!".** A gentle, level push from the shoulder, never a throw. One glider in the air at a time. With 6–8, the grown-up launches. A child who cannot launch or walk the lane: the grown-up does it while the child says what to do.

**One step** = one foot, heel touching the toe of the other foot. **One launch** = one gentle push from behind the line.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-9.svg)

**9. Try it:** push cap 3 (three dots) onto the nose of the skewer.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Wrap two strips of tape round cap 3, like Pia.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Put one fingertip under each wing, right below the small arrow on top. Which way does it tip: nose down, tail down, or level?

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Hold up your picture card. Launch from behind the line.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** After "Clear!", put a paper marker where it landed.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Count your steps from the line to the marker. What happened?

</div>
</div>

<span class="reader">grown-up reads</span> **Picture cards** (a grown-up cuts them out, or point to them):

![](illustrations/cards.svg){.strip}

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.g4 figure.fig,.g3 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg,.g3 figure.fig svg{max-height:none}figure.strip{margin:.5mm 0 1mm}figure.strip svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Try it 2: three caps

<span class="reader">grown-up reads</span> **Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!".** A gentle, level push from the shoulder, never a throw. One glider in the air at a time. With 6–8, the grown-up launches. A child who cannot launch or walk the lane: the grown-up does it and counts aloud. The child chooses and says "Go".

**Fair test:** same launcher, height, push and tail slot; only the cap changes. After each launch: a marker; count steps straight from the line. After three: the middle one (in order), then ✓ or ✗.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Take the tape off cap 3. Leave any tape on the skewer.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Push the cap you choose onto the nose.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Hold up your picture card for this cap.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** Launch it three times. Fill in its row.

</div>
</div>

**19.** Do steps 16 to 18 with each of the other two caps.

| cap | my card | launch 1 | launch 2 | launch 3 | middle | ✓ or ✗ |
|---|---|---|---|---|---|---|
| **3 + tape** |  |  |  |  |  |
| **1** |  |  |  |  |  |
| **2** |  |  |  |  |  |
| **3** |  |  |  |  |  |

::: fix If it doesn't work
- **It lands nose-first every time?** Take off the tape, then try fewer dots. Check it on two fingertips.
- **It swoops up, slows and drops?** Try a cap with more dots. After all three, a grown-up may move the tail one slot lower.
- **It turns hard to one side?** Push both wing panels fully onto the joiner; set the fin straight.
- **It rolls over?** Is the V of the wings pointing up? The joiner fits only one way: turn it over.
- **A wing pops off on landing?** On purpose: sit the joiner back in the clamp. You or a grown-up put the band over both hooks again. Faces away from the band while it is stretched. Let it go only once it sits on both hooks.
- **Every cap sinks fast?** A grown-up will weigh it again: 38 g or less (LW-PLA set), 47 g or less (PLA set), and check the clamp mark. Launch level, never down. Still under 3 steps with cap 2 after 3 gentle, level launches? A grown-up reprints any heavy part. Light enough and still short? Fly the Card-Plate Glider instead: the journey's gentler, optional card glider.
- **A cap, the clamp or the tail slips off?** A grown-up tapes under it; clamp back on its mark.
- **A wing too tight or loose?** A grown-up prints the next tongue size (S/M/L) before the session.
- **A part cracks, the skewer splits or the band snaps?** Stop. Put the parts away. Ask a grown-up: a new part is printed before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.gq{display:grid;grid-template-columns:30mm repeat(3,34mm) 1fr;gap:0.8mm 4mm;align-items:center}.gq figure.fig{margin:0}.gq figure.fig svg{max-height:none}.gq .cp{display:flex;align-items:center;gap:1.5mm}.gq .cp p{margin:0;display:flex;align-items:center;gap:1.5mm}.gq .cp figure.fig{width:10mm;margin:0}.gq p{text-align:center;margin:0}.bx{font-size:16pt}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.pb{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:1mm 0}.pb div{border:0.4mm solid #1f2328;border-radius:1.5mm;height:20mm;padding:1mm 2mm;font-weight:700}.page.build .wl{border-bottom:0.3mm solid #8c959f;height:5mm;margin:0 0 1mm}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess: which card did you tick for each cap? Tick it again. Now look at your flight table. Which cap gave a long, smooth path? Was your guess right? Not sure yet is a real answer. Fly it again another day.

<div class="gq" markdown="1">
<div markdown="1"></div>
<div markdown="1">![](illustrations/card-dive.svg)</div>
<div markdown="1">![](illustrations/card-glide.svg)</div>
<div markdown="1">![](illustrations/card-swoop.svg)</div>
<div markdown="1"></div>
<div class="cp" markdown="1">![](illustrations/cap-1.svg) **cap 1**</div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><span class="bx">☐</span> not sure yet</div>
<div class="cp" markdown="1">![](illustrations/cap-2.svg) **cap 2**</div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><span class="bx">☐</span> not sure yet</div>
<div class="cp" markdown="1">![](illustrations/cap-3.svg) **cap 3**</div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><p><span class="bx">☐</span></p></div>
<div markdown="1"><span class="bx">☐</span> not sure yet</div>
</div>

<div class="nine-twelve" markdown="1">

**9–12 Logbook** (fill it in now). Draw the path of each cap from the launch line: three empty boxes, one per cap.

<div class="pb"><div>cap 1</div><div>cap 2</div><div>cap 3</div></div>

With each cap, put one fingertip under each wing, right below the small arrow on top. Tick for each cap: nose down, level, or tail down. cap 1 ☐ ☐ ☐ · cap 2 ☐ ☐ ☐ · cap 3 ☐ ☐ ☐

**Claim:** What did you see? Which cap flew long and smooth? ___

<div class="wl"></div>

**Evidence:** Copy the middle number for each cap: cap 1 ___ cap 2 ___ cap 3 ___. Compare them.

**Reasoning:** Where did each cap make the glider tip? How does that match its path? ___

<div class="wl"></div>

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Cap 3 dives into the ground, about 2 to 4 m from the line (10 to 20 steps). Cap 2 dips, then glides, about 3 to 7 m (LW-PLA set) or 3 to 6 m (PLA set) (about 5 steps to a metre). Cap 1 swoops up, slows, drops and lands short. The path shape is the result; distances vary from home to home. With your tail slot, cap 2 glides in about 96 % of homes in the model (LW-PLA set), 84 % (PLA set).

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.6mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.why2{display:grid;grid-template-columns:86mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.why2 figure.fig svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 24 on your map. Draw the path each cap made for you, from one launch point. Circle the one that flew longest and smoothest. Colour Coil's trail to circle 25. **9–12:** you may add three words, such as "balance = glide".
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the glider
<div class="why2" markdown="1">
<div markdown="1">![](illustrations/why-contrast.svg)</div>
<div markdown="1">

Where the glider **balances** changes how it flies. **Too heavy at the front**, it **dives**. **Too light at the front**, it **swoops**.

</div>
</div>

**9–12:** Before you read on, say in one sentence why cap 2 glides. Does this say the same? What would you add? The moving air pushes up on the wing. The glider flies steady when it balances a little behind the wing's front edge, near the small arrow. Balanced in front of the arrow, the nose drops and the glider speeds downhill. Balanced behind it, the nose rises, the glider slows, loses its lift and drops. A heavier glider does not fly farther. Cap 3 is the heaviest, and it dives before cap 2 ends its glide.
:::

::: count Show someone
<span class="reader">grown-up reads</span> Show the glider to a grown-up or a friend. Let them guess first: which cap? **9–12:** explain where the glider balances with each cap.
:::

::: grown-up Launching
**Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!".** A gentle, level push from the shoulder, never a throw. One glider in the air at a time. With 6–8, the grown-up launches. A grown-up stays with you.
:::

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(4,1fr);gap:2mm}.page.life .tile{padding:1.2mm 1.5mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig svg{max-height:9mm}.page.life p{margin:0 0 1mm;line-height:1.35}.page.life .half-title{margin-top:1mm}.page.life .box.grown-up{column-count:1;margin:1.2mm 0;font-size:11pt;line-height:1.36}.page.life .bubbles{margin-top:1mm}</style>

<div class="half-title">Balance and gliding in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-gull.svg)

<span class="reader">grown-up reads</span> **A gull.** It glides on still wings, with no flapping.

</div>
<div class="tile" markdown="1">

![](illustrations/life-plane.svg)

<span class="reader">grown-up reads</span> **A paper aeroplane.** More paper folded at the nose changes its flight.

</div>
<div class="tile" markdown="1">

![](illustrations/life-kite.svg)

<span class="reader">grown-up reads</span> **A kite.** Its long tail at the back helps it fly steady.

</div>
<div class="tile" markdown="1">

![](illustrations/life-barrow.svg)

<span class="reader">grown-up reads</span> **A wheelbarrow.** A load near the wheel is easier to lift.

</div>
</div>

<div class="half-title">Design your own glider</div>

<span class="reader">grown-up reads</span> Draw your own glider from the side. Give it a nose cap. Draw a small arrow on its wing. Draw a dot where it balances. Is the dot on the arrow? Draw its path.

![](illustrations/activity.svg){.comic}

::: grown-up Try this too (another day, never essential; 15 min)
**Set-up:** the glider, the three caps, tape, three paper markers and the tape launch line on the empty lane. Keep the tail in the grown-up's slot unless you choose the tail. **Eyes: the round nose cap is on for every flight. Launch only along the empty lane, never towards a face. Everyone else stands behind the launcher until the launcher says "Clear!".** A gentle, level push from the shoulder, never a throw. One glider in the air at a time. A grown-up stays with you. 6–8: the grown-up launches. A stiff push? Ask a grown-up. A child who cannot launch or walk the lane: the grown-up does it while the child says what to do. **One step** = one foot, heel touching the toe of the other foot. **What to expect (grown-up only):** model estimates. A higher tail slot makes the nose rise more; a lower slot, less. One strip of tape on cap 2 was not modelled: watch what happens. **Stop if** a wing panel, the joiner, the clamp, the tail or a cap cracks, the skewer splits, or the rubber band is nicked, sticky or snaps: stop flying and put the parts away. **Clean-up:** paper markers in the recycling; pick up the tape line or string; the glider on a high shelf, the caps in the pot.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Pia, 6–8:** <span class="reader">grown-up reads</span> You choose: cap 2, or cap 2 with one strip of tape. Guess first with a picture card. Launch three times. Count your steps.

</div>
<div class="tbubble" markdown="1">

**Mira, 9–12:** <span class="reader">grown-up reads</span> Choose one thing to change, and name it yourself. Change only the cap, the tape on the cap, or the tail slot; never the launch. Keep everything else the same. Launch three times before and three times after. Compare the paths.

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
