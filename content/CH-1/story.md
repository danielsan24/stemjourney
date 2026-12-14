---
exp_id: CH-1
title: "Cabbage Colour Detective"
band: [6-8, 9-12]
adventure: 25      # the station ordinal (cover 'Adventure 25', map circle 25)
tier: core
difficulty: 1
session_minutes: {6-8: 30, 9-12: 40}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py CH-1); words from content/CH-1/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the empty drop plate in the bowl, the purple jug, cups 1, 2, 3), Explorer's Question, facts"
  2: "What you need: who's who, the drop plate from the CAD, Needed / Nice to have / Sizes; Grown-up check (plan, printing, clear the print, check the plate, cabbage water)"
  3: "Grown-up check, continued (liquids, set-up and mystery pots, supervision, tasting, eyes, syringes, fizz, spills, check, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (Pia's kitchen lab, Signora Rosa's three cups, nobody tastes)"
  5: "comic part 1, panels 5-8 (cabbage water, row A plan, the syringe recall, everyone ready)"
  6: "comic part 1, panels 9-12 (Guess first, three guesses) + Guess first! (three picture cards)"
  7: "Meet the drop plate, steps 1-6"
  8: "Try it 1: row A, steps 7-13"
  9: "Try it 2: the mystery pots, steps 14-17 + My team card + If it doesn't work"
  10: "What did you find? (tick row) + secret list + 9-12 Logbook + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (the faint well, 5 + 5, pink purple blue, keep it) + Why it works"
  12: "comic part 2, panels 17-20 (the three cups, cups 2 and 3 are sour, Rosa's note, Next Pull) + Best wrong guesses"
  13: "Well done + mark the map (circle 25, trail to 26); Show someone; Try this too (another day)"
  14: "Colours in everyday life (4 tiles) + the colour-key kitchen (activity K)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (three sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-CH-1)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "cabbage water, sour (the cover: the purple jug, cups 1, 2, 3)", prior: "tasting sour things like lemon", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "lab (panel 1), puzzle, detectives (panel 2, the cups drawn), sour (panel 3), cabbage water (panel 5, the purple jug), row A (panel 6, the plate), syringe, drops (panel 7, drawn), guess (panels 10-12, cards held up)", prior: "lifting water with a syringe (panel 7 recall caption)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child ticks a card", new_words: "dots, plain, stripes (the three well pictures)", prior: "the children's cards in panels 10-12", task: "tick one picture; say why"}
  - {block: "Steps and Try it p7-p9", reader: "grown-up reads aloud; the child does", new_words: "drop plate, well, row, pot V, B, W (parts picture p2 and step pictures 1-2), syringe C (step 3 picture), one drop (step 4 picture), rinse (step 5 picture), 5 + 5 (step 6 picture), 1 ml line (step 7 picture), team card (step 14 picture)", prior: "the plate in the comic (panel 6)", task: "drip, count, look, write"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure (said in full), secret list (the grown-up reads it)", prior: "the guess pictures (same drawings), the team card on page 9", task: "tick the guess again, listen"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "ranking line (the empty line with A1 and A3 at its ends), claim, evidence, reasoning (each its own line)", prior: "the team card", task: "write a line and three short answers"}
  - {block: "comic p11-p12 and Why it works", reader: "6-8 read-aloud; 9-12 alone", new_words: "faint (panel 13 and the contrast picture), evidence (panel 16), acid, base (9-12 block only, with vinegar and baking soda as examples)", prior: "the child's own plate", task: "follow the pictures; compare with own plate"}
  - {block: "Well done, Show someone, Try this too p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 25 (the map picture and the worked example)", prior: "the child's own row A", task: "draw in circle 25; show someone; choose a Try this too"}
  - {block: "Everyday life and the colour-key kitchen p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "hydrangea (its tile picture), muffins (tile picture), colour key (the key in the picture)", prior: "row A", task: "listen and talk; colour the scene"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-pink.svg, illustrations/guess-purple.svg, illustrations/guess-blue.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg,
  illustrations/step-16.svg, illustrations/step-17.svg, illustrations/find-rows.svg, illustrations/ranking.svg,
  illustrations/comic-4.svg, illustrations/contrast-colours.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg,
  illustrations/life-tea.svg, illustrations/life-hydrangea.svg, illustrations/life-cabbage.svg, illustrations/life-muffin.svg,
  illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py CH-1 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 13, "p4 6-8": 40, "p5 6-8": 57, "p6 6-8": 5, "p6 9-12": 9, "p10 6-8": 55, "p10 9-12": 101, "p11 6-8": 45, "p11 9-12": 73, "p12 6-8": 49, "p13 6-8": 47, "p13 9-12": 51, "p14 6-8": 21, "p14 9-12": 9}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 3.7, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 527, "sentences": 32, "max_sentence": 111, "fk": 7.2, "note": "adult helper"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 774, "sentences": 54, "max_sentence": 46, "fk": 5.4, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 40, "sentences": 9, "max_sentence": 8, "fk": 2.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 57, "sentences": 10, "max_sentence": 11, "fk": 3.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 5, "sentences": 2, "max_sentence": 4, "fk": -2.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 24, "sentences": 7, "max_sentence": 8, "fk": -0.5, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 3.7, "note": "grown-up reads the 6-8 lines; the child ticks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 206, "sentences": 25, "max_sentence": 29, "fk": 2.1, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 171, "sentences": 22, "max_sentence": 29, "fk": 2.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 174, "sentences": 22, "max_sentence": 19, "fk": 2.9, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 207, "sentences": 25, "max_sentence": 29, "fk": 2.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 55, "sentences": 9, "max_sentence": 11, "fk": 2.0, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 101, "sentences": 13, "max_sentence": 14, "fk": 2.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 76, "sentences": 9, "max_sentence": 14, "fk": 4.3, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 26, "sentences": 11, "max_sentence": 5, "fk": 1.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 19, "sentences": 3, "max_sentence": 8, "fk": 4.3, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 73, "sentences": 8, "max_sentence": 13, "fk": 3.5, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 49, "sentences": 9, "max_sentence": 9, "fk": 2.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 12, "block": "Mark your map", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 6.4, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 21, "sentences": 4, "max_sentence": 8, "fk": 2.2, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 32, "sentences": 6, "max_sentence": 8, "fk": 0.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 15, "sentences": 3, "max_sentence": 7, "fk": -0.3, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 2.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 34, "sentences": 4, "max_sentence": 10, "fk": 2.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "page text"}
    - {"page": 13, "block": "Grown-up check", "band": "adult", "words": 331, "sentences": 33, "max_sentence": 29, "fk": 4.4, "note": "adult helper"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 48, "sentences": 10, "max_sentence": 9, "fk": 3.0, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 21, "sentences": 3, "max_sentence": 9, "fk": 1.2, "note": "page text"}
    - {"page": 14, "block": "page text", "band": "9-12", "words": 9, "sentences": 2, "max_sentence": 5, "fk": -0.7, "note": "page text"}
---

+++ page cover

<p class="adv">Adventure 25 · The Kitchen Lab · CH-1 Chemistry</p>

# Cabbage Colour Detective

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can purple cabbage water tell us which cups are sour?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom p{margin:0 0 1mm;line-height:1.38}.page.bom .box.grown-up{line-height:1.38}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

::: grown-up Grown-up check
**Needed:** red cabbage, ¼ head · water: warm tap water, about 300 ml, and clean tap water for rinsing · vinegar, white, 5 %, about 20 ml · baking soda, 5 g · needle-free syringes 5 ml, 2 · yoghurt pots (or other small plastic pots, never glass), 9 · a measuring jug · a kitchen scale (grams) · a straw for stirring · paper, 1 sheet (leak test) · a plastic bottle with a cap (never glass) · a plastic washing-up bowl with a flat bottom at least 15 × 12 cm (check: the plate lies flat inside it and does not rock; no bowl that fits? use the dry kitchen sink, plug in) · tape and a marker for labels.

**Mystery liquids (not all needed: the grown-up picks three, the child two; amounts on page 3):** bottled lemon juice, about 10 ml · citric acid, 2 g · kitchen salt · sugar · milk · dish soap · vinegar · baking soda.

**Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 25) · coloured pencils or markers (map and page 14).

**Sizes:** the plate is 120 × 98 × 9 mm, one size only; there is no fit to test. **Top-up:** none (EUR 0).

**Plan.** Essential: up to page 13, except Try this too. Another day: Try this too and page 14 (Try this too is never essential). Pause? After step 6: pots covered with tape, out of reach. **Times:** print a day ahead, about 1.8 h, 58 g (model estimates); cabbage water 40 min the day before; set-up 5 min; session 30 min (6–8) or 40 min (9–12); clean-up 5 min.

**The day before: printing is a grown-up job.** Print in white PLA (or another very light colour), so the colours show. Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/CH-1/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate. **Clear the print:** peel off any brim or loose strings with your fingers only, never a blade. Strings go in the bin.

**Check the plate, right after printing,** so a reprint is done before session day: fill each well with water and stand the plate on a dry sheet of paper for 10 minutes: no wet spot under it, no water between wells. Lay it in the washing-up bowl: it must lie flat and not rock. A leaking or rocking plate: print it again. **A new part is printed before the next session, never during it.**

**The day before: cabbage water (40 min). You tear the cabbage by hand; no tools needed.** Tear ¼ red cabbage into small pieces. Soak them in about 300 ml of warm tap water (never hot: no kettle, no hob, no blender) in the measuring jug for 30 minutes; squeeze the pieces in the water with clean hands now and then. **Check:** the water is dark purple, like grape juice. Pale? Soak longer, or overnight in the fridge. Lift the pieces out with clean hands, pour the purple water into the plastic bottle, cap it, label it "cabbage water, not for drinking" and keep it in the fridge. Compost or bin the cabbage pieces.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Session day: only these kitchen liquids, in these amounts.** Weigh powders on the kitchen scale. Vinegar: white, 5 %, about 20 ml. Baking-soda water: 5 g in 100 ml water; stir with the straw until no powder is left. Lemon: bottled lemon juice, about 10 ml. Citric-acid water: 2 g in 50 ml water. Salt water and sugar water: 5 g in 50 ml water each. Milk: about 10 ml. Dish-soap water: 2 drops of dish soap in 20 ml water. No bleach, no washing soda, no cleaners other than the 2 drops of dish soap.

**Session day, set-up (5 min).** Stand the washing-up bowl on the table; lay the plate flat inside it, the "5 + 5" strip toward the child: row A is at the back, well 1 on the left. Fill and label the yoghurt pots with tape and a marker: "V" vinegar, "B" baking-soda water, "W" clean tap water for rinsing, and "cabbage water" in words on its pot. **Mystery pots:** pour three liquids from the list into pots 1, 2 and 3, and write down, out of sight, which is which. One liquid per pot; never mix two liquids in a pot. The child chooses two more liquids from the list for pots 4 and 5; you pour them. Mark one syringe "C" with tape: it is only for cabbage water.

**While you test: stay with your child for the whole session.** **You do:** print, make the cabbage water and the liquids, fill the pots, and stay with the child, within reach. **The child does:** guesses, drips, counts drops, matches colours and records.

**Nothing in this session is tasted, eaten or drunk, not even the cabbage water.** **Eyes:** keep fingers away from eyes, and wash hands after the session. Vinegar, lemon and citric acid sting eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor.

**Syringes:** never put a syringe in your mouth; never point it at anyone. Hold it tip down over the plate and push slowly. If pushing one drop at a time is hard for your child, you push and the child counts and says "stop".

**Fizz:** vinegar and baking soda fizz together. That is safe in the open plate; never mix them in a closed bottle, syringe or pot with a lid.

**Spills:** everything stays in the washing-up bowl. Wipe spills at once: a wet floor is slippery.

**Check before every session:** the plate's well walls, well floors and edges. A cracked or snapped-off piece: bin it straight away. **Stop if** the plate cracks or leaks, or a drop gets in an eye: put the liquids away, and rinse the eye with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin any broken bit, such as a chipped corner or a piece of a well wall, straight away, and store the plate, the pots and the syringes out of reach, and pour the liquids away straight after the session.

**In the story,** the children never taste a cup, and Signora Rosa stays at the table: at home too, nothing is tasted. A grown-up tears the cabbage by hand; nothing hot is used.

Everything the child handles is bigger than 30 mm: the plate, the pots, the syringes. No coins, beads or beans.

**Clean-up (5 min), straight after the session:** pour every liquid down the sink with the tap running. Rinse the plate, both syringes, the yoghurt pots, the jug, the bottle and the washing-up bowl. Keep the plate, the syringes and the pots with the science kit: it is not for food. Broken bits go in the bin.

**Ask, don't tell.** Let the child drip and match. At the guess, ask: "Why do you think so?" When well A4 looks almost clear, let it surprise them; ask "Which is easier to see, A4 or A2? What was different?" before you help, and start with the smallest hint. At the mystery pots, ask "Which well looks most like the vinegar well?" After the secret list, ask "Which well made you change a guess?" A wrong guess is fine; a result that fits no team (a blue-ish water well) is a real result too. Before you read the science page, let the child explain first. Link back: "What did the syringe teach us about the same push?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! What will the baking-soda well look like? Pick a picture. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-pink.svg)
☐ **A** dots</div>
<div markdown="1">![](illustrations/guess-purple.svg)
☐ **B** plain</div>
<div markdown="1">![](illustrations/guess-blue.svg)
☐ **C** stripes</div>
</div>

**9–12:** "I think the baking-soda well will be ___, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:9mm 7mm}.g3 figure.fig{margin:0 0 2mm}.g3 figure.fig svg{max-height:none}</style>

## Build it: get the drop plate ready

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, not even the cabbage water. Keep fingers away from eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor. Never put a syringe in your mouth or point it at anyone.**

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Turn the plate so the "5 + 5" strip is nearest you. Row A is at the back; well 1 is on the left.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Find the pots: V, B, W, the cabbage water, 1 to 5.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Find syringe C. It is only for cabbage water.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** One drop: suck up a little water from pot W. Hold the syringe tip down over the bowl, not a well. Push slowly until one drop falls.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Rinse: suck up water from pot W. Push it into the bowl. Do it twice.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Read the 5 + 5 on the front strip. 5 drops of liquid, then 5 cabbage-water drops.

</div>
</div>

**Hard to push?** A grown-up pushes. You count and say "stop".

**Check:** the plate lies flat, and you can make one drop.

**Pause here?** Cover the pots with tape (never a pot that fizzes). A grown-up puts them out of reach.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3b{display:grid;grid-template-columns:repeat(3,56mm);gap:3mm 7mm}.g3b figure.fig{margin:0 0 .6mm}.g3b figure.fig svg{max-height:none}</style>

## Try it 1: three wells in row A

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, not even the cabbage water. Keep fingers away from eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor. Never put a syringe in your mouth or point it at anyone.** Hard to push? A grown-up pushes. You count and say "stop".

<div class="g3b" markdown="1">
<div markdown="1">

![](illustrations/step-7.svg)

**7. Try it:** suck 1 ml of water from pot W: the plunger edge on the "1" line.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Push all of it into well A4.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Add 1 drop of cabbage water from syringe C. What do you see?

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Well A1: 5 drops from pot V, then 5 cabbage-water drops. Rinse.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Well A2: 5 drops from pot W, then 5 cabbage-water drops. Rinse.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Well A3: 5 drops from pot B, then 5 cabbage-water drops. Rinse.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Look at A4 and A2. Which is easier to see?

</div>
</div>

**Hard to see the line?** A grown-up sets the plunger; you push.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g4 figure.fig{margin:0 0 .6mm}.g4 figure.fig svg{max-height:none}.page.build table,.page.build td,.page.build th{font-size:11.3pt}.box.fix li{line-height:1.35}</style>

## Try it 2: the mystery pots

<span class="reader">grown-up reads</span> **A grown-up stays with you. Nothing is tasted, not even the cabbage water. Keep fingers away from eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor. Never put a syringe in your mouth or point it at anyone.** Hard to push? A grown-up pushes. You count and say "stop". Wash hands after the session.

**Fair test:** 5 + 5 drops in every well. Rinse the syringe after every liquid. Syringe C: tip above the well, never in it.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Guess first: fill in the "my guess" row of your team card.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Pots 1, 2 and 3 into wells B1, B2 and B3: 5 + 5 each.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Pots 4 and 5 into B4 and C1, 5 + 5 each.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Which well in row A is each most like? Write or say its team.

</div>
</div>

**Between two?** Write both, or write "not sure". A grown-up can write for you. Hard to tell two colours apart? Use the team patterns: dots, plain, stripes. A grown-up says which row A well is closest; you choose.

**My team card** (A1 team, A2 team or A3 team)

| pot | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **my guess** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **looks like** | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **right?** ✓ / ✗ | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |

::: fix If it doesn't work
- **A well is almost clear?** Count again: 5 drops of liquid, then 5 drops of cabbage water, in a new well.
- **All the colours are pale?** A grown-up makes stronger cabbage water another day: less water, longer soak. Today: a grown-up tips the plate out into the sink and rinses it. Start again at row A: 5 drops of liquid, then use 10 drops of cabbage water in every well.
- **Liquid runs into the next well?** Is the plate flat in the bowl? Stop at 5 + 5 drops.
- **A well fizzes?** Vinegar and baking soda met. That is safe in the open plate. Rinse the syringe and use a new well.
- **A well changes colour later?** The syringe was not rinsed. Rinse twice, and use a new well.
- **The plate cracks or leaks?** Stop. A grown-up puts the liquids away. A new one is printed before the next session.
- **No empty well left?** A grown-up tips the plate out into the sink and rinses it; start again at row A.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}figure.strip{margin:0.5mm 0 1.2mm}figure.strip svg{max-height:none}.page.build table,.page.build td,.page.build th{font-size:11.3pt}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.page.build .nine-twelve p{margin:0 0 7mm}</style>

## What did you find?

<span class="reader">grown-up reads</span> Your guess for the baking-soda well: dots, plain or stripes? Tick it again. What happened?

![](illustrations/find-rows.svg){.strip}

<span class="reader">grown-up reads</span> Not sure about a pot? Not sure is a real answer. Try it again in a new well, 5 + 5.

**Grown-up's secret list.** Now read out what was in pots 1, 2 and 3. Did the colour tell?

<div class="nine-twelve" markdown="1">

**9–12 Logbook. Ranking line.** Write the wells in a line, from most like A1 to most like A3.

![](illustrations/ranking.svg){.strip}

**What did you see?** Write it in one sentence. ___

Mira's example, with the milk well: **Claim:** milk is in the A2 team. **Evidence:** its well looks like A2, purple. **Reasoning:** A2 is plain water, so milk acts like water here.

**Claim:** which pots are in the A1 team? ___

**Evidence:** compare the "looks like" row of your team card with row A. ___

**Reasoning:** why does a match with A1 tell you something? ___

Was 5 + 5 fair for every well? How do you know? ___

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Shades vary with the cabbage and the water; the order does not. Vinegar, lemon and citric-acid water: pink to red. Tap, salt and sugar water: purple (hard tap water can look a little blue). Baking-soda water: blue to blue-green. Milk: pale purple. Dish-soap water: purple to faint blue, by brand. Well A4 (1 ml + 1 drop) looks very pale, almost clear. Your child's own matches count.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

::: why Why it works
![](illustrations/contrast-colours.svg){.strip}

<span class="reader">grown-up reads</span> Cabbage water changes colour with what it meets. Sour liquids make it pink. Baking-soda water makes it blue.

**9–12:** With too little cabbage water, the colour is too faint to match. Before you read on: say in one sentence why A1 and A3 differ. Cabbage water holds a colour that changes with acid. Acids such as vinegar turn it pink. Bases such as baking soda turn it blue-green. Plain water leaves it purple. Compare the "looks like" row of your team card with row A. Which of your pots were acids?
:::

+++ page comic

![](illustrations/comic-5.svg){.comic}

::: stamp Best wrong guesses
<span class="reader">grown-up reads</span> Best wrong guesses: Teo, "everything goes pink". Mira, "baking soda stays purple".
:::

+++ page finish

<style>.page.finish .box{margin:0.6mm 0;padding:0.8mm 3mm}.page.finish p{margin:0 0 0.8mm;line-height:1.35}.mm2{display:grid;grid-template-columns:60mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}.page.finish .box.grown-up{column-count:1}.page.finish .bubbles{grid-template-columns:1fr 1fr}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Circle 25 on your map. Draw three wells inside it: dots, plain, stripes. Colour Coil's trail to circle 26. **9–12:** you may write "acid → pink" beside them.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

<span class="reader">grown-up reads</span> **Show someone.** Show your three teams to someone. Ask them to guess one pot's team! **9–12:** explain how the colour put the pots in a line.

::: grown-up Try this too (another day, never essential; 15 min)
**Set-up, the day before:** a grown-up makes fresh cabbage water. The grown-up tears the leaves by hand. Warm tap water, never hot. **Set-up, on the day:** the plate flat in the washing-up bowl, "5 + 5" strip toward you, rinsed and empty. Both syringes (C is only for cabbage water). Pots V, B and W, the cabbage water, and one rinsed pot.

**Only these kitchen liquids, in these amounts.** Vinegar: white, 5 %, about 20 ml. Baking-soda water: 5 g in 100 ml water. Lemon: bottled lemon juice, about 10 ml. Citric-acid water: 2 g in 50 ml water. Salt water or sugar water: 5 g in 50 ml water. Milk: about 10 ml. Dish-soap water: 2 drops in 20 ml water. No bleach, no washing soda, no other cleaners. A grown-up pours the new liquid into the rinsed pot.

**First, make row A again:** A1 vinegar, A2 water, A3 baking-soda water, 5 + 5 each. Rinse after each.

**A grown-up stays with you. Nothing is tasted, not even the cabbage water. Keep fingers away from eyes. If a drop gets in an eye, rinse it with plenty of clean running water for a few minutes; if it still hurts, a grown-up calls a doctor. Never put a syringe in your mouth or point it at anyone.** Hard to push? A grown-up pushes; you count and say "stop". Vinegar and baking soda fizz together. That is safe in the open plate; never mix them in a closed bottle, syringe or pot with a lid. Everything stays in the washing-up bowl. Wipe spills at once: a wet floor is slippery. **Stop if** the plate cracks or leaks, or a drop gets in an eye: a grown-up puts the liquids away.

**Clean-up, straight after:** pour every liquid down the sink with the tap running. Rinse the plate, both syringes, the pots, the bottle and the washing-up bowl. Wash hands.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too. 6–8:** <span class="reader">grown-up reads</span> You choose one more liquid from the list. Guess its team first. Drip 5 + 5 into an empty well. Which row A well is it like?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only the drops; never a liquid off the list. Keep everything else the same. Try it in two wells and compare with row A.

</div>
</div>

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:22mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.4mm;margin-bottom:0.6mm}</style>

<div class="half-title">Colours in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-tea.svg)

**Tea and lemon.** A slice of lemon makes dark tea look lighter.

</div>
<div markdown="1">

![](illustrations/life-hydrangea.svg)

**Hydrangea flowers.** The same bush can flower pink or blue. It depends on the soil.

</div>
<div markdown="1">

![](illustrations/life-cabbage.svg)

**Red cabbage.** Cooks add vinegar or apple. It stays red.

</div>
<div markdown="1">

![](illustrations/life-muffin.svg)

**Blueberry muffins.** Too much baking soda can turn the berries greenish.

</div>
</div>
</div>

<div class="half-title">The colour-key kitchen</div>

<span class="reader">grown-up reads</span> Colour each well by its team. Use the key: dots, plain, stripes. Or colour it the way your plate showed you. **9–12:** add one more kitchen thing. Which team, and why?

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
