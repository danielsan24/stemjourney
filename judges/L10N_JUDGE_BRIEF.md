# Brief for every judge of a localized edition (panel C2)

Your prompt gives you an **agent id**, an **episode**, a **round** `<n>`, your **judge letters** and your **locales**. Judge every locale for every letter you are given, and give each letter its own score per locale.

## What to read

1. `judges/JUDGES_L10N.md`: who judges what, the known limits, the pass rule, and the rule for judge F ("Judge F in a localized edition").
   - **T** is the section "T — Translation" there.
   - **E, F, N, R, D, Q** use their own rubric in `judges/JUDGES.md`, applied to the translated booklet and only to what the localization changed. F also uses the F rule in `JUDGES_L10N.md`.
2. **The English booklet:** `dist/pdf-a4/<id>.pdf`.
3. **For each of your locales L** (for example `it-IT`), whose language code is `<lang>` (it-IT → `it`, fr-FR → `fr`, es-ES → `es`, de-DE → `de`):
   - page images: `dist/L/preview/<id>/`
   - PDF: `dist/L/pdf-a4/<id>.pdf`
   - language file: `locales/<lang>/<id>.yaml`
4. `locales/glossary.csv`, `design/L10N.md` and `locales/bilingual/<id>.yaml`, when your letter needs them.

**Do not read** other judges' verdicts, `judges/experiments/` or `scratch/`. Scratch work of your own goes only in `scratch/<id>/<your agent id>/`; never run `git`.

**When your letters include R, D or Q, look at the pages as images.** Open every page your letter covers. Clipped or overlapping labels, and bubbles over faces, show only on the image.

Do not fail a booklet for the known limits in `JUDGES_L10N.md`.

## What to write

For **each locale and each letter**, write `judges/verdicts/<locale>/<id>/<letter>_r<n>.md`:
- the first line is `SCORE: <1-5>`; for F it is `SCORE: 5` (PASS) or `SCORE: 1` (FAIL);
- then one line `Coverage: pages viewed …; units compared …`;
- then each finding: unit id (or `—` and the page), page, severity (minor / major / critical), what is wrong, the evidence (the target text) and what would fix it.

Verdicts are JSON, `judges/verdicts/<locale>/<id>/round-<n>/<letter>.json` (docs/quality-gate.md); the `.md` form above is the one used during the original build.

Every safety finding is critical. Change no other file. Touch `workers/<agent id>.heartbeat` while you work, and delete it at the end.
