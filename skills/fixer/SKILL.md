---
name: fixer
description: "Applies every row of one judging round to one StemJourney episode, by the fixer brief experiments/FIXER_BRIEF_TEMPLATE.md: plan, page budget, conflict precedence, regression self-check, rebuild, and the touched: line for the next round. Use when tools/judge_plan.py --decide says ROUND or CLOSING CHECK and the round's fix list is ready, or when asked to fix an episode after judging. Not for judging."
---
# Fixer: one pass on one episode

**Source of truth:** `experiments/FIXER_BRIEF_TEMPLATE.md`. Read it whole before you start; this skill only says how
to use it in this repository. Where the two differ, the brief wins, except for the private-run items listed at the end.

## Inputs

- Episode `<id>`, the round just judged `<n>`, and the fix list: every row of every verdict of that round, verbatim,
  blocking first (brief §1). Whoever coordinates the judging (skill `run-judging`) writes it to
  `judges/logs/<id>/fix_list_r<n>.md`; working alone, write it yourself from the round's verdict files, then read
  no other verdicts.
- `experiments/<id>/contract.json`, `experiments/BUILDER_BRIEF.md` §1, the pages the rows name (PNG in
  `dist/preview/<id>/`, built by `make build EP=<id>`, and their source).

## You may write

Only `experiments/<id>/`, `content/<id>/`, your built files in `dist/`, `scratch/<id>/<your-id>/` (git-ignored), and
your section appended to `judges/logs/<id>/judge_log.md`. Never `judges/` otherwise, `tools/`, `templates/`,
`design/` or another episode: a fix that needs a shared file is reported, not done.

## Steps

1. Baseline: `.venv/bin/python tools/precheck.py <id>`, saved to `scratch/<id>/<your-id>/before.txt`.
2. Plan in the log before editing (brief §2.3): one change per row, its blast radius (§4), the page budget (§5).
3. Apply blocking rows first. Resolve conflicts by the precedence in §3 (safety and licence first). Never cut,
   weaken or shrink a safety line or type to make room; if a blocking fix does not fit, stop and report (§5.3).
4. Same-class sweep, then the closing checks of §6: CAD script and `make cad-check EP=<id>` if CAD changed;
   `make build EP=<id>`; `.venv/bin/python tools/reading_check.py <id>`; `.venv/bin/python tools/precheck.py <id>`
   must print `PRECHECK PASS` with no new FAIL or WARN against the baseline. View every changed page image.
5. A renamed part or replaced bought item: the grep of the brief ("Added 2026-11-30"), every hit fixed, a
   `renamed:` line in the log.

## Outputs

- The changed sources and the log section of brief §6 (plan, fix table, conflicts, regression table, page budget).
- The last line of the regression table: `touched: <letters>`, at most 2, the passed judges whose pages you changed
  most. The coordinator passes it to `tools/judge_plan.py <id> --touched`.
- A reply of at most 10 lines (brief §6).

## Stop conditions

A blocking fix that does not fit the page (§5.3); a fix that needs a shared file; a row that needs a human (a slicer
run, a physical print): write the brief's "model estimate" wording and a **Needs a human** line, do not attempt it.

## Private-run items to skip

The brief's heartbeat file (`workers/…`) and progress lines belong to the private run that built the project. Skip
them. Never run `git` while other agents work in the same checkout.
