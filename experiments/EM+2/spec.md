---
exp_id: EM+2
code: EM+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Weighing an Invisible Pull"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 55}
print_hours: 1.8
filament_grams: 58
mass_model: corrected
source_candidates: [CAND-336]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# EM+2 — Weighing an Invisible Pull

## 1. Concept
The pull between a magnet and a piece of steel can be measured on a kitchen scale, and it falls off very steeply as the gap grows (doubling the gap cuts the pull to much less than half).
- **6–8:** not a 6–8 episode (fine screw adjustment, reading a changing scale, plotting). A younger sibling can be the "gap caller": they turn the knob one click when asked and read the scale's number aloud. The one true sentence for them: "The closer the magnet, the harder it pulls — and it gets weak fast."
- **9–12:** with the steel target sitting on the scale, the magnet held above it pulls upwards, so the scale reads *less*; the drop in grams is the pull (in grams-force). Measuring the pull at 1, 2, 4, 8 and 16 mm shows a curve that falls much faster than a straight line, so the magnet's "reach" is short.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: turns the gap knob one click on request, reads the scale number aloud | assembles the tower; zeroes the gap; runs the control test; takes readings at 8+ gaps, 3 times each; plots pull vs gap; finds the "half-pull gap" |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) "click" and "read" only | build → control run without steel → gap series → repeat → graph |
| prediction form | (sibling) pick a picture: straight-line drop or steep-curve drop | sentence + reason + a sketched graph: "At double the gap the pull will be __ because…" |
| why-it-works | (sibling) contrast picture: magnet close → big number gone; far → almost nothing | Claim–Evidence–Reasoning using their own graph |

## 3. Pedagogical devices used
- **POE:** sketch the predicted curve → measure → compare (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** "the pull falls off steeply" with their graph as evidence (introduced in the first 9–12 Why It Works).
- **Productive failure:** the first run is done with the steel target right on the scale's platform; the scale also changes with no steel at all, because the platform itself contains steel. The control run (magnet over the empty riser) exposes it; the fix is the tall riser, an upturned yoghurt pot (introduced MS-1).
- **Dialogic prompts:** "Why would the scale read *less*?", "What else could the magnet be pulling on?", "How would we know if doubling the gap halves the pull?"
- **Guided-discovery fading:** tower assembly pictured; gap series planned by the child.
- **Best Wrong Guesses:** Mira's page (introduced in Arc 3).

## 4. Builds on
- **Earlier episodes:** EM-1 (magnet pull through a gap; the sealed magnet wand is reused here, clamped into the carriage); MS-1 (weighing, fair test); DY-1 (three tries, middle value).
- **Prerequisites for an optional entry:** EM-1 done, with its magnet wand built (the year's single magnet). Skills: reading a kitchen scale, "three tries, take the middle". The booklet recaps the wand and "find your gap" from EM-1 in one box.

## 5. Episode premise
Mira's bridge-tile numbers from the maze bother her: "it gets weak fast" is a feeling, not a number. The children turn the kitchen scale into a pull-meter with a screw tower that lowers the magnet wand a tenth of a millimetre at a time. Side-quest off the Invisible Pull Maze (Arc 4). Full premise: `content/EM+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with a Ø 25 × 5 mm neodymium magnet over a steel washer, the pull is large near contact (typically a few hundred grams-force at 1 mm, depending on the washer) and falls steeply: at 8–10 mm it is a small fraction of the 1 mm value, and by about 20 mm it is close to the scale's 1 g resolution. The booklet says "find your curve", not one set of numbers. Each doubling of the gap cuts the pull by much more than half.
- **Designed expected failure (productive failure):** first run with the steel washer directly on the scale platform; the control run (no washer) shows the scale changing anyway, so the readings mix two pulls. Fix: target goes on the riser (an upturned yoghurt pot, at least 70 mm tall); control re-run shows ≈ 0 g change.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| reading changes even with no steel on the riser | magnet pulls the scale's own steel parts; riser too short | use the riser (upturned yoghurt pot, ≥ 70 mm; a taller pot if needed); repeat the control run; record any leftover change and subtract it |
| washer jumps up and sticks to the magnet | gap too small for the washer's weight | the pot is taped to the scale platform, the puck is taped on the pot, and a full 500 ml water bottle stands on the platform as ballast, so nothing can lift; start the series from 16 mm and come down; stop at 1 mm (the stop ring prevents contact) |
| readings drift between tries | scale auto-zero creeps or the tower is touching the scale | tower stands on the table, never on the scale (a 5 mm gap is moulded in the footprint); re-tare before each series |
| numbers jump when the knob is turned | carriage wobbles in the slide | tighten the slide with one strip of tape on the carriage tongue; read the scale only after letting go of the knob |
| scale shows "Err" or negative numbers | some scales do not show negative values after tare | do not tare: with the 500 ml ballast bottle on, write the starting reading and subtract each new reading from it |

## 7. Time
- **Printing:** ≈ 1.8 h, 58 g on the corrected mass model (Q-009), 1 plate. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - tower (×1): windowed L-foot 120 × 60 × 3, U-channel 150 mm tall (24 mm back, 12 mm sides, 2 mm walls), two screw bridges, one gusset; volume ≈ 34.4 cm³, area ≈ 320 cm² → 35.5 g, 0.99 h
  - lead screw with knob (×1): Ø 12 × 75 square thread, Ø 40 windowed knob with 10 detents; volume ≈ 12.0 cm³, area ≈ 59 cm² → 8.0 g, 0.22 h
  - carriage (×1): nut block, slide tongue, split clamp; volume ≈ 16.9 cm³, area ≈ 87 cm² → 11.5 g, 0.32 h
  - stop ring (×1): Ø 36 × 12 ring over the wand head; volume ≈ 2.3 cm³ → 2.9 g, 0.08 h
  - plate overhead 0.15 h. Total 57.9 g, 1.76 h (rounded to 58 g, 1.8 h); walls ≥ 1.6 mm on the screw, nut and clamp, ≥ 1.2 mm elsewhere.
- **Family session:** 9–12: 55 min (build 15, control and series 30, graph and CER 10).
- **Adult prep:** 10 min: take the EM-1 runner puck R (steel washer already sealed in); tape an upturned yoghurt pot to the scale platform; push the stop ring onto the wand head and fit the wand into the carriage clamp.
- **Mass at risk (corrected model, shrink pass 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| tower with base | windowed L-foot that sits beside the scale on the table; vertical U-channel 150 mm tall with a mm scale embossed every 1 mm and labels every 5 mm; footprint keeps 5 mm clear of the scale | 120 × 60 × 155 | PLA | — |
| lead screw with knob | printed square-thread screw, 2 mm pitch, Ø 12 mm, 40 mm travel, prints vertically; windowed Ø 40 mm knob with 10 detent clicks per turn (1 click = 0.2 mm) | Ø 40 × 80 | PLA | — |
| carriage with wand clamp | nut block riding on the screw, with a split clamp for the EM-1 wand handle (wand tip points down; sliding the wand in the clamp is the coarse height setting) | 60 × 30 × 25 | PLA | clamp: split collar + rubber band, takes handles Ø 14–24 mm (adjustable feature); tape strip on the tongue takes up slide play |
| stop ring | pushes over the wand head; its rim stands 1 mm proud of the magnet face, so the magnet can never come closer than 1 mm to the target | Ø 36 × 12 | PLA | paper shim if loose |

**Reused from EM-1:** the magnet wand and the runner puck R (its tested steel washer or steel-core cent coin, already sealed in) as the target.

Episode total: **≈ 58 g, ≈ 1.8 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 90.0 g, 4.27 h → 58 g, 1.8 h (corrected model). Tried and kept: the printed riser replaced by an upturned yoghurt pot (home kit, no metal); the new target puck replaced by the EM-1 runner puck; the tape-shim strip replaced by a tape strip; the tower slimmed to a windowed foot and a thin U-channel; the screw shortened to 40 mm travel (the series needs 1–16 mm; the wand slides in its clamp for coarse height); the stop collar became a small ring on the wand head; 1 plate. Under the 72 g / 3.6 h target; control run, gap series and curve unchanged.

All parts print without supports: the screw prints vertically with a 45° flank thread; the slide channel is an open U; the carriage clamp is printed flat. Load-bearing walls ≥ 1.6 mm. Fits: screw/nut free fit +0.40 mm; slide location fit +0.20 mm with the tape-shim strip as adjustable feature.

**Home kit:** a 500 ml plastic bottle of water (ballast on the scale platform); kitchen scale (1 g resolution, digital); a yoghurt pot (upturned, at least 70 mm tall) as the riser; tape; ruler; pencil; paper (graph); the EM-1 magnet wand and runner puck R (already built).

**Top-up:** none (the EM-1 magnet is reused; the source's second magnet is replaced by a steel washer).

## 9. Safety notes (feeds the Grown-up check)
- **Magnets (rule 18, F10):** one magnet only, the year's Ø 25 mm magnet, already glued inside the EM-1 wand; it is never removed. The steel washer stays sealed in the EM-1 runner puck (Ø 36 mm). Keep the tower ≥ 10 cm from phones and bank cards; nobody with a pacemaker or implant operates it. The stop ring stops fingers being pinched between magnet and target.
- **Small parts (rule 21, F13):** the washer stays sealed in the EM-1 puck; every printed part is ≥ 36 mm. Younger children in the house: the wand and puck are stored together in a closed box out of reach.
- **Tools (F14):** none.
- **Rotating parts:** a hand-turned screw at walking pace; no hazard.
- **Heat, chemicals, water, pressure, batteries (beyond the scale's own sealed battery compartment, which is not opened), launched parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** tapes the pot to the platform; fits the stop ring; clamps the wand; asks "what else could the magnet be pulling?"
- **What the child does:** builds the tower, runs the control, turns the knob, reads and records, plots.
- **Clean-up:** wand back in its box away from phones; puck stored with it.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — magnetic forces, measuring forces with instruments; mathematics — tables and graphs, reading scales, comparing quantities.
- **NGSS (K–6 practices):** planning and carrying out investigations (control run); analysing and interpreting data (graph); using mathematics. Content pointer: 3-PS2-3 (magnetic forces between objects not in contact).

## 11. Licence provenance
- Source candidate CAND-336: Pineida, Dominguez, Zavala, Cubillos, "open-source rig for measuring force between permanent magnets vs distance", ASEE 2026 (https://nemo.asee.org/public/conferences/374/papers/53784/view). Described as open-source; licence not named, so treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The source's electronic force sensor and second magnet are replaced by a kitchen scale and a sealed steel target; tower, screw, carriage and stop ring are original designs.
