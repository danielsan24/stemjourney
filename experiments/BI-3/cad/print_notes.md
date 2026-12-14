# BI-3 Yeast Breathes: print notes

The parametric source is `bi_3.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Mesh results in `check_mesh.json` (written by `tools/cad_check.py`); assembly results in `checks.json`; the What-to-expect numbers in `oracle.json`; named points for the figures in `features.json` (print frame: bar on z = 0, leg up, tube axis x = y = 0, leg open towards +y); the part and its print settings (with the water line) in `parts.json`. The family prints from the print pack `dist/print/BI-3/`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| bridge: bar with one hollow leg, open along the front, water line ridge | 6 (ages 6–8: 4) | `out/bridge` | 110 × 22 × 43.0 | PLA | bar flat on the bed, leg up; no supports, no brim | 0.20 mm | stock (15 %) | 10.4 | 0.29 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **62.5 g** (hard cap 90; design ≤ 72) | **1.9 h** (hard cap 5; design ≤ 3.6) |

Print settings: wall loops 3, top shell layers 5, bottom shell layers 4, sparse infill 15 %, layer height 0.2 mm, PLA, no supports, no brim. Water: the bridge does not need to be watertight; it holds no water and no gas, only the tip of its leg stands in cold water (shake it out and let it dry after use).

**Per-part settings:** bridge ×6: the line above, for all six; flat face of the bar on the bed, leg up.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py` with the print settings line above. Every gram and hour here is a model estimate; nothing has been printed.
- **Tier: light** (62.5 g / 1.90 h for six bridges on 1 plate; design target 72 g / 3.6 h, hard cap 90 g / 5 h). Ages 6–8 alone (four bridges): about 42 g. The table's figure for one bridge is the episode estimate divided by six, so 6 × 10.4 g gives the total (rounded); the 1.90 h include 0.15 h for the plate. The stock-profile figure in `check_mesh.json` (8.1 g each) is lower because it assumes fewer walls.
- **Solid mass** (volume × 1.24 g/cm³, the upper bound): 10.5 g for one bridge.

## Mesh checks (`check_mesh.json`)
- One body, watertight mesh, flat on the bed, no supports. Every sloped ceiling (end of the wide channel, bumps, water-line ridge) is at most 40° from vertical; so are the bed-face chamfers. No flat bridge.
- Walls: leg 2.0 mm, bar 3.0 mm. The channel lips and edges have 45° lead-ins that run out thin (5th percentile 1.53 mm); no override was needed.

## Fits (one row per fit in `bi_3.py`; −0.15 / +0.15 = every printed wall face that much thinner / thicker)
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| tube through the mouth of the leg (tube 5 mm) | snap, the soft tube gives | `MOUTH_W` 4.4, lead-in `MOUTH_LEAD` 7.6 at 45° | tube squashed 0.6 mm for a moment | 0.3 / 0.9 | tape round the tube |
| tube through the mouth (tube 6 mm) | snap, the soft tube gives | same | 1.6 mm | 1.3 / 1.9 | wet the tube; press one end in first, then along the leg |
| tube in the round channel (5 / 6 mm) | location / free | `BORE_D` 6.3 = 6.0 + `BORE_CLEAR` 0.30 | 1.3 / 0.3 clearance | 1.6 / 1.0 and 0.6 / 0.0 | none needed |
| tube between the three bumps (5 / 6 mm) | grip: the tube makes a small wave | `BUMP_H` 0.9, `BUMP_Z` 26.5, 32.5, 38.5 | wave 0.5 / 1.5 mm | 0.2 / 0.8 and 1.2 / 1.8 | one turn of tape round the tube if it slides |
| taped film collar in the wide channel | free | `COLLAR_W` 11.0, `COLLAR_H` 20 | 1.0 on a 10 mm collar | 1.3 / 0.7 | fewer turns of tape |
| bar on the pot's rim | clearance (bought pots) | `BAR_L` 110 on 60 to 90 mm pots | 10 mm past the widest rim at each end | no effect | tape at both bar ends |

The seated tube is never squashed by more than 0.9 mm, so at least 1.2 mm stays open inside even with a 1.5 mm thick tube wall, and at least 3 mm with the usual 1 mm wall (assumed). The leg is open along its whole front and at both ends: **no printed part can close the tube** (checked every millimetre on the solid).
Undoing by fingers: pull the tube out sideways, one end first. The bridge lifts off when the tape is peeled.

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** use the straw ladder for the tubing. It must slide through the 6.0 mm hole, or the next one up (6.75 mm) if your printer prints holes tight, and must not slide through the 4.5 mm hole without a push. Tubing outside that range is not 5 to 6 mm: use other tubing. There is no S / M / L bridge: one leg holds both tube sizes.

## Assembly geometry (checked in `assembly_checks()`)
1. **Leg down, on a water pot.** The bar lies on the rim; the tip hangs 40 mm below it. The tube's end peeks out 5 mm. The water line is 5 mm above the tip, so the tube's end is 10 mm under water (back-pressure about 98 Pa). In the shortest pot (70 mm) the tube's end is still about 22 mm above the floor. There is at least 17 mm between the leg and the wall of a 60 mm pot.
2. **Leg up, on a yeast pot.** The bar lies on the film lid over the rim. The bridge slides in from the side, so that the tube with its taped film collar goes into the open slot; the collar (up to 10 mm thick and 20 mm high) sits in the wide channel and the tube is pressed into the narrow part above it.
3. **Bars slantwise.** Straight bars on pots that touch would lie on top of each other (110 mm bars, pots 60 to 90 mm). Turned about 27° to the row, all the same way, they clear each other by 4 mm (60 mm pots) to 11 mm (75 mm pots); with 90 mm pots turn them 45° (17 mm clear), then six pots and their bars need 273 × 183 mm and stay inside a 28 × 20 cm bowl.
4. **Tube length.** Yeast pot and its water pot touch: 245 mm (60 mm pots) to 292 mm (90 mm pots) of the 300 mm is needed with a round arch. With the widest pots do not leave a gap between the two.
5. **Seeing the line.** From about 30 cm above the rim and 11 cm in front of the leg's open side (about 70° down) the line and the tube's end are in sight for every allowed pot.

**Loads and retention (model estimate, not bench-tested):**
- The tube is springy (about 6 to 9 N·mm at the ends of its arch, for soft tubing). The bridge's own weight holds only about 1 N·mm, so an untaped bridge can tilt and lift the tube's end. **Both ends of every bar get a piece of tape, on the water pots too**, before the water goes in.
- A yeast pot is light: about 0.11 N sideways at the top of the leg tips it (60 mm pot, 30 ml of mix); a filled water pot about 0.25 N at its rim. The pots stand touching each other in the washing-up bowl, and the child holds the back of the leg with the other hand while pressing the tube in.
- 10 N on the middle of the bar: about 20 MPa; 10 N sideways on the leg's tip: about 3 MPa across the layers (PLA about 50 / 20 MPa, assumed).

## What to expect (`oracle.json`, model estimate)
First count 0 to 10 bubbles a minute from every tube; from 20 minutes pot B about 10 to 60 (`model.py`, 5th to 95th percentile of 2000 simulated homes; not bench-tested).

## Print quantities per file
- `bridge`: ×6 (ages 6–8 alone: ×4).

## Printer compatibility
Use the stock profile on each printer, as named and checked in `print/compatibility.md`:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The bridge (110 × 22 × 43 mm) fits the 180 × 180 × 180 mm. Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-302: Kitchen Lab 4 Kids "How yeast works", ©; K5 Learning blog, ©): idea only, no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice the plates in `dist/print/BI-3/` with the settings line; replace the model estimates.
- **Test fit right after printing (2 min):** press a piece of the tubing into every leg: it must stay when you let go, and it must not be squashed flat. Too tight to press in: wet the tube and start at one end. Slides: one turn of tape round the tube. Lay a bridge across each kind of pot: both ends must rest on the rim.
- **Bench test:** the whole set with real pots, film lids and tubing; check that the tape holds the bars against the tube's spring and that the film collar fits the wide channel.
