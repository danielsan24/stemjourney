# DY-1 Straw Rocket Range: print notes

The parametric source is `dy_1.py` (build123d). Every fit, wall and clearance is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file, print orientation); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the What-to-expect numbers in `oracle.json`, the named points for the figures (and every placement in the lane, from the launch line) in `features.json`, the parts in `parts.json`. The family prints from the print pack `dist/print/DY-1/` (written by `tools/print_pack.py`).

**Five printed parts, seven pieces:** top 10, top 45 and top 75 (each a cone that wedges into the bottle's mouth under a round head with a press socket for its straw at 10°, 45° or 75° above the ground), three identical straws, and the former. No words on any part: numbers, an arrow and a size letter only.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| top 10: cone into the bottle's mouth, straw socket at 10 deg, number 10 and arrow | 1 | `out/top_10` | 32 × 32 × 38.0 | PLA | cone tip down, head up (no supports) | 0.20 mm | stock (15 %) | 8.9 | 0.25 |
| top 45: cone into the bottle's mouth, straw socket at 45 deg, number 45 and arrow | 1 | `out/top_45` | 32 × 32 × 38.0 | PLA | cone tip down, head up (no supports) | 0.20 mm | stock (15 %) | 8.7 | 0.24 |
| top 75: cone into the bottle's mouth, straw socket at 75 deg, number 75 and arrow | 1 | `out/top_75` | 32 × 32 × 38.0 | PLA | cone tip down, head up (no supports) | 0.20 mm | stock (15 %) | 8.6 | 0.24 |
| straw: 7.0 x 4.0 x 90 mm tube, rounded tip | 3 | `out/straw` | 7 × 7 × 90.0 | PLA | standing, socket end down, tip up; 5 mm brim | 0.20 mm | stock (15 %) | 2.9 | 0.08 |
| former: 8.0 mm rod with a 20 mm knob | 1 | `out/former` | 20 × 20 × 129.8 | PLA | standing on the knob; 5 mm brim | 0.20 mm | stock (15 %) | 5.8 | 0.16 |
| top 10 L (L tops: only if a straw will not go in by hand) | 0 | `out/top_10_L` | 32 × 32 × 38.0 | PLA | cone tip down, head up | 0.20 mm | stock (15 %) | 8.9 | 0.25 |
| top 45 L (L tops: only if a straw will not go in by hand) | 0 | `out/top_45_L` | 32 × 32 × 38.0 | PLA | cone tip down, head up | 0.20 mm | stock (15 %) | 8.7 | 0.24 |
| top 75 L (L tops: only if a straw will not go in by hand) | 0 | `out/top_75_L` | 32 × 32 × 38.0 | PLA | cone tip down, head up | 0.20 mm | stock (15 %) | 8.6 | 0.24 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **40.7 g** (hard cap 90; design ≤ 72) | **1.28 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). No slicer is installed in the build environment (`QUESTIONS.md` Q-004). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. **Print tier: light** (0 points), about 40.7 g and 1.28 h on one plate. Stage 1's hand model was 39 g / 1.5 h. No shrink pass was needed.
- The L tops, if the test fit asks for one, add about 8.7 g and 0.25 h each (print only the top whose straw is tight).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft. Brim (5 mm) on the straws and the former only: they stand tall on a small foot (7 mm and 20 mm).
- **Overhangs:** none over 45°. The tops print as used, cone tip on the bed: the cone narrows 9.2° downward (an overhang of 9.2°), the head's underside is a 40° chamfer, the top edge a 45° chamfer facing up. The sockets of tops 10 and 45 are teardrops (flanks 40° from vertical, apex up); top 75's socket is 15° from vertical. The air channel ends in a 40° cone truncated at 1 mm (`DRILL_FLAT`, a 1 mm bridge). Every facet faces up.
- **Bridges:** only the 1 mm flat at the top of the air channel and the floors of the cut marks.
- **Size:** largest part the former, 20 × 20 × 129.8 mm; the tops 32 × 32 × 38. Inside the 170 mm envelope. Every part is ≥ 30 mm in its largest dimension (straw 90, former 130, tops 38), so no part is small; a snapped straw tip is a small piece and goes in the bin.
- **Walls:** p05 1.5 mm (straw: 7.0 outside, 4.0 inside; it carries only the 1-2 g rocket), 1.55-2.24 mm on the tops (load: the squeeze pressure at the mouth). No rule-23 deviation.

## Fits (rule 25)
Clearances are diametral. The ±0.15 mm columns apply the printer variation to the opening and, in the last column, also to the mating part.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| straw in its socket (M tops) | press (−0.05…+0.10) | `STRAW_OD` 7.0, `SOCKET_CLEAR` 0.05 (socket 7.05), `SOCKET_DEPTH` 15 | +0.05 | socket −0.15: −0.10 (tight: L tops); +0.15: +0.20 (loose: tape); socket −0.15 with straw +0.15: −0.25 | **L tops** (`L_DELTA` +0.15: socket 7.20); **tape**: one layer round the straw's end (+0.10) |
| straw in its socket (L tops) | press / location | socket 7.20 | +0.20 | −0.15: +0.05 (the press fit again); +0.15: +0.35 (tape) | tape round the straw's end |
| rocket on the straw | free (paper on printed) | `FORMER_D` 8.0 = straw + `ROCKET_CLEAR` 1.0 | +1.0 (the rocket's inside is the former's outside, plus the paper's slack) | worst (former −0.15, straw +0.15): +0.7 ≥ `ROCKET_MIN_CLEAR` 0.5 | roll a new rocket a little looser (help row "Rocket won't slide onto the straw") |
| cone in the bottle's mouth (bought object) | taper wedge, self-locking | `CONE_TIP_D` 17.5, `CONE_TOP_D` 24.0, `CONE_L` 20 (half-angle 9.2°; tan 9.2° = 0.16 < assumed friction 0.30) | PCO 1881 bore 21.74 (`fl_1.NECK_LIP_ID`): the lip meets the cone 6.95 mm below the head | mouth 18.0: lip 18.5 mm below the head, 1.5 mm from the tip; mouth 23.5: lip 1.5 mm below the head (≥ `HEAD_LIP_GAP` 1.0). Printer ±0.15 on the cone moves the lip 0.46 mm | push in with a twist; **tape**: one layer round the cone (help row "Air hisses at the top") |
| rocket stop | stop | the flat facet square to the straw round the socket (countersink 0.4) | the rocket's back end rests on the facet; the closed nose sits 10 mm past the straw's tip (open nose 25 mm) | – | – |
| straw stop | stop | the socket's bottom at `SOCKET_DEPTH` 15 | 75 mm of straw out of every top | – | – |

**Bought object:** the bottle's mouth. The project's bottle-neck standard is FL-1's PCO 1881 neck (`experiments/FL-1/cad/fl_1.py`, figures from BOSL2 `bottlecaps.scad`); `dy_1.py` imports its bore (21.74) and thread diameter (27.4: the 32 mm head covers it). **Judgement call:** a push-in taper, not FL-1's screw thread, because thin 500 ml water bottles (the best for a squeeze) often have other, lighter neck finishes that the PCO 1881 thread does not take; the taper takes any mouth from 18 to 23.5 mm (assumed band, not measured).

**Retention (brief §2.8).** The top is held by the taper's friction, the straw by its press fit; neither relies on gravity. Model estimate, not bench-tested: a 20 N push-and-twist (assumed) wedges the top so that it holds about 5.9 N against being pushed out (friction 0.3 assumed); a hard squeeze (5-15 kPa, from `model.py`'s energy note) pushes on the mouth with 1.9-5.6 N. At the hardest squeeze the margin is small: if a top pops, it rises along the bottle's axis (straight up), which is why the face stays behind the top and never above it; the help row "Air hisses at the top, or the top slips out" (tape round the cone) is the fix. **Undone by fingers:** pull a straw straight out; twist and pull a top while the other hand holds the bottle's neck. No snap fits.

## Assembly geometry (booklet steps; checked in `assembly_checks()`)
1. Push each straw into its top until it stops (15 mm in, 75 mm out).
2-6. Roll the 100 × 60 mm strip round the former's rod (120 mm free, ≥ 100), tape the join, slide it off, two tape fins.
7-8. The grown-up keeps the cap; push top 45 into the mouth with a twist, **arrow pointing down the lane** (the arrow on the head points the way the straw points).
9. The bottle's front touches the launch line (the zero).
10. Hold the bottle by its neck (not squeezing) and slide the rocket on until its back end stops on the facet.
Checked numerically: every fit at nominal and ±0.15 for M and L; the wedge line for mouths of 18, 21.74 and 23.5 mm; each socket open along its axis with solid all round; the air path open from the cone tip to under the straw's end; the straw's stop and the rocket's stop present on the exported solids; the posed straw, rocket (closed and open nose) and bottle neck without overlaps for every top.

**Raised loads (brief §2.8), model estimate, not bench-tested:** an empty 500 ml bottle (12 g assumed) with a top and straw (about 11.6 g) on its own tips over with a sideways push of about 0.02 N at the mouth (tops 10, 45, 75: 0.020, 0.021, 0.024 N; feet circle 25 mm, bottle 230 mm to the lip). So the bottle is never left standing with a rocket being loaded: one hand holds the neck while the other slides the rocket on, and both hands hold the bottle for the squeeze.

**Where the face stays (features.json `launcher_face_zone`):** behind the top (x < −48 mm from the launch line, the back of the head) and never above it. Every straw points forward and up, so the rocket's path stays in front of the launch line (the straw tips are 89, 65 and 25 mm ahead of the bottle's axis) for any backward lean below 80°, 45° and 15° (tops 10, 45, 75; `model.py` lean noise 3° sd).

## What to expect (from `oracle.json`, model estimate)
`oracle.json` runs `experiments/DY-1/model.py` (same seed and spread as `tools/expect.py`) with the CAD's straw tips: 75 mm of straw out of the socket entry, the PCO 1881 lip 6.95 mm under the head. From the launch line: top 45 about 2.85 to 6.84 m (nominal 4.55), top 10 1.75 to 3.84 m (2.53), top 75 1.33 to 3.31 m (2.18); top 45 ÷ top 75 = 2.08; an open nose drops 0.12 to 0.84 m from the line; the farthest landing in any simulated home 11.46 m (lane 12 m). The stage-1 planned numbers change by at most 0.02 m. Effect size modelled, not bench-tested.

## Print quantities per file
- `top_10`, `top_45`, `top_75`: ×1 each; `straw`: ×3; `former`: ×1 (one plate on a 220 mm bed: `dist/print/DY-1/bed_220mm/plate_1.3mf`).
- `top_10_L`, `top_45_L`, `top_75_L`: ×0; only the top whose straw will not go in by hand at the test fit (`dist/print/DY-1/bed_220mm/fit_variants.3mf`; single files in `dist/print/DY-1/single_parts/`).
- Print pack: `dist/print/DY-1/` — `bed_220mm/` 1 plate, `bed_180mm/` 1 plate, `single_parts/`, `HOW_TO_PRINT.md`.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, at 0.20 mm layers and the profile's default walls:
- Bambu Lab A1 (https://bambulab.com/en/a1/tech-specs): **Generic PLA @BBL A1**
- Bambu Lab P2S (https://bambulab.com/en/p2s/specs): **Generic PLA @BBL P2S**
- Prusa CORE One+ (https://www.prusa3d.com/product/prusa-core-one/): **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3 (https://store.creality.com/products/k3-multi-material-multicolor-3d-printer): **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini (https://bambulab.com/en/a1-mini/tech-specs): **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

Print as in the files: tops cone tip down, head up; straws and former standing, with a 5 mm brim (peel it off and smooth the straw's foot so it enters the socket). No supports.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini (https://bambulab.com/en/a1-mini/tech-specs): native fit. The longest part, the former (130 mm standing, 30 mm across with its brim), fits the full 180 × 180 × 180 mm; all seven pieces fit one plate: `dist/print/DY-1/bed_180mm/plate_1.3mf` and `fit_variants.3mf`. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-211: NASA JPL "Make a Straw Rocket" and Scholastic "Drinking-straw rockets" were read for understanding only): no geometry, text or images copied. Outside figures: the PCO 1881 bore (21.74 mm) and thread diameter (27.4 mm), imported from FL-1's neck standard, source BOSL2 `bottlecaps.scad` (Revar Desmera and BOSL2 contributors, BSD 2-Clause, https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad), already in NOTICE.md from FL-1.

## Needs a human
- **Slicer run:** slice `dist/print/DY-1/bed_220mm/plate_1.3mf` with the A1 stock profile and replace the model estimates (grams, hours) in `check_mesh.json`, the spec and the booklet.
- **The adult test fit (booklet p2, right after printing, so a reprint is done before session day, 3 min):** push each straw into its top by hand: it goes in to the stop and stays when the top is turned over. Won't go in: never force; print that top's L version. Loose: one layer of tape round the straw's end. Push each top into the empty bottle with a twist: lifting the bottle by the top holds it. Slips: one layer of tape round the cone; a wide-mouth bottle: use another 500 ml water bottle. Slide a rocket (rolled on the former) onto a straw: it slides on and stops on the flat round the straw.
- **Bench test of the mouth:** measure the bore of two or three 500 ml water bottles (assumed band 18-23.5 mm) and check that a top stays in under the hardest two-hand squeeze (model estimate: holds about 5.9 N against up to 5.6 N).
- **Bench test of the effect:** three tries per top from the launch line (`expected.md`): top 45's middle marker farthest; the open nose drops within about 1 m.
- **Bottle mass and steadiness:** weigh an empty bottle (12 g assumed) and check how easily it tips with a top in it.
