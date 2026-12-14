# Stage 3 brief: illustrations, layout, render — adopted 2026-11-20 (generator-only)

Read `experiments/BUILDER_BRIEF.md` §0–§1 first. You turn `content/<ID>/script.md` and the CAD into the **14-page booklet**. Page numbers here are for 14 pages; `$P tools/booklet_format.py <ID>` prints the plan. You own `content/<ID>/illustrations/`, `content/<ID>/story.md`, `dist/pdf-a4/<ID>.pdf`, `dist/preview/<ID>/`. You do not change the words of the script except to make a page fit, and then only by the page plan (optional blocks first; never a safety line). You do not change the CAD.

**Start condition (2026-11-30):** `judges/logs/<ID>/script_review_fixes.md` exists (stage 2C, `SCRIPT_REVIEW_BRIEF.md`). If it does not, stop and tell the orchestrator. Read it: a row marked "not fixed" is a known risk you do not make worse.

## Read
- `content/<ID>/script.md` (all of it, including `## Self-check`), `experiments/<ID>/contract.json`, `experiments/<ID>/cad/{parts,features,oracle}.json`, the CAD source's posing functions, `cad/out/preview/*.png` (look at them)
- `design/COMIC_HOWTO.md` (API, lint, pitfalls, §6 tools), `design/BOOKLET_TEMPLATE.md`, `design/PAGE12_ROTATION.md`, `design/STORY_BIBLE.md` §3 and §7, `design/style/contact_sheet_comic.png`
- `tools/figure.py`, `tools/comic.py`, `tools/whoswho.py`, `tools/activities.py`, `tools/render.py` (how `+++ page`, `:::` blocks and image classes are handled), `templates/booklet-base.css` (read-only)
- Reference booklet for file layout and the story.md syntax: `content/MC-1/` (a 12-page booklet with page pointers: copy its code, never its page order or its pointers; `story.md`, `illustrations/make_figs.py`, `make_comic_figs.py`, `make_comic.py`, `alt_text.py`) and every `dist/preview/MC-1/page-*.png`. Copy structure and helper code; never content.
- `judges/JUDGES.md`: anchors and pitfalls of D, Q and R only.

## No back and forth
**No back and forth** (HUMAN_DIRECTIVES 24; the human: "A second adult page continue from where it is everithing should flow very logically. no back and forth."). A reader reads pages 1 to 14 once, in order, and is never sent back to an earlier page: no "see page 2", no "check the list on page 3 again", no "as the Grown-up check says".
- Whatever a step needs (a safety action, a drawing, a setting, the child's own guess or number) is on the same page, or in view on the facing page (pages 2–3, 4–5, 6–7, 8–9, 10–11 and 12–13 face each other), without a pointer. Prefer the same page: a family may print single-sided.
- **Repeat, never point.** If a step needs a safety line from an earlier page, print the line again, in full, where the step is. No required safety sentence is cut, weakened, shortened or shrunk for this, and the first one stays on its page too.
- Allowed: short pointers forward, such as "Essential: up to page 13" in the adult planning text. Write "up to page 13", not a range that starts at an earlier page. `precheck --only flow` (`tools/check_pointers.py`) fails every pointer to an earlier page in the text, the pictures and the PDF.
   - A layout fix never moves a line to an earlier page than the step that needs it and leaves a pointer behind.

## Order of work (render early, then fill)
1. **Skeleton first (target: 10 minutes in).** Write `story.md` with front matter (`reading_scope: all-read-aloud` from the start), all 14 `+++ page` markers (page 2 is `+++ page bom adult`, page 3 is `+++ page bom adult adult2`, each with its own `::: grown-up` box; only the first has the title "Grown-up check") and the full text from the script, with a grey box `[[box WxH]]` of the planned size for every picture. Keep this file in your scratch folder until the pictures exist, and measure it with `tools/page_skeleton.py` (all 14 pages). If a page does not fit 267 mm at ≥ 11 pt, fix the page plan **now** (cut optional blocks in priority order, shrink planned picture heights) and record it in `scratch/<ID>/page_budget.md` (the episode's one shared scratch file; every other helper, render or note goes in `scratch/<ID>/<worker-id>/`, never a shared `scratch/<ID>/` path: LESSONS 31): for each page, used height in mm out of 267, and what was cut. A required line that does not fit is reported, never dropped. **The stop is that every page fits.** Aim for 10 % free (240.3 mm used) on pages 2, 3, 7 to 10 and 13: it is a target, and each miss is reported with its mm (HUMAN_DIRECTIVES 24). **Pages 2 and 3 (the grown-up check) leave at least 8 % free (at most 245.6 mm used): every unit there is a safety unit and the Italian edition runs about 10 % longer (lesson 90; `tools/precheck.py` group `free` WARNs below 8 %).** (MS-1 r15 F, r18 N; MC-2: every fixer pass from r10 shrank something)
2. **Technical figures from the CAD** (`make_figs.py`, `make_comic_figs.py`): build steps, Try-it pictures, parts tray (`bom.svg`), guess options, science contrast, device renders for the comic and cover.
3. **Comic pages** (`make_comic.py`): the 20 panels from the script, cover, facts, kit, map-mark, who's who, life tiles, page-14 activity. `check_names(pages, item="<ID>")` takes the booklet pages from `tools/booklet_format.py`.
4. **Fill, render, look, fix**: at least two full visual passes over all 14 page PNGs.
5. **Pre-check** and hand over.

## Rules for technical figures (judges Q and D)
1. **Every part drawn is the CAD solid, posed by the CAD's own posing function.** No hand-drawn stand-in for a printed part, no inset drawn as an overlay: an inset is a second render of the same solids from the stated face. (MC-2 r14 Q; MC-1 r7 Q)
2. **Arrows, callouts and labels take their end point from `features.json`.** For each arrow, record the gap between its tip and the target feature. (MS-1 r3, r16 Q; MC-2 r5 Q; MC-1 r8 Q)
3. **One numbered step = one change = one picture.** Each step picture shows: the parts new in this step in a strip with ×N and the page-2 name, the motion arrow on the part that moves, and the end state. Two actions are two numbered steps, never "3a / 3b" (the first version of this brief allowed that, and judge D failed the trial on it). This includes Try-it steps and a swap: one frame per action with an arrow between frames.
3a. **No characters in step figures** (STORY_BIBLE §7), not even a small onlooker; a hand in a step figure is the hand helper, cut at the wrist. `precheck --only steps` fails a character symbol on pages 7–10. (MC-2 r4, r5 D; MS-1 r8, r12 D; MA-1 r4, r10, r11 D)
4. **The part shown is the part fitted in that step**, in the state it arrives in; the assembly state of step n is the end state of step n−1 plus the new parts. (MC-2 r10 D; MC-3 r11 D)
5. **A part left out, cut away or ghosted is named in the caption** ("Foot not shown"). True occlusion only; no see-through bias. (MC-2 r15 Q; MC-1 r2 Q)
6. **Anything the text asks the child to look at is ≥ 3 mm at print size or sits in a zoom circle**; direction of turning is shown by a curved arrow with a ≥ 4 mm head on the turning part, and the hand is on the thing being turned. Hands come from one asset module at character scale. (MC-1 r8 D; MC-2 r10, r11 D; MA-1 r12 D)
7. **One numbering scheme per list**: build steps use one marker shape, Try-it steps another, callouts inside a figure a third; a callout touches its referent. (MC-2 r11 D; MA-1 r10 D)
8. **Choice options differ by shape**, not only by label; no two icons in a choice set are identical. (MC-2 r16 D)
9. **Orientation of the device is the same in every figure**, or the ends are labelled. (MC-3 r5, r7 D)
10. **Text in figures is ≥ 11 pt at print size**; set the font size in the figure, never scale a figure down with CSS. (MC-1/MA-1/MC-3 r10 R)
11. **Write `illustrations/figures.json`** as you generate (the manifest `precheck.py` checks), one entry per technical figure:
    ```json
    {"file": "step-3.svg", "page": 7, "kind": "build|try|bom|guess|science|device|inset",
     "step": "3", "parts_in_state": ["frame", "foot", "cam_a"], "parts_drawn": ["frame", "cam_a"],
     "omitted_named_in_caption": ["foot"], "new_parts": [{"id": "cam_a", "qty": 1}],
     "arrows": [{"target": "cam_a.bore", "tip_gap_mm": 0.6}], "shows_answer": false,
     "min_text_pt": 11.3, "hides": "what is hidden so the answer does not show"}
    ```

## Rules for story panels (judges D, E, C, G, R)
1. **A panel is readable with its bubbles covered**: the one action is drawn (who holds what, who looks where), and anything a bubble mentions is visible in that panel. A prop that stands for a machine part is the CAD render. (MC-2 r2 Q, r16 D; 9 D failures on 002/004/005)
2. **Answer discipline**: before `contract.answer.reveal_page`, no picture shows the result state, a reading, the answer-bearing shape doing its work, or a state equal to a guess option. Show that the mechanism exists and what the children do; hide the rest (a hand, the frame, a back view, a question mark) and write what is hidden in the panel's `.alt()`. This rule wins over "make the picture say more"; when the two pull apart, draw the action and hide the result. Check the cover, the facts strip, the who's-who roles, the guess pictures, the map-mark panel and the page-14 activity as well. (MC-2 r16 D → r17 E; MS-1 r8 D; MA-1 r13 C, D, N; MC-3 r8 G)
2a. **At most two bubbles per speaker and three per panel; no tail may pass under another bubble.** The comic lint does not catch a covered tail: look for it. A hand in a panel is attached to a drawn character (no floating fist, no floating hand with a tool); a sign or card is held by the character it belongs to. (TRIAL r1 D)
3. Bubble tails end at the speaker's mouth from beside the head; no bubble over a face; first speaker higher or further left; 2–3 characters per panel; vary `pan` and `zoom`; no two neighbouring panels with the same framing.
4. Characters keep their fixed traits in every panel and in line art; never a negative scale; Pia's hearing aid on her left ear; nothing drawn in front of it. A character is not only ever shown failing. (MC-1 r8 D; MA-1 r10 R; MC-2 r5 D)
5. A pointing arm is aimed at its target by geometry (the map-mark panel points at circle N, not circle 1). (MC-2/MA-1/MC-3 r10–r11 D)
6. Every drawn character is named by panel 8 (page 5; `check_names` with no warning); who's-who strip on page 2.
7. **Hazards in the story world have a grown-up within reach** (LESSONS 26, 25): every scene with water deeper than a basin (a pond, a rain barrel, a bath, a sink being filled), a tool or a hazard (a height, a hot or sharp thing) shows a grown-up within arm's reach, and the panel's `.alt()` says where. Page 2 or 3 names each story-world hazard the comic shows with its rule. Judge F reads the comic as modelled behaviour; a redrawn scene re-checks judge F's checklist.
8. **Words in the comic are bubbles, captions or fx** (BUILDER §1.6, LESSONS 30): any other text drawn into the art (a label on a card, a number on a sheet, a sign) is at least 12.8 pt at master scale (4.52 mm in the 182 mm comic SVG; 10 pt at the lowest bilingual scale 0.78); better, move the words into a caption. `precheck --only comic` fails any in-art `<text>` under 12.8 pt and any `make_comic.py` that sets `TAIL_MAX` above 0.9 (never loosen the tail lint to pass).

## Layout rules (judges R, N, F, B)
1. Pages 2 and 3 are generated: the parts tray from `parts.json` (name, ×N), the Needed and Nice-to-have rows from `contract.home`, the Grown-up check from the script with `{{oracle:id}}` filled from `cad/oracle.json`. Do not retype a count or a number.
2. **Line-height ≥ 1.35 in every text block, including the fix box and tables; never set a tighter line-height in an inline style to make a page fit** (the trial's stage 4 did, and judge R asked for it back). Grown-up check line-height ≥ 1.35; if the box does not fit, shorten the bom/kit strips first, then cut optional lines by priority (never a safety line); never shrink type, never cut a `required_lines` entry.
3. Regenerate previews in the same command as the PDF (`render.py … && pdf_preview.py …`) and delete stale `page-*.png` first. (MC-3 r9 B)
4. Fill the `reading_check` qualitative notes for every child block (new words and where each is first shown), including page 14 (TRIAL r1 E). `alt_text.py` covers every non-comic SVG; alt text before the reveal page does not state the answer.
5. No empty half page, no picture cut at a frame, no overlapping bubbles, no text on a busy background.

## Commands
```
P=.venv/bin/python
$P content/<ID>/illustrations/make_figs.py && $P content/<ID>/illustrations/make_comic_figs.py && $P content/<ID>/illustrations/make_comic.py
$P tools/render.py booklet content/<ID>/story.md --format pdf-a4 --out dist/pdf-a4/<ID>.pdf
$P tools/check_pdf.py dist/pdf-a4/<ID>.pdf --size 210x297
rm -f dist/preview/<ID>/page-*.png; $P tools/pdf_preview.py dist/pdf-a4/<ID>.pdf --out dist/preview/<ID>
$P tools/reading_check.py <ID>
$P tools/precheck.py <ID>
```

## The two visual passes (write the result in `scratch/<ID>/<worker-id>/visual_pass.md`)
**Pass 1, page by page:** open each PNG; for each page answer: does anything overlap, float, or get cut; is every label readable; is there a hole. Then read pages 1 to 14 once, in order, as the family would: does anything send you back, or need something that is not on its page or in view on the facing page?
**Pass 2, figure by figure against text and CAD (the audit that batch 1 ran only after the third Q failure):** for every technical figure, open the figure next to the CAD preview of each part in it and tick: part count equals the assembly state; each part's marks are on the right face; hidden parts are named; the arrow sits on its target; the step's sentence describes exactly what is drawn; the callout numbers are unique; a 6-year-old could do the step from the picture alone. For every story panel tick: readable without bubbles; nothing reveals the answer; traits present; tail at mouth.
Fix everything you tick "no", re-render, and re-look at what you changed.

## Finish
- `status.json`: steps `illustration`, `render` done with times; `checksums.pdf` = sha256 of the PDF.
- Reply in ≤ 12 lines: page count and check results, the page-budget table (used and free mm of every page except the comic pages, and each missed 10 % target with its mm), what was cut for space, every precheck WARN left and why, and the open risks for D, Q, R, E.

## Run 7 retrospective (LESSONS 76, 2026-12-10)

- **A GROWN-UP READS tag does not exempt child-addressed lines.** Steps read aloud while the child does them, and lines marked for the child ("Child:", "Say:", "Ask:", a quoted line said to the child), are held to the 6–8 cap of 12 words per sentence, whatever box they sit in. Do not move child text into a GROWN-UP READS box or a Grown-up check to pass `tools/reading_check.py`: split the sentence instead. The check FAILs for episodes judged after build run 7 (earlier ones: NOTE).
