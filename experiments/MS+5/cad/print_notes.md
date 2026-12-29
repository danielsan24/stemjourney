# MS+5 How Tall Is the Courtyard Tree?: print notes

The parametric source is `ms_plus_5.py` (build123d). Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| gauge (scale, grip, two windows, hole for the string) | 1 | `out/gauge` | 124 × 159 × 18.9 | PLA | flat, marks up | 0.20 mm | stock (15 %) | 37.5 | 1.05 |
| weight (cylinder with a neck) | 1 | `out/weight` | 32 × 32 × 38.0 | PLA | standing, neck up | 0.20 mm | 100 % | 26.6 | 0.25 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **64.1 g** (hard cap 90; design ≤ 72) | **1.45 h** (hard cap 5; design ≤ 3.6) |

The weight's row gives its solid mass (100 % infill, CAD volume × 1.24 g/cm³), and the total grams add it. The hours are the stock-infill model, too low for a solid weight. The slicer estimate, with the weight solid, is 61.9 g and 2.21 h.

## No MS-1 part is needed
Every family prints the same two files, with or without station 1, and needs no size from the week 1 coupon.

## Estimates
- **Slicer estimate** (`release/slicer.json`, weight at 100 % infill, not printed): 61.9 g, 2.21 h, one plate. The card prints: about 62 g, about 2.2 h.
- The table is a **model estimate** (`tools/check_mesh.py`: 0.85 mm solid skin, 20 % infill, 8 mm³/s, plus 0.15 h for the plate). Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile; the weight solid, 100 % infill (`print/settings.yaml`). The plate file does not store the infill: select the weight in the slicer and set 100 % infill for that part only. At 3 m/s of breeze the solid weight hangs 1.6 degrees off, a 12 g one 3.1 (model). No brim, no supports.

## Mesh checks (`check_mesh.json`)
- Both parts are watertight, one body, with no overhang above 45° and no bridge: the windows stand on a corner, the weight's hole is drop-shaped.
- Walls: gauge plate 3.2 mm (2.4 mm under the marks), window blocks 8 × 18 mm, wall round the string's hole 4.2 mm; weight's neck 16 mm. No rule-23 deviation.
- Smallest part: weight, 32 mm across, 38 mm tall. No small part.

## Fits (rule 25)
No two printed parts touch, so there is no printed fit and no S/M/L variant. Both holes take string and work over ±0.15 mm. The string's hole: 2.6 mm = 2.0 string + 0.45 free fit + 0.15 bore compensation (`HOLE_CLEAR` = 0.6 holds the last two).

| opening | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| string's hole in the gauge | free | `STRING_D`, `HOLE_CLEAR` | 2.6 for string of 1 to 2 | 2.45 / 2.75 | more knots on top of each other |
| hole in the weight's neck | loose | `STRING_D`, `TIE_CLEAR` | 4.0 for string of 1 to 2 | 3.85 / 4.15 | tied round the plastic above the hole |

## Assembly geometry (for the card's steps; checked in `assembly_checks()`)
World frame: X level towards the target, Y away from the reader, Z up; 0 is the string's hole on the marked face. `gauge_in_use(reading)`, `weight_in_use()` and `string_in_use()` give the posed parts. The reader sees the marked face, with the target on the right and the child's eye on the left.
1. **String:** through the small hole from the marked side, knots on the plain back. It leaves the gauge 7 mm in front of the marks.
2. **Weight:** its top hangs 122 mm below the hole, 17 mm past the edge of the scale. It clears the gauge at every reading from −10 to 75.
3. **Zero:** with the line of sight level the string lies on the 0 line. Looking up, it moves over the scale towards the eye. The gauge may lean sideways by about 3.5 degrees before a 1 mm string touches it.
4. **Line of sight:** through the back window (6 mm, near the eye), then the front window (8 mm, 111 mm further on). The eye is 30 mm (two fingers) behind the back window and sees the whole front window through it. The front window shows 1.6 degrees each way.
5. **Marks:** a line every 5 (1.8 mm per degree at the edge), longer every 15; the 45 line is the longest and widest, has the biggest number and ends in a notch that can be felt. Each number stands upright when the string hangs there. Read straight on: from 10 degrees to the side the reading is 0.7 degrees off.
6. **Grip:** 70 mm long, 33 mm above the bar, out of the string's way. Left or right hand, left or right eye. The marked face looks to the child's right, so the grown-up stands there.
7. At 45 the weight hangs 103 mm in front of the eye, at 60 it is 77 mm, measured level to its middle.

**What holds what (model estimates, not bench-tested).** The string carries 27 g. A knock of 10 N on the top of a window block gives about 0.8 MPa at its foot. Nothing stands, so nothing tips.

## Print quantities per file
| file | qty |
|---|---|
| `out/gauge` | 1 |
| `out/weight` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/MS+5/`.

## After printing
Peel off loose strings and any first-layer lip, above all in both windows, round the back window and in the holes: nothing sharp may come near an eye. Run a dark pen along the 45 line and its number. Tie the weight on with 30 cm of string. Test fit: hold the gauge by its grip; the string swings freely past every number and touches nothing; pull the weight gently, both knots hold.

**One colour only?** Fine: the marks are cut 0.8 mm deep. The dark pen makes them easier to read outdoors.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile (`print/compatibility.md`); the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit. Both parts fit 180 × 180 mm in the orientation above.

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-476): no outside geometry and no outside number.

## Needs a human
- **Bench test:** find a treetop through the windows; does the string swing free with real household string; do the knots hold behind the 2.6 mm hole with 1 mm string; can the marks be read outdoors.
- **Test fit by a grown-up:** see "After printing".
