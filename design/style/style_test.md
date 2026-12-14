# Style test: assets.svg against STORY_BIBLE §3 and §7

Worker il (illustrator), U4.4. Evidence: `design/style/contact_sheet.png` (colour) and `design/style/contact_sheet_grey.png` (greyscale). Both are rendered by headless Chrome from `contact_sheet.svg`, which inlines every symbol from `assets.svg`. Generator: `design/style/build_assets.py`.

`assets.svg` holds 60 symbols: 21 child poses, 2 Ines poses, 5 Coil states, 16 props, 1 frame, 9 icons and 6 arc icons. render.py's `symbols()` parser finds all 60.

## (a) What the bible requires (read from STORY_BIBLE.md alone)

| # | Requirement | Bible source |
|---|---|---|
| A1 | Named colours: Ink #1f2328, Paper #ffffff, Sky #2f6fb0, Leaf #2e8b57, Sun #e0a100, Coral #d4553a, Plum #7a4fa3, Mist #59636e | §7 palette |
| A2 | Outline 2.2 px at the 200-unit scale; detail lines 1.2 px; round caps and joins; flat fills, no gradients; a soft shadow only under the feet | §7 line weight |
| A3 | Panel grammar: story panels are rounded rectangles (r 3 mm, 0.6 mm Ink); speech bubbles are white with an Ink tail; step figures are line art with Ink arrows and numbered callouts in Sun circles and **no characters**; characters appear only in Hook, Story Return, Stamp and Next Pull; every panel is built from `<use>` of assets.svg | §7 panel grammar, composition |
| A4 | Greyscale: every colour pair that carries meaning also differs in pattern or shape; the Grown-up check uses ▲ | §7 greyscale |
| N1–N3 | Mira: round **sky-blue** glasses; long **navy-and-white striped** top; **sun-yellow Logbook** under her arm or open | §3 |
| T1–T3 | Teo: big puff of **curly dark hair**; oversized **coral-red rain boots**; **magnifier on a string** (the Looker) | §3 |
| B1–B3 | Pia: short dark hair with a **leaf-green streak**, held by **one big clip**; **leaf-green dungarees with too many pockets** (pencil, ruler, rubber band); small **coral behind-the-ear hearing aid on her left ear** | §3 |
| C1–C3 | Coil: **sun-yellow spiral shell with ruler tick marks**; **pale grey-green body**; **antennae as punctuation** (? ! …) | §3 |
| I1 | Ines: grey bun with a pencil through it, navy mechanic's coverall with rolled sleeves, reading glasses on a chain | §3 |

## (b) What I drew, checked on the contact sheet PNG

| # | Seen on the sheet | Result |
|---|---|---|
| A1 | Every fill and stroke uses one of the 8 named hexes, with three exceptions: the four skin tokens (allowed by the brief), Coil's body and Ines's hair. Coil's body is a **tint** of Leaf (22 % over Paper) and Ines's hair is a tint of Mist (38 % over Paper); both are listed in the `<defs>` comment. Pia's T-shirt is Sun and Teo's jumper is Plum. | pass, with the noted tints |
| A2 | 355 outlines at 2.2 and 429 detail lines at 1.2. Limbs are drawn as outlined tubes: an Ink stroke of width w + 4.4 under a colour stroke of width w, which gives a 2.2 edge. Every symbol's group sets round caps and joins. The file has no gradients, filters or `<text>`; `grep` finds 0. Every figure has one soft Mist ellipse at y = 190. | pass (see M3 for facial strokes) |
| A3 | `frame-question` is a magnifier: a rounded-rectangle lens with the handle on the right and an empty interior. Panels, bubbles and step-figure callouts belong to the page templates and are not asset symbols. Character symbols contain no text; the "?" in the think poses is a drawn path. | pass for the asset scope (M4) |
| A4 | In greyscale the four people have four different silhouettes: Mira has long straight hair and a striped body, Teo a cloud of hair, Pia a flicked bob with a clip sticking out, and Ines a bun with a pencil. Shape alone separates `icon-warning` (▲ !), the difficulty pips (filled vs hollow), the band icons (seed vs sprout) and the six arc motifs. | pass |
| N1 | Sky-blue round glasses visible in all 7 Mira poses | pass |
| N2 | Stripes on the torso and the sleeves in all 7 poses; the stripes are **Sky**, not navy | partial, see M1 |
| N3 | Logbook visible in all 7 poses: held at her side (stand, point, think), open (write), raised (cheer), in her hand (surprised), under her arm (build) | pass |
| T1–T3 | The hair cloud, coral boots and Looker are visible in all 7 poses. In write and build the Looker is drawn in front of the forearms (pass 4 fix). | pass |
| B1 | Leaf streak (a tapered lock) and one big Sun clip visible in all 7 poses | pass |
| B2 | Leaf dungarees with bib, straps and Sun buttons, plus 5 pockets: bib, two hips and two thighs. A pencil sticks out of the bib and a ruler end peeks from a thigh pocket. **No rubber band is shown.** | partial, see M5 |
| B3 | Coral hearing aid on the viewer's right side, which is Pia's left ear | pass after attempt 1 (M2) |
| C1–C3 | Sun shell with a spiral and 24 ruler ticks; pale grey-green body; antennae as "?" (one stalk hooked), "!" (stiff stalks with the eyes floating above) and "…" (drooped stalks with three dots) | pass |
| I1 | Grey bun with a Sun pencil through it, Sky coverall with rolled cuffs, half-moon glasses on a Mist chain | pass (coverall colour as in M1) |

## (c) Mismatch list and fix attempts

| id | Mismatch | Attempt 1 | Status |
|---|---|---|---|
| M1 | The bible says **navy**-and-white stripes and a **navy** coverall. Navy is not a named colour, and the brief says named colours only. | Kept **Sky**: it is the only blue in the palette, and Ink stripes read as black. The stripe *pattern* is the trait that survives in greyscale. | Open, deliberate. If the bible wants navy, it has to add a named token; then change `SKY` → `NAVY` in `mira()` and `ines()`. |
| M2 | At 25 mm (~95 px) Pia's hearing aid was only a coral speck: trait B3 did not read. | Enlarged the bean behind the right-hand ear to about 16 × 25 units. At 95 px it now shows as a clear coral bean; checked on a 95 px render. | **Fixed** on attempt 1 |
| M3 | Facial features and some accents are drawn heavier than the 1.2 detail line: brows 1.8, mouths 2.0, glasses 3.0, the Looker string 1.5. | No change. At 25 mm a 1.2 unit line (about 0.15 mm) disappears, and the glasses are a fixed trait, so they must stay visible. | Accepted deviation (legibility) |
| M4 | The panel grammar's numbered callouts in Sun circles and the arrow heads are not in the asset brief's symbol list. | Not drawn: they are out of scope for U4.4. The templates or a later unit can add `callout-n` and `arrow` symbols in the same file. | Open, out of scope |
| M5 | Pia's pockets show a pencil and a ruler but no rubber band. | No change: at 200 units a band in a pocket would be a 2-unit smudge. `prop-rubber-band` exists for panels that need one. | Accepted |
| M6 | Coil's body and Ines's grey hair are tints (opacity) of Leaf and Mist, not solid named hexes. | Kept: the bible asks for "pale grey-green" and "grey", the palette has neither, and tints keep the named colours as the source. | Accepted, documented in `<defs>` |

No attempt beyond attempt 1 was needed. M2 was fixed. M1, M3, M5 and M6 are recorded deviations, and M4 is out of scope.

## Review passes (how the art was iterated)
1. **Pass 1** (first full sheet): Pia's hair tuft read as a pointed hat; Ines's white hair read as a chef's cap; Coil's two "?" stalks made a heart shape; the trail looked like a tyre track; the marble looked like a pac-man.
2. **Pass 2:** Pia got a flicked bob, a big clip sticking out on the right and a tapered Leaf streak. Ines's hair became a Mist tint. Coil's head was reshaped and its body tinted. The trail became a light silver line. Pia's white sleeve blobs and Ines's white cuffs were the next problem.
3. **Pass 3:** Pia's T-shirt became Sun and Ines's cuffs became Sky. Coil's "?" moved to the inner stalk so it no longer clips. The greyscale sheet checked out: four silhouettes, shape-coded icons.
4. **Pass 4:** Teo's Looker was hidden in write and build, so it is now drawn over the forearms. The "?" marks moved off the hair and the clip. The frame handle got bigger.
5. **Style test:** attempt 1 enlarged the hearing aid (M2).

## Orchestrator resolution (after the style test)
- **M1:** resolved by updating the bible rather than the art. Mira's stripes and Ines's coverall are now **Sky** in `design/STORY_BIBLE.md` §3, so the art and the bible agree. The trait that matters is the stripe *pattern*.
- **M6:** the bible §7 now allows the tints (skin tones, Coil's Leaf-tint body, Ines's Mist-tint hair).
- **M4:** step-figure callouts and arrows will be added as `callout-1…9` and `arrow` symbols when the first booklet is built (U4.6c).

Result: the style test **passes** after one attempt. M3 and M5 remain accepted deviations, kept for legibility.
