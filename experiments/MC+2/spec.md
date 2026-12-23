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
session_minutes: {6-8: 20, 9-12: 35}
print_hours: 1.8
filament_grams: 40
source_candidates: [CAND-126]
licence_provenance: redesign-from-concept
status: prepared
---

# MC+2 — Turn It, Slide It

An activity card, 6 pages (`design/CARD_TEMPLATE.md`, `pages.json`), English only. The long booklet of this experiment is in `examples/MC+2/` (history). The CAD is the same.

## 1. What the card does
A gear whose teeth touch a straight toothed bar turns round-and-round motion into straight-line motion. The bar slides the same distance for every whole turn of the same gear.
- **Everybody:** build with the small gear in hole 15, guess, turn the knob once, read the bar at the pointer. Turn back to 0 and do it again.
- **9–12, go further:** half a turn of the big gear in hole 30. Guess in mm, measure, and find out why it is as far as one turn of the small gear: 15 teeth go past both times.

**One thing to change:** how many gear teeth go past the bar. **Difficulty 2:** the toothed bar, a gear that must drop between the bar's teeth, and a reading at a pointer are new after MC-1.

Why the big gear is the one extension: it gives a number to predict and a surprise. The small gear in hole 30 gives only "nothing moves", and the 12 mm gap shows it before the turn. That case stays as a help row.

## 2. Numbers the card may quote
| what | value | source |
|---|---|---|
| small gear, hole 15, 1 turn | about 94 mm, a little past mark 3; 91 to 97 mm is fine | `cad/oracle.json` 94.0; `expected.md` 93.85 |
| big gear, hole 30, half a turn | about 94 mm | the same |
| end of the bar | 120 mm, mark 4 (big gear: after 0.64 turn) | `cad/oracle.json` |
| tooth spacing | 6.28 mm; 15 × 6.28 mm is about 94 mm | π × module 2 |
| bar marks | a number every 30 mm (3 cm), a short mark every 5 mm | `cad/parts.json` |
| clear table | 40 cm from side to side (the bar sweeps 283 mm) | `cad/oracle.json` |
| this card's print | 1 plate, about 1.8 h, about 40 g (1.82 h, 39.7 g) | `release/slicer.json` |
| MC-1 parts, if a family has none | gear15, crank, 3 × pin_M: about 8 g, 0.7 h (7.7 g, 0.69 h); with gear30: about 15 g, 1.1 h (15.4 g, 1.06 h) | sliced 2026-12-23 with the stock profile, one plate; not printed |

The question a child answers by looking ("further than mark 2?") is clear: ratio 17 against the reading error, right in 100 % of 5000 simulated homes. "A little past mark 3" is marginal (1.9), so no guess depends on it. All of it is modelled, not bench-tested.

## 3. Steps
Set-up by the grown-up: the knob is already in the handle.
1. Bar over the two guide holes, numbers up, teeth towards 15 and 30.
2. Two pins through the slot into the guide holes, flat sides towards you.
3. Slide the bar right until it stops: the pointer shows 0.
4. Small gear on the third pin, up against the head.
5. Arrow at triangle 15; pin into hole 15.
6. Handle with its knob on the gear, key in the arrow.

Guess: A not as far as 1, B between 1 and 2, C further than 2 (right).

7. Turn the knob once round, slowly, clockwise.
8. Read the mark at the pointer, from straight above.

Then back to 0 and steps 7 and 8 once more. **9–12:** handle and knob off; a grown-up tips the board and squeezes the pin's tail tips; pin out; big gear on the pin; bar to 0; arrow at triangle 30, pin into hole 30; knob in the big gear's own hole (no handle); half a turn: the arrow points at the bar.

**It comes apart** the same way: handle and knob off, board tipped up, tail tips squeezed, pins out.

## 4. If it doesn't work
Ten rows, in `contract.json` (`failure_rows`): guide pin won't go in (flat side), bar stays still (small gear in hole 30), gear won't drop down, knob turns only one way, handle lifts off, knob falls out, stiff (S pins), pin loose (L pins), mark differs, crack or hard jam.

## 5. Parts, checked against the CAD
| part | name | size (mm) | from |
|---|---|---|---|
| `bar` | bar | 163.4 × 25.8 × 5.2 | this card, `cad/mc_plus_2.py` |
| `board` | board | 130 × 114 × 22.8 | this card |
| `handle` | handle | 38.2 × 17 × 10 | this card |
| `gear15` | small gear | 33 across | MC-1, unchanged |
| `pin_M` × 3 | pin | 30 long | MC-1; use the size that fitted there |
| `crank` | knob | 31.5 long | MC-1 |
| `gear30` | big gear | 63 across | MC-1; 9–12 only |

- `mc_plus_2.py` imports module, teeth, pin, bores, board thickness, arrow and knob hole from `experiments/MC-1/cad/mc_1.py` (`import mc_1 as g`); nothing is typed twice. `make cad` and `make cad-check` pass on the unchanged source (2026-12-23).
- Travel: slot 153 − guide pins 25 apart − pin 8 = 120 mm. Gear holes 15 and 30 mm from the bar's pitch line.
- The gear must go on its pin before the pin goes into the board: the pin's head is wider than the gear's hole.
- The small gear has no knob hole, so it needs the handle. The big gear has its own.
- MC-1's pin_S and pin_L (`fit_variants.3mf`) adjust the fits. One variant of its own: `handle_loose`, only if the handle binds.
- A1 mini: native fit. Nothing to change in the slicer, so no entry in `print/settings.yaml`.

**Home:** nothing needed but a flat table. Nice to have: pencil, ruler, tape, marker, yoghurt pot with cling film. No top-up.

## 6. Safety
Rules applied, word for word from `design/GUIDANCE.md`:
- §7.1: "**Printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer."
- §7.1: "**Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult present); anything that spins or flies is guarded and never aimed at a person."
- §7.3: "**Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part."

Hazards: a pinch where the gear meets the bar, between slot and pin, and under the turning handle; the unheld board tips at about 0.5 N on the knob; broken teeth and tips near a child under 3. No magnet, water, heat, light, noise, launch or stored energy. Smallest part: 30 mm.

**The Grown-up check, pages 2 and 3 (keep these words; `required_lines` test them):**

> **The day before: printing is a grown-up job.** Print in a ventilated room; children stay away from the running printer. Print files: the download `MC-plus-2-print`. Bed 220 mm or more: folder `bed_220mm`; A1 mini: folder `bed_180mm`; 1 plate. Stock 0.20 mm PLA profile, no brim, no supports. **Clear the prints:** peel off loose strings and any first-layer lip with your fingers, before the session. **One colour only?** Go over the numbers, marks, arrows and triangles with a marker.
>
> **Test fit (5 min), right after printing.** Drop the knob into the handle's small round hole. Build it once yourself with steps 1 to 7 on pages 4 and 5. Check: each guide pin clicks, one finger slides the bar from end to end, and one turn of the handle slides the bar smoothly while you hold the board flat at its back edge. **For 9–12, the big gear too:** bar to 0, handle and knob off, squeeze the gear pin's tail tips under the board and pull it out. Big gear on the pin, its arrow at triangle 30, pin into hole 30, the knob in the gear's own small round hole: half a turn is enough. Never force the bar at its end. Stiff? Use S pins. Loose, or the bar jerks? Use L pins. Swap the two guide pins for the bar, the third pin for the gear. Both sizes are in station 2's `fit_variants.3mf`. **Handle tight?** Print the looser one from this card's `fit_variants.3mf`. **Key loose in the arrow?** One turn of thin tape round the key. Then take everything apart: the child builds it.
>
> **Set-up (2 min).** Board on a flat indoor table, its pointer nearest the child, with 40 cm clear from side to side: the bar slides out past both ends of the board. Lay out the parts, the knob already in the handle. No cups or plants beside the board.
>
> **Stay with the child for the whole session.** **You do:** print, test the fits, hold the board flat while the child pushes or pulls a pin and all the time the child turns the knob, pull out a stiff pin. **The child does:** guesses, builds, turns the knob, reads the mark, says or writes what they see. **Hold the board** at its back edge, by triangle 30, clear of the gear and the bar: a light push on the knob can tip it. A child who cannot turn the knob tells you which way and when to stop, and you turn it.
>
> **Pinch point:** a fingertip can be pinched where the gear meets the bar, between the bar's slot and a pin, and under the turning handle. The child turns by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it. Pushing a pin in? No hand under the hole.
>
> **Test objects:** every part is 30 mm or longer. Nothing small goes on the bar: no coins, beads or marbles.
>
> **Check before every session:** look over the bar's teeth and thin ends, both gears' teeth, the pins' split tips, the handle's key, the knob's peg and the board round its holes. If a piece has cracked or snapped off, bin the small piece straight away and reprint the part. **Stop if** the bar, a gear, a pin, the handle, the knob or the board cracks, or the bar jams hard: hands off, take the knob out, and put the part away, out of reach. A new part is printed before the next session, never during it.
>
> **Younger children in the house (under 3):** bin a snapped tooth or any broken bit at once, and store the pins, the knob, the handle and the gears in a closed pot out of their reach. They stay away from the table while the loose pins and knob are out.
>
> **What to expect (model estimates).** Small gear in hole 15, one turn: the bar slides about 94 mm, a little past its mark 3. Big gear in hole 30, half a turn: about 94 mm again. Reading 91 to 97 mm is fine for both. The bar reaches its end at 120 mm, mark 4.
>
> **Clean-up (3 min):** lift off the handle and knob. Tip the board up, squeeze each pin's tail tips under the board and pull it out. Put the gears, pins and knob back with station 2's parts, and the bar, board and handle with them, out of reach. Broken bits go in the bin.
>
> **Ask, don't tell.** Let the child build and turn; do not take over. At the guess, ask: "Why do you think so?" After the turn: "What did the gear do to the bar?" The child explains first.

**Page 6 in full; pages 4 and 5 hold the parts of it that belong to their steps (pins on 4, the turn on 5):** "A grown-up stays with you and holds the board flat at its back edge while you push a pin and while you turn. No hand under the hole. Turn by the knob, slowly. Fingers stay off the teeth and out of the slot. When the bar stops, stop turning: never force it. Keep the table clear on both sides: the bar slides out past the board." On page 6 it stands just before the 9–12 part.

**Pages 4, 5 and 6, each:** "Teeth on teeth? Do not push. Put two fingertips on top of the gear. Turn it a tiny bit left and right until it drops in. Then push the pin." and "Something cracks, or the bar jams hard? Stop: hands off. Tell your grown-up. The grown-up takes the knob out and puts the part away, out of reach. A new part is printed before the next session, never during it."

**Lines of the long version that left with what they were about:** the story cupboard (no fingers in a real lock, bolt or door) and the sliding gate of its last page (stand well back). If page 6 names a real lock, bolt or gate as an everyday example, its line comes back with it.

## 7. Time
- **Printing:** about 1.8 h, about 40 g (`release/slicer.json`), one plate.
- **Session:** 6–8: build 9, guess 2, turn twice 5, talk 4 = 20 min. 9–12: the same and 15 for the big gear = 35 min. Estimates.
- **Grown-up:** test fit 5 min, set-up 2 min, clean-up 3 min.

## 8. Home items and page fit
**Home:** needed: nothing but a flat table, 40 cm clear from side to side. Nice to have: pencil, ruler, tape, marker, yoghurt pot with cling film.

**Pages:** six (`pages.json`). On four pages, step pictures of 56 × 40 mm made the build page 1.6 mm too long, and the Grown-up check filled 96.5 % of its page without one picture. Page 1 title and parts, 2 the Grown-up check before the day, 3 on the day, 4 build (steps 1 to 6), 5 guess, steps 7 and 8 and the help box, 6 result, why, 9–12.

## 9. Licence
CAND-126 (SEED-126), "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1 (URL carried over, not fetched; licence not verified, treated as not allowed). Redesign from concept: no geometry, text or image copied. The bar follows the MC-1 module-2 standard; board and handle are original.

## 10. Changes from the prepared spec
From the long version (`examples/MC+2/experiment/spec.md`; its section 16 lists how the design first changed):
1. Story, characters, map and last-page activity are out.
2. No choice of hole for the child: the small gear goes into hole 15. Hole 30 with the small gear is a help row, no longer a planned surprise.
3. One extension instead of four table rows: half a turn of the big gear. The whole turn that hits the end stop and the free-choice row are out.
4. 22 pictured steps became 8. Both guide pins are one step; the knob goes into the handle at set-up.
5. The test fit points forward to steps 1 to 7 on pages 4 and 5 instead of repeating them.
6. The amounts for families without MC-1 parts are slicer figures now (the long version had a model estimate: 17.8 g).
