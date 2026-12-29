# AC+3 The String Telephone: print notes

The parametric source is `ac_plus_3.py` (build123d). It reads `../model.py` and fails if a size there is not its own. Meshes go to `out/`, previews to `out/preview/`. Results: `check_mesh.json` (meshes), `assembly_checks.json` (assembly).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| thin cup (floor 0.8 mm; keyhole for the string's knot) | 2 | `out/cup_thin` | 60 × 60 × 30.0 | PLA | standing on its floor | 0.20 mm | stock (15 %) | 13.4 | 0.37 |
| thick cup (floor 3 mm; the same keyhole; six ribs outside) | 1 | `out/cup_thick` | 62 × 60 × 30.0 | PLA | standing on its floor | 0.20 mm | stock (15 %) | 17.9 | 0.50 |
| strong thin cup (floor 1.2 mm; the same keyhole; only if a 0.8 mm floor tears or shows gaps) | 0 | `out/cup_thin_strong` | 60 × 60 × 30.0 | PLA | standing on its floor | 0.20 mm | stock (15 %) | 14.6 | 0.41 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **44.7 g** (hard cap 90; design ≤ 72) | **1.39 h** (hard cap 5; design ≤ 3.6) |

The hours of one part leave out its start-up time (0.10 h in the model): `make cad-check` prints 0.47, 0.60 and 0.51 h with it. The total counts 0.15 h once for the plate.

## Estimates
- **Slicer estimate** (`release/slicer.json`, not printed): 42.4 g, 1.37 h, one plate, sliced for all three printers of `tools/slice_check.py`. The card says about 42 g, about 1.4 h.
- The table is a **model estimate** (`tools/check_mesh.py`). Light tier (at most 72 g and 3.6 h).
- **Slicer settings:** the stock 0.20 mm PLA profile, nothing to change. The thin floor is 4 layers, so the stock 3 bottom and 5 top layers make it solid. No brim, no supports.
- **Look through the thin floors:** the floor is only 4 layers. Hold each thin cup up to the light. Bright gaps between the floor lines: print it again. Gaps again, or a floor that tears: print two `cup_thin_strong` (next section).

## Mesh checks (`check_mesh.json`)
Every part is watertight and one body, open at the top, no overhang, no bridge.
**Wall deviation (rule 23), `--minwall cup_thin=0.8`:** the floor of a thin cup is 0.8 mm on purpose: it is the part that has to shake. With 1.2 mm the test works in 78 % of the modelled homes, with 0.8 mm in 92 %. The middle, where the string pulls, is 2.0 mm thick (1.2 mm under the knot). The stress at the edge of the middle is about 8 MPa at the strongest pull in use (4 N) and about 29 MPa at a firm tug (15 N), for PLA assumed at 45 MPa.

**The way out: `cup_thin_strong`,** the same cup from the same parameters with a floor of 1.2 mm (6 layers) and a middle of 2.4 mm; same keyhole, same dent, no wall override in the mesh check. Print two (`fit_variants.3mf`; about 29 g more, model estimate) and use them instead of both thin cups if a 0.8 mm floor tears or shows gaps. The model then expects a clear result in 78 % of homes instead of 92 %, and a clearly quieter thick cup in 75 % instead of 90 %. Stress in this floor: about 3 MPa in use, about 13 MPa at a firm tug. It is not on the plate and not in the totals; its plate goes through the slicer for all three printers.

Walls are 1.6 mm, the rim is rounded.

## Fits (rule 25)
| joint | class | parameters | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| string (1 to 1.5 mm) in the slot | free | `SLOT_W` 2.0 | +0.50 on the thickest | +0.35 / +0.65 | thinner string |
| knot (3 mm or more) held by the slot | stop | `SLOT_W` 2.0 | knot 1.0 mm wider | 1.15 / 0.85 mm wider | one more knot on top |
| knot (up to 6.75 mm) through the round hole | clearance opening, wider than the free class on purpose: a knot is never round | `HOLE_D` 8.0 | +1.25 | +1.10 / +1.40 | a smaller knot |
| knot in the dent | clearance opening | `DENT_R` 3.5, `DENT_DEEP` 0.8 | +0.25 on the widest knot | +0.10 / +0.40 | a smaller knot |

No S / M / L variant: the openings work over ±0.15 mm. The knot sizes (3 to 4.5 string widths) are assumed. The Week 1 fit-gauge coupon (`print/fit_coupon/`) has no ladder for a knot; the test fit on page 2 of the card replaces it here.

## Assembly geometry (checked in `assembly_checks()`)
1. The knot goes in from the outside through the round hole, 10 mm from the middle, along the slot, and into the dent.
2. In use the round hole is at the top: a floppy string pulls the knot away from it. The knot must rise 0.8 mm before it can slide back.
3. From the knot to the rim 22 mm stay free for the ear.
4. The straight string, 4 m, sags 6 to 34 mm at a pull of 4 to 0.7 N.
5. With the cups 3.5 m apart the string would hang down 0.81 m; ears are 0.5 to 0.7 m above the floor, so it lies on the floor.
6. A cup let go flies at most about 1 m at the strongest pull in use, 3.4 m after a firm tug (4 m of string that stretches 2 cm per metre). With 3 m of string in a small room: 0.9 m and 3.0 m, so only a firm tug, which the card forbids, could carry it as far as the other child. Upper estimates. Model estimate, not bench-tested.

No part carries a raised load, and nothing stands that could tip.

## Print quantities per file
| file | qty |
|---|---|
| `out/cup_thin` | 2 |
| `out/cup_thick` | 1 |
| `out/cup_thin_strong` | 0 (2 in `fit_variants.3mf`) |

One plate on both bed sizes. Print pack: `dist/print/AC+3/`.

## After printing
Peel off loose strings and any first-layer lip, above all in the slot, the round hole and on the rim. The rim must feel smooth. Then try the string's knots in all three cups.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-261): no outside geometry and no outside number.

## Needs a human
- **Do the words come through?** The whole effect is a model estimate. Print, knot three different household strings, and try.
- **Knots:** 1 mm string in the slot, 1.5 mm string through the round hole.
- **The strong thin cup:** the 78 % is a model estimate too.
- **The thin floor:** tug one cup until the floor fails.
