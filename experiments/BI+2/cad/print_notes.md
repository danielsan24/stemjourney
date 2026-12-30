# BI+2 The Bottle That Breathes: print notes

The parametric source is `bi_plus_2.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

Stock 0.20 mm PLA profile, no supports. **One change: a 5 mm brim for the whole plate**, because the windpipe is 74 mm tall and stands on two feet 13 mm wide. Leave the parts as they lie on the plate.

The plates are laid out with room for a 5 mm brim round all three parts: `make print-pack EP=BI+2` reads the three names from `check_mesh.json` (`brim_parts`).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| windpipe | 1 | `out/windpipe` | 34 × 27 × 74.0 | PLA | two branch ends on the bed, stem up | 0.20 mm | stock (15 %) | 9.9 | 0.28 |
| nut | 1 | `out/nut` | 36 × 35 × 10.0 | PLA | flat face on the bed | 0.20 mm | stock (15 %) | 4.6 | 0.13 |
| handle | 1 | `out/handle` | 36 × 35 × 53.9 | PLA | grip on the bed, head up | 0.20 mm | stock (15 %) | 7.8 | 0.22 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **22.3 g** (hard cap 90; design ≤ 72) | **0.78 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**21.4 g, 1.35 h** (OrcaSlicer, Bambu Lab A1, stock profile with the brim; `release/slicer.json`), one plate on either bed size. Sliced only; no family has made it yet. The table above is the volume model, a rough check only; it is too short on hours, because the parts are small and tall.

## Mesh checks (`check_mesh.json`)
- Every part passes: closed mesh, one body, no overhang over 45° apart from slivers of about 8 mm² in all where the two branches meet. The flares are 43° from the vertical, the thread's flanks 42°.
- Walls: windpipe stem 2.3 mm under the thread, branches 1.7 mm.
- Longest part: windpipe, 74 mm. No part is under 30 mm.

## Fits
| joint | class | parameter(s) | nominal | both parts 0.15 mm off | adjustable feature |
|---|---|---|---|---|---|
| nut on the windpipe's thread (16 mm, pitch 4 mm) | free | `THREAD_CLEAR`, `THREAD_AX` | 0.5 mm on the diameter, 0.4 mm along the axis on each side; smallest gap between the flanks 0.27 mm | still turns: 0.12 mm left at the flanks | turn it up and down a few times; still stiff: reprint the nut alone with the slicer's X-Y hole compensation at +0.1 mm |
| cone in the bottle's neck (bought) | wedge | `CONE_D`, `CONE_TOP_D`, `NECK_BORE` | cone 19 to 27 mm for a neck 21 to 25 mm inside; common neck 21.7 mm | seats 0.2 mm higher or lower | the cone itself; the nut pulls it tight |
| lung film on a branch (bought band) | tied | `SPIG_D`, `LIP_D` | 11.4 mm groove, lip 0.8 mm all round | the same | more turns of the band |
| sheet round the handle (bought band) | tied | `SHAFT_D`, `HEAD_D` | head 5.5 mm wider than the shaft all round | the same | more turns of the band |

The thread joint is checked on the exported solids: turned to its place, nut and stem do not cut into each other; pushed on without turning, they do.

`print/fit_coupon` is not needed: the card has no straw any more.

## Geometry for the card (checked in `assembly_checks()`)
1. The windpipe goes in through the cut end, thread first. Posed in bottles 60 and 70 mm wide, necks 21, 21.7 and 25 mm inside and 12 or 24 mm long, shoulder 30° from the axis: it touches nothing before the cone seats, and 12 to 28 mm of thread stand above the rim for the 10 mm nut.
2. The lungs end about 90 mm below the neck. With the grip level with the cut edge, the handle's head reaches 48 mm into the bottle. With the cut 15 cm below the ring, 12 mm stay free between them.
3. The film leaves the shaft 32 mm inside the bottle. Pulled down, the sheet swings about as far the other way.
4. A 20 cm square sheet goes over the head, out to the edge and 27 to 30 mm up the outside.
5. The film is never pierced: it goes over the head, and the head is wider than the band, so the handle cannot pull out.
6. The handle's shaft: 10 N sideways at the grip gives 1.8 MPa: model estimate, not bench-tested.
7. No raised load, no small loose printed part, no variants, no marks.

## After printing (adult)
1. Pull off the brim, strings and any sharp first-layer lip. Look through the windpipe: the hole and both branches must be open.
2. **Test fit:** the nut turns all the way down the thread by hand.
3. **The day before:** cut and tape the bottle, cut the film, build once without tape on the sheet, pull once, take the film parts off again. **No change?** Air often leaks in at the untaped sheet. Stick tape over the film's whole edge and pull again. Still not? Turn the nut tighter and wind the lungs' bands tighter. Still not? Use another, thinner bag. Film torn? Take a second bag. Taped the sheet? Cut a fresh 20 cm square for the child, from the other side of the bag.

## Print quantities per file
| file | print | when |
|---|---|---|
| `windpipe` | 1 | always |
| `nut` | 1 | always |
| `handle` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer, 5 mm brim): every plate loads and slices.

| printer | folder | plates | grams | hours |
|---|---|---|---|---|
| A1 | `bed_220mm` | 1 | 21.5 | 1.37 |
| P2S | `bed_220mm` | 1 | 21.4 | 1.34 |
| A1 mini | `bed_180mm` | 1 | 21.5 | 1.34 |

**Where the figures are recorded:** the P2S and A1 mini figures, and the A1 plate as laid out, are recorded only in this table (the ready plates, sliced one by one with `run()` of `tools/slice_check.py` and a 5 mm brim). `release/slicer.json` holds one result for the card: the three single parts, arranged by the slicer on an A1, 21.4 g and 1.35 h. That is the figure the card quotes.

The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing depends on colour.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-316): no geometry, text or images copied. The bore of a common drinks-bottle neck (21.74 mm) and its rim (24.2 mm) are nominal figures from BOSL2, `bottlecaps.scad`, by Revar Desmera and BOSL2 contributors (Copyright (c) 2017-2019 Revar Desmera; BSD-2-Clause, https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad), read for FL-1 and already credited there.

## Needs a human
- Print the plate with the brim; does the tall windpipe stand to the end, and does the nut turn?
- Does the cone close the neck of three different 0.5 litre bottles?
- Bench run with two kinds of food bag: do one or both lungs change, by how much, and do they do it five times in a row? The film's stiffness and all leaks are assumed, so this is the check that matters most.
- Thumb on the hole: do the lungs stay flat?
- Is the taped edge really smooth after five minutes of handling?
