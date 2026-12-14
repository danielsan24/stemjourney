---
exp_id: LO+3
code: LO+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Slide-and-Peg Computer"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 60}
print_hours: 1.9
filament_grams: 55
mass_model: corrected
source_candidates: [CAND-390]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# LO+3 — The Slide-and-Peg Computer

## 1. Concept
Three sliding bars that are either "in" (0) or "out" (1) store a 3-bit number, and pegs placed on them are rules: each pull of the clock lever checks the rules and moves the bars, so moving pegs reprograms the machine, for example to count 0 to 7.
- **6–8:** not a 6–8 episode (rules written as peg patterns; abstract logic). A younger sibling can pull the clock lever ("tick!") and read out the lights-off/lights-on pattern of the three bars. The one true sentence for them: "The pegs are the rules; the lever makes the machine follow them one step at a time."
- **9–12:** each slide is a flip-flop: it stays where it is until pushed. A vertical skewer rod hangs in front of the slides; it can fall forward only if no peg blocks it. When the clock lever is pulled, unblocked rods push their slide to the other state. A peg on a slide in its 0 or 1 position therefore means "only if this bit is 0/1": the pegs combine into AND-type conditions. With the counting peg set from the booklet, each tick adds 1 in binary; changing pegs gives other programs (count down, stay put when all 1s).

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: pulls the clock lever, reads the bar pattern aloud | assembles the frame (two cheeks, skewer ties), slides, rods and lever; places straw pegs from the counting program; ticks 0→7 recording each state; then predicts what a changed peg does; designs a "stop at 5" rule |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) tick and read | build → counting program 8 ticks → one-peg change prediction → own rule |
| prediction form | (sibling) pick a picture: bar out or in after the tick | sentence + pattern: "After the next tick the bars will read __ because peg __ blocks rod __" |
| why-it-works | (sibling) picture: a peg blocking a rod, a rod falling free | Claim–Evidence–Reasoning with their state table |

## 3. Pedagogical devices used
- **POE:** predict the next state → tick → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** with the state table.
- **Productive failure:** Mira places one counting peg on the wrong side of a slide (in the "0" row instead of "1"); the count goes 0, 1, 0, 1… forever. Reading the peg as a rule ("only if bit 1 is 1") finds the bug: debugging (introduced MS-1).
- **Dialogic prompts:** "Which rods could fall on this tick? Which pegs stop the others?", "What does a peg mean in words?"
- **Guided-discovery fading:** counting program given; the "stop at 5" rule is open.

## 4. Builds on
- **Earlier episodes:** LO-1 (codes and rules applied step by step; setting up before running); MC-1 (mechanical parts that pass motion on).
- **Prerequisites for an optional entry:** LO-1 done. Binary places 1, 2, 4 are recapped in one box. If LO+1 or LO+2 were done, binary is familiar; not required.

## 5. Episode premise
Mira's secret-wheel rules ("shift by 3") make her wonder whether a machine could follow rules written in pegs. The children build a three-slide computer with a clock lever and program it to count. Side-quest off The Secret Wheel. Full premise: `content/LO+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the counting pegs, 8 ticks step 000 → 001 → 010 → … → 111 → 000. With one peg moved, the sequence changes in the way the rule predicts (for example, stays at 111 when the "all ones" block is added). Misplaced pegs show up as a repeating wrong pattern.
- **Designed expected failure (productive failure):** a misplaced peg gives 0, 1, 0, 1… (a bug).
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| a slide moves only half way | slide friction; skewer rod bent | add the tape-shim strip in the cheek window (adjustable); straighten or swap the skewer |
| a rod falls when it should be blocked | peg not fully seated | push the straw peg fully into its hole; one tape turn round a loose peg |
| the lever jams | rods out of their guides | re-seat rods in the top comb; tilt the frame back to the stand angle |
| slides creep between ticks | frame tilted forwards | stand the frame on its back feet at the marked angle |
| state hard to read | small gap between in and out | each slide shows a raised "1" in the card readout window when out |

## 7. Time
- **Printing:** ≈ 1.9 h, 55 g on the corrected mass model (Q-009). The pre-Q-009 plan (78 g, 3.9 h) re-estimates to about 98 g, 4.8 h, the largest share in the deep frame with stand. The frame becomes two printed cheeks joined by two skewer tie rods, with the rod comb as a separate strip; the push bar becomes a skewer between two light lever arms; the 12 printed pegs become 32 mm straw pieces; the readout window becomes a card strip with three cut windows. Slides, cheek windows (the slide fit) and comb stay printed, so the flip-flops, the blocking rule and every program are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - cheek (×2): 110 × 22 × 8 upright with three slide windows (+0.35 mm), lightening windows and a 60 mm back foot for the stand angle; volume ≈ 17.2 cm³, area ≈ 78 cm² → 10.8 g, 0.30 h each
  - slide (×3): 130 × 16 × 4 bar with two rows of six peg holes (state 0 / state 1), raised "1", finger tab; volume ≈ 7.9 cm³, area ≈ 56 cm² → 6.7 g, 0.19 h each
  - rod comb (×1): 140 × 12 × 4 strip with six rod notches, clips on the cheek tops; volume ≈ 6.0 cm³, area ≈ 43 cm² → 5.1 g, 0.14 h
  - lever arm (×2, one with the handle): 70 × 10 × 4 arm with hub for the skewer push bar; 3.2 / 4.7 cm³ → 2.8 g / 4.7 g, 0.08 / 0.13 h
  - plate overhead (2 plates) 0.3 h. Total 54.4 g, 1.82 h (rounded to 55 g, 1.9 h); walls ≥ 1.6 mm on cheeks, slides, comb and lever (load-bearing).
- **Shrink pass:** 98 g, 4.8 h → 55 g, 1.9 h (target met). Tried: open cheeks and skewer ties for the frame, skewer push bar, straw pegs, card readout. Kept printed: slides, cheek windows and comb, whose fits decide whether a blocked rod stays blocked.
- **Family session:** 9–12: 60 min.
- **Adult prep:** 20 min: cut 6 skewers to 120 mm as logic rods and 3 to 150 mm (two tie rods, one push bar), points removed; cut 12 straw pegs of 32 mm; cut the card readout strip (three windows, from the booklet template); check slide fit.
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| cheeks (×2) | the two upright ends of the frame: three slide windows each, a back foot that tilts the frame to the stand angle; joined by two skewer tie rods | 110 × 60 × 8 | PLA | slide window +0.35 mm with a tape-shim strip (adjustable) |
| slides (×3) | 130 mm bars with two rows of peg holes (state 0 / state 1); raised "1" readout at one end; a finger tab for reset | 130 × 16 × 4 | PLA | peg holes S/M/L by straw ladder |
| rod comb | strip across the cheek tops that holds 6 skewer rods hanging in front of the slides | 140 × 12 × 4 | PLA | — |
| clock lever arms (×2) | two arms (one with the handle) carrying a skewer push bar that sweeps the rods; only unblocked rods move and push their slide | 70 × 12 × 25 | PLA | — |

All parts print flat without supports. Every loose part ≥ 30 mm. Walls ≥ 1.6 mm on cheeks, slides, comb and lever.

Episode total: **≈ 55 g, ≈ 1.9 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 9 wooden skewers (adult-cut: 6 rods of 120 mm, 2 tie rods and 1 push bar of 150 mm, points removed); 4 straws (12 pegs of 32 mm, adult-cut); card (readout strip with three windows showing 1s, 2s, 4s); tape; pencil and paper (state table).

**Top-up:** none (the source's binder-board parts and wires are replaced by printed slides and cheeks, skewer rods and straw pegs).

## 9. Safety notes (feeds the Grown-up check)
- **Small parts (rule 21, F13):** pegs are 32 mm straw pieces; count 12 out and 12 back. Younger children in the house: pegs are put in their box after.
- **Tools and points (F14):** the adult cuts skewers and removes their points; ends are blunt.
- **Pinch points:** the lever sweeps slowly; fingers stay on its handle.
- **Magnets, heat, chemicals, water, pressure, batteries, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts rods and straw pegs; checks fit; asks "what does this peg mean in words?"
- **What the child does:** assembles, places pegs, ticks, records, predicts, debugs, designs a rule.
- **Clean-up:** pegs counted into the box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** mathematics — binary numbers, logical statements ("if… and…"); technology — programmable machines; computational thinking (debugging).
- **NGSS (K–6 practices):** using computational thinking; developing and using models; constructing explanations. Content pointer: 4-PS4-3; 3–5-ETS1-3 (identify failure points to improve a design).

## 11. Licence provenance
- Source candidate CAND-390: Wikipedia overview of the 1963 educational mechanical computer (https://en.wikipedia.org/wiki/Digi-Comp_I), CC BY-SA (not allowed for adaptation); museum catalogue (https://ca.syssrc.com/providence/pawtucket2/index.php/Detail/objects/360), all rights reserved; blog (https://thebigquestions.com/2013/09/30/the-best-toy-ever-reimagined), all rights reserved. The product name appears here only as a factual reference.
- **Redesign from concept: no geometry, text or images copied.** Slide flip-flops with blocking pegs are a public mechanical-logic idea; cheeks, slides, comb, lever and readout are original. A CAD prototype must confirm rod and lever timing at the build stage.
