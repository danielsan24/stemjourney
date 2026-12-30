# LO+5 Push-Stick Logic Gates: print notes

The parametric source is `lo_plus_5.py` (build123d); the sizes of the mechanism are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tray (two grooves, a yard, a channel with 0 and 1) | 1 | `out/tray` | 82 × 152 × 9.4 | PLA | underside down, grooves up | 0.20 mm | stock (15 %) | 33.5 | 0.94 |
| push stick (both are the same) | 2 | `out/stick` | 16 × 69 × 12.0 | PLA | flat, head up | 0.20 mm | stock (15 %) | 4.0 | 0.11 |
| window slide | 1 | `out/slide` | 22 × 43 × 4.0 | PLA | flat | 0.20 mm | stock (15 %) | 2.2 | 0.06 |
| U-piece (middle piece 1) | 1 | `out/u_piece` | 76 × 38 × 8.0 | PLA | flat | 0.20 mm | stock (15 %) | 4.9 | 0.14 |
| bar (middle piece 2) | 1 | `out/bar` | 72 × 6 × 10.0 | PLA | top down, peg up | 0.20 mm | stock (15 %) | 2.5 | 0.07 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **51.1 g** (hard cap 90; design ≤ 72) | **1.58 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints one plate: `tray` ×1, `stick` ×2 (the push sticks), `slide` ×1 (the window slide), `u_piece` ×1 (the U-piece), `bar` ×1.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, sliced, not printed): 46.7 g, 1.6 h for the one plate. The card says: about 47 g, about 1.6 h.
- Grams and hours in the table are a **model estimate** (`tools/check_mesh.py`), plus 0.15 h for the plate. Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- All parts are watertight, one body each. No bridge, no overhang above 45°.
- Walls: tray floor 2.4 mm (1.6 mm under the cut figures), side walls 3 mm; bar and U-piece 6 mm; the outer ends of a push stick's shoulders 1.6 mm. No rule-23 deviation.
- Smallest part: window slide, 22 × 43 × 4 mm. No part is under 30 mm in its longest size.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| push stick in its groove | free sliding | `SHANK_W`, `STICK_FREE` | groove 10.4 for a stick of 10.0 | play 0.25 / 0.55 | free over the whole ±0.15 mm, so no slot, shim or variant. Too tight all the same: 20 strokes to and fro, else reprint the stick with X-Y contour compensation −0.1 mm |
| window slide in its channel | free sliding | `SLIDE_W`, `SLIDE_FREE` | channel 22.4 for a slide of 22.0 | play 0.25 / 0.55 | the same, reprint the slide |
| peg of the bar in the slot | free turning | `PEG_D`, `PEG_FREE` | slot 6.4 for a peg of 6.0 | play 0.25 / 0.55 | the same, reprint the bar |
| U-piece between the side walls | free sliding | `YARD_HALF`, `M.U_FREE` | yard 76.0 for a U-piece of 75.5 | play 0.35 / 0.65 | the same, reprint the U-piece |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame = the tray's frame: x right, y away from the reader, z up, table 0. `machine(parts, piece, a, b)` gives the posed parts of every picture: `piece` is `"u_piece"`, `"bar"` or `None`, `a` and `b` the push of stick A (left) and stick B (right), 0 to 28 mm. Everything drops in from above and lifts out again; nothing clicks.
1. **Tray** flat, A and B towards the reader. **Window slide** into the channel, tip towards the reader; its shoulders rest on two lips and the window stands over 0.
2. **Push sticks** into the grooves, heads towards the reader. Shoulders inside, heads outside: each stick can go 28 mm and no further.
3. **U-piece** between the side walls, arms away from the reader. The other way round it does not go in.
4. **Bar** instead of the U-piece, peg down into the slot. The bar is printed upside down.

**Way of the middle piece:** 18 mm to the tip of the window slide, then 10 mm with it: from 0 to 1. The slide's far stop is 1 mm beyond that. One stick with the bar: it leans 27°, its middle goes 14 mm, and 2.5 mm of the gap are left (not 18 − 14 = 4 mm, because a leaning bar and round ends reach a little further).

**Bringing everything home:** near edge on the table, far edge lifted about 11 cm (45°). In the model the stickiest home needs 37°. Past upright the parts fall out.

**Loads (model estimates, not bench-tested).** A stick moves the U-piece with about 0.35 N, at most 0.7 N at friction 0.5. It would lock like a crooked drawer only above friction 0.70. The bar pushed with 50 N at one end against a stuck middle: 28 MPa. Nothing is raised, so there is no tipping load.

## Print quantities per file
| file | qty |
|---|---|
| `out/tray` | 1 |
| `out/stick` | 2 |
| `out/slide` | 1 |
| `out/u_piece` | 1 |
| `out/bar` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/LO+5/`.

## After printing
Peel off loose strings and any sharp first-layer lip, above all in the two grooves, the long slot and the slide's channel. Test fit: each push stick, the window slide and the U-piece run to and fro with one fingertip; the bar's peg runs along the whole slot; with all parts in the tray, everything slides home when the far edge is lifted. The day before: all four pushes with the U-piece and all four with the bar.

**One colour only?** Fine. The figures 0 and 1 and the letters are cut 0.8 mm deep; a marker makes them easier to read.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-404): OR and AND by levers and bars are a public idea; no outside geometry and no outside number.

## Needs a human
- **Bench test:** does everything slide home at 45°; does the bar's middle really stop short of the slide with one stick; how far a fast push throws the bar; can a child of 9 push both sticks with thumb and finger; are the cut figures readable without a marker; the reprint with contour compensation.
- **Test fit and trial by a grown-up:** see "After printing".
