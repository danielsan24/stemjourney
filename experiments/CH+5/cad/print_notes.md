# CH+5 The Crystal Garden Tray: print notes

The parametric source is `ch_plus_5.py` (build123d). The mesh is in `out/`, the preview in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| tray | 1 | `out/tray` | 160 × 71 × 12.0 | PLA | flat floor on the bed, wells open upwards | 0.20 mm | stock (15 %) | 37.7 | 1.06 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **42.1 g** (hard cap 90; design ≤ 72) | **1.33 h** (hard cap 5; design ≤ 3.6) |

**Print settings:** stock 0.20 mm PLA profile, then **wall loops 3, top shell layers 6, bottom shell layers 6** (`print/settings.yaml`). No supports, no brim. Leave the tray as it lies on the plate. **Dark colour:** the crystals are white.

## Watertight (the wells hold salt water for a week)
- **Must it be watertight?** Yes, each well holds 5 ml for several days.
- **Geometry:** each well is a closed cup with a 2.0 mm floor (10 layers) and a 2.0 mm wall of its own; a 45° bevel of 1 mm thickens the joint. Under the cut marks 1.2 mm of floor stays (6 layers).
- **Settings:** with the settings above, the sliced file has no sparse infill anywhere: floor and walls are solid plastic. With the stock settings (2 loops, 3 bottom layers) they may not be.
- **If it seeps all the same:** the empty strip round the wells holds 23.4 ml up to the rim, more than the 15 ml in all three. The plate and the paper under the tray catch the rest. A drip cannot reach the next well.
- **Leak test (adult, right after printing):** 10 ml of tap water in each well, tray on dry kitchen paper, overnight, out of reach. Paper and strip dry in the morning. A tray that leaks is not used; a new one is printed before the next session. Ten minutes, as for the CH-1 plate, is too short here: this tray stays wet for days.

## Estimates
**40.5 g, 1.15 h** (OrcaSlicer, Bambu Lab A1, with the settings above; `release/slicer.json`), one plate on both bed sizes. Sliced only; nobody has made it yet. The table is the volume model, a rough check only: its first row is at stock settings, its total with the settings above. The tray's 1.06 h is laying down plastic only: `check_mesh.json` adds 0.1 h for heating up and travel (`est_hours` 1.16), and the total adds 0.15 h for the plate instead.

## Mesh checks (`check_mesh.json`)
- Closed mesh, one body, flat bottom on the bed. No overhangs over 45°, no bridges, no small part.
- Walls 2.0 mm; thinnest 1.2 mm, the floor under the cut marks. Nothing carries a load.
- Longest side 160 mm.

## Fits
No fits: one part, nothing mates with anything. So no S / M / L variants, and **the fit coupon is not needed for this card**. The syringe tip goes into an open well 40 mm wide.

## Geometry for the card (checked in `assembly_checks()`)
1. Three wells, 40 mm wide and 10 mm deep inside; 5 ml stands 4.0 mm deep; the brim is at 12.5 ml.
2. Carried level: 5 ml reaches the brim at a tilt of 16.6° (15.4° if overfilled by 12 %).
3. Letters S, E and B, 10 mm tall, and a 10 mm scale bar in front of each well, cut 0.8 mm deep. The bar is 10 mm from the outside of one end tick to the outside of the other, and level with the floor of the well, so a photo from straight above shows bar and crystals at the same scale.
4. No raised load, no loose part.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip.
2. Leak test overnight, as above.
3. The day before: read the salt label (no E535, E536 or E538) and choose the place for the week.

## Print quantities per file
| file | print | when |
|---|---|---|
| `tray` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): every plate loads and slices. The folders are those of the print pack, `dist/print/CH+5/`, which `make print-pack EP=CH+5` builds (the family's download is `CH-plus-5-print`). `cad/out/` holds only the 180 mm plate, `bed_180mm`; the pack step lays out `bed_220mm`.

| printer | folder | plates | grams, stock settings | hours, stock settings |
|---|---|---|---|---|
| A1 | `bed_220mm` | 1 | 37.1 | 1.12 |
| P2S | `bed_220mm` | 1 | 37.0 | 1.13 |
| A1 mini | `bed_180mm` | 1 | 37.1 | 1.10 |

With the settings this card asks for, the A1 figure is 40.5 g and 1.15 h: that is the one the card quotes. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-297): no geometry, text or images copied.

## Needs a human
- Print the tray and do the overnight leak test. Then leave salt water in it for a week: salt water can find a way that tap water did not.
- Run the three wells for a week in a real room. Note the first crystals, the day each well is dry, and the shapes. The number and shape of the crystals are assumed in the model.
- Compare salt with and without an anti-caking agent.
- Can a child read S, E, B and the scale bar on a dark tray and in the photo?
- How far does the salt creep up the wall, and do the crystals come off in warm tap water?
