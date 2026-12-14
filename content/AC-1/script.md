---
exp_id: AC-1
title: "Straws that Sing"
stage: 2B story script (s2b-r5-AC-1, 2026-12-04); 2C fixes (s2cfix-r5-AC-1, 2026-12-04, answers in judges/logs/AC-1/script_review_fixes.md)
reading_scope: all-read-aloud
panels: 20   # 12 before the instructions (pages 4-6), 8 after (pages 11-12)
source: experiments/AC-1/contract.json, spec.md, premise.md, expected.md; CAD source experiments/AC-1/cad/ac_1.py (features() and assembly poses, read 08:12 UTC)
placeholders: "{{oracle:printed_h_rounded}} and {{oracle:mass}} (pages 1 and 2: print time and grams, from cad/oracle.json; oracle.json: 1.1 h, 34 g); {{oracle:plates_220mm}} (page 2: plates on a 220 mm bed; the CAD source sets 1). Written as numbers and checked against the oracle by stage 3: the cut marks 164, 146, 130, 123, 109, 97, 87, 82 mm (oracle lengths_mm; pages 2 and 10), the shortest straw 82 mm and the lip gap 7 cm (oracle shortest_straw, lip_gap; page 3), straight part 17 cm and 5 to 7 mm wide (oracle straw_straight, straw_width_max; page 2), about 8 notes up (oracle octave_steps; page 10). Placement and way round are read from cad/features.json and cad/assembly_poses.json (stage 2A finished): groove towards the child, its end wall and socket 1 on the LEFT, socket 8 on the right; the end that touched the wall (the factory end, marked with the child's colour stripe) goes down into the socket; the cut end is the top (poses straw_end_rule, order, playing_pose)."
---

# AC-1 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, figure notes and other notes are not counted. One word per idea (contract `glossary`): straw (never pipe, whistle, flute); tube only for the old metal tubes on the landing; holder; socket; groove; mark; wall (the groove's end wall); note, high / low (never loud / quiet or big / small for how high); wobble; lid.

Held on every panel: Signora Ines or Signora Rosa is within reach of the children. Every scene on the landing has the window closed, everyone standing on the flat landing floor, away from the stairs (behind a banister on the far side), and nobody climbs the shelf. Each child plays only their own straws in their own holder, sitting at a table; nobody walks with a straw at the mouth. No scissors are drawn anywhere; the printer is never shown running. Before page 11, no picture links a note to a straw: any music-note symbol is one size, drawn straight above the straw played, never bigger, smaller, higher or lower by straw, and no tube is singled out as the one that squeals. No words are drawn on the holder: digits, dots and the letter M only. Each child's straws carry a stripe of that child's own colour, 2 cm from the bottom end (Teo blue, Pia green, Mira orange in the comic).

## Page 1 — cover

Blocks:
- Title (big): **Straws that Sing**
- Cover picture (no text in it): the landing shelf by the closed landing window in daylight. Beside the row of old metal tubes (open at the top, each a different length) stands a printed holder with its 8 cut straws, tops stepping down from left to right. Teo, Pia and Mira look at the tubes; Signora Ines stands with them. Coil on the windowsill, antennae "?". Hidden: no sound lines and no music notes on any tube or straw; no lid is on any tube. Alt text: "A printed holder with eight straws stands beside a row of old metal tubes on a landing shelf. Three children and Signora Ines look at them."
- Explorer's Question (magnifier box with its label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] What makes one straw sing high and another sing low?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 1 · 35 min (6–8), 45 min (9–12) · Print about {{oracle:printed_h_rounded}} h, {{oracle:mass}} g (estimate) · Builds on: a change in level changes a speed · Grown-up: page 2 first.

- POE icons: Guess · Watch · Explain.

budget: required: title, cover (holder and tubes, no note shown by straw or tube), explorers_question, facts strip, POE icons. Optional: none. Fullness about 70 %.

## Page 2 — What you need + Grown-up check (grown-up reads aloud; adult helper)

Blocks (pictures with labels, then the Grown-up check for the adult helper):
- **Who's who** strip (labels, a small face for each): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour · Luca — Rosa's grandson.
- Part tiles (from `cad/parts.json`, contract `parts`): ×1 holder (top view: groove at the front, its wall on the left, sockets 1 to 8 behind it, digits and dots, letter M at the right end) · ×8 straws, marked and cut by you (drawn as eight lengths, each with a colour stripe near its bottom end, no notes).

[adult] **Holder size:** your Week 1 straw number 3 = holder S, 4 = M, 5 = L. Print only that one. No number, or new straws: print M and do the test fit.
[adult] **Needed:** new drinking straws: 9 for each child, plastic or paper, all the same kind, 5 to 7 mm wide, straight part at least 17 cm long (8 to cut, 1 spare; paper straws: 9 more for each later day) · a marker, a different colour for each child (for the grown-up) · child-safe scissors (for you, the day before).
[adult] **Nice to have:** pencil (write, or say it) · journey map, A3 or 2 × A4 (mark circle 15) · coloured pencils or markers (map and page 14) · tape (a loose straw) · dish soap and a cloth (clean-up) · a pot, bag or envelope for each child, with their name (their straws) · a yoghurt pot or bag (keep the holder).

### Grown-up check (`::: grown-up`, 11 pt, line-height ≥ 1.35; it runs on over page 3 without a break)

[adult] **Plan.** Essential: up to page 13. Another day: Try this too and page 14; with paper straws, mark and cut a new set the day before (7 min). Pause? After step 7 (page 8 says how). **Times:** print a day ahead, about {{oracle:printed_h_rounded}} h, {{oracle:mass}} g (estimates); jobs the day before about 10 min; session 35 min (6–8) or 45 min (9–12); clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/AC-1/`. Bed 220 mm or more: `bed_220mm/`, {{oracle:plates_220mm}} plate. A1 mini: `bed_180mm/`. **Clear the prints:** peel off loose strings with your fingers only, no blade; no string may stay in a socket.
[adult] **Hazards:** no flame, heat, magnets, batteries or chemicals. The printer's mains is grown-up work, the day before. Water: only to wash plastic straws at the sink.
[adult] **Test fit (2 min), right after printing,** so a reprint is done before session day. Push one straw into socket 1, right to the bottom. It must go in with a gentle push and stay in when you turn the holder over.
[adult] Loose: wrap one turn of tape round the end of the straw, or print the next size down. Tight: never force, cut or sand it: print the next size up. Both are in `fit_variants.3mf`; L still tight: use thinner straws. **A new part is printed before the next session, never during it.**
[adult] **Check the straws (1 min), before you cut.** Lay one straw in the groove, the end without a bend against the wall. Its straight part must reach past mark 1, by at least a finger's width. If not, use other straws.
[adult] **Mark the straws (2 min).** Wash your hands first. Give each child their own marker colour. Draw a stripe of that colour round each of their straws, 2 cm from the end without a bend. The striped end touches the wall, and it goes down into the socket.

budget: required: whoswho, bom (part tiles), holder_size, needed_row, straws_needed, scissors_needed, nice_row, essential_optional, pause_point, printer_adult, printer_away, print_pack, clear_prints, test_fit (fit_variants.3mf beside both routes), no_force, reprint_before_next, the hazards line (GUIDANCE §7.1; moved here from page 3 for room), straw_check, mark the straws (one colour per child); adult_prep print, clear_prints, test_fit, straw_check, must_do_extra, pause_point. cutting_adult, sharp_tools, offcuts, own_straws and adult_prep cut_straws are now at the top of page 3 (2C fix; contract pages changed). Optional: none. Measured with grey boxes: see the Self-check table (page 2).

## Page 3 — Grown-up check, continued (adult helper)

[adult] **Cutting the straws (5 min), the day before: you cut, never the child.** The scissors stay with you. Lay a straw in the groove, its striped end against the wall. Dent it with your thumbnail at mark 1. Lift it out and cut straight across at the dent, your other hand on the striped piece you keep, away from the blades. Lay the cut straw back in the groove, its striped end against the wall: its cut end must be at its mark. If not, cut a new one.
[adult] Cut the next straw at mark 2, and so on up to mark 8; cut the spare at mark 1 too. Squeeze a squashed end round. **Bin every offcut straight away.** Each child gets their own 8 straws and 1 spare, in a pot with their name.
[adult] **Check before every session:** the thin front edge of the groove, the wall at the end of the groove, the thin wall behind the sockets, and the cut top of every straw (smooth, straight across). A broken bit: bin it straight away. A split, soggy or pointed straw: bin it; for straw 1, use the spare; you cut a new one before the next session, never during it.
[adult] **Stop if** the holder cracks or a wall of the groove or of the sockets breaks: put the parts away, bin any broken bit at once, and print a new holder before the next session.
[adult] **Session day, set-up (1 min).** A table and a chair for each child: the straws are played sitting down. Put the holder flat on the table, its groove towards the child and its wall on the left. Put out this child's 8 cut straws and a pencil; the spare stays in the pot. More than one child: print one holder each, or take turns; a child's straws go straight back in their own pot before the next child starts at step 1.
[adult] **While you test: stay with your child for the whole session.** **You do:** print, test the fit, mark and cut the straws, push in a stiff straw (never force it), tear and wrap tape if needed, write if asked; stay with the child. **The child does:** guesses, matches each straw to its socket, plays, listens, and says or writes the results.
[adult] **Straws and mouths.** Each child plays only their own straws; straws are never shared: the stripe shows whose they are. The holder never goes to the mouth: hold it by its two ends, below the chin; even the shortest straw keeps it 7 cm below the lips.
[adult] Blow gently. Between turns, lay the holder on its back on the table, the straws pointing away from the child and from elbows. Dizzy? Stop, sit and breathe normally. Nobody walks or runs with a straw at the mouth. Nothing goes inside a straw.
[adult] **Younger children in the house (under 3):** bin any broken bit, such as a snapped edge of the groove, and every straw offcut at once, and keep the straws and the holder out of their reach. Every whole part is bigger than 30 mm; the shortest straw is 82 mm long.
[adult] **In the story,** the old tubes stand on a shelf on the landing: the children stand on the flat landing floor, away from the stairs, never climb the shelf and never open the landing window; Signora Ines puts the lid on, standing on the floor, with no stool; the printer runs with the children away from it; the straws are played sitting at a table, as at home.
[adult] **Clean-up (3 min), straight after the session:** pull the straws out. Bin used paper straws. Plastic ones: wash one child's straws at a time at the sink, warm water with a drop of dish soap through each; let the water run out, let them dry standing in a mug, then back in that child's pot. Wipe up any drips at once.
[adult] Wipe the holder with a damp cloth. Keep the holder for later episodes, in a pot or bag out of reach of children under 3; broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child build and test; don't take over, and step in at once for safety.
[adult] At the guess, ask: "Why do you think so?" Let the straw only puff, then give the smallest hint first: "Where does the wind go on the tubes?" Let the child explain first, before you read page 13 together. Link back: "When the water in the clock was lower, what changed?" Next day, ask: "Where else have you heard a long thing and a short thing make different notes?"

budget: required: cutting_adult (with the lay-back check), sharp_tools, offcuts, own_straws (moved here from page 2, one running text), inspect, session_setup, supervision, you_do, child_does, no_sharing, holder_not_mouth, dizzy, no_walking, inspect, bin_broken, stop_condition, under3, small_parts, story_hazards (landing, stairs, shelf, window, lid, printer), clean_up, keep_parts, ask_dont_tell (five prompts: do not take over; the guess; let it puff then smallest hint; explain first; link back and next-day recall), explain_first, link_back; GUIDANCE §7.3 test objects (nothing goes inside a straw; every whole part over 30 mm); adult_prep setup, clean_up, keep_parts; what to expect (no number needed here; the numbers are in the upside-down box on page 10). Optional: none (the "What to expect (for you only)" paragraph, priority 1, was cut by the 2C fixer for room; the same facts are in the upside-down box on page 10 and the help box on page 8). Measured with grey boxes: see the Self-check table (page 3).

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: Night. The second-floor landing of Spindle Street, lit by one wall lamp. Below the closed landing window, a long shelf at a grown-up's chest height holds a row of about eight old metal tubes, open at the top, each a different length. Curly wind lines come in through the gap at the edge of the old window frame and pass over the tube tops. Sound lines rise from the whole row together; a "?" floats above the row. Signora Rosa, in a dressing gown, stands in her open flat door holding Luca's hand; Luca (6, pyjamas) rubs his eyes. The stairs are on the far side, behind a banister. hidden: which tube squeals (no tube has its own sound lines).
caption: "On windy nights, the landing sings."
fx: "Hooo! Hooo! Eeeee!"
- Luca: "Granny, that squeal woke me again!"

### Panel 2
scene: Next morning, the same landing in daylight; the window is closed and there are no wind lines. Teo, Pia and Mira stand on the flat landing floor in front of the shelf, away from the stairs; Signora Rosa stands with them, Luca holding her hand. Teo looks up at the tubes through the Looker. The tubes are quiet: no sound lines. hidden: nothing marks any tube.
caption: "Next morning, Signora Rosa shows Teo, Pia and Mira."
- Rosa: "Every tube is a different length."

### Panel 3
scene: Rosa sweeps her hand along the whole row of tubes, worried; her hand covers no single tube. Mira writes in her Logbook; Pia and Teo look up at the row from the floor. hidden: no tube is pointed out or marked.
- Rosa: "One tube squeals."
- Rosa: "The highest note of them all!"
caption: "It wakes her grandson Luca."

### Panel 4
scene: Rosa holds up one round metal lid in her open hand, at her shoulder, away from the shelf. Pia frowns at the row; Teo scratches his curls. hidden: the lid is near no tube.
- Rosa: "The caretaker left one lid."
- Pia: "But which tube squeals?"

budget: required: panels 1–4 (windy night, the shelf of open-topped tubes hoots; setups different_lengths "Every tube is a different length", highest_note "The highest note of them all", one_lid "one lid"); Rosa, Luca, Teo, Pia and Mira named. Optional: none. Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The same landing. Signora Ines arrives at the top of the stairs, one hand on the banister, and steps onto the flat landing floor. Teo waves her over from the shelf. Coil sits on the closed windowsill, antennae "!". Rosa and Luca stand beside the children at the shelf. hidden: no sound lines from the tubes.
caption: "Coil the snail comes too."
- Teo: "Signora Ines! No wind today!"
- Mira: "Nobody can hear it."

### Panel 6
scene: Teo, standing on the floor, looks up at the open top of the tallest tube through the Looker. Mira taps the bottom of a tube with one knuckle. Ines stands beside them, hands in her coverall pockets. hidden: no sound lines.
- Mira: "Open at the top, closed at the bottom."
- Ines: "What makes one tube high, another low?"

### Panel 7
scene: Mira opens her Logbook at a small sketch of a water clock (a bottle, a float and a pointer). Pia, beside her, points at a jar of straws on the windowsill; Ines holds up a new, closed packet of straws from her bag. hidden: nothing about notes.
caption: "In the water clock, less water made the pointer drop more slowly."
- Mira: "I remember!"
- Pia: "What if we try straws?"

### Panel 8
scene: The Hum Room, the next day. On the table: three printed holders, each with 8 cut straws of different lengths lying beside it (each child's straws with a stripe of their own colour: Teo blue, Pia green, Mira orange), and a name card at each place. The printer stands in the far corner, finished and still. Teo reaches for a straw, then stops himself, both hands up. Mira and Pia sit down at the table. Ines stands at the table. hidden: no straw is in a socket; no note symbol anywhere; no scissors.
caption: "Ines printed holders with sockets. She cut straws."
- Teo: "Guess-then-Go first!"

budget: required: panels 5–8; recall (caption, panel 7, contract `recall.sentence`, Mira's memory); setups no_wind "No wind today" and closed_bottom "Open at the top, closed at the bottom"; every person named by panel 8 (Rosa, Luca, Teo, Pia, Mira, Ines; Coil in the caption); the parts named (holder, socket, straws); the growth-stage beat (panel 8: Teo stops himself and asks for Guess-then-Go); the printer only shown finished. Optional: Coil's "!" antennae (priority 1; his name stays in the caption). Fullness about 80 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: The Hum Room table. Each child sits at their own holder; the straws still lie beside the holders. Ines stands at the table. Teo holds up his guess card: a row of straws with a ring round the longest one. hidden: no note symbol on the card or the table.
- Ines: "Which straw will sing the highest note?"
- Teo: "My guess: the longest straw!"
- Teo: "Biggest is loudest!"

### Panel 10
scene: Mira holds up her guess card: a row of straws with "=" signs between them. Ines at the table. hidden: no note symbol.
- Mira: "My guess: they all sing the same."
- Mira: "They're all the same straws."

### Panel 11
scene: Pia holds up her guess card: a row of straws with a ring round the shortest one; a tiny mouse drawn in the corner of her card. Mira and Teo look at it. Ines at the table. hidden: no note symbol.
- Pia: "My guess: the shortest straw."
- Pia: "Small things squeak, like a mouse!"

### Panel 12
scene: The three children tap fists above the table, cards in their other hands. The straws still lie beside the holders. Ines stands by the table. Coil, antennae "…". hidden: no straw is played; no result.
fx: "Tap!"
- Teo: "Go!"
caption: "Your turn!"

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! Which straw sings highest? Point to A, B or C.
[6-8] Say it or write it.
- Choice cards (contract `choice_sets`: guess-a.svg, guess-b.svg, guess-c.svg; the options differ by shape): **A** a row of eight straws, tops stepping down, the longest one ringed. **B** the same row with "=" between the straws. **C** the same row, the shortest one ringed. No card shows a music note.
[9-12] 9–12: "My guess: straw ___ sings the highest note, because ___." Say it or write it.
- Under the box, small: "The steps start on the next page."

budget: required: panels 9–12, the three guesses (contract regexes, each "My guess: …" with a surface reason, each card held by its guesser), guess_first, hand-off. Optional: none. Fullness about 80 %.

## Page 7 — Build it (grown-up reads aloud; the child does the steps with the pictures)

[adult] A grown-up stays with you. Play only your own straws. The holder never goes to your mouth. Stiff? Ask a grown-up to push the straw in. Never force it.

Parts strip (×N, contract names): ×1 holder · ×8 straws (cut by a grown-up).

[adult] **Set-up:** the holder lies flat on the table, its groove towards you and its wall on the left.
[adult] **1.** Lay one straw in the groove, its striped end against the wall.
[adult] **2.** Which mark does its other end reach? Say the number.
[adult] (A grown-up can read it with you. Between two marks? Say the nearer one.)
[adult] **3.** Push the striped end into that socket, right to the bottom.
[adult] (Hold the straw near the holder as you push.)
[adult] **4.** Do steps 1 to 3 with every straw: 8 straws, 8 sockets.
[adult] **Check:** every socket has a straw, and every straw is pushed in until it stops. Two straws for one socket? The longer one goes in the smaller number.
[adult] **A straw will not go in?** Never force it. Ask a grown-up to try. Still stuck? Today, play on without it. Ask a grown-up to print the next size up before the next session.

Layout (measured): the safety line, the parts strip (182 × 24 mm), the set-up line, then the four steps in a grid of four columns (42 mm wide, pictures 36 mm high; the two bracketed help lines sit under steps 2 and 3 in their cells), then the check line, then the "A straw will not go in?" row (moved here from page 8 by the 2C fixer: it belongs to step 3). Measured 166.3 mm of 267.

Figure notes (Stage 3): one picture per step, from the CAD (`features.json` when it exists; the CAD source's poses now), each with its parts-for-this-step strip (×N) and an arrow on its target. No characters; any hand is cut at the wrist. Set-up line: a small top view of the holder flat on the table, the groove at the front, its end wall (`zero_end_wall`) on the left, sockets 1 to 8 behind the groove, left to right. Step 1: one straw lying in the groove, its striped left end touching the wall (arrow onto the wall). Step 2: a zoom circle on the straw's right end at a mark line, the mark's digit on the front face under it ringed with a "?" (no particular number). Step 3: the straw lifted out and going down into the socket with the same digit, the striped end (the end that touched the wall) going down first, arrow down to the socket floor; a hand cut at the wrist holds the straw near the holder. Step 4: all eight straws standing in sockets 1 to 8, tops stepping down from left to right (`straw_in_socket` top_z). Hidden: no music notes; nothing is played.

budget: required: supervision_7, own_straws_7, holder_mouth_7, the stiff-push adult line, parts strip, the set-up line (where the holder rests and which way round; the grown-up set it so on page 3's set-up), build steps 1–4 (one action each; step 1 says where the straw rests and which way round; step 3 says which end goes down and how far; step 2 has its grown-up alternative and its between-marks rule), check line with the two-straws rule. Optional: none. Measured with grey boxes: see the Self-check table (page 7).

## Page 8 — Try it 1 + If it doesn't work (grown-up reads aloud; the child does)

[adult] A grown-up stays with you. Sit at a table. Play only your own straws. Hold the holder by its two ends, below your chin. The holder never goes to your mouth. Blow gently. Dizzy? Stop, sit and breathe normally. Never walk or run with a straw at your mouth. Between turns, lay the holder on its back, the straws pointing away from you. Hard to hold it steady? A grown-up holds it by its two ends for you.

### Try it 1: make a straw sing
[adult] **5. Try it:** blow gently into the top of straw 1, your lips closed round it.
[adult] **6.** Say what you hear, or write it: a note, or only a puff?
[adult] Only a puff? Use the first row of the box below.
[adult] **7.** Make straw 1 sing a clear note.
[adult] Pause here if you need to: lay the holder on its back with its straws in, out of reach of children under 3. To go on, look for split or soggy straws, push each straw right to the bottom of its socket, and start at step 8.

Layout (measured, 2C fix): the safety block, then steps 5, 6, 7 in a grid of three columns (56 mm wide, pictures 28 mm high: small icons), the puff line and the pause line, then the help box with nine rows. Measured 258.8 mm of 267 (8.2 mm free).

Figure notes (Stage 3): step 5 (no characters in step figures): the top of straw 1 in its socket with a lips icon closed round it (lips drawn as an outline only), one straight arrow going down into the straw, the holder held by two hands cut at the wrist, its top face well below the lips icon. Step 6: a speech-bubble icon and a pencil icon. Step 7: straw 1 in the holder with one music-note symbol of the standard size above it. Hidden: nothing compares two straws on this page.

### If it doesn't work (adult helper, reading it with the child)
[adult] **Only a puff of air?** Rest the top of the straw lightly against your lower lip. Blow a thin stream of air across the top, not into it, towards its far edge.
[adult] **Still no note?** Tip the holder a little towards you or away from you. Blow more gently. Keep your lips soft, as if you say "pu". It can take a few tries.
[adult] **A weak, airy note?** Push the straw right to the bottom of its socket. Still weak? Pull the straw out. Wrap one turn of tape round the end of the straw that goes down (a grown-up tears the tape and can wrap it). Push it back in, right to the bottom.
[adult] **A sharp squeak?** You blew too hard. Blow more gently.
[adult] **Two straws sound the same?** Lay each one in the groove, its striped end against the wall: does it reach its own mark? Push it into the socket of the mark it reaches, right to the bottom. Both do? Some pairs are very close: play them again, three times. Far from every mark? Play on without it. A grown-up cuts a new one before the next session, never during it.
[adult] **A straw is split or soggy?** Straw 1: bin it and use the spare. Straw 8: bin it and play straw 7 in its place today. Any other straw: bin it and play on without it. A grown-up cuts a new one before the next session, never during it.
[adult] **A straw keeps falling out?** Wrap one turn of tape round its striped end (a grown-up tears the tape and can wrap it). Push it back in, right to the bottom. Still loose? Today, keep the holder level. Ask a grown-up to print the next size down before the next session.
[adult] **The holder tips over?** Nothing breaks. Set it upright again. A straw fell out? Lay it in the groove, its striped end against the wall. Push that end into the socket with the number its other end reaches, right to the bottom.
[adult] **The holder cracks or a socket wall breaks?** Stop. Put the parts away. A grown-up bins any broken bit at once. Ask a grown-up to print a new holder before the next session.

budget: required: mouth_8 (in this order: own straws, below your chin, blow gently, dizzy, never walk or run), the put-down line (load_steps hands_away), try_first ("Try it:"), steps 5–7, say_or_write, the pause line with its state and restart, if_it_doesnt_work with ten rows (one per contract failure row, plus the hold-steady row; the tight row names the next size up, the loose row tape, then the next size down), stop_8. Optional: none. Measured with grey boxes: see the Self-check table (page 8).

## Page 9 — Try it 2: which straw sings highest? (grown-up reads aloud; 9–12 alone)

[adult] A grown-up stays with you. Sit at a table. Play only your own straws. Hold the holder by its two ends, below your chin. The holder never goes to your mouth. Blow gently. Dizzy? Stop, sit and breathe normally. Never walk or run with a straw at your mouth. Between turns, lay the holder on its back, the straws pointing away from you.
[adult] **How to play a straw:** rest its top lightly against your lower lip. Blow a thin stream of air across the top, not into it, towards its far edge.
[adult] **Fair test:** the same gentle blow every time, across the top. Only the straw changes. Play each pair three times, one straight after the other. Say each answer, or write it on your card (a grown-up can write it).
[adult] **The holder cracks or a socket wall breaks?** Stop. Put the parts away. A grown-up bins any broken bit at once. Ask a grown-up to print a new holder before the next session.

[adult] **8.** Play straw 1, straw 8, straw 1, straw 8, straw 1, straw 8.
[adult] **9.** Which one sang higher, 1 or 8? Write it on your card.
[adult] **10.** Play all 8 straws in order: 1, 2, 3, 4, 5, 6, 7, 8.
[adult] **11.** Which straw sang the highest note? Which sang the lowest? Write both.
[adult] **12.** Write the numbers of two straws that are not next to each other.
[adult] **13.** Which of your two will sing higher? Write your guess.
[adult] **14.** Play your two straws in turn, three times each.
[adult] **15.** Which one sang higher? Write it on your card.
[adult] **16.** 9–12: Play straw 1, straw 8, three times again. The same note, only higher?

- **My results card** (every cell empty; "write it, or say it while a grown-up writes"): rows · straw 1 or straw 8: the higher one ___ (or not sure) · the highest note: straw ___ (or not sure) · the lowest note: straw ___ (or not sure) · my two straws: ___ and ___ · my guess: the higher one ___ · the higher one ___ (or not sure) · 9–12: the same note, only higher? yes / no / not sure.

Layout (measured, 2C fix): the safety block, how to play, fair test, the stop row, then steps 8 to 16 in a grid of five columns (33.6 mm wide, pictures 20 mm high), then the results card as a two-column table. Measured 265.4 mm of 267 (1.6 mm free): no word may be added to this page.

Figure notes (Stage 3): steps 8, 10 and 14: the holder held by two hands cut at the wrist and slid along under the lip from straw to straw (the head stays still), a small numbered arrow sequence along the tops (1, 8, 1, 8 … or 1 to 8), one music-note symbol of the standard size over the straw being played, the same size over every straw. Steps 9, 11, 13 and 15: a pencil icon over a card cell. Step 12: two straws in the holder ringed, with at least one straw between them. Step 16 (9–12 tag): straws 1 and 8 ringed and a "?". Hidden: no picture shows one straw's note higher, bigger or placed above another's.

budget: required: mouth_9 (own straws, below your chin, dizzy), how to play, fair_test, the stop row repeated in full (the help box is also in view on the facing page 8), steps 8–16 (one action each; 16 is 9–12, contract guess2 "The same note, only higher?"), the results card (empty). Optional: none. Measured with grey boxes: see the Self-check table (page 9).

## Page 10 — Try it: what did you find? + 9–12 Logbook + What to expect

### Try it: what did you find? (grown-up reads to 6–8; 9–12 alone)
[6-8] Your guess: A, B or C? Circle it again.
- The same three cards as the Guess first! box, each in a small box to circle (A the longest straw ringed, B "=" between the straws, C the shortest straw ringed), no music note on any card.
[6-8] Which straw sang the highest note? Straw ___.
[6-8] Which straw sang the lowest note? Straw ___.
[6-8] Was your guess right? Say what happened.
[6-8] Or are you not sure yet? That is a real answer too. You can play again in Try this too.
[6-8] **Signora Rosa's lid**. The squealing tube sings the highest note of them all. There is one lid.
[6-8] Which tube gets the lid? Circle one: the longest tube, a middle tube, or the shortest tube. Say why, or write it.

### 9–12 Logbook (9–12 alone)
[9-12] The marks: straw 1 is 164 mm long, straw 8 is 82 mm. How many straw 8s make one straw 1? ___
[9-12] Straw 1, then straw 8: did you hear the same note, only higher? Yes / no / not sure.
[9-12] From what you heard in step 10: is each straw higher than the one before? Write yes, no or same in the last row.

| straw | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| **length (mm)** | 164 | 146 | 130 | 123 | 109 | 97 | 87 | 82 |
| **higher?** | – |  |  |  |  |  |  |  |

[9-12] **Claim.** What did you hear? ___
[9-12] **Evidence.** Which straws did you play, and how many times? ___
[9-12] **Reasoning.** Compare the length row with the last row. What do you notice, and why? ___

### What to expect (grown-up only; `::: grown-up` block, printed upside down)
[adult] **What to expect (grown-up only, printed upside down).** Model estimates, not a bench test. Blowing into the straw gives only a puff. Blown across the top, each straw sings a clear, breathy note: the shorter the straw, the higher the note.
[adult] Straw 8 sounds like straw 1, only higher (the same note, about 8 notes up the scale, counting the first note: an octave). Straws 3 and 4 and straws 7 and 8 are close: some children hear them as the same.

Layout (measured): the circle-again cards in a strip 182 × 20 mm; the 6–8 questions; the Logbook table full width; one 8 mm writing line under each of Claim, Evidence and Reasoning; the What to expect box last, in two paragraphs so it fills both of its columns.

budget: required: the guess repeated (circle it again), which straw sang highest and lowest (own spaces), was your guess right, not sure yet, Rosa's lid choice (the setups repeated: highest note of them all, one lid), 9–12 Logbook (the lengths printed, the half question, the octave question answered here in its own space, the yes/no/same row filled on this page from step 10 (nothing is played on this page), CER prompts with empty lines), expect. Optional: the contrast picture of the contract page plan (priority 1) is not used here: a long straw with slow, wide waves beside a short one with fast, tight waves would show the answer before page 11; the two diagrams are on page 13. Measured with grey boxes: see the Self-check table (page 10).

## Page 11 — comic part 2 (panels 13–16)

### Panel 13
scene: The Hum Room table. The three children sit, each at their own holder with 8 straws standing in it. Teo holds his holder by its two ends below his chin, lips closed round the top of straw 1. One small puff cloud at his lips; no music note. Ines sits at the table beside him. Pia and Mira watch.
fx: "Pfff!"
- Teo: "Only a puff. No note!"

### Panel 14
scene: Ines turns one flat hand over the top of her other fist, like wind passing over a tube top (a gesture, no straw). Mira holds her holder below her chin, the top of her straw 1 resting lightly against her lower lip, and blows a thin stream across the top (a small dashed arrow passing over the opening). One music-note symbol above her straw.
- Ines: "Where does the wind go on the tubes?"
fx: "Hooo!"
- Mira: "Across the top!"

### Panel 15
scene: All three children play, holders below their chins, each blowing across the top of their own straw. Above Teo's holder: straw 1 with a low note symbol, straw 8 with a high note symbol (notes drawn on a little staff, the straw-8 note higher). Pia counts on her fingers: three.
caption: "Straw 1, straw 8, three times each. Then all eight."
- Pia: "The shortest sings the highest!"
- Teo: "Not the longest. I was wrong!"

### Panel 16
scene: Mira at the table, Logbook open at her "=" guess card. She holds her rubber just above it, not touching it yet, lips pressed together. Ines sits beside her, one hand on the table.
- Mira: "All the same? No."
- Ines: "What did it teach you?"
- Mira: "Each length has its own note."

budget: required: panels 13–16 (Teo's puff met first, the clue from Ines's question, Mira's across-the-top retry, straw 1 and straw 8 three times, then all eight; every guess compared: Pia's right, Teo's wrong, Mira's rub-out impulse begins and stops). Optional: none. Fullness about 80 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: Mira lowers the rubber and turns to the back of her Logbook, to the page headed with a star (her Best Wrong Guesses page). She writes "all the same: no" with a tiny row of straws. Teo, beside her, blows across his straw 1 a little harder, once: bigger sound lines, the same single note symbol. Ines sits with them.
caption: "Mira keeps her guess on her Best Wrong Guesses page."
- Teo: "Biggest? No: harder is louder!"

### Panel 18
scene: Teo holds his holder below his chin, straw 8 at his lip, and taps the straw with one finger, thinking; a small diagram bubble beside him shows a long straw and a short straw, each with one wave shape inside from the closed bottom to the open top (the short one half as long), and beside each top a small wobble trace over the same time: slow and wide for the long straw, fast and tight for the short one. Pia and Mira listen. Ines sits at the table.
- Teo: "The air inside wobbles!"
- Teo: "In short straws it wobbles faster."
- Pia: "The shortest straw sang the highest note."

### Panel 19
scene: The landing at dusk, the window closed. Everyone stands on the flat landing floor, away from the stairs. Signora Ines, standing on the floor with no stool, puts the round lid on the shortest tube; Mira cheers; Rosa and Luca watch. Faint wind lines start at the gap in the window frame.
- Mira: "So the shortest tube gets the lid!"
caption: "That windy night, nothing squealed. Luca slept."

### Panel 20
scene: Next Pull. Next morning on the landing, Luca sits on the flat landing floor by Rosa's door with a toy guitar: a small box with one rubber band stretched over it. He plucks the band with one fingertip, the box on his lap, his face away from it; one note symbol. Rosa stands in her doorway, within reach. Coil sits beside the guitar, antennae "?". hidden: no hand presses or shortens the band.
fx: "Plink!"
- Luca: "Always the same note!"
caption: "How can one band play high and low?"

budget: required: panels 17–20 (Mira keeps her guess on her Best Wrong Guesses page; Teo's later line agrees with his loud guess; the result explained in the children's words, the mechanism first said here by Teo, who has just played straw 8; the resolution: "The shortest straw sang the highest note." / "So the shortest tube gets the lid!"; Ines puts the lid on standing on the landing floor; that windy night Luca sleeps; Next Pull: Luca's toy guitar, one rubber band). Optional: the diagram bubble in panel 18 (priority 1). Fullness about 85 %.

## Page 13 — Well done + mark the map; The science of singing straws

### Well done (grown-up reads aloud; the 6–8 child draws)
- Pia points to circle 15 on the map. The worked example shows a tiny row of straws, long to short, with one music note, the trail coloured to circle 16, and Coil arriving last.
[6-8] Well done, explorer! Draw a row of straws in circle 15 on your map.
[6-8] Then colour Coil's trail to circle 16. Or tell a grown-up what to draw.
[9-12] You may add three words.

### The science of singing straws (grown-up reads aloud to 6–8; 9–12 alone)
[6-8] Say your idea first: why did the straws sing different notes?
- Two diagrams side by side, the same scale: a long straw and a short straw, each closed at the bottom, each with one wave shape inside from the closed bottom to the open top (the short one half as long, never more waves in the short straw); beside each top a small wobble trace over the same time: slow and wide for the long straw, fast and tight for the short one; a small dashed arrow passes across each top.
[6-8] Blow across the top of a straw. The **air** in it **wobbles**. The **shorter** the straw, the **faster** the air wobbles. Faster wobbles sound **higher**.
[9-12] Say or write yours first. Then check. The note is set by the air inside the straw, from the closed bottom to the open top. Half as long wobbles about twice as fast: the same note, one octave higher.

### Try this too (optional, any day; grown-up reads to 6–8, 9–12 alone)
[adult] A grown-up stays with you. Sit at a table. Play only your own straws; straws are never shared. Hold the holder by its two ends, below your chin. Blow gently. Dizzy? Stop, sit and breathe normally. Never walk or run with a straw at your mouth. The holder never goes to your mouth. Put nothing inside a straw, and never cut one. The holder cracks or a socket wall breaks? Stop. Put the parts away. A grown-up bins any broken bit at once.
[adult] Set-up: paper straws? A new set, marked and cut by a grown-up the day before. Lay each straw in the groove, its striped end against the wall. Push that end into the socket with the number its other end reaches, right to the bottom.
[adult] Play a straw with its top resting lightly against your lower lip. Blow a thin stream of air across the top, not into it. Play each one three times.
[6-8] 6–8: Make up a tune! You choose the straws and their order. Play it for someone.
[9-12] 9–12: Guess first. Then choose one thing to change, and name it. Change only one of these: how hard you blow, or straw 1 with its bottom end open. Blow gently first, then a little harder, once. Only a grown-up cuts straws.
[9-12] Straw 1 open: pull it out and hold it near its bottom, the end open. Keep your fingers off the end. Play it, then straw 8 in its socket.

### Show someone (any day, a grown-up with you; grown-up reads aloud)
[6-8] Show someone you choose, not a child under 3. Sit at a table.
[6-8] Put your straws in their sockets first, as for Try this too.
[6-8] Ask them to guess: will straw 1 or straw 8 sing higher?
[6-8] Then play straw 1, then straw 8. Only you blow your straws.
[9-12] 9–12: show them that straw 8 is half as long as straw 1.

budget: required: congratulations, mark_map (circle 15, trail to 16, worked example), say your idea first, two diagrams, why_68 (contract text, four short sentences for reading grade ≤ 3, bold key words; stage 3 rewrite, kept by the pre-review: two sentences fail reading_check), why_912 (verbatim), the 9–12 "say or write yours first", try_too 6–8 (a real choice: which straws and their order), try_too 9–12 (the child names the one variable, bounded to three; its own set-up), trytoo_safety (supervision, own straws, below the chin, dizzy, never walk, holder never to the mouth, nothing inside, no cutting, the stop line), the Try this too set-up (paper straws, the groove-and-socket method), show_someone (its set-up). Optional: none (loud_vs_high, priority 1, cut by the 2C fixer for room and because the 9–12 choice now asks the child to find it). Fullness about 95 % (estimate; not measured).

## Page 14 — Singing straws in everyday life + Find and count

### Everyday life (grown-up reads to 6–8; 9–12 alone)
[6-8] **Bottle music.** Blow across the top of a plastic bottle. It sings! Add water: the note gets higher.
[6-8] **Recorder.** Lift your fingers from the bottom up. The air inside gets shorter. The note gets higher.
[6-8] **Wind chimes.** The short rods ring the high notes.
[6-8] **Xylophone.** The short bars ring the high notes.

- Tile pictures (line art): a plastic bottle with some water in it on a table, a dashed arrow across its top, no person blowing (no glass); a recorder held by two hands cut at the wrist, two fingers lifted; wind chimes of six rods under a porch roof; a xylophone with a beater resting on it. No brands.

### Find and count (activity C, `find_and_count`)
- Scene: the courtyard on a music afternoon. Teo, Pia and Mira sit at a garden table, each with their own holder of straws; Signora Rosa sits beside Luca, who plucks his toy guitar; Signora Ines stands at the table; Coil on a flowerpot. Long straws and short straws are hidden round the scene: in a basket, behind a flowerpot, in a bicycle basket, on a windowsill, under the bench (each one clearly long or clearly short; none in anyone's mouth; nobody walks with a straw). Answer key upside down in a corner (11 pt, Mist).
[6-8] It is music afternoon in the courtyard! Find the hidden straws.
[6-8] How many long straws? How many short straws? Write it, or say it.

budget: required: four everyday tiles (each ≤ 2 sentences, no brands, nothing unsafe to imitate: a plastic bottle, never glass), activity C (find and count the long and the short straws), the courtyard scene with grown-ups (Signora Ines and Signora Rosa). Optional: none. Fullness about 80 %.

## Self-check

1. **Story need.** Page 12, panel 18 (Pia): "The shortest straw sang the highest note." and panel 19 (Mira): "So the shortest tube gets the lid!" The squealing tube is the one with "the highest note of them all" (page 4); the lid goes on whichever tube matches the straw that sang highest. Had the longest straw sung highest, the lid would go on the longest tube; had all sung the same, nobody could choose. The reader makes the same choice first, on page 10, from their own result.
2. **Answer leak before page 11** (`scratch/AC-1/s2b-r5-AC-1/check.py`: no `answer.tokens` or `mechanism_tokens` match on pages 1 and 4–10 outside the Grown-up check and the upside-down What to expect, scene lines and notes included). Cover: no sound lines or notes on any tube or straw, no lid on a tube. Panels 1–4: sound lines rise from the whole row with a "?", no tube singled out; the lid is near no tube. Panels 5–12: no straw played; guess cards show rings and "=" only, no notes. Pages 7–9: one music-note symbol of one size over any straw played; no picture places one note higher or bigger; the results card is empty. Page 10: tick cards repeat the guess pictures; the Logbook "higher?" row is empty; the contrast picture is not used.
3. **Guesses.** Teo, panel 9: "My guess: the longest straw!" (reason: "Biggest is loudest!", wrong). Mira, panel 10: "My guess: they all sing the same." ("They're all the same straws.", wrong). Pia, panel 11: "My guess: the shortest straw." ("Small things squeak, like a mouse!", right, a surface reason). Compared: the reader first on page 10 ("Your guess: A, B or C? Tick it again." / "Was your guess right?"); Pia and Teo in panel 15 ("The shortest sings the highest!" / "Not the longest. I was wrong!"); Mira in panels 16–17 (rubber up, then kept on her Best Wrong Guesses page). Teo's later line agrees with his loud reason (panel 17: "Biggest? No: harder is louder!"). The mechanism is first said in panel 18 by Teo, who has just played straw 8.
4. **Words** (after the 2C fixes; `$P tools/wordcount.py content/AC-1/script.md`: WORDCOUNT OK; the two adult-page WARNs are decided in mm below).

   | page | 6–8 | 9–12 | adult |
   |---|---|---|---|
   | 1 | 10 | 0 | 36 |
   | 2 | 0 | 0 | 473 |
   | 3 | 0 | 0 | 770 |
   | 4 | 53 | 0 | 0 |
   | 5 | 59 | 0 | 0 |
   | 6 | 59 | 15 | 0 |
   | 7 | 0 | 0 | 181 |
   | 8 | 0 | 0 | 544 |
   | 9 | 0 | 0 | 281 |
   | 10 | 89 | 92 | 82 |
   | 11 | 54 | 0 | 0 |
   | 12 | 59 | 0 | 0 |
   | 13 | 129 | 129 | 156 |
   | 14 | 100 | 0 | 0 |

5. **Budget** (after the 2C fixes: `$P tools/page_skeleton.py scratch/AC-1/s2cfix-r5-AC-1/skel.md --numbers 2,3,7,8,9,10 --out scratch/AC-1/s2cfix-r5-AC-1/skel`; the skeleton is generated from this script's text by `scratch/AC-1/s2cfix-r5-AC-1/mkskel.py`, with 1.1 h, 34 g and 1 plate in place of the placeholders): SKELETON OK. No safety line was dropped, shortened or weakened, no type made smaller.

   | page | used mm of 267 | free mm | free % | fits (the stop) | 10 % target (240.3 mm) |
   |---|---|---|---|---|---|
   | 2 | 261.5 | 5.5 | 2.1 | yes | missed by 21.2 mm |
   | 3 | 266.3 | 0.7 | 0.3 | yes | missed by 26.0 mm |
   | 7 | 166.3 | 100.7 | 37.7 | yes | met |
   | 8 | 258.8 | 8.2 | 3.1 | yes | missed by 18.5 mm |
   | 9 | 265.4 | 1.6 | 0.6 | yes | missed by 25.1 mm |
   | 10 | 255.9 | 11.1 | 4.2 | yes | missed by 15.6 mm |

   How the fixes were made to fit: "Cutting the straws" moved to the top of page 3 (contract `cutting_adult`, `sharp_tools`, `offcuts`, `own_straws` set to page 3); the hazards line and "Mark the straws" sit at the end of page 2; long Grown-up-check paragraphs split so the two columns balance; the optional "What to expect (for you only)" paragraph of page 3 cut (its facts are in the page 8 help box and the page 10 upside-down box); the "A straw will not go in?" row moved to page 7 under step 3, where it is needed; the page 8 step pictures planned at 56 × 28 mm (icons) and the page 9 step pictures at 33.6 × 20 mm; page 13 loses the optional loud_vs_high lines. Pages 3 and 9 have under 2 mm free: stage 3 adds no word to them. Pages 1, 4–6, 11–14 not measured: 1 about 70 %, 4 about 75 %, 5–6 about 80 %, 11 about 80 %, 12 about 85 %, 13 about 95 % (the Try this too set-up was added), 14 about 80 %. Optional blocks left, in the order they would be cut: the diagram bubble (panel 18); Coil's "!" (panel 5).
6. **Judge tensions.** D vs E: before page 11 pictures show the holder, the groove, straws going in and one same-size note over any straw played; the tubes' squeal comes from the whole row with a "?". H vs R: one plain recall caption on page 5 (water clock), the link-back prompt only in the Grown-up check; no episode number. K vs N: the answer and the close pairs are only in the Grown-up check and the upside-down box on page 10; the steps ask open questions.
7. **No back and forth.** Page numbers printed: page 1 "page 2 first" (to 2); page 2 "up to page 13", "page 14" (twice), "page 8 says how" (to 8); page 3 "page 13" (the "What to expect (for you only)" paragraph with "page 8" and "page 10" was cut); page 6 "the next page" (to 7). All forward (`tools/check_pointers.py AC-1 --story content/AC-1/script.md`: OK). Steps 1–4 (page 7): supervision, own straws, holder-not-to-mouth and stiff-push lines at the top; the holder's place and way round in the set-up line; the grown-up alternative and between-marks rule under step 2; the two-straws rule and the tight-straw row under the check line; pictures on page 7. Steps 5–7 (page 8): the full mouth and safety block (with the hold-steady line and the on-its-back put-down line), the pause line with its state and restart, the nine-row help box (stop row included) on page 8; every row that takes a straw out says how it goes back in (groove, striped end against the wall, the socket of the mark it reaches). Steps 8–16 (page 9): the full mouth and safety block again, how to play, fair test, the stop row in full, the results card; the help box is also in view on facing page 8. Page 10 has its own spaces for every answer and repeats the guess and the story set-ups; nothing is played on page 10 (the Logbook row is filled from step 10). Page 13 Try this too carries its own set-up (paper straws: a new set cut the day before; the groove-and-socket method) and safety lines; Show someone puts the straws in as for Try this too, on the same page.
8. **Against the contract** (applied by the 2C fixer s2cfix-r5-AC-1: recall, explorers_question and why_68 now match the script, why_68 as "Blow across the top of a straw, and the air inside wobbles. …"; the descriptions in (d) are updated; see `judges/logs/AC-1/script_review_fixes.md`). 2B's note was: (a) `recall.sentence`/regex: the contract's 14-word sentence breaks the 6–8 cap of 12 in any caption; the script uses "In the water clock, less water made the pointer drop more slowly." (12 words; required line `recall` fails until changed). (b) `explorers_question`: 13 words; the script uses "What makes one straw sing high and another sing low?" (10). (c) `science_statements.why_68`: its first sentence has 15 words; the script uses "When you blow across it, the air in a straw wobbles. In a short straw it wobbles faster, and faster wobbling sounds higher." (d) Descriptions only: `page_plan` 9 "steps 8-11" is now steps 8–16; `guess2.note` step 11 is step 16; `next_pull.panel` is Luca, not a girl; `model_checks` step numbers (choose two = step 12, all eight = step 10, Try it = step 5). (e) `failure_rows` weak note: the script adds "pull it out" before the tape and "push it back in" after it (the regex still matches).
