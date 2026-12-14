---
exp_id: LO+5
code: LO+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Push-Stick Logic Gates"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 50}
print_hours: 2.0
filament_grams: 66
mass_model: corrected
source_candidates: [CAND-404]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# LO+5 — Push-Stick Logic Gates

## 1. Concept
A logic gate turns yes/no inputs into a yes/no output by a fixed rule, and simple levers and bars can do it: a pivot makes NOT (pushing in makes the output go down), a crossbar makes OR (either input lifts the output), and the children design AND.
- **6–8:** not a 6–8 episode (truth tables and designing a gate). A younger sibling can push the input sticks while the older child calls "up!" or "down!" for the output. The one true sentence for them: "The box follows a rule: push here, and that one moves."
- **9–12:** a stick pushed up means 1, down means 0. In the NOT box, a see-saw pivot turns an input 1 into an output 0, and an input 0 into an output 1 (a rubber band holds the see-saw's input arm down, so with no push the output arm is up). In the OR box, a crossbar fixed square to the output stick rests on both input sticks, so either input (or both) lifts the output all the way up. A truth table lists every input combination with its output. AND needs the output to rise only when both inputs are up: one solution is a crossbar that must be lifted at both ends before it reaches the output. Computers are built from millions of electronic gates following these same rules.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: pushes input sticks, says "up!"/"down!" | builds NOT and OR boxes; fills their truth tables by testing every input combination; designs and builds an AND box from the spare parts kit; stands the NOT box on the OR box to chain NOT after OR (NOR) and predicts its table |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) push and call | NOT table (2 rows) → OR table (4 rows) → AND design challenge → NOR chain |
| prediction form | (sibling) pick a picture: output up or down | a predicted truth table before each test |
| why-it-works | (sibling) picture: see-saw going the other way | Claim–Evidence–Reasoning comparing predicted and tested tables |

## 3. Pedagogical devices used
- **POE:** predict each truth table → test → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** with their truth tables.
- **Productive failure:** Pia's first AND design is the OR box with an extra weight "so it's harder to lift"; one input still lifts it (or neither does). The design challenge's iteration is the fix: the crossbar must reach the output only when level (introduced MS-1).
- **Dialogic prompts:** "What is the rule in words?", "Which rows of the table did your design get wrong?", "What would NOT after OR do?"
- **Guided-discovery fading:** NOT and OR pictured; AND is an open design.

## 4. Builds on
- **Earlier episodes:** LO-1 (rules applied to a code; a key set before use; reading a table); MS-1 (balance beam on a pivot, the see-saw idea).
- **Prerequisites for an optional entry:** LO-1 and MS-1 done. The pivot and balance from MS-1 are recapped in one box.

## 5. Episode premise
The building's new door entry panel lets you in if you have a key OR a code, and the alarm sounds only if the door is open AND the light is off. The children print push-stick boxes that follow such rules. Side-quest off The Secret Wheel. Full premise: `content/LO+5/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** NOT: in 0 → out 1; in 1 → out 0. OR: out 0 only when both inputs are 0. A working AND: out 1 only when both inputs are 1. NOT after OR: out 1 only when both inputs are 0 (NOR).
- **Designed expected failure (productive failure):** the "heavier OR" is not an AND.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| output sticks half-way | stick tight in its guide | take one tape turn off the stick; the adult checks it runs free in its clip |
| NOT output doesn't drop | pivot stiff | free the see-saw on its pin; the output stick's own weight pulls it down when free |
| NOT output stays down with the input down | return band off or slack | hook the rubber band from the see-saw's input arm to the band peg on the bottom bar; double it if needed |
| an AND design lifts the output with one input | the output stick rests too close above the loose crossbar | raise its rest with a seat block, so the gap is half a push (5 mm) |
| sticks fall out of the box | stop collars missing | every stick has a moulded stop collar so it is captive; the adult checks |
| chained boxes don't line up | NOT box not seated | sit both NOT-box feet in their notches on the OR box's top bar; its input stick then rests on the OR output stick |

## 7. Time
- **Printing:** ≈ 2.0 h, 66 g on the corrected mass model (Q-009); the pre-Q-009 plan (62 g, 2.9 h) re-estimates to 77.5 g, 3.54 h. Re-planned in the shrink pass (§8). Per part (shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - gate frames (×2): windowed 80 × 70 × 1.6 back plate with pivot pin and band peg, two 80 × 12 × 4 guide bars with four 10 mm clip guides each, legs and notched feet; volume ≈ 13.7 cm³ → 2 × 17.0 g = 34.0 g, 0.95 h
  - push sticks (×5): Ø 8 × 65 with a moulded finger cap and stop collar → 5 × 3.8 g = 19.2 g, 0.54 h
  - NOT see-saw (×1) 2.0 g; OR crossbar with fork ends and stick socket (×1) 2.7 g; AND kit: loose crossbar 2.0 g, notched bar 2.0 g, two seat blocks 3.3 g; together 0.35 h
  - one plate 0.15 h. Total 65.2 g, 1.98 h (rounded to 66 g, 2.0 h); walls ≥ 1.6 mm on the frames.
- **Family session:** 9–12: 50 min.
- **Adult prep:** 10 min: snap the sticks into their clip guides (their caps and collars then keep them captive), the see-saw onto its pin and the band from its input arm to the band peg; sort the challenge kit.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm it when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| gate frames (×2, identical) | open frame: windowed back plate with a pivot pin and a band peg, a bottom and a top guide bar with snap-in clip guides at −30, −10, +10, +30 mm, legs 30 mm high so fingers reach the input caps, feet notched to sit on another frame's top bar; "IN"/"OUT" labels and "1"/"0" marks (stroke 10 mm) | 80 × 100 × 40 | PLA (load-bearing ≥ 1.6) | clip guides +0.4 |
| push sticks (×5) | Ø 8 × 65 sticks with a moulded finger cap and stop collar, snapped sideways into the clip guides (captive) | 65 × 14 × 14 | PLA | tape turn on the stick (adjustable) |
| NOT see-saw | on the pin at +10: input arm over the input stick at −10, output arm under the output stick at +30 (arms 20 mm, so a 10 mm push tilts it 30°); band hook on the input arm | 50 × 8 × 4 | PLA | — |
| OR crossbar | snaps square onto the output stick at −10; fork ends straddle the input sticks at −30 and +10, so it cannot tilt or turn: either input lifts it, and the output, the full 10 mm | 50 × 8 × 10 | PLA | — |
| AND challenge kit | a loose crossbar (rests on both inputs; its middle rises 5 mm for one input, 10 mm for both), a notched bar, two seat blocks | 30–50 mm pieces | PLA | seat blocks set the gap (adjustable) |

Chaining: the NOT box's input clip is at −10, the same place as the OR output, so the NOT box stands on the OR box and the OR output stick pushes the NOT input stick. No bridge piece.

All parts print flat without supports. Every part ≥ 30 mm. Walls ≥ 1.6 mm on the frames.

Episode total: **≈ 66 g, ≈ 2.0 h** (corrected-model plan, not yet confirmed by CAD).

- **Shrink pass:** 77.5 g, 3.54 h → 66 g, 2.0 h (target met). Tried and kept: closed 80 × 80 × 40 boxes → open frames with a windowed back plate; 12 × 12 × 100 sticks → Ø 8 × 65; six sticks → five (the NOT box stands on the OR box, so the OR output pushes the NOT input and the chain bridge goes); the AND kit trimmed to four pieces. Design fixes from the fresh look: a loose OR crossbar lifts its middle only half-way for one input, so the output would read half-up; the OR crossbar is now fixed to the output stick and held level by the input sticks. The NOT output had nothing to lift it when the input was down; a rubber band now holds the see-saw's input arm down. Not cut further: two frames are needed for the NOR chain, and the frames carry the guides at 1.6 mm.

**Home kit:** pencil and paper (truth tables); tape; rubber bands ×2 (the NOT return band, and a spare for a design).

**Top-up:** none (the source's wooden boxes and string are replaced by printed boxes and bars).

## 9. Safety notes (feeds the Grown-up check)
- **Small parts (rule 21, F13):** every part is ≥ 30 mm; sticks are captive in their clip guides by their caps and stop collars; the challenge kit pieces are counted back into the box. Younger children in the house: keep the kit box closed.
- **Pinch points:** pivots are small and slow; fingers push only on the stick caps.
- **Magnets, heat, chemicals, water, pressure, batteries, tools, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** snaps the sticks in and hooks the band; asks "what is the rule in words?"
- **What the child does:** builds, predicts tables, tests every row, designs AND, chains gates, explains.
- **Clean-up:** count the challenge kit back.

## 10. Curriculum fit
- **Indicazioni Nazionali:** mathematics — logic connectives ("and", "or", "not"), tables; technology — how machines make decisions; computational thinking.
- **NGSS (K–6 practices):** using computational thinking; designing solutions (3–5-ETS1-2, -3); constructing explanations. Content pointer: 4-PS4-3.

## 11. Licence provenance
- Source candidate CAND-404: demofox blog, "Mechanical Computer Quest" posts (https://blog.demofox.org/2012/11/), licence page not read; not stated in the post, so treated as not allowed.
- **Redesign from concept: no geometry, text or images copied.** Mechanical NOT/OR/AND gates are a public idea; the frames, captive sticks, see-saw, crossbars and challenge kit are original designs.
