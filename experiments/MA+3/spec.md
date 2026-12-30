---
exp_id: MA+3
code: MA+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "Soap Film Shortcuts"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 1.42
filament_grams: 35.5
source_candidates: [CAND-308]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+3: Soap Film Shortcuts (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
Two small boards: a base with pins, and a frame with cling film as a clear top. Dip a board in soapy water, lift it flat, look down through the clear top: upright soap films run like roads from pin to pin. First three pins, then four.

- **Question:** Four pins in a square. Which roads will a soap film build to join them?
- **One thing changes:** the number of pins, three, then four. Pin to pin is 60 mm on both boards.
- **Answer:** two forks joined by a short bridge. Not the sides, not a big X.
- **Idea:** a soap film pulls itself as small as it can. All films here are equally high, so a smaller film is a shorter road. Films always meet in threes, with three equal angles (120°). Where four would meet, the crossing pulls apart into two forks.
- **Honest wording:** the film does not know the shortest road. It slides to a shorter one close by, until no small move makes it shorter. With four pins in a square the bridge can lie one way or the other; both roads are equally long, and no road that joins the four pins is shorter.

## 2. The numbers, and how sure they are
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| pin middle to pin middle | film's road | compare |
|---|---|---|
| three pins | 104 mm: three roads of 35 mm | along two sides 120 mm |
| four pins | 164 mm: four roads of 35 mm and a bridge of 25 mm | along three sides 180 mm; big X 170 mm; all round 240 mm |

- **Seen by eye:** the bridge is 18 to 25 mm long in 9 of 10 simulated homes. 10 mm is enough to tell it from an X.
- **Measured on the child's drawing (9-12):** 162 to 167 mm, "about 16 cm", against 18 cm: 5 times the noise. Drawing a fork 7 mm off adds only 2 mm. Against the big X the difference is 5 mm, less than twice the noise: the card never asks for that comparison.

**2000 simulated homes** for each arrangement (folds and sagging of the clear top, a frame that sits askew, film edges that stick, share of good dips, life of the films, the child's looking time, all varied at once):

| arrangement | two forks, bridge at least 10 mm | seen whole at the first dip | seen in five dips |
|---|---|---|---|
| **chosen: pins 60 mm apart, clear top pulled smooth** | 100 % | 57 % | 95 % |
| pins 40 mm apart (bridge only 15 mm) | 100 % | 57 % | 95 % |
| clear top left loose, folds 2 to 4 mm | 95 % (roads bent) | 55 % | 90 % |
| the prepared spec: an open ring as the top | 0 % | 0 % | 0 % |

The last row is an argument, not a simulation: a soap film cannot end in the air. Without a top there is nothing to hold its upper edge.

**What is not known:** how often a dip leaves films on every pin (40 to 95 % assumed) and how long they live (6 to 60 s assumed). The shape is sure; the dips are the least certain part. So the grown-up dips the triangle board once before the child joins: if soap films stand between the pins for ten seconds, it will work. If not: lift more slowly, then 50 ml more dish soap.

**Why flat and slow:** under the clear top the water is one body that clings to every pin. As it sinks, air comes in from the sides, and the body thins until its faces meet: one set of films, tied to all pins. A board lifted on its edge can lose the last pins. Air caught under the clear top leaves a closed ring.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | presses on the frames, dips, looks, draws the roads on the dots, points at a guess | the same, with a reason: "How did three pins look?" |
| go further | | measures the film's road on the drawing, piece by piece, and the way along three sides with a ruler: about 16 cm against 18 cm |
| session | about 30 min | about 40 min |

## 4. Reuse of other parts: none
The card needs no part of another station. The prepared spec named none; none is used.

## 5. Steps (pages 4 and 5; the same for both ages)
1. **Triangle frame on:** clear top down, holes over the pins of the triangle base. Press straight down with flat fingers beside the pins until it stops.
2. **Dip:** hold the two ears, slide the board in on a slant so that no air stays under the clear top, lay it flat on the bottom.
3. **Lift:** keep it flat, straight up, slowly, count to five. Stand it on the towel.
4. **Look and draw:** straight down through the clear top. Draw the roads on the three dots.
5. **Square frame on** the square base, the same way.
6. **Guess first:** which of the three pictures?
7. **Dip and lift** the square board.
8. **Look and draw** on the four dots. Dip it three times: is it the same each time?

**It comes apart again:** pull each frame straight up. Nothing clicks or locks.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| no film, or it pops at once | lifted too fast, foam, weak mix | wet the whole board, lift more slowly, scoop off the foam; then 50 ml more dish soap (grown-up) |
| a pin has no film | lifted askew | lay it flat on the bottom, lift it level |
| a closed ring or a bubble | air caught under the clear top | dip again on a slant, then lay it flat |
| the film pops before the drawing is done | films live a few seconds to a minute | look first, then draw; dip again and draw the rest |
| the roads are bent, or the cling film came loose | folds in the clear top, wet tape | stop; the frame off, dry it, tape on a new piece of cling film, smooth like a drum (grown-up) |
| the films are hard to see | light, or a puddle on top | window light from the side, look straight down, tip the puddle off |
| each dip looks different | the bridge can lie two ways | a finding: draw both |
| the frame lifts off | not pressed down | press again beside every pin |
| the frame will not come off | wedged | the grown-up holds the base and pulls straight up, a little at each corner in turn |

## 7. Time
- **Printing:** 1 plate, 1.42 h, 35.5 g (slicer estimate, `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 20 min: dots, clear tops, soapy water, one trial dip. **Session:** 30 or 40 min. **Clearing up:** 10 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| triangle base ×1 | 100 × 64 × 26.4 | plate, three tapered pins, two ears |
| triangle frame ×1 | 72 × 64 × 3 | holds the cling film |
| square base ×1 | 100 × 72 × 26.4 | plate, four tapered pins, two ears |
| square frame ×1 | 72 × 72 × 3 | holds the cling film |

**Needed, from home:** a plastic washing-up bowl with a flat bottom 16 to 25 cm across; 2 litres of lukewarm tap water; 200 ml of dish soap for washing up by hand, and 100 ml spare for the remedies (twice 50 ml, or one more litre of the mix); cling film, 2 pieces of about 11 × 11 cm and 2 spare ones; about 50 cm of waterproof plastic sticky tape, not paper or masking tape; a pair of scissors (grown-up only); a measuring jug; 2 towels; 2 sheets of paper; a pencil; a ruler.
**Nice to have:** coloured pencils, one colour for each dip; a smartphone for a photo from above (grown-up, dry hands, well away from the bowl).
**Bought:** nothing.

The mix stands 4.5 cm deep in the widest bowl; the board needs 2.6 cm. In a bigger bowl or a sink: more of the same mix, 100 ml of dish soap to each litre.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no loose pins (they would be small parts: each is one piece with its base); no straw and no blowing over soapy water; no glass top; no heat, magnet, pressure or launch.
- **Water:** 2 litres in a bowl on a towel, in the middle of a level table. The grown-up fills, carries and empties it. A child is never left alone with it; it is emptied straight after the session.
- **Soap:** only dish soap for washing up by hand, never dishwasher detergent, no other cleaner. Faces well above the bowl. In an eye: rinse with plenty of clean, lukewarm tap water. Sore hands: the grown-up dips. Nobody drinks it.
- **Slippery floor:** wipe drips and spills at once.
- **Cling film:** can stop a child's breathing. The roll and all pieces stay with the grown-up, never near a face; scraps go in the bin.
- **Pins:** blunt, 4.4 mm across at the tip, 24 mm high. Boards stay flat on the table, away from faces, never on a chair or the floor. A sideways push of about 24 N at the tip breaks a pin (model estimate): press beside the pins, straight down.
- **Small parts:** every printed part is more than 6 cm long. A snapped pin is small and can choke: the foot of each pin is checked before every session, broken bits go in the bin. All of it stays out of reach of children under 3.

## 10. Curriculum
- NGSS: science practices "developing and using models" and "analysing and interpreting data". Indicazioni Nazionali: Matematica (angles, shortest ways, measuring length), Scienze (properties of liquids).

## 11. Licence provenance
CAND-308: "Soap films on frames", https://www.arvindguptatoys.com/toys/soapfilm.html; licence not stated on the fetched page, treated as not allowed. Redesign from concept: no geometry, text or picture copied. That soap films meet in threes at 120° and join pins by short roads is classical science. No outside source or number was used for the CAD.

## 12. Needs a human
No part has been printed. Still to try on a bench, in this order: the share of dips that leave films on every pin; how long they last with ordinary dish soaps; whether the cling film stays smooth and taped through ten dips; how well the films show on dark and light plastic; the breaking push on a pin.

## 13. Changes from the prepared spec
- **The three wire frames are gone** (triage), and so is the 120° gauge: the shape is seen by eye.
- **The open ring on top could not work.** A soap film cannot end in the air. The top is now a frame with cling film stretched under it: clear, level inside, from the home kit.
- **Two small boards instead of one plate for both** (the triage's idea): one plate for three or four pins needs loose pins, which are small parts, or a spare pin, which catches a film. Both boards together are 35.5 g.
- **No sugar and no waiting.** Kitchen sugar at 4 % hardly changes the mix; more dish soap is the simpler remedy. No teaspoon is needed.
- **No straw:** dipping again does the same job without blowing over soapy water.
- **Pins:** two boards with pins 60 mm apart, films 18 mm high instead of 25: less water is needed.
- **New for 9–12:** measuring on the child's own drawing, not on a film that is about to pop.
- **Print:** 50 g and 2.8 h planned, really about 90 g; now 35.5 g and 1.42 h (slicer). The story sections went out.
