---
exp_id: DY-3
title: "Rubber-band Racer"
stage: 2B story script (s2b-r7-DY-3, 2026-12-10)
reading_scope: all-read-aloud
pages: 14   # contract stage1_fit (page ladder: 14)
panels: 20   # contract.panels: 12 before the instructions (p4-6, 4 each), 8 after (p11-12, 4 each)
source: experiments/DY-3/contract.json, spec.md, content/DY-3/premise.md; stage-1 skeleton scratch/DY-3/s1-r7-DY-3/skel.md. Stage 2A (CAD) runs in parallel: no cad/ folder existed when this was written.
placeholders: "none left: every {{cad:...}}, {{mesh:...}} and {{plates_220}} filled by the 2C fixer (s2cf-r7-DY-3) from experiments/DY-3/cad/."
---

# DY-3 — story script

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:`, `note:` and figure notes are not counted. Instruction text the grown-up reads aloud to 6–8 (and 9–12 read alone) is tagged `[adult]`.

One word per idea (contract `glossary`): **wind** (never twist, crank, rev); **back wheels** (never rear or drive wheels); **tyre** (never rubber ring, tread); **hook collar** (never "hook" alone, never clamp; the band loops over "the post of the hook collar", through "the gap in its ring"); **chassis** (never frame, body); **band** (never elastic, never motor). The two linked bands that drive the racer are "the long band"; the two on the back wheels are "tyres". The string's marks are "marks"; the 3 m mark is "Signora Rosa's line" (the chalk line).

Held on every panel (judge F reads the comic as modelled behaviour): the racer runs only on the dry, covered passage floor, along the string; nobody stands or sits in front of it; it is wound held low over the floor (back wheels lifted a finger's width), back wheels pointing away from faces, and let go on the floor; nobody puts a face near a back wheel. Signora Ines is always in the passage within reach of the children when the racer runs. The puddle lies outside the bin-store door, beyond the chalk line, in the open courtyard: no child stands in it or reaches into it; the racer never touches it; Signora Ines fetches the racer, the children stay under cover. Rain falls only outside the passage cover. The printer is never shown running. Coil sits by the chalk line or on Mira's Logbook, never in the racer's path. Before page 11 no picture shows the racer moving, a run length, a stop point on the string, a filled card or tyres on the wheels.

## Page 1 — cover

Blocks:
- Title (big): **Rubber-band Racer**
- Cover picture: scene: the covered courtyard passage of Spindle Street, rain falling beyond its arches. The racer stands still on the floor at a start line, the long band hooked on, back wheels bare; a string runs straight away from it along the floor with a mark every 50 cm, its far end out of the picture. Mira, Teo and Pia kneel beside the start line, behind the racer, not in front of it; Signora Ines stands behind them. Coil sits on the floor by the string. hidden: no motion lines, no stop point, no tyres, no chalk line or puddle in view (they are beyond the picture's edge). Alt text: "A printed racer at a start line in a covered passage. Three children kneel behind it."
- Explorer's Question (magnifier box, label "Explorer's Question"; child 6–8 read-aloud, 9–12 alone):

[6-8] How many winds carry our racer to the line?

- Facts strip (adult helper; icons and short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 2 · 45 min (6–8), 60 min (9–12) · Print about 1.9 h, 58 g (model estimate) · Indoors, on a smooth floor 5 m long · Builds on: a fair test changes one thing · Grown-up: page 2 first.

note: 1.92 h, 58.0 g, 2 plates from cad/check_mesh.json (2C fixer).

- POE icons: Guess · Watch · Explain.

words: 6–8: 9 (the Explorer's Question).

budget: required: title, cover without the answer, explorers_question, facts strip. Optional: POE icons (priority 1). Fullness about 70 %.

## Page 2 — What you need + Grown-up check (adult helper)

Blocks (pictures with labels, then the Grown-up check, which runs on over page 3):
- **Who's who** strip (labels): Mira — measures · Teo — notices · Pia — builds · Coil — the snail · Signora Ines — workshop keeper · Signora Rosa — neighbour on the ground floor.
- Part tiles (names as printed in every step): ×1 chassis · ×4 wheel · ×1 hook collar · ×1 gauge · ×2 big wheel (Try this too). The chassis tile shows its four clips, each with a straw piece already in it, and the front peg; the wheel tile shows the groove round its edge; the hook collar tile shows its hub, its post and the gap in its ring; the gauge tile shows its marks (15 and 110, mm from the stop face) and its square corner. A dot drawn on one back wheel (marker) in the wheel tile.

[adult] **Needed:** 2 wooden skewers, 3 to 4 mm thick, plus 1 spare (you cut them) · 1 straw, 5 to 7 mm wide · 4 rubber bands, about 6 to 8 cm long (2 linked as the long band, 2 as tyres), plus 2 spare · string, about 5 m · a ruler and a marker (you mark the string and one back wheel) · strong scissors or side cutters (grown-up only: skewers and straw) · tape (start line; a loose wheel) · a smooth, dry, hard floor at least 5 m long (tiles, wood or lino; not a carpet).
[adult] **Nice to have:** pencil (write, or say it) · journey map on paper, A3 or 2 × A4 (mark circle 22) · coloured pencils or markers (map and page 14) · a clock or timer (9–12, Try this too) · yoghurt pot (keep the parts).
[adult] **Sizes:** clip size M is printed (straw 6 to 6.75 mm wide); straw 5 to 6 mm: clip size S; wider: L. Each is a whole chassis (`single_parts/`).

### Grown-up check (`::: grown-up`, line-height ≥ 1.35; runs on over page 3)

[adult] **Plan.** Essential: up to page 13. Another day: page 14 and Try this too (not part of the session). Pause? After step 8 (unhook the long band; keep the racer in the pot). **Times:** print a day ahead, about 1.9 h, 58 g (model estimates); test fit 3 min; skewers, straw and string 10 min; set-up 2 min; session 45 min (6–8) or 60 min (9–12), without Try this too; clean-up 3 min.
[adult] **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: `dist/print/DY-3/`. Bed 220 mm or more: `bed_220mm/`, 2 plates. A1 mini: `bed_180mm/`, 2 plates. **Clear the prints:** peel off any brim or loose strings with your fingers only, never a blade, and never sand them; bin them.
[adult] **Skewers (5 min): you cut, never the child.** Cut two skewers to the 110 mm mark on the gauge and snip off both points; the cut ends must be blunt. Run a finger over each end: no point, no splinter; if not, cut again. Cut a spare skewer for the pot. The cutter stays with you. **Bin the points and offcuts straight away.**
[adult] **Straw pieces (3 min).** Lay the straw along the gauge and cut four 15 mm pieces. Snap one piece into each of the four clips of the chassis, from above, until it clicks in. They stay there: the child never handles a loose straw piece.
[adult] **Test fit (3 min), right after printing,** so a reprint is done before session day. Cut the skewers and straw pieces first. Slide a skewer through the two front straw pieces: it must turn freely when you flick it. Straw squeezed, skewer stiff: print the next clip size up (M → L). Straw loose, it slides out of the clip: print clip size S; until then you keep the loose straw pieces. A new chassis: snap new straw pieces into it. Push a wheel and the hook collar onto a skewer: neither must turn on it. Loose: one turn of tape on the skewer under the hub. **A new part is printed before the next session, never during it.**

note: 110 mm and 15 mm confirmed against cad/features.json (gauge mark_15, mark_110; oracle skewer 110, bushing 15). Straw seat: "snap the 15 mm straw in from above" (features.json clip faces). Clip ladder S 6.0 / M 6.75 / L 7.5 (print_notes Fits). Plates: 2 on both beds (check_mesh a1mini native, 2 plates).

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: every `page_plan.2.required` line (whoswho, bom, needed_row, nice_row, plan, printer_adult, clear_prints, sharp_tools, blunt_ends, straw pieces, test_fit, reprint_before_next, string), the S/M/L line, the day-before `adult_prep` entries in the order the adult does them. Optional: none. Fullness: skeleton page 2 had 45 mm free (spec §14); this text adds about 4 lines (print pack, clip S, blade line, sixth mark): estimate 88 %.

## Page 3 — Grown-up check, continued (adult helper)

[adult] **The string and the dot (2 min).** Mark the string every 50 cm with the ruler and the marker, the first mark 50 cm from the end. Signora Rosa's line in the story is the sixth mark, 3 m from the start. Draw a dot on the side of one back wheel: **one wind is one full turn of that wheel.**
[adult] **Session day, set-up (2 min).** Lay the string straight along the floor, its end on the start line (a piece of tape). The far end of the string is clear: no stairs, no door opening into the path. Nobody stands or sits in front of the racer. Pets out of the room. The floor is dry.
[adult] **Check before every session:** the clips, the hook collar, the wheel hubs and the skewers. A cracked or snapped-off piece: bin it straight away. A split or bent skewer: use the spare, and cut a new one before the next session. Check every band: a cracked, sticky or stiff band goes in the bin; use a spare.
[adult] **While you test: stay with your child for the whole session.** **You do:** print, cut the skewers and the straw, mark the string and the wheel, check the bands, count the winds out loud with the child, and stay. **The child does:** builds, guesses, winds, lets go, marks and records. A stiff push? You push the wheel or the hook collar on (or pull a wheel off) while the child holds the skewer. Hard to stretch a band? You stretch it while the child guides it into place.
[adult] **Stretching a band.** Stretch a band with it held low and pointing away from faces.
[adult] **Winding and letting go.** A grown-up stays with the child. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces: hold the chassis in one hand and turn the wheel with the dot by its edge. Wind 20 times at the most. Fingers and hair stay away from the back axle while it is wound. Set the back wheels down on the start line, then let go on the floor only, never in the air, never aimed at a person or a pet. After letting go, hands stay off the racer until its wheels stop.
[adult] **Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session, never during it.
[adult] **Younger children in the house (under 3):** bin any broken bit, such as a snapped clip, and the skewer points straight away; keep the spare rubber bands and the straw out of their reach, and store the racer in its pot out of reach. Every printed part is bigger than 30 mm; the straw pieces stay clipped in.
[adult] **In the story,** the children run the racer down an empty, covered passage, nobody in front of it: at home too, nobody stands in its path. A rain puddle lies outside the bin-store door: at home, run the racer only on a dry floor, away from water.
[adult] **Clean-up (3 min), straight after the session:** after the last run, when the wheels have stopped, you unhook the long band so it is not kept stretched, and take off the tyres. Keep the racer in one piece in the pot, with the string and the spare skewer. Worn bands and broken bits go in the bin.
[adult] **Ask, don't tell.** Let the child build and test; don't take over. At the guess, ask: "Why do you think so?" When the wheels spin, ask "What do you think is wrong?" before you help; let it surprise them, then give the smallest hint: "Look at the back wheels." Before you read the science page, let the child explain first. Link back: "In a fair test, what do we keep the same?" Next day, ask: "Where did the push come from?"

words: 6–8: 0 (adult page). 9–12: 0.

budget: required: every `page_plan.3.required` line (set-up, supervision, you_do/child_does, winding_safety, release_floor, nobody_in_path, inspect, bin_broken, stop_condition, small_parts, story-world hazards: path and puddle, clean_up, ask_dont_tell with five prompts). Optional: none. Fullness: skeleton page 3 measured with room (spec §14); estimate 80 %.

## Page 4 — comic part 1 (panels 1–4)

### Panel 1
scene: The covered passage along the courtyard of Spindle Street. Rain pours beyond the arches. Signora Rosa (silver curls, plum cardigan) stands at her ground-floor door holding a folded paper note; Mira, Teo and Pia come along the passage. hidden: no racer.
caption: "Rainy bin day at Spindle Street. Signora Rosa has a note."
fx: "Splish!"

### Panel 2
scene: The far end of the passage: the bin-store door, a chalk line on the passage floor; the bin-store door is beside the passage, not across it. About two string marks (1 m) past the line, out in the open courtyard, a wide rain puddle begins. Signora Rosa points down the passage. The children stand beside her, dry under cover.
- Rosa: "This note must reach the bin store."
- Rosa: "But nobody wants to walk in the rain!"

### Panel 3
scene: Close-up of the chalk line, the puddle beginning a little way past it in the open courtyard. Signora Rosa's finger points at the line.
- Rosa: "Stop it on my chalk line."
- Rosa: "Not past it, into the puddle!"

### Panel 4
scene: Pia holds up a rubber band, a heap of "just in case" bits in her other arm (a cork, a clothes peg, a cotton reel). Teo and Mira look at the heap. Coil sits by the wall, antennae "?". hidden: no racer.
caption: "Pia brings a cork, a peg and a reel. Coil the snail watches."
- Pia: "A rubber band racer can carry the note!"

words: 6–8: see Self-check 4.

budget: required: Signora Rosa named (panel 1), the note, the chalk line, the puddle (setup `puddle`), Pia's plan and heap (her Arc 4 beat), Coil named in a caption. Optional: fx "Splish!" (priority 3). Fullness about 75 %.

## Page 5 — comic part 1 (panels 5–8)

### Panel 5
scene: The Hum Room door opens onto the passage. Signora Ines brings a pot: a printed chassis with its straw pieces clipped in, four wheels, a hook collar, a gauge, two skewers with blunt ends, rubber bands. The children gather round her. hidden: the racer is not put together; no tyres.
caption: "Signora Ines printed a racer for them."
- Ines: "Chassis, wheels and a hook collar."

### Panel 6
scene: Mira kneels by the wall and lays a string straight along the passage floor, from a tape start line to the chalk line. She touches a mark on it. Teo counts on his fingers. Ines stands behind them.
- Mira: "A mark each 50 cm."
- Teo: "One, two, three, four, five, six marks!"

### Panel 7
scene: Mira shows six fingers and Teo counts beside her; the string runs to the chalk line behind them. Signora Rosa watches from her door.
caption: "Mira and Teo count six marks. The line is 3 m away."

### Panel 8
scene: Teo holds up Mira's yellow Logbook, open at an empty page. Mira and Pia lean in. Ines beside them. hidden: no racer runs.
- Teo: "One test, one change."
- Ines: "Change only the winds. Keep the rest."

words: 6–8: see Self-check 4.

budget: required: the parts named as on page 2 (chassis, wheels, hook collar), Ines named, the six marks / 3 m (setup `line_3m`), the recall (contract `recall`, split over two bubbles of ≤ 8 words; one recall only). All names spoken or captioned by panel 8: Rosa (p1 caption), Pia (p4 caption), Coil (p4 caption), Ines (p5 caption), Mira (p6 bubble label and p8), Teo (p6). Optional: none. Fullness about 75 %.

## Page 6 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Pia has put the racer together (no tyres); she sets it at the start line, hands on the chassis, about to wind. Teo holds out his hand: "wait". Ines beside them. hidden: nothing is wound; nothing runs.
- Teo: "Wait! Guess first, then Go!"

### Panel 10
scene: Ines kneels by the racer and holds up her fingers, counting. Teo grins and holds up a card with "5". hidden: nothing runs.
- Ines: "How many winds to the line?"
- Teo: "My guess: 5 winds, it's a tiny car!"

### Panel 11
scene: Mira holds up a card with "20"; Pia holds up a card with "15". Both cards are held by the guessers. Coil by the string, antennae "?". hidden: nothing runs.
- Mira: "My guess: 20 winds, the most!"
- Pia: "My guess: 15 winds, far but not farthest."

### Panel 12
scene: The three children tap fists over the racer, each holding their card (5, 20, 15). Ines beside them. hidden: no result, no run.
- All: "Go!"
caption: "Your turn! Guess first."

### Guess first! (box under panel 12; grown-up reads to 6–8, 9–12 alone)
[6-8] Guess first! If you wind 20 times, how far will it go?
[6-8] Tick a picture. Say it or write it.
- Picture choice (contract `choice_sets`): three cards that differ by shape: guess-short (the racer with a short arrow, one mark of string), guess-middle (a middle arrow, three marks), guess-long (a long arrow, six marks). No card shows the chalk line, a number of winds or tyres.
[9-12] 9–12: "If 5 winds go ___ m, 10 winds go ___ m, because ___."
[9-12] Guess for 15 and 20 winds too: ___ m, ___ m.

words: 6–8: see Self-check 4.

budget: required: Teo's beat (he stops the build before anyone winds: guess first), Ines asks, three guesses held by their guessers (contract regexes; reasons are surface features), guess_first, the hand-off caption. Optional: none. Fullness about 85 %.

## Page 7 — Build it (grown-up reads aloud; the child does the steps with the pictures)

Parts strip (×N, contract names): ×1 chassis (straw pieces already in) · ×2 skewer · ×1 hook collar · ×4 wheel · ×1 gauge · ×2 band.

[adult] **A grown-up stays with you. The skewer ends are blunt. Never take the straw pieces out of the clips.** A stiff push? A grown-up pushes the wheel or the hook collar on while you hold the skewer.
[adult] **1.** Slide one skewer through the two front straw pieces, until the same length sticks out on each side.
[adult] **2.** Slide the other skewer through a back straw piece, the hook collar, then the other back straw piece.
[adult] **3.** Look: the same length sticks out each side; the hook collar is in the middle.
[adult] **4.** Push a wheel on each skewer end, hub side out, until it almost touches the chassis.
[adult] **5.** Lay the gauge against the chassis and a skewer: does each skewer sit square?
[adult] **Stretch a band with it held low and pointing away from faces.** Hard to stretch? A grown-up stretches the band while you guide it into place.
[adult] **6.** Link two bands into one long band.
[adult] **7.** Loop one end of the long band over the front peg.
[adult] **8.** Slip the other end through the gap in the ring, over the post of the hook collar.
[adult] **Check:** the racer stands on four wheels. Flick a back wheel: it turns with its skewer, freely.
[adult] **A wheel or the hook collar turns on its skewer?** Ask a grown-up to put one turn of tape on the skewer under the hub.
[adult] **A skewer is not square?** Ask a grown-up to press the straw pieces fully into their clips.
[adult] **A skewer is stiff in the straw?** Ask a grown-up: the straw may be squeezed. A new chassis in the next clip size is printed before the next session.
[adult] **A part cracks, or a skewer splits?** Stop. Put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session.

Figure notes (Stage 3): eight pictures, 42 × 32 mm in a 4-column grid; no characters; hands cut at the wrist; no tyres on any wheel. Step 1: the chassis from above, a skewer entering the front pair of straw pieces, arrow along it. Step 2: the skewer passing through a back straw piece, the hole of the hook collar (held between the back clips, at the middle, features.json rear_axle y = 0), then the other straw piece. Step 3: the chassis from above, two equal arrows for the skewer ends, the collar in the middle. Step 4: a wheel on a skewer end, hub facing out, arrow inward to a thin gap (1.5 mm) from the chassis side; "×4". Step 5: the L of the gauge against the chassis side and the skewer, a tick and a cross icon. Step 6: two bands linked through each other. Step 7: one end looped over the front peg. Step 8: the other end through the gap in the collar's ring and over its post, the long band straight along the chassis (not wound). Help rows have a small icon each.

words: 6–8: 0 (instructions the grown-up reads, tagged [adult]). 9–12: 0.

budget: required: supervision, blunt ends, straw stays in, the stiff-push alternative, parts strip, steps 1–8 (one action each; each placing step says where the part rests and which way round), the check line, the build help rows (loose wheel, stiff skewer, crack). Optional: none. Fullness: skeleton had 6 steps at 56 × 40 mm; 8 steps at 42 × 32 mm plus three help rows: estimate 85 % (2C to measure).

## Page 8 — Try it 1: the first run (grown-up reads aloud; the child does)

[adult] **A grown-up stays with you.** Dry floor, pets out of the room. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop.
[adult] **9.** Try it: wind 10 times. Hold the chassis over the start line, back wheels a finger's width up. Turn the wheel with the dot by its edge, its top towards the back. One full turn is one wind. A grown-up counts with you.
[adult] **10.** Hold that wheel still and set the back wheels down on the start line. Let go, and watch the back wheels.
[adult] **11.** Where did it stop? Say the mark next to the back wheels, or lay a pencil there.

### If it doesn't work (adult helper, reading it with the child)
[adult] **The wheels spin, and the racer hardly moves?** What would help the wheels grip the floor? Stretch one rubber band into the groove of each back wheel, as a tyre: hold it low, pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it. Try again.
[adult] **The long band unwinds, but the axle does not turn?** Set the racer on the floor. Let the long band unwind fully: hands off until it is slack. Then slip it through the gap, over the post of the hook collar.
[adult] **A wheel or the hook collar turns on its skewer?** Ask a grown-up to put one turn of tape on the skewer under the hub.
[adult] **The racer curves to one side?** Lay the gauge against the chassis again; push each wheel until it almost touches the chassis, a thin gap left.
[adult] **The racer stops early, wheels stiff?** Ask a grown-up: the straw may be squeezed. A new chassis in the next clip size is printed before the next session.
[adult] **Tyres on, but it still hardly moves, or the tyres spin at the start?** Try 10 winds; ask a grown-up for a different pair of bands.
[adult] **A band snaps, or a part cracks, or a skewer splits?** Stop. Put the parts away. A grown-up bins any broken bit straight away. Ask a grown-up: a new band, or a new part printed before the next session.

Figure notes (Stage 3): steps 9–11 pictures 56 × 40 mm; no characters; hands cut at the wrist; back wheels bare. Step 9: side view, one hand on the chassis, back wheels a finger's width above the tape line, the other hand's fingers on the edge of the wheel with the dot, a curved arrow (top of the wheel towards the back), the long band wrapping round the hub of the hook collar, "×10". Step 10: the back wheels set down on the tape line, a hand opening above the racer, an eye icon at the back wheels; no motion lines, no spin marks. Step 11: a pencil beside the string, a "?" over the string marks. Help rows: small icons (tyre in a groove; band over the post; tape on a skewer; gauge; clip; two bands; stop hand).

words: 6–8: 0 (tagged [adult]). 9–12: 0.

budget: required: winding_repeat_p8 and every winding/release line, steps 9–11 (step 9 "Try it:" is the bare-wheel run; the step text does not explain the failure), if_it_doesnt_work with one row per `failure_rows` entry. Optional: none. Fullness: as skeleton (spec §14), estimate 80 %.

## Page 9 — Try it 2: how many winds? (grown-up reads aloud; the child does)

[adult] **A grown-up stays with you.** Dry floor, pets out of the room. Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop. **Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away.
[adult] **Fair test:** tyres on, the same floor, the same start line, the same direction. Only the number of winds changes.
[adult] **12.** Tyres on? One band in the groove of each back wheel. Stretch it held low, pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it.
[adult] **13.** 6–8: choose three wind counts from 5 to 20. 9–12: 5, 10, 15 and 20.
[adult] **14.** Hold the chassis over the start line, back wheels a finger's width up. Turn the wheel with the dot: one full turn is one wind. Wind your first count; a grown-up counts with you.
[adult] **15.** Hold that wheel still, set the back wheels down on the start line, and let go.
[adult] **16.** Read the mark next to the back wheels and write it: 6–8 in the card (or say it), 9–12 in the Logbook on page 10.
[adult] **Between two marks?** 6–8: say the nearer mark. 9–12: measure from the last mark with the ruler and add it.
[adult] **17.** Do steps 14 to 16 for each count. 9–12: three runs for each.
[adult] **18.** Which count stops the racer on Signora Rosa's line, the sixth mark? None on the line? Choose a count between your two closest, and try it.
- **My results card** (6–8): two rows, "winds" and "it stopped at (m)", four empty columns.

Figure notes (Stage 3): steps 12, 14, 15 and 16 in one row of a 4-column grid, 42 × 32 mm; steps 13, 17, 18 and the "Between two marks?" line are text lines under the grid (no picture); no characters; hands cut at the wrist. Step 12: one band stretched into the groove of a back wheel, arrow round the groove, "×2". Step 14: as step 9 (hand on the chassis, wheels a finger's width up, fingers on the dotted wheel's edge, curved arrow) and "winds?". Step 15: wheels set down on the tape line, a hand opening. Step 16: a pencil and the empty card. No figure shows a run length, a stop point or a filled card.

words: 6–8: 0 (tagged [adult]). 9–12: 0.

budget: required: winding_repeat_p9 and the safety lines, fair test, steps 12–18 (one action each; step 14 gives the count to wind), the results card on the step-16 page. Optional: none. Fullness: skeleton page 9 (spec §14) plus a Stop sentence and two short steps: estimate 85 %.

## Page 10 — What did you find? + 9–12 Logbook + What to expect

### What did you find? (grown-up reads to 6–8, 9–12 alone)
[6-8] Your guess: a short, middle or long run? Tick it again.
[6-8] What happened? Did your biggest count go farthest?
[6-8] How many winds stopped it on the line? Not sure yet?
[6-8] Not sure is a real answer: run it again another day.
- Tick row: the three guess cards again (the same drawings as Guess first!), plus a box "not sure yet".
[6-8] **Signora Rosa's line** is the sixth mark, 3 m. My racer stops on the line with ___ winds.

### 9–12 Logbook (9–12 alone; fill it in as you run)
[9-12] **9–12 Logbook.** Fill it in as you run.
- Table: winds 5 / 10 / 15 / 20 × run 1 (m), run 2 (m), run 3 (m), middle (m). Every cell empty.
[9-12] Put your three runs in order; the middle one is the middle value.
[9-12] Draw a bar for each middle value in the bar chart.
- Layout note (stage 3): the Logbook table and the bar chart sit side by side (table about 92 mm, chart about 86 × 40 mm).
- Bar chart: four empty bars labelled 5, 10, 15, 20 winds; axis 0 to 5 m in 0.5 m steps (the string's marks).
[9-12] Look at the middle column. Did 10 winds go twice as far? Did 20 winds go four times as far?
[9-12] **Claim:** What did more winds do? ___
[9-12] **Evidence:** What did you see? Write your middle values. ___
[9-12] **Reasoning:** Why? ___

### What to expect (grown-up only; `::: grown-up` block, printed upside down)
[adult] **What to expect (grown-up only).** Model estimates, not a bench test. Bare back wheels spin on a smooth floor and the racer moves only a little (a few centimetres; on a grippy floor up to about half a metre). With tyres on: 5 winds about 1 m, 10 winds about 2 m, 15 winds about 3 m, 20 winds about 3.5 to 4 m, less than four times 5 winds. Bands and floors differ: your own numbers count. If more winds do not go farther, check the tyres are on and the long band is looped over the post of the hook collar; then run again.

note: checked against cad/oracle.json (w5 1.14, w10 2.08, w15 3.03, w20 3.97, ratio 3.47, bare10 0.04 nominal; p95 about 0.5 m per review row 14).

words: 6–8: see Self-check 4 (choices, not story). 9–12: see Self-check 4.

budget: required: What did you find (the guess repeated, the line count, not sure yet), the 9–12 Logbook with its own table and spaces, the bar chart, CER prompts with empty lines only, What to expect upside down. Optional: none. Fullness: skeleton page 10 (spec §14); estimate 85 %.

## Page 11 — comic part 2 (panels 13–16)

### Panel 13
scene: The passage floor. The racer, back wheels bare, sits a hand's width past the start line; its back wheels are blurred, whizzing round in place. Pia let go a moment ago, kneeling behind it. Ines stands behind the children. Nobody is in front of the racer.
fx: "Zzzip!"
caption: "Ten winds. The racer creeps a hand's width."

### Panel 14
scene: The racer's wheels have stopped. Teo kneels to one side of the racer, his face well above it, looking at the back wheels. Mira and Pia kneel behind. Ines, standing, only raises an eyebrow.
- Teo: "The wheels spin, but it stays!"
- Ines: "What do you think is wrong?"

### Panel 15
scene: Pia puts her heap of "just in case" bits aside into the pot and holds up only two rubber bands. She stretches one into the groove of a back wheel. Mira watches.
- Pia: "Only one change: two tyres."
- Mira: "Now they can grip the floor."

### Panel 16
scene: The racer, tyres on, has run far down the string; Mira kneels at the mark where it stopped, pencil on the mark; Teo walks back with it. Behind them, two earlier stop points are marked with small pencil crosses beside the string, the second nearly twice as far from the start as the first. Ines behind the children; nobody in front of the racer.
caption: "Tyres on. 5 winds: about 1 m. 10 winds: about 2 m."
- Teo: "My 5 winds only went 1 m!"

words: 6–8: see Self-check 4.

budget: required: the characters' bare-wheel failure after the reader's own (Try it first, page 8), Ines asks before helping, Pia's one-change fix (her Arc 4 beat: fewer things, not more), the runs. Optional: Mira's "Now they can grip the floor." (priority 1). Fullness about 75 %.

## Page 12 — comic part 2 (panels 17–20)

### Panel 17
scene: Mira has wound 20 winds; the racer rolls past the chalk line and stops at the very edge of the puddle (it does not touch the water). The children stay under cover, behind the chalk line; Ines stands with them, then Ines fetches the racer while the children stay under cover. Signora Rosa at her door gasps.
caption: "20 winds: past the line, nearly into the puddle!"
- Rosa: "Oh! My note!"

### Panel 18
scene: Mira's eraser hovers over "20" in her Logbook. Ines kneels beside her. Mira stops, smiles, and writes it on the "Best Wrong Guesses" page instead.
- Ines: "What did it teach you?"
- Mira: "Too far! 20 is my Best Wrong Guess."

### Panel 19
scene: Pia has wound 15 winds; the racer stops right on the chalk line. Ines stands with the children behind the start line. Teo points at the line, jumping. Mira writes "15" in the Logbook. Signora Rosa claps at her door.
- Pia: "15 winds: right on the line!"
- Teo: "More winds, farther. 15 is just right."

### Panel 20
scene: Next bin day, later. Signora Rosa tapes her folded note on the chassis; Pia sets the racer on the start line. Then a small inset: back in the Hum Room, Pia parks the racer on the shelf beside the two printed tops from the longest-spin contest; behind them lies a small curved shape like an upside-down boat. Teo spins it one way on the table; it slows and stops. Coil beside it, antennae "?".
- Rosa: "Every bin day: 15 winds!"
- Teo: "What if I spin it the other way?"

words: 6–8: see Self-check 4.

budget: required: Mira overshoots (setup puddle pays off), Mira keeps her wrong guess ("Keep it." after Ines's question), the result in the children's words (panel 19), the Story Return using the result ("Every bin day: 15 winds!", contract `resolution_regex`), the Next Pull. Optional: Teo's "More winds, farther. 15 is just right." (priority 2: the cause is also in Mira's panel-18 line). Fullness about 85 %.

## Page 13 — Well done + mark the map; The science of the racer; Show someone

### Well done (grown-up reads aloud to 6–8, 9–12 alone)
- Picture: Mira holds her pencil at circle 22 on the journey map. Worked example inside circle 22: the racer with a little spiral over its back axle and an arrow to a line; the trail to circle 23 half coloured. Coil, last as always, on the trail.
[6-8] Well done! Find circle 22 on your map.
[6-8] Draw your racer: a spiral, an arrow, a line.
[9-12] 9–12: add your own number, such as "___ winds = line".
[6-8] Colour Coil's trail to circle 23.

### The science of the racer (grown-up reads to 6–8, 9–12 alone)
- Contrast picture (contract symbol `contrast-arrows`): three racers from the side: few winds and a short arrow; many winds and a long arrow; bare wheels with spin marks and almost no arrow.
[6-8] Winding the racer stretches the **band** round the **back axle**.
[6-8] Let go, and it turns the axle. **More winds, longer run**.
[9-12] **Claim, Evidence, Reasoning.** Does your reasoning say the same? What would you add?
[9-12] Each wind unwinds as about one back-wheel turn: about 19 cm on a 60 mm wheel.
[9-12] When the band is slack, the racer rolls on a little: the same bit for every count.
[9-12] So 20 winds go less than four times as far as 5.
[9-12] With a strong band the wheels can also spin at the start and waste some winds.
[9-12] Bare plastic wheels slip on a smooth floor: the band turns them, but they spin in place.
[9-12] A rubber-band tyre grips, so the turning moves the racer.

### Show someone
[6-8] Show someone your racer. Choose a wind count. Ask them to guess where it stops.
[9-12] 9–12: explain to someone why 20 winds don't go four times as far as 5.

note: "60 mm wheel" and "19 cm" confirmed: oracle wheel_d_mm 60, travel_per_wind_m 0.188.

words: 6–8: see Self-check 4 (not a comic page). 9–12: see Self-check 4.

budget: required: congratulations, mark_map (circle 22, worked example = the stamp), trail to 23, science (why_68 for 6–8 in 2 sentences, why_912 and why_tyres for 9–12, verbatim from the contract), show_someone. Optional: the 9–12 "add your own number" line (priority 1). Fullness about 80 %.

## Page 14 — Everyday life + Join the dots + Try this too (another day)

### Everyday life (grown-up reads to 6–8, 9–12 alone; four tiles)
[6-8] **A wind-up toy.** Turning its key winds a spring inside. Let go, and the spring turns its wheels.
[6-8] **A music box.** A wound spring turns a little drum. More winds, a longer tune.
[6-8] **A pull-back toy car.** Pulling it back winds a spring. Let go on the floor, and it rolls.
[6-8] **Bicycle tyres.** Their rubber grips the ground. On ice, wheels slip and spin.

### Join the dots (activity J, PAGE12_ROTATION row 27)
- Scene: the courtyard race track on a dry day, chalk lines on the ground. Signora Rosa watches from her door; Mira, Teo and Pia stand behind the start line; Ines beside them. Numbered dots 1 to 30 trace the racer at the finish line; Coil sits at the finish flag. Line art to colour.
[6-8] Join the dots from 1 to 30. Who is waiting at the finish line?
[6-8] Colour the racer and the line.

### Try this too (optional, another day; not part of the session; 15 min)
[adult] **Set-up:** the racer with tyres on, the string on a smooth, dry floor, its end on the start line; pets out of the room; the far end of the string clear. **A grown-up stays with you.** Wind with the racer held low over the floor, its back wheels lifted only a finger's width and pointing away from faces. Wind 20 times at the most. Fingers and hair away from the back axle while it is wound. Let go on the floor only, never in the air. Nobody stands or sits in front of the racer. Hands off the racer until its wheels stop. Stretch a band with it held low and pointing away from faces. Hard to stretch? A grown-up stretches it while you guide it. A stiff push or pull? A grown-up pushes the wheel on or pulls it off while you hold the skewer. **Stop if** the chassis, a clip, a wheel hub or the hook collar cracks, a skewer splits or bends, or a band snaps: put the parts away. A grown-up bins any broken bit straight away. A new part is printed before the next session, never during it. **After:** when the wheels have stopped, a grown-up unhooks the long band; keep the racer and both big wheels in the pot, out of reach of children under 3.
- Pia's bubble (6–8 choice):
[6-8] You choose a wind count you have not tried yet.
[6-8] Guess the mark first. Then run it and read the mark.
- Mira's bubble (9–12 choice):
[9-12] Choose one thing to change, and name it yourself.
[9-12] Change only the wind count or the back wheels; never wind more than 20 times.
[9-12] Big wheels: wind 15 times at the most (they go farther). 1. on the floor, let the long band unwind fully, then take it off the post; 2. pull off both back wheels; 3. a big wheel on each back skewer end, hub side out, a thin gap from the chassis; 4. a tyre in each groove; 5. loop the long band back over the post of the hook collar.
[9-12] Run three times, time each run with a timer, and keep the middle values. Speed = distance ÷ time.

note: the big-wheel swap is five numbered sub-steps, one action each (BUILDER rule 14); stage 3 draws one small picture per sub-step. Pulling off a wheel can be stiff: the stiff-push line covers it.

words: 6–8: see Self-check 4 (not a comic page). 9–12: see Self-check 4.

budget: required: four everyday tiles (≤ 2 sentences each, no brands, nothing unsafe to imitate), activity J in a story scene tied to the racer, Try this too as its own session block (set-up, run and read, every winding, release, path and Stop line repeated in full, the stiff-step rule; 9–12 choice limited to the booklet's parts). Optional: decoration (priority 1); the music-box tile (priority 2). Fullness about 90 % (the safety block is repeated in full and is never cut).

## Self-check

1. **Story need.** Page 12, panel 20: Rosa: "Every bin day: 15 winds!" (contract `resolution_regex`), after panel 19 Pia: "15 winds: right on the line!" Set-ups before the test: puddle (page 4, panels 2–3), six marks / 3 m (page 5, panel 7). Page 10 repeats the line ("My racer stops on the line with ___ winds"). Had the runs come out differently, the count on the note would differ; 20 winds is shown overshooting towards the puddle (panel 17), so "the most" fails. The ending needs the measured runs.
2. **Answer leak before page 11.** Cover: racer still, bare wheels, no chalk line or stop point in view. Panels 1–12: nothing is wound or runs; the chalk line and puddle are shown but no run. Guess cards: short / middle / long arrows only (options, no count tied to the line). Pages 7–9: no tyres in build pictures, no motion lines, empty card; the tyre fix is only in the page-8 help box (allowed: contract `instruction_pages_may_show`). Page 10: questions only; numbers only in the upside-down grown-up block. Token scan (answer.tokens + mechanism_tokens over pages 1–10, non-[adult] lines, scenes included): no hit. "twice as far?" on page 10 ends in "?" (the token's exception).
3. **Guesses.** Panel 10 Teo "My guess: 5 winds, it's a tiny car!" (wrong; surface). Panel 11 Mira "My guess: 20 winds, the most!" (wrong; surface); Pia "My guess: 15 winds, far but not farthest." (right; surface, no mechanism). Reader compares first on page 10 ("Your guess: a short, middle or long run? Tick it again."). Then Teo panel 16 ("My 5 winds barely left the door!"), Mira panels 17–18 (overshoots, keeps it as a Best Wrong Guess after Ines asks what it taught her), Pia panel 19 (her count on the line). The mechanism ("grip the floor", "more winds, farther") is first said on page 11–12 by children who have just seen it.
4. **Words** (`$P tools/wordcount.py content/DY-3/script.md --id DY-3`: WORDCOUNT OK; WARN only for adult pages 2 and 3).

   | page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | 6–8 | 9 | 0 | 0 | 52 | 47 | 58 | 0 | 0 | 0 | 58 | 51 | 50 | 59 | 105 |
   | 9–12 | 0 | 0 | 0 | 0 | 0 | 21 | 0 | 0 | 0 | 70 | 0 | 0 | 127 | 111 |
   | adult | 44 | 516 | 668 | 0 | 0 | 0 | 304 | 398 | 328 | 106 | 0 | 0 | 0 | 222 |

   (2C fixer re-run after the review fixes: WORDCOUNT OK.)

5. **Budget** (measured by the 2C fixer with `tools/page_skeleton.py`, scratch/DY-3/s2cf-r7-DY-3/skel.md): p2 266.0 mm (1.0 free), p3 243.2 (23.8), p7 265.4 (1.6), p8 243.6 (23.4), p9 222.6 (44.4), p10 259.4 (7.6): SKELETON OK; 10 % target met only on p9. Page 2 and page 7 have almost no slack: stage 3 must not add lines there; the string-and-dot block moved to the top of page 3 to make page 2 fit. Optional cut order unchanged: p1 POE icons → p14 decoration → p13 the 9–12 "own number" line → p11 Mira's "Now they can grip the floor." → p12 Teo's "More winds, farther…" → p14 music-box tile → p4 fx. No safety or required line is in this list.
6. **Judge tensions.** D vs E: before page 11 pictures show the parts, the actions, the string and the line, never a run, a stop point or tyres in a step picture. H vs R: one fair-test line (panel 8, "One test, one change."), no back-reference, no booklet named; MC-1 restated on page 7 ("A wheel fixed on its axle turns with it"), no bottle; the link back only in Ask, don't tell. K vs N: distances only in the upside-down What to expect as "about"; the steps say "Try it" and the help row asks a question first.
7. **No back and forth.** Printed page numbers: page 1 "page 2 first"; page 2 "up to page 13", "page 14 and Try this too", "map and page 14"; all forward. Step pointers: page 2 "After step 8" (forward, page 7); page 9 "steps 14 to 16" (same page). `tools/check_pointers.py DY-3 --story`: OK. Steps 1–8 (p7): supervision, blunt ends, straw stays in, stiff-push line, three help rows on p7. Steps 9–11 (p8): every winding/release/path line and the full help box on p8. Steps 12–18 (p9): every winding/release/path line, a Stop line, fair test, the card on p9; the tyre row is also on the facing page 8. Page 10 repeats the guess and the line; the Logbook has its own table. Try this too (p14) repeats every winding, path, stiff-push and Stop line.
8. **Placements against the CAD** (filled by the 2C fixer from features.json / print_notes.md): axle overhang = "the same length sticks out on each side" (skewer 110 mm centred); wheel stop = "hub side out, until it almost touches the chassis, a thin gap left" (WHEEL_Y0 30.5, rail face 29: 1.5 mm); straw seat = "snap ... from above, until it clicks in"; gauge marks 15 and 110 from the stop face; collar on the rear skewer at y = 0 between the back straw pieces, band through the ring gap over the hook post, winding on the hub. Variants: clip S / M / L as whole chassis, `single_parts/chassis_S.3mf` / `chassis_L.3mf`; "next clip size" on pages 7 and 8.
9. **Numbers against the model:** 1 / 2 / 3 / 3.5–4 m, bare "a few centimetres, up to about half a metre" (p10), "about 1 m", "about 2 m" (p11 caption), 15 winds on the 3 m line (p12), 19 cm per wind on 60 mm (p13): oracle.json. Print 1.9 h, 58 g, 2 plates (check_mesh.json, model estimate). Every printed part ≥ 30 mm (smallest: hook collar 32 × 31.7, parts.json). Big wheels capped at 15 winds in Try this too (big20 4.98 m would pass the 5 m string).
10. **Bought and home items:** skewers (grown-up cuts to the gauge mark, blunts, bins points; loose wheel: tape); straw (grown-up cuts four pieces on the gauge, clips them in; squeezed or loose: clip size L or S); 4 bands + 2 spare (2 linked = long band, 2 tyres; checked each session; spares replace); string 5 m (marked every 50 cm, the line is the sixth mark, 3 m, so 5 m covers 20 winds at about 4 m); floor at least 5 m, dry, not carpet; tape (start line); timer only in Try this too.

## Contract changes made in stage 2B
- `science_statements.why_68`: two sentences of ≤ 12 words (2 sentences for 6–8); `why_912`: split into sentences of ≤ 18 words. Facts unchanged.
- `adult_prep.pause_point`: "Pause? After step 8" (build split to one action per step, steps 1–8; Try it 9–11; Try it 2 12–18).
- `adult_prep.clean_up`: "unhook the long band" (glossary bans "motor"). `load_steps` and `page_plan.7` renumbered.

## Judgement calls
- Judgement call: the two linked bands are called "the long band" everywhere (glossary bans "motor" and "elastic"; "band" alone is ambiguous next to the tyres).
- Judgement call: "hook collar" is always written in full; the CAD has no notch (2A redesign), so the band goes "through the gap in the ring" and "over the post of the hook collar"; contract failure_rows[1] fix_regex changed to "post of the hook collar" (2C fixer).
- Judgement call: a step "Tyres on?" (step 12) opens Try it 2, after the bare-wheel run on page 8, so the fair test starts with tyres even if the reader skipped the help box.
- Judgement call: the puddle is outside the passage, beyond the chalk line, and the racer never touches it; page 3 names it with its rule ("run the racer only on a dry floor, away from water").
- Judgement call: Try this too sits on page 14 (contract page_plan), not page 13; the Plan line says "Another day: page 14 and Try this too (not part of the session)".
- Judgement call (2C fixer): winding is done in place (racer held low over the floor, back wheels a finger's width up, the dotted wheel turned by its edge), so the racer starts on the start line; the rule "never in the air" stays on the let-go, and the hands rule stays in full. "Wind with the racer on the floor" became "held low over the floor, back wheels lifted only a finger's width": the floor rule is kept, the lift is the least that lets the wheels turn.
- Judgement call (2C fixer): "one wind" = one full turn of the back wheel with the grown-up's marker dot (= one turn of the back axle, about 19 cm), defined at p2 prep, p3, step 9 (where the child first counts) and step 14.
