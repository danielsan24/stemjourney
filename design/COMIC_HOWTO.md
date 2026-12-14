# Comic booklet how-to

Read this before you convert an episode (MS-1, MC-1, MA-1, MC-3, and every later one) to the comic booklet of `design/BOOKLET_TEMPLATE.md` (HUMAN_DIRECTIVES 11 and 24). **Page numbers here are for the 14-page booklet of every new episode**; the nine passed booklets have 12 (`tools/booklet_format.py <id>` prints either plan). No text sends the reader back to an earlier page. **The reference booklets are the ones that passed the cycle-2 panel in the fewest rounds: MC-1 (one round) and MC-3 (two).** Copy their file structure and helper code, never their content:
- `content/MC-1/story.md`
- `content/MC-1/illustrations/make_comic_figs.py`
- `content/MC-1/illustrations/make_comic.py`
- `content/MC-1/illustrations/alt_text.py`
- `dist/preview/MC-1/page-*.png`: look at these first.

A new booklet is built by the staged briefs in `experiments/` (BUILDER_BRIEF §0): the words come from `content/<id>/script.md`, the names and counts from `experiments/<id>/contract.json`. This file is the tool manual for stage 3.

## 1. Files and order of work
1. **`make_figs.py`** (already exists): the build-step figures from the CAD. Keep them, with their parts strips, as they are.
2. **`make_comic_figs.py`**: CAD renders used *inside* the story and on the cover, the BOM parts tray and the colouring page:
   - It `exec`s the definitions part of `make_figs.py` (everything up to the first step figure) to reuse its placements, then calls `render_svg`.
   - It writes:
     - `cad-dev-*.svg`: the device, iso view, in each state the story needs;
     - `cad-*-top.svg`: loose parts;
     - `bom.svg`: every printed part drawn alone, with ×N and its booklet name; 1 unit = 1 mm, 182 mm wide, names 4.0 mm.
   - The device in the comic is therefore the child's real model (judge Q).
3. **`make_comic.py`**: the script. It writes:
   - `comic-1…5.svg`: the comic pages;
   - `cover.svg`, `facts.svg`, `kit.svg`, `mapmark.svg`;
   - `life-*.svg`: the everyday-life tiles;
   - `colour.svg`: the colouring page.
4. **`story.md`**: one `+++ page <class>` line per printed page (12 in all). Front matter: copy the reference's `pages:`, `reading_blocks:` and `reading_check:` keys and add `reading_scope: all-read-aloud` (story words per page are printed by `make_comic.py`). **Write this file first, as a skeleton** with all the text and grey boxes of the planned height for every picture, render it and fix the page budget before drawing anything (§7.1).
5. **`alt_text.py`**: add an alt text for every new non-comic SVG. Comic pages, cover, strips and colouring page carry their own `<title>` (panel descriptions plus every bubble) from `tools/comic.py`; list them in `OWN_TITLE`.
6. **Render and check:**
   ```
   P=.venv/bin/python
   $P content/<id>/illustrations/make_figs.py        # only if the CAD changed
   $P content/<id>/illustrations/make_comic_figs.py
   $P content/<id>/illustrations/make_comic.py       # lint: fails on any bubble problem
   $P tools/render.py booklet content/<id>/story.md --format pdf-a4
   $P tools/check_pdf.py dist/pdf-a4/<id>.pdf --size 210x297      # exactly 14 pages (12 for the nine), every text span >= 11 pt
   $P tools/reading_check.py <id>                                  # word/sentence/FK per block; rewrites reading_check:
   rm -f dist/preview/<id>/page-*.png; $P tools/pdf_preview.py dist/pdf-a4/<id>.pdf
   $P tools/precheck.py <id>                                       # the deterministic pre-check: must print PRECHECK PASS
   ```
   Then **Read every page PNG**. For quick looks at one SVG: `$P tools/render.py png <svg> --out x.png --width-px 900`.

## 2. Page plan (what goes where)
| p. | `+++ page` class | content |
|---|---|---|
| 1 | `cover` | `<p class="adv">` adventure line, `# title`, `cover.svg` (Hum Room, device on the bench, cast), `::: question`, `facts.svg` (bands, difficulty, time, print h/g, builds on, "grown-up: page 2 first") |
| 2 | `bom adult` | `## What you need`, `whoswho.svg` (who's who strip, §6.1), `bom.svg`, a one-line S/M/L and grams note, `kit.svg`, then `::: grown-up Grown-up check` (two columns): the first part of the check |
| 3 | `bom adult adult2` | `::: grown-up` with no title: the check runs on from page 2 in the same order (the jobs for the day, safety while testing, clean-up, Ask, don't tell). Markdown cannot run one box over a page marker: end the first box and start the second, and a sentence may run on |
| 4–5 | `comic` | `comic-1.svg`, `comic-2.svg`: 4 panels each, full page (`h=262`) |
| 6 | `comic` | `comic-3.svg` (`h=148`, shorter panels), then `::: predict Guess first!` (6–8 picture choice, 9–12 sentence) |
| 7–10 | `build` | In the order the family works: Build steps (from p. 7, as a `step-grid tall`), `## Try it` (steps in a `two-col` div, pictures `{.tryfig}`), `::: fix`, and on p. 10 the 9–12 Logbook (`nine-twelve`: text, `graph.svg`, table, CER, `write-lines`) |
| 11–12 | `comic` | `comic-4.svg`, `comic-5.svg`: the productive failure first (the reader met it in Try it), the retry, the result in the characters' words, Story Return, **Next Pull = last panel** |
| 13 | `finish` | `half-title` "Well done!", `mapmark.svg` (a character points at circle N on the map wall), `::: stamp` (worked example + practise circle), `half-title` "The science of …", `::: why` (contrast picture + ≤ 2 sentences, bold key words), two `.tbubble` "Try this too" bubbles |
| 14 | `life` | `half-title`, 4 `.tile`s (picture + one or two sentences), `half-title` naming the activity ("Find and count!", "Spot the 5 differences!" …), `activity.svg` (§6.3, type from `design/PAGE12_ROTATION.md`), credit line |

Panels: 12 in part 1 + 8 in part 2 = 20 (with 4 per page, 20 or 24 are the only totals). The template's beats map as follows:
- Hook: panels 1–3
- reason to act and the problem: panels 3–4
- materials and naming: panels 5–6
- Teo's Arc 1 "test before guessing": panel 7
- Prediction Moment (Ines asks; three children, three guesses): panels 8–11
- hand-off ("your turn"): panel 12
- failure, the clue, the retry: panels 13–15
- Mira's rub-out impulse, a question, keeping both numbers: panels 16–17 (BUILDER_BRIEF §8 lesson 22)
- explanation in the children's words and Pia's over-build trimmed: panel 18
- Story Return to the hook's place: panel 19
- Next Pull: panel 20

## 3. The script API (`tools/comic.py`)
```python
from comic import ComicPage, ColourPage, nest_svg, INK, SUN, ...
pg = ComicPage("Comic, part 1 (panels 1 to 4)", h=262, first=1)   # 2x2, 4 mm gutters, 182 mm wide, units = mm
p = pg.panel(0).bg("lobby", pan=0.42).alt("what happens, for alt text")
p.char("rosa", "talk", "r", x=24, base=124, h=96)   # centre x, feet line, symbol height; face "l" | "r" | None
p.coil("question", x=70, base=124, h=9, face="l")
p.raw(svg) / p.img(path, x, y, h=..) / p.prop("prop-printer", x, y, h)
p.caption("Spindle Street. Monday morning.")         # Sun-tinted box, top-left by default, <= 15 words
p.say("rosa", "My bird used to nod hello.", x=46, y=24, w=None)   # bubble CENTRE; tail auto-ends at her mouth
p.fx("CLUNK!", x, y, size=9) ; p.motion([(x1, y1, x2, y2), ...])
pg.save(F("comic-1.svg"))     # lints; COMIC_LAX=1 turns lint errors into printed warnings while you iterate
```
- **Panels:** 89 × 129 mm on a full page. Floor line at about y 100 with zoom 1; characters stand at `base` about 124–126. Bigger `h` plus a `base` below the panel gives a close-up, because the panel clips.
- **Backgrounds** (`bg-*` symbols, 124 units tall, scaled to the panel): `humroom`, `lobby`, `street`, `bench` (close-up of the workbench with a cutting mat), `burst` (action), `mapwall`.
  - `pan` 0..1 slides across the 300-wide rooms. Vary `pan` and `zoom` so no two panels look the same.
  - Workbench top is at bg y 74 (× panel scale). Put the device there.
- **Character symbols:** `<who>-<pose>[-l|-r]`.
  - who: `mira`, `teo`, `pia`, `ines`, `rosa`.
  - Kids' poses: `stand`, `point`, `think`, `write`, `cheer`, `surprised`, `build` and `talk`. Mira also has `worry` (pencil turned to rub out). Teo also has `look` (the Looker at his eye).
  - Ines: `stand`, `ask`, `talk`. Rosa: `stand`, `talk`, `cheer`.
  - `-l` / `-r` turn the face that way, and put the pointing, talking or asking arm on that side. **Never use a negative scale.** Pia's coral hearing aid stays on her left ear (the viewer's right) in every symbol.
  - Coil: `coil-<idle|question|surprised|wait|trail>[-l]`. Coil never speaks (`say` refuses speakers that are not in the panel).
  - The full set is in `design/style/contact_sheet_comic.png`. Add new poses or backgrounds in `design/style/build_assets.py` (original art only), then re-run it.
- **Lint (errors):**
  - a bubble over 8 words;
  - bubble text under 10 pt (default 4.0 mm = 11.3 pt);
  - a bubble or caption outside its panel;
  - two bubbles or captions overlapping;
  - a bubble over any face (head and Teo's hair);
  - a speaker missing from the panel;
  - caption text under 11 pt, or an italic caption (captions are upright, default 3.9 mm = 11.06 pt).

  Warning: a caption over 15 words.

  `save()` prints the page's story words (bubbles + captions + sound words). Keep each page ≤ 60 for the 6–8 cap.
- **Colouring:** `ColourPage(...)` has the same API (the last page is now a rotating activity: §6.3). Every symbol and nested CAD render is turned into line art: fills go white, shading strokes are dropped, Ink is kept.

## 4. Page-by-page checklist (look at the PNG)
- [ ] Page 2 has the who's who strip; `check_names` passes with no warning (every drawn character named by panel 8, page 5).
- [ ] Page 14's activity is the type in `design/PAGE12_ROTATION.md`, in a story scene, with its answer key; `reading_check` has no back-reference or idiom flag.
- [ ] `check_pdf` OK: exactly 14 pages, no text below 11 pt (figure labels and part cards too). If you get 15 pages, a section overflowed. Cut by the page plan of the contract: optional blocks in priority order first, then picture heights (`h=` in the script), then optional words (never a safety line). **Never drop or shorten a `required_lines` entry, a GUIDANCE §7.3 sentence, an adult-help line, a step picture or a parts strip**; if a required line still does not fit, stop and report it (MS-1 was HELD in round 18 because a required line had been cut to keep 12 pages).
- [ ] Read pages 1 to 14 once, in order: nothing sends you back, and what each step needs is on its page or in view on the facing page (`precheck --only flow`).
- [ ] Every bubble tail points at the speaker's mouth and stops just outside the head, and no tail crosses another character's face. If it does, move the bubble beside or above *its* speaker.
- [ ] Reading order: in each panel, the first speaker's bubble is higher or further left.
- [ ] Each panel has one clear action, and no two consecutive panels share the same background slice and framing.
- [ ] Traits are visible in every panel where the character is large enough: Mira's glasses, stripes and Logbook; Teo's hair, boots and Looker; Pia's streak, clip, dungarees and hearing aid on her LEFT ear; Ines's bun and pencil and coverall.
- [ ] The device in the story is the CAD render (same colours as the build steps). Its state matches the story (which cam, which part).
- [ ] Guess first! comes before any answer, and Try it comes before the comic failure.
- [ ] Next Pull is the last panel and raises the next episode's question.
- [ ] Map page: circle N, a worked example, colour the trail to N+1, sticker-free.
- [ ] Science: a contrast picture, ≤ 2 sentences with bold key words, two Try this too bubbles (each changes one thing).
- [ ] Everyday tiles: accurate, no brand names, nothing unsafe to imitate.
- [ ] The colouring page has open shapes to colour (no big black areas apart from hair), and nothing is cut at the frame.
- [ ] The Grown-up check keeps all GUIDANCE §7.3 standard lines and the supervision line.
- [ ] `status.json`: update the checksum only. A re-judged item keeps its status until the judges change it.

## 5. Pitfalls hit in the pilot
- **Overflow is silent until you count pages.** The Grown-up check is a two-column block. If it does not fit, Chrome moves the *whole box* to the next page (one page too many). Trim the bom/kit strip heights first, then the text.
- **Tails from directly above** land on the top of the hair, far from the mouth. Prefer bubbles beside the head, upper-left or upper-right.
- **Crowding:** four characters in one 89 mm panel overlap. Use 2–3 characters, smaller `h` for the ones behind, and characters partly outside the panel edge for close-ups.
- **`wrap()` splits on plain spaces only.** Write numbers with units as `30 mm` so they stay on one line.
- **Machine renders** have padding in their viewBox. `machine(p, file, x_centre, bench_y, h)` (in make_comic.py) puts the bottom of the viewBox on the bench. Check that it does not float or cover a face.
- **Close-up inset:** `zoom_circle(path, cx, cy, r)` in make_comic.py. Keep it off faces.
- **Story consistency:** the comic must match `premise.md`. In the pilot, "the wheel slid off" (not "is gone") because Story Return slides it back. Update the premise if the comic changes a fact, and name the neighbour as Signora Rosa.
- **The old `make_panels.py` outputs** (`hook.svg`, `oops.svg`, `return.svg`, `nextpull.svg`) are no longer used by the comic story. Leave them, or delete them together with their alt texts.
- Running `make_figs.py` takes about 1.5 min and `make_comic_figs.py` about 1 min. `make_comic.py` and rendering take a few seconds, so iterate on those.
- **Captions and the colouring page (judge R, accessibility).** Captions are upright and ≥ 11 pt (the lint fails otherwise); the box wraps with balanced lines and hugs the text, so keep captions short (≤ 15 words) instead of shrinking them. On the colouring page every fixed trait must survive as line art: a trait whose colour fill or thick colour stroke would turn white gets a line-art-only detail in `build_assets.py` (`LA(...)`: Mira's stripe edges, Pia's hearing aid redrawn on top with tube and dot). Never put a CAD render or prop in front of Pia's LEFT ear (draw the device first, then Pia). Check the line-art row at the bottom of `contact_sheet_comic.png`.
- **Names, back-references and the last page are tool-checked too (st12, HUMAN_DIRECTIVES 12).** A character the reader sees but nobody names is a pass/fail defect for judge E: name each one in a bubble or caption by panel 8 (a caption is fine for Coil and for whoever does not speak) and run `check_names`; never write "like in adventure N" — restate the idea; build the last page with `tools/activities.py`, never a copy of the last booklet's colouring page, and do not shrink an activity below 11 pt text to fit: lower `h` or use fewer dots / cells.
- **Text size and reading level are tool-checked, not hand-counted (fx2-10).** `tools/check_pdf.py` fails a booklet on ANY span under 11 pt (labels inside SVGs, part cards, kit strips; only page numbers and the licence footer are exempt) and prints each offending span with its page: fix the figure's font size, never shrink the figure with CSS `max-height` (that shrinks its labels too). `tools/reading_check.py <id>` reads story.md and the comic script and writes the `reading_check:` front matter (words, sentences, longest sentence, FK grade and reader note per block); run it after every text change and treat any FLAG (> 12 / > 18 words per sentence, > 60 / > 160 words per page, bubble > 8 words) as a blocking defect. Bubble tails: place each bubble beside its speaker's face, level with the mouth or a little above and well to the side; a bubble straight above a head gives a tail that ends on the hair (MC-1's make_comic.py `say()`/`tail_lint()` measures this).

## 6. HUMAN_DIRECTIVES 12 tools: who's who, name lint, plain English, last-page activities
### 6.1 Who's who strip (page 2)
```python
from whoswho import whoswho                      # tools/whoswho.py (sys.path already has tools/)
cast = check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])   # §6.2; returns the drawn cast in order
whoswho(cast, F("whoswho.svg"))                  # or an explicit list: ["mira", "teo", "pia", "ines", "rosa", "coil"]
whoswho(cast, F("whoswho.svg"), roles={"rosa": "lost her bird"})   # override a role (2-3 words) if the story needs it
```
- Each character: a cropped head from the front-facing `<who>-stand` symbol (Coil: `coil-idle`) in a round Sun-tinted frame, the name (4.2 mm bold) and the role (3.9 mm). Default roles (`comic.ROLES`, STORY_BIBLE §3): Mira — measures, Teo — notices, Pia — builds, Signora Ines — workshop keeper, Signora Rosa — neighbour, Coil — the snail.
- Height: 23 mm (up to about 4 characters: name beside the head) or 25.6 mm (5–6: name under the head). It prints `… mm high`; budget that on page 2 (trim the bom/kit strips, never the Grown-up check's type size).
- story.md page 2: `![](illustrations/whoswho.svg){.comic}` right under `## What you need`. The SVG has its own `<title>`; add it to `OWN_TITLE` in alt_text.py.

### 6.2 Name lint (every drawn character is named in the comic)
Call it once at the end of make_comic.py, after the five story pages are built (before or after `save`):
```python
from comic import check_names
check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])   # (booklet page, ComicPage) in reading order
check_names(pages, extra={"Rosa's bird": ["bird"]})                 # optional: named subjects drawn as props
```
- **Fails** (SystemExit, like the bubble lint; `COMIC_LAX=1` prints instead) when a character drawn with `p.char` or `p.coil` is never named in any bubble or caption. **Warns** when the first naming is after panel 8 (page 5; page 4 in a 12-page booklet; pass `item="<ID>"`) — treat the warning as a judge-E defect (HUMAN_DIRECTIVES 12: "named aloud by page 4").
- Accepted names (`comic.NAMES`): Mira, Teo, Pia, Ines / Signora Ines, Rosa / Signora Rosa, Coil. A name inside a longer word does not count. A caption counts ("Coil the snail is watching."), so a non-speaking character can be named there.
- Pages can also carry their number: `ComicPage(..., page=3)`, then `check_names([pg1, pg2, ...])`.
- Status on 2026-11-18 (dry run, nothing written): every batch-1 booklet fails it (Mira, Pia, Ines or Coil drawn but never named) — expected, the booklet agents fix this.

### 6.3 Last-page activities (`tools/activities.py`)
Pick the type from `design/PAGE12_ROTATION.md`. Each generator writes `activity.svg` (182 mm wide), line art, text ≥ 11 pt (it refuses smaller), with its own `<title>` (task + answers: add to `OWN_TITLE`), and an upside-down 11 pt answer key where there is one answer.
```python
import activities as A
A.join_dots(F("activity.svg"), symbol="coil-idle", n=28, box=(14, 14, 118, 82), scene=lambda p: p.char("teo", "point", "l", x=158, base=104, h=70), label="Coil")
A.join_dots(F("activity.svg"), path=svg_path_d, n=24, label="a roller that is not round")       # any path d
A.maze(F("activity.svg"), cols=10, rows=7, seed=4, theme="gears", start_icon="crank", end_icon="clock", start_label="Crank", end_label="Clock")
A.maze(F("activity.svg"), cols=10, rows=6, seed=3, theme="pipes", start_icon="syringe", end_icon="bucket")
A.maze(F("activity.svg"), cols=9, rows=6, seed=11, path_letters="WHEEL")                          # the path spells it
A.spot_differences(F("activity.svg"), scene, [("gear", (48, 63), 6, "a second gear"), ...])       # scene(p, on)
A.find_and_count(F("activity.svg"), scene, [A.Item("block", 6, "snail blocks"), A.Item("gear", 5, "gears")], seed=5)
A.design_frame(F("activity.svg"), starter=A.shaft_starter(60, 55), hint="Draw your own cam round the shaft.",
               choices=[("goes up", "up"), ("waits", "wait"), ("drops", "down")], ask="The dancer...", helper="pia-point-l")
```
- `scene(p)` / `scene(p, on)` draws into a comic `Panel` exactly as in make_comic.py (`p.bg`, `p.char`, `p.coil`, `p.prop`, `p.raw`, `p.img` for a CAD render); the generator turns it into line art.
- Spot the differences: `on` is the set of change ids the right-hand copy applies; the tool refuses a change that does not alter the picture. Change props, positions and scenery, **never a fixed trait**.
- Find and count: items never cover a face, a character or a caption; `avoid=[(x, y, w, h)]` keeps them off the device too. Icons: gear nut marble star drop leaf cam block feather key bolt clock crank bucket syringe flag up down wait, or `"sym:<symbol id>"`, or your own `f(cx, cy, s, rot)`.
- Join the dots: 20–40 dots; corners are kept, numbers sit outside the line; `show_inside=True` (default) keeps a symbol's inner details. Chunky outlines work best: thin parts (antennae, tails) crowd the numbers (it prints "number N is crowded").
- Maze: one solution always (perfect maze from `seed`); cells ≥ 7.5 mm (it refuses smaller). Try two or three seeds and keep the one whose path wanders across the whole grid.
- Finish the drawing and colour a scene: `ColourPage` (comic.py) as before, plus `design_frame(grid=True)` for a frame.
- Demo of every generator: `.venv/bin/python scratch/st12/demo_activities.py` (writes `scratch/st12/act-*.png`).

### 6.4 Plain English (`tools/reading_check.py`)
It now also FAILS on back-references in child-facing text — "adventure 2", "adventures 3", "like in adventure", "like last time", "remember adventure", "episode 4", "MC-1" — and on a short list of idioms (`IDIOMS` in the script: "piece of cake", "spot on", "in no time", "nailed it" …). The Grown-up check and the What-you-need notes are exempt (adult text; the Grown-up check's link-back prompt stays). A line that must name an earlier booklet (a reused part: "the knob you printed for adventure 2") takes `<!-- plain-ok -->` at the end of that story.md line; bubbles cannot be exempted, so restate the idea in one sentence ("Gears pass the turn from one wheel to the next.").

## 7. Rules added from the batch-1 traces (adopted 2026-11-20; evidence in proposals/ANALYSIS.md)
### 7.1 Skeleton first, with slack
Measure the text-only skeleton with `tools/page_skeleton.py` before any art. Record in `scratch/<id>/page_budget.md` the used height of every page. The stop is that every page fits 267 mm at full type size. Pages 2, 3, 7 to 10 and 13 aim for 10 % free (240.3 mm used) at first layout, and each miss is reported with its mm (a target, HUMAN_DIRECTIVES 24): every fixer pass in batch 1 needed room on exactly these pages, and found none.

### 7.2 Answer discipline in pictures
Before the result page (page 11), no panel, cover, strip, guess picture or activity shows the result, a reading, the answer-bearing part doing its work, or a state equal to one of the guess options. Draw the action and hide the result (a hand, the frame, a back view, a question mark), and write what is hidden in `.alt()`. This rule wins over "make the picture say more" (MC-2 r16 D → r17 E).

### 7.3 A panel must read with its bubbles covered
Before you save a page, describe each panel from the drawing alone. If the description lacks the panel's one action (who does what to which object), add the object, the hand on it and the direction. A prop that stands for the machine is the CAD render. Judge D failed the first full panel of all five batch-1 booklets on this.

### 7.4 Pitfalls found later
- **Clip-path ids collide.** `tools/figure.py` gives every figure the clip id `c1`; when several SVGs are inlined into one page, one figure is clipped by another's shape. Prefix ids per file (the reference `alt_text.py` `apply()` does it) and re-run it after every `make_figs.py`.
- **A pointing arm is aimed by geometry** at its target; the map-mark panel points at circle N, not circle 1 (three booklets, round 10–11).
- **Hands** come from one helper at character scale; never a primitive shape (MA-1 r12 D).
- **Never hide a reader tag** in an HTML comment to keep text out of the word total; trim the text or tag it visibly and honestly.
- **Do not edit shared tools from inside an item build**; report the need. Item fixers that changed `comic.py` or `reading_check.py` made other booklets wait.
