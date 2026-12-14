# Journey map: marking mechanics (U4.5)

Generated file: `content/map/journey_map.svg`, built by `tools/build_map.py` from
`content/map/stations.yaml`. Arc names and theme sentences come from `design/STORY_BIBLE.md` §6.
Rendered as `dist/pdf-a3/journey_map.pdf`; the preview is `docs/preview/journey_map.png`.

## The mechanic: a trail of discovery stamps (M1 + M2)
This is the option chosen after comparing three candidates (child-drawn stamps, a coloured trail, a passport with stickers); see `docs/how-this-was-made.md`, "Design analyses left out".
- **Stamp (M1).** Each Core episode is a station with a 32 mm dashed circle. At the Stamp Moment the child draws a tiny picture of what they saw in the circle. A 9–12 child may add three words instead. A home sticker of 30 mm or more fits inside the circle.
- **Trail (M2).** Coil's silver trail joins the stations in journey order. Every segment between two stations is its own outlined band, about 4 mm wide. After an episode the child colours or hatches the segment to the next station.
- **Side-quests.** Each side-quest is a 12 mm dashed dot carrying its EXP number. The dots sit in a small cluster tied to their Core station by a bold dashed stem (0.8 mm, Mist, drawn above the region hatch). Each cluster also carries a "from N" tag (a pale Sun disc, the colour of the station's number badge), so ownership never depends on which station is closest. The cluster background is tinted lightly with the owning station's arc colour and hatch (white wash, 10 % tint, the arc's hatch, an arc-coloured outline), so a cluster that sits inside another arc's region still shows whose it is, in greyscale too. The child colours a dot when they do that side-quest. Dots are optional and are never counted.
- **Season glyph.** Items whose `season` in `stations.yaml` is not `none` carry a small sun-with-thermometer glyph (sun disc with rays + thermometer with a dark column, so it reads without colour). On a Core station it sits in the marker row between the difficulty pips and the status badge (today only PL-2). On a side-quest it sits inside the dot, under the number (MS+4, MS+5, FL+5, BI+3, BI+5, PL+5). The map key reads "season: do it when the weather fits – can move to a LATER rest stop", because a seasonal item must never move before the stations it builds on. PL-2 has a 9.3 pt note, joined to station 36 by a dashed leader line: "36: do this one on a sunny, warm day – here or at the last rest stop · 6–8: walk-through". The last rest stop (weeks 46–52) is the only one after both of its prerequisites, OP-1 and EM-2. Its marker row shows both band icons, because the 6–8 path does it as a shadow-stick walk-through (`design/JOURNEY.md` §4), so the 6–8 trail has no gap. The glyph is drawn from simple shapes in `draw_season()`; the note text and extra band live in `SEASON_NOTE` / `EXTRA_BANDS` in the generator.
- **Rest stops.** Each run of buffer weeks is a bench with a flag, labelled "rest stop · week(s) N". The trail detours through the bench on a short stalk that leaves the trail in the gap between two stations, so a week off is part of the journey, not a gap in it. The key calls it a rest stop "(catch up, repeat, side-quest or seasonal stop)". The stalk runs between the curved titles (bench above a row) or between the arc icon and the lifted number badge (bench below a row), so no title, badge or icon sits on the trail. The last rest stop (weeks 46–52) ends the trail, and Coil waits there, closing the story that starts with Coil at "start here".
- **No rewards.** There are no badges, scores or totals for the child. The only count on the map is the status line for grown-ups in the title block.

## Why landscape
- A3 landscape (420 × 297 mm) is the default in `MASTER_PROMPT.md` and `GUIDANCE.md` §3.2.
- It fits a wall above a desk.
- It gives four long "floors" for a serpentine trail that climbs the page, as Spindle Street goes from the Hum Room (basement, bottom row) to the Rooftop (top row).
- Ten 32 mm stamps fit across each row with 8 mm of trail between them. A portrait layout would need six or seven shorter rows, and would leave no room between them for the side-quest clusters.

## Sizes (mm on A3)
| Element | Size |
|---|---|
| Margins | ≥ 10 on every side; the generator checks this |
| Stamp circle (Core station) | 32 diameter, dashed `icon-stamp-circle` |
| Episode number badge | 9.4 Sun disc, 12 pt Heavy number; centre 18 mm from the stamp centre, so it barely overlaps the drawing area |
| Station title | 9.3 pt, curved over the top rim; ≤ 4 words |
| Arc icon | 8.4 (`arc-1`…`arc-6`), lower right, centre 18 mm from the stamp centre |
| Band / difficulty / season / status row | 6 mm band icons, 9.8 mm difficulty pips, 5.6 mm season glyph (seasonal items only), 3.5 mm status badge, all under the circle |
| Season glyph in a side-quest dot | about 4.6 × 3.6, under the number (number lifted 1 mm) |
| Season note (PL-2) | 9.3 pt, three lines, right of the last rest stop's Coil |
| Side-quest dot | 12 diameter, 9.3 pt number inside |
| Side-quest stem / tag | 0.8 wide dashed (1.2 / 1.0); tag 10.4 disc, "from" 9.3 pt + number 10.2 pt Heavy |
| Trail segment | 5 wide outline, 4.1 wide fill to colour |
| Arc label | place name 10.4 pt Heavy (Plum), theme sentence 9.3 pt |
| Smallest text anywhere | 9.3 pt |
| Map title | 8.6 mm cap-to-baseline (about 24 pt) |

## How status is shown (for U4.9)
Each station's `status` in `stations.yaml` (as of 2026-10-27: 0 built, 1 passed, 31 prepared, 4 held) draws a 3.5 mm badge at the right end of the marker row under its circle. The key shows the four badges on its first row, beside the age bands. The badge is in Mist, so it stays out of the child's way.
- **built:** filled Ink disc with a white tick
- **passed:** Leaf disc with a white tick inside an Ink ring
- **prepared:** half-filled disc
- **held:** outlined disc with pause bars

**Held station with a week substitute** (stations.yaml `substitute`; today 1 → 113, 2 → 102, 5 → 105): after the held badge, the marker row shows a Sun pill with the side-quest number, and that side-quest's dot has a solid Ink rim (a plain dot has a dashed rim) and a Sun ring inside, so it reads in greyscale too. The key has one line for this: held badge + "113" pill, "held: do side-quest 113 that week instead (solid-rim dot)". The child draws in that side-quest's dot, then colours on to the next station. A held station without a substitute (4) shows only the held badge.

Side-quest dots show a status badge only when their status is not `prepared`, so today's map (all 62 side-quests prepared) has no clutter on the dots. The title block carries the line "Status <date>: N built, N passed, N prepared, N held."

To regenerate after the status changes, run `.venv/bin/python tools/build_map.py --as-of YYYY-MM-DD --png docs/preview/journey_map.png`, then `tools/render.py map …` for each `OUTPUT_FORMATS.map` format. The badges always follow `stations.yaml`; nothing is hard-coded.

## Greyscale strategy
No information depends on colour alone.
- **Arcs** are regions with a light tint (7 %) plus a distinct hatch:
  - 1: horizontal lines
  - 2: waves
  - 3: diagonals
  - 4: dots
  - 5: cross-hatch
  - 6: plus signs

  Each region is also labelled with the place name, the theme sentence and its arc icon. Every station carries its arc icon.
- **Difficulty** is the number of filled pips. **Band** is a shape: a dark-outlined brown seed for 6–8, a sprout for 9–12. The Kitchen Lab arc icon is a jar with bubbles, so it cannot be mistaken for the sprout. **Status** is a badge shape. **Season** is the sun-and-thermometer shape, never colour alone. The rest stop is a bench and flag with a text label.
- Checked by converting the rendered PNG to greyscale and reviewing it. The regions, labels, badges and trail all stay distinct.
- Tints and hatches are kept light, and circles and dots have white fills, so pencil drawings and colouring stay visible.

## Layout rules in the generator (so U4.9 can regenerate without hand work)
- Stations go in week order on four passes: 9 + 10 + 10 + 7. Slot 0 of the bottom pass is Coil's start, beside the cast. Slots 0–2 of the top pass hold the title block.
- Side-quest clusters, rest stops and arc labels are packed into the 37 mm strips between passes by a greedy placer.
  - Clusters use a hexagonal 2-1-2 or 2-3-2 arrangement.
  - The generator stops with an error if anything does not fit.
  - It reports any overlap or margin breach as a `CHECK` line.
- Arc regions are Voronoi cells of each arc's items, merged, smoothed (kept inside their own cells), inset by about 1 mm for white gutters, then opened by 3.5 mm so no knots or necks remain where the rest-stop stalks cross between arcs.
- Each cluster's "from N" tag goes in the free hexagonal pocket nearest its station; the generator reports any tag that touches another item as a `CHECK` line.
- Icons and characters are `<use>` references into `design/style/assets.svg`; none are redrawn. Simple shapes are drawn only for the badges, the season glyph, the bench and the dots.

## Known limits
- Trail segments between neighbouring stations show about 8 mm of colourable band. The circles take the rest of the width.
- The cluster for DY-1 sits about 70 mm from its station, because the left strip holds a rest stop. Its stem leaves the rim below the title, climbs beside the rest-stop stalk and runs above the next title; the "from 19" tag makes the link explicit.
- The "from 7" and "from 13" tags touch the marker rows' safety margin by about 0.5 mm² (reported as `CHECK`); nothing visible overlaps.
