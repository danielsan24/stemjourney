---
exp_id: PL+1
code: PL+1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Stars on the Ceiling"
tier: optional
week: null
arc: 6
branches_from: PL-1
row: R09
bands: [6-8, 9-12]
difficulty: 2
session_minutes: {6-8: 25, 9-12: 40}
print_hours: 1.7
filament_grams: 48.2
source_candidates: [CAND-046]
licence_provenance: redesign-from-concept
status: prepared
---

# PL+1: Stars on the Ceiling (activity card)

## 1. What the card does
A dark box with 14 small holes stands on a table. A phone lies under it, torch up, and the holes throw stars on the ceiling: the seven stars of the Plough, about 1 m long, and beside them a ring of seven holes close together. With the bare torch the ring is one smudge. Then a cap with one tiny hole goes over the torch, and the child looks again.

- **Question:** A cap covers almost the whole torch. What will happen to the stars on the ceiling?
- **Idea:** light goes in straight lines, so every hole throws a dot as wide as the lamp makes it. A small light makes small stars and a sharper picture.
- **One thing to change:** the size of the light. The box, its holes and the ceiling stay the same.
- **The surprise:** less light, but a better picture. The stars do not go out; the smudge comes apart into seven dots.
- **9–12, go further:** cap on, hold white paper 10 cm and then 30 cm above the box and measure one big star. The further away, the wider: the light goes on spreading.
- **Bands:** 6–8 look, count and guess; 9–12 also measure.

## 2. Steps
1. Stand the star box on a sheet of paper, star plate up.
2. Grown-up: torch on (pointing at the table), hand over it, turn the phone over, slide it in under the short wall that worked in the test fit, its wide side toward the other short wall, until the torch is under the middle of the box.
3. Lamp off, wait one minute, look up. Are all seven big stars bright? How many dots can you count in the ring?
4. Lamp on. Grown-up: phone out, torch off, tape the cap over the torch.
5. Guess first.
6. Grown-up: torch on, phone back under the box, lamp off. Look up again.
7. Lamp on, phone out, torch off.

**Who holds what:** only the grown-up handles the lit phone and the lamp switch. The child's hands are off the box while the phone slides. It comes apart by sliding the phone out.

## 3. Numbers the card may quote (`model.py`, `expected.md`, `cad/oracle.json`; model estimates)
| | 9 of 10 simulated homes | middle |
|---|---|---|
| a star on the ceiling without the cap | 7.6 to 18.3 cm wide | about 12 cm |
| a star on the ceiling with the cap | 4.2 to 6.5 cm wide | about 5 cm |
| the Plough on the ceiling | about 90 to 130 cm long | |
| light in the middle of a star, cap against no cap | | about three quarters |
| 9–12: a star on paper 10 cm above the box, cap on | 3 to 6 mm | 4.5 mm |
| 9–12: the same at 30 cm | 8 to 13 mm | 10 mm |

**2000 simulated homes for each arrangement** (torch width and light, camera bump, cap and phone askew, narrow holes, ceiling height, light left in the room, all varied at once):

| arrangement | no cap: one smudge | cap: seven dots | the change is seen |
|---|---|---|---|
| **this card** | **91 %** | **100 %** | **91 %** |
| ring holes 3.6 mm apart instead of 2.6 | 66 % | 100 % | 66 % |
| ring holes 2.3 mm apart (too little plastic between them) | 98 % | 100 % | 98 % |
| cap hole 1.0 mm, as in the prepared design | 91 % | 90 % | 80 % |
| cap hole 3 mm | 91 % | 0 % | 0 % |
| star holes 1.0 mm | 84 % | 91 % | 82 % |
| the optional thick star box (1.2 mm of plastic at every hole, ring holes 2.8 mm apart) | 86 % | 100 % | 86 % |
| a room that is only half dark | 36 % | 30 % | 26 % |
| the same room, stars caught on white paper 30 cm above the box | 78 % | 100 % | 78 % |
| a phone with a very small torch, 2 to 2.6 mm | 7 % | 100 % | 7 % |
| that phone with a scrap of thin white paper on the torch for the first look, stars on paper 30 cm above the box | 100 % | 99 % | 99 % |

So two things decide: **a really dark room** ("with the lamp off, you cannot read this page") and a torch that is not very small. The grown-up tries both looks once the evening before; the card gives a way out for both. Where the ring is no smudge at first, the stars still get smaller: 1.5 to 3.3 times narrower. The size of phone torches was not measured, and the effect is modelled, not bench-tested; every assumption is listed in `expected.md`.

## 4. If it doesn't work
The rows are in `contract.json` (`failure_rows`): only a glow, some stars missing, no stars with the cap, dots already without the cap, still a smudge with the cap, phone does not fit, box wobbles.

## 5. Time
Print 1.7 h (slicer estimate). Grown-up: 10 minutes for clearing, counting holes and the test fit, 10 minutes the evening before. Session 6–8, 25 min: set up 5, first look 5, cap and guess 5, second look 5, clean-up 5. 9–12, 40 min: 15 more for the paper test. Estimates.

## 6. Reuse
No Core part is reused. Checked against the CAD: `experiments/PL-1/cad/pl_1.py` (base, arch, bob, lid) has no use here, and the camera of `experiments/OP-1/cad/op_1.py` has a paper screen and no place for a phone.

## 7. Printing
One plate on a 220 mm bed and one on a 180 mm bed. OrcaSlicer, Bambu Lab A1, stock profile: **48.2 g, 1.7 h**; the plates load and slice cleanly for the A1, P2S and A1 mini (printers and profiles: `print/compatibility.md`). A1 mini: native fit. Black or another very dark PLA, 0.20 mm layers, no supports, no brim, nothing to change in the slicer.

## 8. Bill of materials
| printed part | count | size (mm) | what it does |
|---|---|---|---|
| star box | 1 | 113.6 × 113.6 × 78 | stands over the phone's torch; light comes out of its 14 holes |
| cap | 1 | 44 × 44 × 2 | covers the torch except for one hole of 1.6 mm |
| thick star box | 0 | 113.6 × 113.6 × 78 | optional reprint, only if a thin spot round a hole is torn or has gaps; the furthest star then shows in 83 % of simulated homes, not 88 %, and the change in 86 %, not 91 % |

**Needed:** a phone with a torch, at most 1.3 cm thick with its case (camera bump not counted); sticky tape, 2 strips of about 5 cm; 2 sheets of plain white paper; a paper clip (grown-up only); a pencil (the grown-up marks the phone's place on the paper; 9–12 mark a star); for 9–12 a ruler. The room must get really dark and have a pale ceiling. **Nice to have:** cushions; a lamp on the table; a few books, for 9–12. **Top-up:** none.

## 9. Safety
| hazard | rule |
|---|---|
| bright light | designed out first: the bare torch shines only inside the box, and the grown-up switches it on and off while it points at the table. Then: never look into the torch, the box or its holes; look only at the ceiling (for 9–12, the paper is between the eyes and the box) |
| warm torch | 5 minutes at most, then off for 5 minutes; stop if the phone or the cap feels hot |
| dark room | floor cleared first, chairs too; the grown-up within reach of the lamp switch; everyone else sits still; a child who does not like it: lamp on |
| height | never climb on a chair or a table to reach the stars |
| mains | phone unplugged from its charger |
| paper clip | grown-up only; put away before the child comes, and again at once if it was used in the session, any bits in the bin |
| small things | box 113.6 mm, cap 44 mm; the child handles nothing smaller than 3 cm; the grown-up keeps the tape and the paper clip |
| broken bits | walls, feet, star plate and cap are checked before every session; bin; stop if one cracks or the box wobbles |
| under 3 | box, cap, tape, paper clip and broken bits out of reach |

No water, magnets, chemicals, pressure, noise, launched or turning parts, no laser, no loose battery. All lines, word for word: `contract.json` `required_lines`.

**Six pages** (`pages.json`): the words of the Grown-up check alone measure 408.0 mm on one page of 267 mm; on two pages 203.6 and 226.8 mm.

## 10. Licence provenance
CAND-046, "Pinhole Planetarium" (seed catalogue SEED-046, title only; a commercial kit, nothing read beyond the title). **Redesign from concept: no geometry, text or images copied.** Positions of the seven stars: Wikidata contributors, CC0-1.0, https://www.wikidata.org/wiki/Q13084 (Dubhe), https://www.wikidata.org/wiki/Q13096 (Merak), https://www.wikidata.org/wiki/Q13099 (Phecda), https://www.wikidata.org/wiki/Q850779 (Megrez), https://www.wikidata.org/wiki/Q13091 (Alioth), https://www.wikidata.org/wiki/Q66477109 (Mizar), https://www.wikidata.org/wiki/Q13093 (Alkaid), read 2026-12-29.

## 11. Not yet known
Nobody has made this design yet. A bench run must confirm that the small holes come out open, how wide and how bright phone torches are, and that both looks work in an ordinary dark room (`cad/print_notes.md`, "Needs a human").

## 12. Changes from the prepared spec
- **One flat star plate, not a dome of 11 panels** (triage). Out: snap tabs, light leaks at the seams, the base ring.
- **The box stands on the table, not on the phone.** A phone's torch sits near a corner beside a camera bump: a ring on top of it would lean and tip. Two feet and two short walls let the phone slide under.
- **One cap, not two.** The triage names two caps; the bare torch is already the big light, and a second cap would add a step without a new idea.
- **A ring of seven close holes.** "Sharper" is hard to judge; counting dots in a ring is easy.
- **All holes 1.6 mm,** the cap's too: 1.0 mm let the change show in only 80 % of simulated homes and prints less surely. Sizes by star brightness are out.
- **One star picture, the Plough,** from real star positions; the star card and the other constellations are out.
- **9–12 measures on paper** at 10 and 30 cm instead of 1 and 2 m, within reach of a ruler and without climbing.
- **Out:** story sections. Grams and hours are now the slicer's: 63 g, 2.1 h → 48.2 g, 1.7 h.
