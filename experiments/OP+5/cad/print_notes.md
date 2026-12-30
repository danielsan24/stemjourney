# OP+5 The Spinning Picture Drum: print notes

The parametric source is `op_plus_5.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`. The same run writes `../expected.md` and `../strip.svg` (the picture strip, true size).

Stock 0.20 mm PLA profile, no supports, no brim. **Dark filament** (black, dark blue, dark brown): this is part of the experiment, see "After printing" for a light one. Leave the parts as they lie on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| drum | 1 | `out/drum` | 92 × 92 × 69.0 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 49.7 | 1.39 |
| base | 1 | `out/base` | 144 × 64 × 21.4 | PLA | flat plate on the bed, pin up | 0.20 mm | stock (15 %) | 16.4 | 0.46 |
| easy base (only if the drum stays stiff in the test fit) | 0 | `out/base_easy` | 144 × 64 × 21.4 | PLA | flat plate on the bed, pin up | 0.20 mm | stock (15 %) | 16.4 | 0.46 |
| **volume model total** (1 plate, +0.15 h each); **use the slicer figure: 62.9 g, 2.07 h** | | | | | | | | **66.1 g** (hard cap 90; design ≤ 72) | **2.0 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**62.9 g, 2.07 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on either bed size. Sliced only; nobody has made it yet. This is the total to use and to quote. The table above is the volume model, a rough check. `fit_variants.3mf` (one `base_easy`, only if asked for) is not in either total.

## Mesh checks (`check_mesh.json`)
- All three files pass: closed mesh, one body. Walls: drum 1.6 mm, base plate 3 mm (2.2 mm under the easy base's dent).
- Bridges: the hub's closed top 10.4 mm, the top of each slit 4 mm. The pin's tip and foot are 45° cones.
- Longest part: base, 144 mm. No part is under 30 mm.

## Fits
| joint | class | parameter(s) | nominal | both parts 0.15 mm off | adjustable feature |
|---|---|---|---|---|---|
| drum on the base's pin (10 mm) | free, turning | `TURN_CLEAR` | 0.40 mm on the diameter | 0.10 to 0.70 mm (2 × 0.15): still free; the rim dips 3.1 mm at most, the gap to the base is 4 mm | stiff: clear the hole, rub the pin's tip with a soft pencil; still stiff: print `base_easy` (pin 0.3 mm thinner) |
| drum on the easy base's pin (9.7 mm) | free, turning | `TURN_CLEAR` + `PIN_EASY` | 0.70 mm on the diameter | 0.40 mm where the holes come out tight; the rim dips 3.1 mm at nominal | only for a drum that is stiff on the normal base |
| paper strip inside the drum | free | `R_IN`, `PITCH`, `TAB` | 1.3 mm of room for the 12 boxes | 0.9 mm | the last tab slides behind box 1 and takes up the room |

In the model one pin and one bore stay free with both parts 0.15 mm off, but 0.10 mm of room is little. So there is one looser spare, `base_easy`: pin 9.7 mm, marked with a round dent (8 mm wide, 0.8 mm deep) near the end of the tab. Do not start with it on a printer whose holes come out wide: the drum would wobble more.

**Week 1 fit-gauge coupon (`print/fit_coupon/`):** it shows whether this printer makes holes tight. If it does, start with `base_easy`. No bought object goes into this card's parts, so no ladder number is needed.

## Geometry for the card (checked in `assembly_checks()`)
1. The strip is two halves of 6 boxes, each 138 mm + 6 mm tab = 144 mm long, 24 mm high. It stands on the drum's floor and ends 3.4 mm below the slits. Pictures face inwards.
2. The drum goes straight down on the pin: the pin's tip meets the closed top of the hub, 14.4 mm of pin stand inside the drum. It hangs on the small tip (2 mm wide), so it rubs close to the middle. It lifts off again by hand.
3. 4 mm of air between drum and base. Slits are 4 mm wide, bars between them 20 mm. No child's finger fits into either.
4. The rim is 76 mm above the table. From 30 cm away the whole travel of the ball is in view from an eye 74 to 124 mm above the rim (18 to 25° down). The hub, 16 mm high, does not hide it.
5. The tab reaches 66 mm beyond the drum; a ridge 52 mm from the pin keeps fingers off the drum.
6. Raised load: none. If nobody holds the tab, 0.28 N at the rim tips the thing over, so the tab is always held. 5 N sideways at the rim gives 3.7 MPa in the pin. Model estimates, not bench-tested.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip: slits, pin, hole under the drum. **Clear the hole (grown-up only):** scrape its wall and its rim with the blunt end of a pencil, then look inside with a light. Pull out any strand that sags from the closed top of the hub with tweezers: that top is a 10.4 mm bridge, and the pin's tip rubs on it.
2. **Test fit:** drum on the pin, tab held, one brisk push. It keeps turning for about 3 seconds and does not touch the base (model: 2.9 s in the worst 5 % of homes, 5.9 s in the middle one). Stops sooner? Clear the hole, rub the tip with a soft pencil. Still stiff: print `base_easy` (pin 0.3 mm thinner) from `fit_variants.3mf` and use it instead.
3. **Light filament?** Colour the drum's whole outside black with a felt pen that writes on plastic, the day before.
4. **The day before:** copy the strip twice at 100 % (one for the trial, one left whole for the child), build once, look once, in the place and light of the session.

## Print quantities per file
| file | print | when |
|---|---|---|
| `drum` | 1 | always |
| `base` | 1 | always |
| `base_easy` | 0 (1 in `fit_variants.3mf`) | still stiff after clearing the hole and rubbing the tip: print base_easy (pin 0.3 mm thinner) |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (`tools/slice_check.py`, OrcaSlicer): the plate and `fit_variants.3mf` load and slice cleanly for the A1, P2S and A1 mini. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-078): no geometry, text or images copied. No outside dimension is used.

## Needs a human
- Slice the plate with the Prusa CORE One+ and Creality K3 profiles too.
- Print the plate. Does the drum turn freely on the tip, for how long after one push, and how much does it wobble?
- Look through the slits: do the balls clearly go up and down, and how many people see it at once? Friction, speed of the push and what a child needs to see are all assumed.
- A light drum coloured black with a felt pen: does the ink hold, and is it dark enough?
- Soft pencil on the pin's tip: does it help?
- A strip copied on a home printer: does it stand against the wall?
