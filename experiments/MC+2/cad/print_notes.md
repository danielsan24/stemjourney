# MC+2 Turn It, Slide It: print notes

The parametric source is `mc_plus_2.py` (build123d). It imports every interface (module, teeth, pin, bores, board thickness, arrow, knob hole) from `experiments/MC-1/cad/mc_1.py`. Meshes are written to `out/` (`.stl` and `.3mf`, mm, one object per file), previews to `out/preview/`. Results: `check_mesh.json` (meshes) and `assembly_checks.json` (assembly).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| bar (26 tooth spacings, slot, numbers 0 to 4 and a mark every 5 mm) | 1 | `out/bar` | 163 × 26 × 5.2 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 11.4 | 0.32 |
| board (two D-shaped guide holes, holes 15 and 30, start triangles, pointer, hollow feet) | 1 | `out/board` | 130 × 114 × 22.8 | PLA | face down, feet up (numbers print on the first layer) | 0.20 mm | stock (15 %) | 31.4 | 0.88 |
| handle (key for the small gear's arrow, hole for the knob) | 1 | `out/handle` | 38 × 17 × 10.0 | PLA | top face down, key up | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| looser handle (only if the handle binds in the test fit) | 0 | `out/handle_loose` | 38 × 17 × 10.0 | PLA | top face down, key up | 0.20 mm | stock (15 %) | 1.5 | 0.04 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **44.3 g** (hard cap 90; design ≤ 72) | **1.39 h** (hard cap 5; design ≤ 3.6) |

**Reused from MC-1, not printed here:** small gear (`gear15`) × 1, pin (`pin_M`, or the size that fitted) × 3, knob (`crank`) × 1; for the 9–12 part also the big gear (`gear30`) × 1. A family without them prints them from `dist/print/MC-1/single_parts/`: `gear15` × 1, `crank` × 1 and `pin_M` × 3 on one plate, 7.7 g, 0.69 h; with `gear30` × 1, 15.4 g, 1.06 h (slicer estimate, stock profile, Bambu Lab A1; the plate also slices for the P2S and the A1 mini; not printed).

## Estimates
- **Slicer estimate** (OrcaSlicer, `release/slicer.json`, not printed): 39.7 g, 1.82 h for the plate on a Bambu Lab A1 with its stock profiles `0.20mm Standard @BBL A1` and `Generic PLA @BBL A1`. The plates also slice for the Bambu Lab P2S (`0.20mm Standard @BBL P2S`, `Generic PLA @BBL P2S`) and the A1 mini (`0.20mm Standard @BBL A1M`, `Generic PLA @BBL A1M`). The Prusa and Creality printers named below were not sliced for this card. The card prints these: about 40 g, about 1.8 h.
- Grams and hours in the table above are a **model estimate**, not a slicer figure: `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). Per-part hours leave out the 0.1 h start that `check_mesh.json` adds to each part.
- Light tier, more than 10 % under the 72 g / 3.6 h target. No shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile is enough. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Every part is watertight and one body, with no overhang above 45°. The only bridges are the floors of the marks on the bed face of the board and the handle (at most 5.5 mm).
- Largest part: bar, 163.4 mm. Smallest: handle, 38.2 mm. No small part.
- **Walls (from the source, asserted):** bar 4.3 mm between slot and tooth roots, 5.2 mm at the slot ends, 1.85 mm at the tooth tips; board 4.0 mm rings and ribs, no window longer than 29 mm; handle 2.3 mm round the pin head, 2.5 mm round the knob hole, key 1.83 mm at its thinnest.
- The bar's 5th-percentile "wall" is 1.21 mm: these are the lands between the strokes of its numbers and marks, not walls. No rule-23 deviation.

## Fits (rule 25)
Clearances are across the diameter or the width. The ±0.15 mm column is the printer-to-printer variation on the opening. If your holes ran small on the Week 1 fit coupon (`print/fit_coupon/`), start with the S pins; if they ran large, with the L pins.

| joint | class | parameters | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| bar's slot on the two guide pins | free (+0.35…+0.50) | `SLOT_W` = MC-1 `PIN_NOM` + `GEAR_FREE` | 8.45 on 8.0 = +0.45 | +0.30 / +0.60 | MC-1 pins S / M / L (7.85 / 8.00 / 8.15): bar stiff → S |
| pin in a board hole (4 holes) | location (+0.15…+0.25) | `HOLE_LOC` = `PIN_NOM` + `BOARD_LOC` | 8.20 on 8.0 = +0.20 | +0.05 / +0.35 | the same pins: loose in the board → L |
| flat side of a guide pin in its D-shaped hole | location, one side | `GUIDE_FLAT` = MC-1 `PIN_FLAT` + `BOARD_LOC` / 2 | 0.10 on the flat side | +0.03 / +0.18 | turn the pin until it drops in; the pin sizes share the same flat |
| pin click under the board | snap | MC-1 `DETENT_INTERF`, `BOARD_T` 4.0 | each tine closes 0.25 mm of 0.40; strain 0.84 % (limit 3 % along the layers) | passes at both | undone by squeezing the tail tips under the board |
| gear on its pin | free, MC-1 unchanged | `PIN_NOM`, `GEAR_FREE` | +0.45 | +0.30 / +0.60 | pins S / M / L |
| gear teeth on the bar's teeth | running clearance | `BACKLASH`, `RACK_THIN`, `TIP_RELIEF`, `SLOT_W` | least gap 0.12 mm; the slot lets the bar move 0.225 mm away | −0.15 (teeth 0.15 mm fatter on both parts): the bar backs off 0.07 mm, the slot allows 0.15. +0.15 (every opening larger, every play against the mesh, M pins): bar and gear stand up to 1.18 mm further apart, contact ratio 0.76: one tooth can let go just before the next one pushes, a small jerk; one turn still slides the bar 93.5 mm. With L pins: 0.82 mm, 0.94, 93.7 mm (computed in `assembly_checks()`, not bench-tested) | bar stiff: S pins; jerky: L pins |
| handle's hole over the pin head | free | `HEAD_HOLE` = `PIN_HEAD_D` + `HEAD_CLEAR` | 12.45 on 12.0 = +0.45 | +0.30 / +0.60 | goes on by hand at both ends of the range; tight: print `handle_loose` (+0.60) from `fit_variants.3mf` |
| handle's key in the small gear's arrow | free | `KEY_SIDE` 0.20 a side, `KEY_L` 5.0 | +0.40; turns 1.4° before it pushes | +0.25 / +0.55 | goes in and drives the gear at both ends of the range; loose: one turn of thin tape round the key; tight: print `handle_loose` (+0.50) from `fit_variants.3mf` |
| knob in the handle | slip (+0.25…+0.35), MC-1 unchanged | `CRANK_HOLE`, `CRANK_PEG` | 6.30 on 6.0 = +0.30 | +0.15 / +0.45 | one turn of tape round the peg, or MC-1's `crank_L` |

No part holds a bought object. MC-1's S and L pins adjust the fits that decide whether the bar runs. One variant of this card's own: `handle_loose`, with 0.60 mm over the pin head and 0.25 mm a side at the key. Its key is 1.73 mm thick and bends with about 18 MPa under the hard 10 N pull (assumed limit 20 MPa), so print it only if the normal handle binds.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
1. **Bar on the board**, numbers up, teeth towards holes 15 and 30, number edge towards the pointer.
2. **Two guide pins** through the slot into the two guide holes. These holes are D-shaped: a guide pin goes in only with **the flat side of its head towards the pointer** (towards the reader). This keeps the round side of the pin where the slot pushes on it; the other way round the bar could move 1.6 mm away from the gear.
3. **Bar to 0:** slide it to the right until it stops. The pointer stands at 0.
4. **Gear on the third pin first**, arrow side up, then the pin into its hole: the small gear in hole 15, the big gear in hole 30 (round holes: the pin goes in any way round). The small gear's arrow points at triangle 15 (150°), the big gear's at triangle 30 (90°). In both, a tooth points straight at the bar, and the same bar position (0) fits both gears. The gear drops between the bar's teeth only within about 1° of this angle: if teeth sit on teeth, do not push; turn the gear a tiny bit until it drops in, then push the pin.
5. **Handle** over the pin head, key into the small gear's arrow. It fits one way only; its point and the triangle on its top show where the arrow points. The **knob** sits in the handle's small hole from the set-up on; handle and knob go on and come off together. The big gear takes the knob directly.
6. **Turn clockwise** (seen from above): the bar slides to the left, 94.0 mm for one turn of the small gear and for half a turn of the big gear. After 120 mm the slot's end meets a pin; the big gear has then done 0.64 turn.
7. **Wrong hole (a help row on the card):** the small gear in hole 30 stays 11.8 mm away from the bar at every angle; the bar does not move. The big gear cannot go into hole 15: it would overlap the bar.
8. **Clearances through a full turn:** handle to guide pins 2.3 mm, handle to bar 0.8 mm (above it), knob to guide pins 3.3 mm, handle to triangle 15 2.8 mm.
9. The bar sweeps 283.4 mm in all, 141.7 mm to each side of the pointer.

**What holds what.** Pins click under the board; the pin heads hold the bar and the gears down. The handle and the knob are held by gravity: they stay on while the board is flat on the table, and lift off by hand. A handle or knob that lifts off is put back; nothing breaks.

**Sideways push (model estimate, not bench-tested):** about 0.5 N at the middle of the knob, 48 mm above the table, tips the board if nobody holds it. So one hand holds the board while the other turns.

**Handle's key (model estimate, not bench-tested):** a hard 10 N pull on the knob bends the key with about 15 MPa across its layers (assumed limit 20 MPa). It is the thinnest loaded piece: look at it before every session, and never force the bar at its end.

## Print quantities per file
| file | qty |
|---|---|
| `out/bar` | 1 |
| `out/board` | 1 |
| `out/handle` | 1 |
| `out/handle_loose` | 0 (1 in `fit_variants.3mf`) |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MC+2/`.

## After printing
Peel off loose strings and any first-layer lip, above all between the bar's teeth, in the slot and round the board's holes. Then the test fit: two pins through the slot (flat sides to the pointer), the bar slides freely from end to end; one turn of the handle slides it smoothly; for 9–12 the same with the big gear in hole 30, half a turn. Take everything apart.

**One colour only?** The triangles are cut through and show the table. The numbers and marks are cut in and read by shadow: go over the bar's numbers and marks with a marker, or print the bar in a light colour. A gear in another colour than the board makes the steps easier to follow.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-126): no outside geometry and no outside number. The bar's teeth follow the MC-1 module-2 standard.

## Needs a human
- **Bench test:** the bar on its guide pins (S, M, L); the mesh of both gears over the whole 120 mm; the handle's key under a firm turn; the D-shaped guide holes with a child's hands.
- **Test fit by a grown-up, right after printing:** see "After printing".
