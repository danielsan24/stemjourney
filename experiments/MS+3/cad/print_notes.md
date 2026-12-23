# MS+3 The Stretchy Weighing Scale: print notes

The parametric source is `ms_plus_3.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| hanger (ridge, slot for the paper strip, neck and head for the band) | 1 | `out/hanger` | 66 × 131 × 10.0 | PLA | flat, ridge up | 0.20 mm | stock (15 %) | 14.8 | 0.42 |
| pointer (two hooks, two tips) | 1 | `out/pointer` | 38 × 60 × 3.2 | PLA | flat | 0.20 mm | stock (15 %) | 2.9 | 0.08 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **17.7 g** (hard cap 90; design ≤ 72) | **0.65 h** (hard cap 5; design ≤ 3.6) |

## No MS-1 part is needed
Every family prints the same two files, with or without station 1: `hanger` and `pointer`, 15.6 g and 0.68 h together (slicer estimate). The MS-1 pan has holes in its floor and cannot hold water, and one MS-1 block moves this scale less than 1 mm (spec section 4).

## Estimates
- **Slicer estimate** (`release/slicer.json`, stock profile, not printed): 15.6 g, 0.68 h for the plate. The card prints these: about 16 g, about 0.7 h.
- Grams and hours in the table above are a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). The 20 % is on purpose more than the stock 15 % in the parts table: the model should err on the heavy side (17.7 g against 15.6 g sliced). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile. No brim, no supports, nothing to change, so no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Both parts are watertight, one body, with no overhang above 45° and no bridge.
- Walls: hanger plate 4.0 mm, ridge 3.0 mm, bar in front of the slot 6.0 mm, neck 12 × 4 mm; pointer 3.2 mm thick, hooks 5.0 mm wide. No rule-23 deviation.
- Smallest part: pointer, 38 × 60 mm. No small part.

## Fits (rule 25)
No two printed parts touch, so there is no printed fit and no S/M/L variant. Every opening takes a home-kit thing with generous play and works over ±0.15 mm. The week 1 coupon is not needed.

| opening | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| paper strip in the slot, across | loose | `STRIP_W`, `SLOT_CLEAR_W` | 56 for a 52.5 (A4) or 54 (Letter) strip | 55.85 / 56.15 | tape holds the strip; it can sit higher or lower |
| paper strip in the slot, thickness | loose | `STRIP_T`, `SLOT_CLEAR_T` | 3.0 for 4 layers of paper with their folds, at most 1.5 | 2.85 / 3.15 | press the folds flat |
| band on the neck | loose | `NECK_L`, `BAND_W_MAX` | 6.0 for a band up to 2 wide | 5.85 / 6.15 | the wide head keeps it on |
| band or string into a hook | loose | `GAP`, `BAND_W_MAX` | 4.0 for a band up to 2 wide | 3.85 / 4.15 | put it in slack; it sits 7.5 mm above the way in |
| chain length and stiffness | adjustable | bands in the chain | 2 bands | | 1, 2 or 3 bands, set by the grown-up's trial |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
Use frame: x to the right, y away from the reader into the table, z up; 0 is the table edge and the hanger's upper face. `hanger_in_use()`, `pointer_in_use(tip_z)` and `strip_box()` give the posed parts.
1. **Hanger** upside down from its print pose: **ridge down**, against the table edge. The tongue lies 100 mm onto the table. The heavy book lies on the tongue, wholly on the table, its front about 30 mm behind the table edge: the taped paper ends 19 mm behind it.
2. **Strip:** A4 folded in half lengthwise twice (297 × 52.5 mm), down through the slot from above; the top 30 mm folds back towards the table and is taped. 267 mm hang below the hanger's top.
3. **Chain:** the top band hangs round the neck, one strand each side, behind the head.
4. **Pointer:** flat to the reader. Its **upper hook opens on the right, the lower one on the left**; turned over, the other way round, and it works the same. The band sits 25 mm above the tips, the string 25 mm below.
5. The pointer hangs 8.9 mm in front of the paper; 7 mm of paper show beyond each tip for the mark. It can turn about 25° before a tip touches the paper.
6. With 2 middle bands the tips are 161 mm below the hanger's top with the empty pot and 231 mm with 4 loads (model estimate).
7. The pot's bottom is about 48 cm below the table top; the bowl stands under it on the floor.

**What holds what (model estimates, not bench-tested).** Full load 1.8 N. With a 1 kg book the hanger lifts only at a pull of about 23 N on the neck. At a pull of 20 N the neck, the bar and the hooks see about 9 to 11 MPa. A sideways push swings the pot; it tips nothing, because nothing stands. Band and string cannot slide off while they are pulled tight: the head is 8 mm wider than the neck on each side, the hooks have a lip of 7.5 mm. A slack band can be lifted off by hand.

## Print quantities per file
| file | qty |
|---|---|
| `out/hanger` | 1 |
| `out/pointer` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MS+3/`.

## After printing
Peel off loose strings and any first-layer lip, above all in the slot, round the neck and in both hooks: the band must touch no sharp edge. Test fit: the folded strip drops through the slot; a rubber band goes over the head onto the neck and into both hooks without force. Before the child joins: the trial with 4 loads (spec section 2).

**One colour only?** Fine: nothing on the parts has to be read. A pointer in a dark or bright colour is easier to see against white paper.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Both parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-471): no outside geometry and no outside number.

## Needs a human
- **Bench test:** the drop per load with three kinds of household band; the neck and hooks with a real band; whether the strip hangs flat; one hour under full load.
- **Test fit and trial by a grown-up:** see "After printing".
