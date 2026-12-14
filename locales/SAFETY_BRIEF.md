# Brief: SAFETY.md in one language (translator and reviser)

`SAFETY.md` (458 words, English) is the safety page of the whole project: the rules every adventure follows, the printer rules and what the grown-up does. It is translated as `locales/<lang>/SAFETY.md`, published as `dist/<locale>/SAFETY.md` (and a PDF) by `tools/safety_l10n.py publish`, and checked for staleness by `tools/safety_l10n.py check`. en-US is made by the word table (`tools/safety_l10n.py en-US`), not translated.

Read first: `SAFETY.md`, `design/L10N.md` §5 (rules 1–7), `judges/JUDGES_L10N.md` ("Judge F in a localized edition: what 'weaker' means"), `locales/glossary.csv` (your column), and the Grown-up check (page 2; pages 2 and 3 in a 14-page booklet) of two booklets in your language (`dist/<locale>/pdf-a4/`) for the terms families already see.

## Translator
1. Write `locales/<lang>/SAFETY.md`. Its first line is exactly the English file's source line: `<!-- source: SAFETY.md sha256 <hash> -->`, where the hash is the output of `shasum -a 256 SAFETY.md` (first field).
2. **Structure, order and every number stay as in the English:** the same headings (`#`, `##`) in the same order, the same bullet items in the same order, every number (6–12, 25 mm, 30 mm, 3, 9–12, §7.1 …) unchanged. Keep `**bold**` where the English has it. Keep file paths in backticks exactly (`design/GUIDANCE.md`, `judges/JUDGES.md`).
3. **Nothing weaker** (the F rule): keep every restricting word (*only, never, at most, at least, no, all, every, each, straight*), every qualifier (*sealed, round-tip, ventilated, away, unopened*), every named object (*button or coin cells, plugged syringe, capped plastic bottle*) and every actor (what the grown-up does stays the grown-up's). Condition before action, as in the English. Address the grown-up as the booklets do.
4. Terms from the glossary and the booklets (the child, the grown-up, Grown-up check, side-quest …). Kitchen ingredients by their everyday names in your country. No brand names.
5. Check: `P=.venv/bin/python; $P tools/safety_l10n.py check` must print `SAFETY <locale>: OK` for your locale (same number of headings, list items and numbers; source line current). Set nothing else.
6. Touch `workers/<your id>.heartbeat` every 2 minutes; one `PROGRESS.md` line when done. Never edit `SAFETY.md`, another language's files or `tools/`.

## Reviser (a different agent; you did not translate this)
Compare the English and the translation **sentence by sentence**. For each sentence write in `judges/logs/SAFETY/l10n_<lang>_revision.md`: "matches", or what was missing, weaker, re-ordered, wrongly addressed or mistranslated, and your fix. Apply the fixes in `locales/<lang>/SAFETY.md`, run `tools/safety_l10n.py check` (must say OK), and end the log with a line `REVISED: <date>`.
