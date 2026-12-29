---
exp_id: OP+5
code: OP+5            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Spinning Picture Drum"
tier: optional
week: null
arc: 3
branches_from: OP-1
row: R03
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.07
filament_grams: 62.9
source_candidates: [CAND-078]
licence_provenance: redesign-from-concept
status: prepared
---

# OP+5: The Spinning Picture Drum (activity card)

## 1. What the card does
A paper strip with 12 drawings of a ball stands inside a drum with 12 slits. The drum hangs on a pin and turns. Over the rim the balls run into a smear. Through the slits they stand in a row, sharp, and each one goes up and down on its spot.

- **Question:** Twelve still balls turn in a drum. What will you see through the slits?
- **Idea:** short looks at drawings that change a little, one after another and fast enough, are joined by the brain into one moving picture. Not "an image that stays on the eye".
- **One thing to change:** where you look: over the rim, or through the slits.
- **9–12, go further:** lay a second sheet of white paper over the strip at a window, trace the 12 boxes and the tabs, and draw your own story. Draw it almost twice as wide as it should look, change a little from box to box, and let box 12 lead back to box 1. Count: one turn is 12 pictures.
- **Say it honestly:** about six balls stand side by side, three or four well in view, each one step ahead of its neighbour.

## 2. Steps (both ages)
The day before, the grown-up makes two copies of the strip and tries it once with one of them; the other stays whole and uncoloured for the child.
1. Colour all 12 balls in the same dark colour.
2. Cut out the two halves with their tabs (6 to 8: the grown-up).
3. Tab A behind the first box of the half with tab B; tape at the back. (The box numbers are cut off by now.)
4. Curl it, pictures inwards, stand it in the drum under the slits, tab B behind the strip's other end.
5. Hang the drum on the pin.
6. Drum still, one eye shut or covered, 30 cm away, eye about 10 cm above the rim: find the height where you see a box from bottom to top through a slit.
7. Guess.
8. The grown-up turns the drum: look over the rim first, from about 20 cm above it (from 10 cm the near wall hides the paper: `contract.json` `model_checks`).
9. Go back to your height: look through the slits, 10 seconds, rest. Then swap.

**Who holds what:** the grown-up holds the tab with one hand and pushes the rim with a finger of the other, from the side. The child only looks. A finger on the rim stops the drum.

**Apart again:** lift the drum off, pull the strip out.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
- Works clearly in **about 9 of 10** simulated homes (92 % of 4000).
- 12 pictures in one turn; one or two turns a second are 12 to 24 pictures a second.
- A drawing looks a little over half as wide as it is (0.57), so the ball is drawn 14 mm wide and 8 mm high.
- Through a slit each drawing is sharp to about 4 mm; over the rim it smears over 7 to 42 mm. One box is 23 mm.
- One push alone is enough for about 4 s (0.7 to 13 s) before it gets jumpy.

**Simulated homes** (friction, push, eye distance and height, light, filament, colour, what a child needs to see: all varied at once):

| arrangement | works in |
|---|---|
| **this card: 12 slits of 4 mm, dark drum, height found first, kept going** | **92 %** |
| a light drum, its outside coloured black | 91 % |
| without finding the height first | 68 % |
| one push and look | 70 % |
| drum in any colour | 62 % |
| 6 slits and 6 pictures | 58 % |
| the prepared plan's bearing: drum resting on a collar round a skewer | 50 % |
| white drum | 29 % |

**How far to trust this:** no assumption is measured. The three that matter most: how hard somebody pushes (very gentle pushes, under 0.8 turns a second: 13 %), how close to the middle the drum rubs on its pin (a rough tip: 78 %), and how many pictures a second a child needs (9 to 12: 79 %). A bench run decides; so the grown-up tries it **the day before**.

**The strip forgives:** which half comes first does not matter, and slits and boxes need no lining up. At 90 to 94 % size it still works; the ball then jumps once in each turn.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): a smear; no paper strip over the rim; only part of the balls; jerks or stops; grey; everything twice; strip climbs.

**The planned failure** is the first look, over the rim: a smear in 99 % of homes.

## 5. Time
Print 2.07 h (slicer estimate). Grown-up the day before: about 15 minutes, longer if a light drum is coloured black. Session 35 min: colouring and cutting 12, taping and building 6, height 3, guess 2, looking and swapping 8, talk and tidy 4. For 9–12, 10 more to start an own strip. Estimates.

## 6. Reuse
No Core part is reused; nothing from station OP-1 is needed. The pin and bore are this card's own; one looser spare, `base_easy` (pin 0.3 mm thinner), is in `fit_variants.3mf`.

## 7. Printing
One plate on a 220 mm and on a 180 mm bed. OrcaSlicer, Bambu Lab A1, stock profile: **62.9 g, 2.07 h**; the plate loads and slices cleanly for the A1, P2S and A1 mini. A1 mini: native fit. PLA in a dark colour, 0.20 mm layers, no supports, no brim: no slicer setting to change, so no entry in `print/settings.yaml`.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| drum | 1 | 91.6 × 91.6 × 69 | carries the strip; 12 slits 4 × 34 in the upper wall |
| base | 1 | 144 × 64 × 21.4 | plate with a 10 mm pin; tab to hold, ridge for the fingers |
| easy base | 0 (spare) | 144 × 64 × 21.4 | base with a 9.7 mm pin and a round dent in the tab; only if the drum stays stiff in the test fit |

**Needed:** plain white paper, 2 sheets for the picture strip (one for the trial) and 1 more for 9–12; sticky tape; scissors (child-safe for 9–12, grown-up only for 6–8); a dark marker or coloured pencil. **Nice to have:** a soft pencil; a black felt pen that writes on plastic (only for a light drum). **Top-up:** none.

**The picture strip** is `strip.svg` (written by the CAD run): two halves, 144 × 24 mm each. It goes on the card at true size, best with the Grown-up check, on the page the family prints again. Its picture must not be scaled by the layout. The numbers stand outside the cut line, because anything inside a box would flicker with it.

## 9. Safety
| hazard | rule |
|---|---|
| flicker (about 10 to 33 pictures a second, the range that can trigger seizures in sensitive people) | cannot be designed out: it is the experiment. Nobody who has ever had a seizure or feels unwell from flashing light looks; 10 seconds, then rest; steady light, no torch, no dark room; stop at once when unwell. On the Grown-up check and again at the step |
| turning drum | 50 g, one or two turns a second, pushed by one finger; smooth, closed rim; slits and gap 4 mm, too narrow for a finger; tab with a ridge; hair tied back; 30 cm away |
| things flying out | only the paper strip goes in |
| scissors | grown-up for 6–8; child-safe with a grown-up for 9–12; away before the drum turns |
| skewer point, cutting | designed out: the pin is printed, blunt and inside the drum |
| height | on the table; books only as a wide, firm pile, tab always held |
| broken bits | check before every session, bin them; stop if drum, rim or pin cracks |
| under 3 | drum, base, tape, scraps and broken bits out of reach |

No magnets, heat, water, oil, noise or launched parts. Every part is over 30 mm. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-078 (seed SEED-078): a commercial kit-family title from the seed inventory; no URL and no kit contents; the design was inferred from the title only. The zoetrope is a 19th-century device known by its generic name. **Redesign from concept: no geometry, text or images copied.** Drum, base and strip are original.

## 11. Not yet known
Nobody has made this. A bench run must confirm how long the drum turns on its tip, that the motion is clear to children, and that a felt pen makes a light drum dark enough (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **No skewer, no cap, no S/M/L hubs:** a printed pin, with one looser spare. No point, no cutting, no brand sizes. The drum hangs on the pin's small tip instead of resting on a collar: 92 % of homes instead of 50 %.
- **No frame jig** (triage): the boxes are on the strip.
- **The base shrank** (triage) from a 120 mm disc to a 64 mm disc with a tab that one hand holds.
- **Somebody keeps the drum going.** One push slows down too soon in 3 of 10 homes.
- **Dark drum:** the outside shows for five sixths of the time and turns the pictures grey if it is light. The prepared spec did not say so.
- **Slits 4 mm, not 3**, and 34 mm high, not 25: brighter, and easier to find the right height.
- **The ball is drawn wide**, because slit and drawing move opposite ways and squeeze it.
- **The strip is 12 boxes of 23 mm (276 mm), in two halves:** they fit on a card page and on A4 or Letter paper. The drum is 88.4 mm wide inside.
- **The flicker warning is new.** The torch as a help is out, and so is the drop of oil.
- **Out:** story sections, three timed speeds, six-slit question. 95 g by the triage's recalculation → 62.9 g; 2.9 h → 2.07 h.
