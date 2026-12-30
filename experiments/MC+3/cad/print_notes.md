# MC+3 The Screw That Turns a Wheel: print notes

The parametric source is `mc_plus_3.py` (build123d); the sizes of the thread and the teeth are in `../model.py`. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. No part has been made yet.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| base (plate with two open slots for the screw and a split post for the wheel) | 1 | `out/base` | 82 × 78 × 45.5 | PLA | plate flat, slots and post up | 0.20 mm | stock (15 %) | 31.3 | 0.88 |
| screw (disc and thread in one piece) | 1 | `out/screw` | 58 × 58 × 64.0 | PLA | standing on its disc, hollow down | 0.20 mm | stock (15 %) | 19.8 | 0.55 |
| wheel (12 teeth, with its knob) | 1 | `out/wheel` | 38 × 38 × 35.0 | PLA | teeth on the bed, knob up | 0.20 mm | stock (15 %) | 8.3 | 0.23 |
| E wheel (only if the normal wheel is too tight: thinner teeth, an E on the knob) | 0 (spare) | `out/wheel_E` | 38 × 38 × 35.0 | PLA | teeth on the bed, knob up | 0.20 mm | stock (15 %) | 8.3 | 0.23 |
| **episode total** (1 plate, slicer estimate; the volume model says 59.4 g, 1.81 h) | | | | | | | | **54.3 g** (hard cap 90; design ≤ 72) | **2.3 h** (hard cap 5; design ≤ 3.6) |

## No part of another station is needed
Every family prints one plate: base, screw, wheel. The prepared spec asked for the MC-1 pin and knob; the card uses neither.

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, Bambu Lab A1): 54.3 g, 2.3 h for the three parts. The card says: about 54 g, about 2.3 h.
- Grams and hours in the rows above are a **model estimate** (`tools/check_mesh.py`). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- All watertight, one body each. As designed, nothing leans more than 45° from upright except short bridges.
- **Ripples on the thread:** the exported mesh of the thread is not perfectly smooth. Against the designed flanks it has small ripples, up to about 0.1 mm deep (measured on `out/screw.stl`), so single small facets on the flank that looks down lean more than 45°. They are about half a layer high. The slicer reports no floating part.
- **Screw:** stands on its disc. Its thread is lopsided on purpose: the flank that looks down in the print rises at 47° and needs no supports, the flank that looks up is steep (20°). A symmetrical steep thread would lean 70° when standing. The hollow for the fingertip faces the bed; its roof is a flat bridge of 8.6 mm (limit 20 mm).
- **Base:** the open slots lean 42° from upright, so their upper side prints without supports.
- **Smallest walls** (measured on the solids by `wall_checks()`, asserted at 1.6 mm or more in `assembly_checks()`, because the twist passes there): wheel and E wheel, between the room for the post and the outside at the foot of the knob: 1.77 mm; base, between the relief for the thread and the back of the bearing by the disc: 1.8 mm. The 5th-percentile wall of `check_mesh.json` does not see such small places.
- **Tips:** the tip of the thread is 1.2 mm wide and stands on a foot of more than 5 mm; the tips of the teeth are 1.2 mm wide. The lowest values in `check_mesh.json` are taken at sharp edges, where two faces meet; they are not walls.
- **Wheel:** the room for the post ends in a 45° cone with a flat bridge of 4 mm. The hub closes in at 45° round the foot of the knob.
- Smallest part: wheel, 37.7 × 37.7 × 35 mm.

## Fits (rule 25)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| screw in the two slots | free / rotating | `FREE`, `JR_A` 7.0, `JR_B` 6.0 | 0.45 mm of air on the diameter | 0.30 / 0.60 | the slot is open: the screw can move away from the wheel |
| wheel on its tube | free / rotating | `FREE`, `TUBE_R` 10.0 | 0.45 mm of air on the diameter | 0.30 / 0.60 | it turns at both ends of the range. If it binds: take the wheel off, peel plastic strings and any first-layer lip out of its hole and off the tube, and try again; still tight: print the wheel again. No sanding |
| thread and teeth | play | `LASH` 0.70 along the screw | 2.6° of play at the wheel on the solids | more or less play; in no simulated home too tight | **E wheel** (`EASY` 0.35): 3.8° of play |
| screw along its axis | end play | `PLAY_IN` 0.2, `PLAY_OUT` 0.3 | 0.25 / 0.35 mm on the solids | as the bearing wall comes out | none needed |
| wheel over the split post | click | `CLICK` 0.40, `POST_SLOT` 2.0 | strain 0.24 %, pull to take off 15 N | 0.15 % and 9 N / 0.34 % and 21 N | comes off by pulling the knob straight up |

No S / M / L variant: the running fits work across ±0.15 mm. The one variant is the E wheel, with the letter E on its knob. No bought object goes into a part, so the week 1 coupon is not needed.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: table z = 0, wheel axis = z axis, screw axis parallel to y at x = 30.19, z = 31, disc at −y. `posed_screw(s, START)` and `posed_wheel(w, START, off=k*30)` give the start position; `off=AT_MARK` puts the arrow on the triangle.
1. **Base** taped to the table, disc side towards the child. The disc turns outside the base, 2 mm above the table.
2. **Screw into the slots:** from above, then 8.2 mm down along the slots, away from the post. The disc is outside the base.
3. **Wheel over the post:** the teeth slide down past the thread when the wheel is turned by up to 2°. It clicks.
4. **Start position:** hollow at the top, arrow on the triangle. The two go together: whenever the hollow is at the top, the arrow is in one of its 12 places.
5. **One turn of the disc:** the wheel moves on by one tooth, 30°. Disc clockwise, seen from the child: arrow clockwise, seen from above (`off=AT_MARK-30`). No part touches another in 8 places of a turn.
6. **Twist the knob:** the arrow moves 3.9° to 6.7° to and fro (5th to 95th of the simulated homes), 1.0 to 1.7 mm at its tip. The disc does not turn; it may slide in or out by about half a millimetre.
7. **Apart:** pull the wheel straight up by its knob, then lift the screw up out of the slots.

**What holds what (model estimates, not bench-tested).** The screw is held by the base and the wheel together: with the wheel on, a move of 2.5 mm across its axis in any of 18 directions hits something. The push along the screw goes into the bearing at the disc: into its outer face one way, into the seat of the cone the other way. The cone touches only the lower side of the slot, so it pushes the screw into the closed side, never out. A hard twist by a grown-up's hand (1.5 N m, assumed) pushes 87 N on one tooth: 6.2 N/mm² in the tooth, 5.7 in the bearing wall, solid sections, against an assumed limit of 20 across the layers. No load is raised and nothing can fall.

## Print quantities per file
| file | qty |
|---|---|
| `out/base` | 1 |
| `out/screw` | 1 |
| `out/wheel` | 1 |
| `out/wheel_E` | 0 (only if the test fit asks for it) |

One plate on a 220 mm bed and one on a 180 mm bed. Print pack: `dist/print/MC+3/`.

## After printing
Peel off loose strings of plastic and any sharp first-layer lip, above all on the thread, the teeth and in the two slots. Test fit: lay the screw in the slots, press the wheel on until it clicks, and turn the disc until the arrow has gone once round. It must turn with one fingertip. Too stiff: print the E wheel. No oil or grease: rubbing is what holds the wheel. The day before: do steps 1 to 7 of the card once.

**One colour only?** Fine. A second colour for the wheel makes the arrow easier to see.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`, 6 of 6 plates). The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-130): no outside geometry and no outside number.

## Needs a human
- **Bench check:** does the disc turn with one fingertip straight from the printer? Does the wheel hold at a firm twist, with smooth and with rough PLA? How hard is the click, on and off?
- **The rubbing** of printed PLA on PLA (0.12 to 0.50) is assumed. The wheel would turn the screw only under about 0.10.
- **The E wheel** has not been tried.
- **Test fit and trial by a grown-up:** see "After printing".
