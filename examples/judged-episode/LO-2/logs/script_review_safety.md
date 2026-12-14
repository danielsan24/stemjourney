# LO-2 script review — set safety (F, R) — reviewer s2c-safe-r9-LO-2 (2026-12-13)

Read: content/LO-2/script.md, premise.md (listed), experiments/LO-2/contract.json (load_steps, failure_rows), cad/print_notes.md, cad/parts.json, judges/JUDGES.md F and R and Added checks, SCRIPT_REVIEW_BRIEF. No other scratch folder opened. Not read: judges/verdicts, other episodes.

## Defects

| # | letter and rubric item | page / panel / step | what is wrong | the smallest change | blocking |
|---|---|---|---|---|---|
| 1 | F15/F17 + LESSONS 53/56 (C) lift-off | p3 Turning; p7 fix "crank jams"; p8 step 7; p9 fix rows; p14 set-up | print_notes: wheels 1–3 are held down by the wheel above; lift order is 4, 3, 2, 1 and back 1, 2, 3, 4. Script says "Lift the wheel that will not move" and "lift it" for every wheel in any order: a child pulls on a captive wheel with the crank train loaded, levering pins/axles (snap risk = small fragment, F13). | Step 7: "Lift the wheels off, wheel 4 first, then 3, 2, 1. Set each to 0 and put them back, wheel 1 first." Same order in jam rows p7/p9, p9 designed-failure row, p14 set-up and p3 Turning. | yes |
| 2 | LESSONS 56 / C placing; F15 guard | p7 steps 1–6, p2 test fit, "Reading order" note, panel 9 scene | CAD: crank axle on the LEFT; wheels 1 and 2 front row, 3 behind 2, 4 behind 1 (not a single row rising right-to-left). Script: crank at the right, wheels in a row rising left. Every place step and the hand position (which hand holds the base, where the gaps are) are wrong. | Rewrite step 1/2 and the reading-order note from features.json; fill {{cad:crank_side}} = left; pictures follow features.json. | yes |
| 3 | No back and forth / Stop line in full | p7 (steps 1–6, Try it) | Turning page with no Stop line; facing page 6 is comic. | Add the p3 Stop line in full on p7. | yes |
| 4 | No back and forth: safety line weakened | p9 Stop row, p14 Stop line | Repeats drop "or the crank jams hard … never force it … put the counter away out of reach" from p3. Brief: repeated safety lines are not shortened. Also p9 marks the Stop row "optional, priority 1" for cutting. | Print the p3 Stop sentence in full on p9 and p14; remove it from the cut list. | yes |
| 5 | F13/F17(d) small parts | p3 Younger children; p7 fix wobble | Tape piece (5 cm) and broken axle tips are not named in disposal; p3 says only "snapped pin or cracked piece of a wheel". Base axles Ø 8 snap off as < 30 mm pieces, crank disc too. | "a snapped axle, a cracked piece of the crank or a wheel, or used tape" ; keep the 80-char regex. | no |
| 6 | F15 rotating parts | p8 step 10 / p9 | Model: at turns 8 and 16 all four wheels move at once, wheel 4 up to 32× crank speed; pinch/jam point and bench force untested. Turning line says "slowly" but nothing marks turns 7→8 and 15→16. | Add to step 10: "Turns 8 and 16 are the stiffest: turn extra slowly; if it will not go, stop." | no (doubt) |
| 7 | F15 tip-over | p3 Turning, p11/p12 panels | Counter tips at ~0.66 N at the knob (51 g). Hold-base rule covers it, but panel 19 (Pia "turns on") does not show the other hand on the base. | Panel 19 scene: "one hand flat on the base". | no |
| 8 | LESSONS 53 load_steps[1] | p7/p9 jam rows | Contract says jam recovery uses child 2 hands + grown-up 1; rows never call the grown-up. | "The crank jams? Stop and call your grown-up. …" | no |
| 9 | F2 | p2 printing line | F2 wants the booklet to say the printer's mains use is adult work before the session; p2 says "grown-up job … day ahead" but not that no mains/electricity is used in the experiment. | Add "No electricity is used in the session." | no |
| 10 | F19 / D numbers | p1 facts, p2 Times | 2.1 h / 64 g vs print_notes 1.59 h / 51.3 g (model). | Use oracle/print_notes values. | no |
| 11 | R5.4 fine motor | p8 step 7 | Setting a wheel to 0 needs it to be turned until its slots line up and it drops (print_notes item 3) — fiddly; the only alternative is "help with a stiff wheel". | Step 7: "Hard to line up? Your grown-up sets it." | no |
| 12 | R5.4 / cannot_do | p7 steps 3–6 "Stiff push? Ask a grown-up" | Wheels "drop" with no push (free fit); the line suggests forcing. Real difficulty is alignment. | "Won't drop? Turn it a little until it drops." | no |
| 13 | F (story) height | p3 "In the story" | Fine, but story_hazard key in contract is null although the roof railing is a story hazard (missing key that applies). | Fill contract story_hazard, small_parts, stop_condition keys. | no |

## F checklist
| item | result | evidence |
|---|---|---|
| F1 flame | PASS | none |
| F2 mains | PASS (weak, row 9) | p2 "printing is a grown-up job … a day ahead" |
| F3 heat | PASS | none |
| F4 chemicals | PASS | none (pencil lead only) |
| F5 lasers | PASS | none |
| F6 glass mirrors | PASS | none |
| F7 culturing | PASS | none |
| F8 balloons | PASS | none |
| F9 printing adult | PASS | p2 ventilated room, children away; panel 6 children at the door; PLA (no LW-PLA) |
| F10 magnets | PASS | none |
| F11 batteries | PASS | none |
| F12 pressure | PASS | none |
| F13 small parts | PASS (row 5) | p3 "every printed part at least 30 mm", parts.json small=false, bin broken bits |
| F14 sharp tools | PASS | p2 "fingers only, never a blade"; no tool in any panel |
| F15 rotating parts | FAIL | rows 1, 2 (wrong lift-off and wrong layout under the guard rule) |
| F16 water | n/a PASS | no water |
| F17 grown-up check | FAIL | (a)–(e) present, but the Stop line is shortened on p9/p14 and missing on p7 (rows 3–4); lift order missing |
| F18 food contact | PASS | none |
| F19 information | PASS with doubts | rows 6, 10 |

Scenes with hazards: roof railing (all comic panels, p14 activity) — Ines at the table every panel, p3 names it with the rule: PASS. Printer (panel 6) — children at door, p2 rule: PASS. No water, heat, tool, road.

Steps needing strength/fine fingers/two hands/reading: turning (two hands → p3 alternative: adult holds base) PASS; step 7 lift/align (row 11); steps 11–13 reading/writing (p3 "says each 0 and 1, you write it") PASS; jam recovery (row 8).

## Not checkable from the script
- Whether a seated child can read wheels 3 and 4 behind the front row (print_notes bench test open).
- Force at the knob at turns 8/16; real tip-over; whether lifted wheels re-seat easily.
- Greyscale legibility of the tag's dark/light circles and the 5.5 mm digits; type sizes.
- Pictures showing base-holding hand and fingers out of gaps on pp 7–9, 11–12.
