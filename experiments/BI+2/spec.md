---
exp_id: BI+2
code: BI+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Bottle That Breathes"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.6
filament_grams: 36
source_candidates: [CAND-316]
licence_provenance: redesign-from-concept
status: prepared
---

# BI+2 — The Bottle That Breathes

## 1. Concept
When the diaphragm under the lungs pulls down, the space in the chest gets bigger, the air pressure inside drops, and outside air flows in to fill the lungs.
- **6–8:** pull the bottom sheet down and the little lung bags puff up; push it up and they go flat, like our own breathing.
- **9–12:** pulling the diaphragm down increases the volume of the sealed chest, which lowers the pressure inside it below the air pressure outside; air is pushed in through the straw "windpipe" until the pressures match. Pushing up does the reverse. The model has limits: real lungs are not bags floating in empty space, ribs also move, and the chest is not a rigid bottle.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | pulls the diaphragm tab, watches the cling-film lungs fill, puts a hand on their own belly to feel the same movement | same model; then tests a "leaky chest" (opens the side vent) and a "blocked windpipe" (thumb on the straw), predicting each; counts own breaths per minute at rest |
| reading | read-aloud by the adult | reads alone |
| steps the child does | pull and push 5 times; copy with their own breath | 3 conditions: sealed, leaky, blocked; own breathing count |
| prediction form | pick a picture: lungs fat or flat when the tab is pulled | sentence + reason for each condition |
| why-it-works | contrast picture: diaphragm up (small space, flat lungs) vs down (big space, full lungs) + ≤ 2 sentences | Claim–Evidence–Reasoning with the three conditions |

## 3. Pedagogical devices used
- **POE:** predict lung shape → pull → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the three conditions (the leaky chest is the key evidence that a sealed chest matters).
- **Productive failure:** Pia's first chest has an untaped gap round the straw at the cap; pulling the diaphragm does nothing to the lungs, because air leaks in round the side instead. Sealing it fixes it, and becomes the 9–12 "leaky chest" test (introduced MS-1).
- **Dialogic prompts:** "Where does the air come in from?", "Why did the leak stop the lungs filling?", "What moves in your own body when you breathe in?"
- **Guided-discovery fading:** build pictured; the 9–12 conditions are planned by the child.

## 4. Builds on
- **Earlier episodes:** BI-1 (looking closely at living things); FL-3 (squeezing air in a closed space changes it) if done; BI-4 (listening to the heart) if done.
- **Prerequisites for an optional entry:** BI-1 done. No printed part needed from it.

## 5. Episode premise
After running up nine floors of stairs, Teo is puffing and wonders how air "gets sucked in". The children build a breathing chest from a cut bottle, cling-film lungs and a pull-down diaphragm. Side-quest off A Drop that Magnifies (looking at living things). Full premise: `content/BI+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** pulling the diaphragm tab down 2–3 cm makes the two cling-film lung pouches puff up; pushing it up makes them shrink. With the side vent open, the lungs barely move; with a thumb on the windpipe straw, the diaphragm resists and the lungs don't fill.
- **Designed expected failure (productive failure):** leak at the cap → lungs don't move.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| lungs don't move | leak at the cap, the diaphragm edge or the lung ties | tape round the straw where it enters the cap insert; tighten the clamp ring; re-tie the lungs with a rubber band |
| lungs pop off the Y connector | rubber band loose | wrap the band twice on the moulded groove |
| diaphragm tears | film pulled too hard | use two layers of cling film; pull gently, 2–3 cm only |
| only one lung moves | one pouch stuck to the bottle | shake gently so both hang free |
| bottle edge sharp | cut edge rough | the adult covers the cut edge with the printed clamp ring and tape before the session |

## 7. Time
- **Printing:** ≈ 1.6 h (cap insert 0.2 h, Y bronchi connector 0.3 h, diaphragm clamp ring 0.7 h, pull tab 0.2 h, side-vent plug 0.2 h). Under the 4 h cap.
- **Family session:** 6–8: 35 min; 9–12: 45 min.
- **Adult prep:** 10 min: cut the bottom off a 500 ml plastic bottle and drill/poke a 6 mm side vent with the scissors' point (adult only); cover the cut edge with tape.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| cap insert | push-in plug for the bottle neck with a straw bore (the windpipe) | Ø 30 × 20 | PLA | straw bore S/M/L by straw ladder #3/#4/#5 + tape shim (adjustable) |
| Y bronchi connector | Y piece: one inlet from the straw, two lung spigots with rubber-band grooves | 50 × 40 × 15 | PLA | inlet bore by straw ladder |
| diaphragm clamp ring | ring that clamps a double cling-film sheet over the cut bottle bottom and hides the sharp edge | Ø 75 × 15 | PLA | wedge clamp for bottles Ø 62–70 (adjustable) |
| pull tab | Ø 35 disc with a handle, taped to the middle of the diaphragm | Ø 35 × 20 | PLA | — |
| side-vent plug | plug on a tether that closes the 6 mm side vent (9–12 leaky-chest test) | 40 × 15 × 10 (tethered) | PLA | — |

All parts print without supports. Walls ≥ 1.6 mm on the clamp ring.

**Home kit:** a 500 ml smooth plastic bottle with its cap; 1 straw; cling film (lungs: two pouches about 10 × 10 cm, gathered; diaphragm: a double sheet); 3 rubber bands; tape; scissors for the adult; clock or timer.

**Top-up:** none (the source's balloons are replaced by cling film, so the model is safe for 6–8; the pushpin is not used).

## 9. Safety notes (feeds the Grown-up check)
- **Balloons (rule 17, F8):** none in either band; cling film only.
- **Tools (F14):** the adult cuts the bottle and makes the side vent; the cut edge is covered by the clamp ring and tape before children handle it.
- **Pressure (rule 20, F12):** the model is never pressurised: pulling the diaphragm only lowers the pressure gently, and the windpipe stays open to the room. Nobody blows into the straw (hygiene) and nobody puts the straw in their mouth.
- **Cling film:** keep away from faces; never over nose or mouth; younger children in the house must not play with cling film (suffocation risk).
- **Small parts (rule 21, F13):** the side-vent plug is tethered to the bottle; all other parts are ≥ 30 mm. Rubber bands put away after.
- **Food contact (F18):** no mouth contact with the straw or any part.
- **Magnets, heat, chemicals, water, batteries, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts and tapes the bottle; checks the seals; asks "where does the air come in?"
- **What the child does:** assembles lungs and diaphragm, pulls and pushes, tests conditions, counts own breaths.
- **Clean-up:** cling film in the bin; bottle recycled or kept as the model.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — the human body (breathing), air and its pressure; models.
- **NGSS (K–6 practices):** developing and using models (and their limits); constructing explanations. Content pointer: 4-LS1-1 (internal structures support function), 5-PS1-1 (air is matter that takes up space).

## 11. Licence provenance
- Source candidate CAND-316: KiwiCo DIY "Lung model" (https://www.kiwico.com/diy/stem/anatomy-biology/lung-model), licence not stated; ANU "How to make a lung model" (https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lung-model), licence not stated.
- **Redesign from concept: no geometry, text or images copied.** The bottle lung model is a long-standing public classroom model; the cap insert, Y connector, clamp ring, pull tab and vent plug are original. No brand name appears in the title or child-facing text.
