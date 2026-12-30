---
exp_id: MC+3
code: MC+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Screw That Turns a Wheel"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 30}
print_hours: 2.3
filament_grams: 54
source_candidates: [CAND-130]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+3: The Screw That Turns a Wheel (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only, 6 pages (`pages.json`). The words to print are in `contract.json`.

## 1. What the card does
A big plastic screw lies against a toothed wheel. The child turns the disc on the screw with a fingertip, and the wheel creeps round. Then the child twists the wheel instead.

- **Question:** The screw turns the wheel. Can the wheel turn the screw?
- **One thing changes:** which part you turn, the screw or the wheel.
- **Answer:** No. The wheel only wiggles a little, and the disc does not turn.
- **Idea:** the thread is a gentle slope wound round a rod. The wheel's tooth pushes almost straight along the screw; only a small part of the push tries to turn it, and rubbing is stronger.
- **Honest wording:** nothing locks. It is rubbing (friction) that holds. A steep or slippery thread can be turned back by its wheel.

## 2. How it works, and the numbers
One thread, 9 mm of rise for 81.7 mm round the screw: a slope of 6.3°. The wheel has 12 teeth. One turn of the disc = one tooth = 30°; 12 turns = one round.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

**2000 simulated homes** (rubbing 0.12 to 0.50, how fat the printer makes thread and teeth, distance of the axes, running fits, how hard the child twists, rubbing on the post, all varied at once):

| arrangement | the wheel can turn the screw | the same, with rubbing in the thread only |
|---|---|---|
| **the card: one thread, 6.3°** | 0.0 % | 0.0 % |
| two threads, 12.4° (dropped) | 0.0 % | 38.7 % |
| four threads, 23.8° | 43.9 % | 88.2 % |

- The whole card works in 98.3 % of homes: the disc turns with a push under 2 N, one tooth per turn is seen, the twisted wheel moves less than half a tooth, and the screw does not turn.
- The arrow wiggles by 3.9° to 6.7° (1.0 to 1.7 mm at its tip); a whole tooth is 30°. The disc may slide in or out by about half a millimetre; it does not turn.
- The fingertip pushes with 0.05 to 0.56 N.
- The wheel would turn the screw only if rubbing were under 0.10 in the thread. Oil could bring it there, so the card uses none.
- What the grown-up tries the day before: steps 1 to 7, once.

## 3. Ages
| | 9–12 |
|---|---|
| does | builds it, turns the disc, guesses, twists the wheel |
| guess | one of three pictures, with a reason |
| go further | counts the teeth, guesses the turns for one round of the wheel, then counts them |
| session | about 30 min |

A younger child can turn the disc while the older one watches the arrow. The recorded band is 9–12 (`content/map/stations.yaml`).

## 4. Reuse of other parts: none
The prepared spec used the MC-1 axle pin and knob. Checked against `experiments/MC-1/cad/mc_1.py`: the pin (line 40, `PIN_LEN` 30, and `pin()`) grips a 6 mm gear on a 4 mm board, not a 16 mm wheel on an 8 mm base; the knob's peg is 6.0 mm and only 4 mm long (`CRANK_PEG`, `CRANK_PEG_L`) in a 6.3 mm hole, and would slide out of a hole that lies on its side. So the wheel clicks on a post of the base, and a hollow for the fingertip does the knob's job. The teeth are not the module 2 gears of MC-1 and do not mesh with them.

## 5. Steps (pages 4-5)
Before: the grown-up tapes the base to the table, disc side towards the child.
1. Lay the screw in the two slots, the disc outside the base. Push it away from the post until it stops.
2. Let the wheel down over the post, turn it a little until its teeth slip into the thread, press the knob down until it clicks. Tricky? The grown-up presses.
3. Fingertip in the hollow: turn the disc until the knob points to the triangle and the hollow is at the top.
4. Turn the disc once. How far did the arrow (the pointed knob) go?
5. **Guess first:** you twist the knob on the wheel. What will the disc do?
6. Hands off the disc. Twist the knob gently, one way, then the other. Watch the disc: it may slide in or out a tiny bit; does it turn? Tricky? The grown-up twists gently, the child watches the disc.
7. Turn the disc again. Does the wheel still go round? (It does: nothing was stuck.)

**It comes apart again:** pull the wheel straight up by its knob, then lift the screw out.

## 6. If it doesn't work
| sign | do |
|---|---|
| the disc is hard to turn | the grown-up lifts the parts out and peels plastic strings off the thread, the teeth and the slots; still stiff: print the E wheel before the next session |
| the wheel does not go down or does not click | push the screw away from the post until it stops; turn the wheel a little so that its teeth slip into the thread, then press |
| the disc turns but the wheel does not | the wheel sits too high: press the knob down until it clicks |
| the screw comes out of its slots | the wheel keeps it in: screw first, then the wheel until it clicks |
| the base slides or lifts when you twist | press the tape down again, or the grown-up holds the base by its far edge |
| the disc turns when you twist the wheel | nobody touches the disc; wipe oil or grease off with dry paper; a very smooth print can slip: write down what you saw |
| 9–12: you counted 11 or 13 turns | start with the hollow at the top and the arrow on the triangle; say one each time the hollow is back at the top |

## 7. Time
- **Printing:** 1 plate, about 2.3 h, about 54 g (slicer estimate: 54.3 g, 2.3 h; `release/slicer.json`; sliced, no print has been made).
- **Grown-up before:** about 15 min, with one trial the day before. **Session:** about 30 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| base | 82 × 78 × 46 | plate with two open slots for the screw, a split post for the wheel, a triangle as start mark |
| screw | 58 × 58 × 64 | thread and disc in one piece; a blind hollow in the disc for a fingertip |
| wheel | 38 × 38 × 35 | 12 teeth; its knob is pointed at one end and is the arrow |
| E wheel (spare) | 38 × 38 × 35 | teeth 0.35 mm thinner, only if the test fit is too stiff |

**Needed, from home:** tape, 2 strips of about 10 cm; a firm, level table.
**Nice to have:** a pencil and paper, for the guess and a tally of the turns.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no hanging pot, no water, no string, no oil, no loose pins, caps, wedges or hooks. The hollow in the disc is blind, so no finger can go through it. The disc has a smooth back, so nothing passes the base like scissors. Nothing is raised, nothing can fall or fly.
- **Pinch:** thread and teeth, turned slowly by one fingertip. Fingers, long hair and sleeves stay away while the disc turns. The knob is held near its top, above the thread.
- **Overload:** finger and thumb only, never a tool. A hard twist by a grown-up's hand puts about 6 N/mm² on a tooth (model estimate).
- **Small parts:** the smallest part, the wheel, is about 38 mm across. All 3 parts and broken bits stay out of reach of children under 3.

## 10. Curriculum
- NGSS: 3-5-ETS1-3, planning and carrying out investigations, explanations from evidence. Indicazioni Nazionali: Tecnologia (how motion is passed on), Scienze (friction), Matematica (12 : 1).

## 11. Licence provenance
CAND-130 (seed SEED-130): "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1, licence not verified; treated as not allowed. Redesign from concept: no geometry, text or picture copied, no outside number used for the CAD. A screw that turns a wheel is a well-known public idea; the lopsided thread, the open slots and the split post are our own.

## 12. Needs a human
No part has been made. Still to try on a bench: does the disc turn with one fingertip straight from the printer; does the wheel hold at a firm twist, with smooth and with rough PLA; how hard the click is, on and off; the E wheel. The grown-up's trial the day before is the check in each home.

## 13. Changes from the prepared spec
- **Three parts instead of nine.** Two-start screw, bearings, snap caps, wedges, string drum, pot hook, MC-1 pin and knob are gone.
- **The screw is one piece and stands on its disc in the print.** The triage asked for two halves lying down, because the flanks of a standing thread would lean 70°. A lopsided thread solves that without a seam: only the flank that looks down needs to rise at 47°.
- **12 teeth instead of 20,** pitch 9 mm instead of 6.28: fewer turns to count, thicker teeth, more play. The thread's slope is 6.3° instead of 7.1°.
- **The hanging pot is gone:** the child twists the wheel by its knob. No water, no falling load, and the child feels the answer.
- **New question and one variable:** which part you turn. Then 9–12 count the turns.
- **The two-thread screw is gone** (triage). In the model it would not have slipped either once the bearings rub.
- Session 30 instead of 45 min; 54 g and 2.3 h (slicer) instead of the old guess of 52 g and 2.6 h. The story sections went out.
