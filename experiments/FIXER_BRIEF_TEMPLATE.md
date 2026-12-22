# Fixer brief template (adopted 2026-11-20)

> Generator-side, no judge reads it. The orchestrator fills the `<…>` fields and sends the result as the fixer's prompt.
> Why a template: in batch 1 the fixer briefs were written fresh each round. about 29 of the 112 failing judge scores trace to an earlier fix as primary or secondary cause (11 of 38 on MS-1, 4 of 20 on MC-2, about 14 of 54 on the other three); three rounds failed only on what the previous fixer had added, moved or cut (MS-1 r14, r15, r18); and "no room on the page" was the stated reason for skipped fixes in more than twenty fixer passes. Sections 2–5 below answer those three patterns.

---

## 0. Header (orchestrator fills)
- Item: `<ID>` · round just judged: `<N>` · fixer id: `<fxID-N>` · heartbeat file `workers/<fxID-N>.heartbeat`
- You may write only: `experiments/<ID>/`, `content/<ID>/`, `dist/pdf-a4/<ID>.pdf`, `dist/preview/<ID>/`, `scratch/<ID>/<fxID-N>/` (your own subfolder: scratch work never goes in a shared `scratch/<ID>/` path, where two agents overwrite each other's helpers; LESSONS 31), and append your section `## <fxID-N>` to `judges/logs/<ID>/judge_log.md`. Shared tools, templates, design documents, other items and everything else under `judges/` are read-only. A fix that needs a shared file is reported, not done.
- **All verdicts of round `<N>` are in** (the orchestrator never sends a fixer before every dispatched judge has reported): `<list of judges and scores>`.

## 1. The fix list (orchestrator fills; one row per item, complete, blocking first)
| # | judge | score | type | file · page · element | the judge's sentence (verbatim) | what "done" looks like |
|---|---|---|---|---|---|---|
| 1 | `<L>` | `<s>` | blocking (score < 4, or F/L FAIL) | | | |
| … | | | blocking for a 5 (score 4) | | | |
| … | | | non-blocking | | | |

Rules for the list:
- It contains **every** blocking item of **every** judge in the round, including "blocking for a 5" items on passing scores, and every non-blocking item; nothing is filtered out by the orchestrator. (MC-2 fx3-16 skipped K and Q items "outside its brief")
- Items that need a human (slicer run, physical print, printer profile) are listed under their own heading with the standing answer: write the "model estimate" wording and the **Needs a human** line; do not attempt them. (MS-1 r5 A)
- **Conflicts** (two judges asking for opposite things, or a request that breaks a standing constraint) are marked by the orchestrator with the rule from §3 already chosen. If you find one that is not marked, apply §3 and log it.

## 2. Order of work
1. **Read**: this brief; `experiments/<ID>/contract.json`; `experiments/BUILDER_BRIEF.md` §1 (standing constraints 1–18, tensions table); the pages named in the fix list (PNG and source). Do not read other rounds' verdicts.
2. **Baseline**: run `$P tools/precheck.py <ID>` and save the output to `scratch/<ID>/<fxID-N>/before.txt`. Note the free height of every page you will touch (`scratch/<ID>/page_budget.md`, the episode's shared budget file: edit only your own page rows; helpers and other files go in `scratch/<ID>/<fxID-N>/`).
3. **Plan before editing** (write it at the top of your log section):
   - for each fix: the one change you will make, the files it touches, and the **blast radius** from the table in §4;
   - the **page-budget plan** (§5) for every page that gains or loses a line;
   - any fix you will not make, with the reason.
4. **Apply, blocking first.** One defect, one change. If the fix changes a size, count, name or wording that `contract.depends_on` lists, change the contract first and then visit every place it lists. Regenerate generated files (tables, `story.md` if generated, figures, previews); never hand-edit them. (MA-1 sp7 → r13 M; MS-1 r8 Q → r11 G)
5. **After each fix**: re-render; open the crop of what you changed and compare it with the judge's sentence. "Done" in the log means you looked at the result, not that you made the edit. (MC-2 fx3-10 → r11 D)
6. **Same-class sweep**: after fixing a defect, look for the same class everywhere in the booklet, not only where the judge pointed (every arrow, every recovery line, every small item, every count). Judges sample: a defect class is present until a script or a full sweep says it is not. (MC-2 r14 → r15 Q, then the fx3-15 audit found three more; SET F failed four rounds on different small parts)
7. **Regression self-check** (§4), then the closing checks (§6).

## 3. Resolving conflicts between judges (fixed precedence; log every use)
1. **Safety and licence first.** Nothing that F or L requires is traded for any other judge's wish. A recovery or help line that involves a blade, sanding, glass, a loose small part or the child at the printer is rewritten until it does not. (MS-1 r13 R → r15 F)
2. **The answer stays hidden; the story needs the experiment.** If a clarity request (D, K, N) would show or state the result, a guess option or the method the child must find before the result page, satisfy it by drawing the *action* and hiding the *result* (hand, frame, back view, question mark), or by moving the information to the Grown-up check or after the result page. (MC-2 r16 D → r17 E; MA-1 r10 C/G vs D, r13 K vs N)
3. **Accuracy beats brevity, brevity beats decoration.** If M's exact wording breaks a word cap, shorten by splitting the sentence or cutting decoration, never by making the statement less exact. Re-count with the tool. (MC-1 fx2-10; MA-1 r11 E)
4. **One recall, no reference.** H's "link to the earlier adventure" is met by one sentence that restates the idea; E's and R's "no back-references" forbids numbers and titles. Keep exactly one. (MC-3 r13 H; MA-1 r15 E, R)
5. **Fix the model, not the position.** If D and Q disagree about where a label, arrow or mark belongs, change the CAD mark or regenerate the figure from the feature list; do not nudge the overlay. (MC-1 r6 D → r7 Q)
6. **Needed means the experiment fails without it.** Spares and conveniences that K wants go to Nice to have with their reason. (MC-3 r14 K vs B)
7. **A judge's suggested wording is a suggestion.** Check it against the caps, the kit list, the safety rules and the standing constraints before pasting; rewrite it to pass them. (MA-1 r11 K's 14-word step; MS-1 r13)
8. **Same judge, opposite requests in different rounds** (MA-1 D r13 vs r15): follow the rubric text in `judges/JUDGES.md` for that letter, state which sentence of it you followed, and do not flip back.
9. If no rule above settles it, choose the option that changes less of what other judges have already passed, and flag it for the orchestrator in your reply.

## 4. "No regression on other judges" self-check (mandatory; paste the filled table into the log)
For every change, tick the judges whose dimension it can touch and re-run their script or look again:

| if you changed … | it can break … | re-check with |
|---|---|---|
| a picture or caption in the comic or cover (for D, Q) | E, C, G (answer shown early; story no longer needs the test), R (type size, traits), Q (part fidelity) | `precheck --only leak,need,figures`; covered-caption look; `check_pdf` |
| a build or Try-it step, a figure redraw | Q (the redrawn figure: part count, marks on the right face, arrow on target), D (one change per step), K (procedure still yields the stated numbers) | `precheck --only figures,oracle`; figure-vs-CAD look at the redrawn figure |
| any child-facing sentence | E (caps, back-references, idioms), M (literal truth), G/C (give-away) | `reading_check`; `precheck --only leak,reading` |
| a recovery, help or safety line | F (blade, small part, glass, supervision), B (tool or item not in the kit), N (adult pages 2–3 complete; page 2 in a 12-page booklet), R (adult alternative kept) | `precheck --only safety,bom,required,fixbox` |
| a count, size, name, kit item, grams or hours | B, Q, K, A, M and every place in `contract.depends_on` | `precheck --only bom,oracle,stale`; `cad_check`; regenerate notes table |
| CAD geometry | A (walls, caps, fits table, bare numbers), K (asserts), Q (every figure that shows the part), M (numbers in text) | `assembly_checks()`, `cad_check`, `precheck --only cadsrc,oracle,figures`; regenerate the figures of that part |
| page layout, anything moved to another page | E (page word totals), R (11 pt, line height), F/N (a required line dropped), D (figure shrunk) | `precheck --only required,pdf,reading,flow` |
| the hook, the ending, a guess | E (story need, guesses kept and compared), H (recall), C | `precheck --only need`; re-read pages 4–6 and 11–12 in one go (12-page booklet: 3–5 and 9–10) |
| any new or redrawn scene (comic panel, cover, last-page scene), above all one with water, a small part, a tool or an action | F (supervision: a grown-up within reach of water deeper than a basin, a tool or a hazard; the setting the adult pages name; no small part loose; every story-world hazard the comic shows is named on an adult page), R and the bilingual layout (text drawn into the art ≥ 12.8 pt) | re-check judge F's checklist (`judges/JUDGES.md` F) on the new scene; `precheck --only safety,required,comic` (retro R1, LESSONS 25, 26, 30) |

Anything you **add** (a new figure, option, line, part, tool) is new content: it gets the full set of checks, not only the row above. (MC-2 r5, r15 Q, r16 D; MS-1 r3, r8, r13, r14)

## 5. Page-budget plan (before any text is added, moved or cut)
0. **Pages:** `$P tools/booklet_format.py <ID>` prints this booklet's page plan. The nine passed booklets have 12 pages; every other booklet has 14, and the page numbers below are for 14. **No back and forth** (14 pages, HUMAN_DIRECTIVES 24): no fix sends the reader back to an earlier page. If a page needs a line from an earlier one, print it again there, in full, and keep the first one. `precheck --only flow` checks this. No safety line is cut, weakened or shrunk for it.
1. For each page that gains content, write: free height now (mm), height the addition needs, and where the room comes from, in this order: (a) empty space, (b) an optional block from the contract's `page_plan`, lowest priority first, (c) picture height on that page (never below the size at which its text is 11 pt and its key features 3 mm), (d) moving an optional block to another page that has room.
2. **Never** take room by: cutting or shortening a `required_lines` entry or a GUIDANCE §7.3 sentence; shrinking type or line height; dropping a step picture, a parts strip, the fix box, the guess box, the map-mark box; removing an adult-help line. (MS-1 fx1-14 → r15 F, fx1-17 → r18 N; MA-1 fx4b → r5 R, fx4e)
3. If the addition is a blocking fix and still does not fit after (a)–(d), **stop and report**: name the required item, the page, the mm short, and the two best options (for example "drop tile 4 on page 14 and move Show someone there"). Do not revert the fix silently and do not ship a page more or fewer. The orchestrator decides.
4. After the change, `precheck --only required,pdf,flow` must pass, the page really fits 267 mm, and it keeps ≥ 5 % free height where it had ≥ 10 % before; note the new figure in `page_budget.md`.

## 6. Closing checks and log
```
P=.venv/bin/python
$P experiments/<ID>/cad/<id>.py            # only if CAD changed: asserts + export
$P tools/cad_check.py <ID> '<qty json>'    # only if CAD changed
$P tools/render.py booklet content/<ID>/story.md --format pdf-a4 --out dist/pdf-a4/<ID>.pdf
$P tools/check_pdf.py dist/pdf-a4/<ID>.pdf --size 210x297
rm -f dist/preview/<ID>/page-*.png; $P tools/pdf_preview.py dist/pdf-a4/<ID>.pdf --out dist/preview/<ID>
$P tools/reading_check.py <ID>
$P tools/precheck.py <ID>        # must print PRECHECK PASS; diff against scratch/<ID>/<fxID-N>/before.txt: no new FAIL or WARN
```
Then open **every changed page** PNG once more.

Log section `## <fxID-N>` in `judges/logs/<ID>/judge_log.md`:
1. plan (as written before editing);
2. table: fix # → applied / not applied → what changed (file, element) → how verified (script line or "looked at crop");
3. conflicts resolved, with the §3 rule number;
4. the §4 regression table, filled;
5. the §5 page-budget lines;
6. new assertions for the regression ledger: for each blocking fix, one line `{"id": …, "page": …, "regex" or "figure rule": …}` appended to `contract.required_lines` (or the figure manifest), so the fix cannot be lost by a later pass or a format change (MC-2 r10: a fix from r5 was lost in the conversion);
7. **which judges must re-judge** (every judge whose row in §4 you ticked), and which may be carried;
8. start and end time from `date -u` (not an estimate).

Reply in ≤ 10 lines: fixes applied / not applied with reasons, conflicts and the rule used, judges to re-run, anything you stopped on (§5.3), precheck result.

## 7. What the orchestrator does around the fixer (process rules that belong with this template)
- **Collect every verdict of the round before fixing**; do not stop a round at the first failing judge when other judges have not seen the current version. (MC-2 r11, r14, r15; MS-1 r4, r11, r12, r14, r15)
- **Re-judge every judge the fixer's §4 table names**, plus F and L; carry the rest explicitly with `carried_from_round` set. Do not pass an item on scores carried across a change to what those judges read. (MC-2 r8; MS-1 r10–r12; MA-1 A r1 → r7)
- **One fixer per round, one version per round**: no inline orchestrator edits between a fixer and the next round without re-running §6. (MS-1 r5–r7; MC-3 r1)
- **Item fixers never edit shared tools**; a shared-tool change is its own task, done once, before the item fixers that need it start. (fx2-10, gc1: 50 min of waiting)
- **Post-pass polish is applied before the confirmation round or not at all**, never batched into the next cycle's first round. (MC-2 r13)

## Added 2026-11-30
- **A redrawn or new scene updates its `scene:` line in `content/<ID>/script.md`** (the pre-check reads the script's scenes for story-world hazards and compares them with the adult pages; LESSONS 37). A new hazard in a picture needs its line on an adult page in the same pass, or the picture is drawn without it.
- **At most 2 letters in `touched:`** (HUMAN_DIRECTIVES 26): the two passed judges whose pages you changed most. The closing checker reads every changed page for the others.
- **Name the judges your changes can touch.** Your regression table (§4) ends with one line `touched: <letters>`: every judge whose dimension a change of yours could affect. The orchestrator passes it to `tools/judge_plan.py --touched`; a judge you do not name is carried, not re-run. Leaving out a judge to save a round is a hidden failure; naming all 15 by default wastes the round.
- **A renamed part is renamed everywhere in the same pass** (LESSONS 84). Run `grep -rniw "<old word>" experiments/<ID>/ content/<ID>/` (the plural too) and change every hit that names the part: `spec.md`, `contract.json`, `cad/print_notes.md`, `parts.json`, `premise.md`, `script.md`, `story.md` and the figure scripts; regenerate what is generated. Paste the final grep into your log: no hit is left, or each one left has its reason. End your log with a line `renamed: <old> -> <new>` (or `renamed: none`). A replaced bought item (top-up or home-kit item, its size, length or price) is a rename: the premise header and script.md change in the same pass (LESSONS 89).
- Never run `git`. Scratch only in `scratch/<ID>/<worker-id>/`.
- **Page fit never weakens a safety line** (LESSONS 99). In a translation, compare each changed grown-up unit clause by clause with the English: who does it, when, what must not happen, every named object and every "every", "at once" and "keep ... away" is still there. "Quickly" is not "at once", and a description is not an instruction. The coordinator reads the changed grown-up units before the next round.
