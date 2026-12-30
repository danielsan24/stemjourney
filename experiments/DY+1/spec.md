---
exp_id: DY+1
code: DY+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Two Paths to the Target"
tier: optional
week: null
arc: 4
branches_from: DY-1
row: R06
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.67
filament_grams: 53.2
source_candidates: [CAND-107]
licence_provenance: redesign-from-concept
status: prepared
---

# DY+1: Two Paths to the Target (activity card)

An activity card (`design/CARD_TEMPLATE.md`), 6 pages (`pages.json`), English only. The words to print are in `contract.json`.

## 1. What the card does
A paper rocket sits on the child's own bendy straw. A printed launcher holds the straw at 30, 60 or 80 degrees. One short, hard puff sends it off. Three puffs with hole 30 set the target: the middle marker. Then the child finds out which higher hole lands nearer to it.

- **Question:** Hole 30 sets the target. Which higher hole lands nearer to it: 60 or 80?
- **Idea:** with the same puff a rocket can reach the same place by two paths, a low, fast one and a high, slow one.
- **One thing changes:** the hole. Same rocket, same person, same puff, same launch line.
- **Answer:** hole 60. Its rocket flies about twice as high, yet comes down near the target. Hole 80 flies highest and lands far short.
- **The surprise:** many children say 80 ("higher goes farther") or "both the same".

## 2. Steps (pages 4 and 5)
The day before, grown-up: print, clean, test fit, cut paper, one puff with hole 60 as a check. On the day: lane and launch line.
1. Name tape round the short end of your straw. Roll a paper strip round the former, tape the join, slide the tube off.
2. Pinch two tape fins on the back end, one on each side.
3. Fold the front end over twice and tape it closed: soft and blunt. A grown-up checks it.
4. The launcher's front edge on the launch line, arrow down the lane.
5. Bend the straw like an L. One hand on the foot: push the long end into hole 30 from behind, up to the bend.
6. Slide the rocket onto the long end, fins towards the launcher. **Guess:** 60, 80 or both the same?
7. Lie behind the launcher. "Lane clear?" "Clear!" One puff. Mouth off, then a marker at the nose. Three times. Leave the middle marker: the target.
8. Straw into hole 60: three puffs, leave the middle marker.
9. Straw into hole 80: the same. Which marker is nearer to the target? Which rocket flew higher?

Page 6 has no launch: the three middle markers still stand. 9–12 count heel-to-toe steps to each, find the two holes with nearly the same number, and add them: 30 + 60 = 90.

**It comes apart again:** rocket off, straw out backwards. **Hands:** one on the foot, one on the straw. Nothing is under load; the puff ends when the child stops blowing.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`)
All are **model estimates, not bench-tested**; the push of a puff and its unevenness are assumed, as in `experiments/DY-1/model.py`.

| | hole 30 | hole 60 | hole 80 |
|---|---|---|---|
| middle marker from the launch line, m (1 of 10 homes below / middle home / 1 of 10 above) | 1.44 / 2.49 / 3.84 | 1.22 / 2.19 / 3.42 | 0.39 / 0.78 / 1.39 |
| highest point, m | 0.32 / 0.48 / 0.70 | 0.68 / 1.12 / 1.70 | 0.82 / 1.38 / 2.15 |
| from the target, m | – | 0.08 / 0.42 / 1.08 | 0.89 / 1.64 / 2.73 |
| one middle puff: forward speed, time in the air | 4.1 m/s, 0.54 s | 2.3 m/s, 0.86 s | 0.8 m/s, 0.97 s |

**Proof over 4000 simulated homes.** Push, rocket mass, drag, slide, wind, tiredness over the session, crooked straws and holes, uneven puffs (25 %) and marker errors are all drawn at once; the middle marker of three counts.

| arrangement | works |
|---|---|
| **this card:** target from hole 30, then 60 against 80 | 98.6 % (by more than 0.5 m in 90.4 %) |
| the same, one puff for each hole | 92.2 % |
| the same, very uneven puffs (40 %) | 91.6 % |
| the same, wind up to 1.5 m/s along the lane | 98.7 % |
| the triage's holes 30, 45 and 60: "30 and 60 land together, 45 elsewhere" | 36 % |
| the triage's holes, target from 30, then 60 against 45 | 48.1 % |

- Hole 60 lands within 1 m of the target in 87.6 % of homes, and short of it in 72.9 %. So the card says "near the same place", never "exactly".
- Why it falls short: the straw starts above the ground, which helps the low path; lifting the rocket up the straw and air cost the high path a little. Without all of these 30 and 60 land at the same place (model: 2.00 m each).
- Farthest landing at the most powerful corner: 8.9 m, so the lane is 10 m. Highest: 4.3 m at that corner.
- **What the grown-up tries once, the day before:** one puff with hole 60 must fly at least 1 m. That catches a rocket that leaks.

## 4. If it doesn't work
Rows in `contract.json` (`failure_rows`): on page 4 the rocket will not slide on; on page 5 it drops by the launcher, the straw slips, still short with a snug tube: a fatter straw, the rocket tumbles or is crumpled, a marker blows away; on page 6, for next time, markers far apart, hole 80 as near as hole 60.

## 5. Time
Print 2.67 h (slicer estimate), one plate. The day before: test fit 5 min, paper 5 min, one-puff check 5 min. Set-up 5 min, session 35 min (6–8) or 45 min (9–12), clean-up 3 min.

## 6. Reuse, checked against the CAD
| what | where | used here |
|---|---|---|
| launcher holes are 5, 45 and 80, so the station 19 launcher cannot do this card | `experiments/DY-1/cad/dy_1.py:52` (`ANGLES`) | a new launcher with 30, 60, 80, built by the same source |
| bore 7.4 mm, 30 mm long, back end 40 mm behind the line and 100 mm up | `dy_1.py` `HOLE_D`, `HOLE_L`, `HOLE_BACK_X`, `HOLE_BACK_Z` | read from there, never copied; compared with `model.py` at every export |
| former, rod 7.5 × 110 mm | `dy_1.py` `FORMER_D`, `FORMER_FREE` | same rod; the station 19 former works here too |

A family without station 19 prints both parts of this card and needs nothing else.

## 7. Printing
One plate on both bed sizes. OrcaSlicer, Bambu Lab A1 profile, stock settings: **53.2 g, 2.67 h**; the plates slice without a warning for the A1, P2S and A1 mini profiles. A1 mini: native fit. PLA, 0.20 mm layers, no supports, no brim.

## 8. What you need
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| launcher | 1 | 75 × 90 × 131 | holds the straw at 30, 60 or 80 degrees |
| former | 1 | Ø 30 knob, 122 high, rod Ø 7.5 | the rocket is rolled round it |

**Needed, from home:** bendy drinking straws, best 6 to 7 mm (5 mm also fits, with tape round it), long end 13 cm or more (30 mm in the hole and 100 mm in front), plastic or PLA (one for each child who blows, one for the grown-up's check, one spare); 7 sheets of printer paper (3 strips of 100 × 60 mm, 9 half sheets for markers); about 4 m of tape, 12 to 25 mm wide (added up: launch line 1 m, rockets, marker edges, name tapes and one 5 mm straw made snug, 2.9 m; the rest for a second straw or child); pencil; scissors and ruler (grown-up only); a free lane, 10 m × 3 m, on hard, level ground (paving or a hall floor, not grass). **Nice to have:** coloured pencils, a yoghurt pot. **Top-up:** none new; the pack of bendy straws is booked with station 19 (`release/topup_ledger.csv`).

## 9. Safety
In full in `contract.json`, `required_lines`; the launch rules follow the passed DY-1 booklet.

| hazard | rule |
|---|---|
| a flying rocket | paper and tape only, about 1.3 g, nose folded twice and taped blunt; never a point, pin, clay or coins; empty lane, "Lane clear?" "Clear!", everyone behind the line, nobody in the lane until the mouth is off the straw |
| eyes | face behind the holes (assumed posture, `cad/oracle.json`: eyes 109, 92 and 78 mm behind the rocket's tail at holes 30, 60 and 80, so about 78 mm or more; mouth 58 mm or more); never look down a straw; steep shots can fall back close: watch, turn the face away |
| breath and hygiene | own straw with a name tape, never shared; blow out, never suck in; dizzy: stop; nothing printed in a mouth |
| height | a rocket on a roof or in a tree stays there |
| scissors | grown-up only, the day before |
| small parts, broken bits | both parts, straw and rocket are longer than 30 mm; under 3: everything out of reach |

Page 6 asks for no launch, so the launch rules stand on pages 3 and 5. No band, spring, water, magnet, battery, heat or stored pressure.

## 10. Science and curriculum
Forward speed falls and time in the air grows as the hole gets steeper; at 30 and 60 degrees the two nearly balance. Sentences and truth table: `contract.json`, `science_statements`. NGSS: 3-PS2-2, 3-5-ETS1-3. Indicazioni Nazionali: forces and motion; angles, measuring.

## 11. Licence provenance
CAND-107: "STEM kit family: Projectile Cannon" (`research/seeds.jsonl`, SEED-107; title only, no URL). Commercial kit, not an allowed licence; nothing was read beyond the title. **Redesign from concept: no geometry, text or images copied.** The parts come from this project's own DY-1 design.

## 12. Needs a human
Nothing has been printed and nothing has flown. Open: how even a child's puffs are; how real paper rockets fly from the steep holes; how bendy straws sit at 80 degrees (`cad/print_notes.md`).

## 13. Changes from the prepared spec
- **Band launcher, sled, trigger and paper balls are gone** (triage). No stored force: the push is the child's breath.
- **Holes 30, 60 and 80, not 30, 45 and 60** (triage). Hole 45 lands too close to 30 and 60 to be told apart: that card works in about a third of homes. Hole 80 lands far short, so the odd one out is plain.
- **Hole 30 sets the target.** The child compares two markers with a third; no box, no chart, no ruler.
- **Seven angles and 21 shots → three holes and nine puffs.** For ages 6 to 8 too.
- **New launcher, not a block for the old one:** one part, complete for families without station 19.
- **Against the station 19 parts:** the former's knob is 30 mm wide instead of a 20 mm knob with a brim, so the plate needs no special setting; the entry chamfers were redrawn, because the slicer found floating bits in the mouth of hole 80.
- **Story sections out.** Print: 56 g and 1.9 h planned, now 53.2 g and 2.67 h (slicer).
