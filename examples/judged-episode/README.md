# A judged episode: LO-2 (Counting Without Fingers)

This folder is the complete judging record of one episode, LO-2, as it was kept while the episode was built. It is a
worked example of how the panel in `judges/JUDGES.md` is applied. Nothing here is needed to build a booklet.

Paths inside these files (`judges/verdicts/LO-2/...`, `dist/...`, `scratch/...`) are the paths in the working
repository they came from; not all of them exist in this one.

## What is here

| folder | what it holds |
|---|---|
| `logs/` | The orchestrator's and fixers' working files, in the order below. |
| `verdicts/round-1/`, `round-2/`, `round-3/` | One file per judge letter and round. `<letter>.brief.txt` is the exact prompt that judge received; `<letter>.json` is its verdict: `score` (1-5), `evidence`, `blocking_fixes`, `non_blocking`, `confidence`. A verdict with `carried_from_round` set was not rerun: the earlier score stands. |
| `verdicts-it-IT/` | The Italian (bilingual) edition's verdicts, `<letter>_r<round>.md`: judges D, E, F, N, Q, R and T, as in `judges/JUDGES_L10N.md`. |
| `verdicts-en-US/` | The US edition's verdicts: F, R and T. |

The judge letters are defined in `judges/JUDGES.md`; T is defined in `judges/JUDGES_L10N.md`.

## Scores in the verdict files

| round | judges run | scores |
|---|---|---|
| 1 | 15 (A B C D E F G H K L M N P Q R) | F 5, L 5; K 3, D 3, E 3, H 3; the rest 4 |
| 2 | 15 (some carried from round 1) | F 5, L 5; K 3, D 3, H 3; E 4; the rest 4 |
| 3 | 14 (no K file; most carried) | F 5, L 5; D 3, H 3; the rest 4 |

The pass rule is in `judges/JUDGES.md` ("Pass rule" and "Rounds"): F and L must be 5, and the other judges 4, except
C, D, E, H and P, which pass at 3.

## Order to read them

1. `verdicts/round-1/A.brief.txt`, then `verdicts/round-1/A.json`: one brief and the verdict it produced.
2. The other round-1 verdicts. Judges K, D, E and H scored 3.
3. `logs/fix_list_r1.md`: the orchestrator's list of fixes made from the round-1 verdicts.
4. `logs/judge_log.md`, section `fix-r9-LO-2-r1`: what the fixer changed for each row and how it was verified.
5. `verdicts/round-2/`, then `logs/fix_list_r2.md`.
6. `logs/judge_log.md`, section `fix-r9-LO-2-cc`, and `logs/closing_check.md`: the closing check that confirms each blocking row.
7. `verdicts/round-3/`.
8. The localized editions: `logs/l10n_it_revision.md`, then `verdicts-it-IT/` and `verdicts-en-US/`.

The files `logs/script_review_procedure.md`, `logs/script_review_safety.md`, `logs/script_review_fixes.md` and
`logs/prereview.md` come from earlier stages (the review of the script before the booklet was drawn, and the
pre-review of the built booklet). Read them first if you want the build order.
