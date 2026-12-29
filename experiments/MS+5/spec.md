---
exp_id: MS+5
code: MS+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "How Tall Is the Courtyard Tree?"
tier: optional
week: null
arc: 1
branches_from: MS-1
row: R11
bands: [9-12]
difficulty: 1
session_minutes: {9-12: 50}
print_hours: 2.2
filament_grams: 62
source_candidates: [CAND-476]
licence_provenance: redesign-from-concept
status: prepared
---

# MS+5 — How Tall Is the Courtyard Tree?

An activity card (`design/CARD_TEMPLATE.md`), 6 pages, English only. The words to print are in `contract.json`. For a dry, calm day.

## 1. Concept
A hanging weight always points straight down, so it shows how steeply you look up. When the string reads 45, a thing is as high above your eyes as you stand away from it. So you can measure a tree from the ground.

- **Question:** How far from the wall are you when the string reads 45?
- **One thing changes:** how far away you stand.
- **Answer:** at tape B, one string away: just as far from the wall as the high tape is above your eyes. So a tree's height = distance to the trunk + eye height.
- **Why a wall first:** nobody can check a tree. On the wall the child sees the rule come true, with no numbers: the same string goes up the wall and along the floor.

## 2. How it works, and the numbers
The child looks through two windows on the **gauge**; the **weight** pulls a string straight down across the scale. The grown-up reads the string, standing on the child's right, where the marks face. The child never has to read and look up at once.

Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**; every assumption is varied at once over 5000 simulated homes.

| arrangement | child stands nearest tape B | tree height wrong by less than (middle home / 9 of 10) |
|---|---|---|
| **this card:** solid weight, string held 7 mm clear of the plate | 99.9 % | 5.3 % / 12.8 % |
| the same, a tall child (eyes 35 to 50 cm under the high tape) | 99.1 % | 5.3 % / 12.6 % |
| string flat on the plate, rubbing by up to 6 degrees | 98.9 % | 9.1 % / 19.7 % |
| the prepared spec's 12 g bob, nearly calm air | 99.9 % | 5.3 % / 12.8 % |

- **The guess is clear:** the tapes at half, one and two strings read 63, 45 and 27 degrees. The two wrong tapes lie 5.6 and 11.2 times the total noise away. In 9 of 10 homes the child stands at 0.86 to 1.15 strings, so "at B" means "nearest to B", not "exactly on B".
- **Tree of 4 to 10 m with a narrow or pointed top, at 45:** wrong by 0.36 m in the middle home, by less than 0.87 m in 9 of 10. The card says "within about 1 m", for a tree whose real top can be seen.
- **Crown width:** from close by the line of sight touches the near edge of the leaves, not the real top. The model draws the crown as an ellipse; the card's tree is at most 0.3 of its height wide (assumed), a wide, round one 0.4 to 0.8. So the card asks for a narrow or pointed top.

| tree | at 45: too tall in the middle home / wrong by less than, 9 of 10 | at 60: the same |
|---|---|---|
| narrow or pointed top | 0.00 m / 0.87 m | 0.04 m / 1.22 m |
| wide, round | 0.77 m / 1.59 m | 1.8 m / 3.21 m |

- **Breeze:** at 3 m/s the solid weight hangs 1.6 degrees off, the old 12 g bob 3.1. At 5 m/s it is 4.3 against 8.5. So the weight is solid, and the card asks for a calm day.
- **Eye height forgotten:** 1.15 to 1.45 m too short.
- **Worked example:** 24 shoes of 24 cm = 576 cm; + 130 cm = 706 cm, about 7 m.
- **Table for 9–12:** distance × 0.6 at 30, × 1 at 45, × 1.7 at 60 (tan 30 = 0.58, tan 60 = 1.73); then add eye height.

## 3. Ages
9–12 only: the child guesses, tests, counts and works out the height. A younger brother or sister can count shoes along; the hazards and rules are the same.

## 4. Reuse of MS-1 parts: none
The card needs **no MS-1 part** and no size from the week 1 coupon. Every family prints the same two files. From station 1 it takes the idea only: check your zero first.

## 5. Steps (pages 4 and 5)
Before the session the grown-up has tied the weight on, stuck the high tape on the wall, cut the measuring string and chosen the tree.

Page 4, at the wall:
1. The child stands straight against the wall. The grown-up sticks a tape at the child's eye height: the **eye mark**. Measure it from the floor with the ruler; write it down.
2. **Check zero.** Two big steps back. Hold the gauge by its grip, one hand or both, look at the eye mark through both windows. The string must read 0.
3. Stretch the measuring string from the eye mark up to the high tape; pinch it there. Lay that length on the floor, straight out from the wall. Stick tapes at half of it (A), at its end (B) and at twice its length (C). Pick the string up.
4. **Guess:** at which tape will you stand when the string reads 45?
5. Start behind C. Stop, look at the high tape, the grown-up reads the string. Gauge down, one small step closer, stop, look again, until the string lies on the long line. Which tape is nearest to the middle of your foot? Past 45: gauge down, turn round, walk back behind C, start again.

Page 5, at the tree:
6. The sun check: the child's shadow points towards the tree.
7. Stop, look at the treetop, gauge down, move, until the string reads 45. Put the pencil down at the middle of your foot.
8. Walk to the trunk heel to toe and count your shoes. Measure one shoe with the ruler. Or the grown-up walks and the child counts.

**Indoors only** (no tree, wrong weather): count shoes from the spot at 45 to the wall; that and the eye height give the height of the high tape.

Page 6: the answer, then shoes × shoe length + eye height.

**It comes apart again:** tapes off; the string stays on the gauge, wound round its grip.
**Hands:** the child holds the gauge by the grip, one or two hands, left or right. The grown-up's hands are free, so the grown-up can hold the grip for a child who cannot. A child may also sit, always at the same height.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| no 0 at the eye mark | looking past the middle of a window, gauge leaning, child stood bent | middle of both windows; gauge upright; measure the eye mark again; turn or retie the knot at the back |
| string will not hang still | hand moves, breeze | stand still, wait 5 seconds; a calmer moment or day |
| string sticks to the gauge | the gauge leans sideways more than about 3 degrees | tip its top a little towards the grown-up until the string swings free |
| treetop not found in the window | the windows show little | look over the top first, then lift the gauge |
| tree far too short | eye height forgotten | add it |
| no room to walk back to 45 | wall or fence | a smaller tree or, for a narrow tree, the table for 60 |
| tree too tall, or 45 and 60 do not agree | a wide crown hides the real top from close by | a narrower tree, or 30 from further away |
| nearest to tape A or C | no 0, or tapes at the wrong place | check 0; check the tapes with the string; start behind C again |
| two people, two heights | normal up to about 1 m; a slope or a leaning top | measure again from the same side, sun behind you; take the middle (another side only at another time of day, because of the sun) |

## 7. Time
- **Printing:** 1 plate, about 2.2 h, about 62 g (slicer estimate: 61.9 g, 2.21 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 20 min. **Session:** about 50 min, with about 20 at the wall. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| gauge ×1 | 124 × 159 × 18.9 | scale 0 to 75, grip, two windows, hole for the string |
| weight ×1 | 32 across, 38 tall | solid, about 27 g; pulls the string straight |

**Needed, from home:** 1.5 m of string, 1 to 2 mm thick (30 cm for the weight, 1.2 m for measuring); tape; a 30 cm ruler; pencil and paper; a dark pen; scissors (grown-up only); a bare wall with 3 m of free floor; a tree about 4 to 10 m tall with a narrow or pointed top, on flat, open ground.
**Nice to have:** a book or a piece of card to write on.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Eyes and the sun:** never look at the sun, with the gauge or without it. The grown-up checks the sun before every look, also behind clouds; the child's shadow must point towards the tree, so the sun is behind the child. The rule stands on pages 3, 4, 5 and 6, wherever the child looks up.
- **Something hard near an eye:** two fingers of space; both windows are blunt, rounded blocks. The gauge is never at the eye while walking.
- **Trips and falls:** "stop, then look"; the grown-up watches the ground behind the child. The high tape goes only as high as the grown-up reaches from the floor. Nobody climbs.
- **Outdoors:** away from roads, cycle paths, water and steep edges; no dead branches, no wind.
- **Designed out:** the 15 m knotted string (trips, a toddler's neck) is gone: the child counts shoes. The longest string is 1.2 m and leaves the floor as soon as the tapes are down. Straw, clips and table holder are gone.
- **Weight:** about 27 g, blunt, on 12 cm of string. In use it hangs at least 60 mm in front of the face at 45 and 60 (CAD). Nobody swings it.
- **Small parts:** both parts are at least 30 mm across. Strings, tape and broken bits stay out of reach of children under 3.
- **Scissors:** grown-up only, before the session.
- No water, magnets, batteries, heat, pressure, glass or launched parts.

## 10. Science
- The angle between the line of sight and level equals the angle between the string and the gauge's 0 line. At 45 degrees the level distance and the height above the eyes are equal.
- It needs flat ground and a top that stands above the trunk. A slope of 1.5 degrees, a top 0.5 m off and the width of the crown are in the model.
- NGSS: using mathematics; planning and carrying out investigations. Indicazioni Nazionali: angles, triangles, measuring instruments, the vertical.

## 11. Licence provenance
CAND-476: https://nrich.maths.org/5382, https://www.rgs.org/schools/resources-for-schools/make-your-own-fieldwork-equipment-clinometer/, https://learn.k20center.ou.edu/lesson/537: the RGS page is all rights reserved (`research/candidates.jsonl`, CAND-479); the other licences are not stated or not verified. So all are read for understanding only and cited only. Measuring a height at 45 degrees with a hanging weight is a classical method. Redesign from concept: no geometry, text, picture or number copied. No outside source was used for the CAD.

## 12. Needs a human
No part has been printed. Not tried by anyone: finding a treetop through the two windows, how freely the string swings, the knots behind the small hole with thin string, reading the marks outdoors. The zero check and the wall are the check in each home.

## 13. Changes from the prepared spec
- **The wall comes before the tree.** The old door-frame check needed a sum before the child saw the rule. Now the string shows it, and the guess can be seen to be right or wrong. A tape on a bare wall also replaces the door, which can open.
- **Straw and S/M/L clips dropped:** two windows are part of the gauge. No fit to a bought straw, and the child sees round the windows, so the treetop is easier to find.
- **Knotted 15 m string dropped:** shoes, heel to toe.
- **Angle table** on the card, not in plastic (triage): three rows.
- **Weight:** 27 g instead of 12 g; the string swings 7 mm clear of the plate.
- **The grown-up reads the string**, so the thumb lock is gone. A grip was added above the scale, out of the string's way.
- **Dropped:** clipboard, story sections, the part for ages 6–8.
- **Print:** 56 g and 2.6 h planned, now 62 g and 2.2 h (slicer).
