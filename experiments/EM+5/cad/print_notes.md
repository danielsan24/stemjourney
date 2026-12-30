# EM+5 Charge You Can Carry: print notes

The parametric source is `em_plus_5.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie: the frame flat, the plate with its disc down and its knob up.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| pad frame | 1 | `out/pad_frame` | 110 × 100 × 5.0 | PLA | flat, as it lies on the plate | 0.20 mm | stock (15 %) | 17.7 | 0.50 |
| plate | 1 | `out/plate` | 80 × 80 × 120.0 | PLA | disc on the bed, knob up | 0.20 mm | stock (15 %) | 25.4 | 0.71 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **43.1 g** (hard cap 90; design ≤ 72) | **1.36 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate: 38.7 g, 2.42 h** (OrcaSlicer, stock profile; `release/slicer.json`). The card says: about 39 g, about 2.4 h. One plate on a 220 mm bed, two on a 180 mm bed. Sliced, not printed.
- The table is a **model estimate** (`tools/check_mesh.py`): 43.1 g, 1.36 h. The slicer needs longer because the stem is tall and thin and every small layer must cool. Light tier; no shrink pass needed.
- Limits (`check_mesh.json`): design target 72 g and 3.6 h, hard cap 90 g and 5 h.

## Mesh checks (`check_mesh.json`)
- Both parts pass: one closed mesh each, no supports, no bridges. The knob's underside leans out at 42°.
- Thinnest walls: ribs of the pad frame 2.4 mm, disc of the plate 3 mm.
- Plate 80 mm across, knob 34 mm, pad frame 110 × 100 mm. If the stem ever snapped, both pieces would still be over 30 mm.

## Fits
Nothing is pressed, clipped or screwed, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

| joint | class | parameter(s) | nominal | at ±0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| wrapped plate between the tapes on the pad | clearance only (looser than the free class) | `PLATE_D`, `FRAME_W`, `TAPE_ON_SHEET`, `FOIL_ROOM` | 1.0 mm each side (front and back), 6.0 mm (left and right) | 0.85 mm, 5.85 mm | cover less of the sheet with tape; a plate that rests on the tape still works |
| bottle sheet on the frame | taped | `SHEET_T` 0.2 to 0.5 mm, `TAPE_W_MIN` 15 mm | 1.5 mm of tape left to fold under | 1.35 mm | wider tape |

## Geometry for the card (checked in `assembly_checks()`)
1. The open grid keeps the sheet 5 mm above the table. The top of the ribs is 29 % of the area; the widest open cell is 25.1 mm.
2. The frame is the template for cutting the sheet: its corners are round (8 mm), so the sheet has no sharp corner.
3. A foil square of 14 cm covers the underside, the edge and the top of the disc to 13 mm from the middle of the stem. Its corners reach the stem: fold them down flat, off the stem.
4. 93 mm of bare plastic lies between the foot of the stem and the knob: the hand holds only the knob.
5. Pushed sideways at the knob with 10 N while the disc is pressed down: 10.7 MPa across the layers of the stem, under half of the 25 MPa assumed for PLA (model estimate, two wall loops only, not bench-tested).
6. No part carries a raised load. The plate standing on its disc tips at 0.17 N sideways at the knob (solid mass; model estimate, not bench-tested): it only falls over on the table.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip. The underside of the plate must feel smooth.
2. **Test fit:** the pad frame lies flat and does not rock; the plate stands in the middle of it with about 1 cm of frame showing at the front and at the back.
3. **The days before:** cut the bottle sheet round the frame, rinse and dry it, tape it on with the inside of the bottle up. Every cut edge is under tape.
4. **The day before:** do both tests once. The strip must swing over after the touch; if not, help rows or a drier day.

5. **If the plate comes loose or wobbles while it prints:** stop the print, clean the bed and print it again with the slicer's 5 mm brim. Trim the brim off smooth. With the brim it is 90 mm across and still fits a 180 mm bed. The plate is 120 mm tall on a 14 mm stem and has not been made yet.

## Print quantities per file
| file | print | when |
|---|---|---|
| `pad_frame` | 1 | always |
| `plate` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing on the card depends on colour. Use ordinary PLA; a carbon-filled or "conductive" filament would let the charge run into the hand.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-325): no geometry, text or images copied. The model in `../model.py` is an own calculation with no outside numbers.

## Needs a human
- Print both parts; check that the plate stays on the bed to the top.
- Bench run on a dry day with two makes of bottle: does the strip swing over from two fingers away after a touch, and hang still without one? Model: 85 % of homes on the first go, 99 % after the help rows.
- Measure from how far the strip swings over, how many lifts one rubbing gives, and what a woollen sock adds.
- Does the sheet lie flat after a day under tape? Do 30 strokes loosen the tape?
- Is the tick really as small as calculated (at most 0.14 mJ)?
- Nothing here has been made or bench-run yet.
