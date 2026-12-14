---
name: translator
description: "Translates one passed StemJourney episode into one language by locales/TRANSLATOR_BRIEF.md: fills the language file locales/<lang>/<id>.yaml from the English master, builds the edition and looks at every page. Use when an English-passed episode needs a new or updated it, fr, es or de edition, or the en-US overrides. Not for revising someone else's translation (use reviser) or judging it."
---
# Translator: one episode into one language

**Source of truth:** `locales/TRANSLATOR_BRIEF.md` (steps and the ten rules, and "Safety units are never condensed").
Read it whole, with `design/L10N.md`, `locales/glossary.csv` and `design/STORY_BIBLE.md` §3.

The English master is the only source. Translate only an episode that is passed in English (`release/INDEX.md`);
never translate from another translation, and never change `content/`.

## Inputs

- Episode `<id>`, locale `<locale>` and its language `<lang>` from `locales/locales.yaml` (en-US uses `locales/en-US/`).
- The English booklet `dist/pdf-a4/<id>.pdf`, built by `make build EP=<id>`, read page by page.

## You may write

Only `locales/<lang>/<id>.yaml`, and `locales/<lang>/shared.yaml` when a repeated string is missing. Never
`content/`, `tools/`, `locales/_catalog/`, `locales/_first_pass/`, `locales/glossary.csv`, `locales/bilingual/` or
another language. Scratch work only in `scratch/<id>/<your-id>/` (git-ignored).

## Steps

1. `.venv/bin/python tools/l10n.py init <id> <lang>`.
2. Fill every `tgt` by the brief's rules; leave `id` and `src` alone.
3. `make build-locale LOCALE=<locale> EP=<id>`; read `dist/<locale>/<id>.report.txt`.
4. View every page in `dist/<locale>/preview/<id>/` (built in step 3) as an image.
5. Repeat 2–4 until the report has no `FAIL` line except `FAIL comic:` (bubble collisions belong to the layout
   fixer, `locales/LAYOUT_BRIEF.md`) and every page looks right.

## Stop conditions and checks

- A safety unit keeps every check step, instruction, actor, negation, named object and time clause; never condense
  one to fit (the build fails it). Trim coaching lines, then lists, then other running text.
- A glossary row marked `fixed` is never changed. A missing or wrong term goes in your report.
- A label that still does not fit, or English that is unclear: report it as a master-side fix; do not work around it.

## Output

The language file, and the report the brief asks for: units translated / total, what you condensed, glossary
proposals, what still does not fit, anything unclear in the English. Then the edition goes to the `reviser` skill.
The brief's heartbeat and progress lines belong to the private run: skip them. Never run `git` while others work.
