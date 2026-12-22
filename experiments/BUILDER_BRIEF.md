# Builder brief (U4.6c): build one Core episode end to end — v2 (adopted 2026-11-20)

> Adopted 2026-11-20; the previous version is in `proposals/previous_2026-11-20/experiments/BUILDER_BRIEF.md`. Generator-only file: no judge reads it.
> Every rule cites the trace it answers as `(<id> rN J)` = booklet, judge round, judge letter;
> the full ledgers are in `proposals/ANALYSIS.md`.

Project root: `.`. Write only inside it, and only inside:
- `experiments/<ID>/`, `content/<ID>/`, `dist/pdf-a4/<ID>.pdf`, `dist/preview/<ID>/`, `scratch/<ID>/<worker-id>/` (scratch work goes in your own subfolder, never a shared `scratch/<ID>/` path; the one shared file is `scratch/<ID>/page_budget.md`; LESSONS 31)

Do **not** edit shared tools, templates, design documents or other episodes. If you need a change there, say so in your reply; never work around it.

## 0. How the build is organised (read this first)

One booklet is built in **four stages (and a script review between stages 2 and 3)**. Each stage has its own brief:

| stage | brief | writes | may run in parallel with |
|---|---|---|---|
| 1 Spec and contract | `STAGE1_SPEC_CONTRACT_BRIEF.md` | `spec.md`, `premise.md`, `experiments/<ID>/contract.json` | – |
| 2A CAD | `STAGE2A_CAD_BRIEF.md` | `cad/` (source, meshes, previews, `print_notes.md`, `check_mesh.json`, `oracle.json`, `parts.json`) | 2B |
| 2B Story script | `STAGE2B_STORY_BRIEF.md` | `content/<ID>/script.md` (every word of the booklet, page by page, with a page budget) | 2A |
| 2C Script review (2026-11-30) | `SCRIPT_REVIEW_BRIEF.md` | two reviewers: `judges/logs/<ID>/script_review_<set>.md`; one fixer: `script.md`, the contract, `script_review_fixes.md` | – (after 2B; stage 3 waits for it) |
| 3 Illustration and layout | `STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md` | `illustrations/`, `story.md`, the PDF, previews, `figures.json` | – |
| 4 Pre-check and self-review | `PREREVIEW_BRIEF.md` | `judges/logs/<ID>/prereview.md`, fixes | – |

The stages talk to each other **only through `contract.json`** (the single source of truth for names, counts, the answer, the guesses, the required lines and the page plan) and through the files listed above. Nothing that the contract holds is typed a second time by hand: the booklet's parts list, the Needed / Nice-to-have rows, the safety sentences and the "what to expect" numbers are written from the contract, `parts.json` and `oracle.json`, and `tools/precheck.py` fails the build when they differ.

Why this order: of the 112 failing judge scores in batch 1, 14 were a picture contradicting the CAD, 9 were one document contradicting another, and about 29 trace to a later fix contradicting something earlier (ANALYSIS §3). A contract plus a script that enforces it removes the class instead of the instance.

**Reference episodes: MC-1 and MC-3** (they passed cycle 2 in one and two rounds). Do not use MS-1 as a model: it needed the most rounds of the five (it passed later, in round 20). Read from them only what your stage brief names. Copy structure and quality bar, never content.

**Pages.** Every episode built from 2026-12-01 has **14 pages** (HUMAN_DIRECTIVES 24), and the page numbers in this brief and in the stage briefs are for 14 pages. The nine passed booklets keep 12. `tools/booklet_format.py` is the one source (`$P tools/booklet_format.py <ID>`); never work the plan out from a file's page count. `design/BOOKLET_TEMPLATE.md` gives the plan in words. The booklet is read once, from page 1 to page 14: no text sends the reader back, and a line that is needed later is **repeated** there, never pointed to. No safety line is cut, weakened or shrunk for this.

**Pages and print weight are ladders, not walls (HUMAN_DIRECTIVES 25, 2026-12-03).** Two things used to stop a build and no longer do. Nobody asks the human about either; the tools decide, and the cost is recorded.
- **Pages: 12 → 14 → 16**, decided by `tools/page_ladder.py <ID>` from the `tools/page_skeleton.py` measurement of the adult and instruction pages (stage 1, decision 6a). The smallest plan that fits is taken; when the plan below is within reach the tool asks for **one** trim pass first ("try once more"), and never a second. 14 pages cost 1 penalty point, 16 cost 2. Over 16: one round to make the experiment smaller, on your own judgement; only if that fails is the episode held. `tools/booklet_format.py <ID>` prints the plan that was decided; every page number in the briefs is for 14 pages and moves with the plan (16 pages: instructions 7–12, comic part 2 on 13–14, map 15, last page 16).
- **Print weight and time: tiers** (`tools/capcheck.py`): light ≤ 72 g and ≤ 3.6 h (0 points); medium ≤ 90 g and ≤ 5 h (1 point, a `Shrink pass:` line in spec §8); heavy ≤ 150 g and ≤ 8 h (2 points, also a `Heavy print:` line: the second shrink try and why the experiment needs this much); above that, very heavy (3 points, and the line says what would be lost by making it smaller). Design for light. Go up a tier when the experiment needs it to work well, be steady or be safe, never to save design effort. `tools/cad_check.py` prints the tier and stops only when a part fails its mesh checks or does not fit the bed.
- **What is still a wall:** safety (GUIDANCE §7, every required safety line at full size); every part fits the standard bed (220 × 220 mm, 170 mm envelope) and the episode has its 180 mm plates or its separate 180 mm design; type ≥ 11 pt and line height ≥ 1.35; the session time caps; what the child learns.
- **Judgement before questions.** An experiment must be adequate for a family at home, not perfect. When a rule of these briefs and a good experiment pull apart on a matter that is not a wall, choose what is best for the family, write one line in spec.md ("Judgement call: … because …"), and go on. A question to the human is for safety, money outside the kit, or a change to what the year teaches.


## 1. Rules that hold in every stage

**Safety rules in your prompt** (LESSONS 65): a safety rule is taken word for word from `design/GUIDANCE.md` §7. A stricter limit written in your prompt is the orchestrator's and is labelled so ("orchestrator's limit, not GUIDANCE") wherever you apply it. When the prompt and GUIDANCE §7 differ, GUIDANCE wins, and you say so in your reply (the prompt line and the GUIDANCE words). This never loosens a GUIDANCE rule.

### 1.1 The twelve standing constraints (carry them through every edit)
1. **The story needs the experiment.** The story's problem cannot be solved without the child's own test result. The contract names the result (`story_need.resolved_by`) and the page where it resolves. Re-check after any edit to pages 1, 4–6, 11–12. (MC-2 r5 E, r10 E, r17 E)
2. **No answer before the test.** Neither text nor picture, caption, alt text, cover, title, parts name, Logbook example, legend or activity page shows or names the result, or a state equal to one prediction option, on any page the child reaches before the result page. Answers for the adult live only in the Grown-up check. (MC-2 r17 E; MS-1 r7 C, r8 D; MC-1 r10 G, N; MA-1 r10 C, G, r13 C, D, N; MC-3 r8 G)
3. **Guesses are stated before the test, kept, and compared after it.** Each child's guess is different; a wrong guess is never erased (Mira starts to rub out, is asked what it taught her, keeps both). (MC-2 r5 E; MS-1 r7 E, G; MC-3 r7 C, G)
4. **One source of truth.** Names, counts, sizes, grams, hours and kit items come from `contract.json`, `parts.json`, `check_mesh.json` and `oracle.json`. (MS-1 r5, r6, r9, r13, r14 B; MA-1 r9 Q; MC-3 r9, r13 B)
5. **Pictures are generated from the CAD.** Every technical figure, inset, icon, arrow and label is placed from CAD geometry, never from a separately typed position. (MC-1 r1–r8 Q; MC-2 r1, r2, r14, r15 Q; MS-1 r3, r16 Q)
6. **One change per step, and the picture carries it**: the action (arrow on its target), the end state, and the parts new in this step with ×N. A panel is readable with its caption covered. (D failed first full panels on all five booklets)
7. **Required lines are never cut for space.** The page plan in the contract marks every line `required` or `optional`; when a page overflows, optional content goes first, then pictures shrink, and a required line that still does not fit is a build failure to report, not a silent deletion. (MS-1 r15 F, r18 N; MA-1 r5 R)
8. **Safety sentences come from the template and the parts list.** Small-parts statement, every-session inspection list, "bin broken bits", supervision, clean-up and storage lines are generated from `parts.json`; they include reused parts, optional parts and anything a fix adds. No cutting, sanding or blade use by anyone inside the session. Liquids: "plastic bottle, never glass". (MS-1 r2, r3, r7, r9, r13, r15 F; MC-2 r1, r13 F; MA-1 r14 F)
9. **Plain English, self-contained.** No idioms, no "adventure N", no "like last time". Exactly one recall of the earlier idea, as one sentence that describes the object and what it did, plus the adult link-back prompt in the Grown-up check. Never zero (judge H needs it), never a named back-reference (judges E and R forbid it). (MC-3 r13 H; MA-1 r13 E, R, r15 E, R; MC-2 r10 H, r13 H, R)
10. **Word caps are counted by script over every block the child hears**, with `reading_scope: all-read-aloud` in the front matter from the first draft: ≤ 12 words per sentence and ≤ 60 story words per page (6–8), ≤ 18 and ≤ 160 (9–12), ≤ 8 words per bubble, captions ≤ 15. (MC-1 r6, r10 E; MA-1 r11 E; MS-1 r7, r17 E)
11. **Type ≥ 11 pt upright everywhere**, labels inside figures included; Grown-up check line-height ≥ 1.35. (MC-1, MA-1, MC-3 r10 R; MA-1 r4 R)
12. **Science sentences are exact and general.** Exact shape names ("rounded triangle"), numbers from the CAD or marked "about", statements true for every activity on the page, sequences in the order the mechanism does them. (MC-2 r4 M; MA-1 r4, r13 M; MC-1 r10 M; MS-1 r10 M; MC-3 r7, r12 M)

### 1.1b Six constraints added after the TRIAL-003 round-1 panel (D 3, E 3, G 3, K 3, M 3)
The trial was built with constraints 1–12 and still failed five judges. Each rule below names the verdict that shows the gap.
13. **A guess names an option; its reason never explains the mechanism.** The child who guesses right gives a surface reason ("it is a different shape"), not the working principle; the principle is first said by a child who has just seen it, after the test. Each guess is worded as a guess ("My guess: …") and its sign or card is held by the guesser. `contract.answer.mechanism_tokens` lists the phrases; `contract.guesses[*].regex` is required. (TRIAL r1 G: the right guess stated the mechanism on page 5; r1 E: one guess looked like a result board. Rule 2 covered answers, not mechanisms, and the reviewer saw the risk and left it.)
14. **One numbered step = one action = one picture.** No "3a / 3b" inside one number, and this holds for Try-it steps, for a swap or change-over (number its sub-steps, or point back to build steps by number with an icon), and for any step a fix adds. Count the verbs. (TRIAL r1 D: a swap with about six actions in one step; build step 3 with two changes. Rule 6 said this; the stage-3 brief then allowed "two actions = two pictures (3a, 3b)" and the pre-check only looked at build steps.)
15. **No characters inside step figures; no loose hands.** Step and Try-it figures show parts, arrows and, where needed, a hand cut at the wrist from the hand helper. In story panels a hand always belongs to a drawn character. (TRIAL r1 D: a character in a Try-it picture, a floating fist and a floating hand with a rubber; STORY_BIBLE §7 and an MC-3 lesson already said so and the brief dropped it.)
16. **One word per idea, and every story number is set up before it pays off.** The contract carries a `glossary` (the chosen term and its banned synonyms) and `story_need.setups` (any limit, count or fact the resolution uses, with the page before the test where the reader first meets it). Words such as "evidence" are used only for what was observed. (TRIAL r1 E: three names for one idea; a limit that appears only after the test. r1 G: "evidence" for a guess.)
17. **Every adult action in the spec and the print notes is on page 2 or 3, with its time.** The test fit says *when* ("right after printing, so a reprint is done before session day") and covers **every** fit that has a variant, not only one; post-print clean-up, marking a single-colour scale, must-do / extra split, pause point and the keep-the-parts line are `contract.adult_prep` entries. Words are cut from pages 2–3 only after this list is complete, and never from it. (TRIAL r1 K and N: the Dancer drop test, the timing, the first-layer lip, the marker step and the pause point were in the spec or print notes and were cut to meet this brief's own 300-word budget, while the page had free space.)
18. **A science sentence is tested against every variant before it is used.** For each statement about how the mechanism works, fill one row of a truth table: the sentence × each variant the child builds (true / false / as intended). A sentence that is true of the wrong variant, or names a force that is not there, is rewritten. Distances always say from where. (TRIAL r1 M: "same distance all round" without "from the hole" is also true of the off-centre round cam's rim; "no push" is false for a cam that still holds the follower up.)

### 1.2 Decide these once, in the contract, so no judge pair pulls you apart
| tension | judges | the rule |
|---|---|---|
| Picture must be readable without its caption vs picture must not give the answer | D vs E, C, G | Before the result page, draw that a mechanism exists and what the child does to it; never the answer-bearing shape, state or reading. Hide it (lid, hand, cloth, back view, question mark) and say so in the alt text. |
| Recall the earlier adventure vs no back-references | H vs E, R | One descriptive sentence in the comic ("A gear with more teeth turns more slowly."), no number, no title; the link-back prompt stays in the adult block. |
| State what to expect vs let it surprise | K vs N, C | Expected values and tolerances go in the Grown-up check only, as a range ("about 9 to 12 mm"), never in child text before the test. |
| More help lines for the adult vs the 14-page limit | K, N, F vs layout | Pages 2 and 3 are planned at ≤ 85 % full at first layout (a target; the stop is that each page fits 267 mm at full type size, HUMAN_DIRECTIVES 24). Safety lines are never cut to fit. Required lines are in the contract; optional ones are listed in priority order. |
| Recovery wording vs the no-blade rule | K, R vs F | Every recovery is "ask a grown-up to print the S / L part" or "add / remove tape"; no trimming, sanding or scraping in the session. |
| Spare items "needed" vs "nice to have" | K vs B | Needed = the experiment fails without it. Spares go to Nice to have with the reason in three words. |
| Labels on the part vs labels off the part | D vs Q | The label is where the CAD puts the mark; make the mark bigger in the CAD rather than moving the label in the picture. |

### 1.3 Human-only evidence
There is no physical print, and a slicer only if you installed one (`make slice EP=<id>`). Never write "verified", "tested" or "printed" for a fit, a mass or a time. Write "slicer estimate" for grams and hours from `release/slicer.json`, otherwise "model estimate" and add a line in `print_notes.md` under **Needs a human** (slicer run, bench test). Add a 2-minute **adult test fit** line to the Grown-up check ("Before the session: push one pin into one hole; if tight print the L pin, if loose the S pin"). It is a `required` line in the contract. (MS-1 r5 A, r17 K, r18 N; MC-3 r1, r2 B)

### 1.4 Book-keeping
- Heartbeat: every 2 minutes overwrite `workers/<id>.heartbeat` with `utc, step, items_done, note`. Every 15 minutes append one line to `PROGRESS.md`: `[UTC] U4.6c <ID> <stage> — <what> — elapsed — ETA`. Take the elapsed time from `date -u`, never from an estimate: self-reported times in batch 1 were 3–8 times the real ones. Create `workers/<id>.done` at the end.
- `experiments/<ID>/status.json`: one flag per stage (`spec`, `contract`, `cad`, `script`, `illustration`, `render`, `precheck`), each with `started_utc` and `ended_utc`.
- In zsh use `P=.venv/bin/python; $P tools/x.py`.
- Do not run judges and never read `judges/verdicts/`.

### 1.5 Done means
`$P tools/precheck.py <ID>` prints `PRECHECK PASS` (no FAIL line), and `check_pdf`, `cad_check`, `reading_check`, the comic lint and `check_names` are clean. A stage reply lists every WARN that it left and why.

### 1.6 Translation-ready master (HUMAN_DIRECTIVES 14; episodes built from batch 2 on, batch 1 is not reopened)
Every built episode is later localized by `tools/l10n.py` without editing `content/`. Keep it possible (`design/L10N.md` §6):
- aim to leave about 10 % of the height free on every page that is mostly text (translations run 10–30 % longer); this is a target, a miss is reported in mm, and the stop is that the page fits (HUMAN_DIRECTIVES 24);
- comic text only through `Panel.say`, `caption` and `fx`; every other label is a real SVG `<text>`, never outlines;
- a box that holds a label is sized from the label (as the home-kit strip is), not fixed;
- no words on printed parts: numbers, size letters and symbols only;
- when the episode is PASSED, run `.venv/bin/python tools/l10n.py extract <id>` once and check that it lists the story pages and the labels.

### 1.7 A1 mini (HUMAN_DIRECTIVES 15, 2026-11-26)
Every printed part of every episode, in its stated print orientation and with the brim or skirt its print notes ask for, must fit the verified A1 mini printable area of 180 × 180 × 180 mm, and on the A1 mini the whole 180 mm is used (no edge margin). If the native design already fits, the episode says so ("A1 mini: native fit") and ships A1 mini plate layouts. If any part does not fit, the episode ships a separate A1 mini version ("A1 mini: separate version, fits kept", followed by the parts that differ), with its own plate layouts and fit checks, and names it in the booklet's printing note. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. The per-episode caps are checked on the reference estimate. An episode without a native fit or a separate version is not ready for judging.
- Run `$P tools/cad_check.py <ID> '{...}' [--brim part]` (it fails a part that does not fit, with the overshoot in mm) and `$P tools/a1mini.py <ID> [--brim part]` (plates in `cad/out/a1mini/`).
- The spec's printing section carries one line: `A1 mini: native fit` or `A1 mini: separate version, fits kept` followed by the parts that differ. `tools/precheck.py` group `a1mini` fails the build without it, if it says native fit while a part is over 180 mm, or if it names a separate version that the CAD module does not offer (`a1mini_build()` and `A1MINI_FITS`, `experiments/STAGE2A_CAD_BRIEF.md` §3).
- **Print pack (HUMAN_DIRECTIVES 21).** After `tools/a1mini.py`, run `$P tools/print_pack.py <ID>`: it writes `dist/print/<ID>/` with two folders of ready plates, `.3mf` only: `bed_220mm/` (the normal case: a bed of 220 x 220 mm or more, the native parts on as few plates as possible) and `bed_180mm/` (the exception: A1 mini; more plates, or the separate 180 mm design when a native part is longer than 180 mm), each with `plate_N.3mf` and `fit_variants.3mf`, plus `single_parts/*.3mf` and `HOW_TO_PRINT.md`. This folder is what a family is sent to. Page 2 or 3 of the booklet (the day-before jobs) names it once, as `dist/print/<ID>/`, with the number of plates for the 220 mm bed, and says that the folder also holds plates for a 180 mm bed; it does not name `experiments/<ID>/cad/out/`, `a1mini/` or `.stl`. `.stl` files stay in `cad/out/` only as input of the mesh checks. (The five batch-1 booklets still print the old paths; they change in the publication sweep, QUESTIONS Q-025.)
- When a part is over 180 mm, first redesign so the native part fits. If a separate version is still needed, the module offers `a1mini_build(target_mm)` and `A1MINI_FITS` (`experiments/STAGE2A_CAD_BRIEF.md` §3); `tools/cad_check.py` builds it into `cad/out/a1mini/parts/` and fails naming any fit that moved more than 0.01 mm from its native value, and `tools/a1mini.py` plates the rebuilt parts. Nothing is ever scaled.
- The figures (180 × 180 × 180 mm, no excluded area, no edge margin, 5 mm brim) live only in `tools/a1mini.py`; never type them elsewhere.

## 2. Lesson ledger (the old §8, regrouped; every item is enforced by a stage brief or by a pre-check)

| # | lesson | enforced in | by script? |
|---|---|---|---|
| 1 | Assemblies work numerically: an `assembly_checks()` assert for every "slides over", "fits through", "meshes with"; assert holes on the exported solid | 2A | CAD asserts |
| 2 | Every part ≥ 30 mm or captive; household small items sealed by the adult | 1, 2A | precheck `safety` |
| 3 | Counts add up across pages, pictures and files | contract | precheck `bom` |
| 4 | Pictures show what the text says; named features exist and are ≥ 3 mm at print size or in a zoom | 3 | precheck `figures` |
| 5 | The mechanism can do what the text claims; numbers given to the adult are what the child's procedure yields | 2A | precheck `oracle` |
| 6 | HOME_KIT names only; every tool a remedy mentions is in the kit list | 1, 2B | precheck `bom` |
| 7 | "If it doesn't work" box from the spec's failure table, one row per CAD variant | 2B | precheck `fixbox` |
| 8 | Exactly the pages of its plan: 12, 14 or 16 from the page ladder (`tools/booklet_format.py`; the nine passed booklets: 12); 20 or 24 panels | 3 | check_pdf, precheck |
| 9 | Notes tables generated (`tools/notes_table.py`), caps from `check_mesh.json` | 2A | precheck `stale` |
| 10 | No `Text()` in CAD; `cadlib.stroke_text()` only | 2A | precheck `cadsrc` |
| 11 | No bare numbers in fit geometry; fits table with ±0.15 rows; first-layer chamfer on bed-face bores; snap strain assert | 2A | precheck `cadsrc` (warn), asserts |
| 12 | Re-export after every CAD edit; previews regenerated with the PDF | 2A, 3 | precheck `fresh` |
| 13 | Children never operate the printer; "ask a grown-up to print" | 2B | precheck `safety` |
| 14 | Word cap counts every heard word | 2B | reading_check with all-read-aloud |
| 15 | Mira's rub-out impulse beat | 2B | reviewer |
| 16 | Names spoken by panel 8 (page 5); who's-who strip | 3 | `check_names` |
| 17 | After a geometry change list every sentence and figure that depends on it (`depends_on` in the contract) | all | precheck `oracle` |
| 18 | Hands are the asset-module hands; characters never mirrored; traits survive line art | 3 | reviewer |
| 19 | Constraints 13–18 (added after TRIAL-003 round 1) | 1, 2B, 3, 4 | precheck `steps` for 13–17 (guess regexes, mechanism tokens, actions per step, characters in step figures, glossary, adult prep, tightened line-height); 18 by the truth table in the pre-review |
