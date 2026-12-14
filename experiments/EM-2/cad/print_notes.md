# EM-2 print notes (stage 2A, build run 8, s2a-r8-EM-2)

## Parts

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| bowl (Ø 123 body, Ø 138 rim rose, fill ring) | 1 | `out/bowl` | 138 × 138 × 22.9 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 49.9 | 1.50 |
| float A (open dish Ø 66, clip channel 58 mm, arrow, dot, letter A) | 1 | `out/float_a` | 66 × 66 × 6.0 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 7.4 | 0.31 |
| float B (open dish Ø 66, clip channel 58 mm, arrow, dot, letter B) | 1 | `out/float_b` | 66 × 66 × 6.0 | PLA | floor on the bed, open side up | 0.20 mm | stock (15 %) | 7.4 | 0.31 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **64.2 g** (hard cap 90; design ≤ 72) | **1.95 h** (hard cap 5; design ≤ 3.6) |

How the hours add up (one total everywhere, 1.95 h): the per-part hours above are `cad/check_mesh.json` (volume model at 20 % infill, each with a 0.1 h start: 1.50 + 0.31 + 0.31 = 2.12 h if printed as three jobs); the episode total is the stock-settings estimate for one plate (15 % infill, one start: 1.80 h) + 0.15 h per plate = 1.95 h (`check_mesh.json` summary, `tools/cad_check.py`).

Print settings: wall loops 2, top shell layers 5, bottom shell layers 3, sparse infill 15 % (stock). The 1.2 mm floors (6 layers) are solid with these settings (3 bottom + 5 top shell layers overlap), and a 1.4 mm wall is 2 loops a side (4 × 0.42 mm): bowl and floats are solid plastic where water touches them.

Reused, not printed here: the **wand** from EM-1 (`experiments/EM-1/cad/out/wand`, print pack `dist/print/EM-1/`). If the family has no wand, print it from EM-1 with its magnet pause (EM-1 print notes).

## Estimates
Every gram and hour here is a model estimate (`tools/check_mesh.py` volume model, no slicer); nothing was printed or bench-tested in this run. Light tier with 10 % headroom under 72 g (64.2 g ≤ 64.8 g).
Shrink pass (model estimates, before the first export was kept): 73.8 g (bowl Ø 120 inside with a 2.0 mm wall, Ø 144 flange, 250 ml at 22 mm, raised rose) → cut rose, 1.6 mm wall, Ø 140 flange (70.2 g) → water 200 ml (17.7 mm deep, wall 4.4 mm lower), 1.4 mm wall, Ø 138 flange (64.7 g; 64.2 g with the stock settings line). No mark or load path moved into thin material.

## Mesh checks
See `check_mesh.json`: every part passes. Rule-23 deviation, `--minwall bowl=0.9,float_a=1.0`: the 5th-percentile thin spots are the lands between the strokes of the letters N E S W (cut 0.6 mm into a flange 2.0 mm thick over a solid 45° cone) and the apex of the raised letter A on float A; they are marks, not walls. Every structural wall is ≥ 1.2 mm (bowl wall 1.4, floors 1.2, float wall 1.4). The flange sits on a 45° cone (no support); the fill ring has a 45° underside.

## Fits

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| clip channel width | free + bought object | CHANNEL_W = 12.0 + 0.50 | 12.5 mm for clips 7–12 mm wide | 12.35 / 12.65: the widest clip lies in at both | the tape strip (holds any clip width in the range) |
| clip channel length | free + bought object | CHANNEL_L = 55 + 3.0 | 58.0 mm between the end stops for clips 30–55 mm | 57.85 / 58.15 | the tape strip; a short clip is centred by eye |
| float in the bowl | free / rotating | FLOAT_GAP_MIN 20 | Ø 66 float in a Ø 120 bowl: 27 mm all round | 26.85 / 27.15 | fill to the ring; lift the float back to the middle |
| rail height over the clip | location (no fit) | RAIL_H 1.6 ≥ CLIP_T_MAX 1.4 | a coated clip stays inside the rails | holds at both | none |

No fit variants (contract `variants: []`): nothing printed fits into anything printed.

Fit gauge (A5.2): the clip channel uses the free fit class (+0.35 to +0.50 mm, here +0.50 over the widest clip) of the Week 1 fit-gauge coupon (`print/fit_coupon/print_notes.md`), checked at ±0.15 mm printer tolerance (table above: 12.35 / 12.65 mm, the widest clip lies in at both). No S / M / L variants: the clip is a loose bought object held by tape, so the in-between case is the tape strip.

## Assembly geometry
1. Bowl on a tray, water to the top of the fill ring: 200 ml, 17.7 mm deep (model: π × 60² × 17.7).
2. The grown-up lays one whole clip (30–55 mm) in float A's channel, along the arrow, and tapes it with one 6 cm strip across the rails; float B the same, with a clip of the same size.
3. Stroking: the wand rides on float A's rim and slides from the end without the dot to the dot end, then lifts high; the magnet face is 5.0 mm above the clip (rim 6.0 − floor 1.2 − wire 0.8 + skin 1.0).
4. Float on the water: draft 2.4–2.7 mm with a 0.4–1.6 g clip and tape, rim 3.3 mm above the water; 27 mm from the bowl wall all round.
5. Reading: look straight down over the dot (cut into the top of the dot-end block, on the clip axis) and read the rim tick beside it; ticks every 10°, N = 0°, wider ticks at N E S W.
6. Raised loads: none. Retention: the clip is boxed by two rails and two end stops (1.6 mm high) and held by tape; the tape peels off by hand.

## Print quantities per file
| file | qty |
|---|---|
| `out/bowl` | 1 |
| `out/float_a` | 1 |
| `out/float_b` | 1 |

One plate on a 220 mm bed; two on the A1 mini (A1 mini: native fit). Print pack: `dist/print/EM-2/`.

## Printer compatibility
Stock profiles from `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M".

## Licence
Redesign from concept (CAND-323, spec §17); no outside geometry and no outside numbers in the CAD. The wand is EM-1's own design.

## Needs a human
- **Slicer run:** slice the plate and record grams and hours (all figures here are model estimates).
- **Bench test:** fill the bowl to the ring and leave it 5 minutes on paper (as the page 2 test fit) (no drips); tape a 55 mm and a 30 mm clip into the floats and check they float flat; the 2-minute test fit: a clip lies between the end stops, the tape holds it.
