# DY+5 The Ice Cube Race: print notes

The parametric source is `dy_plus_5.py` (build123d). The mesh is in `out/`, the preview in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote), `assembly_checks.json`.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g | est. h |
|---|---|---|---|---|---|---|---|---|---|
| coat | 1 | `out/coat` | 110 × 110 × 83.8 | PLA | closed end with the snowflake on the bed, open end up | 0.20 mm | stock (15 %) | 63.7 | 1.88 |
| **episode total** (1 plate) | | | | | | | | **63.7 g** (hard cap 90; design ≤ 72) | **1.93 h** (hard cap 5; design ≤ 3.6) |

Stock 0.20 mm PLA profile, nothing to change. No supports, no brim. Leave the coat as it lies on the plate: it prints upside down.

## Estimates
**57.9 g, 1.82 h** (OrcaSlicer, Bambu Lab A1, stock settings; `release/slicer.json`), one plate on both bed sizes. Sliced only; nobody has made it yet. The table is the volume model, a rough check: its 1.88 h is the part, and 1.93 h the total for the plate.

## Mesh checks (`check_mesh.json`)
- Closed mesh, one body. No overhang over 45°: the underside of the hem is a 45° cone.
- The snowflake is cut 0.6 mm into the bed face. Its lines are 1.6 mm wide, so the printer bridges 1.6 mm; the six arms do not touch in the middle. (The checker's 16 mm is the size of one whole arm with its small strokes, not a free span.)
- Wall 1.25 mm. In the sliced file with stock settings it is two outer lines with the gap between them filled: no hollow in it. Closed end 1.8 mm, 1.2 mm under the snowflake. Nothing carries a load.

## Fits
No fits: one part, nothing mates, clips or presses. No S / M / L variants, and **the fit coupon is not needed for this card**. The coat stands loosely over a bought yoghurt pot:

| what | parameter | value | with the coat 0.15 mm too small |
|---|---|---|---|
| widest pot, across its rim | `POT_MAX_W` | 95 mm in a 102 mm coat: 3.5 mm of air each side | 3.4 mm |
| tallest pot | `POT_MAX_H` | 78 mm under 82 mm: 4 mm of air on top | 3.85 mm |

**Pots wider or taller than that?** Use smaller pots. Or raise `POT_MAX_W` or `POT_MAX_H` in the source, run it, and copy the values it prints into `INPUTS` of `model.py`.

## Geometry for the card (checked in `assembly_checks()`)
1. Inside 102 mm wide, 82 mm high; outside 110.5 mm at the hem, 83.8 mm high.
2. Hem: 3 mm wide all round, a steady foot and an edge to hold; edges chamfered.
3. Two 4 mm air holes, 40 mm apart, go right through the closed end. The coat can never seal over a face, and nothing is closed under pressure. Their effect on the melting is inside the model's leak range.
4. No raised load. The empty coat tips at a sideways push of about 0.4 N at its top (model estimate, not bench-tested); it only falls over, there is nothing on it.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip. Check that both air holes are open.
2. Stand the coat over each yoghurt pot on the tray: the hem lies flat all round, and the coat touches no pot.

## Print quantities per file
| file | print | when |
|---|---|---|
| `coat` | 1 | always |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-076): no geometry, text or images copied.

## Needs a human
- Print the coat and do the check above with real yoghurt pots.
- Bench run in a cool and in a warm room: 60 ml frozen in each pot, 30 minutes, water read on a syringe. Model: bare pot about 10 ml (5 to 18), pot under the coat about 2 ml (0 to 5).
- Measure real yoghurt pots: the 95 × 78 mm limit is an assumption about what shops sell, not a survey.
- Do any yoghurt pots crack when 60 ml of water freezes in them?
