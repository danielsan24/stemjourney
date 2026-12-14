# Closing check brief (HUMAN_DIRECTIVES 26, from 2026-12-05)

**Why.** In build run 5 every episode ran all 15 judges in every round: 3 to 4 rounds, 45 to 60 judge runs per episode. The judges that had passed gave the same score again, and the last round usually moved two to four judges from 3 to 4 on rows that were already written down. This check replaces that last round. It is used only when `tools/judge_plan.py <ID> --decide` prints CLOSING CHECK.

You are the **closing checker**: not a judge, not the fixer. You did not build, fix or judge this episode. You give no score. You write one file and edit nothing else.

## Read
- `judges/logs/<ID>/fix_list_r<N>.md` and the fixer's reply file for the last pass (the orchestrator names both), with its regression table.
- The verdict files of the judges at 3 in the last round (`judges/verdicts/<ID>/round-<N>/<letter>.json`): their blocking rows only.
- The booklet as it is now: `dist/preview/<ID>/` page images and `content/<ID>/script.md`; `experiments/<ID>/spec.md`, `contract.json`, `cad/print_notes.md` where a row names them.
- `judges/JUDGES.md`: only the checklist of a letter when you need it to decide a row.

## Do
1. **Every blocking row of the judges at 3:** look at the page or file it names. Write `closed`, `closed in part` or `open`, with the sentence or picture detail that shows it. A row the fixer refused on the accuracy rule is `kept, reason: ...` and does not count as open if the reason is true.
2. **Every page the fixer changed** (its regression table): read the whole page once. Any required safety line missing, shortened or moved away from its step; any number that no longer agrees with the spec, the contract or another page; any picture that no longer matches its text; any pointer to an earlier page. Each is a row, `regression`.
3. Run `P=.venv/bin/python; $P tools/precheck.py <ID>` and copy its last line.
   If the fixer renamed a part (its `renamed:` line, or a new part name in its table), run `grep -rniw "<old word>" experiments/<ID>/ content/<ID>/` (the plural too). Each hit that still names the part, above all in `spec.md`, `contract.json`, `cad/print_notes.md`, `parts.json` or `premise.md`, is a `regression` row (LESSONS 84). The same holds for a replaced bought item (a top-up or home-kit item swapped for another, e.g. a tube size): grep the old item and its old size; a hit in `premise.md` or `script.md` is a `regression` row too (LESSONS 89).
4. Do not look for new defects on pages nobody changed. A safety defect you happen to see anywhere is written down all the same, as `safety`.

## Write
`judges/logs/<ID>/closing_check.md`: one table `# | judge and row | page | closed / in part / open / regression / safety | evidence`, then one line:
- `CLOSING CHECK: PASS` when no row is `open`, `regression` or `safety`, at most two rows are `closed in part`, and the precheck line is PRECHECK PASS;
- otherwise `CLOSING CHECK: FAIL` and the rows that fail it.

Scratch work only in `scratch/<ID>/<worker-id>/`. Never run `git`. Reply in at most 4 lines.

## What the orchestrator does with it
- PASS, with F and L at 5 in the same pass: the episode is **passed**. `status.json` gets `"closed_by": "closing check"`; the rows `closed in part` and the judges still at 3 go to `release/GAPS.md` as that episode's notes.
- FAIL: one more fixer pass on the failing rows only and one new closing checker. A second FAIL: HELD, rows to `release/GAPS.md`, next episode.
