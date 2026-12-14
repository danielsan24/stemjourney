---
exp_id: MS+3
code: MS+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Stretchy Weighing Scale"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.3
filament_grams: 39
mass_model: corrected
source_candidates: [CAND-471]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MS+3 — The Stretchy Weighing Scale

## 1. Concept
A rubber band stretches further when more weight hangs on it, in steps that are nearly equal for equal loads, so marking the stretch for known loads turns it into a weighing scale.
- **6–8:** Each squirt of water (one full 10 ml syringe) we add to the hanging pot pulls the pointer down about one more step, so we draw a line for 1, 2, 3 squirts and read how many squirts a mystery thing weighs.
- **9–12:** For a spring, equal extra loads give equal extra stretches; a rubber band is only roughly like that: plotting stretch against load gives a line that is nearly straight in the middle and bends at the ends, and the band does not quite return to zero (it "creeps"). So each scale is calibrated with known loads (10 ml of water weighs 10 g) and checked against the kitchen scale.

Science note (judge M): the text does not claim a rubber band obeys a perfect straight-line law; "nearly equal steps" is the honest wording for 6–8, and the bend and creep are the 9–12 finding. The scale measures the pull of gravity on the load (weight); calibrated with equal water loads it reads mass in "squirts" or grams (1 ml of water ≈ 1 g at room temperature).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | hangs the scale, hooks the pot, adds one 10 ml squirt of water at a time and draws a tick for each; weighs two mystery things in squirts | calibrates in grams (checks on the kitchen scale that 10 ml of water weighs 10 g), records stretch going up and coming down, draws a graph, then tests one band vs two bands |
| reading | read-aloud by the adult | reads alone |
| steps the child does | hang the board on a door handle; hook the band and the empty pot; draw "0"; squirt in 10 ml, count slowly to 3, draw "1"; up to 5; pour the water out, dry the pot, weigh a mystery thing | the same with a table (squirts · grams · stretch mm going up · stretch mm coming down; coming down = drawing 10 ml back out with the syringe), a graph on squared paper, and a two-band repeat |
| prediction form | pick a picture: ticks evenly spaced / getting closer / getting further apart | sentence + reason: "Each 10 g of water will stretch the band by about __ mm, so 50 g will stretch it __ mm, because…" |
| why-it-works | contrast picture: band with 1 squirt (short stretch) and 3 squirts (long stretch) + ≤ 2 sentences | Claim–Evidence–Reasoning from the table and graph |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (step size), Try It (calibrate, weigh), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the table and graph. Introduced in MC-1.
- **Productive failure:** the first reading creeps: the pointer keeps sliding down for a few seconds, so ticks drawn straight away are wrong. Then the band does not quite come back to "0". Both are framed as information about rubber bands.
- **Dialogic prompts:** "Is the pointer still moving?", "Why didn't it come back to 0?", "What would two bands do?"
- **Guided discovery:** fully pictured steps (Arc 1 level).
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1 (branch station): weighing with identical units, "zero first", and the pan with bail; here the units are equal squirts of water in a hanging pot, and the MS-1 pan can hang on the band instead of a beam for dry mystery objects (re-zero first).
- **Prerequisites for an optional entry:** MS-1 done. Needed from it: the habit of counting identical units and zeroing first (the pan with bail is optional). Recap in the booklet: "On the balance we counted blocks. Today a stretchy band does the counting for us, once we teach it with equal squirts of water." No new skill beyond reading a mark on a strip: difficulty 1.
- **Parts made here for later:** none.

## 5. Episode premise
The balance is on loan to the second-floor neighbour, who is weighing seeds, and Pia needs to know how heavy her cork-and-foil snail is. In the Hum Room the children make a hanging scale from a rubber band and teach it with equal squirts of water. Full premise: `content/MS+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with one ordinary rubber band (about 2 mm wide, 60–80 mm long) and 10 ml (10 g) squirts of water, each squirt adds roughly 6–12 mm of stretch; the steps are nearly equal in the middle, a little uneven at the start and end. After unloading, the pointer stops 1–3 mm below "0". Two bands side by side stretch about half as much per squirt.
- **Designed expected failure (productive failure):** Teo reads each tick the moment he lets go; the pointer is still creeping, so his ticks show too little stretch. Counting slowly to three before drawing fixes it. The not-quite-back-to-zero is the second surprise.

| symptom | cause | recovery |
|---|---|---|
| Pointer keeps sliding down | Rubber creeps under load | Pre-stretch the band 5 times before calibrating; wait a count of 3 before each tick |
| Pointer doesn't return to 0 | Rubber band "memory" (hysteresis) | Re-zero before each weighing: slide the paper strip so 0 meets the pointer (the strip slot is the adjustable feature) |
| Pointer runs off the bottom of the scale | Band too long or too thin for 5 squirts (50 g) | Use two bands side by side, or a shorter band; recalibrate |
| Pointer rubs and sticks | Carrier crooked in the guide slot | Hang the board straight (it has a plumb line mark); center the carrier |
| Band snaps | Old or cracked band | Use a fresh band; the band is short and hangs inside the guide, so a snap does not fly out (see §9) |
| Mystery object reads past "5" | Too heavy for the calibration | Add more squirts to extend the scale (up to 6), never guess beyond the last tick |
| Readings drift during calibration | Water dripping from the pot or the syringe tip | Check the pot has no crack; squirt slowly onto the pot's inside wall; towel under the scale |

## 7. Time
- **Printing:** ≈ 1.3 h, 39 g on the corrected mass model (Q-009). The pre-Q-009 plan (70 g, 2.0 h) re-estimates to about 87.5 g, 2.4 h, almost all of it in the five 100 %-infill heavy blocks (≈ 10 g each, 50 g). The blocks are replaced by home-kit water: one 10 ml syringe-full weighs 10 g, so the calibration step, the 10 g unit and the creep and hysteresis findings are unchanged, and there are no small loose masses. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - backboard (×1): 165 × 55 × 3 back plate with two 50 × 25 windows in the lower half (away from the slot), two 4 × 9 mm guide-slot rails running the full 165 mm, door-handle hook bar 40 × 12 × 4, band peg; volume ≈ 35 cm³, area ≈ 263 cm² → shell ≈ 22 cm³ → 30.9 g, 0.9 h
  - pointer carrier (×1): 50 × 30 × 3 plate, guide tongue, 6 mm V-notch bar (still takes the MS-1 pan bail) and band hook; volume ≈ 9.8 cm³, area ≈ 67 cm² → 8.1 g, 0.2 h
  - plate overhead (1 plate) 0.15 h. Total 39.0 g, 1.24 h (rounded up to 1.3 h); walls ≥ 1.6 mm on the hook, rails and carrier (load-bearing), ≥ 1.2 mm elsewhere.
  - Mass at risk until CAD: the plan is 54 % of the 72 g margin, so it stays within the caps even if the CAD comes out 80 % heavier.
- **Family session:** 6–8: 35 min (≤ 45); 9–12: 45 min (≤ 60).
- **Adult prep:** 10 min: pick two fresh rubber bands; cut a paper scale strip; poke two holes under the rim of a yoghurt pot with a skewer and tie a 20 cm string bail through them; fill a glass with tap water; lay a towel under the hanging place.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Backboard | upright board with a door-handle hook at the top, a band peg, a vertical guide slot, a paper-strip slot (slides to re-zero), a plumb mark; two windows in the lower plate (re-plan, corrected model) | 165 × 55 × 12 | PLA (load-bearing ≥ 1.6 on hook and rails) | strip slot slides as the adjustable feature |
| Pointer carrier | runs in the guide slot; band hook on top, pointer to the strip, 6 mm V-notch bar underneath for the string bail of the yoghurt pot or the MS-1 pan bail | 50 × 30 × 14 | PLA | — |

**Reused from MS-1 (optional):** pan with bail ×1 for dry mystery objects (re-zero first), and the snail blocks for a finer scale (Try This Too).

Episode total: **≈ 39 g, ≈ 1.3 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** rubber bands ×2 (fresh); yoghurt pot ×1 with a string bail (the calibration pot); 10 ml needle-free syringe ×1; tap water (a glass); towel; paper strip and tape; pencil; ruler (9–12); squared paper (9–12); kitchen scale (adult); mystery objects ≥ 30 mm that fit the pan: a cork, a teaspoon, a pencil, a folded sock, a small toy.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards. Printing adult-only, ventilated; children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, stored energy):** all parts ≥ 30 mm. A stretched rubber band can snap back: the band is short, hangs inside the guide slot behind the carrier, and is never stretched by hand towards a face; total load ≤ 6 squirts (60 ml, ≈ 60 g) plus the pot. Faces stay above the board, not below it, while loading. No tools; the adult cuts the paper strip.
- **Water:** at most 60 ml of tap water in a yoghurt pot over a towel; wipe drips at once (slippery floor by the door). Nothing is drunk. **Rotating or launched parts:** none.
- **Rule 22 (Grown-up check):** hazards: rubber-band snap; a scale hanging on a door handle (close the door gently or use a cupboard knob); small-part caution for under-3s (rubber bands). Adult: hangs the board, ties the pot bail, pre-stretches bands, asks "is it still moving?". Child: calibrates, weighs, records, explains. Clean-up: water poured away and the pot dried, bands into a pot (out of reach of toddlers), syringe rinsed, board stored.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: "utilizzare semplici strumenti di misura … imparando a servirsi di unità convenzionali"; "individuare … proprietà di alcuni materiali come … l'elasticità". Matematica: rappresentare dati con grafici; misure.
- **NGSS:** planning and carrying out investigations (calibration); analysing and interpreting data (graph); using mathematics; constructing explanations; 3-PS2-2 (patterns of motion/force used to predict; 9–12); K-2-ETS1-1.

## 11. Licence provenance
- CAND-471: "Measuring Force: Build a Spring Scale", https://www.teachengineering.org/activities/cub_hangingaround (TeachEngineering, © Regents of the University of Colorado), and "Rubber-band Newton scale", https://www.howtosmile.org/resource/rubber-band-newton-scale (Exploratorium 2009, all rights reserved) — not allowed; read for understanding only.
- **Redesign from concept: no geometry, text or images copied.** The coiled toy spring and weighted ruler of the source are replaced by a rubber band on an original printed backboard with a guided carrier, calibrated with equal water loads. No brand name in the title or child-facing text.
