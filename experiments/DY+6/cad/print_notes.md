# DY+6 The Card-Plate Glider: print notes

The parametric source is `dy_plus_6.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| light clip (big hole) | 1 | `out/clip_light` | 50 × 34 × 19.0 | PLA | lying on a flat side | 0.20 mm | 100 % | 5.1 | |
| middle clip (small hole) | 1 | `out/clip_middle` | 50 × 34 × 19.0 | PLA | lying on a flat side | 0.20 mm | 100 % | 10.0 | |
| heavy clip (no hole) | 1 | `out/clip_heavy` | 50 × 34 × 19.0 | PLA | lying on a flat side | 0.20 mm | 100 % | 20.5 | |
| post (A-shaped stand) | 1 | `out/post` | 54 × 46 × 36.0 | PLA | lying on its side | 0.20 mm | stock (15 %) | 11.1 | |
| **episode total** (1 plate, slicer estimate) | | | | | | | | **44.9 g** (hard cap 90; design ≤ 72) | **1.79 h** (hard cap 5; design ≤ 3.6) |

The clips' grams are CAD volume × 1.24 g/cm³ (100 % infill); the post's are the volume model; the total is the slicer's for the whole plate, so the rows do not add up to it exactly, and the slicer gives no hours for each part. The volume model of `check_mesh.json` counts every part at stock infill: 5.1, 6.7, 8.0 and 11.1 g, 30.9 g and 1.01 h in all. That is too low for solid clips and does not count here.

## Estimates
- **Slicer estimate** (`release/slicer.json`, clips at 100 % infill, not printed): 44.9 g, 1.79 h, one plate. The card prints: about 45 g, about 1.8 h. Light tier; no shrink pass needed.
- **Print settings:** the stock 0.20 mm PLA profile; the three clips at 100 % infill (`print/settings.yaml`). The plate file does not store the infill: select the three clips in the slicer and set it for them. Their weight is the experiment. **Check after printing:** on a kitchen scale the clips weigh about 5, 10 and 20 g. A heavy clip of about 8 g was printed at stock infill: print the three clips again. Without a scale: a ruler across the post, the heavy clip on one end, the other two on the other end; the heavy clip must go down. No brim, no supports.

## Mesh checks (`check_mesh.json`)
- All four parts are watertight, one body, with no overhang above 45° and no bridge. The clips lie on a flat side; the hollow in the ball leans at most 43° from upright and ends in a straight 0.8 mm rim.
- Walls: light clip's ball 1.6 mm, fingers 1.6 mm, post 1.8 mm with a 4 mm bar under its top edge. No rule-23 deviation.
- No small part: each clip is 50 × 34 × 19 mm, the post 54 × 46 × 36 mm.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| card between the two grip ridges | spring grip on a household item | `GRIP_GAP`, `CARD_T`, `TAPE_T` | gap 0.35 for card 0.35 to 0.60 with one strip of tape (0.45 to 0.70) | 0.20 / 0.50 | strips of tape round the card's front edge |
| card in the slot, up to the stop | loose | `SLOT` | 1.2 | 1.05 / 1.35 | none needed |

- Grip (model): 0.9 N on thin card, 2.2 N on middle, 3.1 N on thick; 4.5 N at most in a tight print. The heavy clip weighs 0.2 N. Worst case, thin card in a loose print: no grip with one strip of tape, 1.3 N with three. So the test fit is needed.
- Bed side: the edge of the grip ridges has a 0.4 mm chamfer (`BED_CHAMFER`), so the gap is 1.15 mm wide on the bed and a squashed first layer cannot bridge it.
- The Week 1 fit-gauge coupon has no ladder for card; the test fit with tape takes its place.
- Finger strain at the worst: 0.38 % (limit 1.5 %). The clip comes off with a pull. No S/M/L variant: tape does the adjusting.
- Post: no fit, the glider only rests on it.

## Assembly geometry (checked in `assembly_checks()`)
Flight frame: x = 0 at the card's front edge, + towards the back; y to the side; z up; 0 = middle of the card. `card_glider()`, `clip_on(kind)` and `on_post(shape, x)` give the posed parts.
1. **Card:** 260 × 170 mm; fold lines 30 mm in; both front corners cut from the fold line to a point 100 mm back. Folded: 200 mm wide, sides 30 mm high.
2. **Keel:** strip 100 × 70 mm, folded along the middle, both long edges folded out 15 mm. It hangs 20 mm down under the centre line, from 50 to 150 mm behind the front edge.
3. **Clip:** the card stops at x = 0; the centre line shows in the notch. The ball nose is 34 mm high (radius 17 mm) and reaches 34 mm in front of the card. 34 mm stay free between the fingers and the keel.
4. **Post:** the glider lies upside down across the 4 mm wide top edge, 46 mm above the table; its sides hang down 30 mm and stay clear of the table and the post.
5. **Balance points** behind the front edge: light 6.8, middle 5.3, heavy 3.3 cm.

**What holds what (model estimates, not bench-tested).** Flying mass 23, 28 and 38 g; 0.48 J with the heavy clip at 5 m/s. The heavy clip bends the free front of the card 2.0 mm down. A sideways push of 0.07 N tips the empty post, 0.29 N with the heavy glider on it: it is 46 mm high and falls over harmlessly.

## Print quantities per file
| file | qty |
|---|---|
| `out/clip_light` | 1 |
| `out/clip_middle` | 1 |
| `out/clip_heavy` | 1 |
| `out/post` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/DY+6/`.

## After printing
Peel off loose strings and any sharp first-layer lip, above all on the noses, between the fingers of the clips and round the holes. Weigh the clips (see "Print settings"). Test fit with one strip of tape round the card's front edge: each clip slides on until the card stops, stays on when the front edge points down and is shaken gently, and comes off with a pull. Loose: one more strip of tape. Too tight: no tape. Then the balance check: the middle clip on the flat card, across the post, balances 4 to 5.5 cm behind the front edge.

**One colour only?** Fine: the hole tells the clips apart by eye and by touch (25 mm, 20 mm, none).

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-453): no outside geometry and no outside number.

## Needs a human
- **Bench test:** fly it. Does the middle clip win with real card and a child's push; does the glider keep straight; does the light clip's 1.6 mm ball survive crashes into a wall.
- **Test fit and balance check by a grown-up:** see "After printing". The two extra strips of tape for thin card are an untried fallback.
