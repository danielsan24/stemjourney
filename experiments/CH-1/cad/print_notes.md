# CH-1 Cabbage Colour Detective: print notes

The parametric source is `ch_1.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); preview in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); volumes and fill fractions in `oracle.json`; named points for the figures in `features.json` (plate centre on the table, row A at the back, column 1 on the left); the part and its per-part print settings in `parts.json`. The family prints from the print pack `dist/print/CH-1/`.

**One printed part:** the drop plate. A 120 × 98 × 9 mm slab with rounded corners and a flat bottom; 3 × 4 blind wells (rows A–C, columns 1–4), 21 mm across, 6.6 mm deep, 2.25 ml each; letters A, B, C left of the rows and numbers 1–4 above the columns, "5 + 5" and a crossed-out cup and fork (not for food) in the front strip, all cut 0.8 mm deep. No words.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| drop plate: 3 x 4 wells (A1-C4) about 2 ml, '5 + 5', not-for-food symbol | 1 | `out/drop_plate` | 120 × 98 × 9.0 | white PLA | flat bottom on the bed, wells up; no supports, no brim | 0.20 mm | stock (15 %) | 46.2 | 1.29 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **57.5 g** (hard cap 90; design ≤ 72) | **1.76 h** (hard cap 5; design ≤ 3.6) |

Filament: **white PLA**, so the cabbage colours in the wells show (a dark or coloured plate hides them).

Print settings: wall loops 3, top shell layers 6, bottom shell layers 6, sparse infill 15 %, layer height 0.2 mm, no supports, no brim.

## Watertight (the plate holds liquid)
- **Must it be watertight?** Yes: the wells hold cabbage water, vinegar and baking-soda water in a bowl; a leaking well wets the next one and spoils the match, and liquid soaking into infill can stay in the plate.
- **How (geometry):** every well is a blind cup with no opening to the bottom or to the side; the floor under each well is 2.4 mm (12 layers of 0.2 mm), the wall between wells 5 mm, the walls to the edge 8 mm or more (asserted in `ch_1.py`).
- **How (settings):** with 6 bottom + 6 top shell layers the 2.4 mm floor is printed solid with no infill in it; 3 wall loops (about 1.3 mm of solid perimeters) run round every well. Use the settings line above; do not lower the shell layers.
- **Check (adult, right after printing, 10 min):** fill every well with water, stand the plate on a dry sheet of paper for 10 minutes: no wet spot under it, no water between wells. A plate that leaks is binned and reprinted (a new part is printed before the next session, never during it). Not tested on a print (no print test in this run).

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py`, set by the print settings line above. Caps are those in `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. Light tier.
- Solid mass (100 %, volume × 1.24 g/cm³): 96.9 g; at the settings above the model estimate is 57.5 g / 1.76 h (the table row shows the stock 15 % estimate, 46.2 g). Stage 1 planned 40 g / 1.3 h.

## Mesh checks (`check_mesh.json`)
- Watertight mesh, one body, flat bottom fully on the bed: no supports, no brim, no raft.
- **Overhangs:** none. The well floors have a 1 mm 45° chamfer at the wall; the rims a 0.5 mm chamfer; the top outer edge 0.6 mm; the bed edge 0.4 mm (first-layer chamfer against elephant foot).
- **Bridges:** none (every cut mark is open to the top).
- **Walls:** thinnest 2.4 mm (well floor). The plate is 120 mm: no small parts.

## Fits
No fits: nothing mates with anything (no bore, peg, slot or snap), so there are no fit variants and no test fit. A 5 ml syringe tip (about 2 mm, household item not measured) goes into an open 21 mm well with room.

## Assembly geometry and use (checked in `assembly_checks()`)
1. Nothing to assemble. Lay the plate flat in the washing-up bowl (bottom at least 15 × 12 cm: the plate is 120 × 98 mm, so at least 15 mm of play each way).
2. Well A1 = row A (back, letter on the left), column 1 (number above). A1, A2, A3 are the reference wells; A4 is the contrast well.
3. Volumes (model, drop assumed 0.05 ml): 5 + 5 drops = 0.5 ml fill a well to 0.22 (1.5 mm deep); 1 ml + 1 drop in A4 fills it to 0.47 (3.1 mm); the 10-drop fix (5 + 10) fills 0.33. Dilution: 1/2 cabbage water in A2, 1/21 in A4, 10.5 times weaker.
**Retention / raised loads:** none; one part, flat in the bowl, nothing carried. Model estimate, not bench-tested.

## Print quantities per file
- `drop_plate`: ×1, one plate (`dist/print/CH-1/bed_220mm/`).

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`, with the settings line above (wall loops 3, 6 top / 6 bottom shell layers):
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The plate (120 × 98 × 9 mm) fits the full 180 × 180 × 180 mm on one plate. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-274, red-cabbage kitchen chemistry): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice the plate with the settings line; check in the preview that the well floors show no sparse infill; replace the model estimates.
- **Leak test (right after printing, 10 min; booklet p2):** fill every well with water, 10 minutes on a dry sheet of paper: no wet spot.
- **Bowl check:** the plate lies flat in the family's bowl and does not rock.
