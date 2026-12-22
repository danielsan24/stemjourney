# Pre-review brief (stage 4): the author's own red-team pass before any official round — v2 (adopted 2026-11-20)

> Adopted 2026-11-20; the previous version is in `proposals/previous_2026-11-20/experiments/PREREVIEW_BRIEF.md`. Generator-only file.
> What changed and why: the old brief asked for "every defect the 15 judges would find" by reading 96 KB of rubrics; it took 14–68 min and still left D failing the first full panel on all five booklets and Q failing 18 times. This version (a) runs the script first so the reviewer's attention goes to what only a reader can see, (b) replaces "think like each judge" with five concrete blind tests aimed at the judges that failed first-look drafts most often (K, M, D, R, B, Q), and (c) fixes under the fixer rules so the pre-review cannot itself regress the booklet.

Project root: `.`. You are **not** a judge. You may edit the episode's files, only inside `experiments/<ID>/`, `content/<ID>/`, `dist/pdf-a4/<ID>.pdf`, `dist/preview/<ID>/`, `scratch/<ID>/<worker-id>/` (your own subfolder for scratch work, never a shared `scratch/<ID>/` path; LESSONS 31), and you write `judges/logs/<ID>/prereview.md`. Never write anything else in `judges/`, never read `judges/verdicts/` or another booklet's logs.

## Step 0 — the script (2 minutes)
```
P=.venv/bin/python
$P tools/precheck.py <ID>
$P tools/check_pdf.py dist/pdf-a4/<ID>.pdf --size 210x297
$P tools/reading_check.py <ID> --dry-run
```
Every FAIL is fixed before you read anything else. Every WARN gets one line in `prereview.md`: fixed, or why it stays. If a FAIL is a wrong regex in `contract.json`, fix the contract and say so; never loosen a check to get a pass.

## Step 1 — read
`experiments/<ID>/contract.json` and `spec.md`; `content/<ID>/premise.md`; all 14 `dist/preview/<ID>/page-*.png` (look at each with the Read tool); `experiments/<ID>/cad/print_notes.md` and `cad/out/preview/*.png`; `experiments/BUILDER_BRIEF.md` §1 (the twelve standing constraints and the tensions table); `design/GUIDANCE.md` §7.3. From `judges/JUDGES.md` read only the 5-anchor and the pitfalls of each letter (not the whole file).

## Step 2 — five blind tests (write each result in `prereview.md`)
1. **Cold build (K, Q, D).** Using only pages 2–3 and 7–10, read once and in order, as a tired parent would, list for each numbered step: which parts you pick up (by the name on pages 2–3), what you do, how you know it is done. Any step where you had to read the caption to know the action, guess an orientation, or where the picture shows a part or state the step before did not leave you with, is a defect. Then run the Try-it procedure against `cad/oracle.json`: do you get the numbers the Grown-up check tells the adult to expect? **No back and forth** (HUMAN_DIRECTIVES 24): any place where you had to turn back to an earlier page, or were told to, is a defect. Repeat what is needed on that page; never drop, shorten or weaken a safety line for it (`precheck --only flow,required`).
2. **Covered captions (D).** For each of the 20 panels, describe what happens from the drawing alone (cover the bubbles and caption). If the description does not contain the panel's one action (who does what to which object), the panel fails: add the object, the hand, the direction. Check: tails at mouths, no bubble on a face, traits present, nobody mirrored, a pointing arm on its target.
3. **Give-away (E, C, G, N).** Go through pages 1–10 and 14 in order and ask at each picture and line: "could a child now state the answer in `contract.answer.statement`, or rule out a guess?" Include titles, part names, legends, alt text, the Logbook example, the cover. Then read page 12: is the story problem solved by using the child's result, and would the ending change if the result were different?
4. **Literal science (M, G).** Read every sentence about how the mechanism works, on every page, literally and as a general statement. Is it true for each variant the child builds and each Try-this-too? Are sequences in the order of `oracle.json`? Are shape names exact? Is every number a CAD value or marked "about"?
5. **The lists (B, F, N, R).** Compare pages 2 and 3 (one text) line by line with `contract.json` (parts, counts, Needed, Nice to have), `cad/parts.json` (anything under 30 mm, thin or loaded parts in the inspection sentence) and GUIDANCE §7.3 (every standard line). Check every recovery in the fix box: no blade, no sanding, no tool outside the kit, each fit variant named, adult alternative for any stiff push. Check that every page fits 267 mm (the stop), and report each page (2, 3, 7 to 10, 13) with less than 10 % free with its mm, and which optional block would go first; 10 % is a target, not a stop, and a safety line never goes. Pages 2 and 3, and the Try this too box, must keep at least 8 % free for the longer editions (lessons 90, 97): a `free` WARN from precheck is fixed here by cutting coaching text, never a safety line.

## Step 2b — three tests added after the TRIAL-003 round-1 panel
The first version of this brief was used on the trial. It found 15 defects and still let five judges score 3. What it missed, and the test that now covers it:
6. **Verb count (D).** For every numbered step on pages 7–10, including Try it and any swap, write the verbs. More than one verb, an "and", a "then" or a letter suffix (3a) is a defect: renumber. Check that no step figure contains a character.
7. **Guess audit (G, E).** For each child: the panel where the guess is made, its exact words, whether it is worded as a guess, and whether its reason explains *how the device works*. A right guess with the mechanism in it is an answer leak even if no answer token matches. Then list every number and fact the ending uses and the page where the reader first met it; anything first met after the test is a defect. Then list each idea the booklet names and every word used for it; more than one word is a defect.
8. **Truth table (M).** For each sentence that explains the mechanism (comic, science box, tiles, Logbook), one row: the sentence × every variant the child builds → true or false, and whether that is intended. Check every distance says from where and every "no force / no push" claim is literally so.
9. **Adult-prep parity (K, N).** Open spec §7 and `print_notes.md` ("After printing", "Needs a human", any note on colour or marking) beside pages 2–3. Every action there is on page 2 or 3 with its time, and the test fit covers every fit that has a variant.

## Step 2c — six tests added after build run 7 (lesson 88)
The first rounds of EM-1, DY-3, DY-4, DY-5, CH-1, BI-1, CH-2, BI-2 and BI-3 failed on the same kinds of fault: judge B was under its line in 7 of 9, K, Q and R in 6 of 9. Each cost a fixer and a round. Run these before round 1 and fix what they find.
10. **Recovery rows (K).** List every way the build or the test can go wrong at home: a part tips or bumps, the effect does not show, it shows in the wrong direction, only one of several samples fails, a liquid reaches a part it must not, two materials behave the same. Each has a help row with an action for the grown-up. "Reprint" is a recovery only when a reprint can change the fault.
11. **Promised choices (C, G).** Every child choice that `spec.md` promises is in the essential session, for each age band, and changes what the child sees. The value a child guesses is among the values the steps let that child try. Nothing the 9–12 band decides is fixed by the booklet.
12. **Numbers after CAD (B, A).** Compare spec §8 with page 2, item by item (name, quantity, size, Needed or Nice to have). A pencil the steps need is under Needed. Grams, hours and weight limits in `spec.md`, `premise.md` and `print_notes.md` equal `cad/check_mesh.json`; part grams add up to the stated total. Every non-printed item is in HOME_KIT or has one row in `release/topup_ledger.csv`, and is a standard item named by what it is and its size (HUMAN_DIRECTIVES 31). Every substance has an amount.
13. **Picture state and order (Q, D).** Each step picture shows what the earlier steps left (a filled well stays filled; a part drawn as the CAD has it, ribs and openings included). Pictures are in step order, none twice. Every step has a picture, or the page says in words what the picture would show. Labels that tell samples apart stay in every later picture.
14. **Names before use (R, E).** Every name, nickname or sign ("the Looker", a board, a neighbour) is introduced before its first use, and every drawn person is in Who's who. No line points back to an earlier adventure by name.
15. **Another way in (R, G, M).** No result is told by colour alone. Each fine-motor step has a "hard to hold?" alternative. A space or tool a home may lack (a 12 m lane, a 1 g scale) has a fallback. The 9–12 band has one worked example, three tries with the middle value, a row that compares the result with the guess, and a sentence that names the cause.

**Two rules for the reviewer.**
- **A risk you can name is a defect you must fix.** The trial's reviewers listed "the right guess states the mechanism", "panel 12 lacks its speaker" and "pictures show one variant only" as risks to bet on, and the judges scored exactly those. Do not hand a named risk to the panel.
- **Your own fixes are new content.** Two of the trial's D items (a floating hand, a floating fist) and its R item (line-height tightened to fit page 8) were made by the pre-review. After your fixes, re-run Step 0 and repeat tests 2 and 6 on every panel and step you touched. If the orchestrator has a slot, the blind tests are run by a second agent that did not make the fixes.

## Step 3 — fix, under the fixer rules
Apply `experiments/FIXER_BRIEF_TEMPLATE.md` §2–§5 to your own fixes: one defect, one change; a page-budget line before any text is added or cut; after each change re-run the checks on what the change can touch (D ↔ E/C/G, K/R ↔ F, H ↔ R, any size or count ↔ every place in `contract.depends_on`); re-render; **look at the crop of what you changed**. Regenerate, never hand-edit generated files (`story.md` if it is generated, tables, previews).

## Step 4 — close
- Re-run Step 0. It must print `PRECHECK PASS`.
- `judges/logs/<ID>/prereview.md`: the script result before and after; the five test results; a table defect → fix → re-checked how; what you did not fix and why; **Needs a human** (slicer, physical print).
- Heartbeat every 2 minutes (`workers/<id>.heartbeat`), one `PROGRESS.md` line every 15 minutes with the time from `date -u`; `workers/<id>.done` at the end.
- Reply in ≤ 10 lines: script result, defects found per test, fixed, left open, and the three risks you would bet on.

Keep the print in its recorded tier (a fix that moves it up a tier needs the spec §8 line, BUILDER "ladders, not walls") and the booklet at exactly the pages of its plan (`tools/booklet_format.py <ID>`).
