# Prepare brief (U4.6b): spec + premise for each experiment in your range

Project root: `.`. Write only inside it.

## Read first
- `HUMAN_DIRECTIVES.md` (private: read the one-line rules in `docs/how-this-was-made.md`)
- `design/GUIDANCE.md`, all of it: home kit, printing, safety, pedagogy and the episode template
- `design/STORY_BIBLE.md`: the cast, its rituals and the arcs
- `design/JOURNEY.md`: week, arc and what each Core episode builds on
- `experiments/selection.json`: your items, their source `cand`, row, bands, difficulty, `builds_on`, `reuses` and `branches_from`
- `experiments/SPEC_TEMPLATE.md` (sections 12–15 are new: the answer and story need, the measurement procedure, the page plan, what depends on what)
- `print/fit_coupon/print_notes.md`: the S/M/L variant convention for parts that hold a marble, straw or syringe
- For each item, its triage line in `experiments/triage.jsonl` (the modification, top-ups and printed role) and its source candidate in `research/candidates.jsonl` (URLs, materials, licence)
- Skim `judges/JUDGES.md` once: the 15 judges who will score this work, especially F (safety checklist), G, M, N and P

## For every experiment id in your range, in order
1. **`experiments/<id>/spec.md`**, following `experiments/SPEC_TEMPLATE.md` exactly, with every section filled in.
   - **One concept.** Make the 6–8 and 9–12 differences real, not cosmetic.
   - **Printed parts.** Design them yourself, in words: name, function, rough size in mm, and filament class. Every part must:
     - fit 170×170×170 mm;
     - print without supports (overhang ≤ 45°, bridge ≤ 20 mm);
     - have walls ≥ 1.6 mm if load-bearing;
     - design to ≤ 3.6 h and ≤ 72 g (target); above that it is penalized, not forbidden (print tiers, HUMAN_DIRECTIVES 25: medium ≤ 90 g / 5 h, heavy ≤ 150 g / 8 h with a `Heavy print:` line). Above the target, do one shrink pass and record it in §8 as a `Shrink pass:` line (before → after, what was tried, why it cannot go lower) — HUMAN_DIRECTIVES 9.

     Name S/M/L variants for any bore that holds a bought marble, straw or syringe. Give every fit one adjustable feature (a slot, wedge or tape shim).
   - **The printer must do real work.** It makes the mechanism, the instrument body, the jig or the mould, never a decoration.
   - **Home kit only.** Anything outside it is a top-up with a € cost and a justification. Every item is a standard one found in many countries, named by what it is and its size; never a shop or brand, never a lab-catalogue size; the price is typical, checked at more than one seller (HUMAN_DIRECTIVES 31). Write it to `experiments/<id>/topups.csv` with header `exp_id,item,qty,unit_cost_eur,line_total,justification,source_url`. Do **not** edit `release/topup_ledger.csv`; the orchestrator merges.
     - Core budget: €40 for the whole year (HUMAN_DIRECTIVES 28).
     - Already allocated: one ≥ 25 mm magnet (€3, bought for EM-1 and reused in EM-2) and diffraction-grating film (€2, OP-3).
     - Reuse these where you can.
   - **Safety.** Go through rules 17–22 item by item. Write what the adult does and what the child does. Any part under 30 mm is captive or adult-handled. No balloons for 6–8. No sealed pressure. Launched parts are blunt, aimed away from people, and guarded.
   - **Failure modes.** At least 4, each as symptom → cause → recovery: the designed expected-failure moment (productive failure), one row per fit variant, and the most likely household-item problem. No recovery uses a blade, sanding or a tool outside the kit.
   - **Few parts.** Every part must earn its build step, its picture and its recovery rows. If an existing feature can do the job, leave the part out (MC-1's paper flag drew nine judge findings before it was removed). Plan for ≤ 65 g so a later fix has headroom under 72 g.
   - **The answer and the story need (§12).** Write the result in one sentence, list what would give it away, and give answer-bearing parts neutral names. The hook must be a problem that only the child's own result resolves.
   - **Measurements (§13).** A complete procedure (start and end reference, tool in this booklet's kit, who holds, who reads) and the list of numbers the adult is told to expect; the CAD stage will compute them.
   - **Models: one named zero, and recompute** (LESSONS 60; FL-5 stage 1). Every height or length in a model or a calculation is measured from a named zero (the water surface, the table, the hole, the base), the same zero as the mark or rim it is compared with; name it next to each input. When an input changes, compute the mass of the parts and the session time again, and write the new figures in the spec.
   - **Science.** It must be correct (judge M), and must not create a misconception. Keep "why it works" honest at each band.
   - **Builds on.** Use `builds_on` and `reuses` from `selection.json`. For Optional items, add `branches_from` and what the family must have done first.
   - **Licence provenance.**
     - The source candidate's URLs and licence.
     - Say "redesign from concept: no geometry, text or images copied" unless the licence is in the allowed list (Apache-2.0, MIT, BSD, CC0, CC-BY-3.0/4.0, CERN-OHL-P, public domain). In that case, write the attribution line.
     - Never use a brand name in the title or the child-facing text.
2. **`content/<id>/premise.md`**, half a page on the episode template:
   - **Header line:** session time per band, adult prep, materials.
   - **Hook:** what puzzle turns up where in the Spindle Street world, for which character. It cannot be solved without the experiment's result.
   - **Explorer's Question:** ≤ 15 words.
   - **Prediction Moment:** what each child guesses (the Guess-then-Go ritual), with different guesses, at least one wrong, each with a child's reason. The Explorer's Question and the guesses must not contain a give-away word from spec §12.
   - **Expected failure and retry:** who fails, how, and the fix.
   - **Story Return:** how the child's result solves the hook (name the result).
   - **Recall:** the one plain sentence that restates the earlier idea, with no adventure number or title.
   - **Stamp Moment:** what the child draws in the circle.
   - **Next Pull:** a clue towards the next Core episode in journey order, or, for Optional items, back to the trail.

   Use the cast faithfully: traits, flaws, growth stage for that point in the year, and Coil's antenna punctuation. Ines never demonstrates. Children predict, fail, retry and explain.
3. **`experiments/<id>/status.json`**:
   ```json
   {"exp":"<id>","tier":"core|optional","batch":N_or_null,"status":"prepared",
    "steps":{"spec":"done","premise":"done","cad":"deferred","content":"deferred","render":"deferred","gate":"deferred","panel":"deferred"},
    "checksums":{}}
   ```
   For Core, the batch is `ceil(n/5)` (MS-1..005 → 1, and so on). For Optional, it is `null`.

## Working rules
- Use the Write tool for files. Never pass fetched or human text through shell command strings.
- You may WebFetch a source URL (at most 20 fetches in total) when you need a detail such as dimensions, a failure mode or a time. Do not work around blocks. Log any page you fetch by appending a CSV row to `research/workers/url_ledger.part-prep-<id>.csv` with header `url,fetched_utc,http_status,source_class,read_or_skimmed,used_for`.
- Every 2 minutes, overwrite `workers/<id>.heartbeat` with a line `utc, step, items_done, note`. Every 15 minutes, append one line to `PROGRESS.md` in the form `[UTC] U4.6b <id> <id> prepare k/N — ... — elapsed — ETA`. Create `workers/<id>.done` when you finish.
- Write each item completely before starting the next, so partial progress is usable.
- When you finish, reply in at most 12 lines: the items prepared, any item where the concept could not be kept safe or printable, and top-ups added.
