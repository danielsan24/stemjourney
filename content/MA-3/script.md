---
exp_id: MA-3
title: "Where Will the Lentils Fall?"
stage: 2B script (s2b-r9-MA-3, 2026-12-13)
reading_scope: 6-8 read-aloud, 9-12 alone
pages: 14   # page ladder (spec §14)
panels: 20   # 12 before the instructions (p4-6, 4 each), 8 after (p11-12, 4 each)
source: experiments/MA-3/contract.json, spec.md, content/MA-3/premise.md; stage-1 skeleton scratch/MA-3/s1-r9-MA-3/skel.md. Stage 2A CAD (experiments/MA-3/cad/) runs at the same time and wins: placeholders were filled by the 2C fixer from cad/features.json, parts.json and dist/print/MA-3/HOW_TO_PRINT.md.
---

# MA-3 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `note:` are not counted. Instruction text the grown-up reads aloud is tagged `[adult]`.

One word per idea (contract `glossary`): **lentil** (never bean, pea, seed); **bin** (never slot, box, column, pocket); **pin** (never peg, nail, post; the pointer hangs on its **peg**, a different feature, contract `variants.pointer_tight`); **pile** (never stack, heap, distribution, curve); **run** (never go, try, drop, trial as a noun; "Try it first" is a verb heading); **pointer** (never needle, plumb, level as a noun); **board** (never machine, bean machine, Galton board). **Middle mark** = the line under the pointer's tip. **Hopper** = the top of the board, where the lentils wait. **Clear cover** = the panel cut from the bottle.

**Safety lines for the child (the same words every time, nothing shortened), pages 7, 8, 9 and 14** (2C fix: the full Stop line follows them on each of these pages: "Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again."): "The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel." 6–8: "You and your grown-up turn it together."

**One run (the same words on pages 7, 8 and 14):** "Lift the pointer off. Turn the board end over end, top towards you, never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg."

Held on every panel (judge F reads the comic as modelled behaviour): on the roof terrace the children work at the low table, far from the railing; Signora Ines sits at the table within arm's reach in every roof panel. The railing is chest-high with a fine mesh; nobody climbs, leans over or sits on it, and no child is near it. The printer appears only in the Hum Room (panel 6), with the children at the door, away from it. The scissors appear only in panel 7, in Signora Ines's hand, with no child present. Before page 11 no picture shows lentils in the bins: the lentils are drawn only in the closed jar or together in the hopper at the top of the board, and every table is empty.

Judgement call: LO-1's last panel has Signora Rosa set "a closed glass jar of dried lentils and a small board with rows of pins" on the bench. Here that small board is her old wooden party board, which has pins but no bins and no cover (panel 1), so the club prints a new one. Her "Pour them down the pins" from LO-1 is not repeated; nobody pours lentils in a scene.
Judgement call: the recall sentence (16 words) is longer than a caption's 15 and a 6–8 sentence's 12, so panel 5 carries it as the caption "Fair test: the pointer sits on the middle mark." and Mira's bubble "Check the zero first!" (contract `recall.regex` matches on page 5).
Judgement call (contract changed this stage): `why_68`, `why_912_a` and `why_tilt` were split at their colons and commas into short sentences (≤ 12 words for 6–8, ≤ 18 for 9–12), same words and same idea; the contract `science_statements` now hold the split text, and the script prints them verbatim. The 6–8 science is four short sentences instead of two long ones.
Judgement call: "peg" is used only for the pointer's peg (the contract's own wording in `variants` and `failure_rows`), never for a pin.

## Page 1 — cover

Blocks:
- Title (big): **Where Will the Lentils Fall?**
- Cover picture: scene: the courtyard on party day, a long table with bunting above. On the table stands the printed board in its two feet, guard on, the pointer hanging at the top; every lentil is together in the hopper at the top. In front of it, 8 empty yoghurt pots in a row, numbered 1 to 8, and a sheet of stickers. Signora Rosa behind the table, smiling; Mira, Teo and Pia lean in; Coil on the edge of the table, antennae "?". hidden: no lentil in any bin, no stickers in any pot.
- Explorer's Question (magnifier box):

[6-8] We can't guess one lentil. Can we guess where 80 lentils go?

- Facts strip (adult helper):

[adult] Ages 6–8 and 9–12 · Difficulty 2 · 35 min (6–8), 50 min (9–12) · Print about 2.5 h, about 78 g (model estimates) · The grown-up seals the lentils in the day before · A flat table indoors · Builds on: check the zero first · Grown-up: start with the Grown-up check.

- POE icons: Guess · Watch · Explain.

words: 6–8: see wordcount.

budget: required: title, cover without the answer, explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 65 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks:
- **Who's who** strip: Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour.
- Part tiles (pictures from `parts.json` when 2A writes it): ×1 **board** (pins, bins 1 to 8, the hopper at the top, the pointer's peg) · ×1 **guard** (an open grid that snaps over the face, with the middle mark, a side line each side of it and an up arrow) · ×2 **foot** · ×1 **pointer**. Sizes: board 110 × 169 mm · guard 113 × 156 mm · foot 28 × 64 mm · pointer 12 × 60 mm. Spare sizes, printed only if the test fit needs them: foot L, guard L, pointer L (the letter L is cut on the part).

[adult] **Needed:** dried lentils, 80 (you count them) · a clear, smooth plastic bottle, 1.5 or 2 litres, for the clear cover · scissors for the grown-up (to cut the bottle panel) · tape, about 1 m · a pencil · paper, 2 A4 or Letter sheets (one for folded strips) · a book about 2 cm thick, for the first run (or two folded tea towels). **Top-up:** none; nothing has to be bought.
[adult] **Nice to have:** coloured pencils (or say it) · journey map, A3 or 2 × A4 (mark circle 34) · markers (map and page 14) · a yoghurt pot (keep the pointer).

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13, in one session. Another day: page 14 with Try this too (never essential). Pause? After step 8: leave the board standing in its feet, out of reach of younger children; after the pause, go on with step 9. **Times:** print a day ahead, about 2.5 h, about 78 g (model estimates); the day before 20 min (clear the prints 2, test fit 3, seal 15; bottle check included); get ready 2 min; session 35 min (6–8) or 50 min (9–12); clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/MA-3/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 2 plates.
[adult] **Clear the prints (2 min):** peel off loose strings with your fingers; a blob on a pin or in the gate (the gap under the hopper, the box at the top where the lentils start): the grown-up reprints that part. Never a blade near a child. Run a finger down each row of pins: every pin must feel smooth, and the gate must be open.
[adult] **Test fit (3 min), right after printing,** so a reprint is done before session day. Push a foot onto each bottom corner of the board, slot up, until the board's side touches the foot's end wall. Snap the guard on and off once, up arrow at the top. Put the pointer's big hole over the peg's head and let it drop: it swings freely. Foot loose: one turn of tape round the board's end. Foot will not go on: print foot L. Guard will not snap: press each clip in turn; still not: print guard L. Pointer sticks: print pointer L, which hangs free on its peg. Files: `single_parts/` or `bed_220mm/fit_variants.3mf`. **A new part is printed before the next session, never during it.**
[adult] **Check the bottle first:** lay it across the board's face. Its smooth straight part must reach from one side wall to the other (11 cm); the clear cover you will cut from it (p3) has its long side running round the bottle. If it does not, use a bigger bottle.

note: 2C fix: stage 2A prints foot_L, guard_L and pointer_L (`single_parts/`, `bed_220mm/fit_variants.3mf`); the test fit names each with its route (contract `variants`). Sizes and plates from cad/print_notes.md. The book moved to Needed (step 4 is essential); a book is not in HOME_KIT (flagged to the orchestrator). Measurement `n_lentils` regex "count 80 dried lentils" matches. Tape: the four edges of the face are about 55 cm; 70 cm leaves enough to overlap (contract `home`). The seal job sits at the top of page 3, before "Get ready" (spec §14 allows it): with it, page 2 measured 267.8 mm (no fit). Contract `required_lines.seal_adult` moved to page 3 in the same change.

words: 6–8: 0 (adult page).

budget: required: whoswho, bom, needed, nice, Plan (Try this too excluded, pause point), printer_adult, print pack, clear_prints, test_fit (three variants), reprint_before_next, bottle_check. Optional: part sizes (priority 1). Stage 1 measured 225.5 mm; measured again with this text (scratch/MA-3/s2b-r9-MA-3/adult.md, see Self-check 4). Fullness at most 85 % (at least 8 % free, lesson 90).

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Seal the lentils in (15 min), the day before, with no child present.** You alone: lay the guard on the bottle's straight part, draw round it (not the tabs) and cut it out: about 110 × 156 mm, with a small notch at the top right for the peg; scissors stay with you. Count 80 dried lentils into the hopper at the top, board lying flat. Lay the panel on the side walls. Snap the guard on over it, up arrow at the top, notch round the peg, pressing each clip in turn. Then tape all round the edges with one strip that covers every cut edge. Turn the board over twice: no lentil may get out. Stand it in its feet: the lentils run down into the bins. Put the spare lentils back in their jar, shut it, and store it out of reach. **The lentils stay sealed in: the board is never opened in a session.**
[adult] **Get ready (2 min), on the day.** Clear a flat table indoors. Put out the board, the two feet, the pointer, the book, a pencil and the paper. Do not tell the child where the lentils will go.
[adult] **Check before every session:** the board, its pins, the clear cover, its tape, the guard, the two feet and the pointer. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.
[adult] **Stay with your child for the whole session.** **You do:** print, seal the lentils in, read the steps aloud (6–8), hold the board while the book or paper goes under a foot or comes away, ask questions and put the board away. **The child does:** guesses, fits the feet, hangs the pointer, turns the board, counts the lentils and colours the pile.
[adult] **Turning the board over.** Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel. Lift the pointer off first. 6–8: you turn it together, two hands each. Nobody touches the board while the lentils run.
[adult] **Stop if** the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: you pick up every lentil and put the board away out of reach. Re-seal it with new tape before it is used again. A new part is printed before the next session, never during it.
[adult] **Younger children in the house (under 3):** dried lentils, a snapped pin, the pointer's peg or a cracked tab of the guard are a choking danger. Keep the board, the jar of lentils and any broken bit out of their reach, and store them out of reach after the session. Only you open the board. Every printed part is at least 60 mm long; the lentils are smaller, so they stay sealed in.
[adult] **Food.** The lentils are not eaten afterwards. When the board is no longer used, bin them.
[adult] **Another way in.** A child who cannot count far puts a finger on each lentil while you count together. A child who cannot write says each number, and you write it. A child who cannot hold the board turns it with you. A child who cannot see the small lentils puts a finger on each bin while you point.
[adult] **In the story,** the children work on the roof terrace with Signora Ines. At home: work at a table indoors; on a roof or balcony, only with a grown-up and away from the railing.
[adult] **Clean-up (3 min):** stand the board in its feet, lentils sealed in. Keep it, the pointer and the feet together in a pot, out of reach, with the jar of lentils. Keep the paper. The rest of the bottle goes in the recycling; broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child turn and count; do not take over. Before the run, ask: "Where will this one lentil land? And all 80?" A surprise? Let it surprise; smallest hint: "Where is the pointer's tip?" Let the child explain first, before the science page. After the runs: "What changed your guess, or kept it?" Link back (if you did the balance adventure): "What did a balance need before it was fair?" If not: "Why must the pointer sit on the middle mark?" Next week, ask: "Can you guess one coin toss? And 100 tosses?"

note: the five Ask-don't-tell prompts: do not take over; a prompt for the guess; let it surprise, then the smallest hint; child explains first; one link back and one later recall. No answer word here. `story_hazard`: the comic's only hazard is the roof terrace railing (no water, tool or heat a child handles; the scissors in panel 7 are in Signora Ines's hand with no child present, and the seal job on page 2 says "scissors stay with you"). `printed_30mm` regex changed in 2C to "every printed part is at least 60 mm long" (the pointer is 12 mm wide) and matches.

words: 6–8: 0 (adult page).

budget: required: seal_adult (the last job of the day before), get_ready, inspect, bin_broken, supervision, who_does, turning, stop_condition, small_parts (under 3, out of their reach, out of reach), printed_30mm, food, cannot_do, story_hazard, clean_up, keep_parts, ask_dont_tell. Optional: none. Stage 1 measured 164.7 mm. Fullness about 70 % (at least 8 % free, lesson 90).

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The roof terrace, afternoon. At the low table, far from the railing, Signora Rosa sets down a closed glass jar of dried lentils and her old wooden party board: rows of pins, no bins, no cover. Mira, Teo and Pia sit at the table; Signora Ines sits beside them, within arm's reach. The railing is far behind; nobody near it.
caption: "Signora Rosa brings her lentil jar."
- Signora Rosa: "Party on Saturday!"

### Panel 2
scene: Signora Rosa holds up a sheet of stickers and points at 8 empty yoghurt pots in a row on the table. Pia counts the pots with one finger. Signora Ines at the table.
caption: "Party game: a lentil lands in a bin. You get a sticker from that pot."
- Signora Rosa: "I have 100 stickers and 8 pots."

### Panel 3
scene: Signora Rosa frowns at the empty pots. Coil sits on the jar's lid, antennae "?". Mira opens her Logbook; Teo holds up his Looker.
caption: "Coil the snail looks on."
- Signora Rosa: "How many in each pot?"
- Signora Rosa: "No pot runs out, please!"

### Panel 4
scene: Teo reads through the Looker; Mira, Pia and Signora Ines lean in. The caption sits in the Explorer's Question magnifier box.
- Signora Ines: "Teo, Mira, Pia: what could we make?"
caption: "We can't guess one lentil. Can we guess where 80 lentils go?"

note: setups `stickers80` ("100 stickers"), `pots8` ("8 pots") and `no_pot_runs_out` ("No pot runs out") are on page 4. Named aloud by panel 8: Signora Rosa (1), Coil (3), Teo, Mira, Pia (4), Signora Ines (6). Her old board shows no lentils (nothing has run).

words: 6–8: see wordcount.

budget: required: hook (Rosa's party game, 100 stickers, 8 pots, no pot runs out), Coil named in a caption, Explorer's Question. Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: Mira looks at the old board. A thought picture behind her: the balance from the Hum Room, its pointer on the middle mark. No names in the picture.
caption: "Fair test: the pointer sits on the middle mark."
- Mira: "Check the zero first!"

### Panel 6
scene: The Hum Room. Signora Ines lifts the new printed board off the printer bed; the printer is stopped. Mira, Teo and Pia watch from the doorway, away from the printer. The board shows rows of pins, bins 1 to 8 and a peg at the top; no lentils.
caption: "In the workshop (the Hum Room), Signora Ines prints a new board."
- Pia: "Bins 1 to 8. And a pointer!"

### Panel 7
scene: Night in the Hum Room; no children. Signora Ines alone at the workbench tapes a clear panel over the board, scissors beside her hand; the closed jar of lentils on a high shelf behind her. hidden: the lentils are drawn as a small group under her hand, not in bins.
caption: "Signora Ines seals 80 lentils in behind a clear cover."

### Panel 8
scene: The roof terrace, the low table. The board stands in its two feet, guard on, the pointer hanging from its peg; every lentil together in the hopper at the top. Teo looks through the guard at the rows of pins. Teo holds the Looker; Signora Ines at the table.
caption: "Teo looks at the pins."
- Teo: "So many pins! Where will they bounce?"
- Signora Ines: "Count one by one. Write each number down."

note: panel 5 carries the recall sentence `recall.sentence` split into caption and bubble (judgement call above). The board is new: Signora Rosa's old one has no bins. Panel 7 is the seal job (`load_steps[0]`, the grown-up alone).

words: 6–8: see wordcount.

budget: required: recall (check the zero first), Ines prints the board, the grown-up seals the lentils in, Teo looks at the pins. Fullness about 80 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Pia's hand reaches for the board; Teo holds his fist out over it and her hand stops. Teo holds up the one-tall-pile card (one tall bar in the middle). Signora Ines smiles at the table.
- Teo: "Wait! Guess first!"
- Teo: "My guess: one tall pile."
- Teo: "They fall straight down from the gate."

### Panel 10
scene: Pia holds up the flat card (8 short bars, all the same).
- Pia: "My guess: flat."
- Pia: "The pins share them out evenly."

### Panel 11
scene: Mira holds up the hill card (bars low at both ends, tall in the middle) and writes in her Logbook.
- Mira: "My guess: a hill."
- Mira: "Like the sand in an egg timer."

### Panel 12
scene: Teo turns to the reader, fist out. Behind him Pia and Mira hold their cards; Signora Ines at the table. The board stands in its feet, every lentil in the hopper at the top; the bins are empty.
- Teo: "Your turn. Guess first!"

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] 80 lentils run down. What shape in the bins?
- Three choice pictures (contract `choice_sets`), differing by shape, side by side: card-tall (one tall bar in the middle of 8), card-flat (8 bars the same height), card-hill (bars low at both ends, tall in the middle). A small word under each: "one tall pile", "flat", "a hill".
[6-8] Point at a card. Say it or write it.
[9-12] 9–12: "My guess: ___, because ___."

note: the three guesses carry surface reasons (the gate, the pins mixing, an egg timer), none states the mechanism. Guess regexes "my guess: one tall pile", "my guess: flat", "my guess: a hill" match. The cards are drawn as bars, never as lentils in the board's bins.

words: 6–8: see wordcount.

budget: required: Teo "Guess first" (Arc 6), three guesses with "My guess:" and a surface reason, picture choice (shapes differ), 9–12 sentence with a reason. Fullness about 80 %.

## Page 7 — Set up the board (steps 1–6)

### Safety strip (grown-up reads aloud)
[adult] A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.

### Steps (2 × 3 grid; each picture shows what the earlier steps left)
[adult] **1.** Push a foot onto each bottom corner of the board, slot up, until the board's side touches the foot's end wall.
[adult] **2.** Stand the board on the table, guard towards you. The lentils run down: that is not a run yet.
[adult] **3.** Hang the pointer on the peg: big hole over the peg's head, tip down.
[adult] **4.** Try it first: slide the book under one foot while the grown-up tips the board a little with one hand. 9–12: you choose the foot.
[adult] **5.** Do one run.
[adult] **6.** Write the count of each bin in the book-run row.
[adult] **One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you, never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.
[adult] **Counting:** one hand holds the board's side; a finger of the other points at each lentil through the cover.
- Book-run row: bins 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8, one empty space under each, and a last column "the book was under the ___ foot" (2C: one table line, page fit). Step pictures 56 × 22 mm (2C page fit).

### If it doesn't work (`::: fix`)
[adult] **Foot loose or falls off?** Push it back on; the grown-up puts one turn of tape round the board's end. Stiff: the grown-up pushes it on; still stuck, foot L is printed before the next session.
[adult] **Pointer fiddly or sticks?** The grown-up hangs it; you check it swings. Still stuck: pointer L is printed before the next session.
[adult] **Lentils stuck at the top?** The grown-up holds the board's side; you tap it gently with one finger.
[adult] **Lentils stay in the bins, or come down the sides?** Lift the pointer off. Turn it end over end, top towards you, and count to 5 slowly.

note: steps 1–3 place the parts; where each rests and which way round comes from cad/print_notes.md Assembly 3–5 (2C fix): step 1 foot on each bottom corner, slot up, 7 mm in, board's side against the end wall; step 2 guard on the front face; step 3 big hole of the keyhole over the peg's head, then it drops onto the neck, tip down over the middle mark. Step 4 is the planned failure (`try_first`, `own_choice_912`); the step text does not explain it. Step 5 and One run are `load_steps[1]` (two hands, 6–8 with the grown-up; nobody touches the board while the lentils run). Pictures: 1 a foot sliding onto one end, arrow; 2 the board standing, guard towards the reader; 3 a hand hanging the pointer; 4 the book under one foot; 5 the pointer lifted off, then two pairs of hands turning the board end over end (top towards the child), a curved arrow, "5"; 6 a pencil over the empty book-run row. No picture shows lentils in the bins.

words: 6–8: see wordcount.

budget: required: seal_turn_p7, stop_p7 (2C), steps 1–6 one action each, try_first, own_choice_912, One run, counting line, book-run row, fix box (four rows, with the stiff-foot and fiddly-pointer alternatives). "What do you see?" cut by the 2C fixer (page fit). Stage 1 measured 225.3 mm. Fullness about 85 %.

## Page 8 — Three level runs (steps 7–11)

[adult] A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.

### Your guess (the three card pictures again, the same as under panel 12)
[6-8] Look at your book-run row. Which side got more lentils? Why? Say it or write it.
[6-8] Your guess: one tall pile, flat or a hill? Tick your card again.
[9-12] 9–12: before run 1, write a number for each bin in the "my guess" row. Together they make 80.

### Steps (row of 5)
[adult] **7.** Take the book away while the grown-up holds the board.
[adult] **8.** Check the zero first, eyes level with the tip: the pointer's tip sits on the middle mark, between the two side lines.
[adult] **9.** Choose a bin for the first lentil: "my bin" in the table.
[adult] **10.** Do one run, eyes on the first lentil to land.
[adult] **11.** Write the count of each bin in the row for this run.
[adult] Do steps 9, 10 and 11 again for run 2 and run 3.
[adult] **One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you, never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.
[adult] Tip not on the middle mark? The grown-up tips the board a little with one hand. You slide a folded strip of paper under the low foot. Look again; fold it a few times thicker if the tip does not move.
[adult] **Counting:** one hand holds the board's side; a finger of the other points at each lentil through the cover.

- Table: columns bins 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | "first lentil: my bin" | "first lentil: it landed in" — rows **my guess** (9–12), **run 1**, **run 2**, **run 3**, **total** (9–12), all empty.

note: step 9 holds "Write it in the table" as a second sentence; if `precheck --only steps` counts two verbs, the 2C fixer moves "Write it in the table" to the table's own heading ("write your bin here"). Step 8 is the recall used as a check, not an explanation. The help line is `load_steps[3]` (grown-up one hand, child slides the paper while the grown-up holds). Pause point after step 8 (page 2). Steps 7–11 in one row of five, pictures 33 × 20 mm (2C page fit). Pictures: 7 the grown-up holding the board, a hand taking the book; 8 close-up of the pointer's tip over the middle mark; 9 a finger on a bin number; 10 two pairs of hands turning, then eyes on the board; 11 a pencil over the empty table.

words: 6–8: see wordcount.

budget: required: seal_turn_p8, guess repeated (cards and 9–12 numbers), steps 7–11, own_choice_68, One run, pointer help line, table with total row. Optional: none. Stage 1 measured 177.8 mm; this adds the guess row and One run. Fullness about 75 %.

## Page 9 — Colour your pile (step 12)

[adult] A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together. Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.

### Steps
[adult] **12.** Colour one square for each lentil of run 1, bin by bin.
- Grid: 8 columns of 25 squares, numbered 1 to 8 along the bottom, all empty. Label: "run 1".
[adult] More than 25 in a bin? Draw the extra ones on top.
[9-12] 9–12: add runs 1, 2 and 3 for each bin. Write it in the total row of your table.

### If it doesn't work (`::: fix`)
[adult] **The pile leans to one side every run?** Take away anything under a foot. The grown-up tips the board; you slide paper under the low foot until the pointer sits on the middle mark.
[adult] **A lentil stuck on a pin?** Turn the board over again. Still stuck: after the session, with no child present, the grown-up opens the board, lifts the lentil off and seals it again with new tape. It sticks on the same pin again: the grown-up reprints the board.
[adult] **Lentils cling to the clear cover?** The grown-up wipes the outside of the cover with a damp cloth and lets it dry. Then tap the board's side gently with one finger.
[adult] **Lentils stay in the bins, or come down the sides?** Do one run: lift the pointer off. The feet stay on. Turn the board end over end, top towards you, never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg.
[adult] **Lost count?** Count each bin twice: one hand holds the board's side; a finger of the other points at each lentil through the cover.
[adult] **Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out:** hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.

note: the fix rows of page 7 (foot loose, pointer sticks, lentils stuck at the top) cover the set-up; the rows here cover the runs. Every `contract.failure_rows` entry has a row on page 7 or 9; the three variants are in the test fit (page 2) and the foot and pointer rows also on page 7. The Stop row is `load_steps[2]`. The grid has 25 squares (contract `depends_on`, bin height 30 mm); model p95 for a middle bin is 23.3. Picture: the empty grid only.

words: 6–8: see wordcount.

budget: required: seal_turn_p9, stop_p9, step 12, grid, 9–12 add the runs, fix box (if_it_doesnt_work). "More than 25" line required (2C: single-run p95 is 27). Stage 1 measured 181.3 mm. Fullness about 70 %.

## Page 10 — What did you find? + Logbook

- Table: "80 lentils made…" | one tall pile | flat | a hill (the three card pictures) — rows **my guess** (tick it again) and **what I saw** (tick).
[6-8] You guessed ___. What happened? Was your card right? What showed you?
[6-8] The first lentil: my bin ___. It landed in ___, ___, ___.
[6-8] "Not sure yet" is a real answer. Do one more run and look again.

### A note for Signora Rosa
[6-8] 100 stickers, 8 pots. Use your counts, plus spares. How many per pot?
- Eight pot pictures numbered 1 to 8, an empty space on each.
[6-8] **Show someone.** Choose one: ask a person to guess first. Then do one run together. Or show them your coloured pile.

### 9–12 Logbook
[9-12] Bins 4 and 5, total of 3 runs: ___ and ___. Bins 1 and 8: ___ and ___. First lentil, runs 1 to 3: ___, ___, ___.
[9-12] **Claim:** What did you see? Write it. ___
[9-12] **Evidence:** Which numbers show it? Copy them here. Book run: bins 1–4 ___, 5–8 ___. Why different? ___
[9-12] **Reasoning:** Compare bins 4 and 5 with bins 1 and 8. Then compare the three first lentils. What does each tell you? ___
[9-12] **Someone says:** "It is all luck. You can't guess anything." Which of your numbers answer them? ___

### What to expect (`::: grown-up`, printed upside down; grown-up reads after the tries)
[adult] With the book under one foot, most lentils land on the low side. On a level board each middle bin (4 and 5) holds about 15 to 25 lentils, each edge bin (1 and 8) about 0 to 5. The first lentil usually lands in a different bin each run; the same bin twice can happen. One run can be a few more or fewer.

note: the Logbook gives prompts and empty lines only, with its own spaces for every number the Reasoning needs, and says which columns to compare. "What to expect" holds the only result text before page 11, inside a grown-up box, upside down; measurements `mid_lo` (15), `mid_hi` (25), `edge_hi` (5) match their regexes; model 15.1–23.3 and 0.4–4.2 (contract `model_checks`). The note for Signora Rosa is where the child's own counts meet the story need; page 12 shows the club doing the same.

words: 6–8: see wordcount.

budget: required: guess_vs_result table, first lentil line, note for Signora Rosa, show_someone, Logbook + CER + counter-claim, What to expect. Optional: "Not sure yet" line (priority 1). Stage 1 measured 150.8 mm. Fullness about 75 %.

## Page 11 — comic part 2 (panels 13–16) + Why it works (9–12)

### Panel 13
scene: The roof terrace, the low table; Signora Ines at the table. The board stands with a book under its right foot, so it leans to the left; the pointer's tip hangs well left of the middle mark (nobody looks at it yet). Most lentils lie in bins 1, 2 and 3. Teo points at them, delighted.
caption: "Teo's first run: a book under one foot."
- Teo: "The lentils like the left!"

### Panel 14
scene: Mira points at the pointer's tip, far from the middle mark; Pia holds up one finger. Teo slides the book away; Signora Ines watches from the table.
- Mira: "Was that fair?"
- Pia: "Check the zero first!"
- Teo: "The board was leaning!"

### Panel 15
scene: Three small pictures in a row, run 1, run 2, run 3: the board level, the pointer on the middle mark. In each, Signora Ines's and Teo's hands are together on the board's sides. A star marks where the first lentil lands: bin 2, then bin 6, then bin 4. Under each, the same hill of lentils: tall in bins 4 and 5, almost empty in bins 1 and 8.
caption: "First lentil: bin 2, then 6, then 4. The same hill every run."
- Teo: "One lentil? Nobody knows!"

### Panel 16
scene: The contrast picture, big: the board with one lentil's zigzag path to a middle bin, and one path to bin 1 (dashed) that bounces left at every pin. Pia traces the edge path with a finger; Mira writes in her Logbook; Teo grins. Coil on the table edge, antennae "!".
- Pia: "Bin 1? Every bounce goes left!"
- Mira: "The middle has many ways down."
- Mira: "My hill! But not because of sand."

### Why it works (9–12 reads alone)
[9-12] When the board leans, every bounce is a little more likely to go to the low side. So the whole hill moves that way.
[9-12] One run is a little different every time; adding three runs makes the hill smoother.
[9-12] Your numbers: did your three first lentils land in the same bin? Did your three piles make the same shape? Why a hill? See page 13.

note: the failure (panel 13), the clue (the pointer off the mark, panel 14, the recall used by Pia), the retry (panel 15), the cause in a child's words (panel 16, Pia and Mira, who have just seen it). Teo's line in panel 13 agrees with his impatience and is answered by the pointer; his "one tall pile" is answered by panel 15 (the pile spreads over the bins). Pia's "flat" is answered in panel 16 (the edges are reached only one way). Mira's hill is right, "but not because of sand" (arc 6: she keeps wrong reasons too). `why_tilt` and `why_912_b` verbatim. Model: book run, low half 64 of 80 (54–74); first lentil changes in about 96 % of homes (contract `model_checks`).

words: 6–8: see wordcount.

budget: required: panels 13–16 (failure first, clue, retry, cause named), why_tilt, why_912_b. Optional: the "Your numbers" line (priority 1). Fullness about 85 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: The low table on the roof terrace. The 8 yoghurt pots in a row, each with a number of stickers written on its side: 3, 8, 16, 23, 23, 16, 8, 3. Mira reads the counts from her Logbook; Pia and Teo drop stickers into the pots. Signora Ines and Signora Rosa at the table.
caption: "They fill the pots like their pile, plus spares."
- Mira: "Most stickers in the middle pots."
- Teo: "A few at the edges."

### Panel 18
scene: The courtyard on Saturday, the party table with bunting. Neighbours' children take turns with the board; Signora Rosa holds the board's side as each child turns it with her, and Signora Ines hands out stickers. No toddlers at the table. The middle pots are nearly empty, but every pot still has a sticker in it.
caption: "Saturday: the lentil game at the party."
- Signora Rosa: "Spares in every pot. None ran out!"

### Panel 19
scene: Under the bunting, Teo hands Mira his one-tall-pile card; Mira's Logbook lies open, Teo's tall-pile guess drawn on it. Pia laughs; Coil on the table, antennae "!".
- Teo: "My guess was wrong. Write it too!"
- Mira: "Wrong guesses help us learn."

### Panel 20
scene: Signora Rosa sets a small box of old gear wheels on the party table. Coil sits on the biggest gear, antennae "…". The children lean in; Signora Ines beside them.
caption: "Signora Rosa's next present: old gear wheels from her clock shop."
- Signora Rosa: "Can wheels count without fingers?"

note: panel 17 is the story return: the pots are filled by the children's counts (resolution regex "most stickers in the middle pots"). The numbers on the pots add to 100 (counts plus spares) and follow the model's level pile (edges about 1, bins 2 and 7 about 5.5, bins 3 and 6 about 13, middle about 20). With 10 in each pot (Pia's flat guess) the middle pots would run out at about the fourth game; with all in the middle (Teo's pile), the edge and side pots would run out. If the result were different, panel 17 would fill the pots differently, so the ending depends on the result.

words: 6–8: see wordcount.

budget: required: story return using the result, the party (no pot runs out, with its cause), Teo's wrong guess written in the Logbook, Next Pull. Fullness about 85 %.

## Page 13 — Well done + The science of the lentil board

### Well done!
[6-8] **Well done!** Find circle 34 on your journey map. In it, draw your own pile of lentils, as you saw it. Add pins above it.
- Worked example (picture): circle 34 with a hill of dots in 8 bins under three rows of pins; small "1, 7, 21, 35" in 9–12 style beside it; an arrow along the trail to circle 35, coloured.
[6-8] Colour the trail to circle 35.
[6-8] **Show someone** your pile. Ask them to guess first.

### The science of the lentil board
- Two diagrams: (1) one lentil's zigzag through the pins, a question mark over the bins; (2) the hill of 80 lentils in bins 1 to 8. Labels: one lentil, 80 lentils.
[6-8] **One lentil** can land anywhere. Look at your coloured pile. **Lots of lentils** make a **hill**. It is tall in the middle and low at the edges.
[9-12] To reach an edge bin, a lentil must bounce the same way at all 7 rows. There is only one way down. A middle bin can be reached by many different mixes of lefts and rights: 35 ways each.
- Ways-down picture (9–12): the 7 rows of pins with the number of ways down written under each bin: 1, 7, 21, 35, 35, 21, 7, 1.
[9-12] Look at your total row. Are your bins tallest where there are the most ways down?

note: `why_68` and `why_912_a` verbatim (bold key words for 6–8). The ways-down numbers are contract `model_checks` (bin_probs × 128). Try this too is on page 14 with its safety lines (contract page plan).

words: 6–8: see wordcount.

budget: required: mark_map (circle 34 with a worked example), trail to 35, show_someone_13, science (why_68, why_912_a, ways down). Optional: the 9–12 total-row question (priority 1). Fullness about 75 %.

## Page 14 — Many falls make a pattern in everyday life + Find and count (activity C) + Try this too

### Everyday life (grown-up reads to 6–8, 9–12 alone; four tiles)
[6-8] **Two dice.** Add the two numbers. You can't say what one throw gives. But 7 comes up more often than 2 or 12.
[6-8] **A coin.** One toss is heads or tails. Toss it 100 times, and about half are heads.
note: p14 grown-up box adds: "A coin is a small part: keep it away from under-3s."
[6-8] **Heights in a class.** Most children are near the middle height. Only a few are very tall or very small.
[6-8] **The weather.** Nobody knows where one raindrop will fall. But a forecast can say rain is likely tomorrow.

### Find and count (activity C, PAGE12_ROTATION)
- Scene: the low table on the roof terrace, line art, far from the railing; Signora Ines sits at the table. A big drawing of the board with lentils in its 8 bins, among cups, pencils and Coil. (`find_and_count`, items: the lentils of each bin.) Tally column "How many?" for bins 1 to 8. Answer key in small print, upside down in a corner.
[6-8] Count the lentils in each bin. Ring the fullest bin.

### Try this too (another day; never essential)
[adult] A grown-up stays with you. **The lentils stay sealed in the board. Two hands hold the board by its sides. Guard towards you, turn it slowly. Top towards you, end over end. Never round like a wheel.** 6–8: you and your grown-up turn it together.
[adult] Stop if the board, a pin, the clear cover, its tape, the guard or a foot cracks or comes loose, or a lentil gets out: hands off; the grown-up picks up every lentil and puts the board away out of reach. It is sealed again with new tape before it is used again.
[adult] Set up: board in its feet, the pointer's tip on the middle mark. **One run:** lift the pointer off. The feet stay on. Turn the board end over end, top towards you, never round like a wheel. Hold it upside down for a slow count of 5. Stand it back in its feet. Hands off while the lentils run. Then hang the pointer back on its peg. Stiff foot? The grown-up pushes it on. Paper under a foot: the grown-up tips the board with one hand; you slide the paper.
- Pia's bubble (6–8 choice):
[6-8] Pick your lucky bin. Do 5 runs. How often does the first lentil land there?
- Mira's bubble (9–12 choice):
[9-12] Choose one thing to change: the number of runs, or the paper under one foot. Never open the board.
[9-12] Guess first, then count each bin. What changed?

note: Try this too is its own session with the turning line, the Stop line and One run on the same page. The everyday tiles are accurate (two dice: 6 of 36 for 7, 1 of 36 for 2 or 12), have no brands and nothing unsafe to imitate. Activity C (rotation row 43): the rooftop table, a grown-up at the table, no hazard; the drawn pile is after the reveal, so it may show the hill.

words: 6–8: see wordcount.

budget: required: four tiles, activity C, Try this too (two bubbles) with the turning and Stop lines. Optional: tile 4 (priority 1). Fullness about 85 %.

## Self-check
1. **Story need.** Page 12, panel 17: Mira: "Most stickers in the middle pots." The pots are filled from the children's counts (3, 8, 16, 23, 23, 16, 8, 3 = 100: their counts plus spares). With a flat result they would put about 12 in each; with one tall pile, all in the middle: panel 18 ("No pot ran out!") would not follow, so the ending depends on the result.
2. **Answer leak.** Before page 11: the cover, panels 1–12 and every step picture show the lentils only in the closed jar, under Signora Ines's hand (panel 7) or together in the hopper; the bins are empty. The guess cards are bars side by side (no board). Tables, the book-run row, the colouring grid and the pot pictures are empty. The only result text is the grown-up's upside-down What to expect (page 10). Regex check of `answer.tokens` and `mechanism_tokens` on pages 1 and 4–10 (outside What to expect): no hit.
3. **Guesses.** Teo: one tall pile (panel 9) → his book run leans (13), the pile spreads (15), he asks Mira to write it in the Logbook (19). Pia: flat (10) → panel 16, "Bin 1? Every bounce goes left!" (the edges are nearly empty). Mira: a hill (11) → right, "but not because of sand" (16). Reader: Guess first box (page 6), cards and 9–12 numbers repeated on page 8, compared on page 10 ("You guessed ___. What happened?") before any character explains on page 11.
4. **Words** (2C re-run, WORDCOUNT OK: 6–8 p7 0 (the "What do you see?" line cut for page fit), adult p2 431, p3 698, p7 358, p8 297, p9 336 (WARN only); page fit in mm in judges/logs/MA-3/script_review_fixes.md: p2 242.2, p3 234.0, p7 262.2, p8 264.6, p9 233.7, p10 217.5 mm, all fit). 2B figures: 6–8 p1 12 · p4 58 · p5 52 · p6 57 · p7 12 · p8 13 · p10 65 · p11 60 · p12 58 · p13 74 · p14 103 (non-comic); 9–12 p6 5 · p8 20 · p9 20 · p10 73 · p11 59 · p13 55 · p14 33; adult p2 and p3 WARN only. In mm (`page_skeleton.py`, scratch/MA-3/s2b-r9-MA-3/adult.md): p2 220.7 mm (17.3 % free), p3 218.2 mm (18.3 % free), both under the lesson-90 limit of 245.6 mm. The seal job moved to the top of page 3 (with it on page 2: 267.8 mm, no fit).
5. **Budget.** p1 65 · p2 85 · p3 85 · p4 75 · p5 80 · p6 80 · p7 85 · p8 75 · p9 70 · p10 75 · p11 85 · p12 85 · p13 75 · p14 85 %. Cut order: p2 part sizes; p7 "What do you see?"; p9 "More than 25"; p10 "Not sure yet"; p11 "Your numbers"; p13 total-row question; p14 tile 4.
6. **Judge tensions.** D-vs-E: every count (15 to 25, 0 to 5, 64 of 80, the pot numbers, 1-7-21-35) comes from the model (contract `model_checks`) and is printed before page 11 only in the upside-down What to expect. H-vs-R: the recall is one caption and one bubble, no episode name; the mechanism is first said by Pia and Mira on page 11, right after the runs. K-vs-N: each fix row is one concrete action; the Stop row ends the session, re-sealing and reprints come before the next one.
7. **No back and forth.** Printed page numbers: page 1 none; page 2 "up to page 13", "page 14" (Plan, Nice to have): forward only. Steps 1–6 (p7): sealed and turning lines, One run, stiff-foot alternative, fix rows on p7. Steps 7–11 (p8): sealed and turning lines, guess repeated, One run, pointer help line (paper under the low foot, grown-up holds) on p8; "Do steps 9, 10 and 11 again" points within the page. Step 12 (p9): sealed, turning and Stop lines, fix box on p9; the total row is in the p8 table, on the facing page. Page 10: guess repeated in its table; the Logbook and the note for Signora Rosa have their own spaces. Page 14: sealed, turning, Stop and One run lines in full.

CAD placeholders: all filled by the 2C fixer s2cf-r9-MA-3 from cad/print_notes.md (sizes, 2 + 2 plates, cover 110 × 156 mm with a notch); answers in judges/logs/MA-3/script_review_fixes.md.
