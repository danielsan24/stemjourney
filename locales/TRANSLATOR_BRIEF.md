# Translator brief: one episode into one language

You translate one PASSED episode into one language. You write only `locales/<lang>/<id>.yaml` (and `locales/<lang>/shared.yaml` when a repeated string is missing). You never edit `content/`, `tools/`, `locales/_catalog/`, `locales/glossary.csv`, `locales/bilingual/` or another language's files. Other agents are translating the same episode into other languages at the same time.

Read first: `design/L10N.md` (the rules), `locales/glossary.csv` (the terms), `design/STORY_BIBLE.md` §3 (the characters' voices), and the English booklet `dist/pdf-a4/<id>.pdf` page by page, so you know what each line is doing.

## Steps

1. `P=.venv/bin/python; $P tools/l10n.py init <id> <lang>`
2. Fill `tgt` for every unit. Leave `id` and `src` alone. Leave `tgt` empty for `fx` units (sound words stay as drawn) and for units whose source is already in `shared.yaml`.
3. `$P tools/l10n.py build <id> <locale>` and read `dist/<locale>/<id>.report.txt`.
4. Look at every page in `dist/<locale>/preview/<id>/` as an image.
5. Repeat 2–4 until the report has no `FAIL` line except lines that start with `FAIL comic:` (bubble collisions belong to the layout fixer, not to you) and every page looks right. A `FAIL markup:` line means you lost or changed a tag, a file path, a list dash or a table bar: restore it. A `note number:` line means a number of the source is not in your text: check it. Then append one line to `PROGRESS.md`.

The file is YAML. Keep each `tgt` a valid YAML string: use single quotes around a one-line text and double any single quote inside it (`l''ingranaggio`), or use a `|` block for a text with several lines, as the existing units do. If the build stops with a YAML error, fix the quoting of the line it names.

Touch `workers/<id>.heartbeat` at least every 2 minutes and append a `PROGRESS.md` line at least every 15 minutes (`CLAUDE.md`).

## Rules

1. **Meaning first.** Translate what the line does in the story or the instruction, not its English word order. Nothing added, nothing dropped.
2. **Safety text** (Grown-up check, hazards, "stop and check", adult-only steps; never condensed, see the last section): same strength, same actor, same order, condition before action. You may shorten the wording around a warning. You may not shorten the warning.
3. **Glossary.** Use the term in your language's column; a row marked `fixed` is a human decision and is never changed. If a term is missing or the proposed one is wrong, use your best term and list it in your report (id, English, your term, why); the orchestrator updates the file. Names of people and of Coil never change. No brand names.
4. **The page must hold.** If the pre-check says a page overflows, trim words in the non-safety units of that page, in this order: coaching lines ("Ask, don't tell", what to expect), then lists (Needed, Nice to have), then other running text; never a safety unit (LESSONS 85). **A safety unit keeps every check step, its instruction ("must" stays an instruction, never a question or a description), the grown-up who acts and every time clause (before, after, until, while, when)** (LESSONS 83). The build FAILs when one of these is lost, or when a safety unit is shorter than 85 % of its first translation (`locales/_first_pass/<lang>/<id>.json`, written by the tool: never edit it; if the first text was itself wrong, tell the orchestrator). A comic bubble or caption whose English holds a safety word (never, must, sun, eye, hot, sharp, ...) is a safety unit too: name the object when a pronoun could be unclear, even where the English says "it" ("never point the catcher at the sun"; LESSONS 82; the tool cannot see this one). It also FAILs when a figure label is cut by its box or the figure edge: choose a shorter word or break the line with `|`. Never ask for smaller type. Note what you condensed in the unit's `note`. A row of the "If it doesn't work" box that names no hazard (for example "It stopped?") may be condensed if every action stays; a hazard, a "stop" or an adult-only line is never condensed (LESSONS 43).
5. **Labels.** A `label` unit is one line of a figure. If the pre-check says a label is much wider than the English one, look at the figure; break the line with `|` in `tgt` if it helps. If it still does not fit, write it in your report: it is a master-side fix.
6. **Markup stays.** Keep `**bold**`, `*italic*`, backticks, HTML tags, `</div>`, list dashes and table bars exactly where the source has them. Keep page numbers and file paths.
7. **Numbers and marks** follow `locales/locales.yaml`: decimal mark, division sign, quotation marks.
8. **Bubbles and captions** are short and speakable. In the bilingual edition your text is printed under the panel, so it may be a little longer than the bubble, but keep it to what the character says.
9. **Address:** speak to the child and to the grown-up in the informal singular your language uses for children's books. Use the glossary's form for "the child" (row `child`). Readers are 6 to 12: avoid any word for them that a 12-year-old finds babyish (Italian: never "bambina/bambino" for the reader; "ragazza o ragazzo").
10. **Units in a comic share context.** Translate a whole page of the comic together, so that pronouns and gender agree from line to line.

## Report

End with: units translated / total; what you condensed and where; glossary rows you proposed; labels or pages that still do not fit; anything in the English that was unclear.

**Scratch work** (helper scripts, notes, copies) goes only in `scratch/<id>/<your worker id>/`: never in a shared `scratch/<id>/` path, never in `/tmp` or a tool scratchpad. Twice, a helper script in a shared path was overwritten by another agent and run on the wrong language file (LESSONS 43, 44). **Never run `git`** (stash, checkout, reset, commit): other agents are writing at the same time, and only the orchestrator commits (LESSONS 33).

## First draft at the length of the English (LESSONS 96)

Write the first full draft of every unit at 1.0 to 1.1 times the length of the English. The first build records the length of every safety unit as its floor (85 %): a long first draft locks the safety lines long and forces cuts everywhere else.

## Safety units are never condensed (LESSONS 81, 2026-12-10)

A safety unit is any unit on an adult page (pages 2 and 3), in a Grown-up check box, in a GROWN-UP READS step, or marked `<!-- safety -->`. Never condense a safety unit to make a page fit: trim the story and non-safety lines instead (rule 4). Keep every negation of the English ("never", "must not", "only" and your language's counterparts) and every named object (sun, blade, scissors, mouth, eyes, magnets, washers, printer, glue ...). `tools/l10n.py build` FAILs a safety unit that loses one (`FAIL safety:` in the report) for episodes judged after build run 7; for the earlier ones it is a note that a reviser checks.
