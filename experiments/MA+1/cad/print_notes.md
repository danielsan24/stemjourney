# MA+1 How Many Pointy Cups Fill the Box?: print notes

The parametric source is `ma_plus_1.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| square box | 1 | `out/square_box` | 53 × 53 × 49.2 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 19.9 | 0.56 |
| pyramid | 1 | `out/pyramid` | 61 × 61 × 49.2 | PLA | open mouth on the bed, tip up | 0.20 mm | stock (15 %) | 15.2 | 0.43 |
| round box | 1 | `out/round_box` | 53 × 53 × 49.2 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 15.6 | 0.44 |
| cone | 1 | `out/cone` | 61 × 61 × 49.2 | PLA | open mouth on the bed, tip up | 0.20 mm | stock (15 %) | 12.0 | 0.34 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **62.7 g** (hard cap 90; design ≤ 72) | **1.92 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**59.6 g, 2.0 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on a 220 mm bed, one on a 180 mm bed. Sliced, not printed. The table above is the volume model, a rough check only.

## Mesh checks (`check_mesh.json`)
- Every part passes: closed mesh, no bridge, no overhang over 45°. The cup walls lean 27.5° at most.
- Walls: boxes 1.3 mm, box floors 1.2 mm, cups 1.33 mm straight through at the mouth and thicker towards the tip. No wall carries more than the salt in it, at most about 172 g.
- The inside of a cup ends 0.2 mm wide, because a true point gives a faulty mesh. This changes the volume by less than 0.1 %.
- Every part is 49 mm or more on every side. The tips are blunt: a flat 4.4 mm wide with a bevelled edge. Nothing is hollow and closed.

## Fits
| joint | class | parameter(s) | nominal | cup +0.15 and stand −0.15 mm | cup −0.15 and stand +0.15 mm | adjustable feature |
|---|---|---|---|---|---|---|
| pyramid, tip down, in the round box | rests on its slopes, no clearance to meet | `MOUTH`, `CUP_WALL`, `TIP`, `HEIGHT` | rim 17.8 mm above the box | 18.0 mm | 17.6 mm | none needed: it sits a little higher or lower |
| cone, tip down, in the square box | the same | the same | rim 3.1 mm above the box, tip 1.9 mm above its floor | 3.5 and 2.3 mm | 2.8 and 1.6 mm | none needed |

Nothing is pressed, clipped or screwed, so there are no S / M / L variants. The slopes are steeper than plastic on plastic holds, so a cup lifts out and does not jam. **The fit coupon is not needed for this card.**

## Geometry for the card (checked in `assembly_checks()`)
1. All four parts are 49.2 mm tall outside, 48 mm deep inside, with a 50 mm mouth (square side or diameter).
2. Filled level, from the solids: square box 120.0 ml, pyramid 40.0 ml, round box 94.2 ml, cone 31.4 ml. Each box holds three of its cups.
3. The cup's rim stands out 4 mm, past the box below it, for the fingertips.
4. Sideways push at the rim that tips a full cup and its stand over: about 0.3 N (pyramid in round box, 67 mm tall together) and about 0.35 N (cone in square box): model estimate, not bench-tested. That is little, so **one hand holds the rim while the other fills or scrapes**. A tipped cup only spills salt on the tray.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip.
2. **Test fit:** pyramid tip down in the round box, cone tip down in the square box. Each sits still, with its rim level, and lifts out easily.
3. **Holes:** hold each part up to a window. Light through a hole: print that part again.
4. **The day before:** fill one cup with salt, scrape it flat and pour it. Crush lumps.

## Print quantities per file
| file | print | when |
|---|---|---|
| `square_box` | 1 | always |
| `pyramid` | 1 | always |
| `round_box` | 1 | always |
| `cone` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing on the card depends on colour.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-321): no geometry, text or images copied.

## Needs a human
- Print the plate, do the test fit and the window check.
- Bench run: count cups for both pairs, three times; record the gap to the rim after the third cup. Model: 3 and 3, gap −2.6 to +3.5 mm in 9 of 10 homes (minus: salt left over).
- Pour from the pyramid's corner and over the cone's rim: how much misses the box? The model assumes at most 5 %.
- Nothing here has been made or bench-run yet; all counts are model estimates.
