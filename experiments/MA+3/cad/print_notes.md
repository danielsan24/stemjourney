# MA+3 Soap Film Shortcuts: print notes

The parametric source is `ma_plus_3.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote). Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| triangle base | 1 | `out/base_triangle` | 100 × 64 × 26.4 | PLA | flat side down, pins up | 0.20 mm | stock (15 %) | 9.8 | 0.27 |
| triangle frame | 1 | `out/frame_triangle` | 72 × 64 × 3.0 | PLA | flat, as exported (chamfered side of the holes down) | 0.20 mm | stock (15 %) | 5.5 | 0.15 |
| square base | 1 | `out/base_square` | 100 × 72 × 26.4 | PLA | flat side down, pins up | 0.20 mm | stock (15 %) | 15.5 | 0.43 |
| square frame | 1 | `out/frame_square` | 72 × 72 × 3.0 | PLA | flat, as exported (chamfered side of the holes down) | 0.20 mm | stock (15 %) | 7.4 | 0.21 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **38.2 g** (hard cap 90; design ≤ 72) | **1.21 h** (hard cap 5; design ≤ 3.6) |

Plain PLA, best in a **dark colour**: the thin bright films show best against dark plastic. Stock 0.20 mm PLA profile, nothing to change, so no entry in `print/settings.yaml`. No supports, no brim.

## No part of another station is needed
Every family prints the same four files, one of each.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, not printed): **35.5 g, 1.42 h** for the one plate. The card says: about 35.5 g, about 1.4 h.
- The table is the **volume model** (`tools/check_mesh.py`), a rough check that assumes 20 % infill (`check_mesh.json`, `estimator`), while the stock profile prints 15 %: 38.2 g, 1.21 h with 0.15 h for the plate. Light tier (target 72 g, 3.6 h); no shrink pass needed.

## Mesh checks (`check_mesh.json`)
- All parts are closed meshes, one body each. No bridge, no overhang over 45°: the bevels of the outer edges are 0.6 mm high and 0.55 mm wide; the pins only get thinner upwards.
- Walls: base plate 2.4 mm; frame 3.0 mm thick, 2.8 mm of plastic outside each hole. No rule-23 deviation.
- Smallest part: triangle frame, 72 × 64 mm. No small part. A pin that snaps off would be about 24 mm long: a choking hazard, so the card has the foot of each pin looked at before every session.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| frame on the pins | wedge | `HOLE_D`, `PIN_D`, `TAPER` | hole 5.2, pin 6.0 thinning to 4.4 | with both parts off, the frame stops 2.1 mm higher or lower: films 15.9 to 20.1 mm high, pin tips 0.9 to 5.1 mm above the frame | the taper is the adjustment: the frame stops where pin and hole are equally wide, so no S/M/L variant is needed |

The taper is 4° a side, so the wedge holds by rubbing. The cling film is caught between pin and hole; up to 0.05 mm of crumpled film on each side moves the frame up by less than 0.8 mm. The film height does not change the shape of the roads. The week 1 coupon is not needed: no bought object goes into a hole.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Use frame: x to the right, y away from the reader, z up, base on the table at 0, middle of the board 0. `board(kind)` gives the posed parts of an assembled board, `board(kind, lift=30)` the frame held above the pins, `film_road(kind)` and `film_road(kind, turned=True)` the soap films from above (**answer: last page only**); a film is a sheet from z = 2.4 to 20.4.
1. **Pins:** 60 mm from middle to middle on both boards. The triangle base has its two ears at the front corners, the square base at the middle of the left and right side.
2. **Clear top:** cling film about 11 × 11 cm under the frame, folded up over the sides and taped on top, so that the clear top is level with the frame's underside. No step inside, nothing for a film or an air bubble to catch on.
3. **Frame on:** straight down over the pins, through the film. It stops 18 mm above the base; the pin tips stand 3 mm above the frame.
4. **Dip:** the board is 100 mm long and 26 mm high; it needs 26 mm of water. The mix stands at least 40 mm deep. The ears start 3 mm outside the pins' plastic, so thumbs stay clear of the films.
5. **Comes apart:** the frame goes straight up; nothing clicks.

**What can break (model estimate, not bench-tested):** a sideways push of about 24 N (2.4 kg) at a pin's tip breaks it at the foot (25 MPa between layers, assumed). So: press beside the pins, straight down. No raised load: the frame weighs a few grams and the board is lifted by its base.

## Print quantities per file
| file | qty |
|---|---|
| `out/base_triangle` | 1 |
| `out/frame_triangle` | 1 |
| `out/base_square` | 1 |
| `out/frame_square` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MA+3/`.

## After printing
1. Peel off loose strings and any sharp first-layer lip, above all round the pins and in the holes.
2. Test fit without cling film: each frame slides down over the pins of its base, stops by itself near the top of the pins, and holds when the board is lifted by its ears. It comes off straight up.
3. Before the child joins: draw the dots, make the clear tops, mix the soapy water, dip the triangle board once.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-308): no outside geometry and no outside number.

## Needs a human
- **Bench test, most important:** do the films stay on all pins when the board is lifted flat, and how often? How long do they last with ordinary dish soaps, 1 part to 10? The share of good dips and the life of the films are assumptions.
- Does the cling film stay smooth and taped after ten dips? Does the frame hold on wet pins?
- Are the films easy to see from above on dark and on light plastic?
- How hard a push breaks a pin.
