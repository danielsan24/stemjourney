# DY-2 The Longest Spin: print notes

The parametric source is `dy_2.py` (build123d). Every fit, wall and clearance is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, print orientation); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`, the named points for the figures in `features.json` (spindle points in the spin frame: tip at z = 0), the parts in `parts.json`. The family prints from the print pack `dist/print/DY-2/` (written by `tools/print_pack.py`).

**Four printed parts, five pieces:** top A (weight in a middle hub), top B (weight in an edge ring), two spindles (M) and the starter. Letters A, B, T, M/S and an arrow only; no words on any part.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| top A: 64 mm disc, middle hub 31.2 x 12 mm, letter A | 1 | `out/top_a` | 64 × 64 × 12.0 | PLA | flat underside down, hub up; **100 % infill** | 0.20 mm | **100 %** (est. at 20 %; see below) | 9.4 | 0.26 |
| top B: 64 mm disc, edge ring 64/48 x 6 mm, letter B | 1 | `out/top_b` | 64 × 64 × 6.0 | PLA | flat underside down, ring up; **100 % infill** | 0.20 mm | **100 %** (est. at 20 %; see below) | 9.9 | 0.28 |
| spindle M: 7 mm D-flat rod, 60 mm, rounded tip | 2 | `out/spindle` | 6 × 7 × 60.0 | PLA | standing, tip up; 5 mm brim | 0.20 mm | stock (15 %) | 1.6 | 0.05 |
| starter: handle 95 x 30 x 6 with a fork (slot 8 mm) | 1 | `out/starter` | 95 × 30 × 6.0 | PLA | flat | 0.20 mm | stock (15 %) | 8.5 | 0.24 |
| spindle S (only if spindle M will not go in by hand; print 2) | 0 | `out/spindle_S` | 6 × 7 × 60.0 | PLA | standing, tip up; 5 mm brim | 0.20 mm | stock (15 %) | 1.6 | 0.04 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **31.0 g** (hard cap 90; design ≤ 72) | **1.03 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer.** Grams and hours in the table come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h per plate). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. **Print tier: light** (0 points).
- **The tops print at 100 % infill** (the infill column of the table is the tool's default): the experiment needs both tops to weigh the same, and only solid tops do so for sure. At 100 %: top A 14.41 g, top B 14.39 g (solid volume × 1.24 g/cm³; difference 0.02 g, asserted ≤ 0.5 g), about 0.40 h each. **Episode at 100 % tops: about 41 g and 1.3 h on one plate** (model estimate). Stage 1's hand model was 45 g / 1.5 h. No shrink pass needed.
- Spindle S, if the test fit asks for it, adds about 1.6 g and 0.05 h each (print two).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part watertight, one body, no supports, no raft. Brim 5 mm on the spindles only (7 mm foot, 60 mm tall).
- **Overhangs:** none over 45°. The tops print as they spin: flat underside on the bed; chamfers 0.6 mm on top edges, 0.4 mm first-layer chamfers on the outer bed edge and on both ends of each D-bore. The spindle stands on its handle end; the tip cone narrows upward; the V grooves have 45° flanks. The starter is a flat plate.
- **Bridges:** none (the cut marks' floors only).
- **Size:** largest part the starter, 95 × 30 × 6 mm; tops 64 × 64 × 12 and 64 × 64 × 6; spindles 7 × 60. Every part ≥ 30 mm in its largest dimension; a snapped spindle tip is a small piece and goes in the bin.
- **Walls:** p05 1.2 mm on top A (the 1.2 mm web, not load-bearing: the load path is hub-bore-spindle), 1.6 mm on top B (web), spindle and starter thicker. No rule-23 deviation.

## Fits (rule 25)
Clearances are diametral. The ±0.15 mm columns apply the printer variation to the opening.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| spindle M in a top's D-bore | press (−0.05…+0.10) | `SPINDLE_D` M 7.0, `FIT_CLEAR` 0.05 (`BORE_D` 7.05), `SPINDLE_FLAT_R` 2.7 / `BORE_FLAT_R` 2.725; bore length 12 (A), 6 (B) | +0.05 | −0.10 (tight: spindle S) / +0.20 (loose: tape) | **spindle S** (6.85, letter S); **one turn of tape** at the T (`TAPE_T` 0.05: +0.20 → +0.10) |
| spindle S in a D-bore | location | 6.85 in 7.05 | +0.20 | +0.05 (the press fit again) / +0.35 (tape) | tape at the T |
| spindle in the starter's fork | free (wider on purpose: the spindle turns in it) | `SLOT_W` 8.0 = 7.0 + `SLOT_CLEAR` 1.0 | +1.0 | worst (slot −0.15, spindle +0.15): +0.7 | – |
| tip depth | stop mark | `TIP_OUT` 8.0: the depth groove's upper edge meets the top's underside | 8 mm of tip under each top | – | push the spindle until its groove meets the top |
| winding zone | – | `WIND_LINE_Z` 38 from the tip; the same line for both tops | 18 mm (A) and 24 mm (B) of spindle between the top and the line; 40 cm of string ≈ 18 turns ≈ one layer of 1 mm string on top A | – | wind to the line |

**Retention (brief §2.8).** The spindle is held in its top by the press fit; the D-flat carries the string's twist (not friction alone). Neither relies on gravity. **Undone by fingers:** hold the top's edge, pull the spindle out by its handle end. No snap fits. **Raised loads:** none; each top spins on its own tip on the table, inside the box lid. The starter is held by the hand above the top; its fork's underside is 19.6 mm (A) and 25.6 mm (B) above the top's body (asserted ≥ 2 mm), so the top never touches it.

## Assembly geometry (booklet steps; checked in `assembly_checks()`)
1. Push a spindle, tip first, down through top A's D-hole (flat to flat) until its groove meets the top: 8 mm of round tip sticks out under the top. The same for top B.
2. Wind the string on the spindle above the top, the way the arrow shows, up to the winding line.
3. Slide the starter's fork onto the spindle just above the winding line; the top's tip stands on the lid.
4. Pull the string sideways along the table in one steady pull.
Checked numerically: both fits at nominal and ±0.15 (M, S, tape); each D-bore open along its axis with wall all round on the exported solid; the grooves and the tape mark cut on the spindle; the slot open and both prongs solid; the posed spindle in each top and the starter round the spindle without overlaps (0 mm³).

## Masses and inertias (computed on the solids; stage 1 asked for these)
| top | mass at 100 % (g) | I about the spin axis (g·mm²) | centre of mass with spindle, above the tip (mm) |
|---|---|---|---|
| A | 14.41 | 3647 (planned 3520) | 15.4 (planned 12.5) |
| B | 14.39 | 9334 (planned 9390) | 13.6 (planned 10.7) |
I_B ÷ I_A = 2.56. Spindle M 2.52 g, I 14 g·mm² (not added to the tops' I). `model.py` now uses these numbers.

## What to expect (from `oracle.json`, model estimate)
`oracle.json` runs `experiments/DY-2/model.py` with the CAD's masses, inertias and heights (seed 20261126, 2000 draws): string start, top A nominal 9.5 s (p05–p95 2.6–18.0), top B 26.9 s (9.4–49.6), B ÷ A 2.84. `expected.md`: effect clear in 68.2 % of simulated homes, not visible in 3.1 %; top B wins every race in 100 %. The booklet's "top A often 5 to 20 s, top B often 15 to 50 s" still holds. Not timed.

## Print quantities per file
- `top_a`, `top_b`, `starter`: ×1; `spindle`: ×2 (one plate: `dist/print/DY-2/bed_220mm/plate_1.3mf`).
- `spindle_S`: ×0; ×2 only if a spindle M will not go into a top by hand at the test fit (`fit_variants.3mf`).
- Print pack: `dist/print/DY-2/` — `bed_220mm/` 1 plate, `bed_180mm/` 1 plate, `single_parts/`, `HOW_TO_PRINT.md`.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, at 0.20 mm layers and the profile's default walls, **with the two tops set to 100 % infill**:
- Bambu Lab A1 (https://bambulab.com/en/a1/tech-specs): **Generic PLA @BBL A1**
- Bambu Lab P2S (https://bambulab.com/en/p2s/specs): **Generic PLA @BBL P2S**
- Prusa CORE One+ (https://www.prusa3d.com/product/prusa-core-one/): **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3 (https://store.creality.com/products/k3-multi-material-multicolor-3d-printer): **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini (https://bambulab.com/en/a1-mini/tech-specs): **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The longest part, the starter (95 mm), fits the full 180 × 180 × 180 mm; all five pieces fit one plate (`dist/print/DY-2/bed_180mm/plate_1.3mf`). Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-w6-036, Onshape forum lesson idea, licence not stated, read for understanding only): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice `dist/print/DY-2/bed_220mm/plate_1.3mf` with the tops at 100 % infill and replace the model estimates.
- **The adult test fit (booklet p2, right after printing, 2 min):** push a spindle into each top until its groove meets the top: it goes in by hand and the top does not slip round it. Won't go in: never force; print spindle S (×2). Slips: one turn of tape round the spindle at the T.
- **Weigh the tops:** both about 14 g, within 1 g (model 14.41 / 14.39 g).
- **Bench test of the effect:** three string spins per top (`expected.md`): top B longer every race.
