---
exp_id: OP-2
title: "Infinite Patterns"
stage: 2B story script (s2b-r5-OP-2, 2026-12-03); 2C fixes (s2cfix-r5-OP-2, 2026-12-03)
reading_scope: all-read-aloud
panels: 20   # 12 before the instructions (pages 4-6), 8 after (pages 11-12)
source: experiments/OP-2/contract.json, spec.md, premise.md, expected.md
placeholders: "{{oracle:count_90}}, {{oracle:count_60}}, {{oracle:count_45}} (arrows seen from the eye position, the real one too; oracle seen_from_eye) from cad/oracle.json; {{plates_220}} from dist/print/OP-2/HOW_TO_PRINT.md. The eye position (oracle eye_position: one eye just above the mirror tops, about 2 cm past their far ends, 95 mm above the paper, 110 mm from the corner), the arrow spot (oracle arrow_spot: on the middle line, halfway from the stand's round edge to the mirrors' far ends, 65 mm from the corner at every slot), the foil piece (10 × 12 cm) and the 30 cm view (only the real arrow) are from the final 2A oracle (mirror 90 × 80 × 2 mm); {{oracle:eye_height_cm}}, {{oracle:eye_from_corner_cm}}, {{oracle:arrow_spot_45}} are oracle keys; print time and grams (about 1.4 h, 45 g) are the CAD model estimate (oracle.json 44.9 g, 1.41 h). Stage 3 fills and checks every one."
---

# OP-2 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:` and notes are not counted. One word per idea (contract `glossary`): arrow, the real arrow, arrows you see, mirror, stand, slot, foil, angle. The child's drawing for the test is always "arrow"; Signora Rosa's drawing is always "candle"; the printed plates are always "mirror".

Held on every panel: Signora Ines or Signora Rosa is within reach of the children. Every mirror the children handle is a printed mirror wrapped in foil; the only glass mirrors drawn are the lift's walls, fixed in place, which nobody touches. The candles are only drawn on paper: no real candle and no flame is drawn anywhere. The printer is shown only on page 5, with the children away from it. No words are drawn into the art; the stand's slot labels are A, 90, 60 and 45 (numbers and a letter only). Before page 11, no picture shows how many arrows (or Teos, or candles) a pair of mirrors makes: the copies are hidden by a hand, a shoulder, the panel edge, the back of a mirror or a "?".

## Page 1 — cover

Blocks:
- Title (big): **Infinite Patterns**
- Cover picture (no text in it): the stairwell window seat in daylight. The stand stands on a sheet of paper with both foil-wrapped mirrors in it, seen from behind: the taped backs face the reader, so nothing between the mirrors shows. Teo, Pia and Mira lean in to look down into the mirrors from the far side; Signora Ines stands beside them. Coil, antennae "?", on the window seat. Hidden: every arrow and every copy (the mirrors' backs face the reader). Alt text: "Two foil mirrors stand in a printed stand on a sheet of paper. Three children look down into them. Signora Ines stands beside them."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] What changes how many copies two mirrors can make?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 1 · 40 min (6–8), 50 min (9–12) · Print about 1.4 h, 45 g (model estimate) · Builds on: light goes in straight lines · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

budget: required: title, cover (no pattern shown), explorers_question, facts strip, POE icons. Optional: none. Fullness about 70 %.

## Page 2 — What you need + Grown-up check (grown-up reads aloud; adult helper)

Blocks (pictures with labels, then the Grown-up check for the adult helper):
- **Who's who** strip (labels, a small face for each): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour.
- Part tiles (from `cad/parts.json`, contract `parts`): ×1 stand (slot labels A, 90, 60, 45 shown) · ×2 mirror.

[adult] **Printed: 3 parts,** 1 stand (size M) and 2 mirrors (one size). Stand L has wider slots, for a mirror that is tight (test fit below).
[adult] **Needed:** aluminium foil: 5 pieces, each about 10 × 12 cm (2 to wrap the mirrors, 2 spare, 1 for the test fit) · tape: about 16 short strips (8 to wrap, more for a re-wrap) · paper: 2 sheets, A4 or similar (one to draw on, one to fold and rub the foil flat), and a scrap for a strip if a slot is loose · markers: 1 dark marker (for the arrow).
[adult] **Nice to have:** pencils (write, or say it) · journey map, A3 or 2 × A4 (mark circle 14) · coloured pencils or markers (map and page 14) · yoghurt pots (keep the parts) · a smartphone with torch and camera (a photo of your pattern).

### Grown-up check (`::: grown-up`, 11 pt, line-height ≥ 1.35; it runs on over page 3 without a break)

[adult] **Plan.** Essential: up to page 13. Another day: Try this too and page 14. Pause? After the count at 90 (step 16): leave the stand on the paper, out of reach of children under 3 (bin any broken bit at once), and go on at step 17. Moved or knocked? Holding the stand, slide the paper so the arrow sits in the middle again. **Times:** printing about 1.4 h, 45 g (model estimates), a day ahead; test fit 2 min; foil and tape 4 min; set-up 2 min; session 40 min (6–8) or 50 min (9–12); clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/OP-2/`. Bed 220 mm or more: `bed_220mm/`, {{plates_220}} plate. A1 mini: `bed_180mm/`. Print the mirrors on a smooth plate if you have one. **Clear the prints:** peel off any brim or loose strings with your fingers only, no blade.
[adult] **Test fit (2 min), right after printing,** so a reprint is done before session day. Push one mirror into slot A. Push the other mirror into slot 90, then 60, then 45. Each time it must slide in with a gentle push, reach the end of the slot and stand up straight on its own. Leans or wobbles: fold a strip of paper into the slot. Tight: never force, cut or sand it; print the stand L (`fit_variants.3mf`). A new part is printed before the next session, never during it.
[adult] **No glass mirrors:** the mirrors are printed and wrapped in kitchen foil. **Foil (3 min), the day before:** tear 5 pieces of foil, each about 10 × 12 cm. Tear about 16 short strips of tape and stick them to the table edge. The roll's cutting edge and any scissors stay with you (9–12: child-safe scissors only, with you there), and so do the tape dispenser's teeth.

budget: required: whoswho, bom (part tiles), needed_row, nice_row, essential_optional, pause_point, printer_adult, printer_away, print_pack, clear_prints, test_fit (every slot, fit_variants.3mf), no_force, reprint_before_next, no_glass, sharp_tools; adult_prep print, clear_prints, test_fit, foil, must_do_extra, pause_point. Optional: none on this page ("Words you may need" runs on at the top of page 3, in reading order). Measured with grey boxes: see the Self-check table (page 2).

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Test fit with foil (1 min):** fold the fifth piece of foil over the long edge of a mirror and push that edge into slot 45. It must still slide in. Tight: never force it; print the stand L now, before the session.
[adult] **Words you may need:** the slot numbers are the angle between the two mirrors, in degrees. The real arrow is the one the child draws on the paper; every other arrow is seen in the mirrors.
[adult] **Session day, set-up (2 min).** Use a flat, steady table in good light, near a window or under a room light. Put out the stand, the two mirrors, the foil pieces, the tape strips, two sheets of paper and a dark marker. The built stand tips over at a light push: whoever moves a mirror or the paper holds the stand still with the other hand, or you hold it.
[adult] **Check before every session:** the thin walls between the slots of the stand, and the corners of each mirror. A broken bit: bin it straight away. **Stop if** the stand or a mirror cracks, or a wall between the slots breaks: put the parts away and print a new part before the next session.
[adult] **Stay with the child for the whole session.** **You do:** print, test the fit, tear the foil and the tape strips, hold the foil or fold a corner if asked, push in a mirror that is stiff but goes in (never force it), hold the stand if asked, and stay. **The child does:** guesses, wraps and tapes the foil, puts the mirrors in the slots, holds the stand while moving a mirror, draws, looks, counts, and says or writes the results (or says them while you write).
[adult] **Foil and tape.** Fold every foil edge onto the back of the mirror and tape it down, so no edge sticks out. Foil and tape never go in the mouth. Put only drawings on paper between the mirrors: no beads, coins, marbles or other small things.
[adult] **Younger children in the house (under 3):** bin any broken bit at once, such as a snapped wall from between the slots or a mirror corner, and keep the parts, the tape and the foil scraps out of their reach. Every whole part is bigger than 30 mm; there are no small parts.
[adult] **In the story,** Teo rides the lift with a grown-up, Signora Rosa, and the printer runs with the children away from it; the lift's mirrors are glass and fixed to the wall: look, don't touch, and at home never use a glass mirror, only the foil mirrors; the children sit by the stairwell window only with the window closed, never stand on the window seat and never play on the stairs; the candles are only drawn on paper: never use a real candle or flame near the mirrors or the paper.
[adult] **What to expect (for you only).** Model estimates, not a bench test. With flat foil, slot 90 shows {{oracle:count_90}} arrows, 60 shows {{oracle:count_60}} and 45 shows {{oracle:count_45}}, the real one too, with one eye shut and the open eye just above the mirror tops (about 1 cm over them, {{oracle:eye_height_cm}} cm above the paper), about 2 cm past their far ends; from 30 cm above, only the real arrow shows. With dull foil, 45 may show one fewer. The first look is usually wobbly and blurry, about 3 to 5 arrows: that is planned, and the fix is in the box on page 8. Signora Rosa's card needs the slot that shows 6.
[adult] **Clean-up (3 min), straight after the session:** take the mirrors out of the stand. Keep the printed parts together, with their foil on, in a yoghurt pot or bag out of reach of children under 3; page 14 uses them again. Recycle clean foil scraps and paper; broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child build and test; don't take over, and step in at once for safety. At the guess: "Which slot? Why do you think so?" Let the first look surprise them, then give the smallest hint first: "What does the foil look like close up?" After the counts: "What made you keep or change your guess?" Let the child explain first, before you read page 13 together. Link back: "How does light travel from a thing into your eye?" Next day: "Where else have you seen two mirrors?"

budget: required: session_setup, supervision, you_do, child_does, foil_edges, mouth, inspect, bin_broken, stop_condition, under3, small_parts, story_hazards (lift, printer, candle), clean_up, keep_parts, ask_dont_tell (five prompts: do not take over; the guess; surprise then smallest hint; explain first; link back and next-day recall), explain_first, link_back; GUIDANCE §7.3 test objects (only drawings between the mirrors); adult_prep setup, clean_up, keep_parts; what to expect (ranges, oracle placeholders). Optional (priority 1, cut first): "Words you may need" (it carries on from page 2). Measured with grey boxes: see the Self-check table (page 3).

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: Inside the building's lift, going down. Two mirror walls (the lift's own, fixed in place) meet in a corner behind Teo. Teo waves at them, grinning, in his coral-red boots; Signora Rosa stands right beside him, holding a folded sheet of paper and the lift's hand rail. In the mirrors, two Teo copies wave back; Rosa's shoulder hides the corner itself, so nobody can count the copies. hidden: the mirror corner and how many Teos it makes.
caption: "Teo rides down in the lift with Signora Rosa."
- Teo: "Look! More Teos wave back!"

### Panel 2
scene: The same lift. Rosa unfolds her paper and shows Teo: one candle drawn in marker, alone in the middle of the page. Teo looks at it through the Looker. hidden: the mirror corner (behind them, out of the panel).
- Rosa: "My grandson Luca turns 6 on Sunday."
- Rosa: "I drew one candle for his card."

### Panel 3
scene: Close on Rosa, the paper in her hand. Above her head, a thought bubble shows a birthday card with a ring of candle outlines, all drawn as empty dashed outlines with a "?" in the middle (a wish, not a result). Teo looks from the paper to the mirror wall. hidden: no mirror copy of the candle is drawn.
- Rosa: "But I want 6 candles in a ring."

### Panel 4
scene: The lift doors open on the basement corridor; a door with a printer sign (a symbol, no words) is ahead. Teo and Rosa step out together, Teo holding Rosa's hand and pointing back at the mirror corner; Rosa has her paper in the other hand. hidden: the mirror corner (seen edge-on, no reflections drawn).
- Teo: "Can two mirrors make the other candles?"
- Rosa: "Let's ask in the Hum Room!"

budget: required: panels 1–4, setups luca_six ("Luca turns 6"), one_candle ("one candle"), six_candles ("6 candles in a ring"); Teo and Signora Rosa named. Optional: none. Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The Hum Room. Mira (Logbook under her arm) and Pia (pencil in a pocket) look up from the table. Signora Ines stands by the table. Coil sits in the plant pot by the window, antennae "!". Teo runs in, arms wide; Rosa comes in behind him with her paper. The printer is in the far corner, off. hidden: no mirrors in this panel.
caption: "The Hum Room: Signora Ines and Coil the snail."
- Teo: "Mira! Pia! Mirrors made more Teos!"

### Panel 6
scene: The same table. Rosa lays her candle paper on the table. Pia cheers, remembering; a dashed light ray runs from Rosa's candle drawing on the table to Pia's eye. Behind her stands the box camera with a tiny hole she built before. Mira opens her Logbook. (fx-r5-OP-2-1: no lamp, D5, H61) Ines leans on the table, listening, one hand on the table edge. hidden: no mirrors in this panel.
- Pia: "I remember!"
caption: "Light goes in straight lines, from a thing into your eye."
- Mira: "How do mirrors make more?"

### Panel 7
scene: The printer has stopped, in the far corner, and the children stand back at the table. Ines brings over the new prints: one stand with four slots and two plain flat mirrors (grey plastic, no foil yet). Teo reaches for a mirror with both hands, then stops himself, hands up, and looks at Mira and Pia. hidden: no foil on the mirrors yet; nothing is in the slots.
caption: "Ines printed a stand and two mirrors."
- Teo: "Wait! Guess-then-Go!"

### Panel 8
scene: The table. Ines holds up a piece of kitchen foil and points at the stand's slot labels A, 90, 60 and 45. Mira draws one arrow, about 2 cm long, on a fresh sheet of paper. Pia and Teo watch. Rosa's candle paper lies to one side. hidden: the mirrors lie flat, so nothing is copied.
- Ines: "Foil, never glass!"
- Ines: "90, 60, 45: how wide the mirrors open."
- Mira: "First, test with an arrow!"

budget: required: panels 5–8, recall (Pia, panel 6, caption), setup slots ("90, 60 or 45"), every person named by panel 8 (Teo, Rosa, Luca, Ines, Mira, Pia, Coil in a caption), the growth-stage beat (panel 7: Teo stops himself and asks for Guess-then-Go), printing with the children away. Optional: Coil's "!" antennae (priority 1; his name stays). Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: The table. The stand sits empty beside Mira's arrow paper; both mirrors lie flat beside it. Ines stands at the table, hands in her coverall pockets. Mira holds up her guess card: a wide V drawn with an open angle, marked "90". hidden: nothing is in the slots; no copies are drawn.
- Ines: "Which slot will show the most arrows?"
- Mira: "My guess: 90. It's the biggest number."

### Panel 10
scene: Pia holds up her guess card: three Vs (wide, middle, narrow) with "=" signs between them. The mirrors still lie flat on the table. Ines is at the table. hidden: no copies are drawn on any card.
- Pia: "My guess: they're all the same."
- Pia: "It's two mirrors every time."

### Panel 11
scene: Teo holds up his own drawing: a narrow, pointy V marked "45", with a big "!" beside it. Mira and Pia look at it. Ines is at the table. hidden: no copies are drawn on the card or the table.
- Teo: "My guess: 45. It's the pointiest!"

### Panel 12
scene: The three children tap fists in the middle, between them. The stand is still empty and the mirrors lie flat. Ines and Rosa stand by the table. Coil, antennae "…". hidden: no mirror is in a slot; no result.
fx: "Tap!"
- Teo: "Go!"
caption: "Your turn! Guess first, then build."

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Which slot will show the most arrows? Point to A, B or C.
[6-8] Say it or write it.
- Choice cards (contract `choice_sets`: guess-90.svg, guess-same.svg, guess-45.svg; the options differ by shape): **A** "90": one wide V of two mirror lines, ringed. **B** "all the same": three Vs, wide, middle and narrow, with "=" between them. **C** "45": one narrow V, ringed. No card shows an arrow or a copy, only the empty V.
[9-12] 9–12: "My guess: slot ___ shows the most arrows, because ___." Say it or write it.
- Under the box, small: "The steps start on the next page."

budget: required: panels 9–12, the three guesses (contract regexes, each "My guess: …" with a surface reason, each card held by its guesser), guess_first, hand-off. Optional: none. Fullness about 80 %.

## Page 7 — Build it (grown-up reads aloud; the child does the steps with the pictures)

[adult] A grown-up stays with you. Work on a flat, steady table. Fold every foil edge onto the back and tape it down. Foil and tape never go in the mouth. Fiddly or stiff? A grown-up holds the foil, folds a corner, or pushes the mirror in. Never force it.

Parts strip (×N, contract names): ×1 stand · ×2 mirror · 2 pieces of foil · 8 strips of tape · 1 sheet of paper · dark marker.

[adult] **The stand has four slots.** One mirror always stays in slot A. The other mirror goes in slot 90, 60 or 45.

[adult] **1.** Lay a piece of foil on the table, shiny side down.
[adult] **2.** Put a mirror on the foil, in the middle, smoother-feeling side down.
[adult] **3.** Fold the foil edges onto the back of the mirror.
[adult] **4.** Tape the folded edges down on the back with 4 strips of tape.
[adult] **5.** Press the foil onto the front (the side with no tape) with your fingers.
[adult] **6.** Do steps 1 to 5 with the other mirror.
[adult] **7.** Push one mirror into slot A: long 9 cm edge down, tape facing out, to the corner.
[adult] **8.** Push the other mirror into slot 45: long 9 cm edge down, tape facing out, to the corner.
[adult] **9.** Draw an arrow, about 2 cm long, pointing across, in the middle of a sheet of paper.
[adult] **10.** Put the stand on the paper: the arrow across the middle line, halfway from the stand to the mirror ends (about {{oracle:arrow_spot_45}} cm from the corner).

Layout (measured): the safety line, the parts strip (182 × 22 mm), the slots note, then the ten steps in a grid of five columns (33.6 mm wide, pictures 36 mm high), steps 1–5 and 6–10.

Figure notes (Stage 3): one picture per step, each with its own parts-for-this-step strip (×N), an arrow on its target and the end state. No characters; any hand is cut at the wrist. Step 1: the foil on the table, the shiny side down (a "shiny" icon on the underside). Step 2: the mirror lands in the middle, the smooth side down (the bed side; its faint print lines on top). Step 3: the four edges folded onto the back, corners folded in. Step 4: four short pieces of tape across the folded edges. Step 5: the mirror turned over, two fingertips pressing on the front; the foil is drawn neutral (not visibly wrinkled, not mirror-perfect). Step 6: the second mirror, the same five small icons. The slots note has a top view of the stand with its raised labels A, 90, 60 and 45. Steps 7 and 8: a side view then a top view; the mirror goes straight down into its slot with its long (90 mm) edge on the slot floor and its short edge at the corner where the slots meet (`features.json` bottom_edge, corner_end), the tape facing out and the foil fronts facing each other. Step 9: the arrow points across the page (sideways, not towards the corner), so later copies can show which way they point. Step 10: a top view of the stand on the paper, the arrow on the middle line of the V, past the stand, at `drawing_spot_45` (oracle arrow_spot: 65 mm from the corner, halfway from the stand's round edge to the mirrors' far ends), pointing across the V. Hidden: every copy; the space between the mirrors is shown from above at a low angle, so the foil faces show no reflection (plain grey).

budget: required: supervision_7, foil_7, mouth_7, parts strip, build steps 1–10 (one action each, each placing step says where and which way round), four slots note, adult help line. Optional: none. Measured with grey boxes: see the Self-check table (page 7).

## Page 8 — Try it 1 + If it doesn't work (grown-up reads aloud; the child does)

[adult] A grown-up stays with you. Foil and tape never go in the mouth. Hold the stand with one hand whenever you move a mirror or the paper, or a grown-up holds it.

### Try it 1: the first look
[adult] **11. Try it:** look in from the open end: close one eye; hold the open eye just above the mirror tops (about 1 cm over them), about 2 cm past their far ends, on the middle line. Can you count the arrows?
[adult] **12.** Say what you see, or write it: sharp, or wobbly and blurry?
[adult] **13.** Holding the stand, slide the paper a little. Watch the arrows.
[adult] Hard to count? Use the first row of the box below. Sharp? Don't count yet: go on to Try it 2.

Figure notes (Stage 3): step 11: a side view, an eye low at the open end of the V, just above the mirror tops, about 2 cm past their far ends (oracle eye_height_cm 9.5, eye_from_corner_cm 11, eye_above_tops_cm 1, on the middle line), looking in; the space between the mirrors is covered by a big "?". Step 12: a speech-bubble icon and a pencil icon. Step 13: a hand holds the stand still, the paper slides a little (arrow on the paper's edge); the mirrors' fronts are covered by a "?". Hidden: any count, any copy.

### If it doesn't work (adult helper, reading it with the child)
[adult] **Arrows wobbly, blurry or hard to count?** Keep that result: say it or write it. Holding the stand, pull one mirror out of its slot. Rub the foil flat with a folded sheet of paper, from the middle out (or a grown-up rubs it). Push the mirror back in: long 9 cm edge down, tape facing out, to the corner. Do the same with the other mirror. Still wobbly? Peel off the old foil and tape. Wrap the mirror in a spare piece of foil (a grown-up tears more from the roll), shiny side out, smoothing it as you go. Fold every foil edge onto the back and tape it down. Holding the stand, slide the paper so the arrow sits in the middle again.
[adult] **Only one or two arrows, or no more at 45 than at 60?** Close one eye and bring the open eye down until it is just above the mirror tops.
[adult] **Too dark to count?** Move to a window, or switch on a room light.
[adult] **A gap or a double line where the mirrors meet?** Holding the stand, push both mirrors right to the end of their slots.
[adult] **A mirror leans or wobbles in its slot?** Fold a strip of paper into the slot.
[adult] **A mirror won't go in?** Never force it. Ask a grown-up to print the stand L before the next session.
[adult] **The real arrow touches a mirror?** Holding the stand, slide the paper so the arrow sits in the middle, between the mirrors.
[adult] **The stand tips over or slides?** Stand it up on a flat table. Push both mirrors back in: long 9 cm edge down, tape facing out, to the corner. Holding the stand, slide the paper so the arrow sits in the middle again. Hold the stand whenever you move a mirror.
[adult] **One arrow more or less each time you count?** Start at the real arrow and go round once. Count again.
[adult] **At slot 45, one arrow hard to see?** The farthest one is the dimmest. Look again, or rub the foil flatter.
[adult] **A part cracks or a slot wall breaks?** Stop. Put the parts away. A grown-up bins any broken bit at once. Ask a grown-up to print a new part before the next session.

budget: required: try_first ("Try it:"), say_or_write, Try it 1 steps 11–13, if_it_doesnt_work, twelve rows (one per contract failure row and the stand L variant, the stop row stop_8 among them; 2C added "only one or two arrows" and "the stand tips over or slides"; the optional "hard to see" phone row was cut to fit), hold_stand_8. Optional: none. Measured with grey boxes: see the Self-check table (page 8).

## Page 9 — Try it 2: count at 90, 60 and 45 (grown-up reads aloud; 9–12 alone)

[adult] A grown-up stays with you. Stiff in its slot? A grown-up helps. Never force it. Hold the stand with one hand, or a grown-up holds it.
[adult] **How to count:** look in from the open end: close one eye; hold the open eye just above the mirror tops (about 1 cm over them), about 2 cm past their far ends, on the middle line ({{oracle:eye_height_cm}} cm above the paper, {{oracle:eye_from_corner_cm}} cm from the corner). Count every arrow you see, the real one too. Start at the real arrow, the one between the two mirrors, and go round once. Count again. Not the same number? Count a third time and use the middle number. Say each count, or write it on your card (a grown-up can write it).
[adult] **Fair test:** the same arrow, in the middle between the mirrors, the same paper, your open eye in the same place, just above the mirror tops. Only the slot changes.
[adult] **14.** Holding the stand, move the mirror to slot 90: long 9 cm edge down, tape out, to the corner.
[adult] **15.** Holding the stand, slide the paper: the arrow in the middle again, halfway out.
[adult] **16.** Count the arrows at slot 90, one eye shut, just above the mirror tops.
[adult] **17.** Holding the stand, move the mirror to slot 60: long 9 cm edge down, tape out, to the corner.
[adult] **18.** Holding the stand, slide the paper: the arrow in the middle again, halfway out.
[adult] **19.** Count the arrows at slot 60, one eye shut, just above the mirror tops.
[adult] **20.** 9–12: from your counts at 90 and 60, write your guess for slot 45, and why.
[adult] **21.** Holding the stand, move the mirror to slot 45: long 9 cm edge down, tape out, to the corner.
[adult] **22.** Holding the stand, slide the paper: the arrow in the middle again, halfway out.
[adult] **23.** Count the arrows at slot 45, one eye shut, just above the mirror tops.

- **My results card** (arrows, the real one too): columns slot 90 · slot 60 · slot 45; rows count 1 · count 2 · count 3 (only if 1 and 2 differ) · my count · 9–12: my guess (slot 45 only; the 90 and 60 cells are greyed with "–"). Every cell is empty.
[adult] **24.** Write your three counts and your 45 guess on the next page too.

Figure notes (Stage 3): steps 14, 17 and 21: a top view of the stand, one hand flat on the stand, one curved arrow from the old slot to the new one, the moved mirror long edge down, ending at the corner; the label of the new slot ringed. Steps 15, 18 and 22: a hand on the stand, the paper sliding, the arrow ending on the middle line of the new V at `drawing_spot_90`, `_60`, `_45` (65 mm from the corner, halfway from the stand to the mirrors' far ends; the arrow keeps pointing across). Steps 16, 19 and 23: the same low eye (one eye shut) at the open end, just above the mirror tops, the new slot's label ringed, and a "?" over the space between the mirrors. Step 20: a pencil and a "45" box with "?". Hidden: every count and every copy.

budget: required: how_to_count, fair_test, hold_stand_9, Try it 2 steps 14–24 (one action each; every move holds the stand, says the long edge goes down, and is followed by a re-centring step), the results card (empty), the help line. Optional: none. Measured with grey boxes: see the Self-check table (page 9).

## Page 10 — What did you find? + 9–12 Logbook + What to expect

### What did you find? (grown-up reads to 6–8; 9–12 alone)
[6-8] Write your counts here too.
[adult] Grown-up: the child may say the counts while you write them.
- Spaces: slot 90 ___ · slot 60 ___ · slot 45 ___ (arrows, the real one too).
[6-8] Your guess: A, B or C? Tick it again.
- Three small tick boxes with the same three cards as the Guess first! box (A wide V "90", B three Vs with "=", C narrow V "45"), each without any arrow or copy.
[6-8] What happened? Which slot showed the most arrows: 90, 60 or 45?
[6-8] Or are you not sure yet? That is a real answer. Count again another day.
[6-8] Signora Rosa wants 6 candles in a ring. Which slot will you use? Slot ___.
[6-8] Say why, or write it.

### 9–12 Logbook (9–12 alone)
[9-12] Multiply each slot number by your count.
- Table: columns slot · my count · slot × my count; rows 90 · 60 · 45. Every "my count" and product cell is empty; there is no worked row.
[9-12] What do you notice about the last column?
[9-12] Your guess for slot 45: ___. Your count at slot 45: ___. What happened?
[9-12] Claim. What did you see? ___
[9-12] Evidence. Which numbers in your table show it? ___
[9-12] Reasoning. Why does the slot change the count? Compare the slot column with the count column. ___

### What to expect (grown-up only; `::: grown-up` block, printed upside down)
[adult] **What to expect (grown-up only, printed upside down).** Model estimates, not a bench test. 90: {{oracle:count_90}} arrows; 60: {{oracle:count_60}}; 45: {{oracle:count_45}}, the real one too. With dull foil the farthest arrow at 45 can be too dim, so one fewer is possible.
[adult] With wrinkled foil every slot looks blurry, about 3 to 5 arrows: rub the foil flat and count again. Each slot × count comes to about 360; a smaller number at 45 means one dim arrow was missed. Rosa's card: the slot that shows 6. Next-door arrows point opposite ways round (mirror-reversed).

Layout (measured): the tick-again cards in a strip 182 × 20 mm; the multiply table (88 mm) beside the two 45-guess questions; one 8 mm writing line under each of Claim, Evidence and Reasoning; the What to expect box in two paragraphs, so it fills both of its columns.

budget: required: write the counts again (the page has its own spaces), the guess repeated (tick it again), which slot showed the most, not sure yet, Rosa's card choice, 9–12 Logbook (multiply, the 45 guess compared, CER prompts with empty lines), expect. Optional: the contrast picture of the contract page plan (priority 1) is not used here: a wide V with few arrows next to a narrow V with many would show the answer before page 11; it is on page 13. Measured with grey boxes: see the Self-check table (page 10).

## Page 11 — comic part 2 (panels 13–16)

### Panel 13
scene: The Hum Room table. Teo's two mirrors stand in the stand at slot A and slot 45, his arrow paper under them. His foil is crumpled, with many small creases. Teo looks into the V from the open end, one eye shut, the other just above the mirror tops, frowning; Pia and Mira lean in. Ines stands at the table, hands in her pockets. Inside the V, about four arrows are drawn wobbly and smeared, hard to tell apart.
caption: "Teo pressed his foil on with his fingers."
- Teo: "All wobbly! I can't count them."

### Panel 14
scene: Teo holds his mirror, pulled out of slot 45, and looks at its foil through the Looker. A round inset shows the foil close up: tiny bumps and creases. Mira and Pia look too. Ines sits beside Teo.
- Teo: "The foil has tiny bumps!"
- Ines: "What could make the foil flat?"
- Pia: "Let's rub it with paper!"

### Panel 15
scene: Pia rubs Teo's foil-grey mirror flat with a folded sheet of white paper, drawn large in front of her, from the middle out (motion arrows from the middle to the edges). Teo pushes the mirror back into slot 45 (long edge down), holding the stand with his other hand, and looks in low from the open end; the arrows are sharp now. Mira writes on the results card. Ines is at the table.
caption: "Flat now! Slot 90 shows 4. Slot 60 shows 6. Slot 45 shows 8."
- Teo: "Sharp now!"

### Panel 16
scene: Mira at the table, Logbook open at her guess "90" (the wide-V card is tucked inside). She holds her rubber just above it, not touching it yet, lips pressed together. Pia holds up her own "=" card and shakes her head, smiling. Ines sits beside Mira, one hand on the table.
- Pia: "Not the same at all! Now I know."
- Mira: "And 90 showed the fewest."

budget: required: panels 13–16 (Teo's wrinkled foil met first, the clue through the Looker, Pia rubs it flat, the counts at 90, 60 and 45, every guess compared, Mira's rub-out impulse begins). Optional: none. Fullness about 75 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: Mira lowers the rubber and turns to the back of her Logbook, to the page headed with a star (her Best Wrong Guesses page). She writes "90" there with a small drawing of the wide V. Ines sits beside her. Coil watches from the table edge.
- Ines: "What did it teach you?"
- Mira: "A big number isn't more arrows."
caption: "Mira keeps her guess on her Best Wrong Guesses page."

### Panel 18
scene: Teo bends low at the open end of the stand at slot 45, one eye just above the mirror tops (as steps 11, 16, 19 and 23 show); a dashed light path with arrowheads goes from the arrow on the paper, off one mirror, into that eye and stops there (fx-r5-OP-2-2, D r2). Mira points at her table: 90 × 4, 60 × 6, 45 × 8. Pia nods. Ines listens.
- Teo: "Light bounces off the mirrors into my eye!"
- Mira: "Slot times count makes 360 each time!"

### Panel 19
scene: Signora Rosa's candle paper lies under the stand, the mirror moved to slot 60. Six candles stand in a ring in the mirrors, the real one too. Rosa takes a photo with her phone, beaming; the children crowd round her. Ines stands beside them.
- Mira: "Slot 60 showed 6 arrows. So, 6 candles!"
caption: "Rosa takes a photo for Luca's card."

### Panel 20
scene: Next Pull. The stairwell landing by the closed window, on the way home; everyone stands on the flat landing floor. A cup of clean drinking straws of different lengths stands on the windowsill. Pia blows across the top of her own straw (lips not touching it), and small music notes come out. Ines stands beside the children. Coil stops beside the cup, antennae "?".
fx: "Fweee!"
caption: "Why does each straw sing a different note?"

budget: required: panels 17–20 (Mira keeps her guess, Best Wrong Guesses; the result explained in the children's words, the mechanism first said here by Teo, who has just seen it; the resolution sentence "Slot 60 showed 6 arrows." / "So slot 60 makes 6 candles!"; Next Pull: straws). Optional: Coil in panel 17 (priority 1). Fullness about 80 %.

## Page 13 — Well done + mark the map; The science of mirrors

### Well done (grown-up reads aloud; the 6–8 child draws)
- Pia points to circle 14 on the map. The worked example shows a tiny ring of arrows in the circle, the trail coloured to circle 15, and Coil arriving last.
[6-8] Well done, explorer! Pick one slot you counted. Draw that many arrows in a ring in map circle 14.
[6-8] Then colour Coil's trail to circle 15. Or tell a grown-up what to draw.
[9-12] You may add three words.

### The science of mirrors (grown-up reads aloud to 6–8; 9–12 alone)
[6-8] Say your idea first: why did one slot show more arrows?
- Two diagrams side by side, the same scale, from above: the stand at slot 90 with the real arrow and its copies round the corner, and the stand at slot 45 with more copies round the corner. On each, dashed light paths with arrowheads go from the real arrow to one mirror and into the eye, and from the real arrow to one mirror, then the other, and into the eye. The angle is labelled 90 and 45.
[6-8] Light from your arrow **bounces** off the mirrors. Then it goes into your eye. You see a copy. A **smaller angle** fits **more arrows** round the circle.
[9-12] Say or write yours first. Then check:
[9-12] Each mirror makes a copy of the arrow, and each copy is reflected again in the other mirror. The arrows fill the circle in equal wedges: 360 ÷ the angle, the real arrow too.
[9-12] Flat foil keeps the arrows sharp. Wrinkles send the light off in many directions, so the far arrows blur and fade.

### Try this too (optional, any day; grown-up reads to 6–8, 9–12 alone; a grown-up stays)
[adult] A grown-up stays. Only drawings on paper between the mirrors: no beads, coins, marbles or other small things, no real candle, no glass mirror. Never force a mirror into a slot. Foil and tape never go in the mouth.
[adult] Set-up: one mirror in slot A, the other in the slot you choose, each long 9 cm edge down, tape facing out, to the corner. Hold the stand while you move a mirror. Look in from the open end: close one eye; hold the open eye just above the mirror tops (about 1 cm over them), about 2 cm past their far ends, on the middle line. Start at the real drawing and go round once.
[6-8] 6–8: draw a star or a face between the mirrors.
[6-8] You choose the slot: 90, 60 or 45. Guess how many, then count.
[9-12] 9–12: choose one thing to change, and name it. Keep the rest the same.
[9-12] Guess first, then test. Then look: which way do next-door arrows point?

### Show someone (after clean-up; grown-up reads aloud)
[6-8] Show someone you choose, not a child under 3.
[6-8] Ask them to guess the count at one slot. Then let them look.
[9-12] 9–12: explain your slot × count table.

budget: required: congratulations, mark_map (circle 14, trail to 15, worked example), say your idea first, two diagrams, why_68 (contract text, two sentences, bold key words), why_912 (verbatim), the 9–12 "say or write yours first", try_too 6–8 (a real choice: the slot), try_too 9–12 (the child names the one variable), show_someone. Optional: the `foil` statement (priority 1). Fullness about 85 %.

## Page 14 — Mirrors and patterns in everyday life + Design your own pattern

### Everyday life (grown-up reads to 6–8; 9–12 alone)
[6-8] **Changing room.** Two mirrors can show your back.
[6-8] **Kaleidoscope.** Mirrors in a tube make round patterns.
[6-8] **Bike reflector.** Tiny corners send car light back.
[6-8] **Snowflake.** Six arms that match. No mirrors.

- Tile pictures (line art): two hinged mirrors in an empty changing room, with a coat on a hook; a kaleidoscope lying on a table next to a few coloured paper bits, nobody looking through it at a light; a bike reflector on a parked bike, close up; one snowflake on a dark mitten.

### Design your own pattern (activity D, `design_frame`)
- Scene: the stairwell window seat in daylight (fx-r5-OP-2-1, D8): in the frame's free corner, outside the wedge, a closed window above the seat's edge, and Signora Rosa (line art) beside it with her one-candle card. Nobody stands on the seat. The frame: one narrow wedge printed at the real angle of slot 45 and at true size, two mirror lines, the stand's footprint as one grey area marked "stand here"; the white part of the wedge is where the pattern goes. Guess column: "The next F looks" the same / back to front.
[6-8] Draw a pattern in the white wedge, with a big F. A big F shows if it flips. Will the next F look the same, or back to front? Tick one.
[adult] A grown-up stays with you. Foil and tape never go in the mouth. Never force a mirror into a slot. Set-up: one mirror in slot A, the other in slot 45. Each goes long 9 cm edge down, tape facing out, to the corner. Draw near the middle of the white wedge, not touching the lines. Hold the stand while you set it on the grey area, the mirrors on the two lines. Kneel at the table edge and look in from the open end. Close one eye, or cover it with your hand. Hold your open eye about 1 cm above the mirror tops, 2 cm past their far ends. Start at your drawing and go round once. Clean-up: mirrors out of the stand, parts back in their pot.

budget: required: four everyday tiles (each ≤ 2 sentences, no brands, nothing unsafe to imitate), activity D tied to the idea (design, predict, check with the stand), scene with a grown-up (Signora Rosa). Optional: none. Fullness about 80 %.

## Self-check

1. **Story need.** Page 12, panel 19, Mira: "Slot 60 showed 6 arrows. So, 6 candles!" It names the slot by the count the children made on pages 9–10 (the reader has already chosen a slot for Rosa's card on page 10 from their own counts). If slot 60 had shown 5 or 7, the sentence would choose another slot or none, and Rosa's ring of 6 would not come from slot 60; if every slot showed the same, no slot would give 6. The ending only works with this result.
2. **Answer leak before page 11** (every `scene:` line says what is hidden; `scratch/OP-2/s2b-r5-OP-2/check.py` finds no `answer.tokens` or `mechanism_tokens` match on pages 1–10 outside the Grown-up check and the upside-down What to expect, scene lines and notes included).
   - Cover: the mirrors are seen from behind (taped backs), nothing between them shows.
   - Panel 1: the lift's corner is hidden by Rosa's shoulder; two Teo copies show that mirrors copy, not how many a corner makes. Panel 3: Rosa's wish is a ring of dashed, empty candle outlines with a "?" (the set-up of 6, not a mirror result). Panels 2 and 4: no reflection drawn.
   - Panels 5–12: the mirrors lie flat or the stand is empty; the guess cards and the Guess first! cards show only empty Vs (wide, three equal, narrow), no arrow or copy.
   - Pages 7–9: every view into the V is covered by a "?" or drawn at a low angle with plain grey foil; the results card is empty. Page 10: the tick-again cards repeat the empty Vs; the Logbook table has no worked row; the counts are only in the upside-down grown-up box.
   - The contract's optional contrast picture for page 10 is not used there (it would show the answer); the contrast diagrams are on page 13.
3. **Guesses** (each "My guess: …", a surface reason, the card held by the guesser): Mira, panel 9: slot 90, "the biggest number" (wrong). Pia, panel 10: all the same, "two mirrors every time" (wrong). Teo, panel 11: slot 45, "the pointiest" (right). Compared: the reader first (page 10: "Your guess: A, B or C? Tick it again. What happened?"; 9–12 also their 45 guess against their 45 count); Teo in panel 15 ("45 shows the most."), Pia in panel 16 ("Not the same at all! I was wrong."), Mira in panels 16–17 (rubber up, then she keeps it on her Best Wrong Guesses page). The mechanism is first said in panel 18, by Teo, who has just traced the light paths.
4. **Words** (`$P tools/wordcount.py content/OP-2/script.md` after the 2C fixes: WORDCOUNT OK; only the two adult-page WARNs, which are decided in mm below).

   | page | 6–8 | 9–12 | adult |
   |---|---|---|---|
   | 1 | 9 | 0 | 35 |
   | 2 | 0 | 0 | 448 |
   | 3 | 0 | 0 | 741 |
   | 4 | 49 | 0 | 0 |
   | 5 | 60 | 0 | 0 |
   | 6 | 59 | 15 | 0 |
   | 7 | 0 | 0 | 231 |
   | 8 | 0 | 0 | 487 |
   | 9 | 0 | 0 | 338 |
   | 10 | 60 | 56 | 104 |
   | 11 | 59 | 0 | 0 |
   | 12 | 59 | 0 | 0 |
   | 13 | 106 | 100 | 115 |
   | 14 | 111 | 0 | 114 |

5. **Budget** (re-measured by the 2C fixer s2cfix-r5-OP-2: `$P tools/page_skeleton.py scratch/OP-2/s2cfix-r5-OP-2/skel.md --out scratch/OP-2/s2cfix-r5-OP-2/skel --numbers 2,3,7,8,9,10`; the skeleton carries this script's text word for word, with 1 plate and 4 / 6 / 8 in place of the placeholders): SKELETON OK. Page 9's ten step pictures are planned at 33.6 × 22 mm in a grid of five columns; page 8's Try it 1 grid is 92 + 41 + 41 mm, so step 11 (the full eye sentence) has the wide cell; the "Test fit with foil" paragraph opens page 3 (the Grown-up check runs on over the break, in the order the adult works).

   | page | used mm of 267 | free mm | free % | fits (the stop) | 10 % target (240.3 mm) |
   |---|---|---|---|---|---|
   | 2 | 239.7 | 27.3 | 10.2 | yes | met |
   | 3 | 260.2 | 6.8 | 2.5 | yes | missed by 19.9 mm |
   | 7 | 241.3 | 25.7 | 9.6 | yes | missed by 1.0 mm |
   | 8 | 262.6 | 4.4 | 1.6 | yes | missed by 22.3 mm |
   | 9 | 260.6 | 6.4 | 2.4 | yes | missed by 20.3 mm |
   | 10 | 250.2 | 16.8 | 6.3 | yes | missed by 9.9 mm |

   Pages 3, 8 and 9 have 4 to 7 mm free (re-measured after the final 2A values: eye sentence at every count step, 9 cm edge, 45 g): a translation (10 to 30 % longer) overflows them first. Estimates for the pages not measured: 1 about 70 %, 4–5 about 75 %, 6 about 80 %, 11 about 75 %, 12 about 80 %, 13 about 95 %, 14 about 95 % (2C added set-up and safety lines to both). Optional blocks, in the order they would be cut: "Words you may need" (page 3); the `foil` statement (page 13); Coil's "!" antennae (panel 5); Coil in panel 17. No required or safety line was cut, shortened or set smaller; the Grown-up check is at line height 1.36.
6. **Judge tensions.** D vs E: before page 11 the pictures show the stand, the mirrors going in, the arrow and the eye, and a "?" or an empty V where the copies would be. H vs R: one plain recall sentence in a caption, "Light goes in straight lines, from a thing into your eye." (panel 6), with the link-back prompt only in the Grown-up check; no episode id or "last time" anywhere. K vs N: the counts and ranges are only in the Grown-up check (page 3) and the upside-down What to expect (page 10); the steps ask open questions ("Can you count the arrows?", "Say what you see").
7. **No back and forth.** Page numbers printed: page 1 "page 2 first" (to 2); page 2 "Essential: up to page 13" (to 13) and "page 14" (to 14); page 3 "page 8" (to 8), "page 13" (to 13), "page 14" (to 14); page 6 "the next page" (to 7). Every one points forward (`$P tools/check_pointers.py OP-2 --story content/OP-2/script.md`: OK). Step references stay on their own page ("Do steps 1 to 5", "the first row of the box below").
   - Steps 1–10 (page 7): supervision, foil-edge, mouth and "never force it" lines at the top of page 7; the parts strip and the slots note on page 7; one picture per step on page 7.
   - Steps 11–13 (page 8): the supervision, mouth and hold-the-stand lines at the top of page 8; the help box on page 8, with the re-wrap row repeating the foil-edge line and the stop row repeating the stop and bin lines; pictures on page 8.
   - Steps 14–24 (page 9): the supervision, "never force it" and hold-the-stand lines, How to count (with the eye position) and Fair test on page 9; every move holds the stand and says the long edge goes down, and is followed by its own re-centring step; the results card on page 9; step 24 hands the counts forward to page 10; the help box is in view on the facing page 8.
   - Pages 13 and 14 (no useful facing page): each repeats the set-up (slots, long 9 cm edge down, the eye sentence, start at the real drawing) and the supervision, mouth, never-force and test-object lines in full.
   - Page 10: its own spaces for the three counts, the guess repeated as tick boxes, its own spaces for the 45 guess and count; nothing points back.
8. **Contract and spec changed by this stage** (the reply lists them): the start of a count is "the real arrow, the one between the two mirrors" (no dot: a dot on the paper is copied with the arrow), with required line how_to_count, the failure row "Start at the real arrow and go round once", the markers row and `instruction_pages_may_show` updated; `why_68` and `reversed` split into sentences within the reading caps; "strip" taken off the mirror's banned words so the loose-fit row keeps "Fold a strip of paper into the slot". Three `Judgement call:` lines are in spec §13.
9. **For stage 3.** The candle is only ever drawn on paper (page 3 names the rule). The arrow in step 9 points sideways, so page 13's 9–12 question about next-door arrows can be answered from the child's own set-up. The page-14 wedge is printed at the real 45 angle, with a dot where the stand's corner goes.
10. **Stage 2C fixes** (s2cfix-r5-OP-2; every row is answered in `judges/logs/OP-2/script_review_fixes.md`). Stage 2A (s2a2-r5-OP-2) wrote the eye position, the arrow spot and the counts seen from that eye to `cad/oracle.json` while this fix ran (21:59 UTC, mirror 90 × 80 mm): the steps use its words (one eye just above the mirror tops, about 2 cm past their far ends; the arrow halfway from the stand to the mirrors' far ends), the figure notes its millimetres (eye 95 mm up, 110 mm from the corner; arrow 65 mm from the corner). The counts stay `{{oracle:count_90}}`, `{{oracle:count_60}}`, `{{oracle:count_45}}` (oracle seen_from_eye 4 / 6 / 8, the same as the story panels 15, 18, 19).
