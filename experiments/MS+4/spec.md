---
exp_id: MS+4
code: MS+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Clicking Measuring Wheel"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 30, 9-12: 45}
print_hours: 1.8
filament_grams: 61
source_candidates: [CAND-474]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+4 — The Clicking Measuring Wheel

An activity card (`design/CARD_TEMPLATE.md`), 6 pages, English only. The words to print are in `contract.json`.

## 1. Concept
In one turn a wheel lays its whole edge on the floor once, so it always moves on by the same length. Counting turns measures a distance.

- **Question:** How far does the wheel roll in one whole turn? The child measures with **wheel strips**: paper strips as long as the wheel is tall (159 mm, "about 16 cm").
- **One thing changes:** how far the wheel rolls, first one turn, then a whole path.
- **Answer:** a bit more than 3 wheel strips, about 50 cm. So 2 clicks are about 1 metre.
- **Honest wording:** the wheel measures the way it rolled, bends and bumps too. It counts right only when it rolls without skidding.

## 2. How it works, and the numbers
The **wheel** is a closed disc with an edge 500 mm long (Ø 159.15 mm; 500 ÷ 159.15 = 3.14). On its number side a ring ramp rises 4.2 mm in most of a turn and ends in one straight step. The **fork** has a leaf, a thin springy strip of the same piece. Its nub rides up the ramp and drops at the step: the leaf slaps the wheel, once in every turn. The **pin** is the axle. The handle is rolled from card round the fork's spigot (the "stub" on the card).

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| | middle | 5,000 simulated homes, all assumptions varied at once |
|---|---|---|
| one turn, start line to the arrow down again | 50 cm | 48 to 52 cm |
| child counts 3 whole strips and a bit | | 94 % (closer to 3 than to 2: all) |
| the click comes before the arrow points down | 3.5 cm | 2 to 5 cm |
| wheel rolls without skidding at the click | | 99 % |
| slap loud enough (0.3 to 2 mJ assumed) | 3.4 mJ | 100 % |
| two counts of one path of 3 to 12 m | | the same in 89 %, within 1 click in all |

- **Which clicker?** The prepared design, a loose strip flicked by a peg, both rolls and clicks in 34 % of homes (0.8 mm strip) or 78 % (1.2 mm), and that counts its silent swing as sound. The ramp and step with a 1.9 mm leaf: 99 %. Leaves of 1.5 and 2.4 mm: 78 % and 93 %.
- **Why the click comes a little early:** the leaf sits on the fork, the arrow points at the floor, so the click depends on how the handle leans. Set for the usual lean of 55°, the wheel would give a false click right after the start in 53 % of homes. It is set for 80°: 0.2 %. So the child rolls on after the click until the arrow points down.
- **Skidding:** the leaf brakes the wheel with 0.14 N at the floor. The homes that skid have a smooth floor and hands that hold the wheel up; with 2 N more push down all of them roll.
- **What the grown-up tries the day before:** one click in every turn in the hand, and a gentle pull and bend of the card handle.
- **The number π (9–12):** string round the edge and across, one reading: 3.08 to 3.21 for this wheel, 3.04 to 3.25 for a 10 cm lid (assumed errors of 4 mm along the string and 1.5 mm across; 9 of 10 readings). The card may say "between 3 and 3.3".

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | guesses, rolls one turn, lays wheel strips, counts clicks along a path; clicks ÷ 2 = metres | the same, then string round the edge ÷ width for the wheel and two other round things; reads the part-turn (each number is 5 cm) |
| guess | points at one of three pictures, puts tape on the floor | the same, with a reason |
| session | about 30 min | about 45 min |

## 4. Reuse of MS-1 parts: none
The card needs no part from station 1, only the idea: count equal units, start at zero. The pin's nominal size, 8.0 mm in a bore of 8.45 mm, is the MC-1 pin's (`experiments/MC-1/cad/mc_1.py`, lines 32 and 33). The MC-1 pin itself is 30 mm long (line 35) and does not fit here.

## 5. Steps (pages 4 and 5; the same for both ages)
Before the session the grown-up has made the handle on the fork, cut one wheel strip (three or four copies are quicker), chosen the path and done the test fit.
1. Wheel into the fork, numbers towards the leaf. The grown-up holds the leaf back.
2. Pin through both arms and the wheel until its tail clicks.
3. Lift the wheel, turn it the way of the curved arrow: click. Go on until the arrow points down.
4. Tape on the floor: the start line. Wheel on it, on the child's left side: arrow down on the line, numbers towards the child.
5. Guess: how many wheel strips long is one turn? Tape where the arrow will point down again.
6. Hold the handle on the left side, so the arrow can be seen. Roll slowly. Click! Roll on a little until the arrow points down again. Stop. Tape there.
7. Lay the wheel strip end to end from the middle of the start line to the middle of the new tape and count.
8. A long path: arrow down on the start line, count the clicks to the end.
9. The same path again. The same number?

**It comes apart again:** pinch the pin's tail, push the pin out, wheel out, pin back in the fork.
**Hands:** at steps 1 and 2 the child holds the wheel by its edge with both hands; the grown-up has one finger on the leaf and the other hand on the pin.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| wheel slides instead of turning | smooth floor, light hands, too fast | press down a little, never lean on it, walk slowly, no polished tiles |
| wheel locks at once | pushed the wrong way round | turn the wheel round: wheel on the left side, numbers towards the child |
| the arrow cannot be seen | wheel held on the right side, numbers away from the child | hold it on the left side, or the grown-up says stop |
| wheel's edge lifts from the plate, or a bent wheel | plate not clean, wide thin disc | stop, wash and dry the plate, print the wheel again, alone; then a brim, peeled off cleanly |
| wheel will not go into the fork | wheel the wrong way round (its hub is on the plain arm's side, where there is no room for it), or the leaf not held back | do not force it; numbers towards the leaf, press the leaf to its arm |
| no click at all | wheel does not turn; strings on leaf or ramp; leaf cracked or stays bent; a noisy place | listen close by; peel off strings; the leaf must spring back; else a new fork before the next session |
| not a bit more than 3 strips | stopped at the click; gaps between the strips | roll on until the arrow points straight down; lay the strips end to end, no gaps; the bit more is only about 2 cm |
| click right after the start | handle very steep, or arrow not quite down | hold it flatter, set the arrow again |
| two counts differ by more than 1 | start or path not the same | arrow down on the line, walk straight |
| pin will not go in or out | strings or lips in the holes | do not force it; peel them off; pinch the tail |
| handle bends or slips | loose joint | stop; tape the joint again, or one more sheet over it |
| wheel rubs on the fork | tipped to one side | a little is normal; hold it upright |

## 7. Time
- **Printing:** 1 plate (2 on a 180 mm bed), about 1.8 h, about 61 g (slicer estimate: 61.2 g, 1.84 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 20 min, the day before. **Session:** 30 or 45 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| wheel ×1 | Ø 159 × 14 | 500 mm edge, arrow, numbers 1 to 9, ramp with one step |
| fork ×1 | 31 × 148 × 14 | two arms, leaf, spigot for the card handle |
| pin ×1 | 39 × 14 × 10 | axle; its split tail clicks in |

**Needed, from home:** thin card, 2 sheets of A4 (3 for a child taller than about 130 cm), as thick as a greeting card, 160 to 220 g/m²; tape; 1 sheet of paper; scissors (grown-up only); a pencil; clear floor: a flat, dry path at least 3 m long.
**Nice to have:** a marker; for 9–12 a ruler, 1 m of string (cut by the grown-up beforehand; the wheel's edge needs 50 cm, a 30 cm pot 94 cm) and 2 or 3 unbreakable round things at least 10 cm across.
**Bought:** nothing.

Shrink pass: 74.5 g to 71.7 g (volume model) with a thinner edge, lower ribs, a narrower ramp ring and 4 mm arms. The slicer says 61.2 g.
A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no spokes: the wheel is a closed disc, so no finger can go through it. The clicker is no loose thin part but one piece with the fork. All parts are over 30 mm (pin 38.8 mm). No knob, blade or spring under load when it is stored. The gap between wheel and fork is 4.4 mm.
- **Pinch points:** wheel, leaf and fork while it turns: fingers off; both hands are at the top of the handle.
- **Handle end:** the wheel can stop suddenly at a bump. The end is folded in, taped, soft and blunt, and is held beside the body, never in front of the tummy or the face. Walk, never run.
- **Path:** flat, dry, clear; never on or beside a road, near stairs, a kerb or water; the grown-up chooses it, walks beside and watches it. Floor tape comes off afterwards: it can trip people.
- **Backwards** the wheel locks; it is lifted, never dragged. The leaf would need about 25 N of push down to crack (model estimate); it is looked at before every session.
- **Scissors:** grown-up only, before the session. **Small parts:** pin, tape and broken bits away from children under 3; the string too.
- No magnets, batteries, heat, pressure, water, glass or launched parts.

## 10. Science
- One turn without skidding moves the axle by the length of the edge, π × the width.
- The 0.2 mm layers and a few tenths of a millimetre of sinking change this by less than 1 %; a soft carpet (1.5 mm) by 2 %.
- NGSS: planning and carrying out investigations; using mathematics; 2-MD. Indicazioni Nazionali: measuring with units and simple instruments; circle and π (9–12).

## 11. Licence provenance
CAND-474: plastic trundle wheel with counter, commercial product page, https://www.tts-group.co.uk/plastic-trundle-wheel-with-counter/1001640.html: read for understanding only. Licence: no open licence stated; the page's footer says "All rights reserved" (read 2026-12-29), so it is treated as all rights reserved. The measuring wheel is an old public instrument. Redesign from concept: no geometry, text, picture or number copied. No outside source was used for the CAD.

## 12. Needs a human
No part has been printed. Untested: how loud the click is, grip on polished tiles, how flat the thin disc prints, the leaf after hundreds of turns, and the card handle with its joints. The grown-up's test fit and the pull on the handle are the check in each home.

## 13. Changes from the prepared spec
- **Clicker:** peg and loose strip (0.8 or 1.2 mm, the spec said both) became a ramp with one step and a 1.9 mm leaf in one piece with the fork. Reason: the simulated homes above, and one thin loose part less. It rolls forwards only.
- **Fork width settled:** the 70 mm crown could not work with a 40 mm pin. The fork is 30.7 mm wide, the pin 38.8 mm long.
- **Socket became a spigot:** a rolled tube never matches a fixed hole; card rolled round a spigot always fits.
- **Pin:** one size, free at ±0.15 mm; the S/M/L pins go.
- **Four spokes became a closed disc:** no finger hazard. Ribs in the tread are gone: less noise beside the click.
- **Clearer question:** "How long is the courtyard?" has another answer in every home. "How far in one turn?" has one, and it shows why the wheel measures.
- **Dropped:** the wrong start as a planned failure (now a help row), step-length table, curved path, rubber bands on the tread, the story sections.
- **Print:** 51 g and 1.8 h planned, now 61 g and 1.8 h (slicer).
