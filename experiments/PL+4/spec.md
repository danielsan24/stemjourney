---
exp_id: PL+4
code: PL+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Weather Pointer"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 45}
print_hours: 2.4
filament_grams: 50
source_candidates: [CAND-207]
licence_provenance: redesign-from-concept
status: prepared
---

# PL+4 — The Weather Pointer

## 1. Concept
The air around us presses on everything, and that pressure rises and falls a little with the weather; a pot of trapped air with a flexible lid and a long pointer shows those changes, but it also reacts to temperature, so a fair barometer must stay at one temperature.
- **6–8:** not a 6–8 episode (multi-day logging; separating two causes). A younger sibling can be the "pointer reader": each day they say whether the pointer is up or down and draw the weather. The one true sentence for them: "The air outside pushes on the lid; when the push changes, the pointer moves."
- **9–12:** the pot holds a fixed amount of air sealed by a slack cling-film lid. When outside air pressure rises, it pushes the film in, and the pointer's long arm swings one way; when it falls (often before rain), the film bulges out. Warming the pot makes its air expand and pushes the film out too: one degree has about the same effect as a pressure change of a few hectopascals, so the pot must stay in one shaded, steady place. Comparing with the pressure readings from a weather service shows whether the pointer tracks pressure.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: pointer reader and weather drawer, once a day | builds the barometer; does the "warm hands" test; sites it; logs pointer position and the weather service's pressure (hPa) once a day for 7–10 days; plots both |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) up/down + weather picture daily | build → warm-hands test → 7–10 days log → graph |
| prediction form | (sibling) pick a picture: pointer before a rainy day | sentence + reason: "When the pressure falls, the pointer will move __ because…" |
| why-it-works | (sibling) picture: air pushing on the lid | Claim–Evidence–Reasoning with the two-line graph (pointer vs hPa) |

## 3. Pedagogical devices used
- **POE:** predict the pointer's direction → log → explain (introduced MS-1).
- **5E:** episode spine (Explore runs over days).
- **CER (9–12):** with the two-line graph.
- **Productive failure:** on day 1 the barometer sits on a sunny windowsill and the pointer swings all over during the day; Teo's warm hands on the pot do the same in a minute. The pot is reacting to temperature. Moving it to a shaded inside shelf, reading at the same time each day, is the fix (introduced MS-1).
- **Dialogic prompts:** "What else could make the trapped air push out?", "How would you know if the pointer follows the weather?"
- **Guided-discovery fading:** build pictured; the log plan and siting are the child's.

## 4. Builds on
- **Earlier episodes:** PL-1 (the Rooftop arc: recording a changing world with a pointer and a trace); FL-3 (air can be squeezed; trapped air pushes back) and BI-3 (warm air and gas, if done).
- **Prerequisites for an optional entry:** PL-1 done. FL-3 is earlier in the Core and supplies "trapped air can be squeezed" (recapped in one box).

## 5. Episode premise
Signora Rosa says her knee "knows" when rain is coming. Mira wants something better than a knee. The children build a pot barometer with a long printed pointer and log it against the weather for a week. Side-quest off Draw the Shake (the Rooftop). Full premise: `content/PL+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** warm hands round the pot for one minute move the pointer clearly (film bulges out). In a steady shaded spot, over 7–10 days the pointer moves a few millimetres at the tip, mostly in step with the weather service's pressure (typical daily changes 1–10 hPa); a falling trend often comes before rainy weather, but not always. Slow drift from tiny leaks is normal; the log compares changes, not exact numbers.
- **Designed expected failure (productive failure):** a sunny windowsill makes the pointer follow temperature, not pressure.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| pointer swings during the day | temperature changes (sun, heater) | move to a shaded inside shelf away from heaters; read at the same time each day |
| pointer drifts one way for days | slow air leak at the rim | re-seal: tighten the clamp ring, add a band of tape round the rim; re-zero and restart the log |
| pointer doesn't move at all | film stretched tight like a drum | the film must be slightly slack; re-fit with a small dip in the middle |
| pointer sticks | pivot friction | check the pivot pin turns freely; one tape-shim turn less |
| pot crushes or wobbles | soft pot | use the stiffest yoghurt pot; the printed collar stiffens the rim |

## 7. Time
- **Printing:** ≈ 2.4 h (clamp ring with pointer pivot 1.0 h, pointer and pusher 0.5 h, dial stand 0.7 h, label tag 0.2 h). Under the 4 h cap.
- **Family session:** 9–12: 45 min (build and warm-hands test), then 2 minutes a day for 7–10 days.
- **Adult prep:** 5 min: choose a shaded indoor shelf; find a weather service that shows air pressure in hPa (phone weather app or website).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| clamp ring with pivot | screw-down ring that clamps the cling film over the pot's rim (no bolts), with a pivot bracket for the pointer | Ø 90 × 20 | PLA | rim wedge for pots Ø 70–85 (adjustable) |
| pusher disc | Ø 20 disc taped to the film centre with a small post that lifts the pointer's short arm | Ø 20 × 8 (taped to the film, joined to the pointer) | PLA | — |
| pointer | 150 mm lever, pivoted 15 mm from the pusher (≈ 10× magnification at the tip) | 150 × 8 × 4 | PLA | — |
| dial stand | upright scale behind the pointer tip with mm marks and "higher / lower" arrows | 80 × 40 × 120 | PLA | — |
| label tag | clip-on tag: "do not move me" | 40 × 25 × 3 | PLA | — |

All parts print flat without supports; the clamp ring's thread has 45° flanks. Walls ≥ 1.6 mm on the ring and stand.

**Home kit:** a rigid plastic yoghurt pot (dry); cling film; tape; a rubber band; pencil and a log sheet; the phone (weather service).

**Top-up:** none (the source's glass jar, bolts, epoxy and balloon are replaced by a yoghurt pot, a printed screw ring and cling film).

## 9. Safety notes (feeds the Grown-up check)
- **Pressure (rule 20, F12):** the pot is closed at room pressure only; nothing is ever pumped in, heated or squeezed to change its pressure. The only "heating" is hands round the pot for one minute.
- **Heat (F3):** no heaters, hair-dryers or hot water; the pot is kept away from heat.
- **Balloons (F8):** none (cling film membrane).
- **Small parts (rule 21, F13):** the 20 mm pusher disc is taped to the film and joined to the pointer, so it is captive; every other part ≥ 40 mm. Younger children in the house: cling film is kept away from toddlers.
- **Magnets, chemicals, water, batteries, tools, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** helps choose the shelf; finds the weather service; asks "what else could push the film?"
- **What the child does:** builds, tests with warm hands, logs daily, graphs, explains.
- **Clean-up:** after the log, the film is removed and the pot recycled.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — air and its pressure, weather; observing over time; mathematics — reading scales, line graphs.
- **NGSS (K–6 practices):** planning and carrying out investigations (controlling temperature); analysing and interpreting data over time. Content pointer: 3-ESS2-1 (represent data to describe typical weather), K-ESS2-1.

## 11. Licence provenance
- Source candidate CAND-207: hackaday.io "3D printed cute barometer" by Marius Taciuc (https://hackaday.io/project/27500-3d-printed-cute-barometer), licence not stated; Hackaday article (https://hackaday.com/2017/10/27/diy-barometer-its-for-your-health/), ©; Education.com "Barometric pressure" (https://www.education.com/activity/article/barometric-pressure), ©.
- **Redesign from concept: no geometry, text or images copied.** The screw clamp ring, pusher, pointer and dial stand are original designs; the membrane barometer is a public classroom instrument.
