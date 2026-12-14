---
exp_id: OP-1
title: "Upside-down Window"
stage: 2B story script (s2b-r5-OP-1, 2026-12-03); stage 2C fixes (s2cfix-r5-OP-1, 2026-12-03; judges/logs/OP-1/script_review_fixes.md)
reading_scope: all-read-aloud
pages: 14   # tools/booklet_format.py OP-1 (page ladder: 14)
panels: 22   # contract.panels: 12 before the instructions (p4-6, 4 each), 10 after (p11-12, 5 each)
source: experiments/OP-1/contract.json, spec.md, premise.md, expected.md; stage-1 skeleton scratch/OP-1/s1r5-OP-1/skel.md
placeholders: "{{oracle:...}} from cad/oracle.json (img_min, img_max, spot_small, spot_big, bright_ratio from contract.measurements; whole numbers for img and bright_ratio); {{mesh:total_hours}} and {{mesh:total_grams}} from cad/check_mesh.json summary (about 1.9 h, 64 g); {{plates_220}} from dist/print/OP-1/HOW_TO_PRINT.md. Stage 3 fills every one. Planned values: 20, 39, 2.5, 8, 11; about 1.9 h, 64 g. img_max is the picture at 2 m (contract, stage 2C); cad/oracle.json still computes it at 1 m (78) until stage 2A changes op_1.py."
measured: scratch/OP-1/s2cfix-r5-OP-1/skel.md (pages 2, 3, 7, 8, 9, 10 with tools/page_skeleton.py after the stage 2C fixes; table in the Self-check)
---

# OP-1 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:` and notes are not counted. Instruction text that the grown-up reads aloud to 6–8 (and 9–12 read alone) is tagged `[adult]`.

One word per idea (contract `glossary`): picture (never image, projection), screen (the paper in the camera; never film), hole (never pinhole, aperture), lid, lid 1, lid 2 (never cap, plate), viewer (never eyepiece, hood), rim (the viewer's rounded eye end), tube, camera (the tube with the viewer and a lid on it), fuzzy (never blurry), sharp (never crisp, focused, clear), straight line (never ray, beam), shutter, card (the reader's record). "Plates" appears only on page 2, for the printer's plates.

Held on every panel: on the landing, the children stand on the landing floor, away from the top step, and a grown-up (Signora Rosa in her chair, or Ines) is beside them, within reach. Nobody walks, runs or looks through anything on the landing or the stairs; the camera is used only in the Hum Room, standing still, with Ines within reach (Rosa too, in panel 21). The printer runs only with the children away from it. No panel shows the sun in the window or in the camera's view. Before page 11 no picture shows what is on the paper screen of the camera (sharp, fuzzy, bright or dim) and no filled card; the only street picture drawn before page 11 is the fuzzy one on the landing wall made by the coin-sized shutter hole, which is the given, not the answer. Upside-down pictures: on the landing wall (seen facing the wall) the street is flipped top to bottom only, left and right as seen through the window; on the camera's screen (seen from behind, looking the same way as the light) the street is turned round by half a turn: upside down, and its left side is on the right. No words are drawn into the art except the marks "1" and "2" on the lids and the numbers 13 and 14 on the map.

> **Round 1 fixer (fx-r5-OP-1-1, 2026-12-04).** The comic lines and scenes below are updated to the round-1 fixes. The instruction and adult text changed in `content/OP-1/illustrations/story_template.md` (the booklet's source); the full list is in `judges/logs/OP-1/judge_log.md`, section fx-r5-OP-1-1. Word counts: `tools/reading_check.py OP-1` (page 12: 51 comic words + 7).

## Page 1 — cover

Blocks:
- Title (big): **Upside-down Window**
- Cover picture: scene: the Stairwell, third-floor landing, in the morning (round 1 fix: the shutter on the side wall at the left, drawn in perspective; a thin line of daylight from its hole to the wall facing it). The old wooden shutter is closed; light comes through a coin-sized hole where a knot fell out. On the wall facing it, a big, faint, upside-down picture of Spindle Street (flipped top to bottom; left and right as seen through the window; houses and the bus still recognisable): houses hang down, the sky is at the bottom, a red smudge (the bus) upside down. Signora Rosa sits on her landing chair beside the children. Mira, Teo and Pia stand on the landing floor, away from the top step, looking at the wall; Pia points at the picture. Coil on the window ledge of the shutter, antennae "?". hidden: no camera, no lid, no sharp picture anywhere. Alt text: "A faint, upside-down street picture on a landing wall, facing the shutter's hole. Children and Signora Rosa look at it."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] Small hole or big hole: which makes the street picture sharper?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 1 · 43 min (6–8), 53 min (9–12) · Print about {{mesh:total_hours}} h, {{mesh:total_grams}} g (model estimate) · Builds on: a fair test, change one thing · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

words: 6–8: 11 (the Explorer's Question).

budget: required: title, cover without the answer (fuzzy wall picture only), explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 70 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks (pictures with labels, then the Grown-up check, which runs on over page 3):
- **Who's who** strip (labels): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour.
- Part tiles (from `cad/parts.json`): ×1 tube · ×1 viewer · ×1 lid 1 (small hole) · ×1 lid 2 (big hole).

[adult] **Needed:** paper: thin white printer paper, 2 squares of 80 × 80 mm (a grown-up cuts them the day before with scissors and a ruler; one is a spare).
[adult] **Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 13) · coloured pencils or markers (map and last page) · tape (a loose lid or viewer) · aluminium foil (wrap a pale tube) · a smartphone (Try this too) · a yoghurt pot (keep the parts).
[adult] **Sizes:** no S/M/L parts: nothing here holds a bought object. One fit can be tight; the test fit below says what to do.

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13, without Try this too (optional, 10 min). Another day: page 14. Pause? After step 4 (leave lid 1 on). Do it in the daytime, on any day: a bright day gives the brightest picture. **Times:** print a day ahead, about {{mesh:total_hours}} h, {{mesh:total_grams}} g (model estimates); test fit 2 min; paper 2 min; set-up 3 min; session 38 min (6–8) or 48 min (9–12); clean-up 2 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/OP-1/`. Bed 220 mm or more: `bed_220mm/`, {{plates_220}} plates. A1 mini: `bed_180mm/`. **Print in black or another dark colour:** pale plastic lets light in through the walls. **Clear the prints:** peel off any thin edge with your fingers only. The viewer's rim must be smooth: it rests round the eye. If it is rough, print the viewer again before the session.
[adult] **Test fit (2 min), right after printing,** so a reprint is done before session day. Push each lid onto one end of the tube, then pull it off. Lay a scrap of printer paper over the other end and push the viewer on over it. Each part must slide on by hand and stay on when you tip the tube. Hold each lid up to the light: its hole is open and round. Too tight: never force, cut or sand it; print the L set of the part that is too tight, from `fit_variants.3mf` (single files in `single_parts/`). Too loose: wrap one layer of tape round that end of the tube. **A new part is printed before the next session, never during it.**

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: every `page_plan.2.required` line (whoswho, bom, needed_row, nice_row, essential_optional, pause_point, daytime, times, printer_adult, printer_away, print_pack, dark_filament, clear_prints, rim_smooth, test_fit, no_force, fit_l, fit_tape, reprint_before_next), every `adult_prep` entry for the day before except the paper (top of page 3). Optional: none. Measured: 227.3 mm of 267 (14.9 % free; Self-check 5), about 85 %. The paper job was moved to the top of page 3 (it runs on in the adult's order: day-before jobs, then session day).

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Paper (2 min), the day before:** cut two squares of thin white printer paper, 80 × 80 mm. The scissors stay with you, and are put away before the session.
[adult] **Session day, set-up (3 min).** Choose a room with a window that has daylight, with space to stand about 2 m from it. Keep the window shut. Turn off the room lights. Clear the floor between the child and the window.
[adult] **Check before every session:** the tube, the viewer and both lids, with their corners and the viewer's rim. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the tube, the viewer or a lid cracks or has a sharp edge, or the child's eyes hurt or water: stop looking, put the camera down and rest. Print a new part before the next session.
[adult] **Never look at the sun, and never aim the camera at the sun.** If the sun shines straight in, aim at another part of the window or use another window.
[adult] **Look only while standing still.** Never walk with the camera at the eye, and never use it on stairs. Hold it steady. The rim rests gently round one eye; never press hard. The other eye is covered with a hand. Glasses? Take them off for the look. Can't cover the other eye? A grown-up cups a hand over it.
[adult] **Stay with the child for the whole session.** **You do:** print, cut the paper, test the fit, choose the window and dim the room. **The child does:** guesses, builds, aims, looks, swaps the lids, and says or writes what they see. A stiff push or small hands? You push the part on or pull it off; the child holds the tube.
[adult] **Younger children in the house (under 3):** bin any broken bit at once, such as a cracked corner of a lid, and keep the pot of parts up high, out of their reach. Every whole part is bigger than 30 mm; there are no small parts.
[adult] **In the story,** the children look at a picture on a landing beside the stairs, standing still with a grown-up beside them, and the camera is used only in the workshop. At home, look only while standing still, away from stairs. The story's printer runs with the children away from it: do the same at home.
[adult] **Clean-up (2 min):** take the lids off and keep all four parts together in a pot. Keep the tube: a later station uses it again. Wipe the rim with a damp cloth. The paper goes in the recycling; broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" If the screen is grey, let it be grey, then ask: "Where could the extra light come from?" Start with the smallest hint: "What is behind your head?" Step in at once for safety. Let the result surprise them, then ask "Why?" and "What made you change your idea, or keep it?" Before you read the science page, let the child explain first. Link back: "In a fair test, what stays the same?" Next day, ask: "Which lid would you choose on a dull day?"

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: every `page_plan.3.required` line (paper_prep, scissors_adult, session_setup, lights_off, clear_floor, sun, stand_still, stairs, rim_gently, supervision, you_do, child_does, inspect, bin_broken, stop_condition, under3, small_parts, story_hazards, story_printer, clean_up, keep_parts, ask_dont_tell, let_grey, explain_first, link_back, later_recall), the five Ask-don't-tell prompts. Optional: none. Measured: 190.9 mm of 267 (28.5 % free; Self-check 5), about 72 %.

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The Stairwell, third-floor landing. The old wooden shutter is closed, with a coin-sized hole of daylight in it. Signora Rosa sits on her landing chair beside the shutter and waves. Mira, Teo and Pia have just reached the landing and stand on its floor, away from the top step, within Rosa's reach; the banister is behind them. hidden: the wall picture is out of view (behind the reader); no camera, no lid.
caption: "The Stairwell, third floor."
- Rosa: "Mira, Teo, Pia! Come and see!"

### Panel 2
scene: The same landing, seen along it (round 1 fix): the shutter on the side wall at the left, a thin line of daylight from its hole to the wall facing it. A big, faint, upside-down picture of Spindle Street (flipped top to bottom; left and right as seen through the window; houses and the bus still recognisable): houses hang down, the sky is at the bottom, and a red smudge (the bus) slides along upside down. Teo stares at it; Pia points up at it. Rosa is in her chair beside them. Everyone stands still on the landing floor. hidden: no camera, no lid; no sharp picture.
- Teo: "The street is upside down!"
- Pia: "And so faint."

### Panel 3
scene: Close on the shutter. Mira points at the coin-sized hole, where a knot fell out; a thin line of daylight comes in. Her yellow Logbook is under her arm. Rosa's hand rests on the chair arm beside her. hidden: no lines of light are drawn across the landing; no lid.
caption: "A knot fell out of the old shutter. It left a hole like a coin."

### Panel 4
scene: Rosa beside her landing chair, looking at the faint wall picture, a little sad; the shutter on the side wall at the right, facing the picture, a thin line of daylight from its hole to it (round 1 fix). The three children stand beside her on the landing floor. Coil sits on the shutter's ledge, antennae "…". hidden: no camera, no lid.
caption: "Signora Rosa sits here every day."
- Rosa: "I'd love to watch the street."
- Rosa: "So faint! I can hardly see it." (round 4, judge M: the wall picture's only true defect is faintness; it is about 4 times sharper in angle than lid 1's, spec §12)

words: 6–8: 51 (wordcount.py). 9–12: 0.

budget: required: panels 1–4 (landing, faint upside-down street on the wall facing the shutter, the shutter hole, Rosa's wish), setups shutter, faint_wall (round 1: was fuzzy_wall), rosa_watch (contract `story_need.setups`, page 4). Optional: Coil's "…" in panel 4 (priority 1). Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The landing. Pia holds up both hands, fingers in a circle the size of the shutter hole, and looks at Rosa. Teo looks at her. Rosa is in her chair beside them; Mira writes. Everyone stands on the landing floor, away from the top step. hidden: no lid, no camera.
- Pia: "Can we help Rosa?"

### Panel 6
scene: Signora Ines has come out of the lift onto the landing, pencil in her bun, and stands beside the children, within reach. She holds up one finger. Rosa is in her chair. hidden: no lid, no camera.
caption: "Ines runs the Hum Room printer."
caption: "Rosa's camera gets one lid tonight." (round 4, judge E: panel 8 shows the two test lids; Rosa's own camera gets one)
- Ines: "I'll print Rosa a dark camera. Not faint!" (round 3, judge E #1 and the orchestrator's decision r3 (1)(a): the dark box answers "faint")
- Ines: "But which hole makes it sharp?" (the dark box answers "faint"; the hole answers the Explorer's Question)

### Panel 7
scene: The Hum Room. Ines, alone at the printer, watches it finish a black tube. The three children wait at the open door on the far side of the room. Coil is in the plant pot by the workshop window, antennae "…" (round 1 fix: one printer only; the Coil caption beside the pot). hidden: the parts are not together; no picture on any paper.
caption: "Ines prints a test camera. The children stay away from the printer."
caption: "Coil the snail watches."

### Panel 8
scene: The Hum Room table; the printer is off and out of the picture. The four printed parts lie apart in a row: the tube, the viewer (its rounded rim up), lid 1 with its small hole and the mark 1, lid 2 with its big hole and the mark 2. Pia points along the row. Mira holds up one finger, Logbook open. Ines stands at the table. hidden: no paper is in the tube; nobody looks through anything.
- Pia: "Tube, viewer, lid 1, lid 2."
- Mira: "Fair test: change one thing each time."

words: 6–8: 58 (wordcount.py). 9–12: 0.

budget: required: panels 5–8 (Pia's what-if, one_lid_tonight setup, printing by the grown-up, the parts named, Mira's recall sentence), all six names spoken by panel 8 (Rosa p1–4, Mira/Teo/Pia p1, Ines p6, Coil p7 caption). Optional: none. Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: The Hum Room table. Teo has picked up the tube and lifts it towards his eye; then he stops, one open hand up like a stop sign, mouth open. Pia and Mira look at him. Ines stands beside the table, hands in her pockets. Lid 1 and lid 2 lie on the table. hidden: no picture on any paper; the tube has no viewer on it yet.
- Teo: "Wait! Guess first, then go!" (round 2, judges E, P)

### Panel 10
scene: Ines at the table, with lid 1 and lid 2 in front of her, side by side, holes up. Pia picks up lid 2 and holds it high: the big hole shows. hidden: no picture on any screen.
- Ines: "Which lid makes the sharper picture?"
- Pia: "My guess: the big hole."
- Pia: "Big hole, big picture!"

### Panel 11
scene: Mira writes in her open yellow Logbook: an equals sign between a small circle and a big circle (no words). Teo holds up lid 1: the small hole shows. Coil on the table edge, antennae "!". Ines is at the table. hidden: no picture on any screen.
- Mira: "My guess: both the same."
- Mira: "It's the same street."
- Teo: "My guess: the small hole."
- Teo: "Coil is small, and Coil is great!" (round 2, judge R)

### Panel 12
scene: The three children tap fists above the table, each holding their own choice: Pia lid 2, Teo lid 1, Mira her Logbook. The tube and viewer lie apart. Ines is beside the table. hidden: no picture, no result.
- Teo: "Go!"
caption: "Your turn! The steps are on the next page."

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Point to a card. Say it or write it.
- Picture choice (contract `choice_sets`): three cards, different in shape. **Card 1:** lid 1 alone, its small hole, with a ring round it. **Card 2:** lid 2 alone, its big hole, with a ring round it. **Card 3:** lid 1 and lid 2 side by side with an equals sign between them. No card shows a screen or a picture.
[9-12] 9–12: "I think lid ___ makes the sharper picture, because ___." Say it or write it.

words: 6–8: 59 (wordcount.py). 9–12: 15.

budget: required: panels 9–12 (Teo's growth beat: he stops himself; Ines asks; three guesses held by their guessers, contract regexes; Guess-then-Go), guess_first, the hand-off (panel 12 caption). Optional: Coil's "!" (priority 1). Fullness about 80 %.

## Page 7 — Build it (grown-up reads aloud; the child does the steps with the pictures)

Parts strip (×N, contract names): ×1 tube · ×1 viewer · ×1 lid 1 · ×1 lid 2 · ×2 paper squares (one is a spare).

[adult] The child does every step. **Never look at the sun, and never aim the camera at the sun.** A stiff push or pull, or hard for small hands? Ask a grown-up to push the part on or pull it off while you hold the tube.
[adult] **1.** With the tube standing on end, lay a paper square flat on top, centred.
[adult] **2.** Push the viewer down over the paper, rim up, until it stops.
[adult] **3.** Look into the viewer: the paper is flat, with no folds.
[adult] **4.** With the camera lying down, push lid 1 onto the open end of the tube, until it stops.
[adult] **Keep it a fair test:** the same window, the same place, the same eye. Change only the lid.
[adult] **Paper torn or folded?** Pull the viewer off. Use the spare square for steps 1 and 2. No square left? A grown-up cuts a new one; the scissors stay with the grown-up.
[adult] **Won't go on?** Stop; never force it. Ask a grown-up to print the L set of that part (`dist/print/OP-1/`, `fit_variants.3mf`) before the next session.
[adult] **Falls off?** A grown-up wraps one layer of tape round that end of the tube.

Figure notes (Stage 3): one picture per step with its own ×N parts strip, an arrow on its target and the end state; no characters; any hand is cut at the wrist. Step 1: the tube standing on end on the table, the paper square laid centred over its top end, the same overhang on every side, the corners hanging down. Step 2: the viewer coming down over the paper, open sleeve end first, rounded rim up, arrow down; end state: the paper's corners caught between the viewer's sleeve and the tube, the paper flat across the tube end. Step 3: an eye icon at the rim and a zoom circle on the flat paper (blank white, no picture on it). Step 4: lid 1 (its small hole and mark 1 shown) coming onto the other, open end of the tube, skirt over the tube, arrow; end state: the whole camera from outside. No figure shows a picture on the paper. Help rows have a small icon each (a folded square; a hand with "stop"; a tape strip in a grown-up's hand).

words: 6–8: 0 (instructions the grown-up reads, tagged [adult]). 9–12: 0.

budget: required: sun_build, parts strip, steps 1–4 (one action each), the adult alternative (push on or pull off), fair test line, paper torn row (with the no-square-left line), the won't-go-on and falls-off rows (the help that steps 2 and 4 need, on their own page). Optional: none. Measured after the stage 2C fixes: see Self-check 5.

## Page 8 — Try it (grown-up reads aloud; the child does)

[adult] **Never look at the sun, and never aim the camera at the sun.** Look only while standing still, never on stairs. Hold the camera steady. The rim rests gently round one eye; never press hard. Glasses? Take them off for the look. The room lights are off. The floor is clear. Sore or watering eyes? Stop looking, put the camera down and rest.
[adult] **Keep it a fair test:** the same window, the same place, the same eye. Change only the lid. A stiff lid, or hard for small hands? A grown-up pulls the lid off and pushes the other lid on while you hold the camera.
[adult] **5.** Stand four big steps from the window, facing it.
[adult] **6.** Point lid 1 at the window, away from the sun.
[adult] **7.** Try it: look into the viewer from a hand away. What do you see?
[adult] **8.** Find a way to see a picture on the screen. What helps?
[adult] **9.** Rest the rim gently round one eye, with no gaps at the edges.
[adult] **10.** Cover the other eye with your hand.
[adult] **11.** Count slowly to 20. What do you see?
[adult] **12.** Pull lid 1 off the tube.
[adult] **13.** Push lid 2 onto the tube.
[adult] **14.** Point lid 2 at the same window, from the same place.
[adult] **15.** Do steps 9 to 11 with lid 2.
[adult] **16.** 9–12: swap lid 2 for lid 1.
[adult] **17.** 9–12: do steps 9 to 11 once more.
[adult] **18.** Tick your card for lid 1 and lid 2.

Figure notes (Stage 3): one picture per step; no characters; hands cut at the wrist. Step 5: four footprints and four big-step arrows to a window (about 2 m). Step 6: the camera from the side, lid 1 towards the window, the sun not in view. Step 7: an eye icon a hand-width from the rim and a "?" over the screen. Step 8: a "?" only (no method drawn). Steps 9 and 10: the rim on the face outline, round one eye, no gap; a hand over the other eye. Step 11: "1, 2, 3 … 20" and a "?" over the screen. Steps 12 and 13: lid off, lid on, with arrows. Step 14: the camera from the side, lid 2 towards the same window, the same footprints. Steps 15 to 18: small icons, 42 × 12 mm (step 18: a pencil over an empty card); steps 5 to 14: pictures 42 × 30 mm. No figure shows a picture on the screen (sharp, fuzzy, bright or dim), and no filled card.

words: 6–8: 0 (instructions the grown-up reads, tagged [adult]). 9–12: 0.

budget: required: sun_try, stand_still_try, rim_try, lights_try, glasses, clear floor, the stop line for sore eyes, the fair-test line and the adult alternative for the lid swap (stage 2C: page 7 is not in view), steps 5–18 (one action each; the planned failure in step 7, partly open step 8; step 14 re-aims from the same place; step 18 fills the card, which is at the top of the facing page 9). Optional: none. Step pictures 42 × 30 mm (steps 5–14) and icons 42 × 12 mm (steps 15–18): stage 3 keeps these sizes or measures again. Measured after the stage 2C fixes: see Self-check 5.

## Page 9 — My card + What did you find? + If it doesn't work

### My card (top of the page, facing the Try-it steps; grown-up reads to 6–8, 9–12 alone)
[6-8] **Sharp:** you can see the window's frame lines. **Fuzzy:** the lines melt into a blur. (round 2, judge K)
[adult] **My card** (tick it, say it or write it). Fill it in after you have looked with both lids. Columns: lid · sharp or fuzzy? · bright or dim? · which way up? Rows: lid 1 · lid 2. Every cell is empty; the 6–8 cells have small picture icons to tick (a sharp dot and a fuzzy dot; a bright lamp and a dim lamp; an arrow up and an arrow down).

### What did you find? (grown-up reads to 6–8, 9–12 alone)
[6-8] Your guess: lid 1, lid 2 or both the same? Tick it again.
[6-8] Which lid gave the sharper picture?
[6-8] Lid 1, lid 2, or not sure yet? Not sure is a real answer: look again.
[6-8] **My choice.** Rosa wants to see the street. Which lid would you print for her? I choose lid ___, because ___ (say it or write it). (round 2, judge C)
- Three tick boxes in a row, each with a small drawing: lid 1 · lid 2 · both the same (the same three shapes as the Guess first! cards).

### If it doesn't work (adult helper, reading it with the child)
[adult] **Only grey, no picture?** Rest the rim gently round one eye. Cover the other eye. Count slowly to 20 before you decide.
[adult] **Still grey?** A grown-up turns off every light in the room and closes the curtains of other windows. Stand with your back to a dark wall. Aim at the brightest part of the window, away from the sun.
[adult] **Too dark with one lid?** Wait a little longer. Try again on a brighter day: the picture gets brighter too.
[adult] **A glow through the walls?** The plastic is too pale. A grown-up wraps the tube and the viewer in foil, or prints them in a dark colour before the next session.
[adult] **Creases or shadows on the screen?** The paper is folded or loose. Pull the viewer off, use a spare square, and push the viewer on again. (round 2, judge M)
[adult] **Fuzzy with both lids, with flat paper?** Some eyes cannot see this close. Try with and without glasses, or let someone else look. You can still tell which lid is brighter. (round 2, judge R)
[adult] **A lid or the viewer falls off?** A grown-up wraps one layer of tape round that end of the tube.
[adult] **A lid or the viewer won't go on?** Stop; never force it. Ask a grown-up to print the L set of that part (`dist/print/OP-1/`, `fit_variants.3mf`) before the next session.

words: 6–8: 55 (wordcount.py; a page of instructions and choices, not story). 9–12: 0.

budget: required: My card (moved from page 8 in stage 2C; page 9 faces page 8), What did you find (with "not sure yet"), the guess repeated, My choice, if_it_doesnt_work (all seven `failure_rows`, the L set row). Optional: none. Measured after the stage 2C fixes: see Self-check 5.

## Page 10 — 9–12 Logbook + What to expect

### 9–12 Logbook (9–12 alone; fill it in now, straight after your test)
[9-12] **9–12 Logbook.** Fill it in now, straight after your test. Write it, or say it to a grown-up who writes it. (round 2, judge R)
[9-12] **Claim:** Rosa's camera should have the hole of lid ___.
[9-12] **Evidence:** What did you see? With lid 1: ___ With lid 2: ___ (sharp or fuzzy, bright or dim, which way up).
[9-12] **Reasoning:** Why? Compare what you wrote for lid 1 and lid 2 above. ___
[9-12] **Sketch:** draw the window, the hole and the screen. Draw one line from the top of the window, through the hole, to the screen. Draw one from the bottom.
- Sketch box: empty, with a small window on the left, a dot for the hole in the middle and an upright line for the screen on the right; no lines drawn. Right half (round 2, judge G): a dot, a wall with a small hole and one with a big hole, a screen.
[9-12] **Now the right side.** From the dot, draw two lines through the edges of each hole to the screen. Which hole makes the wider patch? Use it in your Reasoning.

### What to expect (grown-up only; `::: grown-up` block, printed upside down)
[adult] **What to expect (grown-up only).** Model estimates, not a bench test. With either lid the window is upside down, its left side on the right. From 2 to 4 m away, a 1.2 m window is about {{oracle:img_min}} to {{oracle:img_max}} mm tall; closer, it fills the screen (46 mm). With lid 1 the picture is sharper and dimmer; it needs about 20 seconds with the eye at the rim. With lid 2 the picture is about {{oracle:bright_ratio}} times brighter, and fuzzy: its blur is about {{oracle:spot_big}} mm wide, against about {{oracle:spot_small}} mm with lid 1. From a hand away with lid 1: grey, no picture. Many grown-ups cannot focus this close and see both lids fuzzy; a child's eyes can. Look at which lid is sharper, not at exact numbers.

words: 6–8: 0. 9–12: 82 (wordcount.py).

budget: required: 9–12 Logbook CER with its own spaces (no worked example) and the sketch box, What to expect (grown-up only, upside down, `{{oracle:…}}` for every number). Optional: none. Measured after the stage 2C fixes: see Self-check 5.

## Page 11 — comic part 2 (panels 13–17)

### Panel 13
scene: The Hum Room, the room lights off; daylight comes in through the workshop window, which shows Spindle Street, no sun in view. Ines stands by the light switch, within reach. Teo stands still four big steps from the window and holds the camera level (lid 1 on, pointing at the window) a hand-width away from his eye, looking at the rim; the grey-screen inset is drawn above, away from the lid end, its dashed leader to the rim end (round 2, judge Q). Pia and Mira stand beside him. The floor is clear. hidden: the screen shows only grey (drawn as a plain grey square in a small inset), no picture.
caption: "In the Hum Room, Ines turns off the lights."
- Teo: "It's broken! Just grey."

### Panel 14
scene: Same place. Pia, at Teo's right, points up at the light lines behind his head, her hand clear of his face (round 2, judge D). Mira, at the left, looks at the room. Ines, by the switch, raises an eyebrow and says nothing. hidden: the screen.
- Pia: "What's behind your head, Teo?"
(round 1 fix, judge E: Mira's answer moves to the start of panel 15, so the question is read before the answer)

### Panel 15
scene: Teo stands still, the viewer's rim resting gently round his right eye, his left hand over his left eye. Pia counts on her fingers. Ines stands just behind him, within reach; the inset's leader crosses no face (round 2, judge D). Inset: the screen with an upside-down window on it, the whole window frame inside the screen, turned round by half a turn (its left side on the right) (no detail that compares lids yet). hidden: lid 2 is still on the table.
fx: "… 18, 19, 20!"
- Mira: "Light from the room!" (Mira stands at the left of panel 15)
- Teo: "The window! Upside down!"

### Panel 16
scene: Close inset of the screen with lid 1: a dim, sharper upside-down window (turned by half a turn, as in panel 15), its bars thin and clear-edged. Teo, rim at his eye, grins. Mira writes in her Logbook. Ines is beside them.
- Teo: "Lid 1 is sharper. But dim."

### Panel 17
scene: Pia, at Teo's spot, has looked with lid 1 too; now she holds the camera with lid 2 on, rim gently at her eye, other eye covered, standing still. Lid 1 lies on the table. Inset: the same upside-down window (turned by half a turn), the same size, much brighter, with soft, fuzzy edges. Ines is beside her.
- Pia: "Lid 2 is bright, but fuzzy!"
- Pia: "Same size! Just fuzzier."

words: 6–8: 45 (wordcount.py). 9–12: 0.

budget: required: panels 13–17 (Teo's grey screen and "It's broken!", the clue, the rim and the count, the upside-down window, lid 1 and lid 2 with the result in the children's words). Optional: none. Fullness about 75 %.

## Page 12 — comic part 2 (panels 18–22) + Best Wrong Guesses box

### Panel 18
scene: The Hum Room table, lights back on. Mira has her rubber on the words "both the same" in her open Logbook, about to rub them out. Pia puts a hand up to stop her. Teo watches. Ines is at the table.
- Pia: "What did your guess teach you?"

### Panel 19
scene: Mira turns to the back of her Logbook and writes a heading, "Best Wrong Guesses" (drawn as a wavy line of writing, no readable words), with her guess as the first entry, kept. She smiles. Coil on the table, antennae "!".
- Mira: "The hole matters!"
- Mira: "I'll start a Best Wrong Guesses page!" (round 2, judge E: the page starts here)

### Panel 20
scene: Teo (his own point pose, the sheet beside his hand; round 2, judge D) draws on a sheet: a window, a dot for the hole, a screen; one line from the top of the window through the hole to the bottom of the screen, and one from the bottom to the top. He taps it. Pia and Mira look.
- Teo: "Light goes in straight lines."
- Teo: "A small hole lets a thin bit through."
- Mira: "Rosa's lid gets the small hole!" (round 1 fix, judges E and C: a child gives the choice, from the result)

### Panel 21
scene: Next morning, the Hum Room, the room lights off; daylight comes in through the workshop window, which shows Spindle Street, no sun in view. Teo stands still four big steps from the window with Signora Rosa's new black camera: its lid has a small hole like lid 1. The rim rests gently round one eye; his other hand covers the other eye. Nobody stands between the camera and the window. Rosa stands beside her chair next to him and holds a sheet from Mira's Logbook: Mira's drawing of what the camera shows (houses, their windows, the red bus), which Rosa looks at with her own eyes. Ines stands just behind them, within reach (round 2, judge D). The floor is clear. Inset: the screen, Spindle Street sharp and dim, turned round by half a turn; the red bus rolls along upside down. hidden: nothing (after the test). Nobody is on the landing in this panel. (Round 1, judge M: a grown-up cannot focus 78 mm from the eye, page 10, so Rosa does not look through the camera; Teo looks, Mira draws it for her. Round 6 fix, fx-r6-OP-1-4: the round-3 landing ending is withdrawn, because `experiments/OP-1/expected.md` "The story's own set-up" finds the shutter-lid wall picture invisible on every landing.)
caption: "Mira drew Teo's street for Rosa." (round 4, judge E: say what Mira draws)
- Rosa: "Now I see the street!" (round 4, judge M: about seeing at all, not detail; Rosa sees it in Mira's drawing of the camera picture)

### Panel 22
scene: The building's lift, doors open, Ines holding the door. Inside, two mirror walls meet in a corner. Teo stands in front of them and sees three more Teos in red boots, about full size: one in each mirror and one in the corner (round 2, judge M: a 90-degree corner). Coil on the lift's floor edge, antennae "?". hidden: nothing to explain.
- Teo: "So many Teos in the lift!" (round 1: the caption folded into the bubble for the page-12 word cap)

### Best Wrong Guesses (small box under the panels; grown-up reads to 6–8, 9–12 alone)
[6-8] Start your own Best Wrong Guesses box.
- Box fields (labels in the art, read with the line above): "my guess" and "what it taught me", each with an empty line.

words: 6–8: 59 (wordcount.py). 9–12: 0.

budget: required: panels 18–22 (Mira's rub-out impulse and keeping the guess, the Best Wrong Guesses page and the reader's box, Teo's own-words why after the test, the result used for the lid of Rosa's camera on page 12, Rosa sees the street through it in the Hum Room, the Next Pull in the lift). Optional: Coil's "!" in panel 19 (priority 1). Fullness about 80 %.

## Page 13 — Well done + mark the map; The science of straight light

### Well done (grown-up reads aloud to 6–8, 9–12 alone)
- Picture: Mira points to circle 13 on the journey map. Worked example: inside circle 13, a small drawing of an upside-down window; the trail to circle 14 half coloured. Coil, last as always, on the trail. Ines beside Mira.
[6-8] Well done! Find circle 13 on your map.
[6-8] Draw what you saw on the screen inside it. Colour Coil's trail to circle 14.
[9-12] 9–12: add three words about what you found.
- Ines: "And never aim it at the sun."

### The science of straight light (grown-up reads to 6–8, 9–12 alone)
- Two diagrams side by side (contrast picture, from the CAD hole sizes): **lid 1** and **lid 2**. Each: the window on the left, the lid's hole in the middle, the screen on the right; one straight line from the top of the window and one from the bottom, crossing at the hole; the top point's spot lands at the bottom of the screen. From one point at the top of the window, two straight lines go through the two edges of the hole and make a spot about as wide as the hole: small with lid 1, big with lid 2. Two more points are drawn next to it: with lid 2 the spots of neighbouring points overlap; with lid 1 they do not.
[6-8] **Light goes in straight lines**, so the picture is **upside down**.
[6-8] A **small hole** lets in thin bits of light. The picture is **sharper** but **dimmer**.
[9-12] **Claim, Evidence, Reasoning.** Does your reasoning say the same? What would you add?
[9-12] Light goes in straight lines. Light from the top of the window goes through the hole. It lands at the bottom of the screen, so the picture is upside down.
[9-12] Each point of the window lights a spot on the screen about as wide as the hole. Small spots make a sharp picture; big spots overlap and make it fuzzy.
[9-12] A bigger hole lets in more light, so the picture is brighter.
[9-12] The hole changes how sharp the picture is, not how big it is.

### Try this too (optional, any day; two bubbles)
- Pia's bubble (6–8 choice):
[6-8] You choose what to aim at.
[6-8] An open door with daylight, seen from inside the room? Someone waving by the window? A bright phone screen?
[6-8] Guess first: which way up will it be?
[adult] Never look at the sun, and never aim the camera at the sun. A phone: the screen only, never the torch at an eye. Look only while standing still, never on stairs. The rim rests gently round one eye; never press hard. Sore or watering eyes? Stop looking, put the camera down and rest.
- Mira's bubble (9–12 choice):
[9-12] Choose one thing to change, and name it yourself. Not the sun, and never while walking. Change only that thing. Guess first, then look. Say what changed and what stayed the same.

### Show someone
[6-8] Show someone your camera. Ask them to guess which lid makes the sharper picture. Then let them look, standing still.

words: 6–8: 110 (wordcount.py; not a comic page: tasks and science the grown-up reads aloud). 9–12: 124.

budget: required: congratulations, mark_map (circle 13, worked example), trail to 14, science: two diagrams and ≤ 2 sentences for 6–8 (contract `why_68_upside`, `why_68_sharp`, verbatim), the 9–12 statements (contract `why_upside_down`, `why_sharp`, `why_bright`, `same_size`, verbatim), two Try this too bubbles (6–8 choice; 9–12 names the variable), the sun line and the phone line, show_someone. Optional: the 9–12 three words (priority 1). The optional "Say it first" line was cut in stage 2C to make room for the session safety lines repeated with Try this too (the Grown-up check asks the child to explain first). Fullness about 90 % (estimate, not measured).

## Page 14 — Straight light in everyday life + Colour the street

### Everyday life (grown-up reads to 6–8, 9–12 alone; four tiles)
[6-8] **Your eye**. The dark circle in your eye is a hole, the pupil. In bright light it gets smaller.
[6-8] **A dark-room camera**. Long ago, people made a whole dark room into a camera. A hole in one wall made an upside-down street on the other.
[6-8] **Under a tree**. Round spots of light under a tree are pictures of the sun. Look at the ground, never up at the sun.
[6-8] **Shadows**. A shadow has the shape of the thing that blocks the light. That is because light goes in straight lines.

### Colour the street (activity K, `ColourPage`; PAGE12_ROTATION row 13)
- Scene: Spindle Street seen from the lobby window at the left: houses, a tree, bus 9, a lamp post. Teo stands still inside, in profile, and aims the camera at the window: lid end towards it, rim at his eye (round 3, judge D #6). Mira and Pia stand behind him at the right; Ines stands just behind them, within reach. Nobody stands between the camera and the window. A big inset shows the camera's paper screen with the same street turned round by half a turn (upside down, and the left side of the street is on the right), line for line. Line art to colour; no sun in the sky.
[6-8] Colour the street. Then colour its upside-down copy on the screen the same way.

words: 6–8: 104 (wordcount.py; not a comic page). 9–12: 0.

budget: required: four everyday tiles (each ≤ 2 sentences, no brands, nothing unsafe to imitate: the tree tile says never look up at the sun), activity K tied to the idea, in a story scene. Optional: none. Fullness about 80 %.

## Self-check

1. **Story need** (rewritten in stage 2C). Page 12, panel 21: "Lid 1 was sharper. So Rosa's camera gets a lid with a small hole." (contract `resolution_regex` matches "lid with a small hole"). Teo then looks through Rosa's new camera in the Hum Room and Mira draws what it shows, so Rosa sees the street in the drawing (round 6; a grown-up cannot focus 78 mm from the eye): the ending rests on what the child saw (model: lid 1, rim at the eye, seen in 91.0 % of homes), not on a wall picture from a shutter lid, which the model finds invisible (`expected.md`, the story's own set-up). If lid 2 had been sharper, Rosa's lid would get the big hole; if both were the same, the children could not choose. The ending works only with this result. Setups before the test: shutter, fuzzy, "watch the street" (page 4), "I'll print Rosa a camera", "one lid tonight" (page 5), repeated on page 9 in My choice ("one lid for Rosa's camera tonight").
2. **Answer leak before page 11.** Every `scene:` line on pages 1 and 4–6 says what is hidden.
   - Cover and panels 1–4: only the fuzzy wall picture from the coin-sized shutter hole (the given). It shows no lid and no camera. Neither lid's hole is the shutter hole, so it shows neither lid's result.
   - Panels 5–8: no paper in the tube, nobody looks through anything. Panels 9–12: no picture on any screen. The guess cards show only the lids (shape), never a screen.
   - Pages 7–8: no step figure shows a picture on the screen; step 7 and 11 have a "?", step 8 shows no method; the card is empty.
   - Page 9: tick boxes only. Page 10: the Logbook has empty spaces and an empty sketch box; the expected values are only in the upside-down grown-up block.
   - Words: no `answer.tokens` or `mechanism_tokens` match on pages 1 and 4–10 outside the grown-up blocks (checked with the contract regexes, `scratch/OP-1/s2b-r5-OP-1/check.py`, run again after the stage 2C fixes). "Straight line" appears first on page 11 (panel 20) outside pages 2–3. The page-10 sketch asks for "one line … through the hole", which is the 9–12 model the child draws after their own test.
3. **Guesses.** Pia, panel 10: "My guess: the big hole." (holds lid 2; wrong). Mira, panel 11: "My guess: both the same." (Logbook; wrong). Teo, panel 11: "My guess: the small hole." (holds lid 1; right, for a surface reason, "Small things are neat"). The reader compares first (page 9: "Your guess … Tick it again. What happened?"). Then Teo (panel 16, lid 1 sharp), Pia (panel 17, "Same size! Just fuzzier.": her "big picture" reason was wrong), Mira (panels 18–19, keeps her guess). Teo first says the mechanism in panel 20, after the test.
4. **Words** (`$P tools/wordcount.py content/OP-1/script.md`: WORDCOUNT OK, no FLAG; WARN only for the adult pages 2 and 3 over 300 words, which the brief allows: their fit is measured in mm below).

   | page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 6–8 | 11 | 0 | 0 | 49 | 60 | 59 | 0 | 0 | 55 | 0 | 45 | 60 | 106 | 104 |
   | 9–12 | 0 | 0 | 0 | 0 | 0 | 15 | 0 | 0 | 0 | 83 | 0 | 0 | 139 | 0 |
   | adult | 36 | 380 | 546 | 0 | 0 | 0 | 188 | 250 | 254 | 130 | 0 | 0 | 54 | 0 |

   Comic pages 4–6, 11, 12 are all ≤ 60; every bubble ≤ 8 words, every caption ≤ 15, every 6–8 sentence ≤ 12 and every 9–12 sentence ≤ 18 words. Pages 13 and 14 are not comic pages (tasks, science and tiles the grown-up reads aloud), so the 60-word page cap does not apply; their sentences are within the caps.

5. **Budget** (stage 2C, after the fixes: `$P tools/page_skeleton.py scratch/OP-1/s2cfix-r5-OP-1/skel.md --out scratch/OP-1/s2cfix-r5-OP-1/skel --numbers 2,3,7,8,9,10`; the skeleton is generated from this script by `scratch/OP-1/s2cfix-r5-OP-1/mkskel.py`: every word of these pages at full type size, line height 1.35, the Grown-up check in its box, pictures as grey boxes: who's who 182 × 25.6, part tiles 182 × 30, parts strip 182 × 22, build steps 42 × 40, Try-it steps 5–14 42 × 30 and 15–18 42 × 12 (icons), My card as a table at the top of page 9, tick row 182 × 22, sketch 182 × 60; placeholders replaced by their planned values, 1.9, 64, 1, 20, 39, 2.5, 8, 11). **SKELETON OK.**

   | page | used mm of 267 | free | fits (the stop) | 10 % target |
   |---|---|---|---|---|
   | 2 | 232.4 | 34.6 mm (13.0 %) | yes | met |
   | 3 | 205.7 | 61.3 mm (23.0 %) | yes | met |
   | 7 | 163.8 | 103.2 mm (38.7 %) | yes | met |
   | 8 | 255.5 | 11.5 mm (4.3 %) | yes | missed by 15.2 mm (reported, not a stop) |
   | 9 | 198.7 | 68.3 mm (25.6 %) | yes | met |
   | 10 | 209.0 | 58.0 mm (21.7 %) | yes | met |

   Comic and late pages (estimates, not measured): 4–6, 11 about 75–80 %; 12 about 80 %; 13 about 90 %; 14 about 80 %; 1 about 70 %. Optional blocks in cut order: p4 Coil "…" → p12 Coil "!" → p6 Coil "!" → p13 9–12 three words → p1 POE icons. No required or safety line is in this list. Page 8 fits only with My card on page 9 (facing) and icons of 42 × 12 mm for steps 15–18.

6. **Judge tensions.** D vs E: before page 11 the pictures show the parts, the action and a "?" over the screen; the only street picture is the given fuzzy wall. H vs R: one recall sentence, Mira's "Fair test: change one thing each time." (panel 8), and the link-back prompt only in the adult block ("In a fair test, what stays the same?"). K vs N: every number (picture height, blur, brightness, 20 seconds) is only in the upside-down What to expect on page 10; the steps ask "What do you see?".
7. **No back and forth.** Page numbers printed: page 1 "Grown-up: page 2 first" (forward); page 2 "Essential: up to page 13", "Another day: page 14" (forward); page 6 "The steps are on the next page" (forward). Step numbers pointed to are on the same page: page 7 "steps 1 and 2"; page 8 "steps 9 to 11". No other page number is printed. Stage 2C removed three pointers back: page 10 Reasoning (now "what you wrote … above"), page 13 "Check your Logbook" and "compare with your card".
   - Steps 1–4 (page 7): the sun line, the adult alternative (push on or pull off), the paper, no-square-left, won't-go-on (with the file) and falls-off rows, and the drawings are on page 7.
   - Steps 5–18 (page 8): the sun, standing still, no stairs, rim gently, glasses, lights off, clear floor and sore-eyes lines, the fair-test line, the adult alternative for the lid swap, and the drawings are on page 8; My card and the grey, still-grey, too-dark, glow, fuzzy, falls-off and won't-go-on rows are on page 9, which faces page 8.
   - Try this too (page 13): the sun, phone, standing still, no stairs, rim gently and sore-eyes lines are printed again with it.
   - The guess is repeated on page 9 ("Tick it again"); the Logbook on page 10 has its own spaces for what the child saw.
8. **Truth table for the two new 6–8 sentences** (BUILDER rule 18): "Light goes in straight lines, so the picture is upside down.": lid 1 true, lid 2 true. "A small hole lets in thin bits of light. The picture is sharper but dimmer.": lid 1 true (2.5 mm spot, about 10 times dimmer), lid 2 true as the contrast (the big hole gives the brighter, fuzzier picture). Neither names a lens or says the hole "focuses".
9. **Leak and contract check** (`.venv/bin/python scratch/OP-1/s2b-r5-OP-1/check.py`: CHECK OK): no answer or mechanism token on pages 1, 4–10 outside adult lines (scene lines included); no banned glossary word on any page but 2–3; every `required_lines`, `adult_prep`, guess, setup, recall, resolution, Next Pull, failure-row and variant regex on its page; every `science_statements` text verbatim on page 13; the Explorer's Question as in the contract; no page number pointing back; panels 1–22 in order.

## Judgement calls
- Judgement call: 22 panels (12 + 10, five a page on pages 11–12), as the contract and MA-2, not the brief's 20, because the Story Return needs Rosa's lid printed from the result and Rosa looking through it as two beats after Teo's why (stage 2C: one panel, 21, now holds both), and five panels a page passed in MA-2.
- Judgement call: Try it is steps 5–15, not 5–12, because the stage-1 steps 5 and 7 held two actions each (stand + aim; rim + cover the other eye), which BUILDER rule 14 forbids; page 8 still fits at 85 % with 42 × 30 mm step pictures. (Stage 2C: now steps 5–18, see below.)
- Judgement call: step 8 "Find a way to see a picture on the screen. What helps?" sits between the planned grey failure (step 7) and the rim (steps 9–10), because GUIDANCE §3.1 wants the reader to meet the failure and look for the fix before the text gives it; the 6–8 child who finds nothing gets the rim in step 9 and the hint ladder in Ask, don't tell.
- Judgement call: the camera is used only in the Hum Room, never on the landing (Rosa too, in panel 21), and the landing scenes show the children standing still beside a grown-up, because the Grown-up check says "never use it on stairs" and judge F reads the comic as modelled behaviour.
- Judgement call: the 6–8 science on page 13 uses two new contract sentences (why_68_upside, why_68_sharp), and why_upside_down is split into three sentences, because the stage-1 sentences had 26 words (over both caps) and the 6–8 sentences must be ≤ 12 words.
- Judgement call: "Hold it with both hands" (stage-1 skeleton) became "Hold it steady", because step 10 has the child cover the other eye with a hand.
- Judgement call: the help rows "Won't go on?" and "Falls off?" are printed on page 7 as well as page 9, because steps 2 and 4 push parts on and page 9 is not in view from page 7 (repeat, never point).
- Judgement call: Mira keeps her guess with "I'll keep it. The hole matters!", not "it is evidence", because the contract glossary rule (LESSONS 16) keeps "evidence" for what was observed, and a guess is not observed.
- Judgement call (stage 2C, s2cfix-r5-OP-1): the ending no longer puts a small-hole lid on the landing shutter. The model case added to `model.py` finds the wall picture through a 2.5 mm hole 64 times dimmer than the coin hole's and grey in 100 % of 20 000 landings, even fully dark. Ines prints Rosa her own camera, and the lid gets the hole the children's result chose. Rosa sees the street in the Hum Room, standing still, rim at the eye, lights off: the case the child tested (seen in 91 % of homes). The landing hook stays (the given), and nobody looks through anything on the landing or near the stairs.
- Judgement call (stage 2C): step 5 is "four big steps" (about 2 m), not two, so a 1.2 m window (about 39 mm at 2 m) fits the 46 mm viewing opening; the model's distance range is 2 to 4 m and What to expect says "closer, it fills the screen".
- Judgement call (stage 2C): Try it is steps 5–18. Step 14 re-aims lid 2 from the same place, steps 16–17 are the 9–12 extra look as two one-action steps, and step 18 fills the card. To fit page 8 at full type size, My card moved to the top of page 9 (facing page 8) and steps 15–18 have 42 × 12 mm icons instead of pictures.
