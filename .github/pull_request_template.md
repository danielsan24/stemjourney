## What kind of change is this?

Tick one (the five kinds are described in [CONTRIBUTING.md](../CONTRIBUTING.md)).

- [ ] Wording fix (English booklet, or one word or sentence of one localized edition: CONTRIBUTING section 1)
- [ ] Translation fix or a new translation of a passed episode (CONTRIBUTING section 2)
- [ ] New locale
- [ ] Drawing or CAD fix
- [ ] New episode
- [ ] Docs or tools only (no booklet changes)

## What changed and why

<!-- Two or three plain sentences. Name the episode ids and editions, for example "LO-2, it-IT". -->

## Checklist

- [ ] `make ci` passes on my machine (the local equivalent of CI), and `make check EP=<id>` passes for every English booklet I changed.
- [ ] For every changed booklet (each episode and each edition) the verdict files are in this pull request, each with its `judged_hash`, and `make gate` passes on my machine.
- [ ] No safety sentence is weakened: nothing in a "Grown-up check" box, in `SAFETY.md` or in a safety line of a booklet says less than before.
- [ ] I did not change a rubric (`judges/JUDGES.md`, `judges/JUDGES_L10N.md`) or a pass line (`judges/pass_lines.yaml`) in the same pull request as a booklet.
- [ ] No built file is committed: no PDF (except `site/qr/`), no zip, 3MF, STL, OBJ, STEP or other mesh, no font, nothing under `dist/`, no image over 1 MB, no file over 5 MB (`make no-built-files`).
- [ ] Any outside material (text, image, font, code) has its licence stated here and is added to `NOTICE.md` (a new font or image fails CI without a `NOTICE.md` change). Or: there is none.
- [ ] No personal data: no real name of a child or a person, no email address, no photo of a face, no home path, no token.

## Verdicts (booklet changes only)

| Booklet | Rounds | `judged_hash` (`.venv/bin/python -I tools/gate.py hash <id> [--locale L]`) |
|---|---|---|
|  |  |  |

## Anything the reviewer should look at first

<!-- Optional. -->
