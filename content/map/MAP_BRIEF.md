# Map brief (U4.5): the A3 journey map

Project root: `.`. Write only inside it.

## Goal
Build the year's progress map. It is an A3 landscape poster (420 × 297 mm) that a family pins on the wall. The child marks it after each episode.

It must be:
- beautiful
- legible in greyscale
- generated from data

## Read first
- `MASTER_PROMPT.md` §6.4 U4.5 (requirements) and §6.4 U4.9 first bullet (regeneration with status)
- `map/marking_mechanics.md` and `design/GUIDANCE.md` §3.2: the chosen marking mechanic is M1+M2, a trail of discovery stamps
- `design/GUIDANCE.md` §3.2
- `design/STORY_BIBLE.md`:
  - the world: Spindle Street, six places that move outward from the basement to the rooftop
  - Coil's silver trail between circles
  - the palette and line weights
- `content/map/stations.yaml`: 36 Core stations and 62 side-quests with `branches_from`, plus the buffer weeks
- `design/style/assets.svg`, especially the symbols:
  - `arc-1`…`arc-6`
  - `icon-stamp-circle`
  - `coil-trail`
  - the character symbols
  - `icon-band-*`
  - `icon-difficulty-*`
- `tools/render.py`, which renders `map <svg> --format pdf-a3|pdf-tabloid|odt-a3` and inlines `<use href=".../assets.svg#id">`
- `tools/check_pdf.py`

## Requirements
1. **Generator.** Write `tools/build_map.py`. It reads `stations.yaml` and writes `content/map/journey_map.svg`:
   - width/height 420mm × 297mm, viewBox in mm
   - ≥ 10 mm margins
   - `<use>` of asset symbols for icons and characters; never redraw them
2. **Stations.** Each of the 36 Core stations is a 32 mm stamp circle with:
   - the episode number (e.g. "1") and a short title (≤ 4 words; abbreviate from stations.yaml)
   - the arc icon
   - the band and difficulty markers, small
3. **Path.** Coil's trail is a path connecting the stations in journey order. It is a light silver or Mist line, with each segment colourable or hatchable by the child.
4. **Arcs.** The six arcs are visible regions, each with a label (place name and theme sentence) and a distinct **hatch pattern**, so they separate in greyscale as well as by colour. Use a light tint only, so the child's drawings stay visible.
5. **Buffer weeks** appear as small rest-stop markers: a bench or flag drawn from simple shapes, labelled "rest stop".
6. **Side-quests.** The 62 Optional side-quests appear as small 12 mm dots branching off their Core station, with its id (the topic code). Keep them small and tidy, in a fan or cluster per station.
7. **Characters.** The cast stands in a corner at the start; Coil sits at the trail start.
8. **Title block.** It holds:
   - the programme title (an original, child-friendly name for the map, e.g. "The Spindle Street Discovery Trail"; no brand names)
   - a one-line instruction for the child: "After each adventure, draw what you found in its circle, then colour the trail to the next one."
   - a legend: band icons, difficulty pips, side-quest dot, rest stop, status badges
9. **Status per station** (for U4.9): built, prepared or held. Show it as a tiny badge, and design it so it is unobtrusive. Right now every station is `prepared`.
10. **Legibility:**
    - text ≥ 9 pt on A3, titles larger
    - stamp circles at least 32 mm
    - side-quest dots at least 12 mm, so a 30 mm sticker fits the 6–8 stations
    - no hazardous imagery
11. **Rendering.** Render the PNG with headless Chrome (wrap the SVG in HTML so `<use>` symbols are inlined; you can reuse `tools/render.py`'s inlining by importing it). Then **look at it with the Read tool**. Also look at a greyscale version. Iterate on layout: no overlaps, readable at A3, an attractive meandering trail. Do at least 3 review passes.
12. **Output files:**
    - `dist/pdf-a3/journey_map.pdf` via `tools/render.py map content/map/journey_map.svg --format pdf-a3`
    - verify it with `tools/check_pdf.py dist/pdf-a3/journey_map.pdf --size 420x297`
    - a preview `docs/preview/journey_map.png`
13. **Notes.** Write `map/marking_mechanics.md` covering:
    - the mechanic
    - why landscape
    - the sizes
    - how status is shown
    - the greyscale strategy

## Working rules
- Every 2 minutes, overwrite `workers/mp.heartbeat` with a line `utc, step, items_done, note`. Create `workers/mp.done` when finished.
- Never pass page text through shell commands.
- Reply in ≤ 10 lines with the files you produced and any open issue. Do not run judges; the orchestrator runs D, H, F and L afterwards.
