---
exp_id: AC-3
code: AC-3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Dancing Pendulums"
tier: core
week: 20
arc: 3
branches_from: null
row: R04
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 50}
print_hours: 2.3
filament_grams: 65
mass_model: corrected
mass_at_risk: false
source_candidates: [CAND-160]
licence_provenance: redesign-from-concept
status: prepared
---

# AC-3 — The Dancing Pendulums

Stage 1, run 5 (s1r5-AC-3, 2026-12-04). Started from the prepared spec of 2026-11-26 (every part at most 170 mm). What changed and why is in §16. Draft values only: no CAD, nothing printed or bench-tested. Stage 2A (s2a-r5-AC-3) has since set the as-built numbers in front matter, §6–§9, §13–§16 (CAD in `cad/`; nothing printed).

Pages: 14 (page ladder: adult 446.2 mm, instructions 634.5 mm)

## 1. Concept
A pendulum's swing time is set by its length: a shorter pendulum swings there and back faster, so pendulums of different lengths drift apart and, when their lengths are chosen well, come back together.
- **The one thing the child changes:** which pendulum (the length of its string). Six pendulums, bob 1 the longest (126 mm) to bob 6 the shortest (67 mm), all started together.
- **6–8:** The short bob swings there and back more times than the long bob in the same 10 seconds. A row of six different lengths, started together, spreads into a wiggly snake and comes back together.
- **9–12:** The swing time grows more slowly than the length: string 1 is about 1.9 times as long as string 6, its swing time only about 1.36 times as long, and 1.36 × 1.36 ≈ 1.85. (Swing time ∝ √length; four times the length gives twice the time.) The six lengths make 14, 15, 16, 17, 18 and 19 swings in 10 s, so they are together again every 10 s.

Science note (judge M): the swing is kept small (the ruler pushes about 2 cm; bob 6 then swings about 17°); bigger swings are slower, and that is part of why Teo's start fails (§6). Air slowly shrinks the swing but hardly changes its time. Weight is not taught as a main result: it is Try this too (the heavy bob, two washers sealed inside, in place of bob 3, keeps the same time; modelled gap 0.03 of a swing after 10 s). The return is exact in theory and close in practice: the grown-up sets each length within about 1 mm with the gauge.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | hooks the six bobs on, checks each with the gauge, starts the swings (first by hand, then finds a way to start all six together), counts swings for 10 s while the grown-up runs the timer, watches the row come back together | the same, plus times 10 swings of bob 1 and of bob 6, three tries each, takes the middle, works out one swing time and compares the ratios |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–13 (§14): hook, check, sit at the viewing place, Teo's start, find a way to start together, count bob 1, count bob 6, watch the row at 10 s | steps 1–13 and the Logbook table on page 10 |
| 6–8 choice (changes the outcome) | Try this too: chooses any two bobs, guesses which makes more swings in 10 s, counts them; their pair decides the result | chooses which bob to swap for the heavy bob in Try this too |
| show someone | shows someone the row, asks them to guess when it is together again | explains with their table why bob 6 beats bob 1 |
| prediction form | pick a picture: bob 1 more swings / bob 6 more swings / the same | sentence + reason: "In 10 seconds bob 6 will make __ swings and bob 1 __, because…" |
| why-it-works | contrast picture: the long and the short bob side by side with tally marks for 10 s (14 and 19 ticks) + ≤ 2 sentences | Claim–Evidence–Reasoning from the timing table and the ratio check |

## 3. Pedagogical devices used
- **POE** (since MS-1): Prediction Moment page 6 (which bob makes more swings), observe on pages 8–9, explain on pages 11–13.
- **CER (9–12)** (since MS-1): page 10 Logbook, evidence = middle times of three tries and the ratio check.
- **Productive failure** (GUIDANCE §4): Teo pulls the bobs back by hand, far, one at a time; they jumble and are not together at 10 s (modelled, §13). The reader meets it first at step 7 ("Try it: …"), the characters' panel comes on page 11, the fix is in the If-it-doesn't-work box (page 8) and the Story Return, never in the step text. Helper tip: "Let the first start go messy, then ask what was different at the start."
- **Guided discovery, partly open step** (fading in Arc 3): step 9 "Find a way to let all six go at the same moment."
- **Dialogic prompts:** "What was different at the start?", "Which bob gets ahead?", "What do you notice at 5 seconds? At 10?"
- **Fair test and repeated trials (since FL-1):** every start the same way (all six together, ruler); each count three times, the middle value.
- **Best Wrong Guesses** (since AC-1), **Guess-then-Go** (since Arc 2), **trail of discovery stamps** (since MS-1).
- **Difficulty:** 2, unchanged (selection record 2). The 9–12 ratio check (multiply the time ratio by itself) is new arithmetic but uses the timing and middle-of-three methods the selection already had; 6–8 counts aloud, which MS-1 and FL-1 already use. No re-rating.

## 4. Builds on
- **Earlier episodes:** AC-2 (a shorter band wobbled faster and sang higher: here the same "shorter, faster" shows in a swing, recalled once on page 11 after the result) and MS-2 (fair timing with a phone timer and the middle of three runs).
- **Prerequisites for an optional entry:** not applicable (Core).

## 5. Episode premise
A slammed stairwell door sets three hanging lamps on a long, a middle and a short chain swinging: together, then apart, then together again, and every time they are apart their shades clink. The children print a frame with six pendulums of different lengths to find what sets a swing's timing, and so which change stops the clink. Full premise: `content/AC-3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (model, §13):** in 10 s bob 1 (126 mm) makes about 14 swings and bob 6 (67 mm) about 19; ten swings take about 7.1 s and 5.3 s. Started together with the ruler, the six spread into a snake, make a zig-zag at about 5 s (neighbours swing opposite ways) and are together again at about 10 s (best moment 9.7–10.3 s in 95 % of simulated homes), and again at about 20 s, smaller.
- **Designed expected failure (productive failure):** Teo's start: by hand, each bob pulled far back (4–6 cm), let go one after the other over about 3 s. Bobs twist and wobble, and at 10 s they are not together (together in 3 % of simulated homes, against 95 % with the ruler). Try-it-first: step 7 says "Try it: pull the bobs back by hand, far, one at a time. Let go one after the other." before the characters' failure panel (page 11). Recovery (If-it-doesn't-work box, page 8, and the Story Return): hold the ruler flat against the fronts of all six bobs, push them back about 2 cm (less than one snail-length), keep the ruler straight, pull it down and away fast.

| symptom | cause | recovery |
|---|---|---|
| The bobs jumble and are never together again (planned) | started one at a time, by hand, pulled far | ruler start: all six together, about 2 cm, ruler straight, pull it down and away fast |
| Still not together after 10 s with the ruler start | a length is off its gauge mark (1 mm moves bob 6 by 0.13 of a swing in 10 s) | check each bob with the gauge; a grown-up slides the string and tapes it again |
| A bob twists or swings sideways | pushed too far, or the ruler not flat on all six | push back less; keep the ruler flat on all six |
| A bob knocks its neighbour | pushed sideways; the two sides of its string not the same | push straight back; a grown-up evens the two sides |
| A bob falls off its loop | the loop is not at the inner (top) end of the hook slot | hook it on again: slide the loop into the slot at the rim and up to its end |
| A string slips | wrap or tape loose | a grown-up wraps it twice round its cleat and tapes it |
| Counts differ every time | counting starts late, or a swing missed | count out loud from "Go!"; three tries, the middle one (9–12: time 10 swings) |
| A hook, cleat, stand or beam half cracks | broken part | stop; a grown-up prints a new part before the next session |

No fit variants: every fit with a bought object is a free fit or a tape fix (§7).

## 7. Time
- **Printing:** about 2.3 h, 65 g (64.7 g / 2.28 h, `cad/check_mesh.json`, model estimate, no slicer). Light tier (≤ 72 g, ≤ 3.6 h), 10 % under 72 g. Shrink pass: the first CAD build was 113 g (heavy); the beam halves' full rails became short skewer tubes on ribs, the stands went to 4.5 mm with a slimmer post and foot and two flange tabs, the bobs to 4 mm thick, the gauge to 16 × 134 mm (stage 2A, `cad/print_notes.md`).
  - stands ×2: I-shaped plate 4.5 mm, printed flat: post at the back, 165.5 mm tall, foot 140 mm (front to back) with an outward tab at each end, head with two skewer holes Ø 4.3 mm 50 mm apart → 2 × 9.9 g
  - beam halves ×2: 105.75 × 58.7 × 8.7 mm, one part printed twice (the second turned round): a 12 mm web strip with 6 string holes Ø 2.0 mm (3 pendulums × 2, 28 mm apart along the row), a cleat Ø 6 on top 7 mm in from each hole, 5 short skewer tubes per side (Ø 4.3 teardrop holes); dots 1–3 on the front face, 4–6 on the back face (they face the child on the turned half); no tongue and notch → 2 × 10.9 g
  - bobs ×6: discs Ø 32 × 4 mm, printed flat in one piece, a bent hook slot from the rim (the loop rests at its top end, 13 mm above the middle; lip 2 mm) and a middle hole Ø 4 mm on the disc's mass centre (the length mark) → 6 × 2.5 g
  - heavy bob ×1: one disc Ø 32 × 7 mm, the same outline, slot and middle hole; two M8 washers sealed in by a print pause before the 5.6 mm layer (pocket Ø 16.8 × 3.8 round a peg Ø 8.0; no glue; no washer can come out) → 3.8 g + 3.7 g of washers = 7.5 g
  - gauge ×1: 16 × 134 × 2 mm, lines 1–6 at 126, 109.5, 96, 84.5, 75.5 and 67 mm below its top edge, seen through a 5 mm window, a skewer check hole Ø 3.0 mm → 4.3 g
  - total 64.7 g, 2.28 h, 2 plates on a 220 mm bed, 3 on the A1 mini (`dist/print/AC-3/`).
- **A1 mini: native fit** (every part is at most 170 mm: stands 140 × 165.5 × 16.5, beam halves 105.75 × 58.7 × 8.7, gauge 16 × 134 × 2, bobs Ø 32; no separate A1 mini version; `tools/cad_check.py` confirms it, 3 plates). HUMAN_DIRECTIVES 15 and 18.
- **Fits with objects we do not print:** skewer holes Ø 4.3 in the stands and the beam halves (wooden skewers, 3–4 mm; thinner than 3 mm is ruled out by the gauge's Ø 3.0 check hole; loose: one turn of tape); string holes Ø 2.0 in the beam halves (thin string, at most 1.5 mm thick); bob hook throat 2.5 mm (a loop of the same string); heavy-bob pocket Ø 16.8 × 3.8 with peg Ø 8.0 (two M8 washers, 16 mm across, hole 8.4 mm, at most 1.8 mm thick each, dropped in at a print pause).
- **Family session:** 6–8: 35 min; 9–12: 50 min (comic, build steps 1–6 about 8 min, Try it 1 about 7 min, three counts per bob about 8 min, the row 2 min, results 5 min; 9–12 adds six timed tries and the Logbook, about 15 min).
- **Adult prep:** while printing, the heavy bob's pause (drop in two washers, 5 min); the day before: test fit 2 min, skewers 2 min, frame 3 min (with 4 tape flags), strings 20 min: 32 min, plus printing. Session day set-up adds the 4 strips of tape on the feet (1 min).
- **Session day, sum:** 6–8: set-up 2 + session 35 + clean-up 3 = 40 min ≤ 45. 9–12: 2 + 50 + 3 = 55 min ≤ 60.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| stand ×2 | side stands, post at the back, foot across the swing (front to back) with two end tabs | 140 × 165.5 × 16.5 | PLA | none (skewer: free fit, tape if loose) |
| beam half ×2 | threaded on both skewers between the stands, so it cannot turn; carries 3 pendulums each: 2 string holes 28 mm apart along the row and a cleat 7 mm in from each; the second is the same part turned round | 105.75 × 58.7 × 8.7 | PLA | none |
| bob ×6 | flat disc, bent hook slot from the rim, middle hole = the length mark; hangs on a string loop, face to the child | Ø 32 × 4 | PLA | none |
| heavy bob ×1 | the same disc outline, two M8 washers sealed inside by a print pause (Try this too) | Ø 32 × 7 | PLA | none (M8 washers only) |
| gauge ×1 | lines 1–6 measured from its top edge (held under the beam), window over the middle hole; skewer check hole | 16 × 134 × 2 | PLA | — |

**Home kit, Needed** (all in HOME_KIT): string: about 3.5 m, thin (at most 1.5 mm, it goes through a beam hole), not stretchy (craft: string); wooden skewers: 2, straight, 3 to 4 mm thick, at least 24 cm long after the grown-up snips off the points (craft: wooden skewers, adult-cut); tape (craft; also 4 small flags on the skewer ends and 4 strips over the feet); a ruler, at least 25 cm long (physics: a ruler; the start spans the six bobs, 221 mm along the row); a clock or timer (physics; a phone); child-safe scissors (HOME_KIT), for the grown-up only, the day before; kitchen scissors if they crush a skewer, never a knife (see Judgement call 4).
**Home kit, Nice to have:** pencil (write, or say it); the A3 journey map, or 2 × A4 (mark circle 17); coloured pencils or markers (map and page 14); washers: 2 M8 washers (16 mm across, hole 8.4 mm, about 1.6 mm thick; sealed in during printing, the heavy bob, Try this too); yoghurt pots (keep the parts).
**Checks on bought items (LESSONS 57; lessons of this run's script reviews):**
- string (stage 2A, `cad/oracle.json`): the longest V needs 2 × √(103² + 14²) = 208 mm to the loop, plus a 30 mm loop knot, 2 × 13.5 mm from hole to cleat, two wraps on each Ø 6 cleat (88 mm) and two 20 mm tails ≈ 393 mm: cut 45 cm pieces (5.7 cm spare); 6 pieces = 2.7 m ≤ 3 m. Thickness: through a Ø 2.0 hole (the test fit pushes one through).
- skewers: the frame is 4.5 + 212 + 4.5 = 221 mm wide; a 240 mm skewer sticks out 9.5 mm each side (room for a tape flag). Thinner than 3 mm slides through the gauge's check hole and is not used.
- ruler: from bob 1 to bob 6 along the slope √(175² + 59²) = 185 mm, plus one disc (32 mm) = 217 mm ≤ 250 mm; a 250 mm ruler on the bob fronts, and pushed 2 cm back, touches no stand, beam or the table (`assembly_checks`).
- washers: two M8 (ISO 7089 / DIN 125 size: 16 × 8.4 × 1.4–1.8 mm): 3.6 mm ≤ the 3.8 mm pocket; 16 mm in the Ø 16.8 pocket; the 8.4 hole on the Ø 8.0 peg centres them to 0.2 mm. Other sizes are not used (they would sit off-centre).
- Range of real items: not measured (no skewer, string or washer measured for this episode).
**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
Rules quoted word for word from `design/GUIDANCE.md` §7.1:
- "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."
- "**Batteries:** none." "**Magnets:** at most one magnet per build" (none here). "**Pressure:** nothing sealed is pressurised" (nothing here). No water, no heat.
- §7.3 lines used: test objects ≥ 30 mm; check before every session; younger children in the house; who does what; stop condition; story-world hazards; clean-up and disposal. No spills line (no water).
- Orchestrator's limits, not GUIDANCE: "while the bobs swing, hands stay out of the frame and every face stays back one ruler-length (30 cm); nobody leans over the frame" (the run's lesson: a swinging part says who keeps hands and faces away, and when; GUIDANCE asks only that what spins or flies is guarded and never aimed at a person); "string never goes round a finger or a neck"; Try this too repeats its own safety lines in full.

| part or item | smallest class | inspect each session | pinch / moving point | who handles |
|---|---|---|---|---|
| stand ×2 | ≥ 30 mm (140 × 165.5) | yes (skewer holes) | none | child, carried by the stands before the feet are taped |
| beam half ×2 | ≥ 30 mm (105.75 × 58.7) | yes (6 cleats each, thin) | none | adult sets the strings; child doesn't pull them |
| bob ×6 | ≥ 30 mm (Ø 32) | yes (the hook slot) | swinging, 2.5 g, about 2 cm | child hooks and starts; hands out of the frame while it swings |
| heavy bob | ≥ 30 mm (Ø 32); washers sealed inside by a print pause, no washer can come out | yes (cracks round the ring or slot) | swinging, 7.5 g | adult prints it; child hooks it |
| gauge | ≥ 30 mm (140) | no | none | child |
| washers ×2 | under 30 mm: captive in the heavy bob | — | — | adult only, loose |
| wooden skewers ×2 | adult-cut, ends blunt | yes (splinters) | ends stick out about 6 mm | adult snips; child carries the frame by the stands |
| string | 45 cm pieces, tied to the frame | yes (slips) | never round a finger or a neck | adult cuts and sets; offcuts binned |
| scissors | sharp tool | — | — | adult only |

Session lines: supervision ("stay with your child for the whole session"), inspection list (hooks, cleats, heavy bob's seam), "bin broken bits straight away". Stop condition: a hook, cleat, stand or beam half cracks, a skewer splinters, or the heavy bob's seam opens. Reprint: "A new part is printed before the next session, never during it." Story-world hazard: the stairwell lamps (height, cable): only the caretaker, a grown-up, touches them; the children watch from the landing, away from the stairs.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: osservare e descrivere fenomeni (movimento, tempo); individuare grandezze e relazioni (lunghezza e tempo di oscillazione); Matematica: misure di tempo, rapporti, valore centrale (mediana) di tre prove (9–12).
- **NGSS:** planning and carrying out investigations (one variable, the length; repeated trials); analysing and interpreting data; using mathematics (ratios, 9–12); constructing explanations; crosscutting: patterns, cause and effect.

## 11. Licence provenance
- CAND-160 (seed): "Pendulum wave toy with 3 pendula sets", https://www.printables.com/model/1027652-pendulum-wave-toy-with-3-pendula-sets — licence not verified (treated as not allowed). Related pages read for understanding only: https://www.printables.com/model/69248-pendulum-wave, https://www.instructables.com/3D-Printed-Pendulum-Wave-Tinkercad/.
- **Redesign from concept: no geometry, text or images copied.** Lengths are computed by `model.py` for our own 10-second cycle; the skewer frame, beam halves, hook bobs, heavy bob and gauge are original.

## 12. The answer and the story need
- **The answer:** The shorter the string, the faster the bob swings there and back: in 10 seconds bob 6 (shortest) makes about 19 swings and bob 1 (longest) about 14, so the row drifts apart and is together again after about 10 seconds.
- **Give-away list (before page 11):** "shorter … faster / more swings", "longer … slower / fewer swings", "bob 6 makes more", "19 swings", "14 swings", "together again at 10 seconds", the zig-zag or snake drawn as the result, a tally picture with more ticks for the short bob, "the weight doesn't change it" (Try this too, page 13 only). Mechanism (banned before page 11): "steeper", "tighter curve", "pulled back harder", "square root", "four times the length", "harder to get moving", "gravity". Part names are neutral: bob 1–6 (numbers, not long/short words on the parts), stand, beam half, gauge, heavy bob.
- **Story need:** three identical lamps hang on a long, a middle and a short chain in the stairwell; after a door slam they swing apart and their shades clink. Which change stops the clink? Only the child's result (the short one swings faster; the length sets the timing) says: give all three chains the same length. Resolved on page 12: the caretaker hangs all three on chains of the same length; the next slam, they swing together and never clink. Without the experiment the children would not know which change to ask for (Pia's guess says the lengths don't matter).
- **Guesses (page 6), question: "Bob 1 is long, bob 6 is short. Which makes more swings in 10 seconds?"**
  - Teo: "My guess: bob 1. It swings the biggest." (wrong; surface reason: how big the swing looks)
  - Mira: "My guess: the same. All the bobs are the same." (wrong; surface reason: the bobs look alike) — Mira starts to rub it out on page 11; Pia: "What did it teach you?"; she keeps it on her Best Wrong Guesses page.
  - Pia: "My guess: bob 6. It hangs nearest the beam." (right; surface reason: where it hangs, not why)
- **Recall sentence (one, page 11, after the result):** Mira: "Like the band on the board: the shorter part wobbled faster." Adult link-back prompt (page 3, neutral): "When you timed the water clock, how did you make the turns fair?"

## 13. Measurement procedure and expected values
**One zero:** every length is measured DOWN from the **beam line** (the underside of the beam, where each string comes out of its hole) to the **middle of the bob** (the centre of its middle hole). The gauge's top edge is held flat against the beam's underside, so its lines share the zero. The table is 156.0 mm below the beam line (as built, stage 2A, with a 3.5 mm skewer; 155.4–156.6 for 3–4 mm skewers; the model was re-run with it).

| what | start reference | end reference | tool | who holds | who reads | said or written |
|---|---|---|---|---|---|---|
| length check (steps 4–5) | gauge top edge flat under the beam | line N crosses the middle hole of bob N | gauge | child | child | "yes" or "off" (a grown-up re-sets) |
| swings in 10 s (steps 10–12) | "Go!" (timer start) | "Stop!" at 10 s | timer, counting aloud | grown-up runs the timer | child counts | a number on the results card, three tries, the middle |
| together at 10 s (step 13) | ruler start | the grown-up says "ten!" | eyes, timer | grown-up | child | yes / no |
| 9–12 time for 10 swings | "zero" as the bob comes back to the child | "ten" | phone timer | child | child | seconds, three tries, the middle, ÷ 10 |
| viewing position | the row of bobs | the child's eyes | the ruler (30 cm) | child sits on the chair in front | — | one ruler-length from the bobs, eyes about 30 cm above the table (seated) |
| start | bobs at rest | about 2 cm back (less than one snail-length) | the ruler, flat on all six | child | — | — |

**Expected values for the adult** (page 3 only, as ranges; contract `measurements`): bob 1 about 13–15 swings in 10 s (model 14.0); bob 6 about 18–20 (19.0); 10 swings about 7 s (7.14) and about 5 s (5.25); together again at about 10 s (9.7–10.3 s); zig-zag at about 5 s (gap 0.51 of a swing). Logbook numbers (page 10): lengths 126 and 67 mm, 126 ÷ 67 ≈ 1.9; time ratio about 1.36, squared about 1.85. Heights from the same zero: bob 1's bottom is 126 + 16 = 142 mm below the beam line, 14 mm above the table (as built 13.4–14.6 mm over the skewer range); bob middles lie within 6.4 mm of a straight line from bob 1 to bob 6, so a straight ruler touches every disc's face (radius 16 mm). A 2 cm swing of bob 3 looks about 1.9° wide from the viewing position.

**Expected-result model:** `experiments/AC-3/model.py`, `experiments/AC-3/expected.md` (`$P tools/expect.py AC-3`). Effect sizes modelled, not bench-tested.
- 6–8 count, bob 6 − bob 1 in 10 s: 5.0 swings; **clear** (ratio 3.6 at a counting noise of 1 swing; 7.1 at 0.5; **marginal** 2.4 at 1.5 swings: the middle of three counts and counting out loud are what keep it clear).
- 9–12 time for 10 swings, bob 1 − bob 6: 1.89 s; **clear** (4.7 for one try, 6.5 for the middle of three).
- 9–12 ratio check: time ratio 1.36 ± 0.07, squared 1.85 ± 0.18 against the length ratio 1.88; "the time grows as much as the length" is 8 sd away.
- Together at 10 s, ruler start: 95 % of simulated homes (every assumption drawn over its range at once); best moment 9.7–10.3 s.
- **Planned failure (Teo's start)**, same model, same reading error, every assumption over its range: together in 3 % of homes. The child sees "together with the ruler, not together with Teo's start" in 92 % of homes. Per home, against the eye's judgement noise (0.05 of a swing): clear 79 %, marginal 15 %, not visible 6 % (see Judgement call 2).
- Try this too (heavy bob in place of bob 3): gap after 10 s 0.03 of a swing (0.08 if the washers sit 1 mm off the middle): "not visible" is the right answer.
- **Household items that set the result:** none sets the result: the lengths are set by the gauge; the skewer, string and washer ranges only have to fit (§8 checks). Not measured.
- Recomputed: lengths from the model's design helper (`$P experiments/AC-3/model.py`), not typed; stage 2A re-runs the model with the CAD's beam height, disc and hook geometry.

## 14. Page plan (14 pages; `tools/booklet_format.py AC-3`)
| page | blocks in reading order (required unless marked) |
|---|---|
| 1 | title; cover: the frame in the stairwell, bobs at rest (no snake, no tallies); Explorer's Question; facts (bands, difficulty 2, session times, print about 2.3 h / 65 g, builds on) |
| 2 | who's who (Mira, Teo, Pia, Coil, Signora Ines, Signora Rosa); printed parts tiles (stand ×2, beam half ×2, bob ×6, heavy bob ×1, gauge ×1); Needed row; Nice to have row; Grown-up check: plan (essential up to page 13, pause after step 8), times; printing (printer_adult, print_pack, clear_prints); skewers (snip, check hole); test fit with reprint_before_next; build the frame |
| 3 | Grown-up check, continued: set the strings (gauge, ±1 mm, bin offcuts); heavy bob (washers adult-only, sealed in at the print pause; no glue); set-up with the feet taped to the table; set-up; supervision; you do / child does; swinging bobs (hands out, faces back 30 cm, no leaning, ruler stop, string never round a finger or neck, carry by the stands); inspect; stop condition; under-3s; story-world hazards; what to expect (ranges); clean-up and keep the parts; Ask, don't tell |
| 4–6 | comic part 1, panels 1–12: the slam and the clink; names by panel 8; Ines's question; the printed frame; Prediction Moment (three guesses, Guess-then-Go); the reader's Guess first! box at the end of page 6 |
| 7 | Build it: reader safety line; overview picture; steps 1–6; check line |
| 8 | Try it 1: reader safety line (swinging bobs, in full); steps 7 (Try it: Teo's start), 8, 9 (find a way); If it doesn't work box (all rows) |
| 9 | Try it 2: reader safety line (in full); "one swing" and fair test; steps 10–13; results card; "My guess was" tick row |
| 10 | What did you find?; Signora Rosa's lamps line; 9–12 Logbook (table, ratio questions, CER) |
| 11–12 | comic part 2, panels 13–20: Teo's messy start; the ruler start and the snake; counts 14 and 19; Mira's rub-out beat and Best Wrong Guesses; recall sentence; the caretaker's equal chains; the slam, no clink; Next Pull |
| 13 | Congratulations, mark circle 17, trail to 18; The science of swings (two diagrams: long and short bob with tallies; ≤ 2 sentences); Try this too 1 (the heavy bob in place of bob 3; its own safety lines in full); Try this too 2 (6–8 choice: any two bobs); Show someone |
| 14 | swings in everyday life (4 tiles: a park swing, a clock pendulum, a swinging leg when walking, a playground rope); activity J: join the dots to find the park swing and its arc (PAGE12_ROTATION row 17) |

Optional blocks, in priority order: 1 the 9–12 "multiply by itself" question (page 10), 2 the second line-up at 20 s (page 3 expect), 3 the overview picture on page 7. No page sends the reader back: the swinging-bob safety line is printed in full on pages 3, 8, 9 and 13; the results card's guess row is ticked again on page 9.

**Measured fit** (`tools/page_skeleton.py`, draft `scratch/AC-3/s1r5-AC-3/skel.md`, all text at full type size, every required and safety line):

| page | used mm of 267 | free mm | free % | fits (the stop) | 10 % target (240.3 mm) |
|---|---|---|---|---|---|
| 2 | 231.1 | 35.9 | 13.4 | yes | met |
| 3 | 238.2 | 28.8 | 10.8 | yes | met |
| 7 | 204.2 | 62.8 | 23.5 | yes | met |
| 8 | 181.3 | 85.7 | 32.1 | yes | met |
| 9 | 153.1 | 113.9 | 42.6 | yes | met |
| 10 | 95.9 | 171.1 | 64.1 | yes | met |

SKELETON OK. Translations run 10–30 % longer than English: page 3 (28.8 mm free) and page 2 (35.9 mm) are the first to overflow in an edition. The ladder measured the first layout (page 2 251.2 mm, page 3 195.0 mm, the same text); the string-setting block was then moved over the page break, with no word changed.

## 15. What depends on what
| quantity | used in |
|---|---|
| beam line = the zero; beam line 156.0 mm above the table (as built; 155.4–156.6) | model.py, gauge top edge, bob 1 clearance, every length |
| lengths 126, 109.5, 96, 84.5, 75.5, 67 mm (from model.py) | gauge lines, page 3 expect, page 10 Logbook (126, 67, ratio 1.9), strings step page 3 |
| counts 14–19 in 10 s; cycle 10 s | page 3 expect, results card, steps 11–13, comic page 11, science page 13 |
| pitch 35 mm, V holes 28 mm apart, disc Ø 32 × 4 | beam halves, ruler check (217 mm), no-knock row (3 mm between discs), string length 45 cm |
| hook seat to middle 13 mm (lip 2 mm); disc Ø 32 × 4 | model.py (D_EYE, T_BOB), hook slot, gauge reading |
| skewer holes Ø 4.3, gauge check hole Ø 3.0 | skewer Needed row, test fit, page 2 skewers |
| string holes Ø 2.0 | string Needed row, test fit |
| heavy-bob pocket Ø 16.8 × 3.8, peg Ø 8.0, print pause before 5.6 mm | washers Nice row (M8), heavy bob job (during printing) |
| ruler push about 2 cm | fix box, steps 9–13, model pull_mm |
| viewing distance 30 cm | step 6, safety line (faces back 30 cm), model view |

## 16. Changes from the prepared spec, and judgement calls
- **Swing direction fixed.** The prepared design hung each bob from the front and the back skewer (a V across the row): such a bob swings ALONG the row, into its neighbour 4 mm away, and the ruler start pushes it the wrong way. Now both holes of one pendulum are on the beam, 28 mm apart along the row: every bob swings front to back, away from its neighbours, and the child watches from the front.
- **Cycle 10 s, lengths 126 to 67 mm** (was 20 s, 127 to 91 mm). A 1 mm setting error costs half as much at 10 s, the long/short contrast is bigger (19 against 14 swings in 10 s, ratio 1.36 against 1.18), and 10 s is a count a 6–8 child can follow. The quarter-length test (30 mm, shorter than the bob) is replaced by the ratio check on bobs 1 and 6.
- **Weight moved to Try this too.** One concept, one variable (the length). The heavy bob (two M8 washers sealed in by a print pause, adult-only) swaps for bob 3; the six bobs are single printed discs with no washers.
- **Hook bobs and an adult-set frame.** Lengths must be within about 1 mm (§13), so the grown-up builds the frame and sets the strings the day before; the child hooks the bobs on and checks them with the gauge.
- Judgement call 1 (stage 1, checked by stage 2A): no ballast and no books. Stage 2A tipping check (model estimate, `cad/print_notes.md`): the frame with six bobs (about 60 g) tips at about 0.24 N pushed at the skewers (160 mm up), backwards, 0.27 N forwards, 0.45 N sideways; the swinging bobs pull at most 0.06 N (0.09 N for Teo's start), so the swing never tips it. Judgement call (stage 2A): because 0.24 N is a light knock and a fallen frame loses the 1 mm string setting, the grown-up tapes both feet to the table on session day (4 strips of tape, HOME_KIT), because that costs one minute and no grams.
- Judgement call 5 (stage 2A): the heavy bob's two washers are sealed in by a print pause (pocket printed open, washers dropped in, roof printed over them) instead of two glued halves, because white glue holds poorly on PLA and a seam that opens frees two small parts; the pause is one slicer setting, and the washers are fixed to the M8 size so the peg centres them. Also: the beam halves' tongue and notch are dropped (the two skewers align them, and one part turned round serves for both); the pitch is 35 mm (was 36) so bob 1 and bob 6 clear the stands by 2.5 mm; the strings are cut to 45 cm (the CAD wraps need about 393 mm).
- Judgement call 2: Teo's start is kept as the productive failure although 6 % of simulated homes cannot tell it from the ruler start by the eye-noise measure (1 point over the 5 % line of Q-042.3, which is written for the effect the booklet relies on), because the story does not rely on it (the lamps are resolved by the count, clear), the child sees "together with the ruler, not with Teo's start" in 92 % of homes, and a ruler start that still fails sends the family to the gauge check row.
- Judgement call 3: the six bobs carry no washers (the prepared spec put one in each), because a light printed disc keeps the same swing time and swings long enough for 20 s (model tau 15–60 s), which removes 6 small parts and 6 sealing jobs from the grown-up's list.
- Judgement call 4: scissors are listed as Needed, for the grown-up only, the day before (HOME_KIT names only child-safe scissors; string and adult-cut skewers both need a cutting tool), because the strings must be cut to 45 cm and the skewer points snipped; the child never uses them (as AC-1).
- Orchestrator prompt lines against GUIDANCE: none differs from GUIDANCE §7. The "hands and faces away" line and the "Try this too repeats its own safety lines" line are stricter than GUIDANCE and are labelled "(orchestrator's limit, not GUIDANCE)" in §9.
