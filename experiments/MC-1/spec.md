---
exp_id: MC-1
code: MC-1            # topic code (design/topic_codes.yaml; never edit here first)
title: "Gear Teeth Count"
tier: core
week: 2
arc: 1
branches_from: null
row: R01
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 40, 9-12: 50}
print_hours: 2.2
filament_grams: 67.6
source_candidates: [CAND-124]
licence_provenance: redesign-from-concept
status: built
---

# MC-1 — Gear Teeth Count

## 1. Concept
When two gears mesh they turn in opposite directions, and the gear with fewer teeth turns faster, by the ratio of the tooth counts.
- **6–8:** Touching gears spin opposite ways, and the small gear spins more times than the big one: when the big gear turns once, the small gear turns exactly 3 times (45 teeth ÷ 15 teeth).
- **9–12:** The teeth pass the meeting point one for one, so turns of the small gear = (teeth on big gear ÷ teeth on small gear) × turns of the big gear (45 ÷ 15 = 3); a middle gear changes the direction but not that ratio.

Science note (judge M): the ratio is exact for meshed gears (no slipping), so the measured counts should match the prediction; any difference is a counting error, not "gear slip". Force (torque) is not taught here; it is saved for DY-3.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | puts each gear on a pin, snaps the pins into the board, turns the big gear with the crank, watches the arrows | builds three gear trains (15–45, 15–30, 15–30–45), predicts and records counts, finds the rule |
| reading | read-aloud by the adult | reads alone |
| steps the child does | five one-change Build steps, each pictured with its parts (×N), and a 'Ready!' picture: big gear onto a pin; its pin into hole 45, arrow on triangle 45; small gear onto a pin; its pin into hole 15, arrow on triangle 15; knob into the big gear (a slip fit: it may pop out, put it back). No paper flag and no tape (HUMAN_DIRECTIVES 12, after the human ran it: the gears' own cut-through arrows are enough for a 5-year-old to count turns). Try it (pictured): check the zero (both arrows on their triangles), turn the knob once, count the small arrow's returns aloud (counting rule in §6), say which way each turned, then (r7: a 'Your turn' line before the fast-spin panel, so the child tries first) Mira's middle gear (holes 45, T30, T15, knob in the 45), in three one-action pictures (5a remove-pin: squeeze the tail tips, then pull; 5b gear 30 onto the third pin, ×1 gear 30, ×1 pin; 5c train, push the pins into T30 and T15): pull the small gear's pin, slide the 30 gear onto the third pin, point all three arrows at their triangles, then push the pins into T30 and T15; guess, count again and say which way the small gear turns. Try this too (child's choice, r6; stop rule cv2 = judge K r8): in the step-5 train the knob goes in the middle 30, the child guesses, then counts the small arrow, stopping when the 30's arrow is back on its triangle (the 45's arrow won't be back yet): 2 turns. Try it step 2 says 'Stop when the knob gear's arrow is back on its triangle', so the taught rule gives 2, not 3, when the 30 drives; if rebuilt: gears on their pins first, arrows on their triangles, then pins in | the same, plus three trains, a 3-row table (teeth driver · teeth driven · predicted turns · counted turns), the idler test, and a "my choice" row 4 (the child designs a test: knob in the 45 or the 30, any counted gear; predicts first). To move a gear: squeeze the pin's tail tips under the board and pull the pin out; before each row, point every arrow at its triangle, then push the pins in (said inline in Try it step 5, the booklet's 9–12 rows and the 6–8 Try this too) |
| prediction form | pick a picture: "same way / opposite way"; then "small gear turns 1, 2 or 3 times?" (hold up 1, 2 or 3 fingers) | sentence + reason: "If the 45 gear turns once, the 15 gear will turn __ times, because…" |
| why-it-works | contrast picture: two meshed gears with opposite arrows (1 turn / 3 turns) + ≤ 2 sentences, the second giving the tooth-by-tooth cause: "Each tooth pushes one, so 45 teeth turn the small gear 3 times." | Claim–Evidence–Reasoning; first CER of the year, introduced with Mira's filled-in example about her balance from adventure 1, written to stand alone (a 9–12 child may have skipped MS-1, or it may be held; the Grown-up check says so) before the child writes their own; may be written later in the week |

## 3. Pedagogical devices used
- **POE:** Prediction Moment (direction and number of turns), Try It (count), Why It Works. First introduced in MS-1.
- **CER (9–12):** introduced here, the first 9–12 Why It Works of the year. Mira models a filled-in CER using MS-1 ("Claim: the salt cap is heavier than the foil ball. Evidence: the salt-cap pan went down; 5 blocks vs 2. Reasoning: a balance with equal arms tips toward more weight"), then the child writes the gear CER.
- **Productive failure:** the 6–8 child usually predicts the gears turn the same way; the 9–12 child usually predicts that a middle (idler) gear will change the speed. Both are framed as information. Helper tip: "let it fail, then ask why".
- **Dialogic prompts:** "What do you notice about the arrows?", "Where do the teeth meet?", "What would happen if we put a gear in the middle?" (introduced in MS-1's helper section).
- **Guess before you try:** Ines's rule from MS-1, recalled in the booklet's Guess first ("Ines's rule from adventure 1"). Teo names it "Guess-then-Go" only in Arc 2 (STORY_BIBLE), so the name is not used here.
- **Guided discovery:** steps fully pictured (early Arc 1).
- **Trail of discovery stamps:** MS-1.

## 4. Builds on
- **Earlier episodes:** MS-1: fair comparison by counting identical units, and checking the zero (here: start with both arrows pointing at their start triangles). The booklet says so in Try it (Mira: "Zero first, like our balance in adventure 1!"), in Guess first ("Ines's rule from adventure 1: guess before you try"), in the 9–12 CER (Mira's balance example) and in the meta line.
- **Parts made here for later:** the crank knob is reused in MC-2 (optional handle on the crank disc's knob hole); the module-2 gear set (15T, 30T, 45T), the axle pins and the peg board are reused in MC-3 (pulley wheels on the axle pins), MA-2 (30T and 45T gears draw in the ring), DY-3, LO-1 and LO-2. The interface is frozen here: module 2, 20° pressure angle, 6 mm face width, 8.0 mm axle pin, gear bore 8.45 mm (free rotation, +0.45), crank hole 6.3 mm (through), crank knob peg Ø 6.0 × 4.0 mm with a 1 mm root fillet, slip fit (2026-11-18, HUMAN_DIRECTIVES 12; was a 4.5 hole and a 4.45 × 5.5 press-fit peg, which broke); the MA-2 pen hole stays 4.5 mm (`PEN_HOLE`).
- **Prerequisites for an optional entry:** not applicable (Core). Side-quests MC+1…MC+5 branch from here and need these gears and pins.

## 5. Episode premise
Pia brings her grandma's hand whisk with her grandma's riddle: "How many spins for one turn?" The beaters whizz too fast to count, so the children build big, slow gears with start marks, count fairly, and use their count to answer the riddle (Story Return, r6: Pia counts the whisk's teeth, 18 and 6, three times as many like the 45 and 15 built, so the child's count of 3 answers the riddle; the whisk panel draws 18 and 6 teeth). Full premise: `content/MC-1/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the two meshed gears turn opposite ways. One turn of the 45-tooth gear turns the 15-tooth gear exactly 3 times; one turn of the 30-tooth gear turns the 15-tooth gear 2 times. In the 15–30–45 train, the middle 30 gear turns opposite to both, and the 45 and 15 gears turn the same way as each other; one turn of the 45 still turns the 15 three times.
- **Designed expected failure (productive failure):** 6–8: Teo predicts both gears turn the same way, "like bicycle wheels"; the arrows show the opposite. 9–12: Mira predicts the middle gear will make the small gear go "even faster"; the count stays at 3, and only the direction changes. The written prediction is compared with the count in the Story Return.

| symptom | cause | recovery |
|---|---|---|
| (removed 2026-11-18, HUMAN_DIRECTIVES 12) | the paper flag and its tape step are gone, so the flag can no longer drag under the gear | — |
| Lost count of the small gear's turns | Turning too fast; watching the wrong thing | Watch the small gear's cut-through arrow (outlined with a marker if all parts are one colour); count each return of the small arrow to its triangle (rule below); turn slowly; count aloud together; repeat once to check |
| I counted 2 (or 4); booklet row "My count changes, or I lost count" (pr2: no answer in the fix box, which sits beside Try it) | Missed the last return, or counted the start | Set both arrows on their triangles, turn again slowly, and don't count until the small arrow has left its triangle |
| Gear won't go on the pin once the pin is in the board | Wrong order: the pin head is wider than the gear bore | Gear on the pin first, then the pin into the board (Build step 1 says "Gear first, then the board!"). Booklet fix row: "A gear won't go on (its pin is already in the board), or an arrow is off its triangle: squeeze the tail tips and pull the pin out. Gear on the pin first, aim the arrow, push the pin back in." |
| Gears don't mesh / pin in the wrong hole (small gear in T15 instead of 15, so it misses the 45 or turns the wrong one) | Wrong hole | Each pin goes in the round hole its labelled triangle points at (45, 15 for the pair; 45, T30, T15 for the train); centre distances 60 / 45 / 75 are built into the board. Booklet fix row: "The small gear doesn't reach the big one, or its teeth jam: use hole 15, not T15." (pr2: no "wrong way" wording, so a child whose direction guess was wrong is not sent to move the gear.) |
| Each gear spins freely alone, but two are stiff together | Over-extruded teeth (machine variation eats the 0.25 mm backlash) | Adult prints the "easy" 15 or 30 gear (teeth 0.30 mm thinner) — the mesh's adjustable feature. Skipping cannot happen at these fixed centres |
| Gear stiff on its pin / gear wobbles | Bore under- or over-size | S pin (stiff) or L pin (wobble), 0.15 mm apart |
| An arrow off its triangle by any number of teeth | Pin pushed in before the arrow was set | Pull the pin out (squeeze the tail tips), point the arrow at its triangle, push it back (the triangles are cut at the meshing phase, so both arrows sit on their marks together) |
| Count is "3 and a bit"; booklet row: A number "and a bit" | Big gear turned past its triangle | Stop exactly when the big arrow is back on its triangle |
| Knob falls out too easily | Slip fit (on purpose, so the peg pops out instead of snapping); hole printed large (+0.15 machine variation) | Wrap one turn of tape round the peg, or the adult prints `crank_L` (peg 6.15, one 0.15 mm step larger); never turn the gear by its teeth |
| Pin won't snap into the board | Over-extrusion | Push firmly (2 mm lead-in); else swap to the S pin |

**Counting rule (booklet Try it, read aloud):** start with both arrows on their triangles. Don't count the start. Count each time the small arrow comes back to its triangle; the last one, as the knob gear's arrow stops on its triangle, counts too. One honest answer: 3 for 45 → 15, 2 for 30 → 15.

## 7. Time
- **Printing:** 2.2 h, 67.6 g (as built, corrected volume model with a 0.85 mm skin, `cad/check_mesh.json`; within the 72 g / 3.6 h design margin). The lightening windows in the board and in the 30 and 45 gears (2026-10-27) took it down from 86.2 g, 2.73 h. Week 2 has no other print.
- **Family session:** 6–8: 40 min (≤ 45); 9–12: 50 min (≤ 60).
- **Adult prep:** 10 min: check (5 min) each pin clicks into the board, each gear spins freely on a pin and the pair and train turn together; straight after printing, so a reprint never costs session time; on the day (5 min): remove strings and any first-layer lip, set the board on a clear, flat table. No flags and no tape to cut (HUMAN_DIRECTIVES 12); the 15T gear's flag slot `FLAG_SLOT_L` stays in the CAD (frozen part, unused by this booklet).
- **Session split (booklet Grown-up check, r6):** story and guess 10 · build 10 · try it 10 (9–12: 18) · why it works and story return 5 (9–12: 7) · stamp 5 = 40 (6–8) / 50 (9–12). Clean-up (5 min) comes after (6–8: 45 in all, within the cap). Essential: up to the Stamp; Try this too optional; the 9–12 CER may be written later in the week; pause points after the Build or after Try it.
- A1 mini: native fit (HUMAN_DIRECTIVES 15; every part fits the full 180 × 180 × 180 mm bed; 2 plates in `cad/out/a1mini/`, checked by `tools/cad_check.py` 2026-11-26)

## 8. Bill of materials
**Printed parts** (as built; sizes from the meshes, `cad/check_mesh.json`)

| name | function | size (mm) | filament | S/M/L |
|---|---|---|---|---|
| Peg board | base with round snap holes for the pair (45, 15) and the train (45, T30, T15) at 60 / 45 / 75 mm centre distances; a through-cut start triangle with a debossed label beside each hole; ribbed lightening windows (4 mm ribs, a solid ring round every hole and round every triangle and label); four hollow feet | 150 × 110 × 22 | PLA | no bought object; pins come in S/M/L |
| Gear 15T | small gear, pitch Ø 30, outside Ø 33; through-cut arrow; flag slot | Ø 33 × 6 | PLA | "easy" variant (teeth 0.30 thinner) only if a mesh binds |
| Gear 30T | middle gear, pitch Ø 60, outside Ø 63; arrow; 4 lightening windows between spokes; 6.3 mm crank hole at r = 20 | Ø 63 × 6 | PLA | "easy" variant only if needed |
| Gear 45T | big gear, pitch Ø 90, outside Ø 93; arrow; 4 lightening windows between spokes; 6.3 mm crank hole at r = 30 | Ø 93 × 6 | PLA | — |
| Axle pins ×3 (the pair uses 2, the train 3) | 8.0 mm D-flat pins, 30 mm long, 12 mm head, split snap tail; a gear goes on first and turns freely between head and board | 30 × 12 × 8.6 | PLA | S/M/L pin diameter 7.85 / 8.0 / 8.15 |
| Crank knob | slip fit in the 6.3 mm hole (peg Ø 6.0 × 4.0 mm with a 1 mm root fillet, 2 mm shorter than the gear): it may pop out, it does not snap; one turn of tape round the peg if it falls out too easily | Ø 12 × 31.5 | PLA | knob L (peg 6.15) only if needed: the knob falls out too easily |

**Home kit (HUMAN_DIRECTIVES 12: Needed vs Nice to have).** **Needed:** nothing; the printed parts are all the experiment needs (the gears' arrows are the counting marks). **Nice to have:** pencil ×1 (to write the guess and the counts; the child may say them instead: recording is "say it or write it"), tape ×1 short strip (only if the knob falls out too easily: one turn round the peg), yoghurt pot + cling film ×1 (to store the parts away from under-3s), markers or coloured pencils ×1 set (map and maze, pages 11–12), your big map ×1 (the A3 journey map; a family without it prints `dist/pdf-a3/journey_map.pdf` at A3 or on two A4 sheets taped; page 11). No paper flags, no scissors. Every item is named the same in the booklet's page-2 strip (judge B r9).

**Top-up:** none.

**Reprints and spares (only if needed):** S or L pins (≈ 1.3 g each); the "easy" 15-tooth (≈ 3.1 g) or 30-tooth (≈ 8.8 g) gear if a mesh binds; knob L (≈ 1.9 g) if the knob falls out too easily. Worst case, all of them: ≈ 16 g on top of the 67.6 g episode.

## 9. Safety notes (feeds the Grown-up check)
- **Rule 17:** no fire, water, mains, heat, chemicals, lasers, mirrors, microbes or balloons. Printing is adult-only, in a ventilated room, children away from the running printer; the adult trims first-layer lips before the session.
- **Rule 18 (magnets):** none.
- **Rule 19 (batteries):** none.
- **Rule 20 (pressure):** none.
- **Rule 21 (small parts, tools, rotating parts):** all parts are ≥ 30 mm (smallest: pins 30 mm, crank knob 31.5 mm, 15T gear 33 mm). Turning gears can pinch a fingertip at the mesh: hand-turned only and slow; the child turns by the crank knob, never by holding the teeth. No tools; the snap pins push in by hand. Adult: checks the snap tips are not cracked (a broken tip could shed a small fragment) and keeps any reprinted pins in the pot with the parts. Child: builds, turns, counts.
- **Rule 22 (Grown-up check):** hazards: fingertip pinch at the mesh; small-part caution for under-3s (store all gear parts in a yoghurt pot with cling film over the top). Clean-up: gears and pins go in the pot; they are reused in five later episodes.

## 10. Curriculum fit
- **Indicazioni Nazionali (2012), paraphrased, not quoted:** Tecnologia, traguardo for the end of primary school: knows and uses simple everyday objects and tools, and can describe their main function and structure and explain how they work (here: the gear train of a hand whisk). Matematica, area "Relazioni, dati e previsioni" (paraphrase: recognising and using relations between quantities; 9–12: the ratios 3 : 1 and 2 : 1).
- **NGSS:** developing and using models (a gear train as a model of the whisk); using mathematics and computational thinking (ratio); constructing explanations (CER, 9–12); planning and carrying out investigations (3–5 practice: predict, count, compare, the child's own "my choice" test).

## 11. Licence provenance
- CAND-124 (seed): "Educational Gear Examples 1", https://www.printables.com/model/1425715-educational-gear-examples-1 — licence not verified in the research (seed source); treated as not allowed.
- The CAND-124 URL is quoted from the human-provided seed report. It was **not fetched** (seeds are carried forward unchanged, rule 8); its `research/url_ledger.csv` row is marked 'not fetched — seed, cited only' (fx2-9) so the trail is self-contained; nothing from it is used.
- **Redesign from concept: no geometry, text or images copied.** Involute module-2 gears are generated by our own parametric code (`tools/cadlib.py` at CAD stage); the board, pins and crank knob are original.

**Board labels in the pictures (r7, fx2f):** every board picture draws the real debossed hole labels (45, 15, T30, T15) from the CAD (`mc_1.label_pos`, same stroke font and 4.4 mm cap height, unrotated), so their positions match the printed board exactly; a gear drawn over a label hides it, as on the board. Where a step needs the hole name at print size, a separate boxed tag sits outside the board edge with a leader to the real label (steps 2 and 5, picture 5c and Row 2).

**12-page comic booklet (cv2, 2026-10-27, HUMAN_DIRECTIVES 11):** the story is told in 20 comic panels (`content/MC-1/illustrations/make_comic.py`); the build figures are the CAD figures of `make_figs.py`. Judge D r8: the 15- and 30-gear direction arrows are drawn as white arrows with an Ink outline, ≥ 3 mm long at A4 in every board picture (measured on the PDF: 3.0–6.4 mm), and Build step 5 has a magnified round inset of the small gear's arrow pointing at triangle 15. Judge Q r8: the Build step-3 push arrow stands straight above the flag in the off-centre slot, head on the flag's top edge, never over the bore. Pia is never mirrored (comic symbols only; the old mirrored panels were removed).
