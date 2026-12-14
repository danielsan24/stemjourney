---
exp_id: FL-1
title: "A Tornado in a Bottle"
stage: 2B story script (experiments/STAGE2B_STORY_BRIEF.md)
worker: s2b-FL-1
reading_scope: all-read-aloud
panels: 20   # 12 before the instructions (p3-p5), 8 after (p9-p10)
sources: [experiments/FL-1/spec.md, content/FL-1/premise.md, experiments/FL-1/contract.json, experiments/FL-1/expected.md]
placeholders:
  - "all filled by s3-FL-1 (2026-11-27): oracle from cad/oracle.json (13.7 / 25.3 / 34.5 s -> 14 / 25 / 35), mesh from cad/check_mesh.json (12.7 g, 0.51 h, model estimate), print plates from dist/print/FL-1/HOW_TO_PRINT.md (bed_220mm/ 1 plate)"
notes:
  - "fx-FL-1-1 (2026-11-27, judge round 1): the booklet words were fixed in story.md (the rendered source); this script keeps the stage-2B wording and is not the source of truth for pages 2, 6, 7, 8, 10, 11 and 12 any more. See judges/logs/FL-1/judge_log.md, section fx-FL-1-1."
  - "Line tags: [6-8] = the 6-8 child hears it (read aloud) or reads it; [9-12] = the 9-12 child reads alone; [adult] = the grown-up reads it for themselves, or reads an instruction aloud (block heading says so)."
  - "'whirl' is a banned glossary synonym: the page-12 rotation wording 'plughole whirl' is written 'the tornado at the plughole'."
  - "Never 'turn upside down' or 'invert' (glossary): the word is 'flip'. Never 'opening' or 'gap': the word is 'hole'."
---

# FL-1 — A Tornado in a Bottle · story script

## Page 1 — cover

**Blocks**
- adventure line (adult, small): `[adult]` line below.
- title (child 6–8 read-aloud).
- cover picture (no text).
- Explorer's Question (child 6–8 read-aloud; 9–12 alone).
- facts strip (adult; from check_mesh.json and the spec).

[adult] Adventure 7 · Water Upstairs · FL-1 Water and fluids
[6-8] A Tornado in a Bottle
[6-8] Explorer's Question: Does a swirl change how fast a bottle empties?
[adult] Ages 6–8 and 9–12 · difficulty 1 · 30 min (6–8) / 42 min (9–12) · print about 0.51 h, 12.7 g · builds on: the balance (a fair start) · Grown-up: page 2 first.

scene: The Hum Room sink, the printer humming behind. In the sink stand two clear plastic bottles joined neck to neck by the printed connector; the top bottle is full of water (calm, flat surface, no spin), the bottom one empty. A big "?" sits on the top bottle. Teo (Looker raised), Pia and Mira lean in; Coil on the edge of the sink. Hidden: no tornado, no clear core in the water, no spiral on the water, no half-empty bottle.

words: 6–8 = 16 (title and question); adult = 41 (adventure line, facts).
budget: required: title, adventure line, cover picture, Explorer's Question, facts strip, POE icons (icons, no words). Optional: none. Fullness about 70 %.

## Page 2 — What you need + Grown-up check

**Blocks**
1. Who's who strip (child 6–8 read-aloud; names under faces) — required `whoswho`.
2. Printed parts tile (child 6–8 read-aloud; grown-up reads the note) — required `bom`.
3. From home: Needed row, Nice to have row (child 6–8 read-aloud) — required `needed_row`, `nice_row`.
4. Grown-up check (grown-up reads it, adult helper) — every line below is required unless marked optional.

[6-8] Who's who: Mira, measures. Teo, notices. Pia, builds. Signora Ines, runs the Hum Room. Signora Rosa, a neighbour. Coil, a snail.
[6-8] Printed: connector ×1 (size M), about 12.7 g, about 0.51 h. It fits the common 28 mm fizzy-drink neck. Sizes S and L only if the test fit asks.
[6-8] Needed: 2 clear plastic fizzy-drink bottles, 1.5 to 2 L, the same 28 mm neck | about 1 litre of tap water | tape, about 30 cm | ages 9–12: a timer (a clock or a phone)
[6-8] Nice to have: measuring jug (exactly 1 litre) | food colouring (see it better) | pencil (write the times, or say them) | journey map, A3 or 2 × A4 (mark circle 7) | coloured pencils or markers (map and page 12) | yoghurt pot or bag (keep the connector)

Grown-up check (adult helper):
[adult] Stay for the whole session: 30 min (6–8), 42 min (9–12); prep 8 min, clean-up 5 min. Essential: pages 3–11. Optional, another day: Try this too (page 11) and page 12. Need a pause? After Build it.
[adult] Printing is a grown-up job: in a ventilated room, children away. Print files: `dist/print/FL-1/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`. Clear the prints: pull off strings by hand.
[adult] Test fit (2 min, right after printing, so a reprint is ready in time): screw connector M onto a bottle; won't go on: print connector L. Join both bottles with a little water; flip once over the sink. Drips despite more tape: print connector S (`fit_variants.3mf`).
[adult] Any day before (5 min): Rinse two plastic bottles; peel the labels; caps away. Plastic, never glass.
[adult] Hazards: no flame, heat, mains, magnets, batteries or chemicals. Nothing is pumped, squeezed or heated: sealed, not pressurised. Over the sink, always (clear it, 1 min); wipe spills at once. Hold the joined necks.
[adult] Every part is bigger than 30 mm. Each session: check the connector threads and the bottles for cracks. Bin a cracked connector at once; reprint. Under-3s in the house: connector in a bag, out of reach.
[adult] You do: print, test fit, tear tape, stay, wipe spills. The child does: pours, wraps, screws, flips, swirls, counts or times.
[adult] What to expect: with a swirl, about 14 to 25 s; without a swirl, about 35 s to 2 minutes, or it stops (model estimate; your bottles may differ). Try this too, 9–12: either way round, a swirl makes a tornado; the way round does not change the time here.
[adult] Clean-up and keep: empty, unscrew, rinse, dry; keep the connector with the bottles.
[adult] Ask, don't tell. Helper prompts: let the child do it. At the guess: "Why do you think so?" It stops? Ask: "What do you see at the hole?" Hint: "Look at the bubbles." The child explains first. Link back: "When was the balance fair?" Next week: "What did the swirl do?"

optional (priority 2, add only if the render leaves room, not counted above): "2 drops of food colouring make it easier to see." (pr-FL-1: cut to make room for the expect line, moved here from page 8; food colouring stays in Nice to have)
optional (priority 1, cut first, not counted above): "Fizzy-drink bottles are stiffer."

words: 6–8 = see table; adult = see table (tool cap 300).
budget: required: whoswho, bom tile, needed_row, nice_row, print_pack, printer_adult, clear_prints, test_fit, rinse_bottles, plastic_not_glass, hazards, not_pressurised, water_sink, supervision, small_parts, inspect, bin_broken, under3, roles, essential_optional, pause_point, cleanup_keep, ask_dont_tell, helper_prompts (the expect numbers are on p8 in the Grown-up line; p2 points to it, to keep the Grown-up check at ≤ 300 words). Optional (priority 1, cut first): "fizzy-drink bottles are stiffer"; (priority 2): food-colouring tip. Fullness estimate: who's who strip 23 mm + parts tile 30 mm + kit strip 28 mm + Grown-up check two columns at 11 pt, line height 1.35 (about 290 words ≈ 46 lines of 6–7 words per half column → about 23 lines a column ≈ 95 mm) ≈ 85 % of the 277 mm text height with both optional lines in, about 82 % with them cut. At the limit: decided by the stage-3 skeleton render.

## Page 3 — comic (panels 1–4)

**Blocks:** comic bubbles, captions and sound words (child 6–8 read-aloud; 9–12 alone).

### Panel 1
scene: Spindle Street, the fourth-floor balcony of Signora Rosa's flat. Rosa (silver curls, plum cardigan) stands by a long plant box of tomato plants, holding a big clear plastic bottle full of water. Teo, Pia and Mira step out through the balcony door. Coil sits on the edge of the plant box. One action: Rosa waves the children over.
caption: "Water Upstairs. On the fourth floor, Signora Rosa waters her tomatoes."
bubbles:
- Rosa: "Teo, Pia, Mira! Come and see."

### Panel 2
scene: Rosa tips the big plastic bottle, neck down, into the plant box. Water comes out in short splashes; one bubble shows inside the bottle near the neck (no swirl, no spiral). The children watch.
fx: "Glug … glug … glug."
bubbles:
- Rosa: "This big plastic bottle is so slow!"

### Panel 3
scene: The same pose a little later: Rosa still holds the bottle neck down, her arms trembling (small motion lines), the water level only a little lower. Mira opens her yellow Logbook.
bubbles:
- Rosa: "My arms get tired before it is empty."
- Mira: "How long does it take?"

### Panel 4
scene: Teo reaches for the bottle with both hands, ready to swirl it; Rosa lifts it away from him, laughing. Pia points at the door (to the stairs down). One action: Rosa holds the bottle out of Teo's reach. Hidden: nobody swirls the bottle.
bubbles:
- Teo: "Give it a swirl! Right now!"
- Rosa: "Not over my tomatoes!"
caption: "Would a swirl help? Nobody knows yet."

words: 6–8 = see table (≤ 60).
budget: required: 4 panels; Glug, plastic bottle, my arms get tired (setups); names spoken (Rosa, Teo, Pia, Mira). Fullness about 75 % (MC-1 p3 density).

## Page 4 — comic (panels 5–8)

**Blocks:** comic bubbles and captions (child 6–8 read-aloud; 9–12 alone).

### Panel 5
scene: The Hum Room in the basement: the shared printer on the bench, the big map on the wall, a plant pot by the window with Coil on its rim. Signora Ines (grey bun with a pencil, sky-blue coverall) turns from the printer. Teo runs in first in his coral boots, making a circling motion with both hands.
caption: "Down in the Hum Room: Signora Ines and Coil the snail."
bubbles:
- Teo: "Ines! Can we swirl a bottle now?"
- Ines: "What do you think a swirl would do?"

### Panel 6
scene: Teo, Pia and Mira look at each other; Teo shrugs with both hands up. Coil's antennae bend into "?". One action: the three think.
bubbles:
- Teo: "Faster? Slower? I don't know!"

### Panel 7
scene: Mira holds up her open Logbook and counts three fingers on her other hand. Behind her on a shelf stands the balance from the first station (two pans level).
bubbles:
- Mira: "A fair test tries each way three times."
- Mira: "The balance only worked from a level start."

### Panel 8
scene: Pia holds up the printed connector (a short ribbed tube with an "M" on it, a wall with one round hole in the middle) next to two empty clear plastic bottles on the bench; a small dotted arrow on her sketch shows water going from one bottle, through the connector, into the other. One action: Pia shows the connector. Hidden: no water yet.
bubbles:
- Pia: "I printed a connector for two bottles."

words: 6–8 = see table (≤ 60).
budget: required: 4 panels; Teo wants to swirl now, Ines asks back; three_tries; recall; Pia's connector; Ines and Coil named (caption). Fullness about 75 %.

## Page 5 — comic (panels 9–12) + Guess first!

**Blocks:** comic bubbles and captions (child 6–8 read-aloud; 9–12 alone); Guess first! box (grown-up reads aloud the 6–8 lines; the child points; 9–12 alone).

### Panel 9
scene: At the workshop sink. Pia holds the two bottles joined by the connector, the full one at the bottom, ready to flip. Teo puts his hand up flat in front of her: stop. One action: Teo stops the flip.
bubbles:
- Teo: "Wait! Guess first, then go!"
- Teo: "Guess-then-Go: say a guess, tap fists!"

### Panel 10
scene: Ines, arms folded, smiling, asks. Teo holds up his drawing: one long spiral line from the top of a bottle to the bottom. Hidden: the drawing is a path only, not a tornado shape and no clear core.
bubbles:
- Ines: "Your guesses?"
- Teo: "My guess: swirl is slower."
- Teo: "It goes the long way round."

### Panel 11
scene: Pia with a thought cloud showing picture C (two identical clocks with an "=" between them). Mira writes in her Logbook; the page is shown close up with her guess written on it.
bubbles:
- Pia: "My guess: the same. Same water, same hole."
caption: "Mira writes: My guess: no swirl 20 s, swirl 15 s."

### Panel 12
scene: Three fists tap together over the sink, the joined bottles still unflipped on the draining board; Pia looks out of the panel at the reader and points down at the Guess first! box. Coil's antennae make "…". Hidden: no flip yet, no water moving.
fx: "Tap!"
bubbles:
- Pia: "Your turn! Guess first."

### Guess first! (grown-up reads aloud; the 6–8 child points)
[adult] Guess first! Does a swirl change how fast the top bottle empties? Point to A, B or C. Say it, or circle it.
[6-8] A: swirl, quicker. B: swirl, slower. C: the same.
[9-12] Ages 9–12: write your guess on page 8, or say it. "My guess: no swirl __ s, swirl __ s, because …"
scene (choice pictures, choice_set_rule): A, B and C are the same joined bottles drawn alike (same size, same water level, a clock face with no hands). They differ by an icon of a different shape: A a hare (quick), B a snail (slow), C an "=" sign; plus the label. None shows a tornado, a clear core or a lower water level.

words: 6–8 = see table (≤ 60; the adult-read instruction lines are tagged [adult]).
budget: required: 4 panels; guess_then_go; the three guesses with their regex wording; Guess first! box with A/B/C pictures; 9–12 sentence line; hand-off. Fullness about 82 % (box under the 2×2 grid at reduced panel height, as MC-1 p5).

## Page 6 — Build it

**Blocks:** parts strip (child 6–8 read-aloud); steps 1–5 in a 2×3 grid (grown-up reads aloud to 6–8; 9–12 alone); each step has a picture and a grown-up alternative; the sixth cell is "Ready!".

[6-8] Parts: connector ×1 · plastic bottle ×2 · water, about 1 litre · tape.
[6-8] 1. Pour about 1 litre of water into one plastic bottle.
[6-8] Heavy jug? A grown-up holds it with you.
[6-8] 2. Wrap tape two times round the full bottle's thread, clockwise.
[6-8] A grown-up tears the tape.
[6-8] 3. Screw the connector onto the full bottle, firmly by hand.
[6-8] Stiff? Ask a grown-up to help.
[6-8] 4. Wrap tape two times round the empty bottle's thread, clockwise.
[6-8] A grown-up tears the tape.
[6-8] 5. Screw the empty bottle, neck down, into the connector.
[6-8] Stiff? A grown-up screws while you hold the bottom bottle.
[6-8] Ready! The full bottle is at the bottom. Keep it in the sink.
scene (step figures, no characters; hands cut at the wrist only): 1 jug pouring into a bottle standing in the sink, the bottle about two-thirds full; 2 tape wrapping round the neck thread with a clockwise arrow, ×2 turns marked; 3 connector above the full bottle's neck, a turning arrow; 4 tape round the empty bottle's thread; 5 empty bottle neck down above the connector, a turning arrow; Ready: the joined pair standing upright in the sink, full bottle at the bottom.

words: 6–8 = see table (no page cap on instruction pages; sentence cap 12).
budget: required: steps 1–5, one action each, ≤ 14 words, parts strip ×N, grown-up alternative per step. Fullness about 75 %.

## Page 7 — Try it

**Blocks:** Try it steps (grown-up reads aloud to 6–8; 9–12 alone), each with a picture; count boxes (6–8); stop rule (9–12).

[6-8] Watch the hole each time.
[6-8] 1. Try it: no swirl. Flip the bottles over the sink.
[6-8] 2. Hold the joined necks still and upright.
[6-8] 3. Count out loud, slowly, until the top bottle is empty.
[6-8] 4. Do steps 1 to 3 again for try 2 and try 3.
[6-8] Now with a swirl.
[6-8] 5. Flip the bottles over the sink.
[6-8] 6. Swirl the bottles round in 5 smooth circles.
[6-8] 7. Hold them still and upright. Start counting now.
[6-8] 8. Count out loud until the top bottle is empty.
[6-8] 9. Do steps 5 to 8 again for try 2 and try 3.
[6-8] My counts. No swirl: try 1, try 2, try 3. Swirl: try 1, try 2, try 3. Say it or write it.
[9-12] Ages 9–12: time each try with a phone instead of counting. Start when the bottles are upright and still. Stop when no water is left above the connector. Write it in your table on page 8.
[9-12] Not empty after 2 minutes? Stop the clock, write 120+, flip back and go on.
scene (Try-it figures, no characters): 1 the joined bottles with a curved flip arrow over the sink; 2 two hands cut at the wrist holding the joined necks, bottles upright, the top bottle full, a few big bubbles at the hole (allowed by instruction_pages_may_show); 5 the flip arrow again; 6 a circular arrow round the top bottle with "5" in a Sun circle; 7 hands holding still, the top bottle covered by a "?" cloud; 8 the top bottle under the "?" cloud. Hidden: the top bottle's contents during and after the swirl try (the "?" cloud), no tornado, no clear core, no emptied bottle.

words: 6–8 = see table; 9–12 = see table.
budget: required: try_first, try steps with pictures (result hidden), 6–8 count boxes, stop_rule. Fullness about 80 %.

## Page 8 — If it doesn't work + Logbook

**Blocks:** If it doesn't work box (grown-up reads it with the child); Logbook (child 9–12 alone); Expect (grown-up, ▲ box); clean-up (grown-up).

If it doesn't work (≤ 90 words):
[6-8] It stopped? That counts. Write "stopped" (or 120+), flip back and go on.
[6-8] No tornado? Swirl 5 smooth circles, then hold still and upright.
[6-8] Drips? Add one more turn of tape. Still drips? A grown-up prints connector S.
[6-8] Won't screw on? Check both necks match. Still stuck? A grown-up prints connector L.
[6-8] Times very different? (9–12) The same 5 circles each time. The middle value skips one odd try.
[6-8] Bottle squashes? Hold the joined necks, never squeeze.
[6-8] Spills? Flip over the sink. A grown-up wipes up at once.

Logbook, ages 9–12 (≤ 150 words):
[6-8] Ages 6–8: your counts are on page 7. Go on to page 9.
[9-12] My guess: no swirl __ s, swirl __ s, because ______.
[9-12] A fair test changes only one thing: the swirl. Same bottles, same water, same start.
[9-12] Mira shows how. Her no-swirl tries: 41 s, 38 s, 44 s. In order: 38, 41, 44. The middle value is 41 s.
[9-12] Her note: "The middle of three skips one odd try."
[9-12] Her swirl row is under her hand: you test it first.
[9-12] Table: try | no swirl or swirl | time (s) | then put each three in order and circle the middle value.
[9-12] Rows: no swirl 1, 2, 3; swirl 1, 2, 3. Not empty after 2 minutes? Write 120+.
[9-12] After page 10: Claim, Evidence (your two middle values), Reasoning.
(pr-FL-1: the expect line and the Try-this-too line moved to the page-2 Grown-up check: the 9-12 child writes the guess on this page before the test.)
[adult] Clean-up (5 min): empty into the sink, unscrew, rinse, leave to dry.
scene (Mira's worked example): a small drawing of Mira's Logbook page: the no-swirl row filled (41 s, 38 s, 44 s; in order 38, 41, 44; 41 circled); the swirl row covered by Mira's hand (a drawn character's hand, with her striped sleeve), a "next!" label on her hand. Hidden: every swirl number.

words: 6–8 = see table; 9–12 = see table (≤ 160).
budget: required: if_it_doesnt_work (all 7 failure rows), Logbook with worked_example (no-swirl row only) and the child's 6-row table, expect (Grown-up), clean-up. Optional: none. Fix box about 75 words, Logbook about 120 words. Fullness about 82 % (the 6-row table with 4 columns at 9 mm rows ≈ 70 mm; CER frame 3 ruled lines).

## Page 9 — comic (panels 13–16), the reveal

**Blocks:** comic bubbles, captions and sound words (child 6–8 read-aloud; 9–12 alone).

### Panel 13
scene: The workshop sink. Pia has just flipped the joined bottles and holds the necks still. The top bottle is still almost full; a few big bubbles have come up; the water has stopped. Teo, beside her, throws up his hands.
fx: "Glug … glug …"
bubbles:
- Pia: "It stopped!"
- Teo: "It's blocked!"

### Panel 14
scene: Pia looks closely at the connector from the side, finger pointing at the hole in its middle wall (drawn as a clear round hole, nothing in it). Mira holds the Logbook.
bubbles:
- Pia: "No. The hole is clear."

### Panel 15
scene: Close-up through Teo's Looker (a round magnified view): one fat air bubble pushing up through the hole into the top bottle, water held above it. Teo's eye big behind the lens.
bubbles:
- Teo: "Air is coming UP! The water waits."
caption: "Without a swirl, water and air take turns at the hole."

### Panel 16
scene: Pia swirls the joined bottles in circles, then holds them still. In the top bottle a tornado has formed: water spinning down round the inside wall, a clear air tunnel down the middle through the hole; the water pours into the bottom bottle. Teo points at the air tunnel; Mira starts her phone timer.
fx: "Whoosh!"
bubbles:
- Teo: "A tornado, with an air tunnel!"
caption: "With a tornado, water goes down while air comes up the middle."

words: 6–8 = see table (≤ 60).
budget: required: 4 panels; Pia's stall, "It's blocked!"; the Looker and the bubble, "Air is coming UP!"; the swirl and the tornado (reveal). Fullness about 75 %.

## Page 10 — comic (panels 17–20)

**Blocks:** comic bubbles and captions (child 6–8 read-aloud; 9–12 alone).

### Panel 17
scene: Mira shows her Logbook table to the others: two rows of three times, each put in order, the middle one circled: no swirl 38, 41, 44 (41 circled); swirl 15, 17, 19 (17 circled). Teo and Pia lean in.
bubbles:
- Mira: "No swirl: 41 s. Swirl: 17 s."
- Teo: "Not slower!"
- Pia: "Not the same!"

### Panel 18
scene: Mira holds her rubber over her written guess ("no swirl 20 s, swirl 15 s"), about to rub it out. Ines, beside her, holds up one hand, gently. In the next beat of the same panel Mira's rubber is down and her guess and her result stand side by side on the page.
bubbles:
- Mira: "My 20 s was far too short."
- Ines: "What did it teach you?"
- Mira: "It kept stopping! I keep both."

### Panel 19 (Story Return)
scene: Rosa's balcony. Rosa swirls her big plastic bottle in circles, then tips it neck down over the plant box; a small tornado shows inside and the water pours in one smooth stream. Pia stands beside her with Mira's Logbook open; Teo and Mira watch.
bubbles:
- Pia: "Swirl it first, Signora Rosa!"
- Rosa: "Empty already! My arms are not tired."

### Panel 20 (Next Pull)
scene: The courtyard rain barrel. A cork floats on top, a stone lies at the bottom, and one of Teo's bath toys hangs halfway down, neither up nor down. Coil watches from the rim, antennae bent into "?"; Teo peers in over the edge, Signora Ines right beside him, within reach.
bubbles:
- Teo: "Up, down … or in the middle?"

words: 6–8 = see table (≤ 60).
budget: required: 4 panels; Mira's table 41 s / 17 s; rub-out beat, keeps both; Rosa "Swirl it first" … "Empty already"; next_pull. Panel 18 carries the rub-out beat in two moments (rubber up, rubber down) inside one panel. Fullness about 80 %.

## Page 11 — Well done + The science of a bottle tornado

**Blocks:** Well done + Mark your map (grown-up reads aloud; the 6–8 child draws); The science of a bottle tornado (child 6–8 read-aloud, two sentences; 9–12 CER alone); Try this too, two bubbles (grown-up reads to 6–8, who makes the choice; 9–12 alone); Show someone (child 6–8 read-aloud).

[6-8] Well done! Adventure 7 is complete.
[6-8] Mark your map: draw a tornado in a bottle in circle 7. Add an arrow up the middle. Ages 9–12: add "air up, water down" too. Then colour Coil's trail to circle 8. It is the first trail of Water Upstairs. No big map yet? See page 2.
scene (mapmark): Coil arrives last, slowly, at circle 7 on the map; Teo points at the circle; a worked example stamp is drawn beside it (a bottle with a twisting tornado and an arrow up the middle).
[6-8] The science of a bottle tornado
[6-8] **Without a swirl**, water and air **take turns** at the hole.
[6-8] **With a tornado**, water goes down while **air comes up the middle**.
scene (two diagrams side by side, from the CAD hole and a bottle outline): left, the glugging bottle: one big bubble at the hole, water waiting above it, a small "glug, glug" label; right, the tornado bottle: water arrows spiralling down round the inside wall, an "air tunnel" label on the clear core, an up arrow in the core.
[9-12] Claim, Evidence, Reasoning: your claim answers the Explorer's Question. Your evidence is the two middle values in the last column of your table. Compare them.
[9-12] Reasoning: use this. Water can only leave the top bottle as fast as air gets in. The tornado gives the air its own path, up the air tunnel.
[9-12] Water spins faster as it moves in towards the hole. A spinning skater pulling in their arms does the same.
[6-8] Try this too: pick 1, 3 or 5 circles. Will a tornado start? Guess, then try.
[9-12] Try this too, 9–12: swirl the other way round. Predict the middle value first. Then time three tries.
[6-8] Show someone you choose. They guess first. Then swirl!
[9-12] Ages 9–12: show them your table and explain why you use the middle of three.

words: 6–8 = see table; 9–12 = see table (≤ 160).
budget: required: mark_map (circle 7, worked example, trail to 8), science (two diagrams, two sentences, bold key words), Try this too (6–8 real choice; 9–12 swirl the other way, predict first), show_someone. Optional (priority 1, cut first): the skater sentence; (priority 2): the 9–12 CER prompt lines. Fullness about 82 %.

## Page 12 — Bottle tornadoes in everyday life + Colour the scene

**Blocks:** four everyday-life tiles (grown-up reads aloud to 6–8; 9–12 alone); activity K (child 6–8 read-aloud); credit (adult).

[6-8] The tornado at the plughole. Water leaving a sink can spin into a little tornado.
[6-8] A water can with an air hole. A big water can has a small air hole on top. Open it, and the can pours smoothly.
[6-8] A weather tornado. It is spinning air, not water. People watch real ones only from far away, on film.
[6-8] Emptying a big bottle. To empty a big plastic bottle of water, swirl it first. It pours in one smooth stream.
[6-8] Colour the kitchen scene. Find two tornadoes: in the bottle and at the plughole.
scene (tiles, line art): 1 a bathroom sink draining, a small spiral at the plughole (no claim about speed); 2 a plastic water can for camping with a small cap open on top, pouring into a watering can; 3 a weather tornado far away over fields, drawn small, with a house far from it; 4 hands swirling a plastic bottle over a sink.
scene (activity K, ColourPage line art; fx-FL-1-4, F r4 #1: kitchen sink, no bath): Signora Rosa's kitchen sink with two basins. Signora Rosa stands right beside Teo, within reach; Teo holds the joined bottles by the necks over the left basin, a tornado in the top one; Pia points at the right basin, where water spins at the plughole; Mira times it with the Logbook; Coil on the edge of the worktop. Wall tiles, a tea towel, the tap.
[adult] StemJourney · original work by The StemJourney contributors · Apache-2.0 · see NOTICE.md

words: 6–8 = see table.
budget: required: four tiles (no claim that a swirl drains a sink or bath faster), activity K (colour the kitchen scene), credit. Fullness about 80 %.

## Self-check

1. **Story need.** Page 10, panel 19: Pia, right after Mira's "No swirl: 41 s. Swirl: 17 s." (panel 17): "Swirl it first, Signora Rosa!" Rosa: "Empty already! My arms are not tired." It would not work with a different result: if the middle values were the same (Pia's guess) or the swirl were slower (Teo's guess), nobody could tell Rosa to swirl, and her arms-get-tired problem (p3) stays. Setups before the test: "Glug", "plastic bottle", "My arms get tired" (p3), "each way three times" (p4).
2. **Answer leak (pages 1–8).** Cover (p1): joined bottles, top full and calm, "?" on it, no tornado shape, no clear core. P3 panel 2: Rosa's bottle shows one bubble and splashes (the glug, not the cause); nobody swirls (panel 4, Rosa pulls the bottle away). P4 panel 8: connector with its hole, dry. P5 panel 10: Teo's drawing is a long spiral path, no tornado shape; panel 11: Pia's cloud is picture C (=); Mira's caption is a number guess (15 s, not a token); A/B/C pictures are identical bottles with a hare / snail / "=" icon. P6: build figures, full bottle at the bottom, no flow. P7: big bubbles at the hole in the no-swirl try (allowed: the reader meets the glug first); the swirl try is under a "?" cloud. P8: fix row "No tornado?" names the shape (the title does too; "tornado" is not a token); Mira's swirl row is under her hand; the expect numbers and the direction line are in the ▲ Grown-up lines (exempt). No `answer.tokens` or `mechanism_tokens` match outside the Grown-up lines (scratch/FL-1/leakcheck.py), no glossary-banned word outside p2.
3. **Guesses.** Teo, panel 10: "My guess: swirl is slower." (reason: "It goes the long way round."); compared on p10 panel 17: "Not slower!". Pia, panel 11: "My guess: the same. Same water, same hole."; compared on p10 panel 17: "Not the same!". Mira, panel 11 caption: "My guess: no swirl 20 s, swirl 15 s."; compared on p10 panels 17–18 ("My 20 s was far too short." … "It kept stopping! I keep both."). The mechanism is first said on p9 by Teo, who has just seen the bubble through the Looker ("Air is coming UP!").
4. **Words** (`tools/wordcount.py content/FL-1/script.md`, WORDCOUNT OK):

| page | 6–8 | 9–12 | adult | cap |
|---|---|---|---|---|
| 1 | 16 | 0 | 41 | – |
| 2 | 117 | 0 | 297 | adult ≤ 300 |
| 3 | 57 | 0 | 0 | 6–8 ≤ 60 |
| 4 | 54 | 0 | 0 | 6–8 ≤ 60 |
| 5 | 57 | 20 | 23 | 6–8 ≤ 60 |
| 6 | 111 | 0 | 0 | sentences ≤ 12 |
| 7 | 122 | 52 | 0 | sentences ≤ 12 / 18 |
| 8 | 103 (fix box 89) | 113 | 63 | fix ≤ 90, Logbook ≤ 150 |
| 9 | 48 | 0 | 0 | 6–8 ≤ 60 |
| 10 | 48 | 0 | 0 | 6–8 ≤ 60 |
| 11 | 118 | 108 | 0 | 9–12 ≤ 160 |
| 12 | 94 | 0 | 10 | – |

The p5 Guess first! instruction (read by the grown-up) is tagged [adult]; its sentences are ≤ 12 words.

5. **Budget (fullness estimate).** p1 70 %; p2 about 82 % (85 % with both optional lines; at the limit, the stage-3 skeleton render decides); p3 75 %; p4 75 %; p5 82 %; p6 75 %; p7 80 %; p8 82 %; p9 75 %; p10 80 %; p11 82 %; p12 80 %. Cut order: p2 "Fizzy-drink bottles are stiffer." (1), p2 food-colouring tip (2), p11 skater sentence (1), p11 9–12 CER prompt lines (2). No required line is cut.
6. **Judge tensions.** D vs E: before p9 the pictures show the device and the action (flip, hold, 5-circle arrow, bubbles at the hole) and hide the swirl result under a "?" cloud; the scene notes say what is hidden. H vs R: one recall sentence, Mira on p4, "The balance only worked from a level start." (no number, no title); the link-back prompt is in the p2 Grown-up check ("When was the balance fair?"). K vs N: the ranges are only in Grown-up lines (p8, pointed to from p2), filled at stage 3 from cad/oracle.json (13.7 / 25.3 / 34.5 s, rounded); the child text never gives a time before p9, and the fix box never says that a swirl rescues a stall.

**Open items for Stage 3 / the orchestrator.** Placeholders filled by s3-FL-1 (2026-11-27): print plates from dist/print/FL-1/HOW_TO_PRINT.md (bed_220mm/ 1 plate); mesh 12.7 g, 0.51 h from cad/check_mesh.json (model estimate); oracle 14 / 25 / 35 s from cad/oracle.json. Contract changed by s2b-FL-1: `science_statements.why_glug` and `why_swirl` shortened to ≤ 12 words (6–8 sentence cap), `direction_9_12` moved to the p8 Grown-up line.
