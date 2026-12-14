---
exp_id: FL-5
title: "Water Walks Uphill"
band: [6-8, 9-12]
week: 13
adventure: 11  # station ordinal (cover Adventure 11, map circle 11)
tier: core
difficulty: 2
session_minutes: {6-8: 43, 9-12: 57}
reading_scope: all-read-aloud
format: "16-page comic booklet (tools/booklet_format.py FL-5: the page ladder decided 16); words from content/FL-5/script.md; comic script: illustrations/make_comic.py (20 panels); technical figures: illustrations/make_figs.py (CAD meshes of experiments/FL-5/cad/ posed by fl_5.py, figlib.py)"
pages:   # one '+++ page' marker per printed page (tools/render.py); tools/check_pdf.py checks exactly 16
  1: "cover: title, cover picture (the courtyard table: bowl, stand and full jug; Pia holds the screw above the bowl, in no seat; the two seed trays), Explorer's Question, facts"
  2: "What you need: who's who, parts tray from the CAD, home kit, Needed / Nice to have; Grown-up check (plan, printing, test fit, set-up starts)"
  3: "Grown-up check, continued (set-up, checks, safety while testing, time cap, who does what, the jug, the turning parts, stop, under 3, story hazards, clean-up, Ask don't tell)"
  4: "comic part 1, panels 1-4 (watering a low and a high tray mug by mug; if only water could walk uphill; Coil's spiral shell; can a spiral carry anything?)"
  5: "comic part 1, panels 5-8 (Ines prints the parts, children away; the screw can sit at 25 or 45; the trays' edges as high as the cup's rim and flag H; fair test recall)"
  6: "comic part 1, panels 9-12 (which tilt? three guesses on cards A, B, C held by the guessers) + Guess first!"
  7: "Build it, steps 1-5 (stand, water, jug, top-up)"
  8: "Build it, steps 6-8 (crank, screw at 25, cup); check, stiff, two tilts, Stop; If it doesn't work (before Try it 1)"
  9: "Try it 1, steps 9-12 (arrow 1, look, arrow 2, empty the cup); If it doesn't work, continued; pause line"
  10: "Try it 2 at 25, steps 13-16 (cup in, look at flag H, count, write); counting rules; My results card"
  11: "Change the tilt to 45 (steps 17-20, a grown-up) and Try it 3 at 45 (steps 21-24)"
  12: "What did you find? (guess tick row, my results, which tilt needed fewer turns, my choice) + 9-12 Logbook + What to expect (grown-up, upside down)"
  13: "comic part 2, panels 13-16 (arrow 1: no water; turn the other way; water sits in little pockets; the results card and the rub-out impulse)"
  14: "comic part 2, panels 17-20 (keep the guess; at 45 the spout is above flag H; the trays watered at the right heights; Next Pull: the stopped clock and the drip)"
  15: "Well done + mark the map (circle 11, trail to circle 12); The science of the screw (two section pictures, pockets); Try this too; Show someone"
  16: "Screws that lift, in everyday life (4 tiles: river fields, water works, grain, a chocolate fountain) + Finish the screw (activity F, the courtyard water butt)"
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
reading_qualitative:   # per child block: new words and where each is first shown, prior knowledge, task (hand-written; not generated)
  - {block: "comic p4-p6, p13-p14", reader: "grown-up reads aloud to 6-8; 9-12 alone", hard_words: "spiral (p4 panel 3, Coil's shell in the Looker's lens), tray and plank (p4 panel 1, drawn on the table), screw (p5 panel 6, the printed screw in Pia's hands), tilt, 25 and 45 (p5 panel 6, the numbers on the stand; p6 cards), flag H (p5 panel 7, the post with the H and its level line), pockets (p13 panel 15, the close-up of water between the turns), spout (p14 panel 18, Pia points at it)", prior: "a fair test changes one thing (restated in Mira's bubble p5)", task: "follow the story; hold a guess (p6)"}
  - {block: "Explorer's Question p1", reader: "6-8 read-aloud; 9-12 alone", hard_words: "spiral, tilt (the cover picture: the screw held at a slant)", prior: "none", task: "listen and wonder"}
  - {block: "Guess first p6", reader: "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 says or writes", hard_words: "tilt (cards A-C: gentle 25 and steep 45 screws beside the trays)", prior: "the two trays' heights (p5 panel 7)", task: "choose one of three pictures"}
  - {block: "Build and Try it p7-p11", reader: "grown-up reads aloud; the child does", hard_words: "fill line (step 2 close-up), rails and kerb (step 4), shaft (step 6), window and pins for 25 (step 7), top seat (step 19), arrow 1 and arrow 2 (steps 9 and 11, the numbers on the crank), spout (p10, said in words beside step 14), middle value (9-12, p10, worked example)", prior: "counting turns aloud", task: "turn, count, look, say or write a number"}
  - {block: "What did you find? p12", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "fewer turns, more water in each turn (said in the same sentence), Not sure yet", prior: "the child's own numbers on the card, p10", task: "tick the guess, copy two numbers, choose a tilt for each tray"}
  - {block: "Logbook p12", reader: "9-12 alone", hard_words: "claim, evidence, reasoning (each with its question)", prior: "the results card", task: "write or say three short answers"}
  - {block: "Mark the map p15", reader: "grown-up reads; 6-8 draws", hard_words: "circle 11, trail (the map picture beside the text)", prior: "the journey map", task: "draw a mark and colour a trail"}
  - {block: "Science p15", reader: "6-8 two sentences read aloud; 9-12 alone", hard_words: "pockets (the section pictures beside the text), depends", prior: "the child's own results and panel 15", task: "listen, then explain in own words"}
  - {block: "Try this too and Show someone p15", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "one turn every two seconds, compare, change one thing", prior: "the results card", task: "6-8 one choice and a guess; 9-12 name one change"}
  - {block: "Everyday life and activity p16", reader: "grown-up reads to 6-8; 9-12 alone", hard_words: "water works, grain, chocolate fountain (each with its tile picture)", prior: "the screw lifts water", task: "listen and talk; draw the missing turns"}
illustrations: [illustrations/cover.svg, illustrations/facts.svg, illustrations/whoswho.svg, illustrations/bom.svg, illustrations/kit.svg,
  illustrations/comic-1.svg, illustrations/comic-2.svg, illustrations/comic-3.svg, illustrations/guess-a.svg, illustrations/guess-b.svg, illustrations/guess-c.svg,
  illustrations/parts-strip.svg, illustrations/step-1.svg ... illustrations/step-8.svg, illustrations/try-9.svg ... illustrations/try-24.svg,
  illustrations/comic-4.svg, illustrations/comic-5.svg, illustrations/mapmark.svg, illustrations/why.svg,
  illustrations/life-farm.svg, illustrations/life-works.svg, illustrations/life-grain.svg, illustrations/life-choc.svg, illustrations/activity.svg]
reading_check:   # GENERATED by tools/reading_check.py FL-5 (re-run after every text change; do not edit)
  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"
  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; 9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / >= 40 (9-12) words"
  ok: true
  flags: []
  page_totals: {"p1 6-8": 12, "p4 6-8": 60, "p5 6-8": 58, "p6 6-8": 6, "p6 9-12": 21, "p10 9-12": 33, "p11 9-12": 1, "p12 9-12": 60, "p13 6-8": 47, "p14 6-8": 60, "p15 6-8": 55, "p15 9-12": 79, "p16 6-8": 60, "p16 9-12": 51}
  blocks:
    - {"page": 1, "block": "Explorer's Question", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 2.5, "note": "child 6-8 read-aloud; 9-12 alone"}
    - {"page": 2, "block": "Grown-up check", "band": "adult", "words": 341, "sentences": 28, "max_sentence": 41, "fk": 4.8, "note": "adult helper"}
    - {"page": 2, "block": "What you need notes", "band": "adult", "words": 168, "sentences": 4, "max_sentence": 117, "fk": 17.0, "note": "grown-up reads the parts and home-kit notes; the child points at the pictures"}
    - {"page": 3, "block": "Grown-up check", "band": "adult", "words": 817, "sentences": 55, "max_sentence": 45, "fk": 4.8, "note": "adult helper"}
    - {"page": 4, "block": "comic bubbles and captions (comic-1.svg)", "band": "6-8", "words": 60, "sentences": 12, "max_sentence": 12, "fk": 0.9, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 5}
    - {"page": 5, "block": "comic bubbles and captions (comic-2.svg)", "band": "6-8", "words": 58, "sentences": 9, "max_sentence": 11, "fk": 0.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 6, "block": "comic bubbles and captions (comic-3.svg)", "band": "6-8", "words": 6, "sentences": 1, "max_sentence": 6, "fk": -1.4, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 1}
    - {"page": 6, "block": "Guess first!", "band": "6-8", "words": 57, "sentences": 10, "max_sentence": 12, "fk": 0.1, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Guess first!", "band": "9-12", "words": 21, "sentences": 4, "max_sentence": 7, "fk": -1.2, "note": "grown-up reads the 6-8 lines; the child points at A, B or C; 9-12 sentence alone"}
    - {"page": 6, "block": "Grown-up check", "band": "adult", "words": 13, "sentences": 2, "max_sentence": 8, "fk": -1.3, "note": "adult helper"}
    - {"page": 7, "block": "Build steps", "band": "gu-reads", "words": 190, "sentences": 14, "max_sentence": 33, "fk": 3.3, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 8, "block": "Grown-up check", "band": "adult", "words": 75, "sentences": 8, "max_sentence": 13, "fk": 4.9, "note": "adult helper"}
    - {"page": 8, "block": "If it doesn't work", "band": "gu-reads", "words": 90, "sentences": 10, "max_sentence": 25, "fk": 1.9, "note": "adult helper, reading it with the child"}
    - {"page": 8, "block": "Build steps", "band": "gu-reads", "words": 248, "sentences": 19, "max_sentence": 35, "fk": 3.2, "note": "grown-up reads the steps aloud; the child does the steps with the pictures"}
    - {"page": 9, "block": "If it doesn't work", "band": "gu-reads", "words": 263, "sentences": 27, "max_sentence": 26, "fk": 2.5, "note": "adult helper, reading it with the child"}
    - {"page": 9, "block": "Try it steps", "band": "gu-reads", "words": 239, "sentences": 23, "max_sentence": 33, "fk": 2.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "Try it steps", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 10, "fk": 0.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "Logbook", "band": "9-12", "words": 29, "sentences": 4, "max_sentence": 11, "fk": 3.9, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 10, "block": "Try it steps", "band": "9-12", "words": 4, "sentences": 2, "max_sentence": 3, "fk": -0.1, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 10, "block": "Try it steps", "band": "gu-reads", "words": 459, "sentences": 47, "max_sentence": 33, "fk": 2.5, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 11, "block": "Try it steps", "band": "6-8", "words": 2, "sentences": 1, "max_sentence": 2, "fk": -3.0, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 11, "block": "Try it steps", "band": "9-12", "words": 1, "sentences": 1, "max_sentence": 1, "fk": -3.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 11, "block": "Try it steps", "band": "gu-reads", "words": 463, "sentences": 47, "max_sentence": 33, "fk": 2.4, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 12, "block": "Logbook", "band": "9-12", "words": 60, "sentences": 8, "max_sentence": 15, "fk": 1.3, "note": "child 9-12 alone (writes, or says the results to a grown-up)"}
    - {"page": 12, "block": "Try it steps", "band": "gu-reads", "words": 135, "sentences": 18, "max_sentence": 20, "fk": 1.3, "note": "grown-up reads the numbered steps aloud; the child does; every step has a picture"}
    - {"page": 13, "block": "comic bubbles and captions (comic-4.svg)", "band": "6-8", "words": 47, "sentences": 12, "max_sentence": 12, "fk": -0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 6}
    - {"page": 14, "block": "comic bubbles and captions (comic-5.svg)", "band": "6-8", "words": 60, "sentences": 12, "max_sentence": 8, "fk": 0.3, "note": "child 6-8 read-aloud (story): speech bubbles, captions and sound words, 20 panels", "bubbles": 8}
    - {"page": 15, "block": "Mark your map", "band": "6-8", "words": 24, "sentences": 4, "max_sentence": 9, "fk": 1.0, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 15, "block": "Why it works", "band": "6-8", "words": 27, "sentences": 4, "max_sentence": 9, "fk": 2.8, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 15, "block": "page text", "band": "6-8", "words": 28, "sentences": 4, "max_sentence": 11, "fk": 0.6, "note": "page text"}
    - {"page": 15, "block": "Mark your map", "band": "9-12", "words": 7, "sentences": 1, "max_sentence": 7, "fk": 0.6, "note": "grown-up reads aloud; the 6-8 child draws"}
    - {"page": 15, "block": "Why it works", "band": "9-12", "words": 64, "sentences": 7, "max_sentence": 13, "fk": 3.3, "note": "child 6-8 read-aloud (two sentences); 9-12 alone"}
    - {"page": 15, "block": "page text", "band": "9-12", "words": 8, "sentences": 1, "max_sentence": 8, "fk": 2.3, "note": "page text"}
    - {"page": 15, "block": "Grown-up check", "band": "adult", "words": 43, "sentences": 2, "max_sentence": 34, "fk": 6.0, "note": "adult helper"}
    - {"page": 16, "block": "Try this too", "band": "6-8", "words": 30, "sentences": 4, "max_sentence": 12, "fk": 2.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 16, "block": "Everyday life tiles", "band": "6-8", "words": 48, "sentences": 6, "max_sentence": 12, "fk": 2.8, "note": "grown-up reads aloud to 6-8; 9-12 alone"}
    - {"page": 16, "block": "page text", "band": "6-8", "words": 12, "sentences": 2, "max_sentence": 7, "fk": 0.5, "note": "page text"}
    - {"page": 16, "block": "Try this too", "band": "9-12", "words": 39, "sentences": 5, "max_sentence": 15, "fk": 1.7, "note": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests"}
    - {"page": 16, "block": "page text", "band": "9-12", "words": 12, "sentences": 1, "max_sentence": 12, "fk": 2.9, "note": "page text"}
    - {"page": 16, "block": "Grown-up check", "band": "adult", "words": 200, "sentences": 12, "max_sentence": 35, "fk": 4.9, "note": "adult helper"}
---


+++ page cover

<p class="adv">Adventure 11 · Water Upstairs · FL-5 Water</p>

# Water Walks Uphill

![](illustrations/cover.svg){.comic}

::: question Explorer's Question
Can a turning spiral lift water uphill? Is there one best tilt?
:::

![](illustrations/facts.svg){.comic}

+++ page bom adult

## What you need

![](illustrations/whoswho.svg){.comic}

![](illustrations/bom.svg)

![](illustrations/kit.svg){.comic}


**Printed:** about 77 g PLA (4 parts) · **Top-up:** none (0 EUR) · **Needed:** tap water, about 3 cm deep, in the kitchen sink (or a plastic washing-up bowl, never glass): flat bottom inside at least 260 × 200 mm, sides 80 to 200 mm high · a measuring jug, plastic, 1 litre or more: base 80 to 110 mm across, no taller than 200 mm, with a 1 litre mark (most plastic 1 litre jugs fit; if not, a 1.5 litre plastic bottle, full and capped, stands in its place) · a yoghurt pot (to top up or scoop out a little water; steps 5 and 20) · paper (kitchen paper or old newspaper) for spills (for safety)

**Nice to have:** pencil (write, or say it) · a clock or timer (the time cap) · journey map, A3 or 2 × A4 (mark circle 11) · coloured pencils or markers (map and page 16) · more yoghurt pots (store the parts). Sink too high? Use the bowl on a table: no step needed.

::: grown-up Grown-up check
**Plan.** Essential: up to page 15, without Try this too (optional, 10 min, page 16: another day, never after Try it 3). Another day: page 16. Pause? After Try it 1 (lift the screw out; empty the jug, the cup, the screw and the sink or bowl first). To go on: another day, set up, do steps 1–8, then start at step 13. **Times:** print a day ahead, about 2.3 h (A1 mini: 2.5 h, 2 plates), 77 g (estimates); test fit 2 min; set-up 6 min; session 32 min (6–8) or 46 min (9–12); clean-up 5 min.

**The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/FL-5/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. Stand the screw up, mouth on the bed, with a 5 mm brim. **Clear the prints:** peel off the brim with your fingers only.

**Test fit (2 min), right after printing,** so a reprint is done before session day. With no water, push the crank on until it clicks; pull it gently: it stays. Put the screw in both positions, 25 and 45, with one hand holding the stand down. At 25 its mouth slides down through the window onto the two pins for 25; at 45 it clicks into the top seat. In both, it must turn freely, and the crank must touch nothing. The cup must slide in and out. There are no S or L sizes. If a part is tight, loose or rubs, never force, cut or sand it: print that part again. **A new part is printed before the next session, never during it.**

**Session day, set-up (6 min).** Choose a flat place at the bottom of the sink, away from the plughole. A bowl stands steady on a table, back from the edge, with paper under it. Put in the plug and lay paper where drips may fall. Keep phones, cables and plugs away from the water.

:::


+++ page bom adult adult2

::: grown-up Grown-up check, continued
Any child who needs a step stands on a wide, steady one, and you stay within arm's reach.

**Check before every session:** the screw, stand, crank and cup; look closely at the crank's clip and knob, the top seat's two horns, flag H, the seat brackets and the screw's thin walls. A broken bit: bin it straight away, and print that part again before the next session.

**While you test: stay beside the water for the whole session, and stay with the child.** Never leave a child alone with the water, not even for a moment. Tap water only; nobody drinks it. Sink or bowl: plastic or metal, never glass. The printed cup is not for drinking (the crossed-out glass on its front says so): no printed part goes near a mouth. Wipe spills at once: a wet floor is slippery.

**The time cap is a stop: 45 min (6–8) or 60 min (9–12),** from the start of set-up to the end of clean-up. A try that reaches 100 turns ends the tries at that tilt: its result is 100+. No new try starts after minute 30 (6–8) or 38 (9–12). Try it 3 not started by minute 27 (6–8) or 30 (9–12)? Stop after Try it 2; another day, set up, do steps 1–8, then go on from step 17. Try this too: never in the same session as Try it 3. Tries ended after minute 32 (6–8) or 38 (9–12)? Mark the map the next day; never skip the results or the story.

**You do:** print, set up, pour water, lift and empty the jug, put the screw in and take it out, and stay. **The child does:** guesses, pushes the crank on, slides the cup in and out, turns the crank, counts, looks and records.

**The full jug keeps the stand steady.** Fill it to 1 litre and stand it in the middle of the two long side rails, behind the kerb, handle pointing away from the child; push it: no wobble. Only you move it. Never turn the crank without the full jug in place. The child turns with one hand and keeps the other on the edge of the sink or bowl, away from the jug and the screw.

**The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. Nobody reaches for the cup while the screw turns.

**To change the tilt,** the child lets go and all other hands stay away. You lift the screw right out with two hands, then put it in its new place. The child comes back only when you have taken your hands away.

**Stop if** the screw, the stand, the crank or the cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank, lift the screw out, then lift out the jug and let the water out. Print a new part before the next session.

**Younger children in the house (under 3):** bin any broken bit, such as a snapped crank knob, seat horn, stop pin, bracket or flag, and keep all the parts, the jug and the water out of their reach. Every whole part is longer than 30 mm; there are no other small parts.

**In the story,** Ines stands beside the rain tub and its water all the time. At home, use only your sink or bowl, never a tub, a pond, a river, a puddle or a water butt. Nobody climbs on the table or the plank. The story's printer runs with children away from it: do the same at home.

**Clean-up (5 min), straight after the session:** lift the screw out; empty the jug, the cup and the screw into the sink; take out the stand; let the water out of the sink, or empty the bowl into it. Dry the parts and the floor. Keep the printed parts together and dry, out of reach of children under 3. Recycle clean, dry paper; wet kitchen paper and broken bits go in the bin.

**Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" Let the result surprise them, then ask "Why?" Start with the smallest hint: "Where is the water inside the screw now?" One question at a time; it is not a quiz, and silence is fine. Step in at once for safety. After the tries, ask: "Which number made you think again?" Before you read the science page, let the child explain first. Link back: "In a fair test, what stays the same?" Next day, ask: "When would you use each tilt?" Both tilts can be right; let the child find other uses.
:::


+++ page comic

![](illustrations/comic-1.svg){.comic}

+++ page comic

![](illustrations/comic-2.svg){.comic}

+++ page comic

![](illustrations/comic-3.svg){.comic}

::: predict Guess first!
<span class="reader">grown-up reads</span> Guess first! Which tilt for each tray? Point to A, B or C. Say it or write it. 25° and 45° (degrees) are the two tilts.

<div class="choice-grid" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
**A** 25° for both</div>
<div markdown="1">![](illustrations/guess-b.svg)
**B** 45° for both</div>
<div markdown="1">![](illustrations/guess-c.svg)
**C** one tilt for each tray</div>
</div>

Best tilt: first, the water must get up to the tray's edge. Then: fewer turns is better.

**9–12:** "Low tray: I choose ___. High tray: I choose ___, because ___." Say it or write it.

The steps are on the next page.
:::

::: grown-up
Grown-up: ask "Why do you think so?" Don't say which is right.
:::

+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Build it

<span class="reader">grown-up reads</span> A grown-up does steps 1 to 5 and step 7. **A grown-up stays beside the water the whole time. Never leave a child alone with the water.**

**Child: hands off the stand until the full jug is on the rails. In step 7, hands away until the grown-up lets go of the screw.**

![](illustrations/parts-strip.svg)

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-1.svg)

**1.** Grown-up: stand the stand in the empty sink or bowl, cup side towards the child.

</div>
<div markdown="1">

![](illustrations/step-2.svg)

**2.** Grown-up: with the jug, pour tap water in, to just under the fill line.

</div>
<div markdown="1">

![](illustrations/step-3.svg)

**3.** Grown-up: fill the jug with water to the 1 litre mark.

</div>
<div markdown="1">

![](illustrations/step-4.svg)

**4.** Grown-up: stand the full jug in the middle of both rails, handle away from the child. Push it: no wobble.

</div>
<div markdown="1">

![](illustrations/step-5.svg)

**5.** Grown-up: top up to the fill line (sink: tap; bowl: yoghurt pot).

</div>
</div>

**Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out. **Wipe spills at once: a wet floor is slippery.**


+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.upside{transform:rotate(180deg)}.tickrow{gap:2mm;margin:1mm 0}.tickrow figure.fig{margin:0}.tickrow figure.fig svg{max-height:22.5mm}.tile p{line-height:1.35}.page.finish .box.grown-up{column-count:1;margin:1mm 0}.page.build .box.grown-up{column-count:1}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Build it, steps 6 to 8

<span class="reader">grown-up reads</span> **A grown-up stays beside the water the whole time. Never leave a child alone with the water.**

**Child: hands off the stand until the full jug is on the rails. In step 7, hands away until the grown-up lets go of the screw.**

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/step-6.svg)

**6.** Push the crank onto the screw's shaft, arrows out, until it clicks.

</div>
<div markdown="1">

![](illustrations/step-7.svg)

**7.** Grown-up: slide the screw's mouth through the window, onto the two pins for 25.

</div>
<div markdown="1">

![](illustrations/step-8.svg)

**8.** Slide the cup in from the front, tab towards you, until it stops.

</div>
<div markdown="1">

**Stiff?** If a push in step 6 or 8 is stiff, ask a grown-up to do it. Never force it.

</div>
</div>

**Check before you turn:** the full jug stands in the middle of both rails, and a grown-up's push does not make it wobble; the water is at the fill line; nothing touches the crank.

**The stand has two tilts.** 25: the screw goes through the window. 45: the screw clicks into the top seat. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw.

**Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out. **Wipe spills at once: a wet floor is slippery.**

::: fix If it doesn't work
- **The stand rocks or slides, or moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks that the full jug is on both rails, then lifts out the screw, then the jug, and finds a flatter place. Then the stand goes in, then the full jug, then the screw. The child stays back until the full jug is on the rails again.
- **Water on the table or floor?** Stop. A grown-up wipes it up at once: a wet floor is slippery.
:::

::: grown-up What to expect
<div class="upside" markdown="1">

**Grown-up only, printed upside down.** Model estimates, not a bench test. 25: about 5 to 18 turns a try, spout below flag H. 45: about 14 to 55 turns a try, spout above flag H. 6–8 results are two tries added: about twice these. Arrow 1: no water. If several things are off at once, counts can be 3 to 100+. Look at which tilt needs fewer turns, not at the exact numbers.

</div>
:::



+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Try it 1: which way?

<span class="reader">grown-up reads</span> **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

::: fix If it doesn't work, continued
- **The screw rubs, jumps or won't click into the top seat?** Let go; hands away until the screw is back. A grown-up lifts it out, wipes both seats and puts it back. Still wrong? Stop, never force it: ask a grown-up to print a new stand before the next session.
- **The crank slips or won't click on?** Stop; never force it. Ask a grown-up to print a new crank before the next session.
- **Water misses the cup, or the cup won't slide?** Let go. When the screw has stopped, slide the cup in until it stops. If it won't slide, ask a grown-up to print a new cup before the next session.
- **No water after 10 turns the way arrow 1 points?** Keep that result. Turn the way arrow 2 points.
- **No water the way arrow 2 points?** Let go, and keep your hands away until the grown-up has finished. A grown-up checks that the screw's mouth touches the two pins for its tilt, and brings the water to the fill line, never above it.
- **The counts at one tilt are very different?** Use one steady turn a second, with water at the fill line. Keep the counts; do all the tries at that tilt again.
- **Water runs down the outside of the screw, not into the cup?** Let go. When it has stopped, a grown-up dries the top rim and the tube's outside with kitchen paper. Turn one steady turn a second. Still running down? Keep counting: write the number and tell a grown-up.
:::

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-9.svg)

**9. Try it:** turn the crank 10 times, the way arrow 1 points.

</div>
<div markdown="1">

![](illustrations/try-10.svg)

**10.** Let go. Look in the cup. What do you see? Why, do you think? Say it.

</div>
<div markdown="1">

![](illustrations/try-11.svg)

**11.** Guess: what will the way arrow 2 points do? Turn that way until water falls in the cup.

</div>
<div markdown="1">

![](illustrations/try-12.svg)

**12.** Let go. When the screw stops, empty the cup into the sink or bowl.

</div>
</div>

**Grown-up:** after step 10, ask "What do you notice?" before any hint; let the result surprise them.

**Pausing here?** A grown-up lifts the screw out and empties the jug, the cup, the screw and the sink or bowl. Another day: set up, do steps 1–8, then start at step 13.



+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Try it 2: the screw at 25

<span class="reader">grown-up reads</span> **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

**How to count:** turn the way arrow 2 points, one turn a second. The turn that brings the first water into the cup is turn 1. Not full after 100 turns? Stop and write 100+: that is your result for this tilt, with no more tries at it. **Lost count, or stopped half-way?** Let go, empty the cup, and do that try again. **Tired, or hard to turn?** A grown-up turns slowly and the child counts, or the child turns and a grown-up counts along and watches the cup. Either hand can turn. **The stand moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks the full jug is on both rails.

**To look at flag H (step 14):** the spout is the lowest point of the screw's top rim: water falls from there. Let go of the crank first. Look from straight in front, never over the screw. On a step? Step down before you crouch.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-13.svg)

**13.** Slide the empty cup in until it stops. Stiff? A grown-up does it.

</div>
<div markdown="1">

![](illustrations/try-14.svg)

**14.** Spout above or below the top of flag H? Say it or write it.

</div>
<div markdown="1">

![](illustrations/try-15.svg)

**15.** Turn the crank, counting aloud, until water runs over the cup's rim.

</div>
<div markdown="1">

![](illustrations/try-16.svg)

**16.** Let go. Say your number or write it on the card.

</div>
</div>

**Do it again:** let go, and wait until the screw stops before you touch the cup. Empty the cup into the sink or bowl. Do steps 13, 15 and 16 again. (6–8: two tries.) (9–12: three.)


**Fair test:** use the same cup and the same speed, with water at the fill line each time.

<div class="nine-twelve" markdown="1">

**9–12: the middle value.** Put your three counts in order. The one in the middle is the middle value. Example (not from this screw): 31, 38, 33 → 31, **33**, 38.

</div>

**My results card** (turns)

<div style="display:grid;grid-template-columns:auto 1fr;gap:0 5mm;align-items:start" markdown="1">
<div markdown="1">

| tilt | 1 | 2 | 3* | result** | spout |
|---|---|---|---|---|---|
| **25** |  |  |  |  |  |
| **45** |  |  |  |  |  |

</div>
<div markdown="1">

\* 9–12 only. \*\* (6–8: add tries 1 and 2; a grown-up can help.) (9–12: the middle value.) A 100+ try: the result is 100+. Spout: above or below flag H.

</div>
</div>

**Past minute 27 (6–8) or 30 (9–12)? Stop here today.** A grown-up lifts the screw out and empties the jug, the cup, the screw and the sink or bowl. Another day: set up, do steps 1–8, then start at step 17.


+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Change the tilt to 45 (a grown-up does this)

<span class="reader">grown-up reads</span> **Everyone lets go of the crank and keeps their hands away until the grown-up says the screw is in place.** Grown-up: take the cup out and empty it into the sink or bowl.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-17.svg)

**17.** Grown-up: with both hands, slide the screw out along its length.

</div>
<div markdown="1">

![](illustrations/try-18.svg)

**18.** Grown-up: rest the screw's mouth against the two pins for 45.

</div>
<div markdown="1">

![](illustrations/try-19.svg)

**19.** Grown-up: press the screw into the top seat until it clicks.

</div>
<div markdown="1">

![](illustrations/try-20.svg)

**20.** Grown-up: bring the water to the fill line: top up, or scoop some out.

</div>
</div>

**Won't click into the top seat?** Hands away until the screw is back. A grown-up lifts it out, wipes both seats and tries again. Still wrong? Stop; never force it.

## Try it 3: the screw at 45

**The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

**Count the same way:** arrow 2, one turn a second; the turn that brings the first water is turn 1; stop at 100 and write 100+. **Lost count, or stopped half-way?** Let go, empty the cup, and do that try again. **Tired, or hard to turn?** A grown-up turns slowly and the child counts, or the child turns and a grown-up counts along. Either hand can turn. **The stand moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks the full jug is on both rails.

**To look at flag H (step 22):** let go of the crank first. Look from straight in front, never over the screw. On a step? Step down before you crouch.

<div class="g4" markdown="1">
<div markdown="1">

![](illustrations/try-21.svg)

**21.** Slide the empty cup in until it stops. Stiff? A grown-up does it.

</div>
<div markdown="1">

![](illustrations/try-22.svg)

**22.** Spout above or below the top of flag H? Say it or write it.

</div>
<div markdown="1">

![](illustrations/try-23.svg)

**23.** Turn the crank, counting aloud, until water runs over the cup's rim.

</div>
<div markdown="1">

![](illustrations/try-24.svg)

**24.** Let go. Say your number or write it on the card.

</div>
</div>

**Do it again:** let go, and wait until the screw stops before you touch the cup. Empty it into the sink or bowl. Do steps 21, 23 and 24 again. (6–8: two tries.) (9–12: three.) No new try after minute 30 (6–8) or 38 (9–12).


+++ page build

<style>.page.build h2{margin:0 0 1.2mm}.page.build h3{margin:1.2mm 0 .8mm}.page.build p{margin:0 0 1mm;line-height:1.35}.g4{display:grid;grid-template-columns:repeat(4,42mm);gap:1.5mm 4.6mm}.g3{display:grid;grid-template-columns:repeat(3,56mm);gap:1.5mm 7mm}.box.fix li{line-height:1.35}.box.fix ul{column-count:2;column-gap:5mm}</style>

## Try it: what did you find?

**Your guess:** A, B or C? Tick it again. What happened?

<div class="choice-grid tickrow" markdown="1">
<div markdown="1">![](illustrations/guess-a.svg)
☐ **A** 25° for both</div>
<div markdown="1">![](illustrations/guess-b.svg)
☐ **B** 45° for both</div>
<div markdown="1">![](illustrations/guess-c.svg)
☐ **C** one tilt for each tray</div>
</div>

**My results:** 25 = ___ turns, spout ___ flag H. 45 = ___ turns, spout ___ flag H.

Fewer turns to fill the cup means **more water in each turn**. Which tilt needed fewer turns: 25, 45 or "Not sure yet"?

If any try at 25 took as many turns as a try at 45, or more, say "Not sure yet". Not sure is a real answer: try both tilts again another day.

**My choice.** Is the spout above flag H? If not, that tilt can't reach the high tray. Low tray, as high as the cup's rim: I choose ___. High tray, as high as flag H: I choose ___. <span class="reader">grown-up</span> Ask: "Which number made you think again?"


<div class="nine-twelve" markdown="1">

**9–12 Logbook** (write or say it; fill it in now, straight after the tries)

**What did you see?** ______________________________

**Claim:** For the low tray I choose ___. For the high tray I choose ___.

**Evidence:** At 25°: ___ turns, spout ___ flag H. At 45°: ___ turns, spout ___ flag H.

**Reasoning:** Why did your counts and flag H lead to your choice? Use your numbers. ______________________________

</div>

+++ page comic

![](illustrations/comic-4.svg){.comic}

+++ page comic

![](illustrations/comic-5.svg){.comic}

+++ page finish

<style>.page.finish .half-title{margin-top:1mm}.mm2{display:grid;grid-template-columns:96mm 1fr;gap:4mm;align-items:center}.mm2 figure.fig{margin:0}.mm2 p{margin:0 0 1.2mm}.page.finish .box{margin:1.5mm 0}.page.finish .box p{margin:0 0 1mm}.page.finish p{margin:0 0 1.2mm}.page.finish .bubbles{margin-top:1mm;grid-template-columns:0.8fr 1.2fr}.page.finish .tbubble p{margin:0}</style>

::: stamp Well done!
<div class="mm2" markdown="1">
<div markdown="1">

![](illustrations/mapmark.svg){.comic}

</div>
<div markdown="1">

<span class="reader">grown-up reads</span> Well done! Draw your mark in circle 11 on the map. Colour the trail to circle 12. Tell a grown-up what you found.

**9–12:** add three words, such as "pockets climb".

</div>
</div>
:::

::: grown-up
Grown-up: let the child explain first, then read.
:::

<div class="half-title">The science of the screw</div>

::: why
<div class="mm2" markdown="1">
<div markdown="1">

![](illustrations/why.svg)

</div>
<div markdown="1">

Water sits in little **pockets**. Turn the screw the way arrow 2 points. It moves the pockets **up**. Follow one pocket as the screw turns: it climbs.

**9–12:** The two tilts are 25° and 45° (degrees). In this screw, each pocket holds less water at 45° than at 25°. Water in a pocket lies flat. In a steeper tube, more of it spills back to the pocket below. At 25, each turn lifts more water. At 45, the water goes higher. The best tilt depends on how high the water must go.

</div>
</div>
:::

<span class="reader">grown-up reads</span> **Show someone.** Show someone your screw. Keep it dry, or have a grown-up beside the water. Ask them to guess the tilt for the high tray first. **9–12:** explain to them why there are two answers.

::: grown-up
**Clean-up (5 min), now:** lift the screw out; empty the jug, the cup and the screw into the sink; take out the stand; let the water out; dry the parts and the floor.
:::

+++ page life

<style>.page.life .tiles{grid-template-columns:repeat(4,1fr);gap:2mm}.page.life .tile{padding:1.5mm 2mm}.page.life .tile p{line-height:1.35}.page.life .bubbles{margin-top:1mm;grid-template-columns:0.8fr 1.2fr}.page.life .tbubble p{margin:0}.page.life .box{margin:1.5mm 0}.page.life .box p{margin:0 0 1mm}.page.life .box.grown-up{column-count:1;margin:1mm 0}.page.life p{margin:0 0 1.2mm}.page.life figure.comic svg{max-height:58mm}</style>

<div class="half-title">Screws that lift, in everyday life</div>

<div class="tiles" markdown="1">
<div class="tile" markdown="1">
![](illustrations/life-farm.svg)

Long ago, farmers turned big screws to lift river water to fields.
</div>
<div class="tile" markdown="1">
![](illustrations/life-works.svg)

Some water works use giant screws to lift dirty water. A motor turns them.
</div>
<div class="tile" markdown="1">
![](illustrations/life-grain.svg)

On farms, a screw in a tube lifts grain into bins.
</div>
<div class="tile" markdown="1">
![](illustrations/life-choc.svg)

A party fountain has a screw. It lifts the chocolate up.
</div>

</div>

::: grown-up
**Try this too, another day (never after Try it 3): first do the set-up and Build it steps 1–8, with the full jug on the rails and the water at the fill line.** A grown-up stays beside the water the whole time. Never leave a child alone with the water. Only the grown-up changes the tilt, with everyone's hands away. **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out. **Then clean up:** lift the screw out; empty the jug, the cup and the screw into the sink; let the water out; dry the parts and the floor.
:::

<div class="bubbles" markdown="1">
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **Pia:** Your choice: 25 or 45. Turn slowly: one turn every two seconds. Guess first: more turns, fewer, or the same as on your card? Count as before and compare.

</div>
<div class="tbubble" markdown="1">

<span class="reader">grown-up reads</span> **9–12:** **Mira:** Choose one thing to change, such as how fast you turn, and name it. Keep everything else the same. The water stays at the fill line; only a grown-up moves the screw. Guess first. Count as before.

</div>
</div>

<div class="half-title">Finish the screw!</div>

![](illustrations/activity.svg){.comic}

Draw the missing turns of the spiral. Draw drops at the top. **9–12:** write the tilt you drew next to the tube, 25 or 45.

