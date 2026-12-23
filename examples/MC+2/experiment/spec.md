---
exp_id: MC+2
code: MC+2            # topic code (design/topic_codes.yaml; never edit here first)
title: "Turn It, Slide It"
tier: optional
week: null
arc: 1
branches_from: MC-1
row: R01
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 1.8
filament_grams: 40
source_candidates: [CAND-126]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+2 — Turn It, Slide It

> Stage 1 done (2026-12-22): spec corrected against `experiments/MC-1/cad/mc_1.py`, contract, premise and expected-result model written. What changed from the prepared spec and why: section 16. English only (Optional episode).

Pages: 14 (page ladder: adult 416.0 mm, instructions 893.1 mm)

## 1. Concept
A gear whose teeth touch a straight toothed bar turns round-and-round motion into straight-line motion, and the bar slides the same distance for every whole turn of the same gear.
- **6–8:** When the gear's teeth touch the bar's teeth, turning the gear slides the bar in a straight line. Turning back brings it home. One turn of the small gear always slides the bar equally far: about three snail-lengths.
- **9–12:** The slide is teeth gone past × tooth spacing. One turn of the 15-tooth gear: 15 × 6.28 mm (π × module 2 mm) = 94.2 mm, which is also once round its pitch circle (π × 30 mm). Half a turn of the 30-tooth gear also passes 15 teeth: the same 94.2 mm.

**One variable.** 6–8: which hole the small gear sits in (touching the bar or not). 9–12: how many teeth go past (gear and turns).

Science note (judge M): the slide is exact for touching teeth, with no slip; about 0.4 mm is lost once, when the turn starts (backlash and play). Force is not taught here.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | builds, chooses the hole, turns the knob once, reads the bar's mark at the pointer | the same, then predicts and measures: small gear 1 turn, big gear ½ turn, big gear 1 turn (the bar stops early), and one row of their own choice |
| reading | read-aloud by the adult | reads alone |
| steps the child does | steps 1–14 (section 13) | steps 1–22 |
| prediction form | pick a picture A, B or C | sentence + reason: "One turn of the small gear will slide the bar __ mm, because…" |
| why-it-works | contrast picture: teeth touching and not touching + ≤ 2 sentences | Claim–Evidence–Reasoning using the child's own table |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (how far), Try It (turn and read), Why It Works. Introduced in MS-1.
- **5E:** the fixed beat order.
- **CER (9–12):** page 10, with the child's own numbers; introduced in MC-1.
- **Productive failure:** step 6 lets the child choose hole 15 or 30. In hole 30 the small gear does not reach the bar: the gear turns and the bar stays still. 9–12 also: a whole turn of the big gear does not fit.
- **Dialogic prompts:** "What does the gear touch?", "How many teeth went past?" (MS-1 helper section).
- **A worked Claim–Evidence–Reasoning example (9–12):** page 10, by Mira, on a result the family already knows (two gears turn opposite ways), before the blanks.
- **Repeating a turn:** step 14 repeats steps 11 and 12 ("Is it the same mark?"). Three trials and the middle number are not used: they are first taught in FL-1, and this side-quest can come before it.
- **Guided discovery:** steps fully pictured (Arc 1).
- **Snail-lengths:** the bar has a number every 30 mm, one snail-length (MS-1).
- **Difficulty:** 2 (round 1, judge P; was 1). New beyond MC-1: the toothed bar with its handle, a gear that must drop between the bar's teeth, and a reading taken at a pointer. The guess ritual is not named "Guess-then-Go": that name comes in Arc 2.

## 4. Builds on
- **Earlier episodes:** MC-1: the 15T and 30T gears, three axle pins, the crank knob, turning from a start triangle. MS-1: snail-lengths, estimate then measure.
- **Prerequisites for an optional entry:** the MC-1 parts. A family without them prints them from MC-1's print pack (gear15, gear30, 3 pins, crank, from `single_parts/`: 17.8 g and about 0.7 h by MC-1's print notes, 0.51 h for the six pieces plus 0.15 h for the plate, model estimate).

## 5. Episode premise
The Hum Room's tool cupboard is shut: its knob turns only once, and its hidden bolt must slide more than 2 and less than 4 snail-lengths. The children build a toothed bar to find out how far one turn slides it, and so which gear goes in. Full premise: `content/MC+2/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** small gear in hole 15, one turn: the bar slides about 94 mm, a little past its mark 3. Turning back returns it to 0. Big gear in hole 30, half a turn: the same. Big gear, a whole turn: would need 188.5 mm; the bar stops at 120 mm, after 0.64 turn.
- **Designed expected failure (productive failure):** small gear in hole 30: the bar stays still. Tooth tips are 11.8 mm apart along the line of centres (12.0 mm between the solids). Model verdict: clear (ratio 37.6). 9–12: the end stop, clear (ratio 45.7).

| symptom | cause | recovery |
|---|---|---|
| The bar stays still | small gear in hole 30: it does not touch the bar | look at what the gear touches; pin out, bar to 0, other hole |
| The gear won't drop down onto the board | teeth meet teeth, or the big gear is over hole 15 (it would overlap the bar by about 15 mm) | bar to 0, arrow at the triangle; teeth on teeth: do not push, turn the gear a tiny bit (two fingertips on top of it) until it drops in, then push the pin; the big gear only fits hole 30 |
| The knob turns only one way | the bar is at an end stop | turn the other way |
| The bar stops before the big gear's turn is done | 188.5 mm does not fit in 120 mm (planned) | stop turning; write where it stopped |
| The handle lifts off | it is held by its key and by gravity | key back in the arrow; press lightly |
| The knob falls out | slip fit on purpose (MC-1) | put it back; a grown-up wraps one turn of tape round the peg |
| Bar or gear stiff | pin too big for this printer | S pins (MC-1 variant) |
| A pin wobbles or lifts out | pin too small for this printer | L pins (MC-1 variant) |
| The mark differs a little each time | the turn stopped beside the triangle, or did not start at 0 | start at 0, stop on the triangle, turn slowly |
| Something cracks, or the bar jams hard | overload or a bad print | stop, hands off, tell the grown-up; a new part is printed before the next session |

## 7. Time
- **Printing:** about 1.8 h, about 40 g (`release/slicer.json`: 1.82 h, 39.7 g, sliced with the stock profile, not printed; the volume model in `cad/check_mesh.json` says 1.39 h, 44.3 g). Light tier.
- A1 mini: native fit (the longest part is 163.4 mm; confirmed by `tools/cad_check.py`).
- **Fits with objects we do not print:** none.
- **Family session:** 6–8: story and guess 10 · build 7 · try it 10 · why and story return 5 · stamp 3 = 35 min. 9–12: 10 · 6 · 6 + big gear 13 · 7 · 3 = 45 min.
- **Adult prep:** test fit 5 min, right after printing (the day before); set-up 2 min on the day.
- **Sum (prep + session + tidy):** 6–8: 5 + 2 + 35 + 3 = 45 min (cap 45). 9–12: 5 + 2 + 45 + 3 = 55 min (cap 60).

## 8. Bill of materials
**Printed parts** (as built, `cad/mc_plus_2.py`)

| part id | booklet name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|---|
| `bar` | bar | straight module-2 toothed bar, 26 pitches; a 153 × 8.45 mm slot runs on two guide pins and its ends are the end stops; numbers 0 to 4 every 30 mm and a short mark every 5 mm on the top face; every mark also runs down the bar's front edge | 163.4 × 25.8 × 5.2 | PLA | none of its own: the MC-1 S/M/L pins adjust the slot fit |
| `board` | board | MC-1 style ribbed plate on four hollow feet: two D-shaped guide holes, round holes 15 and 30, a start triangle and number for each gear hole, one pointer | 130 × 114 × 22.8 | PLA | none of its own: MC-1 S/M/L pins |
| `handle` | handle | sits on the small gear, which has no knob hole; a key fits the gear's cut-through arrow, a round hole clears the pin head, a 6.3 mm hole takes the MC-1 knob; its point, and a triangle cut into its top, show the arrow's direction | 38.2 × 17 × 10 | PLA | — |

Mass, model estimate (`cad/check_mesh.json`): bar 11.4 g, board 31.4 g, handle 1.5 g; total 44.3 g, 1.39 h on one plate.

**Reused from MC-1, not printed again:** small gear (`gear15`) ×1, big gear (`gear30`) ×1, pin (`pin_M`, or the size that fitted) ×3, knob (`crank`) ×1.

**Home kit, Needed:** none. (A flat table, 40 cm clear from side to side.)
**Home kit, Nice to have:** pencil (write the Logbook, or say it) · ruler (check the marks) · tape (loose knob peg) · journey map, A3 (mark the dot) · coloured pencils or markers (map, last page, marks of one-colour prints) · yoghurt pot with cling film (keeps the parts).
**Top-up:** none.
**Replacements (model estimate):** a new board 31.4 g, bar 11.4 g, handle 1.5 g; a set of three S or L pins about 4 g (MC-1 pack). The tape remedy for a loose knob peg is not bench-tested.

**Every part earns its place.** The two guides are MC-1 pins, so no guide rail is printed. MC-1's own board cannot serve: no pair of its holes leaves the other two at 15 + d and 30 + d mm from the guide line on one side (checked for all six pairs).

## 9. Safety notes (feeds the Grown-up check)
| item | smallest dimension class | thin or loaded: inspect each session | pinch or rotating point |
|---|---|---|---|
| bar | 163.4 mm long | yes: teeth, thin ends of the slot | slides; pinch at the gear and between slot and pin |
| board | 130 mm | yes: round the holes | none |
| handle | 38.2 mm | yes: the key | turns; reach 20.65 mm |
| small gear (MC-1) | 33.2 mm across | yes: teeth | turns; pinch where it meets the bar |
| big gear (MC-1) | 63.2 mm across | yes: teeth | turns; pinch where it meets the bar |
| pins ×3 (MC-1) | 30 mm long | yes: split tips | none once in |
| knob (MC-1) | 31.5 mm long | yes: peg | the child's grip |
| pencil, ruler, tape, pot | 30 mm or longer | no | none |

GUIDANCE rules applied, word for word:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part."

How they are met: the gears turn only by hand, slowly, by the knob; fingers stay off the teeth; this line is printed on pages 3, 7, 8 and 9. Nothing is launched or stores energy. No magnet, battery, pressure, water, heat, chemical or tool. **Adult:** prints, clears prints, tests the fits, stays, holds the board, pulls stiff pins. **Child:** guesses, builds, turns, reads, records. **Session lines:** supervision, inspection and "bin the small piece" are `supervision`, `inspect` and `bin_broken` in the contract. **Story-world hazard:** a cupboard bolt; at home nobody puts fingers or tools into a real lock, bolt or door.

## 10. Curriculum fit
- **Indicazioni Nazionali (paraphrase):** Tecnologia: describe the function and working of simple objects and mechanisms; Matematica: measure lengths, use relations between quantities (9–12: 15 teeth × 6.28 mm).
- **NGSS practices:** developing and using models (the bar as a model of the bolt); using mathematics; constructing explanations (CER, 9–12).

## 11. Licence provenance
- CAND-126 (seed SEED-126): "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1 (URL carried over from the prepared spec; not fetched at this stage; licence not verified, treated as not allowed). `research/candidates.jsonl` has no URL for CAND-126.
- **Redesign from concept: no geometry, text or images copied.** The bar follows the MC-1 module-2 standard with our own parametric code; board and handle are original.

## 12. The answer and the story need
- **The answer:** one whole turn of the small gear slides the bar about 94 mm, a little past its mark 3; half a turn of the big gear slides it equally far, because the same 15 teeth go past; a whole turn of the big gear does not fit.
- **Give-away list:** 94 mm; "past mark 3"; "three snail-lengths and a bit"; "the same 15 teeth"; "as far as the gear is round"; the bar drawn at mark 3 or 4 beside the pointer; hole 15 shown as the right choice. The part names state no result.
- **Story need:** the cupboard's knob turns once; the bolt must slide more than 2 and less than 4 snail-lengths. The child's reading for the small gear resolves which gear goes in (page 12). Without the experiment nobody can choose, and a wrong choice jams the bolt.
- **Guesses:** Teo, "A little bit. The gear is so small." (wrong). Mira, "60 mm. The gear is 30 mm wide: over and back." (wrong). Pia, "What if it goes really far? The bar is so long." (right, for a surface reason).
- **Recall sentence:** "At the gear station, two gears that touch turned opposite ways."
- **Next Pull:** what makes something go up and down while the knob keeps turning one way? (station 3, MC-2)

## 13. Measurement procedure and expected values
**Zero:** the bar against its 0 stop, with the pointer at its number 0. **Start:** the handle's point (big gear: its arrow) on the hole's triangle. **End:** back on the triangle after one turn; for the big gear's half turn, the arrow points straight at the bar. **Tool:** the bar's own marks at the board's pointer; a ruler is an optional check. The child turns and reads; the grown-up may hold the board; the child says or writes the number.

**Steps.** Build: 1 bar on the board, teeth towards the numbers · 2 guide pin through the slot, flat side of its head towards the pointer · 3 second guide pin, the same way · 4 slide the bar to 0 · 5 small gear on the third pin · 6 choose hole 15 or 30. Try it: 7 arrow to that hole's triangle · 8 push the pin in · 9 handle on · 10 knob in · 11 one turn · 12 read · 13 turn back to 0 · 14 again. 9–12: 15 knob and handle off · 16 pin out (a grown-up tips the board up and squeezes the tail tips) · 17 swap gears · 18 bar to 0 · 19 arrow to triangle 30 · 20 pin in · 21 knob in the big gear · 22 half a turn; then the table.

| id | what | plan | tolerance |
|---|---|---|---|
| `slide_small_1` | small gear, hole 15, one turn | 94.2 mm | 1.0 mm |
| `slide_big_half` | big gear, hole 30, half a turn | 94.2 mm | 1.0 mm |
| `slide_stop` | 0 stop to end stop | 120.0 mm | 1.0 mm |

**Expected-result model:** `experiments/MC+2/model.py`, `expected.md`. One zero for every length: the 0 stop. Verdicts:
- one turn against "a little" (15 mm): clear (39.6); against one snail-length: clear (32.1); against Mira's 60 mm: clear (17.0); against the end at 120 mm: clear (13.1);
- planned failure, wrong hole: clear (37.6); big gear's end stop: clear (45.7);
- "a little past" mark 3 (3.8 mm): **marginal** (1.9). Reason it stays: it is only the 9–12 reading in mm. The story and the 6–8 answer need only "more than 2 and less than 4", met in 100 % of 5000 simulated homes;
- small gear 1 turn against big gear ½ turn: 0 mm by design ("not visible" is the right answer: they are equal).

Effect size modelled, not bench-tested. Sliced (39.7 g, 1.82 h), not printed. **Needs a human:** printed bench test of the slot on the guide pins, the handle's key and the mesh.

**Science statements (verbatim; stage 2A checks):**

| sentence | small, hole 15 | small, hole 30 | big, hole 30, ½ turn | big, 1 turn |
|---|---|---|---|---|
| "Each gear tooth pushes one bar tooth along. The slot and pins keep the bar straight." | true | false | true | true until the end stop |
| "Small gear touching? One turn from 0 always slides the bar equally far." | true | false | — | — |
| "Count the teeth that go past. Multiply by 6.28 mm: 15 × 6.28 mm is about 94 mm." | true | false (no teeth go past) | true | false (stops at 120 mm) |

## 14. Page plan
Blocks per page, with the required lines: `contract.json` (`page_plan`, `required_lines`). Last-page activity: type F, finish the drawing (the missing teeth of a sliding gate's bar), courtyard gate scene; it differs from MC-1's type M. Map: an Optional episode has a 12 mm dot, no circle and no trail; the child marks the small dot MC+2 above station 2 (the map has five dots there). Easier, printed on page 13: one arrow only, or the child says it and a grown-up draws.

`tools/page_skeleton.py` on the drafted text, every repeated safety line in full:

| page | used mm of 267 | free mm | free % | fits (the stop) | 10 % target |
|---|---|---|---|---|---|
| 2 | 235.8 | 31.2 | 11.7 | yes | met |
| 3 | 179.4 | 87.6 | 32.8 | yes | met |
| 7 | 216.6 | 50.4 | 18.9 | yes | met |
| 8 | 243.8 | 23.2 | 8.7 | yes | missed by 3.5 mm |
| 9 | 225.8 | 41.2 | 15.4 | yes | met |
| 10 | 206.9 | 60.1 | 22.5 | yes | met |

SKELETON OK (stage 1 draft). As built after stage 4, free: page 2 8.2 %, 3 8.1 %, 7 9.5 %, 8 7.5 %, 9 3.0 %, 10 4.7 %, 13 4.8 %. Page 9 is the first to watch. After the round 1 fixes: page 2 5.1 %, 3 2.3 %, 7 10 %, 8 4 %, 9 4.5 %, 10 3.6 %, 13 5.4 %; page 3 is now the first to watch. After the round 2 fixes, measured in the page images: page 3 1.6 mm, 9 5.7 mm, 11 4.9 mm, 13 4.9 mm; add no line to page 3. Read from page 1 to 14, nothing sends the reader back.

## 15. What depends on what
Layout, mm, in the board's plane; y = 0 is the bar's pitch line, the gears are at +y, the gear holes at x = 0. **This table is the interface for stage 2A.**

| quantity | value | source or check | used in |
|---|---|---|---|
| tooth pitch | π × 2 = 6.283 | `MODULE` | page 9 text, slides |
| bar length | 26 × 6.283 = 163.4 (25 whole teeth and plain ends) | under the 170 envelope | pages 2–3 table space |
| bar tooth | 20°, addendum 1.6 (`TIP_RELIEF` 0.4), dedendum 2.5, thinned 0.125 | no interference: limit 1.75 for 15 teeth | mesh |
| bar thickness | 5.2 | gear face is 6.0: the handle clears the bar by 0.8 | handle |
| slot | 153.0 × 8.45, centre line at y = −11 | `PIN_NOM` + `GEAR_FREE`; end walls 5.2, tooth-side wall 4.3 | travel |
| guide holes | (±12.5, −11), Ø 8.20, D-shaped: flat side 2.70 from the centre, towards the pointer (−y) | `BOARD_LOC`, `PIN_FLAT` | travel, steps 2–3 |
| travel | 153 − 25 − 8 = 120.0 | 94.2 fits with 25.8 to spare; 188.5 does not | pages 3, 9, 11, 12 |
| gear holes | hole 15 at (0, 15), hole 30 at (0, 30), Ø 8.20 | pitch radii of the MC-1 gears; 6.8 of solid between the holes | pages 7–9 |
| start angles | triangle 15 at 150°, triangle 30 at 90° | a tooth points straight at the bar in both, so one bar position (0) meshes with both gears | steps 7, 19 |
| bar phase at 0 | a gap of the bar at x = 0 | overlap 0 mm³, smallest gap 0.12, at 12 bar positions for each gear | steps 7–8 |
| triangle 15 | starts ≥ 23.5 from the hole | clears the handle's sweep of 20.65; triangles 7 long, 5 wide | step 7 |
| handle | knob hole at r = 15, point at r = 17.55 on the arrow side, sweep 20.65 | nearest guide pin head at 22.85 | steps 9–11 |
| pin stack | head 3, gear 6 or bar 5.2, board 4, feet 18.8 | MC-1; the board must be `BOARD_T` 4.0 or the pin does not click; a guide pin sinks 0.8 deeper than a gear pin, so the feet are 0.8 longer than MC-1's and its tail stays 1.0 above the table | steps 2, 3, 8 |
| swept width | 163.4 + 120 = 283.4 | | "40 cm clear", pages 2–3 |

Contact ratio 1.41 (small) and 1.47 (big); with the bar 0.45 mm further away still 1.19 and 1.25; with every play against the mesh (0.81 mm) 1.01 and 1.07.

## 16. Changes from the prepared spec
1. **The small gear cannot take the knob.** The prepared spec turned the 15T by the MC-1 crank knob, but only MC-1's 30T and 45T have a knob hole, and the 15T has 8.3 mm between bore and root where 9.5 mm is needed. New part: the handle. The MC-1 gear stays frozen.
2. **Order of assembly.** "Pin into the board, then gear on the pin" is impossible: the pin head (12 mm) is wider than the bore (8.45 mm). Gear first, then the board.
3. **Board 4 mm on 18 mm feet, not "8 mm".** The MC-1 pin clicks only under a 4.0 mm board, and its tail needs 16.4 mm below it. As built the feet are 18.8 mm (section 15).
4. **Bar 163.4 × 25.8 × 5.2, not 170 × 14 × 10.** 26 teeth at 6.283 mm are 163.4 mm. A 10 mm thick bar would stand above the 6 mm gear and hit the handle. No room for marks at 14 mm width.
5. **Channel and "rack width S/M" removed.** The board prints face down, so it cannot carry a raised channel. Two MC-1 pins in a slot guide the bar right beside the gear, hold it down and stop it at both ends. Slot fit +0.45 (free class); MC-1's S/M/L pins adjust it.
6. **Mesh wedge removed.** The bar lies flat beside the gear: lifting it moves it out of the mesh, not into it.
7. **Travel 120 mm, not 150 mm.** With the guide pins 25 mm apart, a bar inside the 170 mm envelope cannot travel 150 mm (the slot alone would be 183 mm). 120 mm still holds one turn of the small gear and still stops the big one.
8. **Planned failure changed.** "The big gear in the small one's hole crunches" cannot happen: it overlaps the bar and never goes in. The small gear in hole 30 does go in and turns freely.
9. **Story.** The old hook (a microscope stand) ended the same way without the experiment, and Pia's right guess stated the mechanism. New hook: the cupboard. The microscope stand is now what is inside.
10. **"Three snail-lengths" as a guess option** equalled the result; the options are now pictures A, B, C.
11. Grams 46 → 45, hours 2.2 → 1.5 (corrected volume model), nice-to-have items added, sections 12–16 added.
12. **Stage 2A, as built.** Guide holes D-shaped: with the flat side of both guide pins towards the gear, the slot would let the bar move 1.6 mm away and the teeth would lose contact (contact ratio under 1). Feet 18.8 mm. Grams 45 → 44, hours 1.5 → 1.4.
