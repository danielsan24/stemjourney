---
exp_id: MA+2
code: MA+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Two-Arm Drawing Machine"
tier: optional
week: null
arc: 1
branches_from: MA-1
row: R10
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 1.4
filament_grams: 24
source_candidates: [CAND-020]
licence_provenance: redesign-from-concept
status: prepared
---

# MA+2: The Two-Arm Drawing Machine (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
The big gear (45 teeth) and the small gear (30 teeth) of station 2 mesh on their own board. Each gear moves one arm; the arms are linked, and a marker at the end of the long arm draws. The child turns the big gear by its handle, stops each time its arrow points at its triangle, and looks whether the pen is back on its starting dot. Then the short arm goes into the other hole and the child draws again.

- **Question:** How many turns of the big gear bring the pen back?
- **One thing changes:** the hole of the long arm that the short arm's peg is in, 1 or 2.
- **Answer:** two turns, both times. The drawing changes, the number of turns does not.
- **Idea:** after one turn the big gear is back, but the small one has made one and a half turns. After two turns of the big gear the small one has made three: both are back, so the pen is too.
- **Honest wording:** the count is exact because teeth are counted. The line itself misses its start by a few millimetres, because the joints have play.

## 2. The numbers
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| short arm in | pen to its dot after 1 turn | after 2 turns, middle home (19 of 20 homes under) | drawing, wide × high |
|---|---|---|---|
| hole 1 | about 12 cm (115 mm) | 2 mm (5.4 mm) | 166 × 107 mm |
| hole 2 | about 10 cm (97 mm) | 2 mm (7.0 mm) | 180 × 71 mm |

**1000 simulated homes** (print size, play, marker, small gear one tooth off, stopping the arrow, creeping tape, a child's eye, all varied at once). "Seen" = the machine turns freely, the pen looks far from its dot after one turn and back after two, in both holes, and the two drawings differ in shape by more than a quarter:

| arrangement | seen in |
|---|---|
| **chosen: both arrows point the same way at the start, pen in a stand with its own foot** | 99.6 % |
| the small gear on the start mark it has in station 2 | 0 % (the arms come too near a straight line, or the stand hits the board) |

Clamped to the arm without a stand, the marker could lean until its tip lags about 6 mm. The model does not know a child's hands, the ink, or a stand that is knocked over.

## 3. Ages
6 to 12, as in the selection record; difficulty 2 stays. Ages 6 to 8: about 40 min; the grown-up presses the pins in, lays the paper or lowers the arms if that is tricky. Ages 9 to 12: about 50 min.
**Go further (9 to 12):** the small gear has 30 teeth. What if it had 36 teeth? Count in steps of 45 and in steps of 36 until the two rows meet: at 180. How many turns of the big gear is that? 4 turns. On paper only; nothing to print.

## 4. Reuse of other parts, checked against the CAD
From MC-1 (station 2), unchanged and imported, not retyped (`experiments/MC-1/cad/mc_1.py`): module 2 (line 25), hole A for the 45-tooth gear and hole B for the 30-tooth gear, 75 mm apart (lines 78 and 79), crank holes of 6.3 mm (line 61), 30 and 20 mm from the middle (line 510), thin peg 6.0 × 4.0 mm (lines 63 and 65).
- The prepared spec had crank holes of 4.5 mm: they are 6.3 mm.
- Only one 45-tooth gear exists; a second one is not printed. The 15-tooth gear and the knob are not used.
- A pin's tail stands 16.4 mm below the board: the board keeps its feet, and nothing is laid flat on card.
- The highest point on the board is a pin's head, 31.6 mm above the table: the arms pass 1.4 mm above it.

A family without station 2 prints board ×1, gear45 ×1, gear30 ×1, pin_M ×2: about 54 g, about 2.5 h (slicer estimate; one plate, two on the A1 mini).

## 5. Steps (pages 4-5)
1. **Gears:** gear on its pin first, then the pin clicks into the board: big gear in hole 45, small gear in hole T30. The big gear's arrow points at its triangle, the small gear's arrow the same way (not at the triangle beside T30, its mark in station 2).
2. **Board and paper:** triangle side away from you. The grown-up tapes the board down (two near corners, right-hand edge). Pinch a fold in the middle of a long edge of the paper. Push that edge under the board against its two feet, fold in line with the triangle; tape the tips of the corners (the grown-up tears the strips).
3. **Handle and long arm:** thin peg of the handle into the big gear. Pen stand on the paper, marker's side away from the board. Long arm, numbers up, over the handle and over the pen stand.
4. **Short arm:** long foot with its thin peg into the small gear, thick peg into hole 1.
5. **Marker:** cap off and onto its other end; the tip just touches the paper; rubber band round marker and pen stand, in the groove.
6. **Guess:** how many turns until the pen is back at its start?
7. **Turn** slowly, by the handle. Stop each time the big arrow points at its triangle: is the pen back on its dot? A few millimetres beside it counts as back. Count.
8. **Hole 2:** rubber band off, marker out, short arm and long arm off, new paper; both arrows the same way (if not, one more turn of the big gear); everything on again, thick peg into hole 2.
9. **Turn and count again.** Lay the two drawings side by side.

**It comes apart again:** marker first; the arms, the handle and the pen stand lift straight up; the pins pull out when their split tips are squeezed (the grown-up).

## 6. If it doesn't work
In full in `contract.json`, `failure_rows`: the small gear will not go down; the arms will not go down; the handle lifts out; gaps in the line or a pen stand that rocks; the pen stand falls over; the line smudges; the pen misses its dot by more than 1 cm; it sticks (a pin not clicked in, or the foot caught on the edge of the paper or on tape); the pen is back after only 1 turn or the arms nearly close up (the small gear started the wrong way). For the grown-up, at the test fit (page 2): the handle lifts out by itself (`handle_L`), a gear is stiff on its pin (S or L pin of station 2).

## 7. Time
- **Printing:** 1 plate, about 1.4 h, about 24 g (slicer estimate: 23.5 g, 1.39 h; `release/slicer.json`; sliced, not printed). The volume model says 26.8 g and 0.9 h.
- **Grown-up before:** about 15 min, with one build the day before. **Session:** 40 min (6 to 8), 50 min (9 to 12). **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| pen stand ×1 (file `stand`) | 51 × 44 × 62 | stands on the paper, keeps the marker upright, carries the end of the long arm |
| long arm ×1 (`long_arm`) | 149 × 16 × 4 | from the handle to the pen stand; holes 1 and 2 |
| short arm ×1 (`short_arm`) | 86 × 14 × 17 | from the small gear to hole 1 or 2; its two pegs are part of it |
| handle ×1 (`handle`) | 39 × 14 × 10 | turns the big gear and carries the long arm |

Only if the handle lifts out by itself: `handle_L` ×1, thin peg 6.15 instead of 6.0 mm (`fit_variants.3mf`).

**From station 2:** board, big gear (45), small gear (30), two pins.
**Needed, from home:** 2 sheets of paper, A4 or Letter; 1 washable felt-tip marker, 8 to 14 mm thick; 1 thin rubber band, 5 to 8 cm long when it lies flat; sticky tape; a firm, flat table with 50 x 55 cm free.
**Nice to have:** a second marker in another colour, as thick as the first; a pencil for the guess and the count.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no cutting, water, magnet, heat or launched part. Turned only by hand. No loose part under 30 mm: the short arm's pegs are part of it, the smallest new part is the handle (39 mm), the smallest of all a pin (30 mm).
- **Pinch:** gear teeth and arms. Only the handle is held; the short arm stays 29 mm or more away from it. Other hand, long hair and loose sleeves away.
- **Eyes and point:** the marker stands upright, nobody bends over it; it comes out before anyone moves the arms.
- **Rubber band:** the grown-up winds it; nobody lets it fly. **Marker cap:** on the marker's other end at once; it can choke.
- **Broken parts:** a snapped peg is a small part: into the bin at once.
- **Small children:** pins, handle, rubber band, cap and broken bits out of reach of children under 3.

## 10. Curriculum
- NGSS practices: developing and using models; using mathematics (common multiples); planning and carrying out investigations. Indicazioni Nazionali: Matematica (multiples, figures), Tecnologia (use and describe a simple mechanism), Arte e immagine.

## 11. Licence provenance
CAND-020 (SEED-020): "Mathematical Drawing Machine", no source page; licence not verified, so treated as not allowed. Two cranks and two linked arms are a generic mechanism. Redesign from concept: no geometry, text or picture copied; no outside number was used for the CAD.

## 12. Needs a human
No part has been printed. Still to try on a bench: whether the line dries before the foot of the pen stand slides over it; whether the foot rides over the paper's near edge without catching; whether the marker presses hard enough; whether the handle stays in its hole when a child of 6 turns it. The grown-up's trial the day before is the check in each home.

## 13. Changes from the prepared spec
- **Gear bar and second 45-tooth gear are gone;** the board of MC-1 is used as it is. So there is no "same speed" setting; the comparison is hole 1 against hole 2.
- **The big gear is turned directly,** not by a 15-tooth driver: the count is 2 turns instead of 6.
- **New question:** how many turns until the pen is back. The answer is counted, not judged from a pattern.
- **The pen stands on its own foot.** The old holder hung from the arms and leaned; its weight, a snail block, weighs only about 2 g.
- **A V with a rubber band** takes markers of 8 to 14 mm. Three sizes of holder are not needed.
- **Loose arm pins are gone:** two pegs belong to the short arm, the third is the handle.
- **Both arrows point the same way at the start,** not at MC-1's two marks: there the arms would nearly lie in line.
- **Print:** 48 g and 1.5 h planned, now 24 g and 1.4 h (slicer). The story sections went out.
