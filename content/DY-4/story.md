---
exp_id: DY-4
title: "The Stubborn Spinner"
band: [6-8, 9-12]
adventure: 23      # the station ordinal (cover 'Adventure 23', map circle 23)
tier: core
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py DY-4); words from content/DY-4/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the Hum Room workbench, spinner 1 and spinner 2 lying still), Explorer's Question, facts"
  2: "What you need: who's who, the parts tray from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the prints, check the spinners)"
  3: "Grown-up check, continued (set-up and level check, who does what, spinning, check and Stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (rain, the mystery shelf, two printed spinners, Coil)"
  5: "comic part 1, panels 5-8 (numbers 1 and 2, right or left?, the empty card, the recall)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses, Go!) + Guess first! (three picture cards per spinner)"
  7: "Meet the spinners, steps 1-6 + the level and cracked rows"
  8: "Try it 1: the first spins, steps 7-9 + If it doesn't work"
  9: "Try it 2: which one is stubborn?, steps 10-14, tick card, What happened? + the mystery-shelf card, 9-12 Logbook"
  10: "What did you find? (the guess again) + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (right way: nothing; what else could you change?; the left spin turns back; three ticks)"
  12: "comic part 2, panels 17-20 (keep the wrong guess, the bumps sit crosswise, Signora Rosa and the card, Next Pull: a paper aeroplane)"
  13: "Well done + mark the map (circle 23, trail to 24); The science of the stubborn spinner; Show someone"
  14: "Turning and rocking in everyday life (4 tiles) + the courtyard hunt (activity C) + Try this too (paper)"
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
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-DY-4)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "spinner, stubborn (the cover: two spinners lying still on the workbench)", prior: "spinning a coin or a toy", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "mystery shelf (panel 2, the shelf with the question-mark sign), spinner (panel 3, the two spinners on the bench), bumps (panel 5, seen from above), right like a clock / left (panel 6), card (panel 7, held up)", prior: "the two tops, the same weight in a different place (panel 8, Mira's Logbook drawing)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "stops, keeps spinning, turns back (the three cards: stop dot, round-and-round arrow, hooked arrow)", prior: "the children's cards in panel 12", task: "tick one picture for each spinner; say why"}
  - {block: "Steps and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "deck, belly (parts tray p2, steps 1-2 pictures), level (step 6 picture: the pencil), to the right / to the left (the arrow strip p8), tick card (page 9 table)", prior: "spinning a coin", task: "look, press, spin, tick"}
  - {block: "What happened? + the card p9", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "gaps (the card drawn with two gaps)", prior: "the tick card above it", task: "fill the card from the tick card"}
  - {block: "9-12 Logbook p9", reader: "9-12 alone", new_words: "claim, evidence, reasoning (each its own line)", prior: "the tick card", task: "write three short answers"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", prior: "the guess cards (same drawings)", task: "tick the guess again"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "rocks (panel 15, the three small drawings), crosswise (panel 18, Teo with the Looker over the bumps), evidence (panel 17, the Best Wrong Guesses page)", prior: "the spins the child just did", task: "follow the pictures; compare with own ticks"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 23 (the map picture and the worked example), grips (the contrast picture: rocking marks, then the hooked arrow)", prior: "the child's own tick card", task: "draw in circle 23; listen; show someone"}
  - {block: "Everyday life, courtyard hunt, Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "rocking chair, runners, boat, wave, car wheel, washing machine, drum (each with its tile picture), pinwheel (the courtyard picture)", prior: "spinner 2 turning back", task: "listen and talk; find and count turning things; spin on paper"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-stops.svg, illustrations/guess-keeps.svg, illustrations/guess-back.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg,
  illustrations/step-5.svg, illustrations/step-6.svg, illustrations/arrows.svg, illustrations/step-7.svg, illustrations/step-8.svg,
  illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg,
  illustrations/step-14.svg, illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/why-contrast.svg, illustrations/life-chair.svg, illustrations/life-canoe.svg, illustrations/life-wheel.svg,
  illustrations/life-wash.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py DY-4 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 15, "p4 6-8": 33, "p5 6-8": 27, "p6 6-8": 20, "p6 9-12": 10, "p9 9-12": 48, "p10 6-8": 44, "p10 9-12": 12, "p11 6-8": 49, "p12 6-8": 32, "p13 6-8": 25, "p13 9-12": 104, "p14 6-8": 31, "p14 9-12": 49}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 2.9, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 382, "sentences": 30, "max_sentence": 37, "fk": 5.3, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 81, "sentences": 3, "max_sentence": 40, "fk": 10.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 474, "sentences": 34, "max_sentence": 36, "fk": 4.9, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 33, "sentences": 8, "max_sentence": 9, "fk": 1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 27, "sentences": 4, "max_sentence": 9, "fk": 2.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 20, "sentences": 6, "max_sentence": 6, "fk": -1.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 17, "sentences": 5, "max_sentence": 6, "fk": 1.7, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 41, "sentences": 7, "max_sentence": 11, "fk": 1.9, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Try it steps", "band": "gu-reads", "words": 128, "sentences": 18, "max_sentence": 11, "fk": 1.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 145, "sentences": 18, "max_sentence": 23, "fk": 2.5, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 87, "sentences": 12, "max_sentence": 12, "fk": 1.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 48, "sentences": 6, "max_sentence": 11, "fk": 4.5, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 263, "sentences": 33, "max_sentence": 29, "fk": 2.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 44, "sentences": 10, "max_sentence": 11, "fk": 1.7, "note": "page text"}
    - {"page": 10, "block": "page text", "band": "9-12", "words": 12, "sentences": 2, "max_sentence": 7, "fk": -1.4, "note": "page text"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 92, "sentences": 7, "max_sentence": 26, "fk": 5.1, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 49, "sentences": 10, "max_sentence": 8, "fk": 0.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 32, "sentences": 6, "max_sentence": 11, "fk": 2.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 2}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 26, "sentences": 4, "max_sentence": 12, "fk": 2.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 25, "sentences": 3, "max_sentence": 12, "fk": 2.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "count", "band": "6-8", "words": 42, "sentences": 6, "max_sentence": 11, "fk": 1.2, "note": ""}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 1.0, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 83, "sentences": 8, "max_sentence": 15, "fk": 2.7, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "count", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 2.9, "note": ""}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 42, "sentences": 7, "max_sentence": 12, "fk": 2.8, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 58, "sentences": 11, "max_sentence": 10, "fk": 0.7, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 31, "sentences": 6, "max_sentence": 10, "fk": 1.7, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 49, "sentences": 5, "max_sentence": 17, "fk": 3.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 127, "sentences": 10, "max_sentence": 26, "fk": 4.1, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 23 · The Courtyard · DY-4 Motion</p>

# The Stubborn Spinner

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Which spinner is the stubborn one, and how do we spin it?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** a smooth, hard, level table or tray, at least 40 × 40 cm, with nothing on it (no cloth, no mat) · a pencil (round, to check the table is level).

**Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 23) · markers or coloured pencils (map and page 14) · paper, 4 sheets (Try this too) · yoghurt pot or small box (keep the spinners).

**Sizes:** one size only; there is no fit to test.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13. Another day: page 14 (the courtyard hunt and Try this too, which is never essential). Pause? After step 6 (spinners in a pot or box, out of reach). **Times:** print a day ahead, about 1.12 h, 34.7 g (model estimates); check the spinners 3 min; set-up 2 min; session 30 min (6–8) or 45 min (9–12); clean-up 2 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-4/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate. Print both spinners at 100 % infill and 0.12 mm layers, deck down, belly up, as the files are set, so they weigh the same.

**Clear the prints:** peel off any loose strings with your fingers only, never a blade, and never sand the spinners. Strings go in the bin.

**Check the spinners (3 min), right after printing,** so a reprint is done before session day. Lay each spinner on its curved belly on the table, number up: it must rest without falling over, and rock gently when you press one end. A rough belly, a ridge or a loose bump: print that spinner again. Then, away from your child, spin spinner 2 gently to the left 4 times: it should turn back on at least 2. Spinner 1 never turns back. The turn back to the left is a computer-model estimate: nobody has spun these spinners yet, so this check is the real answer. **It turns back, but only to the right?** Then read "right" wherever this booklet says "left" for spinner 2. **It never turns back?** Use a bare, hard, level table (no cloth), spin slower, and try a tray or a kitchen counter too. **Still never, on any hard surface?** Press one end of spinner 2 and let go. If it starts to turn, run the session with the tap test (step 14) as the main test. If it does not turn either, do not run this adventure yet: printing the same spinner again will not help. **A new part is printed before the next session, never during it.** Do not show the child the spins before the session: let them find it.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Session day, set-up (2 min).** Clear the table: no cloth, no mat. Lay a round pencil flat in the middle: if it rolls away, the table is not level; use another table or a tray on the floor. Put out the two spinners, the pencil and the booklet.

**While you test: stay with your child for the whole session.** **You do:** print, check the spinners, clear the table, keep count of the spins with your child, and stay within reach. **The child does:** guesses, spins, taps, watches, ticks and explains.

**Spinning.** A grown-up stays with the child. Spin gently, with a finger and thumb, on the table only. The spinners turn slowly and cannot fly off; never throw a spinner, and never hold one up to a face. A spin that is hard for small fingers? You spin while the child says which way and ticks.

**Check before every session:** the belly and the two bumps at the sides of each spinner. A cracked or snapped-off piece: bin it straight away. **Stop if** a spinner or a bump cracks: stop spinning, put the spinners away, and print a new one. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped bump, straight away, and keep the spinners in a pot or box out of their reach. Both spinners are 85 mm long, and every whole part is bigger than 30 mm.

**In the story,** the children spin the spinners flat on the workbench with Signora Ines beside them, never thrown; one fast spin stays flat on the bench. On page 14, Signor Aldo stands behind his balcony railing and the children stay on the courtyard ground. On page 12 a paper aeroplane glides off a balcony while the children watch through a closed window: at home, nobody climbs, stands on or leans over a balcony, and nobody leans out of a window.

**Clean-up (2 min), straight after the session:** keep both spinners in the pot (or a small box), out of reach of under-3s. Broken bits go in the bin.

**Ask, don't tell.** Let the child spin and test; don't take over. At the guess, ask: "Why do you think so?" When nothing turns back, let it surprise them; ask "What else could you change?" before you help, and start with the smallest hint. While spinner 2 rocks, ask: "What do you notice just before it turns back?" Let them answer before you say anything. After the tick card, ask: "Which spin made you change your guess, or keep it?" Before you read the science page, let the child explain first. Link back: "With the tops, what did the place of the weight change?" Next day, ask: "What did the table do?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .gq{display:grid;grid-template-columns:24mm repeat(3,40mm);gap:1mm 3mm;align-items:center}.page.comic .box.predict .gq figure.fig{margin:0}.page.comic .box.predict .gq figure.fig svg{max-height:none}.page.comic .box.predict p{margin:0 0 0.8mm;line-height:1.35}.gq .tk{text-align:center}.gq .tk .tb{display:inline-block;width:8mm;height:8mm;border:0.5mm solid #1f2328;border-radius:1mm;background:#fff;vertical-align:middle}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! For each spinner, tick a picture. Say it or write it.

<div class="gq" markdown="1">
<div markdown="1"></div>
<div markdown="1">![](illustrations/guess-stops.svg)</div>
<div markdown="1">![](illustrations/guess-keeps.svg)</div>
<div markdown="1">![](illustrations/guess-back.svg)</div>
<div markdown="1">**spinner 1**</div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div markdown="1">**spinner 2**</div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
<div class="tk"><span class="tb"></span></div>
</div>

**9–12:** "I think spinner ___ will turn back, spun to the ___, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Try it first: meet the spinners

<span class="reader">grown-up reads</span> **A grown-up stays with you. Spin gently, with a finger and thumb, on the table only. Never throw a spinner.** A press or a spin that is hard for small fingers? A grown-up does it while you watch.

![](illustrations/parts-7.svg){.strip}

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Find the number on each spinner's flat side: 1 and 2.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Lay both on the bare table, curved belly down, numbers up.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Hold one in each hand (or one after the other). Is one heavier?

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Press one end of spinner 1 down. What does it do?

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Look at the two bumps of each spinner. Where are they?

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Lay the pencil flat on the table. Does it stay still?

</div>
</div>

**Check:** both spinners rest on the bare table. Each rocks when you press an end. The pencil does not roll.

::: fix If it doesn't work
- **The pencil rolls away?** The table is not level. Ask a grown-up for another table or a tray.
- **A spinner or a bump cracks?** Stop. Put the spinners away. A grown-up prints a new one before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Try it 1: the first spins

<span class="reader">grown-up reads</span> **A grown-up stays with you. Spin gently, with a finger and thumb, on the table only. Never throw a spinner.** A spin that is hard for small fingers? A grown-up spins; you say which way.

![](illustrations/arrows.svg){.strip}

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7. Try it:** spin spinner 1 gently to the right, like a clock. Watch until it stops.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Spin spinner 2 gently to the right, the same way. Watch until it stops.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Did one of them turn back? Draw an arrow for each in the boxes. Or show it with your finger.

</div>
</div>

::: fix If it doesn't work
- **Nothing turns back?** What else could you change about the spin? Choose one thing and try it.
- **It keeps spinning and never rocks?** Spin more gently: one soft push with finger and thumb, like turning a page: slow enough to read the number as it turns.
- **It slides away while it rocks?** The table is not level: lay the pencil flat again; try another table or a tray.
- **It rocks only a little, then stops?** Is there a cloth or a mat? Spin on the bare, hard table.
- **Both spinners do the same, every way?** Look at the number on each one. Are they 1 and 2? If they are, a grown-up prints spinner 2 again before the next session.
- **A spinner or a bump cracks?** Stop. Put the spinners away. Ask a grown-up: a new one is printed before the next session.
:::

+++ page build

<style>.page.build h2{margin:0 0 1mm}.page.build h3{margin:1mm 0 .6mm}.page.build p{margin:0 0 0.8mm;line-height:1.35}.g5{display:grid;grid-template-columns:repeat(5,34mm);gap:1mm 3mm}.g5 figure.fig{margin:0 0 .4mm}.g5 figure.fig svg{max-height:none}.page.build table{margin:0.6mm 0}.page.build table,.page.build td,.page.build th{font-size:11pt;line-height:1.35}.page.build td,.page.build th{padding:0.6mm 2mm}.mcard{display:inline-block;border:0.4mm solid #1f2328;border-radius:1.5mm;padding:1mm 3mm;margin:0.6mm 0}.page.build .nine-twelve p{margin:0 0 0.6mm}.bx{font-size:18pt;letter-spacing:1mm}.mcard{font-size:13pt}.page.build .wl{border-bottom:0.3mm solid #8c959f;height:6mm;margin:0 0 1mm}</style>

## Try it 2: which one is stubborn?

<span class="reader">grown-up reads</span> **A grown-up stays with you. Spin gently, with a finger and thumb, on the table only. Never throw a spinner.** A spin that is hard for small fingers? A grown-up spins; you say which way; you or the grown-up tick.

**Fair test:** the same table, the same gentle spin: one soft push with finger and thumb, like turning a page: slow enough to read the number as it turns. You choose the order of steps 10–13; guess before each one. Change only the spinner and the way you spin. Each time a spinner turns back, tick one box in its row. Even a little turn the other way counts as a turn back. Rocks and stops: no tick.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Spin spinner 1 to the right, 4 times.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Spin spinner 1 to the left, 4 times.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Spin spinner 2 to the right, 4 times.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Spin spinner 2 to the left, 4 times.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Tap one end of each spinner down, with no spin. Does it start to turn? Which way? Draw it, or show it with your finger.

</div>
</div>

**A spinner or a bump cracks?** Stop. Put the spinners away. A grown-up prints a new one before the next session.

**My tick card**

| | right, 4 spins | left, 4 spins | tap an end |
|---|---|---|---|
| **spinner 1** | <span class="bx">☐ ☐ ☐ ☐</span> ___ of 4 | <span class="bx">☐ ☐ ☐ ☐</span> ___ of 4 | <span class="bx">☐</span> |
| **spinner 2** | <span class="bx">☐ ☐ ☐ ☐</span> ___ of 4 | <span class="bx">☐ ☐ ☐ ☐</span> ___ of 4 | <span class="bx">☐</span> |

<span class="reader">grown-up reads</span> **What happened?** Look at your tick card. Signora Ines needs a card for her mystery shelf. Fill in the gaps from your tick card.

<div class="mcard">Spinner ___ (☐ 1 ☐ 2). Spin it to the ______ (☐ right ☐ left).</div>

No ticks yet? Spin each one again, more gently, both ways.

<div class="nine-twelve" markdown="1">

**9–12 Logbook** (fill it in now, beside your tick card).

**Claim:** Which spinner turns back, and when? ___

<div class="wl"></div>

**Evidence:** Your "___ of 4" numbers. Compare the left column with the right column. ___

<div class="wl"></div>

**Reasoning:** What is different about the two spinners? What did you notice just before it turned back? ___

<div class="wl"></div>

</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.gq{display:grid;grid-template-columns:26mm repeat(3,40mm) 1fr;gap:1.5mm 3mm;align-items:center}.gq figure.fig{margin:0}.gq figure.fig svg{max-height:none}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.gq p{text-align:center;margin:0}.bx{font-size:18pt}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess for each spinner: stops, keeps spinning or turns back? Tick it again. Was your guess right? Every time, or not always? Not sure yet is a real answer. Spin again another day.

<div class="gq" markdown="1">
<div markdown="1">**spinner 1**</div>
<div markdown="1">![](illustrations/guess-stops.svg)
<span class="bx">☐</span></div>
<div markdown="1">![](illustrations/guess-keeps.svg)
<span class="bx">☐</span></div>
<div markdown="1">![](illustrations/guess-back.svg)
<span class="bx">☐</span></div>
<div markdown="1"><span class="bx">☐</span> not sure yet</div>
<div markdown="1">**spinner 2**</div>
<div markdown="1">![](illustrations/guess-stops.svg)
<span class="bx">☐</span></div>
<div markdown="1">![](illustrations/guess-keeps.svg)
<span class="bx">☐</span></div>
<div markdown="1">![](illustrations/guess-back.svg)
<span class="bx">☐</span></div>
<div markdown="1"><span class="bx">☐</span> not sure yet</div>
</div>

**9–12:** Which part of your guess was right? What would you guess now?

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Spun to the right, both spinners just slow down and stop. Spun gently to the left, spinner 2 rocks end to end and turns back on about 3 of 4 spins; spinner 1 never does, either way. Pressed down at one end and let go, spinner 2 starts to turn to the right; spinner 1 only rocks and does not turn (simulated). A hard flick can carry it past, so a missed tick is normal. Your child's own ticks count.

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
<span class="reader">grown-up reads</span> Well done! Find circle 23 on your map. Draw spinner 2 with an arrow going left and one coming back. Colour Coil's trail to circle 24. **9–12:** you may write "rocks, then turns back" beside it.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the stubborn spinner
<div class="why2" markdown="1">
<div markdown="1">![](illustrations/why-contrast.svg)</div>
<div markdown="1">

**Spinner 2's bumps sit crosswise**. Spun to the left, it starts to **rock**. The table grips its belly and pushes it round **the other way**.

</div>
</div>

**9–12:** Before you read on, say in one sentence why spinner 2 turns back. Does this say the same? What would you add? The bumps of spinner 2 put its weight on a slant to its curved belly. Spun to the left, the spin feeds rocking. As it rocks, the grip of the hard table pushes it round to the right. The back spin is always slower than your spin. The push comes from your spin and the table, not from inside the spinner.
:::

::: count Show someone
<span class="reader">grown-up reads</span> Show spinner 2 to a grown-up or a friend. Ask them to spin it to the left. Watch their face! **A grown-up stays with you. Spin gently, with a finger and thumb, on the table only. Never throw a spinner.** **9–12:** explain why it turns back, and why the back spin is slower.
:::

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(4,1fr);gap:2mm}.page.life .tile{padding:1.2mm 1.5mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig svg{max-height:9mm}.page.life p{margin:0 0 1mm;line-height:1.35}.page.life .half-title{margin-top:1mm}.page.life .box.grown-up{column-count:1;margin:1.2mm 0;font-size:11pt;line-height:1.36}.page.life .bubbles{margin-top:1mm}</style>

<div class="half-title">Turning and rocking in everyday life</div>


<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-chair.svg)

<span class="reader">grown-up reads</span> **A rocking chair.** Its curved runners let it rock. Keep feet clear of the runners.

</div>
<div class="tile" markdown="1">

![](illustrations/life-canoe.svg)

<span class="reader">grown-up reads</span> **A canoe.** A wave makes a canoe rock from end to end.

</div>
<div class="tile" markdown="1">

![](illustrations/life-wheel.svg)

<span class="reader">grown-up reads</span> **A car wheel.** Small metal pieces are clipped to the wheel. They help it turn smoothly.

</div>
<div class="tile" markdown="1">

![](illustrations/life-wash.svg)

<span class="reader">grown-up reads</span> **A washing machine.** Its drum turns one way. Then it turns back the other way.

</div>
</div>

<div class="half-title">The courtyard hunt</div>

<span class="reader">grown-up reads</span> It is windy. Find each thing that turns. Signor Aldo has one too. Follow its arrow: like a clock, or the other way? Count: right ___ left ___.

![](illustrations/activity.svg){.comic}

<p class="answer-key" style="font-size:11pt;line-height:5mm;height:5mm;color:#8c959f;transform:rotate(180deg);text-align:left;margin:-7mm 0 0 0;padding-left:3mm">Answer: right 3, left 4</p>

::: grown-up Try this too (another day, never essential; 10 min)
**Set-up:** the bare, level table, spinner 2, and 4 sheets of paper. Lay the sheets flat, edges square, so they do not slide. **A grown-up stays with you. Spin gently, with a finger and thumb, on the table only. Never throw a spinner.** A spin that is hard for small fingers? A grown-up spins; you say which way. **Stop if** a spinner or a bump cracks: stop spinning, put the spinners away; a grown-up prints a new one before the next session. **What to expect (grown-up only):** On a soft pad of paper the belly sinks in and the rocking dies away, so it seldom turns back. **Clean-up:** spinner 2 back in the pot or box; the paper goes in recycling.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Pia, 6–8:** <span class="reader">grown-up reads</span> You choose: 1 sheet or 4 sheets of paper under spinner 2. Guess first. Spin it to the left 4 times on the bare table. Then spin it 4 times on the paper. Tick each turn back. bare table <span class="bx">☐ ☐ ☐ ☐</span><br>paper <span class="bx">☐ ☐ ☐ ☐</span>

</div>
<div class="tbubble" markdown="1">

**Mira, 9–12:** <span class="reader">grown-up reads</span> Choose one thing to change, and name it yourself. Change only what lies under spinner 2, or how fast you spin it flat on the table. Keep everything else the same. Spin 4 times on the bare table and 4 times with your change. Tick both rows and compare.

</div>
</div>


<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
