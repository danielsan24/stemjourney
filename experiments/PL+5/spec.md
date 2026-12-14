---
exp_id: PL+5
code: PL+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Count the Wind"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.8
filament_grams: 55
mass_model: corrected
mass_at_risk: true
source_candidates: [CAND-359]
licence_provenance: redesign-from-concept
status: prepared
---

# PL+5 — Count the Wind

## 1. Concept
Wind pushes harder on the open mouth of a cup than on its rounded back, so a ring of cups spins, and the stronger the wind, the faster it spins; counting turns measures the wind.
- **6–8:** the wind catches the open cups and pushes them round; in a strong wind we count more turns of the marked cup.
- **9–12:** air pushes harder on a cup's hollow side than on its rounded back, so the rotor turns. Turns per 10 seconds go up with wind speed. Walking with the anemometer on a still day at a known speed (10 m in 10 s = 1 m/s) calibrates it: the cups move slower than the wind (roughly a third to a half of its speed), so the count must be calibrated, not assumed.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | counts the marked cup's turns in 10 s in three places (sheltered corner, open courtyard or garden, an open window indoors), with the adult timing; draws a "wind face" for each | counts in 3–5 places, 3 tries each; calibrates by walking 10 m in 10 s and 10 m in 5 s on a still day; turns counts into rough m/s; compares with the weather service |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 3 places × 1 count | 3–5 places × 3 counts + 2 calibration walks; table and simple chart |
| prediction form | pick a picture: which place has the most turns | sentence + number: "The open courtyard will give __ turns in 10 s because…" |
| why-it-works | contrast picture: wind into an open cup (big push) vs onto its back (small push) + ≤ 2 sentences | Claim–Evidence–Reasoning with their counts and calibration |

## 3. Pedagogical devices used
- **POE:** predict the windiest place → count → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** with counts and calibration.
- **Productive failure:** Pia clips one cup on backwards ("doesn't matter which way"); the rotor wobbles, slows or stops, because one cup now pushes the wrong way. Every cup must face the same way round (introduced MS-1).
- **Dialogic prompts:** "Which side of the cup does the wind push harder?", "Why might the cups go slower than the wind?"
- **Guided-discovery fading:** build pictured; the 9–12 calibration plan is the child's.

## 4. Builds on
- **Earlier episodes:** PL-1 (the Rooftop: measuring something invisible with a moving pointer); DY-1 (three tries, middle value); MS-2 (timing with a clock).
- **Prerequisites for an optional entry:** PL-1 done. Skills: timing 10 s; "three tries, take the middle".

## 5. Episode premise
The weather service says "wind 5 m/s" and Teo asks what that feels like. The children print a cup anemometer with a marked cup and count the wind in different corners of the building. Side-quest off Draw the Shake (the Rooftop). Full premise: `content/PL+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** sheltered corner: few or no turns; open window (indoors, base on the inside sill): some; open courtyard or garden: usually the most where it is away from walls (wind is stronger in open space and higher up, which the story shows on the roof terrace). Calibration walking at 1 m/s gives a small count (often about 5–8 turns in 10 s, fewer if the bearing is stiff), at 2 m/s roughly twice that. Count for 10 s, not longer: above about 3 turns a second the marked cup is too fast to count, so on a very windy day the booklet says "too fast to count = very windy". Counts vary with gusts, so the middle of three tries is used.
- **Designed expected failure (productive failure):** one cup backwards → slow, wobbly rotor.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| rotor spins slowly even in wind | one cup backwards; bearing rubbing | match every cup's arrow to the hub arrow; check the hub's bearing cup sits on the printed pivot tip; rub pencil lead on the tip (dry graphite) |
| rotor wobbles | cup not fully clipped; skewer bent; pivot tip not straight | press cups home; use a straight skewer; the adult re-seats the pivot tip square on the skewer |
| rotor lifts off in a gust | strong gust, base tilted | stand the base level; it is lifted back on; the tip under it is a blunt printed cone, so nothing sharp is exposed |
| lose count | rotor too fast | count only the marked (ridged) cup for 10 s; a partner taps the table at each pass; "too fast to count" is itself a result |
| base tips over | gusty wind | stand a 500 ml water bottle in the base ring; an adult holds the base in strong gusts |
| no turns at all on a still day | no wind | use the calibration walk instead; come back on a breezy day |

## 7. Time
- **Printing:** ≈ 1.8 h, ≈ 55 g on the corrected mass model (plan below). Inside the 72 g / 3.6 h design target, so no shrink pass is needed (HUMAN_DIRECTIVES 9).
- **Mass plan (corrected model, re-planned after SET round 4, judge F; the earlier spec estimate 56 g / 2.6 h was pre-correction, ≈ 70 g / 3.2 h on the corrected model, and had no pivot tip).** Per part, 0.85 mm skin + 20 % infill, 8 mm³/s, + 0.15 h per plate (`tools/check_mesh.py` model on simplified part solids, `scratch/js5/mass157.py`; CAD must confirm):
  - rotor hub: Ø 24 × 26 body with a blind bearing cup (Ø 8 × 22) and four 8 × 6 arms ending in clip lugs, span 64 mm (≈ 160 mm with cups): ≈ 10.1 g, 0.28 h.
  - cups ×4: half-spheres Ø 45, wall 1.2 mm (not load-bearing), with clip socket: ≈ 5.7 g, 0.16 h each, ≈ 22.8 g, 0.64 h.
  - pivot tip (new): Ø 10 × 23 sleeve glued on the blunt skewer end, 60° cone with a rounded tip: ≈ 1.1 g, 0.03 h.
  - base: cross foot (bars 120 × 12 × 4 and 80 × 12 × 4) instead of a solid plate, Ø 14 × 40 skewer boss that is also the carrying handle, open bottle ring (ID 66, wall 1.6 mm, 20 mm high): ≈ 21.1 g, 0.59 h.
  - total ≈ 55.1 g, ≈ 1.54 h + 2 plates (base + tip; hub + cups) ≈ 1.8 h (≤ 72 g, ≤ 3.6 h).
- **Family session:** 6–8: 35 min; 9–12: 45 min (a breezy day; calibration on a still day or in a long hallway).
- **Adult prep:** 15 min (+ glue set, ≈ 1 h or the evening before): cut one skewer to 150 mm and snip off the point (blunt, as in every Core skewer); glue the printed pivot tip on the blunt top end with white glue; push the blunt bottom end into the base socket; check the courtyard, garden or open window is safe to use.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| rotor hub with bearing cup | hub with four arms and a closed internal bearing cup that sits on the printed pivot tip (no skewer point anywhere) | Ø 24 × 26 body, span 64 | PLA | bearing cup bore S/M/L |
| pivot tip | printed sleeve glued onto the blunt skewer top, ending in a 60° cone with a rounded tip that the rotor turns on | Ø 10 × 23 | PLA | skewer bore Ø 3–4 mm + tape shim |
| cups (×4) | half-sphere cups Ø 45 (wall 1.2 mm) that clip onto the arms, the clip fits either way, so the child must match the moulded arrow on each cup to the arrow on the hub; one cup has raised ridges to mark it for counting (not colour-coded) | Ø 45 × 25 | PLA | clip key with a tape-shim lip (adjustable) |
| base | cross-foot stand with a skewer socket boss (also the handle for the calibration walk) and an open ring for a water bottle as ballast | 120 × 80 × 43 | PLA | skewer socket for Ø 3–4 mm + tape shim |

Span with cups ≈ 160 mm. All parts print without supports: cups print mouth-down (dome up, 45° max overhang at the rim handled by a chamfer). Walls ≥ 1.6 mm on hub, pivot tip and base; cups 1.2 mm (not load-bearing).

**Home kit:** 1 wooden skewer (adult-cut, point snipped off); white glue; a 500 ml water bottle (ballast); the phone stopwatch or a clock; string marked at 10 m, or 10 big steps measured with a ruler; pencil and paper.

**Top-up:** none (the source's needle and nail pivot are replaced by a printed pivot tip on a blunt skewer, inside an enclosed bearing cup).

## 9. Safety notes (feeds the Grown-up check)
- **Sharp point (F14):** none. The adult snips the skewer's point off before the session (blunt, as in every Core skewer); the rotor turns on a printed PLA cone tip glued on the blunt end, inside the hub's closed bearing cup. If a gust or a knock lifts the rotor off, only the blunt printed tip shows.
- **Rotating parts (F15):** light plastic cups at modest speed; faces stay back; nobody stops the rotor with fingers while it spins fast.
- **Outdoors and heights:** done in a courtyard, garden or at an open window indoors; never on a real roof or near a balcony edge (the roof terrace is in the story only). At an open window the anemometer stays on the inside sill and nobody leans out. In the courtyard keep away from traffic. Calibration walks are done on a clear path, not on stairs.
- **Small parts (rule 21, F13):** all child-handled printed parts ≥ 45 mm; the 10 mm pivot tip is glued onto the skewer by the adult and covered by the hub in use. Younger children in the house: keep the skewer base boxed.
- **Magnets, heat, chemicals, water (closed ballast bottle only), pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** snips the skewer point, glues the pivot tip and assembles the base; supervises outdoors and at the window; times; asks "which side does the wind push harder?"
- **What the child does:** clips cups, carries the anemometer, counts, calibrates, records.
- **Clean-up:** rotor off, everything in its box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — weather, air in motion; instruments and measurement; mathematics — counting, rates, simple calibration.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing data; using mathematics. Content pointer: 3-ESS2-1 (weather data), K-ESS2-1.

## 11. Licence provenance
- Source candidate CAND-359: COSI Columbus "Catch the wind" via Howtosmile (https://www.howtosmile.org/resource/catch-wind), © COSI, all rights reserved; Meteored article (https://www.meteored.com.ar/noticias/ciencia/dia-del-nino-ideas-juegos-juguetes-caseros-aprender-ciencia-jugando-reciclado-domingo-regalo-ninez.html), ©.
- **Redesign from concept: no geometry, text or images copied.** The cup anemometer is a public 19th-century instrument; the keyed cups, hub with bearing cup, pivot tip and base are original designs.
