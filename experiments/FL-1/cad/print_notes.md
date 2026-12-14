# FL-1 A Tornado in a Bottle: print notes

The parametric source is `fl_1.py` (build123d). Every fit dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file); previews in `out/preview/`. Validation is in `check_mesh.json` (written by `tools/cad_check.py`); the expected times are in `oracle.json`, the named points for the figures in `features.json`, the parts in `parts.json`. The family prints from the print pack `dist/print/FL-1/` (written by `tools/print_pack.py`).

**One part:** the connector, a short tube with an internal bottle thread at each end and a middle wall with one 10 mm hole (`HOLE_D`). Each end screws onto the neck of a common 28 mm fizzy-drink bottle (PCO 1881 finish, an object we do not print). Outside: 12 smooth grip lobes and a debossed size letter (M; S or L on the variants). No words on the part.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| connector M (default): double internal thread for the 28 mm PCO 1881 bottle neck, 10 mm hole in the middle wall | 1 | `out/connector_M` | 36 × 36 × 40.5 | PLA | upright, letter foot down (no supports) | 0.20 mm | stock (15 %) | 12.7 | 0.36 |
| connector S (tighter thread: only if a neck still drips after one more turn of tape) | 0 | `out/connector_S` | 36 × 36 × 40.3 | PLA | upright, letter foot down (no supports) | 0.20 mm | stock (15 %) | 12.7 | 0.36 |
| connector L (looser thread: only if the connector will not screw on) | 0 | `out/connector_L` | 36 × 36 × 40.8 | PLA | upright, letter foot down (no supports) | 0.20 mm | stock (15 %) | 12.7 | 0.36 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **12.7 g** (hard cap 90; design ≤ 72) | **0.51 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` and `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate). No slicer is installed in the build environment (`QUESTIONS.md` Q-004). Caps from `check_mesh.json`: design target 72 g / 3.6 h, hard cap 90 g / 5 h. This episode uses about a fifth of the target, so there was no shrink pass.
- Per-part hours leave out the 0.1 h single-part overhead that `check_mesh.json` adds to each part. An S or L connector, if the test fit asks for one, adds about the same again (one more short print).

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim.
- **Overhangs:** every down-facing surface is at most 40° from vertical: the thread ridges' lower flank (`FLANK_LOW_DEG` 40), the middle wall's lower cone (`CONE_DEG` 40), the mouth lead-in and the bottom outer chamfer. The check reports no overhang island.
- **Bridges:** the middle wall's underside is a 40° cone, not a flat ceiling, so there is no bridge over the 28 mm bore (stage-1 risk). The only flat down-facing face is the top of the debossed letter on the L variant (1.7 mm). M and S have none.
- **Size:** 36 × 36 × 40.5 mm (M); S 40.3 mm and L 40.8 mm tall (the cone starts at each variant's own bore). Inside the 170 mm envelope; ≥ 30 mm in every direction, so not a small part.
- **Walls:** ≥ 2.0 mm of wall under the thread groove at the lobe valleys at the worst tolerance (asserted, `MIN_WALL`); p05 2.7–2.8 mm. The middle wall is 2 mm thick at the hole and thicker outwards (the cones). The sub-1.2 mm minima in the ray sample are grazing rays at the thread ridges' crests, not walls. No rule-23 deviation.

## Fits (rule 25)
Clearances are diametral. The ±0.15 mm columns apply the printer variation to the printed bore and ridges (the ridges also fatten axially). The bottle neck is a bought object: +0.15 mm compensation (`BOUGHT_COMP`) on top of each variant's clearance.

**Which neck.** The connector fits the **PCO 1881** neck: the common 28 mm fizzy-drink and water bottle neck since about 2010, single-start right-hand thread, pitch 2.7 mm, about 650° of thread, thread outside about 27.4 mm, thread root 24.2 mm. These figures are the nominal ones of the BOSL2 library (`bottlecaps.scad`, `pco1881_neck`; BSD 2-Clause; see Licence); they were **not** read from the ISBT drawing and no neck was measured here (Needs a human). The neck tolerance band used by every fit check (`NECK_SMALL_T` = 27.15 mm, `NECK_LARGE_T` = 27.5 mm, i.e. −0.25 / +0.10 on the thread outside) is **assumed, not measured**: no source is cited for it (Needs a human: measure two necks). The older, taller **PCO 1810** neck (pitch 3.18 mm, thread outside 27.43 mm) is **not** fitted: `assembly_checks()` shows it binds within its thread. Both bottles must have the same neck; the booklet's fix box sends a connector that will not screw on to "check both bottles have the same neck" first.

S and L are adjustment steps outside the free class: M (+0.50 + 0.15 = +0.65) is the in-class nominal; S (+0.45 total) is tighter and L (+0.70 + 0.15 = +0.85) looser than the class, on purpose. S is outside rule 25's classes by design (below the +0.35/+0.50 free class once the compensation is counted): it is an adjustment step for a printer that prints bores large, not a nominal fit (judge A r2 #53).

| joint | class | parameter(s) | nominal (M) | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| connector thread on the PCO 1881 bottle neck (both ends) | free (+0.35…+0.50) + 0.15 bought-object compensation | `NECK_T`, `NECK_E`, `NECK_PITCH`, `THREAD_CLEAR`, `BOUGHT_COMP`, `RIDGE_H` 0.9, `RIDGE_CREST` 0.3, `FLANK_LOW_DEG` 40, `FLANK_UP_DEG` 75 | groove 28.05 on a 27.4 thread = +0.65; ridge crests 26.25 over a 24.2 root = +2.05; axial play 0.64 mm; ridge engagement 0.58 mm (radial) | screws on at every corner for M and L (smallest and largest neck, 27.15 and 27.5; axial play ≥ 0.37 / engagement ≥ 0.28 mm); S at a nominal printer (play 0.49), tight with a fat print and the largest neck (play 0.24) | **S / M / L** = clearance +0.30 / +0.50 / +0.70 (grooves 27.85 / 28.05 / 28.25), 0.2 mm apart because bottle brands vary more than the 0.15 machine step: S if a neck still drips after one more turn of tape, L if it will not screw on. **Tape wrap** (two turns of stretchy plastic electrical (PVC) tape round the bottle's thread, clockwise, pulled tight; not paper tape) is the seal and the fine adjustment |
| bottle stop (both ends) | stop, not a fit | `HALF_L` 8.5, `CONE_DEG` 40, `NECK_THREAD_TOP` 1.7, `NECK_FREE_L` 11.2 | the bottle screws in until the top of its thread meets the cone: lip 10.6 mm in from the mouth, 0.21 mm short of the cone; the connector's end stays 0.6 mm above the neck's tamper-band bead | lip 0.06–0.27 mm short of the cone over the neck range; the end stays ≥ 0.34 mm above the bead (L, smallest neck); never stopped by the bead (asserted) | the tape wrap seals; a drip is fixed by unscrewing, drying the thread and wrapping 2 new turns pulled tight, then the S connector. The lip cannot seat on the cone first: that needs a wall ≥ 43.3° from the axis over the 1.7 mm between the thread top and the lip, steeper than the 42° print limit (`lip_seat_check()`, judge K r1 #7) |
| mouth lead-in | first-layer chamfer + lead-in | `LEAD_IN` 0.8 radial at 40° | 0.95 mm tall at each mouth | – | finds the thread start; keeps the elephant's foot out of the bore |
| middle-wall hole (not a fit: it sets the flow) | – | `HOLE_D` 10.0, `HOLE_L` 2.0 | 10 mm, 2 mm long between the two cones | ±0.15 changes the hole area by about 3 %, inside the model's spread | `HOLE_D` stays a named parameter: if the bench test finds no-swirl glugging too fast to tell apart, it is the lever (`expected.md`) |

**Tape check (B r1 #24, K r1 #7/#8; model, not bench-tested).** The seal is designed with stretchy plastic electrical (PVC insulating) tape, about 0.13–0.18 mm thick: two turns pulled tight add about 0.25–0.3 mm on the radius, close to M's 0.325 mm radial gap at the thread crest, so the wrap is squeezed into a seal. On S (0.225 mm) the same wrap may be too tight to screw on: then use one turn. The booklet says so on page 2 (Test fit) and page 8 (Drips?): "On connector S, wrap one turn of tape if two turns will not screw on" (judge K r2 #3). Paper tape soaks and fails; plumber's PTFE tape (about 0.08 mm) is thinner and not a household item. Not bench-tested (Needs a human: seal bench test).

**Your Week 1 coupon (A r1 #30).** The Week 1 fit-gauge coupon (`print/fit_coupon/print_notes.md`) does not test a bottle neck, but if your free-fit holes came out one step smaller than the marble / straw / syringe nominal, your printer prints bores tight: try connector L first if M will not screw on; if one step larger, expect to need S.

No snap fits. The connector screws on and off by hand (anticlockwise, looking into the mouth, to undo). About 1.6 of the bottle's 1.8 thread turns are engaged (asserted ≥ 1.2 over the neck range).

## Assembly geometry (booklet p6; checked in `assembly_checks()`)
1. Pour about 1 litre into bottle 1.
2. Wrap two turns of tape round bottle 1's thread, clockwise (looking down at the neck), stretched as it goes on; the top edge starts just below the rim and never folds over it into the opening (judge K r3 #1; the 19 mm band also covers the tamper bead, outside the connector, which stops 0.6 mm above the bead).
3. Screw the connector onto bottle 1, either end, until it stops (the bottle's thread meets the cone inside).
4. Wrap tape round the empty bottle 2's thread, the same way (top edge just below the rim).
5. Screw bottle 2, upside down, into the other end of the connector until it stops.
Checked numerically: every thread pair at nominal and ±0.15 over the neck range; the stop (thread on the cone, never the end on the tamper bead); the wall behind the thread; the hole open on the exported solid (10 mm) with solid round it; both bores open; the thread ridges present on the exported solid; the 1810 neck binds; mass sanity against `check_mesh.json`.

## What to expect (from `oracle.json`, model estimate)
`oracle.json` runs `experiments/FL-1/model.py` as `tools/expect.py` does (seed 20261126, 2000 runs) with the hole from `fl_1.HOLE_D` (10.0 mm, as planned, so the stage-1 numbers stand): with a swirl about 13.7 to 25.3 s (5th–95th percentile), without a swirl from about 34.5 s (95th percentile 110.6 s, and it may stop). `h_end_m` is kept from `model.py`: it is mostly the bottle's shoulder and neck, which the CAD does not define; the connector's own lip-to-hole length is 8.7 mm. Effect size modelled, not bench-tested.

## Print quantities per file
- `connector_M` ×1: always.
- `connector_S` ×0, `connector_L` ×0: only if the test fit asks for one (`dist/print/FL-1/bed_220mm/fit_variants.3mf` holds both).
- Print pack: `dist/print/FL-1/` — `bed_220mm/` 1 plate, `bed_180mm/` 1 plate, `single_parts/`, `HOW_TO_PRINT.md`.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, at 0.20 mm layers and the profile's default walls:
- Bambu Lab A1 (https://bambulab.com/en/a1/tech-specs): **Generic PLA @BBL A1**
- Bambu Lab P2S (https://bambulab.com/en/p2s/specs): **Generic PLA @BBL P2S**
- Prusa CORE One+ (https://www.prusa3d.com/product/prusa-core-one/): **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3 (https://store.creality.com/products/k3-multi-material-multicolor-3d-printer): **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini (https://bambulab.com/en/a1-mini/tech-specs): **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

Print upright, the end below the letter's foot on the bed (as in the files): the ridges' 40° flank must face down. Do not lay it on its side. No supports, no brim.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini (https://bambulab.com/en/a1-mini/tech-specs): native fit. The connector (36 × 36 × 41 mm) fits the A1 mini's full 180 × 180 × 180 mm printable area with 72 mm to spare; `out/bed_180mm/plate_1.3mf` (and `variants.3mf` for S / L); the family's print pack names them `dist/print/FL-1/bed_180mm/plate_1.3mf` and `fit_variants.3mf` (the name the booklet uses). Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-031): no geometry, text or images were taken from any published tornado tube. The connector geometry itself (bore, ridges, cones, hole, grip) is original.

**Neck figures and thread profile: BOSL2.** The PCO 1881 / PCO 1810 nominal neck figures (thread_od 27.4 / 27.43 mm, pitch 2.70 / 3.18 mm, neck_d 26.19 mm and the other `pco1881_neck` figures in `fl_1.py`) and the trapezoid thread-profile formula are adapted from BOSL2, `bottlecaps.scad` (`pco1881_neck`, `pco1810_neck`), by Revar Desmera and BOSL2 contributors, Copyright (c) 2017-2019 Revar Desmera, under the **BSD 2-Clause** licence, https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad (master branch, read 2026-11-27). No code was copied; our own code builds the thread in build123d. The attribution is in `fl_1.py`'s docstring, the NOTICE.md attribution table and `research/url_ledger.csv` (LICENSE and bottlecaps.scad rows).

## Needs a human
- **Slicer run:** slice `dist/print/FL-1/bed_220mm/plate_1.3mf` with the A1 stock profile and replace the model estimates (grams, hours) in `check_mesh.json`, the spec and the booklet.
- **Measure one neck:** calipers on two different 1.5–2 L fizzy-drink bottles: thread outside (expected about 27.4 mm), pitch (2.7 mm: count the ridges over 10.8 mm = 4), lip to the tamper-band bead (expected about 11.2 mm). If the thread is not PCO 1881, the fit table changes.
- **Bench test of the fit and the seal (K r1 #7, B r1 #24):** screw connector M onto two bottles with two turns of stretchy plastic electrical tape pulled tight on each thread; no drip after flipping three times and a full no-swirl try. Record the tape brand and thickness, whether M screwed on, and whether S still screws on with the wrap (one turn if not). If loose or tight, try S / L and record which bottle brand needed which.
- **The 2-minute adult test fit (booklet p2, right after printing, so a reprint is done before session day):** screw connector M onto an empty bottle; then join both bottles with a little water and flip once over the sink. Drips after one more turn of tape: print connector S. Will not screw on (both bottles have the same neck): print connector L.
- **Tethered cap (K r4 #5):** test-fit connector M on a neck whose tethered-cap ring and strip are left on, and on one where a grown-up has removed them flush with the neck ring; record whether the strip stops the connector screwing down or breaks the tape seal. The booklet tells the grown-up to remove a tethered cap flush (p2) and checks for a strip first (p8 Won't screw on?).
- **Bench test of the effect:** time three tries each way with 1 litre (`expected.md`); in particular whether no-swirl glugging is ever as fast as 30 mL/s with this hole (the open risk; `HOLE_D` is the lever).
- **Load:** the design load is 1 kg (1 litre of water hanging from the thread, spec 8 and `MIN_WALL`). Bench test at twice that, 2 kg (a full 2 L bottle), for a minute over the sink: the thread must not slip. Run it on connector L as well as M (A r1 #64: L has the smallest thread engagement, about 0.28 mm radial at the worst corner).
