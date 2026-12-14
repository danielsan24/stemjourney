---
exp_id: MA+5
code: MA+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Oval-Drawing Machine"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 50}
print_hours: 1.3
filament_grams: 39
mass_model: corrected
source_candidates: [CAND-143]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MA+5 — The Oval-Drawing Machine

## 1. Concept
When the two ends of a rod slide along two crossed straight grooves, a pen fixed on the rod beyond them draws an ellipse, while a pen at the rod's middle draws a circle.
- **6–8:** not a target band (see §2).
- **9–12:** Slider A runs in the left–right groove and slider B in the up–down groove, a fixed distance apart. A pen on the rod draws an ellipse whose half-width equals the pen's distance to B and whose half-height equals its distance to A; the midpoint between the sliders is always the same distance from the crossing point, so it draws a circle of radius half the slider spacing (the "sliding ladder").

Science note (judge M): this is geometry, not a force effect. The statements are exact for the ideal mechanism; printed slack (about 0.4 mm) makes the drawn curve slightly thick, not a different shape. The text calls the curve an "ellipse (a stretched circle)", not an "egg" (an egg is not symmetric).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling may push the arm round slowly while the older child holds the groove cross, and pick "circle / oval / square" pictures | assembles sliders, arm and pen; draws ellipses from four pen holes; measures half-width and half-height; predicts and tests the midpoint hole |
| reading | — | reads alone |
| steps the child does | — | slide A and B into the grooves; drop the arm onto the pegs (A in hole "30"); clip the pencil collar into pen hole "60"; tape the four card squares on the quadrants and a paper square on each; push the arm round once; measure; repeat with holes 40 and 50; then the midpoint hole "15"; table: pen hole · distance to A · distance to B · measured half-height · measured half-width |
| prediction form | — | sentence + reason: "The pen in hole 60 will draw a __, about __ mm wide, because…"; then "The middle hole will draw a __" |
| why-it-works | — | Claim–Evidence–Reasoning from the table: the half-width always matches the distance to B, the half-height the distance to A |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (shape and size), Try It (draw and measure), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the measurement table. Introduced in MC-1.
- **Productive failure:** most children predict the midpoint will draw "a smaller oval" or "a straight line"; it draws a circle. The prediction is compared in the Story Return.
- **Dialogic prompts:** "Where is slider A when the pen is at the top?", "Which distance matches the width?", "What would happen if the sliders were further apart?"
- **Guided discovery:** the first ellipse is fully pictured; finding which distance gives which size is left to the table (fading, late Arc 1).
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MA-1 (branch station): following the path of a moving point (the bobbing centre of the rounded triangle drew a wave on card); MC-1: holes on an arm at known distances (crank holes); MS-1: estimate then measure.
- **Prerequisites for an optional entry:** MA-1 done. Needed from it: the idea that a point on a moving part draws a path, and the pencil hub-insert size the family chose (S/M/L 7.6 / 8.1 / 8.6 mm), reused here for the pencil collar. Recap in the booklet: "In the rollers episode, the wheel's middle drew a wave. Today a point on a sliding rod draws a shape."
- **Parts made here for later:** none.

## 5. Episode premise
The neighbour who paints the shop signs on Spindle Street has lost her oval stencil, and the new nameplate for the building needs a neat oval border. Freehand ovals come out lopsided. In the Hum Room the children build a machine with two crossed grooves that draws the oval for them. Full premise: `content/MA+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with A at hole 30 (slider spacing 30 mm): pen hole 40 → ellipse about 80 × 20 mm; hole 50 → about 100 × 40 mm; hole 60 → about 120 × 60 mm (whole width 2 × distance to B, whole height 2 × distance to A). The midpoint hole 15 draws a circle about 30 mm across. Moving A to hole 45 makes the ellipses less flat.
- **Designed expected failure (productive failure):** the midpoint. Children predict an oval or a line; it draws a circle every time.

| symptom | cause | recovery |
|---|---|---|
| Arm jams at one point of the turn | A slider reaching the end of its groove (pen hole too far for the chosen spacing) or a slider rubbing | Use the holes marked for this spacing (labels on the arm); add one turn of tape to the slider sides only if it rattles, never if it rubs |
| Drawn curve is wobbly or doubled | Pencil loose in its collar, or pressing too hard so the arm lifts | Swap to the collar size that matches the pencil (S/M/L) or add a tape shim; let the pencil's own weight draw |
| Pencil skips at the grooves | Card and paper squares don't reach the groove edges | Tape the squares right up to the groove lips; the gap is only 8 mm, so the curve can be joined by eye |
| Sliders slide out of a groove end | Grooves are open at the ends for assembly | Only lift the arm off after the drawing; while the arm is on, it keeps each slider at least 15 mm from the groove end (most travel 45 + 15 mm of a 75 mm half-groove) |
| Measured sizes are 2–3 mm off | Measuring to the outside of a thick line | Measure to the middle of the line; repeat once |

## 7. Time
- **Printing:** ≈ 1.3 h, 39 g on the corrected mass model (Q-009); the pre-Q-009 plan (62 g, 3.3 h) re-estimates to 77.5 g, 4.03 h. Re-planned in the shrink pass (§8). Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - groove cross (×1): two crossed 150 × 19.2 × 5.6 rails with the dovetail grooves, four 3 mm diagonal ribs to corner pads; volume ≈ 24.6 cm³, area ≈ 221 cm² → 24.8 g, 0.69 h
  - arm (×1): 84 × 18 × 4 with 5 pen holes and 3 peg holes; volume ≈ 3.4 cm³ → 4.2 g, 0.12 h
  - sliders (×2): 30 mm dovetail runners with a 6 mm snap peg → 2 × 2.5 g = 5.0 g, 0.14 h
  - pencil collar (×1): Ø 20 flange, Ø 14 tube 32 mm tall, 12 mm snap spigot; volume ≈ 3.6 cm³ → 4.4 g, 0.12 h
  - one plate 0.15 h. Total 38.4 g, 1.23 h (rounded to 39 g, 1.3 h); walls ≥ 1.6 mm on the rails and groove flanks.
- **Family session:** 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: check sliders run freely, cut four 66 × 66 mm squares of thin card (cereal box) and four 66 × 66 mm paper squares, sharpen one pencil.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm it when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Groove cross | two crossed rails with dovetail grooves (8 mm wide at the top, 4 mm deep, 45° flanks); four diagonal ribs to corner pads (tape the pads to the table); rails, ribs and pads are flush on top, so four card squares taped on make the drawing floor | 150 × 150 × 5.6 | PLA (load-bearing) | groove width +0.40 sliding fit; tape on the slider sides is the adjustable feature |
| Sliders ×2 | dovetail runners with an integral 6 mm snap peg | 30 × 12 × 14 | PLA | — |
| Arm | flat bar with labelled holes: peg holes B at 0 and A at 30 or 45; 12 mm pen holes 15 (middle), 40, 50, 60, 70 | 84 × 18 × 4 | PLA | peg holes 6.45 (free rotation) |
| Pencil collar | snaps into any pen hole and holds a pencil upright; the Ø 20 flange clears the peg heads when it sits in the middle hole 15 | Ø 20 × 32 | PLA | S/M/L bore for the family's pencil: 7.6 / 8.1 / 8.6 mm (same as MA-1 hub inserts); slot + tape shim as the adjustable feature |

Episode total: **≈ 39 g, ≈ 1.3 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 77.5 g, 4.03 h → 39 g, 1.3 h (target met). Tried and kept: the 150 × 150 × 10 lattice plate → a 5.6 mm groove cross with diagonal ribs, the drawing floor made of four card squares taped on top; the gates dropped (with the arm on, the sliders cannot reach the groove ends, and they are 30 mm long, not small parts); the arm 150 → 84 mm (the last hole is 70). Design fixes from the fresh look: a Ø 30 collar in the middle hole 15 would have hit the peg heads at 0 and 30, so the flange is now Ø 20 and the collar 32 mm tall (still ≥ 30 mm); a 14 mm arm could not hold the collar's 12 mm pen holes, so it is 18 mm wide. Tried and rejected: drawing on paper under a thin cross (the 20 mm rails would hide the ends of each oval, where the half-width is measured; the 8 mm grooves hide almost nothing).

**Home kit:** paper ×1 sheet (four 66 × 66 mm squares), thin card (four 66 × 66 mm squares, cereal box), tape, pencil ×1, ruler ×1, pencil and paper for the table.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards. Printing adult-only, ventilated; children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, moving parts):** every part is ≥ 30 mm, and the sliders stay in the grooves while the arm is on. Hand-moved only, slowly; a finger can be pinched between arm and plate at the crossing: push the arm by its end. The pencil point faces down, away from faces; the adult sharpens it. Paper squares are cut by the adult (or by the child with child-safe scissors, adult present).
- **Water, launched parts:** none.
- **Rule 22 (Grown-up check):** hazards: pinch at the crossing; pencil point; small-part caution for under-3s (keep the sliders and collar in the bag). Adult: cuts paper, checks free running, asks "which distance matches the width?". Child: assembles, draws, measures, explains. Clean-up: lift off the arm, slide out the sliders, store all 5 parts in a bag.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica (spazio e figure): "riconoscere, denominare e descrivere figure geometriche", "utilizzare strumenti per il disegno geometrico (riga, compasso…)"; misurare lunghezze. Tecnologia: usare e descrivere semplici meccanismi.
- **NGSS:** developing and using models (a mechanism as a model of a shape); using mathematics (half-width = distance); analysing and interpreting data (table); constructing explanations (CER).

## 11. Licence provenance
- CAND-143 (seed SEED-143): "Educational Gear Examples 3 – lantern" collection, multiple-trammel mechanism, https://www.printables.com/model/1451958-educational-gear-examples-3-lantern — licence not verified in the research (seed source); treated as not allowed.
- The trammel (ellipsograph) is a classical geometric construction, public knowledge.
- **Redesign from concept: no geometry, text or images copied.** Groove cross, sliders, arm and collar are original; this is a single trammel, not the source's multiple-trammel gear.
