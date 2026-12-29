# OP+4 How Big Is the Pinhole Picture?: print notes

The parametric source is `op_plus_4.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| arrow plate (9 cm arrow, cut through) | 1 | `out/arrow_plate` | 168 × 80 × 1.2 | PLA | flat, either face down | 0.20 mm | stock (15 %) | 16.9 | 0.47 |
| phone stand (trough, two posts) | 1 | `out/phone_stand` | 120 × 76 × 47.4 | PLA | base down, posts up | 0.20 mm | stock (15 %) | 22.9 | 0.64 |
| cradle (holds the camera) | 1 | `out/cradle` | 79 × 100 × 32.5 | PLA | base down, walls up | 0.20 mm | stock (15 %) | 22.5 | 0.63 |
| stripe plate (upright bars, 5 mm apart) | 1 | `out/stripe_plate` | 49 × 49 × 1.2 | PLA | flat | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| **episode total** (2 plates, +0.15 h each) | | | | | | | | **63.6 g** (hard cap 90; design ≤ 72) | **2.08 h** (hard cap 5; design ≤ 3.6) |

The hours of each part leave out the set-up share: `tools/check_mesh.py` counts 0.10 h more for a file on its own, and the total here counts 0.15 h for each plate of the 180 mm bed (two).

## The camera comes from station 13
The tube, the viewer and lid 1 (the small hole, 2.5 mm) of OP-1 are used as they are, M or L, whichever fitted. A family without them prints `tube`, `viewer` and `lid_1` from `dist/print/OP-1/`: 18.1 + 32.3 + 6.8 = 57.2 g (model estimate, `experiments/OP-1/cad/check_mesh.json`). They are not in this print pack and not in its grams and hours. `op_plus_4.py` imports `experiments/OP-1/cad/op_1.py` and poses the real camera in every check.

## Estimates
- **Slicer estimate** (`release/slicer.json`, sliced, not printed): 61.4 g, 2.28 h. The card says: about 61 g, about 2.3 h.
- The table is a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile, stock infill. No brim, no supports. Nothing to change, so there is no entry in `print/settings.yaml`.
- **Colour:** black or another dark colour. The screen shines through a pale 1.2 mm arrow plate.

## Mesh checks (`check_mesh.json`)
- All four parts are watertight, one body, with nothing to support. The V notches are open on top; the gussets lean at less than 45°.
- Walls: arrow plate 1.2 mm (carries nothing), stripe plate bars 1.2 × 1.2 mm, cradle walls 2 mm, stand 2.4 mm (1.4 mm under the hollow in the trough), posts 3 mm. No rule-23 deviation. The 1.4 mm floor (`ST_T - RELIEF`) lies flat on the table and is outside the load path: the weight of phone and plate rests on the 2.4 mm rails on both sides of the hollow, and a push goes into the 3 mm posts and their gussets.
- Smallest part: stripe plate, 49.4 × 49.4 mm. No small part. The fork's ears are 8 mm wide.

## Fits (rule 25)
Every fit works over ±0.15 mm, so there is no S/M/L variant. The Week 1 fit-gauge coupon (`print/fit_coupon/`) is not needed here: no part holds a bought object in a bore, so there is no coupon number to read. The M or L choice of the camera parts comes from station 13.

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| OP-1 tube in the cradle | free, a little looser than the class on purpose: 0.80 is 0.50 plus 0.30, because the camera is laid in from above in one move | `CR_IN`, `CR_CLEAR` | 50.0 in 50.8 | 0.65 / 0.95 play | too loose: one strip of tape along the tube |
| OP-1 viewer in the fork | loose, only carries | `FORK_CLEAR` | 48.4 in 50.0 | 1.45 / 1.75 play | none needed |
| cradle between lid 1 and the viewer | loose, a stop at both ends | `CR_L1`, `SHIELD_T` | 41.0 and 0.5 mm of card, 3.35 mm play | 3.2 / 3.5 play | none needed |
| stripe plate in the viewer's sleeve | free; the viewer's ribs leave 49.95 | `SP` | 49.4 in 49.95 | 0.40 / 0.70 play | the plate only has to lie there; the viewer's step holds it |
| phone and arrow plate in the trough | gravity, loose on purpose, so that even the thickest phone leans back | `TROUGH`, `PHONE_T`, `TROUGH_CLEAR` | 7 to 14 mm phone in 20 mm | the same | a thick case comes off |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Frame: z up from the table, +y from the child to the arrow, x to the child's right, y = 0 the front edge of the cradle. `camera_in_use()`, `shield()`, `plate_in_use()` and `phone_solid()` give the posed parts; the phone stand stands with its front edge (between its two feet) at y = 200, 400 or 600.
1. **Stripe plate:** viewer off, tube upright on lid 1, paper on its open end, stripe plate on the paper, viewer over it all. The viewer then sits 0.63 mm further back than at station 13; its sleeve still holds more than 11 mm. The paper stays 65.0 mm behind the hole.
2. **Camera in the cradle:** laid in from above, lid 1 in front of the cradle, the viewer's sleeve behind the walls. The weight lies 57 mm behind the front edge, between the front rib and the fork. The hole is 41.5 mm above the table, as high as the middle of the arrow.
3. **Shield:** card 200 × 150 mm with a slot 52 × 66 mm from the long lower edge, put over the tube from above, between lid 1 and the cradle. It hangs on the tube, 0.5 mm above the table; tape from each leg to the cradle's wings holds it upright.
4. **Phone stand:** the arrow plate stands on the trough floor behind the front lips, the phone behind it, both leaning back on the posts: 14.5° for a phone 7 mm thick, 12.1° for 9 mm, 6.0° for 14 mm. The plate is the same whichever way round, so it cannot go in wrong. In the middle 84 mm the floor is 1 mm lower: side buttons there stay free.
5. **Distance:** cradle edge to stand edge on the tape. The hole lies 9.7 mm in front of the cradle's edge and the arrow 7.8 to 13.6 mm behind the stand's edge, so the true distance is −1.9 to +3.9 mm off the mark (up to 3.4 mm more if the camera lies right back).
6. **Table:** at least 76 cm long; the card asks for 80. The viewer's rim stands 34 mm past the table edge.

**Raised loads** (model estimate, not bench-tested): a push on the top edge of phone and plate tips the stand back at about 1.0 N or more and forward at about 0.6 N or more; the two feet in front are there for that. A push of about 1.2 N down on the viewer's rim tips the cradle over the table edge when it is not taped, so it is taped.

## Print quantities per file
| file | qty |
|---|---|
| `out/arrow_plate` | 1 |
| `out/phone_stand` | 1 |
| `out/cradle` | 1 |
| `out/stripe_plate` | 1 |

One plate on a 220 mm bed, two on a 180 mm bed. Print pack: `dist/print/OP+4/`.

## After printing
Peel off loose strings and any first-layer lip, above all on the thin bars. Test fit: lay the camera in the cradle; it drops in and lifts out with two fingers. Stand the arrow plate and the phone in the stand: both lean back against the two posts.

**One colour only?** Yes, one dark colour for all four.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. All four parts fit 180 × 180 mm in the orientation above, on two plates.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-462): no outside geometry and no outside number.

## Needs a human
- **Bench test:** how well a child sees the pale picture and counts the stripes; how dark a real room must be; whether the shield keeps the arrow's light out of the eyes; whether phones with a big camera bump lean steadily.
- **Test fit and one try by a grown-up**, the evening before: see the card's Grown-up check.
