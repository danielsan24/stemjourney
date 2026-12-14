---
exp_id: FL-5
title: "Water Walks Uphill"
stage: 2B story script (s2b-r5-FL-5, 2026-12-03); 16-page re-layout s2b2-r5-FL-5 (2026-12-03)
reading_scope: all-read-aloud
pages: 16   # tools/booklet_format.py FL-5 (page ladder: one step up: a laid-out page did not fit)
panels: 20   # 12 before the instructions (p4-6), 8 after (p13-14)
source: experiments/FL-5/contract.json, spec.md, premise.md, expected.md; stage-1 skeleton scratch/FL-5/s1r5-FL-5/skel.md
placeholders: "{{oracle:...}} from cad/oracle.json (t25_min, t25_max, t45_min, t45_max from contract.measurements; printed_h_estimate, printed_g_estimate); {{plates_220}} from dist/print/FL-5/HOW_TO_PRINT.md. Stage 3 fills every one. Planned values: 5, 18, 14, 55 turns; about 2.3 h, 70 g."
---

# FL-5 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:` and notes are not counted. Instruction text that the grown-up reads aloud to 6–8 (and 9–12 read alone) is tagged `[adult]`.

One word per idea (contract `glossary`): screw, stand, crank, cup, tilt (25 or 45), spout, mouth, flag H, the fill line, the window, the top seat, the pins for 25, the pins for 45, the long side rails, the kerb, the top seat's two horns, the yoghurt pot (never for the cup), arrow 1, arrow 2, sink or bowl, jug (the measuring jug only), middle value, turns. The story's carrying vessels are **mugs**, never cups, so "cup" is only the printed cup. Never: helix, auger, slope, lean, outlet, chute, inlet, mark H, dish, basin, beaker, average, mean, median.

Held on every panel: a grown-up (Ines) is within reach wherever open water is in the picture (the rain tub, the plastic washing-up bowl, the sink). The two seed trays stand on the courtyard table, the same table as the bowl, so their edges can be compared with the stand by level lines. Story heights, measured above the bowl's water (the fill line): the low tray's edge is as high as the cup's rim, 22 mm (`cad/oracle.json` heights.cup_rim_mm 22.3); the high tray's edge is as high as the top of flag H, 50 mm (heights.flag_H_mm 50.3), so it is about 3 cm higher. Above the table top (the bowl's bottom): low tray's edge 50 mm, high tray's edge 78 mm, so a seed tray about 5 cm deep, and the plank under the high tray about 3 cm thick. The low tray sits on the table top; the high tray sits on a thick plank (about 3 cm) lying flat on the table. No bricks, no stool; nobody climbs on the table or the plank. The spout, above the same water: at 25, 36 mm (heights.spout_25_mm 36.14: above the low tray's edge, below the high tray's edge); at 45, 71 mm (heights.spout_45_mm 71.45: above both). Flag H stands in the same front-to-back plane as the spout (oracle note), so it is read from straight in front. Water from the spout only ever falls into the cup. Whenever the crank turns, the child who turns keeps the other hand on the bowl's rim, away from the jug and the screw; nobody else's hand is near the screw; anyone points at the screw or the spout only when nothing turns. The printer runs only with the children away from it. The screw is drawn as an opaque printed tube; before page 11 no picture shows water inside it, a filled cup, a count, or the spout beside flag H at either tilt. No words are drawn into the art except the numbers 25 and 45, the arrow numbers 1 and 2 and the letter H, which are printed on the parts.

## Page 1 — cover

Blocks:
- Title (big): **Water Walks Uphill**
- Cover picture: scene: the courtyard table on Spindle Street. A plastic washing-up bowl with water about 3 cm deep; in it, the stand, with the full measuring jug on its two long side rails. Pia, in front of the table and left of the bowl, holds the screw (crank on) in both hands, not yet in a seat; the device is drawn at the comic panels' scale, nobody stands behind the jug. Teo looks at the crank's arrows through the Looker. Mira holds her yellow Logbook, closed. Beside the bowl on the same table, the low seed tray on the table top and the high seed tray on its flat plank. Ines stands beside the bowl, within reach. Coil on the table edge, antennae "?". hidden: the screw in either seat; the spout beside flag H; any water in the cup. Alt text: "A child holds a printed screw beside a bowl of water. Two seed trays wait on the table."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] Can a turning spiral lift water uphill? Is there one best tilt?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 2 · 45 min (6–8), 60 min (9–12) · Print about {{oracle:printed_h_estimate}} h, {{oracle:printed_g_estimate}} g (model estimate) · Builds on: a fair test with repeated tries; following a shape as it turns · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

words: 6–8: 13 (the Explorer's Question).

budget: required: title, cover without the answer, explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 70 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks, in the order the adult does things:
- **Who's who** strip (labels, from `tools/whoswho.py`): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper.
- Part tiles (from `cad/parts.json`, drawn one by one with ×N and a one-word name): ×1 screw · ×1 stand · ×1 crank · ×1 cup.
- Kit strip, **Needed** row and **Nice to have** row (from `contract.home`):

[adult] **Printed:** about 72 g PLA (4 parts) · **Top-up:** none (0 EUR) · **Needed:** tap water, about 3 cm deep, in the kitchen sink (or a plastic washing-up bowl, never glass): flat bottom inside at least 260 × 200 mm, sides 80 to 200 mm high · a measuring jug, plastic, 1 litre or more: base 80 to 110 mm across, no taller than 200 mm, with a 1 litre mark · a yoghurt pot (to top up or scoop out a little water; steps 5 and 20) · paper (kitchen paper or old newspaper) for spills (for safety)

[adult] **Nice to have:** pencil (write, or say it) · a clock or timer (the time cap) · journey map, A3 or 2 × A4 (mark circle 11) · coloured pencils or markers (map and page 16) · more yoghurt pots (store the parts). Sink too high? Use the bowl on a table: no step needed.

### Grown-up check (starts here and runs on over page 3)

[adult] **Plan.** Essential: up to page 15, without Try this too (optional, 10 min, page 16: another day, never after Try it 3). Another day: page 16. Pause? After Try it 1 (lift the screw out; empty the jug, the cup, the screw and the sink or bowl first). To go on: another day, set up, do steps 1–8, then start at step 13. **Times:** print a day ahead, about {{oracle:printed_h_estimate}} h, {{oracle:printed_g_estimate}} g (estimates); test fit 2 min; set-up 6 min; session 32 min (6–8) or 46 min (9–12); clean-up 5 min.

[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/FL-5/`. Bed 220 mm or more: `bed_220mm/`, {{plates_220}} plates. A1 mini: `bed_180mm/`. Stand the screw up, mouth on the bed, with a 5 mm brim. **Clear the prints:** peel off the brim with your fingers only.

[adult] **Test fit (2 min), right after printing,** so a reprint is done before session day. With no water, push the crank on until it clicks; pull it gently: it stays. Put the screw in both positions, 25 and 45, with one hand holding the stand down. At 25 its mouth slides down through the window onto the two pins for 25; at 45 it clicks into the top seat. In both, it must turn freely, and the crank must touch nothing. The cup must slide in and out. There are no S or L sizes. If a part is tight, loose or rubs, never force, cut or sand it: print that part again. **A new part is printed before the next session, never during it.**

[adult] **Session day, set-up (6 min).** Choose a flat place at the bottom of the sink, away from the plughole. A bowl stands steady on a table, back from the edge, with paper under it.

Note: the set-up paragraph runs on over the page break (layout choice, measured: it balances the two adult pages). Its first two sentences end this page; the next page starts with "Put in the plug".

words: 6–8: 0 (adult page). Adult: see the `wordcount.py` table.

budget: required (contract `page_plan["2"]`, every one present by its regex): whoswho, needed_row, nice_row, essential_optional, pause_point, printer_adult, printer_away, print_pack, clear_prints, test_fit, no_force, reprint_before_next, bom (part tiles); the S/M/L line ("There are no S or L sizes"). Adult prep entries on this page: print, clear_prints, test_fit, must_do_extra, pause_point. Optional: none. Fullness after the 2C fixes: measured 255.1 mm of 267 (11.9 mm free; fits; the 10 % target missed by 14.8 mm) by `tools/page_skeleton.py`, with the first two sentences of the session-day set-up.

## Page 3 — Grown-up check, continued (adult helper)

Blocks (the Grown-up check runs on here without a break, in the order the adult does things):

[adult] Put in the plug and lay paper where drips may fall. Keep phones, cables and plugs away from the water. Any child who needs a step stands on a wide, steady one, and you stay within arm's reach.

[adult] **Check before every session:** the screw, stand, crank and cup; look closely at the crank's clip and knob, the top seat's two horns, flag H, the seat brackets and the screw's thin walls. A broken bit: bin it straight away, and print that part again before the next session.

[adult] **While you test: stay beside the water for the whole session.** Never leave a child alone with the water, not even for a moment. Tap water only; nobody drinks it. Sink or bowl: plastic or metal, never glass. The printed cup is not for drinking (the crossed-out glass on its front says so): no printed part goes near a mouth. Wipe spills at once: a wet floor is slippery.

[adult] **The time cap is a stop: 45 min (6–8) or 60 min (9–12),** from the start of set-up to the end of clean-up. A try that reaches 100 turns ends the tries at that tilt: its result is 100+. No new try starts after minute 30 (6–8) or 38 (9–12). Try it 3 not started by minute 27 (6–8) or 30 (9–12)? Stop after Try it 2; another day, set up, do steps 1–8, then go on from step 17. Try this too: never in the same session as Try it 3. Tries ended after minute 32 (6–8) or 38 (9–12)? Mark the map the next day; never skip the results or the story.

[adult] **You do:** print, set up, pour water, lift and empty the jug, put the screw in and take it out, and stay. **The child does:** guesses, pushes the crank on, slides the cup in and out, turns the crank, counts, looks and records.

[adult] **The full jug keeps the stand steady.** Fill it to 1 litre and stand it on the two long side rails, behind the kerb, handle pointing away from the child. Only you move it. Never turn the crank without the full jug in place. The child turns with one hand and keeps the other on the edge of the sink or bowl, away from the jug and the screw.

[adult] **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. Nobody reaches for the cup while the screw turns. **To change the tilt,** the child lets go and all other hands stay away. You lift the screw right out with two hands, then put it in its new place. The child comes back only when you have taken your hands away.

[adult] **Stop if** the screw, the stand, the crank or the cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank, lift the screw out, then lift out the jug and let the water out. Print a new part before the next session.

[adult] **Younger children in the house (under 3):** bin any broken bit, such as a snapped crank knob, seat horn, bracket or flag, and keep all the parts, the jug and the water out of their reach. Every whole part is longer than 30 mm; there are no other small parts.

[adult] **In the story,** Ines stands beside the rain tub and its water all the time. At home, use only your sink or bowl, never a tub, a pond, a river, a puddle or a water butt. Nobody climbs on the table or the plank. The story's printer runs with children away from it: do the same at home.

[adult] **Clean-up (5 min), straight after the session:** lift the screw out; empty the jug, the cup and the screw into the sink; take out the stand; let the water out of the sink, or empty the bowl into it. Dry the parts and the floor. Keep the printed parts together and dry, out of reach of children under 3. Recycle clean, dry paper; wet kitchen paper and broken bits go in the bin.

[adult] **Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" Let the result surprise them, then ask "Why?" Start with the smallest hint: "Where is the water inside the screw now?" One question at a time; it is not a quiz, and silence is fine. Step in at once for safety. After the tries, ask: "Which number made you think again?" Before you read the science page, let the child explain first. Link back: "In a fair test, what stays the same?" Next day, ask: "When would you use each tilt?" Both tilts can be right; let the child find other uses.

words: 6–8: 0 (adult page). Adult: see the `wordcount.py` table.

budget: required (contract `page_plan["3"]`, every one present by its regex): session_setup, electric, step, supervision, not_alone, water_rules, spill, you_do, child_does, jug, rotating, reach, tilt_change, inspect, bin_broken, stop_condition, under3, small_parts, story_hazards, story_printer, clean_up, keep_parts, ask_dont_tell, explain_first, link_back. New required block: the time cap (orchestrator: the session cap is a wall). Adult prep entries on the two adult pages: setup, tilt_change, clean_up, keep_parts. Optional: none. Fullness after the 2C fixes: measured 259.1 mm of 267 (7.9 mm free; fits; the 10 % target missed by 18.8 mm).

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The courtyard of Spindle Street, a sunny morning. A small rain tub, knee-high and open at the top, stands on the paving. Ines stands right beside it, one hand on its rim. Next to it is the courtyard table with two dry seed trays of brown soil: the low tray sits on the table top; the high tray sits on a thick plank lying flat on the table, so its edge is about 3 cm higher. Mira walks to the high tray with a full plastic mug; water slops over its side. Pia and Teo hold empty mugs. hidden: no screw, no stand, no printed part.
caption: "Mira, Pia and Teo water a low tray and a high tray."
fx: "Splish!"
- Mira: "Mug after mug. So slow!"

### Panel 2
scene: Same place. Pia stands at the table beside the plank and looks at the high tray, an empty mug in her hand. A wet trail of spilt water runs across the paving. Ines is beside the tub. hidden: as panel 1.
caption: "The high tray is up on a plank."
- Pia: "If only water could walk uphill!"

### Panel 3
scene: Teo kneels on the paving by the table, the Looker at his eye. Coil the snail climbs the side of the plank; his sun-yellow spiral shell is big in the Looker's lens. Ines stands beside the tub, just behind Teo. hidden: as panel 1.
caption: "Coil the snail climbs the plank."
- Teo: "Look! Coil's shell is a spiral."

### Panel 4
scene: Signora Ines, still beside the tub, bends towards the three children, pencil through her bun. They look up at her. Coil on the plank, antennae "?". hidden: as panel 1.
caption: "Signora Ines stays by the rain tub."
- Ines: "Can a spiral carry anything?"
- Mira: "Up to both trays?"

words: 6–8: see the `wordcount.py` table (cap 60).

budget: required: panels 1–4 (low tray, high tray on a plank, tub, names: Mira, Pia, Teo, Coil, Ines all named by panel 4); setups two_trays, low_tray, plank. Optional: fx "Splish!" (priority 1). Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The Hum Room. Ines stands alone at the running printer; it prints the screw. The three children wait at the open door on the far side of the room, well away from it. Coil is on the door frame. hidden: the parts are separate and unbuilt.
caption: "Ines prints a screw, a stand, a crank and a cup."
caption: "The children stay away from the printer."

### Panel 6
scene: The courtyard table, next to the rain tub. On the table, beside the two seed trays: a plastic washing-up bowl with water about 3 cm deep. The stand stands in it, its cup side to the front, flag H on its post, with the full measuring jug on its two long side rails. Pia holds the screw (crank on) above the bowl in both hands, not in any seat, and points with one finger at the window and the top seat. Ines stands at the table, within reach of the bowl. hidden: the screw in either seat; the spout beside flag H.
- Pia: "Two tilts: 25 or 45 degrees."

### Panel 7
scene: Same table; the screw lies on the table beside the bowl, out of its seats. Mira points at the cup's rim on the stand, then at flag H. Two straight, level dotted lines run from them to the edges of the two seed trays beside the bowl on the same table: the cup's rim to the low tray's edge, the top of flag H to the high tray's edge. Ines stands beside the bowl. hidden: the screw in either seat; no water in the cup.
- Mira: "Low tray: as high as the cup's rim."
- Mira: "High tray: as high as flag H."

### Panel 8
scene: Same table. Teo reaches for the crank of the screw on the table and stops, hand in the air. Mira holds up one finger, her Logbook under her arm. Ines is beside the bowl. hidden: the screw stays out of its seats; nothing turns.
- Teo: "Can I turn it now?"
- Mira: "Fair test: change one thing each time."
- Teo: "Only the tilt. Guess-then-Go first!"

words: 6–8: see the `wordcount.py` table (cap 60).

budget: required: recall (panel 8, Mira, contract `recall.sentence`), panels 5–8, flag H set up (panel 7), the printer line (panel 5). Optional: none. Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: The courtyard table. The screw lies beside the bowl, out of its seats. Ines stands at the table, hands behind her back; the children face her. Beside the bowl, the two seed trays. hidden: as panel 8.
- Ines: "Low tray, high tray: which tilt?"

### Panel 10
scene: Mira holds up card A: the two trays, each with a small gentle screw icon marked 25 beside it (not touching it, no water drawn). Ines stands at the table. hidden: any water, any spout beside an edge.
- Mira: "My guess: 25 for both trays."
- Mira: "It is the smaller number."

### Panel 11
scene: Pia holds up card B: the two trays, each with a small steep screw icon marked 45 beside it (not touching it, no water drawn). Ines stands at the table. hidden: as panel 10.
- Pia: "My guess: 45 for both trays."
- Pia: "It points higher up."

### Panel 12
scene: Teo holds up his own drawing, card C: a gentle 25 screw icon by the low tray and a steep 45 screw icon by the high tray (not touching them, no water drawn). Mira and Pia raise their fists towards his. Ines stands at the table. hidden: as panel 10.
- Teo: "My guess: one tilt for each tray."
- Teo: "Two trays, two tilts. Go!"

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Which tilt for each tray? Point to A, B or C. 25° and 45° (degrees) are the two tilts. Best tilt: water reaches the tray's edge in the fewest turns.

[adult] Grown-up: ask "Why do you think so?" Don't say which is right.
[6-8] Say it or write it.
- Picture choice (contract `choice_sets`: guess-a.svg, guess-b.svg, guess-c.svg), the same three cards the children hold: **A** both trays with a gentle 25 screw icon; **B** both trays with a steep 45 screw icon; **C** a gentle 25 icon by the low tray, a steep 45 icon by the high tray. The options differ by the shape of the screw icons (gentle or steep), not only by words. No card shows water, a spout beside an edge, or a count.
[9-12] 9–12: "Low tray: I choose ___. High tray: I choose ___, because ___." Say it or write it.
[adult] The steps are on the next page.

words: 6–8: see the `wordcount.py` table (cap 60, the Guess first! lines included).

budget: required: guess_first, panels 9–12, the three guesses (contract regexes "My guess: 25 for both", "My guess: 45 for both", "My guess: one tilt for each"). Optional: none. Fullness about 85 % (four panels and the box).

## Page 7 — Build it, steps 1 to 5 (grown-up reads aloud; the child does the steps with the pictures; 9–12 alone)

Blocks:
[adult] A grown-up does steps 1 to 5 and step 7. **A grown-up stays beside the water the whole time. Never leave a child alone with the water.**
[adult] **Child: hands off the stand until the full jug is on the rails. In step 7, hands away until the grown-up lets go of the screw.**
- Parts strip (from `cad/parts.json`): ×1 screw · ×1 stand · ×1 crank · ×1 cup; from home: the jug, a yoghurt pot, water, paper.
- Five step pictures in a 4 × 2 grid (42 × 40 mm each; the second row holds step 5), one action each; no characters, hands cut at the wrist only.

[adult] **1.** Grown-up: stand the stand in the empty sink or bowl, cup side towards the child.
scene: the stand, flat on the bottom of an empty bowl, seen from the child's side: the cup plates at the front; arrow down onto the bottom.

[adult] **2.** Grown-up: with the jug, pour tap water in, to just under the fill line.
scene: the jug pouring into the bowl around the stand; a zoom circle shows the water just under the fill line.

[adult] **3.** Grown-up: fill the jug with water to the 1 litre mark.
scene: the jug under a tap, the water line at the 1 litre mark.

[adult] **4.** Grown-up: stand the full jug on both rails, handle away from the child.
scene: the full jug on the two long side rails, just behind the low kerb at their front, handle pointing to the back; arrow down.

[adult] **5.** Grown-up: top up to the fill line (sink: tap; bowl: yoghurt pot).
scene: a yoghurt pot pouring a little water into the bowl, away from the jug; a zoom circle: water level with the fill line.

[adult] **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out. **Wipe spills at once: a wet floor is slippery.**

words: 6–8: 0 story words (instructions the grown-up reads aloud).

budget: required: alone_7, stop_7, build steps 1–5 (the jug pours first and is the ballast after step 4, behind the kerb; the top-up uses the yoghurt pot), the child's hands-away line (load_steps). Optional: none. Fullness: measured, see Self-check item 5.

## Page 8 — Build it, steps 6 to 8 (grown-up reads aloud; the child does the steps with the pictures; 9–12 alone)

Blocks:
[adult] **A grown-up stays beside the water the whole time. Never leave a child alone with the water.**
[adult] **Child: hands off the stand until the full jug is on the rails. In step 7, hands away until the grown-up lets go of the screw.**
- Three step pictures in a row (42 × 40 mm each), one action each; no characters, hands cut at the wrist only.

[adult] **6.** Push the crank onto the screw's shaft, arrows out, until it clicks.
scene: the screw lying on paper, out of the water; the crank going onto its shaft, arrows 1 and 2 facing out; a "click" mark.

[adult] **7.** Grown-up: slide the screw's mouth through the window, onto the two pins for 25.
scene: two hands (cut at the wrist) on the screw; its mouth goes down through the window onto the pin for 25 on each side, crank end up; the jug on the rails. hidden: the spout beside flag H (the hands and the jug cover the top of flag H).

[adult] **8.** Slide the cup in from the front, tab towards you, until it stops.
scene: the cup sliding onto its plates under the spout, tab to the front, the no-words not-for-drinking symbol (a crossed-out glass) on its front wall; arrow along. hidden: the spout beside flag H (the view is from the front and low, flag H out of frame).

[adult] **Check before you turn:** the full jug stands on both rails, the water is at the fill line, and nothing touches the crank.

[adult] **Stiff?** If a push in step 6 or 8 is stiff, ask a grown-up to do it. Never force it.

[adult] **The stand has two tilts.** 25: the screw goes through the window. 45: the screw clicks into the top seat. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw.

[adult] **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out. **Wipe spills at once: a wet floor is slippery.**

### What to expect (grown-up only; `::: grown-up` block, printed upside down; read it before the tries)
[adult] Model estimates, not a bench test. 25: about {{oracle:t25_min}} to {{oracle:t25_max}} turns a try, spout below flag H. 45: about {{oracle:t45_min}} to {{oracle:t45_max}} turns a try, spout above flag H. 6–8 results are two tries added: about twice these. Arrow 1: no water. If several things are off at once, counts can be 3 to 100+. Look at which tilt needs fewer turns, not at the exact numbers.

words: 6–8: 0 story words (instructions the grown-up reads aloud).

budget: required: alone_8, jug_8, stop_8, build steps 6–8, the child's hands-away line for step 7 (repeated in full), the check line, the two tilts 25 and 45, the stiff-push line (adult alternative for steps 6 and 8), expect (the upside-down What to expect box, moved here from the results page: judgement call). Optional: none. Fullness: measured, see Self-check item 5.

## Page 9 — Try it 1 (grown-up reads aloud; the child does; 9–12 alone)

### Try it 1: which way?
- Four step pictures in a row (42 × 32 mm each), one action each; no characters, hands cut at the wrist only.
[adult] **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

[adult] **9. Try it:** turn the crank 10 times, the way arrow 1 points.
scene: the crank with arrow 1 highlighted, a hand (cut at the wrist) on the knob; "×10". hidden: the cup's inside (seen from the side, so it is not shown full or empty).

[adult] **10.** Let go. Look in the cup. What do you see? Why, do you think? Say it.
scene: an eye and a dotted look-line into the cup; the cup's inside is a "?". hidden: what is in the cup.

[adult] **11.** Guess: what will the way arrow 2 points do? Turn that way until water falls in the cup.
scene: arrow 2 highlighted on the crank; a drop under the spout, with the spout drawn small and flag H out of frame. hidden: the spout beside flag H; how much water.

[adult] **12.** Let go. When the screw stops, empty the cup into the sink or bowl.
scene: the screw still (a "stopped" mark); the cup tipped over the bowl.

[adult] **No water the way arrow 2 points?** Let go, and keep your hands away until the grown-up has finished. A grown-up checks that the screw's mouth touches the two pins for 25, and brings the water to the fill line. **Pausing here?** A grown-up lifts the screw out and empties the jug, the cup, the screw and the sink or bowl. Another day: set up, do steps 1–8, then start at step 13.

::: grown-up
Grown-up: after step 10, ask "What do you notice?" before any hint; let the result surprise them.
:::

words: 6–8: 0 story words.

budget: required: jug_9, stop_9, rotating_9, alone (in full), try_first, Try it 1 (steps 9–12), the no-water row and the pause line after step 12. Optional: none. Fullness: measured, see Self-check item 5.

## Page 10 — Try it 2 and the results card (grown-up reads aloud; the child does; 9–12 alone)

### Try it 2: the screw at 25
- Four step pictures in a row (42 × 32 mm each), one action each; no characters, hands cut at the wrist only.
[adult] **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

[adult] **How to count:** turn the way arrow 2 points, one turn a second. The turn that brings the first water into the cup is turn 1. Not full after 100 turns? Stop and write 100+: that is your result for this tilt, with no more tries at it. **Lost count, or stopped half-way?** Let go, empty the cup, and do that try again. **Tired, or hard to turn?** A grown-up turns slowly and the child counts, or the child turns and a grown-up counts along and watches the cup. Either hand can turn. **The stand moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks the full jug is on both rails.

[adult] **To look at flag H (step 14):** the spout is the lowest point of the screw's top rim: water falls from there. Let go of the crank first. Look from straight in front, never over the screw. On a step? Step down before you crouch.

[adult] **13.** Slide the empty cup in until it stops. Stiff? A grown-up does it.
scene: as step 8, small.

[adult] **14.** Spout above or below the top of flag H? Say it or write it.
scene: an eye in front of the stand, looking from straight in front at flag H and the spout (flag H stands at the spout's depth, so any eye height works); the spout is behind a "?" cloud. hidden: the spout beside flag H.

[adult] **15.** Turn the crank, counting aloud, until water runs over the cup's rim.
scene: arrow 2 on the crank; speech-free count marks "1, 2, 3 …"; the cup seen from the front, its water hidden by the "?" cloud. hidden: how many turns.

[adult] **16.** Let go. Say your number or write it on the card.
scene: a pencil over the empty results card (the card is on the facing page).

[adult] **Do it again:** let go, and wait until the screw stops before you touch the cup. Empty the cup into the sink or bowl. Do steps 13, 15 and 16 again. 6–8: two tries. 9–12: three.


[adult] **Fair test:** use the same cup and the same speed, with water at the fill line each time.

[9-12] **9–12: the middle value.** Put your three counts in order. The one in the middle is the middle value. Example (not from this screw): 31, 38, 33 → 31, **33**, 38.

### My results card (turns)
- An empty table: rows **25** and **45**; columns 1, 2, 3\*, result\*\*, spout. No worked row.
[adult] \* 9–12 only. \*\* 6–8: add tries 1 and 2 (a grown-up can help). 9–12: the middle value. A 100+ try: the result is 100+. Spout: above or below flag H.

[adult] **Stopping here for today?** A grown-up lifts the screw out and empties the jug, the cup, the screw and the sink or bowl. Another day: set up, do steps 1–8, then start at step 17.

words: 6–8: 0 story words. 9–12: the middle-value block.

budget: required: jug_10, stop_10, rotating_10, cup_wait_10, alone (in full), say_or_write, Try it 2 at 25 (steps 13–16), the counting rule with the 100+ stop, the lost-count and tired lines, the flag H look line, the spout, fair test, middle value, the results card (steps 16 and 24 write on it: step 24 is on the facing page), the stop-for-today line before the tilt change. Optional: none. Fullness: measured, see Self-check item 5.

## Page 11 — Change the tilt and Try it 3 (grown-up reads aloud; 9–12 alone)

### Change the tilt to 45 (a grown-up does this)
- Eight step pictures, two rows of four (42 × 28 mm each, steps 17–20 and 21–24; steps 21–24 are smaller copies of steps 13–16 on the facing page), one action each; no characters, hands cut at the wrist only.
[adult] **Everyone lets go of the crank and keeps their hands away until the grown-up says the screw is in place.** Grown-up: take the cup out and empty it into the sink or bowl.

[adult] **17.** Grown-up: with two hands, slide the screw up out of the window, along its length.
scene: two hands (cut at the wrist) slide the screw up along its length, out of the window; crank still; the cup plates empty.

[adult] **18.** Grown-up: rest the screw's mouth against the two pins for 45.
scene: the mouth against the pin for 45 on each side (zoom circle); the tube above, not yet in the top seat.

[adult] **19.** Grown-up: press the screw into the top seat until it clicks.
scene: the tube pressed down into the top seat's two horns; a "click" mark. hidden: the spout beside flag H (the hands cover the top of the screw).

[adult] **20.** Grown-up: bring the water to the fill line: top up, or scoop some out.
scene: zoom circle on the fill line, water level with it; a yoghurt pot beside the bowl.

[adult] **Won't click into the top seat?** Hands away until the screw is back. A grown-up lifts it out, wipes both seats and tries again. Still wrong? Stop; never force it.

### Try it 3: the screw at 45
[adult] **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. A grown-up stays beside the water the whole time. Never leave a child alone with the water. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.

[adult] **Count the same way:** arrow 2, one turn a second; the turn that brings the first water is turn 1; stop at 100 and write 100+. **Lost count, or stopped half-way?** Let go, empty the cup, and do that try again. **Tired, or hard to turn?** A grown-up turns slowly and the child counts, or the child turns and a grown-up counts along. Either hand can turn. **The stand moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks the full jug is on both rails.

[adult] **To look at flag H (step 22):** let go of the crank first. Look from straight in front, never over the screw. On a step? Step down before you crouch.

[adult] **21.** Slide the empty cup in until it stops. Stiff? A grown-up does it.
scene: as step 13.

[adult] **22.** Spout above or below the top of flag H? Say it or write it.
scene: as step 14, at 45; the spout behind a "?" cloud. hidden: the spout beside flag H.

[adult] **23.** Turn the crank, counting aloud, until water runs over the cup's rim.
scene: as step 15, at 45. hidden: how many turns.

[adult] **24.** Let go. Say your number or write it on the card.
scene: as step 16.

[adult] **Do it again:** let go, and wait until the screw stops before you touch the cup. Empty it into the sink or bowl. Do steps 21, 23 and 24 again. 6–8: two tries. 9–12: three.

words: 6–8: 0 story words (the which-tilt line is a question to the child, not story).

budget: required: jug_11, stop_11, rotating_11 (the turning block in full: turning parts, supervision, jug, free hand, Stop), cup_wait_11, tilt_change_11 with the cup emptied first, change the tilt (steps 17–20), the won't-click row, Try it 3 at 45 (steps 21–24, writing on the results card on the facing page), the counting rule with the lost-count and tired lines, the flag H look line. The which-tilt question and "Not sure yet" are on the next page, beside the child's own copy of the numbers. Step pictures 42 × 28 mm (judgement call). Optional: none. Fullness: measured, see Self-check item 5.

## Page 12 — What did you find?, If it doesn't work, Logbook

### What did you find? (grown-up reads to 6–8; 9–12 alone)
[6-8] **Your guess:** A, B or C? Tick it again. What happened?
- Tick row (labels under three small copies of the Guess first! cards): ☐ A 25° for both · ☐ B 45° for both · ☐ C one tilt for each tray.
[6-8] **My results:** 25 = ___ turns, spout ___ flag H. 45 = ___ turns, spout ___ flag H.
[6-8] Fewer turns to fill the cup means **more water in each turn**. Which tilt needed fewer turns: 25, 45 or "Not sure yet"?
[adult] If any try at 25 took as many turns as a try at 45, or more, say "Not sure yet". Not sure is a real answer: try both tilts again another day.
[6-8] **My choice.** Low tray, as high as the cup's rim: I choose ___. High tray, as high as flag H: I choose ___.

### If it doesn't work (adult helper, reading it with the child)
[adult] **No water after 10 turns the way arrow 1 points?** Keep that result. Turn the way arrow 2 points.
[adult] **No water the way arrow 2 points?** Let go, and keep your hands away until the grown-up has finished. A grown-up checks that the screw's mouth touches the two pins for its tilt, and brings the water to the fill line, never above it.
[adult] **The screw rubs, jumps or won't click into the top seat?** Let go; hands away until the screw is back. A grown-up lifts it out, wipes both seats and puts it back. Still wrong? Stop, never force it: ask a grown-up to print a new stand before the next session.
[adult] **The crank slips or won't click on?** Stop; never force it. Ask a grown-up to print a new crank before the next session.
[adult] **Water misses the cup, or the cup won't slide?** Let go. When the screw has stopped, slide the cup in until it stops. If it won't slide, ask a grown-up to print a new cup before the next session.
[adult] **The stand rocks or slides, or moves while you turn?** Let go. Turn slowly round, without pushing sideways. Still moving? A grown-up checks that the full jug is on both rails, then lifts out the screw, then the jug, and finds a flatter place. Then the stand goes in, then the full jug, then the screw. The child stays back until the full jug is on the rails again.
[adult] **The counts at one tilt are very different?** Use one steady turn a second, with water at the fill line. Keep the counts; do all the tries at that tilt again.
[adult] **Water runs down the outside of the screw, not into the cup?** Let go. When it has stopped, a grown-up dries the top rim and the tube's outside with kitchen paper. Turn one steady turn a second.

[adult] **Water on the table or floor?** Stop. A grown-up wipes it up at once: a wet floor is slippery.

### 9–12 Logbook (write or say it; fill it in now, straight after the tries)
[9-12] **What did you see?** ____________
[9-12] **Claim:** For the low tray I choose ___. For the high tray I choose ___.
[9-12] **Evidence:** At 25°: ___ turns, spout ___ flag H. At 45°: ___ turns, spout ___ flag H.
[9-12] **Reasoning:** Why does each tray need its tilt? ____________

words: 6–8: see the `wordcount.py` table (not a comic page: the 60-word cap does not apply; sentences ≤ 12 words).

budget: required: if_it_doesnt_work with the 8 help rows (one per `contract.failure_rows` entry; there are no variants; hands-away clauses from `load_steps`), my results (own spaces for the numbers, used by the which-tilt question, My choice and the Evidence), which tilt needed fewer turns and not_sure (beside the child's own copy of the numbers), my choice, 9–12 Logbook (CER). The guess repeat ("Your guess: A, B or C? Tick it again", LESSONS 21). The What to expect box moved to page 8 (judgement call). Optional: none. Fullness: measured, see Self-check item 5.

## Page 13 — comic part 2 (panels 13–16)

### Panel 13
scene: The courtyard table beside the rain tub. In the plastic washing-up bowl, the stand holds the screw at 25 through the window; the full jug is on the rails; the cup is slid in. Teo turns the crank straight away, the way arrow 1 points (arrow 1 drawn on the crank), his other hand on the bowl's rim. The cup is dry. Ines stands at the table, within reach of the bowl. Coil on the table edge, antennae "?".
fx: "Creak, creak."
- Teo: "Ten turns. No water!"

### Panel 14
scene: Same table. Teo has let go of the crank. Ines, beside the bowl, looks at the children. Pia points at arrow 2 on the crank.
- Ines: "What could we change?"
- Pia: "What if we turn the other way?"

### Panel 15
scene: Pia has turned the way arrow 2 points and has let go; the screw has stopped, and the last drops lie in the cup (small inset: the drops falling, while Pia turned with her other hand on the bowl's rim and Teo stood back). Teo, hands behind his back and his head a hand's length away, looks through the Looker at the still screw. The round close-up is a side cut-away of the tilted screw (judge D, round 1): water held in two or three pockets between the turns of the spiral, outlined and hatched. Ines stands beside the bowl.
fx: "Plip! Plip!"
- Teo: "Water sits in little pockets!"

### Panel 16
scene: Later, same table; the screw now sits at 45 in the top seat, the spout above flag H. Mira's Logbook lies open at the filled results card: small numbers in the 25 row, bigger numbers in the 45 row; spout column: "below" at 25, "above" at 45. Above the card, Mira's old guess "25 for both". Mira holds her rubber over it. Ines stands beside her.
caption: "They count at 25 and at 45, and look at flag H."
- Mira: "My guess was wrong. Rub it out?"
- Ines: "What did it teach you?"

words: 6–8: see the `wordcount.py` table (cap 60).

budget: required: panels 13–16: wrong way (the planned failure, after the reader met it in step 9), the clue and retry, the results card (answer shown from page 13), the rub-out impulse. Optional: fx "Plip! Plip!" (priority 1). Fullness about 75 %.

## Page 14 — comic part 2 (panels 17–20)

### Panel 17
scene: Mira keeps her guess and writes under it in the Logbook: "best for the low tray". Pia and Teo stand beside her, Teo between Pia and Mira, his face in view. Ines stands beside the bowl.
- Mira: "25 fills the cup in fewer turns."
- Mira: "I keep my guess for the low tray."

### Panel 18
scene: At the stand, the screw at 45 in the top seat; nothing turns, nobody's hand is on the crank. Pia points at the spout, above flag H. Teo, in front beside Pia, holds his card C at chest height, his face in view. Ines beside the bowl.
- Pia: "The spout is above flag H!"
- Teo: "It depends on how high the water goes."

### Panel 19
scene: The courtyard table: the bowl and the stand right beside the two seed trays; Ines stands beside the bowl, within reach. The full jug stands on the stand's rails. The screw at 45 in the top seat; Pia turns the crank, her other hand on the bowl's rim; drops fall from the spout into the cup. A straight, level dotted line runs from the spout across to the high tray's edge: the spout is above it. Small inset (Mira's Logbook sketch): the stand at 25, a level dotted line from its spout to the low tray's edge (the spout is above it) and on to the high tray's edge (the spout is below it). Mira and Teo watch, hands away from the screw. Coil has reached the high tray's edge, surprised. No water falls on the trays.
caption: "High tray: 45. Low tray: 25."
- Mira: "Arrow 2 points the way that lifts pockets."
- Pia: "No more mugs!"

### Panel 20
scene: The Hum Room, later. The old wall clock has stopped; its hands do not move. Ines stands at the sink; under the tap, a slow drip falls into a plastic yoghurt pot. Coil sits on the sink's edge and watches the drops, antennae "…". Teo points at the clock.
caption: "In the Hum Room."
- Teo: "The clock stopped!"
- Ines: "Can drips tell the time?"
fx: "Drip… drip."

words: 6–8: see the `wordcount.py` table (cap 60).

budget: required: panels 17–20: keep the guess, the result in the children's words, the high tray at 45 (story_need, `resolution_regex`), Next Pull (drip). Optional: none. Fullness about 75 %.

## Page 15 — Well done + mark the map; The science of the screw

### Well done! (grown-up reads to 6–8; 9–12 alone)
- Picture: Coil, arriving last, points at circle 11 on the map; worked example: a tilted spiral with drops at its top, inside circle 11, and the trail to circle 12 coloured in.
[6-8] Well done! Draw your mark in circle 11 on the map.
[6-8] Colour the trail to circle 12. Tell a grown-up what you found.
[9-12] 9–12: add three words, such as "pockets climb".

### The science of the screw
- Two side-by-side diagrams, both turning the way arrow 2 points: the screw at 25 (big pockets of water; spout below flag H) and at 45 (small pockets; spout above flag H).
[6-8] Water sits in little **pockets**. Turn the screw the way arrow 2 points. It moves the pockets **up**. Follow one pocket as the screw turns: it climbs.
[9-12] The two tilts are 25° and 45° (degrees). In this screw, each pocket holds less water at 45° than at 25°. Water in a pocket lies flat. In a steeper tube, more of it spills back to the pocket below.
[9-12] At 25, each turn lifts more water. At 45, the water goes higher. The best tilt depends on how high the water must go.

### Try this too (optional, 10 min; two bubbles)
[adult] **Try this too, another day (never after Try it 3): first do the set-up and Build it steps 1–8, with the full jug on the rails and the water at the fill line.** A grown-up stays beside the water the whole time. Never leave a child alone with the water. Only the grown-up changes the tilt, with everyone's hands away. **The crank and the screw turn.** Keep fingers, hair, sleeves and strings away from the screw, its seats, the window and the open end. Turn only with the crank, slowly. **Never turn the crank without the full jug on the rails.** Keep your other hand on the edge of the sink or bowl, away from the jug and the screw. **Stop if** the screw, stand, crank or cup cracks or comes loose, the jug slips or tips, or the bowl leaks or slides: let go of the crank and tell a grown-up. The grown-up lifts the screw out, then the jug, and lets the water out.
- Pia's bubble (6–8, a real choice):
[6-8] Your choice: 25 or 45. Turn slowly: one turn every two seconds. Guess first: more turns, fewer, or the same as on your card? Count as before and compare.
- Mira's bubble (9–12):
[9-12] Choose one thing to change, such as how fast you turn, and name it. The water stays at the fill line, and only a grown-up moves the screw. Keep everything else the same. Guess first. Count as before: from the first water until it runs over the rim.

### Show someone
[6-8] Show someone your screw, dry, or with a grown-up beside the water. Ask them to guess the tilt for the high tray first.
[9-12] 9–12: explain to them why there are two answers.

words: 6–8: see the `wordcount.py` table (sentences ≤ 12 words).

budget: required: mark_map (circle 11, trail to 12, worked example), science (contract `science_statements`, verbatim: why_pockets for 6–8; why_smaller and why_depends for 9–12), Try this too (two bubbles, one a real 6–8 choice, one where the 9–12 child names the variable), show_someone. Try this too also holds one [adult] block with the turning, jug, supervision and Stop lines in full (2C rows: procedure 9, safety 4). Optional: none. Fullness: not measured; estimate about 95 % with the new block (the 6–8 and 9–12 text lines are short).

## Page 16 — Screws in everyday life + Finish the screw

### Screws that lift, in everyday life (grown-up reads to 6–8; 9–12 alone)
- Tile 1 picture: a big wooden screw turned by hand at a riverbank, water going up to a field; the grown-up who turns it stands on the dry bank, drawn as a filled neutral silhouette (no stick figure); no child near the water's edge.
[6-8] Long ago, farmers turned big screws to lift river water to fields.
- Tile 2 picture: giant screws in a long concrete channel at a water works.
[6-8] Some water works use giant screws to lift dirty water. A motor turns them.
- Tile 3 picture: a farm machine: a long closed tube with a screw inside, grain going up into a tall bin; nobody beside the machine.
[6-8] On farms, a screw in a tube lifts grain into bins.
- Tile 4 (fx-r5-FL-5-1, judge D: the row is filled) picture: a chocolate fountain on a table, its centre tube cut open to show the screw inside lifting the chocolate, which runs down over the tiers; no people, no water.
[6-8] A party fountain has a screw. It lifts the chocolate up.

### Finish the screw (activity F, `design/PAGE12_ROTATION.md` week 11)
scene: The courtyard. A garden water butt with its lid on; Ines stands beside it. Below its tap, a plastic washing-up bowl with water. A big screw stands at a tilt from the bowl up to a raised garden bed: its tube is drawn, but only the bottom two turns of the spiral are drawn; the rest is a dashed guide up the tube. Teo holds a pencil; Coil sits on the water butt's lid. Line art, nothing coloured.
[6-8] Draw the missing turns of the spiral.
[6-8] Draw drops at the top.
[9-12] 9–12: write the tilt you drew next to the tube, 25 or 45.

words: 6–8: see the `wordcount.py` table (sentences ≤ 12 words).

budget: required: three everyday-life tiles, activity F (finish the screw), its story scene. Optional: tile 4 (priority 1). Fullness about 80 %.

## Self-check

1. **Story need.** Page 14, panel 19 caption (2C fix): "At 45, the spout is above the high tray. At 25, above the low tray." The trays stand on the same table as the bowl, their edges level with the cup's rim and with flag H (22 and 50 mm above the water, `cad/oracle.json`), and the panel shows it with level dotted lines; the drops fall into the cup, as they can. It rests on the child's two results (panels 16–18): 25 needs fewer turns but its spout is below flag H, which is as high as the high tray's edge (set up on page 5, panel 7); 45 needs more turns but its spout is above flag H. If 25's spout had passed flag H, the children would use 25 for both trays; if 45 had needed fewer turns, 45 for both. The ending only works with this result.
2. **Answer leak before page 13** (16 pages). The checker (`scratch/FL-5/s2b2-r5-FL-5/check16.py`, the 2B checker with the 16-page numbers; contract regexes over pages 1–12 outside the adult pages and the upside-down box, scene lines included) finds no answer token and no mechanism token.
   - Cover: the screw is held above the bowl, in no seat; no water in the cup.
   - Panels 1–5: no printed part, or separate unbuilt parts. Panels 6–9: the screw is out of its seats (held, or lying on the table).
   - Panels 10–12 and the Guess first! cards: screw icons stand beside the trays, never touching them; no water is drawn.
   - Steps 6, 7, 8, 11, 14, 15, 19, 22, 23: the top of the screw and flag H are covered by hands, the jug, a "?" cloud or the frame; the cup's inside is a "?".
   - The results card is empty, with no worked row. The middle-value example is "not from this screw". Expected counts are only in the upside-down What to expect box (page 8, grown-up only; the contract lets instruction pages show it).
   - Wording: "If any try at 25 took as many turns…" was written to avoid the token "25 needed"; Ines's "hands behind her back" replaced "pockets" in a scene line.
3. **Guesses.** Mira, panel 10: "My guess: 25 for both trays. It is the smaller number." (card A, wrong). Pia, panel 11: "My guess: 45 for both trays. It points higher up." (card B, wrong). Teo, panel 12: "My guess: one tilt for each tray. Two trays, two tilts." (card C, right; no mechanism). Compared: first by the reader (page 12, "Your guess: A, B or C? Tick it again. What happened?"), then in the story: Mira's rub-out and keep (panels 16–17), Pia's 45 line (panel 18, agrees with her guess: 45 reaches high), Teo with his card C (panel 18). The mechanism is first said by Teo in panel 15, just after he sees the water in the tube.
4. **Words** (`$P tools/wordcount.py content/FL-5/script.md`, after the 16-page re-layout): WORDCOUNT OK.

   | page | 6–8 | 9–12 | adult |
   |---|---|---|---|
   | 1 | 12 | 0 | 42 |
   | 2 | 0 | 0 | 416 |
   | 3 | 0 | 0 | 777 |
   | 4 | 60 | 0 | 0 |
   | 5 | 58 | 0 | 0 |
   | 6 | 57 | 16 | 7 |
   | 7 | 0 | 0 | 178 |
   | 8 | 0 | 0 | 302 |
   | 9 | 0 | 0 | 239 |
   | 10 | 0 | 31 | 449 |
   | 11 | 0 | 0 | 429 |
   | 12 | 67 | 37 | 303 |
   | 13 | 48 | 0 | 0 |
   | 14 | 58 | 0 | 0 |
   | 15 | 74 | 104 | 157 |
   | 16 | 74 | 14 | 0 |

   WARN only: pages 2 and 3 are over the 300-word planning figure (the fit is decided in mm). Comic pages 4–6 and 13–14 are at or under 60. Page 12 is not a comic page; its 67 words for 6–8 include the which-tilt question, moved there beside the child's own copy of the numbers.
5. **Budget, after the 16-page re-layout** (s2b2-r5-FL-5). Pages 2, 3 and 7–12 measured with `tools/page_skeleton.py` (`scratch/FL-5/s2b2-r5-FL-5/skel.md`, built from this script by `mkskel2.py` there, the same builder rules as the 2C `mkskel.py`; full text, 11 pt, line height ≥ 1.35; step pictures 42 × 40 mm on pages 7–8, 42 × 32 mm on pages 9–10, 42 × 28 mm on page 11):

   | page | used mm of 267 | free mm | fits (the stop) | 10 % target (240.3 mm) |
   |---|---|---|---|---|
   | 2 | 260.4 | 6.6 | yes | missed by 20.1 mm |
   | 3 | 259.1 | 7.9 | yes | missed by 18.8 mm |
   | 7 | 225.6 | 41.4 | yes | met |
   | 8 | 234.8 | 32.2 | yes | met |
   | 9 | 136.2 | 130.8 | yes | met |
   | 10 | 260.8 | 6.2 | yes | missed by 20.5 mm |
   | 11 | 262.0 | 5.0 | yes | missed by 21.7 mm |
   | 12 | 217.8 | 49.2 | yes | met |

   SKELETON OK on every measured page. No safety line was dropped, shortened or weakened, and no type was made smaller. Pages 10 and 11 are the first to overflow in a longer translation; page 9 has the most room. Estimates for pages not measured: 1 about 70 %, 4–6 and 13–14 about 75–85 %, 15 about 95 %, 16 about 80 %. Optional blocks in the order they would be cut: page 16 tile 4; page 4 fx "Splish!"; page 13 fx "Plip! Plip!"; page 1 POE icons. No required or safety line is optional.
6. **Judge tensions.** D vs E: before page 13 every picture shows the action and its start; the spout beside flag H, the cup's water and every count are hidden (hands, jug, "?" cloud), and the scene lines say so. H vs R: one plain recall sentence, Mira's "Fair test: change one thing each time." (panel 8); the link-back prompt is only in the adult text. K vs N: the counts and the spout positions are only in the upside-down What to expect box, as ranges with `{{oracle:…}}` numbers; the steps and What did you find? ask open questions.
7. **No back and forth** (16 pages; facing pages 6–7, 8–9, 10–11, 12–13, 14–15). Page numbers printed: page 1 "Grown-up: page 2 first" (forward); page 2 "Essential: up to page 15", "Another day: page 16", "(map and page 16)" (forward). No other page number is printed; step numbers are only those on the same page (page 7 "steps 1 to 5 and step 7", forward to page 8; page 8 "step 6 or 8", "step 7"; page 10 "step 14", "steps 13, 15 and 16"; page 11 "step 22", "steps 21, 23 and 24"). `tools/check_pointers.py FL-5 --story content/FL-5/script.md`: OK.
   - Steps 1–5 (page 7): supervision and "never leave a child alone" and the child's hands-away line at the top; the Stop line (parts named, what the grown-up then does) and the spill line under the grid; every drawing on the page. Water for the top-up comes from the tap or the yoghurt pot, never from the jug behind the kerb.
   - Steps 6–8 (page 8): supervision and the child's hands-away line again, in full; the check line, the stiff-push line, the two tilts with the jug and free-hand lines, and the Stop and spill lines, all on the page. The upside-down What to expect box is at the foot, for the grown-up before the tries.
   - Steps 9–12 (page 9): the turning-parts, supervision, jug, free-hand and Stop lines in full at the top; the no-water row and the pause line after step 12.
   - Steps 13–16 (page 10): the same turning block in full (page 10 does not face page 9); the counting rule, the 100+ stop, the lost-count and tired lines and the wait-before-the-cup line; the flag H look line; the results card, on the same page, and the stop-for-today line after it, before the tilt change.
   - Steps 17–24 (page 11): "Everyone lets go…" and emptying the cup above step 17; the won't-click row under step 20; the turning block in full again above Try it 3; the counting rule with the lost-count and tired lines; the flag H look line. Step 24 writes on the results card on the facing page 10: one card for both tilts, in view from steps 16 and 24.
   - Page 12: the guess is repeated with a tick row; "My results" gives the page its own spaces for the two results and the spouts, and the which-tilt question and "Not sure yet" sit right under them; My choice and the 9–12 Evidence use the same spaces; the help rows are on the page. The only numbers the child brings to page 12 are the two results just written on the card (brief: a page that uses the child's numbers has its own spaces for them).
   - Page 15: Try this too carries its own turning, supervision, jug, free-hand and Stop lines, and says when it is done (straight after Try it 3, before clean-up).
8. **The time cap holds in the script** (orchestrator: the session cap is a wall). The adult text on page 3 sets the rule, and the child pages carry the part the child does:
   - A try that reaches 100 turns ends the tries at that tilt (result 100+; page 3, page 10 "How to count", page 10 card note). The "Not sure yet" rule compares single tries, so it still works with fewer tries.
   - Clock checkpoints, from the start of set-up, using the spec's own minutes (spec §7). 6–8: Try it 3 starts by minute 27 or the rest moves to another day; no new try after minute 30; a 100-turn try with its cup and flag takes at most about 2.5 min, so the tries end by about 32.5; results and story 5 min, map 3 min only if the tries ended by minute 32, clean-up 5: at most 45 (32 + 5 + 3 + 5) or 42.5 (map moved). 9–12: Try it 3 by minute 30 (three 100-turn tries end by about 37); no new try after 38; results and CER 6 + second story and science 8 + clean-up 5 = 19, plus the map 3 only if the tries ended by minute 38: at most 60 (38 + 19 + 3), or 59.5 (40.5 + 19, map moved).
   - What moves to another day: the map mark first, then (only if Try it 3 cannot start in time) the second half from the tilt change. What the child learns (both tilts, the comparison, the story return and the science) is never skipped.
   - Not covered: a session whose first half (story, build, Try it 1) runs far over its 19 minutes; the minute-27/30 checkpoint then moves the second half to another day. These are estimates, not timed.

### Judgement calls
- Judgement call: a try that reaches 100 turns ends the tries at that tilt (its result is 100+), and the Grown-up check sets minute checkpoints, because the session cap is a wall and three 100-turn tries at 45 could push a session over it; the comparison is still sound, since a 100+ count is above every modelled 25 count (at most 52) and the "Not sure yet" rule compares single tries.
- Judgement call: when the tries end late, the map mark moves to the next day and, if Try it 3 cannot start in time, the second half moves to another day from the tilt change, because the cap holds and the child still does both tilts, the comparison and the story; nothing the child learns is skipped.
- Judgement call: the Explorer's Question is two sentences, "Can a turning spiral lift water uphill? Is there one best tilt?" (contract, premise), because the 6–8 child hears it and the one-sentence form had 13 words (cap 12).
- Judgement call: the science statement why_pockets is two sentences, "Water sits in little pockets. The turning screw moves the pockets up." (contract), for the same 12-word cap; the meaning and its truth table are unchanged.
- Judgement call: the session-day set-up paragraph runs on over the page break (its first two sentences end page 2), because one text over two pages may break mid-block (brief) and this balances the adult pages (234.3 and 243.2 mm) for longer translations.
- (2B, withdrawn by the 2C fix) the 14-page plan's pointer from the Try it page to the help rows: the rows the step pages meet are on those pages; the full table is on the results page (page 12 of 16).

### Contract changes (stage 2B)
- `explorers_question`: two sentences (judgement call above); `content/FL-5/premise.md` updated to match.
- `science_statements.why_pockets` (and its `model_checks` text): two sentences (judgement call above).
- `home.nice` coloured pencils: "map and page 12" → "map and page 14" (page 14 holds the activity in a 14-page booklet).
- `science_statements.why_pockets` again (2C): "Water sits in little pockets. Turned the way arrow 2 points, the screw moves the pockets up." (and its `model_checks` text).

- Contract (2C): `required_lines.pause_point` regex now "Pause? After Try it 1 (lift the screw out; empty the jug, the cup, the screw and the sink or bowl first)"; `small_parts` regex "Every whole part is longer than 30 mm; …" (true by `cad/parts.json`: shortest longest side 38 mm, the crank); `not_sure` moved to page 9 and `page_plan` 9/10 to match; `home.needed` + a yoghurt pot; `home.nice` + a clock or timer, + a wide, steady step; `failure_rows` no_water and rocks recoveries (hands away; order stand, full jug, screw; no air claim); `glossary` + "the top seat's two horns", and the "pot" exception for the yoghurt pot; `load_steps` renumbered (jug steps 3–4, screw step 7) + one entry for the top-up; `model_checks` texts for why_pockets and the no-water row. No part, count or printed size changes.

### Stage 2C fixes (s2cfix-r5-FL-5, 2026-12-03)
Every row of `judges/logs/FL-5/script_review_procedure.md` and `script_review_safety.md` is answered in `judges/logs/FL-5/script_review_fixes.md`.
- Judgement call: the story's seed trays move from the paving onto the courtyard table, beside the bowl, with the high tray on a 3 cm plank lying flat (no bricks), because only then can their edges really be level with the cup's rim and flag H (22 and 50 mm above the water, `cad/oracle.json`), and the bricks' height hazard goes with them; panel 19 shows the result with level lines and the drops fall into the cup, never onto the soil.
- Judgement call: the yoghurt pot moves into the Needed row (to top up or scoop out a little water), and the glossary's "pot" exception names it, because the full jug is the stand's ballast (0.10–0.13 N tips the stand without it, `cad/oracle.json`) and must never come off the rails to pour; the jug now pours first (step 2), and the old check step 8 becomes the line "Before you turn", so the steps after page 7 keep their numbers.
- Judgement call: the which-tilt question and the "Not sure yet" rule move from page 10 to page 9, under the results card, and page 10 gets its own "My results" spaces, because the comparison then sits beside the numbers it uses; the brief's own design (a page that uses the child's numbers has its own spaces) still makes page 10 the place where the 9–12 child copies the two results once.
- Judgement call: every safety line the reviewers asked for is repeated in full on pages 7, 8, 9 and 13 even where the facing page holds it, because a 16-page plan from the ladder would change which pages face; pages 7, 8 and 9 then do not fit, which is reported, not trimmed.

### 16-page re-layout (s2b2-r5-FL-5, 2026-12-03)
The ladder moved one step up (16 pages: adult 2–3, comic part 1 4–6, instructions 7–12, comic part 2 13–14, map and science 15, last page 16). Moved: Build steps 1–5 → page 7, steps 6–8 → page 8; Try it 1 → page 9; Try it 2 and the results card → page 10; the tilt change and Try it 3 → page 11; What did you find?, the help rows and the Logbook → page 12; comic part 2 → 13–14; Well done, science and Try this too → 15; everyday life and activity F → 16. Every page number in the script and `contract.json` follows. Stage 2A words folded in (orchestrator): the pins for 25 and for 45 in place of "the two stops" (steps 7 and 18, test fit, no-water rows); the kerb in front of the jug (page 3, step 4 picture); the cup's not-for-drinking symbol (page 3, step 8 picture); steps 14 and 22 pictured from straight in front, not at eye level.
- Judgement call: the results card sits on page 10 with Try it 2, and the tilt change and Try it 3 on the facing page 11, because one card must be in view from steps 16 and 24 and the tilt change must come between them; Try it 2, the card, the tilt change and Try it 3 with every safety block in full measured about 16 mm more than one spread, so two things moved off the spread (next two lines).
- Judgement call: the which-tilt question and "Not sure yet" move from under the card to page 12, right under the child's own "My results" spaces, because the comparison still sits beside the numbers it compares (2C procedure row 7) and it is read after Try it 3, in order.
- Judgement call: the upside-down What to expect box moves from the results page to the foot of page 8, read by the grown-up before the tries, because page 12 needed its room for the which-tilt question; it is grown-up only and upside down, which the contract allows on any instruction page.
- Judgement call: the eight step pictures on page 11 are 42 × 28 mm instead of 42 × 32 mm (steps 21–24 repeat the pictures of steps 13–16 on the facing page), because that keeps the full turning, supervision, jug, free-hand and Stop block on page 11 for a family that prints single-sided; no type is smaller and no line is cut.
- Judgement call: the "Stopping here for today?" line moves from the top of the tilt change to the end of page 10, straight after the card, because that is the moment it describes (after Try it 2, before the tilt change) and it frees room on page 11.
- Judgement call: "the two stops" becomes "the two pins for 25" or "the two pins for 45" (never "25 pins", which reads as a count), following stage 2A's parts (`cad/print_notes.md`: a 25-degree pin and a 45-degree pin each side).
