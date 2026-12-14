---
exp_id: BI-2
title: "Window on a Seed"
band: [6-8, 9-12]
adventure: 28      # the station ordinal (cover 'Adventure 28', map circle 28)
tier: core
difficulty: 1
session_minutes: {6-8: 30, 9-12: 40}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py BI-2); words from content/BI-2/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, cadfig.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (the window frame in the stand, four beans, no roots), Explorer's Question, facts"
  2: "What you need: who's who, the parts from the CAD, Needed / Nice to have; Grown-up check (printing, test fit, soaking, bean check)"
  3: "Grown-up check, continued (plan and times, set-up day, no microbes, who does what, check, under 3, where it stands, story hazards, clean-up)"
  4: "comic part 1, panels 1-4 (Signora Rosa's beans, which way is the top, a window into the soil)"
  5: "comic part 1, panels 5-8 (the recall, the window frame, Teo's flooded pouch, what else a bean needs)"
  6: "comic part 1, panels 9-12 (guess first, three guesses) + Guess first! (three picture cards)"
  7: "Day 1: set up the window: how a bean lies, steps 1-7"
  8: "Days 1 to 7: look every day, steps 8-11 + guess cards + root length + the day table"
  9: "Turn the window, steps 12-15 (drawing box in step 15) + If it doesn't work"
  10: "What did you find? + 9-12 Logbook (graph) + Your choice + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (the flooded pouch binned, beans need air, damp not dripping, the roots)"
  12: "comic part 2, panels 17-20 (the turned window, keep the guess, Rosa plants, the Next Pull)"
  13: "Well done + mark the map (circle 28, trail to 29); The science of the seed; Show someone; Roots and shoots in everyday life (4 tiles)"
  14: "Spot the differences (activity S) + Try this too (another day)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (three sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7-BI-2)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "bean, soil (the cover: four beans in the window frame)", prior: "planting seeds in a pot", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "plant, soil, root (panels 1-2, Rosa's pot and bean), window (panel 4, Teo's hands), grid (panel 6, the CAD window frame), upside down, on its side (panel 6, the beans on paper), pouch (panel 7), guess (panels 10-12, cards held up)", prior: "the drop of water on the phone (panel 5 recall)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child picks a card", new_words: "up, sideways, down (each card: an arrow and its word)", prior: "the children's cards in panel 12", task: "pick one picture; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "scar (step 1 picture, zoom circle), the usual way, upside down, on its side (the how-a-bean-lies picture), bean line (step 3), window frame, back plate, stand (parts picture p2 and steps 5-7), day-marker clip (step 9), root length (p8 definition and step 11 picture: read on the side grid), quarter turn (step 14 picture)", prior: "the guesses on page 6", task: "place, fit, look every day, slide a clip, draw"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", prior: "the guess cards p6 and p8, the day table p8", task: "tick the guess again; choose a drawing"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "growth in a day (defined in the first line), growth graph (drawn empty), claim, evidence, reasoning (each its own line)", prior: "the root lengths in the day table p8", task: "subtract, draw a graph, write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "air (panel 14), damp, dripping (panel 15), curved (panel 16, drawn), tip (panel 17), the pull down (panel 17, the tip bends; explained on p13)", prior: "the child's own pouch", task: "follow the pictures; compare with own result"}
  - {block: "Well done, science, Show someone, everyday life p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 28 (the map picture and the worked example), shoot (the contrast picture, labelled), swells (the soaked bean, drawn bigger), gravity (explained in the same sentence), carrot, trunk, slope (tiles, each drawn)", prior: "the child's own day table", task: "draw in circle 28; read the science; show someone"}
  - {block: "Spot the differences and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "difference (defined in the line)", prior: "the roots in the window", task: "listen and talk; find 5 differences; choose a Try this too"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/card-up.svg, illustrations/card-sideways.svg, illustrations/card-down.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/step-6.svg, illustrations/step-7.svg, illustrations/lie.svg, illustrations/cards-strip.svg,
  illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg, illustrations/step-11.svg,
  illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg, illustrations/graph.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/stamp.svg, illustrations/contrast-beans.svg,
  illustrations/life-carrot.svg, illustrations/life-hill.svg, illustrations/life-packet.svg, illustrations/life-sill.svg,
  illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py BI-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 13, "p4 6-8": 45, "p5 6-8": 54, "p6 6-8": 47, "p6 9-12": 10, "p9 9-12": 49, "p10 6-8": 59, "p10 9-12": 115, "p11 6-8": 49, "p12 6-8": 60, "p13 6-8": 35, "p13 9-12": 151, "p14 6-8": 28, "p14 9-12": 51}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 1.3, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 339, "sentences": 28, "max_sentence": 40, "fk": 4.4, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 166, "sentences": 4, "max_sentence": 92, "fk": 15.7, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 818, "sentences": 55, "max_sentence": 57, "fk": 5.6, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 45, "sentences": 7, "max_sentence": 9, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 54, "sentences": 10, "max_sentence": 12, "fk": 2.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 47, "sentences": 13, "max_sentence": 7, "fk": -0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 25, "sentences": 7, "max_sentence": 9, "fk": -1.0, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "grown-up reads the 6-8 lines; the child picks a picture card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 425, "sentences": 45, "max_sentence": 34, "fk": 2.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 372, "sentences": 38, "max_sentence": 25, "fk": 3.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 49, "sentences": 6, "max_sentence": 15, "fk": 1.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 339, "sentences": 29, "max_sentence": 36, "fk": 4.0, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 150, "sentences": 17, "max_sentence": 25, "fk": 2.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture or is a write-down step"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 59, "sentences": 9, "max_sentence": 11, "fk": 0.8, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 115, "sentences": 12, "max_sentence": 16, "fk": 2.4, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 102, "sentences": 7, "max_sentence": 31, "fk": 6.1, "note": "adult helper"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 49, "sentences": 16, "max_sentence": 6, "fk": 1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 13, "max_sentence": 7, "fk": 0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 34, "sentences": 6, "max_sentence": 12, "fk": 0.5, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 20, "sentences": 3, "max_sentence": 9, "fk": 0.6, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 13, "block": "Everyday life tiles", "band": "6-8", "words": 48, "sentences": 11, "max_sentence": 6, "fk": 0.1, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 15, "sentences": 3, "max_sentence": 7, "fk": 0.5, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 1.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 130, "sentences": 13, "max_sentence": 18, "fk": 2.2, "note": "child 6-8 read-aloud (three sentences); 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 28, "sentences": 6, "max_sentence": 10, "fk": -0.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 14, "sentences": 2, "max_sentence": 11, "fk": 3.2, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 51, "sentences": 6, "max_sentence": 13, "fk": 2.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 358, "sentences": 22, "max_sentence": 42, "fk": 5.6, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 28 · The Kitchen Lab · BI-2 Biology</p>

# Window on a Seed

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Which way up should a bean go into the soil?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 1mm}.page.bom figure.comic{margin:0 0 1mm}.page.bom figure.fig{margin:0 0 1mm}.page.bom figure.fig svg{max-height:none}.page.bom p{margin:0 0 1mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{break-inside:auto;orphans:2;widows:2}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

**The parts:** a 90 x 90 mm window with a grid in mm (one small line = 2 mm), a bean line and an up arrow; the stand holds the frame upright or on its side.

**Needed:** dried beans or seeds sold as food (never garden seed packets), a small bag: 6 for the first pouch (4 + 2 spare), 6 more for one redo; large beans are easiest to see · water, for soaking and for wetting the paper · a yoghurt pot (for soaking) · for each pouch: 2 sheets of kitchen roll (paper; +1 dry sheet for small beans) and 1 piece of cling film, about 20 x 10 cm; keep enough of both for one redo · tape · a pencil (to mark the paper's top edge, and to draw).

**Nice to have:** journey map, A3 or 2 × A4 · coloured pencils or markers (map and page 14) · a smartphone camera (zoom in on the root) · a second yoghurt pot (for the parts). **Top-up:** none (nothing to buy).

::: grown-up Grown-up check
**The days before: printing is a grown-up job. Print in a ventilated room; children stay away from the running printer.** Print files: `dist/print/BI-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 3 plates. **Clear the prints:** peel off loose strings with your fingers only, never a blade.

**Test fit (2 min), right after printing.** Snap the back plate into the pocket at the back of the window frame (letter M facing you; press until both sides click), then pull it out: hook a finger in any window of the lattice and pull straight back. Too tight: print the S back plate from `fit_variants.3mf`. Too loose: one strip of tape on the back plate's edge. Slide each day-marker clip onto the flat strip on the frame's right side, pointer in front, number up. Start at the strip's thinner top corner. The clip stays where you leave it; if it slides down, put tape inside its short back arm. Push the frame's bottom edge, then its left edge, into the stand's slot. It rocks? Push a folded strip of paper into the slot. **A new part is printed before the next session, never during it.**

**Bean check (the evening before, 1 min), with dry beans:** lay 4 of them end to end along the frame's bottom grid: 60 mm or less together, each at most about 8 mm thick (beans swell by about a third). Too long or too thick? Pick smaller ones from the bag. Small beans? On the day, fold 1 dry sheet of kitchen roll behind the pouch.

**Soak the beans (2 min), the evening before.** Count 6 checked beans into a yoghurt pot of water: 4 for the pouch, 2 spare. **Beans are a choking hazard: you handle them;** the pot stands out of reach of small children. Tear off the piece of cling film now, so nothing is cut on the day.

**Nothing is eaten or drunk after use in an experiment.** These beans are never eaten, and dried raw beans are never eaten uncooked.
:::

+++ page bom adult adult2

::: grown-up Grown-up check, continued
**Plan.** Essential: up to page 13, over 7 days. **Day 1 is the long session: stop after page 8, and keep pages 10 to 13 closed until day 7** (the comic there shows the answer). Days 2 to 6: a short look (page 8; from day 5 also page 9, 9–12). **Day 7 is longer:** the last look, pages 10 to 13, clean-up. Missed a day? Fine: leave it empty. A slow root? Look on for a day or two. Pause? After step 7, until day 2. Another day: page 14 (never essential). **Times:** print about 2.7 h, about 85 g (model estimates); bean check and soaking 3 min the evening before; pouch 10 min; set-up session 30 min (6–8) or 40 min (9–12); days 2 to 6: 5 to 10 min; day 7: 20 min (6–8) or 30 min (9–12), with clean-up.

**Set-up day (10 min, before the session, with your child watching).** At the sink, pour the soaking water away and rinse the yoghurt pot. Keep the 4 best soaked beans; put the 2 spare ones in the bin. The bag of dried beans goes back on a high shelf. Wet the 2 sheets of kitchen roll. Wring them until they no longer drip. Fold them to the size of the window (about 9 x 9 cm). Mark one edge with a pencil: the top edge. Lay it on one half of the cling film. **Wipe spills at once; water on the floor makes it slippery.**

**No growing microbes. Anything that might grow mould is observed sealed and thrown away unopened.** Never open the pouch, not even to look closer: look through the window, or zoom in with the phone camera. If fuzzy white, green or grey spots appear, put the whole pouch in the bin, unopened, and wipe the window frame and the back plate before you use them again. **Wash your hands, and your child's hands, after handling the beans and the pouch.**

**Stay with your child for the whole set-up session,** and at each daily look: a grown-up stays with the child. **You do:** print, soak, place every bean, seal the pouch, check it each day for mould. **The child does:** chooses how one bean lies, fits the pouch and the back plate, looks every day, slides the day-marker clips, draws and (9–12) measures, chooses the day to turn the window and turns it. **A child who cannot slide a clip** or snap the back plate: you do it while the child says "stop" at the root tip, or holds the frame still. A child who cannot draw says what they see, and you draw it.

**Check before every session:** the window frame, the back plate (its snap bumps), the stand and the 7 day-marker clips. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the window frame, the back plate, the stand or a clip cracks, or the pouch leaks or tears: put the pouch in the bin unopened, wash hands, and put the parts away. A new part is printed before the next session, never during it.

**Younger children in the house (under 3):** bin a snapped piece of a clip straight away; keep the beans, the soaking pot, the window frame, the stand and the clips high up, out of their reach. Every printed part is at least 30 mm long (the smallest, a day-marker clip, is about 35 mm; model).

**Where it stands:** in the stand, on a table away from the edge (it tips over easily), out of reach of a child under 3; a warm room, out of direct sun, never on a radiator.

**In the story,** Teo fills a pouch with water and it is binned unopened; only Signora Rosa handles soil, and she washes her hands after planting. At home, nothing is planted and nothing comes out of the pouch.

**Clean-up (3 min, day 7):** put the pouch in the bin unopened; rinse the yoghurt pot; wipe the window frame and the back plate with a damp cloth; everyone washes their hands. A broken bit goes in the bin. Keep the frame, the back plate, the stand and the clips together, on a high shelf; the bag of dried beans too.

**Ask, don't tell.** Let the child choose; don't take over. Before the guess: "Have you ever planted a seed? Which way up?" At the guess: "Why do you think so?" Nothing on day 2? Let it surprise them; then the smallest hint: "What is different from yesterday?" On day 7 the child explains first, before you read pages 11 to 13. Ask: "What did you see that changed your mind, or made you surer?" A week later: "Which way did the upside-down bean's root go?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which way will the upside-down bean's root go? Pick a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/card-up.svg)
☐ **A** up</div>
<div markdown="1">![](illustrations/card-sideways.svg)
☐ **B** sideways</div>
<div markdown="1">![](illustrations/card-down.svg)
☐ **C** down</div>
</div>

**9–12:** "I think the upside-down bean's root will go ___, because ___."
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build p{margin:0 0 1mm;line-height:1.35}.box.fix{margin:1mm 0 0}.box.fix li{line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}</style>

## Build it: day 1, set up the window

<span class="reader">grown-up reads</span> **A grown-up stays with you. Never open the pouch. The grown-up handles the beans. Wash your hands after touching the beans or the pouch. No growing microbes. Anything that might grow mould is observed sealed and thrown away unopened. If fuzzy white, green or grey spots appear, the grown-up puts the whole pouch in the bin, unopened, and you both wash your hands. Nothing is eaten or drunk after use in an experiment: the beans are never eaten.**

**Wipe spills at once; water on the floor makes it slippery.**

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/lie.svg)

**How a bean lies.** Marked top edge away from you. Usual way: scar to the bottom edge. Upside down: to the top. On its side: to a side.

</div>
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Find the little scar on each soaked bean. Do not touch.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** One bean goes upside down. You choose how the third bean lies. Point: upside down, or on its side?

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** The grown-up lays the 4 beans in a row, about 2.5 cm below the paper's marked top edge: usual way, upside down, your choice, usual way.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** The grown-up tapes all four edges, the cling film folded over the beans. The pouch is at most 10 x 10 cm.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Lay the pouch in the pocket of the face-down window frame: beans down, marked edge at the arrow end. Small beans: a dry sheet behind it.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Snap the back plate into the pocket, behind the pouch, until both sides click. Letter M faces you. Fingers off the pouch.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Push the bottom edge of the window frame into the stand's slot, arrow up. The grown-up puts it on a table, away from the edge.

</div>
</div>

**Wash your hands. A child who cannot lay the pouch, snap the back plate or push the frame into the stand:** the grown-up does it while you hold the frame still, or point to its arrow.

**It snaps in the empty frame, not with the pouch?** The pouch is too thick. Do not press on the beans. The grown-up tapes the plate's edge to the frame with 2 strips. Next pouch: fewer layers. **Not even in the empty frame, or it falls off?** The S back plate, before the next session. **Are the beans level with the bean line, lying as you chose?** A bean slid? The grown-up lays the frame face down, takes off the back plate, puts a dry sheet behind the unopened pouch and snaps the plate on. Still turned? Draw how it lies now. **The window tips over?** Stand it up again.

+++ page build

<style>.page.build h2{margin:0 0 1mm}.page.build p{margin:0 0 .8mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}figure.strip{margin:0.4mm 0 0.4mm}figure.strip svg{max-height:none}.page.build table{width:100%;font-size:11.3pt;table-layout:fixed}.page.build th:first-child,.page.build td:first-child{width:47mm}.page.build td{height:7mm}.page.build tr.draw td{height:15.5mm}</style>

## Try it: look every day, days 1 to 7

<span class="reader">grown-up reads</span> **A grown-up stays with you. Never open the pouch. The grown-up handles the beans. Wash your hands after touching the beans or the pouch. No growing microbes. Anything that might grow mould is observed sealed and thrown away unopened. If fuzzy white, green or grey spots appear, the grown-up puts the whole pouch in the bin, unopened, and you both wash your hands. Nothing is eaten or drunk after use in an experiment: the beans are never eaten.**

![](illustrations/cards-strip.svg){.strip}

**Your guess:** point to it again. Which way will the upside-down bean's root go?

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-8.svg)

**8. Try it:** same time each day, look closely. What changed? A phone can zoom in, like the drop of water did.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Slide today's day-marker clip (day 2 = clip 2), number up, level with the longest root's tip. No root yet? No clip today.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Draw the 4 beans in the table below. Missed a day? Leave it empty. The grown-up looks for fuzzy spots too.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Read the root length of the usual-way bean nearest the side numbers: the first bean, on the left (9–12).

</div>
</div>

**Root length** = from the edge of the bean's coat to the tip of the root, in millimetres. Eyes level with the root tip, read the side number at the tip, then at the coat's edge: tip number − coat number. One small line = 2 mm. Always measure this same bean. **Clips** from other days stay on. Two touch? The new one goes just below. A clip with no root yet waits on a high shelf.

**A child who cannot slide a day-marker clip:** the grown-up slides it while you say "stop" at the root tip. A child who cannot draw: say what you see; the grown-up draws it. A child who cannot read the grid: zoom in with the phone camera, or you point and the grown-up reads.

<table>
<tr><th>day</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr>
<tr class="draw"><td><b>draw the 4 beans</b></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>a root? (✓ or ✗)</b></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>upside-down bean's root: which way? (↑ ↓ ← → and the word)</b></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><b>root length (mm, 9–12)</b></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

**9–12, day 1:** "On day 5, my usual-way bean's root length will be about ___ mm."

**Stop here today. Pages 10 to 13 stay closed until day 7.**

+++ page build

<style>.page.build h2{margin:0 0 1mm}.page.build p{margin:0 0 .8mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .4mm}.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Try it: turn the window (9–12, or anyone who wants)

<span class="reader">grown-up reads</span> **A grown-up stays with you. Never open the pouch. The grown-up handles the beans. Wash your hands after touching the beans or the pouch. No growing microbes. Anything that might grow mould is observed sealed and thrown away unopened. If fuzzy white, green or grey spots appear, the grown-up puts the whole pouch in the bin, unopened, and you both wash your hands. Nothing is eaten or drunk after use in an experiment: the beans are never eaten.**

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Day 5 written? One root is about 20 mm long? Choose your day to turn: day ___, because ___.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Guess: after a turn, which way will that root tip go? Say it or write it: ___

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Stand the window frame on its left edge (the grid side) in the stand's slot: a quarter turn.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Next day: draw that root tip above. Does it match your guess? No clips or root length now.

</div>
</div>

**9–12: you choose the day, 5, 6 or later.** First write your day-5 root length. Is the upside-down bean's root still changing its way? Wait one more day. **A child who cannot turn the window frame, or draw:** the grown-up does it. You say what you see.

::: fix If it doesn't work
- **Fuzzy white, green or grey spots?** Mould. The grown-up puts the whole pouch in the bin, unopened. Wash your hands. Set up again with paper that does not drip.
- **Nothing after 5 days in any bean?** Keep the window in a warm room, not on a radiator. Still nothing 2 days later? The grown-up bins the pouch unopened and sets up again.
- **Only the upside-down bean has no root?** Look at the third bean: which way does its root go? Or set up again with 2 upside-down beans.
- **The paper dried out?** Never open the pouch: the grown-up bins it and sets up a new one with all four edges taped. **Water lying at the bottom of the pouch?** Too wet. The grown-up bins it unopened and sets up again with paper wrung until it no longer drips.
- **Your numbers jump around?** Always measure from the edge of the bean's coat to the root tip. A root at the bottom, or behind the paper? Stop measuring it.
- **A part cracks?** **Stop if** the window frame, the back plate, the stand or a clip cracks, or the pouch leaks or tears: the grown-up puts the pouch in the bin unopened; wash hands; put the parts away. A new part is printed before the next session, never during it.
- **To set up again:** the evening before, the grown-up soaks 6 new beans (2 spare) in the yoghurt pot. **Beans are a choking hazard: the grown-up handles them;** the pot stands out of reach of younger children. Next day, at the sink: pour the water away, rinse the pot, wring 2 wet sheets of kitchen roll until they no longer drip, fold them to about 9 x 9 cm, mark the top edge. Beans 2.5 cm below that edge, new cling film folded over, all four edges taped; pouch in, beans towards the window; back plate on; frame in the stand. **Wipe spills at once; water on the floor makes it slippery.**
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .6mm}.page.build p{margin:0 0 1mm;line-height:1.35}.page.build figure.fig{margin:0 0 1mm}.page.build figure.fig svg{max-height:none}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}.wl{height:9mm;border-bottom:.35mm solid #59636e;margin:0 0 1.2mm}</style>

## What did you find?

<span class="reader">grown-up reads</span> Tick your guess again: ☐&nbsp;up ☐&nbsp;sideways ☐&nbsp;down

Which way did the upside-down bean's root go? Does it match your guess? What surprised you?

Not sure yet is a real answer. Look one more day. ☐ not sure yet

<div class="nine-twelve" markdown="1">

### 9–12 Logbook

**Growth in a day** = today's root length − yesterday's root length, in mm.

Draw a growth graph: days along the bottom, root length in mm up the side. Turned the window? Stop the graph on that day.

![](illustrations/graph.svg)

Was your day-5 guess close to your day-5 root length? Biggest growth in a day: ___ mm.

Say it or write it. **Claim** (what you found): which way do bean roots grow, whichever way the bean lies?

<div class="wl"></div>

**Evidence** (what you saw): what did the roots do on two days, and after the turn?

<div class="wl"></div>

**Reasoning** (why it fits): how does your evidence show that your claim is right?

<div class="wl"></div><div class="wl"></div>

**What changed your mind, or made you surer?**

</div>

### Your choice

<span class="reader">grown-up reads</span> So which way up should a bean go into the soil? Choose one day's drawing to show someone. Why that day?

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** Model estimates, not a bench test. The root shows on about day 2 to 4, then grows about 5 to 15 mm a day. Whichever way a bean lies, its root turns and grows down within about a day or two; after the window is turned, the tip bends down again within about a day. A shoot often shows later, on about day 5 to 9; it is not needed by day 7. One bean in four may not grow. A root that reaches the bottom of the window curls along it: measure until it touches.


</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .box{margin:0.8mm 0;padding:1mm 3mm}.page.finish p{margin:0 0 1mm;line-height:1.35}.mm2{display:grid;grid-template-columns:62mm 1fr 46mm;gap:3mm;align-items:center}.mm2 figure.fig,.mm2 figure.comic{margin:0}.mm2 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1mm}figure.strip svg{max-height:none}</style>

<div class="mm2" markdown="1">
<div markdown="1">![](illustrations/mapmark.svg){.comic}</div>
<div markdown="1">

::: stamp Well done!
<span class="reader">grown-up reads</span> Well done! Find circle 28 on your map. Draw your upside-down bean and its root, as you saw them. Did you see a shoot? Draw it too. Colour Coil's trail to circle 29. **9–12:** you may add your biggest growth in a day, in mm.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of the seed
![](illustrations/contrast-beans.svg){.strip}

<span class="reader">grown-up reads</span> A bean drinks **water** and swells. Then a **root** comes out first and grows down. Later, a **shoot** grows up.

**9–12:** Before you read on, say in one sentence why the upside-down root ended up going down. Does this say the same? What would you add?

The root tip turns to grow down, whichever way the bean lies. The cause is **gravity**, the pull towards the ground. The root tip senses that pull. Then one side of the root grows faster than the other, so it bends. It does not think or choose. If the bean is upside down, the root curves round and then grows down.

When the window is turned on its side, the old part of the root stays where it was. Only the growing tip bends down.

The bean grows on damp paper, without soil. It uses water, air and the food stored in the bean.
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone the drawing you chose. Point: which way did the root go? **9–12:** show the drawing or graph you chose, and explain it.

<style>.page.finish .tl4{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.finish .tile{padding:1.2mm 1.6mm}.page.finish .tile p{margin:0;line-height:1.35}.page.finish .tile figure.fig{margin:0}.page.finish .tile figure.fig svg{max-height:14mm}.page.finish .half-title{margin-top:1.5mm;margin-bottom:0.6mm}</style>

<div class="half-title">Roots and shoots in everyday life</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span>

<div class="tl4" markdown="1">
<div markdown="1">

![](illustrations/life-carrot.svg)

**Carrots.** A carrot is a big root. It grows down into the soil.

</div>
<div markdown="1">

![](illustrations/life-hill.svg)

**Trees on a hill.** The ground slopes. The trunks still grow straight up.

</div>
<div markdown="1">

![](illustrations/life-packet.svg)

**Seed packets.** Many say how deep to plant. Few say which way up.

</div>
<div markdown="1">

![](illustrations/life-sill.svg)

**A windowsill plant.** Its shoots lean towards the light.

</div>
</div>
</div>

+++ page life

<style>.page.life .tl4{display:grid;grid-template-columns:1fr 1fr 1fr;gap:1mm 3mm}.page.life .tl4>div{display:grid;grid-template-columns:13mm 1fr;gap:1.5mm;align-items:center}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .tile figure.fig{margin:0}.page.life .tile figure.fig svg{max-height:11mm}.page.life p{margin:0 0 0.8mm;line-height:1.35}.page.life .half-title{margin-top:0.2mm;margin-bottom:0.4mm}.page.life .box.grown-up{column-count:1}.page.life .box{padding:1.2mm 3mm;margin:1mm 0}.page.life figure.comic{margin:0.6mm 0}.page.life h2,.page.life .half-title{margin-bottom:0.4mm}.page.life .bubbles{grid-template-columns:1fr 1.4fr;margin-top:1mm}.page.life .tbubble{padding:1.2mm 3.5mm}.flip{display:inline-block;transform:rotate(180deg);font-size:11pt}</style>

<div class="half-title">Spot the differences</div>

<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> Find 5 things that changed from day 2 to day 6. Circle each one.

</div>

![](illustrations/activity.svg){.comic}

::: grown-up Try this too (another day, never essential; set-up 15 min, then a look a day)
**Set-up:** after day 7, the old pouch goes in the bin unopened. The evening before, the grown-up soaks 6 more dried beans (2 spare) in the yoghurt pot. **Beans are a choking hazard: the grown-up handles them;** the pot stands out of reach of younger children. On the day, at the sink, pour the soaking water away and rinse the pot; wet 2 more sheets of kitchen roll, wring them until they no longer drip and fold them to about 9 x 9 cm; mark the top edge. Lay the beans the way the child chose (scar towards the bottom, top or side edge), fold a new piece of cling film (about 20 x 10 cm) over them and tape all four edges. Pouch in the window frame, back plate on, frame in the stand: upright or left edge down. **Wipe spills at once; water on the floor makes it slippery.**

**A grown-up stays with you. Never open the pouch. The grown-up handles the beans. Wash your hands after touching the beans or the pouch. No growing microbes. Anything that might grow mould is observed sealed and thrown away unopened. If fuzzy white, green or grey spots appear, the grown-up puts the whole pouch in the bin, unopened, and you both wash your hands. Nothing is eaten or drunk after use in an experiment: the beans are never eaten.** A stiff snap? Ask a grown-up. A child who cannot snap the back plate or slide a clip: the grown-up does it while you say "stop".

**Stop if** the window frame, the back plate, the stand or a clip cracks, or the pouch leaks or tears: the grown-up puts the pouch in the bin unopened; wash hands; put the parts away. A new part is printed before the next session, never during it. **Clean-up:** the pouch goes in the bin unopened; everyone washes their hands; wipe the frame and the back plate; the parts go on a high shelf. **Spot the differences, answers for the grown-up:** <span class="flip">the roots, the shoot, the clip, Coil, the cloud in the window.</span>
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Try this too. 6–8:** You choose: the window stands up, or on its side. Guess first. Then look every day. Which way do the roots go?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Choose one thing to change, and name it yourself. Change only how the beans lie or how the window frame stands. Never open the pouch. No soil, nothing from outdoors, nothing to eat. Keep everything else the same. Compare which way the roots go, and the day each root first shows.

</div>
</div>

<p class="credit" style="margin:0">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
