---
exp_id: BI-3
title: "Yeast Breathes"
band: [6-8, 9-12]
adventure: 29      # the station ordinal (cover 'Adventure 29', map circle 29)
tier: core
difficulty: 2
session_minutes: {6-8: 40, 9-12: 58}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, tools/booklet_format.py BI-3); words from content/BI-3/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD renders, scene3d.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: adventure line, title, cover picture (pairs A and B, flat film lids, tubes into the water pots, a question mark), Explorer's Question, facts"
  2: "What you need: who's who, the bridge from the CAD, printed / Needed / To buy / Nice to have; Grown-up check (plan, printing, test fit, film lids)"
  3: "Grown-up check, continued (leak test, set-up, who does what, vent, hygiene, spills, check and stop, under 3, story, clean-up, ask don't tell)"
  4: "comic part 1, panels 1-4 (the risen dough, Rosa's smudged card, her last packet, is yeast breathing?)"
  5: "comic part 1, panels 5-8 (the recall, three pots A B C, the film lid and the open tube, washing hands)"
  6: "comic part 1, panels 9-12 (guess first, three guesses) + Guess first! (three cards)"
  7: "Build it: the bubble lab, steps 1-12"
  8: "Build it: lids and tubes, steps 13-20 + If it doesn't work + the middle value (9-12)"
  9: "Try it: count the bubbles, steps 21-25, the table + If it doesn't work"
  10: "What did you find? + 9-12 Logbook (bar chart, CER) + What to expect (upside down)"
  11: "comic part 2, panels 13-16 (no difference at 8 minutes, wait, pot B keeps bubbling, warm air)"
  12: "comic part 2, panels 17-20 (Mira keeps her guess, clean-up, Rosa's jug foams, the Next Pull)"
  13: "Well done + mark the map (circle 29, trail to 30); The science of yeast; Show someone"
  14: "Bubbles in everyday life (4 tiles), join the dots (activity J), Try this too (another day, open pots)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child picks a card; 9-12 sentences alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does and counts"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: new words and where each is first shown (hand-written, s3-r7b-BI-3)
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", new_words: "yeast, bubbles (the cover: pots with tubes ending in water)", prior: "bread from the shop", task: "listen; hold the question"}
  - {block: "comic p4-p6", reader: "6-8 read-aloud", new_words: "dough (panel 1, the risen bowl), yeast packet, smudge (panels 2-3, Rosa's card), powder (panel 4, the saucer), pot A, B, C (panel 6, letters with dish, sugar cube, salt shaker), film lid, tube, bridge (panel 7, Pia holds them), gas (panel 7), guess (panels 10-12, cards held up)", prior: "the dry bean that grew a root (panel 5 recall)", task: "follow the pictures; three guesses held up on cards"}
  - {block: "Guess first! p6", reader: "grown-up reads; the child picks a card", new_words: "the same (card with an equals sign)", prior: "the children's cards in panel 12", task: "pick one card; say why"}
  - {block: "Steps p7-p9", reader: "grown-up reads aloud; the child does", new_words: "bridge, leg, free end, film lid (page 2 part picture and step 1), water pot, yeast pot (steps 2 and 5), level cap (defined in the line above step 1), fill (step 10), slantwise (steps 2 and 16, the 27°–45° mark), yeast mix (step 9), one bubble (defined on page 9), middle value (page 8, with made-up numbers)", prior: "the guess cards on page 6", task: "build, mix, fill, count, write the numbers"}
  - {block: "What did you find? p10", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "not sure yet (said in full)", prior: "the sheet of paper with the guess and numbers (page 9)", task: "tick the guess again and what happened"}
  - {block: "9-12 Logbook p10", reader: "9-12 alone", new_words: "bar chart (drawn empty, with an example bar), claim, evidence, reasoning (a worked example about socks first)", prior: "the middle values on the paper", task: "draw bars, write three short answers"}
  - {block: "comic p11-p12", reader: "6-8 read-aloud", new_words: "patient (panel 14, Teo sits and waits), warm air (panel 16, Pia's hand by pot A), alive, feeds (panel 18, Teo explains), foaming (panel 19, Rosa's jug)", prior: "the child's own counts", task: "follow the pictures; compare with own result"}
  - {block: "Well done, science, Show someone p13", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "circle 29 (the map picture and the worked example), alive, sugar, gas (bold; the contrast picture: no sugar, sugar), carbon dioxide, cells (9-12, in the sentence)", prior: "the child's own paper", task: "draw in circle 29; read the science; show someone"}
  - {block: "Everyday life, join the dots and Try this too p14", reader: "grown-up reads to 6-8; 9-12 alone", new_words: "pizza dough, cheese with holes, fizzy water (tiles, each drawn), cornstarch (named as a choice)", prior: "the bubbles in the water pots", task: "listen and talk; join the dots; choose a Try this too"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-a.svg, illustrations/guess-b.svg, illustrations/guess-same.svg,
  illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg,
  illustrations/step-6.svg, illustrations/step-7.svg, illustrations/step-8.svg, illustrations/step-9.svg, illustrations/step-10.svg,
  illustrations/step-11.svg, illustrations/step-12.svg, illustrations/step-13.svg, illustrations/step-14.svg, illustrations/step-15.svg,
  illustrations/step-16.svg, illustrations/step-17.svg, illustrations/step-18.svg, illustrations/step-19.svg, illustrations/step-20.svg,
  illustrations/step-21.svg, illustrations/step-22.svg, illustrations/step-23.svg, illustrations/step-24.svg, illustrations/step-25.svg, illustrations/graph.svg, illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg,
  illustrations/stamp.svg, illustrations/contrast-pots.svg, illustrations/life-bread.svg, illustrations/life-pizza.svg,
  illustrations/life-cheese.svg, illustrations/life-fizzy.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py BI-3 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 10, "p4 6-8": 55, "p5 6-8": 59, "p6 6-8": 45, "p6 9-12": 35, "p7 9-12": 114, "p8 9-12": 44, "p9 9-12": 6, "p10 6-8": 34, "p10 9-12": 143, "p11 6-8": 57, "p12 6-8": 58, "p13 6-8": 53, "p13 9-12": 99, "p14 6-8": 12, "p14 9-12": 19}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 0.6, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 1, "block": "page text", "band": "6-8", "words": 3, "sentences": 1, "max_sentence": 3, "fk": 1.3, "note": "page text"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 318, "sentences": 30, "max_sentence": 48, "fk": 3.8, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 293, "sentences": 6, "max_sentence": 190, "fk": 20.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 818, "sentences": 66, "max_sentence": 37, "fk": 3.9, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 55, "sentences": 12, "max_sentence": 10, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 59, "sentences": 12, "max_sentence": 12, "fk": 1.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 45, "sentences": 13, "max_sentence": 6, "fk": 0.2, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 21, "sentences": 7, "max_sentence": 5, "fk": -0.4, "note": "grown-up reads the 6-8 lines; the child picks a card; 9-12 sentences alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 35, "sentences": 4, "max_sentence": 14, "fk": 1.3, "note": "grown-up reads the 6-8 lines; the child picks a card; 9-12 sentences alone"}
    - {"page": 7, "block": "Build steps", "band": "9-12", "words": 114, "sentences": 16, "max_sentence": 17, "fk": 1.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 344, "sentences": 38, "max_sentence": 22, "fk": 2.2, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Build steps", "band": "9-12", "words": 44, "sentences": 5, "max_sentence": 14, "fk": 4.7, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Build steps", "band": "gu-reads", "words": 525, "sentences": 62, "max_sentence": 40, "fk": 1.6, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 6, "sentences": 2, "max_sentence": 3, "fk": 3.3, "note": "grown-up reads the numbered steps aloud; the child does and counts"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 483, "sentences": 67, "max_sentence": 40, "fk": 2.1, "note": "grown-up reads the numbered steps aloud; the child does and counts"}
    - {"page": 10, "block": "page text", "band": "6-8", "words": 34, "sentences": 4, "max_sentence": 10, "fk": 2.6, "note": "page text"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 101, "sentences": 14, "max_sentence": 16, "fk": 3.1, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "page text", "band": "9-12", "words": 42, "sentences": 9, "max_sentence": 7, "fk": -0.0, "note": "page text"}
    - {"page": 10, "block": "Grown-up check", "band": "adult", "words": 124, "sentences": 9, "max_sentence": 29, "fk": 5.7, "note": "adult helper"}
    - {"page": 10, "block": "If it doesn't work", "band": "gu-reads", "words": 76, "sentences": 6, "max_sentence": 25, "fk": 3.6, "note": "adult helper, reading it with the child"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 57, "sentences": 17, "max_sentence": 7, "fk": 1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 58, "sentences": 12, "max_sentence": 9, "fk": 0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 22, "sentences": 5, "max_sentence": 6, "fk": 1.1, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 39, "sentences": 6, "max_sentence": 9, "fk": 1.2, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "6-8", "words": 14, "sentences": 3, "max_sentence": 7, "fk": 2.2, "note": "page text"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 6, "sentences": 1, "max_sentence": 6, "fk": 2.5, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 87, "sentences": 11, "max_sentence": 14, "fk": 2.1, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 13, "block": "page text", "band": "9-12", "words": 6, "sentences": 1, "max_sentence": 6, "fk": 2.5, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "6-8", "words": 16, "sentences": 4, "max_sentence": 6, "fk": -0.8, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Everyday life tiles", "band": "6-8", "words": 42, "sentences": 10, "max_sentence": 8, "fk": 1.5, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 14, "block": "page text", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 4.4, "note": "page text"}
    - {"page": 14, "block": "Try this too", "band": "9-12", "words": 19, "sentences": 2, "max_sentence": 14, "fk": 3.0, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 14, "block": "Grown-up check", "band": "adult", "words": 419, "sentences": 35, "max_sentence": 28, "fk": 4.1, "note": "adult helper"}
---

+++ page cover

<p class="adv">Adventure 29 · The Kitchen Lab · BI-3 Biology</p>

# Yeast Breathes

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
What does yeast need to make bubbles?
:::

![](illustrations/facts.svg){.comic}

<p class="poe">Guess · Watch · Explain</p>

+++ page bom adult

<style>.page.bom h2{margin:0 0 .4mm}.page.bom figure.comic{margin:0}.page.bom figure.fig{margin:0}.page.bom figure.fig svg{max-height:none}.page.bom p{margin:0 0 .6mm;line-height:1.35}.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{margin:0 0 .6mm;break-inside:auto;orphans:2;widows:2}.wwrow{display:grid;grid-template-columns:131mm 48mm;gap:3mm;align-items:center;margin:0 0 .4mm}</style>


## What you need

![](illustrations/whoswho.svg){.comic}

<div class="wwrow" markdown="1">
<div markdown="1">

**Printed:** bridge ×6 (ages 6–8 alone: print 4, about 42 g, model estimate).

**To buy (top-up, shared with the next booklet):** aquarium air tube (airline tubing), 4 mm inside, 6 mm outside, about 3 m; any soft tube 5 to 6 mm wide outside fits too. A grown-up first cuts 50 cm: keep 50 cm clean and dry for Listen to Your Heart; never use that piece with yeast. Then the grown-up cuts the 30 cm pieces.

</div>
<div markdown="1">![](illustrations/bom.svg)</div>
</div>

**Needed:** yeast, 1 packet of 7 g living (active) dried baker's yeast, in date, not baking powder · sugar, 1 level bottle cap · 9–12: salt or cornstarch (child's choice), 1 level bottle cap · water: 100 ml warm tap water, and cold tap water for the water pots · yoghurt pots, 4 (9–12: 6), plastic, never glass, all the same size: at least 7 cm tall, 6 to 9 cm across the top · bottle caps, 1 clean and dry, at least 30 mm across · flexible tubing: 3 lengths of 30 cm (9–12: 4), one a spare, from the air tube above · cling film, a 20 cm square for each tube · rubber bands, 4 (9–12: 6), half as spares · tape, at most 19 mm wide, about 2 m · a marker, for letters on tape · pencils: 1 sharp · needle-free syringes: one of 10 ml · a measuring jug, best plastic · child-safe scissors · straws, 3 (9–12: 4), to stir · a ruler · a timer that counts up · kitchen roll, and 1 sheet of paper · the kitchen sink or a plastic washing-up bowl, flat bottom at least 28 × 20 cm.

**Nice to have:** journey map, A3 or 2 × A4 (mark circle 29) · coloured markers (map and page 14) · for Try this too, another day: a second packet of yeast, cornstarch.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13. Another day: page 14, with Try this too (never essential). Pause? After step 6, with everything put away safely; once the yeast is wet, go on to the end. **Times:** print a day ahead, about 1.9 h, about 62.5 g (model estimates); test fit 2 min and film lids 10 min the day before; session 40 min (6–8) or 58 min (9–12), with set-up and clean-up, without reading the story pages.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/BI-3/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. **Clear the print:** pull off loose strings with your fingers only, never a blade.

**Test fit, right after printing (2 min):** press the tube into a bridge's leg from the open side. It must stay when you let go, and it must not be squashed flat. Tight? Wet the tube and start at one end. Loose? Wind one turn of tape round the tube. Lay the bridge across each pot: both ends must rest on the rim. A pot is too wide? Use narrower pots. A cracked bridge: print it again. **A new part is printed before the next session, never during it.**

**The day before: film lids (10 min). Sharp tools stay with you:** you cut the tubing and poke the film. For each tube, and one spare, cut 20 × 20 cm of cling film. Poke a small hole in the middle with the pencil. Push the tube 2 cm through: this short end points down into the pot and stays open. On the long side, pinch the film up round the tube and wind tape tightly round film and tube, three turns (a collar at most 2 cm tall and 1 cm thick). The other end is the free end.

:::

+++ page bom adult adult2

<style>.page.bom .box.grown-up{line-height:1.35}.page.bom .box.grown-up p{margin:0 0 .6mm;line-height:1.35;break-inside:auto;orphans:2;widows:2}</style>


::: grown-up Grown-up check, continued
**Leak test, also the day before:** put the film lid on an empty pot with a rubber band and hold the free end under water. Press the film gently: bubbles must come out. None? Check that the tube's end is open, then add tape. You trim the film with scissors, about 3 cm below the rim.

**Session day, set-up (8 min; 9–12: 10 min).** Wash hands with soap, yours and your child's, before and after. Put the washing-up bowl on a table your child can reach; do not move it again. Stand the pots in it in pairs that touch. **Warm water comes only from the tap:** comfortable on your wrist, like a bath, never hot; no kettle. You open the yeast packet; keep faces away from the dry powder. Yeast allergy or asthma? Keep that person away from it. The timer starts when the yeast gets wet; the first count comes about 8 to 12 minutes later.

**While you test: stay with your child for the whole session.** **You do:** print, cut, make the film lids, pour the warm water and the yeast, stretch the rubber bands, tape the bridges, hold the pots, watch the film lids, lift them at the end. **The child does:** fills the bottle cap, stirs, fills the pots with the syringe, presses the tubes in, counts, says or writes the numbers. If the syringe or counting fast bubbles is hard for your child, you push or count, and the child says when to start and stop. A grown-up stays with the child all session.

**Pressure: nothing is closed or sealed.** The open tube is the vent: the gas leaves through it into open water. Never pinch, plug or block a tube, and never put a hard lid on a yeast pot. The thin film is meant to come loose first. If a film lid goes tight and no bubbles come, lift its edge at once: pull one edge of the film out from under the rubber band, away from the bar. The child's hands and face stay away.

**Hygiene:** nothing is tasted, eaten or drunk, before, during or after the experiment. Never put a tube or syringe in your mouth. Never point a tube or syringe at anyone. Never join the syringe to a tube; keep faces away from open ends. Yeast mix in an eye: rinse it with plenty of clean running water; if it still hurts, call a doctor. **No growing microbes:** pour the yeast mix away the same day; never keep it.

**Spills:** the pots stay in the washing-up bowl. Wipe spills at once: a wet floor is slippery.

**Small parts:** every printed part is at least 30 mm long. **Check before every session:** the legs and bars of the bridges, the tubes, the rubber bands, and the film lids. Cracked or snapped? Bin the small piece straight away and reprint the part. A film lid tears? Swap in the spare. **Stop if** a bridge cracks, a tube is blocked, a second film lid tears, a rubber band snaps and no spare is left, or a pot tips over: lift the film lids and pour the mix away. A rubber band snaps? Bin it and put on a spare.

**Younger children in the house (under 3):** keep broken bits (a snapped bridge leg), the bottle cap, rubber bands, tubing, cling film and yeast on a high shelf, out of their reach. Cling film never goes near a face.

**In the story,** the children keep the tubes open and taste nothing. Signora Rosa bakes with her own clean jug and packet, never with anything from the test.

**Clean-up (5 min), straight after the session:** lift the film lids: first pull one edge of each film out, hands and faces away. Then pull each tube out of its leg sideways, one end first. Take off tape, bridge, band and film. Pour the yeast mix, also what is left in the jug and the syringe, down the sink with running water. Empty the water pots and the bowl. Wash the yoghurt pots, the jug, the syringe, the bottle cap, the tubes, the bridges and the bowl with warm water and washing-up liquid. Bin the film, the straws and any broken bits. Keep the bridges and tubes with the science kit.

**Ask, don't tell.** Let the child set up and count. At the guess, ask: "Why do you think so?" If the first counts disappoint, let that surprise stand. Smallest hint: "What would a patient scientist do?" While you count, ask: "What do you notice? Is it what you guessed?" Let the child explain before you read the science page. Pots disagree with the science page? Say: "Your result is real, and not the only possible one." Link back once: "What woke up the dry bean?" A week later, ask: "Why did we need pot A?"

:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which tube makes more bubbles? Pick a card. Say it or write it.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
☐ **A** nothing</div>
<div markdown="1">![](illustrations/guess-b.svg)
☐ **B** sugar</div>
<div markdown="1">![](illustrations/guess-same.svg)
☐ the same</div>
</div>

**9–12: you choose** pot C's powder: salt or cornstarch. Write it on pot C's tape. Then guess: "I think the tube from pot ___ will make the most bubbles, because ___." You may also guess "all the same".
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.g4 p{margin:0}.page.build figure.fig{margin:0}.page.build figure.fig svg{max-height:none}.page.build table{margin:1mm 0}.page.build td,.page.build th{padding:1mm 2mm;white-space:nowrap}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>



## Build it: the bubble lab

A grown-up stays with you. Wash your hands with soap before and after. Nothing is tasted, eaten or drunk. Never put a tube or syringe in your mouth. Never point a tube or syringe at anyone. A grown-up watches: never join the syringe to a tube; keep your face away from open ends. Wipe spills at once: a wet floor is slippery. **Yeast mix in an eye?** A grown-up helps at once: rinse it with plenty of clean running water; if it still hurts, call a doctor.

**In the bowl:** the pots stand in pairs. In each pair the water pot must touch its yeast pot. Every bar lies a little slantwise, all the same way, so the bars do not bump. **Do steps 1 to 4 for every tube.** **Hard to do?** A grown-up does it with you, or for you.

**One level cap** = a bottle cap, full and flat on top. Push a ruler across it. **Before step 7, a grown-up lays ready** for each yeast pot: film lid, rubber band, bridge, straw, two strips of tape. From step 7, go on without a break.

Warm water comes only from the tap. It feels like a bath, never hot. The grown-up feels it on the wrist first. The straws only stir: never in your mouth. **Fair test:** same yeast, same water, same pots. Only the powder is different.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Press a tube's free end into a bridge's leg, from the open side. It peeks out 5 mm past the tip.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Lay that bridge slantwise across a pot, leg down (9 cm pots: about 45°). This is a water pot.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Hold the bar still. A grown-up tapes both ends to the pot. No water yet.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Pour in cold water, up to the line on the leg. Look from above, at the leg's open side.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Stick the same letter on both pots of a pair: A, B (9–12: C). The empty one is the yeast pot.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Tip one level cap of sugar into yeast pot B. Pot A gets nothing. 9–12: wipe the cap; pot C gets one level cap of your powder.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** A grown-up opens the yeast: faces away from the powder. The grown-up puts 100 ml of warm water and all the yeast in the empty jug.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Start the timer. It runs until your last count.

</div>
<div markdown="1">

![](illustrations/step-9.svg)

**9.** Stir with a straw until the lumps are gone. This is the yeast mix.

</div>
<div markdown="1">

![](illustrations/step-10.svg)

**10.** Fill the syringe to the 10 line with yeast mix. That is one fill. You measured with a syringe before.

</div>
<div markdown="1">

![](illustrations/step-11.svg)

**11.** Give every yeast pot 3 fills. Stir the jug again before each pot. Touch no powder.

</div>
<div markdown="1">

![](illustrations/step-12.svg)

**12.** Stir each yeast pot 10 times, with its own straw. Take the straw out.

</div>
</div>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.g4 p{margin:0}.page.build figure.fig{margin:0}.page.build figure.fig svg{max-height:none}.page.build table{margin:1mm 0}.page.build td,.page.build th{padding:1mm 2mm;white-space:nowrap}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>



## Build it: lids and tubes

A grown-up stays with you. Wash your hands with soap before and after. Nothing is tasted, eaten or drunk. Never put a tube or syringe in your mouth. Never point a tube or syringe at anyone. A grown-up watches: never join the syringe to a tube; keep your face away from open ends. Cling film never goes near a face. Wipe spills at once: a wet floor is slippery.

**Keep every tube open.** The open tube is the way out for the gas. Never pinch, plug or block a tube. Never put a hard lid on a pot. If a film lid goes tight and no bubbles come, a grown-up lifts its edge at once: pull one edge of the film out from under the rubber band, away from the bar. The child's hands and face stay away.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-13.svg)

**13.** Hold the tube up. A grown-up lays its film lid on pot A, the short end down inside.

</div>
<div markdown="1">

![](illustrations/step-14.svg)

**14.** A grown-up stretches a rubber band round the film. Keep your face away.

</div>
<div markdown="1">

![](illustrations/step-15.svg)

**15.** Slide a bridge in from the side, leg up, its open side towards the tube.

</div>
<div markdown="1">

![](illustrations/step-16.svg)

**16.** Turn the bar like the others (9 cm pots: about 45°). It lies flat on the film, across the rim.

</div>
<div markdown="1">

![](illustrations/step-17.svg)

**17.** Hold the bar still. A grown-up tapes both ends to the pot.

</div>
<div markdown="1">

![](illustrations/step-18.svg)

**18.** A grown-up holds the pot. One hand behind the leg: press the tube in.

</div>
<div markdown="1">

![](illustrations/step-19.svg)

**19.** Do steps 13 to 18 for the other yeast pots.

</div>
<div markdown="1">

![](illustrations/step-20.svg)

**20.** Press each film gently with one finger. Do bubbles come out?

</div>
</div>

### If it doesn't work: lids and tubes

**Hard to do? One hand only?** A grown-up does it with you, or holds the leg for you. **No bubbles when you press the film?** Smooth the film. A grown-up adds a second rubber band (keep your face away) and winds more tape where the tube goes through the film. Press again. **Still no bubbles?** The tube may be blocked. A grown-up lifts the film's edge at once. Stop.

**A tube slips out of a leg?** Press it back. On a water pot, a grown-up takes the tape off first, then tapes both ends again. Still loose? A grown-up winds one turn of tape round the tube. **A bridge slides or tilts?** Hold it. A grown-up tapes both ends again. **Bars bump?** A grown-up turns every bar further, all the same way, and tapes again. **Collar too fat for the bridge's slot?** A grown-up unwinds one turn of tape. **Tube too short for the water pot?** Push the two pots together. Still short? Use narrower pots next time. **A film lid tears?** A grown-up takes it off, tube and all, and puts on the spare (steps 13 to 20).

**Stop if** a bridge cracks, a tube is blocked, a second film lid tears, a rubber band snaps and no spare is left, or a pot tips over: a grown-up lifts the film lids and pours the mix away. A new part is printed before the next session, never during it. **A rubber band snaps?** Face away. A grown-up bins the pieces and puts on a spare.

**9–12: the middle value.** Counts change, so you count each tube at 20, 25 and 30 minutes. Put the three in order: the one in the middle is the middle value. Made-up example: 7, 3, 5 → 3, 5, 7. The middle value is 5.

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.g4 p{margin:0}.page.build figure.fig{margin:0}.page.build figure.fig svg{max-height:none}.page.build table{margin:1mm 0}.page.build td,.page.build th{padding:1mm 2mm;white-space:nowrap}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>



## Try it: count the bubbles

A grown-up stays with you. Wash your hands with soap before and after. Nothing is tasted, eaten or drunk. Never put a tube or syringe in your mouth. Wipe spills at once: a wet floor is slippery.

**Keep every tube open.** The open tube is the way out for the gas. Never pinch, plug or block a tube. Never put a hard lid on a pot. If a film lid goes tight and no bubbles come, a grown-up lifts its edge at once: pull one edge of the film out from under the rubber band, away from the bar. The child's hands and face stay away.

**One bubble** = one bubble that leaves the end of the tube, big or small. Look from above, not close. Keep the same tube order. A grown-up watches the minute. **Hard to do?** A grown-up counts. You say start and stop.

<style>.g5{display:grid;grid-template-columns:31mm 33mm 30mm 30mm 38mm;gap:0 2mm;align-items:start}.g5 p{margin:0}.g5 figure.fig{margin:0 0 .5mm}</style>

<div class="g5" markdown="1">
<div markdown="1">

![](illustrations/step-21.svg)

**21.** Try it: count now, one minute for each tube. Any difference?

</div>
<div markdown="1">

![](illustrations/step-22.svg)

**22.** Wait until the timer shows 20 minutes. A grown-up watches the lids.

</div>
<div markdown="1">

![](illustrations/step-23.svg)

**23.** Count each tube again, one minute each.

</div>
<div markdown="1">

![](illustrations/step-24.svg)

**24.** Count again at 25 minutes (9–12: and at 30).

</div>
<div markdown="1">

![](illustrations/step-25.svg)

**25.** A grown-up lifts the edge of every film lid. Hands and faces away.

</div>
</div>

| in one minute | first count | 20 min | 25 min | 30 min (9–12) | middle (9–12) |
|---|---|---|---|---|---|
| **pot A** nothing | | | | | |
| **pot B** sugar | | | | | |
| **pot C** your powder (9–12) | | | | | |

Say each number or write it. **After the last count,** write your guess and your numbers on paper (9–12: your middle values). Keep it. Then a grown-up clears up. Wash your hands.

### If it doesn't work: counting

**First counts all alike, or one tube ahead?** Both are real results (timer: about 8 to 12 minutes). Count again at 20 minutes. **Still nearly alike at 25 minutes?** Press each film once. Count again at 30 minutes.

**A tube shows 0?** Write 0. After the count, press that film once. Bubbles come? Then 0 is right. No bubbles? Smooth the film. A grown-up adds a second rubber band (face away). Still none? The tube may be blocked: a grown-up lifts the film's edge at once. Stop. **No bubbles from any pot at 25 minutes? Pot A or pot B has no numbers?** Another day, start again with a new packet: page 10 says how.

**Too fast to count?** Count for 15 seconds, for every tube. A grown-up multiplies by 4. **Water climbs up a tube?** The air in the pot cooled: fine.

**Yeast mix near the film or the tube's end?** A grown-up lifts the film's edge at once. That pot is finished. Keep its numbers. **A film lid tears?** A grown-up puts on the spare (steps 13 to 20). **Stop if** a bridge cracks, a tube is blocked, a second film lid tears, a rubber band snaps and no spare is left, or a pot tips over: a grown-up lifts the film lids and pours the mix away. A new part is printed before the next session, never during it.

**Stop here! Turn the page only after your last count.**

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.g4 p{margin:0}.page.build figure.fig{margin:0}.page.build figure.fig svg{max-height:none}.page.build table{margin:1mm 0}.page.build td,.page.build th{padding:1mm 2mm;white-space:nowrap}.upside{transform:rotate(180deg)}.page.build .box.grown-up{column-count:1}</style>



## What did you find?

<span class="reader">grown-up reads</span> Look at your sheet of paper. Which tube made more bubbles at 20 and 25 minutes? One or two bubbles apart counts as "the same".

**My guess** (tick it again): ☐&nbsp;A ☐&nbsp;B ☐&nbsp;the same ☐&nbsp;9–12: C

**What happened** (tick): ☐&nbsp;A ☐&nbsp;B ☐&nbsp;the same ☐&nbsp;9–12: C

**The same?** ☐&nbsp;yes ☐&nbsp;no ☐&nbsp;not sure yet

<span class="reader">grown-up reads</span> Did you change your mind? What changed it? Say it or write it. "Not sure yet" is a real answer. You can test again another day.

::: fix Start again another day?
You need numbers for pot A and pot B. No bubbles at all: the yeast was old, or the water too cold or too hot. Use a new packet and warmer tap water, like a bath, never hot. A grown-up makes new film lids: a small hole in the film, the tube 2 cm through, tape round both, the tube's end open. Press each film before you count. Bubbles must come out of every tube.
:::

### 9–12 Logbook

<div class="nine-twelve" markdown="1">

<div style="display:grid;grid-template-columns:84mm 86mm;gap:4mm" markdown="1">
<div markdown="1">

![](illustrations/graph.svg)

</div>
<div markdown="1">

My middle values, from my paper: pot A ___ pot B ___ pot C ___ bubbles in a minute.

Draw one bar for each pot. Example: for a middle value of 5, colour up to 5.



**An example about wet socks.** **Claim:** Socks dry faster in the sun. **Evidence:** In the sun: 40 minutes. In the shade: 90 minutes. **Reasoning:** Sun warms the water, so it leaves the socks sooner.

</div>
</div>

Now yours. Say it or write it.

**Claim:** What does yeast need to make bubbles? ___

**Evidence:** Which middle values show it? ___

**Reasoning:** Why did you need pot A? What did pot C tell you? ___

</div>

::: grown-up What to expect
<div class="upside" markdown="1">

**What to expect (grown-up only).** At the first count (timer at about 8 to 12 minutes), pots A and C give about 0 to 8 bubbles a minute: warm air in the pots swells. Pot B looks the same in about half of homes; in the others it is already ahead. Both are real results. From 20 minutes, pots A and C give about 0 to 5, pot B about 10 to 60.

These are model estimates, not bench-tested; yeast and kitchens differ. Pot C, with salt or cornstarch, stays low like pot A; so much salt also slows yeast down. The order of the pots is the result, not the exact numbers. Your child's own counts are the ones that count.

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
<span class="reader">grown-up reads</span> Well done! Find circle 29 on your map. Draw two pots. Show which one kept bubbling. Colour Coil's trail to circle 30. **9–12:** you may add your middle values.
:::

</div>
<div markdown="1">![](illustrations/stamp.svg)</div>
</div>

::: why The science of yeast
![](illustrations/contrast-pots.svg){.strip}

<span class="reader">grown-up reads</span> Yeast is tiny and **alive**. It feeds on **sugar**. Then it gives off a **gas**. The gas comes out of the tube as bubbles.

Pot A's first bubbles were warm air. The air swelled and left by the tube.

**9–12:** Yeast is made of tiny living cells. They break down sugar to get energy. They give off carbon dioxide gas. Pot A had the same yeast and water, but no sugar. So the extra gas in pot B came from yeast using sugar.

Salt and cornstarch are white powders too, but yeast cannot use them as food. So much salt also slows yeast down.

Yeast has no lungs. "Breathes" is our story word for giving off gas.

**9–12:** Look at your own reasoning. What would you add now?
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone the numbers on your paper. Ask: "Which pot had sugar?" **9–12:** explain why you needed pot A.

+++ page life

<style>.page.life h2{margin:0 0 1mm}.page.life h3{margin:1mm 0 .6mm}.page.life p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1mm 4.6mm}.g4 figure.fig{margin:0 0 .5mm}.g4 figure.fig svg{max-height:none}.g4 p{margin:0}.page.life figure.fig,.page.life figure.comic{margin:0}.page.life figure.fig svg{max-height:none}.page.life .t4{display:grid;grid-template-columns:1fr 1fr;gap:1.5mm 3mm}.page.life .t4>div{display:grid;grid-template-columns:18mm 1fr;gap:1.2mm;align-items:center}.page.life .t4 figure.fig svg{width:18mm;height:auto}.jd{display:grid;grid-template-columns:62mm 1fr;gap:4mm;align-items:center;margin:0 0 1mm}.page.life .tile{padding:1.2mm 1.6mm}.page.life .tile p{margin:0;line-height:1.35}.page.life .box.grown-up{font-size:11pt;line-height:1.35;column-count:2;column-gap:5mm;margin-top:1mm;padding:2mm 3mm}.page.life .box.grown-up p{margin:0 0 .6mm;line-height:1.35}</style>

## Bubbles in everyday life

<div class="jd" markdown="1">
<div markdown="1">

![](illustrations/activity.svg){.comic}

</div>
<div class="tile" markdown="1">
<div class="t4" markdown="1">
<div markdown="1">

![](illustrations/life-bread.svg)

<span class="reader">grown-up reads</span> **Bread.** Yeast gas made the small holes.

</div>
<div markdown="1">

![](illustrations/life-pizza.svg)

**Pizza dough.** Flour brings a little sugar of its own. Yeast uses it.

</div>
<div markdown="1">

![](illustrations/life-cheese.svg)

**Cheese with holes.** Other tiny living things made that gas.

</div>
<div markdown="1">

![](illustrations/life-fizzy.svg)

**Fizzy water.** It is the same gas. A machine pushes it in.

</div>
</div>
</div>
</div>

<span class="reader">grown-up reads</span> **Join the dots** from 1 to 20. What has Signora Rosa baked?

<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Try this too. You choose:** cornstarch or salt. Does it make foam like sugar? Guess first!

**9–12:** choose one change and name it: cornstarch, salt, or half a cap of sugar. Keep everything else the same.

</div>

::: grown-up Try this too
**Another day, never essential; about 40 min, with a new packet of yeast.** **Use no other powder:** never baking soda, baking powder, citric acid or cleaning powder. One level cap = a bottle cap, full and flat on top.

**This time both pots stay open: no film, no tubes, no bridges.** Never put film, a lid or anything else over a pot with yeast in it: the gas must get out.

**You need:** 2 clean yoghurt pots, jug, syringe, bottle cap, 3 straws, timer, washing-up bowl, sugar, yeast, the child's powder.

**Set-up:** stand both pots in the bowl, on a table your child can reach, and stick a letter on each. One pot gets one level cap of sugar. The other gets one level cap of the child's powder (or half a cap of sugar). You open the yeast: faces away from the powder. You put 100 ml of warm tap water and all the yeast in the jug. Stir until the lumps are gone. Give each pot 3 fills of 10 ml. Stir each with its own straw, take it out and start the timer.

**Run and read it:** look from above at 10, 20 and 30 minutes. Which pot has more foam? 9–12: write the minute when foam first covers the top. Expect hardly any foam with cornstarch or salt. Half a cap of sugar may look like a full cap: that is a real result too (estimates, not bench-tested).

A grown-up stays with you. Wash your hands with soap before and after. Nothing is tasted, eaten or drunk. Never put a tube or syringe in your mouth. Never point a tube or syringe at anyone. The straws only stir: never in your mouth. Wipe spills at once: a wet floor is slippery. Warm water comes only from the tap. It feels like a bath, never hot. The grown-up feels it on the wrist first. **Yeast mix in an eye?** A grown-up helps at once: rinse it with plenty of clean running water; if it still hurts, call a doctor. Keep yeast, bottle cap and syringe out of reach of children under 3.

**Stop if** a pot tips over or foam reaches a rim: a grown-up pours the mix away. **At the end,** a grown-up pours the mix, also what is left in the jug and the syringe, down the sink with running water, the same day. Wash everything with warm water and washing-up liquid; bin the straws.
:::
