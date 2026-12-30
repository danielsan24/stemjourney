# EM+2 Weighing an Invisible Pull: print notes

The parametric source is `em_plus_2.py`: the stand is a build123d solid; nut and screw are round, so every surface is a radius r(angle, height) swept into one closed mesh (no booleans, no helical sweep). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points and the pose of the screw), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate: the screw stands on its closed lid, open end up.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand | 1 | `out/stand` | 112 × 70 × 64.4 | PLA | its base on the bed, slots up | 0.20 mm | stock (15 %) | 30.5 | 0.85 |
| nut | 1 | `out/nut` | 60 × 92 × 42.0 | PLA | its foot on the bed | 0.20 mm | stock (15 %) | 18.9 | 0.53 |
| screw | 1 | `out/screw` | 57 × 52 × 47.0 | PLA | its lid on the bed, open end up | 0.20 mm | stock (15 %) | 20.4 | 0.57 |
| nut_L (looser nut, only if the test fit asks for it) | 0 (1 in `fit_variants.3mf`) | `out/nut_L` | 60 × 92 × 42.0 | PLA | its foot on the bed | 0.20 mm | stock (15 %) | 19.0 | 0.63 with its own plate |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **69.8 g** (hard cap 90; design ≤ 72) | **2.1 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**66.7 g, 2.3 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`): one plate on a 220 mm bed, one on a 180 mm bed. The spare `nut_L` is not in these figures; its plate loads and slices too. Sliced, not made yet. The table above is the volume model, a rough check only.

## The reused parts
The magnet wand and coin capsule R of EM-1 are used as they are. They are not in this print pack and not in its grams and hours. A family without them prints `wand` and `capsule_R` from `dist/print/EM-1/single_parts/` (12.1 g and 5.2 g, model estimate) on one plate with one pause at 6.2 mm, and seals the coin first, the magnet last (`experiments/EM-1/cad/print_notes.md`). `em_plus_2.py` imports `experiments/EM-1/cad/em_1.py` and poses the real wand in every slot.

## Mesh checks (`check_mesh.json`)
- All three parts and `nut_L` pass: closed meshes, one body each, no overhang over 45°.
- Threads: flanks at 42.7° from vertical. The nut's thread starts with a 42° cone.
- Bridges: the shelves of the stand span 16.8 mm between the side walls.
- Walls: stand 1.6 mm; screw 1.6 mm behind the thread; nut 1.6 mm below the thread and 1.65 mm behind it. Lid 3.0 mm, 2.4 mm under the ring.
- `"sliced": false` in `check_mesh.json` and in `out/bed_180mm/plates.json` belongs to the volume model and the plate layout. The slicer run is `make slice EP=EM+2`.

## Fits
Every value is the room **per side**; the total (both sides together) stands next to it.

| joint | class | parameter(s) | nominal, per side (total) | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| screw in nut, across | free | `CLEAR_R` | 0.35 mm all round (0.70 mm on the diameter) | 0.20 / 0.50 | too stiff: turn it in and out ten times. Still stiff: print `nut_L` (`fit_variants.3mf`): 0.45 mm (0.90 mm) |
| screw in nut, along the axis | free | `CLEAR_AX` | 0.30 mm at each flank (0.60 mm play up and down) | 0.15 / 0.45 | the same; `nut_L`: 0.40 mm (0.80 mm) |
| capsule R between the ribs | free | `CAP_PLAY` | 0.35 mm all round (0.70 mm on the diameter) | 0.20 / 0.50 | two strips of tape hold it |
| wand handle in a slot, sideways | free | `SLOT_PLAY` | 0.40 mm on each side (0.80 mm) | 0.25 / 0.55 | the wand wobbles sideways: one strip of tape along one side of the handle |
| wand handle in a slot, above | free | `SLOT_OVER` | 0.60 mm above, none below: the handle lies on its shelf (0.60 mm) | 0.45 / 0.75 | weight and pull press the handle's front down. It rocks: one strip of tape on top of the handle |
| wand handle, end | free | `END_PLAY` | 0.50 mm behind the end (0.50 mm) | 0.35 / 0.65 | the handle slides to and fro: one strip of tape over its end |

- **Smallest distance between two flanks:** 0.20 mm nominal (0.30 mm along the axis, flanks at 42.7° from vertical); 0.27 mm in `nut_L`.
- **Why `CLEAR_AX` is 0.30 mm, less than 0.35:** it is also the play of the screw. The magnet lifts the screw through this play, so more of it makes the turns less equal. The `nut_L` play of 0.80 mm changes the 9-of-10 range of a reading by 1 g at most (model estimate).
- **Why `SLOT_OVER` is 0.60 mm, more than 0.50:** it is the room over the handle, under a ceiling that is a 16.8 mm bridge and may sag a little. The handle must still slide in.
- `nut_L` looks like the nut. Use it instead of the nut, never both.

Every joint is free across ±0.15 mm; the only fit variant is `nut_L`. **The fit coupon is not needed for this card.**

## Geometry for the card (checked in `assembly_checks()`)
1. The stand's front stands level with the edge of the scale's platform. The middle of the magnet is 62 mm outside it; the nut's foot stays 32 mm and the pointer 31 mm clear of the platform's edge.
2. The handle goes 42 mm into its slot and meets a back wall. The front below the lowest slot is closed but for a 4 mm crack, so there are only three ways in.
3. Slots 12.8 mm apart. With the screw turned right down, one of them leaves a gap of 17 to 30 mm for every platform between 14 and 53 mm above the table: enough for the paper gap and four turns. The card asks for 16 to 50 mm: at 16 mm the top slot still leaves more than 17 mm when the head hangs down by its full play.
4. The screw has 30 mm of travel; at least 10 mm of thread stay in the nut. Right-handed: clockwise from above goes down, 4 mm a turn.
5. From the magnet to the coin there are always at least 5.0 mm of plastic: wand 1.0, lid 3.0, capsule 1.0.
6. **Loads (model estimates, not bench-tested).** Largest pull in 4000 simulated homes: 325 g (3.2 N), 62 mm outside the stand's front. The full bottle holds the stand down with 1.7 times that. Without the bottle the wand alone tips the stand over. Nut, screw and capsule weigh about 53 g if solid: the magnet lifts them, so the nut's feet are taped.
7. The handle bends by about 0.1 mm under the largest pull. Its play lets the head hang about 0.9 mm lower than the slot; this does not change while the magnet pulls.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also in both threads.
2. **Test fit:** screw into the nut until the rim sits on the nut, and out again, with two fingers. Still stiff after ten turns in and out? Print `nut_L` (`fit_variants.3mf`) and use it instead of the nut. Handle of the wand into each slot.
3. **The day before:** capsule R into the screw, smooth face first, letter R towards you, two crossed strips of tape. Cut a strip of paper, about 2 cm wide and 10 cm long. Choose the slot (gap of at least 17 mm). Try steps 3 to 8 once.

## Print quantities per file
| file | print | when |
|---|---|---|
| `stand`, `nut`, `screw` | 1 each | always |
| `nut_L` | 0 (1 in `fit_variants.3mf`) | only if the screw is still stiff in the nut after ten turns |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Yes.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-336): no geometry, text or images copied. No outside numbers in the CAD.

## Needs a human
- Slice the plate with the Prusa CORE One+ and Creality K3 profiles, when they are available, and record it. Until then grams and hours for those two printers are a model estimate.
- Print the three parts. Does the screw turn with two fingers, without catching?
- Does tape hold the nut down while the screw is turned under the magnet?
- Bench run: the grams after 0 to 4 turns (model: 68 to 202, 19 to 55, 7 to 16, 2 to 6, 0 to 2 in 9 of 10 homes).
- Does a common kitchen scale keep its zero for the five readings, and does it follow a change of a few grams after tare?
- Does the taped capsule stay against the lid?
- Nothing here has been made or bench-run yet; all numbers are model estimates.
