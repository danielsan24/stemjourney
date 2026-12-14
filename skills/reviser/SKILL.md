---
name: reviser
description: "Independent second read of one StemJourney translation by locales/REVISER_BRIEF.md: compares every target unit with the English source, fixes it in locales/<lang>/<id>.yaml, logs each finding with its grade, and sets meta.revised when no major or critical finding is left. Use after the translator skill has finished an edition and before the judge-l10n-delta panel, when you did not translate that episode yourself."
---
# Reviser: an independent second read

**Source of truth:** `locales/REVISER_BRIEF.md`. Read it whole, with `design/L10N.md`, `locales/glossary.csv` and
`locales/TRANSLATOR_BRIEF.md`. You must not be the translator of this episode in this language.

## Inputs

- Episode `<id>`, locale `<locale>`, language `<lang>` (`locales/locales.yaml`).
- Both booklets side by side: `dist/pdf-a4/<id>.pdf` (built by `make build EP=<id>`) and
  `dist/<locale>/pdf-a4/<id>.pdf` with its page images `dist/<locale>/preview/<id>/` (built by
  `make build-locale LOCALE=<locale> EP=<id>`).

## You may write

Write only `locales/<lang>/<id>.yaml`, `locales/<lang>/shared.yaml` and your log `judges/logs/<id>/l10n_<lang>_revision.md`.
Never `content/`, never `locales/_first_pass/`, never a glossary row marked `fixed`.

## Steps

1. Read the translated booklet alone first; mark what sounds translated.
2. Unit by unit against the English: fix the `tgt`, one-line reason in the unit's `note`. Grade each finding minor,
   major or critical by the brief's table; every safety finding is critical.
3. `make build-locale LOCALE=<locale> EP=<id>` and view every page image. Compare every safety unit clause by
   clause; shorten coaching, then lists, never a safety unit.
4. Write the log: one row per finding (unit id, category, grade, before, after). English that is wrong or unclear
   goes under "For the master"; do not work around it.
5. Only when no major or critical finding is left and the build report has no `FAIL` line: set `meta.revised: true`.

## Output and next step

The revised language file and the log. The edition then goes to the `judge-l10n-delta` skill. Never run `git`
while others work in the checkout.
