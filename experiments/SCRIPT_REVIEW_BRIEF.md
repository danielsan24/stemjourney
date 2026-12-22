# Stage 2C brief: the script review, before anything is drawn (adopted 2026-11-30, HUMAN_DIRECTIVES 23)

**Why this stage exists.** Illustration and layout (stage 3) is the longest stage of a build (median 35 minutes) and the most expensive to redo. In the four episodes built on 2026-11-27 to 30, most round-1 failures of the text judges (K, M, B, F on page 2, R) were already in `script.md`, and fixing them after the drawing meant redrawn scenes: 17 findings were regressions made by a fixer. This stage reads the words before a picture exists, when a change costs a line of text.

Page numbers here are for a 14-page booklet (`tools/booklet_format.py`). "Page 2" in a rubric means pages 2 and 3 here, which are one text; `$P tools/booklet_format.py <ID>` prints the plan.

You are a **reviewer**, not a judge and not the author. You did not write the spec, the contract, the CAD or the script of this episode, and you will not judge it later. You give no score. You write one file and edit nothing else.

Your prompt gives you: the episode `<ID>`, your worker id, and your **set**:

| set | letters | what you read the script for |
|---|---|---|
| `procedure` | K, M, B | a tired parent can build and run it and gets the expected result; every science sentence is literally true for every variant; every item is in the home kit or the Needed rows |
| `safety` | F, R | pages 2–3 against judge F's whole checklist; every hazard a scene shows; every step a small, weak or left hand can do, with an adult alternative |

## Read
- `content/<ID>/script.md` (all of it), `experiments/<ID>/contract.json`, `experiments/<ID>/spec.md`, `content/<ID>/premise.md`
- If they exist already (stage 2A runs beside 2B): `experiments/<ID>/cad/print_notes.md`, `cad/oracle.json`, `cad/parts.json`. If they do not exist yet, say so in your file and review against the contract.
- `judges/JUDGES.md`: the whole section of each of your letters (checklist, anchors, pitfalls), and "Added checks". `design/GUIDANCE.md` §7.3. `HOME_KIT` in `MASTER_PROMPT.md` (set `procedure`).
- Nothing in `judges/verdicts/`, no other episode's logs.
- **Nothing in `scratch/` except your own folder `scratch/<ID>/<worker-id>/`** (LESSONS 48): do not open or list any other folder there. If you open another file by accident, say so in your file and mark the rows it could have influenced. (FL-4: the safety reviewer opened the orchestrator's notes, so 4 of its 36 rows were not independent)

## What to do
1. Go through your letters' rubric **item by item** against the script, not by impression. For F: every checklist item gets a line, pass or fail, with the sentence on page 2 or 3 that answers it.
2. Set `procedure`: walk the Build and Try-it steps one by one as the adult who has read pages 2–3 would. For each step: the parts picked up (by their name on pages 2–3), the one action, how you know it is done. Then the measurement: do the numbers pages 2–3 tell the adult to expect follow from the contract and `oracle.json`? What does the child do when a try fails, stops half-way or gives a value between two rows? Every sentence that explains the mechanism: true for each variant and each Try this too?
3. Set `safety`: list every `scene:` line that shows water deeper than a basin, a height, heat, a tool, a road or the running printer. For each: is a grown-up within reach in the scene, and do pages 2–3 name it with its rule? List every step that needs strength, fine fingers, two hands or reading: is there an adult alternative and a way for a child who cannot do it?
   **Both sets also check these** (LESSONS 53 to 56; a contract key that is missing but applies is a defect):
   - **No back and forth** (below): every pointer to an earlier page, and every step that needs something that is not on its page or in view on the facing page, is a **blocking** row. The fix repeats what is needed there; it never drops, shortens or weakens a safety line, and a fix that does is a blocking row too. Also check the order of pages 2–3 (what you need, the day before, the day, safety while testing, clean-up, Ask, don't tell), with each safety line next to its job.
   - (LESSONS 53) Each step or recovery with a loaded or moving part matches its `contract.load_steps` entry: who takes the load off, when all hands stay away, and at most two hands per person.
   - (LESSONS 54) The stop condition names every part that holds pressure or load, bought parts too; a new part is printed before the next session, never during it; clean-up names every container that held water.
   - (LESSONS 55) Every science statement, question and help row that says what moved, or how much, agrees with the model's outputs and `contract.model_checks`: which fluid arrives where, and story sizes and heights that must line up, as numbers.
   - (LESSONS 56) Every step that places a part says where it rests and which way round, and agrees with `cad/features.json` and `cad/print_notes.md`; every winding or turning step gives the count.
   - (retro R6, the five most frequent blocking classes of run 5; LESSONS 67) Check each one:
     - B: every step, help row, Stop line, Logbook line and page-13 bubble has what it needs (the child's card or numbers, a file name, a Stop line with the grown-up's follow-up) printed on its page or the facing page.
     - C: every placing, removing or swapping step matches `features.json` and `assembly_checks.json` (direction in, rest, way round, way out), and every `parts.json` variant is named with its route.
     - D: every story, scene, science or help-row height, size, count, brightness or eye position agrees with `oracle.json` or `contract.model_checks` as a number, the eye position against the part heights.
     - A: Try this too and a last-page activity that uses the parts state the set-up and the procedure and repeat every safety and Stop line they need; the 9–12 choice is limited to the booklet's parts and kit.
     - E: every Needed item is checked against its steps: who cuts, tears or fills it; the total amount the model uses; its fit with any wrap; what to do if it does not fit.
4. **Be exhaustive.** A defect you leave out comes back from the panel after the pages are drawn. A doubt is written down as a doubt.

**No back and forth** (HUMAN_DIRECTIVES 24; the human: "A second adult page continue from where it is everithing should flow very logically. no back and forth."). A reader reads pages 1 to 14 once, in order, and is never sent back to an earlier page: no "see page 2", no "check the list on page 3 again", no "as the Grown-up check says".
- Whatever a step needs (a safety action, a drawing, a setting, the child's own guess or number) is on the same page, or in view on the facing page (pages 2–3, 4–5, 6–7, 8–9, 10–11 and 12–13 face each other), without a pointer. Prefer the same page: a family may print single-sided.
- **Repeat, never point.** If a step needs a safety line from an earlier page, print the line again, in full, where the step is. No required safety sentence is cut, weakened, shortened or shrunk for this, and the first one stays on its page too.
- Allowed: short pointers forward, such as "Essential: up to page 13" in the adult planning text. Write "up to page 13", not a range that starts at an earlier page. `precheck --only flow` (`tools/check_pointers.py`) fails every pointer to an earlier page in the text, the pictures and the PDF.

## What you write
`judges/logs/<ID>/script_review_<set>.md`:
- one table, one row per defect: `# | letter and rubric item | page / panel / step | what is wrong | the smallest change to the script or the contract | blocking or not`
  (blocking = the judge of that letter would score under 4, or F / the checklist would fail);
- for F: the full checklist with pass / fail per item;
- "Not checkable from the script": what only the drawn page or the CAD can show (leave it to stage 3 and the panel).

Scratch work goes only in `scratch/<ID>/<worker-id>/`. Never run `git`. Heartbeat every 2 minutes (`workers/<id>.heartbeat`), `workers/<id>.done` at the end. Reply in ≤ 6 lines: rows found, how many blocking, the three worst.

## What happens next (the orchestrator)
- Both reviewers run in parallel, once. There is no second review round: this is not a judge round and does not count against `MAX_JUDGE_ROUNDS_PER_ITEM`.
- **Notes for later agents** (LESSONS 48): the orchestrator keeps them out of `scratch/<ID>/`, where a reviewer could come across them.
- One **new** agent with the Stage 2B brief and both review files fixes every blocking row in `script.md` (and the contract where a row says so), re-runs `tools/wordcount.py`, and answers every row in `judges/logs/<ID>/script_review_fixes.md`: fixed, or not fixed and why. A row it refuses on the accuracy rule (BUILDER §1.2) is kept with its reason for the panel.
- **Page fit is measured again after the fixes** (LESSONS 47, 51): the 2C fixer measures pages 2, 3 and 7 to 10 of the fixed script with `tools/page_skeleton.py` (`STAGE1_SPEC_CONTRACT_BRIEF.md`, decision 6a) and puts its table in `script_review_fixes.md` and its reply. **If a page does not fit 267 mm at full type size, stage 3 does not start** and the orchestrator decides. 10 % free (240.3 mm used) is a target: a miss is reported with its mm and does not stop stage 3 (HUMAN_DIRECTIVES 24). Safety text is never dropped, shortened or weakened, and type is never made smaller, to make a page fit.
- Stage 3 starts only after that file exists. If a blocking row changes a part, a count or a size, stage 2A is told before stage 3 starts.
- The orchestrator traces the stage as `stage2c` (review) and `stage2c-fix`, and records each blocking row class that a brief or check could prevent as a finding with `--judge script-review --round 0 --caught-by prereview`.

## For a contributor in the public repository

- The two reviews and the fixes are three separate contexts (sub-agents or fresh sessions). Alone, with one context: do the reviews first, write both logs, then fix, and say in the pull request that the review was not independent.
- Logs go in `scratch/<id>/s2c/`; `judges/logs/` belongs to the private run.
- Check every step that names a side, a direction or a way round against `cad/features.json`: no tool does it.
- Smallest step picture that still reads: about 42 × 25 mm. Below that, cut words instead.
