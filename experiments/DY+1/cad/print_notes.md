# DY+1 Two Paths to the Target: print notes

The parametric source is `dy_plus_1.py` (build123d). It builds on the station 19 source, `../../DY-1/cad/dy_1.py`, and reads every fit from there. Meshes are in `out/` (`.stl` and `.3mf`, mm), previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Nothing here has been printed.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| launcher: holes 30, 60, 80 (7.4 mm bore, 30 mm long), numbers and arrow cut in the foot | 1 | `out/launcher` | 75 × 90 × 131.1 | PLA | foot on the bed, holes up | 0.20 mm | stock (15 %) | 46.6 | 1.31 |
| former: rod 7.5 mm, 110 mm above a 30 mm knob | 1 | `out/former` | 30 × 30 × 122.0 | PLA | knob on the bed, rod up | 0.20 mm | stock (15 %) | 7.5 | 0.21 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **54.1 g** (hard cap 90; design ≤ 72) | **1.67 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (`release/slicer.json`, sliced, not printed): 53.2 g, 2.67 h, one plate. The card says: about 53 g, about 2.7 h.
- The table is a **model estimate** (`tools/check_mesh.py`), too short in time: thin, tall parts print slowly. Light tier; no shrink pass needed.
- **Slicer settings:** the stock 0.20 mm PLA profile for both parts. No brim, no supports, so there is no entry in `print/settings.yaml`.

## Mesh checks (`check_mesh.json`)
- Watertight, one body each, no bridge, no floating region. The hole bodies are rhombus prisms (faces 52° from flat); hole 30 has a drop-shaped roof (50°), the round roofs of holes 60 and 80 are as steep as the holes. Every back face looks at most 40° downwards.
- Walls: 1.6 mm round every bore, webs and cross wall 2.4 mm, foot 3.0 mm (2.2 mm under the marks). The lowest readings (0.09 mm at least, 0.55 mm at the first percentile) are the sharp edges of slanted faces and cut marks, not walls.
- Former: a knob of 30 mm stands without a brim. Both parts are longer than 30 mm.

## Fits (rule 25)
| fit | class | parameters (in `dy_1.py`) | nominal | at −0.15 | at +0.15 | adjustable feature |
|---|---|---|---|---|---|---|
| straw in its hole | bought object in a bore | `HOLE_D` 7.4; straw 5 to 7 (`STRAW_MIN`, `STRAW_MAX`) | 0.4 to 2.4 clear | 0.25 to 2.25 | 0.55 to 2.55 | tape round a thin straw; a fat straw is swapped |
| rocket over the straw | free | `FORMER_D` 7.5 over a straw of at most 7.0 | 0.5 and the paper's slack | 0.35 | 0.65 | roll the tube looser or tighter |
| angle of the straw | length of the hole | `HOLE_L` 30 | play 4.6° (5 mm straw), 2.7° (6 mm), 0.8° (7 mm) | | | tape round a thin straw |

If you have the Week 1 fit-gauge coupon (`print/fit_coupon/`), try your straw in its straw ladder first: a straw that does not go into the 7.5 mm hole is too fat for this launcher.

No S/M/L variant: what varies is the bought straw, and tape takes that up. The station 19 former (same rod) works here too.

## Assembly geometry (checked in `assembly_checks()`)
1. The foot's front edge touches the launch line, the arrow points down the lane. Seen from behind, left to right: 30, 60, 80, 30 mm apart. The number stands in the foot behind its hole, read from behind.
2. The back end of every hole is 40 mm behind the line and 100 mm above the ground. The straw's tip is 100 mm in front of the hole: (73, 165), (25, 213) and (−17, 228) mm for holes 30, 60, 80 (in front of the line, above the ground).
3. A 7 mm straw goes through each hole from behind, up to the bend, and touches nothing. Its short end runs back clear of the launcher. A rocket with 12 mm fins clears all three hole bodies.
4. **Tipping (model estimate, not bench-tested):** a push of 0.15 N forward or 0.19 N sideways at the holes tips the empty launcher. One hand holds the foot when a straw goes in and at every puff.

## Print quantities per file
| file | qty |
|---|---|
| `out/launcher` | 1 |
| `out/former` | 1 |

One plate on a 220 mm bed, one on a 180 mm bed. Print pack: `dist/print/DY+1/`.

## After printing
Peel off strings and any sharp first-layer lip with fingers only. The inside of each hole must be smooth. Then the test fit: a bent straw into each hole from behind; a paper tube, rolled on the former, over the straw.

**The former's thin rod (7.5 mm, 110 mm high) wobbles or comes loose while printing?** Print the former again with the slicer's 5 mm brim on it. It still fits the 180 mm plate. Peel the brim off with fingers only.

**One colour only?** Fine: numbers and arrow are cut 0.8 mm deep.

## Printer compatibility
Stock profiles as named in `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers. Sliced without a warning on the Bambu Lab A1, P2S and A1 mini profiles (`tools/slice_check.py`); not printed. The CORE One+ and the K3 are compatible by bed size and stock profile; the parts were not sliced for them.
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4**
- Creality K3: **Generic PLA @Creality K3**
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with process `0.20mm Standard @BBL A1M`

A1 mini: native fit (tallest part 131 mm).

## Licence
Original design, Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-107, a title only): no outside geometry and no outside number.

## Needs a human
- **Bench test:** nine puffs of one child. Do holes 30 and 60 land as near each other as the model says? How evenly does a child blow? Does the rocket come down soft and flat from holes 60 and 80?
- **Fit:** bendy straws of 5, 6 and 7 mm in each hole; does the bend sit just behind the hole at 80?
- **Print:** the hole bodies without supports; the former without a brim.
- **One-puff check by the grown-up**, the day before (contract `one_puff_check`): the 1 m limit is modelled.
