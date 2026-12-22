# Stage 2A brief: CAD, meshes and print notes — adopted 2026-11-20 (generator-only)

Read `experiments/BUILDER_BRIEF.md` §0–§1 first. You own `experiments/<ID>/cad/` and may update the as-built numbers in `experiments/<ID>/spec.md` (front matter, §7, §8, and every §9, §11, §13, §14 and §15 line your CAD makes stale: a size, a count or a part name; LESSONS 4) and the `parts`, `variants` and `depends_on` entries of `contract.json`. Runs in parallel with the story script: **do not rename a part or change a count without writing it to the contract**, because the script author reads it.

## Read
- `experiments/<ID>/spec.md`, `experiments/<ID>/contract.json`
- `tools/cadlib.py`, `tools/cad_check.py`, `tools/check_mesh.py`, `tools/notes_table.py`
- Reference CAD: `experiments/MC-1/cad/mc_1.py` (structure, `assembly_checks()`, the frozen module-2 gear, 8.0 mm pin, 8.45 bore, `BOARD_T`, knob interface) and its `print_notes.md`. `import mc_1` for anything you reuse; never invent a second standard.
- `print/compatibility.md`, `print/fit_coupon/print_notes.md`; `judges/JUDGES.md` sections A and K (anchors only).

## 1. Source: `cad/<id>.py` (build123d)
- **Every dimension that sets a fit, a clearance, a wall or a travel is a named module-level constant** with a comment giving its fit class (press −0.05…+0.10, location +0.15…+0.25, free/rotating +0.35…+0.50, +0.15 on any bore that receives a bought object). No numeric literal inside a geometry call on a line that makes a bore, pin, slot, hole, gap or clearance. Scan the whole file before you finish, not only the parts you think of as fits. (MS-1 r1, r2, r17 A; MC-1 r1 A)
- **Every fit has one adjustable feature** (S/M/L variants 0.15 mm apart, a slot, a tape shim) and the variant letter is marked on the part with `cadlib.stroke_text()`. Never `Text()`. (MC-2 r7 L)
- **First-layer chamfer** (0.4 mm) on the bed-face edge of every bore and on every edge that enters a bore. (MA-1 r1, r13 A)
- **Each part is modelled in its print orientation**: flat on the bed, no supports, overhang ≤ 45°, bridges ≤ 20 mm, walls ≥ 1.6 mm load-bearing and ≥ 1.2 otherwise, largest dimension ≥ 30 mm or captive.
- **Marks the booklet relies on are geometry**: scale lines, arrows, letters, "this side up" marks are cut ≥ 0.6 mm deep and ≥ 3 mm tall, placed so they survive lightening windows. (MS-1 r2 Q, r9 A; MC-1 r8 D)
- Use `extrude(..., both=True)` from the mid-plane for through-cuts. (MC-3 r1 A)
- **Outside sources** (LESSONS 18): any dimension or method taken from an outside source (a library, a datasheet, a standard, a published design) gets a source line in the CAD file next to the constant (`# source: <title>, <URL>, <licence>`), a row in spec §11 (Licence provenance) and in the print_notes "Licence" line. Name every such URL in your reply, so the orchestrator adds the NOTICE.md and url_ledger rows. No source line, no outside number.

## 2. `assembly_checks()` — asserts, run at every export
1. Every mating pair: opening ≥ mating section + declared clearance, at nominal and at ±0.15 mm.
2. Every hole and interface **on the exported solid** (a point on the hole axis is not inside the part).
3. Posed assembly in each state the booklet shows: no two parts intersect (`(a & b).volume < 1 mm³`), moving parts clear the frame through the full turn.
4. Snap fits: strain ε = 1.5·t·y/L² ≤ 1.5 % across layers, ≤ 3 % along layers, at the worst tolerance. Every press or snap fit can be undone by fingers; say how. (MA-1 r7 A, r1 K)
5. The mechanism does what the booklet claims with the parts printed: every count, travel, ratio and reading in `contract.measurements` is **computed** here.
6. Household items: every pocket, bore and clearance holds for the smallest and the largest allowed item. (MC-3 r1, r2 K)
7. Mass sanity: the `check_mesh` estimate is ≥ 0.25 × solid volume × 1.24 g/cm³ for every part, and a light-tier design keeps ≥ 10 % headroom under 72 g. (MA-1 r8 A)
8. **Raised loads and loose parts** (LESSONS 49): for every part that carries a raised load, compute the sideways push (in N, at the load's centre of mass) that tips it, at its worst height. Write it in `cad/print_notes.md` as "model estimate, not bench-tested". A removable part next to a tube, string or hand has positive retention (a catch, pin, slot or lip), never only gravity; assert the retention on the exported solids. (FL-4: about 0.5 N tipped the lift, and gravity alone held the cradle)

## 3. Machine-readable outputs (new; the other stages and the pre-check read them)
- `cad/out/*.stl`, `*.3mf`, `preview/*.png` via `cadlib.export_part`.
- `cad/check_mesh.json` via `$P tools/cad_check.py <ID> '{"part":qty,...}'` → must exit 0 (every part passes its mesh checks and fits the bed) and prints the **print tier**. `within_caps: True` is the light tier and the aim; a heavier tier is allowed with the lines the tool asks for in spec §8 (BUILDER "ladders, not walls", HUMAN_DIRECTIVES 25).
- **`cad/parts.json`**: for each part `{id, name, qty, bbox_mm, min_wall_mm, role, load_path: true|false, small: true|false, marks: ["what is cut into it"], print_face: "which face is on the bed"}`. Names and counts equal the contract.
- **`cad/oracle.json`**: `{measurement id: value}` for every entry of `contract.measurements`, computed by running the child's written procedure on the model (same sample positions, same references), plus any motion profile the story describes as an ordered list of phases, for example `{"profile_A": ["rest", "rise", "fall"]}`. Text is later asserted against it. (MC-2 r1 K, r4 M; MC-3 r8 M) A result the child reads by eye (a copy seen in a mirror, a picture on a screen, a mark level with a rim) is computed from the eye or viewing position the booklet states, with sight lines against the real part heights, not from the ideal formula; write that position into `oracle.json` and as a named point in `features.json` (LESSONS 68; OP-2: an eye 30 cm above the paper sees over the 56.6 mm mirrors; FL-5: flag H below the rim).
- **`cad/features.json`**: named points for the illustrator, in part coordinates: for every hole, mark, arrow, scale line, knob and face the booklet will point at, `{part, feature, xyz, face}`. Figures take arrow targets and label positions from here. (MC-1 r7 Q root cause; MC-2 r14 Q)
- `cad/notes_rows.json` then `$P tools/notes_table.py <ID>`.
- **Required: `cad/out/bed_180mm/`**, the A1 mini plate folder, written by `$P tools/a1mini.py <ID> [--brim part]` (one `.3mf` per plate, a top-view `.svg`, `plates.json`), and an `a1mini` block in `check_mesh.json` with `all_parts_fit: true` (pass `--brim part` to `cad_check.py` for every part whose print notes ask for a brim). A1 mini rule: Every printed part of every episode, in its stated print orientation and with the brim or skirt its print notes ask for, must fit the verified A1 mini printable area of 180 × 180 × 180 mm, and on the A1 mini the whole 180 mm is used (no edge margin). If the native design already fits, the episode says so ("A1 mini: native fit") and ships A1 mini plate layouts. If any part does not fit, the episode ships a separate A1 mini version ("A1 mini: separate version, fits kept", followed by the parts that differ), with its own plate layouts and fit checks, and names it in the booklet's printing note. An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself fits 180 mm, so that no separate version is needed. The per-episode caps are checked on the reference estimate. An episode without a native fit or a separate version is not ready for judging. Write the spec line `A1 mini: native fit` or `A1 mini: separate version, fits kept` followed by the parts that differ; a separate version is offered by the module as described under "A1 mini version" below, and `tools/cad_check.py` proves that every fit kept its native value.
- **Required: `dist/print/<ID>/`**, the print pack, written by `$P tools/print_pack.py <ID>` after `tools/a1mini.py` (HUMAN_DIRECTIVES 21): `bed_220mm/` (plates for a bed of 220 x 220 mm or more: native parts, fewest plates) and `bed_180mm/` (plates for the A1 mini; the separate 180 mm design if a native part is over 180 mm), the fit variants and the single parts as `.3mf`, and `HOW_TO_PRINT.md`. Design for the 220 mm bed first: the 180 mm bed is the exception, not the size that shapes the parts. Re-run it whenever a part or a plate changes.

### A1 mini version (HUMAN_DIRECTIVES 18, 2026-11-26): how a CAD module offers it
Only an episode with a part over 180 mm needs this; first try to make the native design fit 180 mm. The module offers two things, and `tools/cad_check.py` uses them when a native part does not fit:
- **(a) `a1mini_build(target_mm=180.0)`**: builds every part of the A1 mini version from the parameters for the target size and returns `{part name: shape}` (build123d shape or trimesh mesh), or `({part name: shape}, {fit name: value used in mm})`. Overall sizes may shrink; fits are not touched. If the version has a different number of a part (two short strips instead of one long one), give `A1MINI_QTY = {part name: qty}`; otherwise the native quantities are used.
- **(b) `A1MINI_FITS`**: one entry per fit, `{"name", "native_mm", "meets", "measure"}`. `meets` is `"printed: <part>"` or `"bought: <object>"`; list every hole, peg, slot, snap and clearance and every size that meets an object we do not print. `measure(parts)` (recommended) measures the fit on the shapes that (a) returned, so a scaled shape cannot pass by reporting the old number.
- **What the check does:** it builds (a) into `cad/out/bed_180mm/parts/` (`.stl`, `.3mf`, `version.json`), checks that every rebuilt part fits 180 × 180 × 180 mm (with its brim), and fails naming the fit if a measured or reported value differs from `native_mm` by more than 0.01 mm. `tools/a1mini.py <ID>` then lays out the rebuilt parts; it never scales a mesh (called without a valid version it stops with the rule). The spec line is `A1 mini: separate version, fits kept` followed by the parts that differ.

```python
BAR_L, HOLE_D, SLOT_CLEAR = 230.0, 6.3, 0.30      # native: bar 230 mm, skewer hole, tab clearance
def bar(length):                                  # every fit is a named parameter, the length is not a fit
    b = Box(length, 14, 6)
    b -= Pos(length / 2 - 15, 0, 0) * Cylinder(HOLE_D / 2, 8)
    b -= Pos(-length / 2 + 25, 0, 0) * Box(TAB_T + SLOT_CLEAR, 10, 8)
    return b
A1MINI_FITS = [
    {"name": "skewer_hole", "native_mm": HOLE_D, "meets": "bought: bamboo skewer", "measure": hole_d},
    {"name": "tab_slot_clearance", "native_mm": SLOT_CLEAR, "meets": "printed: tab", "measure": slot_clearance},
]
def a1mini_build(target_mm=180.0):
    return {"bar": bar(min(BAR_L, target_mm)), "tab": tab()}
```
The full test (a correct version and a deliberately scaled one, which fails with `fit 'skewer_hole' is 4.930 mm`) is in `scratch/a1mini_test/`; outputs in `print/a1mini.md` §7.

## 4. `cad/print_notes.md`
Copy MC-1's section order: parts table (generated) and total; estimates paragraph ("model estimate, no slicer"); mesh checks with any rule-23 deviation (`--minwall part=1.0`) explained; **Fits table with one row per fit in the source** (class, parameters, nominal, at −0.15 / +0.15, adjustable feature); assembly geometry numbered as in the booklet; **print quantities per file**; printer compatibility with the exact profile names from `print/compatibility.md`; licence line (redesign from concept); **Needs a human** (slicer run, bench test, the 2-minute test fit). Caps are quoted from `check_mesh.json` (72 g / 3.6 h target, 90 g / 5 h hard), never typed from memory. (MS-1 r13 K; MC-1 r9, r13 A)

## 4a. Hand back to the contract (added after TRIAL-003 round 1)
- **Adult prep**: every action your print notes ask of the adult ("After printing", "One colour only?", any test of a fit) is added to `contract.adult_prep` with *when* and a regex, **one test per fit that has a variant**. In the trial the notes asked for a drop test, lip removal and marker on the scale; none of them had a contract entry, and all three were missing from page 2 (K 3, N blocking).
- **Untested fallbacks** (LESSONS 91): every fallback fit or setting that nobody has tried (a taped thinner item, a tip that only just touches) gets a grown-up check the day before, in `contract.adult_prep`, and a line under "Needs a human" in the print notes and spec §13. A desk review cannot give a bench test, so judges K and B check that these two lines exist.
- **Science statements**: check each `contract.science_statements` entry against the model for every variant and correct its truth table; add "from the hole", "from the axle" or the like wherever a distance is named (M 3).
- **Evidence for the 9–12 reasoning**: export in `oracle.json` the quantities the Claim–Evidence–Reasoning refers to (for example the near and far distance of each variant), so the booklet can print them for the child to compare with the child's own table (G 3).

## 5. Shrink rule
Above 72 g or 3.6 h on the estimate (medium tier): one shrink pass (windows, fewer or smaller parts, home-kit substitutes, fewer plates), recorded in spec §8 as a `Shrink pass:` line. After lightening, re-run every assert and check that every mark and load path is still in solid material. Above 90 g or 5 h (heavy tier): a second, different shrink try, and a `Heavy print:` line in spec §8 saying what was tried and why the experiment needs this much (it works, it stands steady, it is safe). Then go on: weight never holds an episode. Never make a part weaker, a wall thinner than the rules or a base less steady to reach a lighter tier.

## 6. Finish
- Look at every `cad/out/preview/*.png` with the Read tool. A part that looks wrong is wrong.
- Update spec front matter (`print_hours`, `filament_grams`) and the §8 table to the as-built values; update the contract's `parts`, `variants`, `depends_on`.
- **Stale spec lines** (LESSONS 4: three of three CAD stages left them): search `spec.md` for every old size, count and part name you changed and update each line in §9 (safety sizes, e.g. "every part ≥ 30 mm", small parts), §11, §13 (measurement procedure and expected values), §14 (page plan and bom tiles) and §15 (what depends on what), not only the front matter, §7 and §8. List the lines you changed in your reply.
- Reply in ≤ 10 lines: grams, hours, plates, every assert group and its result, every deviation, anything the script author must know (renamed part, changed count, new variant), the spec lines you updated, and the URL of every outside source.

## For a contributor in the public repository

- `make cad`, `make cad-check`, `make print-pack` and `make slice` (OrcaSlicer) work before the booklet exists. After stage 3 run `make print-pack` again: the pack then gets the title.
- A fit that works across ±0.15 mm without adjustment needs no S/M/L variant: say so in the Fits table. Parts held by gravity are allowed where the spec says so and nothing can fall on a child.
- Settings beyond the stock profile go in `print/settings.yaml` (all five languages; `tools/print_settings.py --check`).
- The part previews hardly show shallow cut marks: check marks on a height-shaded top view or a slice.
- With OrcaSlicer, finish 2A with `make slice EP=<id> WRITE=1` and put its grams and hours in the spec's front matter, §7 and §8. Every later text says "about N h, about N g (slicer estimate)". Without a slicer, the volume model's figures stand and are called "(model estimate)".
