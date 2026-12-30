---
exp_id: CH+4
code: CH+4            # topic code (design/topic_codes.yaml; never edit here first)
title: "Molecules You Can Hold"
tier: optional
week: null
arc: 5
branches_from: CH-1
row: R07
bands: [9-12]
difficulty: 2
session_minutes: {6-8: null, 9-12: 35}
print_hours: 2.41
filament_grams: 67.0
source_candidates: [CAND-271]
licence_provenance: redesign-from-concept
status: prepared
---

# CH+4: Molecules You Can Hold (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only, 6 pages (`pages.json`). The words to print are in `contract.json`.

## 1. What the card does
Nine printed balls with letters, four pegs and two links build three molecules, one after the other: water, carbon dioxide, methane. The holes point where scientists have measured the bonds. A sheet of paper shows the shape: its corner is a square corner, its long edge is straight.

- **Question:** Water and carbon dioxide each have three atoms. Do they have the same shape?
- **One thing changes:** the middle atom.
- **Answer:** no. Water is bent, a little wider than the corner of the paper (104.5°). Carbon dioxide is straight (180°). Methane, with five atoms, is a pyramid that stands on any three hydrogens (109.5°).
- **Idea:** the bonds of a middle atom point as far apart as they can. In water the oxygen has two more pairs of electrons that make no bond. They need room too.
- **Honest wording:** the holes were put there by us, from measurements. The model copies a shape; it does not prove it. Real atoms are not coloured balls on pegs, and they sit much closer together. The models are 420 to 490 million times bigger than the molecules, bond for bond: the card says "more than 400 million".

## 2. The numbers, and how sure they are
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| what the child sees | model | in 9 of 10 simulated homes |
|---|---|---|
| water: letter H outside the paper's corner | 11.8 mm | 6 to 18 mm; the whole letter is outside in 98.7 % |
| carbon dioxide: letter O beside the paper's edge | 0 mm | 6 mm to either side; the letter is 8 mm tall |
| methane: hydrogens on the table | 3 of 4, 90 mm tall | geometry |
| push that seats a peg / a link | 16 N / 15 N | 9 to 25 N / 9 to 24 N |
| pull that draws it out | 5 N / 5 N | 2 to 9.5 N / 2 to 9 N |

**2000 simulated homes** (printer, stiffness, friction, tired springs, play in the joints, paper laid askew, reading error, all varied at once):

| arrangement | share of homes in which it works |
|---|---|
| **chosen: one size of slit peg and link** | 97.5 % |
| plain peg without a slit, one size (joint only) | 39.5 % |
| plain peg without a slit, best of S, M and L (joint only) | 78 % |

"Works" means: every joint goes in with 40 N or less, holds 1 N or more, water looks bent and carbon dioxide straight. The heaviest thing that hangs from one peg weighs under 0.9 N, computed as if solid.

**What is not known:** the friction and the spring of printed PLA, and the push a child of 9 gives (40 N assumed). So the grown-up tries every joint once, the day before.

## 3. Ages
9–12 only. The child guesses, builds, looks with the paper and explains from the holes. Go further: draw the three shapes from above, or ask why four hydrogens never lie flat. A younger child can count atoms and find letters. Session about 35 min.

## 4. Reuse of other parts: none
The card needs no part of another station. The prepared spec named none.

## 5. Steps (pages 4 and 5)
1. **Guess first,** with the box closed: both straight, both bent, or one of each?
2. **Pegs in:** stand two hydrogens on the table, hole up. Turn a peg until it slips in, push it down until it stops.
3. **Water:** push the water oxygen (two square holes) down onto one peg, then onto the other. Lay it down, letters up.
4. **Look:** the corner of the paper on the O, one edge over one H. Where is the other H?
5. **Carbon dioxide:** a link into each slot oxygen, then push the slot carbon down onto one link and onto the other.
6. **Look:** the long edge of the paper over one O and the C. Where is the other O?
7. **Take the water apart,** pulling straight. Its two hydrogens and pegs are needed again.
8. **Methane:** pegs in all four hydrogens; push the four-hole carbon onto them, one by one.
9. **Stand it on the table.** How many hydrogens touch? Turn it over and count again. Then count the pieces back into the box.

**It comes apart again:** a straight pull on two balls. Nothing clicks, locks or springs away.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| a ball falls off its peg or link | loose spring | push it in until it stops; then one turn of sticky tape round that end (grown-up; nobody has tried this yet) |
| a peg will not go in | not lined up, or a thin plastic thread in the hole | a quarter turn; clear the hole; the grown-up pushes it straight down on the table |
| a link will not go in | square hole, or not lined up | links fit only the flat slots; line it up; the grown-up pushes a stiff one straight down on the table |
| two balls will not come apart | tight | pull straight, never sideways; the grown-up pulls |
| the molecule rocks | a letter looks sideways | that ball off, turn it, push it on again |
| the other H is under the paper | paper askew, peg not home | lay the paper again; push both pegs in |
| the letters of carbon dioxide are not in line | the same | the same, with the links |
| a peg snaps | sideways force | stop; bits in the bin; a new peg before the next session |

## 7. Time
- **Printing:** 1 plate, 2.41 h, 67.0 g (slicer estimate, `release/slicer.json`; sliced only).
- **Grown-up before:** about 15 min: clear the pieces, test fit, build each molecule once. **Session:** 35 min, with 5 min to count the pieces back.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| hydrogen ball ×4 | 32 across | end atom, one square hole, letter H |
| water oxygen ×1 | 34 across | two square holes, 104.5° apart, letter O |
| slot oxygen ×2 | 34 across | end atom of carbon dioxide, one slot, letter O |
| four-hole carbon ×1 | 36 across | four square holes, 109.5° apart, letter C |
| slot carbon ×1 | 36 across | two slots, opposite, letter C |
| peg ×4 | 36 × 7.5 × 6.6 | single bond, slit at both ends |
| link ×2 | 36 × 13 × 4 | double bond, two bars |

15 pieces. **Needed, from home:** paper, 1 sheet, A4 or Letter, with square corners. **Nice to have:** a pencil; sticky tape, for a loose peg; a cardboard box with a lid for the pieces. **Bought:** nothing.

Shrink pass: the first CAD (balls 33, 35 and 37 mm) sliced at 71.6 g and 2.52 h, model 80.3 g. Balls 1 mm smaller: 67.0 g and 2.41 h, model 75.2 g. Smaller still would bring the hydrogen close to the 30 mm floor; hollow balls save nothing, because their inner walls weigh as much as the light infill.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** no magnets, no chemicals (the optional fizz cup is gone), no loose size variants, no small parts, no blade, heat, water or pressure.
- **Small parts:** every piece is 32 mm or more in one direction. A snapped half of a peg would be about 12 mm long and can choke: pegs and links are looked over before every session, broken bits go in the bin, all of it stays out of reach of children under 3. Count 15 pieces back.
- **Pinch:** fingers stay out from between two balls; the grown-up does the stiff ones.
- **Balls on the floor:** pick them up at once. Nobody throws them. Nothing goes in the mouth.
- **Stop** if a peg, a link or a ball cracks, or a bit snaps off or stays stuck in a hole.

## 10. Curriculum
- NGSS: 5-PS1-1 (matter is made of particles too small to be seen); practice "developing and using models". Indicazioni Nazionali: Scienze (matter and its models), Matematica (angles, solid shapes).

## 11. Licence provenance
CAND-271: Prusa blog "Stampiamo degli atomi" (https://blog.prusa3d.com/it/stampiamo-degli-atomi-lapprendimento-della-chimica-a-scuola-non-deve-essere-noioso_74320/), © blog; model licence not checked. Redesign from concept: no geometry, text or images copied. Bond angles and lengths: NIST Computational Chemistry Comparison and Benchmark Database, SRD 101, experimental geometries, read 2026-12-30: https://cccbdb.nist.gov/exp2x.asp?casno=7732185 (water), https://cccbdb.nist.gov/exp2x.asp?casno=124389 (carbon dioxide), https://cccbdb.nist.gov/exp2x.asp?casno=74828 (methane); facts, cited only.

## 12. Needs a human
No part has been made. Still to try on a bench: push and pull of every joint, ten times each; whether the springs tire; one turn of tape on a loose end; the push of a child of 9; the roofs of the square holes; whether the balls stay on the plate.

## 13. Changes from the prepared spec
- **One peg size** (triage). A plain peg in S, M and L would hold in 78 % of homes; a slit peg that springs holds in one size. Round pegs became square: the side-lying holes stand on a corner and need no support, and the peg grips alike in all four ways of turning.
- **Four hydrogens instead of six, 4 pegs instead of 8, one molecule at a time** (triage): 15 pieces instead of 21.
- **No protractor card.** A sheet of paper laid on top shows bent against straight without glue, cutting or reading degrees.
- **No fizz cup,** so no chemicals and no spills.
- **The straight water that "will not fit" is gone:** the holes do not let a child try it. The guess comes first, with the box closed.
- **Balls** 32, 34 and 36 mm instead of 30, 33 and 36, solid with light infill instead of thin shells, each with a flat side opposite its letter, so that the molecules lie still.
- **Print:** 70 g and 2.3 h planned; now 67.0 g and 2.41 h (slicer). Session 35 min instead of 50. The story sections went out.
