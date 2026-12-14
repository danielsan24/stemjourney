---
exp_id: CH+3
code: CH+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Fizz Press"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.5
filament_grams: 40
source_candidates: [CAND-018]
licence_provenance: redesign-from-concept
status: prepared
---

# CH+3 — The Fizz Press

## 1. Concept
Dry baking soda and citric acid can sit together without reacting, but water lets them meet and they fizz out a gas; pressing the powder into a harder tablet lets water in more slowly, so it fizzes for longer.
- **6–8:** the dry powder does nothing; in water it fizzes. A loose spoonful fizzes in a quick burst, a squeezed tablet fizzes slowly for a long time.
- **9–12:** citric acid (an acid) and baking soda (a base, as in the cabbage test) react only when dissolved, making carbon dioxide gas, water and a salt. Pressing packs the grains tightly, so less surface meets the water at once; the reaction is spread over a longer time. The kitchen scale under the press measures the pressing force.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | helps fill the die with the pre-mixed powder, presses with the plunger, pushes the tablet out into the ejector ring, tips a loose spoonful into one cup of water while the adult drops the tablet into the other, and watches which fizzes longer | presses tablets at three forces read on the kitchen scale (≈ 2, 5 and 8 kg); times each tablet's fizz to the last bubble; plots time vs force; tests cabbage water as the "fizz water" |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 loose spoonful + 1 tablet, side by side | 3 forces × 2 tablets + 1 loose; timing table |
| prediction form | pick a picture: loose powder or tablet fizzes longer | sentence + reason: "The hardest-pressed tablet will fizz for __ s because…" |
| why-it-works | contrast picture: loose grains all touching water at once vs packed tablet, water reaching only the outside + ≤ 2 sentences | Claim–Evidence–Reasoning with their timing chart |

## 3. Pedagogical devices used
- **POE:** predict which fizzes longest → time → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the force–time chart.
- **Productive failure:** Pia adds a drop of water "to glue it together"; the powder fizzes inside the die and the tablet crumbles into foam. Recovery: press it dry, with the pinch of cornstarch as binder (introduced MS-1).
- **Dialogic prompts:** "Why didn't the dry powder fizz?", "Where does the water touch a tablet first?"
- **Guided-discovery fading:** the press is pictured; the 9–12 force series is planned by the child.

## 4. Builds on
- **Earlier episodes:** CH-1 (acids and bases in the kitchen: baking soda is a base, citric acid an acid; cabbage water shows the change; nothing is tasted); MS-1 (reading the kitchen scale).
- **Prerequisites for an optional entry:** CH-1 done. Skill: kitchen-lab rules (exact amounts, nothing tasted). Recapped in one box.

## 5. Episode premise
Pia's grandad drops a fizzy tablet into his water every morning, and it takes ages to finish fizzing. How do they make powder into a tablet that fizzes slowly? The children print a small press and try it with kitchen powders. Side-quest off Cabbage Colour Detective. Full premise: `content/CH+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** dry powder in the die: no fizz. A loose spoonful in 100 ml of water fizzes hard and stops within about 20–40 s; a tablet pressed at ≈ 2 kg lasts longer, and one pressed at ≈ 8 kg lasts longest (often 2–3 times the loose time). In cabbage water the colour shifts as the acid and base react. Exact times vary with the powder.
- **Designed expected failure (productive failure):** water added as glue → fizz in the die.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| tablet crumbles when ejected | pressed too lightly; no binder | add the pinch of cornstarch to the mix; press to at least 3 kg on the scale |
| tablet sticks in the die | die damp or powder damp | wipe and dry the die; keep the mix in a dry, closed pot; dust the die with cornstarch |
| powder fizzes in the die | water or wet fingers | dry everything; dry hands; never add water to the die |
| times jump about | cups different; water different | same cup, 100 ml of tap water from the jug each time, drop from the same height |
| scale reading jumps | pressing unevenly | press slowly, both hands on the T-handle, until the number is reached; hold 3 s |

## 7. Time
- **Printing:** ≈ 1.5 h (die block 0.6 h, plunger with T-handle 0.5 h, ejector ring 0.2 h, dosing scoop 0.2 h). Under the 4 h cap.
- **Family session:** 6–8: 40 min; 9–12: 50 min.
- **Adult prep:** 10 min: mix the powder in a dry, lidded pot (2 level teaspoons baking soda + 1 level teaspoon citric acid + ¼ level teaspoon cornstarch); set out cups, jug and tray.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| die block | square block with a Ø 20 mm bore, a removable base plug, and a wide flat foot to stand on the kitchen scale | 60 × 60 × 35 | PLA (PETG optional for wear) | plunger fit +0.30 mm, with a wedge shim on the base plug (adjustable) |
| plunger with T-handle | Ø 19.7 mm plunger, 50 mm long, with a 90 mm T-handle for two hands | 90 × 30 × 70 | PLA | — |
| ejector ring | ring the die stands on, so the plunger pushes the tablet out through the bottom | Ø 50 × 25 | PLA | — |
| dosing scoop | level scoop holding one tablet's worth (≈ 1.5 g) | 60 × 20 × 15 | PLA | — |

All parts print without supports (the bore prints vertically; the T-handle flat). Walls ≥ 2 mm round the bore (load-bearing). Labelled "not for food or medicine".

**Home kit (named exactly):** baking soda (sodium bicarbonate), 2 level teaspoons; citric acid, 1 level teaspoon; cornstarch, ¼ level teaspoon; tap water, 100 ml per test; 3–4 clear plastic cups; measuring jug; kitchen scale; clock or phone timer; optional: red-cabbage water left from CH-1 (if freshly made the same day; otherwise skip); a tray; a dry teaspoon.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Chemicals (rule 17, F4):** only baking soda (sodium bicarbonate), citric acid and cornstarch from the kitchen kit, in the amounts above, with tap water. Citric acid powder stings eyes and cuts: the adult measures it; no rubbing eyes; hands washed after. No mixing with any cleaning product.
- **Not food, not medicine:** **the tablets are never eaten, sucked or put in drinks**, and they look like sweets or medicine, so every tablet is dropped in water during the session; none is kept. The cups' water is poured away.
- **Pressure (rule 20, F12):** the fizz happens only in open cups; nothing is ever closed or capped while fizzing.
- **Water (F16):** small cups on a tray; supervised; emptied at the end.
- **Small parts (rule 21, F13):** the tablets are 20 mm (under 30 mm) and look like sweets, so only the adult handles them: the plunger pushes each tablet out into the ejector ring, and the adult lifts it with a dry teaspoon and drops it into the water; the adult counts them. Every printed part is ≥ 50 mm. Younger children in the house: keep the powder pot and any tablet out of reach; a tablet is not a sweet.
- **Food contact (F18):** the press, scoop and cups are not used for food afterwards.
- **Magnets, heat, batteries, tools, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** mixes and doses the powder; lifts each tablet from the ejector ring and drops it into the water; counts tablets; asks "why didn't the dry powder fizz?"
- **What the child does:** fills, presses, reads the scale, ejects into the ring, tips the loose spoonful in, times, records.
- **Clean-up:** all tablets dissolved; cups emptied; parts wiped dry; hands washed.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — chemical transformations of everyday substances; acids and bases; gases; mathematics — measure time and force, graphs.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data. Content pointer: 5-PS1-4 (mixing two substances can make a new substance), 2-PS1-4.

## 11. Licence provenance
- Source candidate CAND-018 (seed): "Fizzy Tablet" kit, from the seed catalogue (`research/seeds.jsonl`, SEED-018; master-table row only, no URL; its blend is undisclosed). Licence: commercial kit, not allowed; nothing was read beyond the seed row.
- **Redesign from concept: no geometry, text or images copied.** The die, plunger, ejector and scoop are original designs; the recipe is a standard public kitchen reaction.
