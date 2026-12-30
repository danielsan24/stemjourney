# PL+1 Stars on the Ceiling: print notes

The parametric source is `pl_plus_1.py` (build123d). Meshes are in `out/`, previews in `out/preview/`, mesh checks in `check_mesh.json`. Machine-readable: `parts.json`, `features.json` (named points for the pictures, in the coordinates of the files), `oracle.json` (every number the card may quote), `assembly_checks.json`.

The stock 0.20 mm PLA profile is enough: nothing to change, no supports, no brim. **Black or another very dark filament.** Leave the parts as they lie on the plate: the star box is upside down.

| part | qty | file | size (mm) | filament | orientation | layer | infill | est. g (each) | est. h (each) |
|---|---|---|---|---|---|---|---|---|---|
| star box | 1 | `out/star_box` | 114 × 114 × 78.0 | PLA | star plate on the bed, open side and feet up: upside down | 0.20 mm | stock (15 %) | 49.4 | 1.38 |
| thick star box (optional reprint: 1.2 mm of plastic round every hole; only if a thin spot tears or has gaps) | 0 | `out/star_box_thick` | 114 × 114 × 78.0 | PLA | star plate on the bed, open side and feet up: upside down | 0.20 mm | stock (15 %) | 49.5 | 1.39 |
| cap | 1 | `out/cap` | 44 × 44 × 2.0 | PLA | flat side on the bed, funnel up: as in use | 0.20 mm | stock (15 %) | 3.5 | 0.10 |
| **episode total** (1 plate, +0.15 h each) | | | | | | | | **52.9 g** (hard cap 90; design ≤ 72) | **1.63 h** (hard cap 5; design ≤ 3.6) |

## Estimates
**48.2 g, 1.7 h** (OrcaSlicer, Bambu Lab A1, stock profile; `release/slicer.json`: 48.2 g, 1.66 h): one plate on a 220 mm bed, one on a 180 mm bed. Sliced, not made yet. The table above is the volume model, a rough check only.

## Mesh checks (`check_mesh.json`)
- Both parts pass: closed mesh, one body, no overhang over 45°, no bridge. The feet widen upwards at 42° from upright while they print.
- **Walls:** 1.2 mm, except in three places, all beside light holes, where nothing loads the plastic:
  1. **Star plate, round every hole: 0.8 mm** (`SKIN`), in a round spot 5 mm wide at a star and 11 mm at the ring; mesh check with `--minwall star_box=0.8`. Reason: a thicker plate shades slanting light.
  2. **Cap, the lip at its hole: 0.8 mm** (`SKIN`), at the bottom of the funnel. Reason: the same; the rest of the cap is 2 mm. The lip is torn or ragged? Print the cap again (about 3.5 g) and use the new one: a ragged hole lets a wider light through.
  3. **Star plate, between two neighbouring holes of the ring: 1.0 mm** (`RING_PITCH` minus `HOLE_D`, 2.6 − 1.6 mm). Reason: holes further apart are no smudge without the cap (3.6 mm apart: the change shows in 66 % of simulated homes, not 91 %).
- **The way out: `star_box_thick`,** the same box from the same parameters with 1.2 mm of plastic everywhere: no thin spots, and the ring's holes 2.8 mm from middle to middle (`RING_PITCH_THICK`), so 1.2 mm between two neighbours (`web_in_ring_thick_box_mm`). It passes the mesh check without a wall override. Print it (`fit_variants.3mf` or `single_parts/`, about as much filament and time as the star box) and use it instead if the thin spots of the star box tear or come out with gaps. What it costs, with the same cap: the furthest star shows in 83 % of simulated homes instead of 88 %, and the change of the ring in 86 % instead of 91 %, because holes further apart run together a little less without the cap (model estimates, `expected.md`).
- `"sliced": false` in `check_mesh.json` and in `out/bed_180mm/plates.json` belongs to the volume model and the plate layout, which slice nothing. The slicer run is `make slice EP=PL+1`, with its result in `release/slicer.json`.
- Sizes: star box 113.6 × 113.6 × 78 mm (86.4 mm square without its feet), cap 44 mm across and 2 mm thick. Nothing is a small part.

## Fits
| joint | class | parameter(s) | nominal | at −0.15 mm | at +0.15 mm | adjustable feature |
|---|---|---|---|---|---|---|
| phone under the two short walls | free, bought object | `GAP`, `PHONE_T`, `BUMP`, `CAP_T` | 20 mm; 1.0 mm free over a 13 mm phone with case, a 4 mm camera bump and the 2 mm cap | 0.85 mm free | 1.15 mm free | take the phone out of its case. A bare phone still touches? Lay one same strip of card, about 1 mm thick, under the whole length of both long walls and their feet. Then check, torch off: the box does not wobble when you touch its top. Then in the dark: no light under the long walls. It wobbles or leaks? Use another phone |
| light holes, box and cap | free, only light goes through | `HOLE_D`, `CAP_HOLE_D` | 1.6 mm | 1.45 mm | 1.75 mm | a straightened paper clip opens a closed hole |

Nothing is pressed, clipped, glued or screwed between printed parts, so there are no S / M / L variants. **The fit coupon is not needed for this card.** The model lets small holes come out 0.05 to 0.35 mm too narrow.

## Geometry for the card (checked in `assembly_checks()`)
1. In use the star plate is on top. Two long walls stand on the table; two short walls end 20 mm above it. The phone lies on its screen and slides under the short walls. The corner between the short walls has no leg: the phone passes there.
2. The two long walls run on 26 mm past the box as feet. The weight lies 19.8 mm inside the line between the feet: the box tips at 22.6°, or when about 0.12 N pushes its top edge (about the weight of 12 g; model estimate, not bench-tested). It is light: hold it by a long wall while the phone slides.
3. The torch must be 10 to 40 mm from the phone's nearer long edge and 10 to 38 mm from its short edge (32 phones posed, 64 to 80 mm wide, 7 to 13 mm thick, assumed sizes). **Which short wall:** a phone whose torch is near its other long edge has up to 70 mm of its width on the far side of the torch, and that does not fit beside a long wall 42 mm away. It goes in under the other short wall, its wide side under the first one. All 32 mirrored phones were posed too: 16 fit under the first short wall, all 32 under the other (`mirrored_phones_posed` in `assembly_checks.json`).
4. 14 holes: seven stars and a ring of seven (one in the middle, six round it, 2.6 mm from middle to middle). The seven stars keep the true shape of the Plough, 40 mm long. It is right way round for a viewer who looks up from below, so it is mirrored when you look down on the box.
5. The cap lies flat side down on the camera bump, funnel up, its hole over the middle of the torch. Two strips of tape go over the rim, none on a camera lens. The cap reaches 22 mm from its hole, so it stands out past the phone when the torch is nearer to an edge than that: tape the sides that lie on the phone, or fold the tape round its edge.
6. The bare torch shines only inside the box. Light that leaves under the short walls stays under 16° above the table.

## After printing (adult)
1. Pull off strings and any sharp first-layer lip.
2. Hold the box in front of white paper, never towards the sun, and count 14 open holes. Open a closed one with a straightened paper clip. Look through the cap's hole.
3. **Test fit**, torch off: cap over the torch, phone under the short walls until the torch is under the middle of the box. Nothing touches. The phone stops at a long wall? In under the other short wall; remember which one works.
   A thin spot round a hole is torn or has gaps? Print `star_box_thick`.
4. **The evening before:** try both looks in the dark room.

**One colour only?** Yes, and it must be very dark. In a pale box the walls glow.

## Print quantities per file
| file | print | when |
|---|---|---|
| `star_box` | 1 | always |
| `cap` | 1 | always |
| `star_box_thick` | 0 (1 in `fit_variants.3mf`) | only if a thin spot of the star box is torn or has gaps |

## Printer compatibility
Stock profiles: Bambu Lab A1 **Generic PLA @BBL A1**; P2S **Generic PLA @BBL P2S**; A1 mini **Generic PLA @BBL A1M**; Prusa CORE One+ **Generic PLA @COREONE HF0.4**; Creality K3 **Generic PLA @Creality K3** (`print/compatibility.md`). A1 mini: native fit.

**Sliced for this card** (OrcaSlicer): the A1, P2S and A1 mini profiles; every plate loads and slices. The Prusa and Creality profiles are named from the compatibility list and were not sliced for this card.

## Licence
Original design. Apache-2.0, The StemJourney contributors. Redesign from concept (CAND-046): no geometry, text or images copied. Positions of the seven stars (right ascension and declination, projected to a flat plane, turned and scaled): Wikidata contributors, CC0-1.0, read 2026-12-29:
https://www.wikidata.org/wiki/Q13084 (Dubhe), https://www.wikidata.org/wiki/Q13096 (Merak), https://www.wikidata.org/wiki/Q13099 (Phecda), https://www.wikidata.org/wiki/Q850779 (Megrez), https://www.wikidata.org/wiki/Q13091 (Alioth), https://www.wikidata.org/wiki/Q66477109 (Mizar), https://www.wikidata.org/wiki/Q13093 (Alkaid).

## Needs a human
- Slice the plate with the Prusa CORE One+ and Creality K3 profiles.
- Print the plate. Are the 0.8 mm spots round the holes whole? Are all 14 holes and the cap's hole open, and how wide are they?
- Measure the bright patch of a few phone torches (the model assumes 2.2 to 6 mm) and their light on the ceiling (assumed 15 to 50 lm).
- Do both looks in a dark room: is the ring a smudge first, and seven dots with the cap?
- Try the scrap of white paper on a phone with a very small torch, with the stars on paper 30 cm above the box.
- Leave the torch on for 5 minutes under the cap: does anything get warm?
- Slide the phone in and out: does the box stay on its feet?
- Nothing here has been made or bench-run yet; all numbers are model estimates.
