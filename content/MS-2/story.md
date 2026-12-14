---
exp_id: MS-2
title: "The Dripping Clock"
reading_scope: all-read-aloud
band: [6-8, 9-12]
week: 14
tier: core
difficulty: 2
session_minutes: {6-8: 44, 9-12: 56}
format: "16-page comic booklet (tools/booklet_format.py MS-2: page ladder 16); comic script: illustrations/make_comic.py (20 panels)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 16
  1: "cover: title, the water clock in the Hum Room's low sink (empty, no jet), Explorer's Question, facts"
  2: "What you need (who's who, parts tray from the CAD, Needed / Nice to have) + Grown-up check, part 1"
  3: "Grown-up check, part 2 (runs on from page 2)"
  4: "comic part 1, panels 1-4 (stopped clock, tower game, one filling: two turns T and L, both 20 mm)"
  5: "comic part 1, panels 5-8 (two holes, fill it again, Guess-then-Go, the joined bottles)"
  6: "comic part 1, panels 9-12 (three guesses on cards A, B, C) + Guess first! box"
  7: "Build your water clock, steps 1-6 and Ready + If it doesn't fit"
  8: "Try it 1: the scale, steps 7-13"
  9: "Try it 1: middle times, steps 14-15, hole 1 table, pause + If it doesn't work"
  10: "Try it 2: going on, hole widths, guess 2, the 2 x 2 grid, steps 16-20"
  11: "Try it 2: steps 21-25, hole 2 table, after the last run + If it doesn't work"
  12: "Your 2 x 2 grid, step 26, guess 2 compared, 9-12 Logbook (plot, CER) + help row"
  13: "comic part 2, panels 13-16 (the result appears: hole 1 times, the jet, hole 2, the rub-out impulse)"
  14: "comic part 2, panels 17-20 (keeps the guess, deeper water pushes harder, every turn fills again; Next Pull: the landing)"
  15: "Well done + mark the map (circle 12, trail to 13); the science of the water clock; Try this too + its grown-up box; Show someone"
  16: "Water and time in everyday life (4 tiles) + Spot the 5 differences (design/PAGE12_ROTATION.md week 12, S)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "tagged GROWN-UP READS: adult reads aloud; the 6-8 child points at a picture card A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "adult reads the step captions aloud; the child does the steps with the pictures"}
  - {id: try, reader: "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 lines alone"}
  - {id: life, reader: "adult reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # s3b-r5-MS-2: per child block, hard words and where each is first shown, prior knowledge, task demand (hand-written)
  - {block: "Explorer's Question p1", reader: "6-8 read aloud; 9-12 alone", hard_words: "drop (shown on p4 panel 4: two brackets of the same length on the scale)", prior: "a fair comparison", task: "listen; hold the question"}
  - {block: "comic p4-p6, p13-p14", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "turn (p4 panel 2, the tower game), T and L (p4 panels 3-4, the scale with its two brackets), millimetres (p4 panel 4), Fill line (p14 panel 19, the triangle on the scale), jet (p13 panel 14, drawn)", prior: "the joined bottles (p5 panel 8 thought picture)", task: "follow the pictures; three guesses on cards A, B, C"}
  - {block: "Guess first p6", reader: "grown-up reads the 6-8 lines; the child points at card A, B or C; 9-12 writes", hard_words: "the same / longer (the three cards: bars of equal or different length)", prior: "the children's cards in panels 10-12", task: "point and say a guess"}
  - {block: "Build and Try it p7-p11", reader: "grown-up reads each step aloud; the child does it with the picture", hard_words: "float, pointer, scale, slot, notches, stopper, tab (each first drawn in its step picture with its name on the strip; all on the p2 parts tray), stretch (p8 scale picture), middle time (p9 step 15 picture: the middle card framed)", prior: "timing with a phone stopwatch; the middle of three", task: "build, time three runs, order three numbers"}
  - {block: "Guess 2 p10", reader: "grown-up reads; the 6-8 child points at one of three bar pictures", hard_words: "save seconds (the dashed red gap between the hole 1 and hole 2 bars)", prior: "Try it 1 times", task: "point to one picture"}
  - {block: "2 x 2 grid p12", reader: "grown-up reads to 6-8 (helps with the subtraction); 9-12 alone", hard_words: "seconds saved (the bottom row of the grid)", prior: "the four middle times written forward on p9 and p11", task: "subtract twice, compare with guess 2"}
  - {block: "Logbook p12", reader: "9-12 alone", hard_words: "factor, level, interaction (each defined in the same block), steeper (the empty plot beside it)", prior: "the 2 x 2 grid above", task: "draw two lines, write claim, evidence, reasoning"}
  - {block: "Mark your map p15", reader: "grown-up reads; 6-8 draws", hard_words: "circle 12, trail (the map picture and the worked example beside the text)", prior: "the journey map", task: "draw in a circle, colour a trail"}
  - {block: "Why it works p15", reader: "6-8 two sentences read aloud; 9-12 alone", hard_words: "above the hole (the two cut-open tanks: water at 150 and at 80), interaction (defined on p12)", prior: "the child's own T and L times", task: "listen, compare the two pictures and their time bars"}
  - {block: "Try this too and Show someone p15", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "none new", prior: "the clock built on p7", task: "6-8 choose a hole and guess; 9-12 change one thing"}
  - {block: "Everyday life p16", reader: "grown-up reads the tiles to 6-8; 9-12 alone", hard_words: "water tower, sand timer (each tile's picture)", prior: "the sink at home", task: "listen and talk; spot 5 differences"}
reading_check:   # GENERATED by tools/reading_check.py MS-2 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 9, "p4 6-8": 57, "p5 6-8": 54, "p6 6-8": 38, "p6 9-12": 20, "p10 9-12": 69, "p12 9-12": 119, "p13 6-8": 59, "p14 6-8": 59, "p15 6-8": 53, "p15 9-12": 98, "p16 6-8": 11, "p16 9-12": 31}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 1.0, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 413, "sentences": 33, "max_sentence": 47, "fk": 4.7, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 151, "sentences": 10, "max_sentence": 29, "fk": 6.6, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 789, "sentences": 60, "max_sentence": 47, "fk": 4.7, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 57, "sentences": 9, "max_sentence": 8, "fk": 2.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 54, "sentences": 10, "max_sentence": 11, "fk": 0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 38, "sentences": 9, "max_sentence": 8, "fk": 0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 21, "sentences": 4, "max_sentence": 8, "fk": -1.7, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child points at a picture card A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 20, "sentences": 4, "max_sentence": 8, "fk": -0.1, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child points at a picture card A, B or C; 9-12 sentence alone"}
    - {"page": 7, "block": "Grown-up check", "band": "adult", "words": 180, "sentences": 13, "max_sentence": 47, "fk": 4.1, "note": "adult helper"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 102, "sentences": 14, "max_sentence": 27, "fk": 1.5, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 107, "sentences": 11, "max_sentence": 16, "fk": 2.5, "note": "adult reads the step captions aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 243, "sentences": 17, "max_sentence": 47, "fk": 4.7, "note": "adult helper"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 185, "sentences": 20, "max_sentence": 16, "fk": 3.6, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 260, "sentences": 34, "max_sentence": 21, "fk": 1.8, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 169, "sentences": 20, "max_sentence": 17, "fk": 2.9, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 10, "block": "Try it steps", "band": "9-12", "words": 69, "sentences": 9, "max_sentence": 13, "fk": 3.5, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 239, "sentences": 18, "max_sentence": 47, "fk": 4.4, "note": "adult helper"}
    - {"page": 10, "block": "Try it steps", "band": "gu-reads", "words": 166, "sentences": 18, "max_sentence": 21, "fk": 2.9, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 11, "block": "Grown-up check", "band": "adult", "words": 74, "sentences": 8, "max_sentence": 15, "fk": 2.0, "note": "adult helper"}
    - {"page": 11, "block": "If it doesn't work", "band": "gu-reads", "words": 238, "sentences": 25, "max_sentence": 47, "fk": 2.6, "note": "adult helper, reading it with the child"}
    - {"page": 11, "block": "Try it steps", "band": "gu-reads", "words": 122, "sentences": 14, "max_sentence": 15, "fk": 3.5, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 12, "block": "Try it steps", "band": "6-8", "words": 36, "sentences": 5, "max_sentence": 12, "fk": 1.0, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 12, "block": "Logbook", "band": "9-12", "words": 119, "sentences": 13, "max_sentence": 18, "fk": 3.4, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 12, "block": "Grown-up check", "band": "adult", "words": 44, "sentences": 3, "max_sentence": 25, "fk": 4.1, "note": "adult helper"}
    - {"page": 12, "block": "If it doesn't work", "band": "gu-reads", "words": 37, "sentences": 4, "max_sentence": 11, "fk": 3.6, "note": "adult helper, reading it with the child"}
    - {"page": 12, "block": "Try it steps", "band": "gu-reads", "words": 43, "sentences": 5, "max_sentence": 19, "fk": 5.1, "note": "numbered steps tagged GROWN-UP READS: adult reads aloud, child does; every step has a picture"}
    - {"page": 13, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 59, "sentences": 12, "max_sentence": 8, "fk": 1.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 14, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 59, "sentences": 9, "max_sentence": 9, "fk": 3.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 15, "block": "Mark your map", "band": "6-8", "words": 22, "sentences": 3, "max_sentence": 9, "fk": 2.8, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
    - {"page": 15, "block": "Why it works", "band": "6-8", "words": 24, "sentences": 3, "max_sentence": 11, "fk": 2.8, "note": "child 6-8 read-aloud (two sentences); 9-12 lines alone"}
    - {"page": 15, "block": "Try this too", "band": "6-8", "words": 29, "sentences": 6, "max_sentence": 9, "fk": -0.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 15, "block": "Mark your map", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": -0.7, "note": "tagged GROWN-UP READS: adult reads aloud; the 6-8 child draws"}
    - {"page": 15, "block": "Why it works", "band": "9-12", "words": 65, "sentences": 5, "max_sentence": 16, "fk": 6.0, "note": "child 6-8 read-aloud (two sentences); 9-12 lines alone"}
    - {"page": 15, "block": "Try this too", "band": "9-12", "words": 25, "sentences": 3, "max_sentence": 15, "fk": 2.3, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 15, "block": "Grown-up check", "band": "adult", "words": 242, "sentences": 18, "max_sentence": 47, "fk": 4.5, "note": "adult helper"}
    - {"page": 16, "block": "Everyday life tiles", "band": "6-8", "words": 56, "sentences": 8, "max_sentence": 10, "fk": 1.7, "note": "adult reads aloud to 6-8; 9-12 alone"}
    - {"page": 16, "block": "page text", "band": "6-8", "words": 11, "sentences": 3, "max_sentence": 5, "fk": -0.2, "note": "page text"}
    - {"page": 16, "block": "page text", "band": "9-12", "words": 31, "sentences": 6, "max_sentence": 9, "fk": 2.8, "note": "page text"}
---

+++ page cover

<p class="adv">Adventure 12 · Water Upstairs · MS-2 Measuring</p>

# The Dripping Clock

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Does the same drop always take the same time?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

<style>.page.bom .box.grown-up{line-height:1.35}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.comic}

**Needed:** **Plastic bottles:** 2, never glass, never cut. **The big bottle:** 1.5 L or 2 L, filled to the top, cap screwed on tight; round, about 80–110 mm wide. It lies on the foot and holds the clock steady. **The pouring bottle:** 1 L or more, any shape: the runs use about 0.85 L. **Water:** cool tap water, about 1 L for the runs, plus enough to fill the big bottle. **A timer:** a phone's stopwatch. **Where:** a kitchen sink with a flat floor, at least 350 × 220 mm. Check it before you print: a ruler laid across the floor, both ways, touches it all along. A small, sloped, rounded or ridged sink can't hold the clock steady.

**Nice to have:** a pencil, a ruler (sink check), a cloth or kitchen paper (spills), journey map (circle 12), coloured pencils, paper (a spare Logbook), yoghurt pots (small parts).

::: grown-up Grown-up check
**Stay beside the sink for the whole session. A grown-up stays with the child all the time.** Essential: up to page 15. Try this too is optional, about 10 min, another day; page 16 too. Pause? After Try it 1: let the tank run empty, then lift off the big bottle. Pause only on the same day. **Times:** print about 2.9 h, about 99 g of PLA (model estimate, water-tight settings), at least a day ahead; test fit 2 min and leak test 8 min; set out 3 min; session 36 min (6–8), 48 min (9–12); clean-up 5 min.

**Printing is a grown-up job.** Use a ventilated room; children stay away from the running printer. Print files: `dist/print/MS-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. Before slicing, set for the whole plate: wall loops 5, top and bottom shell layers 5, seam Back. The tank and the float must hold water.

**Clear the prints:** peel off any thin flat edge with your fingers and bin it. Look through both holes: they must be round and open. Strings inside? Rinse them out. Never push anything into a hole: it would change its size.

**Test fit (2 min),** right after printing, so a reprint is done before session day: push each stopper into each hole's socket, its tab away from the tank; push the scale's two feet into the notches in the tank's rim; stand the pointer in the float's slot. Put the float in the empty tank and the scale over it: the pointer must slide freely, and its top must show just above the scale's slot. Lay the big bottle in the dip between the foot's two ribs, along them, with its middle at the ribs' marks: it must not touch the tank. There are no S, M or L sizes: a part that fails is printed again.

**Leak test (8 min), the same day, in the empty sink.** Lay the full big bottle in the dip between the ribs first. Push a stopper into each hole's socket until it stops. Pour water into the tank until the pointer's top reaches the Fill line, and wait 1 minute. Pull out one stopper and let the tank run empty. Swap the two stoppers and test again.

**After the leak test:** a few drops are fine. Water out of the top of a socket: push its stopper in until it stops. Still runs: print a new stopper.
:::

+++ page bom adult adult2

::: grown-up
Water coming through the wall or the floor: print a new tank. If water reaches the rim before the pointer reaches the Fill line, the float has let water in: print a new float. Don't use a part that failed until its new print is ready. **A new part is printed before the next session, never during it.** Let the tank run empty before you lift off the big bottle.

**Check before every session:** the tank, its foot, ribs and notches, the scale and its feet, the float, the pointer, both stoppers and both bottles. Bin any part that is cracked or broken, and print a new one before the next session.

**On the day (3 min).** Dry the floor by the sink. Empty the sink and keep the drain open. Fill the pouring bottle with about 1 L of cool tap water. Put the phone on a dry spot beside the sink, never in it. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. The child's hands stay off the clock while you place a part, move a stopper or pour. While the water is timed, nobody touches the tank, its foot or the bottle.

**You do:** print and test the parts; lay the big bottle on and lift it off; push the stoppers in and pull them out; pour; write the times (ages 9–12: the child writes them); lift and empty the tank. **The child does:** guesses; puts the pointer, the float and the scale together; counts "3, 2, 1, go!"; watches the pointer; works the timer with dry hands; finds the middle times; compares. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody leans on the sink, the tank or the bottle.

**Small parts:** every printed part is more than 30 mm long. The pouring bottle's cap is a small part: put it away. The big bottle's cap stays screwed on. **Younger children in the house (under 3): bin any broken bit (a snapped pointer tip, stopper tip, scale foot or rib, or a cracked piece of the tank), and keep all the parts and the bottle caps out of their reach.** Never leave water in the sink, the tank or the pouring bottle.

**Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

**Water:** work only in the empty sink, with the drain open. Nobody drinks the water. The tank is never a cup. Wipe spills at once: a wet floor is slippery. If the tank tips, let it fall into the sink; don't catch it. **In the story,** Signora Ines stays beside the sink, and she prints the parts: at home, printing is your job, with children away from the running printer.

**What to expect (for you only; estimates, not measured):** hole 1: T about 9–14 s, L about 12–20 s. Hole 2: T about 4–5 s, L about 5–7 s. Hole 2 saves more seconds at L than at T.

**Clean-up (5 min):** let the tank run empty. Lift off the big bottle with both hands. Lift off the scale, and lift out the pointer. Pull out hole 1's stopper by its tab. Tip the tank over the sink, so the float and the last water slide out. Empty the pouring bottle. Dry the tank, both bottles, all the parts and the floor. Check that no water is left in the sink. Keep the clock parts together, out of reach of children under 3. Bin broken bits. Keep the big bottle closed for next time (its water is not for drinking), or empty and recycle it.

**Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" Let the times surprise you both. Ask: "What did your times show that you didn't expect?" Smallest hint first: "Watch the jet." Let the child explain first. Link back: "Why must the top of the tank stay open?" Next time, ask: "How could you make a fair turn with water?" Step in at once for safety.
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.g3c{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;text-align:center}.g3c figure.fig{margin:0}.g3c figure.fig svg{max-height:none}.g3c p{margin:0}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Will T and L take the same time? Point to A, B or C. Say it or write it.

<div class="g3c" markdown="1">
<div markdown="1">

![](illustrations/guess-a.svg)

</div>
<div markdown="1">

![](illustrations/guess-b.svg)

</div>
<div markdown="1">

![](illustrations/guess-c.svg)

</div>
</div>

**Ages 9–12:** "My guess: ___, because ___." Say it or write it.

**Grown-up:** ask "Why do you think so?" Every guess is fine.
:::

+++ page build

<style>.page.build h2{margin-top:0;margin-bottom:1.2mm}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g4 p,.g5 p{margin:0 0 .6mm}.two{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.page.build table{margin:1mm 0}.page.build td{height:7mm;padding:.4mm 1.5mm}.page.build .box{margin:1.5mm 0}.page.build .box.grown-up{column-count:1}.page.build .box.grown-up p{margin:0}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1.5mm 4.2mm}.page.build td:nth-child(n+2){min-width:24mm}.g4 figure.fig svg,.g5 figure.fig svg,.two figure.fig svg{max-height:none}.g2s{display:grid;grid-template-columns:repeat(3,38mm);gap:3mm;margin:0 0 1mm}.g2s figure.fig{margin:0}.g2s figure.fig svg{max-height:none}</style>

## Build your water clock

::: grown-up Grown-up: before you start
Stiff push or a fiddly fit? A grown-up holds the part steady, or does the step. Build in the empty sink, with the drain open. No water goes in yet. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it. While a grown-up stands the tank or lays on the bottle, the child's hands stay off the clock. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Then lift off the big bottle with both hands.
:::

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1. Grown-up:** stand the tank on the flat sink floor, holes towards the drain. It must not rock.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2. Grown-up:** with both hands, lay the full big bottle along the ribs, in their dip. Its middle at the marks.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Stand the pointer in the float's slot, its foot down, right to the bottom.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Holding the float, pointer up, let it down onto the tank's three small steps.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Lower the scale so the pointer comes up through its slot. The lines face you.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Push the scale's two feet down into the rim's notches until they stop.

</div>
<div markdown="1" style="grid-column:span 2">

![](illustrations/ready.svg)

**Ready?** The pointer stands straight, its top just above the scale's slot.

</div>
</div>

::: fix If it doesn't fit (no water in the tank)
- **The tank or the bottle rocks?** A grown-up lifts off the big bottle with both hands, moves the empty tank to a flatter place and lays the bottle back in the dip. Still rocks? Stop: use a flatter sink.
- **The pointer sticks or leans?** Lift off the scale. Dry the pointer and the scale's slot. Push the pointer right to the bottom of the float's slot. Still sticks? A grown-up prints a new pointer before the next session.
- **The scale won't go down?** Dry the notches. Don't force it. A grown-up prints a new scale before the next session.
:::

+++ page build

## Try it 1: two turns from one filling

<span class="reader">grown-up reads</span> T and L are two stretches of the scale. T is the drop from 150 to 130. L is the drop from 80 to 60. Both drops are 20 mm. The numbers show how many mm the water is above the hole. The pointer falls just as far as the water. Watch the jet in every run: is it longer at T or at L? ☐ T ☐ L. You time three runs and keep the middle time of three: one tap can be late.

::: grown-up Grown-up: for every run
**Without the big bottle, the tank tips over very easily. The big bottle comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. While a grown-up moves a stopper or pours, the child's hands stay off the clock. Whenever you push in or pull out a stopper, your other hand holds the foot. While the water is timed, nobody touches the tank, its foot or the bottle. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody drinks the water. Pour slowly, down the tank's wall; a little above the Fill line is fine. Put the pouring bottle down before "go!". If the tank tips, let it fall into the sink; don't catch it. Wipe spills at once: a wet floor is slippery. Keep the phone dry, beside the sink, never in it. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.
:::

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-scale.svg)

Tap as the pointer's top passes each line. A helper writes T's time before 80.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7. Grown-up:** push a stopper into hole 2 (2 dots), tab outwards.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8. Grown-up:** push the other stopper into hole 1 (1 dot).

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9. Grown-up:** pour until the pointer's top reaches the Fill line.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** The child counts "3, 2, 1, go!". **Grown-up:** pull hole 1's stopper straight up.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Time T: tap at 150 and at 130. A helper writes it and sets the timer to 0.0.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Time L: tap at 80 and at 60.

</div>
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Pointer under 60? Do steps 8 to 12 two more times.

</div>
</div>

+++ page build

## Try it 1: find the middle times

<span class="reader">grown-up reads</span> After the third run, hole 1 stays open: the tank runs empty. T is the drop from 150 to 130. L is the drop from 80 to 60.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-14.svg)

**14.** Put T's three times in order, smallest first.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Write the middle one in the middle time box. Do 14 and 15 for L.

</div>
</div>

Write one number after the dot: 4.56 is 4.6.

| hole 1 | run 1 (s) | run 2 (s) | run 3 (s) | middle time (s) |
|---|---|---|---|---|
| **T** | | | | |
| **L** | | | | |

Write the two middle times in the grid on page 12 too.

**Your guess: A, B or C?** A: the same. B: T takes longer. C: L takes longer. **What do your middle times show? Are the two turns fair?**

Pause here? Let the tank run empty, then a grown-up lifts off the big bottle with both hands. Empty the pouring bottle and check no water is left in the sink. Pause only on the same day. The clock stays in the empty sink: keep children under 3 away from it.

::: fix If it doesn't work
- **Your times don't match your guess?** Nothing is broken. Keep both: a guess that doesn't fit shows you something new. Then try hole 2.
- **Water comes out of the top of a socket while you fill?** A grown-up pushes its stopper in until it stops.
- **The stopper won't go in, or it falls out?** A grown-up dries it and pushes it in again, the other hand on the foot. Still loose? A grown-up prints a new stopper before the next session.
- **Water runs from a stopper, or through the wall?** Stop. Let the tank run empty. A grown-up pulls out that stopper, with the other hand on the foot, dries it and pushes it in again. Still runs, or a wall leaks? A grown-up prints a new part before the next session.
- **Water reaches the rim before the pointer reaches the Fill line?** Stop pouring. Pull out one stopper and let the tank run empty. Stop for today: the float has let water in. A grown-up prints a new float before the next session.
- **Times jump about?** Keep your eyes level with the line. Tap just as the pointer's top passes it. Missed a line? Do that run again. Can't tap in time? Say "Now!", and a grown-up taps. <!-- idiom-ok -->
- **The pointer stops or sticks?** Let the tank run empty. Lift off the scale. Dry the pointer and the scale's slot, and try again. It stops just under 60 at the end of a run? That is normal: the float rests on its steps.
:::

+++ page build

## Try it 2: the other hole

<span class="reader">grown-up reads</span> **Going on?** Grown-up: dry the floor and fill the pouring bottle again. After a pause, with both hands, lay the full big bottle back in the dip between the ribs, along them. The child's hands stay off the clock until it lies still.

Can a wider hole make T and L fair? Hole 1 is about 1.5 mm wide. Hole 2 is about 2.5 mm wide. **Guess first!** Where will hole 2 save more seconds? At T, at L, or the same? Point to one.

<div class="g2s" markdown="1">
<div markdown="1">

![](illustrations/guess2-t.svg)

</div>
<div markdown="1">

![](illustrations/guess2-l.svg)

</div>
<div markdown="1">

![](illustrations/guess2-same.svg)

</div>
</div>

Blue bar: hole 1's time. Green bar: hole 2's time. Red dashes: the seconds hole 2 saves.

You change two things: the **hole** (1 or 2) and the **stretch** (T: 150 to 130, or L: 80 to 60). Keep the tank, the Fill line and the 20 mm drop the same. That makes four boxes: a **2 × 2 grid**. A fair test changes one thing at a time: each box differs from the next in one thing.

**Ages 9–12:** "My guess: more at ___, because ___." Say it or write it.

::: grown-up Grown-up: for every run
**Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. While a grown-up moves a stopper or pours, the child's hands stay off the clock. Whenever you push in or pull out a stopper, your other hand holds the foot. While the water is timed, nobody touches the tank, its foot or the bottle. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody drinks the water. Pour slowly, down the tank's wall. Put the pouring bottle down before "go!". If the tank tips, let it fall into the sink; don't catch it. Wipe spills at once: a wet floor is slippery. Keep the phone dry. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.
:::

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-16.svg)

**16. Grown-up:** push the loose stopper into hole 1 (1 dot), tab outwards.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17. Grown-up:** press hole 2's stopper down, tab outwards.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18. Grown-up:** hole 2 open? Push its stopper back into hole 2.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19. Grown-up:** pour until the pointer's top reaches the Fill line.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** The child: "3, 2, 1, go!". **Grown-up:** pull hole 2's stopper straight up.

</div>
</div>

+++ page build

## Try it 2: your times

<span class="reader">grown-up reads</span> T is the drop from 150 to 130. L is the drop from 80 to 60. A helper writes each time and sets the timer back to 0.0. With hole 2, write fast or say it aloud.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Time T: tap at 150 and at 130. Be quick!

</div>
<div markdown="1">

![](illustrations/step-22.svg)

**22.** Time L: tap at 80 and at 60.

</div>
<div markdown="1">

![](illustrations/step-23.svg)

**23.** Pointer under 60? Do steps 18 to 22 two more times.

</div>
<div markdown="1">

![](illustrations/step-24.svg)

**24.** Put each row's three times in order.

</div>
<div markdown="1">

![](illustrations/step-25.svg)

**25.** Write each middle one in the middle time box.

</div>
</div>

Write one number after the dot: 4.56 is 4.6.

| hole 2 | run 1 (s) | run 2 (s) | run 3 (s) | middle time (s) |
|---|---|---|---|---|
| **T** | | | | |
| **L** | | | | |

Write the two middle times in the grid on the next page too.

::: grown-up Grown-up: after the last run
Let the tank run empty. **Only then** lift off the big bottle with both hands. Lift off the scale, and lift out the pointer. Pull out hole 1's stopper by its tab. Tip the tank over the sink, so the float and the last water slide out. Empty the pouring bottle. Dry the tank, both bottles, all the parts and the floor with a cloth. Check that no water is left in the sink.
:::

::: fix If it doesn't work
**Without the big bottle, the tank tips over very easily. The big bottle comes off only when the tank is empty.** Never move a tank that holds water. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

- **Times jump about?** Keep your eyes level with the line. Tap just as the pointer's top passes it. Missed a line? Do that run again. Can't tap in time? Say "Now!", and a grown-up taps. <!-- idiom-ok -->
- **The pointer stops or sticks?** Let the tank run empty. Lift off the scale. Dry the pointer and the scale's slot, and try again. It stops just under 60 at the end of a run? That is normal: the float rests on its steps.
- **The water stops, or the jet is bent?** A grown-up pulls out the other stopper, the other hand on the foot, and lets the tank run empty. Then they lift off the big bottle with both hands, lift the tank out and rinse the hole. Never push anything into it. Still blocked? Print a new tank for the next session.
:::

+++ page build

## Try it 2: your 2 × 2 grid

<span class="reader">grown-up reads</span> Your four middle times. T is 150 to 130, L is 80 to 60.

| middle times (s) | T | L |
|---|---|---|
| **hole 1** | | |
| **hole 2** | | |
| **seconds hole 2 saved** | | |

<span class="reader">grown-up reads</span> **26.** Work out the seconds hole 2 saved: hole 1's time minus hole 2's time, for T and for L. Ages 6–8: a grown-up helps with the subtraction.

<span class="reader">grown-up reads</span> **Your guess was: more at T, more at L, or the same? Is it what you found?** Which numbers show you? Did hole 2 make T and L equal?

<div class="nine-twelve" markdown="1">

**Ages 9–12: Logbook.** Each thing you changed is a **factor**: the hole and the stretch. Each factor has two **levels**. If one factor's effect depends on the other factor's level, that is an **interaction**. Put a dot for each middle time above T and above L. Join the two dots of each hole, and write 1 or 2 at the end of its line. If one line is clearly steeper than the other, there is an interaction.

<div class="two" markdown="1">
<div markdown="1">

![](illustrations/plot.svg)

![](illustrations/plot-howto.svg)

</div>
<div markdown="1">

**What did you see?** ______________

**Claim:** Does the same drop always take the same time? ______________

**Evidence:** compare the T column with the L column, and the seconds saved: ______________

**Reasoning:** what did the jet do at T and at L? Why? ______________

Say it or write it.

</div>
</div>
</div>

::: fix If it doesn't work
- **The seconds saved at T and L are nearly the same?** Nothing is broken: a late tap can hide a small difference. Keep your numbers, and write what you found. Your two lines are then nearly parallel.
:::

::: grown-up Grown-up: before you turn the page
Ask: "Why do you think your T and L times came out as they did?" and "Which of your numbers made you change your mind?" Listen; don't give the answer. The comic on the next pages shows one idea: compare it with the child's.
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .why3{display:grid;grid-template-columns:38mm 38mm 1fr;gap:3mm;align-items:center}.why3 figure.fig{margin:0}.why3 figure.fig svg{max-height:none}.why3 p{margin:0 0 1mm}.mk{display:grid;grid-template-columns:1fr 46mm;gap:3mm;align-items:center}.mk figure.fig{margin:0}.mk figure.fig svg{max-height:none}.mk p{margin:0 0 1mm}.page.finish .box.grown-up{column-count:1;margin:2mm 0 1mm;padding:2mm 3.2mm}.page.finish .box.grown-up p{margin:0}.page.finish .bubbles{margin-top:1mm}</style>

<div class="half-title">Well done! The last circle of Water Upstairs</div>

::: stamp Mark your map
<div class="mk" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Draw what you saw in circle 12. Colour the trail to circle 13. Water pushes back, and we can make it work. (9–12: add three words, such as "my long jet".)

</div>
<div markdown="1">

![](illustrations/stamp.svg)

</div>
</div>
:::

::: why Why it works
<div class="why3" markdown="1">
<div markdown="1">

![](illustrations/why-full.svg)

</div>
<div markdown="1">

![](illustrations/why-low.svg)

</div>
<div markdown="1">

**The more water above the hole, the faster it comes out.** **So L takes longer than T. But both drops are the same length.**

**Ages 9–12:** Hole 2 saves time at T and at L, and more seconds at L. Hole 2 lets about three times as much water out at any depth. So every time drops to about a third, and L, the longest, loses the most seconds. So the hole's effect in seconds depends on the stretch: that is an interaction. Hole 2 doesn't make T and L equal.

</div>
</div>
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

**Try this too: design a fair turn!** <span class="reader">grown-up reads</span> Choose hole 1 or 2, and T or L. Guess the time. Then time two turns. Do they match?

</div>
<div class="tbubble" markdown="1">

**Try this too. 9–12:** Change one thing: the hole, or the drop (150 to 80 against 130 to 60). Keep the rest the same. Guess, then time three runs.

</div>
</div>

::: grown-up Grown-up: for Try this too
Set up the clock in the empty sink, drain open. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move a tank that holds water. You push a stopper into each hole, fill to the Fill line for each turn, and pull one stopper out on "go". While a grown-up moves a stopper or pours, the child's hands stay off the clock. Whenever you push in or pull out a stopper, your other hand holds the foot. Use only cool tap water. Never push anything into a hole or make a new hole. Nobody drinks the water. Wipe spills at once: a wet floor is slippery. Keep the phone dry. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands. **After the last run:** let the tank run empty; only then lift off the big bottle with both hands. Empty the pouring bottle, dry the parts and the floor, and check that no water is left in the sink.
:::

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.life .tile{padding:1.5mm 2mm}.page.life .tile figure.fig svg{max-height:none}</style>

<div class="half-title">Water and time in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-pot.svg)

<span class="reader">grown-up reads</span> Long ago, a pot with a hole was a clock. The water ran out slowly.

</div>
<div class="tile" markdown="1">

![](illustrations/life-sink.svg)

<span class="reader">grown-up reads</span> A full sink drains fast at first. When it is nearly empty, it drains slowly.

</div>
<div class="tile" markdown="1">

![](illustrations/life-tower.svg)

<span class="reader">grown-up reads</span> Water towers stand up high. So the water pushes hard through the pipes.

</div>
<div class="tile" markdown="1">

![](illustrations/life-sand.svg)

<span class="reader">grown-up reads</span> An hourglass is not like this. Its grains run out at one speed.

</div>
</div>

<span class="reader">grown-up reads</span> **Show someone.** Show someone your clock. Ask them to guess first. **9–12:** ask them which stretch takes longer, T or L. Then explain your four middle times.

<div class="half-title">Spot the 5 differences!</div>

Spot the 5 differences. Circle each one. **9–12:** which changes would make the turn last longer? Why?

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
