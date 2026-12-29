---
exp_id: BI+2
code: BI+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Bottle That Breathes"
tier: optional
week: null
arc: 5
branches_from: BI-1
row: R08
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.35
filament_grams: 21.4
source_candidates: [CAND-316]
licence_provenance: redesign-from-concept
status: prepared
---

# BI+2: The Bottle That Breathes (activity card)

## 1. What the card does
A cut drinks bottle is the chest. Two lungs made of food-bag film hang in it from a printed windpipe. A loose film sheet closes the bottom. The child pulls the sheet down by a printed handle: the lungs get fatter, though nobody blows. Pushed up, they go flat.

- **Question:** Nobody blows. What do the bottle's lungs do when you pull the sheet down?
- **Idea:** more room inside means less pressure inside, so the air outside pushes air in through the windpipe. The diaphragm under our lungs does the same.
- **One thing to change:** the handle, down or up.
- **9–12, go further:** a thumb on the hole. Pull only, gently: the lungs stay flat, because the windpipe is the way in.
- **The model's limits (say them):** real lungs fill almost the whole chest and are spongy, ribs move too, the bottle's sides stay still.

## 2. Steps (both ages)
The day before, the grown-up cuts and tapes the bottle, cuts the film and tries it once.
1. Open a film corner with the fingers, put it over one branch, wind a rubber band tightly round it above the little rim.
2. The same with the other lung. Both hang loose.
3. Bottle upside down, the grown-up holds the taped end. Let the windpipe slide in, thread first, until the thread sticks out of the neck.
4. Turn the nut on, finger-tight. The cone now closes the neck.
5. Lay the middle of the sheet on the handle's head; rubber band round the film, right under the head.
6. Bottle still upside down: push the handle in, head first, until its grip is level with the taped edge, and hold it. The grown-up folds the sheet down over the outside, bands it and tapes it all round.
7. Guess first: flat, fat, or nothing?
8. Right way up, held by the neck. Pull down in about one second until the sheet is tight, push back up, five times. Then a hand on the belly: breathe as usual.

**Who holds what:** step 3 and 4: grown-up one hand at the taped end, child two at the neck. Step 6: child one hand on the bottle and one on the grip, grown-up two for band and tape. Step 8: one hand at the neck (the grown-up's, for ages 6 to 8), one on the grip.

**Apart again:** sheet and its tape off, nut off, the windpipe comes out at the open end with its lungs on, then bands and lungs off. The tape on the cut edge stays on.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
- At least one lung clearly wider (8 mm or more) in **nearly every home** (99 %), both lungs in **about 9 of 10** (88 %).
- The fatter lung ends about 2.5 to 4 cm wide.
- Thumb on the hole: 0 % of homes see a lung grow.

**1500 simulated homes for each arrangement** (bottle width, starting place, length and speed of the pull, stiffness of each lung, creases, leaks, slack: all varied at once):

| arrangement | at least one lung grows | both grow |
|---|---|---|
| **food-bag corners, wide windpipe, sheet fixed pushed in and taped (this card)** | **99 %** | **88 %** |
| the same with lungs of cling film, which sticks to itself | 78 % | 35 % |
| the prepared plan: cling-film lungs, a 5 mm straw | 76 % | 28 % |
| sheet fixed flat instead of pushed in | 19 % | 0 % |
| sheet with a rubber band but no tape | 75 % | 29 % |

**How far to trust this:** the film's stiffness and every leak are assumed, not measured. With film three times as stiff, one lung still grows in 75 % of homes. A bench run decides. That is why the grown-up tries it once **the day before**, with the family's own bag and bottle.

**Bottle:** clear, smooth, 0.5 litre, 6 to 7 cm wide, at least 20 cm tall, ordinary cap about 3 cm wide (neck 21 to 25 mm inside). Not measured on real bottles; the check is the trial. **Food bag:** thin, clear, flat, no zip, at least 22 × 32 cm, straight seam along the bottom. No food bag? Cling film can be tried; it works less often.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): no lung changes; still nothing; only one changes; hard to push up; a lung slips off; the neck is not closed; the nut is stiff.

No change at the grown-up's trial, the day before: the untaped sheet often leaks (section 3), so tape it first (`required_lines`, `trial_recovery`).

## 5. Time
Print 1.35 h (slicer estimate). Grown-up the day before: about 25 minutes (cut and tape 10, film 5, trial 10). Session 35 min: lungs 8, windpipe and nut 4, handle and sheet 10, guess 3, pull and watch 5, talk and tidy 5. For 9–12, 10 more for the thumb and the reasons. Estimates.

## 6. Reuse
No Core part is reused; nothing from station BI-1 is needed. One figure is shared with FL-1: the inside of a common bottle neck, 21.74 mm (`experiments/FL-1/cad/fl_1.py`, `NECK_LIP_ID`), checked against that file. The prepared spec's straw sizes (fit coupon) are not used any more.

## 7. Printing
One plate on a 220 mm and on a 180 mm bed. OrcaSlicer, Bambu Lab A1, stock profile and 5 mm brim: **21.4 g, 1.35 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (`print/compatibility.md`). A1 mini: native fit. Ordinary PLA, 0.20 mm layers, no supports. The brim is the only setting to change (`print/settings.yaml`).

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| windpipe | 1 | 34 × 27 × 74 | 9 mm hole at the top, two branches with 8 mm bores, a cone that closes the neck from inside, a thread |
| nut | 1 | 36.4 × 35 × 10 | pulls the cone tight from outside |
| handle | 1 | 36.4 × 35 × 53.9 | grip, shaft and head; holds the sheet without a hole in it; its length sets the starting place |

**Needed:** a clear, smooth drinks bottle (0.5 litre); a thin, clear food bag; four rubber bands, 5 to 8 cm long when flat; sticky tape; ruler; scissors (grown-up only). **Nice to have:** a felt pen that writes on plastic, to colour the lungs; a second bag. **Top-up:** none: the food bag is an ordinary kitchen item, though it is not on the home-kit list.

## 9. Safety
| hazard | rule |
|---|---|
| film (suffocation) | the full warning, on the Grown-up check and at the step; cut pieces, no whole bag for the child; handed out one at a time and counted back; in the bin straight after; any whole bag is put away before the child joins |
| cut plastic edge | the grown-up cuts, alone, the day before; two layers of tape over the whole edge; checked again at the step; then the sheet covers it |
| scissors | grown-up only, put away before the child joins |
| mouth | nobody puts the mouth on the windpipe, blows or sucks |
| pressure | nothing is sealed: the 9 mm hole is always open. With a thumb on it (9–12), only pull, which lowers the pressure; thumb off before pushing |
| balloons | none, at any age |
| rubber bands | wound on, never stretched near a face or shot; latex allergy: tape instead |
| own breathing | as usual; no deep or fast breathing, no holding |
| small things | every printed part is over 30 mm; the bottle's cap is kept away by the grown-up |
| broken bits | check before every session, bin them; stop if a part cracks, the bottle splits, the edge shows, the film tears or a band snaps |
| under 3 | film, bands, bottle, parts and broken bits out of reach |

No magnets, heat, water in the session, light, noise, launched or turning parts. All lines, word for word: `contract.json` `required_lines`.

## 10. Licence provenance
CAND-316: "Lung model" (https://www.kiwico.com/diy/stem/anatomy-biology/lung-model) and "How to make a lung model" (https://science.anu.edu.au/engagement/science-lab-experiments-home-school/how-make-lung-model). Licence not stated: treated as not allowed, cited by URL only. **Redesign from concept: no geometry, text or images copied.** The bottle lung is a long-standing classroom model. Neck figures (bore 21.74 mm, thread base 24.20 mm): BOSL2, `bottlecaps.scad`, by Revar Desmera and BOSL2 contributors (BSD-2-Clause, https://github.com/BelfrySCAD/BOSL2/blob/master/bottlecaps.scad), read for FL-1; no code or geometry copied.

## 11. Not yet known
Nobody has made this. A bench run must confirm that both lungs move with real bags, that the cone closes real necks and that the tall windpipe stands on the plate (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **Lungs from the corners of a thin food bag, not cling film.** Cling film sticks to itself and leaks at a gathered neck. A bag's corner is already closed on two sides.
- **A printed windpipe instead of a straw, a cap plug and a Y piece.** One part with a wide bore: air gets into the lungs more easily than through the leaks. It wedges in the neck from inside and a nut pulls it tight, so necks of 21 to 25 mm need no S/M/L parts and no coupon.
- **The sheet starts pushed in.** Fixed flat, it works in 19 % of homes. The handle's length is the gauge.
- **The handle is tied into the film**, not taped on: no hole, and it cannot pull out.
- **Tape, not a printed clamp ring, for the cut edge.** A ring for every bottle width cannot seal, and a hand-cut edge is wavy. Two layers of tape cover the edge and the sheet covers the tape. The sheet's edge is taped too: it closes the leaks.
- **Out (triage):** side vent, plug, leaky-chest test. The 9–12 test is the thumb on the hole, which needs no part. The planned failure and the story sections are out too.
- Grams and hours are now the slicer's: 36 g, 1.6 h → 21.4 g, 1.35 h.
