---
name: wording-fix
description: "Makes a small change to a passed StemJourney booklet (a word, a sentence, a label, a number) and takes it through rebuild, the judges the gate requires, and make gate. Use when a contributor or an issue asks to correct text or a figure in an existing episode, in English or in a localized edition. For a new episode use new-episode; for fixing after a judging round use fixer."
---
# Wording fix on a passed booklet

A passed booklet changes only with new verdicts: any change to an episode's judged files (`tools/gate.py files <id>`)
makes its earlier verdicts stale, and `make gate` asks for new ones. Rules: `docs/quality-gate.md`.

## Steps

1. Find the source. English text lives in `content/<id>/script.md` and `content/<id>/story.md` (and the figure
   generators in `content/<id>/illustrations/`); sizes, counts and part names live in `experiments/<id>/contract.json`
   and `experiments/<id>/spec.md` and must change everywhere `contract.depends_on` lists. A translation lives in
   `locales/<lang>/<id>.yaml`. Never fix a translation by changing the English, nor the English through a locale.
2. Make the one change. Never cut, weaken or move a safety sentence; a safety change needs the maintainer.
   No brand names in story text. Renaming a part: grep it everywhere (`experiments/FIXER_BRIEF_TEMPLATE.md`,
   "Added 2026-11-30").
3. Rebuild and check: `make build EP=<id>`, then `make check EP=<id>` until the pre-check passes (it re-renders when a source is newer than the PDF); for each edition of
   the episode `make build-locale LOCALE=<locale> EP=<id>`. An English change makes every translation of a changed
   unit stale: the edition shows English until the `translator` skill updates it. View every changed page image.
4. Commit (or `git add`) the change: the gate counts what the branch holds in git. `make gate` lists the required
   judges of each changed booklet; a `WARNING` line names untracked files, which are not counted.
5. Judge with the `run-judging` skill (English) or `judge-l10n-delta` (a locale): each required judge in its own
   sub-agent or fresh context, each judge writes its verdict in `judges/verdicts/`, each with its `judged_hash`.
6. A judge under its pass line: apply its rows (skill `fixer`), rebuild, judge again in the next round.
7. `make gate` prints `GATE: PASS`, then `make ci` (the local equivalent of CI) passes. The pull request carries the
   change and the verdict files together. Judges F, D, Q and R list every page image they opened in `pages_viewed`.

## Stop conditions

A change to a rubric, a pass line, `SAFETY.md` or a judge skill: a separate pull request for the maintainer, never
in the same change as a booklet. A judge you cannot run (no image viewing, a build that fails): stop and say so;
never write a verdict by hand.
