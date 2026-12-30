# EM+4 Leaves That Push Apart: print notes

The parametric source is `em_plus_4.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures; `not_printed` holds points of the hook, the leaves, the pot and the bottle in lid coordinates), `oracle.json` (every number the card may quote), `assembly_checks.json`. `posed()` in the source gives simple shapes of clip, leaves, foil and pot for the pictures.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. Leave the lid as it lies: flat, with the raised square up.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| lid | 1 | `out/lid` | 120 × 120 × 3.2 | PLA | flat, raised square up | 0.20 mm | stock (15 %) | 26.9 | 0.75 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **26.9 g** (hard cap 90; design ≤ 72) | **0.9 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate: 25.6 g, 0.8 h** (OrcaSlicer, stock profile; `release/slicer.json`). The card says: about 26 g, about 0.8 h. One plate on a 220 mm bed and on a 180 mm bed. Sliced, not made.
- The table is a **model estimate** (`tools/check_mesh.py`): 26.9 g, 0.90 h. Light tier; no shrink pass needed.
- Limits (`check_mesh.json`): design target 72 g and 3.6 h, hard cap 90 g and 5 h.

## Mesh checks (`check_mesh.json`)
- The lid passes: one closed mesh, no supports, no overhang. The short arcs underneath are bridged over less than 2 mm.
- The lid is 2.0 mm thick, 3.2 mm in the raised square, 1.4 mm over the arcs and under the word LOOK. It carries no load.

## Fits
Everything is loose or taped, and works at ±0.15 mm without adjustment, so there are no S / M / L variants. **The fit coupon is not needed for this card.**

| joint | class | parameter(s) | nominal | at ±0.15 mm | adjustable feature |
|---|---|---|---|---|---|
| hanging half of the clip in the slot | clearance only (looser than the free class) | `SLOT_X`, `SLOT_Y`, `HOOK_W`, `WIRE_D` | 5 × 12 mm for a loop up to 8 mm wide and wire up to 1.2 mm | 3.65 mm and 3.85 mm to spare | bend the clip |
| flat half of the clip in the groove | clearance only | `GROOVE_W`, `CLIP_W` | 12 mm for a clip up to 10 mm wide | 1.85 mm to spare | tape |
| wire stands higher than the groove, so the foil touches it | location by depth | `GROOVE_D` 0.4 mm (two layers), `WIRE_D` 0.8 to 1.2 mm | 0.4 to 0.8 mm proud | 0.25 to 0.95 mm | press the foil down beside the wire |
| lid on the pot | laid on and taped | `LID_D`, `POT_D` 80 to 110 mm | 5 to 20 mm over the edge | same | tape; arcs underneath at 80, 90, 100 and 110 mm |

## Geometry for the card (checked in `assembly_checks()`)
1. The paper clip, bent like an L: the outer loop lies flat in the groove, the inner loop hangs through the slot. The outer loop is longer than the slot is wide, so the clip cannot fall through; foil and tape hold it from above.
2. The hook reaches 18 to 32 mm below the top of the lid. The pot is cut 15 cm above the table: the leaf tips stay at least 23 mm above the highest point of a bottle's bottom (taken as 28 mm).
3. A leaf with a 2 mm hole can tilt 53° on the thickest wire before the hole binds.
4. With the rubbed bottle one finger away, the tips stay more than 20 mm from the wall of the narrowest bottle (nominal case).
5. The leaves open to the left and the right of the person who reads the word LOOK.
6. The lid closes over the taped cut edge of every allowed bottle by 5 mm or more.
7. No part carries a raised load. The lid is taped in three places, the pot to the table: nothing is held by gravity alone.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also in the slot.
2. **Test fit:** the lid lies flat on the table. The paper clip drops through the slot, lies in the groove and stands a little higher than the groove.
3. **The days before:** cut the pot and tape its whole edge; take label and cap off the second bottle, rinse it on the outside, pour out any water that got inside and let it dry in the air for at least 2 hours.
4. **The day before:** bend the hook, put it in, and do both tests once. The leaves must move with the rubbed bottle; if not, help rows or a drier day.

## Print quantities per file
| file | print | when |
|---|---|---|
| `lid` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer, `tools/slice_check.py` settings, stock 0.20 mm profiles; slicer estimates, 2026-12-30):

| printer | plate | result | g | h |
|---|---|---|---|---|
| A1 | `bed_220mm/plate_1.3mf` | slices, no warning | 25.6 | 0.80 |
| P2S | `bed_220mm/plate_1.3mf` | slices, no warning | 25.5 | 0.84 |
| A1 mini | `bed_180mm/plate_1.3mf` | slices, no warning | 25.6 | 0.79 |

`release/slicer.json` keeps the A1 figures only. The field `"sliced": false` in `out/bed_180mm/plates.json` is written by the plate packer before any slicing and is never updated; this table is the record. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing on the card depends on colour. Use ordinary PLA; a carbon-filled or "conductive" filament would let the charge run off.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-086): no geometry, text or images copied. The model in `../model.py` is an own calculation with no outside numbers.

## Needs a human
- **Needs a human:** the lid has not been made. That the 120 mm disc lies flat and that the 5 mm word LOOK (0.7 mm strokes) can be read are model estimates; confirm both on a real print.
- Bend three makes of paper clip: does one bend give a hook that hangs straight, with room to slip the leaves on? Does the foil touch the wire?
- Bench run on a dry day with two makes of bottle: do the leaves open with the rubbed bottle and hang still with the other? Model: 88 % of homes on the first go, 99 % after the help rows.
- Measure the height at the first movement and the gap between the tips.
- Can a child of nine cut strips of half a centimetre, and a child of six make the holes without tearing them?
- Does the finger trick (9–12) keep the leaves open for a minute?
- Is the tick really as small as calculated (at most 0.16 mJ)?
- Nothing here has been made or bench-run yet.
