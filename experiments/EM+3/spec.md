---
exp_id: EM+3
code: EM+3            # topic code (design/topic_codes.yaml; never edit here first)
title: "What Stops the Magnet's Pull?"
tier: optional
week: null
arc: 4
branches_from: EM-1
row: R05
bands: [6-8, 9-12]
difficulty: 1
session_minutes: {6-8: 35, 9-12: 45}
print_hours: 2.3
filament_grams: 56
source_candidates: [CAND-079]
licence_provenance: redesign-from-concept
status: prepared
---

# EM+3 — The Floating Paper Clip

## 1. Concept
A magnet's pull passes straight through card, plastic, foil and water, but a piece of steel slipped into the gap catches the pull and the held clip drops.
- **6–8:** the clip floats in the air on its thread because the magnet pulls it; most things we slide into the gap do not stop the pull, but a steel bottle cap does.
- **9–12:** non-magnetic materials (paper, plastic, aluminium, water) let the magnetic pull through almost unchanged; iron and steel are themselves pulled and carry the magnet's field along their own metal, so a steel sheet in the gap "steals" the pull and the clip falls. A thicker or wider steel piece steals more.

## 2. Bands and what differs
| | 6–8 | 9–12 |
|---|---|---|
| child's role | ties the clip on its thread, raises the tower until the clip floats, slides test cards into the gap, sorts them onto "clip stays / clip drops" mats | same set-up; finds the largest gap at which the clip floats; tests 8 materials; then tests the 1-cap and the 4-cap frames in the slot to see how much steel is needed |
| reading | read-aloud by the adult | reads alone |
| steps the child does | 6 test cards, one at a time | 8 test cards + the cap-count test + the "how big is the floating gap" measurement in mm |
| prediction form | pick a picture for each card: clip stays or clip drops | a table: each material, prediction and reason |
| why-it-works | contrast picture: foil card in the gap (clip floats) vs steel-cap card (clip drops) + ≤ 2 sentences | Claim–Evidence–Reasoning from their table |

## 3. Pedagogical devices used
- **POE:** predict per card → slide in → explain (introduced MS-1).
- **5E:** episode spine.
- **CER (9–12):** from the material table.
- **Productive failure:** the first float attempt sets the gap too large, so the clip just hangs; and Teo's "the foil will block it, it's metal" prediction fails. Both are framed as information (introduced MS-1).
- **Dialogic prompts:** "What do you notice about the metals that drop the clip?", "Where does the pull go when the cap is there?"
- **Guided-discovery fading:** set-up pictured; the 9–12 cap-count test is an open plan.

## 4. Builds on
- **Earlier episodes:** EM-1 (magnet pull across a gap; sorting pulled / not-pulled objects; the sealed magnet wand is reused, clamped into the tower).
- **Prerequisites for an optional entry:** EM-1 done, with its magnet wand. Skill: the "pulled / not pulled" test from EM-1, recapped in one box.

## 5. Episode premise
Teo wonders whether anything can "switch off" a magnet without moving it. The children float a paper clip in mid-air under the wand and try to cut the invisible pull with everything in the building: card, a foil sheet, a water bag, a coin, a steel bottle cap. Side-quest off the Invisible Pull Maze. Full premise: `content/EM+3/premise.md`.

## 6. Predicted result, failure modes and recoveries
- **Expected observation:** the clip floats 5–15 mm below the wand tip (find your gap). Paper, card, a plastic lid, a flat cling-film water pouch, aluminium foil and the gold-coloured 10/20/50 cent coin do not drop it. A card holding steel crown bottle caps drops it (or makes it sag and fall), and the 4-cap frame drops it more surely than the 1-cap frame. Results depend on the cap and the gap, so the booklet says "find your result".
- **Designed expected failure (productive failure):** the foil card is expected by Teo to block the pull because "it's metal"; the clip keeps floating. Recovery: re-sort by "pulled by the wand", using the EM-1 test, and the steel caps are the ones that steal the pull.
- **Failure modes:**

| symptom | cause | recovery |
|---|---|---|
| clip will not float, just hangs down | gap too large | raise the tether peg or lower the wand clamp one notch until the clip lifts; then back off one notch so it floats free |
| clip jumps up and sticks to the wand tip | gap too small | move the clamp up one notch; the thread length is set by the notch, not by hand |
| a non-steel card seems to drop the clip | the card touched and knocked the clip or thread | slide cards along the guide slot only; they never touch the clip |
| every card drops it | the clip was only just floating | set the float gap one notch smaller, so it floats firmly before testing |
| caps make the clip sag but not fall | one cap is not enough steel at this gap | try the 4-cap frame; record "sag" as its own result |

## 7. Time
- **Printing:** ≈ 2.3 h, ≈ 56 g on the spec model (tower with notched clamp 1.0 h, base with tether peg and slot 0.6 h, 3 test-card frames 0.5 h, plus a fourth frame added after SET round 4 (judge F) so every coin and cap is sealed in its own frame: ≈ 9.7 g, 0.27 h on the corrected model, `scratch/js5/mass133.py`, i.e. ≈ 8 g, 0.22 h on the spec model). On the corrected model (× 1.25 g, × 1.22 h) ≈ 70 g, 2.8 h: inside the 72 g / 3.6 h target, with a thin 2 g margin; if CAD comes out heavier, the next cut is the base (hollow it under the slot rails).
- **Family session:** 6–8: 35 min; 9–12: 45 min.
- **Adult prep:** 15 min (+ glue set if glued): clamp the EM-1 wand into the tower; fill and seal one flat cling-film water pouch (taped); seal the test items into their frames: the copper-coloured and the gold-coloured coin in the two pockets of the coin frame, one steel cap in the 1-cap frame and four in the 4-cap frame, each pocket covered with clear tape on both faces, taped all round (or a drop of white glue under the tape).
- A1 mini: native fit (planned: no printed part in this spec is over 170 mm, per the survey in `print/a1mini.md`; `tools/cad_check.py` confirms it, and the plate count, when the CAD exists). HUMAN_DIRECTIVES 15.

## 8. Bill of materials
**Printed parts**

| name | function | rough size (mm) | filament | S/M/L |
|---|---|---|---|---|
| tower with notched wand clamp | upright with 12 notches (2 mm apart) for a clamp that holds the EM-1 wand tip-down | 80 × 60 × 150 | PLA | clamp: split collar + rubber band, handles Ø 18–24 mm (adjustable) |
| base with tether peg and card slot | heavy flat base; a peg to tie the thread; a horizontal guide slot 4 mm high under the wand tip so test cards slide into the gap without touching the clip | 150 × 90 × 20 | PLA | — |
| test-card frames (×4) | 80 × 50 frames that slide in the guide slot: a sheet frame that holds a test sheet flat (paper, card, foil, cling-film pouch, plastic lid ≥ 50 mm), swapped by the child; a coin frame with two coin pockets at its ends; a 1-cap frame; a 4-cap frame with a moulded 2 × 2 pocket. Coins and caps are sealed in their pockets by the adult under clear tape, both faces | 80 × 50 × 4 | PLA | cap pockets Ø 33 with tape shim (caps vary 26–32 mm); coin pockets Ø 26 |

All parts print flat, no supports; the slot roof is a 60 mm-wide opening framed by side rails (no bridge > 20 mm: the slot is open on top, closed by two 15 mm tabs). Walls ≥ 1.6 mm on the tower.

**Home kit:** paper clip (1); string (≈ 30 cm, thin); paper; card; aluminium foil; cling film + water (one small flat pouch, taped shut); a plastic lid at least 50 mm across; coins (one copper-coloured 1/2/5 cent, one gold-coloured 10/20/50 cent); 5 steel crown bottle caps; clear tape; ruler; the EM-1 magnet wand.

**Top-up:** none.

## 9. Safety notes (feeds the Grown-up check)
- **Magnets (rule 18, F10):** the year's single Ø 25 mm magnet, already sealed in the EM-1 wand, clamped in the tower; no other magnet is out. Keep ≥ 10 cm from phones and cards; nobody with an implant handles it.
- **Small parts (rule 21, F13):** the paper clip is tied to the thread and the thread to the tether peg, so it stays captive. Coins and bottle caps are never loose for the child: the adult seals them in their frame pockets (clear tape over both faces, taped all round) before the session, so the child only handles 80 × 50 frames; the sheet frame takes only items ≥ 50 mm. Bottle-cap edges can be sharp: the adult checks them before sealing. Younger children in the house: coins, caps and clips are a choking hazard; the sealed frames go back in the box after.
- **Water (F16):** only one sealed, flat cling-film pouch of tap water, made by the adult; work on a tray; empty it into the sink after.
- **Tools (F14):** the adult cuts the thread and card (9–12 may use child-safe scissors with the adult present).
- **Heat, chemicals, pressure, batteries, launched or rotating parts:** none.
- **Printing (F9):** adult prints in a ventilated room; children away from the running printer.
- **What the adult does:** clamps the wand; makes the water pouch; seals the coins and caps in their frames; asks "where does the pull go?"
- **What the child does:** ties the clip, sets the float, slides cards, sorts and records.
- **Clean-up:** frames (coins and caps still sealed in) and clip thread back in the box; wand back in its box.

## 10. Curriculum fit
- **Indicazioni Nazionali:** science — magnetism; classify materials by their properties; technology — use a simple instrument.
- **NGSS (K–6 practices):** planning and carrying out investigations; analysing and interpreting data; constructing explanations. Content pointer: 3-PS2-3 (magnetic interactions between objects not in contact).

## 11. Licence provenance
- Source candidate CAND-079 (seed): "Physics kit family: Magnipulation", from the seed catalogue (`research/seeds.jsonl`, SEED-079; kit-family title only, no URL or per-activity content). Licence: commercial kit, not allowed; nothing was read beyond the title.
- **Redesign from concept: no geometry, text or images copied.** The floating-clip tower, card slot and cap frames are original designs; the floating paper clip is a long-standing public classroom demonstration.
