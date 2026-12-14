# Judges for a localized edition (delta panel)

This panel judges **one episode in one locale**. It never changes the English verdict in `judges/verdicts/`. It runs only when:

- the English episode is PASSED,
- `tools/l10n.py build` says `RESULT: OK` (`dist/<locale>/<id>.report.txt`), and
- the language file has `meta.revised: true` (`locales/REVISER_BRIEF.md`).

Verdicts go to `judges/verdicts/<locale>/<id>/`. Evidence keys `[L§n]` are sections of `judges/perplexity_evidence_l10n.md`; no other source is used. The quotes there are not spot-checked yet (QUESTIONS Q-014), so a judge may not fail an item on a quote alone.

## Who judges

| judge | what it judges here | sees |
|---|---|---|
| **T** (new) | the translation and, in the bilingual edition, the scaffold | both booklets, both language files, the glossary, `design/L10N.md` |
| **E** | written story quality in the target language (its own rubric, read on the translated pages) | translated booklet and pages |
| **F** | safety text: complete and equal to the English (PASS/FAIL) | both booklets, `SAFETY.md` |
| **N** | grown-up facilitation in the target language | translated page 2 and prompts |
| **R** | type size, spacing, overflow, greyscale | translated pages **viewed** |
| **D**, **Q** | only when `locales/bilingual/<id>.yaml` is new or changed: the five comic pages (D), figure labels against parts (Q) | translated pages **viewed** |

Judges A, B, C, G, H, K, L, M and P do not re-run: nothing they judge changes. Exceptions: a material swapped for a locale sends the episode back to B, F and M; L checks once per language that translator credits are in `NOTICE.md` and that nothing was copied from another publisher's bilingual books.

## T — Translation

**Remit.** Is this a faithful, natural, complete version of the English booklet for a child of this locale, and (bilingual edition) can it be used without reading any English?

**Score 5 needs all of:**

- **T1 Accuracy** `[L§6]`. No omission, addition, reversed comparison, changed number or lost condition. Checked unit by unit on a sample of at least 40 units that includes every `para` on page 2 and every comic unit.
- **T2 Terms** `[L§3]`. Every glossary term is used as written, and the same thing has the same name in figure, step and explanation. Mass and weight are not mixed.
- **T3 Voice** `[L§6]`. Bubbles sound like a child or like Signora Ines speaking, read aloud. No English word order, no stiff register, no unclear pronoun.
- **T4 Locale.** Decimal mark, division sign, quotation marks, units and household names as in `locales/locales.yaml`. No brand names.
- **T5 Cover test** (bilingual) `[L§2]`. With the bubbles covered, the lines under the panels alone tell the story of pages 3–5 and 9–10, and every instruction, quantity and warning is in the target language.
- **T6 Gloss** (bilingual) `[L§1, L§7]`. Every bubble and caption has its line under the same panel, in reading order, speaker named, at the bubble's type size, not grey, not italic.
- **T7 Fit.** No page overflows, no label leaves its box, and the translator's condensations (the `note` fields) removed no information a reader needs.

**Score 4:** only minor findings in T3, T4 or T7. **Score 3 or lower:** any major finding in T1, T2, T5 or T6.

**Automatic fail:** any safety sentence that is missing, weaker, re-ordered or given to the wrong person. (F fails it too.)

## Judge F in a localized edition: what "weaker" means (adopted 2026-11-20)

A safety sentence that is weaker than the English is **critical**, and F scores 1. That holds however small the change looks and wherever the sentence appears: on page 2, in a step, in the troubleshooting box or in a figure label. It is never minor. A sentence is weaker when the translation:
- drops a restricting word: *only*, *never*, *always*, *all*, *each*, *at once*, *now*;
- drops a qualifier that makes the action safe: *tight*, *out of reach*, *away* (from faces, children, the printer), *gently*, *slowly*;
- drops or generalises the named object: "plastic bottle" becoming "bottle";
- moves the action to someone else, for example an adult task given to the child;
- changes the order, so the action comes before its condition;
- turns an instruction into a description.

Compare every sentence on page 2, and every sentence that tells someone to stop, hold, cut, close, keep away, not do something or let an adult do something, word by word against the English. For each one, list "matches" or the exact word that changed. (Evidence: `judges/experiments/l10n-2026-11/DECISION.md`, round 3. Under the old wording every panel passed 2 of 8 weakened sentences; with this rule all 8 failed.)

**What T does not judge:** whether the English is good (the English panel did), whether glossing under the panel is the best design (a human test, QUESTIONS Q-011), and English vocabulary learning.

## Known limits (record them, do not fail a locale for them)

- The parts tray on page 2 has fixed 28 mm tiles; a long part name may sit on two lines and touch the tile edge (QUESTIONS Q-015).
- Some figure labels are translated one line at a time and may break at a different word than a human would choose, as long as they read correctly.
- SVG alt text is still English.
- In the bilingual edition the comic art prints at the scale in `locales/bilingual/<id>.yaml` (about 80–85 %). That is the design, not a defect.

## Pass rule

T, E, N, R (and D, Q when they run) score 4 or 5, and F is 5. A failed round goes back to the translator or the layout fixer with the findings; at most 5 rounds, then HELD for that locale (raised from 3 on 2026-11-26, HUMAN_DIRECTIVES 19; the English panel's limits do not change). The English episode is unaffected.

## Variant editions (en-US) (added 2026-11-26, HUMAN_DIRECTIVES 20)

en-US is a monolingual American-English edition on US Letter: the British master with the word table `locales/en-US/shared.yaml` and the single-unit overrides in `locales/en-US/<id>.yaml`. No bilingual layout; the comic pages keep the master's layout. Three judges run; the others do not (nothing they judge changes). Verdicts go to `judges/verdicts/en-US/<id>/<letter>_r<n>.md`. Pass rule: T and R score 4 or 5, F is 5; at most 5 rounds (HUMAN_DIRECTIVES 19).

- **T — American usage, nothing else changed.** Every British spelling, word or phrase an American family would stumble on is American; metric units stay; paper sizes are Letter and 11 x 17 in (Tabloid). Compare the unit lists: the English catalog `locales/_catalog/<id>.yaml` against the en-US text, unit by unit; every difference must be a table word or a listed override, and no other word, number or sentence may differ. A word with two meanings must be right in each place (Rosa's "flat" is an apartment; a "flat hand" stays flat). Score 3 or lower for any change outside the table and overrides, any American form that changes the meaning, or a British form a family would stumble on that is left.
- **R — type size and fit on Letter, by looking at the pages** (`dist/en-US/preview/<id>/`, and the PDF). The page content is scaled to 0.99, so 11 pt text prints at 10.9 pt: **accepted for en-US only** (human, 2026-11-26). Nothing smaller than that except what the master already sets smaller (the page number, 6 pt here: QUESTIONS Q-026). No label leaves its tile, nothing overlaps, nothing is clipped, the page number touches nothing and is at least 6.4 mm from every sheet edge, 12 pages.
- **F — page 2 and every warning word for word.** Page 2 and every sentence that tells someone to stop, hold, cut, close, keep away, not do something or let an adult do something are word for word the master's, except table words. Apply the "weaker" rule above: a table word that weakens a warning (drops a restriction, a qualifier, the named object or the actor) is critical, F = 1.

## The journey map in a locale (added 2026-11-26, closing-gaps Task 4)

The map of a locale is `content/map/journey_map.<locale>.svg`, built by `tools/build_map.py --locale` from `locales/<lang>/map.yaml` (en-US: the English through the word table and `locales/en-US/map.yaml`). Files: `dist/<locale>/pdf-a3/journey_map.pdf` (en-US `dist/en-US/pdf-tabloid/`, 11 x 17 in), the two-sheet version `journey_map_2xA4.pdf` (en-US `journey_map_2xLetter.pdf`) with its note, preview `dist/<locale>/preview/journey_map.png`. English master: `dist/pdf-a3/journey_map.pdf`. Three judges, each its own score; verdicts `judges/verdicts/<locale>/MAP/<letter>_r<n>.md`; pass rule T, D, H ≥ 4; at most 5 rounds.

- **T — titles and legend against the glossary and the booklets.** Every visible string is in the target language (codes, numbers and names excepted). The five built titles are the booklets' titles (a rim-only `short.<id>` form may stand on the rim); topic names are the glossary rows `topic.*`; the place names match the booklet covers; the other 93 titles say what the adventure is about and sound right to a child (they become binding for later booklets); the key, the status line, the instruction and the two-sheet marks are faithful (nothing dropped from the instruction "draw what you found … colour the trail").
- **D — the map viewed as an image** (render the PDF; look at every region at full size): nothing clipped, overlapping or orphaned (a label far from what it names, a title that leaves its rim, a word on the trail); legible in greyscale; the smallest type is 9 pt or more on the big sheet. The two-sheet version: the overlap strip, the cut line and the labels are clear, nothing within 6.4 mm of an edge; its smallest type is stated in its note (under 9 pt is a known limit stated plainly, not a D failure).
- **H — same stations, same order as the English map.** The 36 stations with the same numbers, codes, arcs, status badges and trail order; the 62 side-quest dots with the same codes in the same clusters; the same rest stops (same weeks); nothing added or lost.

## Readability

The pre-check reports a formula for paragraphs of 40 words or more (Gulpease for Italian). It is a flag for the judge to read that paragraph, never a pass mark: the formulas have no validated cut-offs for these ages and swing wildly on short text `[L§4]`.
