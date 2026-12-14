---
exp_id: LO+1
code: LO+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "The Marble Adding Machine"
tier: optional
week: null
arc: 6
branches_from: LO-1
row: R12
bands: [9-12]
difficulty: 3
session_minutes: {6-8: null, 9-12: 60}
print_hours: 1.9
filament_grams: 61
mass_model: corrected
source_candidates: [CAND-394]
licence_provenance: redesign-from-concept
status: prepared
mass_at_risk: true
---

# LO+1 — The Marble Adding Machine

## 1. Concept
A rocker that tips one way or the other can store one binary digit, and a marble falling through it flips it and, when it flips from 1 back to 0, rolls on to flip the next rocker: that carry is how a machine adds in binary.
- **6–8:** not a 6–8 episode (base 2, multi-step carries, and a fine fit adjustment). A younger sibling can push the release slider (the marbles stay inside the closed hopper bottle) and say which rockers flipped. The one true sentence for them: "Each marble flips a rocker, and sometimes the flip passes on to the next one."
- **9–12:** each rocker shows 0 or 1; the places are worth 1, 2 and 4. A marble entering a rocker at 0 tips it to 1 and leaves to the catch pot; a marble entering a rocker at 1 tips it to 0 and is steered on to the next rocker: a carry, exactly like "carry the one" in written addition. Releasing a marble into the 2s input adds 2; into the 1s input adds 1 (a card flap under the hopper chooses the input). Three rockers hold 0–7; the eighth marble carries out of the top: overflow.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | not in band; sibling role: pushes the release slider, calls out which rockers flipped | assembles the 3-bit card board (rocker cells, card channels, cling-film window) before the adult fills the hopper; tunes rocker fit; counts 0–7 one marble at a time with the release slider and writes each binary pattern; adds 3 + 2 and 5 + 3 by choosing inputs; predicts carries before each drop; explains overflow |
| reading | read-aloud by the adult (sibling role only) | reads alone |
| steps the child does | (sibling) release and call | build → fit tune → count 0–7 → two additions → overflow test |
| prediction form | (sibling) pick a picture: which rockers will flip | before each drop, a written prediction of the new pattern and the number of rockers that will flip |
| why-it-works | (sibling) picture: one rocker flipping and passing the marble on | Claim–Evidence–Reasoning with their pattern table and written addition in base 2 |

## 3. Pedagogical devices used
- **POE:** predict the new pattern → drop → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** pattern table compared with written binary addition.
- **Productive failure:** Pia predicts that adding 1 to 3 (011) will flip just one rocker; all three flip (100). The ripple of carries is the lesson. A second, mechanical failure: a marble sticks in a rocker printed at the wrong S/M/L size; the fit ladder from Week 1 fixes it (introduced MS-1).
- **Dialogic prompts:** "Why did one marble flip three rockers?", "What happens in written addition when 1 + 1 = 10?"
- **Guided-discovery fading:** assembly pictured; the additions are chosen by the child.

## 4. Builds on
- **Earlier episodes:** LO-1 (codes and counting in a cycle; a number written in a different way); MC-1 (things that turn and pass motion on); the Week 1 fit coupon (marble ladder number).
- **Prerequisites for an optional entry:** LO-1 done; the marble ladder number from the fit coupon. Binary place values (1, 2, 4) are introduced inside this episode with a one-box recap; LO-2 (Core, later) is not needed, and families who reach it later will recognise the carry.

## 5. Episode premise
Mira's codes from the secret wheel used numbers; now she wants to know how a machine can add. The children build a marble board where tipping rockers remember 0 or 1 and pass carries on. Side-quest off The Secret Wheel. Full premise: `content/LO+1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** starting at 000, marbles into the 1s input give 001, 010, 011, 100, 101, 110, 111; the eighth marble resets all three to 000 and leaves through the overflow exit. 3 + 2 (011 then one marble into the 2s input) gives 101 = 5. Every marble ends in the catch pot.
- **Designed expected failure (productive failure):** the 011 + 1 ripple surprises the predictor.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| marble stops inside a rocker | rocker cup too tight for this marble | the adult lifts one edge of the window, takes the marble out and puts it back in the hopper bottle; swap to the next S/M/L rocker (marble ladder +1); the cup also has a tape-shim lip (adjustable) |
| rocker doesn't tip | pivot stiff; marble too light | free the pivot pin (one shim turn less); use glass marbles of 16 mm nominal only |
| rocker tips twice | marble bounces | push the release slider slowly; check the flap chute meets the input lip, so the marble drops ≤ 10 mm |
| two marbles come out, or none | slider pocket too deep or too tight | use the slider pocket that matches the marble ladder (S/M/L); one tape turn inside the pocket (adjustable) |
| carry goes to the wrong bit | board not upright | re-tape the card stand on a flat table until the plumb line (string and paper clip) hangs along the printed line |
| reading is unclear | rocker state hard to see | each rocker has a raised "1" on one face and "0" on the other, visible through the front window |

## 7. Time
- **Printing:** ≈ 1.9 h, 61 g on the corrected mass model (Q-009), including the closed-hopper release block and slider added after SET round 4 (43 g, 1.4 h before). The pre-Q-009 plan (79 g, 3.9 h) re-estimates to about 99 g, 4.8 h, half of it in the two lattice board tiles. The board becomes a corrugated-card panel from a box with the printed paper map glued on, card-strip carry channels and a card triangle stand; the funnels become a card flap chute; the tray becomes a closed yoghurt-pot catch box; the feet's level mark becomes a plumb line. The geometry that decides tipping and carrying (each rocker, its pivot and its two exit lips) stays printed as one small rocker cell per bit, so the count, the carries and the overflow are unchanged. Per part (corrected model: shell = min(volume, area × 0.85 mm), 20 % infill, PLA 1.24 g/cm³, 8 mm³/s):
  - rocker (×3): 50 × 25 × 1.6 cheek with a window, curved marble cup wall, pivot hub, raised "0" and "1"; volume ≈ 4.7 cm³, area ≈ 59 cm² → 5.8 g, 0.16 h each
  - rocker cell (×3): 60 × 60 × 1.6 plate with windows, Ø 8 pivot pin, two exit lips and an entry lip; glued and taped onto the card board; volume ≈ 6.8 cm³, area ≈ 86 cm² → 8.4 g, 0.24 h each
  - release block (×1, added after SET round 4, judge F: marbles are loaded by the adult into a closed hopper): 40 × 24 × 26 body with a socket for an upturned 500 ml bottle's neck (the hopper), an 18 mm marble passage and a slider slot; volume ≈ 10.9 cm³, area ≈ 91 cm² → 10.4 g, 0.29 h
  - release slider (×1): 52 × 18 × 18 shuttle with one marble pocket (S/M/L) and a finger tab, longer than the block so it is captive by its tab and end stop; volume ≈ 14.6 cm³, area ≈ 56 cm² → 8.3 g, 0.23 h (both from `scratch/js5/mass158_159.py`, same model)
  - plate overhead (1 plate) 0.15 h. Total 61.3 g, 1.86 h (rounded to 1.9 h); walls ≥ 1.6 mm on rockers, pins, lips, release block and slider (load-bearing).
- **Shrink pass:** 99 g, 4.8 h → 43 g, 1.4 h (target met). Tried: card board in place of the lattice tiles and dovetail, paper-cone funnels, yoghurt-pot tray, card stand with a plumb line. Kept printed: rockers and their cells, whose fit the marble ladder tunes. After SET round 4 (judge F, no loose marbles for children) the closed hopper adds a printed release block and slider: 43 g, 1.4 h → 61 g, 1.9 h, still inside the 72 g / 3.6 h target; the hopper itself is a home-kit bottle, not printed, and the paper cones are dropped.
- **Family session:** 9–12: 60 min.
- **Adult prep:** 30 min: cut a 300 × 160 mm card panel and a card triangle stand from a box; glue the paper board map on; glue the three rocker cells on their marked squares; cut 15 mm card strips for the channels and the flap chute; fit rockers using the family's marble ladder number. After the child has built and windowed the board: count 9 marbles into a dry, empty 500 ml bottle, push the release block onto its neck and tape it on all round, then fix the bottle upside down in its card cradle above the inputs; tape the yoghurt-pot catch box shut (card lid with one 20 mm entry hole for the exit lane).
- **Mass at risk (corrected model, re-planned 2026-10-27):** the plan above is on the corrected model but no CAD exists yet; `tools/check_mesh.py` must confirm ≤ 72 g and ≤ 3.6 h when the CAD is built, then the `mass_at_risk` flag is cleared.
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| rocker cells (×3) | one per bit, glued onto the card board: pivot pin, entry lip and the two exit lips (to the catch-pot lane, or on to the next bit as a carry); the carry channels between cells are card strips on the paper map | 60 × 60 × 12 each | PLA | lip gap by marble ladder (+0.5 mm free fit) |
| rockers (×3) | see-saw rockers with a marble cup; raised "0"/"1" faces; hub turns on the cell's pin | 50 × 35 × 25 | PLA | S/M/L cups by marble ladder step, plus tape-shim lip (adjustable) |
| release block | taped onto the neck of the upturned hopper bottle; marble passage and slider slot; outlet over the card flap chute (1s or 2s input) | 40 × 24 × 26 + neck socket | PLA | neck socket + tape shim |
| release slider | shuttle that carries exactly one marble from the hopper to the outlet per push; captive (tab and end stop) | 52 × 18 × 18 | PLA | marble pocket S/M/L by marble ladder |

All parts print flat without supports; the pins and hubs print upright, so no bores need bridging. Channels are open-faced with a clear cling-film front window taped on (so marbles can't fly out). Walls ≥ 1.6 mm on cells and rockers.

Episode total: **≈ 61 g, ≈ 1.9 h** (corrected-model plan, not yet confirmed by CAD).

**Home kit:** 9 marbles (16 mm nominal, one size); corrugated cardboard (300 × 160 mm board, a triangle stand and 15 mm channel strips); paper (board map printed from the booklet); a dry, empty 500 ml plastic bottle with its cap (the closed hopper); a yoghurt pot (closed catch box for every marble, the overflow included) with a card lid taped all round; string and a paper clip (plumb line); white glue; cling film (front window); tape; pencil and paper; ruler.

**Top-up:** none (the source's 5/16 in steel balls are replaced by the kit marbles; the design is rescaled from scratch, not from the source files).

## 9. Safety notes (feeds the Grown-up check)
- **Small parts (rule 21, F13):** marbles are under 30 mm, so no child handles a loose marble. The adult counts 9 marbles into the hopper bottle and tapes the release block on; the child releases them one at a time with the captive slider; inside the machine they are behind a cling-film window and always end in the taped-shut catch box. Only the adult opens the window (to free a stuck marble) or the catch box (to count 9 back into the bottle). Younger children in the house: marbles are a serious choking hazard; the bottle and catch box stay taped shut between runs, and the machine is stored out of reach.
- **Launched parts (F15):** none: marbles roll down inside closed channels.
- **Tools (F14):** none for the child; the adult cuts the card and glues the cells.
- **Magnets, heat, chemicals, water, pressure, batteries:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** fits rockers; counts marbles into the hopper bottle and back from the catch box; frees stuck marbles; asks "why did one marble flip three rockers?"
- **What the child does:** assembles the board, tunes, predicts patterns, releases marbles with the slider, records, explains.
- **Clean-up:** the adult opens the catch box, counts all 9 marbles back into the bottle and tapes the box shut again.

## 10. Curriculum fit
- **Indicazioni Nazionali:** mathematics — place value, number systems, addition with carrying; technology — mechanisms; computational thinking.
- **NGSS (K–6 practices):** using mathematics and computational thinking; developing and using models. Content pointer: 4-PS4-3 (patterns to transfer information).

## 11. Licence provenance
- Source candidate CAND-394: 3DPrint.com article on Don Schaefer's half-size binary marble adding machine (https://3dprint.com/92406/3d-printed-binary-adding/amp), ©; Make: "Binary marble adding machine" (https://makezine.com/article/craft/binary-marble-adding-mach/), ©. Model files (Thingiverse thing:925312) not fetched.
- **Redesign from concept: no geometry, text or images copied.** The rocker-and-carry principle is a public mechanical-logic idea; the rocker cells, rockers and card board layout are original designs for 16 mm marbles. A CAD prototype must confirm rocker tipping and carry timing at the build stage.
