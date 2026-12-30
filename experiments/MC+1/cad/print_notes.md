# MC+1 The Click-Click Crane: print notes

The parametric source is `mc_plus_1.py` (build123d); the sizes that decide the effect are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. No part has been made yet.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base (plate with post, guard ring, click arm and nose) | 1 | `out/base` | 151 × 85 × 25.3 | PLA | flat, post up | 0.20 mm | stock (15 %) | 32.5 | 0.91 |
| winder (toothed wheel, drum, handle) | 1 | `out/winder` | 59 × 49 × 63.0 | PLA | toothed wheel down, handle up | 0.20 mm | stock (15 %) | 12.2 | 0.34 |
| pin (keeps the winder on) | 1 | `out/pin` | 30 × 18 × 11.4 | PLA | lying on its flat side | 0.20 mm | stock (15 %) | 1.6 | 0.04 |
| S pin (only if the pin is too tight in the test fit) | 0 | `out/pin_S` | 30 × 18 × 11.4 | PLA | lying on its flat side | 0.20 mm | stock (15 %) | 1.6 | 0.04 |
| L pin (only if the pin is loose in the test fit) | 0 | `out/pin_L` | 30 × 18 × 11.4 | PLA | lying on its flat side | 0.20 mm | stock (15 %) | 1.6 | 0.05 |
| looser winder (only if the winder drags on the post) | 0 | `out/winder_loose` | 59 × 49 × 63.0 | PLA | toothed wheel down, handle up | 0.20 mm | stock (15 %) | 12.2 | 0.34 |
| snugger winder (only if the winder wobbles on the post) | 0 | `out/winder_snug` | 59 × 49 × 63.0 | PLA | toothed wheel down, handle up | 0.20 mm | stock (15 %) | 12.2 | 0.34 |
| **episode total** (1 plate, slicer estimate; the volume model says 46.3 g, 1.44 h) | | | | | | | | **43.0 g** (hard cap 90; design ≤ 72) | **1.94 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
The pin follows the pin standard of MC-1 (`experiments/MC-1/cad/mc_1.py`, imported: 8.0 mm, 0.20 location fit, 0.35 mm bulge), but it is longer and has a wider head. The MC-1 pin and knob themselves are not used.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile): 43.0 g, 1.94 h for the whole plate. The card says: about 43 g, about 1.9 h.
- Grams and hours in the rows are a **model estimate** (`tools/check_mesh.py`). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Watertight, one body each, no overhang under 45°: the slanted arm and the flange of the winder rise 1.05 mm for every 1 mm across.
- Bridges: only the small string hole (1.6 mm). The wider room for the bulge under the plate closes with a 45° cone, not with a flat ledge, so no strands hang there; 0.35 mm of air stays round the open bulge.
- Walls: click arm 1.6 mm, guard ring 2.0 mm, post 2.9 mm. The thinnest readings (0.7 mm) are the edges of tooth tops and of the pin's chamfer. No rule-23 deviation.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| winder on the post | free | `POST_FREE` 0.45 | bore 14.45 on 14.0 | 0.30 / 0.60 mm of air: turns freely at both | clear the holes first; drags: print `winder_loose` (`POST_FREE` + `POST_VAR` 0.10 = 0.55); wobbles: print `winder_snug` (− 0.10 = 0.35) |
| pin in the post | location | `PIN_LOC` 0.20 (MC-1 `BOARD_LOC`) | hole 8.20 on 8.0 | 0.05 / 0.35 mm of air: still goes in, still holds | too tight: print `pin_S` (shaft − `PIN_VAR` 0.15 = 7.85; 0.20 mm of air in a hole at −0.15); loose: print `pin_L` (8.15; 0.20 mm of air in a hole at +0.15) |
| bulge of the pin behind its ledge | snap | `DETENT` 0.35 (MC-1), `SPLIT_L` 19 | 0.25 mm on each side | 0.32 / 0.17 mm; bend of the tail 0.47 % at most, along the layers | pushed out by a finger from below |
| click arm in the teeth | spring | `ARM_GAP` 0.25, `R_TIP`, `R_ROOT` | 2.25 mm of tooth behind the tip | 1.72 mm with every error and the play at its worst | the arm springs in by itself |
| string in its hole | free | `STRING_HOLE` 2.4 | string 1.0 to 1.5 mm | 2.25 / 2.55 mm; a double knot of a 1.0 mm string is taken as 3.0 mm (assumed) | a bigger knot |
| string in the nose | free | `GROOVE_W` 3.0 | string 1.0 to 1.5 mm | 2.85 / 3.15 mm | none needed |

The normal parts are made to work across ±0.15 mm. For a printer outside that, or a fit that feels wrong, four variants are ready in `fit_variants.3mf` of each bed folder and in `single_parts`, quantity 0: `pin_S`, `pin_L` (a letter S or L in the head), `winder_loose`, `winder_snug`. Both pins still catch by 0.25 mm on each side in the hole they are made for (`assembly_checks()`).

**Fit-gauge coupon (Week 1, `print/fit_coupon/print_notes.md`):** its result bears on this print. If your printer made tight holes in the coupon (an object needed a larger hole than its size says), expect a tight pin and a winder that drags: have `pin_S` and `winder_loose` in mind. If its holes came out wide, expect the opposite: `pin_L` and `winder_snug`. The test fit decides; print a variant only when it asks for one.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: the base in its print position, table top at z = 0, +x out over the table's edge, winder about the z axis. `crane(parts, turn, out)` gives the posed crane (turn: degrees in the lifting direction; out: the click arm pulled out by this many mm), `string_line(lift)` the string.
1. **Base** flat on the table, straight front edge level with the table's edge; only the nose sticks out, by 13 mm. The string hangs 10 mm in front of the edge and touches no table.
2. **Winder** over the post, with the click arm held out by its tab. Lifting is clockwise seen from above: the arrow on the back of the base.
3. **Pin** down through the post, until the bulge opens in the wider room under the plate. Its head stands over the winder's bore with 0.6 mm of play.
4. **String** from the drum over the groove of the nose, down to the bottle's neck.
5. **One turn** is 12 clicks. The steep side of a tooth leans by 8°, so a load pulls the click arm in, not out.
6. **Tab pulled out:** the winder is free both ways. The plate stops the arm after 4 mm (bend 0.60 %, along the layers), and the arm springs back when the tab is let go.

**Gaps at the teeth:** 3.5 mm to the guard ring, 4.2 mm to the click arm, 0.8 mm under the wheel; all under 5 mm. With the tab pulled out the gap at the arm grows to about 8 mm: only the grown-up does that. The slanted arm passes 21 mm above the plate.

**What holds what (model estimates, not bench-tested).**
- The heaviest bottle pushes on the click arm with 1.8 N (1.7 MPa). A child who forces the handle back with 20 N gives 23.8 N and 22 MPa along the layers; the arm buckles at about 97 N.
- 20 N sideways on the handle gives 4.4 MPa across the layers at the foot of the post, if its wall is solid.
- **Raised load:** without tape a string load of about 2.4 N tips the crane over the table's edge; the usual bottle gives 1.7 N, the heaviest 2.8 N. Two strips of tape are therefore needed. With tape and a hand a sideways push of 13.7 N or more on the handle is needed to tip it (19 of 20 simulated homes); turning takes 1.4 to 3.2 N.
- The winder cannot come off: the pin's head covers its bore. Handle let go with the arm held out: at most about 2.6 m/s at the handle, 19 mJ in the winder. The handle is one piece with the winder and cannot fly off.

## Print quantities per file
| file | qty |
|---|---|
| `out/base` | 1 |
| `out/winder` | 1 |
| `out/pin` | 1 |
| `out/pin_S`, `out/pin_L`, `out/winder_loose`, `out/winder_snug` | 0 (1 of each in `fit_variants.3mf`) |

One plate on every bed. Print pack: `dist/print/MC+1/`.

## After printing
Peel off loose strings of plastic and any sharp first-layer lip, above all at the teeth, in the slot of the click arm and in the holes, also from below, where the tail of the pin opens. Test fit: hold the click arm out by its tab, lower the winder, push the pin in until it snaps. The winder turns freely the way of the arrow and clicks 12 times in one turn; the other way it stops at a click; pulled up, it stays on. Not right? Clear the holes again, then print the variant that the table of fits names. The day before: the whole test once with the bottle.

**One colour only?** Fine. A second colour for the winder makes the teeth easier to see.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`). The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-036): no outside geometry and no outside number.

## Needs a human
- **Bench check:** is the click easy to hear? Does the click arm spring back after a few hundred clicks? Does the pin snap in and come out by hand?
- **String:** does a double knot of a 1.0 mm string hold in the hole? Does the string stay on the drum and in the groove?
- **Tape:** do two strips hold on the family's table?
- **Letting down:** can one grown-up hold the handle and pull the tab at the same time with ease?
