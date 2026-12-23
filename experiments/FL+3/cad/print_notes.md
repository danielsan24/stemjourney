# FL+3 Beetle Boats: print notes

The parametric source is `fl_plus_3.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

Print settings, whole plate: wall loops 3, sparse infill 100 %, top shell layers 10, bottom shell layers 10, seam Back. No supports, no brim. The boats must hold water. In the table the *infill* column is written by a shared tool: read "100 %" for every part. The grams and hours per part are the stock-infill model; a solid beetle is 3.8 g.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| round boat | 1 | `out/round_boat` | 73 × 73 × 12.0 | PLA | flat, open side up; 3 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 9.8 | 0.28 |
| pointed boat | 1 | `out/pointed_boat` | 103 × 37 × 12.0 | PLA | flat, open side up; 3 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 9.6 | 0.27 |
| beetle | 12 | `out/beetle` | 32 × 32 × 4.0 | PLA | flat, marks up; 100 % infill | 0.20 mm | stock (15 %) | 2.5 | 0.07 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **65.3 g** (hard cap 90; design ≤ 72) | **1.98 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**63.4 g, 1.94 h** (OrcaSlicer, Bambu Lab A1, the settings above; `release/slicer.json`), one plate on a 220 mm bed, two on a 180 mm bed. Sliced, not printed. The volume model in `check_mesh.json` is a rough check only.

## Mesh checks (`check_mesh.json`)
- No overhang over 45°, no bridge, no support. Every part lies flat as it is used.
- Walls 1.25 mm (three wall loops), not load-bearing: the water stands at most 12 mm high against them. Round floor 1.2 mm, pointed floor 1.8 mm; the thicker floor gives both boats about the same plastic (7.96 and 7.74 cm³, 0.3 g apart).
- Beetles are solid, 32 × 32 × 4 mm: wider than the 31.7 mm small-parts cylinder, no cavity, nothing sealed in.

## Fits
| joint | class | parameter(s) | nominal | worst case, beetle +0.15 and boat −0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| three beetles side by side in the round boat | free (+0.53 per beetle) | `ROUND_D`, `WALL`, `BEETLE_D` | +0.53 | +0.31 | a beetle that does not lie flat goes on top |
| two beetles side by side in the pointed boat | free (+0.88 per beetle) | `POINT_W`, `POINT_TIP`, `WALL`, `BEETLE_D` | +0.88 | +0.58 | as above |

No part is pressed, clipped or screwed, so there are no S / M / L variants.

## Geometry for the card (checked in `assembly_checks()`)
1. Both boats: 12 mm high, 228 mm of wall round the edge, about 9.5 g. Round boat Ø 72.6 mm; pointed boat 103 × 37 mm, tips rounded to R3.
2. First layer: three beetles in the round boat, two in the pointed boat. The next layer lies on top.
3. The beetle's marks (head line, wing line, 4 spots) are cut 0.8 mm into the top; the underside is plain, so beetles stack flat.

## Test fit (adult, right after printing, 10 minutes)
1. Lay three beetles flat in the round boat and two in the pointed boat.
2. Float each boat empty for 5 minutes. Look and feel inside: dry is good. Wet inside: print that boat again with flow +5 % and slower walls. Never seal it with glue.

## Print quantities per file
| file | print | when |
|---|---|---|
| `round_boat` | 1 | always |
| `pointed_boat` | 1 | always |
| `beetle` | 12 | always |

## Printer compatibility
Stock profile, with the settings above: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**One colour only?** The beetles' marks read by shadow. Colouring them is not needed for the experiment.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-196): no geometry, text or images copied.

## Needs a human
- Print the plate and do the test fit above.
- Bench run: load each boat until it sinks, three times; record the counts and whether water bulges above the rim. Model: pointed 4 to 8, round 7 to 12, the round boat always 3 or more ahead (`oracle.json`).
- Nothing here has been made or bench-run yet; all counts are model estimates.
