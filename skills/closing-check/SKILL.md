---
name: closing-check
description: "Confirms, row by row, that the last fixer pass closed every blocking row of the StemJourney judges still at 3, and writes the closing check (experiments/CLOSING_CHECK_BRIEF.md) plus the closing.json the gate reads. Use only when tools/judge_plan.py <id> --decide prints CLOSING CHECK and the closing fixer pass and the F and L re-run are done. Gives no score; not a judge, not a fixer."
---
# Closing check

**Source of truth:** `experiments/CLOSING_CHECK_BRIEF.md`. Read it whole; follow its Read, Do and Write sections.
You did not build, fix or judge this episode. You give no score and edit nothing but your two output files.

## Inputs (from the brief)

- `judges/logs/<id>/fix_list_r<n>.md` (written by the coordinator) and the fixer's log section (written by the fixer) for the last pass in `judges/logs/<id>/judge_log.md`,
  with its regression table.
- The blocking rows only of the judges at 3, as the judges wrote them in the last round: `judges/verdicts/<id>/round-<n>/<letter>.json`.
- The booklet as it is now: page images `dist/preview/<id>/page-*.png` (built by `make build EP=<id>`; view each one
  as an image), `content/<id>/script.md`, and `experiments/<id>/spec.md`, `contract.json`, `cad/print_notes.md`
  where a row names them.
- `judges/JUDGES.md`: only the checklist of a letter when a row needs it.

## Steps

1. Every blocking row: `closed`, `closed in part`, `open` or `kept, reason: …`, with the detail that shows it.
2. Every page the fixer changed: read the whole page once; a lost or moved safety line, a number that disagrees, a
   picture that no longer matches, a pointer to an earlier page is a `regression` row. A safety defect seen anywhere
   is a `safety` row.
3. `.venv/bin/python tools/precheck.py <id>`: copy its last line. Run the brief's grep for a renamed part or item.
4. Record the hash: `.venv/bin/python tools/gate.py hash <id>`.

## Outputs

- `judges/logs/<id>/closing_check.md` (you write it): the table, then `CLOSING CHECK: PASS` or `CLOSING CHECK: FAIL` by the brief's rule.
- `judges/verdicts/<id>/round-<n>/closing.json` (the form `make gate` reads, `docs/quality-gate.md`):
  `{"judge": "closing", "item": "<id>", "round": <n>, "result": "PASS", "judged_hash": "<hash from step 4>", "rows": [...]}`,
  `result` exactly as the last line of your table, `rows` one entry per table row.
- A reply of at most 4 lines.

## Stop conditions

Any `open`, `regression` or `safety` row, more than two `closed in part`, or a precheck line that is not
`PRECHECK PASS`: the result is FAIL. The coordinator then sends one more fixer pass and a new closing checker; a
second FAIL makes the episode HELD. Never run `git` while others work in the checkout.
