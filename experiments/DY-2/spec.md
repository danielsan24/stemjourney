---
exp_id: DY-2
code: DY-2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Longest Spin"
tier: core
week: 25
station: 20           # tools/ids.py station_no('DY-2'); next Core station EM-1 = 21
arc: 4
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.3
filament_grams: 41
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-w6-036]
licence_provenance: redesign-from-concept
status: spec
---

# DY-2 — The Longest Spin

Stage 1, run 6 (s1-r6-DY-2, 2026-12-05). Contract: `experiments/DY-2/contract.json`. Model: `experiments/DY-2/model.py`, `expected.md`. All grams, hours and times are model estimates; nothing is printed, timed or tested.

**Pages: 14 (page ladder: adult 351.2 mm, instructions 662.3 mm)**

## 0. Changes from the prepared spec (judgement calls)
- Judgement call: the plain-disc third top is dropped, because the model puts it close to the rim top (inertia ratio 1.31, often not visible with a child's timing) and it costs 14 g, 0.4 h and a third column in every table; the one comparison A against B carries the concept.
- Judgement call: the 9–12 second fair test (spindle height or surface) is dropped, because it adds a second variable, steps and a table for no gain in the one concept; page 14 (rotation D, "design your own top") gives 9–12 the open extension.
- Judgement call: the tops are named **top A** (weight in the middle) and **top B** (weight at the edge), debossed letters, because "rim top"/"hub top" invite a shape-word answer (BUILDER rule 2); the drawings still show where each is thick.
- Judgement call: the story need is redesigned: Signor Aldo has **two clothes pegs** to clip on his windmill blades, "near the middle, or at the tips?", so only the child's result decides the ending (in the prepared premise, "he will look for a windmill with heavier tips" happened without the test).
- Judgement call: the kitchen scale moves to Nice to have (9–12 weigh the tops); the comic shows the 14 g weighing for everyone, so the experiment does not fail without a scale.
- Judgement call: the productive failure rests on **scattered flick times**, not on "the winner changes": the model gives a changed winner only 13–49 % of the time (LESSONS 58), so a changed winner is a story event only.
- Mass: 45 g, about 1.5 h (was 59 g, 2.0 h): light tier, under the planned 65 g. As built (stage 2A, s2a-r6-DY-2): about 41 g, 1.3 h with the tops at 100 % infill (model estimate).
- Judgement call (stage 2A): the spindle is 60 mm, not 70, because a 70 mm spindle raises the spinning centre of mass so far that the model's clear share drops to 66.0 % (under two thirds); at 60 mm it is 68.2 %, and 22 mm of handle above the fork is still left for the flick.
- Judgement call (stage 2A): spindle M is a press fit (+0.05) in a 7.05 mm D-bore, not a location fit in 7.2, because a location fit lets the top slide down the spindle and change the tip depth; S (+0.20) and tape cover the printer's ±0.15.

## 1. Concept
Two tops of the same weight, started the same way, spin for different times: the one with its weight out at the edge keeps turning longer.
- **One variable:** where the weight sits (top A: a thick middle hub; top B: a thick edge ring). Kept the same: weight 14 g, diameter 64 mm, spindle and tip, string, winding line, one steady pull, the place in the lid.
- **6–8:** weight far from the middle keeps a top turning longer.
- **9–12:** weight far from the middle makes a top harder to start turning and harder to stop; with the same pull it carries more spin, so the small rubbing at the tip takes longer to stop it.
- Science note (judge M): targets "the heavier top spins longer" (they weigh the same) and "a top spins until it runs out of push" (nothing keeps pushing; rubbing at the tip and the air slow it).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | fits the spindles, flicks, winds and pulls (grown-up holds the starter), says start/stop; grown-up may run the timer | fits, flicks, winds, holds the starter and pulls, times |
| reading | read-aloud | reads alone |
| races | flick race (2 flicks each); string races: 2 races A then B | flick race; 3 string spins per top; middle value of three |
| prediction | pick a picture: top A, top B, the same | sentence + reason + a guessed time for each |
| record | race card: times or the winner per race | race card + Logbook: middle values, CER |
| weighing | sees it in the comic (14 g each) | weighs both tops on the kitchen scale (Nice to have) |
| why-it-works | contrast picture + 2 sentences | CER with their own middle values |

## 3. Pedagogical devices used
- **POE** (since MS-1); **5E** spine; **CER** (9–12) with the child's middle values.
- **Productive failure** (since MS-1): the flick race first (try-it line before any failure panel); its times jump around; the helper asks only "Was that a fair race?"; the string starter is the fix.
- **Fair test and repeated trials** (FL-1, DY-1): one thing changed, the start kept the same; 9–12 middle value of three.
- **Dialogic prompts:** "Was that a fair race?", "What did we keep the same with the rockets?", "Where else does something keep turning after the push stops?"
- **Difficulty re-rating:** **2** (re-rated by the orchestrator, 2026-12-06, after judge P round 1). One new fine-motor skill with a new device: winding a string on a 7 mm spindle and one steady pull with the printed starter. Using a timer is not new (MS-2). The 6–8 starter is held by the grown-up, so the two-hand job is split; 9–12 hold and pull alone. Comparable: DY-1 (difficulty 1, puff-and-mark, middle of three).

## 4. Builds on
MA-2 (things that turn), DY-1 (fair test: change one thing, keep the puff, middle of three), MS-1 (weighing). Next: EM-1 (magnet through card); DY-4 (week 28) returns to spin and balance.

## 5. Episode premise
See `content/DY-2/premise.md` (rewritten this stage: A/B names, the pegs, no disc). Recall (Mira, page 5): "With the straw rockets, we changed only the angle and kept the puff the same." Next Pull towards EM-1: "How can a pull work through card, and why does it give up so fast?"

## 6. Predicted result, failure modes and recoveries
- **Expected (model, not bench-tested):** with the string starter, top B spins longer than top A every race, about 2 to 3 times as long (B/A nominal 2.84, p05–p95 2.06–4.54; CAD inertias); top A about 9.5 s (2.5–18 s), top B about 27 s (10–50 s), depending on the pull, the tip and the table. Booklet: "top A often 5 to 20 s, top B often 15 to 50 s".
- **Designed productive failure (modelled):** flicks. Two flicks of the same top differ by a median 76–81 % of the time (CAD inertias) (string: about 12 %): clear. The winner changes in 49 % of flick races if a flick acts like a fixed twist impulse (then the spin time does not depend on where the weight sits), 13 % if like a fixed twist speed. So the booklet relies on "the times jump around" and the fair-race question; a changed winner is a comic event only.
- **Failure table:**

| symptom | cause | recovery |
|---|---|---|
| flick times jump around (designed) | flick strength differs every time | "Was that a fair race?"; the string starter: same string, same line, one steady pull |
| top falls over at once | spindle not pushed in, tip too long | push until the groove meets the top: only the round tip (8 mm) sticks out |
| top runs to the edge of the lid | table tilted | round pencil test; spin nearer the middle of the lid |
| top slips round the spindle (loose fit) | bore loose | one turn of tape at the tape mark (adjustable feature) |
| spindle will not go in (tight fit) | bore tight | never force; print spindle S before the next session |
| top thrown, string snags | knotted or wound the wrong way | wind loosely the way the arrow shows; never knot the string |
| string times jump around | uneven pull | wind to the same line; pull the same way; 9–12 middle of three |
| a part cracks, a tip breaks | wear | stop; put away; print a new part before the next session |

## 7. Time
- **Printing:** about 1.3 h, 41 g (tops at 100 % infill), 1 plate on a 220 mm bed and 1 on the 180 mm bed (model estimates, `cad/check_mesh.json` + `cad/print_notes.md`).
- **Adult prep:** test fit 2 min; string 2 min; weighing 1 min (9–12); set-up 2 min.
- **Session:** 6–8: 40 min; 9–12: 50 min. **Tidy:** 3 min. Sum: 6–8 about 47 min, 9–12 about 58 min (prep + session + tidy), inside the caps.

## 8. Bill of materials
**Printed parts** (as built, `cad/dy_2.py`; grams at 100 % infill for the tops, model estimates)

| name | function | size (mm) | planned | 
|---|---|---|---|
| top A | 1.2 mm web + middle hub 31.2 across, 12 tall; D-bore 7.05; letter A on the hub; 100 % infill; I = 3647 g·mm² | 64 × 64 × 12 | 14.41 g, 0.40 h |
| top B | 1.6 mm web + edge ring 64/48, 6 tall + 13 mm boss round the bore; D-bore 7.05; letter B on the ring; 100 % infill; I = 9334 g·mm² | 64 × 64 × 6 | 14.39 g, 0.40 h |
| spindle × 2 | 7 × 60, D-flat; 1.5 mm rounded tip; depth groove (tip 8 mm below the top), tape mark T, winding line 38 mm from the tip, winding arrow, size letter; variants M (default), S (6.85, print 2 only if needed) | 7 × 60 | 2 × 1.6 g, 0.10 h |
| starter | windowed handle 95 × 30 × 6 with a two-prong fork (slot 8 mm, 18 deep) | 95 × 30 × 6 | 8.5 g, 0.24 h |

Total about 41 g, 1.3 h on one plate (tops at 100 %; `check_mesh.json` at its default 20 % infill: 31.0 g, 1.03 h). Light tier (≤ 72 g, ≤ 3.6 h); no Shrink pass needed. A1 mini: native fit. No supports; spindles stand with a 5 mm brim; all parts ≥ 30 mm. Top A and top B weigh 14.41 and 14.39 g (difference 0.02 g, asserted ≤ 0.5 g); I_A 3647, I_B 9334 g·mm² are in `model.py`.

**Home kit, Needed:** `string` (about 60 cm, thin, smooth); `a clock or timer` (phone timer works); `card/cardboard`: a box lid at least 30 cm across with a rim (the guard). The result does not depend on the lid's size beyond the guard; string length and thickness only set the pull (not measured; any thin string that winds 1–2 layers on the spindle).
**Nice to have:** `pencils` (write or say), journey map (circle 20), `markers` / coloured pencils (map, page 14), `kitchen scale` (9–12), `tape` (loose spindle), `paper` (Try this too: one sheet laid flat in the lid, a different surface), `yoghurt pots` (keep the parts). No tea towel (not in the home kit).
**Top-up:** none.

## 9. Safety notes (rules quoted from design/GUIDANCE.md §7)
- §7.1: "anything that spins or flies is guarded and never aimed at a person." Applied: the tops spin only inside the box lid; the string is pulled sideways along the table, never up towards a face or towards a person; faces stay above the table edge.
- §7.1: "Printing is a grown-up job. Print in a ventilated room; children stay away from the running printer."
- §7.1: "any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult". Applied: every part ≥ 30 mm (spindle 60 mm, tops 64 mm, starter 95 mm); the adult cuts the string.
- §7.3: check before every session (spindle tips, top edges, starter prongs); under-3s line (snapped spindle tip, starter prong, string); who does what; stop condition (a top, a spindle or the starter cracks, or a tip breaks; no part holds pressure; the pull loads the spindle and the starter); story-world hazards (box lid on the courtyard table; Aldo's balcony: nobody climbs or leans over a balcony); clean-up. No water, magnets, batteries, heat, pressure.
- Extra (orchestrator's limit, not GUIDANCE): none applied. String: "never put round a neck or a finger it can tighten on" (judge F caution added by stage 1).
- Edges chamfered 0.6 mm; tip rounded 1.5 mm.

| part / item | smallest class | hazard |
|---|---|---|
| top A, top B | ≥ 30 mm | rotating (slow, finger-stoppable), guarded by the lid |
| spindle × 2 | ≥ 30 mm (60 mm) | rounded tip; a snapped tip is small: bin |
| starter | ≥ 30 mm | prongs inspected |
| string 60 cm | — | not round a neck; adult cuts |
| box lid | ≥ 30 mm | — |

## 10. Curriculum fit
Indicazioni Nazionali: observe motion, compare objects by mass, measure time. NGSS: plan and carry out a fair investigation; analyse data (middle value); K-PS2-1 / 3-PS2-1 patterns of motion.

## 11. Licence provenance
CAND-w6-036 (Onshape forum lesson idea, licence not stated): redesign from concept; no geometry, text or images copied.

## 12. The answer and the story need (mirrors contract.json)
- **Answer:** top B (weight out at the edge) spins longer than top A every string race, about 2–3 times as long, at the same weight. Reveal page 11; used page 12.
- **Answer tokens:** "top B … spins longer", "top B wins", "top A falls first", "weight at the edge … longer", "pegs at the tips". **Mechanism tokens:** inertia, momentum, "harder to start/stop", "weight far out … keeps", flywheel, "stores more spin".
- **Story need:** Aldo's windmill stops as soon as the wind drops; two pegs: near the middle, or at the tips? Resolved on page 12 by the result: at the tips. Set-ups: page 4 (stops when the wind drops, two pegs, the question), page 5 (14 g each; A thick in the middle, B thick at the edge).
- **Guesses (surface reasons):** Teo top A ("fat and strong wins"), wrong; Mira the same ("they weigh the same"), wrong; Pia top B ("it looks like a little drum"), right without the mechanism.
- **Glossary:** top, top A/top B (never rim/hub top), spindle, tip, starter, spin time, weight (mass only in the 9–12 Logbook), edge, middle, pegs, box lid.
- **Science statements:** see contract `science_statements` (why_68, why_912, no_push); true for string starts, false for flicks.

## 13. Measurement procedure and expected values
- **Spin time:** start: the moment the string leaves the spindle (or the flick lets go); end: the top's edge touches the lid. Tool: a clock or phone timer. 6–8: the child says "start"/"stop", the grown-up may press; 9–12: the child times. Written in seconds on the race card; 6–8 may write only the winner.
- **Mass (9–12):** each top on the kitchen scale, about 14 g.
- **Model (`expect.py DY-2`):** one-try noise 2.7 s; with the CAD inertias nominal B − A 17.4 s, ratio 4.6 (clear), 6.6 with the middle of three. Over 33 corners of the ranges: 23 clear, 5 marginal, 5 not visible (all at slow pull + high friction, where both tops spin under 5 s). Simulated homes: clear in 68.2 %, not visible in 3.1 % (< 5 %, ≥ two thirds clear: passes, HUMAN_DIRECTIVES 25); B wins every race in 100 % of homes, because the pull noise is relative. Effect sizes are modelled, not bench-tested.
- Single factor: no factorial_2x2 / sensitivity_2x2 needed.

## 14. Page plan and measured fit
14 pages (`tools/booklet_format.py DY-2`): 1 cover; 2–3 adult; 4–6 comic (hook, tops and scale + recall, guesses); 7 Build it (steps 1–4); 8 Try it 1, the flick race (steps 5–9, flick table, help rows; pause after step 9); 9 Try it 2, the string starter (steps 10–19, fair race line, race card, help rows); 10 race card, Aldo's pegs choice, 9–12 Logbook, What to expect; 11–12 comic (flick argument and fair races, result, why-it-works; pegs at the tips, next pull); 13 stamp, show someone, map circle 20; 14 rotation D "design your own top". Each safety line is repeated in full on pages 7, 8 and 9 where the step needs it; no pointer to an earlier page.

`tools/page_skeleton.py` (draft `scratch/DY-2/s1-r6-DY-2/skel.md`):

| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 204.3 | 62.7 | 23.5 | yes | met |
| 3 | 146.9 | 120.1 | 45.0 | yes | met |
| 7 | 132.0 | 135.0 | 50.5 | yes | met |
| 8 | 196.4 | 70.6 | 26.4 | yes | met |
| 9 | 157.4 | 109.6 | 41.0 | yes | met |
| 10 | 176.5 | 90.5 | 33.9 | yes | met |

SKELETON OK. Every page meets the 10 % target. Translations run 10–30 % longer: page 8 (70.6 mm free) and page 2 (62.7 mm) are the first to overflow; page 3 has 120 mm spare for moving adult lines.

## 15. What depends on what
Top masses (page 2, 5, 10, model); I_A and I_B (model, page 10 times, page 11); spindle bore, S/M and tape mark (pages 2, 8); depth groove 8 mm (pages 7, 8, model heights); winding line, arrow, starter slot (page 9). Stage 2A put the CAD's masses, inertias (3647, 9334 g·mm²) and centre-of-mass heights (15.4, 13.6 mm) in `model.py` and reran `tools/expect.py DY-2`: the expected result holds.
