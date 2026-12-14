# LO-2 script review — fixes (s2cf-r9-LO-2, 2026-12-13)

Read: experiments/STAGE2B_STORY_BRIEF.md, SCRIPT_REVIEW_BRIEF.md (fixer part), both review files, content/LO-2/script.md, experiments/LO-2/contract.json, cad/print_notes.md, cad/features.json, scratch/orch_notes/LO-2.md [2026-12-13 s2a-r9-LO-2] (the 8 script changes; all 8 made). Backups: scratch/LO-2/s2cf-r9-LO-2/script.before.md, contract.before.json. Edit script: scratch/LO-2/s2cf-r9-LO-2/fix.py.

Shared wording used everywhere it is needed:
- Stop line (p3, in full on p7, p9, p14): "**Stop if** the base, a pin, the crank or a wheel cracks, or the crank jams hard: stop turning, never force it, and put the counter away out of reach. A new part is printed before the next session, never during it."
- Set to 0 (p8 step 8, p9 fix, p14 set-up): "Set every wheel to 0: lift off wheel 4, then 3, 2, 1. Put back wheel 1, 2, 3, then 4: turn it until 0 is at the arrow and it drops."
- Jam row (p7, p9, p14): "The crank jams? Stop. Turn it back a little and let go of the knob. Find the wheel that sits high and push it down on its own step. To lift a wheel, first lift the wheels above it: wheel 4, then 3, 2, 1. Still stuck? Call your grown-up. Then set every wheel to 0 and count again."

## Set procedure (s2c-proc)
| # | blocking | answer |
|---|---|---|
| 1 layout | yes | FIXED. Header "Layout and reading order" from features.json: crank left; wheel 1, 2 front; 3 behind 2; 4 behind 1. Step 1 "numbers 1 and 2 towards you, the crank pin at your left"; step 2 "pin at the left"; steps 4–6 name the neighbour; panel 9 scene and p7 picture notes follow the CAD. |
| 2 Pia caption | yes | FIXED. "Wheel 4 sits on the highest step, at the back." (caption, panel 11 scene, note); contract guesses[pia].guess updated; regex still matches. |
| 3 table/tag/p13 order | yes | FIXED. Columns "wheel 4 (step 4) … wheel 1 (step 1)", "as the wheels sit" dropped, small base plan beside the p8 table; p9 tag boxes keep their wheel labels; p13 diagram is the plan from above with each worth, reading order printed under it; p14 activity circles labelled by wheel. |
| 4 pointer -> arrow | yes | FIXED. No "pointer" left in any page text; glossary defines the arrow on each pin top (1 a little left, 0 a little right); p2 base tile; panels 9, 12, 15, cover. Contract failure_rows[0] fix_regex now "(?i)turn it until 0 is at the arrow", recovery rewritten. |
| 5 lift order | yes | FIXED. Lift 4, 3, 2, 1, put back 1, 2, 3, 4 in step 8, p9 designed-failure row, jam rows, p14 set-up, p3 Turning, p2 test fit, panel 15 scene. |
| 6 wheels drop when slots line up | yes | FIXED. Step 3 "Put a wheel on the pin of step 1, digits up. Turn it gently until it drops all the way down."; 4–6 "the same". No word on 0, so the planned failure stays (two of four drop positions show 1, digits 1 0 1 0). |
| 7 step order | yes | FIXED. Step 7 crank first ("Crank arrow not on the dot? Lift the crank off and put it back, arrow on the dot."; lifting, not turning back), step 8 set to 0, step 9 check. Pause point after step 9 unchanged. |
| 8 print figures | yes | FIXED. 1.6 h, 51 g (model estimates) on p1 and p2. |
| 9 placeholders | no | FIXED. Sizes 122 × 100 × 30, 39 × 30 × 33, 43 × 43 × 8 mm; 1 plate on each bed; wheel face "digits up". No `{{cad:…}}` left in page text. |
| 10 p10 pointer to step 12 | yes | FIXED. P10 draws the tag again (small) and asks "The tin's number (dark is 1, light is 0): ___". |
| 11 counter actions p10/p13 | yes | FIXED by removing the counter actions: p10 "Not sure yet … Write what you are not sure about"; p10 Show someone = your table; p13 Show someone = your four circles on the map. Neither page touches the counter now, so neither needs turning or Stop lines. |
| 12 Stop line p9/p14, jam row p14 | yes | FIXED. Stop line in full on p9 and p14 (and p7), removed from the cut list; jam row added to p14. |
| 13 recount after jam | no | FIXED (jam row ends "Then set every wheel to 0 and count again."). |
| 14 turns 8/16 | no | FIXED. Step 10 and p3 Turning: "At turns 8 and 16 every wheel moves at once: turn extra slowly."; p2 test fit too. |
| 15 no push hard | no | FIXED. "Won't drop? Turn it a little until it drops. Never push hard." p7 and p14; p2 "Push the crank" gone. |
| 16 cut marks | no | FIXED. Panel 7 "four cut marks 1, 0, 1, 0"; part tile "1 0 1 0 cut round it". |
| 17 lift check in test fit | no | FIXED. "Lift wheel 4, then 3, 2, 1 off and put them back." + turn each until it drops. |
| 18 p14 paper wheel | no | FIXED. "Count to 16 on the counter; at turn 16, move your paper wheel to 1." Fifth wheel "would come after wheel 4" (no left/right). |
| 19 tip-over | no | KEPT (pass, no change needed); panel 19 now shows one hand flat on the base. |

## Set safety (s2c-safe)
| # | blocking | answer |
|---|---|---|
| 1 lift order | yes | FIXED (as proc 5). |
| 2 layout | yes | FIXED (as proc 1). |
| 3 Stop line on p7 | yes | FIXED. P3 Stop line in full as the last row of p7's fix box. |
| 4 Stop line shortened p9/p14 | yes | FIXED. In full on both, no longer optional. |
| 5 small parts | no | FIXED. "a snapped pin, a cracked piece of the crank or a wheel, or used tape is a choking danger" (small_parts regex still matches: "snapped pin" within 80). Base has five pins: p2 clear prints and p3 Check name "five pins". |
| 6 turns 8/16 | no | FIXED (as proc 14). |
| 7 panel 19 hand | no | FIXED. "one hand flat on the base". |
| 8 jam calls grown-up | no | FIXED. "Still stuck? Call your grown-up." in the jam row. |
| 9 no electricity | no | FIXED. P2: "No electricity is used in the session." |
| 10 figures | no | FIXED (as proc 8). |
| 11 grown-up aligns | no | FIXED. P7 "Hard to line up? Your grown-up sets it."; p3 You do: "set a wheel that will not drop". |
| 12 won't drop | no | FIXED (as proc 15). |
| 13 contract keys | no | FIXED. contract story_hazard, small_parts, stop_condition filled. |

## Contract changes
failure_rows[0] (recovery, fix_regex pointer -> arrow), failure_rows[1].recovery (lift order, grown-up, recount; regex unchanged and matching), load_steps[1].where, guesses[pia].guess, recall.sentence and science_statements worth/read split (same words, see below), story_hazard, small_parts, stop_condition. Names, counts and parts unchanged; no change to a part, count or size, so 2A needs no notice.

## Word count
`tools/wordcount.py content/LO-2/script.md`: WORDCOUNT OK (was FAIL on three contract sentences). Split, same words: p5 recall "At every pin on the lentil board… a lentil went one of two ways." (regex still matches); p11 worth "So alone, wheel 1 is worth 1 turn. Wheel 2 is worth 2, …"; p13 read "… every wheel that shows 1. 1 0 1 1 is 8 + 2 + 1 = 11." Contract texts changed to match. WARN only: adult p2 359, p3 472 words (fit decided in mm). Every required_lines, adult_prep, guesses, failure_rows, variants and recall regex matches the script.

## Page fit (tools/page_skeleton.py, scratch/LO-2/s2cf-r9-LO-2/skel.md, real text, grey boxes for pictures, vertical tables)
| page | used mm of 267 | free mm | free % | fits | 10 % target |
|---|---|---|---|---|---|
| 2 | 216.8 | 50.2 | 18.8 | yes | met (≥ 8 %, lesson 90) |
| 3 | 163.8 | 103.2 | 38.7 | yes | met (≥ 8 %) |
| 7 | 264.6 | 2.4 | 0.9 | yes | missed by 24.3 mm |
| 8 | 258.3 | 8.7 | 3.3 | yes | missed by 18.0 mm |
| 9 | 255.1 | 11.9 | 4.5 | yes | missed by 14.8 mm |
| 10 | 193.3 | 73.7 | 27.6 | yes | met |
All pages fit 267 mm at full type; stage 3 may start. P7–9 miss the 10 % target because of the repeated Stop line and jam row (safety, never shortened). Stage 3 room on p7: step pictures were measured at 56 × 36 mm; larger pictures will not fit.

## Not checkable from the script
Whether a wheel can drop with 1 at its arrow (planned failure; by the digit layout 1 0 1 0 two of four drop positions should show 1), digit legibility, a seated child seeing wheels 3–4, force at turns 8/16: CAD bench / stage 3 / panel.
