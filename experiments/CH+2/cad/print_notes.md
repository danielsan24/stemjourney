# CH+2 The Sieve Tower: print notes

The parametric source is `ch_plus_2.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate. **Any colour but white**, so the salt shows; a dark colour shows it best.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base | 1 | `out/base` | 68 × 68 × 20.0 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 12.8 | 0.36 |
| sieve 6 | 1 | `out/sieve_6` | 68 × 68 × 24.2 | PLA | sieve floor on the bed, open side up | 0.20 mm | stock (15 %) | 11.1 | 0.31 |
| sieve 3 | 1 | `out/sieve_3` | 68 × 68 × 24.2 | PLA | sieve floor on the bed, open side up | 0.20 mm | stock (15 %) | 12.1 | 0.34 |
| sieve 1 | 1 | `out/sieve_1` | 68 × 68 × 24.2 | PLA | sieve floor on the bed, open side up | 0.20 mm | stock (15 %) | 13.6 | 0.38 |
| lid | 1 | `out/lid` | 69 × 69 × 6.6 | PLA | smooth top on the bed, ring up | 0.20 mm | stock (15 %) | 8.9 | 0.25 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **58.5 g** (hard cap 90; design ≤ 72) | **1.79 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**54.1 g, 1.8 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on a 220 mm bed, two on a 180 mm bed. Sliced, not printed. The table above is the volume model, a rough check only.

## Mesh checks (`check_mesh.json`)
- Every part passes: closed mesh, one body, no supports. The foot of a sieve widens at 40.5° from vertical.
- Bridges: the upper bars of a sieve floor cross the gaps between the lower ones, at most 6 mm.
- Walls: sides 1.2 mm, floors of base and lid 1.6 mm. Sieve bars: 1.7 mm wide (sieve 6), 1.6 mm (sieve 3), 1.2 mm (sieve 1); each of the two crossed layers is 2.0, 1.6 and 1.4 mm high.
- In the sliced A1 plate the open strips of the sieve floors are 6.0, 3.0 and 1.0 mm wide from the second layer on, as drawn, and the bars are filled. A real printer usually makes them a little narrower.

## Fits
| joint | class | parameter(s) | nominal | each part 0.15 mm off, tight | loose | adjustable feature |
|---|---|---|---|---|---|---|
| foot of a sieve in the part below, on the diameter | free | `NEST_CLEAR`, `BODY_D`, `WALL` | 0.50 mm | 0.20 mm | 0.80 mm | none needed: the cone above the foot rests on the rim and closes the gap |
| ring of the lid in the top sieve, on the diameter | free | the same | 0.50 mm | 0.20 mm | 0.80 mm | none needed: the lid rests on the rim |

**The foot binds?** Raise `NEST_CLEAR` in `ch_plus_2.py` from 0.50 to 0.60 mm (its assembly checks pass with that value) and export again (`make cad EP=CH+2`), or set a small negative outer-contour (X-Y) compensation in the slicer.

Nothing is pressed, clipped or screwed. The fit works across ±0.15 mm on each part, so there are no S / M / L variants. **The fit coupon is not needed for this card**: no bought object goes into a bore.

## Geometry for the card (checked in `assembly_checks()`)
1. All three sieves are the same outside: any order fits. Both towers are posed from the exported solids: nothing overlaps, every foot rests.
2. The foot sits 5.7 mm deep in the part below, so a sideways push cannot part the tower. It lifts apart by hand: one hand holds the lower part, the other lifts.
3. The closed tower is 77 mm tall and 68 mm wide (lid 69 mm), at most about 93 g with the mix.
4. Tipping: about 0.4 N sideways at the lid tips a tower that nobody holds and that cannot slide (model estimate, not bench-tested). On a tray it slides first, and the card asks for one hand on the lid and one on the base.
5. Room between two sieve floors: at least 14.5 mm. The whole mix on one sieve is at most about 12.7 mm deep (15 of the widest beans, 7 ml caps filled a little over level).
6. A fingertip pushing on a sieve floor: about 7 N loads the bars to 30 MPa (model estimate, each bar taken alone). A hard push could break a bar, so the card says not to push into the holes.
7. Water test (9–12): 30 ml stands 8.9 mm deep in the base; the sieve floor is 12.7 mm above the base floor.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip.
2. **Test fit:** base, three sieves in any order, lid. Each drops in, sits flat and lifts off easily.
3. **Holes:** hold sieve 1 up to a window. A few closed holes do not matter; a closed patch: print it again.
4. **The day before, over the tray:** the 15 beans on sieve 6, 1 level bottle cap of lentils on sieve 3, 1 level bottle cap of chia seeds on sieve 1. Slide each a little, then lift it. Many bits left on the tray: buy bigger ones. Keep the good ones out of the child's reach.

## Print quantities per file
| file | print | when |
|---|---|---|
| `base` | 1 | always |
| `sieve_6` | 1 | always |
| `sieve_3` | 1 | always |
| `sieve_1` | 1 | always |
| `lid` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices.

| printer | plates | grams | hours |
|---|---|---|---|
| A1 | 1 | 54.1 | 1.81 |
| P2S | 1 | 54.0 | 1.76 |
| A1 mini | 2 | 42.1 + 12.2 | 1.49 + 0.50 |

Slicer estimates (OrcaSlicer, stock profiles, the plates of the print pack). The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** The number on each sieve is raised 0.6 mm. Hard to see? Go over it with a marker.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-301): no geometry, text or images copied.

## Needs a human
- Print the plate, do the test fit, look through sieve 1.
- Measure the holes of sieve 1. The model takes 0.75 to 1.05 mm for the planned 1.0 mm.
- Bench run: both towers, 50 slides each; note what lies on every level. Model: right in 97 of 100 simulated homes at the first go.
- Bench run: does a quarter turn of the tower on the tray help the extra 50 slides? When the number faces the child, the upper bars of a sieve run front to back, across the slide.
- Measure what a few drink bottle caps hold. The model takes 4 to 7 ml.
- Pour 30 ml through paper towel in sieve 1: does the water run through the 1 mm holes, does a tap on the rim free it if not, and does the base hold it for the minutes of the test?
- Slice the plate with the Prusa CORE One+ and Creality K3 profiles too, mainly to see that the 1.0 mm holes of sieve 1 stay open.
- Nothing here has been made or bench-run yet; all results are model estimates.
