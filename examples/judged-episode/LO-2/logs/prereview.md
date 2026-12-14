# LO-2 pre-review (stage 4, s4-r9-LO-2, 2026-12-13)

## Step 0 — script
- Before: PRECHECK PASS, 0 fail, 2 warn: (1) cadsrc lo_2.py:376 bare number 0.1; (2) steps p8 step 8 two actions. check_pdf OK (14 pages A4, min 11 pt). reading_check OK.
- After: PRECHECK PASS, 0 fail, 1 warn: `status.json checksum is not the current PDF` (orchestrator file, updated at stage close; not mine). check_pdf OK; reading_check OK: no flags.
- WARN 1 fixed: named the constant `HUB_FILL = 0.1` in lo_2.py; re-ran lo_2.py: check_mesh.json identical, base/crank/wheel STL byte-identical.
- WARN 2 fixed: step 8 is now one action (lift off 4, 3, 2, 1); setting to 0 is step 9.

## Step 2 — tests
1. Cold build (pp 2-3, 7-10): steps 1-6 each name one part with its count tag (×1 base, ×1 crank, ×1 wheel) and the step number; done-state shown (wheel dropped, arrow). Try it (4 turns, read wheel 4) gives a result; with the wrong start (0100) the oracle gives wheel 4 = 1 at turn 4, which the p9 fix row covers. Step 11 table against oracle readings 0..16: the Grown-up check (p10 upside down) expects 8 / 11 / 15 / 16 = oracle wheel4_first, tin_number, all_ones, rollover. No back-and-forth: the turning line and the jam row are repeated on 7/8/9.
2. Covered captions: panel 5 (Mira shows the lentil board) failed: the Logbook covered Pia's face and floated off Mira's hand. Fixed (see table). Others: panel 8 Ines raises a thumb rather than pointing at a circle (action is in the caption) — left, see below.
3. Give-away: p8 step 11 "At turns 8 and 16 every wheel moves at once" tells the child something happens at turn 8 (answer: wheel 4 first shows 1 at turn 8). Same numbers on p2 test fit and p3 Turning. Fixed on all three. p9 "Lost count" row said "That is turn 16, the same as the start" (part of contract.answer.statement) — fixed. Cover, Who's who, legends: no token. Page 12: the tin opens with turn 11 from the child's table; a different result would not open it.
4. Literal science: "Each wheel holds down the one below" true for wheels 1-3 (oracle lift_order). "Twice in 16 turns every wheel moves at once" true (oracle change_turns w4 = 8, 16). Sizes 122 × 100 × 30, 39 × 30 × 33, 43 × 43 × 8 from CAD; grams/hours marked model estimates.
5. Lists: p2 parts and counts = contract (base 1, crank 1, wheel 4); Needed pencil, paper; tape under Nice to have with its amount. Fix box: no blade, no sanding; tape and pencil lead are grown-up actions. Free space: p2 21.3 %, p3 36.7 % (≥ 8 %). Under 10 %: p7 7.2 % (247.7 mm; first to go: the "Won't drop?" line, repeated from step 3), p9 3.4 % (258.0 mm; first to go: shrink tag figure from 120 to 100 mm). Both under the 267 mm stop.
6. Verb count: step 7 had "Lift the crank off and put it back" -> "Put the crank back on its pin". Step 8 two actions -> one. Step 13 (write + find) -> steps 13 write, 14 find; old step 14 (find + draw) -> step 15 draw. No step figure contains a character.
7. Guess audit: Teo p6 panel 9 caption "My guess: after 1 turn. Same wheel, so they change together." (guess, reason about sameness, wrong); Mira panel 10 "after 4 turns. Because there are 4 wheels." (surface); Pia panel 11 "after 8 turns" with caption "Wheel 4 sits on the highest step" (surface, no mechanism). Ending uses 11 (tag, p5 / table p9) and the table; nothing first met after the test. One word per idea: "wheel", "step", "arrow", "turn".
8. Truth table: "every wheel moves at once" × the single build variant (tape_pin is a fit variant, not a mechanism variant): true at 8 and 16 only, now worded "twice in 16 turns". "Feels stiff? Turn extra slowly" true for every variant.
9. Adult-prep parity: print_notes "After printing" (clear strings, test fit 16 turns, wobble -> tape, stiff -> pencil lead, lift check) all on p2 with times (2 + 5 min). Test fit covers the only variant fit (tape_pin).

## Step 2c
10. Recovery rows: jam, rub, wobble, stiff, wheel 4 early (wrong start), lost count, cracked part: each has a row. Reprint only for cracks.
11. Promised choices: guess card (1/4/8/own), own number 1-15 on p9 step 15; both in the essential session.
12. Numbers after CAD: 51 g / 1.6 h = check_mesh model (51.3 g, 1.59 h); parts 24.7 + 8.2 + 4 × 4.6 = 51.3. Pencil under Needed. No top-up items.
13. Picture state: steps 3-6 add one wheel each; step 8 shows lifting, step 9 back at 0, step 10 all 0. Steps 12-15 have tables/tag/circles in place of a picture.
14. Names before use: Mira, Teo, Pia, Coil, Ines, Rosa in Who's who (p2); "lentil board" introduced in panel 5 caption as a recall line (contract recall).
15. Another way in: dark/light circles also as 1/0 in words; hold-base alternative on p3; writing alternative (say it); 9-12 worked example on p10 Logbook.

## Defects -> fix -> re-check
| # | Defect | Fix | Re-checked |
|---|---|---|---|
| 1 | p8 step 8 two actions | cut "Set every wheel to 0." (step 9 does it) | precheck steps OK; p8 preview |
| 2 | p8 step 7 two verbs | "Put the crank back on its pin, arrow on the dot." | p8 preview, precheck |
| 3 | p8 "At turns 8 and 16 every wheel moves at once" (answer hint) | "Feels stiff? Turn extra slowly." | answer tokens: precheck give-away OK |
| 4 | p3 Turning line names turns 8, 16 | "Twice in 16 turns every wheel moves at once: turn extra slowly there." (same safety content, not shorter) | precheck flow,required OK |
| 5 | p2 test fit names turns 8, 16 | "extra slowly where all four wheels move at once" | precheck adult_prep regex OK |
| 6 | p9 lost-count row states turn 16 = start | "Count again from turn 0 on a sheet of paper." | fix_regex lost count OK |
| 7 | p9 steps 13, 14 two verbs each | split into 13 write, 14 find, 15 draw (own_choice line kept) | precheck required own_choice, reading gu-reads ≤ 12 words |
| 8 | p5 panel 5 Logbook covers Pia's face, floats off Mira's hand | book moved into Mira's hands at chest, Pia moved 2 mm; bubble re-placed | crop of panel 5 looked at: all faces clear, tail at Mira's mouth |
| 9 | lo_2.py:376 bare 0.1 | `HUB_FILL` constant | lo_2.py re-run: check_mesh identical, STLs byte-identical |

## Not fixed
- p9 3.4 % free and p7 7.2 %: under the 10 % target, within the 267 mm stop; optional blocks named above.
- Panel 8 Ines thumbs-up instead of pointing at a circle; comic panels generally busy. Left for the judges' D round (a redraw of make_comic poses is larger than one change).
- status.json checksum WARN: orchestrator's file.

## Needs a human
- Slicer run (replace the 51 g / 1.6 h model estimates; bridging of the wheel middle layer; 4 mm cut digits readable).
- Physical test fit: 16 turns ending 0 0 0 0; the turn at 8 and 16 (all wheels at once; knob force not measured); wobble -> one turn of tape (untested fallback); stiff -> pencil lead (untested fallback); lift check 4-3-2-1; tip-over push; can a seated child read wheels 3 and 4 over the front row.

## Risks I would bet on
1. D: comic panels busy, counter small in panels; panel 8 gesture.
2. R: p9 at 3.4 % free.
3. Q: step pictures small (42-56 mm wide).
