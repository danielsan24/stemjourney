# Brief: the journey map in one language (translator and reviser)

The A3 journey map (`content/map/journey_map.svg`, built by `tools/build_map.py`) is translated string by string. Every visible string has an id in `locales/_catalog/map.yaml` (generated; never edit). The language file is `locales/<lang>/map.yaml`: `id`, `kind`, `src` (the exact English) and `tgt`. Station ids, codes (`MC-1`, `MC+1`) and station numbers never change and are not in the file.

Read first: `design/L10N.md` §5 (rules), `locales/glossary.csv` (your column), `design/STORY_BIBLE.md` §6 (the six places of Spindle Street, the arcs), the English map (`dist/pdf-a3/journey_map.pdf` or `docs/preview/journey_map.png`) and two or three booklets in your language (`dist/<locale>/pdf-a4/`) for the voice.

## What is already fixed (`note: fixed …`; never change these)
- `title.<id>` of the five built episodes (MS-1, MC-1, MC-2, MA-1, MC-3): exactly the booklet's translated title. Their `short.<id>` (MS-1, MC-2) starts as the booklet title; if it does not fit the rim, it may become a rim-only short form (rule 5).
- `topic.<code>`: the glossary row `topic.<code>`.
- `place.1`: the place name on the five booklet covers.

## Translator
1. Fill every empty `tgt`. Keep `id` and `src`.
2. **Titles** (`title.<id>`, 93 still open: 31 Core, 62 Optional) become binding: a booklet built later in your language starts from this title (`tools/l10n.py init`). Translate for meaning and for a child's ear: short, concrete, speakable, the way a children's book in your language would name the adventure. No literal word-for-word calques, no puns that only work in English, no brand names.
3. **Place names and theme sentences** (`place.2`–`place.6`, `theme.1`–`theme.6`): consistent with `place.1` and the booklets.
4. **Topic legend:** keep the glossary names as they are (`topic.*` is fixed) and translate `legend.head` and `legend.tail` in full (both meanings: the `-` code is an adventure, the `+` code a side-quest). A legend too wide for one line is set on two lines by the build.
5. **Rim titles:** a Core title that does not fit the stamp rim gets a rim-only short form: add a unit `short.<id>` (kind `short`, `src` = the English title exactly as in `title.<id>`, `tgt` = the short form; the booklet title in `title.<id>` stays). For a built episode (fixed title) this is the only allowed way.
6. **Templates:** keep the placeholders exactly: `{date}`, `{built}`, `{passed}`, `{prepared}`, `{held}` in `block.status`; `{n}` where it appears. Keep `“from 1”`'s number 1 (it explains the "from N" tag drawn next to each side-quest cluster); `tag.from` is the word drawn above that number.
7. **Check the fit:** `P=.venv/bin/python; $P tools/build_map.py --locale <locale> --out scratch/map_l10n/<locale>.svg --png scratch/map_l10n/<locale>.png --min-pt 9`. Every line starting `CHECK` must be gone: a title that is too long for the stamp rim, a key line that overflows the box, the topic legend that is wider than the page. **Shorten the words, never the type.** For a Core title that will not fit the rim, give a shorter `tgt` or a `short.<id>` unit (rule 5); write what you shortened in `note`. Look at the PNG.
8. Never write to `dist/`, `content/`, `tools/` or another language's files. Touch `workers/<your id>.heartbeat` every 2 minutes; one `PROGRESS.md` line when done.
9. Set `meta.stage: translated`. Report: strings filled, every title you shortened and why, any term you would add to the glossary.

## Reviser (a different agent; you did not translate this)
Compare `src` and `tgt` string by string. For each title: does it say what the adventure is about (read `experiments/<id>/spec.md` §1 if unsure), is it natural and speakable for a child of 6–12, is it consistent with the glossary and the booklets? Fix what is wrong directly in the file (note the old `tgt` and why in `note`), re-run the build command above (no `CHECK` line may remain), write `judges/logs/MAP/l10n_<lang>_revision.md` (what you changed and why), set `meta.revised: true` and `meta.stage: revised`.
