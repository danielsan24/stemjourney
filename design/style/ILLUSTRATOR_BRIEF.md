# Illustrator brief (U4.4): the SVG asset library

Project root: `.`. Write only inside it.

## Goal
Build `design/style/assets.svg`: a single SVG file of `<symbol>` elements. Every booklet panel and the journey map are composed from these symbols with `<use href="…/assets.svg#id">` plus a transform. This is the visual identity of an open-source children's science programme for ages 6–12. Quality matters: judge D (visual story quality), Q (picture–part fidelity) and R (accessibility) will look at the rendered pages.

## Read first
- `design/STORY_BIBLE.md`, all of it, especially §3 (cast, three fixed visual traits each), §4 (tone), §7 (palette, line weight, panel grammar) and §8 (distinctiveness: do not drift towards any character named there).
- `templates/booklet-base.css` (the palette tokens) and `tools/render.py`. render.py inlines `<use href=".../assets.svg#id">`; check how it finds symbols so your ids and `viewBox`es work with it.

## Symbols to draw (ids are fixed; use them exactly)
Every symbol has a `viewBox` of `0 0 200 200` unless noted. The character stands on a baseline at y = 190, centred, with a soft ellipse shadow under the feet.

**Characters:** 7 poses each for Mira, Teo and Pia.
Ids follow the pattern `mira-stand, mira-point, mira-think, mira-write, mira-cheer, mira-surprised, mira-build` (the same for `teo-*` and `pia-*`):

| pose | what it shows |
|---|---|
| stand | neutral, friendly |
| point | arm out, pointing right |
| think | hand on chin; can carry a "?" |
| write | Mira writes in her Logbook; Teo draws; Pia sketches on card |
| cheer | arms up |
| surprised | leaning back, open mouth |
| build | holding a part or tool at chest height |

Each pose must keep all **three fixed visual traits** visible:
- **Mira:** sky-blue round glasses, navy/white stripes, sun-yellow Logbook.
- **Teo:** big dark curly hair puff, coral-red rain boots, magnifier on a string.
- **Pia:** dark hair with a leaf-green streak and one clip, leaf-green dungarees with pockets, a small coral hearing aid behind her left ear (visible in at least the 3/4 or side poses; in a front pose show it as a small coral shape at the ear).

**Coil the snail:** `coil-idle`, `coil-question` (antennae bent into "?"), `coil-surprised` (antennae as "!"), `coil-wait` (antennae "…"), `coil-trail` (snail with a silver trail behind). Viewbox `0 0 120 80`. The shell is sun-yellow, with ruler-like tick marks on the spiral.

**Signora Ines:** `ines-stand`, `ines-ask` (one finger up, a question gesture).

**Props:** viewbox `0 0 100 100` each.
- `prop-syringe` (needle-free), `prop-marble`, `prop-straw`, `prop-bottle`, `prop-ruler`
- `prop-printer` (a generic, unbranded box-frame FDM printer)
- `prop-map` (a folded map with circles), `prop-logbook`
- `prop-looker` (the magnifier), `prop-jug`, `prop-phone-torch` (a generic phone with a light beam)
- `prop-scissors-safe` (round-tip), `prop-tape`, `prop-rubber-band`, `prop-skewer`, `prop-cup`

**Frames and icons:**
- `frame-question`: the magnifier-shaped "Explorer's Question" frame, viewBox `0 0 400 120`. The lens is a rounded rectangle and the handle sits at the right. Leave space for text, which is not in the symbol.
- `icon-warning`: a ▲ with "!" for the Grown-up check.
- `icon-stamp-circle`: a 32 mm dashed circle for the map.
- `icon-clock`, `icon-print-hours`.
- `icon-band-6-8` and `icon-band-9-12`: two simple, distinct shapes (e.g. one seed vs. one sprout), not colour alone.
- `icon-difficulty-1`, `icon-difficulty-2`, `icon-difficulty-3`: 1–3 filled pips.
- One arc icon per arc, shown in a circle on the map:

  | id | arc | motif |
  |---|---|---|
  | `arc-1` | Hum Room | gear |
  | `arc-2` | Water Upstairs | drop |
  | `arc-3` | Stairwell | light ray and sound wave |
  | `arc-4` | Courtyard | glider |
  | `arc-5` | Kitchen Lab | sprouting bean |
  | `arc-6` | Rooftop | star and cloud |

## Style rules (from the bible §7)
- **Palette, named colours only:**

  | name | hex |
  |---|---|
  | Ink | `#1f2328` |
  | Sky | `#2f6fb0` |
  | Leaf | `#2e8b57` |
  | Sun | `#e0a100` |
  | Coral | `#d4553a` |
  | Plum | `#7a4fa3` |
  | Mist | `#59636e` |
  | Paper | `#ffffff` |

  Skin tones are allowed beyond this palette: give the three children three different, natural skin tones and define them as named tokens in the file's `<defs>` comment.
- Outline 2.2 px, Ink; detail lines 1.2 px; round caps and joins; flat fills; no gradients, no filters, no text inside character symbols.
- Friendly, simple, rounded shapes with big readable silhouettes. It must read at 25 mm tall on paper and in greyscale: give each child a distinct **silhouette** (hair puff, clip and streak, glasses and book).
- Original drawings only. Do not trace or imitate any existing character, brand or mascot. Use no outside images.

## Method: look at what you draw
1. Write the SVG with Python into `design/style/assets.svg`, generating it from a script at `design/style/build_assets.py` so it can be regenerated and edited.
2. Write a contact sheet `design/style/contact_sheet.svg` that `<use>`s every symbol in a labelled grid. Rasterise it to PNG with headless Chrome:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --screenshot=<abs path>.png --window-size=1600,2400 file://<abs path>.svg`
   Then **open the PNG with the Read tool and look at it**. Do this after each major group of symbols.
   Note: a file:// SVG that `<use>`s an external file may not resolve in Chrome. If so, build the contact sheet by inlining the symbols (copy the `<symbol>` elements into the contact sheet) and use local `#id` refs.
3. Fix what looks wrong (proportions, traits missing, unreadable at small size, a greyscale clash) and re-render. Check a greyscale version too: add a CSS `filter: grayscale(1)` in an HTML wrapper and screenshot that.
4. Iterate until it looks like a coherent, charming picture-book cast. Aim for at least 3 review passes.

## Style test (rule: checkable test)
Then write `design/style/style_test.md`. Spawn nothing. Do this:
- (a) From the bible alone, list the named colours, the line weight, the panel grammar and each protagonist's three fixed traits.
- (b) Check each of those against what you actually drew: open the contact sheet PNG.
- (c) Write a mismatch list.

Fix mismatches (at most 3 attempts) and record each attempt in the file.

## Working rules
- Every 2 minutes, overwrite `workers/il.heartbeat` with a line: `utc, step, items_done, note`. Create `workers/il.done` when finished.
- Never pass page or human text through shell command strings.
- When done, reply in at most 12 lines: symbol count, any traits you could not render, and the contact sheet PNG path.

## Additions adopted after batch 1 (evidence in proposals/ANALYSIS.md)
- **Hands.** Add `hand-open`, `hand-pinch`, `hand-grip` and `hand-point` symbols in three skin tones, with `-l` / `-r` forms, drawn at the characters' scale, so step figures and panels never paste a primitive shape as a hand (MA-1 r12 D) and every "turn", "push" and "hold" can show a hand on the thing (MC-2 r10, r11 D).
- **Holding poses.** Give each child a `hold` and a `turn` pose (arm forward, hand at bench height) so that a character who is said to operate the device is drawn operating it (MC-3 r5, r8, r11 D).
- **Line-art survival.** Every fixed trait has a line-art-only detail, checked in the line-art row of the contact sheet, before any booklet uses the symbol (MA-1 r10 R).
- **Left and right forms for every symbol.** Never rely on a negative scale (MC-1 r8 D).
- **Hide props.** A small set of neutral covers (`prop-cloth`, `prop-box-lid`, `prop-question-card`) for hiding an answer-bearing part in a panel without leaving a hole in the picture (MC-2 r16 → r17).
- **Unique ids.** Prefix every internal id (clip paths, gradients) with the symbol id; inlined SVGs share one document.
