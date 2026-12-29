# BI+3 Damp or Dry? A Minibeast Choice: print notes

The parametric source is `bi_plus_3.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the parts as they lie on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base | 1 | `out/base` | 167 × 69 × 5.2 | PLA | floor on the bed, rim up | 0.20 mm | stock (15 %) | 19.8 | 0.55 |
| wall | 1 | `out/wall` | 131 × 63 × 18.0 | PLA | foot on the bed, open side up | 0.20 mm | stock (15 %) | 18.2 | 0.51 |
| lid | 1 | `out/lid` | 134 × 66 × 5.2 | PLA | flat top on the bed, lip up | 0.20 mm | stock (15 %) | 15.5 | 0.43 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **53.5 g** (hard cap 90; design ≤ 72) | **1.64 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**50.1 g, 1.55 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on a 220 mm bed, two on a 180 mm bed. Sliced only; no family has made it yet. The table above is the volume model, a rough check only.

## Mesh checks (`check_mesh.json`)
- Every part passes: closed mesh, one body, no overhang over 45°. Bridges: 3.6 mm (under the middle bar) and 1 mm (over each air slot).
- Walls: base floor and lid 1.2 mm, wall 1.6 mm. Nothing carries a load.
- Longest part: base, 167.2 mm. No small loose part.

## Fits
All fits are loose: parts are set down and lifted off. Nothing is pressed or clipped, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

| joint | class | parameter(s) | nominal, in all | both parts 0.15 mm off | adjustable feature |
|---|---|---|---|---|---|
| wall inside the rim of the base | loose | `WALL_GAP` | 3.0 mm | 2.7 mm | none needed: the room takes up a paper edge that curls |
| lid over the wall | free | `LID_GAP` | 1.0 mm | 0.7 mm | none needed |
| groove of the bar over the rib | loose | `GROOVE_W`, `RIB_W` | 1.2 mm | 0.9 mm | none needed |
| paper square under the wall's foot and bar | rests on it | `TOWEL`, `TOWEL_MIN`, `FOOT`, `BAR_W` | edge at least 3.4 mm under (65 mm square) | edge at least 1.4 mm under (63 mm square, the smallest allowed) | cut the square again |

The paper row is the worst place of both: the square pushed to one side, and the wall pushed to the other as far as it goes (0.6 mm along the pod, where the rib stops the groove; 1.5 mm across it, where the rim stops the wall). See `towel_edge_under_the_wall_off_centre_mm` in `assembly_checks.json`.

**A joint still binds on a badly tuned printer?** First pull off strings and the first-layer lip (elephant's foot) round the foot of the wall and the edge of the lid; that is the usual cause. Still tight? Raise `LID_GAP` (lid on the wall) or `GROOVE_W` (bar over the rib) by 0.3 mm in `bi_plus_3.py`, run it again, and print the lid (`LID_GAP`) or the wall (`GROOVE_W`) again. `print/fit_coupon` is an optional check of the printer; this card does not need it.

## Geometry for the card (checked in `assembly_checks()`)
1. Two rooms, each 58 × 60 mm and 18 mm high, mirror images of each other: the same 19 air slots, the same dark.
2. The rib, 1.2 mm high, lies between the two paper squares, so they cannot touch. The bar over it is 2.8 mm high with sloped edges: a woodlouse walks over it.
3. The wall stands on the paper, 0.3 to 1.2 mm thick when pressed (assumed), and the rim still holds it in place by 2.8 mm or more.
4. The air slots are 1.0 mm wide, too narrow for a woodlouse 8 mm long or more (assumed at least 3 mm wide).
5. Without wall and lid, the rim is open 40 mm wide at both ends: the way out, with one step of 0.8 mm.
6. No raised load. A sideways push of about 0.5 N at the lid would tip wall and lid (34 g together) if the rim did not hold them: model estimate, not bench-tested.
7. The letters A and B are cut 0.8 mm deep and 9 mm tall into the hand tabs.

## After printing (adult)
1. Pull off strings, also in the air slots, and any sharp first-layer lip.
2. **Test fit:** wall on the base, inside the rim, bar over the rib; lid on. Both sit flat and lift off without a pull.
3. **The day before:** cut and fold the paper, build the pod once, and see that the wall holds every paper edge down.

## Print quantities per file
| file | print | when |
|---|---|---|
| `base` | 1 | always |
| `wall` | 1 | always |
| `lid` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices.

| printer | folder | plates | grams | hours |
|---|---|---|---|---|
| A1 | `bed_220mm` | 1 | 50.1 | 1.56 |
| P2S | `bed_220mm` | 1 | 50.0 | 1.54 |
| A1 mini | `bed_180mm` | 2 | 50.2 (34.1 + 16.1) | 1.63 (0.93 + 0.70) |

These are slicer estimates for the plates of the download. The card's 50.1 g and 1.55 h come from the same A1 profile with the three parts arranged by the slicer (`release/slicer.json`).

The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing depends on colour. A dark colour keeps the rooms darker; a very light one lets the same light into both.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-289): no geometry, text or images copied.

## Needs a human
- Print the plate, do the test fit, and see that the wall holds the paper flat all round, dry and damp.
- Bench run with six woodlice, three times: count at 4, 8 and 12 minutes. Model: 4, 5 or 6 in the damp room at the last count in about 8 of 10 homes. The animals' behaviour is assumed, so this is the check that matters most.
- Watch whether a woodlouse gets under the paper or past the wall, how many climb to the lid, and whether they walk out by themselves at the end.
- Is one squeezed square still damp after 12 minutes on a dry, warm day?
