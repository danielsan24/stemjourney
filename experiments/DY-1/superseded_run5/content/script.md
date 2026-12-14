---
exp_id: DY-1
title: "Straw Rocket Range"
stage: 2B story script (s2b-r5-DY-1, 2026-12-04)
reading_scope: all-read-aloud
pages: 14   # tools/booklet_format.py DY-1 (page ladder: 14)
panels: 22   # contract.panels: 12 before the instructions (p4-6, 4 each), 10 after (p11-12, 5 each)
source: experiments/DY-1/contract.json, spec.md, premise.md, expected.md; cad/features.json, oracle.json, parts.json, print_notes.md, check_mesh.json (stage 2A done); stage-1 skeleton scratch/DY-1/s1r5-DY-1/skel.md
placeholders: "{{oracle:...}} from cad/oracle.json, rounded to the contract's booklet form: d45_lo 2.85 -> 3, d45_hi 6.84 -> 7, d_other_lo 1.33 -> 1.5, d_other_hi 3.84 -> 4, open_nose_max 0.84 -> 1 (whole metres, d_other_lo to 0.5 m; every one inside its contract tolerance), lane_len 12. {{mesh:total_hours}} and {{mesh:total_grams}} from cad/check_mesh.json summary (1.28 h -> about 1.3 h, 40.7 g -> about 41 g). {{plates_220}} from dist/print/DY-1/HOW_TO_PRINT.md (1). Stage 3 fills every one."
measured: scratch/DY-1/s2b-r5-DY-1/skel.md (pages 2, 3, 7, 8, 9, 10 with tools/page_skeleton.py; table in the Self-check)
---

# DY-1 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `note:` and figure notes are not counted. Instruction text that the grown-up reads aloud to 6–8 (and 9–12 read alone) is tagged `[adult]`.

One word per idea (contract `glossary`): rocket (never missile, dart), top (the printed part in the bottle; never nozzle, adapter), straw (the printed tube on the top; never pipe, launch tube), former (never rod, stick), marker (the folded paper tent on the ground; never flag; the colouring pens are "felt pens"), launch line (never start line), farthest (never furthest, longest), heel-to-toe step (never pace, stride), squeeze (never pump, stomp), middle value (never average), angle (9–12 only). The tops are named by their numbers only: top 10, top 45, top 75.

Held on every panel (judge F reads the comic as modelled behaviour): every launch happens in the courtyard on the chalk launch line with a grown-up (Ines, or Rosa in panels 1–4 and 21) standing beside the launcher, behind the line. The launcher kneels behind the bottle, face behind the top, never over it. Everyone else stands behind the launch line. Nobody is in the lane while a rocket is on the straw; a child walks into the lane only after the launcher's hands are off the bottle. No straw ever points at a person. Coil sits on Rosa's flowerpot by the courtyard wall, outside the lane, in every panel he is in. The printer is never shown running with children near it. The low bike shed stands beside the lane, not in it; nobody climbs anything. Story distances from the chalk launch line (`cad/oracle.json` `story_circles_drawn`, model nominal top 10 2.53 m, top 45 4.55 m, top 75 2.18 m): near circle about 1.5 m, middle circle about 2.5 m, far circle about 4.5 m; the bike-shed roof about 2 m high, beside the lane between the middle and far circles (top 75 rises about 2.3 m, `flight.top_75.apex_m` 2.35). Before page 11 no picture shows a rocket flying or landing, a marker on the ground, or a path; no straw is drawn with a rocket on it.

note: launch-area lines (orchestrator's limit, not GUIDANCE; spec §9 "Lines added in this spec"): outdoors on a dry day with little wind; the lane about 12 m long and 3 m wide, with nobody in it; one launcher at a time; "Lane clear?" / "Clear!"; everyone else behind the launch line; nobody in the lane until the launcher's hands are off the bottle; face behind the top, never above it, never look down a straw; never point a straw at anyone; nose blunt, nothing added; never climb. GUIDANCE §7.1 word for word: "anything that spins or flies is guarded and never aimed at a person." Both are printed in full on page 3, page 8 and page 13, and the two GUIDANCE/orchestrator lines that steps 1–8 need on page 7.

## Page 1 — cover

Blocks:
- Title (big): **Straw Rocket Range**
- Cover picture: scene: the courtyard of Spindle Street on a dry, calm morning. A chalk launch line across the paving at the front; down the courtyard three chalk circles in a row (near, middle, far). An empty plastic bottle stands just behind the line with a top in its mouth; its straw points down the empty lane. Mira, Teo and Pia stand behind the launch line beside Signora Ines, looking down the lane. Coil sits on a flowerpot by the wall, outside the lane, antennae "?". hidden: no rocket on the straw, no rocket in the air, no path, no marker; the top's number is turned away from the reader. Alt text: "A bottle with a printed top on a chalk line in a courtyard. Three circles wait down the courtyard."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] Which top sends the paper rocket farthest: 10, 45 or 75?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 1 · 43 min (6–8), 56 min (9–12) · Print about {{mesh:total_hours}} h, {{mesh:total_grams}} g (model estimate) · Outdoors, a dry day with little wind · Builds on: a push travels through a tube · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

words: 6–8: 11 (the Explorer's Question).

budget: required: title, cover without the answer (no rocket, no path, no landing), explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 70 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks (pictures with labels, then the Grown-up check, which runs on over page 3):
- **Who's who** strip (labels): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour.
- Part tiles (from `cad/parts.json`, names as printed in every step): ×1 top 10 · ×1 top 45 · ×1 top 75 · ×3 straw · ×1 former. Each top tile shows its number and arrow on the head; a small zoom shows the letter M on the cone's tip.

[adult] **Needed:** a plastic bottle, never glass: empty and dry, about 500 ml, thin enough to dent when you squeeze it with one hand (a water bottle is best) · printer paper for 3 strips of 100 × 60 mm and 9 markers · tape, 12 to 25 mm wide, about 2 m in all (25 cm a rocket, 1 m for the launch line) · a pencil, to write 10, 45 or 75 on the markers.
[adult] **Nice to have:** journey map, A3 or 2 × A4 (mark circle 19) · coloured pencils or felt pens (map and last page) · a yoghurt pot (keep the parts).
[adult] **Sizes:** the tops carry M on the cone's tip; the test fit says when to print the L tops.

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13, without Try this too (optional, 10 min). Another day: page 14. Pause? After step 8 (keep the rocket in the pot). Do it outdoors, on a dry day with little wind: a rocket can fly higher than a ceiling. **Times:** print a day ahead, about {{mesh:total_hours}} h, {{mesh:total_grams}} g (model estimates); test fit 3 min; paper 3 min; set-up 5 min; session 35 min (6–8) or 48 min (9–12); clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-1/`. Bed 220 mm or more: `bed_220mm/`, {{plates_220}} plate. A1 mini: `bed_180mm/`.
[adult] **Clear the prints:** peel the brim off the straws and the former with your fingers only, never a blade or sandpaper. The tip of each straw must be smooth and round; if it is rough or split, print that straw again.
[adult] **Test fit (3 min), right after printing,** so a reprint is done before session day. Push each straw, flat end first, into its top until it stops; a light pull must not move it. Too tight: never force, cut or sand it; print the L tops from `fit_variants.3mf` (L on the cone's tip). Too loose: wrap one layer of tape round its end. Hold the bottle by its neck and push each top into its mouth with a twist; lift the empty bottle by the top: it must hold. Slips out: wrap one layer of tape round the cone. Won't go in: use another 500 ml water bottle. **A new part is printed before the next session, never during it.**

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: every `page_plan.2.required` line (whoswho, bom, needed_row, bottle_check, nice_row, essential_optional, pause_point, outdoors, times, printer_adult, printer_away, print_pack, clear_prints, straw_tip, test_fit, no_force, fit_l, fit_tape_straw, fit_tape_cone, reprint_before_next, paper_prep, scissors_adult), the S/M/L line, the day-before `adult_prep` entries print, clear_prints and test_fit in the order the adult does them; the paper job runs on at the top of page 3. Optional: none. Measured: see Self-check 5.

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Paper (3 min), the day before, after the test fit:** cut 3 strips of 100 × 60 mm from printer paper: one for the rocket, two spares. Cut 5 sheets in half and fold 9 halves into tents that stand up: the markers. The scissors stay with you.
[adult] **Session day, set-up (5 min).** Do it outdoors: a yard, a courtyard or a quiet path, away from roads. Find a flat lane about {{oracle:lane_len}} m long and 3 m wide, with nobody in it, on paving or hard ground, not grass. Stick a strip of tape about 1 m long across the start of the lane: the launch line. The child writes 10, 45 or 75 on the markers, three of each.
[adult] **Check before every session:** the three tops, the three straws, the former and the bottle. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.
[adult] **Anything that spins or flies is guarded and never aimed at a person.** The straw points down the empty lane, never at anyone. **One launcher at a time:** the child squeezes, and you stand beside them, behind the launch line. Before every squeeze the child asks "Lane clear?" and squeezes only after you say "Clear!". Everyone else stays behind the launch line. Nobody goes into the lane until the launcher's hands are off the bottle.
[adult] The launcher kneels behind the bottle, face behind the top, never above it, and never looks down a straw. The rocket's nose is folded and taped blunt: never add a point, a pin, clay or coins. The bottle is never closed (the air leaves through the straw): never use a pump, and never stamp on the bottle.
note: the lines after the first sentence of this block are the orchestrator's limits, not GUIDANCE (launch area, launcher, eyes and face, the rocket); "never use a pump" applies GUIDANCE §7.1 Pressure.
[adult] **Stop if** a top, a straw or the bottle cracks, a top slips out of the bottle, or anyone walks into the lane: stop launching, the launcher takes their hands off the bottle, and everyone waits behind the launch line. Then bin a cracked part and print a new one before the next session, swap a cracked bottle for another, or start again only when the lane is empty and you say "Clear!".
[adult] **Stay with the child for the whole session.** **You do:** print, cut the paper, test the fits, choose the lane, take off and keep the bottle cap, and call "Clear!". **The child does:** guesses, builds the rocket, swaps the tops, asks "Lane clear?", squeezes, puts the markers down and says or writes what they find. A stiff push or a fiddly fin? You push the straw or the top in, or hold the rocket, while the child does the rest.
[adult] **In the story,** one rocket lands on a low shed roof and stays there; the children launch in a courtyard with a grown-up beside them and go into the lane only after "Clear!". At home, do the same, and never climb to get a rocket: roll a new one. The story's printer runs with the children away from it: do the same at home.
[adult] **Clean-up (3 min):** pick up the rockets, the markers and the tape. Keep the parts together in a pot, with the bottle for Try this too. Paper goes in the recycling; tape and broken bits go in the bin.
[adult] **Younger children in the house (under 3):** bin any broken bit at once, such as a snapped straw tip, and keep the pot of parts and the bottle cap up high, out of reach. Every printed part is bigger than 30 mm; the bottle cap is small, so you keep it.
[adult] **Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" If the first rocket drops by the bottle, let it fail, then ask: "Where did the air go?" Start with the smallest hint: "Look at the front end of the rocket." Step in at once for safety. Let the result surprise them, then ask "Why?" and "What did you keep the same?" Before you read the science page, let the child explain first. Link back: "A push can travel through water in a tube. What does the push travel through here?" Next day, ask: "Which top would you choose to land close to the bottle?"

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: the paper job (paper_prep, scissors_adult, contract page [2, 3]; day before, after the test fit), every `page_plan.3.required` line (session_setup, lane, launch_line, never_aimed, one_launcher, lane_clear, behind_line, hands_off, face_behind, nose_blunt, no_pump, supervision, you_do, child_does, inspect, bin_broken, stop_condition, under3, small_parts, cap_adult, story_hazards, never_climb, story_printer, clean_up, keep_parts, ask_dont_tell, let_fail, explain_first, link_back, later_recall), the five Ask-don't-tell prompts, in the order: the day's set-up and check, safety while testing (with its Stop line), who does what, the story's hazards, clean-up and storage, Ask don't tell. Optional: none. Measured: see Self-check 5.

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The courtyard of Spindle Street, a dry, calm morning. Signora Rosa, a stick of chalk in her hand, has just drawn a long chalk line across the paving at one end of the courtyard. Mira, Teo and Pia come out of the building door towards her. hidden: no bottle, no top, no rocket.
caption: "Signora Rosa chalks a game in the courtyard of Spindle Street."
- Rosa: "Mira, Teo, Pia! A new game!"

### Panel 2
scene: Rosa stands behind her chalk line with the three children beside her. Down the courtyard, three chalk circles in a row: near (about 1.5 m from the line), middle (about 2.5 m), far (about 4.5 m). Rosa points at the far one. The bike shed with its low roof stands at the side of the courtyard, beside the circles. hidden: no rocket, no path.
- Rosa: "Near, middle and far."
- Rosa: "Land a rocket in the far circle!"

### Panel 3
scene: Rosa holds up one finger. Teo, puzzled, scratches his curly hair; Pia's hands are in her many pockets. Everyone stands behind the chalk line. hidden: no rocket.
- Rosa: "One squeeze each, on Saturday."
- Teo: "A rocket? From where?"

### Panel 4
scene: Coil sits on a flowerpot by the courtyard wall, beside the far circle but outside the lane, antennae "?". Mira, behind the line, writes in her yellow Logbook. hidden: no rocket, no path.
caption: "Coil the snail watches from the flowerpot."
- Pia: "We need rockets. And a way to launch!"

words: 6–8: see Self-check 4 (wordcount.py).

budget: required: panels 1–4 (the courtyard, Rosa's three circles, "Land a rocket in the far circle!" = setup far_circle, the game: one squeeze each). Optional: Pia's line in panel 4 (priority 2). Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: Signora Ines comes out of the Hum Room door into the courtyard with a tray: an empty plastic bottle, three printed tops (each with its straw, the three straws pointing three different ways, the numbers 10, 45, 75 on the heads), the former, paper strips and a roll of tape. The children gather round her, behind the chalk line. hidden: no rocket on any straw; no path.
caption: "Signora Ines printed three tops last night."
- Ines: "Top 10, top 45 and top 75."

### Panel 6
scene: Pia holds the former with a paper strip rolled round it. Mira holds the empty bottle and looks at its mouth. Ines stands beside them. hidden: no rocket on any straw.
- Pia: "Paper round the former makes a rocket."
- Mira: "Each top fits in the bottle."

### Panel 7
scene: Signora Rosa, smiling, wags one finger at the three children. The three tops lie on the tray. hidden: no rocket.
- Rosa: "Name your top first. No swapping!"

### Panel 8
scene: Teo holds the bottle with top 45 in it (no rocket on the straw), straw pointing up into the empty sky, away from everyone, and looks at the straw through the Looker. Ines stands beside him. hidden: no rocket, no path.
- Teo: "A push on a syringe went through water…"
- Teo: "…and lifted a box!"
- Teo: "Here a squeeze pushes air?"

words: 6–8: see Self-check 4.

budget: required: panels 5–8 (Ines's three tops = setup three_tops, the parts named: tops, straws, former, rocket, bottle; Rosa's "Name your top first. No swapping!" = setup name_first; Teo's recall sentence, contract `recall`, split over two bubbles to keep each ≤ 8 words); all six names spoken by panel 8 (Rosa p1 caption, Mira, Teo, Pia p1 bubble, Coil p4 caption, Ines p5 caption). Optional: Teo's "Here a squeeze pushes air?" (priority 1). Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Courtyard bench. Teo has the bottle in both hands, top 45 in it, no rocket on the straw, the straw pointing up and away from everyone. He stops himself, one hand up like a stop sign. Pia and Mira look at him; Ines stands beside the bench, hands in her coverall pockets. hidden: no rocket, no path, no marker.
- Teo: "Wait! Guess-then-Go first!"

### Panel 10
scene: Ines has put the three tops on the bench, numbers up. Mira holds up a card with a drawn bottle whose straw is almost flat (top 10), and points down the courtyard. hidden: no path, no rocket.
- Ines: "Which top goes farthest?"
- Mira: "My guess: top 10."
- Mira: "It points right at the far circle."

### Panel 11
scene: Teo holds up a card with a bottle whose straw is nearly upright (top 75) and points at the sky. Pia holds a card with a bottle whose straw is half-way up (top 45). Coil on the flowerpot, antennae "!". hidden: no path, no rocket.
- Teo: "My guess: top 75."
- Teo: "Real rockets point at the sky!"
- Pia: "My guess: top 45."
- Pia: "It's the middle one of the three."

### Panel 12
scene: The three children tap fists above the bench, each holding their own card: Mira top 10, Teo top 75, Pia top 45. Ines beside the bench. hidden: no result.
- Teo: "Go!"
caption: "Your turn! The steps are on the next page."

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Point to a card. Say it or write it.
- Picture choice (contract `choice_sets`): three cards, different in shape: a bottle with its top and straw at 10° (almost flat), at 45° (half-way up), at 75° (nearly upright), each with its number. No card shows a rocket, a path or a marker.
[9-12] 9–12: "I think top ___ will go farthest, because ___." Say it or write it.

words: 6–8: see Self-check 4.

budget: required: panels 9–12 (Teo's growth beat: he stops himself; Ines asks; three guesses held by their guessers, contract regexes, each reason a surface feature; Guess-then-Go), guess_first, the hand-off (panel 12 caption). Optional: Coil's "!" (priority 1). Fullness about 80 %.

## Page 7 — Build it (grown-up reads aloud; the child does the steps with the pictures)

Parts strip (×N, contract names): ×1 top 10 · ×1 top 45 · ×1 top 75 · ×3 straw · ×1 former · ×1 paper strip, 100 × 60 mm (and 2 spares) · tape · ×1 bottle (empty, cap off).

[adult] The child does every step. **Never point a straw at anyone.** A stiff push, or hard for small hands? A grown-up pushes the straw or the top in while you hold the part. A fiddly roll or fin? A grown-up holds the paper while you do it.
[adult] **1.** Push each straw, flat end first, into a top until it stops. ×3
[adult] **2.** Roll a paper strip snugly round the former, long side along it.
[adult] **3.** Tape the join along its whole length.
[adult] **4.** Slide the paper tube off the former: your rocket.
[adult] **5.** Wrap a finger-long piece of tape round one end, ends pinched together: a fin.
[adult] **6.** Make a second fin the same way, on the other side.
[adult] **7.** Hold the bottle by its neck with one hand.
[adult] **8.** With the other hand, push top 45 into the bottle's mouth with a twist.
[adult] **Fair test:** the same rocket, the same squeeze, the same launch line. Change only the top.
[adult] **Straw loose in its top?** A grown-up wraps one layer of tape round its end. **Straw won't go in?** Stop; never force it. A grown-up prints the L tops before the next session.
[adult] **Top loose in the bottle, or won't go in?** Push it in with a twist. Still loose: a grown-up wraps one layer of tape round the cone. Won't go in: use another 500 ml water bottle.
[adult] **Paper torn or rolled crooked?** Use a spare strip for steps 2 to 6.

Figure notes (Stage 3): one picture per step with its own ×N parts strip, an arrow on its target and the end state; no characters; any hand is cut at the wrist. Step 1: a straw, flat end towards the straw hole on the top's flat facet, arrow along the straw's axis; end state: 75 mm of straw out, its rounded tip outwards (`features.json` socket_entry, straw_tip_posed; three times, one per top). Step 2: the strip's long side (100 mm) along the former, starting at the former's rounded tip (`strip_zone`), rolled round it. Step 3: one strip of tape along the whole seam. Step 4: the paper tube coming off over the former's tip, arrow; both ends of the tube open. Step 5: a piece of tape as long as a finger wrapped round the end of the tube, its two sticky ends pinched together into one flat fin standing out. Step 6: the second fin opposite the first. Step 7: a hand round the bottle's neck. Step 8: top 45, cone tip first, into the bottle's mouth, a curved twist arrow; end state: the head on the mouth, the arrow on the head visible. The rocket's front end stays open in every picture (the designed failure; nothing in steps 1–8 closes it). Help rows have a small icon each (a tape strip in a grown-up's hand; a hand with "stop"; a spare strip).

words: 6–8: 0 (instructions the grown-up reads, tagged [adult]). 9–12: 0.

budget: required: point_build, the adult alternatives (stiff push, fiddly roll or fin), parts strip, steps 1–8 (one action each), fair_test, the straw rows (loose; won't go in), the top-in-bottle row (steps 7–8 need it; page 9 is not in view), the spare-strip row. Optional: the spare-strip row (priority 1). Measured: see Self-check 5.

## Page 8 — Try it (grown-up reads aloud; the child does)

[adult] **Anything that spins or flies is guarded and never aimed at a person.** Outdoors only, on a dry day with little wind, in a lane about {{oracle:lane_len}} m long and 3 m wide, with nobody in it. The straw points down the empty lane, never at anyone. **One launcher at a time:** the grown-up stands beside you, behind the launch line. Ask "Lane clear?" and squeeze only after the grown-up says "Clear!". Everyone else stays behind the launch line. Kneel behind the bottle, face behind the top, never above it; never look down a straw. Nobody goes into the lane until the launcher's hands are off the bottle. Never add a point, a pin, clay or coins to the rocket. Never use a pump, and never stamp on the bottle.
note: orchestrator's limits, not GUIDANCE, after the first sentence (repeated in full from page 3; repeat, never point).
[adult] **Stop if** a top, a straw or the bottle cracks, a top slips out, or anyone walks into the lane: hands off the bottle, and everyone waits behind the launch line. A cracked bottle: the grown-up gives you another one. A cracked top or straw: stop for today.
[adult] **9.** Stand the bottle at the launch line, the top's arrow down the lane.
[adult] **10.** One hand on the neck, slide the rocket on, fins first, to the stop.
[adult] **11.** Ask: "Lane clear?" Wait for the grown-up's "Clear!".
[adult] **12.** Try it: squeeze hard with both hands, like one quick clap.
[adult] **13.** Take both hands off the bottle.
[adult] **14.** Put a marker with this top's number at the rocket's nose.
[adult] **15.** Bring the rocket back behind the launch line.
[adult] **16.** Do steps 10 to 15 twice more: three markers.
[adult] **17.** 9–12: heels on the launch line, count heel-to-toe steps to each marker.
[adult] **18.** Leave only the middle marker; pick up the other two.
[adult] **19.** One hand on the neck, twist the top out.
[adult] **20.** Push the next top into the mouth with a twist.
[adult] **21.** Do steps 9 to 18 with this top.

Figure notes (Stage 3): one picture per step; no characters; hands cut at the wrist. Step 9: the bottle from above and from the side, its front touching the tape (`features.json` bottle_front, launch_line), the arrow on the head pointing down the lane (+x). Step 10: one hand round the neck (`hold_bottle_neck_when_loading`), the other sliding the rocket on, fin end first, arrow along the straw; end state: the rocket's back end resting on the flat facet round the straw (`facet`), its open front end a little past the straw's tip. Step 11: a speech-bubble icon "Lane clear?" and a grown-up's "Clear!" (no character, two bubbles). Step 12: two hands on the bottle's sides, squeeze arrows, a "?" over the lane (no flight drawn). Step 13: two open hands lifted off the bottle. Step 14: one marker (a paper tent with "45") at a rocket's nose on the ground, no other marker in view (contract `instruction_pages_may_show`). Step 15: the rocket carried back behind the tape. Steps 16, 17, 18 and 21: icons 42 × 12 mm (a "×3"; heel-to-toe footprints from the tape; one marker kept, two crossed out; a loop arrow). Step 19: a hand on the neck, a twist arrow, the top coming up out of the mouth. Step 20: the next top, cone tip first, into the mouth with a twist arrow. No figure shows a flight path, two tops' markers together, a filled table or the rocket's nose closed.

words: 6–8: 0 (instructions the grown-up reads, tagged [adult]). 9–12: 0.

budget: required: never_aimed_try, the outdoor lane, lane_clear_try, one_launcher_try, behind the launch line, face_behind_try, hands_off_try, nose and pump lines, the Stop line with what the grown-up does (page 3 is not in view), steps 9–21 (one action each; step 12 "Try it:" is the open-nose try, the step text does not explain it; step 17 heels on the launch line), the fair-test line and the round order are at the top of the facing page 9 (page 7 is not in view; page 8 is full). Optional: none. Step pictures 42 × 24 mm (steps 9–15, 19, 20) and icons 42 × 12 mm (16, 17, 18, 21). Measured: see Self-check 5.

## Page 9 — Fair test + 9–12 table + If it doesn't work + What did you find?

### Fair test (top of the page, facing the Try-it steps; grown-up reads aloud)
[adult] **Fair test:** the same rocket, the same squeeze, the same launch line. Change only the top. **Three rounds, one for each top:** top 45 (steps 9 to 18), top 10 (steps 19 to 21), top 75 (steps 19 to 21).

### 9–12 table (facing the Try-it steps; 9–12 alone)
[9-12] **9–12: heel-to-toe steps** from the launch line to each marker. Write each count here, straight after step 17.
- Table: columns top · try 1 · try 2 · try 3 · middle value; rows top 45, top 10, top 75 (the order of the rounds). Every cell is empty.
[9-12] The middle value: put the three counts in order and circle the middle one.

### If it doesn't work (adult helper, reading it with the child)
[adult] **Rocket drops by the bottle?** The air rushed out of the front. Take the rocket off the straw. Fold the tip over twice and tape it closed: blunt, never pointed. Pick up that marker and try again.
[adult] **Air hisses at the top, or the top slips out?** Hold the bottle by its neck, not its sides. Push the top in with a twist. Still loose: a grown-up wraps one layer of tape round the cone.
[adult] **Rocket won't slide onto the straw?** It is rolled too tight. Roll a new one round the former, a little looser, with two fins.
[adult] **Rocket tumbles or flies off sideways?** Press the fins flat, one on each side, straight along the rocket.
[adult] **Markers far apart for one top?** Squeeze the same way each time: both hands, one quick clap. Keep the middle marker.
[adult] **Rocket lands on a roof or in a tree?** Leave it there; never climb. Roll a new rocket from a spare strip, with two fins and a closed, blunt nose.
[adult] **Straw loose, or won't go into its top?** Loose: a grown-up wraps one layer of tape round its end. Tight: stop, never force it; a grown-up prints the L tops before the next session.
[adult] **Bottle tips over, or is cracked?** Hold its neck while you slide the rocket on. Cracked: stop; a grown-up gives you another 500 ml bottle.

### What did you find? (after the help box; grown-up reads to 6–8, 9–12 alone)
[6-8] Your guess: top 10, 45 or 75? Tick it again.
[6-8] What happened? Look at the three middle markers from the launch line.
[6-8] Which marker is farthest: 10, 45 or 75? Tick it.
[6-8] Not sure yet? That is a real answer: do three more tries with each top.
- Two tick rows, each with three small drawings: the three guess cards (bottle and straw at 10°, 45°, 75°, the same drawings as the Guess first! cards) and three marker tents numbered 10, 45, 75, plus a box "not sure yet". No marker is drawn farther than another.

words: 6–8: see Self-check 4 (choices, not story). 9–12: see Self-check 4.

budget: required: the fair-test line and the round order (faces steps 9–21), the 9–12 table (faces steps 9–21; contract page_plan 9), if_it_doesnt_work, then What did you find (the guess repeated, the three middle markers to tick, not_sure) (all seven `failure_rows` plus the bottle row from the Stop line; the L tops row). Optional: the bottle row (priority 1; its Stop line is also on page 8). Measured: see Self-check 5.

## Page 10 — My choice + 9–12 Logbook + What to expect

### My choice (top of the page; grown-up reads to 6–8, 9–12 alone)
[6-8] Rosa's rule: name your top first. **My choice for Rosa's landing game:** top ___.

### 9–12 Logbook (9–12 alone; fill it in now, straight after your test)
[9-12] **9–12 Logbook.** Fill it in now, straight after your test.
[9-12] **My middle values** (heel-to-toe steps): top 10 ___ · top 45 ___ · top 75 ___
[9-12] Draw one dot for each middle value on the chart.
- Chart: empty; across: top 10, top 45, top 75 (the angle drawn as a small bottle and straw under each); up: heel-to-toe steps, 0 to 40 in fives (a child's step is about 20 cm: 40 steps is about 8 m, more than the top 45 range of about 3 to 7 m). No dots, no line.
[9-12] **Claim:** For Rosa's landing game, I name top ___.
[9-12] **Evidence:** What did you see? ___
[9-12] **Reasoning:** Why? Compare the dots of the three tops. ___

### What to expect (grown-up only; `::: grown-up` block, printed upside down)
[adult] **What to expect (grown-up only).** Model estimates, not a bench test. Top 45 lands farthest: about {{oracle:d45_lo}} to {{oracle:d45_hi}} m from the launch line, often about twice as far as top 75. Top 10 and top 75 both land shorter, about {{oracle:d_other_lo}} to {{oracle:d_other_hi}} m. With the nose open the rocket drops within about {{oracle:open_nose_max}} m of the bottle. The three tries of one top can differ by about a metre; the middle marker settles it. Look at which top is farthest, not at exact numbers.

words: 6–8: see Self-check 4 (choices, not story). 9–12: see Self-check 4.

budget: required: My choice for the landing game (the story need repeated: Rosa's rule), 9–12 Logbook with its own spaces for the middle values (no worked example), the chart (empty), CER (prompts and empty lines only), What to expect (grown-up only, upside down, `{{oracle:…}}` for every number). Optional: none. Measured: see Self-check 5.

## Page 11 — comic part 2 (panels 13–17)

### Panel 13
scene: The courtyard, the chalk launch line. The bottle with top 45 stands just behind the line, arrow down the lane; Teo's first rocket (two tape fins, its front end an open paper ring) sits on the straw. Teo kneels behind the bottle, face behind the top, both hands on the bottle. Ines stands beside him behind the line; Mira and Pia stand behind the line. The lane is empty; Coil is on the flowerpot outside the lane. hidden: nothing yet in the air.
- Teo: "Lane clear?"
- Ines: "Clear!"
fx: "Pfft!"

### Panel 14
scene: The rocket lies on the paving just in front of the bottle, about half a metre past the chalk line (`oracle.json` open_nose_top45 0.12–0.84 m). Teo has his hands off the bottle and stares at it. Ines, beside him behind the line, hands in her pockets, raises an eyebrow.
- Teo: "It just flopped!"
- Ines: "Where did the air go?"

### Panel 15
scene: Teo, crouched behind the line, holds the rocket up to the Looker: the front end is an open paper ring with a thin flutter of paper. Pia leans in to look. Ines stands beside them.
- Teo: "Out the front! The nose is open!"

### Panel 16
scene: Behind the line, Pia folds the rocket's front tip over twice and presses a short piece of tape over it: blunt and round. The rocket is off the straw. Mira holds up her Logbook with three empty columns marked 10, 45 and 75. Ines beside them.
- Pia: "Fold it twice. Tape it. Blunt!"
- Mira: "Same rocket, same clap, three tries each."

### Panel 17
scene: Later in the fair test. Mira kneels behind the bottle with top 75 in it, hands just off the bottle, Ines beside her behind the line; Teo and Pia behind the line. Above the bike shed beside the lane, a gust has carried the rocket onto the shed's low roof (about 2 m high), where it lies. Nobody moves towards the shed. Coil on the flowerpot.
caption: "Three tries with each top, and "Lane clear?" every time."
- Ines: "Leave it. We never climb."
- Pia: "I'll roll a new one."

words: 6–8: see Self-check 4.

budget: required: panels 13–17 (Teo's open-nose flop after "Lane clear?" "Clear!", "Where did the air go?", the clue, the nose folded and taped blunt, the fair test, the rocket on the shed roof with "Leave it. We never climb."). Optional: Pia's "I'll roll a new one." (priority 2). Fullness about 75 %.

## Page 12 — comic part 2 (panels 18–22)

### Panel 18
scene: The courtyard after the three rounds. Down the lane, three paper markers stand on the paving: the "45" marker at the far circle (about 4.5 m), the "10" and "75" markers near the middle circle (about 2.5 and 2.2 m), drawn from `oracle.json` story numbers. The three children and Ines stand behind the launch line, Pia pointing.
- Pia: "Top 45's marker is farthest!"

### Panel 19
scene: The courtyard bench. Mira's rubber hovers over "top 10" in her open Logbook. Pia puts a hand up to stop her. Teo watches.
- Pia: "Wait! What did it teach you?"
- Mira: "Pointing at it isn't enough."

### Panel 20
scene: Mira writes "top 10" under the heading "Best Wrong Guesses" at the back of her Logbook (drawn as wavy lines, no readable words), smiling. Teo draws three arcs in the air with one finger: low, middle, steep.
caption: "Mira keeps her guess."
- Teo: "Top 45 goes up and forward."
- Teo: "It stays up and keeps going."

### Panel 21
scene: Saturday, the landing game. Signora Rosa stands beside Teo behind the chalk line. Teo kneels behind the bottle with top 45 in it, face behind the top, hands just off the bottle. Mira and Pia behind the line. Down the lane, the rocket lands inside the far circle. Coil on the flowerpot beside the far circle, outside the lane, antennae "!".
- Teo: "We name top 45!"
caption: "Top 45 went farthest. Teo's rocket lands in the far circle!"

### Panel 22
scene: Packing up. A toy windmill stuck in Rosa's flowerpot on the courtyard bench spins in a breeze, slows and stops. Coil looks up at it, antennae "…". Teo, carrying the pot of parts, looks too.
- Teo: "How could it spin for longer?"

words: 6–8: see Self-check 4.

budget: required: panels 18–22 (the result in the children's words; Mira's rub-out impulse and keeping the guess; Teo's own-words why after the test; the story need resolved by the result: "We name top 45!" and the rocket in the far circle, contract `resolution_regex`; the Next Pull, the windmill). Optional: the caption "Mira keeps her guess." (priority 2). Fullness about 80 %.

## Page 13 — Well done + mark the map; The science of launch angle; Try this too

### Well done (grown-up reads aloud to 6–8, 9–12 alone)
- Picture: Mira points to circle 19 on the journey map. Worked example inside circle 19: three paths from one bottle (low, middle, steep), the middle one circled; the trail to circle 20 half coloured. Coil, last as always, on the trail.
[6-8] Well done! Find circle 19 on your map.
[6-8] Draw three paths from one bottle inside it. Circle the one that went farthest.
[6-8] Colour Coil's trail to circle 20.

### The science of launch angle (grown-up reads to 6–8, 9–12 alone)
- Two diagrams (contrast pictures, from `features.json` straw_direction and `oracle.json` flight): left, three paths from one bottle: top 10 low and short (about 0.3 m high), top 45 an arc to the farthest landing (about 1.4 m high), top 75 tall and short (about 2.3 m high); right, for each top an up arrow and a forward arrow at the straw's tip, the lengths from the launch speed split (forward 6.7, 4.8, 1.8; up the rest).
[6-8] **Top 45** sends the rocket **up and forward**. It **stays up** and keeps going.
[9-12] **Claim, Evidence, Reasoning.** Does your reasoning say the same? What would you add?
[9-12] Squeezing pushes air out of the bottle and up the straw. The closed nose stops the air, so the air pushes the rocket off.
[9-12] Top 10 sends the rocket mostly forward, but it lands very soon.
[9-12] Top 75 sends it mostly up. It stays up for a long time but moves forward slowly.
[9-12] Top 45 shares the push between up and forward, so it goes farthest of the three.
[9-12] The squeeze is the same for every top. Only the straw's direction changes.

### Try this too (optional, another day; 10 min; two bubbles and one safety block)
[adult] **For both:** set up as before: outdoors, a dry day with little wind, a lane about {{oracle:lane_len}} m long and 3 m wide, with nobody in it, a tape launch line, and the markers. **Anything that spins or flies is guarded and never aimed at a person.** One launcher at a time, the grown-up beside you, behind the launch line. Ask "Lane clear?" and squeeze only after the grown-up says "Clear!". Everyone else stays behind the launch line. Kneel behind the bottle, face behind the top, never above it; never look down a straw. Nobody goes into the lane until the launcher's hands are off the bottle. The nose is folded and taped blunt: never add a point, a pin, clay or coins. Stop if a top, a straw or the bottle cracks, a top slips out, or anyone walks into the lane: hands off the bottle, and wait for the grown-up. A stiff push? A grown-up pushes the top in.
note: orchestrator's limits, not GUIDANCE, after the GUIDANCE sentence (repeated in full; repeat, never point).
- Pia's bubble (6–8 choice):
[6-8] You choose a spot: near, middle or far. Put an empty marker there.
[6-8] Guess which top lands a rocket by it. Try that top three times.
- Mira's bubble (9–12 choice):
[9-12] Choose one thing about the rocket to change, and name it yourself. Change only the rocket's paper and tape; never add a point, a pin, clay or coins.
[9-12] Use top 45 for every try. A grown-up cuts you a new 100 × 60 mm strip; the scissors stay with the grown-up.
[9-12] Do three tries with each rocket and compare the middle values.

### Show someone
[6-8] Show someone your three tops. Ask them to guess which goes farthest.

words: 6–8: see Self-check 4 (not a comic page: tasks and science the grown-up reads aloud). 9–12: see Self-check 4.

budget: required: congratulations, mark_map (circle 19, worked example), trail to 20, science: two diagrams, ≤ 2 sentences for 6–8 (contract `why_68`, verbatim), the 9–12 statements (contract `why_push`, `why_10`, `why_75`, `why_45`, `same_squeeze`, verbatim), two Try this too bubbles (6–8 choice of spot; 9–12 names the variable, limited to the rocket's paper and tape), try_more_safety and try_more_never_aimed with every launch, nose and Stop line, show_someone. Optional: none (the 9–12 "add three words" line was cut to keep the 9–12 page total ≤ 160). Fullness about 95 % (estimate, not measured: the safety block is repeated in full and is never cut).

## Page 14 — Launch angle in everyday life + Spot the differences

### Everyday life (grown-up reads to 6–8, 9–12 alone; four tiles)
[6-8] **Throwing a ball**. To reach a friend far away, throw the ball up and forward. Thrown flat, it lands short of them.
[6-8] **A garden hose**. Tip the hose up a little, and the water lands farther away. Point it straight up, and it falls near you.
[6-8] **A long jump**. A long jumper takes off up and forward, not flat. That keeps them in the air longer.
[6-8] **A frog**. A frog leaps up and forward to get far. A flat hop would be short.

### Spot the differences (activity S, PAGE12_ROTATION row 19)
- Scene: two pictures of a launch in the courtyard, side by side. In both, a child kneels behind the bottle at the chalk launch line, face behind the top, a grown-up (Ines) beside them, Mira and Pia behind the line, the lane empty, Coil on the flowerpot outside the lane. Six differences, none of them a safety behaviour or a character's fixed trait: the top's number on the head (45 and 10) and its straw's angle; one marker's place on the paving; the length of the tape launch line; Coil's antennae ("?" and "!"); a cloud; a window box on the wall. Line art to colour. Answer key upside down in small type at the foot.
[6-8] Spot 6 differences between the two launches. Circle them, then colour the page.

words: 6–8: see Self-check 4 (not a comic page). 9–12: 0.

budget: required: four everyday tiles (each ≤ 2 sentences, no brands, nothing unsafe to imitate: the ball is thrown to a friend who is ready, the hose sprays water, no one is aimed at), activity S tied to the idea (the straw's angle is one difference), in a story scene with the safe launch behaviour in both pictures. Optional: none. Fullness about 80 %.

## Self-check

1. **Story need.** Page 12, panel 21: Teo: "We name top 45!" and the caption "Top 45 went farthest. Teo's rocket lands in the far circle!" (contract `resolution_regex` matches). The set-ups come before the test: "far circle" (page 4, panel 2), "Top 10, top 45 and top 75" (page 5, panel 5), "Name your top first. No swapping!" (page 5, panel 7), repeated on page 10 in My choice ("Rosa's rule: name your top first"). If top 10 or top 75 had gone farthest, the children would have named that top; with "not sure yet" they could not name one. The ending works only with this result, and the caption gives its cause.
2. **Answer leak before page 11.** Every `scene:` line on pages 1 and 4–6 says what is hidden.
   - Cover and panels 1–12: no rocket on a straw (panel 8 and 9 show a bottle with top 45 and an empty straw pointing at the sky), no rocket in the air, no path, no marker; the cover's top number is turned away. The chalk circles are the game, not a result.
   - Guess cards (page 6 and the tick row on page 9): bottle and straw at 10°, 45°, 75° (the variable, by shape), never a path or a landing.
   - Pages 7–8: the rocket's nose is open in every figure; step 12 has a "?" over the lane and no flight; step 14 shows one 45 marker alone (contract `instruction_pages_may_show`); the round order "top 45, top 10, top 75" is the order of testing, not a ranking.
   - Pages 9–10: empty table, empty tick rows ("No marker is drawn farther than another"), empty chart, CER prompts with empty lines; the values are only in the upside-down grown-up block.
   - Words: no `answer.tokens` or `mechanism_tokens` match on pages 1 and 4–10 outside `[adult]` lines, scene lines included (`scratch/DY-1/s2b-r5-DY-1/check.py`: CHECK OK). Page 9 asks "Which marker is farthest: 10, 45 or 75?" without the word "top" so that no token can match. The mechanism ("up and forward", "stays up") is first said by Teo in panel 20, after the test.
3. **Guesses.** Mira, panel 10: "My guess: top 10." / "It points right at the far circle." (card 10; wrong). Teo, panel 11: "My guess: top 75." / "Real rockets point at the sky!" (card 75; wrong). Pia, panel 11: "My guess: top 45." / "It's the middle one of the three." (card 45; right, surface reason). The reader compares first (page 9: "Your guess: top 10, 45 or 75? Tick it again. What happened?"). Then Pia (panel 18, "Top 45's marker is farthest!", agrees with her guess), Mira (panels 19–20: starts to rub out "top 10", keeps it: "Pointing at it isn't enough."), Teo (panel 20, the why, consistent with his rocket guess being wrong: he now says up and forward, not up).
4. **Words** (`$P tools/wordcount.py content/DY-1/script.md`: WORDCOUNT OK, no FLAG; WARN only for the adult pages 2 and 3 over 300 words, which the brief allows: their fit is measured in mm below).

   | page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 6–8 | 11 | 0 | 0 | 52 | 50 | 60 | 0 | 0 | 47 | 13 | 52 | 53 | 80 | 96 |
   | 9–12 | 0 | 0 | 0 | 0 | 0 | 14 | 0 | 0 | 33 | 54 | 0 | 0 | 156 | 0 |
   | adult | 43 | 393 | 708 | 0 | 0 | 0 | 243 | 321 | 267 | 86 | 0 | 0 | 161 | 0 |

   Comic pages 4–6, 11, 12 are all ≤ 60; every bubble ≤ 8 words, every caption ≤ 15, every 6–8 sentence ≤ 12 and every 9–12 sentence ≤ 18 words. Pages 13 and 14 are not comic pages (tasks, science and tiles the grown-up reads aloud), so the 60-word page cap does not apply. Reading level of the 6–8 lines (Flesch–Kincaid grade, `check.py`, a rough syllable count): pages 4–6 and 9–14 between −1.1 and 2.3; the Explorer's Question (contract text, one sentence) 3.7.

5. **Budget** (`$P tools/page_skeleton.py scratch/DY-1/s2b-r5-DY-1/skel.md --out scratch/DY-1/s2b-r5-DY-1/skel --numbers 2,3,7,8,9,10`; the skeleton is generated from this script by `scratch/DY-1/s2b-r5-DY-1/mkskel.py`: every word of these pages at full type size, line height 1.35, the Grown-up check in its box, pictures as grey boxes: who's who 182 × 25.6, part tiles 182 × 30, parts strip 182 × 22, build steps 42 × 38, Try-it steps 42 × 24 (steps 9–15, 19, 20) and 42 × 12 icons (16, 17, 18, 21), the 9–12 table as a table, tick rows 182 × 30, chart 176 × 50; placeholders replaced by their values 12, 3, 7, 1.5, 4, 1, 1.3, 41, 1). **SKELETON OK.**

   | page | used mm of 267 | free | fits (the stop) | 10 % target |
   |---|---|---|---|---|
   | 2 | 232.1 | 34.9 mm (13.1 %) | yes | met |
   | 3 | 248.5 | 18.5 mm (6.9 %) | yes | missed by 8.2 mm |
   | 7 | 237.1 | 29.9 mm (11.2 %) | yes | met |
   | 8 | 261.1 | 5.9 mm (2.2 %) | yes | missed by 20.8 mm |
   | 9 | 253.1 | 13.9 mm (5.2 %) | yes | missed by 12.8 mm |
   | 10 | 198.0 | 69.0 mm (25.9 %) | yes | met |

   Comic and late pages (estimates, not measured): 1 about 70 %; 4–5 about 75 %; 6 about 80 %; 11 about 75 %; 12 about 80 %; 13 about 95 % (the launch safety block of Try this too is repeated in full); 14 about 80 %. Optional blocks in cut order: p5 Teo "Here a squeeze pushes air?" → p6 Coil "!" → p1 POE icons → p4 Pia's line → p11 Pia's "I'll roll a new one." → p12 caption "Mira keeps her guess." → p7 spare-strip row → p9 bottle row. No required or safety line is in this list. If page 8 overflows in an edition (translations run 10–30 % longer), the step pictures shrink first (now 42 × 24 mm); its safety lines are never cut. Page 10 has 69 mm free for page 9's What did you find? if page 9 overflows.

6. **Judge tensions.** D vs E: before page 11 the pictures show the three tops by their straw angles (the variable), the parts and the action, and a "?" over the lane; never a flight, a path or two tops' markers. H vs R: one recall sentence, Teo's "A push on a syringe went through water… and lifted a box!" (panel 8), no booklet named; the link-back prompt only in Ask, don't tell. K vs N: every range (3 to 7 m, 1.5 to 4 m, twice, within 1 m) is only in the upside-down What to expect on page 10; the steps say "Try it" and ask nothing that gives the result.
7. **No back and forth.** Page numbers printed: page 1 "Grown-up: page 2 first" (forward); page 2 "Essential: up to page 13", "Another day: page 14" (forward); page 6 "The steps are on the next page" (forward). Step numbers pointed to: page 2 "After step 8" (forward, page 7); page 7 "steps 2 to 6" (same page); page 8 "steps 10 to 15", "steps 9 to 18" (same page); page 9 "steps 9 to 18", "steps 19 to 21", "after step 17" (the facing page 8). No other page or step number is printed. `tools/check_pointers.py DY-1 --story content/DY-1/script.md`: no pointer to an earlier page.
   - Steps 1–8 (page 7): "Never point a straw at anyone.", the adult alternatives (stiff push; fiddly roll or fin), the fair-test line, the straw rows (loose; won't go in, with the L tops), the top-in-bottle row (tape round the cone; another bottle) and the spare-strip row, and the drawings, are on page 7.
   - Steps 9–21 (page 8): the GUIDANCE line "Anything that spins or flies is guarded and never aimed at a person.", the outdoor lane (12 × 3 m, nobody in it), one launcher, "Lane clear?" / "Clear!", everyone behind the launch line, kneel with the face behind the top and never above it, never look down a straw, nobody in the lane until the launcher's hands are off the bottle, nothing added to the nose, no pump, no stamping, and the Stop line with what the grown-up does, are on page 8 with the drawings. The fair-test line, the round order, the 9–12 count table (step 17) and all eight help rows (the open nose first) are on page 9, which faces page 8.
   - Try this too (page 13): the set-up (outdoors, the lane, the launch line, the markers), the GUIDANCE line and every launch, nose and Stop line, and the stiff-push alternative, are printed again in full with it; the 9–12 new strip says who cuts it and that the scissors stay with the grown-up.
   - The guess is repeated on page 9 ("Tick it again"); Rosa's rule is repeated on page 10 with My choice; the 9–12 Logbook on page 10 has its own spaces for the three middle values.
8. **Placements against the CAD** (retro R6, C): step 1 straw flat end first into the top's straw hole, to its stop (`socket_entry`, `socket_bottom_straw_stop`; 75 mm out, rounded tip out); steps 7–8 and 19–20 one hand on the neck, the top cone tip first into the mouth with a twist (`cone_tip`, `hold_bottle_neck_when_loading`, print notes "twist and pull a top while the other hand holds the bottle's neck"); step 9 the bottle's front at the launch line, the arrow on the head down the lane (`bottle_front`, `arrow_tip`, assembly "arrow pointing down the lane (+x)"); step 10 fins first until the back end rests on the flat facet (`facet`); the face behind the top and never above it (`launcher_face_zone`). Variants (`parts.json`, `oracle.json` variants): L tops (help row and test fit, `fit_variants.3mf`, letter L on the cone's tip), tape round the straw's end, tape round the cone, a new rocket rolled looser: each named with its route on pages 2, 7 and 9. `assembly_checks.json` does not exist in `cad/`; the placements were taken from `features.json` and `print_notes.md`. No `{{cad:…}}` placeholder is left.
9. **Numbers against the model** (retro R6, D): story circles 1.5, 2.5 and 4.5 m from the launch line (`story_circles_drawn`); panel 14 the open-nose rocket about half a metre out (`open_nose_top45` 0.12–0.84 m); panel 18 markers at about 4.5, 2.5 and 2.2 m (nominal 4.55, 2.53, 2.18); the shed roof about 2 m against top 75's rise of about 2.3 m (`flight.top_75.apex_m` 2.35); page 13 diagram heights 0.3, 1.4, 2.3 m (`apex_m`) and forward speeds 6.7, 4.8, 1.8 m/s; the lane {{oracle:lane_len}} m against the farthest landing 11.46 m; the chart's 0–40 heel-to-toe steps against 7 m at about 20 cm a step (an assumption, marked "about").
10. **Bought and home items** (retro R6, E): the bottle (any thin 500 ml water bottle; the grown-up checks it in the test fit; won't fit: another bottle; slips: one layer of tape round the cone; cracked: another bottle); paper (3 strips of 100 × 60 mm and 9 tent markers, cut by the grown-up the day before with the scissors kept by the grown-up; a lost or torn rocket uses a spare strip; Try this too 9–12 asks the grown-up for one more strip); tape (about 2 m: 25 cm a rocket, 1 m for the launch line; paving, not grass, so it sticks); a pencil (the numbers on the markers).
11. **Leak and contract check** (`.venv/bin/python scratch/DY-1/s2b-r5-DY-1/check.py`: CHECK OK): no answer or mechanism token on pages 1, 4–10 outside adult lines (scene lines included); no banned glossary word on any page but 2–3; every `required_lines`, `adult_prep`, guess, setup, recall (once), resolution, Next Pull, failure-row, variant and `measurements.booklet_regex` on its page (placeholders replaced by their values); every `science_statements` text verbatim on page 13; the Explorer's Question as in the contract; no page number pointing back; panels 1–22 in order.

## Contract changes made in stage 2B
- `home.needed`: pencil added (from Nice to have); paper "3 strips … (2 spares; Try this too 9–12: one more)"; tape "about 2 m in all". `home.nice`: "coloured pencils or felt pens".
- `science_statements.why_75`: "Top 75 sends it mostly up. It stays up for a long time but moves forward slowly." (stage 2A's truth table keeps its id; the facts are the same: flight 1.34 s, forward speed 1.8 m/s).
- `next_pull.text`: the windmill in Rosa's flowerpot on the bench (regex unchanged).
- `page_plan` 8, 9, 10 and `required_lines.not_sure` (page 9, unchanged after the moves): Try it steps 9–21; page 9 fair test with round order, 9–12 table, help box, What did you find; page 10 My choice, 9–12 Logbook, What to expect.
- `contract_note`: one line listing these. The spec mirrors them (§8, the truth table, the Judgement calls in §14), and its second "Pages:" line is removed.

## Judgement calls
- Judgement call: Try it is steps 9–21 in three rounds (top 45 in steps 9–18, then steps 19–21 swap and repeat for top 10 and top 75), not the stage-1 steps 9–18, because stage-1 steps 7, 17 and 18 held two or three actions each (BUILDER rule 14); "Do steps 9 to 18 with this top" points only to steps on the same page.
- Judgement call: the grown-up takes off and keeps the bottle cap (page 3, You do), and build step 7 is "Hold the bottle by its neck with one hand", because "unscrew the cap, give it to the grown-up" was two actions and the cap is a small part the grown-up keeps anyway.
- Judgement call: a tape fin is a finger-long piece of tape wrapped round the back end with its two ends pinched together, not "tape folded over one end", because tape folded over the open end would stick inside the tube and stop it sliding onto the straw.
- Judgement call: the lane is on paving or hard ground, not grass, because tape does not stick to grass and paper tent markers fall over in it.
- Judgement call: pencil moves from Nice to have to Needed (contract `home`), because the three middle markers left on the ground can be told apart only by the number written on them; recording stays "say it or write it".
- Judgement call: the colouring pens are "felt pens" in the Nice to have row, because the glossary keeps "marker" for the paper markers (one word per idea).
- Judgement call: the test fit has no rocket-on-straw check and the paper job makes 3 strips, because that fit is printed to printed with no variant (worst case 0.7 mm clearance in the CAD fits table), the help row "Rocket won't slide onto the straw" covers it, and the check pushed page 3 past 267 mm.
- Judgement call: the fair-test line with the round order, the 9–12 count table and the help box sit on page 9, facing the Try-it steps, and "What did you find?" follows them on page 9; My choice moves to the top of page 10, beside the CER Claim, because page 8 is full with the launch safety lines repeated in full (contract `required_lines.not_sure` stays on page 9; page_plan 8–10 updated).
- Judgement call: the Stop line stays on page 8 with the steps (page 8 at 261 mm, the 10 % target missed by 21 mm), because a Stop line is safety and is printed where the launches are.
- Judgement call: why_75 reads "Top 75 sends it mostly up. It stays up for a long time but moves forward slowly." (contract and spec), because the glossary bans "longest" as a synonym of farthest and precheck would fail page 13.
- Judgement call: the windmill of the Next Pull stands in Rosa's flowerpot on the courtyard bench, not on a balcony rail, and Coil sits on that flowerpot outside the lane, because a balcony is a height pages 2–3 would have to name, and nobody, snail included, sits in the lane during a launch.
- Judgement call: Teo's recall sentence is split over two bubbles ("A push on a syringe went through water…" / "…and lifted a box!"), because the contract sentence has 11 words and a bubble holds at most 8.
- Judgement call: 22 panels (12 + 10), as the contract, not the brief's 20, because the result, Mira's kept guess, Teo's why, the game and the Next Pull need five panels on page 12, and five panels a page passed in MA-2 and OP-1.
