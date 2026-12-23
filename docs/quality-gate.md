# Quality gate for pull requests

This page is for contributors. It says what a pull request that changes a booklet must carry, how CI checks it, and what the checks cannot prevent. The tools are `tools/gate.py`, `tools/unchanged.py` and their tests `tools/test_gate.py`. None of them needs a model, a secret or the network.

The judges in this project are AI models following the written rubrics in `judges/JUDGES.md`. When this page says "the maintainer re-runs F" it means the maintainer runs the AI safety judge F again and reads its verdict; no human expert review is implied.

## Words

- **Booklet**: one episode in one edition. `LO-2` is the English master (A4); `LO-2@it-IT` is the Italian bilingual edition. An episode is a booklet when `content/<id>/story.md` exists. Its editions: English only for an Optional episode (`+` in the id, `HUMAN_DIRECTIVES 33`); for a Core episode English and en-US always (en-US is made from the word table); it-IT, fr-FR, es-ES, de-DE when `locales/<lang>/<id>.yaml` exists.
- **Changed**: what the pull request holds in git relative to the merge base with the base branch: committed or
  staged files. Untracked and unstaged files are never counted; the gate names them in one `WARNING` line (for
  example the `locales/_first_pass/` file a locale build leaves behind). Commit before you run the gate.
- **Judged files** of a booklet (`.venv/bin/python -I tools/gate.py files <id> [--locale L]`):
  - every file under `content/<id>/` (story, script, premise, illustrations and their generators);
  - every file under `experiments/<id>/` (spec, contract, page plan, expected result and model, top-ups, CAD sources, `cad/print_notes.md` and the check outputs), except `status.json` (run state: steps, times, a PDF checksum) `superseded_*/` (an archived earlier version) and `cad/out/` (built meshes, not in the repository);
  - for a locale, also the language file `locales/<lang>/<id>.yaml`, the locale's overrides `locales/<locale>/<id>.yaml` when the locale differs from its language (en-US), and the bilingual layout `locales/bilingual/<id>.yaml` for a bilingual edition.
  `__pycache__` and `.DS_Store` are never counted. A locale's set includes the English files, so an English fix also changes every edition of that episode.
- **Shared files**: templates, tools, `design/` (style assets, story bible), the glossary, `locales/<lang>/shared.yaml`, `locales/locales.yaml`, `SAFETY.md` and its translations, and anything else the build reads that is not an episode's own. They are not in a per-booklet set. A change to one is covered by the unchanged-proof below.
- **Hash**: `.venv/bin/python -I tools/gate.py hash <id> [--locale L]` is a SHA-256 over the id, the edition and, in path order, each judged file's path, length and bytes as stored (no line-ending conversion). Keep `core.autocrlf` off; a checkout that rewrites line endings changes the hash.

## What a pull request that changes a booklet must carry

For every booklet whose judged files differ from the base branch, verdict files:

- English: `judges/verdicts/<id>/round-<n>/<letter>.json`
- A locale: `judges/verdicts/<locale>/<id>/round-<n>/<letter>.json`

Each is one JSON object (the verdict format, publish decision 16) with:

| field | |
|---|---|
| `judge`, `item`, `round` | the letter, the episode id and the round; they must match the path |
| `score` | an integer 1–5 |
| `evidence`, `blocking_fixes`, `non_blocking` | evidence (not empty) and two lists |
| `judged_hash` | the output of `gate.py hash` at the moment of judging |
| `pages_viewed` | **required for F, D, Q and R**: the page images the judge opened, e.g. `dist/preview/LO-2/page-1.png` … `page-14.png` (a locale: `dist/<locale>/preview/<id>/page-<n>.png`). The gate reports MALFORMED when it names fewer page images than the booklet has pages (the `+++ page` lines of `content/<id>/story.md`, known without building). The list is **self-declared**: the gate cannot see what a judge looked at. |
| `carried_from_round`, `locale` | optional |

Files that are not `.json` (briefs, prompts) may sit beside them and are ignored. The localization rubric and brief
still name an older Markdown form (`<letter>_r<n>.md`) for en-US and map verdicts; the JSON file replaces it, as the
`judge-l10n-delta` skill states in one place.

Rounds are numbered 1, 2, 3 with no gap. English booklets have at most 3 rounds (4 for the nine booklets passed under the old rule); a locale at most 5. A carried verdict (`carried_from_round: k`) must match the verdict in `round-k/` of the same judge, which must have been run (not itself carried) on the current hash.

### How to produce them

1. Make your change. Run `make build EP=<id>` and `make check EP=<id>` (and `make build-locale` for each edition) until the pre-check passes.
2. Commit (or `git add`), then `make gate` lists, for each changed booklet, the **required judges**, then MISSING lines for the verdicts you still need.
3. Run each required judge with its skill (`skills/`), which reads the rubric and the pass line from `judges/pass_lines.yaml`. The judge puts `.venv/bin/python -I tools/gate.py hash <id> [--locale L]` in `judged_hash`.
4. If a judge is under its line, fix, and judge again in the next round. A file you change after judging makes every verdict on that booklet STALE: judge again on the final files.
5. Commit the verdicts; `make gate` prints `GATE: PASS`; then `make ci`, the local equivalent of CI.

### Required judges

F and L always run again on an English booklet; F always runs again on a locale. Beyond that, a changed file sends back the judges that see it, from `judges/JUDGES.md` "Which judges see what". A change to `story.md` or an illustration changes the rendered booklet and its page images, so those rows include the judges of the "booklet" and "pages" columns.

| Changed file (English) | Judges |
|---|---|
| `content/<id>/story.md` | B C D E F G K M N P Q R (+ L) |
| `content/<id>/illustrations/*.svg` | B C D E F K M N Q R (+ L) |
| `content/<id>/premise.md` | C H M P (+ F L) |
| `experiments/<id>/spec.md` | A B C F G H K M N P Q R (+ L) |
| `experiments/<id>/cad/print_notes.md` | A F K N Q (+ L) |
| `experiments/<id>/cad/preview/*` | K Q (+ F L) |
| any other `experiments/<id>/cad/` file | A F K L Q |
| `experiments/<id>/expected.md` | K M (+ F L) |
| anything else of the episode (`script.md`, `contract.json`, `pages.json`, `model.py`, `topups.csv`, figure generators, a new file) | **all 15**: the table gives no rule, so the stricter reading applies |

| Changed file (locale) | bilingual / full edition | en-US (variant) |
|---|---|---|
| language file or overrides | T E F N R | T R F |
| `locales/bilingual/<id>.yaml` | T E F N R D Q | — |
| the episode's English files | T E F N R D Q (stricter reading: the comic and the labels are drawn again from them) | T R F |

The same table is `ENGLISH_RULES` and `LOCALE_RULES` in `tools/gate.py`.

A card (an Optional episode, `+` in the id, without a long page count in `pages.json`) has a panel of seven: the letters of the first table that are in F L K M Q A R.

### Pass lines

From `judges/pass_lines.yaml` (a protected file; every line quotes its rubric sentence):

- English: F and L need 5; C, D, E, H, P need 3; every other judge needs 4. The nine booklets passed under the old rule (MS-1, MC-1, MC-2, MA-1, MC-3, MA-2, FL-1, FL-2, FL-3) need 4 from every judge but F and L.
- English closing check: a judge that needs 4 may stand at 3 only if, in the last round (round 3 or later), there is `round-<n>/closing.json` with `"judge": "closing"`, `"result": "PASS"`, the current `judged_hash`, F and L run again at 5 in that round, no judge under 3, and at most 4 judges under their line. This follows `judges/JUDGES.md` "Rounds", `tools/judge_plan.py --decide` and `experiments/CLOSING_CHECK_BRIEF.md`.
- Card (`cards:` in the same file; `judges/JUDGES.md` "Cards"): F and L need 5; K, M, Q, A and R need 4. Every round runs all seven. At most 2 rounds and one closing round (round 3), where at most 2 judges may stand at 3 with a `closing.json`.
- Locale (bilingual, full): T, E, N, R, D, Q need 4; F needs 5. en-US: T and R need 4; F needs 5. No closing check.

## What CI checks

On every pull request (GitHub Actions, default read permission, no secret) CI runs the same make targets as `make ci`,
plus the renders: `make check EP=<id>` and `make build-locale` for every touched booklet, on macOS.

| target | what it enforces | time |
|---|---|---|
| `make gate-test` | the gate's own tests (`tools/test_gate.py`) | ~25 s |
| `make gate` | verdicts and protected files (below) | ~2 s |
| `make codeowners` | `.github/CODEOWNERS` lists exactly the paths of `.github/protected.yaml` | <1 s |
| `make no-built-files` | no built or binary file (below) | <1 s |
| `make skills-check site-check qr-check linkcheck` | generated files equal their sources; QR codes decode to the listed addresses on the project's site | ~1 min |
| `make unchanged` | untouched booklets unchanged (below) | ~3 s fast; ~2 min `FULL=1` |

`make gate` prints one line per problem and fails on any:

- `MISSING`: a required judge has no verdict.
- `STALE`: `judged_hash` is not the current hash (the files changed after judging, or the verdict is copied from another booklet: the line names that booklet), or a carried verdict points to a round that judged other files.
- `UNDER LINE`: the score is below the pass line.
- `MALFORMED`: not JSON, a missing field, `judge`/`item`/`round`/`locale` not matching the path, a score that is not an integer 1–5, round folders that skip, more rounds than allowed (HELD), a `carried_from_round` that points to a missing or malformed verdict, an F, D, Q or R verdict whose `pages_viewed` names fewer page images than the booklet has pages.
- `PROTECTED`: the pull request changes a protected path, or `.github/CODEOWNERS` differs from the list. The one list is `.github/protected.yaml`: everything under `judges/` except `judges/verdicts/`, `SAFETY.md` and its translations, `tools/gate.py`, `tools/unchanged.py`, `tools/test_gate.py`, `tools/build_skills.py`, `tools/qr/check_qr.py`, `tools/qr/make_qr.py`, `.github/`, `skills/judge-*/`, `AGENTS.md`, `LICENSE`, `NOTICE.md`, `site-src/qr_addresses.yaml`, `site-src/site.yaml`, `release/assets.json`, `release/ASSETS.md`, `tools/site/check_site.py`, `site/q/`, `site/qr/`, `requirements.txt`, `tools/qr/requirements.txt`, `Makefile`, `.gitattributes`, `tools/linkcheck_allow.txt`. The gate reads the list of the pull request **and** of the base branch, so removing a line does not unprotect a path in the same pull request. One rule is the gate's alone (CODEOWNERS cannot express it): a changed or deleted tracked file under `locales/_first_pass/` is PROTECTED, a new one is not.
- `SHADOW`: the pull request adds, at the root or directly in `tools/`, a file or folder named like a module the tools import (the standard library, `yaml`, `fitz`, `pymupdf`, `markdown`, `PIL`, `numpy`, …); a `sitecustomize.py`, `usercustomize.py`, `conftest.py` or `*.pth` anywhere; or a new executable file or symlink. The gate tools themselves run with `python -I` and drop their own folder and the working directory from the module path before importing anything, so such a file cannot run inside them.

`make no-built-files` looks at the content, not only the name: a PDF (`%PDF`, whatever the name) outside `site/qr/`; a zip container (print packs, 3MF); STL (ASCII or binary), OBJ, STEP, AMF, PLY or another mesh; a font (TrueType, OpenType, WOFF, WOFF2, by signature or name); an image over 1 MB; any file over 5 MB; anything under `dist/` or `cad/out/`. A new font or raster image needs a `NOTICE.md` change in the same pull request (its source and licence), which makes it PROTECTED and so reviewed by the maintainer.

`make site-check` fails when a download link on the site is not exactly `https://github.com/<repo>/releases/latest/download/` plus **one** path segment matching `^[A-Za-z0-9][A-Za-z0-9.-]*$` that is an asset of `release/assets.json` (the URL is parsed; `..`, `/`, `%`, `?`, `#`, backslash and spaces are refused, so a name like `../../other-repo/…` cannot leave the release); on any `<base>` tag except the site's own root in `404.html`; on a meta refresh outside `site/q/`, or in `site/q/` to anything but a relative site folder; on any `javascript:`, `data:` or `vbscript:` URL; and when `site-src/episodes.json` differs from what `tools/site/collect.py` generates or `site/` from what `build_site.py` generates. `tools/release_assets.py` refuses an unsafe asset name when it writes the list and in `--check` / `--names`.

`make qr-check` fails unless `base_url` in `site-src/qr_addresses.yaml` is the site origin derived from `repo` in `.github/protected.yaml` (`https://danielsan24.github.io/stemjourney/`), `repo` in `site-src/site.yaml` is the same, and every redirect target is a relative folder of the site that exists. To rename the repository, the maintainer changes `repo` in `.github/protected.yaml` (one value), then `site-src/site.yaml`, `base_url`, and regenerates the site and the codes. Every download link on the site must be `https://github.com/danielsan24/stemjourney/releases/latest/download/<asset>` (`.venv/bin/python -I tools/gate.py addresses` prints both values; `make site-check` enforces it as above).

**What PROTECTED means.** It is a failing check, nothing more. GitHub cannot tell the maintainer from anyone else inside a workflow, so the check always fails for such a pull request. The maintainer can still merge it: by reviewing it (CODEOWNERS requires the maintainer's review on these paths when branch protection has "Require review from Code Owners" on) and merging over the red check, or by running `make gate` with `--maintainer` locally (`.venv/bin/python -I tools/gate.py check --base origin/main --maintainer`), which reports the protected files as notes. A contributor cannot make it green; a maintainer can always merge it.

### The unchanged-proof

A pull request must not change booklets it does not declare. One command, the same in CI:

```
make unchanged                 # fast mode (default)
make unchanged FULL=1          # builds every English booklet in both trees (macOS)
```

It makes a worktree of the merge base in `scratch/unchanged/` (ignored; removed at the end), snapshots both trees with `tools/unchanged.py` and compares them, skipping the booklets `tools/gate.py touched` lists. For every passed booklet and edition the snapshot records the hash of its own files, one hash over all shared build inputs and, in full mode, the hash of the built PDF with Chrome's dates (`/CreationDate`, `/ModDate`) and structure ids (`(nodeNNN)`) blanked. Two builds of the same sources give the same normalised PDF; the raw PDFs differ.

- **Fast mode**: nothing is built. When no shared build input changed, each untouched booklet's own files hash the same as on the base and the shared inputs are the same, so it is built from the same inputs. About 1 s per tree. When a shared input changed, fast mode reports every untouched booklet as UNPROVEN.
- **Full mode** (`FULL=1`; CI uses it when a shared file changed): every English booklet is built in both trees on the same machine (`macos-latest`; the PDFs embed macOS fonts). Measured: about 1.5 s per English booklet (53 s for all 36), but 2.5 to 4 minutes per localized booklet (en-US 157–193 s, it-IT 227–238 s), so the localized editions (about 150, 8 to 10 hours per tree) are not built in a pull request: the maintainer proves them before merging a shared change and says so in the review. Contributors are not expected to.

### What the pre-check enforces about safety (and what it does not)

`make check` (`tools/precheck.py`) checks some safety text by structure: the lines listed in the episode's `contract.json` `required_lines` on their pages; on page 2 the Grown-up check's under-3s line (it must say "under 3", name broken bits and say "out of reach"); cutting or sanding verbs in child-facing text without a grown-up; glass and containers without their material. It does **not** read the meaning of other safety sentences. Example from the review: deleting "never force it, and put the counter away out of reach" from a "Stop if …" sentence of LO-2's `story.md` passed the pre-check, the reading check, the en-US and it-IT builds and the gate (with hand-written verdicts). Only a judge, and the maintainer's re-run of F, would catch it. For a translation, the localization pre-check also requires every safety unit to keep at least 85 % of its first translation's length.

## Safety is always judged again by the maintainer

Whatever the verdict files say, the maintainer runs judge F again on every changed booklet before merging. A contributor's F verdict is a claim, not the decision.

## What this cannot prevent

- **A hand-written verdict.** A contributor can write a verdict file by hand, with the correct hash, a passing score and a full `pages_viewed` list, without running any judge. CI cannot tell. *Mitigates:* the maintainer runs the AI judge F again on every changed booklet, reads the evidence lines against the pages, and can re-run any other judge. *Does not:* nothing in CI.
- **A weakened safety sentence the pre-check does not cover.** See the "Stop if …" example above: with hand-written verdicts every automated check passes. *Mitigates:* the maintainer's re-run of F, reading the diff of every safety sentence. *Does not:* CI.
- **A judge that did not look.** `pages_viewed` is the judge's own statement. A judge can list every page and have read none, or read the PDF's text instead of the images. *Mitigates:* the skills' rule and the gate's count make skipping visible as a choice, not an accident. *Does not:* any check of what a model actually viewed.
- **A wrong judge.** A model judge can score a bad booklet 5, or miss a hazard. *Mitigates:* the rubrics' checklists, F run again by the maintainer (an AI judge, not a human expert), and "I built it" reports from adults who printed and used a booklet. *Does not:* no judge, model or human, proves a booklet is safe; nothing in this project has yet been built by an adult in a recorded test.
- **Nothing physical.** CI does not slice, print or build anything. A part that does not fit, a print that fails or a mechanism that jams passes every check here. *Mitigates:* the "I built it" reports. *Does not:* CI.
- **Code that CI runs from the pull request.** CI runs on `pull_request`: for a pull request from a fork, GitHub runs the pull request's own workflow file and its own code, with a read-only token and no secret. The gate tools are protected and isolated (`python -I`, SHADOW), but a pull request can still change any tool that is not protected and that CI executes: `tools/render.py`, `tools/l10n.py`, `tools/precheck.py`, `tools/reading_check.py`, `tools/linkcheck.py`, `tools/site/*`, `tools/setup_check.py`, the figure generators. Such a change can make a check pass that should fail, or print anything in a log. It can also edit the workflow, the Makefile or the gate itself: those are PROTECTED, but the PROTECTED line comes from the pull request's own gate run, so a pull request that rewrites the gate can make its own check green. *Mitigates:* code-owner review on every protected path, branch protection with required checks, the unchanged-proof (a changed build tool that changes a booklet shows as a changed artefact in full mode), and the maintainer looking, in every pull request, at: the list of changed files (any `tools/`, `templates/`, `.github/`, `Makefile` or `requirements` change), the SHARED and WARNING lines of the gate, a green check on a pull request that touches a protected file (that means the gate was changed), and new binary files. *Does not:* any check inside the pull request's own CI run.
- **A maintainer merging anyway.** The maintainer can merge over a red check, including PROTECTED. *Mitigates:* CODEOWNERS review on the protected paths, and the review history being public. *Does not:* any tool; the project trusts its maintainer.
- **Hashes prove which files, not that judging happened.** A matching `judged_hash` shows the verdict names the current files. It does not show a judge read them, or which model, prompt or rubric version was used. *Mitigates:* the maintainer's re-run of F and spot checks. *Does not:* the hash itself.
- **Shared changes in localized editions.** Within a pull request only the English editions are rebuilt for a shared change; the localized proof is the maintainer's (see above), and nothing checks that it was done.
- **The safety floor's baseline.** `locales/_first_pass/<lang>/<id>.json` holds the length each safety unit's translation started with (the 85 % safety-length floor). Changing or deleting a tracked file is PROTECTED. A **new** file is allowed (it comes with a new translation) and the gate says nothing about it: a new translation's baseline is whatever its first build recorded, so a translation that was short from the start sets a low floor. *Mitigates:* the maintainer reading a new translation's safety units against the English (judge F). *Does not:* the gate.
- **Content hidden inside a judged SVG.** A font or an image embedded in an SVG figure as base64 (`@font-face` or `<image>` with a `data:` URL) is not seen by `make no-built-files`, which looks at whole files, so it needs no `NOTICE.md` row to pass. The SVG is a judged file, so the gate asks for verdicts, and those can be hand-written (above). *Mitigates:* the maintainer reading the diff of every changed SVG, and judge L. *Does not:* any CI check.
- **Carry is stricter than the rubric.** The hash covers a whole booklet, so after any edit every required judge must run again, even one whose files did not change. This costs judge runs; it never lets a stale score through.
