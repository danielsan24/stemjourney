---
exp_id: BI-1
title: "A Drop that Magnifies"
band: [6-8, 9-12]
adventure: 26      # the station ordinal (cover 'Adventure 26', map circle 26)
tier: core
difficulty: 1
session_minutes: {6-8: 35, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py BI-1); words from content/BI-1/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (a phone, one drop on the camera dot, the dark screen, Rosa's jars), Explorer's Question, facts"
  2: "What you need: who's who, the six parts from the CAD, Needed / Nice to have / Sizes; Grown-up check (printing, test fit, sample frames, phone check)"
  3: "Grown-up check, continued (plan and times, session day, water and the phone, who does what, check, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Signora Rosa's unlabelled jars, nobody tastes, just white dots, the camera dot)"
  5: "comic part 1, panels 5-8 (salt grains are little boxes, the drop on the lid, the grating-glasses recall, the drop stick)"
  6: "comic part 1, panels 9-12 (guesses first, three guesses) + Guess first! (three picture cards)"
  7: "Set it up, steps 1-7"
  8: "Try it 1: the drop from end 1, steps 8-12 + the stripe gap + your guess cards"
  9: "Try it 2: the drop from end 2, steps 13-21 + If it doesn't work"
  10: "What did you find? (table) + 9-12 Logbook + Your choice + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (all blurry, slowly, end 2 bigger, rounder)"
  12: "comic part 2, panels 17-20 (keep the guess, jar 2 is salt, the Next Pull)"
  13: "Well done + mark the map (circle 26, trail to 27); The science of the drop; Show someone; Close-up in everyday life (4 tiles)"
  14: "Find and count (activity C) + Try this too (another day)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-BI-1)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "microscope (the cover: a drop on the phone's camera dot)", prior: "looking through a magnifier", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "labels, salt, sugar (panel 1, the jars), camera dot (panel 4, circled), little boxes (panel 5, the drawn cube), drop (panel 6, drawn on the lid), drop stick, end 1, end 2 (panel 8, the CAD stick with its dots), guess (panels 10-12, cards held up)", prior: "the grating glasses and white light (panel 7 recall)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child picks a card", new_words: "the same (the card with an equals sign)", prior: "the children's cards in panel 12", task: "pick one picture; say why"}
  - {block: "Steps and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "stage, focus slider, frame 1, frame 2, stripe frame (parts picture p2 and step pictures 5-7, 10-11), selfie camera (step 1 picture), sharp (step 9), stripe gap (the stripe-gap picture p8), fair test (p9, said in words)", prior: "the drop stick in the comic (panel 8)", task: "drop, look, slide, read a number"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full), table (drawn empty)", prior: "the guess cards p6 and p8", task: "tick the guess again, draw the salt"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "times bigger (defined in the first line), claim, evidence, reasoning (each its own line)", prior: "the stripe gaps written on pages 8 and 9", task: "copy two numbers, divide, write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "blurry (panel 13, the grey screen), rounder (panel 16), best wrong guess (panel 18)", prior: "the child's own screen", task: "follow the pictures; compare with own result"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 26 (the map picture and the worked example), lens (9-12 science, with the drop drawn)", prior: "the child's own table", task: "draw in circle 26; read the science; show someone"}
  - {block: "Everyday life p13, Find and count and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "raindrops (tile), reading glasses (tile)", prior: "the drop on the camera dot", task: "listen and talk; find and count; choose a Try this too"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-end1.svg, illustrations/card-same.svg, illustrations/card-end2.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/step-11.svg, illustrations/step-12.svg, illustrations/stripe-gap.svg, illustrations/cards-strip.svg,
  illustrations/step-14.svg, illustrations/step-15.svg, illustrations/step-16.svg, illustrations/step-17.svg,
  illustrations/step-18.svg, illustrations/step-19.svg, illustrations/step-20.svg, illustrations/step-21.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/contrast-drops.svg,
  illustrations/life-glasses.svg, illustrations/life-rain.svg, illustrations/life-cup.svg, illustrations/life-otoscope.svg,
  illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py BI-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 14, "p4 6-8": 54, "p5 6-8": 57, "p6 6-8": 47, "p6 9-12": 12, "p8 9-12": 27, "p10 6-8": 52, "p10 9-12": 98, "p11 6-8": 50, "p12 6-8": 60, "p13 6-8": 42, "p13 9-12": 120, "p14 6-8": 35, "p14 9-12": 52}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 4.8, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 464, "sentences": 28, "max_sentence": 83, "fk": 6.2, "note": "adult helper"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 686, "sentences": 45, "max_sentence": 40, "fk": 5.5, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 54, "sentences": 10, "max_sentence": 12, "fk": 2.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 57, "sentences": 10, "max_sentence": 9, "fk": 2.6, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 47, "sentences": 13, "max_sentence": 7, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 19, "sentences": 6, "max_sentence": 5, "fk": -1.3, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 2.9, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 203, "sentences": 21, "max_sentence": 30, "fk": 3.1, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "6-8", "words": 29, "sentences": 4, "max_sentence": 11, "fk": 1.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 8, "block": "Try it steps", "band": "9-12", "words": 27, "sentences": 3, "max_sentence": 12, "fk": 4.1, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 177, "sentences": 17, "max_sentence": 30, "fk": 2.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 188, "sentences": 20, "max_sentence": 34, "fk": 2.9, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 232, "sentences": 25, "max_sentence": 30, "fk": 2.6, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 52, "sentences": 8, "max_sentence": 12, "fk": 0.1, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 97, "sentences": 13, "max_sentence": 18, "fk": 3.9, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "page text", "band": "9-12", "words": 1, "sentences": 1, "max_sentence": 1, "fk": 8.4, "note": "page text"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 69, "sentences": 7, "max_sentence": 17, "fk": 5.2, "note": "adult helper"}
    - {"page": 10, "block": "If it doesn't work", "band": "gu-reads", "words": 154, "sentences": 13, "max_sentence": 34, "fk": 3.6, "note": "adult helper, reading it with the child"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 50, "sentences": 13, "max_sentence": 8, "fk": -0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 13, "max_sentence": 9, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 29, "sentences": 5, "max_sentence": 8, "fk": 0.9, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 19, "sentences": 2, "max_sentence": 10, "fk": 4.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Everyday life tiles", "band": "6-8", "words": 42, "sentences": 8, "max_sentence": 10, "fk": 2.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 23, "sentences": 4, "max_sentence": 12, "fk": -0.0, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 4.0, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 104, "sentences": 11, "max_sentence": 14, "fk": 2.1, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 6.3, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 35, "sentences": 7, "max_sentence": 11, "fk": 0.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 28, "sentences": 4, "max_sentence": 10, "fk": 1.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 52, "sentences": 6, "max_sentence": 18, "fk": 3.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 220, "sentences": 16, "max_sentence": 34, "fk": 4.5, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 26 · The Kitchen Lab · BI-1 Biology</p>

# A Drop that Magnifies

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can one drop of water turn a phone into a microscope?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom figure.fig{margin:0 0 1mm}.page.bom figure.fig svg{max-height:none}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

::: grown-up Grown-up check
**Needed:** a smartphone with a front (selfie) camera; with its case 62 to 85 mm wide (the phone check below tells you if it fits) · water, a little in a yoghurt pot · kitchen salt and granulated sugar, a pinch of each · cling film, 4 pieces about 8 × 5 cm (a grown-up cuts them on the box's cutter edge; it is sharp) · tape · paper, 4 sheets of kitchen paper (under the phone, and for wiping) · 9–12: a ruler with millimetre marks.

**Nice to have:** a pencil (write it or say it) · journey map, A3 or 2 × A4 (mark circle 26) · coloured pencils or markers (map and page 14) · a torn edge of paper or a piece of string (a sample you choose) · a second yoghurt pot (keep the parts).

**Sizes:** the focus slider comes as the normal part and the S slider (a little thinner). Print the normal one first; the test fit below tells you if you need the S slider.

**The day before: printing is a grown-up job. Print in a ventilated room; children stay away from the running printer.** Print files: `dist/print/BI-1/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. **Clear the prints:** peel off loose strings with your fingers only, never a blade.

**Test fit (2 min), right after printing,** so a reprint is done before session day. Push the focus slider into the empty stage, all the way (from the phone's bottom end, letter M up), and lay a frame on it. Then pull the slider out and push it back in: it moves with one finger and the frame goes down and up. Too tight: print the S slider from `fit_variants.3mf`. Too loose: stick one strip of tape on the underside of the slider. **A new part is printed before the next session, never during it.**

**Sample frames (10 min), the day before.** Stretch one piece of cling film over the window of frame 1 on the boss side, the side without the dot, and tape it down. Put a pinch of salt in the middle. Lay a second piece on top and tape it down all round: the grains are sealed in. Do the same with sugar on frame 2 (boss side, no dots). The stripe frame needs no film. **Nothing is eaten or drunk after use in an experiment: nobody tastes the salt or the sugar.**

**Phone check (2 min), the day before.** Open the camera and switch to the front (selfie) camera. Lay the stage across the top of the phone, the rails towards the phone's bottom end: both feet sit on the phone and the camera dot shows inside the window. With the stage on, the picture still shows on the screen below it. If it does not, use another phone.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Plan.** Essential: up to page 13. Another day: page 14 and Try this too (never essential). Pause? After step 12 (wipe the phone dry; the frames go in the pot). To go on: phone unplugged, selfie camera on, flat on kitchen paper; start at step 15; at step 17 push the focus slider in, all the way, lay the stripe frame on it, then lay the stage on. **Times:** print a day ahead, about 1.3 h, about 41 g (model estimates); test fit 2 min; sample frames 10 min; phone check 2 min; session 35 min (6–8) or 50 min (9–12); clean-up 3 min.

**Session day (2 min).** The kitchen table by a bright window. **Unplug the phone from its charger; it is never charged during the session.** Lay the phone flat, screen up, on a sheet of kitchen paper. Set the screen not to lock for the session. Pour a little water into a yoghurt pot. The pot stands at the far side of the kitchen paper, a hand's width from the phone, never between the child and the phone. Nobody drinks the water or puts the drop stick in their mouth. Everyone washes their hands before you start.

**Water and the phone. Stay with your child for the whole session: a grown-up is with the child at every step. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery.** Never pour from the pot near the phone.

**You do:** print, make the sample frames, set up the phone, and wipe the drop away between drops. **The child does:** places each drop, lays the stage and the frames on, moves the focus slider, looks, compares and records. **A child who cannot hold the drop stick steady** or move the focus slider: you do that part while the child says "stop" when it is sharp and tells you what they see.

**Check before every session:** the drop stick (most of all its thin end, end 2), the focus slider, the stage and the frames. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the drop stick, the stage, the focus slider or a frame cracks, or water runs towards the edge of the phone: wipe the phone dry and put the parts away. A snapped tip goes in the bin straight away. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin a snapped tip of the drop stick straight away; keep the drop stick, the frames and the pot of water out of their reach. Every printed part is at least 30 mm long (the smallest, a frame, is about 65 × 32 mm; model).

**In the story,** the children put one drop at a time on the camera dot, nobody tastes the grains, and only Signora Rosa holds her glass jars: at home too, a grown-up handles any glass jar.

**Clean-up (3 min):** wipe the phone dry with kitchen paper; pour the water down the sink and rinse the yoghurt pot; the cling film of frames 1 and 2 goes in the bin. Everyone washes their hands. Keep the stage, the slider, the drop stick and the stripe frame in the pot: they come back in a later booklet.

**Ask, don't tell.** Let the child place the drops and guess; don't take over. At the guess, ask: "Why do you think so?" When the screen is all blurry, let it surprise them; then give the smallest hint: "What could the slider do?" After both drops, let the child explain first, before you read page 13. Ask: "Did anything you saw change your guess? What?" If they want to try a different drop or sample, let them: there is more than one way to look. Link back once: "What did the grating glasses do to white light?" Next day, ask: "Which drop made things look bigger?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Pick a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-end1.svg)
☐ **A** end 1</div>
<div markdown="1">![](illustrations/card-same.svg)
☐ **B** the same</div>
<div markdown="1">![](illustrations/card-end2.svg)
☐ **C** end 2</div>
</div>

**9–12:** "I think end ___ (or the same) will make things look bigger, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:4mm 7mm}.g3 figure.fig{margin:0 0 .6mm}.g3 figure.fig svg{max-height:none}</style>

## Build it: set it up

<span class="reader">grown-up reads</span> Wash your hands first. **The phone is unplugged from its charger.** **A grown-up stays with you for the whole session. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery. Never pour from the pot near the phone.** Nobody tastes the salt or the sugar. A child who cannot hold the drop stick steady or move the focus slider: the grown-up does it while you say where, and say "stop" when it is sharp. A stiff push? Ask a grown-up.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Open the phone's camera on the front (selfie) camera.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Find the camera dot at the top of the phone.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Dip end 1 (one dot) of the drop stick into the water.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Touch the drop onto the camera dot. One drop only.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Lay the stage across the phone, feet down. The rails point to the phone's bottom end. The dot shows in the window.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Push the focus slider into the stage, all the way. It goes in from the phone's bottom end, letter M up.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Lay frame 1 (salt) on the slider in the stage, dots up, film side down.

</div>
</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3b{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3b figure.fig{margin:0 0 .4mm}.g3b figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 0.5mm}figure.strip svg{max-height:none}</style>

## Try it 1: the drop from end 1

<span class="reader">grown-up reads</span> **A grown-up stays with you for the whole session. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery. Never pour from the pot near the phone.** Nobody tastes the salt or the sugar. A child who cannot hold the drop stick steady or move the focus slider: the grown-up does it while you say where, and say "stop" when it is sharp. A stiff push? Ask a grown-up.

<div class="g3b" markdown="1">
<div markdown="1">

![](illustrations/step-8.svg)

**8. Try it:** look at the screen. What do you see?

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Pull the focus slider out slowly, a little at a time. Stop when the grains are sharp.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Swap frame 1 for frame 2 (sugar), fingers on the ends only. What do you see?

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Swap frame 2 for the stripe frame.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Read the stripe gap (write it or say it), 9–12 three times: end 1 ___ mm.

</div>
<div markdown="1">

![](illustrations/stripe-gap.svg)

**Stripe gap** = on the screen, from the middle of one dark stripe to the middle of the next. 9–12: hold the ruler flat on the screen and read it in millimetres. Read it three times. Between readings, pull the slider out and back, then sharpen again. 6–8: say "small", "middle" or "big".

</div>
</div>

**Your guess card:** hold it up again before the next drop. Which drop makes things look bigger? End 1, end 2 or the same?

![](illustrations/cards-strip.svg){.strip}

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.2mm 4mm}.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Try it 2: the drop from end 2

<span class="reader">grown-up reads</span> **A grown-up stays with you for the whole session. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery. Never pour from the pot near the phone.** A child who cannot hold the drop stick steady or move the focus slider: the grown-up does it while you say where, and say "stop" when it is sharp. A stiff push? Ask a grown-up.

**Fair test:** the same phone, the same frames, the same window light. Only the drop changes.

**13.** Lift the stage off onto the kitchen paper with both hands, frame and slider in it.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-14.svg)

**14.** A grown-up wipes the drop away with kitchen paper. Your hands stay off the phone.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Dip end 2 (two dots) of the drop stick into the water.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Touch the drop onto the camera dot. One drop only.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Lay the stage back the same way round, rails to the bottom end. The dot shows in the window.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** Pull the focus slider out slowly, a little at a time. Stop when the stripes are sharp.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** Read the stripe gap (write it or say it), 9–12 three times: end 2 ___ mm.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Swap the stripe frame for frame 1 (salt). What do you see?

</div>
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Swap frame 1 for frame 2 (sugar). What do you see?

</div>
</div>

::: fix If it doesn't work
- **All blurry?** Move the focus slider slowly, a little at a time, both ways.
- **The screen shows the ceiling?** The drop is not on the camera dot. A grown-up wipes it; put a new drop on the dot.
- **Water touched the film?** Lift the frame out. A grown-up will wipe the drop and the film with kitchen paper; start with a new drop.
- **Too dark?** Move nearer the window.
- **Picture hidden under the slider?** Look between the rails, above or below its end.
- **Letters or grains look reversed?** That is the selfie camera's mirror: it does not change the size.
- **The slider sticks?** Ask a grown-up: a new part (the S slider) is printed before the next session.
- **A part cracks, or water runs towards the edge of the phone?** **Stop if** the drop stick, the stage, the focus slider or a frame cracks, or water runs towards the edge of the phone: a grown-up wipes the phone dry; put the parts away. A snapped tip goes in the bin straight away. A new part is printed before the next session, never during it.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1mm 0 0.6mm}.page.build p{margin:0 0 0.8mm;line-height:1.35}.page.build table,.page.build td,.page.build th{font-size:11.3pt}.page.build table{width:100%}.page.build td{height:13mm}.page.build .nine-twelve p{margin:0 0 5mm}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess: end 1, end 2 or the same? Tick it again. Which drop made the salt look bigger? Was your guess right? Not sure yet is a real answer. Tell a grown-up what you saw.

| drop | my guess | the salt (draw it) | stripe gap mm (9–12: middle) | ✓ ✗ |
|---|---|---|---|---|
| **end 1** ● | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **end 2** ●● | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

☐ not sure yet

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Times bigger = the stripe gap on the screen ÷ 1 mm (the stripes are printed 1 mm apart). Repeated trials: read each stripe gap three times. Pull the slider out and back between readings. Put them in order and use the middle one. End 1: ___ ___ ___ mm, middle ___. End 2: ___ ___ ___ mm, middle ___. Times bigger (middle values): end 1 ___, end 2 ___.

**Claim:** What did you see? Which drop made things look bigger? ___

**Evidence:** Compare the two numbers in your stripe gap column. ___

**Reasoning:** How were the two drops different to look at? Why could that matter? ___

</div>

::: fix Your choice
Choose a sample: a torn paper edge or a string. Choose the drop: end 1 or end 2. Guess first: big or small? Lay it on the stripe frame in the stage, over the drop. Pull the focus slider out slowly until it is sharp. What does it look like? **A grown-up stays with you for the whole session. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery. Never pour from the pot near the phone.** **Stop if** the drop stick, the stage, the focus slider or a frame cracks, or water runs towards the edge of the phone: a grown-up wipes the phone dry; put the parts away. A snapped tip goes in the bin straight away. A new part is printed before the next session, never during it.
:::

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. Stripe gap with end 1: about 5 to 10 mm. With end 2: about 12 to 26 mm, usually 2 to 3 times the end 1 gap. With end 2 the slider sits further out (the frame lower). Salt grains look like little clear boxes; sugar grains look like broken chunks. Your phone gives its own numbers.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1mm}figure.strip svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 26 on your map. Draw a small round drop on a line. Draw a big salt box above it. Colour Coil's trail to circle 27. **9–12:** you may add "smaller drop = bigger picture".
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the drop
![](illustrations/contrast-drops.svg){.strip}

<span class="reader">grown-up reads</span> A round **drop** of water makes small things look **bigger**. A smaller, **rounder** drop makes them look bigger still.

**9–12:** Before you read on, say which drop made the bigger picture on your phone. Why do you think so? Does this say the same? What would you add? Light changes direction where it goes from air into the water and out again. A curved drop bends the light like a lens. The small drop's top is more curved, so it bends the light more. The picture is bigger, and you see a smaller patch. The frame must sit closer to the drop to be sharp. A bigger drop does not give a bigger picture. Its top is flatter, so it bends the light less.
:::

<span class="reader">grown-up reads</span> **Show someone.** Show your table and drawings to a grown-up or a friend. Let them guess first: which end? Then tell them. **9–12:** explain why the smaller drop makes the bigger picture.

<style>.page.finish .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.finish .tile{padding:1.2mm 1.6mm}.page.finish .tile p{margin:0;line-height:1.35}.page.finish .tile figure.fig{margin:0}.page.finish .tile figure.fig svg{max-height:18mm}.page.finish .half-title{margin-top:1.5mm;margin-bottom:0.6mm}</style>

<div class="half-title">Close-up in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-glasses.svg)

**Reading glasses.** Curved glass makes small letters look bigger.

</div>
<div markdown="1">

![](illustrations/life-rain.svg)

**Raindrops.** A round drop on a window shows a tiny picture.

</div>
<div markdown="1">

![](illustrations/life-cup.svg)

**A clear cup of water.** A spoon in it looks bent.

</div>
<div markdown="1">

![](illustrations/life-otoscope.svg)

**An otoscope.** A doctor looks into an ear through its lens.

</div>
</div>
</div>

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:15mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}.page.life .box.grown-up{column-count:1}.page.life .bubbles{grid-template-columns:1fr 1fr}.flip{display:inline-block;transform:rotate(180deg);font-size:11pt}</style>

<div class="half-title">Find and count</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> Find the tiny things in the picture. Count each kind. One thing = one ant, one seed or one tiny letter. Ants ___ Seeds ___ Letters ___ Colour each one you find.

</div>

![](illustrations/activity.svg){.comic}

::: grown-up Try this too (another day, never essential; 10 min)
**Set-up:** the phone flat on kitchen paper, the stage, the focus slider, the stripe frame, the drop stick, the yoghurt pot of water. **Unplug the phone from its charger.** Everyone washes their hands.

**A grown-up stays with you for the whole session. One drop at a time, only on the camera dot, never near the charging port, the speaker or the buttons. Wipe spills at once; water on the floor makes it slippery. Never pour from the pot near the phone.** The grown-up wipes the drop away between drops. A child who cannot hold the drop stick steady or move the focus slider: the grown-up does it while you say where, and say "stop" when it is sharp. A stiff push? Ask a grown-up.

**Stop if** the drop stick, the stage, the focus slider or a frame cracks, or water runs towards the edge of the phone: a grown-up wipes the phone dry; put the parts away. A snapped tip goes in the bin straight away. A new part is printed before the next session, never during it. **Clean-up:** wipe the phone dry; pour the water down the sink; everyone washes their hands; the parts go in the pot. **Find and count, answers for the grown-up:** 3 ants, 5 seeds, 4 letters.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> You choose the end, 1 or 2. And the sample: frame 1, frame 2 or the stripe frame. Guess first. Make it sharp. Is the picture bigger or smaller?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the drop or the sample: a torn paper edge, a string, or frame 1 or 2. Never the phone. Nothing living, nothing from outdoors, nothing to eat. Keep everything else the same. Read the stripe gap before and after, and compare.

</div>
</div>

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
