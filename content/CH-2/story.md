---
exp_id: CH-2
title: "Hidden Colours in Ink"
band: [6-8, 9-12]
adventure: 27      # the station ordinal (cover 'Adventure 27', map circle 27)
tier: core
difficulty: 1
session_minutes: {6-8: 35, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py CH-2); words from content/CH-2/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:
  1: "cover: adventure line, title, cover picture (the ink lab with three white strips, two capped black pens A and B, the cat drawing), Explorer's Question, facts"
  2: "What you need: who's who, the printed parts from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the print, check the parts, cut the strips)"
  3: "Grown-up check, continued (pen check, mystery note, set-up, supervision, tasting, eyes, spills, frame tips, clips, check, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (the unsigned cat drawing, two black pens)"
  5: "comic part 1, panels 5-8 (the note strip, the frame, the cabbage recall, everyone ready)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses) + Guess first! (three picture cards)"
  7: "Meet the ink lab, steps 1-6"
  8: "Try it 1: a practice strip, steps 7-14 + What to expect (grown-up only, upside down)"
  9: "Try it 2: the pen strips, steps 15-22 + If it doesn't work"
  10: "What did you find? (tick row, strip table) + 9-12 Logbook + hidden slip"
  11: "comic part 2, panels 13-16 (the dot went into the water, start line, the bands, keep it) + Why it works"
  12: "comic part 2, panels 17-20 (the note strip has the same bands as pen B, Rosa drew the cat, Next Pull) + Best wrong guesses"
  13: "Well done + mark the map (circle 27, trail to 28); Show someone; Try this too (another day)"
  14: "Hidden colours in everyday life (4 tiles) + finish the strips (activity F)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (three sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-CH-2)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "black pens (the cover: pens A and B)", prior: "felt-tip pens", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "pen A, pen B (panel 2, held up), strip, note (panel 5, the strip held up), frame, trough (panel 6, the CAD frame), guess (panels 10-12, cards held up)", prior: "cabbage water (panel 7 recall caption and thought picture)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "stays, only brown, changes (the three strip pictures)", prior: "the children's cards in panels 10-12", task: "tick one picture; say why"}
  - {block: "Steps and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "fill line (step 1 zoom), upright, socket, scale (steps 2, 5), top bar, places 1 to 5 (step 3), start line, 15 mm (step 4 ruler), 1 mm (step 5 scale), clip, jaws, stop (step 8), notch (step 9), wet edge (step 22)", prior: "the frame in the comic (panel 6)", task: "set up, dot, clip, watch, mark"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "band (defined in the first line), not sure yet (said in full), hidden slip (the grown-up reads it)", prior: "the guess pictures (same drawings)", task: "tick the guess again, fill the strip table, listen"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "band ÷ wet edge (its own table columns), claim, evidence, reasoning (each its own line)", prior: "the wet-edge mark of step 22", task: "measure, divide, write three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "mix, travels (contrast picture), dye, dissolves (9-12 block only)", prior: "the child's own strips", task: "follow the pictures; compare with own strips"}
  - {block: "Well done, Show someone, Try this too p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 27 (the map picture and the worked example)", prior: "the child's own strips", task: "draw in circle 27; show someone; choose a Try this too"}
  - {block: "Everyday life and finish the strips p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "coffee filter, detectives (their tile pictures)", prior: "the child's strips", task: "listen and talk; draw and colour the bands"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-stays.svg, illustrations/guess-brown.svg, illustrations/guess-hides.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg, illustrations/step-16.svg, illustrations/step-17.svg, illustrations/step-18.svg, illustrations/step-19.svg, illustrations/step-20.svg, illustrations/step-21.svg, illustrations/step-22.svg,
  illustrations/find-rows.svg, illustrations/comic-4.svg, illustrations/contrast-strip.svg, illustrations/comic-5.svg,
  illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/life-rain.svg, illustrations/life-green.svg,
  illustrations/life-filter.svg, illustrations/life-detective.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py CH-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 10, "p4 6-8": 28, "p5 6-8": 53, "p6 6-8": 3, "p6 9-12": 7, "p10 6-8": 60, "p10 9-12": 157, "p11 6-8": 59, "p11 9-12": 103, "p12 6-8": 44, "p13 6-8": 43, "p13 9-12": 66, "p14 6-8": 15, "p14 9-12": 10}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 2.3, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 380, "sentences": 29, "max_sentence": 51, "fk": 4.9, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 189, "sentences": 4, "max_sentence": 146, "fk": 18.5, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 814, "sentences": 57, "max_sentence": 41, "fk": 4.6, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 28, "sentences": 5, "max_sentence": 10, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 53, "sentences": 8, "max_sentence": 11, "fk": 2.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 3, "sentences": 2, "max_sentence": 2, "fk": -3.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 18, "sentences": 6, "max_sentence": 6, "fk": -0.7, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 0.6, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 188, "sentences": 26, "max_sentence": 14, "fk": 1.9, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 82, "sentences": 4, "max_sentence": 29, "fk": 9.5, "note": "adult helper"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 231, "sentences": 32, "max_sentence": 15, "fk": 1.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 252, "sentences": 37, "max_sentence": 15, "fk": 0.7, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 212, "sentences": 31, "max_sentence": 14, "fk": 1.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 60, "sentences": 11, "max_sentence": 9, "fk": -0.7, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 157, "sentences": 21, "max_sentence": 17, "fk": 3.2, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 16, "sentences": 3, "max_sentence": 6, "fk": -0.2, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 27, "sentences": 8, "max_sentence": 6, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 32, "sentences": 4, "max_sentence": 11, "fk": 2.6, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 103, "sentences": 9, "max_sentence": 18, "fk": 4.1, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 44, "sentences": 8, "max_sentence": 10, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 12, "block": "Mark your map", "band": "6-8", "words": 19, "sentences": 3, "max_sentence": 9, "fk": 2.4, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 22, "sentences": 3, "max_sentence": 10, "fk": 2.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 28, "sentences": 6, "max_sentence": 7, "fk": 1.0, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 15, "sentences": 3, "max_sentence": 8, "fk": -0.3, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 2.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 34, "sentences": 4, "max_sentence": 10, "fk": 2.6, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 21, "sentences": 2, "max_sentence": 14, "fk": 3.7, "note": "page text"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 385, "sentences": 34, "max_sentence": 41, "fk": 3.3, "note": "adult helper"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 49, "sentences": 10, "max_sentence": 9, "fk": 2.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 15, "sentences": 2, "max_sentence": 8, "fk": 0.7, "note": "page text"}
    - {"page": 14, "block": "page text", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "page text"}
---

+++ page cover

<p class="adv">Adventure 27 · The Kitchen Lab · CH-2 Chemistry</p>

# Hidden Colours in Ink

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can water tell two black pens apart?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** paper: kitchen roll (paper towel); 10 strips, 20 × 120 mm, and a few sheets to dry strips and for the leak test · markers: washable felt-tips, two black ones of different makes (only one at home? page 3 says what to do), one brown, and one more that the child chooses, for example green · water, about 50 ml of tap water · yoghurt pots, 1 (to pour the water; plastic, never glass) · pencils, 1 · a ruler · a clock or timer · tape, a little (pen labels A and B, strip ends that slip) · a plastic washing-up bowl with a flat bottom at least 17 × 12 cm (check: the trough stands flat inside it; no bowl that fits? use the dry kitchen sink, plug in, if its floor is flat and the trough does not rock) · child-safe scissors (the grown-up cuts the strips). **Top-up:** none; nothing has to be bought. **Sizes:** one size only.

**Nice to have:** journey map, A3 or 2 × A4 (mark circle 27) · coloured pencils or markers (map and page 14) · a permanent marker (an extra strip to compare, another day).

::: grown-up Grown-up check
**Plan.** Essential: up to page 13, except Try this too. Another day: Try this too and page 14 (Try this too is never essential). Pause? After step 14: water poured away, strips dry on kitchen roll. **Times:** print a day ahead, about 1.9 h, 61 g (model estimates); strips, pen check and mystery note 25 min the day before (10 of them waiting); set-up 5 min; session 35 min (6–8) or 50 min (9–12), the 15-minute wait included; clean-up 5 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/CH-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`.

**Clear the print:** peel off any brim or loose strings with your fingers only, never a blade. Strings go in the bin.

**Check the parts, right after printing,** so a reprint is done before session day. Fill the trough with tap water up to the fill line and stand it on a dry paper towel for 10 minutes: no wet spot under it. Push the two uprights into the sockets at the trough's back, scale to the front, and lay the top bar on their tips, numbers up: the frame stands upright on its own. It can tip if bumped: touch it gently. Open and close each clip once on the bar: snap it on, pull it off. Push a strip of your own kitchen roll into its jaws: it must go in and hold. Thick roll: press its end flat first. If it slips, wrap a little tape round the top end of every strip. A leaking trough or a clip that cracks: print it again. A joint that wobbles: wrap one turn of tape round it. **A new part is printed before the next session, never during it.**

**The day before: strips, pen check, mystery note (25 min). Sharp tools stay with you:** you cut the strips with scissors; the child does not use the scissors. Check with the ruler that a kitchen-roll sheet is longer than 12 cm one way. Cut 10 strips, 20 × 120 mm: 6 for the session, 2 for the pen check, 2 spares. Label two black pens "A" and "B" with tape.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Pen check, out of your child's sight:** draw a pencil line 15 mm from the end of 2 strips. Put one small dot on each line: pen A, pen B. Stand them, dots down, in a yoghurt pot with 5 mm of water for 10 minutes. Both dots must split into colours, and the strips must look different. If not, swap a pen and check again. **Only one black pen, or no pair that differs?** Do not buy one: borrow one, or use another dark washable pen (dark blue, purple) as pen B, check it too, and say "two dark pens". Bin the check strips.

**Mystery note:** out of sight, choose pen A or B and draw a short thick line across one strip, 15 mm from its bottom end: this is the mystery note. Write on a hidden slip which pen you used. Put the scissors away.

**Session day, set-up (5 min).** Stand the washing-up bowl on the table and the trough flat inside it. Lay the uprights, the top bar and the clips beside it. Fill a yoghurt pot with about 50 ml of tap water. Only water is used: no alcohol, no nail-varnish remover, no other liquid. Nothing hot is used.

**While you test: stay with your child for the whole session.** **You do:** cut the strips, write the mystery note, help pour the water, hold both uprights each time the top bar goes on or comes off, and stay within reach: a grown-up is with the child all the time. **The child does:** draws lines and dots, clips strips, watches, names colours, measures (9–12) and solves the mystery. If drawing a tiny dot or opening a clip is hard for your child, you do it, and the child chooses the pen and says where. The same goes for the ruler line, the top bar and the wet-edge mark.

**Nothing in this session is tasted, eaten or drunk, and pens stay out of mouths.** **Eyes:** keep fingers away from eyes, and wash hands after the session. If ink or water gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, call a doctor.

**Spills:** the trough stays in the washing-up bowl. Wipe spills at once: a wet floor is slippery.

**The frame can tip if bumped.** Press a strip's top end flat and push it into the clip's jaws, up to the stop. Snap each clip onto the top bar in the hand, never on the standing frame; fingers off the jaws. Lift the bar off before anyone touches a strip.

**Check before every session:** the trough's walls and floor, the uprights, the top bar and every clip's jaws and the small hooks that hold it on the bar. A cracked or snapped-off piece: bin it straight away. **Stop if** the trough leaks, a clip or part cracks, or water gets in an eye: put the water away, and rinse the eye with plenty of clean running water for a few minutes; if it still hurts, call a doctor. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped clip arm, straight away, and store the clips and the pens out of reach, in a closed box on a high shelf. Pen caps are a choking hazard: cap the pens.

**In the story,** the children keep the water in the trough and never taste it, and Signora Rosa cut the strip before they came: at home too, nothing is tasted, and the scissors stay with you. The bean at the end is for the next station: keep beans out of reach of under-3s; a bean on damp paper is never eaten.

**Clean-up (5 min), straight after the session:** pour the water down the sink. Rinse the trough, the yoghurt pot and the washing-up bowl, and dry them. Pull the strips out of the clips and dry them flat on kitchen roll; keep them for pages 13 and 14. Keep the parts with the science kit: the trough is not for food. Wash hands.

**Ask, don't tell.** Let the child set up and watch; don't take over. At the guess: "Why do you think so?" After the practice dot, before you help: "What happened to the dot?" Start with the smallest hint. In the 15-minute wait: "What do you notice moving first? Which colour is highest now?" When the strips are read: "Did you change your mind? What on the strips made you change it?" Colours hard to tell apart? Compare number of bands, height, light or dark. Let the child explain before you read the science page. Link back, if you did it: "How did the cabbage water tell the cups apart?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> What will the black dot do? Pick a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-stays.svg)
☐ stays</div>
<div markdown="1">![](illustrations/guess-brown.svg)
☐ only brown</div>
<div markdown="1">![](illustrations/guess-hides.svg)
☐ changes</div>
</div>

**9–12:** "I think the black dot will ___, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Build it: meet the ink lab

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, eaten or drunk. Pens stay out of mouths. Keep fingers away from eyes. Ink or water in an eye? Rinse it with plenty of clean running water. Rinse for a few minutes. Still hurts? A grown-up calls a doctor. Wipe spills at once: a wet floor is slippery.**

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Put the trough in the washing-up bowl. The fill line is inside it.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Push the two uprights into the sockets at the trough's back. The scale faces you.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Lay the top bar on the table, numbers 1 to 5 facing up.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** With the ruler, draw a pencil start line 15 mm from the bottom end. Every strip gets one, except the mystery note.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Look at an upright. From one small line on the scale to the next is 1 mm.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Find the 0 on the scale. The start line will hang level with it.

</div>
</div>

Ruler line hard for you? A grown-up holds the ruler or draws the line. You say where.

**Check:** the uprights stay up in the bowl. Touch them gently: the frame can tip if bumped.

+++ page build

<style>.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Try it 1: a practice strip

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, eaten or drunk. Pens stay out of mouths. Keep fingers away from eyes. Ink or water in an eye? Rinse it with plenty of clean running water. Rinse for a few minutes. Still hurts? A grown-up calls a doctor. Wipe spills at once: a wet floor is slippery.**

Tiny dot, stiff clip or top bar hard for you? A grown-up does it. You choose and say where.

The frame can tip if bumped. Clip strips on with the top bar off.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7. Try it:** with pen A, dot the very bottom end of one strip.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Push the strip's top end into a clip's jaws, up to the stop.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** In your hand, push the clip onto place 1. Use the notch without the arrow.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** With a grown-up, pour the water into the trough, up to the fill line.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** A grown-up holds both uprights. Lower the top bar onto their tips.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Watch the dot for 1 minute. What happens to it?

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** A grown-up holds both uprights. Lift the top bar and strip onto kitchen roll.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Pull the practice strip out of its clip.

</div>
</div>

A small dot is about 3 mm across: 3 small steps on the scale. Pause here? Pour the water down the sink. Next time, pour new water in, up to the fill line. Then do step 15.

::: grown-up What to expect (grown-up only, upside down)
<div class="upside" markdown="1">

**Practice dot:** most of it washes into the water; a faint smear may climb. **Steps 15 to 22:** on kitchen roll the wet edge climbs about 60 to 95 mm in 15 minutes; the clip hides the strip above 95 mm. Washable black and brown felt-tips usually split into two to four bands (often blue, purple or pink, and yellow); two blacks of different makes usually give different patterns. Some inks barely split, and permanent pens do not move: real results.

</div>
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.box.fix li{line-height:1.35}.g3 figure.fig,.g4 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.page.build table{font-size:11.3pt}</style>

## Try it 2: the pen strips

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, eaten or drunk. Pens stay out of mouths. Keep fingers away from eyes. Ink or water in an eye? Rinse it with plenty of clean running water. Rinse for a few minutes. Still hurts? A grown-up calls a doctor. Wipe spills at once: a wet floor is slippery.**

Dot, clip, top bar or wet-edge mark hard for you? A grown-up does it. You say where.

The frame can tip if bumped. Lift the top bar off before you touch a strip. **Fair test:** same paper, same water, same start line, same time for every strip.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Choose one more washable pen: will it change? Dot all 4 start lines.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** In pencil, mark A, B, Br. Draw a star on yours, ? on the note.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Push each strip into a clip, up to the stop. The mystery note too.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** Clip onto the bar from place 1: star, A, B, Br, note.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** A grown-up holds both uprights. Lower the top bar onto their tips.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Watch for 15 minutes. Hands off the strips. Which colour is highest?

</div>
<div markdown="1">

![](illustrations/step-21.svg)

**21.** At 15 minutes, a grown-up holds both uprights. Lift the bar onto kitchen roll.

</div>
<div markdown="1">

![](illustrations/step-22.svg)

**22.** At once, pencil a mark at the top of each wet edge.

</div>
</div>

::: fix If it doesn't work
- **A dot washes into the water?** The water is above the start line. Lift the top bar off. A grown-up pours some out, down to the fill line. Use a new strip; a grown-up cuts one if none is left.
- **The water does not climb?** Lift the top bar off. Hang its clip on the lower notch (arrow).
- **Wet edge nearly at a clip before 15 minutes?** Lift the top bar off now. Mark every strip.
- **The frame tips, or the top bar does not sit?** A grown-up stands it up, wipes the spill and refills to the fill line. Guide one slot on, then the other. A dot got wet? Use a new strip.
- **A and B look the same?** They may hold the same ink: a real result. Swap one pen, another day.
- **Colours blurry and wide?** The dot was too big. Make a small dot, let it dry, dot again.
- **Nothing moves at all?** It may be a permanent pen: a real result. Try a washable pen.
- **A strip crumples at the jaws?** A grown-up presses its top end flat first.
- **A strip slips out of its clip?** Lift the top bar off. A grown-up wraps a little tape round its top end.
- **The wet edge climbs crooked?** Lift the top bar off. Re-clip it so it hangs free.
- **The trough leaks or a part cracks?** Stop. A grown-up puts the water away. A new one is printed before the next session.
:::

+++ page build

<style>.page.build .bandtab table{width:100%;table-layout:fixed}.bandtab th:first-child{width:50mm}.ans{border-bottom:0.3mm solid #59636e;padding-bottom:5mm!important}.page.build .nine-twelve td{padding-top:0;padding-bottom:0}.bandtab tbody tr:first-child td{height:9mm}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}.page.build .box.grown-up{column-count:1}.page.build .nine-twelve p{margin:0 0 1.6mm}.page.build td,.page.build th{padding-top:0.3mm;padding-bottom:0.3mm}.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.box.fix li{line-height:1.35}.page.build table{font-size:11.3pt}</style>

## What did you find?

<span class="reader">grown-up reads</span> Tick your guess, then what the black dot did. Like your guess?

<span class="reader">grown-up reads</span> A band is one stripe of one colour. Which strip looks most like the mystery note? Say it or write it. Colours hard to tell apart? Count the bands. How high is each one? Light or dark? "Not sure" is fine.

![](illustrations/find-rows.svg){.strip}

<div class="bandtab" markdown="1">

| strip | A | B | brown | my pen | note |
|---|---|---|---|---|---|
| **bands I see** |  |  |  |  |  |
| **looks like the note?** ✓ / ✗ |  |  |  |  | – |

</div>

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** With the ruler, measure from the start line, in mm. Measure to your wet-edge mark. Measure to the middle of the highest band and of the lowest band. Work out band ÷ wet edge. Round to two places.

**Mira's red pen:** wet edge 80 mm, band 60 mm. 60 ÷ 80 = 0.75. One ink on one paper gives about the same numbers.

| strip | wet edge mm | highest band mm | ÷ wet edge | lowest band mm | ÷ wet edge |
|---|---|---|---|---|---|
| A | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| B | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| brown | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| my pen | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| note | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

**Mira's example, another puzzle.** Claim: cup 2 is sour. Evidence: it turned pink, like the lemon cup. Reasoning: sour liquids turn cabbage water pink.

Your turn. Say it or write it.

<p class="ans"><b>Claim:</b> which pen's ink is on the mystery note?</p>

<p class="ans"><b>Evidence:</b> compare the note's row with rows A and B. Which numbers are closest? Close counts: measuring is never exact.</p>

<p class="ans"><b>Reasoning:</b> why does a close match point to one of your two pens?</p>

</div>

::: grown-up Grown-up's hidden slip
Your child has chosen a pen? Now read out the hidden slip. Did the strips tell?

:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
![](illustrations/contrast-strip.svg){.strip}

<span class="reader">grown-up reads</span> Black ink that washes off is often a mix of colours. Water climbs up the paper and takes them up. Some colours climb higher. Point to a high colour on your strip.

**9–12:** Before you read on: say in one sentence why strip A and strip B differ. Each dye dissolves in the water. Dyes that stick less to the paper travel farther with the water, so the mix separates into bands. On the same paper, divide band distance by wet-edge distance. Measure both from the start line. For one dye, that number stays about the same. With cabbage water, you compared a mystery cup with cups you knew. Here you compare a mystery strip with pens you know. A match shows the same ink, not which pen: two pens can hold the same ink.
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

::: stamp Best wrong guesses
<span class="reader">grown-up reads</span> Teo: "black stays black". Mira: "only the brown pen changes". The strips showed it: black can hide other colours.
:::

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish .box.grown-up{column-count:1}.page.finish .bubbles{grid-template-columns:1fr 1fr}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Find circle 27 on your map. Draw your strips inside it, each band in its place. Colour Coil's trail to circle 28. **9–12:** you may write one band ÷ wet edge number beside them.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> **Show someone.** Show your strips to someone. Can they guess which pen made the note? **9–12:** another day, make a mystery strip for them (a grown-up cuts the strip). Explain your band ÷ wet edge number.

::: grown-up Try this too (another day, never essential; 20 min)
**Set-up:** the frame on the trough, the trough flat in the washing-up bowl. A grown-up cuts 3 new strips, 20 × 120 mm; the child does not use the scissors. Draw a pencil start line 15 mm from the bottom end of each.

**Only water is used:** about 50 ml of tap water, poured to the fill line. No alcohol, no nail-varnish remover, no other liquid.

**A grown-up stays with you. Nothing is tasted, eaten or drunk. Pens stay out of mouths. Keep fingers away from eyes. Ink or water in an eye? Rinse it with plenty of clean running water. Rinse for a few minutes. Still hurts? A grown-up calls a doctor. Wipe spills at once: a wet floor is slippery.** Ruler line, tiny dot, clip, top bar or wet-edge mark hard for you? A grown-up does it. You choose.

The frame can tip if bumped. Clip strips onto the top bar in your hand, then lower it on. Lift the bar off before you touch a strip. A grown-up holds both uprights each time.

**Clips:** press the strip's top end flat and push it into the jaws, up to the stop. Snap each clip onto the top bar in the hand, never on the standing frame; fingers off the jaws.

**Check before every session:** the trough's walls and floor, the uprights, the top bar and every clip's jaws and the small hooks that hold it on the bar. A cracked or snapped-off piece: bin it straight away. **Stop if** the trough leaks, a clip or part cracks, or water gets in an eye: put the water away, and rinse the eye with plenty of clean running water for a few minutes; if it still hurts, call a doctor. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped clip arm, straight away, and store the clips and the pens out of reach, in a closed box on a high shelf. Pen caps are a choking hazard: cap the pens.

**Clean-up, straight after:** pour the water down the sink. Rinse the trough, the yoghurt pot and the washing-up bowl. Dry the strips flat. Wash hands.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> Choose another washable pen you have. Guess first: will it change? One small dot on the start line. Watch for 15 minutes.

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the pen or the paper; never the liquid. Keep everything else the same. Run it next to pen A and compare the bands.

</div>
</div>

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:22mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}</style>

<div class="half-title">Hidden colours in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-rain.svg)

**Rain on a letter.** Rain can make ink on paper run. The words go fuzzy.

</div>
<div markdown="1">

![](illustrations/life-green.svg)

**Green felt-tips.** Many green pens are blue and yellow mixed together.

</div>
<div markdown="1">

![](illustrations/life-filter.svg)

**Coffee filter.** A wet coffee filter can split a pen dot.

</div>
<div markdown="1">

![](illustrations/life-detective.svg)

**Detectives.** Experts compare inks. Could this pen have written the note?

</div>
</div>
</div>

<div class="half-title">Finish the strips</div>

<span class="reader">grown-up reads</span> Draw the bands each pen made for you. Colour each band the colour you saw. **9–12:** write the band ÷ wet edge number beside one band.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
