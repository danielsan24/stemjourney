# locales/ — localized editions

The English master lives in `content/` and is never edited from here. This folder holds everything that turns a PASSED episode into another locale. The design and its rules are in `design/L10N.md`.

## What is where

| path | what | who edits it |
|---|---|---|
| `locales.yaml` | the locales: language pack, edition, paper, number conventions | human / orchestrator |
| `glossary.csv` | terms, one column per language; names that never change | translator proposes, human fixes |
| `_catalog/<id>.yaml` | every English text unit of an episode | **generated**, never edited |
| `<lang>/<id>.yaml` | the translation: one `tgt` per unit | translator, then reviser |
| `<lang>/shared.yaml` | strings that repeat in every booklet ("Guess first!") | translator, then reviser |
| `en-US/shared.yaml` | the British → American word table | translator |
| `bilingual/<id>.yaml` | the bilingual comic layout of an episode (scale and moved bubbles), shared by all languages | layout fixer |
| `<locale>/<id>.yaml` | optional: units a regional variant overrides | translator |
| `STATUS.md` | translated / total per episode and locale | **generated** |
| `TRANSLATOR_BRIEF.md`, `REVISER_BRIEF.md`, `LAYOUT_BRIEF.md` | the three agent briefs | — |
| `RUN_L10N.md` | the orchestrator prompt for a production run; `RUN_LOG.md` is its log | orchestrator |

Output goes to `dist/<locale>/pdf-a4/<id>.pdf` (Letter: `pdf-letter/`), with page previews in `dist/<locale>/preview/<id>/` and the pre-check in `dist/<locale>/<id>.report.txt`. The English master stays in `dist/pdf-a4/`. Build work happens in `scratch/l10n/`.

## Commands

```bash
P=.venv/bin/python
$P tools/l10n.py extract MC-1          # refresh the catalog from the English master
$P tools/l10n.py init MC-1 fr          # create or refresh locales/fr/MC-1.yaml (keeps what is translated)
$P tools/l10n.py build MC-1 fr-FR      # PDF + previews + pre-check
$P tools/l10n.py build MC-1 it-IT --edition full   # comparison: Italian in the bubbles too
$P tools/l10n.py scale MC-1            # panel scale each translated language needs (bilingual layout)
$P tools/l10n.py status                   # rewrite locales/STATUS.md
```

## One episode, one language: the steps

1. **Only PASSED episodes.** Check `experiments/<id>/status.json`.
2. `init` the language file.
3. **Translate** every unit (`TRANSLATOR_BRIEF.md`), build, and read the pre-check until it says OK.
4. **Bilingual layout** (once per episode, not per language): fix the bubbles the pre-check reports as colliding (`LAYOUT_BRIEF.md`).
5. **Revise**: a second agent that did not translate compares source and target (`REVISER_BRIEF.md`), then sets `meta.revised: true`.
6. **Judge**: the delta panel in `judges/JUDGES_L10N.md`.
7. A human who speaks the language reads it aloud once, then sets `meta.read_aloud: true`.

## Add a language or a regional variant

- **New language** (for example pt): add a row to `locales.yaml`, a column to `glossary.csv`, a `locales/pt/shared.yaml` copied from another language, then `init` each episode.
- **Regional variant** (fr-CA next to fr-FR): add a row to `locales.yaml` with `lang: fr` and its own paper and number conventions. Add `locales/fr-CA/<id>.yaml` only for units that differ.

## Current state

Which episodes exist in which locale, and at which stage: [STATUS.md](STATUS.md) (regenerate with `$P tools/l10n.py status`). What is still missing or open in the localized editions (languages without all episodes, no native read-aloud yet, English alt text): [release/GAPS.md](../release/GAPS.md), section 3.
