---
exp_id: FL+2
code: FL+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Claw Game"
tier: optional
week: null
arc: 2
branches_from: FL-1
row: R02
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 50}
print_hours: 1.81
filament_grams: 46.0
source_candidates: [CAND-021]
licence_provenance: redesign-from-concept
status: prepared
---

# FL+2: The Claw Game (activity card)

## 1. What the card does
Two equal 10 ml syringes are joined by a tube full of water. One, the claw syringe, lies in a printed claw with a handle: its plunger carries the moving jaw. The other, the hand syringe, stays in the child's hands. A push opens the jaws. Then the child pulls.

- **Question:** Push, and the water opens the claw. What happens when you pull?
- **Idea:** the line of water carries a pull as well as a push. The pull lowers the pressure in the water, and the room's air pushes the claw plunger in. The jaws close and hold a paper ball.
- **One thing to change:** push or pull.
- **The surprise:** a pull works through the water, and what really closes the claw is the air around us. That air can press only so hard, so the squeeze stays light however hard you pull.
- **9–12, go further:** jaws empty, pull 2 lines, then 4. How many lines does the claw plunger go back?

## 2. Steps (pages 4 and 5), then the game (page 6)
The day before (Grown-up check): two test fits, cut 50 cm of tube, try both dry syringes, try the dry tube on both tips, make the ball.
1. Slide the slider onto the open end of the rail, thumb slot first.
2. Hand syringe: tip under water, pull to line 10. Hold the tip up, tap, push the air out. A grown-up pushes one end of the tube onto the tip.
3. Tube's free end deep in the water: push slowly until no more bubbles come out. Keep it under water and pull back to line 6.
4. Claw syringe: tip deep in the water, pull to line 4 and push out, twice. Pull again and stop at line 2.
5. Deep in the water, a grown-up pushes the tube's free end onto the claw syringe's tip.
6. Lay the claw syringe in the frame: tip away from the jaws, wings in the wing slot, thumb rest in the thumb slot. A grown-up winds the rubber band.
7. Claw flat on the tray. Fingers off the jaws. Push the hand plunger right in: the jaws open. Lay the ball between them.
8. Guess first. Then pull slowly and watch the moving jaw.

**The game** (last page, after the answer): a grown-up holds the claw by its handle, low over the tray, jaws down round the ball. The child pulls, keeps pulling, and pushes to let go over a yoghurt pot. Ten tries; count the balls in the pot. The two can swap jobs.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | middle of the simulated homes | 5 % to 95 % |
|---|---|---|
| jaws open after the push from line 6 right in | about 58 mm | 51 to 65 mm |
| hand syringe's line when the ball is held | about line 5 | 3.5 to 6.3 |
| squeeze on the ball | about 5 N | 3 to 7 N |
| the same if a strong grown-up pulls | about 5 N | 3 to 8 N |
| jaws empty, pull 4 lines: the claw plunger goes back | 3.5 lines | 2.9 to 3.8 |

**Proof over 4000 simulated homes.** Syringe size, thumb rest and wings, stiffness of both seals, rubbing on the rail, air left in the line, tube, start lines, the child's pull and the ball are all drawn at once. "Works": the jaws open wide enough, close on the ball before a plunger is at its end, and hold it with three times its weight.

| arrangement | works |
|---|---|
| **this card: hand syringe on line 6, claw syringe on line 2, 40 mm ball** | **99.7 %** |
| 3 ml of air left in the line | 97 % |
| a ball 50 mm across | 66 % |
| hand syringe filled to line 4 only | 57 % |
| claw plunger right in at the start | 57 % |
| stiff syringes, both seals 12 N | 52 % |

The prepared spec's claw could not be compared: it does not go together (section 12). If a pull did nothing, the claw plunger would stay on its line; it goes back 3.7 lines, 13 times the reading error: "clear". Every range is assumed, not measured. **What the grown-up tries the day before:** that both dry plungers slide smoothly, because stiff syringes are what makes the claw fail, and that the dry tube stays on both tips, because a loose tube lets air in on a pull.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): air in the line, a loose tube, jaws not wide enough, thumb rest out of its slot, a ball that slips, a stiff syringe, jaws that stay shut (normal: the seals rub).

## 5. Time
Print 1.81 h (slicer estimate). The day before: 10 minutes. Session, 9–12: set-up 5, fill and join 15, push, guess and pull 5, the game 15, clean-up 10: 50 min. Not for ages 6 to 8: joining under water and a steady pull on a wet plunger need stronger hands.

## 6. Reuse, checked against the real CAD
- **No Core part is reused.** The prepared spec borrowed two MC-1 pins; they click only through a 6.0 mm part and a 4.0 mm plate (`experiments/MC-1/cad/mc_1.py:29,31,35,39-40`), not through two 5 mm jaws on a 2.5 mm plate.
- **Syringe sizes** as in FL-4: barrel 15.96 to 17.20, wings up to 3.0 thick and 25 to 36 across, thumb rest up to 26 across and 10 to 20 above the wings, rod up to 15.9 (`experiments/FL-4/cad/fl_4.py`, block "objects we do not print").
- **Tube:** the standard aquarium air tube of FL-4 (4 mm inside, 6 mm outside), pushed onto the tips; no printed part grips it. 50 cm holds 6.3 ml, less than the 10 ml of one push, so one push fills it.
- FL-4's own stand is not used; FL-4's 35 cm piece is too short here.

## 7. Printing
One plate on both bed sizes. OrcaSlicer, Bambu Lab A1 profile, stock settings: **46.0 g, 1.81 h**; all plates load and slice cleanly for the A1, P2S and A1 mini profiles. A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports, no brim, nothing to change.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| frame | 1 | 140 × 115 × 31 | holds the claw syringe; fixed jaw, rail, handle |
| slider | 1 | 40 × 68 × 28 | rides on the rail; moving jaw, slot for the thumb rest |

**Needed:** two equal needle-free syringes, 10 ml each, with a numbered line for every 1 ml; 50 cm of aquarium air tube, 4 mm inside, 6 mm outside; a plastic measuring jug, 1 litre, with 500 ml of tap water; a tray; a towel; a rubber band, 5 to 8 cm long when flat; a sheet of A4 paper and tape for the ball; a ruler; a yoghurt pot; scissors (grown-up only). **Nice to have:** a pencil and paper for the score; a second rubber band.

**Top-up:** none new. The tube comes from the FL-4 pack of about 3 m (`experiments/FL-4/topups.csv`): after FL-4 (35 cm) and BI-3 and BI-4 (up to 1.7 m) at least 90 cm are left. A family that skipped FL-4 buys one such pack (about 9.49 EUR).

## 9. Safety
| hazard | rule |
|---|---|
| pressure | a hand-pushed syringe-to-syringe water line with no plug, valve, pump or gas (GUIDANCE 7.1); both syringes stay free to move; the printed parts are only the linkage |
| undoing a join | pull the plunger back before you undo a join; over the jug |
| pinch | designed small: the jaws close on a pull, which the room's air caps at about 8 N of squeeze; the frame stops the slider with about 12 mm (11.7) left between the jaw tips; the handle keeps the holder's hand away. Still: fingers off the jaws and the slider |
| liquid in tubes | never in the mouth, never at anyone, faces away from joins and open ends |
| plunger coming out | never pull past line 8 |
| water | 500 ml in a plastic jug on a tray; a grown-up stays; wipe spills; phones and plugs away; empty everything after |
| tube 50 cm | never round a neck; the grown-up puts it away |
| rubber band | the grown-up winds it, away from faces; a torn one goes in the bin |
| small parts | both parts are over 60 mm; the ball is 36 to 44 mm; corks, coins, beads and marbles are ruled out; syringe caps go in the bin the day before |
| scissors | grown-up only, the day before |

No magnets, batteries, heat, chemicals, pins or skewers. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-021 (seed, "Hydraulic Claw"): a commercial kit with no source page read; not an allowed licence. `research/candidates.jsonl` records no URL for CAND-021 (`"urls": []`), so no URL can be given here. **Redesign from concept: no geometry, text or images copied.**

## 11. Not yet known
Nothing has been made or bench-run. A person must confirm that the tube stays tight on a pull, that common 10 ml syringes fit the slots, that the slider glides over its 17.9 mm bridged ceiling, and that a child of 9 can pull steadily (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **Gantry, carriage and lift line are gone**, as the triage says: one hand-held claw on one water line, two syringes instead of four, no skewers.
- **The hinged jaws, levers, link and MC-1 pins are gone.** They could not click together. One jaw is part of the frame, the other part of a slider that the thumb rest carries along. Seven printed parts became two: 65 g → 46.0 g, 2.1 h → 1.81 h.
- **The lever-hole test is gone.** The one thing to change is push or pull.
- **A pull grips, a push lets go**, now on purpose: a push could squeeze as hard as a hand can, a pull cannot.
- **The cork is gone:** at about 24 mm across it is under the 30 mm rule. A 40 mm paper ball takes its place.
- **The gone-limp failure** is a help row, not a step. **50 minutes**, not 60. Story sections are out.
