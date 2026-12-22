# StemJourney — Guidance

The constitution of the project. It is written for a contributor who has never seen how the
project was produced. Everything a new episode needs is here or linked from here.

Abbreviations are defined at first use. Short glossary: **BOM** (bill of materials — the list
of everything an episode needs); **CAD** (computer-aided design — the editable 3D source of a
part); **STL / 3MF** (mesh files every consumer slicer opens; 3MF also stores units);
**FDM** (fused deposition modelling — ordinary filament 3D printing); **PLA / PETG** (the two
structural filaments); **LW-PLA** (lightweight foaming PLA, flight parts only); **SVG**
(scalable vector graphics — the illustration format); **ODT** (OpenDocument Text — the
editable office format); **POE** (Predict–Observe–Explain); **5E** (Engage, Explore, Explain,
Elaborate, Evaluate); **CER** (Claim–Evidence–Reasoning).

---

## 1. Mission and audience

**Mission.** StemJourney gives a family one year of hands-on science — 30 to 50 story-led
experiments, about one a week — using one consumer 3D printer and things already in the
home. Everything is open: every part, story, picture and booklet can be printed, changed and
shared under the Apache License 2.0.

**Audience.**
- **Children 6–8** — pre-readers and early readers. They listen to the story read aloud, follow
  picture-led steps, predict by choosing a picture, and do the hands-on parts that are safe for
  small hands. Sessions last at most 45 minutes.
- **Children 9–12** — independent readers. They read alone, build most of the device, write a
  prediction with a reason, record observations and explain with Claim–Evidence–Reasoning.
  Sessions last at most 60 minutes.
- **Adult helper** — any grown-up (parent, grandparent, carer, older sibling over 16). The
  helper prints the parts, handles every hazard named in the Grown-up check, asks questions
  instead of giving answers, and needs no science background.

## 2. Principles

**Printer-first.** The 3D printer is the family's workshop: it makes the precise, reusable,
mechanical part that a kit company would mould — a syringe cradle, a lens holder, a gear, a
fit gauge — while the science comes from real materials (water, light, air, sugar). A printed
part earns its place only when it makes the experiment work better, more repeatably or more
safely than cardboard would; decoration is not a reason to print.

**Home materials.** Every episode runs on the fixed home kit (section 5.4) plus at most a
small, costed top-up from a shared yearly budget of 40 EUR. If an idea needs a reagent, a
motor, a battery, a lens or glass, it is redesigned around home equivalents or left out. This
keeps the programme affordable and repeatable anywhere.

**Safety floor.** A fixed list of rules (section 7) is not negotiable and is checked as a
pass/fail checklist on every episode. Safety is designed in — captive small parts, no sealed
pressure, no batteries — rather than written as warnings around a hazard.

**Story carries the science.** Each episode is a short adventure in which recurring characters
meet a puzzle that only the experiment can solve. The story gives a reason to care, the
experiment gives the answer, and the answer goes back into the story. Science is never a
lecture after the fun.

**Build-on progression.** Episodes are ordered so each one reuses a concept, a skill or a
printed part from an earlier one; difficulty rises gently within each age band; topics
alternate so no area dominates a month. Nothing depends on a later episode.

**Inclusivity.** Characters are balanced in gender and role, no one is "the clever one" or "the
helper" by default, and science and maths are presented as things any child does. Pictures
show varied people; language avoids idioms that do not translate. Nothing important is carried
by colour alone.

**Open licence.** Code, CAD, text, illustrations and rendered booklets are released under
Apache-2.0. Outside material is adapted only when its licence allows it, always with
attribution; everything else is read for understanding only and cited by URL (section 8).

## 3. The experience

### 3.1 Episode template (beats, in order)
Every episode follows the same ten named beats, mapped onto the 5E spine (Bybee et al., 2006),
plus two fixed boxes. Lengths below were set for the old 4–6 page booklet; since HUMAN_DIRECTIVES 11 every
booklet is the **comic booklet** of `design/BOOKLET_TEMPLATE.md` (14 pages; 12 for the nine passed before 2026-12-01; page plan, 20–24 comic panels; how to build
it: `design/COMIC_HOWTO.md`), and the beats are placed on its pages.

| # | beat | 5E | what happens | length |
|---|---|---|---|---|
| 1 | **Hook** | Engage | Story opening: a character meets a puzzle in the world that needs a device or a test. Mostly pictures. | ½–1 page |
| 2 | **Explorer's Question** | Engage | The single question of the episode, asked to the reader inside the same graphic frame every week (a magnifier-shaped box with the label "Explorer's Question"). | ≤ 15 words |
| 3 | **Prediction Moment** | Explore | The child commits to a prediction before building or testing: pick a picture (6–8) or write a sentence with a reason (9–12). | ¼ page |
| 4 | **Build** | Explore | Numbered, left-to-right steps, one change per step, parts-for-this-step column with ×N; the picture carries the step. | 1–1½ pages |
| 5 | **Try It** | Explore | The experiment: what to do, what to watch, a simple record; includes any designed expected-failure moment and its recovery. **The designed expected failure is set up so the reader's own build can hit it first: Try It says "try it" before the characters' failure panel, and the fix appears in the If-it-doesn't-work box or the Story Return, not in the step text.** | ½–1 page |
| 6 | **Why It Works** | Explain | 6–8: one contrast picture + at most two sentences. 9–12: Claim–Evidence–Reasoning using the child's own record. | ½ page |
| 7 | **Try This Too** | Elaborate | One variant that changes one variable, and one real-world link. | ¼–½ page |
| 8 | **Story Return** | Evaluate | The characters use the child's build in the story to solve the Hook's puzzle and compare the prediction with what happened. | 2–4 panels |
| 9 | **Stamp Moment** | Evaluate | The child marks the map (section 3.2) and says what they found in their own words. | 1 box |
| 10 | **Next Pull** | bridge | The last panel raises the next episode's question or shows a clue. | 1 panel |
| — | **Grown-up check** box | — | Hazards; what the adult does; what the child does; "younger children in the house" note on small parts; session and print time. | ¼–⅓ page |
| — | **BOM box** | — | Printed parts · home kit · top-up with cost. | ¼ page |

The template was derived from a study of an example booklet provided for analysis (not published); only beats and proportions were taken, never content.

### 3.2 The map and how the journey is marked
The year lives on one **A3 landscape journey map** (420 × 297 mm; Tabloid 11 × 17 in also
available; a two-sheet A4 or Letter version for printers without A3, `tools/map_split.py`, whose smallest
type is 8.3 pt, under the 9 pt below, as its note says; every locale has its own map, `tools/map_release.py`). Every episode is a **station** in journey order; the narrative arcs are labelled
regions with distinct hatch patterns (so greyscale prints work); buffer weeks are drawn as
rest stops. The marking mechanic is a **trail of discovery stamps**: at the Stamp Moment the
child draws, inside the station's 32 mm circle, a tiny picture of what they saw (9–12 may add
three words), then colours or hatches the trail segment to the next station. No rewards,
badges or scores: the mark is the child's own record. Any home sticker ≥ 30 mm may be used
instead. The first episode introduces the map with a worked example. (Alternatives considered: `docs/how-this-was-made.md`, "Design analyses left out".)

### 3.3 Weekly rhythm
Before the week: the adult prints the episode's parts (≤ 5 h of printing per episode, design target ≤ 3.6 h; ≤ 5 h per
week) and reads the Grown-up check. Session (≤ 45 min for 6–8, ≤ 60 min for 9–12): Hook →
Stamp Moment in one sitting; Try This Too may spill into the week. The programme has 52
generic weeks ("Week 1 … Week 52", never calendar dates) with 10–16 buffer weeks for catching
up, repeating a favourite, or doing a season-dependent episode ("do this one when…").
Week 1 starts with the **fit-gauge coupon**: one small print that tests three fit classes
against a marble, a straw and a 10 ml syringe, so the family calibrates its printer before
Episode 1.

### 3.4 What a "pass" looks like for a family
An episode has worked when the child (a) made a prediction, (b) saw the effect with their own
build — first time, or after the documented recovery — (c) can say in their own words what
happened and why, at their band's level, and (d) put their mark on the map. Getting the
"wrong" prediction is a success: it is what the comparison in the Story Return is for.

## 4. Pedagogy

Every device below has a named approach and a stated origin, appears at a fixed place in the
template, and is **introduced to the child before the child is asked to use it**.

| device | origin | where in the episode | how it is introduced first |
|---|---|---|---|
| **Predict–Observe–Explain (POE)** | White & Gunstone, 1992, *Probing Understanding* | Prediction Moment (Predict), Try It (Observe), Why It Works (Explain) | Episode 1 shows a character predicting aloud, being surprised, then explaining; the beats keep the same icons all year |
| **5E instructional model** | Bybee et al., 2006 (BSCS) | the spine of the ten beats (table in 3.1) | structural; the child meets it as the fixed beat order |
| **Claim–Evidence–Reasoning (CER)** | McNeill & Krajcik (2008, 2011) | Why It Works, 9–12 band | introduced in the first 9–12 Why It Works with a filled-in example by a character before the child fills their own |
| **Productive failure** | Kapur, 2008 | designed expected-failure moments in Try It (e.g. the air-filled syringe that feels "spongy") | the Prediction Moment frames failure as information; the helper tip says "let it fail, then ask why" |
| **Dialogic questioning** | Alexander, *Towards Dialogic Teaching* (2004/2008) | adult helper lines in the Grown-up check and helper tips | the helper section of Episode 1 explains open questions ("What do you notice?", "What would happen if…?") |
| **Guided-discovery scaffolding** | Wood, Bruner & Ross, 1976 (scaffolding); Mayer, 2004 (guided over pure discovery) | Build and Try It: steps fade from fully pictured (early weeks) to partly open ("find a way to…") later in each arc | fading is gradual within each arc and stated in the helper tip |
| **Fair test and repeated trials** (change one thing, keep the rest the same, repeat 3 times; summarise with **the middle value** — the median, "the middle of three" — the year's one summary value, never the mean) | NGSS science and engineering practice *planning and carrying out investigations* (NGSS Lead States, 2013; K–5 progression: fair tests in which variables are controlled and the number of trials considered) | Try It (the record table) and Why It Works (9–12 evidence) | FL-1 Try It (9–12): Mira's filled-in worked example of a 3-trial table (no swirl 41 s, 38 s, 44 s → put them in order 38, 41, 44 → the middle value is 41 s), shown before the child fills their own; 6–8 hears "try each one three times". Every later spec lists it in §3 as "Fair test and repeated trials (since FL-1)" |
| **Trail of discovery stamps** | drawing-to-learn (Fiorella & Mayer, 2016); informational feedback in self-determination theory (Deci & Ryan, 1985) | Stamp Moment | Episode 1 worked example (section 3.2) |

**Curriculum crosswalk.** Each `spec.md` names the fitting entries of two references:
(1) the Italian primary-school national guidelines (*Indicazioni Nazionali*): science,
technology and mathematics goals for the end of primary school; (2) the Next Generation
Science Standards science and engineering practices (grades K–6): asking questions, developing
models, planning and carrying out investigations, analysing data, using mathematics,
constructing explanations, arguing from evidence, communicating. The crosswalk is a pointer,
not a claim of formal alignment.

## 5. Production standards

### 5.1 Content first, format second
- Canonical content lives in `content/`: each episode is `content/<id>/story.md` with
  YAML front matter (`exp_id, title, band, week, arc, reading_blocks, bom, grown_up_check,
  illustrations`) and body sections in the beat order of 3.1; illustrations are SVG files in
  `illustrations/`, composed with `<use>` from the symbol library `design/style/assets.svg`
  (never redrawn); the map is `content/map/journey_map.svg` plus `content/map/stations.yaml`.
- Content files contain **no page breaks, paper sizes, fonts or margins**.
- Rendering: `tools/render.py` turns content plus a template in `templates/` into
  `dist/<format>/`. Booklets: A4 (`pdf-a4`), US Letter (`pdf-letter`), and ODT versions of
  both. Map: A3 (`pdf-a3`), Tabloid (`pdf-tabloid`), ODT A3. Editing content never requires
  touching a template, and the reverse.
- `tools/check_pdf.py` checks page size and page count; checksums are recorded.

### 5.2 Booklet and map layout rules
- Margins ≥ 10 mm on every format.
- Body text ≥ 11 pt; map labels ≥ 9 pt.
- Legible in greyscale; **no information carried by colour alone** (use shape, pattern,
  label or position as well).
- Steps are numbered and read left to right; one state change per step.
- **Pictures carry the steps for pre-readers**: a 6–8 child must be able to follow the build
  from the pictures alone with an adult reading the captions.
- Every text block names its reader (child 6–8 read-aloud · child 9–12 alone · adult helper)
  and meets its reading level: 6–8 at most 12 words per sentence and 60 words per page;
  9–12 at most 18 words per sentence and 160 words per page; English Flesch–Kincaid grade ≤
  band upper age − 5; Italian Gulpease ≥ 80 (6–8) / ≥ 60 (9–12).
- Register: joyful, warm, playful, never sarcastic, never talking down.
- Fixed boxes on every booklet: Grown-up check, BOM box.

### 5.3 CAD and print rules
- **Target printers:** every part must print on all four reference machines — Bambu Lab A1
  (primary), Prusa CORE One+, Bambu Lab P2S and Creality K3 — each with a 0.4 mm nozzle and
  its stock filament profile. Verified bed sizes and profiles are recorded in
  `print/compatibility.md`. Brand names here are factual compatibility references only.
- **Envelope:** every single part fits a **170 × 170 × 170 mm** bounding box. The rule is "the
  smallest verified bed minus 20 mm per axis, or smaller"; the smallest verified bed of the four
  reference printers is 250 × 220 × 270 mm (see `print/compatibility.md`), so 170 mm is the
  smaller, binding value.
  **A1 mini rule:** Every printed part of every episode, in its stated print orientation and with the brim or skirt its print notes ask for, must fit the verified A1 mini printable area of 180 × 180 × 180 mm, and on the A1 mini the whole 180 mm is used (no edge margin). If the native design already fits, the episode says so ("A1 mini: native fit") and ships A1 mini plate layouts. If any part does not fit, the episode ships a separate A1 mini version ("A1 mini: separate version, fits kept", followed by the parts that differ), with its own plate layouts and fit checks, and names it in the booklet's printing note. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. The per-episode caps are checked on the reference estimate. An episode without a native fit or a separate version is not ready for judging. (HUMAN_DIRECTIVES 15; printable area 180 × 180 × 180 mm, no excluded area, in `tools/a1mini.py`; checked by `tools/cad_check.py` and `tools/precheck.py`; see `print/a1mini.md`)
- **Filaments:** **PLA** by default; **PETG** only where a part needs toughness (the reason is
  recorded in that part's `print_notes.md`); **LW-PLA** only for flight parts (glider wings,
  fuselage shells, propeller blades), printed and handled by the adult, with its temperature
  and flow recorded in `print_notes.md`.
- **No supports:** unsupported overhang ≤ 45° from vertical, bridges ≤ 20 mm, no rafts; any
  deviation is justified in `print_notes.md`.
- **Fits** at 0.4 mm nozzle: press fit −0.05 to +0.10 mm; location fit +0.15 to +0.25 mm;
  free sliding or rotating +0.35 to +0.50 mm; +0.15 mm extra on any bore that receives a bought
  object. Every fit also has one adjustable feature (slot, shim or wedge). Parts must still fit
  at ±0.15 mm machine-to-machine variation. Cite the nominal dimension of every bought object a
  part relies on (syringe barrel, marble, straw, bottle neck).
- **Walls:** ≥ 1.6 mm load-bearing, ≥ 1.2 mm otherwise; flight-part aerodynamic skins may go
  down to one perimeter (≥ 0.4 mm) with wall, layer height and mass recorded.
- **Caps per episode:** design target ≤ 72 g and ≤ 3.6 h; above 90 g or 5 h a print is heavy: allowed, penalized and recorded, not forbidden (HUMAN_DIRECTIVES 25; the wall is that every part fits the bed); per week ≤ 5 h (HUMAN_DIRECTIVES 9). An episode above the design target gets one recorded shrink pass before it is accepted.
- **Deliverables per part:** parametric source (OpenSCAD `.scad` or CadQuery/build123d `.py`)
  with a named parameter for every fit dimension; `.stl` and `.3mf` in millimetres, one object
  per file, watertight, validated with `tools/check_mesh.py`; `print_notes.md` with filament,
  orientation, infill, layer height, estimated time and grams.
- **Flight parts:** spars, joiners and nose weights in PLA/PETG or a wooden skewer; any span
  over the envelope is segmented with a joiner and an alignment feature; LW-PLA parts ship a
  one-strip flow test and a **PLA fallback** with the same interfaces, whose mass is at most
  1.5 × the LW-PLA version; blunt nose of radius ≥ 12 mm; never thrown towards a person.
- Parts are original designs. Inspiration is fine; copying geometry from an incompatible
  licence is not.

### 5.4 BOM rules
Each episode's BOM is split into **printed**, **home kit** and **top-up**.
The home kit (assumed in every home): *craft* — paper, card/cardboard, rubber bands, white
glue, tape, string, straws, paper clips, pencils, markers, aluminium foil, cling film, plastic
bottles, yoghurt pots, bottle caps, corks, wooden skewers (cut by the adult), child-safe
scissors (9–12 only, adult present); *physics* — needle-free syringes 5/10/20 ml, flexible
tubing or straws, marbles, small balls, coins, washers, a smartphone with torch and camera, a
ruler, a kitchen scale, a measuring jug, a clock or timer; *kitchen* — water, kitchen salt,
sugar, vinegar, baking soda, cornstarch, cooking oil, food colouring, lemon or citric acid,
yeast, red cabbage, dried beans or seeds, milk, eggs, Epsom salt, dish soap, ice, the kitchen sink or a plastic washing-up bowl (flat bottom; the episode states the size it needs; added 2026-12-03, HUMAN_DIRECTIVES 25, Q-042.2).
Anything else is a **top-up**: justified, costed in EUR with a source, and appended to
`release/topup_ledger.csv`. Every item, home kit or top-up, is a **standard item found in many countries** (ordinary shops or several online sellers), named by what it is and its size, never by shop or brand; a top-up's price is typical, checked at more than one seller, and its source URL is one example, not a required shop (HUMAN_DIRECTIVES 31); the running total for the whole year stays within **40 EUR** (raised from 25 EUR by the human, 2026-12-10, Q-046; HUMAN_DIRECTIVES 28).

### 5.5 Staged batches
Episodes are built in batches of five in journey order. A **PREPARED** episode has its
`spec.md` (concept, bands, devices, prior episodes, premise, predicted result, failure modes,
times, BOM, parts, licence provenance) and `content/…/premise.md` (hook, Explorer's Question,
Stamp Moment, Next Pull). A **BUILT** episode adds CAD, STL/3MF, print notes, the full
`story.md` with illustrations, rendered booklets, and a passing judge panel. Specs and premises
may be edited between batches; the next batch builds from the edited versions.

### 5.6 Expected-result models (what they are for, and what they are not)
An episode whose result is a measured quantity ships `experiments/<id>/model.py` and `expected.md`, made with
`tools/expect.py` (standard library; RK4 for small ODE systems, seeded noisy runs, a 2 × 2 factorial helper).
- **What they are for:** before anyone prints, to estimate how large the effect is and whether a child can see it above the
  noise of a child's measurement (ruler ± 2 mm, hand timing ± 0.2 s, a count off by one): "clear" at a ratio of 3 or more,
  "marginal" from 1.5 to 3, "not visible" below 1.5. An effect the booklet relies on that is "not visible" is redesigned
  before any CAD is drawn. They also tell judges M and K which assumptions the expected numbers rest on.
- **What they are not:** a measurement, a slicer or a proof. They are estimates with stated assumptions (friction, drag,
  tolerances), and every value nobody has measured says "assumed, not measured". A human bench test with printed parts
  still decides, and a booklet never quotes a model number as a result.
- No multibody or physics engine is a project dependency (`design/SIMULATION.md`). Worked examples: MS-1 (torque and
  pivot friction), MC-1 (exact gear ratios), MC-3 (pulleys with friction).

## 6. Quality

Each built episode is scored by an independent **panel of fifteen judges**. Each judge looks at one dimension:

| Judge | Dimension |
|---|---|
| A | Printability |
| B | Material minimalism |
| C | Engagement 6–12 |
| D | Visual story quality |
| E | Written story quality and joy |
| F | Safety |
| G | Learning |
| H | Journey coherence |
| K | Reproducibility and robustness |
| L | Licence, attribution and fair use |
| M | Scientific accuracy |
| N | Grown-up facilitation |
| P | Pathway flexibility (Core / Optional, band, difficulty) |
| Q | Picture–part fidelity (the judge views the part renders and the booklet pages) |
| R | Accessibility and inclusion |

Rubrics and evidence anchors are in `judges/JUDGES.md`. Judges see the artefact, their own remit and this guidance. They never see each other's verdicts. Each blocking fix names a file, a section and the exact change.

**Pass rule:** "every judge scores 4 or 5; judges F (Safety) and L (Licence) are checklists and
must be 5".

A cheap gate (A, B, F, K, L, Q) runs first, with the same thresholds (4 or 5; F and L at 5); the
full panel runs only when the gate passes. An episode gets at most **4 judge rounds**, and every
dispatch of any judge — gate or full panel — counts as one round. An episode that reaches the cap without passing is
**HELD**: it is **not shipped**, its open fixes are listed in `release/GAPS.md`, and the next
prepared episode may be promoted in its place.

## 7. Safety policy

### 7.1 For families (the same words appear in every Grown-up check)
- **No fire, no mains electricity, no heat** beyond warm tap water.
- **Kitchen ingredients only** from the home-kit list; nothing is eaten or drunk after use in
  an experiment.
- **No lasers. No glass mirrors** — foil or acrylic mirror only.
- **No growing microbes.** Anything that might grow mould is observed sealed and thrown away
  unopened.
- **No balloon pieces** for children aged 6–8.
- **Printing is a grown-up job.** Print in a ventilated room; children stay away from the
  running printer. Lightweight foaming filament (LW-PLA) prints hotter and is handled by the
  adult only.
- **Magnets:** at most one magnet per build; it is either at least 25 mm in one dimension
  (large enough not to be swallowed, so it may be handled loose) or fully glued inside a printed
  cavity. Even when one session uses more than one build, never more than one loose magnet is
  out at a time — two loose magnets can snap together through skin if swallowed.
- **Batteries:** none. No button or coin cells anywhere. Light comes from the phone torch.
- **Pressure:** nothing sealed is pressurised — no gas, reaction, compressed air or plugged
  syringe. Water systems are open or vented (a hand-pushed syringe-to-syringe hydraulic line with no plug, valve or stored pressure passes; pressure that a syringe holds only by the friction of its own seal after the hand lets go is not "stored pressure" and is allowed: human, 2026-12-03, HUMAN_DIRECTIVES 25); the printed part is the linkage, never the
  container under pressure. Tape or petroleum jelly seals where needed. *Interpretation:* a
  capped plastic drinks bottle squeezed by hand (a Cartesian diver) is **not** pressurised in
  this sense: the pressure exists only while the hand squeezes, is limited by hand force, is never
  stored, pumped or made by a reaction, and the printed part is never the pressure boundary.
  It passes; any gas source, pump, plug or stored pressure still fails.
- **Small parts and tools:** any part under 30 mm is trapped inside a printed part or handled
  by the adult; sharp tools stay with the adult (child-safe scissors for 9–12 with the adult
  present); anything that spins or flies is guarded and never aimed at a person.
- Every booklet has a **Grown-up check** box: hazards, what the adult does, what the child
  does, and a **"younger children in the house"** note on small parts.

### 7.2 For contributors
The list above is the Safety judge's (F) checklist; one failed item fails the episode. Design
the hazard out (captive part, vented system, larger magnet) rather than adding a warning.
Never add a chemical, tool, power source or heat source outside the lists. When unsure, the
conservative choice is correct.

## 8. Licence, attribution and quarantine

- **Outbound:** the whole repository — code, CAD, text, illustrations, rendered PDFs — is
  released under **Apache-2.0** (`LICENSE`), copyright "The StemJourney contributors".
- **Allowed inbound licences** (material under these may be adapted, with attribution):
  Apache-2.0, MIT, BSD-2-Clause, BSD-3-Clause, CC0-1.0, CC-BY-4.0, CC-BY-3.0, CERN-OHL-P-2.0,
  Unlicense, public domain.
- **Public domain** is not a licence identifier: it is accepted only when the source states it
  explicitly (or the work is a government work stated as public domain); record it as
  `public domain` with the URL of that statement.
- **How to attribute:** every file that adapts outside material carries an attribution line —
  source, author, licence, URL, what was adapted — and the source is listed in `NOTICE.md`.
- **Everything else** — CC BY-SA, CC BY-NC, CC BY-ND, GPL, "all rights reserved" pages,
  commercial kit instructions, any photo or illustration not expressly licensed — may be
  **read for understanding and cited by URL only**: never copied, traced, translated, closely
  paraphrased or used as geometry. An idea inspired by such material is redesigned from the
  concept.
- **Quarantine:** any file, snippet, image, STL or text whose licence is unknown or not
  allowed, or that reproduces a commercial product's text or look, goes to `quarantine/` with a
  ledger row in `quarantine/QUARANTINE.md`. That folder is marked for deletion, excluded by
  `.gitignore`, and nothing outside it may reference a file inside it.
- **Trademarks and fair use:** names of companies and products (kit makers, printer makers)
  appear only as short factual references — in research, compatibility, print, release, safety
  and attribution files, `README.md`, and the print/BOM boxes of booklets — with a URL where the
  file carries sources; never in product names, story text, illustrations or file names. No
  quotation longer than a short phrase; no reproduced instruction sheet, panel, diagram,
  character, name, plot, catch-phrase, mascot, signature colour identity or page layout.
  Characters, world, titles and the map are original; `design/STORY_BIBLE.md` documents a
  distinctiveness check against existing commercial mascots.

## 9. How to contribute an episode (checklist)

1. **Pick a concept** that fits the home kit and a printer part that genuinely helps
   (section 2). Check the safety list (section 7) first.
2. **Write the spec** `experiments/<id>/spec.md`: one concept; band(s) and what
   differs; pedagogical devices used (section 4); episodes it builds on; premise; predicted
   result; failure modes with recoveries; print time and session time against the caps; BOM
   split printed / home kit / top-up (append top-ups to `release/topup_ledger.csv`); printed
   parts with function, size and filament; licence provenance of the idea.
3. **Write the premise** `content/<id>/premise.md`: Hook, Explorer's Question,
   Stamp Moment, Next Pull — half a page, on the template.
4. **Design the parts** in `experiments/<id>/cad/`: parametric source with named fit
   parameters, `.stl` + `.3mf`, `print_notes.md`; run `tools/check_mesh.py` on each part.
5. **Write the story** `content/<id>/story.md` with front matter and the ten beats
   plus the Grown-up check and BOM boxes; compose illustrations from
   `design/style/assets.svg`; label every text block's reader; measure reading level.
6. **Render** with `tools/render.py` to every booklet format and check with
   `tools/check_pdf.py` (exactly 14 pages, or 12 for the nine passed before 2026-12-01; text ≥ 11 pt: `design/BOOKLET_TEMPLATE.md`; `--legacy-pages` only for
   the old 2–6 page format).
7. **Licence check**: attribution lines and `NOTICE.md` rows for anything adapted; nothing from
   a non-allowed source; no trademarks in names or story.
8. **Submit for judging**: the gate (A, B, F, K, L), then the full panel (`judges/JUDGES.md`);
   apply each blocking fix; at most three rounds (`HUMAN_DIRECTIVES 26`), then `tools/judge_plan.py --decide`. Log rounds in `judge_log.md`.
9. **Place it on the map**: add a station to `content/map/stations.yaml` and re-render the map.

### 7.3 Standard lines every Grown-up check contains
These were learned from judging the first episodes. Every booklet's Grown-up check includes them, adapted to the episode. In a 14-page booklet the check runs on over pages 2 and 3, each line sits with the job it belongs to, and a line that a later step needs is printed again there in full (never "see page 2"):
- **Test objects ≥ 30 mm:** any household object the child handles is at least 30 mm across, unless the episode traps it in a printed part. Name forbidden small items (coins, beads, beans, marbles) where relevant.
- **Check before every session:** look over the thin printed parts (pins, clips, tips). If a piece has cracked or snapped off, bin the small piece straight away and reprint the part.
- **Younger children in the house:** one under-3s sentence that names the broken bits (a snapped tooth, a cracked piece) and where small or loose parts are stored out of their reach (judge F13; retro R1, 2026-11-27).
- **Who does what:** a "You do: … / The child does: …" split (judge F17).
- **Spills (any episode that uses water):** where it happens (sink, tray), "wipe spills at once" and the wet-floor hazard (judge F16).
- **Stop condition:** an explicit "Stop if …" line naming what ends the session (a crack, a leak, a loose part) and what to do then (judge F17).
- **Story-world hazards:** every hazard the comic shows (open water, a tool, a height) is named here with its rule (judge F reads the comic as modelled behaviour).
- **Liquid in tubes or syringes (only episodes that have it):** never put a tube or syringe in your mouth (never suck or blow); never point an open end at anyone; keep faces away from joins and open ends; undo a join only after the push is released (pull back first). Recovery rows never tip an open end up near a face (LESSONS 52).
- **Clean-up and disposal:** what is kept for later episodes, what is recycled, and that broken bits go in the bin.
