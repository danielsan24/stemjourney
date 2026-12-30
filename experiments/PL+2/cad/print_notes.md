# PL+2 The Shake Table Towers: print notes

The parametric source is `pl_plus_2.py` (build123d); the sizes that set the swaying are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been made on a printer yet.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tower | 2 | `out/tower` | 76 × 170 × 26.0 | PLA | lying on its front | 0.20 mm | 100 % | 33.9 | 0.95 |
| thick tower | 0 | `out/tower_thick` | 76 × 170 × 26.0 | PLA | lying on its front | 0.20 mm | 100 % | 43.3 | 1.21 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **67.9 g** (hard cap 90; design ≤ 72) | **2.05 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints the same file, `tower`, twice.

## Settings and estimates
Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 100 %.

- Only the infill differs from the stock 0.20 mm PLA profile; it stands in `print/settings.yaml`. The roof is the weight that sets the rhythm. With the stock 15 % it weighs about 40 % as much (volume model): the towers swing faster and less far, and the difference is clear in 77 % of simulated homes, not 99 %.
- **Slicer estimate** (`release/slicer.json`, Bambu Lab A1 profile, 100 % infill): **67.3 g, 2.01 h**, one plate. Sliced, not made yet. The card says: about 67 g, about 2 h. This includes the thin brim that the stock profile adds by itself (about 0.8 g a tower); it comes off with the strings.
- The table above is the volume model with the settings line above: 2 × 33.9 g and 2 × 0.95 h, with 0.15 h for the plate (rounded: 67.9 g and 2.05 h; light tier; no shrink pass needed). `check_mesh.json` lists the single parts at the tool's own 20 % infill (19.3 g and 21.4 g); its total is at 100 %.
- **The optional pair of thick towers** in place of the two towers: 2 × 43.3 g = 86.5 g and 2.57 h (volume model), **85.1 g and 2.45 h** (slicer estimate, Bambu Lab A1). Under the 90 g and 5 h caps.
- No supports, no brim. The tower lies on its front: do not stand it up in the slicer.

## Mesh checks (`check_mesh.json`)
- Both parts are watertight, one body, no overhang, no bridge.
- **Two deviations from the wall rule (rule 23: 1.6 mm where a wall carries load), both on purpose.** First, the two upright walls of `tower` are 0.8 mm thick (`--minwall tower=0.8`), two printed lines side by side. They are the springs of the experiment: at 1.2 mm and the same depth they would be more than three times as stiff. They lie along the bed, so they bend along the printed lines, not across the layers. With the roof 60 mm to one side the plastic stretches 0.7 %.
- **Second,** the two walls of `tower_thick` are 1.2 mm, not 1.6: stiffness goes with the cube of the thickness, so a 1.6 mm wall of the same depth would be 2.4 times as stiff, too stiff to swing at a speed a hand can follow. With the roof 60 mm to one side the plastic stretches 1.1 %.
- **The way out:** `tower_thick`, no wall thinner than 1.2 mm, its walls less deep (3.6 mm, not 5.5) and its roof deeper and heavier (22.4 mm, not 16) to keep the swing slow: 2.3 to 3.3 swings a second, middle 2.8. T cut into the back of the roof. Use it when a wall of the tower comes out with gaps or breaks, always as a pair. The difference is clear in 90 % of simulated homes. The variant files hold the pair (one plate on a 220 mm bed, two on a 180 mm bed): print all of them, at 100 % infill.
- **No notch at the clamped ends:** each wall, with its fillets, runs 1 mm into the roof at full depth from the bed up, as it does at the base, so the 0.4 mm first-layer bevel does not cut across the wall. `assembly_checks()` tests near the bed (0.02 to 0.39 mm up) that the section is one piece, for `tower` and `tower_thick`.
- Base plank and front edge 2.4 mm. Every part is 170 mm long: no small part.

## Fits (rule 25)
None. The tower is one piece, and no bought object goes into a hole. So no S/M/L variant and no fit coupon is needed.

| size that matters | parameter | nominal | what happens at the edge of its range |
|---|---|---|---|
| wall thickness | `M.T_WALL` | 0.8 | 0.74 to 0.88 mm is in the simulated homes: rhythm 1.6 to 2.6 swings a second, all varied at once. Outside it (model, 2000 homes each): at 0.65 mm the middle rhythm is 1.1 a second and the difference is clear in 99 %; at 0.95 mm it is 2.9 a second and clear in 89 % |
| way of the card between the books | `M.STROKE` | 7.5 | set by the family with a pencil; 6 to 11.5 mm is in the simulated homes |
| space between the roofs | `M.GAP_TOWERS` | 90 | the roofs touch in 2 % of homes: a harmless tap |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Use frame: x left to right, y away from the reader, z up, top of the card 0. `scene(dx, sway_left, sway_right, cross)` gives the posed parts of every picture; `tower(sway=…)` draws bent walls.
1. **Card** 300 × 210 mm, long side towards the child. **Towers** on it with their flat fronts to the child, 110 mm from the near edge, 90 mm apart. Tape goes over both ends of each base plank onto the card: 20 mm of plank is free behind each wall. Until it is taped a tower tips forward at 4 degrees, so a hand stays on it.
2. **Books** left and right of the card, starting 120 mm from its near edge: the child's hands stay clear of the gaps. A pencil in one gap sets the way.
3. **First shake:** both towers plain. The walls bend left and right only.
4. **Paper cross** on the front of one tower: two strips 170 × 15 mm, from a low corner of the base's front edge to the opposite high corner of the roof, 68 degrees from level. The grown-up holds the roof from behind: a push from the front of about 2.8 N (280 g), with the roof 4 cm back, would bend the walls for good; for a thick tower about 1.8 N (180 g) (model estimates, not bench-tested).
5. **Second shake.**

**It comes apart again:** peel the tape. Nothing clicks or sticks.

## Print quantities per file
| file | qty |
|---|---|
| `out/tower` | 2 |
| `out/tower_thick` | 0 (optional, then 2) |

One plate on a 220 mm bed, two plates on a 180 mm bed. Print pack: `dist/print/PL+2/`.

## After printing
Pull off strings and any sharp first-layer lip by hand. Test: hold the base, push the roof 2 cm sideways with one finger, let go. It must swing left and right about twice a second, and both towers must do the same. The day before: try the whole card once.

**One colour only?** Fine.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers, infill 100 %. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`make slice EP=PL+2`: 8 of 8 plates clean, OrcaSlicer 2.5; `release/slicer.json` keeps the A1 totals only, so all three are recorded here, plates as in the print pack, infill 100 %):

| slicer profile | plates | two towers | plates | two thick towers |
|---|---|---|---|---|
| Bambu Lab A1 | 1 | 67.0 g, 2.00 h | 1 | 85.1 g, 2.45 h |
| Bambu Lab P2S | 1 | 66.9 g, 1.90 h | 1 | 85.0 g, 2.31 h |
| Bambu Lab A1 mini | 2 | 67.0 g, 2.21 h | 2 | 85.1 g, 2.61 h |

The 67.3 g and 2.01 h above are the same two towers in the slicer's own layout.

Nothing was made on a printer. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-101): no outside geometry and no outside number.

## Needs a human
- **Bench test:** the rhythm and the damping of a real tower (both assumed in the model); how wide the roofs swing when a child pushes; how straight a child of 6 tapes the strips; whether tape holds on the textured front of the print; how often the walls can bend before one cracks.
- **Trial by a grown-up the day before:** see "After printing".
