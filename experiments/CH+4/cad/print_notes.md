# CH+4 Molecules You Can Hold: print notes

The parametric source is `ch_plus_4.py` (build123d); every size of a joint, a ball or an angle is in `../model.py`. Meshes are in `out/`, previews in `out/preview/`, checks in `check_mesh.json` and `assembly_checks.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures), `oracle.json` (every number the card may quote).

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim, so no entry in `print/settings.yaml`. Leave every piece as it lies on the plate.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| hydrogen ball | 4 | `out/hydrogen` | 27 × 32 × 26.7 | PLA | small flat on the bed, hole up | 0.20 mm | stock (15 %) | 6.5 | 0.18 |
| water oxygen | 1 | `out/oxygen_water` | 34 × 34 × 27.7 | PLA | flat on the bed, letter up | 0.20 mm | stock (15 %) | 8.0 | 0.22 |
| slot oxygen | 2 | `out/oxygen_double` | 28 × 34 × 28.7 | PLA | small flat on the bed, slot up | 0.20 mm | stock (15 %) | 7.5 | 0.21 |
| four-hole carbon | 1 | `out/carbon_four` | 36 × 36 × 30.2 | PLA | small flat on the bed, one hole up | 0.20 mm | stock (15 %) | 9.5 | 0.26 |
| slot carbon | 1 | `out/carbon_double` | 36 × 36 × 28.7 | PLA | flat on the bed, letter up | 0.20 mm | stock (15 %) | 9.1 | 0.26 |
| peg | 4 | `out/peg` | 36 × 8 × 6.6 | PLA | flat, as exported | 0.20 mm | stock (15 %) | 1.3 | 0.04 |
| link | 2 | `out/link` | 36 × 13 × 4.0 | PLA | flat, as exported | 0.20 mm | stock (15 %) | 1.2 | 0.03 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **75.2 g** (hard cap 90; design ≤ 72) | **2.25 h** (hard cap 5; design ≤ 3.6) |

## Estimates
- **Slicer estimate** (OrcaSlicer, stock profile; `release/slicer.json`): **67.0 g, 2.41 h** for the one plate. Sliced only. The card says: about 67 g, about 2.4 h.
- The table is the **volume model** (`tools/check_mesh.py`), a rough check that assumes 20 % infill, while the stock profile prints 15 %: 75.2 g, 2.25 h with 0.15 h for the plate. By that model the print is in the medium tier; by the slicer it is under the 72 g and 3.6 h target. Shrink pass: spec section 8.

## Mesh checks (`check_mesh.json`)
- Every part is one closed mesh. No overhang over 45°: each ball stands on a flat cut at 41° to 44°; the square holes that lie on their side stand on a corner, so their roof slopes just under 45°; the slots of the slot carbon stand upright and are bridged over 4.4 mm (rule: 20 mm).
- Walls: peg halves 2.05 mm, link bars 3.2 mm, at least 3.4 mm of plastic between two holes in a ball. Thinnest place of each ball (between two holes, or from a hole to a flat side or the letter; `min_wall_mm` in `parts.json`): hydrogen 6.7 mm, water oxygen 3.4 mm, slot oxygen and slot carbon 5.5 mm, four-hole carbon 2.05 mm (from a lower hole to its small flat foot). No rule-23 deviation.
- Smallest piece: hydrogen ball, 32 mm across. Pegs and links are 36 mm long. A half that snaps off a peg would be about 12 mm long: a choking hazard, so pegs and links are looked over before every session.

## Fits
| fit | class | parameters | nominal | at the worst sizes (hole 0.15 mm and peg 0.10 mm off, opposite ways) | adjustable feature |
|---|---|---|---|---|---|
| peg body in the square hole, width | free (+0.35 to +0.50 mm) | `HOLE`, `PEG_W` | 0.50 mm | 0.25 / 0.75 mm | the springs take up the play |
| peg body in the square hole, thickness | free (+0.35 to +0.50 mm) | `HOLE`, `PEG_T` | 0.40 mm | 0.15 / 0.65 mm | the same |
| two bumps at each peg end | spring | `BULGE`, `HOLE`, `SLIT`, `SLIT_L` | each half pushed in 0.25 mm; push 16 N, pull out 5 N, strain 0.9 % | 0.125 mm: 8 N, 2.5 N; 0.375 mm: 24 N, 7.6 N, 1.3 % | the slit: one size fits, so no S/M/L; too loose: one turn of tape |
| link body in the slot, width and thickness | free (+0.35 to +0.50 mm) | `SLOT_W`, `LINK_W`, `SLOT_T`, `LINK_T` | 0.40 mm | 0.15 / 0.65 mm | the springs take up the play |
| two bumps at each link end | spring | `LINK_BULGE`, `SLOT_W`, `BAR_W`, `WEB` | each bar pushed in 0.30 mm; push 15 N, pull out 5 N, strain 0.8 % | 0.175 mm: 9 N, 2.8 N; 0.425 mm: 21 N, 6.8 N, 1.1 % | the two bars; too loose: one turn of tape |

**The bumps are springs, not a press fit.** Together the two bumps overlap the hole by 0.50 mm (peg) or 0.60 mm (link). That is outside the press-fit class (-0.05 to +0.10 mm) on purpose: the halves or bars bend in, the plastic is not squeezed.

Forces are model estimates, not bench-tested. The bumps bend along the printed lines (limit 3 %). The week 1 coupon is not needed: no bought object goes into a hole. The mouths of the holes have no bevel: the lead-in is on the pegs (tip 5.7 mm wide for a 7.0 mm hole).

**The wrong part does not fit** (asserted): a peg is too thick for a slot, a link too wide for a square hole.

## Assembly geometry (checked in `assembly_checks()`)
`pose("water")`, `pose("carbon_dioxide")`, `pose("methane")` give the posed parts of a built molecule, the middle ball's middle at the origin.
1. **A peg goes in 11 mm** and stops at the bottom of the hole. 25 mm still stand out, 1 mm of the slit still shows. In a built molecule 14 mm of peg shows between two balls.
2. **A square peg fits in four ways of turning, all alike.** Turn it until it slips in.
3. **Water and carbon dioxide lie flat, every letter up:** each ball has a flat side opposite its letter, all 11.7 mm below the middle. A letter that looks sideways makes the molecule rock.
4. **Paper on top:** the letters lie 26.7 to 28.7 mm above the table. The paper lies on the balls, its corner on the O, an edge over one H; the other H is 11.8 mm outside.
5. **Methane** stands on three hydrogens, 90 mm tall, whichever three. A push of about 0.75 N at its middle tips it onto the next three (computed as if solid; model estimate, not bench-tested). Nothing can fall far. No part carries a raised load.
6. **It comes apart** by a straight pull on two balls.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip, also in the holes and slits.
2. **Test fit:** a peg into each of the 4 hydrogen balls, a link into both slot oxygens. The ball stays on when you lift the peg.
3. **The day before:** build all three molecules once and take them apart. A loose end gets one turn of sticky tape: nobody has tried this fallback yet.
4. **Too tight?** Clear strings and the first-layer lip from the hole, the slit and the tip. Turn a peg a quarter turn; line a link up with its slot. Then the grown-up stands the ball on the table and presses the peg or link straight down. Still too tight: print that peg or link again, before the next session.

## Print quantities per file
| file | print |
|---|---|
| `hydrogen` | 4 |
| `oxygen_water` | 1 |
| `oxygen_double` | 2 |
| `carbon_four` | 1 |
| `carbon_double` | 1 |
| `peg` | 4 |
| `link` | 2 |

**Optional spare:** one more `peg` (about 1.3 g by the volume model), for the day one snaps. It is not on the plate and not in the 67.0 g; the card uses 4.

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit, one plate.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

**One colour only?** Nothing on the card depends on colour: the letters tell the atoms apart.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-271): no geometry, text or images copied. Bond angles and lengths are facts from the NIST Computational Chemistry Comparison and Benchmark Database, cited by URL in `../model.py`.

## Needs a human
- Print the plate; check that no ball comes loose from its small flat foot and that the roofs of the square holes are clean.
- Peg fit: push and pull each joint ten times. Model: push 9 to 25 N, pull 2 to 9.5 N in 9 of 10 homes. Do the halves keep their spring?
- The untried fallback: one turn of sticky tape round a loose peg end.
- Let a child of 9 push the pegs in and pull them out.
- Nothing here has been made or bench-run yet.
