# Triage brief (U4.1): read this whole file before you start

Project root: `.`. Write only inside it.

## Goal
Give every candidate in `research/candidates.jsonl` in your ID range exactly one verdict. These verdicts drive the selection of a **Core** set of 36 and an open-ended **Optional** set. The project is an open-source, year-long home science programme for children aged 6–12. It uses one consumer FDM 3D printer plus household materials, and each experiment comes with an illustrated story booklet. Read `HUMAN_DIRECTIVES.md` (Core and Optional sets) and `design/GUIDANCE.md` §2, §5 and §7 (home kit, printing, safety) first.

## Verdicts (MASTER_PROMPT §6.4 U4.1)
- **KEEP**: fits the printer plus HOME_KIT as it stands.
- **MODIFY**: say exactly what in the original does not fit (motor, PCB, reagent, heat, cell, sharp tool, proprietary part, non-household optic, glass) and give the modification that keeps the learning goal. Standard substitutions:
  - motor → hand crank, rubber-band drive or falling-weight drive
  - proprietary gear or frame → printed part
  - lens → water-drop lens or a costed top-up lens
  - pH indicator → red cabbage
  - non-Newtonian fluid → cornstarch
  - gas generation → citric acid + baking soda in an open vessel
  - catalase → yeast
  - glass mirror → foil or acrylic
- **EXCLUDE**, with one reason code: `safety`, `cost`, `concept-lost`, `duplicate` (name the CAND id it duplicates), `pcb` (any PCB or microcontroller is EXCLUDE), `no-print-role`, or `out-of-scope` (electronics track, app).
  - Use `no-print-role` when the printer adds nothing meaningful. The programme is printer-first: the printed part must do real work (a mechanism, a jig, an instrument body, a mould, a gauge).

HOME_KIT (nothing else is free):
- **craft:** paper, card/cardboard, rubber bands, white glue, tape, string, straws, paper clips, pencils, markers, aluminium foil, cling film, plastic bottles, yoghurt pots, bottle caps, corks, wooden skewers (adult-cut), child-safe scissors (9–12 band only, with an adult present)
- **physics:** needle-free syringes (5/10/20 ml), flexible tubing or straws, marbles, small balls, coins, washers, a smartphone with torch and camera, a ruler, a kitchen scale, a measuring jug, a clock or timer
- **kitchen:** water, kitchen salt, sugar, vinegar, baking soda, cornstarch, cooking oil, food colouring, lemon or citric acid, yeast, red cabbage, dried beans or seeds, milk, eggs, Epsom salt, dish soap, ice

Top-ups (polarising film, a small lens, one magnet) cost money from a whole-year budget of €25. Flag any top-up you need, with an estimated cost.

**Safety floor.** Any of the following is EXCLUDE `safety`, or a MODIFY that removes it:
- flame, mains power, heating above warm tap water
- chemicals outside the kitchen list
- lasers, glass mirrors
- microbial culturing
- balloon fragments for ages 6–8
- button or coin cells (or any battery)
- a sealed container under gas or reaction pressure, or a plugged syringe under pressure
- more than one magnet, unless it is at least 25 mm or glued into a printed cavity
- loose parts under 30 mm for young children, unless they are captive
- sharp tools in a child's hands
- unguarded launched or rotating parts aimed anywhere near people

## Output
Write **early and often**: one JSON object per line, appended as you go, to `experiments/triage.part-<N>.jsonl`. `<N>` is the part number you were given. Every 2 minutes, overwrite `workers/<id>.heartbeat` with one line: `utc, step, items_done, note`. When you finish, create `workers/<id>.done`.

Fields:
```json
{"id":"CAND-123","name":"...","verdict":"KEEP|MODIFY|EXCLUDE","reason_code":"(EXCLUDE only)",
 "does_not_fit":"(MODIFY: what in the original fails)","modification":"(MODIFY: the change that keeps the concept)",
 "concept":"one sentence: the single science idea","row":"R01..R12",
 "bands":["6-8","9-12"],"difficulty":1,"session_minutes":40,
 "printed_role":"what the printed part(s) do, rough size",
 "topups":[{"item":"","eur":0}],"season_flag":"none|night-sky|outdoor-warm|outdoor-cold",
 "licence_class":"allowed|redesign-from-concept",
 "scores":{"wow":1,"learning":1,"printer_centrality":1,"robustness":1,"buildability":1},
 "open_result":"one line: what the child finds out that cannot be seen by looking at the parts",
 "glider":false,"note":"one line, optional"}
```

Field notes:
- **`buildability` (1–5)** predicts how many judge rounds a booklet will need. Score high when: the result is a count or a reading on a printed scale (not a judgement by eye); the answer can be kept out of the pictures until the test (`open_result` is easy to write); there are ≤ 8 printed pieces and no bought object that must fit a printed bore; nothing from home is needed; no loose item under 30 mm; every step is one action. Batch 1 spent most of its rounds on exactly these points (picture fidelity, reproducibility of a measurement, loose small parts, BOM mismatches).
- **`open_result`**: if you cannot write it, the experiment has no surprise to protect and the story will not need it; prefer another candidate.
- **Rows:**
  - R01 mechanics & simple machines
  - R02 fluids & hydraulics
  - R03 optics & light
  - R04 sound & waves
  - R05 electricity & magnetism without motors or cells
  - R06 energy & motion
  - R07 materials & kitchen chemistry
  - R08 biology & microscopy
  - R09 earth, weather & astronomy
  - R10 maths & geometry made physical
  - R11 measurement & instruments
  - R12 logic & computation without electronics
- **difficulty:** 1 = an easy first build (≤ 3 printed parts, sure result); 2 = moderate; 3 = stretch (multi-part assembly, finer observation).
- **licence_class:** `allowed` only when the licence field is one of Apache-2.0, MIT, BSD, CC0, CC-BY-3.0/4.0, CERN-OHL-P or public domain. Otherwise use `redesign-from-concept`. Seeds count as `redesign-from-concept`.
- **scores:** each 1–5. Base them on the candidate data. Be honest and conservative.
- **Duplicates:** many candidates are the same idea (several syringe hydraulic arms, several sundials and so on). Keep the best-documented instance and EXCLUDE the rest as `duplicate` of it. This applies within your range. For likely duplicates outside your range, name the other id in `note` rather than excluding.

## Method
Work from the JSON fields: name, core_concept, printed_parts, non_printed, needs, licence and urls. You **may** open a candidate's URL with WebFetch when the data is too thin to judge. Keep this to at most 25 fetches in total, and do not pass page text through shell commands. If a site returns 403 or is blocked, do not work around it; judge from the data you have.

Use Python (`.venv/bin/python`) to read the JSONL. Make the judgements yourself, item by item: do not keyword-classify in bulk. Write your own helper scripts in `scratch/triage-<N>/` only.

When you are done, reply with:
- counts by verdict
- the 10 strongest KEEP or MODIFY items in your range
- any glider candidates
