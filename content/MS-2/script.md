---
exp_id: MS-2
title: "The Dripping Clock"
stage: 2B story script (s2b-r5-MS-2, 2026-12-03); stage 2C fixes (s2cfix-r5-MS-2, 2026-12-03)
reading_scope: all-read-aloud
pages: 16   # tools/booklet_format.py MS-2 (page ladder: 16, 2 penalty points): cover 1, adult 2-3, comic 4-6, instructions 7-12, comic 13-14, map 15, last 16
panels: 20   # 12 before the instructions (p4-6), 8 after (p13-14)
source: experiments/MS-2/contract.json, spec.md, expected.md, content/MS-2/premise.md; stage-1 skeleton scratch/MS-2/s1r5-MS-2/skel.md; measured copy scratch/MS-2/s2b-r5-MS-2/skel.md
placeholders: "{{oracle:...}} from cad/oracle.json: printed_h_estimate, printed_g_estimate (stage 2A: 2.52 h, 84.8 g); the What to expect ranges h1_T_low, h1_T_high, h1_L_low, h1_L_high, h2_T_low, h2_T_high, h2_L_low, h2_L_high (contract.measurements; planned 9, 14, 12, 20, 4, 5, 5, 7 s). {{plates_220}} from dist/print/MS-2/HOW_TO_PRINT.md (planned 1). Stage 3 fills every one."
---

# MS-2 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `words:` and notes are not counted. Instruction text that the grown-up reads aloud to 6–8 (and 9–12 read alone) is tagged `[adult]`.

**One word per idea** (contract `glossary`): tank, foot, ribs (the big bottle lies along them, in their dip), notches (in the rim, for the scale's feet), rim, scale, the scale's slot, float, the float's slot, pointer (its top shows the level), stopper (pushed in, pulled out by its tab), hole 1 (1 dot) and hole 2 (2 dots), the Fill line, stretch T (150 to 130) and stretch L (80 to 60), drop (the 20 mm the level falls in a stretch), turn (a player's go in the tower game; one turn is timed by one stretch), run (one filling, timed at T and at L), middle time, seconds saved, the big bottle, the pouring bottle, the timer, the sink. Never: pocket, twist in, orifice, nozzle, outlet, spout, zone, section, median, average, mean, flag, needle, stick, weight (for the big bottle), ballast, jug, can, top line, full mark. "Tap" is only a finger tap on the timer; the water comes from "the tap water" only in the Needed row.

**Held on every panel:** wherever the clock or any water is in the picture, Signora Ines stands right beside the sink, within reach. The clock stands only in the Hum Room's low sink (its rim at the children's waist, so nobody needs a step), drain open; the big bottle is plastic, closed, round, lying along the two ribs in the dip between them (`cad/oracle.json` bottle_lies). No step, stool, ladder, bath, bucket, barrel, pond, heat or cutting tool is drawn anywhere. The printer runs only with the children away from it. **Before page 13 no picture shows** a time on a timer or in a table, a jet of a different length from another jet (every jet before page 13 is drawn the same length, or there is no jet), a filled grid, or plot lines. Jets leave the holes 6 mm above the sink floor and are short and low along the sink floor (about 4–6 cm), never long arcs. No words are drawn into the art except the marks printed on the parts (the Fill triangle, 150, 130, 80, 60, T, L, the dots) and the guess-card letters A, B, C.

## Page 1 — cover

Blocks:
- Title (big): **The Dripping Clock**
- Cover picture: scene: the Hum Room, the low workshop sink (its rim at the children's waist), drain open. On the sink floor stands the printed water clock: the round tank on its foot, the full plastic big bottle lying along the two ribs in the dip between them, the scale on the rim with its lines and the letters T and L, the pointer's top just above the scale's slot. The tank is empty: no water, no jet. Signora Ines stands right beside the sink, one hand on its edge. Teo, beside her, holds the Looker up to the scale. Mira holds her yellow Logbook, closed. Pia holds a wooden block from the tower game; the half-built block tower stands on the table behind them, and the stopped wall clock hangs above it. Coil on the sink's edge, antennae "?". hidden: any water, any jet, any time on the phone timer. Alt text: "Children and a grown-up stand by a sink with a printed water clock. A wall clock has stopped."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] Does the same drop always take the same time?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 2 · 44 min (6–8), 56 min (9–12) · Print about {{oracle:printed_h_estimate}} h, {{oracle:printed_g_estimate}} g (model estimate) · Builds on: a fair comparison; timed tries and the middle of three · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

words: 6–8: 9 (the Explorer's Question).

budget: required: title, cover without the answer (no water, no jet, no time), explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 70 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks, in the order the adult does things (text identical to the measured page in `scratch/MS-2/s2cfix-r5-MS-2/skel.md`):
- **Who's who** strip (labels, from `tools/whoswho.py`): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper.
- Part tiles (from `cad/parts.json`, drawn one by one with ×N and a one-word name): ×1 tank · ×1 scale · ×1 float · ×1 pointer · ×1 stopper.
- Kit strip, **Needed** row and **Nice to have** row (from `contract.home`):

[adult] **Needed:** **Plastic bottles:** 2, never glass, never cut. **The big bottle:** 1.5 L or 2 L, filled to the top, cap screwed on tight; round, about 80–110 mm wide. It lies on the foot and holds the clock steady. **The pouring bottle:** 1 L or more, any shape: the runs use about 0.85 L. **Water:** cool tap water, about 1 L for the runs, plus enough to fill the big bottle. **Kitchen paper:** for spills and drying. **A pencil:** a helper writes the times. **A timer:** a phone's stopwatch. **Where:** a kitchen sink with a flat floor, at least 350 × 220 mm.

[adult] **Nice to have:** journey map (circle 12), coloured pencils or markers, paper (a spare Logbook), yoghurt pots (to store the small parts).

### Grown-up check (starts here and runs on over page 3)

[adult] **Stay beside the sink for the whole session.** Essential: up to page 15. Try this too is optional, about 10 min, another day; page 16 too. Pause? After Try it 1: let the tank run empty, then lift off the big bottle. Pause only on the same day. **Times:** print about {{oracle:printed_h_estimate}} h, at least a day ahead; test fit 2 min and leak test 8 min; set out 3 min; session 36 min (6–8), 48 min (9–12); clean-up 5 min.

[adult] **Printing is a grown-up job.** Use a ventilated room; children stay away from the running printer. Print files: `dist/print/MS-2/`. Bed 220 mm or more: `bed_220mm/`, {{plates_220}} plate. A1 mini: `bed_180mm/`. Before slicing, set for the whole plate: wall loops 5, top and bottom shell layers 5, seam Back. The tank and the float must hold water.

[adult] **Clear the prints:** peel off any thin flat edge with your fingers and bin it. Look through both holes: they must be round and open. Strings inside? Rinse them out. Never push anything into a hole: it would change its size.

[adult] **Test fit (2 min),** right after printing, so a reprint is done before session day: push the stopper into each hole's socket, its tab away from the tank; push the scale's two feet into the notches in the tank's rim; stand the pointer in the float's slot. Put the float in the empty tank and the scale over it: the pointer must slide freely, and its top must show just above the scale's slot. Lay the big bottle in the dip between the foot's two ribs, along them, with its middle at the ribs' marks: it must not touch the tank. There are no S, M or L sizes: a part that fails is printed again.

[adult] **Leak test (8 min), the same day, in the empty sink.** Lay the full big bottle in the dip between the ribs first. Push the stopper into hole 2 and hold a fingertip over hole 1. Pour water into the tank until the pointer's top reaches the Fill line, and wait 1 minute. Let it run empty, then test again with the stopper in hole 1 and your fingertip on hole 2.

[adult] **After the leak test:** a few drops are fine. Water running from the stopper: print a new stopper.

words: 6–8: 0 (adult page). Adult: see the `wordcount.py` table.

budget: required (contract `page_plan["2"]`, every one present by its regex): whoswho, bom (part tiles), needed_row, big_bottle_needed, never_glass, nice_row, supervision, essential_optional, pause_point, printer_adult, printer_away, print_pack, print_settings (adult_prep, stage 2A), clear_prints, no_push_hole, test_fit, leak_test; the S/M/L line. Adult prep entries on this page: print, print_settings, clear_prints, test_fit, leak_test, must_do_extra, pause_point. Optional: the marker sentence (priority 1), cut in stage 2C to make room for the print settings. Fullness: see the stage 2C fix table (`judges/logs/MS-2/script_review_fixes.md`).

## Page 3 — Grown-up check, continued (adult helper)

Blocks (the Grown-up check runs on here without a break, in the order the adult does things):

[adult] Water coming through the wall or the floor: print a new tank. If water reaches the rim before the pointer reaches the Fill line, the float has let water in: print a new float. Don't use a part that failed until its new print is ready. **A new part is printed before the next session, never during it.** Let the tank run empty before you lift off the big bottle.

[adult] **Check before every session:** the tank, its foot, ribs and notches, the scale and its feet, the float, the pointer, the stopper and both bottles. Bin any part that is cracked or broken, and print a new one before the next session.

[adult] **On the day (3 min).** Dry the floor by the sink. Empty the sink and keep the drain open. Fill the pouring bottle with about 1 L of cool tap water. Put the phone on a dry spot beside the sink, never in it. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. The child's hands stay off the clock while you place a part, cover a hole or pour. While the water is timed, nobody touches the tank, its foot or the bottle.

[adult] **You do:** print and test the parts; lay the big bottle on and lift it off; put the stopper in and take it out; cover the hole, pour and count down; write the times; lift and empty the tank. **The child does:** guesses; puts the pointer, the float and the scale together; watches the pointer; works the timer with dry hands; finds the middle times; compares. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody leans on the sink, the tank or the bottle.

[adult] **Small parts:** every printed part is more than 30 mm long. The pouring bottle's cap is a small part: put it away. The big bottle's cap stays screwed on. **Younger children in the house (under 3): bin any broken bit (a snapped pointer tip, stopper tip, scale foot or rib, or a cracked piece of the tank), and keep all the parts and the bottle caps out of their reach.** Never leave water in the sink, the tank or the pouring bottle.

[adult] **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

[adult] **Water:** work only in the empty sink, with the drain open. Nobody drinks the water. The tank is never a cup. Wipe spills at once: a wet floor is slippery. If the tank tips, let it fall into the sink; don't catch it. **In the story,** Signora Ines stays beside the sink, and she prints the parts: at home, printing is your job, with children away from the running printer.

[adult] **What to expect (for you only; estimates, not measured):** hole 1: T about {{oracle:h1_T_low}}–{{oracle:h1_T_high}} s, L about {{oracle:h1_L_low}}–{{oracle:h1_L_high}} s. Hole 2: T about {{oracle:h2_T_low}}–{{oracle:h2_T_high}} s, L about {{oracle:h2_L_low}}–{{oracle:h2_L_high}} s. Hole 2 saves more seconds at L than at T.

[adult] **Clean-up (5 min):** let the tank run empty. Lift off the big bottle with both hands. Lift off the scale, and lift out the pointer. Pull out the stopper by its tab. Tip the tank over the sink, so the float and the last water slide out. Empty the pouring bottle. Dry the tank, both bottles, all the parts and the floor. Check that no water is left in the sink. Keep the clock parts together, out of reach of children under 3. Bin broken bits. Keep the big bottle closed for next time (its water is not for drinking), or empty and recycle it.

[adult] **Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" Let the times surprise you both. Ask "What changed?" Smallest hint first: "Watch the jet." Let the child explain first. Link back: "Why must the top of the tank stay open?" Next week, ask: "How could you make a fair turn with water?" Step in at once for safety.

words: 6–8: 0 (adult page). Adult: see the `wordcount.py` table.

budget: required (contract `page_plan["3"]`, every one present by its regex): reprint_before_next, failed_part, bottle_first, never_move, you_do, child_does, step, no_lean, small_parts, under3, inspect, bin_broken, stop_condition, water_rules, spill, dont_catch, story_hazards, expect, clean_up, keep_parts, ask_dont_tell (five prompts: don't take over; "Why do you think so?"; surprise, then "What changed?" and the smallest hint; explain first; link back and next-week recall), explain_first, link_back. Adult prep entries on this page: reprint, setup, clean_up, keep_parts. Optional: none. Fullness: see the stage 2C fix table.

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The Hum Room. On the wall, the old round clock; its hands have stopped (a small "…" above it). Teo, in his coral-red boots, points up at it. Behind him, Mira and Pia sit at the table beside a half-built tower of wooden blocks. Signora Ines works at the bench at the back; no water anywhere. hidden: no water clock yet.
caption: "The Hum Room clock has stopped."
- Teo: "Our tower game needs a clock!"

### Panel 2
scene: The table. Pia puts one more wooden block on the tower; it wobbles. Mira holds her Logbook; Teo watches, hands on the table. Ines at the bench at the back. hidden: as panel 1.
caption: "Mira, Teo and Pia play the tower game."
fx: "Wobble!"
- Pia: "Each turn must be the same time!"

### Panel 3
scene: The Hum Room's low sink, its rim at the children's waist, drain open. On the sink floor stands the printed water clock: the round tank on its foot, the full plastic big bottle lying along the two ribs in the dip between them, the scale on the rim with the Fill triangle, its lines 150, 130, 80, 60 and the letters T and L; the pointer's top just above the slot; the stopper in hole 2. The tank is empty. Signora Ines stands right beside the sink, one hand on its edge; the three children face her. hidden: no water, no jet, nothing on the timer.
caption: "Signora Ines printed a water clock."
- Ines: "One filling gives two turns: T and L."

### Panel 4
scene: Close on the scale. Mira points at two brackets of the same length drawn beside the scale: one from 150 to 130 marked T, one from 80 to 60 marked L. Teo looks up at Ines, who stands beside the sink at the edge of the frame. hidden: no water, no jet.
- Mira: "T and L: both drops are 20 millimetres."
- Teo: "Can one filling make two fair turns?"

words: 6–8: 59 by `wordcount.py` (cap 60).

budget: required: panels 1–4; set-ups two_turns, both_20, one_filling (contract `story_need.setups`, page 4); names: Mira, Teo, Pia and Signora Ines named in captions. Optional: fx "Wobble!" (priority 1). Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: At the sink. Pia bends to look at the bottom of the tank's front: two small open holes side by side, one with 1 dot, one with 2 dots; no stopper yet. Coil sits on the sink's edge, level with the L mark on the scale. Ines stands right beside the sink. hidden: no water, no jet.
caption: "Coil the snail sits by the L."
- Pia: "Look! The tank has two holes."

### Panel 6
scene: Ines, beside the sink, holds up the closed plastic pouring bottle. Teo spreads his arms wide. Mira and Pia listen. hidden: no water in the tank.
- Ines: "I can fill it again for each turn."
- Teo: "One filling is quicker!"

### Panel 7
scene: Teo's hand is half-way to the pouring bottle in Ines's hand; he stops, turns, and holds his fist out to the others for the Guess-then-Go tap. Ines stays beside the sink, the bottle closed. hidden: no water in the tank.
- Teo: "Wait! Guess-then-Go first!"
- Ines: "How could you find out?"

### Panel 8
scene: Pia looks down into the open top of the empty tank. A small thought picture beside her head: two bottles joined neck to neck, water going down and a bubble of air going up through the hole between them. Ines beside the sink. hidden: no water in the tank.
caption: "Pia remembers: air must get in, or water can't get out."
- Pia: "So this tank is open at the top."

words: 6–8: 56 by `wordcount.py` (cap 60).

budget: required: recall (panel 8, contract `recall.sentence`, Pia), set-ups two_holes and fill_again (page 5), every name spoken by panel 8 (Coil in a caption), the growth beat (panel 7: Teo stops himself and asks for Guess-then-Go, Arc 2). Optional: none. Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Around the sink. Ines stands beside it, hands behind her back. Mira, Teo and Pia each hold a card, face down. The clock is empty. hidden: no water, no jet, no times.
- Ines: "Will T and L take the same time?"

### Panel 10
scene: Mira holds up card A: the letters T and L, each with a time bar beside it; the two bars are the same length. Ines beside the sink. hidden: as panel 9.
- Mira: "My guess: the same."
- Mira: "Both drops are 20 millimetres."

### Panel 11
scene: Teo holds up card B: T's time bar is long, L's is short. Ines beside the sink. hidden: as panel 9.
- Teo: "My guess: T takes longer."
- Teo: "T goes first."

### Panel 12
scene: Pia holds up card C: L's time bar is long, T's is short; she points with her pencil at Coil, who sits by the L mark. Then the three children tap fists. Ines beside the sink. hidden: as panel 9.
- Pia: "My guess: L takes longer."
- Pia: "Coil is slow. Coil sits by L!"
fx: "Tap!"

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Will T and L take the same time?
[6-8] Point to A, B or C. Say it or write it.
- Picture choice (contract `choice_sets`: guess-a.svg, guess-b.svg, guess-c.svg), the same three cards the children hold: **A** two time bars of the same length; **B** T's bar long, L's short; **C** L's bar long, T's short. The options differ by the shape of the bars, not only by words. No card shows water, a jet or a number.
[9-12] 9–12: "My guess: ___, because ___." Say it or write it.
[adult] The steps start on the next page.

words: 6–8: 53 by `wordcount.py` (cap 60, the Guess first! lines included).

budget: required: guess_first, panels 9–12, the three guesses (contract regexes, each worded as a guess and held on the guesser's card). Optional: fx "Tap!" (priority 1). Fullness about 85 % (four panels and the box).

## Page 7 — Build your water clock (grown-up reads aloud; the child does the steps with the pictures; 9–12 alone)

Blocks (text identical to the measured page):
### Grown-up: before you start (`::: grown-up` box)
[adult] Stiff push or a fiddly fit? A grown-up holds the part steady, or does the step. Build in the empty sink, with the drain open. No water goes in yet. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it. While a grown-up stands the tank or lays on the bottle, the child's hands stay off the clock. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

- Seven step pictures in a 4 × 2 grid (42 × 23 mm each; steps 1–6 and Ready), one action each; no characters, hands cut at the wrist only; the new part of each step with ×1.

[adult] **1. Grown-up:** stand the tank on the flat sink floor, holes towards the drain. It must not rock.
scene: the tank (×1) on its foot on a flat sink floor; the two holes face the drain, hole 1 (1 dot) on the reader's side; arrow down onto the floor.

[adult] **2. Grown-up:** with both hands, lay the full big bottle along the ribs, in their dip. Its middle at the marks.
scene: two hands (cut at the wrist) lower a full, closed, round plastic bottle into the dip between the two ribs, its length running the same way as the ribs, its ends past the foot's sides; zoom circle on a rib's middle mark under the bottle's middle. (`cad/oracle.json` bottle_lies)

[adult] **3.** Stand the pointer in the float's slot, its foot down, right to the bottom.
scene: the pointer (×1) going down, foot first, into the float's (×1) slot; arrow down; zoom circle: the pointer's foot at the bottom of the slot.

[adult] **4.** Holding the float, pointer up, let it down onto the tank's three small steps.
scene: fingertips holding the float by its edge, pointer up, going down into the empty tank (tank cut away); the three small inside steps under it.

[adult] **5.** Lower the scale so the pointer comes up through its slot. The lines face you.
scene: the scale (×1) coming down over the pointer; the pointer's top through the slot; the lines (the Fill triangle, 150, 130, 80, 60, T, L) to the front.

[adult] **6.** Push the scale's two feet down into the rim's notches until they stop.
scene: zoom circle on one foot in its notch; two short arrows down.

[adult] **Ready?** The pointer stands straight, its top just above the scale's slot.
scene: the whole clock, small, from the front: tank, big bottle in the dip between the ribs, scale, the pointer's top just above the slot; no stopper yet; a tick. No water.

### If it doesn't fit (no water in the tank) (`::: fix` box)
[adult] **The tank or the bottle rocks?** A grown-up lifts off the big bottle with both hands, moves the empty tank to a flatter place and lays the bottle back in the dip. Still rocks? Don't use it.
[adult] **The pointer sticks or leans?** Lift off the scale. Dry the pointer and the scale's slot. Push the pointer right to the bottom of the float's slot. Still sticks? A grown-up prints a new pointer before the next session.
[adult] **The scale won't go down?** Dry the notches. Don't force it. A grown-up prints a new scale before the next session.

words: 6–8: 0 story words (instructions the grown-up reads aloud).

budget: required: bottle_7, stop_7, step_7, build steps 1–6 and Ready (step 7, the stopper, opens page 8), If it doesn't fit (3 rows: rocks, pointer_build, scale; the stopper row moved with step 7 to the fix box on page 9, which faces page 8), the stiff-push / fiddly-fit line (adult alternative), the hands-off line. Optional: none. Fullness: see the stage 2C fix table.

## Page 8 — Try it 1: two turns from one filling (grown-up reads aloud; the child does; 9–12 alone)

[adult] T and L are two stretches of the scale. T is the drop from 150 to 130. L is the drop from 80 to 60. Both drops are 20 mm. The numbers show how many mm the water is above the hole. The pointer falls just as far as the water.

[6-8] Watch the jet in every run: is it longer at T or at L? (fx-r5-MS-2-1: the re-tick line was cut, judge N r1; the guess is compared on page 9)

### Grown-up: for every run (`::: grown-up` box)
[adult] **Without the big bottle, the tank tips over very easily. The big bottle comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. While a grown-up puts in the stopper, covers a hole or pours, the child's hands stay off the clock. While the water is timed, nobody touches the tank, its foot or the bottle. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody drinks the water. Pour slowly, down the tank's wall; a little above the Fill line is fine. Put the pouring bottle down before "go!". If the tank tips, let it fall into the sink; don't catch it. Wipe spills at once: a wet floor is slippery. Keep the phone dry, beside the sink, never in it. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

- A 4 × 2 grid (42 × 28 mm pictures): the scale picture, then steps 7–13.

[adult] Tap as the pointer's top passes each line.
scene: the scale, large: the Fill triangle and lines 150, 130, 80, 60; bracket T from 150 to 130 and bracket L from 80 to 60, the same length; the pointer's top at the Fill triangle; an eye level with the 150 line. hidden: no time, no jet.

[adult] **7. Grown-up:** push the stopper into hole 2 (2 dots), tab outwards. Your other hand holds the foot.
scene: one hand (cut at the wrist) on the foot; the stopper (×1) going down into the socket beside the hole with 2 dots, its tab pointing away from the tank; a short arrow down.

[adult] **8. Grown-up:** push the other stopper into hole 1 (1 dot), tab outwards. Your other hand holds the foot.
scene: one hand on the foot; the second stopper going down into the socket beside the hole with 1 dot (the first stopper already in hole 2); callouts 1 and 2 on the two sockets; a short arrow down.

[adult] **9. Grown-up:** pour until the pointer's top reaches the Fill line.
scene: the pouring bottle tilted over the tank's open top, water running down the inside wall; the pointer's top at the Fill triangle; a stopper in each hole.

[adult] **10.** The child counts "3, 2, 1, go!". **Grown-up:** on "go", pull hole 1's stopper straight up by its tab, your other hand on the foot.
scene: the pouring bottle standing on the side of the sink; a hand on the foot and a hand pulling hole 1's stopper straight up by its tab (an arrow up); a short, low jet leaves the hole along the sink floor (the only jet drawn on this page, the same length as every jet drawn before page 13). hidden: how long the jet is later.

[adult] **11.** Time T: tap at 150 and at 130.
scene: a finger (cut at the wrist) on a phone timer showing "0.0"; the scale with bracket T highlighted. hidden: the time.

[adult] **12.** Time L: tap at 80 and at 60.
scene: as step 11, bracket L highlighted. hidden: the time; no jet drawn.

[adult] **13.** Do steps 8 to 12 two more times.
scene: a loop arrow round three small numbered circles 1, 2, 3.


words: 6–8: the guess re-tick line (instructions; the 60-word comic cap does not apply).

budget: required: T and L defined (contract measurement `drop`: "Both drops are 20 mm"), guess re-tick, bottle_8, stop_8, never_move_8, spill_8, hands-off lines, scale picture, steps 7–13 (step 7, the stopper, moved here from page 7 in stage 2C). Optional: none. Fullness: see the stage 2C fix table.

## Page 9 — Try it 1: find the middle times (grown-up reads aloud; faces page 8)

[adult] After the third run, hole 1 stays open: the tank runs empty. T is the drop from 150 to 130. L is the drop from 80 to 60.

[adult] **14.** Put T's three times in order, smallest first.
scene: three blank time cards being put in order, an arrow under them; no numbers.

[adult] **15.** Write the middle one in the middle time box. Do 14 and 15 for L.
scene: a pencil writing on the middle blank card's box.

[adult] A helper writes each time and clears the timer. Write one number after the dot: 4.56 is 4.6.
- Table (empty): hole 1 | run 1 (s) | run 2 (s) | run 3 (s) | middle time (s); rows **T** and **L**.

[adult] Write the two middle times in the grid on page 12 too.

[6-8] **Your guess: A, B or C?** A: the same. B: T takes longer. C: L takes longer. **What do your middle times show? Are the two turns fair?**

[adult] Pause here? Let the tank run empty, then a grown-up lifts off the big bottle with both hands. Empty the pouring bottle and check no water is left in the sink. Pause only on the same day. The clock stays in the empty sink: keep children under 3 away from it.

### If it doesn't work (`::: fix` box)
[adult] **Your times don't match your guess?** Nothing is broken. Keep both: a guess that doesn't fit shows you something new. Then try hole 2.
[adult] **The stopper won't go in, or it falls out?** A grown-up dries it and pushes it in again, the other hand on the foot. Still loose? A grown-up prints a new stopper before the next session.
[adult] **Water runs from the stopper, or through the wall?** Stop. Let the tank run empty. A grown-up pulls out the stopper, with the other hand on the foot, dries it and pushes it in again. Still runs, or a wall leaks? A grown-up prints a new part before the next session.
[adult] **Water reaches the rim before the pointer reaches the Fill line?** Stop pouring. Pull out one stopper and let the tank run empty. Stop for today: the float has let water in. A grown-up prints a new float before the next session.
[adult] **Times jump about?** Keep your eyes level with the line. Tap just as the pointer's top passes it. Missed a line? Do that run again. Can't tap in time? Say "Now!", and a grown-up taps.
[adult] **The pointer stops or sticks?** Let the tank run empty. Lift off the scale. Dry the pointer and the scale's slot, and try again. It stops just under 60 at the end of a run? That is normal: the float rests on its steps.

words: 6–8: the compare line (instructions; no comic cap).

budget: required: steps 14–15, hole 1 table, the guess repeated and "Are the two turns fair?", pause_9, if_it_doesnt_work (6 rows: stopper_fit for step 7 on the facing page, planned, leak, float, times, pointer_run). Optional: none. Fullness: see the stage 2C fix table.

## Page 10 — Try it 2: the other hole (grown-up reads aloud; 9–12 alone)

[adult] **Going on after the pause?** Grown-up: dry the floor and fill the pouring bottle again. With both hands, lay the full big bottle back in the dip between the ribs, along them. The child's hands stay off the clock until it lies still.

[adult] Hole 1 is about 1.5 mm wide. Hole 2 is about 2.5 mm wide.

[6-8] Guess first! Where will hole 2 save more seconds? At T, at L, or the same? Point to one.
- Picture choice strip (contract `choice_sets`: guess2-t.svg, guess2-l.svg, guess2-same.svg; 120 × 14 mm in all): three pairs of time bars for hole 1 and hole 2, each pair with a "saved" gap: **T** the gap at T is the bigger one; **L** the gap at L is the bigger one; **the same** both gaps equal. The options differ by where the bigger gap sits. hidden: no numbers.

[adult] You change two things: the **hole** (1 or 2) and the **stretch** (T: 150 to 130, or L: 80 to 60). Keep the tank, the Fill line and the 20 mm drop the same. Two holes and two stretches make four boxes. This is a **2 × 2 grid**.

### Grown-up: for the swap and every run (`::: grown-up` box)
[adult] **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** Never move the tank or its foot with the bottle on it, and never move a tank that holds water. While a grown-up moves the stopper, covers a hole or pours, the child's hands stay off the clock. While the water is timed, nobody touches the tank, its foot or the bottle. Nobody leans on the sink, the tank or the bottle. If the child needs a step, use a wide, steady one on a dry floor, and stand right beside the child. Nobody drinks the water. Pour slowly, down the tank's wall. Put the pouring bottle down before "go!". If the tank tips, let it fall into the sink; don't catch it. Wipe spills at once: a wet floor is slippery. Keep the phone dry. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

- A 5 × 1 grid (33 × 24 mm pictures), steps 16–20, one action each; steps 21–25 are on the facing page.

[adult] **16. Grown-up:** when the tank is empty, pull out the stopper by its tab. Your other hand holds the foot.
scene: the empty tank (cut-away), no jets; one hand on the foot, the other pulling the stopper up out of the socket beside hole 2 by its tab.

[adult] **17. Grown-up:** push the stopper into hole 1 (1 dot), tab outwards. Your other hand holds the foot.
scene: the empty tank; the stopper going down into the socket beside the hole with 1 dot, its tab pointing away from the tank; a hand on the foot.

[adult] **18. Grown-up:** push the other stopper into hole 2 (2 dots), tab outwards. Your other hand holds the foot.
scene: one hand on the foot; the other stopper going down into the socket beside the hole with 2 dots (a stopper already in hole 1); callouts 1 and 2; a short arrow down.

[adult] **19. Grown-up:** pour until the pointer's top reaches the Fill line.
scene: as step 9, with a stopper in each hole.

[adult] **20.** The child counts "3, 2, 1, go!". **Grown-up:** on "go", pull hole 2's stopper straight up by its tab, your other hand on the foot.
scene: as step 10, from hole 2. hidden: how long the jet is later.

words: 6–8: the guess-2 lines (instructions; no comic cap).

budget: required: hole widths (contract measurements hole1_d, hole2_d), guess 2 (contract `guess2.regex`) with its picture strip, factor and the 2 × 2 grid, the going-on line for a family that paused, bottle_10 (with "goes on before any water"), stop_10, never_move_10, spill_10, hands-off lines, steps 16–20. Optional: none. Fullness: see the stage 2C fix table.

## Page 11 — Try it 2: your times (grown-up reads aloud; faces page 10)

[adult] T is the drop from 150 to 130. L is the drop from 80 to 60.

- A 5 × 1 grid (33 × 24 mm pictures), steps 21–25; their safety box is on the facing page, and the stop line is printed again in full in the box below.

[adult] **21.** Time T: tap at 150 and at 130. Be quick!
scene: the timer finger and the scale with bracket T highlighted. hidden: the time.

[adult] **22.** Time L: tap at 80 and at 60.
scene: as step 21, bracket L. hidden: the time; no jet drawn.

[adult] **23.** Do steps 18 to 22 two more times.
scene: a loop arrow round three numbered circles.

[adult] **24.** Put each row's three times in order.
scene: three blank cards being put in order.

[adult] **25.** Write each middle one in the middle time box.
scene: a pencil writing in the middle-time column of a blank table.

[adult] A helper writes each time and clears the timer. Write one number after the dot: 4.56 is 4.6.
- Table (empty): hole 2 | run 1 (s) | run 2 (s) | run 3 (s) | middle time (s); rows **T** and **L**.

[adult] Write the two middle times in the grid on the next page too.

### Grown-up: after the last run (`::: grown-up` box)
[adult] Let the tank run empty. **Only then** lift off the big bottle with both hands. Lift off the scale, and lift out the pointer. Pull out the stopper by its tab. Tip the tank over the sink, so the float and the last water slide out. Empty the pouring bottle. Dry the tank, both bottles, all the parts and the floor with kitchen paper. Check that no water is left in the sink.

### If it doesn't work (`::: fix` box)
[adult] **Without the big bottle, the tank tips over very easily. The big bottle comes off only when the tank is empty.** Never move a tank that holds water. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.
[adult] **Times jump about?** Keep your eyes level with the line. Tap just as the pointer's top passes it. Missed a line? Do that run again. Can't tap in time? Say "Now!", and a grown-up taps.
[adult] **The pointer stops or sticks?** Let the tank run empty. Lift off the scale. Dry the pointer and the scale's slot, and try again. It stops just under 60 at the end of a run? That is normal: the float rests on its steps.
[adult] **The water stops, or the jet is bent?** Let the tank run empty. A grown-up pulls out the stopper, with the other hand on the foot. Then they lift off the big bottle with both hands, lift the tank out and rinse the hole. Never push anything into it. Still blocked? A grown-up prints a new tank before the next session.

words: 6–8: 0 story words.

budget: required: steps 21–25, hole 2 table, after_run_11, stop_11, If it doesn't work (3 rows: times, pointer_run, jet). Optional: none. Fullness: see the stage 2C fix table.

## Page 12 — Your 2 × 2 grid (grown-up reads aloud to 6–8; 9–12 alone)

[adult] Your four middle times. T is 150 to 130, L is 80 to 60.
- Table (empty): middle times (s) | T | L; rows **hole 1**, **hole 2**, **seconds hole 2 saved**.

[adult] **26.** Work out the seconds hole 2 saved: hole 1's time minus hole 2's time, for T and for L. Ages 6–8: a grown-up helps with the take-away.

[6-8] **Your guess was: more at T, more at L, or the same? Tick it again. Is it what you found?** Which numbers show you? Did hole 2 make T and L equal?

### Ages 9–12: Logbook (`::: nine-twelve` box; fill it in now, straight after the grid)
[9-12] Each thing you changed is a **factor**: the hole and the stretch. Each factor has two **levels**. If one factor's effect depends on the other factor's level, that is an **interaction**. Draw one line for each hole and write 1 or 2 at its end. If one line is clearly steeper than the other, there is an interaction.
- Plot (empty, 82 × 44 mm): T and L across, seconds up; two lines to draw, one per hole, each labelled 1 or 2 by the child; no points, no lines printed.
[9-12] **What did you see?** ______________
[9-12] **Claim:** Does the same drop always take the same time? ______________
[9-12] **Evidence:** compare the T column with the L column, and the seconds saved: ______________
[9-12] **Reasoning:** Why does that happen? My idea: ______________

### If it doesn't work (`::: fix` box)
[adult] **The seconds saved at T and L are nearly the same?** Nothing is broken: a late tap can hide a small difference. Keep your numbers, and write what you found. Your two lines are then nearly parallel.

words: 6–8: the compare lines; 9–12: the Logbook (≤ 150 words planned).

budget: required: 2 × 2 grid and seconds saved (step 26), guess 2 repeated and compared, the 9–12 Logbook (factor, level, interaction, empty plot, CER from "What did you see?", the columns to compare named), help row savings_equal. Optional: decoration (priority 1). Fullness: see the stage 2C fix table.

## Page 13 — comic part 2 (panels 13–16; the result appears)

### Panel 13
scene: Later, at the sink. Ines stands beside the sink, hands off the clock; the tank is empty after the third run. On the table, Mira's Logbook is open at the hole 1 table: three runs written in each row, the middle times circled, T 12 and L 18. Teo holds the phone timer; Pia leans in to read. Beside the Logbook lie the three guess cards A, B and C; Pia taps card C, Teo looks at his card B. Coil on the sink's edge, antennae "!".
caption: "Three runs with hole 1."
- Mira: "T about 12 seconds, L about 18!"

### Panel 14
scene: A run in progress, seen from the side of the sink. Ines stands beside the sink, hands off the clock. The pointer's top is between 80 and 60; the jet from hole 1 is short and low and lands about 4 cm from the tank. A faint dotted line on the sink floor shows where the jet landed at the Fill line, further out (about half as far again, about 6 cm). Teo stands back, not leaning on the sink's rim, and looks through the Looker at the jet; Pia points at hole 2's two dots.
fx: "Pssss…"
- Teo: "Full tank, long jet. Low tank, short jet!"
- Pia: "What if a bigger hole makes them fair?"

### Panel 15
scene: The table. Mira's Logbook is open at the 2 × 2 grid: four middle times and the seconds saved filled in (hole 1: T 12, L 18; hole 2: T 5, L 6; saved: 7 and 12). The clock stands in the sink, the stopper now in hole 1; Ines beside it. Teo and Pia look over Mira's shoulder.
caption: "With hole 2, both turns are quicker. L is still longer."
- Mira: "Hole 2 saves more seconds at L!"

### Panel 16
scene: Mira, at the table, holds her rubber over her old guess at the top of the page, "A: the same". Pia sits beside her and puts a hand on the Logbook. Ines stands beside the sink behind them; the tank is empty.
- Mira: "My guess was wrong. I'll rub it out."
- Pia: "What did it teach you?"

words: 6–8: 54 by `wordcount.py` (cap 60).

budget: required: panels 13–16: the failure with hole 1 (the reader met it first on pages 8–9), the clue (Teo sees the jet), the retry with hole 2, the rub-out impulse; the answer is shown from here (contract `answer.reveal_page` 13). Optional: fx "Pssss…" (priority 1). Fullness about 75 %.

## Page 14 — comic part 2 (panels 17–20; the result is used)

### Panel 17
scene: Mira keeps her guess and writes under it: "equal drops, not equal times". Teo and Pia look over her shoulder. Ines beside the sink.
- Mira: "I'll keep it. Equal drops, not equal times."

### Panel 18
scene: At the sink, a run with the tank full; Ines beside the sink. The jet from hole 1 is the longer one (still low along the sink floor, about 6 cm). Teo stands back from the sink's rim and points at the high water through the Looker; Pia holds up two fingers for "two turns" and shakes her head.
- Teo: "Deeper water pushes harder, so it's faster!"
- Pia: "So one filling can't give two fair turns."

### Panel 19
scene: The table with the tower game. Teo holds a block, ready; Mira watches the pointer, ready to tap the timer. In the sink, Ines has just poured: the pointer's top is at the Fill triangle, the pouring bottle is down, and her finger lifts off hole 1. Coil arrives at the table's edge, slowly, just as the turn ends.
caption: "Even hole 2 can't make T and L equal."
- Mira: "Same hole, same stretch, every turn!"
- Ines: "I'll fill it to the Fill line again."

### Panel 20
scene: The Stairwell landing, in the dim. A thin beam of light comes through a coin-sized hole in the landing shutter. On the white wall opposite: a fuzzy, upside-down picture of the street, with a tiny upside-down bus. Teo and Pia stand by the white wall, away from the landing's edge, and stare at the picture on the wall; nobody looks into the beam or through the hole. Ines stands with them. Coil on the window ledge, antennae "!".
caption: "On the landing, light comes through a hole."
- Teo: "The street is upside-down!"

words: 6–8: 57 by `wordcount.py` (cap 60).

budget: required: panels 17–20: keep the guess, the result and its cause in the children's words (mechanism first said by Teo, who has just watched the jets), the story need resolved by the result (contract `story_need.resolution_regex`, panel 19 caption and Ines), Next Pull (contract `next_pull.regex`). Optional: none. Fullness about 75 %.

## Page 15 — Well done + mark the map; The science of the water clock

### Well done! (grown-up reads to 6–8; 9–12 alone)
- Picture: Coil, arriving last, points at circle 12 on the map; worked example: a tiny tank with a long jet and a short jet inside circle 12, and the trail to circle 13 coloured in.
[6-8] Well done! Draw what you saw in circle 12.
[6-8] Colour the trail to circle 13.
[9-12] 9–12: add three words, such as "low water, slow".

### The science of the water clock
- Two side-by-side diagrams of the tank, same hole: left, water at 150 with a long jet; right, water at 80 with a short jet. Under each, a time bar for a 20 mm drop: short on the left, long on the right.
[6-8] **The more water above the hole, the faster it comes out.**
[6-8] **So L takes longer than T. But both drops are the same length.**
[9-12] Hole 2 saves time at T and at L, and more seconds at L.
[9-12] So the hole's effect depends on the stretch: that is an interaction.
[9-12] Hole 2 doesn't make T and L equal.

### Try this too (optional, 10 min; two bubbles)
- Pia's bubble (6–8, a real choice):
[6-8] Choose hole 1 or 2. Guess first, then time 150 to 60.
- Mira's bubble (9–12):
[9-12] Choose one thing to change, and name it. Keep everything else the same. Guess first, then time three runs.

### Grown-up: for Try this too (`::: grown-up` box, under the two bubbles)
[adult] Set up the clock again as on build day, in the empty sink with the drain open. **Without the big bottle, the tank tips over very easily. The big bottle goes on before any water goes into the tank. It comes off only when the tank is empty.** You push the stopper into the hole not used, your other hand on the foot. Stay beside the sink. **Stop if the tank, its foot or a rib, the scale, the float, the pointer, a stopper or a bottle cracks or breaks; if the tank or the big bottle rocks, slides, rolls or tips; or if water comes through a wall or runs from a stopper.** Pull out one stopper and let the tank run empty into the sink. Then lift off the big bottle with both hands.

### Show someone
[6-8] Show someone your clock. Ask them to guess first.
[9-12] 9–12: ask them which stretch takes longer, T or L. Then explain your four middle times.

words: 6–8: see the `wordcount.py` table (not a comic page; sentences ≤ 12 words).

budget: required: mark_map (circle 12, trail to circle 13, worked example), science (contract `science_statements`, verbatim: faster_deeper and L_longer for 6–8; saves_more_L and not_equal for 9–12), Try this too (two bubbles: the 6–8 child chooses the hole; the 9–12 child names the variable), show_someone. Optional: none (the "Check it" line was cut in stage 2C: it sent the reader back to page 12); the grown-up box for Try this too is required (stage 2C); the premise's map line ("Water pushes back, and we can make it work.") was left out to keep the 6–8 page total at or under 60 (reading_scope: all-read-aloud). Fullness about 80 %.

## Page 16 — Water clocks in everyday life + Spot the differences

### Water and time in everyday life (grown-up reads to 6–8; 9–12 alone)
- Tile 1 picture: a pot with lines inside and a small hole near the bottom, water running out into a bowl.
[6-8] Long ago, people timed things with water running out of a pot.
- Tile 2 picture: a kitchen sink with its plug pulled, once full and once nearly empty, the water swirling into the drain.
[6-8] A full sink empties fast at first. Nearly empty, it drains more slowly.
- Tile 3 picture: a tall water tower above a row of houses, a pipe running down to them.
[6-8] Water towers stand high, so water pushes hard through the pipes.
- Tile 4 (optional, priority 1) picture: a sand timer, full at the top, and the same sand timer nearly empty at the top.
[6-8] A sand timer is different: its sand runs at about one speed.

### Spot the differences (activity S, `design/PAGE12_ROTATION.md` week 12)
scene: Pia's family kitchen. Two copies of the same picture, side by side: the printed water clock in the kitchen sink (drain open), the big bottle lying along its ribs, Teo holding the phone timer, Pia standing on the floor (no step) watching the pointer, Signora Ines right beside the sink, a roll of kitchen paper on its stand, Coil on the windowsill. Five changes in the right-hand copy: (1) the jet is shorter, (2) the pointer's top is at a different line on the scale, (3) the stopper is in the other hole, so the jet comes from the other hole (shown by the dots), (4) the timer shows a different number, (5) the kitchen paper roll is gone from its stand. No fixed trait of any character changes. Line art, nothing coloured; tick circles beside the right-hand copy; the answer key in 11 pt Mist, upside down in a corner.
[6-8] Spot the 5 differences. Circle each one.
[9-12] 9–12: which changes would make the turn last longer? Why?

words: 6–8: see the `wordcount.py` table (sentences ≤ 12 words).

budget: required: everyday life (three tiles), spot the differences (PAGE12_ROTATION row 12: the jet in place of the water level, which the opaque tank hides; pointer on the scale, hole number, timer, the kitchen paper roll in place of the towel) in a story scene. Optional: tile 4 (priority 1), extra Nice to have items (priority 2, contract). Fullness about 80 %.

## Self-check

Checks run on this file: `tools/wordcount.py content/MS-2/script.md` (WORDCOUNT OK, two WARNs on the adult pages, which are decided in mm); `scratch/MS-2/s2b-r5-MS-2/check.py` (every contract `required_lines`, `adult_prep`, guess, guess 2, recall, set-up, resolution, Next Pull, failure row, measurement and science-sentence regex found on its page; no answer or mechanism token in text or `scene:` lines before page 13; no back pointer; its only five hits are the verb "can", which is not the banned noun for the pouring bottle); `tools/page_skeleton.py` on `scratch/MS-2/s2b-r5-MS-2/skel.md` (the measured copy of pages 2, 3 and 7–12, word for word the same text as this file, numbers filled with the planned values): SKELETON OK on every page.

1. **Story need.** Page 14, panel 19: "So every turn uses the same hole and the same stretch." with Ines: "I'll fill it to the Fill line again." It follows panel 18: "So one filling can't give two fair turns." If T and L had taken the same time, one filling would give two fair turns and nobody would need to fill again or keep to one stretch: the ending would be false. It holds only for this result.
2. **Answer leak (before page 13).** Cover: empty tank, no jet, no timer reading. Panels 3–12: the tank is empty in every panel; no jet. Guess cards (p6, and the guess-2 strip on p10): they show the guess options only, all three side by side. Step pictures, p8 step 10 and p10 step 20: one jet each (step 16 now has an empty tank, no jet), drawn the same length as every jet before page 13 (never a long and a short one); steps 11, 12, 21, 22: the timer shows "0.0" or nothing. Tables, the 2 × 2 grid and the plot (p9, 11, 12): empty, no example rows, no lines. Page 12 Logbook: the interaction is defined, the result is not; the CER frame gives prompts and empty lines only. Page 3 What to expect: adult only. No answer token and no mechanism token in any text or `scene:` line of pages 1 and 4–12 (check.py); the first mechanism words are Teo's on page 14, after he watched the jets on page 13.
3. **Guesses.** Panel 10 Mira, A "the same" (wrong); panel 11 Teo, B "T takes longer" (wrong); panel 12 Pia, C "L takes longer" (right; reason: Coil sits by L). The reader: page 6 (Guess first!, picture choice A/B/C), ticked again on page 8 before the runs and repeated on page 9 ("Your guess: A, B or C? … What do your middle times show?") after the table, before any character explains. Guess 2: page 10 (picture strip), repeated and compared on page 12. In the comic: panel 13 (the cards beside Mira's table; Pia taps C, Teo looks at B), panels 16–17 (Mira starts to rub out "A: the same", Pia asks what it taught her, Mira keeps it).
4. **Words** (`wordcount.py`, after the stage 2C fixes; WORDCOUNT OK, WARN on the adult pages 2 and 3, decided in mm):

| page | 6–8 | 9–12 | adult |
|---|---|---|---|
| 1 | 9 | 0 | 40 |
| 2 | 0 | 0 | 511 |
| 3 | 0 | 0 | 775 |
| 4 | 57 | 0 | 0 |
| 5 | 55 | 0 | 0 |
| 6 | 56 | 10 | 7 |
| 7 | 0 | 0 | 401 |
| 8 | 25 | 0 | 369 |
| 9 | 28 | 0 | 368 |
| 10 | 19 | 0 | 403 |
| 11 | 0 | 0 | 405 |
| 12 | 32 | 92 | 80 |
| 13 | 58 | 0 | 0 |
| 14 | 57 | 0 | 0 |
| 15 | 60 | 80 | 138 |
| 16 | 55 | 11 | 0 |

5. **Budget** (`tools/page_skeleton.py` on `scratch/MS-2/s2cfix-r5-MS-2/skel.md`, the fixed text word for word; mm used of 267; 10 % target 240.3 mm):

| page | used mm | free mm | fits | 10 % target |
|---|---|---|---|---|
| 2 | 257.8 | 9.2 | yes | missed by 17.5 mm |
| 3 | 261.0 | 6.0 | yes | missed by 20.7 mm |
| 7 | 264.9 | 2.1 | yes | missed by 24.6 mm |
| 8 | 259.3 | 7.7 | yes | missed by 19.0 mm |
| 9 | 255.4 | 11.6 | yes | missed by 15.1 mm |
| 10 | 244.3 | 22.7 | yes | missed by 4.0 mm |
| 11 | 254.4 | 12.6 | yes | missed by 14.1 mm |
| 12 | 206.2 | 60.8 | yes | met |

Comic and last pages: about 75 % (4, 5, 13, 14), 85 % (6), 85 % (15, with the Try this too box), 80 % (16), 70 % (1). Optional blocks in the order they would be cut: fx "Wobble!", "Tap!", "Pssss…"; tile 4 (sand timer); extra Nice to have items. Pages 2, 3 and 7–11 have no optional block left: every line there is required or a safety line. To make them fit, stage 2C moved blocks, never shortened a safety line: step 7 (the stopper) to page 8 and its help row to page 9; steps 21–25 to page 11; the going-on line to page 10; two sentences of "After the leak test" to page 2; the page-7 fiddly-fit line into the box.
6. **Judge tensions.** D vs E: every mechanism picture before page 13 shows what the child does (tank, scale, holes, one same-length jet), never two jets, a reading or a filled table; the guess cards show all options side by side. H vs R: one descriptive recall sentence (panel 8, "In the joined bottles, water and air took turns at the hole."), no title or number; the link-back prompt is in the Grown-up check. K vs N: the ranges are only in "What to expect (for you only …)" on page 3; the child meets the result by timing it; the help rows give actions, not the result.
7. **No back and forth.** Page numbers printed: p1 "page 2"; p2 "up to page 15", "page 16"; p6 "the next page"; p9 "the grid on page 12"; p11 "the grid on the next page" (all forward). Step numbers: p8 "steps 8 to 12" (same page), p9 "14 and 15" (same page), p11 "steps 18 to 22" (steps 18–20 on page 10, which faces it). Page 7 (steps 1–6, Ready): bottle, hands-off, lean, step and stop lines in the box; help rows on the page. Page 8 (steps 7–13): the full box with the hands-off lines; the stopper's help row is on page 9 (facing). Page 9 (steps 14–15): table, help rows, the pause line with emptying and under-3 lines. Page 10 (steps 16–20): the going-on line, the full box. Page 11 (steps 21–25, facing page 10's box): the table, the after-run box and the help rows with the stop line in full. Page 12 (step 26): the grid, the guess-2 repeat and a help row that needs no earlier step. Page 15: Try this too has its own grown-up box with the bottle and stop lines in full; the "Check it in your grid" line and "show them your 2 × 2 grid" were removed.

### Judgement calls
- Judgement call: the recall sentence is a caption ("Pia remembers. In the joined bottles, water and air took turns at the hole.") and not Pia's bubble, because the contract sentence has 12 words and a bubble holds 8; Pia's own bubble follows ("So this tank is open at the top.").
- Judgement call: Mira keeps her wrong guess with "I'll keep it. Equal drops, not equal times." and not "it is evidence", because the glossary rule keeps "evidence" for what was observed (BUILDER rule 16), and a guess is not observed.
- Judgement call: the premise's map line ("Water pushes back, and we can make it work.") is left out of page 15, because with it the 6–8 read-aloud total of page 15 is 73 words, over 60 (`reading_scope: all-read-aloud`), and the science sentences, the map task, the 6–8 choice and Show someone matter more.
- Judgement call: the guess-2 picture strip (contract `choice_sets`, three small pictures, 120 × 14 mm) is added to page 10, though the stage-1 skeleton had none, because the 6–8 child needs a picture choice to guess; page 10 then uses 257.3 mm (9.7 mm free, the 85 % plan missed), and it still fits.
- Judgement call: the two middle times of each hole are written forward into the page-12 grid straight after each table ("Write the two middle times in the grid on page 12 too."), in place of "Copy your four middle times" on page 12, because copying would send the child back to page 9.
- Judgement call: the stiff-push line ("Stiff push? Ask a grown-up.") is one line at the top of page 7 for every step, not a line under step 6, because under step 6 it made page 7 0.6 mm too tall.
- Judgement call: the story's sink is the Hum Room's low workshop sink, at the children's waist, so no step is drawn in the comic; the step rule for a home sink stays on pages 3, 7, 8 and 10.

- Judgement call (stage 2C): the "seconds saved nearly the same" help row (page 12) no longer asks for three more runs with each hole, because the clock is cleared on page 11 and the runs need the steps of pages 8 and 10 (a back-and-forth); the row says nothing is broken and the child writes what was found. Contract `failure_rows.savings_equal` changed.
- Judgement call (stage 2C): the pouring bottle is sized from the model (1 L or more; both tries use about 0.85 L) and filled once on the day and again after a pause, instead of a refill step that would add a picture to a full page.
- Judgement call (stage 2C): Spot the differences uses the jet (not the water level, which the opaque tank hides) and a kitchen paper roll (not the towel of PAGE12_ROTATION row 12), so the picture shows only HOME_KIT drying.
- Judgement call (stage 2C): the stopper is "pushed in" and "pulled out by its tab", as stage 2A built it (a taper with a tab), in place of "twist".

### Contract change (made by this stage)
- `guesses[*].regex`: `\. ` became `\.\s+` between the guess and its reason, for all three children. Each guess is two bubbles (the guess, then the reason), because one bubble would have 9 words (cap 8); in story.md and the PDF a line break sits between them, which the old regex with a single space would not match. Nothing else in the contract changed.
- Stage 2C (s2cfix-r5-MS-2): `home` (pouring bottle 1 L or more, kitchen paper, pencil and timer as Needed, big bottle round 80–110 mm), `failure_rows` (who does each recovery; stopper_fit now page 9; savings_equal recovery), `load_steps` (renumbered; step 7 on page 8; no finger-back steps; stopper out of an empty tank), `measurements` hole1_d/hole2_d regex ("about"), `required_lines` leak_test and inspect (notches), `adult_prep` leak_test and test_fit, `page_plan` 7–12 and 15, `model_checks` (Be quick now page 11 step 21), `depends_on` step numbers 1–26, `glossary` (notch, stopper). Stage 2A's own edits kept.


## Fixer fx-r5-MS-2-1 (round 1, 2026-12-04)
The text of `content/MS-2/story.md` and the bubbles in `illustrations/make_comic.py` are the source; this script was brought in line for the scenes and lines the round-1 fixes touched (two stoppers instead of a fingertip, steps 7-10 and 16-20; the recall caption; panels 14, 19 and 20; the jet watch line on page 8). The Try this too block and its grown-up box (page 15), Show someone (now page 16), the sink check (page 2) and the page-12 grown-up box are as in story.md. See `judges/logs/MS-2/judge_log.md` section fx-r5-MS-2-1.
