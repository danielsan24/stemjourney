# How this was made

This page is for developers who want to contribute an episode, a fix or a tool at the bar the judges set. It explains how the project was built and resolves every rule reference you will meet in the rubrics, briefs, specs and tools.

## How the project was built

StemJourney was built by AI agents under an orchestrator, with one human owner who set the goals, answered questions and gave standing directives. The orchestrator worked from a private master prompt (numbered rules, sections and units, cited below as `rule N`, `MASTER_PROMPT §N` and `U…`). The owner's later instructions are recorded as numbered human directives (`HUMAN_DIRECTIVES N`); where a directive differs from the master prompt, the directive wins. Questions the agents could not settle went to a question list (`Q-NNN`) and were answered by the owner or by a recorded judgement call.

Research came first: two research files and an example booklet provided for analysis, widened by a web search with measured quotas, then triage into 36 Core episodes (the year's journey) and optional side-quests. Each episode was then built in stages:

1. **Spec and contract.** `experiments/<id>/spec.md` and `contract.json`: the single source of part names, counts, the answer and what would give it away, required lines and the page plan.
2. **CAD and story script**, in parallel. Parametric CAD (build123d), meshes, `.3mf` plates and computed expected values; `content/<id>/script.md` with every word of the booklet.
3. **Script review** by two reviewers on the text judges' rubrics, one fixer, no scores.
4. **Illustration and layout**, rendered by `tools/render.py` from content plus a template.
5. **Pre-check and pre-review.** `tools/precheck.py` must pass, then one blind pre-review.
6. **Judging** by a panel of 15 independent AI judges, each an AI model following the written rubric of its letter in `judges/JUDGES.md` (A Printability, B Material minimalism, C Engagement, D Visual story, E Written story and joy, F Safety, G Learning, H Journey coherence, K Reproducibility, L Licence, M Scientific accuracy, N Grown-up facilitation, P Pathway flexibility, Q Picture–part fidelity, R Accessibility). Round 1 is the full panel; one fixer pass per round; the next round's judges are computed by `tools/judge_plan.py`; after round 2 a closing fixer and a closing checker finish the episode (at most 3 rounds).
7. **Localization.** Only English-passed episodes are localized. A translator and a reviser produce the edition; a delta panel (T translation, E, F, N, R, plus D and Q when the bilingual layout changes) judges it, at most 5 rounds. it-IT, fr-FR, es-ES and de-DE are bilingual editions; en-US is an American-English variant on US Letter.

Every stage and every judge score under 4 was recorded as a trace (`tools/trace.py`). Findings that recur became lessons in `traces/LESSONS.md`; a retrospective after each episode applied at most 10 of them to briefs and tools, with proof that already-passed outputs did not change. Rubric changes were never applied without the owner.

Result: 36 Core episodes passed in English (A4), it-IT and en-US; all of them also in fr-FR, es-ES and de-DE. Of the 62 Optional episodes, 39 passed as activity cards in English (`design/CARD_TEMPLATE.md`), two are held and 21 are prepared specs (`release/INDEX.md`).

**Honest limits.**
- Every plate has been sliced (Core 2026-12-22, cards by 2026-12-30, `release/slicer.json`); nothing has been printed or built by an adult from the released files in a recorded test. Every episode is "not built or tested" until that happens.
- No edition has been read aloud by a native speaker.
- Print times and grams are volume-model estimates, not slicer output.
- Rendered PDFs embed subsets of macOS system fonts; no font file is in the repository.
- Every expected result (heights, times, "clear in two thirds of homes") is a model, not a bench test.

## Rules you will see cited

Numbers are exact. Where a later directive replaced an earlier rule, the row gives the rule now in force and says what it replaced.

### Numbered rules of the master prompt

A bare `rule N` means the master prompt rule below. Several published briefs have their own numbered rules: "BUILDER rule N" is `experiments/BUILDER_BRIEF.md` §1.1, "FIXER template rule N" is `experiments/FIXER_BRIEF_TEMPLATE.md`, and rules in `locales/TRANSLATOR_BRIEF.md`, `locales/MAP_BRIEF.md`, `locales/SAFETY_BRIEF.md`, `design/L10N.md` §5 and `tools/page_ladder.py --help` are numbered inside those files. Read those in place.

| Key | Rule |
|---|---|
| `rule 0` | Not a rule reference: appears only in "stop rule 0.78" (the bilingual comic-scale floor of `locales/LAYOUT_BRIEF.md`). |
| `rule 1` | Run state is kept in a fixed-format state file. Run management, not a content rule. (In specs, "BUILDER rule 1" and translator "rule 1" are those briefs' own rules.) |
| `rule 2` | Three progress surfaces (machine state, status page, append-only log) are kept in step. Run management, not a content rule. (In specs, "BUILDER rule 2": no picture or text before the test may show the answer.) |
| `rule 3` | Every step is idempotent: it checks its own done-condition on disk and skips what holds. Run management. (In `tools/page_ladder.py` and the fixer template, "rule 3" is their own.) |
| `rule 4` | Worker liveness is monitored by the orchestrator. Run management, not a content rule. (Translator "rule 4": never cut a safety unit to fit; trim story lines instead.) |
| `rule 5` | Unresolved questions go to the question list as BLOCKING or NON-BLOCKING; a blocking question stops only the units that need it. Run management. (Map brief "rule 5": a title may become a rim-only short form.) |
| `rule 6` | Short progress messages at unit boundaries. Run management. (BUILDER "rule 6": one action per build step.) |
| `rule 7` | Never invent a URL, product, bed size, paper or quote; a source counts only if fetched and recorded in `research/url_ledger.csv`. |
| `rule 8` | The two seed research files are trusted; their entries are carried forward unchanged as depth "partial" without re-fetching. (BUILDER "rule 8": no cutting, sanding or blade use inside the session; plastic, never glass.) |
| `rule 9` | When sources disagree, say so, name both, and do not build on either until resolved. (In older specs, "rule 9" also points at the no-back-reference rule, now `HUMAN_DIRECTIVES 12` and 24.) |
| `rule 10` | Prefer "not established" over a confident guess; a conservative verdict is correct. |
| `rule 11` | Never state a count you did not measure. |
| `rule 12` | Ages 6–12 in two bands (6–8, 9–12); every experiment names its bands and what changes between them (role, reading, steps, who does what). |
| `rule 13` | Gender-unbiased content, balanced protagonists; characters defined once in `design/STORY_BIBLE.md`. (BUILDER "rule 13" is that brief's own.) |
| `rule 14` | Every teaching device has a named approach and origin in `design/GUIDANCE.md` and is introduced before the child uses it: at least Predict–Observe–Explain, the 5E spine, Claim–Evidence–Reasoning for 9–12, productive failure, dialogic questioning. |
| `rule 15` | Reading level per block: 6–8 at most 12 words a sentence and 60 a page; 9–12 at most 18 and 160; every block names its reader. |
| `rule 16` | The register is joyful: warm, playful, never sarcastic or talking down; judge E scores it. (BUILDER "rule 16": glossary and set-ups.) |
| `rule 17` | Safety floor: no flame, no mains electricity, no heating beyond warm tap water, no chemicals outside the kitchen home kit, no lasers, no glass mirrors, no microbial culturing, no balloon fragments for 6–8; printing is an adult task in a ventilated room, children away from the machine. |
| `rule 18` | At most one magnet per build, either at least 25 mm in one dimension or fully encapsulated in a glued printed cavity; never two loose magnets in an episode. |
| `rule 19` | No button or coin cells anywhere; light comes from the phone torch. |
| `rule 20` | No sealed container pressurised by gas, reaction, compressed air or a plugged syringe; hydraulics use water in open or vented systems; the printed part is never the pressure boundary. A syringe that holds pressure only by its own friction is allowed (`HUMAN_DIRECTIVES 25`); a printed part is not the boundary of a hand-squeezed bottle (`HUMAN_DIRECTIVES 29`). |
| `rule 21` | Any part under 30 mm is captive in a printed part or handled by the adult; sharp tools stay with the adult (child-safe scissors only for 9–12 with the adult present); rotating or launched parts are guarded. |
| `rule 22` | Every booklet carries a consistent Grown-up check: hazards, what the adult does, what the child does, and a "younger children in the house" note on small parts. |
| `rule 23` | Every part fits the envelope, prints in PLA (PETG when tough, LW-PLA for flight parts only) with a 0.4 mm nozzle on every reference printer, without supports: overhang at most 45° from vertical, bridges at most 20 mm, no rafts. A deviation needs a reason in `print_notes.md`. |
| `rule 24` | Parts are original designs; inspiration is fine, copying geometry from an incompatible licence is not; licence check recorded per part. |
| `rule 25` | Design around real bought objects and cite their nominal size. Fit classes at 0.4 mm: press −0.05 to +0.10 mm; location +0.15 to +0.25 mm; free +0.35 to +0.50 mm; +0.15 mm on any bore that takes a bought object; one adjustable feature per fit; parts still fit at ±0.15 mm machine variation. |
| `rule 26` | Walls at least 1.6 mm load-bearing, 1.2 mm otherwise; flight skins may go to one perimeter (at least 0.4 mm) with the values recorded. Print time and mass per episode: see `HUMAN_DIRECTIVES 25` (tiers replaced the fixed caps). |
| `rule 27` | Per part: parametric source with a named parameter for every fit, `.stl` and `.3mf` in mm (one object, watertight, validated), and `print_notes.md` with filament, orientation, infill, layer height, time and grams (LW-PLA temperature and flow). |
| `rule 28` | Week 1 includes a fit-gauge coupon against a marble, a straw and a 10 ml syringe, so a family calibrates its printer first. |
| `rule 28a` | One Core episode is a hand-launched glider. Skins and blades may be LW-PLA; spars, joiners and nose weights PLA/PETG or a skewer; long spans segmented with a joiner. LW-PLA parts carry a flow test strip and a PLA fallback at most 50 % heavier. Nose blunt, radius at least 12 mm; never launched towards a person. |
| `rule 29` | Fan out to workers only for independent items. Run management, not a content rule. |
| `rule 30` | Judges are independent: each sees the artefact, `judges/JUDGES.md` (its own letter), `design/GUIDANCE.md` and the extras in the JUDGES.md table "Which judges see what"; never other verdicts, earlier rounds or the author's reasoning. |
| `rule 31` | Scratch work in a git-ignored folder. Run management. |
| `rule 32` | Never pass human-written or fetched text through a shell command string; write it to a file. |
| `rule 33` | A missing tool: one local install attempt, else deliver a tool-free form and record a question. |
| `rule 34` | Never widen scope: no electronics track, no app, no website for the content itself. Ideas go to `release/GAPS.md`. |
| `rule 35` | Everything authored here is Apache-2.0. Adapted material needs an attribution line and a `NOTICE.md` row. Material under other licences (CC BY-SA/NC/ND, GPL, all rights reserved, commercial kit instructions) may be read and cited by URL, never copied, traced, translated, closely paraphrased or used as geometry. Allowed inbound: Apache-2.0, MIT, BSD-2/3, CC0, CC BY 3.0/4.0, CERN-OHL-P-2.0, Unlicense, public domain. |
| `rule 36` | Anything of unknown or disallowed licence goes to a quarantine folder that is never published, and nothing else may reference a quarantined file. |
| `rule 37` | Trademarks appear only as factual references (research, compatibility, print, release, safety and attribution files, README, booklet print/BOM boxes); never in product names, story text, illustrations or file names. Characters, world, titles and map are original. |
| `rule 37a` | Fair use only: every commercial reference is a short factual mention, with a URL wherever the file carries sources. Nothing reproduced (text beyond a short phrase, panels, diagrams, characters, names, plots, catch-phrases, mascots, colour identity, layout). `design/STORY_BIBLE.md` holds a distinctiveness check of each character against a fixed comparison set; a row "RESEMBLES" forces a redesign. Characters need a growth arc, flaws and strengths, a cast dynamic and agency in every episode. |
| `rule 38` | Judge L is a PASS/FAIL checklist of rules 35–37a on every artefact and once on the whole repository; it must be 5 to ship. Naming the quarantine folder is a pass. |
| `rule 39` | Canonical content lives in `content/`: `story.md` with YAML front matter, SVG illustrations composed from `design/style/assets.svg`, the map as SVG plus `stations.yaml`. No page breaks, paper sizes, fonts or margins in content. |
| `rule 40` | Rendering is done by `tools/render.py` from content plus a template in `templates/`; every rendered file is checked for page size and count. |
| `rule 41` | Content edits never require a template edit, and the reverse. |

### Sections of the master prompt

| Key | What it says |
|---|---|
| `MASTER_PROMPT §2` | The parameters: printers, filaments, home kit, caps, formats, pass rule. The figures in force are in the rule rows above and in `HUMAN_DIRECTIVES 9`, 21, 25, 26, 27 and 28. |
| `MASTER_PROMPT §3.4` | The safety floor, rules 17–22 above; judge F checks it as a PASS/FAIL list. |
| `MASTER_PROMPT §3.5` | Printing and hardware, rules 23–28a above. |
| `MASTER_PROMPT §3.7` | Licence, attribution and quarantine, rules 35–38 above. |
| `MASTER_PROMPT §3.8` | Content first, format second, rules 39–41 above. |
| `MASTER_PROMPT §5` | Data formats. A judge verdict is JSON with judge, item, round, score 1–5, `carried_from_round`, evidence, `blocking_fixes` (each naming file and section) and confidence; F and L add a PASS/FAIL checklist and score 5 or 1. |
| `MASTER_PROMPT §6.4` | Phase 4, production: units U4.0 to U4.9 below. |
| `MASTER_PROMPT §7` | Judging protocol: scores 1–5 (4 = ship with minor polish, 5 = nothing to fix); a missing verdict is re-dispatched once, then "not run", never a pass; a carried score is copied with `carried_from_round`; fixes name file, section and change; a round is never stopped at the first failing judge; no score is carried across a change to what that judge reads; every round is kept and counted. |

### Human directives

| Key | Directive |
|---|---|
| `HUMAN_DIRECTIVES 2` | The panel grows from 10 to 15 judges: M scientific accuracy, N grown-up facilitation, P pathway flexibility, Q picture–part fidelity (looks at renders), R accessibility and inclusion. The pass rule is unchanged. |
| `HUMAN_DIRECTIVES 3` | Core and Optional: 36 Core episodes form the year's journey; every other suitable candidate is an Optional side-quest tagged with band, difficulty 1–3, session minutes, topic and the Core episode it branches from. |
| `HUMAN_DIRECTIVES 4` | Pages that refuse automated fetching may be read in a browser; never for CAPTCHAs, logins or paywalls; licence rules still apply. |
| `HUMAN_DIRECTIVES 8` | One rework cycle for an item held at the round cap, and an unofficial pre-review before official rounds. The rework cycle was replaced on 2026-12-05 by `HUMAN_DIRECTIVES 26`; the pre-review stays. |
| `HUMAN_DIRECTIVES 9` | Print design target per episode at most 72 g and 3.6 h, with one recorded shrink pass for anything above it. Its hard cap (90 g / 5 h) became the medium/heavy line under `HUMAN_DIRECTIVES 25` (2026-12-03). Weekly print load stays at most 5 h. |
| `HUMAN_DIRECTIVES 10` | Two characters were renamed (to Mira and Pia; the neighbour became Signora Rosa). Old verdicts keep old names as history. |
| `HUMAN_DIRECTIVES 11` | The booklet is a 12-page comic booklet: cover, what you need, comic of 20–24 panels around the instructions, map marking (draw in the station circle, colour the trail; no stickers), the science, an activity page. Page plan in `design/BOOKLET_TEMPLATE.md`. Page count later changed by `HUMAN_DIRECTIVES 24` and 25. |
| `HUMAN_DIRECTIVES 12` | (from 2026-11-18) Every character is named aloud in the comic by page 4, with a Who's who strip on page 2; plain English with no idioms that need a set-up and no "like in adventure N" back-references; page 12 is a rotating activity, never the same type in neighbouring episodes; "Needed" only if the experiment fails without it, everything else "Nice to have". |
| `HUMAN_DIRECTIVES 14` | Multilingual editions: English is the master; locales en-US, it-IT, fr-FR, es-ES, de-DE; bilingual editions keep English bubbles with the translation under each panel and all safety text in the target language; names identical everywhere; only passed episodes are localized; a locale never changes the English verdict; a material swapped for a locale goes back to judges B, F and M. |
| `HUMAN_DIRECTIVES 15` | A1 mini compatibility (180 × 180 × 180 mm, the whole 180 mm used, no edge margin): every part fits natively, or the episode ships a separate A1 mini version. Its "scale every part" method was replaced the next day by `HUMAN_DIRECTIVES 18`. |
| `HUMAN_DIRECTIVES 16` | Topic codes: every experiment carries a frozen two-letter topic code (`design/topic_codes.yaml`), never translated; expected results are modelled in plain Python, no physics engine. |
| `HUMAN_DIRECTIVES 17` | One id per experiment, the topic code (Core `MC-1`, Optional `MC+1`), used in folders, files and module names (`mc_1.py`, `mc_plus_1.py`); `design/ID_MAP.md` maps old ids; `tools/ids.py` is the authority. |
| `HUMAN_DIRECTIVES 18` | (from 2026-11-26) An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: sizes may shrink so the longest part fits 180 mm, but every fit (holes, pegs, slots, snaps, clearances, anything that meets a bought object) keeps its native value; `tools/cad_check.py` fails any fit more than 0.01 mm off. Spec line: "A1 mini: native fit" or "A1 mini: separate version, fits kept". |
| `HUMAN_DIRECTIVES 19` | Localized editions get at most 5 judge rounds (was 3); the English limits do not change. |
| `HUMAN_DIRECTIVES 20` | en-US is English only on US Letter: the A4 layout with 6.4 mm top and bottom margins, page scaled to 99 %, body text 10.9 pt accepted for en-US only, page number inside the text block; metric units kept; paper names changed (A4 → Letter, A3 → 11 × 17 in Tabloid). |
| `HUMAN_DIRECTIVES 21` | Families get one print pack per episode, `.3mf` only: `bed_220mm/` (reference printers and any bed of 220 × 220 mm or more, fewest plates) and `bed_180mm/` (A1 mini, more plates or the separate version), plus `single_parts/` and `HOW_TO_PRINT.md`. `.stl` stays as input to the mesh checks. No plate file has been verified in a slicer. |
| `HUMAN_DIRECTIVES 22` | Traces: `tools/trace.py` records every stage and every score under 4 with one cause (brief-gap, tool-gap, contract-gap, spec-gap, fix-regression, judge-conflict, judge-noise, one-off); recurring findings become lessons; retrospectives apply them with proof; rubric changes need the owner. |
| `HUMAN_DIRECTIVES 23` | (from 2026-11-30) The next round's judges are computed by `tools/judge_plan.py`; the script is reviewed (stage 2C) before anything is drawn; page-2 hazard lines are pre-checked; a retrospective after every episode. |
| `HUMAN_DIRECTIVES 24` | (from 2026-12-01) The Grown-up check runs from page 2 onto page 3 without a break; no text sends the reader back to an earlier page; 267 mm at full type size is the stop for a page, 10 % free height only a target; no safety line cut or type shrunk to fit; new booklets 14 pages (the nine earlier ones stay 12). Wrong map-circle numbers must be caught by a check (`tools/check_stations.py`). |
| `HUMAN_DIRECTIVES 25` | (from 2026-12-03) Pages and print weight are penalized, not forbidden. Page ladder 12 → 14 → 16 (`tools/page_ladder.py`): one trim pass when within 12 %, 14 pages = 1 point, 16 = 2 points and no 5 from judge N, over 16 held. Print tiers: light ≤ 72 g / 3.6 h (0), medium ≤ 90 g / 5 h (1, one shrink pass), heavy ≤ 150 g / 8 h (2, second shrink try and a reason, no 5 from A or B), very heavy above (3). Walls that stay: safety, bed fit, type ≥ 11 pt, session caps. Friction-held syringe pressure is allowed; a kitchen sink or washing-up bowl joins the home kit. |
| `HUMAN_DIRECTIVES 26` | (from 2026-12-05) At most 3 judge rounds, then `tools/judge_plan.py --decide` and a closing check; this replaced 4 rounds plus a rework cycle. F and L at 5 are never waived; no judge under 3 passes; at most 2 `--touched` letters. Run-scheduling parts are run management. |
| `HUMAN_DIRECTIVES 27` | (from 2026-12-05) Judges C, D, E, H and P pass at 3 for episodes not yet passed; K, M, Q, A, R, B, N, G need 4; F and L need 5. Every episode is "not built or tested" until one adult build from released files is recorded. |
| `HUMAN_DIRECTIVES 28` | (from 2026-12-10) The year's Core top-up cap is 40 EUR (was 25 EUR); a top-up books what a family really pays. |
| `HUMAN_DIRECTIVES 29` | (from 2026-12-10) A printed part is never the pressure boundary of a hand-squeezed bottle, even an open one; DY-1 was redesigned without a squeezed bottle. |
| `HUMAN_DIRECTIVES 30` | A pre-check failure in a file the running agent does not own is fixed by the orchestrator or a named fixer; only a change to a safety line, or money above the 40 EUR cap, goes to the owner. |
| `HUMAN_DIRECTIVES 31` | (from 2026-12-12) Every non-printed item is a standard item findable in ordinary shops in every project country; booklets name items by what they are and their size, never by shop or brand; a top-up price is typical across sellers; an item from one shop or a lab catalogue is a judge B score-1 finding. |
| `HUMAN_DIRECTIVES 32` | Locale priority (it-IT and en-US first, others paused until the Core year passed). Run management, not a content rule. |
| `HUMAN_DIRECTIVES 33` | (from 2026-12-22) Optional episodes are developed in English only, until the owner says otherwise: the British English master, no en-US edition, no translation. |
| `HUMAN_DIRECTIVES 34` | (2026-12-23) Optional episodes are short activity cards: 4 pages (6 when the safety text or the steps need them), no story, seven judges. A card is shorter because the story is gone, never because a warning is. |

Directives 1, 5, 6, 7 and 13 are run management (how the orchestrator was operated), not content rules.

### Answered and open questions

| Key | Question and answer |
|---|---|
| `Q-002` | Rendered PDFs embed macOS system font subsets. Open: the repository ships no font; bundling a permissively licensed font is not done. |
| `Q-003` | Does a hand-squeezed capped bottle (FL-3, Cartesian diver) pass rule 20? Default applied: a hand squeeze passes, any pump, plug or gas fails. Never answered by the owner; see open questions. |
| `Q-004` | No slicer has been run; grams and hours are volume-model estimates. Open. |
| `Q-005` | Bench test of a printed MS-1 balance. Open; nothing printed. |
| `Q-006` | Rework cycle for held items. Superseded (`HUMAN_DIRECTIVES 26`). |
| `Q-007` | Judge A needs sliced and printed parts for a 5; on design evidence it gives at most 4. Slicer run recorded on 2026-12-22 (`release/slicer.json`). Open: no recorded test print. |
| `Q-008` | Does adult preparation count inside the 45 / 60-minute session cap? Open; booklets disclose prep separately ("+10 prep"). |
| `Q-009` | The grams estimator was optimistic; corrected to 0.85 mm skin + 20 % infill. Answered by `HUMAN_DIRECTIVES 9`. |
| `Q-010` | Extra round for held items. Superseded by new judging cycles. |
| `Q-011` | Does the bilingual page pass a print-and-read test with a child? Deferred by the owner; not done. |
| `Q-012` | The 12-page booklet did not fit US Letter. Answered by `HUMAN_DIRECTIVES 20`. |
| `Q-014` | The localization research evidence is not spot-checked; a locale is never failed on a quote from it alone. |
| `Q-015` | Page-2 parts-tray tiles (28 mm) cannot hold long translated names. Accepted as a known limit for existing booklets. |
| `Q-016` | MC-1 "it does not snap" is read two ways by translators. Open; judges read each locale as it stands. |
| `Q-017` | Text drawn into the art cannot be translated. Known gap; new art uses caption units. |
| `Q-018` | Words drawn in comic art stay at least 10 pt after the bilingual shrink (11 pt elsewhere). Answered. |
| `Q-019` | Passed batch-1 episodes got the "A1 mini: native fit" line. Answered. |
| `Q-020` | Parts over 180 mm: scaling answer superseded by `HUMAN_DIRECTIVES 18`; such parts are redesigned to fit natively. |
| `Q-021` | MC-3's 9–12 box explains why the story's reading is above half and says the child's may be about half. Answered. |
| `Q-022` | No physics engine; plain Python models. Closed. |
| `Q-023` | The two design-of-experiments episodes accepted (FL-5 later changed to two tilts, `Q-042`). |
| `Q-024` | Topic codes accepted. |
| `Q-025` | Booklets of the first batch name repository paths for print files; the public download location replaces them at publication. |
| `Q-026` | The en-US page number is 6 pt, at the bottom right of the text block, because no larger number fits every page without touching content. Default kept. |
| `Q-027` | MS-1 en-US page 2 names the English map path (no room for the longer one). Default kept. |
| `Q-030` | Stray locale folders deleted. Run management. |
| `Q-031` | An en-US edition may trim one non-safety page-2 prompt to keep its page count. Answered. |
| `Q-032` | Wrong map-circle numbers in FL-2 and FL-3 fixed; `tools/check_stations.py` keeps them fixed. |
| `Q-033` | FL-4 takes whichever design is clearest for the family. Answered (`HUMAN_DIRECTIVES 24`). |
| `Q-034` | Which 0.5 L bottles suit MS-2? Moot while MS-2 uses a printed tank; no bottle measured. |
| `Q-036` | FL-5 may change for ease of use; caps and safety rules unchanged. Answered. |
| `Q-037` | 267 mm is the page stop; 10 % free is a target. Answered. |
| `Q-038` | MS-2 uses a simpler, steadier setup; the adult text continues onto a second page. Answered. |
| `Q-040` | A syringe holding pressure by its own friction is allowed; a plug, valve, pump or gas source still fails; a syringe-line episode tells the adult to pull the plunger back before undoing a join. |
| `Q-041` | No fixed page count: the page ladder decides 12, 14 or 16 (`HUMAN_DIRECTIVES 25`). |
| `Q-042` | FL-5 uses two tilts; sink or washing-up bowl in the home kit; an effect is judged over simulated homes (not visible in under 5 %, clear in at least two thirds), not on every worst case at once. |
| `Q-043` | No printed part as the boundary of a hand-squeezed bottle (`HUMAN_DIRECTIVES 29`). |
| `Q-046` | A top-up books the whole pack a family must buy; cap raised to 40 EUR (`HUMAN_DIRECTIVES 28`). |
| `Q-047` | One contract fix allowed for DY-1. Run management. |
| `Q-048` | DY-5 prints in PLA by default; LW-PLA is "better if you own it"; nothing booked. |
| `Q-049` | One contract text fix allowed for CH-2 (a science line over the 6–8 reading cap). Run management. |
| `Q-050` | Contract fixes allowed for BI-2; the pre-check accepts numbered variants of one part. Run management. |
| `Q-051` | Three DY-1 safety lines reworded by the owner (watch every rocket; nose open on the first try, folded soft after; fetch only after the blower's mouth is off the straw). |
| `Q-052` | Standard materials only (`HUMAN_DIRECTIVES 31`); BI-3 and BI-4 use standard aquarium air tube, 4 mm inside, 6 mm outside. |
| `Q-053` | FL-4 reworked for the standard 4/6 mm air tube, then a closing check. |
| `Q-054` | DY-1 allows a large indoor hall (ceiling at least 3 m over a 10 m lane, nothing breakable within reach); the nose-fold timing is stated. |

### Unit ids

| Key | Unit |
|---|---|
| `U0.1` | Toolchain check and one proof render of every paper format. |
| `U1.1` | Seed catalogue from the two research files. |
| `U1.2` | Research plan: 12 topic rows × 5 source groups = 60 cells, at least 480 queries (8 per cell, 2 non-English). |
| `U1.3` | Fan-out web search with measured quotas; printer compatibility draft. |
| `U1.4` | Depth pass: every candidate full, partial or thin by sources, materials, time and failure modes. |
| `U1.5` | Consolidated research report and coverage matrix. |
| `U2.1` | Analysis of the example booklet provided for analysis: structure and craft only, giving the episode template on the 5E spine. |
| `U2.2` | Map analysis and the marking mechanic. |
| `U2.3` | `design/GUIDANCE.md`, with a cold-reader test. |
| `U3.1` | Draft judge panel. |
| `U4.0` | Final rubrics in `judges/JUDGES.md`, anchors 1/3/5 with their evidence basis. |
| `U4.1` | Triage: KEEP, MODIFY (at most 40 % of the selection) or EXCLUDE (PCB or microcontroller always excluded), then selection. |
| `U4.2` | Judge calibration on two mock packages: at least 80 % of blocking fixes must name a file and section. |
| `U4.3` | Journey design: dependencies, arcs, 52 generic weeks with 10–16 buffer weeks, weekly print load cap, batches. |
| `U4.4` | Story bible, style sheet, symbol library and the distinctiveness check (rule 37a). |
| `U4.5` | The journey map (A3 landscape, at least 10 mm margins, greyscale-legible; sticker sizes at least 30 mm for 6–8). |
| `U4.6` | Production: prepare every episode, build the current batch. |
| `U4.6a` | Printer compatibility: bed sizes and stock profiles fetched per reference printer (`print/compatibility.md`). |
| `U4.6b` | Prepare: spec and premise for every selected episode. |
| `U4.6c` | Build: contract, CAD and script, script review, illustration and layout, render, pre-check and pre-review, judge rounds, retrospective (the stages listed at the top of this page). |
| `U4.7` | Batch hand-off. Run management. |
| `U4.8` | Licence and fair-use review of the whole repository (judge L), then whole-journey judging by H, C, G, F and K. |
| `U4.9` | Release files: map, README, INDEX, YEAR_BOM, print queue, GAPS. |

## Open questions that remain

- **Slicer check.** Done on 2026-12-22 for all 36 episodes, and by 2026-12-30 for the activity cards, with `tools/slice_check.py`; the Core booklets still carry the volume-model estimate.
- **Physical test prints.** No recorded adult has printed and built an episode from the released files; fits, water-tightness, stability and visible effects are unconfirmed.
- **Fonts.** Rendered PDFs embed macOS system font subsets; a bundled, permissively licensed font would make renders identical everywhere.
- **Native read-aloud.** No edition has been read aloud by a native speaker or tested with a child.
- **Hand-squeezed bottle.** FL-3's Cartesian diver squeezes a capped bottle by hand; it passes on the reading that only stored, pumped or reaction pressure is barred, and the owner has never confirmed that reading.
- **Session time.** Whether adult preparation counts inside the 45 / 60-minute cap is not settled.

## Design analyses left out

Two working analyses are not published: a study of an example booklet provided for analysis, and a study of that example's fold-out map. Both described a commercial work and are left out on purpose. What a contributor or judge needs from them is kept in `design/GUIDANCE.md` §3, `design/BOOKLET_TEMPLATE.md`, `design/JOURNEY.md` and `map/marking_mechanics.md`. This section restates the rules that those files lean on, in neutral terms.

**Episode template (the ten beats and two fixed boxes of `design/GUIDANCE.md` §3.1).**
- Word and length limits per beat: Hook at most 60 words for 6–8 and 120 for 9–12, mostly pictures; Explorer's Question one box of at most 15 words; Story Return 2–4 panels and at most 50 words; Next Pull one panel and at most 20 words, a question or a clue, never a cliff-hanger that blocks closure of the episode.
- Build steps carry at most 12 words of caption, one state change per step, and the picture carries the step.
- Every text block names its reader (child 6–8 read aloud, child 9–12 alone, adult helper) and follows the reading level of rule 15.
- Proportions: pictures take at least 60 % of the booklet area overall; the story beats (Hook, Story Return, Next Pull) take at most 30 % of the pages.
- Adult helper lines (dialogic questions, guided-discovery prompts) live in the Grown-up check box and in small helper tips, never in the child's reading blocks.

**Marking the journey (the map).** Three ways to mark progress were compared against these needs: A3 landscape printed in colour or greyscale, marked with a pencil or home stickers, one station per episode in journey order, arcs as visible regions, mark areas of at least 30 mm for 6–8, no information carried by colour alone, and marks that must not become the reason to do science.
- *Child-drawn stamps*: in a 32 mm circle the child draws what they saw (9–12 may add three words). Chosen. The mark is the child's own record, which is informational feedback; the risk is a child who dislikes "spoiling" the map, answered by a pencil default and a "messy is fine" line.
- *A coloured trail*: the child colours or hatches the segment to the next station. Chosen, combined with the stamps. It makes the order and the build-on links visible; the risk is pressure to finish near the end of an arc and around missed weeks, answered by rest stops for buffer weeks and by saying the trail can be walked in any order within an arc.
- *A passport with stickers and badges*: not chosen. Expected rewards for an interesting task can reduce later interest, it needs a second printed item and a sticker supply (a top-up cost), and it turns the map into a collection.
- The first episode introduces the map in its Stamp Moment with a worked example: the characters draw their own first stamp and colour the first segment, and a helper tip says "draw what you saw, not a perfect picture".
