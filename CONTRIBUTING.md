# Contributing to StemJourney

Thank you for helping. Every booklet here passed a panel of judges, so a change to a booklet comes with new verdicts
for that booklet. This page tells you, for each kind of change, which files to touch, which commands to run, what the
pull request must carry and what happens after you open it. Agents: read [AGENTS.md](AGENTS.md) first; it holds the
rules that always apply.

## What do you want to change?

| I want to… | go to |
|---|---|
| fix a word or a sentence in a booklet (English, or one localized edition) | [1. A wording fix](#1-a-wording-fix) |
| fix a translation, or translate a passed episode into an existing language | [2. A translation fix](#2-a-translation-fix) |
| add a language or a regional variant | [3. A new locale](#3-a-new-locale) |
| fix a drawing, a figure label or a printed part | [4. A drawing or CAD fix](#4-a-drawing-or-cad-fix) |
| build a new episode | [5. A new episode](#5-a-new-episode) |
| fix a typo in documentation or in a tool | [Small things](#small-things) |

## Before anything: setup

```
make setup        # creates .venv (Python 3.12) and installs requirements.txt; needs uv, python3.12 or a python3 that is 3.12
make doctor       # checks the Python version, that every package imports, and that Chrome is found; prints "setup: ok"
```

`make setup` installs one environment for everything, `requirements.txt` (it includes the QR packages). Nothing else
installs packages: `make ci` and the other targets only run tools.

**`make ci` is the local equivalent of CI.** Run it before you open a pull request, whatever you changed. It runs the
gate's tests, the gate, the CODEOWNERS check, the skills, site and QR checks, the link check, the built-file check and
the unchanged-proof (`make unchanged`, fast mode). It does not render booklets: `make check EP=<id>` and
`make build-locale` for the booklets you touched are yours to run (CI runs them on macOS). `BASE=origin/main` is the
default; use `BASE=<branch>` if your pull request goes elsewhere. The gate counts what your branch holds in git
(committed or staged files); commit before you run it. Untracked files are named in a `WARNING` line, never counted.

You also need Google Chrome or Chromium for rendering ([docs/commands.md](docs/commands.md)). The booklets are laid
out with macOS system fonts: on Linux or Windows a build is a draft (lines can wrap differently), and CI on macOS
decides.

Verdicts, judges and pass lines are explained once, in [docs/quality-gate.md](docs/quality-gate.md). The sections
below only say which judges each kind of change brings back.

---

## 1. A wording fix

### Files to touch

**English booklet** (the master), example `MS-1`:

- Running text, box titles, Grown-up check lines: `content/MS-1/story.md`.
- Speech bubbles and captions of the comic: `content/MS-1/illustrations/make_comic.py` (then `make figures EP=MS-1`).
- Labels inside the other figures (parts tray, build steps, kit strip): the generator that writes that SVG, usually
  `content/MS-1/illustrations/make_figs.py`. Never edit the `.svg` by hand when a generator writes it.
- In eight episodes (AC-3, FL-4, LO-1, LO-2, MA-3, OP-2, PL-1, PL-2) `story.md` is generated: edit
  `content/<id>/illustrations/story_src.md`, not `story.md` (see "Known limits" below).
- Sizes, counts and part names also live in `experiments/<id>/contract.json` and `spec.md`; change them everywhere.

**One localized edition only**, example `MS-1` in Italian: `locales/it/MS-1.yaml`, the `tgt` of one unit. Never
change `src` or `id`. To find the unit, search for the words as they are printed on the page:

```
grep -n "Guarda i due piatti" locales/it/*.yaml      # -> locales/it/MS-1.yaml:174:  tgt: '**2.** Era giusto? Guarda i due piatti …'
```

A wrong English sentence is fixed in English first, never worked around in a translation.

### Commands to run

English:

```
make build EP=MS-1                              # renders dist/pdf-a4/MS-1.pdf and the page images dist/preview/MS-1/
make check EP=MS-1                              # pre-check; must end PRECHECK PASS and "OK: no flags"
make build-locale LOCALE=it-IT EP=MS-1          # once per edition of the episode: it-IT, en-US, fr-FR, es-ES, de-DE
git add -A && make gate                         # lists the judges you need
make ci                                         # before you open the pull request (the local equivalent of CI)
```

`make check` renders the PDF again when it is missing or older than a file under `content/<id>/`, `templates/`,
`design/` or `tools/`, so it never checks an old PDF; `make build` first also runs the PDF check. Look at every page
image you changed.

**An English change makes every translation of that unit stale.** We changed one sentence of `MS-1` and ran
`make build-locale LOCALE=it-IT EP=MS-1`; the build failed with:

```
RESULT: FAIL (2 blocking, 19 notes)
  FAIL untranslated units (English shown): 1: s.p07.04
  FAIL STALE units (English master changed): 1: s.p07.04
```

The edition now prints the English for that unit. `.venv/bin/python tools/l10n.py init MS-1 it` refreshes the
language file: the unit gets the new `src` and an empty `tgt`, and the old translation is kept under `stale:` for
reference. Fill the new `tgt` (skill `translator`), rebuild, and the report says `RESULT: OK`. Do this for every
language that has the episode, or say in the pull request which editions you leave stale.

Italian only:

```
make build-locale LOCALE=it-IT EP=MS-1          # -> dist/it-IT/pdf-a4/MS-1.pdf, dist/it-IT/preview/MS-1/, dist/it-IT/MS-1.report.txt
git add -A && make gate
make ci
```

`make build-locale` may write `locales/_first_pass/<lang>/<id>.json` when it does not exist yet (the length of each
safety unit's first translation; a later edit may not cut a safety sentence below 85 % of it). It is untracked, so the
gate does not count it (it names it in a `WARNING` line). Commit it only when you are the one translating that
episode; otherwise leave it out of the commit (`git clean -f locales/_first_pass` removes it).

The localization report can list `note` lines (for example clipped labels) that were there before your change. Notes
never block; act on the ones about units or pages you changed, and leave the others.

### What the pull request must contain

The change, plus the verdict files `make gate` lists as `MISSING`, written by the judges on the final files. What we
saw for one changed sentence:

- English `story.md` of `MS-1`: judges B C D E F G K M N P Q R and L on `MS-1`, **and** the delta panel on every
  edition of it (T E F N R D Q for it-IT, fr-FR, es-ES, de-DE; T F R for en-US), because a locale's judged files
  include the English ones. One English sentence therefore costs 44 verdicts for MS-1.
- Italian `locales/it/MS-1.yaml` only: T E F N R on `MS-1@it-IT` (5 verdicts).

How to produce them: with an agent, the skill `wording-fix` does the whole path; it calls `run-judging` (English) and
`judge-l10n-delta` (a locale), one judge per sub-agent or fresh context. Each verdict carries the `judged_hash` that
`.venv/bin/python tools/gate.py hash MS-1 [--locale it-IT]` prints at the moment of judging. Without an agent
harness: you can still open the pull request with the change and the rebuilt pages checked; say that verdicts are
missing, and the gate stays red until someone with a harness runs the judges. Never write a verdict by hand.

### What happens next

See [the shared section](#what-happens-after-you-open-a-pull-request).

---

## 2. A translation fix

### Files to touch

`locales/<lang>/<id>.yaml` (example `locales/fr/AC-1.yaml`), the `tgt` of the units you fix; for en-US,
`locales/en-US/shared.yaml` (the British → American word table) or `locales/en-US/<id>.yaml` (single-unit
overrides). A string that repeats in every booklet is in `locales/<lang>/shared.yaml`. Never `content/`,
`locales/_catalog/` (generated) or a glossary row marked `fixed` in `locales/glossary.csv`.

Translating a passed episode that a language does not have yet is the same path, starting with
`.venv/bin/python tools/l10n.py init <id> <lang>`. Only episodes passed in English are translated
(`release/INDEX.md`), always from the English, never from another translation.

### Commands to run

```
.venv/bin/python tools/l10n.py init AC-1 fr       # only for a new or stale file; keeps what is translated
make build-locale LOCALE=fr-FR EP=AC-1            # repeat until the report says RESULT: OK; view every page image
git add -A && make gate
make ci
```

### What the pull request must contain

The language file and the verdicts `make gate` asks for: T E F N R for a bilingual edition, T R F for en-US, plus D
and Q if `locales/bilingual/<id>.yaml` changed. With an agent: skills `translator`, then `reviser` (a different
agent from the translator), then `judge-l10n-delta`. Rules: `locales/TRANSLATOR_BRIEF.md`, `design/L10N.md`.
A safety unit keeps every check step, instruction, actor and time clause; it is never condensed to fit a page.

---

## 3. A new locale

Steps, from `locales/README.md`, with example Portuguese `pt-PT`:

1. Add a row to `locales/locales.yaml`:
   `pt-PT: {lang: pt, edition: bilingual, paper: a4, decimal: ",", division: ":", quotes: "«»", bubble_words: 10}`.
2. Add a `pt` column to `locales/glossary.csv`. Names of characters (Mira, Teo, Pia, Signora Ines, Signora Rosa,
   Coil) and sound words never change; the `fixed` rows stay as they are.
3. Create `locales/pt/shared.yaml` from another language's file and translate it from the English.
4. For each episode passed in English: `.venv/bin/python tools/l10n.py init MS-1 pt`, translate every unit, then
   `.venv/bin/python tools/l10n.py build MS-1 pt-PT` (or `make build-locale LOCALE=pt-PT EP=MS-1`).
5. A regional variant (fr-CA next to fr-FR) is a row with `lang: fr` and its own conventions, plus
   `locales/fr-CA/<id>.yaml` only for units that differ.

Every translation is made from the English units. No machine conversion from another translation, and no copy of
another language's `tgt` as a starting point beyond the `shared.yaml` skeleton.

What we saw: after steps 1–4 on `MS-1`, `init` printed `pt/MS-1.yaml: 4/232 units translated`, the build printed
`RESULT: FAIL … untranslated units` until the units are filled, and `make gate` asked for T E F N R on `MS-1@pt-PT`
and listed `locales.yaml`, `glossary.csv` and `pt/shared.yaml` as shared files.

Run `make ci` before the pull request. A new locale changes shared files (`locales.yaml`, `glossary.csv`), so the
unchanged-proof is UNPROVEN in fast mode: run `make unchanged FULL=1` for the English booklets (about a minute per
tree on macOS); the localized editions are proved by the maintainer.

Pull request: the locale files and, per episode, the T E F N R verdicts (skills `translator`, `reviser`,
`judge-l10n-delta`). The last step of a locale, a native speaker reading the booklet aloud once
(`meta.read_aloud: true`), is a human step; it has not been done for any locale yet.

---

## 4. A drawing or CAD fix

### Files to touch

- **Figures are generated.** Comic pages from `content/<id>/illustrations/make_comic.py`, step and part figures
  from `make_figs.py` (CAD renders of the real parts via `tools/figure.py`), characters from
  `design/style/assets.svg` via `tools/panel.py`. Change the generator, never the SVG it writes, and never redraw a
  character.
- **CAD is parametric:** `experiments/<id>/cad/<module>.py` (build123d; module name from `tools/ids.py`, e.g.
  `ms_1.py`, `mc_plus_1.py`). Every fit is a named parameter; never scale a mesh. Rules: `design/GUIDANCE.md` §5.3
  and `experiments/STAGE2A_CAD_BRIEF.md`.
- **The 180 mm bed rule:** every part, in its print orientation with its brim, fits 180 × 180 × 180 mm, or the
  episode ships a separate 180 mm version rebuilt from the source with every fit at its native value
  (`print/a1mini.md`, `tools/a1mini.py`).
- **Print notes:** `experiments/<id>/cad/print_notes.md`.
- **Meshes are built files:** `make cad` writes `experiments/<id>/cad/out/`. Do not commit it (see "Known limits").

### Commands to run

```
make figures EP=MS-1          # comic pages; for other figures run the episode's make_figs.py
make cad EP=MS-1              # meshes and oracle.json (about 10 s for MS-1)
make cad-check EP=MS-1        # mesh checks; extra options in CAD_ARGS="..."; rewrites cad/check_mesh.json
make build EP=MS-1
make check EP=MS-1
git add -A && make gate
make ci
```

### What the pull request must contain

The source change and the verdicts the gate asks for. From the gate's table: an illustration brings back B C D E F K
M N Q R (+ L); `print_notes.md` A F K N Q (+ L); another `cad/` file A F K L Q; a figure generator or the model
script brings back the full panel; every edition of the episode needs its delta panel as well. Judges D, Q and R
need an agent that can view images. Skill: `wording-fix` for a small figure or label change, `fixer` and
`run-judging` for more.

---

## 5. A new episode

All 98 planned ids already have a spec folder: the 36 Core episodes and 39 of the 62 Optional cards (`MC+2` is the worked example) are passed, two
cards are held (`MA+5`, `MS+4`: `release/GAPS.md`), and the other 21 Optional side-quests are **prepared** (spec and premise written; what to do with each: `experiments/OPTIONAL_TRIAGE.md`; `experiments/<id>/status.json` says `prepared`). So a
new episode usually means **building a prepared Optional one**. Start at **stage 1**: a prepared folder has a spec and a
premise, but no `contract.json`, `model.py`, `expected.md` or `pages.json`, which stages 2A and 2B read. Prepared specs were
written before any CAD existed and never checked against the parts they reuse: check every reused part against its real
source (`experiments/<other id>/cad/*.py`) and correct the spec first (MC+2's could not be built as written). `make new-episode` refuses an id that already has a folder.

Status words in `experiments/<id>/status.json`: `planned` (a skeleton, nothing written yet), `prepared` (spec and
premise written), `built` (booklet rendered, being judged), `passed`, `held`.

A truly new id: add one row under `experiments:` in `design/topic_codes.yaml` first (codes are frozen; never reuse
one). Copy the shape of an existing row; for a side-quest branching from MC-1, next to the existing `MC+5`:

```
  MC+6: {was: null, topic: MC, tier: optional, branches_from: MC-1, row: R01}
```

- `MC+6`: the code: topic, `-` for Core or `+` for Optional, then the next free number of that topic.
- `was`: the old id before the 2026-11-26 rename; `null` for an id made after it.
- `topic`: one of the codes under `topics:` (MC Machines, FL Water and fluids, …).
- `tier`: `core` or `optional`.
- `branches_from` (Optional): the Core episode it branches from. A Core row has `station: <n>` instead (its place on
  the journey, as in `MC-1: {…, station: 2, …}`).
- `row`: the map row of the topic, the `rows:` value under `topics:` (`R01` for MC).
- `also` (optional): other topics it touches, as in `MS-1: {…, also: [MC]}`.

That row is a **shared-file change**: the gate lists `design/topic_codes.yaml` as SHARED and the fast unchanged-proof
says UNPROVEN. Run `make unchanged FULL=1` (the English booklets, about a minute per tree on macOS); the maintainer
reviews the row. Then:

```
make new-episode EP=MC+6 TITLE="A Test Side-quest"     # Core ids also take WEEK= and PLACE="..."
```

It writes `spec.md`, `status.json` (status `planned`), a CAD stub, `premise.md` (Core) and a `story.md` stub (Core 14 pages, a card 4), and
prints the stages below. It does not register the episode on the map or in the index: add it to
`content/map/stations.yaml` (Core) or `experiments/selection.json`, then run `.venv/bin/python tools/build_index.py`.
On the bare skeleton `make check` fails (missing `check_mesh.json`, figures, Grown-up boxes): that is expected until
stage 3. `make gate` asks for the full panel from the start, and for a Core episode also T F R on en-US. **Optional episodes are
English only for now** (`HUMAN_DIRECTIVES 33`): no en-US, no translation; the gate refuses a language file for one.

### An Optional episode is an activity card

An id with `+` is a card of 4 pages (6 when the safety text or the steps need them), in English, without a story:
[design/CARD_TEMPLATE.md](design/CARD_TEMPLATE.md). It has two stages instead of the six below, one agent or fresh
context each: `experiments/CARD_A_BRIEF.md` (spec check, contract, CAD, slice) and `experiments/CARD_B_BRIEF.md`
(words, step pictures, build, self-review). Then seven judges, skill `run-judging`. `make new-episode` writes the
4-page skeleton for a new `+` id. Everything else in this section holds: check a prepared spec against the real CAD
first, commit nothing built, `make ci` before the pull request.

### Stages of a Core episode, in order (one agent or fresh context per stage; skill `new-episode`)

| stage | brief |
|---|---|
| 1. spec, premise, contract | `experiments/STAGE1_SPEC_CONTRACT_BRIEF.md` (template `experiments/SPEC_TEMPLATE.md`) |
| 2A. CAD and print notes | `experiments/STAGE2A_CAD_BRIEF.md` |
| 2B. story script, parallel to 2A | `experiments/STAGE2B_STORY_BRIEF.md` |
| 2C. script review | `experiments/SCRIPT_REVIEW_BRIEF.md` |
| 3. illustrations, layout, render | `experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md` |
| 4. pre-review | `experiments/PREREVIEW_BRIEF.md` |
| 5. judging | skill `run-judging` |

`make new-episode` prints this same table (`tools/new_episode.py` STAGES; `tools/test_gate.py` fails when they
differ). Before stage 1, read the standing constraints in `experiments/BUILDER_BRIEF.md` §0–§1. Before the pull
request: `make ci`.

Between stages: `make cad` and `make cad-check` after 2A; `make build` then `make check` after 3;
`make judge-plan EP=<id>` before each round. Top-ups go in `release/topup_ledger.csv`. The checklist for humans is
`design/GUIDANCE.md` §9.

### What the pull request must contain, and what "passed" means

The full panel of 15 judges (A B C D E F G H K L M N P Q R) on the English booklet and, for a Core episode only, T F R on its en-US edition,
which the gate counts from the start. Passed means every judge at or above its line in `judges/pass_lines.yaml`
(F and L at 5) within the round cap, or the closing check ([docs/quality-gate.md](docs/quality-gate.md)). The full
record of one passed episode is in `examples/judged-episode/LO-2/`.

**Without a printer** you can still write specs, CAD, stories, figures and translations: every check here runs
without printing. What stays "Needs a human": slicing and printing the parts, an adult building the episode and
reporting it with the "I built it" form, and a native speaker reading a translation aloud
([guide](docs/native-reader.md)). Never claim any of these
was done when it was not.

---

## Small things

A typo in documentation (`docs/`, a brief, this file) or in a tool's comment needs no verdicts: `make gate` prints
`GATE: PASS (0 booklet(s) changed …)`. Run `make ci`. A change to a tool the build reads (anything in
`tools/`, `templates/`, `design/`) is reported as `SHARED`; the gate passes, and the fast unchanged-proof says
UNPROVEN: run `make unchanged FULL=1` (the English booklets, built in both trees). The localized editions of a
shared change are proved by the maintainer.

## What happens after you open a pull request

- CI runs on GitHub Actions with no model and no secret, through the same make targets as `make ci`: the gate's
  tests, the gate (MISSING, STALE, UNDER LINE, MALFORMED, PROTECTED, SHADOW), the CODEOWNERS check, the
  unchanged-proof (`make unchanged`), the skills, site and QR checks, `make linkcheck` and `make no-built-files`, plus
  `make check` and `make build-locale` for the booklets you touched. Checks that render a booklet run on `macos-latest`, because
  the booklets use macOS system fonts; text checks run on `ubuntu-latest`.
- A change to a protected file (the list is `.github/protected.yaml`: the judges' folder, `SAFETY.md`, the gate,
  `.github/`, the judge skills, `AGENTS.md`, `LICENSE`, `NOTICE.md`, the QR addresses and codes, the Makefile, the
  requirements …) is PROTECTED: its own pull request, reviewed by the maintainer, never mixed with a booklet change.
  A new font or image needs a `NOTICE.md` row, so it is reviewed the same way.
- Not expected of you: printing, building or reading aloud (see "Needs a human"), and the full unchanged-proof of
  the localized editions (the maintainer's).
- **The maintainer always runs the safety judge F again** on every changed booklet before merging. Your F verdict
  is a claim, not the decision.
- Honest note: the workflows were written before the repository existed on GitHub and have not run yet.

## Rules for everything

- **Licence.** Everything here is Apache-2.0. Outside material may be adapted only under Apache-2.0, MIT,
  BSD-2-Clause, BSD-3-Clause, CC0-1.0, CC-BY-4.0, CC-BY-3.0, CERN-OHL-P-2.0, the Unlicense or a stated public-domain
  dedication, with an attribution line in the file and a row in [NOTICE.md](NOTICE.md). Anything else (CC BY-SA,
  NC, ND, GPL, "all rights reserved", commercial kit instructions) may be read and cited by URL only: never copied,
  traced, translated, closely paraphrased or used as geometry. Material of unknown licence is never committed.
- **Brand names** appear only as short factual references (research, compatibility, print, release, safety and
  attribution files, the README, the booklets' print and BOM boxes), never in story text, illustrations, product
  names or file names. Bought items are named by what they are and their size.
- **Safety**: [SAFETY.md](SAFETY.md) and `design/GUIDANCE.md` §7. Design a hazard out rather than adding a warning;
  never weaken a safety sentence, in English or in a translation.
- **Style**: joyful and warm, never talking down. Children guess, fail, retry and explain; the grown-up asks rather
  than demonstrates. Text for ages 6–8 is read aloud, sentences of at most 12 words.

## Known limits

- Regenerating figures can still change some SVGs (their alt text is added by a later step, and a few generators
  make ids of their own). The gate then asks for judges. If you did not mean to change them:
  `git checkout -- content/<id>/illustrations/`.
