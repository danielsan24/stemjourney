# DY-4 The Stubborn Spinner: print notes

The parametric source is `dy_4.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`; named points for the figures in `features.json` (use frame: belly on the table at z = 0, deck up); the parts in `parts.json`. The family prints from the print pack `dist/print/DY-4/` (written by `tools/print_pack.py`).

**Two printed parts:** spinner 1 and spinner 2. The same hull (lower half of an ellipsoid, 85 × 24 mm, 11 mm deep, flat deck) and two solid bumps (round lobes 20 mm across, 5 mm thick, level with the deck). Spinner 1: bumps straight across from each other at the middle. Spinner 2: bumps at opposite diagonal corners. A number 1 or 2 is cut into the deck; no arrow, no words.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| spinner 1: 85 mm half-ellipsoid belly, two bumps straight across the middle, number 1 | 1 | `out/spinner_1` | 85 × 52 × 11.0 | PLA | deck on the bed, belly up; no supports, no brim | 0.12 mm (fine belly) | **100 %** | 17.4 | 0.49 |
| spinner 2: the same belly, two bumps at opposite diagonal corners, number 2 | 1 | `out/spinner_2` | 85 × 47 × 11.0 | PLA | deck on the bed, belly up; no supports, no brim | 0.12 mm (fine belly) | **100 %** | 17.3 | 0.49 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **34.7 g** (hard cap 90; design ≤ 72) | **1.12 h** (hard cap 5; design ≤ 3.6) |

Print settings: wall loops 3, top shell layers 6, bottom shell layers 4, sparse infill 100 %, layer height 0.12 mm (or variable layer height, finest on the belly).

## Estimates
- **Per part (model estimate):** mesh volume × 1.24 g/cm³ at 100 % infill: spinner 1 17.4 g, spinner 2 17.3 g (CAD solid mass 17.5 g each, spec §8); hours at 8 mm³/s solid: 0.49 h each; 2 × 0.49 + 0.15 h plate = 1.12 h, 34.7 g. (`check_mesh.json` per-part est_grams 7.9 / est_hours 0.32 come from the tool's 20 % infill estimator and are not the print setting.)
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` with the print settings line above (100 % infill: solid). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. The tool's hours assume 8 mm³/s and do not count the finer layers; at 0.12 mm layers a slicer will likely give more (see "Needs a human").
- **Solid masses** (volume × 1.24 g/cm³): spinner 1 17.49 g, spinner 2 17.50 g (difference 0.01 g, asserted ≤ 0.3 g). Stage 1 planned 22 g each; the as-built belly is 11 mm deep (planned 14) so the centre of mass sits well under the roll curve.

## Mesh checks (`check_mesh.json`)
- Every part watertight, one body, no supports, no raft, no brim (the whole deck is on the bed: 85 × 24 mm plus both bumps).
- **Overhangs:** none. The belly rises from the deck's rim and curves inward; the bumps are 5 mm posts standing on the bed with a 1 mm chamfer on their top edge.
- **Bridges:** the cut number's first-layer spans: 3.5 mm (spinner 1) and 6.0 mm (spinner 2) at z 0.8, under the 20 mm cap (`check_mesh.json`).
- **Walls:** solid parts; thinnest feature the 5 mm bumps. Both parts 85 mm long: no small parts. A snapped bump (20 × 5 mm) is a small piece and goes in the bin.
- **Fine layers:** the belly is the top surface of the print, so 0.12 mm layers (or variable layer height) make it smooth without sanding (stage 1 judgement call). A rough or stringy belly is reprinted.

## Fits
No fits: nothing mates with anything (no bore, peg, slot or snap), so there are no fit variants and no test fit of a joint. The adult check right after printing is: both spinners rest level on the table, bellies smooth, bumps solid, numbers readable.

## Assembly geometry and the mechanism (checked in `assembly_checks()`)
1. Nothing to assemble. Put each spinner on the bare, hard table, deck up, number on top.
2. Computed on the solids: centre of mass 7.15 mm above the table on both, under the belly's roll radius 13.1 mm (it rests upright and rocks back); centre of mass on the hull axis (stands level).
3. Mass axes: spinner 1 0.0° off the hull axis; spinner 2 10.5° (stage 1 range 8–16°). The diagonal's sign is chosen so that it turns back when spun to the **left (anticlockwise seen from above)**.
4. Rolling rigid-body simulation of the belly on a flat table (rolling without slipping, energy drift 1e-8 undamped; damping 0.3/s assumed, not measured), a gentle 0.8 turn per second spin: spinner 2 spun left stops turning and turns back after about 1.0 s, back spin about 0.66 of the start speed (slower: no energy is made); spun right it just stops; spinner 1 never turns back either way; tapping an end of spinner 2 starts it turning to the right, spinner 1 does not turn. Model estimate, not spun.
5. Rocking clearance: the bumps stay above the table up to 12° of rocking (simulated rocking 5.2°).
**Retention / raised loads:** none; one solid part each, nothing carried. Model estimate, not bench-tested.

## What to expect (`oracle.json`, model estimate)
`model.py` with the as-built skew (10.5°): spinner 2, 4 gentle left spins on a hard table: 3.4 (about 3 of 4); right spins 0; spinner 1 0. Hull length 85 mm.

## Print quantities per file
- `spinner_1`, `spinner_2`: ×1 each, one plate (`dist/print/DY-4/bed_220mm/plate_1.3mf`).

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, **with both spinners at 100 % infill and 0.12 mm layers** (or variable layer height):
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The largest part, spinner 1 (85 × 52 mm), fits the full 180 × 180 × 180 mm; both fit one plate. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-162, rattleback seed, licence not established, read for understanding only): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice `dist/print/DY-4/bed_220mm/plate_1.3mf` at 100 % infill and 0.12 mm layers; replace the model estimates.
- **Adult spin check (right after printing, 2 min; booklet p2):** on the bare table, spin spinner 2 gently to the left (anticlockwise seen from above, less than one turn each second) 4 times: it should stop and turn the other way on at least 2 of 4 (model about 3). Spin spinner 1 the same: it never turns back. If spinner 2 turns back only when spun to the right, see the next line.
- **The spin check, failing case:** spinner 2 turns back when spun gently to the left on a bare table (the simulation's direction); if it turns back to the right instead, the skew sign in `dy_4.py` (`SKEW_SIGN`) is wrong for real PLA and must be flipped before release.
- **Weigh the spinners:** both about 17.5 g, within 1 g.
