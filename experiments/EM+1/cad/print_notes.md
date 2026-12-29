# EM+1 How Far Does the Magnet Reach?: print notes

The parametric source is `em_plus_1.py` (build123d). Meshes are in `out/`, the preview in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the stand as it lies on the plate: on its back, open front up.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand | 1 | `out/stand` | 102 × 122 × 46.0 | PLA | its back on the bed, open front up | 0.20 mm | stock (15 %) | 58.0 | 1.63 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **58.0 g** (hard cap 90; design ≤ 72) | **1.78 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**58.7 g, 1.8 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`): one plate on a 220 mm bed, one on a 180 mm bed. Sliced, not made yet. The table above is the volume model, a rough check only.

## The wand
The magnet wand of EM-1 is used as it is. It is not in this print pack and not in its grams and hours. A family without it prints `wand` alone from `dist/print/EM-1/single_parts/` (12.1 g, model estimate) with a pause at 6.2 mm, and seals one disc magnet of 25 × 5 mm in it (`experiments/EM-1/cad/print_notes.md`). `em_plus_1.py` imports `experiments/EM-1/cad/em_1.py` and poses the real wand in every check.

## Mesh checks (`check_mesh.json`)
- The stand passes: closed mesh, one body, no overhang over 45°. Everything stands straight up from the bed; the ridge of the drawer grows at 45°.
- Bridges: the face of the scale spans 19.9 mm over the hollow post behind it. The string hole is a 4 mm round hole lying on its side.
- Walls: columns, stops and the drawer's floor 2.0 mm, base and feet 2.4 mm, drawer roof 1.6 mm. Behind the cut marks of the scale 1.8 mm remain. The lowest measured values lie inside the loops of the cut numbers, on solid plastic.
- `"sliced": false` in `check_mesh.json` and in `out/bed_180mm/plates.json` belongs to the volume model and the plate layout. The slicer run is `make slice EP=EM+1`.

## Fits
| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| wand head between the left stop and the back stop | free | `PLAY` | 0.40 mm on each side | 0.25 / 0.55 | none needed: gravity and the ridge hold it |
| wand handle in front of the shoulder block | free | `PLAY`, `SHOULDER_X` | 0.40 mm behind the handle | 0.25 / 0.55 | none needed |
| wand lifted over the ridge into the drawer | free | `OVER`, `RIDGE` | 0.60 mm over the lifted wand | 0.45 / 0.75 | too loose: a strip of tape on the drawer's roof, inside |
| string in the base | loose | `HOLE_D` | 4.0 mm hole | 3.85 / 4.15 | none needed |

Nothing is pressed, clipped, glued or screwed, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

## Geometry for the card (checked in `assembly_checks()`)
1. The wand lies flat, three dots down, handle to the right. It goes in from the front, lifted over a ridge 1.2 mm high, and comes out the same way. Out of the drawer it must climb the ridge: about 0.6 N to the front.
2. The third dot shows from below beside the stand, 5.0 mm clear of the column.
3. From the magnet's face to the stand's underside: 1.0 mm of wand and 2.0 mm of floor. The scale has its 0 at the underside, a line every 5 mm to 50, numbers every 10.
4. The clip hangs 11 mm in front of the scale. An eye 30 mm too high at 40 cm misreads by about 0.8 mm.
5. The string runs straight down through the hole under the magnet, under the raised base (4 mm) and out to the front.
6. Room under the drawer: 100 mm. In 4000 simulated homes a single clip ends at least 36 mm above the base, two hooked clips at least 7 mm.
7. Raised load: the wand with its magnet, about 31 g, about 108 mm above the table. Not taped down, the stand tips with about 0.17 N to the back or 0.21 N to the front at its top (model estimate, not bench-tested). So both feet are taped to the table.
8. Pulling the clip off the underside takes about 0.4 N; the untaped stand would slide at about 0.3 N. The tape and a hand on the foot hold it.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also inside the string hole.
2. **Test fit:** wand with its three dots down, handle to the right, over the ridge into the drawer. Tip the stand forward a little: the wand stays in.
3. Lines hard to see? Go over them with a marker or a pencil.
4. **The day before:** tie the clip to the string, lead the string through the hole, fold a tape flag round its end, and try steps 3 to 6 once.

## Print quantities per file
| file | print | when |
|---|---|---|
| `stand` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Yes.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-333): no geometry, text or images copied. No outside numbers in the CAD.

## Needs a human
- Print the stand and do the test fit with a real wand. Does the 19.9 mm bridge behind the scale come out flat enough for the lines to read well?
- Bench run: how far does the clip float (model: 22 to 28 mm in 9 of 10 homes)? How far apart are three tries?
- Slide paper, card and foil in at 15 mm (model: the pull is 4 to 8 times the weight).
- Hook on a second clip (model: about 4 mm less).
- Does stiff string hold the clip up by itself? Sewing thread is the safe choice.
- Nothing here has been made or bench-run yet; all numbers are model estimates.
