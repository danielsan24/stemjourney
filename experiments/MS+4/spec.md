---
exp_id: MS+4
code: MS+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Clicking Measuring Wheel"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.8
filament_grams: 51
mass_model: corrected
source_candidates: [CAND-474]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MS+4 — The Clicking Measuring Wheel

*Do this one when it is dry and mild enough to walk the courtyard or pavement; in any season it also works along a long corridor or hallway.*

## 1. Concept
A wheel moves forward exactly one trip round its edge (its circumference) every time it turns once, so counting the turns of a wheel of known size measures distance.
- **6–8:** Our wheel goes forward 50 cm each time it turns once and clicks, so 2 clicks are 1 metre; counting clicks measures the courtyard better than counting our own different-sized steps.
- **9–12:** The circumference is π × diameter (3.14 × 159.2 mm ≈ 500 mm), which the child checks with a string round the tread; distance = clicks × 0.5 m, plus the part-turn read from the marks on the wheel's side.

Science note (judge M): the wheel measures the path along the ground, including bumps and curves; it measures the straight distance only if pushed in a straight line on a flat surface. The 0.5 m holds if the wheel rolls without slipping; skidding makes it under-count. The tread ribs are cut into the rim, so the rolling diameter stays 159.2 mm.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | guesses a distance in their own steps, then pushes the wheel and counts clicks aloud with the adult; compares their steps with the wheel | measures circumference with string and ruler and checks π × d; measures three distances, reads part-turns from the side marks, compares with their pace length |
| reading | read-aloud by the adult | reads alone |
| steps the child does | put the arrow down on the start line; push slowly; count clicks; at the end, say "clicks ÷ 2 = metres" with the adult; count their own steps for the same path | the same, plus a string round the tread, a table (path · clicks · part-turn · metres · my steps · my pace in cm), and a curved-path test |
| prediction form | pick a picture: "more steps than clicks / same / fewer"; guess the corridor in "big steps" | sentence + reason: "The lobby is about __ m, so the wheel will click __ times, because…" |
| why-it-works | contrast picture: the wheel's edge unrolled flat as a 50 cm line, next to a click + ≤ 2 sentences | Claim–Evidence–Reasoning from the string check and the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (estimate the distance), Try It (measure), Why It Works. Introduced in MS-1.
- **CER (9–12):** from the string check and the table. Introduced in MC-1.
- **Productive failure:** the first run starts with the arrow pointing up instead of down at the line, so the count is off by half a turn; and a fast push on a smooth floor skids. Both are spotted by comparing two runs of the same path.
- **Dialogic prompts:** "Where was the arrow when you started?", "Why do Teo's steps and Mira's steps give different numbers?", "What would a bigger wheel do?"
- **Guided discovery:** pictured steps (Arc 1 level); the 9–12 circumference check is "find a way to measure round the wheel".
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1 (branch station): estimate first, then measure with identical units, and start from zero. Here the unit is one turn of the wheel (50 cm) instead of one block.
- **Prerequisites for an optional entry:** MS-1 done. Needed from it: the guess-then-measure habit and "check the zero" (here: arrow down on the start line). No part from MS-1 is reused. Recap in the booklet: "We counted identical blocks to weigh. Today we count identical turns to measure." Difficulty 1: counting clicks is the only skill.
- **Parts made here for later:** none required; the wheel can measure the launch distances in DY-1 if the family likes.

## 5. Episode premise
The residents want to know whether the courtyard is long enough for a 20-metre race on sports day, and everybody's steps give a different answer. The children print a clicking wheel that turns the same 50 cm every time. Full premise: `content/MS+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** one click per turn; a 10 m corridor gives 20 clicks (± 1 if the start or end is careless). Two runs of the same straight path agree to within half a turn. Children's step counts for the same path differ from each other (Teo ≈ 40 cm steps, Mira ≈ 55 cm). 9–12: the string round the tread measures 498–502 mm; a curved path measures longer than the straight line between its ends.
- **Designed expected failure (productive failure):** Teo starts with the arrow pointing up, and Mira's second run with the arrow down gives one click fewer at the same spot; Teo also races and the wheel skids on the smooth lobby tiles. Arrow down and a walking pace fix both.

| symptom | cause | recovery |
|---|---|---|
| Two runs differ by one click | Start position not the same (arrow not down on the line) | Always start with the start arrow touching the line; read the part-turn at the end from the side marks |
| Fewer clicks than expected | Wheel skids or lifts on smooth floor when pushed fast | Walk slowly; on very smooth floors wrap two rubber bands round the tread *only for grip tests*, then recheck circumference with the string (bands add about 6 mm per turn: record it) |
| No click, or a weak click | Click tongue bent away from the peg | The tongue sits in a slot with three positions (adjustable feature): move it one notch closer |
| Wheel rubs the fork | Fork arms squeezed by the hand | Hold the handle, not the fork; the hub spacer keeps a 1 mm gap |
| Handle bends | Card tube too thin, or the overlap joint folds | Roll two layers of card, lengthen the overlap to 10 cm and tape it twice, or use a long cardboard tube; tape-shim it into the socket |
| Wheel wobbles | Axle pin loose | Use the M or L pin variant (MC-1 style S/M/L pin diameters 7.85 / 8.0 / 8.15) |

## 7. Time
- **Printing:** ≈ 1.8 h, 51 g on the corrected mass model (Q-009). The pre-Q-009 plan (66 g, 3.3 h) re-estimates to about 82.5 g, 4.0 h, over the 80 g cap. The wheel keeps its Ø 159.2 rolling diameter (500 mm circumference), click and side marks; the lattice spokes become four straight spokes, and the printed handle joiner is replaced by one long rolled card handle (two card sheets rolled with a 5 cm overlap and taped), which is home kit. The wheel (Ø 159.2) fits the 170 mm envelope; it prints flat. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - wheel (×1): rim ring 3.2 mm radial × 10 mm wide (ribs cut 0.8 mm into the tread leave 2.4 mm ≥ 1.6 mm), four spokes 68 × 6 × 5, hub Ø 24 × 14 with the 8.45 mm free-rotation bore, start arrow and 10 side marks on the rim face; volume ≈ 29 cm³, area ≈ 214 cm² → 25.3 g, 0.7 h
  - fork (×1): two arms 100 × 14 × 4, crown 70 × 14 × 8, handle socket Ø 30 / 26.4 bore × 40 (2 mm wall), click-tongue slot boss; volume ≈ 27 cm³, area ≈ 189 cm² → 22.5 g, 0.6 h
  - axle pin (×1, M; S and L printed only if needed): Ø 8 × 40 with a Ø 14 head → 1.9 g, 0.05 h
  - click tongue (×1): 45 × 10 × 1.2 strip on a 12 × 10 × 3 foot → 1.1 g, 0.03 h
  - plate overhead (2 plates: wheel alone; fork, pin and tongue) 0.3 h. Total 50.9 g, 1.72 h (rounded up to 1.8 h). Walls ≥ 1.6 mm on rim, spokes, hub, fork and socket (load-bearing); the tongue is the stated 1.2 mm flexing strip.
  - Removed: handle joiner Ø 30 × 60 (≈ 11.6 g, 0.3 h on the corrected model).
- **Family session:** 6–8: 35 min (≤ 45); 9–12: 45 min (≤ 60), including walking the paths.
- **Adult prep:** 10 min: roll and tape the card handle (about 60–80 cm: roll two card sheets end to end with a 5 cm overlap into one tube that fits the Ø 26 socket, tape along the seam), choose a safe path (courtyard or corridor, no road, no stairs), mark a start line with tape.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Wheel | Ø 159.2 rim (circumference 500 mm), ribbed tread cut into the rim, four straight spokes (re-plan, corrected model), raised start arrow, 10 side marks (every 50 mm of travel, labelled 0–9), click peg on the hub | Ø 159.2 × 14 | PLA (load-bearing) | — |
| Fork | two arms and a handle socket (Ø 26, for a card tube) with the click-tongue slot (three positions) | 120 × 60 × 30 | PLA (load-bearing ≥ 1.6) | socket fits a rolled card tube; tape shim as the adjustable feature |
| Axle pin | 8 mm snap pin through fork and hub, 40 mm | 40 × Ø 14 | PLA | S/M/L 7.85 / 8.0 / 8.15 (MC-1 pin convention; free-rotation bore 8.45) |
| Click tongue | flexible PLA strip (0.8 mm) that the hub peg flicks once per turn; slides into the fork slot | 45 × 10 × 3 | PLA | three slot positions |

Episode total: **≈ 51 g, ≈ 1.8 h** (corrected-model plan, not yet confirmed by CAD). The former printed handle joiner is replaced by rolling both card sheets into one tube.

**Home kit:** card ×2 sheets (rolled into one long handle, 5 cm overlap) and tape; string 60 cm (9–12); ruler ×1 (9–12); pencil and paper; chalk is not needed: a strip of tape marks the start line.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** none of the listed hazards. Printing adult-only, ventilated; children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none.
- **Rule 21 (small parts, rotating parts):** all parts ≥ 30 mm except the click tongue (45 mm long, but thin): it is captive in the fork slot during use and handled by the adult when adjusted. The wheel turns slowly at walking pace and the fork arms guard both sides; keep fingers off the spokes. The handle is card, blunt at both ends.
- **Outdoors:** the adult chooses the path: courtyard, park path or corridor, never a road, kerb edge or stairs; the child walks forward, watching ahead, not running. Weather: dry ground only (wet tiles are slippery).
- **Water, launched parts, tools:** none (the adult cuts and rolls the card).
- **Rule 22 (Grown-up check):** hazards: tripping while watching the wheel; fingers in spokes; small-part caution for under-3s (axle pin and tongue). Adult: picks the path, rolls the handle, walks beside the child, asks "where was the arrow when you started?". Child: estimates, pushes, counts, records. Clean-up: bring all four printed parts and the handle back indoors; store the pin in the wheel hub.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Matematica (misure): "misurare grandezze (lunghezze…) utilizzando sia unità arbitrarie sia unità e strumenti convenzionali"; (spazio e figure) circonferenza e diametro, π (9–12). Scienze: costruire semplici strumenti di misura.
- **NGSS:** planning and carrying out investigations; using mathematics (multiplication, π); analysing data (two runs, steps vs wheel); constructing explanations; 2-MD-related practice of measuring with standard units; 3-5-ETS1-3.

## 11. Licence provenance
- CAND-474: plastic trundle wheel with counter, commercial product page, https://www.tts-group.co.uk/plastic-trundle-wheel-with-counter/1001640.html — commercial (©), not allowed; read for understanding only.
- The trundle (surveyor's) wheel is a public, centuries-old instrument.
- **Redesign from concept: no geometry, text or images copied.** A 0.5 m wheel replaces the source's 1 m wheel (envelope rule); wheel, click tongue and fork are original. No brand name in the title or child-facing text.
