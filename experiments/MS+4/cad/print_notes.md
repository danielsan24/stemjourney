# MS+4 The Clicking Measuring Wheel: print notes

The parametric source is `ms_plus_4.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| wheel (closed disc, ring ramp with one step, arrow and numbers) | 1 | `out/wheel` | 159 × 159 × 14.0 | PLA | flat, numbers up | 0.20 mm | stock (15 %) | 50.7 | 1.42 |
| fork (two arms, leaf spring, spigot for the card handle) | 1 | `out/fork` | 31 × 148 × 14.0 | PLA | flat | 0.20 mm | stock (15 %) | 19.4 | 0.54 |
| pin (axle with a split tail) | 1 | `out/pin` | 39 × 14 × 9.6 | PLA | on its flat | 0.20 mm | stock (15 %) | 1.6 | 0.05 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **71.7 g** (hard cap 90; design ≤ 72) | **2.16 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, not printed): 61.2 g, 1.84 h. The card prints these: about 61 g, about 1.8 h.
- Grams and hours in the table are a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate): 71.7 g, 2.16 h. The 20 % is on purpose more than the stock 15 %. Caps: 72 g and 3.6 h target, 90 g and 5 h hard. Light tier.
- **Slicer settings:** the stock 0.20 mm PLA profile. No supports, no brim at first (a brim only if the wheel's edge lifts: see "After printing"), nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- All parts are watertight, one body, no overhang over 45° and no bridge over 20 mm.
- Walls: wheel disc 1.2 mm (6 solid layers, stiffened by five ribs and the edge), wheel edge 2.0 mm, ribs 2.4 mm; fork arms 4.0 mm, leaf 1.9 mm (it must bend), 2.5 mm over the axle holes; pin tail 3.2 mm each half. No deviation from the wall rules.
- Why 1.2 mm is enough for the disc although `parts.json` marks the wheel as load-bearing: the disc is not the wall that carries the load. The weight goes from the hub through the five ribs (2.4 mm wide, 4 mm tall) to the edge (2.0 mm thick, 7 mm wide). The disc only closes the gaps between the ribs, so that no finger goes through, and keeps the ribs from tipping.
- Smallest part: pin, 38.8 × 14 × 9.6 mm: over 30 mm.

## Fits (rule 25)
Checked at ±0.15 mm. The fits work over that range, so there is no S/M/L variant and the week 1 coupon is not needed.

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| wheel on the pin | free / rotating | `PIN_D`, `WHEEL_FREE` | 8.45 for 8.0 | 8.30 / 8.60 | works over the whole range |
| pin in the fork | free | `PIN_D`, `ARM_FREE` | 8.40 for 8.0 | 8.25 / 8.55 | the split tail gives |
| pin's bulge behind the arm | snap | `BULGE`, `SPLIT_W`, `SPLIT_L` | 0.50 mm behind the arm on each side | 0.58 / 0.43 | split tail; strain 0.98 to 1.33 %, along the layers |
| wheel between the pads | axial play, outside the fit classes | `HUB_H`, `PLAY_AX` | 15.0 for 14.0 | 14.85 / 15.15 | works over the whole range |
| leaf on the ramp | spring | `PRE`, `LIFT`, `LEAF_T` | bent 1.0 to 5.2 mm | the bend takes it up | none needed |
| card tube on the spigot | rolled to size | `SPIG_W`, `H`, `SPIG_L` | card rolled tight round 20 × 14 mm | any size | the roll and its tape |

**A printer outside ±0.15 mm?** Change `WHEEL_FREE` in `ms_plus_4.py` (wheel bore = `PIN_D` + `WHEEL_FREE`): larger if the wheel sticks on the pin, smaller if it wobbles. `ARM_FREE` does the same for the holes in the fork.

**It comes apart by hand:** pinch the two halves of the pin's tail and push.

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: x forward, y away from the reader, z up, 0 = floor, seen from the walker's right. `wheel_in_use(rolled)`, `fork_in_use(lean, rolled)`, `pin_in_use(lean)` and `handle_in_use(lean, sheets)` give the posed parts; `rolled` is in degrees since the arrow pointed down. Pictures use a lean of 55°.
1. **Wheel into the fork:** numbers towards the arm with the leaf. The wheel's edge lifts the nub on its 45° flank (5.6 mm, about 1.6 N; strain 0.43 %). A finger that holds the leaf back makes it easy.
2. **Pin:** through the leaf arm, the wheel and the plain arm, until its tail clicks. In the pictures the head is on the leaf arm. The other way round works too.
3. **In use** the leaf arm and the numbers are on the wheel's **right side**. The walker holds the wheel on the left side of the body, so the numbers face the walker. Seen from there the wheel turns clockwise and rolls to the right.
4. **The click:** the ramp rises 4.2 mm in 0.2 mm layers, then drops at one straight step. The step is set for a lean of 80°. At a lean of 42, 55 and 70° the click comes 53, 35 and 14 mm before the arrow points down again.
5. **Backwards** the step stops against the nub and the wheel locks. The leaf would crack only if someone pushed down with about 25 N while dragging it backwards on a floor with good grip (model estimate).
6. **Handle:** two A4 sheets, 10 cm overlap, make 494 mm; three make 691 mm. The hand end is at 50 to 61 cm or 63 to 79 cm at a lean of 45 to 65°.
7. The rim stands 3.5 mm from the plain arm and from the unbent leaf. The wheel's play on the pin alone lets the rim wobble 2.6 mm; with the pin's own play in the fork it is 3.6 mm as designed and 4.8 mm in the loosest print (+0.15 mm on both fits). So a wheel tipped fully to one side can rub lightly on the plain arm or the leaf. This does no harm to the measuring as long as the wheel turns freely; held upright it does not touch. The card's help row says so ("A little is normal"). The leaf keeps its way up the ramp in every case. The gap between the wheel and the top of the fork is 4.4 mm.

**Loads (model estimates, not bench-tested).** 10 N sideways at the wheel gives 11 MPa in the arm; 5 N sideways at the end of a three-sheet handle gives 5 MPa in the spigot. Nothing here stands or carries a raised load.

## Print quantities per file
| file | qty |
|---|---|
| `out/wheel` | 1 |
| `out/fork` | 1 |
| `out/pin` | 1 |

One plate on a 220 mm bed, two on a 180 mm bed. Print pack: `dist/print/MS+4/`.

## After printing
Peel off loose strings and any first-layer lip, above all round the wheel's edge and in the holes. **Test fit:** the pin slides through the wheel and turns easily; wheel into the fork, numbers towards the leaf; pin through until its tail clicks; lift the wheel and turn it the way of the curved arrow: one click in every turn. The handle is made the day before, and then pulled and bent gently.

**The wide disc lifts at its edge?** (How flat it prints is not tested.) Stop the print. Wash the plate with warm water and washing-up liquid, dry it, do not touch it with your fingers, and start again. If it still lifts, switch on the slicer's brim (5 mm all round): the wheel then needs 159.1 + 2 × 5.1 = 169.3 mm and still fits a 180 mm bed on a plate of its own. Peel the brim off cleanly: a rest of it on the edge makes the wheel bump. A disc that stays bent is printed again.

**Storage:** wheel out, pin back in the fork. The leaf must not stay bent for weeks: it would slowly lose its spring.

**One colour only?** Fine. The arrows and numbers are raised 0.8 mm: a marker drawn over them makes them easy to see.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Every part fits 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-474): no outside geometry and no outside number. The pin follows the pattern of this project's own MC-1 pin.

## Needs a human
- **Bench test:** is the click loud enough on a real floor; does the wheel roll without skidding on polished tiles; do the first layers of the thin disc stay flat; the leaf after some hundreds of turns.
- **Card handle:** stiffness and tape joints with real card, two and three sheets. The grown-up's pull the day before is the check in each home.
- **Test fit by a grown-up:** see "After printing".
