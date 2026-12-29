---
exp_id: EM+5
code: EM+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Charge You Can Carry"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 45}
print_hours: 2.4
filament_grams: 38.7
source_candidates: [CAND-325]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+5: Charge You Can Carry (activity card)

English only, six pages (`pages.json`). The words to print are in `contract.json`.

## 1. What the card does
The grown-up tapes a flat sheet, cut from a plastic bottle, on a printed frame: the pad. The child wraps a printed plate in foil and hangs a strip of thin paper from the table edge. The pad is rubbed once. The plate goes on the pad and off again, held by its knob, and is brought near the strip.

- **Question:** Just lift the plate, or touch it first? Which way carries charge away?
- **Result:** just lifted, the plate leaves the strip hanging. Touched on the pad, finger away, then lifted, it makes the strip swing over. It works again and again from one rubbing.
- **Idea:** the − on the sheet pushes − in the foil to the top; too much + is left at the underside. The finger is a bridge: − flows from the foil into the child. Lifted, the plate has too much +.
- **One thing to change:** a finger touches the foil on the pad, or not.
- **9–12, go further:** without rubbing again, how many charged lifts does one rubbing give? Count to 10, then stop. In the model 10 or more in about 13 of 20 homes.

Ages 9–12 only. A younger child can watch the strip and call out when it moves.

## 2. Steps (pages 4 and 5)
Before (grown-up): cut, rinse, dry and tape the sheet; do both tests once the day before.
1. Put the plate on the foil square. Fold the foil up over the edge and press it down on top, corners flat and off the stem. Stroke the underside smooth.
2. Pull the layers of toilet paper apart. Use one. Cut a strip 1 cm × 12 cm. Tape the top 2 cm to the table edge; 10 cm hang free, an arm's length from the pad.
3. Rub the pad hard with dry paper towel, 30 strokes. Then fingers off the sheet.
4. Guess first.
5. **Just lift:** empty the plate (touch the foil in the air), plate on the pad, lift straight up by the knob, bring its edge to the bottom of the strip, stop two fingers away, count to five. Tick.
6. Empty the plate: touch the foil in the air.
7. **Touch, then lift:** plate on the pad, one finger on the foil, finger away, lift, to the strip, count to five. Tick.
8. Do both two more times without rubbing again between tries; empty the plate before each one.

**Hands:** one hand on the knob, one finger of the other for the touch; while rubbing, one hand holds the frame by its edge. Nothing needs a third hand; two people can share the jobs.

## 3. How sure is the effect (`model.py`, `expected.md`)
4000 simulated homes per row; charge on the pad, humidity, foil gap, paper, distance, a missed touch and soap on the sheet all vary at once. "Clear": in three rounds each, the strip swings over at least twice after a touch, and at least two times more often than without one.

| arrangement | first go | after the help rows |
|---|---|---|
| **this card** | **85 %** | **99 %** |
| prepared design: a foil flag on the plate's rim | 4 % | 10 % |
| two paper strips on a foil-covered stem | 55 % | 85 % |
| the sheet taped flat on the table, no frame | 41 % | 90 % |
| a loose, curled sheet on the table | 2 % | 86 % |
| the strip not split, both layers | 74 % | 99 % |
| a plate of 60 mm / 90 mm | 75 % / 88 % | 99 % / 99 % |
| this card on a damp day (60 to 75 %) | 32 % | 66 % |

- Without a touch the strip stays still in 99 % of homes (0 or 1 of 3 tries).
- After a touch the strip swings over from 2 to 6 cm (5th to 95th percentile; 6 cm is the model's limit); without one from about 1 cm at most.
- The frame earns its place: with the sheet on the table, most of its pull goes into the table instead of the foil.
- Charge on a hand-rubbed bottle sheet is the largest unknown (assumed 1.6 to 12.6 µC/m²). Everything is modelled, not bench-tested.

## 4. If it doesn't work
Eight rows in `contract.json`: six on page 6 (`failure_rows`), two beside the steps they belong to (`failure_rows_on_page_4`). The three that matter: more strokes or a woollen sock and one finger nearer; wipe the sheet with water and dry it; touch the foil on the pad and take the finger away before the lift.

## 5. Time
Print 2.4 h (slicer estimate). Grown-up: 20 minutes in the days before (cut, rinse, dry, tape), 10 minutes for the trial. Session 45 minutes: wrap 8, strip 5, rub 3, guess 2, six rounds 10, what did you see 5, go further 7, tidy up 5. Estimates.

## 6. Reuse
No Core part is reused. The card needs nothing from EM-1 (station 21).

## 7. Printing
Two parts, one plate on a 220 mm bed, two on a 180 mm bed. OrcaSlicer, stock profile: **38.7 g, 2.42 h**; every plate loads and slices for the A1, P2S and A1 mini. A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| pad frame | 1 | 110 × 100 × 5 | holds the bottle sheet flat and 5 mm above the table; template for cutting it |
| plate | 1 | Ø 80 × 120, stem Ø 14, knob Ø 34 | wrapped in foil, carries the charge; one piece with its handle |

**Needed:** a smooth, clear plastic drinks bottle, 1.5 or 2 litres, with a smooth wall at least 10 cm tall; aluminium foil, two squares of 14 cm; toilet paper, two sheets still joined together; clear tape, at least 15 mm wide (wider is easier); paper towel, 2 sheets, dry; round-tip scissors, 1 pair; sharp kitchen scissors for the grown-up; a ruler; a felt pen; a pencil. **Nice to have:** a woollen sock or scarf. **Top-up:** none.

Real bottles were not measured. The check for the family: the pad frame laid along the bottle must find a smooth wall as tall as its short side.

## 9. Safety
| hazard | rule |
|---|---|
| electricity | only charge from rubbing; no battery, plug, socket or jar that collects charge |
| the tick | at most 0.14 mJ in the model, about a ninth of a modest door-handle spark (1.25 mJ: a person of 100 pF at 5 kV); announced first; nobody has to touch; never on face, ears or eyes |
| implants and medical devices | that person does not rub, touch or lift anything: they watch from an arm's length |
| a spark near fumes or gas | away from gas hobs, flames, petrol, solvents, spray cans, wet hand gel |
| electronics | phones, tablets, computers and hearing aids off the table |
| cut plastic | the grown-up cuts the bottle with sharp kitchen scissors and puts them away out of the child's reach; round corners; every edge under tape; checked before every session |
| scissors | the child cuts only foil and paper, round-tip, grown-up beside |
| wet floor | drips from rinsing or wiping the sheet are wiped up at once |
| small things | plate 80 mm, knob 34 mm, frame 110 mm; no coins, beads or balls |
| broken bits | bin them; stop if the plate, stem, knob, pad frame or sheet cracks, or an edge comes out from under the tape |
| under 3 | parts, foil, tape, paper, cut bottle and broken bits out of reach |

No magnets, heat, pressure, chemicals, height, loud noise, launched or spinning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
- CAND-325: "Charge and Carry", https://howtosmile.org/node/1749 (© Exploratorium, all rights reserved); "Electrical Zapper", https://www.education.com/activity/article/Electrical_Zapper (licence not stated). **Redesign from concept: no geometry, text or images copied.** The instrument itself is a public 18th-century one.
- The model is an own calculation with no outside numbers.

## 11. Not yet known
Nothing has been made and nobody has rubbed a bottle sheet for this card. A bench run must confirm the swing with two makes of bottle, the distance, the number of lifts and the size of the tick (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **The foil flag on the plate is out.** Kitchen foil is too stiff to swing: 4 % of simulated homes. A soft paper strip now hangs from the table edge and the plate is held beside it.
- **Two tests instead of four orders.** "Just lift" and "touch, then lift" carry the idea.
- **The frame** is 110 × 100 × 5 mm, not 150 × 110: open grid, flat on the table, no feet and no clip wedges. Tape holds the sheet and covers all its cut edges. The frame is also the cutting template.
- **The knuckle test is out.** People with an implant or a medical device now stay out of the whole experiment, not only of one test.
- **New safety lines:** flames and fumes, electronics, taped edges, wet floor.
- **"5 to 20 lifts from one rubbing" is out:** the model gives anything from none to 50.
- Plate 80 mm as planned, 3 mm thick; handle 120 mm over all. Story sections are out. Grams and hours are the slicer's: 47 g, 1.6 h → 38.7 g, 2.4 h.
