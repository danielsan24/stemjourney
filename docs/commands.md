# Commands

One command sets the repository up, one command runs each task. Run `make` for the list.

## What you need

- Python 3.12. `make setup` finds `uv` (it then fetches Python 3.12 itself), or `python3.12`, or a `python3` that is 3.12.
- Google Chrome or Chromium, for rendering the booklets. `tools/render.py` looks for it in this order: the environment
  variable `CHROME_BIN`, Google Chrome in `/Applications` (macOS), then `google-chrome`, `google-chrome-stable`,
  `chromium`, `chromium-browser` on `PATH` (Linux). `make doctor` tells you which one it found.
- `make` (any version) and a shell.

Nothing else is installed on the machine. Python packages go into `.venv/` and are pinned in `requirements.txt`: one
environment for everything, the QR packages included (the same pins as `tools/qr/requirements.txt`, which
`tools/test_gate.py` checks). The pins were verified together: the MS-1 booklet built with them gives the same
normalised PDF as the judged one. No other target installs anything.

### Fonts: read this before you trust a layout check

The booklets are laid out with macOS system fonts (the template names Avenir Next, then Helvetica Neue, Helvetica, Arial).
No font file is in this repository. A build on Linux or Windows uses whatever fonts the system has, so its text wraps
differently, its page count can change, and its layout checks (`check_pdf.py`, the pre-check's page and size rules,
the localized "clipped label" notes) are not the ones the episode was judged with. On macOS with Chrome, a build of a
passed episode is the same document as the judged one (same page count, same text on every page, same page images).
On another system treat a build as a draft and let CI on `macos-latest` decide.

## Setup

```
make setup        # creates .venv, installs requirements.txt, then runs tools/setup_check.py
make doctor       # the same check on its own: Python version, every package imports, Chrome found
```

## One episode (English master, A4)

| Command | What it does |
|---|---|
| `make check EP=MS-1` | the pre-check: `tools/precheck.py MS-1`, then `tools/reading_check.py MS-1 --dry-run` (it measures; it never rewrites `story.md`). Renders the PDF first when `dist/pdf-a4/MS-1.pdf` is missing or older than a file under `content/MS-1/`, `templates/`, `design/` or `tools/`, because the pre-check reads the PDF and its page previews. Type `make build` then `make check`; `make check` alone never checks an old PDF. Exit 1 on a FAIL. |
| `make build EP=MS-1` | renders `content/MS-1/story.md` to `dist/pdf-a4/MS-1.pdf` (Chrome), writes the page previews to `dist/preview/MS-1/`, then `tools/check_pdf.py` (size, page count, smallest text). |
| `make judge-plan EP=MS-1` | `tools/judge_plan.py MS-1`: which judges run in the next round. A public checkout has no `judges/verdicts/` of the 36 passed episodes, so it always says "round 1: the full panel". |
| `make cad EP=MS-1` | optional: runs the episode's CAD model (`experiments/MS-1/cad/*.py`), which writes `cad/out/` meshes and `oracle.json`. |
| `make cad-check EP=MS-1` | optional, after `make cad`: `tools/cad_check.py` with the quantities and the options (`--brim`, `--minwall`, `--flight`) recorded in the committed `check_mesh.json` (`setup_check.py --cad-opts`), so it measures what the judged file measured. It writes `cad/out/check_mesh.json` (not tracked); `WRITE=1` overwrites the committed `cad/check_mesh.json`, a judged file, only when you changed the CAD on purpose. `CAD_ARGS="--minwall lid=0.8"` adds or overrides an option. |
| `make print-pack EP=MS-1` | optional: `tools/a1mini.py` (the 180 mm plates, with the brim parts of `check_mesh.json`) and `tools/print_pack.py`: writes `dist/print/MS-1/` (plates as `.3mf`, `HOW_TO_PRINT.md`). Runs `make cad` first when there are no meshes. |
| `make slice EP=<id> [WRITE=1]` | `tools/slice_check.py`: slices the ready plates on three stock printer profiles and measures grams and hours with the episode's own settings. Needs OrcaSlicer 2.5 or later (`ORCA=<program>` when it is not in /Applications); reads the printer profiles from Orca's repository once. `WRITE=1` updates `release/slicer.json`, which the site and `release/YEAR_BOM.md` use. |
| `make story EP=LO-2` | for an episode with `content/<id>/illustrations/fill_story.py` (`story_src.md` or `story_template.md`): rewrites `content/<id>/story.md`. Builds the print pack first when `fill_story.py` reads `HOW_TO_PRINT.md` (it takes the plate counts from it). Edit `story_src.md`, never `story.md`, then run this. |
| `make figures EP=MS-1` | optional: regenerates the comic figures from `make_comic.py`. They are committed, so `build` does not need it. The ids inside the comic, who's-who and panel SVGs no longer depend on the folder (they are kept from the existing file; a new file gets a hash of its path in the repository). Some files still change when regenerated: a later step adds their alt text, and a few generators make ids with `hash()` of their own. Look at `git diff --stat` and restore what you did not mean to change with `git checkout -- content/<id>/illustrations/`. `content/<id>/illustrations/make_figs.py` (the technical figures) has no make target: run it with `.venv/bin/python`, before `make figures` (the comic reads some of its files). |
| `make new-episode EP=MC-9 TITLE="..."` | `tools/new_episode.py`: writes the skeleton of a new episode (spec from the template, `status.json` as prepared, a CAD stub, premise and story stubs with TODO lines) and prints the next steps. The id must already be in `design/topic_codes.yaml`; an existing id is refused. Optional `WEEK=` and `PLACE=`. It does not register the episode in the journey map or the index. |
| `.venv/bin/python tools/contract_check.py <id> [draft.md]` | stage 1: is the contract consistent, before a PDF exists? With the draft pages it also checks required lines, prep steps, help rows and answer leaks. |

The figures (`content/<id>/illustrations/*.svg`) are part of the sources, so `make build` renders straight from the
repository. Meshes (`cad/out/`) are not in the repository; the pre-check skips the mesh groups when they are absent.

## A localized edition

```
make build-locale LOCALE=it-IT EP=MS-1     # one episode
make build-locale LOCALE=fr-FR             # every passed episode of that locale (locales/STATUS.md)
```

`LOCALE` is one of `en-US`, `it-IT`, `fr-FR`, `es-ES`, `de-DE`. It runs `tools/l10n.py build <id> <locale>`, which
writes `dist/<locale>/pdf-<paper>/<id>.pdf` and prints the localization pre-check (exit 1 on a blocking finding).
Building a whole locale takes some minutes per episode.

`build-locale` can create `locales/_first_pass/<lang>/<id>.json` (the length of each safety unit's first translation: the check that a later edit does not cut a safety sentence below 85 % of it reads it). It is a record, not a cache, and it travels with the translation: commit it when you are the one translating that episode. After building an already passed episode that has no file there (for example `MS-1` in `it-IT`), the new file is not yours to commit: leave it out (`git clean -f locales/_first_pass` removes it). The gate never counts untracked files; it names them in a `WARNING` line.

`tools/l10n.py init <id> <lang>` writes `locales/<lang>/<id>.yaml` only when its content changes; an up-to-date file is left byte for byte as it is. When it does change a file it rewrites the whole file in the tool's own YAML style, so run it only after the English master changed.

## The rest of the repository

| Command | Tool |
|---|---|
| `make gate [BASE=origin/main]` | `python -I tools/gate.py check --base $(BASE)`: the quality gate for a pull request. It counts what the branch holds in git (committed or staged) and names untracked files in a `WARNING` line. |
| `make unchanged [BASE=origin/main] [FULL=1]` | the unchanged-proof (`tools/unchanged.py`): a base worktree in `scratch/unchanged/` (removed at the end), snapshots of both trees, compare. Fast mode by default (about 3 s); `FULL=1` builds every English booklet in both trees (about 1 min per tree on macOS). |
| `make codeowners` | `tools/gate.py codeowners --check`: `.github/CODEOWNERS` lists exactly the paths of `.github/protected.yaml` |
| `make skills` | `tools/build_skills.py` |
| `make site` | `tools/site/build_site.py`. The extras page shows the cards' pictures from `site/app/`: after a new card run `.venv/bin/python tools/site/collect.py`, `make assets`, `make app`, then `make site`. |
| `make app` | `tools/app/build_app.py`: the tablet and phone app into `site/app/` from the booklet sources and `site-src/app/` (macOS and Chrome, as for the booklets; [app.md](app.md)) |
| `make app-check` | `tools/app/build_app.py --check`, then `tools/app/check_app.py` (files, links, strings in six languages, no outside address, sizes; no browser). Part of `make site-check`. |
| `make qr` | `tools/qr/make_qr.py` and `tools/qr/check_qr.py` |
| `make assets [SAFETY_EN=<pdf>] [ASSET_ARGS="..."]` | `tools/release_assets.py`. The English safety page has no PDF in `dist/`: render `SAFETY.md` the way `tools/safety_l10n.py publish` does and pass the file as `SAFETY_EN` (it becomes `safety-en.pdf`, `--extra safety-en.pdf=<path>`). Other options (`--dist`, `--out`, `--version`, `--allow-missing`, `--check`) go in `ASSET_ARGS`. |
| `make gate-test` | `tools/test_gate.py`: the gate's own tests (about 15 s) |
| `make skills-check`, `make site-check`, `make qr-check`, `make no-built-files` | the read-only checks CI runs on generated files (`build_skills.py --check`, `build_site.py --check` and `check_site.py`, `check_qr.py`, no built file added since `BASE`) |
| `make ci [BASE=origin/main]` | the local equivalent of CI: `gate-test`, `gate`, `codeowners`, `skills-check`, `site-check`, `qr-check`, `linkcheck`, `no-built-files`, `unchanged` (fast). It installs nothing and does not render: run `make check EP=<id>` and `make build-locale` for the booklets you touched; CI runs them on macOS. CI's workflow calls these same targets. |
| `make linkcheck` | `tools/linkcheck.py`: every relative link, image and `#anchor` in every Markdown and HTML file; no network |

`tools/linkcheck.py --external` also fetches `http(s)` links. `--mentions` lists paths in `code spans` that do not
exist. A known, intended case goes in `tools/linkcheck_allow.txt` (`file-glob | target-glob | reason`, reason required);
a link a reader can click and that is broken is fixed in its page, not allowed.

## Variables

`EP` episode id, `LOCALE` locale, `BASE` base ref of the gate, `PY` the Python to use (default `.venv/bin/python`),
`VENV` the virtual environment folder (default `.venv`), `CHROME_BIN` the Chrome or Chromium binary.
