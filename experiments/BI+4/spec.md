---
exp_id: BI+4
code: BI+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Pulse Pointer"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 1.2
filament_grams: 26
source_candidates: [CAND-295]
licence_provenance: redesign-from-concept
status: prepared
---

# BI+4 — The Pulse Pointer

## 1. Concept
Each heartbeat sends a push of blood along the arteries that you can feel at the wrist, and a light lever makes that tiny push into a big, countable wiggle; after exercise the heart beats faster.
- **6–8:** with the pointer resting on the wrist, the straw tip jumps with every heartbeat; after hopping, it jumps faster.
- **9–12:** the heart squeezes blood out in pulses; each pulse makes the artery wall bulge slightly. A lever with a short arm on the wrist and a long straw arm magnifies that tiny movement. Counting for 15 seconds and multiplying by 4 gives beats per minute. Working muscles need more oxygen, so after exercise the heart rate rises, then falls back as you rest.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | finds the pulse spot with the adult's help, rests the cradle and pointer on the wrist, counts the jumps while the adult times 15 s; hops 20 times and counts again | counts 15 s × 4 at rest, right after 30 star jumps, and every minute for 4 minutes of recovery; graphs the recovery; tests the lever with a short and a long straw |
| reading | read-aloud by the adult | reads alone |
| steps the child does | rest count + after-hops count | rest + exercise + 4 recovery counts; short vs long straw |
| prediction form | pick a picture: the pointer jumps faster, slower or the same after hopping | sentence + number: "After jumping my heart rate will be about __ because…" |
| why-it-works | contrast picture: resting (slow wiggles) vs after hopping (fast wiggles) + ≤ 2 sentences | Claim–Evidence–Reasoning with their recovery graph |

## 3. Pedagogical devices used
- **POE:** predict the after-exercise rate → count → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the recovery graph.
- **Productive failure:** the first placement is on the middle of the wrist and the pointer doesn't move; the pulse is on the thumb side. Finding the spot (with fingers first) is the fix (introduced MS-1).
- **Dialogic prompts:** "Why does the long straw wiggle more?", "Why would muscles need the heart to go faster?"
- **Guided-discovery fading:** placement is pictured; the 9–12 recovery plan is open.

## 4. Builds on
- **Earlier episodes:** BI-1 (looking closely at living things); BI-4 (Listen to Your Heart) if done; MS-1 (a balance beam on a pivot, the lever idea).
- **Prerequisites for an optional entry:** BI-1 and MS-1 done. Skills: counting with a timer; the pivot from the balance (recapped in one box).

## 5. Episode premise
Signor Aldo's watch beeps at him to "check your pulse", and he asks Teo what a pulse is. Teo can't feel his own. The children print a wrist cradle and a straw pointer that makes each heartbeat visible. Side-quest off A Drop that Magnifies (living things up close). Full premise: `content/BI+4/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** at rest, children aged 6–12 usually count about 70–110 beats per minute; after 30 star jumps it rises noticeably (often by 30–60 beats per minute), then falls back over a few minutes. The long straw shows a bigger wiggle than the short one, with the same count. Each family uses its own numbers; there is no "right" heart rate in the booklet.
- **Designed expected failure (productive failure):** wrong spot → no wiggle.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| pointer doesn't move | not over the artery | feel with two fingers on the thumb side of the wrist first; move the cradle foot there |
| pointer twitches randomly | hand or arm moving | rest the arm flat on the table on the cradle; keep still; breathe normally |
| pointer jumps but very small | foot pressing too hard or too lightly | adjust the foot height wedge one click at a time |
| count much too high | counting twice per beat (up and down) | count only the "up" jumps |
| straw keeps falling off | straw loose in the socket | use the S/M/L sleeve that grips; or a tape turn |

## 7. Time
- **Printing:** ≈ 1.2 h (wrist cradle with height wedge 0.7 h, pivot pointer arm with foot 0.3 h, scale fan 0.2 h). Under the 4 h cap.
- **Family session:** 6–8: 30 min; 9–12: 40 min.
- **Adult prep:** none beyond checking the straw fits.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| wrist cradle | curved rest for the forearm, with a bridge over the wrist that carries the pivot and a height wedge for the foot (adjustable) | 90 × 60 × 40 | PLA | — |
| pointer arm with foot | lever on a captive pivot pin: a short arm (10 mm) ends in a flat foot that rests on the pulse spot; the long side holds a straw socket | 50 × 15 × 15 (pinned captive into the cradle) | PLA | straw socket S/M/L = straw ladder #3/#4/#5 + tape shim |
| scale fan | flat fan behind the straw tip with lines every 2 mm so wiggles are easy to see | 70 × 40 × 2 | PLA | — |

All parts print flat without supports; the pivot pin is printed in place with a 0.4 mm clearance (print-in-place), so it is captive. Walls ≥ 1.6 mm on the bridge.

**Home kit:** 2 straws (one full, one cut to half by the adult); tape; the phone stopwatch or a clock; pencil and paper.

**Top-up:** none (the source's modelling clay and toothpick are replaced by a printed lever with a blunt straw).

## 9. Safety notes (feeds the Grown-up check)
- **Exercise:** star jumps or hops only on a clear, non-slip floor, away from furniture; anyone with a heart or breathing condition, or who feels dizzy, skips the exercise part and counts a partner's pulse instead. Stop if anyone feels unwell.
- **Body contact:** the foot is a flat, rounded printed pad; no pins, no toothpicks, nothing sharp against the skin. No pressing hard on the wrist.
- **Small parts (rule 21, F13):** the pointer arm is pinned captive in the cradle; the cradle is 90 mm. Younger children in the house: straws are fine; nothing small is loose.
- **Health information:** this is a science activity, not a medical test; no number is "good" or "bad", and results are not compared between children.
- **Magnets, heat, chemicals, water, pressure, batteries, tools (the adult cuts the half straw), launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** helps find the pulse; times; keeps the exercise safe; asks "why would muscles need a faster heart?"
- **What the child does:** places the pointer, counts, exercises, records, graphs.
- **Clean-up:** wipe the cradle; put the straws away.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — the human body (circulation), health and movement; mathematics — counting, multiplication (×4), graphs over time.
- **NGSS (K–6 practices):** planning and carrying out investigations; using mathematics; analysing data. Content pointer: 4-LS1-1 (internal structures and function); levers as a pointer to 3–5-ETS1.

## 11. Licence provenance
- Source candidate CAND-295: TeachEngineering "The Beat Goes On" (https://www.teachengineering.org/activities/view/cub_human_lesson05_activity2), free educational use (not an allowed open licence for adaptation); WGBH "Drinking-straw pulse measurer" via Howtosmile (https://www.howtosmile.org/resource/drinking-straw-pulse-measurer), all rights reserved.
- **Redesign from concept: no geometry, text or images copied.** The wrist cradle, captive lever and scale fan are original designs; using a light lever to see a pulse is a public classroom idea.
