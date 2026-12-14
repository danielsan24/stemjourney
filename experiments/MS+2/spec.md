---
exp_id: MS+2
code: MS+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Overflow Can Detective"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 55}
print_hours: 1.2
filament_grams: 36
mass_model: corrected
source_candidates: [CAND-201]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MS+2 — The Overflow Can Detective

## 1. Concept
Density is how much mass is packed into each millilitre (mass ÷ volume); an object pushed under water pushes out exactly its own volume of water, so an overflow can measures the volume of odd-shaped things, and a scale measures their mass.
- **6–8:** not a target band (see §2).
- **9–12:** Weigh a batch of identical samples on the kitchen scale, sink them in the full overflow can, catch and measure the water that spills out, and divide: steel washers come out near 8 g/ml, glass marbles near 2.5 g/ml, water is 1 g/ml, and a printed snail block (mostly air inside) comes out below 1, so it floats.

Science note (judge M): the overflow equals the volume of the part that is under water, so the sample basket keeps every sample fully under. "Heavy" and "dense" are kept apart: a big cork can weigh more than one washer and still be less dense. Results are about ±10 % because the kitchen scale reads to 1 g and the syringe to 0.2–0.5 ml; that uncertainty is part of the lesson (measure 10 together, then divide).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may pour the water to the spout, watch for the first drip and say "stop!", and sort samples into "sinks / floats" pictures | runs the whole method: weighs samples, primes the can, lowers the basket, measures the overflow with the syringe, calculates mass ÷ volume, compares four materials |
| reading | — | reads alone |
| steps the child does | — | weigh 10 washers (g); fill the can until it drips from the spout and wait for the drips to stop; hang the empty basket under water, refill to the drip; lift the basket, load samples, close the lid, lower it slowly with the catch cup under the spout; draw the spilled water into the syringe and read ml; divide; repeat for coins, marbles, 4 snail blocks; table: sample · mass g · volume ml · g per ml · sinks/floats |
| prediction form | — | sentence + reason: "Ranking from most to least dense: …, because…"; and "the plastic snail block will sink / float, because…" |
| why-it-works | — | Claim–Evidence–Reasoning from the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (density ranking; will the printed block sink?), Try It (measure), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the g-per-ml table. Introduced in MC-1.
- **Productive failure:** the first test uses one washer: almost nothing spills (a drop or two held back by the water's "skin"), so the volume cannot be read. The fix is to measure ten together and divide. A second surprise: the plastic snail block is lighter per ml than water although "plastic sinks" in the prediction.
- **Dialogic prompts:** "Where did the water go?", "Why did one washer not work?", "What is inside the printed block?"
- **Guided discovery:** the method is fully pictured for the washers; the other samples are "do it the same way".
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1 (branch station): "biggest is not always heaviest" (the foil ball vs the spoon), weighing identical units and zeroing first. Here the same surprise gets a number: density.
- **Prerequisites for an optional entry:** MS-1 done. Needed from it: four snail blocks (a sample), the zero-first habit (here: tare the kitchen scale with the empty basket, and fill the can to the drip before measuring). Recap in the booklet: "The big foil ball was lighter than the small spoon. Today we find out why, with numbers." A 10 ml syringe from the home kit is used to read the water; reading its scale is shown in a picture.
- **Parts made here for later:** none.

## 5. Episode premise
Teo's foil ball from the first week is back, and so is the question nobody fully answered: why can something small be heavier than something big? The children print an overflow can and a sample basket and measure how tightly packed each material is. Full premise: `content/MS+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation (approximate):** 10 steel washers (M10) ≈ 35 g / 4.5 ml ≈ 7.8 g/ml; 10 copper-coloured 1- or 2-cent coins ≈ 25–30 g / 3.5 ml ≈ 7–8 g/ml (steel inside); 5 glass marbles ≈ 26 g / 10.5 ml ≈ 2.5 g/ml; 4 snail blocks (Ø 31 × 4 mm each, 15 % infill, sealed) ≈ 8–10 g / 12 ml ≈ 0.7–0.8 g/ml, which float when let out of the basket. Water is about 1 g/ml (check: 10 ml of water from the syringe weighs about 10 g on the kitchen scale).
- **Designed expected failure (productive failure):** one washer alone: 0–2 drops spill. Mira's "measure many and divide" turns an unreadable 0.4 ml into a readable 4.5 ml.

| symptom | cause | recovery |
|---|---|---|
| No water, or a few drops, comes out | Sample too small; surface skin holds water back at the spout | Measure 10 identical samples at once; prime the can (fill until it drips, wait 30 s) before every test |
| Too much water came out | Can was topped up after priming, or the basket was dropped in and splashed | Re-prime; lower the basket slowly on its string; keep the jug away once primed |
| Volume reads low each time | Water carried out on the basket when it is lifted to load | Lift the basket slowly and let it drip back into the can (not into the cup) before loading |
| Volume reads high each time | Can re-primed while the basket was out, so the basket's own volume spills too | Prime only with the empty basket hanging in place; after lifting, never top up: load and lower |
| Can weeps at the bottom | Under-extruded wall | Adult leak-tests before the session in the sink; if it weeps, reprint with 5 perimeters (or in PETG for a tougher, tighter wall; reason recorded in print notes) |
| Snail blocks give a strange result | Water entered through a gap in the top skin | Dry them; record it; Try This Too compares a 100 %-infill block |
| Syringe reading is off | Air bubble in the syringe | Point the tip up, push the bubble out, read at the black ring of the plunger |

## 7. Time
- **Printing:** ≈ 1.2 h, 36 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (58 g, 3.2 h) re-estimates to 72.5 g, 3.9 h; re-planned in the shrink pass (§8): a smaller can, a shorter basket, no pot stand. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - overflow can: Ø 56 × 62, 1.6 mm wall, 1.2 mm floor, 20 mm U-spout; volume ≈ 20.5 cm³ (all wall, printed solid) → 25.4 g, 0.71 h
  - sample basket with lid: Ø 40 × 36, 1.2 mm walls, about 15 % of the wall open as Ø 4 mm holes, Ø 42 snap lid; volume ≈ 8.6 cm³ (printed solid) → 10.7 g, 0.30 h
  - plate overhead (1 plate) 0.15 h. Total 36.1 g, 1.16 h (rounded to 36 g, 1.2 h); can walls 1.6 mm (watertight, 4 perimeters), basket walls 1.2 mm (non-structural).
- **Family session:** 9–12: 55 min (≤ 60).
- **Adult prep:** 15 min: leak-test the can in the sink; count samples into four labelled pots (10 washers, 10 coins, 5 marbles, 4 snail blocks); cut the bottom 30 mm off a plastic bottle as the catch cup and tape its cut edge; set up a tray and towel.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Overflow can | Ø 56 × 62 cylinder, walls 1.6 mm (4 perimeters), 6 bottom layers; open U-channel spout at 54 mm, 20 mm long, sloping down at 30° so its lip sits ≈ 44 mm up, above the 30 mm catch cup; ml-free (volume is read in the syringe) | Ø 56 × 62 (with spout 56 + 20) | PLA (watertight settings) | — |
| Sample basket | Ø 40 × 36 cup with round Ø 4 mm drain holes (a coin or washer cannot slip out edge-on, as it could through a long slot), a string loop on top, and a snap-on lid that holds floaters under; hangs fully under the water with 6 mm to spare | Ø 42 × 40 (with lid) | PLA | lid snap has a tape-shim flat as the adjustable feature |

Both parts print upright without supports on one plate; both are ≥ 40 mm.

Episode total: **≈ 36 g, ≈ 1.2 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 72.5 g, 3.9 h → 36 g, 1.2 h. Tried and kept: the can shrinks from Ø 66 × 100 to Ø 56 × 62 (the largest sample load, 5 marbles or 4 snail blocks, still sits fully under water in the shorter basket, and less water is needed); the base ring goes (a can with a 54 mm water column stands firmly); the basket drops to 36 mm tall, enough for two layers of marbles; the pot stand goes, and a 30 mm catch cup cut from a bottle base sits on the tray under the lowered spout. Tried and rejected: walls below 1.6 mm (the can must stay watertight) and a card or yoghurt-pot can (no spout, and the level would not be repeatable). Under the design target.

**Home kit:** water ≈ 250 ml; measuring jug ×1; needle-free 10 ml syringe ×1 (reads the spilt water); plastic bottle ×1 (its bottom 30 mm is the catch cup, cut by the adult); kitchen scale ×1; string 30 cm and a pencil (hangs the basket across the can top); samples: steel washers ×10, 1- or 2-cent coins ×10, marbles ×5, MS-1 snail blocks ×4, a cork ×1 (Try This Too); tray and towel; pencil and paper.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** tap water only; nothing is drunk; no heat or chemicals. Printing adult-only, ventilated; the can is never used for food or drink (F18).
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none.
- **Rule 20 (pressure):** none; the can is open.
- **Rule 21 (small parts):** washers, coins and marbles are under 30 mm. The adult counts them out of a lidded pot into the basket, and back in; during the test they are captive in the lidded basket (≥ 40 mm). Younger children in the house: these are choking hazards; keep the sample pots closed and put them away straight after. All printed parts are ≥ 40 mm. Tools (F14): the adult cuts the catch cup from the bottle with scissors and tapes the cut edge; the child does not cut.
- **Water (F16):** work on a tray with a towel; the adult supervises filling; empty the can, catch cup and syringe into the sink straight after; dry the samples.
- **Rotating or launched parts:** none.
- **Rule 22 (Grown-up check):** hazards: small samples (choking), spills. Adult: leak-tests, counts samples out and in, supervises water, asks "where did the water go?". Child: weighs, primes, lowers, measures, calculates. Clean-up: empty everything, dry, count samples back (29 items).

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: "individuare … proprietà di alcuni materiali come, ad esempio: la durezza, il peso, l'elasticità, la trasparenza, la densità"; "utilizzare semplici strumenti di misura … imparando a servirsi di unità convenzionali". Matematica: divisione, numeri decimali, stime.
- **NGSS:** planning and carrying out investigations; using mathematics and computational thinking (mass ÷ volume); analysing data; arguing from evidence (CER); 5-PS1-3 (identify materials based on their properties).

## 11. Licence provenance
- CAND-201: density measurement kit product page, https://www.homesciencetools.com/product/density-measurement-kit/ — commercial page (©), not allowed; read for understanding only.
- The overflow ("Eureka") can is a classical public method.
- **Redesign from concept: no geometry, text or images copied.** No spring scale, graduated cylinder or metal cylinders: kitchen scale, syringe and home samples instead. No brand name in the title or child-facing text.
