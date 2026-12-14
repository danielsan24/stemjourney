---
exp_id: DY+5
code: DY+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Ice Cube Race"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 55}
print_hours: 2.2
filament_grams: 71
mass_model: corrected
source_candidates: [CAND-076]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# DY+5 — The Ice Cube Race

## 1. Concept
Heat flows from the warm room into the ice, and walls that trap still air slow that flow down, so the ice in an air-walled box melts slowest; a box does not "make cold", it slows the warmth getting in.
- **6–8:** the room's warmth sneaks in and melts the ice; a box with thick, air-filled walls keeps the warmth out longest, so its ice wins the race.
- **9–12:** heat moves from warmer to colder things. Plastic and still air conduct heat poorly; air trapped in small pockets (the printed infill) can't move around and carry heat, so a thick wall full of small air pockets is a good insulator. We measure the meltwater after 30 minutes to compare walls fairly. Wrapping the ice in a "warm" paper-towel blanket also slows melting, which shows insulation works both ways.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts one ice cube in each box with a spoon, closes the lids, checks every 10 minutes, pours meltwater into the syringes and lines them up | weighs each cube first (kitchen scale); runs pot A, 3 boxes and an open control; measures meltwater in ml at 30 min; plans the blanket test |
| reading | read-aloud by the adult | reads alone |
| steps the child does | thin pot A, air-pocket box C, open control + the "blanket" cube | thin pot A + 3 boxes (solid-ish dense, air-pocket, double-wall) + control + blanket; ml table |
| prediction form | pick a picture: which cube is biggest at the end; and "will the paper-towel blanket melt it faster?" | ranking with a reason; a sentence on the blanket |
| why-it-works | contrast picture: thin wall (warmth arrows pour in) vs air-pocket wall (arrows stopped) + ≤ 2 sentences | Claim–Evidence–Reasoning with their ml table |

## 3. Pedagogical devices used
- **POE:** rank the boxes and predict the blanket → wait → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the meltwater table.
- **Productive failure:** Teo wraps one cube in a paper-towel "blanket" expecting it to melt faster, "because blankets are warm". It melts more slowly. The failure fixes the misconception that insulation makes heat (introduced MS-1).
- **Dialogic prompts:** "Where does the warmth come from?", "What is inside the thick wall?", "Does your coat make heat, or keep it?"
- **Guided-discovery fading:** the 9–12 fair-test plan (same cube size, same place, same time) is written by the child.

## 4. Builds on
- **Earlier episodes:** DY-1 (fair test: change one thing, keep the rest the same); MS-2 (measuring water volume with a syringe, if done); MS-1 (weighing).
- **Prerequisites for an optional entry:** DY-1 done. Skills: reading a syringe scale (recapped in one box), "change one thing".

## 5. Episode premise
On a hot afternoon, the courtyard picnic's ice melts in minutes, and Pia wants to print the best "cold box". Teo is sure a blanket would melt the ice faster. The children race identical ice cubes in printed boxes whose walls differ only inside. Side-quest off Straw Rocket Range (fair testing in the courtyard). Full premise: `content/DY+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** after 30 minutes at room temperature, the open control melts most, the thin-walled pot next; the boxes with thick walls full of small air pockets (the gyroid-infill box and the double-wall box) melt least; the dense box (thick wall, more plastic) usually sits between, since plastic conducts heat better than still air. The paper-towel "blanket" cube melts less than a bare cube. Exact ml depend on the room.
- **Designed expected failure (productive failure):** the blanket prediction ("melts faster") fails.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| all boxes give nearly the same meltwater | cubes of different sizes; too short a wait | weigh cubes and pick matched ones (within 2 g); wait the full 30 min |
| one box always wins wherever it is | boxes in sun or near a radiator | line them up on one shelf, out of the sun, same distance from heaters |
| meltwater spills out | lid not seated; box tipped | close lids by the moulded tab; carry the tray, not the boxes |
| water left in the box when pouring | droplets cling to the walls | tip into the jug and suck up with the syringe, then read |
| control melts on the table edge | water runs off | use a saucer for the control cube |

## 7. Time
- **Printing:** ≈ 2.2 h, 71 g on the corrected mass model (Q-009), one plate. The pre-Q-009 plan (66 g, 3.2 h) was costed at 82.5 g, 3.9 h with the generic 20 % infill; with each box's real infill (35 %, 10 %, 0 %) the four 46 mm boxes come to about 125 g. Two changes: the thin box A becomes a yoghurt pot with a cling-film lid (the thin-wall reference); the three thick boxes shrink to a 30 × 30 × 28 cavity (one cube up to 28 mm) with 5 mm walls, floor and lid. B, C and D keep the same outside size and differ only inside the wall, so the fair comparison is unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), PLA 1.24 g/cm³, 8 mm³/s, with the box's own infill):
  - box B "dense" + lid (×1): 40 × 40 × 33 box, 40 × 40 × 5 plug lid, 35 % grid; volume ≈ 36.3 cm³, area ≈ 177 cm² → 27.9 g, 0.78 h
  - box C "air pockets" + lid (×1): the same at 10 % gyroid → 21.3 g, 0.60 h
  - box D "double wall" + lid (×1): two 1.2 mm skins with a closed 2.6 mm gap (0 % infill; skins counted as 48 % of the wall) → 21.6 g, 0.61 h
  - plate overhead (1 plate) 0.15 h. Total 70.8 g, 2.13 h (rounded to 71 g, 2.2 h).
- **Shrink pass:** 82.5 g, 3.9 h → 71 g, 2.2 h (target met, close to the line). Tried: yoghurt pot for the thin box, smaller cavity, 5 mm walls instead of 6, lids kept. Not lower: B, C and D must stay three printed boxes with thick walls and lids of the same wall type (the walls are the experiment), and B's 35 % infill is what makes it "dense"; thinner walls would shrink the differences the child measures.
- **Family session:** 6–8: 40 min (30-minute wait used for drawing the predicted picture and a story read); 9–12: 55 min.
- **Adult prep:** freeze one tray of ice cubes the night before (cubes must fit a 30 mm cavity, 28 mm or less); 5 min to write "A" on a yoghurt pot, set out the tray, cling film and syringes.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built (the model's 20 % infill does not apply to these boxes: check with each box's own infill), then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| box B "dense" | 5 mm walls printed at 35 % grid infill (more plastic, less trapped air); cavity 30 × 30 × 28 | 40 × 40 × 33 + lid | PLA | — |
| box C "air pockets" | 5 mm walls at 10 % gyroid infill (mostly trapped air in closed cells) | 40 × 40 × 33 + lid | PLA | — |
| box D "double wall" | 5 mm walls made of two 1.2 mm skins with a closed air gap (0 % infill) | 40 × 40 × 33 + lid | PLA | — |

Each box has a snap lid of the same wall type and an embossed letter (B–D) and a wall-pattern icon, so boxes are told apart without colour. All print upright, open side up; lids print flat; the double-wall gap is closed at the top by a 2.6 mm bridge. Walls ≥ 1.2 mm (not load-bearing). Infill and wall settings are recorded in `print_notes.md` because they are the experiment. Not a food container: labelled "experiment only". Pot A (thin wall) is a yoghurt pot with cling film held by a rubber band as its lid.

Episode total: **≈ 71 g, ≈ 2.2 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 5–6 ice cubes (same tray, 28 mm or less); a yoghurt pot with cling film and a rubber band (pot A); a 20 ml needle-free syringe; measuring jug; a saucer; paper towel (blanket); kitchen scale (9–12); tray; clock or timer; teaspoon.

**Top-up:** none (no heater, no thermometer: the source's heat sources are replaced by the room's own warmth melting ice).

## 9. Safety notes (feeds the Grown-up check)
- **Heat (rule 17, F3):** none; only room-temperature air and ice. No hot water, no heater, no hair-dryer.
- **Water (F16):** small amounts of meltwater on a tray; the adult supervises; spills wiped; all water poured away at the end.
- **Ice:** cubes are handled with a teaspoon; no ice is eaten or put in the mouth (it has been in experiment boxes).
- **Food contact (F18):** boxes are never used for food; the ice is not eaten.
- **Small parts (rule 21, F13):** every printed part ≥ 40 mm. Younger children in the house: ice cubes are a choking hazard for toddlers; keep them out of reach.
- **Magnets, chemicals, pressure, batteries, tools, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** freezes ice; sets the place out of the sun; asks "where does the warmth come from?"
- **What the child does:** matches cubes, fills and closes boxes, times, measures meltwater, records.
- **Clean-up:** empty and dry all boxes; pour water away.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — heat and temperature, states of matter, materials as insulators; mathematics — measure volumes, compare data.
- **NGSS (K–6 practices):** planning and carrying out investigations (fair test); analysing data; constructing explanations. Content pointer: 4-PS3-2 (energy transferred by heat); 3–5-ETS1 (design and compare solutions).

## 11. Licence provenance
- Source candidate CAND-076 (seed): "Physics kit family: Heat Transfer", from the seed catalogue (`research/seeds.jsonl`, SEED-076; kit-family title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The box set with infill as the variable is an original design; ice-melt insulation races are a common public classroom activity.
