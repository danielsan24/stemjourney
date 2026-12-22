---
name: run-judging
description: "Runs the StemJourney judging procedure for one episode: which judges run in which round (tools/judge_plan.py), how to dispatch each judge independently, the fixer pass between rounds, the closing check, HELD, and the final make gate. Use when a booklet was built or changed and needs verdicts, when a pull request needs judging, or when asked to judge an episode with the panel. For one judge alone use its judge-* skill."
---
# Run judging for one episode

You are the coordinator of the judging of one episode `<id>`. You never judge and never fix yourself: you dispatch
judges, then one fixer, and read what the tools say. Rules come from `judges/JUDGES.md` ("Pass rule", "Rounds") and
`judges/pass_lines.yaml`; the gate is described in `docs/quality-gate.md`. Run every command from the repository root.

## Before round 1

1. `make build EP=<id>` (booklet and page images in `dist/`), then `make check EP=<id>` until the pre-check passes.
   Judges A, K and Q also need `make cad EP=<id>` and `make cad-check EP=<id>` (meshes and part previews).
2. For a pull request: `.venv/bin/python tools/gate.py check --base origin/main` prints the required judges of each
   changed booklet. An episode judged from scratch gets the full panel in round 1.

## Each round

1. `make judge-plan EP=<id>` prints `<id> round <n>`, a `run:` line, a `carry:` line and why.
   Dispatch exactly the letters on the `run:` line, never a judge from memory or habit.
2. After a fixer pass, give the fixer's `touched:` letters (at most 2) and write the carried verdicts:
   `.venv/bin/python tools/judge_plan.py <id> --touched D,Q --write`. It creates `judges/verdicts/<id>/round-<n>/`
   and copies the verdict of every judge that does not run, with `carried_from_round` set.
3. Dispatch each judge on the `run:` line with its skill (`judge-a-printability` … `judge-r-accessibility-and-inclusion`),
   giving it only `<id>` and `<n>`:
   - **With sub-agents** (a harness that starts a separate agent with its own context): one sub-agent per judge, all of
     a round in parallel. Give it the skill and the two values; nothing else: no other verdict, no fixer log, no
     summary of earlier rounds, no opinion of yours.
   - **Without sub-agents:** run one judge per fresh session or cleared context, one after the other. Never judge two
     letters in one context, and never carry text from one judge's session into the next.
4. Wait for **every** dispatched verdict of the round before anything else. A judge that writes no verdict is
   dispatched once more; a second miss is "not run", never a pass.
5. Check each verdict has its `judged_hash` from `tools/gate.py hash <id>` (the judge records it; you never fill it in),
   and that F, D, Q and R list every page image in `pages_viewed` (the gate reports MALFORMED otherwise).
   Never write or change a score, a row or a hash yourself.
6. `.venv/bin/python tools/judge_plan.py <id> --decide` says what happens next:
   - `PASSED` or `PASSED WITH ROWS`: done; go to "Finish".
   - `ROUND`: send the fixer (skill `fixer`) with every row of the round, then start the next round.
   - `CLOSING CHECK`: one fixer pass on the rows of the judges at 3, then F and L run again
     (`tools/judge_plan.py <id> --write` writes the carried verdicts), then one closing checker (skill `closing-check`),
     who writes `judges/verdicts/<id>/round-<n>/closing.json`.
   - `HELD`: the round cap is reached without a pass. Stop; the episode is not shipped and its open rows go to
     `release/GAPS.md`.
   Caps: 3 rounds (4 for the nine booklets listed in `legacy_all_at_4` of `judges/pass_lines.yaml`).

## Finish

1. If any judged file changed after a verdict, that verdict is STALE: judge again on the final files. For a **new
   episode** the gate needs all 15 verdicts on the final files, so a carried score is not enough: run the `run:` judges of
   `judge_plan.py` first; when they pass, run the `carry:` judges too, in the same round folder, before you change anything.
2. Commit the verdict files with the change; `make gate` must print `GATE: PASS` and `make ci` must pass
   (`docs/quality-gate.md`).

## A localized edition

Use the `judge-l10n-delta` skill: it says which letters run and where the verdicts go. Dispatch one letter per
sub-agent or fresh context exactly as above; at most 5 rounds; no closing check; then `make gate`.

## Not here

The private run's orchestration (heartbeat files, progress logs, trace records with `tools/trace.py`) is not needed to
judge a contribution.
