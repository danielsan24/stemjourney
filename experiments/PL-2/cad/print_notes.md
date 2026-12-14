# PL-2 print notes (stage 2A, build run 9, s2a-r9-PL-2)

## Parts

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| stand (foot Ø 52, boss Ø 22, collet for 3-4 mm skewers) | 1 | `out/stand` | 52 × 52 × 26.0 | PLA | foot on the bed, collet up | 0.20 mm | stock (15 %) | 7.7 | 0.22 |
| cap (disc Ø 30, collet) | 1 | `out/cap` | 30 × 30 × 14.0 | PLA | disc on the bed, collet up | 0.20 mm | stock (15 %) | 2.3 | 0.06 |
| scale strip (168 × 30, ticks to 165 mm, notch) | 1 | `out/scale_strip` | 168 × 30 × 3.0 | PLA | flat, marks up | 0.20 mm | stock (15 %) | 13.3 | 0.37 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **23.3 g** (hard cap 90; design ≤ 72) | **0.8 h** (hard cap 5; design ≤ 3.6) |

## Estimates
Every gram and hour here is a model estimate (`tools/check_mesh.py` volume model, no slicer). Nothing was printed or bench-tested in this run. Light tier, far under 72 g / 3.6 h (figures in the table above come from `check_mesh.json`). No shrink pass was needed. Mass sanity (brief §2.7): each estimate is at least 0.25 × solid volume × 1.24 g/cm³ (stand 7.7 ≥ 3.3, cap 2.3 ≥ 0.7, scale strip 13.3 ≥ 4.4).

## Mesh checks
See `check_mesh.json`: every part passes. Rule-23 deviation, `--minwall scale_strip=0.8`: the 5th-percentile thin spots are the lands between the strokes of the cut numbers (3.5 mm digits cut 0.6 mm into a 3.0 mm strip). They are marks, not walls; the strip under every mark is 2.4 mm solid. Structural walls: collet fingers 1.6 mm, foot 3.0 mm, strip 3.0 mm. No supports: the bore step inside the boss is a 45° cone, and the cap is printed disc down.

## Fits

| fit | class | parameters | nominal | at −0.15 / +0.15 | adjustable feature |
|---|---|---|---|---|---|
| skewer in the stand collet (3 mm skewer) | press, 3 fingers | FINGER_BORE = 3.0 − 0.05 = 2.95 (DY-3 slit 0.8, finger 1.6 × 12) | −0.05 (grips) | −0.20 / +0.10 (+0.10 = loose) | none printed: a loose skewer is replaced by another 3–4 mm one (orchestrator decision 3, round 1) |
| skewer in the stand collet (4 mm skewer) | collet opens | fingers open 0.53 mm each | strain 0.88 % | worst (bore 2.80): 0.60 mm, strain 1.00 % (≤ 1.5 % across layers: the stand prints foot down, so the upright fingers bend outward and the bending strain runs across the layer lines; 1.5 % is the project's DY-3 collet allowance, a design limit, not a measured PLA value) | none needed |
| skewer foot in the guide bore | location + bought object | GUIDE_BORE = 4.0 + 0.15 = 4.15, floor at 3.5 mm | 4 mm reaches the floor with 0.15 | 0.00 / 0.30 | none (the floor sets the height) |
| skewer top in the cap collet | press, 3 fingers | CAP_BORE = 2.95, fingers 1.6 × 11 | as the stand | 4 mm worst: strain 1.19 % | none printed: a loose skewer is replaced |
| strip notch round the boss | free | NOTCH_D = 22.0 + 0.40 = 22.4 | 0.40 | 0.25 / 0.55 | none (the strip is pushed against the boss) |

No S / M / L variants (contract `variants: []`): the collet takes the whole 3–4 mm range. Fit gauge: press and free classes of the Week 1 fit coupon (`print/fit_coupon/print_notes.md`), checked at ±0.15 mm. **No tape fallback (orchestrator decision 3, round 1):** a skewer that is loose at the test fit, or under 3 mm (model: 2.5 mm with one turn of tape is 2.65 mm against a 2.95 mm bore and does not grip), is replaced by a new 3–4 mm skewer; the booklet prints no tape fix.

## Assembly geometry
1. The grown-up cuts one skewer to **13 cm** and snips the point off. Pushed down through the stand's collet it rests on the socket floor (3.5 mm above the paper).
2. The cap is pushed onto the top until the skewer meets the disc: the disc's middle is **H = 135 mm** above the paper (130–140 mm with a cut within ±0.5 cm).
3. The stand is placed on the paper near the sunny edge, and two pieces of tape go across the foot edge on the sunny side (foot Ø 52, a rim 15 mm wide outside the boss).
4. The cap's disc casts a round 30 mm shadow at any sun height; the child dots its middle. The shortest dot in any modelled home is 29 mm from the stick (Spain 36 N, June, H 130), outside the 26 mm foot.
5. Reading (9–12): lay the strip with its notch against the boss and its edge across the dot; read the tick at the dot. 0 is the stick axis; ticks every 5 mm from 15 to 165, numbers every 10 from 20 to 160. A dot further than 165 mm is written "more than 165" (model: only in northern France and north-west Spain in late August at 11:30 or 14:30; p98 of all dots ≤ 149 mm).
6. Upright check: stand the strip on its square end beside the stick and compare the stick with the groove; tilt allowed by the collet is at most 0.5°.
7. Raised load: the cap on the stick. Tipping push at the cap's middle with the foot **not** taped: about 0.03 N (model estimate, not bench-tested). Gravity alone is not enough; the tape on the foot is the retention. The cap is held by the collet and pulls off by hand; the skewer pulls out of the stand by hand. Nothing is glued.

## Print quantities per file
| file | qty |
|---|---|
| `out/stand` | 1 |
| `out/cap` | 1 |
| `out/scale_strip` | 1 |

One plate on a 220 mm bed and one on the A1 mini (A1 mini: native fit). Print pack: `dist/print/PL-2/`.

## Printer compatibility
Stock profiles from `print/compatibility.md`, 0.4 mm nozzle, 0.20 mm layers: Bambu Lab A1 "Generic PLA @BBL A1"; Bambu Lab P2S "Generic PLA @BBL P2S"; Prusa CORE One+ "Generic PLA @COREONE HF0.4"; Creality K3 "Generic PLA @Creality K3"; Bambu Lab A1 mini "Generic PLA @BBL A1M" with process "0.20mm Standard @BBL A1M". PLA softens at about 55–60 °C: do not leave the parts in a hot car or in the sun for days.

## Licence
Redesign from concept (CAND-363, spec §11); no outside geometry and no outside numbers in the CAD. The skewer collet sizes are the project's own DY-3 standard.

## Needs a human
- **Slicer run:** slice the plate and record grams and hours (all figures here are model estimates).
- **Bench test (lesson 91):** a 3 mm and a 4 mm skewer in the stand and the cap: each holds upright and pulls out by hand (the booklet replaces a loose or under-3 mm skewer; no tape fix is printed).
- **The 2-minute test fit:** the skewer reaches the floor; the cap sits on the top; the strip's notch fits round the boss.
- **One sunny trial:** the dots stay on one A4 or Letter sheet with the stand 2–3 cm from the sunny edge; the stand does not move with two pieces of tape on the foot.
