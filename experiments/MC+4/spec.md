---
exp_id: MC+4
code: MC+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Two Wheels, Two Speeds"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 60}
print_hours: 2.2
filament_grams: 62
mass_model: corrected
source_candidates: [CAND-138]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# MC+4 — Two Wheels, Two Speeds

## 1. Concept
A differential is a gear box that drives two wheels from one input but lets them turn at different speeds, so that on a corner the outside wheel can go further than the inside wheel; the average of the two wheels' turns always equals the turns of the input.
- **6–8:** Not a target band. A younger sibling can push the cart round the paper circle and watch which wheel's flag goes round more.
- **9–12:** With the input (the carrier) turned once: both wheels free and equally loaded → each turns once; one wheel held → the other turns twice; carrier held → turning one wheel forwards turns the other backwards by the same amount. Rule: left turns + right turns = 2 × carrier turns.

Science note (judge M): the rule is kinematic (it counts turns) and holds for any load; which wheel actually turns more depends on what the wheels touch, which is why one wheel spinning on ice gets "all the turns". The device is a spur-gear differential (two sun gears and one meshing pinion pair), not the bevel-gear type in most cars; the turn rule is the same, and the booklet says both kinds exist.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not a target band; a younger sibling pushes the finished cart round the circle and says which flag went round more | assembles the differential from the adult-closed carrier, runs three turn tests, rolls the cart round a corner, finds the rule |
| reading | read-aloud by the adult (sibling part only) | reads alone |
| steps the child does | push the cart slowly round the drawn circle | 1 put the carrier (closed by the adult) between the frame's two arms; 2 push each output shaft through a frame bearing and a wheel into the carrier until it clicks; 3 tyres (rubber bands) on the wheels; 4 flags on wheels and carrier; 5 Test A (frame lying flat on the table): carrier 1 turn by the knob, both wheels free; 6 Test B: hold the left wheel; 7 Test C: hold the carrier, turn the left wheel once; 8 stand the cart on its wheels, push a pencil into the frame socket as a handle, roll round a 30 cm circle and count each wheel's turns |
| prediction form | (sibling) pick: "outside wheel / inside wheel / same" | sentence + reason for Test B: "If I hold one wheel, the other will turn __ times, because…" |
| why-it-works | (sibling) picture: big circle and small circle path | Claim–Evidence–Reasoning using the 3-row test table and the circle count |

## 3. Pedagogical devices used
- **POE:** each test is predicted, observed, explained. Introduced in MS-1.
- **CER (9–12):** introduced in MC-1.
- **Productive failure:** almost every child predicts Test B gives "zero" or "one" turn for the free wheel; it turns twice. In the circle test, many predict "both wheels the same, they're on one axle".
- **Dialogic prompts:** "Where did the held wheel's turn go?", "What do the little gears inside do when one side stops?", "Why would a car need this?"
- **Guided discovery:** Tests A–C are pictured; the circle test and the rule are open ("find a rule that fits all your rows").

## 4. Builds on
- **Earlier episodes:** MC-1: gear ratio by counting turns with flags and start marks, opposite turning of meshed gears, an idler gear changing direction. MA-1 (if done): rolling distance per turn (π × diameter); not required.
- **Prerequisites for an optional entry:** MC-1 done; the child can count turns with a flag and knows meshed gears turn opposite ways. Recap in the booklet: "In Gear Teeth Count the middle gear flipped the direction. Inside this box, little gears do that too."

## 5. Episode premise
Pia's toy cart, built for the Hum Room floor, has both back wheels glued to one stiff axle; every time it turns a corner one tyre squeaks and skids. The children print a gear box that lets the two wheels share one push but turn at different speeds. Full premise: `content/MC+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** Test A: 1 and 1. Test B: held wheel 0, free wheel 2. Test C: the other wheel turns once backwards. Circle (wheel track 90 mm, circle radius 30 cm to the middle): the outer wheel turns about 1.35 times for every 1 turn of the inner wheel (radii 345 and 255 mm), with no skid.
- **Designed expected failure (productive failure):** the Test B prediction (0 or 1) fails, and the solid-axle comparison: the child first rolls the cart with the "lock pin" in (it locks carrier to one wheel, making a solid axle) and hears/sees the skid on the corner, then removes it.

| symptom | cause | recovery |
|---|---|---|
| Nothing turns / jams | an output shaft is not fully seated in its sun gear (the D-flat is misaligned) | pull it out, turn it until the flat lines up, push until it clicks |
| Wheels turn but slip on the shafts | press fit loose (printer oversize) | one tape wrap on the shaft end (adjustable feature) or print the S wheel hub |
| Grinding or one "lump" per turn | carrier halves not fully closed (adult step) | adult presses the halves together until the snap tabs click; glue only after the test spin |
| Test B gives 1.8 turns | held wheel slipped, or counting error | hold the wheel by its rim, not the flag; count by flag passes at the pointer; repeat |
| Cart skids even without the lock pin | high friction in the frame bearings or carrier | one drop of cooking oil on each shaft (adult); check the frame's foot tabs point up, off the floor, for the circle test |

## 7. Time
- **Printing:** ≈ 2.2 h, 62 g on the corrected mass model (Q-009). The pre-Q-009 plan (74 g, 3.7 h) re-estimates to about 92.5 g, 4.51 h. Re-planned (shrink pass, §8): module 1.25 gears in a Ø 58 carrier, one pinion pair, the stand and cart handle merged into one axle frame. Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s; gears at 0.12 mm layers, time × 1.67):
  - carrier halves (×2): Ø 58 × 12 drums, 2 mm end disc with three 8 × 14 windows, 1.6 mm wall with six 8 × 8 windows, one pinion post, shaft hub, knob boss; volume ≈ 8.8 cm³, area ≈ 109 cm² → 2 × 10.9 g = 21.7 g, 0.6 h
  - pinions (×2): m 1.25, 12 teeth, Ø 17.5 × 12 → 2 × 1.6 g = 3.2 g, 0.15 h
  - sun gears (×2): m 1.25, 16 teeth, Ø 22.5 × 6, D-flat bore → 2 × 1.4 g = 2.8 g, 0.13 h
  - output shafts (×2): Ø 8 D-flat × 50 → 2 × 1.8 g = 3.5 g, 0.1 h
  - wheels (×2): Ø 70 rim 3 × 5 mm with tyre groove, 1.6 mm web with four windows, hub → 2 × 8.1 g = 16.3 g, 0.46 h
  - axle frame (×1): 120 × 10 × 4 crossbar, two 44 mm arms with bearing rings, three pointers, two foot tabs, pencil socket; volume ≈ 13 cm³, area ≈ 112 cm² → 12.6 g, 0.35 h
  - lock pin (×1): 40 × 6 × 6 → 1.2 g, 0.03 h
  - plate overhead (2 plates: gears at 0.12 mm, the rest at 0.2 mm) 0.3 h. Total 61.4 g, 2.13 h (rounded to 62 g, 2.2 h); walls ≥ 1.6 mm on carrier, shafts and frame, ≥ 1.2 mm elsewhere.
- **Family session:** 9–12: 60 min (≤ 60). Younger sibling: the 10-minute circle test only.
- **Adult prep:** 20 min: trim lips; put the two pinions on their posts and the two sun gears in their seats, close the carrier halves until they click (the four small gears are then captive); spin-test; draw a 30 cm-radius circle on a large sheet of paper or tape the floor.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared. The plan is 86 % of the 72 g target.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Carrier halves ×2 | closed drum Ø 58 with one pinion post each, viewing windows ≤ 8 mm wide (too small for fingers), snap tabs, a raised start arrow, a 4.5 mm knob hole at r = 20 and a lock-pin hole at r = 15 on the left face; once closed, the pinions and sun gears are captive | Ø 58 × 12 each | PLA (load-bearing ≥ 1.6) | — |
| Pinions ×2 | module 1.25, 12 teeth, Ø 17.5 × 12, one meshing pair; captive inside the closed carrier (adult-assembled) | Ø 17.5 × 12 | PLA | post fit +0.4 (free) |
| Sun gears ×2 | module 1.25, 16 teeth, Ø 22.5 × 6, D-flat bore for the output shaft; captive inside the carrier | Ø 22.5 × 6 | PLA | D-bore location fit |
| Output shafts ×2 | Ø 8 D-flat shafts that pass through the frame bearing and the wheel into the sun gear | 50 × Ø 8 | PLA | run in 8.45 bores |
| Wheels ×2 | Ø 70 rims (larger than the carrier, so the cart rolls) with a tyre groove (rubber band), windowed web, flag arrow, D-flat hub, lock-pin hole on the left wheel | Ø 70 × 8 | PLA | hub S/M (press fit), tape shim (adjustable feature) |
| Axle frame | one part for both jobs: lying flat it is the test stand (wheels and carrier clear the table, pointers at each wheel and the carrier); on its wheels a pencil in its socket makes it the cart handle | 120 × 50 × 16 | PLA (load-bearing ≥ 1.6) | bearings 8.45 |
| Lock pin | 40 mm pin through the left wheel into the carrier: locks them together (solid-axle comparison) | 40 × 6 × 6 | PLA | — |

Reused: MC-1 crank knob.

Episode total: **≈ 62 g, ≈ 2.2 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 92.5 g, 4.51 h → 62 g, 2.2 h. Tried and kept: module 1.25 gears (carrier Ø 72 → Ø 58), one pinion pair instead of two (the turn rule needs only one pair; the second shared load a hand-turned model does not have), the stand and cart handle merged into one axle frame, the 40 mm crank arm replaced by a knob hole on the carrier face, windows in the carrier and wheel webs, shafts 80 → 50 mm. Wheels grow from Ø 60 to Ø 70 so they are larger than the carrier and the cart can roll (the old Ø 72 carrier was larger than its Ø 60 wheels). Tried and rejected: module 1.0 gears (teeth too fine for a child to handle) and card wheels (no tyre groove). Under the design target.

**Home kit:** rubber bands ×2 (tyres); paper flags ×3 and tape; a large sheet of paper or tape on the floor for the 30 cm circle; ruler; pencil and paper; optional: 1 drop of cooking oil (adult).

**Top-up:** none. (The source is all-printed and needs no extra hardware; this redesign keeps that.)

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no listed hazards; an optional drop of cooking oil (adult). Printing is adult-only, ventilated, children away from the printer.
- **Rule 18 (magnets):** none. **Rule 19 (batteries):** none. **Rule 20 (pressure):** none. **Water:** none.
- **Rule 21 (small parts, tools, rotating parts):** the two pinions (Ø 17.5 mm) and two sun gears (Ø 22.5 mm) are under 30 mm: the adult places them and closes the carrier before the session, after which they are captive behind windows ≤ 8 mm wide; if the carrier is ever opened, the adult does it and counts four gears back. All other parts ≥ 40 mm. Pinch points are inside the closed carrier. The wheels are turned slowly by hand. No tools for the child.
- **Rule 22 (Grown-up check):** hazards: small parts (pinions, sun gears) during adult assembly; younger children in the house: keep spare gears in a closed pot out of reach. Adult: assembles and closes the carrier, draws the circle, applies oil if needed. Child (9–12): builds the rest, runs the tests, records; younger sibling pushes the cart. Clean-up: store the closed differential in the lidded box; never leave the small gears loose.

## 10. Curriculum fit
- **Indicazioni Nazionali:** Tecnologia: meccanismi di trasmissione, smontare e rimontare oggetti; Matematica: relazioni tra grandezze, media (left + right = 2 × carrier); misura di circonferenze.
- **NGSS:** developing and using models (the differential as a model of a car's axle); analysing and interpreting data (finding a rule from three tests); using mathematics; constructing explanations (CER); 3-5-ETS1-3.

## 11. Licence provenance
- CAND-138 (seed SEED-138): "Public-Domain Differential", https://www.printables.com/model/928398-public-domain-differential — the title says "public domain", but the research did not confirm a public-domain statement on the page (seed source; GUIDANCE §8 accepts public domain only when stated explicitly with its URL), so it is treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** This is a spur-gear differential (a different gear type from the source's crown-gear design), generated by our own parametric code.
