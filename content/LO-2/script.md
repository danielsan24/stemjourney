---
exp_id: LO-2
title: "Counting Without Fingers"
stage: 2B script (s2b-r9-LO-2, 2026-12-13); 2C fixes s2cf-r9-LO-2 (judges/logs/LO-2/script_review_fixes.md)
reading_scope: 9-12 alone (a younger sibling turns the crank and says "one!")
pages: 14   # booklet_format.py LO-2
panels: 20   # 12 before the instructions (p4-6, 4 each), 8 after (p11-12, 4 each)
source: experiments/LO-2/contract.json, spec.md, content/LO-2/premise.md; stage-1 skeleton scratch/LO-2/s1-r9-LO-2/skel.md. Stage 2A CAD (experiments/LO-2/cad/) runs at the same time and wins: `{{cad:…}}` placeholders are filled by the 2C fixer from cad/features.json, parts.json, assembly_checks.json and dist/print/LO-2/HOW_TO_PRINT.md.
---

# LO-2 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `note:` are not counted. This is a 9–12 episode (spec §1): the child reads alone; text the grown-up reads aloud is tagged `[adult]`. A younger child may turn the crank and say "one!".

One word per idea (contract `glossary`): **turn** (one full turn of the crank, arrow back at the dot; never rotation, revolution, cycle); **shows 1 / shows 0** (never on/off, bit, digit); **worth** (only from page 11; never place value, weight, power); **wheel 1** to **wheel 4** (wheel 1 sits on step 1, next to the crank; never gear, Geneva, digit wheel); **counter** (never computer, adder); **base**, **crank**, **knob**, **pin**, **step**, **dot**, **arrow** (the arrow cut in the top of each wheel's pin points at the child; the wheel shows the digit nearest it; the knob has its own arrow, set on the dot). No pointer on the base. **Tag** = the card tied to Signora Rosa's tin. **Dial** = the tin's two number wheels, 0 to 9 each (not counter wheels; the dial is always "the dial", never "the wheels").

**Layout and reading order (held everywhere, from the CAD `features.json`, `print_notes.md` Assembly 1):** seen from the child's side, the crank is at the left; wheel 1 and wheel 2 sit in the front row, left to right after the crank; wheel 3 stands behind wheel 2 and wheel 4 behind wheel 1, higher (steps 6 / 11 / 16 / 21 mm). The numbers 1 and 2 are on the front rim, 3 and 4 on the back rim. Each wheel is read at the arrow on top of its pin (a 1 shows a little left of it, a 0 a little right). The wheels are not in one row: every table and the tag list wheel 4, wheel 3, wheel 2, wheel 1 by name and step number, never "as the wheels sit". Lift-off: a wheel is held down by the wheel above it, so wheels come off 4, 3, 2, 1 and go back 1, 2, 3, 4.

**Turning line for the child (the same words every time, nothing shortened), pages 7, 8, 9 and 14; the Stop line of page 3 in full on pages 7, 9 and 14:** "One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels."

Held on every roof panel (judge F reads the comic as modelled behaviour): the club works at the low table in the middle of the roof terrace, far from the railing; Signora Ines sits at the table within arm's reach. The railing is chest-high with a fine mesh; nobody climbs, leans over or sits on it. The printer appears only in the Hum Room (panel 6), the children at the door, away from it. No tool appears in any panel. The tin is opened only with its dial, never forced.

Before page 11 no picture shows the counter at any reading past turn 0 except the planned wrong start of panel 7 (a single close-up of one wheel showing 1, no turn count), and no table row past turn 0 is filled.

Judgement call: MA-3's last panel has Signora Rosa set "a small box of old gear wheels" on the party table and ask "Can wheels count without fingers?". Panel 1 picks up the same box on the roof terrace, a few days later, and her question; the box's old wheels are called "old clock-shop wheels" in the caption and never "gears" by a child (glossary).
Judgement call: the step order follows the stage-1 skeleton (base, crank, then wheels), but the planned failure is made the reader's own: build steps 3–5 put the wheels on "as they come" with no word about 0, and Try it (step 6) turns 4 full turns and asks to look at wheel 4. If a wheel started on 1, the reader meets Mira's "4" for themselves; step 7 then sets every wheel to 0. The step text does not explain it.
Judgement call: pause point "after step 9" (contract `adult_prep.pause_point`): step 9 is the check that the counter is at turn 0, so a pause leaves it set and ready.
Judgement call: no `fit_variants.3mf` line: the fit fixes are tape and pencil lead (contract `variants`), not a tighter or looser part. If 2A prints fit variants, the 2C fixer adds it to the test fit.

+++ page cover

## Page 1 — cover

Blocks:
- Title (big): **Counting Without Fingers**
- Cover picture: scene: the roof terrace, the low table in the middle, far from the railing. On the table the printed counter: the base with its four rising steps, four wheels and the crank with its round knob; the arrows on the pins are hidden behind Pia's hand and Teo's sleeve, so no reading shows. Beside it a small old tin with a two-number dial and a paper tag tied to it: four circles, dark, light, dark, dark. Mira, Teo (the Looker round his neck) and Pia lean in; Signora Rosa smiles behind the tin; Signora Ines sits at the table. Coil on the tin's lid, antennae "?". hidden: no wheel reading, no number on the tag, the dial's numbers turned away.
- Explorer's Question (magnifier box):

[9-12] How can wheels that only show 0 and 1 count?

- Facts strip (adult helper):

[adult] Ages 9–12 · Difficulty 2 · 55 min · Print about 1.6 h, about 51 g (model estimates) · From home: a pencil and paper · Builds on: Adventures 33 and 34 (secret wheel, lentil board); recap on page 5 · Grown-up: start with the Grown-up check.

- POE icons: Guess · Watch · Explain.

words: see wordcount.

budget: required: title, cover without a reading, Explorer's Question, facts strip. Optional: POE icons (priority 1). Fullness about 65 %.

+++ page bom adult

## Page 2 — What you need + Grown-up check (adult helper)

Blocks:
- **Who's who** strip: Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour.
- Part tiles (pictures from `parts.json` when 2A writes it): ×1 **base** (four steps numbered 1 to 4, a pin on each step with an arrow on its top, the crank pin at the left and its dot) · ×1 **crank** (round knob, arrow) · ×4 **wheel** (all the same; 1 0 1 0 cut round it). Sizes: base 122 × 100 × 30 mm · crank 39 × 30 × 33 mm · wheel 43 × 43 × 8 mm. One size only: no S, M or L.

[adult] **Needed:** pencils, 1 · paper, 1 A4 or Letter sheet. **Top-up:** none; nothing has to be bought.
[adult] **Nice to have:** coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 35) · markers (map and page 14) · a yoghurt pot (keep the parts) · tape, about 5 cm, only if a wheel wobbles.

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13, except Try this too, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 9: leave the counter on the table with every wheel at 0, out of reach of younger children; after the pause, go on with step 10.
[adult] **Times:** print a day ahead, about 1.6 h, about 51 g (model estimates); the day before 7 min (clear the prints 2, test fit 5); get ready 3 min; session 55 min; clean-up 3 min. For 9–12; a younger child can turn the crank while the older one reads.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. No electricity is used in the session. Print files: `dist/print/LO-2/`. Bed 220 mm or more: `bed_220mm/`, 1 plate. A1 mini: `bed_180mm/`, 1 plate.
[adult] **Clear the prints (2 min):** peel off loose strings with your fingers only, never a blade. Run a finger round the five pins of the base and the slots of each wheel: they must feel smooth.
[adult] **Test fit (5 min), right after printing,** so a reprint is done before session day. Put the crank on its pin at the left, arrow at the dot. Put wheels 1, 2, 3 and 4 on their steps, digits up; turn each until it drops, 0 at the arrow on its pin. Turn the crank 16 full turns, extra slowly at turns 8 and 16: every wheel moves without a jam, and at the end all four show 0 again. Lift wheel 4, then 3, 2, 1 off and put them back. A wheel wobbles: one turn of tape round its pin. Stiff turning: rub pencil lead on the pin and the slots. **A new part is printed before the next session, never during it.**

note: `test_fit_turns` regex "turn the crank 16 full turns" matches. Tape: one turn round an 8 mm pin is about 3 cm; "about 5 cm" leaves an overlap (contract `home`). The adult is told 16 here; that is not an answer token, and the child does not read page 2.

words: 0 (adult page).

budget: required: whoswho, bom, needed, nice, Plan (Try this too excluded, pause point), times, printer_adult, print pack, clear_prints, test_fit (tape and pencil lead), reprint_before_next. Optional: part sizes (priority 1). Measured with page_skeleton (Self-check 5). Fullness at most 85 % (at least 8 % free, lesson 90).

+++ page bom adult adult2

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Get ready (3 min), on the day.** Clear a table indoors. Put out the base, the crank and the four wheels in a pile, a pencil and the paper. Do not tell the child how often the wheels change.
[adult] **Stay with your child for the whole session.** **You do:** print and test the counter, read the steps aloud if asked, ask questions, set a wheel that will not drop and put the counter away. **The child does:** guesses, puts the wheels on, turns the crank, fills in the table, finds the rule and reads the tag.
[adult] **Turning.** One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels. Before a wheel is lifted, the crank stops and no hand is on the knob. Each wheel holds down the one below: lift wheel 4 first, then 3, 2, 1. At turns 8 and 16 every wheel moves at once: turn extra slowly.
[adult] **Check before every session:** the base and its five pins, the crank and each wheel's slots. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.
[adult] **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.
[adult] **Younger children in the house (under 3):** a snapped pin, a cracked piece of the crank or a wheel, or used tape is a choking danger. Bin it at once, and store the counter out of their reach, in its pot, after the session. Every printed part is at least 30 mm across.
[adult] **It works for every child.** A child who cannot hold and turn at once turns the knob while you hold the base. A child who cannot write says each 0 and 1, and you write it.
[adult] **In the story,** the children work on the roof terrace with Signora Ines. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing.
[adult] **Clean-up (3 min):** turn until every wheel shows 0. Keep the counter in one piece in a pot, out of reach. Keep the paper with the table. Broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child turn, read and write; do not take over. Before turning, ask: "After how many turns will wheel 4 first show 1? Why?" A surprise? Let it surprise; smallest hint: "What did every wheel show before turn 1?" Let the child explain first, before the science page. Link back: "How many ways down had the lentil board?" Next week, ask: "How would you count to 31 with wheels?"

note: the five Ask-don't-tell prompts: do not take over; a prompt for the guess; let it surprise, then the smallest hint; child explains first; one link back and one later recall. No answer word here. `story_hazard`: the comic's only hazard is the roof terrace railing (no water, tool, heat or height a child uses). `small_parts`: "Younger children in the house" + "snapped pin" within 80 characters + "out of their reach" within 200. `stop_condition`, `inspect`: base, pin, crank, wheel in one sentence each.

words: 0 (adult page).

budget: required: get_ready, supervision, who_does, turning (with the jam rule, load_steps[1]), inspect, bin_broken, stop_condition, small_parts, printed_30mm, cannot_do, story_hazard, clean_up, keep_parts, ask_dont_tell. Optional: none. Fullness about 65 % (at least 8 % free, lesson 90).

+++ page comic

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The roof terrace, afternoon. At the low table in the middle, far from the railing, Signora Rosa sets down a small cardboard box of old clock-shop wheels (brass, all sizes). Mira, Teo and Pia sit at the table; Signora Ines sits beside them, within arm's reach. The railing is far behind; nobody near it.
caption: "Signora Rosa brings old wheels from her clock shop."
- Signora Rosa: "For your club!"

### Panel 2
scene: Pia lifts a small square tin from the bottom of the box. On its lid, a dial of two number wheels, each 0 to 9, set to 0 0. The lid is shut. Signora Ines at the table.
caption: "At the bottom: a locked tin. It won't open!"
- Pia: "The lock has two number wheels."

### Panel 3
scene: Close-up, larger: a paper tag tied to the tin. On it, in old handwriting, the words of the caption, and below them four circles in a row: dark, light, dark, dark. Coil sits on the tin's lid, antennae "?". Signora Rosa shrugs.
caption: "The tag says: “The number is what the wheels say.”"
- Signora Rosa: "I never knew what the circles mean!"

### Panel 4
scene: Teo reads the tag through the Looker; Mira, Pia and Signora Ines lean in. The caption sits in the Explorer's Question magnifier box.
caption: "Four circles, not numbers."
- Teo: "Which wheels? The tag has no numbers!"

note: setups `tag` ("The number is what the wheels say") and `dial` ("two number wheels", "dial") are on page 4. Named aloud by panel 8: Signora Rosa (1), Pia (2), Coil (3, caption), Teo (4), Mira and Signora Ines (6, caption; 8). The dial shows 0 0 in every panel before page 12.

words: see wordcount.

budget: required: hook (Rosa's box, the locked tin, its two-number dial, the tag with four circles), Coil named in a caption, Explorer's Question. Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: At the table, Mira holds up her Logbook, open at a drawing of the lentil board: rows of pins, one lentil's zigzag path. Teo and Pia look. Signora Ines at the table.
caption: "The lentil board! At each pin, a lentil went left or right."
- Mira: "Left or right! Two ways!"

### Panel 6
scene: The Hum Room. Signora Ines stands at the printer; Mira, Teo and Pia wait at the door, away from it. On the bed: flat parts, a long base with steps and four round wheels.
caption: "Signora Ines prints a counter with four wheels."

### Panel 7
scene: Back at the low table. Close-up of one wheel in Pia's hand: round its edge, four cut marks 1, 0, 1, 0. Teo points at the marks. The other three wheels lie in a pile, marks turned away.
- Pia: "Each wheel only says 0 or 1."
- Teo: "How can 0 and 1 count?"

### Panel 8
scene: The tin with its two-number dial (0 0) lies on the table. Mira lays the tag beside her Logbook and draws four boxes under the four circles. Signora Ines points at a dark circle, then a light one. Coil at the edge of the table.
caption: "Signora Ines: a dark circle is 1, a light one is 0."
- Mira: "So the tag says 1 0 1 1."

note: recall sentence on page 5 verbatim (14 words, a caption). Setup `dark_is_1` matches. "1 0 1 1" is the tag read with the setup, not the answer (the answer is the turn, 11); the regex `resolution_regex` needs "11" within 200 characters, which page 5 does not have.

words: see wordcount.

budget: required: recall, Ines prints the counter (children at the door), wheels show only 0 or 1, dark is 1. Fullness about 80 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: The counter stands built on the low table, crank at the left, wheel 1 and wheel 2 in front, wheel 3 and wheel 4 higher behind them; Pia's hand reaches for the knob. Teo holds his fist out and her hand stops. Teo holds up the "1 turn" card. Signora Ines smiles at the table. The arrows on the pins are hidden by the cards.
- Teo: "Wait! Guess first!"
- Teo: "When will wheel 4 first show 1?"
- Teo: "My guess: after 1 turn."
- Teo: "One crank turns them all at once."

### Panel 10
scene: Mira holds up the "4 turns" card and counts the four wheels with her pencil.
- Mira: "My guess: after 4 turns."
- Mira: "Because there are 4 wheels."

### Panel 11
scene: Pia holds up the "8 turns" card and points at wheel 4 on the highest step, at the back.
- Pia: "My guess: after 8 turns."
caption: "Wheel 4 sits on the highest step, at the back."

### Panel 12
scene: Teo turns to the reader, fist out. Behind him Mira and Pia hold their cards; Signora Ines at the table. The arrows on the counter's pins are hidden behind the cards.
- Signora Ines: "What do you think will happen?"
- Teo: "Your turn. Guess first!"

### Guess first! (box under panel 12; 9–12 alone)
[9-12] When will wheel 4 first show 1?
- Three choice pictures (contract `choice_sets`), differing by shape: card-1turn (the crank with one curved arrow), card-4turns (four curved arrows in a row), card-8turns (eight curved arrows in two rows of four); a fourth empty card with "?" for your own number. A small word under each: "1 turn", "4 turns", "8 turns", "my number".
[9-12] Pick a card, or write your own number. Say it or write it.
[9-12] My guess: after ___ turns, because ___.

note: the three guesses give surface reasons (all the same wheel; four wheels; the highest step, at the back), none states the mechanism. Guess regexes match: Teo's "after 1 turn" + "same wheel" (bubble and caption, within 80 characters in the rendered page; if the 2C fixer finds the gap too long, Teo's bubble becomes "My guess: after 1 turn." and the caption keeps "same wheel"); Mira's "after 4 turns" + "there are 4 wheels"; Pia's "after 8 turns" + "highest step". Arc 6 beat: Teo stops the build to guess first.

words: see wordcount.

budget: required: Teo "Guess first", three guesses with "My guess:" and a surface reason, picture choice, own number, sentence with a reason. Fullness about 80 %.

+++ page build

## Page 7 — Build the counter (steps 1–6) + Try it

### Turning strip (grown-up reads aloud)
[adult] A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

### Steps (2 × 3 grid; each picture shows what the earlier steps left)
[adult] **1.** Lay the base flat, numbers 1 and 2 towards you, the crank pin at your left.
[adult] **2.** Put the crank on the pin at the left, arrow on the dot.
[adult] **3.** Put a wheel on the pin of step 1, digits up. Turn it gently until it drops all the way down.
[adult] **4.** The same with a wheel on step 2, next to wheel 1.
[adult] **5.** The same on step 3, behind wheel 2.
[adult] **6.** The last wheel on step 4, behind wheel 1, the highest.
[adult] **Try it.** Turn the crank 4 full turns, arrow back on the dot. Look at wheel 4.
[adult] Won't drop? Turn it a little until it drops. Never push hard. Hard to line up? Your grown-up sets it.
[9-12] What does wheel 4 show? ___

### If it doesn't work (`::: fix`)
[adult] **The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
[adult] **A wheel rubs its neighbour?** Push each wheel all the way down on its own step.
[adult] **A wheel wobbles?** The grown-up puts one turn of tape round its pin.
[adult] **Stiff turning?** The grown-up rubs pencil lead on the pin and the slots.
[adult] **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.

note: one wheel per step (steps 3–6); Try it is an unnumbered line under the grid (2 × 3 grid plus one line; page 7 has the least room, stage 1: 56 mm free). Places from the CAD, to be filled by 2C: step 1 `{{cad:base_orientation}}`; step 2 `{{cad:crank_pin}}` (the crank goes on from above, arrow up); steps 3–6 digits up, turned until it drops all the way down (filled by 2C from print_notes Assembly 3; a wheel can drop with 1 or 0 at its arrow, which keeps the planned failure). Try it is the planned failure (spec §3): a wheel straight from the bag may start on 1; the step text does not explain it. The jam row is `load_steps[1]` (stop, turn back, hands off the knob, then lift). Pictures (follow features.json): 1 base from above, crank pin at the left, steps 1 and 2 in front, 3 behind 2, 4 behind 1; 2 the crank going on, arrow at the dot; 3 a wheel dropping onto step 1; 4 onto step 2; 5 onto step 3; 6 onto step 4; Try it: a hand turning the knob, curved arrow "×4", an eye on wheel 4 (its reading hidden by the eye icon).

words: see wordcount.

budget: required: turn_p7, steps 1–6 one action each with the won't-drop alternative, Try it, fix box (jam, rub, wobble, stiff), Stop line in full. Optional: "What does wheel 4 show?" line (priority 1). Stage 1 measured 210.7 mm. Fullness about 85 %.

+++ page build

## Page 8 — Count with the wheels (steps 7–10)

[adult] A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

### Your guess (the three card pictures again, the same as under panel 12)
[9-12] Your guess: after 1, 4 or 8 turns, or your own number? Tick your card again.

### Steps (row of 4)
[adult] **7.** Crank arrow not on the dot? Lift the crank off and put it back, arrow on the dot.
[adult] **8.** Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops.
[adult] **9.** Check: all four wheels show 0. This is turn 0.
[adult] **10.** Turn the crank one full turn, arrow back on the dot. Say "one!" At turns 8 and 16 every wheel moves at once: turn extra slowly.
[adult] After each turn, write 0 or 1 for each wheel in the next row. Do step 11 again, up to turn 16.
[adult] Lifting a wheel? Stop turning first. No hand on the knob.

- Table: columns **turn** | **wheel 4** (step 4) | **wheel 3** (step 3) | **wheel 2** (step 2) | **wheel 1** (step 1). Beside it a small plan of the base from above: crank, 1, 2 in front; 4, 3 behind. Rows turn 0 (0 0 0 0 printed), turns 1 to 8 empty.

note: step 8 is the `failure_rows[0]` recovery made a step (regex "turn it until 0 is at the arrow"), with the CAD lift order. Step 7 sets the crank first by lifting it (turning it back through its middle third would move wheel 1), so the wheels set to 0 in step 8 stay at 0. Pause point after step 9 (page 2). The lifting line is `load_steps[1]`. A younger child may do step 10 and say "one!". Pictures: 7 the crank lifted and put back, arrow on the dot; 8 wheel 4 lifted first, then a wheel turned, 0 at the arrow on its pin; 9 four wheels, each 0 at its arrow; 10 a hand on the knob, one curved arrow, "one!". The table is vertical (turns down the side) so the 17 rows fit the two pages and the tag's labelled boxes (wheel 4 to wheel 1) match the columns.

words: see wordcount.

budget: required: turn_p8, guess repeated, steps 7–10, table turns 0–8 (turn 0 filled with 0s). Optional: the lifting line (priority 1; it is also in the fix box of page 7, so cut only if page 7 faces it). Stage 1 measured 167.0 mm. Fullness about 70 %.

+++ page build

## Page 9 — Keep counting (steps 11–13)

[adult] A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.**

- Table, continued: columns **turn** | **wheel 4** (step 4) | **wheel 3** (step 3) | **wheel 2** (step 2) | **wheel 1** (step 1); rows turns 9 to 16, empty.

### Steps
[9-12] **11.** Ring each turn where a wheel changes. Wheel 1 changes every ___ turn. Wheel 2 every ___ turns. Wheel 3 every ___ turns. Wheel 4 first shows 1 at turn ___.
- The tag picture, the same as in panel 3: four circles, dark, light, dark, dark, with four empty boxes under them and a label over the boxes: "wheel 4 · wheel 3 · wheel 2 · wheel 1".
[9-12] **12.** A dark circle is 1, a light one is 0. Write the tag's circles in the boxes.
[9-12] Find the same four in your table. At which turn? ___ That is the tin's number.
[9-12] **13.** Your own number (you choose), from 1 to 15: find it in your table. Draw its four wheels here.
- Four empty circles under "my number: ___".

### If it doesn't work (`::: fix`)
[adult] **Wheel 4 shows 1 after only a few turns?** Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops. Count again.
[adult] **Lost count?** Turn on until all four wheels show 0 again. That is turn 16, the same as the start.
[adult] **The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
[adult] **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.

note: steps 11 and 12 are 9–12 reading tasks, not machine actions; each has one action word (ring; write) and the following question lines are prompts. The tag order (left to right = wheel 4 to wheel 1) is printed above the boxes, so the child needs nothing from page 5. Setup `tag` appears again here (step 12). `own_choice` regex "your own number (you choose)" matches. Every `contract.failure_rows` entry has a row on page 7 or 9: designed (9), jam (7, 9), rub (7), wobble (7), stiff (7), lost count (9). Pictures: the tag; four empty circles. No filled table row past turn 0.

words: see wordcount.

budget: required: turn_p9, table turns 9–16, step 11, step 12 (tag), step 13 own number, fix box. Stop row required, in full (never cut). Stage 1 measured 175.2 mm. Fullness about 75 %.

+++ page build

## Page 10 — What did you find? + Logbook

- Table: "Wheel 4 first showed 1 after…" | 1 turn | 4 turns | 8 turns | my number ___ — rows **my guess** (tick it again) and **what I saw** (tick).
[9-12] My guess was ___ turns. What I saw: turn ___. Was your guess right?
[9-12] "Not sure yet" is a real answer. Write what you are not sure about.

### Each wheel on its own
[9-12] Find the turn where only wheel 1 shows 1: ___. Only wheel 2: ___. Only wheel 3: ___. Only wheel 4: ___.
- The tag picture again, small: four circles, dark, light, dark, dark.
[9-12] The tin's number (dark is 1, light is 0): ___. Which of these turns add up to it? ___

[9-12] **Show someone** your table. Ask them to guess first when wheel 4 shows 1.

### 9–12 Logbook
[9-12] **Claim:** What did you see? Write it. ___
[9-12] **Evidence:** Which rows of your table show it? Copy the turn numbers here: wheel 2 changed at ___, wheel 3 at ___, wheel 4 at ___.
[9-12] **Reasoning:** Compare when wheel 2 changes with when wheel 1 changes. Then wheel 3 with wheel 2. What do you notice? ___
[9-12] **Someone says:** "Four wheels can only count to 4." Which of your rows answer them? ___

### What to expect (`::: grown-up`, printed upside down; grown-up reads after the count)
[adult] Wheel 4 first shows 1 at turn 8. 1 0 1 1 is turn 11. Turn 15 is 1 1 1 1. Turn 16 is 0 0 0 0, the same as the start. If wheel 4 showed 1 sooner, a wheel did not start at 0.

note: the Logbook gives prompts and empty lines only, with its own spaces for every number the Reasoning needs, and says which columns to compare. "What to expect" holds the only result text before page 11, in a grown-up box, upside down; measurements `wheel4_first`, `tin_number`, `all_ones`, `rollover` match (step simulation `count.py`, contract `model_checks`). The tag is drawn again on page 10 with the dark = 1 rule, so nothing points back to step 12. Page 10 has no counter action (no turning, no lifting), so it needs no turning or Stop line. The counter-claim "Four wheels can only count to 4" echoes Mira's surface reason, not the answer.

words: see wordcount.

budget: required: guess_vs_result table, each wheel on its own, show_someone, Logbook + CER + counter-claim, What to expect. Optional: "Not sure yet" line (priority 1). Stage 1 measured 139.5 mm. Fullness about 70 %.

+++ page comic

## Page 11 — comic part 2 (panels 13–16) + Why it works

### Panel 13
scene: The low table on the roof terrace; Signora Ines at the table. Pia turns the knob, one hand holding the base flat. Close-up beside it: wheel 4 shows 1. Mira jumps up, her "4 turns" card high. Teo counts on his fingers: 4.
caption: "After 4 turns…"
- Mira: "Wheel 4 shows 1! I was right!"

### Panel 14
scene: Teo looks through the Looker at Mira's table, at the turn 0 row: wheel 3 has a 1 written in it. Pia's hand is off the knob. Mira stops mid-cheer.
- Teo: "Look at turn 0."
- Teo: "Wheel 3 already showed 1!"
- Pia: "Oops. Not a fair start."

### Panel 15
scene: Three small pictures in a row: hands lifting wheel 4, then 3, 2, 1, and setting each back with 0 at the arrow on its pin; the counter at 0 0 0 0; the table filling turn by turn, with wheel 4's column shortened to turns 0, 1, …, 7, 8 and a big 1 at turn 8. Signora Ines at the table.
caption: "All set to 0. Count again."
- Pia: "Turn 8! Wheel 4 shows 1."
- Pia: "My guess was right!"

### Panel 16
scene: Mira's Logbook open at "Best Wrong Guesses"; she writes "4 turns" there, smiling. Teo points at the table: rings at turns 2, 4, 6 in wheel 2's column. Coil on the table edge, antennae "!".
- Teo: "Wheel 2 waits for two changes."
- Mira: "Each wheel is twice as slow."
- Teo: "Not all together! Now I know why."

### Why it works (9–12 reads alone)
[9-12] Each wheel changes once for every two changes of the wheel before it.
[9-12] So alone, wheel 1 is worth 1 turn. Wheel 2 is worth 2, wheel 3 is worth 4 and wheel 4 is worth 8.
[9-12] Your table: did wheel 4 first show 1 at the turn you guessed?

note: the failure (panel 13: wheel 3 started on 1, model `count.py` start 0100 → wheel 4 at turn 4), the clue (panel 14, Teo the noticer, the turn 0 row), the retry (panel 15), the cause in children's words (panel 16, Teo and Mira, who have just seen it). Teo's "same wheel" guess is answered by wheel 1 changing every turn while the others wait (panel 16). Mira's "4" seemed right only from a wrong start; she keeps it on Best Wrong Guesses (arc 6). Pia's surface reason is right only by luck: page 13's science gives the real cause. Science statements `half_as_often` and `worth` verbatim. Mechanism tokens ("once for every two", "twice as slow") first on this page, spoken by children who have just seen it.

words: see wordcount.

budget: required: panels 13–16 (failure first, clue, retry, cause named), Why it works (two statements verbatim). Optional: "Your table" line (priority 1). Fullness about 85 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: The low table. Mira holds the tag beside her table; her finger is on the row for turn 11, which reads 1 0 1 1. Pia turns the knob with one hand flat on the base; the counter shows 1 0 1 1. Signora Rosa and Signora Ines lean in.
caption: "Dark, light, dark, dark is 1 0 1 1."
- Mira: "1 0 1 1 is turn 11!"

### Panel 18
scene: Signora Rosa turns the tin's dial to 1 and 1. The lid springs open. Inside: a small brass key tag stamped with a shop sign. Rosa's hand is at her mouth, delighted.
caption: "The dial at 11. Click!"
- Signora Rosa: "The key tag of my first shop!"

### Panel 19
scene: Pia turns on, one turn at a time, one hand flat on the base; the counter shows 1 1 1 1, then all four wheels click back to 0 0 0 0. Teo writes 16 in the table, laughing. Signora Ines at the table.
fx: "Click-click-click-click"
- Pia: "Turn 16: back to 0 0 0 0!"

### Panel 20
scene: Packing up at the low table. The sun comes out; the railing's shadow, a row of thin stripes, slides across the terrace floor towards the table. Coil sits in the shadow's path, antennae "…". Teo points at the stripes from his seat; Signora Ines beside him. Nobody goes to the railing.
caption: "The railing's shadow moves across the floor."
- Teo: "Could the sun be a clock too?"

note: panel 17 is the story return: the tag's circles are read with the child's own table (resolution regex "1 0 1 1 … turn 11"). If the result were different (say wheel 4 waited 4 turns, as Mira guessed), 1 0 1 1 would be a different turn and the dial would not open at 11; the ending depends on the result. Panel 19 shows the rollover (model `t16 = 0000`). Next Pull towards PL-2 (station 36, the sundial).

words: see wordcount.

budget: required: story return using the result, the tin opens (Rosa delighted, with its cause), turn 16 back to 0 0 0 0, Next Pull. Fullness about 85 %.

+++ page map

## Page 13 — Well done + The science of the counter

### Well done!
[9-12] **Well done!** Find circle 35 on your journey map. In it, draw four circles that show your age. Dark is 1, light is 0.
- Worked example (picture): circle 35 with four circles, dark, light, dark, light, and "10" under them in small print; an arrow along the trail to circle 36, coloured.
[9-12] Colour the trail to circle 36.
[9-12] **Show someone** your four circles. Ask them to guess the number first.

### The science of the counter
- Diagram: the counter seen from above, as it sits: crank at the left, wheel 1 and wheel 2 in front, wheel 4 behind wheel 1, wheel 3 behind wheel 2; each wheel's worth beside it: 1, 2, 4, 8. Under it the reading order: wheel 4, 3, 2, 1. Labels: worth.
[9-12] Each wheel changes once for every two changes of the wheel before it.
[9-12] To read the wheels, add the worth of every wheel that shows 1. 1 0 1 1 is 8 + 2 + 1 = 11.
[9-12] Counting with only 0 and 1 is called **binary**. Each wheel is worth **double** the one before it.
[9-12] Look at your table. Find turn 15. Why can four wheels not count to 16?

note: `half_as_often` and `read` verbatim; binary named here (spec page plan). Worked example age 10 = 1 0 1 0 (8 + 2). Try this too is on page 14 with its safety lines. Page 13 has no counter action.

words: see wordcount.

budget: required: mark_map (circle 35 with a worked example), trail to 36, show_someone_13, science (verbatim, binary named). Optional: the turn 15 question (priority 1). Fullness about 75 %.

+++ page last

## Page 14 — Counting in everyday life + Colour the wheels (activity D) + Try this too

### Everyday life (9–12 alone; four tiles)
[9-12] **Your fingers.** Each finger up is 1, down is 0. One hand can count from 0 to 31.
[9-12] **A phone photo.** A phone keeps every photo as long rows of 0s and 1s.
[9-12] **A car's distance counter.** Each wheel moves on one step when the wheel beside it passes 9.
[9-12] **A clock.** The minute hand goes round 12 times while the hour hand goes round once.

### Colour the wheels (activity D, PAGE12_ROTATION)
- Scene: the low table on the roof terrace, line art, far from the railing; Signora Ines sits at the table, Coil on the tin. Three rows of four empty circles labelled 5, 9 and 12, each circle labelled with its wheel: wheel 4, 3, 2, 1. Answer key in small print, upside down in a corner.
[9-12] Colour the wheels that show 1 for 5, 9 and 12. Guess first. Then check on your counter.

### Try this too (another day; never essential)
[adult] A grown-up stays with you. **One hand holds the base flat on the table; the other turns the crank by its knob, slowly. Fingers stay out of the gaps between the wheels.** Lifting a wheel? Stop turning first. No hand on the knob.
[adult] **Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it.
[adult] Set up: crank arrow on the dot. Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops. Won't drop? Turn it a little; never push hard.
[adult] **The crank jams?** Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again.
- Pia's bubble:
[9-12] A fifth wheel would come after wheel 4. Draw it on paper. What is it worth?
- Mira's bubble (9–12 choice):
[9-12] Choose one thing to change, and name it yourself. Change only the number of turns or the paper wheel; never the printed parts.
[9-12] Guess first. Count to 16 on the counter; at turn 16, move your paper wheel to 1. How far can five wheels count?

note: Try this too is its own session with the turning line, the lift order, the jam row and the Stop line in full on the same page. The everyday tiles are accurate (five fingers: 2⁵ − 1 = 31; distance counter rolls over at 9; 12 minute-hand turns per hour-hand turn), have no brands and nothing unsafe to imitate. Activity D (rotation row): after the reveal, so it may show readings; key 5 = 0 1 0 1, 9 = 1 0 0 1, 12 = 1 1 0 0.

words: see wordcount.

budget: required: four tiles, activity D, Try this too (two bubbles) with the turning and Stop lines. Optional: tile 4 (priority 1). Fullness about 85 %.

## Self-check
1. **Story need.** Page 12, panel 17: Mira: "1 0 1 1 is turn 11!", then the dial set to 11 opens the tin (panel 18). With a different result (e.g. wheel 4 at turn 4) 1 0 1 1 would be another turn and the dial would stay shut.
2. **Answer leak before page 11.** Cover: pin arrows hidden by hands, dial turned away. Panel 7: one wheel close-up, no turn count. Panels 9 and 12: pin arrows hidden by the guess cards. Page 7 Try it picture: wheel 4's reading under the eye icon. Pages 8–9: tables empty past turn 0 (turn 0 printed 0 0 0 0). Page 9 tag: circles only, boxes empty. Page 10: only the upside-down grown-up box holds results. "8 turns" before page 11 appears only as Pia's guess and the guess cards (contract `guesses`).
3. **Guesses.** Teo, panel 9: after 1 turn (same wheel) — answered panel 16 (wheel 2 waits). Mira, panel 10: after 4 turns (4 wheels) — seems right from a wrong start (panel 13), disproved panel 15, kept on Best Wrong Guesses panel 16. Pia, panel 11: after 8 turns (highest step) — confirmed panel 15; the real cause is given on pages 11 and 13. The reader's guess is repeated on page 8 and compared on page 10.
4. **Words** (`wordcount.py`): p1 0/10 · p4 57 · p5 60 · p6 51/25 · p7 0/5 · p8 0/16 · p9 0/81 · p10 0/150 · p11 58/50 · p12 51 · p13 0/112 · p14 0/141 (story/9–12). Adult p2 317, p3 437 (WARN only). Remaining FLAGs are contract-verbatim lines (recall sentence 14 words on p5; science statements `worth` and `read` on p11/p13) — WORDCOUNT FAIL comes from these; if 2C wants them shorter, the contract text changes first.
5. **Budget.** page_skeleton (scratch/LO-2/s2b-r9-LO-2/skel): p2 203.8 mm (23.7 % free), p3 158.6 mm (40.6 % free); lesson 90 met. Estimates: p1 65, p4 75, p5 80, p6 80, p7 85, p8 70, p9 75, p10 70, p11 85, p12 85, p13 75, p14 85 %. Cut order: p2 part sizes; p7 "What does wheel 4 show?"; p8 lifting line; p9 Stop row; p10 "Not sure yet"; p11 "Your table"; p13 turn-15 question; p14 tile 4.
6. **Judge tensions.** D-vs-E: every count is from the step simulation (`model_checks`), no measured quantity, grams and hours marked model estimates. H-vs-R: one recall sentence on p5, verbatim; nothing else refers back. K-vs-N: the planned failure is the reader's own (Try it, p7), and the fix (step 7, fix rows p7/p9) is on the same spread.
7. **No back and forth.** Printed page numbers: p2 "up to page 13", "page 14" (Plan), p2 "map and page 14" — all forward. Steps 1–6 + Try it (p7): turning line top of p7, jam/rub/wobble/stiff rows on p7, pictures per step. Steps 7–10 (p8): turning line and lifting rule on p8, recovery written into step 8 with the lift order; the Stop line in full is on facing p9. p7, p9, p14: Stop line of p3 in full. p10 and p13 have no counter action. Steps 11–13 (p9): turning line, the tag with its wheel order and dark = 1 rule printed on p9, fix rows and Stop on p9. Page 10 draws the tag again with dark = 1. Try this too (p14): turning line, jam rule, Stop line, stiff push on p14.
