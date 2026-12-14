# Reviser brief: an independent second read

You did **not** translate this episode. You compare every target with its English source, fix what is wrong in `locales/<lang>/<id>.yaml`, and record what you changed. This is the "bilingual examination by a second person" step; it does not claim ISO 17100 conformity (`judges/perplexity_evidence_l10n.md` §6).

Read first: `design/L10N.md`, `locales/glossary.csv`, `locales/TRANSLATOR_BRIEF.md`, and both booklets side by side: `dist/pdf-a4/<id>.pdf` and `dist/<locale>/pdf-a4/<id>.pdf`.

## What to look for

| category | examples |
|---|---|
| **Accuracy** | a missing line, a reversed comparison, a changed number, an added claim, a lost "not" or "only if" |
| **Science terms** | a label that differs between figure, step and explanation; mass and weight mixed; an observation worded as an explanation |
| **Child-facing language** | stiff dialogue, an unclear pronoun, an unexplained word, a line that is awkward aloud, a caption that gives the answer away early |
| **Locale** | decimal mark, division sign, units, quotation marks, a household item with the wrong name, a brand name |
| **Layout** | a gloss under the wrong panel, clipped or overlapping text, a label that leaves its box |
| **Safety** | a warning that is missing, weaker, re-ordered, given to the wrong person, or harder to see than in the English |

Grade each finding **minor**, **major** or **critical**. Every safety finding is critical.

## Steps

1. Read the translated booklet alone first, aloud in your head, and mark what sounds translated.
2. Go unit by unit against the source. Fix the `tgt`; put a one-line reason in the unit's `note`.
3. Rebuild (`tools/l10n.py build`) and look at every page image. When a page overflows, shorten coaching units first, then list units, never a safety unit (LESSONS 85). A safety unit is every unit on an adult page, in a grown-up box or a GROWN-UP READS line, and every bubble or caption whose English holds a safety word. Compare each one clause by clause: every check step, the instruction, who acts, every "before / after / until / while / when", and no unclear pronoun for the hazard or the object (LESSONS 82, 83). The build FAILs a safety unit shorter than 85 % of its first translation; never edit `locales/_first_pass/`.
4. Write `judges/logs/<id>/l10n_<lang>_revision.md`: one row per finding (unit id, category, grade, before, after).
5. When no major or critical finding is left, and the build still has no `FAIL` line, set `meta.revised: true` in the language file.

You edit only `locales/<lang>/<id>.yaml`, `locales/<lang>/shared.yaml` and your log. Glossary rows marked `fixed` are human decisions: never change them, and correct a translation that departs from them.

You never edit `content/`. If the English itself is wrong or unclear, write it in your log under "For the master"; do not work around it in the translation.

**Scratch work** (helper scripts, notes, copies) goes only in `scratch/<id>/<your worker id>/`: never in a shared `scratch/<id>/` path, never in `/tmp` or a tool scratchpad. Twice, a helper script in a shared path was overwritten by another agent and run on the wrong language file (LESSONS 43, 44). **Never run `git`** (stash, checkout, reset, commit): other agents are writing at the same time, and only the orchestrator commits (LESSONS 33).
