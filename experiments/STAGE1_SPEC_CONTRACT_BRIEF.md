# Stage 1 brief: spec, premise and contract — adopted 2026-11-20 (generator-only)

Read `experiments/BUILDER_BRIEF.md` §0–§1 first. Page numbers here are for a **14-page booklet** (every episode except the nine in `PAGES_12_IDS`); the one source is `tools/booklet_format.py` (`$P tools/booklet_format.py <ID>` prints the plan). You write three files and nothing else:
`experiments/<ID>/spec.md`, `content/<ID>/premise.md`, `experiments/<ID>/contract.json`.
One pass, target 15–20 minutes of wall-clock.

## Read
- `experiments/selection.json` (your item), its triage line in `experiments/triage.jsonl`, its source candidate in `research/candidates.jsonl`
- `experiments/SPEC_TEMPLATE.md` 
- `design/GUIDANCE.md` §3, §4, §5, §7 and §7.3; `design/STORY_BIBLE.md` (cast, growth stage for this week, rituals); `design/JOURNEY.md` (this item's row, the items before and after); `design/BOOKLET_TEMPLATE.md`; `design/PAGE12_ROTATION.md` (your row); `HUMAN_DIRECTIVES.md` 9, 11, 12, 24
- `print/fit_coupon/print_notes.md`; the frozen interfaces you reuse (for gears and pins: the parameter block at the top of `experiments/MC-1/cad/mc_1.py`)
- `judges/JUDGES.md`: skim the 5-anchors of K, M, F, B, G and N only, to know what "reproducible", "accurate", "safe" and "minimal" mean here.

## Design decisions to make now (they cost rounds when made late)
1. **One concept, one variable.** Write the concept as one sentence, and the one thing the child changes.
2. **The answer.** Write the result of the experiment as one sentence. List the words, shapes and readings that would give it away (`answer.tokens`). Choose **neutral part names** for anything answer-bearing: a colour, a letter or a number, never a shape word that states the result. (BUILDER rule 2)
3. **The story need.** Write the hook problem so that only the child's result resolves it, and say which result on which page (`story_need`). If you can remove the experiment and the story still ends the same way, redesign the hook. (MC-2 r5, r10, r17 E)
4. **Three different guesses** for the three children, at least one wrong, each with a reason a child would give. **The reason is a surface feature, never the mechanism** (BUILDER rule 13): the child who is right must not explain why it works. List the phrases that would explain it in `answer.mechanism_tokens`, and give every guess a `regex`.
5. **The measurement procedure**, if the child measures: start reference, end reference, tool, who holds, who reads, what the child says or writes. The unit must be available in this booklet's kit (a printed scale on the part is best). List every number the adult is told to expect as a `measurements` entry; Stage 2A must compute it from the model. (MC-2 r1 K; MC-3 r1–r5 K, r9 K)
6. **Parts as few as the concept allows.** Every part must earn its step, its picture and its recovery rows; if an existing feature can do the job, leave the part out. Design for the light tier: ≤ 72 g and ≤ 3.6 h, planned at ≤ 65 g. Heavier is allowed when the experiment needs it to work, to stand steady or to be safe, and it is penalized, not forbidden (BUILDER "ladders, not walls": medium needs a `Shrink pass:` line in spec §8, heavy also a `Heavy print:` line). Never hold an episode for grams or hours; the wall is that every part fits the bed. (MC-1 flag: nine findings, then removed; MA-1 r8 A)
6a. **Measured page fit, before you finish** (LESSONS 47, 51; HUMAN_DIRECTIVES 24; the 12-page FL-4 v1 was 170, 117 and 28 mm short on three pages after all its text was written). Draft the real text of pages 2 and 3: who's who, part tiles, the Needed and Nice to have rows, and the whole Grown-up check with every `required_lines` entry of pages 2 and 3, every GUIDANCE §7.3 safety line and every `adult_prep` line. Draft the steps, the help rows and the Logbook of pages 7 to 10 too, with every safety line repeated where its step needs it.
   - **Instruction pages measured as printed** (LESSONS 66; FL-5 and MS-2 run 4: the 14-page plan was proved on a dummy, and both real drafts overflowed pages 8 and 9). The draft of pages 7 to 10 holds every repeated safety line in full where its step needs it (12a "Repeat, never point") and every card, picture or drawing a step needs, on the same page as that step or in view on the facing page. In `spec.md`, report the free height in mm of each measured page, and note that translations run 10 to 30 % longer than English, so a page with little free height is the first to overflow in an edition. The page ladder below decides the plan; this adds no new stop.
   - **Measure with `tools/page_skeleton.py`, never with a script of your own**, so every episode is measured the same way (`--help` says how to write the file). Write the pages in `scratch/<ID>/<worker-id>/skel.md` like `story.md`, with `[[box 182x24]]` for a picture 182 mm wide and 24 mm high, all text at 11 pt or more, and line height 1.35 or more. Then run `$P tools/page_skeleton.py scratch/<ID>/<worker-id>/skel.md --numbers 2,3,7,8,9,10 --out scratch/<ID>/<worker-id>/skel` and put its table in `spec.md`.
   - **The stop and the target:** every page of the decided plan really fits its 267 mm (`SKELETON OK`), with all required text at full type size. 10 % free (240.3 mm or less used) is a target: a miss is reported with its mm and stops nothing. Neither is ever met by dropping or weakening a safety line or by smaller type.
   - **How many pages: the page ladder decides, not you and not the human** (HUMAN_DIRECTIVES 25). Draft for 14 pages, measure with `--json > scratch/<ID>/<worker-id>/skel.json`, then run `$P tools/page_ladder.py <ID> --skel scratch/<ID>/<worker-id>/skel.json` and do what it prints:
     - `DECIDED: N pages`: lay the pages out for that plan (`$P tools/booklet_format.py <ID>`), measure again until `SKELETON OK`, and write the "Pages:" line it gives you in `spec.md`. If one page still does not fit in the decided plan after you moved blocks between pages, run `--up` once.
     - `TRIM`: one trim pass, and only one: drop optional blocks in priority order, shorten sentences that are not safety lines, merge two pictures. Never a safety line, the type size, the line height, a step the child needs, or what the child learns. Measure again and run the ladder with `--trimmed`; it then decides.
     - `SIMPLIFY`: one design round that makes the experiment smaller (fewer steps, variants or adult jobs), on your own judgement, then measure and run again. `HELD` (after that) is the only page stop; stages 2A and 2B do not start for a held episode.
7. **Household items**: for each, the allowed size range and whether it is Needed (the experiment fails without it) or Nice to have. Prefer "nothing needed from home". Always list under Nice to have: pencil (or say it), the A3 journey map, coloured pencils or markers, a pot to store the parts. (MS-1/MC-1/MC-3 r9 B; MC-3 r13 B)
   - **When the result depends on the item's shape or size** (LESSONS 57; MS-2 stage 1: the interaction reverses if a bottle's straight part starts at 90 mm): state in the spec the measured range of real items (what was measured, how many, where) or write "not measured"; run `model.py` at both edges of the range and report each verdict; and give the family a check they can do before the session that rules out the items that will not work (for example: hold the bottle against the printed scale; its straight part must reach the mark). Put the check in the Needed row and in the Grown-up check.
8. **Failure table**: at least four rows symptom → cause → recovery, including the designed productive failure, one row per fit variant, and no recovery that uses a tool outside the kit or a blade. (MC-2 r6 K; MS-1 r8 B, r15 F)
8a. **Who holds what** (LESSONS 53): for each step or recovery with a loaded or moving part, the contract says who takes the load off, when all hands stay away, and how many hands each person needs. No job needs more than two hands from one person; if it would, change the design or give the extra hand to a second person. Each goes in `contract.load_steps`, one entry per step or recovery.
8b. **The contract does not contradict itself** (LESSONS 94): no `glossary` ban names a word that a standard heading needs (for example "try": Try it, Try this too) or that a `required_lines` entry or a `fix_regex` uses. No recovery row asks for a file, sandpaper or a blade: the recovery is a variant, tape or a reprint.
9. **Safety table**: every part and home item with its smallest dimension class (≥ 30 mm / captive / adult-only), pinch or rotating points, liquids, and the three session lines (supervision, inspection, bin broken bits). Include reused parts from other booklets.
9a. **Safety rules come from GUIDANCE word for word** (LESSONS 65; FL-4 run 4: the prompt said nothing may press on the water, which failed an allowed open-water design). Every safety rule you apply is quoted word for word from `design/GUIDANCE.md` §7, with its section number. A stricter limit written in your prompt is the orchestrator's: label it "(orchestrator's limit, not GUIDANCE)" wherever you apply it in the spec. When the prompt and GUIDANCE §7 differ, GUIDANCE wins: apply GUIDANCE, and say in your reply which prompt line differed and what GUIDANCE says. This never loosens a GUIDANCE rule: a stricter orchestrator limit you can meet, you still meet and label.
   - **Pressure, load, new parts and clean-up** (LESSONS 54): the `required_lines` entry `stop_condition` (pages 2–3) names every part that holds pressure or load, including bought parts (syringe, tube, band). The entry `reprint_before_next` (pages 2–3) says "a new part is printed before the next session, never during it". If the episode uses water, the `adult_prep` entry `clean_up` names every container that held water. Write each regex so that it fails if its own sentence leaves a name out, with one lookahead per name: `(?i)stop if(?=[^.]*syringe)(?=[^.]*tube)`.
10. **The recall sentence** (one) that restates the earlier idea, and the Next Pull question towards the next Core station.
10a. **Glossary and set-ups** (BUILDER rule 16): for each idea the booklet names (the part of the shape that does the work, the thing measured, the unit), choose one child word and list the synonyms that are banned. For every number or fact the Story Return uses, name the page before the test where the reader first meets it (`story_need.setups`).
10b. **Adult prep list** (BUILDER rule 17): every action the adult takes outside the session, each with *when* (the days before, the day itself, or clean-up: the order the adult reads them in): one test per fit that has a variant, post-print clean-up, marking marks on single-colour prints, must-do / extra split, pause point, keep-the-parts line. Stage 2A adds what the print notes require. These become `adult_prep` entries and are required on pages 2–3, each next to its safety line.
10c. **Science statements** (BUILDER rule 18): write the two or three sentences the booklet will use to explain the mechanism, and a truth table sentence × variant. Stage 2A corrects them against the model; the script uses them verbatim.
   - **Check against the model's own outputs** (LESSONS 55): check every science statement, question and help row that says what moved, or how much, against what the model says: which fluid arrives where, not only the size of the number. Story sizes and heights that must line up are checked as numbers too. Each goes in `contract.model_checks`: the text, the model output (its name and value) and the result. A mismatch means the text or the design changes, never the check.
10d. **Expected-result model** (Task D, 2026-11-26; `design/GUIDANCE.md` §5.6): An episode whose result is a measured quantity ships `experiments/<id>/model.py` and its `experiments/<id>/expected.md` (`$P tools/expect.py <id>`). An effect rated "not visible" at the standard values must be redesigned before any CAD is drawn. With every assumption and reading error at its worst at the same time, an effect may be "not visible": report it in the spec, it is not a stop, as long as the simulated homes (`sensitivity_2x2`) show it "not visible" in under 5 % of homes and "clear" in at least two thirds (HUMAN_DIRECTIVES 25, judgement on Q-042). Write `model.py` from `tools/expect.py`'s docstring (measured response, inputs with units, every assumption with its source or "assumed, not measured", a child's measurement noise, the expected results); run `tools/expect.py`; every effect the booklet asks the child to see must be "clear", or "marginal" with the reason written in the spec. A two-factor episode also runs `factorial_2x2` and `sensitivity_2x2`. Say in the spec that the effect size is modelled, not bench-tested. Examples: MS-1, MC-1, MC-3.
    - **The planned failure is modelled too** (LESSONS 58; MS-2 stage 1: the ruled strip planned to fail nearly matched). Run the designed productive failure (decision 8) through `model.py` like the success: with the child's reading error and over every assumption range, and write its verdict in the spec. If the failure is only marginal, or the story pattern it carries (who is wrong and why) holds in only part of the range, redesign it, or demote it to supporting evidence the story does not rely on, before `premise.md` is written.
11. **Time**: prep + session + tidy ≤ the session cap for each band; write the sum. (MA-1 r2 K)
12. **Page plan**: for each page of the decided plan (14 unless the ladder said 12 or 16), the blocks it carries in reading order, each marked `required` or `optional` with a priority, following `design/BOOKLET_TEMPLATE.md`. Pages 2 and 3 are one text, in the order the adult does things: what you need; the jobs for the day before; the jobs for the day; safety while testing; clean-up; Ask, don't tell. **A safety line sits with the job it belongs to.** Pages 2 and 3 list their required lines by id (`"page": 2` or `3`; the pre-check reads both pages together, so a sentence may run on over the page break).
12a. **No back and forth** (HUMAN_DIRECTIVES 24; the human: "A second adult page continue from where it is everithing should flow very logically. no back and forth."). A reader reads pages 1 to 14 once, in order, and is never sent back to an earlier page: no "see page 2", no "check the list on page 3 again", no "as the Grown-up check says".
   - Whatever a step needs (a safety action, a drawing, a setting, the child's own guess or number) is on the same page, or in view on the facing page (pages 2–3, 4–5, 6–7, 8–9, 10–11 and 12–13 face each other), without a pointer. Prefer the same page: a family may print single-sided.
   - **Repeat, never point.** If a step needs a safety line from an earlier page, print the line again, in full, where the step is. No required safety sentence is cut, weakened, shortened or shrunk for this, and the first one stays on its page too.
   - Allowed: short pointers forward, such as "Essential: up to page 13" in the adult planning text. Write "up to page 13", not a range that starts at an earlier page. `precheck --only flow` (`tools/check_pointers.py`) fails every pointer to an earlier page in the text, the pictures and the PDF.
13. **Re-rate difficulty** (LESSONS 24; FL-1 r1 P, MA-2 r2 P): whenever this stage adds a pedagogical device, a fine-motor skill (wrapping tape, screwing a thread, holding a marker upright) or a new method (timing, the middle of three, weighing) that the selection record did not have, re-rate the difficulty against the comparable Optional items in `experiments/selection.json` and the skills thread in `design/JOURNEY.md`, write the new rating and its reason in spec §3, and report the change (old → new) in your reply. Stage 1 does not edit `stations.yaml`, `selection.json`, JOURNEY or INDEX; the orchestrator updates them the same day.
14. **Station numbers** (LESSONS 46): `contract.station` and `contract.next_station` come from `station_no()` in `tools/ids.py`, for this episode and the next Core station (after the last Core station, `next_station` is 0). Never use the week: FL-3 is station 9 but week 10. The map circle and the trail use the same two numbers; `precheck --only need` checks them in the contract, `story.md` and the PDF of Core episodes.

## `contract.json` (the schema `tools/precheck.py` reads)
```json
{
 "item": "<id>", "title": "", "station": 0, "next_station": 0, "panels": 20,
 "concept": "one sentence",
 "answer": {
   "statement": "the result in one sentence",
   "tokens": ["regex or word that would give it away", "..."],
   "symbols": ["file-name or symbol-id fragment of any picture that shows the answer"],
   "reveal_page": 11,
   "instruction_pages_may_show": "what pages 7-10 may show (the child finds the answer there by doing)"
 },
 "story_need": {"problem": "", "resolved_by": "", "resolution_page": 12, "resolution_regex": ""},
 "guesses": [{"who": "mira", "guess": "", "right": false, "page": 6}],
 "recall": {"sentence": "", "regex": ""},
 "parts": [
   {"id": "file stem", "name": "booklet name, 1-2 words", "qty": 1, "role": "frame|moving|pin|...",
    "answer_bearing": false, "small": false, "captive_in": null,
    "inspect_each_session": false, "reused_from": null}
 ],
 "variants": [{"id": "pin_l", "name": "L pin", "for": "too tight", "fix_regex": "L pin"}],
 "home": {"needed": [{"item": "", "qty": ""}], "nice": [{"item": "", "why": ""}]},
 "measurements": [{"id": "", "what": "", "unit": "mm", "tolerance": 1.0, "booklet_regex": "regex with one group capturing the number", "page": 2}],
 "failure_rows": [{"symptom": "", "recovery": "", "fix_regex": ""}],
 "required_lines": [{"id": "test_fit", "page": 2, "regex": "", "why": "judge N/K"}],
 "choice_sets": [["illustrations/guess-a.svg", "illustrations/guess-b.svg", "illustrations/guess-c.svg"]],
 "page_plan": {"2": {"required": ["whoswho", "bom", "needed", "nice", "grownup"], "optional": ["decoration note"]}, "3": {"required": ["safety_testing", "clean_up", "ask_dont_tell"], "optional": []}},
 "depends_on": [{"quantity": "name of a CAD parameter", "used_in": ["page 8 step 3", "fig step-3.svg"]}],
 "glossary": {"the chosen child word": ["banned synonym", "another"]},
 "adult_prep": [{"id": "test_fit_pin", "when": "right after printing", "regex": ""}],
 "science_statements": [{"id": "why_b", "text": "", "true_for": ["variant id"], "false_for": ["variant id"]}],
 "load_steps": [{"where": "page 8 step 3", "part": "", "load_off_by": "grown-up", "hands_away": "when all hands stay away", "hands": {"grown-up": 2, "child": 1}}],
 "model_checks": [{"where": "page 11 panel 14", "text": "", "model_output": "name = value and unit", "result": "ok"}]
}
```
Also required inside the keys above: `answer.mechanism_tokens` (list of regexes), `guesses[*].regex`, `story_need.setups` (`[{"id": "", "regex": "", "page": 5}]`).
Always include these `required_lines` (adapt the regex to your wording): `supervision`, `inspect`, `bin_broken`, `small_parts`, `printer_adult`, `test_fit`, `ask_dont_tell`, `needed_row` and `nice_row` (each p2 or p3), `guess_first` (p6), `if_it_doesnt_work` (p8, p9 or p10, wherever the family needs it), `show_someone` (p13), `mark_map` (p13), `recall` (the comic page that carries it).

## `premise.md`
Half a page on the episode template: header line (time, prep, materials), Hook, Explorer's Question (≤ 15 words, and it does not contain an answer token), Prediction Moment (the three guesses), Expected failure and retry, Story Return (uses the result), Stamp Moment, Next Pull. Every later stage keeps the booklet equal to this file; if the booklet must change a fact, the premise is changed in the same pass. (MC-2 r10 H)

## Self-check before you reply
- Remove the experiment in your head: does the story still resolve? Then fix the hook.
- Does the title, the Explorer's Question, any part name or any guess picture contain an answer token?
- Does every number in the spec have a unit?
- If the child measures something: do `model.py` and `expected.md` exist, and is no effect the booklet relies on rated "not visible"?
- Does `spec.md` have the `page_skeleton.py` table for pages 2, 3 and 7 to 10, and did `tools/page_ladder.py` decide the page count, and does every page of that plan fit 267 mm? Did you report each missed 10 % target with its mm? (LESSONS 47, 51; HUMAN_DIRECTIVES 24)
- Read the page plan from 1 to 14 as the family would: does anything send them back to an earlier page?
- Do the station numbers come from `tools/ids.py`, and are `load_steps`, `model_checks`, `stop_condition`, `reprint_before_next` and, with water, `clean_up` filled in wherever they apply? (LESSONS 46, 53 to 55)
- Does every household item sit in HOME_KIT under its exact name?
- Is the JSON valid (`$P -c "import json;json.load(open('experiments/<ID>/contract.json'))"`)?

Reply in ≤ 8 lines: concept, answer, story need, parts with planned grams, anything in the selection record you changed and why, and any difficulty re-rating (old → new, the device, skill or method that caused it).
