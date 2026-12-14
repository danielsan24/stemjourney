---
exp_id: FL-3
title: "The Diving Squeeze"
band: [6-8, 9-12]
week: 10
tier: core
difficulty: 2
session_minutes: {6-8: 45, 9-12: 50}
reading_scope: all-read-aloud
format: "12-page comic booklet (design/BOOKLET_TEMPLATE.md); words from content/FL-3/script.md; comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (diver renders from experiments/FL-3/cad/fl_3.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 12
  1: "cover: title, cover picture (Pia holds her capped bottle of water with the three numbered divers floating apart inside, both hands round it; Ines beside her; no race), Explorer's Question, facts with Guess · Watch · Explain"
  2: "What you need: who's who, parts tray from the CAD (diver 1, 2, 3), Needed / Nice to have strip, Grown-up check"
  3: "comic part 1, panels 1-4 (Pia's fish dives and rises; Signora Rosa's soft squeeze does nothing; can you make one for a soft squeeze?)"
  4: "comic part 1, panels 5-8 (Ines's question; Ines prints three divers; Mira's recall; count the rings; 3, 2 and 1 rings)"
  5: "comic part 1, panels 9-12 (which diver dives first; three guesses held by the guessers; hand-off) + Guess first!"
  6: "Get ready, steps 1-5, and how to count the rings"
  7: "Try it 1 (two divers in the jug) and Try it 2 (the same two in the bottle, result hidden; then emptied), steps 6-15 + If it doesn't work"
  8: "Try it 3 (set the three divers), Try it 4 (the race, result hidden), steps 16-27, Logbook (9-12) with Mira's first row, What to expect (grown-up, upside down)"
  9: "comic part 2, panels 13-16 (the full diver stays down, the big-air diver will not dive; somewhere in between; the race; Mira keeps both lines)"
  10: "comic part 2, panels 17-20 (one ring less: why; Rosa's diver set to 1 ring; it dives and comes back up; Next Pull)"
  11: "Well done + mark the map (circle 9); The science of diving (two diagrams, two sentences, 9-12 CER); Try this too; Show someone"
  12: "Diving in everyday life (4 tiles) + Join the dots at the kitchen sink (type J)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 CER alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # fx-FL-3-1 (judge E r1 #22): per child block, hard words and their support, prior knowledge, task demand (hand-written; not generated)
  - {block: "comic p3-p5, p9-p10", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "diver (a printed fish first, then the three divers drawn), squeeze (two hands round the bottle in every squeeze panel), ring (p4 panel 7-8 shows the rings above the water), bubble (p10 close-up with the dotted air), takes up less room (said after the picture of the smaller bubble)", prior: "a bottle of water, floating and sinking; the same weight floats higher when bigger (restated in Mira's bubble p4, no earlier episode needed)", task: "follow the story; hold a guess (p5)"}
  - {block: "Guess first p5", reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 writes", hard_words: "dive (the race picture cards A-C)", prior: "the three divers with 3, 2, 1 rings (p4 panel 8)", task: "choose one of three pictures and say why"}
  - {block: "Logbook p8", reader: "9-12 alone", hard_words: "run (one race), rings showing (Mira's first row filled in)", prior: "counting rings (p6 ring picture)", task: "fill a 3 x 3 table, three races"}
  - {block: "Mark your map p11", reader: "grown-up reads; 6-8 draws", hard_words: "circle 9 (the map picture above)", prior: "the journey map", task: "draw three things in a circle (Example shown)"}
  - {block: "Why it works p11", reader: "6-8 two sentences read aloud; 9-12 CER alone", hard_words: "squeeze, bubble smaller (two cut-away pictures, dotted air, the dashed line for the old level), less room, sinks; 9-12: spare air, pushes aside (explained in the same sentence)", prior: "the child's own race and ring counts (Logbook, step 25)", task: "6-8 say an idea first; 9-12 write claim, evidence, reasoning, then check"}
  - {block: "Try this too p11", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "halfway (picture-free: Teo's question)", prior: "setting rings (p8)", task: "6-8 one choice and a guess; 9-12 choose rings, guess the order, race"}
  - {block: "Everyday life p12", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "bag of air, tanks, squashes (each with its tile picture)", prior: "the diver's bubble", task: "listen and talk; join 20 dots"}
reading_check:   # GENERATED by tools/reading_check.py FL-3 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 11, "p3 6-8": 59, "p4 6-8": 55, "p5 6-8": 40, "p5 9-12": 26, "p8 9-12": 35, "p9 6-8": 60, "p10 6-8": 59, "p11 6-8": 37, "p11 9-12": 159, "p12 6-8": 16}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 11, "sentences": 1, "max_sentence": 11, "fk": 3.7, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 515, "sentences": 46, "max_sentence": 32, "fk": 4.9, "note": "adult helper"}
    - {"page": 3, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 59, "sentences": 12, "max_sentence": 8, "fk": 0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 4, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 55, "sentences": 11, "max_sentence": 7, "fk": 2.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 4}
    - {"page": 5, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 40, "sentences": 12, "max_sentence": 6, "fk": -0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 5, "block": "Guess first!", "band": "6-8", "words": 28, "sentences": 7, "max_sentence": 6, "fk": -0.1, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 5, "block": "Guess first!", "band": "9-12", "words": 26, "sentences": 4, "max_sentence": 9, "fk": 0.1, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Try it steps", "band": "6-8", "words": 13, "sentences": 2, "max_sentence": 9, "fk": 1.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 6, "block": "Try it steps", "band": "gu-reads", "words": 101, "sentences": 10, "max_sentence": 18, "fk": 3.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 7, "block": "Try it steps", "band": "6-8", "words": 10, "sentences": 1, "max_sentence": 10, "fk": 2.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 7, "block": "If it doesn't work", "band": "gu-reads", "words": 228, "sentences": 31, "max_sentence": 17, "fk": 2.4, "note": "adult helper, reading it with the child"}
    - {"page": 7, "block": "Try it steps", "band": "gu-reads", "words": 158, "sentences": 19, "max_sentence": 21, "fk": 3.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 8, "block": "Logbook", "band": "9-12", "words": 35, "sentences": 6, "max_sentence": 13, "fk": 3.9, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 139, "sentences": 10, "max_sentence": 30, "fk": 5.3, "note": "adult helper"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 155, "sentences": 24, "max_sentence": 13, "fk": 2.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 60, "sentences": 13, "max_sentence": 10, "fk": 1.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 10, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 59, "sentences": 12, "max_sentence": 8, "fk": 1.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 11, "block": "Mark your map", "band": "6-8", "words": 43, "sentences": 6, "max_sentence": 10, "fk": 2.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 11, "block": "Why it works", "band": "6-8", "words": 37, "sentences": 5, "max_sentence": 11, "fk": 2.3, "note": "child 6-8 read-aloud (two sentences); 9-12 CER alone"}
    - {"page": 11, "block": "Try this too", "band": "6-8", "words": 58, "sentences": 11, "max_sentence": 8, "fk": -0.1, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 11, "block": "Mark your map", "band": "9-12", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 0.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 11, "block": "Why it works", "band": "9-12", "words": 125, "sentences": 15, "max_sentence": 18, "fk": 4.1, "note": "child 6-8 read-aloud (two sentences); 9-12 CER alone"}
    - {"page": 11, "block": "Try this too", "band": "9-12", "words": 27, "sentences": 4, "max_sentence": 10, "fk": 1.9, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 12, "block": "Everyday life tiles", "band": "6-8", "words": 57, "sentences": 11, "max_sentence": 9, "fk": 3.0, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 12, "block": "page text", "band": "6-8", "words": 16, "sentences": 3, "max_sentence": 7, "fk": 2.0, "note": "page text"}
---

+++ page cover

<p class="adv">Water Upstairs · Diving · FL-3</p>

# The Diving Squeeze

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
What does a squeeze do to a diver inside a bottle?
:::

![](illustrations/facts.svg){.comic}

+++ page bom

<style>.page.bom h2{margin-top:0}.page.bom figure.fig,.page.bom figure.comic{margin:0 0 .3mm}.page.bom .box.grown-up{line-height:1.36;margin-top:.5mm;padding-top:2mm;padding-bottom:2mm}.page.bom .box.grown-up p{margin:0 0 .3mm;break-inside:auto}.page.bom .box.grown-up code{white-space:nowrap}section.page figure.fig.nat svg{width:auto;max-width:100%;height:auto;max-height:none}.page.bom figure.fig.nat{text-align:center}</style>

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg){.nat}

![](illustrations/kit.svg){.comic}

::: grown-up Grown-up check
**Stay for the whole session.** Essential: pages 3–11 (Try this too is optional, about 10 min). Optional, another day: page 12. Pause? After Try it 2. **Times:** print 1.2 h, a day ahead; test fit 2 min, leak test 20 min; set-up 5 min; session 45 min (6–8), 50 (9–12); clean-up 5 min.

**Printing is a grown-up job** (ventilated room; children stay away from the running printer): wall loops 5, sparse infill 100 %, brim 5 mm. Print files: `dist/print/FL-3/`. Bed 220 mm+: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`.

Clear the prints: peel the thin flat brim off each diver with your fingers only. **Test fit (2 min),** right after printing, so a reprint is done before session day: drop each diver through the bottle neck. **Leak test:** set each diver to 3 rings in the jug (steps 3–5 and 16–20) and wait 10 minutes. Fewer rings, or it sinks? Reprint with flow +5 % and half the wall speed; never glue it.

**Evening before (optional):** marker over the rings and dots. **Session day:** fill the bottle nearly full (step 1). **You set the divers** at Try it 3, about 10 min; the child counts rings.

**You do:** print, fill, cap; divers in and out. **The child does:** fills divers (with your help, 6–8), counts rings, guesses, squeezes, records. Use a 5 ml syringe: lines every 0.5 ml move too much air.

**The bottle cap and any syringe tip cap are small parts. You keep both caps and the syringe; take the tip cap off before the session and put it away.** **Younger children in the house (under 3):** bin any broken bit (a snapped stem); store everything out of reach.

**Check before every session:** stems, bodies, bottle; a broken bit: bin it. **Stop if the bottle splits** or leaks, or a diver cracks: empty it; reprint (one diver: about 12 g, about 30 min).

Plastic only, never glass; nobody drinks the water. Put paper under the jug, or work at the sink. Wipe spills at once: a wet floor is slippery. **Only hands squeeze the bottle. The syringe has no needle:** air only. **In the story, a grown-up is beside** the water. Ines prints the divers: at home, printing is done with children away from the running printer.

**Clean-up:** pour the water into the sink; catch the divers in your hand, dry them; keep the divers in a closed pot; bottle to the recycling, broken bits in the bin.

**Ask, don't tell:** don't take over; one question at a time. At the guess: "Why?" Never tell the race order: What to expect (page 8) is for you. After Try it 2: "What is the air doing?" After the race: "Was your guess right? What made you think again?" Next day: "Why did that diver go first?" Let it fail; smallest hint first. Step in for safety or a stuck syringe push: needed help is no give-away. Other ways are fine. Let the child explain first. "What floats higher: small or big, with the same weight?"

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none;width:auto}.page.comic .box.predict .choice-grid p{margin:0;text-align:center}.page.comic .box.predict p{margin:0 0 1mm}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which diver will dive first? Point to A, B or C. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
**A** diver 1</div>
<div markdown="1">![](illustrations/guess-b.svg)
**B** all at once</div>
<div markdown="1">![](illustrations/guess-c.svg)
**C** diver 3</div>
</div>

**9–12:** Your guess and a reason. With a slow squeeze, diver ___ will dive first, because ___. Say it or write it.

The steps are on the next page.
:::

+++ page build

<style>.page.build h2{margin-top:0;margin-bottom:1.2mm}.page.build h3{margin:1.2mm 0 0.8mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:2mm 5mm}.g5{display:grid;grid-template-columns:repeat(5,33mm);gap:1mm 3.5mm}.g6{display:grid;grid-template-columns:repeat(6,27.6mm);gap:1mm 3.3mm}.g3 figure.fig,.g5 figure.fig,.g6 figure.fig{margin:0 0 0.8mm;display:flex;align-items:flex-end;justify-content:center}.g3 figure.fig svg,.g5 figure.fig svg,.g6 figure.fig svg{max-height:none}.g3 p,.g5 p,.g6 p{margin:0;font-size:11pt;line-height:1.35}.page.build p{margin:0 0 1mm}</style>

## Try it: get ready

<span class="reader">grown-up reads</span> the steps aloud; the child does them with the pictures (6–8: at step 5, a grown-up holds the diver. You push the syringe.)

![](illustrations/ready.svg)

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** A grown-up fills the bottle nearly full, to just below where it starts to narrow.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** A grown-up fills the jug about 10 cm deep.

</div>
<div markdown="1">

![](illustrations/rings.svg)

Each ring is a little mark on the stem. Count them from the tip.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Under the water, turn a diver hole up and give it a little shake until no bubbles rise.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Pull the syringe out to 3 ml of air.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Hole down, under the water: push in about 2 ml from below.

</div>
</div>

The syringe is for air only. Never put it on the bottle.

+++ page build

## Try it

<span class="reader">grown-up reads</span> **Try it 1: two divers in the jug. What happens?** (6–8: a grown-up holds the diver; you push the syringe.)

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/try-6.svg)

**6.** Fill diver 1 with water, as in step 3.

</div>
<div markdown="1">

![](illustrations/try-7.svg)

**7.** Let go of diver 1 in the jug.

</div>
<div markdown="1">

![](illustrations/try-8.svg)

**8.** Pull the syringe out to 5 ml of air.

</div>
<div markdown="1">

![](illustrations/try-9.svg)

**9.** Hole down, under the water: push all 5 ml into diver 2. It fills up; the rest bubbles out of the hole.

</div>
<div markdown="1">

![](illustrations/try-10.svg)

**10.** Let go of diver 2. Say what you see or write it.

</div>
</div>

**Try it 2: the same two in the bottle.** A grown-up carries each diver straight up, hole down, finger on the hole; at the neck, the finger comes away. Never tip it: tipping changes its air.

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/try-11.svg)

**11.** A grown-up lowers both in, hole down, finger on the hole.

</div>
<div markdown="1">

![](illustrations/try-12.svg)

**12.** A grown-up adds water to where it narrows; cap on tight.

</div>
<div markdown="1">

![](illustrations/try-13.svg)

**13.** Squeeze the bottle slowly with both hands. What happens?

</div>
<div markdown="1">

![](illustrations/try-14.svg)

**14.** Let go. What happens now?

</div>
<div markdown="1">

![](illustrations/try-15.svg)

**15.** A grown-up pours the water and both divers out into the sink.

</div>
</div>

::: fix If it doesn't work
- **Diver lies on the bottom and stays down, even when you let go?** In the bottle? Pour it out first (step 15). Tip the water out. Set it again so at least 1 ring shows.
- **Diver will not dive however hard you squeeze?** In the bottle? Pour it out first (step 15). Under the water, tip it slowly from hole down towards flat. One bubble out: turn it back hole down at once. Set it again to 1–3 rings.
- **Diver dives but will not come back up?** A grown-up pours it out; set it again. Still loses air? Stop: a grown-up prints a new one.
- **Squeezing does almost nothing, or divers crowd or tilt?** Cap tight. Water just where the bottle starts to narrow: the divers float apart and a squeeze still works.
- **Two divers dive together?** Set them so the water is in the middle between two rings.
- **Diver sticks in the neck?** A grown-up tips the bottle so it slides through straight.
- **Diver floats on its side?** Tap it under the water to free a stuck bubble. Still on its side? A grown-up prints a new one.
- **Rings changed in the bottle?** Set it again in the jug. Carry it hole down, finger on the hole.
- **Results change in the session?** Room-temperature water; let it rest a minute between runs.
:::

+++ page build

<style>.page.build .nine-twelve table{margin:1mm 0;width:auto}.page.build .nine-twelve td,.page.build .nine-twelve th{padding:.4mm 1.5mm}.page.build .nine-twelve td{height:6mm}.page.build .nine-twelve p{margin:0 0 1mm}.page.build .box.grown-up{margin:1.5mm 0;column-count:1}.page.build .upside{transform:rotate(180deg)}.page.build .upside p{margin:0}</style>

## Try it 3: set the three divers

<span class="reader">grown-up reads</span> Both age groups: a grown-up pushes the syringe and lets air out. You count the rings and say "more" or "stop".

<div class="g6" markdown="1">
<div markdown="1">

![](illustrations/try-16.svg)

**16.** Steps 3, 4 and 5 with diver 1.

</div>
<div markdown="1">

![](illustrations/try-17.svg)

**17.** Let go of diver 1.

</div>
<div markdown="1">

![](illustrations/try-18.svg)

**18.** Count the rings above the water. Diver 1 needs 3, water between rings, not on one.

</div>
<div markdown="1">

![](illustrations/try-19.svg)

**19.** Sinks, or too few rings? Push the plunger about half a line more.

</div>
<div markdown="1">

![](illustrations/try-20.svg)

**20.** Too many rings? Under the water, tip it slowly. One bubble out: turn it back.

</div>
<div markdown="1">

![](illustrations/try-21.svg)

**21.** Steps 16 to 20 again: diver 2 (2 rings), diver 3 (1 ring).

</div>
</div>

### Try it 4: the race. Which dives first?

<div class="g6" markdown="1">
<div markdown="1">

![](illustrations/try-22.svg)

**22.** A grown-up refills the bottle (step 1).

</div>
<div markdown="1">

![](illustrations/try-23.svg)

**23.** A grown-up lowers them in, hole down, finger on the hole. Never tip them.

</div>
<div markdown="1">

![](illustrations/try-24.svg)

**24.** A grown-up adds water to where it narrows; cap on tight.

</div>
<div markdown="1">

![](illustrations/try-25.svg)

**25.** Squeeze slowly. Watch all three divers' rings. Which dives first?

</div>
<div markdown="1">

![](illustrations/try-26.svg)

**26.** Let go. What happens now?

</div>
<div markdown="1">

![](illustrations/try-27.svg)

**27.** Was your guess right? Why did that diver go first? Say your idea.

</div>
</div>

<div class="nine-twelve" markdown="1">

**Logbook** <span class="reader">ages 9–12</span> Race three times. Say or write one column per run. Eyes level with the water.

| diver | rings showing | order in run 1 | run 2 | run 3 |
|---|---|---|---|---|
| *Mira:* diver 1 | 3 | | | |
| diver 2 | | | | |
| diver 3 | | | | |

My guess: diver ___ first. What happened? ___


</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**Grown-up only.** A gentle squeeze that does not make it dive: a 3-ring diver sits about 1 ring lower. In the jug, a full diver sinks; one with 5 ml of air floats high: the whole stem and a little of the body out. Push in about 2 ml first, then half a line at a time (one line is about 0.2 ml = about 2 rings; 1 ring is about 0.1 ml). Race: diver 3 first, then diver 2, then diver 1; diver 1 may not dive for a 6–8 child. That is fine: do not let air out of it. The order of the others is the result. You may give one firm squeeze after the child to show diver 1 goes last. Let go: all rise. Model estimates, not a bench test.

</div>
:::

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .half-title{margin-top:1mm}.why2{display:grid;grid-template-columns:44mm 44mm 1fr;gap:3mm;align-items:center}.why2 figure.fig{margin:0}.why2 p{margin:0 0 1.2mm}.page.finish .box{margin-bottom:1.6mm}.page.finish .box p{margin:0 0 1mm}.page.finish .bubbles{grid-template-columns:1.1fr 0.9fr}section.page figure.fig.nat svg{width:auto;max-width:100%;height:auto;max-height:none}</style>

![](illustrations/mapmark.svg){.comic}

::: stamp Mark your map
<div class="side-grid" style="grid-template-columns:1.7fr 1fr;align-items:center" markdown="1">
<div markdown="1">

<span class="reader">grown-up reads</span> Well done, explorer! In circle 9 on your big map, draw a bottle. Draw one diver with a big bubble at the top. Draw one with a small bubble at the bottom. Add two squeezing hands. Then colour Coil's trail to circle 10.

**9–12:** Add three words, like "air squashes most".

</div>
<div markdown="1">

![](illustrations/stamp.svg){.nat}

</div>
</div>
:::

<div class="half-title">The science of diving</div>

::: why
<div class="why2" markdown="1">
<div markdown="1">

![](illustrations/why-loose.svg)

</div>
<div markdown="1">

![](illustrations/why-squeezed.svg)

</div>
<div markdown="1">

<span class="reader">6–8</span> Say your idea first: why did diver 3 go down first?

The **squeeze** makes the **bubble smaller**. The diver weighs the same. It takes up **less room**, so it **sinks**.

**Fewest rings: a small squeeze is enough.**

</div>
</div>

**9–12:** Say or write yours first. **Claim.** What did you see? ___ **Evidence.** Compare your rings showing column with the order columns. ___ **Reasoning.** Why does that order come back each run? Use the words bubble and squeeze. ___

**Then check.** Water hardly squashes. So squeezing the bottle pushes harder on the water everywhere inside it, right up into each diver's hole. That push makes each bubble smaller. A smaller bubble means the diver takes up less room. Its plastic weighs the same, so once it weighs more than the water it pushes aside, it sinks. Let go: the bubble grows back; the diver rises. Fewer rings showing means less spare air, so a smaller squeeze is enough. That is why diver 3 dives first and diver 1 last.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Try this too.** Teo: "Can you make one stop halfway?" 6–8: choose one diver. Guess: soft squeeze or hard? Then try to stop it halfway. Pia: "What if you choose the rings?" 9–12: choose the rings for each diver, from 1 to 4. Two the same is fine. Guess the order, then race.

</div>
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Show someone.** Show it to someone you choose. Ask them to guess which diver dives first. Then let them squeeze. A grown-up stays by the water. 9–12: explain the race order with your table.

</div>
</div>

+++ page life

<div class="half-title">Diving in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

![](illustrations/life-fish.svg)

<span class="reader">grown-up reads</span> **Fish.** Many fish have a small bag of air. Deeper down, water squeezes it smaller.

</div>
<div class="tile" markdown="1">

![](illustrations/life-sub.svg)

<span class="reader">grown-up reads</span> **Submarine.** Nobody squeezes a real submarine. It lets water into its tanks to go down.

</div>
<div class="tile" markdown="1">

![](illustrations/life-divers.svg)

<span class="reader">grown-up reads</span> **Divers.** Deep down, water squeezes the air in their ears.

</div>
<div class="tile" markdown="1">

![](illustrations/life-sponge.svg)

<span class="reader">grown-up reads</span> **Shut bottles.** A shut bottle full of air squashes a lot. Full of water, it hardly squashes.

</div>
</div>

<div class="half-title">Join the dots at the kitchen sink!</div>

Join the dots from 1 to 20. What is inside the bottle? Then colour it in.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
