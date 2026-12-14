---
exp_id: MS+5
code: MS+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Tall Is the Courtyard Tree?"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [9-12]
difficulty: 1
session_minutes: {9-12: 50}
print_hours: 2.6
filament_grams: 56
source_candidates: [CAND-476]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+5 — How Tall Is the Courtyard Tree?

*Do this one when it is dry and mild enough to spend half an hour outdoors in the courtyard, a park or a garden.*

## 1. Concept
A hanging weight always points straight down, so a quarter-circle scale with a plumb line can read how steeply we look up at a treetop; at 45° the tree's height above our eyes equals our distance from it.
- **6–8:** not a target band (see §2).
- **9–12:** The plumb line gives a true vertical, so the angle between the sighting straw and level can be read off the scale. Walk until the top is at 45°: the sight line, the ground and the tree make a right-angled triangle with two equal sides, so height = distance to the trunk + eye height. For other angles, multiply the distance by the number in the angle table (30° → 0.58, 60° → 1.73) and add eye height.

Science note (judge M): the plumb line works because gravity pulls the bob straight down. The method needs flat ground and the treetop roughly above the trunk; leaning trees and slopes give errors, and the booklet says so. The angle table values are tangents, but the word is optional for 9–12; the 45° method needs no table.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may hold the end of the knotted string at the trunk, say "stop!" when the bob string hangs still, and play "look up at 45°" with an arm | builds the clinometer, measures eye height, checks the method on a door frame, then measures a tree (45° method) and a second tall thing at another angle |
| reading | — | reads alone |
| steps the child does | — | clip the straw in; hang the bob; check that level sighting reads 0; measure eye height; check target: door frame at 45°; then the tree: walk back, stop, sight, read; adjust until 45°; measure the distance with the knotted string; table: target · angle · distance m · eye height m · height m · check |
| prediction form | — | sentence + reason: "The tree is about __ m tall (about __ floors of the building), because…" |
| why-it-works | — | Claim–Evidence–Reasoning: the door-frame check and the tree result, with the 45° triangle sketch |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (estimate the height in floors and metres), Try It (measure), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the table and the triangle sketch. Introduced in MC-1.
- **Productive failure:** the door-frame check first: without adding eye height, the door comes out about 1.3 m shorter than the tape says. The fix (add eye height) is found before the tree is measured.
- **Dialogic prompts:** "Where does the triangle start, at your feet or your eyes?", "Why does the string always hang the same way?", "What if the ground slopes?"
- **Guided discovery:** the 45° method is pictured; the other-angle method is "use the table".
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1 (branch station): estimate first, then measure; check the zero (here: level sighting must read 0) and check against something known (here: a door frame measured with the ruler).
- **Prerequisites for an optional entry:** MS-1 done, nothing else. A straw size from the Week 1 straw ladder (fit coupon) sets the S/M/L clips; if the coupon was skipped, print M and use the tape shim. Recap in the booklet: "Guess, then measure, and check your zero first." Difficulty 1: the 45° method needs only sighting, walking and the ruler-and-string measure; the angle table is an extra.
- **Parts made here for later:** none.

## 5. Episode premise
The big plane tree in the courtyard needs a trim, and the gardener asks whether her 6-metre ladder is tall enough. Nobody can climb up to measure. The children print a quarter-circle clinometer and measure the tree from the ground. Full premise: `content/MS+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** level sighting reads 0°. The door-frame check (adult-measured ≈ 2.0–2.1 m) comes out within about 10 cm once eye height is added. A courtyard tree of 8–12 m is measured within about ±0.5 m by two different children (each with their own eye height and distance).
- **Designed expected failure (productive failure):** Mira measures the door frame and gets 0.8 m; the tape says 2.1 m. The missing 1.3 m is her eye height. Adding it makes the method work.

| symptom | cause | recovery |
|---|---|---|
| Result about 1.3 m too short | Eye height forgotten | Measure eye height (ground to eye) and add it; it is a row in the table |
| Reading jumps around | Bob still swinging, or reading while walking | Stop, sight, wait until the string is still, then press the string against the scale with a thumb (string-lock notch) and read |
| Level sighting doesn't read 0 | Straw not seated in the clips, or string snagging on the plate | Push the straw fully into both clips; let the string hang free in front of the plate |
| Two children get very different heights | Ground slopes, or the treetop is not above the trunk | Choose flat ground; measure from two sides and average; note it as a limitation |
| Can't see the top through the straw | Straw too narrow or bent | Use a wider straw (L clip) or a rolled paper tube in the same clips |
| Distance measure wrong | Knotted string not straight / knots in wrong places | Pull the string tight along the ground; re-check one metre between knots with the ruler |

## 7. Time
- **Printing:** ≈ 2.6 h (estimate).
- **Family session:** 9–12: 50 min (≤ 60), including the door check indoors and the tree outdoors.
- **Adult prep:** 15 min: tie the bob to 25 cm of string through the corner hole; knot a 15 m string every metre (with the child, using the ruler, optional); choose a tree on flat ground away from roads; measure a door frame with the ruler (stepping on nothing higher than a sturdy chair, adult only).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Quadrant | quarter-circle plate, radius 110, raised degree ticks every 5° and labels every 15° (0 at level sighting), a raised 45° bar (tactile), string-lock notch, corner pivot hole, finger grip | 115 × 115 × 6 | PLA | — |
| Straw clips ×2 | snap onto the straight edge and hold a drinking straw as the sight line | 34 × 18 × 14 | PLA | S/M/L straw bore from the Week 1 straw ladder (location fit, one ladder step apart); bought object: drinking straw 5–8 mm by brand (`print/fit_coupon/print_notes.md`); tape shim as the adjustable feature |
| Plumb bob | cone with a rounded tip and a string hole | Ø 30 × 36 | PLA, 100 % infill (≈ 12 g) | — |
| Angle-table card holder | clip-on tab printed with the 15°…75° multipliers (raised numbers) | 60 × 40 × 3 | PLA | — |

**Home kit:** drinking straw ×1; string ≈ 16 m (25 cm for the bob, 15 m knotted every metre); ruler ×1; pencil and paper; a clipboard or a piece of card to write on outdoors.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards. Printing adult-only, ventilated; children away from the printer.
- **Eyes and the sun:** never look at the sun, through the straw or without it. Sight only treetops, roofs and door frames, with the sun behind or beside you; on a bright day the adult checks where the sun is before each sighting.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, swinging parts):** all parts ≥ 30 mm (bob Ø 30, clips 34 mm). The bob is light (≈ 12 g), blunt, and on a short string tied by the adult; it is not swung. No sharp tools: the adult cuts string.
- **Outdoors:** the adult chooses flat ground away from roads, water and cycle paths. Rule: "stop, then sight": the child never walks while looking up; to step back, the child lowers the clinometer, looks behind, then steps. The adult stays beside the child.
- **Water, launched or rotating parts:** none.
- **Rule 22 (Grown-up check):** hazards: looking at the sun; tripping while looking up; traffic near the site; strangulation risk for toddlers from long string (keep the knotted string wound on a card). Adult: chooses the site, ties the bob, measures the door, checks sun position, asks "where does the triangle start?". Child: builds, sights, measures, calculates, explains. Clean-up: wind the string on its card; store the bob attached to the quadrant.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica (spazio e figure): "riconoscere … angoli", "misurare … angoli"; triangoli e loro proprietà; "utilizzare … strumenti di misura"; stime. Scienze: la verticale e la forza di gravità (filo a piombo).
- **NGSS:** developing and using models (the triangle); planning and carrying out investigations; using mathematics (equal sides at 45°, multipliers); constructing explanations; arguing from evidence (door-frame check).

## 11. Licence provenance
- CAND-476: NRICH "Making Maths" clinometer, https://nrich.maths.org/5382; RGS fieldwork clinometer, https://www.rgs.org/schools/resources-for-schools/make-your-own-fieldwork-equipment-clinometer/; K20 lesson, https://learn.k20center.ou.edu/lesson/537 — licences not stated / not verified; treated as not allowed and read for understanding only.
- The plumb-line clinometer and the 45° method are public, classical surveying techniques.
- **Redesign from concept: no geometry, text or images copied.** No protractor is needed: the scale, clips, bob and table tab are original printed parts. No brand or organisation name in the title or child-facing text.
