# MS+2 The Overflow Can Detective: print notes

The parametric source is `ms_plus_2.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| can | 1 | `out/can` | 110 × 90 × 169.0 | PLA | rim on the bed, foot up (upside down) | 0.20 mm | stock (15 %) | 70.7 | 1.98 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **70.7 g** (hard cap 90; design ≤ 72) | **2.13 h** (hard cap 5; design ≤ 3.6) |

**Print settings:** stock 0.20 mm PLA profile, then **wall loops 4, top shell layers 6, bottom shell layers 6** (`print/settings.yaml`). No supports, no brim. The can prints upside down, rim on the plate: leave it as it lies.

## No MS-1 part is needed
Every family prints the same one file, with or without station 1, and needs no size from the week 1 coupon.

## Estimates
- **Slicer estimate** (`release/slicer.json`, not printed): 67.1 g, 2.71 h, one plate. The card prints: about 67 g, about 2.7 h.
- The table is a **model estimate** (`tools/check_mesh.py`). Light tier: under 72 g and 3.6 h. No shrink pass needed. `make cad-check` prints 2.08 h for the can: that holds 0.1 h of start-up time. The table gives 1.98 h without it and adds 0.15 h for the plate. The slicer estimate counts for the card.

## Mesh checks (`check_mesh.json`)
- Watertight, one body, no bridge. No overhang above 45° but 2.8 mm² in all: the blunt tip of the cone and the two small ledges beside the drip nose. Too small to need a support. Printed upside down, the floor is a cone (43° from upright), the foot flares by about 39°, the spout is a V-shaped roof and the drip nose is a small wedge that points up.
- Walls: can 1.6 mm, floor 2.0 mm square to the cone, spout 1.8 mm, foot 1.3 mm. The foot is in the 1.2 mm class because it holds no water and hardly any load: the full can, 314 g, is about 3 N over the whole ring of 362 mm², about 0.01 MPa. No rule-23 deviation.
- Bed contact 909 mm² under a part 169 mm tall: the rim is made 4.4 mm wider for this. If the plate's grip is poor, clean the plate or add a 5 mm brim and peel it off with care: the rim must stay smooth. With this brim the can takes 120 × 100 mm on the plate and is still 169 mm tall, so it fits the A1 mini (180 × 180 × 180 mm).
- Size 110 × 90 × 169 mm. No small part.

## Fits (rule 25)
No two printed parts touch, so there is no printed fit and no S/M/L variant. What goes into the can has 6 mm or more to spare and works over ±0.15 mm.

| opening | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| can, inside | loose | `BORE_D`, `STONE_W` | 48.0 for a stone up to 42 wide | 47.85 / 48.15 | another stone; the grown-up tries it dry |
| can, depth under the notch | loose | `HIGH`, `FREEBOARD`, `APEX_Z`, `SPOON_L`, `SPOON_LIFT` | 151.7 for spoons up to 140 long that jam 8 above the tip of the cone | 151.55 / 151.85 | shorter spoons; the grown-up tries them dry |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
The mesh lies upside down. `can()` gives the can as it stands in use (z = 0 is the tray, the spout points to +x); `as_printed()` turns it over; `to_print()` converts a point. `features.json` holds both: `xyz` in the mesh, `xyz_in_use` standing. For pictures: put the mesh at (0, 0, 169) and tilt it 180° about x. `water_solid()` is the water, `POT_X` the middle of the pot, `STONE_REST_Z` the low end of the stone.
1. **Can in the tray:** foot 90 mm across; two strips of tape on the foot, on the side away from the spout.
2. **Pot:** touches the foot under the spout. The nose is 138 mm above the tray and 20 mm beyond the foot, so a pot of 60 to 100 mm across and up to 120 mm tall fits under it.
3. **Full:** water stands at 155.3 mm, the bottom of the notch: 244 ml. The spout falls 8 mm on its way out, so nothing stays in it. The nose is the lowest point out there, with air behind it: a drop cannot run back to the can.
4. **Stone:** rests in the cone, 62 mm or more of water over the longest one. While it goes in, the water climbs about 9 mm (7 to 13) above the notch; the rim is 13.7 mm above it.
5. **Spoons:** handles down, about 4 mm of water over the longest (140 mm).

**Standing (model estimates, not bench-tested).** The full can weighs 314 g. Without tape a sideways push of 0.8 N at the rim, or 1.6 N at the middle, tips it, or a lean of 27°. That is less than for a heavy drinking glass, so the foot is taped to the tray, and the tray holds all the water.

## Print quantities per file
| file | qty |
|---|---|
| `out/can` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MS+2/`.

## After printing
Peel off strings and any first-layer lip, above all round the rim, in the spout and at its nose. **Leak test:** on dry kitchen paper, filled up to the notch, one hour. **Try the dry fit** with the stone and the spoons. **Spout test:** full to the last drop, 20 g of water in, 18 to 22 g out.

**One colour only?** Fine: the can has no marks.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the part was not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. The can fits 180 × 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-201): the overflow can is a classical method; no outside geometry and no outside number.

## Needs a human
- **Bench test:** does the can hold water at 1.6 mm walls and at the tip of the cone; does the dripping stop at the same level every time (assumed: within 0.1 to 0.5 mm); do the drops fall from the nose; does the band hold the stone and the spoons.
- **Leak test, dry fit and spout test by a grown-up:** see "After printing".
