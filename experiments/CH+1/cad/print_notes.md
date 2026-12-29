# CH+1 The Goo That Fights Back: print notes

The parametric source is `ch_plus_1.py` (build123d). Meshes are in `out/`, the preview in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the pull disc as it stands on the plate: disc down, knob up.

| part | qty | file | size (mm) | filament | orientation | layer | infill | sliced g (each) | sliced h (each) |
|---|---|---|---|---|---|---|---|---|---|
| pull disc | 1 | `out/pull_disc` | 40 × 40 × 130.0 | PLA | ribs on the bed, knob up | 0.20 mm | stock (15 %) | 17.0 | 1.9 |
| **episode total** (1 plate, start-up included) | | | | | | | | **17.0 g** (hard cap 90; design ≤ 72) | **1.9 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**17.0 g, 1.9 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`), one plate on a 220 mm bed, one on a 180 mm bed. Sliced, not printed. The table above shows these slicer figures.

The volume model (`check_mesh.json`) is a rough check only: 18.0 g; 0.50 h of pure printing for the part, listed there as `est_hours` 0.6 because 0.1 h of start-up is added to each part; 0.65 h for the plate (0.50 h and 0.15 h for the plate). The slicer needs longer because the part is tall and thin and every small layer must cool.

## Mesh checks (`check_mesh.json`)
- The part passes: one closed mesh, no supports. The disc's edge and the knob's underside lean out at 42°.
- Three channels, 7 mm wide and 4 mm high, run under the disc; the disc bridges them (7 mm, rule 20 mm). Thinnest ribs 3 mm.
- Disc 40 mm across, knob 34 mm. If the stem ever snapped, both ends would still be over 30 mm.
- The disc stands on four ribs, 260 mm² in all, and is 130 mm tall. Clean the bed first. If it comes loose on your machine, add a 5 mm brim, outer brim only. The brim then fills the 7 mm channels: it grows 5 mm from the rib on each side. An outer brim does this too, because the four ribs are separate strips on the first layer. Pull every bit of it out of the channels afterwards: they must be fully open again before use.

## Fits
Nothing is pressed, clipped or screwed, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

| joint | class | parameter(s) | nominal | at ±0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| disc in the yoghurt pot | free, 15 mm on one side | `DISC_D`, `POT_W_MIN` | 40 mm in 55 mm or more | 14.7 mm | another pot: a finger must fit beside the disc |
| stem in the tallest pot | free height | `HEIGHT`, `POT_H_MAX` | 30 mm above the rim of a 100 mm pot | 30 mm | a lower pot |

## Geometry for the card (checked in `assembly_checks()`)
1. The channels let goo under the disc. On a plain flat disc the slow pull works in 73 % of the simulated homes, with ribs in 99 %.
2. A fast pull stops a hand's width (70 mm) up. In the lowest pot allowed (70 mm) the disc is then level with the rim, never above it.
3. Pull on the stem with the heaviest pot and the hardest tug: 4.4 N, 0.13 MPa. If somebody held the pot and the child pulled with 100 N: 2.8 MPa. Leaning on the knob sideways with 10 N: 11 MPa across the layers, under half of the 25 MPa assumed for PLA (model estimates, two wall loops only, not bench-tested).
4. No part carries a raised load. The empty pull disc tips over at a touch (0.05 N): lay it on the tray.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also in the channels.
2. **Test fit:** stand the pull disc in the empty pot, against one side. A finger fits between the disc and the other side; the knob stands well above the rim.
3. **The day before:** mix one batch, do both pulls, write down the number of spoons, bin the goo.

## Print quantities per file
| file | print | when |
|---|---|---|
| `pull_disc` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing on the card depends on colour.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-280): no geometry, text or images copied. The model in `../model.py` uses numbers from two papers, cited there by URL.

## Needs a human
- Print the part; check that it stays on the bed to the top.
- Bench run with two makes of cornstarch and two pots: count the spoons (model: 9 to 14), do each pull three times, note whether the pot leaves the tray. Model: slow, stays in 99 %; fast, comes up on the first go in 86 %.
- Watch the pot in the fast pull: how high, how long, does goo splash? The model does not say.
- 9–12: 3 more spoons of water. Does the pot stay down (model: 100 %), and does thin goo stay in the pot?
- Nothing here has been made or bench-run yet.
