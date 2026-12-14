---
exp_id: AC-3
title: "The Dancing Pendulums"
band: [6-8, 9-12]
week: 17
tier: core
difficulty: 2
session_minutes: {6-8: 35, 9-12: 50}
reading_scope: all-read-aloud
format: "14-page comic booklet (design/BOOKLET_TEMPLATE.md, HUMAN_DIRECTIVES 24); words from content/AC-3/script.md (after the stage 2C fixes); comic: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (stands, beam halves, bobs, heavy bob and gauge from experiments/AC-3/cad/ac_3.py, posed by its place_* functions). This file is written by illustrations/fill_story.py from illustrations/story_src.md (numbers from cad/oracle.json)."
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 14
  1: "cover: title, cover picture (the frame with six bobs hanging still on a landing table, three lamps hanging still above), Explorer's Question, facts"
  2: "What you need: who's who and the printed parts list (one row), Needed / Nice to have; Grown-up check (plan, printing, heavy bob, clear the prints, skewers, test fit, build the frame, set the strings: first part)"
  3: "Grown-up check, continued (set the strings with the gauge, checks, stop, set-up, who does what, swinging bobs, under 3, story hazards, what to expect, clean-up, Ask, don't tell)"
  4: "comic part 1, panels 1-4 (the door slams, three lamps on three chains swing apart and clink, Rosa worries)"
  5: "comic part 1, panels 5-8 (the caretaker can change the chains; the Hum Room; Ines prints a frame and six bobs; Teo: Guess-then-Go; hands out of the frame)"
  6: "comic part 1, panels 9-12 (three guesses held by the guessers; tap) + Guess first!"
  7: "Build it, steps 1-6 (hook on the six bobs, check each with the gauge at eye level, sit one ruler-length back)"
  8: "Try it 1 (steps 7-9: start by hand one by one, watch, find a way) + If it doesn't work"
  9: "Try it 2 (steps 10-14: the ruler start, count bob 1 and bob 6 three times, watch the row) + 9-12 timing"
  10: "My results card + What did you find? (guess circled again, which bob, Rosa's chains) + 9-12 Logbook (no swinging on this page)"
  11: "comic part 2, panels 13-16 (Teo's start: a jumble; the clue; Pia's ruler start; together again at Ten, the counts)"
  12: "comic part 2, panels 17-20 (Mira keeps her guess; the recall; equal chains; the door slams, no clink; Next Pull: a rainbow)"
  13: "Well done + mark the map (circle 17); The science of swings (two diagrams, 6-8 and 9-12 in two columns); everyday life (four text tiles); Try this too (two bubbles)"
  14: "Try this too, another day (set-up, ruler start, the heavy bob, your two bobs, show someone) + Join the dots (the park swing)"
reading_blocks:
  - {id: comic, reader: "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels"}
  - {id: question, reader: "child 6-8 read-aloud; 9-12 alone"}
  - {id: predict, reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
  - {id: build, reader: "grown-up reads the steps aloud; the child does the steps with the pictures"}
  - {id: try, reader: "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
  - {id: fix, reader: "adult helper, reading it with the child"}
  - {id: logbook, reader: "child 9-12 alone (writes, or says the results to a grown-up)"}
  - {id: mapmark, reader: "grown-up reads aloud; the 6-8 child draws"}
  - {id: science, reader: "child 6-8 read-aloud (two sentences); 9-12 alone"}
  - {id: life, reader: "grown-up reads aloud to 6-8; 9-12 alone"}
  - {id: grownup, reader: "adult helper"}
reading_qualitative:   # per child block: hard words and where each is first shown, prior knowledge, task (hand-written; not generated)
  - {block: "comic p4-p6", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "chain (the three lamp chains drawn long, middle and short, panel 2), clink (the two shades touching with a star, panel 3), caretaker (named by Pia, panel 5; his toolbox in panel 18), bob (Ines points at bob 1 and bob 6, panel 8), swing (the lamps moving, panels 2-4)", prior: "a phone timer counts seconds", task: "follow the story; hold a guess"}
  - {block: "Guess first p6", reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 writes", hard_words: "swing (9-12 line: one swing = away from you and back), bob 1 / bob 6 (the cards ring the longest and the shortest string)", prior: "panel 8: bob 1 is long, bob 6 is short", task: "choose one of three pictures and say why"}
  - {block: "Build and Try it p7-p9", reader: "grown-up reads the steps; the child does them with the pictures", hard_words: "loop (step 1 zoom circle: the loop in the slot), slot (step 1 zoom), dots (the parts strip and step 2: one to six dots on the beam), gauge (parts strip; steps 3-5: upright, triangle up), line (step 4 zoom: line 1 across the middle hole), ruler start (step 10: the ruler flat on the six fronts, two arrows)", prior: "none beyond the comic", task: "hook, check, sit back; start by hand, watch; ruler start, count three times; say or write"}
  - {block: "What did you find? and Logbook p10", reader: "6-8 with a grown-up; 9-12 alone", hard_words: "middle count (the line under the results card), Claim / Evidence / Reasoning (each with its own question and writing line)", prior: "the counts from page 9, said aloud and written on the card by a grown-up", task: "circle a card, say which bob made more swings, say what the caretaker should change; 9-12 fill the table and the ratio, write a CER"}
  - {block: "Mark your map and science p13", reader: "grown-up reads; 6-8 draws; 9-12 alone", hard_words: "steeper (the two diagrams: the short string's curve drawn steeper), pendulum (the two diagrams' title words: a bob on a string)", prior: "the child's own counts", task: "draw in circle 17; say an idea first, then read"}
  - {block: "Try this too and join the dots p14", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "heavy bob (the ring mark, page 2 parts list and the step picture), park swing (the join-the-dots picture)", prior: "the ruler start of page 9, repeated here in full", task: "swap one bob for the heavy bob and watch the row; count two bobs; show someone; join the dots"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg,
  illustrations/guess-a.svg, illustrations/guess-b.svg, illustrations/guess-c.svg,
  illustrations/parts-7.svg, illustrations/step-1.svg, illustrations/step-2.svg, illustrations/step-3.svg, illustrations/step-4.svg, illustrations/step-5.svg, illustrations/step-6.svg,
  illustrations/try-7.svg, illustrations/try-8.svg, illustrations/try-9.svg,
  illustrations/try-10.svg, illustrations/try-11.svg, illustrations/try-12.svg, illustrations/try-13.svg, illustrations/try-14.svg,
  illustrations/circle-cards.svg, illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/why.svg,
  illustrations/heavy.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py AC-3 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 9, "p4 6-8": 54, "p5 6-8": 60, "p6 6-8": 44, "p6 9-12": 29, "p9 9-12": 56, "p10 9-12": 78, "p11 6-8": 52, "p12 6-8": 50, "p13 6-8": 47, "p13 9-12": 74, "p14 9-12": 19}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 9, "sentences": 1, "max_sentence": 9, "fk": 6.3, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 498, "sentences": 41, "max_sentence": 46, "fk": 4.4, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 138, "sentences": 4, "max_sentence": 66, "fk": 13.4, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 779, "sentences": 48, "max_sentence": 48, "fk": 5.7, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 54, "sentences": 12, "max_sentence": 9, "fk": 1.7, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 60, "sentences": 11, "max_sentence": 9, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 7}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 37, "sentences": 10, "max_sentence": 7, "fk": -0.1, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 43, "sentences": 9, "max_sentence": 11, "fk": 0.3, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "page text", "band": "6-8", "words": 7, "sentences": 1, "max_sentence": 7, "fk": -1.1, "note": "page text"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 29, "sentences": 3, "max_sentence": 13, "fk": 3.2, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 286, "sentences": 26, "max_sentence": 25, "fk": 2.6, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 306, "sentences": 29, "max_sentence": 29, "fk": 3.0, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Try it steps", "band": "gu-reads", "words": 194, "sentences": 18, "max_sentence": 31, "fk": 2.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 9, "fk": 2.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "9-12", "words": 56, "sentences": 6, "max_sentence": 14, "fk": 2.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 264, "sentences": 24, "max_sentence": 28, "fk": 3.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 78, "sentences": 13, "max_sentence": 13, "fk": 2.8, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Try it steps", "band": "gu-reads", "words": 131, "sentences": 19, "max_sentence": 12, "fk": 1.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 11, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 52, "sentences": 13, "max_sentence": 11, "fk": 0.5, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 12, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 50, "sentences": 13, "max_sentence": 12, "fk": 1.0, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 3}
    - {"page": 13, "block": "Mark your map", "band": "6-8", "words": 29, "sentences": 4, "max_sentence": 11, "fk": 1.9, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "6-8", "words": 47, "sentences": 6, "max_sentence": 12, "fk": 2.5, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 13, "block": "Try this too", "band": "6-8", "words": 43, "sentences": 8, "max_sentence": 12, "fk": 0.8, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 13, "block": "Everyday life tiles", "band": "6-8", "words": 60, "sentences": 12, "max_sentence": 10, "fk": 0.3, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 13, "block": "Mark your map", "band": "9-12", "words": 5, "sentences": 1, "max_sentence": 5, "fk": -1.8, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 13, "block": "Why it works", "band": "9-12", "words": 69, "sentences": 6, "max_sentence": 18, "fk": 5.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 14, "block": "Try it steps", "band": "6-8", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 5.8, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 14, "block": "Try it steps", "band": "9-12", "words": 19, "sentences": 2, "max_sentence": 10, "fk": 4.9, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 14, "block": "Try it steps", "band": "gu-reads", "words": 394, "sentences": 43, "max_sentence": 31, "fk": 2.2, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
---

+++ page cover

<p class="adv">Adventure 17 · The stairwell · AC-3 Sound</p>

# The Dancing Pendulums

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
What makes one hanging thing swing faster than another?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

<style>.ww{display:grid;grid-template-columns:150mm 32mm;gap:0;align-items:center;margin:0 0 1.5mm}.ww figure.comic{margin:0}.bomlist{margin:0 0 0 2mm;line-height:1.35;font-weight:600}</style>

<div class="ww" markdown="1">
<div markdown="1">

![](illustrations/whoswho.svg){.comic}

</div>
<div markdown="1">

<p class="bomlist">stand ×2<br>beam half ×2<br>bob ×6<br>heavy bob ×1<br>gauge ×1</p>

</div>
</div>

**Needed:** string: about 3.5 m, thin (at most 1.5 mm), not stretchy · wooden skewers: 2, straight, 3 to 4 mm thick, at least 24 cm long after a grown-up snips off the points · tape: a little (strings, skewer ends, feet) · a ruler, at least 25 cm long (30 cm is best), straight · a clock or phone timer · child-safe scissors (for you only).

**Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 17) · coloured pencils or markers (map and page 14) · washers: 2 M8 washers, 16 mm across, at most 1.8 mm thick (the heavy bob, Try this too) · yoghurt pots (keep the parts). Every part has one size: no S, M or L.

::: grown-up Grown-up check
**Plan.** Essential: up to page 13. Another day: Try this too, page 14. Pause? After step 8: stop the bobs with the ruler; leave the frame taped down only in a room no child under 3 can get into, or unhook the bobs into their pot and put it up high, out of reach; bin any broken bit straight away. To go on, start at step 9. **Times:** your jobs before the day about 32 min; set-up 2 min; session 35 min (6–8) or 50 min (9–12); clean-up 3 min.

**At least a day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/AC-3/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 3 plates.

**The heavy bob (5 min), only if you have the 2 washers.** In the slicer, add a pause before the 5.6 mm layer. At the pause, drop both M8 washers flat onto the peg in the heavy bob's pocket, then resume. Keep your fingers away from the hot nozzle and bed. You handle the loose washers, never the child. No washers? Leave the heavy bob out.

**Clear the prints** with your fingers only, no blade: peel off any brim or loose strings; every hole must be open, and no washer may show on the heavy bob.

**Check the skewers (2 min), right after printing.** Snip the points off both skewers with the child-safe scissors, so the ends are blunt; bin the points straight away; you do this, never the child. Scissors crush the skewer? Use kitchen scissors, never a blade. Each skewer must stay at least 24 cm long and must not slide through the gauge's small check hole (too thin: it bends).

**Test fit (2 min), right after printing.** Push a snipped skewer through each hole of the stands and beam halves: it must slide with a gentle push. Loose: one turn of tape round the skewer there. Tight: never force, cut or sand it; try a thinner skewer, or print that part again. Push the string through a beam hole and hook a bob on a loop of it. **A new part is printed before the next session, never during it.**

**Build the frame (3 min), the day before.** Sit where the child will sit. Push both skewers through the head of a stand, its post at the back: this is the left stand. Slide on a beam half, cleats up, dots 1, 2, 3 facing you; then the second, turned round, dots 4, 5, 6 facing you. Push on the right stand, post at the back. Put a small tape flag on each skewer end.

**Set the strings (20 min), the day before.** Cut 6 strings, each 45 cm long. For each number, 1 to 6: tie a small loop, about 1 cm, in the middle of a string. From below, push both ends up through the two holes behind that number's dots.
:::

+++ page bom adult adult2

::: grown-up
Both cleats sit on top of the beam, between the two holes. Wrap each end once, loosely, round the cleat next to its hole. Hook a bob on the loop, slot at the top.

Hold the gauge upright in front of the bob, triangle up, numbers facing you, its top edge flat under the beam. Bend down until your eye is level with line N (about 3 to 9 cm above the table), and look straight through the window. Slide both ends the same amount until line N crosses the middle of the bob's hole. Then wrap each end twice, tight, and tape each wrap down. Unhook the bob. Bin the offcuts straight away.

**Check before every session:** the six bob hooks, the twelve cleats, the stands' skewer holes, the skewers (no splinters), the strings (no fraying) and the heavy bob (no crack, no washer showing). A broken bit: bin it straight away.

**Stop if** a hook, a cleat, a stand or a beam half cracks, a skewer splinters, a string frays, or the heavy bob cracks: stop the bobs with the ruler, put the parts away and keep the heavy bob yourself. A new part is printed, or a new skewer or string fitted, before the next session.

**Session day, set-up (2 min).** On a flat table with a chair in front, you carry the frame by its two stands (the skewer ends stick out a little) to the front of the table, posts at the back: the row of bobs about 20 cm from the edge where the child sits. Tape both feet to the table: one strip over each end tab.

**While you test: stay with the child for the whole session.** **You do:** print, snip the skewers, test the fit, build the frame, set the strings, tape the feet, run the timer, and stay. **The child does:** guesses, hooks on the bobs, checks them with the gauge, starts the swings, counts, watches and says or writes the results.

**Swinging bobs.** From the moment a bob is let go until the ruler stops them all, hands stay out of the frame and every face stays back one ruler-length (30 cm): everyone watches from in front. Only at step 7 does the child reach in, to let go of the next bob; the hand comes straight out.

Nobody leans over the frame. Stop the bobs gently with the ruler, flat against their fronts. String never goes round a finger or a neck.

**Younger children in the house (under 3):** keep the loose washers, the heavy bob, the string offcuts, the snipped skewer points and the frame with its strings out of reach, and bin any broken bit, such as a snapped hook, straight away. Every printed part is bigger than 30 mm; the washers are sealed inside the heavy bob.

**In the story,** the children stand on the landing, away from the stairs; the lamps hang high, and only the caretaker, a grown-up, touches them; Signora Rosa shuts the door with the children well back. At home, never swing or pull a real lamp or its cable; keep fingers away from a closing door.

**What to expect (model estimates, not a bench test).** In 10 seconds bob 1 makes about 13 to 15 swings and bob 6 about 18 to 20. Ten swings take about 7 s (bob 1) and about 5 s (bob 6). With the ruler start, the six bobs spread into a snake, make a zig-zag at about 5 s and are together again at about 10 s. Started by hand one at a time, they are almost never together at 10 s. The heavy bob keeps the same time as the bob it replaces.

**Clean-up (3 min), straight after the session:** stop the bobs with the ruler, unhook them and put them, the gauge and the heavy bob in a pot. The frame can stay built, strings set: free its feet and put it up high, out of reach of children under 3. Keep the parts for later episodes; broken bits go in the bin.

**Ask, don't tell.** Let the child build and test; don't take over, and step in at once for safety. At the guess: "Why do you think so?" Let the first start go messy, then ask: "What was different at the start?" Smallest hint first. Let the child explain first, before you read page 13 together. Link back: "When you timed the water clock, how did you make the turns fair?" Skipped that one? Ask: "How can we make every count start the same way?" Next day: "Where else have you seen something swing?"
:::

+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

<style>.page.comic .box.predict .choice-grid figure.fig svg{max-height:none}.page.comic .box.predict .choice-grid{grid-template-columns:repeat(3,1fr)}</style>

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Bob 1 is long. Bob 6 is short. Which makes more swings in 10 seconds? Point to A, B or C.

<div class="choice-grid three" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
**A** bob 1</div>
<div markdown="1">![](illustrations/guess-b.svg)
**B** bob 6</div>
<div markdown="1">![](illustrations/guess-c.svg)
**C** the same</div>
</div>

Grown-up: the child may say it, or write the letter.

**9–12:** "My guess: in 10 seconds bob 1 makes ___ swings and bob 6 ___, because ___." One swing = the bob goes away from you and comes back. Say it or write it.
:::

<p class="skip">The steps start on the next page.</p>

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.g3 figure.fig{margin:0 0 .8mm}.g3 figure.fig svg{max-height:none}figure.strip{margin:0.5mm 0 1.5mm}figure.strip svg{max-height:none}.box.fix li{line-height:1.35}</style>

## Build it

<span class="reader">grown-up reads</span> A grown-up stays with you. A grown-up has set the strings and taped the frame's feet: don't pull a string or move the frame. String never goes round a finger or a neck.

![](illustrations/parts-7.svg){.strip}

Each bob hangs on its own string loop, under the dots on the beam: one dot for loop 1, six dots for loop 6. The bob on loop 1 is bob 1, and so on. Every bob hangs face to you, its slot at the top. The gauge always goes upright, triangle up, numbers facing you.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Hook any bob onto loop 1. The loop sits at the top of the slot.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Hook bobs 2 to 6 onto loops 2 to 6 the same way.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Hold the gauge's top edge flat under the beam, in front of bob 1.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Bend down, eye level with line 1. Does it cross bob 1's middle hole?

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Check bobs 2 to 6 the same way. One is off? A grown-up resets it.

</div>
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Sit on the chair in front, one ruler-length (30 cm) from the bobs.

</div>
</div>

Fiddly? A grown-up holds the gauge while you look, or hooks a bob on.

A line is off? A grown-up peels the tape and slides both ends of the string the same amount until the line crosses the middle of the hole. Then the grown-up wraps each end twice round its cleat and tapes it.

A hook or a cleat cracks, or a string frays? Stop. A grown-up bins the broken bit and prints a new part, or fits a new string, before the next session.

**Check:** six bobs hang still in a row, each on its own loop, each line on its middle hole.

+++ page build

## Try it 1: start the swings

<span class="reader">grown-up reads</span> A grown-up stays with you and runs the timer. From the moment you let go of a bob until the ruler stops them all, keep your hands out of the frame and your face back one ruler-length (30 cm). Everyone watching does the same. Only at step 7 does the starter's hand go in, to let go of the next bob; it comes straight out. Don't lean over the frame. String never goes round a finger or a neck. To stop the bobs, hold the ruler gently flat against their fronts.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/try-7.svg)

**7. Try it:** start the bobs by hand, one by one, each pulled 6 cm towards you.

</div>
<div markdown="1">

![](illustrations/try-8.svg)

**8.** Watch until a grown-up says "Ten!". Are all six together? Say what you see.

</div>
<div markdown="1">

![](illustrations/try-9.svg)

**9.** Find a way to let all six go at the same moment.

</div>
</div>

Let go of each bob, take your hand out, then reach for the next. A grown-up starts the timer at the last one.

Pause here? Stop the bobs with the ruler. Leave the frame taped down where no child under 3 can get to it, or unhook the bobs into their pot. Come back to step 9.

::: fix If it doesn't work
- **Before anyone fixes anything** (a bob, a string, the feet or a skewer): first stop all the bobs with the ruler. Keep your hands out of the frame and your face back.
- **The bobs jumble and are never together again?** Stop the bobs with the ruler; wait until all six hang still. Hold the ruler flat against all six fronts, across their middle holes (right end higher). Push them back about 2 cm. Keep the ruler straight, then pull it down and back towards you, fast.
- **Still not together after 10 seconds?** Check each bob with the gauge: upright, triangle up, top edge flat under the beam, eye level with the line. Off? A grown-up peels the tape, slides both string ends the same amount until the line crosses the hole's middle, wraps each twice round its cleat and tapes it.
- **A bob twists, or swings sideways?** Push back less; keep the ruler flat on all six.
- **A bob knocks its neighbour?** Push straight back, not sideways. A grown-up evens the two sides of its string.
- **A bob falls off its loop?** Hook it on again, the loop at the top of the slot.
- **A string slips?** A grown-up resets it with the gauge, wraps it twice round its cleat and tapes it.
- **The frame wobbles, or a skewer is loose?** A grown-up tapes the feet down again, or wraps one turn of tape round the skewer.
- **Your counts are different every time?** Count out loud from "Go!". Count three times and keep the middle count.
- **A hook, a cleat, a stand or a beam half cracks, a skewer splinters, or a string frays?** Stop. Put the parts away. A grown-up bins any broken bit and prints a new part, or fits a new skewer or string, before the next session.
:::

+++ page build

## Try it 2: count the swings

<span class="reader">grown-up reads</span> A grown-up stays with you and runs the timer. From the moment the ruler comes away until it stops the bobs, keep your hands out of the frame and your face back one ruler-length (30 cm). Everyone watching does the same. Don't lean over the frame. String never goes round a finger or a neck.

**One swing** = the bob goes away from you and comes back.

**Ruler start, every time:** first stop the bobs with the ruler and wait until all six hang still. Hold the ruler flat against the fronts of all six bobs, across their middle holes (right end higher). Push them back about 2 cm. Keep the ruler straight, then pull it down and back towards you, fast. To stop the bobs, hold the ruler gently flat against their fronts.

Hard to do? A grown-up does the ruler start while you count.

**Fair test:** start all six the same way every time, with the ruler. A grown-up says "Go!" and starts the timer as the ruler comes away, and says "Stop!" at 10 seconds. Count each bob three times.

<div class="g3" markdown="1">
<div markdown="1">

![](illustrations/try-10.svg)

**10.** Start all six with the ruler.

</div>
<div markdown="1">

![](illustrations/try-11.svg)

**11.** Count bob 1's swings out loud until "Stop!".

</div>
<div markdown="1">

![](illustrations/try-12.svg)

**12.** Count bob 1 two more times, each from a new ruler start.

</div>
<div markdown="1">

![](illustrations/try-13.svg)

**13.** Count bob 6 three times, each from a new ruler start.

</div>
<div markdown="1">

![](illustrations/try-14.svg)

**14.** Watch the whole row from a new ruler start. Together at "Ten!"?

</div>
</div>

Say each count out loud: a grown-up writes it on the results card on the next page. Count with short words, or a grown-up counts with you.

**9–12:** Also time it. A grown-up does the ruler start; you hold the timer. Time 10 swings of bob 1, three times, then of bob 6, three times. Start the timer at "zero" as the bob comes back to you. Stop it at "ten". Write each time in the 9–12 Logbook on the next page.

**6–8:** My guess was: bob 1 · bob 6 · the same. Circle it again.

+++ page build

<style>.page.build .wline{height:7mm;border-bottom:0.3mm solid #8c959f;margin:0 0 1.2mm}.cer{display:grid;grid-template-columns:auto 1fr;gap:0 3mm;align-items:end;margin:0 0 1mm}.cer p{margin:0}.cer .wl{border-bottom:0.3mm solid #8c959f;height:7mm}</style>

## Try it: what did you find?

**My results card.** A grown-up writes each count as the child says it.

<div class="card" markdown="1">
| | try 1 | try 2 | try 3 | middle |
|---|---|---|---|---|
| **bob 1: swings in 10 s** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **bob 6: swings in 10 s** | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **together at 10 s? yes / no** | &nbsp; | | | |
</div>

<span class="reader">grown-up reads</span> Middle count: put the three in order and take the middle one.

Your guess: A, B or C? Circle it again.

![](illustrations/circle-cards.svg){.strip}

Look at your middle counts. Which bob made more swings in 10 seconds? Bob 1, bob 6, or the same? Or are you not sure yet? That is a real answer. Count again another day.

<span class="reader">grown-up reads</span> **Time left?** You choose any two other bobs. Guess which makes more swings. Count them now, three times each, with the ruler start.

Signora Rosa's three lamps are all the same. They hang on a long, a middle and a short chain. What should the caretaker change to stop the clink? ______________

<span class="reader">grown-up reads</span> Grown-up: the child may say it while you write.

<div class="nine-twelve" markdown="1">

**9–12 Logbook.** Your times for 10 swings, three tries each. One swing = the middle time ÷ 10.

<div class="card" markdown="1">
| | beam to the middle of the bob (mm) | try 1 (s) | try 2 (s) | try 3 (s) | middle (s) | one swing (s) |
|---|---|---|---|---|---|---|
| **bob 1** | 126 | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
| **bob 6** | 67 | &nbsp; | &nbsp; | &nbsp; | &nbsp; | &nbsp; |
</div>

Bob 1's middle hangs 126 mm below the beam, bob 6's 67 mm. 126 ÷ 67 = about 1.9. Bob 1's one swing ÷ bob 6's one swing = ___.

<div class="cer" markdown="1">
<p><b>Claim.</b> What did you see?</p><div class="wl"></div>
<p><b>Evidence.</b> Your middle times: bob 1 ___ s, bob 6 ___ s.</p><div class="wl"></div>
</div>

**Reasoning.** Compare the "beam to the middle" column with the one-swing column. What goes with what?

<div class="wline"></div>

</div>

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish p{margin:0 0 1.2mm}.page.finish .box{margin:1.5mm 0}.gw{display:grid;grid-template-columns:60mm 1fr;gap:0 5mm;align-items:center}.gw figure.comic{margin:0}.g2{display:grid;grid-template-columns:5fr 7fr;gap:0 6mm}.g2 p{margin:0 0 1mm}.page.finish .tiles{grid-template-columns:repeat(4,1fr);gap:2.5mm}.page.finish .tile{padding:1.6mm 2mm}.page.finish .tile p{margin:0}.page.finish .bubbles{grid-template-columns:1fr 1fr}.why1 figure.fig{margin:0 0 1mm}.why1 figure.fig svg{max-height:none}</style>

<div class="half-title">Well done, explorer!</div>

::: stamp Mark your map
<div class="gw" markdown="1">
<div markdown="1">

![](illustrations/mapmark.svg){.comic}

</div>
<div markdown="1">

<span class="reader">grown-up reads</span> Well done, explorer! Draw a long bob and a short bob in circle 17. Then colour Coil's trail to circle 18. Or tell a grown-up what to draw. **9–12:** You may add three words.

</div>
</div>
:::

<div class="half-title">The science of swings</div>

::: why Why it works
Say your idea first. Why did bob 6 make more swings?

<div class="why1" markdown="1">

![](illustrations/why.svg)

</div>

<div class="g2" markdown="1">
<div markdown="1">

Bob 1 has a long string. Bob 6 has a short one. A **shorter** pendulum swings there and back **faster** than a longer one. A short string makes a **steeper** curve: the bob comes back sooner.

</div>
<div markdown="1">

**9–12:** Check yours. On a short string, the same push back makes a steeper curve. So the bob is pulled back harder and comes back sooner. The swing time grows more slowly than the length: four times the length gives twice the swing time. In 10 seconds the six bobs make about 14, 15, 16, 17, 18 and 19 swings. So, started together, they are together again after 10 seconds.

</div>
</div>
:::

<div class="half-title">Swings in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> **Park swing.** A swing on long chains goes there and back slowly. Sit in the middle and hold on.

</div>
<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> **Clock.** Some old clocks have a pendulum. Its length keeps the clock on time.

</div>
<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> **Walking.** Your legs swing as you walk. Short legs take quick little steps.

</div>
<div class="tile" markdown="1">

<span class="reader">grown-up reads</span> **Crane.** A hook on a long cable swings slowly. The driver moves it gently.

</div>
</div>

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Try this too: the heavy bob.** Will it stay together with the others? Guess first.

</div>
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Try this too: your two bobs.** You choose any two. Which makes more swings? Guess first. How to run both, another day, with a grown-up: page 14.

</div>
</div>


+++ page life

<style>.page.life p{margin:0 0 1.1mm;line-height:1.35}.page.life h2{margin:0 0 1.2mm}.hv{display:grid;grid-template-columns:1fr 40mm;gap:0 5mm;align-items:start}.hv figure.fig{margin:0}.hv figure.fig svg{max-height:none}</style>

## Try it again, another day: Try this too

<span class="reader">grown-up reads</span> A grown-up stays with you and runs the timer. From the moment the ruler comes away until it stops the bobs, keep your hands out of the frame and your face back one ruler-length (30 cm). Everyone watching does the same. Don't lean over the frame. String never goes round a finger or a neck.

**Set-up:** a grown-up tapes the frame's feet to the table. Hook on the six bobs. A grown-up checks each with the gauge, eye level with its line. Sit on the chair in front.

**Ruler start:** first wait until all six hang still. Hold the ruler flat against the fronts of all six bobs, across their middle holes (right end higher). Push them back about 2 cm. Keep it straight, then pull it down and back towards you, fast. To stop the bobs, hold the ruler gently flat against their fronts. Hard to do? A grown-up does the ruler start.

**Stop if** a hook, a cleat, a stand or a beam half cracks, a skewer splinters or a string frays: stop the bobs with the ruler and put the parts away. A grown-up bins any broken bit and prints a new part, or fits a new skewer or string, before the next session.

<div class="hv" markdown="1">
<div markdown="1">

**The heavy bob.** It has two washers sealed inside. It takes the place of one bob (6–8: bob 3; 9–12: you choose, from bob 2 to bob 5). Change only that bob; never a string. Unhook that bob. Lift it a little; slide the loop out at the edge. Hook the heavy bob on its loop, slot at the top. Start all six with the ruler. At "Ten!", is the heavy bob in line?

</div>
<div markdown="1">

![](illustrations/heavy.svg)

</div>
</div>

Fiddly? A grown-up hooks it on. If the heavy bob cracks open, stop: give it to a grown-up. No washers, so no heavy bob? Do only Your two bobs.

**Your two bobs.** Count each one three times. Grown-up: bobs next to each other differ by only 1 swing in 10 seconds, too close to count. Bobs far apart show it best.

**Show someone** aged 3 or older. Ask them to guess first: when are all six together again? (9–12: explain why bob 6 makes more swings than bob 1. Your middle times: bob 1 ___ s, bob 6 ___ s.)

After: stop the bobs with the ruler. The bobs and the heavy bob go back in their pot, up high.

<div class="half-title">Join the dots!</div>

Join the dots from 1 to 22. What is in the park? Draw who sits on it.

![](illustrations/activity.svg){.comic}

<p class="credit" style="font-size:11pt">StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md</p>
