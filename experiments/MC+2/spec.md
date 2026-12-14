---
exp_id: MC+2
code: MC+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Turn It, Slide It"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.2
filament_grams: 46
source_candidates: [CAND-126]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+2 — Turn It, Slide It

## 1. Concept
A gear meshing with a straight toothed bar (a rack) turns round-and-round motion into straight-line motion, and the bar moves one tooth for every tooth of the gear that passes.
- **6–8:** When you turn the gear, the toothed bar slides in a straight line; turn it the other way and the bar comes back; one whole turn of the small gear always slides the bar the same distance.
- **9–12:** The rack moves the gear's teeth-passed × tooth spacing: one turn of the 15-tooth gear passes 15 teeth × 6.28 mm (module 2: π × 2 mm) ≈ 94 mm, the same as the gear's pitch circumference (π × 30 mm). Half a turn of the 30-tooth gear also passes 15 teeth, so it moves the rack the same 94 mm.

Science note (judge M): the distance is exact for meshing teeth (no slip); a measured 90 or 98 mm is a reading or start-mark error. Force is not taught here.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts the gear on its pin, slides the rack into the guide, turns the knob once, reads where the rack's arrow stops | the same, then predicts and measures the travel for 1 turn of 15T, ½ turn of 30T and 1 turn of 30T (too long for the rack: predicts it will run out) |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 1 pin into the guide board; 2 gear on the pin; 3 slide the rack in until its arrow is at 0; 4 turn the gear's arrow once round, start mark to start mark; 5 read the snail-length marks on the rack; 6 turn back: does it come home? | as 6–8, plus a 3-row table (gear · turns · predicted mm · measured mm), changing to the 30T gear in the second (wider) pin hole |
| prediction form | pick a picture: the rack slides "a little / one snail-length / three snail-lengths" | sentence + reason: "One turn of the 15 gear will slide the rack __ mm, because…" |
| why-it-works | contrast picture: gear teeth "handing over" to the rack teeth one by one + ≤ 2 sentences | Claim–Evidence–Reasoning using the table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (how far), Try It (turn and read), Why It Works. Introduced in MS-1.
- **CER (9–12):** with the child's own table; introduced in MC-1.
- **Productive failure:** 9–12 children usually predict that the bigger 30T gear moves the rack "twice as far for the same half turn" or, the other way, that a full turn of it fits on the rack; the rack runs out at the end stop after 150 mm. 6–8 children usually guess "a little bit"; the rack goes three snail-lengths. Helper tip: "let it surprise you, then ask how many teeth went past".
- **Dialogic prompts:** "Where do the teeth meet?", "How many teeth went past?", "What would happen with a bigger gear?" (MS-1 helper section).
- **Guess-then-Go:** from MS-1.
- **Guided discovery:** steps fully pictured (Arc 1).
- **Snail-lengths:** the rack is marked in 3 cm snail-lengths on one face and mm on the other (MS-1).

## 4. Builds on
- **Earlier episodes:** MC-1: the module-2 gear set (15T and 30T), axle pins and turn-counting from a start mark. MS-1: snail-lengths, estimate then measure.
- **Prerequisites for an optional entry:** MC-1 done; its 15T and 30T gears and two axle pins at hand. Recap in the booklet: "These are your gears from Gear Teeth Count. Line the arrow up with the start mark, just like before."

## 5. Episode premise
Teo finds an old microscope stand in the Hum Room: turning the side knob makes the tube slide up and down. The children print a straight toothed bar for their MC-1 gears to find out how turning can become sliding. Full premise: `content/MC+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** one turn of the 15T gear slides the rack ≈ 94 mm (just over three snail-lengths). Turning back returns it to 0. Half a turn of the 30T gear also gives ≈ 94 mm; a full turn would need ≈ 188 mm and the rack reaches its end stop at 150 mm.
- **Designed expected failure (productive failure):** the 9–12 child predicts that a full 30T turn fits; it hits the end stop. 6–8 predict "a little" and see three snail-lengths.

| symptom | cause | recovery |
|---|---|---|
| Rack jams or clicks | gear on the wrong pin hole (15T uses hole "15", 30T uses hole "30") | move the pin to the hole with the same number as the gear |
| Rack skips a tooth when pushed hard | mesh too loose (printer under-size) | slide the guide's wedge in under the rack (adjustable feature) to lift it into the gear |
| Reading is "94 and a bit" | gear turned past the start mark | stop with the gear arrow on the printed start mark; repeat once |
| Rack sticks in the guide | elephant's-foot lip or over-extrusion | adult trims the first-layer lip; print the rack S variant (0.2 mm narrower) |
| Rack falls out the end | turned past the stop on the return | the end stop catches it at 0; if it is cracked, reprint the guide |

## 7. Time
- **Printing:** ≈ 2.2 h (estimate).
- **Family session:** 6–8: 35 min (≤ 45); 9–12: 45 min (≤ 60).
- **Adult prep:** 5 min: trim lips, test the rack slides freely, find the MC-1 gears and pins.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Rack | module-2 straight rack, 26 teeth, 20° pressure angle, 6 mm face; raised arrow at the 0 end; snail-length marks (every 30 mm) on one side face and mm ticks every 10 mm on the other (debossed, tactile); end stops at both ends | 170 × 14 × 10 | PLA | rack width S/M = 9.8 / 10.0 mm for the guide channel (sliding fit +0.4) |
| Guide board | base with a 10.4 mm channel for the rack, two pin holes at the right height for the 15T (pitch radius 15) and 30T (pitch radius 30) gears, labelled "15" and "30", printed start marks round each hole, a fixed "0" pointer, four feet | 170 × 90 × 8 (lattice) | PLA | pins S/M/L as MC-1 |
| Mesh wedge | slides under the rack to take up mesh slack (adjustable feature) | 60 × 10 × 3 → 1 (taper) | PLA | — |

Reused: MC-1 15T and 30T gears, two axle pins, crank knob.

**Home kit:** ruler ×1 (9–12 check), pencil and paper (table).

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards. Printing is adult-only, ventilated room, children away from the running printer; the adult trims lips before the session.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **Water:** none.
- **Rule 21 (small parts, tools, rotating parts):** all parts ≥ 30 mm (smallest: MC-1 15T gear 34 mm, crank knob 35 mm; wedge 60 mm). Pinch point where gear meets rack: the child turns by the crank knob only, slowly, never with fingers on the teeth. No tools.
- **Rule 22 (Grown-up check):** hazards: fingertip pinch at the mesh; small-part caution for under-3s (gears, pins and knob in the lidded box). Adult: trims, checks the pins snap, asks "how many teeth went past?". Child: builds, turns, reads, records. Clean-up: everything back in the MC-1 gear box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Tecnologia: oggetti e meccanismi, descrivere funzione e funzionamento; Matematica: misura di lunghezze, rapporti (9–12: 15 denti × 6,28 mm).
- **NGSS:** developing and using models (rack-and-pinion as the model of the microscope focus); using mathematics; constructing explanations (CER); 3-5-ETS1-3.

## 11. Licence provenance
- CAND-126 (seed SEED-126): "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1 — licence not verified (seed source); treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** The rack is generated by our own parametric code to the MC-1 module-2 standard; the guide board and wedge are original.
