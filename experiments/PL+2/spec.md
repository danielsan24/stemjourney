---
exp_id: PL+2
code: PL+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Shake Table Towers"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 30, 9-12: 40}
print_hours: 2.0
filament_grams: 67
source_candidates: [CAND-101]
licence_provenance: redesign-from-concept
status: prepared
---

# PL+2: The Shake Table Towers (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
Two equal springy towers stand side by side on one piece of card. The child slides the card left and right between two books: both towers sway alike. Then one tower gets a cross of two paper strips, and the same card shakes both again.

- **Question:** Can two strips of paper calm a shaking tower?
- **One thing changes:** the paper cross, on one tower and not on the other. Both stand on the same card, so they always get the same shake.
- **Answer:** yes. The tower with the cross moves 2 cm or less from side to side; the other still swings about 5 to 15 cm.
- **Idea:** when a tower leans, one corner-to-corner line gets longer. Paper bends easily but hardly stretches, so the strip on that line pulls tight and stops the lean. Two strips, one for each way.
- **Honest wording:** a cross is one of several ways to help a real building; it does not make one safe in every earthquake.

## 2. The numbers
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

**2000 simulated homes** (plastic, wall thickness, weight, damping, loose strips, tape, the way between the books, an uneven hand that starts slowly and gets faster, and a child's eye, all varied at once). Clear means at least 12 mm and 2.5 times more sway:

| arrangement | difference clear in | plain tower, side to side | with the cross |
|---|---|---|---|
| **chosen: one-piece towers, paper cross** | 99 % | 51 to 151 mm | 1 to 15 mm |
| roof made at the stock 15 % infill by mistake | 77 % | 18 to 84 mm | 1 to 14 mm |
| optional thick towers | 90 % | 24 to 142 mm | 2 to 16 mm |
| strips taped very loosely (3 to 6 mm) | 79 % | 52 to 149 mm | 19 to 34 mm |
| walls cut from a cereal box | 63 % (in 32 % they fold at once) | 9 to 127 mm | 2 to 15 mm |
| the prepared straw tower | 44 % | 0 to 14 mm | |

- Both plain towers look alike in the first shake in 100 % of homes.
- A plain tower's own beat: 1.6 to 2.6 swings a second, middle 2.1; a thick tower's: 2.3 to 3.3, middle 2.8.
- 9–12: at half its beat a plain tower sways about 2 cm, at its own beat about 10 cm, at 1.7 times the beat about 3 cm (middle home). Its own beat gives the most in 98 % of homes.
- What the grown-up tries the day before: the flick test on each tower and the whole card once.

## 3. Ages
| | 6–8 | 9–12 |
|---|---|---|
| does | tapes, slides the card, guesses, tapes the cross, slides again | the same, cuts the paper strips (round-tip child scissors, grown-up watching), then the "go further" |
| guess | points at one of three pictures | the same, with a reason |
| go further | | Find a tower's own beat: push the plain roof 2 cm aside with one finger, let go, tap once each time the roof comes back to the finger's side. Shake the card there and back once for each tap, then half as fast, then nearly twice as fast. When does the plain roof swing most? |
| session | about 30 min | about 40 min |

## 4. Reuse of other parts: none
The card needs no part of another station.

## 5. Steps (the same for both ages)
1. **Towers on the card.** Long side of the card towards the child. Flat fronts to the child, 11 cm from the near edge, 9 cm apart. The grown-up holds a tower; the child tapes both ends of its base to the card.
2. **Books.** Grown-up: one closed book flat on each side of the card, from 12 cm behind its near edge. Pencil in one gap, push everything together, pencil out and away.
3. **First shake.** Grown-up's hands flat on top of the books. The child holds the near edge and slides the card from book to book: slowly, then faster and faster, counting to twelve. Do both roofs swing alike?
4. **First strip.** Choose one tower. Tape a strip on its front, from low on the left to high on the right. The grown-up holds the roof from behind.
5. **Second strip** the other way: a cross. Flat and straight.
6. **Guess first.** Which of the three pictures?
7. **Second shake,** just like the first.
8. **Look:** which roof swings, and how far?

**It comes apart again:** peel the tape off.

## 6. If it doesn't work
| sign | do |
|---|---|
| both towers hardly swing in the first shake | go on a little longer and change speed slowly: about two times there and back each second works best |
| they do not swing alike | a base is loose: press the tape down again or use longer tape |
| the tower with the cross still swings a lot | a strip is baggy or its tape slipped: tape it again, flat and straight |
| the tape comes off the tower | wipe the plastic dry; 5 cm of tape, its end round the side |
| the card jams or slides over a book | thicker book with a hard cover; set the gap again with the pencil |
| a gap gets wider | stop, set it again with the pencil; press down a little more |
| the towers swing much faster than twice a second | roof too light: next time, 100 % infill |
| a roof swings too wide, or the roofs touch | stop, let them rest, then slide the card more slowly |
| a wall has gaps or breaks | stop, bin the bits; before the next session, print two thick towers |

## 7. Time
- **Printing:** 1 plate, about 2 h, about 67 g (slicer estimate: 67.3 g, 2.01 h at 100 % infill; `release/slicer.json`; sliced, not made yet). Two plates on a 180 mm bed.
- **Grown-up before:** about 20 min, with the trial the day before. **Session:** 30 or 40 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| tower ×2 | 76 wide, 170 tall, 26 deep | base, two thin springy walls and a heavy roof in one piece; both are the same |
| thick tower (optional, then ×2) | the same outside; walls 1.2 by 3.6, roof 22.4 deep | only if a wall comes out with gaps or breaks; the pair is about 85 g and 2.5 h (slicer estimate) |

**Needed, from home:** a flat piece of corrugated card from a box, 30 cm by 21 cm; 1 sheet of plain paper (two strips, 17 cm by 15 mm); sticky tape, 15 to 19 mm wide; a pencil; a ruler; 2 heavy books with hard covers, at least 2 cm thick; scissors; a firm, level table.
**Nice to have:** a smartphone to film in slow motion; markers to draw windows on the roofs.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no coins and no box to seal, no rubber band, no crank or cam, no loose small part, nothing launched. The roof's weight is part of the tower.
- **Fingers:** the card moves less than 12 mm, by hand. The child holds the near edge, 12 cm from the books; the grown-up's hands lie on top of the books.
- **Swinging roofs:** about 24 g, rounded corners, up to about 7 cm to each side. Faces stay 30 cm away.
- **Thin walls:** they can snap if somebody folds them, with a sharp edge. Never fold; a look before every session; bin at once.
- **Books:** closed, flat, 20 cm from every table edge. **Pencil:** put away before the card moves. **Scissors:** the grown-up cuts the card.
- **Feelings:** earthquakes can frighten children: a game with a small tower.
- **Small parts:** each tower is 17 cm tall; tape pieces at least 5 cm. All out of reach of children under 3.
- No magnets, heat, water, chemicals, pressure or batteries.

## 10. Curriculum
- NGSS: 4-ESS3-2 (reducing the impact of natural Earth processes), 3-5-ETS1-3 (fair tests on a model). Indicazioni Nazionali: Scienze (Earth, forces), Tecnologia (build and compare structures), Matematica (triangles and quadrilaterals).

## 11. Licence provenance
CAND-101 (`research/candidates.jsonl`; that entry has no source page, so there is no URL to give): a commercial kit-family title only; nothing beyond the title was read, no open licence, nothing adapted. Shake tables and cross bracing are public engineering ideas. Redesign from concept: no geometry, text or picture copied; no outside source or number was used for the CAD.

## 12. Needs a human
No part has been made yet. To try on a bench: the real beat and damping, how wide a child makes the roofs swing, how straight a child of 6 tapes the strips, whether tape holds on a textured print, how long the thin walls last. The grown-up's trial the day before is the check in each home.

## 13. Changes from the prepared spec
- **Crank, cam and base frame are gone:** the child slides the card between two books; a pencil sets the way.
- **The straw towers, floor plates and coin box are gone too, against the triage's advice.** Paper straws in sockets are too stiff: the tower's own beat is 8 to 40 swings a second, faster than a hand can shake. The sway would be 0 to 14 mm, and the difference clear in 44 % of homes. The new tower is one piece with two thin walls and a solid roof: about two swings a second, nothing to put together, no coins.
- **Two towers at once** on the same card, not one tower twice: nobody can shake twice in just the same way.
- **Cross of paper strips,** not card: even paper is enough, and it shows that a strip only pulls.
- **The search for the "worst speed"** with a timer and table became the 9–12 "go further", with tapping along. The ruler scale, the heavy-roof failure and the story sections went out.
- **Print:** 66 g and 2.2 h planned, now 67 g and 2 h (slicer).
