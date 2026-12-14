---
exp_id: LO+2
code: LO+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Marble Computer That Stops by Itself"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 60}
print_hours: 1.6
filament_grams: 50
mass_model: corrected
source_candidates: [CAND-407]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# LO+2 — The Marble Computer That Stops by Itself

## 1. Concept
A computer follows a program: switches set before the run decide where each marble goes, so the same machine can count up to a chosen number and then stop itself, with each marble triggering the release of the next.
- **6–8:** not a 6–8 episode (two sessions, programming with switches, fine fits). A younger sibling can pull the start lever and watch for the moment the machine stops itself. The one true sentence for them: "We set the switches first, then the marbles follow the plan all by themselves."
- **9–12:** three toggles store a 3-bit number (1, 2, 4). Each marble that reaches the bottom presses the trigger and releases the next one: a loop. A program switch on each bit, set before the run, compares the count with the target: after a marble updates the count, it passes the three switches, and only when all three toggles equal the switches is it steered into the "halt" lane, which bypasses the trigger, so no more marbles are released and the run ends. Changing the switches changes what the machine does without rebuilding it: that is what a program is.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: pulls the start lever, says "stop!" when it halts | session 1: tapes folded card rails along the board map, fits the toggles, switches, trigger and release gate on the card ramp; tests the loop. Session 2: programs targets (3, 5, 6) and predicts how many marbles are used; traces one marble's path on the board map; designs a "count to 7" program |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) start and watch | build and loop test (session 1) → 3 programmed runs → path tracing → own program (session 2) |
| prediction form | (sibling) pick a picture: machine stops or runs out | sentence + number: "With switches set to 101, it will stop after __ marbles because…" |
| why-it-works | (sibling) picture: switches set, marbles run, halt lane | Claim–Evidence–Reasoning with the run table |

## 3. Pedagogical devices used
- **POE:** predict the stop count → run → explain (introduced MS-1).
- **5E:** episode spine, across two sessions.
- **CER (9–12):** run table.
- **Productive failure:** first full run, the machine never stops and the hopper bottle empties: the program switches were left at 000, which the counter only reaches again after overflow. Recovery: read the switches as a number before the run (introduced MS-1). A mechanical failure is also designed for: the board's top edge must be raised to the 52 mm mark (about 10°), or marbles stall.
- **Dialogic prompts:** "Who decides where the marble goes, the marble or the switch?", "What makes the next marble start?", "How is this like a recipe?"
- **Guided-discovery fading:** session 1 fully pictured; session 2 programs are the child's.

## 4. Builds on
- **Earlier episodes:** LO-1 (codes: setting a key before a run changes the output; counting in a cycle); the Week 1 fit coupon (marble ladder). If side-quest LO+1 (Marble Adding Machine) was done, its rocker carries are familiar; not required.
- **Prerequisites for an optional entry:** LO-1 done; the marble ladder number. Binary places 1, 2, 4 are recapped in one box (LO-2, later in the Core, is not needed).

## 5. Episode premise
After the secret wheel, Pia wonders whether a machine could be told what to do and then do it alone. The children build an inclined marble computer on a card ramp whose switches are its program. Side-quest off The Secret Wheel. Full premise: `content/LO+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** with the program set to 101 (5) from 000, the machine releases marbles one by one, the toggles count 001… 101, and the fifth marble takes the halt lane; the run stops with 5 marbles in the catch pot. With 000 set, it runs through 8 marbles (overflow back to 000) or until the hopper bottle empties. Each child's path tracing matches the toggle states.
- **Designed expected failure (productive failure):** program left at 000 → never stops until the hopper bottle is empty.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| marbles stall half-way | ramp too flat | raise the top edge on books until the ruler reads 52 mm (about 10° on the 300 mm board); the adult lifts the window and frees a stalled marble |
| next marble isn't released | trigger lever stiff; marble misses it; push rod slipped | free the trigger pivot; check the bottom rail steers into the trigger cup; re-seat the skewer push rod in its card loops |
| a toggle sticks between states | fit too tight; card warped | use the next S/M/L toggle; tape the card flat to a second card sheet |
| two marbles released at once | release gate too loose | move the gate wedge one notch (adjustable) |
| marble jumps out of a lane | card rail lifted or bent | the adult lifts the window and returns it to the hopper bottle; press the rail back on the map line; add a tape strip along its foot |

## 7. Time
- **Printing:** ≈ 1.6 h, 50 g on the corrected mass model (Q-009), including the closed-hopper neck adapter added after SET round 4 (44 g, 1.4 h before). The pre-Q-009 plan (80 g, 4.0 h) re-estimates to about 100 g, 4.9 h, most of it in the four printed rails with alignment keys, the wedge feet with catch tray and the walled hopper. The rails become folded card strips taped along the paper map, the hopper becomes an upturned home-kit bottle (closed, adult-filled) with a small printed neck adapter, the wedge feet become books under the top edge (52 mm by the ruler, about 10°), and the catch tray becomes a yoghurt pot. The logic parts (toggles, program switches, release gate, trigger) stay printed, so the count, the program, the loop and the halt lane are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - toggle (×3): 45 × 40 × 1.6 top plate with two windows, two 13 mm curved vanes, pivot hub on a skewer stub, raised "0"/"1"; volume ≈ 5.0 cm³, area ≈ 67 cm² → 6.2 g, 0.17 h each
  - program switch (×3): 40 × 30 × 1.6 plate, one 12 mm vane, hub, finger tab; volume ≈ 3.4 cm³, area ≈ 43 cm² → 4.2 g, 0.12 h each
  - release gate (×1): 60 × 30 × 1.6 rocker with two stop fingers and the adjustable wedge notch, at the foot of the hopper's neck adapter; volume ≈ 5.4 cm³, area ≈ 56 cm² → 6.1 g, 0.17 h
  - trigger lever (×1): 80 × 12 × 4 lever, Ø 22 marble cup, hub, socket for the skewer push rod to the gate; volume ≈ 6.3 cm³, area ≈ 61 cm² → 6.7 g, 0.19 h
  - neck adapter (×1, added after SET round 4, judge F: marbles loaded by the adult into a closed hopper): socket for an upturned 500 ml bottle's neck (taped on) and an 18 mm tube that stacks the marbles single-file onto the release gate; volume ≈ 4.6 cm³, area ≈ 60 cm² → 5.6 g, 0.16 h (`scratch/js5/mass158_159.py`, same model)
  - plate overhead (1 plate) 0.15 h. Total 49.7 g, 1.54 h (rounded up to 1.6 h); walls ≥ 1.6 mm on hubs, gate and trigger (load-bearing), ≥ 1.2 mm elsewhere.
- **Shrink pass:** 100 g, 4.9 h → 44 g, 1.4 h (target met). Tried: card rails and queue lane, books for tilt, yoghurt pot tray, dropping the alignment keys (one card sheet, no tiles). Kept printed: the eight logic parts, whose fits decide whether the toggles flip reliably. After SET round 4 (judge F, no loose marbles for children) the card queue lane is replaced by a closed bottle hopper with a printed neck adapter: 44 g, 1.4 h → 50 g, 1.6 h, still inside the 72 g / 3.6 h target.
- **Family session:** 9–12: two sessions of 60 min (build + loop test; programs + tracing). The episode is split on purpose (P1.3).
- **Adult prep:** 30 min: cut a 300 × 200 mm card base from a box; print and glue the board map (paper) onto it; cut 15 mm card strips for the rails; glue 8 skewer stubs (40 mm, points removed) upright through the map's pivot dots; cut one skewer as the 250 mm push rod; check toggle fits with the marble ladder number; tape a card window frame (cling film stretched over the cut-out) along the board's top edge as a hinge, with two tape tabs to close it. After the child's loop test with the window closed: count 9 marbles into a dry, empty 500 ml bottle, tape the neck adapter on all round and fix the bottle upside down in its card cradle over the release gate; tape the yoghurt-pot catch box shut (card lid with one 20 mm entry hole for the exit lanes).
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| toggles (×3) | two-way flip-flops that send a marble left or right and flip each time; raised "0"/"1" | 45 × 40 × 15 | PLA | marble channel S/M/L by marble ladder |
| program switches (×3) | set-by-hand diverters, one per bit, that route the marble to the halt lane when the count matches | 40 × 30 × 15 | PLA | — |
| release gate | rocker under the hopper's neck adapter (the bottle holds the 9 marbles); lets one through each time the trigger moves | 60 × 30 × 15 | PLA | gate wedge notch (adjustable) |
| neck adapter | taped onto the neck of the upturned hopper bottle; stacks marbles single-file onto the release gate | Ø 31 × 34 | PLA | neck socket + tape shim |
| trigger lever | at the bottom: a marble landing in its cup pushes the skewer rod that rocks the gate for the next one | 80 × 22 × 20 | PLA | — |

All parts print flat without supports; every part turns on a skewer stub glued through the card (hubs print upright, so no bores need bridging). Every printed part is ≥ 30 mm (the neck adapter, Ø 31, is taped to the bottle by the adult). The board is a card sheet, so the whole computer is larger than the print envelope while every part fits it.

Episode total: **≈ 50 g, ≈ 1.6 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 9 marbles (16 mm nominal, one size); cardboard (300 × 200 mm base and 15 mm rail strips); paper (board map printed from the booklet); wooden skewers (8 stubs of 40 mm and one 250 mm push rod, adult-cut, points removed); a dry, empty 500 ml plastic bottle with its cap (the closed hopper); a yoghurt pot (closed catch box) with a card lid taped all round; cling film (window over the lanes); books (to raise the top edge); white glue; tape; pencil and paper; ruler.

**Top-up:** none (the source's plywood, piano-wire springs, bolts and steel balls are replaced by a card board with card rails, gravity-return toggles, skewer pivots and kit marbles).

## 9. Safety notes (feeds the Grown-up check)
- **Small parts (rule 21, F13):** marbles are under 30 mm, so no child handles a loose marble. The adult counts 9 marbles into the hopper bottle and tapes the neck adapter on; the release gate lets them out one at a time; on the board they roll under the closed cling-film window and end in the taped-shut catch box. The child sets switches and toggles with the window open only while every marble is in the bottle or the catch box. Only the adult frees a stalled marble or opens the catch box (to count 9 back into the bottle). Younger children in the house: marbles are a serious choking hazard; the bottle and catch box stay taped shut between runs, and the computer is stored out of reach.
- **Tools (F14):** the adult cuts the card base and strips, and cuts the skewers and removes their points; the stubs are glued in, blunt end up.
- **Launched or rotating parts:** none; marbles roll down a 10° ramp inside rails.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** cuts the card and skewers; checks fits; counts marbles into the hopper bottle and back from the catch box; frees stalled marbles; asks "who decides where the marble goes?"
- **What the child does:** assembles the board, sets switches and toggles (window open, no marbles out), closes the window, starts the run, predicts, traces, explains.
- **Clean-up:** the adult opens the catch box, counts 9 marbles back into the bottle and tapes the box shut; parts stay on the board in a box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** mathematics — binary place value, counting; technology — how a program controls a machine; computational thinking (loops, conditions, stopping).
- **NGSS (K–6 practices):** using computational thinking; developing and using models. Content pointer: 4-PS4-3 (patterns to transfer information); 3–5-ETS1-2.

## 11. Licence provenance
- Source candidate CAND-407: Instructables "Digi-Comp II Replica" by Mike Gardi (https://www.instructables.com/json-api/showInstructableModel?urlString=Digi-Comp-II-Replica), CC BY-NC-SA 4.0 (not allowed for adaptation); Hackaday articles (https://hackaday.com/2019/02/25/teach-computing-the-old-school-way-with-a-digi-comp-ii/, https://hackaday.com/tag/digi-comp-ii/), ©.
- **Redesign from concept: no geometry, text or images copied.** Marble-driven binary logic with a self-releasing trigger is a public idea (the 1960s educational computer is cited by name only here); the halt-by-program layout, toggles, switches, release gate and card board are original. The product name is not used in the title or child-facing text. A CAD prototype must confirm toggle reliability at the build stage.
