# StemJourney commands. `make` lists them. Docs: docs/commands.md
# One setup command (make setup), one command per task. EP is an episode id (MS-1, LO-2 ...).

SHELL  := /bin/bash
VENV   ?= .venv
PY     ?= $(VENV)/bin/python
BASE   ?= origin/main
LOCALE ?=
EP     ?=
PDF     = dist/pdf-a4/$(EP).pdf

.DEFAULT_GOAL := help
.PHONY: help setup doctor need-ep need-exp render-ep check build build-locale judge-plan cad cad-check print-pack slice story figures new-episode gate gate-test unchanged codeowners skills skills-check site app app-check site-check qr qr-check assets linkcheck no-built-files ci

help:
	@echo "StemJourney commands (details: docs/commands.md)"; echo
	@printf '  %-40s %s\n' \
	 'make setup' 'create .venv (python3.12) and install requirements.txt' \
	 'make doctor' 'check Python, packages and Chrome' \
	 'make check EP=<id>' 'pre-check of one English episode (renders the PDF first when it is missing or older than a source)' \
	 'make build EP=<id>' 'render the English booklet to dist/pdf-a4/<id>.pdf, then check the PDF' \
	 'make build-locale LOCALE=<l> [EP=<id>]' 'build a localized booklet (every passed episode of the locale without EP)' \
	 'make judge-plan EP=<id>' 'which judges run in the next round' \
	 'make cad EP=<id>' 'export the CAD meshes (optional)' \
	 'make cad-check EP=<id>' 'mesh checks of the exported meshes (after make cad); result in cad/out/, WRITE=1 to update cad/check_mesh.json' \
	 'make print-pack EP=<id>' 'build dist/print/<id>/ (plates and HOW_TO_PRINT.md; runs make cad first when there are no meshes)' \
	 'make slice EP=<id>' 'slice the print pack with OrcaSlicer (install it, or set ORCA=<program>); WRITE=1 updates release/slicer.json' \
	 'make story EP=<id>' 'rewrite content/<id>/story.md from illustrations/story_src.md or story_template.md (needs the print pack: builds it)' \
	 'make figures EP=<id>' 'regenerate the comic figures (optional; they are committed)' \
	 'make new-episode EP=<id> TITLE="..."' 'write the skeleton of a new episode (id must be in design/topic_codes.yaml)' \
	 'make gate [BASE=origin/main]' 'quality gate for a pull request' \
	 'make gate-test' 'the gate'"'"'s own tests' \
	 'make unchanged [BASE=origin/main] [FULL=1]' 'proof that untouched booklets are unchanged (fast; FULL=1 builds the English ones)' \
	 'make skills' 'build the skills and their links' \
	 'make site' 'build the site' \
	 'make app' 'build the tablet and phone app into site/app/ (macOS, Chrome)' \
	 'make app-check' 'check site/app/ (part of make site-check)' \
	 'make qr' 'make and check the QR codes' \
	 'make assets [SAFETY_EN=<pdf>]' 'build the release assets (see docs/commands.md)' \
	 'make ci [BASE=origin/main]' 'the local equivalent of CI, without the booklet renders' \
	 'make linkcheck' 'check every relative link in Markdown and HTML'

# --- setup ---------------------------------------------------------------------------------------------------------
setup:
	@set -e; \
	if [ -x "$(PY)" ] && $(PY) -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))' 2>/dev/null; then :; \
	elif command -v uv >/dev/null 2>&1; then uv venv --python 3.12 $(VENV); \
	elif command -v python3.12 >/dev/null 2>&1; then python3.12 -m venv $(VENV); \
	elif python3 -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))' 2>/dev/null; then python3 -m venv $(VENV); \
	else echo "setup: Python 3.12 not found (install python3.12 or uv, see docs/commands.md)"; exit 1; fi; \
	if command -v uv >/dev/null 2>&1; then uv pip install --python $(PY) -r requirements.txt; \
	else $(PY) -m pip install --upgrade pip && $(PY) -m pip install -r requirements.txt; fi
	@$(PY) tools/setup_check.py

doctor:
	@$(PY) tools/setup_check.py

# --- one English episode -------------------------------------------------------------------------------------------
need-ep:
	@test -n "$(EP)" || { echo "give the episode: make <target> EP=MS-1"; exit 2; }
	@test -f content/$(EP)/story.md || { echo "no such episode: content/$(EP)/story.md"; exit 2; }

# the CAD targets work from stage 2A on, before there is a booklet
need-exp:
	@test -n "$(EP)" || { echo "give the episode: make <target> EP=MS-1"; exit 2; }
	@ls experiments/$(EP)/cad/*.py >/dev/null 2>&1 || { echo "no CAD source in experiments/$(EP)/cad/"; exit 2; }

render-ep: need-ep
	@mkdir -p dist/pdf-a4
	$(PY) tools/render.py booklet content/$(EP)/story.md --format pdf-a4 --out $(PDF)
	$(PY) tools/pdf_preview.py $(PDF)

check: need-ep
	@if [ ! -f $(PDF) ] || [ -n "$$(find content/$(EP) templates design tools -type f -newer $(PDF) 2>/dev/null | head -1)" ]; then \
	  $(MAKE) --no-print-directory render-ep EP=$(EP); fi
	$(PY) tools/precheck.py $(EP)
	$(PY) tools/reading_check.py $(EP) --dry-run

build: render-ep
	$(PY) tools/check_pdf.py $(PDF) --size 210x297 --id $(EP)

judge-plan: need-ep
	$(PY) tools/judge_plan.py $(EP)

# optional: the CAD model script writes experiments/<id>/cad/out/ and oracle.json; cad-check then measures the meshes.
# cad-check reads the quantities and the options (brim, minwall, flight) the judged check_mesh.json was made with, and writes its
# result to cad/out/check_mesh.json; WRITE=1 overwrites the committed cad/check_mesh.json (a judged file). CAD_ARGS="--minwall lid=0.8" wins over the recorded options.
cad: need-exp
	$(PY) experiments/$(EP)/cad/$$(ls experiments/$(EP)/cad | grep -E '^[a-z][a-z0-9_]*\.py$$' | head -1)

cad-check: need-exp
	$(PY) tools/cad_check.py $(EP) '$(shell $(PY) tools/setup_check.py --cad-qty $(EP))' $(CAD_ARGS) $(shell $(PY) tools/setup_check.py --cad-opts $(EP)) $(if $(WRITE),,--out experiments/$(EP)/cad/out/check_mesh.json)

# The plate counts a story needs (fill_story.py reads them from dist/print/<id>/HOW_TO_PRINT.md) come from the CAD meshes:
# make cad, then the 180 mm plate layout (tools/a1mini.py, with the brim parts recorded in cad/check_mesh.json), then the pack.
print-pack: need-exp
	@ls experiments/$(EP)/cad/out/*.3mf >/dev/null 2>&1 || $(MAKE) --no-print-directory cad EP=$(EP)
	$(PY) tools/a1mini.py $(EP) $(shell $(PY) tools/setup_check.py --cad-opts $(EP) | grep -o -e '--brim [^ ]*')
	$(PY) tools/print_pack.py $(EP)

# optional: needs OrcaSlicer, and the network once for the printer profiles
slice: need-exp
	@test -d dist/print/$(EP) || $(MAKE) --no-print-directory print-pack EP=$(EP)
	$(PY) tools/slice_check.py $(EP) $(if $(WRITE),--write)

# Episodes with content/<id>/illustrations/fill_story.py (story_src.md or story_template.md): story.md is written from them.
story: need-ep
	@test -f content/$(EP)/illustrations/fill_story.py || { echo "$(EP) has no illustrations/fill_story.py: edit content/$(EP)/story.md itself"; exit 2; }
	@if grep -q HOW_TO_PRINT content/$(EP)/illustrations/fill_story.py; then $(MAKE) --no-print-directory print-pack EP=$(EP) || exit 1; fi
	$(PY) content/$(EP)/illustrations/fill_story.py

new-episode:
	@test -n "$(EP)" -a -n "$(TITLE)" || { echo 'usage: make new-episode EP=MC-9 TITLE="The Title"'; exit 2; }
	$(PY) tools/new_episode.py $(EP) --title "$(TITLE)" $(if $(WEEK),--week $(WEEK)) $(if $(PLACE),--place "$(PLACE)")

figures: need-ep
	$(PY) content/$(EP)/illustrations/make_comic.py

# --- localized editions --------------------------------------------------------------------------------------------
build-locale:
	@test -n "$(LOCALE)" || { echo "give the locale: make build-locale LOCALE=it-IT [EP=MS-1]"; exit 2; }
	@list="$(EP)"; [ -n "$$list" ] || list="$$($(PY) tools/setup_check.py --passed $(LOCALE))"; \
	fail=0; for e in $$list; do echo "== $$e $(LOCALE)"; $(PY) tools/l10n.py build $$e $(LOCALE) || fail=1; done; exit $$fail

# --- the quality gate (docs/quality-gate.md). Every gate tool runs isolated (python -I): no file of the working tree
# can stand in for a module it imports.
gate:
	$(PY) -I tools/gate.py check --base $(BASE)

gate-test:
	$(PY) -I tools/test_gate.py

codeowners:
	$(PY) -I tools/gate.py codeowners --check

# The unchanged-proof. Fast mode (default): nothing is built; it proves the untouched booklets unchanged when no shared
# build input changed, and says UNPROVEN when one did. FULL=1 builds every English booklet in both trees (about 1 min
# per tree on macOS). The base tree is a git worktree inside scratch/unchanged (ignored), removed at the end.
unchanged:
	@rm -rf scratch/unchanged; git worktree prune; mkdir -p scratch/unchanged; \
	if [ -n "$(FULL)" ]; then args="--editions en"; else args="--fast"; fi; \
	st=0; \
	{ mb=$$(git merge-base $(BASE) HEAD) && \
	  git worktree add --detach scratch/unchanged/base $$mb >/dev/null 2>&1 && \
	  { [ -e scratch/unchanged/base/.venv ] || ln -s "$(abspath $(VENV))" scratch/unchanged/base/.venv; } && \
	  $(PY) -I tools/gate.py touched --base $(BASE) > scratch/unchanged/touched.txt && \
	  $(PY) -I tools/unchanged.py snapshot scratch/unchanged/head $$args && \
	  $(PY) -I tools/unchanged.py snapshot scratch/unchanged/snap-base $$args --root scratch/unchanged/base && \
	  $(PY) -I tools/unchanged.py compare scratch/unchanged/snap-base scratch/unchanged/head --touched scratch/unchanged/touched.txt; } || st=$$?; \
	git worktree remove --force scratch/unchanged/base 2>/dev/null; git worktree prune; rm -rf scratch/unchanged; exit $$st

skills:
	$(PY) tools/build_skills.py

skills-check:
	$(PY) tools/build_skills.py --check

site:
	$(PY) tools/site/build_site.py

# the tablet and phone app in site/app/ (docs/app.md)
app:
	$(PY) tools/app/build_app.py

app-check:
	$(PY) tools/app/build_app.py --check
	$(PY) -I tools/app/check_app.py

site-check:
	@mkdir -p scratch
	$(PY) tools/site/collect.py --out scratch/episodes.check.json >/dev/null
	@cmp -s scratch/episodes.check.json site-src/episodes.json || { echo "site-src/episodes.json differs from what tools/site/collect.py generates from the sources"; exit 1; }
	$(PY) tools/site/build_site.py --check
	$(PY) -I tools/release_assets.py --names
	$(PY) -I tools/site/check_site.py
	$(PY) tools/site/check_reflow.py
	@$(MAKE) --no-print-directory app-check

qr:
	$(PY) tools/qr/make_qr.py && $(PY) -I tools/qr/check_qr.py

qr-check:
	$(PY) -I tools/qr/check_qr.py

# The English safety page has no PDF in dist/: pass the one you rendered, make assets SAFETY_EN=path/to/SAFETY.pdf
# (it becomes safety-en.pdf). Without it the run lists safety-en.pdf as missing. More options: ASSET_ARGS="--version v0.1.0 --out DIR".
assets:
	$(PY) tools/release_assets.py $(if $(SAFETY_EN),--extra safety-en.pdf=$(SAFETY_EN)) $(ASSET_ARGS)

linkcheck:
	$(PY) tools/linkcheck.py

no-built-files:
	$(PY) -I .github/scripts/no_built_files.py $(BASE)

# The local equivalent of CI (.github/workflows/ci.yml), without the jobs that render booklets (make check EP=<id> and
# make build-locale for every booklet you touched; CI runs them on macOS). It installs nothing: make setup did.
ci: gate-test gate codeowners skills-check site-check qr-check linkcheck no-built-files unchanged
