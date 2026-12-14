# BI-4 Listen to Your Heart: print notes

The parametric source is `bi_4.py` (build123d). Every size is a named parameter at the top of the file. Meshes are in `out/` (`.stl` + `.3mf`, mm, print orientation); previews in `out/preview/`. Validation in `check_mesh.json` (written by `tools/cad_check.py`); fits in `checks.json`; the numbers the booklet may print in `oracle.json`; named points for the figures in `features.json` (each with the direction away from the plastic); the parts, their per-part print settings and whether each must be watertight in `parts.json`. The family prints from the print pack `dist/print/BI-4/`.

**Printed parts (2 kinds, 2 pieces):** heart cup ×1, ear cup ×1. No words, letters or numbers on either part; no fit variants.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| heart cup: ring groove round the side | 1 | `out/heart_cup` | 50 × 50 × 24.0 | PLA | back on the bed, hollow side up | 0.20 mm | stock (15 %) | 17.6 | 0.49 |
| ear cup: plain side | 1 | `out/ear_cup` | 40 × 40 × 24.0 | PLA | back on the bed, hollow side up | 0.20 mm | stock (15 %) | 12.1 | 0.34 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **29.7 g** (hard cap 90; design ≤ 72) | **0.98 h** (hard cap 5; design ≤ 3.6) |

Filament: PLA, any colour.

Print settings: wall loops 3, top shell layers 5, bottom shell layers 4, sparse infill 15 %, layer height 0.2 mm, no supports, no brim.

## Watertight?
- **Must a part be watertight?** No. Neither cup ever holds water; both are only wiped with damp, soapy kitchen roll. Never put them in a dishwasher or in hot water (PLA softens).
- **Air:** sound should not leak through the plastic between the socket and the side. The 3 wall loops in the settings line are enough; do not lower them.

## Estimates
- **Model estimate, no slicer.** Grams and hours come from the volume model in `tools/check_mesh.py` / `tools/cad_check.py`, set by the print settings line above; the table rows use the same settings line, so they add up to the total (0.15 h of heat-up is counted once for the plate). Caps are those in `check_mesh.json`. Solid parts (100 % infill) would be 49.8 g and 32.6 g.

## Mesh checks (`check_mesh.json`)
- One body per part, flat back on the bed, hollow side up, no supports, no brim. No rule-23 deviation.
- **Overhangs:** the back edge chamfer is 45°, the groove's upper side 39°, the socket narrows upwards by under 4° a side and ends in a steep cone, so there is no flat ceiling. **Bridges:** none.
- **Bed side:** the only opening on the bed is the tube socket; its 0.8 mm, 45° lead-in is also the first-layer chamfer, so first-layer squash cannot close it. There are no narrow slots.
- **Walls:** thinnest wall is the 5 mm rim.
- Both parts are 40 mm across or more: no small parts.

## Safety by shape (asserted on the solids in `bi_4.py`)
- The ear cup is 40 mm across and cannot enter the ear canal. Its hollow is empty and 5 mm deep; nothing is higher than the rim.
- Both rim edges are rounded with a 2.2 mm radius; the rim has no step over 12° in the mesh.
- The tube cannot come through: the socket ends in a stop with a 3 mm hole, and the smallest tube is 5 mm wide. A tube's end stays at least 7 mm below the rim.

## Fits
| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| 5 mm tube in the tapered socket, pushed to the stop (17 mm) | press on soft tubing | `SOCK_MOUTH` 6.6 narrowing to `SOCK_END` 4.5 over `SOCK_L` 17 | grips from 13.0 mm; 0.50 tight at the stop | from 11.7 mm, 0.65 tight / from 14.2 mm, 0.35 tight | the taper; if loose, one turn of tape round the tube end |
| 6 mm tube in the same socket, at least 10 mm deep | press on soft tubing | the same | grips from 4.9 mm; 0.64 tight at 10 mm | from 3.6 mm, 0.79 tight / from 6.1 mm, 0.49 tight | the taper; if tight, wet the tube end with a drop of water and twist it in |

Model estimate of the push (soft tubing, assumed): 1 to 8 N; the same force holds the tube, and a cup with the whole tube hanging from it pulls with at most 0.6 N. Friction is the only hold, so the test fit includes a gentle pull. To take the tube out, twist and pull.

**A printer that prints holes 0.15 mm small:** both tubes still start by hand (lead-in 8.2 mm wide, mouth 6.6 mm) and a 6 mm tube needs about 0.15 mm more squeeze at 10 mm: use the drop of water. **0.15 mm large:** a 5 mm tube still grips 0.35 mm; if it slips, use the tape.

**Fit coupon (Week 1, `print/fit_coupon/print_notes.md`):** check the tube on the **straw ladder** of the coupon before you cut it. The smallest hole the tube slides through without pushing should be **number 2 or 3** (5.25 or 6.0 mm), or number 4 (6.75 mm) if your printer prints holes tight. If it slides through number 1 the tube is too thin; if it does not slide through number 4 it is too thick. Do not buy or cut a tube that fails this.

## Assembly geometry and use (checked in `assembly_checks()`)
1. Push one end of the tube into the hole in the flat back of the heart cup **until it stops**. A 5 mm tube goes 17 mm in; a 6 mm tube goes at least 10 mm in.
2. Do the same with the other end and the ear cup.
3. The hollow side of the heart cup goes flat on the chest, over the T-shirt. The hollow side of the ear cup rests on the outside of the ear.
4. By touch: the heart cup is wider and has a ring groove round its side; the ear cup's side is plain.

**Raised loads:** none. The cups are held in the hand or lie on the table; nothing can tip.

**Beats (not CAD):** `oracle.json` holds the model's counts (`../model.py`): 5.6 to 14.0 beats more just after the move, at most 2.8 beats left after 3 minutes of sitting (simulated homes, not bench-tested). They are never called normal.

## After printing (the grown-up)
- Clear the prints: pull off loose strings and run a finger round both rims. A rim with a sharp point that does not rub off with a fingernail is printed again; no blade, no sanding in the session.
- Look through each cup: light must show through the 3 mm sound hole.
- Test fit (right after printing, 3 min): push one end of the tube into each cup until it stops, at least 10 mm deep, then pull gently: it stays. Loose: one turn of tape round the tube end. Tight: a drop of water on the tube end, and twist. Still wrong: use a tube 5 to 6 mm wide outside.

## Print quantities per file
- `heart_cup`: ×1; `ear_cup`: ×1. One plate, in `dist/print/BI-4/`.

## Printer compatibility
Use the stock PLA profile on each printer, as named in `print/compatibility.md`, with the settings line above:
- Bambu Lab A1: **Generic PLA @BBL A1**
- Bambu Lab P2S: **Generic PLA @BBL P2S**
- Prusa CORE One+: **Generic PLA @COREONE HF0.4** on *Prusa CORE One HF0.4 nozzle*
- Creality K3: **Generic PLA @Creality K3** (profile verified; no reported print)
- Bambu Lab A1 mini: **Generic PLA @BBL A1M** with the `A1 mini 0.4 nozzle` printer.

## A1 mini (HUMAN_DIRECTIVES 15)
A1 mini: native fit. The largest part is the heart cup (50 mm across). Not sliced.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-292): no geometry, text or images copied. No outside dimension.

## Needs a human
- **Slicer run:** slice both parts with the settings line; check that the sound hole stays open and that the seam is not a ridge on the rim; replace the model estimates.
- **Test fit** with real tubing at 5 mm and 6 mm: the grip and the push are modelled with assumed tubing stiffness.
- **Bench test (not done):** hearing a heartbeat through a T-shirt with printed cups and a 50 cm tube; comfort of the ear cup on a child's ear.
