# MA+4 The Bridge That Holds Itself Up: print notes

The parametric source is `ma_plus_4.py` (build123d); the sizes of the weave are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| long stick (three notches; all six are the same) | 6 | `out/long_stick` | 152 × 8 × 6.0 | PLA | flat on its side | 0.20 mm | stock (15 %) | 5.2 | 0.15 |
| cross stick (round, one flat, two ring marks; all three are the same) | 3 | `out/cross_stick` | 88 × 8 × 6.8 | PLA | flat side down | 0.20 mm | stock (15 %) | 2.9 | 0.08 |
| deck (lip one side, rings for the pot on the other) | 1 | `out/deck` | 72 × 72 × 6.4 | PLA | rings down, lip up | 0.20 mm | stock (15 %) | 14.5 | 0.41 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **54.4 g** (hard cap 90; design ≤ 72) | **1.7 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints the same three files: `long_stick` ×6, `cross_stick` ×3, `deck` ×1.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, not printed): 49.0 g, 1.72 h for the one plate. The card says: about 49 g, about 1.7 h.
- Grams and hours in the table above are a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate): 54.4 g, 1.7 h. The 20 % is on purpose more than the stock 15 %. Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- All parts are watertight, one body, with no bridge. The only overhang above 45° is on the cross stick: the 1.2 mm wide floors of the ring marks, just above the bed, reach about 56°, about 3 mm² per stick. No support needed.
- Walls: long stick 6.0 mm wide, 6.0 mm high under a notch; cross stick 6.8 mm at the ring marks; deck 2.4 mm, 1.6 mm under the pot rings (V-shaped grooves, 1.2 mm wide, 0.8 mm deep), lip 2.4 mm. No rule-23 deviation.
- Smallest part: deck, 72 × 72 mm; the cross stick is 88 mm long. No small part.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| cross stick in a notch | free | `M.D_ROD`, `M.NOTCH_CLEAR` | notch 8.4 for a stick of 8.0 across | 8.25 / 8.55; with both parts off, 0.10 play is left | open notch: the stick lies in it by its own weight, so no S/M/L variant is needed |
| deck lip over the four stick ends | loose | `LIP_CLEAR`, `LIP_H` | 2.0 all round | 1.85 / 2.15 | it drops on; the lip is 4 mm high |

The notch is an arc of 58° to each side, the flat of the cross stick only 45°: turned any way round, the stick sits at the same height and does not roll. The week 1 coupon is not needed: no bought object goes into a hole.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Use frame: x along the bridge, y away from the reader, z up, table 0, middle 0. `stage(parts, 1)`, `stage(parts, 2)`, `bridge(parts)`, `bridge(parts, with_deck=True)`, `bridge(parts, frames=2)` and `stage(parts, "pile")` give the posed parts of every picture.
1. **Level pair** (inside, 14 mm each side of the middle, just outside the ring marks): middle notch up, end notches on the left and right cross sticks. **Middle cross stick** in the two middle notches, on top. 19 mm high.
2. **Left pair** (just outside the level pair, 21 mm from the middle): under the left cross stick, over the middle one. Lift the left cross stick by both ends to about 5 cm; it settles with its middle 28 mm above the table. This half stands by itself. The right cross stick now lies loose under the level pair's right notches.
3. **Right pair** (outermost, 28 mm from the middle): under the right cross stick, over the middle one. Lift the right cross stick, and the level pair with it, to about 6 cm; it settles at 44 mm. The bridge stands: 77 mm high, 219 mm from foot to foot, outer pairs at 28°.
4. **Deck:** lip down over the four top stick ends, rings up. Its top is 79 mm above the table.
5. **Middle cross stick out:** 13 mm of it stand out on each side as a grip. With the outer pairs held and lifted 0.3 mm it slides out with nothing in the way.
6. **What is left:** a flat pile, 20 mm high.
7. **9–12, left cross stick out instead:** the level pair and the right pair stand as a smaller bridge, 44 mm high; the left pair leans on the middle cross stick.

**What holds what (model estimates, not bench-tested).** Every contact only pushes; with these notches the bridge stands even with no friction at all. Full load 2.25 N (200 ml, pot, deck). The pot may stand up to 19 mm off the middle. A sideways push of 0.9 N at the water's middle tips pot and deck; a pot with a 5 cm bottom alone tips at 1.2 N. On a slippery table the feet can slide first. Bending of a long stick: 1 MPa with the pot, 23 MPa at a push of 50 N (5 kg). The deck cannot slide off: its lip reaches 4 mm down round the stick ends.

## Print quantities per file
| file | qty |
|---|---|
| `out/long_stick` | 6 |
| `out/cross_stick` | 3 |
| `out/deck` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MA+4/`.

## After printing
Peel off loose strings and any sharp first-layer lip, above all in the notches and round the stick ends. Test fit: a cross stick drops into every notch by its own weight and slides out sideways without force. The day before: build the bridge once with the deck and the full pot; it must stand for one minute.

**One colour only?** Fine. Cross sticks in a second colour make over and under easier to see.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-119): no outside geometry and no outside number.

## Needs a human
- **Bench test:** the build by a child of 6 with one helper; the pot on the deck for an hour; whether the cross stick slides out without a knock; whether the sticks always drop to the flat pile and do not catch on each other; how hard a push breaks a stick.
- **Test fit and trial by a grown-up:** see "After printing".
