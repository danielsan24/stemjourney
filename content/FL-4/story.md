---
exp_id: FL-4
title: "Lift with Water"
band: [6-8, 9-12]
week: 12
tier: core
difficulty: 2
session_minutes: {6-8: 45, 9-12: 60}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md; tools/booklet_format.py FL-4); words from content/FL-4/script.md; comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (stand and box renders from experiments/FL-4/cad/fl_4.py via cadview.py); this file is written by illustrations/fill_story.py from illustrations/story_src.md (every oracle placeholder filled from experiments/FL-4/cad/oracle.json)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: title, cover picture (the water lift on the table, box down, seal on line 0; the thin and wide syringes joined to nothing), Explorer's Question, facts with Guess · Watch · Explain"
  2: "What you need: who's who, parts tray from the CAD (stand, box), Needed / Nice to have strip and rows, Grown-up check (plan, printing, test fit)"
  3: "Grown-up check, continued: jug check, set-up, safety while testing, stop, under 3s, story hazards, clean-up, Ask don't tell"
  4: "comic part 1, panels 1-4 (Ines carries Rosa's heavy box upstairs; Rosa's stiff thumb; Pia's sketch; Ines prints, children away)"
  5: "comic part 1, panels 5-8 (the water lift; the landing is line 5; long and short push; Guess-then-Go)"
  6: "comic part 1, panels 9-12 (thin or wide; three guesses held by the guessers) + Guess first!"
  7: "Build it, steps 1-9 (fill the tube, join, click the lift in, clip the tube, box in)"
  8: "Try it 1 (thin syringe, steps 10-13, result hidden) and the change to the wide syringe (steps 14-17)"
  9: "Try it 2 (wide syringe, steps 18-21, result hidden), fair test, 9-12 tries and ruler, results card, What did you find?, 9-12 Logbook"
  10: "If it doesn't work (7 rows) + What to expect (grown-up, upside down)"
  11: "comic part 2, panels 13-16 (the dry tube's bubble; Squeeze air; line 5 and line 5; Mira's rub-out impulse)"
  12: "comic part 2, panels 17-20 (Mira keeps it; 5 ml out, 5 ml in; Rosa's box to the landing; Next Pull)"
  13: "Mark your map (circle 10); The science of the water lift (two diagrams); Try this too; Show someone"
  14: "Pushed liquids in everyday life (4 tiles) + Follow the tube (maze, theme pipes)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads aloud to both bands; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown, prior knowledge, task demand (hand-written)
  - {block: "comic p4-p6, p11-p12", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "landing (p4 panel 2: the landing drawn at the top of the stairs; p5 panel 6: line 5 on the lift), lift syringe (p5 panel 5: the drawn water lift), thin / wide syringe (p5 panel 7: both held up, brackets show their push), seal (p11 panel 13: the bubble drawn under the seal), squashes (p12 panel 18: the drawn arrow of water from a hand syringe into the lift)", prior: "squeezing air makes it smaller (restated by Pia, p11, no earlier episode needed)", task: "follow the story; hold a guess (p6)"}
  - {block: "Explorer's Question p1", reader: "6-8 read aloud; 9-12 alone", hard_words: "thin syringe, wide syringe (the two drawn in front of the lift on the cover)", prior: "none", task: "listen to the question"}
  - {block: "Guess first p6", reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 writes", hard_words: "higher (the cards' tall and short up-arrows)", prior: "the landing at line 5 (p5)", task: "choose one of three pictures and say why"}
  - {block: "results card, What did you find? and 9-12 Logbook p9", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "middle value (explained on p9: the one in the middle of three tries), claim, evidence, reasoning (each with its own space), push (mm) (the ruler line above)", prior: "the lines read in steps 12 and 20", task: "6-8 circle the guess and say what happened; 9-12 fill a 2 x 6 card and write CER"}
  - {block: "Mark your map p13", reader: "grown-up reads; 6-8 draws", hard_words: "circle 10, trail (the map picture above, with the example in circle 10)", prior: "the journey map", task: "draw a mark, colour the trail"}
  - {block: "The science of the water lift p13", reader: "6-8 read aloud; 9-12 alone", hard_words: "squashes (bold; the two diagrams with one blue band of water), each mm of its barrel (the long and short push arrows), springy (p11 panel 13)", prior: "the child's own two lines on the card (p9)", task: "6-8 listen and point at the two diagrams; 9-12 read and explain"}
  - {block: "Try this too and Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "line 4, 3 or 2 (the lines on the hand syringe)", prior: "steps 10 to 13", task: "6-8 one choice and a guess; 9-12 name one thing to change"}
  - {block: "Everyday life and maze p14", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "brake pedal, cylinders, pedal (each with its tile picture)", prior: "the push sends water along the tube", task: "listen and talk; follow the maze with a finger, colour it; 9-12 count the bends"}
reading_check:   # GENERATED by tools/reading_check.py FL-4 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 11, "p4 6-8": 58, "p5 6-8": 52, "p6 6-8": 42, "p6 9-12": 19, "p8 9-12": 11, "p9 9-12": 101, "p11 6-8": 50, "p12 6-8": 56, "p13 6-8": 34, "p13 9-12": 112, "p14 6-8": 16, "p14 9-12": 6}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 3.7, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 375, "sentences": 33, "max_sentence": 44, "fk": 4.1, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 136, "sentences": 2, "max_sentence": 114, "fk": 27.9, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 786, "sentences": 56, "max_sentence": 53, "fk": 4.6, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 58, "sentences": 10, "max_sentence": 10, "fk": 2.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 52, "sentences": 8, "max_sentence": 9, "fk": 0.8, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 42, "sentences": 8, "max_sentence": 8, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 30, "sentences": 7, "max_sentence": 6, "fk": -1.7, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 19, "sentences": 3, "max_sentence": 7, "fk": -0.1, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 287, "sentences": 25, "max_sentence": 27, "fk": 3.6, "note": "grown-up reads aloud to both bands; the child does the steps with the pictures"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 11, "sentences": 2, "max_sentence": 9, "fk": 1.6, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 436, "sentences": 46, "max_sentence": 44, "fk": 2.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Logbook", "band": "9-12", "words": 101, "sentences": 14, "max_sentence": 15, "fk": 2.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 337, "sentences": 39, "max_sentence": 44, "fk": 2.1, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 83, "sentences": 5, "max_sentence": 23, "fk": 8.1, "note": "adult helper"}
    - {"page": 10, "block": "If it doesn't work", "band": "gu-reads", "words": 534, "sentences": 57, "max_sentence": 32, "fk": 2.0, "note": "adult helper, reading it with the child"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 50, "sentences": 12, "max_sentence": 7, "fk": -0.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 56, "sentences": 10, "max_sentence": 12, "fk": 1.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 22, "sentences": 3, "max_sentence": 10, "fk": 2.3, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 19, "sentences": 2, "max_sentence": 11, "fk": 4.3, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 25, "sentences": 3, "max_sentence": 12, "fk": 1.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 15, "sentences": 3, "max_sentence": 8, "fk": 0.5, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": 0.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 49, "sentences": 6, "max_sentence": 12, "fk": 2.5, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "9-12", "words": 46, "sentences": 6, "max_sentence": 16, "fk": 2.5, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 2.3, "note": "page text"}
    - {"page": 13, "block": "If it doesn't work", "band": "gu-reads", "words": 164, "sentences": 16, "max_sentence": 44, "fk": 2.6, "note": "adult helper, reading it with the child"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 58, "sentences": 7, "max_sentence": 12, "fk": 2.9, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 16, "sentences": 2, "max_sentence": 10, "fk": 2.3, "note": "page text"}
    - {"page": 14, "block": "page text", "band": "9-12", "words": 6, "sentences": 1, "max_sentence": 6, "fk": -1.4, "note": "page text"}
---
+++ page cover

<p class="adv">Water Upstairs · Pushing water · FL-4</p>

# Lift with Water

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Thin syringe or wide syringe: which one lifts the box higher?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

![](illustrations/kit.svg){.comic}

**Needed:** needle-free syringes, clean, plungers smooth: 5 ml (the thin syringe), 10 ml (the lift syringe, with a numbered line for every 1 ml), 20 ml (the wide syringe); thin and wide need only a line 5; a screw-collar tip is fine (tube on inside the collar) · **top-up:** aquarium air tube, 4 mm inside, 6 mm outside (3 m pack, about 9.49 EUR), tight on the tips: cut 35 cm; longer holds over 5 ml · scissors (grown-up only) · a plastic measuring jug, 1 litre, 500 ml line, foot 90 to 150 mm, at most 16 cm tall (or a food tub that size, 500 ml in) · tap water · 9–12: a mm ruler

**Nice to have:** kitchen paper or a cloth · pencil · journey map, A3 or 2 × A4 · coloured pencils or markers · yoghurt pots

::: grown-up Grown-up check
**Plan.** Essential: pages 1 to 13, except Try this too. Another day: Try this too and page 14. Pause? After Try it 1 (pull the plunger back to line 5 and lift the jug off first). A week ahead: buy the tube (top-up); check the syringes and jug. **Times:** print a day ahead, about 2.0 h, 65 g (estimates; stand S or L: 56 g); cut the tube and test fit 5 min; set-up 5 min; session 35 min (6–8) or 49 min (9–12); clean-up 5 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/FL-4/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. **Week 1 coupon:** syringe number 17.2 or less? Print stand S and the box from `single_parts/`; 18.2 or more: stand L. **Clear the prints:** pull off any threads with your fingers only, never a blade, and bin them. **Cut the tube:** with scissors, cut 35 cm of the tubing; the scissors stay with you, out of the child's reach.

**Test fit (3 min), right after printing,** so a reprint is done before session day. **Syringes have no needles. You keep the tip caps** (small parts): take them off now. Push the dry lift syringe's plunger right in. Lines facing you, wings level, push the syringe straight back into the holder from the front until it clicks: its wings rest on top of the holder, it stands straight and its tip is free underneath. To take it out, pull it straight forward.

Its letter (M, S or L) is on the base. Wobbles? Wrap one strip of paper once round the barrel. Still wobbles? Print stand S. Will not click in? Print stand L. Pocket down, narrow end to the front, put the box in through the gate at the top: it slides down the channel onto the plunger and sits flat and moves freely (not flat? another 10 ml syringe). To take it out, lift it to the gate and out to the front. Press the tube down into the clip in front of the holder; lift it straight up to free it. Part names: picture on page 10.
:::

+++ page bom adult adult2

::: grown-up
(Test fit, continued.) With the tube on its tip, click the lift syringe in and clip the tube: the tube must not bend flat under the holder. Stand the empty jug on the two rails, at the end away from the holder, handle away from the child: its foot rests on both. Not on both? Use another plastic jug. If a part is tight or rubs, never force, cut or sand it: print that part again (stand S and stand L: `fit_variants.3mf`). **A new part is printed before the next session, never during it.**

**Session day, set-up (5 min).** **Check before every session:** the stand, the box, the three syringes, the tube and the jug. Look closely at the holder's two springy fingers, the tube clip and the top bar's two thin ledges. A broken bit: bin it straight away. Use a table, not the floor, with the stand back from the edge and kitchen paper under it. Keep phones, cables and plugs away from the water. Fill the jug with tap water to the 500 ml line and stand it on both rails, at the end away from the holder, handle away from the child. **The jug of water keeps the stand steady: push only when it stands on both rails.** Only you lift the jug.

**While you test: stay beside the child and the water for the whole session.** A grown-up stays with the child at every step. Tap water only; nobody drinks it. Jug: plastic, never glass. Wipe spills at once: a wet floor is slippery.

**You do:** print, cut the tube, set up, fill and lift the jug, hold the tube's end in the water, help with hard pushes and stiff joins, clean up. **The child does:** guesses, builds, fills the tube, joins, pushes, pulls back, reads the lines, says or writes the results.

**Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" Let the result surprise them, then ask "Why?" and "What did you see that changed your mind, or kept it?" Start with the smallest hint: "Where did the water from the syringe go?" Step in at once for safety. Before you read the comic on page 11, let the child explain first: "Why did the box stop where it did?" Link back: "What happens to air when you squeeze it?" Next day, ask: "Which syringe would you give someone with a stiff thumb?"

**Water in tubes and syringes.** Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. Push slowly, by hand only, and pull a syringe only to line 5. **Pull the plunger back before you undo a join.** When you let go, the box may stay up: that is normal; pull the hand plunger back to line 5 to bring it down. Keep fingers off the box and the top bar while someone pushes. Stop pushing when the box touches the top bar. Hard to push? A grown-up helps. Nothing goes on the box but the box: no coins or small things. Never pinch or block the tube.

**Stop if** the stand or the box cracks, the thin, wide or lift syringe, the tube or the jug cracks or leaks, or the tube slips off a tip: stop pushing, pull the hand plunger back to line 5, let go, wipe up, and replace or reprint that part before the next session.

**Younger children in the house (under 3):** bin any broken bit at once; keep the tip caps, the tube, the syringes and all the parts out of their reach. Never put the tube round a neck; keep the spare tubing with the scissors. Every printed part is bigger than 30 mm.

**In the story,** only grown-ups carry the heavy box on the stairs, with children off the stairs and away from the bottom step, and Signora Ines stays beside the rain tub. At home, children lift only the printed box, and the only water is the jug. The story's printer runs with children away from it: do the same at home.

**Clean-up (5 min), straight after the session (after the science on page 13; after Try this too if you do it):** pull the hand plunger back to line 5; over the sink, undo the joins and empty the thin syringe, the wide syringe, the lift syringe, the tube and the jug. Dry the parts, the table and the floor. Keep the printed parts and the syringes together and dry, out of reach of children under 3. Recycle clean, dry paper.

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none;width:auto}.page.comic .box.predict .choice-grid p{margin:0;text-align:center}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which one lifts the box higher? Point to A, B or C. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">

![](illustrations/guess-teo.svg)

**A** the wide one</div>
<div markdown="1">

![](illustrations/guess-mira.svg)

**B** the thin one</div>
<div markdown="1">

![](illustrations/guess-pia.svg)

**C** a tie</div>
</div>

**9–12:** "My guess: ___ lifts the box higher, because ___." Say it or write it.

The steps are on the next page.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build .n9{margin:0 0 1mm;padding-left:2mm}</style>

## Build it

<span class="reader">grown-up reads</span> **A grown-up stays beside you and the water the whole time.** A grown-up fills the jug to 500 ml. They stand it on both rails, at the end away from the holder, handle away from you. Hands off the stand until then. **Push only when the jug of water stands on both rails.** Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. **Steps 4 and 5: a grown-up holds the tube's free end deep in the water.** Read a seal at its edge nearest the tip.

![](illustrations/parts-7.svg)

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Push the lift syringe's plunger right in: its seal is on line 0.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** With its tip deep in the water, pull the thin syringe's plunger to line 5.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Push one end of the tube onto the thin syringe's tip, as far as it goes.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Tube's end under water, push the plunger slowly right in. Watch the bubbles: they stop before the plunger is right in.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** With that end still deep in the water, pull the plunger to line 5.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Over the jug, push the tube's wet end onto the lift syringe's tip.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Lines facing you, click the lift syringe into the holder: wings on top.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Press the tube down into the clip in front of the holder.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Pocket down, narrow end in front: slide the box in through the top gate.

</div>
</div>

**Stiff?** If a tube will not go onto a tip or into the clip, or the syringe will not click in, ask a <span style="white-space:nowrap">grown-up</span> to do it. Never force it. Pull a syringe only to line 5. **Wipe spills at once: a wet floor is slippery.**

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build .n9{margin:0 0 1mm;padding-left:2mm}</style>

## Try it 1: the thin syringe

<span class="reader">grown-up reads</span> **A grown-up stays beside you.** Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. **Push only when the jug of water stands on both rails.** Push slowly. Keep fingers off the box and the top bar. Stop pushing when the box touches the top bar. Hard to push? A grown-up helps. Pull back slowly; hard to pull? A grown-up helps. Read a seal at its edge nearest the tip.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-10.svg)

**10.** Check: the lift's seal on line 0, the thin syringe's seal on line 5.

</div>
<div markdown="1">

![](illustrations/try-11.svg)

**11.** Holding the thin syringe's barrel, push its plunger slowly right in.

</div>
<div markdown="1">

![](illustrations/try-12.svg)

**12.** Eyes level with the lift's seal: which line is its lower edge on?

</div>
<div markdown="1">

![](illustrations/try-13.svg)

**13.** Pull the thin plunger back to line 5. The box goes down.

</div>
</div>

Say it or write it in the thin row of your card (page 9). Between two lines? Say the nearer one. Hard to read? The numbers may be upside down. Count only the long numbered lines up from line 0, or read it with a grown-up. A bubble smaller than a pea under the lift's seal is normal (air from its dry tip): go on. A bubble as tall as one line or more, or not back on line 0? Stop: do the first row of If it doesn't work, page 10.

<div class="nine-twelve n9" markdown="1">

**9–12: three tries.** Do steps 10 to 13 three times in all.

</div>

**Pause here?** Pull the plunger back to line 5 first; a grown-up lifts the jug off. To go on, a grown-up stands it back on both rails. Another day? Empty the syringes and tube over the sink.

## Change to the wide syringe

**Pull the plunger back before you undo a join.** Check: the thin syringe's seal is back on line 5. Work over the jug. A grown-up can hold the tube's end deep in the water.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-14.svg)

**14.** Push the wide syringe's plunger right in.

</div>
<div markdown="1">

![](illustrations/try-15.svg)

**15.** With its tip deep in the water, pull the wide plunger to line 5.

</div>
<div markdown="1">

![](illustrations/try-16.svg)

**16.** Put the wide syringe down. Deep in the water, pull the tube off the thin syringe's tip.

</div>
<div markdown="1">

![](illustrations/try-17.svg)

**17.** Deep in the water, push the tube onto the wide syringe's tip, as far as it goes.

</div>
</div>

**Stiff?** If the tube will not come off or go on, a grown-up does it. Never force it.

**Stop if** the stand, the box, the thin, wide or lift syringe, the tube or the jug cracks or leaks, or the tube slips off a tip: stop pushing, pull the hand plunger back to line 5, let go and tell a grown-up. **Wipe spills at once: a wet floor is slippery.**

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build .n9{margin:0 0 1mm;padding-left:2mm}</style>

## Try it 2: the wide syringe

<span class="reader">grown-up reads</span> **A grown-up stays beside you.** Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. **Push only when the jug of water stands on both rails.** Push slowly; push the wide plunger with your palm. Keep fingers off the box and the top bar. Stop pushing when the box touches the top bar. Hard to push? A grown-up helps. Pull back slowly; hard to pull? A grown-up helps. Read a seal at its edge nearest the tip.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-18.svg)

**18.** Check: the lift's seal on line 0, the wide syringe's seal on line 5.

</div>
<div markdown="1">

![](illustrations/try-19.svg)

**19.** Holding the wide syringe's barrel, push its plunger slowly right in.

</div>
<div markdown="1">

![](illustrations/try-20.svg)

**20.** Eyes level with the lift's seal: which line is its lower edge on?

</div>
<div markdown="1">

![](illustrations/try-21.svg)

**21.** Pull the wide plunger back to line 5. The box goes down.

</div>
</div>

Say it or write it in the wide row of your card. Between two lines? Say the nearer one.

**Fair test:** the same lift, the same box and the same start, line 5, for both syringes. Only the hand syringe changes.

<div class="nine-twelve n9" markdown="1">

**9–12: three tries.** Do steps 18 to 21 three times in all. Put your three lines in order; the one in the middle is the middle value. **9–12: how far did your thumb go?** Use the ruler. On each hand syringe, measure from line 5 to line 0, in mm. Which push felt harder, thin or wide?

</div>

**Stop if** the stand, the box, the thin, wide or lift syringe, the tube or the jug cracks or leaks, or the tube slips off a tip: stop pushing, pull the hand plunger back to line 5, let go and tell a grown-up. **Wipe spills at once: a wet floor is slippery.**

**My results card**

| hand syringe | lift line, try 1 | try 2* | try 3* | middle value* | push (mm)* |
|---|---|---|---|---|---|
| **thin** |  |  |  |  |  |
| **wide** |  |  |  |  |  |

\* 9–12 only. Thin and wide one line apart? Normal: try both again, write the new lines.

### What did you find?

**Your guess:** A, B or C? Circle the one you guessed. A the wide one · B the thin one · C a tie. What happened?

Which syringe lifted the box higher: thin, wide, or neither? Keep your guess, even if it was wrong. What did it teach you? Why did the box stop there? Say it, then read page 11.

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Write it or say it, now, straight after your tries.  
**What did you see?** Which push felt harder? ____________  
**Claim:** ____________  
**Evidence:** middle values: thin, line ___; wide, line ___. Push: thin ___ mm; wide ___ mm.  
**Reasoning:** compare the two middle values in the lift line column. Why? ____________  

</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig,.g4 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg,.g4 figure.fig svg{max-height:none}.box.fix li{line-height:1.35}.page.build .n9{margin:0 0 1mm;padding-left:2mm}</style>

<style>.page.build .upside{transform:rotate(180deg)}.page.build .upside p{margin:0}.page.build .box.grown-up{column-count:1}</style>

::: fix If it doesn't work
A grown-up stays beside you. Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. Push only when the jug of water stands on both rails. Wipe spills at once: a wet floor is slippery.

- **A bubble as tall as one line or more under the lift's seal (smaller than a pea is normal), a springy push, or the seal does not go back to line 0?** Air is inside. **Pull the plunger back before you undo a join.** Pull the hand plunger back to line 5. Lift the box up to the gate and out. A grown-up lifts the tube out of the clip and pulls the lift syringe straight forward. Tip down, over the jug, pull the tube off its tip. Push the lift's plunger right in. A grown-up holds the tube's free end deep in the water: push the hand plunger slowly right in, then pull it back to line 5. Over the jug, push the tube's wet end onto the lift's tip. Click the lift back in, clip the tube, and put the box back in, pocket down. Bubbles to the end of the push, or the bubble comes back? The tube holds too much: a grown-up cuts a new 35 cm piece of any soft tube 4 mm inside.
- **The box stays up when you let go?** That is normal. Pull the hand plunger back to line 5.
- **The tube slips off or drips?** Stop pushing. Pull the hand plunger back to line 5 and let go. A grown-up wipes up and pushes the tube back on, as far as it goes. A bubble under the seal now? Do the first row. Slips off again? Stop for today; a grown-up cuts 1 cm off the stretched end, or a new 35 cm piece from the spare tubing.
- **The lift syringe wobbles?** Pull the hand plunger back to line 5. Lift the box out at the gate. A grown-up lifts the tube out of the clip, pulls the syringe straight forward, wraps one strip of paper once round its barrel, clicks it back in and clips the tube. Put the box back in. Still wobbles? Stop for today; a grown-up prints stand S before the next session. Will not click in? Stand L.
- **The box sticks or leans?** Pull the hand plunger back to line 5. Lift the box up to the gate and take it out to the front. Put it back in, pocket down, narrow end in front. Never force it.
- **You pulled past line 5, or the box touched the top bar?** Stop pushing. Move the hand plunger back to line 5 and start that try again. A bubble under the seal? Do the first row.
- **Very hard to push, and the box hardly rises?** Stop. Pull the hand plunger back to line 5. Tube bent flat under the holder? A grown-up unclips it, smooths the bend and clips it back. Still too hard to push or pull? A grown-up pushes or pulls with you. Never lean on the stand or the box.
:::

![](illustrations/names.svg){.comic}

::: grown-up What to expect (grown-up only, printed upside down)
<div class="upside" markdown="1">

Model estimates, not a bench test. With either syringe the lift's seal reaches about line 5 (between 4.5 and 5); the box rises about 25 to 29 mm. The thin plunger moves about 38 to 44 mm, the wide one about 15 to 17 mm, and the wide push feels harder. Sometimes the two lines differ by one: that is normal; try both again. With air in the tube, a bubble of about 3 to 4 ml shows under the lift's seal.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish p{margin:0 0 1.2mm}.why2{display:grid;grid-template-columns:52mm 52mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.why2 figure.fig svg{max-height:none}.why2 p{margin:0 0 1mm}.page.finish .box{margin-bottom:1.6mm}.page.finish .box p{margin:0 0 1mm}.page.finish .bubbles{grid-template-columns:1fr 1fr}section.page figure.fig.nat svg{width:auto;max-width:100%;height:auto;max-height:none}</style>


![](illustrations/mapmark.svg){.comic}

::: stamp Mark your map
<span class="reader">grown-up reads</span> Your finding goes on the map. In circle 10, draw the seal's line: thin and wide. Colour the trail to circle 11. **9–12:** add three words of your own about it.
:::

<div class="half-title">The science of the water lift</div>

::: why
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-thin.svg)

</div>
<div markdown="1">

![](illustrations/why-wide.svg)

</div>
<div markdown="1">

<span class="reader">6–8</span> Your lines match, or nearly: your **water** went into the lift. Water hardly **squashes**, so both lift the same.

</div>
</div>

**9–12:** The wide syringe holds more water in each mm of its barrel. So its plunger moves a shorter way for the same 5 ml. But it needs a harder push. Air squashes. Air in the tube makes the push springy. It shows as a bubble under the lift's seal.
:::

::: fix Try this too (optional, 10 min)
**A grown-up stays beside you.** Never put the tube or a syringe in your mouth; never suck or blow. Never point an open end at anyone. Keep faces away from joins and open ends. **Push only when the jug of water stands on both rails.** Keep fingers off the box and the top bar. Stop pushing when the box touches the top bar. Hard to push? A grown-up helps. **Pull the plunger back before you undo a join.** **Stop if** the stand, the box, the thin, wide or lift syringe, the tube or the jug cracks or leaks, or the tube slips off a tip: stop pushing, pull the hand plunger back to line 5, let go and tell a grown-up. Each try: the lift's seal on line 0, the hand syringe's seal on line 5. Push slowly. Read the lift's line. Pull the hand plunger back to line 5, never further. Put nothing on the box; never block the tube.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **6–8:** Your choice: push from line 5 to line 4, 3 or 2. Guess first: which line will the lift reach? Then: was your guess right?

</div>
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **9–12:** Choose one and name it. (a) How far you push: line 5 to 4, 3 or 2. (b) Line 5 to 3 with thin, then with wide: do the lift lines match again? Measure both pushes. Keep everything else the same. Guess first, then try it.

</div>
</div>

<span class="reader">grown-up reads</span> **Show someone.** Show someone your water lift. Ask them to guess first: thin or wide? **9–12:** explain to them why the wide push is shorter.

+++ page life

<style>.page.life .tile figure.fig svg{max-height:none}</style>

<div class="half-title">Pushed liquids in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-brakes.svg)

<span class="reader">grown-up reads</span> In a car, the brake pedal pushes liquid through a thin tube. The liquid makes the brakes grip the wheels.

</div>
<div class="tile" markdown="1">

![](illustrations/life-digger.svg)

<span class="reader">grown-up reads</span> A digger lifts its arm. It pushes oil into long cylinders.

</div>
<div class="tile" markdown="1">

![](illustrations/life-chair.svg)

<span class="reader">grown-up reads</span> A hairdresser pumps a pedal with one foot. Oil in the base lifts the chair.

</div>
<div class="tile" markdown="1">

![](illustrations/life-spider.svg)

<span class="reader">grown-up reads</span> A spider can push liquid into its legs to make them straight.

</div>
</div>

<div class="half-title">Follow the tube!</div>

Follow the tube from the wide syringe to the lift. Use your finger, then colour it. **9–12:** count the bends in the tube.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
