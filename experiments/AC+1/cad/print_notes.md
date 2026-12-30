# AC+1 The Wave Ladder: print notes

The parametric source is `ac_plus_1.py` (build123d). It reads `../model.py` and fails if a size or weight there is not its own. Meshes go to `out/`, previews to `out/preview/`. Results: `check_mesh.json` (meshes), `assembly_checks.json` (sizes measured on the solids).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| bar | 12 | `out/bar` | 140 × 14 × 2.4 | PLA | flat, dot up | 0.20 mm | stock (15 %) | 3.2 | 0.09 |
| handle | 2 | `out/handle` | 140 × 19 × 4.4 | PLA | flat | 0.20 mm | stock (15 %) | 5.2 | 0.15 |
| rack | 2 | `out/rack` | 34 × 168 × 7.6 | PLA | flat, slots up | 0.20 mm | stock (15 %) | 6.2 | 0.17 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **60.8 g** (hard cap 90; design ≤ 72) | **2.0 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (`release/slicer.json`, nobody has made the parts): 53.1 g, 2.59 h, two plates. OrcaSlicer 2.5.4 with `make slice EP=AC+1` (`tools/slice_check.py`), run again 2026-12-29: 6 of 6 plates clean, that is 2 plates each with the stock profiles of the Bambu Lab A1, P2S and A1 mini. `release/slicer.json` keeps the A1 figures only. The CORE One+ and the K3 were not sliced. The card says about 53 g, about 2.6 h.
- The table is a **model estimate** (volume model at the settings below; `check_mesh.json` and `assembly_checks.json` give the same 60.8 g). Light tier (at most 72 g and 3.6 h).
- Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock; no part needs other settings). No brim, no supports.

## Mesh checks (`check_mesh.json`)
All parts are watertight and one body, with no overhang and no bridge: every hole and slit stands upright on the bed. Thinnest walls: 1.6 mm (floor of the rack), 1.8 mm over the hole of a bar and 1.9 mm beside it, 2.0 mm (fins).

## Fits (rule 25)
| joint | class | parameters | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| string (0.7 to 1.5 mm) in the hole | free, bought object | `HOLE_D` 3.0 | +1.5 on the thickest string | +1.35 / +1.65 | none needed: room for one turn of tape round the tip |
| string in the slit | press fit by taper | `SLIT_TOP` 1.9, `SLIT_END` 0.3 | jams 4.4 (0.7 mm string), 5.4 (1 mm string), 7.1 (1.5 mm string) mm above the flat edge; the slit ends at 3.2 | 0.7 mm: 5.0 / 3.8; 1 mm: 6.0 / 4.8; 1.5 mm: 7.7 / 6.5 | how far the string is pulled down; another string |
| bar (2.4 mm) or handle (4.4 mm) in its slot of the rack | free | `SLOT_CLEAR` 0.5 | +0.50 | +0.35 / +0.65 | none needed: works over the whole range |
| string of the roll in the middle hole | free, bought object | `MID_HOLE_D` 3.5 | +2.0 on the thickest string | +1.85 / +2.15 | none needed |

The Week 1 fit-gauge coupon (`print/fit_coupon/`) has no ladder for string; the test fit of one bar with the string you will use takes its place.

No S / M / L variant: one slit takes every allowed string. The string comes out when it is pushed back up into the hole. No snap fit.

## Assembly geometry (checked in `assembly_checks()`)
1. The slit narrows by 7.1 degrees to each side: it holds the string by itself when friction is above 0.12.
2. In the two racks, end to end, the 14 parts stand 24 mm apart (middle to middle), with 21.6 mm for fingers between two bars. The second rack is turned half round. Nothing overlaps.
3. The string's path is 636 mm; a piece of 1200 mm leaves 282 mm at each end to pull and to tie.
4. Hanging, 21.6 mm of air between two bars: turned bars cannot touch.
5. A bar hangs flat to within 3.6 degrees with every allowed string.
6. A pull of 30 N at the middle of a handle held at its ends gives at most 29.8 MPa with a solid section assumed, and 43.1 MPa when only the shell counts (2 wall loops, 5 top and 3 bottom layers, no infill), over the assumed limit of 40: the shell reaches 40 at about 28 N. In use the strings carry about 1.6 N at most, 2.3 MPa in the shell. All are model estimates.
7. Raised load: the ladder and its roll hang from the child's hands; there is no stand that can tip. The strings form a closed loop through both handles; the roll's string is tied through a closed hole.

## Print quantities per file
| file | qty |
|---|---|
| `out/bar` | 12 |
| `out/handle` | 2 |
| `out/rack` | 2 |

Two plates on both bed sizes. Print pack: `dist/print/AC+1/`.

## After printing
Peel off loose strings of plastic and any first-layer lip, above all in the holes and slits and in the slots of the racks. Push the string through a hole of one bar and pull it down into the slit: it must jam before the end. Stand a bar and a handle in a rack: they drop in and lift out freely. The day before, try the wave once.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-245): no outside geometry and no outside number.

## Needs a human
- **Does every string hold in the slit?** Cotton and smooth string, 0.7, 1.0 and 1.5 mm. The grown-up's test fit checks it in each home.
- **The slit's lower end** (0.3 mm) may close in the print: that is allowed, the string jams above it.
- **Does the wave come back clearly?** The fading time is assumed. The grown-up tries it the day before.
- **Handle:** pull it by hand after printing; the strength is an estimate.
