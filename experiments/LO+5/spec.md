---
exp_id: LO+5
code: LO+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "Push-Stick Logic Gates"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [9-12]
difficulty: 2
session_minutes: {9-12: 35}
print_hours: 1.6
filament_grams: 47
source_candidates: [CAND-404]
licence_provenance: redesign-from-concept
status: prepared
---

# LO+5: Push-Stick Logic Gates (activity card)

An activity card (`design/CARD_TEMPLATE.md`), English only. The words to print are in `contract.json`.

## 1. What the card does
A tray lies flat on the table. Two push sticks, A and B, push a middle piece, and the middle piece pushes a slide with a small window. Out is 0, pushed in is 1. The window shows the answer of the machine: 0 or 1. The child tries all four pushes with the U-piece and writes them in a table. Then the bar takes the U-piece's place, the child guesses and tries again.

- **Question:** The bar replaces the U-piece. When will the window show 1 now?
- **One thing changes:** the middle piece.
- **Answer:** only when both sticks are pushed in. With the U-piece one stick was enough.
- **Idea:** the shape of a part can hold a rule. The U-piece cannot turn, so its middle goes the full 28 mm with one stick or two: OR. The bar can turn, so with one stick its middle goes half as far, about 14 mm. That is less than the gap of 18 mm in front of the window slide: AND.
- **Honest wording:** this is a model of a logic gate, not a computer. "OR" here means A or B, or both. In a phone, tiny electric switches do the job, not sticks.

| push | U-piece | bar |
|---|---|---|
| nothing | 0 | 0 |
| A | 1 | 0 |
| B | 1 | 0 |
| A and B | 1 | 1 |

## 2. The numbers
Model: `model.py`, results `expected.md`. All are **model estimates, not bench-tested**.

| | way of the middle | way of the window slide |
|---|---|---|
| U-piece, one stick or both | 28 mm | 10 mm: 1 |
| bar, one stick | 14 mm | 0 mm: 0, with 2.5 mm of the gap left |
| bar, both sticks | 28 mm | 10 mm: 1 |

**4000 simulated homes** (print errors, friction, how far and how fast a child pushes, a bent bar, how steeply the tray is tipped, a child's reading, all varied at once). "Right" = the window shows the right figure in all eight tries and nothing sticks:

| arrangement | right in |
|---|---|
| **chosen: push 28 mm, gap 18 mm, A and B pushed together** | about 98 % |
| the same, for "both" one stick after the other | about 98 % |
| gap 14 mm, exactly half a push | about 95 % |
| sizes of the prepared spec: push 10 mm, gap 5 mm | about 47 % |

Weak spots: a flicked stick throws the bar on (11 mm at half a metre a second), and a tray that was not tipped home still shows the last answer. Both have a line in the step and a help row.

## 3. Ages
9 to 12, as in the selection record, about 35 min. A younger sibling can push the sticks and call out the figure.
**Go further:** (a) Two rules from daily life: "The bell rings if someone presses the front button or the back button." "The box opens with the key and the code." Which middle piece does each one need? Write the table first, then try it. (b) On paper: swap every 0 and 1 in the window column of the bar's table. Say the new rule in words (1, unless A and B are both in).

## 4. Reuse of other parts: none
The prepared spec reuses no Core part, and neither does the card.

## 5. Steps (page 3)
1. **Tray** flat, A and B towards you. **Window slide** into its channel, tip towards you: the window shows 0.
2. **Push sticks** into grooves A and B, heads towards you.
3. **U-piece** in, arms pointing away from you.
4. **Try four pushes:** nothing, A, B, both together. One hand holds the tray, the other pushes slowly until the stick's head touches the tray. Read the window, write 0 or 1.
5. **Bring everything home** after every push: near edge on the table, lift the far edge about 11 cm until everything has slid towards you, lay it flat.
6. **Guess:** the bar replaces the U-piece. When will the window show 1 now?
7. **U-piece out, bar in,** peg down into the long slot.
8. **The same four pushes,** bringing everything home after each. Fill in the second table.

**It comes apart again:** everything lifts straight up; nothing clicks.

## 6. If it doesn't work
| sign | cause | do |
|---|---|---|
| the window already shows 1 before you push | tray not tipped | tip again, a little steeper, until everything has slid home |
| the window stands between 0 and 1 | stick not right in | push until its head touches the tray |
| the bar or the slide shoots forward | pushed too fast | tip home, push slowly: count to two |
| the bar slips sideways | peg not in the slot | peg down, in the long slot |
| the U-piece does not go in | wrong way round | arms away from you |
| a piece sticks | a string of plastic | do not force it: lift it out, pick the strings off |
| the whole tray slides away | nobody holds it | hold it with the other hand |

## 7. Time
- **Printing:** 1 plate, about 1.6 h, about 47 g (slicer estimate: 46.7 g, 1.6 h; `release/slicer.json`; sliced, not printed).
- **Grown-up before:** about 10 min, with eight tries the day before. **Session:** 35 min. **Clearing up:** 5 min.

## 8. What you need
| printed part | size (mm) | what it does |
|---|---|---|
| tray ×1 | 82 × 152 × 9.4 | two grooves marked A and B, a yard with a long slot, a channel with the figures 0 and 1 |
| push stick ×2 (file `stick`) | 16 × 69 × 12 | the inputs; both are the same |
| window slide ×1 (file `slide`) | 22 × 43 × 4 | its window stands over 0 or over 1 |
| U-piece ×1 (file `u_piece`) | 76 × 38 × 8 | middle piece that stays straight |
| bar ×1 | 72 × 6 × 10 | middle piece that can turn; peg underneath |

**Needed, from home:** a pencil; 1 sheet of paper for your own tables ("go further"; the two result tables are on the card); a flat, level table with 40 x 40 cm free.
**Nice to have:** a marker, to colour the cut figures 0 and 1.
**Bought:** nothing.

A1 mini: native fit.

## 9. Safety
In full in `contract.json`, `required_lines`.
- **Designed out:** nothing stands up or is lifted off the table, so nothing tips over; no rubber band, magnet, water, heat, spinning or launched part. No loose part is under 30 mm; the smallest is 43 mm long.
- **Pinch:** between a stick's head and the tray, and between the pieces inside. The push is light (under 1 N) and the child makes it. Push from behind, slowly, fingers out of the tray.
- **Broken parts:** the bar's peg is 6 mm across: a snapped one is a small part and goes into the bin at once. Nobody forces a stick or leans on the tray.
- **Small children:** all parts and broken bits out of reach of children under 3.

## 10. Curriculum
- NGSS practices: using mathematics and computational thinking; developing and using models. Indicazioni Nazionali: Matematica (the connectives "and", "or", "not"; tables), Tecnologia (how a simple machine follows a rule).

## 11. Licence provenance
CAND-404: demofox blog, "Mechanical Computer Quest" posts (https://blog.demofox.org/2012/11/), licence not stated, so treated as not allowed. Mechanical OR and AND are a public idea. Redesign from concept: no geometry, text or picture copied; no outside number was used for the CAD.

## 12. Needs a human
No part has been printed. Still to try on a bench: everything sliding home at 45 degrees, the bar stopping short of the slide with one stick, a fast push, thumb and finger on both sticks, the figures without a marker. The grown-up's eight tries the day before are the check in each home.

## 13. Changes from the prepared spec
- **One flat tray instead of two standing frames.** The sticks stay where they are pushed, so one hand is free to hold the tray and later to write. Nothing can tip over. Tipping the tray brings everything home, instead of a rubber band.
- **Gone, as the triage says:** the NOT see-saw, its rubber band, the second frame and the chaining. NOT is now a thinking question.
- **OR and AND differ in one part only,** the U-piece or the bar. Before, the crossbar was fixed to the output stick and the AND kit had four loose pieces.
- **AND is a guess and a test, not an open design.** The loose pieces gave a push of 10 mm with a gap of 5 mm: right in under half of the simulated homes. The push is now 28 mm and the gap 18 mm.
- **The output is a figure in a window,** 0 or 1, not a stick that stands higher or lower.
- **Print:** 66 g and 2.0 h planned, now 47 g and 1.6 h (slicer). The story sections went out.
