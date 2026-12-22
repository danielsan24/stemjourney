---
name: new-episode
description: "Builds a new StemJourney episode stage by stage, each stage by its own brief in experiments/: spec and contract, CAD and story script in parallel, script review, illustration and layout, pre-check and pre-review, then judging. Use when contributing a new episode (Core or a side-quest) or rebuilding one from its spec. Points to the briefs; it does not replace them."
---
# New episode, stage by stage

Each stage has a brief in `experiments/`; the brief is the source of truth and says what that stage may write. Do
the stages in order, one agent (or one fresh context) per stage. `design/GUIDANCE.md` §9 is the human-readable
checklist of the same path; `docs/how-this-was-made.md` explains the stages and resolves the rule references.

| stage | brief | writes |
|---|---|---|
| before 1. read the standing constraints | `experiments/BUILDER_BRIEF.md` §0–§1 | nothing |
| 1. spec, premise, contract | `experiments/STAGE1_SPEC_CONTRACT_BRIEF.md` (template `experiments/SPEC_TEMPLATE.md`) | `experiments/<id>/spec.md`, `contract.json`, `content/<id>/premise.md` |
| 2A. CAD, meshes, print notes | `experiments/STAGE2A_CAD_BRIEF.md` | `experiments/<id>/cad/` |
| 2B. story script (parallel to 2A) | `experiments/STAGE2B_STORY_BRIEF.md` | `content/<id>/script.md` |
| 2C. script review, before drawing | `experiments/SCRIPT_REVIEW_BRIEF.md` | review and fix logs |
| 3. illustrations, layout, render | `experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md` | `content/<id>/illustrations/`, `content/<id>/story.md` |
| 4. pre-review (not an official round) | `experiments/PREREVIEW_BRIEF.md` | its report |
| 5. judging | skill `run-judging` | verdicts |

Stages 1 to 5 are the table of `CONTRIBUTING.md` section 5 and the list `make new-episode` prints
(`tools/new_episode.py` STAGES). A new id first needs its row in `design/topic_codes.yaml` (a shared-file change:
`make unchanged FULL=1`, maintainer review); the skeleton's status is `planned` until stage 1 is written, then
`prepared`.

## Checks between stages

- `.venv/bin/python tools/booklet_format.py <id>` prints the page plan; the page count comes from `tools/page_ladder.py`.
- After 1: `.venv/bin/python tools/contract_check.py <id> [draft pages]` (the pre-check needs the finished booklet).
- After 2A: `make cad EP=<id>` and `make cad-check EP=<id>`.
- After 3: `make build EP=<id>` (booklet and page images in `dist/`), then `make check EP=<id>` must pass. View every
  page image before the pre-review.
- New top-ups go in `release/topup_ledger.csv`; the year's total stays within the cap in `design/GUIDANCE.md` §5.4.
- Safety (`SAFETY.md`, `design/GUIDANCE.md` §7) is checked at stage 1, not discovered at judging.
- Licence: original parts and characters; outside material only under the allowed licences, with a `NOTICE.md` row.
- Before the pull request: `make ci` (the local equivalent of CI).

## Language

An Optional episode (`+` in its id) is made in English only until the maintainer says otherwise: stop after the English
judging. No en-US edition, no translation. A Core episode also gets its editions (`design/L10N.md`).

## Stop conditions

A stage brief's own stop rules (a page that does not fit, a part over the bed, a hazard that cannot be designed out).
A rule that only the maintainer can change (a rubric, a pass line, the safety rules) is raised in the pull request,
never changed in the same change as the episode.

## Private-run items to skip

The briefs mention heartbeat files, `PROGRESS.md`, `HUMAN_DIRECTIVES.md`, `proposals/` and traces: those belong to
the private run and are not in this repository. `docs/how-this-was-made.md` gives the rule each reference stands for.
