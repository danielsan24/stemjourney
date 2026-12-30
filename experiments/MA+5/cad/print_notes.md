# MA+5 The Oval-Drawing Machine: print notes

The parametric source is `ma_plus_5.py` (build123d); the sizes of the mechanism are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| cross (two crossed grooves, four thin webs for the tape) | 1 | `out/cross` | 120 × 120 × 8.0 | PLA | underside down, grooves up | 0.20 mm | stock (15 %) | 23.9 | 0.67 |
| slider (block with a peg; both are the same) | 2 | `out/slider` | 31 × 8 × 16.0 | PLA | block down, peg up | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| arm (holes B, 1, 2, 3 and one for the pencil holder) | 1 | `out/arm` | 147 × 22 × 4.0 | PLA | flat, letters up | 0.20 mm | stock (15 %) | 9.2 | 0.26 |
| pencil holder | 1 | `out/holder` | 20 × 31 × 44.0 | PLA | standing on its foot | 0.20 mm | stock (15 %) | 5.7 | 0.16 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **41.8 g** (hard cap 90; design ≤ 72) | **1.32 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints one plate: `cross` ×1, `slider` ×2, `arm` ×1, `holder` ×1 (the pencil holder).

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, sliced, not printed): 39.5 g, 1.71 h for the one plate. The card says: about 40 g, about 1.7 h.
- Grams and hours in the table are a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.
- **Pencil holder:** it stands 44 mm tall, and the strip of its foot on the cross's side touches the bed over only about 1.2 mm of width (1.6 mm less the 0.4 mm bevel). If it comes loose, print it alone from `single_parts` with a brim and peel the brim off. On the 180 mm plate the holder lies at the front edge of the bed (y = 0): move it inwards before you switch a brim on, or the brim runs off the bed.

## Mesh checks (`check_mesh.json`)
- All parts are watertight, one body each. No bridge and no overhang above 45°: the relief under every hole of the arm, the pencil holder's hole too, is a 45° bevel. The window under the pencil holder is a steep gable.
- Walls: cross 6.8 mm beside a groove, 2.0 mm floor, 1.6 mm webs; arm 3.6 mm between two peg holes, 4.2 mm beside the holder hole; pencil holder 2.25 mm round the bore, 1.6 mm at the foot of its inner side. No rule-23 deviation.
- Smallest part: slider, 31 × 8 × 16 mm. No part is under 30 mm in its longest size.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| slider in a groove | free sliding | `M.BLOCK_W`, `M.GROOVE_FREE` | groove 8.4 for a block of 8.0 | play 0.25 / 0.55 | works across the range; loose: tape shim (below); the fit stays free over the whole ±0.15 mm. Too tight all the same: 20 strokes to and fro, else reprint the slider with X-Y contour compensation −0.1 mm |
| peg in an arm hole | free turning | `PEG_D`, `M.PEG_FREE` | hole 6.4 for a peg of 6.0 | play 0.25 / 0.55 | loose: tape shim (below); free over the whole ±0.15 mm; loose is harmless. Tight peg hole: peel the first-layer lip off the hole, turn the peg in it 20 times, else reprint the arm with X-Y hole compensation +0.1 mm |
| arm over the pencil holder | free, drops on | `KEY`, `KEY_FREE`, `KEY_CUT` | hole 13.6 for a square of 13.2 | play 0.25 / 0.55 | loose: tape shim (below); free over the whole ±0.15 mm; two cut corners let it on one way only. Tight holder hole: first turn the holder the right way round and peel the lip off the hole's lower edge, else reprint the arm with X-Y hole compensation +0.1 mm |
| pencil in its holder | free + 0.15 for a bought object | `M.PENCIL_NOM`, `M.PENCIL_FREE`, `M.BORE` | bore 8.7 for a nominal pencil of 8.2 (play 0.50); takes 7.0 to 8.5 | bore 8.55 / 8.85: play 0.35 / 0.65 for 8.2, 0.05 / 0.35 for 8.5 | loose: paper sleeve round a thin pencil. Tight: at a bore of 8.55 mm a pencil of 8.5 mm has only 0.05 mm of play; take a thinner pencil, else reprint the holder with X-Y hole compensation +0.1 mm |

**A shim for a loose fit** (never needed for the drawing; a loose fit is harmless). Stick one layer of sticky tape on the part, and take it off again if the fit drags: on both long sides of the slider's block (groove), once round the peg (arm hole), on two neighbouring sides of the holder's square (holder hole). The slider must still run with one fingertip, and the arm must still drop by its own weight. A tight fit has no shim: rub it in, else reprint as in the table. Not bench-tested.

The pencil bore is the size of insert L of MA-1 (`experiments/MA-1/cad/ma_1.py:46-49`). S, M and L are not needed here: a loose pencil lags along the line, which hardly changes the shape (`../model.py`). The week 1 coupon does not measure pencils.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: x right along the paper's long side, y away from the reader, z up, paper 0, middle of the cross 0. `machine(parts, hole, angle)` gives the posed parts of every picture; angle 0 = arm to the right.
1. **Cross** flat on the paper, A left and right. A fold shows in the V-notch at each groove end. Tape goes on the four webs (1.6 mm high).
2. **Sliders** drop in from above; pegs up. With the arm to the right: slider B in the middle, slider A 32 mm to its right (hole 1) or 52 mm (hole 3).
3. **Pencil holder** on the fold, 122 mm right of the middle, cut corners outwards.
4. **Arm**, letters up, over the holder's tube, then onto the pegs. Its underside is 10 mm above the paper: it rides on the sliders and on the holder's shoulder, 2 mm above the cross. The pegs stand 4 mm out of it.
5. **Pencil** down through the bore. The top of the tube is 44 mm above the paper.
6. **Slider A into another hole:** pencil out, arm straight up over the tube, slider A 20 mm outwards, arm down.

**Clearances through the full turn:** the two sliders stay 3.1 mm apart or more (hole 1). The holder stays 2.3 mm or more from the cross with all play used up (hole 3). Its foot reaches 136 mm sideways and 104 mm up and down from the middle: inside A4 and Letter. At the end of its travel in hole 3 a slider sticks 7.5 mm out of the open groove end; 23.5 of its 31 mm stay guided.

**Loads (model estimates, not bench-tested).** Push at the pencil: about 1.1 N, under 2.1 N in 19 of 20 simulated homes. A peg pushed with 50 N bends to 4.7 MPa. With nobody holding it, about 0.06 N at the top of its tube tips the pencil holder: the hand on the pencil keeps it upright. Nothing is raised and nothing can fall.

## Print quantities per file
| file | qty |
|---|---|
| `out/cross` | 1 |
| `out/slider` | 2 |
| `out/arm` | 1 |
| `out/holder` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MA+5/`.

## After printing
Peel off loose strings and any sharp first-layer lip, above all in the grooves and holes. Test fit: each slider runs along both grooves and across the middle with one fingertip; the arm drops over the pegs and over the pencil holder by its own weight; the pencil slides down through the holder by itself. The day before: build it once and push the arm round once without a pencil.

**One colour only?** Fine. Letters and numbers are cut 0.8 mm deep; a pencil rubbed over them makes them easier to read.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-143): a classical construction; no outside geometry and no outside number.

## Needs a human
- **Bench test:** does a child of 9 get the pencil all the way round, changing hands; does the holder stay flat on the paper; does the tape hold the cross through two ovals; how much a thin pencil wobbles; the paper sleeve; the reprint with contour compensation.
- **Test fit and trial by a grown-up:** see "After printing".
