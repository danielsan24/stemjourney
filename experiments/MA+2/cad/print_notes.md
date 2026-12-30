# MA+2 The Two-Arm Drawing Machine: print notes

The parametric source is `ma_plus_2.py` (build123d); the sizes that set the drawing are in `../model.py`; the gears, board and pins come from `experiments/MC-1/cad/mc_1.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| pen stand (foot, key for the long arm, V for the marker) | 1 | `out/stand` | 51 × 44 × 62.0 | PLA | standing on its foot | 0.20 mm | stock (15 %) | 13.6 | 0.38 |
| long arm (holes 1 and 2) | 1 | `out/long_arm` | 149 × 16 × 4.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 7.1 | 0.20 |
| short arm (two pegs) | 1 | `out/short_arm` | 86 × 14 × 16.7 | PLA | flat, pegs up | 0.20 mm | stock (15 %) | 4.6 | 0.13 |
| handle (turns the big gear, carries the long arm) | 1 | `out/handle` | 39 × 14 × 9.6 | PLA | lying on its flat side | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| handle L (thin peg 6.15 mm; only if the handle lifts out by itself) | 0 (variant) | `out/handle_L` | 39 × 14 × 9.6 | PLA | lying on its flat side | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **26.8 g** (hard cap 90; design ≤ 72) | **0.9 h** (hard cap 5; design ≤ 3.6) |

## Parts of station 2 (MC-1)
Not reprinted: board ×1, gear45 ×1 (the big gear), gear30 ×1 (the small gear), pin ×2 (the size that fitted there). A family without them prints `board` ×1, `gear45` ×1, `gear30` ×1, `pin_M` ×2 from the MC-1 pack, `single_parts/`: 54.4 g, 2.50 h (slicer estimate, stock profile, sliced as one set on 2026-12-30; one plate on a 220 mm bed, two on a 180 mm bed; not printed).

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, sliced, not printed): 23.5 g, 1.39 h for the one plate. The card says: about 24 g, about 1.4 h. `fit_variants.3mf` (one `handle_L`, only if asked for) is not in this total.
- Grams and hours in the table are a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- All parts are watertight, one body each. No bridge, and no overhang above 45° except two small ones that print without support: the first 0.5 mm of the handle's thin peg beside its flat, and the 0.2 mm steps in the top slope of the band groove. The two rails of the pen stand's foot are bevelled 1 mm in over 1.25 mm of height, so only 3 mm of each rail's width touches the bed and, in use, the ink. The groove for the rubber band slopes back at its top.
- Handle: the ring round its thin peg opens at 45°, so its roof prints without support when the handle lies on its flat. The two bed edges of the collar are bevelled 0.4 mm: a first-layer lip there cannot tilt the handle on the gear or lift the long arm.
- Walls: pen stand 3.6 mm behind the band groove; long arm 3.8 mm beside a hole; short arm 4 mm. No rule-23 deviation.
- Smallest part: handle, 39 mm long. No part is under 30 mm in its longest size.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| thin pegs (handle, short arm) in the crank holes of MC-1 | slip fit of MC-1 | `PEG_D` = `mc_1.CRANK_PEG`, `mc_1.CRANK_HOLE` | hole 6.3 for a peg of 6.0 | play 0.15 / 0.45 | turns freely over the whole ±0.15 mm. Handle lifts out by itself: variant `handle_L`, next row. Tight: peel the lip off the hole, turn the peg in it 20 times, else reprint with X-Y contour compensation −0.1 mm |
| thin peg of the variant `handle_L` | one step tighter, MC-1's `CRANK_PEG_TIGHT` | `PEG_D_L` | hole 6.3 for a peg of 6.15 | play 0.00 / 0.30 | only for a printer whose first handle lifts out by itself; marked L on the flat side of the grip; one in `fit_variants.3mf`. The short arm has no variant: the long foot and the thick peg keep it in place |
| long arm on the handle | free turning | `GRIP_D`, `M.BORE_FREE` | hole 8.45 for a grip of 8.0 | play 0.30 / 0.60 | the same |
| thick peg of the short arm in hole 1 or 2 | free turning | `JOINT_D`, `M.BORE_FREE` | hole 8.45 for a peg of 8.0 | play 0.30 / 0.60 | the same |
| long arm on the key of the pen stand | free, drops on | `KEY_W`, `M.KEY_L`, `M.KEY_FREE` | hole 6.4 wide for a key of 6.0 | play 0.25 / 0.55 | the same. The wrong way round, the arm meets the column and cannot go down |
| marker in the pen stand | V with a rubber band | `V_DEEP`, `MARKER_D` | 8 to 14 mm | any | the rubber band; no variant. The marker's middle moves by 4.2 mm between the thinnest and the thickest, which hardly changes the drawing |

The Week 1 fit-gauge coupon (`print/fit_coupon/`) has no ladder for these fits. If its holes came out tight on your printer, use the remedy for a tight fit in this table.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: MC-1's board frame, x right, y away from the reader, z up, table 0. `machine(P, C, hole, turns)` gives the posed parts of every picture; `core_parts()` gives the parts of MC-1. `oracle.json` holds the two drawn lines (`path_1_mm`, `path_2_mm`).
1. **Gears** on their pins, pins in holes 45 and T30. Arrows at 90° (on the triangle) and 86°: this is in mesh, and looks parallel. One tooth (12°) to either side still runs free.
2. **Paper:** its near long edge against the two far feet of the board, 51 mm from the board's middle; its middle on the line of the big gear's triangle. The drawing stays 10 mm or more inside A4 and Letter.
3. **Handle** in the big gear: the collar carries the long arm 33 mm above the table.
4. **Pen stand** on the paper; its shelf is 33 mm high too, so the long arm lies level. Arm over the grip and over the key.
5. **Short arm:** 37.2 mm above the table, over the long arm. Its long foot stands on the small gear, its thick peg goes through hole 1 or 2 and ends 0.6 mm above the pins.
6. **Marker** in the V, tip on the paper; rubber band in the groove, 46 to 55 mm above the paper.

**Clearances through both turns, both holes** (posed solids, 48 positions each: overlap 0 mm³): pen stand to board or gears 6.5 mm or more; short arm to handle 29 mm or more; the arms stay 28° to 120° apart, so they never lock in line. In hole 1 the foot of the stand leaves the near edge of the paper for a moment, left of the board: no tape goes on the board's left or far side, and only the tips of the sheet's corners are taped (12.6 mm free on a Letter sheet).

**Loads (model estimates, not bench-tested).** 20 N sideways, far more than turning needs: 11 MPa in the thin peg of the short arm, 33 MPa in the thin peg of the handle, which is printed lying so that the layers run along it. Its root has the same 1 mm fillet as the short arm (`PEG_FILLET`), sunk in a ring 1.2 mm deep in the collar's face (`RELIEF_T`, `RELIEF_W`): the rest of the face, a band 1.7 mm wide, sits flat on the gear and carries the long arm at exactly 33 mm. The 33 MPa is the plain bending stress at the gear's face and leaves out what is left of the notch effect; the peg can still snap, so the card says that nobody forces the handle, and the peg is looked at before every session. The rub under its foot cannot tip the pen stand up to a friction of 0.45; about 0.04 N at the top of a 14 cm marker tips it when the arms are off, so it is held while the marker goes in. Nothing is raised and nothing can fall.

## Print quantities per file
| file | qty |
|---|---|
| `out/stand` | 1 |
| `out/long_arm` | 1 |
| `out/short_arm` | 1 |
| `out/handle` | 1 |
| `out/handle_L` | 0 (1 in `fit_variants.3mf`) |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MA+2/`.

## After printing
Peel off loose strings and any sharp first-layer lip, above all under the foot of the pen stand, in the holes and round the handle's collar. Test fit: the long arm drops over the handle and over the pen stand by its own weight; the thick peg drops into hole 1 and hole 2; the thin pegs drop into the crank holes of the gears and turn freely. The day before: build it once and draw one whole picture.

**One colour only?** Fine. The numbers 1 and 2 are cut 0.8 mm deep; a pencil rubbed over them makes them easier to read.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`), plate and `fit_variants.3mf`; not printed. The same two files of `bed_220mm/` also sliced without a warning on 2026-12-30 with OrcaSlicer's own stock profiles for the Prusa CORE One HF with a 0.4 mm nozzle (process 0.20mm SPEED, Generic PLA): 24.7 g, 1.25 h for the plate. The CORE One+ uses the CORE One profiles (`print/compatibility.md`). The K3 is compatible by bed size and stock profile only: the slicer used here has no K3 profile, so the parts were not sliced for it.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-020): a generic mechanism; no outside geometry and no outside number.

## Needs a human
- **Bench test:** does the ink dry before the foot of the pen stand slides over it; does the foot catch on the near edge of the paper (the trial on page 2 of the card looks for it); does the marker press hard enough for a line without gaps; does the handle stay in its hole, and does `handle_L` cure it if not; does the rubber band hold thin and thick markers; the reprint with contour compensation.
- **Slice for the K3** in the maker's own slicer: no K3 profile was at hand here.
- **Test fit and trial by a grown-up:** see "After printing".
