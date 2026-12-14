---
exp_id: MA+1
code: MA+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Many Pointy Cups Fill the Box?"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [9-12]
difficulty: 1
session_minutes: {6-8: null, 9-12: 35}
print_hours: 1.9
filament_grams: 60
mass_model: corrected
source_candidates: [CAND-321]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MA+1 — How Many Pointy Cups Fill the Box?

## 1. Concept
A pyramid holds one third of the box (prism) with the same base and height, and a cone holds one third of the cylinder with the same base and height.
- **6–8:** Not a target band. A younger sibling can scoop and pour and count "one, two, three" pointy cups into the box with the 9–12 child.
- **9–12:** Volume of a pyramid or cone = ⅓ × base area × height. With a 50 × 50 mm base and 48 mm height, the box holds 120 ml and the pyramid 40 ml; the cylinder (Ø 50, height 48) holds about 94 ml and the cone about 31 ml. So three pointy cups fill the matching straight cup, whatever the base shape.

Science note (judge M): filling with a dry pourable fill gives "about 3", not exactly 3, because the fill packs a little differently in a narrow tip than in a wide box and levelling is never perfect. After SET round 4 (judge F) the fill is fine table salt, not dried seeds, so no child handles a seed-sized small part; its grains are far smaller than the tip, so it packs more evenly than seeds; the kitchen-scale check (mass of seeds that fills each) is more accurate, and the error is discussed, not hidden. The inside dimensions are what count; the printed walls are on the outside, and the booklet gives inside sizes.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band; a younger sibling scoops, levels with a card and counts pours aloud | predicts, fills, counts, weighs, compares square and round pairs, writes the rule |
| reading | read-aloud by the adult (sibling part only) | reads alone |
| steps the child does | fill the pointy cup, level it with the card, tip it into the box; count | 1 set the pyramid and cone tip-down in a yoghurt pot; 2 predict pours; 3 fill the pyramid level (scrape with card), pour into the box; count until full; 4 the same for cone → cylinder; 5 weigh the salt that fills each of the four on the kitchen scale and divide; 6 Try This Too: the "tall-thin" pyramid with the same volume but a different base |
| prediction form | (sibling) pick: "2 / 3 / 4 cups" picture | sentence + reason: "It will take __ pyramids to fill the box, because…" |
| why-it-works | (sibling) picture: three pointy cups pouring into one box | Claim–Evidence–Reasoning using pour counts and masses |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (pours), Try It (pour, weigh), Why It Works. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** most children predict 2 ("it's half a box, pointy") — the pyramid looks bigger than it is because it is as tall as the box. The first pour count comes out "about 3", and the scale shows exactly why.
- **Dialogic prompts:** "Where does the pyramid lose its space?", "Why might we get 2.9 and not 3?", "Would a round base change the rule?"
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** pictured filling; the round pair is open ("does the rule work for round ones too?").

## 4. Builds on
- **Earlier episodes:** MA-1: comparing shapes that share one measurement (there: same width; here: same base and height) and a measured surprise about shape. MS-1: the kitchen scale and estimate-then-measure.
- **Prerequisites for an optional entry:** MA-1 done (the same-measurement idea); the child can read the kitchen scale (MS-1). Recap in the booklet: "Remember the rollers that were all 40 mm wide but different shapes? These cups are all the same height and base, but different shapes."

## 5. Episode premise
Teo's family's ice-cream cones and the shop's square tubs are "the same size" on the label of the summer stall in the courtyard, but Mira doesn't believe it. The children print a box, a pyramid, a cylinder and a cone, all as tall and as wide as each other, and fill them with salt to find out. Full premise: `content/MA+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** about 3 pyramids fill the box, and about 3 cones fill the cylinder. Masses: fine table salt weighs roughly 1.2 g per ml loose, so e.g. box ≈ 145 g, pyramid ≈ 48 g (find your own): ratio 3.0 within ±0.2.
- **Designed expected failure (productive failure):** the "2 pyramids" prediction fails.

| symptom | cause | recovery |
|---|---|---|
| Count comes out 2½ or 3½ | heaped or under-filled pours | scrape each pour level with the card edge; tap the cup once to settle; repeat |
| Salt spills everywhere | pouring from high up | pour over the tray, low and slowly; tray catches spills; tip the tray's salt back into the bowl with the card |
| Masses don't give 3 | scale tare not set to zero with the empty shape on it | put the empty shape on, press tare (zero), then fill |
| Pyramid wobbles and tips | not seated in its pot | sit it tip-down in the yoghurt pot, rim level; the pot holds it while you fill |
| A printed shape leaks salt at a seam | gap from under-extrusion | adult reprints with 3 walls; tape over the gap from outside |

## 7. Time
- **Printing:** ≈ 1.9 h, 60 g on the corrected mass model (Q-009); the pre-Q-009 plan (62 g, 3.0 h) re-estimates to 77.5 g, 3.66 h. Re-planned in the shrink pass (§8). Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s; all walls 1.2 mm, so shell = volume):
  - box (×1): inside 50 × 50 × 48, open top; volume ≈ 15.1 cm³ → 18.7 g, 0.52 h
  - pyramid (×1): inside base 50 × 50, height 48, 3 mm rim; volume ≈ 7.3 cm³ → 9.0 g, 0.25 h
  - cylinder (×1): inside Ø 50 × 48, open top; volume ≈ 11.9 cm³ → 14.7 g, 0.41 h
  - cone (×1): inside Ø 50, height 48, 3 mm rim; volume ≈ 5.7 cm³ → 7.1 g, 0.20 h
  - tall-thin pyramid (×1): inside base 40 × 40, height 75, 3 mm rim; volume ≈ 8.1 cm³ → 10.0 g, 0.28 h
  - one plate 0.15 h. Total 59.5 g, 1.82 h (rounded to 60 g, 1.9 h).
- **Family session:** 9–12: 35 min (≤ 60). Younger sibling joins for 15 min.
- **Adult prep:** 5 min: set out the tray, about 300 g of fine table salt in a bowl, a piece of card, the kitchen scale.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm it when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Square box (prism) | open-top box, inside 50 × 50 × 48 mm; inside-size label raised on the side (a debossed label would thin the 1.2 mm wall) | 53 × 53 × 49 | PLA (walls 1.2) | — |
| Square pyramid | open-base pyramid, inside base 50 × 50, inside height 48, 3 mm rim to hold and to rest on a pot; printed base-down (walls lean 28°, no supports); filled tip-down in a yoghurt pot | 56 × 56 × 50 | PLA | — |
| Cylinder | open-top, inside Ø 50 × 48 | Ø 53 × 49 | PLA | — |
| Cone | open-base cone, inside Ø 50, height 48, 3 mm rim; printed base-down | Ø 56 × 50 | PLA | — |
| Tall-thin pyramid (Try This Too) | inside base 40 × 40, height 75 (same volume as the main pyramid, 40 ml), 3 mm rim | 46 × 46 × 77 | PLA | — |

Episode total: **≈ 60 g, ≈ 1.9 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 77.5 g, 3.66 h → 60 g, 1.9 h (target met). Tried and kept: height 60 → 48 mm with the 50 mm base unchanged (box 120 ml, pyramid 40 ml: rounder numbers, and the tip angle gets wider, so seeds pack better in the tip); the stand dropped (a yoghurt pot holds each pointy cup tip-down); the tall-thin pyramid 94 → 75 mm. Design fix from the fresh look: the debossed size label would have left a 0.6 mm wall that can split and leak; it is now raised. Tried and rejected: a smaller base (40 mm: the narrow tip packs seeds worse and the ratio drifts further from 3), 1.0 mm walls (below the 1.2 mm floor), and a card tall-thin pyramid (seams bulge and leak, which would fake the result).

**Home kit:** fine table salt ≈ 300 g (from the kitchen, kept afterwards in a labelled "experiments only" jar); yoghurt pot ×1 (holds a pointy cup tip-down while it is filled); a baking tray or large plate (spill tray); a piece of card (leveller); kitchen scale; pencil and paper.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards. The salt is a kitchen-kit food but is not eaten after use (it has been in printed parts; F18): it goes back in a labelled jar for experiments only, or in the bin. Hands are washed after; no rubbing eyes with salty fingers. Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **Water:** none (dry salt only; the source's water variant is not used because prints may seep).
- **Rule 21 (small parts, tools):** no small parts: the fill is fine table salt, not dried seeds or beans (which are a choking and nose/ear hazard), so the child pours and levels freely. The session stays on the tray and the adult sweeps up after; younger children in the house are kept away from the bowl. All printed parts ≥ 46 mm. No tools.
- **Rule 22 (Grown-up check):** hazards: salt in eyes, spilled salt on the floor. Adult: sets out and tidies the salt, sweeps the floor. Child: pours, levels, counts, weighs, records; younger sibling scoops with the adult beside them. Clean-up: salt into a labelled "experiments only" jar; wipe the tray; wash hands.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica: spazio e figure (solidi: prisma, piramide, cilindro, cono), misure di capacità; "riconoscere, denominare e descrivere figure geometriche".
- **NGSS:** using mathematics and computational thinking (ratio of volumes); planning and carrying out investigations (two measures: pour count and mass); analysing data (spread around 3); constructing explanations (CER).

## 11. Licence provenance
- CAND-321: "Tetra volume / tetra measures", https://www.arvindguptatoys.com/toys/Tetravolume.html — licence not stated on the fetched page; treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The ⅓ volume relation is classical mathematics; the shapes and the tall-thin variant are original.
