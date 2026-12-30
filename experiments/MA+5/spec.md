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
session_minutes: {9-12: 40}
print_hours: 1.7
filament_grams: 40
source_candidates: [CAND-143]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+5: The Oval-Drawing Machine (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
Two sliders run in two crossed grooves. They carry an arm with a pencil, and the pencil draws an oval round the machine, in one line on one sheet of paper. Then slider A goes into another hole of the arm, 2 cm nearer to the pencil, and the child draws again.

- **Question:** Slider A moves nearer to the pencil. How will the oval change?
- **One thing changes:** the hole for slider A, 1 or 3. Slider B and the pencil stay where they are on the arm.
- **Answer:** only the height changes, from about 18 cm to about 14 cm. Both ovals are about 24 cm wide: they touch at the left and at the right.
- **Idea:** when the pencil is at the top, slider A is exactly in the middle of the cross, so half the height is the distance from peg A to the pencil. At the far left and right slider B is in the middle, so half the width is the distance from peg B to the pencil.
- **Honest wording:** this is geometry, not a force. The oval is an ellipse, not an egg. "Height" means up and down on the paper.

## 2. The numbers
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| slider A in | peg A to pencil | peg B to pencil | oval, width × height | read by a child, 9 of 10 homes (height) |
|---|---|---|---|---|
| hole 1 | 9 cm | 12.2 cm | 244 × 180 mm | 176 to 184 mm |
| hole 3 | 7 cm | 12.2 cm | 244 × 140 mm | 136 to 144 mm |
| hole 2 (go further) | 8 cm | 12.2 cm | 244 × 160 mm | 156 to 164 mm |

The change of 40 mm is 14 times a child's reading error. The two widths read within about 6 mm of each other.

**2000 simulated homes** (print size, play, pencil, a cross laid crooked or beside the folds, creeping tape, rubbing, a hand that pushes askew, the ruler, all varied at once). "Seen" = the arm turns, the widths read within 10 mm, the second oval reads at least 25 mm lower:

| arrangement | seen in |
|---|---|
| **chosen: slider A from hole 1 to hole 3, one bore for every ordinary pencil** | 99 % |
| the same, with a paper sleeve round the pencil | 100 % |
| the pencil moves along the arm instead of slider A | 0 % (both sizes shrink) |
| prepared spec, 30 mm spacing: the arm gets round at all | 26 % (the sliders touch) |

The model does not know a child's hands. The least certain part is keeping the pencil upright all the way round.

## 3. Ages
9 to 12, as in the selection record, about 40 min. A younger sibling can push the pencil round with help.
**Go further:** measure on the arm from the middle of hole 2 to the middle of the pencil's hole (8 cm). How high will that oval be? Double it, then draw it on the second sheet: about 16 cm high. What would the machine need for a circle? (Both pegs in the same place.)

## 4. Reuse of other parts: none
The prepared spec took the pencil sizes of MA-1. Checked against `experiments/MA-1/cad/ma_1.py`, lines 46 to 49: the bores are 7.7, 8.2 and 8.7 mm, not 7.6, 8.1 and 8.6, for pencils of 7.0 to 8.5 mm. Only the 8.7 mm bore is used, so the family does not choose a size.

## 5. Steps (pages 4-5)
1. **Paper:** fold a sheet in half left to right, then bottom to top. Open it, long side towards you. Tape its corners to the table.
2. **Cross** in the middle, letters A left and right, a fold in each of the four notches. Tape its four thin corners to the paper, strips 4 cm long.
3. **Sliders**, pegs up: one in groove B, in the middle; one in groove A, its peg about 3 cm further right (32 mm in the CAD).
4. **Pencil holder** on the fold at the right, slanted corners away from the cross. **Arm**, letters up, over the holder, then hole B and hole 1 onto the pegs.
5. **First oval:** pencil in, point down. Hold it upright just above the holder, fingertips on the tube. Push slowly round, once. Stop and change hands at any time.
6. **Guess:** slider A goes 2 cm nearer to the pencil. How will the oval change?
7. **Pencil out, arm straight up and off.** Slide slider A 2 cm outwards. Arm on again, hole 3 on its peg.
8. **Second oval**, in another colour if there is one.
9. **Measure:** pencil out, machine off, tape off slowly. Measure both ovals along the folds, width and height, and write down four numbers.

**It comes apart again:** everything lifts straight up; nothing clicks.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| the arm will not go down over the pencil holder | holder the wrong way round | slanted corners away from the cross |
| the arm will not drop onto the pegs | a slider sits beside its hole | do not press: lift the arm off, move the slider a little, lower the arm again |
| the arm sticks | a string in a groove | do not force it: pencil out, arm off; pick out strings; run a slider along each groove |
| the pencil runs off the paper | paper or cross turned | long side and groove A lie left to right; hole B on the slider in groove B |
| the cross moves, or the line misses its start by more than half a centimetre | tape loose | back on the folds, tape down again, draw once more |
| the line is faint or has gaps | the pencil does not slide down | press it down a little as you go |
| the line wobbles | thin pencil | paper sleeve: tear off a strip 4 cm wide and roll it round the pencil, just above its sharpened part, until it only just slides |
| the pencil holder tips | pushed too high up | pencil upright, fingertips on the tube |
| the pencil does not go in | too thick | take an ordinary pencil |

## 7. Time
- **Printing:** 1 plate, about 1.7 h, about 40 g (slicer estimate: 39.5 g, 1.71 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 10 min, with one build the day before. **Session:** 40 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| cross ×1 | 120 × 120 × 8 | two crossed grooves marked A and B; four thin corners for the tape |
| slider ×2 | 31 × 8 × 16 | block with a peg; both are the same |
| arm ×1 | 147 × 22 × 4 | holes B, 1, 2, 3 and one for the pencil holder |
| pencil holder ×1 (file `holder`) | 20 × 31 × 44 | stands on the paper and keeps the pencil upright |

**Needed, from home:** 3 sheets of paper, A4 or Letter (one is for the grown-up's trial); 1 ordinary pencil, 10 to 18 cm long, sharpened (7.0 to 8.5 mm across: a thick one does not fit); sticky tape; a ruler of 30 cm; a firm, flat table with 60 x 60 cm free.
**Nice to have:** a coloured pencil as thick as an ordinary one, for the second oval.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no paper cutting; no water, magnet, heat, spinning or launched part. The arm is moved only by hand, with about 1 N. No loose part is under 30 mm.
- **Eyes and point:** the pencil stands upright, so nobody bends their face over it. Point down; the pencil comes out before anyone touches arm or sliders. The grown-up sharpens it beforehand and puts the sharpener away.
- **Pinch:** arm, sliders and cross can pinch a finger. One hand on the pencil and the tube, the other hand and long hair away, slowly.
- **Broken parts:** a snapped peg is a small part, about 8 mm long: into the bin at once. Nobody leans on the arm.
- **Small children:** sliders, other parts and broken bits out of reach of children under 3.

## 10. Curriculum
- NGSS practices: developing and using models; using mathematics; analysing data. Indicazioni Nazionali: Matematica (describe and draw figures, measure lengths), Tecnologia (use and describe a simple mechanism).

## 11. Licence provenance
CAND-143 (SEED-143): "Multiple-Trammel Gear Mechanism", title only, no source page (`research/candidates.jsonl`); no licence known, so treated as not allowed. The trammel is a classical geometric construction, public knowledge. Redesign from concept: no geometry, text or picture copied; no outside number was used for the CAD.

## 12. Needs a human
No part has been printed. Still to try on a bench: a full turn by a child of 9, the holder flat on the paper, the tape through two ovals, the wobble of a thin pencil and the paper sleeve. The grown-up's trial the day before is the check in each home.

## 13. Changes from the prepared spec
- **The machine now draws round itself on one sheet.** Before, the oval crossed the grooves on four paper squares taped to four card squares, all cut by hand. No gap in the line now, and nothing to cut.
- **The 30 mm spacing is gone** (the sliders hit each other) and so are the overlapping pen holes. The pencil has one place; slider A has three, 10 mm apart.
- **New question:** slider A nearer to the pencil, instead of four pen holes and a circle at the midpoint. One change, one clear answer. The circle is now a thinking question.
- **Sliders are plain blocks that drop in from above**, not dovetails pushed in from the ends: no overhang, no snap.
- **The pencil holder stands on the paper**, so the long arm lies level. It fits the arm one way only.
- **One pencil bore, not S, M and L.**
- **Print:** 39 g and 1.3 h planned, now 40 g and 1.7 h (slicer). The story sections went out.
