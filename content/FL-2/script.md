---
exp_id: FL-2
title: "Float, Sink or Hover?"
stage: 2B story script (s2b-FL-2, 2026-11-27)
reading_scope: all-read-aloud
panels: 20   # 12 before the instructions (p3-5), 8 after (p9-10)
source: experiments/FL-2/contract.json (names, counts, guesses, required lines, page plan), spec.md, premise.md, expected.md
placeholders: "{{oracle:<id>}} = a number Stage 3 fills from cad/oracle.json (mass_total, v_in, v_out, switch_lo, switch_hi); {{print:plates_220}} = the plate count of dist/print/FL-2/bed_220mm/ from dist/print/FL-2/HOW_TO_PRINT.md (not written yet when this script was made)"
---

# FL-2 — story script

> fx-FL-2-2 (round-2 fix, 2026-11-27): `make_comic.py` and `story.md` are now the source for every changed line (p3 panels 1-4 captions and bubbles, p9 panel 16 caption, p10 panels 17, 19, 20 captions; page 2, 6-8, 11, 12 blocks; print 2.05 h, 68 g; paper, no towel). The lines below are kept as the stage-2B record.
>
> fx-FL-2-1 (round-1 fix, 2026-11-27): the comic lines below were current after round 1. The page-2, 6–8, 11 and 12 blocks were rewritten in `story.md` (new step 14, dry with a towel; the hunt is steps 18–23; page-8 title "Try it 3: can it stay in the middle?"; page-11 scaffold first, exact sentence after). `story.md` is the source for those blocks.
> fx-FL-2-3 (round-3 fix, 2026-11-27): in `story.md` the "drifts" call is gone (step 11 and its call key: sinks / floats, add "slowly"; Logbook column sinks / floats / sinks slowly / floats slowly), step 14 takes the cap off and tips out any water, the slow-change row moved from page 7 to page 8 under the Logbook, and the page-8 / page-11 hover sentences follow judge M r3 (#8–#10). `story.md` and `make_comic.py` are the source; the lines below are not updated.

Conventions (STAGE2B brief): `caption:`, `fx:` and `- Speaker: "…"` lines are 6–8 story words; `[6-8]`, `[9-12]` and `[adult]` lines are blocks with their reader. `scene:`, `budget:` and notes are not counted. Parts are named as in `contract.json`: **tube**, **cap**, **pod 1**, **pod 2**, **lid** (the pod's lid only), **S cap**, **L cap**. Glossary words: pod, tube, cap, cap edge, mark, size, weight, push up, hover, change-over.

## Page 1 — cover

Blocks:
- Title (big): **Float, Sink or Hover?**
- Cover picture (no text in it): the courtyard rain barrel (a round wooden tub with hoops); Teo holds the finished tube upright above the barrel, out of the water; his fingers cover the cap edge, so the cap's position cannot be read (fx-FL-2-1, C36). Coil on the edge of the barrel, antennae "?". Alt text: "Teo holds a printed tube above a rain barrel. His hand hides the cap."
- Explorer's Question (magnifier box, child 6–8 read-aloud; 9–12 alone):

[6-8] Explorer's Question: What makes something float, sink or hover?

- Facts strip (adult reads; icons + short labels):

[adult] Ages 6–8 and 9–12 · Difficulty 1 · 40 min (6–8), 55 min (9–12) · Print about 2.05 h, 68 g (model estimate) · Builds on: weighing, a fair test.

- POE icons: Guess · Watch · Explain.

words: 6–8 = 9 (Explorer's Question)
budget: required: title, cover picture, explorers_question, facts strip, POE icons. Optional: none. Fullness about 70 % (picture-led).

## Page 2 — What you need + Grown-up check

Blocks (who's who and parts tray are pictures with labels; the notes and the Grown-up check are for the adult helper):
- **Who's who** strip (labels): Pia — builds · Coil — the snail · Teo — notices · Mira — measures · Signora Ines — workshop keeper.
- Parts tray (from `cad/parts.json`): ×1 tube · ×1 cap · ×1 pod 1 · ×1 pod 2 · ×2 lid.

[adult] Print the M cap first. Print files: `dist/print/FL-2/`. Bed 220 mm or more: `bed_220mm/`, {{print:plates_220}} plate(s). A1 mini: `bed_180mm/`.
- Kit strip, **Needed** row (icons + labels, generated from `contract.home.needed`; the label text below is what each icon says): coins (you seal them in) · kitchen scale (you set the weight) · tape · white glue · cling film · water: sink or plastic bowl (the test: float or sink?).
- Kit strip, **Nice to have** row (from `contract.home.nice`): pencil · paper · markers · journey map · coloured pencils · yoghurt pots.
- (The S/M/L size line is the first sentence of the print note above; the S and L caps are in the Test fit line.)

Grown-up check (`::: grown-up`, line-height ≥ 1.35):

[adult] **Stay beside the water for the whole session:** 40 min (6–8), 55 min (9–12). Essential: pages 3–11. Optional, another day: Try this too, page 12. Pause? After Build it, before the water.
[adult] **Printing is a grown-up job** (a day ahead; ventilated room, children away). **Right after printing:** Clear the prints (strings, first-layer lip). **Test fit (2 min),** right after printing, so a reprint is done before session day: cap onto the tube. Too tight? Print the L cap. Too loose? Print the S cap (`fit_variants.3mf`). **Leak test (3 min):** empty tube in water, open end up, 1 minute. Water inside? Reprint.
[adult] **Evening before:** one colour? Run a marker over the marks. Fill both pods with coins until the whole tube weighs about {{oracle:mass_total}} g. Glue each lid with a full ring of white glue; dry overnight. **Session day:** wrap each pod in cling film and tape. **Tug every lid.** Fill the sink or bowl about 15 cm deep.
[adult] **Coins are small parts:** only you touch them. **Younger children in the house:** never leave the water; pods in a closed pot. Plastic bowl or sink, never glass.
[adult] **Check before every session:** cracks in tube and cap; tug each lid. A broken bit goes in the bin; reprint it. **Stop** if a pod rattles. **Clean-up:** let the water out; dry; keep the tube, cap and pods in a pot.
[adult] **Ask, don't tell:** don't take over. At the guess: "Why do you think so?" After the surprise: "What did we change: the weight or the size?" Smallest hint first. Page 11: child explains first. "What did the balance tell us about heavy and light?" Later: "Will it float? Guess first."

Optional (cut in this order, last-listed first):
- (priority 3, cut first) [not written: decoration note]
- (priority 2) S/L cap print time: "Each S or L cap: about 0.5 h, 17 g."
- (priority 1, cut last) why 160 g: "The whole tube is set to about {{oracle:mass_total}} g so the cap's lowest and top marks are far from the change-over."

words: adult = see Self-check 4 (tool total)
budget: required (contract page_plan "2"): whoswho, bom tiles, print_pack, needed_row, nice_row, supervision, essential_optional, pause_point, printer_adult, clear_prints, test_fit, leak_test, mark_darken, coins_sealed, target_weight, tug_lids, small_parts, under3, inspect, bin_broken, water_plastic, cleanup_keep, ask_dont_tell, link_back; every adult_prep entry (print, clear_prints, test_fit_cap, leak_test, mark_darken, pods_fill_glue, pods_wrap, tug_lids, fill_water, must_do_extra, pause_point, keep_parts). Optional: the two lines above, not placed in the word total. Fullness estimate: about 75 % with the who's who strip, a one-row parts tray (5 tiles), the kit strip (6 Needed + 6 Nice icons in two short rows) and 300 adult words in two columns at 11 pt (MC-1's page 2 held about 480 adult words at 100 %; "What to expect" is on page 8 here). The free quarter takes the optional lines (priority 1 first) and translation growth. Stage 3 decides the fit by the skeleton render in mm.

## Page 3 — comic part 1 (panels 1–4)

### Panel 1
scene: The courtyard of Spindle Street. Teo, Pia and Mira stand round the big rain barrel; Signora Ines watches from the doorway (the adult nearby, fx-FL-2-1 F54). A cork floats on top of the water; a stone lies on the bottom, seen through the clear water. Teo in his coral boots on tiptoe.
caption: "Teo, Pia and Mira look into the rain barrel."
- Pia: "A cork floats. A stone sinks."

### Panel 2
scene: Close-up into the barrel. Teo's small toy submarine lies on the bottom next to the stone. A small thought picture shows it yesterday, halfway down the water. Teo points down, upset.
- Teo: "My submarine hovered in the middle yesterday."
- Teo: "Today it is on the bottom. It broke!"

### Panel 3
scene: Teo holds the dripping submarine out of the water; it has no door, no screw, no opening. Mira, Logbook under her arm, looks at it closely.
- Teo: "It is sealed. Nobody can open it."
- Mira: "It got too heavy."

### Panel 4
scene: Pia empties her dungaree pockets onto the edge of the barrel: a ruler, a rubber band and a little empty plastic bottle with its cap on. Mira raises an eyebrow; Teo hugs the submarine.
caption: "Pia's pockets: a ruler, a rubber band, a little plastic bottle."
- Pia: "Just in case!"
- Teo: "Can it hover again?"

words: 6–8 = see Self-check 4 (target ≤ 60)
budget: required: panels 1–4 (barrel, submarine on the bottom, sealed, Pia's little bottle), names_p3 (caption of panel 1 names Teo, Pia, Mira in that order). Fullness about 75 % (2×2 grid, 3 bubbles at most per panel).

## Page 4 — comic part 1 (panels 5–8)

### Panel 5
scene: The Hum Room. Signora Ines at the printer; the printer has just finished a tube, a cap and two pods. Coil in the plant pot by the window. The three children carry the submarine in.
caption: "The Hum Room. Ines and Coil the snail wait."
- Ines: "Is it only the weight that decides?"

### Panel 6
scene: Mira at the bench beside a small two-pan balance, tipped down on the side of the stone (the heavier side), a cork on the high pan. Teo and Pia listen.
- Mira: "A balance goes down on the heavier side."

### Panel 7
scene: On the bench: two pods, and the tube with the cap on drawn twice, cap pushed in and cap slid out, with a two-headed arrow: the cap slides both ways (no water in this panel).
caption: "Ines prints a tube, a cap and two pods."
- Pia: "The cap slides. The tube gets longer!"
- Mira: "Fair test: same pods, only the cap moves."

### Panel 8
scene: The Hum Room sink, filled. Teo has let go of the tube with the cap pushed fully in; it lies on the bottom of the sink. Bubbles rise. Coil's antennae make "!".
fx: "Plop!"
- Teo: "Cap in: it sinks, like the submarine!"

words: 6–8 = see Self-check 4 (target ≤ 60)
budget: required: panels 5–8 (Hum Room, Ines's question, recall, cap-in baseline sinks like the submarine, same pods). Optional: Coil reaction (priority 1: the "!" antennae in panel 8; cut the antennae first). Fullness about 75 %.

## Page 5 — comic part 1 (panels 9–12) + Guess first!

### Panel 9
scene: Same sink. Pia holds the tube, cap still pushed in, above the bench, not the water. Ines points to the top mark on the tube with a pencil. Teo raises a fist.
- Ines: "Now the cap goes to the top mark."
- Ines: "What will the tube do?"
- Teo: "Guess-then-Go!"

### Panel 10
scene: Pia holds up card A (the tube drawn at the top of the water) in her own hand, grinning.
- Pia: "My guess: it floats. Long boats float!"

### Panel 11
scene: Teo holds up card B (the tube drawn in the middle of the water) in his own hand. Mira writes in her open yellow Logbook; her page shows the C picture (the tube on the bottom), no words.
- Teo: "My guess: it hovers, like my submarine did!"
- Mira: "My guess: it sinks again."
- Mira: "Same pods, same weight."

### Panel 12
scene: The three children tap fists over the bench; the tube lies on the bench with the cap still pushed in, out of the water. Coil watches, antennae "…".
fx: "Tap!"
- Teo: "Go!"
caption: "Your turn!"

### Guess first! (box under panel 12)
[6-8] Guess first! What will the tube do? Point to A, B or C.
[6-8] Say it or write it.
- Picture choices (contract `choice_sets`, `choice_set_rule`): A = the tube at the top, cap above the water, label "float"; B = the tube in the middle, label "hover"; C = the tube on the bottom, label "sink". Same tube, same size, same water on all three cards; the cap position is drawn the same.
[9-12] Your guess and a reason: "At the top mark, the tube will ___, because ___." Say it or write it.
- Under the box, small: "The steps are on the next page."

words: 6–8 = see Self-check 4 (comic ≤ 60; the box is counted with the page)
budget: required: panels 9–12 (Guess-then-Go, three guesses held by the guessers, hand-off), guess_first. Fullness about 80 % (the box takes about a fifth of the page under the grid).

## Page 6 — Build it (grown-up reads aloud; the 6–8 child follows the pictures)

Parts strip (pictures with ×N, labels from the contract): ×1 tube · ×1 cap · pod 1 · pod 2 (sealed by the grown-up) · tape.

[adult] **1.** Drop pod 1 into the tube.
[adult] **2.** Drop pod 2 into the tube on top of pod 1.
[adult] **3.** Put the cap on the tube.
[adult] **4.** Push the cap down until it stops. Stiff? Ask a grown-up.
[adult] **5.** Wrap one turn of tape over the cap edge.
[adult] **6.** 9–12: Check the kitchen scale shows 0.
[adult] **7.** 9–12: Weigh the tube; its grams go in your Logbook.
[adult] Ready! No water inside the tube, ever.

Figure notes (Stage 3): one picture per step, parts and arrows only, no characters; step 4 shows the cap edge at the lowest number; step 5 shows the tape crossing the cap edge. The pods are drawn the same in every step (closed, wrapped; their numbers are on the bottom, so draw a small "1" / "2" tag beside each pod, not on it).

words: adult = see Self-check 4 (every step ≤ 14 words)
budget: required: Build it steps 1–5 with the parts strip ×N. Optional: 9–12 weigh steps 6–7 (priority 1). Fullness about 70 % (2×3 grid with 7 steps would be 2×4; plan a 2×4 grid of small figures, or steps 6–7 as one row at half height).

## Page 7 — Try it + If it doesn't work (grown-up reads aloud; the child does)

### Try it 1 — cap in
[adult] **8.** Say the number at the cap edge. (9–12: in writing.)
[adult] **9.** Let go of the tube under the water, standing upright.
[adult] **10.** Count to 15 while you watch.
[adult] **11.** Say what it did: sinks, floats or drifts. (9–12: in writing.)

### Try it 2 — the cap at the top mark
[adult] **12.** Take the tube out of the water.
[adult] **13.** Peel off the tape.
[adult] **14.** Slide the cap out to the top mark. No further.
[adult] **15.** Wrap a new turn of tape over the cap edge.
[adult] **16.** Do steps 8 to 11 again. Was your guess right?

Figure notes: step 9 shows the cap-in tube going under with a hand cut at the wrist (the baseline, already seen on page 4); step 14 shows an arrow on the cap up to the top mark; step 16 shows the tube with the cap at the top mark held in a hand just above the water, with a big "?" — the result is hidden. Alt text step 16: "A hand holds the tube above the water. What will it do?"

### If it doesn't work (adult helper, reading it with the child)
[adult] **Cap won't slide on?** Ask a grown-up to print the L cap.
[adult] **Cap slides down by itself?** Put one turn of tape round the tube under the cap edge, or ask a grown-up to print the S cap.
[adult] **It floats tipped over?** Push both pods to the bottom before the cap goes on. Tipped still counts as floats.
[adult] **Bubbles stick to the tube?** Tap it gently under the water.
[adult] **Water inside the tube?** Dry it. Put on new tape, pressed flat. Still leaks with good tape? A grown-up reprints the tube (page 2: flow +5 %, slower walls).
[adult] More rows on page 8.

words: adult = see Self-check 4
budget: required: Try it 1 cap in, Try it 2 cap out (result hidden), if_it_doesnt_work. Optional: none. Fullness about 80 % (9 small step figures in a 3×3 grid at about 45 mm, box of 5 rows at the bottom).

## Page 8 — Try it 3, Logbook, What to expect

### Try it 3 — the middle (grown-up reads aloud; 9–12 alone)
[adult] Try it: find the mark where it stays in the middle.
[adult] **17.** Choose a mark. 6–8: you choose the number!
[adult] **18.** Do steps 12 and 13 again.
[adult] **19.** Slide the cap edge to your mark.
[adult] **20.** Wrap a new turn of tape over the cap edge.
[adult] **21.** Do steps 8 to 11 again.
[adult] **22.** Choose the next mark: a higher number or a lower one?
[9-12] Move the cap 2 marks each time. When the result changes, go back 1 mark. Test those two marks twice each.
[adult] Helper tip: let it drift, then ask "What changed?"

Figure notes: step 19 shows the cap moving one mark with arrows and a "?"; no result is drawn.

### Logbook (9–12)
[9-12] Logbook. Write one row for every test. Read the number right at the cap edge, at eye height.
- Table columns: mark at the cap edge (ml) · grams · my guess · what it did (sinks / floats / drifts). Eight empty rows.
- Mira's first row (the baseline from page 4, printed in the table in Mira's handwriting): {{oracle:reading_cap_in}} ml · {{oracle:mass_total}} g · — · sinks.
[9-12] Under the table: It changes between ___ ml and ___ ml. My tube weighs ___ g.

### If it doesn't work (continued)
[adult] **It only just floats, then sinks after a while?** Take it out and dry it. Put on a new turn of tape. Press it flat all round. Try again.
[adult] **It keeps drifting up or down, never still?** That is normal here. Find the two marks where the result changes.
[adult] **9–12: the numbers and the result disagree?** Read right at the cap edge, at eye height. Check the scale shows 0, then weigh again.
[adult] **A pod rattles, or its lid is loose?** Stop. Give the pod to the grown-up.

### What to expect (grown-up only; `::: grown-up` block)
[adult] The whole tube weighs about {{oracle:mass_total}} g. Cap in: about {{oracle:v_in}} ml, it sinks fast. Cap out at the top mark: about {{oracle:v_out}} ml, it floats with the cap above the water. It changes between about {{oracle:switch_lo}} and {{oracle:switch_hi}} ml, near its grams. There it only drifts slowly; it never stays still. A tube that only just floats can sink after a few minutes if water creeps in under the tape. Model estimates, not a bench test.

Optional:
- (priority 1) 9–12 repeat note: "A surprise? Test it again before you write it."

words: 9–12 = see Self-check 4 (≤ 160)
budget: required: try_first_hover, 9–12 Logbook with Mira's first row, expect, if_it_doesnt_work rows continued. Optional: 9–12 repeat note (priority 1). Fullness about 85 % (the densest page: 6 small step figures in one row of 3×2 at about 35 mm, table of 9 rows at 7 mm, 4 fix rows, the expect box of about 80 words). If it overflows, the repeat note goes first, then the Logbook drops to 6 empty rows, then step figures shrink.

## Page 9 — comic part 2 (panels 13–16)

### Panel 13
scene: The Hum Room sink. Pia has just let go of the tube with the cap at the top mark; it has risen and floats upright, the cap above the water. Water splashes. Teo jumps in his boots; Mira's pencil stops.
fx: "Bloop!"
- Teo: "It floats!"
- Pia: "Same pods. Longer tube."

### Panel 14
scene: Mira at the bench with her Logbook open, rubber in her hand, about to rub out her guess. Ines beside her, hands in her coverall pockets.
- Ines: "What did it teach you?"
- Mira: "The same weight can still float."
- Mira: "I keep my wrong guess too."

### Panel 15
scene: Teo and Pia side by side at the sink, looking at the floating tube and at the cap-in tube drawn small next to it (the two sizes). Teo points from the short tube to the long one and turns to the reader. (fx-FL-2-1, C37: the child explains first; the explanation is on page 11.)
- Pia: "Why does it float now?"
- Teo: "Tell us your idea first!"

### Panel 16
scene: Mira slides the cap edge to the mark with the same number as her grams; the tube, let go, sinks very slowly halfway down the water. Teo watches through the Looker. Coil's antennae make "…".
caption: "Mira sets the cap at 160, the tube's grams."
- Teo: "Nearly hover! But it never stays still."

words: 6–8 = see Self-check 4 (≤ 60)
budget: required: panels 13–16 (reveal, rub_out, Teo vs hover, the hunt drifts). Fullness about 75 %.

## Page 10 — comic part 2 (panels 17–20)

### Panel 17
scene: Mira's next mark: the tube floated, but a few minutes later it lies on the bottom of the sink, bubbles rising from the tape over the cap edge. Teo looks at the tape through the Looker; Pia points at it.
caption: "A few minutes later, the floating tube sinks."
- Teo: "Water creeps in under the tape!"
- Pia: "Heavier, but not bigger."

### Panel 18
scene: Back at the rain barrel. Teo holds his submarine; through the Looker he sees a hair-thin crack in its side. Pia holds up her little plastic bottle from page 3.
- Teo: "A crack! Water got in."
- Pia: "We can't make it lighter."
- Pia: "But we can make it bigger!"

### Panel 19
scene: The submarine with Pia's little closed bottle taped on top rises and floats in the barrel. The three cheer. Ines at the courtyard door.
fx: "Bloop!"
caption: "Pia tapes her bottle to the submarine."
- Teo: "It floats!"

### Panel 20
scene: Next Pull. Evening, the Hum Room. Pia holds a closed plastic water bottle with a tiny plastic fish inside; her hand squeezes the bottle and the fish dives. Coil presses an eye to the plastic; antennae "!".
caption: "A bottle of water holds a plastic fish."
caption: "Squeeze: the fish dives. Let go: it rises. How?"

words: 6–8 = see Self-check 4 (≤ 60)
budget: required: panels 17–20 (Teo spots the leak, resolution, submarine comes up, next pull). Fullness about 75 %.

## Page 11 — Well done + mark the map; The science of floating

### Well done (grown-up reads aloud; the 6–8 child draws)
- Mira points to circle 8 on the map (small panel).
[6-8] Well done, explorer! In circle 8 on your big map, draw three little tubes.
[6-8] One at the top, one in the middle, one at the bottom.
[6-8] Then colour Coil's trail to circle 9.
[9-12] You may add three words, like "grams and ml".
- Worked example drawn: circle 8 with three small tubes and the trail coloured to circle 9.

### The science of floating
- Two diagrams side by side: the same two pods in the short tube (cap in, on the bottom, short up-arrow) and in the long tube (cap at the top mark, floating, longer up-arrow); the same down-arrow on both.
[6-8] **Same pods**, so the **same weight** pulls down at every mark. The **bigger tube** pushes more water aside. So the water **pushes it up harder**.
[9-12] Claim: My tube ___ with the cap in and ___ with the cap at the top mark.
[9-12] Evidence: Look at your Logbook. Compare the grams with the ml column. It changed between ___ ml and ___ ml.
[9-12] Reasoning: Under the water, the water pushes up about 1 g for every ml of the tube's size. It sinks when its grams are more than its ml.
[9-12] Near the mark where the ml equal the grams, it only drifts slowly: nearly hover.

### Try this too (grown-up reads to 6–8; 9–12 alone)
- Pia: "What if we take one pod out?"
[6-8] Guess first: will it change at a higher or a lower mark?
- Teo: "Pick any mark you like!"
[6-8] Ask a grown-up to set it. Guess float, hover or sink. Then test.

### Show someone
[6-8] Show it to someone you choose. Set a mark. Ask them to guess float, hover or sink first.

words: 6–8 and 9–12 = see Self-check 4
budget: required: congratulations, mark_map, why diagrams (two), why ≤ 2 sentences, 9–12 CER, try_too_one_pod, show_someone. Optional: choose your own mark (priority 1: Teo's bubble and its line). Fullness about 80 %.

## Page 12 — Floating in everyday life + Find and count

### Floating in everyday life (grown-up reads to 6–8; 9–12 alone)
[6-8] **Ship.** A steel ship is hollow and very big. It pushes aside lots of water, so it floats.
[6-8] **Fish.** Many fish have a small bag of air inside. More air in the bag makes the fish bigger, and it rises.
[6-8] **Life jacket.** A life jacket makes you bigger but hardly heavier. It helps you float.
[6-8] **Submarine.** A real submarine lets water into its tanks to sink. To rise, it pushes the water out with air.

### Find and count at the fountain (activity C, tools/activities.py `find_and_count`)
- Scene: the courtyard fountain of Spindle Street, busy: Teo with the Looker at the edge, Coil on the stone edge. Hidden in the water: things on top (leaves, corks, a toy boat), things on the bottom (stones, a spoon), things in the middle (little fish). Suggested counts: on top 6, on the bottom 5, in the middle 3. Nothing a child should copy (no one leans over the water).
[6-8] How many float? How many sank? How many hover? Count them and write the number.
- Tally rows: floats ___ · sank ___ · hovers ___.

words: 6–8 = see Self-check 4
budget: required: everyday life 4 tiles, activity C find and count (courtyard fountain). Fullness about 80 %.

## Self-check

1. **Story need.** Page 10, panel 18: Pia: "We can't make it lighter." / "But we can make it bigger!", then panel 19: the submarine with the little bottle taped on rises and floats. The plan comes only from the cap-out result (same pods, bigger, floats). With a different result (if the cap-out tube had sunk) "make it bigger" would have no reason and the children's only plan would be "make it lighter", which the sealed submarine (p3) does not allow: the story would end with "it broke". It does not work with another result.
2. **Answer leak before page 9.** Cover: the cap and scale are under Teo's hand. Panel 7: parts out of the water only. Panel 8: only the cap-in baseline (sinks), which the contract allows. Panels 9–12: the tube is out of the water with the cap still in; the guess cards A/B/C differ only by the tube's height in the water, the cap drawn the same. Page 6: no water. Page 7: step 9 the cap-in baseline; step 16 the cap-out tube in a hand above the water with "?". Page 8: step 19 shows the cap moving with a "?"; Mira's Logbook row is the cap-in baseline; the fix rows say what to do, not what happens at the top mark; "What to expect" is a grown-up block (exempt). Words checked against `answer.tokens` and `mechanism_tokens` (see the scan run in scratch/FL-2/scan.txt): no match on pages 1–8 outside grown-up blocks. "Nearly hover" appears first on page 9.
3. **Guesses.** Panel 10 Pia: "My guess: it floats. Long boats float!" (right, surface reason). Panel 11 Teo: "My guess: it hovers, like my submarine did!" (wrong); Mira: "My guess: it sinks again." "Same pods, same weight." (wrong). Compared: panel 13 (it floats: Pia right), panel 14 (Mira keeps both: "The same weight can still float"), panel 16 (Teo's hover: "Nearly hover! But it never stays still"), panel 19 (Mira: "Hover needs almost exactly equal"). The mechanism is first said in panel 15 by Teo, who has just seen it.
4. **Words** (`$P tools/wordcount.py content/FL-2/script.md`, 2026-11-27):

```
page  6-8  9-12  adult
   1    9     0     28
   2    0     0    300
   3   59     0      0
   4   58     0      0
   5   60    18      0
   6    0     0     76
   7    0     0    191
   8    0    52    241
   9   53     0      0
  10   56     0      0
  11  113    85      0
  12   90     0      0
WORDCOUNT OK
```
   Comic pages 3, 4, 5, 9, 10 are at or under 60 (page 5 includes the Guess first! box); page 2 adult text is 300, the tool's limit (the brief plans about 330); no sentence, bubble or caption over its cap.
5. **Budget.** p1 70 %, p2 about 75 % (planning estimate; decided by the stage-3 skeleton render), p3 75 %, p4 75 %, p5 80 %, p6 70 %, p7 80 %, p8 85 %, p9 75 %, p10 75 %, p11 80 %, p12 80 %. Optional blocks in cut order: p2 decoration note (not written), p2 S/L print time, p2 why 160 g; p8 repeat note; p11 choose your own mark; p4 Coil's "!"; p6 weigh steps 6–7 (last: they serve the 9–12 Logbook).
6. **Judge tensions.** D vs E: every pre-reveal picture shows what the child does (slide, tape, let go) and hides the cap-out result under a hand or a "?", said in the alt text. H vs R: one recall sentence, Mira, panel 6 ("A balance goes down on the heavier side."), no number or title; the link-back prompt is only in the Grown-up check. K vs N: the numbers (grams, ml, the change-over range) are only in the page-8 grown-up "What to expect" as "about" ranges; the child hears "find the mark", never a number to aim for.
7. **Rule 2 and the cap-in baseline.** The tube sinking with the cap in (panel 8, Try it 1, Mira's first Logbook row) is the starting point, not the answer (`contract.answer.tokens_note`). It is the state of Mira's guess for the *other* setting, the cap at the top mark, but the cap-in setting is not the question: every guess, card and box names the top mark, and nothing before page 9 shows or names what happens at the top mark (step 16 and the cover hide it). The cap-in sinking also fits every guess's start ("like the submarine"), so it does not favour one option.
8. **Contract changes made by this stage** (logged in `contract.contract_log`): glossary: 'weight' removed from pod's banned list, 'can' and 'bottle' from tube's, 'top' and 'lid' from cap's (each collided with a required word); `science_statements.why_68` split into two sentences (14 words > 12); `failure_rows.leak_seam` recovery 'Lift it out' -> 'Take it out' ('lift' is banned for push up).
9. **Placeholders for Stage 3.** `{{oracle:mass_total}}`, `{{oracle:v_in}}`, `{{oracle:v_out}}`, `{{oracle:switch_lo}}`, `{{oracle:switch_hi}}`, `{{oracle:reading_cap_in}}` from `cad/oracle.json` (the `target_weight` and `measurements` regexes match once filled: checked with the current oracle, 160 / 142 / 180 / 155 / 165); `{{print:plates_220}}` from `dist/print/FL-2/HOW_TO_PRINT.md` (not written when this script was finished).
