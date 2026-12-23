# AGENTS.md: rules for every coding agent in this repository

This file is the single source of the rules for agents. `CLAUDE.md` and `.gemini/settings.json` only point here.
Every rule an agent must always follow is written in this file itself; the files it names are for detail.

## What this project is

StemJourney is an open home-science programme for children aged 6 to 12 and a grown-up: 36 Core episodes, each a
comic booklet with a 3D-printed build and a kitchen-table experiment, in English (the master) and in localized
editions. Every booklet passed a panel of 15 independent AI judges (`judges/JUDGES.md`) before it was released. The judges are AI
models following the written rubrics; no human expert review is implied. "The maintainer re-runs the safety judge F"
means the maintainer runs the AI safety judge again and reads its verdict.

## Non-negotiables

1. **Safety rules are a gate, not a score.** `SAFETY.md` and `design/GUIDANCE.md` §7 are judge F's checklist; one
   failed item fails the episode, and no score elsewhere makes up for it. Design a hazard out (a captive part, a
   vented system, a larger magnet) rather than adding a warning. Never add a chemical, tool, power source or heat
   source outside the lists. When unsure, the conservative choice is correct.
2. **Never weaken a safety sentence.** Never cut, shorten, soften, re-order, move away from its step, or shrink the
   type of a safety line, a Grown-up check line or a warning, in English or in a translation, to make a page fit or
   for any other reason. A translated safety sentence keeps every restricting word, qualifier, named object, actor
   and time clause of the English. A change to a safety rule is the maintainer's decision.
3. **A passed booklet changes only with new verdicts.** Any change to an episode's judged files
   (`.venv/bin/python tools/gate.py files <id>`) needs fresh verdicts from the judges the gate requires, in the same
   pull request (`docs/quality-gate.md`). `make gate` must print `GATE: PASS`.
4. **Never edit a rubric or a pass line in the same change as a booklet.** `judges/JUDGES.md`,
   `judges/JUDGES_L10N.md`, `judges/pass_lines.yaml`, `SAFETY.md` and the judge skills (`skills/judge-*`) are
   protected: a change to one is its own pull request, reviewed by the maintainer.
5. **Images are viewed, not inferred.** A judge or a fixer opens every page image and part preview it relies on as an
   image. Never conclude what a page shows from `story.md`, an SVG source or a file name. An agent that cannot view
   images cannot run judges D, Q or R and must say so.
6. **Judges are independent.** A judge reads only the inputs its skill lists: never another judge's verdict, an
   earlier round, the fixer's log or the author's reasoning. A judge never fixes; a fixer never judges.
7. **Never invent a judge score.** A verdict is written only by a judge that ran on the current files, with the
   `judged_hash` that `tools/gate.py hash` printed at the moment of judging. A missing verdict is "not run", never a
   pass. Never type, copy or adjust a score, a row or a hash by hand.
8. **No brand names in story text.** Trademarks appear only as short factual references (research, compatibility,
   print, release, safety and attribution files, README, the booklet print and BOM boxes), never in product names,
   story text, illustrations or file names. Every bought item is a standard item named by what it is and its size,
   never by shop or brand.
9. **Licence rules for outside material.** Everything here is Apache-2.0. Material may be adapted only under
   Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, CC0-1.0, CC-BY-4.0, CC-BY-3.0, CERN-OHL-P-2.0, the Unlicense or a
   stated public-domain dedication, with an attribution line in the file (source, author, licence, URL, what was
   adapted) and a row in `NOTICE.md`. Anything else (CC BY-SA, NC, ND, GPL, "all rights reserved", commercial kit
   instructions, unlicensed images) may be read and cited by URL only: never copied, traced, translated, closely
   paraphrased or used as geometry. Material of unknown licence is never committed. Characters, world, titles and
   the map are original; nothing reproduces another publisher's characters, panels, layouts or catch-phrases.
   Never invent a URL, a product, a bed size or a quote; a source counts only if it was fetched and is recorded in
   `research/url_ledger.csv`.
10. **The English master is the only source for translations.** Only an English-passed episode is translated; a
    translation is made from the English units, never from another translation; a locale never changes the English
    text or its verdicts. If the English is wrong, fix the English (with its verdicts) first.
11. **Printing is a grown-up task.** Every part prints without supports and fits its bed; every fit is a named
    parameter; parts a child handles are at least 30 mm or captive. Never claim a part was printed, sliced or
    tested when it was not: "sliced" needs a run of `tools/slice_check.py`,
    "printed" a recorded print; no episode has a recorded adult build.
12. **Optional episodes are English only.** Until the maintainer says otherwise, an Optional episode (`+` in its id) has the
    English master and no other edition: no en-US, no translation, no localization judges (`HUMAN_DIRECTIVES 33`). It is an
    activity card (`design/CARD_TEMPLATE.md`): 4 pages, 6 when the safety text or the steps need them, no story, seven
    judges (`judges/JUDGES.md` "Cards"). Every safety rule above holds in full (`HUMAN_DIRECTIVES 34`).
13. **Rule references** in rubrics, briefs and specs (`rule N`, `HUMAN_DIRECTIVES N`, `MASTER_PROMPT §N`,
    `LESSONS N`, `Q-NNN`) are resolved in `docs/how-this-was-made.md`. The files they come from are private and
    not in this repository; do not look for them, and do not treat their absence as a missing rule.

## Map of the repository

| path | what it holds |
|---|---|
| `content/<id>/` | an episode's booklet sources: `story.md`, `script.md`, `premise.md`, `illustrations/` (SVG and their generators) |
| `content/map/` | the journey map: `stations.yaml` and the map SVGs |
| `experiments/<id>/` | an episode's spec, `contract.json`, page plan, CAD sources and `cad/print_notes.md` |
| `experiments/*.md` | the stage briefs (spec, CAD, story, script review, layout, pre-review, fixer, closing check) |
| `judges/` | the rubrics `JUDGES.md`, `JUDGES_L10N.md`, the pass lines `pass_lines.yaml`, the evidence files; the judges of a pull request write their verdicts to `judges/verdicts/` |
| `skills/` | the agent skills, one folder each with a `SKILL.md`; linked from `.agents/skills/` and `.claude/skills/` |
| `locales/` | translations (`<lang>/<id>.yaml`), the glossary, `locales.yaml`, the bilingual layouts, the translator, reviser and layout briefs |
| `design/` | `GUIDANCE.md` (the project rules), `STORY_BIBLE.md` (the cast), `JOURNEY.md`, `L10N.md`, `BOOKLET_TEMPLATE.md`, the style assets |
| `templates/` | the booklet and map CSS templates |
| `print/` | printer compatibility, the A1 mini bed, the fit-gauge coupon |
| `tools/` | every build, check and gate script (Python) |
| `release/` | the index of episodes, the year's BOM, the top-up ledger, known gaps, the release asset list |
| `research/` | the candidate list and the ledger of every fetched source |
| `site/`, `site-src/` | the family website and its sources (the site speaks to parents; this file to developers) |
| `docs/` | developer documentation: commands, quality gate, harnesses, how this was made |
| `examples/judged-episode/LO-2/` | the complete judging record of one episode, as a worked example (history, not a template to copy) |
| `examples/MC+2/` | the long booklet of the first Optional episode, with its verdicts (history; Optional episodes are cards now) |
| `traces/` | lessons and the trace report of the original build |
| `dist/` | built files (booklets, page images, print packs). Never committed; release assets are built by `make assets` |

## Commands

Run from the repository root. `make` lists them; details in `docs/commands.md`.

| command | what it does |
|---|---|
| `make setup` | create `.venv` (Python 3.12) and install `requirements.txt` |
| `make check EP=<id>` | pre-check of one English episode (`tools/precheck.py`, reading check) |
| `make build EP=<id>` | render `dist/pdf-a4/<id>.pdf` and the page images `dist/preview/<id>/`, then check the PDF |
| `make build-locale LOCALE=<locale> [EP=<id>]` | build a localized booklet into `dist/<locale>/` |
| `make judge-plan EP=<id>` | which judges run in the next round |
| `make gate` | the quality gate of a pull request (`tools/gate.py check`) |
| `make skills` | regenerate the judge skills from the rubrics and refresh the skill links (`tools/build_skills.py`) |
| `make site` | build the website |
| `make qr` | make and check the QR codes |
| `make assets` | build the release assets |
| `make linkcheck` | check every relative link in Markdown and HTML |

Also: `make slice EP=<id>` (needs OrcaSlicer), `make cad EP=<id>` and `make cad-check EP=<id>` (meshes, part previews, mesh checks), `make doctor`.

## Which skill for which task

| task | skill |
|---|---|
| judge an episode, run a judging round, get verdicts for a pull request | `run-judging` |
| be one judge of the English panel | `judge-a-printability`, `judge-b-material-minimalism`, `judge-c-engagement`, `judge-d-visual-story-quality`, `judge-e-written-story-quality-and-joy`, `judge-f-safety`, `judge-g-learning`, `judge-h-journey-coherence`, `judge-k-reproducibility-and-robustness`, `judge-l-licence-attribution-and-fair-use`, `judge-m-scientific-accuracy`, `judge-n-grown-up-facilitation`, `judge-p-pathway-flexibility`, `judge-q-picture-part-fidelity`, `judge-r-accessibility-and-inclusion` |
| judge a localized edition (T and the re-run judges) | `judge-l10n-delta` |
| apply a round's verdict rows to an episode | `fixer` |
| confirm the last fixer pass closed every blocking row | `closing-check` |
| translate a passed episode | `translator` |
| second read of someone else's translation | `reviser` |
| contribute a new episode | `new-episode` |
| make an activity card (an Optional episode) | none: `experiments/CARD_A_BRIEF.md`, then `experiments/CARD_B_BRIEF.md`, then `run-judging` |
| correct a word, a line or a figure in a passed booklet | `wording-fix` |

The skills live in `skills/<name>/SKILL.md`. If your harness does not list them, open that file and follow it. The
judge skills are generated from `judges/JUDGES.md`: never edit them by hand; change the rubric (in its own pull
request) and run `make skills`. To dispatch judges, use one sub-agent per judge where the harness has sub-agents,
otherwise one fresh session or cleared context per judge.

## Python

- Python 3.12 in `.venv/`, created by `make setup`; packages pinned in `requirements.txt`.
- Run tools as `.venv/bin/python tools/<tool>.py` from the repository root.
- In zsh write `P=.venv/bin/python; $P tools/x.py`; never put a whole command in one variable.
- Never pass human-written or fetched text through a shell command string; write it to a file first.

## Built files

- Everything built goes to `dist/` (booklets `dist/pdf-a4/`, page images `dist/preview/<id>/`, editions
  `dist/<locale>/`) or to `experiments/<id>/cad/out/`. Both are git-ignored and never committed.
- Scratch work and stage logs go in `scratch/` (git-ignored), in a subfolder of your own. Where a brief sends a log to the
  judges' log folder, that is the private run: use `scratch/<id>/` instead.
- Never hand-edit a generated file (a generated `story.md`, figures, tables, `skills/judge-*`): change its source
  and regenerate it.
- The booklets are laid out with macOS system fonts. A build on another system is a draft: its pages can wrap
  differently. CI on macOS decides.

## What a pull request must contain

- The change, and for every booklet it touches the verdict files the gate requires, written by the judges on the final files
  (`judges/verdicts/<id>/round-<n>/<letter>.json`, or `judges/verdicts/<locale>/<id>/…` for a locale). Details:
  [docs/quality-gate.md](docs/quality-gate.md).
- `make gate` passing; `make skills` with no change when a rubric did not change (CI runs
  `.venv/bin/python tools/build_skills.py --check`); `make linkcheck` passing.
- No rubric, pass line, safety rule or judge skill change mixed with a booklet change.
- No personal data, no secret, no built file, nothing of unknown licence.
- How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md).
