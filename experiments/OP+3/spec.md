---
exp_id: OP+3
code: OP+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Lens Rail"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 55}
print_hours: 1.0
filament_grams: 29
mass_model: corrected
source_candidates: [CAND-241]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# OP+3 — The Lens Rail

## 1. Concept
A converging lens bends light from each point of an object back to a point, making a sharp upside-down image on a screen only at one distance, and that distance depends on how far away the object is.
- **6–8:** not a target band (see §2).
- **9–12:** Light from a far-away scene arrives almost parallel and is brought together at one fixed distance behind the lens, the focal length f. When the object comes closer, the sharp image moves farther from the lens and gets bigger; at an object distance of about 2f, the image is also about 2f away and the same size. Closer than f, no image forms on the screen at all, and the lens works as a magnifier instead.

Science note (judge M): contrast with OP-1: a pinhole makes an image at any screen distance but dim; a lens makes a bright image at only one distance. The flat plastic card lens is a Fresnel lens (rings that do the job of a curved surface); the text says so. The water-bottle lens is cylindrical, so it focuses to a line, not a point; the text says so. The lens formula is not required; the 2f pattern is found from the child's own table.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band. A younger sibling can be the "screen mover" and say "sharp!" when the arrow is clear, and look through the lens as a magnifier | sets up the table-edge rail, finds f from a far window, measures image distance for 4 object distances, finds the 2f point, tests the water-bottle lens |
| reading | — | reads alone |
| steps the child does | (sibling) slide the screen, call "sharp" | hook the lens foot, screen foot and phone foot on the taped table edge; image a far window (sun not in view) to find f; table of object distance · image distance · upside down? · bigger/smaller |
| prediction form | — | sentence + reason: "If I move the arrow closer to the lens, the screen must move closer / farther, because…" |
| why-it-works | — | Claim–Evidence–Reasoning from the table, with the 2f point as evidence |

## 3. Pedagogical devices used
- **POE:** predict where the screen must move; measure; explain (introduced MS-1).
- **CER (9–12):** from the distance table (introduced MC-1).
- **Productive failure:** with the arrow closer than f, the child slides the screen the whole length of the rail and never gets an image; this is the clue that a lens can also act as a magnifier. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "How is this different from the pinhole camera?", "What happens to the picture's size?", "What would happen with the arrow really close?"
- **Guess-then-Go**, **Best Wrong Guesses** (introduced OP-1).
- **Guided discovery (faded):** finding f is pictured; the 2f search is open ("find where the arrow and its picture are the same size").

## 4. Builds on
- **Branches from:** OP-1 (light in straight lines; upside-down image on a screen; image size changes with distance; phone screen as a safe light source).
- **Prerequisites for an optional entry:** OP-1 done; ruler reading in mm. BI-1 (a water drop magnifies) is a natural later partner but not needed.
- **Skills supplied by the branch station:** setting up a paper screen; comparing image size and distance.

## 5. Episode premise
The stairwell's old fire-door peephole makes the landing look tiny and far away, and a flat card magnifier from the kitchen drawer throws a picture of the window onto the wall. The children turn a table edge into a lens rail to find where a lens makes its picture. Full premise: `content/OP+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the far window gives a sharp, small, upside-down image at a fixed distance f (≈ 100–150 mm for a 3× card lens; measured, not assumed). Moving the phone arrow closer pushes the sharp image farther away and makes it bigger; at about 2f both distances match and the arrow is the same size. Inside f, no image; the arrow looks bigger through the lens.
- **Designed expected failure (productive failure):** most children predict the screen should move closer when the object moves closer ("everything gets closer"); it must move farther. And inside f, no image appears anywhere.

| symptom | cause | recovery |
|---|---|---|
| No sharp image anywhere | object inside the focal length, or the room too bright | Move the arrow farther than f; dim the room with the dark cloth from OP-1 |
| Image blurry at every point | lens not square to the rail, or card lens bent | Re-seat the card in the holder slot; push the wedge in (adjustable feature) |
| Feet drift or turn | foot lip not against the table edge | Push each foot's lip flat against the edge; a tape tab on the foot holds it (adjustable feature) |
| Scale readings jump | tape scale marked unevenly | The adult re-marks the strip from the ruler; each mark is read at the foot's index notch |
| Water-bottle lens gives a line, not a point | the bottle is a cylinder | Expected: record it; use the card lens for the table |
| Distances inconsistent | reading from the foot's edge instead of its index mark | Read at each foot's index notch; repeat each point twice |

## 7. Time
- **Printing:** ≈ 1.0 h, 29 g on the corrected mass model (Q-009). The pre-Q-009 plan (74 g, 3.4 h) re-estimates to about 92.5 g, 4.15 h, almost all of it in the two 160 mm dovetail rails, the joiner and the three sliders. Re-planned (shrink pass, §8): the table edge is the rail and a marked tape strip is the scale. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - slot feet (×2, one for the card lens, one for the card screen): 60 × 10 × 12 slotted block (slot 2.4 × 8 deep, wedge pocket, index notch) on a 60 × 30 × 2 foot with one 36 × 14 window and a 60 × 10 × 2 table-edge lip; volume ≈ 11 cm³, area ≈ 75 cm² → shell ≈ 6.4 cm³ → 2 × 9.1 g = 18.1 g, 0.5 h
  - wedges (×2): 40 × 8 × 2.2 → 2 × 0.9 g = 1.7 g, 0.05 h
  - phone foot (×1): 80 × 30 × 2 foot with one 50 × 14 window, 5 × 5 front ledge for the phone's lower edge, table-edge lip, index notch; volume ≈ 7 cm³ → 8.2 g, 0.23 h
  - plate overhead (1 plate) 0.15 h. Total 28.1 g, 0.94 h (rounded to 29 g, 1.0 h); walls ≥ 1.6 mm on the lips and ledge, ≥ 1.2 mm elsewhere.
- **Family session:** 9–12: 55 min.
- **Adult prep:** 15 min: remove parts, trim lips; lay a 60 cm strip of tape along a straight table edge and mark it 0–600 mm every 10 mm from the ruler; glue white paper on an 80 × 80 mm card for the screen; set the phone to a white arrow on a black page; choose a window with the sun not in view.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Slot feet ×2 | one holds the card lens, one the card screen, upright in a slot with a wedge; a lip hooks the table edge so each stands square to it; index notch over the tape scale | 60 × 30 × 14 each | PLA (lip ≥ 1.6) | slot + wedge (adjustable) |
| Wedges ×2 | press the card into its slot | 40 × 8 × 2 | PLA | — |
| Phone foot | holds the phone's lower edge (phone leaning on a book) with the arrow at lens height; table-edge lip and index notch | 80 × 30 × 7 | PLA | tape tab (adjustable) |

Episode total: **≈ 29 g, ≈ 1.0 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 92.5 g, 4.15 h → 29 g, 1.0 h. The printed rail (two 160 mm dovetail sections, joiner, three sliders) is replaced by a straight table edge with a tape strip marked 0–600 mm by the adult: each holder hooks the edge with a lip, so it stays square and in line. This also fixes a range fault: arrow and screen are 4f apart at the 2f point (≈ 400–600 mm for a 100–150 mm card lens), longer than the old 320 mm rail. The lens and screen holders become one slot-foot design printed twice (card screen instead of a frame); the bottle cradle is dropped (the water bottle stands upright on the table, which also gives the vertical focal line). Under the design target.

**Home kit:** smartphone (white arrow on black; torch not used); a table with a straight edge; tape (scale strip on the table edge); ruler (to mark it); card 80 × 80 mm with white paper glued on (screen); a book (the phone leans on it); small round clear plastic bottle filled with water (zero-cost lens, stands upright); dark cloth; pencil and paper.

**Top-up:** one flat plastic card magnifier (PVC Fresnel lens, about 83 × 52 mm, 3×), €2.90. See `experiments/OP+3/topups.csv`. Families who skip it can do the focal-line and magnifier parts with the water bottle only; the distance table needs the card lens.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17 (no fire, no glass):** the lens is flat plastic; no glass lens, no mirror. **A lens can focus sunlight and start a fire or hurt eyes:** never use the lens or the water bottle in direct sunlight, never point it at the sun, never look at the sun through it. Image a window only when the sun is not in view; store the card lens in its paper sleeve in a drawer, away from sunny windowsills (the bottle is emptied after use). Said in words and with a crossed-out sun symbol. Printing adult-only, ventilated room, children away from the running printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries, light):** the phone screen is the only light; the torch is not used; no lasers.
- **Rule 20 (pressure):** none (the water bottle is open or loosely capped, at room pressure).
- **Rule 21 (small parts, tools):** all printed parts ≥ 40 mm; the card lens is 83 mm. No tools for the child; the adult cuts the paper screen.
- **Water (F16):** a small water bottle on a towel; empty it after the session.
- **Rule 22 (Grown-up check):** hazards: sunlight through a lens (fire, eyes), dark room (clear the floor). Adult: picks a window with no direct sun, sets up the phone, stores the lens. Child: assembles, slides, measures, records. Younger children in the house: keep the lens in its sleeve out of reach. Clean-up: lens in its sleeve in a drawer; empty the bottle.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Scienze: la luce, la visione; Matematica: misure, tabelle e relazioni tra grandezze; Tecnologia: strumenti di osservazione.
- **NGSS:** planning and carrying out investigations; analysing and interpreting data; using mathematics (patterns in distances); constructing explanations (CER); 4-PS4-2 (light and seeing).

## 11. Licence provenance
- CAND-241: optics-bench friction-slider holders, https://hackaday.io/project/25260/log/60814 — licence not stated: read for understanding and cited by URL only.
- **Redesign from concept: no geometry, text or images copied.** The printed slot feet with table-edge lips, wedges and phone foot are original; the aluminium extrusion, t-nuts and glass lenses of the source are not used.
