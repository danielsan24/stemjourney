# FL-2 Float, Sink or Hover?: print notes

The parametric source is `fl_2.py` (build123d). Every fit, wall and mark dimension is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, one object per file), previews in `out/preview/`, validation in `check_mesh.json` (`tools/cad_check.py`). Machine-readable outputs for the booklet: `parts.json`, `features.json` (named points for the figures), `oracle.json` (every number the adult is told to expect).

**Water-tight parts: tube and caps at 100 % infill, 5 walls; apply to the whole plate** (fx-FL-2-2, judge A r2): in the slicer set, for the whole plate, **wall loops 5, sparse infill 100 %, top and bottom shell layers ≥ 10, seam Back** (Bambu Studio and Creality Print "Back", PrusaSlicer "Rear"). The pods and lids are already near-solid (1.2 mm walls), so the whole-plate setting costs them well under 1 g. The plate files carry no per-object settings: set these four values before slicing. In the table below the *infill* column is written by the shared `tools/notes_table.py` and says "stock (15 %)" for every part: for the **tube, cap M, cap S and cap L read "100 %, shells ≥ 10"**; their grams and hours are under *Estimates* (the table's per-part figures are the stock-infill model).

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tube (closed bottom, cut ml scale 140-180, inner pad behind the scale) | 1 | `out/tube` | 46 × 46 × 75.0 | PLA | standing on its floor, open end up; 5 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 26.3 | 0.74 |
| cap M (bore 46.45, default) | 1 | `out/cap_M` | 50 × 50 × 40.0 | PLA | standing on its closed top; 5 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 17.2 | 0.48 |
| cap S (bore 46.35: only if the M cap slides down by itself) | 0 | `out/cap_S` | 50 × 50 × 40.0 | PLA | standing on its closed top; 5 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 17.3 | 0.48 |
| cap L (bore 46.55: only if the M cap will not slide on) | 0 | `out/cap_L` | 50 × 50 × 40.0 | PLA | standing on its closed top; 5 wall loops, 100 % infill | 0.20 mm | stock (15 %) | 17.2 | 0.48 |
| pod 1 (coin holder, 1 cut into the bottom) | 1 | `out/pod_1` | 36 × 36 × 28.0 | PLA | standing on its bottom, open end up | 0.20 mm | stock (15 %) | 6.5 | 0.18 |
| pod 2 (coin holder, 2 cut into the bottom) | 1 | `out/pod_2` | 36 × 36 × 28.0 | PLA | standing on its bottom, open end up | 0.20 mm | stock (15 %) | 6.5 | 0.18 |
| lid (plug glued into a pod) | 2 | `out/lid` | 36 × 36 × 4.0 | PLA | flange down, plug up | 0.20 mm | stock (15 %) | 2.5 | 0.07 |
| **episode total** (1 plates, +0.15 h each) | | | | | | | | **61.5 g** (hard cap 90; design ≤ 72) | **1.87 h** (hard cap 5; design ≤ 3.6) |

**Read with the table (fx-FL-2-1, fx-FL-2-2, judges A and K):** the infill column, the "plates" wording and the grams and hours in the table are written by the shared `tools/notes_table.py` from `check_mesh.json`, the stock-infill model (61.5 g, 1.87 h). The tube and caps are printed solid (block above), so **the episode estimate is 68.0 g and 2.05 h** (*Estimates* below, `oracle.json` `printed_g_estimate`, `printed_h_estimate`). The episode fits on **1 plate**.

## Estimates
- **Model estimate, no slicer** (`QUESTIONS.md` Q-004): the volume model of `tools/check_mesh.py` / `tools/cad_check.py` (0.85 mm solid skin over the whole surface, 20 % infill, 8 mm³/s, plus 0.15 h per plate) gives 61.5 g and 1.87 h at stock infill. The tube and caps are printed at **100 % infill**, so they are estimated solid: mesh volume × 1.24 g/cm³ (`fl_2.py` `part_grams()`): **tube 30.1 g, cap M 19.8 g** (cap S 20.2 g, cap L 19.5 g), pods 6.5 g each and lids 2.5 g each as in `check_mesh.json`. **Episode: 68.0 g, 2.05 h** (tube 0.84 h and cap M 0.56 h at 8 mm³/s, pods 0.18 h and lids 0.07 h each, 0.15 h plate; `oracle.json` `printed_g_estimate`, `printed_h_estimate`). Design target 72 g / 3.6 h; hard cap 90 g / 5 h.
- **One plate** on a bed of 220 × 220 mm or more holds every part of the episode. The S and L caps are test prints only if the M cap does not fit (about 20 g, 0.6 h each, solid, model estimate).
- **Coins (not printed):** the adult adds coins until the whole tube weighs the target (`oracle.json` `mass_total`, 160 g). With the printed parts at the model's 68.0 g (tube and cap solid) and about 1.5 g of tape, that is about 91 g of coins, about 45 g per pod (`oracle.json` `coins_g_total`, `coins_g_per_pod`). The adult aims for 157 to 163 g on the scale (`coins_g_window`); pods full but the tube still under 157 g: heavier coins (1 or 2 euro) or steel washers. The real figure depends on the printed grams, which only the kitchen scale knows; the adult weighs, the estimate only says the pods have room.

## Water-tightness (sealed parts: tube and cap)
Printed PLA is not water-tight by default: water can creep between perimeters and through sparse infill. The tube and every cap are printed so that each wall is solid plastic:
- **Wall loops 5** (about 2.1 mm with a 0.42 mm line: the 2.0 mm wall is all perimeters, no gap fill), **sparse infill 100 %**, top and bottom shell layers at least 10 (the 2.0 mm tube floor and the 2.4 mm cap top are solid).
- **Seam position: back** (Bambu Studio "Back", Creality Print "Back", PrusaSlicer "Rear"): the scale is on the front (+X in the files), so the seam stays away from the marks. Do not use "Random" seams on these parts.
- No ironing, no "only one wall on top" options; stock temperature and flow.
- Pods and lids need no water-tightness (the pod is wrapped in cling film and tape and sits inside the sealed tube); stock settings.
- **Adult leak test, right after printing (3 min):** fill the empty tube with tap water to 1 cm below the rim, stand it on a dry sheet of paper for 3 minutes, then look for wet spots on the paper and drops on the outside. Do the same with the cap standing on its open end in a dry bowl, filled to just below the rim. A part that weeps is reprinted with the flow ratio +5 % and the outer and inner wall speed halved (same profile otherwise). The 2.0 mm wall is already all perimeters (5 loops at the Generic PLA @BBL A1 process line widths, outer 0.42 mm and inner 0.45 mm: 0.42 + 4 × 0.45 ≈ 2.2 mm, more than the 2.0 mm wall, so the wall is perimeters only; model reasoning, not sliced), so one more loop adds no plastic; if it still weeps, regenerate with `TUBE_WALL = 2.4` in `fl_2.py` and print 6 wall loops. It is never sealed with glue or anything else.

## Mesh checks (`check_mesh.json`)
- **Basics:** every part is watertight and one body. No supports, no raft, no brim needed (all parts stand on a flat face of 36 mm or more; the tube is 75 mm tall on a 46 mm foot, ratio 1.6). No overhang island over 45°.
- **Short overhangs, not 45° slopes:** the ceilings of the tick grooves and numbers are 0.6 mm-deep horizontal steps (`check_mesh.json` tube overhang area 14.9 mm², no islands) that the outer perimeter spans; they are short overhangs of the outer wall, not a 45° rule failure. Over the cut marks: the cap's size letter and the pod numbers are cut into the first-layer face (the layer above bridges at most 6.4 mm, cap M), and each tick's upper edge on the tube (0.7 mm).
- **Size:** largest part the cap, Ø 50.4 × 40 mm; tallest the tube, 75 mm. Every part fits the 170 mm envelope and the A1 mini (see below). Smallest: the lid, Ø 36 × 4 mm (captive, glued into its pod).
- **Walls:** tube 2.0 mm side wall and 2.0 mm floor; behind the scale an inner pad 0.6 mm thick (±28° round the scale) keeps 2.0 mm of wall under every cut mark (asserted at the 140, 160 and 180 ticks). Cap 1.98 mm (M) side wall, 2.4 mm top (1.8 mm under the letter). Pods 1.2 mm side wall (not load-bearing: coins sit loose), 1.8 mm floor (1.2 mm under the number). Lid flange 1.6 mm, plug ring 1.6 mm.
- **Rule-23 deviation, recorded:** `--minwall tube=0.6`. The tube's wall p05 is 0.6 mm because the land between two tick grooves 2 ml apart (1.2 mm pitch, 0.6 mm groove, 0.6 mm land) is a 0.6 mm rib of surface relief: rays from a groove's side wall cross it. It is not a wall: the wall under the marks is 2.0 mm. Ticks every 2 ml are needed for the 9–12 change-over hunt (spec §13).
- **Ticks and layers:** the tick heights come from the volume calibration and are not layer-aligned; at 0.20 mm layers a 0.6 mm groove or land may slice as 0.4 or 0.8 mm. That is harmless for reading the scale (the cap edge is read against the groove, ±0.2 mm is ±0.3 ml).

## Fits (rule 25)
Clearances are diametral. The ±0.15 mm column applies `INTER_MACHINE_VARIATION_MM` to the printed bore.

| joint | class | parameter(s) | nominal | at −0.15 / +0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| cap over tube | free / sliding (+0.35…+0.50) | `TUBE_OD` 46.0, `CAP_FREE`, `CAP_BORE` | M 46.45 on 46.0 = +0.45 | +0.30 / +0.60 (bore only; with the tube's outside also off by ±0.15, up to about ±0.30) | **S / L caps** (bores 46.35 / 46.55, letter cut into the top): cap slides down by itself → S cap; will not slide on → L cap. Or one turn of tape round the tube under the cap edge as a shim (`TAPE_T` 0.04–0.13 mm takes up 0.08–0.26 mm; the loosest M cap still slides over the thickest tape, asserted). Undone by hand: it slides. |
| lid plug in pod | glue gap (free class +0.40) | `LID_GLUE_GAP`, `LID_PLUG_D` 33.2, `POD_BORE` 33.6 | +0.40 | +0.25 / +0.55 (still +0.10 if the plug also prints 0.15 fat) | white glue fills the gap (full ring); the lid is permanent once glued (coins are small parts) |
| wrapped pod in tube | free | `POD_OD` 36 (+0.3 wrapping) in the 40.8 mm bore at the pad | +4.5 | always free | — |
| coins in pod (bought objects) | free (+1.6 over the largest coin) | `POD_BORE` 33.6, `COIN_MAX_D` 32 | any coin up to 32 mm across drops in | +1.45 at −0.15 | — |

- **Printed to printed:** the ±0.15 mm column varies only the cap bore. The tube's outside is a printed surface too (outer walls often print a little fat), so the real spread of this fit is up to about ±0.30 mm; the S and L caps (±0.10 mm) plus the tape shim (0.08–0.26 mm) cover it, and the 2-minute test fit picks the cap.
- **Cap classes:** the L cap's +0.55 mm is above the free class (+0.35…+0.50); it is meant for a printer whose bores print small (L at −0.15 mm = +0.40, in class). The M cap at −0.15 mm gives +0.30 mm, between location and free: it still slides by hand. The cap is chosen by the 2-minute test fit; it is a printed-to-printed fit, so the fit-coupon ladder (`print/fit_coupon/`) does not apply. The coin bore needs no ladder result either: it is +1.6 mm free over `COIN_MAX_D` (32 mm).

**First-layer and lead-in chamfers:** 0.4 mm on every bed-face outer edge (tube foot, cap top, pod bottom, lid flange); 0.6 mm lead-in on the tube's top outer edge and the cap bore's mouth (inside only: the outside of the cap's lower edge stays sharp, it is the read line); 0.4 mm on the pod rim's inner edge and the lid plug's top edge. No bore opens on a bed face.

**Coin room (asserted):** the pod holds a 23.8 mm stack above the floor and below the lid plug. The reference coin is the 20-cent euro coin (5.74 g, 2.14 mm): 45 g per pod needs 16.9 mm, and a full 23.8 mm stack holds about 63 g. 5- and 10-cent coins (about 2.35 and 2.12 g per mm) also reach about 50–56 g; only 1- and 2-cent coins are too light per mm. The booklet asks for coins 22–32 mm across (20-cent euro or larger) as a simple rule; if the pods are full and the tube is still under 157 g, heavier coins (1 or 2 euro) or steel washers are used.

## Assembly geometry (for the booklet's Build steps; checked in `assembly_checks()`)
1. **Pod 1 in, pod 2 in.** Each sealed pod drops into the tube (Ø 36 + wrapping in a 40.8 mm bore at the pad, 42 mm elsewhere); both lie at the bottom, 2 × 28 mm of 73 mm.
2. **Cap on, pushed in.** The cap slides over the tube until the tube's end meets the inside of the cap's top. Its lower edge (the read line) then sits on the **142** tick, just above the **140** number: outside size 141.9 ml (`oracle.json` `v_in`).
3. **Tape the seam.** One turn of tape over the cap's lower edge, pressed flat all round.
4. **Cap out to the top mark.** Untape, slide the cap out until its lower edge is on the long **180** tick (the top mark), 22.9 mm of travel; 14.7 mm of the tube stays inside the cap (≥ 13 mm, asserted). Outside size 179.9 ml, re-measured on the posed solids (`v_out`).
5. **Scale.** A tick every 2 ml (1.20 mm apart: 1.662 ml per mm), numbers every 10 ml from 140 to 180. The ticks are cut at the heights where the posed CAD solids (tube with its marks + cap) have that outside volume, so the reading at the cap edge is the tube's size in ml.
6. **Heights:** 77.4 mm cap in, 100.3 mm cap out; with the 15 cm of water there is room to sink and to float (asserted).

What the model then gives (`oracle.json`, model estimate, `experiments/FL-2/model.py`): with the whole tube at 160 g, cap in pulls down 18.4 g (sinks, about 42 cm/s), the top mark pushes up 19.6 g (floats with about 10 mm of the cap above the water), and it changes over between about 155 and 165 ml (nominal 160.3 ml). One gram from the change-over it still drifts about 10 cm/s: "nearly hover", never a still hover.

Posed checks: cap and tube do not intersect at cap in or at the top mark (< 1 mm³); the bores of tube, cap and pod are open on the exported solids; every tick tested is cut 0.6 mm deep with 2.0 mm of wall under it.

## Print quantities per file
| file | print | when |
|---|---|---|
| `tube` | 1 | always |
| `cap_M` | 1 | always |
| `pod_1`, `pod_2` | 1 each | always |
| `lid` | 2 | always |
| `cap_S`, `cap_L` | 0 | only if the 2-minute test fit asks for one |

The print pack `dist/print/FL-2/` has these as plates: `bed_220mm/` (one plate) and `bed_180mm/` (A1 mini), each with `fit_variants.3mf` for the S and L caps.

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`, with the changes for the tube and caps above (wall loops 5, infill 100 %, seam at the back):
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print yet)
- A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer and `0.20mm Standard @BBL A1M` process.

**One colour only?** The scale marks and numbers are cut 0.6 mm into the tube; in one colour they read by shadow only. The evening before, run a marker over the marks and wipe the surface, so the cut marks stay dark.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-149, licence not verified): no geometry, text or images copied. Numbers and letters use `tools/cadlib.stroke_text` (original stroke font).

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. Every part, in the orientation above, fits the A1 mini's full 180 × 180 × 180 mm printable area (no edge margin; the largest part is Ø 50.4 mm). Plate layouts: `out/bed_180mm/` (written by `tools/a1mini.py`), and in the print pack `dist/print/FL-2/bed_180mm/`. Not sliced.

## Needs a human
- **Slicer run:** slice the plate in Bambu Studio (A1, Generic PLA @BBL A1, the tube and cap settings above) and record grams and hours; the figures here are model estimates.
- **Leak test of a real print:** tube and cap, as above, with wall loops 5 and 100 % infill; then the sealed tube (pods in, cap taped at the top mark) held under 15 cm of water for 15 minutes and weighed dry before and after (no gain = sealed; judge K r1). It is unknown whether stock PLA on each reference printer seals at these settings.
- **Bench test of the result:** at 160 g, cap in sinks and the top mark floats; find the real change-over marks (model: about 155 to 165 ml) and the real drift speed, and check that a tube that only just floats drifts. With one pod out (Try this too) check that it floats at every mark (model: about 100 g).
- **2-minute test fit (adult, right after printing, so a reprint is done before session day):** slide the M cap over the empty tube. It slides on and off by hand without forcing (the tape holds its position in use) → keep it. It slides down the upright tube by itself → print the S cap (or one turn of tape round the tube under the cap edge). It will not go on → print the L cap.
- **Coins measured on a scale:** check that the household's coins reach about 45 g per pod in the 23.8 mm stack (20-cent coins or larger), and weigh the real printed tube and cap (the 68.0 g is a model estimate).
