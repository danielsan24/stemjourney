# PL+5 Count the Wind: print notes

The parametric source is `pl_plus_5.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| rotor | 1 | `out/rotor` | 162 × 162 × 56.4 | PLA | the cross on the bed, cups standing, closed hub top up: as in use | 0.20 mm | stock (15 %) | 37.2 | 1.04 |
| handle | 1 | `out/handle` | 50 × 50 × 161.0 | PLA | foot on the bed, tip up: as in use | 0.20 mm | stock (15 %) | 24.2 | 0.68 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **61.4 g** (hard cap 90; design ≤ 72) | **1.87 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**55.7 g, 3.0 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`): one plate on a 220 mm bed, two on a 180 mm bed. Sliced, not made yet. The table above is the volume model, a rough check only.

## Mesh checks (`check_mesh.json`)
- Both parts pass: closed mesh, one body, no overhang over 45°. The lower edge of every cup rises at 45°, the roof is a gable. No layer starts in the air.
- Bridges: only the 4 mm flat seat inside the hub and the 4 mm wide cut corner at the top of each cup.
- **Walls:** every wall is at least 1.2 mm straight through. The cups are 1.21 mm (lower sides) and 1.43 mm (roof) straight through, 1.49 and 1.95 mm as the printer lays them, level (`assembly_checks.json`, `cup_walls_mm`). `cad_check` measures 1.21 mm at the 5th percentile of the rotor; its smaller single values lie at sharp edges, where a ray crosses a corner. The walls weigh about 7 g more than those of an earlier version with 0.87 mm; the rotor then turns on a quick walk in 93 % of simulated homes instead of 97 %.
- **`"sliced": false`** in `check_mesh.json` and in `out/bed_180mm/plates.json` belongs to the volume model and the plate layout that wrote those files: they slice nothing. The slicer run is a separate one, `make slice EP=PL+5`, with its result in `release/slicer.json`.
- Sizes: rotor 162.4 × 162.4 × 56.4 mm, handle 50 × 50 × 161 mm. Nothing is a small part. The outer and upper corners of the cups are cut flat and the backs end in a blunt square 5.4 mm wide.

## Fits
| joint | class | parameter(s) | nominal | hole −0.15 and neck +0.15 mm | hole +0.15 and neck −0.15 mm | adjustable feature |
|---|---|---|---|---|---|---|
| rotor hanging on the handle's tip | hangs by its own weight, wide clearance | `HOLE_R0`, `SEAT_R`, `NECK_R0`, `NECK_R1`, `TIP_R` | handle may lean 11.1° before the hub touches the neck | 10.6° | 11.5° | none needed: hold the handle more upright |

Nothing is pressed, clipped, glued or screwed, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

## Geometry for the card (checked in `assembly_checks()`)
1. The rotor hangs on a round nib of 1 mm radius, 1.6 mm high. The neck behind it is 8 mm across with a sloping shoulder, so the top of the handle is blunt.
2. The rotor's centre of mass lies 13.4 mm below the nib: it hangs level when the handle leans a little. It must be lifted 41 mm before it comes off.
3. The hand holds the 75 mm grip under a disc 50 mm across; the rotor turns 16 mm above the disc.
4. At 3 turns a second, the fastest count a child can follow, the rim moves at 1.6 m/s and the rotor (37 g) holds about 16 mJ: a light tap (model estimate, not bench-tested).
5. The neck snaps at about 31 N sideways at its tip, about the weight of 3 kg (25 MPa across layers assumed; model estimate, not bench-tested).
6. Standing on a table with the rotor on, the device tips easily: it is held in the hand or laid down, not left standing.

## If the handle comes loose from the plate
It is 161 mm tall on a foot 44 mm across and needs no brim on a clean plate. It comes loose? Stop the print, wash and dry the plate, and print the handle again with the slicer's default brim; peel the brim off by hand afterwards.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also inside the rotor's hole.
2. **Test fit:** rub pencil lead on the nib, hold the handle upright, hang the rotor on it and push a cup gently. It turns on by itself for 5 seconds or more, without rubbing on the handle.
3. **The day before:** cut a paper strip of 2 × 6 cm; colour it dark if the rotor is light. Look at the outdoor place.

## Print quantities per file
| file | print | when |
|---|---|---|
| `rotor` | 1 | always |
| `handle` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Yes. The marked cup gets a paper strip: dark on a light rotor, white on a dark one.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-359): no geometry, text or images copied.

## Needs a human
- Print the plate and do the test fit. Is the nib round enough? The model assumes that it rubs 0.25 to 0.9 mm from the axis.
- Bench run: time how long the rotor turns on after a gentle push (model: 7 to 26 s in 9 of 10 homes).
- Count three times in the open and three times behind a wall on a day when small twigs move (model: 2 to 15 and 0 to 3 turns), and once on a quick walk without wind (model: 2 to 9 turns).
- Drop the rotor from table height: do the cups hold?
- Nothing here has been made or bench-run yet; all counts are model estimates.
