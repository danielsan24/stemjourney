# Changelog

## 0.4.0 — 2026-12-30 — 35 more activity cards, the tablet and phone app

Draft: prepared, not released yet.

- **35 more extras**, so 39 activity cards in all. Machines: MC+1, MC+3, MC+5. Shapes and chance: MA+1, MA+2, MA+3, MA+4. Measuring: MS+2, MS+5. Water and fluids: FL+2. Light: OP+1, OP+4, OP+5. Sound: AC+1, AC+2, AC+3. Motion and energy: DY+1, DY+4, DY+5, DY+6. Magnets and static electricity: EM+1, EM+2, EM+4, EM+5. Kitchen chemistry: CH+1, CH+2, CH+4, CH+5. Living things: BI+2, BI+3. Earth and sky: PL+1, PL+2, PL+5. Logic and codes: LO+4, LO+5. Each passed its seven AI judges and was sliced.
- The site links every card from its adventure ("More like this") and in the app. The extras page is now a list of closed cards with a picture, ages, minutes and level, sorted by topic and then from easy to hard; it says what to buy where a card needs it (OP+1).
- Release files: 438, with a PDF and two print zips for each card. The bundle `stemjourney-extras-en.zip` holds all 39 cards. The files of the 36 Core episodes and of the first four cards are byte for byte those of 0.3.0.
- **Not offered:** MA+5 and MS+4 are held, DY+2 is not built (`release/GAPS.md`).
- AC+2 is now called "Two Sizes of Whistle". DY+1 is for both age bands, DY+5 is difficulty 1.
- `tools/cadfig.py` no longer drops a thin or many-cornered face from a drawing.
- `release/INDEX.md` lists the held cards and links each built card; `release/YEAR_BOM.md` names a bought item that is not booked yet.
- Not verified: nobody has printed or tried a card. The effects are model estimates; the weakest are DY+4 with weak fanning and EM+5 on a damp day (`release/GAPS.md`).

### The tablet and phone app

- **An app for tablets and phones**, at `app/` on the family site: the booklets reflowed for the screen (comics panel by panel, steps to tick), notes and drawings on the device, the journey map to colour, the six languages, and it can be installed from Chrome and used offline. The site links to it from the first page, every language page and every adventure ([docs/app.md](docs/app.md)).
- The words are taken from the booklets and checked against them; the booklets themselves are unchanged. The words of the app's own buttons in Italian, French, Spanish, German and US English are machine-made: no native speaker has read them.
- New: `make app`, `make app-check` (part of `make site-check`), `tools/app/`.
- Not verified: nothing has been tried with a child or on every device.

## 0.3.0 — extras: short activity cards

- **Extras: activity cards.** The Optional episodes are now short cards in English: 4 pages (6 when the safety text or the steps need them), no story, seven judges (`design/CARD_TEMPLATE.md`, `judges/JUDGES.md` "Cards"). The first four: MC+2 Turn It, Slide It; MS+3 The Stretchy Weighing Scale; FL+3 Beetle Boats; AC+5 The Copycat Comb. The site links them from their adventures ("More like this") and lists them on `en/extras/`.
- All 61 prepared Optional episodes were triaged; 58 are still to build: `experiments/OPTIONAL_TRIAGE.md`.
- New: `tools/cadfig.py`, one drawing helper for step pictures from the CAD; `make new-episode` writes a card for a `+` id.
- The long booklet of MC+2 is kept as an example in `examples/MC+2/`.
- **MC+2 Turn It, Slide It**, the first Optional episode, passed the English panel (F5 L5 H5, every other judge 4). It was built from this repository alone, as a test of the contributor route; English only.
- Fixed on the way: `make new-episode` (a syntax error since 0.1.0), the gate's hash counted git-ignored meshes (every new episode's verdicts would have been stale in CI), the CAD commands demanded a finished booklet, the pre-check did not know Optional episodes. New: `tools/contract_check.py`, block syntax in `design/BOOKLET_TEMPLATE.md`, contributor notes in every stage brief, a gate test that compiles every tool.
- Not verified: nobody has printed or tried a card. Every plate was sliced; the effects are model estimates (`release/GAPS.md`).

## 0.2.1 — print settings in the downloads, a first-try path

- Print downloads: the read-me (five languages) and `HOW_TO_PRINT.md` now name the slicer settings an episode needs (15 episodes, `print/settings.yaml`). Before, only the booklet or the CAD notes named them. DY-5's read-me lists the PLA files to print, not the plates that mix two filaments. Print downloads from 0.1.0 and 0.2.0 lack them: download again before you print.
- Family site: "Not sure where to begin?" offers three adventures that need no shopping, no special slicer settings and at most 2 h of printing (MA-2, OP-2, BI-1).
- Family site: can link to a build-report form that needs no account (`report_form` in `site-src/site.yaml`, empty for now; `docs/build-report-form.md`).
- `docs/native-reader.md`: how a native speaker reads an edition aloud and reports it.
- The "I built it" form works: GitHub had refused it since 0.1.0 (unquoted Yes and No). `make site-check` now checks every form.
- DY-2 de-DE corrected and judged again (T4 E4 F5 N4 R4): page 14 had lost the safety set-up line "The box lid on a flat table"; a stray `|` on page 8 and two overlapping figure labels are fixed. Every other booklet is unchanged.
- Tools: a localized build fails on a printed `|`; the pre-check fails on a contract that bans its own words; `judge_plan.py --decide` waits for unfinished judges; `a1mini.py --help` no longer makes a folder.
- Lessons 32, 34, 35, 91, 92 and 94 to 100 are applied; 17 older or larger ones are still open (`traces/LESSONS.md`). `release/GAPS.md` is up to date.
- **Every plate has been sliced** for the first time (OrcaSlicer on Bambu Lab A1, P2S and A1 mini; PrusaSlicer on CORE One): `tools/slice_check.py`, `release/slicer.json`. The site and the print downloads show the slicer's grams and hours. The booklets still print the older estimate, which is often too short (`release/GAPS.md`).
- DY-5: a test strip on plate 1 stopped the whole plate from slicing. It is off the ready plates; its setting is in the read-me.
- Optional episodes are English only for now (enforced by the gate), and can be built from this repository: `tools/contract_check.py`, briefs and pre-check corrected after a contributor test.
- Not verified: nothing has been printed or built by an adult in a recorded test.

## 0.2.0 — French, Spanish and German editions complete

- fr-FR, es-ES and de-DE now have all 36 Core episodes (11 more each, including the former drafts of BI-2), each judged by the localization panel; the English, en-US and it-IT editions are unchanged.
- Release assets regenerated: 320 files (booklets, print packs, journey maps, safety pages, bundles, fit coupon), with SHA-256 sums (`release/ASSETS.md`).
- Tool fixes #12, #14, #16 and #18.
- Family website and the localization status regenerated for the 36 of 36 editions.
- Known limits are in `release/GAPS.md`.

## 0.1.0 — first public release

- 36 Core episodes passed by the judging panel in English (A4), en-US (Letter) and Italian (bilingual); 25 of them also in French, Spanish and German.
- Sources of every episode: specs, contracts, parametric CAD, print notes, story and figure generators; 62 Optional side-quests prepared (spec and premise).
- Release assets: booklets, print packs for 220 mm and 180 mm beds, journey maps, safety pages, the fit coupon, with SHA-256 sums (`release/ASSETS.md`).
- Family website in six languages, QR codes, agent skills, the quality gate for pull requests.
- Not verified: nothing has been sliced, printed or built by an adult; print times and grams are estimates; no translation has been read aloud by a native speaker.
- The PDFs embed subsets of macOS system fonts (`NOTICE.md`).
