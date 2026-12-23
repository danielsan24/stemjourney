# AC+5 The Copycat Comb: print notes

The parametric source is `ac_plus_5.py` (build123d). It reads `../model.py` and fails if a mass or a length there is not its own. Meshes go to `out/`, previews to `out/preview/`. Results: `check_mesh.json` (meshes), `assembly_checks.json` (assembly).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| arch (two hooks for the bar's loops) | 1 | `out/arch` | 170 × 170 × 5.0 | PLA | flat on its back | 0.20 mm | stock (15 %) | 17.6 | 0.49 |
| foot (socket for a leg; its end is the gauge for the loops) | 2 | `out/foot` | 34 × 110 × 12.0 | PLA | plate on the bed, socket up | 0.20 mm | stock (15 %) | 7.8 | 0.22 |
| bar (the comb's back: five pairs of notches) | 1 | `out/bar` | 132 × 16 × 3.0 | PLA | flat | 0.20 mm | stock (15 %) | 5.7 | 0.16 |
| long tooth (slot with the string seat at the top) | 2 | `out/tooth_long` | 20 × 103 × 8.0 | PLA | flat | 0.20 mm | 100 % (solid) | 13.3 | 0.19 |
| short tooth (the same head) | 1 | `out/tooth_short` | 20 × 50 × 8.0 | PLA | flat | 0.20 mm | 100 % (solid) | 6.7 | 0.10 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **56.1 g** with stock infill everywhere; 72.1 g with the three teeth solid, as in the rows above (hard cap 90; design ≤ 72) | **1.87 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (`release/slicer.json`, teeth at 100 % infill, not printed): 67.5 g, 2.4 h, two plates. The card says about 68 g, about 2.4 h.
- The table is a **model estimate**. The teeth rows give the solid mass (100 % infill); every other row, every hour and the 56.1 g total are the stock-infill model (`tools/check_mesh.py`).
- Light tier (at most 72 g and 3.6 h).
- **Slicer settings:** stock 0.20 mm PLA profile; the three teeth (`tooth_long` × 2, `tooth_short`) solid, 100 % fill (`print/settings.yaml`). Light teeth lose their swing sooner: the model works in 78 % of homes instead of 96 %. No brim, no supports.

## Mesh checks (`check_mesh.json`)
Every part is watertight and one body, a flat outline with no overhang and no bridge. The foot's socket is open at the top. Largest part: arch, 170 mm. Smallest: short tooth, 50 mm. Thinnest walls: hook lip 2.5 mm, foot collar 2.4 mm, bar 3 mm.

## Fits (rule 25)
| joint | class | parameters | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| leg in the foot's socket | location | `SOCKET_CLR` | +0.20 | +0.05 / +0.35 | one turn of tape round the leg |
| string (0.5 to 1.5 mm) in a bar notch | clearance opening, wider than the free class on purpose: a loop leans in it without bending | `NOTCH_W` 4.0 | +2.5 on the thickest | +2.35 / +2.65 | none needed: a loop must lean 30° in it without touching |
| string in a tooth's slot | clearance opening, wider than the free class on purpose: a child threads soft, fluffy string, and the weight seats it | `SLOT_W` 2.2 | +0.7 on the thickest | +0.55 / +0.85 | thinner string |
| string on a hook, and over its lip | clearance opening, wider than the free class on purpose: a child slips a loop with its knot over the lip, and the string turns freely in the seat | `SEAT_W`, `HOOK_GAP` 3.0 | +1.5 on the thickest | +1.35 / +1.65 | thinner string |
| loop size | gauge | `FOOT_W` 34, `FOOT_T` 3 | 74 mm round, 37 mm flat | ±0.3 mm | tie again; 10 mm of difference between the long teeth does not matter (model) |

No S / M / L variant: every opening works over ±0.15 mm.

The Week 1 fit-gauge coupon (`print/fit_coupon/`) has no ladder for string or for a leg in a socket; the leg test on page 2 of the card replaces it here.

## Assembly geometry (checked in `assembly_checks()`)
1. Arch in the two feet, feet front to back, taped at both ends.
2. Bar: outer notches ±58 mm, tooth notches −37, 0, +37 mm. A loop goes round the bar and sits in the notch on both edges.
3. The bar's underside hangs 28.0 mm below the hook's seat, a tooth's seat 26.7 mm below the bar's top.
4. Long tips hang 12.8 mm above the table, the short one 65.8 mm; 4 mm longer loops still leave 4.8 mm.
5. A long tooth can be pushed out 26.5 mm to the foot's collar or 29 mm to the leg: that is the start.
6. Swinging from there, the least gap between two teeth is 10.6 mm, bar to leg 8.6 mm (nonlinear model on the part outlines).
7. A tooth comes off its string only when it is lifted about 4.6 mm and moved sideways. A loop leaves a hook only when it is lifted 2.5 mm over the lip.

**Sideways push (model estimate, not bench-tested):** about 0.23 N front to back or 0.4 N side to side at the arch's top tips the untaped arch. So the feet are taped.

## Print quantities per file
| file | qty |
|---|---|
| `out/arch` | 1 |
| `out/foot` | 2 |
| `out/bar` | 1 |
| `out/tooth_long` | 2 |
| `out/tooth_short` | 1 |

Two plates on both bed sizes: the arch alone, everything else together. Print pack: `dist/print/AC+5/`.

## After printing
Peel off loose strings and any first-layer lip, above all in the teeth's slots, on the hooks and in the bar's notches. A leg must go into each foot by hand. Then tie the loops and try the whole comb once, the day before.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-468): no outside geometry and no outside number.

## Needs a human
- **Does the other long tooth answer?** The whole effect is a model estimate. Print, tie loops of three different household strings, do the droop check on each and watch.
- **The string's losses** are assumed, not measured; they are the largest unknown.
- **Fits:** legs in the feet, loops into slots and over hooks with a child's hands.
